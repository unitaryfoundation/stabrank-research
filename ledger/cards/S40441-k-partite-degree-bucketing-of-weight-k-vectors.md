---
id: S40441
aliases: [S40441]
kind: lemma
title: k-partite degree bucketing of weight-k vectors - preserves rank and edge count up to log^k M with first-block max degree at most (2k)^((k-1)/k) M^((k-1)/k)
status: deprecated
priority: normal
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S0373, S35340]
assumes: []
concludes: []
related: [S40440, S40442, S40443, S35470]
proofs: [attacks/round62-dicke-beyond-32-25/02-direct-dicke-pg-and-layer2.md]
referees: []
superseded_by: S40520
tags: [Dicke, support-rank, hypergraph, Pauli-projection, general-k]
lean:
statement_sha: 68c1e0b62c7e2729
---

## Statement

Let $k\ge2$ and let $g\in\mathbb C^{2^n}$ be nonzero and supported on $\Lambda_k=\{x\in\mathbb F_2^n:|x|=k\}$, with support $k$-uniform hypergraph $H=\{\mathrm{supp}\,x:g(x)\ne0\}$ of size $M=|H|\ge1$, and put $L=\lfloor\log_2M\rfloor$. Then there exist pairwise disjoint coordinate sets $B_1,\dots,B_k\subseteq[n]$ and a nonzero vector $g'$ on $U=B_1\sqcup\dots\sqcup B_k$ supported on $H'=\{e\in H:|e\cap B_r|=1\ \forall r\in[k]\}$ such that:
(i) $\chi(g')\le\chi(g)$;
(ii) $|H'|\ge\frac{k!}{k^k(L+k)^k}\,M$ (and for $k=2$, $|H'|\ge\frac{M}{(L+2)(L+1)}$);
(iii) $\max_{v\in B_1}\deg_{H'}(v)\le(2k)^{\frac{k-1}{k}}\,M^{\frac{k-1}{k}}$.

## Description

Regularizes any arbitrarily weighted $k$-uniform hypergraph vector into a $k$-partite vector whose first block $B_1$ has controlled maximum degree, without increasing stabilizer rank. Proof: partition active vertices into dyadic degree buckets $V_a=\{v:2^a\le\deg_H(v)<2^{a+1}\}$ ($0\le a\le L$), pick a sorted $k$-tuple $(a_1\le\dots\le a_k)$ carrying at least $M/\binom{L+k}{k}$ edges, randomly partition any repeated bucket into disjoint parts (survival probability $\prod_a m_a!/m_a^{m_a}\ge k!/k^k$ by the multinomial inequality), and set $g'=(\prod_{r=1}^k\frac12(I-Z^{B_r}))\langle0^{[n]\setminus U}|g$. Every $v\in B_1\subseteq V_{a_1}$ satisfies both $\deg_{H'}(v)<2^{a_1+1}$ and $\deg_{H'}(v)\le\prod_{r=2}^k|B_r|\le(kM/2^{a_1})^{k-1}$ (by handshaking, since $a_r\ge a_1$); taking the weighted geometric mean with exponents $\frac{k-1}{k}$ and $\frac{1}{k}$ yields (iii). Non-NORM-BASED.

## Evidence

`attacks/round62-dicke-beyond-32-25/02-direct-dicke-pg-and-layer2.md`, Section 1.2 (Lemma 1.2).

## History

- 2026-11-25 created in round 62 by line 02.
