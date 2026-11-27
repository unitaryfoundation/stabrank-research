---
id: S32805
aliases: [S32805]
kind: question
title: do decompositions of W_3 (x) W_b made mostly of Schmidt-rank-4 terms of large R-dimension need (1/2 + eps) b terms?
status: stated
priority: parked
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0004, S0301, S32800, S32802]
related: [S0368, S32804, S32806, S32807]
proofs: []
referees: []
superseded_by:
tags: [W-state, open, lower-bound, entangled-terms]
lean:
statement_sha: a4c52a51513c4f04
---

## Statement

Are there $\varepsilon,\delta>0$, an integer $d_0$ and $b_0$ such that every decomposition $T$ of $\psi_{3,b}$, $b\ge b_0$, into $Z_L$-odd stabilizer states in which at least $(1-\delta)|T|$ terms have reduced state of rank $4$ on $L$ and $R$-support of dimension at least $d_0$, has $|T|\ge(\frac12+\varepsilon)b$?

## Description

The smallest configuration that the methods of round 52 line 01 cannot exclude. By [[S32800]] and [[S32802]] every other decomposition already satisfies $|T|-\lceil b/2\rceil\ge c\,b$, and if $\lambda(3)=\frac12$ every optimal decomposition is of this form with $\delta=o(1)$ and $d_0\to\infty$. The functionals used there kill such a term only when a free parameter (a $Z$-type string on $R$) matches the term's own data on its $R$-direction space, which a random parameter does with probability $2^{-\tilde d_s}$; what is missing is a reason for many such terms to share a killing parameter, or another invariant. Weaker than [[S0368]] in the sense that it concerns only one kind of term; implies R1 by [[S32806]]. The pure case is [[S32807]].

## Evidence

`attacks/round52-first-rungs/01-lambda3-entangled.md`, Section 2.

## History

- 2026-11-21 created in round 52 by line 01.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). .
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction. Priority was high.
