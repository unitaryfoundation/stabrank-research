---
id: S48284
aliases: [S48284]
kind: lemma
title: "Two local test families bound the overlap between two lists of product states"
status: proved
priority: normal
date: 2026-12-17
round: attacks/auto-S41673-three-state-capture
uses: []
assumes: []
concludes: []
related: [S41673, S48011]
proofs: [attacks/auto-S41673-three-state-capture/TWO_LISTS.md, attacks/auto-S41673-three-state-capture/verify_two_lists.py]
referees: []
superseded_by:
tags: [T-state, capture, approximate-rank, restricted-model, product-states, NORM-BASED]
statement_sha: 330dd2f32a7215de
---

## Statement

Let $U,W$ be spans of $m,b$ product vectors on the same $k$ sites. Fix $q,s>0$ and numbers $D_j\ge0$. Suppose at each site $j$ every pair of nonempty sublists admits resolutions of identity $\sum_i z_i z_i^*=\sum_l w_l w_l^*=I$ on that site. Let $d_i,e_l>0$ bound the fractions surviving contraction by the respective bras on the two sublists. Put $N_1=\sum_i d_i^{-q} z_i z_i^*$ and $N_2=\sum_l e_l^{-s} w_l w_l^*$. If the choices satisfy $\operatorname{tr}(N_1^{-1}N_2^{-1})\le D_j$ or approach this bound in a limit, then $\|P_U P_W\|^2\le m^q b^s\prod_j D_j$.

## Description

Take the partial trace of a rank-one matrix across the remaining sites. Matrix Cauchy–Schwarz gives the product of the local trace factor and a weighted sum of squared overlaps on the remaining sites. The fractions cancel in the induction.

## Evidence

TWO_LISTS.md, Section 2. The lemma holds over the complex numbers and uses no stabilizer assumption.

## History

- 2026-12-17 proposed with a proof, awaiting independent review.
