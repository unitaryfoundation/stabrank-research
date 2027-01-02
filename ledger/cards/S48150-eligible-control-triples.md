---
id: S48150
aliases: [S48150]
kind: lemma
title: "Counting prefixes that avoid every masked change"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S47962-cat-contraction
uses: [S48146, S48149]
assumes: []
concludes: []
related: [S48135]
proofs: [attacks/auto-S47962-cat-contraction/MIXED_MASKS.md, attacks/auto-S47962-cat-contraction/verify_mixed_masks.py, attacks/auto-S47962-cat-contraction/verify_controls.py, attacks/auto-S47962-cat-contraction/verify_prefix.py, attacks/auto-S47962-cat-contraction/CONTROLS.md, attacks/auto-S47962-cat-contraction/mixed_masks.json]
referees: []
superseded_by:
tags: [exact, cat, upper]
statement_sha: 5f1bd8f740fe573a
---

## Statement

For any list in [[S48149]], delete the final position from each mask. The eligible prefixes for the mask exclusion in [[S48146]] are precisely the prefixes on which none of these shortened masks is met.

## Description

The completion by $A$ meets every mask met by any of the three completions. The shortened masks test that completion on the prefix alone. Count the sets of positions carrying $B$ or $K$ according to how many masks they avoid, and keep those with count zero.

## Evidence

Section 38.2 gives the argument. The checker evaluates the histogram on the 24-site prefixes and a second histogram on all 25 sites for the updated directions.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
