---
id: S47956
aliases: [S47956]
kind: lemma
title: "Eight steps give an admissible swap rate of 0.161730835"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S47922-two-sided
uses: [S47938, S47953, S47954, S47955]
assumes: []
concludes: []
related: [S47945, S47951]
proofs: [attacks/auto-S47922-two-sided/README.md, attacks/auto-S47922-two-sided/ENTROPY.md, attacks/auto-S47922-two-sided/verify.py, attacks/auto-S47922-two-sided/verify_returns.py, attacks/auto-S47922-two-sided/verify_tilts.py, attacks/auto-S47922-two-sided/verify_entropy.py, attacks/auto-S47922-two-sided/entropy.json]
referees: []
superseded_by:
tags: [T-state, approximate-rank, partial-swap, norm-based, planar-stability]
statement_sha: 8f4b28cb350fb272
---

## Statement

For the uniform matching of [[S47938]], take $X$ from $(493,1710)$ in the circle parametrization of [[S47936]] and $\rho=0.161730835$. For every sufficiently large $m$ there is a triple code of length $k=5072m$ and dimension $\lfloor\rho k\rfloor$ for which the nonidentity signed swap sum has a uniform linear saving in all the compatible planar systems at $X$. The trace sum $\sum_{z\ne0}2^{-|z|}$ is exponentially small in $k$.

## Description

Bound the exterior by independent covers and the central box by the entropy calculation. The central estimate uses three variables, the two zero fractions and their joint frequency. The last test on each endpoint is a negative definite quadratic form.

## Evidence

ENTROPY.md, Sections 1 and 6–7. The verifier checks 17 tail pieces, 334 exterior tests and 82 quadratic forms on 47 middle intervals. The finite checks leave the asymptotic argument open to review.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
