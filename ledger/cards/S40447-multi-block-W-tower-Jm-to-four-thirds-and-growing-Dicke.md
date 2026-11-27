---
id: S40447
aliases: [S40447]
kind: theorem
title: multi-block W-tower and growing-layer Dicke bounds (NORM-BASED) - chi(W_m^(x)J) >= (Jm)^(4/3 - o(1)) and chi(D^n_k) >= n^(4/3 - o(1)) for k in [4 log2 n + 70, n - 4 log2 n - 70]
status: refereed
priority: archived
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S0004, S0030, S0314, S0373, S35500, S35821, S36660, S3796, S40522]
assumes: []
concludes: []
related: [S37820, S38296, S38018, S38471, S40446, S40450]
proofs: [attacks/round62-dicke-beyond-32-25/02-direct-dicke-pg-and-layer2.md]
referees: [attacks/round62-dicke-beyond-32-25/04-referee-02.md]
superseded_by:
tags: [W-state, Dicke, tower, lower-bound, polynomial, general-k, NORM-BASED]
lean:
statement_sha: a3311c494b848dc7
---

## Statement

There exist absolute constants $C_0,C'_0,C_1>0$ such that:
(a) for every integer $m\ge3$ and every integer $J\ge4\log_2m+70$,
$$\chi(W_m^{\otimes J})\ \ge\ (Jm)^{4/3}\,2^{-C_0\sqrt{\log_2(2Jm)}}.$$
In particular, $\chi(W_3^{\otimes J})\ge J^{4/3}\,2^{-C'_0\sqrt{\log_2(2J)}}$ for every $J\ge1$, and for every $\delta>0$ and $J=\lceil m^{1/2+\delta}\rceil$, $\chi(W_m^{\otimes J})\ge m^{2+\frac43\delta-o(1)}$ (crossing $m^2$ at height $\sqrt m$).
(b) for every $n\ge1$ and every integer $k$ with $4\log_2n+70\le k\le n-(4\log_2n+70)$ (in particular the central Dicke state $D^n_{\lfloor n/2\rfloor}$),
$$\chi(D^n_k)\ \ge\ n^{4/3}\,2^{-C_1\sqrt{\log_2(2n)}}.$$

## Description

Improves [[S38296]] ($\chi(W_m^{\otimes J})\ge(Jm^2)^{2/3-o(1)}$ for $1+3\log_2m\le J\le m^3$) by a factor $J^{2/3}$ with no upper cap on $J$ and down to $m=3$, and removes the fixed-$k$ deficit $\frac13(\frac25)^{k-1}$ and $k$-dependent subexponential constant of [[S37820]] for all layers $k\in[4\log_2n+70,n-4\log_2n-70]$. Proof of (a): assuming $K\le(Jm)^{4/3}$, at every active state with $r\ge\lceil J/2\rceil$ blocks of sizes $\ge m_0=\max(3,\lceil m/2\rceil)$, [[S35500]](a),(b) gives $(d_{\max}+r-1)/(r-1)\ge m_0(m_0/(2K))^{1/(r-1)}\ge\frac34m_0$ (since $J\ge4\log_2m+70$ guarantees $2K/m_0\le(4/3)^{r-1}$), forcing $d_{\max}-r>Jm/60$. Running the multi-block R5 descent via [[S40445]] for $\ge Jm/8$ moves gives $K\ge(Jm)^2/(480 D_{J,m}(K))$, hence $K\ge(Jm)^{4/3}2^{-15\sqrt{\log_2(2Jm)}}$. Proof of (b): by $X^{\otimes n}$ symmetry assume $k\le n/2$; for $k\le n/3$ apply [[S0314]] and [[S3796]] with $m=\lfloor n/k\rfloor\ge3$ and $J=k$; for $n/3<k\le n/2$ restrict $k-\lfloor n/4\rfloor$ qubits to $|1\rangle$ ([[S0314]]) to reduce to the first case. Saturates the global total-qubit ceiling $O(n_0^{4/3})$ of [[S40450]]. NORM-BASED through [[S40445]] / [[S36820]] / [[S2303]].

## Evidence

`attacks/round62-dicke-beyond-32-25/02-direct-dicke-pg-and-layer2.md`, Section 1.6 (Theorem 1.9).

## History

- 2026-11-25 created in round 62 by line 02.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
