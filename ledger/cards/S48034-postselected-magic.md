---
id: S48034
aliases: [S48034]
kind: theorem
title: "Stabilizer fidelity after imposing small groups of commuting Pauli checks"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S41673-three-state-capture
uses: [S48029, S48030, S48032, S48033]
assumes: []
concludes: []
related: [S41673]
proofs: [attacks/auto-S41673-three-state-capture/CHECKS.md, attacks/auto-S41673-three-state-capture/verify_checks.py]
referees: []
superseded_by:
tags: [T-state, capture, stabilizer-codes]
statement_sha: 0777b19a8ede7c1b
---

## Statement

Let $U$ be signed stabilizers of $s$, splitting across disjoint blocks. In each block restrict its labels to sites with two independent local Paulis. If these restrictions have rank at most six or their X/Z masks have rank at most four, then $|\langle s|h^{\otimes n}\rangle|^2\le F^n\theta(U)S_U(0)$. The normalized projection of $h^{\otimes n}$ onto the code, when defined, has fidelity at most $|U|F^n\theta(U)$ with any stabilizer in that code.

## Description

Take a least-rank subgroup preserving the positive fraction. The quotient estimates prove a density bound by induction. Any counterexample then has a block where a maximizing quotient preserves the positive fraction. Average the strict one-site inequalities over its lost sites.

## Evidence

CHECKS.md, Sections 1–3.1 with estimates from Sections 4–5. There is no product assumption on the seed.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
