---
id: S48003
aliases: [S48003]
kind: lemma
title: "Any pair of stabilizers above half the best T fidelity has nonnegative interference"
status: proved
priority: normal
date: 2026-12-15
round: attacks/auto-S41673-three-state-capture
uses: [S0001, S0040, S41819, S48002]
assumes: []
concludes: []
related: [S41673, S42741]
proofs: [attacks/auto-S41673-three-state-capture/README.md, attacks/auto-S41673-three-state-capture/verify.py]
referees: []
superseded_by:
tags: [T-state, capture, approximate-rank, norm-based, sparsification]
statement_sha: 8b03cd76fe5f1e30
---

## Statement

Put $T_n=T^{\otimes n}$ and $F=\cos^2(\pi/8)$. Let $s,r$ be unit stabilizers with squared fidelities with $T_n$ both strictly above $F^n/2$. Then $\operatorname{Re}(\langle T_n|s\rangle\langle s|r\rangle\langle r|T_n\rangle)\ge0$.

## Description

NORM-BASED. Follow the measurement argument in [[S41819]]. In the real Hadamard frame, every such state outside the nearest product dictionary is a two-point superposition after local Hadamards. Pairs with a nearest product state use [[S48002]].

## Evidence

Section 2. The verifier checks the signs at all 360 corners of the finite phase cases.

## History

- 2026-12-15 proposed with a proof, awaiting independent review.
