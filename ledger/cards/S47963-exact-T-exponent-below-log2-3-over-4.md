---
id: S47963
aliases: [S47963]
kind: theorem
title: "Exact T upper exponent at most log2(7624915067835)/108 = 0.396239429689... below log2(3)/4"
status: proved
priority: normal
date: 2026-12-15
round: attacks/auto-S47962-cat-contraction
uses: [S0001, S0002, S0300, S47962]
assumes: []
concludes: []
related: [S0006, S0014, S43105]
proofs: [attacks/auto-S47962-cat-contraction/README.md, attacks/auto-S47962-cat-contraction/verify.py]
referees: []
superseded_by:
tags: [T-state, cat, upper-bound, exact-rank]
statement_sha: 4a5a1ffb43f817c8
---

## Statement

For every integer $n\ge1$,
$$
 \chi(T^{\otimes(n+108)})\le 7\,624\,915\,067\,835\,\chi(T^{\otimes n}).
$$
In particular the exact stabilizer rank exponent of [[S0300]] satisfies
$$
 c_T\le \frac{\log_2(7\,624\,915\,067\,835)}{108}
 <\frac{\log_2 3}{4}.
$$

## Description

Apply the contraction in [[S0014]] with the 110-qubit cat of [[S47962]]. The new numerator is strictly less than $3^{27}$ and $108=4\cdot27$. This gives a strict improvement over the exact upper exponent in [[S0006]].

## Evidence

Section 5 of the proof gives the recurrence on every positive input length and iterates it separately on each residue class. The strict inequality is an integer comparison.

## History

- 2026-12-15 proposed with a proof, awaiting independent review.
