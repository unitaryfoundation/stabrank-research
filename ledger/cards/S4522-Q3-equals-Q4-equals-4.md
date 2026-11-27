---
id: S4522
aliases: [S4522]
kind: theorem
title: full-support rank of the point indicator - Q(1)=Q(2)=2, Q(3)=Q(4)=4
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round39-fullsupport
uses: [S0001]
assumes: []
concludes: []
related: [S2385, S3444, S4523]
proofs: [attacks/round39-fullsupport/L08-note.md]
referees: [attacks/round39-fullsupport/referee-T15.md]
superseded_by:
tags: [exact, small-n, full-support, round39]
lean:
statement_sha: 07f4e73eb0a6db7e
---

## Statement

Let $Q(n)$ be the least number of full-support Clifford phases $i^{a(x)}$, $a(x)=m\cdot x+2q(x)$, whose linear combination is $\delta_0$ on $\mathbb F_2^n$. Then $Q(1)=Q(2)=2$ and $Q(3)=Q(4)=4$.

## Description

Upper bounds are tensor products of $\delta_0=\frac12(1-(-1)^{(1+x_1)(1+x_2)})$. Lower bound: normalise $\phi_1=1$. Three terms give $c_2\phi_2+c_3\phi_3=-c_1$ off $0$, so two circles force $(\phi_2,\phi_3)$ to take two values. The vanishing third difference of exponents mod 4 on $\mathbb F_2^3$ then forces a level set to be an affine hyperplane with sign sum $\equiv2$ mod 4, while hyperplanes have sign sum in $\{0,-4\}$. This needs no computer and improves the lower bound $\lceil n/3\rceil+1$ of S3444 at $n=3,4$.

## Evidence

`attacks/round39-fullsupport/L08-note.md`, Theorem 2.1.

## History

- 2026-10-31 created in round 39 by agent L08.
- 2026-10-31 round 39 referee (`attacks/round39-fullsupport/referee-T15.md`): Correct. Upper bounds verified directly. Third difference (2.2) and the two-circle step hold; $\sigma$ of a hyperplane is $0$ or $-4$. I rederived $s=3$ by a second route, using $f|_H$ linear. |
- 2026-10-31 $Q(n)$ here is $E(n)$ of S0039. See S4532 for $E(6)\le7$, which beats the tower.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
