# auto-S40761-referee-multi-cluster-barrier: referee the multi-cluster elimination barriers

Agent C, third claim, started 2026-12-02. Card ids reserved: S42128 to S42159 (the rest of the
block S42120-S42159 assigned to agent C; S42120-S42127 are used by PRs 15 and 20).

## Cards

- S40760: exact 3-cluster symplectic elimination, factor $4^{1/3}$ per state (proved, unrefereed).
- S40761: multi-cluster codimension barrier, $2^{\lceil m/2\rceil}$ floor (proved, unrefereed).
- S41000: universal non-code multi-cluster elimination barrier (proved, unrefereed; uses S40761).

## Why

They are the recorded barriers on S39565 (EXT_gamma), which implies the goal S41800 through the
refereed S41811. Every attempt on S39565 cites them to rule out recursions, yet none is
refereed. Refereeing is the brief's preferred move when a live card's barriers rest on
unrefereed proofs. A direct attack on MESO (S42125, PR 20) was considered first and set aside:
iterating the square-rank transfer with a qubit count only reproduces S2301's exponent
$\sqrt{K\log K}$.

## Method

Fresh-context referees, one per card (S41000 after S40761), each given only the card, the proof
file and the cards in `uses`. Gap or Wrong verdicts are recorded in History; repairs, if any, go
to new cards in the reserved block and to a new referee.

## Log

- 2026-12-02 run 3: claimed (PR 23). Three fresh referees started in parallel: files
  01 (S40760), 02 (S40761), 03 (S41000; it takes S40761 as given, so its effective status
  follows S40761).
- S40761: referee 02 Correct; card set refereed.
- S40760: referee 01 Correct; card set refereed. Caveat recorded in History: Clause 4's
  $4+O(2^{-r/2})$ is the coefficient of $b$; the additive term grows like $2^{r/2}$ at
  $\eta=2^{-r/2}$, so the $2^{2/3}$-per-state reading needs a fixed $\eta$ and factor $4(1+\eta)$.
- S41000: referee 03 Wrong on the last sentence of (c) only: "$(1-o(1))4$, so cost $<4$ is
  impossible" needs $\delta\to0$, which is not assumed. I checked the counterexample
  ($A=I-2^{-n}(I-P_W)$, $M_\sigma=|\sigma\rangle\langle\sigma|(I-P_W)$, cost $\le1$). Statement at fault, so
  S41000 is deprecated, superseded by S42128 (true clauses verbatim, floors
  $8(1-\delta)^2/(1+2^{3-n})$ and $4(1-\delta)^2/(1+2^{2-n})$; proof `04-successor-S42128.md`).
  Fresh referee for S42128 started (file 05).
- S42128: referee 05 Correct; card set refereed. All four claim cards are settled: S40760,
  S40761, S42128 refereed; S41000 deprecated. Ready for review.

## Not done

Nothing on these cards. Their consequence for S39565 is unchanged: the multi-cluster
code-valued recursions stay capped at $\gamma=\frac12$ (S40761, S42128), and S40760's
$2^{2/3}$-per-state gain carries an additive term that must be paid at fixed $\eta$.
