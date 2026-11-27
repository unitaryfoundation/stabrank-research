---
id: S37341
aliases: [S37341]
kind: proposition
title: rank-nine restrictions of the petal vector h_3 - every term of every optimal decomposition has linear block projections, every 2-flat term with three support points or two of one group is a petal, and no term is spanned by at most four support points of distinct groups
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round56-milestone
uses: [S0001, S0030, S37060, S37340]
assumes: []
concludes: []
related: [S37061, S37062, S37200]
proofs: [attacks/round56-milestone/03-canonical-choice.md]
referees: [attacks/round56-milestone/07-referee-03.md]
superseded_by:
tags: [padding, local, W-state, restriction, second-layer]
lean:
statement_sha: 257f6239495a379c
---

## Statement

Let $h_3$ be the vector of S37060, on qubits $(a,y)$, $a\in\mathbb F_2^3$, $y=(y_j)_j$, $y_j\in E_j\cong\mathbb F_2^2$, with support $\mathcal P=\bigcup_jT_j$, $T_j=\{(j,y):y_j\ne0,\ y_k=0\ (k\ne j)\}$. (a) For kept sets $K_j\subseteq T_j$ with drops $d_j=3-|K_j|$, $\sum_jd_j=7$ and $\sum_{j\in R}d_j\ge2$ for every affine plane $R\subseteq\mathbb F_2^3$, the flat $F=\mathrm{aff}(\bigcup_jK_j)$ has $\chi(h_3\mathbf 1_F)=9$; this includes $F_{j_0,\lambda}=\{a=j_0+\sum_{j\ne j_0}\lambda_j(y_j)(j+j_0)\}$ and $F^j_{\ell,\lambda}=\{y_j=0,\ \ell(a+j)=\sum_{k:\ell(k+j)=1}\lambda_k(y_k)\}$ ($\lambda_k$ nonzero functionals on $E_k$, $\ell\ne0$). (b) In every optimal decomposition of $h_3$, every term $u$ has $0\in\pi_j(A_u)$ for every $j$; every term that is a 2-flat containing three support points, or two support points of one group, is a petal $\{j\}\times E_j$; and no term equals the affine hull of $m\in\{2,3,4\}$ support points from pairwise distinct groups.

## Description

(a): the kept 17 points are affinely independent with closed hull (a relation $T_R$ would need $d=0$ on $R$, a dropped point in the hull a plane with one drop), so $h_3\mathbf 1_F\simeq W_{17}$, rank 9 by S0030; the two coordinate forms come from the realizable (block value, parity) pairs per group. (b): S37340 with these flats; the hollow flats $F^j_{\ell,\lambda}$ have $p_j$ as their only common point, which forces the petal; spans across groups are missed by a standard flat dropping all their support points (at most three groups or four coplanar ones) or by a hollow flat at $j_1$ with $\ell(j_i+j_1)=1$ (four affinely independent groups). Consequence: in a $(1,8)$ decomposition every triple-carrying 2-flat is a petal; an LE witness at $h_3$ (S37062) cannot be built from triple flats or 4-point spans across groups. LE at $h_3$ remains open. Not norm-based.

## Evidence

`attacks/round56-milestone/03-canonical-choice.md`, Sections 1.2 (Lemma 2), 1.3 (Proposition 3), 1.4.

## History

- 2026-11-23 created in round 56 by line 03.
- 2026-11-23 adopted into the ledger from round 56 (`attacks/round56-milestone/`); refereed by attacks/round56-milestone/07-referee-03.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
