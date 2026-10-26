# Round 31 (Branch `argon`, Wave 2) — Agent 23: Lower-Weight Outside-Layer Shell Pinning ($\Lambda_0, \Lambda_1, \Lambda_2$) of Free Coordinate Cones $C_0(A_T)$ for High Flats Meeting $\Lambda_3$ and $\Lambda_5$

**Status:** DONE (2026-10-22). All $\mathbb{Z}_4$-quadratic lower-shell reconstruction identities, origin-free $k=5$ constant-phase propagation laws, 3-term quadratic-phase vanishing classifications, degree-$\le 2$ polynomial cut-out theorems, free-cone collapse vs. lower-shell incidence bounds, and weight-1/weight-2 free-cone Kraft laws are **Proved** and computationally verified via `scripts/r31_23_lower_shells_check.py` (capped at 4 GiB, peak RSS 0.00 GiB). Proposed cards `S2740`–`S2746` are in `attacks/round31-argon/cards-23/`.

---

## 0. Executive Summary of Main Results

By Agent 14's Decoupled Free-Subcube and Swap-Class Layer Bound (`S2562`), for any affine flat $A \subseteq \mathbb{F}_2^n$ of dimension $d$, the layer intersection $A \cap \Lambda_k$ ($k \ge 2$) splits into the **free-cone locus** $\Lambda_k^{\mathrm{cone}}(A) := \{x = \mathbf{1}_S \in A \cap \Lambda_k : Q_S \subseteq A\}$ (where $Q_S = \{y \in \mathbb{F}_2^n : \mathrm{supp}(y) \subseteq S\} \cong \mathbb{F}_2^k$ is the downward coordinate $k$-subcube) and the **remainder locus** $\Lambda_k^{\mathrm{rest}}(A) := (A \cap \Lambda_k) \setminus \Lambda_k^{\mathrm{cone}}(A)$, satisfying
$$|\Lambda_k^{\mathrm{cone}}(A)| = \binom{s_0(A)}{k} \mathbf{1}_{0 \in A}, \qquad |\Lambda_k^{\mathrm{rest}}(A)| \le \left(1 + \left(\frac{k-1}{2} + \frac{1}{k}\right) s_{\max}(A)\right) D_{k-1}(d).$$
Whenever $0 \in A$, $A$ contains the entire $s_0(A)$-dimensional coordinate subcube $\mathcal{Q}_0(A) := \mathbb{F}_2^{C_0(A)} \times \{0\} \subseteq A$, whose lower Hamming shells $\mathcal{Q}_0(A) \cap \Lambda_w$ ($0 \le w \le k-1$) lie **100% in the outside-layer complement $A \setminus \Lambda_k$** where $\mathbf{1}_{\Lambda_k} = 0$.

In this report, we analyze the exact algebraic and combinatorial pinning imposed on $\mathcal{Q}_0(A_T)$ and on downward $k$-subcubes $Q_S \subseteq \mathcal{Q}_0(A_T)$ by the lower-weight outside-layer shells $\Lambda_0, \Lambda_1, \Lambda_2$ (and $\Lambda_3, \Lambda_4$ at $k=5$):

1. **Exact $\mathbb{Z}_4$-Quadratic Phase Reconstruction from $\Lambda_0 \cup \Lambda_1 \cup \Lambda_2$ and Origin-Free Constant Propagation at $k=5$ (§1, Lemma 1.1, `S2740`).**
   For any $\mathbb{Z}_4$-quadratic phase $\tau(x) = i^{q(x)}$ on $\mathcal{Q}_0(A) = \mathbb{F}_2^{C_0(A)} \times \{0\}$ and any $m$-subset $S = \{i_1, \dots, i_m\} \subseteq C_0(A)$ ($m \ge 3$), the third finite difference of $q$ vanishes modulo $4$ ($\Delta^3 q \equiv 0 \pmod 4$), so $q(\mathbf{1}_S)$ is **100% uniquely determined by the values of $q$ on $Q_S^{\le 2} := Q_S \cap (\Lambda_0 \cup \Lambda_1 \cup \Lambda_2)$**:
   $$q(\mathbf{1}_S) \equiv \binom{m-1}{2} q(0) - (m-2) \sum_{r=1}^m q(e_{i_r}) + \sum_{1 \le r < s \le m} q(e_{i_r} + e_{i_s}) \pmod 4.$$
   - **At $k = 3$:** $q(e_{i_1} + e_{i_2} + e_{i_3}) \equiv q(0) - \sum_{r=1}^3 q(e_{i_r}) + \sum_{1 \le r < s \le 3} q(e_{i_r} + e_{i_s}) \pmod 4$ is uniquely determined by the $7$ outside-layer vertices $Q_S \setminus \{\mathbf{1}_S\} = Q_S^{\le 2} \subseteq \Lambda_0 \cup \Lambda_1 \cup \Lambda_2$.
   - **At $k = 5$:** We obtain BOTH the $\Lambda_0 \cup \Lambda_1 \cup \Lambda_2$ reconstruction $q(\mathbf{1}_S) \equiv 2 q(0) + \sum_{r=1}^5 q(e_{i_r}) + \sum_{1 \le r < s \le 5} q(e_{i_r} + e_{i_s}) \pmod 4$ (where $q(0)$ enters only through its $\mathbb{F}_2$-linear parity $2q(0) \pmod 4$) AND the **origin-free $\Lambda_1 \cup \Lambda_2 \cup \Lambda_3$ reconstruction**
     $$q(\mathbf{1}_S) \equiv -\sum_{r=1}^5 q(e_{i_r}) + 2 \sum_{1 \le r < s \le 5} q(e_{i_r} + e_{i_s}) - \sum_{1 \le r < s < t \le 5} q(e_{i_r} + e_{i_s} + e_{i_t}) \pmod 4.$$
   - **Origin-Free $\Lambda_1 \cup \Lambda_2$ Constant Propagation at $k = 5$ (and all $k \equiv 1, 2 \pmod 4$):** Whenever a $\mathbb{Z}_4$-quadratic form $q : Q_S \to \mathbb{Z}_4$ ($|S| = 5$) is constant equal to $q_0 \in \mathbb{Z}_4$ on just the $5 + 10 = 15$ weight-1 and weight-2 points $Q_S \cap (\Lambda_1 \cup \Lambda_2)$, it **automatically satisfies $q(\mathbf{1}_S) = q_0$ at the weight-5 top vertex even if $q(0) \ne q_0$**!

2. **Exact Classification of 3-Term $\mathbb{Z}_4$-Quadratic Phase Vanishings and Lower-Shell Pinning on $Q_S^{\le 2}$ (§2, Theorem 2.1, `S2741`).**
   We classify all solutions in $\mu_4^m$ to $\sum_{j=1}^m c_j \zeta_j = 0$ for $m \in \{1, 2, 3\}$ ($c_j \in \mathbb{C}^\times$), proving that the solution set $\mathcal{Z} \subseteq \mu_4^{m-1}$ for the phase ratios $(\zeta_j/\zeta_m)_{j < m}$ has size $|\mathcal{Z}| \le 2$, with $|\mathcal{Z}| = 2$ occurring only at the $\delta = 1$ ratio $c_2 = -\bar{\zeta}_{12} c_1, c_3 = -(1 - s_0 i)\bar{\zeta}_{13} c_1$ ($s_0 \in \{\pm 1\}$). Using this classification, we prove that for **any** $m \in \{1, 2, 3\}$ and any $\mathbb{Z}_4$-quadratic phases $\tau_1, \dots, \tau_m$ on $Q_S \cong \mathbb{F}_2^k$ ($k \ge 3$):
   - If $g(y) = \sum_{j=1}^m c_j \tau_j(y)$ vanishes on $Q_S^{\le 2} = Q_S \cap (\Lambda_0 \cup \Lambda_1 \cup \Lambda_2)$, then **$g(y) = 0$ identically on all of $Q_S$** (in particular, $g(\mathbf{1}_S) = 0$)!
   - Even stronger, at **$k = 5$**, if $g(y) = \sum_{j=1}^m c_j \tau_j(y)$ ($m \in \{1, 2, 3\}$) vanishes on just the $15$ weight-1 and weight-2 vertices $Q_S^{(1,2)} := Q_S \cap (\Lambda_1 \cup \Lambda_2)$ (with **no** hypothesis at $y = 0$), then **$g(\mathbf{1}_S) = 0$**!

3. **Degree-$\le 2$ Polynomial Cut-Out and Free-Cone Collapse vs. Lower-Shell Incidence Bound for 1-, 2-, and 3-Cells (§3, Theorem 3.1, `S2742`).**
   For any cell $T \subseteq H$ with $|T| \in \{1, 2, 3\}$ and $0 \in A_T$, the zero locus $Z_T := \{y \in \mathcal{Q}_0(A_T) : g_T^H(y) = 0\}$ on the free-cone subcube $\mathcal{Q}_0(A_T) \cong \mathbb{F}_2^{s_0(A_T)}$ is the common zero locus of $r \le |T|$ $\mathbb{F}_2$-polynomials $P_{T,1}, \dots, P_{T,r} : \mathcal{Q}_0(A_T) \to \mathbb{F}_2$ of **degree at most $2$** (sharpening the degree $3|T| \le 9$ bound of `S2142` to $\deg_{\mathbb{F}_2} \le 2$). Consequently:
   - Let $W_w^{\mathrm{ext}}(A_T) := \big|(\mathcal{Q}_0(A_T) \cap \Lambda_w) \cap \big(U_{\le T_*} \cup \bigcup_{l' \in H \setminus T} A_{l'}\big)\big|$ be the number of weight-$w$ free-cone points covered by external flats.
   - **At $k = 5$ (unconditionally, even if $0 \in U_{\le T_*} \cup \bigcup_{l' \notin T} A_{l'}$):**
     $$\big|(C_T^H \setminus U_{\le T_*}) \cap \Lambda_5^{\mathrm{cone}}(A_T)\big| \le W_1^{\mathrm{ext}}(A_T) \binom{s_0(A_T) - 1}{4} + W_2^{\mathrm{ext}}(A_T) \binom{s_0(A_T) - 2}{3}.$$
   - **At $k = 3$ (whenever $0 \in C_T^H \setminus U_{\le T_*}$, or using $W_1^{\mathrm{ext}}, W_2^{\mathrm{ext}}$ after shifting the base point):**
     $$\big|(C_T^H \setminus U_{\le T_*}) \cap \Lambda_3^{\mathrm{cone}}(A_T)\big| \le W_1^{\mathrm{ext}}(A_T) \binom{s_0(A_T) - 1}{2} + W_2^{\mathrm{ext}}(A_T) \big(s_0(A_T) - 2\big).$$
   In particular, if $W_1^{\mathrm{ext}}(A_T) = W_2^{\mathrm{ext}}(A_T) = 0$ (and $0 \in C_T^H \setminus U_{\le T_*}$ at $k = 3$), then **$(C_T^H \setminus U_{\le T_*}) \cap \Lambda_k^{\mathrm{cone}}(A_T) = \emptyset$**, completely eliminating the $\binom{s_0(A_T)}{k}$ free-cone term on $C_T^H \setminus U_{\le T_*}$!

4. **Weight-1 & Weight-2 Free-Cone Shell Pinning, Subcube Kraft Law, and Deep 2-Cell / 3-Cell Protrusion Dichotomy (§4–§5, Theorems 4.1, 5.1 & Proposition 5.2, `S2743`–`S2745`).**
   Because $A_l \cap \Lambda_1 = \{e_i : i \in C_0(A_l)\}$ for $0 \in A_l$ and $|A_l \cap \Lambda_1| \le s_{\max}(A_l)$ for $0 \notin A_l$, covering weight-1 points of $\mathcal{Q}_0(A_T) \cap \Lambda_1$ by external flats $A_{l'}$ ($0 \in A_{l'}$) directly transfers free coordinates into the deeper intersection cone $C_0(A_{T \cup \{l'\}}) = C_0(A_T) \cap C_0(A_{l'})$. On any odd-leader cell $T \subseteq H_{\mathrm{deep}}$ (`S2400`) or any non-constant deep 2-cell/3-cell on $\mathcal{Q}_0(A_T)$, the non-vanishing locus has density $\ge 1/4$ on $\mathcal{Q}_0(A_T)$, enforcing the **Free-Cone Subcube Kraft Sum Rule** $\sum_{l' \in H_{\mathrm{deep}} \setminus T} 2^{-\operatorname{codim}_{\mathcal{Q}_0(A_T)}(\mathcal{Q}_0(A_T) \cap A_{l'})} \ge \frac{1}{4} - |L| 2^{T_* - s_0(A_T)}$ and forcing a deeper intersection flat $A_{T \cup \{l'\}}$ with $\operatorname{codim}_{\mathcal{Q}_0(A_T)}(\mathcal{Q}_0(A_T) \cap A_{l'}) \le \lceil \log_2 M \rceil + 3$.

---

## 1. Exact $\mathbb{Z}_4$-Quadratic Phase Reconstruction from Lower Hamming Shells (`S2740`)

Let $A \subseteq \mathbb{F}_2^n$ be an affine flat with $0 \in A$ and free coordinate cone $C_0(A) = \{i \in [n] : e_i \in \mathrm{dir}(A)\}$ of size $s_0(A) = |C_0(A)|$. By `S2560(1)` and `S2568(1)`, $A$ contains the $s_0(A)$-dimensional coordinate subcube
$$\mathcal{Q}_0(A) := \mathbb{F}_2^{C_0(A)} \times \{0\}_{[n] \setminus C_0(A)} \subseteq A.$$
For any stabilizer state $\phi_l = \tau_l \mathbf{1}_{A_l}$ with $0 \in A_l$, the restriction of $\tau_l$ to $\mathcal{Q}_0(A_l)$ has the form $\tau_l(x) = i^{q_l(x)}$, where $q_l : \mathcal{Q}_0(A_l) \to \mathbb{Z}_4$ is a $\mathbb{Z}_4$-quadratic form:
$$q_l\left(\sum_{i \in C_0(A_l)} x_i e_i\right) \equiv c_0 + \sum_{i \in C_0(A_l)} a_i x_i + 2 \sum_{\{i, j\} \in \binom{C_0(A_l)}{2}} b_{ij} x_i x_j \pmod 4 \qquad (c_0, a_i \in \mathbb{Z}_4,\ b_{ij} \in \{0, 1\}).$$

**Lemma 1.1 (Exact $\mathbb{Z}_4$-quadratic phase reconstruction from lower shells and origin-free propagation at $k=5$; `S2740`). Proved.**
*Let $q : \mathbb{F}_2^m \to \mathbb{Z}_4$ ($m \ge 3$) be any $\mathbb{Z}_4$-quadratic form $q(x) = c_0 + \sum_{r=1}^m a_r x_r + 2 \sum_{1 \le r < s \le m} b_{rs} x_r x_s \pmod 4$, let $\tau(x) := i^{q(x)} \in \mu_4$, and for $0 \le w \le m$ let $S_w(q) := \sum_{y \in \Lambda_w(\mathbb{F}_2^m)} q(y) \pmod 4$. Then:*
1. *(Universal Reconstruction from $\Lambda_0 \cup \Lambda_1 \cup \Lambda_2$):* Because the third finite difference of $q$ vanishes identically modulo $4$, the value of $q$ at the top vertex $\mathbf{1}_m = e_1 + \dots + e_m \in \Lambda_m$ is uniquely determined by the values of $q$ on $\Lambda_0 \cup \Lambda_1 \cup \Lambda_2$:
   $$q(\mathbf{1}_m) \equiv \binom{m-1}{2} q(0) - (m - 2) \sum_{r=1}^m q(e_r) + \sum_{1 \le r < s \le m} q(e_r + e_s) \pmod 4,$$
   $$\tau(\mathbf{1}_m) = \tau(0)^{\binom{m-1}{2}} \left(\prod_{r=1}^m \tau(e_r)\right)^{-(m-2)} \prod_{1 \le r < s \le m} \tau(e_r + e_s).$$
   In particular, at $m = 3$:
   $$q(e_1 + e_2 + e_3) \equiv q(0) - \big(q(e_1) + q(e_2) + q(e_3)\big) + \big(q(e_1+e_2) + q(e_1+e_3) + q(e_2+e_3)\big) \pmod 4.$$
2. *(Exact Reconstructions at $m = 5$ Including Origin-Free Identities):* At $m = 5$, $\binom{4}{2} = 6 \equiv 2 \pmod 4$ and $-(5-2) = -3 \equiv 1 \pmod 4$, so:
   - *(From $\Lambda_0 \cup \Lambda_1 \cup \Lambda_2$):* $q(\mathbf{1}_5) \equiv 2 q(0) + S_1(q) + S_2(q) \pmod 4$, where $2q(0) \pmod 4$ depends only on the $\mathbb{F}_2$-linear parity $q(0) \bmod 2$;
   - *(Origin-Free from $\Lambda_1 \cup \Lambda_2 \cup \Lambda_3$):* $q(\mathbf{1}_5) \equiv -S_1(q) + 2 S_2(q) - S_3(q) \pmod 4$;
   - *(Origin-Free from $\Lambda_1 \cup \Lambda_2 \cup \Lambda_4$):* $q(\mathbf{1}_5) \equiv S_1(q) - S_2(q) + 2 S_4(q) \pmod 4$.
3. *(Origin-Free Constant-Phase Propagation on $\Lambda_1 \cup \Lambda_2$ for $m = 5$ and all $m \equiv 1, 2 \pmod 4$):* Suppose $m \equiv 1 \text{ or } 2 \pmod 4$ (in particular $m = 5$), and suppose $q$ is constant equal to $q_0 \in \mathbb{Z}_4$ on $\Lambda_1(\mathbb{F}_2^m) \cup \Lambda_2(\mathbb{F}_2^m)$ (i.e., $q(e_r) = q_0$ for all $1 \le r \le m$ and $q(e_r + e_s) = q_0$ for all $1 \le r < s \le m$, with **no** assumption on $q(0)$). Then
   $$q(\mathbf{1}_m) = q_0 \qquad \text{and} \qquad \tau(\mathbf{1}_m) = i^{q_0}.$$

*Proof.*
(1) Since $q(e_r) - q(0) \equiv a_r \pmod 4$ and $q(e_r + e_s) - q(e_r) - q(e_s) + q(0) \equiv 2 b_{rs} \pmod 4$, substituting into $q(\mathbf{1}_m) \equiv q(0) + \sum_{r=1}^m a_r + \sum_{1 \le r < s \le m} 2 b_{rs} \pmod 4$ gives
$$q(\mathbf{1}_m) \equiv \left(1 - m + \binom{m}{2}\right) q(0) + (1 - (m - 1)) \sum_{r=1}^m q(e_r) + \sum_{1 \le r < s \le m} q(e_r + e_s) \pmod 4.$$
Since $1 - m + \binom{m}{2} = \binom{m-1}{2}$ and $1 - (m-1) = -(m-2)$, (1) follows.

(2) At $m = 5$, for each $0 \le w \le 5$, summing $q(y) = c_0 + \sum_{r=1}^5 a_r y_r + 2 \sum_{r < s} b_{rs} y_r y_s$ over $y \in \Lambda_w(\mathbb{F}_2^5)$ gives
$$S_w(q) \equiv \binom{5}{w} c_0 + \binom{4}{w-1} \sum_{r=1}^5 a_r + \binom{3}{w-2} \sum_{1 \le r < s \le 5} 2 b_{rs} \pmod 4.$$
Thus modulo $4$:
- $S_1(q) \equiv 5 c_0 + \sum_r a_r \equiv c_0 + \sum_r a_r$,
- $S_2(q) \equiv 10 c_0 + 4 \sum_r a_r + \sum_{r<s} 2 b_{rs} \equiv 2 c_0 + \sum_{r<s} 2 b_{rs}$,
- $S_3(q) \equiv 10 c_0 + 6 \sum_r a_r + 3 \sum_{r<s} 2 b_{rs} \equiv 2 c_0 + 2 \sum_r a_r + \sum_{r<s} 2 b_{rs}$,
- $S_4(q) \equiv 5 c_0 + 4 \sum_r a_r + 3 \sum_{r<s} 2 b_{rs} \equiv c_0 + \sum_{r<s} 2 b_{rs}$.
Hence $-S_1(q) + 2 S_2(q) - S_3(q) \equiv (-1 + 4 - 2) c_0 + (-1 - 2) \sum_r a_r + (0 + 2 - 1)\sum_{r<s} 2 b_{rs} \equiv c_0 + \sum_r a_r + \sum_{r<s} 2 b_{rs} = q(\mathbf{1}_5) \pmod 4$, and $S_1(q) - S_2(q) + 2 S_4(q) \equiv (1 - 2 + 2)c_0 + \sum_r a_r - \sum_{r<s} 2b_{rs} \equiv q(\mathbf{1}_5) \pmod 4$ since $-2 b_{rs} \equiv 2 b_{rs} \pmod 4$.

(3) Suppose $q(e_r) \equiv q_0 \pmod 4$ for all $1 \le r \le m$ and $q(e_r + e_s) \equiv q_0 \pmod 4$ for all $1 \le r < s \le m$. From $q(e_r) = c_0 + a_r \equiv q_0 \pmod 4$, we have $a_r \equiv q_0 - c_0 =: \alpha \pmod 4$ for all $r$. From $q(e_r + e_s) = c_0 + 2\alpha + 2 b_{rs} \equiv q_0 = c_0 + \alpha \pmod 4$, we have $2 b_{rs} \equiv -\alpha \pmod 4$. Since $2 b_{rs} \in \{0, 2\} \pmod 4$, this forces $\alpha \in \{0, 2\} \pmod 4$, so $2\alpha \equiv 0 \pmod 4$ and $-\alpha \equiv \alpha \pmod 4$. Therefore,
$$q(\mathbf{1}_m) \equiv c_0 + m \alpha + \binom{m}{2} (-\alpha) \equiv c_0 + \left(m + \binom{m}{2}\right) \alpha \pmod 4.$$
When $m \equiv 1 \text{ or } 2 \pmod 4$, $m + \binom{m}{2} = \binom{m+1}{2}$ is odd, so $\binom{m+1}{2} \alpha \equiv \alpha \pmod 4$ (as $2\alpha \equiv 0 \pmod 4$), giving $q(\mathbf{1}_m) \equiv c_0 + \alpha = q_0 \pmod 4$. $\blacksquare$

---

## 2. Exact Classification of 3-Term $\mathbb{Z}_4$-Quadratic Phase Vanishings and Lower-Shell Pinning on $Q_S^{\le 2}$ (`S2741`)

On any downward coordinate $k$-subcube $Q_S = \{y \in \mathbb{F}_2^n : \mathrm{supp}(y) \subseteq S\} \cong \mathbb{F}_2^k$ ($S \in \binom{[n]}{k}$), all $2^k - 1$ non-top vertices $y \in Q_S \setminus \{\mathbf{1}_S\}$ have $|y| \le k - 1$ and hence lie in the outside-layer region $\mathbb{F}_2^n \setminus \Lambda_k$ where $\mathbf{1}_{\Lambda_k}(y) = 0$. What happens when a 1-, 2-, or 3-term sum of $\mathbb{Z}_4$-quadratic phases vanishes on the lowest outside-layer shells $Q_S^{\le 2} := Q_S \cap (\Lambda_0 \cup \Lambda_1 \cup \Lambda_2)$ (or at $k=5$, on $Q_S^{(1,2)} := Q_S \cap (\Lambda_1 \cup \Lambda_2)$)?

**Theorem 2.1 (Classification of 3-term $\mathbb{Z}_4$-quadratic phase vanishings and lower-shell pinning on $Q_S$; `S2741`). Proved.**
*Let $m \in \{1, 2, 3\}$ and let $c_1, \dots, c_m \in \mathbb{C}^\times$ be non-zero complex coefficients.*
1. *(Exact Classification of $\mu_4$ Solutions to $\sum_{j=1}^m c_j \zeta_j = 0$):* Define the projective phase-ratio zero set
   $$\mathcal{Z}(c_1, \dots, c_m) := \big\{(\omega_{1m}, \dots, \omega_{m-1, m}) \in \mu_4^{m-1} : c_1 \omega_{1m} + \dots + c_{m-1}\omega_{m-1, m} + c_m = 0\big\}.$$
   - For $m = 1$: $\mathcal{Z}(c_1) = \emptyset$.
   - For $m = 2$: $|\mathcal{Z}(c_1, c_2)| \le 1$, with equality $\mathcal{Z}(c_1, c_2) = \{\zeta_{12}\}$ if and only if $c_1 = -\bar{\zeta}_{12} c_2$ ($\zeta_{12} \in \mu_4$).
   - For $m = 3$: $|\mathcal{Z}(c_1, c_2, c_3)| \in \{0, 1, 2\}$. Specifically:
     - **Case 1 ($|\mathcal{Z}| = 1$):** $\mathcal{Z}(c_1, c_2, c_3) = \{(\zeta_{13}, \zeta_{23})\}$ is a singleton, so $c_1 \zeta_1 + c_2 \zeta_2 + c_3 \zeta_3 = 0 \iff (\zeta_1/\zeta_3 = \zeta_{13} \text{ and } \zeta_2/\zeta_3 = \zeta_{23})$.
     - **Case 2 ($|\mathcal{Z}| = 2$):** $|\mathcal{Z}(c_1, c_2, c_3)| = 2$ if and only if, up to permuting $\{1, 2, 3\}$, there exist $\zeta_{12}, \zeta_{13} \in \mu_4$ and $s_0 \in \{\pm 1\}$ such that
       $$c_2 = -\bar{\zeta}_{12} c_1 \qquad \text{and} \qquad c_3 = -(1 - s_0 i)\bar{\zeta}_{13} c_1.$$
       In this case, $c_1 \zeta_1 + c_2 \zeta_2 + c_3 \zeta_3 = 0$ holds if and only if there exists a bit $s \in \{0, 1\}$ such that
       $$\bar{\zeta}_{12}(\bar{\zeta}_1 \zeta_2) = s_0 (-1)^s i = i^{s_0 + 2s} \qquad \text{and} \qquad \bar{\zeta}_{13}(\bar{\zeta}_1 \zeta_3) = i^{s_0 s}.$$
2. *(Exact Lower-Shell Pinning on $Q_S^{\le 2}$ for all $k \ge 3$):* Let $k \ge 3$, let $Q_S \cong \mathbb{F}_2^k$ be a $k$-dimensional coordinate subcube, and let $g(y) = \sum_{j=1}^m c_j \tau_j(y)$ ($m \in \{1, 2, 3\}$, $c_j \in \mathbb{C}$) be a linear combination of $\mathbb{Z}_4$-quadratic phases $\tau_j(y) = i^{q_j(y)}$ on $Q_S$. If $g(y) = 0$ for all $y \in Q_S^{\le 2} = Q_S \cap (\Lambda_0 \cup \Lambda_1 \cup \Lambda_2)$, then
   $$g(y) = 0 \quad \text{for ALL } y \in Q_S \qquad (\text{in particular, } g(\mathbf{1}_S) = 0).$$
3. *(Origin-Free $\Lambda_1 \cup \Lambda_2$ Pinning at $k = 5$ and all $k \equiv 1, 2 \pmod 4$):* If $k \equiv 1 \text{ or } 2 \pmod 4$ (in particular, at $k = 5$), and $g(y) = \sum_{j=1}^m c_j \tau_j(y)$ ($m \in \{1, 2, 3\}$) vanishes on $Q_S^{(1,2)} := Q_S \cap (\Lambda_1 \cup \Lambda_2)$ (with **no** hypothesis at $y = 0$), then
   $$g(\mathbf{1}_S) = 0.$$

*Proof.*
(1) For $m = 1, 2$ the claim is immediate. For $m = 3$, set $\alpha := c_1 / c_3 \in \mathbb{C}^\times$ and $\beta := c_2 / c_3 \in \mathbb{C}^\times$, so $(\omega_{13}, \omega_{23}) \in \mathcal{Z} \iff \alpha \omega_{13} = -1 - \beta \omega_{23}$. For each $\omega_{23} \in \mu_4$, $-1 - \beta \omega_{23} \ne 0$ (or if it is $0$, $\alpha \omega_{13} = 0$ has no solution since $\alpha \ne 0$), so at most one $\omega_{13} \in \mu_4$ can satisfy $\alpha \omega_{13} = -1 - \beta \omega_{23}$. Moreover, $|\alpha|^2 = |-1 - \beta \omega_{23}|^2 = 1 + |\beta|^2 + 2 \operatorname{Re}(\beta \omega_{23})$. As $\omega_{23}$ ranges over $\mu_4 = \{1, -1, i, -i\}$, $\operatorname{Re}(\beta \omega_{23})$ ranges over $\{\pm \operatorname{Re}(\beta), \pm \operatorname{Im}(\beta)\}$. If two distinct values $\omega_{23} \ne \omega'_{23} \in \mu_4$ yield solutions, then $z := -1 - \beta \omega_{23}$ and $z' := -1 - \beta \omega'_{23}$ are distinct points in the 4-element $\mu_4$-orbit $\alpha \mu_4$, so $z' \in \{-z, \pm i z\}$.
- If $z' = -z$, then $-2 = z + z' = -2 - \beta(\omega_{23} + \omega'_{23}) \implies \omega'_{23} = -\omega_{23}$, giving $z - z' = -\beta(2\omega_{23}) = 2z \implies -1 - \beta\omega_{23} = -\beta\omega_{23}$, impossible.
- If $z' = s_0 i z$ ($s_0 \in \{\pm 1\}$), then $-1 - \beta \omega'_{23} = s_0 i(-1 - \beta \omega_{23}) \implies \beta(\omega'_{23} - s_0 i \omega_{23}) = -1 + s_0 i$.
  - If $\omega'_{23} = -s_0 i \omega_{23}$, then $-2 s_0 i \beta \omega_{23} = -1 + s_0 i \implies \beta \omega_{23} = -\frac{1 + s_0 i}{2}$ and $z = -\frac{1 - s_0 i}{2}$, which corresponds to $c_1 = -\bar{\zeta}_{12} c_2$ and $c_3 = -(1 + s_0 i)\bar{\zeta}_{13} c_1$ (with roles of $c_3$ and $c_1, c_2$ permuted).
  - If $\omega'_{23} = -\omega_{23}$, then $-\beta \omega_{23}(1 + s_0 i) = -1 + s_0 i = s_0 i(1 + s_0 i) \implies \beta \omega_{23} = -s_0 i$ and $z = -1 + s_0 i$, which corresponds to $c_2 = -\bar{\zeta}_{23} c_3$ and $c_1 = -(1 - s_0 i)\bar{\zeta}_{13} c_3$.
In all cases, at most two values of $\omega_{23}$ can occur (since a third would have to equal both $-z$ and $\pm i z$, impossible), and when $|\mathcal{Z}| = 2$, up to permuting $\{1, 2, 3\}$ we have $c_2 = -\bar{\zeta}_{12} c_1$ and $c_3 = -(1 - s_0 i)\bar{\zeta}_{13} c_1$. Then $c_1\zeta_1 + c_2\zeta_2 + c_3\zeta_3 = 0 \iff 1 - \bar{\zeta}_{12}(\bar{\zeta}_1\zeta_2) = (1 - s_0 i)\bar{\zeta}_{13}(\bar{\zeta}_1\zeta_3)$, whose two solutions in $\mu_4 \times \mu_4$ are $(s_0 i, 1)$ ($s = 0$) and $(-s_0 i, s_0 i)$ ($s = 1$).

(2) Without loss of generality all $c_j \ne 0$ (otherwise reduce $m$).
- If $m = 1$, $g(0) = c_1 \tau_1(0) \ne 0$, vacuous.
- If $m = 2$ or $m = 3$ in Case 1 ($|\mathcal{Z}| = 1$): $g(y) = 0$ on $Q_S^{\le 2}$ implies that each phase ratio $\omega_{jm}(y) = \bar{\tau}_m(y)\tau_j(y) = i^{q_j(y) - q_m(y)}$ is constant on $Q_S^{\le 2}$. By Lemma 1.1(1), any $\mathbb{Z}_4$-quadratic form $q_j - q_m$ that is constant on $Q_S^{\le 2}$ is constant on all of $Q_S$, so $\omega_{jm}(y)$ takes the same constant value on all of $Q_S$ and $g(y) = 0$ for all $y \in Q_S$.
- If $m = 3$ in Case 2 ($|\mathcal{Z}| = 2$): Write $\bar{\zeta}_{12}\bar{\tau}_1(y)\tau_2(y) = i^{q_{12}(y)}$ and $\bar{\zeta}_{13}\bar{\tau}_1(y)\tau_3(y) = i^{q_{13}(y)}$ where $q_{12}, q_{13} : Q_S \to \mathbb{Z}_4$ are $\mathbb{Z}_4$-quadratic forms. By (1), for every $y \in Q_S^{\le 2}$ there exists $s(y) \in \{0, 1\}$ such that
  $$q_{12}(y) \equiv s_0 + 2 s(y) \pmod 4 \qquad \text{and} \qquad q_{13}(y) \equiv s_0 s(y) \pmod 4.$$
  Reducing the second congruence modulo $2$ gives $s(y) \equiv q_{13}(y) \pmod 2$ for all $y \in Q_S^{\le 2}$. Since $q_{13}(y) \bmod 2$ is an $\mathbb{F}_2$-affine linear function $\ell(y) = \ell_0 \oplus \bigoplus_{r \in S} \ell_r y_r : Q_S \to \{0, 1\}$, we have $s(y) = \ell(y)$ on $Q_S^{\le 2}$. Now view $\ell(y) \in \{0, 1\} \subset \mathbb{Z}_4$: because $u \oplus v = u + v - 2uv \equiv u + v + 2uv \pmod 4$ for $u, v \in \{0, 1\}$, the $\{0, 1\}$-valued function $\ell(y)$ is itself a **$\mathbb{Z}_4$-quadratic form** on $Q_S$:
  $$\ell(y) \equiv \ell_0 + (1 - 2\ell_0)\sum_{r \in S} \ell_r y_r + 2 \sum_{\{r, r'\} \in \binom{S}{2}} \ell_r \ell_{r'} y_r y_{r'} \pmod 4.$$
  Therefore, $q_{12}(y) - (s_0 + 2\ell(y))$ and $q_{13}(y) - s_0 \ell(y)$ are two $\mathbb{Z}_4$-quadratic forms on $Q_S$ that vanish identically on $Q_S^{\le 2}$. By Lemma 1.1(1), both vanish identically on **all of $Q_S$**, so $q_{12}(y) \equiv s_0 + 2\ell(y) \pmod 4$ and $q_{13}(y) \equiv s_0 \ell(y) \pmod 4$ for all $y \in Q_S$, which by (1) means $g(y) = 0$ for all $y \in Q_S$.

(3) Suppose $k \equiv 1 \text{ or } 2 \pmod 4$ and $g(y) = 0$ for all $y \in Q_S^{(1,2)} = Q_S \cap (\Lambda_1 \cup \Lambda_2)$.
- In the $m = 2$ and $m = 3$ Case 1 branches, each $\mathbb{Z}_4$-quadratic form $q_j - q_m$ is constant on $Q_S^{(1,2)}$, so by Lemma 1.1(3) it takes the exact same value at $\mathbf{1}_S$, giving $g(\mathbf{1}_S) = 0$.
- In the $m = 3$ Case 2 branch, for all $y \in Q_S^{(1,2)}$, $s(y) \equiv q_{13}(y) \pmod 2$ agrees with the $\mathbb{F}_2$-affine linear function $\ell(y) := q_{13}(y) \bmod 2$ on $Q_S^{(1,2)}$. Consequently, the two $\mathbb{Z}_4$-quadratic forms $\tilde{q}_{12}(y) := q_{12}(y) - 2\ell(y) \pmod 4$ and $\tilde{q}_{13}(y) := q_{13}(y) - s_0\ell(y) \pmod 4$ are constant equal to $s_0 \pmod 4$ and $0 \pmod 4$ respectively on $Q_S^{(1,2)}$. Applying Lemma 1.1(3) to $\tilde{q}_{12}$ and $\tilde{q}_{13}$ gives $\tilde{q}_{12}(\mathbf{1}_S) \equiv s_0 \pmod 4$ and $\tilde{q}_{13}(\mathbf{1}_S) \equiv 0 \pmod 4$, so $q_{12}(\mathbf{1}_S) \equiv s_0 + 2\ell(\mathbf{1}_S) \pmod 4$ and $q_{13}(\mathbf{1}_S) \equiv s_0 \ell(\mathbf{1}_S) \pmod 4$, hence $g(\mathbf{1}_S) = 0$. $\blacksquare$

---

## 3. Degree-$\le 2$ Polynomial Cut-Out and Free-Cone Collapse vs. Lower-Shell Incidence Bound (`S2742`)

Theorem 2.1 extends globally from a single $k$-cube $Q_S$ to the **entire $s_0(A_T)$-dimensional free-cone coordinate subcube** $\mathcal{Q}_0(A_T) = \mathbb{F}_2^{C_0(A_T)} \times \{0\} \cong \mathbb{F}_2^{s_0(A_T)}$ of any 1-, 2-, or 3-flat intersection $A_T = \bigcap_{l \in T} A_l$ with $0 \in A_T$.

**Theorem 3.1 (Degree-$\le 2$ polynomial cut-out and free-cone collapse vs. lower-shell incidence bound for 1-, 2-, and 3-cells; `S2742`). Proved.**
*Let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ ($k \ge 3$), fix $T_* \ge k$, and let $H = \{l \in [M] : \dim A_l > T_*\}$ and $U_{\le T_*} = \bigcup_{l \notin H} A_l$. Let $T \subseteq H$ be a subset of size $|T| \in \{1, 2, 3\}$ with $0 \in A_T$ and free coordinate cone $C_0(A_T) = \bigcap_{l \in T} C_0(A_l)$ of size $s_0 = s_0(A_T)$, and let $g_T^H(y) := \sum_{l \in T} c_l \tau_l(y)$ on $A_T$. Define the zero locus $Z_T := \{y \in \mathcal{Q}_0(A_T) : g_T^H(y) = 0\}$. Then:*
1. *(Exact Degree-$\le 2$ Polynomial Cut-Out on $\mathcal{Q}_0(A_T)$ and $A_T$):* There exist $r \le |T|$ polynomials $P_{T,1}, \dots, P_{T,r} : \mathcal{Q}_0(A_T) \to \mathbb{F}_2$ of **$\mathbb{F}_2$-degree at most $2$** such that
   $$Z_T = \big\{y \in \mathcal{Q}_0(A_T) : P_{T,1}(y) = \dots = P_{T,r}(y) = 0\big\}, \qquad \mathcal{Q}_0(A_T) \setminus Z_T = \bigcup_{m=1}^r \mathrm{supp}(P_{T,m}).$$
   (The exact same statement holds on all of $A_T \cong \mathbb{F}_2^{\dim A_T}$.) In particular, if $g_T^H|_{\mathcal{Q}_0(A_T)} \not\equiv 0$ ($Z_T \ne \mathcal{Q}_0(A_T)$), then at least one $P_{T,m}$ is non-zero of degree $\le 2$, so by the Reed–Muller minimum distance bound,
   $$\big|\{y \in \mathcal{Q}_0(A_T) : g_T^H(y) \ne 0\}\big| \ge \big|\mathrm{supp}(P_{T,m})\big| \ge \frac{1}{4} 2^{s_0(A_T)}.$$
2. *(Exact $\mathbb{F}_2$ Reconstruction of Degree-$\le 2$ Polynomials from $\Lambda_0 \cup \Lambda_1 \cup \Lambda_2$):* For every polynomial $P : \mathbb{F}_2^{s_0} \to \mathbb{F}_2$ of degree $\le 2$ and every $k$-subset $S \in \binom{[s_0]}{k}$,
   $$P(\mathbf{1}_S) \equiv \binom{k-1}{2} P(0) + (k - 2) \sum_{i \in S} P(e_i) + \sum_{\{i, j\} \in \binom{S}{2}} P(e_i + e_j) \pmod 2.$$
   - **At $k = 5$ (and any $k \equiv 1 \pmod 4$):** $\binom{k-1}{2}$ is even and $k - 2$ is odd, so $P(0)$ drops out identically modulo $2$:
     $$P(\mathbf{1}_S) \equiv \sum_{i \in S} P(e_i) + \sum_{\{i, j\} \in \binom{S}{2}} P(e_i + e_j) \pmod 2.$$
   - **At $k = 3$ (and any $k \equiv 3 \pmod 4$):**
     $$P(\mathbf{1}_S) \equiv P(0) + \sum_{i \in S} P(e_i) + \sum_{\{i, j\} \in \binom{S}{2}} P(e_i + e_j) \pmod 2.$$
3. *(Free-Cone Layer Bound by Weight-1 and Weight-2 External Punctures):* Let
   $$W_w^{\mathrm{ext}}(A_T) := \Big|\big(\mathcal{Q}_0(A_T) \cap \Lambda_w\big) \cap \Big(U_{\le T_*} \cup \bigcup_{l' \in H \setminus T} A_{l'}\Big)\Big| \qquad (w \in \{0, 1, 2\})$$
   be the number of weight-$w$ points of $\mathcal{Q}_0(A_T)$ covered by low flats or external high flats $l' \in H \setminus T$.
   - **At $k = 5$ (unconditionally, even if $0 \in U_{\le T_*} \cup \bigcup_{l' \in H \setminus T} A_{l'}$):** Every $x = \mathbf{1}_S \in (C_T^H \setminus U_{\le T_*}) \cap \Lambda_5^{\mathrm{cone}}(A_T)$ has $g_T^H(\mathbf{1}_S) = 1 \ne 0$, so by Theorem 2.1(3) at least one point of $Q_S \cap (\Lambda_1 \cup \Lambda_2)$ has $g_T^H(y) \ne 0$ and thus lies in $U_{\le T_*} \cup \bigcup_{l' \in H \setminus T} A_{l'}$. Summing over $S \in \binom{C_0(A_T)}{5}$ yields
     $$\boxed{\big|(C_T^H \setminus U_{\le T_*}) \cap \Lambda_5^{\mathrm{cone}}(A_T)\big| \le W_1^{\mathrm{ext}}(A_T) \binom{s_0(A_T) - 1}{4} + W_2^{\mathrm{ext}}(A_T) \binom{s_0(A_T) - 2}{3}}.$$
   - **At $k = 3$:** If $0 \in C_T^H \setminus U_{\le T_*}$ (so $W_0^{\mathrm{ext}}(A_T) = 0$ and $g_T^H(0) = 0$), every $x = \mathbf{1}_S \in (C_T^H \setminus U_{\le T_*}) \cap \Lambda_3^{\mathrm{cone}}(A_T)$ has at least one point of $Q_S \cap (\Lambda_1 \cup \Lambda_2)$ in $U_{\le T_*} \cup \bigcup_{l' \in H \setminus T} A_{l'}$, yielding
     $$\boxed{\big|(C_T^H \setminus U_{\le T_*}) \cap \Lambda_3^{\mathrm{cone}}(A_T)\big| \le W_1^{\mathrm{ext}}(A_T) \binom{s_0(A_T) - 1}{2} + W_2^{\mathrm{ext}}(A_T) \big(s_0(A_T) - 2\big)}.$$
   - *(Complete Free-Cone Collapse when $W_1^{\mathrm{ext}}(A_T) = W_2^{\mathrm{ext}}(A_T) = 0$):* Whenever $W_1^{\mathrm{ext}}(A_T) = W_2^{\mathrm{ext}}(A_T) = 0$ (and $W_0^{\mathrm{ext}}(A_T) = 0$ if $k = 3$), we have $(C_T^H \setminus U_{\le T_*}) \cap \Lambda_k^{\mathrm{cone}}(A_T) = \emptyset$, so by `S2562`:
     $$\big|(C_T^H \setminus U_{\le T_*}) \cap \Lambda_k\big| \le \big|\Lambda_k^{\mathrm{rest}}(A_T)\big| \le \left(1 + \left(\frac{k-1}{2} + \frac{1}{k}\right) s_{\max}(A_T)\right) D_{k-1}(\dim A_T).$$

*Proof.*
(1) For any $\mathbb{Z}_4$-quadratic form $q(y) = c_0 + \sum_{i=1}^{s_0} a_i y_i + 2 \sum_{i < j} b_{ij} y_i y_j \pmod 4$ on $\mathbb{F}_2^{s_0}$, write $c_0 = c_{0,0} + 2 c_{0,1}$ and $a_i = a_{i,0} + 2 a_{i,1}$ with $c_{0,t}, a_{i,t} \in \{0, 1\}$. Using $u + v = (u \oplus v) + 2 u v$ in $\mathbb{Z}_4$, the lower bit $\ell_q(y) := q(y) \bmod 2 = c_{0,0} \oplus \bigoplus_{i=1}^{s_0} a_{i,0} y_i$ is an $\mathbb{F}_2$-polynomial of degree $\le 1$, and the upper bit $u_q(y) := \frac{q(y) - \ell_q(y)}{2} \bmod 2$ is an $\mathbb{F}_2$-polynomial of degree $\le 2$! Thus the condition $q(y) \equiv 0 \pmod 4$ is equivalent to $\ell_q(y) = 0$ and $u_q(y) = 0$ (two equations of $\mathbb{F}_2$-degree $\le 1$ and $\le 2$).
- For $|T| = 1$ ($c_1 \ne 0$): $Z_T = \emptyset$, cut out by the constant degree-0 polynomial $P_{T,1}(y) = 1$.
- For $|T| = 2$: By Theorem 2.1(1), either $Z_T = \emptyset$ ($P_{T,1} = 1$) or $Z_T = \{y : q_{12}(y) \equiv 0 \pmod 4\}$, cut out by $P_{T,1} = \ell_{q_{12}}$ (degree $\le 1$) and $P_{T,2} = u_{q_{12}}$ (degree $\le 2$).
- For $|T| = 3$: By Theorem 2.1(1), either $Z_T = \emptyset$, or in Case 1 ($|\mathcal{Z}| = 1$) $Z_T = \{y : q_{13}(y) \equiv 0 \pmod 4,\ q_{23}(y) \equiv 0 \pmod 4\}$ (cut out by $\ell_{q_{13}}, u_{q_{13}}, \ell_{q_{23}}, u_{q_{23}}$, and replacing the two degree-$\le 1$ equations $\ell_1 = \ell_2 = 0$ if dependent yields at most 3 independent equations of degree $\le 2$), or in Case 2 ($|\mathcal{Z}| = 2$) $Z_T = \{y : q_{12}(y) \equiv s_0 + 2\ell(y) \pmod 4,\ q_{13}(y) \equiv s_0\ell(y) \pmod 4\}$ where $\ell(y) = q_{13}(y) \bmod 2$. Since $s_0\ell(y)$ and $s_0 + 2\ell(y)$ are $\mathbb{Z}_4$-quadratic forms and $(q_{13}(y) - s_0\ell(y)) \bmod 2 \equiv 0$ identically, $Z_T$ is cut out by the single degree-$\le 1$ equation $\ell_{q_{12}}(y) \oplus 1 = 0$ and the two degree-$\le 2$ equations $u_{q_{12} - s_0 - 2\ell}(y) = 0$ and $u_{q_{13} - s_0\ell}(y) = 0$ ($r = 3$ polynomials of degree $\le 2$).

(2) Reducing Lemma 1.1(1) modulo $2$ gives the identity immediately.

(3) Every $y \in \mathcal{Q}_0(A_T) \cap (\Lambda_0 \cup \Lambda_1 \cup \Lambda_2)$ lies in $A_T \setminus \Lambda_k$ ($k \ge 3$). If $g_T^H(y) \ne 0$, then since $\sum_{l=1}^M c_l \tau_l(y) \mathbf{1}_{A_l}(y) = \mathbf{1}_{\Lambda_k}(y) = 0$, $y$ cannot lie in $C_T^H \setminus U_{\le T_*}$ and therefore must lie in $U_{\le T_*} \cup \bigcup_{l' \in H \setminus T} A_{l'}$.
For any $x = \mathbf{1}_S \in (C_T^H \setminus U_{\le T_*}) \cap \Lambda_k^{\mathrm{cone}}(A_T)$, we have $g_T^H(\mathbf{1}_S) = \mathbf{1}_{\Lambda_k}(\mathbf{1}_S) = 1 \ne 0$.
- At $k = 5$: By Theorem 2.1(3), $g_T^H$ cannot vanish on all of $Q_S^{(1,2)} = \{e_i : i \in S\} \cup \{e_i + e_j : \{i, j\} \in \binom{S}{2}\}$, so either $S$ contains one of the $W_1^{\mathrm{ext}}(A_T)$ externally covered weight-1 coordinates (at most $W_1^{\mathrm{ext}}(A_T) \binom{s_0 - 1}{4}$ such 5-subsets $S$) or $\binom{S}{2}$ contains one of the $W_2^{\mathrm{ext}}(A_T)$ externally covered weight-2 pairs (at most $W_2^{\mathrm{ext}}(A_T) \binom{s_0 - 2}{3}$ such 5-subsets $S$).
- At $k = 3$: When $0 \in C_T^H \setminus U_{\le T_*}$, $g_T^H(0) = 0$. By Theorem 2.1(2), for every $S \in \binom{C_0(A_T)}{3}$ with $g_T^H(\mathbf{1}_S) = 1 \ne 0$, $g_T^H$ cannot vanish on $Q_S^{\le 2} = \{0\} \cup Q_S^{(1,2)}$, hence cannot vanish on $Q_S^{(1,2)}$, giving at most $W_1^{\mathrm{ext}}(A_T)\binom{s_0 - 1}{2} + W_2^{\mathrm{ext}}(A_T)(s_0 - 2)$ such 3-subsets $S$. $\blacksquare$

---

## 4. Weight-1 & Weight-2 Free-Cone Shell Pinning and Subcube Kraft Law (`S2743`, `S2744`)

Why is covering the weight-1 shell $\mathcal{Q}_0(A_T) \cap \Lambda_1 = \{e_i : i \in C_0(A_T)\}$ and weight-2 shell $\mathcal{Q}_0(A_T) \cap \Lambda_2$ by external flats $A_{l'}$ ($l' \notin T$) so restrictive? Because for any flat $A_{l'}$ with $0 \in A_{l'}$, **its intersection with $\Lambda_1$ is literally its free coordinate cone $C_0(A_{l'})$**!

**Theorem 4.1 (Weight-1 and weight-2 outside-layer shell pinning, free-cone subcube Kraft sum rule, and valuation-stratified cone inheritance; `S2743`). Proved.**
*Let $A_l = \{x \in \mathbb{F}_2^n : M_l x = b_l\}$ be affine flats in a Dicke-state decomposition $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ ($k \ge 3$).*
1. *(Exact Weight-1 and Weight-2 Shell Structure of Affine Flats):* For every flat $A_l$:
   - **On $\Lambda_1$:**
     $$A_l \cap \Lambda_1 = \begin{cases} \{e_i : i \in C_0(A_l)\} & \text{if } 0 \in A_l \quad (|A_l \cap \Lambda_1| = s_0(A_l)), \\ \{e_i : i \in C_{b_l}(A_l)\} & \text{if } 0 \notin A_l \quad (|A_l \cap \Lambda_1| = s_{b_l}(A_l) \le s_{\max}(A_l)). \end{cases}$$
     Consequently, for any family $T \subseteq [M]$ with $0 \in A_T$ and any external flat $A_{l'}$:
     - if $0 \in A_{l'}$, then $(A_T \cap A_{l'}) \cap \Lambda_1 = \{e_i : i \in C_0(A_T) \cap C_0(A_{l'})\} = \{e_i : i \in C_0(A_{T \cup \{l'\}})\}$, so **every weight-1 point of $\mathcal{Q}_0(A_T) \cap \Lambda_1$ covered by $A_{l'}$ belongs to the deeper free cone $C_0(A_{T \cup \{l'\}})$**!
     - if $0 \notin A_{l'}$, then $|(A_T \cap A_{l'}) \cap \Lambda_1| = |C_0(A_T) \cap C_{b_{l'}}(A_{l'})| \le \min(s_{\max}(A_{l'}),\, \dim(A_T \cap A_{l'}) + 1)$.
   - **On $\Lambda_2$ (within $\mathcal{Q}_0(A_T)$):** For $0 \in A_T$, the weight-2 points of $\mathcal{Q}_0(A_T) \cap \Lambda_2 = \{e_i + e_j : \{i, j\} \in \binom{C_0(A_T)}{2}\}$ covered by an external flat $A_{l'}$ satisfy:
     - if $0 \in A_{l'}$, then $(\mathcal{Q}_0(A_T) \cap A_{l'}) \cap \Lambda_2$ is the disjoint union of the free-cone clique $\binom{C_0(A_{T \cup \{l'\}})}{2}$ and the non-zero swap cliques $\bigsqcup_{v \ne 0} \binom{C_0(A_T) \cap C_v(A_{l'})}{2} = \bigsqcup_{w \ne 0} \binom{C_w(\mathcal{Q}_0(A_T) \cap A_{l'})}{2}$;
     - if $0 \notin A_{l'}$, then $(\mathcal{Q}_0(A_T) \cap A_{l'}) \cap \Lambda_2$ is a vertex-disjoint union of complete bipartite graphs $K_{|C_0(A_T) \cap C_u(A_{l'})|,\, |C_0(A_T) \cap C_{u + b_{l'}}(A_{l'})|}$ (`S2540(3)`).
2. *(Odd-Leader Free-Cone Weight-1 Inheritance and Subcube Kraft Law):* Let $T \subseteq H_{\mathrm{deep}}$ have $0 \in A_T$ and an **odd** number of valuation leaders $|T_{\max}(T)| \equiv 1 \pmod 2$ at depth $e_T = \max_{l \in T}(-v_\varpi(c_l)) \ge e_{\mathrm{sh}} + 1$ (for instance, $|T| = 1$, or an equi-valuation 3-cell $e_1 = e_2 = e_3$, or a unique-leader 3-cell $e_1 > e_2 \ge e_3$). By `S2400`, $A_T \setminus U_{\le T_*} \subseteq \bigcup_{l' \in H_{\ge e_T} \setminus T} (A_T \cap A_{l'})$. Consequently:
   - *(Weight-1 Free-Cone Inheritance Inequality):*
     $$s_0(A_T) \le \sum_{\substack{l' \in H_{\ge e_T} \setminus T \\ 0 \in A_{l'}}} s_0(A_{T \cup \{l'\}}) + \sum_{\substack{l' \in H_{\ge e_T} \setminus T \\ 0 \notin A_{l'}}} \min\big(s_{\max}(A_{l'}),\, s_0(A_T)\big) + |L| \cdot T_*.$$
   - *(Free-Cone Subcube Kraft Sum Rule):* For each $l' \in H_{\ge e_T} \setminus T$, let $c_0(T; l') := \operatorname{codim}_{\mathcal{Q}_0(A_T)}(\mathcal{Q}_0(A_T) \cap A_{l'})$. Either there exists $l' \in H_{\ge e_T} \setminus T$ with $c_0(T; l') = 0$ — in which case $0 \in A_{l'}$, $C_0(A_{T \cup \{l'\}}) = C_0(A_T)$, and **100% of $\Lambda_k^{\mathrm{cone}}(A_T)$ is contained in $\Lambda_k^{\mathrm{cone}}(A_{T \cup \{l'\}})$** — or $c_0(T; l') \ge 1$ for all $l' \in H_{\ge e_T} \setminus T$ and
     $$\sum_{l' \in H_{\ge e_T} \setminus T} 2^{-c_0(T; l')} \ge 1 - |L| \cdot 2^{T_* - s_0(A_T)},$$
     forcing $\min_{l' \in H_{\ge e_T} \setminus T} c_0(T; l') \le \lceil \log_2(|H_{\ge e_T}| - |T|) \rceil + 1$ whenever $s_0(A_T) \ge T_* + \lceil \log_2(2|L|) \rceil$.

*Proof.*
(1) By `S2560(1)`, $e_i \in A_l \iff M_l e_i = b_l$. When $0 \in A_l$ ($b_l = 0$), $M_l e_i = 0 \iff i \in C_0(A_l)$; when $0 \notin A_l$ ($b_l \ne 0$), $M_l e_i = b_l \iff i \in C_{b_l}(A_l)$. Intersecting with $\mathcal{Q}_0(A_T) \cap \Lambda_1 = \{e_i : i \in C_0(A_T)\}$ gives $C_0(A_T) \cap C_0(A_{l'}) = C_0(A_{T \cup \{l'\}})$ by `S2560(2)` when $0 \in A_{l'}$, and $C_0(A_T) \cap C_{b_{l'}}(A_{l'})$ when $0 \notin A_{l'}$. The $\Lambda_2$ structure follows directly from `S2540(2)–(3)` applied to the subflat $\mathcal{Q}_0(A_T) \cap A_{l'} \subseteq \mathbb{F}_2^{C_0(A_T)}$.
(2) Since $\mathcal{Q}_0(A_T) \cap \Lambda_1 = \{e_i : i \in C_0(A_T)\} \subseteq A_T \subseteq U_{\le T_*} \cup \bigcup_{l' \in H_{\ge e_T} \setminus T} (A_T \cap A_{l'})$ by `S2400(3)`, union-bounding over $l' \in L$ (where $|A_{l'} \cap \Lambda_1| \le T_*$) and $l' \in H_{\ge e_T} \setminus T$ via (1) gives the weight-1 inheritance inequality. Likewise, $\mathcal{Q}_0(A_T) \subseteq A_T$ implies $\mathcal{Q}_0(A_T) \setminus U_{\le T_*} \subseteq \bigcup_{l' \in H_{\ge e_T} \setminus T} (\mathcal{Q}_0(A_T) \cap A_{l'})$. Since $|\mathcal{Q}_0(A_T)| = 2^{s_0(A_T)}$, $|\mathcal{Q}_0(A_T) \cap U_{\le T_*}| \le |L| 2^{T_*}$, and $|\mathcal{Q}_0(A_T) \cap A_{l'}| \le 2^{s_0(A_T) - c_0(T; l')}$, dividing by $2^{s_0(A_T)}$ gives the Kraft sum rule. If $c_0(T; l') = 0$, then $\mathcal{Q}_0(A_T) \subseteq A_{l'}$, so $0 \in A_{l'}$ and $e_i \in \mathrm{dir}(A_{l'})$ for all $i \in C_0(A_T)$, giving $C_0(A_{T \cup \{l'\}}) = C_0(A_T)$. $\blacksquare$

---

## 5. Deep 2-Cell & 3-Cell Free-Cone Dichotomy and Downward Subcube Splitting (`S2744`, `S2745`)

Next, we combine the deep 2-cell classification (`S2242`, `S2566`) and deep 3-cell $2+1$ classification (`S2401`) with our lower-shell reconstruction laws on $\mathcal{Q}_0(A_T)$:

**Theorem 5.1 (Deep 2-cell and 3-cell free-cone dichotomy and degree-2 Reed–Muller protrusion on $\mathcal{Q}_0(A_T)$; `S2744`). Proved.**
*Let $T \subseteq H_{\mathrm{deep}}$ with $0 \in A_T$, $s_0 = s_0(A_T) = |C_0(A_T)|$, and $C_T^{\mathrm{deep}} \setminus U_{\le T_*} \ne \emptyset$, where either:*
- *$|T| = 2$ ($T = \{l_1, l_2\}$ with $e_1 = e_2 \ge e_{\mathrm{sh}} + 3$ and canonical phase $\zeta_{12} \in \mu_4$ from `S2242`), or*
- *$|T| = 3$ ($T = \{l_1, l_2, l_3\}$ with $e_1 = e_2 > e_3 \ge e_{\mathrm{sh}} + 2$ and gap $\delta = e_1 - e_3 \ge 1$ from `S2401`).*

*Then on the free-cone subcube $\mathcal{Q}_0(A_T) = \mathbb{F}_2^{C_0(A_T)} \times \{0\} \cong \mathbb{F}_2^{s_0}$, the cell congruence locus*
$$\Omega_T^{\mathrm{cone}} := \big\{y \in \mathcal{Q}_0(A_T) : g_T^{\mathrm{deep}}(y) \in \varpi^{-e_{\mathrm{sh}}} R\big\} \supseteq \big(C_T^{\mathrm{deep}} \setminus U_{\le T_*}\big) \cap \mathcal{Q}_0(A_T)$$
*is contained in the zero locus $Z_T^{\mathrm{mod}} \subseteq \mathcal{Q}_0(A_T)$ of $r \le 2$ polynomials $P_{T,1}, P_{T,r} : \mathcal{Q}_0(A_T) \to \mathbb{F}_2$ of **degree at most $2$** (specifically: $Z_T^{\mathrm{mod}} = \mathcal{Q}_0(A_T) \cap Q_{12}(\zeta_{12})$ when $|T|=2$ or $|T|=3, \delta \ge 3$; $Z_T^{\mathrm{mod}} = \mathcal{Q}_0(A_T) \cap Q_{12}(-\zeta_{12})$ when $|T|=3, \delta = 2$; and $Z_T^{\mathrm{mod}} = \{y \in \mathcal{Q}_0(A_T) : \lambda_{12}(y) = 1,\ q_{12}(y) + \lambda_{13}(y) = c_{123}\}$ when $|T|=3, \delta = 1$), yielding the following exact dichotomy:*
1. *(Free-Cone Phase-Locked Branch — $Z_T^{\mathrm{mod}} = \mathcal{Q}_0(A_T)$):* $P_{T,1} \equiv \dots \equiv P_{T,r} \equiv 0$ on $\mathcal{Q}_0(A_T)$ (which holds if and only if $\mathcal{Q}_0(A_T) \cap (\Lambda_0 \cup \Lambda_1 \cup \Lambda_2) \subseteq Z_T^{\mathrm{mod}}$, or at $k=5$ if $\mathcal{Q}_0(A_T) \cap (\Lambda_1 \cup \Lambda_2) \subseteq Z_T^{\mathrm{mod}}$). Then:
   - if $|T| = 2$: $\bar{\tau}_{l_1}\tau_{l_2}|_{\mathcal{Q}_0(A_{12})} \equiv \zeta_{12}$ is constant across 100% of $\mathcal{Q}_0(A_{12})$, collapsing $(c_{l_1}\tau_{l_1} + c_{l_2}\tau_{l_2})|_{\mathcal{Q}_0(A_{12})} = (c_{l_1} + c_{l_2}\zeta_{12})\tau_{l_1}|_{\mathcal{Q}_0(A_{12})}$ to a single shallow state of valuation $\ge -e_{\mathrm{sh}}$;
   - if $|T| = 3$: the 3-term sum $g_T^{\mathrm{deep}}|_{\mathcal{Q}_0(A_{123})}$ collapses modulo $\varpi^{-(e_1 - 3)} R$ across 100% of $\mathcal{Q}_0(A_{123})$ (and if $v_\varpi(g_T^{\mathrm{deep}}(y_0)) \le -e_{\mathrm{sh}} - 1$ on $Z_T^{\mathrm{mod}}$, then $(C_T^{\mathrm{deep}} \setminus U_{\le T_*}) \cap \mathcal{Q}_0(A_T) = \emptyset$, killing $\binom{s_0(A_T)}{k}$ completely!).
2. *(Free-Cone Protrusion & Kraft Forcing Branch — $Z_T^{\mathrm{mod}} \subsetneq \mathcal{Q}_0(A_T)$):* At least one defining polynomial $P_T \in \{P_{T,1}, P_{T,r}\}$ of degree $\le 2$ is non-zero on $\mathcal{Q}_0(A_T)$. Then:
   - $|\mathcal{Q}_0(A_T) \setminus Z_T^{\mathrm{mod}}| \ge |\mathrm{supp}(P_T)| \ge \frac{1}{4} 2^{s_0(A_T)}$ (and $\ge \frac{1}{2} 2^{s_0(A_T)}$ whenever $\lambda_{12}|_{\mathcal{Q}_0(A_T)}$ is non-constant), and every point of $\mathcal{Q}_0(A_T) \setminus Z_T^{\mathrm{mod}}$ lies in $U_{\le T_*} \cup \bigcup_{l' \in H_{\mathrm{deep}} \setminus T} (\mathcal{Q}_0(A_T) \cap A_{l'})$;
   - every $l' \in H_{\mathrm{deep}} \setminus T$ satisfies $c_0(T; l') := \operatorname{codim}_{\mathcal{Q}_0(A_T)}(\mathcal{Q}_0(A_T) \cap A_{l'}) \ge 1$ whenever $(C_T^{\mathrm{deep}} \setminus U_{\le T_*}) \cap \mathcal{Q}_0(A_T) \ne \emptyset$, and the **Free-Cone Subcube Kraft Inequality** holds:
     $$\sum_{l' \in H_{\mathrm{deep}} \setminus T} 2^{-c_0(T; l')} \ge \frac{1}{4} - |L| \cdot 2^{T_* - s_0(A_T)},$$
     forcing an external deep piece $l' \in H_{\mathrm{deep}} \setminus T$ with $\operatorname{codim}_{\mathcal{Q}_0(A_T)}(\mathcal{Q}_0(A_T) \cap A_{l'}) \le \lceil \log_2(|H_{\mathrm{deep}}| - |T|) \rceil + 3$ whenever $s_0(A_T) \ge T_* + \lceil \log_2(8|L|) \rceil$;
   - moreover, $\mathrm{supp}(P_T) \cap (\Lambda_0 \cup \Lambda_1 \cup \Lambda_2) \ne \emptyset$, so at least one weight-0, weight-1, or weight-2 point of $\mathcal{Q}_0(A_T)$ is forced into $U_{\le T_*} \cup \bigcup_{l' \in H_{\mathrm{deep}} \setminus T} (\mathcal{Q}_0(A_T) \cap A_{l'})$.

*Proof.*
By `S2242` (for $|T| = 2$) and `S2401` (for $|T| = 3$ with $e_3 \ge e_{\mathrm{sh}} + 2$), on $A_T$ every point of $C_T^{\mathrm{deep}} \setminus U_{\le T_*}$ (and every point where the modulo-$\varpi^{e_1 - 2}$ congruence holds) lies in the specified locus $Z_T^{\mathrm{mod}}$. Restricting to $\mathcal{Q}_0(A_T) \cong \mathbb{F}_2^{s_0}$, as shown in the proof of Theorem 3.1(1), $Q_{12}(\pm \zeta_{12}) \cap \mathcal{Q}_0(A_T)$ is cut out by one degree-$\le 1$ polynomial $\ell_{12}$ and one degree-$\le 2$ polynomial $u_{12}$, while for $|T|=3, \delta=1$, $Z_T^{\mathrm{mod}}$ is cut out by the degree-$\le 1$ polynomial $\lambda_{12}(y) \oplus 1$ and the degree-$\le 2$ polynomial $q_{12}(y) \oplus \lambda_{13}(y) \oplus c_{123}$.
In Branch 1 ($Z_T^{\mathrm{mod}} = \mathcal{Q}_0(A_T)$), all defining equations vanish identically on $\mathcal{Q}_0(A_T)$ (which by Lemma 1.1(1) and (3) is equivalent to vanishing on $\mathcal{Q}_0(A_T) \cap (\Lambda_0 \cup \Lambda_1 \cup \Lambda_2)$, or on $\mathcal{Q}_0(A_T) \cap (\Lambda_1 \cup \Lambda_2)$ at $k=5$).
In Branch 2 ($Z_T^{\mathrm{mod}} \subsetneq \mathcal{Q}_0(A_T)$), at least one defining polynomial $P_T$ of degree $\le 2$ is non-zero on $\mathcal{Q}_0(A_T)$, so $|\mathrm{supp}(P_T)| \ge 2^{s_0 - 2}$ by Reed–Muller minimum distance, and $\mathrm{supp}(P_T) \cap (\Lambda_0 \cup \Lambda_1 \cup \Lambda_2) \ne \emptyset$ because a degree-$\le 2$ polynomial vanishing on $\Lambda_0 \cup \Lambda_1 \cup \Lambda_2$ vanishes identically. Since $\mathrm{supp}(P_T) \subseteq \mathcal{Q}_0(A_T) \setminus (C_T^{\mathrm{deep}} \setminus U_{\le T_*}) \subseteq (\mathcal{Q}_0(A_T) \cap U_{\le T_*}) \cup \bigcup_{l' \in H_{\mathrm{deep}} \setminus T} (\mathcal{Q}_0(A_T) \cap A_{l'})$, dividing by $2^{s_0}$ yields the Kraft inequality. $\blacksquare$

Finally, we record the exact downward $k$-subcube splitting of $\mathbf{1}_{\Lambda_k}$ for every $x = \mathbf{1}_S \in \Lambda_k$:

**Proposition 5.2 (Downward $k$-subcube full-cone vs. proper-subflat splitting on $\Lambda_k$; `S2745`). Proved.**
*Let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ ($k \ge 2$). For each $x = \mathbf{1}_S \in \Lambda_k$ ($S \in \binom{[n]}{k}$), let $Q_S := \{y \in \mathbb{F}_2^n : \mathrm{supp}(y) \subseteq S\} \cong \mathbb{F}_2^k$ be the downward coordinate $k$-subcube spanned by $S$, and partition the active pieces on $Q_S$ into:*
$$T_{\mathrm{cone}}(S) := \{l \in [M] : Q_S \subseteq A_l\} = \{l \in T(x) : 0 \in A_l \text{ and } S \subseteq C_0(A_l)\},$$
$$T_{\mathrm{prop}}(S) := \{l \in [M] : \emptyset \ne A_l \cap Q_S \subsetneq Q_S\}, \qquad T_{\mathrm{rest}}(x) := T(x) \setminus T_{\mathrm{cone}}(S) \subseteq T_{\mathrm{prop}}(S).$$
*Then:*
1. *(Point-Indicator Restriction on $Q_S$):* On $Q_S \cong \mathbb{F}_2^k$, all $2^k - 1$ lower-weight vertices $y \in Q_S \setminus \{x\}$ lie in $\Lambda_0 \cup \dots \cup \Lambda_{k-1} \subseteq \mathbb{F}_2^n \setminus \Lambda_k$, so $\mathbf{1}_{\Lambda_k}|_{Q_S} = \mathbf{1}_{\{x\}}$, and for all $y \in Q_S$:
   $$\sum_{l \in T_{\mathrm{cone}}(S)} c_l \tau_l(y) + \sum_{l \in T_{\mathrm{prop}}(S)} c_l \tau_l(y) \mathbf{1}_{A_l \cap Q_S}(y) = \mathbf{1}_{\{x\}}(y),$$
   where every $l \in T_{\mathrm{cone}}(S)$ acts as a full-support $\mathbb{Z}_4$-quadratic phase on $Q_S$ and every $l \in T_{\mathrm{prop}}(S)$ is supported on a proper affine subflat $A_l \cap Q_S \subsetneq Q_S$ of size $\le 2^{k-1}$.
2. *(Global Incidence Bound for Proper-Subflat Coverage at Top Vertices):* Across all $\binom{n}{k}$ points $x = \mathbf{1}_S \in \Lambda_k$, the total number of incidences $(x, l)$ with $l \in T_{\mathrm{rest}}(x)$ (i.e. $x \in A_l \cap \Lambda_k$ but $Q_S \not\subseteq A_l$) is bounded by `S2562`:
   $$\sum_{x \in \Lambda_k} |T_{\mathrm{rest}}(x)| = \sum_{l=1}^M |\Lambda_k^{\mathrm{rest}}(A_l)| \le \sum_{l=1}^M \left(1 + \left(\frac{k-1}{2} + \frac{1}{k}\right) s_{\max}(A_l)\right) D_{k-1}(\dim A_l).$$
   In particular, for every subset $Y \subseteq \Lambda_k$ on which $|T_{\mathrm{cone}}(S)| \le m_0$ for all $\mathbf{1}_S \in Y$ (for instance $m_0 = 0$, where $T(x) = T_{\mathrm{rest}}(x)$),
   $$\big|\{\mathbf{1}_S \in Y : |T_{\mathrm{rest}}(\mathbf{1}_S)| \ge \mu\}\big| \le \frac{1}{\mu} \sum_{l=1}^M \left(1 + \left(\frac{k-1}{2} + \frac{1}{k}\right) s_{\max}(A_l)\right) D_{k-1}(\dim A_l).$$

*Proof.*
(1) Every $y \in Q_S$ has $\mathrm{supp}(y) \subseteq S$, so $|y| \le k$ with equality $|y| = k \iff y = \mathbf{1}_S = x$. Hence $Q_S \cap \Lambda_k = \{x\}$ and $\mathbf{1}_{\Lambda_k}|_{Q_S} = \mathbf{1}_{\{x\}}$. By `S2562`, $Q_S \subseteq A_l \iff 0 \in A_l$ and $S \subseteq C_0(A_l)$, while any $l$ meeting $Q_S$ with $Q_S \not\subseteq A_l$ intersects $Q_S$ in a proper affine subflat of dimension $\le k - 1$.
(2) By definition, $l \in T_{\mathrm{rest}}(\mathbf{1}_S) \iff \mathbf{1}_S \in (A_l \cap \Lambda_k) \setminus \Lambda_k^{\mathrm{cone}}(A_l) = \Lambda_k^{\mathrm{rest}}(A_l)$. Summing over $x \in \Lambda_k$ and applying `S2562(1)` to each $|\Lambda_k^{\mathrm{rest}}(A_l)|$ yields the incidence bound, and Markov's inequality gives the multiplicity bound. $\blacksquare$

---

## 6. Capped Computational Verification (`S2746`)

Command executed:
```bash
uv run --with numpy python -u scripts/run_capped.py --gib 4 --floor 6 scripts/r31_23_lower_shells_check.py
```
Output:
```text
Max array shape: (32, 5) int64 (< 2 KiB)
[PASS] Exhaustively verified k=3 Z_4 reconstruction on all 2048 Z_4-quadratic forms on F_2^3.
[PASS] Verified k=5 Z_4 reconstructions (5000 forms) and all 8 Lambda_1 u Lambda_2 constant forms (including q(0) != q_0).
[PASS] Verified 3-term quadratic-phase lower-shell pinning on 2000 k=3 cubes and 2000 k=5 cubes (including origin-violating phi5 forms).
[PASS] Verified degree-<=2 lower-shell incidence bounds on 500 polynomials for k=3 and k=5.
[run_capped] done, peak RSS 0.00 GiB, exit 0
```

---

## 7. Summary of Proposed Cards (`attacks/round31-argon/cards-23/`)

| Card ID | Kind | Status | Priority | Title |
|---|---|---|---|---|
| `S2740` | `lemma` | `proved` | `high` | Exact Z4-quadratic phase reconstruction on downward coordinate subcubes from lower Hamming shells and origin-free constant-phase propagation at k = 5 |
| `S2741` | `theorem` | `proved` | `high` | Exact classification of three-term Z4-quadratic phase vanishings and lower-shell pinning on downward k-subcubes for k = 3 and k = 5 |
| `S2742` | `theorem` | `proved` | `high` | Degree-2 polynomial cut-out and free-cone collapse versus lower-shell incidence bound for 1-, 2-, and 3-cells meeting Lambda_3 and Lambda_5 |
| `S2743` | `theorem` | `proved` | `high` | Weight-1 and weight-2 outside-layer shell pinning, free-cone subcube Kraft sum rule, and valuation-stratified cone inheritance |
| `S2744` | `theorem` | `proved` | `high` | Deep 2-cell and 3-cell free-cone dichotomy and polynomial degree-2 Reed-Muller protrusion on Q_0(A_T) |
| `S2745` | `proposition` | `proved` | `normal` | Downward subcube full-cone versus proper-subflat splitting of stabilizer decompositions on Lambda_k |
| `S2746` | `computation` | `proved` | `normal` | Exact computational verification of Z4 lower-shell phase reconstruction, 3-term vanishing pinning, and degree-2 incidence bounds at k = 3 and k = 5 |
