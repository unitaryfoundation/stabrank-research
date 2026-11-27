---
id: S0627
aliases: [S0627]
kind: conjecture
title: Conj - A_01(M) <= C M^theta for some theta < 1/2 (sub-square-root 0/1 exchange law)
status: stated
priority: parked
date: 2026-10-10
round: attacks/round29-depth
uses: [S0585]
assumes: []
concludes: []
related: [S0386, S0426, S0156, S0628, S0630]
proofs: []
referees: []
superseded_by:
tags: [exact, 2-adic, exchange, 0/1-target, open]
lean:
statement_sha: c0e2a2e2de95c0b9
---

## Statement

There are constants $C$ and $\theta<\frac12$ such that $A_{01}(M)\le CM^\theta$ for all $M\ge1$ ([[S0585]]).

## Description

The weakest polynomial exchange law that the round-29 reductions can use: it implies the goal [[S0023]] by [[S0628]], working at any layer $k>2/(1-2\theta)$, and gives $\chi(T^{\otimes m})\ge m^{\alpha}$ for every $\alpha<1/\theta$. It is weaker than the first clause of [[S0386]] ($\theta<3/10$), than [[S0426]] ($A(M)\le2\log_2M$, since $A_{01}\le A$) and than [[S0156]] at $\theta<1/2$. Its negation is equivalent to $\limsup_M\log A_{01}(M)/\log M\ge\frac12$, which is what the failure of the goal forces ([[S0630]]); so the conjecture is the exact place where the universal route must win. All computed values satisfy $A(M)\le2\log_2M$.

## Evidence

`attacks/round29-depth/01-general-k.md` §4.

## History

- 2026-10-10 created in round 29 by route 01.
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction. Priority was high.
