---
id: S48063
aliases: [S48063]
kind: proposition
title: "Approximate T rank at 180, 200 and 256 copies from a biased parity check"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S48042-adaptive-sampling
uses: [S48043, S48060]
assumes: []
concludes: []
related: [S48052, S48058, S48062]
proofs: [attacks/auto-S48042-adaptive-sampling/RADIAL.md, attacks/auto-S48042-adaptive-sampling/BASIS.md, attacks/auto-S48042-adaptive-sampling/radial.json, attacks/auto-S48042-adaptive-sampling/verify_radial.py, attacks/auto-S48042-adaptive-sampling/verify_basis.py]
referees: []
superseded_by:
tags: [T-state, approximate-rank, sparsification, upper-bound]
statement_sha: 4a09d4d65d85b399
---

## Statement

At Euclidean error $1/2$ the unrestricted approximate rank of $T^{\otimes n}$ is at most $7\,171\,111\,108\,703$, $170\,208\,146\,884\,614$ and $1\,207\,992\,009\,365\,908\,747$ for $n=180,200,256$, respectively.

## Description

Skip words that create a circuit within the allowed cutoffs, then bound the total skipped weight and the cost of even sums by character averages. These are existence results.

## Evidence

RADIAL.md Section 6 gives the count. The verifier reads radial.json and uses interval arithmetic for the cutoffs, overflow terms, circuit estimates and subset sizes.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
