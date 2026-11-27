---
id: S3811
aliases: [S3811]
kind: theorem
title: top-slice intersection law - cells of size at most 3 meet the top depth slice in exactly two pieces
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S0100, S2120, S2500]
assumes: []
concludes: []
related: [S2506, S3812]
proofs: [attacks/round31-argon/11-loopy-hypergraph-01-depth.md]
referees: [attacks/round36-referee/referee-N69.md]
superseded_by:
tags: [hypergraph-depth, top-slice, three-way-cell, round35]
lean:
statement_sha: c69bec2670d6ce28
---

## Statement

Let $B=(s_1,\dots,s_M)$ be a linearly independent tuple of stabilizer states and $t=\sum_{l=1}^Mc_ls_l\in R^{2^n}$, with $E_{\max}:=\max_l(-v_\varpi(c_l))\ge1$ and $W_{\max}:=\{l:-v_\varpi(c_l)=E_{\max}\}$. Suppose every realised cell meeting $W_{\max}$ has size at most $3$. Then every $T\in\mathcal T$ with $T\cap W_{\max}\ne\emptyset$ has $|T\cap W_{\max}|=2$, and every connected component of the graph $\mathcal E(W_{\max}):=\{T\cap W_{\max}:T\in\mathcal T,\ T\cap W_{\max}\ne\emptyset\}$ on $W_{\max}$ has at least two vertices.

## Description

Clause 1 of [[S2506]], true as sealed.

Proof. On a cell $T$ meeting $W_{\max}$, the top pieces are $T_{\max}=T\cap W_{\max}$ and $e_T=E_{\max}\ge1$, so [[S2500]] and $|T|\le3$ give $|T\cap W_{\max}|=2$. Independence excludes $s_l=0$, so each $l\in W_{\max}$ lies in a realised cell, hence in an edge.

## Evidence

- `attacks/round31-argon/11-loopy-hypergraph-01-depth.md`, Theorem 3.2(1) and proof.
- `attacks/round35-repair/referee-R04.md`, S2506: clause 1 Correct.

## History

- 2026-10-30 created in round 35 by agent W2-B as a successor of S2506, clause 1.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N69.md`): Correct. S2500 with cells of size at most 3 gives the 2-point intersection; each $l\in W_{\max}$ lies in a realised cell since $A_l\ne\emptyset$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
