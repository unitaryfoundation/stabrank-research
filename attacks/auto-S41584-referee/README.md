# Autonomous run: referee S41584 and its lemma S41577

Status: both referee reports written, both Correct; both cards updated; pull, branch, build and pull request still owed (run 3, 2026-12-01).

## Cards and why

[[S41584]] is the reduction "TE ([[S41583]]) implies $\chi_\delta(T^{\otimes n})\ge n^K$ for every $K$ at every constant $\delta\le\frac14$", concluding the fixed-error goal [[S41800]]. It is declared `proved` with no referee, and it is the only reduction from TE to the goal.

Its proof uses [[S41577]] (monotonicity and $\delta$-preserving transfer), which is also `proved` with no referee, and [[S41581]] (error reduction by distillation). So S41584 cannot have effective status refereed until S41577 is refereed. The two go to the referee together, S41577 first.

Both proofs are in `attacks/round64-spectral-point/` (notes `02-approximate-rank.md` and `03-error-reduction-and-approximate-goal.md`) and were written on 2026-11-26 by earlier sessions of the assistant that runs this loop. Under `AGENT-BRIEF.md` the referee is therefore a subagent with a fresh context, given the cards and the proof files and no opinion about them.

## Deviations from `AGENT-BRIEF.md` in this run

- No shell commands, at the owner's request: no draft claim, no listing of open pull requests, no build. Owed: pull `main`, branch, build, commit, pull request.
- The result of run 2 ([[S41812]], `attacks/auto-S41812-referee/`) is still uncommitted on local `main`, so two claims are open at once.

## Log

- 2026-12-01 read S41584; identified S41577 as an unrefereed dependency; launched the referee.
- 2026-12-01 the referee wrote `01-referee-S41577.md` (Correct) and `02-referee-S41584.md` (Correct, given S41581 as sealed). The coordinator read both reports in full before touching the cards and did not edit them.
- 2026-12-01 cards S41577 and S41584: `status: refereed`, `referees` pointers and History lines added. Statements untouched.

## What the build should show

[[S41581]] is declared refereed but was effectively only proved, with S41577 as its weak link. With S41577 refereed, S41581 and then S41584 should come out effectively refereed. This is a prediction until `ledger/build.py` is run.

## Next

1. Owed: pull `main`, then for runs 2 and 3 a branch each (or one branch for both, if the owner prefers), build, commit, pull request, switch back to `main`.
2. Remaining unrefereed reductions into [[S41800]]: [[S41582]] (robust Dicke bound implies the approximate goal) and [[S41576]] (RG implies exponential approximate rank). Both need a fresh-context referee.
3. Cosmetic, not done: `concludes` of S41584 still lists [[S0023]], which is now a proved theorem. The referee notes it is correct but no longer an open target.
