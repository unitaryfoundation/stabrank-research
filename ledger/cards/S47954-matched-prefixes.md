---
id: S47954
aliases: [S47954]
kind: lemma
title: "The matching reduces the entropy bound for the two lists"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S47922-two-sided
uses: [S47938, S47953]
assumes: []
concludes: []
related: [S47950]
proofs: [attacks/auto-S47922-two-sided/README.md, attacks/auto-S47922-two-sided/ENTROPY.md, attacks/auto-S47922-two-sided/verify.py, attacks/auto-S47922-two-sided/verify_returns.py, attacks/auto-S47922-two-sided/verify_tilts.py, attacks/auto-S47922-two-sided/verify_entropy.py, attacks/auto-S47922-two-sided/entropy.json]
referees: []
superseded_by:
tags: [T-state, approximate-rank, partial-swap, norm-based, planar-stability]
statement_sha: 0d36e1d5e1b3d5fe
---

## Statement

Take the uniform matching of [[S47938]] with $N=600m$ edges. Classify the words by the block frequencies on both sides and the joint counts of zero neighbors on edges joining zero blocks, as in ENTROPY.md, Section 3. Independently label each zero block using a law depending on its side and number of zero neighbors. On a set of matchings of probability tending to one, the word count bound (2) there holds together with
$$
 H(Y_j)/N\le H(\mathcal X_j)/25+H(\mathcal Y_j)/24
       -I(\mathcal X_j;\mathcal Y_j)+o(1)
$$
for every word distribution in each class. The script letters are the two endpoint labels of a uniform edge at level $j$. All entropies use natural logs.

## Description

Count all labelings with a specified edge table on the original graph. Two coin flips at adjacent vertices are independent given the word. Edge tables concentrate since disjoint edges depend on disjoint coins. The same bounds hold for every subset of a class.

## Evidence

ENTROPY.md, Sections 3–4. The simultaneous count uses a polynomial number of vertex and edge profiles.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
