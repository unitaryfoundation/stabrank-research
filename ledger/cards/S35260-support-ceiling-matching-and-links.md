---
id: S35260
aliases: [S35260]
kind: theorem
title: polynomial support ceiling - a nonzero vector supported on the weight-k layer with stabilizer rank K has support at most k! (2K)^k, so N(K) <= 384 K^3 (PG(3) holds)
status: deprecated
priority: high
date: 2026-11-22
round: attacks/round53-pg
uses: [S0001, S33171]
assumes: []
concludes: []
related: [S34739, S35211, S34740, S34730, S0030, S0031, S35268]
proofs: [attacks/round53-pg/02-support-rank-adversary.md]
referees: []
superseded_by: S35470
tags: [support-rank, polynomial-group-lemma, Dicke, third-layer, lower-bound, matching]
lean:
statement_sha: 47399e8ddb1068a8
---

## Statement

For $k\ge0$ and $K\ge1$ let $S_k(K)$ be the supremum over $n$ of $|\operatorname{supp}g|$ over nonzero $g\in\mathbb C^{2^n}$ supported on $\{|x|=k\}$ with $\chi(g)\le K$. For such $g$ let $\nu(g)$ be the largest number of points of $\operatorname{supp}g$ with pairwise disjoint supports. Then $\chi(g)\ge\lceil\nu(g)/2\rceil$, and $S_k(K)\le2kK\,S_{k-1}(K)$ for $k\ge1$, with $S_0\equiv1$. Hence $S_k(K)\le k!\,(2K)^k$, $S_1(K)=2K$, and $N(K)\le S_3(2K)\le384K^3$ for the $N(K)$ of [[S34739]].

## Description

The first polynomial bound on $N(K)$ (the group lemma [[S34730]] gives $72\cdot2^KK^{3K}$, better only for $K\le2$). It is PG$(\beta)$ at the borderline $\beta=3$, so with [[S34740]] it gives only a linear bound on $\chi(D^n_3)$: it is the support form of the known linear Dicke bounds, not a superlinear result.

Proof. (Matching.) For disjoint-support points $x^1,\dots,x^m$ of weight $k$, $\phi(y)=\sum_ty_tx^t$ is injective linear with $|\phi(y)|=k|y|$, so $g\circ\phi=\sum_tg(x^t)|e_t\rangle$. Restriction to a flat and a coordinate change ($Z$-type Pauli projectors, CNOTs, $\langle0|$ on spare qubits) does not increase $\chi$, and the weighted $W$ bound [[S33171]] gives $\chi\ge\lceil m/2\rceil$. (Links.) $\langle1|_vg$ is supported on weight $k-1$ with support the link of $v$ and rank $\le\chi(g)$. (Count.) The $k\nu\le2kK$ vertices of a maximum matching meet every support point, each lies in at most $S_{k-1}(K)$ of them. (Group form.) Odd parts of the $K$ terms, then $f\mathbf 1_M=\frac12(f+iS^{\otimes n}f)$ is a $2K$-term vector supported on weight 3 equal to $f$ there.

Exponents: with $\beta_k=\limsup\log S_k(K)/\log K$, $\beta_{k-1}\le\beta_k\le\beta_{k-1}+1\le k$. The loss is the product of the matching bound and the link bound; any gain at layer 2 is the support form of [[S1125]] ([[S35268]]).

## Evidence

`attacks/round53-pg/02-support-rank-adversary.md`, Lemma R, Lemma W, Lemma 1.2, Lemma 1.3, Theorem 1.4, Corollary 1.5.

## History

- 2026-11-22 created in round 53 by line 02.
- 2026-11-23 adopted into the ledger from round 53 (`attacks/round53-pg/`); deprecated in favour of S35470 (referee).
