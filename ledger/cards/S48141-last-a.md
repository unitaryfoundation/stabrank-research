---
id: S48141
aliases: [S48141]
kind: lemma
title: "A final A permits grouping at the preceding site"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S47962-cat-contraction
uses: [S47962, S48137, S48140]
assumes: []
concludes: []
related: [S48139]
proofs: [attacks/auto-S47962-cat-contraction/OFFSETS.md, attacks/auto-S47962-cat-contraction/verify_offsets.py, attacks/auto-S47962-cat-contraction/verify_last.py]
referees: []
superseded_by:
tags: [stabilizer-rank, upper-bound, magic-cat]
statement_sha: 2a2581816d50dc9c
---

## Statement

Suppose the last site on a projected path is $A$. The normalized price of three completions that vary at the preceding site is bounded by the same single-site estimate as in [[S48140]], using the three coefficients at that site.

## Description

The joining bit is the parity of the other five bits of the preceding site. Project it there, copy its parity to four output qubits and apply a Pauli Z. This restores the factor from the last site and the joining bra.

## Evidence

OFFSETS.md, Section 3. For each pair of prefixes there are seven nonempty choices of rows to group one site earlier. The verifier charges the loss in all three affected arrays.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
