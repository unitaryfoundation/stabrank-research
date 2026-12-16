---
id: S48207
aliases: [S48207]
kind: lemma
title: "A selected block may contain swaps"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S47922-two-sided
uses: [S47936, S47953]
assumes: []
concludes: []
related: [S48204]
proofs: [attacks/auto-S47922-two-sided/README.md, attacks/auto-S47922-two-sided/ENTROPY.md, attacks/auto-S47922-two-sided/COUPLING.md, attacks/auto-S47922-two-sided/SPLIT.md, attacks/auto-S47922-two-sided/MIXTURE.md, attacks/auto-S47922-two-sided/NONZERO.md]
referees: []
superseded_by:
tags: [T-state, approximate-rank, partial-swap, norm-based, planar-stability]
statement_sha: c10594eb2d9d2b89
---

## Statement

Use the nested rectangles of [[S47936]] with decreasing ratios of first to second coordinates of the corners $V_i$, starting with $V_0=U$. In the information bound of [[S47953]] a block of retained length $n$ and retained weight $H$ may take any positive label $i$, with saving in nats
$$
 n g_i-H\frac{4\ln 2}{W_U}(1-\|P_i\|_2),\qquad
 P_i=\frac{U_y}{V_{i,y}}V_i .
$$
Here $g_i=4(\ln 2)(s_i-\|V_i\|_2)/W_U$ and $W_U=2(U_x+U_y)$. The disclosure term is unchanged.

## Description

Start all wires of the block at the sign choices of the same point determined by its label. Keep them there until the indicated fold, then connect to the new corners. The point lies on the ray through those corners, preserving the savings on all identity coordinates.

## Evidence

NONZERO.md, Section 1. The order of disclosure is needed to obtain a common placement for each sum.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
