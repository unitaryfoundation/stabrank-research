---
id: S2140
aliases: [S2140]
kind: lemma
title: Exact characterization of affine flats in a Dicke layer via antidiagonal coordinate pairing and protrusion bound
status: refereed
priority: high
date: 2026-04-14
round: attacks/round30-structure
uses: [S0001, S1923]
assumes: []
concludes: []
related: [S1920, S1923, S2141, S2143, S2240, S2241]
proofs: [attacks/round30-structure/24-layer-cell-pruning.md#prop-11]
referees: [attacks/round30-structure/29-referee-24-layer-protrusion.md]
superseded_by:
tags: [dicke, layer, affine-flat, antidiagonal, protrusion, dimension-cap]
lean:
statement_sha: ac570dbea62daa10
---

## Statement

Let $n \ge 1$, $0 \le k \le n$, and let $A = x_0 + U \subseteq \mathbb{F}_2^n$ be an affine flat of dimension $d = \dim_{\mathbb{F}_2} U$. Then $A \subseteq \Lambda_k$ if and only if the moving coordinates $M(A) = \{i \in [n] : u_i \text{ is non-constant on } U\}$ partition into $m \ge d$ disjoint 2-element pairs $\{a_1, b_1\}, \dots, \{a_m, b_m\}$ such that $x_{a_r} + x_{b_r} = 1$ identically on $A$ for each $1 \le r \le m$, and the fixed coordinates $[n] \setminus M(A)$ have total Hamming weight $k - m \in [0, n - 2m]$. In particular:
1. Every affine flat $A \subseteq \Lambda_k$ satisfies $\dim A \le \min(k, n-k)$, with equality if and only if $A$ is a Cartesian product of $\min(k, n-k)$ disjoint 1-dimensional antidiagonal flats $\{x_{a_r} + x_{b_r} = 1\}$ times a fixed vector on the remaining $n - 2\min(k, n-k)$ coordinates of constant bit value $\mathbf{1}_{k > n-k}$.
2. Every affine flat $A_T \subseteq \mathbb{F}_2^n$ of dimension $\dim A_T > \min(k, n-k)$ protrudes outside $\Lambda_k$, i.e., $A_T \setminus \Lambda_k \ne \emptyset$.

## Description

Strengthens the polynomial-method bound `S1923` ($\dim A \le k$) to the exact structural classification of affine flats contained in a Dicke Hamming layer $\Lambda_k$. Writing the real Hamming weight on $A = x_0 + U$ as $\operatorname{wt}_{\mathbb{R}}(x_0 + u) = \frac{n}{2} - \frac{1}{2} \sum_{i=1}^n (-1)^{(x_0)_i} \psi_i(u)$ where $\psi_i(u) = (-1)^{u_i} \in \widehat{U}$, linear independence of distinct characters in $\mathbb{R}[\widehat{U}]$ forces every non-trivial character fibre $\psi_i = \chi \ne 1$ to have vanishing signed sum $\sum_{i \in I_\chi} (-1)^{(x_0)_i} = 0$. Hence each moving character fibre decomposes into disjoint pairs $\{a_r, b_r\}$ on which $u_{a_r} = u_{b_r}$ and $(x_0)_{a_r} \ne (x_0)_{b_r}$, so $x_{a_r} + x_{b_r} = 1$ on $A$. Since $m$ independent characters require $m \ge \dim U = d$ pairs and each pair contributes $1$ to the weight while using $2$ coordinates, $d \le m \le \min(k, n-k)$. Consequently, no intersection flat $A_T$ of dimension $> \min(k, n-k)$ can be contained in $\Lambda_k$.

## Evidence

Proved in `attacks/round30-structure/24-layer-cell-pruning.md` (Section 1.1, Proposition 1.1).

## History

- 2026-04-14 created in round 30 by Agent 3 (Route 24).
- 2026-10-14 refereed Correct by round 30 route 29 (attacks/round30-structure/29-referee-24-layer-protrusion.md Section 1.1): antidiagonal pairing and protrusion bound verified. Status set to refereed.
