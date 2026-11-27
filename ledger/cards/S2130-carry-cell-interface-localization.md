---
id: S2130
aliases: [S2130]
kind: theorem
title: "Cell structure and interface localization of valuation-class carries"
status: refereed
priority: archived
date: 2026-10-14
round: attacks/round30-structure
uses: [S0100, S0164, S2100, S2120, S4190, S4252]
assumes: []
concludes: []
related: [S2125, S2131, S4212]
proofs: [attacks/round30-structure/23-cell-01-rank.md]
referees: [attacks/round30-structure/27-referee23-poset-01-depth.md]
superseded_by:
tags: [carry-recursion, valuation-filtration, interface-cell, local-cell-exponent, zero-one-target]
statement_sha: 317b925fb6b9e712
---

## Statement

Let $t = \sum_{l=1}^M b_l s_l \in V \cap \{0,1\}^{2^n}$ have presented depth $e \ge 1$ and local cell depth $e_{\mathrm{loc}} = \max_{T \in \mathcal{T}} \epsilon_T(V, t) \le e(B^{\mathrm{cell}})$. Set $g_l = \varpi^e b_l \in R$, and for $0 \le j < e$ let $W_j = \{l \in [M] : v_\varpi(g_l) \le j\}$ and $c_j = \varpi^{-(j+1)} \sum_{l \in W_j} g_l s_l \in V_{W_j} \cap R^{2^n}$ be the valuation-prefix carry of `S0165`. For each cell $T \in \mathcal{T}$, write $S = T \cap W_j$ and $U = T \setminus W_j$, with $V_S(C_T) = \mathrm{span}_K \{s_l|_{C_T} : l \in S\}$, $\Lambda_S(C_T) = \mathrm{span}_R \{s_l|_{C_T} : l \in S\}$, and similarly $V_U(C_T), \Lambda_U(C_T)$.

1. **(Dual representation of $c_j$):** On $\mathbb{F}_2^n$,
   $$c_j = \varpi^{-(j+1)} \sum_{l \in W_j} g_l s_l = \varpi^{e - (j+1)} t - \sum_{m \notin W_j} \tilde{g}_m s_m, \qquad \tilde{g}_m := \varpi^{-(j+1)} g_m \in R.$$
   In particular, on every **pure-$W_j$ cell** $C_T$ ($T \subseteq W_j$), $c_j|_{C_T} = \varpi^{e - (j+1)} t|_{C_T} \in \{0,\ \varpi^{e - (j+1)}\}^{C_T}$.
2. **(Zero local cell exponent on pure-$W_j$ cells above $e_{\mathrm{loc}}$):** If $j < e - e_{\mathrm{loc}}$, then on every pure-$W_j$ cell $C_T$ ($T \subseteq W_j$):
   - $\delta_T = |T| - \rho_T \ge 1$ and $T = K_T$ (`S2124`);
   - $c_j|_{C_T} \in \varpi^{e - (j+1) - \epsilon_T(V, t)} \Lambda_T \subseteq \Lambda_T$, so the local cell exponent of $c_j$ on $C_T$ is zero: $\epsilon_T(V_{W_j}, c_j) = 0$;
   - if $|T| = 2$ and $j \le e - 3$, then $\rho_T = 1$ (`S2122`), so $c_j|_{C_T}$ is constant on $C_T$ ($= 0$ on cancellation cells, $= \varpi^{e-(j+1)}\mathbf{1}_{C_T}$ on constant-sum cells).
3. **(Interface intersection law):** If $j < e - e_{\mathrm{loc}}$, then on every **interface cell** $C_T$ ($S = T \cap W_j \ne \emptyset$ and $U = T \setminus W_j \ne \emptyset$),
   $$c_j|_{C_T} \in \Lambda_S(C_T) + \big( V_S(C_T) \cap \Lambda_U(C_T) \big).$$
   In particular, if $V_S(C_T) \cap V_U(C_T) = \{0\}$, then $c_j|_{C_T} \in \varpi^{e - (j+1) - \epsilon_T(V,t)} \Lambda_S(C_T) \subseteq \Lambda_S(C_T)$ has local cell exponent $0$ on $C_T$. Thus $c_j|_{C_T} \notin \Lambda_S(C_T)$ can occur **only on interface cells where $V_S(C_T) \cap V_U(C_T) \ne \{0\}$**.

## Notes

Theorem 3.1 of `attacks/round30-structure/23-cell-01-rank.md`. Shows that for $j < e - e_{\mathrm{loc}}$, the carry $c_j$ of `S0165` has zero local cell depth on all pure-$W_j$ cells and on all interface cells without cross-kernel between $W_j$ and $[M] \setminus W_j$, localizing all residual depth of $c_j$ to cross-dependent interface cells.

## History

- 2026-10-14 refereed Correct by round 30 route 27 (attacks/round30-structure/27-referee23-poset-01-depth.md Section 1.2.8): carry cell interface localization verified. Status set to refereed.
- 2026-10-30 Clause 2 needs rank 1 at depth at least 3 and (1a), (1b), kept in S4190. attacks/round36-referee/Y3-report.md.
- 2026-10-31 Edge S0165 dropped: proof splits $\sum g_ls_l=\varpi^et$; the carry is S0164's, S0165 is a label; see attacks/round36-referee/Y5-report.md.
- 2026-10-31 Clause 2 needs T = K_T and the preamble, both kept in S4252. attacks/round36-referee/Y9-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
