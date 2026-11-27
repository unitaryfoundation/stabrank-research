---
id: S33314
aliases: [S33314]
kind: proposition
title: in an optimal decomposition of W_m (m even), every term whose direction space is spanned by vectors of weight at most 2 is a block term on an odd coset O_C
status: refereed
priority: archived
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0001, S0004, S0030, S33313]
related: [S32865, S33316, S33317]
proofs: [attacks/round52-first-rungs/16-w-stability-local-counting.md]
referees: [attacks/round52-first-rungs/24-referee-16.md]
superseded_by:
tags: [W-state, structure, classification]
lean:
statement_sha: 4099c6a4555f5fa2
---

## Statement

Let $m$ be even and $\{s_1,\dots,s_{m/2}\}$ stabilizer states on $m$ qubits with $W_m$ in their span. If the direction space of $s_j$ is spanned by vectors of Hamming weight at most $2$, then there are $C\subseteq[m]$ with $|C|\ge2$, a scalar $\theta\ne0$ and a $\mathbb Z_4$-valued quadratic function $q$ on $O_C=\{x:\operatorname{supp}x\subseteq C,\ |x|\text{ odd}\}$ with $q=0$ on $\{e_i:i\in C\}$, such that $s_j=\theta\,i^{q}\mathbf 1_{O_C}$.

## Description

Proposition 5 of the route file. Proof: by [[S33313]] there are no weight-one directions, every weight-two direction $e_i+e_k$ has both ends in the support with equal values, and the points of $E_m$ in an affine space of dimension $d$ number at most $d+1$; so the graph of weight-two directions is connected, the direction space is the even-weight space of its vertex set $C$, and the support is $O_C$. Basis states are excluded by (ii) of [[S33313]] and by $Z$-oddness. Pairs ($|C|=2$) and the $W_4$-block terms ($|C|=4$) are the known examples. Consequence: inside this class, the case $K=0$ of [[S32865]] is the block-term question [[S33316]].

## Evidence

`attacks/round52-first-rungs/16-w-stability-local-counting.md`, Section 1.7.

## History

- 2026-11-21 created in round 52 (wave 2b) by line 16.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/24-referee-16.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
