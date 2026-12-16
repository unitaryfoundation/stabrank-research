---
id: S48140
aliases: [S48140]
kind: lemma
title: "Price the surviving terms of a last-site power in triples"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S47962-cat-contraction
uses: [S48137, S48138, S48139]
assumes: []
concludes: []
related: [S48136]
proofs: [attacks/auto-S47962-cat-contraction/OFFSETS.md, attacks/auto-S47962-cat-contraction/verify_offsets.py, attacks/auto-S47962-cat-contraction/offsets.json, attacks/auto-S47962-cat-contraction/verify_last.py]
referees: []
superseded_by:
tags: [stabilizer-rank, upper-bound, magic-cat]
statement_sha: b48043b407cc9496
---

## Statement

In the normalization of [[S48137]], every triple of nonzero real coefficients has price at most $3(1-304691/10^9)$. For the ratio $(2,1,3)$ the price is at most $3(1-520467/10^9)$. The 635 estimates in offsets.json hold in the same normalization.

## Description

After the first correction, fix all but the last letter. If none of the three completions is in a selected class, apply [[S48137]] to their real residual coefficients. An additional zero only lowers the price. The example uses three collinear ratios after removing a common factor.

## Evidence

OFFSETS.md, Sections 1–2. The verifier checks the common line by integer multiplication and the two price estimates by raising rational numbers to the indicated powers.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
