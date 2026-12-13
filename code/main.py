"""Run the campaign allocation agent and write output.csv.

  python main.py                          # all 500 scored cases -> ../output.csv
  python main.py --set sample             # the 37 samples -> runs/<run_id>/output.csv
  python main.py --cases case_01,case_06  # chosen cases (sample or scored IDs)
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import sys
import threading
from concurrent.futures import ThreadPoolExecutor, as_completed

from agent import config
from agent.data.store import get_store
from agent.harness.loop import make_client, run_case
from agent.harness.trace import cost_of
from agent.output.csv_writer import write_csv


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--set", choices=["scored", "sample"], default="scored")
    ap.add_argument("--cases", help="comma-separated case IDs (overrides --set)")
    ap.add_argument("--concurrency", type=int, default=config.CONCURRENCY)
    ap.add_argument("--run-id", default=dt.datetime.now().strftime("%Y%m%d-%H%M%S"))
    ap.add_argument("--out", help="output CSV path")
    a = ap.parse_args()

    if not config.api_key():
        print(f"No API key: set ANTHROPIC_API_KEY in the environment or in {config.ENV_PATH} (see code/.env.example)",
              file=sys.stderr)
        return 2
    store = get_store()
    if a.cases:
        cases = [c.strip() for c in a.cases.split(",") if c.strip()]
        unknown = [c for c in cases if c not in store.requests]
        if unknown:
            print(f"Unknown cases: {unknown}", file=sys.stderr)
            return 2
        sets = {store.requests[c]["_set"] for c in cases}
        order = [c for s in ("sample", "scored") for c in store.request_order[s] if c in set(cases)]
        full = False
    else:
        sets = {a.set}
        order = store.request_order[a.set]
        cases, full = list(order), True
    run_dir = config.RUNS_DIR / a.run_id
    out = a.out or (str(config.REPO_DIR / "output.csv") if full and sets == {"scored"} else str(run_dir / "output.csv"))
    client = make_client()
    results: dict[str, dict] = {}
    lock = threading.Lock()

    def one(cid: str) -> None:
        r = run_case(store, cid, client, run_dir / "traces")
        with lock:
            results[cid] = r
            print(f"[{len(results):3}/{len(cases)}] {cid} {r['status']:8} turns={r['turns']:2} "
                  f"calls={r['calls']:2} ${r['cost_usd']:.4f} {r['seconds']}s {r['reason'][:80]}", flush=True)

    print(f"run {a.run_id}: {len(cases)} cases, model={config.MODEL}, effort={config.EFFORT}, "
          f"concurrency={a.concurrency}", flush=True)
    one(cases[0])                       # warm the shared system+tools cache first
    with ThreadPoolExecutor(max_workers=a.concurrency) as ex:
        for f in as_completed([ex.submit(one, c) for c in cases[1:]]):
            f.result()

    n = write_csv(__import__("pathlib").Path(out), {c: r["row"] for c, r in results.items()}, order, require_all=full)
    usage = [u for r in results.values() for u in r["usage"]]
    by_model: dict[str, dict] = {}
    for u in usage:
        m = by_model.setdefault(u["model"], {"calls": 0, "input_tokens": 0, "cache_write_tokens": 0,
                                             "cache_read_tokens": 0, "output_tokens": 0, "cost_usd": 0.0})
        m["calls"] += 1
        for k in ("input_tokens", "cache_write_tokens", "cache_read_tokens", "output_tokens"):
            m[k] += u[k]
        m["cost_usd"] += cost_of(u)
    summary = {
        "run_id": a.run_id, "model": config.MODEL, "effort": config.EFFORT, "cases": len(cases), "rows_written": n,
        "output": out, "status_counts": {s: sum(1 for r in results.values() if r["status"] == s)
                                         for s in ("ok", "repaired", "failed")},
        "by_model": by_model, "total_cost_usd": round(sum(m["cost_usd"] for m in by_model.values()), 4),
        "per_case": {c: {k: results[c][k] for k in ("status", "turns", "calls", "cost_usd", "seconds", "reason", "repairs", "submits")}
                     for c in order if c in results},
    }
    run_dir.mkdir(parents=True, exist_ok=True)
    (run_dir / "summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    print(f"wrote {n} rows to {out}; total ${summary['total_cost_usd']:.4f}; {summary['status_counts']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
