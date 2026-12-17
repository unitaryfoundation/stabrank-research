---
id: S48261
aliases: [S48261]
kind: theorem
title: "One stabilizer list spans all symmetric qubits with exponent below 0.387594"
status: proved
priority: normal
date: 2026-12-17
round: attacks/auto-S48242-recursive-qubits
uses: [S0001, S0300, S48243, S48259, S48260]
assumes: []
concludes: []
related: [S48258, S0004, S0362]
proofs: [attacks/auto-S48242-recursive-qubits/README.md, attacks/auto-S48242-recursive-qubits/SIGNED.md, attacks/auto-S48242-recursive-qubits/bernstein.py, attacks/auto-S48242-recursive-qubits/restricted_masks.py, attacks/auto-S48242-recursive-qubits/restricted_derivative.py, attacks/auto-S48242-recursive-qubits/CYCLES.md, attacks/auto-S48242-recursive-qubits/cycles.py, attacks/auto-S48242-recursive-qubits/PAIRS.md, attacks/auto-S48242-recursive-qubits/pairs.py, attacks/auto-S48242-recursive-qubits/pressure.py, attacks/auto-S48242-recursive-qubits/forty.py, attacks/auto-S48242-recursive-qubits/FORTY.md]
referees: []
superseded_by:
tags: [upper-bound, symmetric, interpolation]
statement_sha: 0b303152681eb781
---

## Statement

For some $`\epsilon>0`$ a common list of $`O(2^{(0.387594-\epsilon)n})`$ stabilizer states spans the symmetric subspace of $n$ qubits. In particular $`c_T\le c_{\rm sym}<0.387594`$.

## Description

Combine the 40-pair graph bound with the new face rows. The distribution of the bits changes which multipliers vanish. The multipliers are still affine, take values in a finite set and equal one at zero, so the same Boolean recursion applies.

## Evidence

FORTY.md, Sections 2 and 3 of README.md and the recurrence in SIGNED.md.

## History

- 2026-12-17 proposed with a proof, awaiting independent review.
