---
id: S34790
aliases: [S34790]
kind: theorem
title: rho(7) >= 6 - five stabilizer states avoiding the units cannot span the indicator of the odd vectors of weight at least 3 in F_2^7
status: proved
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S34342, S34580, S34581, S34582, S34583]
assumes: []
concludes: []
related: [S34585, S34586, S34791, S34345]
proofs: [attacks/round52-first-rungs/70-referee-63.md]
referees: []
superseded_by:
tags: [restricted-class, cleaning, small-values]
lean:
statement_sha: 1f8e723480bde59e
---

## Statement

With $\rho$ as in [[S34342]]: $\rho(7)\ge6$.

## Description

So $\rho(\nu)\ge\nu-1$ at $\nu=5,6,7$, one more than Lemma J's floor $\nu-2$. Proof: with $5$ cleaners, [[S34582]](a) and $\rho(6)\ge5$ ([[S34583]]) give $t(a)=f(a)=0$ at every coordinate, so no support has a constant coordinate. Then $16$-point supports are $(3,2,2)$ 3-partition flats ([[S34581]]), at least three are needed ($2\cdot16+3\cdot8<57$), each holds $4$ of the $21$ weight-5 points and misses $\mathbf 1$. A support through $\mathbf 1$ without constant coordinates holds $\le3$ weight-5 points, and one not through $\mathbf 1$ holds $\le5$ (graph of weight-2 vectors in a 3-dimensional linear or affine space with full support). Count: $\le4k+3+5(4-k)\le20<21$. This is the input that makes the "doubling and merges leave the line $2\mu-6$ at $\mu=9$" remark of line 63 true ([[S34791]]).

## Evidence

`attacks/round52-first-rungs/70-referee-63.md`, Section 1.1.3.

## History

- 2026-11-22 created in round 52 by referee line 70 (fix card for line 63).
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). proved by a round-52 referee line; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
