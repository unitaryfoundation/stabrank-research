---
id: S3027
aliases: [S3027]
kind: theorem
title: Recursive telescoping coset hub-elimination tree with outer-coset inheritance of phantom and block regularity
status: deprecated
priority: high
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S0065, S0543, S2360, S2669, S2880, S2881, S2883, S2887, S2888, S3020, S3021, S3022, S3023, S3024]
assumes: []
concludes: []
related: [S0023, S0045, S0351, S0622, S2149, S2346, S2525]
proofs: [attacks/round31-argon/37-hub-absorption-tree-ov3-ov4.md]
referees: []
tags: [Dicke, telescoping-tree, outer-coset-inheritance, phantom-hub, incremental-block, round31]
superseded_by: S3886
statement_sha: 4a507dfaf2cac063
---

## Statement

Let $\mathcal{T}$ be a rooted telescoping coset decision tree on $\mathbb{F}_2^n$ ([[S2887]]) with terminal leaf set $\mathcal{L}_{\mathrm{term}} = \mathcal{L}_{\mathrm{lo}} \sqcup \mathcal{L}_{\mathrm{reg}}$, where each internal node $F_u$ splits along a proper subflat $A_*(u) = F_u \cap A_{T_u} \subsetneq F_u$ ($T_u \subseteq F_{\mathrm{prop}}^H(F_u)$, $\mathrm{codim}_{F_u}(A_*(u)) = m_u \ge 1$) into its inner child $F_{u, 0} := A_*(u)$ and its $m_u$ telescoping outer coset children $F_{u, 1}, \dots, F_{u, m_u}$ ([[S2881]]). Then:
1. **(Universal Inheritance of Phantom Vanishing and Incremental Block Regularity Across Outer Coset Edges):** Since every tree edge (both inner and outer) satisfies $F_{\mathrm{child}} \subseteq F_{\mathrm{parent}}$, for every node $v$ in $\mathcal{T}$ and every ancestor $w$ of $v$ ($F_v \subseteq F_w$):
   - Whenever $F_w$ is a zero-sum phantom hub ($g_{\mathrm{full}, F_w}^H \equiv 0$, [[S3021]]), all pieces in $F_{\mathrm{full}}^H(F_w)$ remain identically cancelled ($= 0$) on $F_v$, and if $F_{\mathrm{full}}^H(F_v) = F_{\mathrm{full}}^H(F_w)$ (in particular, if all edges from $w$ to $v$ are outer coset edges where no new piece becomes full-support), then $F_v$ is automatically a zero-sum phantom hub ($g_{\mathrm{full}, F_v}^H \equiv 0$).
   - If along the root-to-$v$ path the full-support deep sector $F_{\mathrm{full}}^{\mathrm{deep}}(F_v) = \bigsqcup_{i=1}^p \Delta F_i^{\mathrm{deep}}$ is partitioned at ancestor nodes $w_1 \prec \dots \prec w_p$ where each incremental block satisfies $\Delta g_i^{\mathrm{deep}}(x) \in \varpi^{-e_{\mathrm{sh}}} R$ for all $x \in F_{w_i}$ ([[S3024]]), then $\Delta g_i^{\mathrm{deep}}(x) \in \varpi^{-e_{\mathrm{sh}}} R$ holds on $F_v \subseteq F_{w_i}$ for all $i = 1, \dots, p$, so $F_v$ is hub-regular whenever $\dim F_v \ge a_N - 1 + \lceil\frac{k}{2}(e_{\mathrm{sh}} + \max_{1 \le i \le p} a_{\mathrm{full}}(\Delta \rho_i) + 3)\rceil$ (which is $\dim F_v \ge T_* + 1$ for phantom nodes or $\Delta \rho_i \le 2$, and $\dim F_v \ge T_* + 3$ when $\Delta \rho_i \le 3$).
2. **(Zero-Penalty Global Additive Layer Slicing on $\mathcal{T}$):** When every leaf $v \in \mathcal{L}_{\mathrm{reg}}$ satisfies (1), we have at the exact ambient threshold $T_*$ (with zero $h_{\Delta_3^{\mathrm{out}}}(k)$ term):
   $$\binom{n}{k} = \sum_{v \in \mathcal{L}_{\mathrm{term}}} |F_v \cap \Lambda_k| \le \Bigg(|\mathcal{L}_{\mathrm{lo}}| + \sum_{v \in \mathcal{L}_{\mathrm{reg}}} \big(M - s_{\mathrm{full}}^H(F_v)\big)\Bigg) D_k(T_*) + \sum_{v \in \mathcal{L}_{\mathrm{reg}}} h_{\Delta_3(F_{\mathrm{prop}}^{\mathrm{deep}}(F_v))}(k),$$
   and at $e_{\mathrm{sh}} = 0$ on phantom-regular leaves $v \in \mathcal{L}_{\mathrm{reg}}$ ([[S3021]](2b)), $\Delta_3(F_{\mathrm{prop}}^{\mathrm{deep}}(F_v))$ sharpens to $\mathcal{E}_2(F_{\mathrm{prop}}^H(F_v))$.

## Description

Upgrades [[S2887]] and [[S2888]] by proving that because every outer coset child $F_{u, j} \subsetneq F_u$ is contained in $F_u$, all phantom cancellations ($g_{\mathrm{full}, F_w}^H \equiv 0$, [[S3021]]) and all incremental 2-adic congruences ($\Delta g_i^{\mathrm{deep}} \in \varpi^{-e_{\mathrm{sh}}} R$, [[S3024]]) established at ancestor inner hubs $w$ persist automatically across all outer coset branches in $\mathcal{T}$.

## Evidence

Proved in `attacks/round31-argon/37-hub-absorption-tree-ov3-ov4.md` Section 5.1 (Theorem 5.1).

## History

- 2026-10-22 created in round 31 wave 3 by Agent 37.
- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R12.md`): Overclaimed. Inheritance and clause (2) correct. The threshold formula in $a_{\mathrm{full}}(\Delta\rho_i)$ goes beyond S3024(2), which gives slicing only for $\Delta\rho_i\le3$, and "which is $T_*+3$" does not ma
- 2026-10-30 attacks/round35-repair/W2-A-report.md: inheritance plus S2887(2); W2-F deprecates it.
- 2026-10-30 attacks/round35-repair/W2-F-report.md: Overclaimed; threshold formula in $a_{\mathrm{full}}(\Delta\rho_i)$ dropped, S3886 states the proved parenthetical thresholds, clause (2) is S3887, first bullet of clause (1) is S3021(3).
