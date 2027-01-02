---
id: S48061
aliases: [S48061]
kind: lemma
title: "Two entropy inequalities suffice for biasing several shells at once"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S48042-adaptive-sampling
uses: [S48060]
assumes: []
concludes: []
related: [S48050, S48059]
proofs: [attacks/auto-S48042-adaptive-sampling/RADIAL.md, attacks/auto-S48042-adaptive-sampling/verify_radial_rate.py]
referees: []
superseded_by:
tags: [T-state, approximate-rank, sparsification, upper-bound]
statement_sha: 6525940c34c5c267
---

## Statement

Under the hypotheses of RADIAL.md Section 4 on a fixed number of classes of shells with proposal probabilities $a_{ix}$ and means $\mu_i=p\sum_x a_{ix}$, use $B,C,s,p$ there. Assign the three parameters $(B_i,C_i,\beta_i)$ of that section to each class. If
$$
 \sum_i\mu_i B_i\le (B-\epsilon)n,\qquad
 \sum_i\mu_i C_i\le (C-\epsilon)n
$$
for some fixed $\epsilon>0$, some binary matrix $G$ with $r$ rows satisfies
$$
 \sum_x w(x)-2^r\sum_{Gx=0} w(x)\ \ge\
 \sum_{i,x} a_{ix}\beta_i w(x)-o(nt^s/p).
$$

## Description

A product of normalized coefficient arrays has calculable biases and even moments. Remove an index whenever a short circuit could couple it to another occupied index.

## Evidence

RADIAL.md Sections 3–4 bound the surviving even terms and the mass removed by circuits separately. The short-sum bound in Section 2 handles degrees below a small fixed fraction of the length.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
