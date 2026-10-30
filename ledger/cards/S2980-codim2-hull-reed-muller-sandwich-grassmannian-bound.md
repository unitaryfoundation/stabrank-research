---
id: S2980
title: In-layer hull Reed-Muller sandwich, point-anchored Grassmannian bound, and unconditional codim-2 hull closure
kind: theorem
status: deprecated
priority: high
tags: [project-b, s0045, s0351, s2149, s2842, s2620, reed-muller, affine-hull, codim-2, grassmannian, fixed-k]
uses: [S0001, S0004, S0041, S0052, S0065, S0420, S0425, S2100, S2101, S2102, S2140, S2142, S2240, S2341, S2420, S2421, S2422, S2620, S2621, S2622, S2780, S2784, S2801, S2825, S2842, S3800]
related: [S0023, S0045, S0351, S0622, S2107, S2108, S2149, S2981, S2982, S2983, S2984, S2985, S2986]
proofs: [attacks/round31-argon/35-codim2-hull-kraft-ov4-pruning.md]
created: 2026-10-22
date: 2026-10-22
superseded_by: S3861
statement_sha: a604051f5d5deb77
---

## Statement

Let $H \subseteq \mathcal{L}$ be a $k$-dispersion-bounded active line family ($\operatorname{disp}(H) \le k$, so $h_S(k) \le k$ for every nonempty finite $S \subseteq \mathbb{F}_2^n$), let $L \subseteq \mathcal{L}$ be a background family of lines, and let $T \subseteq L \cup H$ be an arbitrary nonempty line family with intersection flat $A_T = \bigcap_{l \in T} A_l$, open cell

$$
\Omega_T^\circ = A_T \setminus \bigcup_{l' \in (L \cup H)\setminus T} A_{l'},
$$

and in-layer cell hull

$$
F_*(T) := \operatorname{aff}_{\mathbb{F}_2}(\Omega_T^\circ) \subseteq A_T, \qquad d_*(T) := \dim_{\mathbb{F}_2} F_*(T) \quad (\text{when } \Omega_T^\circ \ne \emptyset).
$$

For any affine subflat $F \subseteq F_*(T)$, set $D_T(F) := \operatorname{deg}_{\mathbb{F}_2}(P_T^{\ne 0}|_F)$ (with $D_T^* := D_T(F_*(T))$) and write

$$
d_0^*(D, k) := \min\left\{ d \in \mathbb{N} : 2^{d - D} > D_k(d) = \sum_{j=0}^k \binom{d}{j} \right\}.
$$

Whenever $\Omega_T^\circ \ne \emptyset$, the following hold simultaneously:

1. **Hull Reed--Muller Sandwich:**
   $$
   |\Omega_T^\circ| \le h_{\Omega_T^\circ}(k) \le D_k(d_*(T)) = \sum_{j=0}^k \binom{d_*(T)}{j},
   $$
   and on the hull $F_*(T)$ the boolean non-vanishing indicator $P_T^{\ne 0}|_{F_*(T)}$ is identically equal to $1$ on $\Omega_T^\circ \ne \emptyset$, hence $P_T^{\ne 0}|_{F_*(T)} \not\equiv 0$ with algebraic degree $0 \le D_T^* \le 3(|T|-1)$. Consequently,
   $$
   |\operatorname{supp}(P_T^{\ne 0}|_{F_*(T)})| \ge 2^{d_*(T) - D_T^*} \ge 2^{d_*(T) - 3(|T|-1)}.
   $$

2. **Unconditional Hull-Restricted Codimension-2 Law:** For every external line $l' \in (L \cup H) \setminus T$ with $F_*(T) \cap A_{l'} \ne \emptyset$,
   $$
   \operatorname{codim}_{F_*(T)}(F_*(T) \cap A_{l'}) \ge 2.
   $$
   In particular, no external line $l' \in (L \cup H) \setminus T$ can cut $F_*(T)$ in codimension $0$ or $1$, without any flat-closedness hypothesis on $T$.

3. **Hull-Level Escape Threshold and Point-Anchored Grassmannian Multiplicative Bound:** For every affine subflat $F \subseteq F_*(T)$ with $F \cap \Omega_T^\circ \ne \emptyset$ and $\dim F = d \ge d_0^*(D_T(F), k)$, setting $d_0 := d_0^*(D_T(F), k)$,
   $$
   |(F \cap U_{\le T_*}) \cup (F \cap U_T^H)| \ge \max\left( 2^{d - D_T(F)} - |F \cap \Omega_T^\circ|,\; \left\lceil \frac{2^d - 1}{2^{d_0} - 1} \right\rceil \right) > 0,
   $$
   where $U_{\le T_*} = A_T \cap \bigcup_{l \in L \setminus T} A_l$ and $U_T^H = A_T \cap \bigcup_{l' \in H \setminus T} A_{l'}$. This removes the exponential side condition $|H \setminus T| < 2^{d_*(T) - 3(|T|-1)}$.

4. **Exact Fixed-$k$ Escape Threshold Table ($k \in \{3, 5, 7\}$):**

   | Algebraic degree $D_T(F)$ | Cell / hull regime | $d_0^*(D, 3)$ | $d_0^*(D, 5)$ | $d_0^*(D, 7)$ |
   |---:|---|---:|---:|---:|
   | $0$ | Shallow ($e_j \le 1$), balanced deep 2-cell ($e_1=e_2 \ge 3$), balanced deep 3-cell ($e_1=e_2 > e_3 \ne 2$) | $4$ | $6$ | $8$ |
   | $2$ | Parity sub-hull of any active deep 2-cell or deep 3-cell (`S2981`) | $10$ | $14$ | $18$ |
   | $3$ | Full hull of any active deep 2-cell ($|T|=2$) | $11$ | $16$ | $21$ |
   | $4$ | Downward induction sum at $\mu_0 = 3$ ($0 + 2 + 2 = 4$, `S2983`) | $13$ | $18$ | $23$ |
   | $5$ | Full hull of an active deep 3-cell ($|T|=3$, `S2981`) | $14$ | $20$ | $25$ |
   | $6$ | Generic 3-cell degree cap $3(|T|-1)=6$ (`S2620`) | $16$ | $21$ | $26$ |
   | $8$ | Parity sub-hull of a 4-cell ($|T|=4$) | $18$ | $24$ | $30$ |
   | $9$ | Generic 4-cell degree cap $3(|T|-1)=9$ (`S2620`) | $20$ | $26$ | $31$ |
   | $12$ | Generic 5-cell degree cap $3(|T|-1)=12$ (`S2620`) | $24$ | $30$ | $36$ |

## Proof summary

1. Since $\Omega_T^\circ \subseteq F_*(T) \cong \mathbb{F}_2^{d_*(T)}$ and no external line of $H \setminus T$ meets $\Omega_T^\circ$, on $\Omega_T^\circ$ only the lines of $T \cap H$ are active and non-vanishing of the active stabilizer check holds everywhere on $\Omega_T^\circ$, giving $|\Omega_T^\circ| \le h_{\Omega_T^\circ}(k) \le D_k(d_*(T))$ (`S0425`, `S2484`, `S2825`). By `S2620`, $\operatorname{deg}_{\mathbb{F}_2}(P_T^{\ne 0}|_{A_T}) \le 3(|T|-1)$, and since $P_T^{\ne 0}(x) = 1$ for all $x \in \Omega_T^\circ \ne \emptyset$, Warning's theorem gives $|\operatorname{supp}(P_T^{\ne 0}|_{F_*(T)})| \ge 2^{d_*(T) - D_T^*}$.
2. Because $F_*(T) = \operatorname{aff}_{\mathbb{F}_2}(\Omega_T^\circ)$ is generated by points of $\Omega_T^\circ$ and $\Omega_T^\circ \cap A_{l'} = \emptyset$ for every $l' \in (L \cup H) \setminus T$, `S2801`(1)--(2) and `S2842`(1) apply verbatim to $S = \Omega_T^\circ$, yielding $\operatorname{codim}_{F_*(T)}(F_*(T) \cap A_{l'}) \ge 2$.
3. On $F \subseteq F_*(T)$ with $x_0 \in F \cap \Omega_T^\circ$ and $\dim F = d \ge d_0 := d_0^*(D_T(F), k)$, every $d_0$-dimensional affine subflat $W \subseteq F$ through $x_0$ satisfies $P_T^{\ne 0}(x_0) = 1$, so $|\operatorname{supp}(P_T^{\ne 0}|_W)| \ge 2^{d_0 - D_T(F)} > D_k(d_0) \ge |W \cap \Omega_T^\circ|$. Every point in $\operatorname{supp}(P_T^{\ne 0}|_W) \setminus \Omega_T^\circ$ lies in $E \setminus \{x_0\}$ where $E := (F \cap U_{\le T_*}) \cup (F \cap U_T^H)$. Double-counting over the $\left[\begin{smallmatrix} d \\ d_0 \end{smallmatrix}\right]_2$ subspaces of $V = F - x_0$ of dimension $d_0$, in which each nonzero vector of $E - x_0$ lies in $\left[\begin{smallmatrix} d-1 \\ d_0-1 \end{smallmatrix}\right]_2$ subspaces, yields $|E| \ge \left\lceil (2^d - 1)/(2^{d_0} - 1) \right\rceil$.

Full details are given in Theorem 1.1 of `attacks/round31-argon/35-codim2-hull-kraft-ov4-pruning.md`.

## History

- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R11.md`): Overclaimed. Sealed $\Omega_T^\circ$ drops $\cap\Lambda_k$, `disp` is undefined, no decomposition is stated; clause 1 is false as written. Route Thm 1.1 is sound; clauses 2, 3 and all table numbers check. |
- 2026-10-30 attacks/round35-repair/W2-B-report.md: route Thm 1.1(c), hull law on $\Omega_T^\circ$; S2980 itself is with W2-E.
- 2026-10-30 attacks/round35-repair/W2-E-report.md: Overclaimed; sealed setting void, $h_S(k)\le k$ for every $S$ is unsatisfiable; route Thm 1.1 sound; successors S3860, S3861, S3862, clause 2 is S2842(2).
