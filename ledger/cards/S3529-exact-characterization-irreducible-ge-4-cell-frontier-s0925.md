---
id: S3529
slug: exact-characterization-irreducible-non-phantom-ge-4-cell-frontier-s0925
kind: theorem
status: refuted
referees: []
round: 32
agent: 14-loopy-poset-01-depth-s0925-and-lifts-s1322
tags: ["01-depth", "4-cell", "frontier", "S0925", "non-phantom"]
uses: [S3520, S3523, S3524, S3528]
title: Exact characterization of the irreducible non-phantom >=4-cell frontier for S0925
proofs: [attacks/round32-krypton/14-loopy-poset-01-depth-s0925-and-lifts-s1322.md]
related: [S0925]
statement_sha: 03244a3d7fe4362f
---

# S3529: Exact characterization of the irreducible non-phantom >=4-cell frontier for S0925

## Statement
By Theorems `S3520`–`S3528`, the Loopy Poset $0/1$ Depth Conjecture (`S0925`: $e^{\min}(V, t) = O(\log M)$ for all $t \in V \cap \{0,1\}^{2^n}$) holds with $e^{\min}(V, t) \le 2\log_2 M + 2$ across all phantom-collapsible hypergraphs (`S3525`), which includes all $(1,2,3)$-cells, all Type $(1+3)$ and Type $(3+1)$ 4-cells (impossible by `S3523`), all Type $(2+1+1)$ 4-cells ($\delta_{13} \in \{1,2\}$ and $\delta_{13} \ge 3$), all Type $(2+2)$ 4-cells with $\delta \ge 2$ (`S3523`), and all $m$-cells whose top ties resolve via local phantom pairs (`S3524`).

Consequently, the **exact remaining open frontier for `S0925`** consists strictly of stabilizer configurations containing irreducible non-phantom cells of two types at shells $e > 2$:
1. **Non-Phantom Flat Even Cells ($2k$-cells, $k \ge 2$, e.g., Type $(4)$ with $e_1=e_2=e_3=e_4=e$):** $2k \ge 4$ pieces at the same valuation $e > 2$ whose leading units cancel modulo $\varpi R$ via pairwise opposite units $\eta_1 + \eta_2 + \eta_3 + \eta_4 \equiv 0 \pmod{\varpi R}$ without forming constant local phantom pairs on $W_T$ (e.g., when $\tilde{s}_{l_1}/\tilde{s}_{l_2}$ and $\tilde{s}_{l_3}/\tilde{s}_{l_4}$ flip sign across a common hyperplane $H \subset W_T$).
2. **Short-Step Type $(2+2)$ Cells with $\delta = 1$ ($e_1 = e_2 = e > e_3 = e_4 = e - 1$):** Here the step size is already bounded by $\delta = 1 \le 2$, and the only open question is whether a network of 2-to-2 $\delta=1$ transitions can avoid the $2^L$ piece-doubling of 2-to-1 transitions without triggering a rank deficit or unit-pivot shift.

## Source
- `attacks/round32-krypton/14-loopy-poset-01-depth-s0925-and-lifts-s1322.md`, Remark 1.8.

## Evidence

- 2026-10-29 refuted by the coordinator referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 14, Agent 14): drops S3528's lineage hypothesis and S0925's rank attainment; two-strand chain 0/1 vectors (S0924) refute it; route table says "Open"

Refuted in round 35: the counterexample is in `attacks/round35-repair/succ-14-report.md`, under this card.

## History

- 2026-10-29 status set to `refuted` after the round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`): verdict Wrong. A corrected successor card should cite this one under `superseded_by` when written.
- 2026-10-30 attacks/round35-repair/succ-14-report.md: no successor, the true part is empty and the frontier claim has no proof; counterexample is $t_L$ of S0663 at $L=5$, not S0924 alone.
