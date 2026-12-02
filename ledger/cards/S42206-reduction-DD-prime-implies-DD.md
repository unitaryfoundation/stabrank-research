---
id: S42206
aliases: [S42206]
kind: theorem
title: reduction - Conjecture DD' (S42205, spectral gap of the stabilizer fat-point frame) implies Conjecture DD (S42202), by a frame bound with the stabilizer fidelity of T^n
status: refereed
priority: normal
date: 2026-12-02
round: attacks/auto-S42007-symmetric-rank-methods
uses: [S0001, S42200]
assumes: [S42205]
concludes: [S42202]
related: [S42203]
proofs: [attacks/auto-S42007-symmetric-rank-methods/04-reduction.md, "literature: Bravyi, Browne, Calpin, Campbell, Gosset, Howard, Simulation of quantum circuits by low-rank stabilizer decompositions, Quantum 3, 181 (2019), arXiv:1808.00128 (stabilizer fidelity of products of single-qubit states is multiplicative, so F(T^n) = cos^(2n)(pi/8))"]
referees: [attacks/auto-S42007-symmetric-rank-methods/05-referee-A.md, attacks/auto-S42007-symmetric-rank-methods/06-referee-B.md]
superseded_by:
tags: [reduction, polynomial-method, fat-points, spectral, NORM-BASED]
lean:
statement_sha: 9b45e721da1048c0
---

## Statement

If Conjecture DD' ([[S42205]]) holds with constants $C,\epsilon,c$, then Conjecture DD ([[S42202]]) holds with the same $C,\epsilon$ and every $\ell>0$; in fact $\mathrm{dist}((T^{\otimes n})^{\otimes k},J_{k,d})\to1$.

## Description

Proof (`04-reduction.md`, "DD' implies DD"). Frame bound: $\Sigma_{k,d}\succeq\lambda_{k,d}\Pi_J$, and in a basis with first vector $s$ the weight of $\psi^{\otimes k}$ on $s^{d+1}\cdot\mathrm{Sym}^{k-d-1}$ is $\Pr[\mathrm{Bin}(k,|\langle s|\psi\rangle|^2)\ge d+1]\le\binom k{d+1}|\langle s|\psi\rangle|^{2(d+1)}$; so $\|\Pi_J\psi^{\otimes k}\|^2\le\lambda_{k,d}^{-1}\binom k{d+1}\sum_s|\langle s|\psi\rangle|^{2(d+1)}$. For $\psi=T^{\otimes n}$ each fidelity is at most $2^{-\theta n}$, $|S|\le2^{n^2/2+3n/2+2}$, $\binom k{d+1}\le2^{(d+1)(C\log_2n+1)}$; the exponent is at most $-(d+1)\gamma n+n^2/2+O(n)$ with $\gamma=(\theta-c)/2$ and $d+1\ge n^{C-2-\epsilon}$, $C-1-\epsilon>2$, which tends to $-\infty$. NORM-BASED.

## Evidence

`attacks/auto-S42007-symmetric-rank-methods/04-reduction.md`.

## History

- 2026-12-02 created by agent E (pull request 19).
- 2026-12-02 refereed: Correct by two independent fresh-context referees (`05-referee-A.md`, `06-referee-B.md`); both note only the upper bound $F(T^{\otimes n})\le\cos^{2n}\frac\pi8$ is used.
