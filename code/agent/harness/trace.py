"""Per-case JSONL traces and usage accounting."""
from __future__ import annotations

import datetime as dt
import json
import threading
from pathlib import Path

from agent import config


def now() -> str:
    return dt.datetime.now(dt.timezone.utc).astimezone().isoformat(timespec="seconds")


def usage_of(resp) -> dict:
    u = resp.usage
    return {"model": getattr(resp, "model", config.MODEL),
            "input_tokens": u.input_tokens or 0,
            "cache_write_tokens": getattr(u, "cache_creation_input_tokens", 0) or 0,
            "cache_read_tokens": getattr(u, "cache_read_input_tokens", 0) or 0,
            "output_tokens": u.output_tokens or 0}


def cost_of(u: dict) -> float:
    p = config.PRICES.get(u["model"]) or config.PRICES[config.MODEL]
    return (u["input_tokens"] * p["input"] + u["cache_write_tokens"] * p["cache_write"]
            + u["cache_read_tokens"] * p["cache_read"] + u["output_tokens"] * p["output"]) / 1e6


def _scrub(block):
    """JSON-safe copy of a content block, without image bytes or thinking signatures."""
    if hasattr(block, "model_dump"):
        block = block.model_dump(exclude_none=True)
    if isinstance(block, dict):
        out = {}
        for k, v in block.items():
            if k == "signature":
                continue
            if k == "source" and isinstance(v, dict) and v.get("type") == "base64":
                out[k] = {"type": "base64", "media_type": v.get("media_type"), "data": "<image omitted>"}
            else:
                out[k] = _scrub(v)
        return out
    if isinstance(block, list):
        return [_scrub(x) for x in block]
    return block


class Trace:
    def __init__(self, path: Path):
        path.parent.mkdir(parents=True, exist_ok=True)
        self.f = open(path, "w", encoding="utf-8", newline="\n")
        self.lock = threading.Lock()

    def write(self, kind: str, **data) -> None:
        rec = {"ts": now(), "type": kind, **_scrub(data)}
        with self.lock:
            self.f.write(json.dumps(rec, ensure_ascii=False, default=str) + "\n")
            self.f.flush()

    def close(self) -> None:
        self.f.close()
