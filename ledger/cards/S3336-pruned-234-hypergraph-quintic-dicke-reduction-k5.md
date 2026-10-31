---
id: S3336
title: Pruned 2-3-4 Hypergraph Quintic Dicke Reduction at k=5
kind: theorem
status: deprecated
referees: []
priority: high
tags: [round32, unit-pivot, 234-hypergraph, k5, quintic-dicke, stabilizer-rank]
uses: [S2952, S3331, S3335, S3670, S3671, S3932]
related: [S3337, S3338, S4122, S4352, S4354, S3932]
proofs: [attacks/round32-krypton/04-unit-pivot-234-hypergraph-forest-collapse-k5-k7.md]
date: 2026-10-26
round: attacks/round32-krypton
superseded_by: S4352
statement_sha: 2ce9539c18a68e3a
---

## Statement

Let $k = 5$ ($e_{\max} = 4$) and let $\psi \in \mathcal{D}_5(\mathbb{F}_2^n)$ have $L$ active deep pieces across shells $H_{=1}, H_{=2}, H_{=3}, H_{=4}$.

1. **Single-Step Reduction to $e_{\mathrm{cut}} = 2$ ($e_{\mathrm{sh}} = 0$):** Applying `S3335` at $e_{\mathrm{sh}} = 0$ ($e_{\mathrm{cut}} = 2$) with hull threshold $T_*(2) \ge 4$:
   - Every deep 3-cell in $(4, 4, 3)$ and every deep 4-cell in $(4, 4, 4, 3)$ (`Type (3+1)` / `(2+2)` / `(2+1+1)` with $e_4 = 3$) or $(4, 4, 4, 4)$ (`Type (4)`) is collapsed by the 2–3–4 hypergraph forest (`S3330`) and zero-crosstalk rank-1 elimination (`S3325`, `S3329`, `S3331`) to depth $e_{\mathrm{cut}} = 2$.
   - Every boundary 3-cell with $e_3 \in \{1, 2\}$ and boundary 4-cell with $e_4 \in \{1, 2\}$ or $e_{\mathrm{eff}} \in \{1, 2\}$ is eliminated at depth $\le 2$ by `S3325` and `S3329(2)` using at most $O(L^4)$ rank-1 pieces.
   - Provided $\mathrm{Ov}_5(H_{\ge 1}) \cap (\Lambda_5 \setminus U_{\le T_*(2)}) = \emptyset$, the high-hull residual has valuation depth $\le 2$ ($k_{\mathrm{eff}} = 3$, solved by the cubic Dicke bound `S2683`), giving $\chi(\psi) \le \mathrm{poly}(L, n)$ for any family with bounded 5-overlap hull dimension $T_*(2) = O(1)$.
2. **Two-Stage Shifted-Cutoff Reduction ($e_{\mathrm{cut}} = 3 \to e_{\mathrm{cut}} = 2$):** Alternatively, applying `S3335` first at $e_{\mathrm{sh}} = 1$ ($e_{\mathrm{cut}} = 3$, where $H_{\ge 4} = H_{=4}$ contains only Type $(4)$ 4-cells and boundary $(4, 4, 3)$ / $(4, 4, 4, 3)$ cells) under $\mathrm{Ov}_5(H_{\ge 2}) \cap (\Lambda_5 \setminus U_{\le T_*(3)}) = \emptyset$ reduces depth $4 \to 3$, and a second application at $e_{\mathrm{sh}} = 0$ ($e_{\mathrm{cut}} = 2$) reduces depth $3 \to 2$.

## History

- 2026-10-29 status set to `stated` (proof withdrawn) after the round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 04, Agent 04): verdict Unverifiable: "Type (3+1)" cells impossible; route Thm 5.2(2) breaches S3080's degree condition
- 2026-10-30 attacks/round35-repair/succ-04-report.md: stays stated; Type (3+1) cells empty, rests on S3335.
- 2026-10-30 attacks/round35-repair/W2-H-report.md mapping: S3091 to S3932.
- 2026-10-30 Round 36: the Statement names S2683 a cubic Dicke bound, which no clause of it is; edge dropped, status stays stated; attacks/round36-referee/Z5-report.md.
- 2026-10-31 attacks/round38-prove/P04-report.md: Type (3+1) cells empty, depth 4 is a Hadamard depth, no cubic solver, second step has no hypothesis; true core S4352, second step S4354, two-level form S3932.
- 2026-10-31 Referee `attacks/round38-prove/referee-Q08.md` confirmed the rejection of the sealed text.
