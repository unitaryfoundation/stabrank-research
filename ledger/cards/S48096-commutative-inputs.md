---
id: S48096
aliases: [S48096]
kind: proposition
title: "A symmetry of the multilinear product obstructs a split into univariate polynomial multiplications with short second inputs"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S46744-shared-label
uses: [S41561]
assumes: []
concludes: []
related: [S48094, S48095, S43105]
proofs: [attacks/auto-S46744-shared-label/PENCIL.md, attacks/auto-S46744-shared-label/verify_pencil.py]
referees: []
superseded_by:
tags: [T-state, lower-bound, exponent, asymptotic-spectrum, tensor, matrix-multiplication]
statement_sha: b2089f3e63149e41
---

## Statement

Put $D=2^n$ and consider $P_2^{\otimes n}\otimes E_{BC}(l)$. A degeneration to a semidirect sum along $A$ of univariate polynomial multiplications with input sizes $(D,b_j)$ and $\sum b_j=lD$ must satisfy $\sum_j\max(0,b_j-D+1)\ge l$. This excludes sizes $(4,2)$ three times and $(4,3)$ twice at $n=2,l=3$.

## Description

For a bilinear map $T:X\times Y\to Z$ use the dimension of the space of linear maps $U:X\to Y$ satisfying $T(x,Uy)=T(y,Ux)$ for every $x,y\in X$. It cannot decrease with fixed input dimensions and adds across the target summands. Substituting the constant polynomial in one argument computes each dimension.

## Evidence

PENCIL.md Section 3. The verifier also checks 202 examples by modular elimination. No exponent assumptions are used.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
