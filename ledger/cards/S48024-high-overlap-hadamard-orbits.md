---
id: S48024
aliases: [S48024]
kind: theorem
title: "Hadamard orbits of seeds above 0.4437 of maximum fidelity obey sharp capture"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S41673-three-state-capture
uses: [S48023, S48003]
assumes: []
concludes: []
related: [S41673, S41819]
proofs: [attacks/auto-S41673-three-state-capture/ORBITS.md, attacks/auto-S41673-three-state-capture/verify_orbit.py]
referees: []
superseded_by:
tags: [T-state, capture, symmetry]
statement_sha: 4e056a3c553391e1
---

## Statement

If $p>4437/10000$ in [[S48023]], then the squared capture of the normalized target by the whole orbit span is at most $F^n$ times its dimension, for any number of independent masks.

## Description

Refining the two-postselection argument leaves only a two-point state or top and Bell factors. Negative correlations require an odd support and a minus sign in the two-point case. Their total magnitude is bounded using the maximum of a Hamming weight sum over cosets.

## Evidence

See ORBITS.md, Section 2. The seed may be entangled across the entire register.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
