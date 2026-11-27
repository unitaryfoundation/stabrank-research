---
id: S2243
aliases: [S2243]
kind: theorem
title: "Unconditional Exact 2-Adic Pair-Web Reduction at mu_0 = 2 Off U_{<=T_*} U Ov_3(H_deep)"
status: refereed
priority: archived
date: 2026-10-14
round: 30
uses: [S0425, S2240]
assumes: []
concludes: []
related: []
proofs: [attacks/round30-structure/29-referee-24-layer-protrusion.md]
referees: [attacks/round31-argon/15-referee-round30-waves22-31.md]
superseded_by: 
tags: [pair-web-reduction, 2-adic-truncation, mu0-2, 1-cell-emptiness, unconditional]
lean:
statement_sha: 1e97754852016a78
---

## Statement

Let $t = \sum_{l=1}^M c_l \phi_l = \mathbf{1}_{\Lambda_k}$, fix a dimension threshold $T_* \ge k$, and set $e_{\mathrm{sh}} = 2$, so
$$H_{\mathrm{sh}} = \{l\in H : v_\varpi(c_l) \ge -2\} \;\;(v_2(c_l)\ge -1), \qquad H_{\mathrm{deep}} = \{l\in H : v_\varpi(c_l) \le -3\} \;\;(v_2(c_l)\le -3/2).$$
Let $\operatorname{Ov}_3(H_{\mathrm{deep}}) := \{x\in\mathbb{F}_2^n : |T_{\mathrm{deep}}(x)| \ge 3\}$. Then:
1. **(Disjoint Pair-Flat Partition Off $U_{\le T_*}\cup\operatorname{Ov}_3(H_{\mathrm{deep}})$):** Because every deep 1-cell is globally empty outside $U_{\le T_*}$ (`S2240(2)`), every $x \in \mathbb{F}_2^n \setminus (U_{\le T_*} \cup \operatorname{Ov}_3(H_{\mathrm{deep}}))$ satisfies $|T_{\mathrm{deep}}(x)| \in \{0, 2\}$. Consequently, the pairwise intersection flats $\{A_{l_1}\cap A_{l_2}\}_{\{l_1,l_2\}\in\binom{H_{\mathrm{deep}}}{2}}$ are **pairwise disjoint** on $\mathbb{F}_2^n \setminus (U_{\le T_*} \cup \operatorname{Ov}_3(H_{\mathrm{deep}}))$, and
   $$t_{\mathrm{deep}}(x) = \sum_{\{l_1,l_2\}\in\binom{H_{\mathrm{deep}}}{2}} \mathbf{1}_{A_{l_1}\cap A_{l_2}}(x) \big(c_{l_1}\tau_{l_1}(x) + c_{l_2}\tau_{l_2}(x)\big) \qquad \forall x \in \mathbb{F}_2^n \setminus (U_{\le T_*} \cup \operatorname{Ov}_3(H_{\mathrm{deep}})).$$
2. **(Exact 2-Adic Truncation on Each Pair Flat):** By `S0425` / `S2122` (scaled by $\varpi^{-2}$), for each pair $P = \{l_1,l_2\}\in\binom{H_{\mathrm{deep}}}{2}$, the pair sum $g_P(x) = c_{l_1}\tau_{l_1}(x)+c_{l_2}\tau_{l_2}(x)$ on $(A_{l_1}\cap A_{l_2})\setminus (U_{\le T_*}\cup\operatorname{Ov}_3(H_{\mathrm{deep}}))$ can be replaced on the flat $A_P := A_{l_1}\cap A_{l_2}$ by a 2-piece stabilizer sum $\tilde{g}_P$ with coefficients in $\varpi^{-4} R = \frac{1}{4}\mathbb{Z}[i]$ ($\varpi$-adic depth $\le 4$, $v_2$-depth $\le 2$) such that $\tilde{g}_P(x) = g_P(x)$ identically on $A_P \setminus (U_{\le T_*}\cup\operatorname{Ov}_3(H_{\mathrm{deep}}))$.
3. **(Global Bounded-Depth Web Identity):** The replaced web
   $$\widetilde{G}_H(x) := \sum_{l\in H_{\mathrm{sh}}} c_l\mathbf{1}_{A_l}(x)\tau_l(x) + \sum_{P\in\binom{H_{\mathrm{deep}}}{2}} \mathbf{1}_{A_P}(x)\tilde{g}_P(x)$$
   has $\varpi$-adic depth $\mu_R(\widetilde{G}_H) \le 4$ and satisfies $\widetilde{G}_H(x) = \mathbf{1}_{\Lambda_k}(x)$ **identically** on $\mathbb{F}_2^n \setminus (U_{\le T_*} \cup \operatorname{Ov}_3(H_{\mathrm{deep}}))$.

## Description

Bypasses both the cell-closure log-depth conjecture `S1908` and the flawed downward induction `S2144(3)` at $\mu_0=2$ by using `S2240(2)` (deep 1-cells are empty off $U_{\le T_*}$) so that only 2-cells exist below $\operatorname{Ov}_3(H_{\mathrm{deep}})$, whose cell boundaries are already inside $\operatorname{Ov}_3(H_{\mathrm{deep}})$. Full proof in `attacks/round30-structure/29-referee-24-layer-protrusion.md`, Theorem 2.4.

## History

- 2026-10-30 Label only: the pair step is the $2\times2$ minor bound of S0425 on a sum that is not 0/1, so S2122 does not apply. attacks/round36-referee/Y3-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
