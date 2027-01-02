---
id: S47993
aliases: [S47993]
kind: proposition
title: "Two unused labels give exact T exponent below 0.394566885211"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S47962-cat-contraction
uses: [S47992, S47989, S47988]
assumes: []
concludes: []
related: [S47969, S47970]
proofs: [attacks/auto-S47962-cat-contraction/README.md, attacks/auto-S47962-cat-contraction/verify_nested.py, attacks/auto-S47962-cat-contraction/nested.json]
referees: []
superseded_by:
tags: [stabilizer-rank, upper-bound, magic-cat]
statement_sha: 3a2847f85f3dacb4
---

## Statement

The complex exact stabilizer rank exponent of T powers is strictly below $0.394566885211$.

## Description

Two labels of the 23-site path are unused by all the outer pairs. For these labels replace selected positions of the correction on the 25-site path by its all-equal term. All 60 masks leave the remaining signs alternating. Count their overlaps using finite differences and keep the terminal saving of S47989.

## Evidence

Section 23. The additional net zero counts are 4,577,046,752 and 3,258,896,816 per word. The verifier checks the masks, the two word counts, the costs of the corrections and the new root by rational bounds.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
