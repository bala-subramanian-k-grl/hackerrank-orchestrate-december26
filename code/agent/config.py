"""Run settings. No secrets live here: the API key comes from the environment or the repo-root .env."""
from __future__ import annotations

import os
from pathlib import Path

from dotenv import load_dotenv

CODE_DIR = Path(__file__).resolve().parents[1]
REPO_DIR = CODE_DIR.parent
ENV_PATH = REPO_DIR / ".env"
# An ANTHROPIC_API_KEY already set in the environment wins over .env (override=False).
load_dotenv(ENV_PATH, override=False)
DATASET_DIR = Path(os.environ.get("CAMPAIGN_DATASET_DIR", REPO_DIR / "dataset"))
RUNS_DIR = CODE_DIR / "runs"
PROMPT_PATH = CODE_DIR / "agent" / "harness" / "prompts" / "system.md"

MODEL = os.environ.get("CAMPAIGN_MODEL", "claude-sonnet-5-5")
EFFORT = os.environ.get("CAMPAIGN_EFFORT", "medium")
MAX_TOKENS = 32000
TURN_CAP = 25
TURN_WARNING_AT = 20          # one reminder to submit when this many turns are used
CONCURRENCY = 12
CASE_TIMEOUT_S = 900
MAX_RETRIES = 8               # SDK retries for 429 / 5xx / connection errors
USE_FALLBACK = True           # server-side refusal fallback (beta)
FALLBACK_BETA = "server-side-fallback-2026-07-01"
STRICT_SUBMIT = False         # strict submit_plan schema exceeds the API's grammar size limit (400 on 2026-12-13); check_plan validates instead

MAX_FRAMES_PER_CALL = 6
FRAME_MAX_WIDTH = 768

# USD per million tokens: input, 5-minute cache write, cache read, output.
PRICES = {
    "claude-sonnet-5-5": {"input": 2.00, "cache_write": 2.50, "cache_read": 0.10, "output": 10.00},
    "claude-sonnet-5": {"input": 2.00, "cache_write": 2.50, "cache_read": 0.20, "output": 10.00},
    "claude-opus-5-5": {"input": 4.00, "cache_write": 5.00, "cache_read": 0.20, "output": 20.00},
}

def api_key() -> str | None:
    """ANTHROPIC_API_KEY from the environment, or from the repo-root .env loaded above."""
    return os.environ.get("ANTHROPIC_API_KEY") or None
