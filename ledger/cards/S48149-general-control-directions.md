---
id: S48149
aliases: [S48149]
kind: lemma
title: "A masked change of a control list can use any real direction"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S47962-cat-contraction
uses: [S48147, S48127, S48130]
assumes: []
concludes: []
related: [S48133]
proofs: [attacks/auto-S47962-cat-contraction/MIXED_MASKS.md, attacks/auto-S47962-cat-contraction/verify_mixed_masks.py, attacks/auto-S47962-cat-contraction/verify_controls.py, attacks/auto-S47962-cat-contraction/CONTROLS.md, attacks/auto-S47962-cat-contraction/PREFIX.md, attacks/auto-S47962-cat-contraction/BALANCE.md, attacks/auto-S47962-cat-contraction/mixed_masks.json]
referees: []
superseded_by:
tags: [exact, cat, upper]
statement_sha: 1f564738bc2739ba
---

## Statement

In the product expansion of [[S48147]], the direction $d$ on the unmasked path can be any nonzero real pair. The masks may have different sizes as long as each leaves a nonempty alternating path. Price each added product by multiplying the price for $d$ on 25 sites by the price for $f$ on that mask's remaining sites.

## Description

If the word of label $z$ meets $j$ masks, shift its control by $-j(f\cdot z)d$. Each product added back supplies one copy of the removed bilinear coefficient. This identity is independent of the direction's price.

## Evidence

Section 38 works out the change with $d=(2,3)$ in product 2. The checker recomputes the prices of both factors and verifies the alternating signs for each mask.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
