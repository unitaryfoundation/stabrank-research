---
id: S2864
aliases: [S2864]
kind: proposition
title: Zero symplectic rank affine-coset decomposition and coherent code merging on deep pair intersections
status: refereed
priority: archived
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S2240, S2242, S2342, S2403, S2860, S4261]
assumes: []
concludes: []
related: [S2149, S2343, S2566]
proofs: [attacks/round31-argon/29-quadric-atom-bent-cover-obstruction.md, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md, attacks/round36-referee/referee-N13.md]
superseded_by:
tags: [zero-symplectic-rank, code-merging, affine-coset, deep-2-cell, round31]
statement_sha: 0ededa8be589461d
---

## Statement

In the setting of [[S2342]] and [[S2860]], let $l_1 \ne l_2 \in H_{=E}$ ($E \ge e_{\mathrm{sh}} + 3$) be $\varpi^3$-normalized deep pieces with non-empty intersection $A_{12} = A_{l_1} \cap A_{l_2}$, $c_1 := \mathrm{codim}_{A_{l_1}}(A_{12})$, $c_2 := \mathrm{codim}_{A_{l_2}}(A_{12})$, and zero relative symplectic rank $r_{12} = 0$ ($B_{\beta_{12}}|_{W_{12}^0 \times W_{12}^0} \equiv 0$). Then:
1. **(Affine Subflat Structure of $Q_{12}(-1)$ and Its Complementary Cosets):**
   Each of the four phase atoms $Q_{12}(\pm 1), Q_{12}(\pm i)$ is an affine subflat of $A_{12}$ (or empty). For the 2-cell target atom $Q_{12}(-1) = \{x \in A_{12} : \tau_{l_2}(x) = -\tau_{l_1}(x)\}$:
   - **Subcase 1a ($Q_{12}(-1) = A_{12}$, codimension $0$):** $\tau_{l_2}(x) = -\tau_{l_1}(x)$ holds identically on $100\%$ of $A_{12}$, $\tilde{r}_{12} = 0$, $|\langle s_{l_1} | s_{l_2} \rangle|^2 = 2^{-(c_1 + c_2)}$, $\dim \mathcal{C}(s_{l_1}, s_{l_2}) = 2^{c_1 + c_2}$, and $c_{l_1}\tau_{l_1}(x) + c_{l_2}\tau_{l_2}(x) = (c_{l_1} - c_{l_2})\tau_{l_1}(x)$ on all of $A_{12}$.
   - **Subcase 1b ($Q_{12}(-1) = \emptyset$):** $C_{\{l_1, l_2\}}^{\mathrm{deep}} \setminus U_{\le T_*} = \emptyset$, and $100\%$ of $A_{12} \setminus U_{\le T_*}$ is covered by $\operatorname{Ov}_4(H_{\mathrm{deep}}) \cup \bigcup_{l_3 \in H_{=E-1} \cup H_{=E-2}} (A_{12} \cap A_{l_3})$.
   - **Subcase 1c ($Q_{12}(-1) = F_{12}$ is an affine subflat of codimension $c_{\mathrm{atom}} \in \{1, 2\}$ in $A_{12}$):** On $F_{12} \subset A_{12}$, $\tau_{l_2}(x) = -\tau_{l_1}(x)$ holds identically everywhere, while $A_{12} \setminus F_{12}$ consists of $2^{c_{\mathrm{atom}}} - 1 \in \{1, 3\}$ parallel affine cosets of $F_{12}$ whose $Q_{12}(+1)$ coset is covered off $U_{\le T_*} \cup \operatorname{Ov}_4(H_{\mathrm{deep}})$ by $H_{=E-2}$ and whose $Q_{12}(\pm i)$ cosets are covered off $U_{\le T_*} \cup \operatorname{Ov}_4(H_{\mathrm{deep}})$ by $H_{=E-1}$.
2. **(Bounded Merged-Code Dimension Across All $r_{12} = 0$ Subcases):**
   Whenever $r_{12} = 0$, the total bilinear defect rank of [[S2340]] satisfies $\tilde{r}_{12} \le 2$, so the Sinha–Lovitz merged stabilizer code $\mathcal{C}(s_{l_1}, s_{l_2}) = \mathcal{C}(H_{l_1} \cap H_{l_2})$ has dimension
   $$\dim \mathcal{C}(s_{l_1}, s_{l_2}) = 2^{\mathbf{1}_{\langle s_{l_1} | s_{l_2} \rangle = 0} + c_1 + c_2 + \tilde{r}_{12}} \le 2^{c_1 + c_2 + 3}.$$

## Description

Characterizes the $r_{12} = 0$ regime on $A_{12} = A_{l_1} \cap A_{l_2}$. When $r_{12} = 0$, the quadratic difference form $\beta_{12}$ has vanishing alternating polarization on $W_{12}^0 = \ker(\ell_{12}^{\mathrm{lin}})$ and is therefore affine-linear on each fiber of $\ell_{12}$. Consequently, $Q_{12}(-1)$ is an affine subflat $F_{12} \subseteq A_{12}$ of codimension $0, 1,$ or $2$ (or empty) on which $\tau_{l_2} = -\tau_{l_1}$ holds identically everywhere, its complement $A_{12} \setminus F_{12}$ decomposes into $1$ or $3$ parallel affine cosets of $F_{12}$ split by valuation level $H_{=E-2}$ vs. $H_{=E-1}$ via [[S2403]], and the merged stabilizer code $\mathcal{C}(s_{l_1}, s_{l_2})$ incurs at most $3$ bits of phase-discrepancy overhead beyond $c_1 + c_2$.

## Evidence

Proved in `attacks/round31-argon/29-quadric-atom-bent-cover-obstruction.md` Section 5.1 (Proposition 5.1).

## History

- 2026-10-22 created in round 31 wave 2 by agent 29.
- 2026-10-30 attacks/round35-repair/W2-B-report.md: route 29 names S2520 only in its focus line; proofs use S2340, S2522, S2524.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N13.md`): Minor. All clauses proved. Slip: at $c_{\mathrm{atom}}=2$, $Q_{12}(\pm i)$ need not be cosets of $F_{12}$; coverage holds for the two cosets inside $H_{12}^{\mathrm{odd}}$. |
- 2026-10-30 Referee N13: listed, never invoked in the proof; attacks/round36-referee/Z8-report.md.
- 2026-10-31 Uses the merged-code dimension and the outer overlap formula, which stand in S4261(2); see attacks/round36-referee/Y10-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
