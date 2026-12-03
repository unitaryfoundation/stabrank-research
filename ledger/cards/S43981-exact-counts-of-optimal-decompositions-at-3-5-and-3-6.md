---
id: S43981
aliases: [S43981]
kind: computation
title: g_2 (x) g_4 has exactly 3,892 and g_2 (x) g_5 exactly 40 optimal five-term decompositions - the complete lists at (3,5) and (3,6)
status: refereed
priority: archived
date: 2026-12-02
round: attacks/auto-S0324-gamma45
uses: [S0001, S0004, S0301, S0318, S0326, S0373]
assumes: []
concludes: []
related: [S43980, S0324, S0321, S0325, S0372]
proofs: [attacks/auto-S0324-gamma45/README.md#02-computation, attacks/auto-S0324-gamma45/results/optdec_t6.json, attacks/auto-S0324-gamma45/results/optdec_g25.json]
referees: [attacks/auto-S0324-gamma45/referees.md#01-referee-s43980]
superseded_by:
tags: [W-state, exact-values, computation]
lean:
statement_sha: ef1dadcd1f994ad5
---

## Statement

With $g_\ell=|0^\ell\rangle+\delta_{\ell,1}$ as in [[S0326]], the six-qubit vector $g_2\otimes g_4$ has exactly $3{,}892$ decompositions into five stabilizer states and the seven-qubit vector $g_2\otimes g_5$ has exactly $40$, counting unordered sets of five stabilizer rays whose span contains the vector; both numbers are the counts of optimal decompositions of $\psi_{3,5}=W_3\otimes W_5$ and $\psi_{3,6}=W_3\otimes W_6$ by [[S0326]].

## Description

Continues the sequence of complete optimal lists: $2$ at $(3,3)$ ([[S0321]]), $11{,}208$ at $(3,4)$ and $39{,}453$ at $(4,4)$ ([[S0325]], [[S0372]]). Both lists are closed under the full block symmetry ($S_2\times S_4$ with $48$ elements, and $S_2\times S_5$ with $240$, the latter mixing the lifted qubit with the others), which the enumeration never used; this is the completeness check beyond the exact verification of every member. The list at $(3,5)$ is the base of the decision $\gamma(4,5)=6$ ([[S43980]]); the list at $(3,6)$ is its positive control, the same final kernel invocation that returns nothing at $(4,5)$. Method and counts: `02-computation.md` of the round.

## Evidence

`attacks/auto-S0324-gamma45/results/optdec_t6.json` (the $3{,}892$, with exact coefficients; SHA-256 in `results/SHA256SUMS-private-proofs-dir` and inside the file), `attacks/auto-S0324-gamma45/results/optdec_g25.json` (the $40$), logs `logs/avlift_real.log` and `logs/control_final.log`.

## History

- 2026-12-02 created in round `attacks/auto-S0324-gamma45` by vprusso.
- 2026-12-02 refereed Correct by a fresh-context referee (`attacks/auto-S0324-gamma45/referees.md#01-referee-s43980`), who re-verified both lists exactly with independent code, including the closures under $48$ and $240$ permutations.
