---
id: S41322
aliases: [S41322]
kind: theorem
title: Fourier-sparse quadratic-phase point-rank reduction, exact Z_4 Fourier sparsity 2^(rank M_Q), sharp M=2 bound 4s^3 + s > 2^w, and general-M merging bound (corrects S41206)
status: proved
priority: archived
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S0039, S3741, S40921]
assumes: []
concludes: []
related: [S4394, S40926, S41206, S41208]
proofs: [attacks/round62-dicke-beyond-32-25/21-attacking-MVPR-exact-and-approx.md, attacks/round62-dicke-beyond-32-25/24-referee-21.md]
referees: []
superseded_by:
tags: [point-rank, quadratic-phases, Fourier, AND, lower-bound, non-NORM-BASED, round62]
lean:
statement_sha: 1f72ae35f95f9677
---

## Statement

- (a) (Low-Schmidt-rank `MVPR` reduction.) Suppose $|0^w\rangle_F\otimes|\Psi\rangle_R=\sum_{j=1}^r a_j|s_j\rangle+\sum_{t\in S_F}c_t|t\rangle$ on $F\cup R$ ($|S_F|=M$) satisfies $R_{\mathrm{mid}}:=\sum_{j=1}^r\mathrm{SR}_{F|R}(s_j)<\chi(\Psi)$ and every $t\in S_F$ has full support on $F\times R$. Then there exist $\mathbb Z_4$-quadratic forms $q_1,\dots,q_M$ on $\mathbb F_2^w$ and functions $f_1,\dots,f_M:\mathbb F_2^w\to\mathbb C$ with Fourier sparsity $|\mathrm{supp}(\hat f_t)|\le\min(R_{\mathrm{mid}}+1,\mathrm{SR}_{F|R}(t))$ such that $\delta_{0^w}(x)=\sum_{t=1}^M i^{q_t(x)}f_t(x)$ for all $x\in\mathbb F_2^w$.
- (b) (Exact $\mathbb Z_4$-quadratic Fourier sparsity and sharp $M=2$ bound.) Every $\mathbb Z_4$-quadratic form $Q(x)=c_0+\ell\cdot x+2\sum_{a<b}Q_{ab}x_ax_b+2\sum_a L_ax_a\pmod 4$ on $\mathbb F_2^w$ with symmetric binary matrix $M_Q\in\mathbb F_2^{w\times w}$ ($(M_Q)_{aa}=\ell_a$, $(M_Q)_{ab}=Q_{ab}$ for $a\ne b$) and rank $r:=\mathrm{rank}_{\mathbb F_2}(M_Q)$ obeys $|\widehat{i^Q}(u)|^2\in\{0,2^{-r}\}$ for all $u\in\mathbb F_2^w$ and $|\mathrm{supp}(\widehat{i^Q})|=2^r$. Consequently, for all integers $w\ge 1,s\ge 1$, if $\delta_{0^w}(x)=i^{q_1(x)}f_1(x)+i^{q_2(x)}f_2(x)$ with $|\mathrm{supp}(\hat f_1)|,|\mathrm{supp}(\hat f_2)|\le s$, then
  $$4s^3+s\ >\ 2^w\qquad\text{(hence }s>\tfrac12\,2^{w/3}\text{)},$$
  tight to within $1$ at $w=2,s=1$ ($2\delta_{00}=1+(-1)^{x_1+x_2+x_1x_2}$).
- (c) (General-$M$ recursive quadratic-form merging bound.) For all integers $M\ge 1,w\ge 1,s\ge 1$, if $\delta_{0^w}(x)=\sum_{t=1}^M i^{q_t(x)}f_t(x)$ with $\mathbb Z_4$-quadratic forms $q_t$ and $|\mathrm{supp}(\hat f_t)|\le s$, then
  $$(2Ms)^{3^{M-1}}\ \ge\ 2^w,$$
  so $M\ge 1+\log_3\!\left(\frac{w}{\log_2(2Ms)}\right)$ (well-defined for all $M,w,s\ge 1$, ruling out $M=O(1)$ for every $s=\mathrm{poly}(w)$).

## Description

Corrected and strengthened replacement for [[S41206]]. Clauses (a) and (b) are sound verbatim. Fixes a boundary bug caught by Referee 24 in [[S41206]](c): asserting $(2Ms)^{3^{M-1}}\ge 2^{w-1}$ followed by $M\ge 1+\log_3\!\left(\frac{w-1}{\log_2(2Ms)}\right)$ for all $w\ge 1$ hits $\log_3(0)$ (undefined) at $w=1$. The identical three-line induction already proves the strictly stronger bound $(2Ms)^{3^{M-1}}\ge 2^w$ (base $M=1$: $2s\ge 2^{w+1}>2^w$; almost-orthogonal case: $(2Ms)^{3^{M-1}}\ge 2Ms\ge 2^w$; merging step: $2^w\le(2(M-1)s')^{3^{M-2}}<(2Ms)^{3^{M-1}}$), giving $M\ge 1+\log_3\!\left(\frac{w}{\log_2(2Ms)}\right)$, which is strictly sharper and well-defined at every $M,w,s\ge 1$. Purely elementary and non-NORM-BASED.

## Evidence

- `attacks/round62-dicke-beyond-32-25/21-attacking-MVPR-exact-and-approx.md`, Section 1.6 (Theorem 1.7).
- `attacks/round62-dicke-beyond-32-25/24-referee-21.md`, Section 2.7.

## History

- 2026-11-25 created in round 62 by referee 24 as corrected and strengthened replacement for S41206.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
