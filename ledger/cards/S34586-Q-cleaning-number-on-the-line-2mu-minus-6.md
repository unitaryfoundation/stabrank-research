---
id: S34586
aliases: [S34586]
kind: question
title: is rho(mu) <= 2 mu - 6 for all mu >= 4 - a yes refutes S34345 and caps the single-hull window route at its threshold
status: stated
priority: parked
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S34342, S34580]
assumes: []
concludes: []
related: [S34345, S34344, S34583, S34585, S34582]
proofs: []
referees: []
superseded_by:
tags: [restricted-class, cleaning, open]
lean:
statement_sha: 8d7cb9baca84ffc2
---

## Statement

With $\rho$ as in [[S34342]] (phase-free by [[S34580]]): is $\rho(\mu)\le2\mu-6$ for every $\mu\ge4$?

## Description

All known values and upper bounds lie on or below this line for $4\le\mu\le8$ ([[S34583]]), with equality at $\mu=4,5$; the threshold of the reduction [[S34344]] is exactly slope $2$. A yes would refute [[S34345]] and show that the window lemma cannot give the weak form of HW$_2$. The two known constructions do not continue the line: doubling gives $\rho(9)\le13$, and one-coordinate merges ([[S34582]](b)) need an optimal family with a coordinate straddled by $\le1$ cleaner, which [[S34582]](a) forbids once the previous increment is $\le2$ and $\mu\ge6$. First open case: $\rho(9)\le12$. Partial negative answers (one $\mu$ above the line) do not prove [[S34345]].

## Evidence

`attacks/round52-first-rungs/63-window-charge-rho.md`, Sections 1.3, 1.4 and 2.

## History

- 2026-11-22 created in round 52 by line 63.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). .
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.
