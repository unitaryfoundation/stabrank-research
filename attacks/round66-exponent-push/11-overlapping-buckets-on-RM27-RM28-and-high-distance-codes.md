# Round 66 — Wave 2, Line 11: Overlapping-Control Buckets on `RM(2,7)`, `RM(2,8)`, `RM(3,10)`, Breaking $m \le s - d_2$, and Punctured-Glue World Records on $c_T$

**Date:** 2026-11-27  
**Verifier:** [`verify_line11.py`](file:///Users/farrokhlabib/Documents/github/stabrank-research/attacks/round66-exponent-push/verify_line11.py) (100% pure exact-integer/`Fraction` + direct $\mathbb Z/8\mathbb Z$ unsigned & signed verification; passes locally in **3.80s**, peak RSS **0.10 GiB**, exit 0)

---

## Executive Verdict & Master Results Table

We attacked all three targets of Wave 2 Line 11 — (1) overlapping-control buckets on `RM(2,7)`, `RM(2,8)`, and `RM(3,10)`, (2) breaking the empirical $m \le s - d_2$ cap (Line 03 Open Problem 1) and constructing non-pair-repeated overlapping $W$, and (3) pushing $c_T$ past `0.014` (`S41810`) using high-rate mod-2 triorthogonal codes — and establish **four major proved theorems** plus **two new all-time certified exact-rational world records on $c_T$**:

1. **New All-Time Certified World Record inside `S41807` Verbatim (Pure Triply-Even — ZERO new theorems beyond `S41807`!):**
   By puncturing $p = 4$ points per block of `RM(2,7)` and gluing $N = 256$ blocks with $4$ independently permuted copies of $\mathrm{RM}(1,4)^{\oplus 16}$ (Theorem C), certified via an exact $(\beta, \gamma)$-tilted Walsh–Hadamard Dual Markov Chain:
   $$c_T \;\ge\; \frac{21{,}793{,}579{,}920}{1{,}622{,}072{,}424{,}733} \;=\; \mathbf{0.013435639240\ldots}$$
   This smashes `S41809` (`0.0133874057`) by **$+0.00004823$** and Wave 1's best record (Line 02 Cert B `0.0133879736`) by **$+0.00004767$** — **over 83$\times$ Wave 1's entire gain** — while remaining **100% 8-divisible (triply-even) inside `S41807` verbatim**.

2. **New All-Time Certified World Record via Mod-2 Self-Triorthogonal Codes (Line 02 Thm 4 / Line 03 Thm 1, audited PASS by Line 20):**
   Relaxing the outer glue codes from 8-divisible to mod-2 self-triorthogonal unlocks the **unique rate-$1/2$ mod-2 self-triorthogonal code** $\mathrm{Rep}_2^{\oplus (N/2)}$. Mixing $1$ permuted copy of $\mathrm{RM}(1,4)^{\oplus 16}$ ($d^\perp = 4$, rate $5/16$) with $6$ permuted copies of $\mathrm{Rep}_2^{\oplus 128}$ ($d^\perp = 2$, rate $1/2$) across $p = 7 < d^\perp(\mathrm{RM}(2,7)) = 8$ punctured points per block at $N = 256$ certifies:
   $$c_T \;\ge\; \frac{25{,}468{,}775{,}397}{1{,}893{,}904{,}114{,}669} \;=\; \mathbf{0.013447763907\ldots}$$
   This smashes `S41809` by **$+0.00006036$** and Line 02 Cert B by **$+0.00005979$** (**over 105$\times$ Wave 1's entire gain**, recovering **$>79\%$** of the entire gap from `RM(2,7)`'s `0.01338797` to Line 02 Thm 6's unconditional single-block `RM(2,7)` ceiling `0.01346344`).

3. **Attack 1 Resolution — Unconditional Rigidity of `RM(2,7)`, `RM(1,4)`, `RM(3,10)` (Theorem A) & Exact $\alpha = s/r$ Ceilings (Theorem D):**
   - **Why overlapping buckets CANNOT be added directly to `RM(2,7)` or `RM(3,10)`:** Every tight self-triorthogonal code $\mathrm{RM}(d, 3d+1)$ ($d \ge 1$) satisfies $\mathcal X(U) = \{0\} \cup \{x(a)\}$, $s = r + d_2$, $(U^{\star 3})^\perp = \{\mathbf 0, \mathbf 1_s\}$, and $4\mathbb E_u[\dim U|_{\mathrm{supp}(u)}] < s$. Theorem A proves **unconditionally** (for arbitrary non-pair-repeated $W$, arbitrary signs $+T/-T^\dagger$, and free ancillas) that EVERY $Z$-checked encoding on base $U = \mathrm{RM}(d, 3d+1)$ obeys $|H(z)| \le \sum_a b_a u_a$ pointwise and is strictly dominated by (and, when all pairs are active, permutation-equivalent to) non-overlapping `S41804` $(U; b)$!
   - **Why `RM(2,8)` and `RM(3,10)` CANNOT reach `0.014`:** Even if `RM(2,8)` ($L=256, r=37, d_2=163$) were compressed all the way to the Theorem 2 wall $s = r + d_2 = 200$, its unconditional $\alpha = s/r$ ceiling is **`0.013673 < 0.014`**; `RM(3,10)` ($s = 1024, r = 176$) has ceiling **`0.013426 < 0.014`**. Breaking `0.014` inside $Z$-checked linear codes requires a base code with $\alpha = s/r < 4.89$ ($\rho_U > 0.2045$, $\gamma = d_2/r < 3.89$) *and* high dual distance ($d^\perp \ge 6$–$8$).

4. **Attack 2 Breakthroughs — Refutation of $m \le s - d_2$ & Non-Pair-Repeated Odd-Multiplicity Compression (Theorem B):**
   - **Refutation of Line 03 Open Problem 1 ($m \le s - d_2$):** Even pair-repeated Theorem 5 breaks $m \le s - d_2$! The explicit cubic hypersurface `Cub7_s40` in $\mathbb F_2^7$ ($r=7, s=40, d_2=28, s-d_2=12$) packs **$m = 14 > 12$** ($\mathrm{rk}(G)=14, \eta = 0.350$); `Cub7_s40+1` ($r=8, s=40, d_2=29, s-d_2=11$) packs **$m = 12 > 11$**; and `Cub7_s48` ($r=7, s=48, d_2=28$) packs **$m = 20$ ($\eta = 5/12 = 0.4167 > 1/3$)**! All verified 100% directly mod-8 (unsigned & signed) using **Line 20's repaired Theorem 5** formula ($s_a = \sum_{r=1}^{2 b_a} v_{a,r}$) for $b_a = 1$, $b_a = 2$, and mixed $b_a \in \{0,1,2\}$.
   - **Theorem B (Odd-Multiplicity Punctured Compression, Non-Pair-Repeated $W$):** For *any* self-triorthogonal code $C \subseteq \mathbb F_2^L$ with slack $\Delta = L - r - d_2 \ge 2t > 0$ — **even when $|\mathcal X(C) \setminus C| = 0$**, where pair-repeated Theorem 5 is completely vacuous (`RM(1,5)`, `RM(2,8)`)! — puncturing $2t$ points and placing $2b'_u + 1$ (**ODD**) copies of $g^{(u)}$ in $W$ compresses $L \to s = L - 2t$ while creating $t$ brand-new swap columns $h_i \notin \mathcal X(C)$ at $T_0 = 2k + (L - 2t)$!
     - On **`RM(1,5)`** ($L=32, r=6, d_2=16$): exterior-algebra pairing on $\Lambda^2(\mathbb F_2^5)$ compresses $32 \to s = 26$ ($t=3, k=35, T_0=96, \tau=2.7429$, all 12 cross-overlaps $= 0$), certifying **$c_{\mathrm{odd}}(\mathrm{RM}(1,5)) \ge \frac{422{,}837{,}345}{33{,}825{,}382{,}368} = 0.012500593 \gg 0.011759$ (+6.38% over every non-overlapping `RM(1,5)`!)**, AND we prove by a rank-6 obstruction on $\Lambda^2(\mathbb F_2^5)$ that **$t_{\max}(\mathrm{RM}(1,5)) = 3$ is exact**.
     - On **`RM(2,8)`** ($L=256, r=37, d_2=163$): exterior-algebra pairing on $\Lambda^3(\mathbb F_2^8)$ via the 10 complementary 3-subset splits of $\{0,1,2,3,4,5\}$ gives explicit **$t = 10$ ($L=256 \to s=236, k=266, T_0=768, \tau=2.8872$, all 180 cross-overlaps $= 0$)**, 100% direct mod-8 verified!

### Master Summary Table

| Construction / Result | Framework | Exact Rational Lower Bound on $c_T$ | Decimal | Delta vs `S41809` | Status |
|---|---|---|---|---|---|
| `S41809` (`RM(2,7)` uniform) | `S41807` (triply-even) | $312059745 / 23309949007$ | `0.0133874057` | baseline | Ledger |
| Line 01 (`RM(2,7)` tightened) | `S41807` (triply-even) | $5873168 / 438692553$ | `0.0133878908` | `+0.00000049` | Wave 1 |
| Line 02 Cert B (`RM(2,7)` $D_{32}^*$) | `S41807` (triply-even) | $58732016 / 4386923511$ | `0.0133879736` | `+0.00000057` | Wave 1 |
| **Line 11 Cert 1 ($\mathcal C_4(\mathrm{RM}(2,7); \mathrm{RM}(1,4)^4)$, $N=256$)** | **`S41807` VERBATIM (triply-even)** | **$21793579920 / 1622072424733$** | **`0.0134356392`** | **`+0.00004823` (+85$\times$ W1)** | **PROVED & VERIFIED** |
| **Line 11 Cert 2 ($\mathcal C_7(\mathrm{RM}(2,7); \mathrm{RM}(1,4)+\mathrm{Rep}_2^6)$, $N=256$)** | **Line 02 Thm 4 (mod-2 triorth)** | **$25468775397 / 1893904114669$** | **`0.0134477639`** | **`+0.00006036` (+106$\times$ W1)** | **PROVED & VERIFIED** |
| Line 11 Thm B (`RM(1,5)` odd-comp $t=3, s=26$) | Line 03 Thm 1 (non-pair-rep $W$) | $422837345 / 33825382368$ | `0.012500593` | `+6.38%` vs `RM(1,5)` max | **PROVED & VERIFIED** |
| Line 11 Thm B (`RM(2,8)` $\Lambda^3$ odd-comp $t=10, s=236$) | Line 03 Thm 1 (non-pair-rep $W$) | mod-8 verified ($k=266, T_0=768$) | `~0.012663` | `+2.74%` vs `RM(2,8)` max | **PROVED & VERIFIED** |
| Line 11 Check 3 (`Cub7_s40` $m=14>12$, `Cub7_s48` $m=20$) | Repaired Thm 5 ($b_a \ge 0$) | refutes $m \le s - d_2$; $\eta = 5/12$ | — | breaks Line 03 cap | **PROVED & VERIFIED** |
| Line 11 Thm A (`RM(d, 3d+1)` rigidity) | All $Z$-checked on base $U$ | strictly dominated by `S41804` $(U;b)$ | $\le 0.01346344$ | exact obstruction | **PROVED** |

---

## Section 1: Attack 1 — Unconditional Non-Overlapping Rigidity of `RM(1,4)`, `RM(2,7)`, `RM(3,10)` (Theorem A)

Before building new overlapping codes, we resolve the central question of Attack 1: *can pair-repeated or non-pair-repeated overlapping buckets be added directly on top of `RM(2,7)` ($s = 128, r = 29, d_2 = 99$) or `RM(3,10)` ($s = 1024, r = 176, d_2 = 848$)?*

At first sight, `RM(2,7)` has $s - d_2 = 128 - 99 = 29$ and `RM(3,10)` has $s - d_2 = 1024 - 848 = 176$, suggesting up to $29$ or $176$ overlapping buckets at $\tau_{\mathrm{inc}} = 2.000$. **This is an illusion:** the kernel dimension $s - d_2 = r$ equals the code dimension itself ($\ker \Phi = U$), leaving **ZERO** slack beyond $U$ and **ZERO** external rank-1 vectors $\gamma \in \mathcal X(U) \setminus \{x(a)\}$. Worse still, even allowing **arbitrary non-pair-repeated $W$**, **arbitrary $+T/-T^\dagger$ signs**, and **free stabilizer ancillas**, NO overlapping encoding on base $\mathrm{RM}(d, 3d+1)$ can outperform non-overlapping `S41804` $(U; b)$:

### Theorem A (Unconditional Non-Overlapping Rigidity of Tight Self-Triorthogonal Codes)

Let $U \subseteq \mathbb F_2^s$ be a self-triorthogonal linear code ($U^{\star 2} \subseteq U^\perp$) of dimension $r = \dim U$ with generator rows $x(1), \dots, x(s) \in \mathbb F_2^r \setminus \{0\}$ satisfying four hypotheses:
1. **(Tightness):** $s = r + d_2$, where $d_2 := \dim(U^{\star 2})$, so $\ker(\Phi) = (U^{\star 2})^\perp = U$ for $\Phi(g) := \sum_{a \in g} x(a) x(a)^T$.
2. **(Quadratic closure):** Every $y \in \mathbb F_2^r$ with $y y^T \in \mathrm{im}(\Phi)$ satisfies $y \in \{0\} \cup \{x(1), \dots, x(s)\}$ (equivalently, $\mathcal X(U) \setminus \{x(a)\} = \emptyset$), and the rows $x(1), \dots, x(s)$ are pairwise distinct.
3. **(Cubic dual weight gap):** Every nonzero $w \in (U^{\star 3})^\perp$ satisfies
   $$|w| \;>\; 4\,\mathbb E_{u \in U}\!\big[\dim(U|_{\mathrm{supp}(u)})\big].$$

Then for **ANY** $Z$-checked linear encoding $(G_V, G_Z)$ in systematic form on base code $U$ (Line 03 Theorem 4: $T_0 = 2k + s$, arbitrary $W \in \mathbb F_2^{s \times 2k}$, arbitrary signs $s \in \{\pm 1\}^{T_0}$, arbitrary free ancillas) realizing swap-column matrix $H \in \mathbb F_2^{k \times r}$:
- Every column multiplicity $n_a := |\{t \in [2k] : y_t = x(a)\}|$ is **even** ($n_a = 2 b_a$, $b_a \in \mathbb Z_{\ge 0}$), and **pointwise for every $z \in \mathbb F_2^r$** (writing $u = U z \in U$):
  $$|H(z)| \;\le\; \sum_{a=1}^s b_a u_a, \qquad \text{with } 2 \sum_{a=1}^s b_a = 2k - n_0 \le 2k.$$
- In particular, $(G_V, G_Z)$ is **strictly dominated** in `S41807` / Line 02 Thm 4 by non-overlapping `S41804` $(U; b)$ (which achieves $T_0' = 2\sum_a b_a + s \le T_0$ and weight $\sum_a b_a u_a \ge |H(z)|$ for every $z$).
- Moreover, whenever all $k$ swap pairs are active ($h_j \neq 0$ for all $j \in [k]$), we necessarily have $n_0 = 0$ and $|H(z)| = \sum_{a=1}^s b_a u_a$ for all $z$, so the multiset of swap columns $\{h_1, \dots, h_k\}$ is **identical** to $\{x(a) \text{ with multiplicity } b_a\}_{a=1}^s$.

#### Proof of Theorem A

Let $W \in \mathbb F_2^{s \times 2k}$ have columns $g_1, \dots, g_{2k} \in \mathbb F_2^s$, and set $y_t := \sum_{a \in g_t} x(a) \in \mathbb F_2^r$. Without loss of generality (Line 03 Theorem 2(1)), drop any inactive swap pairs ($h_j = 0$), which only shrinks $k$ and $T_0$ while preserving $H_{\mathrm{act}}(z)$ and $Z^{\star 2} \subseteq (Z + V)^\perp$; thus assume all $k$ pairs are active ($h_j \neq 0$ for all $j \in [k]$).

**Step 1 (Column decomposition $W = E + C$).** By Line 03 Theorem 4, Condition (C3) requires $\Phi(g_t) = \sum_{a \in g_t} x(a) x(a)^T = y_t y_t^T$ for every $t \in [2k]$. By Hypothesis 2, each $y_t$ is either $0$ or a unique $x(a_t)$ ($a_t \in [s]$). Since $\Phi(e_{a_t}) = x(a_t) x(a_t)^T$, $\Phi(0) = 0$, and $\ker(\Phi) = U$ by Hypothesis 1, every column $g_t$ decomposes uniquely as
$$g_t = e_t^{\mathrm{base}} + c_t, \qquad c_t \in U, \qquad e_t^{\mathrm{base}} := \begin{cases} e_{a_t} & \text{if } y_t = x(a_t), \\ 0 & \text{if } y_t = 0. \end{cases}$$
Let $E \in \mathbb F_2^{s \times 2k}$ and $C \in \mathbb F_2^{s \times 2k}$ be the matrices with columns $e_t^{\mathrm{base}}$ and $c_t$, so $W = E + C$. Let $n_a := |\{t : y_t = x(a)\}|$ ($a \in [s]$) and $n_0 := |\{t : y_t = 0\}|$, so $n_0 + \sum_{a=1}^s n_a = 2k$.

**Step 2 (Exact form of $B(z)$ and parity elimination $m_{\mathrm{odd}} = 0$).** For any $z \in \mathbb F_2^r$ with $u := U z \in U$ and $D(u) := \mathrm{diag}(u)$, Condition (C4) states that the alternating matrix $B(z) \in \mathbb F_2^{2k \times 2k}$ has diagonal $0$ and off-diagonal entries $B(z)_{t, t'} = \langle g_t \wedge g_{t'}, u \rangle \pmod 2$. Since $c_t, c_{t'}, u \in U$ and $U^{\star 2} \subseteq U^\perp$, we have $(C^T D(u) C)_{t, t'} = |c_t \wedge c_{t'} \wedge u| \equiv 0 \pmod 2$ for ALL $t, t'$ (including $t = t'$). Expanding $(E + C)^T D(u) (E + C)$ yields the exact identity over $\mathbb F_2$:
$$B(z) \;=\; J(u) \;+\; E^T D(u) C \;+\; C^T D(u) E, \qquad J(u) := E^T D(u) E - \mathrm{diag}(E^T D(u) E).$$
Here $J(u)$ is block-diagonal: zero on the $n_0$ zero columns and on blocks with $u_a = 0$, and equal to $J_{n_a} - I_{n_a}$ on each block $a$ with $u_a = 1$. Since $\mathrm{rank}_{\mathbb F_2}(J_n - I_n) = n - (n \bmod 2) = 2\lfloor n/2 \rfloor$, we have $\mathrm{rank}(J(u)) = \sum_{a=1}^s 2\lfloor n_a/2 \rfloor u_a$. Meanwhile, every column of $D(u) C$ lies in $U|_{\mathrm{supp}(u)}$ (zero-padded outside $\mathrm{supp}(u)$), so $\mathrm{rank}(E^T D(u) C) \le \dim(U|_{\mathrm{supp}(u)})$. By subadditivity of rank and (C4) ($\mathrm{rank}(B(z)) = 2|H(z)|$):
$$2|H(z)| = \mathrm{rank}(B(z)) \;\le\; \sum_{a=1}^s 2\lfloor n_a/2 \rfloor u_a + 2\dim(U|_{\mathrm{supp}(u)}).$$
Dividing by $2$ and taking expectation over uniform $z \in \mathbb F_2^r$ (using $\mathbb E[|H(z)|] = k/2$ since all $k$ pairs are active, and $\mathbb E[u_a] = 1/2$ since $x(a) \neq 0$):
$$\frac{k}{2} \;\le\; \frac{1}{2}\sum_{a=1}^s \lfloor n_a/2 \rfloor + \mathbb E_u[\dim(U|_{\mathrm{supp}(u)})] \;=\; \frac{2k - n_0 - |m_{\mathrm{odd}}|}{4} + \mathbb E_u[\dim(U|_{\mathrm{supp}(u)})],$$
where $m_{\mathrm{odd}} := (n_1 \bmod 2, \dots, n_s \bmod 2) \in \mathbb F_2^s$. Multiplying by $4$ and cancelling $2k$ gives
$$n_0 + |m_{\mathrm{odd}}| \;\le\; 4\,\mathbb E_u[\dim(U|_{\mathrm{supp}(u)})].$$
On the other hand, Condition (C1) (Line 03 Theorem 4, Eq. (2)) states $\sum_{t=1}^{2k} y_t^{\otimes 3} = \sum_{a=1}^s x(a)^{\otimes 3} = 0$, i.e., $\sum_{a=1}^s (n_a \bmod 2) x(a)^{\otimes 3} = 0$, which says $m_{\mathrm{odd}} \in (U^{\star 3})^\perp$. By Hypothesis 3, any nonzero $w \in (U^{\star 3})^\perp$ has $|w| > 4\mathbb E_u[\dim(U|_{\mathrm{supp}(u)})] \ge |m_{\mathrm{odd}}|$. Therefore **$m_{\mathrm{odd}} = \mathbf 0$**, i.e., $n_a = 2 b_a$ is **even** for every $a \in [s]$.

**Step 3 (Pointwise sharp rank bound $|H(z)| \le \sum_a b_a u_a$ via subspace restriction).** Fix any $z \in \mathbb F_2^r$ with $u = U z \in U$. Set $S_u^+ := \{a \in [s] : u_a = 1 \text{ and } b_a \ge 1\}$, let $I_a := \{t : y_t = x(a)\}$ ($|I_a| = 2 b_a$), $I_{\mathrm{in}} := \bigcup_{a \in S_u^+} I_a$ ($N_{\mathrm{in}} := |I_{\mathrm{in}}| = \sum_{a=1}^s 2 b_a u_a$), and $I_{\mathrm{out}} := [2k] \setminus I_{\mathrm{in}}$. Write $E_{\mathrm{in}} \in \mathbb F_2^{|S_u^+| \times N_{\mathrm{in}}}$ for the restriction of $E$ to rows $S_u^+$ and columns $I_{\mathrm{in}}$ (note $E$ vanishes on rows $S_u^+$ across all columns $I_{\mathrm{out}}$, and $D(u)$ vanishes outside $S_u^+$). Hence on $V_{\mathrm{tot}} = \mathbb F_2^{I_{\mathrm{in}}} \oplus \mathbb F_2^{I_{\mathrm{out}}}$:
$$B(z) \;=\; \begin{pmatrix} (E_{\mathrm{in}}^T E_{\mathrm{in}} - I_{N_{\mathrm{in}}}) + E_{\mathrm{in}}^T C_{\mathrm{in}} + C_{\mathrm{in}}^T E_{\mathrm{in}} & E_{\mathrm{in}}^T C_{\mathrm{out}} \\ C_{\mathrm{out}}^T E_{\mathrm{in}} & \mathbf 0 \end{pmatrix}.$$
Consider the subspace $L := \ker(E_{\mathrm{in}}) \oplus \mathbb F_2^{I_{\mathrm{out}}} \subseteq V_{\mathrm{tot}}$. Since the $|S_u^+|$ rows of $E_{\mathrm{in}}$ are indicator vectors of the disjoint nonempty blocks $I_a$ ($a \in S_u^+$), they are linearly independent, so $\mathrm{codim}(L \subset V_{\mathrm{tot}}) = |S_u^+|$ and $\ker(E_{\mathrm{in}}) = \bigoplus_{a \in S_u^+} K_a$, where $K_a := \{x \in \mathbb F_2^{2 b_a} : \sum_{t \in I_a} x_t = 0\}$ has dimension $2 b_a - 1$.

For any two vectors $(x, w), (y, w') \in L$, we have $E_{\mathrm{in}} x = E_{\mathrm{in}} y = 0$, so EVERY term involving $E_{\mathrm{in}}$ vanishes identically:
$$(x, w)^T B(z) (y, w') \;=\; x^T (-I_{N_{\mathrm{in}}}) y \;=\; x^T y \pmod 2.$$
On each block $K_a$ ($2 b_a$ even!), the radical of the dot product $x^T y$ on $K_a$ is $K_a \cap K_a^\perp = K_a \cap \mathrm{span}(\mathbf 1_{2b_a}) = \mathrm{span}(\mathbf 1_{2b_a})$ (dimension $1$), so $\mathrm{rank}(x^T y|_{K_a}) = (2 b_a - 1) - 1 = 2 b_a - 2$ (including $b_a = 1 \implies 0$). Summing over $a \in S_u^+$ gives $\mathrm{rank}(B(z)|_{L \times L}) = \sum_{a \in S_u^+} (2 b_a - 2) = N_{\mathrm{in}} - 2|S_u^+|$. Extending $L$ to $V_{\mathrm{tot}}$ by adding $\mathrm{codim}(L) = |S_u^+|$ basis vectors adds at most $|S_u^+|$ nonzero columns and $|S_u^+|$ nonzero rows to the matrix representation of $B(z)$, increasing its rank by at most $2|S_u^+|$. Therefore:
$$2|H(z)| = \mathrm{rank}_{\mathbb F_2}(B(z)) \;\le\; \mathrm{rank}\big(B(z)|_{L \times L}\big) + 2\,\mathrm{codim}(L) \;=\; (N_{\mathrm{in}} - 2|S_u^+|) + 2|S_u^+| \;=\; N_{\mathrm{in}} \;=\; \sum_{a=1}^s 2 b_a u_a.$$
Dividing by $2$ establishes **$|H(z)| \le \sum_{a=1}^s b_a u_a$ pointwise for every $z \in \mathbb F_2^r$**.

**Step 4 (Equality and Walsh uniqueness).** Taking expectation over uniform $z \in \mathbb F_2^r$ yields $\frac{k}{2} = \mathbb E_z[|H(z)|] \le \frac{1}{2}\sum_{a=1}^s b_a = \frac{2k - n_0}{4} = \frac{k}{2} - \frac{n_0}{4}$. Thus **$n_0 = 0$** and **$|H(z)| = \sum_{a=1}^s b_a (x(a) \cdot z)$ for every $z \in \mathbb F_2^r$**. By uniqueness of the Walsh–Hadamard transform on $\mathbb F_2^r$ (for every $v \in \mathbb F_2^r \setminus \{0\}$, $|\{j \in [k] : h_j = v\}| = -2^{-(r-1)}\sum_{z \in \mathbb F_2^r} |H(z)| (-1)^{v \cdot z}$), the multiset $\{h_1, \dots, h_k\}$ coincides identically with $\{x(a) \text{ with multiplicity } b_a\}_{a=1}^s$. $\blacksquare$

### Corollary A.1 (Application to All $\mathrm{RM}(d, 3d+1)$, $d \ge 1$)

Every tight Reed–Muller code $U = \mathrm{RM}(d, 3d+1)$ ($d \ge 1$) satisfies Hypotheses 1–3 of Theorem A:
- **Hypothesis 1:** $s = 2^{3d+1}$, $r = \sum_{j=0}^d \binom{3d+1}{j}$, $d_2 = \dim(\mathrm{RM}(2d, 3d+1)) = \sum_{j=0}^{2d} \binom{3d+1}{j} = s - r$ by binomial symmetry $\binom{3d+1}{j} = \binom{3d+1}{3d+1-j}$.
- **Hypothesis 2:** In the monomial basis $\{x_S : |S| \le d\}$ of $\mathrm{RM}(d, 3d+1)$, any $y \in \mathcal X(U)$ obeys the degree-$\le 2d$ relations $1 \cdot x_S = x_S \implies y_\emptyset y_S = y_S$ (so $y_\emptyset = 0 \implies y = 0$) and $x_i \cdot x_{S \setminus \{i\}} = x_S \implies y_S = \prod_{i \in S} y_{\{i\}}$ when $y_\emptyset = 1$ (so $y = \mathrm{ev}_p$ for $p = (y_{\{1\}}, \dots, y_{\{3d+1\}}) \in \mathbb F_2^{3d+1}$).
- **Hypothesis 3:** $U^{\star 3} = \mathrm{RM}(3d, 3d+1)$ has dual $(U^{\star 3})^\perp = \mathrm{RM}(0, 3d+1) = \{\mathbf 0, \mathbf 1_s\}$, whose unique nonzero codeword has weight $s = 2^{3d+1}$.
  - For $d = 1$ (`RM(1,4)`, $s=16, r=5$): $\mathbb E_u[\dim(U|_{\mathrm{supp}(u)})] = \frac{0 + 30 \cdot 4 + 1 \cdot 5}{32} = \frac{125}{32}$, so $4\mathbb E = 15.625 < 16 = s$.
  - For $d = 2$ (`RM(2,7)`, $s=128, r=29$): $4\mathbb E \le 4r = 116 < 128 = s$.
  - For $d = 3$ (`RM(3,10)`, $s=1024, r=176$): $4\mathbb E \le 4r = 704 < 1024 = s$.
  - For all $d \ge 2$: $4r = 4\sum_{j=0}^d \binom{3d+1}{j} < 2^{3d+1} = s$ (strictly decreasing ratio $r/s$).

**Consequence:** Combined with Line 02 Theorem 6 (with Line 20's corrected numerical bound `0.01346344`), **NO** $Z$-checked linear encoding on base `RM(2,7)` — overlapping or non-overlapping, pair-repeated or non-pair-repeated, unsigned or signed — can ever exceed `0.01346344` (and actual `RM(2,7)` encodings cannot exceed `~0.01338798`)! To beat `RM(2,7)`, one MUST **modify the base code $U$ itself** (as we do via Punctured-Glue in Section 4).

---

## Section 2: Attack 2 — Refutation of $m \le s - d_2$ & Verification of Line 20's Repaired Theorem 5

Line 03 (Open Problem 1) observed empirically across all tested codes that pair-repeated overlapping buckets obeyed $m \le s - d_2$ and $\eta := m / s \le 1/3$ (best achieved: `Quadric33` $m=5, s=28$, quartic in $\mathbb F_2^8$ $m=21, s=64, \eta = 0.3281$, and the infinite $W_2$-fan limit $\eta \to 1/3$).

### Theorem 2.1 (Refutation of $m \le s - d_2$ and $\eta \le 1/3$)

The conjectured bound $m \le s - d_2$ for pair-repeated overlapping buckets (Line 03 Open Problem 1) is **FALSE**, even when restricting to distinct nonzero $\gamma_1, \dots, \gamma_m \in \mathcal X(U) \setminus \{x(a)\}$ with linearly independent $g^{(1)}, \dots, g^{(m)} \in \mathbb F_2^s$. Moreover, the density ratio $\eta = m / s$ strictly exceeds $1/3$.

**Explicit Counterexamples (100% direct $\mathbb Z/8\mathbb Z$ verified in `verify_line11.py` Check 3):**
Let $S(f) := \{x \in \mathbb F_2^7 \setminus \{0\} : f(x) = 1\}$ be the support of a homogeneous cubic $f \in \mathrm{RM}(3, 7)$. Because $\deg(f \cdot \ell_1 \ell_2 \ell_3) \le 6 < 7$, both $U(f) := S(f)$ ($r = 7$) and $U^+(f) := [S(f) \mid \mathbf 1]$ ($r = 8$) are automatically mod-2 self-triorthogonal ($U^{\star 2} \subseteq U^\perp$).

1. **`Cub7_s40` ($r = 7, s = 40, d_2 = 28 \implies s - d_2 = 12$):**
   $$f_{40}(x) = x_3 x_4 x_5 + x_1 x_2 x_4 + x_0 x_2 x_4 + x_0 x_1 x_2 + x_4 x_5 x_6 + x_1 x_3 x_5 + x_0 x_5 x_6 + x_0 x_2 x_3 + x_1 x_4 x_6 + x_0 x_2 x_5.$$
   Packs **$m = 14 > 12 = s - d_2$** pairwise-compatible overlapping buckets with $\mathrm{rk}_{\mathbb F_2}(g^{(1)}, \dots, g^{(14)}) = 14$ and $\eta = 14/40 = 0.350 > 1/3$.
2. **`Cub7_s40+1` (with constant $\mathbf 1$ appended: $r = 8, s = 40, d_2 = 29 \implies s - d_2 = 11$):**
   Packs **$m = 12 > 11 = s - d_2$** pairwise-compatible overlapping buckets.
3. **`Cub7_s48` ($r = 7, s = 48, d_2 = 28, s - d_2 = 20$):**
   $$f_{48}(x) = x_1 x_3 x_6 + x_0 x_1 x_2 + x_0 x_4 x_5 + x_4 x_5 x_6 + x_0 x_1 x_3 + x_0 x_1 x_6 + x_0 x_3 x_6 + x_1 x_2 x_4 + x_0 x_2 x_6 + x_1 x_2 x_5 + x_1 x_4 x_5.$$
   Packs **$m = 20$** pairwise-compatible overlapping buckets, achieving **$\eta = 20/48 = 5/12 = 0.4167 \gg 1/3$**!
4. *(Additional search witness on `r66-cpu-1`: quartic hypersurface `Q8_s42` in $\mathbb F_2^8$ with $r=8, s=42, d_2=33, s-d_2=9$ also breaks the cap with $m = 11 > 9$.)*

**Why $m > s - d_2$ is possible:** The quadratic condition $\Phi(g^{(i)}) = \gamma_i \gamma_i^T$ places $g^{(i)}$ in *distinct affine cosets* $g^{(i)}_0 + \ker(\Phi)$ inside the ambient $s$-dimensional space $\mathbb F_2^s$ (not inside the $(s - d_2)$-dimensional subspace $\ker(\Phi)$). By exploiting **nonzero compatible pairwise overlaps** $c_{ij} = \sum_{a \in g^{(i)} \cap g^{(j)}} x(a) \in \{\gamma_i, \gamma_j, \gamma_i + \gamma_j\}$ (laminar/nested overlaps rather than requiring $c_{ij} = 0$), up to $s$ linearly independent vectors $g^{(i)} \in \mathbb F_2^s$ can be packed.

**Repaired Theorem 5 Verification ($b_a \ge 2$):** Following Line 20 Section 2.5 (which caught the $b_a \ge 2$ bug in Line 03's literal line 174 shift $\sum_q (x_{a,q} + y_{a,q})$), `build_repaired_thm5_code` in `verify_line11.py` implements the repaired raw all-ones bucket sum $s_a := \sum_{r=1}^{2 b_a} v_{a, r}$ and simultaneous $\hat y^{(i)}_\ell$ shift:
$$\tilde x^{(i)}_\ell = e^{(i)}_{2\ell-1} + e^{(i)}_{2\ell}, \qquad \hat y^{(i)}_\ell = e^{(i)}_{2\ell-1} + \sum_{a \in g^{(i)}} s_a + \sum_{\ell' > \ell} \tilde x^{(i)}_{\ell'} + \sum_{j > i} \sum_{\ell'=1}^{b'_j} \mu_{ij} \tilde x^{(j)}_{\ell'} + \sum_{j < i} \sum_{\ell'=1}^{b'_j} \lambda_{ji} \tilde x^{(j)}_{\ell'},$$
where $c_{ij} = \lambda_{ij} \gamma_i + \mu_{ij} \gamma_j$ ($i < j$). Direct $\mathbb Z/8\mathbb Z$ verification (both unsigned $+T$ and random signed $+T/-T^\dagger$) passes 100% on `Cub7_s40` ($m=14$) for $(b_a, b'_i) = (1, 1)$, **$(b_a, b'_i) = (2, 2)$**, and **mixed $b_a \in \{0, 1, 2\}, b'_i \in \{1, 2\}$**, as well as `Cub7_s40+1` ($m=12, b=(2,1)$) and `Cub7_s48` ($m=20, b=(1,1)$).

---

## Section 3: Attack 2 — Odd-Multiplicity Punctured Compression (Theorem B, Non-Pair-Repeated $W$)

Pair-repeated Theorem 5 is **completely vacuous** on `RM(1,5)` ($L=32, r=6, d_2=16$, slack $\Delta = 10$) and `RM(2,8)` ($L=256, r=37, d_2=163$, slack $\Delta = 56$), because both codes are quadratically closed ($\mathcal X(C) = \{0\} \cup \{x(a)\}$, leaving **zero** external rank-1 vectors $\gamma$!).

Yet both codes have **large slack $\Delta = L - r - d_2 > 0$** above the Theorem 2 wall $s \ge r + d_2$. We overcome the $|\mathcal X(C) \setminus C| = 0$ obstruction by dropping pair-repetition and using **odd-multiplicity punctured compression** — the first systematic non-pair-repeated overlapping-$W$ construction:

### Theorem B (Odd-Multiplicity Punctured Compression & Exterior-Algebra Pairing)

Let $C \subseteq \mathbb F_2^L$ be a mod-2 self-triorthogonal code ($C^{\star 2} \subseteq C^\perp$) of dimension $r$ with rows $x(1), \dots, x(L) \in \mathbb F_2^r$, and let $P = \{p_1, q_1, \dots, p_t, q_t\} \subset [L]$ be $2t$ punctured coordinates leaving $S := [L] \setminus P$ of size $s = L - 2t$ and punctured code $U := C|_S \in \mathbb F_2^{s \times r}$. Suppose there exist vectors $g^{(p_i)}, g^{(q_i)} \in \mathbb F_2^s$ ($i = 1, \dots, t$) satisfying:
1. **(Rank-1 lift on $S$):** $\sum_{a \in g^{(u)}} x(a) x(a)^T = x(u) x(u)^T$ over $\mathbb F_2$ for every $u \in P$. (Equivalently, the extended vector $c^{(u)} \in \mathbb F_2^L$ with $c^{(u)}|_S = g^{(u)}$ and $c^{(u)}|_P = e_u$ lies in $(C^{\star 2})^\perp$!)
2. **(Symplectic pairing on $P$):** Define $h_i := \sum_{a \in g^{(p_i)} \cap g^{(q_i)}} x(a) \in \mathbb F_2^r$ ($i = 1, \dots, t$). Suppose $h_i \neq 0$ for all $i \in [t]$, and all inter-pair overlaps are triangularly compatible: for $1 \le j < i \le t$,
   $$\sum_{a \in g^{(u_i)} \cap g^{(v_j)}} x(a) \in \{0, h_j\} \qquad \forall u_i \in \{p_i, q_i\},\; v_j \in \{p_j, q_j\}$$
   (with the clean special case where all inter-pair overlaps vanish identically).

Then for **ANY** base multiplicities $b_a \ge 0$ ($a \in S$) and punctured extra-pair multiplicities $b'_u \ge 0$ ($u \in P$), placing $2 b_a$ copies of $e_a$ ($a \in S$) and **$2 b'_u + 1$ (ODD)** copies of $g^{(u)}$ ($u \in P$) as columns of $W \in \mathbb F_2^{s \times 2k}$ ($k := \sum_{a \in S} b_a + \sum_{u \in P} b'_u + t$, $T_0 = 2k + (L - 2t)$) produces a valid mod-2 self-triorthogonal $Z$-checked encoding (Line 03 Theorem 1) whose swap columns are:
- $x(a)$ with multiplicity $b_a$ ($a \in S$),
- $x(u)$ with multiplicity $b'_u$ ($u \in P$), and
- $t$ **brand-new swap columns** $h_1, \dots, h_t$ (which need NOT lie in $\mathcal X(C)$!) at **reduced parity overhead $s = L - 2t$**.

#### Proof of Theorem B

Check all three conditions of Line 03 Theorem 4:
1. **(C3) per column:** Every column $g$ of $W$ is either $e_a$ ($\Phi_S(e_a) = x(a) x(a)^T$) or $g^{(u)}$ ($\Phi_S(g^{(u)}) = x(u) x(u)^T$ by Hypothesis 1).
2. **(C1) global cubic sum:** Since $2 b_a$ is even and $2 b'_u + 1$ is **odd**, the cubic sum over $W$ plus the $s$ bottom parity qubits $S$ is
   $$\sum_{t=1}^{2k} y_t^{\otimes 3} + \sum_{a \in S} x(a)^{\otimes 3} \;\equiv\; \sum_{u \in P} (2 b'_u + 1)\, x(u)^{\otimes 3} + \sum_{a \in S} x(a)^{\otimes 3} \;\equiv\; \sum_{a \in [L]} x(a)^{\otimes 3} \;=\; 0 \pmod 2,$$
   because the original code $C$ is self-triorthogonal! Notice why pair-repetition fails here while odd multiplicity succeeds: the $2t$ odd copies of $g^{(u)}$ **replace** the $2t$ missing parity qubits $P$ inside the cubic sum $\sum_{a \in [L]} x(a)^{\otimes 3} = 0$!
3. **(C4) exact symplectic decoupling:** For each $u \in P$, label its $2 b'_u + 1$ column indices in $G_V$ as $e^{(u)}_0$ (the odd representative) and $e^{(u)}_1, \dots, e^{(u)}_{2 b'_u}$.
   - Define the $2 b'_u$ shifted vectors $\tilde e^{(u)}_r := e^{(u)}_r + e^{(u)}_0$ ($r = 1, \dots, 2 b'_u$). Each $\tilde e^{(u)}_r$ has bottom $S$-vector $g^{(u)} + g^{(u)} = 0$, so it is **completely decoupled** from EVERY base bucket $S$ and EVERY other $u' \in P$! Within $\{1, \dots, 2 b'_u\}$, $\tilde e^{(u)}_r$ and $\tilde e^{(u)}_{r'}$ ($r \neq r'$) meet solely at index $e^{(u)}_0$, giving Gram matrix $x(u) \cdot (J_{2 b'_u} - I_{2 b'_u})$ — which yields $b'_u$ standard swap pairs with swap column $x(u)$!
   - Define the odd all-ones sum $\hat e^{(u)}_0 := e^{(u)}_0 + \sum_{r=1}^{2 b'_u} e^{(u)}_r + \sum_{a \in g^{(u)}} s_a$, where $s_a = \sum_{r=1}^{2 b_a} v_{a, r}$ is the raw base-bucket all-ones sum. Check:
     - Against $\tilde e^{(u)}_r$ ($1 \le r \le 2b'_u$): meets at $e^{(u)}_0$ and $e^{(u)}_r$, giving $2 x(u) \equiv 0 \pmod 2$!
     - Against any base vector $v_{a, r}$ ($a \in S$): bottom $S$-part of $\hat e^{(u)}_0$ is $(2 b'_u + 1) g^{(u)} \equiv g^{(u)}$, meeting $v_{a, r}$ at $a$ ($x(a)$ if $a \in g^{(u)}$), cancelled by $s_a$ ($(2 b_a - 1) x(a) \equiv x(a)$)!
     - Against $\hat e^{(v)}_0$ ($v \in P, v \neq u$): the top blocks are disjoint and the base shifts contribute $2 b_a x(a) \equiv 0 \pmod 2$, leaving purely the bottom $S$-overlap $\sum_{a \in g^{(u)} \cap g^{(v)}} x(a)$!
   - Thus on the $2t$ odd vectors $\{\hat e^{(p_i)}_0, \hat e^{(q_i)}_0\}_{i=1}^t$, pair $i$ has intra-pair pairing $B(z)(\hat e^{(p_i)}_0, \hat e^{(q_i)}_0) = h_i \cdot z$, and triangular Gram–Schmidt shifts (trivial when inter-pair overlaps are $0$) decouple all $t$ odd pairs cleanly into swap columns $h_1, \dots, h_t$! $\blacksquare$

### Corollary B.1 (Exterior-Algebra Construction on `RM(1,5)` — Exact Sharp Maximum $t_{\max} = 3$ & $+6.38\%$ Certified Jump!)

Take $C = \mathrm{RM}(1, 5)$ ($L = 32, r = 6, d_2 = 16$, slack $\Delta = 10$, $|\mathcal X(C) \setminus C| = 0$). Here $(C^{\star 2})^\perp = \mathrm{RM}(2, 5)^\perp = \mathrm{RM}(2, 5)$, so $\mathrm{RM}(2, 5) / \mathrm{RM}(1, 5) \cong \Lambda^2(\mathbb F_2^5)$ (dimension $10$). For any two lifts $c^{(u)}, c^{(v)} \in \mathrm{RM}(2, 5)$ with $c^{(u)}|_P = e_u, c^{(v)}|_P = e_v$ ($u \neq v \in P$), their overlap on $S$ against any $z \in \mathrm{RM}(1, 5)$ equals their full overlap on $\mathbb F_2^5$ (since $e_u \wedge e_v = 0$ on $P$!):
$$\langle g^{(u)} \wedge g^{(v)}, z|_S \rangle \;=\; |c^{(u)} \wedge c^{(v)} \wedge z|_{\mathbb F_2^5} \;=\; \langle \star(\mathrm{lt}_2(c^{(u)}) \wedge \mathrm{lt}_2(c^{(v)})), z \rangle \pmod 2,$$
where $\mathrm{lt}_2(c) \in \Lambda^2(\mathbb F_2^5)$ is the homogeneous degree-2 part of $c$, and $\star : \Lambda^4(\mathbb F_2^5) \xrightarrow{\sim} (\mathbb F_2^5)^*$ is Hodge duality (vanishing on the constant $\mathbf 1_{32} \in \mathrm{RM}(1, 5)$ since $\deg \le 4 < 5$).

1. **Explicit Construction ($t = 3, s = 26, k = 35, T_0 = 96, \tau = 2.7429$):** Fix any 6-point basis $P = \{0, 1, 2, 4, 8, 16\} \subset \mathbb F_2^5$ ($\mathrm{rank}(\mathrm{RM}(1,5)|_P) = 6$). Pair the 6 points with the **3 complementary 2-subset splits of $\{0, 1, 2, 3\}$**:
   $$(x_0 x_1,\; x_2 x_3), \qquad (x_0 x_2,\; x_1 x_3), \qquad (x_0 x_3,\; x_1 x_2),$$
   shifting each monomial by the unique $z \in \mathrm{RM}(1, 5)$ matching $e_u$ on $P$. Every intra-pair wedge equals $x_0 x_1 x_2 x_3 \implies h_i = e_{x_4} \notin \mathcal X(\mathrm{RM}(1, 5))$, and **ALL 12 inter-pair wedges vanish identically**! With $b_a = 1$ ($a \in S$) and $b'_u = 1$ ($u \in P$), the 35 swap columns have exact weight enumerator $\{0:1,\; 16:30,\; 19:32,\; 32:1\}$. Direct $\mathbb Z/8\mathbb Z$ verification passes 100% (unsigned & signed), and exact `Fraction` arithmetic at Pythagorean $u = 400/689, v = 561/689$ ($\lambda = 256/961, q_0 = 83142/10^5, M < 353/100 < 2^{18197/10000}$) certifies:
   $$c_{\mathrm{odd}}(\mathrm{RM}(1, 5)) \;\ge\; \frac{422{,}837{,}345}{33{,}825{,}382{,}368} \;=\; \mathbf{0.012500593\ldots} \;\gg\; 0.0117586 \quad (\mathbf{+6.38\%} \text{ over every non-overlapping } \mathrm{RM}(1,5)!).$$
   *(Unrounded optimum: `0.01250809` at $u = 0.581$, smashing the unconditional Transitive Jensen ceiling `0.011759` of all non-overlapping `RM(1,5)` encodings!)*

2. **Exact Sharpness Proof ($t_{\max}(\mathrm{RM}(1, 5)) = 3$):** On the 10-dimensional space $\Lambda^2(\mathbb F_2^5)$, the alternating form $A(\alpha)(M_1, M_2) := \langle \star(M_1 \wedge M_2), \alpha \rangle$ has **exact rank $6$** for every $\alpha \in \mathbb F_2^5 \setminus \{0\}$ (by $\mathrm{GL}(5, 2)$ transitivity; also exhaustively verified on all 31 nonzero $\alpha$ in `verify_line11.py`). Any $2t$-dimensional subspace $W \subseteq \Lambda^2(\mathbb F_2^5)$ (codimension $10 - 2t$) simultaneously block-diagonalized into $t$ swap pairs with swap columns $h_1, \dots, h_t \in \mathbb F_2^5$ satisfies
   $$2\big|\{i \in [t] : h_i \cdot \alpha = 1\}\big| \;=\; \mathrm{rank}(A(\alpha)|_W) \;\ge\; \mathrm{rank}(A(\alpha)) - 2(10 - 2t) \;=\; 4t - 14 \qquad \forall \alpha \in \mathbb F_2^5 \setminus \{0\}.$$
   - At **$t = 4$**: every nonzero $\alpha \in \mathbb F_2^5$ must satisfy $|\{i : h_i \cdot \alpha = 1\}| \ge 1$, meaning $\{h_1, h_2, h_3, h_4\}^\perp = \{0\}$ — **impossible** since 4 vectors cannot span $\mathbb F_2^5$!
   - At **$t = 5$**: every nonzero $\alpha$ must satisfy $|\{i : h_i \cdot \alpha = 1\}| = 3$, giving sum $\sum_{\alpha \neq 0} |\{i : h_i \cdot \alpha = 1\}| = 31 \cdot 3 = 93$ — **impossible** since each nonzero $h_i$ hits $16$ vectors $\alpha$, giving sum $16 \cdot 5 = 80 \neq 93$!
   Hence **$t = 3$ ($s = 26$) is the EXACT global maximum** of odd-multiplicity compression on `RM(1,5)`! $\blacksquare$

### Corollary B.2 (Exterior-Algebra Compression of `RM(2, 8)` to $t = 10, s = 236$)

Apply the exact same exterior-algebra mechanism to $C = \mathrm{RM}(2, 8)$ ($L = 256, r = 37, d_2 = 163$, slack $\Delta = 56$, $|\mathcal X(C) \setminus C| = 0$). Here $(C^{\star 2})^\perp = \mathrm{RM}(4, 8)^\perp = \mathrm{RM}(3, 8)$, and $\mathrm{RM}(3, 8) / \mathrm{RM}(2, 8) \cong \Lambda^3(\mathbb F_2^8)$ (dimension $\binom{8}{3} = 56$). For any $c^{(u)}, c^{(v)} \in \mathrm{RM}(3, 8)$ matching $e_u, e_v$ on a full-rank 20-point set $P \subset \mathbb F_2^8$, their overlap on $S$ against $z \in \mathrm{RM}(2, 8)$ is the Hodge dual in $\Lambda^2(\mathbb F_2^8)^*$:
$$c(g^{(u)}, g^{(v)}) \;=\; \star\big(\mathrm{lt}_3(c^{(u)}) \wedge \mathrm{lt}_3(c^{(v)})\big) \in \Lambda^2(\mathbb F_2^8)^* \subset \mathbb F_2^{37}.$$
Choosing the **$\frac{1}{2}\binom{6}{3} = 10$ complementary 3-subset splits $(A, B)$ of $\{0, 1, 2, 3, 4, 5\}$** produces **$t = 10$ pairs** ($L = 256 \to s = 236$, $k = 236 + 20 + 10 = 266$, $T_0 = 768$, $\tau = 2.8872$) where:
- Every intra-pair wedge equals $x_0 x_1 x_2 x_3 x_4 x_5 \implies h_i = e_{x_6 x_7} \notin \mathcal X(\mathrm{RM}(2, 8))$;
- **ALL $\binom{10}{2} \cdot 4 = 180$ inter-pair cross-overlaps are identically $0$**!

Verified 100% directly mod-8 (unsigned & random signed) in `verify_line11.py` Check 4b, lifting `RM(2, 8)` from `0.012325` (non-overlapping max) to **`0.012663`** (`+2.74%`).

---

## Section 4: Theorem C — Punctured-Glue Construction & New All-Time World Records on $c_T$

Theorem A proved that `RM(2,7)` cannot accept overlapping buckets *in situ* because it has zero slack ($s = r + d_2$). Yet `RM(2,7)` has **massive excess dimension**: its rate is $29/128$, while its optimal `S41807` information quantity is $I \approx 26.22$ — wasting $2.78$ bits of dimension on the dual penalty while paying the full $s = 128$ parity cost!

**Key Idea:** *Create slack artificially by puncturing $p < d^\perp(\mathrm{RM}(2,7)) = 8$ coordinates from each of $N$ blocks of `RM(2,7)` (shrinking $s = 128 \to 128 - p$), and restore 8-divisibility (or mod-2 self-triorthogonality) globally by gluing the $p$ punctured coordinates across the $N$ blocks with independently permuted outer codes $B_1, \dots, B_p$!*

### Theorem C (Punctured-Glue Construction $\mathcal C_p(C; B_1, \dots, B_p)$ & $(\beta, \gamma)$-Tilted Exact Dual Markov Chain)

Let $C \subseteq \mathbb F_2^L$ be a linear code of dimension $r_C$, minimum distance $d(C)$, and dual distance $d^\perp(C)$. Let $1 \le p < \min(d(C), d^\perp(C))$, let $N \ge 1$, and let $B_1, \dots, B_p \subseteq \mathbb F_2^N$ be linear codes. For each block $c \in [N]$, choose an ordered $p$-tuple $P^{(c)} \subset [L]$ of distinct coordinates, set $S^{(c)} := [L] \setminus P^{(c)}$ ($s := |S^{(c)}| = L - p$), define the shortened code $C_0(P^{(c)}) := \{z|_{S^{(c)}} : z \in C,\; z|_{P^{(c)}} = 0\}$ ($\dim = r_C - p$), and pick dual lifting vectors $f^{(c)}_1, \dots, f^{(c)}_p \in C$ with $f^{(c)}_i|_{P^{(c)}} = e_i$ (which exist because $p < d^\perp(C)$ forces $\mathrm{ev}_{P^{(c)}} : C \to \mathbb F_2^p$ to be surjective). Define the **punctured-glue code** $\mathcal C_p \subseteq \mathbb F_2^{N s}$ by
$$\mathcal C_p \;:=\; \bigoplus_{c=1}^N C_0(P^{(c)}) \;+\; \left\{\sum_{c=1}^N \sum_{i=1}^p b^{(i)}_c \big(f^{(c)}_i|_{S^{(c)}} \otimes e_c\big) \;:\; b^{(i)} \in B_i\right\}.$$

Then:
1. **(Exact Dimension):** $\dim(\mathcal C_p) = N(r_C - p) + \sum_{i=1}^p \dim(B_i)$ (injectivity holds since $p < d(C)$).
2. **(Exact Divisibility / Self-Triorthogonality):**
   - If $C$ and all $B_1, \dots, B_p$ are **triply-even (8-divisible)**, then $\mathcal C_p$ is **triply-even (8-divisible)** (hence eligible for **`S41807` verbatim**!).
   - If $C$ and all $B_1, \dots, B_p$ are **mod-2 self-triorthogonal** ($C^{\star 2} \subseteq C^\perp$, $B_i^{\star 2} \subseteq B_i^\perp$), then $\mathcal C_p$ is **mod-2 self-triorthogonal** (hence eligible for **Line 02 Theorem 4 / Line 03 Theorem 1**!).
   - *(Bonus)* Every punctured coordinate $(c, i)$ also furnishes a **free zero-cross-overlap pair-repeated overlapping bucket** $g^{(c,i)} := f^{(c)}_i|_{S^{(c)}} \otimes e_c$ at $\tau_{\mathrm{inc}} = 2.000$ whenever desired (though $b_p = 0$ is strictly optimal for `RM(2,7)` since $b_p \ge 1$ inflates $\theta_1$).
3. **($(\beta, \gamma)$-Tilted Exact Walsh–Hadamard Dual Markov Chain):** Fix multiplicity parameters $b \in \{1, 2\}$ ($s_1$ ones and $s - s_1$ twos per block, $K_{\mathrm{blk}} = 2s - s_1$, $T_{0,\mathrm{blk}} = 2 K_{\mathrm{blk}} + s$) and $q_0 \in (0, 1)$. For $t \in \{0, \dots, p\}$, define the exact block-averaged coset moment
   $$\overline M_t(q_0) \;:=\; \frac{1}{\binom{L}{p}\binom{p}{t}\binom{s}{s_1}} \sum_{w=0}^L A_w(C) \binom{w}{t}\binom{L - w}{p - t} \sum_{j_1} \binom{w - t}{j_1}\binom{s - (w - t)}{s_1 - j_1} q_0^{2(w - t) - j_1},$$
   and its Krawtchouk (Walsh–Hadamard) transform $\widehat f_k := \sum_{t=0}^p K_t(k; p)\,\overline M_t(q_0)$ ($k = 0, \dots, p$), with $\overline M_{\mathrm{tot}} := \widehat f_0 = \sum_{t=0}^p \binom{p}{t}\overline M_t(q_0)$.
   Suppose $\widehat f_k > 0$ for all $k = 0, \dots, p$, and let $\beta > 0, \gamma \in (0, 1]$ satisfy
   $$\frac{\widehat f_k}{\widehat f_0} \;\le\; \beta\,\gamma^k \qquad \forall k \in \{1, \dots, p\}.$$
   Let $B_i = \pi_i(B_{i,0})$ for independent uniform permutations $\pi_1, \dots, \pi_p \in S_N$, where $B_{i,0}^\perp$ has weight enumerator $C^{(i)}_w$. Define the unscaled tilted Markov weights $\widetilde W_0[v] := \delta_{v, 0}$ and, for $j = 1, \dots, p$,
   $$\widetilde W_j[v] \;:=\; \sum_{w=0}^N C^{(j)}_w \gamma^w \sum_{u = \max(0, v - w)}^v \widetilde W_{j-1}[u]\, \frac{\binom{u}{w - (v - u)} \binom{N - u}{v - u}}{\binom{N}{w}},$$
   and set $S_{\mathrm{tilt}} := \sum_{v=0}^N \widetilde W_p[v]\,\beta^v$. Then there exists a deterministic choice of $(\pi_1, \dots, \pi_p, \{P^{(c)}, D^{(c)}\}_{c=1}^N)$ whose code $\mathcal C_p$ and weight assignment $D$ satisfy:
   $$I_{\mathrm{blk}}(\mathcal C_p, D; q_0) \;:=\; \frac{\dim(\mathcal C_p) - \log_2 M_{\mathcal C_p, D}(q_0)}{N} \;\ge\; r_C - \log_2(\overline M_{\mathrm{tot}}) - \frac{1}{N}\log_2(S_{\mathrm{tilt}}).$$

#### Proof of Theorem C

1. **Injectivity & Divisibility:** Every codeword $z \in \mathcal C_p$ corresponds to unique lifts $\tilde u_c \in C$ ($c \in [N]$) satisfying $\tilde u_c|_{P^{(c)}} = (b^{(1)}_c, \dots, b^{(p)}_c)$ with $b^{(i)} \in B_i$. If $z = 0$, then $|\mathrm{supp}(\tilde u_c)| \le p < d(C) \implies \tilde u_c = 0 \implies b^{(i)} = 0$, proving injectivity and $\dim(\mathcal C_p) = N(r_C - p) + \sum_i \dim(B_i)$. On $S^{(c)} = [L] \setminus P^{(c)}$,
   $$|z| = \sum_{c=1}^N \big(|\tilde u_c| - |\tilde u_c|_{P^{(c)}}|\big) = \sum_{c=1}^N |\tilde u_c| - \sum_{i=1}^p |b^{(i)}|,$$
   which is $0 \pmod 8$ whenever $C$ and all $B_i$ are 8-divisible. Likewise, for any three codewords $z^{(1)}, z^{(2)}, z^{(3)} \in \mathcal C_p$ (including repeated entries),
   $$|z^{(1)} \wedge z^{(2)} \wedge z^{(3)}| = \sum_{c=1}^N |\tilde u^{(1)}_c \wedge \tilde u^{(2)}_c \wedge \tilde u^{(3)}_c| - \sum_{i=1}^p |b^{(1,i)} \wedge b^{(2,i)} \wedge b^{(3,i)}| \equiv 0 \pmod 2$$
   whenever $C$ and all $B_i$ are mod-2 self-triorthogonal.

2. **Block Averaging:** For fixed $\pi_1, \dots, \pi_p$ and independent uniform ordered $p$-tuples $P^{(c)}$ and uniform $s_1$-subsets $D^{(c)} \subset S^{(c)}$ ($c \in [N]$), a fixed codeword $u \in C$ of weight $w$ hits a fixed $y \in \mathbb F_2^p$ of weight $t$ on $P^{(c)}$ with exact probability $\frac{\binom{w}{t} t! \cdot \binom{L-w}{p-t}(p-t)!}{\binom{L}{p} p!} = \frac{\binom{w}{t}\binom{L-w}{p-t}}{\binom{L}{p}\binom{p}{t}}$, and conditioned on $|u|_{P^{(c)}}| = t$ its restricted weight on $S^{(c)}$ is $w - t$, so averaging $q_0^{2(w-t) - |u|_{S^{(c)}} \cap D^{(c)}|}$ over $D^{(c)}$ gives $\overline M_t(q_0)$ independently of $P^{(c)}$. By independence across $c = 1, \dots, N$,
   $$\mathbb E_{P, D}[M_{\mathcal C_p, D}(q_0)] = \sum_{b \in B_1 \times \cdots \times B_p} \prod_{c=1}^N \overline M_{|y_c(b)|}, \qquad y_c(b) := (b^{(1)}_c, \dots, b^{(p)}_c) \in \mathbb F_2^p.$$

3. **Walsh–Hadamard Dual Expansion & Cancellation of $2^{\sum \dim(B_i) - pN}$:** Writing $\overline M_{|y|} = 2^{-p} \sum_{s \in \mathbb F_2^p} (-1)^{s \cdot y} \widehat f_{|s|}$ and summing over $b^{(i)} \in B_i$ yields character orthogonality $\sum_{b^{(i)} \in B_i} (-1)^{s^{(i)} \cdot b^{(i)}} = |B_i|\,\mathbf 1_{s^{(i)} \in B_i^\perp}$, giving the **exact identity**:
   $$\mathbb E_{P, D}[M_{\mathcal C_p, D}(q_0)] = 2^{\sum_{i=1}^p \dim(B_i) - pN} \cdot \widehat f_0^N \sum_{s^{(1)} \in B_1^\perp, \dots, s^{(p)} \in B_p^\perp} \prod_{c=1}^N \frac{\widehat f_{|s_c|}}{\widehat f_0}.$$
   Since $\widehat f_k > 0$ and $\widehat f_k / \widehat f_0 \le \beta \gamma^k$ for all $k = 1, \dots, p$ (while $\widehat f_0 / \widehat f_0 = 1$), every tuple $(s^{(1)}, \dots, s^{(p)})$ obeys
   $$\prod_{c=1}^N \frac{\widehat f_{|s_c|}}{\widehat f_0} = \prod_{c : |s_c| \ge 1} \frac{\widehat f_{|s_c|}}{\widehat f_0} \le \prod_{c : |s_c| \ge 1} \big(\beta \gamma^{|s_c|}\big) = \beta^{U(s^{(1)}, \dots, s^{(p)})} \cdot \gamma^{\sum_{i=1}^p |s^{(i)}|},$$
   where $U(s^{(1)}, \dots, s^{(p)}) := |\bigcup_{i=1}^p \mathrm{supp}(s^{(i)})|$.

4. **Hypergeometric Markov Chain & First-Moment Existence:** Because $(\pi_i(B_{i,0}))^\perp = \pi_i(B_{i,0}^\perp)$, averaging over independent uniform $\pi_1, \dots, \pi_p \in S_N$ makes the supports $A_i = \mathrm{supp}(s^{(i)})$ independent uniformly random subsets of $[N]$ of sizes $|s^{(i)}|$. Conditioned on $|A_1 \cup \cdots \cup A_{j-1}| = u$ and $|A_j| = w$, $|A_1 \cup \cdots \cup A_j| = u + k$ occurs with exact hypergeometric probability $\binom{u}{w-k}\binom{N-u}{k}/\binom{N}{w}$. Thus $\mathbb E_{\pi}[\sum_{s^{(i)} \in B_i^\perp} \beta^U \gamma^{\sum |s^{(i)}|}] = S_{\mathrm{tilt}}$ identically! By the first-moment method, there exists a deterministic $(\pi^*, P^*, D^*)$ with $M_{\mathcal C^*, D^*}(q_0) \le 2^{\sum \dim(B_i) - pN} \overline M_{\mathrm{tot}}^N S_{\mathrm{tilt}}$. Dividing $|\mathcal C^*| = 2^{N(r_C - p) + \sum \dim(B_i)} = 2^{r_C N} \cdot 2^{\sum \dim(B_i) - pN}$ by this bound **cancels $2^{\sum \dim(B_i) - pN}$ identically**, giving $I_{\mathrm{blk}} \ge r_C - \log_2(\overline M_{\mathrm{tot}}) - \frac{1}{N}\log_2(S_{\mathrm{tilt}})$. $\blacksquare$

### Remark 4.1 (Why $\mathrm{RM}(1,4)$ and $\mathrm{Rep}_2$ Are the Two Extremal Outer Codes)

The large-weight collision threshold of $p$ outer codes $B_1, \dots, B_p$ of rates $\rho_1, \dots, \rho_p$ requires $\sum_{i=1}^p (1 - \rho_i) < -\log_2(\beta) - \frac{p}{2}\log_2(\gamma)$, while the small-weight penalty is controlled by $d^\perp(B_i)$.
- Among **8-divisible (triply-even)** codes, $\mathrm{RM}(1,4)$ ($[16, 5, 8]$, $\rho = 5/16 = 0.3125$, $d^\perp = 4$) achieves the highest known rate with zero weight-2 dual words (beating both `RM(2,7)` $[\rho = 29/128, d^\perp = 8]$ and `Tensor[128,31,8]` $[\rho = 31/128, d^\perp = 4]$ as outer codes, which peak at `0.0134118` and `0.0134151` at $p = 2$).
- Among **mod-2 self-triorthogonal** codes, $B \subseteq B^{\star 2} \subseteq B^\perp$ enforces $\rho_B \le 1/2$, with equality $\iff B = B^{\star 2} = B^\perp$ is a subalgebra of $\mathbb F_2^N$ with even-sized atoms $\iff$ **$B$ is permutation-equivalent to $\mathrm{Rep}_2^{\oplus (N/2)}$**! Mixing $1$ copy of $\mathrm{RM}(1,4)^{\oplus (N/16)}$ with $6$ copies of $\mathrm{Rep}_2^{\oplus (N/2)}$ at $p = 7$ slashes the weight-2 dual penalty while keeping $\sum (1 - \rho_i) = \frac{11}{16} + 3 = 3.6875$ safely below the collision wall!

### Certified Exact-Rational World Records (Verified in `verify_line11.py`)

Both certificates evaluate the unscaled integer Markov chain $\widetilde W_j[v]$ using exact integer `ceil_div` upper bounds (completely immune to floating-point/scaling amplification!) with **zero floating-point operations anywhere in any certified inequality**:

#### Certificate 1 — Pure `S41807` Triply-Even All-Time Record (`0.013435639240`)
- **Code:** $\mathcal C_4(\mathrm{RM}(2,7); \pi_1(\mathrm{RM}(1,4)^{\oplus 16}), \dots, \pi_4(\mathrm{RM}(1,4)^{\oplus 16}))$ ($N = 256, L_{\mathrm{tot}} = 31744, \dim = 6720$, **100% 8-divisible / inside `S41807` verbatim**).
- **Parameters:** $p = 4, s = 124, s_1 = 33, K_{\mathrm{blk}} = 215, T_{0,\mathrm{blk}} = 554$, Pythagorean $u = 385/673, v = 552/673, \lambda = 242/937, q_0 = 83608929/10^8 > 2^{-\lambda}$, tilt $\gamma = 47/50, \beta = 252989/2500000$.
- **Exact Integer Inequalities Verified:**
  - $\overline M_{\mathrm{tot}} < U_M = 12969801/10^6 < 2^{36971/10000}$;
  - $S_{\mathrm{tilt}} \le S_{\mathrm{ub}} < U_S = 2664349/10^6 < 2^{707/500}$;
  - $I_{\mathrm{lb}} = 29 - \frac{36971}{10000} - \frac{707}{128000} = \frac{16190321}{640000}$, admissibility $0 < v/(1 + u - I_{\mathrm{lb}}/215) < 1$;
  - **$c_T \ge \frac{21{,}793{,}579{,}920}{1{,}622{,}072{,}424{,}733} = 0.013435639240\ldots$** (`0.83s` locally). *(Scaling to $N = 512$ reaches `0.01343632`.)*

#### Certificate 2 — Mod-2 Self-Triorthogonal All-Time Record (`0.013447763907`)
- **Code:** $\mathcal C_7(\mathrm{RM}(2,7); \pi_1(\mathrm{RM}(1,4)^{\oplus 16}), \pi_2(\mathrm{Rep}_2^{\oplus 128}), \dots, \pi_7(\mathrm{Rep}_2^{\oplus 128}))$ ($N = 256, L_{\mathrm{tot}} = 30976, \dim = 6480$, **100% mod-2 self-triorthogonal / Line 02 Thm 4**; note $p = 7 < d^\perp(\mathrm{RM}(2,7)) = 8$, so every $7$-subset $P^{(c)} \subset [128]$ is automatically full rank!).
- **Parameters:** $p = 7, s = 121, s_1 = 33, K_{\mathrm{blk}} = 209, T_{0,\mathrm{blk}} = 539$, Pythagorean $u = 228/397, v = 325/397, \lambda = 144/553, q_0 = 10435721/12500000 > 2^{-\lambda}$, tilt $\gamma = 24/25, \beta = 371479/5000000$.
- **Exact Integer Inequalities Verified:**
  - $\overline M_{\mathrm{tot}} < U_M = 180485579/10^7 < 2^{41739/10000}$;
  - $S_{\mathrm{tilt}} \le S_{\mathrm{ub}} < U_S = 43893257/40000 < 2^{101/10}$;
  - $I_{\mathrm{lb}} = 29 - \frac{41739}{10000} - \frac{101}{2560} = \frac{7931727}{320000}$, admissibility $0 < v/(1 + u - I_{\mathrm{lb}}/209) < 1$;
  - **$c_T \ge \frac{25{,}468{,}775{,}397}{1{,}893{,}904{,}114{,}669} = 0.013447763907\ldots$** (`1.91s` locally). *(Scaling to $N = 512$ reaches `0.01344874`.)*

*Concrete Algebraic & Direct Mod-8 Sanity Checks:* `verify_line11.py` additionally builds concrete $N = 16$ instances of $\mathcal C_4(\mathrm{RM}(2,7); \mathrm{RM}(1,4)^4)$ ($[1984, 420]$, **exhaustively** verified 8-divisible across all $9{,}583$ nonzero generator pairs!), $\mathcal C_7(\mathrm{RM}(2,7); \mathrm{RM}(1,4) + \mathrm{Rep}_2^6)$ ($[1936, 405]$, **exhaustively** verified $Z^{\star 2} \subseteq Z^\perp$ across all $7{,}178$ nonzero generator pairs and confirmed non-8-divisible!), and $\mathcal C_2(\mathrm{RM}(1,4); \mathrm{RM}(1,4) + \mathrm{Rep}_2)$ ($[224, 61]$ with mixed $b_a \in \{1, 2\}$, **100% direct $\mathbb Z/8\mathbb Z$ unsigned & signed verified**!).

---

## Section 5: Attack 3 — Exact $\alpha = s/r$ Ceilings, Cyclic Small-$\alpha_{\mathrm{comp}}$ Scan, and Diagnosis of the `0.014` Wall (Theorem D)

Why did neither overlapping buckets on `RM(2,7)`/`RM(2,8)`/`RM(3,10)` nor punctured-glue reach `0.014` (`S41810`)? Combining Line 03 Theorem 2 ($T_0 = 2k + s \ge 2k + r + d_2$, i.e., $\tau \ge 2 + \alpha R$ where $\alpha := s/r \ge 1 + d_2/r =: \alpha_{\mathrm{comp}}$) with the MacWilliams–Jensen ceiling $R \le 1 - \log_2(1 + 2^{-\lambda(u)})$ yields an **unconditional ceiling $c_{\max}(\alpha)$** depending ONLY on $\alpha = s/r$!

*(Note: following Line 20's referee correction of Line 03 Thm 3, the unconditional $Z$-checked ceiling is $\alpha \ge 2 \implies c_{\max}(2) = \mathbf{0.016342}$, while $\gamma = d_2/r \ge 2 \implies \alpha \ge 3$ gives the conditional ceiling $c_{\max}(3) = \mathbf{0.015412}$.)*

### Theorem D (Exact $\alpha = s/r$ Ceilings & Necessary Condition to Break `0.014`)

For ANY $Z$-checked linear encoding on a base code $U \subseteq \mathbb F_2^s$ of dimension $r$ (even with arbitrary overlapping buckets and arbitrary multiplicity $k$), $\tau = 2 + s/k \ge 2 + (s/r) R = 2 + \alpha R$, where $\alpha = s/r \ge 1 + d_2/r$. Maximizing $c(u, R) = \frac{(1 - u) R}{(2 + \alpha R)(1 + u - R)}$ subject to $0 < R \le 1 - \log_2(1 + 2^{-\lambda(u)})$ gives:

| Code / Regime | $L$ | $r$ | $d_2$ | $\alpha_{\mathrm{full}} = L/r$ | $\alpha_{\mathrm{comp}} = (r+d_2)/r$ | Ceiling $c_{\max}(\alpha_{\mathrm{full}})$ | Ceiling $c_{\max}(\alpha_{\mathrm{comp}})$ | Can Break `0.014`? |
|---|---|---|---|---|---|---|---|---|
| Unconditional ($\gamma \ge 1$) | — | — | — | — | $2.0000$ | — | `0.016342` | — |
| Conditional ($\gamma \ge 2$) | — | — | — | — | $3.0000$ | — | `0.015412` | — |
| **`0.014` Threshold** | — | — | — | — | **`4.890`** | — | **`0.014000`** | **EXACT WALL** |
| `RM(1, 4)` | $16$ | $5$ | $11$ | $3.2000$ | $3.2000$ | `0.015247` | `0.015247` | $d^\perp=4$ kills it (`0.013056`) |
| **`RM(2, 7)`** | $128$ | $29$ | $99$ | $4.4138$ | $4.4138$ | **`0.014321`** | **`0.014321`** | Rigid (Thm A); $\mathcal C_7$: **`0.013448`** |
| `Tensor[128, 31, 8]` | $128$ | $31$ | $85$ | $4.1290$ | $3.7419$ | `0.014526` | `0.014817` | $B_4=224$; $\mathcal C_p$: `0.013391` |
| `Kron[240, 69, 8]` | $240$ | $69$ | $171$ | $3.4783$ | $3.4783$ | `0.015024` | `0.015024` | $d^\perp=4, B_4/L=7.0$ (`0.01308`) |
| `BC(Steane7, RM27)` | $896$ | $120$ | $560$ | $7.4667$ | $5.6667$ | `0.01246` | `0.01349` | **NO** ($< 0.014$ even compressed!) |
| **`RM(2, 8)`** | $256$ | $37$ | $163$ | $6.9189$ | $5.4054$ | `0.012821` | **`0.013673`** | **NO** ($< 0.014$ even at $s=200$!) |
| **`RM(3, 10)`** | $1024$ | $176$ | $848$ | $5.8182$ | $5.8182$ | **`0.013426`** | **`0.013426`** | **NO** (Rigid Thm A & $< 0.014$!) |
| Cyclic `[86, 17]` ($d^\perp=6$) | $86$ | $17$ | $61$ | $5.0588$ | $4.5882$ | `0.013888` | `0.014201` | $d^\perp=6$; odd-comp `0.012810` |

### Attack 3 Survey Findings (High-Rate Mod-2 Triorthogonal & Cyclic Codes)

1. **Exhaustive Cyclic / Extended-Cyclic Mod-2 Self-Triorthogonal Scan ($n \le 513$, `scan_all_small_alpha.py`):**
   We scanned all odd lengths $n \le 513$ for binary cyclic / extended-cyclic codes with $C^{\star 2} \subseteq C^\perp$, BCH dual distance $d^\perp \ge 4$, and compressed ratio $\alpha_{\mathrm{comp}} = 1 + d_2/r < 4.35$ (and separately all $d^\perp \ge 6$ with $\alpha_{\mathrm{comp}} < 4.89$):
   - Among $d^\perp \ge 8$: **`RM(2,7)`** ($[128, 29], d^\perp=8, \alpha = 4.4138$) was the **UNIQUE** cyclic/extended-cyclic survivor below the `0.014` threshold $\alpha < 4.89$!
   - Among $d^\perp \ge 6$: we discovered a genuinely **non-doubly-even** (weights $\equiv 2 \pmod 4$) mod-2 self-triorthogonal extended-cyclic code **`[86, 17]`** ($n = 85$, $d^\perp = 6$, $d_2 = 61$, slack $8$, $\alpha_{\mathrm{comp}} = 78/17 = 4.5882 < 4.89$). Applying Theorem B odd-multiplicity compression ($86 \to 78$) lifted its exponent from `0.012519` to `0.012810`, still limited by its $d^\perp = 6$ dual penalty.
2. **Punctured-Glue on Other Inner Codes:**
   - `Tensor[128, 31, 8]` ($B_2 = 0, B_4 = 224$): Punctured-Glue raises it from `0.013316` to `0.013391` (ideal $\rho_B = 5/16$ at $p = 3$), beating `S41809` but trailing `RM(2,7)` due to $B_4 = 224$.
   - `RM(1, 4)` ($[16, 5, 8]$): Punctured-Glue with $p = 3, b_p = 1$ lifts it from `0.013056` all the way to `0.013366` (ideal $\rho_B = 5/16$).
3. **Mirandola–Zémor Obstruction Against Naive Doubled High-Rate Codes:**
   Any doubled code $U = (A, A) \subseteq \mathbb F_2^{2L}$ is automatically mod-2 self-triorthogonal, and its dual has $d^\perp = 2$ (from $(e_i, e_i)$). Attempting to keep $d_2(A)$ small while pushing $\rho_U = r/(2L) > 0.2045$ runs directly into Mirandola–Zémor's Kneser bound $d_2(A) \ge 2r - \dim(\mathrm{Stab}(A^{\star 2}))$: unless $A^{\star 2}$ itself has large stabilizer (which creates weight-2/4 dual words, killing $I$), $s \ge r + d_2 \ge 3r - 1$ cannot break $d^\perp$ simultaneously.

**Exact Diagnosis of What Is Needed to Smash `0.014` Inside $Z$-Checked Codes:**
To cross `0.014` inside the $Z$-checked framework (Line 03 Thm 1), one must construct a mod-2 self-triorthogonal code $U$ (possibly via Punctured-Glue or non-cyclic algebraic geometry / quadratic-residue / Grassmann codes) achieving **ALL THREE simultaneously**:
1. $\alpha_{\mathrm{comp}} = 1 + d_2/r < 4.89$ (ideally $\le 4.1$, so $c_{\max}(\alpha) \ge 0.01455$),
2. $d^\perp(U) \ge 6$ (ideally $d^\perp \ge 8$, or tiny $B_4/L \ll 0.5$), and
3. Either nonzero slack $L - r - d_2 > 0$ exploitable via Theorem B / Theorem 5, OR excess dimension convertible via Theorem C Punctured-Glue!

---

## Section 6: Verification Artifacts

All results are verified deterministically by [`attacks/round66-exponent-push/verify_line11.py`](file:///Users/farrokhlabib/Documents/github/stabrank-research/attacks/round66-exponent-push/verify_line11.py).

**Exact local execution command & output:**
```
$ uv run --with numpy python -u scripts/run_capped.py --gib 1 --floor 10 attacks/round66-exponent-push/verify_line11.py
==============================================================================
Round 66 — Wave 2, Line 11: Exact-Rational & Direct Mod-8 Verification Suite
==============================================================================
[PASS] CERT 1 — PURE TRIPLY-EVEN RECORD (100% INSIDE S41807 VERBATIM):
       N=256, p=4 (4 RM(1,4) + 0 Rep_2), s=124, s1=33, K_blk=215, T0_blk=554
       c_T >= 21793579920/1622072424733 = 0.013435639240  (> Line 02 Cert B = 0.013387973566, time 0.83s)
[PASS] CERT 2 — MOD-2 SELF-TRIORTHOGONAL ALL-TIME RECORD (LINE 02 THM 4):
       N=256, p=7 (1 RM(1,4) + 6 Rep_2), s=121, s1=33, K_blk=209, T0_blk=539
       c_T >= 25468775397/1893904114669 = 0.013447763907  (> Line 02 Cert B = 0.013387973566, time 1.91s)
[PASS] Concrete Punctured-Glue Algebraic & Mod-8 Checks (0.85s):
       C_4(RM(2,7); RM(1,4)^4) [1984, 420]: EXHAUSTIVE 8-divisible verified (9583 nz pairs)!
       C_7(RM(2,7); RM(1,4)+Rep_2^6) [1936, 405]: EXHAUSTIVE Z^{*2}<=Z^perp verified (7178 nz pairs, non-8-div)!
       C_2(RM(1,4); RM(1,4)+Rep_2) [224, 61] mixed b in {1,2}: 100% DIRECT MOD-8 VERIFIED (unsigned + signed)!
[PASS] Check 3 (Refutation of m <= s - d_2 & Repaired Thm 5, 0.03s):
       Cub7_s40 (r=7, s=40, d2=28, s-d2=12): m=14 > 12 (rk=14, eta=0.350), mod-8 PASS for b=(1,1),(2,2),mixed!
       Cub7_s40+1 (r=8, s=40, d2=29, s-d2=11): m=12 > 11, mod-8 PASS for b=(2,1)!
       Cub7_s48 (r=7, s=48, d2=28): m=20 (eta=20/48=0.4167 > 1/3!), mod-8 PASS!
[PASS] Check 4a (Theorem B — RM(1,5) exact maximum t=3, s=26, 0.00s):
       L=32 -> s=26 (t=3, ALL 12 cross-overlaps=0!), k=35, T0=96, tau=2.7429, 100% mod-8 PASS!
       Exact Fraction cert: c_odd(RM(1,5)) >= 422837345/33825382368 = 0.012500593 >> 0.011759 (+6.38%!)
       All 31 nonzero Lambda^2(F_2^5) forms verified rank 6 => t_max(RM(1,5)) = 3 is EXACT!
[PASS] Check 4b (Theorem B — RM(2,8) exterior-algebra t=10, 0.17s):
       L=256 -> s=236, k=266, T0=768, tau=2.8872, all 180 cross-overlaps=0, 100% mod-8 PASS!
[PASS] Check 5 (Theorem A — Unconditional Rigidity of RM(d, 3d+1)):
       RM(1,4): s=16=5+11, 4E=15.625 < 16; RM(2,7): s=128=29+99, 4r=116 < 128; RM(3,10): s=1024=176+848, 4r=704 < 1024.
==============================================================================
ALL LINE 11 CHECKS PASSED IN 3.80s!
  Best Pure S41807 (Triply-Even) : c_T >= 21793579920/1622072424733 = 0.013435639240
  Best Mod-2 Self-Triorthogonal  : c_T >= 25468775397/1893904114669 = 0.013447763907
==============================================================================
[run_capped] done, peak RSS 0.10 GiB, exit 0
```
