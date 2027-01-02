---
id: S48212
aliases: [S48212]
kind: lemma
title: "A code rate of 0.162466063 for partial swaps with labels chosen from neighbor counts"
status: proved
priority: normal
date: 2026-12-17
round: attacks/auto-S47922-two-sided
uses: [S47936, S47938, S47955, S47959, S48204, S48207, S48211]
assumes: []
concludes: []
related: [S48209]
proofs: [attacks/auto-S47922-two-sided/README.md, attacks/auto-S47922-two-sided/ENTROPY.md, attacks/auto-S47922-two-sided/COUPLING.md, attacks/auto-S47922-two-sided/SPLIT.md, attacks/auto-S47922-two-sided/MIXTURE.md, attacks/auto-S47922-two-sided/NONZERO.md, attacks/auto-S47922-two-sided/HITS.md, attacks/auto-S47922-two-sided/verify.py, attacks/auto-S47922-two-sided/verify_returns.py, attacks/auto-S47922-two-sided/verify_tilts.py, attacks/auto-S47922-two-sided/verify_entropy.py, attacks/auto-S47922-two-sided/verify_coupling.py, attacks/auto-S47922-two-sided/verify_split.py, attacks/auto-S47922-two-sided/verify_mixture.py, attacks/auto-S47922-two-sided/verify_nonzero.py, attacks/auto-S47922-two-sided/verify_hits.py, attacks/auto-S47922-two-sided/mixture.json]
referees: []
superseded_by:
tags: [T-state, approximate-rank, partial-swap, norm-based, planar-stability]
statement_sha: a0bbfa2b3a4bd35b
---

## Statement

Use the three block degrees of [[S48205]] with outer direction $X$ given by the circle pair $(7853,27139)$ in [[S47936]]. For all sufficiently large $m$ there is a code satisfying the triple condition of length $k=7678m$ and dimension $\lfloor0.162466063 k\rfloor$. The signed sum of nonzero partial swaps has uniform planar price at most $4k-\Omega(k)$ at $X$, and the trace sum $\sum_{z\ne0}2^{-|z|}$ tends to zero.

## Description

Refine the bounds on the fraction of eligible marks that meet a zero block. At the first tail interval the inner rectangle depends on the degree of a block.

## Evidence

HITS.md, Sections 4–6, and verify_hits.py. The verifier checks 23 tail pieces, 597 exterior comparisons and 1,160 quadratic forms.

## History

- 2026-12-17 proposed with a proof, awaiting independent review.
