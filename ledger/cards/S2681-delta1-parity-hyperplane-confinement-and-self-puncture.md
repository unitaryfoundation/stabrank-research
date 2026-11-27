---
id: S2681
aliases: [S2681]
kind: theorem
title: Delta-1 parity-hyperplane confinement, complementary-hyperplane self-puncture, and Kraft 4-overlap law on deep 3-cells
status: refereed
priority: archived
date: 2026-10-22
created: 2026-10-22
round: attacks/round31-argon
uses: [S2342, S2680]
assumes: []
concludes: []
related: [S0023, S0045, S0351, S0622, S2149, S2402, S2404, S2682, S2685, S2687, S4080]
proofs: [attacks/round31-argon/20-top-shell-4overlap-parity-hyperplane.md, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md, attacks/round36-referee/referee-N07.md]
superseded_by:
tags: [delta-1, parity-hyperplane, self-puncture, 3-cell-confinement, kraft-4-overlap, codimension-drop, round31, wave2]
statement_sha: fb1e0565ab3fecf9
---

## Statement

In the $\varpi^3$-normalized setting of [[S2680]], fix an integer shallow cutoff $e_{\mathrm{sh}} \ge 0$, let $e_1 \ge e_{\mathrm{sh}} + 2$, and let $l_1 \ne l_2 \in H_{=e_1}$ and $l_3 \in H_{=e_1-1}$ ($\delta = e_1 - e_3 = 1$) with $A_{12} := A_{l_1} \cap A_{l_2}$ and $A_{123} := A_{l_1} \cap A_{l_2} \cap A_{l_3} \ne \emptyset$. Let $\ell_{12}(x) := (q_{l_2}(x) - q_{l_1}(x)) \bmod 2 = \tilde{\lambda}_{l_2}(x) - \tilde{\lambda}_{l_1}(x) \pmod 2$ be the affine $\mathbb{F}_2$-linear phase-parity functional on $A_{12}$, and let $C_{\{l_1, l_2, l_3\}}^{\ge e_1-1} := \{x \in \mathbb{F}_2^n : T_{\ge e_1-1}(x) = \{l_1, l_2, l_3\}\} \supseteq C_{\{l_1, l_2, l_3\}}^{\mathrm{deep}}$. Then:
1. **(Pointwise Odd-Parity Confinement $\ell_{12}(x) = 1$):** At every point $x \in C_{\{l_1, l_2, l_3\}}^{\ge e_1-1} \setminus U_{\le T_*}$ (and hence at every $x \in C_{\{l_1, l_2, l_3\}}^{\mathrm{deep}} \setminus U_{\le T_*}$), we must have
   $$\ell_{12}(x) = \big(q_{l_2}(x) - q_{l_1}(x)\big) \bmod 2 = 1 \qquad \Big(\text{i.e., } \frac{\tau_{l_2}(x)}{\tau_{l_1}(x)} \in \{+i, -i\},\ v_\varpi\big(\tau_{l_1}(x) + \tau_{l_2}(x)\big) = 1\Big).$$
2. **(Complete 3-Cell Extinction when $\ell_{12}|_{A_{123}} \equiv 0$):** If $\ell_{12}|_{A_{123}} \equiv 0$ identically on $A_{123}$ (in particular, whenever $q_{l_1} \equiv q_{l_2} \pmod 2$ on $A_{12}$), then
   $$C_{\{l_1, l_2, l_3\}}^{\ge e_1-1} \setminus U_{\le T_*} = \emptyset \qquad \text{and} \qquad C_{\{l_1, l_2, l_3\}}^{\mathrm{deep}} \setminus U_{\le T_*} = \emptyset,$$
   and $100\%$ of $A_{123} \setminus U_{\le T_*}$ is forced into a 4-tuple overlap with $H_{\ge e_1-1} \setminus \{l_1, l_2, l_3\}$:
   $$A_{123} \setminus U_{\le T_*} \subseteq \bigcup_{l_4 \in H_{\ge e_1-1} \setminus \{l_1, l_2, l_3\}} (A_{123} \cap A_{l_4}) \subseteq \operatorname{Ov}_4(H_{\ge e_1-1}).$$
3. **(Complementary-Hyperplane Self-Puncture & Kraft 4-Overlap Law when $\ell_{12}|_{A_{123}}$ is Non-Constant):** If $\ell_{12}|_{A_{123}}$ is non-constant on $A_{123}$, then the **entire codimension-1 affine hyperplane** $H_{123}^{\mathrm{even}} := \{x \in A_{123} : \ell_{12}(x) = 0\} \subset A_{123}$ ($\dim H_{123}^{\mathrm{even}} = \dim A_{123} - 1$) is completely disjoint from $C_{\{l_1, l_2, l_3\}}^{\ge e_1-1} \setminus U_{\le T_*}$ and is covered by affine subflats from $H_{\ge e_1-1} \setminus \{l_1, l_2, l_3\}$:
   $$H_{123}^{\mathrm{even}} \setminus U_{\le T_*} \subseteq \bigcup_{l_4 \in H_{\ge e_1-1} \setminus \{l_1, l_2, l_3\}} \big(H_{123}^{\mathrm{even}} \cap A_{l_4}\big) \subseteq \operatorname{Ov}_4(H_{\ge e_1-1}).$$
   When $\dim A_{123} \ge T_* + \lceil\log_2(2|L|)\rceil + 1$, the Kraft Sum Rule on the affine flat $H_{123}^{\mathrm{even}}$ guarantees a fourth piece $l_4 \in H_{\ge e_1-1} \setminus \{l_1, l_2, l_3\}$ satisfying
   $$\operatorname{codim}_{H_{123}^{\mathrm{even}}}(H_{123}^{\mathrm{even}} \cap A_{l_4}) \le \big\lceil\log_2\big(|H_{\ge e_1-1}| - 3\big)\big\rceil + 1 \implies \operatorname{codim}_{A_{123}}(A_{123} \cap A_{l_4}) \le \big\lceil\log_2\big(|H_{\ge e_1-1}| - 3\big)\big\rceil + 2.$$
4. **(Strict Codimension Drop or Empty 2-Cell when $\ell_{12}|_{A_{123}} \equiv 1$ is Constant, plus Modulo-$\varpi^3$ Sign Lock):** If $\ell_{12}|_{A_{123}} \equiv 1$ is constant on $A_{123}$, then:
   - If $\ell_{12}$ is non-constant on $A_{12}$, then $A_{123} \subseteq H_{12}^{\mathrm{odd}} := \{x \in A_{12} : \ell_{12}(x) = 1\} \subsetneq A_{12}$, forcing $\operatorname{codim}_{A_{12}}(A_{123}) \ge 1$ ($\dim A_{123} \le \dim A_{12} - 1$).
   - If $\ell_{12} \equiv 1$ on all of $A_{12}$, then $Q_{12}(-1) = \emptyset$, so $C_{\{l_1, l_2\}}^{\mathrm{deep}} \setminus U_{\le T_*} = \emptyset$ by [[S2342]](2).
   - Whenever $e_1 \ge e_{\mathrm{sh}} + 3$, at every $x \in C_{\{l_1, l_2, l_3\}}^{\ge e_1-2} \setminus U_{\le T_*}$, reducing modulo $\varpi^3 R$ forces $\hat{q}_{12}(x) := \tilde{q}_{l_2}(x) - \tilde{q}_{l_1}(x) + \tilde{\lambda}_{l_1}(x) \equiv \ell_{13}(x) \pmod 2$, so $\{x \in H_{123}^{\mathrm{odd}} : \hat{q}_{12}(x) \not\equiv \ell_{13}(x) \pmod 2\} \setminus U_{\le T_*} \subseteq \operatorname{Ov}_4(H_{\ge e_1-2})$.

## Description

Proves the $\delta = 1$ Parity-Hyperplane Confinement & Self-Puncture Law. At any point $x \in A_{123}$ where $\ell_{12}(x) = 0$, the top pair sum $\tau_1(x) + \tau_2(x) \in \{0, \pm 2\tau_1(x)\} \subset \varpi^2 R$ vanishes past depth $e_1 - 1$, leaving the third piece $l_3 \in H_{=e_1-1}$ isolated modulo $\varpi$. Because $\ell_{12}$ is an affine linear functional on $A_{123}$ (not a curved quadric), its zero locus $H_{123}^{\mathrm{even}}$ is an actual affine flat (either all of $A_{123}$, a codimension-1 hyperplane of $A_{123}$, or empty when $\operatorname{codim}_{A_{12}}(A_{123}) \ge 1$), allowing the Kraft Sum Rule to be applied directly to $H_{123}^{\mathrm{even}}$ to produce a small-codimension 4-overlap in $H_{\ge e_1-1}$.

## Evidence

Proved in `attacks/round31-argon/20-top-shell-4overlap-parity-hyperplane.md` Section 2 (Theorem 2.1).

## History

- 2026-10-22 created in round 31 wave 2 by agent 20.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N07.md`): Minor. All clauses proved; at $e_1=e_{\mathrm{sh}}+2$ the citation of S2342(2) in (4) does not apply, repaired in one line by the mod $\varpi^2$ congruence. |
- 2026-10-30 attacks/round36-referee/Z1-report.md: proof is direct (attacks/round36-referee/referee-N07.md). Its sign lock (4c) agrees with S4080(4b), not with the swapped sealed S2401 form.
- 2026-10-30 Round 36: uses trimmed per referee N07; attacks/round36-referee/Z5-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
