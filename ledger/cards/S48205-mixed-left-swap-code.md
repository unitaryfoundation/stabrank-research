---
id: S48205
aliases: [S48205]
kind: lemma
title: "A mixture of 25 and 26 marks gives an admissible swap rate of 0.162464497"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S47922-two-sided
uses: [S47936, S47938, S47953, S47955, S47959, S48204]
assumes: []
concludes: []
related: [S48202]
proofs: [attacks/auto-S47922-two-sided/README.md, attacks/auto-S47922-two-sided/ENTROPY.md, attacks/auto-S47922-two-sided/COUPLING.md, attacks/auto-S47922-two-sided/SPLIT.md, attacks/auto-S47922-two-sided/MIXTURE.md, attacks/auto-S47922-two-sided/verify.py, attacks/auto-S47922-two-sided/verify_returns.py, attacks/auto-S47922-two-sided/verify_tilts.py, attacks/auto-S47922-two-sided/verify_entropy.py, attacks/auto-S47922-two-sided/verify_coupling.py, attacks/auto-S47922-two-sided/verify_split.py, attacks/auto-S47922-two-sided/verify_mixture.py, attacks/auto-S47922-two-sided/mixture.json]
referees: []
superseded_by:
tags: [T-state, approximate-rank, partial-swap, norm-based, planar-stability]
statement_sha: 2bfaa6a55172aa34
---

## Statement

Use $22m$ blocks with 26 marks and $13m$ with 25 on the left and $39m$ with 23 on the right as in MIXTURE.md. All blocks are copies of $\mathrm{RM}(2,7)$. Take $X$ from $(11138,38491)$ in the parametrization of [[S47936]]. For all sufficiently large $m$ this construction yields a code satisfying the triple condition of length $k=7678m$ and dimension $\lfloor 0.162464497k\rfloor$. The signed sum of the nonidentity swaps admits a uniform linear saving in the compatible planar systems at $X$, and the trace sum $\sum_{z\ne0}2^{-|z|}$ is exponentially small in $k$.

## Description

Match the marks in a single pool of 897 edges per copy of the construction. There are at least 1249 dimensions per copy before choosing a subspace. The two zero fractions on the left can differ. Keep a fourth variable in the quadratic test to account for that difference.

## Evidence

MIXTURE.md and verify_mixture.py. The finite checks use 24 tail pieces, 597 exterior tests and 296 quadratic forms. The asymptotic argument also uses ENTROPY.md and COUPLING.md.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
