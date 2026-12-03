---
id: S45061
aliases: [S45061]
kind: question
title: Q IN-FID-2L - in-span fidelity A^(-1) k^(-C) for spans of k stabilizer states whose stabilizer groups modulo phases take at most two values
status: stated
priority: normal
date: 2026-12-03
round: attacks/auto-S44540-two-lagrangian-in-span
uses: [S0001]
related: [S44540, S45060, S45062, S45063, S44860, S44620]
proofs: []
referees: []
superseded_by:
tags: [conditioning, stabilizer-geometry, question, open]
lean:
statement_sha: f3047948f7a9b5c8
---

## Statement

For a unit stabilizer state $\phi$ on $n$ qubits let $L_\phi\subset\mathbb F_2^{2n}$ be its stabilizer group modulo phases. Are there constants $A\ge1$ and $C\ge0$ such that for every $n\ge1$, all unit stabilizer states $s_1,\dots,s_k$ on $n$ qubits ($k\ge1$) for which $\{L_{s_1},\dots,L_{s_k}\}$ has at most two elements, and every unit vector $u\in W=\mathrm{span}\{s_1,\dots,s_k\}$, some unit stabilizer state $s$ lying in $W$ has $|\langle s|u\rangle|^2\ge A^{-1}k^{-C}$?

## Description

**IN-FID-2L** is [[S44540]] (IN-FID) restricted to lists with at most two Lagrangians. A positive answer to [[S44540]] with $(A,C)$ answers it with $(A,C)$. It is the first case of IN-FID beyond orthonormal lists. Frames for these spans exist (the case $L=2$ of [[S44860]]), but they leave the span.

**Where it sits.**
- It is equivalent to the Boolean-cube question [[S45060]] (TBF) up to constants: S45062 (TBF ⇒ IN-FID-2L) and S45063 (IN-FID-2L ⇒ TBF).
- The sector reduction in S45062 settles every sector of $\Lambda_1\cap\Lambda_2$ except the heavy ones, where $2^d<4ab\le k^2$; there the question is TBF on $d$ qubits.

Notes: `attacks/auto-S44540-two-lagrangian-in-span/README.md`, section 01.

## History

- 2026-12-03 stated by agent E (claim S44540, PR 157).
