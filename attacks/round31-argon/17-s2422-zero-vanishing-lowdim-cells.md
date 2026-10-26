# Round 31 (Branch `argon`) — Agent 17: Unconditional Relative-Phase Degree-$3(|T|-1)$ Zero-Vanishing, Elimination of the $\mu_0 = 6$ Barrier, and Low-Dimension Cell Counting at Fixed $k \in \{3, 4, 5, 7\}$

**Agent:** 17 (Wave 2, ID Block `S2620`–`S2639`)  
**Date:** 2026-10-22  
**Status:** Complete — 6 unconditional theorems (`S2620`–`S2625`) proved and written to `attacks/round31-argon/cards-17/`.

---

## 0. Executive Summary

This report resolves the three core questions of Agent 17 (`00-brief.md`, Wave 2) for fixed $k \in \{3, 4, 5, 7\}$:

1. **Unconditional Relative-Phase Degree-$3(|T|-1)$ Law for $\mathbf{1}_{g_T^H(x) \ne 0}$ and $\mathbf{1}_{g_T^{\mathrm{deep}}(x) \notin \varpi^{-e_{\mathrm{sh}}} R}$ with Zero Valuation or `S2107` Hypotheses (`S2620`, §1):**
   - For **any** non-empty affine flat $A \subseteq \mathbb{F}_2^n$ of dimension $d = \dim A$, **any** finite set $T$ of size $|T| = m \ge 1$ of Clifford phases $\tau_l : A \to \mu_4$, and **arbitrary complex coefficients** $(c_l)_{l \in T} \in \mathbb{C}^T$ (requiring **zero** $\varpi$-adic valuation bounds, **zero** Smith normal form bounds `S0420`/`S0425`, and **zero** single-flat or cell-closure hypotheses `S2107`/`S2262`), let $g_T(x) := \sum_{l \in T} c_l \tau_l(x)$ on $A$ and $\rho_T := \dim_{\mathbb{C}} \operatorname{span}\{\tau_l|_A : l \in T\} \le m$.
   - Factoring out a single reference phase $\tau_{l_0}(x) \in \mu_4$ from a spanning basis $I(T) \subseteq T$ ($|I(T)| = \rho_T$) expresses $\overline{\tau_{l_0}(x)} g_T(x) = \hat{c}_{l_0} + \sum_{j \in I(T) \setminus \{l_0\}} \hat{c}_j \big(\overline{\tau_{l_0}(x)}\tau_j(x)\big)$ as a function of only **$\rho_T - 1 \le m - 1$** relative Clifford phases $\overline{\tau_{l_0}}\tau_j = \omega_{l_0,j} i^{\lambda_{l_0,j}(u)} (-1)^{q_{l_0,j}(u)}$.
   - Consequently, for **every $\mu_4$-invariant subset $\mathcal{S} \subseteq \mathbb{C}$** ($\mu_4 \cdot \mathcal{S} = \mathcal{S}$; in particular $\mathcal{S} = \mathbb{C} \setminus \{0\}$, $\mathcal{S} = \{0\}$, and $\mathcal{S} = \mathbb{C} \setminus \varpi^{-e} R$ for any $e \in \mathbb{Z}$), the exact Boolean indicator $P_{T, \mathcal{S}}(x) := \mathbf{1}_{g_T(x) \in \mathcal{S}}$ is an $\mathbb{F}_2$-polynomial on $A$ of degree at most
     $$\deg_{\mathbb{F}_2}(P_{T, \mathcal{S}}) \le 2(\rho_T - 1) + r_{\lambda,\mathrm{rel}}(T) \le 3(\rho_T - 1) \le 3(|T| - 1) < 3|T|$$
     (and $\le 2(\rho_T - 1) \le 2(|T| - 1)$ whenever the restricted phases are real up to a common $\mu_4$-unit).
   - This **completely eliminates the $\mu_0 = 6$ ceiling** (`S2261`–`S2262`) from `S2421`–`S2423` and improves every polynomial degree bound by $-3$.

2. **Exact Outside-Layer Zero-Vanishing on the Full High Web $H$ and Generalized Active-Cell Kraft Sum Rule (`S2621`, `S2622`, §§2–3):**
   - Working directly on the full high web $H = \{l \in [M] : \dim A_l > T_*\}$ without splitting off $H_{\mathrm{sh}}$ (`e_{\mathrm{sh}} = 0$ with $t_L = 0$ outside $U_{\le T_*}$), every punctured cell $C_T^H \setminus U_{\le T_*}$ satisfies the **exact zero equation outside $\Lambda_k$** and **exact unit equation inside $\Lambda_k$**:
     $$g_T^H(x) = \sum_{l \in T} c_l \tau_l(x) = 0 \quad \forall x \in (C_T^H \setminus U_{\le T_*}) \setminus \Lambda_k, \qquad g_T^H(x) = 1 \quad \forall x \in (C_T^H \setminus U_{\le T_*}) \cap \Lambda_k.$$
   - Therefore, on $A_T$, the polynomial $P_T^{\ne 0}(x) := \mathbf{1}_{g_T^H(x) \ne 0}$ ($\deg_{\mathbb{F}_2}(P_T^{\ne 0}) \le 3(|T|-1)$) agrees **identically** with $\mathbf{1}_{\Lambda_k}(x)$ on $C_T^H \setminus U_{\le T_*}$ and is supported inside $(A_T \cap \Lambda_k) \cup (A_T \cap U_{\le T_*}) \cup U_T^H$.
   - Whenever $g_T^H \not\equiv 0$ on $A_T$ (in particular, whenever $(C_T^H \setminus U_{\le T_*}) \cap \Lambda_k \ne \emptyset$), Reed–Muller minimum distance on $A_T \cong \mathbb{F}_2^d$ combined with the RREF pivot bound $|A_T \cap \Lambda_k| \le D_k(d)$ (`S2420`) yields the **Fundamental Active-Cell Reed–Muller Inequality**:
     $$2^{d - 3(|T|-1)} \le |\operatorname{supp}(P_T^{\ne 0})| \le D_k(d) + |A_T \cap U_{\le T_*}| + |U_T^H|.$$
   - This immediately implies:
     - **Generalized Active-Cell Kraft Covering Law (`S2622(1)`):** For every flat-closed $T \subseteq H$ ($|T| = m \ge 1$) with $g_T^H \not\equiv 0$ on $A_T$ and $d = \dim A_T \ge T_* + 3(m-1) + \lceil \log_2(4|L|) \rceil$ ($2^{d - 3(m-1) - 2} > D_k(d)$), the high boundary $U_T^H = \bigcup_{l \in H \setminus T} (A_T \cap A_l)$ covers at least $\frac{1}{2} 2^{d - 3(m-1)}$ points of $A_T$, forcing $\sum_{l \in H \setminus T} 2^{-\mathrm{codim}_{A_T}(A_T \cap A_l)} > 2^{-3(m-1)-1}$ and guaranteeing a partner $l \in H \setminus T$ with $1 \le \mathrm{codim}_{A_T}(A_T \cap A_l) \le 3(m-1) + \lceil \log_2(|H \setminus T|) \rceil + 1$.
     - **Unconditional Downward Induction for Arbitrary $\mu_0 \ge 1$ (`S2622(2)`):** With $d_{\mathrm{cut}}(\mu_0 + 1) := T_*$ and $d_{\mathrm{cut}}(m) := d_{\mathrm{cut}}(m+1) + 3(m-1) + \lceil \log_2 M \rceil + 2$, any flat-closed $T \subseteq H$ ($1 \le |T| \le \mu_0$) whose proper flat-closed supersets $T' \supsetneq T$ meeting $A_T \setminus U_{\le T_*}$ have $\dim A_{T'} \le d_{\mathrm{cut}}(|T|+1)$ satisfies $\dim A_T > d_{\mathrm{cut}}(|T|) \implies g_T^H \equiv 0$ on $A_T$ and $(C_T^H \setminus U_{\le T_*}) \cap \Lambda_k = \emptyset$.
     - **Zero-Sum Phantom Cluster Cancellation (`S2622(3)`):** Whenever $g_{T'}^H \equiv 0$ on $A_{T'}$, the pieces $\{c_l \tau_l\}_{l \in T'}$ sum to zero at **100% of the points of $A_{T'}$** ($\rho_{T'} \le |T'|-1$), so $t_H(x) = \sum_{l \in H \setminus T'} c_l \tau_l(x) \mathbf{1}_{A_l}(x)$ for all $x \in A_{T'}$.

3. **Direct RREF Cell Cover, Valuation-Free Full-Web Möbius Pruning, and Pair-Eliminated General-$\mu_0$ Slicing Starting at Multiplicity $3$ (`S2623`, `S2624`, `S2625`, §§4–5):**
   - **Direct Low-Dimension Cell Cover & Valuation-Free Möbius Pruning (`S2623`):** Replacing $B_T$ in `S2423` with $\widetilde{B}_T := P_T^{\ne 0}$ on layer-active cells $T \in \mathcal{A}_{\mathrm{act}}(H_{> T_0}, \mu_0)$ and $\widetilde{B}_T := 0$ on layer-empty cells lowers the global pruning threshold to $T_0 = 3(\mu_0 - 1) + k + a_N$, requires **zero 2-adic valuation theory** (holding over $\mathbb{C}$), and makes the pairwise Möbius polynomial $\widetilde{\Psi}_{\{l_1, l_2\}}$ **vanish identically** on $A_{l_1} \cap A_{l_2}$ for every coherent pair with $c_{l_1}\tau_{l_1} + c_{l_2}\tau_{l_2} \equiv 0$ on $A_{l_1} \cap A_{l_2}$.
   - **Pair-Eliminated General-$\mu_0$ 2-Adic Slicing Starting at $|S| = 3$ (`S2624`):** Applying Agent 03's spanning-tree pair-web exchange (`S2343`) before the truncated Möbius expansion (`S2424`/`S2580`) eliminates **all 1-cells and all 2-cells** onto the original high flats $\{A_l\}_{l \in H_{\mathrm{deep}}}$ at zero flat blowup. The residual deep web $r_{\mathrm{deep}}(x) = \sum_{l \in H_{\ge e_{\mathrm{sh}}+3}} \hat{c}_l \tau_l(x) \mathbf{1}_{A_l}(x)$ vanishes identically on all cells of multiplicity $\le 2$, so its Möbius expansion starts at **$|S| = 3$** and shell-free `S0052` eliminates both the $\binom{|H_{\mathrm{deep}}|}{2}$ quadratic term and the $D_{k-1}(n)$ term from `S2405`, `S2424`, and `S2580` for all $\mu_0 \ge 2$:
     $$\binom{n}{k} \le \Big(|L| + \big|\mathcal{F}_{\mathrm{lo}}^{\max}(H_{\ge e_{\mathrm{sh}}+3}, [3, \mu_0], T_*(\mu_0))\big|\Big) D_k\big(T_*(\mu_0)\big) + h_{E_{\mathrm{ov}}}(k).$$
   - **Low-Dimension Cell Counting at Fixed $k \in \{3, 4, 5, 7\}$ (`S2625`):** Combining active-2-cell component disjointness (`S2342`, `S2403`), full-flat Reed–Muller integrality extension on $A_{123}$ (`S2421`), and spanning-tree codimension drop (`S2345`) restricts $\mathcal{F}_{\mathrm{lo}}^{\max}(H_{\ge 3}, [3, \mu_0], T_*(\mu_0))$ to inter-component tuples with high codimension drop $\sum_{e \in E(\mathcal{T})} \mathrm{codim}_{A_u}(A_u \cap A_v) \ge \dim A_{l_1} - T_*(\mu_0) \gg \Delta_{\mathrm{Kraft}}$.

---

## 1. Unconditional Relative-Phase Degree-$3(|T|-1)$ Theorem on Affine Flats {#sec-1}

We begin by proving that for **any** linear combination $g_T(x) = \sum_{l \in T} c_l \tau_l(x)$ of Clifford phases on an affine flat $A \subseteq \mathbb{F}_2^n$ with **arbitrary complex coefficients** $c_l \in \mathbb{C}$, the exact Boolean indicator of $g_T(x) \ne 0$ (and of $g_T(x) \notin \varpi^{-e} R$, or any $\mu_4$-invariant predicate) has $\mathbb{F}_2$-polynomial degree at most $2(\rho_T - 1) + r_{\lambda,\mathrm{rel}}(T) \le 3(\rho_T - 1) \le 3(|T| - 1)$ on $A$, with **zero** use of `S0420`, `S0425`, `S2107`, or `S2262`.

### Theorem 1.1 (`S2620`: Unconditional Relative-Phase Degree-$3(|T|-1)$ Theorem for Zero-Locus and Valuation-Locus Indicators) {#thm-11}

Let $A = x_0 + U \subseteq \mathbb{F}_2^n$ be any non-empty affine flat of dimension $d = \dim_{\mathbb{F}_2} U \ge 0$, let $T$ be a non-empty finite index set of size $|T| = m \ge 1$, let $\{\tau_l\}_{l \in T}$ be Clifford phases on $A$ ($\tau_l : A \to \mu_4 = \{\pm 1, \pm i\}$), and let $(c_l)_{l \in T} \in \mathbb{C}^T$ be **arbitrary complex coefficients**. Define $g_T : A \to \mathbb{C}$ by
$$g_T(x) := \sum_{l \in T} c_l \tau_l(x) \qquad (x \in A).$$
Let $\rho_T := \dim_{\mathbb{C}} \operatorname{span}\{\tau_l|_A : l \in T\} \in [1, m]$, choose a basis subset $I(T) \subseteq T$ of size $|I(T)| = \rho_T$ and a reference index $l_0 \in I(T)$, and write each of the $\rho_T - 1$ relative Clifford phases on $A = x_0 + U$ in Dehaene–De Moor form:
$$\tau_{l_0, j}(x_0 + u) := \overline{\tau_{l_0}(x_0 + u)}\,\tau_j(x_0 + u) = \omega_{l_0, j} i^{\lambda_{l_0, j}(u)} (-1)^{q_{l_0, j}(u)} \qquad \big(j \in I(T) \setminus \{l_0\}\big),$$
where $\omega_{l_0, j} \in \mu_4$, $\lambda_{l_0, j} : U \to \mathbb{F}_2$ is linear ($\deg_{\mathbb{F}_2} \lambda_{l_0, j} \le 1$), and $q_{l_0, j} : U \to \mathbb{F}_2$ is quadratic ($\deg_{\mathbb{F}_2} q_{l_0, j} \le 2$). Set
$$r_{\lambda, \mathrm{rel}}(T) := \dim_{\mathbb{F}_2} \operatorname{span}\big\{\lambda_{l_0, j} : j \in I(T) \setminus \{l_0\}\big\} \le \min(\rho_T - 1, d).$$
Then:
1. **(Degree $\le 3(|T|-1)$ for All $\mu_4$-Invariant Predicates):** For **every** subset $\mathcal{S} \subseteq \mathbb{C}$ that is invariant under multiplication by $\mu_4$ ($\mu_4 \cdot \mathcal{S} = \mathcal{S}$; in particular, $\mathcal{S} = \mathbb{C} \setminus \{0\}$, $\mathcal{S} = \{0\}$, $\mathcal{S} = \{z \in \mathbb{C} : |z| = r\}$, or $\mathcal{S} = \mathbb{C} \setminus \varpi^{-e} R$ for any $e \in \mathbb{Z}$ when $c_l \in \mathbb{Q}(i)$), the exact Boolean indicator $P_{T, \mathcal{S}} : A \to \mathbb{F}_2$ defined by
   $$P_{T, \mathcal{S}}(x) = 1 \iff g_T(x) \in \mathcal{S}$$
   is an $\mathbb{F}_2$-polynomial on $A$ of degree
   $$\deg_{\mathbb{F}_2}(P_{T, \mathcal{S}}) \le 2(\rho_T - 1) + r_{\lambda, \mathrm{rel}}(T) \le 3(\rho_T - 1) \le 3(|T| - 1) < 3|T|$$
   (and $\deg_{\mathbb{F}_2}(P_{T, \mathcal{S}}) \le 2(\rho_T - 1) \le 2(|T| - 1)$ whenever $r_{\lambda, \mathrm{rel}}(T) = 0$, i.e., when $\{\tau_l|_A\}_{l \in T}$ are real up to a common $\mu_4$-valued phase). In particular, for $|T| = 1$, $\deg_{\mathbb{F}_2}(P_{\{l_0\}, \mathcal{S}}) = 0$ ($P_{\{l_0\}, \mathcal{S}}$ is constant on $A$).
2. **(Degree $\le 3|T|$ for Arbitrary Complex Predicates):** For **every** subset $\mathcal{S} \subseteq \mathbb{C}$ (without assuming $\mu_4$-invariance, e.g., $\mathcal{S} = \{1\}$), the indicator $P_{T, \mathcal{S}} : A \to \mathbb{F}_2$ is an $\mathbb{F}_2$-polynomial on $A$ of degree
   $$\deg_{\mathbb{F}_2}(P_{T, \mathcal{S}}) \le 2\rho_T + r_\lambda(T) \le 3\rho_T \le 3|T|,$$
   where $r_\lambda(T) := \dim_{\mathbb{F}_2} \operatorname{span}\{\lambda_j : j \in I(T)\} \le \min(\rho_T, d)$.
3. **(Unconditional Reed–Muller Minimum Distance Lower Bound):** Under (1), if $P_{T, \mathcal{S}} \not\equiv 0$ on $A$ (i.e., $g_T(x_*) \in \mathcal{S}$ for at least one $x_* \in A$), then
   $$\big|\{x \in A : g_T(x) \in \mathcal{S}\}\big| = \big|\operatorname{supp}(P_{T, \mathcal{S}})\big| \ge 2^{d - \deg_{\mathbb{F}_2}(P_{T, \mathcal{S}})} \ge 2^{d - (2(\rho_T - 1) + r_{\lambda, \mathrm{rel}}(T))} \ge 2^{d - 3(|T| - 1)}.$$

*Proof.*
(1) Since $\{\tau_j|_A : j \in I(T)\}$ spans $\operatorname{span}_{\mathbb{C}}\{\tau_l|_A : l \in T\}$, there exist unique complex numbers $(\hat{c}_j)_{j \in I(T)} \in \mathbb{C}^{I(T)}$ such that $g_T(x) = \sum_{j \in I(T)} \hat{c}_j \tau_j(x)$ for all $x \in A$. Since $\tau_{l_0}(x) \in \mu_4$ at every $x \in A$ and $\mu_4 \cdot \mathcal{S} = \mathcal{S}$, we have for every $x = x_0 + u \in A$ ($u \in U$):
$$g_T(x_0 + u) \in \mathcal{S} \iff \overline{\tau_{l_0}(x_0 + u)}\, g_T(x_0 + u) = \hat{c}_{l_0} + \sum_{j \in I(T) \setminus \{l_0\}} \hat{c}_j \omega_{l_0, j} i^{\lambda_{l_0, j}(u)} (-1)^{q_{l_0, j}(u)} \in \mathcal{S}.$$
Choose a basis $\ell_1, \dots, \ell_r : U \to \mathbb{F}_2$ ($r := r_{\lambda, \mathrm{rel}}(T) \le \rho_T - 1$) of $\operatorname{span}_{\mathbb{F}_2}\{\lambda_{l_0, j} : j \in I(T) \setminus \{l_0\}\}$, so each $\lambda_{l_0, j}(u)$ is a deterministic $\mathbb{F}_2$-linear function of $(\ell_1(u), \dots, \ell_r(u)) \in \mathbb{F}_2^r$. For each bit assignment $(\alpha, \beta) \in \mathbb{F}_2^r \times \mathbb{F}_2^{I(T) \setminus \{l_0\}}$, define the relative phase atom
$$Q_T^{\mathrm{rel}}(\alpha, \beta) := \big\{x_0 + u \in A : \ell_s(u) = \alpha_s \ (\forall s \in [r]),\ q_{l_0, j}(u) = \beta_j \ (\forall j \in I(T) \setminus \{l_0\})\big\}.$$
Its exact $\mathbb{F}_2$-indicator polynomial on $A = x_0 + U$ is
$$\mathbf{1}_{Q_T^{\mathrm{rel}}(\alpha, \beta)}(x_0 + u) = \prod_{s=1}^r \big(1 + \ell_s(u) + \alpha_s\big) \prod_{j \in I(T) \setminus \{l_0\}} \big(1 + q_{l_0, j}(u) + \beta_j\big) \pmod 2,$$
which is a product of $r$ affine factors of degree $\le 1$ and $\rho_T - 1$ quadratic factors of degree $\le 2$, hence has $\mathbb{F}_2$-polynomial degree at most $r + 2(\rho_T - 1) = 2(\rho_T - 1) + r_{\lambda, \mathrm{rel}}(T) \le 3(\rho_T - 1) \le 3(|T| - 1)$.
Because the atoms $\{Q_T^{\mathrm{rel}}(\alpha, \beta)\}_{(\alpha, \beta)}$ form a disjoint partition of $A$ and $\overline{\tau_{l_0}(x)} g_T(x)$ takes a constant value $\Theta_T^{\mathrm{rel}}(\alpha, \beta) \in \mathbb{C}$ on each atom $Q_T^{\mathrm{rel}}(\alpha, \beta)$, we have
$$P_{T, \mathcal{S}}(x) = \sum_{\substack{(\alpha, \beta) \in \mathbb{F}_2^r \times \mathbb{F}_2^{I(T) \setminus \{l_0\}} \\ \Theta_T^{\mathrm{rel}}(\alpha, \beta) \in \mathcal{S}}} \mathbf{1}_{Q_T^{\mathrm{rel}}(\alpha, \beta)}(x) \pmod 2 \qquad \forall x \in A,$$
proving $\deg_{\mathbb{F}_2}(P_{T, \mathcal{S}}) \le 2(\rho_T - 1) + r_{\lambda, \mathrm{rel}}(T) \le 3(\rho_T - 1) \le 3(|T| - 1)$.

(2) Retaining all $\rho_T$ phases $\{\tau_j(x_0 + u) = \omega_j i^{\lambda_j(u)} (-1)^{q_j(u)}\}_{j \in I(T)}$ without factoring out $\tau_{l_0}$ partitions $A$ into atoms $Q_T(\alpha, \beta)$ ($\alpha \in \mathbb{F}_2^{r_\lambda(T)}$, $\beta \in \mathbb{F}_2^{I(T)}$) of degree $\le 2\rho_T + r_\lambda(T) \le 3\rho_T \le 3|T|$ on which $g_T(x)$ is constant.

(3) Immediate from (1) and the Reed–Muller minimum distance theorem on $A \cong \mathbb{F}_2^d$: any non-zero polynomial of degree $D \le d$ on $\mathbb{F}_2^d$ has support size at least $2^{d - D}$ (and for $D > d$, $2^{d - D} < 1 \le |\operatorname{supp}(P_{T, \mathcal{S}})|$). $\blacksquare$

---

## 2. Exact Outside-Layer Zero-Vanishing on the Full High Web $H$ and the Fundamental Active-Cell Inequality {#sec-2}

We now apply Theorem 1.1 (`S2620`) directly to the full high web $H = \{l \in [M] : \dim A_l > T_*\}$ (with no split into $H_{\mathrm{sh}}$ and $H_{\mathrm{deep}}$), verifying Task 1 and Task 2 of the brief.

### Theorem 2.1 (`S2621`: Exact Outside-Layer Zero-Vanishing and Fundamental Active-Cell Reed–Muller Inequality) {#thm-21}

Let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ on $\mathbb{F}_2^n$ with **arbitrary non-zero complex coefficients** $c_l \in \mathbb{C} \setminus \{0\}$. Fix any dimension threshold $T_* \ge 0$, and define
$$L := \{l \in [M] : \dim A_l \le T_*\}, \qquad H := \{l \in [M] : \dim A_l > T_*\}, \qquad U_{\le T_*} := \bigcup_{l \in L} A_l.$$
For any non-empty subset $T \subseteq H$ with $A_T = \bigcap_{l \in T} A_l \ne \emptyset$ of dimension $d = \dim A_T$, let $U_T^H := \bigcup_{l \in H \setminus T} (A_T \cap A_l)$, $C_T^H := A_T \setminus U_T^H$, and $g_T^H(x) := \sum_{l \in T} c_l \tau_l(x)$ on $A_T$. Then:
1. **(Exact Outside-Layer Zero Equation and In-Layer Unit Equation on $C_T^H \setminus U_{\le T_*}$):**
   At every point $x \in C_T^H \setminus U_{\le T_*} = A_T \setminus ((A_T \cap U_{\le T_*}) \cup U_T^H)$, the active set of pieces in $[M]$ is **exactly $T$**, so
   $$g_T^H(x) = \sum_{l \in T} c_l \tau_l(x) = \mathbf{1}_{\Lambda_k}(x) = \begin{cases} 0 & \text{for all } x \in (C_T^H \setminus U_{\le T_*}) \setminus \Lambda_k, \\ 1 & \text{for all } x \in (C_T^H \setminus U_{\le T_*}) \cap \Lambda_k. \end{cases}$$
   Consequently, the exact non-zero indicator polynomial $P_T^{\ne 0}(x) := \mathbf{1}_{g_T^H(x) \ne 0}$ on $A_T$ has $\mathbb{F}_2$-degree $\deg_{\mathbb{F}_2}(P_T^{\ne 0}) \le 2(\rho_T - 1) + r_{\lambda,\mathrm{rel}}(T) \le 3(|T| - 1)$ by Theorem 1.1(1) (`S2620`), satisfies
   $$P_T^{\ne 0}(x) = \mathbf{1}_{\Lambda_k}(x) \qquad \forall x \in C_T^H \setminus U_{\le T_*},$$
   and has support contained in
   $$\operatorname{supp}(P_T^{\ne 0}) \subseteq (A_T \cap \Lambda_k) \cup (A_T \cap U_{\le T_*}) \cup U_T^H.$$
2. **(Fundamental Active-Cell Reed–Muller Inequality):**
   If $g_T^H \not\equiv 0$ on $A_T$ (which holds in particular whenever $(C_T^H \setminus U_{\le T_*}) \cap \Lambda_k \ne \emptyset$), then $P_T^{\ne 0} \not\equiv 0$ on $A_T$, so by Theorem 1.1(3) (`S2620`) and the Universal RREF Pivot Bound (`S2420`):
   $$2^{d - 3(|T| - 1)} \le 2^{d - (2(\rho_T - 1) + r_{\lambda,\mathrm{rel}}(T))} \le \big|\operatorname{supp}(P_T^{\ne 0})\big| \le D_k(d) + |A_T \cap U_{\le T_*}| + |U_T^H|.$$
   Conversely, whenever
   $$D_k(d) + |A_T \cap U_{\le T_*}| + |U_T^H| < 2^{d - (2(\rho_T - 1) + r_{\lambda,\mathrm{rel}}(T))} \qquad \big(\text{in particular, if } < 2^{d - 3(|T| - 1)}\big),$$
   we have $P_T^{\ne 0} \equiv 0$ on $A_T$, so $g_T^H(x) = 0$ identically for **all** $x \in A_T$ and $(C_T^H \setminus U_{\le T_*}) \cap \Lambda_k = \emptyset$.
3. **(Full-Web Private 1-Cell Outside-Layer Emptiness and Unit Pinning):**
   For every singleton $T = \{l\}$ ($l \in H$, $|T| = 1$), $g_{\{l\}}^H(x) = c_l \tau_l(x)$ is nowhere zero on $A_l$ ($P_{\{l\}}^{\ne 0} \equiv 1$, $\deg_{\mathbb{F}_2} P_{\{l\}}^{\ne 0} = 0$). Hence:
   - The outside-layer private 1-cell is **globally empty** for **every** $l \in H$ (both shallow and deep):
     $$(C_{\{l\}}^H \setminus U_{\le T_*}) \setminus \Lambda_k = \emptyset, \qquad \text{so} \qquad (A_l \setminus \Lambda_k) \setminus U_{\le T_*} \subseteq \bigcup_{l' \in H \setminus \{l\}} (A_l \cap A_{l'}).$$
   - If $(C_{\{l\}}^H \setminus U_{\le T_*}) \cap \Lambda_k \ne \emptyset$, then $c_l \in \mu_4$ ($v_\varpi(c_l) = 0$), $\tau_l(x) = \bar{c}_l$ is constant on $C_{\{l\}}^H \setminus U_{\le T_*}$, and $C_{\{l\}}^H \setminus U_{\le T_*} \subseteq A_l \cap \Lambda_k$ has cardinality at most $D_k(\dim A_l)$. If $c_l \notin \mu_4$, then $C_{\{l\}}^H \setminus U_{\le T_*} = \emptyset$ globally on $\mathbb{F}_2^n$.

*Proof.*
(1) For every $x \in C_T^H \setminus U_{\le T_*}$, $x \notin A_l$ for all $l \in L$ (since $x \notin U_{\le T_*}$) and $x \notin A_l$ for all $l \in H \setminus T$ (since $x \in C_T^H = A_T \setminus U_T^H$), while $x \in A_l$ for all $l \in T$. Thus $\mathbf{1}_{\Lambda_k}(x) = \sum_{l=1}^M c_l \tau_l(x) \mathbf{1}_{A_l}(x) = \sum_{l \in T} c_l \tau_l(x) = g_T^H(x)$. Since $0 \ne 1$, $g_T^H(x) \ne 0 \iff \mathbf{1}_{\Lambda_k}(x) = 1$ on $C_T^H \setminus U_{\le T_*}$, so $P_T^{\ne 0}(x) = \mathbf{1}_{\Lambda_k}(x)$ on $C_T^H \setminus U_{\le T_*}$ and $P_T^{\ne 0}(x) = 0$ on $(C_T^H \setminus U_{\le T_*}) \setminus \Lambda_k = A_T \setminus ((A_T \cap \Lambda_k) \cup (A_T \cap U_{\le T_*}) \cup U_T^H)$. Applying Theorem 1.1(1) (`S2620`) with $\mathcal{S} = \mathbb{C} \setminus \{0\}$ (which satisfies $\mu_4 \cdot \mathcal{S} = \mathcal{S}$) gives $\deg_{\mathbb{F}_2}(P_T^{\ne 0}) \le 2(\rho_T - 1) + r_{\lambda,\mathrm{rel}}(T) \le 3(|T|-1)$.

(2) If $g_T^H \not\equiv 0$ on $A_T$ (which holds if $(C_T^H \setminus U_{\le T_*}) \cap \Lambda_k \ne \emptyset$, since $g_T^H = 1$ there), then $P_T^{\ne 0} \not\equiv 0$ on $A_T$. Theorem 1.1(3) (`S2620`) gives $|\operatorname{supp}(P_T^{\ne 0})| \ge 2^{d - (2(\rho_T - 1) + r_{\lambda,\mathrm{rel}}(T))} \ge 2^{d - 3(|T|-1)}$, while by (1) and `S2420(1)` ($|A_T \cap \Lambda_k| \le D_k(d)$), $|\operatorname{supp}(P_T^{\ne 0})| \le D_k(d) + |A_T \cap U_{\le T_*}| + |U_T^H|$.

(3) For $T = \{l\}$ with $c_l \ne 0$, $|c_l \tau_l(x)| = |c_l| > 0$ for all $x \in A_l$, so $g_{\{l\}}^H(x) \ne 0$ everywhere on $A_l$. By (1), $g_{\{l\}}^H(x) = 0$ on $(C_{\{l\}}^H \setminus U_{\le T_*}) \setminus \Lambda_k$, which must therefore be empty. At any $x \in (C_{\{l\}}^H \setminus U_{\le T_*}) \cap \Lambda_k$, $c_l \tau_l(x) = 1 \implies c_l = \overline{\tau_l(x)} \in \mu_4$. $\blacksquare$

---

## 3. Generalized Active-Cell Kraft Sum Rule, Unconditional Downward Induction for Arbitrary $\mu_0$, and Phantom Cluster Cancellation {#sec-3}

We now trace the downward induction on $m = |T|$ and the generalized Kraft covering law for arbitrary multiplicity $\mu_0 \ge 1$ (Task 3(a)), without any $\mu_0 = 6$ ceiling.

### Theorem 3.1 (`S2622`: Generalized Active-Cell Kraft Sum Rule, Unconditional Arbitrary-$\mu_0$ Downward Induction, and Zero-Sum Phantom Cluster Cancellation) {#thm-31}

In the setting of Theorem 2.1 (`S2621`):
1. **(Generalized Active-Cell Kraft Covering Law for Arbitrary $m = |T| \ge 1$):**
   Let $T \subseteq H$ be any flat-closed subset ($T = \overline{T}^H := \{l \in H : A_l \supseteq A_T\}$) of size $|T| = m \ge 1$ such that $g_T^H \not\equiv 0$ on $A_T$ (in particular, any $T$ with $(C_T^H \setminus U_{\le T_*}) \cap \Lambda_k \ne \emptyset$). If $d = \dim A_T \ge T_* + 3(m-1) + \lceil \log_2(4|L|) \rceil$ and $2^{d - 3(m-1) - 2} > D_k(d)$, then every subflat $A_T \cap A_l$ ($l \in H \setminus T$) is a proper subflat of $A_T$ ($\mathrm{codim}_{A_T}(A_T \cap A_l) \ge 1$), and the high boundary $U_T^H = \bigcup_{l \in H \setminus T} (A_T \cap A_l)$ satisfies
   $$|U_T^H| > \frac{1}{2} 2^{d - 3(m-1)}, \qquad \sum_{l \in H \setminus T} 2^{-\mathrm{codim}_{A_T}(A_T \cap A_l)} > 2^{-3(m-1) - 1}.$$
   Consequently, there exists at least one partner $l \in H \setminus T$ whose proper flat-closed superset $T'_l := \overline{T \cup \{l\}}^H \supsetneq T$ ($|T'_l| \ge m + 1$, $A_{T'_l} = A_T \cap A_l$) has relative codimension in $A_T$ bounded by
   $$1 \le \mathrm{codim}_{A_T}(A_{T'_l}) \le 3(m-1) + \lceil \log_2(|H \setminus T|) \rceil + 1 \le 3m + \lceil \log_2 M \rceil - 2.$$
2. **(Unconditional Downward Induction Without Any $\mu_0 \le 6$ Barrier):**
   Fix **any** integer $\mu_0 \ge 1$ and define recursively from $m = \mu_0 + 1$ down to $m = 1$:
   $$d_{\mathrm{cut}}(\mu_0 + 1) := T_*, \qquad d_{\mathrm{cut}}(m) := d_{\mathrm{cut}}(m+1) + 3(m-1) + \lceil \log_2 M \rceil + 2 \quad (1 \le m \le \mu_0),$$
   so that explicitly
   $$d_{\mathrm{cut}}(m) = T_* + \frac{3}{2}(\mu_0 - m)(\mu_0 + m - 1) + (\mu_0 - m + 1)\big(\lceil \log_2 M \rceil + 2\big).$$
   Assume $2^{T_* - 2} > D_k(d_{\mathrm{cut}}(1) + 1)$ (which holds for all large $n$ whenever $T_* \ge a_N = \lceil \log_2 \binom{n}{k} \rceil$ and $\mu_0 = O(1)$). Then for every flat-closed subset $T \subseteq H$ ($1 \le |T| \le \mu_0$) whose proper flat-closed supersets $T' \supsetneq T$ meeting $A_T \setminus U_{\le T_*}$ satisfy $\dim A_{T'} \le d_{\mathrm{cut}}(|T|+1)$:
   $$\dim A_T > d_{\mathrm{cut}}(|T|) \implies g_T^H(x) = \sum_{l \in T} c_l \tau_l(x) = 0 \ \forall x \in A_T \quad \text{and} \quad (C_T^H \setminus U_{\le T_*}) \cap \Lambda_k = \emptyset.$$
   In particular, for $|T| = \mu_0$, $U_T^H = A_T \cap \operatorname{Ov}_{\mu_0+1}(H)$, so whenever $|(A_T \cap \operatorname{Ov}_{\mu_0+1}(H)) \setminus U_{\le T_*}| \le (M - |L|) 2^{T_*}$, every flat-closed $T \subseteq H$ with $|T| = \mu_0$ and $\dim A_T > d_{\mathrm{cut}}(\mu_0)$ satisfies $g_T^H \equiv 0$ on $A_T$ and $(C_T^H \setminus U_{\le T_*}) \cap \Lambda_k = \emptyset$.
3. **(Zero-Sum Phantom Cluster Cancellation on $A_{T'}$):**
   Whenever a subset $T' \subseteq H$ satisfies $g_{T'}^H(x) = \sum_{l \in T'} c_l \tau_l(x) = 0$ identically for all $x \in A_{T'}$ ($A_{T'} \ne \emptyset$), the restricted phases $\{\tau_l|_{A_{T'}}\}_{l \in T'}$ are $\mathbb{C}$-linearly dependent on $A_{T'}$ ($\rho_{T'} \le |T'| - 1$, so $|T'| \ge 2$; and if $c_l \in \mathbb{Q}(i)$, the top-valuation subset $T'_{\max}$ has even size $|T'_{\max}| \equiv 0 \pmod 2$), and at **every** point $x \in A_{T'}$ (regardless of which other flats in $H \setminus T'$ or $L$ contain $x$), the pieces of $T'$ cancel identically:
   $$t_H(x) = \sum_{l \in H} c_l \tau_l(x) \mathbf{1}_{A_l}(x) = \sum_{l \in H \setminus T'} c_l \tau_l(x) \mathbf{1}_{A_l}(x) \qquad \forall x \in A_{T'}.$$

*Proof.*
(1) Since $T = \overline{T}^H$ is flat-closed in $H$, no $l \in H \setminus T$ satisfies $A_l \supseteq A_T$, so $\dim(A_T \cap A_l) \le d - 1$ ($\mathrm{codim}_{A_T}(A_T \cap A_l) \ge 1$). Under $d \ge T_* + 3(m-1) + \lceil \log_2(4|L|) \rceil$ and $2^{d - 3(m-1) - 2} > D_k(d)$, we have $D_k(d) < \frac{1}{4} 2^{d - 3(m-1)}$ and $|A_T \cap U_{\le T_*}| \le |L| 2^{T_*} \le \frac{1}{4} 2^{d - 3(m-1)}$. Subtracting both from Theorem 2.1(2) (`S2621`) gives
$$|U_T^H| \ge 2^{d - 3(m-1)} - D_k(d) - |A_T \cap U_{\le T_*}| > \frac{1}{2} 2^{d - 3(m-1)}.$$
Since $|U_T^H| \le \sum_{l \in H \setminus T} |A_T \cap A_l| = 2^d \sum_{l \in H \setminus T} 2^{-\mathrm{codim}_{A_T}(A_T \cap A_l)}$, dividing by $2^d$ yields the Kraft sum rule, and averaging over the $|H \setminus T|$ terms gives $\max_{l \in H \setminus T} 2^{-\mathrm{codim}_{A_T}(A_T \cap A_l)} > \frac{1}{|H \setminus T|} 2^{-3(m-1)-1}$, proving the codimension bound.

(2) Let $|T| = m \in [1, \mu_0]$ and suppose $d = \dim A_T \ge d_{\mathrm{cut}}(m) + 1 = d_{\mathrm{cut}}(m+1) + 3(m-1) + \lceil \log_2 M \rceil + 3$. Since $d - 3(m-1) - 2 \ge d_{\mathrm{cut}}(m+1) + \lceil \log_2 M \rceil + 1 > T_* - 2$, monotonicity of $2^d / D_k(d)$ for $d \ge 2k$ gives $D_k(d) < 2^{d - 3(m-1) - 2} = \frac{1}{4} 2^{d - 3(m-1)}$. Meanwhile, each $l \in H \setminus T$ with $(A_T \cap A_l) \setminus U_{\le T_*} \ne \emptyset$ defines a proper flat-closed superset $T'_l = \overline{T \cup \{l\}}^H \supsetneq T$ meeting $A_T \setminus U_{\le T_*}$, which by hypothesis has $\dim A_{T'_l} \le d_{\mathrm{cut}}(m+1)$. Thus
$$\big|(A_T \cap U_{\le T_*}) \cup U_T^H\big| \le |L| 2^{T_*} + |H \setminus T| 2^{d_{\mathrm{cut}}(m+1)} < M \cdot 2^{d_{\mathrm{cut}}(m+1)} \le 2^{d_{\mathrm{cut}}(m+1) + \lceil \log_2 M \rceil} \le \frac{1}{8} 2^{d - 3(m-1)}.$$
Hence $D_k(d) + |(A_T \cap U_{\le T_*}) \cup U_T^H| < (\frac{1}{4} + \frac{1}{8}) 2^{d - 3(m-1)} < 2^{d - 3(m-1)}$, so Theorem 2.1(2) (`S2621`) forces $P_T^{\ne 0} \equiv 0$ on $A_T$, $g_T^H \equiv 0$ on $A_T$, and $(C_T^H \setminus U_{\le T_*}) \cap \Lambda_k = \emptyset$.

(3) If $g_{T'}^H(x) = \sum_{l \in T'} c_l \tau_l(x) = 0$ for all $x \in A_{T'}$, then since $c_l \ne 0$, the functions $\{\tau_l|_{A_{T'}}\}_{l \in T'}$ are $\mathbb{C}$-linearly dependent on $A_{T'}$ ($\rho_{T'} \le |T'| - 1$). When $c_l \in \mathbb{Q}(i)$, multiplying $\sum_{l \in T'} c_l \tau_l(x) = 0$ by $\varpi^{e_{\max}(T')}$ and reducing modulo $\varpi$ gives $|T'_{\max}| \equiv 0 \pmod 2$. Finally, for any $x \in A_{T'}$, since $\mathbf{1}_{A_l}(x) = 1$ for all $l \in T'$, we have $\sum_{l \in T'} c_l \tau_l(x) \mathbf{1}_{A_l}(x) = g_{T'}^H(x) = 0$, so $t_H(x) = \sum_{l \in H \setminus T'} c_l \tau_l(x) \mathbf{1}_{A_l}(x)$. $\blacksquare$

---

## 4. Direct RREF Low-Dimension Cell Cover and Valuation-Free Full-Web Möbius Pruning (`S2623`) {#sec-4}

We now show two global consequences of Theorems 1.1–3.1 (`S2620`–`S2622`) that hold for **arbitrary complex coefficients** $c_l \in \mathbb{C} \setminus \{0\}$ and **arbitrary $\mu_0 \ge 1$**:
1. Whenever all layer-active cells $T \in \mathcal{A}_{\mathrm{act}}(H, \mu_0)$ have $\dim A_T \le d_{\mathrm{cut}}(|T|)$, the RREF pivot bound `S2420` bounds $|\Lambda_k|$ **directly** without needing `S0047`, `S0052`, or Möbius inversion;
2. Even without assuming $\dim A_T \le d_{\mathrm{cut}}(|T|)$, applying Boolean Möbius inversion on the full high web $H_{> T_0}$ with $\widetilde{B}_T = P_T^{\ne 0}$ on layer-active cells and $\widetilde{B}_T = 0$ on layer-empty cells improves `S2423` to threshold $T_0 = 3(\mu_0 - 1) + k + a_N$, requires **zero 2-adic valuation theory**, and makes $\widetilde{\Psi}_{\{l_1, l_2\}} \equiv 0$ on every coherent pair!

### Theorem 4.1 (`S2623`: Direct RREF Low-Dimension Cell Cover and Valuation-Free Full-Web Möbius Pruning) {#thm-41}

Let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ on $n \ge k \ge 1$ qubits with **arbitrary complex coefficients** $c_l \in \mathbb{C} \setminus \{0\}$, and fix any integer $\mu_0 \ge 1$. For any threshold $T_* \ge 0$, define the family of **layer-active high cells** up to multiplicity $\mu_0$ by
$$\mathcal{A}_{\mathrm{act}}(H, \mu_0) := \big\{T \subseteq H : 1 \le |T| \le \mu_0 \text{ and } (C_T^H \setminus U_{\le T_*}) \cap \Lambda_k \ne \emptyset\big\}$$
(note that every $T \in \mathcal{A}_{\mathrm{act}}(H, \mu_0)$ is automatically flat-closed in $H$, and by Theorem 2.1(3) every singleton $\{l\} \in \mathcal{A}_{\mathrm{act}}(H, \mu_0)$ has $c_l \in \mu_4$). Then:
1. **(Direct RREF Pivot Layer Bound Without Möbius Inversion or `S0052`):**
   Every point $x \in \Lambda_k \setminus (U_{\le T_*} \cup \operatorname{Ov}_{\mu_0+1}(H))$ belongs to $(C_T^H \setminus U_{\le T_*}) \cap \Lambda_k \subseteq A_T \cap \Lambda_k$ for a unique $T = T_H(x) \in \mathcal{A}_{\mathrm{act}}(H, \mu_0)$ (since $T_H(x) = \emptyset \implies t(x) = 0 \ne 1$). Consequently, by `S2420(1)`:
   $$\binom{n}{k} \le |L| \cdot D_k(T_*) + \sum_{T \in \mathcal{A}_{\mathrm{act}}(H, \mu_0)} D_k(\dim A_T) + \big|(\operatorname{Ov}_{\mu_0+1}(H) \setminus U_{\le T_*}) \cap \Lambda_k\big|.$$
   In particular, if every $T \in \mathcal{A}_{\mathrm{act}}(H, \mu_0)$ satisfies $\dim A_T \le d_{\mathrm{cut}}(|T|)$ as in Theorem 3.1(2) (`S2622`), then
   $$\binom{n}{k} \le |L| \cdot D_k(T_*) + \sum_{m=1}^{\mu_0} \big|\{T \in \mathcal{A}_{\mathrm{act}}(H, \mu_0) : |T| = m\}\big| \cdot D_k\big(d_{\mathrm{cut}}(m)\big) + \big|(\operatorname{Ov}_{\mu_0+1}(H) \setminus U_{\le T_*}) \cap \Lambda_k\big|.$$
2. **(Unconditional Valuation-Free Full-Web Boolean Möbius Pruning at $T_0 = 3(\mu_0 - 1) + k + a_N$):**
   Set $a_N := \lceil \log_2 \binom{n}{k} \rceil$ and $T_0 := 3(\mu_0 - 1) + k + a_N$ (or $T_0 := 2(\mu_0 - 1) + k + a_N$ if all high phases are real up to constant scalars). Let $L_{T_0} := \{l \in [M] : \dim A_l \le T_0\}$, $U_{\le T_0} := \bigcup_{l \in L_{T_0}} A_l$, and $H_{> T_0} := [M] \setminus L_{T_0}$. For each non-empty $T \subseteq H_{> T_0}$ ($1 \le |T| \le \mu_0$), define on $A_T$:
   $$\widetilde{B}_T(x) := \begin{cases} P_T^{\ne 0}(x) = \mathbf{1}_{g_T^{H_{> T_0}}(x) \ne 0} & \text{if } T \in \mathcal{A}_{\mathrm{act}}(H_{> T_0}, \mu_0), \\ 0 & \text{if } T \notin \mathcal{A}_{\mathrm{act}}(H_{> T_0}, \mu_0), \end{cases}$$
   and for $T' \subseteq H_{> T_0}$ ($1 \le |T'| \le \mu_0$, $A_{T'} \ne \emptyset$) set $\widetilde{\Psi}_{T'}(x) := \sum_{\emptyset \ne T \subseteq T'} \widetilde{B}_T(x) \pmod 2$ on $A_{T'}$ ($\deg_{\mathbb{F}_2} \widetilde{\Psi}_{T'} \le 3(|T'| - 1) \le 3(\mu_0 - 1)$). Let
   $$\mathcal{F}_{\mathrm{lo}}^{\max,*}(H_{> T_0}, \mu_0, T_0) := \max\nolimits_\subseteq \big\{A_{T'} : T' \subseteq H_{> T_0},\ 2 \le |T'| \le \mu_0,\ 0 \le \dim A_{T'} \le T_0,\ \widetilde{\Psi}_{T'} \not\equiv 0 \text{ on } A_{T'}\big\}.$$
   Then for **every** set $E_{\mathrm{ov}} \supseteq \operatorname{Ov}_{\mu_0+1}(H_{> T_0}) \setminus U_{\le T_0}$, putting $U := U_{\le T_0} \cup \bigcup_{F \in \mathcal{F}_{\mathrm{lo}}^{\max,*}(H_{> T_0}, \mu_0, T_0)} F \cup E_{\mathrm{ov}}$, we have $\Lambda_k \subseteq \operatorname{cl}_k(U)$ and
   $$\binom{n}{k} \le \Big(|L_{T_0}| + \big|\mathcal{F}_{\mathrm{lo}}^{\max,*}(H_{> T_0}, \mu_0, T_0)\big|\Big) D_k\big(3(\mu_0 - 1) + k + a_N\big) + h_{E_{\mathrm{ov}}}(k).$$
3. **(Exact Vanishing of Coherent Pair Möbius Terms $\widetilde{\Psi}_{\{l_1, l_2\}} \equiv 0$):**
   For any pair $\{l_1, l_2\} \subseteq H_{> T_0}$ with $A_{l_1} \cap A_{l_2} \ne \emptyset$:
   - If neither $\{l_1\}$, $\{l_2\}$, nor $\{l_1, l_2\}$ belongs to $\mathcal{A}_{\mathrm{act}}(H_{> T_0}, \mu_0)$ (in particular, whenever $c_{l_1}, c_{l_2} \notin \mu_4$ and $(C_{\{l_1, l_2\}}^{H_{> T_0}} \setminus U_{\le T_0}) \cap \Lambda_k = \emptyset$, e.g. when $c_{l_1}\tau_{l_1} + c_{l_2}\tau_{l_2} \equiv 0$ on $A_{l_1} \cap A_{l_2}$), then $\widetilde{\Psi}_{\{l_1, l_2\}} \equiv 0$ on $A_{l_1} \cap A_{l_2}$.
   - Even if both $\{l_1\}, \{l_2\} \in \mathcal{A}_{\mathrm{act}}(H_{> T_0}, \mu_0)$ (so $\widetilde{B}_{\{l_1\}} \equiv 1$ and $\widetilde{B}_{\{l_2\}} \equiv 1$), whenever $(C_{\{l_1, l_2\}}^{H_{> T_0}} \setminus U_{\le T_0}) \cap \Lambda_k = \emptyset$ (so $\widetilde{B}_{\{l_1, l_2\}} \equiv 0$), we still have $\widetilde{\Psi}_{\{l_1, l_2\}} \equiv 1 + 1 + 0 \equiv 0 \pmod 2$ on $A_{l_1} \cap A_{l_2}$!
   In both cases, $A_{l_1} \cap A_{l_2}$ drops out of $\mathcal{F}_{\mathrm{lo}}^{\max,*}(H_{> T_0}, \mu_0, T_0)$ completely.

*Proof.*
(1) At any $x \in \Lambda_k \setminus (U_{\le T_*} \cup \operatorname{Ov}_{\mu_0+1}(H))$, no piece of $L$ is active and $t(x) = 1 \ne 0$, so $T := T_H(x)$ satisfies $1 \le |T| \le \mu_0$ and $x \in (C_T^H \setminus U_{\le T_*}) \cap \Lambda_k \ne \emptyset$, i.e., $T \in \mathcal{A}_{\mathrm{act}}(H, \mu_0)$. Since $(C_T^H \setminus U_{\le T_*}) \cap \Lambda_k \subseteq A_T \cap \Lambda_k$ and $|A_F \cap \Lambda_k| \le D_k(\dim A_F)$ for every flat $A_F$ by `S2420(1)`, the union bound over $L$, $\mathcal{A}_{\mathrm{act}}(H, \mu_0)$, and $(\operatorname{Ov}_{\mu_0+1}(H) \setminus U_{\le T_*}) \cap \Lambda_k$ yields the stated inequalities.

(2) By Theorem 2.1(1) (`S2621`), on every punctured cell $C_T^{H_{> T_0}} \setminus U_{\le T_0}$ ($1 \le |T| \le \mu_0$), $\widetilde{B}_T(x) = \mathbf{1}_{\Lambda_k}(x)$ holds identically (both when $T \in \mathcal{A}_{\mathrm{act}}$, where $P_T^{\ne 0} = \mathbf{1}_{\Lambda_k}$ on $C_T^{H_{> T_0}} \setminus U_{\le T_0}$, and when $T \notin \mathcal{A}_{\mathrm{act}}$, where $(C_T^{H_{> T_0}} \setminus U_{\le T_0}) \cap \Lambda_k = \emptyset$ so $\mathbf{1}_{\Lambda_k} = 0 = \widetilde{B}_T$ on $C_T^{H_{> T_0}} \setminus U_{\le T_0}$). By Theorem 1.1(1) (`S2620`), $\deg_{\mathbb{F}_2}(\widetilde{B}_T) \le 3(|T|-1)$, so $\deg_{\mathbb{F}_2}(\widetilde{\Psi}_{T'}) \le 3(|T'|-1) \le 3(\mu_0 - 1)$. By Boolean Möbius inversion over $\mathbb{F}_2$, at every $x \in \mathbb{F}_2^n \setminus (U_{\le T_0} \cup \operatorname{Ov}_{\mu_0+1}(H_{> T_0}))$,
$$\sum_{\substack{T' \subseteq H_{> T_0} \\ 1 \le |T'| \le \mu_0, \, A_{T'} \ne \emptyset}} \widetilde{\Psi}_{T'}(x) \mathbf{1}_{A_{T'}}(x) \equiv \mathbf{1}_{\Lambda_k}(x) \pmod 2.$$
Define $\mathbf{1}_O : \mathbb{F}_2^n \to \mathbb{F}_2$ by summing the terms with $\dim A_{T'} > T_0$:
$$\mathbf{1}_O(x) := \sum_{\substack{T' \subseteq H_{> T_0}, \, 1 \le |T'| \le \mu_0 \\ \dim A_{T'} > T_0, \, \widetilde{\Psi}_{T'} \not\equiv 0}} \widetilde{\Psi}_{T'}(x) \mathbf{1}_{A_{T'}}(x) \pmod 2.$$
Every term in $\mathbf{1}_O$ has degree $\le 3(\mu_0 - 1)$ on an affine flat of dimension $\ge T_0 + 1$, hence is orthogonal to $\operatorname{RM}(T_0 - 3(\mu_0 - 1), n) = \operatorname{RM}(k + a_N, n)$. Since every singleton $T' = \{l\} \subseteq H_{> T_0}$ has $\dim A_{\{l\}} > T_0$, all remaining non-zero terms have $2 \le |T'| \le \mu_0$ and $\dim A_{T'} \le T_0$, so their supports lie inside $\bigcup_{F \in \mathcal{F}_{\mathrm{lo}}^{\max,*}(H_{> T_0}, \mu_0, T_0)} F \subseteq U$. Thus on $\mathbb{F}_2^n \setminus U$, $\mathbf{1}_O(x) = \mathbf{1}_{\Lambda_k}(x)$, so $P := O \setminus U = \Lambda_k \setminus U$ has $|P| \le \binom{n}{k}$ and $k + a_N \ge k + \lceil \log_2 |P| \rceil$. By `S0047` and `S2420`, $\Lambda_k \subseteq \operatorname{cl}_k(U)$ and $\binom{n}{k} \le h_U(k) \le (|L_{T_0}| + |\mathcal{F}_{\mathrm{lo}}^{\max,*}|) D_k(T_0) + h_{E_{\mathrm{ov}}}(k)$.

(3) Immediate from $\widetilde{\Psi}_{\{l_1, l_2\}} = \widetilde{B}_{\{l_1\}} + \widetilde{B}_{\{l_2\}} + \widetilde{B}_{\{l_1, l_2\}} \pmod 2$ on $A_{l_1} \cap A_{l_2}$. $\blacksquare$

---

## 5. Pair-Eliminated General-$\mu_0$ 2-Adic Slicing Starting at Multiplicity $3$ and Low-Dimension Cell Counting at Fixed $k \in \{3, 4, 5, 7\}$ (`S2624`, `S2625`) {#sec-5}

Finally, we combine Agent 03's spanning-tree pair-web exchange (`S2343`) with truncated 2-adic Möbius cell/acell slicing (`S2424`, `S2580`), active-2-cell component collapse (`S2342`), and our Reed–Muller dense-cell extension (`S2421`, `S2620`) to eliminate **all $|S| = 1$ and $|S| = 2$ intersection flats** and the $D_{k-1}(n)$ shell term for every $\mu_0 \ge 2$, and analyze the remaining low-dimension cells $A_S$ ($3 \le |S| \le \mu_0$, $\dim A_S \le T_*(\mu_0)$) at fixed $k \in \{3, 4, 5, 7\}$ (Task 3(b)).

### Theorem 5.1 (`S2624`: Pair-Eliminated General-$\mu_0$ 2-Adic Layer Slicing Theorem Starting at Multiplicity $3$) {#thm-51}

Let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ on $n \ge k \ge 2$ qubits ($c_l \in \mathbb{Q}(i)$), fix any integers $\mu_0 \ge 2$ and $e_{\mathrm{sh}} \ge 0$ (default $e_{\mathrm{sh}} = 0$), and put
$$e_{\mathrm{cell}}^*(\mu_0) := e_{\mathrm{sh}} + 2 + \bar{e}_{\mathrm{cell}}(\mu_0), \qquad e_{\mathrm{acell}}^*(\mu_0) := e_{\mathrm{sh}} + 2 + \bar{e}_{\mathrm{acell}}(\mu_0),$$
where $\bar{e}_{\mathrm{cell}}(2) = \bar{e}_{\mathrm{acell}}(2) = 0$, and for $\mu_0 \ge 3$, $\bar{e}_{\mathrm{cell}}(\mu_0) = s_{\mu_4}(\mu_0)$ ($\bar{e}_{\mathrm{cell}}(3) = 3$, $\bar{e}_{\mathrm{cell}}(4) = \bar{e}_{\mathrm{cell}}(5) = 4$ by `S0425`, `S2161`) and $\bar{e}_{\mathrm{acell}}(\mu_0) = s_{\mathbb{R}}(\mu_0)$ ($\bar{e}_{\mathrm{acell}}(3) = 2$, $\bar{e}_{\mathrm{acell}}(4) = \bar{e}_{\mathrm{acell}}(5) = \bar{e}_{\mathrm{acell}}(6) = 4$, $\bar{e}_{\mathrm{acell}}(7) = 6$, $\bar{e}_{\mathrm{acell}}(8) = 10$ by `S2260`, `S2261`, `S2221`). For $e_* \in \{e_{\mathrm{cell}}^*(\mu_0), e_{\mathrm{acell}}^*(\mu_0)\}$, set
$$a_N := \left\lceil \log_2 \binom{n}{k} \right\rceil, \qquad T_*(\mu_0) := a_N - 1 + \left\lceil \frac{k}{2}(e_* + 3) \right\rceil,$$
$$L := \{l \in [M] : \dim A_l \le T_*(\mu_0)\}, \qquad U_{\le T_*(\mu_0)} := \bigcup_{l \in L} A_l, \qquad H_{\mathrm{deep}} := \{l \in [M] : \dim A_l > T_*(\mu_0),\ v_\varpi(c_l) \le -e_{\mathrm{sh}} - 1\}.$$
Then:
1. **(Spanning-Tree Elimination of All 1-Cells and 2-Cells Before Möbius Expansion):**
   By `S2343(1)` (with $\varpi^3$-normalized pieces `S2342`), there exist replacement coefficients $(\tilde{c}_l)_{l \in H_{\mathrm{deep}}} \in (\varpi^{-(e_{\mathrm{sh}}+2)} R)^{H_{\mathrm{deep}}}$ supported on the **original high flats $\{A_l\}_{l \in H_{\mathrm{deep}}}$** such that the residual deep web
   $$r_{\mathrm{deep}}(x) := \sum_{l \in H_{\mathrm{deep}}} \hat{c}_l \tau_l(x) \mathbf{1}_{A_l}(x) \qquad (\hat{c}_l := c_l - \tilde{c}_l)$$
   satisfies:
   - $r_{\mathrm{deep}}(x) = 0$ identically for all $x \in \mathbb{F}_2^n \setminus (U_{\le T_*(\mu_0)} \cup \operatorname{Ov}_3(H_{\mathrm{deep}}))$ (i.e., on **all 1-cells and all 2-cells** of $H_{\mathrm{deep}}$ outside $U_{\le T_*(\mu_0)}$);
   - $r_{\mathrm{deep}}(x) = \mathbf{1}_{\Lambda_k}(x) - \widetilde{G}_H^{(2)}(x) \in \varpi^{-(e_{\mathrm{sh}}+2)} R$ for all $x \in \mathbb{F}_2^n \setminus U_{\le T_*(\mu_0)}$;
   - $\hat{c}_l = 0$ for every piece $l \in H_{\mathrm{deep}}$ with $-v_\varpi(c_l) \le e_{\mathrm{sh}} + 2$ (and every Case-B component of $\Gamma_2^{\mathrm{deep}}$), while on each Case-A component $\mathcal{K}$ of $\Gamma_2^{\mathrm{deep}}$ on $H_{\ge e_{\mathrm{sh}}+3} := \{l \in H : -v_\varpi(c_l) \ge e_{\mathrm{sh}} + 3\}$, $\hat{c}_l = c_{r_{\mathcal{K}}}$ is a single constant across all $l \in \mathcal{K}$ with $-v_\varpi(c_{r_{\mathcal{K}}}) = e_{\mathcal{K}} \ge e_{\mathrm{sh}} + 3$.
2. **(Truncated Möbius Recombination Starting at $|S| = 3$ and Shell-Free Layer Slicing):**
   Applying truncated Boolean Möbius replacement (`S2102`, `S2424`, `S2580`) to $r_{\mathrm{deep}}$ on $\mathbb{F}_2^n \setminus (U_{\le T_*(\mu_0)} \cup \operatorname{Ov}_{\mu_0+1}(H_{\mathrm{deep}}))$ has local cell replacement $\tilde{f}_T \equiv 0$ for **all** $|T| \in \{1, 2\}$ and for all $3 \le |T| \le \mu_0$ where $r_{\mathrm{deep}} \equiv 0$ on $C_T^{\mathrm{deep}} \setminus U_{\le T_*(\mu_0)}$. Consequently, the Möbius coefficients $\tilde{g}_S(x) = \sum_{T \subseteq S, \, |T| \ge 3} (-1)^{|S \setminus T|} \tilde{f}_T(x) \mathbf{1}_{A_S}(x)$ vanish identically for $|S| \in \{1, 2\}$, and only subsets $S \subseteq H_{\ge e_{\mathrm{sh}}+3}$ of size **$3 \le |S| \le \mu_0$** enter the replaced web! Applying shell-free `S0052` (as in `S2343(2)`) yields for **every** cover $E_{\mathrm{ov}} \supseteq \operatorname{Ov}_{\mu_0+1}(H_{\mathrm{deep}}) \setminus U_{\le T_*(\mu_0)}$:
   $$\binom{n}{k} \le \Big(|L| + \big|\mathcal{F}_{\mathrm{lo}}^{\max}(H_{\ge e_{\mathrm{sh}}+3}, [3, \mu_0], T_*(\mu_0))\big|\Big) D_k\big(T_*(\mu_0)\big) + h_{E_{\mathrm{ov}}}(k)$$
   $$\le \Bigg(|L| + \sum_{j=3}^{\mu_0} \binom{|H_{\ge e_{\mathrm{sh}}+3}|}{j}\Bigg) D_k\big(T_*(\mu_0)\big) + h_{E_{\mathrm{ov}}}(k)$$
   (for $e_* = e_{\mathrm{cell}}^*(\mu_0)$, and with $2^{j-1}\binom{|H_{\ge e_{\mathrm{sh}}+3}|}{j}$ for $e_* = e_{\mathrm{acell}}^*(\mu_0)$), completely eliminating both the $\binom{|H_{\mathrm{deep}}|}{2}$ quadratic term and the $D_{k-1}(n)$ shell term of `S2405`, `S2424`, and `S2580`.

*Proof.*
(1) By `S2343(1)`, the replaced high web $\widetilde{G}_H^{(2)}(x) = \sum_{l \in H_{\mathrm{sh}}} c_l \tau_l(x) \mathbf{1}_{A_l}(x) + \sum_{l \in H_{\mathrm{deep}}} \tilde{c}_l \tau_l(x) \mathbf{1}_{A_l}(x)$ has $\tilde{c}_l \in \varpi^{-(e_{\mathrm{sh}}+2)} R$ and equals $\mathbf{1}_{\Lambda_k}(x)$ on $X_2 = \mathbb{F}_2^n \setminus (U_{\le T_*(\mu_0)} \cup \operatorname{Ov}_3(H_{\mathrm{deep}}))$. Thus $r_{\mathrm{deep}}(x) = \mathbf{1}_{\Lambda_k}(x) - \widetilde{G}_H^{(2)}(x)$ vanishes on $X_2$ and takes values in $\varpi^{-(e_{\mathrm{sh}}+2)} R$ on $\mathbb{F}_2^n \setminus U_{\le T_*(\mu_0)}$. In the proof of `S2343(1)` (with $\varpi^3$-normalized pieces `S2342`), every Case-B component has $\tilde{c}_l = c_l$ ($\hat{c}_l = 0$), and every Case-A component $\mathcal{K} \subseteq H_{\ge e_{\mathrm{sh}}+3}$ has $c_l = c_{r_{\mathcal{K}}} + w_l$ with $\tilde{c}_l = w_l \in \varpi^{-e_{\mathrm{sh}}} R$, so $\hat{c}_l = c_{r_{\mathcal{K}}}$.

(2) On $\Omega_{\mu_0} := \mathbb{F}_2^n \setminus (U_{\le T_*(\mu_0)} \cup \operatorname{Ov}_{\mu_0+1}(H_{\mathrm{deep}}))$, every cell $C_T^{\mathrm{deep}} \cap \Omega_{\mu_0}$ with $|T| \in \{1, 2\}$ lies inside $X_2$, where $r_{\mathrm{deep}}(x) = 0$, so we choose $\tilde{f}_T \equiv 0$. Moreover, since $\hat{c}_l = 0$ for all $l \in H_{\mathrm{deep}} \setminus H_{\ge e_{\mathrm{sh}}+3}$, $r_{\mathrm{deep}}(x)$ depends only on $T \cap H_{\ge e_{\mathrm{sh}}+3}$; thus any cell $T$ with $|T \cap H_{\ge e_{\mathrm{sh}}+3}| \le 2$ also has $r_{\mathrm{deep}}|_{C_T^{\mathrm{deep}} \cap \Omega_{\mu_0}} = 0$ (or is replaceable by $0$). For each $T \subseteq H_{\ge e_{\mathrm{sh}}+3}$ with $3 \le |T| \le \mu_0$, on $C_T(H_{\ge e_{\mathrm{sh}}+3}) \cap \Omega_{\mu_0}$ we have $r_{\mathrm{deep}}(x) \in \varpi^{-(e_{\mathrm{sh}}+2)} R$, so by `S0420` (resp. `S2260` on $A_{T,a}$) there is a stabilizer sum $\tilde{f}_T$ on $A_T$ (resp. $A_{T,a}$) of $\varpi$-adic depth $\le e_*$ matching $r_{\mathrm{deep}}$ on $C_T(H_{\ge e_{\mathrm{sh}}+3}) \cap \Omega_{\mu_0}$. By truncated Boolean Möbius inversion on $H_{\ge e_{\mathrm{sh}}+3}$ (`S2102`),
$$r_{\mathrm{deep}}(x) = \sum_{\substack{S \subseteq H_{\ge e_{\mathrm{sh}}+3} \\ 3 \le |S| \le \mu_0, \, A_S \ne \emptyset}} \tilde{g}_S(x) \mathbf{1}_{A_S}(x) \qquad \forall x \in \Omega_{\mu_0}.$$
Putting $U := U_{\le T_*(\mu_0)} \cup \bigcup_{F \in \mathcal{F}_{\mathrm{lo}}^{\max}(H_{\ge e_{\mathrm{sh}}+3}, [3, \mu_0], T_*(\mu_0))} F \cup E_{\mathrm{ov}}$, every piece in $\widetilde{G}_H^{(2)}$ and every remaining piece $\tilde{g}_S \mathbf{1}_{A_S}$ with $\dim A_S > T_*(\mu_0)$ has support dimension $\ge T_*(\mu_0) + 1 \ge a_N + \frac{k}{2}(e_* + 3)$ and $\varpi$-adic depth $\le e_*$. Applying Theorem 4.2 of `04-slack.md` (`S0052`) with $p_1|_U \equiv 0$ (as in `S2343(2)`) gives $\Lambda_k \setminus U \subseteq \operatorname{cl}_k(U)$, hence $\binom{n}{k} \le h_U(k) \le (|L| + |\mathcal{F}_{\mathrm{lo}}^{\max}|) D_k(T_*(\mu_0)) + h_{E_{\mathrm{ov}}}(k)$. $\blacksquare$

---

### Theorem 5.2 (`S2625`: Low-Dimension Intersection Cell Counting via Component Disjointness, Dense-Cell Extension, and Codimension Drop at Fixed $k \in \{3, 4, 5, 7\}$) {#thm-52}

In the setting of Theorem 5.1 (`S2624`) at $e_{\mathrm{sh}} = 0$ (so $H_{\mathrm{deep}} = \{l \in H : v_\varpi(c_l) \le -1\}$ and $H_{\ge 3} = \{l \in H : -v_\varpi(c_l) \ge 3\}$) with $\varpi^3$-normalized pieces (`S2342`):
1. **(Structural Pruning of Active 3-Cells in $H_{\ge 3}$):**
   Let $T = \{l_1, l_2, l_3\} \in \binom{H_{\ge 3}}{3}$ with $e_1 \ge e_2 \ge e_3 \ge 3$. The local replacement $\tilde{f}_T$ in Theorem 5.1(2) can be chosen identically zero ($\tilde{f}_T \equiv 0$) unless **all** of the following hold simultaneously:
   - **(a) Strict $2+1$ Valuation Profile:** $e_1 = e_2 > e_3 \ge 3$ (`S2344(3)` / `S2401(1)`);
   - **(b) Distinct Active 2-Cell Components and Valuation Locking when $e_1 \ge e_3 + 3$:** If $e_1 = e_2 \ge e_3 + 3$, then $v_\varpi(c_{l_1} - c_{l_2}) = -e_3 \le -3 < 0$, so $l_1$ and $l_2$ **must belong to distinct connected components** $\mathcal{K}(l_1) \ne \mathcal{K}(l_2)$ of $\Gamma_2^{\mathrm{deep}}$ (`S2342(3)`), and $e_3 = -v_\varpi(c_{r_{\mathcal{K}(l_1)}} - c_{r_{\mathcal{K}(l_2)}})$ is **uniquely determined** by the pair of components $(\mathcal{K}(l_1), \mathcal{K}(l_2))$;
   - **(c) Dense-Cell Integrality Extension for High-Dimension 3-Intersections:** If $\dim A_{123} > d_{\mathrm{cut}}(3) = T_*(\mu_0) + 6 + \lceil \log_2 M \rceil + 2$ (where proper flat-closed supersets in $H_{\ge 3}$ have dimension $\le T_*(\mu_0)$), then by Theorem 1.1 (`S2620`) and `S2421`, $r_T^{\mathrm{deep}}(x) \in \varpi^{-2} R$ holds on **100% of the affine flat $A_{123}$**, so $\tilde{f}_T = r_T^{\mathrm{deep}}|_{A_{123}}$ has unpunctured single-flat depth $\le 2 + a_{\max}(V_T) \le 4$ (`S0425`, since $\dim V_T \le 3$) and $\dim A_{123} > T_*(\mu_0)$, contributing **zero** to $\mathcal{F}_{\mathrm{lo}}^{\max}$.
2. **(Spanning-Tree Codimension Drop Exclusion of Low-Dimension $m$-Cells):**
   Fix any codimension threshold $\Delta \ge 1$ and let $G_{\le \Delta}$ be the directed overlap graph on $H_{\ge 3}$ with edge $u \to v$ whenever $\mathrm{codim}_{A_u}(A_u \cap A_v) \le \Delta$. Every $S \subseteq H_{\ge 3}$ ($3 \le |S| \le \mu_0$) that admits a directed spanning tree $\mathcal{T}$ in $G_{\le \Delta}$ rooted at a piece $l_1 \in S$ with $\dim A_{l_1} > T_*(\mu_0) + (|S| - 1)\Delta$ satisfies
   $$\dim A_S \ge \dim A_{l_1} - \sum_{(u,v) \in E(\mathcal{T})} \mathrm{codim}_{A_u}(A_u \cap A_v) > T_*(\mu_0),$$
   and is therefore **excluded** from $\mathcal{F}_{\mathrm{lo}}^{\max}(H_{\ge 3}, [3, \mu_0], T_*(\mu_0))$ (`S2345(3)`). Equivalently, every low intersection flat $A_S \in \mathcal{F}_{\mathrm{lo}}^{\max}(H_{\ge 3}, [3, \mu_0], T_*(\mu_0))$ must satisfy, for **every** directed spanning tree $\mathcal{T}$ on $S$ rooted at $l_1 \in S$:
   $$\sum_{(u,v) \in E(\mathcal{T})} \mathrm{codim}_{A_u}(A_u \cap A_v) \ge \dim A_{l_1} - T_*(\mu_0), \qquad \text{and} \qquad \sum_{l \in S} (n - \dim A_l) \ge n - T_*(\mu_0).$$
3. **(Explicit Fixed-$k$ Rank Lower Bounds for $k \in \{3, 4, 5, 7\}$):**
   Under Theorem 5.1(2) (`S2624`) at $e_{\mathrm{sh}} = 0$, suppose $\operatorname{Ov}_{\mu_0+1}(H_{\mathrm{deep}}) \setminus U_{\le T_*(\mu_0)}$ is covered by $E_{\mathrm{ov}}$ with $h_{E_{\mathrm{ov}}}(k) \le (1 - \delta)\binom{n}{k}$ ($\delta \in (0, 1]$). Then:
   - **At $\mu_0 = 2$ for every $k \in \{3, 4, 5, 7\}$:** $\mathcal{F}_{\mathrm{lo}}^{\max}(H_{\ge 3}, [3, 2], T_*(2)) = \emptyset$ and $T_*(2) = a_N - 1 + \lceil 5k/2 \rceil$, giving the near-dimension bound (`S2346`):
     $$\chi(D^n_k) \ge \frac{\delta \binom{n}{k}}{D_k(a_N - 1 + \lceil 5k/2 \rceil)} = \Omega_{k, \delta}\!\left(\left(\frac{n}{\log n}\right)^k\right) \qquad (k \in \{3, 4, 5, 7\}).$$
   - **At $\mu_0 = 3$ ($T_*(3) = a_N - 1 + \lceil 7k/2 \rceil$ with affine-phase subflats, or $a_N - 1 + 4k$ unsplit):**
     - For $k = 7$: even with the worst-case bound $|\mathcal{F}_{\mathrm{lo}}^{\max}| \le \binom{M}{3}$, we obtain unconditionally under $h_{E_{\mathrm{ov}}}(7) \le (1-\delta)\binom{n}{7}$:
       $$\chi(D^n_7) = \Omega_\delta\!\left(\left(\frac{n}{\log n}\right)^{7/3}\right) = \Omega_\delta\big(n^{7/3 - o(1)}\big) = \omega(n^{2.33}).$$
     - For $k \in \{3, 4, 5\}$: let $N_3^{\mathrm{lo}} := |\mathcal{F}_{\mathrm{lo}}^{\max}(H_{\ge 3}, [3, 3], T_*(3))|$ be the number of low 3-way intersection flats surviving (1)–(2). Then $M + N_3^{\mathrm{lo}} \ge \delta \binom{n}{k} / D_k(T_*(3)) = \Omega_{k,\delta}((n/\log n)^k)$, so $\chi(D^n_k) \ge n^{2+\epsilon}$ holds whenever $N_3^{\mathrm{lo}} \le c M^{k/(2+\epsilon)}$ (i.e., $N_3^{\mathrm{lo}} = O(M^{3/2 - \epsilon'})$ at $k = 3$, $N_3^{\mathrm{lo}} = O(M^{2 - \epsilon'})$ at $k = 4$, and $N_3^{\mathrm{lo}} = O(M^{5/2 - \epsilon'})$ at $k = 5$).

*Proof.*
(1) Part (a) is `S2344(3)`. For (b), if $C_T^{\mathrm{deep}} \setminus U_{\le T_*} \ne \emptyset$ and $e_1 = e_2 \ge e_3 + 3$, then `S2344(3)` gives $v_\varpi(c_{l_1} - c_{l_2}) = -e_3 \le -3$. By `S2342(3)`, within any single connected component $\mathcal{K}$ of $\Gamma_2^{\mathrm{deep}}$, $c_u - c_v \in R$ ($v_\varpi(c_u - c_v) \ge 0$), so $\mathcal{K}(l_1) \ne \mathcal{K}(l_2)$, and since $c_{l_j} \equiv c_{r_{\mathcal{K}(l_j)}} \pmod R$, we have $v_\varpi(c_{r_{\mathcal{K}(l_1)}} - c_{r_{\mathcal{K}(l_2)}}) = v_\varpi(c_{l_1} - c_{l_2}) = -e_3$. For (c), by Theorem 1.1(1) (`S2620`) applied to $r_T^{\mathrm{deep}}(x) = \sum_{j=1}^3 \hat{c}_{l_j} \tau_{l_j}(x)$ on $A_{123}$ with $\mathcal{S} = \mathbb{C} \setminus \varpi^{-2} R$, $\deg_{\mathbb{F}_2}(P_T^{\mathrm{res,bad}}) \le 3(3-1) = 6$, so `S2421(2)`–`(3)` extends $r_T^{\mathrm{deep}} \in \varpi^{-2} R$ to all of $A_{123}$ with single-flat exponent $a_{\max}(V_T) \le 2$ (`S0425` at $\dim V_T \le 3$).

(2) Direct from `S2345(2)`–`(3)` and `S2423(2)`.

(3) Immediate by substituting $\mu_0 = 2$ and $\mu_0 = 3$ into Theorem 5.1(2) (`S2624`) and using $D_k(T_*(\mu_0)) = \Theta_k(\log^k n)$ (`S2420`). $\blacksquare$

---

## 6. Summary of Proposed Cards (`attacks/round31-argon/cards-17/`)

| Card ID | Kind | Status | Priority | Title |
| :--- | :--- | :--- | :--- | :--- |
| `S2620` | `theorem` | `proved` | `high` | Unconditional relative-phase degree 3(m-1) bound for zero-locus and valuation-locus indicators on affine flats |
| `S2621` | `theorem` | `proved` | `high` | Exact outside-layer zero-vanishing and fundamental active-cell Reed-Muller inequality on the full high web |
| `S2622` | `theorem` | `proved` | `high` | Generalized active-cell Kraft sum rule, unconditional arbitrary-mu0 downward induction, and phantom cluster cancellation |
| `S2623` | `theorem` | `proved` | `high` | Direct RREF low-dimension cell cover and valuation-free full-web Boolean Mobius pruning at T0 = 3(mu0-1) + k + aN |
| `S2624` | `theorem` | `proved` | `high` | Pair-eliminated general-mu0 2-adic layer slicing theorem starting at multiplicity 3 |
| `S2625` | `theorem` | `proved` | `high` | Low-dimension intersection cell counting via component disjointness and codimension drop at fixed k in {3,4,5,7} |
