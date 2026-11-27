---
id: S3065
slug: high-dimension-leader-pair-cross-shell-collapse-vs-4overlap-cascade
title: High-Dimension Leader-Pair Cross-Shell Collapse vs 4-Overlap Cascade Theorem
kind: theorem
status: refuted
priority: high
tags: [dicke-state, magic-kernel, round31-argon, leader-pair, 4-overlap-cascade, cross-shell-collapse]
uses: [S0001, S0065, S0420, S0425, S2340, S2422, S2522, S2524, S2621, S2622, S2860, S2861, S2862, S2863, S2864, S2865, S2880, S2881, S2882, S2883, S3060, S3061, S3062, S3064]
related: [S0023, S2803]
proofs: [attacks/round31-argon/39-symplectic-isotropy-tree-code-merging.md]
created: 2026-10-22
date: 2026-10-22
superseded_by: S3900
statement_sha: c704154e7934c49d
---

## Statement

Fix odd $k \in \{3, 5, 7\}$ and $n \ge 2k + 2$. In any stabilizer decomposition $\ket{D^n_k} = \sum_{j=1}^{\chi} c_j \ket{\phi_j}$ with top support dimension $d_{\max} \ge 8$, let $(\ket{\phi_1}, \ket{\phi_2})$ be an active top-shell leader pair with intersection 2-cell $A_{12} = A_1 \cap A_2 = u_0 + W$ of dimension $r = d_{\max} - \delta \ge 6$ ($\delta \in \{1, 2\}$) and restricted symplectic rank $2m = \mathrm{rank}(\Omega|_W) \ge 4$. Then:

1. (**Complete Absence of Isolated High-Dimension Pure 3-Cells**) No third state $\ket{\phi_3}$ can intersect $A_{12}$ in a non-empty isolated pure 3-cell $A_{123}^{\circ} \cap \Sigma^n_k \neq \emptyset$ of dimension $r_{123} \ge r - 2$ with $\mathrm{rank}(\Omega|_{W_{123}}) \ge 2(m-1) \ge 2$:
   - Every $\delta = 1$ sibling container $A_3 = u_0 + W \oplus \mathbb{F}_2 v_3$ has $v_3 \in W^\perp$ (`S3060`(3)) and constant relative sign on $A_{12}$.
   - Every codimension-1 or codimension-2 sub-intersection $A_{123} \subsetneq A_{12}$ with $\mathrm{rank}(\Omega|_{W_{123}}) \ge 2$ has identically vanishing quadratic phase differences (`S2863`, `S2865`), so any pure 3-cell point $x \in A_{123}^{\circ} \cap \Sigma^n_k$ locks $\tilde{c}_3 = 0$ against the pure 2-cell locus $A_{12}^{\circ} \cap \Sigma^n_k$ (`S3060`(2), `S3063`).

2. (**Cross-Shell Component Collapse or Mandatory 4-Overlap Cascade**) Every active state $\ket{\phi_3}$ whose intersection $A_{123} = A_{12} \cap A_3$ has $\dim(A_{123}) \ge r - 2$, $\mathrm{rank}(\Omega|_{W_{123}}) \ge 2$, and $A_{123} \cap \Sigma^n_k \neq \emptyset$ must be **completely covered on $\Sigma^n_k$ by 4-cells**:
   $$A_{123} \cap \Sigma^n_k = \bigcup_{m \notin \{1, 2, 3\}} (A_{123m} \cap \Sigma^n_k).$$
   Moreover:
   - By `S2880`–`S2883` (Round 31 Agent 30 Telescoping Coset-Hub Elimination and $\mathrm{OV}_3$ Hyperplane Covering), any family of fourth states $\{\ket{\phi_m}\}$ covering $A_{123} \cap \Sigma^n_k$ without collapsing into a single container of $A_{123}$ must partition the odd-weight slice $A_{123} \cap \Sigma^n_k$ into subflats of codimension $\ge 1$ in $A_{123}$, triggering an iterated cascade down to cells of symplectic rank $0$ (dimension $\le r_{123} - (m-1)$).
   - Across any pure 2-cell and symplectic-rank-preserving exchange path where 4-cell coverings do not intervene, all normalized coefficients collapse to a single scalar parameter $\lambda_{\mathcal{C}}$ across shells (`S3062`).

## Proof

See Section 5 (Theorem 5.1) of `attacks/round31-argon/39-symplectic-isotropy-tree-code-merging.md`.

## Evidence

Refuted in round 35: the counterexample is in `attacks/round35-repair/referee-R14.md`, under this card.

## History

- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R14.md`): Wrong. "Any stabilizer decomposition": X1, X2 ($n=14$, $k=3$, $d_{\max}=8$) contradict clauses 1 and 2; route Thm 5.1 is a density count that never claims them. |
- 2026-10-30 attacks/round35-repair/W2-E-report.md: slicing or elimination form, S2802 edge to be re-pointed to S3879 or S3878.
- 2026-10-30 attacks/round35-repair/W2-G-report.md: Wrong; route 5.1(2) false by E2, bullet 3 rests on 3.1(3); true bullets are S2682(2), S3900, nothing new survives; S3063 entry dropped.
