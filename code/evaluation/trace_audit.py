"""Read one agent trace: what was fetched, what the agent saw, how the run ended."""
from __future__ import annotations

import json
import re
from pathlib import Path

ID_RE = re.compile(r"\b(?:case|campaign|scope|delivery|ad|outcome-report|secondary-report|ad-limit|ab-test|video-segment)_\d+\b")


def read_trace(path: Path) -> dict:
    out = {"exists": path.exists(), "tools": [], "seen_ids": set(), "status": None, "reason": "", "repairs": [],
           "turns": 0, "calls": 0, "usage": [], "checks": [], "creative_views": []}
    if not path.exists():
        return out
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        r = json.loads(line)
        t = r["type"]
        if t == "start":
            out["seen_ids"] |= set(ID_RE.findall(r.get("first_message", "")))
            out["as_of"] = r.get("as_of")
        elif t == "assistant":
            out["usage"].append(r["usage"])
        elif t == "tool":
            out["tools"].append(r["name"])
            o = r.get("output")
            out["seen_ids"] |= set(ID_RE.findall(o if isinstance(o, str) else json.dumps(o)))
            if r["name"] == "view_creative":
                out["creative_views"].append(r.get("input", {}).get("ad_id"))
                out["seen_ids"].add(r.get("input", {}).get("ad_id", ""))
        elif t == "check":
            out["checks"].append({"ok": r["ok"], "n_errors": len(r.get("errors", []))})
        elif t == "final":
            out.update(status=r["status"], reason=r.get("reason", ""), repairs=r.get("repairs", []),
                       turns=r.get("turns", 0), calls=r.get("calls", 0))
    return out
