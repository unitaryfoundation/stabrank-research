---
id: S34762
aliases: [S34762]
kind: theorem
title: 7-block sieve schemes - junk points are Sidon; with cleaners of dimension <= 2 at most 15 triples per term (tight), with dimension <= 3 at most 140/9; with cleaners avoiding weight 3, below 35/2
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S34132]
assumes: []
concludes: []
related: [S34760, S34761, S34763, S34764, S0064]
proofs: [attacks/round52-first-rungs/69-subcubic-third-layer.md]
referees: [attacks/round52-first-rungs/73-referee-69.md]
superseded_by:
tags: [Dicke, third-layer, restricted-class, junk, cleaning, upper-bound]
lean:
statement_sha: 618277ff9f2d5de6
---

## Statement

Let $\mathcal B$ be a family of $N$ 7-subsets of $[n]$ with pairwise intersections $\le2$, $J=\{\mathbf 1_B:B\in\mathcal B\}$, and for each $B$ let $\mathrm{sv}_B=\frac12\mathbf 1_{O_B}+\frac i2S^{\otimes n}\mathbf 1_{O_B}$ ($O_B$ the odd-weight vectors supported in $B$). Let $H$ be a 3-graph on $[n]$ and $\mathbf 1_H=\sum_{B}\mathrm{sv}_B+\sum_{c\in C}c$ with $C$ a set of stabilizer states (with coefficients), so $T$ has $|T|=2N+|C|$ terms. Then: (a) no four distinct points of $J$ sum to $0$, and every sum of three distinct points of $J$ has weight $\ge9$; (b) if every $c\in C$ has support of dimension $\le2$, then $|E(H)|\le15|T|$; (c) if every $c\in C$ has support of dimension $\le3$, then $|E(H)|\le\frac{140}9|T|$; (d) in every case $|E(H)|\le35N+\sum_{c\in C}t_3(c)$, where $t_3(c)$ is the number of weight-3 points in the support of $c$ that lie in no $\binom B3$; (e) if moreover no $c\in C$ has a weight-3 point in its support and all supports have dimension $\le2$ (resp. $\le3$), then $|C|\ge N/3$ (resp. $N/4$).

## Description

The class of the round-23 tile ([[S0064]]) and of the hexad tile [[S34761]], which attains (b). It is the cleaning-cost question for 7-block sieves: each block leaves one junk point $\mathbf 1_B$ (weight 7), which some cleaner must contain. Proof: (a) by $\sum_c\binom{r_c}2\le12$ against $\ge\frac12\sum_cr_c=14$ for a zero 4-sum, and $|B_1\triangle B_2\triangle B_3|\ge21-2\cdot6$. Inside any flat the junk is therefore a Sidon set, so a plane holds $\le3$ junk points and a 3-flat $\le4$. Then $|E(H)|\le R|T|$ reduces to $(35-2R)J_c+T_c\le R$ per cleaner ($J_c$ junk points, $T_c$ new triples in its support), checked case by case: a plane with 3 junk points has its fourth point of weight $\ge9$; a 3-flat with 4 junk points has its other four points (3-sums) of weight $\ge9$; a 3-flat with 3 junk points has at most one triple, since two triples differ by weight $\le6$ and the plane's directions have weight $\ge10$.

Reading: in this class the junk point of a 7-block costs $\ge\frac13$ term with planar cleaners, so the hexad is optimal; the sieve pairs alone force $c\ge\frac2{35}$ for any cleaners, so every 7-block scheme is cubic.

By (d), with cleaners avoiding weight 3 the ratio $|E(H)|/|T|$ is below $\frac{35}2$ whatever their dimension; for general cleaners, the block triples alone cost $\frac2{35}$ term each, so a scheme whose blocks cover all but $o(n^3)$ triples of $K^{(3)}_n$ has $\ge(\frac2{35}-o(1))\binom n3$ terms.

## Evidence

`attacks/round52-first-rungs/69-subcubic-third-layer.md`, Section 1.3.

## History

- 2026-11-22 created in round 52 by line 69.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/73-referee-69.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
