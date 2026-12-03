---
id: S45267
aliases: [S45267]
kind: proposition
title: hitting families with few multiplicities have polynomial extent - if the number of tiles whose fixed set contains S takes s distinct positive values, the uniform state on the zero set has extent at most 4 (1+c)^(2s+2)
status: refereed
priority: normal
date: 2026-12-03
round: attacks/auto-S43742-tree-lists
uses: [S0001, S2301, S45264, S45266]
assumes: []
concludes: []
related: [S45263, S45265, S45262, S45261]
proofs: [attacks/auto-S43742-tree-lists/README.md#07-few-multiplicities]
referees: [attacks/auto-S43742-tree-lists/referees.md#14-referee-s45267]
superseded_by:
tags: [extent, rank-extent, product-list, hitting-family, fourier, block-product, NORM-BASED]
lean:
statement_sha: 6e74a42772886873
---

## Statement

A subcube of $\mathbb F_2^n$ with fixed set $R$ is a set $\{y:y_j=a_j\text{ for }j\in R\}$. Let $c\ge1$, $T_1,\dots,T_c$ pairwise disjoint subcubes of $\mathbb F_2^n$ with fixed sets $R_i$ and nonempty $Z=\mathbb F_2^n\setminus\bigcup_iT_i$, and $v_Z=|Z|^{-1/2}1_Z$. Let $I=\{i:|T_i|>|Z|/c^2\}$, and for $S\subseteq[n]$ let $m(S)=\#\{i\in I:S\subseteq R_i\}$. Let $s$ be the number of distinct positive values taken by $m$ ($s=0$ if $I=\emptyset$). Then, with $\xi$ the extent of [[S2301]],
$$\xi(v_Z)\le4\,(1+c)^{2s+2}.$$

## Description

A second criterion for question HIT ([[S45263]]), by operator calculus. $K=\frac1{|I|}\sum_{i\in I}P_{R_i}$ preserves positivity and the $\ell_1$ norm, and $\Lambda_S(Kg)\le\|g\|_1c|Z|^{-1/2}$ for $g\ge0$ by [[S45266]] (1). On the Walsh function $w_S$ it acts by $m(S)/|I|$ ([[S45264]]). A polynomial $q$ without constant term that equals $1$ at the $s$ eigenvalues gives $q(K)1_{Z'}=1_{Z'}$ for the set $Z'$ of [[S45266]] (3), with coefficient sum at most $(1+c)^s$.

$s\le c$ always, so the bound is useful only for regular arrangements of the fixed sets; tree families can have $s$ of order $c$ and are covered by [[S45261]] instead. A limit of the method for general $s$ (a polynomial with $q(0)=0$, $q\approx1$ on $[\frac1c,1]$ needs coefficient sum about $2^{\sqrt c}$, by a harmonic measure heuristic) is noted in the proof file and is not proved.

NORM-BASED.

## Evidence

`attacks/auto-S43742-tree-lists/README.md#07-few-multiplicities`. The operator identity $\prod_j(1-K/\lambda_j)1_Z=0$ is verified in exact arithmetic (with $I$ all tiles) on families with up to 16 multiplicities: `attacks/auto-S43742-tree-lists/check_fourier.py`.

## History

- 2026-12-03 created in the owner's session (claim S43742, pull request 162), status proved.
- 2026-12-03 refereed by a fresh-context referee (`14-referee-S45267`): Correct, no required fixes; the proof gives $\Lambda_S(v_Z)\le1+\sqrt2$ when $I=\emptyset$ and $\le(1+c)^{s+1}-c$ otherwise. Its own exact script found no failure on 4045 families ($n\le6$, $s$ up to 13). Optional remarks applied to the proof ($s=0$ exactly when $I=\emptyset$; the strict bound in step (i) is for $g\ne0$). The harmonic-measure remark stays a heuristic. Status refereed.
