---
id: S47946
aliases: [S47946]
kind: theorem
title: "Four cover steps give the fixed-error T lower exponent 0.00868381401"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S47922-two-sided
uses: [S0001, S0040, S47922, S47924, S47925, S47938, S47939, S47940, S47945]
assumes: []
concludes: []
related: [S47912, S47921, S47941]
proofs: [attacks/auto-S47922-two-sided/README.md, attacks/auto-S47922-two-sided/TILTS.md, attacks/auto-S47922-two-sided/verify.py, attacks/auto-S47922-two-sided/verify_returns.py, attacks/auto-S47922-two-sided/verify_tilts.py, attacks/auto-S47922-two-sided/tilts.json]
referees: []
superseded_by:
tags: [T-state, approximate-rank, partial-swap, norm-based, planar-stability, lower-bound]
statement_sha: 0094101a13992baf
---

## Statement

Under [[S47912]], put $c=626339482034589597961/72127233632220000000000$. For every $n\ge1$, every nonzero $n$-qubit vector $v$ and $0\le\delta<1$,
$$
 \chi(v)\ge2^{cn}\frac{|\langle T^{\otimes n},v\rangle|^2}{\|v\|_2^2},
 \qquad
 \chi_\delta(T^{\otimes n})\ge(1-\delta^2)2^{cn}.
$$
For fixed $\delta<1$ the lower bound $2^{0.00868381401n}$ holds at all sufficiently large $n$ ([[S0001]], [[S0040]]).

## Description

NORM-BASED. Use [[S47945]] in the interior bands, [[S47939]] for the wider bands, and [[S47938]] outside the middle range. The four relative widths are $3,6,9,17$ divided by 56. The new estimate strengthens [[S47941]]. The external comparison [[S47912]] remains unchecked.

## Evidence

TILTS.md gives the proof and parameters. The verifier reconstructs both weight distributions and checks the inequalities for 26 bands, 222 rows, 699 cases and both tails on 715 pieces by rational arithmetic.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
