---
id: S41206
aliases: [S41206]
kind: theorem
title: Fourier-sparse quadratic-phase point-rank reduction, exact Z_4 Fourier sparsity 2^(rank M_Q), sharp M=2 bound 4s^3 + s > 2^w, and general-M merging bound
status: deprecated
priority: high
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S0039, S3741, S40921]
assumes: []
concludes: []
related: [S4394, S40926, S41208]
proofs: [attacks/round62-dicke-beyond-32-25/21-attacking-MVPR-exact-and-approx.md]
referees: []
superseded_by: S41322
tags: [point-rank, quadratic-phases, Fourier, AND, lower-bound, non-norm-based, round62]
lean:
statement_sha: 7e3849f88518910e
---

## Statement

- (a) (Low-Schmidt-rank `MVPR` reduction.) Suppose $|0^w\rangle_F\otimes|\Psi\rangle_R=\sum_{j=1}^r a_j|s_j\rangle+\sum_{t\in S_F}c_t|t\rangle$ on $F\cup R$ ($|S_F|=M$) satisfies $R_{\mathrm{mid}}:=\sum_{j=1}^r\mathrm{SR}_{F|R}(s_j)<\chi(\Psi)$ and every $t\in S_F$ has full support on $F\times R$. Then there exist $\mathbb Z_4$-quadratic forms $q_1,\dots,q_M$ on $\mathbb F_2^w$ and functions $f_1,\dots,f_M:\mathbb F_2^w\to\mathbb C$ with Fourier sparsity $|\mathrm{supp}(\hat f_t)|\le\min(R_{\mathrm{mid}}+1,\mathrm{SR}_{F|R}(t))$ such that $\delta_{0^w}(x)=\sum_{t=1}^M i^{q_t(x)}f_t(x)$ for all $x\in\mathbb F_2^w$.
- (b) (Exact $\mathbb Z_4$-quadratic Fourier sparsity and sharp $M=2$ bound.) Every $\mathbb Z_4$-quadratic form $Q(x)=c_0+\ell\cdot x+2\sum_{a<b}Q_{ab}x_ax_b+2\sum_a L_ax_a\pmod 4$ on $\mathbb F_2^w$ with symmetric binary matrix $M_Q\in\mathbb F_2^{w\times w}$ ($(M_Q)_{aa}=\ell_a$, $(M_Q)_{ab}=Q_{ab}$ for $a\ne b$) and rank $r:=\mathrm{rank}_{\mathbb F_2}(M_Q)$ obeys $|\widehat{i^Q}(u)|^2\in\{0,2^{-r}\}$ for all $u\in\mathbb F_2^w$ and $|\mathrm{supp}(\widehat{i^Q})|=2^r$. Consequently, for all integers $w\ge 1,s\ge 1$, if $\delta_{0^w}(x)=i^{q_1(x)}f_1(x)+i^{q_2(x)}f_2(x)$ with $|\mathrm{supp}(\hat f_1)|,|\mathrm{supp}(\hat f_2)|\le s$, then
  $$4s^3+s\ >\ 2^w\qquad\text{(hence }s>\tfrac12\,2^{w/3}\text{)},$$
  tight to within $1$ at $w=2,s=1$ ($2\delta_{00}=1+(-1)^{x_1+x_2+x_1x_2}$).
- (c) (General-$M$ recursive quadratic-form merging bound.) For all integers $M\ge 1,w\ge 1,s\ge 1$, if $\delta_{0^w}(x)=\sum_{t=1}^M i^{q_t(x)}f_t(x)$ with $\mathbb Z_4$-quadratic forms $q_t$ and $|\mathrm{supp}(\hat f_t)|\le s$, then
  $$(2Ms)^{3^{M-1}}\ \ge\ 2^{w-1},$$
  so $M\ge 1+\log_3\!\left(\frac{w-1}{\log_2(2Ms)}\right)$ (ruling out $M=O(1)$ for every $s=\mathrm{poly}(w)$).

## Description

Purely elementary, non-NORM-BASED harmonic-analysis reduction and lower bounds for the low-Schmidt-rank middle-shell case of `MVPR`. In [[S40921]](c), expanding each $y$-column basis of $H=\sum_{t\in S_F}c_t t$ treated the $\le R_{\mathrm{mid}}+1$ slices $t(\cdot,y_\ell)$ as independent stabilizer states, losing a factor $R_{\mathrm{mid}}+1$. Clause (a) observes that all slices of a single $t\in S_F$ share ONE quadratic form $q_t(x)$ modulated by an $(R_{\mathrm{mid}}+1)$-Fourier-sparse function $f_t(x)$.

Clauses (b) and (c) prove the exact $\mathbb Z_4$-quadratic phase Fourier-sparsity identity $|\mathrm{supp}(\widehat{i^Q})|=2^{\mathrm{rank}_{\mathbb F_2}(M_Q)}$ (showing diagonal $S$-gates contribute diagonal $1$'s to $M_Q$, and $h\mapsto i^{\ell\cdot h+2q(h)}$ is a real character on $\ker(M_Q)$), then combine Frobenius overlap $\|P_{V_a}P_{V_b}\|_{\mathrm{op}}\le s\,2^{-r_{ab}/2}$ with almost-orthogonal norm control at $x=0^w$ and pairwise form merging $i^{q_a}f_a+i^{q_b}f_b=i^{q_a}(f_a+i^{q_b-q_a}f_b)$ ($s'\le s+2^{r_{ab}}s\le 4M^2 s^3$, $2(M-1)s'<(2Ms)^3$) to establish both the sharp exponential $M=2$ bound $4s^3+s>2^w$ and the general-$M$ recursive bound $(2Ms)^{3^{M-1}}\ge 2^{w-1}$.

## Evidence

- `attacks/round62-dicke-beyond-32-25/21-attacking-MVPR-exact-and-approx.md`, Section 1.6 (Theorem 1.7).

## History

- 2026-11-25 created in round 62 by line 21 (wave 4).
