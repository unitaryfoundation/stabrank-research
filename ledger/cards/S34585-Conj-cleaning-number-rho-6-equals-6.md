---
id: S34585
aliases: [S34585]
kind: conjecture
title: rho(6) = 6 - the indicator of the odd vectors of weight 3 and 5 in F_2^6 is not spanned by 5 stabilizer states avoiding the units
status: stated
priority: parked
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S34580]
assumes: []
concludes: []
related: [S34583, S34584, S34586, S34345]
proofs: []
referees: []
superseded_by:
tags: [restricted-class, cleaning, small-values, finite-check, open]
lean:
statement_sha: aee71bc2855f34f4
---

## Statement

The function on $\mathbb F_2^6$ equal to $1$ on the $26$ vectors of weight $3$ or $5$ and $0$ elsewhere is not a linear combination of $5$ stabilizer states none of whose supports contains a vector of weight $1$. (With [[S34580]] and the doubling bound, this says $\rho(6)=6$.)

## Description

A finite check. Known: $5\le\rho(6)\le6$ ([[S34583]]); a $5$-family has the rigid shape of [[S34584]], and the pinned case with two flats $\{y_e=y_f=1\}$ is excluded there. Open cases: pinned families with at most one such flat, and families with a term having no private point. A yes keeps the values $\rho(4),\rho(5),\rho(6)=2,4,6$ on the line $2\mu-6$, the threshold slope of [[S34344]]; a no ($\rho(6)=5$) would be the first value below it.

## Evidence

`attacks/round52-first-rungs/63-window-charge-rho.md`, Sections 1.4 and 2.

## History

- 2026-11-22 created in round 52 by line 63.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). .
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.
