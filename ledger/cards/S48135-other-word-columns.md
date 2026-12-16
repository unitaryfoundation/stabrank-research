---
id: S48135
aliases: [S48135]
kind: lemma
title: "A correction on the left may depend on the complete word on the right"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S47962-cat-contraction
uses: [S48127, S48130, S48132]
assumes: []
concludes: []
related: [S48128]
proofs: [attacks/auto-S47962-cat-contraction/CROSS.md, attacks/auto-S47962-cat-contraction/verify_cross.py, attacks/auto-S47962-cat-contraction/cross.json, attacks/auto-S47962-cat-contraction/MASKS23.md, attacks/auto-S47962-cat-contraction/verify_masks23.py, attacks/auto-S47962-cat-contraction/BALANCE.md, attacks/auto-S47962-cat-contraction/verify_balance.py, attacks/auto-S47962-cat-contraction/balance.json, attacks/auto-S47962-cat-contraction/PREFIX.md, attacks/auto-S47962-cat-contraction/verify_prefix.py, attacks/auto-S47962-cat-contraction/prefix.json, attacks/auto-S47962-cat-contraction/pairs730.json, attacks/auto-S47962-cat-contraction/verify_quadratic.py]
referees: []
superseded_by:
tags: [stabilizer-rank, upper-bound, magic-cat]
statement_sha: f1198c3bb2b94ab2
---

## Statement

Fix the corrections and the reserved children of a product in Section 31. For a right word $s$, let $C_w(s)$ be the remaining literal coefficient at left label $w$. An option on the left with shift $D(l)$ on word $l$ and extra correction cost $F$ saves
\[
-F+\sum_l \left(\mathbf 1\{C_{w(l)}(s)=D(l)\}-\mathbf 1\{C_{w(l)}(s)=0\}\right).
\]
One may take the largest saving including zero separately for each $s$ and add the results.

## Description

Each column is tensored with a single literal stabilizer word. Its alternative expansion changes no other column. The sum counts newly cancelled literals and charges for every cancellation lost.

## Evidence

Sections 1–3 of CROSS.md give the calculation, including an example in product 178. verify_cross.py checks the joint mask counts and the winning option on every bin in that example.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
