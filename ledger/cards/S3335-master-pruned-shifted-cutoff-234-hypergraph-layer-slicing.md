---
id: S3335
title: Master Pruned Shifted-Cutoff 2-3-4 Hypergraph Layer-Slicing Theorem
kind: theorem
status: deprecated
referees: []
priority: high
tags: [round32, unit-pivot, 234-hypergraph, layer-slicing, shifted-cutoff, stabilizer-rank]
uses: [S2952, S3331, S3670, S3671, S3672, S3931]
related: [S3336, S3337, S3338, S4122, S4342, S4343, S4350, S4351]
proofs: [attacks/round32-krypton/04-unit-pivot-234-hypergraph-forest-collapse-k5-k7.md]
date: 2026-10-26
round: attacks/round32-krypton
superseded_by: S4351
statement_sha: 09e2cdc0ae3dc499
---

## Statement

Let $k \ge 3$ and let $\psi \in \mathcal{D}_k(\mathbb{F}_2^n)$ be a Dicke-hierarchy state with 2-adic valuation shells $H_{=e}$ ($1 \le e \le k - 1$). Fix an integer cutoff $e_{\mathrm{cut}} \in \{2, \dots, k - 1\}$, set $e_{\mathrm{sh}} := e_{\mathrm{cut}} - 2 \ge 0$, and fix a hull-dimension threshold $T_* \ge 3$ such that the **5-Overlap Pruning Condition** holds:
$$
\mathrm{Ov}_5\bigl(H_{\ge e_{\mathrm{sh}}+1}\bigr) \cap \bigl(\Lambda_k \setminus U_{\le T_*}\bigr) = \emptyset,
$$
meaning every 5-tuple $S \subset H_{\ge e_{\mathrm{sh}}+1}$ with $\bigcap_{l \in S} H_l \cap \Lambda_k \ne \emptyset$ has joint hull dimension $\dim W_S \le T_*$. Then on the high-hull complement $\mathbb{F}_2^n \setminus U_{\le T_*}$:

1. **Exact Reduction to Depth $e_{\mathrm{cut}} = e_{\mathrm{sh}} + 2$:** By the 2–3–4 hypergraph forest collapse (`S3330`) and telescoping rank-1 zero-crosstalk elimination (`S3331`), subtracting at most
   $$
   R_{\mathrm{deep}}(e_{\mathrm{sh}}) = |H_{\ge e_{\mathrm{sh}}+3}| + |\mathcal{R}_2^{\mathrm{hi}}| + |\mathcal{R}_3^{\mathrm{hi}}| + |\mathcal{R}_4^{\mathrm{hi}}, \text{pieces}|
   $$
   rank-1 quadratic exponential pieces of valuation depth $\le e_{\mathrm{cut}}$ eliminates all deep shells $e \ge e_{\mathrm{cut}} + 1$ across all 1-cells, 2-cells, 3-cells, and 4-cells of all types (`Type (2+1+1)`, `Type (2+2)`, `Type (4)`), reducing the congruence on $\Lambda_k \setminus U_{\le T_*}$ to an effective hierarchy state of level $k_{\mathrm{eff}} = e_{\mathrm{cut}} + 1$ (valuation depth $\le e_{\mathrm{cut}}$).
2. **Global Stabilizer Rank Bound via Iterated Slicing (`S2952`, `the prior result`):** Combining the high-hull deep subtraction with recursive hyperplane restriction on the low-hull union $U_{\le T_*}$ (`the prior result`) and the shallow Dicke solver at depth $e_{\mathrm{cut}}$ (`S2683`) yields a polynomial-in-$L$ stabilizer rank decomposition whenever $T_*(e_{\mathrm{cut}}) = O_k(1)$ is bounded independently of $n$.

## History

- 2026-10-29 status set to `stated` (proof withdrawn) after the round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 04, Agent 04): verdict Unverifiable: placeholder "the prior result"; $e_{\mathrm{sh}}:=e_{\mathrm{cut}}-2$ contradicts route and S3080
- 2026-10-30 attacks/round35-repair/succ-04-report.md: stays stated; placeholder the prior result, wrong $e_{\mathrm{sh}}$, needs S3331.
- 2026-10-30 attacks/round35-repair/W2-H-report.md mapping: S3090 to S3931.
- 2026-10-30 Round 36: the Statement names S2683 a Dicke solver, which no clause of it is; edge dropped, status stays stated; attacks/round36-referee/Z5-report.md.
- 2026-10-31 attacks/round38-prove/P04-report.md: undefined objects, placeholder, hull threshold, on-layer hypothesis, depth fails at Hadamard atoms; clause 1 is S4342, S4343, S4350; clause 2 is the lower bound S4351.
- 2026-10-31 Referee `attacks/round38-prove/referee-Q07.md` confirmed the rejection of the sealed text.
