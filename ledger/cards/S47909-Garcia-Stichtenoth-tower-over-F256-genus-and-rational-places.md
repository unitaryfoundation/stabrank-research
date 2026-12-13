---
id: S47909
aliases: [S47909]
kind: theorem
title: "Garcia-Stichtenoth tower over F_256 - at u = 16^(i-1) a function field of genus at most 16(u-1) with at least 240u+1 rational places"
status: proved
priority: normal
date: 2026-12-13
round: literature
uses: []
assumes: []
concludes: []
related: [S47910, S47911, S47826]
proofs: ["literature: A. Garcia and H. Stichtenoth, On the asymptotic behaviour of some towers of function fields over finite fields, J. Number Theory 61 (1996) 248-273", "literature: Yuchen Liu, Rank-Preserving Error Reduction for Approximate Stabilizer Rank, Section III.D, pp. 9-10, https://doi.org/10.5281/zenodo.25008559"]
referees: []
superseded_by:
tags: [literature, function-field, algebraic-geometry-code, error-reduction]
statement_sha: c849d1ce13d531f2
---

## Statement

Let $K=\mathbb F_{256}$. For every integer $i\ge1$, with $u=16^{i-1}$, there is an algebraic function field of one variable over $K$, with full constant field $K$, of genus at most $16(u-1)$ and with at least $240u+1$ places of degree one.

## Description

The tower of Garcia and Stichtenoth for $q=16$ over $\mathbb F_{q^2}$: $F_1=K(x_1)$ and $x_{j+1}^{16}+x_{j+1}=x_j^{16}/(x_j^{15}+1)$, with $F_i=K(x_1,\dots,x_i)$ of degree $u$ over $F_1$. The $240$ places $x_1=\alpha$ with $\alpha\in K\setminus\mathbb F_{16}$ split completely at every level, and the pole of $x_1$ stays rational; this gives $240u+1$ places of degree one. The genus formula of the 1996 paper is $(q^{i/2}-1)^2$ for even $i$ and $(q^{(i+1)/2}-1)(q^{(i-1)/2}-1)$ for odd $i$, which is at most $16(u-1)$ for every $i\ge1$, with equality at $i=1$.

It is the only algebraic-geometry input of the error reduction [[S47910]] as it is used in [[S47911]] and in the second proof of [[S47826]].

## Evidence

Literature only, and the carding agent did not open the 1996 paper: the tower, the place count and the genus formula are as recalled, and the two inequalities were derived from them in `attacks/auto-S41800-projector-chain/README.md`, Section 6. Liu's preprint, Section III.D (read, pp. 9 to 10 of the Zenodo PDF), derives the same two bounds $g_i\le16(u-1)$ and at least $240u+1$ rational places by a direct ramification count and Riemann-Hurwitz; that derivation was not refereed here either. A referee should open the 1996 paper, check the theorem numbers and the two bounds at every level, including $i=1$.

## History

- 2026-12-13 card created (literature) for the projector version of the planar-stability manuscript, which states these bounds as "the tower estimates". Not refereed.
