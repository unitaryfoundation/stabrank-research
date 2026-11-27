---
id: S4576
aliases: [S4576]
kind: proposition
title: The span of the class A gadget contains only its seven phases, so the best phase basis is unique, with least Gram eigenvalue 0.0993
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round40-conditioning
uses: [S0001, S4532, S4571, S4573]
assumes: []
concludes: []
related: [S0137, S4509, S4461]
proofs: [attacks/round40-conditioning/M04-note.md]
referees: [attacks/round40-conditioning/referee-U09.md]
superseded_by:
tags: [round40, gadget, conditioning, gram, delta-0]
lean:
statement_sha: 16472dba01b0ad5f
---

## Statement

Let $V_A$ be the span of the seven phases of S4532 on $\mathbb F_2^6$. Up to scalars, these seven are the only full-support Clifford phases in $V_A$. The normalised Gram matrix has eigenvalues $\frac34,\frac34,\frac98,\frac98$ and $\nu/8$ for the three roots $\nu$ of $\nu^3-26\nu^2+156\nu-108$. So the largest least Gram eigenvalue over phase bases of $V_A$ is the least root over 8, about $0.0993$.

## Description

So for this span re-basing does nothing, and $\xi_V\le s/\lambda^*=70.5$ from the argument of S4509 is close to the true peak $64$. Proof: the seven phases give the values of $v\in V_A$ on the orbits of the pattern of zero blocks, and $v=\pm1$ leaves $\pm$ a phase, $\pm(\phi-2\delta_0)$, or Boolean functions of odd weight, none quadratic. All elements of $V_A$ are $\mathbb F_4^*$-invariant, which forces phases in the complex span to be real up to a constant.

## Evidence

`attacks/round40-conditioning/M04-note.md`, Proposition 7.1.

## History

- 2026-10-31 created in round 40 by agent M04.
- 2026-10-31 round 40 referee (`attacks/round40-conditioning/referee-U09.md`): Correct. Gram entries, cubic and least root recomputed. All four $(\tau,b)$ solutions and the equal-$\beta$ branch rechecked. $\mathbb F_4^*$-invariance gives reality. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
