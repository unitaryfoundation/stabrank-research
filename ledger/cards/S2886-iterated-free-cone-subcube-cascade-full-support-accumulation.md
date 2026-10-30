---
id: S2886
aliases: [S2886]
kind: theorem
title: Iterated free-cone subcube cascade and monotonic full-support sector accumulation on Dicke layers
status: refuted
priority: high
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S0004, S2303, S2545, S2560, S2568, S2882, S2883, S2884]
assumes: []
concludes: []
related: [S0023, S0045, S0351, S0622, S2149, S2567, S3889, S3998]
proofs: [attacks/round31-argon/30-telescoping-coset-hub-elimination.md#sec-4, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
tags: [dicke, subcube-cascade, full-support-accumulation, sinha-lovitz, induction, round31]
superseded_by: S4045
statement_sha: 63eee3f87d06a9f1
---

## Statement

Let $\mathbf{1}_{\Lambda_k^n} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ on $\mathbb{F}_2^n$ ($n \ge k \ge 2$). Consider a chain of coordinate subcubes $\mathbb{F}_2^n = \mathcal{Q}_0 \supsetneq \mathcal{Q}_1 \supsetneq \dots \supsetneq \mathcal{Q}_R \cong \mathbb{F}_2^{n_R}$ ($\mathcal{Q}_j = \mathbb{F}_2^{S_j} \times \{0\}_{[n] \setminus S_j}$, $|S_j| = n_j$) where at each step $j \ge 0$, a subset $T_{j+1} \subseteq F_{\mathrm{prop}}^H(\mathcal{Q}_j) = \{l \in H : T_* < \dim(A_l \cap \mathcal{Q}_j) < n_j\}$ of size $r_{j+1} = |T_{j+1}| \ge 1$ with $0 \in A_{T_{j+1}}$ and $S_{j+1} := S_j \cap C_0(A_{T_{j+1}})$ of size $n_{j+1} = |S_{j+1}| > T_*$ defines $\mathcal{Q}_{j+1} := \mathbb{F}_2^{S_{j+1}} \times \{0\}_{[n] \setminus S_{j+1}}$. Then:
1. **(Monotonic Full-Support Accumulation and Proper-Subflat Depletion):** For every $0 \le j < R$,
   $$F_{\mathrm{full}}^H(\mathcal{Q}_{j+1}) \supseteq F_{\mathrm{full}}^H(\mathcal{Q}_j) \sqcup T_{j+1}, \qquad s_{\mathrm{full}, j+1} := |F_{\mathrm{full}}^H(\mathcal{Q}_{j+1})| \ge s_{\mathrm{full}, j} + r_{j+1} \ge \sum_{i=1}^{j+1} r_i,$$
   $$\big|F_{\mathrm{prop}}^H(\mathcal{Q}_{j+1})\big| \le |H| - s_{\mathrm{full}, j+1} \le M - |L| - \sum_{i=1}^{j+1} r_i.$$
2. **(Stepwise Drop-Out when $g_{\mathrm{full}, \mathcal{Q}_j}^H \equiv 0$):** At any step $j$ where $g_{\mathrm{full}, \mathcal{Q}_j}^H \equiv 0$ on $\mathcal{Q}_j$ ([[S2882]]), all accumulated pieces in $F_{\mathrm{full}}^H(\mathcal{Q}_j)$ drop out identically from the decomposition of $\mathbf{1}_{\Lambda_k^{n_j}}$ on $\mathcal{Q}_j$.
3. **(Terminal Subcube Lower Bounds at Step $R$):** Suppose $n_R \ge a_N - 1 + \lceil\frac{k}{2}(e_{\mathrm{sh}} + a_{\mathrm{full}}(\mathcal{Q}_R) + 3)\rceil$.
   - **(a)** If $g_{\mathrm{full}, \mathcal{Q}_R}^{\mathrm{deep}}(x) \in \varpi^{-e_{\mathrm{sh}}} R$ on $\mathcal{Q}_R$ and $h_{\Delta_3(F_{\mathrm{prop}}^{\mathrm{deep}}(\mathcal{Q}_R))}(k) \le (1 - \delta)\binom{n_R}{k}$ ($\delta \in (0, 1]$), then
     $$M \ge |L(\mathcal{Q}_R)| + s_{\mathrm{full}, R} \ge \frac{\delta \binom{n_R}{k}}{D_k(T_*)} + \sum_{i=1}^R r_i.$$
   - **(b)** If $g_{\mathrm{full}, \mathcal{Q}_R}^H \not\equiv 0$ on $\mathcal{Q}_R$ and $U_{\le T_*}(\mathcal{Q}_R) \cup \bigcup_{l \in F_{\mathrm{prop}}^H(\mathcal{Q}_R)} (A_l \cap \mathcal{Q}_R)$ covers at most $2^{n_R - \kappa}$ points of $\mathcal{Q}_R \setminus \Lambda_k^{n_R}$ ($\kappa \ge 2$, $\binom{n_R}{k} \le 2^{n_R - \kappa}$), then by [[S2882]] and [[S2545]](3),
     $$M \ge s_{\mathrm{full}, R} \ge \frac{(\kappa - 1)^2}{288\log_2(\kappa + 1)}.$$

## Description

Formalizes the iterated free-cone coordinate subcube cascade: each restriction $\mathcal{Q}_j \to \mathcal{Q}_{j+1}$ along a heavy tuple $T_{j+1} \subseteq F_{\mathrm{prop}}^H(\mathcal{Q}_j)$ permanently moves $T_{j+1}$ from the proper-subflat pool into the full-support sector while preserving all previously promoted full-support pieces, until either the proper-subflat 3-overlap on $\mathcal{Q}_R$ is depleted (giving $\Omega_k((n_R/\log n)^k)$) or Sinha-Lovitz single-flat sparsity forces $s_{\mathrm{full}, R} = \Omega(\kappa^2/\log \kappa)$.

## Evidence

Proved in `attacks/round31-argon/30-telescoping-coset-hub-elimination.md` Section 4.3 (Theorem 4.3).

Refuted in round 35: the counterexample is in `attacks/round35-repair/referee-X2.md`, under this card.

## History

- 2026-10-22 created in round 31 wave 2 by Agent 30.
- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-X2.md`): Wrong. (3a) false, W2-A did not classify it: $n=13$, all 4096 characters on $\mathcal{Q}_1$, $L(\mathcal{Q}_1)=\emptyset$, $4096\ge\frac{66}{67}+4096$. (1), (2), (3b) stand. |
- 2026-10-30 attacks/round35-repair/W3-B-report.md: (3a) false; S4045 keeps the bound on $M$ without the sum of $r_i$. (1), (2), (3b) true and without users, so no card.
