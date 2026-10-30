---
id: S3060
slug: universal-3cell-coefficient-locking-and-single-sign-confinement
title: Universal 3-Cell Coefficient Locking and Defect-1 Single-Sign Confinement
kind: theorem
status: deprecated
priority: high
tags: [dicke-state, magic-kernel, round31-argon, symplectic-isotropy, 3cell-locking, defect-1-confinement]
uses: [S0001, S0065, S0420, S0425, S2340, S2341, S2342, S2522, S2524, S2620, S2861, S2863, S2865]
related: [S0023, S2343, S2422, S2802]
proofs: [attacks/round31-argon/39-symplectic-isotropy-tree-code-merging.md]
created: 2026-10-22
date: 2026-10-22
superseded_by: S3750
statement_sha: af1c655b1b806d76
---

## Statement

Fix odd $k \in \{3, 5, 7\}$. In any optimal stabilizer decomposition $\ket{D^n_k} = \sum_{j=1}^{\chi} c_j \ket{\phi_j}$ with top support dimension $d_{\max} \ge 8$, consider any active pairwise 2-cell $A_{12} = A_1 \cap A_2 = u_0 + W$ of dimension $r = d_{\max} - \delta \ge 4$ ($\delta \in \{1, 2\}$) with non-degenerate weight-2 quadratic slice $q_1|_{A_{12}} = q_2|_{A_{12}}$ of symplectic rank $2m \ge 4$. For every third state $\ket{\phi_3}$ creating an active 3-cell $A_{123} = A_{12} \cap A_3 \subsetneq A_{12}$ with $\dim(A_{123}) \ge r - 2$ and $\mathrm{rank}(\Omega|_{W_{123}}) \ge 2(m-1)$:

1. (**Universal Symplectic Isotropy and Phase Equality**) By `S2863` and `S2865`, the triple $1$-cochain is cohomologically trivial on $A_{123}$ ($\Delta q_{13}|_{A_{123}} \equiv 0$, $\Delta q_{23}|_{A_{123}} \equiv 0$, $B_{123} \equiv 0 \pmod 2$), and there exist signs $\varepsilon_a \in \{\pm 1\}$ ($a \in \{1, 2, 3\}$) such that on every weight-$k$ slice $S_{123} = A_{123} \cap \Sigma^n_k$,
   $$\phi_a(x) = \varepsilon_a (-1)^{q_{12}(x)} i^{\ell_0(x)} \qquad \forall\, x \in S_{123}, \quad a \in \{1, 2, 3\}.$$

2. (**Universal 3-Cell Coefficient Locking**) If $A_{123}$ is an isolated pure 3-cell on $\Sigma^n_k$ ($A_{123} \cap \Sigma^n_k \neq \emptyset$ and no fourth active flat $A_m$ meets $A_{123} \cap \Sigma^n_k$), then for every $x \in A_{123} \cap \Sigma^n_k$, exact evaluation of $\ket{D^n_k}$ gives the point-independent scalar equation
   $$\tilde{c}_1 + \tilde{c}_2 + \tilde{c}_3 = \binom{n}{k}^{-1/2}, \qquad \tilde{c}_a := c_a \, 2^{-d_a/2} \varepsilon_a.$$
   Combining this with the pure 2-cell locking $\tilde{c}_1 + \tilde{c}_2 = \binom{n}{k}^{-1/2}$ on $(A_{12} \setminus \bigcup_{m \neq 1, 2} A_m) \cap \Sigma^n_k$ (`S0425`, `S2340`) forces $\tilde{c}_3 = 0$, contradicting $c_3 \neq 0$. Consequently, **every non-empty isolated pure 3-cell with $\dim(A_{123}) \ge r - 2$ and $\mathrm{rank}(\Omega|_{W_{123}}) \ge 2(m-1)$ is strictly impossible**—either $A_{123} \cap \Sigma^n_k = \emptyset$ (weight-stratified phantom 3-cell) or every point of $A_{123} \cap \Sigma^n_k$ is covered by a 4-cell $A_{123m}$.

3. (**$\delta = 1$ Single-Sign Confinement**) When $\delta = 1$ ($r = d_{\max} - 1$) and $A_3 = u_0 + W \oplus \mathbb{F}_2 v_3$ is a third container of $A_{12}$ ($\dim A_{123} = r$), the isotropic shift vector $b^{(13)}_0(x_3) = \Omega(v_3, \cdot) \in W^*$ (`S2522`) satisfies $\Delta q_{13}(x_0 + w + x_3 v_3) \equiv x_3 \Omega(v_3, w) + x_3 q_{13}(v_3) \pmod 2$. If $\Omega(v_3, \cdot)|_W \not\equiv 0$, the non-zero shift hyperplane $\{w \in W : \Omega(v_3, w) = 1\}$ has codimension $1$ in $A_{12}$ and carries symplectic rank $\ge 2(m-1) \ge 2$, which is forbidden by `S2861`. Hence $\Omega(v_3, w) = 0$ for all $w \in W$, i.e., $v_3 \in W^\perp$, and $\Delta q_{13}|_{A_3}$ depends only on the single bit $x_3 \in \{0, 1\}$, confining $\ket{\phi_1}$ and $\ket{\phi_3}$ to a single relative sign on each half-space $A_{12}$ and $A_{12} + v_3$.

## Proof

See Section 1 (Theorem 1.1) of `attacks/round31-argon/39-symplectic-isotropy-tree-code-merging.md`.

## History

- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R13.md`): Overclaimed. Route Thm 1.1 is 2-adic locking mod $\varpi^{-e_{\rm sh}}R$; no card clause occurs there. S2861, S2863, S0425, S2340 say nothing attributed. Scalar equation drops a unit; signs are per cell. |
- 2026-10-30 attacks/round35-repair/W2-B-report.md: not in route 39 or the card; R13 faults stand separately.
- 2026-10-30 attacks/round35-repair/W2-G-report.md: Overclaimed; route Thm 1.1 is the four-branch lock, held by S3750, S3923, S3924, no new card; sealed clause 3 contradicts its preamble.
