---
id: S47998
aliases: [S47998]
kind: proposition
title: "Keeping the product of savings gives exact T exponent below 0.3945663948352"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S47962-cat-contraction
uses: [S47997, S47993, S47992]
assumes: []
concludes: []
related: [S47996, S47989]
proofs: [attacks/auto-S47962-cat-contraction/QUADRATIC.md, attacks/auto-S47962-cat-contraction/verify_quadratic.py, attacks/auto-S47962-cat-contraction/quadratic.json]
referees: []
superseded_by:
tags: [stabilizer-rank, upper-bound, magic-cat]
statement_sha: 94f87ded58cde2b7
---

## Statement

The exact stabilizer rank exponent of T powers is strictly below $0.3945663948352$.

## Description

Use 797 pair identities on 560 states. Ninety auxiliary tests followed by a final test certify a saving of at least $2382970000\cdot 3^{48}/10^{12}$, replacing the saving of S47996. Keep the masks on two unused labels and absorb the phase at the fixed endpoint.

## Evidence

QUADRATIC.md and the integer verifier verify_quadratic.py with quadratic.json. The numerical bound uses only integer and rational inequalities.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
