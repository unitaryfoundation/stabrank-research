---
id: S2964
aliases: [S2964]
kind: theorem
title: "Chained layer-hull and cell-hull free-cone elimination and swap-capped capacity bounds for all mu0"
status: refereed
priority: archived
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S0047, S0740, S1640, S2560, S2561, S2562, S2567, S2620, S2761, S2820, S2821, S2960, S2962, S4156]
assumes: []
concludes: []
related: [S0023, S0045, S0351, S0622, S2149, S2826, S2963, S2965, S2801, S4134, S4140]
proofs: [attacks/round31-argon/34-singleton-pinning-downward-cascade.md]
referees: [attacks/round35-repair/referee-R10.md]
tags: [Dicke, layer-hull, cell-hull, free-cone-vanishing, swap-heavy-branch, distance-4-code, arbitrary-mu0]
statement_sha: aeee568a5de30750
---

## Statement

Let $A_T = \bigcap_{l \in T} A_l \subseteq \mathbb{F}_2^n$ be an intersection flat with $A_T \cap \Lambda_k \ne \emptyset$ ($k \ge 2$), let $A_T^{(k)} := \mathrm{aff}(A_T \cap \Lambda_k) \subseteq A_T$ be its $k$-layer hull of dimension $d^{(k)}(A_T) = d_{\mathrm{pair}}^{(k)}(A_T) + d_{\mathrm{code}}^{(k)}(A_T)$ with core size $r_1 := |F_1(A_T^{(k)})| \in [0, k]$ (`S2820`, `S2821`), and when $\Omega_T^\circ := (C_T^H \setminus U_{\le T_*}) \cap \Lambda_k \ne \emptyset$, let $F_*(T) := \mathrm{aff}(\Omega_T^\circ) \subseteq A_T^{(k)}$ be the cell layer hull of dimension $d_*(T) := \dim F_*(T) = d_{\mathrm{pair}}(F_*(T)) + d_{\mathrm{code}}(F_*(T)) \le d^{(k)}(A_T)$ with core size $r_1^* := |F_1(F_*(T))| \in [r_1, k]$. Then:

1. **(Exact Embedding of Hull Swap Subspaces into the Ambient Kernel $V_{\ker}(A_T)$):** Every hull swap class $C_w(A_T^{(k)})$ ($w \in \mathcal{V}_{\mathrm{nz}}(A_T^{(k)})$) is contained either in the ambient free cone $C_0(A_T)$ or in a single non-zero column class $C_v(A_T)$ of $A_T$, and every cell-hull swap class $C_u(F_*(T))$ is contained in a single hull swap class $C_w(A_T^{(k)})$. Consequently:
   $$V_{\mathrm{pair}}\!\big(F_*(T)\big) \subseteq V_{\mathrm{pair}}\!\big(A_T^{(k)}\big) \subseteq V_{\ker}(A_T) \cap \mathrm{dir}\!\big(A_T^{(k)}\big),$$
   $$E_{\mathrm{pair}}^{(0)}\!\big(x_0; F_*(T)\big) \subseteq E_{\mathrm{pair}}^{(0)}\!\big(x_0; A_T^{(k)}\big) \subseteq E_{\ker}^{(0)}(x_0; A_T) \cap A_T^{(k)} \qquad \big(\forall x_0 \in \Omega_T^\circ\big),$$
   $$d_{\mathrm{pair}}\!\big(F_*(T)\big) \le d_{\mathrm{pair}}^{(k)}(A_T) \le s_0(A_T) + d_{\mathrm{pair}}(A_T) = d_{\ker}(A_T), \qquad s_{\max}\!\big(F_*(T)\big) \le s_{\max}^{(k)}(A_T) \le \max\big(s_0(A_T),\; s_{\max}(A_T)\big) \le d_{\ker}(A_T) + 1.$$

2. **(Unconditional Elimination of the Free-Cone Term and Swap-Capped Layer / Cell Bounds for All $\mu_0$):** Under the hypotheses of `S2962`, for every flat-closed active cell $T \subseteq H$ ($1 \le |T| \le \mu_0$) with $\Omega_T^\circ = (C_T^H \setminus U_{\le T_*}) \cap \Lambda_k \ne \emptyset$:
   - **(a) Hull Swap and Dimension Decomposition:**
     $$d_{\mathrm{pair}}\!\big(F_*(T)\big) \le d_{\mathrm{pair}}^{(k)}(A_T) \le d_{\mathrm{cut}}^{\mathrm{SL-RM}}(|T|) + k - 1, \qquad s_{\max}\!\big(F_*(T)\big) \le s_{\max}^{(k)}(A_T) \le d_{\mathrm{cut}}^{\mathrm{SL-RM}}(|T|) + k,$$
     $$d_*(T) \le d_{\mathrm{cut}}^{\mathrm{SL-RM}}(|T|) + k - 1 + d_{\mathrm{code}}\!\big(F_*(T)\big), \qquad d^{(k)}(A_T) \le d_{\mathrm{cut}}^{\mathrm{SL-RM}}(|T|) + k - 1 + d_{\mathrm{code}}^{(k)}(A_T).$$
   - **(b) Free-Cone-Free Bounds on $|A_T \cap \Lambda_k|$ and $|\Omega_T^\circ|$ (Valid Even When $0 \in A_T$):** Because $s_0(A_T^{(k)}) = s_0(F_*(T)) = 0$ (`S2820`), the $\binom{s_0}{k}\mathbf{1}_{0 \in A_T}$ term of `S2763(3)` vanishes identically on both $A_T^{(k)}$ and $F_*(T)$, yielding:
     $$\big|A_T \cap \Lambda_k\big| \le \left(1 + \left(\frac{k - 1 - r_1}{2} + \frac{1}{k - r_1}\right)\big(d_{\mathrm{cut}}^{\mathrm{SL-RM}}(|T|) + k\big)\right) D_{k - 1 - r_1}\!\big(d^{(k)}(A_T)\big) \le \left(1 + c_k\big(d_{\mathrm{cut}}^{\mathrm{SL-RM}}(|T|) + k\big)\right) D_{k-1}\!\big(d^{(k)}(A_T)\big),$$
     $$\big|\Omega_T^\circ\big| \le \left(1 + \left(\frac{k - 1 - r_1^*}{2} + \frac{1}{k - r_1^*}\right)\big(d_{\mathrm{cut}}^{\mathrm{SL-RM}}(|T|) + k\big)\right) D_{k - 1 - r_1^*}\!\big(d_*(T)\big) \le \left(1 + c_k\big(d_{\mathrm{cut}}^{\mathrm{SL-RM}}(|T|) + k\big)\right) D_{k-1}\!\big(d_*(T)\big),$$
     where $c_k = \frac{k-1}{2} + \frac{1}{k}$, while every external piece $l' \in [M] \setminus T$ meeting $F_*(T)$ satisfies $\mathrm{codim}_{F_*(T)}(F_*(T) \cap A_{l'}) \ge 2$ (`S2801`, `S2842`).
   - **(c) Distance-$\ge 4$ Quotient Code Bound at $k = 3$:** At $k = 3$ with $r_1 = 0$,
     $$\big|A_T \cap \Lambda_3\big| \le \big(d_{\mathrm{cut}}^{\mathrm{SL-RM}}(|T|) + 3\big) \binom{d_{\mathrm{cut}}^{\mathrm{SL-RM}}(|T|) + 3}{2} + \big(d_{\mathrm{cut}}^{\mathrm{SL-RM}}(|T|) + 3\big)^3 \min\!\left(\big(d_{\mathrm{code}}^{(3)}(A_T) + 1\big)^2,\; D_2\big(d_{\mathrm{code}}^{(3)}(A_T)\big) + \frac{1}{3}\binom{d_{\mathrm{code}}^{(3)}(A_T)}{2}\right),$$
     and the identical bound holds for $|\Omega_T^\circ|$ with $d_{\mathrm{code}}(F_*(T))$ in place of $d_{\mathrm{code}}^{(3)}(A_T)$.

## Description

Chains the hybrid downward-induction kernel/swap bound `S2962` ($s_0(A_T) + d_{\mathrm{pair}}(A_T) \le d_{\mathrm{cut}}^{\mathrm{SL-RM}}(|T|) + k - 1$) with the layer-hull two-part decomposition and distance-$\ge 4$ even quotient code (`S2820`, `S2821`) and cell-hull codimension-$\ge 2$ puncture immunity (`S2801`, `S2842`). Because $s_0(A_T^{(k)}) = s_0(F_*(T)) = 0$ and $V_{\mathrm{pair}}(A_T^{(k)}) \subseteq V_{\ker}(A_T) \cap \mathrm{dir}(A_T^{(k)})$, the origin-containing free-cone term $\binom{s_0}{k}\mathbf{1}_{0 \in A_T}$ in `S2763(3)` vanishes unconditionally (even when $0 \in A_T$) and the ambient dimension $\dim A_T$ inside $D_{k-1}(\cdot)$ is sharpened to $d^{(k)}(A_T)$ and $d_*(T)$ for all $\mu_0 \ge 1$.

## Evidence

Proved in `attacks/round31-argon/34-singleton-pinning-downward-cascade.md` (Section 5, Theorem 5.1) and verified across $1{,}200$ random flats for $k \in \{3, 5, 7\}$ in `scripts/r31_34_singleton_pinning_cascade_check.py`.

## History

- 2026-10-22: Created and proved in Round 31 Wave 3 by Agent 34.
- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R10.md`): Minor. Follows from S2962(2), S2821, S2842. (2c) for $\Omega_T^\circ$ needs cases $r_1^*\ge1$, repaired; $1/(k-r_1)$ undefined at $r_1=k$. Rests on S2962 only. |
- 2026-10-30 attacks/round35-repair/W2-B-report.md: not in route 34; codimension is cited to S2801, S2842.
- 2026-10-30 attacks/round35-repair/W2-D-report.md: S2961 entry dropped; rests on S2962(2) only (R10).
- 2026-10-30 attacks/round35-repair/W3-A-report.md: route 34 section 5 does not cite S2622; the card rests on S2962(2).
- 2026-10-30 attacks/round35-repair/W3-C-report.md: S2801 edge dropped; the codimension clause cited to it is S2842(2) with $E=\Omega_T^\circ$, already in `uses`.
- 2026-10-30 attacks/round36-referee/Z2-report.md: rests on S2962(2), S2821, S2842 (attacks/round37-referee/referee-R10.md); S2420 not invoked; edge dropped.
- 2026-10-30 Route 34 Theorem 5.1 never cites S2541; the sealed text defines its hulls and works through S2820, S2821. See attacks/round36-referee/Z3-report.md.
- 2026-10-30 Rests on S2962(2), S2821, S2842; S2763(3) is named only as the term that vanishes; attacks/round36-referee/Z6-report.md.
- 2026-10-30 attacks/round36-referee/Z7-report.md: S2783(2) appears only in a route remark outside the sealed text; the card rests on S2962(2).
- 2026-10-30 Uses S2842(2) with $E=\Omega_T^\circ$, which S4156(2) covers as written; attacks/round36-referee/Z8-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
