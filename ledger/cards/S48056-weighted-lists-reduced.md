---
id: S48056
aliases: [S48056]
kind: theorem
title: "Shorter approximate T decompositions at 35, 45 and 60 copies"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S48042-adaptive-sampling
uses: [S48053]
assumes: []
concludes: []
related: [S48042, S48058]
proofs: [attacks/auto-S48042-adaptive-sampling/README.md, attacks/auto-S48042-adaptive-sampling/verify.py]
referees: []
superseded_by:
tags: [T-state, approximate-rank, sparsification, upper-bound]
statement_sha: 190691e3a3286124
---

## Statement

At Euclidean error $1/2$ the unrestricted approximate stabilizer rank of powers of $T$ satisfies
$$
 \chi_{1/2}(T^{\otimes35})\le576,\qquad
 \chi_{1/2}(T^{\otimes45})\le3094,\qquad
 \chi_{1/2}(T^{\otimes60})\le36844.
$$

## Description

NORM-BASED. These bounds reduce the lengths $579,3107,36849$ in [[S48053]] using different columns. The same recursion selects dyadic coefficients for complete binary blocks and a final normalization gives the desired error.

## Evidence

Section 6 and WEIGHTED in verify.py. The verification uses rational enclosures of the two algebraic constants.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
