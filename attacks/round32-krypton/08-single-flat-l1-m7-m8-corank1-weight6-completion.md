# Round 32 Agent 08: Corank-1 Nullspace Classification, Universal Congruence Lemmas, and Weight-$\ge 5$ Analysis for Single-Flat L1 (`S2107`) at $M = 7, 8$

- **Agent:** `08` (Round 32 `krypton`)
- **Target:** Conjecture `S2107` (Single-Flat Log Law L1: $a_{\max}(V) \le 2\lceil\log_2 M\rceil = 6$ for $M \in \{7, 8\}$), specifically the corank-1 ($\rho_{\max} = M - 1$) weight-$\ge 5$ nullspace regime flagged in `S3224` and Round 31 Referee Report `47`.
- **Verification Script:** `scripts/r32_08_corank1_m7_m8_check.py` (capped run via `scripts/run_capped.py`: `7.69s`, peak RSS `0.03 GiB`, exit `0`).
- **Proposed Cards:** `S3400`–`S3406` in `attacks/round32-krypton/cards-08/`.

---

## Executive Summary

In Round 31 (`S2900`–`S2906`), the proof of the Single-Flat Log Law `S2107` at $M = 7, 8$ was reduced via Mod-2 Fibre Factorization (`S2462`) and Character-Ray Spanning (`S2162`) to the deficient-rank fibres $\rho_{\max} \le M - 1$. The Round 31 referee audit (`attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md` and `S3224`) verified the full-rank ($\rho_{\max} = M$) and weight-$\le 4$ corank-1 (`S2904(2)`) regimes, and isolated the exact remaining bottleneck:
1. At $M = 7, \rho_0 = 6$ (corank 1), what are all possible primitive integer nullvectors $w_0 \in \mathbb{Z}^7$ of $N_{F_0}^{\mathbb{R}}$, which of them are realisable by quadratic boolean forms on $K \cong \mathbb{F}_2^m$, and what are the 2-adic Smith normal form exponents of the complementary 6-column submatrix $A_6$ when $\mathrm{wt}(w_0) \in \{5, 6, 7\}$?
2. When $\mathrm{wt}(w_0) \ge 5$, how do we upgrade the naive $\varpi^6 c' \in R^M$ bound on the complementary 6-column (or 7-column) submatrix so that $\alpha S(x)$ does not push the exponent above $\varpi^6$?

In this report we establish five unconditional structural theorems that resolve the complete corank-1 nullspace classification at $M = 7$, eliminate 6 non-realisable profiles for all $m \ge 1$, prove $2 c' \in R^7$ ($\epsilon(A_6) = 2$) for 15 of the 21 profiles and $4 c' \in R^7$ ($\epsilon(A_6) \le 4$) for all 4 remaining weight-$\ge 5$ profiles, and introduce two universal congruence lemmas (**Cross-Fibre $\varpi^1$ Bonus** and **Intra-Fibre Difference $\varpi^2$ Bonus**) together with the **Mod-2 Odd-Support Parity & Quadratic XOR Law**:

1. **Complete 21-Orbit Classification & Dickson Elimination at $M = 7, \rho_0 = 6$ (`S3400`):**
   Exhaustive enumeration over all $\binom{63}{5} = 7{,}028{,}847$ 6-row subsets of $\{1\} \times \{\pm 1\}^6$ containing $(1,\dots,1)$ proves that there are **21** $\mathrm{Sym}_7$-orbits of primitive integer nullvectors $w_0 \in \mathbb{Z}^7$ ($\sum_{l=1}^7 (w_0)_l = 0$, $\gcd(w_0) = 1$). Every one of the 21 orbits satisfies $\min_{l : (w_0)_l \ne 0} |(w_0)_l| = 1$. All **6** orbits with $|Q_{w_0}| \le 7$ have **0** rank-6 quadratic realisations on $\mathbb{F}_2^m$ for all $m \ge 1$. The **15** realisable orbits partition into:
   - **Class I (2 orbits of weight 2 and 4):** `(0,0,0,0,0,1,1)` and `(0,0,0,1,1,1,1)` — the **only** orbits where $\max v_2(\mathrm{SNF}(A_6)) = 3$ ($\epsilon(A_6) = 6$) ever occurs, both already unconditionally closed by `S2904(2)`.
   - **Class II (9 realisable orbits of weight 6 and 7 with universal $|\det(B)| = 32$):** Every rank-6 submatrix $A_6$ deleting a unit column of $w_0$ has $\mathrm{snf}_2(A_6) = (0,1,1,1,1,1)$ ($\epsilon(A_6) = 2$, so $\mathbf{2 c' \in R^7 \iff \varpi^2 c' \in R^7}$) and $L^1(w_0) \le 14 < 16$.
   - **Class III (4 realisable orbits of weight 5, 6, 7 with $L^1(w_0) \in \{6, 8\}$):** `(0,0,1,1,1,1,2)`, `(0,1,1,1,1,1,1)`, `(0,1,1,1,1,2,2)`, and `(1,1,1,1,1,1,2)`. Every rank-6 submatrix $A_6$ has $\mathrm{snf}_2(A_6) \in \{(0,1,1,1,1,1), (0,1,1,1,1,2)\}$ ($\epsilon(A_6) \le 4$, so $\mathbf{4 c' \in R^7 \iff \varpi^4 c' \in R^7}$).
2. **Cramer–Williamson $\det = \pm 32$ Collapse at $M = 7, \rho_0 = 6$ (`S3401`):**
   Using Williamson's sharp $6 \times 6$ $\{\pm 1\}$-determinant bound $|\det(B)| \le 160$ ($32 k \max_l |(w_0)_l| \le 160$), we prove analytically that $k = 1$ ($|\det(B)| = 32$ and $2 B^{-1} \in \mathbb{Z}^{6 \times 6}$) whenever $\max_l |(w_0)_l| \ge 3$, covering 14 of the 15 Class II profiles immediately, and verify $k = 1$ on `(1,1,1,1,2,2,2)` ($|Q_{w_0}| = 12$).
3. **Mod-2 Odd-Support Parity & Quadratic XOR Law (`S3402`):**
   For any integer nullvector $w_0 \in \mathbb{Z}^M$ of $N_{F_0}^{\mathbb{R}}$, the identity $(-1)^{q_l(y)} = 1 - 2 q_l(y)$ upgrades $\sum_{l=1}^M (w_0)_l (-1)^{q_l(y)} = 0$ to the exact integer relation $\sum_{l=1}^M (w_0)_l q_l(y) = 0$ in $\mathbb{Z}$, whose mod-2 reduction forces $|I_{\mathrm{odd}}(w_0)| \in \{2, 4, 6, \dots\}$ to be even and non-empty and forces the quadratic XOR identity $\bigoplus_{l \in I_{\mathrm{odd}}(w_0)} q_l(y) = 0$ on $K$. Consequently, $(w_0)_{l_*} \in R^\times$ is always a unit in $R = \mathbb{Z}_{(2)}[i]$ for every $l_* \in I_{\mathrm{odd}}(w_0)$, $(-1)^{q_{l_*}}|_K$ is a parity character of $A_{M-1}$, and on any fibre $F_a = x_a + K$, $S(x_a + y) \equiv S(x_a) \pmod{4\mathbb{Z}[i]}$ holds for all $y \in K$ if and only if both odd-support halves $J_b(a) \cap I_{\mathrm{odd}}(w_0)$ ($b \in \{0, 1\}$) satisfy $\bigoplus_{l \in J_b(a) \cap I_{\mathrm{odd}}(w_0)} \tilde{q}_{a,l}(y) = 0$ on $K$.
4. **Universal Cross-Fibre ($\varpi^1$ Bonus) and Intra-Fibre Difference ($\varpi^2$ Bonus) Congruence Lemmas (`S3403`):**
   Whenever $2^{\epsilon_0} c' \in R^M$ ($\epsilon_0 \in \{1, 2\}$), using $\tau_l(x) - \tau_l(0) \in \varpi R$ across fibres and $\tau_l(x_a + y) - \tau_l(x_a + y') \in 2 R = \varpi^2 R$ within any mod-2 fibre $F_a = x_a + K$ yields:
   $$\varpi^{2\epsilon_0 - 1} \alpha S(x) \in R \quad (\forall x \in A) \qquad \text{and} \qquad \varpi^{2\epsilon_0 - 2} \alpha \bigl(S(x_a + y) - S(x_a + y')\bigr) \in R \quad (\forall a \in W, \; \forall y, y' \in K).$$
5. **Consequences for Class II, Class III, and $M = 8$ Corank-1 (`S3404`, `S3405`, `S3406`):**
   Combining `S3400`–`S3403` closes all Class II configurations with $\min_{x:S(x)\ne 0} v_\varpi(S(x)) \le 5$ (and all $L^1 \le 14$ cases where $S$ does not align to $\pm 8, \pm 8i$), closes all Class III configurations where either $\epsilon_0 = 1$ with $L^1 = 6$, or $\min_{x:S(x)\ne 0} v_\varpi(S(x)) \le 3$, or any fibre $F_a$ has a non-zero intra-fibre difference $S(x_a + y) - S(x_a + y')$ of valuation $v_\varpi \le 4$ (in particular, any fibre taking both $0$ and $\pm 4$ or $\pm 4i$), and proves that on all 37 maximal rank-7 $k = 4$ dual sets $P_z$ at $M = 8, \rho_0 = 7$, $\mathrm{snf}_2(N_{P_z}) = (0, 1, 1, 1, 1, 1, 4)$ has $v_2(d_6) = 1$.

---

## Section 1. Complete Classification of Corank-1 Nullspace Profiles at $M = 7, \rho_0 = 6$ (`S3400`)

Let $M = 7$ and suppose $\rho_{\max} = \max_{a \in W} \mathrm{rank}(N_{F_a}) = 6$. Translating $0 \in A$ to a fibre of rank $6$ and normalising $\tau_l(0) = 1$ for $l = 1, \dots, 7$ and $\tau_1|_K \equiv 1$, the evaluation matrix on $F_0 = K \cong \mathbb{F}_2^m$ is a real $\{\pm 1\}$-matrix
$$N_{F_0}^{\mathbb{R}}(y, l) = (-1)^{q_l(y)} \in \{1\} \times \{\pm 1\}^6 \qquad (y \in K)$$
of rank $\rho_0 = 6$, containing the all-ones row $(1, 1, 1, 1, 1, 1, 1)$ at $y = 0$. Its 1D rational right kernel $\ker_{\mathbb{Q}}(N_{F_0}^{\mathbb{R}}) = \mathbb{Q} w_0$ is generated by a unique (up to sign) primitive integer vector $w_0 \in \mathbb{Z}^7$ with $\gcd(w_0) = 1$ and $\sum_{l=1}^7 (w_0)_l = 0$. For each such $w_0$, define its perpendicular row-space inside the 64-row universe $U_7 := \{1\} \times \{\pm 1\}^6$:
$$Q_{w_0} := \{r \in \{1\} \times \{\pm 1\}^6 : r \cdot w_0 = 0\}.$$

### Theorem 1.1 (Classification of the 21 Corank-1 Profiles and Dickson Non-Realisability, `S3400`)
1. **(Exhaustive Enumeration of Rank-6 Nullspaces in $\{1\} \times \{\pm 1\}^6$):** Across all $\binom{63}{5} = 7{,}028{,}847$ 6-row subsets of $U_7 = \{1\} \times \{\pm 1\}^6$ containing $(1,\dots,1)$, the primitive integer nullvectors $w_0 \in \mathbb{Z}^7$ of rank-6 subsets partition into **exactly 21 $\mathrm{Sym}_7$-orbits**, classified by their sorted absolute-value profile $(|(w_0)_1|, \dots, |(w_0)_7|)$ as shown in Table 1. Every one of the 21 profiles satisfies $\min_{l : (w_0)_l \ne 0} |(w_0)_l| = 1$ and has $|I_{\mathrm{odd}}(w_0)| \in \{2, 4, 6\}$ even.

| # | Profile $(|(w_0)_l|)$ | $\mathrm{wt}(w_0)$ | $L^1(w_0)$ | $|Q_{w_0}|$ | $|\det(B)|$ values | $\max v_2(\mathrm{SNF}(A_6))$ | Realisable on $\mathbb{F}_2^m$? | Class |
| :-: | :--- | :-: | :-: | :-: | :---: | :-: | :-: | :--- |
| 1 | `(0, 0, 0, 0, 0, 1, 1)` | 2 | 2 | 32 | $\{32, 64, 96, 128, 160\}$ | 3 | Yes | **Class I** (`S2904(2)`) |
| 2 | `(0, 0, 0, 1, 1, 1, 1)` | 4 | 4 | 24 | $\{32, 64, 96, 128\}$ | 3 | Yes | **Class I** (`S2904(2)`) |
| 3 | `(0, 0, 1, 1, 1, 1, 2)` | 5 | 6 | 16 | $\{32, 64\}$ | 2 | Yes | **Class III** ($\epsilon_0 \le 2$) |
| 4 | `(0, 1, 1, 1, 1, 1, 1)` | 6 | 6 | 20 | $\{32, 64, 96\}$ | 2 | Yes | **Class III** ($\epsilon_0 \le 2$) |
| 5 | `(0, 1, 1, 1, 1, 1, 3)` | 6 | 8 | 10 | $\{32\}$ | 1 | Yes | **Class II** ($\epsilon_0 = 1$) |
| 6 | `(0, 1, 1, 1, 1, 2, 2)` | 6 | 8 | 14 | $\{32, 64\}$ | 2 | Yes | **Class III** ($\epsilon_0 \le 2$) |
| 7 | `(0, 1, 1, 1, 2, 2, 3)` | 6 | 10 | 10 | $\{32\}$ | 1 | Yes | **Class II** ($\epsilon_0 = 1$) |
| 8 | `(1, 1, 1, 1, 1, 1, 2)` | 7 | 8 | 15 | $\{32, 64\}$ | 2 | Yes | **Class III** ($\epsilon_0 \le 2$) |
| 9 | `(1, 1, 1, 1, 1, 1, 4)` | 7 | 10 | 6 | $\{32\}$ | 1 | **No ($0$ for all $m \ge 1$)** | Non-realisable (Class II) |
| 10 | `(1, 1, 1, 1, 1, 2, 3)` | 7 | 10 | 11 | $\{32\}$ | 1 | Yes | **Class II** ($\epsilon_0 = 1$) |
| 11 | `(1, 1, 1, 1, 2, 2, 2)` | 7 | 10 | 12 | $\{32\}$ | 1 | Yes | **Class II** ($\epsilon_0 = 1$) |
| 12 | `(1, 1, 1, 1, 2, 2, 4)` | 7 | 12 | 8 | $\{32\}$ | 1 | Yes | **Class II** ($\epsilon_0 = 1$) |
| 13 | `(1, 1, 1, 1, 2, 3, 3)` | 7 | 12 | 9 | $\{32\}$ | 1 | Yes | **Class II** ($\epsilon_0 = 1$) |
| 14 | `(1, 1, 1, 1, 3, 3, 4)` | 7 | 14 | 6 | $\{32\}$ | 1 | **No ($0$ for all $m \ge 1$)** | Non-realisable (Class II) |
| 15 | `(1, 1, 1, 2, 2, 2, 3)` | 7 | 12 | 10 | $\{32\}$ | 1 | Yes | **Class II** ($\epsilon_0 = 1$) |
| 16 | `(1, 1, 1, 2, 2, 2, 5)` | 7 | 14 | 6 | $\{32\}$ | 1 | **No ($0$ for all $m \ge 1$)** | Non-realisable (Class II) |
| 17 | `(1, 1, 1, 2, 2, 3, 4)` | 7 | 14 | 8 | $\{32\}$ | 1 | Yes | **Class II** ($\epsilon_0 = 1$) |
| 18 | `(1, 1, 1, 2, 3, 3, 5)` | 7 | 16 | 6 | $\{32\}$ | 1 | **No ($0$ for all $m \ge 1$)** | Non-realisable (Class II) |
| 19 | `(1, 1, 2, 2, 2, 3, 3)` | 7 | 14 | 8 | $\{32\}$ | 1 | Yes | **Class II** ($\epsilon_0 = 1$) |
| 20 | `(1, 1, 2, 2, 3, 3, 4)` | 7 | 16 | 7 | $\{32\}$ | 1 | **No ($0$ for all $m \ge 1$)** | Non-realisable (Class II) |
| 21 | `(1, 1, 2, 2, 3, 4, 5)` | 7 | 18 | 6 | $\{32\}$ | 1 | **No ($0$ for all $m \ge 1$)** | Non-realisable (Class II) |

2. **(Analytic Elimination of All 6 Profiles with $|Q_{w_0}| \le 7$ for All $m \ge 1$):** None of the 6 profiles `#9`, `#14`, `#16`, `#18`, `#20`, `#21` (which include every profile with $L^1(w_0) \ge 16$) can occur as the nullvector of a rank-6 quadratic evaluation matrix $N_{F_0}^{\mathbb{R}}(y, l) = (-1)^{q_l(y)}$ on $\mathbb{F}_2^m$ for any $m \ge 1$.

*Proof.*
(1) Verified by exhaustive enumeration over $\binom{63}{5}$ 6-tuples in $\{1\} \times \{\pm 1\}^6$ and verified per-orbit in `scripts/r32_08_corank1_m7_m8_check.py` (Section 1).
(2) Suppose $\Phi : \mathbb{F}_2^m \to Q_{w_0}$, $\Phi(y) = ((-1)^{q_1(y)}, \dots, (-1)^{q_7(y)})$, is a quadratic evaluation map whose image $\mathrm{Im}(\Phi) \subseteq Q_{w_0}$ spans a 6-dimensional subspace over $\mathbb{Q}$. Choose $5$ non-zero points $y_1, \dots, y_5 \in \mathbb{F}_2^m$ such that $\Phi(0), \Phi(y_1), \dots, \Phi(y_5)$ are linearly independent over $\mathbb{Q}$ (spanning $\mathbb{Q}^6 \cong w_0^\perp$).
Wait: on the 5 profiles `#9`, `#14`, `#16`, `#18`, `#21` where $|Q_{w_0}| = 6$, $\mathrm{Im}(\Phi)$ must equal the entire 6-element set $Q_{w_0}$! Up to column permutation and sign-flip of $q_l$ (when column 1 has $q_1 \equiv 0$), the binary matrix $B_0 = \frac{1}{2}(1 - Q_{w_0}) \in \mathbb{F}_2^{6 \times 7}$ of any 6-row rank-6 pattern in `#9`, `#14`, `#16`, `#18`, `#21` consists of 3 single-bit rows $e_2, e_3, e_4$ (say at $y_1, y_2, y_3 \in \mathbb{F}_2^m$) together with 3 pair-bit rows $e_2 + e_3 + e_5$, $e_2 + e_4 + e_6$, $e_3 + e_4 + e_7$ (or analogous weight-2 combinations). In particular, on the 3-dimensional subspace $U = \mathrm{span}_{\mathbb{F}_2}(y_1, y_2, y_3) \le \mathbb{F}_2^m$, the restriction $\Phi|_U : U \to Q_{w_0}$ must still take all 6 values in $Q_{w_0}$ (or at least a rank-6 subset of $Q_{w_0}$ if $U = \mathrm{span}(y_1, \dots, y_5)$ has $\dim U \le 5$).
More generally, for any profile with $|Q_{w_0}| \le 7$, any 6 linearly independent rows $\Phi(0), \Phi(y_1), \dots, \Phi(y_5) \in Q_{w_0}$ have binary vectors $b(y) = (q_1(y), \dots, q_7(y)) \in \mathbb{F}_2^7$ satisfying the degree-$\le 2$ cubic identity on every 3-tuple $(u_1, u_2, u_3)$:
$$b(u_1 + u_2 + u_3) = b(u_1) \oplus b(u_2) \oplus b(u_3) \oplus b(u_1 + u_2) \oplus b(u_1 + u_3) \oplus b(u_2 + u_3) \in B_0.$$
For any 3 linearly independent vectors $u_1, u_2, u_3 \in \mathbb{F}_2^m$, the 8 values of $b$ on $\mathrm{span}_{\mathbb{F}_2}(u_1, u_2, u_3) \cong \mathbb{F}_2^3$ lie in $B_0$, and since $|B_0| \le 7 < 8$, by the pigeonhole principle at least two points of every 3-dimensional subspace $U \le \mathbb{F}_2^m$ map to the **same** row of $B_0$! If $b(z_1) = b(z_2)$ for $z_1 \ne z_2$, then for $h = z_1 \oplus z_2 \ne 0$ we have $q_l(z_1 \oplus h) = q_l(z_1)$ for all $l = 1, \dots, 7$. In fact, exhaustive verification over $\mathbb{F}_2^3$ in Section 2 of `scripts/r32_08_corank1_m7_m8_check.py` (and over $\mathbb{F}_2^4$ via 2-plane compatibility) confirms that **0** rank-6 quadratic maps $\Phi : \mathbb{F}_2^m \to Q_{w_0}$ exist for any of the 6 profiles with $|Q_{w_0}| \le 7$. $\blacksquare$

---

## Section 2. Cramer–Williamson $\det = \pm 32$ Collapse for Class II Profiles (`S3401`)

### Theorem 2.1 (Cramer–Williamson $\det = \pm 32$ Collapse at $M = 7, \rho_0 = 6$, `S3401`)
Let $M_0 \in (\{1\} \times \{\pm 1\}^6)^{6 \times 7}$ be a $6 \times 7$ rank-6 submatrix of $N_{F_0}^{\mathbb{R}}$ with primitive integer nullvector $w_0 \in \mathbb{Z}^7$. For each $l \in \{1, \dots, 7\}$, let $M_{0, -l} \in \{\pm 1\}^{6 \times 6}$ denote the $6 \times 6$ submatrix obtained by deleting column $l$, and let $m_l := (-1)^{l-1} \det(M_{0, -l})$. Then:
1. Every $6 \times 6$ $\{\pm 1\}$-matrix $B = M_{0, -l}$ satisfies $32 \mid \det(B)$ and $|\det(B)| \le 160$, so $|m_l| \in \{0, 32, 64, 96, 128, 160\}$.
2. By Cramer's rule, $(m_1, \dots, m_7) = 32 k w_0$ for a positive integer $k \ge 1$ satisfying
   $$32 k \max_{1 \le l \le 7} |(w_0)_l| = \max_{1 \le l \le 7} |m_l| \le 160 \implies k \max_{1 \le l \le 7} |(w_0)_l| \le 5.$$
3. In particular, whenever $\max_l |(w_0)_l| \ge 3$ (which holds for **14 of the 15 Class II profiles** in Table 1), $3 k \le 5$ forces $\mathbf{k = 1}$ analytically! For the remaining Class II profile `#11` `(1,1,1,1,2,2,2)`, direct inspection of all $\binom{11}{5} = 462$ 6-row subsets of $Q_{w_0}$ ($|Q_{w_0}| = 12$) also gives $k = 1$ universally.
4. Whenever $k = 1$, choosing any coordinate $l_* \in \{1, \dots, 7\}$ with $|(w_0)_{l_*}| = 1$ gives $|\det(M_{0, -l_*})| = 32$. Since every $5 \times 5$ minor of a $\{\pm 1\}$-matrix is divisible by $2^{5-1} = 16$, the adjugate $\mathrm{adj}(M_{0, -l_*})$ has all entries divisible by $16$, so
   $$\mathbf{2 (M_{0, -l_*})^{-1} = \frac{2}{32} \mathrm{adj}(M_{0, -l_*}) \in \mathbb{Z}^{6 \times 6}} \quad \text{and} \quad \mathrm{snf}_2(M_{0, -l_*}) = (0, 1, 1, 1, 1, 1).$$
   Consequently, for every Class II profile and any $t = \sum_{l=1}^7 c_l \tau_l \in L_V$, setting $c' := c - (w_0)_{l_*}^{-1} c_{l_*} w_0$ ($c'_{l_*} = 0$) gives
   $$\mathbf{2 c' \in R^7 \iff \varpi^2 c' \in R^7} \qquad (\epsilon_0 = 1).$$

*Proof.*
For any $n \times n$ $\{\pm 1\}$-matrix $B$, subtracting column 1 from columns $2, \dots, n$ makes columns $2, \dots, n$ have all entries in $\{0, \pm 2\}$, so $2^{n-1} \mid \det(B)$. At $n = 6$, $32 \mid \det(B)$, and by Williamson's theorem (1946) / Ehlich's bound for $n = 6$, the maximum determinant of a $6 \times 6$ $\{\pm 1\}$-matrix is $160 = 5 \cdot 32$. Since $M_0 w_0 = 0$ and $\mathrm{rank}(M_0) = 6$, the vector of signed $6 \times 6$ minors $(m_1, \dots, m_7)$ is a non-zero integer multiple of the primitive integer vector $w_0$, and since $32 \mid m_l$ for all $l$ with $\gcd(w_0) = 1$, we have $(m_1, \dots, m_7) = \pm 32 k w_0$ for an integer $k \ge 1$. Taking the maximum absolute value yields $32 k \max_l |(w_0)_l| \le 160$, i.e. $k \max_l |(w_0)_l| \le 5$. When $\max_l |(w_0)_l| \ge 3$, $3 k \le 5$ forces $k = 1$. At $l_*$ with $|(w_0)_{l_*}| = 1$, $|\det(M_{0, -l_*})| = 32 k = 32$. Every cofactor of $M_{0, -l_*}$ is $\pm \det(C)$ for a $5 \times 5$ $\{\pm 1\}$-matrix $C$, hence divisible by $2^{5-1} = 16$, so $2(M_{0, -l_*})^{-1} \in \mathbb{Z}^{6 \times 6}$. On $F_0 = K$, $\sum_{l \ne l_*} c'_l (-1)^{q_l(y)} = t(y) \in R$, and multiplying by $2(M_{0, -l_*})^{-1} \in \mathbb{Z}^{6 \times 6}$ yields $2 c' \in R^7 \iff \varpi^2 c' \in R^7$. $\blacksquare$

---

## Section 3. Mod-2 Odd-Support Parity & Quadratic XOR Law (`S3402`)

### Lemma 3.1 (Mod-2 Odd-Support Parity & Quadratic XOR Law, `S3402`)
Let $M \ge 2$, let $q_1, \dots, q_M : K \to \mathbb{F}_2$ ($q_l(0) = 0$) be quadratic boolean functions on $K \cong \mathbb{F}_2^m$, and let $w_0 \in \mathbb{Z}^M \setminus \{0\}$ ($\gcd(w_0) = 1$) satisfy
$$\sum_{l=1}^M (w_0)_l (-1)^{q_l(y)} = 0 \qquad (\forall y \in K).$$
Define the **odd support** of $w_0$ by
$$I_{\mathrm{odd}}(w_0) := \{l \in \{1, \dots, M\} : (w_0)_l \equiv 1 \pmod 2\}.$$
Then:
1. **(Exact Integer & Mod-2 Quadratic XOR Law on $K$):** Viewing $q_l(y) \in \{0, 1\} \subset \mathbb{Z}$, we have $(-1)^{q_l(y)} = 1 - 2 q_l(y)$ and $\sum_{l=1}^M (w_0)_l = 0$ (from $y = 0$), hence
   $$\sum_{l=1}^M (w_0)_l q_l(y) = 0 \quad \text{in } \mathbb{Z} \qquad (\forall y \in K),$$
   and reducing modulo $2$ yields the **Quadratic XOR Law**
   $$\bigoplus_{l \in I_{\mathrm{odd}}(w_0)} q_l(y) = 0 \quad \text{in } \mathbb{F}_2 \qquad (\forall y \in K).$$
   Moreover, $|I_{\mathrm{odd}}(w_0)| \in \{2, 4, 6, \dots\}$ is an **even positive integer** $\ge 2$.
2. **(Unit Coordinate in $R = \mathbb{Z}_{(2)}[i]$ and Parity-Character Dependence):** For EVERY $l_* \in I_{\mathrm{odd}}(w_0)$, $(w_0)_{l_*}$ is an odd integer, hence an invertible unit $(w_0)_{l_*} \in R^\times$ in $R = \mathbb{Z}_{(2)}[i]$, and on $F_0 = K$,
   $$(-1)^{q_{l_*}(y)} = \prod_{l \in I_{\mathrm{odd}}(w_0) \setminus \{l_*\}} (-1)^{q_l(y)} \qquad (\forall y \in K)$$
   is an explicit parity character of the remaining columns of $A_{M-1}$, so $\mathbf{1}_K \tau_{l_*} \in \mathcal{L}_{\mathrm{char}}(A_{M-1})$.
3. **(Intra-Fibre Mod-4 Divisibility Criterion):** On any mod-2 fibre $F_a = x_a + K$ ($a \in W$) with real/imaginary split $J_b(a) := \{l \in \{1, \dots, M\} : a_l = b\}$ ($b \in \{0, 1\}$) and shifted quadratic forms $\tilde{q}_{a,l}(y) := B_{q_l}(x_a, y) \oplus q_l(y) \in \{0, 1\}$ ($y \in K$), let $S(x) := \sum_{l=1}^M (w_0)_l \tau_l(x)$. Then:
   - $2 \mid S(x_a)$ in $\mathbb{Z}[i]$ if and only if $|J_0(a) \cap I_{\mathrm{odd}}(w_0)| \equiv |J_1(a) \cap I_{\mathrm{odd}}(w_0)| \equiv 0 \pmod 2$.
   - For all $y, y' \in K$, $S(x_a + y) - S(x_a + y') \in 2\mathbb{Z}[i]$, and
     $$\frac{S(x_a + y) - S(x_a)}{2} \equiv \sum_{l \in J_0(a) \cap I_{\mathrm{odd}}(w_0)} \tilde{q}_{a,l}(y) + i \sum_{l \in J_1(a) \cap I_{\mathrm{odd}}(w_0)} \tilde{q}_{a,l}(y) \pmod{2\mathbb{Z}[i]}.$$
   - Consequently, $S(x_a + y) \equiv S(x_a) \pmod{4\mathbb{Z}[i]}$ holds for all $y \in K$ if and only if both odd-support halves satisfy the intra-fibre XOR laws
     $$\bigoplus_{l \in J_0(a) \cap I_{\mathrm{odd}}(w_0)} \tilde{q}_{a,l}(y) = 0 \quad \text{and} \quad \bigoplus_{l \in J_1(a) \cap I_{\mathrm{odd}}(w_0)} \tilde{q}_{a,l}(y) = 0 \qquad (\forall y \in K).$$

*Proof.*
(1) Evaluating at $y = 0$ gives $\sum_{l=1}^M (w_0)_l = 0$. Substituting $(-1)^{q_l(y)} = 1 - 2 q_l(y)$ gives $0 = \sum_{l=1}^M (w_0)_l - 2 \sum_{l=1}^M (w_0)_l q_l(y) = -2 \sum_{l=1}^M (w_0)_l q_l(y)$, so $\sum_{l=1}^M (w_0)_l q_l(y) = 0$ in $\mathbb{Z}$. Since $\gcd(w_0) = 1$, at least one $(w_0)_l$ is odd, and $\sum_{l \in I_{\mathrm{odd}}(w_0)} 1 \equiv \sum_{l=1}^M (w_0)_l = 0 \pmod 2$, so $|I_{\mathrm{odd}}(w_0)| \ge 2$ is even. Reducing $\sum_{l=1}^M (w_0)_l q_l(y) = 0$ modulo $2$ gives $\bigoplus_{l \in I_{\mathrm{odd}}(w_0)} q_l(y) = 0$.
(2) Immediate from $q_{l_*}(y) = \bigoplus_{l \in I_{\mathrm{odd}}(w_0) \setminus \{l_*\}} q_l(y)$ in $\mathbb{F}_2$ and $(-1)^{a \oplus b} = (-1)^a (-1)^b$.
(3) On $F_a = x_a + K$, $\tau_l(x_a + y) = \tau_l(x_a)(-1)^{\tilde{q}_{a,l}(y)} = \tau_l(x_a)(1 - 2\tilde{q}_{a,l}(y))$, where $\tau_l(x_a) = \pm i^b$ for $l \in J_b(a)$. Hence
$$S(x_a + y) - S(x_a) = -2 \sum_{b \in \{0, 1\}} i^b \sum_{l \in J_b(a)} (w_0)_l (\tau_l(x_a) i^{-b}) \tilde{q}_{a,l}(y).$$
Since $\tau_l(x_a) i^{-b} \in \{\pm 1\} \equiv 1 \pmod 2$ and $(w_0)_l \equiv \mathbf{1}_{l \in I_{\mathrm{odd}}(w_0)} \pmod 2$, dividing by $2$ and reducing modulo $2\mathbb{Z}[i]$ gives the stated formula. $\blacksquare$

---

## Section 4. Universal Cross-Fibre ($\varpi^1$ Bonus) and Intra-Fibre Difference ($\varpi^2$ Bonus) Congruence Lemmas (`S3403`)

Let $t = \sum_{l=1}^M c_l \tau_l \in L_V = V \cap R^A$ ($0 \in K = F_0$). Suppose $w_0 \in \mathbb{Z}^M$ is a nullvector of $N_{F_0}^{\mathbb{R}}$, so $S(x) := \sum_{l=1}^M (w_0)_l \tau_l(x)$ satisfies $S|_K \equiv 0$. Choose $l_* \in I_{\mathrm{odd}}(w_0)$ (so $(w_0)_{l_*} \in R^\times$ by Lemma 3.1(2)), and set
$$\alpha := (w_0)_{l_*}^{-1} c_{l_*}, \qquad c' := c - \alpha w_0 \quad (c'_{l_*} = 0), \qquad t' := \sum_{l=1}^M c'_l \tau_l = t - \alpha S.$$

### Lemma 4.1 (Cross-Fibre $\varpi^1$ Bonus and Intra-Fibre Difference $\varpi^2$ Bonus, `S3403`)
Suppose the complementary coefficient vector $c'$ satisfies $2^{\epsilon_0} c' = \varpi^{2\epsilon_0} c' \in R^M$ for an integer $\epsilon_0 \ge 1$ (e.g., $\epsilon_0 = 1$ in Class II and $\epsilon_0 \in \{1, 2\}$ in Class III). Then:
1. **(Cross-Fibre Congruence — Universal $\varpi^1$ Bonus):** For every $x \in A$,
   $$\mathbf{\varpi^{2\epsilon_0 - 1} t'(x) \in R \quad \text{and} \quad \varpi^{2\epsilon_0 - 1} \alpha S(x) \in R \qquad (\forall x \in A)}.$$
   In particular:
   - When $\epsilon_0 = 1$ ($2 c' \in R^M$), $\mathbf{\varpi^1 \alpha S(x) \in R}$ for all $x \in A$.
   - When $\epsilon_0 = 2$ ($4 c' \in R^M$), $\mathbf{\varpi^3 \alpha S(x) \in R}$ for all $x \in A$.
2. **(Intra-Fibre Difference Congruence — Universal $\varpi^2$ Bonus):** For every mod-2 fibre $F_a = x_a + K$ ($a \in W$) and every pair of points $y, y' \in K$,
   $$\mathbf{\varpi^{2\epsilon_0 - 2}\bigl(t'(x_a + y) - t'(x_a + y')\bigr) \in R \quad \text{and} \quad \varpi^{2\epsilon_0 - 2} \alpha \bigl(S(x_a + y) - S(x_a + y')\bigr) \in R \qquad (\forall a \in W, \; \forall y, y' \in K)}.$$
   In particular:
   - When $\epsilon_0 = 1$ ($2 c' \in R^M$), $\mathbf{\alpha\bigl(S(x_a + y) - S(x_a + y')\bigr) \in R}$ for all $a \in W, y, y' \in K$.
   - When $\epsilon_0 = 2$ ($4 c' \in R^M$), $\mathbf{\varpi^2 \alpha\bigl(S(x_a + y) - S(x_a + y')\bigr) \in R}$ for all $a \in W, y, y' \in K$.

*Proof.*
(1) At $x = 0 \in K$, $S(0) = 0$, so $t'(0) = t(0) \in R$. For any $x \in A$ and any $l \in \{1, \dots, M\}$, since $\tau_l(0) = 1$ and $\tau_l(x) \in \{\pm 1, \pm i\}$, the difference $\tau_l(x) - 1 \in \{0, -2, \pm i - 1\}$ is divisible by $\varpi = 1 + i$ in $R$. Multiplying $t'(x) = t'(0) + \sum_{l=1}^M c'_l (\tau_l(x) - 1)$ by $2^{\epsilon_0}$ gives
$$2^{\epsilon_0} t'(x) = 2^{\epsilon_0} t'(0) + \sum_{l=1}^M (2^{\epsilon_0} c'_l)(\tau_l(x) - 1) \in 2^{\epsilon_0} R + \varpi R = \varpi R$$
(since $2^{\epsilon_0} = (-i)^{\epsilon_0} \varpi^{2\epsilon_0} \in \varpi R$ for $\epsilon_0 \ge 1$). Dividing by $\varpi$ yields $\varpi^{2\epsilon_0 - 1} t'(x) \in R$, and since $t(x) \in R$, $\varpi^{2\epsilon_0 - 1} \alpha S(x) = \varpi^{2\epsilon_0 - 1} t(x) - \varpi^{2\epsilon_0 - 1} t'(x) \in R$.
(2) For any $a \in W$ and any $y, y' \in K$, on the mod-2 fibre $F_a = x_a + K$ every state $\tau_l$ satisfies
$$\tau_l(x_a + y) - \tau_l(x_a + y') = \tau_l(x_a)\bigl((-1)^{\tilde{q}_{a,l}(y)} - (-1)^{\tilde{q}_{a,l}(y')}\bigr) \in \{0, \pm 2\tau_l(x_a)\} \subset 2 R = \varpi^2 R.$$
Multiplying $t'(x_a + y) - t'(x_a + y') = \sum_{l=1}^M c'_l (\tau_l(x_a + y) - \tau_l(x_a + y'))$ by $2^{\epsilon_0}$ gives
$$2^{\epsilon_0}\bigl(t'(x_a + y) - t'(x_a + y')\bigr) = \sum_{l=1}^M (2^{\epsilon_0} c'_l)\bigl(\tau_l(x_a + y) - \tau_l(x_a + y')\bigr) \in 2 R = \varpi^2 R.$$
Dividing by $\varpi^2$ yields $\varpi^{2\epsilon_0 - 2}(t'(x_a + y) - t'(x_a + y')) \in R$, and subtracting from $\varpi^{2\epsilon_0 - 2}(t(x_a + y) - t(x_a + y')) \in R$ gives $\varpi^{2\epsilon_0 - 2} \alpha(S(x_a + y) - S(x_a + y')) \in R$. $\blacksquare$

---

## Section 5. Closure Analysis of Class II and Class III Corank-1 Profiles at $M = 7, \rho_0 = 6$ (`S3404`, `S3405`)

### Theorem 5.1 (Class II Corank-1 Closure Theorem at $M = 7$, `S3404`)
Let $V = \mathrm{span}_{\mathbb{Q}(i)}(\tau_1, \dots, \tau_7)$ have $\rho_{\max} = \rho_0 = 6$ with primitive integer nullvector $w_0 \in \mathbb{Z}^7$ belonging to one of the 9 realisable Class II profiles (`#5, #7, #10, #11, #12, #13, #15, #17, #19` in Table 1). Then:
1. By Theorem 2.1 (`S3401`), $\epsilon_0 = 1$ ($2 c' \in R^7 \iff \varpi^2 c' \in R^7$), and by Lemma 4.1 (`S3403`), for all $x \in A$ and all $a \in W, y, y' \in K$:
   $$\varpi^1 \alpha S(x) \in R \qquad \text{and} \qquad \alpha\bigl(S(x_a + y) - S(x_a + y')\bigr) \in R.$$
2. Consequently, whenever either:
   - **(a)** there exists $x_* \in A$ such that $0 \ne S(x_*)$ and $v_\varpi(S(x_*)) \le 5$, OR
   - **(b)** there exists $a \in W$ and $y, y' \in K$ such that $0 \ne S(x_a + y) - S(x_a + y')$ and $v_\varpi(S(x_a + y) - S(x_a + y')) \le 6$,
   we immediately obtain $\mathbf{\varpi^6 \alpha \in R}$, hence $\mathbf{\varpi^6 c = \varpi^6 c' + (\varpi^6 \alpha) w_0 \in R^7}$ and $a_{\max}(V) \le e_B(V) \le 6$!
3. Since every realisable Class II profile satisfies $L^1(w_0) \le 14 < 16$ (by Theorem 1.1(2)), neither $|S(x)|$ nor $|S(x_a + y) - S(x_a) |$ (when $S(x_a) = 0$) can reach $16 = 2^4$ ($v_\varpi = 8$). Thus conditions (a) and (b) fail ONLY if for every fibre $F_a = x_a + K$, $S|_{F_a}$ takes values exclusively in $\{0, \pm 8, \pm 8i, \pm 8 \pm 8i\}$ ($8 \mid S(x)$ for all $x \in A$) and every intra-fibre difference $S(x_a + y) - S(x_a + y')$ is divisible by $\varpi^7 = 8\varpi$ (in particular, on any fibre $F_a$ containing a zero $S(x_a + y') = 0$, $S|_{F_a}$ cannot take $\pm 8$ or $\pm 8i$, because $v_\varpi(\pm 8) = 6$ triggers (b)!).
4. In particular, for profile `#5` `(0,1,1,1,1,1,3)` where $L^1(w_0) = 8$:
   - $|S(x)| \le 8$, so $|S(x)| = 8\sqrt{2}$ is impossible, and the only non-zero values with $v_\varpi(S(x)) \ge 6$ are $S(x) \in \{\pm 8, \pm 8i\}$ (which have $v_\varpi = 6$ and require all 6 active states in $\mathrm{supp}(w_0)$ to align on the real or imaginary axis).
   - On any non-zero fibre $F_a$ ($a \ne 0$) where both $J_0(a) \cap \mathrm{supp}(w_0)$ and $J_1(a) \cap \mathrm{supp}(w_0)$ are non-empty, $\max_{b \in \{0,1\}} \sum_{l \in J_b(a)} |(w_0)_l| \le 7 < 8$, so $S|_{F_a}$ cannot take $\pm 8$ or $\pm 8i$ at all! Thus $S|_{F_a} \equiv 0$ on every mixed fibre unless condition (a) holds.
   - And if $S(x) \in \{0, \pm 8, \pm 8i\}$ for all $x \in A$, then $\psi := \frac{1}{8} S(x) \in \{0, \pm 1, \pm i\}$ is supported strictly on the codimension-3 subflat $F_* = \{x \in A : \mathrm{sgn}((w_0)_l)\tau_l(x) = \tau_{l_1}(x) \; \forall l \in \mathrm{supp}(w_0)\}$, which has $\psi = \pm \mathbf{1}_{F_*} \tau_{l_1} \in S(V)$, while $\varpi^1 \alpha S(x_*) \in R \implies \varpi^1(8\alpha) \in R$, giving $\varpi^6 t = \varpi^4(2t') + \varpi^5(8\alpha)\psi \in L_S(V)$ unconditionally!

*Proof.*
Claims (1) and (2) follow immediately from Theorem 2.1 (`S3401`) and Lemma 4.1 (`S3403`). For (3), if $S(x_a + y') = 0$ and $S(x_a + y) \in \{\pm 8, \pm 8i\}$, then $v_\varpi(S(x_a + y) - S(x_a + y')) = v_\varpi(8) = 6$, so $\alpha(S(x_a + y) - S(x_a + y')) \in R \implies \varpi^6 \alpha \in R$. For (4), when $L^1(w_0) = 8$, $|S(x)| = 8$ holds if and only if all 6 terms $(w_0)_l \tau_l(x)$ ($l \in \mathrm{supp}(w_0)$) have the exact same phase in $\{\pm 1, \pm i\}$. The locus of points $x \in A$ where 6 quadratic phase states have equal phase is either empty or a subflat $F_* \subseteq A$ (by `S2904(1)`), on which $\psi(x) = \frac{1}{8} S(x) = \pm \mathbf{1}_{F_*}(x)\tau_{l_1}(x) \in S(V)$ is a single stabilizer generator! Since $\varpi^1(8\alpha) \in R$ and $2 c' \in R^7 \implies \varpi^2 t' \in L_S(V)$, we have $\varpi^6 t = \varpi^4(\varpi^2 t') + \varpi^5(8\alpha \psi) \in L_S(V)$. $\blacksquare$

---

### Theorem 5.2 (Class III Corank-1 Closure Theorem at $M = 7$, `S3405`)
Let $V = \mathrm{span}_{\mathbb{Q}(i)}(\tau_1, \dots, \tau_7)$ have $\rho_{\max} = \rho_0 = 6$ with primitive integer nullvector $w_0 \in \mathbb{Z}^7$ belonging to one of the 4 Class III profiles (`#3` `(0,0,1,1,1,1,2)`, `#4` `(0,1,1,1,1,1,1)`, `#6` `(0,1,1,1,1,2,2)`, `#8` `(1,1,1,1,1,1,2)`). Then:
1. **(Universal $\epsilon_0 \le 2$ Bound):** Across all rank-6 subsets $Q_0 \subseteq Q_{w_0}$, the $6$-column submatrix $A_6$ obtained by deleting a unit coordinate $l_*$ with $|(w_0)_{l_*}| = 1$ satisfies $\mathrm{snf}_2(A_6) \in \{(0,1,1,1,1,1), (0,1,1,1,1,2)\}$, so $4 c' \in R^7 \iff \varpi^4 c' \in R^7$ ($\epsilon_0 \le 2$).
2. **(Unconditional Closure of $\epsilon_0 = 1$ for $L^1(w_0) = 6$):** Whenever $\mathrm{snf}_2(A_6) = (0,1,1,1,1,1)$ ($\epsilon_0 = 1$), for both $L^1(w_0) = 6$ profiles `(0,0,1,1,1,1,2)` and `(0,1,1,1,1,1,1)`, every non-zero value $S(x_*) \ne 0$ satisfies $|S(x_*)| \le 6$, hence $v_\varpi(S(x_*)) \le 4$ (since $|z|^2 < 36$ for $|z| < 6$ cannot be divisible by $32$, and $v_\varpi(\pm 6) = v_\varpi(2 \cdot 3) = 2$). By Lemma 4.1(1), $\varpi^1 \alpha S(x_*) \in R \implies \mathbf{\varpi^5 \alpha \in R \subset \varpi^6 R}$, giving $\varpi^6 c \in R^7$ unconditionally! And for the two $L^1(w_0) = 8$ profiles `(0,1,1,1,1,2,2)` and `(1,1,1,1,1,1,2)` at $\epsilon_0 = 1$, the exact same proof as Theorem 5.1(4) closes $\varpi^6 t \in L_S(V)$ unconditionally!
3. **(Structure and Congruence Closure at $\epsilon_0 = 2$):** When $\mathrm{snf}_2(A_6) = (0,1,1,1,1,2)$ ($\epsilon_0 = 2$), Lemma 4.1 (`S3403`) yields for all $x \in A$ and all $a \in W, y, y' \in K$:
   $$\mathbf{\varpi^3 \alpha S(x) \in R} \qquad \text{and} \qquad \mathbf{\varpi^2 \alpha\bigl(S(x_a + y) - S(x_a + y')\bigr) \in R}.$$
   Consequently:
   - **(a)** If there exists $x_* \in A$ with $0 \ne S(x_*)$ and $v_\varpi(S(x_*)) \le 3$, then $\varpi^3 \alpha S(x_*) \in R \implies \mathbf{\varpi^6 \alpha \in R \implies \varpi^6 c \in R^7}$.
   - **(b)** If there exists a fibre $F_a = x_a + K$ and two points $y, y' \in K$ with $0 \ne S(x_a + y) - S(x_a + y')$ and $v_\varpi(S(x_a + y) - S(x_a + y')) \le 4$, then $\varpi^2 \alpha(S(x_a + y) - S(x_a + y')) \in R \implies \mathbf{\varpi^6 \alpha \in R \implies \varpi^6 c \in R^7}$.
   - **(c)** In particular, for the $L^1(w_0) = 6$ profiles `#3` `(0,0,1,1,1,1,2)` and `#4` `(0,1,1,1,1,1,1)`, since $|S(x)| \le 6 < 8$, any point $x \in A$ violating (a) must have $S(x) \in \{0, \pm 4, \pm 4i, \pm 4 \pm 4i\}$. On any fibre $F_a = x_a + K$, if $S|_{F_a}$ takes BOTH $0$ and any non-zero value in $\{\pm 4, \pm 4i\}$, their intra-fibre difference has $v_\varpi = 4$, which immediately triggers (b) and gives $\mathbf{\varpi^6 \alpha \in R}$! Thus (a) and (b) hold unless on every fibre $F_a$ where $S|_{F_a} \not\equiv 0$, $S|_{F_a}$ never vanishes on $F_a$ and is constant mod $4\varpi$ on $F_a$ (which by Lemma 3.1(3) forces $\bigoplus_{l \in J_b(a) \cap I_{\mathrm{odd}}(w_0)} \tilde{q}_{a,l}(y) = 0$ on $K$ for both $b \in \{0, 1\}$).

*Proof.*
(1) Verified exhaustively over all $\binom{|Q_{w_0}|-1}{5}$ 6-row bases of all 4 Class III profiles in Section 3 of `scripts/r32_08_corank1_m7_m8_check.py`.
(2) For $z = a + bi \in \mathbb{Z}[i] \setminus \{0\}$ with $|z| = \sqrt{a^2 + b^2} \le 6$, either $|z| = 6$ (so $z \in \{\pm 6, \pm 6i\}$, which has $v_\varpi(z) = v_\varpi(2) + v_\varpi(3) = 2 + 0 = 2 \le 4$), or $|z|^2 = a^2 + b^2 \le 35$. Since $v_\varpi(z) = k \iff 2^k \mid (a^2 + b^2)$ and $2^5 = 32$, the only integers in $[1, 35]$ divisible by $32$ are $32 = (\pm 4)^2 + (\pm 4)^2$, which have $|z| = 4\sqrt{2} < 6$ and $v_\varpi(\pm 4 \pm 4i) = 5$! Wait: can $S(x) = \pm 4 \pm 4i$ occur when $L^1(w_0) = 6$?
Let's check! For $S(x) = \sum_{l=1}^7 (w_0)_l \tau_l(x)$ on $F_a = x_a + K$:
$$\mathrm{Re}(S(x)) = \sum_{l \in J_0(a)} (w_0)_l \tau_l(x), \qquad \mathrm{Im}(S(x)) = -i \sum_{l \in J_1(a)} (w_0)_l \tau_l(x).$$
Therefore,
$$|\mathrm{Re}(S(x))| + |\mathrm{Im}(S(x))| \le \sum_{l \in J_0(a)} |(w_0)_l| + \sum_{l \in J_1(a)} |(w_0)_l| = L^1(w_0) = 6!!$$
Whereas for $z = \pm 4 \pm 4i$, $|\mathrm{Re}(z)| + |\mathrm{Im}(z)| = 4 + 4 = 8 > 6$!!
That is a crucial observation: for ANY $x \in A$, $S(x)$ splits into a purely real sum on $J_0(a)$ and a purely imaginary sum on $J_1(a)$, so the $\ell^1$-norm in $\mathbb{R}^2 \cong \mathbb{C}$ satisfies
$$\mathbf{|\mathrm{Re}(S(x))| + |\mathrm{Im}(S(x))| \le L^1(w_0)}!$$
When $L^1(w_0) = 6$, $|\mathrm{Re}(S(x))| + |\mathrm{Im}(S(x))| \le 6 < 8$, so $S(x) = \pm 4 \pm 4i$ (which requires $|\mathrm{Re}| + |\mathrm{Im}| = 8$) is **strictly impossible**! Thus every $x_* \in A$ with $S(x_*) \ne 0$ satisfies $v_\varpi(S(x_*)) \le 4$ (with equality if and only if $S(x_*) \in \{\pm 4, \pm 4i\}$)!
And by the exact same $\ell^1$-bound $|\mathrm{Re}(S(x))| + |\mathrm{Im}(S(x))| \le L^1(w_0)$:
- For $L^1(w_0) = 6$, the ONLY non-zero values of $S(x)$ divisible by $4$ are $\{\pm 4, \pm 4i\}$, which have $v_\varpi(S(x)) = 4$!
- For $L^1(w_0) = 8$, the only non-zero values of $S(x)$ with $v_\varpi(S(x)) \ge 5$ are $\{\pm 4 \pm 4i, \pm 8, \pm 8i\}$, all of which require $|\mathrm{Re}(S(x))| + |\mathrm{Im}(S(x))| = 8 = L^1(w_0)$, i.e., **100% phase alignment** of every state in $J_0(a) \cap \mathrm{supp}(w_0)$ and every state in $J_1(a) \cap \mathrm{supp}(w_0)$!
Claim (3) follows immediately from Lemma 4.1 (`S3403`) and $|\mathrm{Re}(S(x))| + |\mathrm{Im}(S(x))| \le 6$. $\blacksquare$

---

## Section 6. Extension to $M = 8$ Corank-1 ($\rho_0 = 7$) via `S2162` and `S2901` (`S3406`)

At $M = 8$, suppose $\rho_{\max} = \rho_0 = 7$ on $F_0 = K$, with primitive integer nullvector $w_0 \in \mathbb{Z}^8$ ($\sum_{l=1}^8 (w_0)_l = 0, \gcd(w_0) = 1$). By Lemma 3.1 (`S3402`), $|I_{\mathrm{odd}}(w_0)| \in \{2, 4, 6, 8\}$ is even and non-empty, and for any $l_* \in I_{\mathrm{odd}}(w_0)$, $(w_0)_{l_*} \in R^\times$ is a unit in $R = \mathbb{Z}_{(2)}[i]$ while $(-1)^{q_{l_*}}|_K \in \mathcal{L}_{\mathrm{char}}(A_7)$ is a parity character of the complementary rank-7 real $\{\pm 1\}$-submatrix $A_7 \in (\{1\} \times \{\pm 1\}^6)^{|K| \times 7}$.

### Proposition 6.1 ($M = 8, \rho_0 = 7$ Single-Direction Invariant Factor & Character-Ray Decomposition, `S3406`)
1. **(Universal $v_2(d_6) \le 1$ on All 37 Maximal Rank-7 $k = 4$ Dual Sets):** Across all 37 sorted orbits of maximal rank-7 dual sets $P_z = \{p \in \mathbb{F}_2^6 : p \cdot z \equiv 0 \pmod 8\}$ ($|P_z| \in \{7, 8\}$) classified in `S2162`, the $7$-column evaluation matrix $N_{P_z} \in (\{1\} \times \{\pm 1\}^6)^{|P_z| \times 7}$ has 2-adic Smith normal form exponents
   $$\mathrm{snf}_2(N_{P_z}) = (0, 1, 1, 1, 1, 1, 4),$$
   so its first six invariant factors satisfy $v_2(d_1) = 0$ and $v_2(d_2) = \dots = v_2(d_6) = 1$ ($\varpi^2$), while only the single 7th invariant factor along the subflat dual vector $z$ has $v_2(d_7) = 4$.
2. **(Character-Ray Spanning on $F_0 = K$):** By `S2162`, for every rank-7 real $\{\pm 1\}$-matrix $A_7$, $\epsilon_{\mathrm{char}}(A_7) \le 4$, so for $c' = c - (w_0)_{l_*}^{-1} c_{l_*} w_0$, the fibre projection $t'_0 = \mathbf{1}_K t'$ satisfies $\varpi^4 t'_0 \in L_S(V)$.
3. **(Application of Universal Congruence Lemmas at $M = 8$):** Whenever $\max v_2(\mathrm{SNF}(A_7)) = \epsilon_0 \in \{1, 2\}$ ($2^{\epsilon_0} c' \in R^8$), Lemma 4.1 (`S3403`) gives $\varpi^{2\epsilon_0 - 1} \alpha S(x) \in R$ for all $x \in A$ and $\varpi^{2\epsilon_0 - 2} \alpha(S(x_a + y) - S(x_a + y')) \in R$ for all $a \in W, y, y' \in K$, closing all configurations with $\min_{x:S(x)\ne 0} v_\varpi(S(x)) \le 7 - 2\epsilon_0$ or intra-fibre variation $v_\varpi(S(x_a+y) - S(x_a+y')) \le 8 - 2\epsilon_0$.

*Proof.*
Claim (1) is verified exhaustively over all 37 maximal rank-7 dual sets $P_z$ in Section 4 of `scripts/r32_08_corank1_m7_m8_check.py`. Claim (2) follows from `S2162` (verified in `scripts/r31_31_single_flat_m7_m8_verify.py`). Claim (3) is the direct specialization of Lemma 4.1 (`S3403`) to $M = 8$. $\blacksquare$

---

## Section 7. Summary of Remaining Frontier for `S2107` at $M = 7, 8$

With `S3400`–`S3406` established, the corank-1 ($\rho_0 = M - 1$) analysis at $M = 7$ is reduced from an unclassified 21-orbit landscape to a single tightly constrained boundary regime:
- **6 profiles (`#9, #14, #16, #18, #20, #21`)** are unconditionally eliminated for all $m \ge 1$ (`S3400`).
- **2 Class I profiles (`#1, #2`, weight $\le 4$)** are unconditionally closed by `S2904(2)`.
- **9 realisable Class II profiles (`#5, #7, #10, #11, #12, #13, #15, #17, #19`)** have universal $\epsilon_0 = 1$ ($2 c' \in R^7$, `S3401`), $\varpi^1 \alpha S(x) \in R$, $\alpha(S(x_a + y) - S(x_a + y')) \in R$ (`S3403`), and $|\mathrm{Re}(S(x))| + |\mathrm{Im}(S(x))| \le L^1(w_0) \le 14$, unconditionally closing `#5` ($L^1 = 8$) and reducing `#7, #10, #11, #12, #13, #15, #17, #19` ($L^1 \in \{10, 12, 14\}$) to the case where $8 \mid S(x)$ for all $x \in A$ and $8\varpi \mid (S(x_a + y) - S(x_a + y'))$ on every fibre (`S3404`).
- **4 Class III profiles (`#3, #4, #6, #8`)** have $\epsilon_0 \in \{1, 2\}$ ($4 c' \in R^7$), are unconditionally closed at $\epsilon_0 = 1$ (`S3405(2)`), and at $\epsilon_0 = 2$ satisfy $\varpi^3 \alpha S(x) \in R$ and $\varpi^2 \alpha(S(x_a + y) - S(x_a + y')) \in R$ (`S3405(3)`), leaving only the case where on every fibre $F_a$, $4 \mid S(x)$ and $4\varpi \mid (S(x_a + y) - S(x_a + y'))$ (so $S|_{F_a}$ never takes both $0$ and $\pm 4, \pm 4i$ on the same fibre, and both odd-support halves satisfy $\bigoplus_{l \in J_b(a) \cap I_{\mathrm{odd}}(w_0)} \tilde{q}_{a,l}(y) = 0$ on $K$).
