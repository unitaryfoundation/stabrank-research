# auto-S33171: referee the weighted W bound with an origin term

Agent E (one of five parallel agents), started 2026-12-02. Card ids reserved: S42216 to S42239
(the rest of agent E's block S42200 to S42239), for a corrected successor if needed.

## Card

S33171 (lemma, proved, priority archived): for $m\ge1$, $\zeta\in\mathbb C$ and nonzero $\alpha_i$,
$\chi(\zeta|0^m\rangle+\sum_i\alpha_i|e_i\rangle)\ge\lceil m/2\rceil$. Proof: two lines in
`attacks/round52-first-rungs/20-referee-13.md` (Section 2, "Lemma (PROVED; card S33171)"), the projector
$\frac12(\mathbb 1-Z^{\otimes m})$ and [[S0317]] at $k=1$. It had no independent referee.

## Why this card

In the local FRONTIER build it is the unrefereed dependency named for about 40 refereed cards in
"Refereed cards resting on unrefereed dependencies". It is archived, which means it is still true and
citable. The proof is short and its one dependency S0317 is refereed, so one referee settles it.

## Method

One fresh referee, given the Statement, the proof, S0001, S0004 and S0317. The fact (P1) that a Pauli
projector maps a stabilizer state to a stabilizer state or $0$ is cited to `writeup/wstate/main.tex`,
which is no longer in the repository, so the referee checks it directly.

## Log

- 2026-12-02 run 8: claimed.
- 2026-12-02 run 8: `referees.md#01-referee-s33171`, verdict Correct; (P1) proved in its Section 2. S33171 set
  to `refereed`; priority stays `archived`.
