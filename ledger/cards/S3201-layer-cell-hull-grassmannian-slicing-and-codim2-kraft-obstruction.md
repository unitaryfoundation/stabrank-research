---
id: S3201
slug: layer-cell-hull-grassmannian-slicing-and-codim2-kraft-obstruction
title: Layer-Cell Hull Grassmannian Slicing and Codimension-2 Dual-Cone Separating Hyperplanes
kind: theorem
status: refuted
priority: high
tags: [round-31, wave-3, layer-cell-hull, grassmannian-slicing, dual-cone, separating-hyperplane, multi-overlap]
uses: [S0001, S0004, S0052, S0065, S2240, S2422, S2760, S2761, S2780, S2781, S2782, S2783, S2800, S2801, S2805, S2821, S2824, S2840, S2841, S2842, S2882]
related: [S0045, S0622, S2149, S3200, S3202, S3203, S3204, S3205, S3206]
proofs: [attacks/round31-argon/46-point-anchored-grassmannian-ov4-elimination.md]
scripts: [scripts/r31_46_grassmannian_ov4_elimination_verify.py]
created: 2026-10-22
date: 2026-10-22
superseded_by: S4015
statement_sha: 8bb5b3a1d5663032
---

## Statement

Let $n \ge 5$, let $A$ be a gap-free canonical hyperplane realization over $\mathbb{Q}(\zeta_8)$ with active exponent bound $k \ge 1$ (`S0052`), and let $T \subseteq H$ ($1 \le |T| \le 4$) be an overlap cell with non-empty interior $\Omega_T^\circ = (C_T^H \setminus U_{\le T_*}) \cap \Lambda_k \ne \emptyset$. Let $F_*(T) := \mathrm{aff}_{\mathbb{F}_2}(\Omega_T^\circ) \subseteq A_T$ be the Layer-Cell Hull (`S2842`, `S2801`) with dimension $d_*(T) := \dim_{\mathbb{F}_2} F_*(T) \ge \lceil \log_2 |\Omega_T^\circ|\rceil$, fix an anchor $x_0 \in \Omega_T^\circ$, and set $V_* := F_*(T) - x_0 \le \mathbb{F}_2^n$. Let $\mathcal{L}_{\mathrm{act}}^*(T) := \{l \in H_{\le T_*} \setminus T : B^*_l := F_*(T) \cap A_l \ne \emptyset\}$ be the set of active deeper punctures on $F_*(T)$, with relative codimension $c^*_l(T) := \mathrm{codim}_{F_*(T)}(B^*_l)$.

Then:
1. **(Universal Codimension-$\ge 2$ and Dual-Cone Separating Hyperplanes on $F_*(T)$).** By `S2842(2)` and `S2801(1)`, every active puncture $l \in \mathcal{L}_{\mathrm{act}}^*(T)$ satisfies $c^*_l(T) \ge 2$, and the punctured span $L^*_l := \mathrm{span}_{\mathbb{F}_2}(B^*_l - x_0) = W_l \oplus \mathbb{F}_2 v_l \le V_*$ ($W_l := B^*_l - v_l - x_0$, $\mathrm{codim}_{V_*}(W_l) = c^*_l(T)$, $v_l \in (B^*_l - x_0) \setminus W_l$) has codimension $c^*_l(T) - 1 \ge 1$ in $V_*$. For each $\alpha \in V_*^* \setminus \{0\}$, the $x_0$-anchored hyperplane $H_\alpha(x_0) := x_0 + \ker(\alpha) \subset F_*(T)$ completely avoids $B^*_l$ ($H_\alpha(x_0) \cap B^*_l = \emptyset$) if and only if $\alpha$ lies in the dual affine flat
   $$
   A^*_l := \{\alpha \in W_l^\perp : \alpha(v_l) = 1\} \;\subset\; V_*^* \setminus \{0\}, \qquad \dim_{\mathbb{F}_2} A^*_l = c^*_l(T) - 1 \ge 1, \quad |A^*_l| = 2^{c^*_l(T) - 1} \ge 2.
   $$
   In particular, **every** active puncture $B^*_l$ on $F_*(T)$ is completely eliminated by at least $2^{c^*_l(T) - 1} \ge 2$ distinct $x_0$-anchored hyperplanes $H_\alpha(x_0) \subset F_*(T)$, whereas on $H_\alpha(x_0)$ each remaining active puncture drops in codimension by at most $1$ ($\mathrm{codim}_{H_\alpha(x_0)}(H_\alpha(x_0) \cap B^*_{l'}) \in \{c^*_{l'}(T)-1, c^*_{l'}(T)\}$).
2. **(Grassmannian Hitting Covering on $F_*(T)$).** Let $d_{\mathrm{tr}}^*(T) := d_{\mathrm{tr}}(k; b^*(T))$ be the exact degree-corrected threshold of `S2783` ($k+1$ for $|T|=1$; $k+2$ for $|T|=2$; $k+3$ or $k+2$ for deep $|T|=3$ by `S3202`; $k+4$ for deep $|T|=4$ by `S3203`). For every $d_0$ with $d_{\mathrm{tr}}^*(T) \le d_0 \le d_*(T)$, every $U \in \mathrm{Gr}(d_0, V_*)$ intersects $U_{\le T_*} - x_0$ non-trivially, so $\mathrm{Gr}(d_0, V_*) = \bigcup_{l \in \mathcal{L}_{\mathrm{act}}^*(T)} \mathcal{H}_{d_0}(L^*_l)$, and
   $$
   \sum_{\substack{l \in \mathcal{L}_{\mathrm{act}}^*(T) \\ 2 \le c^*_l(T) \le d_0}} \frac{\left[\begin{smallmatrix} d_*(T) - c^*_l(T) + 1 \\ d_0 - c^*_l(T) \end{smallmatrix}\right]_2}{\left[\begin{smallmatrix} d_*(T) \\ d_0 \end{smallmatrix}\right]_2} \;\ge\; 1, \qquad
   \sum_{\substack{l \in \mathcal{L}_{\mathrm{act}}^*(T) \\ 2 \le c^*_l(T) \le d_{\mathrm{tr}}^*(T)}} 2^{-c^*_l(T)} \;>\; 2^{-d_{\mathrm{tr}}^*(T)}.
   $$
3. **(Codimension-Preserving Inheritance to $E_*^{(0)}(x_0)$).** Let $E_*^{(0)}(x_0) = F_*(T) \cap E^{(0)}(x_0) \subseteq F_*(T)$ (`S2821`) be the upward hull-pinned subflat of codimension $r_*(T, x_0) := \mathrm{codim}_{F_*(T)} E_*^{(0)}(x_0) \le \min(k - r_1, d_*(T))$ and dimension $d_*^{(0)}(T, x_0) = d_*(T) - r_*(T, x_0)$. For each $l \in \mathcal{L}_{\mathrm{act}}(E_*^{(0)}(x_0))$, the relative codimension $c^{*,(0)}_l := \mathrm{codim}_{E_*^{(0)}(x_0)}(E_*^{(0)}(x_0) \cap A_l)$ satisfies
   $$
   \max\!\big(1,\, c^*_l(T) - r_*(T, x_0)\big) \;\le\; c^{*,(0)}_l \;\le\; c^*_l(T),
   $$
   and whenever $d_*^{(0)}(T, x_0) \ge d_0^*(T) = \lfloor b^*(T)\rfloor + 1$, Theorem `S3200` applies directly on $E_*^{(0)}(x_0)$ with the $k$-independent threshold $d_0^*(T)$.
4. **(Pivot-Pinned Outside-Layer Subflat $F_{I_+}(F_*(T)) \subseteq F_*(T) \setminus \Lambda_k$).** By `S2824(2)` and `S2781`/`S2882`, if $d_*(T) \ge k - r_1 + 1 + \lceil b^*(T)\rceil$, then selecting a pivot basis $I_0 \cup \{l_*\} \subseteq H_{\le 1}$ on $F_*(T)$ of size $r_*(T, x_0) + 1 \le k - r_1 + 1$ and setting $F_{I_+}(F_*(T)) := E_*^{(0)}(x_0) + (x_{\mathrm{piv}} - x_0)$ yields an affine subflat $F_{I_+}(F_*(T)) \subseteq F_*(T)$ of codimension $r_*(T, x_0) + 1 \le k - r_1 + 1$ such that
   $$
   F_{I_+}(F_*(T)) \cap \Lambda_k = \emptyset \qquad \text{and} \qquad \big|\mathrm{supp}_{F_{I_+}(F_*(T))}(g_T^H)\big| = \big|F_{I_+}(F_*(T)) \cap U_{\le T_*} \cap \{x : P_T^{\ne 0}(x) = 1\}\big| \;\ge\; 2^{d_*(T) - r_*(T, x_0) - 1 - b^*(T)} \;\ge\; 1,
   $$
   forcing the purely outside-$\Lambda_k$ Multiplicity-Kraft inequality $\sum_{l \in \mathcal{L}_{\mathrm{act}}(F_{I_+})} 2^{-\mathrm{codim}_{F_{I_+}}(F_{I_+} \cap A_l)} \ge 2^{-b^*(T)}$.

## Proof

See Section 2 (Theorem 2.1) of `attacks/round31-argon/46-point-anchored-grassmannian-ov4-elimination.md`. Verified in `scripts/r31_46_grassmannian_ov4_elimination_verify.py` (Suite 2).

## Evidence

Refuted in round 35: the counterexample is in `attacks/round35-repair/referee-R19.md`, under this card.

## History

- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R19.md`): Wrong. Clause 2: an unpunctured $(k+2)$-flat inside $F_*(T)$ of a 2-cell (E1), Kraft sums empty. $d_{\mathrm{tr}}$ is defined nowhere. Clause 4 flat has the wrong codimension. Clauses 1, 3 are correct. |
- 2026-10-30 attacks/round35-repair/W2-L-report.md: clause 2 false on E1, $d_{\mathrm{tr}}$ undefined, clause 4 wrong codimension; successors S4014, S4015, S4016, and the last bullet of Thm 2.1(2) is in S4013.
