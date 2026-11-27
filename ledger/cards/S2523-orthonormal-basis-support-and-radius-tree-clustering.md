---
id: S2523
aliases: [S2523]
kind: theorem
title: orthonormal stabilizer basis support bound and radius-controlled tree clustering
status: refereed
priority: high
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S2522]
assumes: []
concludes: []
related: [S1700, S1703, S1710, S2520, S2524]
proofs: [attacks/round31-argon/12-approx-degree-feature-clustering.md, "literature: Sinha and Lovitz, arXiv:2610.06819 (2026)"]
referees: [attacks/round36-referee/referee-N122.md]
superseded_by:
tags: [extent, clustering, stabilizer-codes, tree-radius, sinha-lovitz, round31]
lean:
statement_sha: 4a540daae0019c11
---

## Statement

Let $|s_*\rangle\in\mathrm{Stab}_n$ be a normalized stabilizer state with phase-free stabilizer group $G_{s_*}$, and let $\{|u_y\rangle:y\in\mathbb F_2^n\}$ be the orthonormal basis of $(\mathbb C^2)^{\otimes n}$ consisting of the $2^n$ joint eigenstates of $G_{s_*}$ (with $|u_0\rangle=|s_*\rangle$). Then:
1. For every normalized stabilizer state $|s\rangle\in\mathrm{Stab}_n$, its support $S(s):=\{y\in\mathbb F_2^n:\langle u_y|s\rangle\ne0\}$ in the basis $\{|u_y\rangle\}$ is an affine flat in $\mathbb F_2^n$ of cardinality
$$|S(s)|=\frac{2^n}{|G_s\cap G_{s_*}|}=[G_{s_*}:G_s\cap G_{s_*}],$$
with $|\langle u_y|s\rangle|=|S(s)|^{-1/2}$ for all $y\in S(s)$; in particular, if $|\langle s_*|s\rangle|=\eta>0$, then $|S(s)|=\eta^{-2}$.
2. Let $\{|s_i\rangle:i\in T\}$ be a finite collection of normalized stabilizer states, and suppose $s_*\in T$ is the root of a spanning tree on $T$ of radius $\Delta:=\max_{i\in T}\mathrm{dist}_T(s_*,s_i)$ in which every tree edge $(i,j)$ satisfies $[G_{s_i}:G_{s_i}\cap G_{s_j}]\le M$ (in particular, whenever $|\langle s_i|s_j\rangle|\ge M^{-1/2}$). Then every linear combination $|v_T\rangle=\sum_{i\in T}c_i|s_i\rangle$ ($c_i\in\mathbb C$) is supported on $S_T:=\bigcup_{i\in T}S(s_i)$ of cardinality at most $\sum_{i\in T}M^{\mathrm{dist}_T(s_*,s_i)}\le|T|M^\Delta$ in the orthonormal stabilizer basis $\{|u_y\rangle\}$, and therefore satisfies
$$\xi(|v_T\rangle)=\Lambda_S(|v_T\rangle)^2\le\left(\sum_{i\in T}M^{\mathrm{dist}_T(s_*,s_i)}\right)\||v_T\rangle\|_2^2\le|T|M^\Delta\||v_T\rangle\|_2^2.$$

## Description

Replaces the exponential-in-cluster-size code dimension bound $M^{|T|-1}$ of Sinha-Lovitz Lemma 3.3 (arXiv:2610.06819) with the radius-controlled bound $|T|M^\Delta$. The reason a containing stabilizer code $\mathcal C\supseteq\{|s_i\rangle:i\in T\}$ has dimension up to $M^{|T|-1}$ is that $\mathcal C$ corresponds to the affine span of $\bigcup_{i\in T}S(s_i)$ in $\mathbb F_2^n$ (sum of subspaces), whereas the vector $|v_T\rangle=\sum_{i\in T}c_i|s_i\rangle$ is supported on the set union $\bigcup_{i\in T}S(s_i)$ inside the single ambient orthonormal stabilizer basis $\{|u_y\rangle:y\in\mathbb F_2^n\}$ of $G_{s_*}$. Since every $|u_y\rangle$ is already a normalized stabilizer state and the basis is orthonormal, Cauchy-Schwarz over $y\in\bigcup_{i\in T}S(s_i)$ bounds $\xi(|v_T\rangle)$ by $|\bigcup_{i\in T}S(s_i)|\le\sum_{i\in T}|S(s_i)|\le|T|M^\Delta$ without ever forming the containing code of dimension $M^{|T|-1}$. For a star cluster ($\Delta=1$) at the Sinha-Lovitz threshold $M=(2K)^2$, this gives $\xi(|v_T\rangle)\le 4|T|K^2\||v_T\rangle\|_2^2\le 4K^3\||v_T\rangle\|_2^2$ for any cluster size $|T|\le K$.

## Evidence

`attacks/round31-argon/12-approx-degree-feature-clustering.md` Section 3.2, Theorem 3.2.

## History

- 2026-10-22 created in round 31 by agent 12.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N122.md`): Minor. Clifford reduction, index submultiplicativity, union support and Cauchy-Schwarz all check. Only slip: $y$ must be the eigenvalue labelling, or "affine flat" fails. |
- 2026-11-26 the pointer to the local PDF of Sinha and Lovitz is now the citation arXiv:2610.06819 (`literature/` is no longer in the repository)
