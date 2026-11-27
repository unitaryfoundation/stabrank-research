---
id: S2404
aliases: [S2404]
kind: theorem
title: Deep 4-cell leader classification and equi-valuation affine parity hyperplane confinement
status: refereed
priority: archived
date: 2026-10-22
round: attacks/round31-argon
uses: [S2240, S2400, S4080]
assumes: []
concludes: []
related: [S2242, S2403, S2405]
proofs: [attacks/round31-argon/06-outside-layer-3cell-protrusion.md, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md, attacks/round36-referee/referee-N01.md]
superseded_by:
tags: [deep-4-cell, leader-classification, affine-parity-hyperplane, mu0-4, round31]
statement_sha: ac9277e8195f5699
---

## Statement

In the setting of [[S2400]], let $T = \{l_1, l_2, l_3, l_4\} \in \binom{H_{\mathrm{deep}}}{4}$ be ordered so that $e_1 \ge e_2 \ge e_3 \ge e_4 \ge e_{\mathrm{sh}} + 1$ ($e_j = -v_\varpi(c_{l_j})$), and suppose the deep 4-cell $C_T^{\mathrm{deep}} \setminus U_{\le T_*}$ is non-empty. Write $c_{l_j} = \varpi^{-e_j} u_j$ ($u_j \in R^\times$). Then:
1. **(Even Leader Count $|T_{\max}(T)| \in \{2, 4\}$):** By [[S2400]](1), $|T_{\max}(T)| \in \{2, 4\}$. Every 4-tuple with $e_1 > e_2$ ($|T_{\max}| = 1$) or $e_1 = e_2 = e_3 > e_4$ ($|T_{\max}| = 3$) satisfies $C_T^{\mathrm{deep}} \setminus U_{\le T_*} = \emptyset$.
2. **(Type $(2+1+1)$ Hierarchy $e_1 = e_2 > e_3 > e_4$):** If $e_1 = e_2 > e_3 > e_4 \ge e_{\mathrm{sh}} + 1$, let $\delta := e_1 - e_3 \ge 1$. At every $x \in C_T^{\mathrm{deep}} \setminus U_{\le T_*}$, the strict ultrametric triangle inequality at depth $-e_3$ forces
   $$v_\varpi\big(u_1 + u_2\bar{\tau}_{l_1}(x)\tau_{l_2}(x)\big) = \delta.$$
   Consequently, with $u_2 \equiv -u_1\bar{\zeta}_{12} \pmod{\varpi^3}$ ($\zeta_{12} \in \mu_4$), $C_T^{\mathrm{deep}} \setminus U_{\le T_*}$ is confined to $Q_{12}(i\zeta_{12}) \sqcup Q_{12}(-i\zeta_{12})$ if $\delta = 1$, to $Q_{12}(-\zeta_{12})$ if $\delta = 2$, and to $Q_{12}(\zeta_{12})$ if $\delta \ge 3$.
3. **(Type $(4)$ Equi-Valuation 4-Cell $e_1 = e_2 = e_3 = e_4 = e \ge e_{\mathrm{sh}} + 2$):** If all four pieces share the same valuation $e \ge e_{\mathrm{sh}} + 2$, let $\kappa_j \in \mu_4$ satisfy $u_j \equiv \kappa_j \pmod{\varpi^2}$ and write $\kappa_j \tau_{l_j}(x) = i^{\tilde{\lambda}_{l_j}(x)}(-1)^{\tilde{q}_{l_j}(x)}$ with $\tilde{\lambda}_{l_j} : A_T \to \mathbb{F}_2$ affine. Then reducing $\sum_{j=1}^4 u_j\tau_{l_j}(x) \equiv 0 \pmod{\varpi^2 = 2i}$ forces the affine parity hyperplane law
   $$\tilde{\lambda}_{l_1}(x) + \tilde{\lambda}_{l_2}(x) + \tilde{\lambda}_{l_3}(x) + \tilde{\lambda}_{l_4}(x) \equiv 0 \pmod 2 \qquad \forall x \in C_T^{\mathrm{deep}} \setminus U_{\le T_*}.$$
   Whenever $\sum_{j=1}^4 \lambda_{l_j}|_{A_T} \pmod 2$ is non-constant on $A_T$, the complementary codimension-1 affine hyperplane of $A_T$ is entirely contained in $U_{\le T_*} \cup \operatorname{Ov}_5(H_{\mathrm{deep}})$.

## Description

Extends the deep-cell valuation and phase-confinement analysis to $\mu_0 = 4$. On any 4-cell, odd-leader elimination ([[S2400]]) rules out $(1+...)$ and $(3+1)$ hierarchies; on $(2+1+1)$ hierarchies, the unique third piece at depth $e_3$ prevents the leading pair from cancelling past $-e_3$, locking $\omega_{12}(x)$ to the exact same atoms as a gap-$\delta$ 3-cell; and on equi-valuation $(4)$-cells, reducing modulo $\varpi^2 = 2i$ requires the number of real ($\pm 1$) and imaginary ($\pm i$) terms to be even, confining the 4-cell to an affine parity hyperplane $\sum_{j=1}^4 \tilde{\lambda}_{l_j}(x) \equiv 0 \pmod 2$.

## Evidence

Proved in `attacks/round31-argon/06-outside-layer-3cell-protrusion.md` Section 5 (Theorem 5.1).

## History

- 2026-10-22 created in round 31 by agent 06.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N01.md`): Minor. All clauses proved. $\lambda_{l_j}$ and the Clifford form of $\tau_l$ are not in the sealed setting of S2400; import them from route section 1.1, with $\tilde\lambda_{l_j}=\lambda_{l_j}+$const. |
- 2026-10-30 attacks/round36-referee/Z1-report.md: atom confinement in clause 2 rests on the profile S4080(0).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
