---
id: S3164
aliases: [S3164]
kind: theorem
title: Unit-modulus indicator immunity to phantom subflats and phantom-immune downward induction
status: deprecated
priority: high
date: 2026-10-22
created: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S0004, S0041, S2420, S2620, S2621, S2622, S3160, S3161, S3163]
assumes: []
concludes: []
related: [S0023, S0045, S0351, S0622, S2149, S3980, S3981]
proofs: [attacks/round31-argon/44-phantom-cluster-deletion-and-rank-drop.md]
referees: []
superseded_by: S3982
tags: [dicke, unit-modulus-indicator, phantom-immunity, downward-induction, reed-muller, round31]
statement_sha: f48159e92108c71f
---

## Statement

In the setting of [[S3163]], for any non-empty subset $T \subseteq H$ with $A_T \ne \emptyset$ of dimension $d = \dim A_T$, define the $\mu_4$-invariant unit-modulus indicator polynomial $P_T^{\in \mu_4} : A_T \to \mathbb{F}_2$ by $P_T^{\in \mu_4}(x) := \mathbf{1}_{g_T^H(x) \in \mu_4}$ (and when $c_l \in \mathbb{Q}(i)^\times$, the unit-valuation indicator $P_T^{\in R^\times}(x) := \mathbf{1}_{v_\varpi(g_T^H(x)) = 0}$). Then:
1. **(Relative-Phase Degree $\le 3(\rho_{\mathrm{eff}}(T) - 1)$ and Exact Agreement on $C_T^H \setminus U_{\le T_*}$):**
   Since $\mu_4 \cdot \mu_4 = \mu_4$ and $\mu_4 \cdot R^\times = R^\times$, by [[S2620]](1) both $P_T^{\in \mu_4}$ and $P_T^{\in R^\times}$ are $\mathbb{F}_2$-polynomials on $A_T$ of degree at most $D_{\mathrm{rel}}(T, A_T) = 2(\rho_{\mathrm{eff}}(T) - 1) + r_{\lambda,\mathrm{rel}}(I(T)) \le 3(\rho_{\mathrm{eff}}(T) - 1) \le 3(|T_{\mathrm{red}}| - 1)$, and satisfy $P_T^{\in \mu_4}(x) = P_T^{\in R^\times}(x) = \mathbf{1}_{\Lambda_k}(x)$ for all $x \in C_T^H \setminus U_{\le T_*}$. Whenever $(C_T^H \setminus U_{\le T_*}) \cap \Lambda_k \ne \emptyset$, $P_T^{\in \mu_4} \not\equiv 0$ on $A_T$ and $|\operatorname{supp}_{A_T}(P_T^{\in \mu_4})| \ge 2^{d - D_{\mathrm{rel}}(T, A_T)} \ge 2^{d - 3(\rho_{\mathrm{eff}}(T) - 1)}$.
2. **(Exact Vanishing of $P_T^{\in \mu_4}$ on Phantom Subflats $A_{T'} \subsetneq A_T$):**
   For every proper superset $T' \supsetneq T$ in $H$ that is a Phantom Cluster on $A_{T'}$ ($g_{T'}^H \equiv 0$ on $A_{T'}$), we have $g_T^H(x) = -g_{T' \setminus T}^H(x)$ on $A_{T'}$, so $\operatorname{supp}_{A_T}(P_T^{\in \mu_4}) \cap A_{T'} = \{x \in A_{T'} : g_{T' \setminus T}^H(x) \in \mu_4\}$. Consequently, **$P_T^{\in \mu_4}$ vanishes identically across $100\%$ of $A_{T'}$** ($\operatorname{supp}_{A_T}(P_T^{\in \mu_4}) \cap A_{T'} = \emptyset$, contributing **zero** points regardless of $\dim A_{T'}$) whenever any of the following holds:
   - **(a) Single-Step Non-Unit / Deep Extension:** $T' = T \sqcup \{l'\}$ ($|T' \setminus T| = 1$) with $c_{l'} \notin \mu_4$ (in particular, **every** $l' \in H_{\mathrm{deep}}$);
   - **(b) Phantom-Difference Extension:** $g_{T' \setminus T}^H \equiv 0$ on $A_{T'}$ (e.g., $T' \setminus T$ is a phantom pair/cluster on $A_{T'}$, in which case $P_T^{\ne 0}|_{A_{T'}} \equiv 0$ as well);
   - **(c) Odd Top-Shell Deep Extension:** $c_l \in \mathbb{Q}(i)^\times$, $T' \setminus T \subseteq H_{\mathrm{deep}}$, and $|(T' \setminus T)_{\max}| \equiv 1 \pmod 2$ (in which case $P_T^{\in R^\times}|_{A_{T'}} \equiv 0$ as well).
3. **(Phantom-Immune Active-Cell Support Bound and Downward Induction):**
   Let $\mathcal{N}_{\mathrm{vis}}(T) := \{l' \in H \setminus T : \operatorname{supp}_{A_T}(P_T^{\in \mu_4}) \cap A_{\overline{T \cup \{l'\}}^H} \ne \emptyset\}$ (which excludes all phantom supersets of types (a), (b), and (c)). Then for every layer-active cell $T \in \mathcal{A}_{\mathrm{act}}(H, \mu_0)$,
   $$2^{d - 3(\rho_{\mathrm{eff}}(T) - 1)} \le \big|\operatorname{supp}_{A_T}(P_T^{\in \mu_4})\big| \le D_k(d) + |A_T \cap U_{\le T_*}| + \sum_{l' \in \mathcal{N}_{\mathrm{vis}}(T)} \big|A_{\overline{T \cup \{l'\}}^H} \cap \operatorname{supp}_{A_T}(P_T^{\in \mu_4})\big|,$$
   so $\dim A_T \le d_{\mathrm{cut}}(|T|+1) + 3(\rho_{\mathrm{eff}}(T)-1) + \lceil\log_2 M\rceil + 2 \le d_{\mathrm{cut}}(|T|)$ whenever all visible supersets $l' \in \mathcal{N}_{\mathrm{vis}}(T)$ satisfy $\dim A_{\overline{T \cup \{l'\}}^H} \le d_{\mathrm{cut}}(|T|+1)$.

## Description

Resolves the Phantom Superset Obstruction in the downward induction of `S2622(2)`. While $P_T^{\ne 0}(x) = \mathbf{1}_{g_T^H(x) \ne 0}$ equals $1$ on a single-step phantom subflat $A_{T'}$ ($T' = T \sqcup \{l'\}$, where $g_T^H = -c_{l'}\tau_{l'} \ne 0$), the $\mu_4$-invariant unit-modulus indicator $P_T^{\in \mu_4}(x) = \mathbf{1}_{g_T^H(x) \in \mu_4}$ has the exact same relative-phase degree bound $\le 3(\rho_{\mathrm{eff}}(T)-1)$ by `S2620(1)`, still equals $\mathbf{1}_{\Lambda_k}(x)$ on $C_T^H \setminus U_{\le T_*}$, and vanishes identically on $100\%$ of $A_{T'}$ whenever $c_{l'} \notin \mu_4$ (e.g. $l' \in H_{\mathrm{deep}}$), whenever $g_{T' \setminus T}^H \equiv 0$, or whenever $T' \setminus T \subseteq H_{\mathrm{deep}}$ has odd top-shell size.

## Evidence

Proved in `attacks/round31-argon/44-phantom-cluster-deletion-and-rank-drop.md` (Section 5, Theorem 5.1).

## History

- 2026-10-22 created in round 31 Wave 3 by Agent 44.
- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R18.md`): Overclaimed. (1), (2), support bound in (3) proved. Final $\dim A_T$ bound drops the route's hypothesis $2^{T_*-2}>D_k(d_{\mathrm{cut}}(1)+1)$, without which $D_k(d)$ is not absorbed. |
- 2026-10-30 attacks/round35-repair/W2-J-report.md: clauses (1), (2) and the two-sided bound in (3) are true; the final dimension bound drops a hypothesis of route Theorem 5.1(3), restored in S3982(2).
