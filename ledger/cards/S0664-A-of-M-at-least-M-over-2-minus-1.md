---
id: S0664
aliases: [S0664]
kind: theorem
title: A(M) >= 2 floor((M-2)/4) + 2 >= M/2 - 1, so A(14) >= 8 > 2 log2 14 and the log law S0426 is false
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0392, S0421, S0422, S0663, S0662]
assumes: []
concludes: []
related: [S0426, S0132, S0106, S0103, S0668]
proofs: [attacks/round29-depth/03-catch-up.md]
referees: [attacks/round29-depth/12-referee-03.md, attacks/round36-referee/referee-N54.md]
superseded_by:
tags: [a-max, lattice, counterexample, round29]
statement_sha: 3850dad465c57ac9
---

## Statement

For every $M\ge2$, $A(M)\ge2\lfloor(M-2)/4\rfloor+2\ge M/2-1$. In particular $A(14)\ge8>2\log_214$, so $A(M)\le2\log_2M$ fails at $M=14$, and no bound $A(M)\le C\log_2M$ or $A(M)\le CM^\theta$ with $\theta<1$ holds.

## Description

Two-strand chains ([[S0663]], $L\ge1$) give $A(4L+2)\ge2L+2$ for $M\ge6$; for $2\le M\le5$ the bound reads $A(M)\ge2$, which is $A(2)=2$ ([[S0421]]); $A$ is nondecreasing ([[S0422]]). S0426 fails at $M=14,15$ and at every $M\ge18$. With the known upper bound $A(M)\le M\log_2M$ ([[S0103]]) the growth of $A$ ([[S0106]]) is now pinned between $M/2-1$ and $M\log_2M$. This settles S0426 and S0132 negatively (see `cards-03/SETTLES.md`). The $M=14$ case is also an exact computation on $8$ qubits ([[S0668]]).

## Evidence

- `attacks/round29-depth/03-catch-up.md` Corollary 3.4 (1).

## History

- 2026-10-10 created in round 29 by route 03.
- 2026-10-10 refereed Correct by round 29 route 12 (independent enumeration scripts/r29_12_verify.py; fixes applied before first build): S0421 added to uses for $M\le5$.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N54.md`): Correct. $L=\lfloor(M-2)/4\rfloor$ with S0663, S0422 for $M\ge6$; $A(2)\ge2$ for $M\le5$; $g(M)\ge(M-1)/2$; $8>7.61$. Explicit S0662 instance verified for every $L$. |
- 2026-10-31 Per attacks/round36-referee/referee-N54.md, the explicit instance gives a non-degenerate chain at each $L$; S0663 is only universally quantified.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
