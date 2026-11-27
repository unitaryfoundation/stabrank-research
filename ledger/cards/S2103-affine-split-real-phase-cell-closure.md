---
id: S2103
aliases: [S2103]
kind: theorem
title: affine phase splitting - splitting each piece by its affine imaginary part preserves multiplicity mu and reduces cell closure to real phases up to mu = 6
status: refereed
priority: archived
date: 2026-10-14
round: attacks/round30-structure
uses: [S0100, S0420, S0425, S0544, S0710, S1901, S1903, S1920, S2100, S0125]
related: [S1902, S1908, S1726, S0822, S2162, S2163, S2221, S2260, S2261]
proofs: [attacks/round30-structure/22-cell-closure.md]
referees: [attacks/round30-structure/30-referee22-acell-pipeline.md, attacks/round36-referee/referee-N50.md]
superseded_by:
tags: [lattice, cells, phases, multiplicity, tensor, enlargement, round30]
statement_sha: cf3143af3924f6aa
---

## Statement

Let $B=\{s_l=\tau_l\mathbf 1_{A_l}\}_{l\le M}$ be a family of unit-entry stabilizer states spanning $V\subseteq\mathbb Q(i)^{2^n}$ of multiplicity $\mu$, with $\tau_l=\kappa_li^{\lambda_l}(-1)^{q_l}$ ($\kappa_l\in\mu_4$, $\lambda_l:A_l\to\{0,1\}$ affine, $q_l:A_l\to\mathbb F_2$ quadratic), and let $N=\#\{\emptyset\ne T\subseteq[M]:A_T\ne\emptyset\}$. For $l\le M$ and $a\in\{0,1\}$ put $A_{l,a}=\{x\in A_l:\lambda_l(x)=a\}$, $B^{\rm re}=\{(-1)^{q_l}\mathbf 1_{A_{l,a}}:l\le M,\ a\in\{0,1\},\ A_{l,a}\ne\emptyset\}$, and $V^{\rm aff\text{-}cell}=\mathrm{span}((B^{\rm re})^{\rm cell})$. Then:
(i) $|B^{\rm re}|\le2M$, every state in $B^{\rm re}$ is real-valued ($\pm1$ on its flat support), $V\subseteq\mathrm{span}B^{\rm re}\subseteq V^{\rm aff\text{-}cell}$, and for every $x\in\mathbb F_2^n$ the pointwise multiplicity of $B^{\rm re}$ equals that of $B$: $\#\{s\in B^{\rm re}:x\in\mathrm{supp}\,s\}=|T(x)|\le\mu$.
(ii) $\dim V^{\rm aff\text{-}cell}\le\sum_{T\in\mathcal I(B)}|T|2^{|T|}\le\mu2^\mu N\le\mu(2M+1)^\mu$ (independent of $n$), and $r(V,V^{\rm aff\text{-}cell})\le e(V,(B^{\rm re})^{\rm cell})\le s_{\mathbb R}(\mu)$. In particular, for every stabilizer basis $B$ of multiplicity $\mu\le6$ (with arbitrary $\mu_4$ phases), $r(V,V^{\rm aff\text{-}cell})\le2\lceil\log_2\mu\rceil$, and for $\mu\le5$, $r(V,V^{\rm aff\text{-}cell})\le2\lfloor\log_2\mu\rfloor\le2\log_2\mu$.
(iii) Consequently, if $V=V_1\otimes\cdots\otimes V_j$ on disjoint qubit blocks where each $V_i$ has a stabilizer basis $B_i$ of multiplicity $\mu_i\le\mu_0\le5$, $M=\dim V$ and $\mu_B=\prod_i\mu_i$, then $V'=\bigotimes_iV'_i$ (with $V'_i=V_i$ for $\mu_i\le2$ and $V'_i=V_i^{\rm aff\text{-}cell}$ for $3\le\mu_i\le5$) satisfies $\varpi^eL_V\subseteq L_S(V')$ with $e\le2\log_2\mu_B$ and $\dim V'\le M^{4\mu_0}$, improving the constant $c(\mu_0)=2\mu_0/\log_2\mu_0$ of [[S1903]] to the optimal constant $2$ for all $\mu_0\le5$.

## Description

Because $\lambda_l:A_l\to\mathbb F_2$ is affine, $A_l=A_{l,0}\sqcup A_{l,1}$ is a disjoint partition into at most two flats, and $s_l=\kappa_l(-1)^{q_l}\mathbf 1_{A_{l,0}}+(\kappa_li)(-1)^{q_l}\mathbf 1_{A_{l,1}}$ with unit coefficients in $\mu_4\subseteq R^\times$. Disjointness of $A_{l,0}$ and $A_{l,1}$ ensures no point $x$ gains multiplicity when $s_l$ is split. The nonempty intersections of $B^{\rm re}$ are the affine-refined cells $F_{T,a}=A_T\cap\bigcap_{l\in T}\{\lambda_l=a_l\}$ ($a\in\{0,1\}^T$), at most $2^{|T|}$ per $T\in\mathcal I(B)$. Applying [[S2100]] (real case) to $B^{\rm re}$ gives $e(V,(B^{\rm re})^{\rm cell})\le s_{\mathbb R}(\mu)$, which equals $0,2,2,4,4,6$ at $\mu=1,2,3,4,5,6$. Unlike full phase stripping via Dickson ladders ([[S1720]]), which costs $3(\lfloor n/2\rfloor+1)$ states per piece and re-introduces $n$-dependence, affine splitting keeps $(-1)^{q_l}$ intact and is completely $n$-free, so it composes under tensor products via [[S1901]].

## Evidence

`attacks/round30-structure/22-cell-closure.md` Section 3.2 (Theorem 3.1, Proposition 3.2).

## History

- 2026-10-14 created in round 30 by route 22.
- 2026-10-14 refereed Correct by round 30 route 30 (attacks/round30-structure/30-referee22-acell-pipeline.md Section 1.4): affine-split real-phase cell closure V^acell verified; sharpened to r(V,V^acell) <= 4 at mu=6 (S2261), <= 6 at mu=7 (S2163), and <= 8 at mu=8 (S2221). Status set to refereed.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N50.md`): Minor. Everything re-derived, reading $B^{\rm re}$ as an indexed family. As a set of vectors the multiplicity equality in (i) can drop to $\le$, which is all that is used. |
- 2026-10-31 Per attacks/round36-referee/referee-N50.md, S1720 is comparison only, S2101 serves no sealed clause since S0710 gives $r\le e$, and the optimal constant needs S0125.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
