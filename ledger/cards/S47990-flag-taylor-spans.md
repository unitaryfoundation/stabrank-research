---
id: S47990
aliases: [S47990]
kind: lemma
title: "Taylor coefficients grouped modulo a different subspace at each order"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S47962-cat-contraction
uses: [S47981]
assumes: []
concludes: []
related: [S47974, S47984]
proofs: [attacks/auto-S47962-cat-contraction/README.md, attacks/auto-S47962-cat-contraction/verify_nested.py]
referees: []
superseded_by:
tags: [stabilizer-rank, upper-bound, interpolation]
statement_sha: 6185822873592900
---

## Statement

For a qubit line $v$ with exact exponent at most $b<C\le c_{\rm sym}$, the coefficient spaces through degree $\lfloor\alpha n\rfloor$ at $v$ have spanning exponent strictly below $c_{\rm sym}$ under the weighted subspace test (21) of Section 22.1.

## Description

For each order $j$ build an approximant $D_j$ using blocks grouped by their span modulo $V_{a_j}$. The difference $D_j-D_{j-1}$ vanishes through order $j-1$, even when the grouping changes. A subspace is charged at the first order at which it occurs.

## Evidence

Section 22.1 proves the claim by inversion on each interval of the subspace lattice and a telescoping expansion over many batches. Section 22.2 counts each group by its pivot positions.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
