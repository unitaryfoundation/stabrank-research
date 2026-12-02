---
id: S42132
aliases: [S42132]
kind: conjecture
title: Conj FLR - unit vectors of stabilizer rank at most n^(2+eps) on n qubits have stabilizer fidelity at least 2^(-c n) with c < log2(1/cos^2(pi/8))
status: stated
priority: normal
date: 2026-12-02
round: attacks/auto-S42205-low-rank-test-vectors
uses: [S0001, S0040]
assumes: []
concludes: []
related: [S42205, S39565, S42120, S2305, S2301, S42125]
proofs: []
referees: []
superseded_by:
tags: [fidelity, rank-extent, open, NORM-BASED]
lean:
statement_sha: 222b92fa38d294e3
---

## Statement

Let $\theta=\log_2(1/\cos^2\frac\pi8)$. There are constants $\epsilon>0$ and $c<\theta$ such that for all sufficiently large $n$, every unit vector $\phi\in(\mathbb C^2)^{\otimes n}$ with $\chi(\phi)\le n^{2+\epsilon}$ has stabilizer fidelity $F(\phi)\ge2^{-cn}$.

## Description

What it says. Vectors of polynomial stabilizer rank, just above $n^2$ terms, cannot be as far from every stabilizer state as $T^{\otimes n}$ is ($F(T^{\otimes n})=2^{-\theta n}$).

Why it matters. It is necessary for Conjecture DD' ([[S42205]]): DD' implies FLR ([[S42133]], via the frame bound [[S42134]]). It is implied by EXT_gamma ([[S39565]], reduction [[S42135]]) and hence by [[S42120]]. A family of rank-$n^{2+\epsilon}$ vectors with fidelity at most $2^{-\theta n}$ would refute DD', EXT_gamma and S42120 together.

What is known. The rank-fidelity bound of [[S2305]](2) gives $F\ge2^{-12\sqrt{k\log_2(2k)}}$ at rank $k$, which is $2^{-o(n)}$ only for $k=o(n^2/\log n)$; FLR asks for the next step past that quadratic threshold, with a linear exponent. FLR is not known to imply [[S41800]]: a fidelity bound alone gives superquadratic approximate rank of $T^{\otimes n}$ only at exponentially small error.

## Evidence

`attacks/auto-S42205-low-rank-test-vectors/README.md#01-proof`, Sections 3-5.

## History

- 2026-12-02 stated by agent C (PR 73).
