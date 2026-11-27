---
id: S34647
aliases: [S34647]
kind: question
title: Q - is tau_3(5) = 10 (it is 9 or 10), the first open cell of the tau_3 growth question after tau_3(4) = 8
status: stated
priority: parked
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S33623, S34644]
related: [S34642, S34643, S34645, S34646, S33624, S34437, S34432, S34433, S34071, S34072]
proofs: []
referees: []
superseded_by:
tags: [pencil, W-state, question, exact]
lean:
statement_sha: 743f99fb5e76a198
---

## Statement

Is $\tau_3(5)=\chi_{\rm sub}(W_3\otimes\mathbb C^5_{(1)})$ equal to $10$?

## Description

$9\le\tau_3(5)\le10$ by [[S34644]] and subadditivity. A $9$-term family is a $+1$ step with $\dim V/U=4$. Route of line 65: (1) DP$_5$ ([[S34645]]), which reduces the terms to kinds $L_{ab}$ (at most one per pair) and $H_{abc}$ (none or at least three per plane) by [[S34646]]; (2) a collinearity step on one plane, so that Theorem 48.1 ([[S34072]]) applies. Known partial fact: if two planes carry three terms each, the bra at $e_{abc}$ shows the three terms on $P_{abc}$ have proportional columns there, i.e. after the plane reduction of [[S34071]] they differ by monomial Cliffords. A yes gives $\tau_3(\ell)\ge\lceil3\ell/2\rceil+2$ for all $\ell\ge4$ via [[S34432]] and settles the instance $\ell=7$ of [[S34437]] ($\tau_3(7)\ge13$); the conjecture $\tau_3(\ell)=2\ell$ (see [[S34433]]) predicts $10$.

## Evidence

`attacks/round52-first-rungs/65-tau3-four.md`, Section 2.

## History

- 2026-11-22 created in round 52 by line 65.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). .
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.
