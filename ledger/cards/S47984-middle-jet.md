---
id: S47984
aliases: [S47984]
kind: theorem
title: "The second face identity gives symmetric exponent below 0.395219 and exact T exponent below 0.394580520"
status: proved
priority: normal
date: 2026-12-15
round: attacks/auto-S47962-cat-contraction
uses: [S0300, S0040, S47974, S47980, S47981, S47983]
assumes: []
concludes: []
related: [S47982]
proofs: [attacks/auto-S47962-cat-contraction/README.md, attacks/auto-S47962-cat-contraction/verify.py]
referees: []
superseded_by:
tags: [symmetric, T-state, upper-bound, exponent, interpolation]
statement_sha: bc11e0a1efc6c6df
---

## Statement

We have $c_{\rm sym}<0.3952977$ using [[S47983]] independently of the new T constructions. Including [[S47980]] gives $c_{\rm sym}<0.395219$ and $c_T<0.394580520$.

## Description

Use the counting lemma [[S47981]] with $b_F=0.37330655$. This lowers the price of the repeated controls to $q=1.3151424$. Use the same 44 pairs as [[S47980]].

## Evidence

Section 19.2. The verifier uses rational bounds to check the coverage inequalities, the new price, the sum of the rounded savings and the last logarithm.

## History

- 2026-12-15 proposed with a proof, awaiting independent review.
