---
id: S3541
kind: theorem
title: "Unified Wave 3 deep 4-cell extinction, degree-6 polynomial collapse, and punctured 4-cell dichotomy"
status: deprecated
priority: high
created: 2026-10-26
date: 2026-10-26
round: attacks/round32-krypton
uses: [S2342, S2620, S2643, S2880, S2940, S2941, S2943, S2944, S2945, S2946, S2950, S2951, S2952, S2953, S2954, S2955, S2956, S2960, S2961, S2962, S2963, S2980, S2982, S2985, S3020, S3021, S3022, S3024, S3025, S3840]
assumes: []
concludes: []
related: [S0023, S0045, S0351, S0622, S2149, S0001, S0004, S2404, S3203]
proofs: [attacks/round32-krypton/15-referee-wave3-and-round32-audit.md]
referees: []
tags: [Dicke, deep-4cells, degree-6-collapse, punctured-4cells, carry-cutoff, referee-synthesis]
superseded_by: S4122
statement_sha: a147c8e41cfa9ba9
---

## Statement

Under the hypotheses of [[S3540]], every point $x \in \Delta_4(H_{\mathrm{deep}}^{\mathrm{pruned}}) := (\operatorname{Ov}_4(H_{\mathrm{deep}}^{\mathrm{pruned}}) \setminus \operatorname{Ov}_5(H_{\mathrm{deep}}^{\mathrm{pruned}})) \setminus U_{\le T_*}$ lies in a unique active deep 4-cell $C_Q^{\mathrm{deep}} \setminus U_{\le T_*}$ for a quadruple $Q = \{l_1, l_2, l_3, l_4\} \in \binom{H_{\mathrm{deep}}^{\mathrm{pruned}}}{4}$ ($e_1 \ge e_2 \ge e_3 \ge e_4 \ge 5$) that satisfies all five of the following structural constraints:

1. **(Complete Valuation Classification into Types $2+2$, $2+1+1$, and $4+0$, `S2940`–`S2945`, `S2950`, `S2954`, `S2980`–`S2985`):**
   Every odd-leader quadruple ($e_1 > e_2$), every $3+1$ quadruple ($e_1 = e_2 = e_3 > e_4$), every shallow-follower quadruple ($e_4 \le 4$), every Regime-A leader-gap quadruple ($e_1 = e_2 \ge e_3 + 3$), every $2+2$ quadruple with $e_1 - e_3 \ge 3$, every $2+1+1$ quadruple outside $(e_1 - e_3, e_3 - e_4) \in \{(1, 1), (1, 2), (2, 1), (2, 2)\}$, and every coherent leader-pair quadruple ($c_{l_1} \equiv c_{l_2} \pmod{\varpi^0}$ with $\tau_{l_2}|_{A_Q} \equiv -\tau_{l_1}|_{A_Q}$) is $100\%$ eliminated from $\Delta_4(H_{\mathrm{deep}}^{\mathrm{pruned}})$.
2. **(Universal Degree-6 Polynomial Collapse on All Surviving 4-Cells, `S2951`–`S2956`):**
   On every surviving Type I ($2+2$), Type II ($2+1+1$), or Type III ($4+0$) quadruple $Q$, the active 4-cell $C_Q^{\mathrm{deep}} \setminus U_{\le T_*}$ is carved out inside $A_Q$ by an $\mathbb{F}_2$-polynomial of degree at most $6$, lowering the Chevalley--Warning / carry-cutoff threshold from $T_*(4) = a_N + \lceil 9k/2 \rceil - 1$ to $T_*^{\mathrm{coll}}(4) = a_N + \lceil 5k/2 \rceil - 1 = T_*$.
3. **(Exact Carry-Cutoff and Phase-Atom Collapse on Unpunctured 4-Flats, `S2960`–`S2963`):**
   Every unpunctured 4-flat $A_Q$ ($C_Q^{\mathrm{deep}} = A_Q \cap \Lambda_k$) with $\dim A_Q \ge T_* + 1$ has $C_Q^{\mathrm{deep}} = \emptyset$, and on any unpunctured phase atom $A_Q(\boldsymbol{\eta})$ with $\dim A_Q(\boldsymbol{\eta}) \ge a_N + k$ all $16$ phase signatures have vanishing $\Lambda_k$-residue mod $2$.
4. **(Punctured 4-Cell Dichotomy, Half-Space Certificate, and 8-Way Subflat Tower Collapse, `S3020`–`S3029`):**
   On every active deep 4-cell $C_Q^{\mathrm{deep}} \setminus U_{\le T_*}$ with $\dim A_Q \ge T_* + 1$, at least one deep puncture $P_m = A_Q \cap A_m$ ($m \in H_{\mathrm{deep}}^{\mathrm{pruned}} \setminus Q$) has $\dim P_m \ge \dim A_Q - (T_* + 1)$. Moreover, no single affine subflat $W \subsetneq A_Q$ can cover the outside-layer non-zero locus of $\Phi_Q$ once $\dim A_Q \ge T_* + 2$, and the iterative 8-way subflat cover tower collapses every surviving deep 4-cell to an affine flat inside $\operatorname{Ov}_{\le 8}(H_{\mathrm{deep}}^{\mathrm{pruned}})$ of dimension at most $T_* + 7$.

## Proof

Combine `S2940`–`S2946`, `S2950`, `S2954`, and `S2980`–`S2985` for (1); `S2951`–`S2956` for (2); `S2960`–`S2963` for (3); and `S3020`–`S3029` for (4). $\blacksquare$

## History

- 2026-10-29 status set to `stated` (proof withdrawn) after the round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 15, Agent 15): verdict Unverifiable: sealed Statements are not the file's Theorems 4.1-4.9; cited ranges are on unrelated topics (route numbers permuted)
- 2026-10-30 attacks/round35-repair/succ-13-15-report.md: no proof of the sealed text; clauses map to existing cards; threshold drop to $T_*$ and all of clause (4) have no card.
- 2026-10-30 attacks/round35-repair/recard-35-report.md: range citation only, 4-cells are not in Theorem 2.1; edge deleted, no successor.
- 2026-10-30 attacks/round35-repair/W2-D-report.md open items: S2942 re-pointed to S3840.
- 2026-10-30 attacks/round35-repair/W2-E-report.md: S2984 entry dropped; card already stated, range citation about 4-cells.
- 2026-10-30 attacks/round35-repair/W2-F-report.md: S3023, S3026-S3029 entries dropped; range citation only, clause 4 is on 4-cells, not in S3020-S3029; stays stated.
