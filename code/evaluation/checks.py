"""Per-case checks: evidence, reasoning and decision.

check_case returns (issues, summary). Each issue is (level, check, message); the summary holds one short
line each for Evidence, Reasoning and Decision, built from the same checks.
"""
from __future__ import annotations

import json
import re
from decimal import Decimal

from evaluation.recompute import Data, d2, min_evidence, shared_cap

TOL = Decimal("0.011")


def _ms(mm: str) -> int:
    m, s = mm.split(":")
    return int(round((int(m) * 60 + float(s)) * 1000))


def _money(x) -> str:
    x = Decimal(str(x))
    return f"${x:,.0f}" if x == x.to_integral_value() else f"${x:,.2f}"


def check_case(data: Data, case_id: str, row: dict, trace: dict, family: str):
    req = data.requests[case_id]
    as_of, campaign = req["as_of"], req["campaign_id"]
    issues: list[tuple[str, str, str]] = []
    E, W = "error", "warning"

    def add(level, check, msg):
        issues.append((level, check, msg))

    try:
        allocs = json.loads(row["allocations_json"])
        metrics = json.loads(row["decision_metrics_json"])
        creative = json.loads(row["creative_recommendations_json"])
        comps = json.loads(row["comparisons_json"])
        refs = json.loads(row["evidence_refs_json"])
        unalloc = Decimal(str(json.loads(row["unallocated_budget_usd"])))
    except (json.JSONDecodeError, KeyError, TypeError) as e:
        msg = f"row does not parse: {e}"
        return [(E, "contract", msg)], {"evidence": msg, "reasoning": "-", "decision": "-"}

    # ---- run outcome --------------------------------------------------------
    if not trace["exists"]:
        add(E, "trace", "no agent trace for this case")
    elif trace["status"] == "failed":
        add(E, "run", f"agent run failed: {trace['reason'][:160]}")
    elif trace["status"] == "repaired":
        add(W, "run", f"plan was repaired by the harness: {'; '.join(trace['repairs'])[:160]}")

    # ---- evidence -----------------------------------------------------------
    tools = trace["tools"]
    tset = set(tools)
    ev_notes = []
    if trace["exists"] and trace["status"] != "failed":
        for need in ("get_outcomes", "get_secondary"):
            if need not in tset:
                add(W, "evidence", f"{need} was never called")
                ev_notes.append(f"{need} not called")
        if allocs and "get_limits" not in tset:
            add(W, "evidence", "money was allocated without calling get_limits")
            ev_notes.append("get_limits not called")
        q = req["question"].lower()
        if data.comparisons_of(case_id) and any(w in q for w in ("test", "comparison", "a/b", "edit", "arm")) \
                and "get_ab_tests" not in tset:
            add(W, "evidence", "a completed comparison exists and the question is about a test, but get_ab_tests was never called")
            ev_notes.append("get_ab_tests not called")
        if family.split(" ")[0] in ("B2", "T12", "T13") and "view_creative" not in tset:
            add(W, "evidence", "a creative-inspection question without view_creative")
            ev_notes.append("creative never viewed")
    late = unseen = bad = 0
    for e in refs:
        sid = e.get("source_id", "")
        why = data.source_check(sid, case_id, req)
        if why:
            add(E, "citation", f"{sid}: {why}")
            late += "after as_of" in why
            bad += "after as_of" not in why
        elif trace["exists"] and sid not in trace["seen_ids"]:
            add(W, "citation", f"{sid} never appeared in a tool result")
            unseen += 1
    distinct = sorted(set(tools))
    views = len(trace.get("creative_views", []))
    evidence = (f"{len(tools)} tool calls in {trace['turns']} turns ({', '.join(t.replace('get_', '') for t in distinct) or 'none'}"
                f"{f'; {views} creative views' if views else ''}). Cited {len(refs)} records: "
                f"{len(refs) - unseen - late - bad} fetched in the trace, {unseen} not fetched, {late} after the cutoff, {bad} not in this case."
                + (f" Gaps: {', '.join(ev_notes)}." if ev_notes else ""))
    if not trace["exists"] or trace["status"] == "failed":
        evidence = f"Run {'missing' if not trace['exists'] else 'failed'}: {trace.get('reason', '')[:120]}. " + evidence

    # ---- decision -----------------------------------------------------------
    scopes = data.scopes(case_id)
    budget = Decimal(req["budget_usd"])
    total = sum((Decimal(str(a["allocation_usd"])) for a in allocs), Decimal(0))
    budget_ok = (total + unalloc).quantize(Decimal("0.01")) == budget.quantize(Decimal("0.01")) and unalloc >= 0
    if not budget_ok:
        add(E, "budget", f"allocations {total} + unallocated {unalloc} != budget {budget}")
    delivs = data.deliveries(case_id, as_of)
    per_scope: dict[str, Decimal] = {}
    n_elig = n_cap = n_sec = 0
    n_min = min_evidence(req["question"])
    min_ok = True
    for a in allocs:
        ad, sid, amt = a["ad_variant_id"], a["scope"]["scope_id"], Decimal(str(a["allocation_usd"]))
        sc = scopes.get(sid)
        if not sc:
            add(E, "eligibility", f"{sid} is not a scope of this case")
            continue
        ok_e = True
        if not sc["eligible"]:
            add(E, "eligibility", f"{sid} is ineligible but funded")
            ok_e = False
        if not data.client_ad(ad, campaign):
            add(E, "eligibility", f"{ad} is not a client ad of {campaign}")
            ok_e = False
        n_elig += ok_e
        cap = data.binding_cap(sc, sid, ad, as_of)
        if cap is not None and amt > cap:
            add(E, "cap", f"{ad} in {sid}: {amt} > binding cap {cap}")
        else:
            n_cap += 1
        per_scope[sid] = per_scope.get(sid, Decimal(0)) + amt
        ds = [d for d in delivs if d["ad_id"] == ad and d["scope_id"] == sid]
        states = [data.secondary_state(d["delivery_id"], req) for d in ds]
        if ds and not any(s["status"] == "confirmed" and s["meets"] for s in states):
            add(E, "secondary", f"funded {ad} in {sid} has no confirmed passing {req['secondary_metric']} at the cutoff")
        else:
            n_sec += 1
        if n_min is not None:
            confirmed = sum((data.latest_outcome(d["delivery_id"], req["success_event"], as_of) or (None, 0))[1] or 0 for d in ds)
            if confirmed < n_min:
                add(E, "min_evidence", f"funded {ad} in {sid} has {confirmed} confirmed outcomes; the question requires {n_min}")
                min_ok = False
    scope_ok = True
    for sid, tot in per_scope.items():
        cap = scopes.get(sid, {}).get("cap")
        if cap is not None and tot > Decimal(str(cap)):
            add(E, "scope_cap", f"{sid} total {tot} > scope cap {cap}")
            scope_ok = False
    extra = []
    sc_rule = shared_cap(req["question"], as_of)
    if sc_rule:
        ads, cap = sc_rule
        tot = sum((Decimal(str(a["allocation_usd"])) for a in allocs if a["ad_variant_id"] in ads), Decimal(0))
        if tot > cap:
            add(E, "shared_cap", f"{'+'.join(ads)} total {tot} > shared cap {cap} stated in the question")
        extra.append(f"shared cap {_money(cap)} for {'+'.join(ads)}: {_money(tot)} {'ok' if tot <= cap else 'EXCEEDED'}")
    if n_min is not None:
        extra.append(f"minimum {n_min} confirmed outcomes per funded option: {'met' if min_ok else 'NOT met'}")
    n = len(allocs)
    sec_txt = f"{req['secondary_metric']} {req['secondary_operator']} {req['secondary_limit_pct']}%"
    if n:
        decision = (f"Funded {n} allocation{'s' * (n != 1)} totalling {_money(total)} of {_money(budget)} ({_money(unalloc)} unallocated). "
                    f"Eligible scope and client ad: {n_elig}/{n}; within binding cap: {n_cap}/{n}; scope totals {'ok' if scope_ok else 'EXCEEDED'}; "
                    f"budget {'reconciles' if budget_ok else 'DOES NOT reconcile'}; confirmed passing {sec_txt}: {n_sec}/{n}.")
    else:
        decision = (f"Nothing funded; {_money(unalloc)} of {_money(budget)} left unallocated "
                    f"(budget {'reconciles' if budget_ok else 'DOES NOT reconcile'}).")
    if extra:
        decision += " " + "; ".join(extra) + "."

    # ---- reasoning: recompute single-delivery metric rows --------------------
    n_rows = n_checked = st_ok = val_ok = 0
    for m in metrics:
        ad, sid = m.get("ad_variant_id"), (m.get("scope") or {}).get("scope_id")
        ds = [d for d in delivs if d["ad_id"] == ad and d["scope_id"] == sid]
        sec = m.get("secondary") or {}
        n_rows += 1
        if sid in scopes and not scopes[sid]["eligible"]:
            continue
        if sec.get("operator") != req["secondary_operator"] or Decimal(str(sec.get("limit", "-1"))) != Decimal(req["secondary_limit_pct"]):
            add(E, "metric_limit", f"{ad}@{sid}: secondary operator/limit differ from the request")
        if len(ds) != 1:
            continue
        n_checked += 1
        row_status_ok = row_val_ok = True
        st = data.secondary_state(ds[0]["delivery_id"], req)
        if sec.get("status") != st["status"]:
            add(E, "metric_status", f"{ad}@{sid}: secondary status {sec.get('status')} but data says {st['status']}")
            row_status_ok = False
        elif st["status"] == "confirmed":
            if sec.get("value") is None or abs(Decimal(str(sec["value"])) - st["value"]) > TOL:
                add(W, "metric_value", f"{ad}@{sid}: secondary {sec.get('value')} vs recomputed {st['value']}")
                row_val_ok = False
            if sec.get("meets_limit") is not st["meets"]:
                add(E, "metric_status", f"{ad}@{sid}: meets_limit {sec.get('meets_limit')} vs recomputed {st['meets']}")
                row_status_ok = False
        o = data.latest_outcome(ds[0]["delivery_id"], req["success_event"], as_of)
        prim = m.get("primary") or {}
        if o and req["objective"] == "cost_per_outcome" and prim.get("status") == "confirmed":
            if o[1] is None:
                add(E, "metric_status", f"{ad}@{sid}: primary confirmed but the latest outcome is pending")
                row_status_ok = False
            elif o[1] > 0 and (prim.get("value") is None or abs(Decimal(str(prim["value"])) - d2(Decimal(str(ds[0]["spend"])) / o[1])) > TOL):
                add(W, "metric_value", f"{ad}@{sid}: cost per outcome {prim.get('value')} vs recomputed {d2(Decimal(str(ds[0]['spend'])) / o[1])}")
                row_val_ok = False
        if o and prim.get("status") != "projected" and m.get("qualifying_outcomes") is not None and o[1] is not None \
                and m["qualifying_outcomes"] != o[1]:
            add(W, "metric_value", f"{ad}@{sid}: qualifying_outcomes {m['qualifying_outcomes']} vs latest report {o[1]}")
            row_val_ok = False
        st_ok += row_status_ok
        val_ok += row_val_ok
    reasoning = (f"Recomputed {n_checked} of {n_rows} metric rows from the raw reports: statuses match {st_ok}/{n_checked}, "
                 f"values match {val_ok}/{n_checked}.")

    # ---- reasoning: comparisons, tests and creative references --------------
    known = data.comparisons_of(case_id)
    analyzed = [c for c in comps if c.get("status") == "analyzed"]
    proposed = [c for c in comps if c.get("status") == "proposed"]
    parts = []
    for c in analyzed:
        ok = c.get("comparison_id") in known
        if not ok:
            add(E, "comparison", f"analyzed comparison {c.get('comparison_id')} is not a test of this case")
        parts.append(f"analyzed {c.get('comparison_id')} ({'a test of this case' if ok else 'NOT a test of this case'})")
    for c in proposed:
        txt = f"proposed test ({len(c.get('arms') or [])} arms, rule {'present' if c.get('decision_rule') else 'MISSING'}"
        if isinstance(c.get("estimated_cost_usd"), (int, float)):
            avail = c.get("available_for_test_usd")
            if avail is not None and Decimal(str(avail)) != unalloc:
                add(E, "test_budget", f"available_for_test_usd {avail} != unallocated {unalloc}")
            fits = Decimal(str(c["estimated_cost_usd"])) <= unalloc
            if isinstance(c.get("fits_budget"), bool) and c["fits_budget"] != fits:
                add(E, "test_budget", "fits_budget contradicts the cost and the money left")
            txt += f"; cost {_money(c['estimated_cost_usd'])} vs {_money(unalloc)} left: {'fits' if fits else 'does not fit'}"
        if c.get("result_date"):
            rd = str(c["result_date"])
            if rd < as_of:
                add(E, "test_timing", f"result date {rd} is before the cutoff {as_of}")
            txt += f"; results {rd}{'' if c.get('fits_deadline') is None else (', meets deadline' if c['fits_deadline'] else ', misses deadline')}"
        parts.append(txt + ")")
    cited = {e.get("source_id") for e in refs}
    seg_ok = seg_n = 0
    for cr in creative:
        ref, src = str(cr.get("reference") or ""), cr.get("source_id") or ""
        m = re.fullmatch(r"\s*(\d{2}:\d{2}(?:\.\d+)?)\s*[–-]\s*(\d{2}:\d{2}(?:\.\d+)?)\s*", ref)
        if m and src.startswith("video-segment_"):
            seg_n += 1
            win = data.segment_window(src)
            good = True
            if win and (abs(_ms(m.group(1)) - win[0]) > 50 or abs(_ms(m.group(2)) - win[1]) > 50):
                add(W, "creative_ref", f"{ref} does not match {src} window {win}")
                good = False
            if src not in cited:
                add(W, "creative_ref", f"{src} is not cited in evidence_refs")
                good = False
            seg_ok += good
    if creative:
        parts.append(f"{len(creative)} creative recommendation{'s' * (len(creative) != 1)}"
                     + (f", segment references valid {seg_ok}/{seg_n}" if seg_n else ""))
    reasoning += " " + ("; ".join(parts) + "." if parts else "No tests or creative recommendations.")
    return issues, {"evidence": evidence, "reasoning": reasoning, "decision": decision}


def verdict(issues: list[tuple[str, str, str]]) -> str:
    if any(i[0] == "error" for i in issues):
        return "fail"
    if any(i[0] == "warning" for i in issues):
        return "pass_with_warnings"
    return "pass"
