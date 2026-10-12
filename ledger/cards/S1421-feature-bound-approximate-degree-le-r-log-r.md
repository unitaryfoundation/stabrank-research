---
id: S1421
aliases: [S1421]
kind: proposition
title: depth-free feature bound - a 0/1 vector with r stabilizer terms has F2 approximate degree at most r(log2(r/eps)+4)
status: refereed
priority: normal
date: 2026-10-10
round: attacks/round29-depth
uses: [S0001]
related: [S1346, S1420, S1424, S1425]
proofs: [attacks/round29-depth/41-mod3-target.md]
referees: [attacks/round29-depth/43-referee-41.md]
superseded_by:
tags: [targets, approximate-degree, Razborov-Smolensky, MOD3, round29]
lean:
statement_sha: cccba69434976361
---

## Statement

If $f:\mathbb F_2^n\to\{0,1\}$ satisfies $f=\sum_{i\le r}c_is_i$ with stabilizer states $s_i$ and $c_i\in\mathbb C$, then for every $\epsilon\in(0,1)$ there is an $\mathbb F_2$-polynomial $p$ of degree at most $r(\lceil\log_2(r/\epsilon)\rceil+3)$ with $\Pr_x[p(x)\ne f(x)]\le\epsilon$ ($x$ uniform on $\mathbb F_2^n$).

## Description

Each $s_i=\mathbf 1_{A_i}i^{\ell_i}(-1)^{q_i}$ is a function of three bits $z_i(x)=(\mathbf 1_{A_i}(x),\ell_i(x),q_i(x))$ with $\deg\ell_i\le1$, $\deg q_i\le2$ (phases written in free coordinates of $A_i$ and extended to the cube), so $f=F\circ z$ for a Boolean $F$ on $3r$ bits, whose monomials use at most $r$ variables of each kind. Replacing each $\mathbf 1_{A_i}$ by Razborov's random product of $s=\lceil\log_2(r/\epsilon)\rceil$ random affine combinations of its defining forms (exact on $A_i$, error $2^{-s}$ off it) gives degree $\le r(s+3)$ and error $\le r2^{-s}$. No depth enters, and the Statement uses no literature (Razborov's product is elementary). With Smolensky's theorem (MOD$_3$ has $\deg_{\epsilon_0}\ge c_0\sqrt n$, quoted) it gives $\chi(\mathbf 1_{\{|x|\equiv0(3)\}})\ge c\sqrt n/\log n$ at every depth, likewise for majority (Razborov) - weaker than what [[S1420]] imports from linear bounds on $\chi(T^{\otimes m})$, but it is the depth-free benchmark against which [[S1346]] and the laws [[S1424]], [[S1425]] are measured: an improvement to $\deg_{\epsilon_0}\le C\chi^\beta$ with $\beta<1/4$ is the goal (see [[S1426]]).

## Evidence

`attacks/round29-depth/41-mod3-target.md` Proposition 2.1, Corollary 2.2.

## History

- 2026-10-10 created in round 29 by route 41.
- 2026-10-10 refereed Correct by round 29 route 43 (`attacks/round29-depth/43-referee-41.md` section S1421): $\deg_\epsilon$ is the approximating-polynomial degree over $\mathbb F_2$ under the uniform measure, the form in which Smolensky is quoted in S1346; the normal form $\mathbf 1_Ai^\ell(-1)^q$ (via the digit identity of Note 8f), the feature function $F$, Razborov's product and the union bound re-derived. Status set to refereed.
