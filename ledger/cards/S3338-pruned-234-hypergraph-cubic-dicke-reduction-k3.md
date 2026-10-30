---
id: S3338
title: Pruned 2-3-4 Hypergraph Cubic Dicke Reduction at k=3
kind: proposition
status: refuted
referees: []
priority: high
tags: [round32, unit-pivot, 234-hypergraph, k3, cubic-dicke, consistency-check]
uses: [S2683, S3335]
related: [S3336, S3337]
proofs: [attacks/round32-krypton/04-unit-pivot-234-hypergraph-forest-collapse-k5-k7.md]
date: 2026-10-26
round: attacks/round32-krypton
statement_sha: a68d834dd073979d
---

## Statement

At $k = 3$ ($e_{\max} = 2$), setting $e_{\mathrm{sh}} = 0$ ($e_{\mathrm{cut}} = 2$) in the Master Pruned Shifted-Cutoff 2–3–4 Hypergraph Layer-Slicing Theorem (`S3335`) yields $H_{\ge e_{\mathrm{sh}}+3} = H_{\ge 3} = \emptyset$, so the deep 2–3–4 hypergraph is vacuous ($\mathcal{V}_{\ge 3} = \emptyset$, $\mathcal{E}_{234} = \emptyset$, $R_{\mathrm{deep}}(0) = 0$) and the 5-overlap pruning condition on $H_{\ge 3}$ holds unconditionally with $T_* = 0$. The reduction immediately invokes the proved $k = 3$ cubic Dicke stabilizer-rank solver (`S2683`), confirming exact boundary consistency of the 2–3–4 hypergraph layer-slicing hierarchy at $k = 3$.

## Evidence

- 2026-10-29 refuted by the coordinator referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 04, Agent 04): "$T_*=0$"; S2683 is not a "cubic Dicke solver"

Refuted in round 35: the counterexample is in `attacks/round35-repair/succ-04-report.md`, under this card.

## History

- 2026-10-29 status set to `refuted` after the round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`): verdict Wrong. A corrected successor card should cite this one under `superseded_by` when written.
- 2026-10-30 attacks/round35-repair/succ-04-report.md: $T_*=0$ false; depends on S3335, no proof and no use except S3339; no successor.
