---
id: S3326
title: Cross-Branch Remainder Locking at Valuation Gap Delta Equal to 1 for Type 2+1+1 4-Cells
kind: lemma
status: deprecated
referees: []
priority: high
tags: [round32, unit-pivot, 4-cell, type-2plus1plus1, cross-branch-locking]
uses: [S3320, S3324, S3325, S3927]
related: [S3330, S3331]
proofs: [attacks/round32-krypton/04-unit-pivot-234-hypergraph-forest-collapse-k5-k7.md]
date: 2026-10-26
round: attacks/round32-krypton
superseded_by: S3674
statement_sha: f0b0f1cd42c83357
---

## Statement

Let $T = \{l_1, l_2, l_3, l_4\}$ be a Type $(2+1+1)$ deep 4-cell that is realized on both the primary and secondary Stage-2 branches $b = (b_1, 1)$ and $b' = (b_1, 2)$ for the same Stage-1 branch $b_1$, which requires $e_4 = e_3 - 1$ and $\eta_{b'} = i\eta_b$ (`S3320`). If the downward terminal pivot $d_{l_4}$ is locked to the primary branch $b = (b_1, 1)$ so that $\Delta_{T,b}(x) \equiv 0$ on $\Omega_{T,b}^\circ$, then on the secondary branch slice $\Omega_{T,b'}^\circ$ the residual shift sum satisfies the exact closed-form identity
$$
\Delta_{T,b'}(x) = \Bigl(\bigl(1 - \overline{\zeta_{34}(b')}\zeta_{34}(b)\bigr) d_{l_4} - \overline{\zeta_{34}(b')}(1 + i)\overline{\eta_b}(d_{l_1} + \zeta_{b_1} d_{l_2})\Bigr)\tau_{l_4}(x) \in \varpi^{-e_{\mathrm{sh}}} R \cdot \tau_{l_4}(x),
$$
and is eliminated with zero crosstalk by a single rank-1 piece $g_{T,b'}(x)$ of depth $\le e_{\mathrm{sh}}$ via `S3325`. Similarly, when $e_1 - e_3 = 1$ and a secondary Stage-1 branch $b'' = (2, b_2)$ is also realized, its residual $\Delta_{T,b''}(x)$ is locked in $\varpi^{-e_{\mathrm{sh}}} R \cdot \tau_{l_4}(x)$ and eliminated by a single rank-1 piece $g_{T,b''}(x)$ via `S3325`.

## History

- 2026-10-29 status set to `stated` (proof withdrawn) after the round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 04, Agent 04): verdict Gap: identity trivial under its hypothesis; $b''$ clause unproved; route Lemma 1.3 has a sign error
- 2026-10-30 attacks/round35-repair/succ-04-report.md: hypothesis $\eta_{b'}=i\eta_b$ contradicts S3661, so the card is vacuous; S3674 is the sign-corrected Lemma 1.3.
- 2026-10-30 attacks/round35-repair/W2-H-report.md mapping: S3088 to S3927.
