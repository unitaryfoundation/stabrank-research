---
id: S42216
aliases: [S42216]
kind: conjecture
title: Conj EXT_lin - n-qubit vectors of stabilizer rank at most n^(2+eps) have extent at most 2^(theta' n) with theta' < log2(1/cos^2(pi/8))
status: stated
priority: normal
date: 2026-12-02
round: attacks/auto-S42216-linear-extent
uses: [S0001, S2301]
assumes: []
concludes: []
related: [S39565, S42125, S42120, S42124, S2305, S41811]
proofs: []
referees: []
superseded_by:
tags: [extent, rank-extent, sinha-lovitz, T-state, open]
lean:
statement_sha: bc3d7fa3026d0bb0
---

## Statement

Let $\theta=\log_2(1/\cos^2\frac\pi8)$ and let $\xi$ be the stabilizer extent of [[S2301]]. There are $\epsilon>0$ and $\theta'<\theta$ such that for all sufficiently large $n$, every nonzero $v\in(\mathbb C^2)^{\otimes n}$ with $\chi(v)\le n^{2+\epsilon}$ satisfies $\xi(v)\le2^{\theta'n}\|v\|^2$.

## Description

A qubit-dependent weakening of [[S39565]] (EXT_gamma) that still reaches the goal.
- It implies [[S41800]] at every constant error ([[S42217]]), by the fidelity argument of [[S2305]]: $T^{\otimes n}$ has stabilizer fidelity $2^{-\theta n}$.
- It is implied by [[S39565]] ([[S42218]]), hence also by a positive answer to [[S42120]] (through [[S42121]]) and by [[S42125]] (through [[S42126]]).

What it asks. Every $n$-qubit vector has $\xi(v)\le2^n\|v\|^2$, from the computational basis. At rank $n^{2+\epsilon}$, [[S2301]] gives only $2^{12\sqrt{k\log_2(2k)}}>2^n$, so the trivial bound is the best one carded there. EXT_lin asks to beat it by a constant factor below $\theta\approx0.2285$ in the exponent.

Comparison with [[S42125]] (MESO). Write $M(t,d)$ for the worst extent ratio of rank-$t$ vectors on $d$ qubits, as in the square-rank transfer [[S42124]]. MESO is $M(d^{2-\epsilon},d)\le2^{Cd^{1-\epsilon}}$, below the square; EXT_lin is $M(d^{2+\epsilon},d)\le2^{\theta'd}$, above it.

Equivalent capture form (norm duality, noted by referee A of [[S42217]]): with $k=\lfloor n^{2+\epsilon}\rfloor$, EXT_lin at size $n$ says $\mathrm{cap}_k(w)\le2^{\theta'n}F(w)$ for every unit $w$. That is the qubit-dependent form of [[S2305]](1). Necessarily $\theta'>0$, since $\xi(v)\ge\|v\|^2$.

Not refuted by any known example. A counterexample needs a vector of rank $k$ on about $k^{1/(2+\epsilon)}$ qubits with extent $2^{\Omega(k^{1/(2+\epsilon)})}$, so a superpolynomial lower bound on $\mathcal S_{\rm opt}$. The carded lower bounds are polynomial (Description of [[S39565]]).

## Evidence

`attacks/auto-S42216-linear-extent/README.md#01-reductions`.

## History

- 2026-12-02 stated by agent E (claim S42216, pull request 75; ids S42216 to S42239).
