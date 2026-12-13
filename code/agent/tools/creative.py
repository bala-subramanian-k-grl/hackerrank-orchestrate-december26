"""view_creative: the ad's copy and CTA, plus its images or video frames as image blocks."""
from __future__ import annotations

import base64
import json
import re
import subprocess
import threading
from functools import lru_cache

import imageio_ffmpeg

from agent import config
from agent.data.case_view import CaseView, media_list

_FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
_LOCK = threading.Semaphore(4)   # keep ffmpeg processes bounded under concurrency


@lru_cache(maxsize=256)
def video_duration_ms(path: str) -> int | None:
    p = subprocess.run([_FFMPEG, "-hide_banner", "-i", path], capture_output=True, text=True, errors="replace")
    m = re.search(r"Duration: (\d+):(\d+):(\d+(?:\.\d+)?)", p.stderr)
    if not m:
        return None
    h, mi, s = m.groups()
    return int((int(h) * 3600 + int(mi) * 60 + float(s)) * 1000)


@lru_cache(maxsize=2048)
def _frame_jpeg(path: str, t_ms: int) -> bytes:
    with _LOCK:
        p = subprocess.run(
            [_FFMPEG, "-hide_banner", "-loglevel", "error", "-ss", f"{t_ms / 1000:.3f}", "-i", path,
             "-frames:v", "1", "-vf", f"scale='min({config.FRAME_MAX_WIDTH},iw)':-2",
             "-q:v", "4", "-f", "image2pipe", "-vcodec", "mjpeg", "-"],
            capture_output=True)
    return p.stdout


@lru_cache(maxsize=512)
def _image_bytes(path: str) -> bytes:
    with open(path, "rb") as f:
        return f.read()


def _img_block(data: bytes) -> dict:
    return {"type": "image", "source": {"type": "base64", "media_type": "image/jpeg",
                                        "data": base64.standard_b64encode(data).decode("ascii")}}


def _label(ms: int) -> str:
    return f"{ms // 60000:02d}:{(ms % 60000) / 1000:06.3f}"


def view_creative(cv: CaseView, ad_id: str, timestamps_ms=None, **_) -> tuple[list[dict], dict]:
    """Return (content blocks for the tool_result, small summary for the trace)."""
    ad = cv.s.ads.get(ad_id)
    if not ad or ad["campaign_id"] != cv.campaign_id:
        raise ValueError(f"{ad_id} is not an ad of {cv.campaign_id} or one of its peers")
    media = media_list(ad)
    info = {"ad_id": ad_id, "ad_source": ad["ad_source"], "brand": ad["brand"], "ad_copy": ad["ad_copy"],
            "cta": ad["cta"], "media": media}
    blocks: list[dict] = []
    shown: list[str] = []
    if not media:
        info["kind"] = "text"
    for m in media:
        path = str(cv.s.dir / m["path"])
        if m["kind"] == "image":
            data = _image_bytes(path)
            blocks.append({"type": "text", "text": f"[image] {m['path']}"})
            blocks.append(_img_block(data))
            shown.append(m["path"])
            continue
        dur = video_duration_ms(path)
        info["video_duration_ms"] = dur
        ts = [int(t) for t in (timestamps_ms or [])][: config.MAX_FRAMES_PER_CALL]
        if not ts and dur:
            ts = [int(dur * (i + 0.5) / 4) for i in range(4)]
        if timestamps_ms and len(timestamps_ms) > config.MAX_FRAMES_PER_CALL:
            info["note"] = f"only the first {config.MAX_FRAMES_PER_CALL} timestamps were used"
        for t in ts:
            if dur and t >= dur:
                blocks.append({"type": "text", "text": f"[frame] {ad_id} @ {_label(t)}: past the end of the video"})
                continue
            data = _frame_jpeg(path, t)
            if not data:
                blocks.append({"type": "text", "text": f"[frame] {ad_id} @ {_label(t)}: could not decode"})
                continue
            blocks.append({"type": "text", "text": f"[frame] {ad_id} @ {_label(t)} ({t} ms, original file clock)"})
            blocks.append(_img_block(data))
            shown.append(f"{m['path']}@{t}ms")
    blocks.insert(0, {"type": "text", "text": json.dumps(info, ensure_ascii=False, separators=(",", ":"))})
    return blocks, {"ad_id": ad_id, "shown": shown}
