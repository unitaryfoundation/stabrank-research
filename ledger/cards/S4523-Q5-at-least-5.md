---
id: S4523
aliases: [S4523]
kind: theorem
title: Q(5) >= 5
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round39-fullsupport
uses: [S0001, S1481, S4522]
assumes: []
concludes: []
related: [S0425, S4524]
proofs: [attacks/round39-fullsupport/L08-note.md]
referees: [attacks/round39-fullsupport/referee-T15.md]
superseded_by:
tags: [exact, small-n, full-support, round39]
lean:
statement_sha: 4cfd1565ee290f60
---

## Statement

With $Q$ as in S4522, $Q(5)\ge5$.

## Description

Hand proof by the rank $\rho$ of the linear parts mod 2 of the normalised exponents, with $K$ its kernel. $\rho=3$: the Cramer determinant has $v_\pi=3$, so depth is at most 3, against degree 5 by S1481. $\rho=0$: real determinants, depth at most 4. $\rho=1,2$: $c$ is real up to scale, so real and imaginary parts split the equations on each coset of $K$, and the classes are forced into pairs. Then $\rho=1$ gives two terms on a 3-dimensional subspace, and $\rho=2$ gives $\delta_0$ on $K\cong\mathbb F_2^3$ as a sum of 4 characters. Both are impossible. S0425 is only related: its statement bounds $a_{\max}$, which does not see $\delta_0$ since $\delta_0$ is itself a stabilizer state.

## Evidence

`attacks/round39-fullsupport/L08-note.md`, Lemmas 2.2, 2.4, Theorem 2.5.

## History

- 2026-10-31 created in round 39 by agent L08.
- 2026-10-31 round 39 referee (`attacks/round39-fullsupport/referee-T15.md`): Correct. $\rho=3$: $v_\pi(\det M)=3$. $\rho=0$: depth at most 4. Lemma 2.4 gives real $c$ for $\rho=1,2$; the class splitting, parity step and final contradictions all hold. S1481 clause exact. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
