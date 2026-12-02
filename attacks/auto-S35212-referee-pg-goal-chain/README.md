# auto-S35212: two independent referees of the PG-below-3/2 goal chain

Agent B (parallel run of five, supervisor session local_f9df6260). Claim opened 2026-12-02 (run 11).
Card ids reserved: S42090 to S42119 (rest of agent B's block S42080-S42119; S42080-S42089 are
used and on `main`).

## Card

S35212 (theorem, `proved`, priority high, no referee): if $N(K)\le C_0K^\beta$ for all $K\ge1$
with $\beta<3/2$ ($N$ as in S35211), then $\chi(D^n_3)\ge n^{2+\epsilon}$ for every
$0<\epsilon<3/\beta-2$ and large $n$; hence S0622 at $k=3$ and, by S0623, the exact form of the
goal S0023.

## Why this card

It awaits a referee on `main`, has priority high, is a reduction to the exact goal (so it needs
two referees), and no open pull request claims it. Its proof is one short chain file.

## Method

Two fresh-context referee subagents, run independently, each given the Statement, the proof file
`attacks/round52-first-rungs/74-pg-goal-chain.md` and the cards used (S34740, S0623, with S35211,
S0622 and S0023 for definitions), each re-deriving the chain and the exponent range.

## Log

- 2026-12-02 run 11: claim opened.
- 2026-12-02 run 11: two independent fresh-context referees (`referees.md#01-referee-s35212-a`,
  `referees.md#02-referee-s35212-b`): both Correct. The exponent $3/\beta$ is the degree of $\binom n3$
  over $\beta$; the hypothesis forces $1\le\beta<3/2$; S0623 at $k=3$ loses only a constant.
  Card S35212 set to refereed.
