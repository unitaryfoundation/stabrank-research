---
id: S3367
aliases: [S3367]
kind: theorem
title: "Multi-cell hub-to-overlap sunflower collapse on pair hubs A12 and triple hubs A123 without factor-M blowup"
status: deprecated
priority: high
created: 2026-10-26
date: 2026-10-26
round: attacks/round32-krypton
agent: 6
uses: [S0052, S2240, S2343, S2620, S2622, S2882, S3025, S3120, S3122, S3124, S3360, S3362, S3365, S3366]
assumes: []
concludes: []
related: [S0023, S0045, S0351, S0622, S2149, S3103, S0001]
proofs: [attacks/round32-krypton/06-sunflower-w-pullback-and-erdos-rado-on-ov4.md#thm-41]
referees: []
tags: [dicke, multi-cell-sunflower, pair-hub, triple-hub, ov4, factor-M-free, erdos-rado, round32]
superseded_by: S3707
statement_sha: c11899b281d793a7
---

## Statement

Let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ on $\mathbb{F}_2^n$ ($k \ge 2$), fix $e_{\mathrm{sh}} \ge 0$ and $T_* \ge k$, let $L = \{l \in [M] : \dim A_l \le T_*\}$, $H = [M] \setminus L$, and $H_{\mathrm{deep}} = \{l \in H : -v_\varpi(c_l) \ge e_{\mathrm{sh}} + 1\}$. For any hub $T_0 \subseteq H$ of size $m_0 = |T_0| \ge 1$ and $\mu \ge m_0 + 1$, define $E(A_{T_0}, \mu) := (A_{T_0} \cap \mathrm{Ov}_\mu(H) \setminus U_{\le T_*}) \cap \Lambda_k$ and $E^{\mathrm{deep}}(A_{T_0}, \mu) := (A_{T_0} \cap \mathrm{Ov}_\mu(H_{\mathrm{deep}}) \setminus U_{\le T_*}) \cap \Lambda_k$. Let $\mathcal{X} = \{x_1, \dots, x_p\} \subseteq E(A_{T_0}, \mu)$ ($p \ge 3$) be any $p$-sunflower (whose petals may lie in $p$ distinct $\mu$-cells on $A_{T_0}$), spanning $F_p = \mathrm{aff}_{\mathbb{F}_2}(\mathcal{X}) \subseteq A_{T_0}^{(k)} \subseteq A_{T_0}$.
1. **(Phantom / Shallow-Hub Extinction of Pure $(m_0 + 1)$-Cells on $F_p$):** If $g_{T_0}^{\mathrm{deep}}(x) \in \varpi^{-e_{\mathrm{sh}}} R$ for all $x \in \mathcal{X}$ (in particular whenever $g_{T_0}^H|_{F_p} \equiv 0$ at $e_{\mathrm{sh}} = 0$), then no petal $x_i \in \mathcal{X}$ can belong to any pure $(m_0 + 1)$-cell $C_{T_0 \sqcup \{l'\}}^{\mathrm{deep}} \setminus U_{\le T_*}$ ($l' \in H_{\mathrm{deep}} \setminus T_0$), forcing $100\%$ of $\mathcal{X} \cap E^{\mathrm{deep}}(A_{T_0}, m_0 + 1)$ into $\mathrm{Ov}_{m_0 + 2}(H_{\mathrm{deep}}) \setminus U_{\le T_*}$ (at $m_0 = 2$, $A_{12} \cap \mathrm{Ov}_3 \to \mathrm{Ov}_4$; at $m_0 = 3$, $A_{123} \cap \mathrm{Ov}_4 \to \mathrm{Ov}_5$).
2. **(Non-Phantom Hub Outside-Subflat Pigeonhole Forcing a Single $(m_0 + 1)$-Intersection Flat):** If $g_{T_0}^H|_{F_p} \not\equiv 0$ on $F_p$ and $p > T_* + \psi_*(m_0) + \lceil \log_2 M \rceil + 3$, there exists a **single** piece $l^* \in H \setminus T_0$ such that
   $$\dim\big(A_{T_0}^{(k)} \cap A_{l^*}\big) \ge \dim\big(F_p \cap A_{T_0 \cup \{l^*\}}\big) \ge p - 3 - \psi_*(m_0) - \lceil \log_2 M \rceil > T_*.$$
3. **(Factor-$M$-Free Erdős–Rado Multi-Cell Cardinality Bound on $A_{T_0} \cap \mathrm{Ov}_\mu(H)$):** On any subset $E^{\mathrm{np}}(A_{T_0}, \mu) \subseteq E(A_{T_0}, \mu)$ whose sunflower hulls $F_p$ satisfy $g_{T_0}^H|_{F_p} \not\equiv 0$, with $d_{\max}^{(m_0 + 1)}(T_0) := \max_{l' \in H \setminus T_0} \dim(A_{T_0}^{(k)} \cap A_{l'})$, **without multiplying by $|H \setminus T_0| \le M$**:
   $$p_{\max}\big(E^{\mathrm{np}}(A_{T_0}, \mu)\big) \le \max\!\big(T_*,\; d_{\max}^{(m_0 + 1)}(T_0)\big) + \psi_*(m_0) + \lceil \log_2 M \rceil + 3,$$
   $$\big|E^{\mathrm{np}}(A_{T_0}, \mu)\big| \le k!\, \Big(\max\!\big(T_*,\; d_{\max}^{(m_0 + 1)}(T_0)\big) + \psi_*(m_0) + \lceil \log_2 M \rceil + 3\Big)^k.$$

## Description

Solves the multi-cell fanout problem on a fixed hub $A_{T_0}$ (such as a pair flat $A_{12}$ or triple flat $A_{123}$) where a $p$-sunflower $\mathcal{X} \subseteq (A_{T_0} \cap \mathrm{Ov}_\mu(H) \setminus U_{\le T_*}) \cap \Lambda_k$ may have its $p$ petals spread across $p$ distinct $(m_0+1)$-cells $T_0 \cup \{l^{(i)}\}$. Because $\mathcal{X} \subseteq A_{T_0}$ implies $F_p^{\{1, 2\}} \subseteq A_{T_0}^{(k)} \setminus \Lambda_k$, non-vanishing of $g_{T_0}^H|_{F_p}$ forces a *single* $(m_0+1)$-intersection flat $A_{T_0 \cup \{l^*\}}$ to have dimension $\ge p - 3 - \psi_*(m_0) - \lceil \log_2 M \rceil$, bounding $|E^{\mathrm{np}}(A_{T_0}, \mu)|$ across all $l' \in H \setminus T_0$ simultaneously without a factor of $M$.

## Evidence

Proved in `attacks/round32-krypton/06-sunflower-w-pullback-and-erdos-rado-on-ov4.md` Section 4 (Theorem 4.1).

## History

- 2026-10-26: Created in Round 32 (branch `krypton`) by Agent 06.
- 2026-10-29 status set to `stated` (proof withdrawn) after the round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 06, Agent 06): verdict Overclaimed: (1) forcing into $\mathrm{Ov}_{m_0+2}$ needs $T_0\subseteq H_{\mathrm{deep}}$
- 2026-10-30 attacks/round35-repair/succ-07-report.md: clause (1) false outside $T_0\subseteq H_{\mathrm{deep}}$, a range fault; S3706 repairs it pointwise, S3707, S3708 prove (2), (3) directly with $3(m_0-1)$ for $\psi_*(m_0)$.
