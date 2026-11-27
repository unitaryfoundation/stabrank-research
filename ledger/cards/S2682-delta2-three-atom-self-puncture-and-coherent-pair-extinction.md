---
id: S2682
aliases: [S2682]
kind: theorem
title: Delta-2 single-atom confinement, three-atom self-puncture, and global extinction of delta-ge-3 and coherent-pair 3-cells
status: refereed
priority: archived
date: 2026-10-22
created: 2026-10-22
round: attacks/round31-argon
uses: [S2240, S2342, S2400, S2680, S4080, S4262]
assumes: []
concludes: []
related: [S0023, S0045, S0351, S0622, S2149, S2404, S2685, S2687, S4081]
proofs: [attacks/round31-argon/20-top-shell-4overlap-parity-hyperplane.md, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md, attacks/round36-referee/referee-N07.md]
superseded_by:
tags: [delta-2, three-atom-self-puncture, delta-ge-3-extinction, coherent-pair-extinction, 3-cell-pruning, round31, wave2]
statement_sha: c246390b1ce6cf15
---

## Statement

In the $\varpi^3$-normalized setting of [[S2680]], fix $e_{\mathrm{sh}} \ge 0$ and let $l_1 \ne l_2 \in H_{=e_1}$ ($e_1 \ge e_{\mathrm{sh}} + 3$). Then:
1. **($\delta = 2$ Confinement to $Q_{123}(+1)$ and Stratified Three-Atom Self-Puncture):** Let $l_3 \in H_{=e_1-2}$ ($\delta = e_1 - e_3 = 2$) with $A_{123} = A_{l_1} \cap A_{l_2} \cap A_{l_3} \ne \emptyset$, and suppose $e_1 \ge e_{\mathrm{sh}} + 4$ (or $e_1 = E_{\max} = 3, e_{\mathrm{sh}} = 0$ on $\mathbb{F}_2^n \setminus (\Lambda_k \cup U_{\le T_*})$). At every point $x \in C_{\{l_1, l_2, l_3\}}^{\ge e_1-2} \setminus U_{\le T_*}$, reducing modulo $\varpi^3 R$ gives $\tau_{l_1}(x) + \tau_{l_2}(x) + \varpi^2\tau_{l_3}(x) \equiv 0 \pmod{\varpi^3 R}$, which holds **if and only if $\tau_{l_2}(x) = +\tau_{l_1}(x)$** ($x \in Q_{123}(+1)$, i.e., $\ell_{12}(x) = 0$ and $\tilde{q}_{l_2}(x) \equiv \tilde{q}_{l_1}(x) \pmod 2$). The three remaining phase atoms of $A_{123}$ are forced into 4-overlaps with stratified depth:
   - **(1a) Intermediate-Shell Hyperplane Forcing on $H_{123}^{\mathrm{odd}}$:** The odd affine hyperplane $H_{123}^{\mathrm{odd}} := \{x \in A_{123} : \ell_{12}(x) = 1\} = Q_{123}(+i) \sqcup Q_{123}(-i)$ has $v_\varpi(\tau_{l_1}(x) + \tau_{l_2}(x)) = 1$, forcing a fourth piece from the strictly deeper stratum $H_{\ge e_1-1} \setminus \{l_1, l_2\}$:
     $$H_{123}^{\mathrm{odd}} \setminus U_{\le T_*} \subseteq \bigcup_{l_4 \in H_{\ge e_1-1} \setminus \{l_1, l_2\}} \big(H_{123}^{\mathrm{odd}} \cap A_{l_4}\big) \subseteq \operatorname{Ov}_4(H_{\ge e_1-2}).$$
   - **(1b) Anti-Aligned Atom Forcing on $Q_{123}(-1)$:** The atom $Q_{123}(-1) := \{x \in A_{123} : \tau_{l_2}(x) = -\tau_{l_1}(x)\}$ has $\tau_{l_1}(x) + \tau_{l_2}(x) = 0$, leaving $l_3$ isolated at depth $e_1 - 2$ and forcing:
     $$Q_{123}(-1) \setminus U_{\le T_*} \subseteq \bigcup_{l_4 \in H_{\ge e_1-2} \setminus \{l_1, l_2, l_3\}} \big(Q_{123}(-1) \cap A_{l_4}\big) \subseteq \operatorname{Ov}_4(H_{\ge e_1-2}).$$
   - **(1c) Complete Extinction Criterion:** If $\ell_{12}|_{A_{123}} \equiv 1$ on $A_{123}$ OR $\tau_{l_2}|_{A_{123}} = -\tau_{l_1}|_{A_{123}}$ on $A_{123}$, then $Q_{123}(+1) = \emptyset$, so $C_{\{l_1, l_2, l_3\}}^{\ge e_1-2} \setminus U_{\le T_*} = C_{\{l_1, l_2, l_3\}}^{\mathrm{deep}} \setminus U_{\le T_*} = \emptyset$.
2. **(Global Extinction of All $Q_{12}(-1)$ 3-Cells and All $\delta \ge 3$ 3-Cells on Component-Linked Pairs):** Suppose $l_1, l_2 \in H_{=e_1}$ ($e_1 \ge e_{\mathrm{sh}} + 3$) satisfy $c_{l_1} - c_{l_2} \in \varpi^{-e_{\mathrm{sh}}} R$ (which by [[S2342]](2)-(3) holds whenever $C_{\{l_1, l_2\}}^{\mathrm{deep}} \setminus U_{\le T_*} \ne \emptyset$, or whenever $l_1, l_2$ lie in the same connected component of the active 2-cell graph $\Gamma_2^{\mathrm{deep}}$). Then at every point $x \in Q_{12}(-1) \setminus U_{\le T_*}$ (both inside $\Lambda_k$ and outside $\Lambda_k$), $c_{l_1}\tau_{l_1}(x) + c_{l_2}\tau_{l_2}(x) = (c_{l_1} - c_{l_2})\tau_{l_1}(x) \in \varpi^{-e_{\mathrm{sh}}} R$, so $\sum_{l \in T_{\mathrm{deep}}(x) \setminus \{l_1, l_2\}} c_l \tau_l(x) \in \varpi^{-e_{\mathrm{sh}}} R$. By [[S2400]](1), either $T_{\mathrm{deep}}(x) = \{l_1, l_2\}$ or $|T_{\mathrm{deep}}(x) \setminus \{l_1, l_2\}| \ge 2$ is even on leaders. Consequently:
   - $Q_{12}(-1) \setminus U_{\le T_*} \subseteq C_{\{l_1, l_2\}}^{\mathrm{deep}} \sqcup (Q_{12}(-1) \cap \operatorname{Ov}_4(H_{\mathrm{deep}}))$;
   - For **every** $l_3 \in H_{\mathrm{deep}} \setminus \{l_1, l_2\}$, $C_{\{l_1, l_2, l_3\}}^{\mathrm{deep}} \setminus U_{\le T_*}$ is disjoint from $Q_{12}(-1)$;
   - For **every** $l_3 \in H_{\mathrm{deep}}$ with $e_3 \le e_1 - 3$ ($\delta \ge 3$), since $C_{\{l_1, l_2, l_3\}}^{\mathrm{deep}} \setminus U_{\le T_*} \subseteq Q_{12}(-1)$ by [[S2401]](2), the 3-cell is **globally empty on all of $\mathbb{F}_2^n \setminus U_{\le T_*}$ (both inside and outside $\Lambda_k$)**:
     $$e_1 - e_3 \ge 3 \implies C_{\{l_1, l_2, l_3\}}^{\mathrm{deep}} \setminus U_{\le T_*} = \emptyset \quad \text{and} \quad A_{123} \setminus U_{\le T_*} \subseteq \operatorname{Ov}_4(H_{\mathrm{deep}}).$$
3. **(Complete 3-Cell Extinction on Coherent Code-Merging Pairs of [[S2341]]):** If $\{l_1, l_2\} \subseteq H_{=e_1}$ ($e_1 \ge e_{\mathrm{sh}} + 3$) is a coherent partner pair from Branch 1 of [[S2341]] ($C_{\{l_1, l_2\}}^{\mathrm{deep}} \setminus U_{\le T_*} \ne \emptyset$ and $\tau_{l_2} = -\tau_{l_1}$ on all of $A_{12}$, so $Q_{12}(-1) = A_{12}$), then
   $$C_{\{l_1, l_2, l_3\}}^{\mathrm{deep}} \setminus U_{\le T_*} = \emptyset \qquad \forall l_3 \in H_{\mathrm{deep}} \setminus \{l_1, l_2\},$$
   and $(A_{l_1} \cap A_{l_2}) \setminus (U_{\le T_*} \cup C_{\{l_1, l_2\}}^{\mathrm{deep}}) \subseteq \operatorname{Ov}_4(H_{\mathrm{deep}})$ (skipping $\operatorname{Ov}_3(H_{\mathrm{deep}})$ completely).

## Description

Establishes the $\delta = 2$ Three-Atom Self-Puncture Law and a major strengthening of [[S2402]](2) and [[S2403]]: whenever $l_1, l_2 \in H_{\ge e_{\mathrm{sh}}+3}$ are linked in the active 2-cell graph $\Gamma_2^{\mathrm{deep}}$ (so $c_{l_1} - c_{l_2} \in \varpi^{-e_{\mathrm{sh}}} R$ by [[S2342]]), their sum $(c_{l_1} - c_{l_2})\tau_{l_1}(x)$ is already shallow at **every** point of $Q_{12}(-1)$ (even inside $\Lambda_k$). Subtracting it leaves the remaining active pieces $T_{\mathrm{deep}}(x) \setminus \{l_1, l_2\}$ subject to the even-leader parity law [[S2400]], which forbids any singleton $T_{\mathrm{deep}}(x) \setminus \{l_1, l_2\} = \{l_3\}$ on $Q_{12}(-1)$. This globally eliminates all $\delta \ge 3$ 3-cells on $\mathbb{F}_2^n \setminus U_{\le T_*}$ (including on $\Lambda_k$) and proves that coherent Branch-1 pairs of [[S2341]] cannot form any deep 3-cells at all.

## Evidence

Proved in `attacks/round31-argon/20-top-shell-4overlap-parity-hyperplane.md` Section 3 (Theorem 3.1).

## History

- 2026-10-22 created in round 31 wave 2 by agent 20.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N07.md`): Correct. Confinement needs only $e_1\ge3$; subtraction on $Q_{12}(-1)$ and S2401(2) give all extinctions. |
- 2026-10-30 attacks/round36-referee/Z1-report.md: clause 2 uses S2401(2), now S4080(2). S2402 is never invoked (attacks/round36-referee/referee-N07.md).
- 2026-10-30 Round 36: uses trimmed per referee N07; attacks/round36-referee/Z5-report.md.
- 2026-10-31 Clause 3 names Branch 1 with its own parenthesis as hypothesis, and that branch is S4262(3)(a); see attacks/round36-referee/Y10-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
