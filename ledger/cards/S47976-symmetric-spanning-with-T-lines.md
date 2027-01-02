---
id: S47976
aliases: [S47976]
kind: theorem
title: "Adding the twelve T lines lowers the symmetric spanning exponent below 0.3955521"
status: proved
priority: normal
date: 2026-12-15
round: attacks/auto-S47962-cat-contraction
uses: [S0001, S0040, S0300, S3611, S4315, S47973, S47974]
assumes: []
concludes: []
related: [S0335, S0362, S47975]
proofs: [attacks/auto-S47962-cat-contraction/README.md, attacks/auto-S47962-cat-contraction/verify.py]
referees: []
superseded_by:
tags: [spanning, upper-bound, exponent, symmetric, Dicke, T-state]
statement_sha: a5543de920da9c72
---

## Statement

With the notation of [[S0300]], $c_{\rm sym}<0.3955521$. This also bounds the exact rank exponent of any sequence of symmetric vectors, with limsup if no limit exists.

## Description

Apply [[S47974]] to the six stabilizer, eight face and twelve T lines. The last two use [[S4315]] and [[S47973]] respectively. Assuming $c_{\rm sym}\ge0.3955521$ makes all 26 spanning costs exponentially smaller than $S(n)$. The orders sum to more than the degree, so the spans together contain the full symmetric subspace.

## Evidence

Section 15.4, parameter table, and the verifier. All logarithm tests use rational intervals. The sum of the fractions counted with multiplicity is $1.0000004$.

## History

- 2026-12-15 proposed with a proof, awaiting independent review.
