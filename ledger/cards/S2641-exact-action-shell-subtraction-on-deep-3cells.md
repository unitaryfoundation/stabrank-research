---
id: S2641
aliases: [S2641]
kind: theorem
title: "Exact action of varpi-cubed normalized shell-constant and component collapse on deep 3-cells across gap regimes delta = e_1 - e_3"
status: refuted
priority: high
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S2240, S2241, S2242, S2342, S2344, S2400, S2401, S2403, S2640]
assumes: []
concludes: []
related: [S2343, S2402, S2642, S2643]
proofs: [attacks/round31-argon/18-iterated-component-collapse-3cells.md, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
tags: [deep-3-cell, valuation-gap, shell-sum, component-collapse, phase-atom, round31]
superseded_by: S4027
statement_sha: 73782e1061aeb07e
---

## Statement

In the setting of [[S2640]] and [[S2401]], assume all pieces in $H_{\mathrm{deep}}$ are $\varpi^3$-normalized via [[S2342]](1) so that $c_l = \varpi^{-e_l}(1 + \varpi^3 r_l)$ ($r_l \in R$), which makes the canonical phase-lock root $\zeta_{12} \in \mu_4$ of [[S2401]] identically equal to $\zeta_{12} = -1$ for every equal-valuation pair $\{l_1, l_2\} \subseteq H_{=e_1}$. Let $T = \{l_1, l_2, l_3\} \in \binom{H_{\mathrm{deep}}}{3}$ have a non-empty deep 3-cell $C_T^{\mathrm{deep}} \setminus U_{\le T_*} \ne \emptyset$ with strict $2+1$ valuation hierarchy $e_1 = e_2 > e_3 \ge e_{\mathrm{sh}} + 1$ and gap $\delta := e_1 - e_3 \ge 1$. For any $x \in C_T^{\mathrm{deep}} \setminus U_{\le T_*}$:

1. **(Regime A — Large Gap $\delta = e_1 - e_3 \ge 3$):** By [[S2401]](2) with $\zeta_{12} = -1$, $x \in Q_{12}(-1)$, so $\tau_{l_2}(x) = -\tau_{l_1}(x)$ and the top-shell sum vanishes identically:
   $$\Sigma_{e_1}(x) = \tau_{l_1}(x) + \tau_{l_2}(x) = 0.$$
   Consequently, for any reference shift $c_0 \in K$ (including $c_0 = \varpi^{-e_1}$ or $c_0 = c_{\mathrm{root}(\mathcal{K})}$), subtracting $c_0$ from both $c_{l_1}$ and $c_{l_2}$ preserves the leader-pair sum on $C_T^{\mathrm{deep}} \setminus U_{\le T_*}$ identically:
   $$(c_{l_1} - c_0)\tau_{l_1}(x) + (c_{l_2} - c_0)\tau_{l_2}(x) = c_{l_1}\tau_{l_1}(x) + c_{l_2}\tau_{l_2}(x) = (c_{l_1} - c_{l_2})\tau_{l_1}(x), \qquad v_\varpi(c_{l_1} - c_{l_2}) = -e_3.$$
   Iterating canonical $\varpi^3$-normalized shell subtraction $\lfloor \delta / 3 \rfloor$ times on $\{l_1, l_2\}$ preserves the leader-pair sum identically at every step until its depth reaches $\le e_3 + 2$.

2. **(Regime B — Even Gap $\delta = 2$, $e_3 = e_1 - 2 \ge e_{\mathrm{sh}} + 2$):** By [[S2401]](3) with $\zeta_{12} = -1$, $x \in Q_{12}(+1)$, so $\tau_{l_2}(x) = +\tau_{l_1}(x)$, $\Sigma_{e_1}(x) = 2\tau_{l_1}(x) = -i\varpi^2\tau_{l_1}(x)$, and $\tau_{l_3}(x) \in \{\pm i \tau_{l_1}(x)\}$. Simultaneously subtracting $\varpi^{-e_1}$ from $\{l_1, l_2\}$ and $\varpi^{-e_3}$ from $l_3$ yields
   $$\varpi^{-e_1}\Sigma_{e_1}(x) + \varpi^{-e_3}\Sigma_{e_3}(x) = \varpi^{-e_3}\bigl(\tau_{l_3}(x) - i\tau_{l_1}(x)\bigr) \in \bigl\{0,\ 2\varpi^{-e_3}\tau_{l_3}(x)\bigr\} \subseteq \varpi^{-(e_3 - 2)} R,$$
   dropping the valuation of the 3-cell sum from $-e_1 = -(e_3 + 2)$ to $\ge -(e_3 - 2)$ in one step.

3. **(Regime C — Unit Gap $\delta = 1$, $e_3 = e_1 - 1 \ge e_{\mathrm{sh}} + 2$):** By [[S2401]](4) with $\zeta_{12} = -1$, $x \in Q_{12}(i) \sqcup Q_{12}(-i)$, so $\tau_{l_2}(x) = s(x)i\tau_{l_1}(x)$ ($s(x) \in \{\pm 1\}$), $\Sigma_{e_1}(x) = \varpi i^{(s(x)-1)/2}\tau_{l_1}(x)$, and $\tau_{l_3}(x) \equiv -i^{(s(x)-1)/2}\tau_{l_1}(x) \pmod{\varpi^2 R}$. Simultaneously subtracting $\varpi^{-e_1}$ from $\{l_1, l_2\}$ and $\varpi^{-e_3}$ from $l_3$ yields
   $$\varpi^{-e_1}\Sigma_{e_1}(x) + \varpi^{-e_3}\Sigma_{e_3}(x) = \varpi^{-e_3}\bigl(\tau_{l_3}(x) + i^{(s(x)-1)/2}\tau_{l_1}(x)\bigr) \in \varpi^{-(e_3 - 2)} R,$$
   dropping the valuation of the 3-cell sum from $-e_1 = -(e_3 + 1)$ to $\ge -(e_3 - 2)$ in one step.

## Description

Classifies the exact algebraic effect of shell-constant and component-root subtraction on deep 3-cells across the three valuation-gap regimes $\delta = e_1 - e_3 \ge 3$, $\delta = 2$, and $\delta = 1$ of [[S2401]]. In Regime A ($\delta \ge 3$), $\tau_{l_2}(x) = -\tau_{l_1}(x)$ holds identically on the 3-cell just as on a 2-cell, so subtracting any common reference $c_0$ from the leader pair $\{l_1, l_2\}$ leaves $c_{l_1}\tau_{l_1}(x) + c_{l_2}\tau_{l_2}(x)$ completely unchanged while dropping both coefficients to depth $\le e_3$.

## Evidence

Proved in `attacks/round31-argon/18-iterated-component-collapse-3cells.md`, Section 2 (Theorem 2.1).

Refuted in round 35: the counterexample is in `attacks/round35-repair/referee-X4.md`, under this card.

## History

- 2026-10-22 created in round 31 wave 2 by agent 18.
- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-X4.md`): Wrong. Clause 2: $\tau_{l_3}\in\{\pm i\tau_{l_1}\}$ and its display fail when $r_{l_1}\not\equiv r_{l_2}\pmod\varpi$; exact example confirmed. Clauses 1, 3 stand. |
- 2026-10-30 attacks/round35-repair/W2-L-report.md: clause 2 fails when $r_{l_1}\not\equiv r_{l_2}\pmod\varpi$; clauses 1, 3 are correct; successors S4026, S4027, S4028.
