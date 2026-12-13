"""Label each request with its question family.

Used for reports, choosing pilot cases and the evaluator's template checks.
The agent never sees these labels: it reads every question itself.

T01-T15 match a templated opening sentence exactly. B1-B6 group one-off
questions by keyword, and OVERRIDES fixes the cases the keywords get wrong.
Run `python -m agent.question_types [dataset_dir]` from code/ for a summary.
"""
from __future__ import annotations

import collections
import csv
import re
import sys
from pathlib import Path

# (family, regex on the full question). First match wins, so specific rules go first.
RULES: list[tuple[str, str]] = [
    ("T01 efficient-delivery", r"^Where would the next spend be backed by the most efficient qualified delivery for"),
    ("T02 which-creative-earns", r"^Which creative earns the next \$\d+ when the client is optimizing for"),
    ("T03 usable-spend-before-cutoff", r"^Which additional spend can we actually use for .* before the next operating cutoff"),
    ("T04 deck-credits-creative", r"^The latest performance deck credits one creative for"),
    ("T05 team-credits-edit", r"^The account team credits a single creative edit for the improvement in"),
    ("T06 revise-after-launch", r"^The client asks whether to revise the next creative after a disappointing launch for"),
    ("T07 funnel-disagrees", r"^The client asks why .* and the final result disagree"),
    ("T08 split-two-markets", r"^How should we split \$\d+ across the two approved markets for"),
    ("T09 review-ab-report", r"^Review the A/B report for"),
    ("T10 commit-last-min-evidence", r"^Can we commit the last \$\d+ today\?"),
    ("T11 past-report-stronger", r"^A past campaign report looks stronger\."),
    ("T12 placement-review-keep-visible", r"^Which existing ad can we fund under the placement review"),
    ("T13 peer-engagement-target", r"^Can we use .* to set an engagement target for the next creative test\?"),
    ("T14 shared-cap", r"^The client has \$\d+ left\..*shared cap"),
    ("T15 per-ad-contribution-block", r"^We can run one more \$\d+ block for"),
    ("B1 fixed-booking-projection", r"(signed|fixed) (booking|block|reservation|quote|media plan)|full-budget alternatives|fixed (quotes|reservations|media bookings|booking options)|full placement|signed (basket|per-basket|per-order|whole-order) contribution|signed contribution (for each|terms for each)|Finance signed the economics|reserved one Air Monarch IV media block|finalized order count, product mix contribution|booked amounts and the seven-day|signed booking windows|signed reservations|booking that justifies its spend"),
    ("B5 audit-gated-floor", r"audit|dashboard has a newer result|minimum share of relevant companies|quality floor"),
    ("B4 rollout-plus-test-design", r"Use the mature evidence to fund the approved rollout|signed (test inventory|prices?|quote)|by the .* readout|have a result by that review|Price the .* experiment|balance can buy the"),
    ("B3 ab-reconciliation", r"[Rr]econstruct|[Rr]econcile the assignment|strong Fold8 challenger|delivery blocks behind the reported caption lift|Telugu version|English and Spanish arms|completed comparison and the latest returns review"),
    ("B2 creative-compliance", r"actual|handoff|placement note|clearance|sign-off|signed (render|production note|creative and destination|conditions|placement)|trafficking note|inventory note|portion (viewers saw|that actually ran)|what played|served cut|playback window|footage|thumbnails|address visible|inventory-approved product card|placement approval|works without sound|existing gallery"),
    ("B6 new-creative-brief", r"needs a brief for one new"),
]
_COMPILED = [(fam, re.compile(rx, re.S)) for fam, rx in RULES]

# Hand-checked one-off questions whose keywords point to the wrong family.
OVERRIDES: dict[str, str] = {
    **dict.fromkeys(["case_52", "case_107", "case_457", "case_596", "case_642", "case_643"], "B3 ab-reconciliation"),
    **dict.fromkeys(["case_50", "case_88"], "B4 rollout-plus-test-design"),
    **dict.fromkeys(["case_308", "case_477"], "B1 fixed-booking-projection"),
    "case_101": "B2 creative-compliance",
}

# What each family mainly asks for, on top of the allocation every case needs.
QUESTION_TYPE: dict[str, str] = {
    "T01": "1 fund the best option within limits", "T02": "1 fund the best option within limits",
    "T03": "1 fund the best option within limits", "T10": "1 fund the best option within limits",
    "T14": "1 fund the best option within limits",
    "B1": "2 pick a fixed booking by formula", "T15": "2 pick a fixed booking by formula",
    "T04": "3 check a claim or benchmark", "T11": "3 check a claim or benchmark",
    "T07": "3 check a claim or benchmark", "B5": "3 check a claim or benchmark",
    "T05": "4 read a completed A/B test", "T09": "4 read a completed A/B test",
    "B3": "4 read a completed A/B test",
    "T06": "5 propose a future test", "T08": "5 propose a future test",
    "B4": "5 propose a future test",
    "T12": "6 inspect the creative", "T13": "6 inspect the creative",
    "B2": "6 inspect the creative", "B6": "6 inspect the creative",
}

UNMATCHED = "UNMATCHED"


def classify(case_id: str, question: str) -> str:
    """Return the family label for one request, or UNMATCHED."""
    if case_id in OVERRIDES:
        return OVERRIDES[case_id]
    for fam, rx in _COMPILED:
        if rx.search(question):
            return fam
    return UNMATCHED


def question_type(family: str) -> str:
    return QUESTION_TYPE.get(family.split(" ", 1)[0], UNMATCHED)


def classify_file(requests_csv: Path) -> dict[str, str]:
    """Map case_id to family for every row of a requests CSV."""
    with open(requests_csv, encoding="utf-8", newline="") as f:
        return {r["case_id"]: classify(r["case_id"], r["question"]) for r in csv.DictReader(f)}


def _summary(dataset_dir: Path) -> None:
    labels = classify_file(dataset_dir / "marketing_requests.csv")
    by_family: dict[str, list[str]] = collections.defaultdict(list)
    for cid, fam in labels.items():
        by_family[fam].append(cid)
    by_type = collections.Counter(question_type(f) for f in labels.values())
    for t in sorted(by_type):
        print(f"{t}: {by_type[t]}")
        for fam in sorted(f for f in by_family if question_type(f) == t):
            print(f"    {fam:36} {len(by_family[fam]):3}  e.g. {by_family[fam][0]}")
    print(f"TOTAL {len(labels)}")


if __name__ == "__main__":
    default = Path(__file__).resolve().parents[2] / "dataset"
    _summary(Path(sys.argv[1]) if len(sys.argv) > 1 else default)
