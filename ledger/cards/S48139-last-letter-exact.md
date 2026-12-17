---
id: S48139
aliases: [S48139]
kind: proposition
title: "Grouping completions at the last site gives an exact T exponent below 0.394553997863"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S47962-cat-contraction
uses: [S48136, S48137, S48138, S47997]
assumes: []
concludes: []
related: [S48132, S48134]
proofs: [attacks/auto-S47962-cat-contraction/LAST.md, attacks/auto-S47962-cat-contraction/verify_last.py, attacks/auto-S47962-cat-contraction/last.json, attacks/auto-S47962-cat-contraction/verify_cross.py, attacks/auto-S47962-cat-contraction/pairs730.json, attacks/auto-S47962-cat-contraction/prefix.json, attacks/auto-S47962-cat-contraction/directions.json, attacks/auto-S47962-cat-contraction/balance.json, attacks/auto-S47962-cat-contraction/cross.json, attacks/auto-S47962-cat-contraction/verify_quadratic.py]
referees: []
superseded_by:
tags: [stabilizer-rank, upper-bound, magic-cat]
statement_sha: 7c70a03301a3a8ea
---

## Statement

The exact complex stabilizer rank exponent of $T^{\otimes n}$ satisfies $c_T<0.394553997863$.

## Description

Group the completions of a pair of prefixes into three rows and three columns. Use only entries left untouched by the earlier rules, and choose one direction of grouping per array. The calculation includes the 498 reserved states and 730 product inequalities of [[S48136]].

## Evidence

LAST.md, Sections 4–5. The checker reconstructs the earlier price and verifies 112 additional tests from last.json. The two possible denominators of the price are both checked.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
