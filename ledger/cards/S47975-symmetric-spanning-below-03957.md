---
id: S47975
aliases: [S47975]
kind: theorem
title: "The six stabilizer lines and eight face lines give a symmetric spanning exponent below 0.3957"
status: proved
priority: normal
date: 2026-12-15
round: attacks/auto-S47962-cat-contraction
uses: [S0001, S0300, S3611, S4315, S47974]
assumes: []
concludes: []
related: [S0362, S0335, S47973]
proofs: [attacks/auto-S47962-cat-contraction/README.md, attacks/auto-S47962-cat-contraction/verify.py]
referees: []
superseded_by:
tags: [spanning, upper-bound, exponent, symmetric, Dicke]
statement_sha: 6cf303c191f83b9d
---

## Statement

The spanning number of the symmetric subspace satisfies $c_{\rm sym}<0.3957$ ([[S0300]]). Thus for all sufficiently large $n$ a single family of fewer than $2^{0.3957n}$ stabilizers spans a space containing all symmetric $n$-qubit vectors, including every Dicke state.

## Description

Use [[S47974]] with the six stabilizer lines at fraction $0.16$ and the eight face-state lines [[S3611]] at fraction $0.0051$. The latter use blocks of length 100 and Bevins's bound [[S4315]]. This improves [[S0362]] independently of the new T upper bounds.

## Evidence

Section 15.4, first paragraph, and the rational checks in the verifier. The parameters cover $1.0008$ times the degree.

## History

- 2026-12-15 proposed with a proof, awaiting independent review.
