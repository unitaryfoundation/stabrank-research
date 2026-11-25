---
id: S40921
aliases: [S40921]
kind: theorem
title: pure-R twist-free frame averaging, full-support-preserving Schmidt expansion, and low-Schmidt-rank middle-shell point-rank bound (NORM-BASED in d)
status: refereed
priority: high
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S2306, S2321, S39561, S39720, S40484]
assumes: []
concludes: []
related: [S33590, S40680, S40681, S40920, S40922, S40923]
proofs: [attacks/round62-dicke-beyond-32-25/14-entangled-shell-E-infinity.md]
referees: [attacks/round62-dicke-beyond-32-25/18-referee-14.md]
superseded_by:
tags: [frame-averaging, Schmidt-rank, point-rank, support-dimension, entangled-terms, NORM-BASED, round62]
lean:
statement_sha: 904d5ff3579131dd
---

## Statement

Let $F,R$ be disjoint finite qubit sets ($|F|=w\ge 1$, $|R|=n_R\ge 0$). For a stabilizer state $s$ on $F\cup R$, let $\mathrm{SR}_{F|R}(s):=\mathrm{rank}(\mathrm{Tr}_R(|s\rangle\langle s|))$ be its Schmidt rank across $F\mid R$ and $c(s):=\mathrm{codim}_{\mathbb F_2^{w+n_R}}(\mathrm{supp}\,s)$ its total support codimension.
- (a) (Pure-$R$ twist-free frame averaging, non-NORM-BASED.) For any stabilizer state $s$ on $F\cup R$ with $e:=\mathrm{codim}_F(\pi_F(\mathrm{supp}\,s))$, letting $B_{RR}$ be a uniformly random symmetric $n_R\times n_R$ binary matrix on $R$ alone and $U_{B_{RR}}:=I_F\otimes H_R D_{B_{RR}}$,
  $$\mathbb E_{B_{RR}}\big[2^{c(U_{B_{RR}}s)}\big]\ =\ 2^{e+1}-2^{c(s)-n_R}\ <\ 2^{e+1}.$$
  Moreover $U_{B_{RR}}$ acts unitarily on $R$ alone, preserving $\pi_F(\mathrm{supp}\,s)$, $\mathrm{SR}_{F|R}(s)$, and the $F$-column space of every linear combination identically.
- (b) (Full-support-preserving Schmidt expansion, non-NORM-BASED.) Every normalized stabilizer state $t$ on $F\cup R$ with $\mathrm{SR}_{F|R}(t)=2^\rho$ ($\rho\ge 0$) admits an expansion $t=2^{-\rho/2}\sum_{b\in\mathbb F_2^\rho}|\lambda_b\rangle_F\otimes|\hat\mu_b\rangle_R$ where $\{|\hat\mu_b\rangle_R\}_{b\in\mathbb F_2^\rho}$ are pairwise orthogonal normalized stabilizer states on $R$ and every $|\lambda_b\rangle_F$ is a normalized stabilizer state on $F$ with exact computational support $\mathrm{supp}(|\lambda_b\rangle_F)=\pi_F(\mathrm{supp}\,t)$.
- (c) (Low-Schmidt-rank middle-shell point-rank bound, non-NORM-BASED.) Suppose $\delta_{0^w}\otimes\Psi=\sum_{j=1}^r a_j s_j+\sum_{t\in S_F}c_t\,t$ on $F\cup R$ with $R_{\mathrm{mid}}:=\sum_{j=1}^r\mathrm{SR}_{F|R}(s_j)<\chi(\Psi)$ and $\dim\pi_F(\mathrm{supp}\,t)\ge d$ for every $t\in S_F$ ($1\le d\le w$, $M:=|S_F|$). Then $M\ge 1$, and whenever $d>\lfloor\log_2 M\rfloor+1$,
  $$\sum_{t\in S_F}\min\big(R_{\mathrm{mid}}+1,\ \mathrm{SR}_{F|R}(t)\big)\ \ge\ E'\big(w,\,w-d+\lfloor\log_2 M\rfloor+1\big)\ \ge\ E_\infty\big(d-\lfloor\log_2 M\rfloor-1\big).$$
- (d) (Unconditional quadratic corollary, NORM-BASED.) Under the hypotheses of (c), for every $1\le d\le w$,
  $$\sum_{t\in S_F}\min\big(R_{\mathrm{mid}}+1,\ \mathrm{SR}_{F|R}(t)\big)\ \ge\ \frac{d^2}{128\log_2(2d)}.$$

## Description

Rigorous replacement for the non-stabilizer contraction sketch in `11-referee-08.md` §3(1) (applying a non-stabilizer linear functional $\varphi$ on $R$ to annihilate $M_{r^*}$ destroys stabilizer structure of entangled fat terms $t\in S_F$, preventing direct invocation of [[S39720]]).

Key mechanisms:
- (a) In Step 3 of [[S39720]], an element $X^a Z^z\in G_s$ becomes $Z$-type under $H_R D_B$ iff $a\subseteq R$ and $(z+Ba)_R=0$, which depends ONLY on the block $B_{RR}$! Thus the pure-$R$ Clifford $I_F\otimes H_R D_{B_{RR}}$ achieves the identical expectation bound while leaving the $F$-column space $\mathrm{col}(H)$ completely unchanged.
- (b) Constructing commuting logical-$X$ operators $\bar X_1,\dots,\bar X_\rho$ on the $R$-marginal stabilizer code $\mathcal C_t^R$ (by multiplying the $R$-parts of coset-shift stabilizers by dual $Z$-logicals $g_\ell\in G_0$) gives an orthonormal stabilizer basis $\{|\hat\mu_b\rangle_R\}$ of $\mathcal C_t^R$ having uniform overlap $2^{-\rho/2}$ with every coset state $|\mu_a\rangle_R$, so each contracted $F$-state $|\lambda_b\rangle_F$ covers the full disjoint union $\pi_F(\mathrm{supp}\,t)$ with zero dimension loss.
- (c) Because $H=\sum_{t\in S_F}c_t\,t$ has $\mathrm{rank}(H)\le R_{\mathrm{mid}}+1$ and $|0^w\rangle_F\in\mathrm{col}(H)=\mathrm{col}(U_{B_{RR}}H)$, $|0^w\rangle_F$ is a combination of at most $R_{\mathrm{mid}}+1$ computational $y$-slices of $U_{B_{RR}}H$. Each $t\in S_F$ contributes at most $R_{\mathrm{mid}}+1$ slices of codimension $\le t_0=w-d+\lfloor\log_2 M\rfloor+1$, AND at most $\mathrm{SR}_{F|R}(t)$ states $|\lambda_{t,b}\rangle_F$ of codimension $\le w-d\le t_0$ via (b); applying [[S39561]] gives (c), and [[S40484]](b) gives (d) (NORM-BASED).

## Evidence

- `attacks/round62-dicke-beyond-32-25/14-entangled-shell-E-infinity.md`, Section 1.2 (Theorem 1.2).

## History

- 2026-11-25 created in round 62 by line 14 (wave 3).
