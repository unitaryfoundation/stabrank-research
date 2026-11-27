---
id: S41580
aliases: [S41580]
kind: lemma
title: one level of distillation error reduction - from v on 15k qubits a vector w on k qubits with chi(w) <= chi(v), the same in-plane coefficients, and off-plane error at most sqrt(56)/n times that of v
status: refereed
priority: high
date: 2026-11-26
round: attacks/round64-spectral-point
uses: [S0001]
related: [S0040, S3601, S41577, S41581]
proofs: [attacks/round64-spectral-point/03-error-reduction-and-approximate-goal.md]
referees: [attacks/round64-spectral-point/30-referee-error-reduction.md]
superseded_by:
tags: [T-state, approximate-rank, distillation, magic-basis, error-reduction, round64]
lean:
statement_sha: 8c1387a87a7eb6ae
---

## Statement

Let $\zeta=e^{i\pi/4}$, $T=(|0\rangle+\zeta|1\rangle)/\sqrt2$, $\tau=(|0\rangle+\zeta^{-1}|1\rangle)/\sqrt2$, and for $S\subseteq[n]$ let $T_S=Z^ST^{\otimes n}$, an orthonormal basis of $(\mathbb C^2)^{\otimes n}$. Let $n=15k$ and let $v=\sum_Se_ST_S$ be a vector on $n$ qubits, with $\vartheta=\big(\sum_{S\ne\emptyset,[n]}|e_S|^2\big)^{1/2}$. Then there are a vector $w$ on $k$ qubits and a sign $\varepsilon\in\{\pm1\}$ such that $\chi(w)\le\chi(v)$ and
$$w=e_\emptyset\,\tau^{\otimes k}+\varepsilon\,e_{[n]}\,(Z\tau)^{\otimes k}+\rho,\qquad\|\rho\|\le\frac{\sqrt{56}}n\,\vartheta .$$
The same holds with $T$ and $\tau$ exchanged.

## Description

The 15-to-1 Reed–Muller distillation code of Bravyi and Kitaev, run as an instrument instead of a postselection. The $T_S$ are the joint eigenvectors of the Clifford involutions $C_j=(X_j+Y_j)/\sqrt2$, so a general vector is $T^{\otimes n}$ with a superposition of $Z$-error patterns $S$.

Proof outline (full proof in the pointer, Sections 1 and 2). For the simplex code $G_0=[15,4,8]$, its dual Hamming code $U=[15,11,3]$ and each of the $2^{10}$ cosets $c$ of $G_0+\langle\mathbf 1\rangle$, the stabilizer map $K_c=\mathrm{Enc}^\dagger\Pi_X\mathrm{Cl}_c^{-1}\Pi_Z^{(c)}$ (a $Z$-syndrome projector, a Clifford correction depending on the syndrome, the $X$-stabilizer projector, decoding) satisfies $K_cT_S=0$ for $S\notin U$ and $K_cT_S=\pm\mathrm{phase}\cdot2^{-5}Z^{|S|}\tau$ for $S\in U$, and $\sum_cK_c^\dagger K_c$ is the projector onto $\mathrm{span}\{T_S:S\in U\}$. On $k$ blocks after a qubit permutation $\pi$, the patterns that survive are those with $\pi(S)\in U^k$; the main term has the same norm in every branch, so averaging over branches gives a branch whose relative error is at most the norm of the surviving off-plane part. A uniform $w$-subset lies in $U^k$ with probability below $56/n^2$ for $1\le w\le n-1$ (complete the last two elements: at most 7 pairs have a prescribed syndrome), so some $\pi$ leaves at most $56\vartheta^2/n^2$.

What is exact: every error pattern detected by the code is annihilated, not damped. What is not reduced: the component along $(ZT)^{\otimes n}=T_{[n]}$, because $Z^{\otimes15}$ is logical; no stabilizer map can separate $T^{\otimes n}$ from this Galois conjugate ([[S3601]]).

A code of distance $d$ would give a factor $O(n^{-(d-1)/2})$. Iterated form and consequences: [[S41581]].

## Evidence

`attacks/round64-spectral-point/03-error-reduction-and-approximate-goal.md`, Lemmas 1.1 and 2.1.

## History

- 2026-11-26 created; found while trying to make the Liu–Zhou bound robust. Novelty against the literature unchecked.
- 2026-11-26 round 64 referee (`attacks/round64-spectral-point/30-referee-error-reduction.md`, claims C1 and C2): Correct. The four identities of the instrument were recomputed, the trace check is $2\cdot2^{10}=2^{11}$, the bound $p_w\le7/\binom{n-w+2}2$ is an equality at $n=15$, $w=3$; $v$ need not be normalised and $e_\emptyset=0$ is harmless. Referee's view from memory: the instrument is the Bravyi-Kitaev analysis in the magic basis, the global $\ell_2$ form with gain $1/n$ per level is probably not in print.
