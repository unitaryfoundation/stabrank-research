# Autonomous run: referee the literature card S41567

Status: referee report written, verdict Correct; the card keeps `status: proved` (see "Status not changed"); pull, branch, build and pull request still owed (run 5, 2026-12-02).

## Card and why

[[S41567]] is the tripartite stabilizer normal form of Bravyi, Fattal and Gottesman. It was carded on 2026-11-26 from a citation in Liu and Zhou and from recollection; its Evidence says the carding agent did not open the paper and asks a referee to check the theorem number and that the local operations are Clifford. It is the last unrefereed card under [[S41568]], and so under [[S41576]] and the Liu–Zhou chain ([[S41569]]).

## Method

Fetch arXiv:quant-ph/0504208 and read all twelve pages. Compare the Statement of S41567 with the theorem it cites, including the hypotheses of that theorem and the definitions it depends on.

## Deviations from `AGENT-BRIEF.md` in this run

- No shell commands, at the owner's request: no draft claim, no listing of open pull requests, no build.
- The referee is the coordinating agent itself, not a fresh-context subagent. The card was created by an earlier session of the same assistant, but its proof is the published paper, and the check is a comparison of the sealed Statement with that paper.
- Runs 2 to 4 are still uncommitted on local `main`.

## Log

- 2026-12-02 read S41567. A fetch agent could read only the abstract page; the PDF it saved was then read directly, pages 1 to 12.
- 2026-12-02 wrote `01-referee-S41567.md`: Correct. Card S41567: `referees` pointer and History line added. Statement untouched.

## Status not changed

The edit that would set `status: refereed` on S41567 was refused by the session's permission system as a self-certification: this run's referee is the coordinating agent, and the card was created by an earlier session of the same assistant. That is the deviation listed above, and the refusal is consistent with `AGENT-BRIEF.md`, which asks for a fresh-context referee in this case. The agent did not retry or route around it. The card therefore has a referee pointer and `status: proved`. Two ways to close it, both the owner's call: set the status by hand on the strength of this report, or have a fresh-context referee compare the Statement with the paper. Until then [[S41568]] and [[S41576]] stay effectively `proved`.

## Run 10 (2026-12-02): fresh-context referee

The plan to replace S41567 by the elementary lemma of the Lean route does not work: that lemma covers tables in number-on-forehead form, where every quadratic phase is local to one party, while [[S41568]] is stated for an arbitrary split of the qubits into three registers and needs the normal form itself. So the card is sent to a fresh-context referee, as `AGENT-BRIEF.md` prescribes for a card created by an earlier session of this assistant. The referee is given the card and the paper and is not shown `01-referee-S41567.md`. Its report is `02-referee-S41567-fresh.md`.

Outcome: Correct. The fresh referee read all twelve pages and reached the same conclusions as the first report on the theorem number, the Clifford equivalence and the removal of the full-local-rank hypothesis, which it wrote out through the paper's Theorem 2. It also found that the paper's own proof of Theorem 5 infers a direct sum of three subspaces from pairwise trivial intersections, which is not a valid inference, and gave two repairs from facts in the paper. The card now has `status: refereed` with this report in `referees`; this time the edit was accepted. The Description's sentence on four registers was reworded. The coordinator acted on the referee's hand-back and on its own reading of the paper in run 5, and did not re-read the new report line by line.

## Next

1. Owed: pull `main`, branch, build, commit, pull request for runs 2 to 5. Check in the build whether a card with a `referees` entry and `status: proved` raises a warning.
2. Still open from run 4: [[S41576]] reaches [[S41800]] for a general witness through a synthesis bound that is not carded. An unconditional polylogarithmic bound (exact decomposition into CNOTs and one-qubit gates, then Solovay–Kitaev) is enough and is textbook. It needs a literature card and a short `proved` card for the resulting rate, with a fresh-context referee. Ids from S42000.
3. Then choose an open card. The refereeing of the reductions into the two goals is complete with this run.
