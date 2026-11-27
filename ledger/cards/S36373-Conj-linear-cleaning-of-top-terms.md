---
id: S36373
aliases: [S36373]
kind: conjecture
title: Conj LC - linear cleaning of top terms - a term whose faces in B are cleaned by smaller states with no block-directed Pauli fixing it and two cleaners needs at least kappa p cleaners, some kappa > 25
status: stated
priority: parked
date: 2026-11-22
round: attacks/round54-second-layer
uses: [S0001]
assumes: []
concludes: []
related: [S36371, S36372, S36374, S36375, S36092, S36093, S36094, S2303]
proofs: []
referees: []
superseded_by:
tags: [conjecture, alignment, multi-face, rate, second-layer, local]
lean:
statement_sha: a04b1f8d32d98e58
---

## Statement

There are $\kappa>25$ and $p_0$ with the following property. Let $t$ be a stabilizer state on $n$ qubits, $B\subseteq[n]$ with $p=\dim\pi_B(A_t)\ge p_0$, and $R$ a finite set of stabilizer states, pairwise non-proportional and non-proportional to $t$, with $\dim A_u\le\dim A_t$ for all $u\in R$, and nonzero coefficients $c_t,c_u$ such that $c_tt+\sum_{u\in R}c_uu$ vanishes at every point of $A_t$ with at least two ones in $B$. If no Hermitian Pauli operator whose $X$-part has at least two ones in $B$ fixes $t$ and two elements of $R$, then $|R|\ge\kappa p$.

## Description

A local statement (one top term and its cleaners; no target, no optimality, any size). By [[S36374]] it gives $\gamma(m,m)\ge\frac52m-O(\sqrt{m\log m})$ and $\chi(D^n_2)\ge\frac54n-O(\sqrt{n\log n})$, i.e. [[S36375]]. Known cases: true, with $2^{(p-1)/3-\delta_0-3}$ in place of $\kappa p$, when every cleaner has deficiency $\le\delta_0$ ([[S36371]]); true with $cp^2/\log p$ when all cleaners are full-support on $A_t$ and the combination is not identically zero on $A_t$ (NORM-BASED, [[S2303]](2), the combination being supported on the $p+1$ fibres of $A_t$ over the points of weight $\le1$). A counterexample must contain cleaners of large deficiency on overlaps of small codimension (sieve-type partners, [[S36372]]), and a second family cleaning the residual weight class that symmetric phases leave (the mod-4 wall), with $O(p)$ members, not of product form (products are eigen-concentrated, [[S36370]]), and at most one aligned member. Not a restatement: [[S0338]], [[S1125]], [[S0339]] bound decompositions of a target; LC bounds the cleaners of one term in any configuration, and its failure contradicts none of them. Not vacuous: e.g. $R$ = all points of the faces satisfies the hypotheses. The constant $25$ comes from the bookkeeping of S36374 and is not intrinsic; a superlinear lower bound $|R|/p\to\infty$ would be the natural form.

## Evidence

`attacks/round54-second-layer/18-rate-one-adversary.md`, Sections 1.4, 1.5(e) and 2.

## History

- 2026-11-22 created in round 54 (wave 3) by line 18.
- 2026-11-23 adopted into the ledger from round 54 (`attacks/round54-second-layer/`).
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction. Priority was high.
