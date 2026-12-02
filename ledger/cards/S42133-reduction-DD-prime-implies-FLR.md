---
id: S42133
aliases: [S42133]
kind: theorem
title: reduction - Conjecture DD' (S42205) implies Conjecture FLR (S42132), so DD' needs vectors of rank n^(2+eps) to keep stabilizer fidelity 2^(-c n) with c < theta
status: refereed
priority: normal
date: 2026-12-02
round: attacks/auto-S42205-low-rank-test-vectors
uses: [S0001, S0040, S42134]
assumes: [S42205]
concludes: [S42132]
related: [S42206, S42202, S39565]
proofs: [attacks/auto-S42205-low-rank-test-vectors/README.md#01-proof]
referees: [attacks/auto-S42205-low-rank-test-vectors/referees.md#02-referee-s42134-s42133]
superseded_by:
tags: [reduction, polynomial-method, fat-points, spectral, fidelity, barrier, NORM-BASED]
lean:
statement_sha: 6f59a5cdb9178a66
---

## Statement

If Conjecture DD' ([[S42205]]) holds with constants $C>3$, $0<\epsilon<C-3$ and $c<\theta=\log_2(1/\cos^2\frac\pi8)$, then Conjecture FLR ([[S42132]]) holds with exponent $\epsilon/2$ and every constant $c'\in(c,\theta)$: for all sufficiently large $n$, every unit $n$-qubit vector $\phi$ with $\chi(\phi)\le n^{2+\epsilon/2}$ has $F(\phi)\ge2^{-c'n}$.

## Description

Proof (`01-proof.md`, Section 3). With $k=\lceil n^C\rceil$ and $d=\lfloor k/n^{2+\epsilon}\rfloor$, $\lfloor(k-1)/d\rfloor\ge n^{2+\epsilon}-2\ge n^{2+\epsilon/2}$ for large $n$, so [[S42134]] applies: $2^{-cn(d+1)}\le\binom k{d+1}\frac{|S_n|}{2^n}F(\phi)^d$. Dividing the logarithm by $d$, using $\log_2\binom k{d+1}<(d+1)\log_2(en^{2+\epsilon})$, $\log_2(|S_n|/2^n)<n(n+1)/2+2$ and $d\ge n^{C-2-\epsilon}-1$ with $C-2-\epsilon>1$, gives $\log_2(1/F(\phi))\le cn+o(n)$. NORM-BASED.

Barrier form. A family of unit vectors with rank at most $n^{2+\epsilon_0}$ and fidelity below $2^{-c_0n}$ ($c_0<\theta$) for infinitely many $n$ refutes DD' at every $(C,\epsilon,c)$ with $\epsilon\ge2\epsilon_0$ and $c<c_0$. DD' failing does not refute DD ([[S42202]]).

## Evidence

`attacks/auto-S42205-low-rank-test-vectors/README.md#01-proof`.

## History

- 2026-12-02 created by agent C (PR 73).
- 2026-12-02 refereed Correct by a fresh referee (`02-referee-S42134-S42133.md`). Remark: the count $|S_n|=2^n\prod_j(2^j+1)$ is the standard one (Aaronson-Gottesman); any bound $\log_2|S_n|\le n^2/2+O(n)$ suffices.
