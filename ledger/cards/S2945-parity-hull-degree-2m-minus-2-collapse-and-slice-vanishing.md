---
id: S2945
aliases: [S2945]
slug: parity-hull-degree-2m-minus-2-collapse-and-slice-vanishing
kind: theorem
title: Parity-hull Reed-Muller degree 2(m-1) collapse and point-anchored slice vanishing for general m-cells
status: refuted
priority: high
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S2140, S2142, S2344, S2420, S2620, S2621, S2683, S2800, S2940]
assumes: []
concludes: []
related: [S2108, S2149]
proofs: [attacks/round31-argon/33-zero-crosstalk-4cell-extension-k5-k7.md]
referees: []
tags: [reed-muller, degree-collapse, parity-hull, slice-vanishing, general-m, round31, wave3]
superseded_by: S3841
statement_sha: cb7d0a148f72cff6
---

## Statement

Let $T \subseteq H$ be any non-empty subset of size $|T| = m \ge 2$, let $a \in W_T$, and let $F \subseteq A_{T,a}$ be any non-empty affine subflat of the relative affine-phase flat $A_{T,a}$ (in particular, $F = F_*(T,a) = \mathrm{aff}_{\mathbb{F}_2}(\Omega_{T,a}^\circ)$ or any unpunctured $d_0$-subflat $W \subseteq \Omega_{T,a}^\circ$). Let $g_T^H(x) := \sum_{l \in T} c_l \tau_l(x)$ ($c_l \in \mathbb{C}$) and $\rho_T(F) := \dim_{\mathbb{C}}\mathrm{span}\{\tau_l|_F : l \in T\} \le m$. Then:

1. (**Identical vanishing of relative linear-phase rank and degree $\le 2(m-1)$ collapse on $F \subseteq A_{T,a}$**) On $F \subseteq A_{T,a}$, the relative linear-phase rank satisfies $r_{\lambda, \mathrm{rel}}(T, F) = 0$ identically. Consequently, by `S2620`(1), for every $\mu_4$-invariant subset $\mathcal{S} \subseteq \mathbb{C}$ (in particular $\mathcal{S} = \mathbb{C} \setminus \{0\}$ for $P_T^{\ne 0}(x) = \mathbf{1}_{g_T^H(x) \ne 0}$, and $\mathcal{S} = \mathbb{C} \setminus \varpi^{-e_{\mathrm{sh}}} R$), the indicator $P_{T, \mathcal{S}}|_F : F \to \mathbb{F}_2$ is an $\mathbb{F}_2$-polynomial on $F$ of degree
   $$\deg_{\mathbb{F}_2}\!\big(P_{T, \mathcal{S}}\big|_F\big) \le 2\big(\rho_T(F) - 1\big) \le 2(m - 1),$$
   strictly improving the $3(m-1)$ bound on $A_T$ (`S2620`) by $m - 1$ for every $m \ge 2$. Furthermore, if $r$ disjoint pairs $\{l_{2j-1}, l_{2j}\} \subseteq T$ ($1 \le r \le \lfloor m/2\rfloor$) have proportional phases $\tau_{l_{2j}}|_F = \pm \zeta_j \tau_{l_{2j-1}}|_F$ on $F$ (as holds with $r = 1$ in `S2344`(3) and $r \in \{1, 2\}$ in `S2683`(3b)), then $\rho_T(F) \le m - r$ and
   $$\deg_{\mathbb{F}_2}\!\big(P_{T, \mathcal{S}}\big|_F\big) \le 2(m - r - 1)$$
   (specifically, for $m = 4$: $\deg \le 6$ generically, $\deg \le 4$ for $r = 1$, and $\deg \le 2$ for $r = 2$).

2. (**Point-anchored unpunctured slice vanishing on deep $m$-cells**) Suppose $e_{\mathrm{sh}} = 0$ and $W \subseteq (C_T^H \setminus U_{\le T_*}) \cap A_{T,a}$ is an unpunctured $d_0$-dimensional affine flat inside a full-web $m$-cell parity fibre. If
   $$2^{d_0 - 2(\rho_T(W) - 1)} > D_k(d_0)$$
   (where $D_k(d_0) = \sum_{j=0}^{\lfloor k/2\rfloor}\binom{k}{2j}\binom{d_0-k+j}{j}$ is the exact flat-slice maximum of `S2140`), then $g_T^H|_W \equiv 0$ identically on $W$ and $W \cap \Lambda_k = \emptyset$. In particular, at $m = 4$ ($|T| = 4$), $W \cap \Lambda_k = \emptyset$ holds on every unpunctured $d_0$-slice $W \subseteq \Omega_{T,a}^\circ$ as soon as:
   - **At $k = 3$:** $d_0 \ge 11$ generically ($\deg \le 6$), $d_0 \ge 9$ for $r=1$ ($\deg \le 4$), and $d_0 \ge 6$ for $r=2$ ($\deg \le 2$);
   - **At $k = 5$:** $d_0 \ge 15$ generically ($\deg \le 6$), $d_0 \ge 13$ for $r=1$ ($\deg \le 4$), and $d_0 \ge 9$ for $r=2$ ($\deg \le 2$);
   - **At $k = 7$:** $d_0 \ge 19$ generically ($\deg \le 6$), $d_0 \ge 16$ for $r=1$ ($\deg \le 4$), and $d_0 \ge 13$ for $r=2$ ($\deg \le 2$).

## Description

Combines `S2620` with the parity-subflat real-phase factorization `S2940`(4) to show that on any affine subflat $F \subseteq A_{T,a}$ (and in particular on the parity-fibre affine hull $F_*(T,a)$), the relative linear-phase rank $r_{\lambda,\mathrm{rel}}(T, F)$ vanishes identically, reducing the Reed–Muller degree of $P_T^{\ne 0}|_F$ from $3(m-1)$ to $2(m-1)$ for all $m \ge 2$ and arbitrary complex coefficients $c_l \in \mathbb{C}$, and to $2(m-r-1)$ when $r$ pairs anti-align.

## Evidence

Proved in `attacks/round31-argon/33-zero-crosstalk-4cell-extension-k5-k7.md` (Section 4, Theorem 4.2) and verified in `scripts/r31_33_zero_crosstalk_4cell_verify.py`.

Refuted in round 35: the counterexample is in `attacks/round35-repair/referee-R08.md`, under this card.

## History

- 2026-10-22: Created in Round 31 Wave 3 by Agent 33.
- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R08.md`): Wrong. (2) fails at $k=3$: $W$ three antidiagonal pairs, $\rho=1$, $2^3>D_3(3)=4$, yet $g\equiv1$ on $W$. The sealed $D_k$ formula is not in S2140 and is no slice bound. (1) is correct. |
- 2026-10-30 attacks/round35-repair/W2-D-report.md: Wrong; clause 1 is S3841, clause 2 false (R08); its correct form has a one-line proof and no user, so no card.
