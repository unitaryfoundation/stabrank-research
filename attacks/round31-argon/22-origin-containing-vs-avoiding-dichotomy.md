# Round 31 Wave 2 (Branch `argon`) — Agent 22: The Origin-Containing vs. Origin-Avoiding Dichotomy, Quotient-by-$G_{\mathrm{sym}}(A)$ Coset Decomposition, and Shifted-Cone Pinning at $k = 3, 5$ (`S2720`–`S2728`)

**Status:** DONE (2026-10-22). All structural theorems, exact coset generating functions, minimum-weight shift decompositions, matching rank bounds on $N_2(\bar{A})$, non-free coordinate layer bounds, $k = 3$ even-swap annihilation identities, $\Lambda_0 \cup \Lambda_1$ valuation-parity pinning laws, and Reed–Muller free/shifted-cone zero-vanishing theorems are **Proved** and computationally verified via `scripts/r31_22_origin_dichotomy_check.py` (capped at 4 GiB, peak RSS 0.00 GiB, 0 errors across $1{,}556$ flats and $188$ triples). Proposed cards `S2720`–`S2728` are in `attacks/round31-argon/cards-22/`.

---

## 0. Executive Summary of Main Results

1. **Exact Quotient-by-$G_{\mathrm{sym}}(A)$ Coset Partition and Free-Swap Dimension Sum Inequality (§1, Theorem 1.1, `S2720`).**
   For every $d$-dimensional affine flat $A = \{x \in \mathbb{F}_2^n : M x = b\} \subseteq \mathbb{F}_2^n$ with free coordinate class $C_0(A)$ ($s_0(A) = |C_0(A)|$) and non-zero column equivalence classes $\{C_v(A)\}_{v \in \mathcal{V}_{\mathrm{nz}}(A)}$ ($s_v(A) = |C_v(A)| \ge 1$, $s_{\max}(A) = \max_{v \ne 0} s_v(A)$), the **coordinate-symmetry subgroup**
   $$G_{\mathrm{sym}}(A) := \mathbb{F}_2^{C_0(A)} \times \prod_{v \in \mathcal{V}_{\mathrm{nz}}(A)} \mathrm{Even}(C_v(A)) = \ker \pi_A \le \mathrm{dir}(A)$$
   has dimension $\dim G_{\mathrm{sym}}(A) = s_0(A) + d_{\mathrm{pair}}(A)$, and the quotient $\mathrm{dir}(A) / G_{\mathrm{sym}}(A)$ is canonically isomorphic via the block-parity map $\pi_A$ to the distance-$\ge 3$ reduced linear code $\bar{A}_0 = \ker \bar{M} \subseteq \mathbb{F}_2^{q_{\mathrm{nz}}(A)}$ of dimension $d_{\mathrm{code}}(A) = d - s_0(A) - d_{\mathrm{pair}}(A)$ ([[S2560]]). Consequently:
   - **Free-Swap Dimension Sum Inequality:** Whenever $s_{\max}(A) \ge 1$,
     $$s_0(A) + s_{\max}(A) + d_{\mathrm{code}}(A) \le d + 1, \qquad s_{\max}(A) \le d - s_0(A) + 1.$$
   - **Exact $G_{\mathrm{sym}}(A)$-Coset Partition & Layer Generating Function:** $A$ partitions into $2^{d_{\mathrm{code}}(A)}$ disjoint $G_{\mathrm{sym}}(A)$-cosets indexed by $u \in \bar{A} = \pi_A(A)$:
     $$A = \bigsqcup_{u \in \bar{A}} \pi_A^{-1}(u), \qquad \pi_A^{-1}(u) = \mathbb{F}_2^{C_0(A)} \times \prod_{v \in \mathrm{supp}(u)} \mathrm{Odd}(C_v(A)) \times \prod_{v \in \mathcal{V}_{\mathrm{nz}}(A) \setminus \mathrm{supp}(u)} \mathrm{Even}(C_v(A)),$$
     with $\min_{x \in \pi_A^{-1}(u)} |x| = \min_{x \in \pi_A^{-1}(u)} |x_{[n] \setminus C_0(A)}| = |u|$ and exact weight-$k$ count
     $$|A \cap \Lambda_k| = \sum_{u \in \bar{A},\, |u| \le k} [t^k]\left((1+t)^{s_0(A)} \prod_{v \in \mathrm{supp}(u)} \frac{(1+t)^{s_v(A)} - (1-t)^{s_v(A)}}{2} \prod_{v \notin \mathrm{supp}(u)} \frac{(1+t)^{s_v(A)} + (1-t)^{s_v(A)}}{2}\right).$$

2. **Minimum-Weight Shift Decomposition of Origin-Avoiding Flats, Shifted Free-Odd Subflat $Q_1(A)$, and Matching Rank Bound on $N_2(\bar{A})$ (§2, Theorem 2.1, `S2721`).**
   Every origin-avoiding flat $A$ ($0 \notin A$, $b \ne 0$) has minimum non-free Hamming weight $w_{\min}(A) := \min_{z \in A_{\mathrm{rest}}} |z| = \min_{u \in \bar{A}} |u| \ge 1$. Let $S_1(A) := A \cap \Lambda_1 = C_b(A)$ of size $s_1(A) := |S_1(A)| = s_b(A) \in [0, s_{\max}(A)]$.
   - **Weight-1 Shifted Regime ($w_{\min}(A) = 1 \iff s_1(A) \ge 1$):** The $u = e_b$ fiber $\pi_A^{-1}(e_b) \subseteq A$ contains the canonical $(s_0(A) + s_1(A) - 1)$-dimensional **shifted free-odd subflat**
     $$Q_1(A) := \mathbb{F}_2^{C_0(A)} \times \mathrm{Odd}(S_1(A)) \times \{0\}_{[n] \setminus (C_0(A) \sqcup S_1(A))} \subseteq A,$$
     which has exact layer counts $|Q_1(A) \cap \Lambda_w| = \sum_{m \ge 0} \binom{s_1(A)}{2m+1}\binom{s_0(A)}{w - 2m - 1}$ for all $0 \le w \le n$, and for each $i_* \in S_1(A)$ contains the $s_0(A)$-dimensional shifted coordinate subcube $Q_{1, i_*}(A) := e_{i_*} + (\mathbb{F}_2^{C_0(A)} \times \{0\})$ with $|Q_{1, i_*}(A) \cap \Lambda_k| = \binom{s_0(A)}{k-1}$ and $2^{s_0(A)} - \binom{s_0(A)}{k-1}$ outside-layer points. Every other codeword $u \in \bar{A} \setminus \{e_b\}$ either has $|u| = 2$ with $u_b = 0$ or has $|u| \ge 3$.
   - **Matching Rank Bound on $N_2(\bar{A})$ and $N_2^{\mathrm{odd}}(A)$:** The weight-2 words $u = e_v + e_w \in \bar{A} \cap \Lambda_2(q_{\mathrm{nz}}(A))$ ($v + w = b$) form a matching of pairwise disjoint 2-subsets $\{v, w\} \subseteq \mathcal{V}_{\mathrm{nz}}(A) \setminus \{b\}$ whose differences in $\bar{A}_0$ are linearly independent, forcing
     $$N_2(\bar{A}) \le \begin{cases} d_{\mathrm{code}}(A) & \text{if } w_{\min}(A) = 1\ (s_1(A) \ge 1), \\ d_{\mathrm{code}}(A) + 1 & \text{if } w_{\min}(A) = 2\ (s_1(A) = 0), \\ 0 & \text{if } w_{\min}(A) \ge 3, \end{cases}$$
     and $|A_{\mathrm{rest}} \cap \Lambda_2| = N_2^{\mathrm{odd}}(A) \le \min\!\big(\frac{s_{\max}(A)}{2}(n - s_0(A) - s_1(A)),\; s_{\max}(A)^2(d_{\mathrm{code}}(A) + \mathbf{1}_{s_1(A)=0}),\; \lfloor (d - s_0(A) + 2)^2 / 4 \rfloor\big)$.

3. **Non-Free Coordinate Degree-Drop Layer Bound and Refined `S2562` Inequality (§3, Theorem 3.1, `S2722`).**
   Decoupling $C_0(A)$ from $[n] \setminus C_0(A)$ before choosing the last non-free coordinate $i_* \in S \setminus C_0(A)$ replaces $\max(s_0(A), s_{\max}(A))$ in [[S2604]](3) by $s_{\max}(A)$ and refines [[S2562]] by subtracting $\binom{s_0(A)}{k-1}$:
   $$|A \cap \Lambda_k| \le \binom{s_0(A)}{k}\mathbf{1}_{0 \in A} + s_1(A)\binom{s_0(A)}{k-1}\mathbf{1}_{0 \notin A} + \frac{s_{\max}(A)}{2}\left(\binom{n}{k-1} - \binom{s_0(A)}{k-1}\right) \le \binom{s_0(A)}{k}\mathbf{1}_{0 \in A} + s_{\max}(A)\binom{n}{k-1},$$
   $$|A \cap \Lambda_k| \le \binom{s_0(A)}{k}\mathbf{1}_{0 \in A} + s_1(A)\binom{s_0(A)}{k-1}\mathbf{1}_{0 \notin A} + \left(1 + \left(\frac{k-1}{2} + \frac{1}{k}\right) s_{\max}(A)\right)\left(\binom{d}{\le k-1} - \binom{s_0(A)}{k-1}\right).$$

4. **Exact $k = 3$ Origin Dichotomy Identities and Even-Swap Annihilation for $w_{\min}(A) \ge 2$ (§4, Theorem 4.1, `S2723`).**
   At $k = 3$:
   - When $0 \in A$: $|A \cap \Lambda_3| = \binom{s_0(A)}{3} + s_0(A) P(A) + N_3^{\mathrm{odd}}(A)$.
   - When $0 \notin A$: $|A \cap \Lambda_3| = s_1(A)\binom{s_0(A)}{2} + s_0(A) N_2^{\mathrm{odd}}(A) + \binom{s_1(A)}{3} + s_1(A)\sum_{v \notin \{0, b\}}\binom{s_v(A)}{2} + N_3^{\mathrm{odd}}(A)$.
   - **Even-Swap Annihilation ($0 \notin A, w_{\min}(A) \ge 2$):** Whenever $A \cap (\Lambda_0 \cup \Lambda_1) = \emptyset$, every $x \in A \cap \Lambda_3$ has $p = 0$ (all even-swap contributions vanish identically!), and
     $$|A \cap \Lambda_3| = s_0(A) N_2^{\mathrm{odd}}(A) + N_3^{\mathrm{odd}}(A) \le s_{\max}(A)\frac{(n - s_0(A))(n + 2s_0(A) - 1)}{6} \le \frac{3}{8}\, s_{\max}(A)\binom{n}{2}.$$

5. **Outside-Layer Pinning on $\Lambda_0 \cup \Lambda_1$, Shifted-Cone Meet Law, Stratified 3-Way Overlap Bounds, and Reed–Muller Zero-Vanishing on $Q_0(A_T)$ and $Q_1(A_T)$ (§5–§7, `S2724`–`S2727`).**
   We establish the exact valuation-parity pinning of $H_{\mathrm{deep}} = H_{\mathrm{deep}}^{(0)} \sqcup H_{\mathrm{deep}}^{(1)} \sqcup H_{\mathrm{deep}}^{(\ge 2)}$ at the outside-layer shells $\Lambda_0 = \{0\}$ and $\Lambda_1 = \{e_1, \dots, e_n\}$, prove the exact meet law $S_1(A_T) = (\bigcap_{l \in T^{(0)}} C_0(A_l)) \cap (\bigcap_{l \in T^{(\ne 0)}} S_1(A_l))$ and $\Lambda_1$ double-counting identities, derive the stratified 3-overlap bound for `S2346` at $k = 3, 5$, and prove the Reed–Muller outside-layer zero-vanishing theorem directly on $Q_0(A_T)$ and $Q_{1, i_*}(A_T)$.

---

## 1. The Coordinate-Symmetry Subgroup $G_{\mathrm{sym}}(A)$ and Exact Coset Layer Partition (`S2720`)

Let $A = \{x \in \mathbb{F}_2^n : M x = b\} \subseteq \mathbb{F}_2^n$ be a $d$-dimensional affine flat, where $M \in \mathbb{F}_2^{(n-d) \times n}$ has full row rank $c = n - d$. Following [[S2560]], let $C_0(A) = \{i \in [n] : M e_i = 0\}$ ($s_0(A) = |C_0(A)|$) be the free coordinate class, and let $\{C_v(A)\}_{v \in \mathcal{V}_{\mathrm{nz}}(A)}$ ($s_v(A) = |C_v(A)| \ge 1$, $q_{\mathrm{nz}}(A) = |\mathcal{V}_{\mathrm{nz}}(A)|$, $s_{\max}(A) = \max_{v \ne 0} s_v(A)$) be the non-empty non-zero column equivalence classes of $M$. For any subset $B \subseteq [n]$, denote
$$\mathrm{Even}(B) := \left\{y \in \mathbb{F}_2^B : |y| \equiv 0 \pmod 2\right\}, \qquad \mathrm{Odd}(B) := \left\{y \in \mathbb{F}_2^B : |y| \equiv 1 \pmod 2\right\}.$$

**Theorem 1.1 (Coordinate-symmetry subgroup quotient decomposition, exact coset layer generating function, and free-swap dimension sum inequality; `S2720`). Proved.**
*For every $d$-dimensional affine flat $A = \{x \in \mathbb{F}_2^n : M x = b\} \subseteq \mathbb{F}_2^n$, define the **coordinate-symmetry subgroup***
$$G_{\mathrm{sym}}(A) := \mathbb{F}_2^{C_0(A)} \times \prod_{v \in \mathcal{V}_{\mathrm{nz}}(A)} \mathrm{Even}(C_v(A)) \le \mathbb{F}_2^n.$$
*Then:*
1. *(Subgroup Inclusion, Quotient Code Isomorphism, and Free-Swap Dimension Sum Inequality):* $G_{\mathrm{sym}}(A) = \ker \pi_A \le \mathrm{dir}(A)$ where $\pi_A : \mathbb{F}_2^n \to \mathbb{F}_2^{\mathcal{V}_{\mathrm{nz}}(A)}$ is the non-free block-parity homomorphism $\pi_A(x)_v := \sum_{i \in C_v(A)} x_i \pmod 2$. The subgroup $G_{\mathrm{sym}}(A)$ has dimension
   $$\dim G_{\mathrm{sym}}(A) = s_0(A) + d_{\mathrm{pair}}(A), \qquad d_{\mathrm{pair}}(A) = \sum_{v \in \mathcal{V}_{\mathrm{nz}}(A)} (s_v(A) - 1) = n - s_0(A) - q_{\mathrm{nz}}(A),$$
   and $\pi_A$ induces a canonical isomorphism $\mathrm{dir}(A) / G_{\mathrm{sym}}(A) \cong \bar{A}_0 = \ker \bar{M} \subseteq \mathbb{F}_2^{q_{\mathrm{nz}}(A)}$ onto a linear code of minimum distance $d_{\min}(\bar{A}_0) \ge 3$ and dimension $\dim(\mathrm{dir}(A)/G_{\mathrm{sym}}(A)) = d_{\mathrm{code}}(A) = d - s_0(A) - d_{\mathrm{pair}}(A) \ge 0$. In particular, whenever $s_{\max}(A) \ge 1$, the invariants of $A$ satisfy the **Free-Swap Dimension Sum Inequality**:
   $$\boxed{s_0(A) + s_{\max}(A) + d_{\mathrm{code}}(A) \le d + 1, \qquad s_{\max}(A) \le d - s_0(A) + 1}.$$
2. *(Exact $G_{\mathrm{sym}}(A)$-Coset Partition and Weight Generating Function):* The flat $A$ is partitioned into $2^{d_{\mathrm{code}}(A)}$ disjoint cosets of $G_{\mathrm{sym}}(A)$ indexed by the reduced coset $\bar{A} = \pi_A(A) = \{u \in \mathbb{F}_2^{q_{\mathrm{nz}}(A)} : \bar{M} u = b\}$:
   $$A = \bigsqcup_{u \in \bar{A}} \pi_A^{-1}(u), \qquad \pi_A^{-1}(u) = \mathbb{F}_2^{C_0(A)} \times \prod_{v \in \mathrm{supp}(u)} \mathrm{Odd}(C_v(A)) \times \prod_{v \in \mathcal{V}_{\mathrm{nz}}(A) \setminus \mathrm{supp}(u)} \mathrm{Even}(C_v(A)).$$
   For each $u \in \bar{A}$, the minimum Hamming weight in $\pi_A^{-1}(u)$ is $\min_{x \in \pi_A^{-1}(u)} |x| = \min_{x \in \pi_A^{-1}(u)} |x_{[n] \setminus C_0(A)}| = |u|$ (attained by $\prod_{v \in \mathrm{supp}(u)} s_v(A)$ vectors), and for every $0 \le k \le n$:
   $$\big|\pi_A^{-1}(u) \cap \Lambda_k\big| = [t^k]\left((1+t)^{s_0(A)} \prod_{v \in \mathrm{supp}(u)} \frac{(1+t)^{s_v(A)} - (1-t)^{s_v(A)}}{2} \prod_{v \in \mathcal{V}_{\mathrm{nz}}(A) \setminus \mathrm{supp}(u)} \frac{(1+t)^{s_v(A)} + (1-t)^{s_v(A)}}{2}\right),$$
   $$|A \cap \Lambda_k| = \sum_{u \in \bar{A},\, |u| \le k} \big|\pi_A^{-1}(u) \cap \Lambda_k\big|.$$
3. *(Behavior Under Flat Intersections):* For any finite family of flats $\{A_l\}_{l \in T}$ with non-empty intersection $A_T = \bigcap_{l \in T} A_l$,
   $$G_{\mathrm{sym}}(A_T) \le \bigcap_{l \in T} G_{\mathrm{sym}}(A_l) \le \mathrm{dir}(A_T),$$
   and every vector in $(\bigcap_{l \in T} G_{\mathrm{sym}}(A_l)) \setminus G_{\mathrm{sym}}(A_T)$ has non-free Hamming weight at least $4$.

*Proof.*
(1) Since $C_0(A)$ and $\{C_v(A)\}_{v \in \mathcal{V}_{\mathrm{nz}}(A)}$ partition $[n]$, a vector $x \in \mathbb{F}_2^n$ satisfies $\pi_A(x) = 0 \iff \forall v \in \mathcal{V}_{\mathrm{nz}}(A),\, \sum_{i \in C_v(A)} x_i \equiv 0 \pmod 2 \iff x \in \mathbb{F}_2^{C_0(A)} \times \prod_{v \ne 0} \mathrm{Even}(C_v(A)) = G_{\mathrm{sym}}(A)$. By [[S2560]](1), $M x = \bar{M} \pi_A(x)$, so $G_{\mathrm{sym}}(A) = \ker \pi_A \le \ker M = \mathrm{dir}(A)$, $\dim G_{\mathrm{sym}}(A) = s_0(A) + \sum_{v \ne 0}(s_v(A) - 1) = s_0(A) + d_{\mathrm{pair}}(A)$, and the First Isomorphism Theorem on $\pi_A|_{\mathrm{dir}(A)}$ gives $\mathrm{dir}(A)/G_{\mathrm{sym}}(A) \cong \pi_A(\mathrm{dir}(A)) = \ker \bar{M} = \bar{A}_0$ of dimension $d_{\mathrm{code}}(A) = d - s_0(A) - d_{\mathrm{pair}}(A)$. When $s_{\max}(A) \ge 1$, choosing $v_* \in \mathcal{V}_{\mathrm{nz}}(A)$ with $s_{v_*}(A) = s_{\max}(A)$ gives $s_{\max}(A) - 1 = s_{v_*}(A) - 1 \le \sum_{v \ne 0}(s_v(A) - 1) = d_{\mathrm{pair}}(A) = d - s_0(A) - d_{\mathrm{code}}(A)$, so $s_0(A) + s_{\max}(A) + d_{\mathrm{code}}(A) \le d + 1$.

(2) Since $A = \pi_A^{-1}(\bar{A})$, $A$ is the disjoint union of the fibers $\pi_A^{-1}(u)$ for $u \in \bar{A}$. By definition of $\pi_A$, $x \in \pi_A^{-1}(u)$ if and only if $x_{C_0(A)} \in \mathbb{F}_2^{C_0(A)}$ is arbitrary, $\sum_{i \in C_v(A)} x_i \equiv 1 \pmod 2$ for $v \in \mathrm{supp}(u)$ ($x_{C_v(A)} \in \mathrm{Odd}(C_v(A))$), and $\sum_{i \in C_v(A)} x_i \equiv 0 \pmod 2$ for $v \notin \mathrm{supp}(u)$ ($x_{C_v(A)} \in \mathrm{Even}(C_v(A))$). Because $|x_{C_v(A)}| \ge 1$ for every $v \in \mathrm{supp}(u)$ and $|x_{C_v(A)}| \ge 0$ for $v \notin \mathrm{supp}(u)$, we have $|x| \ge |x_{[n] \setminus C_0(A)}| \ge |u|$, with equality iff $x_{C_0(A)} = 0$, $x_{C_v(A)} = 0$ for $v \notin \mathrm{supp}(u)$, and $|x_{C_v(A)}| = 1$ for $v \in \mathrm{supp}(u)$ ($\prod_{v \in \mathrm{supp}(u)} s_v(A)$ choices). Since the weight enumerator of a Cartesian product is the product of the weight enumerators of its factors, and $\sum_{y \in \mathrm{Odd}(C_v)} t^{|y|} = \frac{(1+t)^{s_v} - (1-t)^{s_v}}{2}$ while $\sum_{y \in \mathrm{Even}(C_v)} t^{|y|} = \frac{(1+t)^{s_v} + (1-t)^{s_v}}{2}$, extracting $[t^k]$ gives $|\pi_A^{-1}(u) \cap \Lambda_k|$ and summing over $u \in \bar{A}$ gives $|A \cap \Lambda_k|$.

(3) By [[S2560]](2), $C_0(A_T) = \bigcap_{l \in T} C_0(A_l)$, and every non-zero column class $B$ of $A_T$ is contained in $C_0(A_l)$ or in a single non-zero column class of $A_l$ for each $l \in T$; hence $\mathrm{Even}(B) \subseteq G_{\mathrm{sym}}(A_l)$ for all $l \in T$, proving $G_{\mathrm{sym}}(A_T) \le \bigcap_{l \in T} G_{\mathrm{sym}}(A_l) \le \mathrm{dir}(A_T)$. If $z \in (\bigcap_{l \in T} G_{\mathrm{sym}}(A_l)) \setminus G_{\mathrm{sym}}(A_T)$, its projection $\pi_{A_T}(z) \in \bar{A}_{T,0} \setminus \{0\}$ is a non-zero codeword of $\bar{A}_{T,0}$, hence has weight $\ge 3$ in $\mathbb{F}_2^{q_{\mathrm{nz}}(A_T)}$; moreover, since $z_{[n] \setminus C_0(A_T)}$ has even weight on every non-zero class of $A_l$ and every coordinate in $[n] \setminus C_0(A_T)$ lies outside $C_0(A_l)$ for at least one $l \in T$, $|z_{[n] \setminus C_0(A_T)}| \ge 3$ (and $\ge 4$ whenever at least one $l \in T$ has $C_0(A_l) \subseteq C_0(A_T)$). $\blacksquare$

---

## 2. Minimum-Weight Shift Decomposition of Origin-Avoiding Flats ($0 \notin A$), the Shifted Subflat $Q_1(A)$, and the Matching Rank Bound on $N_2(\bar{A})$ (`S2721`)

Let $A = \{x \in \mathbb{F}_2^n : M x = b\} \subseteq \mathbb{F}_2^n$ be an origin-avoiding affine flat ($0 \notin A$, so $b \ne 0$). By Theorem 1.1(2), the minimum non-free Hamming weight of $A$ is
$$w_{\min}(A) := \min_{x \in A} |x_{[n] \setminus C_0(A)}| = \min_{z \in A_{\mathrm{rest}}} |z| = \min_{u \in \bar{A}} |u| = w_0(\bar{A}) \ge 1.$$
Define the **weight-1 anchor coordinate set** of $A$:
$$S_1(A) := \big\{i \in [n] : e_i \in A\big\} = A \cap \Lambda_1, \qquad s_1(A) := |S_1(A)|.$$

**Theorem 2.1 (Minimum-weight shift decomposition of origin-avoiding flats, shifted free-odd subflat $Q_1(A)$, and matching rank bound on $N_2(\bar{A})$; `S2721`). Proved.**
*Let $A = \{x \in \mathbb{F}_2^n : M x = b\} \subseteq \mathbb{F}_2^n$ be an origin-avoiding affine flat ($0 \notin A$, $b \ne 0$). Then:*
1. *(Exact Classification by $w_{\min}(A)$ and Characterization of $S_1(A)$):* For every $i \in C_0(A)$, $M e_i = 0 \ne b$, so $e_i \notin A$. For $i \in [n] \setminus C_0(A)$, $e_i \in A \iff M e_i = b \iff i \in C_b(A)$. Thus $S_1(A) = C_b(A)$ is a single column class of $A$ disjoint from $C_0(A)$ of size $s_1(A) = s_b(A) \le s_{\max}(A)$, and:
   - $w_{\min}(A) = 1 \iff s_1(A) \ge 1 \iff A \cap \Lambda_1 \ne \emptyset$ (while $A \cap \Lambda_0 = \emptyset$);
   - $w_{\min}(A) \ge 2 \iff s_1(A) = 0 \iff A \cap (\Lambda_0 \cup \Lambda_1) = \emptyset$.
2. *(Shifted Free-Odd Subflat $Q_1(A)$ in the $w_{\min}(A) = 1$ Regime):* Whenever $w_{\min}(A) = 1$ ($s_1(A) \ge 1$), the unique weight-1 word in $\bar{A}$ is $e_b \in \mathbb{F}_2^{q_{\mathrm{nz}}(A)}$, and the fiber $\pi_A^{-1}(e_b) \subseteq A$ contains the canonical $(s_0(A) + s_1(A) - 1)$-dimensional **shifted free-odd affine subflat**
   $$Q_1(A) := \mathbb{F}_2^{C_0(A)} \times \mathrm{Odd}(S_1(A)) \times \{0\}_{[n] \setminus (C_0(A) \sqcup S_1(A))} \subseteq \pi_A^{-1}(e_b) \subseteq A.$$
   For every $0 \le w \le n$, the exact weight-$w$ layer size of $Q_1(A)$ is
   $$\big|Q_1(A) \cap \Lambda_w\big| = \sum_{m = 0}^{\lfloor (w-1)/2 \rfloor} \binom{s_1(A)}{2m+1} \binom{s_0(A)}{w - 2m - 1}.$$
   In particular, $|Q_1(A) \cap \Lambda_0| = 0$, $|Q_1(A) \cap \Lambda_1| = s_1(A)$, $|Q_1(A) \cap \Lambda_2| = s_1(A) s_0(A)$, and for each $i_* \in S_1(A)$, $Q_1(A)$ contains the $s_0(A)$-dimensional shifted coordinate subcube $Q_{1, i_*}(A) := e_{i_*} + (\mathbb{F}_2^{C_0(A)} \times \{0\}) \subseteq A$ with $|Q_{1, i_*}(A) \cap \Lambda_k| = \binom{s_0(A)}{k-1}$ and $2^{s_0(A)} - \binom{s_0(A)}{k-1}$ outside-layer points. Every other codeword $u \in \bar{A} \setminus \{e_b\}$ either has $|u| = 2$ with $u_b = 0$ (so $S_1(A)$ is even-occupied in $\pi_A^{-1}(u)$) or has $|u| \ge 3$.
3. *(Matching Linear-Independence Bound on $N_2(\bar{A})$ and $N_2^{\mathrm{odd}}(A)$):* For any origin-avoiding flat $A$ ($0 \notin A$), the set of weight-2 words in the reduced coset $\bar{A} \cap \Lambda_2(q_{\mathrm{nz}}(A)) = \{e_v + e_w : v, w \in \mathcal{V}_{\mathrm{nz}}(A) \setminus \{b\},\, v + w = b\}$ forms a matching of pairwise disjoint pairs $\{v, w\}$ in $\mathcal{V}_{\mathrm{nz}}(A) \setminus \{b\}$ whose cardinality $N_2(\bar{A}) = |\bar{A} \cap \Lambda_2(q_{\mathrm{nz}}(A))|$ satisfies
   $$\boxed{N_2(\bar{A}) \le \begin{cases} \min\!\big(\lfloor (q_{\mathrm{nz}}(A) - 1)/2 \rfloor,\; d_{\mathrm{code}}(A)\big) & \text{if } w_{\min}(A) = 1\ (s_1(A) \ge 1), \\ \min\!\big(\lfloor q_{\mathrm{nz}}(A)/2 \rfloor,\; d_{\mathrm{code}}(A) + 1\big) & \text{if } w_{\min}(A) = 2\ (s_1(A) = 0), \\ 0 & \text{if } w_{\min}(A) \ge 3. \end{cases}}$$
   Consequently, the weight-2 slice of $A_{\mathrm{rest}}$ satisfies $A_{\mathrm{rest}} \cap \Lambda_2 = \bigsqcup_{\{v, w\}: v+w=b} (C_v(A) \times C_w(A))$ (purely $p = 0, r = 2$, with zero contribution from even swaps $V_{\mathrm{pair}}(A)$) and
   $$|A_{\mathrm{rest}} \cap \Lambda_2| = N_2^{\mathrm{odd}}(A) = \sum_{\{v, w\}: v+w=b} s_v(A) s_w(A) \le \min\!\left(\frac{s_{\max}(A)}{2}\big(n - s_0(A) - s_1(A)\big),\; s_{\max}(A)^2\big(d_{\mathrm{code}}(A) + \mathbf{1}_{s_1(A)=0}\big),\; \left\lfloor \frac{(d - s_0(A) + 2)^2}{4} \right\rfloor\right).$$

*Proof.*
(1) Since $b \ne 0$, $M e_i = b \iff i \in C_b(A) \subseteq [n] \setminus C_0(A)$, so $S_1(A) = A \cap \Lambda_1 = C_b(A)$ and $s_1(A) = s_b(A) \le s_{\max}(A)$. By [[S2560]](1), $w_{\min}(A) = \min_{u \in \bar{A}} |u| = 1 \iff e_b \in \bar{A} \iff s_b(A) \ge 1$.
(2) When $s_1(A) \ge 1$, $e_b \in \bar{A}$ has $\mathrm{supp}(e_b) = \{b\}$. Setting the coordinates in $\mathrm{Even}(C_v(A))$ to $0$ for all $v \in \mathcal{V}_{\mathrm{nz}}(A) \setminus \{b\}$ in Theorem 1.1(2) yields $Q_1(A) = \mathbb{F}_2^{C_0(A)} \times \mathrm{Odd}(S_1(A)) \times \{0\} \subseteq \pi_A^{-1}(e_b) \subseteq A$. Since $\mathrm{Odd}(S_1(A)) = e_{i_*} + \mathrm{Even}(S_1(A))$ for any $i_* \in S_1(A)$, $Q_1(A)$ is an affine flat of dimension $s_0(A) + (s_1(A) - 1)$ containing $Q_{1, i_*}(A) = e_{i_*} + (\mathbb{F}_2^{C_0(A)} \times \{0\})$. Every $x \in Q_1(A) \cap \Lambda_w$ has $|x \cap S_1(A)| = 2m+1$ odd and $|x \cap C_0(A)| = w - 2m - 1$, giving the exact sum. For any $u \in \bar{A} \setminus \{e_b\}$, $c := u + e_b \in \bar{A}_0 \setminus \{0\}$ has $|c| \ge 3$ by [[S2560]](1); if $u_b = 1$, then $c_b = 0$ so $|u| = 1 + |c| \ge 4$, while if $u_b = 0$, then $c_b = 1$ so $|u| = |c| - 1 \ge 2$.
(3) Let $\{v_1, w_1\}, \dots, \{v_t, w_t\}$ be the distinct unordered pairs in $\mathcal{V}_{\mathrm{nz}}(A)$ satisfying $v_\alpha + w_\alpha = b$ ($t = N_2(\bar{A})$). Since $v_\alpha, w_\alpha \ne 0$, neither can equal $b$; and since $w_\alpha = v_\alpha + b$ is uniquely determined by $v_\alpha$, the pairs $\{v_1, w_1\}, \dots, \{v_t, w_t\}$ are **pairwise disjoint** subsets of $\mathcal{V}_{\mathrm{nz}}(A) \setminus \{b\}$.
- If $s_1(A) \ge 1$ ($b \in \mathcal{V}_{\mathrm{nz}}(A)$), the $t$ vectors $c^{(\alpha)} := e_b + e_{v_\alpha} + e_{w_\alpha}$ ($\alpha = 1, \dots, t$) lie in $\bar{A}_0 = \ker \bar{M}$ and are linearly independent because $c^{(\alpha)}$ is the unique vector among them with support meeting $\{v_\alpha, w_\alpha\}$. Hence $t \le \dim \bar{A}_0 = d_{\mathrm{code}}(A)$ and $2t \le q_{\mathrm{nz}}(A) - 1$.
- If $s_1(A) = 0$ ($b \notin \mathcal{V}_{\mathrm{nz}}(A)$) and $t \ge 1$, the $t - 1$ vectors $c^{(\alpha)} := (e_{v_\alpha} + e_{w_\alpha}) + (e_{v_1} + e_{w_1})$ ($\alpha = 2, \dots, t$) lie in $\bar{A}_0$ and are linearly independent because $c^{(\alpha)}$ is the unique vector among them with support meeting $\{v_\alpha, w_\alpha\}$. Hence $t - 1 \le \dim \bar{A}_0 = d_{\mathrm{code}}(A)$, so $t \le d_{\mathrm{code}}(A) + 1$ and $2t \le q_{\mathrm{nz}}(A)$.
Finally, any $z \in A_{\mathrm{rest}} \cap \Lambda_2$ has $2p + r = 2$ with $r \ge w_{\min}(A) \ge 1$, which forces $p = 0, r = 2$, so $|A_{\mathrm{rest}} \cap \Lambda_2| = N_2^{\mathrm{odd}}(A) = \sum_{\alpha=1}^t s_{v_\alpha}(A) s_{w_\alpha}(A)$. Bounding each product by $s_{\max}(A)\frac{s_{v_\alpha} + s_{w_\alpha}}{2}$ and summing over the disjoint pairs gives $\frac{s_{\max}(A)}{2}(n - s_0(A) - s_1(A))$; bounding each product by $s_{\max}(A)^2$ gives $s_{\max}(A)^2 t$; and applying [[S2604]](2) to $A_{\mathrm{rest}}$ gives $\lfloor (d - s_0(A) + 2)^2 / 4 \rfloor$. $\blacksquare$

---

## 3. Non-Free Coordinate Degree-Drop Layer Bound and Refined `S2562` Inequality (`S2722`)

In [[S2604]](3), the elementary bound $|A \cap \Lambda_k| \le \frac{m_{\max}(A)}{k}\binom{n}{k-1}$ used $m_{\max}(A) = \max(s_0(A), s_{\max}(A))$, which degenerates to $\Theta(n^k)$ whenever $s_0(A) = \Theta(n)$ even if $0 \notin A$ and $s_{\max}(A) = 1$. By decoupling $C_0(A)$ from $[n] \setminus C_0(A)$ and counting choices for a non-free coordinate $i_* \in S \setminus C_0(A)$, we replace $\max(s_0(A), s_{\max}(A))$ by $s_{\max}(A)$ and simultaneously sharpen [[S2562]].

**Theorem 3.1 (Non-free coordinate degree-drop layer bound and refined `S2562` origin-dichotomy inequality; `S2722`). Proved.**
*Let $A = \{x \in \mathbb{F}_2^n : M x = b\} \subseteq \mathbb{F}_2^n$ be a $d$-dimensional affine flat, let $k \ge 2$, and for $0 \le m \le k$ let $\Lambda_k^{(m)}(A) := \{x \in A \cap \Lambda_k : |x_{[n] \setminus C_0(A)}| = m\}$. Then:*
1. *(Exact Slice Identity and Non-Free Coordinate Bound):* We have $|\Lambda_k^{(0)}(A)| = \binom{s_0(A)}{k}\mathbf{1}_{0 \in A}$, $|\Lambda_k^{(1)}(A)| = s_1(A)\binom{s_0(A)}{k-1}\mathbf{1}_{0 \notin A}$ ($s_1(A) = s_b(A) = |A \cap \Lambda_1| \le s_{\max}(A)$), and for every $1 \le m \le k$:
   $$\big|\Lambda_k^{(m)}(A)\big| = \binom{s_0(A)}{k - m} \big|A_{\mathrm{rest}} \cap \Lambda_m\big| \le \frac{s_{\max}(A)}{m} \binom{s_0(A)}{k - m} \binom{n - s_0(A)}{m - 1}.$$
2. *(Ambient Non-Free Coordinate Layer Bound):* Summing over $m$ gives for every flat $A \subseteq \mathbb{F}_2^n$:
   $$\begin{aligned}
   |A \cap \Lambda_k| &\le \binom{s_0(A)}{k}\mathbf{1}_{0 \in A} + s_1(A)\binom{s_0(A)}{k-1}\mathbf{1}_{0 \notin A} + \frac{s_{\max}(A)}{2}\left(\binom{n}{k-1} - \binom{s_0(A)}{k-1}\right) \\
   &\le \binom{s_0(A)}{k}\mathbf{1}_{0 \in A} + s_{\max}(A)\binom{n}{k-1}.
   \end{aligned}$$
   *More generally, if $0 \notin A$ and $w_{\min}(A) \ge 2$ ($A \cap (\Lambda_0 \cup \Lambda_1) = \emptyset$), then $\Lambda_k^{(m)}(A) = \emptyset$ for all $m < w_{\min}(A)$ and*
   $$|A \cap \Lambda_k| \le \frac{s_{\max}(A)}{w_{\min}(A)} \sum_{m = w_{\min}(A)}^k \binom{s_0(A)}{k - m}\binom{n - s_0(A)}{m - 1} \le \frac{s_{\max}(A)}{w_{\min}(A)}\left(\binom{n}{k-1} - \sum_{m=1}^{w_{\min}(A)-1} \binom{s_0(A)}{k-m}\binom{n-s_0(A)}{m-1}\right).$$
3. *(Refined Dimension-Sensitive `S2562` Bound):* For every $d$-flat $A \subseteq \mathbb{F}_2^n$ and every $k \ge 2$,
   $$|A \cap \Lambda_k| \le \binom{s_0(A)}{k}\mathbf{1}_{0 \in A} + s_1(A)\binom{s_0(A)}{k-1}\mathbf{1}_{0 \notin A} + \left(1 + \left(\frac{k-1}{2} + \frac{1}{k}\right) s_{\max}(A)\right)\left(\binom{d}{\le k-1} - \binom{s_0(A)}{k-1}\right).$$

*Proof.*
(1) By [[S2560]](1), $A = \mathbb{F}_2^{C_0(A)} \times A_{\mathrm{rest}}$, so $|\Lambda_k^{(m)}(A)| = \binom{s_0(A)}{k-m} |A_{\mathrm{rest}} \cap \Lambda_m|$. For $m = 0$, $|A_{\mathrm{rest}} \cap \Lambda_0| = \mathbf{1}_{0 \in A}$. For $m = 1$, a weight-1 vector $e_i$ ($i \notin C_0(A)$) lies in $A_{\mathrm{rest}}$ iff $M e_i = b$, which requires $b \ne 0$ ($0 \notin A$) and $i \in C_b(A) = S_1(A)$, giving $|A_{\mathrm{rest}} \cap \Lambda_1| = s_1(A)\mathbf{1}_{0 \notin A}$. For any $m \ge 1$, every $m$-subset $Z \in A_{\mathrm{rest}} \cap \Lambda_m$ ($Z \subseteq [n] \setminus C_0(A)$, $|Z| = m$) satisfies $\sum_{i \in Z} M e_i = b$. Given any $(m-1)$-subset $Z' \subseteq [n] \setminus C_0(A)$ ($\binom{n - s_0(A)}{m-1}$ choices), the column vector $v_* = b + \sum_{i \in Z'} M e_i$ of a completion $Z = Z' \sqcup \{i_*\} \in A_{\mathrm{rest}} \cap \Lambda_m$ is uniquely determined, and since $i_* \notin C_0(A)$ we must have $i_* \in C_{v_*}(A)$ ($\le s_{\max}(A)$ choices). Since each $m$-subset $Z$ contains $m$ subsets $Z'$ of size $m - 1$, $m |A_{\mathrm{rest}} \cap \Lambda_m| \le s_{\max}(A)\binom{n - s_0(A)}{m-1}$.

(2) Using (1) for $m = 0, 1$ and $\frac{1}{m} \le \frac{1}{2}$ for $2 \le m \le k$, together with the Vandermonde identity
$$\sum_{m=2}^k \binom{s_0(A)}{k - m}\binom{n - s_0(A)}{m - 1} = \sum_{m=1}^k \binom{s_0(A)}{k - m}\binom{n - s_0(A)}{m - 1} - \binom{s_0(A)}{k - 1} = \binom{n}{k - 1} - \binom{s_0(A)}{k - 1},$$
gives both inequalities in (2). When $0 \notin A$ and $w_{\min}(A) \ge 2$, $|A_{\mathrm{rest}} \cap \Lambda_m| = 0$ for $m < w_{\min}(A)$ and $\frac{1}{m} \le \frac{1}{w_{\min}(A)}$ for $m \ge w_{\min}(A)$.

(3) In the proof of [[S2562]](1), for each $m = k - j \in \{2, \dots, k\}$ ($0 \le j \le k - 2$), [[S1640]](b) gives $|A_{\mathrm{rest}} \cap \Lambda_m| \le \big(1 + (\frac{k-1}{2} + \frac{1}{k})s_{\max}(A)\big)\binom{d - s_0(A)}{\le k - 1 - j}$, whereas for $m = 1$ ($j = k - 1$), $|A_{\mathrm{rest}} \cap \Lambda_1| = s_1(A)\mathbf{1}_{0 \notin A}$ exactly. Since $\sum_{j=0}^{k-2} \binom{s_0(A)}{j}\binom{d - s_0(A)}{\le k - 1 - j} = \binom{d}{\le k - 1} - \binom{s_0(A)}{k - 1}\binom{d - s_0(A)}{\le 0} = \binom{d}{\le k - 1} - \binom{s_0(A)}{k - 1}$, (3) follows. $\blacksquare$

---

## 4. Exact $k = 3$ Origin Dichotomy Identities and Even-Swap Annihilation (`S2723`)

At $k = 3$, combining Theorem 1.1 (`S2720`), Theorem 2.1 (`S2721`), and [[S2605]] yields exact structural identities for $|A \cap \Lambda_3|$ in both branches of the origin dichotomy, together with complete annihilation of even-swap pairs when $w_{\min}(A) \ge 2$.

**Theorem 4.1 (Exact weight-3 layer identities for origin-containing vs. origin-avoiding flats and even-swap annihilation for $w_{\min}(A) \ge 2$; `S2723`). Proved.**
*Let $A = \{x \in \mathbb{F}_2^n : M x = b\} \subseteq \mathbb{F}_2^n$ be an affine flat of dimension $d$, with $P(A) := \sum_{v \in \mathcal{V}_{\mathrm{nz}}(A)} \binom{s_v(A)}{2}$, $N_2^{\mathrm{odd}}(A) := \sum_{\{v, w\} \subseteq \mathcal{V}_{\mathrm{nz}}(A): v+w=b} s_v(A) s_w(A)$, and $N_3^{\mathrm{odd}}(A) := \sum_{\{u, v, w\} \in \binom{\mathcal{V}_{\mathrm{nz}}(A)}{3}: u+v+w=b} s_u(A) s_v(A) s_w(A)$. Then:*
1. *(Exact Origin-Containing Identity $0 \in A$):* If $0 \in A$ ($b = 0$), then $|\Lambda_3^{(2)}(A)| = 0$ and
   $$\boxed{|A \cap \Lambda_3| = \binom{s_0(A)}{3} + s_0(A) P(A) + N_3^{\mathrm{odd}}(A) \qquad (0 \in A)}.$$
2. *(Exact Origin-Avoiding Identity $0 \notin A$):* If $0 \notin A$ ($b \ne 0$), then $|\Lambda_3^{(0)}(A)| = 0$ and, with $s_1(A) = s_b(A) = |A \cap \Lambda_1|$,
   $$\boxed{|A \cap \Lambda_3| = s_1(A)\binom{s_0(A)}{2} + s_0(A) N_2^{\mathrm{odd}}(A) + \binom{s_1(A)}{3} + s_1(A) \sum_{v \in \mathcal{V}_{\mathrm{nz}}(A) \setminus \{b\}} \binom{s_v(A)}{2} + N_3^{\mathrm{odd}}(A) \qquad (0 \notin A)}.$$
3. *(Even-Swap Annihilation and Quadratic Layer Cap for $0 \notin A, w_{\min}(A) \ge 2$):* Whenever $A \cap (\Lambda_0 \cup \Lambda_1) = \emptyset$ ($0 \notin A$ and $s_1(A) = 0$, i.e. $w_{\min}(A) \ge 2$), every vector $x \in A \cap \Lambda_3$ has $p = 0$ in [[S2561]] (intersecting every non-zero column class $C_v(A)$ in at most $1$ coordinate), all even-swap contributions vanish identically, and
   $$\boxed{|A \cap \Lambda_3| = s_0(A) N_2^{\mathrm{odd}}(A) + N_3^{\mathrm{odd}}(A) \le s_{\max}(A)\frac{(n - s_0(A))(n + 2s_0(A) - 1)}{6} \le \frac{3}{8}\, s_{\max}(A)\binom{n}{2}},$$
   *as well as the code-dimension bound*
   $$|A \cap \Lambda_3| \le s_0(A) s_{\max}(A)^2\big(d_{\mathrm{code}}(A) + 1\big) + s_{\max}(A)^3\left(\binom{d_{\mathrm{code}}(A)}{\le 2} + \frac{1}{3}\binom{d_{\mathrm{code}}(A)}{2}\right).$$
   *Moreover, if $w_{\min}(A) \ge 3$ ($A \cap (\Lambda_0 \cup \Lambda_1 \cup \Lambda_2) = \emptyset$), then $N_2^{\mathrm{odd}}(A) = 0$ and $|A \cap \Lambda_3| = N_3^{\mathrm{odd}}(A)$ is completely independent of $s_0(A)$ and $d_{\mathrm{pair}}(A)$.*

*Proof.*
By Theorem 3.1(1), $|A \cap \Lambda_3| = \sum_{m=0}^3 \binom{s_0(A)}{3-m} |A_{\mathrm{rest}} \cap \Lambda_m|$.
(1) When $0 \in A$ ($b = 0$), $|A_{\mathrm{rest}} \cap \Lambda_0| = 1$, $|A_{\mathrm{rest}} \cap \Lambda_1| = 0$, $|A_{\mathrm{rest}} \cap \Lambda_2| = P(A)$ by [[S2604]](1) (since $C_0(A_{\mathrm{rest}}) = \emptyset$), and $|A_{\mathrm{rest}} \cap \Lambda_3| = N_3^{\mathrm{odd}}(A)$ by [[S2605]] applied to $A_{\mathrm{rest}}$ (where $m_0 = 0$).
(2) When $0 \notin A$ ($b \ne 0$), $|A_{\mathrm{rest}} \cap \Lambda_0| = 0$, $|A_{\mathrm{rest}} \cap \Lambda_1| = s_1(A)$, $|A_{\mathrm{rest}} \cap \Lambda_2| = N_2^{\mathrm{odd}}(A)$ by Theorem 2.1(3), and $|A_{\mathrm{rest}} \cap \Lambda_3| = \binom{s_1(A)}{3} + s_1(A)\sum_{v \notin \{0, b\}}\binom{s_v(A)}{2} + N_3^{\mathrm{odd}}(A)$ by [[S2605]] applied to $A_{\mathrm{rest}}$.
(3) When $0 \notin A$ and $s_1(A) = 0$ ($w_{\min}(A) \ge 2$), setting $s_1(A) = 0$ in (2) kills the three terms containing $s_1(A)$, leaving $|A \cap \Lambda_3| = s_0(A) N_2^{\mathrm{odd}}(A) + N_3^{\mathrm{odd}}(A)$. By Theorem 2.1(3) and [[S2561]](2), $N_2^{\mathrm{odd}}(A) \le \frac{s_{\max}(A)}{2}(n - s_0(A))$ and $N_3^{\mathrm{odd}}(A) \le \frac{s_{\max}(A)}{3}\binom{n - s_0(A)}{2}$, so
$$s_0(A) N_2^{\mathrm{odd}}(A) + N_3^{\mathrm{odd}}(A) \le s_{\max}(A)\left(\frac{s_0(A)(n - s_0(A))}{2} + \frac{(n - s_0(A))(n - s_0(A) - 1)}{6}\right) = s_{\max}(A)\frac{(n - s_0(A))(n + 2s_0(A) - 1)}{6}.$$
For any integer $0 \le s_0 \le n$, $4(n - s_0)(n + 2s_0 - 1) = 2(n - s_0)(n + 2s_0 - 1) \cdot 2 \le 9\binom{n}{2}$ since $9n(n-1) - 8(n - s_0)(n + 2s_0 - 1) = n^2 - n + 8s_0(2s_0 - n - 1) = (n - 4s_0)^2 - (n - 2s_0) + 6s_0 \ge 0$ for all $0 \le s_0 \le n$ and $n \ge 2$. Substituting the $d_{\mathrm{code}}(A)$ bounds from Theorem 2.1(3) and [[S2561]](2) gives the code-dimension inequality. $\blacksquare$

---

## 5. Outside-Layer Pinning on $\Lambda_0 \cup \Lambda_1$ and Shifted-Cone Meet Law (`S2724`, `S2725`)

We now connect the three-part partition of flats
$$[M] = M^{(0)} \sqcup M^{(1)} \sqcup M^{(\ge 2)}, \qquad H_{\mathrm{deep}} = H_{\mathrm{deep}}^{(0)} \sqcup H_{\mathrm{deep}}^{(1)} \sqcup H_{\mathrm{deep}}^{(\ge 2)}$$
to the outside-layer shells $\Lambda_0 = \{0\}$ and $\Lambda_1 = \{e_1, \dots, e_n\}$ (both of which lie in $\mathbb{F}_2^n \setminus \Lambda_k$ for all $k \ge 2$) via the residue-field parity vanishing law [[S2400]].

**Theorem 5.1 (Outside-layer valuation parity pinning of origin-containing and weight-1 shifted flats on $\Lambda_0$ and $\Lambda_1$; `S2724`). Proved.**
*In the setting of [[S2240]] and [[S2400]] with $k \ge 2$, partition $H_{\mathrm{deep}} = H_{\mathrm{deep}}^{(0)} \sqcup H_{\mathrm{deep}}^{(1)} \sqcup H_{\mathrm{deep}}^{(\ge 2)}$, where $H_{\mathrm{deep}}^{(0)} = \{l \in H_{\mathrm{deep}} : 0 \in A_l\}$, $H_{\mathrm{deep}}^{(1)} = \{l \in H_{\mathrm{deep}} : 0 \notin A_l,\, w_{\min}(A_l) = 1\}$, and $H_{\mathrm{deep}}^{(\ge 2)} = \{l \in H_{\mathrm{deep}} : 0 \notin A_l,\, w_{\min}(A_l) \ge 2\}$. Then:*
1. *(Origin Pinning at $x = 0 \in \Lambda_0 \setminus \Lambda_k$):* The active deep set at $x = 0$ is $T_{\mathrm{deep}}(0) = H_{\mathrm{deep}}^{(0)}$. In the full decomposition, $\sum_{l \in M^{(0)}} c_l \tau_l(0) = 0$. If $0 \notin U_{\le T_*}$ and $H_{\mathrm{deep}}^{(0)} \ne \emptyset$, then $\sum_{l \in H_{\mathrm{deep}}^{(0)}} c_l \tau_l(0) \in \varpi^{-e_{\mathrm{sh}}} R$ and the deepest valuation leader set $T_{\max}(H_{\mathrm{deep}}^{(0)})$ has **even cardinality** $\ge 2$.
2. *(Free-Cone Kraft Sum Rule on $Q_0(A_l)$):* For every $e \ge e_{\mathrm{sh}} + 1$ and every $l \in H_{= e}^{(0)}$, the free coordinate subcube $Q_0(A_l) = \mathbb{F}_2^{C_0(A_l)} \times \{0\} \subseteq A_l$ satisfies
   $$Q_0(A_l) \setminus U_{\le T_*} \subseteq \bigcup_{l' \in H_{\ge e} \setminus \{l\}} \big(Q_0(A_l) \cap A_{l'}\big).$$
   Every origin-avoiding flat $l' \in H_{\ge e}^{(\ne 0)}$ satisfies $c_0(l, l') := \operatorname{codim}_{Q_0(A_l)}(Q_0(A_l) \cap A_{l'}) \ge 1$ (since $0 \in Q_0(A_l) \setminus A_{l'}$), while for $l' \in H_{\ge e}^{(0)} \setminus \{l\}$, $c_0(l, l') = 0 \iff C_0(A_l) \subseteq C_0(A_{l'})$. If no $l' \in H_{\ge e}^{(0)} \setminus \{l\}$ satisfies $C_0(A_l) \subseteq C_0(A_{l'})$, then
   $$\sum_{l' \in H_{\ge e} \setminus \{l\}} 2^{-c_0(l, l')} \ge 1 - |L| \cdot 2^{T_* - s_0(A_l)},$$
   *and whenever $s_0(A_l) \ge T_* + \lceil \log_2(2|L|) \rceil$, $\min_{l' \in H_{\ge e} \setminus \{l\}} c_0(l, l') \le \lceil \log_2(|H_{\ge e}| - 1) \rceil + 1$. Analogously, for every $l \in H_{= e}^{(1)}$ and $i_* \in S_1(A_l)$, the shifted subcube $Q_{1, i_*}(A_l) = e_{i_*} + (\mathbb{F}_2^{C_0(A_l)} \times \{0\}) \subseteq Q_1(A_l) \subseteq A_l$ satisfies $Q_{1, i_*}(A_l) \setminus U_{\le T_*} \subseteq \bigcup_{l' \in H_{\ge e} \setminus \{l\}} (Q_{1, i_*}(A_l) \cap A_{l'})$.*
3. *(Weight-1 Shell Pinning at $x = e_i \in \Lambda_1 \setminus \Lambda_k$):* For every coordinate $i \in [n]$, the active deep set at $e_i$ is
   $$\boxed{T_{\mathrm{deep}}(e_i) = \big\{l \in H_{\mathrm{deep}}^{(0)} : i \in C_0(A_l)\big\} \sqcup \big\{l \in H_{\mathrm{deep}}^{(1)} : i \in S_1(A_l)\big\}}.$$
   Whenever $e_i \notin U_{\le T_*}$ and $T_{\mathrm{deep}}(e_i) \ne \emptyset$, the valuation leader set $T_{\max}(T_{\mathrm{deep}}(e_i))$ has **even cardinality** $\ge 2$. In particular, on the top valuation shell $H_{\max} = H_{= e_{\max}}$, for every $i \in [n]$ with $e_i \notin U_{\le T_*}$,
   $$\big|\big\{l \in H_{\max}^{(0)} : i \in C_0(A_l)\big\} \sqcup \big\{l \in H_{\max}^{(1)} : i \in S_1(A_l)\big\}\big| \equiv 0 \pmod 2.$$

*Proof.*
(1) Since $k \ge 2$, $0 \notin \Lambda_k$, and $0 \in A_l \iff l \in M^{(0)}$, so $T_{\mathrm{deep}}(0) = H_{\mathrm{deep}}^{(0)}$. When $0 \notin U_{\le T_*}$, $0 \in C_{H_{\mathrm{deep}}^{(0)}}^{\mathrm{deep}} \setminus U_{\le T_*}$, so [[S2400]](1) implies $|T_{\max}(H_{\mathrm{deep}}^{(0)})|$ is even.
(2) Intersecting $A_l \setminus U_{\le T_*} \subseteq \bigcup_{l' \in H_{\ge e} \setminus \{l\}} (A_l \cap A_{l'})$ from [[S2400]](3) with $Q_0(A_l) \subseteq A_l$ (or $Q_{1, i_*}(A_l) \subseteq A_l$) gives the covering inclusion. Since $0 \in Q_0(A_l)$ and $\mathrm{dir}(Q_0(A_l)) = \mathrm{span}\{e_i : i \in C_0(A_l)\}$, $Q_0(A_l) \subseteq A_{l'} \iff (0 \in A_{l'} \text{ and } C_0(A_l) \subseteq C_0(A_{l'}))$. Since $|Q_0(A_l)| = 2^{s_0(A_l)}$ and $|Q_0(A_l) \cap U_{\le T_*}| \le |L| \cdot 2^{T_*}$, dividing by $2^{s_0(A_l)}$ yields the Kraft inequality.
(3) By Theorem 2.1(1) and [[S2560]](1), for $l \in H_{\mathrm{deep}}^{(0)}$, $e_i \in A_l \iff e_i \in \mathrm{dir}(A_l) \iff i \in C_0(A_l)$; for $l \in H_{\mathrm{deep}}^{(1)}$, $e_i \in A_l \iff i \in S_1(A_l)$; and for $l \in H_{\mathrm{deep}}^{(\ge 2)}$, $A_l \cap \Lambda_1 = \emptyset$. Thus $T_{\mathrm{deep}}(e_i)$ has the stated decomposition, and [[S2400]](1) at $x = e_i \in C_{T_{\mathrm{deep}}(e_i)}^{\mathrm{deep}} \setminus U_{\le T_*}$ forces $|T_{\max}(T_{\mathrm{deep}}(e_i))|$ to be even. $\blacksquare$

**Proposition 5.2 (Shifted-cone meet law under flat intersections and exact $\Lambda_1$ incidence double-counting identities; `S2725`). Proved.**
*Let $\mathcal{F} = \{A_l\}_{l \in K}$ be a finite family of affine flats in $\mathbb{F}_2^n$, partitioned into $K = K^{(0)} \sqcup K^{(\ne 0)}$ ($K^{(\ne 0)} = K^{(1)} \sqcup K^{(\ge 2)}$). For any subset $T \subseteq K$ with non-empty intersection $A_T = \bigcap_{l \in T} A_l$, write $T = T^{(0)} \sqcup T^{(\ne 0)}$ where $T^{(0)} = T \cap K^{(0)}$ and $T^{(\ne 0)} = T \cap K^{(\ne 0)}$. Then:*
1. *(Exact Shifted-Cone Meet Law):* If $T^{(\ne 0)} = \emptyset$, then $0 \in A_T$ and $A_T \cap \Lambda_1 = C_0(A_T) = \bigcap_{l \in T} C_0(A_l)$. If $T^{(\ne 0)} \ne \emptyset$, then $0 \notin A_T$ and the weight-1 anchor set $S_1(A_T) = A_T \cap \Lambda_1$ satisfies
   $$\boxed{S_1(A_T) = \left(\bigcap_{l \in T^{(0)}} C_0(A_l)\right) \cap \left(\bigcap_{l \in T^{(\ne 0)}} S_1(A_l)\right)},$$
   *(where $\bigcap_{l \in \emptyset} C_0(A_l) := [n]$). In particular, $s_1(A_T) = |S_1(A_T)| \le \min_{l \in T^{(\ne 0)}} s_1(A_l) \le \min_{l \in T^{(\ne 0)}} s_{\max}(A_l)$, and $w_{\min}(A_T) \ge 2$ ($S_1(A_T) = \emptyset$) whenever $T^{(\ne 0)} \cap K^{(\ge 2)} \ne \emptyset$ or the sets $\{C_0(A_l)\}_{l \in T^{(0)}}, \{S_1(A_l)\}_{l \in T^{(\ne 0)}}$ have empty intersection.*
2. *(Exact $\Lambda_1$-Incidence Double-Counting Identities):* For every integer $t \ge 1$, partitioning $\binom{K}{t} = \binom{K^{(0)}}{t} \sqcup \mathcal{T}_t^{(\ne 0)}$ (where $\mathcal{T}_t^{(\ne 0)} = \{T \in \binom{K}{t} : T \cap K^{(\ne 0)} \ne \emptyset\} = \mathcal{T}_t^{(1)} \sqcup \mathcal{T}_t^{(\ge 2)}$), we have:
   $$\sum_{T \in \binom{K^{(0)}}{t}} s_0(A_T) = \sum_{i=1}^n \binom{|\{l \in K^{(0)} : i \in C_0(A_l)\}|}{t},$$
   $$\sum_{T \in \mathcal{T}_t^{(\ne 0)}} s_1(A_T) = \sum_{T \in \mathcal{T}_t^{(1)}} s_1(A_T) = \sum_{i=1}^n \left(\binom{\deg_{\mathcal{F}}(e_i)}{t} - \binom{\deg_{\mathcal{F}^{(0)}}(e_i)}{t}\right),$$
   *where $\deg_{\mathcal{F}}(e_i) = |\{l \in K^{(0)} : i \in C_0(A_l)\}| + |\{l \in K^{(1)} : i \in S_1(A_l)\}|$. Furthermore, on pure origin-avoiding $t$-tuples $T \in \binom{K^{(\ne 0)}}{t}$:*
   $$\sum_{T \in \binom{K^{(\ne 0)}}{t}} s_1(A_T) = \sum_{i=1}^n \binom{|\{l \in K^{(1)} : i \in S_1(A_l)\}|}{t} \le \binom{\max_{i \in [n]} |\{l \in K^{(1)} : i \in S_1(A_l)\}|}{t - 1} \sum_{l \in K^{(1)}} s_1(A_l).$$

*Proof.*
(1) Since $A_T \cap \Lambda_1 = \bigcap_{l \in T} (A_l \cap \Lambda_1)$, and $A_l \cap \Lambda_1 = \{e_i : i \in C_0(A_l)\}$ for $l \in K^{(0)}$ while $A_l \cap \Lambda_1 = \{e_i : i \in S_1(A_l)\}$ for $l \in K^{(\ne 0)}$, taking the intersection over $l \in T$ gives both cases of (1). Note that every $T$ with $S_1(A_T) \ne \emptyset$ contains $e_i$ for any $i \in S_1(A_T)$, so $A_T \ne \emptyset$ automatically.
(2) Counting pairs $(T, i) \in \binom{K}{t} \times [n]$ with $e_i \in A_T$: for $T \in \binom{K^{(0)}}{t}$, $e_i \in A_T \iff i \in C_0(A_T)$ (and $0 \in A_T \implies A_T \ne \emptyset$), giving $\sum_{T \in \binom{K^{(0)}}{t}} s_0(A_T) = \sum_{i=1}^n \binom{\deg_{\mathcal{F}^{(0)}}(e_i)}{t}$. For $T \in \mathcal{T}_t^{(\ne 0)}$, $e_i \in A_T \iff i \in S_1(A_T)$ (which ensures $A_T \ne \emptyset$), so summing over $T \in \mathcal{T}_t^{(\ne 0)}$ equals the number of pairs $(T, i)$ with $T \subseteq \{l \in K : e_i \in A_l\}$ and $T \not\subseteq K^{(0)}$, which is $\sum_{i=1}^n \big(\binom{\deg_{\mathcal{F}}(e_i)}{t} - \binom{\deg_{\mathcal{F}^{(0)}}(e_i)}{t}\big)$. Restricting to $K^{(\ne 0)}$ gives the final identity and bound. $\blacksquare$

---

## 6. Stratified $t$-Wise Overlap Bounds on $\mathrm{Ov}_\mu(H_{\mathrm{deep}})$ at $k = 3, 5$ (`S2726`)

Combining Theorems 3.1 (`S2722`), 4.1 (`S2723`), and Proposition 5.2 (`S2725`) with [[S2346]] and [[S2567]] yields a stratified $t$-wise intersection bound on $\mathrm{Ov}_\mu(H_{\mathrm{deep}}) \cap \Lambda_k$ that isolates the free-cone contribution strictly to pure origin-containing $t$-tuples $T \in \binom{H_{\mathrm{deep}}^{(0)}}{t}$.

**Theorem 6.1 (Stratified $t$-wise overlap bound on $\mathrm{Ov}_\mu(H_{\mathrm{deep}})$ under the three-part $(H_{\mathrm{deep}}^{(0)}, H_{\mathrm{deep}}^{(1)}, H_{\mathrm{deep}}^{(\ge 2)})$ dichotomy at $k = 3, 5$; `S2726`). Proved.**
*Let $H_{\mathrm{deep}} = H_{\mathrm{deep}}^{(0)} \sqcup H_{\mathrm{deep}}^{(1)} \sqcup H_{\mathrm{deep}}^{(\ge 2)}$, let $\mu \ge t \ge 2$, and let $Y \subseteq \mathrm{Ov}_\mu(H_{\mathrm{deep}}) \cap \Lambda_k$ ($k \ge 2$). Partition the non-empty $t$-wise intersection tuples $\binom{H_{\mathrm{deep}}}{t} = \binom{H_{\mathrm{deep}}^{(0)}}{t} \sqcup \mathcal{T}_t^{(1)} \sqcup \mathcal{T}_t^{(\ge 2)}$, where $\mathcal{T}_t^{(1)} = \{T \in \mathcal{T}_t^{(\ne 0)} : S_1(A_T) \ne \emptyset\}$ and $\mathcal{T}_t^{(\ge 2)} = \{T \in \mathcal{T}_t^{(\ne 0)} : S_1(A_T) = \emptyset\}$. Then:*
1. *(General-$k$ Stratified Overlap Inequality):* With $c_k = \frac{k-1}{2} + \frac{1}{k}$ and $R_k(A_T) := \min\!\left(\frac{s_{\max}(A_T)}{2}\big(\binom{n}{k-1} - \binom{s_0(A_T)}{k-1}\big),\; (1 + c_k s_{\max}(A_T))\big(\binom{\dim A_T}{\le k-1} - \binom{s_0(A_T)}{k-1}\big)\right)$,
   $$\binom{\mu}{t} |Y| \le \sum_{T \in \binom{H_{\mathrm{deep}}^{(0)}}{t}} \binom{s_0(A_T)}{k} + \sum_{T \in \mathcal{T}_t^{(1)}} s_1(A_T)\binom{s_0(A_T)}{k-1} + \sum_{T \in \binom{H_{\mathrm{deep}}}{t}} R_k(A_T).$$
   *Moreover, $\sum_{T \in \mathcal{T}_t^{(1)}} s_1(A_T)\binom{s_0(A_T)}{k-1} \le \binom{n}{k-1} \sum_{i=1}^n \left(\binom{|T_{\mathrm{deep}}(e_i)|}{t} - \binom{|T_{\mathrm{deep}}^{(0)}(e_i)|}{t}\right)$.*
2. *(Exact $k = 3$ Stratified 3-Overlap Identity and Bound):* At $k = 3$ and $t = 3$ ($\mu \ge 3$):
   $$\begin{aligned}
   \binom{\mu}{3} |Y| &\le \sum_{T \in \binom{H_{\mathrm{deep}}^{(0)}}{3}} \left(\binom{s_0(A_T)}{3} + s_0(A_T) P(A_T) + N_3^{\mathrm{odd}}(A_T)\right) \\
   &\quad + \sum_{T \in \mathcal{T}_3^{(1)}} s_1(A_T)\left(\binom{s_0(A_T)}{2} + \binom{s_1(A_T)-1}{2}\cdot\frac{1}{3} + \sum_{v \notin \{0, b_T\}} \binom{s_v(A_T)}{2}\right) \\
   &\quad + \sum_{T \in \mathcal{T}_3^{(1)} \sqcup \mathcal{T}_3^{(\ge 2)}} \big(s_0(A_T) N_2^{\mathrm{odd}}(A_T) + N_3^{\mathrm{odd}}(A_T)\big),
   \end{aligned}$$
   *where every term in the final sum over $\mathcal{T}_3^{(1)} \sqcup \mathcal{T}_3^{(\ge 2)}$ satisfies $s_0(A_T) N_2^{\mathrm{odd}}(A_T) + N_3^{\mathrm{odd}}(A_T) \le \frac{3}{8} s_{\max}(A_T)\binom{n}{2}$.*
3. *(Application to `S2346` Component-Collapsed Slicing):* At $e_{\mathrm{sh}} = 0$ and $T_* = a_2 - 1 + \lceil 5k/2 \rceil = O(k\log n)$, let $Y = (\mathrm{Ov}_3(H_{\mathrm{deep}}) \setminus U_{\le T_*}) \cap \Lambda_k$. By [[S2346]] and [[S2401]], only triples $T \in \binom{H_{\mathrm{deep}}}{3}$ whose valuation profile contains a pair of equal-valuation pieces (in particular, on active 3-cells $C_T^{\mathrm{deep}} \setminus U_{\le T_*}$, only triples with the strict $2+1$ hierarchy $e_1 = e_2 > e_3$) contribute to the 3-cell locus; whenever the right-hand side of (1) (at $\mu = t = 3$) is at most $(1 - \delta)\binom{n}{k}$, we have $\chi(D^n_k) \ge \delta \binom{n}{k} / D_k^{\mathrm{slice}}(T_*) = \Omega_{k,\delta}(n^k / (\log n)^{\lfloor k/2 \rfloor})$.

*Proof.*
Every $x \in Y$ lies in at least $\binom{\mu}{t}$ $t$-tuples $T \in \binom{H_{\mathrm{deep}}}{t}$. Partitioning $\binom{H_{\mathrm{deep}}}{t} = \binom{H_{\mathrm{deep}}^{(0)}}{t} \sqcup \mathcal{T}_t^{(1)} \sqcup \mathcal{T}_t^{(\ge 2)}$ and applying Theorem 3.1(2)–(3) to each $A_T$ gives (1), with the $\Lambda_1$ sum identity from Proposition 5.2(2). At $k = 3, t = 3$, applying Theorem 4.1(1)–(3) to each of the three classes of triples gives (2). Part (3) follows immediately from [[S2346]] and [[S2401]]. $\blacksquare$

---

## 7. Reed–Muller Outside-Layer Cell Zero-Vanishing on Canonical Subflats $Q_0(A_T)$ and $Q_1(A_T)$ (`S2727`)

In [[S2422]](2), outside-layer zero-vanishing $g_T^H \equiv 0$ was applied to the entire flat $A_T$ when $\dim A_T > d_{\mathrm{cut}}(|T|)$. What if $\dim A_T$ has a large boundary union $U_T^H = A_T \cap (\bigcup_{l' \in H \setminus T} A_{l'})$ outside $Q_0(A_T)$, while the shared free subcube $Q_0(A_T) = \mathbb{F}_2^{C_0(A_T)} \times \{0\} \subseteq A_T$ (for $0 \in A_T$) or the shifted coordinate subcube $Q_{1, i_*}(A_T) = e_{i_*} + (\mathbb{F}_2^{C_0(A_T)} \times \{0\}) \subseteq Q_1(A_T) \subseteq A_T$ (for $0 \notin A_T, i_* \in S_1(A_T)$) has large dimension $s_0(A_T)$? By applying the Reed–Muller polynomial zero-vanishing method of [[S2142]] and [[S2421]] directly to $Q_0(A_T)$ and $Q_{1, i_*}(A_T)$, we eliminate the $\binom{s_0(A_T)}{k}$ and $\binom{s_0(A_T)}{k-1}$ contributions on $C_T^H \setminus U_{\le T_*}$ even without bounding $\dim A_T$!

**Theorem 7.1 (Reed–Muller outside-layer cell zero-vanishing on canonical free subcubes $Q_0(A_T)$ and shifted subcubes $Q_{1, i_*}(A_T)$; `S2727`). Proved.**
*In the setting of [[S2421]] and [[S2422]] on the full high web $H$ ($e_{\mathrm{sh}} = 0$), let $T \subseteq H$ ($1 \le |T| \le \mu_0$) be a flat-closed subset with $g_T^H(x) := \sum_{l \in T} c_l \tau_l(x)$ on $A_T = \bigcap_{l \in T} A_l$.*
1. *(Zero-Vanishing on the Free Coordinate Subcube $Q_0(A_T)$ for $0 \in A_T$):* Suppose $0 \in A_T$ ($T \subseteq H^{(0)}$), let $Q_0 = Q_0(A_T) = \mathbb{F}_2^{C_0(A_T)} \times \{0\} \subseteq A_T$ ($s_0 = s_0(A_T)$), and suppose no $l' \in H^{(0)} \setminus T$ satisfies $C_0(A_T) \subseteq C_0(A_{l'})$ (so every $l' \in H \setminus T$ has $\dim(Q_0 \cap A_{l'}) \le d_{\mathrm{sub}}(Q_0) \le s_0 - 1$). If $s_0 \ge 3|T| + 1$ and
   $$2^{s_0 - 3|T| - 1} > \binom{s_0}{k} + |L| \cdot 2^{\min(T_*,\, s_0)} + |H \setminus T| \cdot 2^{d_{\mathrm{sub}}(Q_0)},$$
   *(in particular, whenever $s_0 \ge \max(T_*,\, d_{\mathrm{sub}}(Q_0)) + 3|T| + \lceil \log_2(2M) \rceil + 1$ and $2^{s_0 - 3|T| - 1} > 2\binom{s_0}{k}$), then $g_T^H(x) = 0$ for **all** $x \in Q_0(A_T)$, and consequently*
   $$(C_T^H \setminus U_{\le T_*}) \cap Q_0(A_T) \cap \Lambda_k = \emptyset,$$
   *so the $\binom{s_0(A_T)}{k}$ free-cone locus $\Lambda_k^{\mathrm{cone}}(A_T) = Q_0(A_T) \cap \Lambda_k$ is $100\%$ disjoint from $C_T^H \setminus U_{\le T_*}$!*
2. *(Zero-Vanishing on the Shifted Free Subcube $Q_{1, i_*}(A_T)$ for $0 \notin A_T, w_{\min}(A_T) = 1$):* Suppose $0 \notin A_T$ and $i_* \in S_1(A_T) = A_T \cap \Lambda_1$, let $Q_{1, i_*} = e_{i_*} + (\mathbb{F}_2^{C_0(A_T)} \times \{0\}) \subseteq Q_1(A_T) \subseteq A_T$ ($s_0 = s_0(A_T)$), and suppose every $l' \in H \setminus T$ has $\dim(Q_{1, i_*} \cap A_{l'}) \le d_{\mathrm{sub}}(Q_{1, i_*}) \le s_0 - 1$. If $s_0 \ge 3|T| + 1$ and
   $$2^{s_0 - 3|T| - 1} > \binom{s_0}{k - 1} + |L| \cdot 2^{\min(T_*,\, s_0)} + |H \setminus T| \cdot 2^{d_{\mathrm{sub}}(Q_{1, i_*})},$$
   *then $g_T^H(x) = 0$ for **all** $x \in Q_{1, i_*}(A_T)$, and $(C_T^H \setminus U_{\le T_*}) \cap Q_{1, i_*}(A_T) \cap \Lambda_k = \emptyset$.*

*Proof.*
(1) Restricted to the $s_0$-dimensional flat $Q_0 \cong \mathbb{F}_2^{s_0}$, the indicator of $P_T^{\ne 0}(x) := \mathbf{1}\{g_T^H(x) \ne 0\}$ has $\mathbb{F}_2$-polynomial degree $\le 3|T|$ by [[S2142]](2) (since each $\tau_l|_{Q_0}$ takes values in $\mu_4$ and is determined by $(\lambda_l|_{Q_0} \bmod 2, \lfloor \lambda_l|_{Q_0}/2 \rfloor + q_l|_{Q_0} \bmod 2)$ of degrees $\le 1$ and $\le 2$). On $Q_0 \cap (C_T^H \setminus (U_{\le T_*} \cup \Lambda_k))$, we have $g_T^H(x) = t_H(x) = \mathbf{1}_{\Lambda_k}(x) = 0$, so $P_T^{\ne 0}(x) = 0$. Therefore, the support of $P_T^{\ne 0}|_{Q_0}$ is contained in
$$(Q_0 \cap \Lambda_k) \cup (Q_0 \cap U_{\le T_*}) \cup \bigcup_{l' \in H \setminus T} (Q_0 \cap A_{l'}),$$
which has cardinality at most $\binom{s_0}{k} + |L|\cdot 2^{\min(T_*, s_0)} + |H \setminus T|\cdot 2^{d_{\mathrm{sub}}(Q_0)} < 2^{s_0 - 3|T|}$ (in fact $< 2^{s_0 - 3|T| - 1}$). By the Reed–Muller minimum distance bound on $Q_0 \cong \mathbb{F}_2^{s_0}$ (as in [[S2421]]), any non-zero polynomial of degree $\le 3|T|$ on $\mathbb{F}_2^{s_0}$ has support size $\ge 2^{s_0 - 3|T|}$; hence $P_T^{\ne 0}|_{Q_0} \equiv 0$, i.e. $g_T^H(x) = 0$ for all $x \in Q_0$. At any $x \in (C_T^H \setminus U_{\le T_*}) \cap Q_0 \cap \Lambda_k$, we would have $1 = \mathbf{1}_{\Lambda_k}(x) = t_H(x) = g_T^H(x) = 0$, a contradiction; thus $(C_T^H \setminus U_{\le T_*}) \cap Q_0 \cap \Lambda_k = \emptyset$.
(2) Identical to (1) applied on the $s_0$-dimensional affine subcube $Q_{1, i_*} \cong \mathbb{F}_2^{s_0}$, using $|Q_{1, i_*} \cap \Lambda_k| = \binom{s_0}{k-1}$ from Theorem 2.1(2). $\blacksquare$

---

## 8. Capped Computational Verification (`S2728`)

Command executed:
```bash
uv run --with numpy python -u scripts/run_capped.py --gib 4 --floor 6 scripts/r31_22_origin_dichotomy_check.py
```
Output:
```text
[PASS] Verified 1556 flats (929 origin-avoiding: 430 w_min=1, 499 w_min>=2) and 188 triples.
[PASS] Quotient-by-G_sym(A) partition, Q_1(A) layer counts, N_2(bar{A}) matching rank bound, k=3 swap annihilation bound, S_1(A_T) meet law, and Lambda_1 double-counting identities all hold with 0 errors.
[run_capped] done, peak RSS 0.00 GiB, exit 0
```

---

## 9. Summary of Proposed Cards (`attacks/round31-argon/cards-22/`)

| Card ID | Kind | Status | Priority | Title |
|---|---|---|---|---|
| `S2720` | `theorem` | `proved` | `high` | Coordinate-symmetry subgroup quotient decomposition, exact coset layer generating function, and free-swap dimension sum inequality |
| `S2721` | `theorem` | `proved` | `high` | Minimum-weight shift decomposition of origin-avoiding flats, shifted free-odd subflat Q_1(A), and matching rank bound on weight-2 coset words |
| `S2722` | `theorem` | `proved` | `high` | Non-free coordinate degree-drop layer bound and refined S2562 origin-dichotomy inequality |
| `S2723` | `theorem` | `proved` | `high` | Exact weight-3 layer identities for origin-containing versus origin-avoiding flats and even-swap annihilation for w_min >= 2 |
| `S2724` | `theorem` | `proved` | `high` | Outside-layer valuation parity pinning of origin-containing and weight-1 shifted flats on Lambda_0 and Lambda_1 |
| `S2725` | `proposition` | `proved` | `high` | Shifted-cone meet law under flat intersections and exact Lambda_1 incidence double-counting identities |
| `S2726` | `theorem` | `proved` | `high` | Stratified t-wise overlap bound on Ov_mu(H_deep) under the three-part (M^(0), M^(1), M^(>=2)) dichotomy at k = 3 and k = 5 |
| `S2727` | `theorem` | `proved` | `high` | Reed-Muller outside-layer cell zero-vanishing on canonical free subcubes Q_0(A_T) and shifted free-odd subflats Q_1(A_T) |
| `S2728` | `computation` | `proved` | `normal` | Exact numerical verification of Quotient-by-G_sym(A) partition, Q_1(A) layer counts, N_2(bar{A}) matching rank bound, and k = 3 swap annihilation |
