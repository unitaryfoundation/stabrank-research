---
id: S48269
aliases: [S48269]
kind: computation
title: "Sharing Pauli and face bits gives a mask estimate at 0.386745"
status: proved
priority: normal
date: 2026-12-17
round: attacks/auto-S48242-recursive-qubits
uses: []
assumes: []
concludes: []
related: [S48267, S48266]
proofs: [attacks/auto-S48242-recursive-qubits/README.md, attacks/auto-S48242-recursive-qubits/LINKED.md, attacks/auto-S48242-recursive-qubits/linked.py, attacks/auto-S48242-recursive-qubits/linked_der.py]
referees: []
superseded_by:
tags: [upper-bound, interpolation, certificate]
statement_sha: 02cd221c8f87c6ef
---

## Statement

For $`m=10^9\ell`$, $`U=(10^9-1100)\ell`$, $b=0.386745$ and $`p_F=0.36750482`$ the rows in LINKED.md satisfy $`\mathbb E\sum_{|u|\ge1000\ell}2^{-b f_P(u)-(b-p_F)f_F(u)}\le\operatorname{poly}(m)\exp(-10^{-15}m)`$ for every positive integer $`\ell`$.

## Description

Four face rows at each Pauli star use its center and sample two of its five leaves. Averaging conditional on the number of marked leaves gives a joint cost for these rows. There are 25 further face row types.

## Evidence

LINKED.md. Taylor enclosures on 916 intervals and a second calculation from the 64 assignments and ten leaf pairs on 9,104 intervals.

## History

- 2026-12-17 proposed with a proof, awaiting independent review.
