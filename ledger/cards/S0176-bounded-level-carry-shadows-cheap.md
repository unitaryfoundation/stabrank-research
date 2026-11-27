---
id: S0176
aliases: [S0176]
kind: proposition
title: bounded-level carry shadows are polynomially cheap: quadric level sets have rho_2 <= r/2 + 2, so the shadow sees depth only at doubly exponential cost
status: refereed
priority: archived
date: 2026-10-02
round: attacks/round25-exchange
uses: [S0001, S0041, S0060, S0163, S0164, S4212]
related: [S0175, S0053]
proofs: [attacks/round25-exchange/04-F2-dependence.md]
referees: [attacks/round28-amax/05-referee-r25-04.md]
superseded_by:
tags: [exact, 2-adic, F2-shadow, barrier]
statement_sha: de186cbfe1fa91f3
---

## Statement

(1) For a flat $A$ and a quadratic $q$ on $A$ with alternating form of rank $r$, $\mathbf 1_A\cdot q$ is a sum of at most $r/2+2$ flat indicators over $\mathbb F_2$ (symplectic normal form: each product $\ell\ell'$ of affine forms is the indicator of a codimension-2 sub-flat). (2) For the carries of [[S0164]]: $\rho_2(\bar c_0)\le|J_0|$ and $\rho_2(\bar c_1)\le\binom{|J_0|}2+|J_0|(\lfloor n/2\rfloor+2)+|J_1|$.

## Description

Combined with [[S0175]] ($\rho_2(\bar c_{e-1})\ge\rho_2(\mathbf 1_\Lambda)-M$) this bounds $M$ from below only at bounded depth. Sketch (route file Remark 5.3, not part of the statement): digit $j$ of a sum of units is an $\mathbb F_2$-polynomial of degree $\le2^j$ in the digit functions of the summands, which have degree $\le3$ on the flats, so $\rho_2(\bar c_j)\le(|W_j|n)^{O(2^j)}$ and the shadow sees depth only at doubly exponential cost. The $\mathbb F_2$ shadow and the closure count are the same first-order mechanism; depth must be attacked through minimality (carries rank-attaining, [[S0165]]), not through digits.

## Evidence

`attacks/round25-exchange/04-F2-dependence.md` Prop 5.2(3), Remark 5.3.

## History

- 2026-10-02 created in round 25 by agent 04.
- 2026-10-07 refereed Correct, round 28 route 05 (the digit-2 formula of S0163 holds at every even point, which is what (2) needs).
- 2026-10-31 Edge S0165 re-pointed to S4212: recursion at $j=1$ and integral carries, which stand; see attacks/round36-referee/Y5-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
