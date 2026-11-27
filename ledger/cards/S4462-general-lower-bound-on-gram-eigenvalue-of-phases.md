---
id: S4462
aliases: [S4462]
kind: proposition
title: Every independent list of s phases has lambda_min >= (16 s)^(-(s-1))
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round39-fullsupport
uses: [S0001, S4461]
assumes: []
concludes: []
related: [S1365, S2385]
proofs: [attacks/round39-fullsupport/L02-note.md]
referees: [attacks/round39-fullsupport/referee-T03.md]
superseded_by:
tags: [gram, conditioning, warning, full-support, round39]
lean:
statement_sha: 1ba605cf888cf2a2
---

## Statement

Every linearly independent list of $s\ge1$ $\mathbb Z_4$-quadratic phases on $\mathbb F_2^n$ has $\lambda_{\min}(G)\ge(16s)^{-(s-1)}$. With S4461, $s-1\le\log_2(1/\Lambda(s))\le(s-1)\log_2(16s)$, where $\Lambda(s)$ is the infimum of $\lambda_{\min}$ over such lists.

## Description

Choose $s$ rows forming an invertible matrix $M$ of the matrix $(\phi_j(x))$. Rows proportional to a given row form a set containing a variety of degree sum at most $3(s-1)$, of density at least $2^{-3(s-1)}$ by Warning's second theorem. So $G\succeq2^{-3(s-1)}M^*M$. Since $\det M$ is a nonzero Gaussian integer and $\|M\|_F^2=s^2$, AM-GM gives $\sigma_{\min}(M)^2\ge(2s)^{-(s-1)}$ for $s\ge2$. The gap is a factor $\log s$ in the exponent.

## Evidence

`attacks/round39-fullsupport/L02-note.md`, Section 6.

## History

- 2026-10-31 created in round 39 by agent L02.
- 2026-10-31 round 39 referee (`attacks/round39-fullsupport/referee-T03.md`): Correct. Disjoint classes of density $\ge2^{-3(s-1)}$ by Warning, $G\succeq2^{-3(s-1)}M^*M$, nonzero Gaussian-integer determinant, AM-GM. All constants, including $(s-1)/s^2\ge1/(2s)$ and the case $s=1$, checked. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
