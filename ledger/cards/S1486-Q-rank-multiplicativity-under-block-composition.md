---
id: S1486
aliases: [S1486]
kind: question
title: rank under block composition - is chi(F o g) >= (chi(F) chi(g))^c for 0/1 functions F, g, the one test case for S1425
status: deprecated
priority: normal
date: 2026-10-10
round: attacks/round29-depth
uses: [S0001, S0314]
related: [S1425, S1423, S1960, S1964, S1966]
proofs: [attacks/round30-structure/18-block-composition.md]
referees: [attacks/round29-depth/45-referee-44.md]
superseded_by: S1960
tags: [question, composition, approximate-degree, round29]
lean:
statement_sha: 8f7737d0d06f800f
---

## Statement

For $F:\mathbb F_2^k\to\{0,1\}$ depending on each of its $k$ inputs and nonconstant $g:\mathbb F_2^m\to\{0,1\}$ let $F\circ g(x^1,\dots,x^k)=F(g(x^1),\dots,g(x^k))$ on $\mathbb F_2^{km}$, and $\chi^\pm(g)=\min(\chi(g),\chi(\mathbf 1-g))$. Is there an absolute $c>0$ with $\chi(F\circ g)\ge(\chi(F)\chi^\pm(g))^c$ for all such $F,g$?

## Description

Known (route 44 Section 1.4, re-derived by route 45): $\chi(F\circ g)\ge\chi(F)$ (restrict each block to a line on which $g$ is nonconstant; [[S0314]] and $X$ gates) and, $F$ depending on its first input, $\chi(F\circ g)\ge\chi^\pm(g)\ge\chi(g)-1$ (fix the other blocks); upper bound $\chi(F\circ g)\le\chi_\otimes(F)(\chi(g)+1)^k\le2^k\chi(F)(\chi(g)+1)^k$ with $\chi_\otimes$ the product-state rank (each factor $a(\mathbf 1-g)+bg$ has rank $\le\chi(g)+1$). The hypotheses exclude trivial counterexamples to the unrestricted form: $F\equiv1$ gives $\chi(F\circ g)=1$ for every $g$, and $F=1-z_1$, $g=\mathbf 1-\mathbf 1_A$ ($\chi(g)=2$) gives $F\circ g=\mathbf 1_A\otimes\mathbf 1$ of rank $1$. Heuristically approximate degree is roughly multiplicative under composition (e.g. $\mathrm{maj}_k\circ\mathrm{maj}_k$; no composition theorem for $\mathbb F_2$-approximate degree under the uniform measure is quoted), so a polynomial law $\deg_\epsilon\le C\chi^\beta$ ([[S1425]]) for compositions needs $\chi$ to be at least polynomially multiplicative here; a strongly submultiplicative composition would refute [[S1425]] and the approximate-degree law [[S1423]]. Tensor, XOR, AND and OR products are harmless (only $\chi(f\otimes g)\ge\max$ is needed there); composition is the one structural mechanism found by route 44 that could produce a counterexample.

## Evidence

`attacks/round29-depth/44-approx-degree.md` Section 1.4.

## History

- 2026-10-10 created in round 29 by route 44.
- 2026-10-10 checked by round 29 route 45 (`attacks/round29-depth/45-referee-44.md` section Questions): the original question has trivial negative answers ($F\equiv1$; $F=1-z_1$ with $g=\mathbf 1-\mathbf 1_A$). Statement (unbuilt) amended: old "For $F:\mathbb F_2^k\to\{0,1\}$ and nonconstant $g$ ... with $\chi(F\circ g)\ge(\chi(F)\chi(g))^c$ for all such $F,g$?", new: $F$ depending on each input, $\chi(g)$ replaced by $\chi^\pm(g)=\min(\chi(g),\chi(\mathbf 1-g))$. Description: the bound $\chi(F\circ g)\ge\chi(g)-1$ needs $F$ nonconstant; upper bound stated with the product-state rank; multiplicativity of approximate degree marked heuristic. Question, status stays `stated`.
