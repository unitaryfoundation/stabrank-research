---
id: S42088
aliases: [S42088]
kind: proposition
title: counting bound - a nondeterministic XOR-AND circuit with m product gates accepting a subset of B(K,r) accepts at most 3^m 2^r points, so Q AND needs a >= 0.3276 (window 0.3276 to 0.4104 open)
status: refereed
priority: normal
date: 2026-12-02
round: attacks/auto-S42161-dense-ball-synthesis
uses: []
related: [S42086, S42087, S42084, S42161]
proofs: [attacks/auto-S42161-dense-ball-synthesis/02-positive-model.md]
referees: [attacks/auto-S42161-dense-ball-synthesis/03-referee-S42085-S42087-S42088-a.md, attacks/auto-S42161-dense-ball-synthesis/04-referee-S42085-S42087-S42088-b.md]
tags: [T-count, barrier, combinatorics]
statement_sha: fa62634d59af81a9
---

## Statement

(1) An affine subspace of $\mathbb F_2^K$ contained in $B(K,r)=\{x:|x|\le r\}$ has dimension at most $r$.
(2) If a nondeterministic XOR-AND circuit (as in [[S42086]]) with $m$ product gates accepts a set $S\subseteq B(K,r)$, then $|S|\le3^m2^r$.
(3) Consequently, constants $(a,\varepsilon)$ as in [[S42086]] satisfy $a\ge(h_2(\rho)-\rho-\varepsilon)/\log_23$, where $\rho=0.46010\cdot0.42895$; numerically $a\ge0.327614-0.630930\,\varepsilon$.

## Description

Proof. (1) Project $x_0+V$ onto an information set $I$ of $V$: the projection is a bijection onto $\mathbb F_2^I$, so some point has $x_I=1^I$ and weight at least $\dim V$. (2) Branch on the gates in order: with earlier outputs fixed, the inputs $a_k,b_k$ of gate $k$ are affine, and the pieces $\{a_k=0\}$, $\{a_k=1,b_k=0\}$, $\{a_k=1,b_k=1\}$ are affine with the output constant on each. So the accepted set in $(x,y)$ is a union of at most $3^m$ affine sets, and $S$ is the union of their projections, each affine, inside $S$, hence of size at most $2^r$ by (1). (3) Apply (2) at $w=t_K$ with $r=t_K\le\rho K$ and $|L_{t_K}|=2^{h_2(\rho)K-O(\log K)}$.

Reading. Counting does not close the AND route of [[S42084]]: a yes to [[S42086]] needs $a<0.410381$ at $\varepsilon=0$, and the bound allows $a$ down to $0.327614$ (`constants.py` in the round directory). Reaching the bound would need a ternary branching whose $3^m$ leaves are affine pieces of dimension about $t_K$ inside the ball, e.g. transversals $\{01,10\}^{t}$ of pairings; coordinate subcubes cannot do it (a subcube inside the ball contains at most one point of the top layer). The general $T$ model allows cancellation and is not covered.

## Evidence

`attacks/auto-S42161-dense-ball-synthesis/02-positive-model.md`, Lemma C1 and Proposition C.

## History

- 2026-12-02 Proved by agent B (pull request 37); awaiting a referee.
- 2026-12-02 referees A and B (`attacks/auto-S42161-dense-ball-synthesis/03-referee-S42085-S42087-S42088-a.md`, `attacks/auto-S42161-dense-ball-synthesis/04-referee-S42085-S42087-S42088-b.md`), fresh-context subagents, independent: Correct (Lemma C1 sharp, branching survives projection of the existential inputs, constants recomputed by hand and on the safe side). Status set to refereed.
