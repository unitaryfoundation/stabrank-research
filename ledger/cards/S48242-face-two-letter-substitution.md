---
id: S48242
aliases: [S48242]
kind: theorem
title: "A three-by-three count gives c_F < 0.37095992412"
status: proved
priority: normal
date: 2026-12-17
round: attacks/auto-S48242-recursive-qubits
uses: [S3611, S3600]
assumes: []
concludes: []
related: [S4315, S3612]
proofs: [attacks/auto-S48242-recursive-qubits/README.md, attacks/auto-S48242-recursive-qubits/verify.py, attacks/auto-S48242-recursive-qubits/face.py]
referees: []
superseded_by:
tags: [face-centre, upper-bound, word-dictionary, substitution]
statement_sha: 4638bf61370b26dc
---

## Statement

There is a constant $C$ such that $`\chi(F^{\otimes n})\le C(1338.942114)^{n/28}`$ for all $`n\ge1`$. In particular $`c_F<0.37095992412`$.

## Description

For the face-state identity of Tang, Zhu, Bai and Wang (arXiv:2612.26983, Appendix E), count both marked letters before substitution. The three rows record how each input changes the first letter. A fixed positive weighting gives the smaller growth rate.

## Evidence

Section 1 and face.py verify the three identities on the flag, the two-letter count and the three positive integer margins. The logarithm comparison uses interval arithmetic.

## History

- 2026-12-17 proposed with a proof, awaiting independent review.
