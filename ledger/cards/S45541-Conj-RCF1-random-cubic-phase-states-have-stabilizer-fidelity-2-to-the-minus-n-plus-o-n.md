---
id: S45541
aliases: [S45541]
kind: conjecture
title: Conj RCF1 - random cubic phase states have stabilizer fidelity at most 2^(-(1-eps) n) with probability tending to 1, for every eps > 0
status: deprecated
priority: normal
date: 2026-12-03
round: attacks/auto-S45540-dual-reed-muller-low-weight
uses: [S2301]
related: [S45540, S45542, S45543, S45544, S45100, S45103]
proofs: []
referees: []
superseded_by: S45543
tags: [fidelity, extent, phase-state, open]
lean:
statement_sha: fb6a6633220824e3
---

## Statement

For $p:\mathbb F_2^n\to\mathbb F_2$ let $u_p=2^{-n/2}\sum_x(-1)^{p(x)}|x\rangle$, and let $F(v)=\max_s|\langle s,v\rangle|^2$ over $n$-qubit stabilizer states $s$. Conjecture RCF1: if the coefficients $a_{ijk}$ ($i<j<k$) of the cubic part of $p$ are independent uniform bits, then for every $\epsilon>0$, $\Pr[F(u_p)>2^{-(1-\epsilon)n}]\to0$ as $n\to\infty$.

## Description

**Deprecated, superseded by [[S45543]].** The Statement above never says that $p$ has degree at most $3$. Read literally, $p$ may have terms of degree $\ge4$, and then it is false: with $c$ the random cubic part, $p=c\,(1+x_1x_2x_3x_4)$ has cubic part $c$, and $p=0$ on the codimension-4 subspace $x_1=\dots=x_4=1$, so $F(u_p)\ge1/16$. [[S45543]] states RCF1 with $\deg p\le3$, the intended reading. Flag raised by the referee of [[S45542]] (`02-referee-S45542.md`).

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
- 2026-12-03 deprecated, superseded by [[S45543]]: the sealed Statement omits $\deg p\le3$ and is false as written (counterexample in the Description). Flagged by the referee of [[S45542]], `attacks/auto-S45540-dual-reed-muller-low-weight/referees.md#02-referee-s45542`.
