---
id: S0170
aliases: [S0170]
kind: proposition
title: quadric Hadamard towers: a single F2-dependence of 2^d same-flat pieces with height 2d = 2 log_2 |D|
status: refereed
priority: archived
date: 2026-10-02
round: attacks/round25-exchange
uses: [S0001, S0041, S0160]
related: [S0105, S0039, S0106]
proofs: [attacks/round25-exchange/04-F2-dependence.md]
referees: [attacks/round28-amax/05-referee-r25-04.md]
superseded_by:
tags: [exact, 2-adic, construction, rigid]
statement_sha: 5316b83ac69975f1
---

## Statement

Let $A$ be a $d'$-flat, $s=\tau\mathbf 1_A$ a Clifford piece, and $q_1,\dots,q_d$ quadratic functions on $A$ such that every nontrivial $\mathbb F_2$-combination $\epsilon\cdot q$ has alternating form of rank $>2d$. Then the $2^d$ pieces $s_\epsilon=(-1)^{\epsilon\cdot q}s$ are linearly independent, form a single $\mathbb F_2$-dependence $D$ with empty odd cover, and $\sum_\epsilon s_\epsilon=2^d\,s|_{\{q_1=\dots=q_d=0\}}$ with every level set $\{q=\alpha\}$ nonempty; hence $h(D)\ge2d=2\log_2|D|$, and $\{s_\epsilon\}$ with coefficients $2^{-d}$ is a decomposition of $Q=s|_{\{q=0\}}$ of depth $2d$ in a single valuation class (all intermediate levels free), rank-attaining iff $\chi(Q)=2^d$.

## Description

The quadratic analogue of the Hadamard family ($2^d$ characters on a $d$-flat summing to $2^d\delta_0$). Together with the sieve pair ($d=1$) and route 01's rigid tower ([[S0105]], height $\log_2|D|$) these are the only known candidates for hereditarily rigid deep sub-webs, and all have height $\le2\log_2|D|$. Whether $\chi(Q)=2^d$ (a quadric-intersection rank question in the spirit of [[S0039]]) is open; if yes, Conjecture [[S0171]] is sharp.

## Evidence

`attacks/round25-exchange/04-F2-dependence.md` Prop 3.8.

- 2026-10-06 round 28 route 03: the open clause $\chi(Q)=2^d$ holds at $d=2$ for the tensor family (disjoint hyperbolic blocks of rank $\ge6$): $\chi(Q_2)=4$ ([[S0582]], from $\chi(u\otimes u)=4$, [[S0581]]); non-tensor pencils on $\mathbb F_2^6$ and $d\ge3$ remain open. `attacks/round28-amax/03-target-relative.md` Theorem 3.4.

## History

- 2026-10-02 created in round 25 by agent 04.
- 2026-10-06 claimed by round 28 route 03 (attacks/round28-amax/00-brief.md)
- 2026-10-06 open clause settled at $d=2$ for the tensor family by S0582 (round 28 route 03).
- 2026-10-07 refereed Correct, round 28 route 05 (Statement claims $h(D)\ge2d$, not equality; small instance machine-checked, `scripts/r28_05_checks.py` check C).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
