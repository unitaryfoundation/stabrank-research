---
id: S32832
aliases: [S32832]
kind: question
title: is lambda(a) = lim_b gamma(a,b)/b > 1/2 for some fixed a >= 3? (first slope above the additive bound; gives liminf chi(D^n_2)/n > 1/2)
status: stated
priority: parked
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0301, S0350]
assumes: []
concludes: []
related: [S0320, S0366, S0368, S32831, S32833]
proofs: []
referees: []
superseded_by:
tags: [W-state, open, lower-bound, layer-constant]
lean:
statement_sha: 8fedddc82532bcb6
---

## Statement

Is there $a\ge3$ with $\lambda(a)>\frac12$, where $\lambda(a)=\lim_{b\to\infty}\gamma(a,b)/b$ ([[S0350]])?

## Description

The fixed-$a$ form of the round-52 target R1 ($a=3$). Since $\gamma(a,b)\ge\gamma(a',b)$ for $a'\le a$, $\lambda$ is nondecreasing in $a$, so the question is equivalent to $\lambda(a)>\frac12$ for all large $a$, and $a=3$ is the strongest case. Because $\lambda(a)=\inf_b\gamma(a,b)/b$, a positive answer with $\lambda(a)\ge\frac12+\delta$ gives $\gamma(a,b)\ge(\frac12+\delta)b$ for every $b$ and, through $\chi(D^n_2)\ge\gamma(a,n-a)$ ([[S0320]]), $\liminf_n\chi(D^n_2)/n\ge\frac12+\delta$. Known: $\frac12\le\lambda(3)\le\frac56$ and $\lambda(3)=\frac12+\frac12\delta_3$ with $\delta_3$ the density of $b$ where $\gamma(3,\cdot)$ jumps by $2$ ([[S0366]]).

Sufficient conditions: [[S0368]] at $a=3$, and the weaker [[S32831]] at any $a$ ([[S32833]]). A local equivalent (`02-fixed-a-slope.md`, Proposition 6): $\lambda(a)>\frac12$ iff for some $\eta>0$ and all large $b$ every decomposition with at most $(\frac12+\eta)b$ terms admits a projection with $|u_R|\ge2$, followed by the two-column restriction, that removes a term and lowers the total row presence by at least $a+1$.

## Evidence

`attacks/round52-first-rungs/00-brief.md`, `attacks/round52-first-rungs/02-fixed-a-slope.md`.

## History

- 2026-11-21 created in round 52 by line 02 (the coordinator may merge it with a line-01 card for $\lambda(3)$).
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). .
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction. Priority was high.
