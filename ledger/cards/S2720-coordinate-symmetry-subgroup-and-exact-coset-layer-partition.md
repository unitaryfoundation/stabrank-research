---
id: S2720
aliases: [S2720]
kind: theorem
status: refereed
priority: high
tags: [Dicke, affine-flats, coordinate-symmetry-subgroup, coset-partition, weight-enumerator, column-classes]
uses: [S0047, S1640, S2140, S2560, S2561]
related: [S2562, S2568, S2721, S2722, S2723, S2728]
created: 2026-10-22
updated: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
author: round31-argon-22
title: "Coordinate-symmetry subgroup quotient decomposition, exact coset layer generating function, and free-swap dimension sum inequality"
proofs: [attacks/round31-argon/22-origin-containing-vs-avoiding-dichotomy.md]
referees: [attacks/round35-repair/referee-R06.md]
statement_sha: 5b9982fd549376d6
---

## Statement

Let $1 \le d \le n$ and let $A = \{x \in \mathbb{F}_2^n : M x = b\} \subseteq \mathbb{F}_2^n$ be a $d$-dimensional affine flat with free coordinate class $C_0(A) = \{i \in [n] : M e_i = 0\}$ ($s_0(A) = |C_0(A)|$) and non-empty non-zero column equivalence classes $\{C_v(A)\}_{v \in \mathcal{V}_{\mathrm{nz}}(A)}$ ($s_v(A) = |C_v(A)| \ge 1$, $q_{\mathrm{nz}}(A) = |\mathcal{V}_{\mathrm{nz}}(A)|$, $s_{\max}(A) = \max_{v \ne 0} s_v(A)$) as in [[S2560]]. Define the **coordinate-symmetry subgroup** of $A$:
$$G_{\mathrm{sym}}(A) := \mathbb{F}_2^{C_0(A)} \times \prod_{v \in \mathcal{V}_{\mathrm{nz}}(A)} \mathrm{Even}(C_v(A)) \le \mathbb{F}_2^n.$$
Then:
1. **(Subgroup Inclusion, Quotient Code Isomorphism, and Free-Swap Dimension Sum Inequality):** Let $\pi_A : \mathbb{F}_2^n \to \mathbb{F}_2^{\mathcal{V}_{\mathrm{nz}}(A)}$ be the block-parity map $\pi_A(x)_v := \sum_{i \in C_v(A)} x_i \pmod 2$. Then $G_{\mathrm{sym}}(A) = \ker \pi_A \le \mathrm{dir}(A)$ has dimension $\dim G_{\mathrm{sym}}(A) = s_0(A) + d_{\mathrm{pair}}(A)$ where $d_{\mathrm{pair}}(A) = \sum_{v \ne 0}(s_v(A) - 1)$, and $\pi_A$ induces a canonical isomorphism
   $$\mathrm{dir}(A) / G_{\mathrm{sym}}(A) \cong \bar{A}_0 = \ker \bar{M} \subseteq \mathbb{F}_2^{q_{\mathrm{nz}}(A)}$$
   onto the reduced linear code $\bar{A}_0$ of minimum distance $d_{\min}(\bar{A}_0) \ge 3$ and dimension $d_{\mathrm{code}}(A) = d - s_0(A) - d_{\mathrm{pair}}(A) \ge 0$. In particular, whenever $s_{\max}(A) \ge 1$, the invariants of $A$ satisfy the **Free-Swap Dimension Sum Inequality**:
   $$s_0(A) + s_{\max}(A) + d_{\mathrm{code}}(A) \le d + 1, \qquad s_{\max}(A) \le d - s_0(A) + 1.$$
2. **(Exact $G_{\mathrm{sym}}(A)$-Coset Partition and Layer Generating Function):** The flat $A$ partitions into $2^{d_{\mathrm{code}}(A)}$ disjoint $G_{\mathrm{sym}}(A)$-cosets indexed by the reduced coset $\bar{A} = \pi_A(A) = \{u \in \mathbb{F}_2^{q_{\mathrm{nz}}(A)} : \bar{M} u = b\}$:
   $$A = \bigsqcup_{u \in \bar{A}} \pi_A^{-1}(u), \qquad \pi_A^{-1}(u) = \mathbb{F}_2^{C_0(A)} \times \prod_{v \in \mathrm{supp}(u)} \mathrm{Odd}(C_v(A)) \times \prod_{v \in \mathcal{V}_{\mathrm{nz}}(A) \setminus \mathrm{supp}(u)} \mathrm{Even}(C_v(A)).$$
   For each $u \in \bar{A}$, $\min_{x \in \pi_A^{-1}(u)} |x| = \min_{x \in \pi_A^{-1}(u)} |x_{[n] \setminus C_0(A)}| = |u|$ (attained by $\prod_{v \in \mathrm{supp}(u)} s_v(A)$ vectors), and for every $0 \le k \le n$:
   $$\big|\pi_A^{-1}(u) \cap \Lambda_k\big| = [t^k]\left((1+t)^{s_0(A)} \prod_{v \in \mathrm{supp}(u)} \frac{(1+t)^{s_v(A)} - (1-t)^{s_v(A)}}{2} \prod_{v \notin \mathrm{supp}(u)} \frac{(1+t)^{s_v(A)} + (1-t)^{s_v(A)}}{2}\right),$$
   $$|A \cap \Lambda_k| = \sum_{u \in \bar{A},\, |u| \le k} \big|\pi_A^{-1}(u) \cap \Lambda_k\big|.$$
3. **(Inclusion Under Flat Intersections):** For any finite family of affine flats $\{A_l\}_{l \in T}$ with non-empty intersection $A_T = \bigcap_{l \in T} A_l$,
   $$G_{\mathrm{sym}}(A_T) \le \bigcap_{l \in T} G_{\mathrm{sym}}(A_l) \le \mathrm{dir}(A_T).$$

## Description

Identifies the canonical coordinate-symmetry subgroup $G_{\mathrm{sym}}(A) = \mathbb{F}_2^{C_0(A)} \times \prod_{v \ne 0} \mathrm{Even}(C_v(A)) = \ker \pi_A \le \mathrm{dir}(A)$ underlying [[S2560]] and [[S2561]], proves that $\mathrm{dir}(A)/G_{\mathrm{sym}}(A) \cong \bar{A}_0$ has dimension $d_{\mathrm{code}}(A)$, derives the universal relation $s_0(A) + s_{\max}(A) + d_{\mathrm{code}}(A) \le \dim A + 1$, and gives the exact partition of $A$ into $2^{d_{\mathrm{code}}(A)}$ Cartesian products of free subcubes, odd-parity cosets, and even-parity subspaces.

## Evidence

Proved in `attacks/round31-argon/22-origin-containing-vs-avoiding-dichotomy.md` (Section 1, Theorem 1.1) and verified across $1{,}556$ flats in `scripts/r31_22_origin_dichotomy_check.py`.

## History

- 2026-10-22 created and proved in round 31 wave 2 by Agent 22.
- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R06.md`): Correct. Clauses 1-3 follow from S2560 and the block-parity map; the route's shaky "weight at least 4" tail of Thm 1.1(3) is not in the sealed text. |
