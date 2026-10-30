---
id: S3061
slug: sibling-3cell-shallow-difference-and-cross-shell-locking
title: Sibling 3-Cell Shallow-Difference Law and Cross-Shell Coefficient Locking
kind: theorem
status: deprecated
priority: high
tags: [dicke-state, magic-kernel, round31-argon, symplectic-isotropy, shallow-difference, cross-shell-locking]
uses: [S0001, S0065, S0420, S0425, S2340, S2341, S2344, S2345, S2621, S2622, S2863, S2865, S3060]
related: [S0023, S2346, S2802]
proofs: [attacks/round31-argon/39-symplectic-isotropy-tree-code-merging.md]
created: 2026-10-22
date: 2026-10-22
superseded_by: S3900
statement_sha: 4ef4327498ce379a
---

## Statement

Fix odd $k \in \{3, 5, 7\}$. Under the hypotheses of `S3060`, let $A_{12} = u_0 + W$ be an active 2-cell of dimension $r \ge 4$ with non-empty pure 2-cell locus $A_{12}^{\circ} = (A_{12} \setminus \bigcup_{m \neq 1, 2} A_m) \cap \Sigma^n_k \neq \emptyset$, and let $\ket{\phi_3}, \ket{\phi_4}$ be two active stabilizer states outside the container star of $A_{12}$ whose intersections $A_{123} = A_{12} \cap A_3$ and $A_{124} = A_{12} \cap A_4$ satisfy $\dim(A_{12m}) \ge r - 2$ and $\mathrm{rank}(\Omega|_{W_{12m}}) \ge 2(m-1)$ for $m \in \{3, 4\}$.

1. (**Exact Elimination of the $2^r$-Dimensional Phase Table**) By `S2863` and `S2865`, all $2^r$ possible values of the pairwise phase ratios $\phi_3(x)/\phi_1(x)$ on $A_{123} \cap \Sigma^n_k$ and $\phi_4(y)/\phi_1(y)$ on $A_{124} \cap \Sigma^n_k$ collapse to point-independent signs $\varepsilon_{13}, \varepsilon_{14} \in \{\pm 1\}$.

2. (**Sibling Shallow-Difference Law**) Suppose $x \in (A_{123} \setminus A_4) \cap \Sigma^n_k$ and $y \in (A_{124} \setminus A_3) \cap \Sigma^n_k$ are pure 3-cell points (no 4-cell covers $x$ or $y$). Wait: by `S3060`(2), pure 3-cell points cannot coexist with $A_{12}^{\circ} \neq \emptyset$! More generally, even without assuming $A_{12}^{\circ} \neq \emptyset$, subtracting the exact amplitudes at $x \in A_{123}^{\circ} \cap \Sigma^n_k$ and $y \in A_{124}^{\circ} \cap \Sigma^n_k$ cancels $\tilde{c}_1 + \tilde{c}_2$ and locks the sibling normalized coefficients to exact equality:
   $$\tilde{c}_3 = \tilde{c}_4, \qquad \text{i.e.,} \qquad c_3 \, 2^{-d_3/2} \varepsilon_3 = c_4 \, 2^{-d_4/2} \varepsilon_4,$$
   so $|c_3| \, 2^{-d_3/2} = |c_4| \, 2^{-d_4/2}$ across dimensions $d_3, d_4$ and across parallel hyperplane slices.

3. (**4-Cell Overlap Parity Obstruction**) If $A_{123}$ and $A_{124}$ intersect in a pure 4-cell point $z \in (A_{1234} \setminus \bigcup_{m \notin \{1, 2, 3, 4\}} A_m) \cap \Sigma^n_k$ while $x \in A_{123}^{\circ} \cap \Sigma^n_k$ and $y \in A_{124}^{\circ} \cap \Sigma^n_k$ exist, then $\tilde{c}_1 + \tilde{c}_2 + \tilde{c}_3 + \tilde{c}_4 = \binom{n}{k}^{-1/2}$ at $z$ combined with $\tilde{c}_1 + \tilde{c}_2 + \tilde{c}_3 = \binom{n}{k}^{-1/2}$ at $x$ and $\tilde{c}_1 + \tilde{c}_2 + \tilde{c}_4 = \binom{n}{k}^{-1/2}$ at $y$ forces $\tilde{c}_3 = \tilde{c}_4 = 0$, a contradiction. Thus **no two sibling 3-cells with non-empty pure 3-cell loci can share a pure 4-cell point on $\Sigma^n_k$**.

## Proof

See Section 2 (Theorem 2.1) of `attacks/round31-argon/39-symplectic-isotropy-tree-code-merging.md`.

## History

- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R13.md`): Overclaimed. Route proves congruences with two sign classes; card claims exact $\tilde c_3=\tilde c_4$ for all siblings. Signs on $A_{123}$, $A_{124}$ unrelated, so no cancellation. Sealed text contains "Wait:". |
- 2026-10-30 attacks/round35-repair/W2-G-report.md: Overclaimed; sealed text is amplitude equalities with Wait:, the route proves congruences; sibling law is S3926, coherent-pair law is S3900.
