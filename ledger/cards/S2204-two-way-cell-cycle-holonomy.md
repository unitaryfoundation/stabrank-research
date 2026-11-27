---
id: S2204
aliases: [S2204]
kind: theorem
title: "2-Way Cell Cycle Holonomy Theorem for loopy 2-way overlap graphs"
status: refereed
priority: archived
date: 2026-10-14
round: attacks/round30-structure
uses: [S0001, S0100, S2120, S4190]
assumes: []
concludes: []
related: [S0925, S2125, S2205, S2206, S4251]
proofs: [attacks/round30-structure/27-referee23-poset-01-depth.md]
referees: [attacks/round31-argon/15-referee-round30-waves22-31.md]
superseded_by: 
tags: [cycle-holonomy, monodromy, two-way-cell, valuation-pinning, mode-fusion, zero-one-target, round30]
lean:
statement_sha: f2a737d09df18259
---

## Statement

Let $t = \sum_{l=1}^M b_l s_l \in V \cap \{0,1\}^{2^n}$, and let $\gamma = (l_1, l_2, \dots, l_r, l_1)$ ($r \ge 3$, $l_{r+1} := l_1$) be a cycle of pieces such that every consecutive pair $e_j = \{l_j, l_{j+1}\}$ ($1 \le j \le r$) has a non-empty realised 2-way cell $C_{e_j} \ne \emptyset$ of local rank $\rho_{e_j} = 1$ with constant phase ratio $\tau_{l_{j+1}}|_{C_{e_j}} = \omega_{j, j+1} \tau_{l_j}|_{C_{e_j}}$ ($\omega_{j, j+1} \in \mu_4$; by `S2122`, $\rho_{e_j} = 1$ holds automatically on every realised 2-way cell in the deep subgraph $\mathcal{G}_2^{\mathrm{deep}}(t)$ of pieces with $-v_\varpi(b_l) > 2$). Set $\mu_j := -\omega_{j, j+1}^{-1} \in \mu_4$, $\zeta_j := \prod_{m=1}^{j-1} \mu_m \in \mu_4$ ($\zeta_1 = 1$), and define the **cycle holonomy**
$$\mathrm{Hol}(\gamma) := \zeta_{r+1} = \prod_{j=1}^r \big(-\omega_{j, j+1}^{-1}\big) \in \mu_4.$$
On each cell $C_{e_j}$, write $b_{l_j} + \omega_{j, j+1} b_{l_{j+1}} = \eta_j \in \{0\} \cup \mu_4$ (`S2122`(1): $\eta_j = 0$ on cancellation cells $t|_{C_{e_j}} \equiv 0$, and $\eta_j = \tau_{l_j}|_{C_{e_j}}^{-1} \in \mu_4$ on constant-sum cells $t|_{C_{e_j}} \equiv 1$). Then:

1. **(Global cycle monodromy equation):** For every $1 \le j \le r$, $b_{l_j} = \zeta_j \big(b_{l_1} - \sum_{m=1}^{j-1} \zeta_m^{-1} \eta_m\big) \equiv \zeta_j b_{l_1} \pmod R$, and closing the cycle at $j = r + 1$ gives
   $$\big(1 - \mathrm{Hol}(\gamma)\big) b_{l_1} = -\mathrm{Hol}(\gamma) \sum_{m=1}^r \zeta_m^{-1} \eta_m \in R.$$
2. **(Non-trivial holonomy $\mathrm{Hol}(\gamma) \ne 1$ blocks depth $> 2$ on the entire component):** Suppose $\mathrm{Hol}(\gamma) \in \{-1, i, -i\}$.
   - **(2a) Pure cancellation cycle ($\eta_1 = \dots = \eta_r = 0$):** $(1 - \mathrm{Hol}(\gamma)) b_{l_1} = 0$ with $1 - \mathrm{Hol}(\gamma) \ne 0$, forcing $b_{l_1} = b_{l_2} = \dots = b_{l_r} = 0$.
   - **(2b) General rank-1 cycle:** Every piece $l$ in the rank-1 2-way connected component of $\gamma$ is pinned at
     $$-v_\varpi(b_l) \le v_\varpi\big(1 - \mathrm{Hol}(\gamma)\big) \le 2 \qquad (\text{and } \le 1 \text{ if } \mathrm{Hol}(\gamma) = \pm i,\ \text{or if } \mathrm{Hol}(\gamma) = -1 \text{ and } \#\{m : \eta_m \ne 0\} \text{ is even}).$$
     In particular, **every cycle in the deep 2-way overlap graph $\mathcal{G}_2^{\mathrm{deep}}(t)$ must have trivial holonomy $\mathrm{Hol}(\gamma) = +1$**.
3. **(Trivial holonomy $\mathrm{Hol}(\gamma) = +1$ forces constant-sum cancellation and 1D mode fusion):** Suppose $\mathrm{Hol}(\gamma) = +1$.
   - **(3a) Constant-sum parity obstruction:** $\sum_{m=1}^r \zeta_m^{-1} \eta_m = 0$, so the number of constant-sum cells along $\gamma$ is even (with $+1$s cancelling $-1$s and $+i$s cancelling $-i$s).
   - **(3b) Exact 1D mode fusion on cancellation cycles ($\eta_1 = \dots = \eta_r = 0$):** All $r$ coefficients lock to a single scalar $b_0 = b_{l_1}$ via $b_{l_j} = \zeta_j b_0$, fusing the cycle sum into $\sum_{j=1}^r b_{l_j} s_{l_j} = b_0 S_\gamma$, where $S_\gamma := \sum_{j=1}^r \zeta_j s_{l_j}$ vanishes identically on all $r$ 2-way cells $C_{\{l_j, l_{j+1}\}}$.

## Description

Theorem 3.1 of `attacks/round30-structure/27-referee23-poset-01-depth.md`. Establishes that 2-way overlap cycles among deep pieces ($-v_\varpi(b_l) > 2$) cannot create independent degrees of freedom: parallel transport along the rank-1 2-way cells (`S2122`) either produces a non-trivial holonomy $\mathrm{Hol}(\gamma) \ne 1$ that immediately pins the entire connected component to depth $\le 2$ (or $b_{l_j} = 0$), or else ($\mathrm{Hol}(\gamma) = +1$) locks all $r$ pieces on a cancellation cycle into a single 1-dimensional fused vector $S_\gamma$ whose 2-way cycle cells vanish identically.

## Evidence

- `attacks/round30-structure/27-referee23-poset-01-depth.md` §3.1 (Theorem 3.1).

## History

- 2026-10-14 created in round 30 by route 27.
- 2026-10-30 Needs item 1 and rank 1 on deep cells, kept in S4190. attacks/round36-referee/Y3-report.md.
- 2026-10-31 Neither is invoked: route 27 Theorem 3.1 rests on S4190; S2121 appears only in a remark the sealed text omits. attacks/round36-referee/Y9-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
