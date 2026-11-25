---
id: S35268
aliases: [S35268]
kind: question
title: PG_2 support form - is S_2(K), the largest support of a vector on the weight-2 layer with stabilizer rank at most K, at most C K^b for some b < 2?
status: deprecated
priority: high
date: 2026-11-22
round: attacks/round53-pg
uses: [S0001]
assumes: []
concludes: []
related: [S35260, S35261, S35269, S1125, S0338, S35211, S34739, S32940, S40442]
proofs: [attacks/round62-dicke-beyond-32-25/02-direct-dicke-pg-and-layer2.md]
referees: [attacks/round62-dicke-beyond-32-25/04-referee-02.md]
superseded_by: S40442
tags: [support-rank, second-layer, open, lower-bound, milestone-chain]
lean:
statement_sha: 4c2bb556feb38a62
---

## Statement

Let $S_2(K)$ be the supremum over $n$ of $|\operatorname{supp}g|$ over nonzero $g\in\mathbb C^{2^n}$ supported on $\{|x|=2\}$ (arbitrary nonzero values on the support) with $\chi(g)\le K$. Are there $b<2$ and $C$ with $S_2(K)\le CK^b$ for all $K\ge1$?

## Description

The support form of the superlinear second layer. Known: $\frac{120}{19}K\lesssim S_2(K)\le8K^2$ ([[S35266]], [[S35260]]); nothing excludes $b=2$. A yes gives $\chi(D^n_2)\ge(\binom n2/C)^{1/b}$, i.e. [[S1125]], and $N(K)\le6C\,2^{1+b}K^{1+b}$, a polynomial group lemma with exponent $1+b<3$, i.e. a yes to [[S34739]] ([[S35269]]). By the ladder ($\beta_2\le\beta_3$) a no ($b=2$ forced) refutes [[S35211]]. Equivalent form ([[S35269]]): for some $\delta>0$, every such $g$ on $n$ active qubits with support $\ge n^{2-\delta}$ has $\chi(g)\ge n^{1+\delta}$ for large $n$; only dense vectors matter because $\chi(g)\ge n_{\rm act}/6$ ([[S35261]]).

The proof of $S_2(K)\le8K^2$ multiplies two linear facts (matching number $\le2K$, every link a weighted $W$ of rank $\le K$); a yes must use many links at once. For $D^n_2$ every link is $W_{n-1}$, and the question is how many terms the $n$ links can share: the round-52 wall ([[S32940]]) in support language. Line 04 of round 53 may card the same statement as PG$_2$; merge at adoption.

## Evidence

`attacks/round53-pg/02-support-rank-adversary.md`, Theorem 1.8, Corollary 1.12, Section 2.

Positively settled in Round 62 by [[S40442]] (`attacks/round62-dicke-beyond-32-25/02-direct-dicke-pg-and-layer2.md`, refereed in `attacks/round62-dicke-beyond-32-25/04-referee-02.md`): $S_2(K) \le K^{5/3 + o(1)}$ (NORM-BASED), proving $b \le 5/3 < 2$.

## History

- 2026-11-22 created in round 53 by line 02.
- 2026-11-23 adopted into the ledger from round 53 (`attacks/round53-pg/`).
- 2026-11-25 positively settled in round 62 by [[S40442]] (`04-referee-02.md`); deprecated in favour of S40442.
