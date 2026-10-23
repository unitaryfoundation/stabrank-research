# Route 22: Cell-Closure Enlargement, Truncated Closures, and Local Cell Bounds (S1908, S1907, S1726)

Status: DONE (2026-10-14). Round 30, Wave 2, Route 22. Proposed cards `S2100`–`S2110` in `attacks/round30-structure/cards-22/`.

## 0. Reading notes and overview

Read: `CLAUDE.md`, `ledger/README.md`, `S0828`, `S0831`, `S1720`–`S1726` (Route 06), `S1901`–`S1909` (Route 15 and Referee 21), `S1920`–`S1928` (Route 16 and Referee 20), `S0420`, `S0424`, `S0425`, `S0544`, `S0620`, `S0622`, `S0623`, `S0663`, `S0710`, `S0740`, `S0741`, `S0986`, `S1100`, `S1620`.

**Summary of main results (100% asymptotic and structural theory):**
1. **Exact Cell Decoupling (Theorem 1.2, Proved, `S2100`):** Boolean Möbius inversion over the intersection poset $\mathcal{I}(B)$ proves the exact identity
   $$e(V, B^{\mathrm{cell}}) = \max_{T\ \text{realised}} \epsilon_T(V) \le \max_{T\ \text{realised}} \epsilon_T.$$
   All multi-flat carry propagation (`S0663`, `S0562`) vanishes identically in $B^{\mathrm{cell}}$; the cell-closure problem decouples completely into independent local Smith problems on the exact regions $\Omega_T$.
2. **Relative Enlargement Composition & Flat vs. Non-Flat Splitting (Proposition 1.3 & Theorem 1.6, Proved, `S2101`):** Separating genuine flat cells ($\Omega_T = A_T$) from non-flat cells ($\Omega_T \subsetneq A_T$, which automatically satisfy $|T| \le \mu - 1$) yields
   $$r(V, V^{\mathrm{cell}}) \le \max\Big( \max_{T\ \text{non-flat}} \epsilon_T(V),\ \max_{T\ \text{flat}} a_{\max}(V_T) \Big) \le \max\Big( \max_{T\ \text{non-flat}} \epsilon_T,\ \max_{T\ \text{flat}} a_{\max}(V_T) \Big).$$
   Consequently (**Corollary 1.7, Proved**), Conjecture `S1908` ($r(V, V^{\mathrm{cell}}) \le 2\lceil\log_2\mu\rceil$ in $v_\varpi$, i.e. $\le \lceil\log_2\mu\rceil$ powers of $2$) holds unconditionally for **$\mu \le 4$ with general $\mu_4$ phases** and for **$\mu \le 6$ with real phase ratios**, while the stronger basis form $\varpi^{2\lceil\log_2\mu\rceil} L_V \subseteq L_{B^{\mathrm{cell}}}$ holds for $\mu \le 3$ general and $\mu \le 6$ real, and is refuted at $\mu = 4$ general (`S0425`).
3. **Truncated Cell-Closure Theorem & Deep-Web Pruning (Theorem 2.1 & Corollary 2.2, Proved, `S2102`):** Truncating the Boolean Möbius inversion at intersections of size $|T| \le \mu$ on the deep web $W = \{l : v_\varpi(b_l) < 0\}$ and absorbing the exceptional high-multiplicity locus $H_\mu(W) = \{x : m_W(x) > \mu\}$ removes both the exponential cell count $N \le 2^M$ and the ladder factor $(4\lfloor n/2\rfloor + 5)^\mu$ of `S1722`/`S1922`, giving an **$n$-free** enlargement of dimension
   $$\dim V' \le M + |H_\mu(W)| + \mu N_{\le \mu}(W) \le M + |H_\mu(W)| + \mu \sum_{j=1}^\mu \binom{|W|}{j}$$
   at relative exponent $e_\mu(W) \le \bar{e}(\mu) \le s(\mu)$ (where $\bar{e}(\mu) = 0, 2, 3, 4$ for $\mu = 1, 2, 3, 4$).
4. **Affine Phase Splitting & Real-Phase Cell-Closure Reduction (Theorem 3.1 & Proposition 3.2, Proved, `S2103`):** Writing $\tau_l = \kappa_l i^{\lambda_l} (-1)^{q_l}$ and partitioning each flat $A_l = A_{l,0} \sqcup A_{l,1}$ along the affine hyperplane $\lambda_l \in \{0, 1\}$ produces a purely real-phase family $B^{\mathrm{re}}$ of size $\le 2M$ with the **exact same pointwise multiplicity** $m_{B^{\mathrm{re}}}(x) = m_B(x) \le \mu$ at every $x \in \mathbb{F}_2^n$. Its cell closure $V^{\mathrm{aff-cell}} = (V^{\mathrm{re}})^{\mathrm{cell}}$ has $n$-free dimension $\le \mu 2^\mu N \le \mu (2M+1)^\mu$ and achieves $r(V, V^{\mathrm{aff-cell}}) \le s_{\mathbb{R}}(\mu) \le 2\lceil\log_2\mu\rceil$ unconditionally up to **$\mu = 6$** for arbitrary $\mu_4$ phases (and $\le 2\lfloor\log_2\mu\rfloor \le 2\log_2\mu$ for $\mu \le 5$, improving `S1903`'s tensor-product constant $c(\mu_0)$ to the sharp $C_0 = 2$ for all $\mu_0 \le 5$).
5. **End-to-End Layer Bound: Improving $k > 3\mu$ (`S1724`, `S1922`, `S1926`, `S1927`) to $k > 2\mu$ (Theorem 4.1, Corollary 4.2, Conjecture 4.3, Theorem 4.4, Proved, `S2104`–`S2106`):** Feeding the $n$-free truncated cell closure into the layer depth inequality `S0620` (`S1620`) eliminates the $(2n+5)^\mu$ factor of `S1724` and `S1922`:
   $$\left(\frac{n - k + 1}{k\big(\log_2 n + \frac{\bar{e}(\mu)+5}{2}\big)}\right)^k \le M + |H_\mu(W)| + \mu \sum_{j=1}^\mu \binom{M}{j}.$$
   Consequently, any cheap layer decomposition ($M \le n^{2+\epsilon}$) must have deep multiplicity $\mu \ge \frac{k}{2+\epsilon} - o(1)$ (rather than $\frac{k}{3+\epsilon} - o(1)$) on $\Omega((n/\log n)^k)$ points, and bounded deep multiplicity $\le \mu_0$ off a sparse set implies the super-quadratic goal `S0622` and `S0023` already for **$k \ge 2\mu_0 + 1$** (e.g. at the classical layer $k = 5$ for $\mu_0 = 2$).

---

## 1. Cell decoupling, relative enlargement, and the local reduction of S1908

### 1.1 Setup and notation

We follow the conventions of [[S0100]], [[S0710]], [[S0741]], [[S0820]], and Route 15 (`15-multiplicity-form.md`):
- $R = \mathbb{Z}[i]_{(\varpi)}$ is the localization of $\mathbb{Z}[i]$ at $\varpi = 1+i$, with fraction field $K = \mathbb{Q}(i)$ and valuation $v = v_\varpi$. Since $2 = -i\varpi^2$, we have $v_\varpi(2) = 2$ and $v_\varpi(z) = v_2(|z|^2)$ for $z \in \mathbb{Z}[i]$.
  *(Valuation translation note:* All lattice exponents $e$, $a_{\max}(V)$, $r(V, W)$, $\epsilon_T$ in the ledger are measured in powers of $\varpi$. A $\varpi$-exponent $e$ corresponds to $\lceil e/2 \rceil$ powers of $2$ in the $2$-adic valuation $v_2$; thus $2\lceil\log_2\mu\rceil$ in $v_\varpi$ is $\lceil\log_2\mu\rceil$ in $v_2$, while the multi-flat two-strand chain depth $a_{\max} = 2(L+1) = (M+2)/2$ in $v_\varpi$ of [[S0663]] corresponds to $\lfloor(M+2)/4\rfloor = L+1$ powers of $2$.)
- Let $B = \{s_l = \tau_l \mathbf{1}_{A_l}\}_{l=1}^M$ be a spanning set (or basis) of unit-entry stabilizer states of $V = \mathrm{span}_K(B) \subseteq K^{2^n}$, where $A_l \subseteq \mathbb{F}_2^n$ is an affine flat and $\tau_l = \kappa_l i^{\lambda_l} (-1)^{q_l}$ ($\kappa_l \in \mu_4$, $\lambda_l : A_l \to \{0, 1\}$ affine, $q_l : A_l \to \mathbb{F}_2$ quadratic).
- For $x \in \mathbb{F}_2^n$, let $T(x) = \{l \in [M] : x \in A_l\}$ be the set of active pieces at $x$, and let $\mu = \mu_B = \max_{x \in \mathbb{F}_2^n} |T(x)|$ be the multiplicity of $B$.
- For $\emptyset \ne T \subseteq [M]$, let $A_T = \bigcap_{l \in T} A_l$ (an affine flat or empty) and let
  $$\Omega_T = A_T^\circ = \{x \in \mathbb{F}_2^n : T(x) = T\} = A_T \setminus \bigcup_{l \notin T} A_l$$
  be the **exact region** of $T$. We say $T$ is **realised** if $\Omega_T \ne \emptyset$. Write $\mathcal{I}(B) = \{\emptyset \ne T \subseteq [M] : A_T \ne \emptyset\}$ and $N = |\mathcal{I}(B)|$.
- The **cell closure** of $B$ is
  $$B^{\mathrm{cell}} = \{\tau_l \mathbf{1}_{A_T} : T \in \mathcal{I}(B),\ l \in T\}, \qquad V^{\mathrm{cell}} = \mathrm{span}_K(B^{\mathrm{cell}}).$$
  Since $A_T$ is a flat, each $\tau_l \mathbf{1}_{A_T}$ is a unit-entry stabilizer state; taking $T = \{l\}$ shows $B \subseteq B^{\mathrm{cell}}$ and $V \subseteq V^{\mathrm{cell}}$, with $|B^{\mathrm{cell}}| = \sum_{T \in \mathcal{I}(B)} |T| \le \mu N$ and $\dim V^{\mathrm{cell}} \le \mu N$.
- For stabilizer-spanned $V \subseteq W$ and a stabilizer spanning set $B'$ of $W$, let $L_V = V \cap R^{2^n}$, $L_{B'} = \sum_{s \in B'} R s$, and $L_S(W) = \sum_{s \in \Sigma(W)} R s$ (where $\Sigma(W)$ is the set of unit-entry stabilizer states in $W$). The **basis-relative exponent** and **relative exponent** ([[S0710]], [[S0741]]) are
  $$e(V, B') = \min\{e \ge 0 : \varpi^e L_V \subseteq L_{B'}\}, \qquad r(V, W) = \min\{e \ge 0 : \varpi^e L_V \subseteq L_S(W)\} \le e(V, B').$$
- For each realised $T$ ($\Omega_T \ne \emptyset$), let $N_T$ be the $\Omega_T \times T$ matrix $(N_T)_{x, l} = \tau_l(x) \in \mu_4$, $\rho_T = \mathrm{rank}_K(N_T) \le |T| \le \mu$, and $\Lambda_T = N_T R^T \subseteq R^{\Omega_T}$. Its saturation in $R^{\Omega_T}$ is $\overline{\Lambda}_T = K\Lambda_T \cap R^{\Omega_T}$, and the torsion quotient $\overline{\Lambda}_T / \Lambda_T = \mathrm{tors}(R^{\Omega_T} / \Lambda_T) \cong \bigoplus_{j=1}^{\rho_T} R / d_j(N_T) R$ has exponent
  $$\epsilon_T = v_\varpi(d_{\rho_T}(N_T)) = \min\{e \ge 0 : \varpi^e \overline{\Lambda}_T \subseteq \Lambda_T\},$$
  where $d_1(N_T) \mid \dots \mid d_{\rho_T}(N_T)$ are the invariant factors of $N_T$ over $R$. Define the **$V$-restricted local exponent** on $\Omega_T$ by
  $$\epsilon_T(V) = \min\{e \ge 0 : \varpi^e t|_{\Omega_T} \in \Lambda_T \ \forall t \in L_V\}.$$
  Since every $t = \sum_{l=1}^M c_l s_l \in L_V$ satisfies $t|_{\Omega_T} = \sum_{l \in T} c_l \tau_l|_{\Omega_T} \in K\Lambda_T \cap R^{\Omega_T} = \overline{\Lambda}_T$, we have $\epsilon_T(V) \le \epsilon_T$.

### 1.2 Cell decoupling via Boolean Möbius inversion (Proved)

**Theorem 1.2 (Cell Decoupling — Proved, card `S2100`).** *For every finite family $B = \{\tau_l \mathbf{1}_{A_l}\}_{l=1}^M$ of unit-entry stabilizer states spanning $V$,*
$$e(V, B^{\mathrm{cell}}) = \max_{T\ \mathrm{realised}} \epsilon_T(V) \le \max_{T\ \mathrm{realised}} \epsilon_T.$$
*Consequently, $r(V, V^{\mathrm{cell}}) \le e(V, B^{\mathrm{cell}}) \le \max_{T\ \mathrm{realised}} \epsilon_T$.*

*Proof.* ($\le$) Let $e = \max_{T\ \mathrm{realised}} \epsilon_T(V)$ and fix $t \in L_V$. For each realised $T$ ($\Omega_T \ne \emptyset$), by definition of $\epsilon_T(V)$ we may choose coefficients $f_l(T) \in R$ ($l \in T$) such that
$$\varpi^e t(x) = \sum_{l \in T} f_l(T) \tau_l(x) \qquad (\forall x \in \Omega_T).$$
For every non-realised $T \in \mathcal{I}(B)$ ($\Omega_T = \emptyset$ while $A_T \ne \emptyset$), set $f_l(T) = 0 \in R$ for all $l \in T$. Note that if $T \in \mathcal{I}(B)$ and $\{l\} \subseteq T' \subseteq T$, then $A_{T'} \supseteq A_T \ne \emptyset$, so $T' \in \mathcal{I}(B)$ and $f_l(T') \in R$ is defined. Define $d_{l, T} \in R$ for all $T \in \mathcal{I}(B)$ and $l \in T$ by Boolean Möbius inversion on the interval $[\{l\}, T]$:
$$d_{l, T} = \sum_{l \in T' \subseteq T} (-1)^{|T \setminus T'|} f_l(T') \in R.$$
Then for any $U \in \mathcal{I}(B)$ and $l \in U$, standard Boolean Möbius inversion gives
$$\sum_{l \in T \subseteq U} d_{l, T} = \sum_{l \in T' \subseteq U} f_l(T') \sum_{T' \subseteq T \subseteq U} (-1)^{|T \setminus T'|} = f_l(U).$$
Now evaluate the element $g = \sum_{T \in \mathcal{I}(B)} \sum_{l \in T} d_{l, T} \tau_l \mathbf{1}_{A_T} \in L_{B^{\mathrm{cell}}}$ at any point $x \in \mathbb{F}_2^n$. If $T(x) = \emptyset$, then $t(x) = 0$ and $\mathbf{1}_{A_T}(x) = 0$ for all $T \in \mathcal{I}(B)$. If $T(x) \ne \emptyset$, then $x \in \Omega_{T(x)}$ so $T(x)$ is realised, and for any $T \subseteq [M]$ we have $\mathbf{1}_{A_T}(x) = 1 \iff T \subseteq T(x)$. Hence
$$g(x) = \sum_{l \in T(x)} \tau_l(x) \sum_{l \in T \subseteq T(x)} d_{l, T} = \sum_{l \in T(x)} \tau_l(x) f_l(T(x)) = \varpi^e t(x).$$
Thus $\varpi^e t = g \in L_{B^{\mathrm{cell}}}$, proving $e(V, B^{\mathrm{cell}}) \le e$.

($\ge$) Conversely, suppose $\varpi^e t = \sum_{T \in \mathcal{I}(B)} \sum_{l \in T} d_{l, T} \tau_l \mathbf{1}_{A_T}$ with $d_{l, T} \in R$. Restricting both sides to $\Omega_U$ for any realised $U$ yields
$$\varpi^e t|_{\Omega_U} = \sum_{l \in U} \left( \sum_{l \in T \subseteq U} d_{l, T} \right) \tau_l|_{\Omega_U} \in \Lambda_U.$$
Since this holds for all $t \in L_V$, we have $e \ge \epsilon_U(V)$ for every realised $U$. $\square$

*Structural significance:* Theorem 1.2 shows that in the cell closure, the lattice problem is **strictly local**: one exact region $\Omega_T$ at a time, with zero carry propagation between distinct cells. The entire multi-flat chain mechanism ([[S0562]], [[S0663]], where carries propagate across $L$ levels to produce $a_{\max}(V) = 2(L+1) = (M+2)/2$) is killed by Boolean Möbius inversion; all that remains on each cell is the local Smith problem for the $|T| \le \mu$ restricted phases on $\Omega_T$.

### 1.3 Relative enlargement composition and the local Smith ceiling (Proved)

**Proposition 1.3 (Relative Enlargement Composition & Local-Plus-Residual Splitting — Proved, card `S2101`).** *Let $V, W, U \subseteq K^{2^n}$ be stabilizer-spanned subspaces.*
1. *(Monotonicity and Basis Bound)* *If $V \subseteq W \subseteq U$ and $B_W \subseteq \Sigma(W)$ spans $W$, then $r(V, U) \le r(V, W) \le e(V, B_W)$ and $r(V, V) = a_{\max}(V)$.*
2. *(Subadditive Composition Law)* *If $V \subseteq W \subseteq U$, then*
   $$r(V, U) \le r(V, W) + r(W, U).$$
   *More generally, if $\varpi^{e_1} L_V \subseteq L_{B_1} + L_S(U_0)$ with $B_1 \subseteq \Sigma(W)$ and $U_0 \subseteq U$, and $W_1 = \mathrm{span}_K(B_1) \subseteq U$, then $r(V, U) \le e_1 + r(W_1, U)$.*
3. *(Local-Plus-Residual Splitting)* *Suppose $\{W_\alpha\}_{\alpha \in \mathcal{F}}$ is a finite family of stabilizer-spanned subspaces of $W$ such that every $t \in L_V$ decomposes as $t = t_0 + \sum_{\alpha \in \mathcal{F}} t_\alpha$ with $t_\alpha \in L_{W_\alpha}$ and $\varpi^{e_0} t_0 \in L_S(W)$. Then*
   $$r(V, W) \le \max\Big(e_0,\ \max_{\alpha \in \mathcal{F}} r(W_\alpha, W)\Big) \le \max\Big(e_0,\ \max_{\alpha \in \mathcal{F}} a_{\max}(W_\alpha)\Big).$$

*Proof.* (1) Immediate from $L_{B_W} \subseteq L_S(W) \subseteq L_S(U)$ ([[S0710]]). (2) By definition of $r(V, W)$, $\varpi^{r(V,W)} L_V \subseteq L_S(W)$. Since every unit-entry stabilizer state in $\Sigma(W)$ lies in $W \cap R^{2^n} = L_W$, we have $L_S(W) \subseteq L_W$, whence $\varpi^{r(V,W)+r(W,U)} L_V \subseteq \varpi^{r(W,U)} L_W \subseteq L_S(U)$. The second clause follows identically from $L_{B_1} \subseteq L_{W_1}$ and $L_S(U_0) \subseteq L_S(U)$. (3) Let $e = \max(e_0, \max_\alpha r(W_\alpha, W))$. For any $t \in L_V$, $\varpi^e t_0 = \varpi^{e - e_0}(\varpi^{e_0} t_0) \in L_S(W)$, and for each $\alpha \in \mathcal{F}$, $\varpi^e t_\alpha = \varpi^{e - r(W_\alpha, W)}(\varpi^{r(W_\alpha, W)} t_\alpha) \in L_S(W)$. Since $r(W_\alpha, W) \le r(W_\alpha, W_\alpha) = a_{\max}(W_\alpha)$ by (1), the result follows. $\square$

**Lemma 1.4 (Smith Ceiling on Exact Regions, after [[S0420]] — Proved, card `S2100`).** *For every realised $T$ with $\rho_T = \mathrm{rank}_K(N_T) \le |T| \le \mu$, we have $\epsilon_T \le s(\rho_T) \le s(|T|) \le s(\mu)$, where $s(\rho) = \max_{N'} v_\varpi(d_\rho(N'))$ over all nonsingular $\rho \times \rho$ matrices $N'$ with entries in $\mu_4$; if all ratios $\tau_l / \tau_{l'}$ on $\Omega_T$ are real ($\pm 1$), then $\epsilon_T \le s_{\mathbb{R}}(\rho_T) \le s_{\mathbb{R}}(|T|) \le s_{\mathbb{R}}(\mu)$, where $s_{\mathbb{R}}(\rho)$ is the maximum over nonsingular $\rho \times \rho$ matrices with entries in $\{\pm 1\}$. Furthermore, $s(1) = s_{\mathbb{R}}(1) = 0$, and for $\rho \ge 2$:*
$$s(\rho) \le \max_{N'} v_\varpi(\det N') - (\rho - 2) \le \lfloor \rho \log_2 \rho \rfloor - (\rho - 2),$$
$$s_{\mathbb{R}}(\rho) \le \max_{N'} v_\varpi(\det N') - 2(\rho - 2) \le 2\lfloor \tfrac{\rho}{2} \log_2 \rho \rfloor - 2(\rho - 2).$$
*Small-rank values:*
- *General ($\mu_4$): $s(1) = 0$, $s(2) = 2$, $s(3) \le 3$ ($|\det|^2 \le 27 < 2^5 \implies v_\varpi(\det) \le 4$), $s(4) = 5$ ([[S0425]], exhaustive), $s(5) \le 8$ ($|\det|^2 \le 5^5 = 3125 < 2^{12} \implies v_\varpi(\det) \le 11$), $s(6) \le 11$ ($|\det|^2 \le 6^6 = 46656 < 2^{16} \implies v_\varpi(\det) \le 15$).*
- *Real ($\pm 1$): $s_{\mathbb{R}}(1) = 0$, $s_{\mathbb{R}}(2) = s_{\mathbb{R}}(3) = 2$ ($3 \times 3$ determinants lie in $\{0, \pm 4\}$), $s_{\mathbb{R}}(4) = s_{\mathbb{R}}(5) = 4$ ([[S0425]]), $s_{\mathbb{R}}(6) = 6$ ($2^5 \mid \det N'$ and $|\det N'| \le 6^3 = 216 < 2^8$ so $v_2(\det N') \le 7$, giving $v_\varpi(d_6) \le 2(7 - 4) = 6$, attained by $J - 2I$ in [[S0544]](d)), $s_{\mathbb{R}}(7) \le 8$ ($|\det N'| \le 7^{7/2} < 908 < 2^{10}$ so $v_2(\det N') \le 9$, giving $v_\varpi(d_7) \le 2(9 - 5) = 8$).*

*Proof.* Choose a subset $T' \subseteq T$ of $|T'| = \rho_T$ linearly independent columns of $N_T$. Then $K\Lambda_{T'} = K\Lambda_T$ and $\Lambda_{T'} \subseteq \Lambda_T$, so $\overline{\Lambda}_T / \Lambda_T$ is a quotient of $\overline{\Lambda}_{T'} / \Lambda_{T'}$; hence $\epsilon_T \le \epsilon_{T'}$. Choosing any nonsingular $\rho_T \times \rho_T$ row-submatrix $N'$ of $N_{T'}$ gives $\epsilon_{T'} \le v_\varpi(d_{\rho_T}(N'))$ ([[S0420]]). Since $N'$ has unit entries, $d_1(N') = 1$; every $2 \times 2$ minor of a $\mu_4$-matrix has $v_\varpi \ge 1$ (entries $\equiv 1 \pmod\varpi$) and of a $\pm 1$-matrix has $v_\varpi \ge 2$ (entries $\equiv 1 \pmod 2$), so $v_\varpi(d_j(N')) \ge 1$ (resp. $\ge 2$) for all $2 \le j \le \rho_T - 1$. Using $\sum_{j=1}^{\rho_T} v_\varpi(d_j(N')) = v_\varpi(\det N') = v_2(|\det N'|^2)$ and Hadamard's inequality $|\det N'|^2 \le \rho_T^{\rho_T}$ yields the stated bounds. Monotonicity $s(\rho) \le s(\rho+1)$ holds by bordering $N'$ with a $1$ on the diagonal and $0$s elsewhere in $R$, or $1$s in the first column and $-1$ on the new diagonal after row operations. $\square$

**Corollary 1.5 (Consequences for $L_{B^{\mathrm{cell}}}$ — Proved, card `S2100`).** *For every stabilizer basis $B$ of multiplicity $\mu$ (so $\rho_T \le |T| \le \mu$ for all realised $T$):*
- *(a) $\mu \le 3$ (arbitrary $\mu_4$ phases): $\varpi^3 L_V \subseteq L_{B^{\mathrm{cell}}}$ (and $\varpi^2 L_V \subseteq L_{B^{\mathrm{cell}}}$ for $\mu \le 2$, matching [[S1920]]). Thus [[S1908]] holds at $\mu \le 3$ ($3 \le 2\lceil\log_2 3\rceil = 4$) in the strong form with $L_{B^{\mathrm{cell}}}$.*
- *(b) Real phase ratios ($\mu \le 6$): $e(V, B^{\mathrm{cell}}) \le s_{\mathbb{R}}(\mu) \le 2\lceil\log_2 \mu\rceil$ for all $\mu \le 6$ (specifically $e(V, B^{\mathrm{cell}}) \le 0, 2, 2, 4, 4, 6$ for $\mu = 1, 2, 3, 4, 5, 6$). In particular, at $\mu \le 3$ with real phase ratios, $e(V, B^{\mathrm{cell}}) \le 2$; this proves [[S1909]](a) ($e(B^{\mathrm{cell}}) = 2$ for two-strand chains [[S0663]]) for **every** chain length $L \ge 1$ and every real multiplicity-$3$ span (confirming Route 15's Sketch 5.3 whenever the sign-chain basis has multiplicity $\le 3$).*
- *(c) $\mu = 4$ (general $\mu_4$ phases): $e(V, B^{\mathrm{cell}}) \le 5 = 2\lceil\log_2 4\rceil + 1$, and $5$ is sharp for $L_{B^{\mathrm{cell}}}$: [[S0425]] found $48$ realisable single-flat $\mu_4$ pattern sets with $|P| = M = 4$ and $\epsilon(P) = 5$. On such a single-flat span, $V^{\mathrm{cell}} = V$, $B^{\mathrm{cell}} = B$, and $e(V, B^{\mathrm{cell}}) = \epsilon(P) = 5 > 4$, whereas $a_{\max}(V) = 0$ because the $4$ atoms are affine flats. Thus [[S1908]] requires $L_S(V^{\mathrm{cell}})$ rather than $L_{B^{\mathrm{cell}}}$ at $\mu = 4$.*
- *(d) General $\mu$: $e(V, B^{\mathrm{cell}}) \le s(\mu) \le \lfloor \mu \log_2 \mu \rfloor - \mu + 2$, an **$n$-free, $M$-free** bound at dimension $\dim V^{\mathrm{cell}} \le \mu N$ (compare [[S1902]]: exponent $2\mu$ at dimension $5^\mu N$).*

### 1.4 Flat cells vs. non-flat cells and the proof of S1908 for $\mu \le 4$ (Proved)

Call a realised $T \in \mathcal{I}(B)$ a **flat cell** if $\Omega_T = A_T$ (no piece $A_l$ with $l \notin T$ meets $A_T$), and a **non-flat cell** if $\Omega_T \subsetneq A_T$. Every maximal element of $\mathcal{I}(B)$ — in particular every realised $T$ with $|T| = \mu$ — is a flat cell, because any point of $A_T \cap A_l$ ($l \notin T$) would lie in $|T| + 1 > \mu$ supports. Consequently, **every non-flat cell satisfies $|T| \le \mu - 1$**. For each flat cell $T$, let
$$V_T = \mathrm{span}_K\{\tau_l \mathbf{1}_{A_T} : l \in T\} \subseteq V^{\mathrm{cell}},$$
which is a single-flat stabilizer-spanned space of dimension $\rho_T \le |T| \le \mu$.

**Theorem 1.6 (Flat vs. Non-Flat Cell Splitting — Proved, card `S2101`).** *For every finite family $B = \{\tau_l \mathbf{1}_{A_l}\}_{l=1}^M$ of unit-entry stabilizer states spanning $V$,*
$$r(V, V^{\mathrm{cell}}) \le \max\Big( \max_{T\ \text{non-flat}} \epsilon_T(V),\ \max_{T\ \text{flat}} a_{\max}(V_T) \Big) \le \max\Big( \max_{T\ \text{non-flat}} \epsilon_T,\ \max_{T\ \text{flat}} a_{\max}(V_T) \Big).$$

*Proof.* For each flat cell $T$, we have $\Omega_T = A_T$. Hence for any $t = \sum_{l=1}^M c_l s_l \in L_V$, its restriction to $A_T$ is $t \mathbf{1}_{A_T} = t \mathbf{1}_{\Omega_T} = \sum_{l \in T} c_l \tau_l \mathbf{1}_{A_T} \in V_T \cap R^{2^n} = L_{V_T}$. Since the flat cells $A_T = \Omega_T$ are pairwise disjoint and disjoint from all non-flat exact regions $\Omega_U$, the residual vector
$$t_0 = t - \sum_{T\ \text{flat}} t \mathbf{1}_{A_T} \in R^{2^n}$$
vanishes identically on $\Omega_T$ for every flat cell $T$ (where $0 \in \Lambda_T$) and equals $t$ on $\Omega_U$ for every non-flat realised $U$ (where $\varpi^{e_0} t_0|_{\Omega_U} = \varpi^{e_0} t|_{\Omega_U} \in \Lambda_U$ for $e_0 = \max_{U\ \text{non-flat}} \epsilon_U(V)$). The ($\le$) proof of Theorem 1.2 used only that $t_0 \in R^{2^n}$ vanishes outside $\bigcup_{U\ \text{realised}} \Omega_U$ and satisfies $\varpi^{e_0} t_0|_{\Omega_U} \in \Lambda_U$ for all realised $U$; hence $\varpi^{e_0} t_0 \in L_{B^{\mathrm{cell}}} \subseteq L_S(V^{\mathrm{cell}})$. Applying Proposition 1.3(3) with the family $\{V_T\}_{T\ \text{flat}}$ gives the bound. $\square$

Theorem 1.6 reduces Conjecture [[S1908]] ($r(V, V^{\mathrm{cell}}) \le 2\lceil\log_2 \mu\rceil$) to two purely local statements:
- **(L1) Single-Flat Local Law (Conjecture `S2107`):** Every single-flat stabilizer-spanned space $V_T$ of dimension $\rho \le \mu$ satisfies $a_{\max}(V_T) \le 2\lceil\log_2 \rho\rceil$ (or $\le 2\lceil\log_2 \mu\rceil$). Note that **(L1) is also necessary for `S1908`**, because a single-flat span $V$ of dimension $M$ has $\mu = M$ and $V^{\mathrm{cell}} = V$, so $r(V, V^{\mathrm{cell}}) = a_{\max}(V)$.
- **(L2) Non-Flat Exact-Region Local Law (Conjecture `S2108`):** Every non-flat realised cell $T$ (which has $\rho_T \le |T| \le \mu - 1$) satisfies $\epsilon_T(V) \le 2\lceil\log_2 \mu\rceil$.

**Corollary 1.7 (S1908 Proved for $\mu \le 4$ General and $\mu \le 6$ Real; Local Reduction at $\mu = 5, 7$ — Proved, card `S2101`).** *Let $B$ be a stabilizer basis of $V$ of multiplicity $\mu$.*
1. *($\mu \le 4$, arbitrary $\mu_4$ phases)* *Non-flat cells have $\rho_T \le |T| \le \mu - 1 \le 3$, so $\epsilon_T \le s(3) \le 3 \le 4$ by Lemma 1.4; flat cells are single-flat spans of dimension $\rho_T \le 4$, which satisfy $a_{\max}(V_T) \le 4$ by [[S0425]] (and $\le 3$ for $\rho_T \le 3$ by [[S0420]]). By Theorem 1.6, $\varpi^4 L_V \subseteq L_S(V^{\mathrm{cell}})$ at $\mu = 4$ and $\varpi^3 L_V \subseteq L_{B^{\mathrm{cell}}}$ at $\mu \le 3$. Thus [[S1908]] holds unconditionally for all $\mu \le 4$ ($r(V, V^{\mathrm{cell}}) \le 2\lceil\log_2 \mu\rceil$, i.e. $2$-adic exponent $\le \lceil\log_2 \mu\rceil$).*
2. *($\mu \le 6$, real phase ratios)* *By Corollary 1.5(b), $\varpi^{2\lceil\log_2 \mu\rceil} L_V \subseteq L_{B^{\mathrm{cell}}} \subseteq L_S(V^{\mathrm{cell}})$ for all $\mu \le 6$.*
3. *($\mu = 5$, arbitrary $\mu_4$ phases)* *Non-flat cells have $\rho_T \le |T| \le 4$, so $\epsilon_T \le s(4) = 5 < 6 = 2\lceil\log_2 5\rceil$. Thus (L2) holds automatically at $\mu = 5$, and [[S1908]] at $\mu = 5$ is **equivalent** (by necessity of (L1)) to: every single-flat $\mu_4$ span of dimension $5$ has $a_{\max} \le 6$.*
4. *($\mu = 7$, real phase ratios)* *Non-flat cells have $\rho_T \le |T| \le 6$, so $\epsilon_T \le s_{\mathbb{R}}(6) = 6 = 2\lceil\log_2 7\rceil$. Thus (L2) holds automatically at real $\mu = 7$, and [[S1908]] for real-ratio bases at $\mu = 7$ is **equivalent** to: every real single-flat span of dimension $7$ has $a_{\max} \le 6$.*

---

## 2. Cell count $N$ vs. $M$, truncated cell closures, and deep-web pruning

### 2.1 Why full cell closure is too large on packings, and how truncation fixes it

In the full cell closure $V^{\mathrm{cell}}$, the number of generators is $\sum_{T \in \mathcal{I}(B)} |T| \le \mu_{\max} N$, where $N = |\mathcal{I}(B)| \le 2^M - 1$. If the global maximum multiplicity $\mu_{\max} = \max_x |T(x)|$ is bounded by $\mu$, then $N \le \sum_{j=1}^\mu \binom{M}{j} =: \binom{M}{\le \mu} \le (M+1)^\mu$. However, Route 16 (`16-layer-multiplicity.md`, [[S1924]], [[S1925]]) established two critical facts about layer decompositions:
1. Shallow pieces ($v_\varpi(b_l) \ge 0$) can have arbitrary overlaps without contributing to 2-adic depth; only the **deep web** $W = \{l : v_\varpi(b_l) < 0\}$ matters ([[S1723]](b), [[S1922]]).
2. Even on the deep web $W$, the best known asymptotic decompositions at general $n$ (Steiner packings of $D^5_2$, $D^7_3$, $D^8_4$ cells, [[S1925]]) have $m_W(0) = M$ at the origin (so $0 \in \bigcap_{l \in W} A_l$, forcing $N(W) = 2^{|W|} - 1$!) while $m_W(x) \le 2$ outside a sparse set $H_\mu(W)$ of at most $\sum_{j < k} \binom{n}{j} = O_k(n^{k-1})$ low-weight points.

In [[S1722]] and [[S1922]], Route 06 and Route 16 truncated the *atom inclusion-exclusion* at $|T| \le \mu$, paying $(4\lfloor n/2\rfloor + 5)^\mu \approx (2n)^\mu$ states per intersection $T$ to expand quadric level sets via Dickson ladders ([[S0822]]). We now prove that **truncating the Boolean Möbius inversion of Theorem 1.2** at $|T| \le \mu$ achieves the exact same truncation off $H_\mu$ using **only $\mu$ cell states per intersection $T$ and zero ladders** (no factor of $n$ at all!).

### 2.2 The Truncated Cell-Closure Theorem (Proved)

Fix an integer cutoff $\mu \ge 0$. For a stabilizer spanning family $B = \{s_l = \tau_l \mathbf{1}_{A_l}\}_{l=1}^M$ of $V$, define:
- the **$\mu$-truncated intersection poset** $\mathcal{I}_{\le \mu}(B) = \{T \subseteq [M] : 1 \le |T| \le \mu,\ A_T \ne \emptyset\}$, of size $N_{\le \mu}(B) = |\mathcal{I}_{\le \mu}(B)| \le \sum_{j=1}^\mu \binom{M}{j} = \binom{M}{\le \mu}$ (with $\mathcal{I}_{\le 0}(B) = \emptyset$, $N_{\le 0}(B) = 0$);
- the **$\mu$-truncated cell closure**
  $$B^{\mathrm{cell}, \le \mu} = \{\tau_l \mathbf{1}_{A_T} : T \in \mathcal{I}_{\le \mu}(B),\ l \in T\}, \qquad V^{\mathrm{cell}, \le \mu} = \mathrm{span}_K(B^{\mathrm{cell}, \le \mu}),$$
  so $|B^{\mathrm{cell}, \le \mu}| = \sum_{T \in \mathcal{I}_{\le \mu}(B)} |T| \le \mu N_{\le \mu}(B) \le \mu \binom{M}{\le \mu}$;
- the **high-multiplicity exceptional locus**
  $$H_\mu(B) = \{x \in \mathbb{F}_2^n : |T(x)| > \mu\} = \bigcup_{\substack{T \subseteq [M] \\ |T| = \mu + 1}} A_T,$$
  and the set of point states $\Delta(H_\mu(B)) = \{\mathbf{1}_{\{x\}} : x \in H_\mu(B)\}$;
- the **$\mu$-truncated local exponent** (with $e_0(V, B) = 0$):
  $$e_\mu(V, B) = \max\Big( \max_{\substack{T \in \mathcal{I}_{\le \mu}(B)\ \text{realised} \\ T\ \text{non-flat}}} \epsilon_T(V),\ \max_{\substack{T \in \mathcal{I}_{\le \mu}(B) \\ T\ \text{flat}}} a_{\max}(V_T) \Big) \le \max_{T \in \mathcal{I}_{\le \mu}(B)\ \text{realised}} \epsilon_T \le \bar{e}(\mu),$$
  where by Corollary 1.7 and Lemma 1.4,
  $$\bar{e}(\mu) := \begin{cases} 0 & \mu \in \{0, 1\}, \\ 2 & \mu = 2, \\ 3 & \mu = 3, \\ 4 & \mu = 4, \\ s(\mu) \le \lfloor \mu \log_2 \mu \rfloor - \mu + 2 & \mu \ge 5, \end{cases}$$
  and if all phase ratios in $B$ are real, $\bar{e}(\mu)$ may be replaced by $\bar{e}_{\mathbb{R}}(\mu) \le 2\lceil\log_2 \mu\rceil$ for $\mu \le 6$ and $s_{\mathbb{R}}(\mu)$ for $\mu \ge 7$.

**Theorem 2.1 (Truncated Cell-Closure Theorem — Proved, card `S2102`).** *Let $B = \{\tau_l \mathbf{1}_{A_l}\}_{l=1}^M$ span $V \subseteq K^{2^n}$, let $\mu \ge 0$ be an integer, and let $V^{\mathrm{cell}, \le \mu}_+ = V^{\mathrm{cell}, \le \mu} + \mathrm{span}_K(\Delta(H_\mu(B)))$ (for $\mu = 0$, $V^{\mathrm{cell}, \le 0}_+ = \mathrm{span}_K(\Delta(\mathrm{supp}\,V))$). Then $V \subseteq V^{\mathrm{cell}, \le \mu}_+$,*
$$\dim V^{\mathrm{cell}, \le \mu}_+ \le \mu N_{\le \mu}(B) + |H_\mu(B)| \le \mu \sum_{j=1}^\mu \binom{M}{j} + |H_\mu(B)|,$$
*and for every $t \in L_V$,*
$$\varpi^{e_\mu(V, B)} t \in L_S(V^{\mathrm{cell}, \le \mu}) + L_{\Delta(H_\mu(B))} \subseteq L_S(V^{\mathrm{cell}, \le \mu}_+),$$
*so $r(V, V^{\mathrm{cell}, \le \mu}_+) \le e_\mu(V, B) \le \bar{e}(\mu)$.*

*More generally, if $H_\mu(B)$ is covered by a stabilizer-spanned subspace $E \subseteq K^{2^n}$ in the sense that every integral vector supported on $H_\mu(B)$ lies in $\varpi^{-e_E} L_S(E)$, then $r(V, V^{\mathrm{cell}, \le \mu} + E) \le \max(e_\mu(V, B), e_E) + e_E$.*

*Proof.* If $\mu = 0$, every $t \in L_V$ is supported on $H_0(B) = \bigcup_{l=1}^M A_l$ with values in $R$, so $t = \sum_{x \in H_0(B)} t(x) \mathbf{1}_{\{x\}} \in L_{\Delta(H_0(B))}$. Suppose $\mu \ge 1$ and put $e = e_\mu(V, B)$. Let $t \in L_V$. For every flat cell $T \in \mathcal{I}_{\le \mu}(B)$, we have $\Omega_T = A_T$ (so $A_T \cap H_\mu(B) = \emptyset$), and as in Theorem 1.6, $t \mathbf{1}_{A_T} \in L_{V_T}$ with $\varpi^e (t \mathbf{1}_{A_T}) \in L_S(V_T) \subseteq L_S(V^{\mathrm{cell}, \le \mu})$. Set
$$t_0 = t - \sum_{\substack{T \in \mathcal{I}_{\le \mu}(B) \\ T\ \text{flat}}} t \mathbf{1}_{A_T} \in R^{2^n}.$$
For each non-flat realised $T \in \mathcal{I}_{\le \mu}(B)$, $t_0|_{\Omega_T} = t|_{\Omega_T}$, so by definition of $e \ge \epsilon_T(V)$ there exist $f_l(T) \in R$ ($l \in T$) such that $\varpi^e t_0(x) = \sum_{l \in T} f_l(T) \tau_l(x)$ on $\Omega_T$. For all other $T \in \mathcal{I}_{\le \mu}(B)$ (either flat cells, where $t_0|_{\Omega_T} = 0$, or non-realised $T$ with $\Omega_T = \emptyset$), set $f_l(T) = 0 \in R$. For every $T \in \mathcal{I}_{\le \mu}(B)$ and $l \in T$, every $T'$ with $l \in T' \subseteq T$ satisfies $1 \le |T'| \le |T| \le \mu$ and $A_{T'} \supseteq A_T \ne \emptyset$, so $T' \in \mathcal{I}_{\le \mu}(B)$; define
$$d_{l, T} = \sum_{l \in T' \subseteq T} (-1)^{|T \setminus T'|} f_l(T') \in R, \qquad g_{\le \mu} = \sum_{T \in \mathcal{I}_{\le \mu}(B)} \sum_{l \in T} d_{l, T} \tau_l \mathbf{1}_{A_T} \in L_{B^{\mathrm{cell}, \le \mu}}.$$
Now evaluate $g_{\le \mu}(x)$ at any $x \in \mathbb{F}_2^n$:
- **If $x \notin H_\mu(B)$:** Then $|T(x)| \le \mu$. If $T(x) = \emptyset$, both $t_0(x)$ and $g_{\le \mu}(x)$ vanish. If $1 \le |T(x)| \le \mu$, then **every** subset $T \subseteq T(x)$ automatically has $|T| \le |T(x)| \le \mu$, so the truncated sum over $T \in \mathcal{I}_{\le \mu}(B)$ with $x \in A_T$ is the *complete* Boolean sum over $T \subseteq T(x)$:
  $$g_{\le \mu}(x) = \sum_{l \in T(x)} \tau_l(x) \sum_{l \in T \subseteq T(x)} d_{l, T} = \sum_{l \in T(x)} \tau_l(x) f_l(T(x)) = \varpi^e t_0(x).$$
- **If $x \in H_\mu(B)$:** Since $t_0 \in R^{2^n}$ and $g_{\le \mu} \in L_{B^{\mathrm{cell}, \le \mu}} \subseteq R^{2^n}$, the difference $h := \varpi^e t_0 - g_{\le \mu}$ lies in $R^{2^n}$ and vanishes identically outside $H_\mu(B)$.

Hence $h = \sum_{x \in H_\mu(B)} h(x) \mathbf{1}_{\{x\}} \in L_{\Delta(H_\mu(B))}$, and
$$\varpi^e t = \sum_{\substack{T \in \mathcal{I}_{\le \mu}(B) \\ T\ \text{flat}}} \varpi^e(t \mathbf{1}_{A_T}) + g_{\le \mu} + h \in L_S(V^{\mathrm{cell}, \le \mu}) + L_{\Delta(H_\mu(B))}.$$
Finally, since every $s_l \in L_V$, applying this to $t = s_l$ shows $\varpi^e s_l \in V^{\mathrm{cell}, \le \mu}_+$, so $V \subseteq V^{\mathrm{cell}, \le \mu}_+$. $\square$

### 2.3 Deep-web pruning for a single integral target (Proved)

**Corollary 2.2 (Deep-Web Truncated Cell Closure — Proved, card `S2102`).** *Let $t \in R^{2^n}$ be an integral target with a decomposition $t = \sum_{l=1}^M b_l s_l$ ($b_l \in K$, $s_l = \tau_l \mathbf{1}_{A_l}$ unit-entry stabilizer states, not necessarily independent). Let $W = \{l \in [M] : v_\varpi(b_l) < 0\}$ be the deep pieces, $V_W = \mathrm{span}_K\{s_l : l \in W\}$, $\mu \ge 0$ an integer, and $H_\mu(W) = \{x \in \mathbb{F}_2^n : \#\{l \in W : x \in A_l\} > \mu\}$. Put $e = e_\mu(V_W, W) \le \bar{e}(\mu)$. Then there is a stabilizer-spanned subspace $V' \ni t$ with*
$$\varpi^e t \in L_S(V'), \qquad \dim V' \le (M - |W|) + |H_\mu(W)| + \mu N_{\le \mu}(W) \le M + |H_\mu(W)| + \mu \sum_{j=1}^\mu \binom{|W|}{j}.$$
*Equivalently, $\chi_R(\varpi^e t) \le M + |H_\mu(W)| + \mu \sum_{j=1}^\mu \binom{|W|}{j}$ and $e^{(K)}(t) \le e \le \bar{e}(\mu)$ at $K = M + |H_\mu(W)| + \mu \binom{|W|}{\le \mu}$.*

*Proof.* The shallow sum $t_{\mathrm{sh}} = \sum_{l \notin W} b_l s_l$ has coefficients $b_l \in R$, so $t_{\mathrm{sh}} \in L_{B \setminus W}$ and $t_W := t - t_{\mathrm{sh}} = \sum_{l \in W} b_l s_l \in V_W \cap R^{2^n} = L_{V_W}$. Applying Theorem 2.1 to the family $W$ and $t_W \in L_{V_W}$ gives $\varpi^e t_W \in L_S(V_W^{\mathrm{cell}, \le \mu}) + L_{\Delta(H_\mu(W))}$. Taking $V' = \mathrm{span}_K(B \setminus W) + V_W^{\mathrm{cell}, \le \mu} + \mathrm{span}_K(\Delta(H_\mu(W)))$ gives $\varpi^e t = \varpi^e t_{\mathrm{sh}} + \varpi^e t_W \in L_S(V')$ and the stated dimension bound; [[S0821]](i) translates this to $\chi_R(\varpi^e t)$ and $e^{(K)}(t)$. $\square$

---

## 3. Closing or sharpening S1908 for $\mu \ge 5$, affine phase splitting, and tower multiplicity (S1907)

### 3.1 The gap between $2\lceil\log_2 \mu\rceil$ and the Smith ceiling for $\mu \ge 5$

Let us compare the target bound of Conjecture [[S1908]] ($2\lceil\log_2 \mu\rceil$ in $v_\varpi$, or $\lceil\log_2 \mu\rceil$ in $v_2$), the multi-flat chain depth ($\mu + 2$ in $v_\varpi$, or $\lfloor(\mu+2)/2\rfloor$ in $v_2$, from [[S0663]] when $M = \mu$), the $\mu_4$ Smith ceiling $s(\mu)$, and the real Smith ceiling $s_{\mathbb{R}}(\mu)$ across $\mu = 1, \dots, 8$:

| $\mu$ | Target $2\lceil\log_2\mu\rceil$ ($v_2$: $\lceil\log_2\mu\rceil$) | Chain $\mu+2$ ($v_2$: $\lfloor\frac{\mu+2}{2}\rfloor$) | General ceiling $s(\mu)$ | Non-flat $\mu_4$: $s(\mu-1)$ | Real ceiling $s_{\mathbb{R}}(\mu)$ | Non-flat real: $s_{\mathbb{R}}(\mu-1)$ | Status of `S1908` at $\mu$ |
|---|---|---|---|---|---|---|---|
| 1 | 0 (0) | — | 0 | — | 0 | — | **Proved** ($L_B$) |
| 2 | 2 (1) | 4 (2) | 2 | 0 | 2 | 0 | **Proved** ($L_B$, [[S1920]]) |
| 3 | 4 (2) | 5 (2) | $\le 3$ | 2 | 2 | 2 | **Proved** ($L_{B^{\mathrm{cell}}}$, Cor 1.5) |
| 4 | 4 (2) | 6 (3) | 5 | $\le 3$ | 4 | 2 | **Proved** ($L_S(V^{\mathrm{cell}})$, Cor 1.7) |
| 5 | 6 (3) | 7 (3) | $\le 8$ | 5 | 4 | 4 | **Real: Proved** ($L_{B^{\mathrm{cell}}}$); **$\mu_4$:** non-flat $\le 5 \le 6$ proved, reduces to (L1) at $M=5$ |
| 6 | 6 (3) | 8 (4) | $\le 11$ | $\le 8$ | 6 | 4 | **Real: Proved** ($L_{B^{\mathrm{cell}}}$); **$\mu_4$:** open on $M=6$ flat & $|T|=5$ non-flat |
| 7 | 6 (3) | 9 (4) | $\le 14$ | $\le 11$ | $\le 8$ | 6 | **Real:** non-flat $\le 6$ proved, reduces to (L1) at real $M=7$ |
| 8 | 6 (3) | 10 (5) | $\le 18$ | $\le 14$ | $\le 12$ | $\le 8$ | Open (real $M=8$ flat & $|T|=7$ non-flat) |

**Analysis of the gap for $\mu \ge 5$:**
1. **Why the real case is much shallower than the $\mu_4$ case:** In Lemma 1.4, each nontrivialinvariant factor $d_2, \dots, d_{\rho-1}$ of a real ($\pm 1$) matrix has $v_\varpi(d_j) \ge 2$ (since every $2 \times 2$ minor is divisible by $2 \sim \varpi^2$), whereas for a $\mu_4$-matrix it only has $v_\varpi(d_j) \ge 1$ (since $2 \times 2$ minors need only be divisible by $\varpi = 1+i$). This saves $\rho - 2$ powers of $\varpi$ in the Smith ceiling $s_{\mathbb{R}}(\rho)$ compared to $s(\rho)$, which is enough to prove `S1908` for real phase ratios all the way up to $\mu = 6$ on $L_{B^{\mathrm{cell}}}$ and for non-flat cells at $\mu = 7$.
2. **Where the $\mu_4$ gap sits:** A Clifford phase $\tau_l = \kappa_l i^{\lambda_l} (-1)^{q_l}$ fails to have real ratios only because of its **affine imaginary exponent** $\lambda_l : A_l \to \{0, 1\}$. We now show that splitting each flat $A_l$ along the affine hyperplane $\lambda_l \in \{0, 1\}$ eliminates the $\mu_4$-vs-real gap completely at **$n$-free** dimension cost $\le 2^\mu$, without increasing the multiplicity $\mu$!

### 3.2 Affine phase splitting: reducing general-phase cell closure to real phases (Proved)

Given $B = \{s_l = \tau_l \mathbf{1}_{A_l}\}_{l=1}^M$ with $\tau_l = \kappa_l i^{\lambda_l} (-1)^{q_l}$ ($\kappa_l \in \mu_4$, $\lambda_l : A_l \to \{0, 1\}$ affine over $\mathbb{F}_2$, $q_l : A_l \to \mathbb{F}_2$ quadratic), for each $l \in [M]$ and $a \in \{0, 1\}$ let
$$A_{l, a} = \{x \in A_l : \lambda_l(x) = a\}.$$
Since $\lambda_l$ is affine on $A_l$, each $A_{l, a}$ is an affine flat (or empty), and $A_l = A_{l, 0} \sqcup A_{l, 1}$ is a **disjoint partition** of $A_l$. Define the **affine-split real family**
$$B^{\mathrm{re}} = \big\{ s_{l, a} := (-1)^{q_l} \mathbf{1}_{A_{l, a}} :\ l \in [M],\ a \in \{0, 1\},\ A_{l, a} \ne \emptyset \big\}, \qquad V^{\mathrm{re}} = \mathrm{span}_K(B^{\mathrm{re}}),$$
and define the **affine-refined cell closure** $V^{\mathrm{aff-cell}} := (V^{\mathrm{re}})^{\mathrm{cell}} = \mathrm{span}_K((B^{\mathrm{re}})^{\mathrm{cell}})$.

**Theorem 3.1 (Affine-Split Real-Phase Cell Closure — Proved, card `S2103`).** *Let $B = \{\tau_l \mathbf{1}_{A_l}\}_{l=1}^M$ have multiplicity $\mu = \mu_B$ and $N = |\mathcal{I}(B)|$. Then:*
1. *(Multiplicity preservation and inclusion)* *$|B^{\mathrm{re}}| \le 2M$, every state in $B^{\mathrm{re}}$ is real ($\pm 1$-valued on its support), $L_B \subseteq L_{B^{\mathrm{re}}}$, $V \subseteq V^{\mathrm{re}} \subseteq V^{\mathrm{aff-cell}}$, $L_V \subseteq L_{V^{\mathrm{re}}}$, and at every point $x \in \mathbb{F}_2^n$ the pointwise multiplicity of $B^{\mathrm{re}}$ equals that of $B$:*
   $$\#\{s \in B^{\mathrm{re}} : x \in \mathrm{supp}\,s\} = |T(x)| \le \mu.$$
2. *(Dimension and real Smith bound)* *The nonempty intersections of supports of $B^{\mathrm{re}}$ are the affine-refined cells*
   $$F_{T, a} = \bigcap_{l \in T} A_{l, a_l} = A_T \cap \bigcap_{l \in T} \{\lambda_l = a_l\} \qquad (T \in \mathcal{I}(B),\ a \in \{0, 1\}^T),$$
   *so $N^{\mathrm{re}} := |\mathcal{I}(B^{\mathrm{re}})| \le \sum_{T \in \mathcal{I}(B)} 2^{|T|} \le 2^\mu N$, $\dim V^{\mathrm{aff-cell}} \le \sum_{T \in \mathcal{I}(B)} |T| 2^{|T|} \le \mu 2^\mu N \le \mu (2M+1)^\mu$ (**independent of $n$**), and*
   $$r(V, V^{\mathrm{aff-cell}}) \le e(V, (B^{\mathrm{re}})^{\mathrm{cell}}) \le \max_{F_{T,a}\ \mathrm{realised}} \epsilon_{F_{T,a}}^{\mathbb{R}} \le s_{\mathbb{R}}(\mu),$$
   $$r(V, V^{\mathrm{aff-cell}}) \le \max\Big( \max_{\substack{F_{T,a}\ \mathrm{non-flat} \\ |T| \le \mu - 1}} \epsilon_{F_{T,a}}^{\mathbb{R}},\ \max_{\substack{F_{T,a}\ \mathrm{flat} \\ |T| \le \mu}} a_{\max}(V_{F_{T,a}}^{\mathbb{R}}) \Big).$$
3. *(Unconditional log law up to $\mu = 6$ for general $\mu_4$ phases)* *For every stabilizer basis $B$ of multiplicity $\mu \le 6$ (with arbitrary $\mu_4$ phases), $r(V, V^{\mathrm{aff-cell}}) \le e(V, (B^{\mathrm{re}})^{\mathrm{cell}}) \le 2\lceil\log_2 \mu\rceil$ (specifically $\le 0, 2, 2, 4, 4, 6$ for $\mu = 1, 2, 3, 4, 5, 6$). In particular, for all $\mu \le 5$, $r(V, V^{\mathrm{aff-cell}}) \le 2\lfloor\log_2 \mu\rfloor \le 2\log_2 \mu$.*
4. *(Sharp constant $C_0 = 2$ on tensor products for $\mu_0 \le 5$)* *Let $V = V_1 \otimes \dots \otimes V_j$ on disjoint qubit blocks where each $V_i$ has a stabilizer basis $B_i$ of multiplicity $\mu_i \le \mu_0$, and put $M = \dim V = \prod_i M_i$, $\mu_B = \prod_i \mu_i$. If $\mu_0 \le 5$, then $V' = \bigotimes_{i=1}^j V_i^{\mathrm{aff-cell}}$ (or $\bigotimes_{i=1}^j V_i^{\mathrm{cell}}$ when $\mu_0 \le 4$ and no $\mu_i = 3$) satisfies*
   $$\varpi^e L_V \subseteq L_S(V'), \qquad e \le 2\log_2 \mu_B, \qquad \dim V' \le M^{4\mu_0},$$
   *improving the constant $c(\mu_0) = 2\mu_0/\log_2\mu_0$ of [[S1903]] to the optimal tower constant $C_0 = 2$ for all $\mu_0 \le 5$ (and to $6/\log_2 6 \approx 2.32$ at $\mu_0 = 6$).*

*Proof.* (1) Since $A_l = A_{l, 0} \sqcup A_{l, 1}$ is a disjoint union, on $A_{l, a}$ we have $\lambda_l(x) = a$, so $s_l = \kappa_l s_{l, 0} + (\kappa_l i) s_{l, 1}$ with $\kappa_l, \kappa_l i \in \mu_4 \subseteq R^\times$. Thus $L_B \subseteq L_{B^{\mathrm{re}}}$, $V \subseteq V^{\mathrm{re}}$, and $L_V = V \cap R^{2^n} \subseteq V^{\mathrm{re}} \cap R^{2^n} = L_{V^{\mathrm{re}}}$. For each $x \in \mathbb{F}_2^n$ and $l \in [M]$, $x$ lies in $A_{l, a}$ iff $x \in A_l$ and $a = \lambda_l(x)$, so the active set of $B^{\mathrm{re}}$ at $x$ is $\{(l, \lambda_l(x)) : l \in T(x)\}$, of size $|T(x)| \le \mu$.

(2) Because $A_{l, 0} \cap A_{l, 1} = \emptyset$, a subset of $B^{\mathrm{re}}$ has nonempty intersection only if it selects at most one $a_l \in \{0, 1\}$ for each $l \in T$ for some $T \in \mathcal{I}(B)$; its intersection is then $F_{T, a}$. For fixed $T$, there are at most $2^{|T|}$ choices of $a \in \{0, 1\}^T$. Applying Theorem 1.2, Lemma 1.4 (real case), and Theorem 1.6 to $B^{\mathrm{re}}$ (using $L_V \subseteq L_{V^{\mathrm{re}}}$) gives the bounds.

(3) Immediate from (2) and the values $s_{\mathbb{R}}(1)=0$, $s_{\mathbb{R}}(2)=s_{\mathbb{R}}(3)=2$, $s_{\mathbb{R}}(4)=s_{\mathbb{R}}(5)=4$, $s_{\mathbb{R}}(6)=6$ of Lemma 1.4.

(4) For each factor $V_i$: if $\mu_i = 1$, take $V'_i = V_i$ ($e_i = 0$, $\dim = M_i$); if $\mu_i = 2$, take $V'_i = V_i$ ($e_i = 2 = 2\log_2 2$, $\dim = M_i$ by [[S1920]]); if $3 \le \mu_i \le 5$, take $V'_i = V_i^{\mathrm{aff-cell}}$, which has $e_i \le s_{\mathbb{R}}(\mu_i) \le 2\lfloor\log_2 \mu_i\rfloor \le 2\log_2 \mu_i$ and $\dim V'_i \le \mu_i 2^{\mu_i} \binom{M_i}{\le \mu_i} \le \mu_i (2M_i + 1)^{\mu_i} \le M_i^{4\mu_0}$ (since $M_i \ge \mu_i \ge 3$ and $3^{1/3} \cdot 7 < 3^3 < 3^4$). By [[S1901]], $r(\otimes V_i, \otimes V'_i) \le \sum_i e_i \le 2 \sum_i \log_2 \mu_i = 2\log_2 \mu_B$ and $\dim \otimes V'_i \le M^{4\mu_0}$. $\square$

**Proposition 3.2 (Comparison with `S1720` Ladder Phase Stripping — Proved, card `S2103`).** *Let $B = \{\tau_l \mathbf{1}_{A_l}\}_{l=1}^M$ span $V$ on $n$ qubits with multiplicity $\mu$.*
1. *(Ladder phase stripping `S1720` vs. affine splitting)* *Applying [[S1720]](i) directly to a cell combination $h = \sum_{l \in T} u_l \tau_l \mathbf{1}_{A_T} \in \varpi R^{2^n}$ ($u_l \in \mu_4$) strips the entire phase $u_l \tau_l \mapsto 1$ at additive cost $3(\lfloor\dim A_T/2\rfloor + 1)|T| \le 3(\lfloor n/2\rfloor + 1)\mu$ ladder states per division by $\varpi$, reducing one $\varpi$-level of division to real halving of the flat count $|T| \mathbf{1}_{A_T}$ (which is immediate on a single flat $A_T$ when $|T|$ is even, since $\frac{1}{2}|T|\mathbf{1}_{A_T} \in R \mathbf{1}_{A_T}$). However, iterating ladder stripping across multiple valuation levels on $\Omega_T$ re-introduces the factor $O(n)$ per level (or $(4\lfloor n/2\rfloor + 5)^\mu$ in full atom closure [[S1722]]).*
2. *(Why affine splitting is strictly superior for cell closure)* *In contrast, Theorem 3.1 strips only the **affine imaginary part** $i^{\lambda_l}$ by partitioning $A_l = A_{l,0} \sqcup A_{l,1}$ into flats, keeping the quadratic real phase $(-1)^{q_l}$ intact. This costs a factor of at most $2^\mu$ (no dependence on $n$!) and already drops the local Smith exponent from $s(\mu)$ to $s_{\mathbb{R}}(\mu) \le 2\lceil\log_2\mu\rceil$ for all $\mu \le 6$. Moreover, on the $48$ single-flat $\mu_4$ pattern sets at $M = 4$ with $\epsilon(P) = 5$ ([[S0425]]), the reduction $P \bmod 2$ is injective on $P$, so the $4$ atoms on $A_T$ are precisely the $4$ affine-refined cells $F_{T, a}$; thus $e(V_T, (B_T^{\mathrm{re}})^{\mathrm{cell}}) = 0$ even without passing to $L_S$.*

### 3.3 Consequence of $n$-free cell closure for tower multiplicity (S1907)

Recall Question [[S1907]]: for the quadric tower vector $t_{m, r} = \bigotimes_{j=1}^m \mathbf{1}_{\{q_j = 1\}}$ on $n = 2rm$ qubits (where each $q_j$ has half-rank $r \ge 2$ on $\mathbb{F}_2^{2r}$), what is the least multiplicity $\mu_*(t_{m,r}, K)$ over families $B$ of at most $K$ stabilizer states with $t_{m,r} \in \mathrm{span}_K(B)$?

In Route 15 (`15-multiplicity-form.md` Section 4, [[S1907]] Description), applying [[S1723]](b) ($\chi_R(t_{m,r}) \le K + ((2n+5)(K+1))^\mu$) carried the factor $2n+5 = 4rm + 5$, which grows with the block half-rank $r$. Because our cell closures ($V^{\mathrm{cell}}$, $V^{\mathrm{aff-cell}}$, and their truncated forms) are **completely independent of $n$ and $r$**, they decouple the family size $K$ from the block half-rank $r$:

**Proposition 3.3 ($n$-Free Cell-Closure Lower Bound on Tower Multiplicity under S1906 — Proved Implication, card `S2110`).** *Assume Conjecture [[S1906]] (graded multiplicativity with constant $c > 0$). Let $t_{m, r} = \bigotimes_{j=1}^m \mathbf{1}_{\{q_j = 1\}}$ on $n = 2rm$ qubits ($r \ge 2$), and suppose $B$ is any family of $|B| \le K$ stabilizer states of multiplicity $\mu$ (or deep multiplicity $\le \mu$ in a representation of $t_{m,r}$ with $|H_\mu(W)| \le K_0$) such that $t_{m, r} \in V = \mathrm{span}_K(B)$. Then for $e = \min(2\mu, s_{\mathbb{R}}(\mu), \bar{e}(\mu))$:*
1. *If $e \le 2m$, then*
   $$(cr)^{m - \lfloor e/2 \rfloor} \le \chi_R(\varpi^e t_{m, r}) \le K + K_0 + \mu 2^\mu \sum_{j=1}^\mu \binom{K}{j} \le K_0 + (\mu + 1)(2K + 2)^\mu,$$
   *where the right-hand side is **independent of $r$ and $n$**.*
2. *In particular, for any fixed $m \ge 1$, $K \ge 1$, and $K_0 = 0$, as the block half-rank $r \to \infty$ (while the tower span itself always has dimension $2^m$ independent of $r$), every family $B$ of size $\le K$ with $t_{m, r} \in \mathrm{span}_K(B)$ must satisfy $\lfloor e/2 \rfloor \ge m$, i.e. $\min(2\mu, s_{\mathbb{R}}(\mu), \bar{e}(\mu)) \ge 2m$. Consequently:*
   - *unconditionally under [[S1906]], $\mu_*(t_{m, r}, K) \ge m$ for all sufficiently large $r$ ( specifically $\mu \ge 4$ for $m = 2$, $\mu \ge 6$ for $m = 3$, $\mu \ge 7$ for $m = 4$, since $s_{\mathbb{R}}(3) = 2 < 4$, $s_{\mathbb{R}}(5) = 4 < 6$, $s_{\mathbb{R}}(6) = 6 < 8$);*
   - *if in addition [[S1908]] holds (or holds on $B^{\mathrm{re}}$), then $\lceil\log_2 \mu\rceil \ge m$, forcing **$\mu_*(t_{m, r}, K) \ge 2^{m-1} + 1$** for all $r > c^{-1}(K_0 + \mu 2^\mu (K+1)^\mu)^{1}$, regardless of how large the polynomial bound $K = 2^{am}$ is!*

*Proof.* (1) Since $t_{m,r}$ is $0/1$-valued, $t_{m,r} \in L_V$. Applying Corollary 2.2 (with $B^{\mathrm{re}}$ from Theorem 3.1, or Proposition 2.2 of Route 15 [[S1902]] for $e = 2\mu$) gives $\chi_R(\varpi^e t_{m,r}) \le K + K_0 + \mu 2^\mu \binom{K}{\le \mu} \le K_0 + (\mu+1)(2K+2)^\mu$, while [[S1906]] gives $\chi_R(\varpi^e t_{m,r}) \ge (cr)^{m - \lfloor e/2 \rfloor}$. (2) If $\lfloor e/2 \rfloor \le m - 1$, then $(cr)^{m - \lfloor e/2 \rfloor} \ge cr \to \infty$ as $r \to \infty$, contradicting the $r$-independent upper bound $K_0 + (\mu+1)(2K+2)^\mu$. Thus $\lfloor e/2 \rfloor \ge m$, so $e \ge 2m$. Since $s_{\mathbb{R}}(3)=2$, $s_{\mathbb{R}}(5)=4$, $s_{\mathbb{R}}(6)=6$, this forces $\mu \ge 4, 6, 7$ at $m = 2, 3, 4$, and $2\mu \ge 2m \implies \mu \ge m$ for all $m$. Under [[S1908]], $e \le 2\lceil\log_2 \mu\rceil$ at $r$-independent dimension $\le \mu(K+1)^\mu$, so $r > c^{-1} \mu(K+1)^\mu$ forces $\lceil\log_2\mu\rceil \ge m$, i.e. $\mu \ge 2^{m-1} + 1$. $\square$

---

## 4. Pipeline to S1726, S1926, and the goal S0023

### 4.1 Removing the $n^\mu$ factor from layer multiplicity bounds: $k > 2\mu$ instead of $k > 3\mu$ (Proved)

In Route 06 ([[S1724]]) and Route 16 ([[S1922]], [[S1926]], [[S1927]]), the layer multiplicity inequality was proved by reducing the exponent all the way to $0$ via [[S1722]], which paid the ladder factor $(4\lfloor n/2\rfloor + 5)^\mu \approx (2n)^\mu$ in dimension and then applied the depth-$0$ shadow bound [[S0060]]. That $(2n)^\mu$ factor consumed $\mu$ powers of $n$ from the layer bound $\Omega((n/\log n)^k)$, forcing $k > 3\mu_0$ in [[S1926]]/[[S1927]].

By instead stopping at the **$n$-free $\mu$-truncated cell closure** (Corollary 2.2) at depth $e = \bar{e}(\mu)$ and applying the general-$k$ layer depth inequality [[S0620]] (in the inverted form of [[S1620]]) directly at depth $\bar{e}(\mu)$, the $(2n)^\mu$ factor disappears completely—absorbed into an additive constant $\frac{\bar{e}(\mu)+5}{2}$ inside the $\log_2 n$ denominator!

**Theorem 4.1 (Cell-Closure Layer Multiplicity Inequality — Proved, card `S2104`).** *Let $n \ge k \ge 2$, $N = \binom{n}{k}$, $a_N = \lceil\log_2 N\rceil$, and let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M b_l s_l$ be any decomposition on $n$ qubits ($b_l \in K$, $s_l = \tau_l \mathbf{1}_{A_l}$ unit-entry stabilizer states, not necessarily independent). Let $W = \{l \in [M] : v_\varpi(b_l) < 0\}$ be the deep pieces, let $\mu \ge 0$ be an integer, and let $H_\mu = H_\mu(W) = \{x \in \mathbb{F}_2^n : \#\{l \in W : x \in A_l\} > \mu\}$. Then with $\bar{e}(\mu)$ as in Section 2.2 ($\bar{e}(0)=\bar{e}(1)=0$, $\bar{e}(2)=2$, $\bar{e}(3)=3$, $\bar{e}(4)=4$, $\bar{e}(\mu) = s(\mu)$ for $\mu \ge 5$):*
$$\left(\frac{n - k + 1}{k\big(\log_2 n + \frac{\bar{e}(\mu)+5}{2}\big)}\right)^k \le \frac{\binom{n}{k}}{D_k\big(a_N - 1 + \lceil\frac{k}{2}(\bar{e}(\mu)+3)\rceil\big)} \le M + |H_\mu| + \mu N_{\le \mu}(W) \le M + |H_\mu| + \mu \sum_{j=1}^\mu \binom{M}{j}.$$
*If all pieces in $W$ have real phase ratios, $\bar{e}(\mu)$ may be replaced by $s_{\mathbb{R}}(\mu)$ ($\le 2\lceil\log_2\mu\rceil$ for $\mu \le 6$).*

*Proof.* By Corollary 2.2, there is a stabilizer-spanned subspace $V' \subseteq K^{2^n}$ containing $\mathbf{1}_{\Lambda_k}$ with $\dim V' \le M + |H_\mu| + \mu N_{\le \mu}(W) \le M + |H_\mu| + \mu \sum_{j=1}^\mu \binom{M}{j}$ and $\varpi^e \mathbf{1}_{\Lambda_k} \in L_S(V')$, so $e^{\min}(V', \mathbf{1}_{\Lambda_k}) \le e \le \bar{e}(\mu)$. Applying [[S0620]] to $V'$ (with $D_k$ nondecreasing) gives the second inequality, and the first inequality is the refereed arithmetic of [[S1620]] at depth $\bar{e}(\mu)$. $\square$

*(Remark on point-state coverage:* If one invokes [[S0052]]'s low-piece coverage bound $\binom{n}{k} \le \sum_{l \in L} D_k(d_l)$ directly rather than the black-box span inequality [[S0620]], each point state $\mathbf{1}_{\{x\}}$ ($x \in H_\mu$) has dimension $d_x = 0$ with $D_k(0) = 1$ and covers $\{x\} \cap \Lambda_k$, giving the even sharper bound $\binom{n}{k} \le |H_\mu \cap \Lambda_k| + (M + \mu N_{\le \mu}(W)) D_k(T_{\bar{e}(\mu)})$. We use the black-box display above in our cards so that the proof is an immediate 2-line application of [[S0620]] and [[S1620]].)

**Corollary 4.2 (Cheap Layer Decompositions Have Deep Multiplicity $\ge \frac{k}{2+\epsilon} - o(1)$ on Many Points — Proved, card `S2104`).** *Fix $k \ge 3$ and $0 < \epsilon < k - 2$. In Theorem 4.1, if $M \le n^{2+\epsilon}$ and $|H_\mu| \le \frac{1}{2}\big(\frac{n-k+1}{k(\log_2 n + (\bar{e}(\mu)+5)/2)}\big)^k$, then*
$$\mu \ge \frac{k}{2 + \epsilon} - o(1) \qquad (n \to \infty).$$
*In particular, at the classical layer $k = 5$ ([[S0045]]), for every $0 < \epsilon < 1/2$ and all large $n$, every decomposition of $\mathbf{1}_{\Lambda_5}$ into $M \le n^{2+\epsilon}$ stabilizer states (independent or not) has at least $\frac{1}{2}\big(\frac{n-4}{5(\log_2 n + 7/2)}\big)^5 = \Omega((n/\log n)^5)$ points lying in at least $3$ deep pieces.*

*Proof.* Put $L = \big(\frac{n-k+1}{k(\log_2 n + (\bar{e}(\mu)+5)/2)}\big)^k$. Since $\epsilon < k - 2$, for large $n$ we have $M \le n^{2+\epsilon} < L/2$, so $\mu = 0$ is impossible by Theorem 4.1. For $\mu \ge 1$, $\sum_{j=1}^\mu \binom{M}{j} \le (M+1)^\mu - 1$, so $M + \mu \sum_{j=1}^\mu \binom{M}{j} \le (\mu + 1)(M + 1)^\mu$. Subtracting $|H_\mu| \le L/2$ in Theorem 4.1 gives
$$\frac{1}{2} L \le (\mu + 1)(M + 1)^\mu.$$
For any fixed integer $\mu \ge 1$, taking logarithms gives $k \log_2 n - O_{k, \mu}(\log\log n) \le \mu (2 + \epsilon)\log_2 n + O_\mu(1)$, hence $\mu \ge \frac{k}{2+\epsilon} - o(1)$. At $k = 5$ and $\mu = 2$ ($\bar{e}(2) = 2$, so $\frac{\bar{e}(2)+5}{2} = \frac{7}{2}$), any $0 < \epsilon < 1/2$ has $\frac{5}{2+\epsilon} > 2$, so $|H_2| > \frac{1}{2}\big(\frac{n-4}{5(\log_2 n + 7/2)}\big)^5$ for all large $n$. $\square$

### 4.2 Sharpened bounded deep multiplicity conjecture ($k > 2\mu_0$) and reduction to the goal (Proved)

Theorem 4.1 lowers the layer threshold of Route 16's Conjecture [[S1926]] from $k > 3\mu_0$ ($k \ge 7$ at $\mu_0 = 2$, $k \ge 10$ at $\mu_0 = 3$, $k \ge 13$ at $\mu_0 = 4$) to **$k > 2\mu_0$** ($k \ge 5$ at $\mu_0 = 2$, $k \ge 7$ at $\mu_0 = 3$, $k \ge 9$ at $\mu_0 = 4$):

**Conjecture 4.3 (Bounded Deep Multiplicity off a Sparse Set at $k > 2\mu_0$ — Conjecture, card `S2105`).** *There are integers $\mu_0 \ge 1$ and $k \ge 2\mu_0 + 1$ ($k \ge 3$) such that for all large $n$ the layer indicator $\mathbf{1}_{\Lambda_k}$ on $n$ qubits has a rank-attaining decomposition $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M b_l \tau_l \mathbf{1}_{A_l}$ ($M = \chi(D^n_k)$, $b_l \in \mathbb{Q}(i)$) in which all but at most $\frac{1}{2}\big(\frac{n-k+1}{k(\log_2 n + (\bar{e}(\mu_0)+5)/2)}\big)^k$ points $x \in \mathbb{F}_2^n$ satisfy $\#\{l : x \in A_l,\ v_\varpi(b_l) < 0\} \le \mu_0$.*

**Theorem 4.4 (Conjecture 4.3 Implies S0622 and the Goal S0023 — Proved Reduction, card `S2106`).** *If Conjecture 4.3 (`S2105`) holds with $\mu_0 \ge 1$ and $k \ge \max(3, 2\mu_0 + 1)$, then for all large $n$*
$$\chi(D^n_k) \ge \left( \frac{1}{2(\mu_0 + 1)} \left(\frac{n - k + 1}{k\big(\log_2 n + \frac{\bar{e}(\mu_0)+5}{2}\big)}\right)^k \right)^{1/\mu_0} - 1 \ge n^{2 + \frac{1}{3\mu_0}},$$
*so [[S0622]] holds with $\epsilon = \frac{1}{3\mu_0}$ and [[S0023]] follows via [[S0623]].*

*Proof.* Put $L = \big(\frac{n-k+1}{k(\log_2 n + (\bar{e}(\mu_0)+5)/2)}\big)^k$ and apply Theorem 4.1 (`S2104`) to the decomposition of Conjecture 4.3 with $M = \chi(D^n_k)$, $\mu = \mu_0 \ge 1$, and $|H_{\mu_0}| \le L/2$:
$$\frac{1}{2} L \le M + \mu_0 \sum_{j=1}^{\mu_0} \binom{M}{j} \le (\mu_0 + 1)(M + 1)^{\mu_0}.$$
Solving for $M$ gives the first inequality. Since $k \ge 2\mu_0 + 1$, we have $\frac{k}{\mu_0} \ge 2 + \frac{1}{\mu_0} > 2 + \frac{1}{3\mu_0}$, and for all sufficiently large $n$ the margin $\frac{2}{3\mu_0}$ absorbs the polylogarithmic and constant factors $(2(\mu_0+1))^{-1/\mu_0} (k(\log_2 n + O(1)))^{-k/\mu_0}$ and the $-1$. Since $k \ge 3$, [[S0622]] holds with $\epsilon = \frac{1}{3\mu_0}$, and [[S0623]] implies [[S0023]]. $\square$

### 4.3 End-to-end pipeline via (L1), (L2), S1726, and the division lemma (Proved)

Finally, we combine the local laws `(L1)` (`S2107`) and `(L2)` (`S2108`), the truncated cell closure (`S2102`), the multiplicity form `S1726`, and the division lemma `S0986`/`S1720` into a unified theorem showing every route from cell closure to the goal `S0023`.

**Theorem 4.5 (End-to-End Cell-Closure Pipeline — Proved, cards `S2109`, `S2110`).**
1. *(Local-to-Global Reduction for `S1908`, card `S2109`)* *If Conjecture `S2107` (single-flat log law `(L1)`: $a_{\max}(V_T) \le 2\lceil\log_2 \rho_T\rceil$) and Conjecture `S2108` (non-flat exact-region bound `(L2)`: $\epsilon_T(V) \le 2\lceil\log_2 \mu\rceil$) hold, then Conjecture [[S1908]] holds for all $\mu \ge 1$. Conversely, [[S1908]] implies `S2107`.*
2. *(Polynomial Truncated Cell Count + `S1908` $\implies$ `S0622` and `S0023`, card `S2110`)* *Assume [[S1908]] (or `S2107` + `S2108`). Suppose there are constants $C \ge 1$ and $k \ge 3$ such that for all large $n$, some rank-attaining decomposition $B$ of $\mathbf{1}_{\Lambda_k}$ ($M = \chi(D^n_k)$, deep web $W$) admits a cutoff $\mu \in [1, M]$ (which may grow with $n$ and $M$, up to $\mu = M$) satisfying*
   $$\mu N_{\le \mu}(W) + |H_\mu(W)| \le (n M)^C \qquad (\text{resp. } \le M^C).$$
   *If $k > 3C$ (resp. $k > 2C$), then $\chi(D^n_k) \ge n^{2+\epsilon}$ for all $0 < \epsilon < \frac{k}{C} - 3$ (resp. $0 < \epsilon < \frac{k}{C} - 2$) and large $n$, establishing [[S0622]] and [[S0023]].*
3. *(Combining Cell Closure with the Division Lemma `S0986`/`S1720`, card `S2110`)* *Assume the linear division lemma $\mathrm{DL}(P)$ of [[S0986]] (equivalently by [[S1720]], the real halving lemma $\mathrm{HL}(P_0)$ with $P(n) = P_0(n) + 3\lfloor n/2\rfloor + 4$). Then for any stabilizer basis $B$ of $V$ with multiplicity $\mu$ and cell-closure exponent $e = r(V, V^{\mathrm{cell}})$ (where $e \le 2\lceil\log_2\mu\rceil$ for $\mu \le 4$ general, $\mu \le 6$ real, or under [[S1908]]), and any $0 \le j \le e$, every $t \in L_V$ satisfies*
   $$\chi_R(\varpi^{e - j} t) \le P(n)^j \dim V^{\mathrm{cell}} \le P(n)^j \mu N, \qquad e^{(P(n)^j \mu N)}(t) \le e - j.$$
   *In particular, at $j = e \le 2\lceil\log_2 \mu\rceil$, cell closure followed by $\mathrm{DL}(P)$ achieves **relaxed exponent $0$** at dimension $\le P(n)^{2\lceil\log_2\mu\rceil} \mu N$, replacing the exponential $\varpi$-tower $P(n)^{a_{\max}(V)} = P(n)^{\Theta(M)}$ on sign chains ([[S0663]], [[S0986]]) by the polynomial in $\mu$ factor $P(n)^{2\lceil\log_2\mu\rceil}$.*

*Proof.* (1) Immediate from Theorem 1.6 (`S2101`): for any basis $B$ of multiplicity $\mu$, every flat cell $T$ has $\rho_T \le |T| \le \mu$ so $a_{\max}(V_T) \le 2\lceil\log_2 \rho_T\rceil \le 2\lceil\log_2 \mu\rceil$ by `S2107`, and every non-flat realised cell $T$ has $\epsilon_T(V) \le 2\lceil\log_2 \mu\rceil$ by `S2108`. Necessity of `S2107` follows by taking $B$ on a single flat $A$, where $\mu = M$ and $V^{\mathrm{cell}} = V$.

(2) Under [[S1908]], $e_\mu(V_W, W) \le 2\lceil\log_2 \mu\rceil \le 2\lceil\log_2 M\rceil \le 2k\log_2 n + 2$ (since $M = \chi(D^n_k) \le \binom{n}{k} \le n^k$). By Corollary 2.2 (`S2102`), there is a stabilizer-spanned $V' \ni \mathbf{1}_{\Lambda_k}$ with $\dim V' \le M + \mu N_{\le \mu}(W) + |H_\mu(W)| \le 2(nM)^C$ (resp. $\le 2M^C$) and $e^{\min}(V', \mathbf{1}_{\Lambda_k}) \le 2k\log_2 n + 2$. By [[S0620]] (`S1620`),
$$\dim V' \ge \left(\frac{n - k + 1}{k\big(\log_2 n + \frac{2k\log_2 n + 7}{2}\big)}\right)^k \ge c_k \left(\frac{n}{\log_2 n}\right)^k.$$
Hence $2(nM)^C \ge c_k (n/\log_2 n)^k$ gives $M \ge c'_{k,C} n^{k/C - 1} (\log_2 n)^{-k/C}$ (resp. $2M^C \ge c_k (n/\log_2 n)^k$ gives $M \ge c'_{k,C} n^{k/C} (\log_2 n)^{-k/C}$), which exceeds $n^{2+\epsilon}$ for large $n$ when $k > 3C$ (resp. $k > 2C$). Then [[S0623]] gives [[S0023]].

(3) For any $t \in L_V$, $\varpi^e t \in L_S(V^{\mathrm{cell}})$ implies $e^{\min}(V^{\mathrm{cell}}, t) \le e$. Applying [[S0986]](ii) to the space $V^{\mathrm{cell}}$ (of dimension $\le \mu N$) yields $\chi_R(\varpi^{e-j} t) \le P(n)^j \dim V^{\mathrm{cell}} \le P(n)^j \mu N$. $\square$

---

## 5. Proposed cards (`attacks/round30-structure/cards-22/`)

| Card ID | Kind | Status | Title / Content |
|---|---|---|---|
| `S2100` | theorem | `proved` | Cell decoupling via Boolean Möbius inversion: $e(V, B^{\mathrm{cell}}) = \max_{T\ \mathrm{realised}} \epsilon_T(V) \le \max_T \epsilon_T \le s(\mu)$; proves `S1908` for $\mu \le 3$ general and $\mu \le 6$ real in $L_{B^{\mathrm{cell}}}$, and `S1909`(a) for all $L$ |
| `S2101` | theorem | `proved` | Relative enlargement composition and flat vs. non-flat cell splitting: $r(V, V^{\mathrm{cell}}) \le \max(\max_{T\ \text{non-flat}} \epsilon_T(V), \max_{T\ \text{flat}} a_{\max}(V_T))$; proves `S1908` for $\mu \le 4$ general and reduces $\mu=5$ general / $\mu=7$ real to single-flat spans |
| `S2102` | theorem | `proved` | Truncated cell closure and deep-web pruning: restricting to $|T| \le \mu$ on the deep web $W$ plus $\Delta(H_\mu(W))$ gives $n$-free dimension $\le M + |H_\mu(W)| + \mu \binom{|W|}{\le \mu}$ at exponent $e_\mu(W) \le \bar{e}(\mu)$ |
| `S2103` | theorem | `proved` | Affine phase splitting: splitting $A_l = A_{l,0} \sqcup A_{l,1}$ by $\lambda_l \in \{0,1\}$ preserves multiplicity $\mu$ and gives $n$-free real cell closure $V^{\mathrm{aff-cell}}$ of dimension $\le \mu 2^\mu N$ with $r(V, V^{\mathrm{aff-cell}}) \le 2\lceil\log_2\mu\rceil$ for all $\mu \le 6$ and $C_0 = 2$ on tensor products for $\mu_0 \le 5$ |
| `S2104` | theorem | `proved` | Cell-closure layer multiplicity bound: $\big(\frac{n-k+1}{k(\log_2 n + (\bar{e}(\mu)+5)/2)}\big)^k \le M + |H_\mu(W)| + \mu \binom{M}{\le \mu}$ (no $(2n+5)^\mu$ factor), forcing deep multiplicity $\mu \ge \frac{k}{2+\epsilon} - o(1)$ on cheap decompositions |
| `S2105` | conjecture | `stated` | Sharpened bounded deep multiplicity conjecture: at some layer $k \ge 2\mu_0 + 1$ ($k \ge 3$), an optimal decomposition has $\le \mu_0$ deep pieces off $\frac{1}{2}\big(\frac{n-k+1}{k(\log_2 n + (\bar{e}(\mu_0)+5)/2)}\big)^k$ points |
| `S2106` | theorem (reduction) | `proved` | `S2105` ($k \ge 2\mu_0 + 1$) implies $\chi(D^n_k) \ge n^{2 + 1/(3\mu_0)}$, hence `S0622` and the goal `S0023` |
| `S2107` | conjecture | `stated` | Single-flat local log law `(L1)`: every single-flat stabilizer-spanned space $V$ of dimension $M \ge 1$ has $a_{\max}(V) \le 2\lceil\log_2 M\rceil$ |
| `S2108` | conjecture | `stated` | Non-flat exact-region local bound `(L2)`: for every basis $B$ of multiplicity $\mu$ and every non-flat realised cell $T$ ($\Omega_T \subsetneq A_T$), $\epsilon_T(V) \le 2\lceil\log_2 \mu\rceil$ |
| `S2109` | theorem (reduction) | `proved` | `S2107` `(L1)` and `S2108` `(L2)` imply the cell-closure log law `S1908` |
| `S2110` | theorem | `proved` | End-to-end cell-closure pipeline (polynomial truncated cell count + `S1908` $\implies$ `S0023`; composition with $\mathrm{DL}(P)$; $r$-independent lower bound $\mu_*(t_{m,r}, K) \ge m$ on tower multiplicity `S1907` under `S1906`) |

Ids used: `S2100`–`S2110`. Free: `S2111`–`S2119`.

---

## 6. Hand-back

- **Section 1 (Cell Decoupling & Local Reduction of `S1908`, Proved, `S2100`, `S2101`):**
  - Theorem 1.2 proves $e(V, B^{\mathrm{cell}}) = \max_{T\ \text{realised}} \epsilon_T(V) \le \max_T \epsilon_T$ via Boolean Möbius inversion, completely eliminating multi-flat carry propagation (`S0663`).
  - Theorem 1.6 splits flat cells ($\Omega_T = A_T$) from non-flat cells ($|T| \le \mu - 1$): $r(V, V^{\mathrm{cell}}) \le \max(\max_{T\ \text{non-flat}} \epsilon_T, \max_{T\ \text{flat}} a_{\max}(V_T))$.
  - Corollary 1.7 proves `S1908` unconditionally for **$\mu \le 4$ general phases** and **$\mu \le 6$ real phases**, proves `S1909`(a) ($e(B^{\mathrm{cell}}) \le 2$) for all two-strand chains of any length $L$, and reduces `S1908` in general to `(L1)` (`S2107`) + `(L2)` (`S2108`) (`S2109`).
- **Section 2 (Truncated Cell Closure & Deep-Web Pruning, Proved, `S2102`):**
  - Theorem 2.1 and Corollary 2.2 truncate Boolean Möbius inversion at $|T| \le \mu$ on the deep web $W$, giving $\chi_R(\varpi^{e_\mu(W)} t) \le M + |H_\mu(W)| + \mu \binom{|W|}{\le \mu}$ with **no $(4\lfloor n/2\rfloor + 5)^\mu$ factor** and no $2^M$ blowup from sparse high-multiplicity points (such as the origin in packings `S1925`).
- **Section 3 (Affine Phase Splitting & Tower Multiplicity `S1907`, Proved, `S2103`, `S2110`):**
  - Theorem 3.1 splits each $A_l = A_{l,0} \sqcup A_{l,1}$ along its affine imaginary phase $\lambda_l \in \{0,1\}$, preserving pointwise multiplicity $\mu$ while reducing phases to $\pm 1$ at $n$-free cost $\dim V^{\mathrm{aff-cell}} \le \mu 2^\mu N$. This extends $r(V, V^{\mathrm{aff-cell}}) \le 2\lceil\log_2\mu\rceil$ to **all $\mu \le 6$ for general $\mu_4$ phases** and improves `S1903`'s product constant $c(\mu_0)$ to the sharp $C_0 = 2$ for $\mu_0 \le 5$.
- **Section 4 (End-to-End Pipeline to `S0622` and `S0023`, Proved, `S2104`–`S2106`, `S2110`):**
  - Combining `S2102` with `S0620`/`S1620` removes the $(2n+5)^\mu$ factor from `S1724` and `S1922`, improving the cheap-layer multiplicity lower bound from $\frac{k}{3+\epsilon}$ to **$\frac{k}{2+\epsilon} - o(1)$** (`S2104`) and lowering the threshold for bounded deep multiplicity to imply the goal `S0023` from $k > 3\mu_0$ (`S1926`/`S1927`) to **$k > 2\mu_0$** (`S2105`/`S2106`, e.g. $k = 5$ at $\mu_0 = 2$).
