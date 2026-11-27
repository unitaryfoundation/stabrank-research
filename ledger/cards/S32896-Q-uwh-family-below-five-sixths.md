---
id: S32896
aliases: [S32896]
kind: question
title: is there F with chi(W_b+F) + chi(W_b-F) + chi(F) <= (5/6 - eta) b for all large b? (would give lambda(3) < 5/6)
status: stated
priority: parked
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0004, S32894]
related: [S0350, S0319]
proofs: []
referees: []
superseded_by:
tags: [W-state, open, upper-bound]
lean:
statement_sha: 5c048b51e1a656cb
---

## Statement

Is $\liminf_{b\to\infty}\frac1b\min_F\bigl[\chi(W_b+F)+\chi(W_b-F)+\chi(F)\bigr]<\frac56$, the minimum over vectors $F$ on $b$ qubits?

## Description

A pure $W$-state question equivalent to lowering the slope $\frac56$ inside the $uwh$ product family of [[S32894]], where the value lies in $[\frac34,\frac56]$. The block choice $F=\sum_j|f_{B_j}\rangle$ gives $\frac56$; $\frac34$ would need three optimal decompositions of $W_b$ (up to scaling) of the form $T_1\cup T_2$, $T_1\cup T_3$, $T_2\cup T_3$ with $|T_i|=\frac B2+o(b)$. Natural candidates fail: blocks of size $4$ ($W_4=\frac12(u_4+w_4)$) give junk $F=\sum_C D^C_3$, which a CNOT circuit maps to $W_b$, so $\chi(F)=\frac b2$ and the total is $b$.

## Evidence

`attacks/round52-first-rungs/04-adversary.md`, Section 1.5 and Section 2 (O3).

## History

- 2026-11-21 created in round 52 by line 04 (adversary).
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). .
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.
