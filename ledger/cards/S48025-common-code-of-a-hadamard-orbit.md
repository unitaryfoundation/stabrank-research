---
id: S48025
aliases: [S48025]
kind: lemma
title: "Common signed stabilizers of a Hadamard orbit and compression on a suborbit"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S41673-three-state-capture
uses: [S48002, S48023, S4550]
assumes: []
concludes: []
related: [S48004, S41673]
proofs: [attacks/auto-S41673-three-state-capture/ORBITS.md, attacks/auto-S41673-three-state-capture/verify_orbit.py]
referees: []
superseded_by:
tags: [T-state, capture, code]
statement_sha: 7d439d7e9e58a6b3
---

## Statement

For a basis of masks with nonzero seed correlations the full orbit has the same common signed stabilizers as the seed and its images under the basis masks. With notation of [[S48023]], let $C=B+\langle z\rangle$ be a one-generator extension, $K_z\ne0$ and $D_B,D_C$ the log dimensions of the common codes. Then $|\sum_{x\in B}K_{x+z}|\le(\sum_{x\in B}K_x)\,2^{e_z/2-D_C+D_B}$ where $e_z=-2\log_2|K_z|$.

## Description

The nilpotent parts of the binary Hadamard actions have pairwise zero product. Nonzero overlaps resolve signs. In a common Clifford frame the code is a coordinate space, and the compression bound follows from the size of a support intersection.

## Evidence

See ORBITS.md, Section 3, including the plane bound (6). Both spaces use bases with nonzero seed correlations.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
