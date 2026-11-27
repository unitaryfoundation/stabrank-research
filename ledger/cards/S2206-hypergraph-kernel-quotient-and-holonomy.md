---
id: S2206
aliases: [S2206]
kind: theorem
title: "Hypergraph Kernel Quotient Exponent and Corank-1 Cycle Holonomy Theorem"
status: refereed
priority: archived
date: 2026-10-14
round: attacks/round30-structure
uses: [S0100, S0164, S0420, S2100, S2120, S2125, S2204, S4252]
assumes: []
concludes: []
related: [S1908, S2130, S2205, S4212]
proofs: [attacks/round30-structure/27-referee23-poset-01-depth.md]
referees: [attacks/round31-argon/15-referee-round30-waves22-31.md]
superseded_by: 
tags: [cell-hypergraph, local-kernel, smith-normal-form, cycle-holonomy, glue-exponent, round30]
lean:
statement_sha: 0687211dc06fee0d
---

## Statement

Let $B = (s_1, \dots, s_M)$ be a linearly independent stabilizer basis of $V \subseteq K^{2^n}$, and for each realised cell $T \in \mathcal{T}$ let $Q_T : R^T \twoheadrightarrow R^T / \ker_R(N_T) \cong \Lambda_T$ be the canonical quotient map onto the torsion-free $R$-module $R^T / \ker_R(N_T)$ of rank $\rho_T$ (`S2125`). Let $\pi_T : R^M \twoheadrightarrow R^T$ be the coordinate restriction map, and define the injective **global kernel-quotient homomorphism**
$$\mathcal{Q} := \bigoplus_{T \in \mathcal{T}} (Q_T \circ \pi_T) : R^M \hookrightarrow \bigoplus_{T \in \mathcal{T}} \big(R^T / \ker_R(N_T)\big).$$

1. **(Universal Smith bound on inter-cell glue depth):** Let $d_1(\mathcal{Q}) \mid \dots \mid d_M(\mathcal{Q})$ be the Smith invariant factors of $\mathcal{Q}$ over the PID $R$, and set $e_{\mathrm{glue}}(B) := v_\varpi(d_M(\mathcal{Q}))$. Then for every integral target $t \in L_V$, the excess depth $\Delta e = e(B, t) - e_{\mathrm{loc}}(t)$ above the local cell depth $e_{\mathrm{loc}}(t) = \max_{T \in \mathcal{T}} \epsilon_T(V, t)$ satisfies
   $$e(B, t) - e_{\mathrm{loc}}(t) \le e_{\mathrm{glue}}(B), \qquad e(B, t) \le e_{\mathrm{loc}}(t) + e_{\mathrm{glue}}(B) \le e(B^{\mathrm{cell}}) + e_{\mathrm{glue}}(B).$$
2. **(Corank-1 hypergraph cycle holonomy bound):** Let $T_1, \dots, T_r \in \mathcal{T}$ ($r \ge 2$, $T_{r+1} := T_1$) be a cycle of realised cells of local corank $\delta_{T_j} = |T_j| - \rho_{T_j} = 1$, with primitive kernel generators $\ker_R(N_{T_j}) = R \cdot \kappa^{(j)}$ ($\kappa^{(j)} \in R^{T_j}$, $v_\varpi(\kappa^{(j)}) = 0$), linked along shared pieces $l_j \in T_j \cap T_{j+1}$. For $g = \varpi^e b \in R^M$, `S2125` gives $g|_{T_j} \equiv \lambda_j \kappa^{(j)} \pmod{\varpi^{\Delta e} R^{T_j}}$ ($\lambda_j \in R$) and the transport congruences $\kappa^{(j+1)}_{l_j} \lambda_{j+1} \equiv \kappa^{(j)}_{l_j} \lambda_j \pmod{\varpi^{\Delta e} R}$. If $\kappa^{(j+1)}_{l_j} \in R^\times$ for all $1 \le j \le r$ and the cycle holonomy determinant
   $$\Delta_{\mathrm{hol}}(T_1, \dots, T_r) := \prod_{j=1}^r \kappa^{(j+1)}_{l_j} - \prod_{j=1}^r \kappa^{(j)}_{l_j} \in R$$
   is non-zero, then every piece $l \in T_1$ with $\kappa^{(1)}_l \in R^\times$ has its excess depth pinned at
   $$-v_\varpi(b_l) - e_{\mathrm{loc}}(t) \le v_\varpi\big(\Delta_{\mathrm{hol}}(T_1, \dots, T_r)\big).$$

## Description

Theorem 3.3 of `attacks/round30-structure/27-referee23-poset-01-depth.md`. Generalizes the 2-Way Cell Cycle Holonomy Theorem (`S2204`) and the Loopy Bridge-Pseudoforest Self-Pinning Theorem (`S2205`) to arbitrary loopy cell hypergraphs $\mathcal{T}$ via the Saturated Local Kernel Theorem (`S2125`). Excess depth above $e_{\mathrm{loc}}(t)$ is bounded globally by the largest Smith invariant factor $v_\varpi(d_M(\mathcal{Q}))$ of the local-kernel quotient map, and locally around any cycle of corank-1 cells by the valuation of the cycle holonomy determinant $\Delta_{\mathrm{hol}}$.

## Evidence

- `attacks/round30-structure/27-referee23-poset-01-depth.md` §3.3 (Theorem 3.3, Remark 3.4).

## History

- 2026-10-14 created in round 30 by route 27.
- 2026-10-31 Edge S0165 dropped: route 27 Thm 3.3 uses S2125 only and no carry; see attacks/round36-referee/Y5-report.md.
- 2026-10-31 Takes notation and the bound on e_loc from the preamble, kept in S4252. attacks/round36-referee/Y9-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
