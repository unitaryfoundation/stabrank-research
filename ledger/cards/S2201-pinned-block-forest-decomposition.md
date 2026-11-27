---
id: S2201
aliases: [S2201]
kind: theorem
title: "Pinned-Block Forest Decomposition Theorem for coordinate-free bridge forests"
status: refereed
priority: archived
date: 2026-10-14
round: attacks/round30-structure
uses: [S0001, S0100, S0923, S2200, S4190, S4252, S4253]
assumes: []
concludes: []
related: [S0920, S0925, S2127, S2129, S2202, S2203, S2205]
proofs: [attacks/round30-structure/27-referee23-poset-01-depth.md]
referees: [attacks/round31-argon/15-referee-round30-waves22-31.md]
superseded_by: 
tags: [bridge-forest, valuation-pinning, forest-decomposition, forced-cell-constancy, zero-one-target, round30]
lean:
statement_sha: 76fecff91b7d2cf0
---

## Statement

Let $\mathfrak{F} = (\mathcal{F}, \{B_p\}, \{F_b\}, B)$ be a coordinate-free bridge forest in $\mathbb{F}_2^n$ (`S2200`) with $N_p \ne \emptyset$ for all internal blocks $p$, and let $t = \sum_{p \in V(\mathcal{F})} (x_p s^{\mathrm{br}}_p + y_p s_p) \in V \cap \{0,1\}^{2^n}$. Call a directed edge $e = (p, b) \in E(\mathcal{F})$ **propagating for $t$** ($e \in E_{\mathrm{prop}}(t)$) if $\tau_p|_{N_p} \equiv \tau_{p,0} \in \mu_4$ is constant on $N_p$ ($\rho_{N_p} = 1$) and $\tau_p|_{F_b} \equiv -\tau_{p,0}$ is the opposite constant on $F_b$ ($\rho_{F_b} = 1$), and call $e$ **pinned for $t$** ($e \in E_{\mathrm{pin}}(t)$) otherwise.

1. **(Depth firewall on pinned edges):** On every pinned edge $e = (p, b) \in E_{\mathrm{pin}}(t)$:
   - if $\tau_p|_{N_p}$ is non-constant ($\rho_{N_p} = 2$), then $-v_\varpi(x_p) \le 2$ and $-v_\varpi(y_p) \le 2$;
   - if $\tau_p|_{F_b}$ is non-constant ($\rho_{F_b} = 2$), then $-v_\varpi(y_p) \le 2$, $-v_\varpi(x_p) \le 2$, and $-v_\varpi(x_b) \le 2$;
   - if $\tau_p|_{F_b} \equiv \tau_p|_{N_p} \equiv \tau_{p,0}$ are equal constants, then $\alpha_b x_b = t|_{F_b} - t|_{N_p} \in \{0, \pm 1\}$, so $-v_\varpi(x_b) \le 0$;
   - if $\tau_p|_{F_b} \equiv \pm i \tau_{p,0}$ are orthogonal constants, then $(1 \pm i)\gamma_p x_p \pm i\alpha_b x_b = t|_{F_b} \pm i t|_{N_p} \in R$, so $-v_\varpi(x_p) \le \max(0, -v_\varpi(x_b)) + 1$.
2. **(Exact halving recursion and sibling congruence on propagating edges):** On every propagating edge $(p, b) \in E_{\mathrm{prop}}(t)$, $t|_{N_p} \equiv n_p \in \{0,1\}$ and $t|_{F_b} \equiv g_b \in \{0,1\}$ are constant, and
   $$\gamma_p x_p = \frac{1}{2}(n_p + g_b - \alpha_b x_b), \qquad \tau_{p,0} y_p = \frac{1}{2}(n_p - g_b + \alpha_b x_b).$$
   For any two propagating children $b, b' \in \mathrm{ch}_{\mathrm{prop}}(p)$, $\alpha_b x_b - \alpha_{b'} x_{b'} = g_b - g_{b'} \in \{0, \pm 1\} \subset R$, and $\max(-v_\varpi(x_p), -v_\varpi(y_p)) \le \max(0, -v_\varpi(x_b)) + 2$.
3. **(Decomposition into propagating subtrees):** Deleting all edges where $\rho_{N_p} = 2$, $\rho_{F_b} = 2$, or $\tau_p|_{F_b} \equiv \tau_p|_{N_p}$ decomposes $\mathcal{F}$ into vertex-disjoint propagating subtrees $\mathcal{T}_1, \dots, \mathcal{T}_m$. Every terminal node $u$ of $\mathcal{T}_r$ has $-v_\varpi(x_u), -v_\varpi(y_u) \le 2$, and by upward induction along $\mathcal{T}_r$,
   $$e(B, t) \le 2 \max_{1 \le r \le m} \mathrm{height}(\mathcal{T}_r) + 2.$$

## Description

Theorem 2.3 of `attacks/round30-structure/27-referee23-poset-01-depth.md`. Extends the block-coordinate recursion `S0923` to arbitrary coordinate-free bridge forests (`S2200`) by combining it with `S2126`: any block or bridge that violates cell-constancy (having $\rho_{N_p} = 2$ or $\rho_{F_b} = 2$) is pinned at local depth $\le 2$ (`S2124`, `S2122`), acting as a depth firewall that splits the bridge forest into independent propagating subtrees $\mathcal{T}_r$ on which cell-constancy holds automatically.

## Evidence

- `attacks/round30-structure/27-referee23-poset-01-depth.md` §2.2 (Theorem 2.3).

## History

- 2026-10-14 created in round 30 by route 27.
- 2026-10-30 Needs depth at most 2 on rank-2 cells, kept in S4190. attacks/round36-referee/Y3-report.md.
- 2026-10-31 Clause 1 cites route 23 Theorem 2.3 items 1-3, which is S4253 on S2200; pinning at s(2)=2 is in S4252. attacks/round36-referee/Y9-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
