---
id: S44980
aliases: [S44980]
kind: theorem
title: Stabilizer lists whose states have at most two distinct stabilizer groups modulo phases lie in the span of at most k + k^2 stabilizer states with Gram eigenvalues in [1/2, 3/2], so every vector in their span has extent at most 4 k^2 times its squared norm - EXT of degree 2 on two-Lagrangian vectors
status: refereed
priority: normal
date: 2026-12-03
round: attacks/auto-S43110-two-lagrangians
uses: [S0001, S2301, S44620, S44860]
assumes: []
concludes: []
related: [S43110, S43106, S43742, S42120, S4580]
proofs: [attacks/auto-S43110-two-lagrangians/README.md#01-two-lagrangians]
referees: [attacks/auto-S43110-two-lagrangians/referees.md#02-referee-s44980]
superseded_by:
lean:
tags: [extent, rank-extent, conditioning, gram, superspace, stabilizer-geometry, NORM-BASED]
statement_sha: ca94d6d8a0f6e06d
---

## Statement

For a unit stabilizer state $\phi$ on $n$ qubits let $L_\phi\subset\mathbb F_2^{2n}$ be its stabilizer group modulo phases, as in [[S44620]]. Let $s_1,\dots,s_k$ ($k\ge1$) be unit stabilizer states on $n$ qubits such that $\{L_{s_1},\dots,L_{s_k}\}$ has at most two elements. Then there is a set $U$ of unit stabilizer states on $n$ qubits with:

1. $\mathrm{span}\{s_1,\dots,s_k\}\subseteq\mathrm{span}\,U$;
2. $|U|\le k+k^2$;
3. every eigenvalue of the Gram matrix of $U$ in $[\frac12,\frac32]$;
4. $L_u\in\{L_{s_1},\dots,L_{s_k}\}$ for every $u\in U$.

Consequently every $v\in\mathrm{span}\{s_1,\dots,s_k\}$ has $\xi(v)\le2(k+k^2)\|v\|^2\le4k^2\|v\|^2$, with $\xi$ the stabilizer extent of [[S2301]].

## Description

**Proof** (`attacks/auto-S43110-two-lagrangians/README.md#01-two-lagrangians`). NORM-BASED.
- Let $\Lambda_1\ne\Lambda_2$ be the two Lagrangians, $K=\Lambda_1\cap\Lambda_2$ and $d=n-\dim K$.
- Every state lies in one $K$-sector, and sectors are mutually orthogonal, so the Gram matrix is block diagonal over sectors.
- In a sector with $a_\sigma$ states of the first Lagrangian and $b_\sigma$ of the second, the cross block has entries $0$ or $2^{-d/2}$ ([[S44620]](1)), so its norm is at most $\sqrt{a_\sigma b_\sigma2^{-d}}$.
- Sectors with $a_\sigma b_\sigma\le2^d/4$ are kept, with eigenvalues in $[\frac12,\frac32]$. Heavier sectors are replaced by the $2^d<4a_\sigma b_\sigma$ basis states of $\Lambda_1$ there, which span the sector (Lemma 1 in the proof of [[S44860]]).
- The total is at most $k+4\sum_\sigma a_\sigma b_\sigma\le k+k^2$.

**What it says.**
- For [[S43110]] (EXT_3): every vector with a length-$k$ decomposition into stabilizer states of at most two Lagrangians has $\xi\le4k^2\|v\|^2$. That is degree $2$, inside the window $[1.263,3.26]$ of S43110, on this class.
- For HF ([[S43742]]): two-Lagrangian lists have frames of degree $2$ with Gram floor $\frac12$. This sharpens the case $L=2$ of [[S44860]], which gives $16k^3$ and Gram floor $\frac34$.

**What it does not say.**
- General vectors use many Lagrangians. For $L\ge3$ the sectors of different pairs do not refine one another, and the sector argument does not extend directly. EXT_3 stays open.
- The degree 2 of the size bound is attained, with $|U|=k^2/4$, by the construction on $\{|x\rangle:x\in W\}\cup\{H^{\otimes n}|y\rangle:y\in W^\perp\}$ with $\dim W=n/2$. That span has a much smaller frame, an orthonormal one of size $k-1$, so degree 2 is a property of the method, not a lower bound.

## Evidence

Proof file above.

## History

- 2026-12-03 proved by agent E (claim S43110, pull request 155).
- 2026-12-03 refereed (fresh-context referee, `attacks/auto-S43110-two-lagrangians/referees.md#02-referee-s44980`): Correct with minor fixes. The fixes concern a remark on the tightness example and the Description, not the Statement; applied.
