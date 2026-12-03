---
id: S45266
aliases: [S45266]
kind: proposition
title: junta projections of nonnegative vectors are cheap, and the intersection-lattice bound - Lambda_S(P_R g) <= |g|_1 2^(-(n-|R|)/2) for g >= 0; for the zero set of c disjoint subcubes, 1_Z is a Moebius combination of P_R 1_Z over intersections of the fixed sets
status: refereed
priority: normal
date: 2026-12-03
round: attacks/auto-S43742-tree-lists
uses: [S0001, S2301, S45264]
assumes: []
concludes: []
related: [S45263, S45265, S45267, S45262, S45261]
proofs: [attacks/auto-S43742-tree-lists/README.md#06-lattice-criterion]
referees: [attacks/auto-S43742-tree-lists/referees.md#13-referee-s45266]
superseded_by:
tags: [extent, rank-extent, product-list, hitting-family, fourier, block-product, NORM-BASED]
lean:
statement_sha: ce3dafaa68f7d4e0
---

## Statement

Let $\Lambda_S=\sqrt\xi$ be the stabilizer extent norm of [[S2301]] on $(\mathbb C^2)^{\otimes n}=\mathbb C^{\mathbb F_2^n}$, and for $R\subseteq[n]$ let $P_R$ be the orthogonal projection onto the functions that depend only on the coordinates in $R$ ([[S45264]]). A subcube with fixed set $R$ is a set $\{y:y_j=a_j\text{ for }j\in R\}$.

1. Let $g:\mathbb F_2^n\to[0,\infty)$ and $R\subseteq[n]$. Then $P_Rg\ge0$, $\|P_Rg\|_1=\|g\|_1$ and $\Lambda_S(P_Rg)\le\|g\|_1\,2^{-(n-|R|)/2}$.
2. Let $c\ge1$, $T_1,\dots,T_c$ pairwise disjoint subcubes of $\mathbb F_2^n$ with fixed sets $R_1,\dots,R_c$ and nonempty $Z=\mathbb F_2^n\setminus\bigcup_iT_i$, $v_Z=|Z|^{-1/2}1_Z$. Let $\mathcal L$ be the set of all intersections $\bigcap_{i\in I}R_i$, $\emptyset\ne I\subseteq[c]$. There is a unique $\mu:\mathcal L\to\mathbb Z$ with $\sum_{R\in\mathcal L,R\supseteq L}\mu_R=1$ for every $L\in\mathcal L$, and
$$1_Z=\sum_{R\in\mathcal L}\mu_R\,P_R1_Z,\qquad\Lambda_S(v_Z)\le\sum_{R\in\mathcal L}|\mu_R|\,\big(|Z|\,2^{|R|-n}\big)^{1/2}.$$
3. In the situation of 2, let $Z'\supseteq Z$ be the complement of the union of those $T_i$ with $|T_i|>|Z|/c^2$. Then $|Z'|\le(1+\frac1c)|Z|$ and $\Lambda_S(1_Z)\le\Lambda_S(1_{Z'})+|Z|^{1/2}$.

## Description

Tools for the extent half of question HIT ([[S45263]]). Part 1: a conditional expectation of a nonnegative vector is a nonnegative combination of subcube states, with coefficient sum $\|g\|_1$ divided by the square root of the subcube size. For $g=1_Z$ and $2^{n-|R|}\approx|Z|$ this is of order $|Z|^{1/2}$, the size of $\Lambda_S(1_Z)$ one wants. Part 2 is Möbius inversion on the intersection semilattice of the fixed sets, in the Walsh basis where all $P_R$ are diagonal. Sets $R$ with $2^{|R|}\ll2^n/|Z|$ contribute almost nothing, and by part 3 one may assume $2^{|R_i|}<c^2\,2^n/|Z|$ at the cost of $1$ in $\Lambda_S(v_Z)$. So the extent is polynomial in $c$ whenever $|\mathcal L|$ and $\max|\mu_R|$ are.

The semilattice can have $2^c$ elements, so this does not answer HIT. On random families the bound is far from the truth (it exceeded $400c^2$ in the checks).

NORM-BASED.

## Evidence

`attacks/auto-S43742-tree-lists/README.md#06-lattice-criterion`. The identity of part 2 is verified pointwise in exact arithmetic on 150 random families and one explicit family: `attacks/auto-S43742-tree-lists/check_fourier.py`.

## History

- 2026-12-03 created in the owner's session (claim S43742, pull request 162), status proved.
- 2026-12-03 refereed by a fresh-context referee (`13-referee-S45266`): Correct, no required fixes. The optional remark was applied to the proof: after part 3, part 2 is applied to the kept family with zero set $Z'$, which can be the whole cube; read the last sentence of the first paragraph of the Description that way. Status refereed.
