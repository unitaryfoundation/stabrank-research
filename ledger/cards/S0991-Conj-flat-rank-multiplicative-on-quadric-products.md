---
id: S0991
aliases: [S0991]
kind: conjecture
title: Conj - F2 flat rank (and integral rank) is exactly multiplicative on tensor products of quadric level sets
status: stated
priority: parked
date: 2026-10-10
round: attacks/round29-depth
uses: [S0820, S0822]
related: [S0834, S0990, S0832, S0828, S0581]
proofs: []
referees: [attacks/round29-depth/32-referee-19.md]
superseded_by:
tags: [conjecture, integral-rank, shadow, tensor, multiplicativity, round29]
statement_sha: 2eb95e7babb79a10
---

## Statement

For quadric level sets $Q_1,\dots,Q_m$ on disjoint blocks of coordinates, $\rho_2\big(\mathbf 1_{Q_1}\otimes\cdots\otimes\mathbf 1_{Q_m}\big)=\prod_{j=1}^m\rho_2(\mathbf 1_{Q_j})$.

## Description

Implies a positive answer to [[S0834]] with $c=1$ (since $\chi_R\ge\rho_2$ and $\rho_2(\mathbf 1_{Q_j})\ge r_j$, [[S0822]]), hence a negative answer to [[S0832]] (route 11: $\sqrt{n/2}$ level-$0$ blocks of half-rank $\sqrt{n/2}$ have $\chi\le2^{\sqrt{n/2}}$ and $\chi_R\ge(n/2)^{\sqrt{n/2}/2}$), while [[S0828]] is untouched (presented depth $2m\le2\log_2\chi$). Evidence: every computed case ([[S0990]]: five exact $m=2$ cases up to $8$ qubits, all equal to the product; $m=3$ with half-rank $1$ at least $6$ of the predicted $8$). The upper bound $\le$ is the product of ladders. No proof of any super-additive lower bound beyond restriction is known; the natural degree argument (the top form $\beta_1\wedge\cdots\wedge\beta_m$ has large flattening rank) fails because flats of codimension above $2m$ can occur.

## Evidence

`attacks/round29-depth/19-integral-rank.md` Conjecture 2.6.

## History

- 2026-10-10 created in round 29 by route 19.
- 2026-10-10 checked by round 29 route 32 (`attacks/round29-depth/32-referee-19.md`, S0991 section). The logic was checked. The Conjecture gives S0834 with $c=1$, and S0832 false ($m=r=\sqrt{n/2}$ level-$0$ blocks: $\chi\le2^m$, $\chi_R\ge r^m$). S0828 is not contradicted, but it is not established on every span containing the product vector either; "untouched" means only that. The m = 2 data were re-checked independently (S0990). Stays stated.
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.
