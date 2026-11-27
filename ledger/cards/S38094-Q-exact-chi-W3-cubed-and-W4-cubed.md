---
id: S38094
aliases: [S38094]
kind: question
title: Q - is chi(W_3^(x)3) = 5 (no four-term decomposition with terms entangled across every block cut) and is chi(W_4^(x)3) = 8 (product optimal)?
status: stated
priority: parked
date: 2026-11-23
round: attacks/round57-layer-three
uses: [S0001, S0004, S38092]
assumes: []
concludes: []
related: [S38090, S38091, S0372, S0321]
proofs: []
referees: []
superseded_by:
tags: [W-state, third-layer, exact-values, open]
lean:
statement_sha: c0ab95dfe6f9842a
---

## Statement

Is $\chi(W_3\otimes W_3\otimes W_3)=5$, and is $\chi(W_4\otimes W_4\otimes W_4)=8$?

## Description

Known ([[S38092]]): $4\le\chi(W_3^{\otimes3})\le5$, with $5$ forced for decompositions whose terms are products across one block cut; $5\le\chi(W_4^{\otimes3})\le8$. A $4$-term decomposition of $W_3^{\otimes3}$ would need, for each of the three blocks, a term entangled across that block and the rest, and no Hermitian Pauli with two $X$-ones in one block may fix two of its terms with the same sign (the R5 move of [[S37780]](a) with slice rank $\gamma(3,3)=3$). The second part asks whether the product count is optimal at the first even third-layer cell, the layer-3 analogue of $\gamma(4,4)=4$ ([[S0372]], settled there by an exact computation). Small exact values only: neither answer changes an exponent. A "no" at $(4,4,4)$ would be the first beating of the product count at an even cell, where the triangle mechanism of [[S38090]] gains nothing ([[S38093]](c), $W_4$).

## Evidence

`attacks/round57-layer-three/13-beating-products.md`, Sections 1.5 and 2.

## History

- 2026-11-23 created in round 57 by line 13.
- 2026-11-23 adopted into the ledger from round 57 (`attacks/round57-layer-three/`).
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.
