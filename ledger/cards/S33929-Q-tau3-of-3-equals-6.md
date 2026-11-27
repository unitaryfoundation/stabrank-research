---
id: S33929
aliases: [S33929]
kind: question
title: is tau_3(3) = 6, i.e. does W_3 times a generic weighted W_3 have stabilizer rank 6 (it is 5 or 6)?
status: stated
priority: parked
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S33623]
related: [S33624, S33923, S33926, S33928]
proofs: []
referees: []
superseded_by:
tags: [W-state, pencil, question, exact-values]
lean:
statement_sha: ae28978b0f9a4c5f
---

## Statement

Is $\tau_3(3)=6$? Equivalently ([[S33623]](a)), is $\chi\big(W_3\otimes(t_1|100\rangle+t_2|010\rangle+t_3|001\rangle)\big)=6$ for $t_1,t_2,t_3$ linearly independent over $\mathbb Q(i)$? Equivalently, is $6$ the least number of stabilizer states on four qubits whose span contains every $4\times4$ matrix with zero row and column $00$ and three equal rows indexed by $\mathbb F_2^2\setminus\{0\}$?

## Description

Known: $5\le\tau_3(3)\le6$. The four-qubit form is [[S33923]]. A five-term family must consist, up to one term, of maximally entangled stabilizer states with the properties listed there. Reduction: [[S33926]] implies a yes ([[S33928]]). The first open cell of the conjecture $\tau_3(\ell)=2\ell$ ([[S33624]]).

## Evidence

`attacks/round52-first-rungs/43-pencil-tau.md`, Section 43.5.

## History

- 2026-11-22 created in round 52 by line 43.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). answered by S34073 (yes).
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.
