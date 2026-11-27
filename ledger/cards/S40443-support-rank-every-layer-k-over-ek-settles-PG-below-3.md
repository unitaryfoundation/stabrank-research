---
id: S40443
aliases: [S40443]
kind: theorem
title: layer-k support rank is at most K^(k / e_k + o(1)) (NORM-BASED) - N(K) <= K^(75/32 + o(1)), settling PG(beta < 3) (S34739)
status: refereed
priority: archived
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S0311, S0373, S35340, S35341, S35342, S36660, S36820, S37384, S40440, S40520, S40442]
assumes: []
concludes: []
related: [S34739, S35211, S35352, S35222, S35269, S37820, S40450]
proofs: [attacks/round62-dicke-beyond-32-25/02-direct-dicke-pg-and-layer2.md]
referees: [attacks/round62-dicke-beyond-32-25/04-referee-02.md]
superseded_by:
tags: [Dicke, third-layer, general-k, support-rank, lower-bound, polynomial, NORM-BASED]
lean:
statement_sha: bcf4169395fbe550
---

## Statement

Let $e_1=1$ and $e_k=\frac25(2+e_{k-1})=\frac43-\frac13(\frac25)^{k-1}$ for $k\ge2$. For every integer $k\ge2$ there exist constants $C_k,C'_k>0$ (depending only on $k$) such that:
(a) for every $n\ge1$ and every nonzero $g\in\mathbb C^{2^n}$ supported on $\Lambda_k=\{x\in\mathbb F_2^n:|x|=k\}$ with $M=|\mathrm{supp}\,g|\ge1$,
$$\chi(g)\ \ge\ M^{e_k/k}\,2^{-C_k\sqrt{\log_2(2M)}};$$
(b) with the support functions of [[S35340]], for every integer $K\ge1$,
$$\max\{S_k(K),\,T_k(K),\,N_k(K),\,N_k^+(K)\}\ \le\ K^{k/e_k}\,2^{C'_k\sqrt{\log_2(2K)}}.$$
In particular, at $k=3$ ($e_3=\frac{32}{25}$, $3/e_3=\frac{75}{32}=2.34375<3$): $S_3(K)\le K^{75/32}\,2^{C'_3\sqrt{\log_2(2K)}}$ and $N(K)=N_3(K)\le K^{75/32}\,2^{C'_3\sqrt{\log_2(2K)}}$, settling [[S34739]] affirmatively for every $\beta>\frac{75}{32}$.

## Description

Extends [[S37820]]'s layer-$k$ exponent $e_k=\frac43-\frac13(\frac25)^{k-1}$ from $D^n_k$ and $W_m^{\otimes k}$ to every arbitrarily weighted $k$-uniform hypergraph vector on $\Lambda_k$, proving $\beta_k\le k/e_k$ ($\beta_2\le\frac53$, $\beta_3\le\frac{75}{32}$, $\beta_4\le\frac{125}{41}$, $\beta_k/k\to\frac34$). Proof by induction on $k$: apply [[S40441]] to obtain a $k$-partite vector $g'$ on $B_1\sqcup\dots\sqcup B_k$ with $M'\ge M/O_k(\log^k M)$ edges and $\Delta=\max_{v\in B_1}\deg_{H'}(v)\le(2k)^{(k-1)/k}M^{(k-1)/k}$. For each $v\in B_1$ with $1\le d_v\le\Delta$, the $(k-1)$-layer slice $\langle e_v|_{B_1}g'$ has rank $\ge d_v\cdot c_{k-1}\Delta^{\alpha_{k-1}-1}2^{-D_{k-1}\sqrt{\log_2(2\Delta)}}$ ($\alpha_{k-1}=e_{k-1}/(k-1)\le1$). Running the block-$B_1$ R5 descent via [[S37384]] over $\ge M'/(4\Delta)$ stages yields $K^{5/2}\gtrsim_k (M')^2\Delta^{\alpha_{k-1}-2}2^{-O_k(\sqrt{\log M})}\gtrsim_k M^{(2+e_{k-1})/k}2^{-O_k(\sqrt{\log M})}$. Strictly improves the transfer exponents $\frac83$ ([[S35269]]) and $\frac52$ ([[S35222]]) at layer $3$ to $\frac{75}{32}$, settling [[S34739]]; does not reach [[S35211]] ($\beta_3<\frac32$) or [[S35352]] ($\beta_k<\frac k2$). NORM-BASED through [[S37384]] / [[S36820]] / [[S2303]].

## Evidence

`attacks/round62-dicke-beyond-32-25/02-direct-dicke-pg-and-layer2.md`, Section 1.3 (Theorem 1.4).

## History

- 2026-11-25 created in round 62 by line 02.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
