---
id: S2862
aliases: [S2862]
kind: theorem
title: Fixed-k outside-layer protrusion and symplectic isotropy dimension-drop dichotomy on 3-cells
status: refuted
priority: high
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S2240, S2342, S2400, S2401, S2402, S2403, S2420, S2860, S2861]
assumes: []
concludes: []
related: [S0023, S0045, S0351, S0622, S2149, S2346, S4153]
proofs: [attacks/round31-argon/29-quadric-atom-bent-cover-obstruction.md, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
superseded_by: S4153
tags: [dicke-state, fixed-k, outside-layer-protrusion, symplectic-isotropy, 3-cell, 4-overlap-forcing, round31]
statement_sha: e2af00523aca2a9b
---

## Statement

Fix $k \ge 3$ (specifically $k \in \{3, 5\}$) and let $\sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l} = \mathbf{1}_{\Lambda_k}$ on $\mathbb{F}_2^n$ with dimension cutoff $T_* \ge k$. Let $l_1 \ne l_2 \in H_{=E}$ be $\varpi^3$-normalized deep pieces with relative symplectic rank $2r_{12} = \operatorname{rank}_{\mathbb{F}_2}(B_{\beta_{12}}|_{W_{12}^0 \times W_{12}^0})$ on $A_{12} = A_{l_1} \cap A_{l_2}$, and let $l_3 \in H_{\mathrm{deep}} \setminus \{l_1, l_2\}$ satisfy the hypothesis of [[S2861]] (which at $e_{\mathrm{sh}} = 0$ holds on the outside-layer locus $A_{123} \setminus (\Lambda_k \cup U_{\le T_*})$ for every $E \ge 3$ and $e_3 \ge 1$). Assume $d_{123} := \dim A_{123}$ satisfies
$$d_{123} \ge T_* + \lceil\log_2(16|L|)\rceil \qquad \text{and} \qquad 2^{d_{123}} \ge 16\, D_k(d_{123}).$$
Then with $c := \mathrm{codim}_{A_{12}}(A_{123}) = d_{12} - d_{123}$, at least one of the following two alternatives holds:
1. **(Symplectic Isotropy Dimension Drop $\ge r_{12}$):**
   $$\mathrm{codim}_{A_{12}}(A_{123}) \ge r_{12} + \mathrm{codim}_{W_{12}}(W_{12}^0) \ge r_{12}, \qquad \text{so} \qquad \dim A_{123} \le \dim A_{12} - r_{12}.$$
2. **(Massive Outside-Layer 4-Way Overlap Protrusion and Low-Codimension 4-Tuple):**
   We have $c < r_{12}$, and at least $\frac{1}{8}|A_{123}|$ points of $A_{123}$ lie in 4-way deep overlaps outside $\Lambda_k \cup U_{\le T_*}$:
   $$\bigl|\bigl(A_{123} \cap \operatorname{Ov}_4(H_{\mathrm{deep}})\bigr) \setminus (\Lambda_k \cup U_{\le T_*})\bigr| \ge \frac{1}{4}|A_{123}| - D_k(d_{123}) - |L|2^{T_*} \ge \frac{1}{8}|A_{123}|$$
   (and $\ge \frac{1}{4}|A_{123}|$ when $r_{12} \ge c + 2$). Consequently, there exists a fourth deep piece $l_4 \in H_{\mathrm{deep}} \setminus \{l_1, l_2, l_3\}$ such that $A_{1234} := A_{l_1} \cap A_{l_2} \cap A_{l_3} \cap A_{l_4} \ne \emptyset$ and
   $$\mathrm{codim}_{A_{123}}(A_{1234}) \le \bigl\lceil\log_2(|H_{\mathrm{deep}}| - 3)\bigr\rceil + 3.$$

## Description

Combines the symplectic rank obstruction on $A_{123}$ ([[S2861]]) with the universal RREF pivot layer bound $|A_{123} \cap \Lambda_k| \le D_k(d_{123})$ ([[S2420]]) at fixed $k \in \{3, 5\}$. Because $D_k(d_{123}) = O_k(d_{123}^k)$ and $|A_{123} \cap U_{\le T_*}| \le |L|2^{T_*}$ together occupy less than $\frac{1}{8}|A_{123}|$ whenever $d_{123} \ge T_* + \lceil\log_2(16|L|)\rceil$, any 3-way intersection $A_{123}$ with $\mathrm{codim}_{A_{12}}(A_{123}) < r_{12}$ has at least $\frac{1}{8}|A_{123}|$ forbidden outside-layer points that cannot belong to the pure 3-cell $C_{\{l_1, l_2, l_3\}}^{\mathrm{deep}}$ and are forced into 4-way overlaps $\operatorname{Ov}_4(H_{\mathrm{deep}}) \setminus (\Lambda_k \cup U_{\le T_*})$.

## Evidence

Proved in `attacks/round31-argon/29-quadric-atom-bent-cover-obstruction.md` Section 3 (Theorem 3.1).

Refuted in round 36: the counterexample is in `attacks/round36-referee/referee-N13.md`, under this card.

## History

- 2026-10-22 created in round 31 wave 2 by agent 29.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N13.md`): Wrong. The alternatives miss $c=r_{12}$ with $\ell_{12}$ non-constant. A zero-sum family with $c=r_{12}=0$, $\ell_{12}=x_1$, $k=3$, $n=20$ meets every hypothesis and satisfies neither. |
- 2026-10-30 Alternatives miss $c=r_{12}$ with $\ell_{12}$ non-constant, $k=3$, $n=20$ (attacks/round36-referee/referee-N13.md); corrected in S4153; attacks/round36-referee/Z8-report.md.
