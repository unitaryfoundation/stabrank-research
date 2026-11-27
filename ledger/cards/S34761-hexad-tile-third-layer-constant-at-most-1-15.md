---
id: S34761
aliases: [S34761]
kind: theorem
title: hexad tile - a 210-edge 3-graph on 21 vertices has stabilizer rank at most 14, so c*_3 <= 1/15 and chi(D^n_3) <= (1/15 + o(1)) C(n,3)
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S0004, S0309, S34132, S34760]
assumes: []
concludes: []
related: [S0312, S0064, S0351, S34762, S34764]
proofs: [attacks/round52-first-rungs/69-subcubic-third-layer.md]
referees: [attacks/round52-first-rungs/73-referee-69.md]
superseded_by:
tags: [Dicke, third-layer, layer-constant, upper-bound, tiling]
lean:
statement_sha: 59a3e3ee2bb44ed5
---

## Statement

Let $G$ be the multigraph on $\{1,\dots,6\}$ with one edge for every pair and a second edge for each pair $\{a,a+1\}$ (indices mod 6), let its 21 edges be the vertices of a 3-graph, let $B_a$ be the set of edges at $a$, and $H_6=\bigcup_{a=1}^6\binom{B_a}3$. Then $|E(H_6)|=210$ and $\chi\big(\sum_{Q\in H_6}|\mathbf 1_Q\rangle\big)\le14$. Consequently $c^*_3\le\frac1{15}$ and $\chi(D^n_3)\le(\frac1{15}+o(1))\binom n3$.

## Description

Improves the records $\frac1{14}$ ([[S0064]], round 23) and $\frac1{12}$ ([[S0312]]). Still cubic: it does not touch [[S0351]].

Proof.
- $|B_a|=5+2=7$, and $|B_a\cap B_b|$ is the number of edges between $a$ and $b$, 1 or 2. So the six triple sets are disjoint and $|H_6|=210$.
- The sieve pair $\frac12\mathbf 1_{O_B}+\frac i2S^{\otimes21}\mathbf 1_{O_B}$ ($O_B$ = odd vectors supported in $B$) equals $\mathbf 1_{\binom B3}+|\mathbf 1_B\rangle$ for a 7-set $B$ ([[S34132]]: it keeps the weights $\equiv3$ mod 4, here 3 and 7). Twelve terms.
- Every edge lies in exactly two $B_a$, so the junk points $j_a=\mathbf 1_{B_a}$ sum to $0$. By [[S34760]], $-\sum_a|j_a\rangle$ is two stabilizer states: $-\mathbf 1_{\{j_1,j_2,j_3,\ell\}}$ and $-|j_4\rangle-|j_5\rangle-|j_6\rangle+|\ell\rangle$, with $\ell=j_1+j_2+j_3$, the 11 edges with exactly one end in $\{1,2,3\}$. $\ell$ is not a triple and lies in no $B_a$.
- Total 14 terms. [[S0309]] ($c^*_3=\inf_H\chi(H)/|E(H)|$, near-perfect packing) gives the asymptotic bound.

Per 7-block: 35 triples for $2+\frac13$ terms. The round-23 tile pays $2+\frac12$. In the class of 7-block sieve schemes with cleaners of dimension $\le2$ this is optimal ([[S34762]]).

## Evidence

`attacks/round52-first-rungs/69-subcubic-third-layer.md`, Section 1.2 (identity checked at every point of every support).

## History

- 2026-11-22 created in round 52 by line 69.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/73-referee-69.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
