---
id: S48021
aliases: [S48021]
kind: lemma
title: "An adaptive axis intersection estimate without disjointness of Pauli supports"
status: proved
priority: normal
date: 2026-12-15
round: attacks/auto-S41673-three-state-capture
uses: [S48020]
assumes: []
concludes: []
related: [S41673]
proofs: [attacks/auto-S41673-three-state-capture/GENERATORS.md, attacks/auto-S41673-three-state-capture/verify_generators.py]
referees: []
superseded_by:
tags: [T-state, approximate-rank, capture, restricted-model, lower-bound, NORM-BASED]
statement_sha: e4108d5c165637c4
---

## Statement

For $W_S,\eta$ of [[S48020]], if $g_j$ are any linearly independent elements of $S$ with Pauli weights $w_j$, then
$$
 W_S(1/2)\le 2^{-\sum_j r_{w_j}},\qquad
 r_w=\frac1{\ln 2}\int_{\eta/(2-\eta)}^\eta\frac{u^{w-1}}{1-u}\,du .
$$

## Description

NORM-BASED. Weight an optimal law by $t^{\dim(S\cap B_b)}$ and renormalize it. Changing one axis changes the dimension by at most one, so all conditional probabilities of the new law are at least $\eta t/(1-\eta+\eta t)$. Count the matching independent elements in expectation and integrate the logarithmic derivative of the optimal value.

## Evidence

GENERATORS.md, Section 3.2, equation (8).

## History

- 2026-12-15 proposed with a proof, awaiting independent review.
