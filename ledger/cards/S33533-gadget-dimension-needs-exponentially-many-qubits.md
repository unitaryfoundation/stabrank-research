---
id: S33533
aliases: [S33533]
kind: proposition
title: gadgets - an (a,b,D)-gadget with D >= 7 has a > 2^(D/2); a gadget with all terms on one support has D <= 4, with D = 4 only at (a,b) = (5,1) with two terms
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S0004, S0030, S33001, S33530, S33532]
assumes: []
concludes: []
related: [S33000, S33003, S33004, S4522]
proofs: [attacks/round52-first-rungs/30-adaptive-w-stability.md]
referees: [attacks/round52-first-rungs/35-referee-30.md]
superseded_by:
tags: [W-state, gadget, NORM-BASED, structure]
lean:
statement_sha: 5d4d81e851113bd5
---

## Statement

With $(a,b,D)$-gadgets as in [[S33001]]: (a) if an $(a,b,D)$-gadget exists and $D\ge7$, then $a>2^{D/2}$; (b) if all terms of an $(a,b,D)$-gadget have the same support, then $D\le4$, and $D=4$ forces $a=5$, $b=1$ and two terms.

## Description

Corollary 5 of the route file. The case $H=1$ of [[S33001]] (gadget terms plus two-point states pairing the exported points, and $e_{a+1}$ for odd $a$) is an optimal decomposition, so [[S33530]] applies to every pair of gadget terms. (a) is [[S33532]] with the two-point states as the low terms (they meet $E$ in at most one point). (b): on the common flat $A$ of dimension $D'$, the gadget terms are pairwise overlapping by at most $2^{D'/2}$, and the target has norm$^2$ $a+b$ with $a\le D'+1$; Gram plus Cauchy–Schwarz give $s(a+b)+(s-1)2^{D'/2}\ge2^{D'}$ with $s=\frac{a-b}2$, false for $D'\ge5$, and at $D'=4$ true only for $(5,1)$, with equality. The $5$-gadget (G5) of [[S33000]] is the equality case. (b) extends [[S33003]] (two terms) to any number of terms on one support and excludes $(6,0,5)$ without [[S4522]]. Neither part decides [[S33004]] at $D=5,6$ with several supports.

## Evidence

`attacks/round52-first-rungs/30-adaptive-w-stability.md`, Section 1.5.

## History

- 2026-11-22 created in round 52 (wave 3) by line 30.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/35-referee-30.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
