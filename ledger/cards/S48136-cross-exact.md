---
id: S48136
aliases: [S48136]
kind: proposition
title: "Choosing corrections on both paths gives an exact T exponent below 0.394555395762"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S47962-cat-contraction
uses: [S48134, S48135, S48132, S47997]
assumes: []
concludes: []
related: [S48129]
proofs: [attacks/auto-S47962-cat-contraction/CROSS.md, attacks/auto-S47962-cat-contraction/verify_cross.py, attacks/auto-S47962-cat-contraction/cross.json, attacks/auto-S47962-cat-contraction/MASKS23.md, attacks/auto-S47962-cat-contraction/verify_masks23.py, attacks/auto-S47962-cat-contraction/BALANCE.md, attacks/auto-S47962-cat-contraction/verify_balance.py, attacks/auto-S47962-cat-contraction/balance.json, attacks/auto-S47962-cat-contraction/PREFIX.md, attacks/auto-S47962-cat-contraction/verify_prefix.py, attacks/auto-S47962-cat-contraction/prefix.json, attacks/auto-S47962-cat-contraction/pairs730.json, attacks/auto-S47962-cat-contraction/verify_quadratic.py]
referees: []
superseded_by:
tags: [stabilizer-rank, upper-bound, magic-cat]
statement_sha: 358cef5e4e700646
---

## Statement

The exact complex stabilizer rank exponent of $T^{\otimes n}$ satisfies $c_T<0.394555395762$.

## Description

Apply [[S48135]] to 3557 columns in 177 products. Replacing the product saving in [[S48134]] gives the price $140985247715595591140434445204940398438901/2211851313800000000$ for $2^{192c_T}$ when $2^{c_T}\ge 1.3145375$. The other branch has a smaller exponent.

## Evidence

Section 4 of CROSS.md describes the saved choices. verify_cross.py runs 377 auxiliary tests and one final test using rational arithmetic. The last test certifies a saving of $2609775000\cdot 3^{48}/10^{12}$.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
