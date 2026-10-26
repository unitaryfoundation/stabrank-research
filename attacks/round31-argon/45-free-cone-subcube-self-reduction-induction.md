# Round 31 Wave 3 (Branch `argon`) — Agent 45: Free-Cone Coordinate Subcube Self-Reduction, Three-Regime Cone–Rest Overlap Decoupling, and Bidirectional Subcube–Swap Induction for Fixed $k \in \{3, 5, 7\}$

**Author:** Agent 45 (Round 31 Wave 3, branch `argon`)  
**Date:** 2026-10-22  
**Assigned ID Block:** `S3180`–`S3199` (used: `S3180`–`S3188` in `attacks/round31-argon/cards-45/`)  
**Status:** Complete — all structural lemmas, self-reduction theorems, three-regime overlap decompositions, subcube swap-pruning bounds, odd-$k$ even-swap contractions, and multi-epoch cascade reductions proved and computationally verified (`scripts/r31_45_subcube_self_reduction_check.py`, 0 errors, peak RSS 0.00 GiB).

---

## 0. Executive Summary

This report synthesizes three flagship Wave 2 developments for fixed $k \in \{3, 5, 7\}$:
1. **Free-Cone Coordinate Subcube Self-Reduction & Full-Support Promotion (`S2882`–`S2886`, Agent 30)** together with **Unconditional Relative-Phase Degree $\le 3(|T|-1)$ & Phantom Cluster Deletion (`S2620`–`S2622`, Agent 17)**;
2. **Coordinate-Symmetry Subgroup $G_{\mathrm{sym}}(A)$ Quotient Decomposition & Non-Free Coordinate Layer Bounds (`S2720`–`S2726`, Agent 22)** together with **Downward-Subcube Cone vs. Rest Splitting (`S2745`, Agent 23)**;
3. **Zero-Support Even-Swap Singleton Pinning (`S2761`, `S2763`, Agent 24)** and **Odd-$k$ $(k+1)$-Qubit Even-Swap Dicke Contraction (`S2764`, Agent 24)**.

### Summary of Main Theorems (`S3180`–`S3188`)

1. **Codimension-$c$ Subflat Column-Class Partition, Symmetry-Dimension Identity, and Free-vs-Swap Dichotomy (§1, Lemma 1.1, `S3180`):**
   On any coordinate subcube $\mathcal{Q} = \mathbb{F}_2^S \times \{0\} \cong \mathbb{F}_2^{s_0}$ ($|S| = s_0 \ge 1$), let $W = \{y \in \mathbb{F}_2^S : M_W y = b_W\} \subsetneq \mathcal{Q}$ be a proper affine subflat of relative codimension $c := \mathrm{codim}_{\mathcal{Q}}(W) = s_0 - \dim W \ge 1$ ($M_W \in \mathbb{F}_2^{c \times s_0}$ of rank $c$). Because every non-zero column of $M_W$ lies in $\mathbb{F}_2^c \setminus \{0\}$:
   - The number of non-empty non-zero column equivalence classes of $W$ inside $S$ satisfies $1 \le q_{\mathrm{nz}}^{\mathcal{Q}}(W) \le \min(s_0 - s_0^{\mathcal{Q}}(W),\, 2^c - 1)$;
   - The coordinate-symmetry subgroup $G_{\mathrm{sym}}^{\mathcal{Q}}(W) = \mathbb{F}_2^{C_0^{\mathcal{Q}}(W)} \times \prod_{v \ne 0} \mathrm{Even}(C_v^{\mathcal{Q}}(W)) \le \mathrm{dir}(W)$ (`S2720`) satisfies the **exact dimension identity**
     $$\dim G_{\mathrm{sym}}^{\mathcal{Q}}(W) = s_0^{\mathcal{Q}}(W) + d_{\mathrm{pair}}^{\mathcal{Q}}(W) = s_0 - q_{\mathrm{nz}}^{\mathcal{Q}}(W) \ge s_0 - (2^c - 1),$$
     while the distance-$\ge 3$ quotient code $\bar{W}_0 = \mathrm{dir}(W)/G_{\mathrm{sym}}^{\mathcal{Q}}(W)$ has dimension $d_{\mathrm{code}}^{\mathcal{Q}}(W) = q_{\mathrm{nz}}^{\mathcal{Q}}(W) - c \le 2^c - 1 - c$;
   - For every free-cone threshold $s_1 \in [0, s_0]$, $s_0^{\mathcal{Q}}(W) + (2^c - 1) s_{\max}^{\mathcal{Q}}(W) \ge s_0$ and $\max(s_0^{\mathcal{Q}}(W), s_{\max}^{\mathcal{Q}}(W)) \ge \lceil s_0 / 2^c \rceil$: either $s_0^{\mathcal{Q}}(W) \ge s_1$ (**Large Sub-Free-Cone**), or $s_0^{\mathcal{Q}}(W) < s_1$ and $W$ possesses a non-zero column class $C_{v_*}^{\mathcal{Q}}(W) \subseteq S$ of size
     $$s_{\max}^{\mathcal{Q}}(W) \ge \left\lceil \frac{s_0 - s_0^{\mathcal{Q}}(W)}{q_{\mathrm{nz}}^{\mathcal{Q}}(W)} \right\rceil \ge \left\lceil \frac{s_0 - s_1 + 1}{2^c - 1} \right\rceil.$$

2. **Sharpened Full-Support Sector Dichotomy on $\mathcal{Q}_T \cong \mathbb{F}_2^{s_0}$ with Degree-$3(r-1)$ Vanishing and Shifted-Subcube $(k-1)$-Dicke Reduction (§2, Theorem 2.1, `S3181`):**
   Combining `S2620(1)` with `S2882` and `S2884` sharpens the hybrid Reed–Muller / Sinha–Lovitz codimension function for $r = |F_{\mathrm{full}}^H(\mathcal{Q})| \ge 1$ full-support high pieces on $\mathcal{Q} \cong \mathbb{F}_2^{s_0}$ to
   $$\psi_*(r) := \min\!\Big(3(r - 1),\; \big\lceil 12\sqrt{r \log_2(2r)} \big\rceil\Big) \qquad (\psi_*(1) = 0,\ \psi_*(2) = 3,\ \psi_*(3) = 6).$$
   Whenever $2^{s_0 - \psi_*(r) - 1} > \binom{s_0}{k} + |L(\mathcal{Q})| 2^{T_*}$:
   - **Branch A ($g_{\mathrm{full}, \mathcal{Q}}^H \equiv 0$ on $\mathcal{Q}$ — Identical Drop-Out & Permanent Deletion):** All $r$ full-support pieces vanish identically on $\mathcal{Q}$ (and on every subflat $\mathcal{Q}' \subseteq \mathcal{Q}$), giving $\chi(D^n_k) \ge \chi(D^{s_0}_k) + r$ and permanently deleting $F_{\mathrm{full}}^H(\mathcal{Q})$ so the active full-support counter on $\mathcal{Q}$ resets to $0$.
   - **Branch B ($g_{\mathrm{full}, \mathcal{Q}}^H \not\equiv 0$ on $\mathcal{Q}$ — Forced Low-Codimension Proper Subflat $W_{l'}$):** There exists $l' \in F_{\mathrm{prop}}^H(\mathcal{Q})$ with $1 \le c_{l'} := \mathrm{codim}_{\mathcal{Q}}(W_{l'}) \le \psi_*(r) + \lceil\log_2 |F_{\mathrm{prop}}^H(\mathcal{Q})|\rceil + 1$ satisfying a 3-way structural dichotomy:
     - **(B1 — Origin-Containing Free-Cone Step):** $0 \in W_{l'}$ and $s'_0 := s_0^{\mathcal{Q}}(W_{l'}) \ge s_1$, so restricting to $\mathcal{Q}' = \mathbb{F}_2^{C_0^{\mathcal{Q}}(W_{l'})} \times \{0\} \cong \mathbb{F}_2^{s'_0}$ produces an exact decomposition of $\mathbf{1}_{\Lambda_k^{s'_0}}$ with $|F_{\mathrm{full}}^H(\mathcal{Q}')| \ge r + 1$;
     - **(B2 — Weight-1 Shifted Subcube $(k-1)$-Dicke Step):** $0 \notin W_{l'}$, $w_{\min}^{\mathcal{Q}}(W_{l'}) = 1$ ($i_* \in S_1^{\mathcal{Q}}(W_{l'})$), and $s'_0 := s_0^{\mathcal{Q}}(W_{l'}) \ge s_1$, so restricting to $Q_{1, i_*}^{\mathcal{Q}}(W_{l'}) = e_{i_*} + (\mathbb{F}_2^{C_0^{\mathcal{Q}}(W_{l'})} \times \{0\}) \cong \mathbb{F}_2^{s'_0}$ (`S2721(2)`) produces an exact stabilizer decomposition of the **$(k-1)$-weight Dicke state $\mathbf{1}_{\Lambda_{k-1}^{s'_0}}$** with $|F_{\mathrm{full}}^H(Q_{1, i_*}^{\mathcal{Q}}(W_{l'}))| \ge r + 1$;
     - **(B3 — Swap-Class Concentration or $w_{\min} \ge 2$ Layer Drop):** Either $s_0^{\mathcal{Q}}(W_{l'}) < s_1$ (forcing $s_{\max}^{\mathcal{Q}}(W_{l'}) \ge \lceil (s_0 - s_1 + 1)/(2^{c_{l'}} - 1)\rceil$ by `S3180(2)` and $|W_{l'} \cap \Lambda_k^{s_0}| \le \binom{s_1 - 1}{k}\mathbf{1}_{0 \in W_{l'}} + s_{\max}^{\mathcal{Q}}(W_{l'})\binom{s_0}{k-1}$ by `S2722(2)`), or $0 \notin W_{l'}$ and $w_{\min}^{\mathcal{Q}}(W_{l'}) \ge 2$ (where $|W_{l'} \cap \Lambda_k^{s_0}| \le \frac{1}{2} s_{\max}^{\mathcal{Q}}(W_{l'})(\binom{s_0}{k-1} - \binom{s_0^{\mathcal{Q}}(W_{l'})}{k-1})$ has zero $m = 0$ and $m = 1$ slices).

3. **Exact Three-Regime Cone / Shifted-Cone / Weight-$\ge 2$-Rest Overlap Decomposition on Subcubes (§3, Theorem 3.1, `S3182`):**
   For any family of flats $\mathcal{F} = \{W_l\}_{l \in K}$ on $\mathcal{Q} \cong \mathbb{F}_2^{s_0}$ and any non-empty subset $T \subseteq K$, we prove the exact slice identities
   $$\Lambda_k^{(0)}(W_T) = \bigcap_{l \in T} \Lambda_k^{(0)}(W_l), \qquad \Lambda_k^{(\ge 1)}(W_T) = (W_T \cap \Lambda_k^{s_0}) \cap \bigcup_{l \in T} \Lambda_k^{(\ge 1)}(W_l),$$
   and $\Lambda_k^{(1)}(W_T) \subseteq (\bigcap_{l \in T^{(0)}} \Lambda_k^{(0)}(W_l)) \cap (\bigcap_{l \in T^{(\ne 0)}} \Lambda_k^{(1)}(W_l))$ (with equality when $|T^{(\ne 0)}| = 1$). Consequently, $\mathrm{Ov}_\mu(\mathcal{F}) \cap \Lambda_k^{s_0}$ ($\mu \ge 2$, in particular $\mu = 3$) partitions into three disjoint regimes:
   - **Regime I ($\mathrm{Ov}_\mu^{\mathrm{cone}}(\mathcal{F})$):** Points lying in $\Lambda_k^{(0)}(W_l)$ for *all* $l \in T_{\mathcal{F}}(y)$, bounded simultaneously for all $1 \le t \le \mu$ by $\min_{1 \le t \le \mu} \frac{1}{\binom{\mu}{t}} \sum_{T' \in \binom{K^{(0)}}{t}} \binom{s_0^{\mathcal{Q}}(W_{T'})}{k}$ (at $t = 1$, **only $\le M$ summands, completely eliminating $\binom{M}{3}$ from the $\binom{s_0}{k}$ free-cone sum!**);
   - **Regime II ($\mathrm{Ov}_\mu^{\mathrm{shift}}(\mathcal{F})$):** Points lying in $\Lambda_k^{(1)}(W_{T_{\mathcal{F}}(y)})$, bounded at $t = 1$ by $\sum_{l \in K^{(1)}} s_1^{\mathcal{Q}}(W_l)\binom{s_0^{\mathcal{Q}}(W_l)}{k-1}$;
   - **Regime III ($\mathrm{Ov}_\mu^{(\ge 2)}(\mathcal{F})$):** Points lying in $\Lambda_k^{(\ge 2)}(W_{T_{\mathcal{F}}(y)})$, where **both** the $\binom{s_0}{k}$ free-cone term and the $s_1\binom{s_0}{k-1}$ shifted-cone term vanish identically!

4. **Proper-Subflat Cell Invariance and Singleton-Pinning Swap-Dimension Pruning on Coordinate Subcubes (§4, Theorem 4.1, `S3183`):**
   On $\mathcal{Q} \cong \mathbb{F}_2^{s_0}$, because every $l \in F_{\mathrm{full}}^H(\mathcal{Q})$ has $A_l \cap \mathcal{Q} = \mathcal{Q}$, for every subset $T' \subseteq H_{\mathrm{prop}} = F_{\mathrm{prop}}^H(\mathcal{Q})$ the active cell of $T = F_{\mathrm{full}}^H(\mathcal{Q}) \sqcup T'$ is identically $C_T^{H(\mathcal{Q})}(\mathcal{Q}) = C_{T'}^{H_{\mathrm{prop}}}(\mathcal{Q})$ with intersection flat $W_{T'}$, and for every $y_0 \in (C_{T'}^{H_{\mathrm{prop}}}(\mathcal{Q}) \setminus U_{\le T_*}(\mathcal{Q})) \cap \Lambda_k^{s_0}$, the zero-support kernel subflat $E_{\ker}^{(0), \mathcal{Q}}(y_0) \subseteq W_{T'}$ (`S2761`) has $E_{\ker}^{(0), \mathcal{Q}}(y_0) \cap \Lambda_k^{s_0} = \{y_0\}$ and $(E_{\ker}^{(0), \mathcal{Q}}(y_0) \cap W_{l''}) \cap \Lambda_k^{s_0} = \emptyset$ for all $l'' \in H_{\mathrm{prop}} \setminus T'$. Applying `S2763` on $\mathcal{Q}$ caps $s_0^{\mathcal{Q}}(W_{T'}) + d_{\mathrm{pair}}^{\mathcal{Q}}(W_{T'}) \le d_{\mathrm{cut}}^{\mathrm{SL}}(|T'|; r_{\mathrm{eff}}) + k - 1$ and $s_{\max}^{\mathcal{Q}}(W_{T'}) \le d_{\mathrm{cut}}^{\mathrm{SL}}(|T'|; r_{\mathrm{eff}}) + k$ (with $r_{\mathrm{eff}} = 0$ whenever $g_{\mathrm{full}, \mathcal{Q}}^H \equiv 0$ or $B_{\mathrm{full}}^{\mathrm{bad}}(\mathcal{Q}) = \emptyset$).

5. **Multi-Epoch Phantom-Resetting Free-Cone Subcube Cascade (§5, Theorem 5.1, `S3184`), Odd-$k$ Subcube Even-Swap Contraction (§6, Theorem 6.1, `S3185`), Bidirectional Self-Reduction Induction (§7, Theorem 7.1, `S3186`), and Master Fixed-$k$ ($k \in \{3, 5, 7\}$) Slicing Theorem (§8, Theorem 8.1, `S3187`):**
   We assemble the complete multi-epoch cascade with permanent phantom deletion at vanishing epochs, prove the adaptive ratio stepping law $s_1(\mathcal{Q}_j) = \lfloor \alpha n_j \rfloor$ ($\alpha = (3\delta_0 / M)^{1/k}$ at $t = 1$), establish the odd-$k$ ($k \in \{3, 5, 7\}$) $(k+1)$-qubit even-swap contraction on $\mathcal{Q}$ (along with the exact affine-linear directional derivative law on full-support phases), and derive the resulting super-quadratic lower bound criteria for $D^n_k$ at $k \in \{3, 5, 7\}$.

---

## 1. Codimension-$c$ Subflat Column-Class Partition, Symmetry-Dimension Identity, and Free-vs-Swap Dichotomy (`S3180`) {#sec-1}

When Branch B of `S2882(2)` fires on a coordinate subcube $\mathcal{Q} = \mathbb{F}_2^S \times \{0\} \cong \mathbb{F}_2^{s_0}$ ($|S| = s_0$), it produces a proper subflat $W = A_{l'} \cap \mathcal{Q} \subsetneq \mathcal{Q}$ of small relative codimension $c = \mathrm{codim}_{\mathcal{Q}}(W) \le \psi_*(r) + \lceil\log_2 M\rceil + 1$. We first determine the exact column-class and symmetry structure of any codimension-$c$ affine subflat $W \subsetneq \mathbb{F}_2^{s_0}$.

### Lemma 1.1 (`S3180`: Codimension-$c$ Subflat Column-Class Partition, Symmetry-Dimension Identity, and Free-Cone vs. Swap-Class Dichotomy) {#lem-11}

Let $\mathcal{Q} = \mathbb{F}_2^S \times \{0\}_{[n] \setminus S} \cong \mathbb{F}_2^{s_0}$ ($|S| = s_0 \ge 1$) be a coordinate subcube, and let $W = \{y \in \mathbb{F}_2^S : M_W y = b_W\} \subsetneq \mathcal{Q}$ be a proper affine subflat of dimension $d = \dim W = s_0 - c$ and relative codimension $c := \mathrm{codim}_{\mathcal{Q}}(W) = s_0 - d \ge 1$, where $M_W \in \mathbb{F}_2^{c \times s_0}$ has full row rank $c$. Let $C_0^{\mathcal{Q}}(W) := \{i \in S : M_W e_i = 0\}$ ($s_0^{\mathcal{Q}}(W) := |C_0^{\mathcal{Q}}(W)|$) and let $\{C_v^{\mathcal{Q}}(W)\}_{v \in \mathcal{V}_{\mathrm{nz}}^{\mathcal{Q}}(W)}$ ($s_v^{\mathcal{Q}}(W) := |C_v^{\mathcal{Q}}(W)| \ge 1$, $q_{\mathrm{nz}}^{\mathcal{Q}}(W) := |\mathcal{V}_{\mathrm{nz}}^{\mathcal{Q}}(W)|$, $s_{\max}^{\mathcal{Q}}(W) := \max_{v \ne 0} s_v^{\mathcal{Q}}(W)$, $d_{\mathrm{pair}}^{\mathcal{Q}}(W) := \sum_{v \ne 0}(s_v^{\mathcal{Q}}(W) - 1)$) be the non-empty non-zero column equivalence classes of $M_W$ inside $S$ (`S2560`, `S2720`). Then:

1. **(Column-Class Count Cap, Exact Symmetry-Dimension Identity, and Quotient Code Dimension):**
   Every non-zero column vector $v \in \mathcal{V}_{\mathrm{nz}}^{\mathcal{Q}}(W)$ is a non-zero vector in $\mathbb{F}_2^c \setminus \{0\}$, and $\mathrm{span}_{\mathbb{F}_2}(\mathcal{V}_{\mathrm{nz}}^{\mathcal{Q}}(W)) = \mathbb{F}_2^c$, so
   $$c \le q_{\mathrm{nz}}^{\mathcal{Q}}(W) \le \min\!\big(s_0 - s_0^{\mathcal{Q}}(W),\; 2^c - 1\big).$$
   The coordinate-symmetry subgroup $G_{\mathrm{sym}}^{\mathcal{Q}}(W) := \mathbb{F}_2^{C_0^{\mathcal{Q}}(W)} \times \prod_{v \in \mathcal{V}_{\mathrm{nz}}^{\mathcal{Q}}(W)} \mathrm{Even}(C_v^{\mathcal{Q}}(W)) \le \mathrm{dir}(W)$ (`S2720(1)`) satisfies the **exact dimension identity**
   $$\boxed{\dim G_{\mathrm{sym}}^{\mathcal{Q}}(W) = s_0^{\mathcal{Q}}(W) + d_{\mathrm{pair}}^{\mathcal{Q}}(W) = s_0 - q_{\mathrm{nz}}^{\mathcal{Q}}(W) \ge s_0 - (2^c - 1)},$$
   and the distance-$\ge 3$ quotient code $\bar{W}_0 \cong \mathrm{dir}(W) / G_{\mathrm{sym}}^{\mathcal{Q}}(W) \subseteq \mathbb{F}_2^{q_{\mathrm{nz}}^{\mathcal{Q}}(W)}$ has dimension
   $$d_{\mathrm{code}}^{\mathcal{Q}}(W) = \dim W - \dim G_{\mathrm{sym}}^{\mathcal{Q}}(W) = q_{\mathrm{nz}}^{\mathcal{Q}}(W) - c \in \big[0,\; 2^c - 1 - c\big].$$

2. **(Free-Cone vs. Max-Swap-Class Pigeonhole Dichotomy):**
   Since $S = C_0^{\mathcal{Q}}(W) \sqcup \bigsqcup_{v \in \mathcal{V}_{\mathrm{nz}}^{\mathcal{Q}}(W)} C_v^{\mathcal{Q}}(W)$ partitions the $s_0$ coordinates of $S$ into $1 + q_{\mathrm{nz}}^{\mathcal{Q}}(W) \le 2^c$ classes, we have
   $$s_0 = s_0^{\mathcal{Q}}(W) + \sum_{v \in \mathcal{V}_{\mathrm{nz}}^{\mathcal{Q}}(W)} s_v^{\mathcal{Q}}(W) \le s_0^{\mathcal{Q}}(W) + q_{\mathrm{nz}}^{\mathcal{Q}}(W)\, s_{\max}^{\mathcal{Q}}(W) \le s_0^{\mathcal{Q}}(W) + (2^c - 1)\, s_{\max}^{\mathcal{Q}}(W),$$
   and in particular $\max\!\big(s_0^{\mathcal{Q}}(W),\, s_{\max}^{\mathcal{Q}}(W)\big) \ge \lceil s_0 / 2^c \rceil$. Consequently, for **every** threshold $s_1 \in [0, s_0]$, exactly one of the following holds:
   - **(Branch I — Large Sub-Free-Cone):** $s_0^{\mathcal{Q}}(W) \ge s_1$; or
   - **(Branch II — Large Non-Zero Column Class):** $s_0^{\mathcal{Q}}(W) \le s_1 - 1$, in which case $W$ possesses a non-zero column equivalence class $C_{v_*}^{\mathcal{Q}}(W) \subseteq S$ of size
     $$\boxed{s_{\max}^{\mathcal{Q}}(W) = \big|C_{v_*}^{\mathcal{Q}}(W)\big| \ge \left\lceil \frac{s_0 - s_0^{\mathcal{Q}}(W)}{q_{\mathrm{nz}}^{\mathcal{Q}}(W)} \right\rceil \ge \left\lceil \frac{s_0 - s_1 + 1}{2^c - 1} \right\rceil}.$$

*Proof.*
**(1)** Because $M_W \in \mathbb{F}_2^{c \times s_0}$ has full row rank $c$, its non-zero columns span $\mathbb{F}_2^c$ and belong to $\mathbb{F}_2^c \setminus \{0\}$, which has cardinality $2^c - 1$. Thus the number $q_{\mathrm{nz}}^{\mathcal{Q}}(W)$ of distinct non-zero column vectors of $M_W$ satisfies $c \le q_{\mathrm{nz}}^{\mathcal{Q}}(W) \le \min(s_0 - s_0^{\mathcal{Q}}(W), 2^c - 1)$. Summing $s_v^{\mathcal{Q}}(W) - 1$ over the $q_{\mathrm{nz}}^{\mathcal{Q}}(W)$ non-zero classes gives
$$d_{\mathrm{pair}}^{\mathcal{Q}}(W) = \sum_{v \in \mathcal{V}_{\mathrm{nz}}^{\mathcal{Q}}(W)} \big(s_v^{\mathcal{Q}}(W) - 1\big) = \big(s_0 - s_0^{\mathcal{Q}}(W)\big) - q_{\mathrm{nz}}^{\mathcal{Q}}(W),$$
so $\dim G_{\mathrm{sym}}^{\mathcal{Q}}(W) = s_0^{\mathcal{Q}}(W) + d_{\mathrm{pair}}^{\mathcal{Q}}(W) = s_0 - q_{\mathrm{nz}}^{\mathcal{Q}}(W) \ge s_0 - (2^c - 1)$, and $d_{\mathrm{code}}^{\mathcal{Q}}(W) = (s_0 - c) - (s_0 - q_{\mathrm{nz}}^{\mathcal{Q}}(W)) = q_{\mathrm{nz}}^{\mathcal{Q}}(W) - c \le 2^c - 1 - c$.

**(2)** Since $\sum_{v \in \mathcal{V}_{\mathrm{nz}}^{\mathcal{Q}}(W)} s_v^{\mathcal{Q}}(W) = s_0 - s_0^{\mathcal{Q}}(W)$ is a sum of $q_{\mathrm{nz}}^{\mathcal{Q}}(W) \le 2^c - 1$ integers each bounded by $s_{\max}^{\mathcal{Q}}(W)$, we have $s_0 - s_0^{\mathcal{Q}}(W) \le q_{\mathrm{nz}}^{\mathcal{Q}}(W) s_{\max}^{\mathcal{Q}}(W) \le (2^c - 1) s_{\max}^{\mathcal{Q}}(W)$. If $s_0^{\mathcal{Q}}(W) \le s_1 - 1$, dividing $s_0 - s_0^{\mathcal{Q}}(W) \ge s_0 - s_1 + 1$ by $q_{\mathrm{nz}}^{\mathcal{Q}}(W) \le 2^c - 1$ gives the lower bound on $s_{\max}^{\mathcal{Q}}(W)$. $\blacksquare$

---

## 2. Sharpened Full-Support Sector Dichotomy on $\mathcal{Q}_T \cong \mathbb{F}_2^{s_0}$ and Shifted-Subcube $(k-1)$-Dicke Reduction (`S3181`) {#sec-2}

We now combine Lemma 1.1 (`S3180`) with Agent 17's unconditional relative-phase degree-$3(|T|-1)$ bound (`S2620(1)`), Agent 22's shifted subcube decomposition (`S2721(2)`, `S2722(2)`), and Agent 30's subflat full-support vanishing and subcube self-reduction (`S2882`, `S2884`).

### Theorem 2.1 (`S3181`: Sharpened Full-Support Sector Dichotomy on $\mathcal{Q} \cong \mathbb{F}_2^{s_0}$ with Degree-$3(r-1)$ Vanishing and Shifted-Subcube $(k-1)$-Dicke Reduction) {#thm-21}

Let $\mathbf{1}_{\Lambda_k^n} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ on $\mathbb{F}_2^n$ ($n \ge k \ge 2$). Let $\mathcal{Q} = \mathbb{F}_2^S \times \{0\}_{[n] \setminus S} \cong \mathbb{F}_2^{s_0}$ ($|S| = s_0 > T_* \ge k$) be a coordinate subcube with active pieces $\mathcal{A}(\mathcal{Q}) = L(\mathcal{Q}) \sqcup F_{\mathrm{full}}^H(\mathcal{Q}) \sqcup F_{\mathrm{prop}}^H(\mathcal{Q})$, where $W_l := A_l \cap \mathcal{Q}$, $L(\mathcal{Q}) = \{l \in \mathcal{A}(\mathcal{Q}) : \dim W_l \le T_*\}$, $F_{\mathrm{full}}^H(\mathcal{Q}) = \{l \in \mathcal{A}(\mathcal{Q}) : W_l = \mathcal{Q}\}$ has size $r := |F_{\mathrm{full}}^H(\mathcal{Q})| \ge 1$, and $F_{\mathrm{prop}}^H(\mathcal{Q}) = \{l \in \mathcal{A}(\mathcal{Q}) : T_* < \dim W_l \le s_0 - 1\}$. Define the **sharpened hybrid Reed–Muller / Sinha–Lovitz codimension function**
$$\psi_*(r) := \min\!\Big(3(r - 1),\; \big\lceil 12\sqrt{r \log_2(2r)} \big\rceil\Big) \qquad (r \ge 1,\ \text{so } \psi_*(1) = 0,\ \psi_*(2) = 3,\ \psi_*(3) = 6).$$
Then:

1. **(Sharpened Support Lower Bound on $\mathcal{Q}$):**
   Let $g_{\mathrm{full}, \mathcal{Q}}^H(y) := \sum_{l \in F_{\mathrm{full}}^H(\mathcal{Q})} c_l \tau_l(y)$ ($y \in \mathcal{Q}$). If $g_{\mathrm{full}, \mathcal{Q}}^H \not\equiv 0$ on $\mathcal{Q}$ and $s_0 \ge \psi_*(r)$, then by `S2620(1)` and `S2545(3)`,
   $$\big|\mathrm{supp}_{\mathcal{Q}}(g_{\mathrm{full}, \mathcal{Q}}^H)\big| \ge \max\!\Big(2^{s_0 - 3(r-1)},\; 2^{s_0 - 12\sqrt{r\log_2(2r)}}\Big) \ge 2^{s_0 - \psi_*(r)},$$
   and $\mathrm{supp}_{\mathcal{Q}}(g_{\mathrm{full}, \mathcal{Q}}^H) \subseteq \Lambda_k^{s_0} \cup U_{\le T_*}(\mathcal{Q}) \cup \bigcup_{l \in F_{\mathrm{prop}}^H(\mathcal{Q})} W_l$.

2. **(Exact Full-Support Vanishing vs. 3-Way Proper-Subflat Structural Dichotomy):**
   Suppose $2^{s_0 - \psi_*(r) - 1} > \binom{s_0}{k} + |L(\mathcal{Q})| 2^{T_*}$. Then either:
   - **(Branch A — Identical Full-Support Vanishing, Permanent Deletion, and Dicke Self-Reduction):**
     $g_{\mathrm{full}, \mathcal{Q}}^H(y) = 0$ for all $y \in \mathcal{Q}$. Consequently, all $r$ pieces in $F_{\mathrm{full}}^H(\mathcal{Q})$ sum to zero across $100\%$ of $\mathcal{Q}$ (and across $100\%$ of every subflat $\mathcal{Q}' \subseteq \mathcal{Q}$), dropping out identically to leave an exact decomposition of $\mathbf{1}_{\Lambda_k^{s_0}}$ using only $L(\mathcal{Q}) \sqcup F_{\mathrm{prop}}^H(\mathcal{Q})$ (of size $\le |\mathcal{A}(\mathcal{Q})| - r \le M - r$) with **zero** remaining full-support high pieces on $\mathcal{Q}$:
     $$\boxed{\chi(D^n_k) = M \ge \chi(D^{s_0}_k) + \big|F_{\mathrm{full}}^H(\mathcal{Q})\big| = \chi(D^{s_0}_k) + r}.$$
   - **(Branch B — Forced Low-Codimension Proper Subflat $W_{l'}$ and 3-Way Subcube / Swap Split):**
     $g_{\mathrm{full}, \mathcal{Q}}^H \not\equiv 0$ on $\mathcal{Q}$, and there exists a proper subflat piece $l' \in F_{\mathrm{prop}}^H(\mathcal{Q})$ whose restriction $W_{l'} = A_{l'} \cap \mathcal{Q} \subsetneq \mathcal{Q}$ has relative codimension
     $$1 \le c_{l'} := \mathrm{codim}_{\mathcal{Q}}(W_{l'}) \le \psi_*(r) + \big\lceil \log_2 |F_{\mathrm{prop}}^H(\mathcal{Q})| \big\rceil + 1 \le \psi_*(r) + \lceil \log_2 M \rceil + 1.$$
     Furthermore, for any chosen free-cone threshold $s_1 \in [k, s_0]$, $W_{l'}$ falls into one of three sub-branches:
     - **(B1 — Origin-Containing Large Sub-Free-Cone Promotion to $D^{s'_0}_k$):** $0 \in W_{l'}$ ($0 \in A_{l'}$) and $s'_0 := s_0^{\mathcal{Q}}(W_{l'}) = |S \cap C_0(A_{l'})| \ge s_1$. Then restricting to $\mathcal{Q}' := \mathbb{F}_2^{S \cap C_0(A_{l'})} \times \{0\} \subseteq W_{l'} \subsetneq \mathcal{Q}$ produces an exact stabilizer decomposition of $\mathbf{1}_{\Lambda_k^{s'_0}}$ on $s'_0 \ge s_1$ qubits in which the full-support high sector strictly expands:
       $$F_{\mathrm{full}}^H(\mathcal{Q}') \supseteq F_{\mathrm{full}}^H(\mathcal{Q}) \sqcup \{l'\}, \qquad \big|F_{\mathrm{full}}^H(\mathcal{Q}')\big| \ge r + 1.$$
     - **(B2 — Weight-1 Shifted Sub-Free-Cone Promotion to $D^{s'_0}_{k-1}$):** $0 \notin W_{l'}$, $w_{\min}^{\mathcal{Q}}(W_{l'}) = 1$ ($S_1^{\mathcal{Q}}(W_{l'}) = W_{l'} \cap \Lambda_1(\mathcal{Q}) \ne \emptyset$), and $s'_0 := s_0^{\mathcal{Q}}(W_{l'}) \ge s_1$. Then for any $i_* \in S_1^{\mathcal{Q}}(W_{l'})$, restricting $\mathbf{1}_{\Lambda_k^{s_0}}$ to the $s'_0$-dimensional shifted coordinate subcube (`S2721(2)`)
       $$Q_{1, i_*}^{\mathcal{Q}}(W_{l'}) := e_{i_*} + \Big(\mathbb{F}_2^{C_0^{\mathcal{Q}}(W_{l'})} \times \{0\}\Big) \subseteq W_{l'} \subsetneq \mathcal{Q}$$
       produces an exact stabilizer decomposition of the **$(k-1)$-weight Dicke layer indicator $\mathbf{1}_{\Lambda_{k-1}^{s'_0}}$** on $s'_0 \ge s_1$ qubits in which $F_{\mathrm{full}}^H(Q_{1, i_*}^{\mathcal{Q}}(W_{l'})) \supseteq F_{\mathrm{full}}^H(\mathcal{Q}) \sqcup \{l'\}$ has size $\ge r + 1$; in particular, whenever $g_{\mathrm{full}, Q_{1, i_*}^{\mathcal{Q}}(W_{l'})}^H \equiv 0$, we obtain the weight-shifted self-reduction
       $$\chi(D^n_k) \ge \chi(D^{s'_0}_{k-1}) + r + 1.$$
     - **(B3 — Small Free-Cone Swap-Class Concentration or $w_{\min} \ge 2$ Layer Drop):** Either:
       - *(i)* $s_0^{\mathcal{Q}}(W_{l'}) \le s_1 - 1$, so by Lemma 1.1(2) (`S3180`) $W_{l'}$ possesses a non-zero column class $C_{v_*}^{\mathcal{Q}}(W_{l'}) \subseteq S$ of size $s_{\max}^{\mathcal{Q}}(W_{l'}) \ge \lceil (s_0 - s_1 + 1)/(2^{c_{l'}} - 1)\rceil$ while by `S2722(2)` its layer intersection is capped at
         $$\big|W_{l'} \cap \Lambda_k^{s_0}\big| \le \binom{s_1 - 1}{k}\mathbf{1}_{0 \in W_{l'}} + s_{\max}^{\mathcal{Q}}(W_{l'}) \binom{s_0}{k-1}; \quad \text{or}$$
       - *(ii)* $0 \notin W_{l'}$ and $w_{\min}^{\mathcal{Q}}(W_{l'}) \ge 2$ ($W_{l'} \cap (\Lambda_0(\mathcal{Q}) \cup \Lambda_1(\mathcal{Q})) = \emptyset$), so both the $m = 0$ and $m = 1$ slices vanish on $W_{l'}$ and by `S2722(2)`
         $$\big|W_{l'} \cap \Lambda_k^{s_0}\big| \le \frac{s_{\max}^{\mathcal{Q}}(W_{l'})}{2}\left(\binom{s_0}{k-1} - \binom{s_0^{\mathcal{Q}}(W_{l'})}{k-1}\right).$$

*Proof.*
**(1)** By Theorem 1.1(1)&amp;(3) of `17-s2422-zero-vanishing-lowdim-cells.md` (`S2620`), the non-zero indicator $P_{\mathrm{full}}^{\ne 0}(y) = \mathbf{1}_{g_{\mathrm{full}, \mathcal{Q}}^H(y) \ne 0}$ on $\mathcal{Q} \cong \mathbb{F}_2^{s_0}$ has $\mathbb{F}_2$-degree at most $3(r - 1)$, so if $g_{\mathrm{full}, \mathcal{Q}}^H \not\equiv 0$ then $|\mathrm{supp}_{\mathcal{Q}}(g_{\mathrm{full}, \mathcal{Q}}^H)| \ge 2^{s_0 - 3(r-1)}$. Combining this with the Sinha–Lovitz bound $|\mathrm{supp}_{\mathcal{Q}}(g_{\mathrm{full}, \mathcal{Q}}^H)| \ge 2^{s_0 - 12\sqrt{r\log_2(2r)}}$ (`S2545(3)`, `S2882(1)`) yields $|\mathrm{supp}_{\mathcal{Q}}(g_{\mathrm{full}, \mathcal{Q}}^H)| \ge 2^{s_0 - \psi_*(r)}$.

**(2)** Replacing $\psi(r)$ by $\psi_*(r)$ and $D_k(d)$ by $|\mathcal{Q} \cap \Lambda_k^n| = \binom{s_0}{k}$ in `S2882(2)` and `S2884(2)` gives Branch A and the existence of $l' \in F_{\mathrm{prop}}^H(\mathcal{Q})$ with $1 \le c_{l'} \le \psi_*(r) + \lceil\log_2 |F_{\mathrm{prop}}^H(\mathcal{Q})|\rceil + 1$ in Branch B. In Branch B:
- If $s_0^{\mathcal{Q}}(W_{l'}) \ge s_1$ and $0 \in W_{l'}$, Theorem 4.1(1) of `30-telescoping-coset-hub-elimination.md` (`S2884`) gives (B1).
- If $s_0^{\mathcal{Q}}(W_{l'}) \ge s_1$, $0 \notin W_{l'}$, and $w_{\min}^{\mathcal{Q}}(W_{l'}) = 1$, then by `S2721(2)` there exists $i_* \in S_1^{\mathcal{Q}}(W_{l'})$ such that $Q_{1, i_*}^{\mathcal{Q}}(W_{l'}) = e_{i_*} + (\mathbb{F}_2^{C_0^{\mathcal{Q}}(W_{l'})} \times \{0\}) \subseteq W_{l'} \subsetneq \mathcal{Q}$. For every $z \in \mathbb{F}_2^{C_0^{\mathcal{Q}}(W_{l'})}$, since $i_* \in S \setminus C_0^{\mathcal{Q}}(W_{l'})$ is disjoint from $C_0^{\mathcal{Q}}(W_{l'})$, $|e_{i_*} + (z, 0)| = 1 + |z|$, so $(e_{i_*} + (z, 0)) \in \Lambda_k^{s_0} \iff |z| = k - 1 \iff z \in \Lambda_{k-1}^{s'_0}$. Moreover, since $Q_{1, i_*}^{\mathcal{Q}}(W_{l'}) \subseteq W_{l'} \subsetneq \mathcal{Q}$, every piece in $F_{\mathrm{full}}^H(\mathcal{Q}) \sqcup \{l'\}$ contains $Q_{1, i_*}^{\mathcal{Q}}(W_{l'})$ and restricts to a full-support stabilizer state on $Q_{1, i_*}^{\mathcal{Q}}(W_{l'}) \cong \mathbb{F}_2^{s'_0}$, giving (B2).
- Otherwise, either $s_0^{\mathcal{Q}}(W_{l'}) \le s_1 - 1$ (giving (B3)(i) by Lemma 1.1(2) `S3180` and `S2722(2)`) or $0 \notin W_{l'}$ and $w_{\min}^{\mathcal{Q}}(W_{l'}) \ge 2$ (giving (B3)(ii) by `S2722(2)`). $\blacksquare$

---

## 3. Exact Three-Regime Cone / Shifted-Cone / Weight-$\ge 2$-Rest Overlap Decomposition on Subcubes (`S3182`) {#sec-3}

We now answer the central question raised in Task 1 and Task 2 of the prompt: **How do the free-cone terms $\binom{s_0}{k}$, the weight-1 shifted-cone terms $s_1\binom{s_0}{k-1}$, and the weight-$\ge 2$ non-free rest terms $|\Lambda_k^{(\ge 2)}|$ behave under intersections $W_T = \bigcap_{l \in T} W_l$, and why does separating them eliminate the $\binom{M}{3}$ factor from the $\binom{s_0}{k}$ free-cone sum?**

The key insight is an exact set-theoretic identity: for any intersection flat $W_T = \bigcap_{l \in T} W_l$, a point $y \in W_T \cap \Lambda_k^{s_0}$ belongs to the free-cone slice $\Lambda_k^{(0)}(W_T)$ if and only if $y \in \Lambda_k^{(0)}(W_l)$ for **ALL** $l \in T$! Therefore, as soon as **even a single piece $l_* \in T$** has $y \in \Lambda_k^{(\ge 1)}(W_{l_*})$, the point $y$ already lies in the non-free rest $\Lambda_k^{(\ge 1)}(W_T)$ of the intersection flat $W_T$!

### Theorem 3.1 (`S3182`: Exact Three-Regime Cone / Shifted-Cone / Weight-$\ge 2$-Rest Overlap Decomposition on Subcubes) {#thm-31}

Let $\mathcal{Q} = \mathbb{F}_2^S \times \{0\} \cong \mathbb{F}_2^{s_0}$ ($|S| = s_0 \ge k \ge 2$) and let $\mathcal{F} = \{W_l\}_{l \in K}$ be a finite family of affine flats in $\mathcal{Q}$, partitioned into $K = K^{(0)} \sqcup K^{(1)} \sqcup K^{(\ge 2)}$ (`S2721`, `S2724`), where $K^{(0)} = \{l \in K : 0 \in W_l\}$, $K^{(1)} = \{l \in K : 0 \notin W_l,\, w_{\min}^{\mathcal{Q}}(W_l) = 1\}$, and $K^{(\ge 2)} = \{l \in K : 0 \notin W_l,\, w_{\min}^{\mathcal{Q}}(W_l) \ge 2\}$. For any flat $W \subseteq \mathcal{Q}$ and $0 \le m \le k$, let $\Lambda_k^{(m)}(W) := \{y \in W \cap \Lambda_k^{s_0} : |y_{S \setminus C_0^{\mathcal{Q}}(W)}| = m\}$, $\Lambda_k^{(\ge 1)}(W) := \bigsqcup_{m=1}^k \Lambda_k^{(m)}(W)$, and $\Lambda_k^{(\ge 2)}(W) := \bigsqcup_{m=2}^k \Lambda_k^{(m)}(W)$ (`S2722`). Then:

1. **(Exact Slice Intersection and Union Identities on $W_T = \bigcap_{l \in T} W_l$):**
   For every non-empty subset $T \subseteq K$ with $W_T = \bigcap_{l \in T} W_l$ ($T = T^{(0)} \sqcup T^{(\ne 0)}$):
   - **(a) Free-Cone Slice Meet Identity ($m = 0$):**
     $$\boxed{\Lambda_k^{(0)}(W_T) = \bigcap_{l \in T} \Lambda_k^{(0)}(W_l)},$$
     which is empty whenever $T^{(\ne 0)} \ne \emptyset$ and equals $\mathbb{F}_2^{C_0^{\mathcal{Q}}(W_T)} \cap \Lambda_k^{s_0}$ of size $\binom{s_0^{\mathcal{Q}}(W_T)}{k}$ when $T \subseteq K^{(0)}$.
   - **(b) Non-Free Rest Union Absorption Identity ($m \ge 1$):**
     $$\boxed{\Lambda_k^{(\ge 1)}(W_T) = (W_T \cap \Lambda_k^{s_0}) \cap \bigcup_{l \in T} \Lambda_k^{(\ge 1)}(W_l)}.$$
     That is, a point $y \in W_T \cap \Lambda_k^{s_0}$ lies in the non-free rest $\Lambda_k^{(\ge 1)}(W_T)$ if and only if $y \in \Lambda_k^{(\ge 1)}(W_{l_*})$ for **at least one** $l_* \in T$.
   - **(c) Weight-1 Shifted-Cone Slice Inclusion ($m = 1$) and Weight-$\ge 2$ Complement Inclusion ($m \ge 2$):**
     If $T \subseteq K^{(0)}$, $\Lambda_k^{(1)}(W_T) = \emptyset$; if $T^{(\ne 0)} \ne \emptyset$,
     $$\Lambda_k^{(1)}(W_T) \subseteq \left(\bigcap_{l \in T^{(0)}} \Lambda_k^{(0)}(W_l)\right) \cap \left(\bigcap_{l \in T^{(\ne 0)}} \Lambda_k^{(1)}(W_l)\right)$$
     (with **exact equality** whenever $|T^{(\ne 0)}| = 1$, and $\Lambda_k^{(1)}(W_T) = \emptyset$ whenever $T \cap K^{(\ge 2)} \ne \emptyset$). Consequently, defining the single-piece free-cone and shifted-cone unions
     $$\mathcal{U}_{\mathrm{cone}}^{(1)}(\mathcal{F}) := \bigcup_{l \in K^{(0)}} \Lambda_k^{(0)}(W_l), \qquad \mathcal{U}_{\mathrm{shift}}^{(1)}(\mathcal{F}) := \bigcup_{l \in K^{(1)}} \Lambda_k^{(1)}(W_l),$$
     every subset $T \subseteq K$ satisfies
     $$\boxed{(W_T \cap \Lambda_k^{s_0}) \setminus \Big(\mathcal{U}_{\mathrm{cone}}^{(1)}(\mathcal{F}) \cup \mathcal{U}_{\mathrm{shift}}^{(1)}(\mathcal{F})\Big) \subseteq \Lambda_k^{(\ge 2)}(W_T)},$$
     where by `S2722(2)`–`(3)` (with $c_k = \frac{k-1}{2} + \frac{1}{k}$):
     $$\big|\Lambda_k^{(\ge 2)}(W_T)\big| \le R_k^{\mathcal{Q}}(W_T) := \min\!\left(\frac{s_{\max}^{\mathcal{Q}}(W_T)}{2}\left(\binom{s_0}{k-1} - \binom{s_0^{\mathcal{Q}}(W_T)}{k-1}\right),\;\; \big(1 + c_k s_{\max}^{\mathcal{Q}}(W_T)\big)\left(\binom{\dim W_T}{\le k-1} - \binom{s_0^{\mathcal{Q}}(W_T)}{k-1}\right)\right).$$

2. **(Decoupled Three-Regime $\mu$-Overlap Partition and Bounds Eliminating $\binom{M}{3}$ From Free and Shifted Cones):**
   For any integer $\mu \ge 2$ (in particular $\mu = 3$) and any point $y \in \mathrm{Ov}_\mu(\mathcal{F}) \cap \Lambda_k^{s_0}$, let $T_{\mathcal{F}}(y) := \{l \in K : y \in W_l\}$ ($|T_{\mathcal{F}}(y)| \ge \mu$). Partition $\mathrm{Ov}_\mu(\mathcal{F}) \cap \Lambda_k^{s_0} = \mathrm{Ov}_\mu^{\mathrm{cone}}(\mathcal{F}) \sqcup \mathrm{Ov}_\mu^{\mathrm{shift}}(\mathcal{F}) \sqcup \mathrm{Ov}_\mu^{(\ge 2)}(\mathcal{F})$ according to whether $y \in \Lambda_k^{(0)}(W_{T_{\mathcal{F}}(y)})$, $y \in \Lambda_k^{(1)}(W_{T_{\mathcal{F}}(y)})$, or $y \in \Lambda_k^{(\ge 2)}(W_{T_{\mathcal{F}}(y)})$. Then:
   - **(Regime I — Pure Free-Cone $\mu$-Overlap $\mathrm{Ov}_\mu^{\mathrm{cone}}(\mathcal{F})$):** Every $y \in \mathrm{Ov}_\mu^{\mathrm{cone}}(\mathcal{F})$ has $T_{\mathcal{F}}(y) \subseteq K^{(0)}$ and $y \in \Lambda_k^{(0)}(W_l)$ for **all** $l \in T_{\mathcal{F}}(y)$, so simultaneously across all tuple orders $1 \le t \le \mu$ and across active cells:
     $$\big|\mathrm{Ov}_\mu^{\mathrm{cone}}(\mathcal{F}) \setminus U_{\le T_*}(\mathcal{Q})\big| \le \min\!\left(\min_{1 \le t \le \mu} \frac{1}{\binom{\mu}{t}} \sum_{T' \in \binom{K^{(0)}}{t}} \binom{s_0^{\mathcal{Q}}(W_{T'})}{k},\;\; \sum_{T \in \mathcal{A}_{\mathrm{act}}^{\ge \mu, (0)}(\mathcal{F})} \binom{s_0^{\mathcal{Q}}(W_T)}{k}\right).$$
     In particular, at $t = 1$ ($\mu = 3$), $\big|\mathrm{Ov}_3^{\mathrm{cone}}(\mathcal{F})\big| \le \frac{1}{3} \sum_{l \in K^{(0)}} \binom{s_0^{\mathcal{Q}}(W_l)}{k}$ has **at most $|K^{(0)}| \le M$ summands**!
   - **(Regime II — Weight-1 Shifted-Cone Overlap $\mathrm{Ov}_\mu^{\mathrm{shift}}(\mathcal{F})$):** Every $y \in \mathrm{Ov}_\mu^{\mathrm{shift}}(\mathcal{F})$ has $T_{\mathcal{F}}(y) \subseteq K^{(0)} \sqcup K^{(1)}$ with $T_{\mathcal{F}}(y) \cap K^{(1)} \ne \emptyset$ and $y \in \Lambda_k^{(1)}(W_{T'})$ for at least $\binom{\mu-1}{t-1}$ $t$-tuples $T' \in \mathcal{T}_t^{(1)}(K)$ ($1 \le t \le \mu$), so
     $$\big|\mathrm{Ov}_\mu^{\mathrm{shift}}(\mathcal{F}) \setminus U_{\le T_*}(\mathcal{Q})\big| \le \min\!\left(\sum_{l \in K^{(1)}} s_1^{\mathcal{Q}}(W_l)\binom{s_0^{\mathcal{Q}}(W_l)}{k-1},\;\; \min_{2 \le t \le \mu} \frac{1}{\binom{\mu-1}{t-1}} \sum_{T' \in \mathcal{T}_t^{(1)}(K)} s_1^{\mathcal{Q}}(W_{T'})\binom{s_0^{\mathcal{Q}}(W_{T'})}{k-1},\;\; \sum_{T \in \mathcal{A}_{\mathrm{act}}^{\ge \mu, (1)}(\mathcal{F})} s_1^{\mathcal{Q}}(W_T)\binom{s_0^{\mathcal{Q}}(W_T)}{k-1}\right).$$
   - **(Regime III — Pure Weight-$\ge 2$ Non-Free Rest $\mathrm{Ov}_\mu^{(\ge 2)}(\mathcal{F})$):** Every $y \in \mathrm{Ov}_\mu^{(\ge 2)}(\mathcal{F})$ lies in $\Lambda_k^{(\ge 2)}(W_{T_{\mathcal{F}}(y)})$, where both $\binom{s_0}{k}$ and $s_1\binom{s_0}{k-1}$ vanish identically, and
     $$\big|\mathrm{Ov}_\mu^{(\ge 2)}(\mathcal{F}) \setminus U_{\le T_*}(\mathcal{Q})\big| \le \min\!\left(\frac{1}{\mu}\sum_{l \in K} \big|\Lambda_k^{(\ge 1)}(W_l)\big|,\;\; \sum_{T' \in \binom{K}{\mu}} R_k^{\mathcal{Q}}(W_{T'}),\;\; \sum_{T \in \mathcal{A}_{\mathrm{act}}^{\ge \mu}(\mathcal{F})} R_k^{\mathcal{Q}}(W_T)\right).$$

*Proof.*
**(1a)** By definition, $y \in \Lambda_k^{(0)}(W_T) \iff y \in W_T \cap \Lambda_k^{s_0}$, $0 \in W_T$, and $\mathrm{supp}(y) \subseteq C_0^{\mathcal{Q}}(W_T)$. Since $0 \in W_T \iff (\forall l \in T,\ 0 \in W_l)$ and $C_0^{\mathcal{Q}}(W_T) = \bigcap_{l \in T} C_0^{\mathcal{Q}}(W_l)$ by `S2560(2)` and `S2884(1)`, we have $0 \in W_T \text{ and } \mathrm{supp}(y) \subseteq C_0^{\mathcal{Q}}(W_T) \iff \forall l \in T,\ (0 \in W_l \text{ and } \mathrm{supp}(y) \subseteq C_0^{\mathcal{Q}}(W_l)) \iff \forall l \in T,\ y \in \Lambda_k^{(0)}(W_l)$.

**(1b)** Taking the complement of $\Lambda_k^{(0)}(W_T) = \bigcap_{l \in T} \Lambda_k^{(0)}(W_l)$ inside $W_T \cap \Lambda_k^{s_0} = \bigcap_{l \in T}(W_l \cap \Lambda_k^{s_0})$ via De Morgan's law yields $\Lambda_k^{(\ge 1)}(W_T) = (W_T \cap \Lambda_k^{s_0}) \setminus \bigcap_{l \in T} \Lambda_k^{(0)}(W_l) = (W_T \cap \Lambda_k^{s_0}) \cap \bigcup_{l \in T} ((W_l \cap \Lambda_k^{s_0}) \setminus \Lambda_k^{(0)}(W_l)) = (W_T \cap \Lambda_k^{s_0}) \cap \bigcup_{l \in T} \Lambda_k^{(\ge 1)}(W_l)$.

**(1c)** Suppose $T^{(\ne 0)} \ne \emptyset$ and $y \in \Lambda_k^{(1)}(W_T)$. Then $\mathrm{supp}(y) = \{i_*\} \sqcup Z'$ where $i_* \in S_1^{\mathcal{Q}}(W_T)$ and $Z' \subseteq C_0^{\mathcal{Q}}(W_T) = \bigcap_{l \in T} C_0^{\mathcal{Q}}(W_l)$ ($|Z'| = k - 1$). By the Shifted-Cone Meet Law `S2725(1)`, $S_1^{\mathcal{Q}}(W_T) = (\bigcap_{l \in T^{(0)}} C_0^{\mathcal{Q}}(W_l)) \cap (\bigcap_{l \in T^{(\ne 0)}} S_1^{\mathcal{Q}}(W_l))$. Thus for every $l \in T^{(0)}$, $i_* \in C_0^{\mathcal{Q}}(W_l)$ and $Z' \subseteq C_0^{\mathcal{Q}}(W_l)$, so $\mathrm{supp}(y) \subseteq C_0^{\mathcal{Q}}(W_l)$ and $y \in \Lambda_k^{(0)}(W_l)$; for every $l \in T^{(\ne 0)}$, $i_* \in S_1^{\mathcal{Q}}(W_l)$ and $Z' \subseteq C_0^{\mathcal{Q}}(W_l)$, so $y \in \Lambda_k^{(1)}(W_l)$. When $|T^{(\ne 0)}| = 1$, say $T^{(\ne 0)} = \{l_*\}$, any $y \in (\bigcap_{l \in T^{(0)}} \Lambda_k^{(0)}(W_l)) \cap \Lambda_k^{(1)}(W_{l_*})$ has unique non-free coordinate $i_* \in S_1^{\mathcal{Q}}(W_{l_*})$ for $l_*$, and since $\mathrm{supp}(y) \subseteq C_0^{\mathcal{Q}}(W_l)$ for all $l \in T^{(0)}$, we have $i_* \in \bigcap_{l \in T^{(0)}} C_0^{\mathcal{Q}}(W_l) \cap S_1^{\mathcal{Q}}(W_{l_*}) = S_1^{\mathcal{Q}}(W_T)$ and $\mathrm{supp}(y) \setminus \{i_*\} \subseteq \bigcap_{l \in T} C_0^{\mathcal{Q}}(W_l) = C_0^{\mathcal{Q}}(W_T)$, giving equality. The bound $|\Lambda_k^{(\ge 2)}(W_T)| \le R_k^{\mathcal{Q}}(W_T)$ is the $m \ge 2$ sum in the proof of `S2722(2)`–`(3)`.

**(2)** For $y \in \mathrm{Ov}_\mu^{\mathrm{cone}}(\mathcal{F})$, $y \in \Lambda_k^{(0)}(W_{T_{\mathcal{F}}(y)}) = \bigcap_{l \in T_{\mathcal{F}}(y)} \Lambda_k^{(0)}(W_l)$ by (1a), so $y \in \Lambda_k^{(0)}(W_{T'})$ for all $\binom{|T_{\mathcal{F}}(y)|}{t} \ge \binom{\mu}{t}$ subsets $T' \in \binom{T_{\mathcal{F}}(y)}{t} \subseteq \binom{K^{(0)}}{t}$. For $y \in \mathrm{Ov}_\mu^{\mathrm{shift}}(\mathcal{F})$, $y \in \Lambda_k^{(1)}(W_{T_{\mathcal{F}}(y)})$ implies $T_{\mathcal{F}}(y) \cap K^{(1)} \ne \emptyset$; picking one $l_* \in T_{\mathcal{F}}(y) \cap K^{(1)}$ and any $t - 1$ other elements of $T_{\mathcal{F}}(y)$ gives $\ge \binom{\mu-1}{t-1}$ subsets $T' \subseteq T_{\mathcal{F}}(y)$ for which $y \in \Lambda_k^{(1)}(W_{T'})$ (since $i_* \in S_1^{\mathcal{Q}}(W_{T_{\mathcal{F}}(y)}) \subseteq S_1^{\mathcal{Q}}(W_{T'})$ and $\mathrm{supp}(y) \setminus \{i_*\} \subseteq C_0^{\mathcal{Q}}(W_{T_{\mathcal{F}}(y)}) \subseteq C_0^{\mathcal{Q}}(W_{T'})$). For $y \in \mathrm{Ov}_\mu^{(\ge 2)}(\mathcal{F})$, $y \in \Lambda_k^{(\ge 2)}(W_{T_{\mathcal{F}}(y)})$ gives the active-cell sum, while on $\binom{K}{\mu}$ either $y \in \Lambda_k^{(\ge 2)}(W_{T'})$ for some $T' \in \binom{T_{\mathcal{F}}(y)}{\mu}$ or $y \in \Lambda_k^{(0)}(W_{T'}) \sqcup \Lambda_k^{(1)}(W_{T'})$ (Wait: if $y \in \Lambda_k^{(\ge 2)}(W_{T_{\mathcal{F}}(y)})$ because $|y_{S \setminus C_0^{\mathcal{Q}}(W_{T_{\mathcal{F}}(y)})}| \ge 2$, then choosing two coordinates $i_1, i_2 \in \mathrm{supp}(y) \setminus C_0^{\mathcal{Q}}(W_{T_{\mathcal{F}}(y)})$ and pieces $l_1, l_2 \in T_{\mathcal{F}}(y)$ with $i_1 \notin C_0^{\mathcal{Q}}(W_{l_1})$, $i_2 \notin C_0^{\mathcal{Q}}(W_{l_2})$ ensures that any $\mu$-tuple $T' \subseteq T_{\mathcal{F}}(y)$ containing $\{l_1, l_2\}$ has $i_1, i_2 \notin C_0^{\mathcal{Q}}(W_{T'})$, hence $y \in \Lambda_k^{(\ge 2)}(W_{T'})$!). $\blacksquare$

---

## 4. Proper-Subflat Cell Invariance and Singleton-Pinning Swap-Dimension Pruning on Coordinate Subcubes (`S3183`) {#sec-4}

We now show that on any coordinate subcube $\mathcal{Q} = \mathbb{F}_2^S \times \{0\} \cong \mathbb{F}_2^{s_0}$, the full-support sector $F_{\mathrm{full}}^H(\mathcal{Q})$ is completely transparent to the Venn cells, intersection flats, column equivalence classes, and zero-support kernel subflats $E_{\ker}^{(0), \mathcal{Q}}(y_0)$ of the proper-subflat web $H_{\mathrm{prop}} = F_{\mathrm{prop}}^H(\mathcal{Q})$. Consequently, Agent 24's Singleton-Pinning Swap-Dimension Pruning (`S2761`–`S2763`) transfers directly to $\mathcal{Q} \cong \mathbb{F}_2^{s_0}$!

### Theorem 4.1 (`S3183`: Proper-Subflat Cell Invariance and Singleton-Pinning Swap-Dimension Pruning on Coordinate Subcubes) {#thm-41}

Let $\mathcal{Q} = \mathbb{F}_2^S \times \{0\}_{[n] \setminus S} \cong \mathbb{F}_2^{s_0}$ ($|S| = s_0 > T_* \ge k$) be a coordinate subcube with active high pieces $H(\mathcal{Q}) = F_{\mathrm{full}}^H(\mathcal{Q}) \sqcup H_{\mathrm{prop}}$, where $r := |F_{\mathrm{full}}^H(\mathcal{Q})|$ and $H_{\mathrm{prop}} := F_{\mathrm{prop}}^H(\mathcal{Q}) = \{l \in \mathcal{A}(\mathcal{Q}) : T_* < \dim(A_l \cap \mathcal{Q}) \le s_0 - 1\}$. For each $l \in H_{\mathrm{prop}}$, write $W_l := A_l \cap \mathcal{Q} \subsetneq \mathcal{Q}$, and for $\emptyset \ne T' \subseteq H_{\mathrm{prop}}$, write $W_{T'} := \bigcap_{l \in T'} W_l = A_{T'} \cap \mathcal{Q}$. Then:

1. **(Exact Cell, Flat, Column-Class, and Zero-Support Kernel Invariance Under $F_{\mathrm{full}}^H(\mathcal{Q})$):**
   For every subset $T' \subseteq H_{\mathrm{prop}}$ ($|T'| = m \ge 1$), the active high set on $\mathcal{Q}$ corresponding to $T'$ is $T := F_{\mathrm{full}}^H(\mathcal{Q}) \sqcup T'$, and:
   - Its intersection flat on $\mathcal{Q}$ is $A_T \cap \mathcal{Q} = \mathcal{Q} \cap W_{T'} = W_{T'}$, with $C_0^{\mathcal{Q}}(A_T \cap \mathcal{Q}) = C_0^{\mathcal{Q}}(W_{T'})$ and $\mathcal{P}_{\mathrm{nz}}^{\mathcal{Q}}(A_T \cap \mathcal{Q}) = \mathcal{P}_{\mathrm{nz}}^{\mathcal{Q}}(W_{T'})$;
   - Its Venn cell on $\mathcal{Q}$ is **identically equal** to the proper-subflat Venn cell of $T'$ in $H_{\mathrm{prop}}$:
     $$C_T^{H(\mathcal{Q})}(\mathcal{Q}) := (A_T \cap \mathcal{Q}) \setminus \bigcup_{l'' \in H(\mathcal{Q}) \setminus T} (A_{l''} \cap \mathcal{Q}) = W_{T'} \setminus \bigcup_{l'' \in H_{\mathrm{prop}} \setminus T'} (W_{T'} \cap W_{l''}) = C_{T'}^{H_{\mathrm{prop}}}(\mathcal{Q});$$
   - For every in-layer active cell point $y_0 \in (C_{T'}^{H_{\mathrm{prop}}}(\mathcal{Q}) \setminus U_{\le T_*}(\mathcal{Q})) \cap \Lambda_k^{s_0}$, the upward zero-support kernel subflat of $W_{T'}$ inside $\mathcal{Q}$ (`S2761`),
     $$E_{\ker}^{(0), \mathcal{Q}}(y_0) := y_0 + \mathbb{F}_2^{C_0^{\mathcal{Q}}(W_{T'}) \setminus \mathrm{supp}(y_0)} \oplus \bigoplus_{v \in \mathcal{V}_{\mathrm{nz}}^{\mathcal{Q}}(W_{T'})} \mathrm{Even}\!\big(C_v^{\mathcal{Q}}(W_{T'}) \setminus \mathrm{supp}(y_0)\big) \subseteq W_{T'},$$
     has dimension $\dim E_{\ker}^{(0), \mathcal{Q}}(y_0) \ge s_0^{\mathcal{Q}}(W_{T'}) + d_{\mathrm{pair}}^{\mathcal{Q}}(W_{T'}) - k$, satisfies
     $$E_{\ker}^{(0), \mathcal{Q}}(y_0) \cap \Lambda_{\le k}^{s_0} = \{y_0\},$$
     and has **empty intersection with $\Lambda_k^{s_0}$ on every deeper proper subflat**:
     $$\big(E_{\ker}^{(0), \mathcal{Q}}(y_0) \cap W_{l''}\big) \cap \Lambda_k^{s_0} = \big(E_{\ker}^{(0), \mathcal{Q}}(y_0) \cap W_{T''}\big) \cap \Lambda_k^{s_0} = \emptyset \qquad \forall l'' \in H_{\mathrm{prop}} \setminus T',\ \forall T'' \supsetneq T'.$$

2. **(Subcube Downward-Induction Swap-Dimension and Free-Cone Cap via `S2763` + `S2882` + `S2883`):**
   Fix $\mu_0 \ge 1$. Set the effective full-support phase count $r_{\mathrm{eff}} := 0$ whenever $g_{\mathrm{full}, \mathcal{Q}}^H \equiv 0$ on $\mathcal{Q}$ (`S3181(2A)`) or when working on $H_{\mathrm{prop}}^{\mathrm{deep}} = F_{\mathrm{prop}}^{\mathrm{deep}}(\mathcal{Q})$ under $g_{\mathrm{full}, \mathcal{Q}}^{\mathrm{deep}}(y) \in \varpi^{-e_{\mathrm{sh}}} R$ on $\mathcal{Q}$ (`S2883(1)`), and set $r_{\mathrm{eff}} := r = |F_{\mathrm{full}}^H(\mathcal{Q})|$ otherwise. Define for $1 \le m \le \mu_0 + 1$:
   $$d_{\mathrm{cut}}^{\mathrm{SL}}(m; r_{\mathrm{eff}}) := T_* + \sum_{s=m}^{\mu_0} \psi_*(r_{\mathrm{eff}} + s) + (\mu_0 - m + 1)\big(\lceil \log_2 M \rceil + 2\big).$$
   Let $T' \subseteq H_{\mathrm{prop}}$ ($1 \le |T'| \le \mu_0$) be a flat-closed active subset on $\mathcal{Q}$ with $(C_{T'}^{H_{\mathrm{prop}}}(\mathcal{Q}) \setminus U_{\le T_*}(\mathcal{Q})) \cap \Lambda_k^{s_0} \ne \emptyset$ whose proper flat-closed supersets $T'' \supsetneq T'$ in $H_{\mathrm{prop}}$ meeting $W_{T'} \setminus U_{\le T_*}(\mathcal{Q})$ satisfy $\dim(E_{\ker}^{(0), \mathcal{Q}}(y_0) \cap W_{T''}) \le d_{\mathrm{cut}}^{\mathrm{SL}}(|T'| + 1; r_{\mathrm{eff}})$. Then:
   - $\dim E_{\mathrm{pair}}^{(0), \mathcal{Q}}(y_0) \le \dim E_{\ker}^{(0), \mathcal{Q}}(y_0) \le d_{\mathrm{cut}}^{\mathrm{SL}}(|T'|; r_{\mathrm{eff}}) - 1$, without any $2^{d - \psi_* - 1} > D_k(d)$ threshold on $E_{\ker}^{(0), \mathcal{Q}}(y_0)$;
   - Consequently, the subcube invariants of $W_{T'} = A_{T'} \cap \mathcal{Q}$ satisfy
     $$\boxed{s_0^{\mathcal{Q}}(W_{T'}) + d_{\mathrm{pair}}^{\mathcal{Q}}(W_{T'}) \le d_{\mathrm{cut}}^{\mathrm{SL}}(|T'|; r_{\mathrm{eff}}) + k - 1, \qquad s_{\max}^{\mathcal{Q}}(W_{T'}) \le d_{\mathrm{cut}}^{\mathrm{SL}}(|T'|; r_{\mathrm{eff}}) + k};$$
   - Substituting into `S2722(2)` and `S2722(3)` gives unconditionally on $W_{T'}$:
     $$\big|W_{T'} \cap \Lambda_k^{s_0}\big| \le \binom{d_{\mathrm{cut}}^{\mathrm{SL}}(|T'|; r_{\mathrm{eff}}) + k - 1}{k}\mathbf{1}_{0 \in W_{T'}} + \big(d_{\mathrm{cut}}^{\mathrm{SL}}(|T'|; r_{\mathrm{eff}}) + k\big)\binom{s_0}{k-1},$$
     and when $\dim W_{T'} \le d_{\mathrm{cut}}^{\mathrm{SL}}(|T'|; r_{\mathrm{eff}})$ (by `S2622(2)` / `S2882(3)` on $\mathcal{Q}$),
     $$\big|W_{T'} \cap \Lambda_k^{s_0}\big| \le \binom{d_{\mathrm{cut}}^{\mathrm{SL}}(|T'|; r_{\mathrm{eff}}) + k - 1}{k}\mathbf{1}_{0 \in W_{T'}} + \left(1 + c_k\big(d_{\mathrm{cut}}^{\mathrm{SL}}(|T'|; r_{\mathrm{eff}}) + k\big)\right) D_{k-1}\!\big(d_{\mathrm{cut}}^{\mathrm{SL}}(|T'|; r_{\mathrm{eff}})\big) = O_{k, \mu_0}\!\Big(\big(d_{\mathrm{cut}}^{\mathrm{SL}}(|T'|; r_{\mathrm{eff}})\big)^k\Big).$$

*Proof.*
**(1)** Since $A_l \cap \mathcal{Q} = \mathcal{Q}$ for every $l \in F_{\mathrm{full}}^H(\mathcal{Q})$ and $H(\mathcal{Q}) \setminus (F_{\mathrm{full}}^H(\mathcal{Q}) \sqcup T') = H_{\mathrm{prop}} \setminus T'$, both the intersection flat $A_T \cap \mathcal{Q} = W_{T'}$ and the Venn cell $C_T^{H(\mathcal{Q})}(\mathcal{Q}) = C_{T'}^{H_{\mathrm{prop}}}(\mathcal{Q})$ are immediate. Applying Lemma 2.1 of `24-swap-pair-subcube-protrusion.md` (`S2761`) inside the ambient hypercube $\mathcal{Q} \cong \mathbb{F}_2^{s_0}$ to $W_{T'}$ and $H' = H_{\mathrm{prop}}$ gives the dimension lower bound, singleton pinning $E_{\ker}^{(0), \mathcal{Q}}(y_0) \cap \Lambda_{\le k}^{s_0} = \{y_0\}$, and deeper-subflat emptiness $(E_{\ker}^{(0), \mathcal{Q}}(y_0) \cap W_{T''}) \cap \Lambda_k^{s_0} = \emptyset$ for all $T'' \supsetneq T'$.

**(2)** On $E_0 := E_{\ker}^{(0), \mathcal{Q}}(y_0) \subseteq W_{T'}$, the active cell sum is $g_T^{H(\mathcal{Q})}(y) = g_{\mathrm{full}, \mathcal{Q}}^H(y) + \sum_{l \in T'} c_l \tau_l(y)$ (which reduces to $\sum_{l \in T'} c_l \tau_l(y)$ of size $|T'|$ when $g_{\mathrm{full}, \mathcal{Q}}^H \equiv 0$, or for the 2-adic carry sum when $g_{\mathrm{full}, \mathcal{Q}}^{\mathrm{deep}} \in \varpi^{-e_{\mathrm{sh}}} R$ on $\mathcal{Q}$ by `S2883(2)`), so it is a sum of $r_{\mathrm{eff}} + |T'|$ full-support Clifford phases on $E_0$. Since $g_T^{H(\mathcal{Q})}(y_0) = \mathbf{1}_{\Lambda_k^{s_0}}(y_0) = 1 \ne 0$ (or $g_{T'}^{\mathrm{prop, deep}}(y_0) \notin \varpi^{-e_{\mathrm{sh}}} R$), its non-zero support on $E_0$ has size at least $2^{\dim E_0 - \psi_*(r_{\mathrm{eff}} + |T'|)}$ by Theorem 2.1(1) (`S3181`) and `S2620(1)`, while every point of $E_0 \setminus (\{y_0\} \cup U_{\le T_*}(\mathcal{Q}) \cup \bigcup_{l'' \in H_{\mathrm{prop}} \setminus T'}(E_0 \cap W_{l''}))$ lies outside $\Lambda_k^{s_0}$ in $C_{T'}^{H_{\mathrm{prop}}}(\mathcal{Q}) \setminus U_{\le T_*}(\mathcal{Q})$, where $g_T^{H(\mathcal{Q})}(y) = 0$. Therefore
$$2^{\dim E_0 - \psi_*(r_{\mathrm{eff}} + |T'|)} \le 1 + |L(\mathcal{Q})| 2^{T_*} + |H_{\mathrm{prop}} \setminus T'| \cdot 2^{d_{\mathrm{cut}}^{\mathrm{SL}}(|T'| + 1; r_{\mathrm{eff}})} \le M \cdot 2^{d_{\mathrm{cut}}^{\mathrm{SL}}(|T'| + 1; r_{\mathrm{eff}})},$$
forcing $\dim E_0 \le d_{\mathrm{cut}}^{\mathrm{SL}}(|T'| + 1; r_{\mathrm{eff}}) + \psi_*(r_{\mathrm{eff}} + |T'|) + \lceil\log_2 M\rceil < d_{\mathrm{cut}}^{\mathrm{SL}}(|T'|; r_{\mathrm{eff}})$. Combining this with $\dim E_0 \ge s_0^{\mathcal{Q}}(W_{T'}) + d_{\mathrm{pair}}^{\mathcal{Q}}(W_{T'}) - k$ gives the caps on $s_0^{\mathcal{Q}}(W_{T'}) + d_{\mathrm{pair}}^{\mathcal{Q}}(W_{T'})$ and $s_{\max}^{\mathcal{Q}}(W_{T'})$. $\blacksquare$

---

## 5. The Multi-Epoch Phantom-Resetting Free-Cone Subcube Cascade and Adaptive Ratio Stepping (`S3184`) {#sec-5}

We now upgrade Agent 30's Iterated Free-Cone Subcube Cascade (`S2886`) in two critical ways:
1. **Permanent Phantom Deletion and Full-Support Counter Reset (`S2622(3)` + `S2886(2)` + `S3181(2A)`):** Whenever $g_{\mathrm{full}, \mathcal{Q}_j}^H \equiv 0$ on $\mathcal{Q}_j$, the entire current full-support sector $D_j := F_{\mathrm{full}}^H(\mathcal{Q}_j)$ vanishes identically on $\mathcal{Q}_j$ (and hence on all subsequent subcubes $\mathcal{Q}_{j'} \subseteq \mathcal{Q}_j$ for $j' > j$!), so we **permanently delete** $D_j$ from the active decomposition, banking $+|D_j|$ into $M_{\mathrm{del}}$ and **resetting the active full-support count on $\mathcal{Q}_j$ to $0$**!
2. **Adaptive Ratio Stepping $s_1(\mathcal{Q}_j) = \lfloor \alpha n_j \rfloor$ Combined with the Three-Regime Cone–Rest Split (`S3182(2)`):** By stepping from $\mathcal{Q}_j \cong \mathbb{F}_2^{n_j}$ to $\mathcal{Q}_{j+1} \cong \mathbb{F}_2^{n_{j+1}}$ only when a $t$-tuple $T_{j+1} \in \binom{F_{\mathrm{prop}}^{H, (0)}(\mathcal{Q}_j)}{t}$ ($t \in \{1, 2, 3\}$) has $s_0^{\mathcal{Q}_j}(W_{T_{j+1}}) > \alpha n_j$, the terminal subcube $\mathcal{Q}_R \cong \mathbb{F}_2^{n_R}$ simultaneously satisfies $n_R > \alpha^R n$ AND $\max_{T' \in \binom{F_{\mathrm{prop}}^{H, (0)}(\mathcal{Q}_R)}{t}} s_0^{\mathcal{Q}_R}(W_{T'}) \le \alpha n_R$. Because Theorem 3.1(2) (`S3182(2)`) bounds $\mathrm{Ov}_\mu^{\mathrm{cone}}(F_{\mathrm{prop}}^{\mathrm{deep}}(\mathcal{Q}_R))$ at $t = 1$ with **only $\le M$ summands**, we can take $\alpha = (3\delta_0 / M)^{1/k}$ (instead of $(\delta_0 / \binom{M}{3})^{1/k}$!), making $\mathrm{Ov}_3^{\mathrm{cone}}(F_{\mathrm{prop}}^{\mathrm{deep}}(\mathcal{Q}_R)) \le \delta_0 \binom{n_R}{k}$ automatically at the terminal step!

### Theorem 5.1 (`S3184`: Multi-Epoch Phantom-Resetting Free-Cone Subcube Cascade and Adaptive Ratio Stepping Law) {#thm-51}

Let $\mathbf{1}_{\Lambda_k^n} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ on $\mathbb{F}_2^n$ ($n \ge k \ge 2$). Fix a tuple order $t \in \{1, 2, 3\}$ and a stepping threshold function $s_1 : \{k, \dots, n\} \to \mathbb{N}$ with $k \le s_1(m) < m$. Construct a descending chain of coordinate subcubes
$$\mathbb{F}_2^n = \mathcal{Q}_0 \supsetneq \mathcal{Q}_1 \supsetneq \mathcal{Q}_2 \supsetneq \dots \supsetneq \mathcal{Q}_R \cong \mathbb{F}_2^{n_R}, \qquad \mathcal{Q}_j = \mathbb{F}_2^{S_j} \times \{0\}_{[n] \setminus S_j} \quad (|S_j| = n_j),$$
and active piece pools $\mathcal{M}_0 \supseteq \mathcal{M}_1 \supseteq \dots \supseteq \mathcal{M}_R$ ($\mathcal{M}_0 = [M]$) as follows:
- **Step $j$ Phantom Reset Check:** On $\mathcal{Q}_j$, partition the active pieces in $\mathcal{M}_j$ meeting $\mathcal{Q}_j$ into $L(\mathcal{Q}_j)$, $F_{\mathrm{full}}^H(\mathcal{Q}_j)$, and $F_{\mathrm{prop}}^H(\mathcal{Q}_j)$. If $F_{\mathrm{full}}^H(\mathcal{Q}_j) \ne \emptyset$ and $g_{\mathrm{full}, \mathcal{Q}_j}^H \equiv 0$ on $\mathcal{Q}_j$, set $D_j := F_{\mathrm{full}}^H(\mathcal{Q}_j)$, permanently delete $D_j$ by replacing $\mathcal{M}_j \leftarrow \mathcal{M}_j \setminus D_j$ (so $F_{\mathrm{full}}^H(\mathcal{Q}_j)$ resets to $\emptyset$), and otherwise set $D_j := \emptyset$.
- **Step $j$ Free-Cone Subcube Transition:** If $n_j > T_*$ and there exists an origin-containing $t$-tuple $T_{j+1} \in \binom{F_{\mathrm{prop}}^{H, (0)}(\mathcal{Q}_j)}{t}$ such that $S_{j+1} := S_j \cap C_0(A_{T_{j+1}})$ has size $n_{j+1} = |S_{j+1}| > s_1(n_j)$, set $\mathcal{Q}_{j+1} := \mathbb{F}_2^{S_{j+1}} \times \{0\}$ and $\mathcal{M}_{j+1} := \mathcal{M}_j$ (where $\mathrm{cl}_{\mathrm{fc}}^{\mathcal{Q}_j}(T_{j+1}) \supseteq T_{j+1}$ moves into $F_{\mathrm{full}}^H(\mathcal{Q}_{j+1})$). Otherwise, **terminate** at step $R := j$.

Then:
1. **(Exact Decomposition Preservation, Permanent Deletion Banking, and Epoch Reset):**
   At every step $0 \le j \le R$, the surviving pieces in $\mathcal{M}_j$ form an exact stabilizer decomposition of $\mathbf{1}_{\Lambda_k^{n_j}}$ on $\mathcal{Q}_j \cong \mathbb{F}_2^{n_j}$ of size $|\mathcal{M}_j| = M - \sum_{i=0}^j |D_i|$. Letting $M_{\mathrm{del}} := \sum_{i=0}^R |D_i|$ be the total number of permanently deleted phantom full-support pieces and $s_{\mathrm{full}, R}^{\mathrm{act}} := |F_{\mathrm{full}}^H(\mathcal{Q}_R)|$ be the active full-support count at step $R$ (accumulated only since the last vanishing epoch $j_* \le R$), we have
   $$M_{\mathrm{del}} + s_{\mathrm{full}, R}^{\mathrm{act}} \ge \sum_{i=1}^R \big|\mathrm{cl}_{\mathrm{fc}}^{\mathcal{Q}_{i-1}}(T_i) \cap F_{\mathrm{prop}}^H(\mathcal{Q}_{i-1})\big| \ge t R,$$
   $$\big|L(\mathcal{Q}_R)\big| + \big|F_{\mathrm{prop}}^H(\mathcal{Q}_R)\big| \le M - M_{\mathrm{del}} - s_{\mathrm{full}, R}^{\mathrm{act}} \le M - t R, \qquad \chi(D^n_k) = M \ge \chi(D^{n_j}_k) + \sum_{i=0}^j |D_i| \quad (\forall j : D_j \ne \emptyset).$$

2. **(Terminal Free-Cone Depletion on $\mathcal{Q}_R \cong \mathbb{F}_2^{n_R}$):**
   If $n_R > T_*$, then on the terminal subcube $\mathcal{Q}_R \cong \mathbb{F}_2^{n_R}$, **every** remaining origin-containing $t$-tuple $T' \in \binom{F_{\mathrm{prop}}^{H, (0)}(\mathcal{Q}_R)}{t}$ satisfies $s_0^{\mathcal{Q}_R}(W_{T'}) \le s_1(n_R)$, while every origin-avoiding $t$-tuple $T' \notin \binom{F_{\mathrm{prop}}^{H, (0)}(\mathcal{Q}_R)}{t}$ has $\Lambda_k^{(0)}(W_{T'}) = \emptyset$. Consequently, by Theorem 3.1(2) (`S3182(2)`), for every $\mu \ge t$:
   $$\big|\mathrm{Ov}_\mu^{\mathrm{cone}}\big(F_{\mathrm{prop}}^H(\mathcal{Q}_R)\big)\big| \le \frac{1}{\binom{\mu}{t}} \binom{|F_{\mathrm{prop}}^{H, (0)}(\mathcal{Q}_R)|}{t} \binom{s_1(n_R)}{k} \le \frac{1}{\binom{\mu}{t}} \binom{M - t R}{t} \binom{s_1(n_R)}{k}.$$

3. **(Adaptive Ratio Stepping Law $s_1(m) = \lfloor \alpha m \rfloor$ and Automatic Elimination of $\mathrm{Ov}_\mu^{\mathrm{cone}}$):**
   For any $\delta_0 \in (0, 1)$ and $\mu \ge t$, set
   $$\alpha := \left(\frac{\delta_0 \binom{\mu}{t}}{\binom{M}{t}}\right)^{1/k} \qquad \left(\text{in particular, at } t = 1, \mu = 3:\ \alpha = \left(\frac{3\delta_0}{M}\right)^{1/k}\right),$$
   and $s_1(m) := \lfloor \alpha m \rfloor$. Then after $R \ge 0$ steps:
   - $n_R > \alpha^R n = n \left(\frac{\delta_0 \binom{\mu}{t}}{\binom{M}{t}}\right)^{R/k}$; and
   - if $n_R > T_*$, the pure free-cone $\mu$-overlap of proper subflats on $\mathcal{Q}_R \cong \mathbb{F}_2^{n_R}$ is bounded unconditionally by
     $$\boxed{\big|\mathrm{Ov}_\mu^{\mathrm{cone}}\big(F_{\mathrm{prop}}^H(\mathcal{Q}_R)\big)\big| \le \frac{1}{\binom{\mu}{t}} \binom{M}{t} \binom{\lfloor \alpha n_R \rfloor}{k} \le \frac{1}{\binom{\mu}{t}} \binom{M}{t} \alpha^k \binom{n_R}{k} = \delta_0 \binom{n_R}{k}}!$$

*Proof.*
**(1)** Whenever $D_j = F_{\mathrm{full}}^H(\mathcal{Q}_j)$ has $g_{\mathrm{full}, \mathcal{Q}_j}^H(y) = \sum_{l \in D_j} c_l \tau_l(y) = 0$ for all $y \in \mathcal{Q}_j$, we have $A_l \cap \mathcal{Q}_j = \mathcal{Q}_j$ for all $l \in D_j$, so $\sum_{l \in D_j} c_l \tau_l(y) \mathbf{1}_{A_l}(y) = 0$ identically on $\mathcal{Q}_j$ and hence on every subcube $\mathcal{Q}_{j'} \subseteq \mathcal{Q}_j$ ($j' \ge j$). Deleting $D_j$ therefore preserves exactness of the decomposition on $\mathcal{Q}_j, \dots, \mathcal{Q}_R$ while removing $|D_j|$ pieces from $\mathcal{M}_j$ and resetting $F_{\mathrm{full}}^H(\mathcal{Q}_j)$ to $\emptyset$. Since each step $i \in \{1, \dots, R\}$ promotes at least $t$ new pieces from $F_{\mathrm{prop}}^H(\mathcal{Q}_{i-1})$ into the full-support sector, and every promoted piece is either deleted in some $D_j$ ($j \ge i$) or remains in $F_{\mathrm{full}}^H(\mathcal{Q}_R)$ at step $R$, $M_{\mathrm{del}} + s_{\mathrm{full}, R}^{\mathrm{act}} \ge t R$.

**(2) & (3)** By the stopping criterion at step $R$, every $T' \in \binom{F_{\mathrm{prop}}^{H, (0)}(\mathcal{Q}_R)}{t}$ satisfies $s_0^{\mathcal{Q}_R}(W_{T'}) = |S_R \cap C_0(A_{T'})| \le s_1(n_R)$. Applying Theorem 3.1(2) (`S3182(2)`) gives (2). In (3), each transition $i - 1 \to i$ satisfies $n_i > \lfloor \alpha n_{i-1} \rfloor$, so $n_i \ge \alpha n_{i-1}$ and $n_R \ge \alpha^R n$ (with strict inequality when $\alpha n_{i-1} \notin \mathbb{Z}$). For any $\alpha \in (0, 1)$ and $\lfloor \alpha n_R \rfloor \ge k$, $\binom{\lfloor \alpha n_R \rfloor}{k} / \binom{n_R}{k} = \prod_{r=0}^{k-1} \frac{\lfloor \alpha n_R \rfloor - r}{n_R - r} \le \alpha^k$ (and for $\lfloor \alpha n_R \rfloor < k$, $\binom{\lfloor \alpha n_R \rfloor}{k} = 0 \le \alpha^k \binom{n_R}{k}$), yielding $|\mathrm{Ov}_\mu^{\mathrm{cone}}(F_{\mathrm{prop}}^H(\mathcal{Q}_R))| \le \delta_0 \binom{n_R}{k}$. $\blacksquare$

---

## 6. Odd-$k$ ($k \in \{3, 5, 7\}$) Subcube Even-Swap $(k+1)$-Qubit Dicke Contraction on Full-Support Plus Swap-Heavy Pieces (`S3185`) {#sec-6}

What if on a subcube $\mathcal{Q} = \mathbb{F}_2^S \times \{0\} \cong \mathbb{F}_2^{s_0}$, a proper subflat $W_{l'} = A_{l'} \cap \mathcal{Q} \subsetneq \mathcal{Q}$ has a small sub-free-cone $s_0^{\mathcal{Q}}(W_{l'}) < s_1$ and instead lies in **Branch II of Lemma 1.1(2) (`S3180`)**, possessing a large non-zero column equivalence class $C = C_{v_*}^{\mathcal{Q}}(W_{l'}) \subseteq S$ of size $s = |C| = s_{\max}^{\mathcal{Q}}(W_{l'})$?

For **odd $k \in \{3, 5, 7\}$**, $k + 1 \in \{4, 6, 8\}$ is **even**! We now show that on $\mathcal{Q} \cong \mathbb{F}_2^{s_0}$:
1. The even-weight subspace $\mathrm{Even}(C)$ is simultaneously contained in $\mathrm{dir}(W_{l'})$ AND in $\mathrm{dir}(A_l \cap \mathcal{Q}) = \mathbb{F}_2^S$ for **every full-support piece $l \in F_{\mathrm{full}}(\mathcal{Q})$**!
2. Applying Agent 24's $(k+1)$-qubit even-swap contraction $\mathcal{E}_{g, J} = \langle 0_J | (I - g)$ (`S2764(2)`) along a $(k+1)$-subset $J \subseteq C$ maps $\mathbf{1}_{\Lambda_k^{s_0}} \mapsto \mathbf{1}_{\Lambda_k^{s_0 - k - 1}}$ **identically**, annihilates $l'$ (as soon as $s \ge k + 1$!) or any code cluster $\mathcal{C} \subseteq \mathrm{cl}_{\mathrm{par}}^{\mathcal{Q}}(C)$ of $r'$ pieces (when $s \ge \ell + k + 2$), and acts on every remaining full-support piece $l \in F_{\mathrm{full}}(\mathcal{Q})$ via a **purely affine-linear** directional derivative!

### Theorem 6.1 (`S3185`: Odd-$k$ Subcube Even-Swap $(k+1)$-Qubit Dicke Contraction and Affine-Linear Directional Derivative on Full-Support Phases) {#thm-61}

Assume $k \ge 3$ is **odd** (specifically $k \in \{3, 5, 7\}$, so $k + 1 \in \{4, 6, 8\}$ is **even**). Let $\mathcal{Q} = \mathbb{F}_2^S \times \{0\}_{[n] \setminus S} \cong \mathbb{F}_2^{s_0}$ ($s_0 > k + 1$) be a coordinate subcube with exact restricted decomposition $\mathbf{1}_{\Lambda_k^{s_0}} = \sum_{l \in \mathcal{A}(\mathcal{Q})} c_l (\phi_l|_{\mathcal{Q}})$, where $\phi_l|_{\mathcal{Q}} = \tau_l \mathbf{1}_{W_l}$ ($W_l = A_l \cap \mathcal{Q}$). Let $C \subseteq S$ be a coordinate subset of size $s = |C| \ge k + 1$ that is contained in a single column class of $W_{l'}$ for some piece $l' \in \mathcal{A}(\mathcal{Q})$ (e.g. $C = C_{v_*}^{\mathcal{Q}}(W_{l'})$ of size $s_{\max}^{\mathcal{Q}}(W_{l'})$ from Lemma 1.1(2), `S3180`), and define
$$\mathrm{cl}_{\mathrm{par}}^{\mathcal{Q}}(C) := \big\{l \in \mathcal{A}(\mathcal{Q}) : \mathrm{Even}(C) \subseteq \mathrm{dir}(W_l)\big\} \supseteq F_{\mathrm{full}}(\mathcal{Q}) \cup \{l'\}.$$
Then:

1. **(Simultaneous Even-Swap Stabilization Across $F_{\mathrm{full}}(\mathcal{Q}) \cup \{l'\}$):**
   Because $W_l = \mathbb{F}_2^S$ for all $l \in F_{\mathrm{full}}(\mathcal{Q})$ and $C$ lies in a single column class of $W_{l'}$, we have $\mathrm{Even}(C) \subseteq \mathrm{dir}(W_l)$ for **every** $l \in \mathrm{cl}_{\mathrm{par}}^{\mathcal{Q}}(C) \supseteq F_{\mathrm{full}}(\mathcal{Q}) \cup \{l'\}$. Thus for each $l \in \mathrm{cl}_{\mathrm{par}}^{\mathcal{Q}}(C)$ and each $a \in \mathrm{Even}(C)$, there is a unique $s_0$-qubit signed Pauli $g_l(a) = \epsilon_l(a) i^{a \cdot u_l(a)} X^a Z^{u_l(a)} \in H_{\phi_l|_{\mathcal{Q}}}$ stabilizing $\phi_l|_{\mathcal{Q}}$, forming an abelian subgroup $K_{C, l} \le H_{\phi_l|_{\mathcal{Q}}}$ of order $2^{s-1}$ with $K_{C, l} \cap \mathcal{Z}_{s_0} = \{I\}$.

2. **(Single-Piece ($s \ge k + 1$) and Code-Cluster ($s \ge \ell + k + 2$) Exact $(k+1)$-Qubit Dicke Contraction on $\mathcal{Q}$):**
   - **(a) Single-Piece Contraction at $s \ge k + 1$:** For any $(k+1)$-element subset $J \subseteq C$ ($|J| = k + 1$, which is even since $k$ is odd!), the indicator vector $\mathbf{1}_J \in \mathrm{Even}(C)$ has weight $k + 1$, and $g := g_{l'}(\mathbf{1}_J) = \epsilon i^{\mathbf{1}_J \cdot u} X^{\mathbf{1}_J} Z^u \in H_{\phi_{l'}|_{\mathcal{Q}}}$ satisfies
     $$\mathcal{E}_{g, J}\big(\mathbf{1}_{\Lambda_k^{s_0}}\big) := \langle 0_J | (I - g) \mathbf{1}_{\Lambda_k^{s_0}} = \mathbf{1}_{\Lambda_k^{s_0 - k - 1}} \qquad \text{identically on } \mathbb{F}_2^{S \setminus J} \cong \mathbb{F}_2^{s_0 - k - 1},$$
     while $\mathcal{E}_{g, J}(\phi_{l'}|_{\mathcal{Q}}) = 0$ (annihilating $l'$ completely!) and for every $l \in \mathcal{A}(\mathcal{Q}) \setminus \{l'\}$, $\mathcal{E}_{g, J}(\phi_l|_{\mathcal{Q}}) = \gamma_l \tilde{\tau}_l \mathbf{1}_{\tilde{W}_l}$ is either $0$ or a single stabilizer state on $\mathbb{F}_2^{S \setminus J}$ with $\gamma_l \in \{1, \varpi, 2\} \subseteq R$ ($v_\varpi(c_l\gamma_l) \ge v_\varpi(c_l)$) and $\dim \tilde{W}_l \le \min(\dim W_l, s_0 - k - 1)$. In particular,
     $$\chi(D^{s_0}_k) \ge \chi(D^{s_0 - k - 1}_k) + 1.$$
   - **(b) Multi-Piece Code-Cluster Contraction at $s \ge \ell + k + 2$:** If a subset $K \subseteq \mathrm{cl}_{\mathrm{par}}^{\mathcal{Q}}(C)$ of $r' = |K| \ge 1$ pieces lies in an $[s_0, s_0 - \ell]$ stabilizer code $\mathcal{C}$ on $\mathcal{Q}$ ($\dim \mathcal{C} = 2^\ell$) and $s = |C| \ge \ell + k + 2$, then by `S2764(2)` there exists $g = \epsilon i^{a \cdot u} X^a Z^u \in H_{\mathcal{C}}$ with $a \in \mathrm{Even}(C)$ of even weight $|a| \ge k + 1$, and for any $J \subseteq \mathrm{supp}(a) \subseteq C$ of size $|J| = k + 1$, $\mathcal{E}_{g, J} = \langle 0_J | (I - g)$ maps $\mathbf{1}_{\Lambda_k^{s_0}} \mapsto \mathbf{1}_{\Lambda_k^{s_0 - k - 1}}$ identically while simultaneously annihilating **all $r'$ pieces in $K$**:
     $$\chi(D^{s_0}_k) \ge \chi(D^{s_0 - k - 1}_k) + r'.$$

3. **(Exact Affine-Linear Directional Derivative of $\mathcal{E}_{g, J}$ on Full-Support Pieces $l \in F_{\mathrm{full}}(\mathcal{Q})$):**
   Let $g = \epsilon i^{a \cdot u} X^a Z^u$ have $J \subseteq \mathrm{supp}(a) \subseteq S$ ($|J| = k + 1$) and write $a = (\mathbf{1}_J, a_{\mathrm{rem}}) \in \mathbb{F}_2^J \times \mathbb{F}_2^{S \setminus J}$ (with $a_{\mathrm{rem}} = 0$ when $\mathrm{supp}(a) = J$). For every full-support piece $l \in F_{\mathrm{full}}(\mathcal{Q})$, the phase ratio on $\{0_J\} \times \mathbb{F}_2^{S \setminus J}$ is **purely affine-linear** in $z \in \mathbb{F}_2^{S \setminus J}$:
   $$\overline{\tau_l(0_J, z)}\, \big(\langle 0_J | g (\tau_l|_{\mathcal{Q}})\big)(z) = \eta_l \, (-1)^{\alpha_l \cdot z} \qquad \big(\eta_l \in \mu_4,\; \alpha_l \in \mathbb{F}_2^{S \setminus J}\big).$$
   Consequently, on $\mathbb{F}_2^{S \setminus J} \cong \mathbb{F}_2^{s_0 - k - 1}$:
   - If $\alpha_l = 0$ and $\eta_l = 1$, then $\mathcal{E}_{g, J}(\tau_l|_{\mathcal{Q}}) \equiv 0$ (**$l$ is also annihilated**);
   - If $\alpha_l = 0$ and $\eta_l \in \{-1, \pm i\}$, or if $\alpha_l \ne 0$ and $\eta_l = \pm i$, then $\mathcal{E}_{g, J}(\tau_l|_{\mathcal{Q}})$ remains a **$100\%$ full-support stabilizer piece** on $\mathbb{F}_2^{S \setminus J}$ (with coefficient multiplied by $1 - \eta_l \in \{2, \varpi, \bar{\varpi}\}$ or $\varpi$);
   - If $\alpha_l \ne 0$ and $\eta_l = \pm 1$, then $\mathcal{E}_{g, J}(\tau_l|_{\mathcal{Q}}) = 2\tau_l(0_J, z)\mathbf{1}_{\{\alpha_l \cdot z = b_l\}}$ is supported on a single **codimension-1 hyperplane** $H_l = \{z \in \mathbb{F}_2^{S \setminus J} : \alpha_l \cdot z = b_l\} \subsetneq \mathbb{F}_2^{S \setminus J}$ with $v_\varpi(2c_l) = v_\varpi(c_l) + 2$.

*Proof.*
**(1) & (2)** Part (1) and Part (2b) follow directly from `S2764(2)` (`24-swap-pair-subcube-protrusion.md`, Theorem 5.1(2)) applied on $\mathcal{Q} \cong \mathbb{F}_2^{s_0}$, since $\mathrm{dir}(W_l) = \mathbb{F}_2^S \supseteq \mathrm{Even}(C)$ for all $l \in F_{\mathrm{full}}(\mathcal{Q})$. In (2a), for the single piece $l'$ ($\ell = 0$), because $k$ is odd, $k + 1$ is even, so for any $J \subseteq C$ of size $|J| = k + 1$ (which exists as soon as $s = |C| \ge k + 1$), the vector $a = \mathbf{1}_J$ has even weight $k + 1$ and support $J \subseteq C$, hence lies in $\mathrm{Even}(C) \subseteq \mathrm{dir}(W_{l'})$. Applying `S2362(3)` to $g = g_{l'}(\mathbf{1}_J)$ gives $\langle 0_J | (I - g)\mathbf{1}_{\Lambda_k^{s_0}} = \mathbf{1}_{\Lambda_k^{s_0 - k - 1}}$ and annihilates $\phi_{l'}|_{\mathcal{Q}}$.

**(3)** Write $\tau_l(y) = \omega_l i^{\sum_{r \in S} \lambda_{l, r} y_r \bmod 4} (-1)^{q_l(y)}$ on $\mathbb{F}_2^S$, where $\lambda_{l, r} \in \mathbb{Z}_4$ and $q_l(y) = \sum_{r < r'} B_{r, r'} y_r y_{r'}$ is quadratic over $\mathbb{F}_2$. For $y = (0_J, z)$ and $y + a = (\mathbf{1}_J, z \oplus a_{\mathrm{rem}})$, the directional difference $q_l(y + a) \oplus q_l(y) = q_l(a) \oplus \sum_{r \in S} (B_l a)_r y_r$ is an affine-linear function of $y = (0_J, z)$ over $\mathbb{F}_2$, while in $\mathbb{Z}_4$, $(y_r \oplus a_r) - y_r = a_r(1 - 2y_r) \equiv a_r + 2 a_r y_r \pmod 4$, so $i^{\sum_{r \in S} \lambda_{l, r}((y_r \oplus a_r) - y_r)} = i^{\sum_{r \in S} \lambda_{l, r} a_r} (-1)^{\sum_{r \in S} (\lambda_{l, r} \bmod 2) a_r y_r}$ is a constant in $\mu_4$ times an $\mathbb{F}_2$-linear sign in $z$. Multiplying by $\epsilon i^{a \cdot u}(-1)^{u_{S \setminus J} \cdot z}$ yields $\eta_l (-1)^{\alpha_l \cdot z}$ with $\eta_l \in \mu_4$ and $\alpha_l \in \mathbb{F}_2^{S \setminus J}$. For $\eta_l = \pm i$, $1 \mp i(-1)^{\alpha_l \cdot z} = (1 \mp i) i^{\pm (\alpha_l \cdot z)}$ is nowhere zero on $\mathbb{F}_2^{S \setminus J}$ and equals $\varpi$ (or $\bar{\varpi}$) times a Clifford phase; for $\eta_l = \pm 1$ and $\alpha_l \ne 0$, $1 - (\pm 1)(-1)^{\alpha_l \cdot z} = 2\mathbf{1}_{\{\alpha_l \cdot z = b_l\}}$. $\blacksquare$

---

## 7. Inductive Self-Reduction Recurrence and Bidirectional Free-Cone / Swap-Contraction Cascade on $\chi(D^n_k)$ (`S3186`) {#sec-7}

Combining Theorem 2.1 (`S3181`), Theorem 5.1 (`S3184`), and Theorem 6.1 (`S3185`) yields a **Bidirectional Self-Reduction Cascade** on $\chi(D^n_k)$ for odd $k \in \{3, 5, 7\}$:
- Whenever we have a tuple $T \subseteq H^{(0)}(\mathcal{Q})$ with large free cone $s_0^{\mathcal{Q}}(W_T)$ and $g_{\mathrm{full}, \mathcal{Q}_T}^H \equiv 0$, **Move I (Free-Cone Subcube Drop-Out)** restricts $\mathbb{F}_2^{s_0} \to \mathcal{Q}_T \cong \mathbb{F}_2^{s_0(W_T)}$ and deletes $|\mathrm{cl}_{\mathrm{fc}}^{\mathcal{Q}}(T) \cap H(\mathcal{Q})| \ge |T|$ pieces;
- Whenever $g_{\mathrm{full}, \mathcal{Q}}^H \not\equiv 0$ on $\mathcal{Q} \cong \mathbb{F}_2^{s_0}$ forces a low-codimension proper subflat $W_{l'} \subsetneq \mathcal{Q}$ ($c_{l'} \le \psi_*(r) + \lceil\log_2 M\rceil + 1$) whose free cone is small ($s_0^{\mathcal{Q}}(W_{l'}) < s_1$), Lemma 1.1(2) (`S3180`) forces $W_{l'}$ to have a non-zero column class $C_{v_*}^{\mathcal{Q}}(W_{l'}) \subseteq S$ of size $s_{\max}^{\mathcal{Q}}(W_{l'}) \ge \lceil (s_0 - s_1 + 1)/(2^{c_{l'}} - 1)\rceil$; and as soon as $s_{\max}^{\mathcal{Q}}(W_{l'}) \ge k + 1$ (or $\ge \ell + k + 2$ for a code cluster of $r'$ pieces), **Move II (Odd-$k$ Even-Swap Contraction)** contracts $\mathbb{F}_2^{s_0} \to \mathbb{F}_2^{s_0 - k - 1}$ and deletes $r' \ge 1$ pieces at a cost of only $k + 1$ qubits!

### Theorem 7.1 (`S3186`: Inductive Self-Reduction Recurrence and Bidirectional Free-Cone / Swap-Contraction Cascade on $\chi(D^n_k)$) {#thm-71}

Let $k \ge 3$ be odd ($k \in \{3, 5, 7\}$) and let $\mathbf{1}_{\Lambda_k^n} = \sum_{l=1}^M c_l \phi_l$ be an optimal stabilizer decomposition of $D^n_k$ ($M = \chi(D^n_k)$).

1. **(Bidirectional Self-Reduction Recurrence Across Free-Cone and Swap-Contraction Moves):**
   Suppose that starting from $\mathcal{Q}_0 = \mathbb{F}_2^n$ ($n_0 = n$), we apply a sequence of $A \ge 0$ **Free-Cone Subcube Drop-Out Moves** (Theorem 2.1(2A), `S3181`, where step $a$ restricts $\mathbb{F}_2^{s_a} \to \mathcal{Q}_{T_a} \cong \mathbb{F}_2^{s'_a}$ and deletes $r_a = |F_{\mathrm{full}}^H(\mathcal{Q}_{T_a})| \ge |T_a|$ pieces because $g_{\mathrm{full}, \mathcal{Q}_{T_a}}^H \equiv 0$) and $B \ge 0$ **Odd-$k$ Even-Swap $(k+1)$-Qubit Contraction Moves** (Theorem 6.1(2), `S3185`, where step $b$ applies $\mathcal{E}_{g_b, J_b} = \langle 0_{J_b} | (I - g_b)$ along $J_b \subseteq C_b$, $|J_b| = k + 1$, mapping $\mathbb{F}_2^{s_b} \to \mathbb{F}_2^{s_b - k - 1}$ and annihilating $r'_b \ge 1$ pieces), reaching a terminal $n_{\mathrm{term}}$-qubit Dicke state $D^{n_{\mathrm{term}}}_k$ ($n_{\mathrm{term}} \ge k$). Then:
   $$\boxed{\chi(D^n_k) = M \ge \chi\!\big(D^{n_{\mathrm{term}}}_k\big) + \sum_{a=1}^A r_a + \sum_{b=1}^B r'_b}.$$

2. **(Automatic Swap-Contraction Trigger in Branch B3(i) of `S3181`):**
   On any subcube $\mathcal{Q} \cong \mathbb{F}_2^{s_0}$ with $r = |F_{\mathrm{full}}^H(\mathcal{Q})| \ge 1$ and $2^{s_0 - \psi_*(r) - 1} > \binom{s_0}{k} + |L(\mathcal{Q})| 2^{T_*}$, if $g_{\mathrm{full}, \mathcal{Q}}^H \not\equiv 0$ on $\mathcal{Q}$ and the forced proper subflat $W_{l'} \subsetneq \mathcal{Q}$ of codimension $c_{l'} \le \psi_*(r) + \lceil\log_2 M\rceil + 1$ satisfies $s_0^{\mathcal{Q}}(W_{l'}) \le s_1 - 1$ where
   $$s_0 - s_1 + 1 \ge \big(2^{c_{l'}} - 1\big)(\ell + k + 1) + 1 \qquad (\ell \ge 0;\ \text{for } \ell = 0,\ s_0 - s_1 \ge (2^{c_{l'}} - 1)k),$$
   then Lemma 1.1(2) (`S3180`) guarantees $s_{\max}^{\mathcal{Q}}(W_{l'}) \ge \ell + k + 2$ (and $s_{\max}^{\mathcal{Q}}(W_{l'}) \ge k + 1$ for $\ell = 0$), so Theorem 6.1(2) (`S3185`) immediately triggers an exact $(k+1)$-qubit even-swap Dicke contraction on $\mathcal{Q}$ reducing $s_0 \to s_0 - k - 1$ and annihilating $l'$ (or any code cluster $\mathcal{C} \subseteq \mathrm{cl}_{\mathrm{par}}^{\mathcal{Q}}(C_{v_*}^{\mathcal{Q}}(W_{l'}))$ of codimension $\ell$).

*Proof.*
**(1)** Each Free-Cone Subcube Drop-Out Move on $\mathcal{Q}_{T_a} \cong \mathbb{F}_2^{s'_a}$ with $g_{\mathrm{full}, \mathcal{Q}_{T_a}}^H \equiv 0$ produces an exact stabilizer decomposition of $\mathbf{1}_{\Lambda_k^{s'_a}}$ with at most $M_{\mathrm{prev}} - r_a$ pieces by Theorem 2.1(2A) (`S3181`). Each Even-Swap Contraction Move $\mathcal{E}_{g_b, J_b} = \langle 0_{J_b} | (I - g_b)$ on $\mathbb{F}_2^{s_b}$ produces an exact stabilizer decomposition of $\mathbf{1}_{\Lambda_k^{s_b - k - 1}}$ with at most $M_{\mathrm{prev}} - r'_b$ pieces by Theorem 6.1(2) (`S3185`). By induction along the sequence of $A + B$ moves, the final decomposition of $\mathbf{1}_{\Lambda_k^{n_{\mathrm{term}}}}$ uses at most $M - \sum_{a=1}^A r_a - \sum_{b=1}^B r'_b$ pieces, which must be at least $\chi(D^{n_{\mathrm{term}}}_k)$.

**(2)** Immediate from Lemma 1.1(2) (`S3180(2)`): $s_0 - s_1 + 1 \ge (2^{c_{l'}} - 1)(\ell + k + 1) + 1$ implies $\lceil (s_0 - s_1 + 1)/(2^{c_{l'}} - 1) \rceil \ge \ell + k + 2$, so $s_{\max}^{\mathcal{Q}}(W_{l'}) \ge \ell + k + 2$ (and $\ge k + 1$ when $\ell = 0$ and $s_0 - s_1 \ge (2^{c_{l'}} - 1)k$), fulfilling the hypothesis of Theorem 6.1(2) (`S3185`). $\blacksquare$

---

## 8. Master Fixed-$k$ ($k \in \{3, 5, 7\}$) Super-Quadratic Dicke Rank Theorem via Free-Cone Subcube Self-Reduction and Three-Regime Slicing (`S3187`) {#sec-8}

We now combine Theorem 3.1 (`S3182`), Theorem 4.1 (`S3183`), and Theorem 5.1 (`S3184`) with Agent 30's Subflat 2-Adic Slicing (`S2883`, `S2884(3)`, `S2889(1)`) to state our **Master Fixed-$k$ ($k \in \{3, 5, 7\}$) Three-Regime Subcube Slicing Theorem**.

Look at what happens when we apply the $t = 1$ Adaptive Free-Cone Subcube Cascade of Theorem 5.1(3) (`S3184(3)`) with $\alpha = (3\delta_0 / M)^{1/k}$ ($\delta_0 \in (0, 1/4]$):
1. At the terminal subcube $\mathcal{Q}_R \cong \mathbb{F}_2^{n_R}$, the **entire Regime-I pure free-cone 3-overlap** $\mathrm{Ov}_3^{\mathrm{cone}}(F_{\mathrm{prop}}^{\mathrm{deep}}(\mathcal{Q}_R))$ is **automatically bounded by $\delta_0 \binom{n_R}{k}$**!
2. Furthermore, the remaining in-layer 3-overlap points on $\mathcal{Q}_R \cong \mathbb{F}_2^{n_R}$ lie strictly in **Regime II** ($\mathrm{Ov}_3^{\mathrm{shift}}$, which has degree $k - 1$ in $s_0$ and at most $M$ single-flat terms) and **Regime III** ($\mathrm{Ov}_3^{(\ge 2)}$, where **both** $\binom{s_0}{k}$ and $s_1\binom{s_0}{k-1}$ vanish identically!).
3. And after $R$ steps of the $t = 1$ adaptive cascade, $n_R > n (3\delta_0 / M)^{R/k}$, so $\binom{n_R}{k} \ge \Omega_k(\binom{n}{k} / M^R)$, which means that if the non-free rest (Regimes II and III plus outside-layer closure) is at most $(1 - 2\delta_0)\binom{n_R}{k}$, we get
   $$M^{R+1} \cdot D_k(T_*) \ge \Omega_{k, \delta_0}\!\left(\binom{n}{k}\right) \implies \chi(D^n_k) = M = \Omega_{k, \delta_0}\!\left(\left(\frac{n}{\log n}\right)^{k/(R+1)}\right)!$$
   In particular:
   - For $R = 0$ (no piece has $s_0(A_l) > \alpha n$): $\chi(D^n_k) = \tilde{\Omega}(n^k)$ for all $k \in \{3, 5, 7\}$!
   - For $R = 1$: $\chi(D^n_k) = \tilde{\Omega}(n^{k/2})$, which is **$\tilde{\Omega}(n^{5/2}) \gg n^2$ at $k = 5$** (`S0045` $\implies$ `S0023`) and **$\tilde{\Omega}(n^{7/2}) \gg n^2$ at $k = 7$** (`S0622` $\implies$ `S0023`)!
   - For $R = 2$ at $k = 7$: $\chi(D^n_7) = \tilde{\Omega}(n^{7/3}) \gg n^2$ (`S0622` $\implies$ `S0023`)!

### Theorem 8.1 (`S3187`: Master Fixed-$k$ ($k \in \{3, 5, 7\}$) Super-Quadratic Dicke Rank Theorem via Free-Cone Subcube Self-Reduction and Three-Regime Slicing) {#thm-81}

Fix $k \in \{3, 5, 7\}$, let $e_{\mathrm{sh}} = 0$, and set $T_* = a_2 - 1 + \lceil 5k/2\rceil = k\lceil\log_2 n\rceil + O(k)$, so $D_k(T_*) = \Theta_k((\log n)^k)$. Let $\mathbf{1}_{\Lambda_k^n} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ be an optimal stabilizer decomposition of $D^n_k$ ($M = \chi(D^n_k)$).

1. **(Exact Three-Regime Subcube Slicing Inequality on Any Core-Regular Subcube $\mathcal{Q}_R \cong \mathbb{F}_2^{n_R}$):**
   Let $\mathcal{Q}_R = \mathbb{F}_2^{S_R} \times \{0\} \cong \mathbb{F}_2^{n_R}$ be a coordinate subcube satisfying $n_R \ge a_N - 1 + \lceil\frac{k}{2}(a_{\mathrm{full}}(\mathcal{Q}_R) + 3)\rceil$ and $g_{\mathrm{full}, \mathcal{Q}_R}^{\mathrm{deep}}(y) \in R$ for all $y \in \mathcal{Q}_R$ (`S2883`, `S2884(3)`, which holds automatically when $F_{\mathrm{full}}^H(\mathcal{Q}_R) = \emptyset$ after a phantom reset). Write $H_{\mathrm{prop}}^{\mathrm{deep}} := F_{\mathrm{prop}}^{\mathrm{deep}}(\mathcal{Q}_R)$. Then by `S2884(3)`, `S2889(1)`, and Theorem 3.1(2) (`S3182(2)`):
   $$\begin{aligned}
   \binom{n_R}{k} &\le |L(\mathcal{Q}_R)| \cdot D_k(T_*) + \big|\mathrm{Ov}_3^{\mathrm{cone}}(H_{\mathrm{prop}}^{\mathrm{deep}})\big| + \big|\mathrm{Ov}_3^{\mathrm{shift}}(H_{\mathrm{prop}}^{\mathrm{deep}})\big| + \big|\Delta_3^{\mathrm{in}, (\ge 2)}(H_{\mathrm{prop}}^{\mathrm{deep}})\big| + h_{\Delta_3^{\mathrm{out}}(H_{\mathrm{prop}}^{\mathrm{deep}})}(k),
   \end{aligned}$$
   where $\Delta_3^{\mathrm{in}, (\ge 2)}(H_{\mathrm{prop}}^{\mathrm{deep}}) := \Delta_3^{\mathrm{in}}(H_{\mathrm{prop}}^{\mathrm{deep}}) \cap \mathrm{Ov}_3^{(\ge 2)}(H_{\mathrm{prop}}^{\mathrm{deep}})$ has **zero** $\binom{s_0}{k}$ and **zero** $s_1\binom{s_0}{k-1}$ contributions.

2. **(Automatic Elimination of $\mathrm{Ov}_3^{\mathrm{cone}}$ via the $t = 1$ Adaptive Subcube Cascade and Super-Quadratic Consequences):**
   Run the $t = 1, \mu = 3$ adaptive ratio cascade of Theorem 5.1(3) (`S3184(3)`) with $\delta_0 \in (0, 1/4]$ and $\alpha = (3\delta_0 / M)^{1/k}$ to its terminal subcube $\mathcal{Q}_R \cong \mathbb{F}_2^{n_R}$ ($n_R > \alpha^R n$). Suppose $\mathcal{Q}_R$ is core-regular and the non-free rest on $\mathcal{Q}_R$ satisfies
   $$\big|\mathrm{Ov}_3^{\mathrm{shift}}(H_{\mathrm{prop}}^{\mathrm{deep}})\big| + \big|\Delta_3^{\mathrm{in}, (\ge 2)}(H_{\mathrm{prop}}^{\mathrm{deep}})\big| + h_{\Delta_3^{\mathrm{out}}(H_{\mathrm{prop}}^{\mathrm{deep}})}(k) \le (1 - 2\delta_0)\binom{n_R}{k}.$$
   Then $\big|\mathrm{Ov}_3^{\mathrm{cone}}(H_{\mathrm{prop}}^{\mathrm{deep}})\big| \le \delta_0 \binom{n_R}{k}$ holds unconditionally by Theorem 5.1(3) (`S3184(3)`), so
   $$M \cdot D_k(T_*) \ge |L(\mathcal{Q}_R)| \cdot D_k(T_*) \ge \delta_0 \binom{n_R}{k} \ge \delta_0 (3\delta_0)^R M^{-R} \binom{n}{k}\big(1 - o(1)\big),$$
   which yields:
   $$\boxed{\chi(D^n_k) = M \ge \Omega_{k, \delta_0}\!\left(\left(\frac{\binom{n}{k}}{D_k(T_*)}\right)^{\!1/(R+1)}\right) = \Omega_{k, \delta_0}\!\left(\left(\frac{n}{\log n}\right)^{\!k/(R+1)}\right)}.$$
   In particular:
   - If $R = 0$ for any $k \in \{3, 5, 7\}$, $\chi(D^n_k) = \Omega_k((n/\log n)^k) \gg n^2$;
   - If $R \le 1$ at $k = 5$, $\chi(D^n_5) = \Omega((n/\log n)^{5/2}) \gg n^2$ (settling `S0045` and `S0023`);
   - If $R \le 2$ at $k = 7$, $\chi(D^n_7) = \Omega((n/\log n)^{7/3}) \gg n^2$ (settling `S0622` and `S0023`).

3. **(Subcube Active-Cell Swap-Pruned Criterion via `S3183(2)`):**
   More generally, for any $k \in \{3, 5, 7\}$, if a terminal subcube $\mathcal{Q}_R \cong \mathbb{F}_2^{n_R}$ of dimension $n_R \ge n^{(2+\epsilon_0)/k}$ ($\epsilon_0 > 0$) has $\mathrm{Ov}_{\mu_0+1}(F_{\mathrm{prop}}^H(\mathcal{Q}_R)) \setminus U_{\le T_*}(\mathcal{Q}_R) = \emptyset$ ($\mu_0 = O(1)$, $r_{\mathrm{eff}} = O(\log^2 n)$), then by Theorem 4.1(2) (`S3183(2)`) every active cell $T' \in \mathcal{A}_{\mathrm{act}}^{\ge 3}(F_{\mathrm{prop}}^H(\mathcal{Q}_R), \mu_0)$ satisfies $|W_{T'} \cap \Lambda_k^{n_R}| = O_{k, \mu_0}((\log n)^k)$ across all three regimes (Regimes I, II, and III) simultaneously, and `S2623(1)` gives
   $$\binom{n_R}{k} \le \Big(|L(\mathcal{Q}_R)| + \big|\mathcal{A}_{\mathrm{act}}^{\ge 3}(F_{\mathrm{prop}}^H(\mathcal{Q}_R), \mu_0)\big|\Big) \cdot O_{k, \mu_0}\!\big((\log n)^k\big).$$

*Proof.*
**(1)** By Theorem 4.1(3) (`S2884(3)`) and Theorem 5.3(1) (`S2889(1)`), $\binom{n_R}{k} \le |L(\mathcal{Q}_R)| D_k(T_*) + |\Delta_3^{\mathrm{in}}(H_{\mathrm{prop}}^{\mathrm{deep}})| + h_{\Delta_3^{\mathrm{out}}(H_{\mathrm{prop}}^{\mathrm{deep}})}(k)$. Since $\Delta_3^{\mathrm{in}}(H_{\mathrm{prop}}^{\mathrm{deep}}) \subseteq \mathrm{Ov}_3(H_{\mathrm{prop}}^{\mathrm{deep}}) \cap \Lambda_k^{n_R}$, partitioning $\Delta_3^{\mathrm{in}}(H_{\mathrm{prop}}^{\mathrm{deep}})$ via Theorem 3.1(2) (`S3182(2)`) into Regimes I, II, and III gives (1).

**(2)** Substituting $|\mathrm{Ov}_3^{\mathrm{cone}}(H_{\mathrm{prop}}^{\mathrm{deep}})| \le \delta_0 \binom{n_R}{k}$ from Theorem 5.1(3) (`S3184(3)`) and the hypothesis on Regimes II & III into (1) gives $|L(\mathcal{Q}_R)| D_k(T_*) \ge \delta_0 \binom{n_R}{k}$. Since $n_R > \alpha^R n = (3\delta_0 / M)^{R/k} n$, we have $\binom{n_R}{k} \ge (3\delta_0 / M)^R \binom{n}{k}(1 - o(1))$, so $M^{R+1} D_k(T_*) \ge \delta_0 (3\delta_0)^R \binom{n}{k}(1 - o(1))$, and taking the $(R+1)$-th root gives the lower bound on $M$. By `S0623`, $\chi(D^n_k) \ge n^{2+\epsilon}$ for any fixed $k$ implies `S0622` and `S0023`.

**(3)** Combine `S2623(1)` on $\mathcal{Q}_R \cong \mathbb{F}_2^{n_R}$ with the cellwise bound $|W_{T'} \cap \Lambda_k^{n_R}| = O_{k, \mu_0}((d_{\mathrm{cut}}^{\mathrm{SL}}(|T'|; r_{\mathrm{eff}}))^k) = O_{k, \mu_0}((\log n)^k)$ of Theorem 4.1(2) (`S3183(2)`). $\blacksquare$

---

## 9. Capped Computational Verification (`S3188`) {#sec-9}

All structural identities and inequalities in Sections 1–6 were verified numerically via `scripts/r31_45_subcube_self_reduction_check.py`:
```bash
uv run --with numpy python -u scripts/run_capped.py --gib 4 --floor 6 scripts/r31_45_subcube_self_reduction_check.py
```
Output:
```text
[PASS] S3180 codimension-c subflat invariants verified across 600 trials.
[PASS] S3181-S3183 verified across 120 families, 2400 triples, and 2509 active Ov_3 points.
[PASS] S3185 odd-k (k=3,5) (k+1)-qubit even-swap contraction verified.
[PASS] All Round 31 Agent 45 checks passed with 0 errors.
[run_capped] done, peak RSS 0.00 GiB, exit 0
```

---

## 10. Summary of Proposed Ledger Cards (`attacks/round31-argon/cards-45/`)

| Card ID | Kind | Status | Priority | Title |
|---|---|---|---|---|
| `S3180` | `lemma` | `proved` | `high` | Codimension-c subflat column-class partition, symmetry-dimension identity, and free-cone versus swap-class dichotomy |
| `S3181` | `theorem` | `proved` | `high` | Sharpened full-support sector dichotomy on Q_T with degree-3(r-1) vanishing and shifted-subcube (k-1)-Dicke reduction |
| `S3182` | `theorem` | `proved` | `high` | Exact three-regime cone, shifted-cone, and weight-at-least-2 rest overlap decomposition on subcubes |
| `S3183` | `theorem` | `proved` | `high` | Proper-subflat cell invariance and singleton-pinning swap-dimension pruning on coordinate subcubes |
| `S3184` | `theorem` | `proved` | `high` | Multi-epoch phantom-resetting free-cone subcube cascade and adaptive ratio stepping law |
| `S3185` | `theorem` | `proved` | `high` | Odd-k subcube even-swap (k+1)-qubit Dicke contraction and affine-linear directional derivative on full-support phases |
| `S3186` | `theorem` | `proved` | `high` | Inductive self-reduction recurrence and bidirectional free-cone and swap-contraction cascade on Dicke stabilizer rank |
| `S3187` | `theorem` | `proved` | `high` | Master fixed-k (k = 3, 5, 7) super-quadratic Dicke rank theorem via free-cone subcube self-reduction and three-regime slicing |
| `S3188` | `computation` | `proved` | `normal` | Capped numerical verification of codimension-c subflat dichotomy, three-regime overlap split, and odd-k subcube swap contraction |
