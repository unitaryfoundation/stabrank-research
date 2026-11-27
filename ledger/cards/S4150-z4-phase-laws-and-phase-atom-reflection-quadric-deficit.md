---
id: S4150
aliases: [S4150]
kind: theorem
title: Z4 phase laws on affine planes and cubes and phase-atom reflection on deep cells with quadric deficit at least 1/4
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round36-referee
uses: [S2240, S2242, S2403, S3801]
assumes: []
concludes: []
related: [S2843, S2842, S3360]
proofs: [attacks/round31-argon/28-affine-plane-3point-protrusion-k3-k5.md#thm-41, attacks/round36-referee/referee-N12.md]
referees: [attacks/round36-referee/referee-N34.md]
superseded_by:
tags: [round36, Dicke, z4-quadratic-phase, symplectic-form, phase-atom-reflection]
lean:
statement_sha: a8775de36ad74380
---

## Statement

1. **(Plane and cube laws.)** Let $\tau_l(x) = \kappa_l i^{q_l(x)}$ be a stabilizer phase on an affine flat $A_T \subseteq \mathbb{F}_2^n$, where $q_l(x) \equiv c_0^{(l)} + \sum_{i=1}^n a_i^{(l)} x_i + 2\sum_{1 \le i < j \le n} B_{ij}^{(l)} x_i x_j \pmod 4$, and let $\widetilde{B}_l(u, v) := \sum_{i=1}^n (a_i^{(l)} \bmod 2) u_i v_i + \sum_{1 \le i < j \le n} B_{ij}^{(l)}(u_i v_j + u_j v_i) \pmod 2$.
   - For any $x_1, x_2, x_3 \in A_T$ with $y = x_1 + x_2 + x_3 \in A_T$:
     $$q_l(x_1 + x_2 + x_3) \equiv q_l(x_2) + q_l(x_3) - q_l(x_1) + 2\widetilde{B}_l(x_2 + x_1, x_3 + x_1) \pmod 4,$$
     $$\tau_l(x_1 + x_2 + x_3) = (-1)^{\widetilde{B}_l(x_2 + x_1, x_3 + x_1)} \frac{\tau_l(x_2)\tau_l(x_3)}{\tau_l(x_1)}.$$
   - For any $x_0 \in A_T$ and $u_1, u_2, u_3 \in \operatorname{dir}(A_T)$:
     $$\sum_{\epsilon \in \{0, 1\}^3} (-1)^{|\epsilon|} q_l(x_0 + \epsilon_1 u_1 + \epsilon_2 u_2 + \epsilon_3 u_3) \equiv 0 \pmod 4, \qquad \prod_{\epsilon \in \{0, 1\}^3} \tau_l(x_0 + \epsilon \cdot u)^{(-1)^{|\epsilon|}} = 1.$$
     On any 4-sunflower cube $F_4 = \operatorname{aff}_{\mathbb{F}_2}(x_1, \dots, x_4) = \{x_1, \dots, x_4, y_1, \dots, y_4\} \subseteq A_T$ ($y_i = \sum_{j \ne i} x_j$), $\tau_l(x_4)\tau_l(y_1)\tau_l(y_2)\tau_l(y_3) = \tau_l(x_1)\tau_l(x_2)\tau_l(x_3)\tau_l(y_4)$.
2. **(Phase-atom reflection.)** In the setting of `S2240`, with $e_j := -v_\varpi(c_{l_j})$, let $T \subseteq H_{\mathrm{deep}}$ be $\{l_1, l_2\}$ with $e_1 = e_2 \ge e_{\mathrm{sh}} + 3$ ($\zeta_* := \zeta_{12}$), or $\{l_1, l_2, l_3\}$ with $e_1 = e_2 \ge e_{\mathrm{sh}} + 3$ and either $e_1 - e_3 \ge 3$ ($\zeta_* := \zeta_{12}$) or $e_1 - e_3 = 2$ ($\zeta_* := -\zeta_{12}$), with $\zeta_{12}$ as in `S2403`. Let $\Omega_T := C_T^{\mathrm{deep}} \setminus U_{\le T_*} \ne \emptyset$ and $\mathcal{E} := L \cup (H_{\mathrm{deep}} \setminus T)$, and for $l' \in \mathcal{E}$ let $B_{l'} := A_T \cap A_{l'}$. Put $\omega_{12} := \bar{\tau}_{l_1}\tau_{l_2}$, $Q_{12}(\zeta) := \{x \in A_T : \omega_{12}(x) = \zeta\}$, $H_{12}^{\mathrm{even}} := Q_{12}(\zeta_{12}) \sqcup Q_{12}(-\zeta_{12})$, $B_{12} := \widetilde{B}_{l_2} - \widetilde{B}_{l_1}$ on $\operatorname{dir}(A_T)$, and $F_* := \operatorname{aff}_{\mathbb{F}_2}(\Omega_T)$. Then $\Omega_T \subseteq Q_{12}(\zeta_*)$, $F_* \subseteq H_{12}^{\mathrm{even}}$, and for any $x_1, x_2, x_3 \in \Omega_T$ with $y := x_1 + x_2 + x_3$,
   $$\omega_{12}(y) = (-1)^{B_{12}(x_2 + x_1, x_3 + x_1)} \zeta_*, \qquad \text{so } y \in H_{12}^{\mathrm{even}}.$$
   Consequently:
   - $y$ lies in no $C_{\{l_1, l_2, l'\}}^{\mathrm{deep}} \setminus U_{\le T_*}$ with $-v_\varpi(c_{l'}) = e_1 - 1$;
   - if $B_{12}(x_2 + x_1, x_3 + x_1) = 1$ then $\omega_{12}(y) = -\zeta_*$, so $y \notin \Omega_T$ and $y \in \bigcup_{l' \in \mathcal{E}} (B_{l'} \cap F_*)$, and every non-empty $B_{l'} \cap F_*$ has codimension at least $2$ in $F_*$;
   - write $\omega_{12} = \zeta_* (-1)^{q_{12}}$ on $F_*$. Either $B_{12}|_{\operatorname{dir}(F_*)} \equiv 0$ and $F_* \subseteq Q_{12}(\zeta_*)$; or $B_{12}|_{\operatorname{dir}(F_*)}$ is alternating of rank $2s \ge 2$ and $|Q_{12}(-\zeta_*) \cap F_*| \ge \frac{1}{4}|F_*|$, with $Q_{12}(-\zeta_*) \cap F_* \subseteq F_* \setminus \Omega_T$ and $\sum_{l' \in \mathcal{E},\ B_{l'} \cap F_* \ne \emptyset} 2^{-\operatorname{codim}_{F_*}(B_{l'} \cap F_*)} \ge \frac{1}{4}$. In that second case $|Q_{12}(-\zeta_*) \cap F_*| = (\frac{1}{2} \mp 2^{-s-1})|F_*|$ if $q_{12}$ is constant on cosets of the radical of $B_{12}|_{\operatorname{dir}(F_*)}$, and $= \frac{1}{2}|F_*|$ otherwise.

## Description

Successor of refuted S2843. Clause 1 is unchanged. In clause 2 the sealed exact density $(\frac{1}{2} \mp 2^{-s-1})|F_*|$ is false when $q_{12}$ is not constant on the radical, where it is $\frac{1}{2}$: `attacks/round36-referee/referee-N12.md`, $n = 3$, $k = 2$, $q = x_1 x_2 + x_3$. Only the lower bound $\frac{1}{4}$ was ever needed, and it survives, since a non-zero function of degree at most 2 has density at least $\frac{1}{4}$.

Other changes.

- Index set. The sealed $l' \notin T$ reads as all pieces, but the codimension law holds on the punctures of $\Omega_T$, namely $\mathcal{E}$. A shallow high piece may contain $F_*$ at $e_{\mathrm{sh}} > 0$ (compare S3950).
- Type errors in the sealed text are repaired: $\{\zeta_*, -\zeta_*\}$ is a set of values and $H_{12}^{\mathrm{even}}$ a set of points.
- Regime B is stated at $e_1 \ge e_{\mathrm{sh}} + 3$, as S2403(1) has it, and no longer needs $e_3 \ge e_{\mathrm{sh}} + 2$.
- `uses`: the confinement is S2242(2) and S2403(1), so S2401 and S2400 are not needed. The codimension law is S3801 applied to the subfamily $T \cup \mathcal{E}$. S2842(2) covers only subsets of $\Lambda_k$. The Kraft sum is a union bound, so S3802 is not needed.

Proof of clause 2: the identity is clause 1 applied to $\tau_{l_1}, \tau_{l_2}$ at points with $\omega_{12} = \zeta_*$. Parity of $\omega_{12}$ is affine on $A_T$, which gives $F_* \subseteq H_{12}^{\mathrm{even}}$ and alternation of $B_{12}$ there. If $B_{12}$ vanishes, $q_{12}$ is affine and zero on $\Omega_T$, hence on $F_*$. Otherwise $q_{12}$ is a non-zero quadratic.

## Evidence

Route 28 Theorem 4.1. Counterexample and clauses that stand: `attacks/round36-referee/referee-N12.md`, sections 2 and 4.

## History

- 2026-10-30 created in round 36 by agent Z8 as the successor of S2843.
- 2026-10-30 Created as successor of S2843: clause 1 unchanged, density corrected to at least 1/4, index set made explicit; attacks/round36-referee/Z8-report.md.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N34.md`): Correct. Second difference of $q_l$ is $2\widetilde{B}_l$, constant in $x$. Confinement is S2242(2), S2403(1); codimension is S3801; the exact density dichotomy on the radical is re-proved in Notes. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
