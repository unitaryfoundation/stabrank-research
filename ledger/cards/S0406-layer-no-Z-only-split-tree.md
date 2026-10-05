---
id: S0406
aliases: [S0406]
kind: proposition
title: for k >= 2 and large n the layer 1_{Lambda_k} has no split tree with only Z-type steps
status: proved
priority: normal
date: 2026-10-05
round: attacks/round26-towers
uses: [S0001, S0004, S0310, S0312, S0405]
related: [S0210, S0211, S0209]
proofs: [attacks/round26-towers/03-invariant-subwebs.md]
referees: []
superseded_by:
tags: [exact, Dicke, projection, recursion]
statement_sha: 56a705eca7e0b5d6
---

## Statement

For every fixed $k\ge2$ and all sufficiently large $n$, every split tree ([[S0405]]) of $\mathbf 1_{\Lambda_k}\subseteq\mathbb F_2^n$, if one exists, contains a step whose Pauli is not of the form $\pm Z^b$.

## Description

Route 03 of round 26, Prop 4.4 with Lemma 4.3. In a $Z$-only tree the leaves are restrictions of $\mathbf 1_{\Lambda_k}$ to the cells of a partition into flats, each the indicator of a flat inside $\Lambda_k$. Such a flat has at most $2^k$ points (project onto the support of one of its points). So $\chi(D^n_k)\ge\binom nk2^{-k}$, contradicting $c^*_k<2^{-k}$, which holds for all $k\ge2$ ($c^*_2\le3/16$, $c^*_3\le1/12$ by [[S0312]], then submultiplicativity, [[S0310]]). Sharp at $k=1$: $W_n$ has a $Z$-only split tree. In the language of [[S0210]]: the $Z$-type dichotomies cannot all resolve additively, so a hereditary [[S0203]] recursion for the layer must use non-$Z$ steps, each costing up to 2 in depth.

## Evidence

`attacks/round26-towers/03-invariant-subwebs.md` §4, Lemma 4.3, Prop 4.4.

## History

- 2026-10-05 created and proved in round 26 by route 03.
