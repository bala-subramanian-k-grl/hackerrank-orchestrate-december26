"""The output.csv contract: header, row conversion and the failure row."""
from __future__ import annotations

import json
from decimal import Decimal

HEADER = ["case_id", "allocations_json", "unallocated_budget_usd", "decision_metrics_json",
          "creative_recommendations_json", "comparisons_json", "evidence_refs_json", "rationale"]
JSON_COLUMNS = {"allocations_json": "allocations", "decision_metrics_json": "decision_metrics",
                "creative_recommendations_json": "creative_recommendations", "comparisons_json": "comparisons",
                "evidence_refs_json": "evidence_refs"}


def _num(x):
    if isinstance(x, float) and x.is_integer():
        return int(x)
    return x


def _clean(v):
    if isinstance(v, dict):
        return {k: _clean(x) for k, x in v.items()}
    if isinstance(v, list):
        return [_clean(x) for x in v]
    return _num(v)


def dumps(v) -> str:
    return json.dumps(_clean(v), ensure_ascii=False, separators=(",", ":"))


def plan_to_row(case_id: str, plan: dict) -> dict:
    row = {"case_id": case_id}
    for col, key in JSON_COLUMNS.items():
        row[col] = dumps(plan.get(key) or [])
    row["unallocated_budget_usd"] = dumps(plan["unallocated_budget_usd"])
    row["rationale"] = " ".join(str(plan.get("rationale", "")).split())
    return row


def failure_row(case_id: str, budget: Decimal, reason: str) -> dict:
    b = int(budget) if budget == budget.to_integral_value() else float(budget)
    plan = {"allocations": [], "unallocated_budget_usd": b, "decision_metrics": [], "creative_recommendations": [],
            "comparisons": [], "evidence_refs": [],
            "rationale": f"No plan could be produced for this request ({reason}), so the full budget is left unallocated."}
    return plan_to_row(case_id, plan)
