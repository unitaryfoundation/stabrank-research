---
id: S47988
aliases: [S47988]
kind: theorem
title: "A second round of pairings gives exact T exponent below 0.394578909"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S47962-cat-contraction
uses: [S47973, S47980, S47984]
assumes: []
concludes: []
related: [S47971, S47972]
proofs: [attacks/auto-S47962-cat-contraction/README.md, attacks/auto-S47962-cat-contraction/verify.py, attacks/auto-S47962-cat-contraction/verify_nested.py, attacks/auto-S47962-cat-contraction/nested.json]
referees: []
superseded_by:
tags: [T-state, upper-bound, exponent, cat-state]
statement_sha: 33ad6eed1140e78f
---

## Statement

The exact stabilizer rank of tensor powers of T has exponent $c_T<0.394578909$.

## Description

For each of 43 products in the pairing construction, collect the remaining terms by their first 25-site word. Each resulting state has the same residual-plus-correction form as the state that was paired. Use 454 further pairs inside these products. Section 20 proves that the prices for repeated copies can be used in both applications of [[S47973]].

## Evidence

The integer table gives an outer saving of $2330697335\cdot 3^{48}/10^{12}$ after rounding both levels down. The verifier checks every word budget and uses rational logarithm bounds.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
