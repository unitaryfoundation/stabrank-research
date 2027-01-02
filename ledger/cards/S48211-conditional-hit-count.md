---
id: S48211
aliases: [S48211]
kind: lemma
title: "A nonzero block can choose its label using the number of zero neighbors"
status: proved
priority: normal
date: 2026-12-17
round: attacks/auto-S47922-two-sided
uses: [S47954, S47955, S47959, S48204, S48207]
assumes: []
concludes: []
related: [S48208]
proofs: [attacks/auto-S47922-two-sided/README.md, attacks/auto-S47922-two-sided/ENTROPY.md, attacks/auto-S47922-two-sided/COUPLING.md, attacks/auto-S47922-two-sided/SPLIT.md, attacks/auto-S47922-two-sided/MIXTURE.md, attacks/auto-S47922-two-sided/NONZERO.md, attacks/auto-S47922-two-sided/HITS.md, attacks/auto-S47922-two-sided/verify.py, attacks/auto-S47922-two-sided/verify_returns.py, attacks/auto-S47922-two-sided/verify_tilts.py, attacks/auto-S47922-two-sided/verify_entropy.py, attacks/auto-S47922-two-sided/verify_coupling.py, attacks/auto-S47922-two-sided/verify_split.py, attacks/auto-S47922-two-sided/verify_mixture.py, attacks/auto-S47922-two-sided/verify_nonzero.py, attacks/auto-S47922-two-sided/verify_hits.py, attacks/auto-S47922-two-sided/mixture.json]
referees: []
superseded_by:
tags: [T-state, approximate-rank, partial-swap, norm-based, planar-stability]
statement_sha: 614ede4ecb3eb2ca
---

## Statement

Use the matching in [[S48204]] and the label paths in [[S48207]]. In the setting of HITS.md, Sections 1–3, a nonzero block of degree $D$, retained weight $H$ and $j$ marked ones can choose label probabilities after learning $k=\min(K,10)$, where $K$ counts marks that meet a zero block. Impose $p_B\le0.024$ at each such block. If $\sum_B D_Bp_B/N\le0.0014$ on each side, the multiplier on the nonzero word polynomial is bounded above by (4) of HITS.md with the charge (2). If one side violates its average bound, (5) on that side with the threshold raised by $0.22\cdot0.0014$ gives an upper bound using only labels on zero blocks.

## Description

Fix the hit positions before shuffling in the identities of the neighboring zero blocks. The average probability of selection controls the marginal penalty. For classes with a larger average, return to the zero-only labels and count the classes with an exponential weight.

## Evidence

HITS.md, Sections 1–3. The new probabilities are fixed before the second shuffle.

## History

- 2026-12-17 proposed with a proof, awaiting independent review.
