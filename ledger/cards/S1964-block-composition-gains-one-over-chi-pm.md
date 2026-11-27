---
id: S1964
aliases: [S1964]
kind: theorem
title: block composition gains one - chi(F o g) >= chi^pm(g) + 1 for non-affine F when chi^pm(g) >= 2; for affine F the maximum can be attained
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round30-structure
uses: [S0001, S0373, S1960, S1961, S1963]
related: [S1486, S1707, S1425, S1966]
proofs: [attacks/round30-structure/18-block-composition.md]
referees: [attacks/round36-referee/referee-N109.md]
superseded_by:
tags: [composition, lower-bound, approximate-degree, round30]
statement_sha: 0b5ba90b48a294ba
---

## Statement

In the notation of [[S1486]], let $F$ depend on all $k\ge2$ inputs and $\chi^\pm(g)\ge2$. (a) If $\deg_{\mathbb F_2}F\ge2$ (in particular whenever $\chi(F)\ge2$), then $\chi(F\circ g)\ge\chi^\pm(g)+1$; if moreover some two-input restriction of $F$ is a product of literals $\ell_1(z_i)\ell_2(z_j)$, then $\chi(F\circ g)\ge\max(\chi(G_1),\chi(G_2))+1$ for the corresponding $G_1,G_2\in\{g,\mathbf 1-g\}$, and if $F$ has a restriction to $k'$ inputs that is a product of literals, $\chi(F\circ g)\ge\chi^\pm(g)+k'-1$. (b) If $F=z_1+\dots+z_k+c$ is affine, $\chi(F\circ g)\ge\max(\chi(g),\chi(\mathbf 1-g))$, with equality only if $\chi(\mathbf 1-2g)=\max(\chi(g),\chi(\mathbf 1-g))-1$; equality holds for $g=\mathrm{maj}_3$, where $\chi(F\circ g)=2=\max(\chi(F),\chi^\pm(g))$ for every $k$.

## Description

Proof (route 18, Lemma 4.1, Corollaries 4.3, 4.4, 4.7). Two-input restriction: if $F$ depends on $\ge2$ inputs, some square of the cube at a sensitive edge carries a function of both inputs (else $F$ depends on one input only); such a function is AND-type (weight 1), NAND-type (weight 3) or XOR-type. $\deg F\ge2$ iff some $\partial_i\partial_jF\ne0$ iff some square has odd weight (AND or NAND type). Fixing the other blocks at points with prescribed $g$-values, $\chi(F\circ g)$ is at least the rank of $G_a\otimes G_b$, $\mathbf 1-G_a\otimes G_b$ or $\mathrm{XOR}/\mathrm{XNOR}(g(x),g(y))$, $G\in\{g,\mathbf 1-g\}$, all of non-flat support when $\chi^\pm(g)\ge2$; then [[S1961]] (AND type, and its product form for $k'$ literals) and [[S1963]] (NAND, XOR). Non-flat $F$ have degree $\ge2$ (affine functions are flat indicators). Together with [[S1960]]: for $\chi(F),\chi^\pm(g)\ge2$, $\chi(F\circ g)\ge\max(\chi(F),\chi^\pm(g))$ and $\ge\chi^\pm(g)+1$. Not proved: $\chi(F\circ g)\ge\chi(F)+1$ for $\chi(F)\ge3$ (needs $k\ge4$; all $F$ on $\le3$ inputs have $\chi\le2$). Reading for [[S1425]]: the gains are additive, so along a composition tower they give only linear growth of $\chi$; the multiplicative forms stay open ([[S1966]]).

## Evidence

`attacks/round30-structure/18-block-composition.md` Section 4. Every exact value in route 18's table (Section 2) satisfies the bounds; the XOR-type equality case is $\mathrm{XOR}\circ\mathrm{maj}_3$.

## History

- 2026-10-10 created in round 30 by route 18.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N109.md`): Correct. All clauses follow: degree $\ge2$ gives an odd square, then S1961 or S1963(a); (b) by fixing blocks at $g=0$; the $\mathrm{maj}_3$ tower by $\frac12(\mathbf 1\mp h^{\otimes k})$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
