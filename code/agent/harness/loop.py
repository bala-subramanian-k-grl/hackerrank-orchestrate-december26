"""The per-case agent loop on the Messages API."""
from __future__ import annotations

import hashlib
import json
import time
from pathlib import Path

import anthropic

from agent import config
from agent.data.case_view import ID_RE, CaseView
from agent.data.store import Store
from agent.harness.trace import Trace, cost_of, usage_of
from agent.output.contract import failure_row, plan_to_row
from agent.tools.check_plan import coerce_plan_input, repair, validate
from agent.tools.registry import TOOLS, compact, run_tool

SYSTEM_TEXT = config.PROMPT_PATH.read_text(encoding="utf-8")
SYSTEM_HASH = hashlib.sha256(SYSTEM_TEXT.encode("utf-8")).hexdigest()[:12]


def make_client() -> anthropic.Anthropic:
    return anthropic.Anthropic(api_key=config.api_key(), max_retries=config.MAX_RETRIES)


def _request_kwargs(messages: list) -> dict:
    kw = dict(model=config.MODEL, max_tokens=config.MAX_TOKENS,
              system=[{"type": "text", "text": SYSTEM_TEXT, "cache_control": {"type": "ephemeral"}}],
              tools=TOOLS, messages=messages, output_config={"effort": config.EFFORT},
              thinking={"type": "adaptive"}, cache_control={"type": "ephemeral"})
    if config.USE_FALLBACK:
        kw.update(betas=[config.FALLBACK_BETA], fallbacks="default")
    return kw


def call_model(client: anthropic.Anthropic, messages: list):
    with client.beta.messages.stream(**_request_kwargs(messages)) as stream:
        return stream.get_final_message()


def first_message(cv: CaseView) -> str:
    scopes = [cv.scope_entry(s) for s in cv.scopes.values()]
    return ("Client request for this case (same data as get_request, get_brief and get_scopes):\n\n"
            f"REQUEST\n{compact(cv.request())}\n\nBRIEF ({cv.brief()['file']})\n{cv.brief()['text']}\n\n"
            f"SCOPES\n{compact({'scopes': scopes})}\n\n"
            "Investigate with the tools, decide, and finish by calling submit_plan.")


def _ids_in(content) -> set[str]:
    if isinstance(content, str):
        return set(ID_RE.findall(content))
    out = set()
    for b in content or []:
        if isinstance(b, dict) and b.get("type") == "text":
            out |= set(ID_RE.findall(b["text"]))
    return out


def run_case(store: Store, case_id: str, client: anthropic.Anthropic, trace_dir: Path) -> dict:
    cv = CaseView(store, case_id)
    tr = Trace(trace_dir / f"{case_id}.jsonl")
    t0 = time.time()
    usage: list[dict] = []
    result = {"case_id": case_id, "status": "failed", "turns": 0, "reason": "", "repairs": [], "submits": 0}
    msg = first_message(cv)
    seen = _ids_in(msg) | {cv.case_id, cv.campaign_id}
    messages: list = [{"role": "user", "content": msg}]
    tr.write("start", case_id=case_id, model=config.MODEL, effort=config.EFFORT, system_prompt_sha=SYSTEM_HASH,
             tools=[t["name"] for t in TOOLS], as_of=cv.as_of, first_message=msg)
    plan = None
    nudged = warned = False
    try:
        for turn in range(1, config.TURN_CAP + 1):
            result["turns"] = turn
            if time.time() - t0 > config.CASE_TIMEOUT_S:
                result["reason"] = "case timeout"
                break
            resp = call_model(client, messages)
            u = usage_of(resp)
            usage.append(u)
            tr.write("assistant", turn=turn, stop_reason=resp.stop_reason, usage=u, content=list(resp.content))
            messages.append({"role": "assistant", "content": resp.content})
            if resp.stop_reason == "refusal":
                result["reason"] = f"model refusal ({getattr(getattr(resp, 'stop_details', None), 'category', None)})"
                break
            tool_uses = [b for b in resp.content if b.type == "tool_use"]
            if not tool_uses:
                if nudged:
                    result["reason"] = "ended without submit_plan"
                    break
                nudged = True
                note = ("Your reply hit the output limit. " if resp.stop_reason == "max_tokens" else "") + \
                       "Call submit_plan now with the complete plan."
                messages.append({"role": "user", "content": note})
                tr.write("harness", turn=turn, note=note)
                continue
            results = []
            done = False
            for b in tool_uses:
                args = b.input if isinstance(b.input, dict) else {}
                if b.name == "submit_plan":
                    result["submits"] += 1
                    p, cons, coerced = coerce_plan_input(args)
                    check = validate(cv, p, cons, seen)
                    tr.write("check", turn=turn, attempt=result["submits"], ok=check["ok"], errors=check["errors"],
                             input_notes=coerced)
                    if check["ok"]:
                        plan, result["status"], done = p, "ok", True
                        content, is_err = "Accepted.", False
                    elif result["submits"] == 1:
                        content = compact({"accepted": False, "errors": check["errors"],
                                           "instruction": "Fix every error and call submit_plan again with the full plan."})
                        is_err = True
                    else:
                        done = True
                        content, is_err = "Recorded.", False
                        if any(e["kind"] == "contract" for e in check["errors"]):
                            result["reason"] = "contract errors after resubmission: " + "; ".join(
                                f"{e['path']}: {e['message']}" for e in check["errors"] if e["kind"] == "contract")[:300]
                        else:
                            fixed, notes = repair(cv, p, cons, seen)
                            again = validate(cv, fixed, cons, seen)
                            tr.write("repair", turn=turn, notes=notes, ok=again["ok"], errors=again["errors"])
                            if again["ok"]:
                                plan, result["status"], result["repairs"] = fixed, "repaired", notes
                            else:
                                result["reason"] = "repair failed: " + "; ".join(e["message"] for e in again["errors"])[:300]
                    results.append({"type": "tool_result", "tool_use_id": b.id, "content": content, "is_error": is_err})
                else:
                    content, is_err, summary = run_tool(cv, b.name, args, seen)
                    seen |= _ids_in(content)
                    tr.write("tool", turn=turn, name=b.name, input=args, is_error=is_err,
                             output=content if isinstance(content, str) else summary)
                    results.append({"type": "tool_result", "tool_use_id": b.id, "content": content, "is_error": is_err})
            if done:
                break
            if turn >= config.TURN_WARNING_AT and not warned:
                warned = True
                results.append({"type": "text", "text": f"Turn budget: {config.TURN_CAP - turn} turns left. "
                                                        "Finish the analysis and call submit_plan soon."})
            messages.append({"role": "user", "content": results})
        else:
            result["reason"] = "turn cap reached"
    except Exception as e:  # API failure after SDK retries, or a harness bug: still produce a row
        result["reason"] = f"{type(e).__name__}: {str(e)[:300]}"
    if plan is not None and result["status"] in ("ok", "repaired"):
        row = plan_to_row(case_id, plan)
    else:
        result["status"] = "failed"
        row = failure_row(case_id, cv.budget, result["reason"] or "unknown error")
    result.update(row=row, usage=usage, seconds=round(time.time() - t0, 1),
                  cost_usd=round(sum(cost_of(u) for u in usage), 4), calls=len(usage))
    tr.write("final", status=result["status"], reason=result["reason"], repairs=result["repairs"],
             turns=result["turns"], calls=len(usage), cost_usd=result["cost_usd"], row=row)
    tr.close()
    return result
