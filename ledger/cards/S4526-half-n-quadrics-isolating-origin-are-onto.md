---
id: S4526
aliases: [S4526]
kind: proposition
title: ceil(n/2) quadrics with only common zero the origin map onto F_2^r, so their sieve for the origin has all 2^r terms
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round39-fullsupport
uses: [S0001]
assumes: []
concludes: []
related: [S4525, S4520]
proofs: [attacks/round39-fullsupport/L08-note.md]
referees: [attacks/round39-fullsupport/referee-T16.md]
superseded_by:
tags: [barrier, chevalley-warning, round39]
lean:
statement_sha: 20073314fe649901
---

## Statement

Let $r=\lceil n/2\rceil$ and let $q_1,\dots,q_r$ be quadrics on $\mathbb F_2^n$ with $q_i(0)=0$ whose only common zero is $0$. Then $\Phi=(q_1,\dots,q_r):\mathbb F_2^n\to\mathbb F_2^r$ is onto, and the only $F:\mathbb F_2^r\to\mathbb C$ with $F\circ\Phi=\delta_0$ is the point indicator of $0$ on $\mathbb F_2^r$, whose $2^r$ Fourier coefficients are all nonzero.

## Description

For $y\ne0$, the $r-1$ quadrics $u\cdot\Phi$, $u\in y^\perp$ in a basis, have degree sum below $n$, so they have a nonzero common zero, and it maps to $y$. So a decomposition below $2^{\lceil n/2\rceil}$ must have a spectrum spanning more than $\lceil n/2\rceil$ dimensions.

## Evidence

`attacks/round39-fullsupport/L08-note.md`, Proposition 3.2.

## History

- 2026-10-31 created in round 39 by agent L08.
- 2026-10-31 round 39 referee (`attacks/round39-fullsupport/referee-T16.md`): Correct. $2r-2<n$; the nonzero zero $x$ has $\Phi(x)\in\{0,y\}$ and $\Phi(x)\ne0$. Onto gives $F=\delta_0$ with all coefficients $2^{-r}$. Case $r=1$ (empty system) and examples at $n=1,2,3,4$ checked. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
