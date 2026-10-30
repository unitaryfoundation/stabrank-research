---
id: S3789
aliases: [S3789]
kind: lemma
title: Weight-3 profiles of S3788 have no quadratic realisation
status: proved
priority: high
date: 2026-10-30
round: attacks/round35-repair
uses: [S2421, S3788]
assumes: []
concludes: []
related: [S2463, S3792]
proofs: [attacks/round35-repair/W2-A-note.md#sec-7]
referees: []
superseded_by:
tags: [round35, single-flat, m6, reed-muller]
lean:
statement_sha: 89306620720cc872
---

## Statement

Let $q_1,\dots,q_6:\mathbb F_2^m\to\mathbb F_2$ be polynomials of degree $\le2$ with $q_l(0)=0$, and suppose the matrix $N(z,l)=(-1)^{q_l(z)}$ has rank $5$ with primitive nullvector $w_0\in\mathbb Z^6$. Then $w_0$ is not in profile $(1,1,1,1,1,3)$ or $(1,1,1,2,2,3)$. Hence $w_0$ lies in one of the first five profiles of S3788, so $\max_l|(w_0)_l|\le2$, $\sum_l|(w_0)_l|\in\{2,4,6,8\}$, and some coordinate has $|(w_0)_l|=1$.

## Description

Successor of S2463(2). What was wrong with the root: "250 vectors" should be 295, and neither the card's "dyadic weight" sentence nor the route's "factors through $\mathbb F_2^3$" is a proof (R02). The conclusion is true.

Proof, R02's repair: $|Q_w|=5$ and rank 5 force all five rows to occur. Multiplying $\sum w_lf_l=0$ by the phase of the weight-3 column turns the five rows into five non-empty, pairwise disjoint sets, each the support of an $\mathbb F_2$-polynomial of degree $\le2$. Each has density at least $\frac14$ by the Reed-Muller distance, total at least $\frac54$.

The hypothesis $q_1\equiv0$ of the root is not needed.

## Evidence

- `attacks/round35-repair/W2-A-note.md`, section 7.
- `attacks/round35-repair/referee-R02.md`, S2463.

## History

- 2026-10-30 created in round 35 by agent W2-A, successor of S2463(2).
