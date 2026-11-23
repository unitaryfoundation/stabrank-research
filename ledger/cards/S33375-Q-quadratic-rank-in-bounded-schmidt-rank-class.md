---
id: S33375
aliases: [S33375]
kind: question
title: is the rank of W_a (x) W_b over terms of bounded Schmidt rank across L|R (already products) at least c ab
status: stated
priority: normal
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0001, S0004, S0301]
related: [S0339, S0338, S32941, S33372, S33373, S0350]
proofs: []
referees: []
superseded_by:
tags: [W-state, open, lower-bound]
lean:
statement_sha: dcc576f444e9e157
---

## Statement

Fix $j\ge0$. Is there $c_j>0$ such that for all $a,b\ge1$ every decomposition of $\psi_{a,b}$ into stabilizer states whose reduced states on the first $a$ qubits have rank at most $2^j$ has at least $c_j\,ab$ terms? The case $j=0$ (all terms products across the split) is already open.

## Description

Route file Section 2 (Q18). A class version of [[S0339]]. Known for $j=0$: at least $\max(\frac{14}{11},\frac3{2+9/(4a)})\lceil b/2\rceil$ terms ([[S32941]], [[S33372]], with monotonicity in $a$), and symmetrically in $a,b$; the product of pair decompositions gives $\lceil a/2\rceil\lceil b/2\rceil$. [[S33373]] shows that contraction of one side with weighted stabilizer bras cannot certify more than a factor $\frac{2^{j+1}+1}{2^{j+1}}$ over $\chi$ of the other factor, and for products all one-sided bras carry only "at least $\chi(W_b)$ terms outside every hyperplane avoiding $W_a$", which is tight on the pair product. A proof must use both sides at once, or the coefficients. A positive answer would be a quadratic bound in a natural class; it does not bear directly on [[S0338]], because if $\lambda(a)=\frac12$ optimal decompositions are maximally entangled up to $o(b)$ terms ([[S32920]]).

## Evidence

`attacks/round52-first-rungs/18-theorem-A-general-a.md`, Sections 1.5 and 2.

## History

- 2026-11-21 created in round 52 (wave 2b) by line 18.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). .
