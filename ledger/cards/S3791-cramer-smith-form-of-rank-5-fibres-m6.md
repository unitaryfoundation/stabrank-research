---
id: S3791
aliases: [S3791]
kind: lemma
title: Cramer and Smith form of the 5x5 minors of a rank-5 sign fibre at M=6
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S3788]
assumes: []
concludes: []
related: [S2464, S3789, S3792, S3401]
proofs: [attacks/round35-repair/W2-A-note.md#sec-8, attacks/round31-argon/09-single-flat-l1-code-merging.md]
referees: [attacks/round36-referee/referee-N31.md]
superseded_by:
tags: [round35, single-flat, m6, cramer-rule, smith-normal-form]
lean:
statement_sha: 280df4d78d9c5ed5
---

## Statement

Let $M_0$ be a $5\times6$ matrix of rank $5$ with entries $\pm1$, one row all $+1$, and primitive nullvector $w_0\in\mathbb Z^6$. Let $m_l=(-1)^{l-1}\det(M_{0,-l})$. Then:

1. $(m_1,\dots,m_6)=\pm16k\,w_0$ for an integer $k\ge1$ with $k\max_l|(w_0)_l|\le3$.
2. Let $|(w_0)_{l_*}|=1$ and $A=M_{0,-l_*}$. If $k$ is odd then $2A^{-1}$ is $2$-integral. If $k=2$ then $4A^{-1}$ is $2$-integral and $4A^{-1}\equiv pq^T\pmod2$ with $p,q\in\mathbb F_2^5$ non-zero and $p$ of even weight.
3. If $|(w_0)_l|=1$ for all $l$, then $k=1$.

Here $2$-integral means with entries in $\mathbb Z_{(2)}$.

## Description

Successor of S2464(1). What was wrong with the root: the fixed vector $w'_H=(1,-1,0,0,-1,1)$ is false; a realised rank-5 $Q$ has $4c'\equiv(1,0,1,0,1,1)$ mod 2 (R02). Only even weight is true, and only even weight is used. Clause 2 gives it for every matrix with an all-ones row, without a script: the Smith valuations are $(0,1,1,1,v_2(k)+1)$, and $\mathbf 1^TA^{-1}$ is a unit vector.

Clause 3 replaces the script check on profile $(1,1,1,1,1,1)$: rows are the edges of a forest in $K_{3,3}$ and $k$ is the imbalance of a component, which is at most 1. With clause 1, $k=2$ occurs only in profiles $(0,0,0,0,1,1)$ and $(0,0,1,1,1,1)$.

The root's "$2M^{-1}\in\mathbb Z^{5\times5}$" is $2$-integrality when $k=3$ ($|\det|=48$); that is all that is used.

## Evidence

- `attacks/round35-repair/W2-A-note.md`, section 8.
- `attacks/round31-argon/09-single-flat-l1-code-merging.md`, Lemma 3.2(1).
- `attacks/round35-repair/referee-R02.md`, S2464.

## History

- 2026-10-30 created in round 35 by agent W2-A, successor of S2464(1).
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N31.md`): Correct. Clauses 1-2 follow from $2^{n-1}\mid\det$, Hadamard and Smith valuations. Clause 3 rechecked: forest with two components, $k=\lvert\delta\rvert$, and $\lvert\delta\rvert=2$ would leave a one-sided component. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
