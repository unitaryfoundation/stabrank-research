---
id: S3184
aliases: [S3184]
kind: theorem
title: Multi-epoch phantom-resetting free-cone subcube cascade and adaptive ratio stepping law
status: deprecated
priority: high
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S0004, S2560, S2568, S2622, S2722, S2882, S2883, S2884, S2886, S3181, S3182]
assumes: []
concludes: []
related: [S0023, S0045, S0351, S0622, S2149, S2890]
proofs: [attacks/round31-argon/45-free-cone-subcube-self-reduction-induction.md#sec-5]
referees: []
tags: [dicke, subcube-cascade, phantom-reset, adaptive-stepping, free-cone-depletion, round31]
superseded_by: S3998
statement_sha: 93e79e2703abeede
---

## Statement

Let $\mathbf{1}_{\Lambda_k^n} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ on $\mathbb{F}_2^n$ ($n \ge k \ge 2$), fix a tuple order $t \in \{1, 2, 3\}$ and a stepping threshold $s_1 : \{k, \dots, n\} \to \mathbb{N}$ ($k \le s_1(m) < m$), and construct the descending chain of coordinate subcubes $\mathbb{F}_2^n = \mathcal{Q}_0 \supsetneq \mathcal{Q}_1 \supsetneq \dots \supsetneq \mathcal{Q}_R \cong \mathbb{F}_2^{n_R}$ ($\mathcal{Q}_j = \mathbb{F}_2^{S_j} \times \{0\}$, $|S_j| = n_j$) with active piece pools $\mathcal{M}_0 \supseteq \dots \supseteq \mathcal{M}_R$ ($\mathcal{M}_0 = [M]$): at each step $j$, if $F_{\mathrm{full}}^H(\mathcal{Q}_j) \ne \emptyset$ and $g_{\mathrm{full}, \mathcal{Q}_j}^H \equiv 0$ on $\mathcal{Q}_j$, set $D_j := F_{\mathrm{full}}^H(\mathcal{Q}_j)$ and permanently delete $D_j$ from $\mathcal{M}_j$ (resetting $F_{\mathrm{full}}^H(\mathcal{Q}_j)$ to $\emptyset$); then, if $n_j > T_*$ and there exists $T_{j+1} \in \binom{F_{\mathrm{prop}}^{H, (0)}(\mathcal{Q}_j)}{t}$ with $n_{j+1} := |S_j \cap C_0(A_{T_{j+1}})| > s_1(n_j)$, set $\mathcal{Q}_{j+1} := \mathbb{F}_2^{S_j \cap C_0(A_{T_{j+1}})} \times \{0\}$, and otherwise terminate at $R := j$. Then:
1. **(Exact Decomposition Preservation, Permanent Deletion Banking, and Epoch Reset):** At every step $0 \le j \le R$, the surviving pieces in $\mathcal{M}_j$ form an exact stabilizer decomposition of $\mathbf{1}_{\Lambda_k^{n_j}}$ on $\mathcal{Q}_j \cong \mathbb{F}_2^{n_j}$. With $M_{\mathrm{del}} := \sum_{i=0}^R |D_i|$ and $s_{\mathrm{full}, R}^{\mathrm{act}} := |F_{\mathrm{full}}^H(\mathcal{Q}_R)|$,
   $$M_{\mathrm{del}} + s_{\mathrm{full}, R}^{\mathrm{act}} \ge \sum_{i=1}^R \big|\mathrm{cl}_{\mathrm{fc}}^{\mathcal{Q}_{i-1}}(T_i) \cap F_{\mathrm{prop}}^H(\mathcal{Q}_{i-1})\big| \ge t R, \qquad \big|L(\mathcal{Q}_R)\big| + \big|F_{\mathrm{prop}}^H(\mathcal{Q}_R)\big| \le M - M_{\mathrm{del}} - s_{\mathrm{full}, R}^{\mathrm{act}} \le M - t R.$$
2. **(Terminal Free-Cone Depletion on $\mathcal{Q}_R \cong \mathbb{F}_2^{n_R}$):** If $n_R > T_*$, every remaining $T' \in \binom{F_{\mathrm{prop}}^{H, (0)}(\mathcal{Q}_R)}{t}$ satisfies $s_0^{\mathcal{Q}_R}(W_{T'}) \le s_1(n_R)$, so by [[S3182]](2) for every $\mu \ge t$:
   $$\big|\mathrm{Ov}_\mu^{\mathrm{cone}}\big(F_{\mathrm{prop}}^H(\mathcal{Q}_R)\big)\big| \le \frac{1}{\binom{\mu}{t}} \binom{|F_{\mathrm{prop}}^{H, (0)}(\mathcal{Q}_R)|}{t} \binom{s_1(n_R)}{k} \le \frac{1}{\binom{\mu}{t}} \binom{M - t R}{t} \binom{s_1(n_R)}{k}.$$
3. **(Adaptive Ratio Stepping Law $s_1(m) = \lfloor \alpha m \rfloor$ and Automatic Elimination of $\mathrm{Ov}_\mu^{\mathrm{cone}}$):** For any $\delta_0 \in (0, 1)$ and $\mu \ge t$, setting $\alpha := (\delta_0 \binom{\mu}{t} / \binom{M}{t})^{1/k}$ (at $t = 1, \mu = 3$: $\alpha = (3\delta_0 / M)^{1/k}$) and $s_1(m) := \lfloor \alpha m \rfloor$ guarantees that $n_R \ge \alpha^R n = n(\delta_0 \binom{\mu}{t} / \binom{M}{t})^{R/k}$ and, whenever $n_R > T_*$,
   $$\big|\mathrm{Ov}_\mu^{\mathrm{cone}}\big(F_{\mathrm{prop}}^H(\mathcal{Q}_R)\big)\big| \le \delta_0 \binom{n_R}{k}.$$

## Description

Upgrades [[S2886]] with two mechanisms: (1) whenever $g_{\mathrm{full}, \mathcal{Q}_j}^H \equiv 0$, all accumulated full-support pieces in $D_j = F_{\mathrm{full}}^H(\mathcal{Q}_j)$ are permanently deleted from the decomposition (banking $|D_j|$ pieces and resetting the active full-support counter to $0$), and (2) using the adaptive ratio threshold $s_1(m) = \lfloor \alpha m \rfloor$ with $\alpha = (3\delta_0 / M)^{1/k}$ at $t = 1$ forces the terminal pure free-cone 3-overlap $\mathrm{Ov}_3^{\mathrm{cone}}(F_{\mathrm{prop}}^H(\mathcal{Q}_R))$ below $\delta_0 \binom{n_R}{k}$ while keeping $n_R \ge (3\delta_0 / M)^{R/k} n$.

## Evidence

Proved in `attacks/round31-argon/45-free-cone-subcube-self-reduction-induction.md` Section 5 (Theorem 5.1).

## History

- 2026-10-22 created in round 31 wave 3 by Agent 45.
- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R19.md`): Overclaimed. Proof is sound for $n_R > T_*$. The card dropped the $n_{j+1} > T_*$ of S2886; at $n_R \le T_*$ the second display of clause 1 fails (30-piece example). Clauses 2, 3 hold. |
- 2026-10-30 attacks/round35-repair/W2-K-report.md: $n_R > T_*$ added to clause 1, the construction made a definition, clauses 2, 3 restated for subfamilies; successors S3997, S3998, S3999.
