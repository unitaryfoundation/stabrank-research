---
id: S2843
aliases: [S2843]
kind: theorem
title: "Z4-Quadratic Phase Laws on Affine Planes and Cubes and Symplectic Phase-Atom Reflection on Deep Cells"
status: refuted
priority: high
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
agent: 28
uses: [S2240, S2242, S2401, S2403, S3801]
assumes: []
concludes: []
related: [S0351, S0622, S2149, S4150]
proofs: [attacks/round31-argon/28-affine-plane-3point-protrusion-k3-k5.md#thm-41, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
tags: [dicke, z4-quadratic-phase, symplectic-form, phase-atom-reflection, deep-3-cell, round31]
superseded_by: S4150
statement_sha: 7da37a00791cee3c
---

## Statement

1. **(Exact 2D Affine-Plane and 3D Affine-Cube $\mathbb{Z}_4$-Phase Identities):** Let $\tau_l(x) = \kappa_l i^{q_l(x)}$ be a stabilizer phase on an affine flat $A_T \subseteq \mathbb{F}_2^n$, where $q_l(x) \equiv c_0^{(l)} + \sum_{i=1}^n a_i^{(l)} x_i + 2\sum_{1 \le i < j \le n} B_{ij}^{(l)} x_i x_j \pmod 4$ with associated symmetric $\mathbb{F}_2$-bilinear form $\widetilde{B}_l(u, v) := \sum_{i=1}^n (a_i^{(l)} \bmod 2) u_i v_i + \sum_{1 \le i < j \le n} B_{ij}^{(l)}(u_i v_j + u_j v_i) \pmod 2$.
   - **2D Affine Plane Law:** For any $x_1, x_2, x_3 \in A_T$ with $y = x_1 + x_2 + x_3 \in A_T$:
     $$q_l(x_1 + x_2 + x_3) \equiv q_l(x_2) + q_l(x_3) - q_l(x_1) + 2\widetilde{B}_l(x_2 + x_1, x_3 + x_1) \pmod 4,$$
     $$\tau_l(x_1 + x_2 + x_3) = (-1)^{\widetilde{B}_l(x_2 + x_1, x_3 + x_1)} \frac{\tau_l(x_2)\tau_l(x_3)}{\tau_l(x_1)}.$$
   - **3D Affine Cube Law:** For any $x_0 \in A_T$ and $u_1, u_2, u_3 \in \operatorname{dir}(A_T)$, the third finite difference of $q_l \pmod 4$ vanishes identically:
     $$\sum_{\epsilon \in \{0, 1\}^3} (-1)^{|\epsilon|} q_l(x_0 + \epsilon_1 u_1 + \epsilon_2 u_2 + \epsilon_3 u_3) \equiv 0 \pmod 4, \qquad \prod_{\epsilon \in \{0, 1\}^3} \tau_l(x_0 + \epsilon \cdot u)^{(-1)^{|\epsilon|}} = 1.$$
     On any 4-sunflower cube $F_4 = \operatorname{aff}_{\mathbb{F}_2}(x_1, x_2, x_3, x_4) = \{x_1, \dots, x_4, y_1, \dots, y_4\} \subseteq A_T$ ($y_i = \sum_{j \ne i} x_j$), $\tau_l(x_4)\tau_l(y_1)\tau_l(y_2)\tau_l(y_3) = \tau_l(x_1)\tau_l(x_2)\tau_l(x_3)\tau_l(y_4)$.
2. **(Symplectic Phase-Atom Reflection and Flat-Atom Dichotomy on Deep 2-Cells and 3-Cells):** Let $T \subseteq H_{\mathrm{deep}}$ be a deep 2-cell ($e_1 = e_2 \ge e_{\mathrm{sh}} + 3$, `S2242`) or a deep 3-cell in Regime A ($\delta \ge 3, e_1 \ge e_{\mathrm{sh}} + 3$) or Regime B ($\delta = 2, e_3 \ge e_{\mathrm{sh}} + 2$) of `S2401`, so that $\Omega_T := C_T^{\mathrm{deep}} \setminus U_{\le T_*} \subseteq Q_{12}(\zeta_*)$ for a single leader-pair phase atom $Q_{12}(\zeta_*) = \{x \in A_T : \omega_{12}(x) := \bar{\tau}_{l_1}(x)\tau_{l_2}(x) = \zeta_*\}$. Let $B_{12} := \widetilde{B}_{l_2} - \widetilde{B}_{l_1}$ on $\operatorname{dir}(A_T)$ and $F_* := \operatorname{aff}_{\mathbb{F}_2}(\Omega_T) \subseteq H_{12}^{\mathrm{even}}$. Then for any $x_1, x_2, x_3 \in \Omega_T$:
   $$\omega_{12}(x_1 + x_2 + x_3) = (-1)^{B_{12}(x_2 + x_1, x_3 + x_1)} \zeta_* \in \{\zeta_*, -\zeta_*\} \subseteq H_{12}^{\mathrm{even}}.$$
   Consequently:
   - $y = x_1 + x_2 + x_3$ is completely disjoint from all $\delta = 1$ deep 3-cells $C_{\{l_1, l_2, l'\}}^{\mathrm{deep}} \setminus U_{\le T_*}$ (`S2403`);
   - Whenever $B_{12}(x_2 + x_1, x_3 + x_1) = 1$, $\omega_{12}(y) = -\zeta_* \notin Q_{12}(\zeta_*)$, forcing $y \notin \Omega_T$ and hence $y \in \bigcup_{l' \notin T} (B_{l'} \cap F_*)$ (covered by codimension-$\ge 2$ punctures of $F_*$);
   - Either $B_{12}|_{\operatorname{dir}(F_*)} \equiv 0$ and $F_* \subseteq Q_{12}(\zeta_*)$ (flat-atom regime), or $B_{12}|_{\operatorname{dir}(F_*)} \not\equiv 0$ of even symplectic rank $2s \ge 2$ and $|Q_{12}(-\zeta_*) \cap F_*| = (2^{-1} \mp 2^{-s-1})|F_*| \ge \frac{1}{4}|F_*| \subseteq F_* \setminus \Omega_T$, forcing $\sum_{l' \notin T} 2^{-\operatorname{codim}_{F_*}(B_{l'} \cap F_*)} \ge \frac{1}{4}$.

## Description

Establishes the exact $\mathbb{Z}_4$-quadratic phase law on 2D affine planes $P(x_1, x_2, x_3)$ and 3D affine cubes $Q(x_0; u_1, u_2, u_3)$ inside $A_T$, accounting for the diagonal bit-carry term $(a_i^{(l)} \bmod 2) u_i v_i$ in $\widetilde{B}_l(u, v)$, and combines it with the single-atom confinement theorems `S2242` and `S2401` on deep 2-cells and 3-cells.

## Evidence

Proved in `attacks/round31-argon/28-affine-plane-3point-protrusion-k3-k5.md` Section 4 (Theorem 4.1).

Refuted in round 36: the counterexample is in `attacks/round36-referee/referee-N12.md`, under this card.

## History

- 2026-10-22: Created in Round 31 Wave 2 (branch `argon`) by Agent 28.
- 2026-10-30 attacks/round35-repair/W2-B-report.md: hull punctures of codimension $\ge2$, and Kraft sum $\ge\frac14$ from the identity on $F_*$.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N12.md`): Wrong. Explicit $n=3$, $k=2$ deep 2-cell: $B_{12}$ has rank 2 and $|Q_{12}(-\zeta_*)\cap F_*|=\frac12|F_*|$, not $(\frac12\mp\frac14)|F_*|$. Balanced case is missed. |
- 2026-10-30 Exact density fails: $n=3$, $k=2$ deep 2-cell with density $\frac12$ (attacks/round36-referee/referee-N12.md); the rest stands in S4150; attacks/round36-referee/Z8-report.md.
