---
id: S2781
aliases: [S2781]
kind: theorem
title: Relative-phase ANF degree reduction and two-cell quarter-support law on affine flats
status: refereed
priority: high
date: 2026-10-22
created: 2026-10-22
round: attacks/round31-argon
uses: [S0100, S2142, S4262]
assumes: []
concludes: []
related: [S0338, S0351, S2149, S2422, S2545, S2780, S2782, S2783]
proofs: [attacks/round31-argon/25-local-sl-punctured-kraft-slicing.md, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md, attacks/round36-referee/referee-N10.md]
superseded_by:
tags: [reed-muller, relative-phase, polynomial-degree, atom-density, cells, round31]
statement_sha: 1d3f099562c8f8e0
---

## Statement

Let $T \subseteq [M]$ be a non-empty set of stabilizer pieces of size $m = |T| \ge 1$, let $F \subseteq A_T = \bigcap_{l \in T} A_l$ be any non-empty affine flat of dimension $d = \dim F$, and let $g_T(x) := \sum_{l \in T} c_l \tau_l(x)$ ($c_l \in K = \mathbb{Q}(i)$) on $F$, with $K$-span dimension $\rho_T(F) := \dim_K \mathrm{span}\{\tau_l|_F : l \in T\} \le m$. Fix any reference piece $l_1 \in I_F(T)$ in a basis $I_F(T) \subseteq T$ ($|I_F(T)| = \rho_T(F)$).
1. **(Relative-Phase Atom Partition of Degree $\le 3(\rho_T(F) - 1) \le 3(|T| - 1)$):** For each $l \in I_F(T) \setminus \{l_1\}$, the relative phase $\tilde{\tau}_l(x) := \overline{\tau_{l_1}(x)}\tau_l(x) = \tilde{\kappa}_l i^{\tilde{\lambda}_l(x)}(-1)^{\tilde{q}_l(x)}$ on $F$ has $\deg_{\mathbb{F}_2}(\tilde{\lambda}_l) \le 1$ and $\deg_{\mathbb{F}_2}(\tilde{q}_l) \le 2$. Let $\tilde{r}_\lambda(T, F) := \dim_{\mathbb{F}_2}\mathrm{span}\{\tilde{\lambda}_l|_F - \tilde{\lambda}_l(x_0) : l \in I_F(T) \setminus \{l_1\}\} \le \rho_T(F) - 1 \le |T| - 1$. Then every relative-phase atom $\tilde{Q}_T(\tilde{\zeta}) := \{x \in F : \overline{\tau_{l_1}(x)}\tau_l(x) = \tilde{\zeta}_l \ \forall l \in I_F(T) \setminus \{l_1\}\}$ has indicator polynomial $\mathbf{1}_{\tilde{Q}_T(\tilde{\zeta})} : F \to \mathbb{F}_2$ of $\mathbb{F}_2$-degree at most
   $$\deg_{\mathbb{F}_2}\big(\mathbf{1}_{\tilde{Q}_T(\tilde{\zeta})}\big) \le 2\big(\rho_T(F) - 1\big) + \tilde{r}_\lambda(T, F) \le 3\big(\rho_T(F) - 1\big) \le 3(|T| - 1).$$
2. **(Degree $\le 3(|T| - 1)$ for $P_T^{\ne 0}$ and $P_T^{\mathrm{bad}}$):** For any integer $e_{\mathrm{sh}} \in \mathbb{Z}$, the non-zero indicator $P_T^{\ne 0}(x) := \mathbf{1}_{g_T(x) \ne 0}$ and the non-integrality indicator $P_T^{\mathrm{bad}}(x) := \mathbf{1}_{g_T(x) \notin \varpi^{-e_{\mathrm{sh}}} R}$ on $F$ satisfy
   $$\deg_{\mathbb{F}_2}\big(P_T^{\ne 0}\big) \le 2\big(\rho_T(F) - 1\big) + \tilde{r}_\lambda(T, F) \le 3(|T| - 1), \qquad \deg_{\mathbb{F}_2}\big(P_T^{\mathrm{bad}}\big) \le 2\big(\rho_T(F) - 1\big) + \tilde{r}_\lambda(T, F) \le 3(|T| - 1).$$
   In particular, if $P_T^{\ne 0} \not\equiv 0$ on $F$, then $|\mathrm{supp}(g_T|_F)| \ge 2^{d - (2(\rho_T(F)-1) + \tilde{r}_\lambda(T, F))} \ge 2^{d - 3(|T|-1)}$; and if $P_T^{\mathrm{bad}} \not\equiv 0$ on $F$, then $|\mathrm{supp}(P_T^{\mathrm{bad}})| \ge 2^{d - 3(|T|-1)}$.
3. **(Two-Cell Quarter-Support Law at $|T| = 2$):** When $|T| = 2$ ($T = \{l_1, l_2\}$), whenever $g_{\{l_1, l_2\}}|_F$ takes both $0$ and a non-zero value on $F$, the zero locus $\{x \in F : g_{\{l_1, l_2\}}(x) = 0\}$ is a single non-trivial relative-phase atom of size at most $\frac{3}{4}|F|$, so $|\mathrm{supp}(g_{\{l_1, l_2\}}|_F)| \ge \frac{1}{4}|F| = 2^{d - 2}$.

## Description

Sharpens the Reed–Muller degree bound of `S2142` and `S2421` from $3|T|$ to $3(|T|-1)$ for both $P_T^{\ne 0}$ and $P_T^{\mathrm{bad}}$ by dividing $g_T(x)$ by a reference phase $\tau_{l_1}(x) \in \mu_4 \subseteq R^\times$, which preserves support and $\varpi$-adic valuation while making the $l_1$ summand constant on $F$. At $|T| = 2$, combining this with the exact atom-density cap $\le 3/4$ (`S2341`) strengthens the support lower bound from $2^{d-6}$ to $2^{d-2}$.

## Evidence

- Proved in `attacks/round31-argon/25-local-sl-punctured-kraft-slicing.md` Section 2 (Theorem 2.1).
- Verified via exact fast Möbius ANF transform across $600$ random $\mathbb{Z}_4$-phase combinations in `scripts/r31_25_local_sl_kraft_slicing_verify.py`.

## History

- 2026-10-22: Created in Round 31 Wave 2 (Branch `argon`) by Agent 25.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N10.md`): Correct. Every clause re-derived: the atom degree count, invariance under the unit $\overline{\tau_{l_1}}$, and the two-cell atom argument. The $x_0$ in $\tilde r_\lambda$ is any point of $F$. |
- 2026-10-30 attacks/round36-referee/Z2-report.md: S2421 is listed but never invoked (attacks/round36-referee/referee-N10.md), only compared with; edge dropped.
- 2026-10-30 attacks/round36-referee/Z7-report.md: listed, never invoked (attacks/round36-referee/referee-N10.md).
- 2026-10-31 Clause 3 uses the $\frac34$ atom bound on a flat $F$, now S4262(1); see attacks/round36-referee/Y10-report.md.
