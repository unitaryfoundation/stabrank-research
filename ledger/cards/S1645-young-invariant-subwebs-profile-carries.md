---
id: S1645
aliases: [S1645]
kind: lemma
title: Young-invariant sub-webs - their sub-sums, half-sums and carries are profile functions, sums of tensor products of smaller Dicke layers
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round30-structure
uses: [S0001, S0041, S0164, S0764]
related: [S1640, S1641, S0316, S0765, S4212]
proofs: [attacks/round30-structure/02-flat-layer-stability.md]
referees: [attacks/round30-structure/09-referee-02.md]
superseded_by:
tags: [Dicke, exact, 2-adic, symmetry, carries]
statement_sha: fc0bd5d55d4a8965
---

## Statement

Let $G=\prod_{i\le q}S_{P_i}$ for disjoint $P_i\subseteq[n]$ (fixing the other coordinates), and let $J$ be a set of pieces of an exact decomposition with $s_j\circ g=s_j$ for all $g\in G$, $j\in J$. Then for every $J'\subseteq J$ and coefficients $c_j$, $w=\sum_{J'}c_js_j$ is $G$-invariant and
$$w\big|_{\Lambda_k}=\sum_{(p,x')}\omega(p,x')\Big(\bigotimes_{i\le q}\mathbf 1_{\Lambda^{P_i}_{p_i}}\Big)\otimes\delta_{x'},$$
summed over $p\in\mathbb Z_{\ge0}^q$ and $x'\in\mathbb F_2^{[n]\setminus\bigcup P_i}$ with $\sum_ip_i+|x'|=k$, where $\Lambda^{P}_{p}$ is the weight-$p$ layer of $\mathbb F_2^P$. This applies to the half-sum $z_J$ of [[S0764]] and to every carry $c_j$ of [[S0164]] with $W_j\subseteq J$.

## Description

Route file Proposition 4.1: $G$-orbits on $\Lambda_k$ are the profile classes. It is the precise sense in which "the carry recursion becomes combinatorial on subcube layers": under a common Young symmetry of the pieces of a class, the recursion of [[S0165]](1) runs in the space of profile functions, of dimension at most $\binom{q+k}k2^{\,n-\sum|P_i|}$ on the layer, and each profile class is a product of smaller layers (recursion in block size and $k$). The hypothesis is on **phases**, which [[S1641]] does not supply (it gives support invariance only), and permutations do not pass to terms of optimal decompositions as Paulis do ([[S0316]]). Instance: in the $\chi(D^{10}_2)\le9$ witness the six pieces of the 2-cover web $J_2$ of [[S0765]] are all invariant under $S_{B'}$, $|B'|=5$ (S1646), so its half-sum is a function of $(|x_{B'}|,x_{[10]\setminus B'})$.

## Evidence

Route file Section 4.

## History

- 2026-10-10 created in round 30 by route 02.
- 2026-10-10 refereed Correct by round 30 route 09 (`attacks/round30-structure/09-referee-02.md`): the hypothesis used is exactly one group $G$ fixing every $s_j$, $j\in J'$, as a function (phase included, not up to a scalar); exactness of the decomposition and [[S0165]] are not used by the proof (S0165 only in the Description). Status set to refereed.
- 2026-10-31 Edge S0165 dropped: proof is $G$-invariance of sub-sums; S0165 appears only in the Description; see attacks/round36-referee/Y5-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
