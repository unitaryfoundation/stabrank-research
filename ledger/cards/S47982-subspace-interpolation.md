---
id: S47982
aliases: [S47982]
kind: theorem
title: "Linear subspaces give symmetric exponent below 0.3952347 and T exponent below 0.394580523"
status: proved
priority: normal
date: 2026-12-15
round: attacks/auto-S47962-cat-contraction
uses: [S0300, S0040, S47974, S47978, S47980, S47981]
assumes: []
concludes: []
related: [S47976, S47977, S47979]
proofs: [attacks/auto-S47962-cat-contraction/README.md, attacks/auto-S47962-cat-contraction/verify.py]
referees: []
superseded_by:
tags: [symmetric, T-state, upper-bound, exponent, interpolation]
statement_sha: 2ce69768c78fd149
---

## Statement

We have $c_{\rm sym}<0.3953141$ independently of the new T constructions. Including [[S47980]] gives $c_{\rm sym}<0.3952347$ and $c_T<0.394580523$.

## Description

Use [[S47981]] at the eight face lines, then also at the twelve T lines. In both cases use the five-qubit expansion at all six stabilizer lines and interpolate by [[S47974]]. Apply the new control price $q=1.3151567$ to the same 44 pairs of [[S47980]].

## Evidence

Section 18.2. The verifier checks both interpolation tests, the new control price and the revised 44 savings with rational arithmetic.

## History

- 2026-12-15 proposed with a proof, awaiting independent review.
