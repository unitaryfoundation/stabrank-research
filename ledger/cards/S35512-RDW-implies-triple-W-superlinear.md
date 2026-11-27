---
id: S35512
aliases: [S35512]
kind: theorem
title: reduction - a yes to S35510 gives chi(W_m (x) W_m (x) W_m) >= 2 m^(1+2 theta)/C^2, hence a yes to S34138
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round53-pg
uses: [S0001, S35504]
assumes: [S35510]
concludes: [S34138]
related: [S35263, S35507]
proofs: [attacks/round53-pg/09-superlinear-third-layer.md]
referees: [attacks/round53-pg/11-referee-09.md]
superseded_by:
tags: [W-state, third-layer, dimension, reduction]
lean:
statement_sha: 06c5bdadf2a1d782
---

## Statement

If [[S35510]] has a positive answer with constants $\theta,C$, then $\chi(W_m\otimes W_m\otimes W_m)\ge\frac2{C^2}m^{1+2\theta}$ for all $m\ge m_0$, so [[S34138]] has a positive answer with every $\varepsilon<2\theta$.

## Description

Proof: [[S35504]](b) gives $\sum_s(d_{12}(s)+2)^2\ge4m^2\lceil m/2\rceil\ge2m^3$; the hypothesis bounds the same sum by $C|T|m^{2-2\theta}$; so $|T|\ge2m^{1+2\theta}/C$ and $\chi\ge|T|/C$. No input about $\gamma(m,m)=\chi(W_m\otimes W_m)$ is used. For $\theta>\frac12$ the conclusion is Q3W$_2$ ([[S35263]], $m^{2+\epsilon}$), which gives the goal.

## Evidence

`attacks/round53-pg/09-superlinear-third-layer.md`, Section 1.5 (T3).

## History

- 2026-11-22 created in round 53 by line 09.
- 2026-11-23 adopted into the ledger from round 53 (`attacks/round53-pg/`); refereed by attacks/round53-pg/11-referee-09.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
