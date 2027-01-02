---
id: S48286
aliases: [S48286]
kind: theorem
title: "Sharp capture for nearest products with a second list of separated vectors"
status: proved
priority: normal
date: 2026-12-17
round: attacks/auto-S41673-three-state-capture
uses: [S41670, S44460]
assumes: []
concludes: []
related: [S41671, S41673, S42862]
proofs: [attacks/auto-S41673-three-state-capture/TWO_LISTS.md, attacks/auto-S41673-three-state-capture/verify_two_lists.py]
referees: []
superseded_by:
tags: [T-state, capture, approximate-rank, restricted-model, product-states, NORM-BASED]
statement_sha: 6d8cd4d8f0235731
---

## Statement

Let $F=(2+\sqrt2)/4$, $h=\sqrt F(1,\sqrt2-1)$ and $A=\{0,+\}$. Fix $k\ge5$ of $n$ qubits. Let $V$ be spanned by any words over $A$ together with vectors that use words over $A$ outside the fixed set and unit vectors $g_i$ on the set, in tensor product. Suppose $\lambda_{\min}(\operatorname{Gram}(g_i))\ge(24/25)^2$ and $|\langle a|g_i\rangle|\le 2^{-0.435k}$ for each $i$ and every word $a\in A^k$. Then $\|P_V h^{\otimes n}\|^2\le F^n\dim V$.

## Description

The second list may contain entangled stabilizers. Its Gram bound controls the coefficient norm, and the two-letter Gram estimate does the same for the nearest list. Erasing the common nearest sites reduces to a bound on the angle between the two spans.

## Evidence

TWO_LISTS.md, Sections 1, 5 and 6. The verifier checks the final inequality by rational powers for each length below 40 and a decreasing majorant thereafter.

## History

- 2026-12-17 proposed with a proof, awaiting independent review.
