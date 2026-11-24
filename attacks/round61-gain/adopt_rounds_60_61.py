"""Adopt rounds 60-61 into ledger/cards/.

    uv run python attacks/round61-gain/adopt_rounds_60_61.py [--dry-run]

Same mechanical rules as attacks/round56-milestone/adopt_rounds_53_56.py (kinds mapped,
settled hypotheses moved to `uses`, one-sided assumes/concludes moved to `related`, open
cards never proved), plus the duplicates and supersessions recorded in the two round READMEs:
  * round 60: point reduction kept as S39401 (S39521, S39560 duplicates); superquadratic AND
    kept as S39404 (S39445, S39564 duplicates); S39630 duplicate of S39441; S39444 superseded
    by S39660 (cap added, referee 08); referee-written cards of files 06-10 second-checked by
    referees 11 and 12;
  * round 61: fs(W_3) = 4 kept as S39907 (S40020 duplicate); referee-written cards of files
    05-07 second-checked by referee 09. Referee 10 (second check of S40190-S40192) was stopped
    mid-work at the user's pause, so those cards stay `proved`.
Cards written by referees stay `proved` unless EXTRA_REFS names an independent referee.
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "attacks" / "round56-milestone"))
import adopt_rounds_53_56 as base  # noqa: E402

build = base.build
R60, R61 = "attacks/round60-skeleton-uncertainty/", "attacks/round61-gain/"
base.ROUNDS[:] = [
    (R60, "round 60", {1: ["06-referee-01.md"], 2: ["08-referee-02.md"], 3: ["09-referee-03.md"],
                       4: ["07-referee-04.md"], 5: ["10-referee-05.md"]}),
    (R61, "round 61", {1: ["05-referee-01.md"], 2: ["06-referee-02.md"], 3: ["07-referee-03.md"],
                       4: ["08-referee-04.md"]}),
]
base.SKIP.clear()
base.DEPRECATE.clear()
base.DEPRECATE.update({
    # round 60
    "S39521": "S39401", "S39560": "S39401", "S39445": "S39404", "S39564": "S39404",
    "S39630": "S39441", "S39444": "S39660",
    # round 61
    "S40020": "S39907",
})
base.REFUTE.clear()
base.DOWNGRADE.clear()
base.SETTLE.clear()
base.EXTRA_REFS.clear()
_r11, _r12 = R60 + "11-referee-06-cards.md", R60 + "12-referee-referee-cards.md"
_r09 = R61 + "09-referee-referee-cards.md"
base.EXTRA_REFS.update({cid: [_r11] for cid in ("S39601", "S39603")})
base.EXTRA_REFS.update({cid: [_r12] for cid in ("S39661", "S39662", "S39690", "S39691", "S39692",
                                                "S39720", "S39721", "S39722")})
base.EXTRA_REFS.update({cid: [_r09] for cid in ("S40100", "S40130", "S40131", "S40160", "S40161")})
base.TODAY = "2026-11-24"
PRIORITY_MAP = {"low": "parked", "medium": "normal", "top": "high"}


def patch_cards():
    """Map priorities outside build.PRIORITIES before the base adoption runs."""
    orig_load = base.load_rounds

    def load():
        cards, skipped = orig_load()
        for c in cards.values():
            pr = build.as_str(c["fm"].get("priority"))
            if pr and pr not in build.PRIORITIES:
                front, body = base.split_card(c["text"])
                front = base.set_field(front, "priority", PRIORITY_MAP.get(pr, "normal"))
                c["text"] = "---\n" + front.strip("\n") + "\n---\n" + body
                c["fm"], _ = build.parse_front(c["text"])
        return cards, skipped

    base.load_rounds = load


if __name__ == "__main__":
    patch_cards()
    sys.exit(base.main("--dry-run" in sys.argv))
