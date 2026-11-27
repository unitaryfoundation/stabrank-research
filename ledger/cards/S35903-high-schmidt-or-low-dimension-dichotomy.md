---
id: S35903
aliases: [S35903]
kind: theorem
title: NORM-BASED - high Schmidt rank or low dimension - if every term of B-support dimension > D has Schmidt exponent > D + log2 B_*(N) + log2(N+1), a decomposition of W_m (x) W_m has N >= m ceil(m/2)/(D+1); same for D^n_2 at one cut
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round54-second-layer
uses: [S0001, S0004, S0030, S35900, S35902]
assumes: []
concludes: []
related: [S0317, S32863, S32940, S35905, S35906, S1125]
proofs: [attacks/round54-second-layer/04-operator-uncertainty.md]
referees: [attacks/round54-second-layer/05-referee-04.md]
superseded_by:
tags: [W-state, Dicke, second-layer, operator-picture, NORM-BASED, lower-bound, round54]
lean:
statement_sha: 281d8f84cea8338d
---

## Statement

Let $\mathcal B_*$ be as in [[S35900]] and $D\ge0$. (1) Let $W_m\otimes W_m=\sum_{s\in T}c_ss$ on $A\cup B$, $|A|=|B|=m$, be any stabilizer decomposition, $N=|T|$. For each $s$ let $d_s$ be the dimension of the projection of its affine support to the $B$ coordinates and $r_s$ its Schmidt exponent across $A|B$. If every $s$ with $d_s>D$ has $r_s>D+\log_2\mathcal B_*(N)+\log_2(N+1)$, then $N\ge m\lceil m/2\rceil/(D+1)$. (2) Let $D^n_2=\sum_{s\in T}c_ss$ and fix $S\subseteq[n]$ with $2\le|S|\le n-2$; let $d_s$ be the dimension of the projection of the support of $s$ to $S^c$ and $r_s$ its Schmidt exponent across $S|S^c$. If every $s$ with $d_s>D$ has $r_s>D+\log_2\mathcal B_*(N)+\log_2(N+3)$, then $N\ge|S^c|\lceil|S|/2\rceil/(D+1)$.

## Description

The one combination of the operator picture with $W$-specific data (the row count of [[S0317]]-type arguments) that I can prove. Let $H$ be the terms with $d_s>D$. If their sum is nonzero, [[S35900]] makes its stable rank at least $2^{\min r_s}/\mathcal B_*(N)$, while its rank is at most $1+N2^D$ because the other terms have $r_s\le d_s\le D$; the hypothesis contradicts this. So $H$ sums to zero and can be dropped. The remaining low-dimensional terms are counted by rows: each $\langle e_j|_B$ needs $\chi(W_m)=\lceil m/2\rceil$ terms ([[S0030]]), and a term of $B$-dimension $d$ meets at most $d+1$ rows, since unit vectors are affinely independent. No optimality is needed. For $D^n_2$ the hypothesis is needed at one cut only, which is the whole multi-cut gain.

The terms excluded by the hypothesis, of large support dimension but Schmidt exponent at most $D+\lambda(N)$ (for example products of high-dimensional states), are the wall of the operator picture. Every decomposition with fewer than $m\lceil m/2\rceil/(D+1)$ terms contains one. See [[S35906]] for the statement that would remove them.

## Evidence

`attacks/round54-second-layer/04-operator-uncertainty.md`, Section 1.3, Theorem 4 and the reading after it.

## History

- 2026-11-22 created in round 54 by line 04.
- 2026-11-23 adopted into the ledger from round 54 (`attacks/round54-second-layer/`); refereed by attacks/round54-second-layer/05-referee-04.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
