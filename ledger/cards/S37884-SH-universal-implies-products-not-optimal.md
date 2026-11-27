---
id: S37884
aliases: [S37884]
kind: theorem
title: reduction - SH(theta) of S37746 with theta > 1 implies chi(W_m^(x)3) < (m/2)^3 for all large m = 2n with n coprime to 30, i.e. product decompositions of W_m^(x)3 are not optimal there
status: proved
priority: archived
date: 2026-11-23
round: attacks/round57-layer-three
uses: [S0001, S0004, S37883]
assumes: []
concludes: []
related: [S37881, S37882, S37747, S37746]
proofs: [attacks/round57-layer-three/07-referee-03.md]
referees: []
superseded_by:
tags: [third-layer, W-state, reduction, upper-bound, structure]
lean:
statement_sha: dbf6e34fedd596dc
---

## Statement

If SH$(\theta)$ of S37746 holds for some $\theta>1$ with constants $c_0,m_0$, then $\chi(W_m\otimes W_m\otimes W_m)<(m/2)^3$ for every $m=2n$ with $\gcd(n,30)=1$, $m\ge m_0$ and $c_0m^\theta>m/2$.

## Description

If $\chi(W_m^{\otimes3})=(m/2)^3$ at such an $m$, the box decomposition of [[S37883]] is an optimal decomposition of $W_m^{\otimes3}$ (shape $(m,m,m)$, inside the window of SH) in which every Pauli with two $X$-ones in one block fixes at most $m/2<c_0m^\theta$ terms, contradicting SH$(\theta)$. (The product upper bound $\chi(W_m^{\otimes3})\le(m/2)^3$ is the tensor product of pair decompositions.)

Meaning: the universal quantifier of SH ("every optimal decomposition") makes SH$(\theta>1)$ carry an unproved *upper* bound on $\chi(W_m^{\otimes3})$ besides the lower bound it is meant to give; SH$(\theta>1)$ is false if product decompositions are optimal, which is the scenario where the goal holds most strongly. The existential form SH$_\exists$ ([[S37881]]) is immune and suffices for the reduction to [[S0622]] ([[S37882]]). No card states the conclusion as an open question; `concludes` is empty.

## Evidence

`attacks/round57-layer-three/07-referee-03.md` §1.5 (Corollary after the box decomposition).

## History

- 2026-11-23 created in round 57 by referee 07 (of line 03).
- 2026-11-23 adopted into the ledger from round 57 (`attacks/round57-layer-three/`); one-sided assumes/concludes moved to related: S37746; proved; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
