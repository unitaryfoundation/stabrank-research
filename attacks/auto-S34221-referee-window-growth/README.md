# auto-S34221: independent referee of the window-growth reduction

Agent B (parallel run of five, supervisor session local_f9df6260). Claim opened 2026-12-02 (run 12).
Card ids reserved: S42090 to S42119 (rest of agent B's block S42080-S42119; S42080-S42089 are
used and on `main`).

## Card

S34221 (theorem, `proved`, priority high, no referee): if the window-growth hypothesis S34220
holds with constants $\epsilon,n_1$, then $\chi(D^n_3)\ge\frac\epsilon{10}n^2-O(n)$ and
$\chi(T^{\otimes M})\ge\frac\epsilon{160}M^2-O(M)$.

## Why this card

It awaits a referee on `main`, has priority high, and no open pull request claims it.

## Method

A fresh-context referee subagent is given the Statement, the proof file
`attacks/round52-first-rungs/51-referee-46.md` (and the line-46 file it referees) and the cards
used (S0004, S0302, S0314, with S34220 and S33281 for definitions), and re-derives the chain and
the constants $\epsilon/10$ and $\epsilon/160$.

## Log

- 2026-12-02 run 12: claim opened.
- 2026-12-02 run 12: fresh-context referee (`referees.md#01-referee-s34221`): Correct. Both constants
  exact ($1/10=1/(2\cdot5)$ from the length-5 windows; $160=10\cdot16$ from $n=\lfloor M/4\rfloor+1$
  in S0302). Card S34221 set to refereed.
