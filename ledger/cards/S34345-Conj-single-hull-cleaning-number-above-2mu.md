---
id: S34345
aliases: [S34345]
kind: conjecture
title: single-hull cleaning - cancelling the junk of one full hull of mu pairs by stabilizer states avoiding its pairs costs 2 mu + omega(1) terms, rho(mu) - 2 mu -> infinity
status: stated
priority: parked
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S34342]
assumes: []
concludes: []
related: [S33894, S34343, S34344]
proofs: []
referees: []
superseded_by:
tags: [restricted-class, junk, cleaning, open]
lean:
statement_sha: 49c44cde1bf09235
---

## Statement

With $\rho(\mu)=\min_G\rho(\mu,G)$ as in [[S34342]]: $\rho(\mu)-2\mu\to\infty$ as $\mu\to\infty$. That is, for every graph $G$ on $[\mu]$, writing $y\mapsto(-1)^{e_G(y)}$ on the odd vectors of weight $\ge3$ in $\mathbb F_2^\mu$ (and $0$ elsewhere) as a linear combination of stabilizer states whose supports contain no vector of weight $1$ needs $2\mu+f(\mu)$ terms, with $f$ unbounded.

## Description

The smallest statement found by line 55 that would give the weak form of HW$_2$ ([[S33894]]) and $h_3(n)-n\to\infty$, through [[S34344]]; the linear form $\rho(\mu)\ge(2+\delta)\mu$ gives $h_2(n)\ge(1+\frac\delta8)(n-1)$. It concerns one hull, has no $n$, and has an explicit $\pm1$ target. Known ([[S34343]]): $\mu-2\le\rho(\mu)\le\mu\lceil\log_2\mu\rceil$; $\rho(3),\rho(4),\rho(5)=1,2,4$. So the only known construction is consistent with it (it gives $\bar\rho(32)\le98$). Covering alone cannot prove it unless the covering constant exceeds $2$: the covering number satisfies $\mu-2\le\kappa(\mu)\le2.76\mu+1$, the upper bound from random 3-partition flats, which avoid all units and contain up to $\frac29$ of the weight-3 points. So a proof must use exact cancellation, as the cross-ratio does at $\mu=5$. In hull-only decompositions the analogous number is $\ge(\mu-1)(\mu-2)/2$ (line 55, Section 1.6).

## Evidence

`attacks/round52-first-rungs/55-hw2-matchings.md`, Sections 1.4, 1.5 and 2.

## History

- 2026-11-22 created in round 52 by line 55.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). .
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.
