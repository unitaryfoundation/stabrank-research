---
id: S48091
aliases: [S48091]
kind: lemma
title: "Quadrics on product columns give a rank inequality for three-qubit configuration degenerations"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S46744-shared-label
uses: []
assumes: []
concludes: []
related: [S43146, S43147, S48088, S48089]
proofs: [attacks/auto-S46744-shared-label/SMALL.md, attacks/auto-S46744-shared-label/verify_small.py]
referees: []
superseded_by:
tags: [T-state, lower-bound, exponent, asymptotic-spectrum, tensor, matrix-multiplication]
statement_sha: 7bae77de40829457
---

## Statement

Let $A=(\mathbb C^2)^{\otimes3}$ and let $\sum_{i=1}^k v_i\otimes e_i\otimes e_i$ with $v_i$ product vectors degenerate to pieces $W_{p,q}$ as in SMALL.md, each with independent first vectors and split at $B,C$. For counts $n_{pq}$, $\sum n_{pq}J_{pq}\le k$, where $J_{pq}=J_{qp}$, $J_{1q}=2-2^{1-q}$ for $q<8$, $J_{1,8}=2$, $J_{2,2}=5/2$, $J_{2,3}=25/8$ and $J_{2,4}=15/4$.

## Description

Nine independent quadrics vanish on the product columns. A limiting space of quadrics survives arbitrary changes on $A$. Clifford multiplication by each column has rank at most half the exterior dimension on its quadric. A single limiting quadric supplies a pivot simultaneously on every full piece, even when the form is singular.

## Evidence

SMALL.md Sections 2–3. The verifier constructs the matrices on subsets and tests their minors in characteristic two. In particular four full skew and fourteen full middle pieces require at least 61 labels.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
