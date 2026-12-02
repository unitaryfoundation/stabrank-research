---
id: S42098
aliases: [S42098]
kind: conjecture
title: Conj ZSP - the affine cost of a postselected-Clifford image of a product of fused T states Psi_n1 x ... x Psi_nm is at most the largest number of disjoint index sets with a vanishing signed sum of the n_j
status: stated
priority: normal
date: 2026-12-02
round: attacks/auto-S42094-half-pairing
uses: [S42260]
related: [S42094, S42095, S42097, S42096, S42261]
proofs: []
referees: []
tags: [T-count, T-state, barrier, conjecture]
statement_sha: 177d32e60c3efe72
---

## Statement

Let $\omega=e^{i\pi/4}$ and, for an integer $n\ge1$, $\Psi_n=(1+\omega)^n|{+}\rangle+(1-\omega)^n|{-}\rangle$. For $\mathbf n=(n_1,\dots,n_m)\in\mathbb Z_{\ge1}^m$ let $\pi(\mathbf n)$ be the largest number of pairwise disjoint nonempty sets $S\subseteq\{1,\dots,m\}$, each admitting signs $\varepsilon_j\in\{\pm1\}$ with $\sum_{j\in S}\varepsilon_jn_j=0$. For a vector $\psi\ne0$ on $s$ qubits that is a postselected-Clifford image of $\Psi_{n_1}\otimes\dots\otimes\Psi_{n_m}$ (as in [[S42260]], with this product in place of $|T\rangle^{\otimes k}$), let $P$ be the affine hull of $\mathrm{supp}\,\psi\subseteq\mathbb F_2^s$. Conjecture: for every $g\in\mathrm{supp}\,\psi$ there is an affine subspace $B$ with $g\in B\subseteq\mathrm{supp}\,\psi$ and $\dim P-\dim B\le\pi(\mathbf n)$.

## Description

$\Psi_1$ is $|T\rangle$ up to a scalar. $\Psi_n$ is what $n$ $T$ states fuse to under the projections $(I\pm X\otimes X)/2$, since amplitudes multiply in the $\pm$ basis. A fusion with opposite signs gives $\Psi_{|n-n'|}$, and $\Psi_0$ is a stabilizer state. So $\pi(\mathbf n)$ counts how many independent stabilizer "checks" the factors can be fused into. The conjecture says no image has a larger affine cost.

Since $\pi(1^k)\le\lfloor k/2\rfloor$, ZSP implies [[S42094]] (HALF); this is the reduction [[S42099]]. ZSP is the natural class for a proof of HALF by pairing $T$ states, because fusing two factors keeps the product inside the class. Checked by exact computation for $m=3$ with $n_j\le9$, for $m\le5$ with $n_j\le5$, and for $n_j\in\{1,2\}$ with $m\le6$ ([[S42100]]). In every computed case the upper bound found equals $\pi(\mathbf n)$, including multisets with $\pi=0$ such as $(1,2,4)$, whose images have full support.

Zeros of images are not formal identities in $\tan(\pi/8)$ (`attacks/auto-S42094-half-pairing/README.md#05-h-frame`), so a proof must use the arithmetic of $\mathbb Z[\omega]$.

## Evidence

`attacks/auto-S42094-half-pairing/README.md` (sections 04 to 06).

## History

- 2026-12-02 Stated by agent B (round `attacks/auto-S42094-half-pairing`, pull request 96).
