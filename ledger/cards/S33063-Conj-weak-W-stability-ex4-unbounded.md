---
id: S33063
aliases: [S33063]
kind: conjecture
title: Conj weak W-stability - decompositions of W_m with all support dimensions >= 5 have unbounded excess
status: stated
priority: parked
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0001, S0004, S33060]
assumes: []
concludes: []
related: [S32865, S32869, S33062, S33064]
proofs: []
referees: []
superseded_by:
tags: [W-state, structure, stability, open]
lean:
statement_sha: 5ece1bedeea54736
---

## Statement

$\mathrm{ex}_4(m)\to\infty$ as $m\to\infty$, with $\mathrm{ex}_w$ as in [[S33060]]: for every $K$ there is $m_K$ such that for $m\ge m_K$ no set of at most $\lceil m/2\rceil+K$ stabilizer states with supports of dimension $\ge5$ has $W_m$ in its span.

## Description

The weakest $W$-side statement found that still gives $\chi(D^n_2)-\frac n2\to\infty$ ([[S33062]]): no density of low terms is needed, only that one dimension threshold is eventually unaffordable. The threshold $4$ (dimensions $\ge5$) is the least possible: line 09's $5$-gadget gives $\mathrm{ex}_3(5^H)\le3$ ([[S33064]]). Any fixed $w\ge4$ in place of $4$ also suffices for [[S33062]]. A refutation would need, by [[S33065]], a mechanism other than Pauli-orbit merging (at excess $0$ no two terms of dimension $\ge2$ are Pauli translates); line 09's question for an $(a,b,5)$-gadget is the natural one.

## Evidence

`attacks/round52-first-rungs/11-w-stability-adversary.md` Sections 1.3, 2.

## History

- 2026-11-21 created in round 52 (wave 2) by line 11.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). .
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction. Priority was high.
