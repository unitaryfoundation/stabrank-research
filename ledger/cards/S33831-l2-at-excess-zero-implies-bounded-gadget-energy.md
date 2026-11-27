---
id: S33831
aliases: [S33831]
kind: theorem
title: reduction - the bounded-coefficient conjecture S33537 (already at excess 0) implies bounded W-gadget energy and no amplifiers (S33832), hence bounded gadget dimension
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S0004, S33001, S33830]
assumes: [S33537]
concludes: [S33832]
related: [S33004, S33681, S33531]
proofs: [attacks/round52-first-rungs/40-coefficient-bound-W.md]
referees: [attacks/round52-first-rungs/45-referee-40.md]
superseded_by:
tags: [W-state, stability, gadget, reduction, NORM-BASED]
lean:
statement_sha: 48851d474c043a39
---

## Statement

S33537 implies S33832. Precisely, if S33537 holds at $K=0$ with constant $C$ (for $m\ge m_0$), then every gadget of S33001 has $e_G\le C(a-b)$ and support dimension $D\le D_C$, the largest $D$ with $2^{D+1}/(D+1)^2\le C$, and every weighted gadget with $b\ge1$ has $b\rho^2<a$.

## Description

Corollary 2 of the route file. At excess $0$ the representation is unique, so the decompositions $S_H$ of [[S33830]] (sizes $a^H\to\infty$) must have $\|\hat c\|_2^2\le C$; by [[S33830]](a) this gives $e_G/(a-b)\le C$, by (c) the dimension bound, and by (b) the exclusion of amplifiers. Examples: $C=2$ gives $D\le5$, any $C<4$ gives $D\le6$. Every valid $C$ is $\ge2$ (the 5-gadget families have limit $2$). So the $\ell^2$ route to [[S33230]] (via [[S33681]]) contains the bounded case of [[S33004]] and the amplifier question; a single amplifier refutes it while W-stability survives.

## Evidence

`attacks/round52-first-rungs/40-coefficient-bound-W.md`, Section 1.2 (Corollary 2).

## History

- 2026-11-22 created in round 52 (wave 4) by line 40.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/45-referee-40.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
