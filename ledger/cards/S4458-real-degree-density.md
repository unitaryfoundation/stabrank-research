---
id: S4458
aliases: [S4458]
kind: proposition
title: Density at least 2^(-D) for combinations of phases of real degree at most D, independent of the number of terms
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round39-fullsupport
uses: [S0001]
assumes: []
concludes: []
related: [S1481, S4450]
proofs: [attacks/round39-fullsupport/L01-note.md]
referees: [attacks/round39-fullsupport/referee-T02.md]
superseded_by:
tags: [density, degree, full-support, round39]
lean:
statement_sha: b7759bcaccacab06
---

## Statement

Fix coordinates on $\mathbb F_2^n$ and a quadratic phase $\phi_*$. If $\phi_1,\dots,\phi_s$ are quadratic phases with each $\phi_j\bar\phi_*$, written as a multilinear polynomial over $\mathbb C$ in $x\in\{0,1\}^n$, of degree at most $D$, then every nonzero combination of the $\phi_j$ has density at least $2^{-D}$.

## Description

The Schwartz-Zippel bound on the cube. It has no term in $s$: for example $\mathrm{span}\{1,(-1)^{x_lx_{l'}}:l<l'\}$ has density at least $\frac14$, although it has $1+\binom n2$ phases, a family size in the regime of the current lower bound for $Q(n)$. Tight on $(1-(-1)^{x_1x_2})/2$ and on $\delta_0$ for the tower, where $D=n$.

## Evidence

`attacks/round39-fullsupport/L01-note.md`, Section 9, Proposition 9.2.

## History

- 2026-10-31 created in round 39 by agent L01.
- 2026-10-31 round 39 referee (`attacks/round39-fullsupport/referee-T02.md`): Correct. The Schwartz-Zippel induction on the cube is complete, including $f_1=0$, $D=0$ and $D\ge n$. Both tight examples recomputed. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
