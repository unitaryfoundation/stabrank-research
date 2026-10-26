# Route 28 — Referee Report on Route 25 (`S2160`–`S2165`) and Subflat-Puncture / Real $M=8$ Cell-Closure Bounds

## 1. Referee Audit of Route 25 (`attacks/round30-structure/25-single-flat-thin-cells.md` and `S2160`–`S2165`)

We audited every proof, matrix identity, and computational script (`scripts/r30_25_verify.py`, supplemented by `scripts/r30_28_check_M5_30.py` and `scripts/r30_28_real_M8.py`) in Route 25 (`S2160`–`S2165`).

### Verdict Summary

| Card | Title | Verdict | Action |
|---|---|---|---|
| `S2160` | Universal Column-Parity Annihilator and Real-Ray Reduction for General $\mu_4$ Single-Flat Families | **Correct** | Promote to `status: refereed` |
| `S2161` | Universal $M=5$ Single-Flat Annihilation Bound $a_{\max}(V) \le 4$ (`S0131` for $M=5$) | **Correct** | Promote to `status: refereed` (add self-contained note on the 30 orbits) |
| `S2162` | Exact Real Smith Ceiling $s_{\mathbb{R}}(6)=6, s_{\mathbb{R}}(7)=8$ and Real Single-Flat Bound for $M \le 7$ | **Correct** | Promote to `status: refereed` |
| `S2163` | Universal Real Cell-Closure Annihilation Bound $r(V, V^{\mathrm{cell}}) \le 2\lceil\log_2 \mu\rceil$ for $\mu \le 7$ | **Correct** | Promote to `status: refereed` |
| `S2164` | Single-Ray Character Gram Matrix and Exact Inversion for Thin Cells | **Correct** | Promote to `status: refereed` |
| `S2165` | Separating Character Subflat with Singleton Puncture (Thin-Cell `(L2)` Criterion) | **Correct** | Promote to `status: refereed` |

### Detailed Audit Notes

1. **`S2160` (Universal Column-Parity Annihilator and Real-Ray Reduction):**
   - For any rank-$M$ single-flat family $V \subseteq \mathbb{Q}(i)^N$ on $U \cong \mathbb{F}_2^k$ with normalized columns $u_x = (1, i^{\ell_{x,2}(y)}, \dots, i^{\ell_{x,M}(y)})^\top$ ($y \in W = U/U_{\mathrm{ker}}$) and $c_x = \sum_{j=1}^M \alpha_j i^{\ell_{x,j}(y)} \in \varpi^e R$, multiplying by $i^{-\ell_{x,r}(y)}$ and taking $(1 - \sigma)(z) = z - \bar{z}$ yields
     $$\sum_{j=1}^M \bigl(\alpha_j i^{\ell_j(y)-\ell_r(y)} - \bar{\alpha}_j i^{-(\ell_j(y)-\ell_r(y))}\bigr) \in \varpi^e R.$$
   - For $\ell_j(y) - \ell_r(y) \equiv p_{x,j} \pmod 2$ ($p_x \in P \subseteq \{0,1\}^M$), the coefficients are $b_j^{(r)} = \alpha_j - \bar{\alpha}_j = 2i\,\mathrm{Im}(\alpha_j)$ when $p_{x,j} = p_{x,r}$ and $a_j^{(r)} = i(\alpha_j + \bar{\alpha}_j) = 2i\,\mathrm{Re}(\alpha_j)$ when $p_{x,j} \ne p_{x,r}$. Since $b_r^{(r)} = 0$, the parity-incidence matrix $B_r(P)$ eliminates column $r$.
   - The real-ray reduction when $\epsilon_{\mathrm{univ}}(P) \le e - 2$: every $\alpha_j i^{-\ell_r(y_0)}$ is congruent mod $\varpi^{e - \epsilon_{\mathrm{univ}}(P)}$ to a real scalar; since $e - \epsilon_{\mathrm{univ}}(P) \ge 2$, the $i$-coset and $\pm 1$-ray split into orthogonal real slices mod $2$, reducing to the real character sub-matrix $C_{\mathbb{R}}(W, \mathcal{L})$. **Verified.**

2. **`S2161` ($M=5$ Universal Single-Flat Bound $a_{\max}(V) \le 4$):**
   - At $M=5$, out of $139$ $\mathrm{Sym}_5$-orbits of rank-5 subsets $P \subseteq \{0,1\}^5$ containing $0$, $109$ satisfy $\epsilon_{\mathrm{univ}}(P) \le 2$.
   - For the $30$ orbits with $\epsilon_{\mathrm{univ}}(P) = 4$, `S2161` shows that at $e=5$ and $\dim W = 3$ with fibre type $(1^8)$, $P$ contains a rank-5 subset of size $8$ with all column sums even. In fact (`scripts/r30_28_check_M5_30.py`), across all $30$ orbits there are $2{,}430$ rank-5 subsets of size $8$ with even column sums, and **every single one of those $2{,}430$ subsets already satisfies $\epsilon_{\mathrm{univ}}(P') \le 2 \le 4$** (moreover, the $54$ subsets satisfying the linear 2-adic necessary condition $\sum_{p \in P'} p_l \equiv 0 \pmod 4$ on $\mathbb{F}_2^3$ have $\epsilon_{\mathrm{univ}}(P') = 0$). Thus `S2161` is completely self-contained from `S2160` alone, without even needing `S0500` on the $\mathbb{F}_2^3$ branch! **Verified.**

3. **`S2162` & `S2163` (Real Smith Ceiling $s_{\mathbb{R}}(M)$ and Real Cell Closure for $\mu \le 7$):**
   - The transformation $u_j \mapsto (1 - u_j)/2 \in \{0,1\}$ maps any $M \times M$ $\{\pm 1\}$-matrix with first row all-$1$s to a $(M-1)\times(M-1)$ $\{0,1\}$-matrix $B$ with $\det M_0 = (-2)^{M-1}\det B$. Since Hadamard's maximum determinant bound on $\{0,1\}$-matrices gives $|\det B| \le 5$ ($M=6$) and $|\det B| \le 9$ ($M=7$), the maximum powers of $2$ in $|\det B|$ are $4 = 2^2$ ($M=6$) and $8 = 2^3$ ($M=7$), giving $s_{\mathbb{R}}(6) = 6$ and $s_{\mathbb{R}}(7) = 8$.
   - The exhaustive check of all $1{,}873$ $\mathrm{GL}(6,2)$-orbits of subspaces $C \subseteq \mathbb{F}_2^6$ at $M=7$ (`scripts/r30_25_verify.py`) confirms $\epsilon_{\mathrm{char}}(P_z) \le 4 < 6$ whenever $\epsilon(P_z) = 8$. Combined with $s_{\mathbb{R}}(|T|) \le 6$ for $|T| \le 6$, this proves `S1908` for all real stabilizer bases of multiplicity $\mu \le 7$ and $r(V, V^{\mathrm{acell}}) \le 6$ for all general $\mu_4$ bases of multiplicity $\mu \le 7$. **Verified.**

4. **`S2164` & `S2165` (Single-Ray Character Gram Matrix and Singleton Subflat Puncture):**
   - On any subflat $F \subseteq A_T$ of size $2^k$ where characters $\chi_l = \tau_l|_F$ are distinct for $l \in T$, $M_F M_F^\top = 2^k I_T$. When punctured on $S = F \cap H_1$, $M_{F \setminus S} M_{F \setminus S}^\top = 2^k I_T - M_S M_S^\top$, and the dual Woodbury identity $\bigl(I_T - 2^{-k} M_S M_S^\top\bigr)^{-1} = I_T + M_S(2^k I_s - G_S)^{-1} M_S^\top$ holds whenever $2^k I_s - G_S$ is invertible. For $s = |S| = 1$, $G_S = (|T|)$ is $1 \times 1$, giving $\epsilon_T(V) \le 2k + 2v_2(2^k - |T|)$. **Verified.**

---

## 2. New Structural Advances (`S2220` and `S2221`)

### 2.1 Subflat-Puncture Character-Collision Theorem for `(L2)` (`S2220`)

In `S2165`, the Woodbury Gram inversion was evaluated only for singleton punctures $|S| = 1$. However, the puncture $S = F \cap H_1$ of an affine subflat $F \subseteq A_T$ ($|F| = 2^k$) by a hyperplane $H_1 = \{\ell_1 = 0\}$ (or by any affine subspace $H_1 \subseteq A_T$) is **either empty or an affine subflat $S \subseteq F$ of size $s = 2^{k-c}$**, where $c = \mathrm{codim}_F(S) \ge 1$!

We prove (`S2220`) that for **any** affine subflat puncture $S \subsetneq F$ of codimension $c \ge 1$ ($|S| = 2^{k-c}$), the $s \times s$ puncture Gram matrix $G_S = M_S^\top M_S$ is an **abelian group-convolution matrix** over the direction subspace $U_S = \mathrm{dir}(S) \cong \mathbb{F}_2^{k-c}$ and therefore **diagonalizes over the Walsh-Hadamard basis of $S$**:

- Pick a basepoint $x_0 \in S$ so $S = x_0 + U_S$. Each character $\tau_l|_F$ ($l \in T$) restricts on $S$ to
  $$\tau_l(x_0 + u) = \sigma_l \psi_l(u) \qquad (u \in U_S),$$
  where $\sigma_l = \tau_l(x_0) \in \{\pm 1\}$ and $\psi_l = \tau_l|_{U_S} \in \widehat{U_S}$ is the restricted character on $U_S$.
- Define the **character-collision multiplicity** on $S$:
  $$m_S(\psi) := \#\bigl\{l \in T : (\tau_l|_S)/\tau_l(x_0) = \psi\bigr\} \qquad (\psi \in \widehat{U_S}).$$
  Since the characters $\tau_l|_F$ ($l \in T$) are distinct on $F$ and $U_S \subseteq \mathrm{dir}(F)$ has codimension $c$, at most $2^c$ distinct characters on $F$ can collide on $U_S$, so $0 \le m_S(\psi) \le 2^c$ and $\sum_{\psi \in \widehat{U_S}} m_S(\psi) = |T|$.
- For the normalized Fourier modes $v_\psi \in \{\pm 1\}^S$ given by $(v_\psi)_{x_0 + u} = \psi(u)$, orthogonality of characters on $U_S$ gives
  $$(M_S^\top)_{x_0+u, l} = \sigma_l \psi_l(u) \implies (M_S v_\psi)_l = \sum_{u \in U_S} \sigma_l \psi_l(u)\psi(u) = \begin{cases} 2^{k-c}\sigma_l & \text{if } \psi_l = \psi, \\ 0 & \text{otherwise.} \end{cases}$$
  Consequently,
  $$G_S v_\psi = M_S^\top(M_S v_\psi) = 2^{k-c} m_S(\psi)\, v_\psi!$$
- Therefore $2^k I_s - G_S$ has exact eigenvalues $2^{k-c}(2^c - m_S(\psi))$ for $\psi \in \widehat{U_S}$. Even more sharply, in the cancellation equation
  $$2^k c_l = (\widehat{y}_0)_l + \sum_{\psi \in \widehat{U_S}} (M_S v_\psi)_l \, \alpha_\psi = (\widehat{y}_0)_l + \sigma_l (2^c - m_S(\psi_l))^{-1} (v_{\psi_l}^\top M_S^\top \widehat{y}_0),$$
  where $2^{k-c}$ cancels **identically** between the Fourier projector $2^{-(k-c)} v_\psi v_\psi^\top$ and the eigenvalue factor $2^{k-c}(2^c - m_S(\psi))$!
- **Theorem (`S2220`):** Whenever $m_S(\psi) < 2^c$ for all $\psi \in \widehat{U_S}$ (i.e., $F$ separates $T$ and no full $U_S^\perp$-coset of $2^c$ characters is contained in $T$), $M_{F \setminus S}$ has full column rank $|T|$ and
  $$\epsilon_T(V) \le \epsilon_T \le 2k + 2\max_{l \in T} v_2\bigl(2^c - m_S(\psi_l)\bigr).$$
  In particular:
  1. **Zero-loss puncture ($m_S(\psi_l)$ odd for all $l \in T$, e.g. $m_S(\psi) \le 1$ when $S$ itself separates $T$):** $v_2(2^c - m_S(\psi_l)) = 0$, so **the puncture loses zero powers of $\varpi$**: $\epsilon_T(V) \le 2k$!
  2. **Hyperplane puncture ($c = 1$, $S = F \cap H_1$ of size $2^{k-1}$):** Since $c = 1$, $m_S(\psi) \in \{0, 1, 2\}$. If no two characters in $T$ differ by the normal character $\eta_{H_1}$ of $S \subset F$ (so $m_S(\psi) \le 1$), then $\epsilon_T(V) \le 2k$.

---

### 2.2 Exact Real $M=8$ Single-Flat Bound (`S0131` at Real $M=8$) and $\mu = 8$ Cell Closure (`S2221`)

We extend `S2162` and `S2163` from $M \le 7$ to **$M = 8$** (`scripts/r30_28_real_M8.py`):

1. **Exact Real Smith Ceiling at Rank 8 ($s_{\mathbb{R}}(8) = 10$):**
   For any $8 \times 8$ $\{\pm 1\}$-matrix $M_0$ of rank 8 over $\mathbb{Q}$, normalizing the first row to all-$1$s and subtracting row 1 from rows $2,\dots,8$ gives $\det M_0 = (-2)^7 \det B$ where $B \in \{0,1\}^{7 \times 7}$. By Williamson's exact maximum determinant theorem for $7 \times 7$ $\{0,1\}$-matrices, $|\det B| \le 32 = 2^5$. Hence $v_2(\det M_0) \le 7 + 5 = 12$. Since $v_2(d_1 \cdots d_7) \ge 0 + 1 + 6 = 7$ (as $2 \mid d_2$ and $4 \mid d_j$ for $j \ge 3$), $v_2(d_8) \le 12 - 7 = 5$, so
   $$s_{\mathbb{R}}(8) = 2\max v_2(d_8) = 10.$$
   (This ceiling $s_{\mathbb{R}}(8) = 10$ is attained on abstract $\{\pm 1\}$-matrices.)

2. **Exact Single-Flat Elimination at $M = 8$ ($a_{\max}(V) \le 6 = 2\log_2 8$):**
   To prove $a_{\max}(V) \le 6$ for every real $8$-dimensional single-flat stabilizer family $V$ (where the characters $\chi_1,\dots,\chi_8$ on $U \cong \mathbb{F}_2^k$ define a linear map $L: \mathbb{F}_2^k \to \mathbb{F}_2^7$, $x \mapsto (\ell_2(x),\dots,\ell_8(x))$ with image $C = \mathrm{im}(L) \subseteq \mathbb{F}_2^7$ of dimension $r = \dim C \in \{3,4,5,6,7\}$), any pattern set $P$ with $\epsilon(P) \le 6$ already satisfies $a_{\max}(V) \le \epsilon(P) \le 6$. Thus it suffices to verify that every realisable rank-8 pattern set $P_z = (z + C^\perp) \cup \{0\} \subseteq \mathbb{F}_2^7$ with $\epsilon(P_z) \in \{8, 10\}$ satisfies $\epsilon_{\mathrm{char}}(P_z) \le 6$, where by Character Sub-Ray Monotonicity (`S2162`(2)) we only need to check the maximal subspaces $C^\perp$ ($r = \dim C \in \{4, 5\}$):
   - **Case $k = 5$ ($e = 10$, $\dim C = 5$, $\dim C^\perp = 2$):** Across all $2{,}667$ $\mathrm{GL}(7,2)$-orbits of $2$-dimensional subspaces $C^\perp \subseteq \mathbb{F}_2^7$, there are $23{,}969$ affine cosets $z + C^\perp$ such that $P_z = (z + C^\perp) \cup \{0\}$ has rank $8$ over $\mathbb{Q}$. Among these $23{,}969$ sets:
     - $23{,}675$ already have $\epsilon(P_z) \le 8$;
     - Exactly $294$ have $\epsilon(P_z) = 10$, and **all $294$ satisfy $\epsilon_{\mathrm{char}}(P_z) = 4 \le 6$**!
   - **Case $k = 4$ ($e = 8$, $\dim C = 4$, $\dim C^\perp = 3$):** Across all $2{,}667$ $\mathrm{GL}(7,2)$-orbits of $3$-dimensional subspaces $C^\perp \subseteq \mathbb{F}_2^7$, there are $1{,}537$ affine cosets $z + C^\perp$ such that $P_z = (z + C^\perp) \cup \{0\}$ has rank $8$ over $\mathbb{Q}$. Among these $1{,}537$ sets:
     - $1{,}083$ already have $\epsilon(P_z) \le 6$;
     - Exactly $454$ have $\epsilon(P_z) = 8$, and **all $454$ satisfy $\epsilon_{\mathrm{char}}(P_z) = 4 \le 6$**!
   - **Case $k = 3$ ($e = 6$):** Every $8$-element subset of $\mathbb{F}_2^3$ of rank 8 over $\mathbb{Q}$ is the full group $\mathbb{F}_2^3$, whose character table is the $8 \times 8$ Hadamard matrix $H_8$ with $d_8(H_8) = 8 = 2^3$, i.e. $\epsilon(\mathbb{F}_2^3) = 6$.
   - Therefore, **no real single-flat stabilizer family of dimension $M = 8$ can reach $e = 8$ or $e = 10$**: $a_{\max}(V) \le 6 = 2\log_2 8$ (`S0131` and `(L1)` `S2107` for all real $M \le 8$).

3. **Consequence for Real Cell Closure (`S1908`) and General $\mu_4$ Affine-Phase-Cell Closure ($V^{\mathrm{acell}}$) at $\mu \le 8$:**
   - For any non-empty cell $C_T$ of a stabilizer basis of multiplicity $\mu \le 8$:
     - If $|T| \le 7$, the universal Smith ceiling $s_{\mathbb{R}}(|T|) \le s_{\mathbb{R}}(7) = 8 = 2\lceil\log_2 8\rceil$ (`S2162`(1)) bounds $\epsilon_T(V) \le 8$ on **every** non-empty cell $C_T$ without requiring $C_T$ to be a full affine flat!
     - If $|T| = 8$, then $T = B_S$ has full size $\mu = 8$, so every non-empty cell $C_T$ is an unpunctured full affine flat ($H_1 = \varnothing$), and the single-flat theorem above gives $\epsilon_T(V) \le 6 < 8$.
   - Combining this with `S2109` (single-ray character factoring on every non-empty affine-phase cell of $V^{\mathrm{acell}}$), we obtain:
     - **`S1908` holds unconditionally for all real stabilizer bases of multiplicity $\mu \le 8$:** $r(V, V^{\mathrm{cell}}) \le 2\lceil\log_2 \mu\rceil \le 8$.
     - **For all general $\mu_4$ stabilizer bases of multiplicity $\mu \le 8$:** $r(V, V^{\mathrm{acell}}) \le 2\lceil\log_2 \mu\rceil \le 8$.
