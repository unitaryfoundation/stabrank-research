"""Adopt rounds 57-59 into ledger/cards/.

    uv run python attacks/round59-bk-star/adopt_rounds_57_59.py [--dry-run]

Same mechanical rules as attacks/round56-milestone/adopt_rounds_53_56.py (kinds mapped,
settled hypotheses moved to `uses`, one-sided assumes/concludes moved to `related`, open
cards never proved), plus the supersessions and edits recorded in the three round READMEs:
  * round 57: S37701, S37703, S37743, S37783, S38096, S38097 superseded; duplicate 32/25
    corollaries deprecated in favour of S37820 / S37700; S37660 assumes S37910 instead of
    S33303; S37746 parked; S0336 History notes the dichotomy S37784;
  * round 58: S38257, S38294, S38372 superseded; S38222 (round 57) refereed by round 58
    files 04 (independent proof) and 06 (referee);
  * round 59: S38720, S38604, S38641, S38643, S38982, S39267 superseded; S38983 duplicate of
    S39101.
Cards written by referees or the coordinator stay `proved` unless EXTRA_REFS names an
independent referee.
"""
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "attacks" / "round56-milestone"))
import adopt_rounds_53_56 as base  # noqa: E402

build, REPO, LEDGER = base.build, base.REPO, base.LEDGER
R57, R58 = "attacks/round57-layer-three/", "attacks/round58-tower-growth/"
R59 = "attacks/round59-bk-star/"
base.ROUNDS[:] = [
    (R57, "round 57", {1: ["08-referee-01.md"], 2: ["05-referee-02a.md", "06-referee-02b.md"],
                       3: ["07-referee-03.md"], 4: ["09-referee-04.md"],
                       10: ["14-referee-10.md"], 11: ["16-referee-11.md"],
                       12: ["15-referee-12.md"], 13: ["17-referee-13.md"]}),
    (R58, "round 58", {1: ["05-referee-01.md"], 2: ["07-referee-02.md"],
                       3: ["08-referee-03.md"], 4: ["06-referee-04.md"]}),
    (R59, "round 59", {1: ["07-referee-01.md"], 2: ["08-referee-02.md"], 3: ["06-referee-03.md"],
                       4: ["05-referee-04.md"], 9: ["16-referee-09.md"], 10: ["13-referee-10.md"],
                       11: ["14-referee-11.md"], 12: ["15-referee-12.md"],
                       17: ["19-referee-17.md"], 18: ["20-referee-18.md"]}),
]
base.SKIP.clear()
base.DEPRECATE.clear()
base.DEPRECATE.update({
    # round 57
    "S37701": "S37820", "S37703": "S37850", "S37743": "S37880", "S37783": "S37940",
    "S38096": "S38220", "S38097": "S38221",
    "S37662": "S37700", "S37663": "S37820", "S37741": "S37820",
    "S37780": "S37700", "S37781": "S37820",
    # round 58
    "S38257": "S38410", "S38294": "S38471", "S38372": "S38440",
    # round 59
    "S38720": "S38760", "S38604": "S38820", "S38641": "S38850", "S38643": "S38851",
    "S38982": "S39100", "S38983": "S39101", "S39267": "S39330",
})
base.REFUTE.clear()
base.DOWNGRADE.clear()
base.EXTRA_REFS.clear()
base.EXTRA_REFS.update({
    "S38222": [R58 + "04-tower-adversary.md", R58 + "06-referee-04.md"],
})
base.SETTLE.clear()
base.TODAY = "2026-11-23"

FIELD_EDITS = {  # card -> (field, drop, add, note)
    "S37660": ("assumes", "S33303", "S37910",
               "hypothesis corrected to S37910 (MW with theta > 4/5) per the round-57 referee; "
               "S33303 kept in related"),
}
PRIORITY = {"S37746": ("parked", "universal SH kept with lowered priority (spread and box "
                                 "decompositions S37940, S37883 show sharing is not forced)")}
PRIORITY_MAP = {"low": "parked", "medium": "normal", "top": "high"}
LEDGER_HISTORY = {
    "S0336": "- 2026-11-23 rounds 57-59 adoption: round 57 card [[S37784]] shows the "
             "c-separability route contradicts the product conjecture (S0336 and S0339 cannot "
             "both hold).",
}


def patch_cards():
    """Apply FIELD_EDITS / PRIORITY to the round card texts before the base adoption runs."""
    orig_load = base.load_rounds

    def load():
        cards, skipped = orig_load()
        for cid, c in cards.items():
            front, body = base.split_card(c["text"])
            fm, changed = c["fm"], False
            if cid in FIELD_EDITS:
                key, drop, add, note = FIELD_EDITS[cid]
                vals = [d for d in build.as_list(fm.get(key)) if d != drop] + [add]
                rel = list(build.as_list(fm.get("related"))) + [drop]
                front = base.set_field(front, key, base.fmt(vals))
                front = base.set_field(front, "related", base.fmt(list(dict.fromkeys(rel))))
                body = base.add_history(body, f"- 2026-11-23 {note}.")
                changed = True
            pr = build.as_str(fm.get("priority"))
            if cid in PRIORITY:
                front = base.set_field(front, "priority", PRIORITY[cid][0])
                body = base.add_history(body, f"- 2026-11-23 {PRIORITY[cid][1]}.")
                changed = True
            elif pr and pr not in build.PRIORITIES:
                front = base.set_field(front, "priority", PRIORITY_MAP.get(pr, "normal"))
                changed = True
            if changed:
                c["text"] = "---\n" + front.strip("\n") + "\n---\n" + body
                c["fm"], _ = build.parse_front(c["text"])
        return cards, skipped

    base.load_rounds = load


def ledger_history(dry):
    for cid, line in LEDGER_HISTORY.items():
        hits = sorted(LEDGER.glob(f"{cid}-*.md"))
        if len(hits) != 1:
            raise SystemExit(f"cannot find ledger card {cid}: {hits}")
        text = hits[0].read_text(encoding="utf-8")
        front, body = base.split_card(text)
        if line in body:
            continue
        print("ledger History:", hits[0].name)
        if not dry:
            hits[0].write_text("---\n" + front.strip("\n") + "\n---\n" + base.add_history(body, line),
                               encoding="utf-8")


if __name__ == "__main__":
    dry = "--dry-run" in sys.argv
    patch_cards()
    rc = base.main(dry)
    if rc == 0:
        ledger_history(dry)
    sys.exit(rc)
