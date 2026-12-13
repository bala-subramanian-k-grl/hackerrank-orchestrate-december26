"""Write output.csv: exact header, one row per case in request order, UTF-8, LF."""
from __future__ import annotations

import csv
from pathlib import Path

from agent.output.contract import HEADER


def write_csv(path: Path, rows: dict[str, dict], order: list[str], require_all: bool) -> int:
    missing = [c for c in order if c not in rows]
    if require_all and missing:
        raise ValueError(f"{len(missing)} cases have no row, e.g. {missing[:5]}")
    extra = set(rows) - set(order)
    if extra:
        raise ValueError(f"rows for unknown cases: {sorted(extra)[:5]}")
    path.parent.mkdir(parents=True, exist_ok=True)
    n = 0
    with open(path, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=HEADER, lineterminator="\n", quoting=csv.QUOTE_MINIMAL)
        w.writeheader()
        for cid in order:
            if cid in rows:
                w.writerow({k: rows[cid][k] for k in HEADER})
                n += 1
    return n
