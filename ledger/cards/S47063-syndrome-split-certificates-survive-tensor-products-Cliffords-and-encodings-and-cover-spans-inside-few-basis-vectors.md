---
id: S47063
aliases: [S47063]
kind: proposition
title: Inheritance and covering for SYN_C - syndrome-split certificates survive tensor products with stabilizer spans and Clifford conjugation, and every span inside d^C vectors of one stabilizer basis, or inside an orthonormal stabilizer family of d + e common eigenstates, has one
status: refereed
priority: normal
date: 2026-12-07
round: attacks/auto-S44060-ill-conditioned-spans
uses: [S44060, S47062]
assumes: []
concludes: []
related: [S44061, S47061, S47064, S41605, S45940]
proofs: [attacks/auto-S44060-ill-conditioned-spans/README.md#01-agent-syn]
referees: [attacks/auto-S44060-ill-conditioned-spans/referees.md#04-referee-s47063]
superseded_by:
tags: [conditioning, capture, stabilizer-geometry, syndrome-split, barrier]
lean:
statement_sha: da3f4b7934cc8ee5
---

## Statement

Let $C\ge1$ and let $W$ be a $d$-dimensional span of stabilizer states.
1. If $A$ is a certificate of type (c) of [[S44060]] with degree $C$ for $W$, then $A\otimes I$ is one for $W\otimes V$, for every span $V$ of stabilizer states of dimension at least 1. Also $UAU^\dagger$ is one for $UW$, for every Clifford $U$.
2. If $d\ge2$, $A$ is a signed maximal abelian Pauli group with $-I\notin A$ and joint eigenbasis $\{b_\sigma\}$, and $W\subseteq\mathrm{span}\{b_\sigma:\sigma\in\Sigma\}$ with $|\Sigma|\le d^C$, then $A$ is such a certificate.
3. Suppose $O$ is an orthonormal family of $d+e$ stabilizer states with $W\subseteq\mathrm{span}O$, and $A$ is an abelian Pauli group with $-I\notin A$ such that every member of $O$ is an eigenstate of every element of $A$. If each syndrome class of $O$ has at most $d-1$ members and $(d-1)^C+(e+1)^C\le d^C$, then $A$ is such a certificate.

## Description

What it says. Natural ways of building larger ill-conditioned spans from small ones do not defeat SYN_C: certificate (c) passes to tensor products, Clifford images and encodings, and spans that sit inside few vectors of one stabilizer basis, or inside an orthonormal family of common eigenstates with little excess, always have one. "Degree $C$" means certificate (c) of [[S44060]] with the exponent $16$ replaced by $C$; a certificate of degree $C$ is one of every degree $C'\ge C$. In item 3 the group is a signed abelian Pauli group as in [[S44060]](c); the hypothesis forces $e+1\le d-1$, and the item is vacuous at $d=1$.

What it covers (wording of the referee). Tensor products, Clifford images and stabilizer-code encodings of the span of [[S46340]] ([[S47061]]); the growth-gadget spans of [[S41605]] and their paddings, which lie in the span of $R+1$ computational basis states for a span of dimension $R$ (item 2, degree $C\ge2$); spreads over an orthonormal stabilizer family $O$ only when some Pauli has every member of $O$ as an eigenstate with both classes of size at most $d-1$ (item 3); and the random CSS lists of [[S45940]] when their $k$ states are linearly independent, which lie in the span of at most $2k^3\le d^4$ basis states (item 2, $C=4$; only item 3 of [[S45940]] is used, not randomness). A counterexample to SYN_16 must therefore be built otherwise.

Proof sketch. (1) $P_\sigma(W\otimes V)=(P_\sigma W)\otimes V$, so dimensions scale by $\dim V$ and both conditions are homogeneous of degree $C$; $a\otimes I=-I$ forces $a=-I$; Clifford conjugation maps syndrome projectors to syndrome projectors; encodings are $V=\mathbb C|0^N\rangle$ followed by a Clifford. (2) Each $P_\sigma W$ is $0$ or the line $\mathbb Cb_\sigma$, so $\sum_\sigma(\dim P_\sigma W)^C\le|\Sigma|\le d^C$ and every piece has dimension $1<d$. (3) $P_\sigma W\subseteq\mathrm{span}\,O_\sigma$, so pieces have dimension at most $d-1$ and the dimensions sum to at most $d+e$; the convex function $\sum_\sigma y_\sigma^C$ on $\{0\le y_\sigma\le d-1,\ \sum_\sigma y_\sigma\le d+e\}$ is largest at the vertex $(d-1,e+1,0,\dots)$.

## Evidence

`attacks/auto-S44060-ill-conditioned-spans/README.md#01-agent-syn`, Section 3 (Proposition 4).

## History

- 2026-12-07 created by agent B (claim PR 207) from the round's agent file 01.
- 2026-12-07 refereed Correct with minor remarks by a fresh referee (`04-referee-S47063.md`): the Statement holds for every $C\ge1$. The Description overclaimed: gadgets "spread over orthonormal frames" are covered only under item 3's hypothesis, and "concatenation" was undefined. Description rewritten with the referee's wording; meaning of "degree $C$", the signed group in item 3, and the convexity step made explicit.
