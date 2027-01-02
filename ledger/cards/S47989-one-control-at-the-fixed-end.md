---
id: S47989
aliases: [S47989]
kind: theorem
title: "One qubit supplies the last T phase and the control at a fixed end, giving c_T below 0.394567261848"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S47962-cat-contraction
uses: [S47968, S47972, S47984, S47988]
assumes: []
concludes: []
related: [S0006, S47980]
proofs: [attacks/auto-S47962-cat-contraction/README.md, attacks/auto-S47962-cat-contraction/verify_nested.py]
referees: []
superseded_by:
tags: [T-state, exact, upper-bound, cat]
statement_sha: ee0e97bd5f11d2db
---

## Statement

For the exact stabilizer rank exponent of T, $c_T<0.394567261848$. With $x=2^{c_T}$, $q=1.3151424$ and $B_{20}$ as in [[S47988]], one has $x^{193}\le x(B_{20}-qD)+qD$ for $D=314690103538836721280$.

## Description

On the 23-site path expand toward the outer end. If this bit is fixed in one orientation, it is fixed to its complement in the other. The bra turning the magic cat into a T product can be implemented on this pair by adjusting the control ratio. These branches are separate from the nested pairs.

## Evidence

See Section 21 and the capped calculation in verify_nested.py. The same word tables as [[S47988]] suffice, with a new count of designated fixed ends. The argument uses $x+\epsilon$ as a price for T before taking the limit.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
