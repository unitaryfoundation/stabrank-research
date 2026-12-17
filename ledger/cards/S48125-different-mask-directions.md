---
id: S48125
aliases: [S48125]
kind: lemma
title: "Each mask can use a separate direction on the same label"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S47962-cat-contraction
uses: [S47993, S48122]
assumes: []
concludes: []
related: [S47969, S48123]
proofs: [attacks/auto-S47962-cat-contraction/README.md, attacks/auto-S47962-cat-contraction/verify_nested.py, attacks/auto-S47962-cat-contraction/verify_open.py, attacks/auto-S47962-cat-contraction/verify_quadratic.py, attacks/auto-S47962-cat-contraction/pairs730.json, attacks/auto-S47962-cat-contraction/verify_directions.py, attacks/auto-S47962-cat-contraction/directions.json]
referees: []
superseded_by:
tags: [upper-bound, magic-cat]
statement_sha: 5e2d00655185d6d9
---

## Statement

Fix a first-block label in the two-path construction of [[S48123]]. Let $\mathcal M$ be a finite list of masks leaving alternating signs, each with its own direction $d_E$. Write $H_s(d)$ for the number of second words satisfying $R_z(w)=d\cdot w$ for a specified exact set of $s$ sites carrying $A$, and $\Delta_a f(u)=f(u+a)-f(u)$. The net number of extra zeros is
$$
  \sum_{\varnothing\ne I\subseteq\mathcal M}
     \sum_{s\ge l_I}\binom{25-l_I}{s-l_I}
          \left(\prod_{E\in I}\Delta_{d_E}\right)H_s(0),
  \qquad l_I=\left|\bigcup_{E\in I}E\right|.
$$
Each mask has its individual cost from [[S48122]].

## Description

A word sees the sum of the directions of all masks it contains. The multivariate finite difference also accounts for old zeros lost in an overlap.

## Evidence

Sections 29.2–29.3 give the coefficient test, expand the product of translations and sum over all sets of sites.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
