---
id: S48019
aliases: [S48019]
kind: theorem
title: "Unconditional exponents 0.0609573476 for matchings and 0.0430199686 for arbitrary GHZ factors"
status: proved
priority: normal
date: 2026-12-15
round: attacks/auto-S41673-three-state-capture
uses: [S0001, S0040, S48018]
assumes: []
concludes: []
related: [S48017, S41673]
proofs: [attacks/auto-S41673-three-state-capture/GENERATORS.md, attacks/auto-S41673-three-state-capture/verify_generators.py]
referees: []
superseded_by:
tags: [T-state, approximate-rank, capture, restricted-model, lower-bound, NORM-BASED]
statement_sha: af66d7af7a401e46
---

## Statement

Suppose each term has a decomposition into at least $j$ nonempty stabilizer factors. For $(p,C)$ as in [[S48018]], any list of $k$ such terms approximating $T^{\otimes n}$ at Euclidean error $0\le\delta<1$ satisfies
$$
 k\ge(1-\delta^2)^p F^{-np}\left(\frac{5+C}{6+C}\right)^{n-j}.
$$
For a fixed error the lower exponent per T is at least $0.0952188817\,j/n$ when $j/n$ is fixed. Different optimizations give $0.0609573476$ for arbitrary products of one- and two-qubit factors, $0.0456256302$ for factors of size at most three, and $0.0430199686$ for local-Clifford images of GHZ factors of arbitrary size. Partitions may vary between terms.

## Description

NORM-BASED. The cost is $((6+C)/(5+C))^{n-j}$. On a GHZ factor of size $m$ use $2-((4+C)/(5+C))^{m-1}$ instead. This improves the matching and GHZ rates in [[S48017]].

## Evidence

GENERATORS.md, Section 2 and the first table. The verifier checks the rates with rational enclosures.

## History

- 2026-12-15 proposed with a proof, awaiting independent review.
