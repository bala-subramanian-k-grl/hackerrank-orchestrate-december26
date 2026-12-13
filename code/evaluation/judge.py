"""Optional LLM judge (off by default; --judge): do the creative claims, the comparisons and test designs, and the
rationale follow from the records the plan cites?

Numbers, caps, budget and statuses are checked deterministically in checks.py; the judge only reads the prose.
"""
from __future__ import annotations

import json
import os
import threading
from pathlib import Path

from dotenv import load_dotenv

JUDGE_MODEL = os.environ.get("CAMPAIGN_JUDGE_MODEL", "claude-sonnet-5-5")
PRICE = {"input": 2.00, "cache_write": 2.50, "cache_read": 0.10, "output": 10.00}  # claude-sonnet-5-5, USD per million
PARTS = ("creative", "comparisons", "rationale")
_DB_LOCK = threading.Lock()
RANK = {"supported": 0, "not_applicable": 0, "not_verifiable": 0, "partly_supported": 1, "unsupported": 2}
SYSTEM = (
    "You review one marketing budget plan against the raw records it cites. Judge only three parts:\n"
    "1. creative: do the creative recommendations follow from the cited records (copy lines, segment timings and "
    "metrics, limit notes)? What an image or video frame shows cannot be checked from text: call such claims "
    "not_verifiable, but do check that cited timestamps match the cited segment windows and that quoted metrics match.\n"
    "2. comparisons: for an analyzed test, do the arms, varied and held_fixed lists and the finding match the cited test "
    "records and results? For a proposed test, does the design answer the client's question, change one thing, keep the "
    "rest fixed, have a decision rule on both metrics, and address cost and timing when the question gives them?\n"
    "3. rationale: does it follow from the cited records and agree with the plan?\n"
    "Do not re-check arithmetic, caps, budget or allocations. A figure derived from cited records (for example spend "
    "from the delivery rows behind a cited report divided by its count) counts as supported. Use not_applicable when "
    "a part is empty. Mark a part partly_supported or unsupported only for a claim the records contradict or that no "
    "record supports.\n"
    'Reply with JSON only: {"creative": V, "comparisons": V, "rationale": V, "problems": [short strings]} where V is '
    "supported, partly_supported, unsupported, not_verifiable or not_applicable.")


def _cited_records(data, refs: list[dict]) -> dict:
    out = {}
    for e in refs[:40]:
        sid = e.get("source_id", "")
        prefix = sid.rsplit("_", 1)[0]
        table = {"outcome-report": ("outcome_reports", "report_id"), "secondary-report": ("secondary_reports", "report_id"),
                 "ad-limit": ("ad_limits", "limit_id"), "video-segment": ("video_segment_metrics", "segment_report_id"),
                 "ab-test": ("ab_tests", "comparison_id"), "ad": ("ads", "ad_id"), "delivery": ("delivery_report", "delivery_id"),
                 "scope": ("case_scopes", "scope_id")}.get(prefix)
        if table:
            cur = data.db.execute(f"SELECT * FROM {table[0]} WHERE {table[1]} = ?", (sid,))
            cols = [c[0] for c in cur.description]
            out[sid] = [dict(zip(cols, r)) for r in cur.fetchall()][:4]
    # The delivery rows behind cited reports and segments: spend, ad and scope are what most stated costs rest on.
    dids = {r.get("delivery_id") for rows in out.values() for r in rows if r.get("delivery_id")}
    behind = {}
    for did in sorted(dids)[:40]:
        cur = data.db.execute("SELECT delivery_id, scope_id, ad_id, delivery_date, impressions, clicks, spend_usd "
                              "FROM delivery_report WHERE delivery_id = ?", (did,))
        cols = [c[0] for c in cur.description]
        behind[did] = [dict(zip(cols, r)) for r in cur.fetchall()]
    if behind:
        out["deliveries_behind_cited_reports"] = behind
    return out


class Judge:
    def __init__(self, max_usd: float = 15.0):
        import anthropic
        load_dotenv(Path(__file__).resolve().parents[2] / ".env", override=False)
        self.client = anthropic.Anthropic(max_retries=8)
        self.max_usd = max_usd
        self.lock = threading.Lock()
        self.usage = {"calls": 0, "input_tokens": 0, "output_tokens": 0, "cache_read_tokens": 0, "cache_write_tokens": 0}
        self.skipped = 0

    @property
    def cost(self) -> float:
        u = self.usage
        return (u["input_tokens"] * PRICE["input"] + u["cache_write_tokens"] * PRICE["cache_write"]
                + u["cache_read_tokens"] * PRICE["cache_read"] + u["output_tokens"] * PRICE["output"]) / 1e6

    def judge(self, data, case_id: str, row: dict) -> dict:
        with self.lock:
            if self.cost >= self.max_usd:
                self.skipped += 1
                return {"verdict": "not_judged", "problems": [f"judge budget of ${self.max_usd:.0f} reached"]}
        req = data.requests[case_id]
        refs = json.loads(row["evidence_refs_json"])
        payload = {"question": req["question"], "objective": req["objective"],
                   "secondary_limit": f"{req['secondary_metric']} {req['secondary_operator']} {req['secondary_limit_pct']}%",
                   "allocations": json.loads(row["allocations_json"]),
                   "creative_recommendations": json.loads(row["creative_recommendations_json"]),
                   "comparisons": json.loads(row["comparisons_json"]), "rationale": row["rationale"],
                   "evidence_refs": refs}
        with _DB_LOCK:
            payload["cited_records"] = _cited_records(data, refs)
        resp = self.client.messages.create(
            model=JUDGE_MODEL, max_tokens=4000, system=SYSTEM, output_config={"effort": "low"},
            messages=[{"role": "user", "content": json.dumps(payload, default=str, ensure_ascii=False)}])
        u = resp.usage
        with self.lock:
            self.usage["calls"] += 1
            self.usage["input_tokens"] += u.input_tokens or 0
            self.usage["output_tokens"] += u.output_tokens or 0
            self.usage["cache_read_tokens"] += getattr(u, "cache_read_input_tokens", 0) or 0
            self.usage["cache_write_tokens"] += getattr(u, "cache_creation_input_tokens", 0) or 0
        if resp.stop_reason == "refusal":
            return {"verdict": "not_judged", "problems": ["judge refused"]}
        text = "".join(b.text for b in resp.content if b.type == "text").strip()
        try:
            res = json.loads(text[text.find("{"): text.rfind("}") + 1])
        except json.JSONDecodeError:
            return {"verdict": "not_judged", "problems": ["unparseable judge reply"]}
        worst = max((RANK.get(res.get(p), 0) for p in PARTS), default=0)
        res["verdict"] = {0: "supported", 1: "partly_supported", 2: "unsupported"}[worst]
        return res
