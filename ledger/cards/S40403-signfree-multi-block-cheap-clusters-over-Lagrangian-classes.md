---
id: S40403
aliases: [S40403]
kind: theorem
title: sign-free multi-block cheap clusters over distinct Lagrangian classes - no +|N| cap, halved log factor, and direct ball growth from radius-only closure (NORM-BASED)
status: refereed
priority: archived
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S36660, S36780, S40401, S40602]
assumes: []
concludes: []
related: [S37383, S37384, S37853, S37880, S40404, S40409]
proofs: [attacks/round62-dicke-beyond-32-25/01-signfree-directional-closure.md]
referees: [attacks/round62-dicke-beyond-32-25/06-referee-01.md]
superseded_by:
tags: [W-state, product, Lagrangian-distance, cluster, multi-block, sign-free, NORM-BASED]
lean:
statement_sha: 7dacffd1c40fd7a9
---

## Statement

In the setting of [[S40401]] ($B=\bigsqcup_{r=1}^J B_r$, $\phi\equiv0$ on $\bigcup_{r=1}^J Y_{B_r}$, zero-sum-free decomposition $(T,c)$ of size $K$), let $u\in T$, $H_K=\lfloor\Lambda(K)+\log_2K\rfloor+1$, $h_k=\sum_{i=1}^k\frac1i$, and $k\ge1$ an integer with
$$\pi_u^B\ \ge\ k H_K(3+h_k)+J+\lfloor\log_2K\rfloor+2.$$
Let $\bar T=\{L_w:w\in T\}$ be the set of distinct Lagrangians of terms in $T$ and $T(\bar S)=\{w\in T:L_w\in\bar S\}$. Then there exists $\bar S_k\subseteq\bar T$ containing $L_u$ with $|\bar S_k|=k+1$ and $\mathrm{MST}_\delta(T(\bar S_k))\le k H_K(2+h_k)$; consequently, some Hermitian Pauli operator whose $X$-part has at least two ones in some block $B_r$ fixes $u$ and at least $\frac{1319}{3367}|T(\bar S_k)\setminus\{u\}|$ elements of $T$ (in particular, at least $\lceil k/3\rceil+1$ elements of $T$ including $u$).

## Description

Upgrades Theorem CC ([[S37384]]) to simultaneous $J$-block sign-free clusters over distinct Lagrangian classes. Because radius-only closure ([[S40401]](2)) gives $|\bar C_t(L)|\ge\lfloor t/H_K\rfloor+1$ directly without Lemma K's admissibility induction, the budget drops from $k H_k(2+2h_k)+k+1$ to $k H_K(3+h_k)+J+\lfloor\log_2K\rfloor+2$ (removing $+k$ completely and halving the $\ln k$ coefficient). Prim runs on $\bar T$ (absorbing entire Lagrangian classes $B(w,0)$ at zero MST cost), and [[S40402]] certifies a single-block Pauli fixing a $>1/3$ fraction of $T(\bar S_k)$ with no cap at $\pi_u^B$, breaking the $+|N|$ certificate ceiling of [[S37853]](a)/[[S37742]](ii). NORM-BASED via [[S40401]] ([[S36820]], [[S2303]](2)).

## Evidence

`attacks/round62-dicke-beyond-32-25/01-signfree-directional-closure.md`, Section 1.3 (Theorem 1.4).

## History

- 2026-11-25 created in round 62 by line 01.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
