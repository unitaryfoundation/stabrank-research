---
id: S4543
aliases: [S4543]
kind: proposition
title: Down-sets and restriction-closed complexes of product phases are polynomially conditioned as lists, lambda_min >= s^(-2) on down-sets
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round40-conditioning
uses: [S0001, S3505, S4464]
assumes: []
concludes: []
related: [S4451, S4461, S4462, S4453, S4541]
proofs: [attacks/round40-conditioning/M01-note.md]
referees: [attacks/round40-conditioning/referee-U01.md]
superseded_by:
tags: [gram, conditioning, down-set, tower, full-support, round40]
lean:
statement_sha: dd1f83f663936827
---

## Statement

(1) Let $Y_i$ be blocks, $p_i$ a nonconstant phase on $Y_i$ with mean $m_i$, $\phi_T=\prod_{i\in T}p_i$, $\Delta$ a nonempty down-set in $2^{[m]}$, $s=|\Delta|$. Then the Gram matrix $G$ of $(\phi_T)_{T\in\Delta}$ has
$$\lambda_{\min}(G)\ge\Big(\sum_{U\in\Delta}\prod_{i\in U}\frac{1+|m_i|^2}{1-|m_i|^2}\Big)^{-1}\ge\Big(\sum_{U\in\Delta}3^{|U|}\Big)^{-1}\ge s^{-2}.$$

(2) Let $L_j$ be a list of nonconstant phases on $Y_j$ such that the Gram matrix of $(1,L_j)$ has least eigenvalue at least $\lambda_0>0$. Let $\Delta$ be a finite set of partial words $w$, with support $T(w)$ and $w_j\in L_j$ for $j\in T(w)$, closed under restriction to subsets of the support, $s=|\Delta|$, $\phi_w=\prod_{j\in T(w)}w_j$. Then the $\phi_w$ are linearly independent, and their Gram matrix has
$$\lambda_{\min}\ge s^{-1-\log_2(3/2)-\log_2(1/\lambda_0)}.$$

(3) Let $T_1,\dots,T_r$ be rooted trees, with a nonconstant phase $\pi_e$ of mean $m_e$ on each edge $e$, on pairwise disjoint blocks. Let $\phi_{i,v}$ be the product of $\pi_e$ along the path from the root of $T_i$ to $v$. Let $\Delta$ be a nonempty down-set of $\prod_iT_i$ in the coordinatewise ancestor order, $s=|\Delta|$, $\phi_w=\prod_i\phi_{i,w_i}$, $N(w)=\{i:w_i\text{ is not the root}\}$, and $e_i(w)$ the edge above $w_i$. Then the $\phi_w$ are linearly independent and
$$\lambda_{\min}\ge\Big(\sum_{w\in\Delta}\prod_{i\in N(w)}\frac{1+|m_{e_i(w)}|^2}{1-|m_{e_i(w)}|^2}\Big)^{-1}\ge s^{-1-\log_23}.$$
For $r=1$, $\lambda_{\min}\ge1/(3s-2)$.

## Description

The class of S4464 and wider ones, on which the given list is already polynomially conditioned, without re-basing. (3) contains (1) and the trees of S4451(3). For a tree, the $u_v=\phi_{p(v)}(\pi_e-m_e)/\sigma_e$ are orthonormal, and the inverse of the change of basis is bidiagonal, which is why the bound is linear. It is sharp up to a constant on stars. (1) strengthens the peak bound $K\le s^2$ of S4464 to a statement on all coefficient vectors, at the cost of a factor $s$ in the use $K\le s/\lambda$. Proof: the $u_U=\prod_{i\in U}(p_i-m_i)/\sigma_i$ are orthonormal, and inverting the triangular change of basis on a down-set gives $c_T=\sum_{U\supseteq T}d_U\sigma^{-U}(-m)^{U\setminus T}$. Cauchy-Schwarz does the rest. (2): the same with mean-zero parts. On one support the Gram matrix is a principal submatrix of a Kronecker product of Schur complements. Restriction-closure bounds supports by $\log_2s$.

These hypotheses cannot be dropped at the level of the span: S4541 has letters $1,i^x,(-i)^x$, where $\lambda_0=0$ and truncations are missing, and $\lambda^*=2^{-s/2}$. Tests: $s=2$; the cube with $|m_i|=2^{-1/2}$, where the true value is $s^{-1.77}$.

## Evidence

`attacks/round40-conditioning/M01-note.md`, Section 4 (Props 4.1, 4.2, 4.3).

## History

- 2026-10-31 created in round 40 by agent M01.
- 2026-10-31 round 40 referee (`attacks/round40-conditioning/referee-U01.md`): Correct. Triangular inversions, Frobenius bounds, Schur complement step and restriction counts rechecked. $\lvert m\rvert^2\le\frac12$ follows from S3505 at $J=[n]$; the last step of (1) is S4464(2) as sealed. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
