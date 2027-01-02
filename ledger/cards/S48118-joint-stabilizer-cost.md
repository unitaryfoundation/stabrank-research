---
id: S48118
aliases: [S48118]
kind: theorem
title: "Worst stabilizer cost of any three-party stabilizer map within one bit and exactly on powers"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S46744-shared-label
uses: [S41561, S41567, S48117]
assumes: []
concludes: []
related: [S48084]
proofs: [attacks/auto-S46744-shared-label/JOINT.md, attacks/auto-S46744-shared-label/verify_joint.py]
referees: []
superseded_by:
tags: [stabilizer, tensor-rank, lower-bound]
statement_sha: 10a331a83cf97180
---

## Statement

Let $D$ be a nonzero map with stabilizer Choi vector and three output sites. Reduce to a stabilizer isometry of $k$ logical qubits, removing projected input bits and local pure output bits. Let the remaining site sizes be $n_i$. In [[S48117]] put $w_i=\dim W_i$ and let $r_A,r_B,r_C$ be the dimensions in $Q$ of the subspaces of pairs of forms $(0,v),(v,0),(v,v)$ respectively. Write $e_i=(w_i-k)_+$ and $d_0=(\max_i r_i-k)_+$, where $x_+=\max(x,0)$.

Take a tripartite spectral point $\phi$ with pair distances $a_i+a_j$ and $h=\sum_i a_i-1\ge0$. For $K(D)=\max_\sigma\phi(D\sigma)$ over all stabilizers put
$$B=\sum_i a_i n_i-h(g_0+d_0)-\sum_i(a_i-h)e_i.$$
Then $B-1\le\log_2 K(D)\le B$ and $\lim_{m\to\infty}m^{-1}\log_2 K(D^{\otimes m})=B$. The quantity $B$ is superadditive on products with outputs grouped by site.

## Description

Choose a uniform logical Lagrangian. The expected excess in each local intersection is at most one. The joint intersection has expected excess at most two by the alternating form on the first projection of the comparison space. The four price coefficients give a total expected loss of at most one bit.

## Evidence

JOINT.md, Sections 2 and 3. The verifier checks both expectations, the dimension formula for the alternating form and all 270 totally singular four-spaces in the two-input model.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
