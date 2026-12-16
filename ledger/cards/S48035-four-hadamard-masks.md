---
id: S48035
aliases: [S48035]
kind: theorem
title: "Sharp capture for four Hadamard masks and for six masks on seeds of full Y support"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S41673-three-state-capture
uses: [S48028, S48034]
assumes: []
concludes: []
related: [S41673, S48027]
proofs: [attacks/auto-S41673-three-state-capture/CHECKS.md, attacks/auto-S41673-three-state-capture/verify_checks.py]
referees: []
superseded_by:
tags: [T-state, capture, symmetry]
statement_sha: c91a185b8a8475cf
---

## Statement

For any stabilizer $s$ and binary linear mask space $C$, put $W=\operatorname{span}\{H^x s:x\in C\}$. Then $\|P_W h^{\otimes n}\|^2\le F^n\dim W$ if $\dim C\le4$ or $\dim C+\dim K\le6$, where $K$ consists of stabilizers of $s$ with only I and Y letters up to sign. In particular $\dim K=0$ for full support in the product Y basis.

## Description

Use all stabilizers whose masks belong to $C$. The positive fraction in the postselection theorem gives the actual dimension even with dependent orbit vectors.

## Evidence

CHECKS.md, Section 1. This is a restricted case of [[S41673]] for arbitrary seed entanglement.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
