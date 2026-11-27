---
id: S40520
aliases: [S40520]
kind: lemma
title: k-partite degree bucketing of weight-k vectors (corrected) - preserves rank, exact support hypergraph H', and edge count up to log^k M with first-block max degree at most (2k)^((k-1)/k) M^((k-1)/k)
status: proved
priority: archived
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S0373, S35340]
assumes: []
concludes: []
related: [S40440, S40441, S40442, S40443, S35470]
proofs: [attacks/round62-dicke-beyond-32-25/02-direct-dicke-pg-and-layer2.md, attacks/round62-dicke-beyond-32-25/04-referee-02.md]
referees: []
superseded_by:
tags: [Dicke, support-rank, hypergraph, Pauli-projection, general-k]
lean:
statement_sha: a5a1a658ce6b854e
---

## Statement

Let $k\ge2$ and let $g\in\mathbb C^{2^n}$ be nonzero and supported on $\Lambda_k=\{x\in\mathbb F_2^n:|x|=k\}$, with support $k$-uniform hypergraph $H=\{\mathrm{supp}\,x:g(x)\ne0\}$ of size $M=|H|\ge1$, and put $L=\lfloor\log_2M\rfloor$. Then there exist nonempty pairwise disjoint coordinate sets $B_1,\dots,B_k\subseteq[n]$ and a nonzero vector $g'\in\mathbb C^{2^U}$ on $U=B_1\sqcup\dots\sqcup B_k$ whose exact support hypergraph is $\{\mathrm{supp}\,x:g'(x)\ne0\}=H':=\{e\in H:|e\cap B_r|=1\ \forall r\in[k]\}$ (with $g'(x)=g(x,0^{[n]\setminus U})$ on $H'$) such that:
(i) $\chi(g')\le\chi(g)$;
(ii) $|H'|\ge\frac{k!}{k^k(L+k)^k}\,M$ (and for $k=2$, $|H'|\ge\frac{M}{(L+2)(L+1)}$);
(iii) $\max_{v\in B_1}\deg_{H'}(v)\le(2k)^{\frac{k-1}{k}}\,M^{\frac{k-1}{k}}$.

## Description

Corrected Statement of [[S40441]] (making exact support equality $\{\mathrm{supp}\,x:g'(x)\ne0\}=H'$ and nonemptiness of $B_1,\dots,B_k$ explicit, rather than writing "supported on $H'$", which can be read as inclusion $\subseteq$; exact support equality is required by [[S40442]] and [[S40443]] so that each slice $\langle e_v|_{B_1}g'$ has support size $\deg_{H'}(v)$). Proof is identical to `02-direct-dicke-pg-and-layer2.md` §1.2 and independently verified in `04-referee-02.md` §2.2: dyadic degree bucketing $V_a=\{v:2^a\le\deg_H(v)<2^{a+1}\}$, pigeonhole over $\binom{L+k}{k}$ sorted $k$-tuples, random partitioning of repeated buckets (survival probability $\prod_a m_a!/m_a^{m_a}\ge k!/k^k$ via the multinomial theorem), diagonal Pauli projection $(\prod_{r=1}^k\frac12(I-Z^{B_r}))\langle 0^{[n]\setminus U}|g$ (which causes no cancellation and preserves nonzero amplitudes on $H'$), and weighted geometric mean of $\deg_{H'}(v)<2^{a_1+1}$ and $\deg_{H'}(v)\le\prod_{r=2}^k|B_r|\le(kM/2^{a_1})^{k-1}$. Non-NORM-BASED.

## Evidence

`attacks/round62-dicke-beyond-32-25/02-direct-dicke-pg-and-layer2.md`, Section 1.2 (Lemma 1.2); referee verification and Statement tightening in `attacks/round62-dicke-beyond-32-25/04-referee-02.md`, Section 2.2.

## History

- 2026-11-25 created in round 62 by referee 04, superseding [[S40441]] (exact support equality and nonemptiness made explicit in Statement).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
