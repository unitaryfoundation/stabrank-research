# Round 37: referee the remaining proved cards

Date 2026-10-31, branch `helium`, from `main` at d9bcd58. Round 36 refereed every card with a live dependent. This round referees the 160 `proved` theorems, propositions and lemmas that have none, so that `proved` means refereed across the ledger apart from computation cards. S2385 is left out: it already has a Gap verdict from round 36.

The rules, method and report format are those of `attacks/round36-referee/00-brief.md`, up to the heading "Coordinator afterwards". Verdicts follow the same scale, and the coordinator applies them the same way: Correct, or Minor that holds as sealed, becomes `refereed`; Wrong becomes `refuted` with a narrow successor; other verdicts go in History with the status unchanged.

Referee files are `referee-R01.md` and up in this directory. Repairs, if any, are `S4310` and up.
