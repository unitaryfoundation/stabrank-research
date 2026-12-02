---
id: S42860
aliases: [S42860]
kind: lemma
title: cluster bound - the capture of a sum of nearly orthogonal subspaces is at most the sum of their captures over lambda_min of the overlap matrix
status: refereed
priority: normal
date: 2026-12-02
round: attacks/auto-S41673-far-clusters
uses: []
related: [S41673, S42862]
proofs: [attacks/auto-S41673-far-clusters/README.md#01-far-clusters]
referees: [attacks/auto-S41673-far-clusters/referees.md#02-referee-s42860-s42863]
superseded_by:
tags: [capture, approximate-rank, sparsification]
lean:
statement_sha: d882f358414c2097
---

## Statement

Let $V_1,\dots,V_r$ be subspaces of a finite-dimensional Hilbert space, $\psi$ a vector, $\eta_{ij}=\|P_{V_i}P_{V_j}\|$ for $i\ne j$, and $M$ the real symmetric $r\times r$ matrix with $M_{ii}=1$ and $M_{ij}=-\eta_{ij}$. If $\lambda=\lambda_{\min}(M)>0$, then the sum $V_1+\dots+V_r$ is direct and every subspace $W\subseteq V_1+\dots+V_r$ has
$$\|P_W\psi\|^2\ \le\ \frac1\lambda\sum_{j=1}^r\|P_{V_j}\psi\|^2 .$$
Moreover $\lambda\ge1-\max_i\sum_{j\ne i}\eta_{ij}$, and $\lambda$ does not increase when the $\eta_{ij}$ are replaced by larger numbers.

## Description

NORM-BASED. For $x=\sum_jx_j$, $x_j\in V_j$: $\|x\|^2\ge y^{\mathsf T}My\ge\lambda\|y\|^2$ with $y_j=\|x_j\|$, and $|\langle x|\psi\rangle|\le\sum_jy_j\|P_{V_j}\psi\|$; Cauchy-Schwarz. Gershgorin and Perron-Frobenius for the last sentence. The general tool behind [[S42862]]; with $\psi=T^{\otimes n}$ and stabilizer pieces it turns SA_T ([[S41673]]) into a local question. Proof: `attacks/auto-S41673-far-clusters/README.md#01-far-clusters`, Section 1.

## Evidence

Proof file, Theorem A.

## History

- 2026-12-02 created by agent D (claim PR #85, ids S42860-S42899).
- 2026-12-02 refereed Correct (`attacks/auto-S41673-far-clusters/referees.md#02-referee-s42860-s42863`); the referee calls it a standard near-orthogonality estimate and notes that "replaced by larger numbers" means a symmetric replacement.
