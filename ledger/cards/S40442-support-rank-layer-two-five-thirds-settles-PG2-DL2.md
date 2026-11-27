---
id: S40442
aliases: [S40442]
kind: theorem
title: layer-2 support rank is at most K^(5/3 + o(1)) (NORM-BASED) - chi(g) >= M^(3/5 - o(1)) on Lambda_2, settling PG_2 (S35347, S35268) and DL_2 (S35227)
status: refereed
priority: archived
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S0311, S0373, S35340, S35341, S35342, S36660, S36820, S37384, S40520]
assumes: []
concludes: []
related: [S35347, S35268, S35227, S35228, S35269, S37385, S1125, S40443]
proofs: [attacks/round62-dicke-beyond-32-25/02-direct-dicke-pg-and-layer2.md]
referees: [attacks/round62-dicke-beyond-32-25/04-referee-02.md]
superseded_by:
tags: [Dicke, second-layer, support-rank, lower-bound, polynomial, NORM-BASED]
lean:
statement_sha: 301eca0a9475e624
---

## Statement

There exist absolute constants $C_2,C'_2>0$ such that:
(a) for every $n\ge1$ and every nonzero $g\in\mathbb C^{2^n}$ supported on $\Lambda_2=\{x\in\mathbb F_2^n:|x|=2\}$ with $M=|\mathrm{supp}\,g|\ge1$,
$$\chi(g)\ \ge\ M^{3/5}\,2^{-C_2\sqrt{\log_2(2M)}};$$
(b) with the support functions of [[S35340]], for every integer $K\ge1$,
$$\max\{S_2(K),\,T_2(K),\,N_2(K),\,N_2^+(K)\}\ \le\ K^{5/3}\,2^{C'_2\sqrt{\log_2(2K)}}.$$
Consequently: (i) for every $\beta>\frac53$ there is $C_\beta$ with $S_2(K)\le C_\beta K^\beta$ and $N_2(K)\le C_\beta K^\beta$ for all $K\ge1$, settling [[S35347]] and [[S35268]] affirmatively; (ii) for every $\eta\in(0,\frac13)$ and every $\epsilon\in(0,\frac{1-3\eta}{5})$ there is $c>0$ such that every nonzero $g$ on $\Lambda_2$ with $m$ active coordinates and $|\mathrm{supp}\,g|\ge m^{2-\eta}$ satisfies $\chi(g)\ge c\,m^{1+\epsilon}$, settling [[S35227]] affirmatively.

## Description

Extends the $n^{6/5-o(1)}$ lower bound of [[S37385]] from $D^n_2$ and $W_m\otimes W_m$ to every arbitrarily weighted graph vector on $\Lambda_2$, answering [[S35347]], [[S35268]] (PG$_2$) and [[S35227]] (DL$_2$) with the sharp exponent $\beta_2\le\frac53$. Proof: apply [[S40441]] at $k=2$ to pass to a bipartite vector $g'$ on $B_1\sqcup B_2$ with $M'\ge M/((L+2)(L+1))$ edges, $\chi(g')\le K$, and $\Delta_{B_1}\le 2\sqrt M$. Since $g'$ vanishes on $Y_{B_1}$, run an R5 descent on block $B_1$ for $t=\lfloor M'/(4\Delta_{B_1})\rfloor+1>M'/(4\Delta_{B_1})$ stages while $|H'_j|\ge M'/2$: slice reach via [[S0311]] and [[S0373]] gives a term with $\pi^{B_1}\ge M'/(4K)-1$, Theorem CC ([[S37384]]) yields a block-$B_1$ Pauli fixing $s+1\gtrsim M'/(K\Lambda(K)\ln K)$ terms, and deleting two vertices of $B_1$ removes at most $2\Delta_{B_1}\le4\sqrt M$ edges. Telescoping gives $K^2\Lambda(K)\gtrsim M^{3/2}2^{-O(\sqrt{\log M})}$, hence $K\ge M^{3/5}2^{-O(\sqrt{\log M})}$. NORM-BASED through [[S37384]] / [[S36820]] / [[S2303]].

## Evidence

`attacks/round62-dicke-beyond-32-25/02-direct-dicke-pg-and-layer2.md`, Section 1.3 (Theorem 1.3).

## History

- 2026-11-25 created in round 62 by line 02.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
