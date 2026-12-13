"""Evaluate a run: one verdict per case, plus the token usage report.

  python -m evaluation.main --run runs/<run_id>                 # scored run, output.csv at the repo root
  python -m evaluation.main --run runs/<run_id> --set sample    # sample run, also compared with sample_output.csv
  python -m evaluation.main --run runs/<run_id> --judge         # add the LLM judge (off by default)
"""
from __future__ import annotations

import argparse
import collections
import csv
import datetime as dt
import json
import sys
from decimal import Decimal
from pathlib import Path

CODE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(CODE))

from agent.output.contract import HEADER  # noqa: E402  (format constants only)
from agent.question_types import classify, question_type  # noqa: E402
from evaluation.checks import check_case, verdict  # noqa: E402
from evaluation.recompute import Data  # noqa: E402
from evaluation.trace_audit import read_trace  # noqa: E402

PRICES = {  # USD per million tokens: input, 5-minute cache write, cache read, output
    "claude-sonnet-5-5": (2.00, 2.50, 0.10, 10.00),
    "claude-sonnet-5": (2.00, 2.50, 0.20, 10.00),
    "claude-opus-5-5": (4.00, 5.00, 0.20, 20.00),
}


def cost(model, u):
    p = PRICES.get(model, PRICES["claude-sonnet-5-5"])
    return (u["input_tokens"] * p[0] + u["cache_write_tokens"] * p[1] + u["cache_read_tokens"] * p[2] + u["output_tokens"] * p[3]) / 1e6


def sample_match(row, s) -> str:
    al = lambda r: sorted((a["ad_variant_id"], a["scope"]["scope_id"], float(a["allocation_usd"])) for a in json.loads(r["allocations_json"]))
    st = lambda r: {f'{m["ad_variant_id"]}@{m["scope"]["scope_id"]}': (m["primary"]["status"], m["secondary"]["status"], m["secondary"].get("meets_limit"))
                    for m in json.loads(r["decision_metrics_json"])}
    a = al(row) == al(s)
    u = float(json.loads(row["unallocated_budget_usd"])) == float(json.loads(s["unallocated_budget_usd"]))
    so, ss = st(row), st(s)
    stat = all(so[k] == ss[k] for k in set(so) & set(ss)) and set(so) == set(ss)
    return "match" if (a and u and stat) else f"differs (alloc {'ok' if a else 'diff'}, unalloc {'ok' if u else 'diff'}, metrics {'ok' if stat else 'diff'})"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", required=True, type=Path, help="run folder with traces/ and summary.json")
    ap.add_argument("--output", type=Path, help="output CSV (default: the run's output, or ../output.csv for a full scored run)")
    ap.add_argument("--set", choices=["scored", "sample"], default="scored")
    ap.add_argument("--judge", action="store_true", help="also run the LLM judge on creative claims, comparisons and rationale")
    ap.add_argument("--judge-max-usd", type=float, default=15.0, help="stop judging once the judge has spent this much")
    ap.add_argument("--judge-workers", type=int, default=8)
    ap.add_argument("--reuse-judge", action="store_true", help="reuse judge verdicts and usage saved by the last --judge run")
    ap.add_argument("--report-dir", type=Path, default=CODE / "evaluation")
    a = ap.parse_args()

    run = a.run if a.run.is_absolute() else CODE / a.run
    summary = json.loads((run / "summary.json").read_text(encoding="utf-8"))
    out_csv = a.output or Path(summary["output"])
    data = Data(CODE.parent / "dataset")
    with open(out_csv, encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        header_ok = reader.fieldnames == HEADER
        rows = {r["case_id"]: r for r in reader}
    order = [c for c in data.order[a.set] if c in rows] if a.set == "sample" else data.order["scored"]
    missing = [c for c in order if c not in rows]
    samples = {}
    if a.set == "sample":
        with open(CODE.parent / "dataset" / "sample_output.csv", encoding="utf-8", newline="") as f:
            samples = {r["case_id"]: r for r in csv.DictReader(f)}
    judge = None
    saved_judge = {}
    if a.reuse_judge:
        prev = json.loads((a.report_dir / "evaluation_results.json").read_text(encoding="utf-8"))
        saved_judge = {r["case_id"]: r["judge"] for r in prev if "judge" in r}
        from evaluation.judge import Judge
        judge = Judge.__new__(Judge)
        judge.usage = json.loads((a.report_dir / "judge_usage.json").read_text(encoding="utf-8"))
        judge.max_usd, judge.skipped = a.judge_max_usd, 0
    elif a.judge:
        from evaluation.judge import Judge
        judge = Judge(max_usd=a.judge_max_usd)

    results = []
    for cid in order:
        req = data.requests[cid]
        fam = classify(cid, req["question"])
        if cid not in rows:
            results.append({"case_id": cid, "verdict": "fail", "family": fam, "objective": req["objective"],
                            "issues": [("error", "coverage", "no row in output.csv")], "run_status": None})
            continue
        tr = read_trace(run / "traces" / f"{cid}.jsonl")
        issues, lines = check_case(data, cid, rows[cid], tr, fam)
        res = {"case_id": cid, "verdict": verdict(issues), "family": fam, "type": question_type(fam), "lines": lines,
               "objective": req["objective"], "issues": issues, "run_status": tr["status"], "turns": tr["turns"],
               "cost_usd": sum(cost(u["model"], u) for u in tr["usage"]),
               "funded": bool(json.loads(rows[cid]["allocations_json"])),
               "unallocated_share": float(Decimal(str(json.loads(rows[cid]["unallocated_budget_usd"]))) / Decimal(req["budget_usd"])) if Decimal(req["budget_usd"]) else 0.0}
        if cid in samples:
            res["sample"] = sample_match(rows[cid], samples[cid])
        results.append(res)

    if saved_judge:
        for res in results:
            if res["case_id"] in saved_judge:
                res["judge"] = saved_judge[res["case_id"]]
                if res["judge"].get("verdict") == "unsupported":
                    res["issues"].append(("warning", "judge", "; ".join(res["judge"].get("problems", []))[:200] or "unsupported"))
                    res["verdict"] = verdict(res["issues"])
    elif judge:
        from concurrent.futures import ThreadPoolExecutor

        def run_judge(res):
            try:
                res["judge"] = judge.judge(data, res["case_id"], rows[res["case_id"]])
            except Exception as e:  # keep evaluating; record the failure
                res["judge"] = {"verdict": "not_judged", "problems": [f"{type(e).__name__}: {str(e)[:100]}"]}
            if res["judge"].get("verdict") == "unsupported":
                res["issues"].append(("warning", "judge", "; ".join(res["judge"].get("problems", []))[:200] or "unsupported"))
                res["verdict"] = verdict(res["issues"])
        with ThreadPoolExecutor(max_workers=a.judge_workers) as ex:
            list(ex.map(run_judge, [r for r in results if r["case_id"] in rows]))
        print(f"judge: {judge.usage['calls']} calls, ${judge.cost:.2f}, skipped {judge.skipped}")
        (a.report_dir / "judge_usage.json").write_text(json.dumps(judge.usage), encoding="utf-8", newline="\n")

    write_reports(a, run, summary, results, header_ok, missing, judge)
    counts = collections.Counter(r["verdict"] for r in results)
    print(f"evaluated {len(results)} cases: {dict(counts)}; header ok={header_ok}; missing rows={len(missing)}")
    return 0


def _group(results, key):
    g = collections.defaultdict(list)
    for r in results:
        g[r[key]].append(r)
    lines = [f"| {key.title()} | Cases | Pass | With warnings | Fail | Run failed | Repaired | Funded | Avg unallocated | Avg turns | Avg cost |",
             "|---|---|---|---|---|---|---|---|---|---|---|"]
    for k in sorted(g):
        rs = g[k]
        n = len(rs)
        c = collections.Counter(r["verdict"] for r in rs)
        lines.append(f"| {k} | {n} | {c['pass']} | {c['pass_with_warnings']} | {c['fail']} | "
                     f"{sum(1 for r in rs if r.get('run_status') == 'failed')} | {sum(1 for r in rs if r.get('run_status') == 'repaired')} | "
                     f"{sum(1 for r in rs if r.get('funded'))} | {sum(r.get('unallocated_share', 0) for r in rs) / n:.0%} | "
                     f"{sum(r.get('turns', 0) for r in rs) / n:.1f} | ${sum(r.get('cost_usd', 0) for r in rs) / n:.3f} |")
    return lines


def write_reports(a, run, summary, results, header_ok, missing, judge) -> None:
    now = dt.datetime.now().astimezone().isoformat(timespec="minutes")
    counts = collections.Counter(r["verdict"] for r in results)
    checks = collections.Counter((i[0], i[1]) for r in results for i in r["issues"])
    L = [f"# Evaluation of run `{summary['run_id']}`", "",
         f"Generated {now} by `python -m evaluation.main --run {run.name}{' --set sample' if a.set == 'sample' else ''}{' --judge' if judge else ''}`. "
         f"Model under test: `{summary['model']}`, effort `{summary['effort']}`.", "",
         "The evaluator recomputes every number from the raw dataset with its own SQL (`evaluation/recompute.py`), "
         "audits each agent trace for the evidence it fetched and cited (`evaluation/trace_audit.py`), and checks the decision "
         "against eligibility, caps (including shared caps parsed from the question), the budget, the secondary limit, and minimum-evidence rules "
         f"(`evaluation/checks.py`). The LLM judge for creative claims, comparisons and rationale is {'on' if judge else 'off (run with --judge)'}.", "",
         "Verdicts: **fail** = at least one error (a rule broken, a wrong status, a citation after the cutoff, or a failed run); "
         "**pass_with_warnings** = only warnings (a value off, a record cited but never fetched, a plan repaired by the harness); **pass** = no issues.", "",
         "## Summary", "",
         f"- Cases: {len(results)}; output header exact: {header_ok}; missing rows: {len(missing)}",
         f"- Verdicts: pass {counts['pass']}, pass_with_warnings {counts['pass_with_warnings']}, fail {counts['fail']}",
         f"- Agent run status: {summary['status_counts']}", ""]
    if any("sample" in r for r in results):
        sm = collections.Counter(r.get("sample", "").split(" ")[0] for r in results if "sample" in r)
        L += [f"- Against sample_output.csv: {dict(sm)}", ""]
    L += ["## Issues by check", "", "| Level | Check | Count |", "|---|---|---|"]
    L += [f"| {lv} | {ck} | {n} |" for (lv, ck), n in sorted(checks.items(), key=lambda x: (-x[1], x[0]))] or ["| - | - | 0 |"]
    L += ["", "## By objective", ""] + _group(results, "objective")
    L += ["", "## By question family", ""] + _group(results, "family")
    if judge:
        jc = collections.Counter(r.get("judge", {}).get("verdict", "not_judged") for r in results)
        L += ["", "## LLM judge (creative claims, comparisons and test designs, rationale)", "",
              f"- Verdicts: {dict(jc)}. An `unsupported` part adds a warning; numbers and rules are never judged by the LLM.",
              f"- Judge usage: {judge.usage['calls']} calls, ${judge.cost:.2f} (reported separately in usage_report.md)."]
    L += ["", "## Verdict per case", "",
          "Each case lists what the agent fetched and cited (Evidence), what the evaluator recomputed and checked "
          "(Reasoning), and the rule checks on the plan (Decision).", ""]
    for r in results:
        head = f"### {r['case_id']}: {r['verdict']}"
        L += [head, f"*{r['family']} · {r['objective']}*" + (f" · sample: {r['sample']}" if "sample" in r else ""), ""]
        ln = r.get("lines") or {}
        L += [f"- **Evidence:** {ln.get('evidence', '-')}", f"- **Reasoning:** {ln.get('reasoning', '-')}",
              f"- **Decision:** {ln.get('decision', '-')}"]
        if "judge" in r:
            j = r["judge"]
            parts = ", ".join(f"{k} {j.get(k)}" for k in ("creative", "comparisons", "rationale") if j.get(k))
            probs = "; ".join(p[:160] for p in (j.get("problems") or [])[:2]) if j.get("verdict") != "supported" else ""
            L.append(f"- **Judge:** {j.get('verdict')}" + (f" ({parts})" if parts else "") + (f". {probs}" if probs else ""))
        if r["issues"]:
            L.append("- **Issues:** " + "; ".join(f"{i[0]} {i[1]}: {i[2]}" for i in r["issues"])[:600])
        L.append("")
    a.report_dir.mkdir(parents=True, exist_ok=True)
    name = "evaluation.md" if a.set == "scored" else "evaluation_samples.md"
    (a.report_dir / name).write_text("\n".join(L) + "\n", encoding="utf-8", newline="\n")
    (a.report_dir / (name.replace(".md", "_results.json"))).write_text(
        json.dumps(results, indent=1, default=str), encoding="utf-8", newline="\n")
    if a.set == "scored":
        write_usage(a, summary, len(results), judge)


def write_usage(a, summary, n_requests, judge) -> None:
    bm = summary["by_model"]
    tot = {k: sum(m[k] for m in bm.values()) for k in ("calls", "input_tokens", "cache_write_tokens", "cache_read_tokens", "output_tokens")}
    total_cost = sum(m["cost_usd"] for m in bm.values())
    in_all = tot["input_tokens"] + tot["cache_write_tokens"] + tot["cache_read_tokens"]
    L = [f"# Token usage and cost: run `{summary['run_id']}`", "",
         "This is the full-dataset run that produced the submitted `output.csv`. "
         f"Requests in the run: {n_requests}. Provider: Anthropic (Messages API).", "",
         "| Model | Calls | Input (uncached) | Cache write | Cache read | Input total | Output | Est. cost (USD) |",
         "|---|---|---|---|---|---|---|---|"]
    for model, m in sorted(bm.items()):
        L.append(f"| {model} | {m['calls']} | {m['input_tokens']:,} | {m['cache_write_tokens']:,} | {m['cache_read_tokens']:,} | "
                 f"{m['input_tokens'] + m['cache_write_tokens'] + m['cache_read_tokens']:,} | {m['output_tokens']:,} | ${m['cost_usd']:.2f} |")
    L += [f"| **Total** | {tot['calls']} | {tot['input_tokens']:,} | {tot['cache_write_tokens']:,} | {tot['cache_read_tokens']:,} | "
          f"{in_all:,} | {tot['output_tokens']:,} | ${total_cost:.2f} |", "",
          f"- Total tokens (input incl. cache + output): {in_all + tot['output_tokens']:,}",
          f"- Average tokens per request: {(in_all + tot['output_tokens']) / max(n_requests, 1):,.0f} "
          f"(input {in_all / max(n_requests, 1):,.0f}, output {tot['output_tokens'] / max(n_requests, 1):,.0f})",
          f"- Model calls per request: {tot['calls'] / max(n_requests, 1):.2f}",
          f"- Estimated total cost: ${total_cost:.2f}; per request: ${total_cost / max(n_requests, 1):.4f}", "",
          "Prices used (USD per million tokens, Anthropic list prices): claude-sonnet-5-5 input $2.00, 5-minute cache write $2.50, "
          "cache read $0.10, output $10.00. Thinking tokens are billed as output and are included in the output counts. "
          "Counts come from the API's `usage` field on every call, logged in the traces.", ""]
    if judge:
        u = judge.usage
        jin = u["input_tokens"] + u["cache_write_tokens"] + u["cache_read_tokens"]
        L += ["## Evaluator LLM judge (separate from the scored run)", "",
              "The judge reviews creative claims, comparisons and test designs, and the rationale in `evaluation.md`. "
              "It did not produce any part of `output.csv`.", "",
              "| Model | Calls | Input | Output | Est. cost (USD) |", "|---|---|---|---|---|",
              f"| claude-sonnet-5-5 (effort low) | {u['calls']} | {jin:,} | {u['output_tokens']:,} | ${judge.cost:.2f} |", "",
              f"- Cases not judged because the ${judge.max_usd:.0f} judge budget was reached: {judge.skipped}", "",
              "## All model usage (run plus evaluation)", "",
              f"- Agent run: ${total_cost:.2f}; evaluator judge: ${judge.cost:.2f}; total ${total_cost + judge.cost:.2f}.", ""]
    (a.report_dir / "usage_report.md").write_text("\n".join(L), encoding="utf-8", newline="\n")


if __name__ == "__main__":
    sys.exit(main())
