---
id: S47994
aliases: [S47994]
kind: proposition
title: "Asymptotic exact stabilizer rank is a maximum of multiplicative functions"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S47962-cat-contraction
uses: []
assumes: []
concludes: []
related: [S0001, S41647]
proofs: [attacks/auto-S47962-cat-contraction/PRICES.md, attacks/auto-S47962-cat-contraction/verify_pool.py, attacks/auto-S47962-cat-contraction/pool.json]
referees: []
superseded_by:
tags: [stabilizer-rank, asymptotic-spectrum]
statement_sha: 9d1bb6cc21699f33
---

## Statement

For each pure state $X$ the asymptotic exact stabilizer rank $\lim_m\chi(X^{\otimes m})^{1/m}$ is the maximum of $p(X)$ over nonnegative functions on all state vectors that are multiplicative on tensor products, subadditive on vector sums, invariant under nonzero scaling, normalized on zero and unit scalars and monotone under postselected stabilizer operations.

## Description

Take the joint asymptotic rate of products of any finite list. At an interior differentiability point its slopes give simultaneous values respecting all the operations. Approach the axis of the target state and pass to a limit. Compactness gives one function for the full collection.

## Evidence

Section 1 of PRICES.md gives a direct proof, including the uniform convergence used in expanding sums. The maximizing function can depend on the target.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
