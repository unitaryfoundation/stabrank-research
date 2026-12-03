---
id: S45262
aliases: [S45262]
kind: proposition
title: laminar product lists reduce to zero sets of hitting families - E(c) <= S_lam(c+1) and S_lam(k) <= k max E(c), so rank-extent of laminar subcube lists is polynomial iff the extent of uniform states on zero sets of c disjoint subcubes is
status: refereed
priority: normal
date: 2026-12-03
round: attacks/auto-S43742-tree-lists
uses: [S0001, S2301]
assumes: []
concludes: []
related: [S45260, S45261, S45263, S45265, S42120, S43742, S44100]
proofs: [attacks/auto-S43742-tree-lists/README.md#03-laminar-hitting]
referees: [attacks/auto-S43742-tree-lists/referees.md#10-referee-s45262]
superseded_by:
tags: [extent, rank-extent, product-list, laminar, hitting-family, block-product, NORM-BASED]
lean:
statement_sha: 82c9964579ed0272
---

## Statement

A subcube of $\mathbb F_2^n$ is a set $\{y:y_j=a_j\text{ for }j\in R\}$; a family of subcubes is laminar if any two members are disjoint or nested. A hitting family in a subcube $Q$ is a finite set of pairwise disjoint subcubes $Q_1,\dots,Q_c$ of $\mathbb F_2^n$ contained in $Q$ ($c=0$ allowed); its zero set is $Z=Q\setminus\bigcup_iQ_i$, and $v_Z=|Z|^{-1/2}1_Z\in(\mathbb C^2)^{\otimes n}$ when $Z\ne\emptyset$. Let $\xi$ be the extent of [[S2301]].

For $c\ge0$ let $E(c)$ be the supremum of $\xi(v_Z)$ over all $n\ge0$, all subcubes $Q$ of $\mathbb F_2^n$ and all hitting families in $Q$ of at most $c$ subcubes with $Z\ne\emptyset$. For $k\ge1$ let $S_{\rm lam}(k)$ be the supremum of $\xi(v)/\|v\|^2$ over all $n\ge0$, all laminar families $\mathcal F$ of at most $k$ subcubes of $\mathbb F_2^n$ and all nonzero $v\in\mathrm{span}\{1_D:D\in\mathcal F\}$. Then for all $c\ge0$ and $k\ge1$
$$E(c)\le S_{\rm lam}(c+1),\qquad S_{\rm lam}(k)\le k\max_{0\le c\le k-1}E(c).$$

## Description

The indicator $1_D$ of a subcube is, after normalisation, a product stabilizer state with letters $|0\rangle,|1\rangle,|{+}\rangle$, so $S_{\rm lam}$ is the rank-extent function of [[S42120]] restricted to laminar product lists over that alphabet (and over $|0\rangle,|1\rangle,a_j$, by a diagonal Clifford). The proposition says that this function is polynomial exactly when $E$ is, which is question HIT ([[S45263]]).

Proof (section `03-laminar-hitting` of the round README). $1_Z=1_Q-\sum1_{Q_i}$ lies in the span of a laminar family of $c+1$ subcubes. Conversely a vector of a laminar span is constant on the regions of [[S45260]], the regions are orthogonal, each is the zero set of the hitting family of the children of its member, and $\sqrt\xi$ is a norm; Cauchy-Schwarz over at most $k$ regions gives the factor $k$.

Known: $E(0)=1$, $E(c)\le(1+\sqrt c)^2|Q|/|Z|$ for a given family, $E(c)\le2^{O(\log^2c)}$ by [[S44100]]. Zero sets of tree families have $\xi(v_Z)\le6(4c+1)$ by [[S45261]]. Non-laminar families are not reduced.

NORM-BASED.

## Evidence

`attacks/auto-S43742-tree-lists/README.md#03-laminar-hitting`.

## History

- 2026-12-03 created in the owner's session (claim S43742, pull request 162), status proved.
- 2026-12-03 refereed by a fresh-context referee (`10-referee-S45262`): Correct, no required fixes; $1\le E(c)\le2^{c+1}-1$ and $1\le S_{\rm lam}(k)\le2^k-1$. Optional remarks applied to the proof (disjointness of children cited, the case $n=0$, and the bound $(1+\sqrt c)^2|Q|/|Z|$ is for one family: read "Known" in the Description that way). Status refereed.
