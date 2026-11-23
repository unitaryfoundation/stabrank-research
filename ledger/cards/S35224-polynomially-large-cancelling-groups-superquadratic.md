---
id: S35224
aliases: [S35224]
kind: theorem
title: cancelling groups of polynomial size - a decomposition of D^n_3 partitioned into cancelling groups G_i has binom(n,3) <= (2048/3) sum |G_i|^3, so E-components of at most n^(1/2 - eps) terms force n^(2 + 2 eps) terms
status: deprecated
priority: normal
date: 2026-11-22
round: attacks/round53-pg
uses: [S0004, S34732, S35343]
assumes: []
concludes: []
related: [S34731, S34737, S34554]
proofs: [attacks/round53-pg/01-pg-from-E-structure.md]
referees: []
superseded_by: S35344
tags: [Dicke, third-layer, junk, restricted-class]
lean:
statement_sha: 516e26b1ea8dde60
---

## Statement

Let $\sum_{s\in T}c_ss$ agree with $\delta_{n,3}$ on $\{x:|x|\equiv3\ (4)\}$ (in particular, let it equal $\delta_{n,3}$), and let $T=G_1\sqcup\dots\sqcup G_m$ with every $\sum_{s\in G_i}c_ss$ vanishing on $\{x:|x|\equiv3\ (4),\ |x|\ge7\}$. Then $\binom n3\le\frac{2048}3\sum_i|G_i|^3$, hence $|T|\ge\frac3{2048}\binom n3/\max_i|G_i|^2$. Likewise, if $\sum_{s\in T}c_ss=\delta_{n,2}$ with each $\sum_{s\in G_i}c_ss$ vanishing on $\{x:|x|\equiv2\ (4),\ |x|\ge6\}$, then $\binom n2\le32\sum_i|G_i|^2$.

## Description

Each triple is carried by some group, and a group of $k$ terms carries at most $\frac{2048}3k^3$ triples ([[S35223]]). The $E$-components of [[S34732]] are such a partition. Consequences: if all components have at most $n^{1/2-\epsilon}$ terms, then $|T|\ge cn^{2+2\epsilon}$. This extends the growing-$K$ variant of [[S34731]] from group size about $\log n/\log\log n$ to polynomial group size. A decomposition with $|T|\le Cn^2$ has a component of size $\ge c\sqrt{n/C}$. At layer 2, a decomposition with $|T|\le Cn$ has a component holding a constant fraction of its terms. Overlapping groups (each term in $\le R$ groups of $\le K$ terms) give $|T|\ge\frac3{2048}\binom n3/(RK^2)$. This is a class result for $D^n_3$. Whether the transfer [[S0623]] preserves the class is not checked.

## Evidence

`attacks/round53-pg/01-pg-from-E-structure.md`, Section 1.5, Theorem 1.6.

## History

- 2026-11-22 created in round 53 by line 01.
- 2026-11-23 adopted into the ledger from round 53 (`attacks/round53-pg/`); deprecated in favour of S35344 (referee).
