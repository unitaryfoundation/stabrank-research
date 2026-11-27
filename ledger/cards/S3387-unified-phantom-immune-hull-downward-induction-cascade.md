---
id: S3387
aliases: [S3387]
kind: theorem
title: Unified phantom-immune hull downward-induction cascade with double codimension drop and collapsed degree overhead
status: refuted
priority: high
date: 2026-10-26
round: attacks/round32-krypton
uses: [S2422, S2783, S3381, S3382, S3383, S3384, S3385, S3386, S3866, S3970, S3971, S3981, S3982, S3987, S4022, S4023]
assumes: []
concludes: []
related: [S0023, S0045, S0351, S0622, S2107, S2108, S2149, S3103]
proofs: [attacks/round32-krypton/07-unit-modulus-phantom-immune-downward-cascade.md]
referees: []
superseded_by:
tags: [Dicke, weight-k, round32, krypton, downward-induction, double-codimension-drop, phantom-immunity, degree-overhead, parity-hull]
statement_sha: c7707e94dede799a
---

## Statement

Fix any integer $\mu_0 \ge 1$. For each active cell $T \subseteq H_{\mathrm{deep}}$ with phantom-reduced core $T_{\mathrm{red}} = T \setminus (P_1 \sqcup \dots \sqcup P_r)$ ([[S3160]], $m := |T_{\mathrm{red}}| \in [1, \mu_0]$) and non-empty parity stratum $\Omega_{T,a}^\circ \ne \emptyset$ with parity sub-hull $F_*(T, a) = \mathrm{aff}_{\mathbb{F}_2}(\Omega_{T,a}^\circ)$ ($= F_*(T)$ when $m \le 2$ or $m = 3, \delta \ge 2$), define the **collapsed phantom-immune parity-hull degree exponent** $b_{\mu_4,\mathrm{deep}}^*(m)$ by:
$$b_{\mu_4,\mathrm{deep}}^*(1) := 0, \qquad b_{\mu_4,\mathrm{deep}}^*(2) := 2, \qquad b_{\mu_4,\mathrm{deep}}^*(3) := 2, \qquad b_{\mu_4,\mathrm{deep}}^*(4) := \begin{cases}
2 & \text{in Hierarchies I } (2+1+1) \text{ and II } (2+2,\ e_3 \ge 2), \\
0 & \text{in Hierarchy III } (4+0,\ e = 1 \text{ via } P_T^{\in R^\times}), \\
4 & \text{in Hierarchy III } (4+0,\ e \ge 2) \text{ and Hierarchy II } (e_3 = 1 \text{ Branch A/B}),
\end{cases}$$
and $b_{\mu_4,\mathrm{deep}}^*(m) := \min\big(2(m-1),\; \lceil 12\sqrt{m\log_2(2m)}\rceil\big)$ for $m \ge 5$. Define recursively from $m = \mu_0 + 1$ down to $m = 1$:
$$d_{\mathrm{cut},\mu_4}^*(\mu_0 + 1) := T_*, \qquad d_{\mathrm{cut},\mu_4}^*(m) := d_{\mathrm{cut},\mu_4}^*(m + 1) + b_{\mu_4,\mathrm{deep}}^*(m) + \lceil\log_2 M\rceil + 1 \quad (1 \le m \le \mu_0).$$
Then:

1. **(Complete Skipping of Phantom Supersets and Double Codimension Drop Along Visible Hull Chains):**
   At every step $m = |T_{\mathrm{red}}|$, all phantom supersets $T' \supsetneq T$ of types [[S3164]](2) and [[S3384]] are **completely excluded** from $\mathcal{N}_{\mathrm{vis}}(T)$ (contributing $0$ points to $\operatorname{supp}_{F_*(T,a)}(P_T^{\in \mu_4}) \cap U_T^H$ regardless of $\dim(F_*(T,a) \cap A_{T'})$). Along any $s$-step chain of active parity sub-hulls $F_1 \supseteq F_2 \supseteq \dots \supseteq F_{s+1}$ ($F_r = \mathrm{aff}_{\mathbb{F}_2}(E_r)$, $\emptyset \ne E_r \subseteq \Omega_{T_r, a_r}^\circ$, $F_{r+1} \subseteq F_r \cap A_{T_{r+1}}$ with $T_{r+1} \supsetneq T_r$), [[S2983]](2) forces the **Double Codimension Drop**:
   $$\dim F_{r+1} \le \dim F_r - \mathbf{2} \quad (1 \le r \le s) \qquad \Longrightarrow \qquad \dim F_{s+1} \le \dim F_1 - \mathbf{2s}.$$

2. **(Collapsed Cumulative Degree Overhead $\Delta_{\mathrm{deg}}^{\mu_4}(\mu_0) = \sum_{m=1}^{\mu_0} b_{\mu_4,\mathrm{deep}}^*(m)$):**
   Across $1 \le m \le \mu_0$, the cumulative degree overhead in $d_{\mathrm{cut},\mu_4}^*(1) = T_* + \Delta_{\mathrm{deg}}^{\mu_4}(\mu_0) + \mu_0(\lceil\log_2 M\rceil + 1)$ collapses from $(9, 18, 30)$ in [[S2422]], $(2, 8, 17)$ in [[S2783]], and $(2, 5, 11)$ in [[S3204]] down to:
   $$\Delta_{\mathrm{deg}}^{\mu_4}(1) = 0, \qquad \Delta_{\mathrm{deg}}^{\mu_4}(2) = \mathbf{2}, \qquad \Delta_{\mathrm{deg}}^{\mu_4}(3) = \mathbf{4}, \qquad \Delta_{\mathrm{deg}}^{\mu_4}(4) = \begin{cases}
   \mathbf{6} & \text{(Hierarchies I \& II)}, \\
   \mathbf{8} & \text{(general, including Hierarchy III)}.
   \end{cases}$$

3. **(Phantom-Immune Hull-Dimension and $k$-Independent Singleton-Pinned Pruning):**
   For every active cell $T \subseteq H_{\mathrm{deep}}$ with $m = |T_{\mathrm{red}}| \in [1, \mu_0]$ whose phantom-visible supersets $l' \in \mathcal{N}_{\mathrm{vis}}(T)$ satisfy $\dim(F_*(T, a) \cap A_{l'}) \le d_{\mathrm{cut},\mu_4}^*(m + 1)$:
   - On the parity sub-hull $F_*(T, a)$:
     $$d_*(T, a) = \dim F_*(T, a) \le \max\!\Big(d_{\mathrm{cut},\mu_4}^*(m),\;\; d_0^*\big(b_{\mu_4,\mathrm{deep}}^*(m) + 1,\, k - r_1\big) - 1\Big), \qquad |\Omega_{T,a}^\circ| \le D_{k - r_1}\big(d_*(T, a)\big);$$
   - On the singleton-pinned subflat $E_{*,a}^{(0)}(x_0) = F_*(T, a) \cap E^{(0)}(x_0)$ ($x_0 \in \Omega_{T,a}^\circ$), **unconditionally with zero $D_k$ side condition for all $k \ge 1$**:
     $$\dim E_{*,a}^{(0)}(x_0) \le d_{\mathrm{cut},\mu_4}^*(m) \qquad \text{and} \qquad d_{\mathrm{pair}}^*\big(F_*(T, a)\big) \le d_{\mathrm{cut},\mu_4}^*(m) + k - r_1.$$

## Description

Synthesizes Agent 35's Hull-Level Active-Cell Kraft Law and Double Codimension Drop (`S2983`), Agent 44's Hereditary Phantom Cluster Deletion (`S3160`) and Phantom-Subflat Immunity (`S3164`, `S3384`), Agent 46's Downward Overlap Cascade (`S3204`), and the collapsed parity-hull degree bounds $b_{\mu_4,\mathrm{deep}}^*(m) \in (0, 2, 2, 2\text{ or }4)$ (`S3380`–`S3385`). Collapses the cumulative degree overhead $\Delta_{\mathrm{deg}}^{\mu_4}(\mu_0)$ across $\mu_0 = (2, 3, 4)$ from $(9, 18, 30)$ (`S2422`) and $(2, 5, 11)$ (`S3204`) down to $(2, 4, 6)$ in Hierarchies I/II and $(2, 4, 8)$ in Hierarchy III while skipping all phantom supersets.

## Evidence

Proved in `attacks/round32-krypton/07-unit-modulus-phantom-immune-downward-cascade.md` (Section 8, Theorem 8.1) and verified in `scripts/r32_07_unit_modulus_cascade_verify.py` (Suite 5).

Refuted in round 35: the counterexample is in `attacks/round35-repair/succ-07-report.md`, under this card.

## History

- 2026-10-26 created in round 32 (`krypton`) by Agent 07.
- 2026-10-29 status set to `stated` (proof withdrawn) after the round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 07, Agent 07): verdict Gap: proof is "combine"; inherits S3384; Branch A on $F_*$ possible
- 2026-10-30 attacks/round35-repair/succ-07-report.md: clause (1) excludes all type-S3384 supersets, but Lemma 0 with deep $T$ and E1 puts them in $\mathcal{N}_{\mathrm{vis}}$; clause (3) has only a combine proof.
- 2026-10-30 attacks/round35-repair/W2-E-report.md: S2983 re-pointed to S3866; cites clause 2 only.
- 2026-10-30 attacks/round35-repair/W2-J-report.md: route line 366 cites only $g_T^H\equiv g_{T_{\mathrm{red}}}^H$ and the support inequality S3982(1); refuted on its own account (succ-07).
- 2026-10-30 attacks/round35-repair/W2-L-report.md: S3204 maps to S4022, S4023.
