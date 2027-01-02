---
id: S48244
aliases: [S48244]
kind: computation
title: "Expected normalized mask cost for the 0.38987 recursion decays exponentially"
status: proved
priority: normal
date: 2026-12-17
round: attacks/auto-S48242-recursive-qubits
uses: []
assumes: []
concludes: []
related: [S48242, S48243]
proofs: [attacks/auto-S48242-recursive-qubits/README.md, attacks/auto-S48242-recursive-qubits/verify.py, attacks/auto-S48242-recursive-qubits/taylor.py]
referees: []
superseded_by:
tags: [interpolation, upper-bound, certificate]
statement_sha: 171ee1a63571803c
---

## Statement

For the distribution in Section 4 of the proof, let $`m=10^7\ell`$, $`U=(10^7-11)\ell`$, $b=0.38987$, $`p_F=0.37095992412`$. For each mask $y$ let $`f_P(y),f_F(y)`$ count rows with one marked slot among the $6U$ Pauli and $8U$ face rows respectively. Then $`\mathbb E\sum_{|y|\ge10\ell}2^{-b f_P(y)-(b-p_F) f_F(y)}\le\operatorname{poly}(m)\exp(-10^{-13}m)`$ for integers $`\ell\ge1`$.

## Description

One shuffle feeds both six-slot and seven-slot rows. Two of the thirty face row types draw only from the group without singletons.

## Evidence

Sections 4 and 5. The first-derivative interval check in verify.py and the Taylor enclosure in taylor.py both passed.

## History

- 2026-12-17 proposed with a proof, awaiting independent review.
