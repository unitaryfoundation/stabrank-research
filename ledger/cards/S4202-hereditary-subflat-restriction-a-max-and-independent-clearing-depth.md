---
id: S4202
aliases: [S4202]
kind: theorem
title: Hereditary subflat restriction of a full-support reduction - a_max bound on every subflat, clearing depth when the terms are independent
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round36-referee
uses: [S0100, S0101, S0420, S4260]
assumes: []
concludes: []
related: [S3512, S2107, S2545, S0001, S0004]
proofs: [attacks/round32-krypton/13-diagonal-clifford-walsh-dicke-attack.md, attacks/round36-referee/referee-N45.md, attacks/round36-referee/Y4-note.md]
referees: [attacks/round36-referee/referee-N49.md]
superseded_by:
tags: [Dicke, stabilizer-rank, full-support, 2-adic, subflat-restriction]
lean:
statement_sha: 92df42d787ec8150
---

## Statement

Let $F_{B,k}=H_u^{\otimes n}D_B\mathbf 1_{\Lambda_k}$ in the notation of [[S2323]], let $M=\chi(D^n_k)$, and let $F_{B,k}=\sum_{j=1}^{M'}\tilde c_j\hat\tau_j$ with $\tilde c_j\in\mathbb Q(i)$ and $M'\le2M-1$ be a Simultaneous Full-Support Reduction on $\mathbb F_2^n$, where each $\hat\tau_j=i^{\phi_j}$ is an unnormalized full-support quadratic-phase state on $\mathbb F_2^n$ with bilinear form $M^{(j)}\in\mathrm{Sym}_n(\mathbb F_2)$. Let $W=z_0+\mathrm{col}(G)\subseteq\mathbb F_2^n$ be any $d$-dimensional affine subspace ($0\le d\le n$, $G\in\mathbb F_2^{n\times d}$ of rank $d$), parameterized by $u\in\mathbb F_2^d$ via $z(u)=z_0\oplus Gu$. Then:

1. Every restricted state $\hat\tau_{j,W}(u):=\hat\tau_j(z_0\oplus Gu)$ is a single full-support unnormalized quadratic-phase stabilizer state on $\mathbb F_2^d$ ($|\hat\tau_{j,W}(u)|=1$ for all $u$) with bilinear form $M^{(j)}_W=G^TM^{(j)}G\in\mathrm{Sym}_d(\mathbb F_2)$.
2. The restricted relation $F_{B,k}|_W=\sum_j\tilde c_j\hat\tau_{j,W}$ has $L=1$ support flat ($W$ itself) and zero support-codimension disparity. With $V_W=\mathrm{span}\{\hat\tau_{j,W}\}\subseteq\mathbb Q(i)^{2^d}$ and $m=\dim V_W$, one has $F_{B,k}|_W\in L_{V_W}$ and $e^{\min}(V_W,F_{B,k}|_W)\le a_{\max}(V_W)\le m\log_2m\le M'\log_2M'$; and if [[S2107]] holds then $a_{\max}(V_W)\le2\lceil\log_2M'\rceil$.
3. If the $\hat\tau_j$ are linearly independent on $\mathbb F_2^n$, and $\alpha\in\mathbb Q(i)$ has $v_\varpi(\alpha)=-\min_jv_\varpi(\tilde c_j)$, then for every $W$, $\alpha F_{B,k}|_W=\sum_j\beta_j\hat\tau_{j,W}$ with $\beta_j=\alpha\tilde c_j$ and $\min_jv_\varpi(\beta_j)=0$, and $v_\varpi(\alpha)\le M'\log_2M'\le(2M-1)\log_2(2M-1)$.

## Description

Corrected form of [[S3512]] (referee N45: Overclaimed). Clause 1 is unchanged. S3512's clause 2 applied [[S0420]] to the restricted relation on $\mathbb F_2^d$. That step fails: S0420 needs independent phases, and restricted phases can be dependent (at $d=0$ all are constants). Nor does S0420's display bound the coefficients of a fixed basis: it bounds $a_{\max}$, the exponent of $L_V/L_S(V)$.

Two true statements replace it. Clause 2 is what S0420 gives on $\mathbb F_2^d$, for a lattice-maximal basis of $V_W$, which may hold states without full support; no independence is needed. Clause 3 is the clearing depth of the fixed relation, for independent terms on $\mathbb F_2^n$, as [[S2323]](2) supplies; the number $v_\varpi(\alpha)$ is the same for every $W$, since restriction does not change the coefficients. Independence is essential in clause 3: without it, adding a multiple $\varpi^{-N}$ of a dependence among the $\hat\tau_j$ makes the depth arbitrary (example in N45). The S2107 clause is now about $a_{\max}$, which is all S2107 bounds, not about a fixed basis.

Proof of clause 1: route 13 Theorem 5.1, $\psi(u\oplus v)=\psi(u)+\psi(v)-\psi(0)+2u^TG^TM^{(j)}Gv$ for $\psi(u)=\phi_j(z_0\oplus Gu)$. Clauses 2 and 3: `attacks/round36-referee/Y4-note.md`, by [[S0101]], S0420's display and the Smith form over $R$. [[S3513]] uses only clause 1 and the restriction of the level-$n$ relation, with the same coefficients. $M$, undefined in S3512, is the rank as in route 13 and [[S2323]](2).

## Evidence

`attacks/round32-krypton/13-diagonal-clifford-walsh-dicke-attack.md` Section 5.1 (clause 1); `attacks/round36-referee/referee-N45.md`, notes on S3512 (failure of the $\mathbb F_2^d$ step, the repair at level $n$, the example); `attacks/round36-referee/Y4-note.md` (clauses 2 and 3).

## History

- 2026-10-30 created in round 36 by agent Y4 as the corrected form of [[S3512]] (`attacks/round36-referee/Y4-report.md`).
- 2026-10-30 Round 36: corrected form of S3512, proofs in attacks/round36-referee/Y4-note.md; see attacks/round36-referee/Y4-report.md.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N49.md`): Correct. Clause 1 direct. Clause 2: S0100, S0101, S0420, plus the case $m=1$. Clause 3: Smith form over $R$, S0420's display, Hadamard. Independence enters only where stated. |
- 2026-10-31 Notation of S2323 and the independent reduction of clause 2, both in S4260; see attacks/round36-referee/Y10-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
