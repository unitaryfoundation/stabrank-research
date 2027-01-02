---
id: S48002
aliases: [S48002]
kind: lemma
title: "A negative real overlap relative to a nearest T product forces relative fidelity at most one quarter"
status: proved
priority: normal
date: 2026-12-15
round: attacks/auto-S41673-three-state-capture
uses: [S0001, S0040]
assumes: []
concludes: []
related: [S41673, S41819, S42741]
proofs: [attacks/auto-S41673-three-state-capture/README.md, attacks/auto-S41673-three-state-capture/verify.py]
referees: []
superseded_by:
tags: [T-state, capture, approximate-rank, norm-based, sparsification]
statement_sha: e8530ee947208f32
---

## Statement

Let $T_n=T^{\otimes n}$, $F=\cos^2(\pi/8)$, and $a$ a product of $|+\rangle,|{+i}\rangle$ with phase chosen so $\langle a|T_n\rangle=F^{n/2}$. If $s$ is a unit stabilizer with $\langle s|a\rangle>0$ real, put $b=F^{-n/2}\langle s|T_n\rangle$. Then $|\operatorname{Im} b|\le1/2$ and $\operatorname{Re} b<0$ implies $|b|\le1/2$ ([[S0001]], [[S0040]]).

## Description

NORM-BASED. In the real Hadamard frame the relative amplitude is a convex combination of quadratic Gauss sums having phase one at zero. The sums outside the disk of radius one half lie on its right.

## Evidence

Section 1. The verifier also enumerates 16,932 phase averages through dimension four.

## History

- 2026-12-15 proposed with a proof, awaiting independent review.
