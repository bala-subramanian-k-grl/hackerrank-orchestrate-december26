"""Build code.zip at the repo root from a clean submission-stage/ copy of code/.

  python package_submission.py --include-run runs/<run_id>

Includes that one run (traces/*.jsonl and summary.json) as the scored agent traces, and no other run.
Never includes .env files (only .env.example), caches or logs, and aborts
if any staged file contains the API key or something shaped like one.
"""
from __future__ import annotations

import argparse
import os
import re
import shutil
import sys
import zipfile
from pathlib import Path

from agent import config  # loads .env into the environment (never printed)

CODE = config.CODE_DIR
STAGE = config.REPO_DIR / "submission-stage"
ZIP = config.REPO_DIR / "code.zip"
SKIP_DIRS = {"__pycache__", "runs", ".pytest_cache", ".vscode", ".idea", ".venv", "venv"}
KEY_RE = re.compile(rb"sk-ant-[A-Za-z0-9_\-]{10,}")


def is_env_file(name: str) -> bool:
    return (name == ".env" or name.startswith(".env.") or name.endswith(".env")) and name != ".env.example"


def stage(run_dir: Path | None) -> list[Path]:
    if STAGE.exists():
        shutil.rmtree(STAGE)
    files = []
    for root, dirs, names in os.walk(CODE):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for n in names:
            if is_env_file(n) or n.endswith((".pyc", ".pyo", ".log")):
                continue
            src = Path(root) / n
            dst = STAGE / src.relative_to(CODE)
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, dst)
            files.append(dst)
    if run_dir:
        dst = STAGE / "runs" / run_dir.name
        (dst / "traces").mkdir(parents=True)
        for p in sorted((run_dir / "traces").glob("*.jsonl")):
            shutil.copy2(p, dst / "traces" / p.name)
            files.append(dst / "traces" / p.name)
        shutil.copy2(run_dir / "summary.json", dst / "summary.json")
        files.append(dst / "summary.json")
    return files


def scan(files: list[Path]) -> None:
    key = (os.environ.get("ANTHROPIC_API_KEY") or "").encode()
    for p in files:
        data = p.read_bytes()
        if (key and len(key) > 8 and key in data) or KEY_RE.search(data):
            sys.exit(f"ABORT: {p.relative_to(STAGE)} contains an API key; nothing was zipped.")
        if is_env_file(p.name):
            sys.exit(f"ABORT: {p.name} staged; nothing was zipped.")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--include-run", type=Path, required=True, help="the run folder that produced output.csv, e.g. runs/full2")
    a = ap.parse_args()
    run_dir = a.include_run if a.include_run.is_absolute() else CODE / a.include_run
    files = stage(run_dir.resolve())
    scan(files)
    if ZIP.exists():
        ZIP.replace(ZIP.with_suffix(".zip.bak"))
    with zipfile.ZipFile(ZIP, "w", zipfile.ZIP_DEFLATED) as z:
        for p in sorted(files):
            z.write(p, p.relative_to(STAGE).as_posix())
    with zipfile.ZipFile(ZIP) as z:
        names = z.namelist()
    bad = [n for n in names if is_env_file(n.rsplit("/", 1)[-1])]
    if bad:
        ZIP.unlink()
        sys.exit(f"ABORT: env files in archive: {bad}")
    print(f"wrote {ZIP} with {len(names)} files; no .env files, no keys found")
    return 0


if __name__ == "__main__":
    sys.exit(main())
