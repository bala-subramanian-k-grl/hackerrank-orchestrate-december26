"""The validator, and the deterministic repair used after a failed resubmission.

Errors come in two kinds: "contract" (the row can't be written as is) and
"rule" (the plan breaks budget, eligibility, caps, secondary or citation rules).
"""
from __future__ import annotations

import json
import re
from decimal import Decimal

from agent.data.case_view import CaseView, dec, money, num_out

STATUSES = {"confirmed", "pending", "unavailable", "partial_window", "projected"}
VALUED = {"confirmed", "partial_window", "projected"}
CENT = Decimal("0.01")


def _norm(s: str) -> str:
    s = (s or "").lower().replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
    s = s.replace("–", "-").replace("—", "-")
    return re.sub(r"\s+", " ", s).strip()


def _is_num(x) -> bool:
    return isinstance(x, (int, float)) and not isinstance(x, bool)


def note_texts(cv: CaseView) -> list[str]:
    """Texts a declared constraint may quote: question, brief, limit notes, measurement notes, test prose."""
    texts = [cv.req["question"], cv.brief()["text"]]
    for sid in cv.scopes:
        texts += [l["reason"] for l in cv.s.limits_by_scope.get(sid, []) if cv.known(l["reported_on"])]
    for did in list(cv.deliveries) + list(cv.peer_deliveries):
        texts += [o["measurement_definition"] for o in cv.s.outcomes_by_delivery.get(did, [])
                  if o["measurement_definition"] and cv.known(o["reported_on"])]
        ab = cv.s.ab_by_delivery.get(did)
        if ab:
            texts += [ab["assignment_method"], ab["changed_element"], ab["held_fixed"]]
    return [_norm(t) for t in texts if t]


PLAN_FIELDS = ("allocations", "unallocated_budget_usd", "decision_metrics", "creative_recommendations",
               "comparisons", "evidence_refs", "rationale")


def _loads_lenient(s: str):
    """json.loads, or the first complete JSON value when text follows it ("Extra data")."""
    try:
        return json.loads(s), None
    except json.JSONDecodeError as e:
        try:
            val, _ = json.JSONDecoder().raw_decode(s.strip())
            return val, f"parsed the first JSON value ({e.msg})"
        except json.JSONDecodeError as e2:
            return None, f"not valid JSON: {e2}"


def coerce_plan_input(args) -> tuple[object, list, list[str]]:
    """Build the plan from the tool input: top-level fields (the schema), a nested `plan` object, or a JSON string.
    Returns (plan, constraints, notes)."""
    notes: list[str] = []
    args = args if isinstance(args, dict) else {}
    plan: object = {k: args[k] for k in PLAN_FIELDS if k in args}
    cons = args.get("declared_constraints")
    nested = args.get("plan")
    if isinstance(nested, str):
        val, msg = _loads_lenient(nested)
        notes.append("plan was sent as a JSON string" + (f"; {msg}" if msg else ""))
        nested = val
    if isinstance(nested, dict):
        if "declared_constraints" in nested and cons is None:
            cons = nested["declared_constraints"]
        plan = {**{k: v for k, v in nested.items() if k in PLAN_FIELDS}, **plan}
    elif nested is not None and not plan:
        plan = None
    for k in PLAN_FIELDS:
        v = plan.get(k) if isinstance(plan, dict) else None
        if isinstance(v, str) and k != "rationale":
            val, msg = _loads_lenient(v)
            if val is not None:
                plan[k] = val
                notes.append(f"{k} was sent as a JSON string")
    if isinstance(cons, str):
        cons, _ = _loads_lenient(cons)
    if isinstance(plan, dict) and not plan:
        plan = None
    return plan, cons if isinstance(cons, list) else [], notes


def _err(errors, kind, code, path, msg):
    errors.append({"kind": kind, "code": code, "path": path, "message": msg})


def _contract(plan: dict, errors: list) -> None:
    C = "contract"
    if not isinstance(plan, dict):
        _err(errors, C, "plan_type", "plan", "no readable plan: pass allocations, unallocated_budget_usd, decision_metrics, "
             "creative_recommendations, comparisons, evidence_refs, rationale and declared_constraints as top-level "
             "arguments with JSON values (arrays and objects), never as one JSON string")
        return
    for key, typ in [("allocations", list), ("decision_metrics", list), ("creative_recommendations", list),
                     ("comparisons", list), ("evidence_refs", list)]:
        if not isinstance(plan.get(key), typ):
            _err(errors, C, "missing_field", key, f"{key} must be an array ([] when empty)")
    if not _is_num(plan.get("unallocated_budget_usd")):
        _err(errors, C, "missing_field", "unallocated_budget_usd", "must be a number")
    if not isinstance(plan.get("rationale"), str) or not plan.get("rationale", "").strip():
        _err(errors, C, "missing_field", "rationale", "must be a non-empty string")
    for i, a in enumerate(plan.get("allocations") or []):
        p = f"allocations[{i}]"
        if not (isinstance(a, dict) and isinstance(a.get("ad_variant_id"), str) and isinstance(a.get("scope"), dict)
                and isinstance(a["scope"].get("scope_id"), str) and _is_num(a.get("allocation_usd"))):
            _err(errors, C, "allocation_shape", p, "needs ad_variant_id, scope.scope_id and numeric allocation_usd")
    for i, m in enumerate(plan.get("decision_metrics") or []):
        p = f"decision_metrics[{i}]"
        if not (isinstance(m, dict) and isinstance(m.get("ad_variant_id"), str) and isinstance(m.get("scope"), dict)
                and isinstance(m["scope"].get("scope_id"), str)):
            _err(errors, C, "metric_shape", p, "needs ad_variant_id and scope.scope_id")
            continue
        for side in ("primary", "secondary"):
            s = m.get(side)
            if not isinstance(s, dict):
                _err(errors, C, "metric_shape", f"{p}.{side}", "missing")
                continue
            st = s.get("status")
            if st not in STATUSES:
                _err(errors, C, "status", f"{p}.{side}.status", f"must be one of {sorted(STATUSES)}")
            if not isinstance(s.get("name"), str) or not isinstance(s.get("unit"), str):
                _err(errors, C, "metric_shape", f"{p}.{side}", "needs name and unit strings")
            v = s.get("value")
            if st in VALUED and not _is_num(v):
                _err(errors, C, "value_null", f"{p}.{side}.value", f"status {st} needs a numeric value")
            if st in ("pending", "unavailable") and v is not None:
                _err(errors, C, "value_not_null", f"{p}.{side}.value", f"status {st} needs value null (0 only for a measured zero)")
            if side == "secondary":
                if s.get("operator") not in ("<=", ">=") or not _is_num(s.get("limit")):
                    _err(errors, C, "secondary_shape", f"{p}.secondary", "needs operator and numeric limit")
                ml = s.get("meets_limit", "missing")
                if ml not in (True, False, None):
                    _err(errors, C, "secondary_shape", f"{p}.secondary.meets_limit", "must be true, false or null")
                if st in ("pending", "unavailable") and ml is not None:
                    _err(errors, C, "meets_limit", f"{p}.secondary.meets_limit", f"must be null when status is {st}")
    for i, c in enumerate(plan.get("creative_recommendations") or []):
        p = f"creative_recommendations[{i}]"
        if not (isinstance(c, dict) and (c.get("ad_variant_id") is None or isinstance(c.get("ad_variant_id"), str))
                and isinstance(c.get("element"), str) and isinstance(c.get("proposed_change"), str)):
            _err(errors, C, "creative_shape", p, "needs ad_variant_id (string or null), element, proposed_change")
    for i, c in enumerate(plan.get("comparisons") or []):
        p = f"comparisons[{i}]"
        if not isinstance(c, dict):
            _err(errors, C, "comparison_shape", p, "must be an object")
            continue
        for k in ("arms", "varied", "held_fixed"):
            if not (isinstance(c.get(k), list) and all(isinstance(x, str) for x in c[k])):
                _err(errors, C, "comparison_shape", f"{p}.{k}", "must be a list of strings")
        if c.get("status") == "analyzed":
            if not isinstance(c.get("comparison_id"), str) or not isinstance(c.get("finding"), str):
                _err(errors, C, "comparison_shape", p, "analyzed needs the recorded comparison_id and a finding")
        elif c.get("status") == "proposed":
            if c.get("comparison_id") is not None or not isinstance(c.get("decision_rule"), str):
                _err(errors, C, "comparison_shape", p, "proposed needs comparison_id null and a decision_rule")
        else:
            _err(errors, C, "comparison_shape", f"{p}.status", "must be analyzed or proposed")
        if "available_for_test_usd" in c and _is_num(plan.get("unallocated_budget_usd")) and _is_num(c["available_for_test_usd"]):
            if dec(c["available_for_test_usd"]) != dec(plan["unallocated_budget_usd"]):
                _err(errors, C, "test_budget", f"{p}.available_for_test_usd", "must equal unallocated_budget_usd")
        if _is_num(c.get("estimated_cost_usd")) and _is_num(c.get("available_for_test_usd")) and isinstance(c.get("fits_budget"), bool):
            if c["fits_budget"] != (dec(c["estimated_cost_usd"]) <= dec(c["available_for_test_usd"])):
                _err(errors, C, "test_budget", f"{p}.fits_budget", "contradicts estimated_cost_usd vs available_for_test_usd")
    for i, e in enumerate(plan.get("evidence_refs") or []):
        if not (isinstance(e, dict) and isinstance(e.get("source_id"), str) and isinstance(e.get("detail"), str)):
            _err(errors, C, "evidence_shape", f"evidence_refs[{i}]", "needs source_id and detail strings")


def _matches(member: dict, ad: str, scope: str) -> bool:
    return member.get("ad_variant_id") == ad and member.get("scope_id") in (None, scope)


def validate(cv: CaseView, plan: dict, constraints: list | None, seen_ids: set[str] | None = None) -> dict:
    errors: list[dict] = []
    _contract(plan, errors)
    if any(e["code"] in ("plan_type", "missing_field", "allocation_shape") for e in errors):
        return {"ok": False, "errors": errors}
    R = "rule"
    allocs = plan["allocations"]
    total = Decimal(0)
    per_scope: dict[str, Decimal] = {}
    seen_pairs = set()
    for i, a in enumerate(allocs):
        p = f"allocations[{i}]"
        ad, sid, amt = a["ad_variant_id"], a["scope"]["scope_id"], dec(a["allocation_usd"])
        total += amt
        if amt <= 0 or amt != amt.quantize(CENT):
            _err(errors, R, "amount", p, "allocation_usd must be > 0 with at most 2 decimals (omit unfunded rows)")
        if (ad, sid) in seen_pairs:
            _err(errors, R, "duplicate", p, f"{ad} in {sid} appears twice; merge the rows")
        seen_pairs.add((ad, sid))
        sc = cv.scopes.get(sid)
        if not sc:
            _err(errors, R, "eligibility", p, f"{sid} is not a scope of {cv.case_id}")
            continue
        if not sc["eligible"]:
            _err(errors, R, "eligibility", p, f"{sid} is ineligible and must not be funded")
        a_row = cv.s.ads.get(ad)
        if not a_row or a_row["campaign_id"] != cv.campaign_id or a_row["ad_source"] != "campaign":
            _err(errors, R, "eligibility", p, f"{ad} is not a client ad of {cv.campaign_id}")
        cap = cv.binding_cap(sid, ad)
        if cap is not None and amt > cap:
            _err(errors, R, "cap", p, f"{amt} exceeds the binding cap {money(cap)} for {ad} in {sid}")
        per_scope[sid] = per_scope.get(sid, Decimal(0)) + amt
        # secondary: the plan's row and the data must both show a confirmed pass
        rows = [m for m in plan["decision_metrics"] if isinstance(m, dict) and m.get("ad_variant_id") == ad
                and isinstance(m.get("scope"), dict) and m["scope"].get("scope_id") == sid]
        if not rows:
            _err(errors, R, "secondary", p, f"no decision_metrics row for funded {ad} in {sid}")
        else:
            s = rows[0].get("secondary") or {}
            if s.get("status") != "confirmed" or s.get("meets_limit") is not True:
                _err(errors, R, "secondary", p, f"funded {ad} in {sid} needs a confirmed secondary with meets_limit true")
        dels = [d for d in cv.deliveries.values() if d["ad_id"] == ad and d["scope_id"] == sid]
        if dels:
            ents = [cv.secondary_latest(d["delivery_id"]) for d in dels]
            conf = [e for e in ents if e["status"] == "confirmed"]
            if not conf:
                _err(errors, R, "secondary", p, f"the data has no confirmed {cv.metric} for {ad} in {sid} at the cutoff")
            elif not any(e.get("meets_limit") for e in conf):
                _err(errors, R, "secondary", p, f"{ad} in {sid} fails the {cv.metric} limit in the data")
    for sid, tot in per_scope.items():
        cap = cv.scope_cap(sid)
        if cap is not None and tot > cap:
            _err(errors, R, "scope_cap", f"scope {sid}", f"total {tot} exceeds the scope cap {money(cap)}")
    unalloc = dec(plan["unallocated_budget_usd"])
    if unalloc < 0:
        _err(errors, R, "budget", "unallocated_budget_usd", "must not be negative")
    if (total + unalloc).quantize(CENT) != cv.budget.quantize(CENT):
        _err(errors, R, "budget", "unallocated_budget_usd",
             f"allocations {total} + unallocated {unalloc} must equal the budget {money(cv.budget)} (test costs are not subtracted)")
    # primary metric must be the request's objective
    objective = cv.req["objective"]
    for i, m in enumerate(plan["decision_metrics"]):
        pr = (m or {}).get("primary") if isinstance(m, dict) else None
        if isinstance(pr, dict) and pr.get("name") != objective:
            _err(errors, R, "primary_name", f"decision_metrics[{i}].primary.name",
                 f"must be the request's objective {objective!r}"
                 + (" (a count of confirmed qualifying outcomes, unit 'count')" if objective == "max_confirmed_outcomes" else ""))
    # secondary rows: operator/limit/meets_limit consistency
    for i, m in enumerate(plan["decision_metrics"]):
        s = (m or {}).get("secondary") if isinstance(m, dict) else None
        if not isinstance(s, dict):
            continue
        if s.get("operator") != cv.op or not _is_num(s.get("limit")) or dec(s["limit"]) != cv.limit:
            _err(errors, R, "secondary_limit", f"decision_metrics[{i}].secondary",
                 f"operator and limit must be the request's: {cv.op} {float(cv.limit):g}")
        elif s.get("status") == "confirmed" and _is_num(s.get("value")) and isinstance(s.get("meets_limit"), bool):
            if s["meets_limit"] != cv.meets(dec(s["value"])):
                _err(errors, R, "meets_limit", f"decision_metrics[{i}].secondary.meets_limit",
                     f"contradicts value {s['value']} {cv.op} {float(cv.limit):g}")
    # declared constraints
    texts = note_texts(cv) if constraints else []
    for j, c in enumerate(constraints or []):
        p = f"declared_constraints[{j}]"
        q = _norm(c.get("quote", ""))
        if len(q) < 8 or not any(q in t for t in texts):
            _err(errors, R, "constraint_quote", p, "quote not found verbatim in the question or a note the tools returned")
        members = c.get("members") or []
        hits = [a for a in allocs if any(_matches(m, a["ad_variant_id"], a["scope"]["scope_id"]) for m in members)]
        kind = c.get("kind")
        if kind == "shared_cap" and c.get("limit_usd") is not None:
            if sum((dec(a["allocation_usd"]) for a in hits), Decimal(0)) > dec(c["limit_usd"]):
                _err(errors, R, "shared_cap", p, f"allocations to {members} exceed the shared cap {c['limit_usd']}")
        elif kind == "at_most_one" and len(hits) > 1:
            _err(errors, R, "at_most_one", p, "more than one of these alternatives is funded")
        elif kind == "all_or_nothing" and c.get("amount_usd") is not None:
            for a in hits:
                if dec(a["allocation_usd"]) != dec(c["amount_usd"]):
                    _err(errors, R, "all_or_nothing", p, f"{a['ad_variant_id']} must be exactly {c['amount_usd']} or unfunded")
    # citations
    for i, e in enumerate(plan["evidence_refs"]):
        if not isinstance(e, dict) or not isinstance(e.get("source_id"), str):
            continue
        sid = e["source_id"]
        why = cv.source_status(sid)
        if why:
            _err(errors, R, "citation", f"evidence_refs[{i}]", f"{sid}: {why}")
        elif seen_ids is not None and sid not in seen_ids:
            _err(errors, R, "citation", f"evidence_refs[{i}]", f"{sid} never appeared in a tool result; fetch it before citing")
    return {"ok": not errors, "errors": errors}


def repair(cv: CaseView, plan: dict, constraints: list | None, seen_ids: set[str] | None) -> tuple[dict, list[str]]:
    """Make a plan with only rule errors valid by removing or shrinking money and dropping bad citations."""
    notes: list[str] = []
    plan = {**plan, "allocations": [dict(a) for a in plan["allocations"]]}
    res = validate(cv, plan, constraints, seen_ids)
    bad_idx = set()
    for e in res["errors"]:
        m = re.match(r"allocations\[(\d+)\]", e["path"])
        if m and e["code"] in ("eligibility", "secondary", "duplicate", "amount"):
            bad_idx.add(int(m.group(1)))
    kept = []
    for i, a in enumerate(plan["allocations"]):
        if i in bad_idx:
            notes.append(f"dropped {a['ad_variant_id']} in {a['scope']['scope_id']}")
            continue
        cap = cv.binding_cap(a["scope"]["scope_id"], a["ad_variant_id"])
        if cap is not None and dec(a["allocation_usd"]) > cap:
            notes.append(f"clipped {a['ad_variant_id']} in {a['scope']['scope_id']} to {money(cap)}")
            a["allocation_usd"] = money(cap)
        kept.append(a)

    def shrink(group, limit, label):
        over = sum((dec(a["allocation_usd"]) for a in group), Decimal(0)) - limit
        for a in reversed(group):
            if over <= 0:
                break
            cut = min(over, dec(a["allocation_usd"]))
            a["allocation_usd"] = money(dec(a["allocation_usd"]) - cut)
            over -= cut
            notes.append(f"reduced {a['ad_variant_id']} in {a['scope']['scope_id']} by {money(cut)} ({label})")

    for sid in {a["scope"]["scope_id"] for a in kept}:
        cap = cv.scope_cap(sid)
        if cap is not None:
            shrink([a for a in kept if a["scope"]["scope_id"] == sid], cap, "scope cap")
    for c in constraints or []:
        members = c.get("members") or []
        hits = [a for a in kept if any(_matches(m, a["ad_variant_id"], a["scope"]["scope_id"]) for m in members)]
        if c.get("kind") == "shared_cap" and c.get("limit_usd") is not None:
            shrink(hits, dec(c["limit_usd"]), "shared cap")
        elif c.get("kind") == "at_most_one" and len(hits) > 1:
            for a in sorted(hits, key=lambda a: -dec(a["allocation_usd"]))[1:]:
                a["allocation_usd"] = 0
                notes.append(f"dropped {a['ad_variant_id']} in {a['scope']['scope_id']} (at most one)")
        elif c.get("kind") == "all_or_nothing" and c.get("amount_usd") is not None:
            for a in hits:
                if dec(a["allocation_usd"]) != dec(c["amount_usd"]):
                    a["allocation_usd"] = 0
                    notes.append(f"dropped partial block {a['ad_variant_id']} in {a['scope']['scope_id']}")
    shrink(kept, cv.budget, "budget")
    kept = [a for a in kept if dec(a["allocation_usd"]) > 0]
    plan["allocations"] = kept
    total = sum((dec(a["allocation_usd"]) for a in kept), Decimal(0))
    plan["unallocated_budget_usd"] = money(cv.budget - total)
    for c in plan.get("comparisons") or []:
        if isinstance(c, dict) and "available_for_test_usd" in c:
            c["available_for_test_usd"] = plan["unallocated_budget_usd"]
            if _is_num(c.get("estimated_cost_usd")):
                c["fits_budget"] = dec(c["estimated_cost_usd"]) <= dec(plan["unallocated_budget_usd"])
    refs = []
    for e in plan["evidence_refs"]:
        sid = e.get("source_id") if isinstance(e, dict) else None
        if sid and (cv.source_status(sid) or (seen_ids is not None and sid not in seen_ids)):
            notes.append(f"removed citation {sid}")
            continue
        refs.append(e)
    plan["evidence_refs"] = refs
    objective = cv.req["objective"]
    for m in plan["decision_metrics"]:
        pr = m.get("primary") if isinstance(m, dict) else None
        if isinstance(pr, dict) and pr.get("name") != objective:
            notes.append(f"primary metric renamed to {objective}")
            pr["name"] = objective
            if objective == "max_confirmed_outcomes":
                pr["unit"] = "count"
                q = m.get("qualifying_outcomes")
                pr["value"] = q if pr.get("status") in ("confirmed", "partial_window", "projected") and _is_num(q) else None
                if pr["value"] is None and pr.get("status") in ("confirmed", "partial_window", "projected"):
                    pr["status"] = "unavailable"
            else:
                pr["unit"] = "USD"
        s = m.get("secondary") if isinstance(m, dict) else None
        if isinstance(s, dict):
            s["operator"], s["limit"] = cv.op, num_out(cv.limit)
            if s.get("status") == "confirmed" and _is_num(s.get("value")):
                s["meets_limit"] = cv.meets(dec(s["value"]))
    if notes:
        plan["rationale"] = (plan.get("rationale") or "").rstrip() + " [Validator repair: " + "; ".join(notes) + ".]"
    return plan, notes
