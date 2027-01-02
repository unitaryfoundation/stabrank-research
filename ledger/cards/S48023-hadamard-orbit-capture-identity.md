---
id: S48023
aliases: [S48023]
kind: lemma
title: "Hadamard orbit capture is determined by one Walsh eigenvalue"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S41673-three-state-capture
uses: [S4550]
assumes: []
concludes: []
related: [S41673, S41671]
proofs: [attacks/auto-S41673-three-state-capture/ORBITS.md, attacks/auto-S41673-three-state-capture/verify_orbit.py]
referees: []
superseded_by:
tags: [T-state, capture, symmetry]
statement_sha: 6a7cee840baf4400
---

## Statement

In the real Hadamard frame let $s$ be any unit stabilizer and $C$ any binary linear space of masks. Write $K_x=\langle s|H^x|s\rangle$ for tensor Hadamards and $p=F^{-n}|\langle s|h^{\otimes n}\rangle|^2$. For $p>0$ the relative capture of the orbit span is $|C|p/\sum_C K_x$. Its dimension is the number of positive Walsh coefficients. Nonnegative correlations imply the sharp bound of [[S41673]].

## Description

Project onto the invariant component of the seed. All other components are orthogonal to the target. With nonnegative correlations the constant eigenvalue is maximal.

## Evidence

See ORBITS.md, Section 1. This holds at arbitrary orbit size.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
