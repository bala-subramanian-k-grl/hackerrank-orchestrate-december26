"""One request's data exactly as it stood at its as_of cutoff.

Every rule about dates, snapshots, statuses and caps lives here, so the tools
and the validator apply them the same way.
"""
from __future__ import annotations

import re
from decimal import ROUND_HALF_EVEN, Decimal

from agent.data.store import Store

ID_RE = re.compile(r"\b(?:case|campaign|scope|delivery|ad|outcome-report|secondary-report|ad-limit|ab-test|video-segment)_\d+\b")
BLOCK_RE = re.compile(r"indivisib|no partial|full \$[\d.,]+ (?:booking|block|reservation|placement)|"
                      r"one (?:block|booking)|all-or-nothing|whole (?:booking|block)", re.I)


def dec(x) -> Decimal | None:
    return None if x is None or x == "" else Decimal(str(x))


def money(x: Decimal | None):
    """Decimal → int when whole, else float with 2 decimals (JSON friendly)."""
    if x is None:
        return None
    q = Decimal(x).quantize(Decimal("0.01"), rounding=ROUND_HALF_EVEN)
    return int(q) if q == q.to_integral_value() else float(q)


def pct2(num, den) -> Decimal | None:
    if num is None or not den:
        return None
    return (Decimal(num) * 100 / Decimal(den)).quantize(Decimal("0.01"), rounding=ROUND_HALF_EVEN)


def num_out(x: Decimal | None):
    if x is None:
        return None
    return int(x) if x == x.to_integral_value() else float(x)


def norm_dash(s: str | None) -> str | None:
    return s.replace("–", "-").replace("—", "-") if s else s


def media_list(ad: dict) -> list[dict]:
    out = []
    for p in (ad.get("media_path") or "").split("\n"):
        p = p.strip()
        if p:
            out.append({"path": p, "kind": "video" if p.lower().endswith(".mp4") else "image"})
    return out


class CaseView:
    def __init__(self, store: Store, case_id: str):
        self.s = store
        self.case_id = case_id
        self.req = store.requests[case_id]
        r = self.req
        self.as_of = r["as_of"]
        self.deadline = r["decision_deadline"]
        self.campaign_id = r["campaign_id"]
        self.budget = dec(r["budget_usd"])
        self.success_event = r["success_event"]
        self.metric = r["secondary_metric"]
        self.op = r["secondary_operator"]
        self.limit = dec(r["secondary_limit_pct"])
        self.scopes = {x["scope_id"]: x for x in store.scopes_by_case[case_id]}
        self.deliveries = {d["delivery_id"]: d for sid in self.scopes
                           for d in store.deliveries_by_scope[sid] if self.known(d["delivery_date"])}
        self.peer_ads = {a["ad_id"]: a for a in store.peer_ads_by_campaign[self.campaign_id]}
        self.peer_deliveries = {d["delivery_id"]: d for aid in self.peer_ads
                                for d in store.deliveries_by_ad[aid] if self.known(d["delivery_date"])}
        ads = {d["ad_id"] for d in self.deliveries.values()}
        for sid in self.scopes:
            ads |= {l["ad_id"] for l in store.limits_by_scope[sid] if self.known(l["reported_on"])}
        self.case_ads = ads

    # ---- dates -------------------------------------------------------------
    def known(self, date: str | None) -> bool:
        return bool(date) and date <= self.as_of

    # ---- request -----------------------------------------------------------
    def request(self) -> dict:
        r = self.req
        return {
            "case_id": self.case_id, "campaign_id": self.campaign_id, "as_of": self.as_of,
            "decision_deadline": self.deadline, "budget_usd": money(self.budget), "objective": r["objective"],
            "success_event": self.success_event,
            "outcome_value_usd": money(dec(r["outcome_value_usd"])),
            "incentive_cost_usd": num_out(dec(r["incentive_cost_usd"])),
            "secondary": {"metric": self.metric, "operator": self.op, "limit_pct": num_out(self.limit)},
            "question": r["question"],
        }

    def brief(self) -> dict:
        b = self.s.briefs.get(self.campaign_id, {"file": None, "text": "(no brief found)"})
        return {"campaign_id": self.campaign_id, "file": b["file"], "text": b["text"]}

    # ---- scopes and caps ---------------------------------------------------
    def scope_cap(self, scope_id: str) -> Decimal | None:
        return dec(self.scopes[scope_id]["max_spend_usd"]) if scope_id in self.scopes else None

    def scope_entry(self, sc: dict) -> dict:
        cap = dec(sc["max_spend_usd"])
        if not sc["eligible"]:
            note = "ineligible: must not be funded"
        elif cap is None:
            note = "no scope-level cap; check ad limits"
        elif cap == 0:
            note = "scope cap used up"
        else:
            note = "scope cap is the total across all ads in this scope"
        age = sc["age_band"]
        return {
            "scope_id": sc["scope_id"], "country": sc["country"], "region": sc["region"],
            "audience": sc["audience"], "platform": sc["platform"], "channel": sc["channel"],
            "device": sc["device"], "os": sc["os"], "language": sc["language"],
            "age_band": norm_dash(age) if norm_dash(age) == age else f"{norm_dash(age)} (written '{age}')",
            "eligible": bool(sc["eligible"]), "scope_cap_usd": money(cap), "cap_note": note,
        }

    def limit_rows(self, scope_id: str, ad_id: str) -> list[dict]:
        rows = [l for l in self.s.limits_by_scope.get(scope_id, [])
                if l["ad_id"] == ad_id and self.known(l["reported_on"])]
        return sorted(rows, key=lambda l: (l["effective_on"], l["reported_on"], l["limit_id"]))

    def limit_state(self, scope_id: str, ad_id: str) -> dict:
        rows = self.limit_rows(scope_id, ad_id)
        active = [l for l in rows if l["effective_on"] <= self.as_of]
        future = [l for l in rows if l["effective_on"] > self.as_of]
        in_force = active[-1] if active else None
        return {"in_force": in_force, "superseded": active[:-1], "future": future}

    def binding_cap(self, scope_id: str, ad_id: str) -> Decimal | None:
        caps = [c for c in (self.scope_cap(scope_id),) if c is not None]
        st = self.limit_state(scope_id, ad_id)
        if st["in_force"] is not None:
            caps.append(dec(st["in_force"]["max_spend_usd"]))
        return min(caps) if caps else None

    @staticmethod
    def limit_row_out(l: dict) -> dict:
        return {"limit_id": l["limit_id"], "max_spend_usd": money(dec(l["max_spend_usd"])),
                "remaining_capacity": l["remaining_capacity"], "effective_on": l["effective_on"],
                "reported_on": l["reported_on"], "reason": l["reason"]}

    # ---- outcomes ----------------------------------------------------------
    def outcome_series(self, delivery_id: str) -> dict[str, list[dict]]:
        groups: dict[str, list[dict]] = {}
        for o in self.s.outcomes_by_delivery.get(delivery_id, []):
            if self.known(o["reported_on"]):
                groups.setdefault(o["event"], []).append(o)
        for v in groups.values():
            v.sort(key=lambda o: (o["reported_on"], o["report_id"]))
        return groups

    def success_latest(self, delivery_id: str) -> dict | None:
        rows = self.outcome_series(delivery_id).get(self.success_event)
        return rows[-1] if rows else None

    def outcome_entry(self, d: dict, event: str, rows: list[dict], history: bool) -> dict:
        o = rows[-1]
        e = {"delivery_id": d["delivery_id"], "ad_id": d["ad_id"], "scope_id": d["scope_id"],
             "event": event, "stage": o["stage"], "is_success_event": event == self.success_event,
             "report_id": o["report_id"], "count": o["count"],
             "status": "pending" if o["count"] is None else "confirmed", "reported_on": o["reported_on"]}
        if event == self.success_event:
            e["spend_usd"] = num_out(dec(d["spend_usd"]))
            if o["count"]:
                e["cost_per_outcome"] = money(dec(d["spend_usd"]) / Decimal(o["count"]))
        if o["settles_on"]:
            e["settles_on"] = o["settles_on"]
        if o["measurement_definition"]:
            e["measurement_definition"] = o["measurement_definition"]
        if len(rows) > 1:
            e["earlier_snapshots"] = [
                {"report_id": x["report_id"], "count": x["count"], "reported_on": x["reported_on"],
                 **({"measurement_definition": x["measurement_definition"]} if history and x["measurement_definition"] else {})}
                for x in rows[:-1]]
        return e

    # ---- secondary ---------------------------------------------------------
    def meets(self, value: Decimal | None) -> bool | None:
        if value is None:
            return None
        return value <= self.limit if self.op == "<=" else value >= self.limit

    def secondary_series(self, delivery_id: str) -> dict[str, list[dict]]:
        groups: dict[str, list[dict]] = {}
        for r in self.s.secondary_by_delivery.get(delivery_id, []):
            if self.known(r["reported_on"]):
                groups.setdefault(r["metric"], []).append(r)
        for v in groups.values():
            v.sort(key=lambda r: (r["reported_on"], r["report_id"]))
        return groups

    def secondary_entry(self, d: dict, metric: str, rows: list[dict] | None) -> dict:
        base = {"delivery_id": d["delivery_id"], "ad_id": d["ad_id"], "scope_id": d["scope_id"], "metric": metric}
        if not rows:
            return {**base, "status": "unavailable", "value_pct": None, "meets_limit": None,
                    "note": "no report known at the cutoff"}
        r = rows[-1]
        pending = r["numerator"] is None
        value = None if pending else pct2(r["numerator"], r["denominator"])
        status = "pending" if pending else ("unavailable" if value is None else "confirmed")
        e = {**base, "report_id": r["report_id"], "numerator": r["numerator"], "denominator": r["denominator"],
             "value_pct": num_out(value), "window_days": r["window_days"], "status": status,
             "reported_on": r["reported_on"]}
        if r["settles_on"]:
            e["settles_on"] = r["settles_on"]
        if metric == self.metric:
            e["meets_limit"] = self.meets(value) if status == "confirmed" else None
        if len(rows) > 1:
            e["earlier_snapshots"] = [{"report_id": x["report_id"], "numerator": x["numerator"],
                                       "denominator": x["denominator"], "reported_on": x["reported_on"]}
                                      for x in rows[:-1]]
        return e

    def secondary_latest(self, delivery_id: str) -> dict:
        d = self.deliveries.get(delivery_id) or self.peer_deliveries[delivery_id]
        return self.secondary_entry(d, self.metric, self.secondary_series(delivery_id).get(self.metric))

    # ---- citations ---------------------------------------------------------
    def source_status(self, sid: str) -> str | None:
        """None if the ID may be cited in this case; otherwise the reason it may not."""
        s = self.s
        all_deliv = self.deliveries.keys() | self.peer_deliveries.keys()
        prefix = sid.rsplit("_", 1)[0]
        if sid == self.case_id or sid == self.campaign_id:
            return None
        if prefix == "case":
            return "another case"
        if prefix == "campaign":
            return "another campaign"
        if prefix == "scope":
            if sid in self.scopes or any(d["scope_id"] == sid for d in self.peer_deliveries.values()):
                return None
            return "unknown" if sid not in s.scopes else "not in this case"
        if prefix == "delivery":
            if sid in all_deliv:
                return None
            if sid in s.deliveries and s.deliveries[sid]["scope_id"] in self.scopes:
                return "published after as_of"
            return "unknown" if sid not in s.deliveries else "not in this case"
        if prefix == "ad":
            a = s.ads.get(sid)
            if not a:
                return "unknown"
            return None if a["campaign_id"] == self.campaign_id else "another campaign's ad"
        table, owner = {
            "outcome-report": (s.outcomes, "delivery_id"), "secondary-report": (s.secondary, "delivery_id"),
            "video-segment": (s.segments, "delivery_id"), "ad-limit": (s.limits, "scope_id"),
        }.get(prefix, (None, None))
        if table is not None:
            row = table.get(sid)
            if not row:
                return "unknown"
            mine = row[owner] in (self.scopes if owner == "scope_id" else all_deliv) or (
                owner == "delivery_id" and s.deliveries.get(row["delivery_id"], {}).get("scope_id") in self.scopes)
            if not mine:
                return "not in this case"
            return None if self.known(row["reported_on"]) else "published after as_of"
        if prefix == "ab-test":
            rows = s.ab_by_comparison.get(sid)
            if not rows:
                return "unknown"
            if not any(r["delivery_id"] in all_deliv for r in rows):
                return "not in this case"
            return None if all(self.known(r["reported_on"]) for r in rows) else "published after as_of"
        return "unknown ID format"
