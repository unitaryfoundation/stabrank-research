---
id: S48208
aliases: [S48208]
kind: lemma
title: "A conditional mark count for selected nonzero blocks"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S47922-two-sided
uses: [S47954, S47955, S47959, S48204, S48207]
assumes: []
concludes: []
related: [S48205]
proofs: [attacks/auto-S47922-two-sided/README.md, attacks/auto-S47922-two-sided/ENTROPY.md, attacks/auto-S47922-two-sided/COUPLING.md, attacks/auto-S47922-two-sided/SPLIT.md, attacks/auto-S47922-two-sided/MIXTURE.md, attacks/auto-S47922-two-sided/NONZERO.md]
referees: []
superseded_by:
tags: [T-state, approximate-rank, partial-swap, norm-based, planar-stability]
statement_sha: 6c93eab54af5bf8e
---

## Statement

Use the uniform matching of [[S48204]] and the paths in [[S48207]]. Impose the total variation and probability bounds of NONZERO.md, Sections 2–3. For nonzero blocks drawn independently given the word, with label law depending only on degree and retained weight, the word count bound holds with the following replacement for each nonzero monomial of degree $j$ and retained weight $H$.
$$
 q^H t^j\exp\left(-A_H-(D-j)\xi_-\sum_i p_i r_i\right).
$$
Here $D$ is the block degree, $p_i$ its positive label probabilities, and $A_H,\xi_-,r_i$ are given by (4)–(6) and the mark fraction in Section 3. Use the revised marginal coefficients in Section 2 of NONZERO.md.

## Description

Condition on all positions and incidences of edges joining two zero blocks. The remaining assignments from zero to nonzero blocks are two uniform shuffles. Bound the exponential of their total credit by conditioning independent draws on their empirical tables.

## Evidence

NONZERO.md, Sections 2–4. The weighted count is a first moment over the matching. The label entropies are evaluated conditional on the word.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
