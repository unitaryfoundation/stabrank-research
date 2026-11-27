---
id: S4123
aliases: [S4123]
kind: theorem
title: Subflat dimension and codimension-drop dichotomy for gap-1 and gap-2 3-cells, corrected sign lock and range
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round36-referee
uses: [S2342, S2400, S2680, S2681, S2682, S4261, S4262]
assumes: []
concludes: []
related: [S2685, S0023, S0045, S0351, S0622, S2149, S2422, S2687]
proofs: [attacks/round31-argon/20-top-shell-4overlap-parity-hyperplane.md, attacks/round36-referee/referee-N07.md, attacks/round36-referee/Z5-note.md#s4123]
referees: [attacks/round37-referee/referee-R32.md]
superseded_by:
tags: [codimension-drop, 3-cell-dimension-bound, parity-hyperplane, self-puncture, reed-muller, successor, round36]
lean:
statement_sha: c8f126d8ddc313f9
---

## Statement

In the $\varpi^3$-normalized setting of [[S2680]], with $e_{\mathrm{sh}} \ge 0$ and $H_{\mathrm{deep}}$ as in [[S2681]], let $l_1 \ne l_2 \in H_{=e_1}$ and $l_3 \in H_{=e_3}$ have valuation gap $\delta := e_1 - e_3 \in \{1, 2\}$ with $e_3 \ge e_{\mathrm{sh}} + 2$, and suppose $C_{\{l_1, l_2, l_3\}}^{\mathrm{deep}} \setminus U_{\le T_*} \ne \emptyset$ and $T = \{l_1, l_2, l_3\}$ is flat-closed in $H_{\ge e_3}$, that is, no $l \in H_{\ge e_3} \setminus T$ has $A_l \supseteq A_{123}$. Define
$$d_4(T) := \max\Big(\{-1\} \cup \big\{\dim(A_{123} \cap A_{l_4}) : l_4 \in H_{\ge e_3} \setminus T\big\}\Big), \qquad d_4'(T) := \max\Big(\{-1\} \cup \big\{\dim(A_{123} \cap A_{l_4}) : l_4 \in H_{\ge e_1-2} \setminus T\big\}\Big),$$
and on $A_{123}$ put $\ell_{13} := \tilde{\lambda}_{l_3} - \tilde{\lambda}_{l_1} \bmod 2$, $\hat{q}_{12} := \tilde{q}_{l_2} - \tilde{q}_{l_1} + \tilde{\lambda}_{l_1} \bmod 2$, and let $r_{12}(A_{123})$ be the rank of the form $r_{ll'}$ of [[S2341]] on $\operatorname{dir}(A_{123})$. Then:
1. **($\delta = 1$ Dimension Bound vs. Hyperplane Confinement Dichotomy):** When $\delta = 1$ ($e_3 = e_1 - 1$):
   - If $\ell_{12}|_{A_{123}}$ is non-constant on $A_{123}$, then the covering of $H_{123}^{\mathrm{even}} \setminus U_{\le T_*}$ by $H_{\ge e_1-1} \setminus T$ ([[S2681]](3)) forces
     $$\dim A_{123} \le \max\big(T_*,\ d_4(T)\big) + \lceil\log_2 M\rceil + 1.$$
   - Conversely, whenever $\dim A_{123} \ge \max(T_*, d_4(T)) + \lceil\log_2 M\rceil + 2$, we must have $\ell_{12}|_{A_{123}} \equiv 1$ identically on $A_{123}$ ($A_{123} \subseteq H_{12}^{\mathrm{odd}}$).
   - If moreover $\dim A_{123} \ge \max(T_*, d_4'(T)) + \lceil\log_2 M\rceil + 2$, then $\hat{q}_{12}|_{A_{123}} \equiv \ell_{13}|_{A_{123}} \pmod 2$ identically on $A_{123}$, so $\tau_{l_2} = i(-1)^{\ell_{13}}\tau_{l_1}$ on $A_{123}$ and $r_{12}(A_{123}) = 0$.
2. **($\delta = 2$ Dimension Bound vs. Single-Atom Confinement Dichotomy):** When $\delta = 2$ ($e_3 = e_1 - 2$):
   - If $\tau_{l_2}|_{A_{123}} \not\equiv +\tau_{l_1}|_{A_{123}}$ on $A_{123}$, then $|A_{123} \setminus Q_{123}(+1)| \ge \frac{1}{4} 2^{\dim A_{123}}$, so the covering of $(A_{123} \setminus Q_{123}(+1)) \setminus U_{\le T_*}$ by $H_{\ge e_1-2} \setminus T$ ([[S2682]](1)) forces
     $$\dim A_{123} \le \max\big(T_*,\ d_4(T)\big) + \lceil\log_2 M\rceil + 2.$$
   - Conversely, whenever $\dim A_{123} \ge \max(T_*, d_4(T)) + \lceil\log_2 M\rceil + 3$, we must have $\tau_{l_2}(x) = +\tau_{l_1}(x)$ identically for all $x \in A_{123}$ ($A_{123} \subseteq Q_{12}(+1)$, so $r_{12}(A_{123}) = 0$ and $\rho_T \le 2$).
3. **(Strict Codimension Drop $\operatorname{codim}_{A_{12}}(A_{123}) \ge 1$ Whenever $Q_{12}(-1) \ne \emptyset$):** Suppose $Q_{12}(-1) \ne \emptyset$ on $A_{12} = A_{l_1} \cap A_{l_2}$ and $\dim A_{123} \ge \max(T_*, d_4(T)) + \lceil\log_2 M\rceil + 3$. Then $A_{123} \cap Q_{12}(-1) = \emptyset$, and hence $A_{123} \subsetneq A_{12}$ satisfies
   $$\operatorname{codim}_{A_{12}}(A_{123}) \ge 1 \qquad \big(\dim A_{123} \le \dim A_{12} - 1\big).$$
   If the leader 2-cell $C_{\{l_1, l_2\}}^{\mathrm{deep}} \setminus U_{\le T_*}$ is non-empty, then $Q_{12}(-1) \ne \emptyset$ by [[S2342]](2), and the gap hypothesis of this clause is automatic: every $l_3 \in H_{\ge e_{\mathrm{sh}}+2} \setminus \{l_1, l_2\}$ with $C_{\{l_1, l_2, l_3\}}^{\mathrm{deep}} \setminus U_{\le T_*} \ne \emptyset$ has $\delta \in \{1, 2\}$ ([[S2400]], [[S2682]](2)).

## Description

Successor of S2685, stating what stands.

What was wrong in S2685 (`attacks/round36-referee/referee-N07.md`):

1. Clause 1, second bullet, conjunct $\hat{q}_{12} \equiv \ell_{13}$. It rests on S2681(4c), which needs a cover by $H_{\ge e_1-2}$, while $d_4$ bounds only $H_{\ge e_3} = H_{\ge e_1-1}$. Example E1: $k = 2$, $n = 10$, $\hat{q}_{12} = x_1$, $\ell_{13} = x_2$, $\rho_T = 3$. The conjunct now has its own threshold with $d_4'$; at $\delta = 2$ one has $d_4' = d_4$. A piece of $H_{\ge e_1-2} \setminus T$ containing $A_{123}$ makes the threshold fail, so no further flat-closure is needed.
2. The parenthetical $\rho_T \le 2$ at $\delta = 1$. The route gives no proof even under the corrected conjunct, and no user reads it. It is dropped. At $\delta = 2$ it is immediate.
3. Clause 3 for every $l_3 \in H_{\mathrm{deep}}$ under $Q_{12}(-1) \ne \emptyset$ alone. Example E2 has $\delta = 3$, $Q_{12}(-1) \ne \emptyset$, an empty 2-cell, and $A_{123} = A_{12}$. The route derives $\delta \in \{1, 2\}$ from the 2-cell, which the hypothesis does not give. Clause 3 now keeps the header's gap, and drops it only when the 2-cell is non-empty.

The live user S2687 reads none of the failed clauses.

## Evidence

- `attacks/round31-argon/20-top-shell-4overlap-parity-hyperplane.md` section 6, Theorem 6.1.
- `attacks/round36-referee/referee-N07.md`, "Clauses that stand", examples E1, E2.
- `attacks/round36-referee/Z5-note.md`, section S4123.

## History

- 2026-10-30 created in round 36 by agent Z5, successor of S2685.
- 2026-10-30 Created in round 36 as successor of S2685, with the sign lock under its own threshold and clause 3 narrowed; attacks/round36-referee/Z5-report.md.
- 2026-10-31 Uses the form of $r_{ll'}$ and the $\frac34$ atom bound on $A_{123}$, now S4262(1); see attacks/round36-referee/Y10-report.md.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R32.md`): Correct. Direct covers plus Reed-Muller give each bound. $d_4'$ covers S2681(4c). $\hat q_{12}\equiv\ell_{13}$ and $r_{12}=0$ recomputed. Last sentence: S2400, S2342(2), S2682(2). |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
