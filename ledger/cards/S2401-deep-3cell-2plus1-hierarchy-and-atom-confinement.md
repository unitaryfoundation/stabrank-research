---
id: S2401
aliases: [S2401]
kind: theorem
title: Complete classification of deep 3-cells off U_<=T* via 2+1 valuation hierarchy and gap-delta phase-atom confinement
status: refuted
priority: high
date: 2026-10-22
round: attacks/round31-argon
uses: [S2240, S2400]
assumes: []
concludes: []
related: [S2122, S2243, S2402, S2403, S2404, S2405, S4080]
proofs: [attacks/round31-argon/06-outside-layer-3cell-protrusion.md, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
superseded_by: S4080
tags: [deep-3-cell, valuation-hierarchy, phase-atom-confinement, hyperplane-forcing, round31]
statement_sha: b4402c8442180208
---

## Statement

In the setting of [[S2400]], let $T = \{l_1, l_2, l_3\} \in \binom{H_{\mathrm{deep}}}{3}$ be ordered so that $e_1 \ge e_2 \ge e_3 \ge e_{\mathrm{sh}} + 1$ ($e_j = -v_\varpi(c_{l_j})$), and suppose the deep 3-cell $C_T^{\mathrm{deep}} \setminus U_{\le T_*}$ inside $A_{123} = A_{l_1} \cap A_{l_2} \cap A_{l_3}$ is non-empty. Write $c_{l_j} = \varpi^{-e_j} u_j$ ($u_j \in R^\times$), let $\zeta_{12} \in \mu_4$ be the unique fourth root of unity such that $u_2 \equiv -u_1\bar{\zeta}_{12} \pmod{\varpi^3}$, and for $\zeta \in \mu_4$ let $Q_{12}(\zeta) := \{x \in A_{123} : \bar{\tau}_{l_1}(x)\tau_{l_2}(x) = \zeta\}$. Then:
1. **(Strict $2+1$ Valuation Hierarchy):** By [[S2400]](1), $|T_{\max}(T)| = 2$, so
   $$e_1 = e_2 > e_3 \ge e_{\mathrm{sh}} + 1, \qquad \delta := e_1 - e_3 \ge 1.$$
2. **(Regime A — Gap $\delta \ge 3$ and $e_1 \ge e_{\mathrm{sh}} + 3$):** Every $x \in C_T^{\mathrm{deep}} \setminus U_{\le T_*}$ satisfies $v_\varpi(u_1 + u_2\bar{\tau}_{l_1}(x)\tau_{l_2}(x)) \ge 3$, which forces $\bar{\tau}_{l_1}(x)\tau_{l_2}(x) = \zeta_{12}$:
   $$C_T^{\mathrm{deep}} \setminus U_{\le T_*} \subseteq Q_{12}(\zeta_{12}), \qquad \text{so} \qquad A_{123} \setminus Q_{12}(\zeta_{12}) \subseteq U_{\le T_*} \cup \operatorname{Ov}_4(H_{\mathrm{deep}}).$$
3. **(Regime B — Gap $\delta = 2$ and $e_3 \ge e_{\mathrm{sh}} + 1$):**
   - For $e_3 \ge e_{\mathrm{sh}} + 1$ ($e_1 \ge e_{\mathrm{sh}} + 3$): $v_\varpi(u_1 + u_2\bar{\tau}_{l_1}(x)\tau_{l_2}(x)) \ge 2$, confining $C_T^{\mathrm{deep}} \setminus U_{\le T_*}$ to the 2-atom parity hyperplane $H_{12}^{\mathrm{even}} := Q_{12}(\zeta_{12}) \sqcup Q_{12}(-\zeta_{12})$ and forcing $H_{12}^{\mathrm{odd}} := Q_{12}(i\zeta_{12}) \sqcup Q_{12}(-i\zeta_{12}) \subseteq U_{\le T_*} \cup \operatorname{Ov}_4(H_{\mathrm{deep}})$.
   - Whenever $e_3 \ge e_{\mathrm{sh}} + 2$ ($e_1 \ge e_{\mathrm{sh}} + 4$): reducing modulo $\varpi^3$ gives $u_1 + u_2\bar{\tau}_{l_1}(x)\tau_{l_2}(x) \equiv -\varpi^2 u_3\bar{\tau}_{l_1}(x)\tau_{l_3}(x) \equiv \varpi^2 \pmod{\varpi^3}$, which has exact valuation $2$ and holds **if and only if $\bar{\tau}_{l_1}(x)\tau_{l_2}(x) = -\zeta_{12}$**, confining $C_T^{\mathrm{deep}} \setminus U_{\le T_*}$ to the **single phase atom** $Q_{12}(-\zeta_{12})$:
     $$C_T^{\mathrm{deep}} \setminus U_{\le T_*} \subseteq Q_{12}(-\zeta_{12}), \qquad \text{so} \qquad A_{123} \setminus Q_{12}(-\zeta_{12}) \subseteq U_{\le T_*} \cup \operatorname{Ov}_4(H_{\mathrm{deep}}).$$
4. **(Regime C — Gap $\delta = 1$ and $e_3 \ge e_{\mathrm{sh}} + 1$):**
   - For $e_3 \ge e_{\mathrm{sh}} + 1$ ($e_1 \ge e_{\mathrm{sh}} + 2$): reducing modulo $\varpi^2$ gives $v_\varpi(u_1 + u_2\bar{\tau}_{l_1}(x)\tau_{l_2}(x)) = 1$, which holds **if and only if $\bar{\tau}_{l_1}(x)\tau_{l_2}(x) \in \{i\zeta_{12}, -i\zeta_{12}\}$**, confining $C_T^{\mathrm{deep}} \setminus U_{\le T_*}$ to the odd-parity hyperplane $H_{12}^{\mathrm{odd}} = Q_{12}(i\zeta_{12}) \sqcup Q_{12}(-i\zeta_{12})$ and forcing $H_{12}^{\mathrm{even}} \subseteq U_{\le T_*} \cup \operatorname{Ov}_4(H_{\mathrm{deep}})$.
   - Whenever $e_3 \ge e_{\mathrm{sh}} + 2$ ($e_1 \ge e_{\mathrm{sh}} + 3$): dividing the 3-cell congruence modulo $\varpi^3$ by $\varpi$ locks the sign $s(x) \in \{\pm 1\}$ in $\bar{\tau}_{l_1}(x)\tau_{l_2}(x) = s(x) i \zeta_{12}$ to the parity of the third phase $\bar{\tau}_{l_1}(x)\tau_{l_3}(x) \in \mu_4$ via $\kappa_1 i^{(1-s(x))/2} + \kappa_3 \bar{\tau}_{l_1}(x)\tau_{l_3}(x) \equiv 0 \pmod{\varpi^2}$, confining $C_T^{\mathrm{deep}} \setminus U_{\le T_*}$ to a coupled quadratic-linear locus of density $\le 1/4$ in $A_{123}$.

## Description

Pushes the 2-cell phase-atom confinement theorem [[S2242]] to deep 3-cells. Because $|T_{\max}(T)| \in \{1, 3\}$ is impossible by [[S2400]], every non-empty deep 3-cell has a unique deepest pair $\{l_1, l_2\}$ with $e_1 = e_2 > e_3$. The valuation gap $\delta = e_1 - e_3 \ge 1$ then dictates the exact $\varpi$-adic valuation of $u_1 + u_2\omega_{12}(x)$, locking $\omega_{12}(x)$ to $Q_{12}(\zeta_{12})$ for $\delta \ge 3$, to $Q_{12}(-\zeta_{12})$ for $\delta = 2$, and to $Q_{12}(\pm i\zeta_{12})$ (with sign locked to $\lambda_{l_3} - \lambda_{l_1} \bmod 2$) for $\delta = 1$.

## Evidence

Proved in `attacks/round31-argon/06-outside-layer-3cell-protrusion.md` Section 2 (Lemma 2.1, Theorem 2.2).

Refuted in round 36: the counterexample is in `attacks/round36-referee/referee-N01.md`, under this card.

## History

- 2026-10-22 created in round 31 by agent 06.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N01.md`): Wrong. Clause 4(b) fails: an explicit deep 3-cell has density $1$, not $\le1/4$. The proof's independence hypothesis was dropped, and its sign-lock has $s$ swapped. Clauses 1 to 4(a) stand. |
- 2026-10-30 attacks/round36-referee/Z1-report.md: Wrong in attacks/round36-referee/referee-N01.md; clause 4 second bullet fails (density 1, swapped sign). Successor S4080 keeps the rest.
