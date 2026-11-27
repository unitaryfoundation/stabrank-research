---
id: S4453
aliases: [S4453]
kind: theorem
title: Density exponent is tensor stable - s terms of a product family have density at least s^(-kappa); tower phases have s^(-2)
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round39-fullsupport
uses: [S0001]
assumes: []
concludes: []
related: [S4451, S2107]
proofs: [attacks/round39-fullsupport/L01-note.md]
referees: [attacks/round39-fullsupport/referee-T01.md]
superseded_by:
tags: [full-support, density, tensor, anti-concentration, round39]
lean:
statement_sha: b653e087e764f6f5
---

## Statement

Let $X=X_1\times\dots\times X_m$ be finite, $\Phi_i$ a linearly independent set of functions on $X_i$, and $\kappa\ge0$ such that for all $i$ and $w\ge1$, every combination of exactly $w$ elements of $\Phi_i$ with all coefficients nonzero has density at least $w^{-\kappa}$. Then every combination of exactly $s\ge1$ distinct products $\phi_1\otimes\dots\otimes\phi_m$ with $\phi_i\in\Phi_i$, with all coefficients nonzero, has density at least $s^{-\kappa}$. In particular, if $\varpi_1,\dots,\varpi_m$ are nonconstant quadratic phases on disjoint blocks of variables and $\phi_S=\prod_{i\in S}\varpi_i$, then every nonzero combination of $s$ of the $\phi_S$ has density at least $s^{-2}$.

## Description

A biased form of the Fourier uncertainty principle: for fixed values of the other blocks, the first block sees a nonzero combination of at most $w$ elements, and the term with fewest continuations has at most $s/w$ terms. The bound is independent of $m$ and of which sets $S$ occur. Tight on $\delta_0$ on the tower: $s=2^m$, density $4^{-m}$.

So polynomial density survives tensoring: a counterexample to density $\ge s^{-\kappa}$ cannot come from tensor powers of an independent family that obeys it. The hypothesis of linear independence is needed for the nonvanishing of the inner functions.

## Evidence

`attacks/round39-fullsupport/L01-note.md`, Section 4, Theorem 4.1, Corollary 4.2.

## History

- 2026-10-31 created in round 39 by agent L01.
- 2026-10-31 round 39 referee (`attacks/round39-fullsupport/referee-T01.md`): Correct. Induction with $s_{\alpha_0}\le s/w$ uses $\kappa\ge0$ and independence correctly. For the phases, $\kappa=2$ needs level sets of mass at most $\frac34$, rechecked; zero coefficients reduce to $s'\le s$. Tight on the tow
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
