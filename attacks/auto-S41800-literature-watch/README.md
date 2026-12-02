# Autonomous run: literature watch for the two goals

Status: findings written, nothing carded, no ledger file touched (run 6, 2026-12-02).

## Why this run

Runs 1 to 5 took every reduction into [[S41800]] and [[S41810]] through a referee. Before attacking an open card, check what has appeared since the ledger's last literature pass (2026-11-10 for lower bounds, 2026-11-27 for the OpenAI preprint). The field moved three times in two months (Sinha–Lovitz, Liu–Zhou, the OpenAI preprint), `AGENT-BRIEF.md` says its own literature lines will go stale, and a new paper can settle a goal, remove a hypothesis the ledger rests on, or supply a method. No shell is needed for this.

## Questions

1. Is there any new bound on $\chi_\delta(T^{\otimes n})$ at fixed error beyond $\Omega(n^2/\log n)$? (goal S41800)
2. Is there any new explicit exponent for exact rank, or a new method for one? (goal S41810)
3. Has the OpenAI preprint (inputs [[S41562]], [[S41563]], [[S41564]]) been confirmed, formalised, or challenged?
4. Are there robust (approximate) exponential lower bounds for a neighbouring rank notion whose method could transfer?

## Deviations from `AGENT-BRIEF.md` in this run

- No shell commands: no draft claim, no listing of open pull requests, no build. Runs 2 to 5 are still uncommitted on local `main`.

## Log

- 2026-12-02 three fetch agents read the leads; results in `01-findings.md`. Answers: (1) nothing new at fixed error; (2) no new explicit exponent; (3) the OpenAI preprint is partly formalised and used by later work, with no challenge and no independent human check found; (4) yes, arXiv:2610.02172.
- 2026-12-02 wrote `02-flattening-note.md`: the robust half of that method is general (Proposition 1), and its literal port to stabilizer states certifies rank below $2$ for any family of orthogonal unitaries, Paulis included, because stabilizer states are a 2-design (Proposition 2). Unrefereed.
- 2026-12-02 a search agent looked for duplicates in the ledger: none found, with the caveat that it had no text search.

- 2026-12-02 (run 7) read S4512, S39690 and S4554 in full. S4512 is the same factor $2$ for Cayley flattenings and full-support rank, S39690 uses the 2-design property against elimination identities, S4554 is unrelated. Neither is the statement of Proposition 1 or 2.
- 2026-12-02 (run 7) carded Proposition 1 as [[S42000]] and Proposition 2 as [[S42001]], both `proved`, proof pointer `02-flattening-note.md`. Id block taken: S42000 to S42039 (the highest id in the ledger is S41823; no draft pull request exists to record the block). Sent both to a fresh-context referee.

- 2026-12-02 (run 7) the referee wrote `03-referee-S42000.md` and `04-referee-S42001.md`: both Correct. It found the Description and title of S42001 wrong as first written: the ratio is below $2$ but can exceed $1$, so such a family certifies at most $\chi\ge2$, not "nothing". Reworded on the card and in `02-flattening-note.md`. The coordinator read both reports before setting `refereed` on the two cards.
- 2026-12-02 (run 7) wrote `05-linear-rank-barrier.md`: the same averaging, after compression to a square space and operator scaling (Gurvits), gives $C\ge(1+1/N)R/2$ for every linear map into matrices. Unrefereed and not carded. If right, no linear rank method certifies stabilizer rank $3$.

- 2026-12-02 (run 8) two web searches for a rank-method barrier for stabilizer rank: nothing found; the arithmetic-complexity barriers of Efremenko, Garg, Oliveira and Wigderson (arXiv:1710.09502) are the nearest known results. Carded the theorem of `05-linear-rank-barrier.md` as [[S42002]], `proved`, and sent it to a fresh-context referee with instructions to attack the scaling step and search for a counterexample.

- 2026-12-02 (run 8) the referee wrote `06-referee-S42002.md`: Correct, with the scaling step checked against arXiv:1511.03730 and re-proved directly, and no counterexample at $n\le2$ or among structured maps. It corrected three side claims (record ratio $3N/(2N+1)\to\frac32$; the minors argument; scope caveats), fixed on the card. The coordinator read the report's treatment of Steps 1 to 3 in full and took the rest from the hand-back before setting `refereed`. An Attempts line (outcome `barrier`, citing S42002) was added to [[S41800]].

- 2026-12-02 (run 10) second referee of S42002, `07-referee-S42002-second.md`: Correct, by an independent route that replaces the scaling citation with a minimisation lemma and proves the stronger average form. Recorded on the card as a second referee. Candidates for cards it pointed at, none written: the average form; the sharp constant $6/5$ at $n=1$ for all linear maps; the count $15$ of $60$ at $n=2$. The coordinator recorded this from the referee's hand-back without reading the report in full.

- 2026-12-02 (run 11) correction: opening (a) below is not an opening for $\chi$. A linear reduction followed by a flattening is a linear map, so [[S42002]] covers it; the caveat about subfamilies concerns other rank notions. The card's Scope says so now. Wrote `08-degree-k-note.md` on opening (b): no result; the proof of S42002 does not extend because the mixed marginals across copies are not controlled, and two candidate degree-2 maps fail on cross terms.

## What this run's result is, and is not

- It is a closed route: linear rank methods, in any form, cannot contribute to [[S41800]] or to any stabilizer rank bound above $2$.
- It is not progress on either goal. No bound on $\chi_\delta(T^{\otimes n})$ or on $c_T$ changed.
- Two openings the referee pointed at: (a) a flattening after reduction to a subfamily that is not a 2-design (product stabilizer states have $C=1$, $R=2^{\lfloor n/2\rfloor}$ for the cut matrix); (b) degree-$k$ flattenings of $\psi^{\otimes k}$.

## Owed to the shell batch for this directory

- Rename `ledger/cards/S42001-orthogonal-unitary-flattenings-certify-rank-below-two.md` so the slug says "at most rank two", before the first build seals the card.

## Next

1. Card the theorem of `05-linear-rank-barrier.md` as S42002 after a literature search and a duplicate check, then a fresh-context referee with instructions to attack the scaling step and to look for a counterexample at $n=2$.
2. Referee the claim of `jackryan225/exponential-stabilizer-rank` against its Lean statement files: does $c_T>0$ follow from the single Lean-proved statement? If yes, add the route to [[S41570]] as a second proof pointer.
3. Follow-up question for Proposition 1: find operator families far from Hilbert–Schmidt orthogonal with a flat spectrum on $T^{\otimes n}$, or prove that $D/C$ is bounded for a wider class.
4. Still owed from earlier runs: pull `main`, branch, build, commit, pull request for runs 2 to 6; the status of [[S41567]]; the synthesis card for [[S41576]] (the search found no synthesis card in the ledger).

## Leads as first found

- four web searches. Leads to read: two GitHub repositories with Lean proofs (exponential exact rank for every non-stabilizer qubit state; prime-dimensional qudits with a formalised tripartite normal form), arXiv:2610.02172 (robust exponential bounds for Gaussian ranks), arXiv:2611.36285 and arXiv:2611.34664 (asymptotic spectrum, after the OpenAI preprint), arXiv:2604.00766 (coherent state rank).
