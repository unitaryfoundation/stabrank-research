---
id: S2124
aliases: [S2124]
kind: theorem
title: "Pinned-Piece Theorem: local independence pins piece valuation"
status: refuted
priority: high
date: 2026-10-14
round: attacks/round30-structure
uses: [S0100, S0420, S2100, S2120]
assumes: []
concludes: []
related: [S1904, S2121, S2122, S2123, S2125, S2126, S2130, S4252]
proofs: [attacks/round30-structure/23-cell-01-rank.md]
referees: [attacks/round30-structure/27-referee23-poset-01-depth.md]
superseded_by: S4252
tags: [valuation-pinning, local-kernel, cell-closure, glue-rank, zero-one-target]
statement_sha: 3a94c62498a5e572
---

## Statement

Let $B = (s_1, \dots, s_M)$ be an $M$-tuple of stabilizer pieces, $t = \sum_{l=1}^M b_l s_l \in V \cap R^{2^n}$ any integral vector, and for each realised cell $T \in \mathcal{T}$ let $N_T = (\tau_l(x))_{x \in C_T, l \in T}$,
$$K_T = \bigcup_{\kappa \in \ker_K(N_T)} \mathrm{supp}(\kappa) = \big\{l \in T : s_l|_{C_T} \in \mathrm{span}_K\{s_m|_{C_T} : m \in T \setminus \{l\}\}\big\},$$
and $\epsilon_T(V, t) = \min\{e \ge 0 : \varpi^e t|_{C_T} \in \Lambda_T\} \le s(\rho_T) \le s(\min(|T|, |C_T|))$. Define $e_{\mathrm{loc}}(t) = \max_{T \in \mathcal{T}} \epsilon_T(V, t) \le e(B^{\mathrm{cell}}) \le s(\mu)$.

1. **(Pinning on locally independent coordinates):** If a piece $l \in [M]$ belongs to $T \setminus K_T$ on at least one realised cell $T \in \mathcal{T}$, then its coefficient $b_l$ is uniquely determined by $t|_{C_T}$ and satisfies
   $$-v_\varpi(b_l) \le \epsilon_T(V, t) \le s(\rho_T) \le e(B^{\mathrm{cell}}) \le s(\mu).$$
   In particular:
   - if $C_{\{l\}} \ne \emptyset$ ($T = \{l\}$), then $-v_\varpi(b_l) = 0$, i.e. $b_l \in R$;
   - if $l \in T$ on a $2$-way cell $T = \{l, l'\}$ where $s_l|_{C_T}, s_{l'}|_{C_T}$ are linearly independent ($\rho_T = 2$), then $-v_\varpi(b_l) \le \epsilon_T(V, t) \le s(2) = 2$ ($2 b_l \in R$).
2. **(Every deep piece lies in the local kernel on every cell):** Every piece $l \in [M]$ with $-v_\varpi(b_l) > e_{\mathrm{loc}}(t)$ (and in particular every piece with $-v_\varpi(b_l) > e(B^{\mathrm{cell}})$) satisfies
   $$l \in K_T \qquad \text{for EVERY realised cell } T \in \mathcal{T} \text{ with } l \in T.$$
   Consequently, on every cell $C_T \subseteq A_l$, $\delta_T = |T| - \rho_T \ge 1$ and $|K_T| \ge 2$.
3. **(Necessary condition for super-cell depth):** If $e(B, t) > e_{\mathrm{loc}}(t)$, then $\sum_{T \in \mathcal{T}} \delta_T \ge |\mathcal{T}_{\mathrm{deep}}| \ge 1$, where $\mathcal{T}_{\mathrm{deep}} = \{T \in \mathcal{T} : \exists l \in T \text{ with } -v_\varpi(b_l) > e_{\mathrm{loc}}(t)\}$.

## Notes

Theorem 2.1 of `attacks/round30-structure/23-cell-01-rank.md`. Explains at the cell level why depth above $e(B^{\mathrm{cell}})$ is purely a glue phenomenon (`S1904`): any piece whose restriction to a cell $C_T$ is linearly independent of the other pieces active on $C_T$ has its coefficient $b_l$ immediately pinned to depth $\le \epsilon_T(V, t) \le s(\rho_T)$.

## Evidence

Refuted in round 36: the counterexample is in `attacks/round36-referee/referee-N64.md`, under this card.

## History

- 2026-10-14 refereed Correct by round 30 route 27 (attacks/round30-structure/27-referee23-poset-01-depth.md Section 1.2.5): exact glue sequence and local kernel support pinning verified. Status set to refereed.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N64.md`): Wrong. Link $s(\rho_T)\le e(B^{\rm cell})$ is false: $(1,1),(1,i)$ give $2\le1$. "$-v(b_l)=0$" is false for $t=2s_1$. Pinning and clauses 2, 3 stand. |
- 2026-10-31 Referee N64: the link from s(rho_T) to e(B^cell) and the equality on private cells are false. Successor S4252 keeps the rest. attacks/round36-referee/Y9-report.md.
