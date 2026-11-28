---
id: S41823
aliases: [S41823]
kind: theorem
title: General-R logarithmic Ramond Hankel-Cholesky tower to 1/4 and universal multi-way C-splitting collapse
status: refereed
date: 2026-11-28
round: attacks/round66-exponent-push
uses: [S41801, S41805, S41806, S41821]
related: [S41810, S41822]
proofs: [attacks/round66-exponent-push/23-boosting-ramond-crossing-numerator-and-tetrahedral-T4.md, attacks/round66-exponent-push/verify_line23.py]
referees: [attacks/round66-exponent-push/32-referee2-line19-records-and-line21-23-binary-dicke.md]
tags: [free-fermion, crossing, spectral-point, barrier, exponent, round66]
statement_sha: 126c7ee08719cbec
---

## Statement

1. **General-$R$ logarithmic Ramond Hankel–Cholesky collapse tower:** Lifting the Ramond zero-mode crossing [[S41821]] to external modes $0\le i\le R$ via logarithmic derivative fields (while keeping $B = \mathcal H_0$ in the pure Ramond ground space with $0$ $T$-gates) obeys the exact bivariate Hankel–Cholesky factorization
$$
G^{(1)}_{\log}(x) \;=\; L_{\log}(x)\,\mathrm{diag}\!\left(\frac{x^{k+1}}{(1-x)^{2k+1}}\right) L_{\log}(x)^T,
$$
reducing every level $R\ge 0$ by a 0-$T$ pure Clifford circuit to multinomial Dicke states $|\mathcal D^K_{\mathbf h^*}\rangle$. Exact rational certificates establish the strictly rising spectral-gap tower per $N=K/2$:
$$
\frac{\Delta_0}{N} \ge 0.088394, \quad \frac{\Delta_1}{N} \ge 0.1317304, \quad \frac{\Delta_2}{N} \ge 0.155875, \quad \frac{\Delta_3}{N} \ge 0.171333, \quad \frac{\Delta_5}{N} \ge 0.1901560,
$$
converging to the exact $R\to\infty$ limit $\lim_{R\to\infty} \Delta_R/N = 1/4 = 0.25$ ($100\%$ of the $(M,1,M)$ Weber–BFG ceiling). Moreover, for unconstrained $A$, the single-Dicke gap obeys the exact $\frac{R+1}{R+2}$ saturation barrier, making $R=0$ ([[S41822]]) uniquely optimal among unconstrained-$A$ single-Dicke witnesses.
2. **Universal multi-way $C$-splitting collapse:** In every Euclidean space $\mathbb R^d$ ($d\ge 2$), splitting the intermediate register $C=(C_1,\ldots,C_m)$ of any 2-copy crossing tensor across $m\ge 2$ distinct sites never increases the Euclidean spectral-over-stabilizer gap beyond 3-party planar transport.

## Description

Establishes both the full asymptotic power and the exact geometric limits of multi-mode Ramond free-fermion crossings. Part 1 shows that keeping the Ramond ground register $B$ completely free ($0$ $T$-gates) still reaches $100\%$ of the Weber–BFG ceiling ($0.25 N$, $+182.8\%$ above $R=0$'s $0.08839 N$) via an exact Hankel–Cholesky collapse to multinomial Dicke states, while simultaneously proving that unconstrained-$A$ single-Dicke decoupling peaks uniquely at $R=0$ ([[S41822]]). Part 2 closes the natural 4-party attempt to split $C=(C_1,C_2)$ (separating the EPR partner of $B$ from the Dicke indicator $S$) into a 3D tetrahedron/pyramid in $\mathbb R^d$.

## Evidence

Proved in `attacks/round66-exponent-push/23-boosting-ramond-crossing-numerator-and-tetrahedral-T4.md` (Theorems 2.1–2.2, 4.1, and 5.1) and certified by exact `Fraction` arithmetic in `attacks/round66-exponent-push/verify_line23.py` (Certs 1–5, all 6 suites PASS in 2s, 0.04 GiB RSS). Independently audited PASS (Hankel–Cholesky re-proved via bivariate generating functions and checked through $R=5, \deg 20$; Certs 1–5 confirmed strictly truncated; Theorem 4.1 verified airtight) in `attacks/round66-exponent-push/32-referee2-line19-records-and-line21-23-binary-dicke.md`.

## History

- 2026-11-28 Adopted refereed Round 66 general-$R$ Ramond Hankel–Cholesky collapse tower and universal multi-way $C$-splitting collapse theorem.
