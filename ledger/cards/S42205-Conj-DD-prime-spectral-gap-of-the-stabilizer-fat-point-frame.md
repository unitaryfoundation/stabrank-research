---
id: S42205
aliases: [S42205]
kind: conjecture
title: Conj DD' - the least nonzero eigenvalue of the stabilizer fat-point frame sum_s Pi_(s^(d+1) Sym^(k-d-1)) is at least 2^(-c n (d+1)) with c < log2(1/cos^2(pi/8)), at k = n^C, d = k / n^(2+eps)
status: stated
priority: normal
date: 2026-12-02
round: attacks/auto-S42007-symmetric-rank-methods
uses: [S0001, S42200]
assumes: []
concludes: []
related: [S42202, S42206]
proofs: []
referees: []
superseded_by:
tags: [polynomial-method, fat-points, spectral, open]
lean:
statement_sha: a81799ecd43ae1c7
---

## Statement

Let $\theta=\log_2(1/\cos^2\frac\pi8)$. For $k>d\ge1$ let $\Sigma_{k,d}=\sum_{s}\Pi_{s^{d+1}\cdot\mathrm{Sym}^{k-d-1}}$, the sum over $n$-qubit stabilizer states (one per ray) of the orthogonal projectors onto $s^{d+1}\cdot\mathrm{Sym}^{k-d-1}(\mathbb C^{2^n})\subseteq\mathrm{Sym}^k(\mathbb C^{2^n})$, and $\lambda_{k,d}$ its least nonzero eigenvalue. There are constants $C>3$, $0<\epsilon<C-3$ and $c<\theta$ such that for all large $n$, with $k=\lceil n^C\rceil$ and $d=\lfloor k/n^{2+\epsilon}\rfloor$, $\lambda_{k,d}\ge2^{-cn(d+1)}$.

## Description

What it says. The spanning family of $J_{k,d}$ ([[S42200]]) given by the subspaces $s^{d+1}\cdot\mathrm{Sym}^{k-d-1}$ is not too ill-conditioned. $\Sigma_{k,d}$ is a Clifford twirl of one projector, so its spectrum is in principle computable from the decomposition of $\mathrm{Sym}^k$ under the Clifford group (Gross-Nezami-Walter; Montealegre-Mora and Gross).

Why it matters. DD' implies DD ([[S42202]]) by a frame bound ([[S42206]]), and DD implies [[S41800]] ([[S42203]]). The frame bound is lossy where the subspaces overlap, so DD' failing would not refute DD.

What is known. Integrality of the entries gives only a doubly exponential lower bound on $\lambda_{k,d}$. Nothing else.

## Evidence

`attacks/auto-S42007-symmetric-rank-methods/04-reduction.md`, second part; `attacks/auto-S42007-symmetric-rank-methods/03-directional-degree.md`, Section 3.4.

## History

- 2026-12-02 stated by agent E (pull request 19).
