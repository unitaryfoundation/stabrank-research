---
id: S32897
aliases: [S32897]
kind: question
title: does psi_{3,6} have a five-term decomposition one of whose terms is a single basis state? (would give lambda(3) <= 3/4)
status: stated
priority: parked
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0301, S0323, S32980]
related: [S0369, S0319]
proofs: []
referees: []
superseded_by:
tags: [W-state, open, upper-bound, computation]
lean:
statement_sha: ec4aba0b129ff95e
---

## Statement

Are there a string $x\in\mathbb F_2^{9}$ and $\alpha\ne0$ with $\chi(\psi_{3,6}+\alpha|x\rangle)=4$?

## Description

Equivalently, some optimal decomposition of $\psi_{3,6}$ ($\gamma(3,6)=5$, [[S0323]]) contains a basis state as a term. By [[S32895]] with $(c,t,j)=(6,4,1)$ this gives $\gamma(3,6l)\le4l+\lceil l/2\rceil$ and $\lambda(3)\le\frac34$. A finite question for the $(3,6)$ machinery of [[S0369]]; on the block decomposition the point term is $|111\rangle\otimes(|f_{B_1}\rangle+|f_{B_2}\rangle)$, two strings, which gives only $\frac56$. Not decided by hand.

## Evidence

`attacks/round52-first-rungs/04-adversary.md`, Section 1.5 and Section 2 (O3).

## History

- 2026-11-21 created in round 52 by line 04 (adversary).
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). .
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.
