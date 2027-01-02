---
id: S48131
aliases: [S48131]
kind: lemma
title: "Changing an axis in product 7 replaces 95123922560 general controls by stabilizer controls"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S47962-cat-contraction
uses: [S48130, S48124]
assumes: []
concludes: []
related: [S48128]
proofs: [attacks/auto-S47962-cat-contraction/BALANCE.md, attacks/auto-S47962-cat-contraction/verify_balance.py, attacks/auto-S47962-cat-contraction/balance.json, attacks/auto-S47962-cat-contraction/PREFIX.md, attacks/auto-S47962-cat-contraction/verify_prefix.py, attacks/auto-S47962-cat-contraction/prefix.json, attacks/auto-S47962-cat-contraction/README.md, attacks/auto-S47962-cat-contraction/pairs730.json, attacks/auto-S47962-cat-contraction/verify_quadratic.py, attacks/auto-S47962-cat-contraction/verify_directions.py, attacks/auto-S47962-cat-contraction/directions.json]
referees: []
superseded_by:
tags: [stabilizer-rank, upper-bound, magic-cat]
statement_sha: 101c385dc2d4566c
---

## Statement

In product 7 take $f=(-48,-48)$, replace $g=(0,160)$ by $g'=(80,0)$ and subtract $f((g'-g)\cdot t)$ from $R_t$. The joint control price stays fixed. At $q=1.31506699$, $r=1.3145375$ and with the discount rounded down as in [[S48129]], the individual control prices decrease in total by $3028079812671550562585439/6250$.

## Description

A total of 95123922560 words switch to a stabilizer control from a general control. Of the other words, 112451703040 lose a stabilizer control and 116285762560 gain one. The residual counts do not change.

## Evidence

BALANCE.md, Section 1. The check of product 7 uses the two original direction tables in pairs730.json.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
