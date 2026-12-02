---
id: S43025
aliases: [S43025]
kind: theorem
title: reduction - SRE_gamma (S41166) gives FLR (S42132) with eps = 1/(2 gamma) - 1 and c = theta/2
status: refereed
priority: normal
date: 2026-12-02
round: attacks/auto-S42221-inverse-theorem
uses: [S43020]
assumes: [S41166]
concludes: [S42132]
related: [S42135, S43024]
proofs: [attacks/auto-S42221-inverse-theorem/README.md#01-inverse-theorem]
referees: [attacks/auto-S42221-inverse-theorem/referees.md#02-referee]
superseded_by:
tags: [stabilizer-renyi, fidelity, reduction]
lean:
statement_sha: c4ead7825178e446
---

## Statement

Let $\theta=\log_2(1/\cos^2\frac\pi8)$. If $\gamma\in(0,\frac12)$ and $C>0$ satisfy $\Psi_2(|f\rangle)\ge2^{-Cs^\gamma}$ for every $n\ge1$, $s\ge1$ and every unit $|f\rangle\in(\mathbb C^2)^{\otimes n}$ with $\chi(|f\rangle)\le s$ (the conclusion of [[S41166]]), then [[S42132]] holds with $\epsilon=\frac1{2\gamma}-1$ and $c=\theta/2$.

## Description

With $s=n^{2+\epsilon}$ one has $(2+\epsilon)\gamma=\gamma+\frac12<1$, and [[S43020]](2) gives $F_S\ge\Psi_2^{C_0}\ge2^{-C_0Cn^{\gamma+1/2}}\ge2^{-\theta n/2}$ for all large $n$. The extent form of the same implication is [[S42135]] (EXT_gamma gives FLR).

## Evidence

`attacks/auto-S42221-inverse-theorem/README.md#01-inverse-theorem`, Proposition 6.

## History

- 2026-12-02 proved by agent D (claim S42221, PR 97).
- 2026-12-02 refereed Correct by a fresh-context referee (`02-referee.md`).
