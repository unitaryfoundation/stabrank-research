---
id: S48030
aliases: [S48030]
kind: lemma
title: "Negative conditional Pauli moments have total mass at most half a subspace"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S41673-three-state-capture
uses: [S48028]
assumes: []
concludes: []
related: [S41673]
proofs: [attacks/auto-S41673-three-state-capture/CHECKS.md, attacks/auto-S41673-three-state-capture/verify_checks.py]
referees: []
superseded_by:
tags: [T-state, capture, stabilizer-codes]
statement_sha: 5a0ff582583b2ede
---

## Statement

For checks $B$, choose $V<B$ maximizing the number $m$ of lost sites per dimension $k$ lost. In $B/V$, a subspace of dimension $j$ covers at least $mj/k$ lost sites. With positive acceptance on $V$, the contribution of a coset $g$ to $S_B(0)/S_V(0)$ is $2^{-w_g/2}y_g$, where $w_g$ is the weight there and $|y_g|\le1$. On every subspace $J$, $\sum_{g\in J}\max(0,-y_g)\le\lfloor|J|/2\rfloor$.

## Description

When three contributing cosets add to zero, the corresponding complementary Paulis commute, with the third equal to the product on the code. Pair cosets by a negative term. Collect equal masks before taking the second moment over sign flips.

## Evidence

CHECKS.md, Sections 3 and 3.2, equations (5), (6) and (10).

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
