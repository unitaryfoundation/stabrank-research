# Round 31 Wave 2 (Branch `argon`) — Route 25: Point-Anchored Grassmannian Subflat Slicing, Relative-Phase Degree Reduction, and Hybrid Sinha–Lovitz / Reed–Muller Obstructions on Punctured Cells (`S2780`–`S2785`)

**Agent:** 25 (Wave 2, Branch `argon`)  
**Date:** 2026-10-22  
**Assigned ID Block:** `S2780`–`S2799` (used: `S2780`–`S2785` in `attacks/round31-argon/cards-25/`)  
**Verification Script:** `scripts/r31_25_local_sl_kraft_slicing_verify.py` (all checks pass via `uv run --with numpy python -u scripts/run_capped.py --gib 4 --floor 6 scripts/r31_25_local_sl_kraft_slicing_verify.py`)

---

## 0. Executive Summary

This report combines the **Local Single-Flat Sinha–Lovitz Uncertainty Bound (`S2545`)** and **Reed–Muller Dense-Cell Extension (`S2421`–`S2422`)** with **Punctured-Flat Kraft Slicing (`S2480`–`S2486`)** to attack high-dimensional Venn cells $C_T^H \setminus U_{\le T_*}$ and deep 3-overlaps $\mathrm{Ov}_3(H_{\mathrm{deep}}) \setminus U_{\le T_*}$ on fixed-weight Dicke layers $\Lambda_k$ ($k \in \{2, 3, 5\}$).

In Wave 1, two structural limitations separated `S2480` (Universal Direction Subflat Slicing) and `S2545` (Local Single-Flat Sinha–Lovitz Sparsity) from directly pruning punctured cells $(C_T^H \setminus U_{\le T_*}) \cap \Lambda_k$:
1. **The Random-Translate Layer-Avoidance Problem in `S2480`:** In `S2480`, fixing a $d_0$-dimensional direction subspace $U \le \mathrm{dir}(A_T)$ and choosing a uniformly random affine translate $W = x_0 + U \subseteq A_T$ produces an unpunctured $d_0$-flat $W \subseteq \Omega_T$ whenever $\sum_{l \notin T} 2^{-c_l} < 2^{-d_0}$. However, because $|A_T \cap \Lambda_k| \le D_k(d) \ll 2^d$, almost all translates $W = x_0 + U$ in $A_T$ are completely disjoint from $\Lambda_k$ ($W \cap \Lambda_k = \emptyset$), where $g_T^H|_W \equiv 0$ trivially satisfies `S2545`!
2. **The Low-Codimension Puncture Barrier in `S2545`(3) and `S2421`:** On the full flat $A_T \cong \mathbb{F}_2^d$, both `S2545`(3) ($|\mathrm{supp}(g_T)| \ge 2^{d - 12\sqrt{|T|\log_2(2|T|)}}$) and `S2421` ($|\mathrm{supp}(g_T)| \ge 2^{d - 3|T|}$) become vacuous as soon as $A_T$ has **even a single codimension-1 puncture** $B_1 = A_T \cap A_{l_1}$ ($|B_1| = 2^{d-1}$)!

We resolve both obstacles simultaneously and establish six unconditional results (`S2780`–`S2785`):

1. **Point-Anchored Grassmannian Subflat-Slicing Probability Law (`S2780`, §1):**
   Instead of fixing $U$ and randomizing the translate $x_0$, we **FIX the anchor point $x_0 \in (C_T^H \setminus U_{\le T_*}) \cap \Lambda_k$** and randomize the **$d_0$-dimensional linear subspace $U \in \mathrm{Gr}(d_0, \mathrm{dir}(A_T))$** passing through $x_0$!
   - Because $x_0 \in (C_T^H \setminus U_{\le T_*}) \cap \Lambda_k$ is fixed, $W = x_0 + U$ **deterministically contains $x_0 \in \Lambda_k$ with probability $1$** ($W \cap \Lambda_k \ne \emptyset$ and $g_T^H(x_0) = 1 \ne 0$ are $100\%$ guaranteed!).
   - Because $x_0 \in C_T^H \setminus U_{\le T_*}$, the anchor point $x_0$ is **already outside every puncture** $B_l = A_T \cap A_l$ ($l \in [M] \setminus T$). Shifting the origin of $A_T$ to $x_0 = 0$, every point $y \in B := \bigcup_{l \notin T} B_l \subseteq A_T \setminus \{0\}$ is a non-zero vector $y \ne 0$, which lies in a uniformly random $d_0$-subspace $U \in \mathrm{Gr}(d_0, \mathrm{dir}(A_T))$ with exact probability $\frac{2^{d_0}-1}{2^d-1} < 2^{d_0 - d}$.
   - Therefore, for every puncture subflat $B_l \subseteq A_T \setminus \{x_0\}$ of codimension $c_l = \mathrm{codim}_{A_T}(B_l) \ge 1$ and for the full puncture union $B = \bigcup_{l \notin T} B_l$:
     $$\Pr_{U \in \mathrm{Gr}(d_0, \mathrm{dir}(A_T))}\big[(x_0 + U) \cap B_l \ne \emptyset\big] \le \mathbb{E}_U\big[|(x_0 + U) \cap B_l|\big] = 2^{d - c_l}\frac{2^{d_0} - 1}{2^d - 1} < 2^{d_0 - c_l},$$
     $$\Pr_{U \in \mathrm{Gr}(d_0, \mathrm{dir}(A_T))}\big[(x_0 + U) \cap B \ne \emptyset\big] \le \mathbb{E}_U\big[|(x_0 + U) \cap B|\big] = |B|\frac{2^{d_0} - 1}{2^d - 1} < 2^{d_0}\frac{|B|}{2^d} \le 2^{d_0}\sum_{l \notin T} 2^{-c_l}.$$
     Whenever $|B| < \frac{2^d - 1}{2^{d_0} - 1}$ (in particular, whenever $\sum_{l \notin T} 2^{-c_l} \le 2^{-d_0}$ with $d_0 < d$), there exists an **unpunctured $d_0$-dimensional affine subflat $W = x_0 + U \subseteq A_T \setminus B$ containing $x_0 \in \Lambda_k$**!

2. **Relative-Phase ANF Degree Reduction $\deg_{\mathbb{F}_2} \le 3(|T|-1)$ and 2-Cell Quarter-Support Law (`S2781`, §2):**
   For any cell $T \subseteq [M]$ on any subflat $F \subseteq A_T$, picking an anchor piece $l_1 \in T$ and multiplying $g_T(x) = \sum_{l \in T} c_l \tau_l(x)$ by the unit $\overline{\tau_{l_1}(x)} \in \mu_4 \subseteq R^\times$ preserves both $\mathrm{supp}(g_T|_F)$ and $\varpi$-adic integrality $g_T(x) \in \varpi^{-e_{\mathrm{sh}}} R$, while reducing the number of varying quadratic phases from $|T|$ to $|T| - 1$ ($\overline{\tau_{l_1}} g_T = c_{l_1} + \sum_{l \in T \setminus \{l_1\}} c_l \overline{\tau_{l_1}}\tau_l$). Consequently, both the non-zero indicator $P_T^{\ne 0}(x) = \mathbf{1}_{g_T(x) \ne 0}$ and the non-integrality indicator $P_T^{\mathrm{bad}}(x) = \mathbf{1}_{g_T(x) \notin \varpi^{-e_{\mathrm{sh}}} R}$ have $\mathbb{F}_2$-polynomial degree at most
   $$\deg_{\mathbb{F}_2}(P_T^{\ne 0}),\; \deg_{\mathbb{F}_2}(P_T^{\mathrm{bad}}) \le 2(\rho_T - 1) + \tilde{r}_\lambda(T) \le 3(|T| - 1)$$
   (improving `S2142` / `S2421` from $3|T|$ to $3(|T|-1)$, i.e., $0$ at $|T|=1$, $\le 3$ at $|T|=2$, $\le 6$ at $|T|=3$). Even stronger, at $|T| = 2$, combining `S2341`(1) shows that whenever $g_{\{l_1, l_2\}}|_F$ takes both $0$ and a non-zero value on $F$, $|\mathrm{supp}(g_{\{l_1, l_2\}}|_F)| \ge \frac{1}{4}|F| = 2^{\dim F - 2}$.

3. **Point-Anchored Hybrid Sinha–Lovitz / Reed–Muller Punctured-Cell Obstruction Theorem (`S2782`, §3):**
   Combining Point-Anchored Hyperplane Elimination (`S2483`) at $x_0 \in (C_T^H \setminus U_{\le T_*}) \cap \Lambda_k$ with `S2780`, `S2781`, `S2420`, and `S2545`:
   - Eliminating any low-codimension puncture subset $S_{\mathrm{low}} \subseteq [M] \setminus T$ by hyperplanes $H_l(x_0) \ni x_0$ produces an affine subflat $F = \bigcap_{l \in S_{\mathrm{low}}} H_l(x_0) \subseteq A_T$ containing $x_0 \in \Lambda_k$, of codimension $r_{\mathrm{low}} = \dim\mathrm{span}\{d\alpha_l : l \in S_{\mathrm{low}}\} \le |S_{\mathrm{low}}|$, completely disjoint from $\bigcup_{l \in S_{\mathrm{low}}} B_l$.
   - Defining the **Hybrid RM–Sinha–Lovitz Exponent**
     $$b^*(T) := \begin{cases} 0 & \text{if } |T| = 1, \\ 2 & \text{if } |T| = 2, \\ \min\big(2(\rho_T - 1) + \tilde{r}_\lambda(T),\; 12\sqrt{\rho_T\log_2(2\rho_T)}\big) \le \min\big(3(|T|-1),\; 12\sqrt{|T|\log_2(2|T|)}\big) & \text{if } |T| \ge 3, \end{cases}$$
     and thresholds $d_{\mathrm{SL-RM}}(T, k) = \min\{d_0 : 2^{d_0 - b^*(T)} > D_k(d_0)\}$ and $d^+_{\mathrm{SL-RM}}(T, k) = \min\{d_0 : 2^{d_0 - b^*(T) - 1} > D_k(d_0)\}$ (at $k=3$: $d_{\mathrm{SL-RM}} = 4, 10, 16$ for $|T|=1, 2, 3$; at $k=5$: $d_{\mathrm{SL-RM}} = 6, 14, 21$ for $|T|=1, 2, 3$), the remaining punctures $S_{\mathrm{high}} = ([M]\setminus T) \setminus S_{\mathrm{low}}$ inside $F$ MUST satisfy:
     $$\sum_{l \in S_{\mathrm{high}} : B_l \cap F \ne \emptyset} 2^{-\mathrm{codim}_F(B_l \cap F)} \ge \frac{\big|F \cap \bigcup_{l \in S_{\mathrm{high}}} B_l\big|}{|F|} \ge 2^{-b^*(T)} - \frac{D_k(\dim F)}{2^{\dim F}} > 2^{-b^*(T) - 1}$$
     whenever $\dim F \ge d^+_{\mathrm{SL-RM}}(T, k)$.
   - Consequently, for every integer $k_0 \ge 0$ and codimension cutoff $c_* = \lceil b^*(T)\rceil + k_0 + \lceil\log_2(2|H\setminus T|)\rceil + 1$, every cell $T \subseteq H$ meeting $\Lambda_k \setminus U_{\le T_*}$ with $\dim A_T \ge \max(T_* + c_*,\; k_0 + d^+_{\mathrm{SL-RM}}(T, k))$ is **unconditionally forced** to have low-codimension cut rank $r_{\mathrm{low}}(T, c_*) \ge k_0 + 1$.

4. **Punctured-Flat Local Sinha–Lovitz Cluster Bound & Sharpened Downward-Induction Cell Pruning (`S2783`, §4):**
   - Extends `S2545`(3) from unpunctured flats to **punctured flats**: even after removing $S_{\mathrm{low}}$ of functional rank $r_{\mathrm{low}}$ and allowing high-codimension punctures $S_{\mathrm{high}} \cup L$ with $\sum_{l \in S_{\mathrm{high}}\cup L} 2^{-c_l(F)} \le 2^{-12\sqrt{|T|\log_2(2|T|)} - 1}$, any cell $T$ meeting $\Lambda_k \setminus U_{\le T_*}$ requires $|T| = \Omega((\dim A_T - r_{\mathrm{low}})^2 / \log(\dim A_T))$.
   - Sharpens the downward-induction cell-pruning cutoff `S2422` from $d_{\mathrm{cut}}(m) = T_* + \sum_{j=m}^{\mu_0}(3j + \lceil\log_2 M\rceil + 1)$ to $d_{\mathrm{cut}}^{\mathrm{SL-RM}}(m) = T_* + \sum_{j=m}^{\mu_0}(\lceil b^*(j)\rceil + \lceil\log_2 M\rceil + 1)$, cutting the cumulative degree overhead from $\frac{3}{2}\mu_0(\mu_0+1)$ down to $2$ at $\mu_0 = 2$, $8$ at $\mu_0 = 3$, and $O(\mu_0^{3/2}\sqrt{\log\mu_0})$ for large $\mu_0$.

5. **Affine-Hull Peeling, Codimension-1 Intersection Forcing, and Deep 3-Cell Top-Pair Phase Locking (`S2784`, §5):**
   - On the affine hull $F_*(T) = \mathrm{aff}_{\mathbb{F}_2}(C_T^H \setminus U_{\le T_*}) \subseteq A_T$, $|(C_T^H \setminus U_{\le T_*}) \cap \Lambda_k| \le D_k(\dim F_*(T))$ and every active puncture has codimension $\ge 2$ (`S2484`). Moreover, if the codimension-1 punctures $S_1(T)$ of $A_T$ have functional rank $s_1 \ge \mu_0 + 1 - |T|$, then any $\mu_0 + 1 - |T|$ linearly independent codimension-1 punctures $l_1, \dots, l_{\mu_0+1-|T|} \in S_1(T)$ intersect in a **single affine subflat $A_{T \cup \{l_1, \dots, l_{\mu_0+1-|T|}\}} \subseteq A_T \cap \mathrm{Ov}_{\mu_0+1}(H)$ of exact dimension $\dim A_T - (\mu_0 + 1 - |T|)$**.
   - On every non-empty deep 3-cell $C_{\{l_1, l_2, l_3\}}^{\mathrm{deep}} \setminus U_{\le T_*}$ ($e_1 = e_2 > e_3 \ge e_{\mathrm{sh}} + 1$), the top pair $\{l_1, l_2\}$ alone satisfies a **degree-1 linear locking** ($\lambda_1 \oplus \lambda_2 \equiv 1 \pmod 2$ when $e_1 - e_3 = 1$, and $\lambda_1 \oplus \lambda_2 \equiv 0 \pmod 2$ when $e_1 - e_3 \ge 2$) and a **degree-2 quadratic locking** of density $\le 3/4$ (modulo $\varpi^3$), forcing at least $\frac{1}{4}|F|$ of any non-constant subflat $F \subseteq A_{123}$ into $(F \cap U_{\le T_*}) \cup (F \cap \mathrm{Ov}_4(H_{\mathrm{deep}}))$.

---

## 1. Point-Anchored Grassmannian Subflat-Slicing Probability Law (`S2780`)

We begin by proving the point-anchored counterpart of `S2480`. Whereas `S2480` fixed the direction subspace $U \le \mathrm{dir}(A_T)$ and randomized the affine translate $x_0 + U$ (which loses control of whether $(x_0 + U) \cap \Lambda_k \ne \emptyset$), here we **fix the anchor point $x_0 \in \Omega_T \cap \Lambda_k$** and randomize the $d_0$-dimensional linear subspace $U \in \mathrm{Gr}(d_0, \mathrm{dir}(A_T))$.

### Lemma 1.1 (`S2780`: Point-Anchored Grassmannian Subflat-Slicing Probability Law and Strict Kraft Threshold)

Let $A \cong \mathbb{F}_2^d$ be a $d$-dimensional affine flat over $\mathbb{F}_2$ ($d \ge 2$) with direction subspace $V = \mathrm{dir}(A) \cong \mathbb{F}_2^d$, and fix **any** anchor point $x_0 \in A$. Let $B_1, \dots, B_m \subseteq A \setminus \{x_0\}$ be affine subflats of $A$ **not containing $x_0$**, of codimensions $c_l := \mathrm{codim}_A(B_l) = d - \dim B_l \ge 1$ ($l \in [m]$), and let $B := \bigcup_{l=1}^m B_l \subseteq A \setminus \{x_0\}$ and $\Omega := A \setminus B$ (so $x_0 \in \Omega$). Fix any integer working dimension $1 \le d_0 < d$, and let $U \in \mathrm{Gr}(d_0, V)$ be a uniformly random $d_0$-dimensional linear subspace of $V$. Set $W := x_0 + U \subseteq A$. Then:

1. **(Deterministic Anchor Containment and Exact Linear-Span Intersection Formula):**
   For every $U \in \mathrm{Gr}(d_0, V)$, $x_0 \in W = x_0 + U$. Shifting the origin to $x_0 = 0$, each puncture $B_l = v_l + W_l$ ($W_l = \mathrm{dir}(B_l) \le V$, $\dim W_l = d - c_l$, $v_l \in V \setminus W_l$) spans a linear subspace $\widetilde{W}_l := \mathrm{span}_{\mathbb{F}_2}(B_l) = W_l \oplus \mathbb{F}_2 v_l \le V$ of dimension $d - c_l + 1$ containing $W_l$ as a linear hyperplane, with $B_l = \widetilde{W}_l \setminus W_l$. For every $U \in \mathrm{Gr}(d_0, V)$:
   $$(x_0 + U) \cap B_l = (U \cap \widetilde{W}_l) \setminus (U \cap W_l),$$
   which is non-empty if and only if $\dim(U \cap \widetilde{W}_l) = \dim(U \cap W_l) + 1$, in which case it is an affine flat of dimension $s_l(U) := \dim(U \cap W_l)$ and cardinality $2^{s_l(U)}$.

2. **(Exact First-Moment Identity and Strict Single-Puncture Kraft Bound):**
   For every $l \in [m]$, the expected number of points of $B_l$ in $x_0 + U$ and the hitting probability $\Pr_U[(x_0 + U) \cap B_l \ne \emptyset]$ satisfy:
   $$\Pr_{U \in \mathrm{Gr}(d_0, V)}\big[(x_0 + U) \cap B_l \ne \emptyset\big] = \sum_{s=0}^{d_0 - 1} 2^{-s}\,\mathbb{E}_U\big[|(x_0 + U) \cap B_l|\cdot \mathbf{1}_{s_l(U) = s}\big] \le \mathbb{E}_{U \in \mathrm{Gr}(d_0, V)}\big[|(x_0 + U) \cap B_l|\big] = 2^{d - c_l}\frac{2^{d_0} - 1}{2^d - 1} < 2^{d_0 - c_l}.$$

3. **(Exact Union Expectation and Point-Anchored Kraft Subcritical Existence):**
   For any subset $B \subseteq A \setminus \{x_0\}$ (in particular $B = \bigcup_{l=1}^m B_l$),
   $$\Pr_{U \in \mathrm{Gr}(d_0, V)}\big[(x_0 + U) \cap B \ne \emptyset\big] \le \mathbb{E}_{U \in \mathrm{Gr}(d_0, V)}\big[|(x_0 + U) \cap B|\big] = |B|\frac{2^{d_0} - 1}{2^d - 1} < 2^{d_0}\frac{|B|}{2^d} \le 2^{d_0}\sum_{l=1}^m 2^{-c_l}.$$
   Consequently, whenever
   $$|B| < \frac{2^d - 1}{2^{d_0} - 1} \qquad \Big(\text{in particular, whenever } |B| \le 2^{d - d_0} \text{ or } \sum_{l=1}^m 2^{-c_l} \le 2^{-d_0}\Big),$$
   there exists at least one $d_0$-dimensional linear subspace $U \in \mathrm{Gr}(d_0, V)$ such that the $d_0$-dimensional affine subflat $W = x_0 + U$ satisfies **both** $x_0 \in W$ and $W \subseteq \Omega = A \setminus B$.

*Proof.*
(1) Since $0 \in U$, $x_0 = x_0 + 0 \in x_0 + U = W$. Shifting $x_0$ to $0 \in V$, $0 \notin B_l = v_l + W_l$ implies $v_l \notin W_l$, so $\widetilde{W}_l = W_l \oplus \mathbb{F}_2 v_l$ has dimension $\dim W_l + 1 = d - c_l + 1$ and $B_l = v_l + W_l = \widetilde{W}_l \setminus W_l$. Intersecting with $U$ gives $U \cap B_l = (U \cap \widetilde{W}_l) \setminus (U \cap W_l)$. Since $W_l$ is a hyperplane of $\widetilde{W}_l$, $U \cap W_l$ has codimension $0$ or $1$ in $U \cap \widetilde{W}_l$; thus $U \cap B_l \ne \emptyset \iff \dim(U \cap \widetilde{W}_l) = \dim(U \cap W_l) + 1 = s_l(U) + 1$, in which case $|(U \cap \widetilde{W}_l) \setminus (U \cap W_l)| = 2^{s_l(U)+1} - 2^{s_l(U)} = 2^{s_l(U)}$.

(2) Since $0 = x_0 \notin B_l$, every $y \in B_l$ is a non-zero vector in $V \setminus \{0\}$. Because $\mathrm{GL}(V)$ acts transitively on $V \setminus \{0\}$ and preserves the uniform distribution on $\mathrm{Gr}(d_0, V)$, for every fixed $y \in V \setminus \{0\}$ we have
$$\Pr_{U \in \mathrm{Gr}(d_0, V)}[y \in U] = \frac{|U \setminus \{0\}|}{|V \setminus \{0\}|} = \frac{2^{d_0} - 1}{2^d - 1}.$$
Summing over the $|B_l| = 2^{d - c_l}$ vectors $y \in B_l$ by linearity of expectation gives
$$\mathbb{E}_{U \in \mathrm{Gr}(d_0, V)}\big[|(x_0 + U) \cap B_l|\big] = |B_l| \frac{2^{d_0} - 1}{2^d - 1} = 2^{d - c_l} \frac{2^{d_0} - 1}{2^d - 1}.$$
For $1 \le d_0 < d$, $(2^{d_0} - 1)/(2^d - 1) = 2^{d_0 - d}(1 - 2^{-d_0})/(1 - 2^{-d}) < 2^{d_0 - d}$, so $2^{d - c_l}(2^{d_0} - 1)/(2^d - 1) < 2^{d_0 - c_l}$. Moreover, by (1), whenever $(x_0 + U) \cap B_l \ne \emptyset$ we have $|(x_0 + U) \cap B_l| = 2^{s_l(U)} \ge 1$, giving the exact conditional identity and Markov inequality $\Pr_U[(x_0 + U) \cap B_l \ne \emptyset] \le \mathbb{E}_U[|(x_0 + U) \cap B_l|]$.

(3) For any subset $B \subseteq A \setminus \{x_0\}$, every $y \in B$ has $y - x_0 \in V \setminus \{0\}$, so linearity of expectation over $y \in B$ gives $\mathbb{E}_U[|(x_0 + U) \cap B|] = |B|\frac{2^{d_0}-1}{2^d-1} \le (\sum_{l=1}^m 2^{d - c_l})\frac{2^{d_0}-1}{2^d-1} < 2^{d_0}\sum_{l=1}^m 2^{-c_l}$. Whenever $|B| < \frac{2^d - 1}{2^{d_0} - 1}$ (which holds whenever $|B| \le 2^{d - d_0}$ or $\sum_{l=1}^m 2^{-c_l} \le 2^{-d_0}$ since $2^d \frac{2^{d_0}-1}{2^d-1} < 2^{d_0}$ for $d_0 < d$), we have $\mathbb{E}_U[|(x_0 + U) \cap B|] < 1$. Since $|(x_0 + U) \cap B|$ is a non-negative integer, there exists $U \in \mathrm{Gr}(d_0, V)$ with $|(x_0 + U) \cap B| = 0$, i.e. $x_0 + U \subseteq A \setminus B = \Omega$. $\blacksquare$

---

## 2. Relative-Phase ANF Degree Reduction and the 2-Cell Quarter-Support Law (`S2781`)

Before combining Lemma 1.1 (`S2780`) with `S2545` and `S2421`–`S2422`, we prove an exact degree-reduction theorem that sharpens the Reed–Muller degree bound of `S2142` and `S2421` from $3|T|$ to **$3(|T| - 1)$** (and to effective exponent $2$ for $|T| = 2$, $0$ for $|T| = 1$).

The key observation is simple: on any affine flat $F \subseteq A_T$, picking one piece $l_1 \in T$ as phase reference and multiplying $g_T(x) = \sum_{l \in T} c_l \tau_l(x)$ by $\overline{\tau_{l_1}(x)} \in \mu_4 \subseteq R^\times$ **does not change** whether $g_T(x) \ne 0$ or whether $g_T(x) \in \varpi^{-e_{\mathrm{sh}}} R$, because $\overline{\tau_{l_1}(x)}$ is a unit of modulus $1$ and $\varpi$-adic valuation $0$ at every $x \in F$! Yet in the product
$$\overline{\tau_{l_1}(x)}\, g_T(x) = c_{l_1} + \sum_{l \in T \setminus \{l_1\}} c_l\,\big(\overline{\tau_{l_1}(x)}\tau_l(x)\big),$$
the $l_1$ term is a **constant** $c_{l_1}$ on $F$, so only the $|T| - 1$ relative phases $\tilde{\tau}_l(x) := \overline{\tau_{l_1}(x)}\tau_l(x)$ ($l \in T \setminus \{l_1\}$) vary with $x \in F$!

### Theorem 2.1 (`S2781`: Relative-Phase ANF Degree Reduction and Two-Cell Quarter-Support Law)

Let $T \subseteq [M]$ be a non-empty set of stabilizer pieces of size $m = |T| \ge 1$, let $F \subseteq A_T = \bigcap_{l \in T} A_l$ be any non-empty affine flat of dimension $d = \dim F$, and let $g_T(x) := \sum_{l \in T} c_l \tau_l(x)$ ($c_l \in K = \mathbb{Q}(i)$) on $F$, with $K$-span dimension $\rho_T(F) := \dim_K \mathrm{span}\{\tau_l|_F : l \in T\} \le m$. Fix any reference piece $l_1 \in I_F(T)$ in a basis $I_F(T) \subseteq T$ ($|I_F(T)| = \rho_T(F)$) of $\mathrm{span}_K\{\tau_l|_F : l \in T\}$.

1. **(Relative-Phase Atom Partition of Degree $\le 3(\rho_T(F) - 1) \le 3(|T| - 1)$):**
   For each $l \in I_F(T) \setminus \{l_1\}$, the relative phase $\tilde{\tau}_l(x) := \overline{\tau_{l_1}(x)}\tau_l(x)$ on $F$ is a $\mathbb{Z}_4$-quadratic phase of the form
   $$\tilde{\tau}_l(x) = \tilde{\kappa}_l\, i^{\tilde{\lambda}_l(x)} (-1)^{\tilde{q}_l(x)} \qquad (\tilde{\kappa}_l \in \mu_4,\; \tilde{\lambda}_l(x) = \lambda_l(x) \oplus \lambda_{l_1}(x)),$$
   where $\tilde{\lambda}_l : F \to \mathbb{F}_2$ has $\mathbb{F}_2$-degree $\le 1$ and $\tilde{q}_l(x) := q_l(x) \oplus q_{l_1}(x) \oplus \lambda_{l_1}(x)\tilde{\lambda}_l(x)$ has $\mathbb{F}_2$-degree $\le 2$. Let $\tilde{r}_\lambda(T, F) := \dim_{\mathbb{F}_2}\mathrm{span}\{\tilde{\lambda}_l|_F - \tilde{\lambda}_l(x_0) : l \in I_F(T) \setminus \{l_1\}\} \le \rho_T(F) - 1 \le |T| - 1$. Then for every relative-phase tuple $\tilde{\zeta} = (\tilde{\zeta}_l)_{l \in I_F(T)\setminus\{l_1\}} \in \mu_4^{I_F(T)\setminus\{l_1\}}$, the relative-phase atom
   $$\tilde{Q}_T(\tilde{\zeta}) := \big\{x \in F : \overline{\tau_{l_1}(x)}\tau_l(x) = \tilde{\zeta}_l \ \forall l \in I_F(T) \setminus \{l_1\}\big\}$$
   has indicator polynomial $\mathbf{1}_{\tilde{Q}_T(\tilde{\zeta})} : F \to \mathbb{F}_2$ of $\mathbb{F}_2$-degree at most
   $$\deg_{\mathbb{F}_2}\big(\mathbf{1}_{\tilde{Q}_T(\tilde{\zeta})}\big) \le 2\big(\rho_T(F) - 1\big) + \tilde{r}_\lambda(T, F) \le 3\big(\rho_T(F) - 1\big) \le 3(|T| - 1).$$

2. **(Degree $\le 3(|T| - 1)$ for $P_T^{\ne 0}$ and $P_T^{\mathrm{bad}}$):**
   For any integer $e_{\mathrm{sh}} \in \mathbb{Z}$, define the non-zero indicator $P_T^{\ne 0} : F \to \mathbb{F}_2$ and the non-integrality indicator $P_T^{\mathrm{bad}} : F \to \mathbb{F}_2$ by
   $$P_T^{\ne 0}(x) = 1 \iff g_T(x) \ne 0, \qquad P_T^{\mathrm{bad}}(x) = 1 \iff g_T(x) \notin \varpi^{-e_{\mathrm{sh}}} R.$$
   Because $\overline{\tau_{l_1}(x)} \in \mu_4 \subseteq R^\times$ is a unit at every $x \in F$, both $P_T^{\ne 0}$ and $P_T^{\mathrm{bad}}$ are constant on each relative-phase atom $\tilde{Q}_T(\tilde{\zeta})$ and hence are $\mathbb{F}_2$-sums of $\mathbf{1}_{\tilde{Q}_T(\tilde{\zeta})}$ over disjoint atoms. Consequently:
   $$\deg_{\mathbb{F}_2}\big(P_T^{\ne 0}\big) \le 2\big(\rho_T(F) - 1\big) + \tilde{r}_\lambda(T, F) \le 3(|T| - 1), \qquad \deg_{\mathbb{F}_2}\big(P_T^{\mathrm{bad}}\big) \le 2\big(\rho_T(F) - 1\big) + \tilde{r}_\lambda(T, F) \le 3(|T| - 1).$$
   In particular, if $P_T^{\ne 0} \not\equiv 0$ on $F$, then $|\mathrm{supp}(g_T|_F)| \ge 2^{d - (2(\rho_T(F)-1) + \tilde{r}_\lambda(T, F))} \ge 2^{d - 3(|T|-1)}$; and if $P_T^{\mathrm{bad}} \not\equiv 0$ on $F$, then $|\mathrm{supp}(P_T^{\mathrm{bad}})| \ge 2^{d - 3(|T|-1)}$.

3. **(Two-Cell Quarter-Support Law at $|T| = 2$):**
   When $|T| = 2$ ($T = \{l_1, l_2\}$), if $g_{\{l_1, l_2\}}|_F$ is neither identically zero nor everywhere non-zero on $F$ (in particular, whenever there exist $x_0 \in F$ with $g_{\{l_1, l_2\}}(x_0) \ne 0$ and $y_0 \in F$ with $g_{\{l_1, l_2\}}(y_0) = 0$), then the zero locus $\{x \in F : g_{\{l_1, l_2\}}(x) = 0\}$ is a single non-trivial relative-phase atom $\tilde{Q}_{\{l_1, l_2\}}(\zeta)$ ($\zeta = -c_{l_1}/c_{l_2} \in \mu_4$) of size at most $\frac{3}{4}|F|$, so
   $$\big|\mathrm{supp}(g_{\{l_1, l_2\}}|_F)\big| \ge \frac{1}{4}|F| = 2^{d - 2}.$$

*Proof.*
(1) Write $g_T(x) = \sum_{l \in I_F(T)} \hat{c}_l \tau_l(x)$ on $F$. Then $\overline{\tau_{l_1}(x)} g_T(x) = \hat{c}_{l_1} + \sum_{l \in I_F(T)\setminus\{l_1\}} \hat{c}_l \tilde{\tau}_l(x)$. For bits $a, b \in \{0, 1\}$, $a - b = (a \oplus b) - 2b(a \oplus b)$ in $\mathbb{Z}$, so $i^{\lambda_l(x) - \lambda_{l_1}(x)} = i^{\tilde{\lambda}_l(x)} (-1)^{\lambda_{l_1}(x)\tilde{\lambda}_l(x)}$, giving $\tilde{\tau}_l(x) = \tilde{\kappa}_l i^{\tilde{\lambda}_l(x)} (-1)^{\tilde{q}_l(x)}$ with $\deg_{\mathbb{F}_2}(\tilde{\lambda}_l) \le 1$ and $\deg_{\mathbb{F}_2}(\tilde{q}_l) \le 2$. Applying `S2142` Lemma 2.1 to the $\rho_T(F) - 1$ phases $\{\tilde{\tau}_l\}_{l \in I_F(T)\setminus\{l_1\}}$ on $F$ shows that the affine-linear parity conditions $\tilde{\lambda}_l(x) = \epsilon_l$ define an affine subflat of codimension $\le \tilde{r}_\lambda(T, F)$ (indicator degree $\le \tilde{r}_\lambda(T, F)$), and on this subflat the $\rho_T(F) - 1$ sign conditions $(-1)^{\tilde{q}_l(x)} = \sigma_l$ multiply the indicator by $\prod_{l \in I_F(T)\setminus\{l_1\}} (1 \oplus \tilde{q}_l(x) \oplus \delta_l)$ of degree $\le 2(\rho_T(F) - 1)$, giving total degree $\le 2(\rho_T(F) - 1) + \tilde{r}_\lambda(T, F) \le 3(|T| - 1)$.

(2) Since $|\tau_{l_1}(x)| = 1$ and $\tau_{l_1}(x) \in \mu_4 \subseteq R^\times$ for all $x \in F$, $g_T(x) \ne 0 \iff \overline{\tau_{l_1}(x)} g_T(x) \ne 0$ and $g_T(x) \in \varpi^{-e_{\mathrm{sh}}} R \iff \overline{\tau_{l_1}(x)} g_T(x) \in \varpi^{-e_{\mathrm{sh}}} R$. On each atom $\tilde{Q}_T(\tilde{\zeta})$, $\overline{\tau_{l_1}(x)} g_T(x)$ takes the constant value $\tilde{\Theta}(\tilde{\zeta}) := \hat{c}_{l_1} + \sum_{l \in I_F(T)\setminus\{l_1\}} \hat{c}_l \tilde{\zeta}_l$. Since $\{\tilde{Q}_T(\tilde{\zeta})\}$ partitions $F$, $P_T^{\ne 0} = \sum_{\tilde{\Theta}(\tilde{\zeta}) \ne 0} \mathbf{1}_{\tilde{Q}_T(\tilde{\zeta})} \pmod 2$ and $P_T^{\mathrm{bad}} = \sum_{\tilde{\Theta}(\tilde{\zeta}) \notin \varpi^{-e_{\mathrm{sh}}} R} \mathbf{1}_{\tilde{Q}_T(\tilde{\zeta})} \pmod 2$, both of which have degree $\le 2(\rho_T(F) - 1) + \tilde{r}_\lambda(T, F) \le 3(|T| - 1)$ by (1). The support lower bounds follow from the Reed–Muller minimum distance theorem on $F \cong \mathbb{F}_2^d$.

(3) If $g_{\{l_1, l_2\}}(y_0) = 0$ and $g_{\{l_1, l_2\}}(x_0) \ne 0$, then $c_{l_1}, c_{l_2} \ne 0$ and $\zeta := -c_{l_1}/c_{l_2} = \overline{\tau_{l_1}(y_0)}\tau_{l_2}(y_0) \in \mu_4$. Thus $\{x \in F : g_{\{l_1, l_2\}}(x) = 0\} = \{x \in F : \overline{\tau_{l_1}(x)}\tau_{l_2}(x) = \zeta\} = \tilde{Q}_{\{l_1, l_2\}}(\zeta)$. Since $g_{\{l_1, l_2\}}(x_0) \ne 0$, $\overline{\tau_{l_1}}\tau_{l_2}$ is non-constant on $F$, so by `S2341` Theorem 2.1(1) we have $|\tilde{Q}_{\{l_1, l_2\}}(\zeta)| \le \frac{3}{4}|F|$ and $|\mathrm{supp}(g_{\{l_1, l_2\}}|_F)| = |F| - |\tilde{Q}_{\{l_1, l_2\}}(\zeta)| \ge \frac{1}{4}|F| = 2^{d-2}$. $\blacksquare$

---

## 3. Point-Anchored Hybrid Sinha–Lovitz / Reed–Muller Punctured-Cell Obstruction (`S2782`)

We now combine Point-Anchored Hyperplane Elimination (`S2483`), Point-Anchored Grassmannian Slicing (`S2780`), Relative-Phase Degree Reduction (`S2781`), the Universal RREF Pivot Bound (`S2420`), and the Local Single-Flat Sinha–Lovitz Uncertainty Principle (`S2545` / `S2303`) on any punctured cell $C_T^H \setminus U_{\le T_*}$ meeting $\Lambda_k$.

### Definition 3.1 (Hybrid RM–Sinha–Lovitz Exponent $b^*(T)$ and Working Dimension Thresholds)

For any non-empty piece set $T \subseteq [M]$ of size $m = |T| \ge 1$ and phase rank $\rho_T \le m$, define the **Hybrid RM–Sinha–Lovitz Exponent**:
$$b^*(T) := \begin{cases}
0 & \text{if } |T| = 1, \\
2 & \text{if } |T| = 2, \\
\min\Big(2(\rho_T - 1) + \tilde{r}_\lambda(T),\; 12\sqrt{\rho_T \log_2(2\rho_T)}\Big) \le b^*(m) := \min\Big(3(m - 1),\; 12\sqrt{m\log_2(2m)}\Big) & \text{if } |T| \ge 3,
\end{cases}$$
and for any Dicke layer $k \ge 1$ (with $D_k(d_0) = \sum_{j=0}^k \binom{d_0}{j}$), define the integer dimension thresholds:
$$d_{\mathrm{SL-RM}}(T, k) := \min\big\{d_0 \in \mathbb{N} : 2^{d_0 - b^*(T)} > D_k(d_0)\big\}, \qquad d^+_{\mathrm{SL-RM}}(T, k) := \min\big\{d_0 \in \mathbb{N} : 2^{d_0 - b^*(T) - 1} > D_k(d_0)\big\}.$$

The exact values of $b^*(m)$, $d_{\mathrm{SL-RM}}(m, k)$, and $d^+_{\mathrm{SL-RM}}(m, k)$ for fixed $k \in \{2, 3, 5\}$ (computed in `scripts/r31_25_local_sl_kraft_slicing_verify.py`) are:

| Cell size $m = \|T\|$ | $b^*(m)$ | Active Regime | $k = 2$: $(d_{\mathrm{SL-RM}}, d^+_{\mathrm{SL-RM}})$ | $k = 3$: $(d_{\mathrm{SL-RM}}, d^+_{\mathrm{SL-RM}})$ | $k = 5$: $(d_{\mathrm{SL-RM}}, d^+_{\mathrm{SL-RM}})$ |
|---|---|---|---|---|---|
| $m = 1$ | $0$ | Exact unit modulus | $(3, 6)$ | $(4, 8)$ | $(6, 12)$ |
| $m = 2$ | $2$ | `S2341` $1/4$-atom bound | $(7, 9)$ | $(10, 11)$ | $(14, 16)$ |
| $m = 3$ | $6$ | Relative-phase RM $3(m-1)$ | $(13, 14)$ | $(16, 17)$ | $(21, 23)$ |
| $m = 4$ | $9$ | Relative-phase RM $3(m-1)$ | $(17, 18)$ | $(20, 21)$ | $(26, 27)$ |
| $m = 5$ | $12$ | Relative-phase RM $3(m-1)$ | $(20, 21)$ | $(24, 25)$ | $(30, 31)$ |
| $m = 10$ | $27$ | Relative-phase RM $3(m-1)$ | $(37, 38)$ | $(41, 42)$ | $(48, 50)$ |
| $m = 116$ | $345$ | Crossover ($345 \approx 345.0$) | $(361, 363)$ | $(368, 369)$ | $(381, 382)$ |
| $m = 200$ | $498.94$ | Sinha–Lovitz $12\sqrt{m\log_2(2m)}$ | $(516, 517)$ | $(524, 525)$ | $(538, 539)$ |

### Theorem 3.2 (`S2782`: Point-Anchored Hybrid Sinha–Lovitz and Reed–Muller Punctured-Cell Obstruction Theorem)

Let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ on $\mathbb{F}_2^n$ ($n \ge k \ge 1$), fix a dimension threshold $T_* \ge k$, and set $L = \{l \in [M] : \dim A_l \le T_*\}$, $H = [M] \setminus L$, and $U_{\le T_*} = \bigcup_{l \in L} A_l$. Let $T \subseteq H$ ($|T| \ge 1$) be any high cell such that $(C_T^H \setminus U_{\le T_*}) \cap \Lambda_k \ne \emptyset$, and fix **any** anchor point
$$x_0 \in (C_T^H \setminus U_{\le T_*}) \cap \Lambda_k.$$
For each $l \in [M] \setminus T$ with $B_l := A_T \cap A_l \ne \emptyset$, let $c_l := \mathrm{codim}_{A_T}(B_l) \ge 1$. Partition $\{l \in H \setminus T : B_l \ne \emptyset\} = S_{\mathrm{low}} \sqcup S_{\mathrm{high}}$ into any two disjoint subsets, and let
$$F := \bigcap_{l \in S_{\mathrm{low}}} H_l(x_0) \subseteq A_T \qquad \big(x_0 \in F \cap \Lambda_k,\quad r_{\mathrm{low}} := \mathrm{codim}_{A_T}(F) \le |\{B_l : l \in S_{\mathrm{low}}\}| \le |S_{\mathrm{low}}|\big)$$
be a point-anchored hyperplane-coset slice (`S2483`) avoiding $\bigcup_{l \in S_{\mathrm{low}}} B_l$. Put $d' := \dim F = \dim A_T - r_{\mathrm{low}}$. Then:

1. **(Impossibility of Unpunctured Point-Anchored $d_0$-Subflats for $d_0 \ge d_{\mathrm{SL-RM}}(T, k)$):**
   There **cannot** exist any affine subflat $W \subseteq C_T^H \setminus U_{\le T_*}$ of dimension $d_0 \ge d_{\mathrm{SL-RM}}(T, k)$ such that $x_0 \in W$ (or more generally $W \cap \Lambda_k \ne \emptyset$). Consequently, if $d' = \dim F > d_0 := d_{\mathrm{SL-RM}}(T, k)$, then applying Lemma 1.1(3) (`S2780`) inside $F$ at the anchor point $x_0 \in F \cap \Lambda_k$ forces the remaining punctures $S_{\mathrm{high}} \cup L$ to violate the Point-Anchored Kraft Subcritical Threshold:
   $$\frac{\big|F \cap \big(\bigcup_{l \in S_{\mathrm{high}}} B_l \cup U_{\le T_*}\big)\big|}{|F|} \ge \frac{1}{2^{d'}} \left\lceil \frac{2^{d'} - 1}{2^{d_0} - 1} \right\rceil > 2^{-d_{\mathrm{SL-RM}}(T, k)},$$
   $$\sum_{l \in S_{\mathrm{high}} \cup L : B_l \cap F \ne \emptyset} 2^{-\mathrm{codim}_F(B_l \cap F)} > 2^{-d_{\mathrm{SL-RM}}(T, k)}.$$

2. **(Sharpened Direct-$F$ and Few-Puncture Grassmannian Support Lower Bound):**
   On $F$ itself (and on a random $d_0$-dimensional subspace $W = x_0 + U \subseteq F$ through $x_0$ for any $d^+_{\mathrm{SL-RM}}(T, k) \le d_0 \le d'$), we have $g_T^H(x_0) = 1 \ne 0$ and $\mathrm{supp}(g_T^H|_F) \subseteq (F \cap \Lambda_k) \cup \big(F \cap (\bigcup_{l \in S_{\mathrm{high}}} B_l \cup U_{\le T_*})\big)$. Consequently, whenever $d' = \dim F \ge d^+_{\mathrm{SL-RM}}(T, k)$:
   $$\sum_{l \in S_{\mathrm{high}} \cup L : B_l \cap F \ne \emptyset} 2^{-\mathrm{codim}_F(B_l \cap F)} \ge \frac{\big|F \cap \big(\bigcup_{l \in S_{\mathrm{high}}} B_l \cup U_{\le T_*}\big)\big|}{|F|} \ge 2^{-b^*(T)} - \frac{D_k(d')}{2^{d'}} > 2^{-b^*(T) - 1}.$$

3. **(Forced Low-Codimension Cut Rank $r_{\mathrm{low}}(T, c_*) \ge k_0 + 1$):**
   Fix any integer $k_0 \ge 0$ and set the codimension threshold
   $$c_* := \lceil b^*(T) \rceil + k_0 + \lceil \log_2(2|H \setminus T| + 1) \rceil + 1,$$
   with $S_{\mathrm{low}}(T, c_*) := \{l \in H \setminus T : 1 \le c_l \le c_*\}$ and $S_{\mathrm{high}}(T, c_*) := \{l \in H \setminus T : c_l > c_*\}$. If
   $$\dim A_T \ge \max\Big(T_* + \lceil b^*(T) \rceil + k_0 + \lceil \log_2(2|L| + 1) \rceil + 2,\; k_0 + d^+_{\mathrm{SL-RM}}(T, k)\Big),$$
   then **every** point-anchored slice $F = \bigcap_{l \in S_{\mathrm{low}}(T, c_*)} H_l(x_0) \subseteq A_T$ satisfies
   $$|S_{\mathrm{low}}(T, c_*)| \ge |\{B_l : l \in S_{\mathrm{low}}(T, c_*)\}| \ge r_{\mathrm{low}}(T, c_*) = \mathrm{codim}_{A_T}(F) \ge k_0 + 1.$$
   In particular, there exist $k_0 + 1$ punctures $l_1, \dots, l_{k_0+1} \in S_{\mathrm{low}}(T, c_*)$ with $\mathrm{codim}_{A_T}(A_T \cap A_{l_i}) \le c_*$ whose separating hyperplanes $H_{l_1}(x_0), \dots, H_{l_{k_0+1}}(x_0)$ have linearly independent normal covectors in $(\mathrm{dir}(A_T))^*$.

*Proof.*
(1) Suppose for contradiction that $W \subseteq C_T^H \setminus U_{\le T_*}$ is an affine flat of dimension $d_0 \ge d_{\mathrm{SL-RM}}(T, k)$ containing $x_0 \in \Lambda_k$. Since $W \subseteq C_T^H \setminus U_{\le T_*}$, no piece in $[M] \setminus T$ is active on $W$, so $g_T^H(x) = \mathbf{1}_{\Lambda_k}(x)$ for all $x \in W$. Since $x_0 \in W \cap \Lambda_k$, $g_T^H(x_0) = 1 \ne 0$, while $g_T^H(x) = 0$ for all $x \in W \setminus \Lambda_k$. Thus $\mathrm{supp}(g_T^H|_W) = W \cap \Lambda_k$, which by the RREF Pivot Bound (`S2420`) has size $|W \cap \Lambda_k| \le D_k(d_0)$. On the other hand, by Theorem 2.1(2)–(3) (`S2781`) and `S2303`/`S2545` applied on $W \cong \mathbb{F}_2^{d_0}$:
- For $|T| = 1$, $|g_{\{l\}}^H(x)| = |c_l| = 1$ on all of $W$, so $|\mathrm{supp}(g_{\{l\}}^H|_W)| = 2^{d_0} = 2^{d_0 - b^*(1)}$.
- For $|T| = 2$, if $W \setminus \Lambda_k = \emptyset$ then $|W \cap \Lambda_k| = 2^{d_0} \ge 2^{d_0 - 2}$, and if $W \setminus \Lambda_k \ne \emptyset$ then $g_{\{l_1, l_2\}}^H|_W$ takes both $1$ and $0$ on $W$, so Theorem 2.1(3) gives $|\mathrm{supp}(g_{\{l_1, l_2\}}^H|_W)| \ge 2^{d_0 - 2} = 2^{d_0 - b^*(2)}$.
- For $|T| \ge 3$, Theorem 2.1(2) gives $|\mathrm{supp}(g_T^H|_W)| \ge 2^{d_0 - (2(\rho_T - 1) + \tilde{r}_\lambda(T))}$ and `S2303`(2) gives $|\mathrm{supp}(g_T^H|_W)| \ge 2^{d_0 - 12\sqrt{\rho_T\log_2(2\rho_T)}}$, so $|\mathrm{supp}(g_T^H|_W)| \ge 2^{d_0 - b^*(T)}$.
In all cases, $D_k(d_0) \ge |W \cap \Lambda_k| = |\mathrm{supp}(g_T^H|_W)| \ge 2^{d_0 - b^*(T)}$, contradicting $d_0 \ge d_{\mathrm{SL-RM}}(T, k)$!
Finally, inside $F \ni x_0$, we have $F \cap (C_T^H \setminus U_{\le T_*}) = F \setminus \big(F \cap (\bigcup_{l \in S_{\mathrm{high}}} B_l \cup U_{\le T_*})\big)$ because $F \cap B_l = \emptyset$ for all $l \in S_{\mathrm{low}}$. Since no unpunctured $d_0$-subflat $W = x_0 + U \subseteq F \cap (C_T^H \setminus U_{\le T_*})$ can exist, Lemma 1.1(3) (`S2780`) forces $|F \cap (\bigcup_{l \in S_{\mathrm{high}}} B_l \cup U_{\le T_*})| \ge \frac{2^{d'}-1}{2^{d_0}-1} > 2^{d' - d_0}$.

(2) Applying the same support lower bound $|\mathrm{supp}(g_T^H|_F)| \ge 2^{d' - b^*(T)}$ directly on the unpunctured flat $F \cong \mathbb{F}_2^{d'}$ (where $x_0 \in F$ ensures $g_T^H(x_0) = 1 \ne 0$, and $F \cap \Lambda_k$ is empty if $|T|=2$ with $g_T^H|_F$ non-vanishing on $F$), and noting that $\mathrm{supp}(g_T^H|_F) \subseteq (F \cap \Lambda_k) \cup \big(F \cap (\bigcup_{l \in S_{\mathrm{high}}} B_l \cup U_{\le T_*})\big)$ with $|F \cap \Lambda_k| \le D_k(d')$ (`S2420`), we obtain
$$\big|F \cap \big(\bigcup_{l \in S_{\mathrm{high}}} B_l \cup U_{\le T_*}\big)\big| \ge 2^{d' - b^*(T)} - D_k(d') > 2^{d' - b^*(T) - 1}$$
whenever $d' \ge d^+_{\mathrm{SL-RM}}(T, k)$. Dividing by $|F| = 2^{d'}$ gives the stated bound.

(3) Suppose for contradiction that $r_{\mathrm{low}}(T, c_*) \le k_0$. Then $d' = \dim F = \dim A_T - r_{\mathrm{low}}(T, c_*) \ge \dim A_T - k_0 \ge d^+_{\mathrm{SL-RM}}(T, k)$. For every $l \in S_{\mathrm{high}}(T, c_*)$ with $B_l \cap F \ne \emptyset$, `S2483`(3) gives
$$\mathrm{codim}_F(B_l \cap F) \ge c_l - r_{\mathrm{low}}(T, c_*) \ge (c_* + 1) - k_0 = \lceil b^*(T) \rceil + \lceil \log_2(2|H \setminus T| + 1) \rceil + 2.$$
For every $m \in L$ with $B_m \cap F \ne \emptyset$, $\dim(B_m \cap F) \le \dim A_m \le T_*$, so
$$\mathrm{codim}_F(B_m \cap F) \ge d' - T_* \ge (\dim A_T - k_0) - T_* \ge \lceil b^*(T) \rceil + \lceil \log_2(2|L| + 1) \rceil + 2.$$
Summing $2^{-\mathrm{codim}_F(B_l \cap F)}$ over $l \in S_{\mathrm{high}}(T, c_*) \cup L$ gives
$$\sum_{l \in S_{\mathrm{high}}(T, c_*) \cup L : B_l \cap F \ne \emptyset} 2^{-\mathrm{codim}_F(B_l \cap F)} \le \frac{|H \setminus T|}{2|H \setminus T| + 1} 2^{-\lceil b^*(T)\rceil - 1} + \frac{|L|}{2|L| + 1} 2^{-\lceil b^*(T)\rceil - 1} < 2^{-b^*(T) - 1},$$
which contradicts (2)! Hence $r_{\mathrm{low}}(T, c_*) \ge k_0 + 1$. $\blacksquare$

---

## 4. Punctured-Flat Local Sinha–Lovitz Cluster Lower Bound & Sharpened Downward-Induction Cell Pruning (`S2783`)

We now record two immediate consequences of Theorems 2.1 and 3.2 (`S2781`, `S2782`):
1. A **punctured-flat generalization of `S2545`(3)** showing that even when an intersection flat $A_T$ is punctured by arbitrary low-codimension subflats $S_{\mathrm{low}}$ and high-codimension subflats $S_{\mathrm{high}} \cup L$, any cell $T$ meeting $\Lambda_k \setminus U_{\le T_*}$ in the Kraft subcritical regime requires $|T| = \Omega((\dim A_T - r_{\mathrm{low}})^2 / \log(\dim A_T))$;
2. A **sharpened downward-induction cell-pruning theorem** improving `S2422` across all multiplicities $\mu_0 \ge 1$ by replacing $3m$ with $b^*(m)$.

### Theorem 4.1 (`S2783`: Punctured-Flat Local Sinha–Lovitz Cluster Lower Bound and Sharpened Downward-Induction Cell Pruning)

In the setting of Theorem 3.2 (`S2782`):

1. **(Punctured-Flat Local Sinha–Lovitz Cluster Multiplicity Lower Bound):**
   Let $T \subseteq H$ be any cell with $(C_T^H \setminus U_{\le T_*}) \cap \Lambda_k \ne \emptyset$ (witnessed by $x_0$), and let $F = \bigcap_{l \in S_{\mathrm{low}}} H_l(x_0) \subseteq A_T$ be a point-anchored coset of dimension $d' = \dim A_T - r_{\mathrm{low}} \ge 2k$ avoiding $S_{\mathrm{low}} \subseteq H \setminus T$. If the remaining punctures $S_{\mathrm{high}} \cup L$ on $F$ satisfy
   $$\frac{\big|F \cap \big(\bigcup_{l \in S_{\mathrm{high}}} B_l \cup U_{\le T_*}\big)\big|}{2^{d'}} \le 2^{-12\sqrt{\rho_T(F)\log_2(2\rho_T(F))} - 1},$$
   then the local phase rank $\rho_T(F) \le |T|$ on $F$ must satisfy
   $$12\sqrt{\rho_T(F)\log_2\big(2\rho_T(F)\big)} \ge d' - \log_2 D_k(d') - 1 \ge d' - k\log_2 d' - 2,$$
   and therefore
   $$|T| \ge \rho_T(F) \ge \frac{\big(\dim A_T - r_{\mathrm{low}} - k\log_2(\dim A_T) - 2\big)^2}{288\log_2(\dim A_T) + O(1)} = \Omega\!\left(\frac{(\dim A_T - r_{\mathrm{low}})^2}{\log(\dim A_T)}\right).$$

2. **(Sharpened Downward-Induction Cutoff $d_{\mathrm{cut}}^{\mathrm{SL-RM}}(m)$ Improving `S2422`):**
   Let $\mu_0 \ge 1$ be an integer, and suppose $\mathrm{Ov}_{\mu_0+1}(H_{\mathrm{deep}}) \setminus U_{\le T_*} = \emptyset$ (or restrict outside an exceptional flat union covering $\mathrm{Ov}_{\mu_0+1}(H_{\mathrm{deep}}) \setminus U_{\le T_*}$ absorbed into $U_{\le T_*}$). Define recursively from $m = \mu_0 + 1$ down to $m = 1$:
   $$d_{\mathrm{cut}}^{\mathrm{SL-RM}}(\mu_0 + 1) := T_*, \qquad d_{\mathrm{cut}}^{\mathrm{SL-RM}}(m) := d_{\mathrm{cut}}^{\mathrm{SL-RM}}(m + 1) + \lceil b^*(m) \rceil + \lceil \log_2 M \rceil + 1 \quad (1 \le m \le \mu_0),$$
   so that explicitly
   $$d_{\mathrm{cut}}^{\mathrm{SL-RM}}(m) = T_* + \sum_{j=m}^{\mu_0} \lceil b^*(j) \rceil + (\mu_0 - m + 1)\big(\lceil \log_2 M \rceil + 1\big),$$
   where $\sum_{j=1}^{\mu_0} \lceil b^*(j) \rceil = 0$ ($\mu_0=1$), $2$ ($\mu_0=2$, vs. $9$ in `S2422`), $8$ ($\mu_0=3$, vs. $18$ in `S2422`), $17$ ($\mu_0=4$, vs. $30$ in `S2422`), $29$ ($\mu_0=5$, vs. $45$ in `S2422`), and $O(\mu_0^{3/2}\sqrt{\log\mu_0})$ for large $\mu_0$ (vs. $\frac{3}{2}\mu_0(\mu_0+1)$ in `S2422`). Then:
   - **(a) Deep Carry Pruning:** Every flat-closed $T \subseteq H_{\mathrm{deep}}$ ($1 \le |T| \le \mu_0$) whose proper flat-closed supersets $T' \supsetneq T$ satisfy $\dim A_{T'} \le d_{\mathrm{cut}}^{\mathrm{SL-RM}}(|T|+1)$ has $g_T^{\mathrm{deep}}(x) \in \varpi^{-e_{\mathrm{sh}}} R$ for **all** $x \in A_T$ whenever $\dim A_T > d_{\mathrm{cut}}^{\mathrm{SL-RM}}(|T|)$.
   - **(b) Full-Web Outside-Layer Vanishing:** At $e_{\mathrm{sh}} = 0$, every flat-closed $T \subseteq H$ ($1 \le |T| \le \mu_0$) whose proper flat-closed supersets $T' \supsetneq T$ meeting $A_T \setminus U_{\le T_*}$ satisfy $\dim A_{T'} \le d_{\mathrm{cut}}^{\mathrm{SL-RM}}(|T|+1)$ satisfies
     $$\dim A_T \ge \max\Big(d_{\mathrm{cut}}^{\mathrm{SL-RM}}(|T|) + 1,\; d^+_{\mathrm{SL-RM}}(|T|, k)\Big) \implies g_T^H(x) = 0 \ \forall x \in A_T \quad \text{and} \quad (C_T^H \setminus U_{\le T_*}) \cap \Lambda_k = \emptyset.$$

*Proof.*
(1) By `S2303`(2) / `S2545`(3) applied to the non-zero function $g_T^H|_F$ on $F \cong \mathbb{F}_2^{d'}$ ($g_T^H(x_0) = 1$), $|\mathrm{supp}(g_T^H|_F)| / 2^{d'} \ge 2^{-12\sqrt{\rho_T(F)\log_2(2\rho_T(F))}}$. Since $\mathrm{supp}(g_T^H|_F) \subseteq (F \cap \Lambda_k) \cup \big(F \cap (\bigcup_{l \in S_{\mathrm{high}}} B_l \cup U_{\le T_*})\big)$ and the second term has density $\le \frac{1}{2} 2^{-12\sqrt{\rho_T(F)\log_2(2\rho_T(F))}}$, we must have $D_k(d') 2^{-d'} \ge |F \cap \Lambda_k| 2^{-d'} \ge \frac{1}{2} 2^{-12\sqrt{\rho_T(F)\log_2(2\rho_T(F))}}$. Taking base-2 logarithms and using $\log_2 D_k(d') \le k\log_2 d' + 1$ for $d' \ge 2k$ yields the stated lower bound on $\rho_T(F) \le |T|$.

(2) In `S2422`, the factor $3m$ came from $\deg_{\mathbb{F}_2}(P_T^{\mathrm{bad}}) \le 3m$ and $\deg_{\mathbb{F}_2}(P_T^{\ne 0}) \le 3m$. By Theorem 2.1(2) (`S2781`), $\deg_{\mathbb{F}_2}(P_T^{\mathrm{bad}}) \le 3(m-1)$ (and for $m=2$, by `S2242`(2) and `S2341`(1), if $P_{\{l_1, l_2\}}^{\mathrm{bad}} \not\equiv 0$ on $A_{\{l_1, l_2\}}$ while vanishing on $C_{\{l_1, l_2\}}^{\mathrm{deep}} \setminus U_{\le T_*}$, then either $C_{\{l_1, l_2\}}^{\mathrm{deep}} \setminus U_{\le T_*} = \emptyset$ so $|(A_T \cap U_{\le T_*}) \cup U_T^{\mathrm{deep}}| = 2^d \ge 2^{d-2}$, or $C_{\{l_1, l_2\}}^{\mathrm{deep}} \setminus U_{\le T_*} \subseteq Q_{12}(\zeta_{12})$ has density $\le 3/4$ so $|(A_T \cap U_{\le T_*}) \cup U_T^{\mathrm{deep}}| \ge \frac{1}{4} 2^d = 2^{d-2} = 2^{d - b^*(2)}$!). Likewise, on the full high web $H$ ($e_{\mathrm{sh}} = 0$), Theorem 3.2(2) (`S2782`) with $S_{\mathrm{low}} = \emptyset$ ($F = A_T$) gives $|\mathrm{supp}(g_T^H|_{A_T})| \ge 2^{d - b^*(m)}$ whenever $g_T^H \not\equiv 0$ on $A_T$. Since $|(A_T \cap U_{\le T_*}) \cup U_T^H| < M \cdot 2^{d_{\mathrm{cut}}^{\mathrm{SL-RM}}(m+1)} \le 2^{d_{\mathrm{cut}}^{\mathrm{SL-RM}}(m+1) + \lceil\log_2 M\rceil} \le 2^{d - \lceil b^*(m)\rceil - 2}$ for $d \ge d_{\mathrm{cut}}^{\mathrm{SL-RM}}(m) + 1$, both (a) and (b) follow identically to `S2422`. $\blacksquare$

---

## 5. Affine-Hull Codimension-1 Peeling, Codimension-1 Intersection Forcing, and Deep 3-Cell Top-Pair Phase Locking (`S2784`)

Finally, we specialize our punctured-flat slicing machinery to the core Wave 2 obstacle for fixed $k \in \{2, 3, 5\}$: bounding and eliminating high-dimensional 3-cells $T = \{l_1, l_2, l_3\} \in \binom{H_{\mathrm{deep}}}{3}$ in $\mathrm{Ov}_3(H_{\mathrm{deep}}) \setminus U_{\le T_*}$.

We establish two new structural mechanisms on $A_T$:
1. **Affine-Hull Compression & Codimension-1 Intersection Flat Forcing:** By `S2484`(1), passing from $A_T$ to the cell affine hull $F_*(T) := \mathrm{aff}_{\mathbb{F}_2}(C_T^H \setminus U_{\le T_*}) \subseteq A_T$ preserves $100\%$ of $C_T^H \setminus U_{\le T_*}$, bounds $|(C_T^H \setminus U_{\le T_*}) \cap \Lambda_k| \le D_k(\dim F_*(T))$ (`S2420`), and eliminates **all** codimension-1 punctures ($c^*_l \ge 2$ in $F_*(T)$). What happened to the codimension-1 punctures that were peeled away when passing from $A_T$ to $F_*(T)$? Because a codimension-1 puncture $B_l \subset A_T \setminus \{x_0\}$ **is** an entire affine hyperplane $\{\alpha_l(x) = 1\}$ of $A_T$, any $s$ functionally independent codimension-1 punctures $B_{l_1}, \dots, B_{l_s}$ of $A_T$ have **non-empty simultaneous intersection** $B_{l_1} \cap \dots \cap B_{l_s} = A_{T \cup \{l_1, \dots, l_s\}}$ of **exact dimension $\dim A_T - s$**! In particular, at $|T| = 3$ and $\mu_0 = 3$, even **ONE** codimension-1 puncture $B_{l_4}$ of $A_{123}$ is itself a 4-way intersection flat $A_{1234} = B_{l_4} \subseteq A_{123} \cap \mathrm{Ov}_4(H)$ of dimension $\dim A_{123} - 1$ covering $50\%$ of $A_{123}$!
2. **Universal Deep 3-Cell Top-Pair Linear/Quadratic Phase Locking:** By `S2344`(3) (and `S2602`), every non-empty deep 3-cell $C_{\{l_1, l_2, l_3\}}^{\mathrm{deep}} \setminus U_{\le T_*}$ has valuation profile $e_1 = e_2 > e_3 \ge e_{\mathrm{sh}} + 1$. We prove that for **every** gap $e_1 - e_3 \ge 1$ (including $e_1 - e_3 = 1$ and $e_1 - e_3 = 2$, not just $e_1 - e_3 \ge 3$!), the top pair $\{l_1, l_2\}$ alone obeys a degree-1 linear parity lock modulo $\varpi^2$ and a degree-2 quadratic phase lock modulo $\varpi^3$, reducing the effective Reed–Muller degree on $A_{123}$ from $b^*(3) = 6$ down to **$1$ or $2$** (support density $\ge 1/4$, i.e. $b^{\mathrm{top}}(3) = 2$)!

### Theorem 5.1 (`S2784`: Affine-Hull Codimension-1 Peeling, Codimension-1 Intersection Forcing, and Deep 3-Cell Top-Pair Phase Locking)

Let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ on $\mathbb{F}_2^n$ ($n \ge k \ge 2$).

1. **(Cell Affine-Hull Layer Capacity and Codimension-1 Intersection Flat Forcing):**
   Let $T \subseteq H$ be any cell with $C_T^H \setminus U_{\le T_*} \ne \emptyset$, pick $x_0 \in C_T^H \setminus U_{\le T_*}$, and let $F_*(T) := \mathrm{aff}_{\mathbb{F}_2}(C_T^H \setminus U_{\le T_*}) \subseteq A_T$ have dimension $d_*(T) := \dim F_*(T)$. Then:
   - $(C_T^H \setminus U_{\le T_*}) \cap \Lambda_k \subseteq F_*(T) \cap \Lambda_k$, so $h_{(C_T^H \setminus U_{\le T_*}) \cap \Lambda_k}(k) \le h_{F_*(T)}(k) = D_k\big(d_*(T)\big)$ and $|(C_T^H \setminus U_{\le T_*}) \cap \Lambda_k| \le D_k(d_*(T))$, while every active puncture $B_l \cap F_*(T) \ne \emptyset$ ($l \in [M] \setminus T$) satisfies $\mathrm{codim}_{F_*(T)}(B_l \cap F_*(T)) \ge 2$.
   - Let $S_1(T) := \{l \in H \setminus T : \mathrm{codim}_{A_T}(B_l) = 1\}$ be the codimension-1 punctures of $A_T$, where each $B_l = \{x \in A_T : \alpha_l(x) = 1\}$ ($\alpha_l(x_0) = 0$), and let $s_1(T) := \dim_{\mathbb{F}_2}\mathrm{span}\{d\alpha_l : l \in S_1(T)\}$. Then for any $1 \le s \le s_1(T)$ and any $l_1, \dots, l_s \in S_1(T)$ with $d\alpha_{l_1}, \dots, d\alpha_{l_s}$ linearly independent on $A_T$, the simultaneous intersection
     $$A_{T \cup \{l_1, \dots, l_s\}} = B_{l_1} \cap \dots \cap B_{l_s} = \big\{x \in A_T : \alpha_{l_1}(x) = \dots = \alpha_{l_s}(x) = 1\big\} \subseteq A_T \cap \mathrm{Ov}_{|T| + s}(H)$$
     is a **non-empty affine subflat of $A_T$ of exact dimension $\dim A_T - s$**. In particular, if $s_1(T) \ge \mu_0 + 1 - |T|$, then $A_T \cap \mathrm{Ov}_{\mu_0+1}(H)$ contains a single affine subflat of dimension $\dim A_T - (\mu_0 + 1 - |T|)$.

2. **(Universal Deep 3-Cell Top-Pair Phase Locking Across All Gaps $e_1 - e_3 \ge 1$):**
   Let $T = \{l_1, l_2, l_3\} \in \binom{H_{\mathrm{deep}}}{3}$ be a deep triple ($\varpi^3$-normalized as $c_{l_i} = \varpi^{-e_i}(1 + \varpi^3 r_i)$ via `S2342`) with $C_T^{\mathrm{deep}} \setminus U_{\le T_*} \ne \emptyset$, so $e_1 = e_2 > e_3 \ge e_{\mathrm{sh}} + 1$ by `S2344`(3). Write $\overline{\tau_{l_1}(x)}\tau_{l_2}(x) = i^{\tilde{\lambda}_{12}(x)}(-1)^{\tilde{q}_{12}(x)}$ and $\overline{\tau_{l_1}(x)}\tau_{l_3}(x) = i^{\tilde{\lambda}_{13}(x)}(-1)^{\tilde{q}_{13}(x)}$ on $A_{123} = A_{l_1} \cap A_{l_2} \cap A_{l_3}$. Then at **every** point $x \in C_T^{\mathrm{deep}} \setminus U_{\le T_*}$:
   - **(a) Gap $e_1 - e_3 = 1$ (Modulo-$\varpi^2$ Odd-Parity Linear Lock & Modulo-$\varpi^3$ Quadratic Lock):**
     We have $\overline{\tau_{l_1}(x)}\tau_{l_2}(x) \in \{i, -i\}$, so the degree-1 affine linear function $\tilde{\lambda}_{12}(x)$ satisfies
     $$\tilde{\lambda}_{12}(x) = \lambda_{l_1}(x) \oplus \lambda_{l_2}(x) \equiv 1 \pmod 2 \qquad \forall x \in C_T^{\mathrm{deep}} \setminus U_{\le T_*}.$$
     Furthermore, on any affine subflat $F \subseteq A_{123}$ where $\tilde{\lambda}_{12}|_F \equiv 1$, writing $\overline{\tau_{l_1}(x)}\tau_{l_2}(x) = i (-1)^{\tilde{q}_{12}(x)}$, whenever $\varpi^{e_1} t_{\mathrm{deep}}(x) \equiv 0 \pmod{\varpi^3}$ (which holds on all of $C_T^{\mathrm{deep}} \setminus U_{\le T_*}$ when $e_3 \ge e_{\mathrm{sh}} + 2$, and on all outside-layer points $(C_T^H \setminus U_{\le T_*}) \setminus \Lambda_k$ when $e_{\mathrm{sh}} = 0$ and $e_3 = 1$), the degree-2 quadratic phase $\tilde{q}_{12}(x)$ is locked to $\tilde{\lambda}_{13}(x)$:
     $$\tilde{q}_{12}(x) \oplus \tilde{\lambda}_{13}(x) \equiv 0 \pmod 2.$$
   - **(b) Gap $e_1 - e_3 \ge 2$ (Modulo-$\varpi^2$ Even-Parity Linear Lock & Modulo-$\varpi^3$ Atom Lock):**
     We have $\overline{\tau_{l_1}(x)}\tau_{l_2}(x) \in \{1, -1\}$, so the degree-1 affine linear function $\tilde{\lambda}_{12}(x)$ satisfies
     $$\tilde{\lambda}_{12}(x) = \lambda_{l_1}(x) \oplus \lambda_{l_2}(x) \equiv 0 \pmod 2 \qquad \forall x \in C_T^{\mathrm{deep}} \setminus U_{\le T_*}.$$
     Furthermore, whenever $\varpi^{e_1} t_{\mathrm{deep}}(x) \equiv 0 \pmod{\varpi^3}$, the degree-2 phase $\tilde{q}_{12}(x)$ is locked to $\tilde{q}_{12}(x) \equiv 0 \pmod 2$ (i.e. $\overline{\tau_{l_1}(x)}\tau_{l_2}(x) = +1$) if $e_1 - e_3 = 2$, and $\tilde{q}_{12}(x) \equiv 1 \pmod 2$ (i.e. $\overline{\tau_{l_1}(x)}\tau_{l_2}(x) = -1$) if $e_1 - e_3 \ge 3$.

3. **(Quarter-Flat 4-Overlap Forcing on Non-Collapsed Deep 3-Cells):**
   Consequently, for every non-empty deep 3-cell $T = \{l_1, l_2, l_3\} \in \binom{H_{\mathrm{deep}}}{3}$ (with $e_3 \ge e_{\mathrm{sh}} + 2$, or on the full high web $H$ at $e_{\mathrm{sh}} = 0$) and every affine subflat $F \subseteq A_{123}$ on which the locked degree-$\le 2$ pair invariant $(\tilde{\lambda}_{12}, \tilde{q}_{12} \oplus \mathbf{1}_{e_1-e_3=1}\tilde{\lambda}_{13})$ is non-constant, at least $\frac{1}{4}|F| = 2^{\dim F - 2}$ points of $F$ lie outside $C_T^{\mathrm{deep}} \setminus (U_{\le T_*} \cup \Lambda_k)$, forcing
   $$\big|F \cap \big(U_{\le T_*} \cup \mathrm{Ov}_4(H_{\mathrm{deep}})\big)\big| \ge 2^{\dim F - 2} - D_k(\dim F).$$

*Proof.*
(1) The first claim combines `S2484`(1) and `S2420`(1) on $F_*(T)$. For the second claim, each $l \in S_1(T)$ has $\mathrm{codim}_{A_T}(B_l) = 1$ and $x_0 \notin B_l$, so $B_l$ is an affine hyperplane of $A_T$ not containing $x_0$. Hence there is a unique affine functional $\alpha_l : A_T \to \mathbb{F}_2$ with $\alpha_l(x_0) = 0$ and $B_l = \{x \in A_T : \alpha_l(x) = 1\}$. If $d\alpha_{l_1}, \dots, d\alpha_{l_s} \in (\mathrm{dir}(A_T))^*$ are linearly independent, the affine map $(\alpha_{l_1}, \dots, \alpha_{l_s}) : A_T \to \mathbb{F}_2^s$ is surjective with fibres of dimension $\dim A_T - s$, so its $(1, \dots, 1)$-fibre $\bigcap_{i=1}^s B_{l_i} = A_{T \cup \{l_1, \dots, l_s\}}$ is a non-empty affine subflat of dimension $\dim A_T - s$.

(2) Multiply $g_T^{\mathrm{deep}}(x) = t_{\mathrm{deep}}(x) \in \varpi^{-e_{\mathrm{sh}}} R$ by $\varpi^{e_1}\overline{\tau_{l_1}(x)}$. Since $c_{l_i} = \varpi^{-e_i}(1 + \varpi^3 r_i)$ with $e_1 = e_2 > e_3 \ge e_{\mathrm{sh}} + 1$, we obtain for every $x \in C_T^{\mathrm{deep}} \setminus U_{\le T_*}$:
$$1 + \zeta_{12}(x) + \varpi^{e_1 - e_3}\zeta_{13}(x) \equiv \varpi^{e_1} \overline{\tau_{l_1}(x)} t_{\mathrm{deep}}(x) \pmod{\varpi^3},$$
where $\zeta_{12}(x) = \overline{\tau_{l_1}(x)}\tau_{l_2}(x)$ and $\zeta_{13}(x) = \overline{\tau_{l_1}(x)}\tau_{l_3}(x)$.
Since $e_1 \ge e_3 + 1 \ge e_{\mathrm{sh}} + 2$, the right-hand side lies in $\varpi^2 R$, while $\zeta_{13}(x) \equiv 1 + \tilde{\lambda}_{13}(x)\varpi \pmod{\varpi^2}$ (since $i = -1 + \varpi \equiv 1 + \varpi \pmod{\varpi^2}$ and $-1 = 1 - 2 = 1 + i\varpi^2 \equiv 1 \pmod{\varpi^2}$).
- If $e_1 - e_3 = 1$, reducing modulo $\varpi^2$ gives $1 + \zeta_{12}(x) + \varpi \equiv 0 \pmod{\varpi^2}$, so $v_\varpi(1 + \zeta_{12}(x)) = 1$, which holds iff $\zeta_{12}(x) \in \{i, -i\}$, i.e. $\tilde{\lambda}_{12}(x) \equiv 1 \pmod 2$. On any subflat where $\tilde{\lambda}_{12}(x) = 1$, $\zeta_{12}(x) = i(-1)^{\tilde{q}_{12}(x)}$ satisfies $1 + \zeta_{12}(x) = 1 \pm i$. Using $1 + i = \varpi$ and $1 - i = -i\varpi = (1 - \varpi)\varpi = \varpi - \varpi^2 \equiv \varpi + \varpi^2 \pmod{\varpi^3}$, we have $1 + i(-1)^{\tilde{q}_{12}(x)} \equiv \varpi + \tilde{q}_{12}(x)\varpi^2 \pmod{\varpi^3}$, while $\varpi \zeta_{13}(x) \equiv \varpi(1 + \tilde{\lambda}_{13}(x)\varpi) = \varpi + \tilde{\lambda}_{13}(x)\varpi^2 \pmod{\varpi^3}$. Summing the two gives
  $$1 + \zeta_{12}(x) + \varpi \zeta_{13}(x) \equiv 2\varpi + \big(\tilde{q}_{12}(x) + \tilde{\lambda}_{13}(x)\big)\varpi^2 \equiv \big(\tilde{q}_{12}(x) \oplus \tilde{\lambda}_{13}(x)\big)\varpi^2 \pmod{\varpi^3}$$
  (since $2\varpi = -i\varpi^3 \equiv 0 \pmod{\varpi^3}$!). Thus $\varpi^{e_1}t_{\mathrm{deep}}(x) \equiv 0 \pmod{\varpi^3}$ forces $\tilde{q}_{12}(x) \oplus \tilde{\lambda}_{13}(x) \equiv 0 \pmod 2$.
- If $e_1 - e_3 \ge 2$, reducing modulo $\varpi^2$ gives $1 + \zeta_{12}(x) \equiv 0 \pmod{\varpi^2}$, so $\zeta_{12}(x) \in \{1, -1\}$, i.e. $\tilde{\lambda}_{12}(x) \equiv 0 \pmod 2$ and $1 + \zeta_{12}(x) = 1 + (-1)^{\tilde{q}_{12}(x)} \equiv (1 \oplus \tilde{q}_{12}(x))\varpi^2 \pmod{\varpi^3}$. When $e_1 - e_3 = 2$, $\varpi^2 \zeta_{13}(x) \equiv \varpi^2 \pmod{\varpi^3}$, so modulo $\varpi^3$ we get $(1 \oplus \tilde{q}_{12}(x) \oplus 1)\varpi^2 = \tilde{q}_{12}(x)\varpi^2 \equiv 0 \pmod{\varpi^3}$, forcing $\tilde{q}_{12}(x) \equiv 0 \pmod 2$ ($\zeta_{12}(x) = +1$); when $e_1 - e_3 \ge 3$, $\varpi^{e_1 - e_3}\zeta_{13}(x) \equiv 0 \pmod{\varpi^3}$, forcing $1 \oplus \tilde{q}_{12}(x) \equiv 0 \pmod 2$ ($\zeta_{12}(x) = -1$).

(3) By `S2341` Theorem 2.1(1), any non-constant pair of degree-1 and degree-2 $\mathbb{F}_2$-equations of the form $(\tilde{\lambda}_{12}(x) = c_1,\; \tilde{q}_{12}(x) \oplus \delta \tilde{\lambda}_{13}(x) = c_2)$ on an affine flat $F$ has solution density at most $\frac{3}{4}$ on $F$ ($1/2$ if $\tilde{\lambda}_{12}|_F$ is non-constant, and $\le 3/4$ if $\tilde{\lambda}_{12}|_F \equiv c_1$ is constant while the quadratic equation is non-constant). Hence at least $\frac{1}{4}|F| = 2^{\dim F - 2}$ points of $F$ violate the locked condition and therefore cannot lie in $(C_T^{\mathrm{deep}} \setminus U_{\le T_*}) \setminus \Lambda_k$, so at least $2^{\dim F - 2} - |F \cap \Lambda_k| \ge 2^{\dim F - 2} - D_k(\dim F)$ points of $F$ lie in $F \cap (U_{\le T_*} \cup \mathrm{Ov}_4(H_{\mathrm{deep}}))$. $\blacksquare$

---

## 6. Computational Verification Summary (`scripts/r31_25_local_sl_kraft_slicing_verify.py`)

We implemented and executed `scripts/r31_25_local_sl_kraft_slicing_verify.py` via `uv run --with numpy python -u scripts/run_capped.py --gib 4 --floor 6 scripts/r31_25_local_sl_kraft_slicing_verify.py` (peak RSS `0.00 GiB`, exit code `0`). All five test suites passed:
1. **Exact Grassmannian Enumeration (`S2780`)**: Across all $d \in \{3, 4, 5\}$, $1 \le d_0 < d$, and $1 \le c_l \le d$, verified the exact identity $\mathbb{E}_{U \in \mathrm{Gr}(d_0, d)}[|(x_0 + U) \cap B_l|] = 2^{d - c_l}\frac{2^{d_0}-1}{2^d-1} < 2^{d_0 - c_l}$ to $10^{-12}$ precision and verified $\Pr_U[(x_0 + U) \cap B_l \ne \emptyset] \le \mathbb{E}_U[|(x_0 + U) \cap B_l|] < 2^{d_0 - c_l}$.
2. **Point-Anchored Mixed Low/High Slicing (`S2782`)**: Verified on $\mathbb{F}_2^6$ that eliminating low-codimension punctures via hyperplanes through $x_0 = 0$ leaves $F \cong \mathbb{F}_2^4$, on which $16$ of the $35$ two-dimensional subspaces $U \in \mathrm{Gr}(2, 4)$ avoid $3$ high-codimension punctures ($\mathbb{E}_U[|U \cap B_{\mathrm{high}}|] = 0.6000 < 1$).
3. **Relative-Phase ANF Degree Reduction (`S2781`)**: Across $600$ random $\mathbb{Z}_4$-quadratic phase combinations for $m = |T| \in \{1, 2, 3, 4\}$ on $\mathbb{F}_2^6$, verified by exact fast Möbius transform that $\deg_{\mathbb{F}_2}(P_T^{\ne 0}) \le 3(m-1)$ and $\deg_{\mathbb{F}_2}(P_T^{\mathrm{bad}}) \le 3(m-1)$ ($0$ at $m=1$, $\le 3$ at $m=2$, $\le 6$ at $m=3, 4$), and verified the $\ge \frac{1}{4}|F|$ support law at $m = 2$.
4. **Deep 3-Cell Top-Pair Phase Locking (`S2784`)**: Exhaustively tested $\varpi^3$-normalized units $u_i = 1 + \varpi^3 r_i$ and all $16$ phase pairs $(\zeta_{12}, \zeta_{13}) \in \mu_4^2$ across $e_1 - e_3 \in \{1, 2, 3, 4\}$, confirming $\zeta_{12} \in \{i, -i\}$ and $\tilde{q}_{12} \oplus \tilde{\lambda}_{13} \equiv 0 \pmod 2$ at $e_1 - e_3 = 1$, $\zeta_{12} = +1$ at $e_1 - e_3 = 2$, and $\zeta_{12} = -1$ at $e_1 - e_3 \ge 3$.
5. **Hybrid RM–Sinha–Lovitz Threshold Table (`S2782`–`S2783`)**: Computed the exact integer thresholds $d_{\mathrm{SL-RM}}(m, k)$ and $d^+_{\mathrm{SL-RM}}(m, k)$ for $k \in \{2, 3, 5\}$ and $m \in \{1, 2, 3, 4, 5, 10, 50, 116, 200\}$.

---

## 7. Proposed Ledger Cards (`attacks/round31-argon/cards-25/`, IDs `S2780`–`S2785`)

| Card ID | Kind | Status | Priority | Title |
|---|---|---|---|---|
| `S2780` | `lemma` | `proved` | `high` | Point-anchored Grassmannian subflat-slicing probability law and strict Kraft threshold |
| `S2781` | `theorem` | `proved` | `high` | Relative-phase ANF degree reduction and two-cell quarter-support law on affine flats |
| `S2782` | `theorem` | `proved` | `high` | Point-anchored hybrid Sinha-Lovitz and Reed-Muller punctured-cell obstruction theorem |
| `S2783` | `theorem` | `proved` | `high` | Punctured-flat local Sinha-Lovitz cluster lower bound and sharpened downward-induction cell pruning |
| `S2784` | `theorem` | `proved` | `high` | Affine-hull codimension-1 peeling, codimension-1 intersection forcing, and deep 3-cell top-pair phase locking |
| `S2785` | `computation` | `proved` | `normal` | Computational verification of point-anchored Grassmannian slicing, relative-phase ANF degree reduction, and 3-cell phase locking |
