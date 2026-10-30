---
id: S3200
slug: k-independent-point-indicator-grassmannian-slicing-obstruction
title: k-Independent Point-Indicator Grassmannian Slicing Obstruction on Singleton-Pinned Subflats
kind: theorem
status: refuted
priority: high
tags: [round-31, wave-3, grassmannian-slicing, point-indicator, singleton-pinned-subflat, layer-cell-hull, k-independent, multi-overlap]
uses: [S0001, S0004, S0052, S0065, S2240, S2422, S2760, S2761, S2762, S2780, S2781, S2782, S2783, S2801, S2820, S2821, S2824, S2842, S2882]
related: [S0045, S0622, S2149, S3201, S3202, S3203, S3204, S3205, S3206]
proofs: [attacks/round31-argon/46-point-anchored-grassmannian-ov4-elimination.md]
scripts: [scripts/r31_46_grassmannian_ov4_elimination_verify.py]
created: 2026-10-22
date: 2026-10-22
superseded_by: S4012
statement_sha: 66f4395a0a435d86
---

## Statement

Let $n \ge 5$, let $A = (A_1, \dots, A_m)$ be a gap-free canonical hyperplane realization over $\mathbb{Q}(\zeta_8)$ with active exponent bound $k \ge 1$ (`S0052`), and let $T \subseteq H$ ($1 \le |T| \le 4$) be an overlap cell with non-empty interior $\Omega_T^\circ := (C_T^H \setminus U_{\le T_*}) \cap \Lambda_k \ne \emptyset$. Fix any anchor point $x_0 \in \Omega_T^\circ$, and let $E \subseteq A_T$ be any affine $\mathbb{F}_2$-subflat passing through $x_0$ that is **singleton-pinned at $x_0$**:
$$
E \cap \Lambda_k = \{x_0\}.
$$
In particular, by `S2761`, `S2762`, `S2820`, `S2821`, and `S2824`, $E$ may be chosen as any of:
1. the upward kernel-pinned subflat $E_{\ker}^{(0)}(x_0) = A_T \cap E^{(0)}(x_0)$ of codimension $\le k - r_1$ in $A_T$ (`S2761(1)`),
2. the pair-pinned subflat $E_{\mathrm{pair}}^{(0)}(x_0) = F_{\mathrm{pair}}(T) \cap E^{(0)}(x_0)$ (`S2761(2)`),
3. the upward hull-pinned subflat $E_*^{(0)}(x_0) = F_*(T) \cap E^{(0)}(x_0)$ of codimension $r_*(T, x_0) \le k - r_1$ in the Layer-Cell Hull $F_*(T) = \mathrm{aff}_{\mathbb{F}_2}(\Omega_T^\circ)$ (`S2821`),
4. the swap-pair subflat $Q_{\mathrm{swap}}(x_0) \subseteq F_*(T)$ of dimension $\lfloor m_T^\circ / 2\rfloor \ge \lfloor (|\Omega_T^\circ|-1)/2\rfloor$ (`S2762`), or
5. the even-weight sunflower subflat $F_{\mathrm{sun}}^{\mathrm{even}}(x_0) \subseteq E_*^{(0)}(x_0)$ of dimension $2\lfloor p_*(x_0)/2\rfloor$ (`S2820`).

Let $V_E := E - x_0 \le \mathbb{F}_2^n$ be the direction space of $E$, with $d_E := \dim_{\mathbb{F}_2} E$, and let $P_T^{\ne 0} \in \mathbb{F}_2[x_1, \dots, x_n]$ be the exact cell non-vanishing indicator of `S2783` ($P_T^{\ne 0}(x) = 1 \iff g_T^H(x) \ne 0$ for all $x \in C_T^H \setminus U_{\le T_*}$), of algebraic degree $\le b^*(T)$, where:
$$
b^*(T) = \begin{cases}
0, & |T| = 1, \\
2, & |T| = 2, \\
6 \text{ (general)} \text{ or } 3 \text{ (deep, } \delta=1\text{)} \text{ or } 2 \text{ (deep, } \delta \ge 2\text{)}, & |T| = 3, \\
9 \text{ (general)} \text{ or } 6 \text{ (deep)}, & |T| = 4.
\end{cases}
$$

Then:
1. **(Point-Indicator Restriction Identity).** For every affine subflat $W = x_0 + U \subseteq E$ ($U \le V_E$, $\dim_{\mathbb{F}_2} U = d_0 \ge 1$) that avoids the active punctures on $E$ ($W \cap U_{\le T_*} = \emptyset$, i.e., $W \subseteq E \setminus U_{\le T_*}$),
   $$
   W \cap \Lambda_k = \{x_0\} \qquad \text{and} \qquad P_T^{\ne 0}\big|_W = \delta_{x_0},
   $$
   where $\delta_{x_0} : W \to \mathbb{F}_2$ is the point-indicator of $x_0$ on $W$ ($\delta_{x_0}(x_0) = 1$ and $\delta_{x_0}(x) = 0$ for all $x \in W \setminus \{x_0\}$). In affine coordinates $y = (y_1, \dots, y_{d_0}) \in \mathbb{F}_2^{d_0}$ on $W$ with $y = 0 \leftrightarrow x_0$,
   $$
   \delta_{x_0}(y) = \prod_{j=1}^{d_0} (1 \oplus y_j), \qquad |\mathrm{supp}_W(\delta_{x_0})| = 1, \qquad \deg_{\mathbb{F}_2}(\delta_{x_0}) = d_0.
   $$
2. **($k$-Independent Subflat Slicing Obstruction).** Define the **$k$-independent threshold dimension**
   $$
   d_0^*(T) := \lfloor b^*(T)\rfloor + 1 = \begin{cases}
   1, & |T| = 1, \\
   3, & |T| = 2, \\
   7 \text{ (general)}, \; 4 \text{ (deep, } \delta=1\text{)}, \; 3 \text{ (deep, } \delta \ge 2\text{)}, & |T| = 3, \\
   10 \text{ (general)}, \; 7 \text{ (deep)}, & |T| = 4.
   \end{cases}
   $$
   Then for every $d_0 \ge d_0^*(T)$ (completely independent of $k$), **no** $d_0$-dimensional affine subflat $W = x_0 + U \subseteq E$ can be unpunctured:
   $$
   \forall U \in \mathrm{Gr}(d_0, V_E) \quad (d_0 \ge d_0^*(T)): \qquad (x_0 + U) \cap U_{\le T_*} \ne \emptyset.
   $$
   Equivalently, every $U \in \mathrm{Gr}(d_0, V_E)$ contains a non-zero vector $u \in U \setminus \{0\}$ such that $x_0 + u \in B^E_l := E \cap A_l$ for some active deeper puncture $l \in H_{\le T_*} \setminus T$, forcing $x_0 + u \in \mathrm{Ov}_{|T|+1}(H) \setminus \Lambda_k$.
3. **($D_k$-Free Excess Support on Punctured Subflats of $E$).** For every affine subflat $F_E = x_0 + U \subseteq E$ of dimension $d' \ge d_0^*(T)$, the set of excess outside-$\Lambda_k$ survivors inside $F_E \cap U_{\le T_*}$ satisfies the $k$-independent lower bound
   $$
   \big|(F_E \setminus \{x_0\}) \cap U_{\le T_*} \cap \{x : P_T^{\ne 0}(x) = 1\}\big| \;\ge\; 2^{d' - b^*(T)} - 1 \;\ge\; 2^{d' - b^*(T) - 1} \;\ge\; 1.
   $$
   Consequently, if the active punctures on $F_E$ have relative codimensions $\tilde{c}_l = \mathrm{codim}_{F_E}(F_E \cap A_l) \ge 1$ ($l \in \mathcal{L}_{\mathrm{act}}(F_E)$), then
   $$
   \sum_{l \in \mathcal{L}_{\mathrm{act}}(F_E)} 2^{-\tilde{c}_l} \;\ge\; 2^{-b^*(T)} - 2^{-d'}.
   $$
4. **(Exact Grassmannian Hitting & $q$-Kraft Bound on $E$).** Let $\mathcal{L}_{\mathrm{act}}(E) := \{l \in H_{\le T_*} \setminus T : B^E_l := E \cap A_l \ne \emptyset\}$, and for each $l \in \mathcal{L}_{\mathrm{act}}(E)$ let $c^E_l := \mathrm{codim}_E(B^E_l) \ge 1$ and $L^E_l := \mathrm{span}_{\mathbb{F}_2}(B^E_l - x_0) \le V_E$ ($\mathrm{codim}_{V_E}(L^E_l) = c^E_l - 1$). Then for every $d_0$ with $d_0^*(T) \le d_0 \le d_E$, the Grassmannian $\mathrm{Gr}(d_0, V_E)$ is covered by the Schubert hitting varieties $\mathcal{H}_{d_0}(L^E_l) := \{U \in \mathrm{Gr}(d_0, V_E) : \dim(U \cap L^E_l) \ge c^E_l\}$, so
   $$
   \sum_{l \in \mathcal{L}_{\mathrm{act}}(E)} \frac{\left[\begin{smallmatrix} d_E - c^E_l + 1 \\ d_0 - c^E_l \end{smallmatrix}\right]_2}{\left[\begin{smallmatrix} d_E \\ d_0 \end{smallmatrix}\right]_2} \;\ge\; 1.
   $$
   Taking $d_0 = d_0^*(T)$ yields the $k$-independent Multiplicity-Kraft bound on $E$:
   $$
   \sum_{\substack{l \in \mathcal{L}_{\mathrm{act}}(E) \\ c^E_l \le d_0^*(T)}} 2^{-c^E_l} \;>\; 2^{-d_0^*(T)}.
   $$

## Proof

See Section 1 (Theorem 1.1) of `attacks/round31-argon/46-point-anchored-grassmannian-ov4-elimination.md`. Verified symbolically and exhaustively in `scripts/r31_46_grassmannian_ov4_elimination_verify.py` (Suite 1).

## Evidence

Refuted in round 35: the counterexample is in `attacks/round35-repair/referee-R19.md`, under this card.

## History

- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R19.md`): Wrong. Clause 4 fails at $k=1$, $n=5$, $T$ = full cube, singleton punctures: a hitting $U$ need not have $\dim(U \cap L_l) \ge c_l$, and punctures with $c_l > d_0$ are dropped. Clauses 1-3 need $W \subseteq 
- 2026-10-30 attacks/round35-repair/W2-L-report.md: clause 4 is false ($d_0=1$ example) and clauses 1-3 need $W$ inside the cell; route Thm 1.1 is sound; successors S4011, S4012, S4013.
