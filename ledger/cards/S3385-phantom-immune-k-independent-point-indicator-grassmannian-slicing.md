---
id: S3385
aliases: [S3385]
kind: theorem
title: Phantom-immune k-independent point-indicator Grassmannian slicing on singleton-pinned hull and parity subflats
status: deprecated
priority: high
date: 2026-10-26
round: attacks/round32-krypton
uses: [S2761, S2821, S3381, S3382, S3700, S3701, S3702, S3970, S3971, S3972, S3981, S3987, S4012, S4015, S4017, S4020, S4280]
assumes: []
concludes: []
related: [S0023, S0045, S0351, S0622, S2107, S2108, S2149, S3103, S4361, S4362]
proofs: [attacks/round32-krypton/07-unit-modulus-phantom-immune-downward-cascade.md]
referees: []
superseded_by: S4361
tags: [dicke, weight-k, round32, krypton, unit-modulus-indicator, phantom-immunity, point-indicator, grassmannian-slicing, singleton-pinned, k-independent-threshold, kraft-inequality]
statement_sha: 7a3bb0f0aa839854
---

## Statement

Let $T \subseteq H$ be an active cell with phantom-reduced core $T_{\mathrm{red}}$ ([[S3160]], $m := |T_{\mathrm{red}}| \ge 1$) and non-empty parity stratum $\Omega_{T,a}^\circ \subseteq \Omega_T^\circ$, fix an anchor $x_0 \in \Omega_{T,a}^\circ$, and let $E \subseteq F_*(T, a)$ (or $E \subseteq F_*(T)$) be **any** affine subflat containing $x_0$ that is singleton-pinned at $x_0$:
$$E \cap \Lambda_k = \{x_0\}$$
— in particular, the upward parity-hull-pinned subflat $E_{*,a}^{(0)}(x_0) := F_*(T, a) \cap E^{(0)}(x_0)$ of dimension $\dim E_{*,a}^{(0)}(x_0) \ge d_*(T, a) - (k - r_1(F_*(T, a)))$ ([[S2761]], [[S2821]]), the upward hull-pinned subflat $E_*^{(0)}(x_0) = F_*(T) \cap E^{(0)}(x_0)$, the disjoint swap subcube $Q_{\mathrm{swap}}(x_0)$, or the even-weight sunflower subflat $F_{\mathrm{sun}}^{\mathrm{even}}(x_0)$.
Let $\mathcal{N}_{\mathrm{vis}}(T) \subseteq H \setminus T$ be the set of **phantom-visible** external high pieces (excluding all phantom supersets $T'_{l'} = \overline{T \cup \{l'\}}^H$ where $P_T^{\in \mu_4}|_{A_{T'_{l'}}} \equiv 0$, and in Branch A where $\hat{q}_{\mathrm{lock}}|_{A_{T'_{l'}}} \equiv 0$, per [[S3164]](2) and [[S3384]]), and set $U_T^{H,\mathrm{vis}}(E) := \bigcup_{l' \in \mathcal{N}_{\mathrm{vis}}(T)} (E \cap A_{l'})$. Then:

1. **(Phantom-Immune Point-Indicator $\delta_{x_0}$ Restriction Identity on $E$):**
   For every affine subflat $W = x_0 + U \subseteq E$ ($\dim U = d_0 \ge 1$) that avoids $U_{\le T_*} \cup U_T^{H,\mathrm{vis}}(E)$ (even if $W$ intersects arbitrarily many phantom subflats $A_{T'}$ of types [[S3164]](2) and [[S3384]](1)–(2)!):
   $$W \cap \Lambda_k = \{x_0\} \qquad \text{and} \qquad P_T^{\in \mu_4}\big|_W = \delta_{x_0}, \qquad \text{with} \qquad \big|\operatorname{supp}_W(P_T^{\in \mu_4})\big| = 1,\quad \deg_{\mathbb{F}_2}\!\big(P_T^{\in \mu_4}\big|_W\big) = d_0.$$

2. **($k$-Independent Phantom-Immune Grassmannian Slicing Thresholds $d_{0,\mu_4}^*(T, E)$):**
   Define the effective phantom-immune degree exponent $b_{\mu_4}^*(T, E)$ on $E \subseteq F_*(T, a)$ by [[S3380]]–[[S3383]]:
   $$b_{\mu_4}^*(T, E) := \begin{cases}
   0 & \text{if } \rho_{\mathrm{eff}}(T, E) = 1 \text{ (or } P_T^{\in R^\times}|_E \equiv 1\text{)}, \\
   2 & \text{if } m = 2,\text{ or } m = 3 \text{ (all deep 3-cells)},\text{ or } m = 4 \text{ (deep Hierarchies I \& II, } e_3 \ge 2\text{)}, \\
   4 & \text{if } m = 4 \text{ (deep Hierarchy III, } e \ge 2\text{, or Hierarchy II } e_3 = 1\text{) or general non-deep } m = 3, \\
   2\big(\rho_{\mathrm{eff}}(T, E) - 1\big) & \text{for arbitrary } m \ge 1 \text{ on } E \subseteq F_*(T, a),
   \end{cases}$$
   and set $d_{0,\mu_4}^*(T, E) := b_{\mu_4}^*(T, E) + 1$. Then for **every** $d_0 \ge d_{0,\mu_4}^*(T, E)$ (completely independent of $k$ and $n$):
   $$\forall U \in \mathrm{Gr}(d_0, \mathrm{dir}(E)): \qquad (x_0 + U) \cap \big(U_{\le T_*} \cup U_T^{H,\mathrm{vis}}(E)\big) \ne \emptyset!$$
   In particular, on $E_{*,a}^{(0)}(x_0) \subseteq F_*(T, a)$, the $k$-independent threshold $d_{0,\mu_4}^*(T, E_{*,a}^{(0)}(x_0))$ is **$1$** at $m = 1$, **$3$** across $100\%$ of active deep 2-cells, deep 3-cells (both $\delta = 1$ and $\delta \ge 2$!), and Hierarchy I/II ($e_3 \ge 2$) deep 4-cells, and **$5$** on Hierarchy III ($4+0$) deep 4-cells (strictly improving $7$ and $10$ in [[S3200]] and $4$ and $7$ in [[S3202]]–[[S3203]]).

3. **($D_k$-Free Phantom-Visible Kraft Inequality on Point-Anchored Slices $F_E \subseteq E$):**
   For every affine subflat $F_E = x_0 + U \subseteq E$ of dimension $d' = \dim F_E \ge d_{0,\mu_4}^*(T, F_E)$,
   $$\big|F_E \cap \big(U_{\le T_*} \cup U_T^{H,\mathrm{vis}}(E)\big)\big| \ge 2^{d' - b_{\mu_4}^*(T, F_E)} - 1 \ge 2^{d' - b_{\mu_4}^*(T, F_E) - 1} \ge 1,$$
   $$\sum_{\substack{l' \in \mathcal{N}_{\mathrm{vis}}(T) \cup L \\ F_E \cap A_{l'} \ne \emptyset}} 2^{-\mathrm{codim}_{F_E}(F_E \cap A_{l'})} \ge 2^{-b_{\mu_4}^*(T, F_E)} - 2^{-d'} \ge 2^{-b_{\mu_4}^*(T, F_E) - 1}.$$

## Description

Combines Agent 46's Point-Indicator ($\delta_{x_0}$) Grassmannian Slicing (`S3200`) with Agent 44's Unit-Modulus Phantom-Immune Indicator $P_T^{\in \mu_4}$ (`S3164`, `S3384`) and the collapsed degree bounds $b_{\mu_4}^*(T, E) \in \{0, 2, 4\}$ on parity sub-hulls (`S3380`–`S3383`). On any singleton-pinned subflat $E \subseteq F_*(T, a)$ ($E \cap \Lambda_k = \{x_0\}$), any slice $W = x_0 + U \subseteq E$ avoiding $U_{\le T_*}$ and phantom-visible high flats satisfies $P_T^{\in \mu_4}|_W = \delta_{x_0}$ of exact degree $\dim W$ even if $W$ intersects arbitrarily many phantom subflats $A_{T'}$, forcing every slice of dimension $d_0 \ge b_{\mu_4}^*(T, E) + 1$ ($= 1$ for $m=1$, $3$ for $m=2,3$ and Hierarchy I/II $m=4$, $5$ for Hierarchy III $m=4$) to hit $U_{\le T_*} \cup U_T^{H,\mathrm{vis}}(E)$ completely independently of $k$.

## Evidence

Proved in `attacks/round32-krypton/07-unit-modulus-phantom-immune-downward-cascade.md` (Section 6, Theorem 6.1) and verified in `scripts/r32_07_unit_modulus_cascade_verify.py` (Suite 5).

## History

- 2026-10-26 created in round 32 (`krypton`) by Agent 07.
- 2026-10-29 status set to `stated` (proof withdrawn) after the round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 07, Agent 07): verdict Gap: Branch A needs $e_1\ge3$; "100% of deep 3-cells" includes $e_1=2$; uses S3384
- 2026-10-30 attacks/round35-repair/succ-07-report.md: stays stated, S3384 only names invisible types; missing Branch A at $e_1=2$ and charging Branch-A points in invisible flats.
- 2026-10-30 attacks/round35-repair/W2-J-report.md: size of $T_{\mathrm{red}}$ is deletion, $2(\rho_{\mathrm{eff}}(T,E)-1)$ is S3972 with S3987 on $E$, and S3981 gives the immunity types listed as examples.
- 2026-10-30 attacks/round35-repair/W2-L-report.md: S3200-S3203 map to S4012, S4015, S4017, S4020.
- 2026-10-31 Round 36: uses only the hierarchy clauses S3383(1)-(3) on $F_*(T,a)$, which stand; re-pointed to S4280; stays stated; attacks/round36-referee/Y12-report.md.
- 2026-10-31 $\hat q_{\mathrm{lock}}$ undefined; the line $P_T^{\in R^\times}|_E\equiv1$, $b=0$ is false top-down, explicit decomposition; all other rows hold in S4361, S4362; see attacks/round38-prove/P05-report.md.
- 2026-10-31 Referee `attacks/round38-prove/referee-Q09.md` confirmed the rejection of the sealed text.
