"""Tool definitions (fixed order, byte-stable for caching) and dispatch."""
from __future__ import annotations

import json

from agent import config
from agent.data.case_view import CaseView
from agent.tools.calculate import OPS, calculate
from agent.tools.check_plan import coerce_plan_input, validate
from agent.tools.creative import view_creative
from agent.tools.data_tools import DATA_TOOLS

S = {"type": "string"}
N = {"type": "number"}
B = {"type": "boolean"}
SN = {"anyOf": [S, {"type": "null"}]}
NN = {"anyOf": [N, {"type": "null"}]}
BN = {"anyOf": [B, {"type": "null"}]}
STRS = {"type": "array", "items": S}


def obj(props: dict, required: list | None = None) -> dict:
    return {"type": "object", "properties": props, "required": required if required is not None else list(props),
            "additionalProperties": False}


SCOPE = obj({"scope_id": S})
STATUS = {"type": "string", "enum": ["confirmed", "pending", "unavailable", "partial_window", "projected"]}
PRIMARY = obj({"name": S, "value": NN, "unit": S, "status": STATUS})
SECONDARY = obj({"name": S, "value": NN, "unit": S, "status": STATUS, "operator": {"type": "string", "enum": ["<=", ">="]},
                 "limit": N, "meets_limit": BN, "numerator": NN, "denominator": NN},
                ["name", "value", "unit", "status", "operator", "limit", "meets_limit"])
PLAN = obj({
    "allocations": {"type": "array", "items": obj({"ad_variant_id": S, "scope": SCOPE, "allocation_usd": N})},
    "unallocated_budget_usd": N,
    "decision_metrics": {"type": "array", "items": obj(
        {"ad_variant_id": S, "scope": SCOPE, "spend_usd": NN, "qualifying_outcomes": NN, "primary": PRIMARY, "secondary": SECONDARY},
        ["ad_variant_id", "scope", "primary", "secondary"])},
    "creative_recommendations": {"type": "array", "items": obj(
        {"ad_variant_id": SN, "element": S, "proposed_change": S, "reference": SN, "reason": S, "source_id": SN},
        ["ad_variant_id", "element", "proposed_change"])},
    "comparisons": {"type": "array", "items": obj(
        {"status": {"type": "string", "enum": ["analyzed", "proposed"]}, "comparison_id": SN, "arms": STRS,
         "varied": STRS, "held_fixed": STRS, "finding": S, "decision_rule": S, "estimated_cost_usd": N,
         "available_for_test_usd": N, "fits_budget": B, "fits_deadline": BN, "result_date": S, "sample_size_per_arm": N},
        ["status", "comparison_id", "arms", "varied", "held_fixed"])},
    "evidence_refs": {"type": "array", "items": obj({"source_id": S, "detail": S})},
    "rationale": S,
})
CONSTRAINTS = {"type": "array", "items": obj({
    "kind": {"type": "string", "enum": ["shared_cap", "at_most_one", "all_or_nothing"]},
    "quote": S, "limit_usd": NN, "amount_usd": NN,
    "members": {"type": "array", "items": obj({"ad_variant_id": S, "scope_id": SN})},
})}
# The plan's fields are top-level arguments: a nested "plan" object was sometimes sent as one malformed JSON string.
PLAN_INPUT = obj({**PLAN["properties"], "declared_constraints": CONSTRAINTS}, [*PLAN["required"], "declared_constraints"])

IDS = lambda what: {"type": "array", "items": S, "description": f"Optional {what} filter; omit for all in this case."}

TOOLS = [
    {"name": "get_request", "description": "The client request for this case: budget, objective, success_event, secondary limit, as_of cutoff, decision_deadline, question. Already in the first message.",
     "input_schema": obj({}, [])},
    {"name": "get_brief", "description": "The campaign brief (Markdown). Already in the first message.", "input_schema": obj({}, [])},
    {"name": "get_scopes", "description": "This case's scopes with eligibility and scope cap. Already in the first message.",
     "input_schema": obj({"include_ineligible": B}, [])},
    {"name": "get_deliveries", "description": "Deliveries (runs of one ad in one scope) known at the cutoff: spend, impressions, clicks, video_starts.",
     "input_schema": obj({"scope_ids": IDS("scope_id"), "ad_ids": IDS("ad_id")}, [])},
    {"name": "get_ads", "description": "Client ad variants: copy, CTA, media paths, kind (text, image, video, carousel). Default: ads that ran or have limits in this case; any ad of this campaign can be requested.",
     "input_schema": obj({"ad_ids": IDS("ad_id")}, [])},
    {"name": "get_outcomes", "description": "Latest known snapshot per delivery and event (funnel and outcome stages), with status confirmed/pending, settles_on, measurement_definition and earlier snapshots. Rows published after as_of are hidden.",
     "input_schema": obj({"delivery_ids": IDS("delivery_id"), "events": IDS("event"), "include_history": B}, [])},
    {"name": "get_secondary", "description": "Latest known secondary-metric snapshot per delivery with value_pct (2 dp), status and meets_limit against the request's limit. Missing report = unavailable.",
     "input_schema": obj({"delivery_ids": IDS("delivery_id"), "metric": {"type": "string", "description": "Default: the request's secondary metric."}, "all_metrics": B}, [])},
    {"name": "get_limits", "description": "Ad spend limits per scope and ad: limit in force at the cutoff, binding cap = min(scope cap, ad limit), superseded and future-dated rows with their reason notes (notes can hold formula inputs, booking terms and creative conditions).",
     "input_schema": obj({"scope_ids": IDS("scope_id"), "ad_ids": IDS("ad_id")}, [])},
    {"name": "get_ab_tests", "description": "Completed comparisons involving this case's deliveries: arms, assignment method, changed element, held fixed, and each arm delivery's spend, success outcome and secondary.",
     "input_schema": obj({"comparison_ids": IDS("comparison_id")}, [])},
    {"name": "get_video_segments", "description": "Video segment metrics per delivery: played window and per-window playbacks, drop-off and CTA clicks, on the original video's clock.",
     "input_schema": obj({"delivery_ids": IDS("delivery_id")}, [])},
    {"name": "get_peers", "description": "Peer (competitor or past) ads linked to this campaign with their deliveries, outcomes (with measurement definitions) and secondary metrics at the cutoff. Benchmarks only; never fundable.",
     "input_schema": obj({}, [])},
    {"name": "view_creative", "description": "Look at an ad: copy, CTA and its image(s), or video frames at the requested timestamps (milliseconds on the original file's clock, max 6 per call; default 4 evenly spaced). Works for client and peer ads of this campaign.",
     "input_schema": obj({"ad_id": S, "timestamps_ms": {"type": "array", "items": {"type": "integer"}}}, ["ad_id"])},
    {"name": "calculate", "description": "Exact decimal arithmetic. ops and args: cost_per_outcome{spend, outcomes} (numbers or lists, pooled as total/total); rate_pct{numerator, denominator}; net_value{outcomes, value_per_outcome, spend, incentive_per_outcome}; project_outcomes{price, hist_outcomes, hist_spend, rounding: floor|round|none}; test_cost{arms, price_per_arm, one_time_fees}; result_date{start_date, delivery_days, review_days} (start = day zero); add_days{date, days}; expr{expression, places} with + - * / ( ) floor ceil round min max abs.",
     "input_schema": obj({"op": {"type": "string", "enum": sorted(OPS)}, "args": {"type": "object", "description": "Arguments for the op."}}, ["op", "args"])},
    {"name": "check_plan", "description": "Dry-run the validator on a draft plan (same arguments as submit_plan). Returns errors (budget, eligibility, caps, declared constraints, secondary, citations, output contract). Does not submit.",
     "input_schema": PLAN_INPUT},
    {"name": "submit_plan", "description": "Submit the final plan for this case: every plan field as a top-level argument with JSON values (never one JSON string). Always finish by calling this with the complete plan. If it returns errors, fix them and call it again.",
     "input_schema": PLAN_INPUT, **({"strict": True} if config.STRICT_SUBMIT else {})},
]
TOOL_NAMES = {t["name"].lower(): t["name"] for t in TOOLS}


def compact(x) -> str:
    return json.dumps(x, ensure_ascii=False, separators=(",", ":"), default=str)


def run_tool(cv: CaseView, name: str, args: dict, seen_ids: set[str]) -> tuple[object, bool, dict]:
    """Return (tool_result content, is_error, trace summary). submit_plan is handled by the loop."""
    real = TOOL_NAMES.get((name or "").lower())
    if real is None:
        return f"Unknown tool {name!r}. Available: {', '.join(t['name'] for t in TOOLS)}", True, {}
    try:
        if real in DATA_TOOLS:
            return compact(DATA_TOOLS[real](cv, **(args or {}))), False, {}
        if real == "view_creative":
            blocks, summary = view_creative(cv, **(args or {}))
            return blocks, False, summary
        if real == "calculate":
            return compact(calculate(cv, **(args or {}))), False, {}
        if real == "check_plan":
            plan, cons, notes = coerce_plan_input(args)
            res = validate(cv, plan, cons, seen_ids)
            return compact(res), False, {"ok": res["ok"], "n_errors": len(res["errors"]), "input_notes": notes}
    except TypeError as e:
        return f"Bad arguments for {real}: {e}", True, {}
    except Exception as e:  # report to the model, keep the loop alive
        return f"{real} failed: {type(e).__name__}: {e}", True, {}
    return f"{real} must be handled by the harness", True, {}
