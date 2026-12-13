"""Load every input once into memory, read-only. Shared by all cases and threads."""
from __future__ import annotations

import collections
import csv
import re
import sqlite3
from functools import lru_cache
from pathlib import Path

from agent import config

TABLES = ["ads", "case_scopes", "delivery_report", "outcome_reports",
          "secondary_reports", "ad_limits", "ab_tests", "video_segment_metrics"]


def _rows(path: Path, table: str) -> list[dict]:
    conn = sqlite3.connect(f"file:{path.as_posix()}?mode=ro", uri=True)
    conn.row_factory = sqlite3.Row
    try:
        return [dict(r) for r in conn.execute(f"SELECT * FROM {table}")]
    finally:
        conn.close()


class Store:
    def __init__(self, dataset_dir: Path):
        self.dir = Path(dataset_dir)
        t = {name: _rows(self.dir / f"{name}.sqlite", name) for name in TABLES}

        self.requests: dict[str, dict] = {}
        self.request_order: dict[str, list[str]] = {}
        for fname, label in [("marketing_requests.csv", "scored"), ("sample_marketing_requests.csv", "sample")]:
            with open(self.dir / fname, encoding="utf-8", newline="") as f:
                rows = list(csv.DictReader(f))
            self.request_order[label] = [r["case_id"] for r in rows]
            for r in rows:
                r["_set"] = label
                self.requests[r["case_id"]] = r

        self.briefs: dict[str, dict] = {}
        for p in sorted((self.dir / "campaign_briefs").glob("*.md")):
            text = p.read_text(encoding="utf-8")
            m = re.search(r"campaign_\d+", text)
            if m:
                self.briefs[m.group(0)] = {"file": f"campaign_briefs/{p.name}", "text": text}

        self.ads = {r["ad_id"]: r for r in t["ads"]}
        self.scopes = {r["scope_id"]: r for r in t["case_scopes"]}
        self.scopes_by_case = collections.defaultdict(list)
        for r in t["case_scopes"]:
            if r["case_id"]:
                self.scopes_by_case[r["case_id"]].append(r)
        self.deliveries = {r["delivery_id"]: r for r in t["delivery_report"]}
        self.deliveries_by_scope = collections.defaultdict(list)
        self.deliveries_by_ad = collections.defaultdict(list)
        for r in t["delivery_report"]:
            self.deliveries_by_scope[r["scope_id"]].append(r)
            self.deliveries_by_ad[r["ad_id"]].append(r)
        self.outcomes = {r["report_id"]: r for r in t["outcome_reports"]}
        self.outcomes_by_delivery = collections.defaultdict(list)
        for r in t["outcome_reports"]:
            self.outcomes_by_delivery[r["delivery_id"]].append(r)
        self.secondary = {r["report_id"]: r for r in t["secondary_reports"]}
        self.secondary_by_delivery = collections.defaultdict(list)
        for r in t["secondary_reports"]:
            self.secondary_by_delivery[r["delivery_id"]].append(r)
        self.limits = {r["limit_id"]: r for r in t["ad_limits"]}
        self.limits_by_scope = collections.defaultdict(list)
        for r in t["ad_limits"]:
            self.limits_by_scope[r["scope_id"]].append(r)
        self.ab_rows = t["ab_tests"]
        self.ab_by_comparison = collections.defaultdict(list)
        self.ab_by_delivery = {}
        for r in t["ab_tests"]:
            self.ab_by_comparison[r["comparison_id"]].append(r)
            self.ab_by_delivery[r["delivery_id"]] = r
        self.segments = {r["segment_report_id"]: r for r in t["video_segment_metrics"]}
        self.segments_by_delivery = collections.defaultdict(list)
        for r in t["video_segment_metrics"]:
            self.segments_by_delivery[r["delivery_id"]].append(r)
        self.peer_ads_by_campaign = collections.defaultdict(list)
        for r in t["ads"]:
            if r["ad_source"] == "peer":
                self.peer_ads_by_campaign[r["campaign_id"]].append(r)


@lru_cache(maxsize=4)
def get_store(dataset_dir: str | None = None) -> Store:
    return Store(Path(dataset_dir) if dataset_dir else config.DATASET_DIR)
