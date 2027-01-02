---
id: S47960
aliases: [S47960]
kind: lemma
title: "An admissible swap rate of 0.161730805 at a new direction"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S47922-two-sided
uses: [S47938, S47953, S47954, S47955, S47959]
assumes: []
concludes: []
related: [S47956]
proofs: [attacks/auto-S47922-two-sided/README.md, attacks/auto-S47922-two-sided/ENTROPY.md, attacks/auto-S47922-two-sided/verify.py, attacks/auto-S47922-two-sided/verify_returns.py, attacks/auto-S47922-two-sided/verify_tilts.py, attacks/auto-S47922-two-sided/verify_entropy.py, attacks/auto-S47922-two-sided/entropy.json, attacks/auto-S47922-two-sided/COUPLING.md, attacks/auto-S47922-two-sided/verify_coupling.py]
referees: []
superseded_by:
tags: [T-state, approximate-rank, partial-swap, norm-based, planar-stability]
statement_sha: 51f559a6950a857b
---

## Statement

For the uniform matching of [[S47938]], take $X$ from $(6242,21651)$ in the circle parametrization of [[S47936]] and $\rho=0.161730805$. For every sufficiently large $m$ there is a triple code of length $k=5072m$ and dimension $\lfloor\rho k\rfloor$ for which the nonidentity signed swap sum has a uniform linear saving in all the compatible planar systems at $X$. The trace sum $\sum_{z\ne0}2^{-|z|}$ is exponentially small in $k$.

## Description

Use the dependent law in the 18 middle intervals with left endpoint in [0.774400,0.823906). Use the independent choices elsewhere. The objective also depends on the direction, so swap rates at different directions cannot be compared on their own.

## Evidence

COUPLING.md, Section 5. The outward-rounded calculation in verify_coupling.py checks 334 exterior tests, 82 quadratic forms and 19 tail pieces, using the data in entropy.json.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
