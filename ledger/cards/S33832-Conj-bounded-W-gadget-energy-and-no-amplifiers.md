---
id: S33832
aliases: [S33832]
kind: conjecture
title: Conj bounded W-gadget energy and no amplifiers - every gadget of S33001 has energy at most C(a-b), and no weighted gadget has b rho^2 >= a
status: stated
priority: parked
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S0004, S33001, S33830]
assumes: []
concludes: []
related: [S33004, S33537, S33831, S33504, S33533]
proofs: []
referees: []
superseded_by:
tags: [W-state, stability, gadget, NORM-BASED, open]
lean:
statement_sha: 64b2f9c86cf6c135
---

## Statement

With weighted gadgets, ratio $\rho$ and energy $e_G$ as in [[S33830]]: (i) there is $C$ with $e_G\le C(a-b)$ for every $(a,b,D)$-gadget of [[S33001]] (ratio $1$); (ii) every weighted $(a,b)$-gadget with $b\ge1$ has $b\rho^2<a$.

## Description

The gadget-side shadow of the bounded-coefficient conjecture: [[S33537]] at excess $0$ implies both clauses ([[S33831]]). Clause (i) implies, by [[S33830]](c), that gadget dimension is bounded, $2^{D+1}/(D+1)^2\le C$, i.e. a no to the second question of [[S33004]]; known values of $e_G/(a-b)$ are $1$ and $2$. Clause (ii) is new: an amplifier (exported weights of modulus $\rho$ with $b\rho^2\ge a$) would give optimal decompositions of $W_{a^H}$ with unbounded $\ell^2$ mass by terms no higher-dimensional than the gadget's, so it would refute [[S33537]] and leave [[S33230]] and WM ([[S33122]]) untouched. By [[S33830]](d) an amplifier needs at least three terms, or two terms one of which has dimension $\le2$; the first cases with three terms are $(7,1)$ with $\rho^2\ge7$, $(8,2)$ with $\rho^2\ge4$, $(9,3)$ with $\rho^2\ge3$. Each case is a finite check (a computation, not done in the route file).

## Evidence

`attacks/round52-first-rungs/40-coefficient-bound-W.md`, Sections 1.2 and 2 (Q1, Q2).

## History

- 2026-11-22 created in round 52 (wave 4) by line 40.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). .
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.
