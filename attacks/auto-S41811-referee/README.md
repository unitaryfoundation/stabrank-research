# Autonomous run: referee S41811

Status: referee report written, verdict Correct; card updated; branch, pull request and build still owed (run 1, 2026-12-01).

## Card and why

[[S41811]] is the reduction "EXT$_\gamma$ ([[S39565]]) implies the fixed-error goal [[S41800]]". It is declared `proved` and has no referee. Two of the chains to the goal S41800 listed in `ledger/FRONTIER.md` pass through it (from [[S39565]] in one hop, from [[S4580]] in two), so those chains are only as sound as this card. The proof was written by a collaborator in round 65 (pull request 9), not by this agent, so this agent can referee it.

## Method

Read the Statement and the proof in the Description. Check every step against the cards in `uses` ([[S0001]], [[S0040]], [[S2301]], [[S4550]]) and the hypothesis card [[S39565]]: definitions of $\chi_\delta$, capture and extent, the stabilizer fidelity of $T^{\otimes n}$, the passage from S39565 as stated to the form the Statement quotes, and the arithmetic. Check that the two `proofs` pointers exist and hold the ingredients they are cited for.

## Deviations from `AGENT-BRIEF.md` in this run

- The owner asked for no shell commands. So this run made no branch, no draft pull request, no listing of open pull requests and no `ledger/build.py` run. The work sits in the working tree on `main`. These steps are owed.

## Log

- 2026-12-01 chose the card from *Proved, awaiting a referee* in `ledger/FRONTIER.md`; read S41811 and S39565.
- 2026-12-01 read S0040, S2301, S2300, S4550, S2305, S39566. Wrote `01-referee-S41811.md`: Correct, three remarks, no change required.
- 2026-12-01 card S41811: `status: refereed`, `referees` pointer added, History line added. Statement untouched.

## Next

1. Owed for this claim: `uv run python ledger/build.py`, then branch `auto/S41811-referee`, commit the card and this directory, open the pull request as `[result] S41811: referee, Correct`.
2. Next candidate, same kind and same chains: [[S41812]] (sharp capture implies exact exponent $0.2284$; the only reduction from [[S41673]] to the goal [[S41810]], declared `proved`, no referee). After it: [[S41584]], [[S41582]], [[S41576]], the three unrefereed reductions into [[S41800]].
