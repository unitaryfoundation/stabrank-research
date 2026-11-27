---
id: S4018
aliases: [S4018]
kind: theorem
title: Deep 3-cell support exponents 3 at gap 1 and 2 at gap at least 2 on hull subflats
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S2781, S4010, S4017]
assumes: []
concludes: []
related: [S3202, S2782, S4012]
proofs: [attacks/round35-repair/W2-L-note.md#s4018, attacks/round31-argon/46-point-anchored-grassmannian-ov4-elimination.md#thm-31]
referees: [attacks/round36-referee/referee-N71.md]
superseded_by:
tags: [round35, deep-3-cell, support-bound, layer-cell-hull]
lean:
statement_sha: 6db7e976ebcf90c2
---

## Statement

In the setting of [[S4017]], put $b:=3$ if $\delta=1$ and $b:=2$ if $\delta\ge2$. Every affine flat $F$ with $x_0\in F\subseteq F_*(T)$ satisfies $|\mathrm{supp}_F(g_T^H)|\ge2^{\dim F-b}$, and $b$ is a cell exponent of $T$ on $F$.

## Description

Route 46 Theorem 3.1(2), cutting the generic exponent $6$ of S2782. With S4012: a singleton-pinned $E\subseteq F_*(T)$ holds no unpunctured flat through $x_0$ of dimension $4$ ($\delta=1$) or $3$ ($\delta\ge2$), for any $k$ and $n$: route Theorem 3.1(3), first bullet. With S4015: on $F_*(T)$ the threshold is $d^+(b,k-r_1(T))$; the route's pairs $(11,13)$, $(10,11)$ at $k=3$ are for $D_k$ and come from its script, so they are not carded here.

The sets are stated with $\mathcal P_T$, which holds all high pieces; the route's $\mathrm{Ov}_4(H_{\mathrm{deep}})$ is correct when $H=H_{\mathrm{deep}}$.

## Evidence

`attacks/round35-repair/W2-L-note.md`, section S4018.

## History

- 2026-10-30 created in round 35 by agent W2-L, successor of S3202 clause 3.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N71.md`): Correct. S4017 dichotomy: A gives $2^{\dim F-2}$; B at $\delta=1$ is degree 3 and non-zero at $x_0$; B at $\delta\ge2$ is a two-term sum, S2781(3). Support lies in $\Lambda_k\cup\mathcal P_T$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
