---
id: S48147
aliases: [S48147]
kind: lemma
title: "A product of masked corrections can lower the price of a control list"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S47962-cat-contraction
uses: [S48133, S48135, S48146]
assumes: []
concludes: []
related: [S48132]
proofs: [attacks/auto-S47962-cat-contraction/CONTROLS.md, attacks/auto-S47962-cat-contraction/verify_controls.py, attacks/auto-S47962-cat-contraction/controls.json, attacks/auto-S47962-cat-contraction/verify_cross.py, attacks/auto-S47962-cat-contraction/verify_balance.py, attacks/auto-S47962-cat-contraction/verify_prefix.py]
referees: []
superseded_by:
tags: [exact, cat, upper]
statement_sha: 5c6265ac9c997eca
---

## Statement

For words with label $z$ meeting $j$ masks, changing a correction direction $D_z$ to $D_z-j(f\cdot z)d$ and adding one product $H_E(f)\otimes H(d)$ per mask preserves every literal coefficient in a two-path expansion. On prefixes avoiding all these masks the original collinear triples remain available.

## Description

Each added product supplies the opposite change on the words meeting its mask. If an earlier choice can change an entire direction, pay for this shift separately at that label. Any mask hit on a triple is also a hit on its completion by $A$.

## Evidence

Section 37.2 gives the twelve masks of product 209 by reference to list 7 and explains how to count overlaps without reusing any triple.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
