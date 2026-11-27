---
id: S1647
aliases: [S1647]
kind: question
title: does every layer admit a rank-attaining decomposition whose pieces are phase-invariant under Young groups with a block of size >= dim - 1
status: stated
priority: parked
date: 2026-10-10
round: attacks/round30-structure
uses: [S0004, S0041, S1640]
related: [S1641, S1644, S1645, S1646, S0727, S0316, S0371]
proofs: []
referees: []
superseded_by:
tags: [Dicke, question, symmetry, structure]
statement_sha: cd5ec14d0663c7aa
---

## Statement

For all $n\ge k\ge1$, does $\mathbf 1_{\Lambda_k}$ have a decomposition with $\chi(D^n_k)$ pieces in which every piece $s=\tau\mathbf 1_A$ with $\dim A=d\ge3$ satisfies $s\circ g=s$ for all $g\in S_P$, for some $P\subseteq[n]$ with $|P|\ge d-1$ contained in one swap class of $A$ ([[S1640]]: $e_a+e_b\in A_0$ for all $a,b\in P$)? Weaker: with $|P|\ge cd$ for an absolute $c>0$, for every piece meeting $\Lambda_k$ in at least $\binom dk/n$ points?

## Description

Every known witness has this form ([[S1646]]). A positive answer would make route 02's density step (M1) unnecessary rather than prove it: it gives directly the support structure M1 was to feed into [[S1641]] ($\mathrm{Even}(P)\subseteq A_0$ with $|P|\ge d-1$, so $A$ is a parity subcube on $P$ up to two dimensions, which no cover argument can give, [[S1644]]), while sparse pieces remain possible ([[S1646]]: Young-invariant pieces with one layer point). It supplies the phase step (M2) piece by piece; [[S1645]] needs a common group for a sub-web, which is a further step (the meet of the blocks can be small). The swap-class condition matters: blocks of coordinates on which $A$ is pointwise constant-equal fix $s$ trivially and would make the question vacuous for pieces with many fixed coordinates. Possible approach (route 03's subject): if the rank-attaining decomposition is unique up to $\mu_4$, $S_n$ permutes its $M$ pieces, each piece's stabiliser has index $\le M$, and subgroups of $S_n$ of small index are close to Young subgroups; without uniqueness one needs an exchange argument choosing a symmetric representative. A negative answer at some small cell would show that the observed symmetry is an artefact of the searches.

## Evidence

Route file Section 6; [[S1646]].

## History

- 2026-10-10 created in round 30 by route 02.
- 2026-10-10 reviewed by round 30 route 09 (`attacks/round30-structure/09-referee-02.md`): well-posed after a Statement fix made before the first build. Old: "... satisfies $s\circ g=s$ for all $g$ in a Young subgroup $\prod_iS_{P_i}$ of $S_n$ with $\max_i|P_i|\ge d-1$? Weaker: with $\max_i|P_i|\ge cd$ for an absolute $c>0$, ..."; new: "... satisfies $s\circ g=s$ for all $g\in S_P$, for some $P\subseteq[n]$ with $|P|\ge d-1$ contained in one swap class of $A$ ([[S1640]]: $e_a+e_b\in A_0$ for all $a,b\in P$)? Weaker: with $|P|\ge cd$ for an absolute $c>0$, ...". Reason: a transposition $(a\,b)$ with $x_a=x_b$ on $A$ fixes $s$ pointwise, so the old form was satisfied trivially by pieces with $\ge d-1$ equal fixed coordinates. Description corrected (M1 is bypassed, not supplied; M2 only piece by piece). Status stays stated.
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.
