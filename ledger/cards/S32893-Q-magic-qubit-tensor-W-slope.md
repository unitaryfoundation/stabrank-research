---
id: S32893
aliases: [S32893]
kind: question
title: is lim chi((|0> + 2|1>) tensor W_b)/b > 1/2? (would give lambda(3) > 1/2)
status: stated
priority: parked
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0004, S32892]
related: [S0368, S0350, S0320]
proofs: []
referees: []
superseded_by:
tags: [W-state, open, lower-bound]
lean:
statement_sha: 61c3af46f3c39dff
---

## Statement

Is $\lim_{b\to\infty}\chi\bigl((|0\rangle+2|1\rangle)\otimes W_b\bigr)/b>\frac12$?

## Description

By [[S32892]] the limit exists, lies in $[\frac12,\lambda(3)]$, and a positive answer gives $\lambda(3)>\frac12$. The target lives on $1+b$ qubits and has two rows, $W_b$ and $2W_b$; by the slice lemma [[S0373]] a decomposition with $r$ terms is a decomposition $W_b=\sum_jc_ju_j$ (at most $r$ nonzero terms) together with phases $\mu_j$ and Paulis $P_j$ with $\sum_jc_j\mu_jP_ju_j=2W_b$ (plus terms supported on the $|1\rangle$-row only). Known: $\chi=2$ at $b=1,2$ (the first factor is not a stabilizer state, the second is); $\chi(\cdot)\ge\lceil b/2\rceil$ by restricting the magic qubit; upper bound $\frac56b+O(1)$. All counting constraints known for $\psi_{3,b}$ have analogues here.

## Evidence

`attacks/round52-first-rungs/04-adversary.md`, Section 1.4 and Section 2 (O2).

## History

- 2026-11-21 created in round 52 by line 04 (adversary).
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). .
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction. Priority was high.
