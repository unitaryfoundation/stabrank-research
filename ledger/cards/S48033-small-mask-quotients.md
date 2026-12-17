---
id: S48033
aliases: [S48033]
kind: proposition
title: "Postselection estimates with at most four independent masks and arbitrary multiplicities"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S41673-three-state-capture
uses: [S48030]
assumes: []
concludes: []
related: [S41673]
proofs: [attacks/auto-S41673-three-state-capture/CHECKS.md, attacks/auto-S41673-three-state-capture/verify_checks.py]
referees: []
superseded_by:
tags: [T-state, capture, stabilizer-codes]
statement_sha: 6e545c77547bee57
---

## Statement

Suppose all lost sites in [[S48030]] are full, $k\ge7$ and their X/Z masks span at most four dimensions. If $m/k\le1/(-\log_2 F)$ then $2^k\theta(B)\ge F^{-m}\theta(V)$. Otherwise $\sum_{g\ne0}\max(0,-y_g)2^{-w_g/2}(1+0.641w_g/m)<0.95$.

## Description

Bound the second moment by mask weight. At larger density select independent masks in increasing weight. A second representative of a mask forces an extra independent vector in the support union. A geometric tail controls long masks.

## Evidence

CHECKS.md, Section 5. The functions dense_four() and four_masks() in verify_checks.py check the rational bounds.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
