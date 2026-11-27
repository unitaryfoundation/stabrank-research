---
id: S3181
aliases: [S3181]
kind: theorem
title: Sharpened full-support sector dichotomy on Q_T with degree-3(r-1) vanishing and shifted-subcube (k-1)-Dicke reduction
status: deprecated
priority: high
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S0004, S0047, S0065, S2303, S2420, S2421, S2545, S2560, S2562, S2568, S2620, S2621, S2720, S2721, S2722, S2881, S2882, S2884, S3180]
assumes: []
concludes: []
related: [S0023, S0045, S0351, S0622, S2149, S2885, S2886]
proofs: [attacks/round31-argon/45-free-cone-subcube-self-reduction-induction.md#sec-2]
referees: []
tags: [Dicke, full-support-sector, coordinate-subcube, shifted-subcube, self-reduction, sinha-lovitz, round31]
superseded_by: S3990
statement_sha: 860feb7b8165bdbd
---

## Statement

Let $\mathbf{1}_{\Lambda_k^n} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ on $\mathbb{F}_2^n$ ($n \ge k \ge 2$). Let $\mathcal{Q} = \mathbb{F}_2^S \times \{0\}_{[n] \setminus S} \cong \mathbb{F}_2^{s_0}$ ($|S| = s_0 > T_* \ge k$) be a coordinate subcube with active pieces $\mathcal{A}(\mathcal{Q}) = L(\mathcal{Q}) \sqcup F_{\mathrm{full}}^H(\mathcal{Q}) \sqcup F_{\mathrm{prop}}^H(\mathcal{Q})$, where $W_l := A_l \cap \mathcal{Q}$, $r := |F_{\mathrm{full}}^H(\mathcal{Q})| \ge 1$, and $g_{\mathrm{full}, \mathcal{Q}}^H(y) := \sum_{l \in F_{\mathrm{full}}^H(\mathcal{Q})} c_l \tau_l(y)$ ($y \in \mathcal{Q}$). Define the sharpened hybrid codimension function
$$\psi_*(r) := \min\!\Big(3(r - 1),\; \big\lceil 12\sqrt{r \log_2(2r)} \big\rceil\Big) \qquad (r \ge 1).$$
Then:
1. **(Sharpened Support Lower Bound on $\mathcal{Q}$):** If $g_{\mathrm{full}, \mathcal{Q}}^H \not\equiv 0$ on $\mathcal{Q}$ and $s_0 \ge \psi_*(r)$, then by [[S2620]](1) and [[S2545]](3),
   $$\big|\mathrm{supp}_{\mathcal{Q}}(g_{\mathrm{full}, \mathcal{Q}}^H)\big| \ge \max\!\Big(2^{s_0 - 3(r-1)},\; 2^{s_0 - 12\sqrt{r\log_2(2r)}}\Big) \ge 2^{s_0 - \psi_*(r)},$$
   and $\mathrm{supp}_{\mathcal{Q}}(g_{\mathrm{full}, \mathcal{Q}}^H) \subseteq \Lambda_k^{s_0} \cup U_{\le T_*}(\mathcal{Q}) \cup \bigcup_{l \in F_{\mathrm{prop}}^H(\mathcal{Q})} W_l$.
2. **(Exact Full-Support Vanishing vs. 3-Way Proper-Subflat Structural Dichotomy):** Suppose $2^{s_0 - \psi_*(r) - 1} > \binom{s_0}{k} + |L(\mathcal{Q})| 2^{T_*}$. Then either:
   - **(Branch A — Identical Full-Support Vanishing, Permanent Deletion, and Dicke Self-Reduction):** $g_{\mathrm{full}, \mathcal{Q}}^H(y) = 0$ for all $y \in \mathcal{Q}$. All $r$ pieces in $F_{\mathrm{full}}^H(\mathcal{Q})$ drop out identically across $100\%$ of $\mathcal{Q}$ (and every subflat $\mathcal{Q}' \subseteq \mathcal{Q}$), leaving an exact decomposition of $\mathbf{1}_{\Lambda_k^{s_0}}$ of size $\le M - r$ with zero remaining full-support high pieces on $\mathcal{Q}$ and yielding
     $$\chi(D^n_k) = M \ge \chi(D^{s_0}_k) + \big|F_{\mathrm{full}}^H(\mathcal{Q})\big| = \chi(D^{s_0}_k) + r.$$
   - **(Branch B — Forced Low-Codimension Proper Subflat $W_{l'}$ and 3-Way Subcube / Swap Split):** $g_{\mathrm{full}, \mathcal{Q}}^H \not\equiv 0$ on $\mathcal{Q}$, and there exists $l' \in F_{\mathrm{prop}}^H(\mathcal{Q})$ whose restriction $W_{l'} = A_{l'} \cap \mathcal{Q} \subsetneq \mathcal{Q}$ has relative codimension $1 \le c_{l'} := \mathrm{codim}_{\mathcal{Q}}(W_{l'}) \le \psi_*(r) + \lceil\log_2 |F_{\mathrm{prop}}^H(\mathcal{Q})|\rceil + 1$. For any threshold $s_1 \in [k, s_0]$, $W_{l'}$ satisfies one of:
     - **(B1 — Origin-Containing Sub-Free-Cone Promotion to $D^{s'_0}_k$):** $0 \in W_{l'}$ and $s'_0 := s_0^{\mathcal{Q}}(W_{l'}) \ge s_1$, so restricting to $\mathcal{Q}' = \mathbb{F}_2^{C_0^{\mathcal{Q}}(W_{l'})} \times \{0\} \cong \mathbb{F}_2^{s'_0}$ yields an exact decomposition of $\mathbf{1}_{\Lambda_k^{s'_0}}$ with $|F_{\mathrm{full}}^H(\mathcal{Q}')| \ge r + 1$;
     - **(B2 — Weight-1 Shifted Sub-Free-Cone Promotion to $D^{s'_0}_{k-1}$):** $0 \notin W_{l'}$, $w_{\min}^{\mathcal{Q}}(W_{l'}) = 1$ ($i_* \in S_1^{\mathcal{Q}}(W_{l'})$), and $s'_0 := s_0^{\mathcal{Q}}(W_{l'}) \ge s_1$, so restricting to the shifted subcube $Q_{1, i_*}^{\mathcal{Q}}(W_{l'}) = e_{i_*} + (\mathbb{F}_2^{C_0^{\mathcal{Q}}(W_{l'})} \times \{0\}) \cong \mathbb{F}_2^{s'_0}$ ([[S2721]](2)) yields an exact stabilizer decomposition of the $(k-1)$-weight Dicke layer indicator $\mathbf{1}_{\Lambda_{k-1}^{s'_0}}$ with $|F_{\mathrm{full}}^H(Q_{1, i_*}^{\mathcal{Q}}(W_{l'}))| \ge r + 1$ (giving $\chi(D^n_k) \ge \chi(D^{s'_0}_{k-1}) + r + 1$ when $g_{\mathrm{full}, Q_{1, i_*}}^H \equiv 0$);
     - **(B3 — Small Free-Cone Swap-Class Concentration or $w_{\min} \ge 2$ Layer Drop):** either $s_0^{\mathcal{Q}}(W_{l'}) \le s_1 - 1$, forcing $s_{\max}^{\mathcal{Q}}(W_{l'}) \ge \lceil (s_0 - s_1 + 1)/(2^{c_{l'}} - 1)\rceil$ by [[S3180]](2) and $|W_{l'} \cap \Lambda_k^{s_0}| \le \binom{s_1 - 1}{k}\mathbf{1}_{0 \in W_{l'}} + s_{\max}^{\mathcal{Q}}(W_{l'})\binom{s_0}{k-1}$ by [[S2722]](2), or $0 \notin W_{l'}$ and $w_{\min}^{\mathcal{Q}}(W_{l'}) \ge 2$, in which case $|W_{l'} \cap \Lambda_k^{s_0}| \le \frac{1}{2} s_{\max}^{\mathcal{Q}}(W_{l'})(\binom{s_0}{k-1} - \binom{s_0^{\mathcal{Q}}(W_{l'})}{k-1})$.

## Description

Sharpens [[S2882]] and [[S2884]] on any coordinate subcube $\mathcal{Q} \cong \mathbb{F}_2^{s_0}$ by replacing $3r$ with $3(r-1)$ via [[S2620]](1) and applying [[S3180]], [[S2721]](2), and [[S2722]](2) to the forced low-codimension proper subflat $W_{l'}$: either $W_{l'}$ promotes to an $s'_0$-qubit Dicke subcube ($D^{s'_0}_k$ when $0 \in W_{l'}$ or $D^{s'_0}_{k-1}$ on the shifted subcube $Q_{1, i_*}$ when $0 \notin W_{l'}, w_{\min}=1$), or its free cone is $< s_1$ and its coordinates concentrate into a non-zero column class of size $\ge \lceil (s_0 - s_1 + 1)/(2^{c_{l'}} - 1)\rceil$.

## Evidence

Proved in `attacks/round31-argon/45-free-cone-subcube-self-reduction-induction.md` Section 2 (Theorem 2.1) and verified in `scripts/r31_45_subcube_self_reduction_check.py`.

## History

- 2026-10-22 created in round 31 wave 3 by Agent 45.
- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R18.md`): Overclaimed. Dichotomy and branches proved. "$\chi(D^n_k)=M$" and the B2 bound on $\chi$ need $M=\chi(D^n_k)$, not assumed; $n=14$ example with $\pm\mathbf 1_{\mathcal Q}$ fails. Proof gives the bound for $M$. |
- 2026-10-30 attacks/round35-repair/W2-K-report.md: $M$ in place of $\chi(D^n_k)$ and containment in place of $|F_{\mathrm{full}}^H(\mathcal{Q}')| \ge r+1$; clause 1 is S3020(1); successors S3990, S3991.
