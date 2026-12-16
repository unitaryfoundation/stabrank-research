---
id: S48144
aliases: [S48144]
kind: lemma
title: "Either path can supply a group one site earlier"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S47962-cat-contraction
uses: [S48143, S48141]
assumes: []
concludes: []
related: [S48140]
proofs: [attacks/auto-S47962-cat-contraction/BOTH.md, attacks/auto-S47962-cat-contraction/verify_both.py, attacks/auto-S47962-cat-contraction/verify_offsets.py, attacks/auto-S47962-cat-contraction/OFFSETS.md]
referees: []
superseded_by:
tags: [exact, cat, upper]
statement_sha: 655cdcd9b26f2ed7
---

## Statement

In a block with both two-letter suffixes free of mask hits, one can add $\max(E_L,E_R)$ to the sum of the nine grid savings, in the units and notation of BOTH.md, Section 2. Here $E_L,E_R$ are the separate increases from moving either projection past a final $A$.

## Description

Count only a lower bound on clean blocks, using the union bound over the distinct left labels. Test the first improvement on a single grid and the second on three grids before testing the choice of side on all nine.

## Evidence

On a group of three grids, choose a subset of rows across their first columns. For each grid use either the remaining rows or the other columns. The transposed rule applies to the whole block independently. Choose one orientation. See BOTH.md, Sections 2 and 3.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
