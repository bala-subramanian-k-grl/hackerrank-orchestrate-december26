"""Acceptance checks for the data tools (run: python tests/test_acceptance.py, from code/)."""
from __future__ import annotations

import json
import sys
from decimal import Decimal
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from agent.data.case_view import CaseView  # noqa: E402
from agent.data.store import get_store  # noqa: E402
from agent.tools import data_tools as T  # noqa: E402
from agent.tools.calculate import calculate  # noqa: E402
from agent.tools.check_plan import validate  # noqa: E402

S = get_store()


def cv(c):
    return CaseView(S, c)


def ids(obj) -> str:
    return json.dumps(obj)


def test_case_01_pending_and_limit():
    v = cv("case_01")
    sec = T.get_secondary(v)["secondary"]
    seattle_text = [e for e in sec if e["ad_id"] == "ad_12" and e["scope_id"] == "scope_29"][0]
    assert seattle_text["status"] == "pending" and seattle_text["settles_on"] == "2026-06-08"
    assert seattle_text["value_pct"] is None and seattle_text["meets_limit"] is None
    assert "secondary-report_05" not in ids(T.get_secondary(v, all_metrics=True))
    lim = [e for e in T.get_limits(v)["limits"] if e["scope_id"] == "scope_110" and e["ad_id"] == "ad_12"][0]
    assert lim["in_force"]["max_spend_usd"] == 55 and lim["binding_cap_usd"] == 55


def test_case_59_hidden_rows():
    v = cv("case_59")
    lims = ids(T.get_limits(v))
    outs = ids(T.get_outcomes(v, include_history=True))
    assert "ad-limit_738" not in lims and "11.45" not in lims
    assert "ad-limit_737" in lims and "ad-limit_739" in lims
    assert "outcome-report_1669" not in outs


def test_case_62_future_limit():
    v = cv("case_62")
    e = [x for x in T.get_limits(v)["limits"] if x["ad_id"] == "ad_135" and x["scope_id"] == "scope_674"][0]
    assert e["in_force"]["limit_id"] == "ad-limit_138" and e["in_force"]["max_spend_usd"] == 0
    assert e["binding_cap_usd"] == 0
    assert [f["limit_id"] for f in e["future"]] == ["ad-limit_139"] and e["future"][0]["takes_effect"] == "after_deadline"


def test_case_43_vs_139():
    a = [o for o in T.get_outcomes(cv("case_43"))["outcomes"] if o["ad_id"] == "ad_41" and o["is_success_event"]][0]
    b = [o for o in T.get_outcomes(cv("case_139"))["outcomes"] if o["ad_id"] == "ad_41" and o["is_success_event"]][0]
    assert a["count"] == 20 and a["status"] == "confirmed"
    assert b["count"] is None and b["status"] == "pending" and b["settles_on"] == "2026-03-28"


def test_case_209_latest_by_date():
    sec = T.get_secondary(cv("case_209"))["secondary"]
    e = [x for x in sec if x["ad_id"] == "ad_54" and x["scope_id"] == "scope_425"][0]
    assert e["report_id"] == "secondary-report_2506" and e["numerator"] == 93 and e["denominator"] == 120
    assert e["value_pct"] == 77.5 and e["meets_limit"] is False


def test_case_50_limit():
    e = [x for x in T.get_limits(cv("case_50"))["limits"] if x["ad_id"] == "ad_01" and x["scope_id"] == "scope_287"][0]
    assert e["in_force"]["max_spend_usd"] == 47 and e["binding_cap_usd"] == 47
    assert "ad-limit_11" not in ids(e)


def test_case_37_planning_deck_is_funnel():
    o = [x for x in T.get_outcomes(cv("case_37"))["outcomes"] if x["report_id"] == "outcome-report_2773"][0]
    assert o["stage"] == "funnel" and o["is_success_event"] is False


def test_case_71_played_windows():
    vids = {x["delivery_id"]: x["played_window_ms"] for x in T.get_video_segments(cv("case_71"))["videos"]}
    assert vids["delivery_1978"] == [400, 4400] and vids["delivery_1979"] == [31700, 35800]


def test_calculate_and_validator():
    r = calculate(op="project_outcomes", args={"price": 135, "hist_outcomes": 220, "hist_spend": 1024.2, "rounding": "floor"})
    assert r["result"] == 28
    assert calculate(op="cost_per_outcome", args={"spend": [51, 54], "outcomes": [18, 19]})["result"] == 2.84
    assert calculate(op="result_date", args={"start_date": "2026-01-28", "delivery_days": 1, "review_days": 2})["result"] == "2026-01-31"
    v = cv("case_01")
    plan = {"allocations": [{"ad_variant_id": "ad_12", "scope": {"scope_id": "scope_110"}, "allocation_usd": 60}],
            "unallocated_budget_usd": 100, "decision_metrics": [], "creative_recommendations": [], "comparisons": [],
            "evidence_refs": [{"source_id": "secondary-report_05", "detail": "x"}], "rationale": "x"}
    codes = {e["code"] for e in validate(v, plan, [])["errors"]}
    assert {"cap", "budget", "secondary", "citation"} <= codes


def test_round_half_even():
    from agent.data.case_view import money, pct2
    assert float(pct2(41, 800)) == 5.12          # 5.125 -> 5.12, as in the samples
    assert float(pct2(31, 800)) == 3.88          # 3.875 -> 3.88
    assert money(Decimal("9.125")) == 9.12
    assert calculate(op="cost_per_outcome", args={"spend": 41, "outcomes": 8})["result"] == 5.12


def test_plan_as_json_string():
    from agent.tools.check_plan import coerce_plan_input
    plan = {"allocations": [], "unallocated_budget_usd": 0}
    p, cons, notes = coerce_plan_input({"plan": json.dumps(plan), "declared_constraints": "[]"})
    assert p == plan and cons == [] and notes
    p, cons, notes = coerce_plan_input(plan)                      # top-level fields: the schema's own form
    assert p == plan and not notes
    p, cons, notes = coerce_plan_input({"plan": json.dumps(plan) + ',"declared_constraints":[]}'})
    assert p == plan and notes                                     # trailing text after the object (seen in run full1)
    p, cons, notes = coerce_plan_input({"plan": {}, "allocations": [], "unallocated_budget_usd": 0})
    assert p == plan                                               # fields split around an empty plan (seen in run full1)


if __name__ == "__main__":
    failed = 0
    for name, fn in list(globals().items()):
        if name.startswith("test_") and callable(fn):
            try:
                fn()
                print(f"PASS {name}")
            except Exception as e:
                failed += 1
                print(f"FAIL {name}: {type(e).__name__}: {e}")
    print("all passed" if not failed else f"{failed} failed")
    sys.exit(1 if failed else 0)
