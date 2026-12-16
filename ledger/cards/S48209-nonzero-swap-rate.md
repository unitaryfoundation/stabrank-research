---
id: S48209
aliases: [S48209]
kind: lemma
title: "An admissible swap rate of 0.162464455 at a new direction"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S47922-two-sided
uses: [S47936, S47938, S47955, S47959, S48204, S48207, S48208]
assumes: []
concludes: []
related: [S48205]
proofs: [attacks/auto-S47922-two-sided/README.md, attacks/auto-S47922-two-sided/ENTROPY.md, attacks/auto-S47922-two-sided/COUPLING.md, attacks/auto-S47922-two-sided/SPLIT.md, attacks/auto-S47922-two-sided/MIXTURE.md, attacks/auto-S47922-two-sided/NONZERO.md, attacks/auto-S47922-two-sided/verify.py, attacks/auto-S47922-two-sided/verify_returns.py, attacks/auto-S47922-two-sided/verify_tilts.py, attacks/auto-S47922-two-sided/verify_entropy.py, attacks/auto-S47922-two-sided/verify_coupling.py, attacks/auto-S47922-two-sided/verify_split.py, attacks/auto-S47922-two-sided/verify_mixture.py, attacks/auto-S47922-two-sided/verify_nonzero.py, attacks/auto-S47922-two-sided/mixture.json]
referees: []
superseded_by:
tags: [T-state, approximate-rank, partial-swap, norm-based, planar-stability]
statement_sha: a4f2196a1de110ed
---

## Statement

Use the three block sizes of [[S48205]] with $X$ from $(1099,3798)$ in the circle parametrization of [[S47936]]. For every sufficiently large $m$ there is a code satisfying the triple condition of length $k=7678m$ and dimension $\lfloor 0.162464455 k\rfloor$. The signed sum of nonzero partial swaps has uniform planar price at most $4k-\Omega(k)$ at $X$, and the nonzero trace sum $\sum_{z\ne0}2^{-|z|}$ tends to zero.

## Description

Use the old choice of labels to bound the possible deviations of the zero neighbor counts. On the remaining classes apply the nonzero block rule in S48208. The change of direction matters when comparing the rates.

## Evidence

NONZERO.md and verify_nonzero.py. The program checks 79 central intervals, including 20 with the additional estimates, and 25 tail pieces.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
