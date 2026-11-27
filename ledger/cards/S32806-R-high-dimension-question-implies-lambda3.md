---
id: S32806
aliases: [S32806]
kind: theorem
title: reduction - a positive answer to S32805 gives lambda(3) >= 1/2 + min(eps, delta / (51 2^d_0))
status: refereed
priority: archived
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0301, S0316, S0326, S0350, S32800, S32802]
assumes: [S32805]
concludes: [S32804]
related: [S0368, S0366]
proofs: [attacks/round52-first-rungs/01-lambda3-entangled.md]
referees: [attacks/round52-first-rungs/06-referee-01.md]
superseded_by:
tags: [W-state, lower-bound, reduction, entangled-terms]
lean:
statement_sha: 0b458d6b25c19ce8
---

## Statement

If $\varepsilon,\delta,d_0,b_0$ are as in a positive answer to [[S32805]], then $\gamma(3,b)\ge(\frac12+\min(\varepsilon,\frac{\delta}{51\cdot2^{d_0}}))\,b$ for all $b\ge b_0$; in particular $\lambda(3)>\frac12$.

## Description

Route file Section 2. Take an optimal decomposition $T$ (it is $Z_L$-odd by [[S0316]], [[S0326]]). Either the hypothesis of [[S32805]] applies and $|T|\ge(\frac12+\varepsilon)b$, or more than $\delta|T|$ terms have Schmidt rank at most $2$ or $R$-dimension below $d_0$; then [[S32800]] and [[S32802]] give $\delta|T|2^{-d_0}\le(|T|-t_4)+\sum_{T_4}2^{-\tilde d_s}\le25.2\,(|T|-\lceil b/2\rceil)$, and $|T|\ge b/2$.

## Evidence

`attacks/round52-first-rungs/01-lambda3-entangled.md`, Section 2, Reduction.

## History

- 2026-11-21 created in round 52 by line 01.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/06-referee-01.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
