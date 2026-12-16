---
id: S48037
aliases: [S48037]
kind: proposition
title: "The positive sign fraction for five masks through four sites per dimension"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S41673-three-state-capture
uses: [S48036, S48030]
assumes: []
concludes: []
related: [S41673]
proofs: [attacks/auto-S41673-three-state-capture/FIVE.md, attacks/auto-S41673-three-state-capture/verify_five.py, attacks/auto-S41673-three-state-capture/five.cpp]
referees: []
superseded_by:
tags: [T-state, capture, stabilizer-codes]
statement_sha: 99ac4e5acddf3d42
---

## Statement

With all lost sites full in [[S48030]], suppose $k\ge7$, the X/Z mask dimension is five and $m/k\le4$. Then $2^k\theta(B)\ge F^{-m}\theta(V)$.

## Description

Bound the variance on each layer of a basis ordered by effective weight. Retained coordinates control both the least effective weight and the sum of the dyadic terms on the layer.

## Evidence

FIVE.md, Section 2 and verify_five.py. Integer comparisons cover three density intervals and the smaller ranks.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
