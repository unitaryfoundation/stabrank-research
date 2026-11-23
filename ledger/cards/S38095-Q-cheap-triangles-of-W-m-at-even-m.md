---
id: S38095
aliases: [S38095]
kind: question
title: Q - for even m, does every triangle W_m = (U+V)/2 satisfy chi(U)^3 + 3 chi(U) chi(V)^2 + chi((U-V)/2)^3 >= m^3/8 (junk sharing never beats the triple product)?
status: stated
priority: parked
date: 2026-11-23
round: attacks/round57-layer-three
uses: [S0001, S0004, S38093]
assumes: []
concludes: []
related: [S38090, S0339, S0372]
proofs: []
referees: []
superseded_by:
tags: [W-state, third-layer, junk, product, open, constant-factor]
lean:
statement_sha: 1d1ac104d31d0a20
---

## Statement

For every even $m$ and all vectors $U,V$ with $W_m=\frac12(U+V)$, is $\chi(U)^3+3\chi(U)\chi(V)^2+\chi(\frac12(U-V))^3\ge\frac{m^3}8$?

## Description

By [[S38093]](b) the left side bounds $\chi(W_m^{\otimes3})$ from above (parity code of [[S38090]]); a "no" beats the product count $\frac{m^3}8$ of $W_m^{\otimes3}$ by a constant factor, which is the only route from the known mechanism below the triple product value. True for $m\le4$ ($m=4$ via $\gamma(4,4)=4$, [[S0372]]). The layer-2 analogue $\chi(U)^2+\chi(V)^2+\chi(\frac12(U-V))^2\ge\frac{m^2}4$ is implied by [[S0339]]. By [[S38093]](d) a "no" needs an optimal-like split of a decomposition of $W_m$ with junk and with most unit vectors covered by both halves with equal values. Low priority: a constant factor only; but a "no" at every scale with balanced, self-similar pieces is the shape a sub-cubic (exponent about $\log_25$) construction would have.

## Evidence

`attacks/round57-layer-three/13-beating-products.md`, Section 1.3 readings 2 and 4, Section 2.

## History

- 2026-11-23 created in round 57 by line 13.
- 2026-11-23 adopted into the ledger from round 57 (`attacks/round57-layer-three/`).
