---
id: S3383
aliases: [S3383]
kind: theorem
title: Anchor-difference nullvector classification and degree-2 and degree-4 unit-modulus collapse on deep 4-cells
status: refuted
priority: high
date: 2026-10-26
round: attacks/round32-krypton
uses: [S2341, S2342, S2400, S2620, S2621, S3381, S3761, S3762, S3760, S3861, S3970, S3971, S3987, S4019, S4020, S4156]
assumes: []
concludes: []
related: [S0023, S0045, S0351, S0622, S2107, S2108, S2149, S3103, S0001, S0004, S0041, S4122]
proofs: [attacks/round32-krypton/07-unit-modulus-phantom-immune-downward-cascade.md]
referees: []
superseded_by: S4280
tags: [dicke, deep-4-cell, nullvector-classification, unit-modulus-indicator, degree-collapse, ov4-pruning, round32]
statement_sha: 5add4606746c2bc0
---

## Statement

Let $T = \{l_1, l_2, l_3, l_4\} \in \binom{H_{\mathrm{deep}}}{4}$ be a $\varpi^3$-normalized active deep 4-cell (or 4-element phantom-reduced core $T_{\mathrm{red}}$, [[S3160]]) with $\Omega_T^\circ \ne \emptyset$ and ordered valuations $e_1 \ge e_2 \ge e_3 \ge e_4 \ge 1$, and let $F_*(T, a) = \operatorname{aff}_{\mathbb{F}_2}(\Omega_{T,a}^\circ)$ be any non-empty parity sub-hull anchored at $x_0 \in \Omega_{T,a}^\circ$. Then across the three valuation hierarchies of [[S2683]] and [[S3203]]:
1. **(Hierarchy I — $2+1+1$: $e_1 = e_2 > e_3 > e_4 \ge 1$, so $e_1 \ge 3$ and $e_3 \ge 2$):**
   The valuations $-e_1 < -e_3 < -e_4 \le -1$ are strictly distinct, so for every $q \in \{0, 1\}^3 \setminus \{(0,0,0)\}$, $v_\varpi(\Sigma_T(q)) = \min\{-e_j : q_{1j} = 1\}$. Consequently:
   - **(a) Full-Hull and Quarter-Hull Non-Vanishing of $P_T^{\ne 0}$ on $F_*(T, a)$:** Whenever $e_3 \ne 2$ and $e_4 \ne 2$, $P_T^{\ne 0}|_{F_*(T,a)} \equiv 1$ has degree $0$ across $100\%$ of $F_*(T, a)$; and across all of Hierarchy I (including $e_3 = 2$ or $e_4 = 2$), $|\operatorname{supp}_{F_*(T,a)}(P_T^{\ne 0})| \ge \frac{1}{4}|F_*(T, a)| = 2^{d_*(T,a) - 2}$ ($D_{\mathrm{eff}}^*(T, a) \le 2$).
   - **(b) Nullvector Locking $\hat{q}_{12} = \hat{q}_{13} = 0$ and Universal Degree-$\le 2$ Collapse of $P_T^{\in \mu_4}$:** Every $x \in \operatorname{supp}_{F_*(T,a)}(P_T^{\in R^\times}) \supseteq \Omega_{T,a}^\circ$ satisfies $\hat{q}_{12}(x) = \hat{q}_{13}(x) = 0$ (and $\hat{q}_{14}(x) = 0$ when $e_4 \ge 2$). Thus on every affine subflat $F \subseteq F_*(T, a)$ containing $x_0 \in \Omega_{T,a}^\circ$, either $\hat{q}_{12}|_F \not\equiv 0$ or $\hat{q}_{13}|_F \not\equiv 0$ (Branch A: $\deg \le 2$, $|\operatorname{supp}_F| \ge 2^{\dim F - 2}$ disjoint from $\Omega_{T,a}^\circ$), or $\hat{q}_{12}|_F \equiv \hat{q}_{13}|_F \equiv 0$ (Branch B: $\deg_{\mathbb{F}_2}(P_T^{\in \mu_4}|_F) \le 2$ and $|\operatorname{supp}_F(P_T^{\in \mu_4})| \ge 2^{\dim F - 2}$).
2. **(Hierarchy II — $2+2$: $e_1 = e_2 > e_3 = e_4 \ge 1$):**
   By [[S3381]](1), $\hat{q}_{12}(x) = 0$ on $\operatorname{supp}_{F_*(T,a)}(P_T^{\in R^\times}) \supseteq \Omega_{T,a}^\circ$.
   - **(a) If $e_3 = e_4 = 1$ ($e_1 = e_2 \ge 2$):** Across $100\%$ of $F_*(T, a)$, $P_T^{\in R^\times}|_{F_*(T,a)}(x) = 1 \oplus \hat{q}_{12}(x)$ has degree $\le 2$, and in Branch B ($\hat{q}_{12}|_F \equiv 0$), $P_T^{\in R^\times}|_F \equiv 1$ and $P_T^{\ne 0}|_F \equiv 1$ have degree $0$ (while $\deg_{\mathbb{F}_2}(P_T^{\in \mu_4}|_F) \le 4$).
   - **(b) If $e_3 = e_4 \ge 2$ ($e_1 = e_2 \ge 3$):** Both $\hat{q}_{12}(x) = 0$ and $\hat{q}_{13}(x) \oplus \hat{q}_{14}(x) = 0$ hold on $\operatorname{supp}_{F_*(T,a)}(P_T^{\in R^\times}) \supseteq \Omega_{T,a}^\circ$ (and on $F_*(T, a) \cap (C_T^H \setminus U_{\le T_*})$ when $e_3 \ge 3$). Consequently, on every affine subflat $F \subseteq F_*(T, a)$ containing $x_0 \in \Omega_{T,a}^\circ$, either $\hat{q}_{12}|_F \not\equiv 0$ or $(\hat{q}_{13} \oplus \hat{q}_{14})|_F \not\equiv 0$ (Branch A: $\deg \le 2$, $|\operatorname{supp}_F| \ge 2^{\dim F - 2}$), or $\hat{q}_{12}|_F \equiv 0$ and $\hat{q}_{14}|_F \equiv \hat{q}_{13}|_F$ (Branch B: $\deg_{\mathbb{F}_2}(P_T^{\in \mu_4}|_F) \le 2$ and $|\operatorname{supp}_F(P_T^{\in \mu_4})| \ge 2^{\dim F - 2}$).
3. **(Hierarchy III — $4+0$: $e_1 = e_2 = e_3 = e_4 = e \ge 1$):**
   - **(a) If $e = 1$:** $P_T^{\in R^\times}|_{F_*(T,a)} \equiv 1$ and $P_T^{\ne 0}|_{F_*(T,a)} \equiv 1$ have degree $0$ across $100\%$ of $F_*(T, a)$ (and on $F_*(T)$ at $e_{\mathrm{sh}} = 0$).
   - **(b) If $e \ge 2$:** $\varpi^e \Sigma_T(x) \equiv \hat{q}_{12}(x) \oplus \hat{q}_{13}(x) \oplus \hat{q}_{14}(x) \pmod{\varpi R}$, so $\hat{q}_{12}(x) \oplus \hat{q}_{13}(x) \oplus \hat{q}_{14}(x) = 0$ holds at every $x \in \operatorname{supp}_{F_*(T,a)}(P_T^{\in R^\times}) \supseteq \Omega_{T,a}^\circ$ (and on $F_*(T, a) \cap (C_T^H \setminus U_{\le T_*})$ when $e \ge 3$). Thus on every affine subflat $F \subseteq F_*(T, a)$ containing $x_0 \in \Omega_{T,a}^\circ$, either $(\hat{q}_{12} \oplus \hat{q}_{13} \oplus \hat{q}_{14})|_F \not\equiv 0$ (Branch A: $\deg \le 2$, $|\operatorname{supp}_F| \ge 2^{\dim F - 2}$), or $\hat{q}_{14}|_F \equiv (\hat{q}_{12} \oplus \hat{q}_{13})|_F$ (Branch B: $\deg_{\mathbb{F}_2}(P_T^{\in \mu_4}|_F), \deg_{\mathbb{F}_2}(P_T^{\in R^\times}|_F), \deg_{\mathbb{F}_2}(P_T^{\ne 0}|_F) \le 4$ and $|\operatorname{supp}_F(P_T^{\in \mu_4})| \ge 2^{\dim F - 4}$).
4. **(Unsplit Full-Hull $F_*(T)$ Collapse of $P_T^{\in \mu_4}$):**
   On any affine subflat $F \subseteq F_*(T)$ containing $x_0 \in \Omega_T^\circ$, in Branch B of [[S3203]] ($\Phi_T|_F \equiv 0$), $\deg_{\mathbb{F}_2}(P_T^{\in \mu_4}|_F) \le 6$ (and $\le 5$ when $e_1 = e_2 \ge e_3 + 2$).

## Description

Applies the Universal Anchor-Difference Nullvector Law (`S3380`) and Ultrametric Top-Pair Locking (`S3381`) to all active deep 4-cells across Hierarchies I ($2+1+1$), II ($2+2$), and III ($4+0$). In Hierarchies I and II ($e_3 \ge 2$), locking two independent quadratic combinations ($\hat{q}_{12} = \hat{q}_{13} = 0$ in Hierarchy I; $\hat{q}_{12} = \hat{q}_{13} \oplus \hat{q}_{14} = 0$ in Hierarchy II) collapses the effective degree of $P_T^{\in \mu_4}$ on any subflat $F \subseteq F_*(T, a)$ from $6$ down to $\le 2$ (and in Hierarchy III down to $\le 4$ via $\hat{q}_{12} \oplus \hat{q}_{13} \oplus \hat{q}_{14} = 0$).

## Evidence

Proved in `attacks/round32-krypton/07-unit-modulus-phantom-immune-downward-cascade.md` (Section 4, Theorem 4.1) and verified exhaustively across $3{,}328$ deep 4-cell configurations in `scripts/r32_07_unit_modulus_cascade_verify.py` (Suite 4).

Refuted in round 36: the counterexample is in `attacks/round36-referee/referee-N84.md`, under this card.

## History

- 2026-10-26 created in round 32 (`krypton`) by Agent 07.
- 2026-10-29 round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 07, Agent 07): verdict Minor: hierarchies checked; undefined symbols; (4) "$\le5$" transferred without argument Status unchanged.
- 2026-10-30 attacks/round35-repair/recard-35-report.md: valuation arguments on $\Sigma_T$; no $m\le3$ clause of S2981 used.
- 2026-10-30 attacks/round35-repair/W2-E-report.md: S2980 re-pointed to S3760, S3861; uses edge only, no citation in text.
- 2026-10-30 attacks/round35-repair/W2-J-report.md: the parenthesis needs the deletion identity only, no rank clause is used, and S3164 gives the indicator definition only.
- 2026-10-30 attacks/round35-repair/W2-L-report.md: (3)(a) needs S4019; sealed (4) has no proof against sealed S3203, and means route 46 Thm 4.2(2), which holds with the $\Phi_T$ of S4020.
- 2026-10-30 attacks/round35-repair/W3-C-report.md: S2801 edge dropped; neither the card nor route 07's proof of it cites S2801.
- 2026-10-30 attacks/round35-repair/W3-E-report.md: route 07 never cites S2906; edge dropped, status unchanged.
- 2026-10-30 attacks/round36-referee/Z2-report.md: route 07 of round 32 never cites S2420, and this card has no layer count; edge dropped.
- 2026-10-30 Round 36: S2683 is named only for the hierarchies, which S4019 holds in full; edge dropped; attacks/round36-referee/Z5-report.md.
- 2026-10-30 Conclusions of S2842 unchanged in S4156; attacks/round36-referee/Z8-report.md.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N84.md`): Wrong. Clause 4 fails with the sealed S3203 $\Phi_T$ in type II: an explicit decomposition with $e=(4,4,2,2)$ has $\Phi_T\equiv0$ and degree 6, another with $e=(3,3,1,1)$ degree 7. Clauses 1-3 stand. Clause 4 holds with S4020's
- 2026-10-31 Round 36: clause 4 fails in type II with the sealed S3203 $\Phi_T$ (attacks/round36-referee/referee-N84.md); clauses 1-3 stand; successor S4280, see attacks/round36-referee/Y12-report.md.
