---
id: S48258
aliases: [S48258]
kind: theorem
title: "A common spanning exponent below 0.38764 for symmetric qubits"
status: proved
priority: normal
date: 2026-12-17
round: attacks/auto-S48242-recursive-qubits
uses: [S0001, S0300, S48243, S48256, S48257]
assumes: []
concludes: []
related: [S48254, S0004, S0362]
proofs: [attacks/auto-S48242-recursive-qubits/README.md, attacks/auto-S48242-recursive-qubits/SIGNED.md, attacks/auto-S48242-recursive-qubits/signed_masks.py, attacks/auto-S48242-recursive-qubits/signed_derivative.py, attacks/auto-S48242-recursive-qubits/CYCLES.md, attacks/auto-S48242-recursive-qubits/cycles.py, attacks/auto-S48242-recursive-qubits/PAIRS.md, attacks/auto-S48242-recursive-qubits/pairs.py, attacks/auto-S48242-recursive-qubits/pressure.py]
referees: []
superseded_by:
tags: [upper-bound, symmetric, interpolation]
statement_sha: ac5d8dfcf7097b8c
---

## Statement

For some $`\epsilon>0`$ and all $n$ a list of $`O(2^{(0.38764-\epsilon)n})`$ stabilizer states spans the symmetric subspace on $n$ qubits. In particular $`c_T\le c_{\rm sym}<0.38764`$.

## Description

Use S48256 in S48257. The signed multipliers are affine and equal to one at zero. Their values form a fixed finite set, so the Boolean interpolation and the grouping of moving sites still apply.

## Evidence

Sections 2 and 3 of README.md and the calculations in PAIRS.md and SIGNED.md.

## History

- 2026-12-17 proposed with a proof, awaiting independent review.
