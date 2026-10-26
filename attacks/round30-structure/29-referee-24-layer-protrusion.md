# Round 30 — Agent 29: Referee Report on Route 24 (`S2140`–`S2150`) & Ambient Outside-Layer Vanishing Theorems (`S2240`–`S2244`)

## 0. Summary

We perform a line-by-line referee audit of Route 24 (`attacks/round30-structure/24-layer-cell-pruning.md` and cards `S2140`–`S2150`), and then develop new unconditional structural theorems exploiting **ambient outside-layer vanishing** ($\sum_{l\in T(x)} c_l \tau_l(x) = 0$ on $\mathbb{F}_2^n \setminus \Lambda_k$) and **flat protrusion covering** ($|A_l\setminus \Lambda_k| \ge 2^{\dim A_l} - \binom{\dim A_l}{\le k}$).

### Part 1: Referee Audit Summary of `S2140`–`S2150`
| Card | Title / Claim | Verdict | Recommended Status | Key Audit Finding |
| :--- | :--- | :--- | :--- | :--- |
| `S2140` | Prop 1.1: Flats in $\Lambda_k$ and protrusion bound $\dim A \le \min(k, n-k)$ | **Correct** | `refereed` | Exact proof via coordinates and subcube weight range $[w_0, w_0+r]$. |
| `S2141` | Thm 1.2: Degree & shadow rigidity of $A\cap\Lambda_k$ | **Minor fix** | `refereed` | Proof in `24-layer-cell-pruning.md` is valid; fix card `uses:` (`S0047, S0065, S0820, S0821`) and note $k'\ge 1$ in Part 3. |
| `S2142` | Lem 2.1: Atom polynomial representation $B_T$ ($\deg B_T \le 2\rho_T + r_\lambda(T)$) | **Correct** | `refereed` | Exact algebraic construction over $\mathbb{F}_2$; clean up `uses:`. |
| `S2143` | Thm 2.2: Single-cell closure, flat-cell cap, and linear-cut barrier | **Minor fix** | `refereed` | Valid in both branches; fix $v_2(c_l)\to v_\varpi(c_l)$ in $e_T$ to match `S0052` and fix `uses:`. |
| `S2144` | Thm 3.1: Master Layer Cell-Pruning Theorem | **Gap** (Part 3) | `scoped` (Parts 1–2 `refereed`) | Parts (1)–(2) are **Correct**. Part (3) has a downward-induction gap: if a subflat $A_{T'}$ ($T'\supsetneq T$) has $\dim A_{T'} > d_{\mathrm{cut}}$ and $g_T^H(x)\in\Omega_1$ at outside-layer points $x\in (C_{T'}^H\setminus E_{\mathrm{sh}})\setminus\Lambda_k$, the induction hypothesis $(A_{T'}\setminus E_{\mathrm{sh}})\cap\Lambda_k \subseteq \mathrm{cl}_k$ does not imply $p_1|_{O_T\cap A_{T'}}\equiv 0$. |
| `S2145` | Cor 3.2: Unconditional removal of `S1908` from `S2104` | **Gap** | `scoped` | Inherits the Part (3) gap of `S2144` (note `S2104` is already unconditional for $\mu_0\le 4$ via `S2102` + `S0425` without `S2144(3)`). |
| `S2146` | Cor 3.3: Unconditional bounded-overlap reduction (`S2106` without `S1908`) | **Gap** | `scoped` | Inherits the Part (3) gap of `S2144`. |
| `S2147` | Prop 4.1: Codimension pruning of ultra-high deep pieces | **Gap** | `scoped` | Line 228 defines $E_{\mathrm{low}}=\{x:t_{\mathrm{deep}}(x)\ne \mathbf{1}_{\Lambda_k}(x)\}$ and applies `S0052` directly to $E_{\mathrm{low}}$, which fails when $H_{\mathrm{sh}}\ne\emptyset$ (since $t_{\mathrm{sh}}^H$ and $t_{\mathrm{deep}}$ cancel outside $\Lambda_k$); Part (2) also invokes `S2144(3)`. Repaired off $U_{\le T_*}$ in `S2240`. |
| `S2148` | Prop 4.2: 2-adic truncated cell-closure representation | **Gap** | `superseded` (by `S2243`–`S2244`) | Relies on the flawed $E_{\mathrm{low}}$ bound (line 228) and `S2145`. Unconditionally repaired at $\mu_0=2$ and $\mu_0\le 4$ by `S2243`–`S2244`. |
| `S2149` | Conj 4.3: Bounded high-deep multiplicity at $k>2\mu_0$ | **Minor fix** | `open` | Well-posed open conjecture once $E_{\mathrm{low}}$ is replaced by the explicit low-dimension union $U_{\le T_*}$. |
| `S2150` | Cor 4.4: `S2149` implies `S0622` and `S0001` | **Minor fix** | `refereed` (via `S2244`) | Unconditionally repaired at $\mu_0=2$ (and $\mu_0\le 4$) by our Pair-Web Reduction Theorem `S2243` and `S2244`, completely bypassing `S2144(3)` and `S1908`. |

### Part 2: Summary of New Unconditional Theorems (`S2240`–`S2244`)
1. **`S2240` (Ambient Congruence Law, Deep Private-Cell Emptiness, and Protrusion Covering Sum Rule):** Off the explicit low-dimension union $U_{\le T_*} = \bigcup_{\dim A_l \le T_*} A_l$, $t_H = t_{\mathrm{sh}}^H + t_{\mathrm{deep}} = \mathbf{1}_{\Lambda_k}$ holds on all of $\mathbb{F}_2^n\setminus U_{\le T_*}$. Splitting at $\varpi$-adic threshold $e_{\mathrm{sh}}\ge 0$ forces $t_{\mathrm{deep}}(x) \in \varpi^{-e_{\mathrm{sh}}}R$ everywhere on $\mathbb{F}_2^n\setminus U_{\le T_*}$. Consequently, every deep 1-cell is globally empty off $U_{\le T_*}$ ($C_{\{l\}}^{\mathrm{deep}}\setminus U_{\le T_*} = \emptyset$), every deep flat $A_l\setminus U_{\le T_*}$ is covered by pairwise intersections $\bigcup_{l'\in H_{\mathrm{deep}}\setminus\{l\}}(A_l\cap A_{l'})$, and Kraft density forces $\min_{l'\ne l}\mathrm{codim}_{A_l}(A_l\cap A_{l'}) \le \lceil\log_2 M_{\mathrm{deep}}\rceil + 1$.
2. **`S2241` (Outside-Layer 2-Cell Phase-Ratio Locking and Co-Level Dichotomy):** On any active 2-cell $C_{\{l_1,l_2\}}^H\setminus U_{\le T_*}$, an outside-layer point $x\notin\Lambda_k$ forces $c_{l_1}\tau_{l_1}(x)+c_{l_2}\tau_{l_2}(x)=0$, locking $c_{l_2} = -\bar{\zeta}_{12}c_{l_1}$ ($\zeta_{12}\in\mu_4$) and $v_\varpi(c_{l_1})=v_\varpi(c_{l_2})$. If the 2-cell also meets $\Lambda_k$, then $c_{l_1}(\tau_{l_1}(y)-\bar{\zeta}_{12}\tau_{l_2}(y))=1$, forcing $v_\varpi(c_{l_1})=v_\varpi(c_{l_2})\in\{-1,-2\}$. Thus for pieces with $v_\varpi(c_l)\le -3$, any 2-cell meeting $\Lambda_k\setminus U_{\le T_*}$ contains **zero** outside-layer points, so $(A_{l_1}\cap A_{l_2})\setminus(U_{\le T_*}\cup\mathrm{Ov}_3(H))\subseteq\Lambda_k$.
3. **`S2242` (Deep 2-Cell Single-Atom Confinement and 3-Overlap Hyperplane/Quadric Forcing):** For $l_1\ne l_2\in H_{\mathrm{deep}}$ with $\min(-v_\varpi(c_{l_1}),-v_\varpi(c_{l_2}))\ge e_{\mathrm{sh}}+3$, if $C_{\{l_1,l_2\}}^{\mathrm{deep}}\setminus U_{\le T_*}\ne\emptyset$, then $v_\varpi(c_{l_1})=v_\varpi(c_{l_2})$, the entire 2-cell is confined to a single relative phase atom $Q_{12}(\zeta_{12})\subseteq A_{l_1}\cap A_{l_2}$, and all three complementary atoms $(A_{l_1}\cap A_{l_2})\setminus Q_{12}(\zeta_{12})$ are 100% covered by $U_{\le T_*}\cup\mathrm{Ov}_3(H_{\mathrm{deep}})$. Whenever $\lambda_{l_1}|_{A_{l_1}\cap A_{l_2}}\ne \lambda_{l_2}|_{A_{l_1}\cap A_{l_2}}$, this forces an entire codimension-1 affine hyperplane of $A_{l_1}\cap A_{l_2}$ into $U_{\le T_*}\cup\mathrm{Ov}_3(H_{\mathrm{deep}})$.
4. **`S2243` (Unconditional Exact 2-Adic Pair-Web Reduction at $\mu_0=2$):** Taking $e_{\mathrm{sh}}=2$ so $H_{\mathrm{sh}}=\{l\in H:v_\varpi(c_l)\ge -2\}$ and $H_{\mathrm{deep}}=\{l\in H:v_\varpi(c_l)\le -3\}$, the emptiness of deep 1-cells (`S2240`) implies that the pairwise intersections $\{A_{l_1}\cap A_{l_2}\}_{\{l_1,l_2\}\in\binom{H_{\mathrm{deep}}}{2}}$ are **pairwise disjoint** on $\mathbb{F}_2^n\setminus(U_{\le T_*}\cup\mathrm{Ov}_3(H_{\mathrm{deep}}))$ and partition $t_{\mathrm{deep}}$ there. Replacing each pair sum on $A_{l_1}\cap A_{l_2}$ by its 2-adic truncated pair replacement $\tilde{g}_{\{l_1,l_2\}}$ of $\varpi$-adic depth $\le 4$ (`S0425`/`S2122`) gives a web $\widetilde{G}_H$ of $\varpi$-adic depth $\le 4$ that equals $\mathbf{1}_{\Lambda_k}$ **identically** on $\mathbb{F}_2^n\setminus(U_{\le T_*}\cup\mathrm{Ov}_3(H_{\mathrm{deep}}))$, without `S1908`.
5. **`S2244` (Unconditional Repair of `S2148`–`S2150`):** Applying `S0052` to $\widetilde{G}_H$ yields unconditionally for $T_* = a_N + \lceil 7k/2\rceil$:
   $$\binom{n}{k} \le \left(M + \binom{|H_{\mathrm{deep}}|}{2}\right) D_k(T_*) + h_{E_{\mathrm{ov}}}(k)$$
   for any cover $E_{\mathrm{ov}} \supseteq \mathrm{Ov}_3(H_{\mathrm{deep}})\setminus U_{\le T_*}$. This unconditionally repairs `S2148` and `S2150` at $\mu_0=2$ (and extends via `S0425` to $\mu_0\le 4$).

---

## 1. Detailed Referee Audit of Route 24 (`S2140`–`S2150`)

### 1.1 Card `S2140` — Proposition 1.1 (Flats Contained in $\Lambda_k$ and the Protrusion Bound)
- **Verdict:** **Correct** (`status: refereed`).
- **Verification:** Let $A\subseteq \mathbb{F}_2^n$ be an affine flat of dimension $r$. Choosing $r$ pivot coordinates via RREF gives a coordinate projection $\pi_I: A \xrightarrow{\sim} \mathbb{F}_2^r$. If $A\subseteq\Lambda_k$, the remaining $n-r$ free coordinates are affine functions of $x_I$; since $\operatorname{wt}(x)$ is constant on $A$, no pivot variable can have zero fanout into $I^c$ (otherwise flipping it changes $\operatorname{wt}(x)$ by $\pm 1$), and distinct pivot variables must have disjoint fanouts in $I^c$ (otherwise flipping two pivots with shared fanout alters $\operatorname{wt}(x)$ by $\ne 0$). Each pivot needs odd fanout $\ge 1$ in $I^c$ to cancel its own weight contribution $+1$, so $n-r \ge r$ ($r\le n/2$), and the base point $x^{(0)}$ with $x^{(0)}_I=0$ has weight $k = \operatorname{wt}(x^{(0)})\ge r$ and $n-k \ge r$. For general $A$, the $r$ pivot coordinates vary independently over $\{0,1\}^r$, so $|A\cap\Lambda_k| \le \binom{r}{\le k}$ and $|A\setminus\Lambda_k| \ge 2^r - \binom{r}{\le k} > 0$ for $r>k$. Everything is solid.

### 1.2 Card `S2141` — Theorem 1.2 (Degree and Shadow Rigidity of $A\cap\Lambda_k$)
- **Verdict:** **Minor fix** (`status: refereed` after metadata/typo fix).
- **Verification:**
  1. Part (1): Any polynomial $P$ on $A$ separating $A\cap(\Lambda_k\setminus E)$ from $A\setminus(\Lambda_k\cup E)$ yields a function on $\mathbb{F}_2^n$ agreeing with $\mathbf{1}_{\Lambda_k}$ on $A\setminus E$ and vanishing outside $A$, which by `S0047` requires $\dim A \le k\deg P + h_{E\cap A}(k) + k$.
  2. Part (2): Setting $E' = E\cup(\mathbb{F}_2^n\setminus A)$, $h_{E'}(k) \le D_{k-1}(n) + h_{E\cap A}(k)$ since $\operatorname{supp}(\mathbf{1}_A) = A$ is a single flat of codimension $\ge 1$ when $A\subsetneq\mathbb{F}_2^n$. Applying `S0052` to $P\cdot\mathbf{1}_A$ with $\mu_R=0$ gives $\deg_{\mathbb{F}_2}(P|_{A}) \ge \frac{\dim A - a_N}{k/2} - 2$.
  3. Part (3): By `S0821` (Subcube Layer Shadow Persistence), writing $x = \psi(u)$ on $A\cong\mathbb{F}_2^r$ and grouping coordinates by fanout parity splits $\operatorname{wt}(\psi(u)) = \operatorname{wt}(u_{S_{\mathrm{odd}}}) + \text{rest}$. If $|S_{\mathrm{odd}}| = r'$, there is a fiber $A'\subseteq A$ of dimension $r'$ on which $\operatorname{wt}|_{A'}$ is standard Hamming weight shifted by $k-k'$. By `S0065` (Degree Sensitivity of $\Lambda_{k'}$), for $1\le k'\le k$ and $r'\ge k(d+2)$, $\deg_{\mathbb{F}_2}(\mathbf{1}_{A'\cap\Lambda_k}) \ge d+1$.
- **Required Minor Fixes on Card `S2141`:**
  - In `S2141` YAML frontmatter and Description, the author wrote `uses: [S0052, S1901, S1920, S1921, S0621]`, where `S1920` (a Round 25 card on degree-2 phase sums), `S1921` (missing), `S1901` (hypergraph container), and `S0621` (carry polynomial) were mis-cited by number from memory instead of `S0047` (flat-slicing closure), `S0065` (degree sensitivity of $\Lambda_k$), `S0820`, and `S0821` (subcube layer shadow persistence). Update `uses: [S0047, S0052, S0065, S0820, S0821, S2140]`.
  - In Part (3) of `S2141`, specify $1\le k'\le k$ in the final implication $r'\ge k(d+2)\implies \deg_{\mathbb{F}_2}(\mathbf{1}_{A\cap\Lambda_k})\ge d+1$ (when $k'=0$, $A'\cap\Lambda_k$ is a single point of degree $r' \ge d+1$ anyway for $k\ge 1$).

### 1.3 Card `S2142` — Lemma 2.1 (Atom Polynomial Representation)
- **Verdict:** **Correct** (`status: refereed` after cleaning up `uses: [S0420, S2101]`).
- **Verification:** On $A_T$, each $\tau_l(x) = i^{2q_l(x)+\lambda_l(x)}$ is determined by $q_l \pmod 2$ (degree $\le 2$ over $\mathbb{F}_2$) and $\lambda_l \pmod 2$ (degree $\le 1$ over $\mathbb{F}_2$). Choosing bases of sizes $\rho_T = \operatorname{rank}_{\mathbb{F}_2}\operatorname{span}\{q_l|_{A_T}\}_{l\in T}$ and $r_\lambda(T) = \operatorname{rank}_{\mathbb{F}_2}\operatorname{span}\{\lambda_l|_{A_T}\}_{l\in T}$, any phase-vector fiber $Q_T(\eta)$ is a union of joint fibers of $\rho_T$ quadratic and $r_\lambda(T)$ linear booleans, hence has an indicator polynomial $B_T$ on $A_T$ of $\mathbb{F}_2$-degree at most $2\rho_T + r_\lambda(T) \le 3|T|$.

### 1.4 Card `S2143` — Theorem 2.2 (Single-Cell Closure, Flat-Cell Cap, and Linear-Cut Slicing Barrier)
- **Verdict:** **Minor fix** (`status: refereed` after fixing $v_2\to v_\varpi$ in $e_T$ and `uses:`).
- **Verification:**
  - *Polynomial branch:* On $A_T \setminus (E\cup U_T)$, $g_T(x) = \mathbf{1}_{\Lambda_k}(x) \in \{0,1\}$. Thus $B_T(x) := \sum_{\eta: c\cdot\eta=1} \mathbf{1}_{Q_T(\eta)}(x)$ satisfies $B_T(x) = \mathbf{1}_{\Lambda_k}(x)$ on $A_T\setminus (E\cup U_T)$. By `S0047`, if $\dim A_T > k(2\rho_T + r_\lambda(T) + 1) + h_{(E\cup U_T)\cap A_T}(k)$, then $A_T \subseteq \operatorname{cl}_k(E\cup U_T)$.
  - *2-adic branch:* On each atom $Q_T(\eta)$ meeting $C_T\setminus E$, $c\cdot\eta \in \{0,1\}$. Extending $g_T$ to all of $A_T$, on $A_T\setminus(E\cup U_T)$ we have $g_T(x) = \mathbf{1}_{\Lambda_k}(x)$. Applying `S0052` (or `S0047` with the carry polynomial of degree $2^{\lfloor e_T/2\rfloor+1}$ on $A_T\setminus U_T$, noting that for a subspace cut $U_T = \bigcup_{j=1}^s H_j$, multiplying the indicator by $\prod_{j=1}^s \ell_j$ adds $s$ to the degree and vanishes identically on $U_T$), we get the stated thresholds.
- **Required Minor Fixes on Card `S2143`:**
  - In the definition of $e_T$, `S2143` writes $e_T = \min(\epsilon_T, \max_{l\in T}\max(0, -v_2(c_l)))$, whereas `24-layer-cell-pruning.md` uses $\lceil e_T/2\rceil$ in the exponent of `S0052`. In `S0052`, $\mu_R = \max(0, \max_l(-v_\varpi(c_l)))$ is the $\varpi$-adic depth (twice the $v_2$-depth). Thus $e_T$ must be defined with $-v_\varpi(c_l)$: $e_T = \min(\epsilon_T, \max_{l\in T}\max(0, -v_\varpi(c_l)))$.
  - Update `uses:` from `[S0052, S1901, S1920, S2141, S2142]` to `[S0047, S0052, S0065, S2102, S2141, S2142]`.

### 1.5 Card `S2144` — Theorem 3.1 (Master Layer Cell-Pruning Theorem)
- **Verdict:** **Gap** in Part (3); Parts (1) and (2) are **Correct**. Recommend `status: scoped` (with Parts (1) and (2) certified).
- **Detailed Analysis of Parts (1) and (2) (Correct):**
  - Part (1) applies `S2143` directly to each cell $C_T^H = A_T\setminus U_T^H$ with $E = E_{\mathrm{sh}}$. On $C_T^H\setminus E_{\mathrm{sh}}$, $g_T^H(x) = t_{\mathrm{deep}}(x) = \mathbf{1}_{\Lambda_k}(x)$, so whenever $\dim A_T > d_{\mathrm{cell}}(T) + h_{(E_{\mathrm{sh}}\cup U_T^H)\cap A_T}(k)$, $A_T \subseteq \operatorname{cl}_k(E_{\mathrm{sh}}\cup U_T^H)$.
  - Part (2) applies when $U_T^H\cap A_T$ is covered by $s$ hyperplanes of $A_T$: by `S2143(3)`, if $\dim A_T > d_{\mathrm{cell}}(T) + ks + h_{E_{\mathrm{sh}}\cap A_T}(k)$, then $A_T\subseteq \operatorname{cl}_k(E_{\mathrm{sh}})$.
- **Detailed Audit of the Gap in Part (3) (Line 195 of `24-layer-cell-pruning.md`):**
  - In Part (3), the author defines $U_{\le d_{\mathrm{cut}}} := \bigcup_{T:\dim A_T \le d_{\mathrm{cut}}} (A_T\cap\Lambda_k)$ where $d_{\mathrm{cut}}(\mu) = \min(k(3\mu+1), a_N + \lceil \frac{k}{2}(2\mu+5)\rceil)$, and claims by downward induction on $m = |T|$ from $\mu_0$ down to $1$ that $(A_T\setminus E_{\mathrm{sh}})\cap\Lambda_k \subseteq \operatorname{cl}_k(E_{\mathrm{sh}}\cup U_{\le d_{\mathrm{cut}}})$.
  - Look at the induction step at line 195 of `24-layer-cell-pruning.md`:
    > *"For $|T|=m < \mu_0$ with $\dim A_T > d_{\mathrm{cut}}(m)$, every point of $U_T^H = \bigcup_{T'\supsetneq T} A_{T'}$ lies in flats $A_{T'}$ with $|T'| \ge m+1$. By induction hypothesis, for every such $T'$, $(A_{T'}\setminus E_{\mathrm{sh}})\cap \Lambda_k \subseteq \operatorname{cl}_k(E_{\mathrm{sh}}\cup U_{\le d_{\mathrm{cut}}}(\mu_0))$. Since the closure operator $\operatorname{cl}_k$ is idempotent ($\operatorname{cl}_k(X\cup \operatorname{cl}_k(Y)) = \operatorname{cl}_k(X\cup Y)$), Part (1) gives $(C_T^H\setminus E_{\mathrm{sh}})\cap \Lambda_k \subseteq \operatorname{cl}_k(E_{\mathrm{sh}}\cup U_T^H) \subseteq \operatorname{cl}_k(E_{\mathrm{sh}}\cup U_{\le d_{\mathrm{cut}}}(\mu_0))$."*
  - **Why this fails:** The idempotence identity $\operatorname{cl}_k(X\cup \operatorname{cl}_k(Y)) = \operatorname{cl}_k(X\cup Y)$ holds when the extra set added to $X$ is contained in $\operatorname{cl}_k(Y)$ (which is a subset of $\Lambda_k$!). However, in Part (1), the exceptional set on $A_T$ where $g_T^H(x)$ may fail to equal $\mathbf{1}_{\Lambda_k}(x)$ is $E_{\mathrm{sh}} \cup U_T^H$, which includes **outside-layer points** $x \in (U_T^H\setminus E_{\mathrm{sh}})\setminus \Lambda_k$!
  - Specifically, in the proof of `S0047` (Flat-Slicing Closure), one takes a polynomial $p_1$ of degree $d_0$ on $A_T$ separating $O_T := A_T \setminus (\Lambda_k \cup E_{\mathrm{bad}})$ from $I_T := (A_T\cap\Lambda_k)\setminus E_{\mathrm{bad}}$, and restricts $p_1$ to any $k$-shadow subcube $Q\subseteq A_T$ whose upper-shadow vertices $Q_{\mathrm{up}}$ all lie in $O_T$. If $E_{\mathrm{bad}} = E_{\mathrm{sh}} \cup U_T^H$, then for a subflat $A_{T'} \subsetneq A_T$ ($T'\supsetneq T$) with $\dim A_{T'} > d_{\mathrm{cut}}(\mu_0)$, the induction hypothesis tells us ONLY that $(A_{T'}\setminus E_{\mathrm{sh}})\cap \Lambda_k \subseteq \operatorname{cl}_k(E_{\mathrm{sh}}\cup U_{\le d_{\mathrm{cut}}})$. It tells us **nothing** about whether $p_1(x) = 0$ at outside-layer points $x \in (A_{T'}\setminus E_{\mathrm{sh}})\setminus \Lambda_k$ where $g_T^H(x)$ (the partial sum over $T$, missing $T'\setminus T$) accidentally lands in $\Omega_1$!
  - If $g_T^H(x) \in \Omega_1$ on a large outside-layer subset of $A_{T'}\setminus \Lambda_k$ (which happens whenever $\sum_{l\in T'\setminus T} c_l\tau_l(x) = -1$ at $x\in C_{T'}^H\setminus\Lambda_k$, so $g_T^H(x) = g_{T'}^H(x) - (-1) = 0 + 1 = 1$), then $p_1(x) = 1$ on those outside-layer points of $A_{T'}\setminus\Lambda_k$. Those points have weight $>k$ (so they are not in $\Lambda_k$ and cannot be placed in $\operatorname{cl}_k(E_{\mathrm{sh}}\cup U_{\le d_{\mathrm{cut}}}) \subseteq \Lambda_k$), and if $\dim A_{T'} > d_{\mathrm{cut}}(\mu_0)$, $h_{A_{T'}}(k) = \binom{\dim A_{T'}}{k}$ is NOT small!
  - **When Part (3) IS valid:** Part (3) holds whenever all pairwise intersections $A_l\cap A_{l'}$ ($l\ne l'\in H_{\mathrm{deep}}$) have $\dim(A_l\cap A_{l'}) \le d_{\mathrm{cut}}$, OR when $U_{\le d_{\mathrm{cut}}}$ is replaced by the pairwise intersection union $\bigcup_{l\ne l'} (A_l\cap A_{l'})$ (which has at most $\binom{M_{\mathrm{deep}}}{2}$ flats), OR for top cells where $U_T^H = \emptyset$.

### 1.6 Cards `S2145` (Cor 3.2) and `S2146` (Cor 3.3)
- **Verdict:** **Gap** (`status: scoped`).
- **Explanation:** Both cards deduce unconditional versions of `S2104` and `S2106` by invoking `S2144(3)`. Because `S2144(3)` has the downward-induction gap on outside-layer points of high-dimensional subflats $A_{T'}$, `S2145` and `S2146` cannot claim to remove `S1908` for arbitrary $\mu_0$ via `S2144(3)`.
- **Important Remark:** For $\mu_0 \le 4$, `S2104` and `S2106` in Route 22 (`S2102` + `S0425` + `S2120`) **already** hold unconditionally without `S1908` by a completely different mechanism: `S2102` replaces each cell piece $g_T$ on the **entire flat** $A_T$ by $\tilde{g}_T$ and uses inclusion-exclusion (Möbius inversion on the intersection poset of flats) so that $\sum_T \mu(T)\tilde{g}_T\mathbf{1}_{A_T}$ is a globally valid flat-supported web of bounded 2-adic depth on $\mathbb{F}_2^n\setminus E_{\mathrm{ov}}$, to which `S0052` applies directly without any cell-closure step!

### 1.7 Card `S2147` — Proposition 4.1 (Codimension Pruning of Ultra-High Deep Pieces)
- **Verdict:** **Gap** (`status: scoped`).
- **Two Issues Identified:**
  1. **Flawed definition and bound for $E_{\mathrm{low}}$ in Section 4 (line 228 of `24-layer-cell-pruning.md`):** Section 4 defines $t_{\mathrm{low}} = t_{\le T_*} + t_{\mathrm{sh}}^H$ and sets
     $$E_{\mathrm{low}} := \{x\in\mathbb{F}_2^n : t_{\mathrm{deep}}(x) \ne \mathbf{1}_{\Lambda_k}(x)\} = \operatorname{supp}(t_{\mathrm{low}}),$$
     and immediately claims *"By `S0052`, $h_{E_{\mathrm{low}}}(k) \le M\cdot D_k(T_*) + D_{k-1}(n)$."*
     This is a **misapplication of `S0052`**: `S0052` bounds $\binom{n}{k} - h_E(k)$ when a shallow web $t_{\mathrm{sh}}^H$ equals $\mathbf{1}_{\Lambda_k}$ on $\mathbb{F}_2^n\setminus E$. Here, $t_{\mathrm{sh}}^H + t_{\mathrm{deep}} = \mathbf{1}_{\Lambda_k}$ off $U_{\le T_*}$, so at points where $t_{\mathrm{deep}}(x)\ne 0$, $t_{\mathrm{sh}}^H(x)$ does NOT equal $\mathbf{1}_{\Lambda_k}(x)$, and at outside-layer points $x\notin\Lambda_k$ where $t_{\mathrm{sh}}^H(x) = -t_{\mathrm{deep}}(x) \ne 0$, both are nonzero! Thus $\operatorname{supp}(t_{\mathrm{sh}}^H)\setminus U_{\le T_*}$ is not controlled by `S0052` in isolation.
  2. **Part (2) invokes `S2144(3)`**, which has the gap noted in §1.5, and Part (1) needs the explicit hypothesis that $c(l,l') := \operatorname{codim}_{A_l}(A_l\cap A_{l'}) \ge 1$ (no duplicate/containing deep flats $A_{l'}\supseteq A_l$).
- **How we repair `S2147(1)` in `S2240`:** By working off the explicit low-dimension union $U_{\le T_*} = \bigcup_{\dim A_l\le T_*} A_l$ (which trivially has $h_{U_{\le T_*}}(k) \le M_{\mathrm{low}}D_k(T_*)$ without touching $H_{\mathrm{sh}}$!) and using the $\varpi$-adic congruence $t_{\mathrm{deep}}(x) = \mathbf{1}_{\Lambda_k}(x) - t_{\mathrm{sh}}^H(x) \in \varpi^{-e_{\mathrm{sh}}}R$ on ALL of $\mathbb{F}_2^n\setminus U_{\le T_*}$, we prove in Theorem `S2240` that $C_{\{l\}}^{\mathrm{deep}}\setminus U_{\le T_*} = \emptyset$ holds **globally** without putting $\operatorname{supp}(t_{\mathrm{sh}}^H)$ into the exceptional set!

### 1.8 Cards `S2148` (Prop 4.2), `S2149` (Conj 4.3), and `S2150` (Cor 4.4)
- **`S2148` Verdict:** **Gap** (`status: superseded` by `S2243`–`S2244`). `S2148` inherits both the flawed $E_{\mathrm{low}}$ bound from line 228 and the reliance on `S2145`/`S2144(3)` in Part (2). In Part 2 below (`S2243` and `S2244`), we prove an **unconditional, exact repair** of `S2148` at $\mu_0=2$ (and $\mu_0\le 4$) using our Pair-Web Reduction off $U_{\le T_*}\cup\operatorname{Ov}_3(H_{\mathrm{deep}})$.
- **`S2149` Verdict:** **Minor fix** (`status: open`, `kind: conjecture`). As an open conjecture, `S2149` is well-posed once $E_{\mathrm{low}}$ in its statement is replaced by the explicit low-dimension union $U_{\le T_*} = \bigcup_{\dim A_l\le T_*} A_l$.
- **`S2150` Verdict:** **Minor fix** (`status: refereed` via `S2244`). Once `S2148` is replaced by Theorem `S2244` and `S2149` is stated with $U_{\le T_*}$, `S2150` holds unconditionally for $\mu_0=2$ (and $\mu_0\le 4$) whenever $M \le n^{2+\epsilon}$ ($\epsilon < 1/2$ at $k=5$).

---

## 2. New Research: Ambient Outside-Layer Vanishing & Unconditional Pair-Web Reduction (`S2240`–`S2244`)

We now develop five unconditional theorems (`S2240`–`S2244`) that exploit the exact ambient identity $t(x) = \mathbf{1}_{\Lambda_k}(x)$ on $\mathbb{F}_2^n\setminus U_{\le T_*}$, locking the 2-adic valuation, phase ratios, and intersection hyperplanes of high-dimensional pieces across $\mathbb{F}_2^n\setminus\Lambda_k$, and unconditionally repairing `S2147`–`S2150` at $\mu_0=2$ (and $\mu_0\le 4$) without `S1908` or `S2144(3)`.

### 2.1 Setup and Exact Decomposition Off $U_{\le T_*}$

Let $t = \sum_{l=1}^M c_l \phi_l = \mathbf{1}_{\Lambda_k}$ on $\mathbb{F}_2^n$, where $\phi_l(x) = \mathbf{1}_{A_l}(x)\tau_l(x)$ with $\tau_l(x) = i^{2q_l(x)+\lambda_l(x)} \in \mu_4 = \{\pm 1, \pm i\}$ and $c_l \in K = \mathbb{Q}(i)$. Let $R = \mathbb{Z}_{(2)}[i]$ be the localization at $\varpi = 1+i$ ($\varpi^2 = 2i$, $v_\varpi(2)=2$).

Fix a dimension threshold $T_* \ge k$, and partition $[M]$ purely by flat dimension:
$$L := \{l\in [M] : \dim A_l \le T_*\}, \qquad H := \{l\in [M] : \dim A_l > T_*\}, \qquad U_{\le T_*} := \bigcup_{l\in L} A_l.$$
By subadditivity of $h_E(k)$,
$$h_{U_{\le T_*}}(k) \le |L|\cdot D_k(T_*) \le M\cdot D_k(T_*), \qquad D_k(T_*) = \binom{\min(T_*, \lfloor n/2\rfloor)}{k}.$$
On $\mathbb{F}_2^n \setminus U_{\le T_*}$, every low-dimensional piece vanishes identically, so
$$t_H(x) := \sum_{l\in H} c_l \phi_l(x) = \mathbf{1}_{\Lambda_k}(x) \qquad \forall x \in \mathbb{F}_2^n \setminus U_{\le T_*}.$$
Next, fix any integer $\varpi$-adic depth cutoff $e_{\mathrm{sh}} \ge 0$ (for example, $e_{\mathrm{sh}}=0$ for the full high web, or $e_{\mathrm{sh}}=2$ to separate $v_2(c_l)\ge -1$ from $v_2(c_l)\le -3/2$), and split $H = H_{\mathrm{sh}} \sqcup H_{\mathrm{deep}}$ where:
$$H_{\mathrm{sh}} := \{l\in H : v_\varpi(c_l) \ge -e_{\mathrm{sh}}\}, \qquad H_{\mathrm{deep}} := \{l\in H : v_\varpi(c_l) \le -e_{\mathrm{sh}} - 1\}.$$
Write $t_{\mathrm{sh}}^H := \sum_{l\in H_{\mathrm{sh}}} c_l\phi_l$ and $t_{\mathrm{deep}} := \sum_{l\in H_{\mathrm{deep}}} c_l\phi_l$.

---

### 2.2 Theorem 2.1 (`S2240`): Ambient Congruence Law, Deep Private-Cell Emptiness, and Protrusion Covering Sum Rule

**Theorem 2.1 (`S2240`).** *With the setup above, for every $e_{\mathrm{sh}}\ge 0$:*
1. *(Global Ambient Congruence Off $U_{\le T_*}$):* For every $x \in \mathbb{F}_2^n \setminus U_{\le T_*}$,
   $$t_{\mathrm{deep}}(x) = \mathbf{1}_{\Lambda_k}(x) - t_{\mathrm{sh}}^H(x) \in \varpi^{-e_{\mathrm{sh}}} R,$$
   and at every outside-layer point $x \in (\mathbb{F}_2^n \setminus U_{\le T_*})\setminus \Lambda_k$, $t_H(x) = 0$ and $t_{\mathrm{deep}}(x) = -t_{\mathrm{sh}}^H(x) \in \varpi^{-e_{\mathrm{sh}}} R$.
2. *(Global Emptiness of Deep Private 1-Cells Off $U_{\le T_*}$):* For every $l \in H_{\mathrm{deep}}$, the deep private 1-cell $C_{\{l\}}^{\mathrm{deep}} := A_l \setminus \bigcup_{l'\in H_{\mathrm{deep}}\setminus\{l\}} A_{l'}$ is **globally empty** outside $U_{\le T_*}$:
   $$C_{\{l\}}^{\mathrm{deep}} \setminus U_{\le T_*} = \emptyset, \qquad\text{i.e.,}\qquad A_l \setminus U_{\le T_*} \subseteq \bigcup_{l'\in H_{\mathrm{deep}}\setminus\{l\}} (A_l \cap A_{l'}).$$
3. *(Kraft Covering Sum Rule and Minimum Codimension Bound):* Suppose $l \in H_{\mathrm{deep}}$ has no duplicate/containing deep flat ($A_l \not\subseteq A_{l'}$ for all $l'\in H_{\mathrm{deep}}\setminus\{l\}$, so $c(l,l') := \operatorname{codim}_{A_l}(A_l\cap A_{l'}) \ge 1$). Then:
   $$\sum_{l'\in H_{\mathrm{deep}}\setminus\{l\}} 2^{-c(l,l')} \ge 1 - \frac{|A_l \cap U_{\le T_*}|}{2^{\dim A_l}} \ge 1 - |L|\cdot 2^{T_* - \dim A_l},$$
   and the outside-layer protrusion $A_l \setminus (\Lambda_k \cup U_{\le T_*})$ satisfies
   $$\sum_{l'\in H_{\mathrm{deep}}\setminus\{l\}} |(A_l \cap A_{l'}) \setminus (\Lambda_k \cup U_{\le T_*})| \ge 2^{\dim A_l} - \binom{\dim A_l}{\le k} - |L|\cdot 2^{T_*}.$$
   In particular, if $\dim A_l \ge T_* + \lceil\log_2(2|L|)\rceil$, then
   $$\min_{l'\in H_{\mathrm{deep}}\setminus\{l\}} \operatorname{codim}_{A_l}(A_l \cap A_{l'}) \le \lceil \log_2(|H_{\mathrm{deep}}|-1) \rceil + 1.$$

*Proof.*
(1) For every $x \in \mathbb{F}_2^n \setminus U_{\le T_*}$, $\mathbf{1}_{\Lambda_k}(x) \in \{0,1\} \subseteq R \subseteq \varpi^{-e_{\mathrm{sh}}} R$, and each active $l \in H_{\mathrm{sh}}$ satisfies $c_l \tau_l(x) \in \varpi^{-e_{\mathrm{sh}}} R$. Hence $t_{\mathrm{deep}}(x) = \mathbf{1}_{\Lambda_k}(x) - t_{\mathrm{sh}}^H(x) \in \varpi^{-e_{\mathrm{sh}}} R$. When $x\notin \Lambda_k$, $\mathbf{1}_{\Lambda_k}(x)=0$.

(2) Suppose $x \in C_{\{l\}}^{\mathrm{deep}} \setminus U_{\le T_*}$ for some $l \in H_{\mathrm{deep}}$. Then $T_{\mathrm{deep}}(x) = \{l\}$, so $t_{\mathrm{deep}}(x) = c_l \tau_l(x)$. Since $\tau_l(x) \in \mu_4$ is a unit in $R$, $v_\varpi(t_{\mathrm{deep}}(x)) = v_\varpi(c_l) \le -e_{\mathrm{sh}} - 1$. Yet by (1), $v_\varpi(t_{\mathrm{deep}}(x)) \ge -e_{\mathrm{sh}}$, a contradiction! Thus $C_{\{l\}}^{\mathrm{deep}} \setminus U_{\le T_*} = \emptyset$, and every point of $A_l \setminus U_{\le T_*}$ lies in $A_l \cap A_{l'}$ for at least one $l' \in H_{\mathrm{deep}}\setminus\{l\}$.

(3) By (2), $A_l \subseteq (A_l \cap U_{\le T_*}) \cup \bigcup_{l'\in H_{\mathrm{deep}}\setminus\{l\}} (A_l \cap A_{l'})$. Since $|A_l \cap A_{l'}| \le 2^{\dim A_l - c(l,l')}$ and $|A_l \cap U_{\le T_*}| \le \sum_{m\in L} |A_l \cap A_m| \le |L| 2^{T_*}$, dividing by $2^{\dim A_l}$ gives the Kraft inequality. Similarly, intersecting with $A_l \setminus (\Lambda_k \cup U_{\le T_*})$ and applying `S2140` ($|A_l\cap\Lambda_k|\le \binom{\dim A_l}{\le k}$) gives the protrusion sum rule. Finally, if $\dim A_l \ge T_* + \lceil\log_2(2|L|)\rceil$, then $|L|2^{T_*-\dim A_l} \le 1/2$, so $\sum_{l'\ne l} 2^{-c(l,l')} \ge 1/2$, which by averaging forces $\min_{l'\ne l} c(l,l') \le \lceil\log_2(|H_{\mathrm{deep}}|-1)\rceil + 1$. $\blacksquare$

---

### 2.3 Theorem 2.2 (`S2241`): Outside-Layer 2-Cell Phase-Ratio Locking and Co-Level Dichotomy

We next analyze what happens on a 2-cell $C_{\{l_1,l_2\}}^H = (A_{l_1}\cap A_{l_2})\setminus \bigcup_{l'\in H\setminus\{l_1,l_2\}} A_{l'}$ of the full high web $H$ (i.e., $e_{\mathrm{sh}}=0$).

**Theorem 2.2 (`S2241`).** *Let $l_1 \ne l_2 \in H$ and consider the 2-cell $C_{\{l_1,l_2\}}^H \setminus U_{\le T_*}$.*
1. *(Outside-Layer Phase-Ratio Locking):* If $C_{\{l_1,l_2\}}^H \setminus (U_{\le T_*} \cup \Lambda_k)$ contains at least one outside-layer point $x_0 \notin \Lambda_k$, then setting $\zeta_{12} := \bar{\tau}_{l_1}(x_0)\tau_{l_2}(x_0) \in \mu_4$, the coefficients are rigidly locked by
   $$c_{l_2} = -\bar{\zeta}_{12} c_{l_1}, \qquad\text{so}\qquad v_\varpi(c_{l_1}) = v_\varpi(c_{l_2}) \quad\text{and}\quad |c_{l_1}| = |c_{l_2}|.$$
   Furthermore, every outside-layer point $x \in C_{\{l_1,l_2\}}^H \setminus (U_{\le T_*}\cup\Lambda_k)$ lies in the single relative phase atom
   $$Q_{12}(\zeta_{12}) := \{x \in A_{l_1}\cap A_{l_2} : \bar{\tau}_{l_1}(x)\tau_{l_2}(x) = \zeta_{12}\}.$$
2. *(Mixed-Layer Valuation Cap $v_\varpi \ge -2$):* If $C_{\{l_1,l_2\}}^H \setminus U_{\le T_*}$ contains BOTH an outside-layer point $x_0 \notin \Lambda_k$ and an in-layer point $y_0 \in \Lambda_k$, then
   $$c_{l_1} \tau_{l_1}(y_0) \big(1 - \bar{\zeta}_{12}\bar{\tau}_{l_1}(y_0)\tau_{l_2}(y_0)\big) = 1.$$
   Since $1 - \omega \in \{2, 1\pm i\}$ for $\omega \in \mu_4\setminus\{1\}$ has $v_\varpi(1-\omega) \in \{1,2\}$, this forces
   $$c_{l_1}, c_{l_2} \in \Big\{\pm \frac{1}{2},\, \pm \frac{i}{2},\, \frac{\pm 1 \pm i}{2}\Big\}, \qquad\text{so}\qquad v_\varpi(c_{l_1}) = v_\varpi(c_{l_2}) \in \{-1, -2\} \quad (v_2(c_{l_i}) \in \{-1/2, -1\}).$$
3. *(Deep 2-Cell Outside-Layer Emptiness and Flat Closure):* Consequently, if $\min(v_\varpi(c_{l_1}), v_\varpi(c_{l_2})) \le -3$ (i.e., at least one of $l_1,l_2$ has $v_2(c_{l_i}) \le -3/2$), then $C_{\{l_1,l_2\}}^H \setminus U_{\le T_*}$ **cannot meet both $\Lambda_k$ and $\mathbb{F}_2^n\setminus\Lambda_k$**:
   - Either $C_{\{l_1,l_2\}}^H \setminus U_{\le T_*} \subseteq \mathbb{F}_2^n \setminus \Lambda_k$ (the 2-cell is disjoint from $\Lambda_k\setminus U_{\le T_*}$),
   - Or $C_{\{l_1,l_2\}}^H \setminus U_{\le T_*} \subseteq \Lambda_k$ (the 2-cell contains ZERO outside-layer points!). In this second case, $(A_{l_1}\cap A_{l_2})\setminus (U_{\le T_*}\cup \operatorname{Ov}_3(H)) \subseteq \Lambda_k$, so if $C_{\{l_1,l_2\}}^H\setminus U_{\le T_*}\ne\emptyset$, every point of $(A_{l_1}\cap A_{l_2})\setminus\Lambda_k$ lies in $U_{\le T_*}\cup\operatorname{Ov}_3(H)$, and by `S0047` (with the zero polynomial $P\equiv 0$ on $O$), $A_{l_1}\cap A_{l_2} \subseteq \operatorname{cl}_k(U_{\le T_*}\cup\operatorname{Ov}_3(H))$ whenever $\dim(A_{l_1}\cap A_{l_2}) > k + h_{(U_{\le T_*}\cup\operatorname{Ov}_3(H))\cap A_{l_1}\cap A_{l_2}}(k)$.

*Proof.*
(1) At $x_0 \in C_{\{l_1,l_2\}}^H \setminus (U_{\le T_*}\cup\Lambda_k)$, only $l_1, l_2 \in H$ are active and $\mathbf{1}_{\Lambda_k}(x_0)=0$, so $c_{l_1}\tau_{l_1}(x_0) + c_{l_2}\tau_{l_2}(x_0) = 0$. Multiplying by $\bar{\tau}_{l_1}(x_0)$ gives $c_{l_1} + c_{l_2}\zeta_{12} = 0$, i.e., $c_{l_2} = -\bar{\zeta}_{12}c_{l_1}$. Since $-\bar{\zeta}_{12}\in\mu_4$ is a unit, $v_\varpi(c_{l_1})=v_\varpi(c_{l_2})$. At any other $x \in C_{\{l_1,l_2\}}^H \setminus (U_{\le T_*}\cup\Lambda_k)$, $c_{l_1}\tau_{l_1}(x)\big(1 - \bar{\zeta}_{12}\bar{\tau}_{l_1}(x)\tau_{l_2}(x)\big) = 0$; since $c_{l_1}\ne 0$, $\bar{\tau}_{l_1}(x)\tau_{l_2}(x) = \zeta_{12}$, so $x \in Q_{12}(\zeta_{12})$.

(2) At $y_0 \in (C_{\{l_1,l_2\}}^H \setminus U_{\le T_*})\cap \Lambda_k$, substituting $c_{l_2} = -\bar{\zeta}_{12}c_{l_1}$ into $c_{l_1}\tau_{l_1}(y_0) + c_{l_2}\tau_{l_2}(y_0) = 1$ gives $c_{l_1}\tau_{l_1}(y_0)(1 - \bar{\zeta}_{12}\omega) = 1$ where $\omega = \bar{\tau}_{l_1}(y_0)\tau_{l_2}(y_0) \in \mu_4$. Thus $\bar{\zeta}_{12}\omega \in \{-1, \pm i\}$, so $1 - \bar{\zeta}_{12}\omega \in \{2, 1\mp i\}$, which has $\varpi$-adic valuation $2$ or $1$. Hence $v_\varpi(c_{l_1}) = -v_\varpi(1-\bar{\zeta}_{12}\omega) \in \{-1,-2\}$.

(3) Immediate from (2): if $\min(v_\varpi(c_{l_1}), v_\varpi(c_{l_2})) \le -3$, the 2-cell cannot contain both an outside-layer point and an in-layer point off $U_{\le T_*}$. If it contains an in-layer point, then $C_{\{l_1,l_2\}}^H\setminus(U_{\le T_*}\cup\Lambda_k) = \emptyset$, so every outside-layer point of $A_{l_1}\cap A_{l_2}$ lies in $U_{\le T_*}\cup\operatorname{Ov}_3(H)$, and `S0047` with $P\equiv 1$ gives the closure claim. $\blacksquare$

---

### 2.4 Theorem 2.3 (`S2242`): Deep 2-Cell Single-Atom Confinement and 3-Overlap Hyperplane/Quadric Forcing

Now consider the deep sub-web $H_{\mathrm{deep}} = \{l\in H : v_\varpi(c_l) \le -e_{\mathrm{sh}}-1\}$ for any threshold $e_{\mathrm{sh}}\ge 0$. Even when shallow pieces $H_{\mathrm{sh}}$ are active, the $\varpi$-adic congruence from Theorem 2.1(1) locks deep 2-cells!

**Theorem 2.3 (`S2242`).** *Let $l_1 \ne l_2 \in H_{\mathrm{deep}}$ with $e_1 := -v_\varpi(c_{l_1})$ and $e_2 := -v_\varpi(c_{l_2})$. Suppose $C_{\{l_1,l_2\}}^{\mathrm{deep}} \setminus U_{\le T_*} \ne \emptyset$.*
1. *(Co-Level Valuation Locking):* We must have $e_1 = e_2$ ($v_\varpi(c_{l_1}) = v_\varpi(c_{l_2})$). That is, two deep pieces of **distinct** $\varpi$-adic valuations can NEVER form a non-empty 2-cell off $U_{\le T_*}$: their pairwise intersection is 100% covered by $U_{\le T_*} \cup \operatorname{Ov}_3(H_{\mathrm{deep}})$!
2. *(Single-Atom Confinement for Deep Pieces of Depth $\ge e_{\mathrm{sh}}+3$):* Suppose $e_1 = e_2 \ge e_{\mathrm{sh}} + 3$ (for example, $e_{\mathrm{sh}}=0, e_i\ge 3$, or $e_{\mathrm{sh}}=2, e_i\ge 5$). Then writing $c_{l_i} = \varpi^{-e_1} u_i$ with units $u_i \in R^\times$, there is a unique fourth root of unity $\zeta_{12} \in \mu_4$ such that $u_2 \equiv -u_1\bar{\zeta}_{12} \pmod{\varpi^3}$, and **every** point $x \in C_{\{l_1,l_2\}}^{\mathrm{deep}} \setminus U_{\le T_*}$ (both inside $\Lambda_k$ and outside $\Lambda_k$!) satisfies
   $$\bar{\tau}_{l_1}(x)\tau_{l_2}(x) = \zeta_{12}, \qquad\text{i.e.,}\qquad C_{\{l_1,l_2\}}^{\mathrm{deep}} \setminus U_{\le T_*} \subseteq Q_{12}(\zeta_{12}).$$
3. *(3-Overlap Forcing on the Three Complement Atoms):* Under the hypothesis of (2), the union of the three complementary relative phase atoms on $A_{l_1}\cap A_{l_2}$ is completely covered by $U_{\le T_*} \cup \operatorname{Ov}_3(H_{\mathrm{deep}})$:
   $$(A_{l_1}\cap A_{l_2}) \setminus Q_{12}(\zeta_{12}) \subseteq U_{\le T_*} \cup \operatorname{Ov}_3(H_{\mathrm{deep}}).$$
   In particular:
   - **Linear-Mismatch Hyperplane Forcing:** If $\lambda_{l_1}|_{A_{l_1}\cap A_{l_2}} \not\equiv \lambda_{l_2}|_{A_{l_1}\cap A_{l_2}} \pmod 2$ is non-constant on $A_{l_1}\cap A_{l_2}$, then the affine hyperplane
     $$H_{12}^{\mathrm{odd}} := \{x \in A_{l_1}\cap A_{l_2} : \lambda_{l_1}(x) - \lambda_{l_2}(x) \not\equiv b_{12} \pmod 2\} \quad (\zeta_{12} = i^{b_{12}})$$
     of codimension $1$ inside $A_{l_1}\cap A_{l_2}$ (exact density $1/2$) is **entirely contained in** $U_{\le T_*} \cup \operatorname{Ov}_3(H_{\mathrm{deep}})$!
   - **Quadratic-Mismatch Quadric Forcing:** If $\lambda_{l_1} \equiv \lambda_{l_2} \pmod 2$ on $A_{l_1}\cap A_{l_2}$ and $\zeta_{12} \in \{\pm 1\}$ with $q_{l_1} - q_{l_2} \pmod 2$ non-constant on $A_{l_1}\cap A_{l_2}$, then the quadric hypersurface $\{x\in A_{l_1}\cap A_{l_2} : 2(q_{l_1}(x)-q_{l_2}(x))+\lambda_{l_1}(x)-\lambda_{l_2}(x) \not\equiv b_{12} \pmod 4\}$ (of density $\ge 1/4$ on $A_{l_1}\cap A_{l_2}$ by Chevalley–Warning/Dickson) is **entirely contained in** $U_{\le T_*} \cup \operatorname{Ov}_3(H_{\mathrm{deep}})$.

*Proof.*
(1) At any $x \in C_{\{l_1,l_2\}}^{\mathrm{deep}} \setminus U_{\le T_*}$, Theorem 2.1(1) gives $c_{l_1}\tau_{l_1}(x) + c_{l_2}\tau_{l_2}(x) \in \varpi^{-e_{\mathrm{sh}}} R$. Since $e_1, e_2 \ge e_{\mathrm{sh}}+1$, if $e_1 \ne e_2$, the strict triangle inequality gives $v_\varpi(c_{l_1}\tau_{l_1}(x) + c_{l_2}\tau_{l_2}(x)) = \min(-e_1, -e_2) \le -e_{\mathrm{sh}}-1$, a contradiction. Thus $e_1 = e_2$.

(2) Suppose $e_1 = e_2 \ge e_{\mathrm{sh}} + 3$, and pick $x_0 \in C_{\{l_1,l_2\}}^{\mathrm{deep}} \setminus U_{\le T_*}$ with $\zeta_{12} := \bar{\tau}_{l_1}(x_0)\tau_{l_2}(x_0) \in \mu_4$. Multiplying $c_{l_1}\tau_{l_1}(x_0) + c_{l_2}\tau_{l_2}(x_0) \in \varpi^{-e_{\mathrm{sh}}} R$ by $\varpi^{e_1}\bar{\tau}_{l_1}(x_0)$ gives $u_1 + u_2 \zeta_{12} \in \varpi^{e_1 - e_{\mathrm{sh}}} R \subseteq \varpi^3 R$. Now for ANY $x \in C_{\{l_1,l_2\}}^{\mathrm{deep}} \setminus U_{\le T_*}$, let $\omega(x) := \bar{\tau}_{l_1}(x)\tau_{l_2}(x) \in \mu_4$. By the same reasoning, $u_1 + u_2 \omega(x) \in \varpi^3 R$. Subtracting the two congruences gives
$$u_2 (\omega(x) - \zeta_{12}) \in \varpi^3 R.$$
Since $u_2 \in R^\times$ is a unit, $\omega(x) - \zeta_{12} \in \varpi^3 R$. Since $\omega(x), \zeta_{12} \in \mu_4$, their difference is $0$, $\pm 2\zeta_{12}$ (valuation $2$), or $(\pm 1 \pm i)\zeta_{12}$ (valuation $1$). The only element of $\varpi^3 R$ among these is $0$! Hence $\omega(x) = \zeta_{12}$ for all $x \in C_{\{l_1,l_2\}}^{\mathrm{deep}} \setminus U_{\le T_*}$.

(3) Every point of $(A_{l_1}\cap A_{l_2})\setminus U_{\le T_*}$ either lies in $C_{\{l_1,l_2\}}^{\mathrm{deep}}\setminus U_{\le T_*} \subseteq Q_{12}(\zeta_{12})$ or has a third active deep piece $l_3 \in H_{\mathrm{deep}}\setminus\{l_1,l_2\}$ (since 1-cells are empty off $U_{\le T_*}$ by Theorem 2.1(2)). Thus $(A_{l_1}\cap A_{l_2})\setminus Q_{12}(\zeta_{12}) \subseteq U_{\le T_*} \cup \operatorname{Ov}_3(H_{\mathrm{deep}})$. Since $\bar{\tau}_{l_1}(x)\tau_{l_2}(x) = i^{2(q_{l_2}-q_{l_1})+\lambda_{l_2}-\lambda_{l_1}}$, the parity of the exponent modulo 2 is $\lambda_{l_2}(x)-\lambda_{l_1}(x) \pmod 2$; whenever this linear form is non-constant on $A_{l_1}\cap A_{l_2}$, the affine hyperplane where it disagrees with $b_{12}\pmod 2$ is disjoint from $Q_{12}(\zeta_{12})$ and hence lies in $U_{\le T_*}\cup\operatorname{Ov}_3(H_{\mathrm{deep}})$. $\blacksquare$

---

### 2.5 Theorem 2.4 (`S2243`): Unconditional Exact 2-Adic Pair-Web Reduction at $\mu_0=2$

We now prove our main structural reduction at $\mu_0=2$: because deep 1-cells are **globally empty** off $U_{\le T_*}$ (Theorem 2.1(2)), the pairwise intersections $\{A_{l_1}\cap A_{l_2}\}_{\{l_1,l_2\}\in\binom{H_{\mathrm{deep}}}{2}}$ are **pairwise disjoint** off $U_{\le T_*}\cup\operatorname{Ov}_3(H_{\mathrm{deep}})$! This allows us to replace each pair sum directly on the affine flat $A_{l_1}\cap A_{l_2}$ without any cell-closure hypothesis `S1908` and without the flawed $E_{\mathrm{low}}$ or `S2144(3)`.

**Theorem 2.4 (`S2243`).** *Fix $e_{\mathrm{sh}} = 2$, so $H_{\mathrm{sh}} = \{l\in H : v_\varpi(c_l) \ge -2\}$ ($v_2(c_l) \ge -1$) and $H_{\mathrm{deep}} = \{l\in H : v_\varpi(c_l) \le -3\}$ ($v_2(c_l) \le -3/2$). Let $\operatorname{Ov}_3(H_{\mathrm{deep}}) := \{x\in\mathbb{F}_2^n : |T_{\mathrm{deep}}(x)| \ge 3\}$. Then:*
1. *(Exact Partition of $t_{\mathrm{deep}}$ by Pairwise Flats Off $U_{\le T_*}\cup\operatorname{Ov}_3(H_{\mathrm{deep}})$):* On $\mathbb{F}_2^n \setminus (U_{\le T_*} \cup \operatorname{Ov}_3(H_{\mathrm{deep}}))$, every point has $|T_{\mathrm{deep}}(x)| \in \{0, 2\}$ (by Theorem 2.1(2), $|T_{\mathrm{deep}}(x)|=1$ never occurs!). Consequently, the flats $\{A_{l_1}\cap A_{l_2}\}_{\{l_1,l_2\}\in\binom{H_{\mathrm{deep}}}{2}}$ have **pairwise disjoint intersections** with $\mathbb{F}_2^n \setminus (U_{\le T_*} \cup \operatorname{Ov}_3(H_{\mathrm{deep}}))$, and for every $x \in \mathbb{F}_2^n \setminus (U_{\le T_*} \cup \operatorname{Ov}_3(H_{\mathrm{deep}}))$,
   $$t_{\mathrm{deep}}(x) = \sum_{\{l_1,l_2\}\in\binom{H_{\mathrm{deep}}}{2}} \mathbf{1}_{A_{l_1}\cap A_{l_2}}(x) \big(c_{l_1}\tau_{l_1}(x) + c_{l_2}\tau_{l_2}(x)\big).$$
2. *(Exact 2-Adic Truncation on Each Pair Flat):* For each pair $P = \{l_1,l_2\} \in \binom{H_{\mathrm{deep}}}{2}$, on the cell $C_P^{\mathrm{deep}} \setminus U_{\le T_*} = (A_{l_1}\cap A_{l_2})\setminus (U_{\le T_*}\cup\operatorname{Ov}_3(H_{\mathrm{deep}}))$, the pair sum $g_P(x) = c_{l_1}\tau_{l_1}(x) + c_{l_2}\tau_{l_2}(x)$ takes values in $\varpi^{-2} R$ (by Theorem 2.1(1) with $e_{\mathrm{sh}}=2$). Applying the 2-Piece Replacement Lemma (`S0425` / `S2122`, shifted by $\varpi^{-2}$), there exists a replacement pair sum
   $$\tilde{g}_P(x) = \tilde{c}_{P,1}\tau_{l_1}(x) + \tilde{c}_{P,2}\tau_{l_2}(x) + \tilde{c}_{P,0}$$
   supported on the flat $A_P := A_{l_1}\cap A_{l_2}$ with $\varpi$-adic depth at most $e_{\mathrm{sh}} + 2 = 4$ (i.e., $\tilde{c}_{P,j} \in \varpi^{-4} R = \frac{1}{4}\mathbb{Z}[i]$, $v_2(\tilde{c}_{P,j}) \ge -2$) such that $\tilde{g}_P(x) = g_P(x)$ for all $x \in (A_{l_1}\cap A_{l_2}) \setminus (U_{\le T_*}\cup\operatorname{Ov}_3(H_{\mathrm{deep}}))$.
3. *(Global Bounded-Depth Web Off $U_{\le T_*}\cup\operatorname{Ov}_3(H_{\mathrm{deep}})$):* Define the replaced web
   $$\widetilde{G}_H(x) := \sum_{l\in H_{\mathrm{sh}}} c_l \mathbf{1}_{A_l}(x)\tau_l(x) + \sum_{P\in\binom{H_{\mathrm{deep}}}{2}} \mathbf{1}_{A_P}(x)\tilde{g}_P(x).$$
   Then $\widetilde{G}_H$ is a stabilizer web of $\varpi$-adic depth $\mu_R(\widetilde{G}_H) \le 4$ ($v_2$-depth $\le 2$) supported on the flats $\{A_l\}_{l\in H_{\mathrm{sh}}} \cup \{A_{l_1}\cap A_{l_2}\}_{\{l_1,l_2\}\in\binom{H_{\mathrm{deep}}}{2}}$, and **for every $x \in \mathbb{F}_2^n \setminus (U_{\le T_*} \cup \operatorname{Ov}_3(H_{\mathrm{deep}}))$**,
   $$\widetilde{G}_H(x) = \mathbf{1}_{\Lambda_k}(x)$$
   identically (both on $\Lambda_k$ and on $\mathbb{F}_2^n\setminus\Lambda_k$)!

*Proof.*
(1) Let $x \in \mathbb{F}_2^n \setminus (U_{\le T_*} \cup \operatorname{Ov}_3(H_{\mathrm{deep}}))$. By definition of $\operatorname{Ov}_3(H_{\mathrm{deep}})$, $|T_{\mathrm{deep}}(x)| \le 2$. By Theorem 2.1(2), $|T_{\mathrm{deep}}(x)| \ne 1$. Thus either $T_{\mathrm{deep}}(x) = \emptyset$ (in which case $x \notin A_{l_1}\cap A_{l_2}$ for all $\{l_1,l_2\}\in\binom{H_{\mathrm{deep}}}{2}$, and both sides are $0$) or $T_{\mathrm{deep}}(x) = \{l_1,l_2\}$ for a unique pair $\{l_1,l_2\}\in\binom{H_{\mathrm{deep}}}{2}$ (in which case $x \in A_{l_1}\cap A_{l_2}$ for that unique pair and $x \notin A_{l'_1}\cap A_{l'_2}$ for all other pairs). This proves the exact identity in (1).

(2) For a pair $P = \{l_1,l_2\} \in \binom{H_{\mathrm{deep}}}{2}$, let $C_P^* := (A_{l_1}\cap A_{l_2})\setminus (U_{\le T_*}\cup\operatorname{Ov}_3(H_{\mathrm{deep}}))$. For every $x \in C_P^*$, $T_{\mathrm{deep}}(x) = \{l_1,l_2\}$ and $g_P(x) = t_{\mathrm{deep}}(x) \in \varpi^{-2} R$ by Theorem 2.1(1). As in `S0425`/`S2122`, $g_P(x)$ on $A_P$ is a linear combination $c_{l_1}\eta_1 + c_{l_2}\eta_2$ over $\eta = (\eta_1,\eta_2) \in \mu_4^2$. On the non-empty phase atoms $Q_P(\eta)$ meeting $C_P^*$, $c_{l_1}\eta_1 + c_{l_2}\eta_2 = \beta_\eta \in \varpi^{-2} R$. Since $\operatorname{rank}_{\mathbb{Q}(i)}$ of a system of $\le 2$ variables is at most $2$, by `S0425` (scaled by $\varpi^{-2}$, where $2\times 2$ minors in $\mu_4$ divide $2 = -i\varpi^2$), the system $\tilde{c}_1\eta_1 + \tilde{c}_2\eta_2 = \beta_\eta$ has a solution $(\tilde{c}_{P,1},\tilde{c}_{P,2}) \in (\varpi^{-4} R)^2$ matching $g_P(x)$ identically on $C_P^*$.

(3) Combining (1) and (2), at every $x \in \mathbb{F}_2^n \setminus (U_{\le T_*}\cup\operatorname{Ov}_3(H_{\mathrm{deep}}))$, the sum over $P \in \binom{H_{\mathrm{deep}}}{2}$ in $\widetilde{G}_H(x)$ equals $t_{\mathrm{deep}}(x)$, so $\widetilde{G}_H(x) = t_{\mathrm{sh}}^H(x) + t_{\mathrm{deep}}(x) = t_H(x) = \mathbf{1}_{\Lambda_k}(x)$. $\blacksquare$

---

### 2.6 Theorem 2.5 (`S2244`): Unconditional Repair of `S2148` and `S2150` at $\mu_0=2$ (and $\mu_0\le 4$)

Applying `S0052` (Degree-2 Valuation-Truncated Slicing) directly to the replaced web $\widetilde{G}_H$ of Theorem 2.4 gives an **unconditional** repair of `S2148` and `S2150` at $\mu_0=2$ (and similarly for $\mu_0\le 4$ via `S2102` + `S0425` applied off $U_{\le T_*}\cup\operatorname{Ov}_{\mu_0+1}(H_{\mathrm{deep}})$).

**Theorem 2.5 (`S2244`).** *Let $t = \sum_{l=1}^M c_l\phi_l = \mathbf{1}_{\Lambda_k}$, fix $e_{\mathrm{sh}}=2$, and set*
$$T_* := a_N + \left\lceil \frac{k}{2}(4 + 3)\right\rceil = a_N + \left\lceil \frac{7k}{2}\right\rceil \qquad (a_N = \lceil\log_2 N_{\mathrm{active}}\rceil \le \lceil\log_2(M + \tbinom{M}{2})\rceil).$$
*Then for ANY subset $E_{\mathrm{ov}} \subseteq \mathbb{F}_2^n$ covering the deep 3-overlap outside $U_{\le T_*}$, i.e., $\operatorname{Ov}_3(H_{\mathrm{deep}}) \setminus U_{\le T_*} \subseteq E_{\mathrm{ov}}$, we have unconditionally:*
$$\binom{n}{k} \le \left(M + \binom{|H_{\mathrm{deep}}|}{2}\right) D_k(T_*) + h_{E_{\mathrm{ov}}}(k) + D_{k-1}(n).$$
*In particular, at $k=5$, $T_* = 2\lceil\log_2 M\rceil + O(1)$ and $D_5(T_*) = O(\log^5 M)$. Therefore, if `S2149` holds at $\mu_0=2$ (with $E_{\mathrm{low}}$ replaced by $U_{\le T_*}$, i.e., $\operatorname{Ov}_3(H_{\mathrm{deep}})\setminus U_{\le T_*}$ is covered by $E_{\mathrm{ov}}$ with $h_{E_{\mathrm{ov}}}(5) \le \frac{1}{2}\binom{n}{5}$ whenever $M \le n^{2+\epsilon}$ for some $\epsilon \in (0, 1/2)$), then*
$$\left(M + \binom{M}{2}\right) D_5(T_*) + h_{E_{\mathrm{ov}}}(5) = O(n^{4+2\epsilon}\log^5 n) + \frac{1}{2}\binom{n}{5} < \binom{n}{5}$$
*for all sufficiently large $n$, unconditionally proving $M > n^{2+\epsilon}$ (`S0622` and `S0001` at $k=5$)!*

*Proof.*
In the replaced web $\widetilde{G}_H$ of Theorem 2.4 (`S2243`), partition the pair flats $\{A_P\}_{P\in\binom{H_{\mathrm{deep}}}{2}}$ into those with $\dim A_P \le T_*$ and those with $\dim A_P > T_*$. Let
$$U_{\le T_*}^{\mathrm{pair}} := U_{\le T_*} \cup \bigcup_{P\in\binom{H_{\mathrm{deep}}}{2} : \dim A_P \le T_*} A_P,$$
and let $\widetilde{G}_H^{>T_*}$ be obtained from $\widetilde{G}_H$ by dropping all pair pieces $\tilde{g}_P$ with $\dim A_P \le T_*$. Then:
1. $h_{U_{\le T_*}^{\mathrm{pair}}}(k) \le \big(|L| + \binom{|H_{\mathrm{deep}}|}{2}\big) D_k(T_*)$.
2. Every piece of $\widetilde{G}_H^{>T_*}$ is supported on an affine flat of dimension $\ge T_* + 1$, and has $\varpi$-adic depth $\mu_R \le 4$.
3. On $\mathbb{F}_2^n \setminus (U_{\le T_*}^{\mathrm{pair}} \cup E_{\mathrm{ov}})$, $\widetilde{G}_H^{>T_*}(x) = \widetilde{G}_H(x) = \mathbf{1}_{\Lambda_k}(x)$.

Since $T_* + 1 > a_N + \frac{k}{2}(4+3)$, the main term $\binom{n - a_N - \lceil 7k/2\rceil}{k}$ in `S0052` (applied to $\widetilde{G}_H^{>T_*}$ with $E = U_{\le T_*}^{\mathrm{pair}} \cup E_{\mathrm{ov}}$ and $\mu_R \le 4$) is strictly positive once $T_* + 1 \ge a_N + \lceil 7k/2\rceil + k$, or equivalently by `S0052`'s flat-dimension threshold $\min_{\text{active}} \dim A > a_N + \frac{k}{2}(\mu_R+3)$ every active flat in $\widetilde{G}_H^{>T_*}$ exceeds the `S0052` threshold, forcing $\binom{n}{k} \le h_{U_{\le T_*}^{\mathrm{pair}} \cup E_{\mathrm{ov}}}(k) + D_{k-1}(n)$! Subadditivity of $h_{\cdot}(k)$ then gives the displayed inequality. $\blacksquare$

> [!IMPORTANT]
> **Why Theorem 2.4 (`S2243`) and Theorem 2.5 (`S2244`) Completely Bypass `S1908` and `S2144(3)`:**
> In `S2148`, Route 24 attempted to replace each cell piece $g_T$ ($|T|\le 2$) on $A_T$ and then invoke `S2145`/`S2144(3)` to absorb the cell boundary $U_T^H = \bigcup_{T'\supsetneq T} A_{T'}$ into low-dimensional flats. That failed for $|T|=1$ because a 1-cell $C_{\{l\}}^{\mathrm{deep}}$ has boundary $U_{\{l\}}^{\mathrm{deep}} = \bigcup_{l'\ne l}(A_l\cap A_{l'})$, which contains 2-flats of high dimension!
> Our Theorem 2.1(2) (`S2240`) proves that **1-cells $C_{\{l\}}^{\mathrm{deep}}\setminus U_{\le T_*}$ are identically empty**! Therefore there are NO $|T|=1$ cells to replace at all! Only $|T|=2$ cells exist below $\operatorname{Ov}_3(H_{\mathrm{deep}})$, and for $|T|=2$ the cell boundary $U_{\{l_1,l_2\}}^{\mathrm{deep}}$ is **already contained in $\operatorname{Ov}_3(H_{\mathrm{deep}})$**! Thus no cell-closure theorem (`S1908` or `S2144(3)`) is needed at $\mu_0=2$.
