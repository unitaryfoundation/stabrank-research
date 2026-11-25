---
id: S40405
aliases: [S40405]
kind: lemma
title: random stabilizer contraction preserves block X-codimension up to O(sqrt log) via symplectic Lagrangian formula and Clifford 2-design
status: deprecated
priority: normal
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001]
assumes: []
concludes: []
related: [S37745, S40406, S40407]
proofs: [attacks/round62-dicke-beyond-32-25/01-signfree-directional-closure.md]
referees: []
superseded_by: S40603
tags: [Lagrangian, symplectic, Clifford, 2-design, contraction, directional]
lean:
statement_sha: 7e879ae5dbe227bd
---

## Statement

(a) Let $g$ be a stabilizer state on disjoint qubit sets $E,R$ ($|E|=D_E$, $|R|=r\ge0$) with Lagrangian $L_g\le\mathbb F_2^{2D_E}\times\mathbb F_2^{2r}$, and $|\varphi\rangle$ a stabilizer state on $R$ with Lagrangian $L_\varphi\le\mathbb F_2^{2r}$ such that $h=\langle\varphi|_Rg\ne0$. Then $h$ is a stabilizer state on $E$ with $L_h=\{P_E\in\mathbb F_2^{2D_E}:\exists Q_R\in L_\varphi,\,(P_E,Q_R)\in L_g\}$, the subspace $W_g=\{Q_R\in\mathbb F_2^{2r}:\exists P_E\in\mathcal X_E,\,(P_E,Q_R)\in L_g\}$ is isotropic in $\mathbb F_2^{2r}$, and with $U_g=\{Q_R:(0,Q_R)\in L_g\}$,
$$\dim(L_h\cap\mathcal X_E)=\dim\big(L_g\cap(\mathcal X_E\times\{0\})\big)+\dim(W_g\cap L_\varphi)-\dim(U_g\cap L_\varphi).$$
(b) For a uniformly random normalized $r$-qubit stabilizer state $|\varphi\rangle$ (modulo global phase): (1) $\Pr_\varphi[\langle\varphi|v_0\rangle\ne0]\ge\frac{2^r+1}{2\cdot2^r}>\frac12$ for every nonzero $v_0\in\mathbb C^{2^r}$; (2) $\Pr_\varphi[\dim(W\cap L_\varphi)\ge t]\le 2^{-\binom t2}$ for every isotropic subspace $W\le\mathbb F_2^{2r}$ and every integer $t\ge1$.

## Description

Pure symplectic/2-design engine that kills the locally-linear obstruction of [[S37745]]. Contracting $R$ with a random stabilizer state $|\varphi\rangle$ preserves nonzeroness of any target vector $v_0$ on $R$ with probability $>1/2$ (by a self-contained 8-line Clifford 2-design + Paley–Zygmund proof), while raising $\dim(L_g\cap(\mathcal X_E\times\{0\}))$ by at most $\dim(W_g\cap L_\varphi)$, which stays below $\lceil\sqrt{2\log_2(4N)}\rceil+1$ simultaneously for $N$ stabilizer states with probability $\ge 3/4$ (counting flags of Lagrangians $|\mathcal L(r)|=\prod_{j=1}^r(2^j+1)$ and union-bounding over $t$-subspaces of the isotropic space $W_g$).

## Evidence

`attacks/round62-dicke-beyond-32-25/01-signfree-directional-closure.md`, Section 1.5 (Lemma 1.6).

## History

- 2026-11-25 created in round 62 by line 01.
