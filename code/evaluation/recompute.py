"""Independent recomputation from the raw dataset with plain SQL.

Deliberately does not import agent.data or agent.tools: the evaluator must not
share the agent's code path for numbers, dates or caps.
"""
from __future__ import annotations

import csv
import re
import sqlite3
from decimal import ROUND_HALF_EVEN, Decimal
from pathlib import Path

TABLES = ["ads", "case_scopes", "delivery_report", "outcome_reports",
          "secondary_reports", "ad_limits", "ab_tests", "video_segment_metrics"]


def d2(x) -> Decimal:
    return Decimal(str(x)).quantize(Decimal("0.01"), rounding=ROUND_HALF_EVEN)


class Data:
    def __init__(self, dataset_dir: Path):
        self.dir = Path(dataset_dir)
        self.db = sqlite3.connect(":memory:", check_same_thread=False)  # read-only; judge threads use it under a lock
        for t in TABLES:
            self.db.execute("ATTACH DATABASE ? AS " + "db_" + t, (str(self.dir / f"{t}.sqlite"),))
        self.requests: dict[str, dict] = {}
        self.order: dict[str, list[str]] = {}
        for fname, label in [("marketing_requests.csv", "scored"), ("sample_marketing_requests.csv", "sample")]:
            with open(self.dir / fname, encoding="utf-8", newline="") as f:
                rows = list(csv.DictReader(f))
            self.order[label] = [r["case_id"] for r in rows]
            for r in rows:
                self.requests[r["case_id"]] = r

    def q(self, sql: str, *args) -> list[tuple]:
        return self.db.execute(sql, args).fetchall()

    # ---- case structure ----------------------------------------------------
    def scopes(self, case_id: str) -> dict[str, dict]:
        return {r[0]: {"eligible": r[1], "cap": r[2], "region": r[3]} for r in
                self.q("SELECT scope_id, eligible, max_spend_usd, region FROM case_scopes WHERE case_id = ?", case_id)}

    def deliveries(self, case_id: str, as_of: str) -> list[dict]:
        rows = self.q("""SELECT d.delivery_id, d.scope_id, d.ad_id, d.spend_usd FROM delivery_report d
                         JOIN case_scopes s ON s.scope_id = d.scope_id
                         WHERE s.case_id = ? AND d.delivery_date <= ?""", case_id, as_of)
        return [{"delivery_id": r[0], "scope_id": r[1], "ad_id": r[2], "spend": r[3]} for r in rows]

    def client_ad(self, ad_id: str, campaign_id: str) -> bool:
        return bool(self.q("SELECT 1 FROM ads WHERE ad_id = ? AND campaign_id = ? AND ad_source = 'campaign'", ad_id, campaign_id))

    # ---- latest snapshots --------------------------------------------------
    def latest_outcome(self, delivery_id: str, event: str, as_of: str):
        # Dashboard exports and placeholders are not qualifying counts (their definitions say so), so they never
        # replace a signed snapshot.
        r = self.q("""SELECT report_id, count, reported_on, settles_on FROM outcome_reports
                      WHERE delivery_id = ? AND event = ? AND stage = 'outcome' AND reported_on <= ?
                        AND COALESCE(measurement_definition, '') NOT LIKE 'Operational dashboard%'
                        AND COALESCE(measurement_definition, '') NOT LIKE 'Dashboard placeholder%'
                      ORDER BY reported_on DESC, report_id DESC LIMIT 1""", delivery_id, event, as_of)
        return r[0] if r else None

    def latest_secondary(self, delivery_id: str, metric: str, as_of: str):
        r = self.q("""SELECT report_id, numerator, denominator, reported_on FROM secondary_reports
                      WHERE delivery_id = ? AND metric = ? AND reported_on <= ?
                      ORDER BY reported_on DESC, report_id DESC LIMIT 1""", delivery_id, metric, as_of)
        return r[0] if r else None

    def secondary_state(self, delivery_id: str, req: dict) -> dict:
        r = self.latest_secondary(delivery_id, req["secondary_metric"], req["as_of"])
        if not r:
            return {"status": "unavailable", "value": None, "meets": None}
        if r[1] is None:
            return {"status": "pending", "value": None, "meets": None, "report_id": r[0]}
        if not r[2]:
            return {"status": "unavailable", "value": None, "meets": None, "report_id": r[0]}
        v = d2(Decimal(r[1]) * 100 / Decimal(r[2]))
        lim = Decimal(req["secondary_limit_pct"])
        meets = v <= lim if req["secondary_operator"] == "<=" else v >= lim
        return {"status": "confirmed", "value": v, "meets": meets, "report_id": r[0]}

    def limit_in_force(self, scope_id: str, ad_id: str, as_of: str):
        r = self.q("""SELECT limit_id, max_spend_usd FROM ad_limits
                      WHERE scope_id = ? AND ad_id = ? AND reported_on <= ? AND effective_on <= ?
                      ORDER BY effective_on DESC, reported_on DESC, limit_id DESC LIMIT 1""", scope_id, ad_id, as_of, as_of)
        return r[0] if r else None

    def binding_cap(self, scope: dict, scope_id: str, ad_id: str, as_of: str) -> Decimal | None:
        caps = []
        if scope.get("cap") is not None:
            caps.append(Decimal(str(scope["cap"])))
        lim = self.limit_in_force(scope_id, ad_id, as_of)
        if lim:
            caps.append(Decimal(str(lim[1])))
        return min(caps) if caps else None

    # ---- citations ---------------------------------------------------------
    def source_check(self, sid: str, case_id: str, req: dict) -> str | None:
        """None if citable for this case at its cutoff, else the reason."""
        as_of, campaign = req["as_of"], req["campaign_id"]
        if sid in (case_id, campaign):
            return None
        prefix = sid.rsplit("_", 1)[0]
        case_scope = "SELECT scope_id FROM case_scopes WHERE case_id = ?"
        peer_deliv = """SELECT d.delivery_id FROM delivery_report d JOIN ads a ON a.ad_id = d.ad_id
                        WHERE a.campaign_id = ? AND a.ad_source = 'peer'"""
        if prefix == "scope":
            ok = self.q(f"SELECT 1 FROM case_scopes WHERE scope_id = ? AND (case_id = ? OR scope_id IN "
                        f"(SELECT scope_id FROM delivery_report WHERE delivery_id IN ({peer_deliv})))", sid, case_id, campaign)
            return None if ok else "not a scope of this case"
        if prefix == "ad":
            ok = self.q("SELECT 1 FROM ads WHERE ad_id = ? AND campaign_id = ?", sid, campaign)
            return None if ok else "not an ad of this campaign"
        if prefix == "delivery":
            r = self.q(f"SELECT delivery_date FROM delivery_report WHERE delivery_id = ? AND "
                       f"(scope_id IN ({case_scope}) OR delivery_id IN ({peer_deliv}))", sid, case_id, campaign)
            if not r:
                return "not a delivery of this case"
            return None if r[0][0] <= as_of else "dated after as_of"
        table = {"outcome-report": ("outcome_reports", "report_id"), "secondary-report": ("secondary_reports", "report_id"),
                 "video-segment": ("video_segment_metrics", "segment_report_id")}.get(prefix)
        if table:
            r = self.q(f"""SELECT reported_on FROM {table[0]} WHERE {table[1]} = ? AND delivery_id IN
                           (SELECT delivery_id FROM delivery_report WHERE scope_id IN ({case_scope})
                            UNION {peer_deliv})""", sid, case_id, campaign)
            if not r:
                return "not a record of this case"
            return None if r[0][0] <= as_of else "published after as_of"
        if prefix == "ad-limit":
            r = self.q(f"SELECT reported_on FROM ad_limits WHERE limit_id = ? AND scope_id IN ({case_scope})", sid, case_id)
            if not r:
                return "not a limit of this case"
            return None if r[0][0] <= as_of else "published after as_of"
        if prefix == "ab-test":
            r = self.q(f"""SELECT MAX(reported_on) FROM ab_tests WHERE comparison_id = ? AND delivery_id IN
                           (SELECT delivery_id FROM delivery_report WHERE scope_id IN ({case_scope}))""", sid, case_id)
            if not r or r[0][0] is None:
                return "not a comparison of this case"
            return None if r[0][0] <= as_of else "published after as_of"
        return "unknown ID"

    def segment_window(self, segment_id: str):
        r = self.q("SELECT segment_start_ms, segment_end_ms FROM video_segment_metrics WHERE segment_report_id = ?", segment_id)
        return r[0] if r else None

    def comparisons_of(self, case_id: str) -> set[str]:
        return {r[0] for r in self.q("""SELECT DISTINCT comparison_id FROM ab_tests WHERE delivery_id IN
                (SELECT delivery_id FROM delivery_report WHERE scope_id IN (SELECT scope_id FROM case_scopes WHERE case_id = ?))""", case_id)}


SHARED_CAP_RE = re.compile(r"shared cap published and effective on (\d{4}-\d{2}-\d{2}) (?:was|is) \$(\d+(?:\.\d+)?)", re.I)
SHARED_ADS_RE = re.compile(r"shared cap covers ((?:ad_\d+(?:,? and |, )?)+) together", re.I)
MIN_EVIDENCE_RE = re.compile(r"Require at least (\d+) confirmed outcomes", re.I)


def shared_cap(question: str, as_of: str):
    """T14: (ads, cap) from the latest shared cap effective by as_of, or None."""
    caps = [(d, Decimal(v)) for d, v in SHARED_CAP_RE.findall(question) if d <= as_of]
    m = SHARED_ADS_RE.search(question)
    if not caps or not m:
        return None
    return re.findall(r"ad_\d+", m.group(1)), max(caps)[1]


def min_evidence(question: str) -> int | None:
    m = MIN_EVIDENCE_RE.search(question)
    return int(m.group(1)) if m else None
