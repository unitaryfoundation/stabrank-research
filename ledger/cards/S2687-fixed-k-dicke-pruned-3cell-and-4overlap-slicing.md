---
id: S2687
aliases: [S2687]
kind: theorem
title: Fixed-k Dicke pruned 3-cell and 4-overlap layer-slicing reduction combining component collapse and self-puncture
status: refereed
priority: archived
date: 2026-10-22
created: 2026-10-22
round: attacks/round31-argon
uses: [S0047, S2240, S2342, S2400, S2680, S2681, S2682, S3000, S4080, S4090, S4092]
assumes: []
concludes: []
related: [S0023, S0045, S0351, S0622, S2149, S2683, S2684, S2686, S4123]
proofs: [attacks/round31-argon/20-top-shell-4overlap-parity-hyperplane.md, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md, attacks/round35-repair/W3-D-note.md#sec-5]
referees: [attacks/round36-referee/referee-N68.md]
superseded_by:
tags: [Dicke, fixed-k, k3, k5, layer-slicing, 3-cell-pruning, component-collapse, outside-layer-vanishing, round31, wave2]
statement_sha: f74957c953a5fd5a
---

## Statement

Let $k \ge 3$ be a fixed integer (in particular, $k = 3$ or $k = 5$), let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ on $\mathbb{F}_2^n$ be $\varpi^3$-normalized on $H = \{l \in [M] : \dim A_l > T_*\}$ at $T_* = a_N - 1 + \lceil 5k/2 \rceil$ ($a_N = \lceil\log_2\binom{n}{k}\rceil$), and let $L = [M] \setminus H$, $U_{\le T_*} = \bigcup_{l \in L} A_l$, and $H_{\mathrm{deep}} = \{l \in H : v_\varpi(c_l) \le -1\}$ ($e_{\mathrm{sh}} = 0$). Define the **surviving active $(2+1)$-triple family** $\mathcal{T}_{\mathrm{surv}}(H_{\mathrm{deep}}) \subseteq \binom{H_{\mathrm{deep}}}{3}$ to consist of those triples $T = \{l_1, l_2, l_3\}$ ($e_1 \ge e_2 \ge e_3 \ge 1$) such that:
1. $e_1 = e_2 > e_3 \ge 1$ (strict $2+1$ valuation hierarchy, [[S2401]](1));
2. if $e_1 \ge 3$ and $c_{l_1} - c_{l_2} \in R$ (in particular, whenever $C_{\{l_1, l_2\}}^{\mathrm{deep}} \setminus U_{\le T_*} \ne \emptyset$), then $\delta := e_1 - e_3 \in \{1, 2\}$ and $\tau_{l_2}|_{A_{123}} \not\equiv -\tau_{l_1}|_{A_{123}}$ ([[S2682]](2)-(3));
3. if $\delta = 1$, then $\ell_{12}|_{A_{123}} \not\equiv 0$ on $A_{123}$ ([[S2681]](2)); if $\delta = 2$ and $e_1 \ge 4$, then $\ell_{12}|_{A_{123}} \not\equiv 1$ on $A_{123}$ ([[S2682]](1c));
4. $C_T^{\mathrm{deep}} \setminus U_{\le T_*} \ne \emptyset$.

Then:
1. **(Exact Pruned Decomposition of $\operatorname{Ov}_3(H_{\mathrm{deep}}) \setminus U_{\le T_*}$):**
   $$\operatorname{Ov}_3(H_{\mathrm{deep}}) \setminus U_{\le T_*} = \big(\operatorname{Ov}_4(H_{\mathrm{deep}}) \setminus U_{\le T_*}\big) \sqcup \bigsqcup_{T \in \mathcal{T}_{\mathrm{surv}}(H_{\mathrm{deep}})} \big(C_T^{\mathrm{deep}} \setminus U_{\le T_*}\big).$$
2. **(Zero-Cost Outside-Layer Elimination of High-Dimension Triples Above $d_{\mathrm{cut}}(3)$):** Suppose $H = H_{\mathrm{deep}}$ and let $d_4 \ge T_*$ be any dimension threshold, with $d_{\mathrm{cut}}(3) := d_4 + \lceil\log_2 M\rceil + 11$ (for $n$ large enough that $2^{d - 10} > D_k(d)$ for all $d > d_{\mathrm{cut}}(3)$). Let $\mathcal{T}_{\mathrm{surv}}^{\le d_{\mathrm{cut}}(3)} := \{T \in \mathcal{T}_{\mathrm{surv}}(H_{\mathrm{deep}}) : \dim A_T \le d_{\mathrm{cut}}(3)\}$, let $\operatorname{Ov}_4^{> d_4}(H_{\mathrm{deep}}) := \bigcup_{Q \in \binom{H_{\mathrm{deep}}}{4} : \dim A_Q > d_4} A_Q$, and let $\mathcal{F}_4^{\le d_4}$ be the set of inclusion-maximal 4-intersection flats of dimension $\le d_4$. Then every $T \in \mathcal{T}_{\mathrm{surv}}(H_{\mathrm{deep}})$ with $\dim A_T > d_{\mathrm{cut}}(3)$ not containing a 4-intersection of dimension $> d_4$ satisfies $g_T^H \equiv 0$ on $A_T$ and $(C_T^H \setminus U_{\le T_*}) \cap \Lambda_k = \emptyset$ by [[S2422]](2), yielding unconditionally:
   $$\binom{n}{k} \le |L| \cdot D_k(T_*) + \big|\mathcal{T}_{\mathrm{surv}}^{\le d_{\mathrm{cut}}(3)}\big| \cdot D_k\big(d_{\mathrm{cut}}(3)\big) + \big|\mathcal{F}_4^{\le d_4}\big| \cdot D_k(d_4) + h_{\operatorname{Ov}_4^{> d_4}(H_{\mathrm{deep}}) \setminus U_{\le T_*}}(k).$$

## Description

Synthesizes the component-collapsed deep-pair elimination theorem [[S2346]] with our $\delta \in \{1, 2\}$ parity-hyperplane self-puncture and coherent-pair extinction theorems ([[S2681]], [[S2682]], [[S2685]]) and the repaired outside-layer Reed–Muller vanishing theorem [[S2422]](2) at fixed $k$ ($k = 3, 5$). All equi-valuation 3-cells (including all $\binom{|H_{\max}|}{3}$ top-shell triples), all unique-leader 3-cells, all $\delta \ge 3$ 3-cells on 2-cell-linked pairs, all coherent-pair 3-cells, all $\delta = 1$ triples with $\ell_{12}|_{A_{123}} \equiv 0$, and all high-dimension 3-cells with $\dim A_T > d_{\mathrm{cut}}(3)$ are eliminated at zero cost.

## Evidence

Proved in `attacks/round31-argon/20-top-shell-4overlap-parity-hyperplane.md` Section 8 (Theorem 8.1).

## History

- 2026-10-22 created in round 31 wave 2 by agent 20.
- 2026-10-30 attacks/round35-repair/W3-D-report.md: route 20 used an in-layer cover in S2346, which is invalid. The display of clause 2 follows from S3000(3) and clause 1; proof in attacks/round35-repair/W3-D-note.md section 5.
- 2026-10-30 round 35 (attacks/round35-repair/W3-D-report.md): the route's in-layer cover step was invalid; the display now follows from S3000(3) with the proof in attacks/round35-repair/W3-D-note.md section 5. Referee 47 never saw this proof, so the status returns to proved.
- 2026-10-30 attacks/round36-referee/Z1-report.md: only the hierarchy S2401(1), now S4080(1).
- 2026-10-30 attacks/round36-referee/Z2-report.md: uses S2420(1) and S2422(2), which stand in S4090 and S4092; S2421 reaches it only through S2422.
- 2026-10-30 Round 36: route 20 Thm 8.1 and W3-D note section 5 never invoke S2685; only section 8.1 prose does; edge dropped; attacks/round36-referee/Z5-report.md.
- 2026-10-30 Display comes from S3000(3); route 20 cites S0065 only for $h_{A_T}(k)=D_k$, which is S0047; attacks/round36-referee/Y1-report.md.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N68.md`): Minor. Clause 1 re-derived directly. Display follows from S3000(3) as in W3-D section 5. The $g_T^H$ sentence needs S4092(2) rerun at threshold $d_4$, $\mu_0=3$, which S4091 permits. |
- 2026-10-31 Per attacks/round36-referee/referee-N68.md, these are never invoked by the surviving proof and appear only in the invalid route step.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
