---
id: S48084
aliases: [S48084]
kind: lemma
title: "The worst stabilizer for a Pauli configuration reaches the concavity bound within a factor of two"
status: proved
priority: normal
date: 2026-12-15
round: attacks/auto-S46744-shared-label
uses: [S0001, S41561, S43147]
assumes: []
concludes: []
related: [S43102, S43146]
proofs: [attacks/auto-S46744-shared-label/README.md, attacks/auto-S46744-shared-label/verify.py]
referees: []
superseded_by:
tags: [T-state, lower-bound, exponent, asymptotic-spectrum, tensor]
statement_sha: d6eaf1bb9f093a72
---

## Statement

Let $S$ consist of $m\ge1$ distinct projective $n$-qubit Paulis, $D=2^n$, $t=d_\phi(B,C)$ and $K_S=\max_{s\text{ stabilizer}}\phi(\Lambda_S s)$ as in [[S43147]]. Then
$$m^t\left(\frac{m(D+1)}{m+D}\right)^{1-t}\le K_S\le m^t\min(D,m)^{1-t}.$$

## Description

If the nonempty stabilizer cosets contain $m_j$ labels then the price is $\sum_jm_j^t$. A uniform Lagrangian has expected ordered collision count $m+m(m-1)/(D+1)$. Choose a Lagrangian with at most the expectation and use Hölder. This controls the maximum over all stabilizers. It gives no information about which states an optimal decomposition contains.

## Evidence

See the proof in Section 2. The verifier checks the incidence probability through three qubits and 2,607 small examples.

## History

- 2026-12-15 proposed with a proof, awaiting independent review.
