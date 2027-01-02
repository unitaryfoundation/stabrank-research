---
id: S48285
aliases: [S48285]
kind: theorem
title: "Sharp capture for nearest products plus a second list with one common set of changed sites"
status: proved
priority: normal
date: 2026-12-17
round: attacks/auto-S41673-three-state-capture
uses: [S41670, S48284]
assumes: []
concludes: []
related: [S41671, S41673, S48005]
proofs: [attacks/auto-S41673-three-state-capture/TWO_LISTS.md, attacks/auto-S41673-three-state-capture/verify_two_lists.py]
referees: []
superseded_by:
tags: [T-state, capture, approximate-rank, restricted-model, product-states, NORM-BASED]
statement_sha: e357fe090f05d35d
---

## Statement

Set $F=(2+\sqrt2)/4$, $h=\sqrt F(1,\sqrt2-1)$, $A=\{0,+\}$ and $B=\{1,-,{+i},{-i}\}$, using the six single-qubit Pauli eigenstates. Take a list of arbitrary words over $A$ and a second list whose words use letters from $B$ on a common set of $k$ sites and letters from $A$ elsewhere. Let $j$ count the sites where all four letters of $B$ occur. For the combined span $V$ on $n$ qubits, $\|P_V h^{\otimes n}\|^2\le F^n\dim V$ whenever $k\le64$ or $j\le k/4+19$.

## Description

In particular an arbitrary list of nearest products may be enlarged by any single product stabilizer. For several added products, three non-nearest letters per changed site are always allowed if the changed set is common. The proof bounds both the angle between the lists and the projection onto the second list. It places no limit on the number of qubits.

## Evidence

TWO_LISTS.md, Sections 1–5. The integer checks in verify_two_lists.py cover the continuous local fractions and both choices of exponents.

## History

- 2026-12-17 proposed with a proof, awaiting independent review.
