---
id: S32871
aliases: [S32871]
kind: question
title: good triple - does every decomposition of delta_{n,2} with at most n terms have a 3-set C with at most (1/2 - eps) n terms entangled across C without C-local X-symmetry?
status: stated
priority: parked
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0004, S0301, S0367]
related: [S0368, S32872, S32863]
proofs: []
referees: []
superseded_by:
tags: [Dicke, second-layer, W-product, open]
lean:
statement_sha: bb87952ff652fa43
---

## Statement

For a $3$-set $C\subseteq[n]$ let $\Pi_C=\frac14(1-Z^C)(1-Z^{[n]\setminus C})$, and for a stabilizer state $s$ say $E_C(s)$ holds if $\Pi_Cs\neq0$ and $\Pi_Cs$ lies in the class $T_E$ of [[S0367]] for the split $L=C$, $R=[n]\setminus C$ (its $L$-support has at least two points and all its $L$-local symmetries are of $Z$-type). Are there $\varepsilon>0$ and $n_0$ such that for every $n\ge n_0$ and every set $T$ of at most $n$ stabilizer states with $\delta_{n,2}\in\operatorname{span}T$, some $3$-set $C$ has $|\{s\in T:E_C(s)\}|\le(\frac12-\varepsilon)n$?

## Description

A whole-layer form of the missing lemma [[S0368]]: the split is chosen after the decomposition, and only decompositions of $\delta_{n,2}$ (constrained by [[S32863]] and the route file's Theorem D) are concerned. A yes gives $\chi(D^n_2)\ge(\frac12+\frac{2\varepsilon}{49})n-2$ ([[S32872]]). The averaged condition $\sum_{s\in T}\Pr_C[E_C(s)]\le(\frac12-\varepsilon)n$ over a uniform $3$-set suffices. $E_C(s)$ fails when $C$ avoids the balanced coordinates of $s$, so only spread terms matter; heuristically a spread term of dimension $d$ with a generic quadratic phase satisfies $E_C(s)$ for all but a $2^{3-d}$ fraction of $C$, so a yes must use the decomposition, not single terms.

## Evidence

`attacks/round52-first-rungs/03-d2-slope.md`, Section 1.6.

## History

- 2026-11-21 created in round 52 by line 03.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). .
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.
