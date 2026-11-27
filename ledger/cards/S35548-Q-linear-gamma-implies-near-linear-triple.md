---
id: S35548
aliases: [S35548]
kind: question
title: Q - if chi(W_m (x) W_m) = O(m), is chi(W_m (x) W_m (x) W_m) = m^(1+o(1))?
status: stated
priority: parked
date: 2026-11-22
round: attacks/round53-pg
uses: [S0001, S0004]
assumes: []
concludes: []
related: [S34138, S35540, S35545, S35546, S0339]
proofs: []
referees: []
superseded_by:
tags: [W-state, product, open, upper-bound]
lean:
statement_sha: 28b6d06f455cf91a
---

## Statement

Suppose $\chi(W_m\otimes W_m)\le Cm$ for all $m$. Does it follow that $\chi(W_m\otimes W_m\otimes W_m)\le m^{1+o(1)}$?

## Description

A yes would make S34138 equivalent to the layer-2 statement "$\chi(W_m\otimes W_m)$ is superlinear" (the converse is the trivial restriction, S35549 and S35547). By S35545(c) the question is equivalent to: if $\chi(\mathbf 1_{E^{(1)}_m}^{\otimes2})=O(m)$, is $\chi(\mathbf 1_{E^{(1)}_m}^{\otimes3})\le m^{1+o(1)}$ ($E^{(1)}_m$ the strings of weight $5,9,13,\dots$)? No mechanism is known: every upper bound on the triple product is $\chi(W_m\otimes W_m)\lceil m/2\rceil$ or a block recursion with cubic leading term, and uniform tensoring rules cannot do better (S35545(a)). Conjecture [[S0339]] predicts that the hypothesis is false.

## Evidence

`attacks/round53-pg/10-triple-product.md`, Proposition 1.7 and Section 2.

## History

- 2026-11-22 created in round 53 by line 10.
- 2026-11-23 adopted into the ledger from round 53 (`attacks/round53-pg/`).
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.
