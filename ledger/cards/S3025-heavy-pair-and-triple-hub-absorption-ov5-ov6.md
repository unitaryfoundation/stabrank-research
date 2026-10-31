---
id: S3025
aliases: [S3025]
kind: theorem
title: Heavy pair hub (A12 to Ov5) and heavy triple hub (A123 to Ov6) absorption eliminating 3-cells and 4-cells
status: deprecated
priority: high
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S0047, S0421, S0425, S2240, S2342, S2343, S2620, S2880, S3020, S3024, S3881, S3882, S3797, S3880, S4040, S3870, S4119, S4220]
assumes: []
concludes: []
related: [S0023, S0045, S0351, S0622, S2149, S2346, S2803, S2805, S4320, S4321, S4322, S4325]
proofs: [attacks/round31-argon/37-hub-absorption-tree-ov3-ov4.md]
referees: [attacks/round32-krypton/17-referee-coordinator-review.md]
tags: [dicke, pair-hub, triple-hub, ov3-to-ov5, ov3-to-ov6, leader-pair, round31]
superseded_by: S4320
statement_sha: 895bae56dea189a4
---

## Statement

Fix $e_{\mathrm{sh}} \ge 0$ and $T_* = a_N - 1 + \lceil\frac{k}{2}(e_{\mathrm{sh}} + 5)\rceil$. Let $F \subseteq \mathbb{F}_2^n$ be an intersection flat of dimension $d = \dim F > T_*$ that is **hub-regular** at threshold $T_*$, meaning either (i) $g_{\mathrm{full}, F}^H \equiv 0$ on $F$ ([[S3021]]), or (ii) $g_{\mathrm{full}, F}^{\mathrm{deep}}(x) \in \varpi^{-e_{\mathrm{sh}}} R$ for all $x \in F$ and $d$ satisfies [[S3023]](2) or [[S3024]](2). Then:
1. **(Heavy Pair Hub Absorption $A_{12} \to \operatorname{Ov}_5(H_{\mathrm{deep}})$):** If $F = A_{12} = A_{l_1} \cap A_{l_2}$ for $\{l_1, l_2\} \in \binom{H_{\mathrm{deep}}}{2}$ ($s_{\mathrm{deep}} := |F_{\mathrm{full}}^{\mathrm{deep}}(A_{12})| \ge 2$, where $d \ge T_* + 1$ always suffices in both (i) and (ii) when $s_{\mathrm{deep}} = 2$), then every ambient 3-cell $C_{F_{\mathrm{full}}^{\mathrm{deep}}(A_{12}) \sqcup \{l_3\}}^{\mathrm{deep}} \setminus U_{\le T_*}(A_{12})$ ($l_3 \in F_{\mathrm{prop}}^{\mathrm{deep}}(A_{12})$) is identically empty, every ambient 4-cell $C_{F_{\mathrm{full}}^{\mathrm{deep}}(A_{12}) \sqcup \{l_3, l_4\}}^{\mathrm{deep}} \setminus U_{\le T_*}(A_{12})$ ($l_3, l_4 \in F_{\mathrm{prop}}^{\mathrm{deep}}(A_{12})$) is absorbed onto $\{A_{l_3} \cap A_{12}, A_{l_4} \cap A_{12}\}$ by spanning-tree pair exchange on $A_{12}$, and
   $$|A_{12} \cap \Lambda_k| \le |L(A_{12})| \cdot D_k(T_*) + h_{\Delta_3(F_{\mathrm{prop}}^{\mathrm{deep}}(A_{12}))}(k) \le (M - 2) D_k(T_*) + h_{\Delta_3(F_{\mathrm{prop}}^{\mathrm{deep}}(A_{12}))}(k),$$
   where $\Delta_3(F_{\mathrm{prop}}^{\mathrm{deep}}(A_{12})) \subseteq (A_{12} \cap \operatorname{Ov}_{s_{\mathrm{deep}}+3}(H_{\mathrm{deep}})) \setminus U_{\le T_*}(A_{12}) \subseteq (A_{12} \cap \operatorname{Ov}_5(H_{\mathrm{deep}})) \setminus U_{\le T_*}(A_{12})$.
2. **(Heavy Triple Hub Absorption $A_{123} \to \operatorname{Ov}_6(H_{\mathrm{deep}})$):** If $F = A_{123} = A_{l_1} \cap A_{l_2} \cap A_{l_3}$ for $\{l_1, l_2, l_3\} \in \binom{H_{\mathrm{deep}}}{3}$ ($s_{\mathrm{deep}} := |F_{\mathrm{full}}^{\mathrm{deep}}(A_{123})| \ge 3$, where $d \ge T_* + 1$ suffices in (i) and $d \ge T_* + 3$ suffices in (ii) when $s_{\mathrm{deep}} = 3$), then every ambient 3-cell, 4-cell, and 5-cell of the form $C_{F_{\mathrm{full}}^{\mathrm{deep}}(A_{123}) \sqcup J}^{\mathrm{deep}} \setminus U_{\le T_*}(A_{123})$ ($J \subseteq F_{\mathrm{prop}}^{\mathrm{deep}}(A_{123})$, $|J| \in \{0, 1, 2\}$) is eliminated on $A_{123}$, and
   $$|A_{123} \cap \Lambda_k| \le |L(A_{123})| \cdot D_k(T_*) + h_{\Delta_3(F_{\mathrm{prop}}^{\mathrm{deep}}(A_{123}))}(k) \le (M - 3) D_k(T_*) + h_{\Delta_3(F_{\mathrm{prop}}^{\mathrm{deep}}(A_{123}))}(k),$$
   where $\Delta_3(F_{\mathrm{prop}}^{\mathrm{deep}}(A_{123})) \subseteq (A_{123} \cap \operatorname{Ov}_{s_{\mathrm{deep}}+3}(H_{\mathrm{deep}})) \setminus U_{\le T_*}(A_{123}) \subseteq (A_{123} \cap \operatorname{Ov}_6(H_{\mathrm{deep}})) \setminus U_{\le T_*}(A_{123})$.
3. **(Closure Dichotomy for High-Dimension Leader Pairs in [[S2803]] / [[S2805]]):** For any leader pair $\{l_1, l_2\} \in \mathcal{P}_{\mathrm{lead}}$ with $\dim A_{12} > d_2^* := T_* + 3 + \lceil\log_2 M\rceil + 2$: either (a) $A_{12}$ is a hub-regular pair hub and part (1) absorbs all 3-cells and 4-cells on $A_{12}$ at linear cost $\le M D_k(T_*)$ up to $\operatorname{Ov}_5(H_{\mathrm{deep}})$, or (b) there exists $l'_3 \in F_{\mathrm{prop}}^{\mathrm{deep}}(A_{12})$ such that $A_{123'} = A_{12} \cap A_{l'_3}$ has $\mathrm{codim}_{A_{12}}(A_{123'}) \le 3 + \lceil\log_2 M\rceil + 1$ and $|F_{\mathrm{full}}^{\mathrm{deep}}(A_{123'})| \ge 3$.

## Description

Demonstrates that absorbing a single heavy pair hub $F = A_{12}$ eliminates **both** all 3-cells $\{l_1, l_2, l_3\}$ (1-cells of $F_{\mathrm{prop}}^{\mathrm{deep}}(A_{12})$) **and** all 4-cells $\{l_1, l_2, l_3, l_4\}$ (2-cells of $F_{\mathrm{prop}}^{\mathrm{deep}}(A_{12})$, absorbed by spanning-tree pair exchange on $A_{12}$) at linear cost $|L(A_{12})| D_k(T_*) \le M D_k(T_*)$, jumping directly from $\operatorname{Ov}_2$ to $\operatorname{Ov}_5(H_{\mathrm{deep}})$ on $A_{12}$. Likewise, absorbing a heavy triple hub $A_{123}$ eliminates all 3-cells, 4-cells, and 5-cells on $A_{123}$ and jumps directly to $\operatorname{Ov}_6(H_{\mathrm{deep}})$.

## Evidence

Proved in `attacks/round31-argon/37-hub-absorption-tree-ov3-ov4.md` Section 4.2 (Theorem 4.1).

## History

- 2026-10-22 created in round 31 wave 3 by Agent 37.
- 2026-10-29 the round-32 promotion to `refereed` by `attacks/round32-krypton/15-referee-wave3-and-round32-audit.md` was reverted and that file removed from `proofs`: the audit names this card at most in a range or a one-line summary (coordinator review `attacks/round32-krypton/17-referee-coordinator-review.md`, section 2). Status restored to `proved`.
- 2026-10-29 refereed Correct by the independent check in the round-32 review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 2): route 37 Theorem 4.1 matches the card; cell count and the part (3) dichotomy verified; substance rests on S3021, S3023, S2880.
- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-X2.md`): Gap. Hub-regular admits S3023(2b) and the $k=2$ thresholds, where no slicing proof exists. $\rho\le8$ blocks the all-character example; no counterexample found. (3) needs a repair at $s_{\mathrm{deep}}=3$,
- 2026-10-30 attacks/round35-repair/W2-A-report.md: goes through S3021, S3023, S3024; W2-F demotes it for S3023(2b).
- 2026-10-30 attacks/round35-repair/W2-F-report.md: demoted; hub-regular admits S3023(2b), missing step is slicing at the (2b) threshold; S3885 holds the proved regimes but is not a full successor.
- 2026-10-30 attacks/round35-repair/W3-B-report.md: notation and the bad-locus inclusion and degree only; stays stated for the (2b) and $k=2$ regimes (X2).
- 2026-10-30 attacks/round35-repair/W3-C-report.md: both only name $\mathcal P_{\mathrm{lead}}$; read as leader pairs of S3870 with $\mathcal T_3\ne\emptyset$; clause 3 uses neither inequality (X2). Stays stated.
- 2026-10-30 attacks/round36-referee/Z4-report.md: regime (i) uses the phantom-hub clauses of S3021, which stand in S4119.
- 2026-10-30 Route 37 Theorem 4.1 never cites it; closure comes through S3881, S3882, S4119; attacks/round36-referee/Y1-report.md.
- 2026-10-31 Edge S0183 re-pointed to S4220: rank 3 hubs use depth at most 2 on rays of codimension at most 2; status unchanged; see attacks/round36-referee/Y6-report.md.
- 2026-10-31 attacks/round38-prove/P01-report.md: hub-regular read as the hypothesis of S3024(2) is false (X2 E', $66\le0$); read as thresholds it admits unproved S3023(2b). S4320, S4321 hold cells and dichotomy; S3885 the inequality.
- 2026-10-31 Referee `attacks/round38-prove/referee-Q01.md` confirmed the rejection of the sealed text.
