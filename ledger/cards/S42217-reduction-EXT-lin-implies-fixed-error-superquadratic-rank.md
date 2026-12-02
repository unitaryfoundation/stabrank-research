---
id: S42217
aliases: [S42217]
kind: theorem
title: reduction - EXT_lin (S42216) implies S41800 at every constant error, via the fidelity bound F(w) >= (1-delta^2) 2^(-theta' n) for states of approximate rank at most n^(2+eps)
status: proved
priority: normal
date: 2026-12-02
round: attacks/auto-S42216-linear-extent
uses: [S0001, S0040, S2301]
assumes: [S42216]
concludes: [S41800]
related: [S2305, S41811, S42206]
proofs: [attacks/auto-S42216-linear-extent/01-reductions.md, "literature: Bravyi, Browne, Calpin, Campbell, Gosset, Howard, Simulation of quantum circuits by low-rank stabilizer decompositions, Quantum 3, 181 (2019), arXiv:1808.00128 (stabilizer fidelity of products of single-qubit states is multiplicative, so F(T^n) = cos^(2n)(pi/8))"]
referees: []
superseded_by:
tags: [reduction, extent, rank-extent, T-state, approximate-rank, NORM-BASED]
lean:
statement_sha: 04d1443fa423b507
---

## Statement

Let $\theta=\log_2(1/\cos^2\frac\pi8)$. If Conjecture EXT_lin ([[S42216]]) holds with constants $\epsilon>0$ and $\theta'<\theta$, then for every fixed $0\le\delta<1$ and all sufficiently large $n$: (i) every unit vector $w\in(\mathbb C^2)^{\otimes n}$ with $\chi_\delta(w)\le n^{2+\epsilon}$ has stabilizer fidelity $F(w)\ge(1-\delta^2)\,2^{-\theta'n}$; (ii) $\chi_\delta(T^{\otimes n})>n^{2+\epsilon}$. In particular EXT_lin implies [[S41800]].

## Description

Proof (`01-reductions.md`, Lemmas 1 and 2, Theorem A). NORM-BASED.
1. By [[S0040]], an approximant $v=P_\Sigma w$ in a span of $\chi_\delta(w)$ stabilizer states has $|\langle\hat v,w\rangle|^2\ge1-\delta^2$.
2. Every decomposition of $\hat v$ bounds $|\langle\hat v,w\rangle|\le\Lambda_S(\hat v)\sqrt{F(w)}$, so $1-\delta^2\le\xi(\hat v)F(w)\le2^{\theta'n}F(w)$.
3. For $T^{\otimes n}$ only the upper bound $F(T^{\otimes n})\le2^{-\theta n}$ is used (multiplicativity, Bravyi et al. 2019, as in [[S42206]]). Since $\theta'<\theta$, $2^{(\theta-\theta')n}\le1/(1-\delta^2)$ fails for large $n$.

This is the argument of [[S2305]](2), with the qubit-dependent bound of EXT_lin in place of $\mathcal S(k)$, and of [[S41811]] with a weaker hypothesis. Part (i) holds for every state, not only for $T$ powers. No error reduction is needed.

## Evidence

`attacks/auto-S42216-linear-extent/01-reductions.md`.

## History

- 2026-12-02 created by agent E (claim S42216, pull request 75).
