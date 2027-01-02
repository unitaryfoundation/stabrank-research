---
id: S48040
aliases: [S48040]
kind: lemma
title: "Counting product letters with three entangled bras and two product tests"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S41673-three-state-capture
uses: [S0001]
assumes: []
concludes: []
related: [S48011, S48016, S41673]
proofs: [attacks/auto-S41673-three-state-capture/ERASURE.md, attacks/auto-S41673-three-state-capture/verify_erasure.py, attacks/auto-S41673-three-state-capture/README.md, attacks/auto-S41673-three-state-capture/verify.py]
referees: []
superseded_by:
tags: [T-state, capture, approximate-rank, restricted-model, product-states, NORM-BASED]
statement_sha: 431c612833b5fd6a
---

## Statement

Use the real T frame $h=(1,t)/\sqrt{1+t^2}$, $g=(-t,1)/\sqrt{1+t^2}$, $t=\sqrt2-1$, and identify these vectors with their bras in the tests below. On any two sites of a list of products of one-qubit Pauli eigenstates, let $d_{AB},d_M,d_X,d_Y,d_Z$ denote the surviving fractions for $(h\pm g/t)\otimes(h\pm tg)$, $h\pm ig$ on just one site, $hh\pm i gg/t$, $hh\pm gg$ and $hh\pm itgg$, respectively, averaged over orders and independent signs. If $P_{MM}$ is the fraction with two Y eigenstates, then for $0\le k\le1$,
$$8d_{AB}+(8-2k)d_M+kd_X+2d_Y+kd_Z=14-(1-k)P_{MM}.$$

## Description

The two-site product test double counts a pair when it hits both letters. The three tests with entangled bras supply the correction. The letters on all retained sites are unchanged.

## Evidence

ERASURE.md, Sections 1 and 2. The rational script verify_erasure.py enumerates all 36 ordered input pairs at both endpoints of the affine identity.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
