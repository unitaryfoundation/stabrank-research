---
id: S33927
aliases: [S33927]
kind: question
title: Q-ZP - are there C and eps_0 > 0 such that for every b and every k <= eps_0 b at most C non-stabilizer Q(i)-rational qubit states phi have chi(phi (x) W_b) <= ceil(b/2) + k?
status: stated
priority: parked
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S33120, S33924]
related: [S33925, S33344, S33126, S33130]
proofs: []
referees: []
superseded_by:
tags: [W-state, magic-qubit, question]
lean:
statement_sha: 1c715ac8e030c3f3
---

## Statement

Let $N(b,k)$ be the number of points $\varphi\in\mathbb P^1(\mathbb Q(i))$ that are not stabilizer states and satisfy $\chi(\varphi\otimes W_b)\le\lceil b/2\rceil+k$. Are there $C$ and $\varepsilon_0>0$ with $N(b,k)\le C$ for all $b$ and all $k\le\varepsilon_0b$?

## Description

By [[S33925]] a yes gives $\lambda_{\rm gen}>\frac12$ ([[S33344]]), through the zero-point inequality [[S33924]]: a pencil-spanning family of excess $e$ puts its coefficient zeros at cheap rational points, at most $6(e-1)$ of them at stabilizer points. The question asks for *few* points of near-minimal rank at each $b$. It does not ask for each point's rank to grow, so it is not [[S33126]]. Since $\kappa$ is Clifford-invariant, it is a statement about boundedly many Clifford classes. The harmonic classes of [[S33130]] have constructions of slope $\frac56$ only, so nothing known makes any non-stabilizer point cheap at excess $o(b)$.

## Evidence

`attacks/round52-first-rungs/43-pencil-tau.md`, Reduction 43.7 and Section 2.

## History

- 2026-11-22 created in round 52 by line 43.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). .
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.
