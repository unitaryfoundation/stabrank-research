---
id: S2861
aliases: [S2861]
kind: theorem
title: Universal 3-cell quadric-atom exclusion and symplectic rank obstruction on 3-way intersections
status: refuted
priority: high
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S2240, S2242, S2342, S2400, S2401, S2402, S2403, S2860]
assumes: []
concludes: []
related: [S2149, S2404, S2405, S4152]
proofs: [attacks/round31-argon/29-quadric-atom-bent-cover-obstruction.md, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
superseded_by: S4152
tags: [deep-3-cell, symplectic-rank-obstruction, quadric-atom, 4-overlap-forcing, isotropic-subflat, round31]
statement_sha: 69a2222beb5153a2
---

## Statement

In the setting of [[S2342]], [[S2401]], and [[S2860]], let $l_1 \ne l_2 \in H_{=E}$ ($E \ge e_{\mathrm{sh}} + 3$) be $\varpi^3$-normalized deep pieces ($c_{l_j} = \varpi^{-E}(1 + \varpi^3 r_{l_j})$, so $\zeta_{12} = -1$) with relative symplectic rank $2r_{12} = \operatorname{rank}_{\mathbb{F}_2}(B_{\beta_{12}}|_{W_{12}^0 \times W_{12}^0})$ on $A_{12} = A_{l_1} \cap A_{l_2}$. Let $l_3 \in H_{\mathrm{deep}} \setminus \{l_1, l_2\}$ be any third deep piece of depth $e_3 = -v_\varpi(c_{l_3}) \ge e_{\mathrm{sh}} + 1$ with gap $\delta := E - e_3$ and non-empty 3-way intersection $A_{123} := A_{l_1} \cap A_{l_2} \cap A_{l_3}$ of relative codimension $c := \mathrm{codim}_{A_{12}}(A_{123})$. Assume either $e_3 \ge e_{\mathrm{sh}} + 2$ or $\delta \ne 2$ (or restrict to the outside-layer locus $A_{123} \setminus \Lambda_k$ at $e_{\mathrm{sh}} = 0$ for any $e_3 \ge 1$). Then:
1. **(Universal Real-Atom and Coupled-Quadric Exclusion Across All $\delta \in \mathbb{Z}$):** In every gap regime $\delta = E - e_3 \in \mathbb{Z}$, at least one of the two real phase atoms $Q_{12}(+1) \cap A_{123}$ or $Q_{12}(-1) \cap A_{123}$ is $100\%$ disjoint from $C_{\{l_1, l_2, l_3\}}^{\mathrm{deep}} \setminus U_{\le T_*}$, and there exist $a_\delta, b_\delta \in \{0, 1\}$ and an affine-linear form $\ell'_\delta : A_{12} \to \mathbb{F}_2$ ($\ell'_\delta = 0$ for $\delta \ge 2$, $\ell'_1 = \lambda_{l_3} \oplus \lambda_{l_1}$ for $\delta = 1$) such that
   $$C_{\{l_1, l_2, l_3\}}^{\mathrm{deep}} \setminus U_{\le T_*} \subseteq \bigl\{x \in A_{123} : \ell_{12}(x) = a_\delta \text{ and } \beta_{12}(x) \oplus \ell'_\delta(x) = b_\delta\bigr\}$$
   (with $C_{\{l_1, l_2, l_3\}}^{\mathrm{deep}} \setminus U_{\le T_*} = \emptyset$ when $\delta \le 0$).
2. **(Unconditional 4-Way Overlap Forcing When $\mathrm{codim}_{A_{12}}(A_{123}) < r_{12}$):** Whenever $c = \mathrm{codim}_{A_{12}}(A_{123}) < r_{12}$, at least a fraction $\frac{1}{2}(1 - 2^{-(r_{12}-c)}) \ge \frac{1}{4}$ (when $\ell_{12}|_{A_{123}}$ is constant) and at least $\frac{1}{2} + \frac{1}{4}(1 - 2^{-(r_{12}-c)}) \ge \frac{5}{8}$ (when $\ell_{12}|_{A_{123}}$ is non-constant) of $A_{123}$ is disjoint from $C_{\{l_1, l_2, l_3\}}^{\mathrm{deep}} \setminus U_{\le T_*}$ and is therefore forced into $U_{\le T_*} \cup \operatorname{Ov}_4(H_{\mathrm{deep}})$:
   $$\bigl|A_{123} \cap \bigl(U_{\le T_*} \cup \operatorname{Ov}_4(H_{\mathrm{deep}})\bigr)\bigr| \ge \frac{1}{2}\bigl(1 - 2^{-(r_{12} - c)}\bigr)|A_{123}| \ge \frac{1}{4}|A_{123}|$$
   (and $\ge \frac{3}{8}|A_{123}|$ whenever $r_{12} \ge c + 2$).
3. **(Isotropic Dimension Drop for $\operatorname{Ov}_4$-Avoiding 3-Cells):** Conversely, if $|A_{123} \setminus C_{\{l_1, l_2, l_3\}}^{\mathrm{deep}}| < \frac{1}{4}|A_{123}|$, then $\ell_{12}|_{A_{123}}$ is constant and $\operatorname{dir}(A_{123})$ is a totally isotropic subspace of $(W_{12}^0, B_{\beta_{12}})$, forcing
   $$\mathrm{codim}_{A_{12}}(A_{123}) \ge r_{12} + \mathrm{codim}_{W_{12}}(W_{12}^0), \qquad \dim A_{123} \le \dim A_{12} - r_{12}.$$

## Description

Combines the 3-cell gap-confinement classification [[S2401]]–[[S2403]] with the symplectic rank-drop lemma [[S2860]]. Under $\varpi^3$-normalization ($\zeta_{12} = -1$), a pure 3-cell is empty for $\delta \le 0$, confined to $Q_{12}(-1) = \{\ell_{12}=0, \beta_{12}=1\}$ for $\delta \ge 3$, confined to $Q_{12}(+1) = \{\ell_{12}=0, \beta_{12}=0\}$ for $\delta = 2$, and confined to the coupled quadric $\{\ell_{12}=1, \beta_{12} \oplus \ell_{13} = c_{123}\}$ for $\delta = 1$. Because $\beta_{12}$ and $\beta_{12} \oplus \ell_{13}$ share the exact same alternating bilinear polar form $B_{\beta_{12}}$ of rank $2r_{12}$, any 3-way intersection $A_{123}$ with $\mathrm{codim}_{A_{12}}(A_{123}) = c < r_{12}$ retains symplectic rank $\ge 2(r_{12}-c) \ge 2$ on the allowed fiber of $\ell_{12}$ (or misses that fiber completely), forcing at least $\frac{1}{2}(1 - 2^{-(r_{12}-c)})|A_{123}| \ge \frac{1}{4}|A_{123}|$ into $U_{\le T_*} \cup \operatorname{Ov}_4(H_{\mathrm{deep}})$.

## Evidence

Proved in `attacks/round31-argon/29-quadric-atom-bent-cover-obstruction.md` Section 2 (Theorem 2.1).

Refuted in round 36: the counterexample is in `attacks/round36-referee/referee-N13.md`, under this card.

## History

- 2026-10-22 created in round 31 wave 2 by agent 29.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N13.md`): Wrong. Clause 3 false: three deep pieces on $\mathbb F_2^4$, all points in $U_{\le T_*}$, give $A_{123}=C^{\mathrm{deep}}$ with $\ell_{12}=x_1$ non-constant. $C^{\mathrm{deep}}$ counts points of $U_{\le T_*}$. |
- 2026-10-30 Clause 3 fails: three deep pieces on $\mathbb F_2^4$ (attacks/round36-referee/referee-N13.md); clauses 1, 2 and the repaired clause 3 are in S4152; attacks/round36-referee/Z8-report.md.
