---
id: S2483
aliases: [S2483]
kind: theorem
title: Point-anchored hyperplane-coset puncture elimination and mixed low-high Kraft slicing
status: deprecated
priority: high
date: 2026-10-22
round: attacks/round31-argon
uses: [S0100, S2100, S2143, S2480, S2481]
assumes: []
concludes: []
related: [S2108, S2165, S2220, S2240, S2484, S2485, S2486, S3806, S3807]
proofs: [attacks/round31-argon/10-punctured-cell-l2-kraft.md]
referees: []
superseded_by: S3805
tags: [cells, punctured-flat, hyperplane-cut, kraft-inequality, S2108, round31]
statement_sha: 91dda5d2aa140257
---

## Statement

Let $\Omega_T = A_T \setminus \bigcup_{l \notin T} B_l$ be a realised non-flat cell ($\Omega_T \ne \emptyset$) on an affine flat $A_T \cong \mathbb{F}_2^d$, where each non-empty puncture $B_l = A_T \cap A_l \subsetneq A_T$ has codimension $c_l = \mathrm{codim}_{A_T}(B_l) \ge 1$. Partition $\{l \notin T : B_l \ne \emptyset\} = S_{\mathrm{low}} \sqcup S_{\mathrm{high}}$.
1. **(Single-Hyperplane Elimination of Arbitrary-Codimension Punctures):** For any single puncture $B_l \subsetneq A_T$ of codimension $c_l \ge 1$ and any point $x_* \in A_T \setminus B_l$, there are exactly $2^{c_l - 1} \ge 1$ affine linear functionals $\alpha_l : A_T \to \mathbb{F}_2$ such that $\alpha_l|_{B_l} \equiv 0$ and $\alpha_l(x_*) = 1$. For each such $\alpha_l$, the hyperplane $H_l = \{x \in A_T : \alpha_l(x) = 0\}$ contains $B_l$, and the complementary hyperplane $\widetilde{H}_l = A_T \setminus H_l = \{x \in A_T : \alpha_l(x) = 1\}$ is an affine flat of dimension $d - 1$ containing $x_*$ and completely disjoint from $B_l$ ($\widetilde{H}_l \cap B_l = \emptyset$).
2. **(Point-Anchored Simultaneous Elimination of $S_{\mathrm{low}}$):** Fix $x_* \in \Omega_T$ (or $x_* \in A_T \setminus \bigcup_{l \in S_{\mathrm{low}}} B_l$). For each $l \in S_{\mathrm{low}}$, choose an affine functional $\alpha_l : A_T \to \mathbb{F}_2$ with $\alpha_l|_{B_l} \equiv 0$ and $\alpha_l(x_*) = 1$, and set
   $$F := \bigcap_{l \in S_{\mathrm{low}}} \widetilde{H}_l = \big\{x \in A_T : \alpha_l(x) = 1 \ \forall l \in S_{\mathrm{low}}\big\} = x_* + \bigcap_{l \in S_{\mathrm{low}}} \ker(d\alpha_l).$$
   Then $F$ is a non-empty affine subflat of $A_T$ containing $x_*$, of codimension $r_{\mathrm{low}} := \mathrm{codim}_{A_T}(F) = \dim_{\mathbb{F}_2}\mathrm{span}\{d\alpha_l : l \in S_{\mathrm{low}}\} \le |\{B_l : l \in S_{\mathrm{low}}\}| \le k_{\mathrm{low}} := |S_{\mathrm{low}}|$, and $F$ is completely disjoint from $\bigcup_{l \in S_{\mathrm{low}}} B_l$:
   $$F \cap \Omega_T = F \setminus \bigcup_{l \in S_{\mathrm{high}}} (B_l \cap F).$$
3. **(Mixed Low/High-Codimension Kraft Subflat-Slicing Theorem):** For each $l \in S_{\mathrm{high}}$, let $c_l(F) := \mathrm{codim}_F(B_l \cap F)$ (with $c_l(F) = \infty$ if $B_l \cap F = \emptyset$). Then $\max(1, c_l - r_{\mathrm{low}}) \le c_l(F) \le c_l$ (with $c_l(F) = c_l$ whenever $\mathrm{dir}(B_l) + \mathrm{dir}(F) = \mathrm{dir}(A_T)$). For any working dimension $1 \le d_0 \le d - r_{\mathrm{low}}$, whenever
   $$\sum_{l \in S_{\mathrm{high}}} 2^{-c_l(F)} < 2^{-d_0} \qquad \Big(\text{in particular, whenever } \sum_{l \in S_{\mathrm{high}}} 2^{-c_l} < 2^{-(d_0 + r_{\mathrm{low}})}\Big),$$
   every $d_0$-dimensional linear subspace $U \le \mathrm{dir}(F)$ admits an unpunctured $d_0$-dimensional affine translate $W = x_0 + U \subseteq F \cap \Omega_T \subseteq \Omega_T$.

## Description

Combines deterministic hyperplane-coset elimination for low-codimension punctures $S_{\mathrm{low}}$ with probabilistic Kraft subflat slicing (`S2480`) for high-codimension punctures $S_{\mathrm{high}}$. Anchoring all separating hyperplanes $\widetilde{H}_l = \{\alpha_l = 1\}$ at a single point $x_* \in \Omega_T$ guarantees that their intersection $F = \bigcap_{l \in S_{\mathrm{low}}} \widetilde{H}_l$ is non-empty, has codimension $r_{\mathrm{low}} \le |S_{\mathrm{low}}|$ in $A_T$, and avoids all $B_l$ ($l \in S_{\mathrm{low}}$), reducing the cell to the pure Kraft subcritical regime inside $F$.

## Evidence

- Proved in `attacks/round31-argon/10-punctured-cell-l2-kraft.md` Section 3 (Theorem 3.1).

## History

- 2026-10-22: Created in Round 31 (Branch `argon`) by Agent 10.
- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R03.md`): Overclaimed. Slicing conclusion correct. Three side clauses fail with explicit examples: $r_{\mathrm{low}}\le$ distinct $B_l$ (free choices), $c_l(F)\le c_l$ at $c_l(F)=\infty$, $c_l(F)\ge1$ for the alternative an
- 2026-10-30 attacks/round35-repair/W2-B-report.md: three side clauses false, none used; conclusion true, restated for any ambient flat as S3805, S3806, S3807.
