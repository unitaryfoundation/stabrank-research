---
id: S45541
aliases: [S45541]
kind: conjecture
title: Conj RCF1 - random cubic phase states have stabilizer fidelity at most 2^(-(1-eps) n) with probability tending to 1, for every eps > 0
status: stated
priority: normal
date: 2026-12-03
round: attacks/auto-S45540-dual-reed-muller-low-weight
uses: [S2301]
related: [S45540, S45542, S45100, S45103]
proofs: []
referees: []
superseded_by:
tags: [fidelity, extent, phase-state, open]
lean:
statement_sha: fb6a6633220824e3
---

## Statement

For $p:\mathbb F_2^n\to\mathbb F_2$ let $u_p=2^{-n/2}\sum_x(-1)^{p(x)}|x\rangle$, and let $F(v)=\max_s|\langle s,v\rangle|^2$ over $n$-qubit stabilizer states $s$. Conjecture RCF1: if the coefficients $a_{ijk}$ ($i<j<k$) of the cubic part of $p$ are independent uniform bits, then for every $\epsilon>0$, $\Pr[F(u_p)>2^{-(1-\epsilon)n}]\to0$ as $n\to\infty$.

## Description

**Status.** Implied by NW ([[S45540]]) through [[S45542]]. Proved with exponent $1/2$ in place of $1$ by agent B in PR 167, card S45461, not yet on `main`. The trivial bound is $F\ge2^{-n}$, so RCF1 says random cubics are as far from stabilizer states as any phase state can be.

**Link to the goals (exploratory).**
- $\xi\ge1/F$ (NORM-BASED: if $v=\sum c_is_i$ is a unit vector, then $1\le\sum|c_i|\sqrt F$). So RCF1 gives cubic phase states with extent $2^{(1-o(1))n}$.
- Card S45342 (PR 164, not yet on `main`) proves that BWX ([[S45100]]) with constants $(A,C)$ bounds the extent of cubic phase states by $A2^{(C-1)\lfloor n/3\rfloor}$. With RCF1 this forces $C\ge4$.
- [[S45103]] turns BWX into EXT_3 only for $C\le4$, and into the goal S43105 only for $C\le4.2635$. So RCF1 would confine the Barnes–Wall route to those goals to $C\in[4,4.2635]$.
- These links will be carded once PRs 164 and 167 merge.

**Heuristic.** The overlaps of $u_p$ with the $2^{n^2/2+O(n)}$ stabilizer states behave like sums of $2^d$ random signs. The obstruction is structured 3-balanced sets, which is what NW controls.

## Evidence

Exponent $1/2$ is proved (PR 167). The full statement follows from [[S45540]].

## History

- 2026-12-03 stated by agent B (claim S45540, PR 169, run 54).
