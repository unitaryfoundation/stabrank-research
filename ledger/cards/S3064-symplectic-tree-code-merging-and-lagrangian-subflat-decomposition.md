---
id: S3064
slug: symplectic-tree-code-merging-and-lagrangian-subflat-decomposition
title: Symplectic Tree-Code Merging and Isotropic Lagrangian Subflat Decomposition
kind: theorem
status: refuted
priority: high
tags: [dicke-state, magic-kernel, round31-argon, symplectic-isotropy, tree-code-merging, lagrangian-subflat]
uses: [S0001, S0065, S0420, S2140, S2161, S2260, S2300, S2303, S2400, S2401, S2402, S2403, S2860, S2861, S2863, S2865, S3060]
related: [S0023, S2803]
proofs: [attacks/round31-argon/39-symplectic-isotropy-tree-code-merging.md]
created: 2026-10-22
date: 2026-10-22
superseded_by: S3904
statement_sha: 5b8e48ae9362378c
---

## Statement

Fix odd $k \in \{3, 5, 7\}$. Let $\mathcal{F}_{\mathrm{top}}$ be a cluster of active stabilizer states in a Dicke stabilizer decomposition whose support flats intersect in a tree of high-dimension 2-cells $A_{ab}$ ($\dim A_{ab} \ge d_{\max} - 2 \ge 6$) and 3-cells $A_{abc}$ ($\dim A_{abc} \ge \dim A_{ab} - 2$) carrying restricted symplectic rank $\ge 2(m-1) \ge 2$ under the canonical weight-2 symplectic form $\Omega$. Then:

1. (**Global Symplectic Trivialization on the Intersection Tree**) By `S2861`, `S2863`, and `S2865`, for every edge $(a, b)$ and triangle $(a, b, c)$ in the cluster tree, the quadratic phase differences $\Delta q_{ab}|_{A_{ab}}$ and $\Delta q_{bc}|_{A_{abc}}$ vanish identically ($\pmod 2$) and the alternating bilinear defects $B_{ab}|_{W_{ab}}$ and $B_{abc}|_{W_{abc}}$ vanish identically ($\pmod 2$). Consequently, the entire cluster shares a **single universal quadratic form** $Q_{\mathrm{univ}}(x) = \sigma_2(x)$ (up to global linear-plus-constant shifts on each flat) across the union of all 2-cells and 3-cells in the tree.

2. (**Tree-Code Merging on Isotropic Subspaces**) Whenever $M \ge 2$ states $\ket{\phi_1}, \dots, \ket{\phi_M}$ in the cluster have support flats $A_a = u_a + W_a$ bridged by isotropic shifts $u_a - u_b \in W_{ab}^\perp$ (as forced for $\delta = 1$ siblings by `S3060`(3)), their linear phases coincide up to constants on $W_{\cap} = \bigcap_{a=1}^M W_a$, and their combined contribution on any affine coset $u + W_I$ where $Q_{\mathrm{univ}}|_{W_I}$ is isotropic merges into a single stabilizer state supported on a subflat of the ambient space unless blocked by weight-$k$ slice boundary conditions.

3. (**Isotropic Lagrangian Capacity Bound**) On every activeflat $A_a = u_a + W_a$ of dimension $d_a$ whose weight-2 quadratic form $q_a|_{W_a}$ has symplectic rank $2m_a$, any subflat $U \subseteq A_a$ on which $\ket{\phi_a}$ has purely affine phase ($\Delta^2 q_a|_U \equiv 0 \pmod 2$) is an **isotropic subspace** of $(W_a, \Omega|_{W_a})$, so its dimension is bounded by the Lagrangian threshold:
   $$\dim(U) \le d_a - m_a.$$
   In particular, since $2m_a \ge d_a - (n - k)$ on every active flat meeting $\Sigma^n_k$ densely, no merged flat-phase stabilizer component can exceed dimension $d_a - m_a \le \lfloor (d_a + n - k)/2 \rfloor$, forcing at least $2^{m_a}$ distinct cosets (or 4-cell refinements via `S3063`) to cover $A_a \cap \Sigma^n_k$.

## Proof

See Section 4 (Theorem 4.1) of `attacks/round31-argon/39-symplectic-isotropy-tree-code-merging.md`.

## Evidence

Refuted in round 35: the counterexample is in `attacks/round35-repair/referee-R14.md`, under this card.

## History

- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R14.md`): Wrong. Route Thm 4.1 is about code dimension and common isotropic subspaces; clause 1 ($\Delta q_{ab}\equiv0$, universal form) fails on X3, clause 2 on X2; neither is in the route. |
- 2026-10-30 attacks/round35-repair/W2-G-report.md: Wrong; middle display false by E3, final tree bound true with a new proof (S3904), route 4.1(2) is S3905; S3063 entry dropped.
