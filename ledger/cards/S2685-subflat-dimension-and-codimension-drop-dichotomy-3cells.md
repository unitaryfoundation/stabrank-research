---
id: S2685
aliases: [S2685]
kind: theorem
title: Subflat dimension and codimension-drop dichotomy for gap-1 and gap-2 3-cells via parity-hyperplane self-puncture
status: refuted
priority: high
date: 2026-10-22
created: 2026-10-22
round: attacks/round31-argon
uses: [S2142, S2341, S2342, S2420, S2680, S2681, S2682]
assumes: []
concludes: []
related: [S0023, S0045, S0351, S0622, S2149, S2422, S2687]
proofs: [attacks/round31-argon/20-top-shell-4overlap-parity-hyperplane.md, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
superseded_by: S4123
tags: [codimension-drop, 3-cell-dimension-bound, parity-hyperplane, self-puncture, reed-muller, round31, wave2]
statement_sha: 3ce4362459eaa1b5
---

## Statement

In the $\varpi^3$-normalized setting of [[S2680]], let $l_1 \ne l_2 \in H_{=e_1}$ and $l_3 \in H_{=e_3}$ have valuation gap $\delta := e_1 - e_3 \in \{1, 2\}$ with $e_3 \ge e_{\mathrm{sh}} + 2$, and suppose $C_{\{l_1, l_2, l_3\}}^{\mathrm{deep}} \setminus U_{\le T_*} \ne \emptyset$ and $T = \{l_1, l_2, l_3\}$ is flat-closed in $H_{\ge e_3}$. Define
$$d_4(T) := \max\Big(\{-1\} \cup \big\{\dim(A_{123} \cap A_{l_4}) : l_4 \in H_{\ge e_3} \setminus \{l_1, l_2, l_3\}\big\}\Big).$$
Then:
1. **($\delta = 1$ Dimension Bound vs. Hyperplane Confinement Dichotomy):** When $\delta = 1$ ($e_3 = e_1 - 1$):
   - If $\ell_{12}|_{A_{123}}$ is non-constant on $A_{123}$, then the covering of $H_{123}^{\mathrm{even}} \setminus U_{\le T_*}$ by $H_{\ge e_1-1} \setminus T$ ([[S2681]](3)) forces
     $$\dim A_{123} \le \max\big(T_*,\ d_4(T)\big) + \lceil\log_2 M\rceil + 1.$$
   - Conversely, whenever $\dim A_{123} \ge \max(T_*, d_4(T)) + \lceil\log_2 M\rceil + 2$, we must have $\ell_{12}|_{A_{123}} \equiv 1$ identically on $A_{123}$ ($A_{123} \subseteq H_{12}^{\mathrm{odd}}$) and $\hat{q}_{12}|_{A_{123}} \equiv \ell_{13}|_{A_{123}} \pmod 2$ identically on $A_{123}$ (so $r_{12}(A_{123}) = 0$ and $\rho_T \le 2$).
2. **($\delta = 2$ Dimension Bound vs. Single-Atom Confinement Dichotomy):** When $\delta = 2$ ($e_3 = e_1 - 2$):
   - If $\tau_{l_2}|_{A_{123}} \not\equiv +\tau_{l_1}|_{A_{123}}$ on $A_{123}$, then $|A_{123} \setminus Q_{123}(+1)| \ge \frac{1}{4} 2^{\dim A_{123}}$ ([[S2341]](1)), so the covering of $(A_{123} \setminus Q_{123}(+1)) \setminus U_{\le T_*}$ by $H_{\ge e_1-2} \setminus T$ ([[S2682]](1)) forces
     $$\dim A_{123} \le \max\big(T_*,\ d_4(T)\big) + \lceil\log_2 M\rceil + 2.$$
   - Conversely, whenever $\dim A_{123} \ge \max(T_*, d_4(T)) + \lceil\log_2 M\rceil + 3$, we must have $\tau_{l_2}(x) = +\tau_{l_1}(x)$ identically for all $x \in A_{123}$ ($A_{123} \subseteq Q_{12}(+1)$, so $r_{12}(A_{123}) = 0$ and $\rho_T \le 2$).
3. **(Universal Strict Codimension Drop $\operatorname{codim}_{A_{12}}(A_{123}) \ge 1$ Whenever $Q_{12}(-1) \ne \emptyset$):** Suppose $Q_{12}(-1) \ne \emptyset$ on $A_{12} = A_{l_1} \cap A_{l_2}$ (which holds by [[S2342]](2) whenever the leader 2-cell $C_{\{l_1, l_2\}}^{\mathrm{deep}} \setminus U_{\le T_*}$ is non-empty). Then for **every** $l_3 \in H_{\mathrm{deep}} \setminus \{l_1, l_2\}$ with $C_{\{l_1, l_2, l_3\}}^{\mathrm{deep}} \setminus U_{\le T_*} \ne \emptyset$ and $\dim A_{123} \ge \max(T_*, d_4(T)) + \lceil\log_2 M\rceil + 3$, we have $A_{123} \cap Q_{12}(-1) = \emptyset$, and hence $A_{123} \subsetneq A_{12}$ satisfies
   $$\operatorname{codim}_{A_{12}}(A_{123}) \ge 1 \qquad \big(\dim A_{123} \le \dim A_{12} - 1\big).$$

## Description

Combines the self-puncture laws [[S2681]] and [[S2682]] with subflat union bounds on $A_{123}$. Whenever $\dim A_{123}$ exceeds $\max(T_*, d_4(T)) + \lceil\log_2 M\rceil + 2$, the punctured complement $H_{123}^{\mathrm{even}}$ (for $\delta = 1$) or $A_{123} \setminus Q_{123}(+1)$ (for $\delta = 2$) is too large to be covered by $U_{\le T_*}$ and 4-intersections of dimension $\le d_4(T)$, so it must be empty on $A_{123}$. Whenever the leader pair $\{l_1, l_2\}$ has $Q_{12}(-1) \ne \emptyset$ on $A_{12}$ (e.g. an active 2-cell), this forces $A_{123}$ to be disjoint from $Q_{12}(-1)$, guaranteeing a strict dimension drop $\dim A_{123} \le \dim A_{12} - 1$.

## Evidence

Proved in `attacks/round31-argon/20-top-shell-4overlap-parity-hyperplane.md` Section 6 (Theorem 6.1).

Refuted in round 36: the counterexample is in `attacks/round36-referee/referee-N07.md`, under this card.

## History

- 2026-10-22 created in round 31 wave 2 by agent 20.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N07.md`): Wrong. (1) second conjunct uses S2681(4c), which needs $H_{\ge e_1-2}$, but $d_4$ bounds only $H_{\ge e_3}$; (3) fails at $\delta=3$ with empty 2-cell. Examples E1, E2. |
- 2026-10-30 Refuted, referee N07 examples E1, E2: sign lock and clause 3 fail as sealed. Successor S4123; attacks/round36-referee/Z5-report.md.
