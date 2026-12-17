---
id: S47977
aliases: [S47977]
kind: theorem
title: "The symmetric spanning bound lowers the exact T upper exponent to 0.39458716"
status: proved
priority: normal
date: 2026-12-15
round: attacks/auto-S47962-cat-contraction
uses: [S0001, S0040, S0300, S47972, S47973, S47976]
assumes: []
concludes: []
related: [S0006, S47971]
proofs: [attacks/auto-S47962-cat-contraction/README.md, attacks/auto-S47962-cat-contraction/verify.py]
referees: []
superseded_by:
tags: [T-state, cat, upper-bound, exponent]
statement_sha: 7ee65ab0e967c011
---

## Statement

Let $q=13154461/10^7$ and
$$ B=62100497942464676189443+1540529742949037530176q-14567174\cdot 3^{48}/10^{10}. $$
Then $c_T\le(\log_2 B)/192=0.3945871514595\ldots<0.39458716$ ([[S0300]], [[S0040]]).

## Description

Use [[S47976]] for the finite list of repeated single-qubit controls in [[S47972]]. This reduces the control price in the fourteen joint constructions of [[S47973]]. The original bound [[S47973]] uses only the earlier symmetric spanning bound, so the argument does not use its own conclusion.

## Evidence

Section 15.5. The verifier recomputes the fourteen savings and proves the final logarithm comparison with rational numbers.

## History

- 2026-12-15 proposed with a proof, awaiting independent review.
