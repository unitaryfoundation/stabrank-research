---
id: S40686
aliases: [S40686]
kind: lemma
title: random coordinate restriction collapses subspace coordinate support to at most ((a-s)/(s+1)) dim V
status: refereed
priority: archived
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: []
assumes: []
concludes: []
related: [S40685, S40687]
proofs: [attacks/round62-dicke-beyond-32-25/08-attacking-BJ-and-layer2-3-exponents.md]
referees: [attacks/round62-dicke-beyond-32-25/11-referee-08.md]
superseded_by:
tags: [linear-algebra, restriction, support, matroid, round62]
lean:
statement_sha: cb51b11a6320ebfb
---

## Statement

Let $a\ge 2$, $1\le s\le a-1$, and $V\le\mathbb F_2^a$ be any linear subspace of dimension $d=\dim V$. For a uniformly random subset $S\subseteq[a]$ of size $s$, put $A':=[a]\setminus S$, $V_S:=\{v\in V:v_S=0\}$, and $C(V_S):=\{i\in A':\exists v\in V_S\text{ with }v_i=1\}$. Then
$$\mathbb E_S\big[|C(V_S)|\big]\ \le\ \frac{a-s}{s+1}\,d.$$
In particular, at $s=\lfloor a/2\rfloor$, $\mathbb E_S[|C(V_S)|]\le d$, and for any finite family $\{V_w\}_{w\in T}$ of subspaces of $\mathbb F_2^a$, some $S\subseteq[a]$ of size $s$ satisfies $\sum_{w\in T}|C(V_{w,S})|\le\frac{a-s}{s+1}\sum_{w\in T}\dim V_w$.

## Description

Pure linear-algebraic (non-NORM-BASED) support-collapse lemma valid for every linear subspace $V\le\mathbb F_2^a$, including dense high-distance codes of full support $|C(V)|=a$. Proof: with $r(X):=\dim\pi_X(V)=\dim\mathrm{span}\{e_j^*|_V:j\in X\}$, the indicator $\mathbf 1_{\{i\in C(V_S)\}}$ equals $r(S\cup\{i\})-r(S)$ identically for all $i\notin S$. By submodularity of $r$, along a uniformly random permutation $\pi$ of $[a]$ the expected rank increments $q_k=\mathbb E_\pi[r(\{\pi(1),\dots,\pi(k)\})-r(\{\pi(1),\dots,\pi(k-1)\})]$ are nonincreasing and sum to at most $d$, so $q_{s+1}\le d/(s+1)$, giving $\mathbb E_S[|C(V_S)|]=(a-s)q_{s+1}\le\frac{a-s}{s+1}d$. Tight at $V=\mathrm{Even}([a])$ ($s\le a-2$) and $V=\mathbb F_2^a$. Used in [[S40687]] to collapse dense block junk unconditionally in a single halving step.

## Evidence

- `attacks/round62-dicke-beyond-32-25/08-attacking-BJ-and-layer2-3-exponents.md`, Section 1.3 (Lemma 1.7).

## History

- 2026-11-25 created in round 62 by line 08 (wave 2).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
