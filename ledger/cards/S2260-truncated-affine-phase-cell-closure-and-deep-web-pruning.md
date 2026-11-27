---
id: S2260
aliases: [S2260]
kind: theorem
title: "truncated affine-phase-cell closure V_mu^acell(W) and deep-web pruning up to mu = 7"
status: refereed
priority: archived
date: 2026-10-14
round: attacks/round30-structure
uses: [S0100, S0101, S0420, S0425, S0544, S0710, S0741, S0820, S0821, S2100, S2101, S2103, S2162, S2163, S4240, S4241]
assumes: []
concludes: []
related: [S1722, S1723, S1902, S1908, S1922, S1925, S2104, S2144, S2145, S2261, S2262, S2263]
proofs: [attacks/round30-structure/30-referee22-acell-pipeline.md]
referees: [attacks/round31-argon/15-referee-round30-waves22-31.md]
superseded_by: 
tags: [lattice, cells, affine-phase-cell, truncation, deep-web, multiplicity, round30]
lean:
statement_sha: 1061ab50383098c7
---

## Statement

Let $t\in R^{2^n}$ ($R=\mathbb Z[i]_{(\varpi)}$, $\varpi=1+i$) be an integral target with decomposition $t=\sum_{l=1}^M b_ls_l$ ($b_l\in\mathbb Q(i)$, $s_l=\tau_l\mathbf 1_{A_l}$ unit-entry stabilizer states with $\tau_l=\kappa_li^{\lambda_l}(-1)^{q_l}$, $\kappa_l\in\mu_4$, $\lambda_l:A_l\to\mathbb F_2$ affine, $q_l:A_l\to\mathbb F_2$ quadratic), deep web $W=\{l\in[M]:v_\varpi(b_l)<0\}$, integer cutoff $\mu\ge0$, $\mathcal I_{\le\mu}(W)=\{T\subseteq W:1\le|T|\le\mu,\ A_T\ne\emptyset\}$, and exceptional locus $H_\mu(W)=\{x\in\mathbb F_2^n:\#\{l\in W:x\in A_l\}>\mu\}$. For each $T\in\mathcal I_{\le\mu}(W)$, let $\Lambda_T=(\lambda_l|_{A_T})_{l\in T}:A_T\to\mathbb F_2^T$ have affine image $\Lambda_T(A_T)$ of dimension $r_\lambda(T)=\mathrm{rank}_{\mathbb F_2}(d\lambda_l|_{A_T})_{l\in T}\le\min(|T|,\dim A_T)\le|T|$, and for $a\in\Lambda_T(A_T)$ let $A_{T,a}=\Lambda_T^{-1}(a)=\{x\in A_T:\lambda_l(x)=a_l\ \forall l\in T\}$. Define
$$B_\mu^{\mathrm{acell}}(W)=\big\{\sigma_{l,T,a}:=(-1)^{q_l}\mathbf 1_{A_{T,a}}:\ T\in\mathcal I_{\le\mu}(W),\ l\in T,\ a\in\Lambda_T(A_T)\big\},$$
$$V_\mu^{\mathrm{acell}}(W)=\mathrm{span}(B\setminus W)+\mathrm{span}\big(B_\mu^{\mathrm{acell}}(W)\big)+\mathrm{span}\big(\Delta(H_\mu(W))\big).$$
Then:
(a) For each $T\in\mathcal I_{\le\mu}(W)$ there are exactly $|\Lambda_T(A_T)|=2^{r_\lambda(T)}\le 2^{|T|}$ nonempty affine-phase sub-cells $A_{T,a}$, $t\in V_\mu^{\mathrm{acell}}(W)$, and
$$\dim V_\mu^{\mathrm{acell}}(W)\ \le\ (M-|W|)+|H_\mu(W)|+\sum_{T\in\mathcal I_{\le\mu}(W)}|T|\,2^{r_\lambda(T)}\ \le\ (M-|W|)+|H_\mu(W)|+\sum_{j=1}^\mu j2^j\binom{|W|}j,$$
which is completely independent of $n$.
(b) $\varpi^{e_\mu^{\mathrm{acell}}(W)}t\in L_S(V_\mu^{\mathrm{acell}}(W))$, where $e_\mu^{\mathrm{acell}}(W)\le\bar e_{\mathrm{acell}}(\mu)$ satisfies:
- for all $\mu\le 6$ (unconditionally for any $H_\mu(W)$, even in $L_{B\setminus W}+L_{B_\mu^{\mathrm{acell}}(W)}+L_{\Delta(H_\mu(W))}$): $\bar e_{\mathrm{acell}}(\mu)\le s_{\mathbb R}(\mu)\le 2\lceil\log_2\mu\rceil$ (specifically $\bar e_{\mathrm{acell}}(\mu)=0,2,2,4,4,6$ for $\mu=1,2,3,4,5,6$, and $\bar e_{\mathrm{acell}}(6)=4<2\log_2 6$ in $L_S(V_6^{\mathrm{acell}}(W))$ whenever $|T|=6$ phase-cells satisfy $A_{T,a}\cap H_6(W)=\emptyset$);
- for $\mu=7$: $\bar e_{\mathrm{acell}}(7)=6=2\lceil\log_2 7\rceil$ whenever every $|T|=7$ phase-cell satisfies $A_{T,a}\cap H_7(W)=\emptyset$ (in particular when $H_7(W)=\emptyset$), and $\bar e_{\mathrm{acell}}(7)\le s_{\mathbb R}(7)=8$ unconditionally for arbitrary $H_7(W)$;
- for all $\mu\ge 8$: $\bar e_{\mathrm{acell}}(\mu)\le s_{\mathbb R}(\mu)\le 2\lfloor\frac\mu2\log_2\mu\rfloor-2(\mu-2)$.
(c) On the ordinary $\mu$-truncated cell closure $V_\mu^{\mathrm{cell}}(W)$ of [[S2102]] (dimension $\le(M-|W|)+|H_\mu(W)|+\mu\sum_{j=1}^\mu\binom{|W|}j$), [[S2161]] and [[S2162]] improve $\bar e(\mu)$ (when $|T|=\mu$ cells satisfy $A_T\cap H_\mu(W)=\emptyset$) at $\mu=5$ to $\bar e(5)=5<6=2\lceil\log_2 5\rceil$ in $L_S$ (and $\le 6$ in $L_B$), and at real $\mu=7$ to $\bar e_{\mathbb R}(7)=6=2\lceil\log_2 7\rceil$.

## Description

Unifies Route 22's truncated cell closure ([[S2102]], [[S2103]]) with Route 25's functorial Moebius decoupling on $V^{\mathrm{acell}}$ ([[S2163]]) and the exact single-flat resolutions at $M=5,6,7$ ([[S2161]], [[S2162]]). On each nonempty intersection flat $A_T$, the affine imaginary exponents $(\lambda_l|_{A_T})_{l\in T}$ define an affine map $\Lambda_T:A_T\to\mathbb F_2^T$ whose image is an affine subspace of dimension $r_\lambda(T)\le\min(|T|,\dim A_T)$, partitioning $A_T$ into exactly $2^{r_\lambda(T)}\le 2^{|T|}$ subflats $A_{T,a}$. Truncating the functorial Boolean Moebius inversion of [[S2163]] at $|T|\le\mu$ on the deep web $W$ is exact at every point $x\notin H_\mu(W)$ (where $|T_W(x)|\le\mu$, so every nonempty $T\subseteq T_W(x)$ belongs to $\mathcal I_{\le\mu}(W)$) and absorbs the integral discrepancy on $H_\mu(W)$ into $\Delta(H_\mu(W))$. This strips all $\mathbb Z_4$-linear phases at $n$-free cost $\sum_{j=1}^\mu j2^j\binom{|W|}j$, extending the $2\lceil\log_2\mu\rceil$ relative-exponent ceiling to all $\mu\le 7$ for arbitrary $\mu_4$ phases and halving the Smith ceiling from $s(\mu)$ to $s_{\mathbb R}(\mu)$ for all $\mu\ge 8$.

## Evidence

Proved in `attacks/round30-structure/30-referee22-acell-pipeline.md` Section 2 (Lemma 2.1, Theorem 2.2).

## History

- 2026-10-14 created in round 30 by agent 4 (route 30).
- 2026-10-31 (c) uses the dimension of $V_\mu^{\rm cell}(W)$ and the first display of S2161 only, both kept; attacks/round36-referee/Y8-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
