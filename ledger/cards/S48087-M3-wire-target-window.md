---
id: S48087
aliases: [S48087]
kind: proposition
title: "Bounds on the proposed extra BC wire in an asymptotic restriction of the three-letter pencil"
status: proved
priority: normal
date: 2026-12-15
round: attacks/auto-S46744-shared-label
uses: [S41561, S43102, S43147]
assumes: []
concludes: []
related: [S43101, S43103, S43105, S43146]
proofs: [attacks/auto-S46744-shared-label/README.md, attacks/auto-S46744-shared-label/verify.py]
referees: []
superseded_by:
tags: [T-state, lower-bound, exponent, asymptotic-spectrum, tensor, matrix-multiplication]
statement_sha: 46eaf6ac53e75ad3
---

## Statement

Assume $\omega_{\mathbb C}(1,k,1)=1+k+1/(4k)$ for $k>1/2$ as in Vassilevska Williams, rectangularmultopt.pdf, Corollary 2. Let $M_3=\sum_{j=1}^3 v_j\otimes e_j\otimes e_j$ for three distinct qubit lines. An asymptotic restriction of $M_3$ to wires of binary rates $(1/2,1/2,s)$ on $(AB,AC,BC)$ with $s\ge1$ requires
$$s\le(h+\sqrt{h^2-1/4})/2<1.023922740,\qquad h=\log_2 3-1/2.$$
If such a restriction held at $s=1.007$ then [[S43147]] would give $c_T>0.070128605$.

## Description

The rank-three source implies $s+1/2+1/(16s)\le\log_2 3$. For the sufficient implication the optimized certificate is $z-1/2+1/(16z)$ with $z=s-\log_2(3/2)$. The necessary condition uses the formula for $k>1$, outside [[S43101]]. No existence of the restriction is claimed.

## Evidence

See the proof in Section 5 and the rational interval verifier. The rectangular formula is an external preprint hypothesis.

## History

- 2026-12-15 proposed with a proof, awaiting independent review.
