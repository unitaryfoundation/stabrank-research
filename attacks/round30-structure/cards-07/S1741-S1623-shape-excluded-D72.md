---
id: S1741
aliases: [S1741]
kind: computation
title: at (7,2) no decomposition with at most five terms has depth exactly 3, empty level 1 and a common odd part of the top class - the S1623 shape fails its F_2 test for every flat
status: proved
priority: normal
date: 2026-10-10
round: attacks/round30-structure
uses: [S0001, S0004, S0316, S0328, S1182, S1622, S1623]
assumes: []
concludes: []
related: [S1180, S1624, S0342, S0766]
proofs: [attacks/round30-structure/07-chi-D72-finish.md, scripts/r30_07_s1623.py]
referees: []
superseded_by:
tags: [Dicke, 2-adic, F2, computation]
---

## Statement

On $\mathbb F_2^7$ there is no decomposition $\mathbf 1_{\Lambda_2}=\sum_{j\le5}c_js_j$ of depth $3$ with empty level $1$ and a flat $H$ such that $H_i=H\cap A_i$ for every top-class term.

## Description

[[S1623]] reduces this class to one shape: an even top pair on a flat $A$ with odd part $H$, three level-2 terms $(A_k,H_k)$, $\bar\delta=\mathbf 1_A+\sum_k(\mathbf 1_{H\cap A_k}+\mathbf 1_{A_k\setminus H_k})$ and $\sum_k\mathbf 1_{A_k}=\mathbf 1_G$, $G=A\setminus(Q_1\triangle Q_2)$. Since $\sum_k\mathbf 1_{H\cap A_k}=\mathbf 1_H\mathbf 1_G$ and $\mathbf 1_{A_k\setminus H_k}=\mathbf 1_{A_k}+\mathbf 1_{H_k}$, this reads $\bar\delta+\mathbf 1_A+\mathbf 1_{G\setminus H}=\sum_{k\le3}\mathbf 1_{H_k}$ with $G\setminus H$ a quadric of the flat $A'=A\setminus H$; so $\bar\delta+\mathbf 1_A\in\mathrm{Quad}(A')+\{\text{at most 3 flats}\}$ ([[S1182]]'s notation) is necessary. On $E\cong\mathbb F_2^6$ ([[S0316]], optimality by [[S0328]]) this fails for every flat $A$ up to $S_7$ (117 orbit representatives) and every $A'\in\{A,\emptyset\}\cup\{\text{hyperplane cosets of }A\}$: 2,072 exact $\mathbb F_2$ tests, 0 survivors. This is the finite test that [[S1623]] proposed (a SAT formulation was suggested; the linear quotient test is exhaustive and exact).

## Evidence

`scripts/r30_07_s1623.py` (uses the exhaustive $k$-flat search of `scripts/r29_42_ref.py`, with a pivot: off $A'$ the three flats must sum to the target, so one of them contains its least point outside $A'$). Box logs `~/stabrank-research/logs/r30_07_s1623_{0..6}.log` (2,072 tests, 0 surviving), control `r30_07_s1623_ctrl.log` (a planted target $\mathbf 1_E+$quadric of $\{y_1=0\}+$two flats is found; pivot and plain searches agree on two test configurations). Route file Sections 3 and 6.1.

## History

- 2026-10-10 created in round 30 by route 07.
