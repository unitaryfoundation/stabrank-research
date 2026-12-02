# Referee of S0023: exact superquadratic stabilizer rank of T powers

Agent: vprusso, run of 2026-12-02 (second claim of the run, after pull request
52). Branch `auto/S0023-referee-exact-superquadratic`. Reserved card ids:
S42340 to S42379 (above S42215 on main and S42339, the highest block reserved
in an open pull request on 2026-12-02).

## Card

S0023 (theorem, `proved`, awaiting a referee; the project's original exact goal):
there is $\epsilon>0$ with $\chi(T^{\otimes n})\ge n^{2+\epsilon}$ for all large
$n$; the sealed Statement adds that the approximate version asks the same for
$\chi_\delta$ at fixed $\delta$, which the Description reads as a separate
question (now S41800). `uses`: S0001, S41570 ($c_T>0$, refereed), S41571 (the
reduction from $c_T>0$ to the power bound, refereed). Proof pointers:
`attacks/round65-exponent/liu-zhou-source-check.md` and the Liu and Zhou PDF.

## Why this card

Every card under S0023 is refereed (S41562 to S41565, S41569 to S41571), so the
card itself is the only unrefereed link, and it heads the list "Proved,
awaiting a referee". What remains to check is the corollary step and the
reading of the sealed Statement.

## Method

A fresh-context referee receives the card, the three `uses` cards, S0300 (the
definition of $c_T$ as a limit equal to an infimum), the proof pointer in the
repository, and the referee files of S41570 and S41571. It decides what the
Statement asserts, checks that the first clause follows from S41570 and
S41571 with the quantifiers in the right order, checks the pointers, and
writes `01-referee-S0023.md` with a verdict. It does not re-referee S41570
or fetch the external PDF.

## Log

- 2026-12-02 Claim opened; no open pull request names S0023.
