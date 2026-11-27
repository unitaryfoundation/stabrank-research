---
id: S4122
aliases: [S4122]
kind: theorem
title: Modulo-varpi^3 deep 4-cell classification with dual parity laws and 2+2 lower-pair lock on the deep cell
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round36-referee
uses: [S2240, S2342, S2680]
assumes: []
concludes: []
related: [S2683, S2400, S2404, S0023, S0045, S0351, S0622, S2149, S2405, S2684, S2686, S2687]
proofs: [attacks/round31-argon/20-top-shell-4overlap-parity-hyperplane.md, attacks/round36-referee/referee-N07.md, attacks/round36-referee/Z5-note.md#s4122]
referees: [attacks/round36-referee/referee-N34.md]
superseded_by:
tags: [deep-4-cell, varpi3-expansion, dual-parity-law, 2plus2-hierarchy, equi-valuation-4cell, successor, round36]
lean:
statement_sha: 5d542ec484b51ad9
---

## Statement

In the $\varpi^3$-normalized setting of [[S2680]], let $T = \{l_1, l_2, l_3, l_4\} \in \binom{H_{\mathrm{deep}}}{4}$ be ordered so that $e_1 \ge e_2 \ge e_3 \ge e_4 \ge e_{\mathrm{sh}} + 1$ ($e_j = -v_\varpi(c_{l_j})$), with $A_T = \bigcap_{j=1}^4 A_{l_j} \ne \emptyset$ and $\tau_{l_j}(x) = i^{\tilde{\lambda}_{l_j}(x)}(-1)^{\tilde{q}_{l_j}(x)}$ ($\tilde{\lambda}_{l_j} : A_T \to \{0, 1\}$ affine linear, $\tilde{q}_{l_j} : A_T \to \mathbb{F}_2$ quadratic). Write $C_T^{\ge m} := \{x : T_{\ge m}(x) = T\}$. Then:
1. **(Universal Modulo-$\varpi^3$ Expansion of 4-Term Sums in $\mu_4$):** For any four $\tau_j = i^{\tilde{\lambda}_j}(-1)^{\tilde{q}_j} \in \mu_4$ ($j \in [4]$), since $\tau_j \equiv 1 + i\varpi\tilde{\lambda}_j + \varpi^2\tilde{q}_j \pmod{\varpi^3 R}$ and $2i\varpi = \varpi^3 \equiv 0 \pmod{\varpi^3 R}$, we have
   $$\sum_{j=1}^4 \tau_j \equiv i\varpi\Big(\sum_{j=1}^4 \tilde{\lambda}_j \bmod 2\Big) + \varpi^2\Big(\sum_{j=1}^4 \tilde{q}_j \bmod 2\Big) \pmod{\varpi^3 R}.$$
   In particular, $\sum_{j=1}^4 \tau_j \in \varpi^3 R$ **if and only if both** $\sum_{j=1}^4 \tilde{\lambda}_j \equiv 0 \pmod 2$ **and** $\sum_{j=1}^4 \tilde{q}_j \equiv 0 \pmod 2$.
2. **(Type $(4)$ Equi-Valuation 4-Cells $e_1 = e_2 = e_3 = e_4 = e \ge e_{\mathrm{sh}} + 3$ — Dual Linear & Quadratic Parity Laws):** At every point $x \in C_T^{\ge e-2} \setminus U_{\le T_*}$ (and in particular at every $x \in C_T^{\mathrm{deep}} \setminus U_{\le T_*}$), the four phases satisfy **both** the affine linear parity hyperplane equation and the quadratic sign-parity equation:
   $$\tilde{\lambda}_{l_1}(x) + \tilde{\lambda}_{l_2}(x) + \tilde{\lambda}_{l_3}(x) + \tilde{\lambda}_{l_4}(x) \equiv 0 \pmod 2 \quad \text{AND} \quad \tilde{q}_{l_1}(x) + \tilde{q}_{l_2}(x) + \tilde{q}_{l_3}(x) + \tilde{q}_{l_4}(x) \equiv 0 \pmod 2.$$
   More generally, at every point $x \in C_T^{H_{\max}} \setminus U_{\le T_*}$ of a top-shell 4-cell ($T \subseteq H_{\max}$, $E_{\max} \ge 3$), the lower-shell multiplicities are locked via
   $$\sum_{j=1}^4 \tilde{\lambda}_{l_j}(x) \equiv \big|T_{E_{\max}-1}(x)\big| \pmod 2, \qquad \text{and when } T_{E_{\max}-1}(x) = \emptyset: \quad \sum_{j=1}^4 \tilde{q}_{l_j}(x) \equiv \big|T_{E_{\max}-2}(x)\big| \pmod 2.$$
3. **(Type $(2+2)$ 4-Cells $e_1 = e_2 > e_3 = e_4 \ge e_{\mathrm{sh}} + 1$ with Gap $\delta := e_1 - e_3 \ge 1$):** Since $\tau_{l_3}(x) + \tau_{l_4}(x) \in \varpi R$ everywhere on $A_T$, the lower pair contributes $\varpi^\delta(\tau_{l_3}(x) + \tau_{l_4}(x)) \in \varpi^{\delta+1} R$:
   - **(3a) If $\delta = 1$ ($e_3 = e_4 = e_1 - 1 \ge e_{\mathrm{sh}} + 1$):** At every $x \in C_T^{\ge e_1-1} \setminus U_{\le T_*}$, $\tau_{l_1}(x) + \tau_{l_2}(x) \in \varpi^2 R$, confining $x$ to the **even** affine hyperplane $H_{12}^{\mathrm{even}} = \{\ell_{12}(x) = 0\}$ (disjoint from the $\delta = 1$ 3-cell locus $H_{12}^{\mathrm{odd}}$). If $e_3 \ge e_{\mathrm{sh}} + 2$, reducing modulo $\varpi^3 R$ locks $\tilde{q}_{l_2}(x) - \tilde{q}_{l_1}(x) + 1 \equiv \ell_{34}(x) \pmod 2$ on $C_T^{\ge e_1-2} \setminus U_{\le T_*}$.
   - **(3b) If $\delta \ge 2$ ($e_3 = e_4 \le e_1 - 2$ and $e_1 \ge e_{\mathrm{sh}} + 3$):** Since $\delta + 1 \ge 3$, every $x \in (C_T^{\ge e_1-2} \cup C_T^{\mathrm{deep}}) \setminus U_{\le T_*}$ satisfies $\tau_{l_1}(x) + \tau_{l_2}(x) \equiv 0 \pmod{\varpi^3 R}$, confining the top pair to the **single anti-aligned atom** $Q_{12}(-1) = \{\tau_{l_2}(x) = -\tau_{l_1}(x)\}$. If in addition $c_{l_1} - c_{l_2} \in \varpi^{-e_{\mathrm{sh}}} R$ and $e_3 \ge e_{\mathrm{sh}} + 3$, then every $x \in C_T^{\mathrm{deep}} \setminus U_{\le T_*}$ satisfies $\tau_{l_4}(x) = -\tau_{l_3}(x)$ (so $x \in Q_{12}(-1) \cap Q_{34}(-1)$), and if $C_T^{\mathrm{deep}} \setminus U_{\le T_*} \ne \emptyset$ then $c_{l_3} - c_{l_4} \in \varpi^{-e_{\mathrm{sh}}} R$.

## Description

Successor of S2683, a drop-in. Only clause (3b) changes.

What was wrong. S2683(3b) stated its last sentence on $C_T^{\ge e_1-2} \setminus U_{\le T_*}$. There a piece of depth $e_3 - 1$ may be active, and then $\tau_{l_3} + \tau_{l_4}$ has valuation 1. Referee N07, example E3: $k = 2$, $n = 5$, $T_* = 2$, depths $5, 5, 3, 3, 2$, with $\tau_{l_4}(x_0) = i \ne -1 = -\tau_{l_3}(x_0)$ at $x_0 = 0^5$. The route's "effective 2-cell" needs $T_{\mathrm{deep}}(x) = T$, so the last sentence now lives on $C_T^{\mathrm{deep}} \setminus U_{\le T_*}$.

The first sentence of (3b) is also stated on $C_T^{\mathrm{deep}} \setminus U_{\le T_*}$. As sealed it was vacuous for $\delta \ge 3$, since then $T \not\subseteq H_{\ge e_1-2}$, while S3682 and S2943 need it on the deep cell at every $\delta \ge 2$. This is the route's own form, Theorem 4.2(2b).

Every live user of the old (3b) reads it on the deep cell $\Omega_T^\circ$.

## Evidence

- `attacks/round31-argon/20-top-shell-4overlap-parity-hyperplane.md` section 4, Lemma 4.1 and Theorem 4.2.
- `attacks/round36-referee/referee-N07.md`, "Clauses that stand" and example E3.
- `attacks/round36-referee/Z5-note.md`, section S4122.

## History

- 2026-10-30 created in round 36 by agent Z5, successor of S2683.
- 2026-10-30 Created in round 36 as successor of S2683, with clause (3b) on the deep cell; attacks/round36-referee/Z5-report.md.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N34.md`): Correct. Each clause recomputed from S2240(1), S2680(1) and the expansion of $\mu_4$ mod $\varpi^3$. Clause (3b) on the deep cell is proved in Z5-note and I recheck it. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
