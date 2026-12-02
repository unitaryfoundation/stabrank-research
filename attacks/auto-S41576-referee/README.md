# Autonomous run: referee S41582 and S41576

Status: three referee reports written, all Correct, two with a stated condition; three cards updated; pull, branch, build and pull request still owed (run 4, finished 2026-12-02).

## Cards and why

These are the last two reductions into the fixed-error goal [[S41800]] that are declared `proved` with no referee.

- [[S41582]]: a robust fixed-layer Dicke bound at $\delta=n^{-C}$ gives $\chi_\delta(T^{\otimes M})=\Omega((M/\log M)^\beta)$ at every constant $\delta\le\frac14$, so [[S0046]] implies the goal.
- [[S41576]]: the robust gap RG ([[S41575]]) implies $\chi_\delta(\Psi^{\otimes N})\ge\rho^N$ and an exponential bound for $T$ powers through the approximate $T$-count.

Both proofs are in `attacks/round64-spectral-point/` and were written on 2026-11-26 by earlier sessions of the assistant that runs this loop, so the referee is a subagent with a fresh context, given the cards and the proof files and no opinion about them. If either card uses a card that is itself `proved` with no referee, the referee is asked to referee that card as well (at most two extra reports), as happened with [[S41577]] in run 3.

## Deviations from `AGENT-BRIEF.md` in this run

- No shell commands, at the owner's request: no draft claim, no listing of open pull requests, no build. Owed: pull `main`, branch, build, commit, pull request.
- Runs 2 and 3 ([[S41812]], [[S41577]], [[S41584]]) are still uncommitted on local `main`.

## Log

- 2026-12-01 launched the referee.
- 2026-12-02 the referee wrote `01-referee-S41582.md` (Correct), `02-referee-S41568.md` (Correct given the literature card S41567; S41568 is an unrefereed dependency of S41576) and `03-referee-S41576.md` (Correct for the Statement). The coordinator read all three in full before touching the cards and did not edit them.
- 2026-12-02 cards S41582, S41568, S41576: `status: refereed`, `referees` pointers and History lines added. Statements untouched.
- The referee reports one shell call (a no-op `echo`) made against its instructions; the permission system denied it and nothing ran.

## Two open points the referee found

1. **S41567 has no referee.** It is the literature card for the tripartite stabilizer normal form (Bravyi, Fattal, Gottesman, arXiv:quant-ph/0504208). S41568 rests on it, so S41568 and S41576 stay effectively `proved` after the build. Closing this needs someone to open the paper and confirm the statement and its location.
2. **S41576 reaches S41800 for a general witness only through an uncarded literature bound**, $\tau_\epsilon(\Psi)=O_j(\log(1/\epsilon))$ for a fixed state on $3j$ qubits (state preparation plus Ross-Selinger synthesis). For an exact Clifford+$T$ witness the Statement suffices. `ledger/README.md` rule 3 asks for a card for every dependency, so a short literature card is owed, and `concludes: [S41800]` rests on the Description until it exists.

## Run 12 (2026-12-02): open point 2 closed

`04-synthesis-and-rate.md` proves the synthesis bound (Proposition A, carded as [[S42003]]) and the rate for a general witness (Proposition B, carded as [[S42004]]). A fresh-context referee wrote `05-referee-S42003.md` and `06-referee-S42004.md`: both Correct. It found a wrong side remark about the global phase (reworded) and one unjustified step, $N\le m$, which needed a lower bound on the constant (a sentence was added, and "$A_q\ge1$" was put into the Statement of S42003 before any build sealed it). Both cards are `refereed`. Open point 1 was closed in run 10 by a fresh-context referee of [[S41567]]. The coordinator recorded the verdicts from the referee's hand-back without reading the two reports in full.

## Next

1. Owed: pull `main`, branch, build, commit, pull request for runs 2, 3 and 4.
2. Close the two open points above: read Bravyi-Fattal-Gottesman and referee S41567; card the synthesis bound with a literature pointer. Both need the papers, so web access.
3. After that every reduction into S41800 listed in `ledger/FRONTIER.md` is refereed, and the loop moves from refereeing to an open card.
