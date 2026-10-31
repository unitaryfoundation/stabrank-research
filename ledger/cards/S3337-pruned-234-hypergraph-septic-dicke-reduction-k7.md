---
id: S3337
title: Pruned 2-3-4 Hypergraph Septic Dicke Reduction at k=7
kind: theorem
status: deprecated
referees: []
priority: high
tags: [round32, unit-pivot, 234-hypergraph, k7, septic-dicke, stabilizer-rank]
uses: [S2952, S3331, S3332, S3335, S3336, S3670, S3671]
related: [S3338, S4122, S4353, S4354, S4355, S4345, S4346]
proofs: [attacks/round32-krypton/04-unit-pivot-234-hypergraph-forest-collapse-k5-k7.md]
date: 2026-10-26
round: attacks/round32-krypton
superseded_by: S4353
statement_sha: 0089e5fdf2a698c9
---

## Statement

Let $k = 7$ ($e_{\max} = 6$) and let $\psi \in \mathcal{D}_7(\mathbb{F}_2^n)$ have $L$ active deep pieces across shells $H_{=1}, \dots, H_{=6}$.

1. **Two-Jump Shifted-Cutoff Cascade ($e_{\mathrm{cut}} = 6 \xrightarrow{e_{\mathrm{sh}}=2} 4 \xrightarrow{e_{\mathrm{sh}}=0} 2$):**
   - **Jump 1 ($e_{\mathrm{sh}} = 2, e_{\mathrm{cut}} = 4$):** Under the 5-Overlap Pruning Condition $\mathrm{Ov}_5(H_{\ge 3}) \cap (\Lambda_7 \setminus U_{\le T_*(4)}) = \emptyset$, the 2–3–4 hypergraph forest on shells $H_{=6} \sqcup H_{=5}$ (`S3330`) and rank-1 zero-crosstalk elimination (`S3331` at $e_{\mathrm{sh}} = 2$) eliminate all 1-, 2-, 3-, and 4-cells in shells $\{5, 6\}$ (including Type $(2+1+1)$ 4-cells in $(6, 6, 5, 4)$ and $(6, 6, 5, 3)$, Type $(2+2)$ 4-cells in $(6, 6, 5, 5)$ and $(6, 6, 4, 4)$, and Type $(4)$ 4-cells in $(6, 6, 6, 6)$ and $(5, 5, 5, 5)$), reducing the valuation depth on $\Lambda_7 \setminus U_{\le T_*(4)}$ from $6$ to $e_{\mathrm{cut}} = 4$ ($k_{\mathrm{eff}} = 5$).
   - **Jump 2 ($e_{\mathrm{sh}} = 0, e_{\mathrm{cut}} = 2$):** Applying the quintic reduction `S3336` at $e_{\mathrm{sh}} = 0$ under $\mathrm{Ov}_5(H_{\ge 1}) \cap (\Lambda_5^{\mathrm{eff}} \setminus U_{\le T_*(2)}) = \emptyset$ reduces the valuation depth from $4$ to $2$ ($k_{\mathrm{eff}} = 3$), which is solved by `S2683`.
2. **Direct Single-Jump Collapse ($e_{\mathrm{sh}} = 0, e_{\mathrm{cut}} = 2$):** Alternatively, applying `S3335` directly at $e_{\mathrm{sh}} = 0$ across all four deep shells $H_{=6} \sqcup H_{=5} \sqcup H_{=4} \sqcup H_{=3}$ collapses the entire 4-shell 2–3–4 hypergraph $\mathcal{H}_{234}$ in one step whenever $\mathrm{Ov}_5(H_{\ge 1}) \cap (\Lambda_7 \setminus U_{\le T_*(2)}) = \emptyset$.
3. **6-Cell Cascade Extension:** If 5-overlap is relaxed to $\mathrm{Ov}_7(H_{\ge e_{\mathrm{sh}}+1}) \cap (\Lambda_7 \setminus U_{\le T_*}) = \emptyset$, all tiered 6-cells of Cascade Type A/B (`S3332`) also collapse via $\mu_4$ unit pivots.

## History

- 2026-10-29 status set to `stated` (proof withdrawn) after the round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 04, Agent 04): verdict Unverifiable: two-jump cascade not route Thm 5.3
- 2026-10-30 attacks/round35-repair/succ-04-report.md: stays stated; two-jump cascade is not route Thm 5.3, rests on S3335, S3336.
- 2026-10-30 Round 36: the Statement names S2683 a solver at depth 2, which no clause of it is; edge dropped, status stays stated; attacks/round36-referee/Z5-report.md.
- 2026-10-31 attacks/round38-prove/P04-report.md: Jump 2 applies a $k=5$ card to a $k=7$ web, listed Type (4) cells sit at Hadamard depths, no level 5, 6 web; true core S4353, S4354, S4355.
- 2026-10-31 Referee `attacks/round38-prove/referee-Q07.md` confirmed the rejection of the sealed text.
