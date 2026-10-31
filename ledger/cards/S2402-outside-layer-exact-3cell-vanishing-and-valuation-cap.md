---
id: S2402
aliases: [S2402]
kind: theorem
title: Outside-layer exact 3-cell vanishing, gap cap delta in {1,2}, and mixed-layer valuation cap
status: refuted
priority: normal
date: 2026-10-22
round: attacks/round31-argon
uses: [S2240, S2241, S2400]
assumes: []
concludes: []
related: [S2122, S2242, S2403, S4081]
proofs: [attacks/round31-argon/06-outside-layer-3cell-protrusion.md, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
superseded_by: S4081
tags: [outside-layer, 3-cell, exact-vanishing, valuation-cap, round31]
statement_sha: 1cf1fb993dbd7ec9
---

## Statement

Let $t = \sum_{l=1}^M c_l \phi_l = \mathbf{1}_{\Lambda_k}$ on $\mathbb{F}_2^n$, let $H = \{l \in [M] : \dim A_l > T_*\}$ and $U_{\le T_*} = \bigcup_{\dim A_l \le T_*} A_l$, and let $T = \{l_1, l_2, l_3\} \in \binom{H}{3}$ with $c_{l_j} \ne 0$ ordered so that $e_1 \ge e_2 \ge e_3$ ($e_j = -v_\varpi(c_{l_j})$). Consider the full-web 3-cell $C_T^H := A_{123} \setminus \bigcup_{l' \in H \setminus T} A_{l'}$. Then:
1. **(Outside-Layer Exact 3-Term Cancellation):** If $C_T^H \setminus (U_{\le T_*} \cup \Lambda_k)$ contains an outside-layer point $x_0 \notin \Lambda_k$, then $c_{l_1}\tau_{l_1}(x_0) + c_{l_2}\tau_{l_2}(x_0) + c_{l_3}\tau_{l_3}(x_0) = 0$, which forces $e_1 = e_2 > e_3$ ($\delta := e_1 - e_3 \ge 1$) and $v_\varpi(\varpi^{e_1}(c_{l_1}\tau_{l_1}(x_0) + c_{l_2}\tau_{l_2}(x_0))) = \delta$.
2. **(Gap Cap $\delta \in \{1, 2\}$ for Co-Locked Leaders):** Suppose in addition that $c_{l_2} = -\bar{\zeta}_{12} c_{l_1}$ for some $\zeta_{12} \in \mu_4$ (which holds by [[S2241]](1) whenever the leader 2-cell $C_{\{l_1, l_2\}}^H \setminus (U_{\le T_*} \cup \Lambda_k)$ is non-empty). Then:
   - $\delta = e_1 - e_3 \in \{1, 2\}$. In particular, if $e_1 - e_3 \ge 3$, then $C_T^H \setminus (U_{\le T_*} \cup \Lambda_k) = \emptyset$ (the 3-cell contains **zero** outside-layer points).
   - If $\delta = 2$, then $c_{l_3} = -2\bar{\zeta}_{13} c_{l_1}$ ($\zeta_{13} \in \mu_4$) and $C_T^H \setminus (U_{\le T_*} \cup \Lambda_k) \subseteq Q_{12}(-\zeta_{12}) \cap Q_{13}(\zeta_{13})$.
   - If $\delta = 1$, then $c_{l_3} = -(1 - s_0 i)\bar{\zeta}_{13} c_{l_1}$ ($s_0 \in \{\pm 1\}$, $\zeta_{13} \in \mu_4$).
3. **(Mixed-Layer Valuation Cap $e_3 \le 2$ and $e_1 \le 4$):** If $C_T^H \setminus U_{\le T_*}$ satisfies the hypothesis of (2) (contains an outside-layer point $x_0 \notin \Lambda_k$ with $c_{l_2} = -\bar{\zeta}_{12} c_{l_1}$) and also contains an in-layer point $y_0 \in \Lambda_k$, then $c_{l_1}\tau_{l_1}(y_0)(1 - \bar{\zeta}_{12}\omega_{12}(y_0)) + c_{l_3}\tau_{l_3}(y_0) = 1$, forcing
   $$e_3 = -v_\varpi(c_{l_3}) \in \{0, 1, 2\} \quad \text{and} \quad e_1 = e_2 \in \{1, 2, 3, 4\}.$$
   Consequently, for any triple $T \subseteq H_{\mathrm{deep}}$ at $e_{\mathrm{sh}} = 2$ ($e_3 \ge 3$) with $c_{l_2} = -\bar{\zeta}_{12} c_{l_1}$, the 3-cell $C_T^H \setminus U_{\le T_*}$ cannot meet both $\Lambda_k$ and $\mathbb{F}_2^n \setminus \Lambda_k$.

## Description

Extends the outside-layer exact vanishing and mixed-layer valuation cap of [[S2241]] from 2-cells to 3-cells of the full high web $H$. When the two leading pieces $\{l_1, l_2\}$ are phase-locked by a 2-cell outside $\Lambda_k$ ($c_{l_2} = -\bar{\zeta}_{12} c_{l_1}$), their sum $c_{l_1}\tau_{l_1}(x) + c_{l_2}\tau_{l_2}(x)$ at any point where it is nonzero has $\varpi$-adic valuation $-e_1 + 1$ or $-e_1 + 2$, which forbids any exact cancellation with a third piece $l_3$ of gap $\delta \ge 3$ outside $\Lambda_k$ and caps mixed-layer 3-cells at $e_3 \le 2$, $e_1 \le 4$.

## Evidence

Proved in `attacks/round31-argon/06-outside-layer-3cell-protrusion.md` Section 3 (Theorem 3.1).

Refuted in round 36: the counterexample is in `attacks/round36-referee/referee-N01.md`, under this card.

## History

- 2026-10-22 created in round 31 by agent 06.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N01.md`): Wrong. Clause 3 range $e_3\in\{0,1,2\}$ fails: explicit example with $e_3=-1$, $e_1=1$. The proof calls this case "impossible" without reason. The caps $e_3\le2$, $e_1\le4$ stand. |
- 2026-10-30 attacks/round36-referee/Z1-report.md: Wrong in attacks/round36-referee/referee-N01.md; range of $e_3$ in clause 3 fails, $e_3=-1$ occurs. Successor S4081 keeps the caps.
