---
id: S47979
aliases: [S47979]
kind: theorem
title: "The face-state substitution gives symmetric exponent below 0.3954738 and exact T exponent below 0.39458714"
status: proved
priority: normal
date: 2026-12-15
round: attacks/auto-S47962-cat-contraction
uses: [S0300, S0040, S47973, S47974, S47975, S47977, S47978]
assumes: []
concludes: []
related: [S47976, S4315]
proofs: [attacks/auto-S47962-cat-contraction/README.md, attacks/auto-S47962-cat-contraction/verify.py]
referees: []
superseded_by:
tags: [symmetric, T-state, face-centre, upper-bound, exponent]
statement_sha: 992fd99351a0809c
---

## Statement

One has $c_{\rm sym}<0.395554$ independently of the new T bounds, $c_{\rm sym}<0.3954738$ with [[S47977]], and $c_T\le(\log_2 B_{16})/192=0.39458713836974\ldots <0.39458714$, where
$$ B_{16}=62100497942464676189443+1540529742949037530176\cdot13153747/10^7-14567364\cdot 3^{48}/10^{10}. $$

## Description

Use [[S47978]] at the eight face lines and the Taylor coefficient bounds of [[S47974]] and [[S47975]]. The first estimate only needs the six stabilizer lines and these eight lines. The second also uses the twelve T lines. The cheaper control qubits can then be used with the 14 disjoint pairs of [[S47973]].

## Evidence

Section 16.2. The verifier checks both sets of parameters, the revised sum of the fourteen savings and the logarithm comparisons using rational arithmetic.

## History

- 2026-12-15 proposed with a proof, awaiting independent review.
