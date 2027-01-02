---
id: S48026
aliases: [S48026]
kind: lemma
title: "A small negative Hadamard mask forces a fidelity penalty or sharp orbit capture"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S41673-three-state-capture
uses: [S4550, S48023, S48025]
assumes: []
concludes: []
related: [S41673]
proofs: [attacks/auto-S41673-three-state-capture/ORBITS.md, attacks/auto-S41673-three-state-capture/verify_orbit.py]
referees: []
superseded_by:
tags: [T-state, capture, code]
statement_sha: 23967c5b23fb4437
---

## Statement

Suppose $K_x<0$ and $e=-2\log_2|K_x|\in\{1,2,3,4\}$. Either [[S41673]] holds for this orbit or $p\le(12-8\sqrt2)(1+K_x)F^{-e}/2$ in the notation of [[S48023]].

## Description

The two-state common code has a fidelity loss when some site uses incompatible axes. Otherwise its invariance forces all affected bits to be free, and the rest factors out as a product.

## Evidence

See ORBITS.md, Section 4. The result permits any number of independent masks.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
