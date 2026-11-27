---
id: S3020
aliases: [S3020]
kind: theorem
title: Degree-3(s-1) hybrid Reed-Muller and Sinha-Lovitz support lower bound and full-support vanishing on subflats
status: refereed
priority: high
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S0047, S2142, S2303, S2620, S2621, S2882, S4031, S3971, S4090, S4103]
assumes: []
concludes: []
related: [S0023, S0045, S0351, S0622, S2107, S2149]
proofs: [attacks/round31-argon/37-hub-absorption-tree-ov3-ov4.md]
referees: [attacks/round35-repair/referee-R12.md]
tags: [Dicke, full-support-sector, sinha-lovitz, reed-muller, relative-phase-degree, downward-induction, round31]
statement_sha: c0f86667fea7213b
---

## Statement

Let $F \subseteq \mathbb{F}_2^n$ be an affine flat of dimension $d = \dim F > T_* \ge k$. Partition $\mathcal{A}(F) = \{l \in [M] : A_l \cap F \ne \emptyset\}$ into $L(F) := \{l \in \mathcal{A}(F) : \dim(A_l \cap F) \le T_*\}$, $F_{\mathrm{full}}^H(F) := \{l \in \mathcal{A}(F) : A_l \cap F = F\}$ ($s := |F_{\mathrm{full}}^H(F)| \ge 1$), and $F_{\mathrm{prop}}^H(F) := \{l \in \mathcal{A}(F) : T_* < \dim(A_l \cap F) \le d - 1\}$. Set $g_{\mathrm{full}, F}^H(x) := \sum_{l \in F_{\mathrm{full}}^H(F)} c_l \tau_l(x)$ ($x \in F$), let $\rho := \dim_{\mathbb{C}} \operatorname{span}\{\tau_l|_F : l \in F_{\mathrm{full}}^H(F)\} \in [1, s]$ with relative linear-part rank $r_{\lambda, \mathrm{rel}}(F) \in [0, \rho - 1]$ ([[S2620]]), and define
$$\psi_*(s) := \min\!\Big(3(s - 1),\; \big\lceil 12\sqrt{s\log_2(2s)} \big\rceil\Big), \qquad \psi_*\big(\rho, r_{\lambda, \mathrm{rel}}(F)\big) := \min\!\Big(2(\rho - 1) + r_{\lambda, \mathrm{rel}}(F),\; \big\lceil 12\sqrt{\rho\log_2(2\rho)} \big\rceil\Big) \le \psi_*(s).$$
Then:
1. **(Rank-Refined Degree-$3(s-1)$ Hybrid Support Lower Bound on $F$):** The non-zero locus indicator $P_{\mathrm{full}, F}^{\ne 0}(x) := \mathbf{1}_{\{x \in F : g_{\mathrm{full}, F}^H(x) \ne 0\}}$ has Boolean degree $\le 2(\rho - 1) + r_{\lambda, \mathrm{rel}}(F) \le 3(\rho - 1) \le 3(s - 1)$ on $F$ ([[S2620]](1)). If $g_{\mathrm{full}, F}^H \not\equiv 0$ on $F$ and $d \ge \psi_*(\rho, r_{\lambda, \mathrm{rel}}(F))$, then
   $$\big|\operatorname{supp}_F(g_{\mathrm{full}, F}^H)\big| \ge \max\!\Big(2^{d - (2(\rho-1) + r_{\lambda, \mathrm{rel}}(F))},\; 2^{d - 12\sqrt{\rho\log_2(2\rho)}}\Big) \ge 2^{d - \psi_*(\rho, r_{\lambda, \mathrm{rel}}(F))} \ge 2^{d - \psi_*(s)},$$
   and $\operatorname{supp}_F(g_{\mathrm{full}, F}^H) \subseteq (F \cap \Lambda_k) \cup U_{\le T_*}(F) \cup \bigcup_{l \in F_{\mathrm{prop}}^H(F)} (A_l \cap F)$.
2. **(Exact Full-Support Vanishing vs. Low-Codimension Stepping-Stone Dichotomy):** If $2^{d - \psi_*(\rho, r_{\lambda, \mathrm{rel}}(F)) - 1} > D_k(d) + |L(F)| 2^{T_*}$ (in particular, if $2^{d - \psi_*(s) - 1} > D_k(d) + |L(F)| 2^{T_*}$), then either:
   - **(Branch A — Identical Vanishing and Complete Drop-Out):** $g_{\mathrm{full}, F}^H(x) = 0$ for all $x \in F$, so $\rho \le s - 1$ and all $s$ full-support high pieces cancel identically across $100\%$ of $F$ and drop out of the decomposition on $F$:
     $$\mathbf{1}_{F \cap \Lambda_k}(x) = \sum_{l \in L(F) \cup F_{\mathrm{prop}}^H(F)} c_l \tau_l(x) \mathbf{1}_{A_l \cap F}(x) \qquad (\forall x \in F);$$
   - **(Branch B — Forced Low-Codimension Stepping-Stone):** $\sum_{l \in F_{\mathrm{prop}}^H(F)} 2^{-\mathrm{codim}_F(A_l \cap F)} > 2^{-\psi_*(\rho, r_{\lambda, \mathrm{rel}}(F)) - 1}$, and there exists $l' \in F_{\mathrm{prop}}^H(F)$ with $1 \le \mathrm{codim}_F(A_{l'} \cap F) \le \psi_*(\rho, r_{\lambda, \mathrm{rel}}(F)) + \lceil\log_2 |F_{\mathrm{prop}}^H(F)|\rceil + 1 \le \psi_*(s) + \lceil\log_2 M\rceil + 1$ such that on $F' = A_{l'} \cap F$, $|F_{\mathrm{full}}^H(F')| \ge s + 1$.
3. **(Sharpened Arbitrary-$\mu_0$ Downward-Induction Cutoffs):** For any $\mu_0 \ge 1$, setting $d_{\mathrm{cut}}^*(m) := T_* + \sum_{s=m}^{\mu_0} \psi_*(s) + (\mu_0 - m + 1)(\lceil\log_2 M\rceil + 2)$ ($1 \le m \le \mu_0$, $d_{\mathrm{cut}}^*(\mu_0+1) = T_*$) lowers $d_{\mathrm{cut}}^{\mathrm{SL}}(m)$ of [[S2882]](3) by $3(\mu_0 - m + 1)$ for small $\mu_0$ and improves $d_{\mathrm{cut}}(m)$ of [[S2622]](2) from $\Theta(\mu_0^2)$ to $\tilde{O}(\mu_0^{3/2})$.

## Description

Upgrades [[S2882]] by applying Agent 17's relative-phase degree bound $\deg_{\mathbb{F}_2}(P_{\mathrm{full}, F}^{\ne 0}) \le 2(\rho - 1) + r_{\lambda, \mathrm{rel}}(F) \le 3(s - 1)$ ([[S2620]]) and Sinha-Lovitz single-flat sparsity ([[S2545]](3)) to a spanning basis of size $\rho \le s$ on $F$. This saves $3$ dimensions at every multiplicity step ($\psi_*(1) = 0, \psi_*(2) = 3, \psi_*(3) = 6$) while retaining the $\tilde{O}(\sqrt{\rho})$ Sinha-Lovitz ceiling for large $\rho$.

## Evidence

Proved in `attacks/round31-argon/37-hub-absorption-tree-ov3-ov4.md` Section 1.1 (Theorem 1.1).

## History

- 2026-10-22 created in round 31 wave 3 by Agent 37.
- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R12.md`): Correct. Degree from S2620, sparsity from S2303(2) on a $\rho$-term basis, counting and averaging checked; clause 3 is a numeric comparison with S2622(2) and S2882(3), and it holds. |
- 2026-10-30 attacks/round35-repair/W3-A-report.md: clause 3 compares with the recursion and repeats its proof, S4031. In clause 2, $\rho\le s-1$ is S3971(2). The sealed S2622(2) means the recursion.
- 2026-10-30 attacks/round36-referee/Z2-report.md: clause 2 uses S2420(1), which stands, so re-pointed to S4090; route 37 cites neither S2421 nor S2422.
- 2026-10-30 Uses the support bound on a $\rho$-term basis, now S4103(3)(a). See attacks/round36-referee/Z3-report.md.
- 2026-10-30 Route 37 Theorem 1.1 never invokes S2881, attacks/round36-referee/Z9-report.md.
- 2026-10-30 Route 37 Theorem 1.1 never cites S0065; its layer count is S4090, already in uses; attacks/round36-referee/Y1-report.md.
