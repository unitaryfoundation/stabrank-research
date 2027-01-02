---
id: S48246
aliases: [S48246]
kind: computation
title: "Normalized mask sum for shuffled face rows at b = 0.38984"
status: proved
priority: normal
date: 2026-12-17
round: attacks/auto-S48242-recursive-qubits
uses: []
assumes: []
concludes: []
related: [S48244]
proofs: [attacks/auto-S48242-recursive-qubits/README.md, attacks/auto-S48242-recursive-qubits/SHUFFLES.md, attacks/auto-S48242-recursive-qubits/shuffles.py, attacks/auto-S48242-recursive-qubits/first_derivative.py]
referees: []
superseded_by:
tags: [upper-bound, interpolation, certificate]
statement_sha: 936a675e3a9d87ae
---

## Statement

For every positive multiple $`\ell`$ of six, take $`m=10^9\ell`$, $`U=(10^9-1100)\ell`$, $b=0.38984$ and $`p_F=0.37095992412`$. In the layout specified in SHUFFLES.md let $`f_P(y)`$ and $`f_F(y)`$ count rows with one marked slot in the two populations of $6U$ Pauli and $8U$ face sites. Then $`\mathbb E\sum_{|y|\ge1000\ell}2^{-b f_P(y)-(b-p_F) f_F(y)}\le\operatorname{poly}(m)\exp(-10^{-13}m)`$.

## Description

The face sites are divided into 29 kinds. Each has a separate shuffle with unused slots allowed. A separate shuffle fills one group of six-slot Pauli rows.

## Evidence

SHUFFLES.md, shuffles.py and first_derivative.py. The two estimates passed on 251 and 8651 intervals.

## History

- 2026-12-17 proposed with a proof, awaiting independent review.
