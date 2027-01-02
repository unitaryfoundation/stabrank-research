---
id: S48202
aliases: [S48202]
kind: lemma
title: "A 26 and 23 mark split gives an admissible swap rate of 0.16194133"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S47922-two-sided
uses: [S47936, S47938, S47953, S47954, S47955, S47959]
assumes: []
concludes: []
related: [S47960]
proofs: [attacks/auto-S47922-two-sided/README.md, attacks/auto-S47922-two-sided/ENTROPY.md, attacks/auto-S47922-two-sided/COUPLING.md, attacks/auto-S47922-two-sided/SPLIT.md, attacks/auto-S47922-two-sided/verify.py, attacks/auto-S47922-two-sided/verify_returns.py, attacks/auto-S47922-two-sided/verify_tilts.py, attacks/auto-S47922-two-sided/verify_entropy.py, attacks/auto-S47922-two-sided/verify_coupling.py, attacks/auto-S47922-two-sided/verify_split.py, attacks/auto-S47922-two-sided/split.json]
referees: []
superseded_by:
tags: [T-state, approximate-rank, partial-swap, norm-based, planar-stability]
statement_sha: 8a0f227da5bcf563
---

## Statement

Use $23m$ left blocks of $\mathrm{RM}(2,7)$ with 26 marks each and $26m$ right blocks with 23 marks each as in SPLIT.md. Take $X$ from $(10619,36794)$ in the parametrization of [[S47936]] and $\rho=0.16194133$. For every sufficiently large $m$ the construction yields a triple code of length $k=5076m$ and dimension $\lfloor\rho k\rfloor$ with a uniform linear saving for the nonidentity signed swap sum in the compatible planar systems at $X$. The trace sum $\sum_{z\ne0}2^{-|z|}$ is exponentially small in $k$.

## Description

A uniform matching requires $598m$ edges. Each costs two coordinates and imposes at most one equation, leaving at least $823m$ dimensions before the random linear map. Recompute the degree and edge counts for both new sets of marks, coupling the choices in 27 of the middle intervals.

## Evidence

SPLIT.md, Sections 1–4. The verifier counts all marked profiles, then checks 23 tail pieces, 507 exterior tests and 126 quadratic forms. The swap rate is tied to its direction.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
