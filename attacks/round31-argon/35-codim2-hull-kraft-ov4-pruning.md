# Round 31 Wave 3 (Branch `argon`) — Agent 35: Codimension-$\ge 2$ Layer-Cell Hull Kraft Theory, Universal In-Layer Anchor Difference Formula, Disjoint-Puncture Dyadic Gap Law, and Hull-Level Downward Induction at Fixed $k \in \{3, 5, 7\}$ (`S2980`–`S2986`)

**Agent:** 35 (Round 31, Wave 3, branch `argon`)  
**Assigned ID Block:** `S2980`–`S2999` (proposed cards `S2980`–`S2986` in `attacks/round31-argon/cards-35/`)  
**Date:** 2026-10-22  
**Verification Script:** `scripts/r31_35_codim2_hull_kraft_check.py` (all checks pass via `uv run --with numpy python -u scripts/run_capped.py --gib 4 --floor 6 python -u scripts/r31_35_codim2_hull_kraft_check.py`)

---

## 0. Executive Summary & Core Breakthroughs

In Wave 2 of Round 31, two major streams of results were established independently:
- **Agent 17 (`S2620`–`S2624`):** Proved the **Unconditional Relative-Phase Degree-$3(|T|-1)$ Theorem** (`S2620`) and the **Exact Outside-Layer Zero-Vanishing & Active-Cell Reed–Muller Inequality** (`S2621`–`S2622`) on the ambient intersection flat $A_T = \bigcap_{l \in T} A_l$.
- **Agents 10, 26, and 28 (`S2484`, `S2801`, `S2842`):** Proved the **Universal Codimension-$\ge 2$ Puncture Law** on the in-layer cell hull
  $$F_*(T) := \mathrm{aff}_{\mathbb{F}_2}(\Omega_T^\circ) \subseteq A_T^{(k)} \subseteq A_T, \qquad \Omega_T^\circ := (C_T^H \setminus U_{\le T_*}) \cap \Lambda_k \ne \emptyset, \qquad d_*(T) := \dim_{\mathbb{F}_2} F_*(T):$$
  every external flat $l' \in (L \cup H) \setminus T$ that intersects $F_*(T)$ satisfies
  $$c^*_{l'}(T) := \mathrm{codim}_{F_*(T)}\!\big(F_*(T) \cap A_{l'}\big) \ge 2 \qquad \Big(\dim(F_*(T) \cap A_{l'}) \le \min\big(\dim A_{l'},\; d_*(T) - 2\big) \text{ and } |F_*(T) \cap A_{l'}| \le \frac{1}{4}|F_*(T)|\Big).$$

In this report, we synthesize `S2842` / `S2801` / `S2484` with `S2620`–`S2622`, `S2780`, and `S2824` by running the Reed–Muller, Multiplicity-Kraft, and downward-induction analysis **directly on the in-layer affine hull $F_*(T) = \mathrm{aff}_{\mathbb{F}_2}(\Omega_T^\circ)$** (and its parity sub-hulls $F_*(T, a) = \mathrm{aff}_{\mathbb{F}_2}(\Omega_{T,a}^\circ)$) instead of on $A_T$. We establish six proved theorems (`S2980`–`S2985`) and an exact computational verification suite (`S2986`):

1. **Codimension-$\ge 2$ Layer-Cell Hull Reed–Muller Sandwich & Point-Anchored Grassmannian Lower Bound (`S2980`, §1):**
   - Because $\Omega_T^\circ \subseteq F_*(T) \cap \Lambda_k$, the RREF pivot bound (`S2420(1)`) gives $|\Omega_T^\circ| \le h_{\Omega_T^\circ}(k) \le h_{F_*(T)}(k) = D_k(d_*(T))$. Thus **bounding $d_*(T) = \dim F_*(T)$ is $100\%$ sufficient to bound both $|\Omega_T^\circ|$ and $h_{\Omega_T^\circ}(k)$**, even if $\dim A_T \gg d_*(T)$!
   - On $F_*(T)$, no flat-closedness assumption ($T = \overline{T}^H$) is needed: $P_T^{\ne 0}(x) = \mathbf{1}_{g_T^H(x) \ne 0}$ equals $1$ at every generator $x \in \Omega_T^\circ$, so $P_T^{\ne 0}|_{F_*(T)} \not\equiv 0$ is **unconditionally guaranteed** with degree $D_T^* := \deg_{\mathbb{F}_2}(P_T^{\ne 0}|_{F_*(T)}) \le 2(\rho_T^*(T) - 1) + r_{\lambda,\mathrm{rel}}^*(T) \le 3(|T|-1)$ (`S2620`), and every external flat $l' \in (L \cup H) \setminus T$ meeting $F_*(T)$ has $\mathrm{codim}_{F_*(T)}(F_*(T) \cap A_{l'}) \ge 2$ (`S2842`).
   - On $F_*(T) \cap (C_T^H \setminus U_{\le T_*})$, $\mathrm{supp}(P_T^{\ne 0}|_{F_*(T)})$ is **literally $\Omega_T^\circ$**, yielding the exact hull support decomposition and sandwich:
     $$2^{d_*(T) - D_T^*} \le \big|\mathrm{supp}\big(P_T^{\ne 0}|_{F_*(T)}\big)\big| \le |\Omega_T^\circ| + |F_*(T) \cap U_{\le T_*}| + |U_T^{H,*}| \le D_k\big(d_*(T)\big) + |F_*(T) \cap U_{\le T_*}| + |U_T^{H,*}|,$$
     where $U_T^{H,*} := \bigcup_{l' \in H \setminus T} (F_*(T) \cap A_{l'}) = F_*(T) \cap \mathrm{Ov}_{|T|+1}(H)$.
   - Furthermore, combining Point-Anchored Grassmannian Slicing (`S2780(3)`) at $x_0 \in \Omega_T^\circ$ with the **constant working dimension** $d_0^*(D_T^*, k) := \min\{d_0 \ge D_T^* : 2^{d_0 - D_T^*} > D_k(d_0)\} = O_{|T|, k}(1)$ eliminates all exponential side conditions: for **every** $d_*(T) \ge d_0^*(D_T^*, k)$, $|F_*(T) \cap U_{\le T_*}| + |U_T^{H,*}| \ge \lceil(2^{d_*(T)} - 1)/(2^{d_0^*(D_T^*, k)} - 1)\rceil > 2^{d_*(T) - d_0^*(D_T^*, k)}$.

2. **The Universal In-Layer Anchor Difference Formula & Full-Hull Non-Vanishing ($P_T^{\ne 0} \equiv 1$, $\deg = 0$) on Deep 2-Cells and 3-Cells (`S2981`, §2):**
   - We discover a fundamental identity for any $m$-cell $T = \{l_1, \dots, l_m\} \subseteq H$ on any non-empty parity sub-hull $F_*(T, a) := \mathrm{aff}_{\mathbb{F}_2}(\Omega_{T,a}^\circ)$ ($\Omega_{T,a}^\circ = \{x \in \Omega_T^\circ : (\lambda_{l_j}(x) - \lambda_{l_1}(x)) \bmod 2 = a_j\}$). Because $\lambda_{l_j} - \lambda_{l_1} \bmod 2$ is affine-linear over $\mathbb{F}_2$ and constant on $\Omega_{T,a}^\circ$, it is constant on $100\%$ of $F_*(T, a)$. Fixing an in-layer anchor $x_0 \in \Omega_{T,a}^\circ$, we have $\overline{\tau_{l_1}(x)}\tau_{l_j}(x) = (-1)^{\hat{q}_{1j}(x)}\zeta_{1j}^*$ ($\hat{q}_{1j}(x_0) = 0$) on $F_*(T, a)$, and the in-layer unit equation $g_T^H(x_0) = 1$ gives $c_{l_1} + \sum_{j=2}^m c_{l_j}\zeta_{1j}^* = \eta_0 := \overline{\tau_{l_1}(x_0)} \in \mu_4$. Subtracting this from $\overline{\tau_{l_1}(x)} g_T^H(x)$ **eliminates $c_{l_1}$ identically** and yields the **Universal In-Layer Anchor Difference Formula**:
     $$\overline{\tau_{l_1}(x)}\, g_T^H(x) = \eta_0 - 2\sum_{j=2}^m \hat{q}_{1j}(x)\, c_{l_j}\zeta_{1j}^* \qquad \forall x \in F_*(T, a) \quad \big(\hat{q}_{1j}(x) \in \{0, 1\}\big)!$$
   - Immediate consequences via the ultrametric triangle inequality in $\mathbb{Q}(i)$:
     - **(a) All Shallow Cells ($e_j \le 1$) of Arbitrary Size $m \ge 1$:** $v_\varpi(2c_{l_j}\zeta_{1j}^*) = 2 - e_j \ge 1 > 0 = v_\varpi(\eta_0)$, so $\overline{\tau_{l_1}(x)} g_T^H(x) \equiv \eta_0 \pmod{\varpi R}$ is a $\varpi$-adic unit at **$100\%$ of the points of $F_*(T, a)$** ($P_T^{\ne 0}|_{F_*(T,a)} \equiv 1$, $\deg = 0$)!
     - **(b) All Active Deep 2-Cells ($m = 2$, $e_1 = e_2 \ge 3$):** On $F_*(T)$, $(\lambda_{l_1} - \lambda_{l_2})|_{F_*(T)} \equiv b_{12} \pmod 2$ is already constant (`S2242`), and $v_\varpi(2c_{l_2}\zeta_{12}^*) = 2 - e_1 \le -1 < 0 = v_\varpi(\eta_0)$, so **$g_T^H(x) \ne 0$ at $100\%$ of the points of $F_*(T)$** ($P_T^{\ne 0}|_{F_*(T)} \equiv 1$, **$D_T^* = 0$ — zero Reed–Muller loss**!), forcing $F_*(T) \setminus (\Lambda_k \cup U_{\le T_*}) \subseteq F_*(T) \cap \mathrm{Ov}_3(H)$!
     - **(c) All Active Deep 3-Cells ($m = 3$, $e_1 = e_2 > e_3 \ge 1$) on $F_*(T, a)$:** Since $e_1 > e_3 \ge 1$, the three terms $\eta_0$, $2c_{l_2}\zeta_{12}^*$, and $2c_{l_3}\zeta_{13}^*$ have valuations $0$, $2 - e_1$, and $2 - e_3$ with $2 - e_1 < 2 - e_3 \le 1$.
       - Whenever $e_1 \ne 2$ and $e_3 \ne 2$ (which covers **all $e_1 > e_3 \ge 3$** and **all $e_1 \ge 3, e_3 = 1$**, with zero gap restriction $\delta = e_1 - e_3$!), the three valuations $0, 2 - e_1, 2 - e_3$ are **pairwise distinct** for every $(\hat{q}_{12}, \hat{q}_{13}) \in \{0, 1\}^2$, so **$g_T^H(x) \ne 0$ at $100\%$ of the points of $F_*(T, a)$** ($P_T^{\ne 0}|_{F_*(T,a)} \equiv 1$, **$D_T^*(a) = 0$ — zero Reed–Muller loss**!), and $F_*(T, a) \setminus (\Lambda_k \cup U_{\le T_*}) \subseteq F_*(T, a) \cap \mathrm{Ov}_4(H)$!
       - Even in the only two special valuation pairs ($e_3 = 2, e_1 \ge 3$ or $e_1 = 2, e_3 = 1$), **at least $3$ of the $4$ values $(\hat{q}_{12}, \hat{q}_{13}) \in \{0, 1\}^2$ are non-zero**, so $\mathrm{supp}(P_T^{\ne 0}|_{F_*(T,a)})$ contains $\{x \in F_*(T,a) : q_*(x) = 0\}$ for a single quadratic polynomial $q_* \in \{\hat{q}_{12}, \hat{q}_{13}\}$ with $q_*(x_0) = 0$, guaranteeing $|\mathrm{supp}(P_T^{\ne 0}|_{F_*(T,a)})| \ge \frac{1}{4}|F_*(T,a)| = 2^{d_*(T,a) - 2}$ (**effective Reed–Muller degree $D_{\mathrm{eff}}^*(T, a) \le 2$ across $100\%$ of all active deep 3-cells**)!

3. **Disjoint-Puncture Partition Contradiction, Exact Dyadic Denominator Law, Greedy Binary Gap, and $\mathrm{Ov}_{|T|+2}(H)$ Forcing (`S2982`, §3):**
   - Let $F = \mathrm{aff}_{\mathbb{F}_2}(E)$ ($\emptyset \ne E \subseteq \Omega_T^\circ$, $\dim F = d \ge 2$), let $\mathcal{I}_H^*(F) := \{l' \in H \setminus T : F \cap A_{l'} \ne \emptyset\}$ ($q := |\mathcal{I}_H^*(F)|$), $B^*_{l'} := F \cap A_{l'}$ ($c^*_{l'} = \mathrm{codim}_F(B^*_{l'}) \ge 2$), $\beta(F) := |\bigcup_{l'} B^*_{l'}| / |F|$, and $\mathcal{K}_H(F) := \sum_{l' \in \mathcal{I}_H^*(F)} 2^{-c^*_{l'}}$.
   - **Multiplicity-Kraft Excess Identity & $4$-Flat Threshold:** $\mathcal{K}_H(F) - \beta(F) = \frac{1}{|F|}\sum_{x \in F \cap \mathrm{Ov}_{|T|+2}(H)}(|T_H(x)| - |T| - 1)$, $\beta(F) \le 1 - |E|/|F| \le 1 - 2^{-d} < 1$, and $q = |\mathcal{I}_H^*(F)| \ge 4\,\mathcal{K}_H(F) \ge 4\,\beta(F)$. Whenever $\beta(F) > \frac{3}{4}$ (which holds whenever $P_T^{\ne 0}|_F \equiv 1$ and $d > T_* + \lceil\log_2(8|L|)\rceil, 2^{d-3} > D_k(d)$), **at least $4$ distinct external high flats $l'_1, l'_2, l'_3, l'_4 \in H \setminus T$ must intersect $F$**!
   - **Disjoint-Puncture Exclusion Laws when $F \cap \mathrm{Ov}_{|T|+2}(H) = \emptyset$:** If no two external high punctures overlap inside $F$, then $\{B^*_{l'}\}_{l' \in \mathcal{I}_H^*(F)}$ are **pairwise disjoint** subflats of $F \setminus E$ with $c^*_{l'} \ge 2$:
     - **(a) Four-Quarter Partition Contradiction:** At most $3$ punctures can have codimension $2$ (since $4$ disjoint codimension-2 subflats sum to $4 \times \frac{1}{4}|F| = |F|$, leaving $E = \emptyset$, contradiction!).
     - **(b) Exact Dyadic Denominator Law:** Letting $c_{\max} := \max_{l'} c^*_{l'}$ and $d_{\min} := \min_{l'} \dim B^*_{l'} = d - c_{\max}$, every $|B^*_{l'}|$ and $|F|$ is a multiple of $2^{d_{\min}}$ and $F \setminus \bigsqcup_{l'} B^*_{l'} \supseteq E \ne \emptyset$, so $\mathcal{K}_H(F) = \beta(F) \le 1 - 2^{-c_{\max}}$ and **$|F \setminus \bigsqcup_{l'} B^*_{l'}| \ge 2^{d - c_{\max}} = 2^{d_{\min}} = \min_{l'} |B^*_{l'}|$**!
     - **(c) Greedy Binary Gap Theorem:** For any $q \ge 3$ integers $c_1, \dots, c_q \ge 2$ with $\sum_{j=1}^q 2^{-c_j} < 1$, $\sum_{j=1}^q 2^{-c_j} \le 1 - 2^{-(q-1)}$ (with equality iff the ordered codimensions are $(2, 2, 2, 3, 4, \dots, q-1)$!). Thus $|F \setminus \bigsqcup_{l'} B^*_{l'}| \ge \max(2^{d - c_{\max}}, 2^{d - (q-1)})$.
     - Consequently, whenever $P_T^{\ne 0}|_F \equiv 1$ and $d > T_* + \lceil\log_2(8|L|)\rceil$, either **$F \cap \mathrm{Ov}_{|T|+2}(H) \ne \emptyset$**, OR $F$ must contain at least $q \ge d - \lfloor\log_2(D_k(d) + |L|2^{T_*})\rfloor + 1$ pairwise-disjoint punctures cascading all the way down to dimension $d_{\min} \le \log_2(D_k(d) + |L|2^{T_*})$!

4. **Hull-Level Active-Cell Kraft Law, Double Codimension Drop Along Hull Chains, and Downward Induction on $d_*(T)$ (`S2983`, §4):**
   - Running `S2622` on $F_*(T)$ replaces $\mathrm{codim}_{A_T}(A_T \cap A_{l'}) \ge 1$ by **$\mathbf{2} \le \mathrm{codim}_{F_*(T)}(F_*(T) \cap A_{l'}) \le D_T^* + \lceil\log_2(|H \setminus T|)\rceil + 1$**, doubles the minimum codimension drop along any $s$-step hull-refinement chain $F_1 \supsetneq F_2 \supsetneq \dots \supsetneq F_{s+1}$ to **$\dim F_{s+1} \le \dim F_1 - 2s$**, and lowers the downward-induction cutoffs $d_{\mathrm{cut}}^*(m)$ using our sharp hull degrees ($D_{\max}^*(1) = 0$, $D_{\max}^*(2) \in \{0, 2\}$, $D_{\max}^*(3) \in \{0, 2, 5\}$).

5. **Point-Anchored Hyperplane-Coset Peeling Inside $F_*(T)$ & $M$-Free Multiplicity-Kraft Inheritance (`S2984`, §5):**
   - For any point-anchored hyperplane coset $F_J = \bigcap_{l' \in J} \widetilde{H}^*_{l'} \subseteq F_*(T)$ ($x_0 \in \Omega_T^\circ \cap F_J$, $\mathrm{codim}_{F_*(T)}(F_J) = r_J \le |J|$) eliminating $J \subseteq H \setminus T$, whenever $\max_{x \in F_*(T)} |T_H(x)| \le \mu_0$ ($F_*(T) \cap \mathrm{Ov}_{\mu_0+1}(H) = \emptyset$), the remaining punctures on $F_J$ satisfy $\sum_{l' \in (H \setminus T) \setminus J : F_J \cap A_{l'} \ne \emptyset} 2^{-\mathrm{codim}_{F_J}(F_J \cap A_{l'})} \le \mu_0 - |T|$ with **zero $2^{r_J}$ blowup**, while `S2980(3)` on $F_J$ forces $r_{\mathrm{low}}^*(T, c_*) \ge c_* - d_0^*(D_T^*, k) - \lceil\log_2(2|H \setminus T|)\rceil$ whenever $d_*(T) > T_* + r_{\mathrm{low}}^*(T, c_*) + d_0^*(D_T^*, k) + \lceil\log_2(2|L|)\rceil$.

6. **Master Fixed-$k$ Hull-Pruned $\mathrm{Ov}_3 / \mathrm{Ov}_4$ Slicing Theorem at $k \in \{3, 5, 7\}$ (`S2985`, §6):**
   - Chains `S2802` / `S2805`, `S2623`–`S2624`, `S2906` ($\mu_0 \le 8$), and `S2980`–`S2984` to replace $\dim A_T$ by the in-layer hull dimension $d_*(T) = \dim F_*(T)$ (and $d_*(T, a) = \dim F_*(T, a)$) across fixed-$k$ Dicke states ($k \in \{3, 5, 7\}$).

---

## 1. Codimension-$\ge 2$ Layer-Cell Hull Reed–Muller Sandwich & Point-Anchored Grassmannian Lower Bound (`S2980`) {#sec-1}

Let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ on $\mathbb{F}_2^n$ ($n \ge k \ge 1$) with arbitrary non-zero complex coefficients $c_l \in \mathbb{C} \setminus \{0\}$. Fix any dimension threshold $T_* \ge 0$, and set
$$L := \{l \in [M] : \dim A_l \le T_*\}, \qquad H := \{l \in [M] : \dim A_l > T_*\}, \qquad U_{\le T_*} := \bigcup_{l \in L} A_l.$$
For any non-empty subset $T \subseteq H$ ($|T| = m \ge 1$), let $A_T := \bigcap_{l \in T} A_l$, $U_T^H := \bigcup_{l' \in H \setminus T} (A_T \cap A_{l'})$, $C_T^H := A_T \setminus U_T^H$, $g_T^H(x) := \sum_{l \in T} c_l \tau_l(x)$, and
$$\Omega_T^\circ := \big(C_T^H \setminus U_{\le T_*}\big) \cap \Lambda_k.$$
Whenever $\Omega_T^\circ \ne \emptyset$, define its **in-layer affine hull**
$$F_*(T) := \mathrm{aff}_{\mathbb{F}_2}(\Omega_T^\circ) \subseteq \mathrm{aff}_{\mathbb{F}_2}(C_T^H \setminus U_{\le T_*}) \subseteq A_T^{(k)} \subseteq A_T, \qquad d_*(T) := \dim_{\mathbb{F}_2} F_*(T),$$
and define the restricted high-puncture union on $F_*(T)$ by
$$U_T^{H,*} := F_*(T) \cap U_T^H = \bigcup_{l' \in H \setminus T} \big(F_*(T) \cap A_{l'}\big) = F_*(T) \cap \mathrm{Ov}_{m+1}(H).$$
For every integer $D \ge 0$ and $k \ge 1$, define the **exact constant Reed–Muller / RREF crossover dimension**
$$d_0^*(D, k) := \min\big\{d_0 \ge D : 2^{d_0 - D} > D_k(d_0)\big\} = O_{D, k}(1).$$
Explicit values of $d_0^*(D, k)$ for $k \in \{3, 5, 7\}$ (verified in `scripts/r31_35_codim2_hull_kraft_check.py`) are:

| $k \setminus D$ | $D = 0$ | $D = 2$ | $D = 3$ | $D = 4$ | $D = 5$ | $D = 6$ | $D = 8$ | $D = 9$ | $D = 12$ |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **$k = 3$** | $4$ | $10$ | $11$ | $13$ | $14$ | $16$ | $18$ | $20$ | $24$ |
| **$k = 5$** | $6$ | $14$ | $16$ | $18$ | $20$ | $21$ | $24$ | $26$ | $30$ |
| **$k = 7$** | $8$ | $18$ | $21$ | $23$ | $25$ | $26$ | $30$ | $31$ | $36$ |

### Theorem 1.1 (`S2980`: Codimension-$\ge 2$ Layer-Cell Hull Reed–Muller Sandwich and Point-Anchored Grassmannian Lower Bound) {#thm-11}

Let $T \subseteq H$ ($|T| = m \ge 1$) be any active cell with $\Omega_T^\circ = (C_T^H \setminus U_{\le T_*}) \cap \Lambda_k \ne \emptyset$ (with **no** flat-closedness assumption on $T$), and let $F_*(T) = \mathrm{aff}_{\mathbb{F}_2}(\Omega_T^\circ)$ have dimension $d_*(T) = \dim F_*(T)$. Let $\rho_T^*(T) := \dim_{\mathbb{C}} \mathrm{span}\{\tau_l|_{F_*(T)} : l \in T\} \in [1, m]$ and $r_{\lambda, \mathrm{rel}}^*(T) \le \min(\rho_T^*(T) - 1, d_*(T))$ be the phase rank and relative linear phase rank of $T$ restricted to $F_*(T)$, and let $P_T^{\ne 0}(x) := \mathbf{1}_{g_T^H(x) \ne 0}$. Then:

1. **(Exact In-Layer Capacity Sufficiency, Automatic Hull Non-Vanishing, and Universal Codimension-$\ge 2$ Puncture Law):**
   - **(a) Sufficiency of $d_*(T)$:** Since $\Omega_T^\circ \subseteq F_*(T) \cap \Lambda_k$, the Universal RREF Pivot Bound (`S2420(1)`) gives
     $$|\Omega_T^\circ| \le \big|F_*(T) \cap \Lambda_k\big| \le D_k\big(d_*(T)\big), \qquad h_{\Omega_T^\circ}(k) \le h_{F_*(T)}(k) = D_k\big(d_*(T)\big).$$
   - **(b) Guaranteed Non-Vanishing & Relative-Phase Degree on $F_*(T)$:** At every generator $x \in \Omega_T^\circ$ of $F_*(T)$, $g_T^H(x) = \mathbf{1}_{\Lambda_k}(x) = 1 \ne 0$, so $P_T^{\ne 0}(x) = 1$ on $\Omega_T^\circ$ and $P_T^{\ne 0}|_{F_*(T)} \not\equiv 0$ is **unconditionally guaranteed**, with $\mathbb{F}_2$-polynomial degree (`S2620(1)`)
     $$0 \le D_T^* := \deg_{\mathbb{F}_2}\!\big(P_T^{\ne 0}|_{F_*(T)}\big) \le 2\big(\rho_T^*(T) - 1\big) + r_{\lambda,\mathrm{rel}}^*(T) \le 3\big(\rho_T^*(T) - 1\big) \le 3(m - 1).$$
     Whenever $P_T^{\ne 0}|_{F_*(T)} \equiv 1$ on $F_*(T)$ ($D_T^* = 0$, which holds whenever $\rho_T^*(T) = 1$, at $m = 1$, or whenever $g_T^H$ has no zeros on $F_*(T)$), $\mathrm{supp}(P_T^{\ne 0}|_{F_*(T)}) = F_*(T)$ has full size $2^{d_*(T)}$ (**zero Reed–Muller degree loss**).
   - **(c) Universal Codimension-$\ge 2$ Puncture Law:** By `S2842(2)` and `S2484(1)`, for **every** external flat $l' \in (L \cup H) \setminus T$ (both low and high) with $F_*(T) \cap A_{l'} \ne \emptyset$:
     $$c^*_{l'}(T) := \mathrm{codim}_{F_*(T)}\!\big(F_*(T) \cap A_{l'}\big) \ge 2, \qquad \dim\big(F_*(T) \cap A_{l'}\big) \le \min\big(\dim A_{l'},\; d_*(T) - 2\big), \qquad \big|F_*(T) \cap A_{l'}\big| \le 2^{d_*(T) - 2} = \frac{1}{4}\big|F_*(T)\big|.$$

2. **(Exact Hull Support Decomposition and Reed–Muller Sandwich):**
   On $F_*(T) \setminus ((F_*(T) \cap U_{\le T_*}) \cup U_T^{H,*}) = F_*(T) \cap (C_T^H \setminus U_{\le T_*})$, we have $P_T^{\ne 0}(x) = \mathbf{1}_{\Lambda_k}(x)$ (`S2621(1)`), so $\mathrm{supp}(P_T^{\ne 0}|_{F_*(T)}) \cap (C_T^H \setminus U_{\le T_*}) = \Omega_T^\circ$. Consequently:
   $$\mathrm{supp}\big(P_T^{\ne 0}|_{F_*(T)}\big) = \Omega_T^\circ \;\sqcup\; \Big(\mathrm{supp}\big(P_T^{\ne 0}|_{F_*(T)}\big) \cap \big((F_*(T) \cap U_{\le T_*}) \cup U_T^{H,*}\big)\Big),$$
   and Reed–Muller minimum distance (`S2620(3)`) on $F_*(T) \cong \mathbb{F}_2^{d_*(T)}$ yields the exact sandwich
   $$2^{d_*(T) - D_T^*} \le \big|\mathrm{supp}\big(P_T^{\ne 0}|_{F_*(T)}\big)\big| \le |\Omega_T^\circ| + \big|\big(F_*(T) \cap U_{\le T_*}\big) \cup U_T^{H,*}\big| \le D_k\big(d_*(T)\big) + |F_*(T) \cap U_{\le T_*}| + |U_T^{H,*}|.$$

3. **(Unconditional Point-Anchored Grassmannian and Pivot-Pinned Subflat Lower Bounds Without Side Conditions):**
   - **(a) Point-Anchored Grassmannian Lower Bound on Any Subflat $F \subseteq A_T$ Meeting $\Omega_T^\circ$:** For **every** affine flat $F \subseteq A_T$ (in particular $F = F_*(T)$ or any sub-hull $F = \mathrm{aff}_{\mathbb{F}_2}(E)$ with $\emptyset \ne E \subseteq \Omega_T^\circ$) such that $F \cap \Omega_T^\circ \ne \emptyset$ and $\dim F \ge d_0^*(D_T(F), k)$ ($D_T(F) := \deg_{\mathbb{F}_2}(P_T^{\ne 0}|_F) \le D_T^*$), we have unconditionally (with **zero** side condition on $\dim F$):
     $$\big|(F \cap U_{\le T_*}) \cup (F \cap U_T^H)\big| \ge \max\!\left(2^{\dim F - D_T(F)} - |F \cap \Omega_T^\circ|,\; 2^{\dim F - D_T(F)} - D_k(\dim F),\; \left\lceil \frac{2^{\dim F} - 1}{2^{d_0^*(D_T(F), k)} - 1} \right\rceil\right).$$
   - **(b) Pivot-Pinned Outside-Layer Subflat Bound on $F_*(T)$:** Whenever $d_*(T) \ge k + 1 + D_T^*$, by `S2824` there exists a pivot-pinned affine subflat $F_{\mathrm{out}}(T) \subseteq F_*(T) \setminus \Lambda_k$ of dimension $d_{\mathrm{out}}(T) \ge d_*(T) - (k + 1)$ with $F_{\mathrm{out}}(T) \cap \Lambda_k = \emptyset$ and $P_T^{\ne 0}|_{F_{\mathrm{out}}(T)} \not\equiv 0$, forcing
     $$\big|F_{\mathrm{out}}(T) \cap U_{\le T_*}\big| + \big|F_{\mathrm{out}}(T) \cap U_T^{H,*}\big| \ge \big|\mathrm{supp}\big(P_T^{\ne 0}|_{F_{\mathrm{out}}(T)}\big)\big| \ge 2^{d_{\mathrm{out}}(T) - D_T^*} \ge 2^{d_*(T) - (k + 1) - D_T^*}.$$

*Proof.*
(1) Part (a) follows from $\Omega_T^\circ \subseteq F_*(T) \cap \Lambda_k$, `S2420(1)` ($|F \cap \Lambda_k| \le D_k(\dim F)$), and `S2345` §5.1 ($h_F(k) = D_k(\dim F)$). For (b), by `S2621(1)`, $g_T^H(x) = \mathbf{1}_{\Lambda_k}(x) = 1$ for all $x \in \Omega_T^\circ$, so $P_T^{\ne 0}(x) = 1$ on $\Omega_T^\circ \ne \emptyset$; applying `S2620(1)` on the affine flat $A = F_*(T)$ gives $D_T^* \le 2(\rho_T^*(T) - 1) + r_{\lambda,\mathrm{rel}}^*(T) \le 3(\rho_T^*(T) - 1) \le 3(m - 1)$. Part (c) is `S2842(2)` and `S2484(1)` applied to $E = \Omega_T^\circ \subseteq A_T \setminus \bigcup_{l' \in (L \cup H) \setminus T} (A_T \cap A_{l'})$.

(2) Since $F_*(T) = \big(F_*(T) \cap (C_T^H \setminus U_{\le T_*})\big) \sqcup \big((F_*(T) \cap U_{\le T_*}) \cup U_T^{H,*}\big)$ and $P_T^{\ne 0}(x) = \mathbf{1}_{\Lambda_k}(x)$ on $C_T^H \setminus U_{\le T_*}$ (`S2621(1)`), a point $x \in F_*(T) \cap (C_T^H \setminus U_{\le T_*})$ satisfies $P_T^{\ne 0}(x) = 1$ if and only if $x \in F_*(T) \cap (C_T^H \setminus U_{\le T_*}) \cap \Lambda_k = \Omega_T^\circ$. This gives the disjoint support decomposition, and applying `S2620(3)` ($|\mathrm{supp}(P_T^{\ne 0}|_{F_*(T)})| \ge 2^{d_*(T) - D_T^*}$) and $|\Omega_T^\circ| \le D_k(d_*(T))$ yields the sandwich.

(3) For (a), let $x_0 \in F \cap \Omega_T^\circ$ and $B(F) := (F \cap U_{\le T_*}) \cup (F \cap U_T^H) \subseteq F \setminus \{x_0\}$. The first two lower bounds in the maximum follow from part (2) applied to $F$. For the third, suppose for contradiction that $|B(F)| < (2^{\dim F} - 1)/(2^{d_0^*} - 1)$ where $d_0^* := d_0^*(D_T(F), k)$. By `S2780(3)` applied to $A = F$, anchor $x_0 \in F \setminus B(F)$, and working dimension $d_0^*$, there exists a $d_0^*$-dimensional linear subspace $U \in \mathrm{Gr}(d_0^*, \mathrm{dir}(F))$ such that the affine flat $W := x_0 + U \subseteq F$ satisfies $x_0 \in W$ and $W \cap B(F) = \emptyset$, i.e. $W \subseteq F \cap (C_T^H \setminus U_{\le T_*})$. On $W$, $P_T^{\ne 0}(x) = \mathbf{1}_{\Lambda_k}(x)$ for all $x \in W$, and since $x_0 \in W \cap \Lambda_k$, $P_T^{\ne 0}(x_0) = 1$, so $P_T^{\ne 0}|_W \not\equiv 0$ of degree $\le D_T(F)$. By Reed–Muller minimum distance (`S2620(3)`) and `S2420(1)` on $W \cong \mathbb{F}_2^{d_0^*}$,
$$2^{d_0^* - D_T(F)} \le \big|\mathrm{supp}(P_T^{\ne 0}|_W)\big| = |W \cap \Lambda_k| \le D_k(d_0^*),$$
contradicting the definition of $d_0^*(D_T(F), k)$. Thus $|B(F)| \ge \lceil(2^{\dim F} - 1)/(2^{d_0^*} - 1)\rceil$.
For (b), since $F_*(T) = \mathrm{aff}_{\mathbb{F}_2}(\Omega_T^\circ)$ is generated by weight-$k$ vectors $\Omega_T^\circ \subseteq \Lambda_k$, `S2824(1)–(2)` applied to $A^{(k)} = F_*(T)$ and $P = P_T^{\ne 0}|_{F_*(T)}$ ($\deg P = D_T^*$, $P(x_0) = 1$ at $x_0 \in \Omega_T^\circ$) produces a pivot-pinned subflat $F_{\mathrm{out}}(T) \subseteq F_*(T) \setminus \Lambda_k$ of dimension $d_{\mathrm{out}}(T) \ge d_*(T) - (k + 1)$ on which $P_T^{\ne 0}|_{F_{\mathrm{out}}(T)} \not\equiv 0$. Since $F_{\mathrm{out}}(T) \cap \Lambda_k = \emptyset$, $\mathrm{supp}(P_T^{\ne 0}|_{F_{\mathrm{out}}(T)}) \subseteq (F_{\mathrm{out}}(T) \cap U_{\le T_*}) \cup (F_{\mathrm{out}}(T) \cap U_T^{H,*})$, and Reed–Muller minimum distance gives $|\mathrm{supp}(P_T^{\ne 0}|_{F_{\mathrm{out}}(T)})| \ge 2^{d_{\mathrm{out}}(T) - D_T^*}$. $\blacksquare$

---

## 2. The Universal In-Layer Anchor Difference Formula and Full-Hull Non-Vanishing on Deep 2-Cells and 3-Cells (`S2981`) {#sec-2}

Why is restricting from $A_T$ to the in-layer hull $F_*(T) = \mathrm{aff}_{\mathbb{F}_2}(\Omega_T^\circ)$ (and its parity sub-hulls $F_*(T, a) = \mathrm{aff}_{\mathbb{F}_2}(\Omega_{T,a}^\circ)$) so much stronger than working on $A_T$?
Because:
1. Every $\mathbb{F}_2$-affine-linear phase parity relation on $\Omega_{T,a}^\circ$ extends **identically** to its affine hull $F_*(T, a) = \mathrm{aff}_{\mathbb{F}_2}(\Omega_{T,a}^\circ)$; AND
2. Anchoring at a single in-layer point $x_0 \in \Omega_{T,a}^\circ \subseteq (C_T^H \setminus U_{\le T_*}) \cap \Lambda_k$ provides the exact unit equation $g_T^H(x_0) = 1$, which **eliminates the reference coefficient $c_{l_1}$ identically across all of $F_*(T, a)$**!

### Theorem 2.1 (`S2981`: Universal In-Layer Anchor Difference Formula and Full-Hull / Quarter-Hull Non-Vanishing on Deep 2-Cells and 3-Cells) {#thm-21}

Let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ on $\mathbb{F}_2^n$ ($c_l \in \mathbb{C} \setminus \{0\}$), and let $T = \{l_1, l_2, \dots, l_m\} \subseteq H$ ($m \ge 1$) be an active cell with $\Omega_T^\circ = (C_T^H \setminus U_{\le T_*}) \cap \Lambda_k \ne \emptyset$. Write each Clifford phase as $\tau_l(x) = \kappa_l i^{\lambda_l(x)}(-1)^{q_l(x)}$ ($\lambda_l : A_T \to \mathbb{F}_2$ affine-linear, $\deg_{\mathbb{F}_2} q_l \le 2$). For each parity vector $a = (a_2, \dots, a_m) \in \mathbb{F}_2^{m-1}$, define the parity sub-cell and its in-layer affine hull:
$$\Omega_{T,a}^\circ := \big\{x \in \Omega_T^\circ : \lambda_{l_j}(x) - \lambda_{l_1}(x) \equiv a_j \pmod 2 \ \ \forall j \in \{2, \dots, m\}\big\}, \qquad F_*(T, a) := \mathrm{aff}_{\mathbb{F}_2}(\Omega_{T,a}^\circ), \qquad d_*(T, a) := \dim F_*(T, a).$$
Whenever $\Omega_{T,a}^\circ \ne \emptyset$, fix any in-layer anchor $x_0 \in \Omega_{T,a}^\circ$, and set $\eta_0 := \overline{\tau_{l_1}(x_0)} \in \mu_4$ and $\zeta_{1j}^* := \overline{\tau_{l_1}(x_0)}\tau_{l_j}(x_0) \in \mu_4$ ($2 \le j \le m$). Then:

1. **(Universal In-Layer Anchor Difference Formula on $F_*(T, a)$):**
   Because $\lambda_{l_j}(x) - \lambda_{l_1}(x) \bmod 2$ is affine-linear over $\mathbb{F}_2$ and constant ($= a_j$) on $\Omega_{T,a}^\circ$, it equals $a_j$ identically on $100\%$ of $F_*(T, a) = \mathrm{aff}_{\mathbb{F}_2}(\Omega_{T,a}^\circ)$ ($r_{\lambda,\mathrm{rel}}^*(T, a) = 0$). Consequently, for each $j \in \{2, \dots, m\}$, there is a unique $\mathbb{F}_2$-polynomial $\hat{q}_{1j} : F_*(T, a) \to \{0, 1\}$ of degree $\le 2$ with $\hat{q}_{1j}(x_0) = 0$ such that $\overline{\tau_{l_1}(x)}\tau_{l_j}(x) = (-1)^{\hat{q}_{1j}(x)}\zeta_{1j}^*$ for all $x \in F_*(T, a)$, and at **every** point $x \in F_*(T, a)$:
   $$\overline{\tau_{l_1}(x)}\, g_T^H(x) = \eta_0 - 2\sum_{j=2}^m \hat{q}_{1j}(x)\, c_{l_j}\zeta_{1j}^* \qquad \Big(\text{where } \hat{q}_{1j}(x) \in \{0, 1\} \subset \mathbb{Z}\Big).$$
   Moreover, at every point $x \in F_*(T, a) \cap (C_T^H \setminus U_{\le T_*})$, we have $2\sum_{j=2}^m \hat{q}_{1j}(x)\, c_{l_j}\zeta_{1j}^* = \eta_0 - \overline{\tau_{l_1}(x)}\mathbf{1}_{\Lambda_k}(x) \in R = \mathbb{Z}_{(2)}[i]$.

2. **(Full-Hull Non-Vanishing $P_T^{\ne 0}|_{F_*(T,a)} \equiv 1$ on All Shallow Cells of Arbitrary Multiplicity $m \ge 1$):**
   Suppose $c_l \in \mathbb{Q}(i)$ with $e_j := -v_\varpi(c_{l_j}) \le 1$ for all $j \in \{2, \dots, m\}$ ($\varpi = 1 + i$). Then for every $x \in F_*(T, a)$, $v_\varpi(2c_{l_j}\zeta_{1j}^*) = 2 - e_j \ge 1$, so $\overline{\tau_{l_1}(x)} g_T^H(x) \equiv \eta_0 \not\equiv 0 \pmod{\varpi R}$ is a $\varpi$-adic unit at **$100\%$ of the points of $F_*(T, a)$**. Hence:
   $$P_T^{\ne 0}\big|_{F_*(T, a)} \equiv 1 \quad \big(D_T^*(a) = 0\big), \qquad \big(F_*(T, a) \cap (C_T^H \setminus U_{\le T_*})\big) \setminus \Lambda_k = \emptyset, \qquad F_*(T, a) \setminus (\Lambda_k \cup U_{\le T_*}) \subseteq F_*(T, a) \cap \mathrm{Ov}_{m+1}(H).$$

3. **(Full-Hull Non-Vanishing $P_T^{\ne 0}|_{F_*(T)} \equiv 1$ on All Active Deep 2-Cells with $e_1 = e_2 \ge 3$):**
   Let $m = 2$ ($T = \{l_1, l_2\}$) with $\Omega_T^\circ \ne \emptyset$ and $e_1 = -v_\varpi(c_{l_1}) \ge 1$. Then $e_2 = e_1$, $(\lambda_{l_1} - \lambda_{l_2})|_{F_*(T)} \equiv b_{12} \pmod 2$ is constant on all of $F_*(T)$ (`S2241`, `S2242`), so $F_*(T) = F_*(T, b_{12})$ and $D_T^* \le 2$.
   Crucially, whenever **$e_1 = e_2 \ge 3$** (or whenever $c_{l_2} \ne \frac{1}{2}\bar{\zeta}_{12}^*\eta_0$), for every $x \in F_*(T)$ the value $\overline{\tau_{l_1}(x)} g_T^H(x) = \eta_0 - 2\hat{q}_{12}(x) c_{l_2}\zeta_{12}^*$ has $\varpi$-adic valuation $0$ (if $\hat{q}_{12}(x) = 0$) or $2 - e_1 \le -1$ (if $\hat{q}_{12}(x) = 1$), so **$g_T^H(x) \ne 0$ at $100\%$ of the points of $F_*(T)$**:
   $$P_{\{l_1, l_2\}}^{\ne 0}\big|_{F_*(T)} \equiv 1 \quad \big(D_T^* = 0\big), \qquad \mathrm{supp}\big(P_{\{l_1, l_2\}}^{\ne 0}\big|_{F_*(T)}\big) = F_*(T), \qquad F_*(T) \setminus (\Lambda_k \cup U_{\le T_*}) \subseteq F_*(T) \cap \mathrm{Ov}_3(H).$$

4. **(Full-Hull and Quarter-Hull Non-Vanishing on All Active Deep 3-Cells $T = \{l_1, l_2, l_3\}$):**
   Let $m = 3$ ($T = \{l_1, l_2, l_3\}$) with $\Omega_T^\circ \ne \emptyset$ and ordered valuations $e_1 = e_2 > e_3 \ge 1$ (`S2401`).
   - On the full hull $F_*(T) = \mathrm{aff}_{\mathbb{F}_2}(\Omega_T^\circ)$, $(\lambda_{l_1} - \lambda_{l_2})|_{F_*(T)} \equiv b_{12} \pmod 2$ is constant (`S2801(1)`), so $\Omega_T^\circ = \Omega_{T,(b_{12}, 0)}^\circ \sqcup \Omega_{T,(b_{12}, 1)}^\circ$ splits into at most **two** parity sub-cells $\Omega_{T,0}^\circ, \Omega_{T,1}^\circ$ (indexed by $a := (\lambda_{l_3} - \lambda_{l_1}) \bmod 2 \in \{0, 1\}$), and $D_T^* \le 5$ on $F_*(T)$.
   - On each non-empty sub-hull $F_*(T, a) = \mathrm{aff}_{\mathbb{F}_2}(\Omega_{T,a}^\circ)$, $\overline{\tau_{l_1}(x)} g_T^H(x) = \Theta(\hat{q}_{12}(x), \hat{q}_{13}(x))$ where for $(q_{12}, q_{13}) \in \{0, 1\}^2$:
     $$\Theta(q_{12}, q_{13}) := \eta_0 - 2q_{12}\, c_{l_2}\zeta_{12}^* - 2q_{13}\, c_{l_3}\zeta_{13}^*,$$
     and the three constituent terms have exact $\varpi$-adic valuations $v_\varpi(\eta_0) = 0$ and $v_\varpi(2c_{l_2}\zeta_{12}^*) = 2 - e_1 < 2 - e_3 = v_\varpi(2c_{l_3}\zeta_{13}^*)$.
   - **(a) Exact Full-Hull Non-Vanishing ($P_T^{\ne 0}|_{F_*(T,a)} \equiv 1$, $D_T^*(a) = 0$) Whenever $e_1 \ne 2$ and $e_3 \ne 2$:**
     For **every** $(e_1, e_3)$ with $e_1 = e_2 > e_3 \ge 1$, $e_1 \ne 2$, and $e_3 \ne 2$ — i.e., for **all $e_1 > e_3 \ge 3$** and **all $e_1 \ge 3, e_3 = 1$** (across all gaps $\delta = e_1 - e_3 \ge 1$) — the three valuations $0, 2 - e_1, 2 - e_3$ are pairwise distinct, so by the ultrametric triangle inequality $\Theta(q_{12}, q_{13}) \ne 0$ for **all four** $(q_{12}, q_{13}) \in \{0, 1\}^2$! Consequently:
     $$P_T^{\ne 0}\big|_{F_*(T, a)} \equiv 1 \quad \big(D_T^*(a) = 0\big), \qquad \mathrm{supp}\big(P_T^{\ne 0}\big|_{F_*(T, a)}\big) = F_*(T, a), \qquad F_*(T, a) \setminus (\Lambda_k \cup U_{\le T_*}) \subseteq F_*(T, a) \cap \mathrm{Ov}_4(H)!$$
   - **(b) Unconditional Quarter-Hull Non-Vanishing ($D_{\mathrm{eff}}^*(T, a) \le 2$) Across $100\%$ of Active Deep 3-Cells:**
     Even when $e_3 = 2$ ($e_1 \ge 3$) or $e_1 = 2$ ($e_3 = 1$), since $2 - e_1 < 2 - e_3$, at most **one** of the four values $\Theta(q_{12}, q_{13})$ can vanish (specifically, at $e_3 = 2$ only $\Theta(0, 1)$ can vanish; at $e_1 = 2, e_3 = 1$ only one of $\Theta(1, 0)$ or $\Theta(1, 1)$ can vanish since $\Theta(1, 0) - \Theta(1, 1) = 2c_{l_3}\zeta_{13}^* \ne 0$). Thus in **all** cases there exists $j_* \in \{2, 3\}$ ($j_* = 2$ if $e_3 \ne 2$; $j_* = 3$ if $e_3 = 2$) such that $\Theta(q_{12}, q_{13}) \ne 0$ whenever $q_{1j_*} = 0$, and therefore:
     $$\mathrm{supp}\big(P_T^{\ne 0}\big|_{F_*(T,a)}\big) \supseteq Z_*(T, a) := \big\{x \in F_*(T, a) : \hat{q}_{1j_*}(x) = 0\big\} \ni x_0,$$
     $$\big|\mathrm{supp}\big(P_T^{\ne 0}\big|_{F_*(T,a)}\big)\big| \ge \big|Z_*(T, a)\big| \ge \frac{1}{4}\big|F_*(T, a)\big| = 2^{d_*(T, a) - 2}, \qquad Z_*(T, a) \setminus (\Lambda_k \cup U_{\le T_*}) \subseteq F_*(T, a) \cap \mathrm{Ov}_4(H).$$

*Proof.*
(1) Since $l(x) := (\lambda_{l_j}(x) - \lambda_{l_1}(x)) \bmod 2 : A_T \to \mathbb{F}_2$ is affine-linear over $\mathbb{F}_2$ and takes the constant value $a_j$ on $\Omega_{T,a}^\circ$, the affine flat $l^{-1}(a_j) \subseteq A_T$ contains $\Omega_{T,a}^\circ$ and hence contains its affine hull $F_*(T, a) = \mathrm{aff}_{\mathbb{F}_2}(\Omega_{T,a}^\circ)$. Thus $\overline{\tau_{l_1}(x)}\tau_{l_j}(x) / \overline{\tau_{l_1}(x_0)}\tau_{l_j}(x_0) \in \{+1, -1\}$ on $F_*(T, a)$ is given by $(-1)^{\hat{q}_{1j}(x)}$ for a unique polynomial $\hat{q}_{1j} : F_*(T, a) \to \{0, 1\}$ of degree $\le 2$ with $\hat{q}_{1j}(x_0) = 0$. Since $x_0 \in \Omega_{T,a}^\circ \subseteq (C_T^H \setminus U_{\le T_*}) \cap \Lambda_k$, `S2621(1)` gives $g_T^H(x_0) = 1$, so multiplying by $\overline{\tau_{l_1}(x_0)} = \eta_0$ yields
$$c_{l_1} + \sum_{j=2}^m c_{l_j}\zeta_{1j}^* = \eta_0.$$
For any $x \in F_*(T, a)$, using $(-1)^{\hat{q}_{1j}(x)} = 1 - 2\hat{q}_{1j}(x)$ for $\hat{q}_{1j}(x) \in \{0, 1\}$, we obtain
$$\overline{\tau_{l_1}(x)}\, g_T^H(x) = c_{l_1} + \sum_{j=2}^m (1 - 2\hat{q}_{1j}(x)) c_{l_j}\zeta_{1j}^* = \left(c_{l_1} + \sum_{j=2}^m c_{l_j}\zeta_{1j}^*\right) - 2\sum_{j=2}^m \hat{q}_{1j}(x)\, c_{l_j}\zeta_{1j}^* = \eta_0 - 2\sum_{j=2}^m \hat{q}_{1j}(x)\, c_{l_j}\zeta_{1j}^*.$$

(2) Since $v_\varpi(2) = 2$ and $v_\varpi(\zeta_{1j}^*) = 0$, $v_\varpi(2c_{l_j}\zeta_{1j}^*) = 2 - e_j \ge 1$ whenever $e_j \le 1$. Thus $2\sum_{j=2}^m \hat{q}_{1j}(x) c_{l_j}\zeta_{1j}^* \in \varpi R$, while $\eta_0 \in \mu_4$ has $v_\varpi(\eta_0) = 0$, so $\overline{\tau_{l_1}(x)} g_T^H(x) \in \eta_0 + \varpi R \subseteq R^\times$ is non-zero at every $x \in F_*(T, a)$. By `S2621(1)`, $g_T^H(x) = 0$ on $(C_T^H \setminus U_{\le T_*}) \setminus \Lambda_k$, so $(F_*(T, a) \cap (C_T^H \setminus U_{\le T_*})) \setminus \Lambda_k = \emptyset$.

(3) For $m = 2$ with $\Omega_T^\circ \ne \emptyset$ and $e_1 \ge 1$, at any $x \in \Omega_T^\circ$ we have $c_{l_1}\tau_{l_1}(x) + c_{l_2}\tau_{l_2}(x) = 1 \in R$, which forces $e_2 = e_1$ and $\lambda_{l_2}(x) - \lambda_{l_1}(x) \equiv b_{12} \pmod 2$ constant on $\Omega_T^\circ$ (`S2241`, `S2242`), hence constant on $F_*(T)$. Applying (1) gives $\overline{\tau_{l_1}(x)} g_T^H(x) = \eta_0 - 2\hat{q}_{12}(x) c_{l_2}\zeta_{12}^*$ on $F_*(T)$. When $e_1 \ge 3$, $v_\varpi(2c_{l_2}\zeta_{12}^*) = 2 - e_1 \le -1 < 0 = v_\varpi(\eta_0)$, so for $\hat{q}_{12}(x) \in \{0, 1\}$ the right-hand side has valuation $0$ or $2 - e_1 \le -1$ and never vanishes.

(4) For $m = 3$ with $e_1 = e_2 > e_3 \ge 1$, `S2801(1)` proves $(\lambda_{l_1} - \lambda_{l_2})|_{F_*(T)} \equiv b_{12} \pmod 2$. On each $F_*(T, a)$, part (1) gives $\overline{\tau_{l_1}(x)} g_T^H(x) = \Theta(\hat{q}_{12}(x), \hat{q}_{13}(x))$.
- If $e_1 \ne 2$ and $e_3 \ne 2$, then $0$, $2 - e_1$, and $2 - e_3$ are three distinct integers (since $e_1 > e_3 \implies 2 - e_1 < 2 - e_3$, and neither equals $0$). For any $(q_{12}, q_{13}) \in \{0, 1\}^2$, $\Theta(q_{12}, q_{13})$ is a sum of the non-zero term $\eta_0$ (valuation $0$) and at most two terms of valuations $2 - e_1$ and $2 - e_3$, so the minimum valuation among the active terms is unique! By the ultrametric triangle inequality, $v_\varpi(\Theta(q_{12}, q_{13})) = \min(\{0\} \cup \{2 - e_1 : q_{12} = 1\} \cup \{2 - e_3 : q_{13} = 1\}) < \infty$, so $\Theta(q_{12}, q_{13}) \ne 0$ for all $(q_{12}, q_{13}) \in \{0, 1\}^2$.
- In general, if $e_3 \ne 2$, then $2 - e_3 \ne 0$, so both $\Theta(0, 0) = \eta_0 \ne 0$ and $\Theta(0, 1) = \eta_0 - 2c_{l_3}\zeta_{13}^* \ne 0$ (having unique minimum valuation $\min(0, 2 - e_3)$); thus $g_T^H(x) \ne 0$ on $Z_*(T, a) = \{\hat{q}_{12}(x) = 0\}$. If $e_3 = 2$, then $e_1 > e_3 = 2 \implies e_1 \ge 3 \implies 2 - e_1 \le -1 < 0$, so both $\Theta(0, 0) = \eta_0 \ne 0$ and $\Theta(1, 0) = \eta_0 - 2c_{l_2}\zeta_{12}^* \ne 0$; thus $g_T^H(x) \ne 0$ on $Z_*(T, a) = \{\hat{q}_{13}(x) = 0\}$. Since $1 \oplus \hat{q}_{1j_*}(x)$ is a non-zero polynomial of degree $\le 2$ on $F_*(T, a)$ (equal to $1$ at $x_0 \in \Omega_{T,a}^\circ$), Reed–Muller minimum distance (`S2620(3)` / `S2341(1)`) gives $|Z_*(T, a)| \ge 2^{d_*(T,a) - 2} = \frac{1}{4}|F_*(T,a)|$. $\blacksquare$

---

## 3. Disjoint-Puncture Partition Contradiction, Exact Dyadic Denominator Law, Greedy Binary Gap, and $\mathrm{Ov}_{|T|+2}(H)$ Forcing (`S2982`) {#sec-3}

We now work out the full consequences of Task 2 in the brief: what happens on an in-layer hull $F = F_*(T)$ (or any sub-hull $F = \mathrm{aff}_{\mathbb{F}_2}(E)$ with $\emptyset \ne E \subseteq \Omega_T^\circ$, such as $F = F_*(T, a)$) when external flats $l' \in H \setminus T$ must cover $(1 - \epsilon)|F|$ (or $\ge \frac{1}{4}|F|$) using subflats $B^*_{l'} = F \cap A_{l'}$ that **all have codimension $c^*_{l'} \ge 2$ in $F$** (`S2842(2)`)?

### Theorem 3.1 (`S2982`: Disjoint-Puncture Partition Contradiction, Exact Dyadic Denominator Law, Greedy Binary Gap, and $\mathrm{Ov}_{|T|+2}(H)$ Forcing on Hulls) {#thm-31}

Let $T \subseteq H$ ($|T| = m \ge 1$) have $\Omega_T^\circ = (C_T^H \setminus U_{\le T_*}) \cap \Lambda_k \ne \emptyset$, let $E \subseteq \Omega_T^\circ$ be any non-empty subset, and let $F := \mathrm{aff}_{\mathbb{F}_2}(E) \subseteq F_*(T)$ have dimension $d := \dim_{\mathbb{F}_2} F \ge 2$. Let $\mathcal{I}_H^*(F) := \{l' \in H \setminus T : F \cap A_{l'} \ne \emptyset\}$ ($q := |\mathcal{I}_H^*(F)|$), and for each $l' \in \mathcal{I}_H^*(F)$ let $B^*_{l'} := F \cap A_{l'}$ and $c^*_{l'} := \mathrm{codim}_F(B^*_{l'}) \ge 2$ (`S2842(2)`). Set
$$U_T^{H,*}(F) := \bigcup_{l' \in \mathcal{I}_H^*(F)} B^*_{l'} = F \cap \mathrm{Ov}_{m+1}(H), \qquad \beta(F) := \frac{|U_T^{H,*}(F)|}{|F|}, \qquad \mathcal{K}_H(F) := \sum_{l' \in \mathcal{I}_H^*(F)} 2^{-c^*_{l'}}.$$
Then:

1. **(Exact Multiplicity-Kraft Excess Identity Forcing $\mathrm{Ov}_{m+2}(H)$ and $4$-Flat Coverage Threshold):**
   At every point $x \in F$, let $\mathcal{N}_F(x) := \sum_{l' \in \mathcal{I}_H^*(F)} \mathbf{1}_{B^*_{l'}}(x) = |T_H(x)| - m$. Then:
   $$\mathcal{K}_H(F) = \frac{1}{|F|} \sum_{x \in F \cap \mathrm{Ov}_{m+1}(H)} \big(|T_H(x)| - m\big) = \beta(F) + \frac{1}{|F|} \sum_{x \in F \cap \mathrm{Ov}_{m+2}(H)} \big(|T_H(x)| - m - 1\big),$$
   $$\beta(F) \le 1 - \frac{|E|}{|F|} \le 1 - 2^{-d} < 1, \qquad \text{and} \qquad q = \big|\mathcal{I}_H^*(F)\big| \ge 4\,\mathcal{K}_H(F) \ge 4\,\beta(F).$$
   In particular:
   - Whenever $\beta(F) > \frac{3}{4}$ (or $\mathcal{K}_H(F) > \frac{3}{4}$), **at least $q \ge 4$ distinct external high flats $l'_1, l'_2, l'_3, l'_4 \in H \setminus T$ must intersect $F$**;
   - Whenever $\mathcal{K}_H(F) \ge 1 - \frac{|E|}{|F|}$ (in particular whenever $\mathcal{K}_H(F) \ge 1$), we have $\sum_{x \in F \cap \mathrm{Ov}_{m+2}(H)} (|T_H(x)| - m - 1) \ge |F|(\mathcal{K}_H(F) - 1) + |E| > 0$, so **$F \cap \mathrm{Ov}_{m+2}(H) \ne \emptyset$ is unconditionally forced**!

2. **(Disjoint-Puncture Partition Contradiction, Exact Dyadic Denominator Law, and Greedy Binary Gap when $F \cap \mathrm{Ov}_{m+2}(H) = \emptyset$):**
   Suppose $F \cap \mathrm{Ov}_{m+2}(H) = \emptyset$, so no two external high flats $l'_1 \ne l'_2 \in \mathcal{I}_H^*(F)$ intersect inside $F$ and the non-empty punctures $\{B^*_{l'}\}_{l' \in \mathcal{I}_H^*(F)}$ are **pairwise disjoint** affine subflats of $F$ contained in $F \setminus E$. Let $c_{\max} := \max_{l' \in \mathcal{I}_H^*(F)} c^*_{l'}$ ($= 0$ if $q = 0$) and $d_{\min} := \min_{l' \in \mathcal{I}_H^*(F)} \dim B^*_{l'} = d - c_{\max}$. Then:
   - **(a) Four-Quarter Partition Contradiction:** The number of codimension-$2$ punctures in $\mathcal{I}_H^*(F)$ is **at most $3$** (since $4$ pairwise-disjoint codimension-$2$ subflats in $F$ have combined cardinality $4 \cdot 2^{d-2} = 2^d = |F|$, partitioning $100\%$ of $F$ and forcing $E = \emptyset$, a contradiction).
   - **(b) Exact Dyadic Denominator Law:** Because $|F| = 2^d$ and every $|B^*_{l'}| = 2^{d - c^*_{l'}}$ are integer multiples of $2^{d - c_{\max}} = 2^{d_{\min}}$ and the uncovered complement $F \setminus \bigsqcup_{l' \in \mathcal{I}_H^*(F)} B^*_{l'} \supseteq E$ is non-empty, its cardinality is a positive integer multiple of $2^{d_{\min}}$:
     $$\mathcal{K}_H(F) = \beta(F) \le 1 - 2^{-c_{\max}}, \qquad \Big|F \setminus U_T^{H,*}(F)\Big| \ge 2^{d - c_{\max}} = 2^{d_{\min}} = \min_{l' \in \mathcal{I}_H^*(F)} \big|B^*_{l'}\big|.$$
     In particular, if every active puncture has codimension $2$ ($c_{\max} = 2$), then $\beta(F) \le \frac{3}{4}$ and **at least $\frac{1}{4}|F| = 2^{d-2}$ points of $F$ are completely unpunctured by $H \setminus T$**!
   - **(c) Greedy Binary Gap Theorem:** Because $c^*_{l'} \ge 2$ for all $l' \in \mathcal{I}_H^*(F)$ and $\sum_{l' \in \mathcal{I}_H^*(F)} 2^{-c^*_{l'}} < 1$, we have
     $$\mathcal{K}_H(F) = \beta(F) \le \begin{cases} \dfrac{q}{4} & \text{if } 0 \le q \le 3, \\[6pt] 1 - 2^{-(q-1)} & \text{if } q \ge 3, \end{cases} \qquad \text{so} \qquad \Big|F \setminus U_T^{H,*}(F)\Big| \ge \max\!\Big(2^{d - c_{\max}},\; 2^{d - (q-1)},\; |E|\Big)$$
     (for $q \ge 3$, with equality $\beta(F) = 1 - 2^{-(q-1)}$ if and only if the sorted codimension tuple is $(c^*_{l'_1}, \dots, c^*_{l'_q}) = (2, 2, 2, 3, 4, \dots, q - 1)$).

3. **(Quantitative Forcing of Overlaps in $F \cap \mathrm{Ov}_{m+2}(H)$ on Full-Support and Quarter-Support Hulls):**
   - **(a) Full-Hull Non-Vanishing Regime ($P_T^{\ne 0}|_F \equiv 1$, e.g. Theorem 2.1(2), (3), (4)(a)):**
     Here $F \setminus U_T^{H,*}(F) \subseteq E \cup (F \cap U_{\le T_*})$, so $|F \setminus U_T^{H,*}(F)| \le |E| + |F \cap U_{\le T_*}| \le D_k(d) + |L|2^{T_*}$.
     Define the critical dimension $d_{\mathrm{low}}(F) := \lfloor\log_2(|E| + |F \cap U_{\le T_*}|)\rfloor \le \lfloor\log_2(D_k(d) + |L|2^{T_*})\rfloor$. Whenever $d \ge d_{\mathrm{low}}(F) + 3$ (so $\beta(F) > \frac{3}{4}$ and $q \ge 4$), **if** any of the following holds:
     1. $\mathcal{K}_H(F) \ge 1 - \frac{|E|}{2^d}$, OR
     2. every non-empty puncture $B^*_{l'} = F \cap A_{l'}$ ($l' \in \mathcal{I}_H^*(F)$) has dimension $\dim B^*_{l'} \ge d_{\mathrm{low}}(F) + 1$ (i.e. $c_{\max} \le d - d_{\mathrm{low}}(F) - 1$), OR
     3. $|\mathcal{I}_H^*(F)| = q \le d - d_{\mathrm{low}}(F)$,
     **then $F \cap \mathrm{Ov}_{m+2}(H) \ne \emptyset$ is unconditionally forced** (at least two external high flats $l'_1 \ne l'_2 \in H \setminus T$ must intersect inside $F$)!
   - **(b) General Bounded-Multiplicity Lower Bound on $|F \cap \mathrm{Ov}_{m+2}(H)|$:**
     If $\max_{x \in F} |T_H(x)| \le \mu_0$ ($\mu_0 \ge m + 2$), then
     $$\frac{|F \cap \mathrm{Ov}_{m+2}(H)|}{|F|} \ge \frac{\mathcal{K}_H(F) - \beta(F)}{\mu_0 - m - 1} \ge \frac{\mathcal{K}_H(F) - 1 + |E|/|F|}{\mu_0 - m - 1}.$$

*Proof.*
(1) For every $x \in F$, $\mathcal{N}_F(x) = \mathbf{1}_{\mathcal{N}_F(x) \ge 1} + (\mathcal{N}_F(x) - 1)\mathbf{1}_{\mathcal{N}_F(x) \ge 2}$. Summing over $x \in F$ and dividing by $|F|$ gives $\mathcal{K}_H(F) = \beta(F) + \frac{1}{|F|}\sum_{x \in F \cap \mathrm{Ov}_{m+2}(H)}(|T_H(x)| - m - 1)$. Since $E \subseteq \Omega_T^\circ \cap F$ is disjoint from $U_T^{H,*}(F)$, $|U_T^{H,*}(F)| \le |F| - |E|$, giving $\beta(F) \le 1 - |E|/|F| \le 1 - 2^{-d}$. Since $c^*_{l'} \ge 2$ (`S2842(2)`), each term in $\mathcal{K}_H(F)$ is $\le \frac{1}{4}$, so $\mathcal{K}_H(F) \le \frac{q}{4}$, i.e. $q \ge 4\mathcal{K}_H(F) \ge 4\beta(F)$.

(2) When $F \cap \mathrm{Ov}_{m+2}(H) = \emptyset$, $\mathcal{N}_F(x) \in \{0, 1\}$ for all $x \in F$, so $\{B^*_{l'}\}_{l' \in \mathcal{I}_H^*(F)}$ are pairwise disjoint and $\mathcal{K}_H(F) = \beta(F) \le 1 - |E|/|F| < 1$.
- For (a), if $4$ punctures had $c^*_{l'} = 2$, then $\mathcal{K}_H(F) \ge 4 \cdot \frac{1}{4} = 1$, contradicting $\mathcal{K}_H(F) < 1$.
- For (b), for every $l' \in \mathcal{I}_H^*(F)$, $c^*_{l'} \le c_{\max} \implies \dim B^*_{l'} = d - c^*_{l'} \ge d - c_{\max} = d_{\min}$, so $|B^*_{l'}| = 2^{d_{\min}} \cdot 2^{c_{\max} - c^*_{l'}}$ is an integer multiple of $2^{d_{\min}}$, as is $|F| = 2^{d_{\min}} \cdot 2^{c_{\max}}$. Since $\{B^*_{l'}\}$ are pairwise disjoint and $F \setminus \bigsqcup_{l'} B^*_{l'} \supseteq E \ne \emptyset$, the positive integer $|F \setminus \bigsqcup_{l'} B^*_{l'}| = 2^{d_{\min}}(2^{c_{\max}} - \sum_{l'} 2^{c_{\max} - c^*_{l'}})$ is at least $2^{d_{\min}} = 2^{d - c_{\max}}$.
- For (c), for $0 \le q \le 3$, $\sum_{j=1}^q 2^{-c_j} \le \frac{q}{4}$ since $c_j \ge 2$. For $q \ge 3$, we argue by induction on $q$: at $q = 3$, $\frac{3}{4} = 1 - 2^{-(3-1)}$. For $q \ge 4$, sort $2 \le c_1 \le \dots \le c_q$. If $c_q \le q - 1$, then by (b) $\sum_{j=1}^q 2^{-c_j} \le 1 - 2^{-c_q} \le 1 - 2^{-(q-1)}$. If $c_q \ge q$, then $\sum_{j=1}^{q-1} 2^{-c_j} < 1$, so by the induction hypothesis $\sum_{j=1}^{q-1} 2^{-c_j} \le 1 - 2^{-(q-2)}$, and adding $2^{-c_q} \le 2^{-q}$ gives $\sum_{j=1}^q 2^{-c_j} \le 1 - 2^{-(q-2)} + 2^{-q} = 1 - 3 \cdot 2^{-q} < 1 - 2^{-(q-1)}$. Equality holds iff $c_q = q - 1$ and $\sum_{j=1}^{q-1} 2^{-c_j} = 1 - 2^{-(q-2)}$, i.e. $(c_1, \dots, c_q) = (2, 2, 2, 3, \dots, q-1)$.

(3) Under $P_T^{\ne 0}|_F \equiv 1$, Theorem 1.1(2) gives $F \setminus U_T^{H,*}(F) \subseteq E \cup (F \cap U_{\le T_*})$, so $|F \setminus U_T^{H,*}(F)| \le |E| + |F \cap U_{\le T_*}| < 2^{d_{\mathrm{low}}(F) + 1}$. If $F \cap \mathrm{Ov}_{m+2}(H) = \emptyset$, part (2)(b)–(c) forces $\max(2^{d - c_{\max}}, 2^{d - (q-1)}) \le |F \setminus U_T^{H,*}(F)| < 2^{d_{\mathrm{low}}(F) + 1}$, so $d - c_{\max} \le d_{\mathrm{low}}(F)$ ($\dim B^*_{l'_{\min}} \le d_{\mathrm{low}}(F)$) and $d - (q - 1) \le d_{\mathrm{low}}(F)$ ($q \ge d - d_{\mathrm{low}}(F) + 1$), contradicting conditions (2) and (3); and condition (1) directly contradicts $\mathcal{K}_H(F) = \beta(F) \le 1 - |E|/2^d$. Finally, (3)(b) follows from part (1) since $|T_H(x)| - m - 1 \le \mu_0 - m - 1$ on $F$. $\blacksquare$

---

## 4. Hull-Level Active-Cell Kraft Law, Double Codimension Drop Along Hull Chains, and Downward Induction on $d_*(T)$ (`S2983`) {#sec-4}

We now combine Theorems 1.1–3.1 (`S2980`–`S2982`) to upgrade `S2622` (Agent 17, Theorem 3.1) from ambient flats $A_T$ to in-layer hulls $F_*(T)$ (and parity sub-hulls $F_*(T, a)$), proving the **Double Codimension Drop per Step** along hull chains and sharpening downward induction.

### Theorem 4.1 (`S2983`: Hull-Level Active-Cell Kraft Law, Double Codimension Drop Along Hull Chains, and Sharpened Downward Induction on $d_*(T)$) {#thm-41}

In the setting of Theorem 1.1 (`S2980`):

1. **(Hull-Level Active-Cell Kraft Covering Law with Codimension $\ge 2$ and Zero Flat-Closedness Assumption):**
   Let $T \subseteq H$ ($|T| = m \ge 1$) be **any** active cell with $\Omega_T^\circ = (C_T^H \setminus U_{\le T_*}) \cap \Lambda_k \ne \emptyset$, and let $F = \mathrm{aff}_{\mathbb{F}_2}(E) \subseteq F_*(T)$ ($\emptyset \ne E \subseteq \Omega_T^\circ$, $\dim F = d$) be any non-empty sub-hull (such as $F = F_*(T)$ or $F = F_*(T, a)$) with effective Reed–Muller degree $D_{\mathrm{eff}}^*(F) \in [0, 3(m-1)]$ defined by $|\mathrm{supp}(P_T^{\ne 0}|_F)| \ge 2^{d - D_{\mathrm{eff}}^*(F)}$.
   If $d \ge T_* + D_{\mathrm{eff}}^*(F) + \lceil\log_2(4|L|)\rceil$ and $2^{d - D_{\mathrm{eff}}^*(F) - 2} > D_k(d)$ (or if $d \ge T_* + d_0^*(D_T(F), k) + \lceil\log_2(2|L|)\rceil$ with no side condition), then $U_T^{H,*}(F) = \bigcup_{l' \in H \setminus T} (F \cap A_{l'})$ satisfies
   $$\big|U_T^{H,*}(F)\big| > \frac{1}{2}\, 2^{d - D_{\mathrm{eff}}^*(F)}, \qquad \mathcal{K}_H(F) = \sum_{\substack{l' \in H \setminus T \\ F \cap A_{l'} \ne \emptyset}} 2^{-\mathrm{codim}_F(F \cap A_{l'})} > 2^{-D_{\mathrm{eff}}^*(F) - 1},$$
   where **every** non-empty term in the sum has $\mathrm{codim}_F(F \cap A_{l'}) \ge 2$, and there exists at least one partner $l' \in H \setminus T$ such that
   $$\mathbf{2} \le \mathrm{codim}_F\big(F \cap A_{l'}\big) \le D_{\mathrm{eff}}^*(F) + \big\lceil\log_2(|H \setminus T|)\big\rceil + 1,$$
   $$\dim\big(F \cap A_{T \cup \{l'\}}\big) = \dim\big(F \cap A_{l'}\big) \in \Big[d - D_{\mathrm{eff}}^*(F) - \big\lceil\log_2(|H \setminus T|)\big\rceil - 1,\;\; d - \mathbf{2}\Big].$$

2. **(Double Codimension Drop Along Any Chain of In-Layer Cell Hulls):**
   Let $T_1 \subsetneq T_2 \subsetneq \dots \subsetneq T_{s+1} \subseteq H$ ($s \ge 1$) be any strictly increasing chain of subsets of $H$, and let $F_1 \supseteq F_2 \supseteq \dots \supseteq F_{s+1}$ be a nested chain of affine flats such that for each $j \in \{1, \dots, s\}$, $F_j = \mathrm{aff}_{\mathbb{F}_2}(E_j)$ for some non-empty subset $E_j \subseteq \Omega_{T_j}^\circ$ and $F_{j+1} \subseteq F_j \cap A_{T_{j+1}}$ ($F_{s+1} \ne \emptyset$). Then at **every** step $j \in \{1, \dots, s\}$, $\mathrm{codim}_{F_j}(F_{j+1}) \ge \mathrm{codim}_{F_j}(F_j \cap A_{T_{j+1}}) \ge \mathbf{2}$, and therefore:
   $$\dim F_{s+1} \le \dim F_1 - \mathbf{2s}, \qquad \big|F_{s+1} \cap \Lambda_k\big| \le D_k\big(\dim F_1 - 2s\big).$$

3. **(Sharpened Hull-Level Downward Induction Without Any Flat-Closedness Hypothesis or $\mu_0$ Barrier):**
   Fix **any** integer $\mu_0 \ge 1$. For each $m \in \{1, \dots, \mu_0\}$, let $D_{\max}^*(m)$ be an upper bound on the effective hull degree $D_{\mathrm{eff}}^*(F_*(T))$ (or $D_{\mathrm{eff}}^*(F_*(T, a))$) of active $m$-cells $T \subseteq H$:
   - Unconditionally for arbitrary complex coefficients $c_l \in \mathbb{C} \setminus \{0\}$ (`S2620`): $D_{\max}^*(1) = 0$ and $D_{\max}^*(m) = 3(m - 1)$ for $m \ge 2$ (or $D_{\max}^*(m) = 2(m - 1)$ on parity sub-hulls $F_*(T, a)$);
   - On the deep web $H_{\mathrm{deep}}$ (Theorem 2.1, `S2981`):
     $$D_{\max}^*(1) = 0, \qquad D_{\max}^*(2) = \begin{cases} 0 & (e_1 \ge 3), \\ 2 & (e_1 \ge 1), \end{cases} \qquad D_{\max}^*(3) = \begin{cases} 0 & \text{on } F_*(T,a) \text{ for } e_1, e_3 \ne 2, \\ 2 & \text{on } F_*(T,a) \text{ for all } e_1 > e_3 \ge 1, \\ 5 & \text{on unsplit } F_*(T). \end{cases}$$
   Define recursively from $m = \mu_0 + 1$ down to $m = 1$:
   $$d_{\mathrm{cut}}^*(\mu_0 + 1) := T_*, \qquad d_{\mathrm{cut}}^*(m) := \max\!\Big(d_{\mathrm{cut}}^*(m+1) + D_{\max}^*(m) + \lceil\log_2 M\rceil + 2,\;\; d_0^*\big(D_{\max}^*(m) + 2, k\big)\Big) \quad (1 \le m \le \mu_0).$$
   Then for **every** active cell $T \subseteq H$ ($1 \le |T| \le \mu_0$, with **no** flat-closedness hypothesis on $T$) and its hull $F = F_*(T)$ (or $F = F_*(T, a)$):
   - Whenever every $l' \in H \setminus T$ meeting $(F \setminus \Lambda_k) \setminus U_{\le T_*}$ satisfies $\dim(F \cap A_{l'}) \le d_{\mathrm{cut}}^*(|T| + 1)$, we have
     $$\dim F \le d_{\mathrm{cut}}^*(|T|), \qquad \text{and hence} \qquad |F \cap \Omega_T^\circ| \le h_{F \cap \Omega_T^\circ}(k) \le D_k\big(d_{\mathrm{cut}}^*(|T|)\big)$$
     (equivalently, $\dim F > d_{\mathrm{cut}}^*(|T|) \implies F \cap \Omega_T^\circ = \emptyset$!).
   - In particular, comparing the cumulative degree sum $\sum_{m=1}^{\mu_0} D_{\max}^*(m)$ at $\mu_0 = 3$:
     - `S2422` (on $A_T$): $3(1 + 2 + 3) = 18$;
     - `S2622` (on $A_T$): $3(0 + 1 + 2) = 9$;
     - **Theorem 4.1(3) (`S2983`, on $F_*(T, a)$ for deep cells):** $0 + 2 + 2 = \mathbf{4}$ (for general $e_1 > e_3 \ge 1$) and $0 + 0 + 0 = \mathbf{0}$ (for $e_1 > e_3 \ge 3$)!

*Proof.*
(1) Under $d \ge T_* + D_{\mathrm{eff}}^*(F) + \lceil\log_2(4|L|)\rceil$ and $2^{d - D_{\mathrm{eff}}^*(F) - 2} > D_k(d)$, we have $D_k(d) < \frac{1}{4} 2^{d - D_{\mathrm{eff}}^*(F)}$ and $|F \cap U_{\le T_*}| \le |L| 2^{T_*} \le \frac{1}{4} 2^{d - D_{\mathrm{eff}}^*(F)}$. Since $\mathrm{supp}(P_T^{\ne 0}|_F) \subseteq (F \cap \Omega_T^\circ) \cup (F \cap U_{\le T_*}) \cup U_T^{H,*}(F)$ and $|\mathrm{supp}(P_T^{\ne 0}|_F)| \ge 2^{d - D_{\mathrm{eff}}^*(F)}$, subtracting the first two terms gives $|U_T^{H,*}(F)| > \frac{1}{2} 2^{d - D_{\mathrm{eff}}^*(F)}$. Dividing by $|F| = 2^d$ gives $\mathcal{K}_H(F) > 2^{-D_{\mathrm{eff}}^*(F) - 1}$. By `S2842(2)`, every non-empty $F \cap A_{l'}$ ($l' \in H \setminus T$) has $\mathrm{codim}_F(F \cap A_{l'}) \ge 2$, and the pigeonhole principle over the $\le |H \setminus T|$ active terms gives $\max_{l' \in H \setminus T} 2^{-\mathrm{codim}_F(F \cap A_{l'})} > \frac{1}{|H \setminus T|} 2^{-D_{\mathrm{eff}}^*(F) - 1}$, proving $2 \le \mathrm{codim}_F(F \cap A_{l'}) \le D_{\mathrm{eff}}^*(F) + \lceil\log_2(|H \setminus T|)\rceil + 1$.

(2) For each $j \in \{1, \dots, s\}$, pick any $l_{j+1} \in T_{j+1} \setminus T_j \subseteq H \setminus T_j$. Since $\emptyset \ne F_{j+1} \subseteq F_j \cap A_{T_{j+1}} \subseteq F_j \cap A_{l_{j+1}}$ and $F_j = \mathrm{aff}_{\mathbb{F}_2}(E_j)$ with $\emptyset \ne E_j \subseteq \Omega_{T_j}^\circ \subseteq A_{T_j} \setminus A_{l_{j+1}}$, Theorem 1.1(1)(c) (`S2842(2)`) applied to $F_j$ and $l' = l_{j+1} \notin T_j$ gives $\mathrm{codim}_{F_j}(F_j \cap A_{l_{j+1}}) \ge 2$, so $\dim F_{j+1} \le \dim(F_j \cap A_{l_{j+1}}) \le \dim F_j - 2$. Summing over $j = 1, \dots, s$ gives $\dim F_{s+1} \le \dim F_1 - 2s$.

(3) Suppose for contradiction that $F \cap \Omega_T^\circ \ne \emptyset$ and $d := \dim F \ge d_{\mathrm{cut}}^*(m) + 1$ ($m = |T|$). Since $d \ge d_0^*(D_{\max}^*(m) + 2, k)$, we have $D_k(d) < 2^{d - D_{\max}^*(m) - 2} = \frac{1}{4} 2^{d - D_{\max}^*(m)}$. Meanwhile, every point of $\mathrm{supp}(P_T^{\ne 0}|_F) \setminus (F \cap \Omega_T^\circ)$ lies in $(F \cap U_{\le T_*}) \cup \bigcup_{l' \in H \setminus T}^* (F \cap A_{l'})$ where the union is over $l' \in H \setminus T$ meeting $(F \setminus \Lambda_k) \setminus U_{\le T_*}$. By hypothesis, each such $l'$ has $|F \cap A_{l'}| \le 2^{d_{\mathrm{cut}}^*(m+1)}$, so
$$\Big|(F \cap U_{\le T_*}) \cup \bigcup_{l' \in H \setminus T}^* (F \cap A_{l'})\Big| \le |L| 2^{T_*} + |H \setminus T| 2^{d_{\mathrm{cut}}^*(m+1)} \le M \cdot 2^{d_{\mathrm{cut}}^*(m+1)} \le 2^{d_{\mathrm{cut}}^*(m+1) + \lceil\log_2 M\rceil} \le \frac{1}{8} 2^{d - D_{\max}^*(m)}.$$
Thus $|\mathrm{supp}(P_T^{\ne 0}|_F)| < (\frac{1}{4} + \frac{1}{8}) 2^{d - D_{\max}^*(m)} < 2^{d - D_{\max}^*(m)} \le 2^{d - D_{\mathrm{eff}}^*(F)}$, a contradiction! $\blacksquare$

---

## 5. Point-Anchored Hyperplane-Coset Peeling Inside $F_*(T)$ and $M$-Free Multiplicity-Kraft Inheritance on Slices (`S2984`) {#sec-5}

What happens when we combine Point-Anchored Hyperplane-Coset Puncture Elimination (`S2483`) inside $F_*(T)$ anchored at $x_0 \in \Omega_T^\circ$ with our Point-Anchored Grassmannian Reed–Muller Bound (`S2980(3)(a)`) and the Multiplicity-Kraft Sum Rule (`S2484(2)`)?
We prove that on **every** affine subflat $F_J \subseteq F_*(T)$, if $\max_{x \in F_*(T)} |T_H(x)| \le \mu_0$ (i.e. $F_*(T) \cap \mathrm{Ov}_{\mu_0+1}(H) = \emptyset$), the remaining punctures on $F_J$ inherit the **$M$-free Multiplicity-Kraft bound $\le \mu_0 - |T|$ with zero $2^{r_J}$ blowup**!

### Theorem 5.1 (`S2984`: Point-Anchored Hyperplane-Coset Peeling Inside $F_*(T)$ and $M$-Free Multiplicity-Kraft Inheritance on Slices) {#thm-51}

Let $T \subseteq H$ ($|T| = m \ge 1$) have $\Omega_T^\circ = (C_T^H \setminus U_{\le T_*}) \cap \Lambda_k \ne \emptyset$, fix an anchor $x_0 \in \Omega_T^\circ$, and let $F = \mathrm{aff}_{\mathbb{F}_2}(E) \subseteq F_*(T)$ ($\{x_0\} \subseteq E \subseteq \Omega_T^\circ$, $\dim F = d$) have polynomial degree $D_T(F) = \deg_{\mathbb{F}_2}(P_T^{\ne 0}|_F) \le 3(m-1)$ and crossover constant $d_0^* := d_0^*(D_T(F), k)$. For each $l' \in \mathcal{I}_H^*(F) = \{l' \in H \setminus T : F \cap A_{l'} \ne \emptyset\}$, choose an affine hyperplane $H^*_{l'} = \{x \in F : \alpha_{l'}(x) = 0\} \supseteq B^*_{l'} = F \cap A_{l'}$ avoiding $x_0$ ($\alpha_{l'}(x_0) = 1$), and for any subset $J \subseteq \mathcal{I}_H^*(F)$ define the point-anchored coset slice
$$F_J := \bigcap_{l' \in J} \big\{x \in F : \alpha_{l'}(x) = 1\big\} \ni x_0, \qquad r_J := \mathrm{codim}_F(F_J) = \dim_{\mathbb{F}_2}\mathrm{span}\{d\alpha_{l'} : l' \in J\} \le |J|.$$
Then:

1. **(Complete Elimination of $J$ and $M$-Free Multiplicity-Kraft Inheritance on $F_J$ Without $2^{r_J}$ Blowup):**
   We have $x_0 \in F_J \cap \Omega_T^\circ$, $\dim F_J = d - r_J$, and $F_J \cap A_{l'} = \emptyset$ for **every** $l' \in J$. Moreover, for the remaining external high flats $(H \setminus T) \setminus J$, the exact Multiplicity-Kraft identity holds directly on $F_J$:
   $$\sum_{\substack{l' \in (H \setminus T) \setminus J \\ F_J \cap A_{l'} \ne \emptyset}} 2^{-\mathrm{codim}_{F_J}(F_J \cap A_{l'})} = \frac{1}{|F_J|} \sum_{x \in F_J \cap \mathrm{Ov}_{m+1}(H)} \big(|T_H(x)| - m\big).$$
   In particular, whenever $\max_{x \in F} |T_H(x)| \le \mu_0$ (i.e. $F \cap \mathrm{Ov}_{\mu_0+1}(H) = \emptyset$), for **every** subset $J \subseteq \mathcal{I}_H^*(F)$ (regardless of $r_J$!), the Kraft sum on $F_J$ is bounded **independently of $M$, $n$, and $r_J$** by:
   $$\sum_{\substack{l' \in (H \setminus T) \setminus J \\ F_J \cap A_{l'} \ne \emptyset}} 2^{-\mathrm{codim}_{F_J}(F_J \cap A_{l'})} \le (\mu_0 - m)\left(1 - \frac{|F_J \cap \Omega_T^\circ|}{|F_J|}\right) < \mu_0 - m!$$

2. **(Point-Anchored Low-Codimension Cut-Rank Lower Bound and Overlap Forcing on $F$):**
   For any codimension cutoff $c_* \ge 2$, let $S_{\mathrm{low}}^*(F, c_*) := \{l' \in \mathcal{I}_H^*(F) : 2 \le c^*_{l'} \le c_*\}$ and $r_{\mathrm{low}}^*(F, c_*) := r_{S_{\mathrm{low}}^*(F, c_*)} \le |S_{\mathrm{low}}^*(F, c_*)|$.
   - Whenever $d \ge d_0^* + r_{\mathrm{low}}^*(F, c_*)$, applying Theorem 1.1(3)(a) (`S2980`) to the slice $F_{S_{\mathrm{low}}^*(F, c_*)} \ni x_0$ forces
     $$|L|\, 2^{T_*} + |H \setminus T|\, 2^{d - c_* - 1} \ge \big|F_{S_{\mathrm{low}}^*(F, c_*)} \cap U_{\le T_*}\big| + \Big|\bigcup_{l' \notin S_{\mathrm{low}}^*(F, c_*)} (F_{S_{\mathrm{low}}^*(F, c_*)} \cap A_{l'})\Big| \ge \left\lceil \frac{2^{d - r_{\mathrm{low}}^*(F, c_*)} - 1}{2^{d_0^*} - 1} \right\rceil > 2^{d - r_{\mathrm{low}}^*(F, c_*) - d_0^*}.$$
   - Consequently, for every $c_* \ge 2$ such that $d \ge T_* + r_{\mathrm{low}}^*(F, c_*) + d_0^* + \lceil\log_2(2|L|)\rceil$, we must have
     $$\big|S_{\mathrm{low}}^*(F, c_*)\big| \ge r_{\mathrm{low}}^*(F, c_*) \ge c_* - d_0^* - \big\lceil\log_2(2|H \setminus T|)\big\rceil,$$
     which forces
     $$\frac{1}{|F|} \sum_{x \in F \cap \mathrm{Ov}_{m+1}(H)} \big(|T_H(x)| - m\big) \ge \big|S_{\mathrm{low}}^*(F, c_*)\big| \cdot 2^{-c_*} \ge \big(c_* - d_0^* - \lceil\log_2(2|H \setminus T|)\rceil\big)\, 2^{-c_*}.$$

*Proof.*
(1) By construction of $\alpha_{l'}$, $x_0 \in F_J$ and $B^*_{l'} \subseteq \{\alpha_{l'} = 0\}$, so $F_J \cap B^*_{l'} = \emptyset$ for all $l' \in J$. At every point $x \in F_J \subseteq F \subseteq A_T$, we have $T \subseteq T_H(x)$ and $x \notin A_{l'}$ for all $l' \in J$, so $\sum_{l' \in (H \setminus T) \setminus J} \mathbf{1}_{F_J \cap A_{l'}}(x) = |T_H(x)| - m$. Summing over $x \in F_J$ and dividing by $|F_J|$ gives the exact identity. If $\max_{x \in F} |T_H(x)| \le \mu_0$, then since $F_J \subseteq F$, every $x \in F_J \setminus \Omega_T^\circ$ has $|T_H(x)| - m \le \mu_0 - m$ while every $x \in F_J \cap \Omega_T^\circ$ has $|T_H(x)| - m = 0$, yielding the bound $< \mu_0 - m$.

(2) On $F_J$ with $J = S_{\mathrm{low}}^*(F, c_*)$, all punctures $l' \in S_{\mathrm{low}}^*(F, c_*)$ are eliminated, and every remaining $l' \in \mathcal{I}_H^*(F) \setminus S_{\mathrm{low}}^*(F, c_*)$ has $c^*_{l'} \ge c_* + 1$, hence $|F_J \cap A_{l'}| \le |B^*_{l'}| \le 2^{d - c_* - 1}$. Meanwhile $|F_J \cap U_{\le T_*}| \le |L| 2^{T_*}$. Applying Theorem 1.1(3)(a) (`S2980`) to $F_J \ni x_0$ gives the first inequality. When $d \ge T_* + r_{\mathrm{low}}^*(F, c_*) + d_0^* + \lceil\log_2(2|L|)\rceil$, we have $|L| 2^{T_*} \le \frac{1}{2} 2^{d - r_{\mathrm{low}}^*(F, c_*) - d_0^*}$, so $|H \setminus T| 2^{d - c_* - 1} > \frac{1}{2} 2^{d - r_{\mathrm{low}}^*(F, c_*) - d_0^*}$, which rearranges to $r_{\mathrm{low}}^*(F, c_*) \ge c_* - d_0^* - \lceil\log_2(2|H \setminus T|)\rceil$. $\blacksquare$

---

## 6. Master Fixed-$k$ Hull-Pruned $\mathrm{Ov}_3$ and $\mathrm{Ov}_4$ Slicing Theorem at $k \in \{3, 5, 7\}$ (`S2985`) {#sec-6}

We now synthesize `S2802` / `S2805` (Zero-Crosstalk Elimination of High-Dimension Deep 3-Cells), `S2623`–`S2624` (Direct RREF Cell Cover & Pair-Eliminated General-$\mu_0$ Slicing), `S2906` (Unconditional $\mu_0 = 8$ Affine-Phase-Cell Closure), and our Theorems 1.1–5.1 (`S2980`–`S2984`) for fixed $k \in \{3, 5, 7\}$.

### Theorem 6.1 (`S2985`: Master Fixed-$k$ Hull-Pruned $\mathrm{Ov}_3 / \mathrm{Ov}_4$ Slicing and Downward-Induction Extinction Theorem for $k \in \{3, 5, 7\}$) {#thm-61}

Let $k \in \{3, 5, 7\}$ be fixed, let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ on $\mathbb{F}_2^n$ ($M = \chi(D^n_k)$), and set $e_{\mathrm{sh}} = 0$, $a_N = \lceil\log_2\binom{n}{k}\rceil$, and $T_* = a_N - 1 + \lceil 5k/2\rceil = O(k\log n)$ as in `S2346` and `S2802` (so $H_{\mathrm{deep}} = \{l \in H : v_\varpi(c_l) \le -1\}$). Then:

1. **(Hull-Dimension Replacement in Direct RREF and Zero-Crosstalk Layer Slicing):**
   - **(a) Zero-Crosstalk High-Hull 3-Cell Elimination (`S2802` + `S2981` + `S2982`):**
     For every active deep 3-cell $T = \{l_1, l_2, l_3\} \in \binom{H_{\mathrm{deep}}}{3}$ ($e_1 = e_2 > e_3 \ge 1$) and $a \in \{0, 1\}$ with $\Omega_{T,a}^\circ \ne \emptyset$ and hull $F_*(T, a) = \mathrm{aff}_{\mathbb{F}_2}(\Omega_{T,a}^\circ)$ of dimension $d_*(T, a) = \dim F_*(T, a)$:
     - If $d_*(T, a) > T_*$, $\Omega_{T,a}^\circ$ is **eliminated at zero piece blowup and zero 2-adic depth cost** off $\mathrm{Ov}_4(H_{\mathrm{deep}})$ by `S2802`, AND whenever $d_*(T, a) \ge T_* + \lceil\log_2(16|L|)\rceil + 2$, Theorem 2.1(4) (`S2981`) and Theorem 3.1 (`S2982`) force
       $$\big|F_*(T, a) \cap \mathrm{Ov}_4(H_{\mathrm{deep}})\big| \ge \frac{1}{8}\big|F_*(T, a)\big| = 2^{d_*(T,a) - 3}$$
       (and $\ge \frac{3}{4}|F_*(T, a)|$ whenever $e_1 \ne 2$ and $e_3 \ne 2$, requiring **at least $4$ external flats $l'_1, l'_2, l'_3, l'_4 \in H \setminus T$** of codimension $\ge 2$ in $F_*(T, a)$ and forcing $F_*(T, a) \cap \mathrm{Ov}_5(H) \ne \emptyset$ unless a dyadic cascade of $\ge d_*(T,a) - T_* - \lceil\log_2(2|L|)\rceil$ disjoint punctures reaches dimension $\le T_* + \lceil\log_2(2|L|)\rceil$!).
     - Consequently, every active deep 3-cell sub-hull $F_*(T, a)$ with $F_*(T, a) \cap \mathrm{Ov}_4(H) = \emptyset$ satisfies the **unconditional $M$-free dimension bound**
       $$d_*(T, a) \le \max\!\Big(T_* + \big\lceil\log_2(4|L|)\big\rceil + 2,\;\; d_0^*(2, k)\Big) = T_* + \big\lceil\log_2(4|L|)\big\rceil + 2,$$
       and when $e_1 \ne 2, e_3 \ne 2$, $d_*(T, a) \le T_* + \lceil\log_2(2|L|)\rceil$!
   - **(b) Hull-Level Downward Induction Pruning up to Any Multiplicity $\mu_0 \ge 3$ (`S2983` + `S2623`):**
     For any $\mu_0 \ge 3$ and any active cell $T \in \mathcal{A}_{\mathrm{act}}(H_{\mathrm{deep}}, [3, \mu_0])$, its in-layer contribution $\Omega_T^\circ$ has capacity $h_{\Omega_T^\circ}(k) \le D_k(d_*(T))$, where $d_*(T) = \dim F_*(T)$ (not $\dim A_T$!) is governed by the hull-level downward induction of Theorem 4.1(3) (`S2983`). In particular, if every active cell $T$ of size $|T| = \mu_0$ has $F_*(T) \cap \mathrm{Ov}_{\mu_0+1}(H) \subseteq U_{\le T_*}$ (or $|(F_*(T) \cap \mathrm{Ov}_{\mu_0+1}(H)) \setminus U_{\le T_*}| \le M 2^{T_*}$), then **every** active cell $T \subseteq H$ ($1 \le |T| \le \mu_0$) satisfies
     $$d_*(T) \le d_{\mathrm{cut}}^*(|T|) = O_{\mu_0, k}(\log n), \qquad |\Omega_T^\circ| \le h_{\Omega_T^\circ}(k) \le D_k\big(d_{\mathrm{cut}}^*(|T|)\big) = O_{\mu_0, k}\big((\log n)^k\big),$$
     even if the ambient intersection flats $A_T$ have dimension $\dim A_T = \Omega(n)$!

2. **(Explicit Fixed-$k$ Super-Quadratic Dicke Stabilizer Rank Reductions at $k \in \{3, 5, 7\}$):**
   Let $\mathcal{F}_{\mathrm{lo, act}}^{\max}(H_{\mathrm{deep}}, 3, T_*)$ be the family of inclusion-maximal affine hulls $F_*(T, a)$ with $\Omega_{T,a}^\circ \ne \emptyset$ and $d_*(T, a) \le T_*$. Then:
   $$\binom{n}{k} \le \Big(|L| + \big|\mathcal{F}_{\mathrm{lo, act}}^{\max}(H_{\mathrm{deep}}, 3, T_*)\big|\Big) D_k(T_*) + \sum_{T \in \mathcal{A}_{\mathrm{act}}(H_{\mathrm{deep}}, [4, \mu_0])} D_k\big(d_*(T)\big) + \big|(\mathrm{Ov}_{\mu_0+1}(H_{\mathrm{deep}}) \setminus U_{\le T_*}) \cap \Lambda_k\big|.$$
   In particular:
   - **At $k = 7$ (`S0622` $\implies$ `S0023`):** By `S2624` and `S2906` at $\mu_0 = 3$ ($T_*(3) = a_N - 1 + 25$), every 3-cell is absorbed at depth $\le 4$ into at most $\binom{M}{3}$ flats, so under $h_{\mathrm{Ov}_4(H_{\mathrm{deep}}) \setminus U_{\le T_*(3)}}(7) \le (1 - \delta)\binom{n}{7}$ ($\delta \in (0, 1]$) — or under our hull downward-induction hypothesis where every active 4-cell hull $F_*(T)$ has $d_*(T) \le d_{\mathrm{cut}}^*(4)$ and $|\mathcal{A}_{\mathrm{act}}(H_{\mathrm{deep}}, 4)| = o(n^7 / \log^7 n)$ — we have
     $$\chi(D^n_7) = \Omega_\delta\!\left(\left(\frac{n}{\log n}\right)^{7/3}\right) = \Omega_\delta\big(n^{7/3 - o(1)}\big) \gg n^2,$$
     which unconditionally implies $\chi(T^{\otimes n}) = \Omega(n^{7/3 - o(1)})$ (`S0623` $\implies$ `S0023`).
   - **At $k = 5$ (`S0045` $\implies$ `S0023`) and $k = 3$ (`S0351` $\implies$ `S0023`):** Whenever $|\mathcal{F}_{\mathrm{lo, act}}^{\max}(H_{\mathrm{deep}}, 3, T_*)| = O(M^{k/(2+\epsilon)})$ and $h_{\mathrm{Ov}_4(H_{\mathrm{deep}}) \setminus U_{\le T_*}}(k) \le (1 - \delta)\binom{n}{k}$, we obtain $\chi(D^n_k) \ge n^{2+\epsilon}$ ($\Omega(n^3/\log^3 n)$ at $k=3$ and $\Omega(n^5/\log^5 n)$ at $k=5$ when $|\mathcal{F}_{\mathrm{lo, act}}^{\max}| = O(M)$).

*Proof.*
(1) Part (a) combines `S2802(1)–(2)` with Theorem 2.1(4) (`S2981`), Theorem 3.1 (`S2982`), and Theorem 4.1(1) (`S2983`) on $F = F_*(T, a)$: if $F_*(T, a) \cap \mathrm{Ov}_4(H) = \emptyset$, then $U_T^{H,*}(F_*(T,a)) = \emptyset$, so Theorem 4.1(1) forces $d_*(T, a) \le T_* + D_{\mathrm{eff}}^*(T, a) + \lceil\log_2(4|L|)\rceil$ with $D_{\mathrm{eff}}^*(T, a) \le 2$ (and $D_{\mathrm{eff}}^*(T, a) = 0$ when $e_1, e_3 \ne 2$). Part (b) follows directly from Theorem 1.1(1)(a) (`S2980`) and Theorem 4.1(3) (`S2983`).

(2) By `S2802(2)`, $\Lambda_k \subseteq \mathrm{cl}_k\big(U_{\le T_*} \cup \bigcup_{F \in \mathcal{F}_{\mathrm{lo, act}}^{\max}(H_{\mathrm{deep}}, 3, T_*)} F \cup (\mathrm{Ov}_4(H_{\mathrm{deep}}) \setminus U_{\le T_*})\big)$. Partitioning $(\mathrm{Ov}_4(H_{\mathrm{deep}}) \setminus U_{\le T_*}) \cap \Lambda_k$ into the in-layer cells $\Omega_T^\circ \subseteq F_*(T) \cap \Lambda_k$ for $T \in \mathcal{A}_{\mathrm{act}}(H_{\mathrm{deep}}, [4, \mu_0])$ plus $(\mathrm{Ov}_{\mu_0+1}(H_{\mathrm{deep}}) \setminus U_{\le T_*}) \cap \Lambda_k$ and applying Theorem 1.1(1)(a) ($h_{\Omega_T^\circ}(k) \le D_k(d_*(T))$) gives the master inequality. The $k = 7, 5, 3$ consequences follow from `S2624`, `S2625(3)`, `S2805(2)`, and `S0623`. $\blacksquare$

---

## 7. Capped Computational Verification (`S2986`) {#sec-7}

We implemented and ran the verification script `scripts/r31_35_codim2_hull_kraft_check.py` via `scripts/run_capped.py`:
```
uv run --with numpy python -u scripts/run_capped.py --gib 4 --floor 6 python -u scripts/r31_35_codim2_hull_kraft_check.py
```
All four test suites passed with zero errors (peak RSS `0.00 GiB`, exit `0`):
1. **Test 1 (Exact Constant Thresholds $d_0^*(D, k)$):** Verified $2^{d_0^* - D} > D_k(d_0^*)$ and $2^{d_0^* - 1 - D} \le D_k(d_0^* - 1)$ across all $k \in \{3, 5, 7\}$ and $D \in \{0, 2, 3, 4, 5, 6, 8, 9, 12\}$.
2. **Test 2 (Universal Codimension-$\ge 2$ Puncture Law on Layer-Cell Hulls $F_*(T)$):** Generated $239$ random non-empty punctured Dicke layer cells $\Omega_T^\circ \subseteq \Lambda_k$ for $(n, k) \in \{(8, 3), (9, 3), (10, 5)\}$ and tested $662$ non-empty intersections $F_*(T) \cap A_{l'}$ ($l' \notin T$); **$100\%$ ($662/662$) had codimension $\ge 2$ in $F_*(T)$**.
3. **Test 3 (Universal In-Layer Anchor Difference Formula on Deep 2-Cells & 3-Cells):**
   - Verified $1920$ deep 2-cell configurations ($e_1 = e_2 \in [3, 7]$): **$100\%$ had $g_T^H(x) \ne 0$ everywhere on $F_*(T)$ ($P_T^{\ne 0}|_{F_*(T)} \equiv 1$)**.
   - Verified $5760$ deep 3-cell configurations with $e_1 = e_2 > e_3 \ge 1$ and $e_1 \ne 2, e_3 \ne 2$: **$100\%$ had all four phase-atom values $\Theta(\pm 1, \pm 1) \ne 0$ ($P_T^{\ne 0}|_{F_*(T,a)} \equiv 1$)**.
   - Verified $2880$ special deep 3-cell configurations ($e_3 = 2$ or $e_1 = 2, e_3 = 1$): **$100\%$ had at most $1$ zero atom ($\ge 3/4$ non-zero atoms, confirming $|\mathrm{supp}(P_T^{\ne 0}|_{F_*(T,a)})| \ge \frac{1}{4}|F_*(T,a)|$)**.
4. **Test 4 (Greedy Binary Gap Theorem & Dyadic Denominator Law):** Exhaustively verified across all codimension tuples $(c_1, \dots, c_q) \in \{2, \dots, 8\}^q$ ($1 \le q \le 7$) with $\sum_{j=1}^q 2^{-c_j} < 1$ that $\sum_{j=1}^q 2^{-c_j} \le 1 - 2^{-c_{\max}}$ and $\max \sum_{j=1}^q 2^{-c_j} = 1 - 2^{-(q-1)}$ for $q \ge 3$, uniquely attained at $(2, 2, 2, 3, 4, \dots, q-1)$.

---

## 8. Summary of Proposed Cards (`attacks/round31-argon/cards-35/`, IDs `S2980`–`S2986`)

| Card ID | Kind | Status | Priority | Title |
| :--- | :--- | :--- | :--- | :--- |
| `S2980` | `theorem` | `proved` | `high` | Codimension-2 layer-cell hull Reed-Muller sandwich and point-anchored Grassmannian lower bound |
| `S2981` | `theorem` | `proved` | `high` | Universal in-layer anchor difference formula and full-hull non-vanishing on deep 2-cells and 3-cells |
| `S2982` | `theorem` | `proved` | `high` | Disjoint-puncture partition contradiction, dyadic denominator law, greedy binary gap, and Ov_{m+2} forcing on hulls |
| `S2983` | `theorem` | `proved` | `high` | Hull-level active-cell Kraft law, double codimension drop along hull chains, and downward induction on d_*(T) |
| `S2984` | `theorem` | `proved` | `high` | Point-anchored hyperplane-coset peeling inside F_*(T) and M-free Multiplicity-Kraft inheritance on slices |
| `S2985` | `theorem` | `proved` | `high` | Master fixed-k hull-pruned Ov3 and Ov4 slicing theorem for k in {3, 5, 7} |
| `S2986` | `computation` | `proved` | `normal` | Computational verification of codimension-2 hull punctures, anchor difference formula, and greedy binary gap |
