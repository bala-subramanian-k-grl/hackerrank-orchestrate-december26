"""The get_* tools. Each takes the case's CaseView and the model's (optional) filters."""
from __future__ import annotations

from agent.data.case_view import BLOCK_RE, CaseView, dec, media_list, money, num_out, pct2


def _filter(items, key, wanted):
    return [x for x in items if not wanted or x[key] in set(wanted)]


def _ad_kind(ad: dict) -> str:
    m = media_list(ad)
    if not m:
        return "text"
    if len(m) > 1:
        return "carousel"
    return m[0]["kind"]


def get_request(cv: CaseView, **_) -> dict:
    return cv.request()


def get_brief(cv: CaseView, **_) -> dict:
    return cv.brief()


def get_scopes(cv: CaseView, include_ineligible: bool = True, **_) -> dict:
    rows = [cv.scope_entry(s) for s in cv.scopes.values() if include_ineligible or s["eligible"]]
    return {"scopes": rows}


def get_deliveries(cv: CaseView, scope_ids=None, ad_ids=None, **_) -> dict:
    ds = _filter(_filter(list(cv.deliveries.values()), "scope_id", scope_ids), "ad_id", ad_ids)
    keys = ["delivery_id", "scope_id", "ad_id", "delivery_date", "impressions", "clicks",
            "interactions", "video_starts", "spend_usd"]
    return {"deliveries": [{k: d[k] for k in keys} for d in sorted(ds, key=lambda d: d["delivery_id"])],
            "note": "interactions is not a click count; video_starts null means not a video ad"}


def get_ads(cv: CaseView, ad_ids=None, **_) -> dict:
    wanted = set(ad_ids or cv.case_ads)
    out, errors = [], []
    for aid in sorted(wanted):
        a = cv.s.ads.get(aid)
        if not a or a["campaign_id"] != cv.campaign_id or a["ad_source"] != "campaign":
            errors.append(f"{aid}: not a client ad of {cv.campaign_id} (peer ads: use get_peers)")
            continue
        out.append({"ad_id": aid, "brand": a["brand"], "kind": _ad_kind(a), "ad_copy": a["ad_copy"],
                    "cta": a["cta"], "media": media_list(a), "ran_in_this_case": aid in cv.case_ads})
    res = {"ads": out}
    if errors:
        res["errors"] = errors
    return res


def get_outcomes(cv: CaseView, delivery_ids=None, events=None, include_history: bool = False, **_) -> dict:
    out = []
    for did in sorted(delivery_ids or cv.deliveries):
        d = cv.deliveries.get(did)
        if not d:
            out.append({"delivery_id": did, "error": "not a delivery of this case (peers: use get_peers)"})
            continue
        for ev, rows in sorted(cv.outcome_series(did).items()):
            if events and ev not in events:
                continue
            out.append(cv.outcome_entry(d, ev, rows, include_history))
    return {"success_event": cv.success_event, "outcomes": out,
            "note": "Only stage 'outcome' rows of the success_event are qualifying outcomes. count null = pending."}


def get_secondary(cv: CaseView, delivery_ids=None, metric=None, all_metrics: bool = False, **_) -> dict:
    out = []
    for did in sorted(delivery_ids or cv.deliveries):
        d = cv.deliveries.get(did)
        if not d:
            out.append({"delivery_id": did, "error": "not a delivery of this case (peers: use get_peers)"})
            continue
        series = cv.secondary_series(did)
        if all_metrics:
            for m, rows in sorted(series.items()):
                out.append(cv.secondary_entry(d, m, rows))
            if cv.metric not in series:
                out.append(cv.secondary_entry(d, cv.metric, None))
        else:
            m = metric or cv.metric
            out.append(cv.secondary_entry(d, m, series.get(m)))
    return {"limit": {"metric": cv.metric, "operator": cv.op, "limit_pct": float(cv.limit)}, "secondary": out}


def get_limits(cv: CaseView, scope_ids=None, ad_ids=None, **_) -> dict:
    pairs = set()
    for sid in cv.scopes:
        for l in cv.s.limits_by_scope.get(sid, []):
            if cv.known(l["reported_on"]):
                pairs.add((sid, l["ad_id"]))
    for d in cv.deliveries.values():
        pairs.add((d["scope_id"], d["ad_id"]))
    out = []
    for sid, aid in sorted(pairs):
        if (scope_ids and sid not in scope_ids) or (ad_ids and aid not in ad_ids):
            continue
        st = cv.limit_state(sid, aid)
        sc = cv.scopes[sid]
        e = {"scope_id": sid, "ad_id": aid, "scope_eligible": bool(sc["eligible"]),
             "scope_cap_usd": money(dec(sc["max_spend_usd"])),
             "in_force": cv.limit_row_out(st["in_force"]) if st["in_force"] else None,
             "binding_cap_usd": money(cv.binding_cap(sid, aid)) if sc["eligible"] else 0}
        if st["in_force"] is None:
            e["note"] = "no ad limit in force: only the scope cap applies" if sc["eligible"] else "ineligible scope"
        if st["superseded"]:
            e["superseded"] = [cv.limit_row_out(l) for l in st["superseded"]]
        if st["future"]:
            e["future"] = [{**cv.limit_row_out(l),
                            "takes_effect": "after_deadline" if l["effective_on"] > cv.deadline else "before_deadline"}
                           for l in st["future"]]
        texts = [l["reason"] for l in [st["in_force"], *st["superseded"]] if l]
        if any(BLOCK_RE.search(t or "") for t in texts):
            e["block_booking_hint"] = True
        out.append(e)
    return {"as_of": cv.as_of, "decision_deadline": cv.deadline, "limits": out,
            "note": "binding_cap_usd = min(scope cap, ad limit in force); null = no cap stated (budget bounds it). "
                    "Future rows are not spendable now. Scope caps are totals across ads."}


def _delivery_results(cv: CaseView, did: str) -> dict:
    d = cv.deliveries.get(did) or cv.peer_deliveries.get(did)
    if not d:
        return {"delivery_id": did, "note": "not visible at the cutoff"}
    o = cv.success_latest(did)
    sec = cv.secondary_latest(did)
    return {"delivery_id": did, "scope_id": d["scope_id"], "ad_id": d["ad_id"], "delivery_date": d["delivery_date"],
            "spend_usd": d["spend_usd"], "clicks": d["clicks"],
            "success_outcome": None if not o else {"report_id": o["report_id"], "count": o["count"],
                                                   "status": "pending" if o["count"] is None else "confirmed",
                                                   **({"settles_on": o["settles_on"]} if o["settles_on"] else {}),
                                                   **({"measurement_definition": o["measurement_definition"]} if o["measurement_definition"] else {})},
            "secondary": {k: sec.get(k) for k in ("report_id", "numerator", "denominator", "value_pct", "status", "meets_limit", "settles_on") if k in sec}}


def get_ab_tests(cv: CaseView, comparison_ids=None, **_) -> dict:
    comps = sorted({r["comparison_id"] for did in cv.deliveries
                    for r in [cv.s.ab_by_delivery.get(did)] if r and cv.known(r["reported_on"])})
    out = []
    for cid in comps:
        if comparison_ids and cid not in comparison_ids:
            continue
        rows = cv.s.ab_by_comparison[cid]
        arms = {}
        for r in sorted(rows, key=lambda r: (r["arm_id"], r["delivery_id"])):
            arm = arms.setdefault(r["arm_id"], {"arm_id": r["arm_id"], "assignment_method": r["assignment_method"],
                                                "changed_element": r["changed_element"], "held_fixed": r["held_fixed"],
                                                "deliveries": []})
            for k in ("assignment_method", "changed_element", "held_fixed"):
                if r[k] != arm[k]:
                    arm.setdefault(f"{k}_by_delivery", {})[r["delivery_id"]] = r[k]
            arm["deliveries"].append(_delivery_results(cv, r["delivery_id"]))
        out.append({"comparison_id": cid, "reported_on": max(r["reported_on"] for r in rows), "arms": list(arms.values())})
    return {"comparisons": out, "note": "Pool an arm's deliveries only if the assignment supports it."}


def _mmss(ms: int) -> str:
    return f"{ms // 60000:02d}:{(ms % 60000) / 1000:06.3f}".rstrip("0").rstrip(".")


def get_video_segments(cv: CaseView, delivery_ids=None, **_) -> dict:
    out = []
    pool = {**cv.deliveries, **cv.peer_deliveries}
    for did in sorted(delivery_ids or pool):
        segs = sorted([s for s in cv.s.segments_by_delivery.get(did, []) if cv.known(s["reported_on"])],
                      key=lambda s: s["segment_start_ms"])
        if not segs or did not in pool:
            continue
        d = pool[did]
        ad = cv.s.ads[d["ad_id"]]
        out.append({
            "delivery_id": did, "ad_id": d["ad_id"], "scope_id": d["scope_id"],
            "media_path": (ad["media_path"] or "").split("\n")[0],
            "played_window_ms": [segs[0]["segment_start_ms"], segs[-1]["segment_end_ms"]],
            "segments": [{"segment_report_id": s["segment_report_id"], "start_ms": s["segment_start_ms"],
                          "end_ms": s["segment_end_ms"],
                          "range": f"{_mmss(s['segment_start_ms'])}–{_mmss(s['segment_end_ms'])}",
                          "playbacks_at_start": s["playbacks_at_start"], "playbacks_at_end": s["playbacks_at_end"],
                          "dropoff_pct": num_out(pct2(s["playbacks_at_start"] - s["playbacks_at_end"], s["playbacks_at_start"])),
                          "cta_clicks": s["cta_clicks"], "reported_on": s["reported_on"]} for s in segs]})
    return {"videos": out, "note": "Times are on the original video file's clock. Segments guide what to test; "
                                   "qualifying outcomes decide what to fund."}


def get_peers(cv: CaseView, **_) -> dict:
    out = []
    for aid, a in sorted(cv.peer_ads.items()):
        ds = []
        for d in sorted((d for d in cv.peer_deliveries.values() if d["ad_id"] == aid), key=lambda d: d["delivery_id"]):
            sc = cv.s.scopes[d["scope_id"]]
            ds.append({
                "delivery_id": d["delivery_id"], "delivery_date": d["delivery_date"],
                "scope": {k: sc[k] for k in ("scope_id", "country", "region", "audience", "platform", "channel",
                                             "device", "os", "language", "age_band")},
                "impressions": d["impressions"], "clicks": d["clicks"], "interactions": d["interactions"],
                "video_starts": d["video_starts"], "spend_usd": d["spend_usd"],
                "outcomes": [cv.outcome_entry(d, ev, rows, True) for ev, rows in sorted(cv.outcome_series(d["delivery_id"]).items())],
                "secondary": [cv.secondary_entry(d, m, rows) for m, rows in sorted(cv.secondary_series(d["delivery_id"]).items())],
            })
        out.append({"ad_id": aid, "brand": a["brand"], "fundable": False, "kind": _ad_kind(a),
                    "ad_copy": a["ad_copy"], "cta": a["cta"], "media": media_list(a), "deliveries": ds})
    return {"peers": out, "note": "Peers are benchmarks only, never funded. Check goal, audience, window and "
                                  "measurement_definition before comparing. Clicks are not outcomes."}


DATA_TOOLS = {
    "get_request": get_request, "get_brief": get_brief, "get_scopes": get_scopes,
    "get_deliveries": get_deliveries, "get_ads": get_ads, "get_outcomes": get_outcomes,
    "get_secondary": get_secondary, "get_limits": get_limits, "get_ab_tests": get_ab_tests,
    "get_video_segments": get_video_segments, "get_peers": get_peers,
}
