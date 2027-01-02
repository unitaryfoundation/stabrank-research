---
id: S47939
aliases: [S47939]
kind: theorem
title: "Counting known zero positions gives the T lower exponent 0.00868312829"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S47922-two-sided
uses: [S0001, S0040, S47920, S47922, S47924, S47930, S47931, S47932, S47933, S47936, S47938]
assumes: []
concludes: []
related: [S47912, S47921, S47937]
proofs: [attacks/auto-S47922-two-sided/README.md, attacks/auto-S47922-two-sided/verify.py, attacks/auto-S47922-two-sided/verify_neighbors.py, attacks/auto-S47922-two-sided/neighbors.json]
referees: []
superseded_by:
tags: [T-state, approximate-rank, partial-swap, norm-based, planar-stability, lower-bound]
statement_sha: 2ff40cd69cb14fe5
---

## Statement

Under [[S47912]], for $c=6029178798117061/694355604957812500$ and every nonzero $n$-qubit vector $v$,
$$
  \chi(v)\ge 2^{cn}\frac{|\langle T^{\otimes n},v\rangle|^2}{\|v\|_2^2}.
$$
Thus $\chi_\delta(T^{\otimes n})\ge (1-\delta^2)2^{cn}$ at $n\ge1$ and $0\le\delta<1$. For fixed error below one this gives at least $2^{0.00868312829n}$ at all sufficiently large $n$ ([[S0001]], [[S0040]]).

## Description

NORM-BASED. Use the bipartite matching of [[S47938]]. Select a fixed fraction of the zero blocks on the left at the outer step of [[S47936]]. All 25 of their marks have zero partners. Conditional on the matching constraints, the designated positions are a uniform subset of the right zero marks. In the first moment this law can be bounded by independent designation at a polynomial cost. Use two cover probabilities on the right for each count of designated positions. The planar comparison [[S47912]] remains an unchecked input.

## Evidence

Section 17 proves the conditional selection and first moment bounds. The neighbor verifier enumerates both marked distributions and checks (22) and the outer ranges on 73 pieces for 51 rows.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
