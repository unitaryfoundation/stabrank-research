---
id: S48039
aliases: [S48039]
kind: theorem
title: "Sharp capture for any stabilizer under five independent Hadamard masks"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S41673-three-state-capture
uses: [S48037, S48038, S48034, S48028]
assumes: []
concludes: []
related: [S41673, S48035]
proofs: [attacks/auto-S41673-three-state-capture/FIVE.md, attacks/auto-S41673-three-state-capture/verify_five.py, attacks/auto-S41673-three-state-capture/five.cpp]
referees: []
superseded_by:
tags: [T-state, capture, symmetry]
statement_sha: 1d4b181ff429dbcd
---

## Statement

The theorem of [[S48034]] holds also when the mask dimension cutoff in each block is increased to five. In particular $\|P_W h^{\otimes n}\|^2\le F^n\dim W$ for $W=\operatorname{span}\{H^x s:x\in C\}$ for any stabilizer $s$ and binary mask space $C$ of dimension at most five.

## Description

Apply the same induction, averaging the one-site inequality over the retained sites in the five-mask case. The positive fraction still counts the actual dimension of the orbit span.

## Evidence

FIVE.md, Sections 1 and 3 and CHECKS.md, Sections 1–3. This restricts the search space in [[S41673]]. It leaves the unrestricted approximate exponent open.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
