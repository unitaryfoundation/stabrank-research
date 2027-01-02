---
id: S48134
aliases: [S48134]
kind: proposition
title: "Forty-four masks on the opposite path give an exact T exponent below 0.394555428721"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S47962-cat-contraction
uses: [S48132, S48133]
assumes: []
concludes: []
related: [S48126]
proofs: [attacks/auto-S47962-cat-contraction/MASKS23.md, attacks/auto-S47962-cat-contraction/verify_masks23.py, attacks/auto-S47962-cat-contraction/README.md, attacks/auto-S47962-cat-contraction/BALANCE.md, attacks/auto-S47962-cat-contraction/verify_balance.py, attacks/auto-S47962-cat-contraction/verify_prefix.py]
referees: []
superseded_by:
tags: [stabilizer-rank, upper-bound, magic-cat]
statement_sha: 0665dddc7ed0f099
---

## Statement

The exact complex stabilizer rank exponent of $T^{\otimes n}$ satisfies $c_T<0.394555428721$.

## Description

The 44 applications of [[S48133]] cancel 808037568 stabilizer controls and introduce 4079104. General controls become more frequent. The saving after pricing those changes and all 44 products is $51341833102410150777801979657/164317187500$.

## Evidence

Run verify_balance.py for the starting bound and verify_masks23.py for the overlap count and the logarithm. Section 2 of MASKS23.md gives the table.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
