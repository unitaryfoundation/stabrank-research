---
id: S34583
aliases: [S34583]
kind: theorem
title: small values of the cleaning number - 5 <= rho(6) <= 6, rho(7) <= 8, rho(8) <= 10, rho(9) <= 13, so rho(mu) <= 2 mu - 6 for 4 <= mu <= 8
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S34343, S34580, S34581, S34582]
assumes: []
concludes: []
related: [S34345, S34585, S34586]
proofs: [attacks/round52-first-rungs/63-window-charge-rho.md]
referees: [attacks/round52-first-rungs/70-referee-63.md]
superseded_by:
tags: [restricted-class, cleaning, small-values]
lean:
statement_sha: 5fa41c2685611abb
---

## Statement

With $\rho$ as in [[S34342]]: $5\le\rho(6)\le6$, $\rho(7)\le8$, $\rho(8)\le10$, $\rho(9)\le13$. Together with $\rho(4)=2$, $\rho(5)=4$ ([[S34343]]): $\rho(\mu)\le2\mu-6$ for $4\le\mu\le8$.

## Description

Upper bounds: the doubling bound of [[S34343]](d), valid for $\rho$ by [[S34580]]. Lower bound at $6$: with $4$ cleaners, [[S34582]](a) and $\rho(5)=4$ force every cleaner to straddle every coordinate; three cleaners then have $8$ points, are $(2,2,2)$ 3-partition flats ([[S34581]]) and miss the six weight-5 points, whose span contains a unit. The values lie exactly on slope $2$, the threshold of [[S34344]]; doubling and merges do not continue the line $2\mu-6$ past $8$.

## Evidence

`attacks/round52-first-rungs/63-window-charge-rho.md`, Section 1.4 (upper bounds, Proposition 1.4).

## History

- 2026-11-22 created in round 52 by line 63.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/70-referee-63.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
