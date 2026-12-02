---
id: S42862
aliases: [S42862]
kind: theorem
title: SA_T survives far sums - pieces with capture at most rho_j dim W_j F^n join to a span satisfying SA_T when lambda_min of the overlap matrix is at least the average rho; sums of far stabilizer codes
status: refereed
priority: normal
date: 2026-12-02
round: attacks/auto-S41673-far-clusters
uses: [S4550, S42860, S42861]
related: [S41673, S42041, S41819, S42863]
proofs: [attacks/auto-S41673-far-clusters/README.md#01-far-clusters]
referees: [attacks/auto-S41673-far-clusters/referees.md#02-referee-s42860-s42863]
superseded_by:
tags: [T-state, capture, approximate-rank, sparsification]
lean:
statement_sha: 2b7125fa2f4a9c55
---

## Statement

Let $F=\cos^2(\pi/8)$, $\xi=1/F$, and let $W_1,\dots,W_r$ be nonzero subspaces of $(\mathbb C^2)^{\otimes n}$ with $\mathrm{cap}_{W_j}(T^{\otimes n})\le\rho_j\dim(W_j)F^n$. Let $\lambda$ be the least eigenvalue of the $r\times r$ matrix with diagonal $1$ and off-diagonal entries $-\|P_{W_i}P_{W_j}\|$. If $\lambda>0$ and $\lambda\sum_j\dim W_j\ge\sum_j\rho_j\dim W_j$, then $W=W_1+\dots+W_r$ has $\dim W=\sum_j\dim W_j$ and $\mathrm{cap}_W(T^{\otimes n})\le F^n\dim W$. In particular, if $C_1,\dots,C_r$ are stabilizer codes of dimensions $2^{D_j}\ge2$ and the matrix with diagonal $1$ and off-diagonal entries $-\|P_{C_i}P_{C_j}\|$ has least eigenvalue at least $2-\sqrt2$ (for instance $\sum_{j\ne i}\|P_{C_i}P_{C_j}\|\le\sqrt2-1$ for every $i$), then $\mathrm{cap}_{C_1+\dots+C_r}(T^{\otimes n})\le F^n\dim(C_1+\dots+C_r)$.

## Description

[[S42860]] with $\psi=T^{\otimes n}$. For codes, $\mathrm{cap}_{C_j}\le\xi^{D_j}F^n$ ([[S4550]]), so $\rho_j=(\xi/2)^{D_j}\le\xi/2=2-\sqrt2$; overlaps of codes come from [[S42861]]. Pieces may be mixed: single non-top stabilizer states ($\rho=\theta=12-8\sqrt2$, [[S41819]]), spans filling $\xi^{D}$ of their code ([[S42041]], $\rho\le1$), parts of codes with $\dim W_j\ge\xi^{D_j}/\rho_j$. So a counterexample to SA_T ([[S41673]]) cannot be split into far pieces that each satisfy SA_T with slack; the obstruction is local. Proof: `attacks/auto-S41673-far-clusters/README.md#01-far-clusters`, Section 3, Theorem C and Corollary E.

## Evidence

Proof file, Sections 3 and 4.

## History

- 2026-12-02 created by agent D (claim PR #85, ids S42860-S42899).
- 2026-12-02 refereed Correct (`attacks/auto-S41673-far-clusters/referees.md#02-referee-s42860-s42863`); the referee confirmed that [[S4550]] covers every stabilizer code.
