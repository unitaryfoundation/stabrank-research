---
id: S47991
aliases: [S47991]
kind: theorem
title: "Symmetric stabilizer spanning exponent below 0.39513749"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S47962-cat-contraction
uses: [S47990, S47984, S47989]
assumes: []
concludes: []
related: [S47981, S47975, S0362]
proofs: [attacks/auto-S47962-cat-contraction/README.md, attacks/auto-S47962-cat-contraction/verify_nested.py]
referees: []
superseded_by:
tags: [stabilizer-rank, upper-bound, interpolation]
statement_sha: 958bcaca1f8e469c
---

## Statement

The symmetric spanning exponent satisfies $c_{\rm sym}<0.39513749$. The argument using only the six stabilizer and eight face lines gives $c_{\rm sym}<0.39521166$. Both bounds apply to every family of Dicke states.

## Description

Use unequal block lengths on the nonzero indices in eight binary dimensions. The first and second rows of the table in Section 22.2 give multiplicity fractions summing to $1.000000060$ and $1.000000044$. If the claimed exponent failed, the corresponding coefficient spaces would span the symmetric subspace at a strictly smaller exponent.

## Evidence

Sections 15.1, 15.2 and 22.1–22.2. The verifier checks the two sets of strict interpolation inequalities, using all 256 pivot lists and rational exponential bounds.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
