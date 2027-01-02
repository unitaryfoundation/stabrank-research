---
id: S48028
aliases: [S48028]
kind: lemma
title: "Sign flips of Pauli checks give the Hadamard orbit spectrum"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S41673-three-state-capture
uses: [S48023]
assumes: []
concludes: []
related: [S41673]
proofs: [attacks/auto-S41673-three-state-capture/CHECKS.md, attacks/auto-S41673-three-state-capture/verify_checks.py]
referees: []
superseded_by:
tags: [T-state, capture, symmetry]
statement_sha: 3cbe7140900430b5
---

## Statement

For signed Pauli checks $U$ inside the stabilizer of $s$, let $S_U(z)$ be $|U|$ times their acceptance probability on $Y^z h^{\otimes n}$, with $h$ the positive Hadamard eigenstate. Put $\theta(U)=\Pr_z[S_U(z)>0]$. For a mask space $C$, take all checks whose X/Z mask lies in $C$. Then $S_U(z)$ lists the eigenvalues of the orbit Gram matrix with equal repetition, so $\theta(U)=\dim\operatorname{span}\{H^x s:x\in C\}/|C|$.

## Description

Expand each local $H=(X+Z)/\sqrt2$. This groups terms of the Pauli projector by their mask. Sign flips give the Walsh transform.

## Evidence

See CHECKS.md, Section 1.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
