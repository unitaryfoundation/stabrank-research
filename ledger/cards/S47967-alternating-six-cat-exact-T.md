---
id: S47967
aliases: [S47967]
kind: theorem
title: "Alternating six-qubit corrections give exact T upper exponent below 0.395551"
status: proved
priority: normal
date: 2026-12-15
round: attacks/auto-S47962-cat-contraction
uses: [S0001, S0002, S0007, S0300]
assumes: []
concludes: []
related: [S0006, S47963, S47964, S47965, S47966]
proofs: [attacks/auto-S47962-cat-contraction/README.md, attacks/auto-S47962-cat-contraction/verify.py]
referees: []
superseded_by:
tags: [T-state, cat, upper-bound, exact-rank]
statement_sha: f35c463ad58845e6
---

## Statement

Let $R=1256131143487044953$. The complex stabilizer rank of the magic cat on 154 qubits is at most $R$. Therefore the exact T exponent ([[S0001]], [[S0300]]) satisfies
$$
 c_T\le\log_2(R)/152=0.39555061053504\ldots <0.395551 .
$$

## Description

Write the six-qubit cat as $2A+\alpha B+\bar\alpha K$ in the notation of [[S0007]] and Section 1 of the proof. The auxiliary tensor $4A-B-K$ has a three-term expansion whose last term fixes four bits. Alternate it with its conjugate bit flip on a path. Adjacent last terms are incompatible. Adding the two orientations costs one stabilizer per surviving word by Pauli postselection. At length 38 the correction cancels more original words than it costs. This improves [[S47966]] and uses only the elementary six-qubit identity and stabilizer operations.

## Evidence

Section 8, equations (11) and (12). The verifier checks the local identities on all inputs, the path count by a recurrence and small enumerations, the coefficient zeros by two counts and the exponent by an integer inequality.

## History

- 2026-12-15 proposed with a proof, awaiting independent review.
