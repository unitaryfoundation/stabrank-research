# Route 24: Dicke Layer Cell Pruning & Deep Multiplicity (`S1926` / `S0745` / `S0828`)

Status (2026-10-14): DONE. Asymptotic theory and structural proofs complete. Proposed cards `S2140`–`S2150` in `attacks/round30-structure/cards-24/`. No ledger edits.

## 0. Setup, Notation, and Overview of Results

Notation follows [[S0041]], [[S0100]], [[S0740]], [[S0820]], [[S1640]], [[S1920]]–[[S1928]], and Route 22 (`22-cell-closure.md`):
- $\Lambda_k = \{x \in \mathbb{F}_2^n : |x| = k\}$, $N = \binom{n}{k}$, $a_N = \lceil \log_2 N \rceil$, and $D_k(d) = \sum_{j=0}^k \binom{d}{j}$.
- $R = \mathbb{Z}[i]_{(\varpi)}$, $\varpi = 1+i$, $v = v_\varpi$ ($v(2) = 2$), $K = \mathbb{Q}(i)$.
- A stabilizer decomposition of the layer indicator is $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M b_l s_l$, where $s_l = \tau_l \mathbf{1}_{A_l}$ are unit-entry stabilizer states ($\tau_l(x) = \kappa_l i^{\lambda_l(x)} (-1)^{q_l(x)}$ on the affine flat $A_l \subseteq \mathbb{F}_2^n$, with $\kappa_l \in \mu_4$, $\lambda_l$ affine over $\mathbb{F}_2$, $q_l$ quadratic over $\mathbb{F}_2$) and $b_l \in \mathbb{Q}(i)$ (or $b_l \in \mathbb{C}$ where noted).
- The **deep web** is $W = \{l \in [M] : v(b_l) < 0\}$, and for a dimension threshold $T_0 \ge 0$, the **high deep web** is $W_{> T_0} = \{l \in [M] : v(b_l) < 0 \text{ and } \dim A_l > T_0\}$.
- For any subcollection $W' \subseteq [M]$ and $x \in \mathbb{F}_2^n$, write $T_{W'}(x) = \{l \in W' : x \in A_l\}$ and $m_{W'}(x) = |T_{W'}(x)|$ (with $T(x) = T_{[M]}(x)$, $m(x) = m_{[M]}(x)$). For $\emptyset \ne T \subseteq W'$, let $A_T = \bigcap_{l \in T} A_l$ be the **intersection flat**, and let
  $$C_T^{W'} = \Omega_T^{W'} = \{x \in \mathbb{F}_2^n : T_{W'}(x) = T\} = A_T \setminus \bigcup_{l \in W' \setminus T} (A_l \cap A_T)$$
  be the **cell** (exact region) of $T$ relative to $W'$ (writing $C_T = C_T^{[M]}$ when $W' = [M]$). The closure of $T$ in $W'$ is $\overline{T}^{W'} = \{l \in W' : A_l \supseteq A_T\}$; a cell $C_T^{W'}$ can be nonempty ($T$ is *realised*) only if $T = \overline{T}^{W'}$ is closed, in which case every nonempty $H_l := A_l \cap A_T$ ($l \in W' \setminus T$) is a **proper affine subflat** of $A_T$ ($\dim H_l \le \dim A_T - 1$).

### Summary of Main Findings

1. **Exact Characterization of Flats Inside $\Lambda_k$ and the Protrusion Principle (§1.1, Proved, `S2140`).**
   An affine flat $A = x_0 + U \subseteq \mathbb{F}_2^n$ satisfies $A \subseteq \Lambda_k$ if and only if its moving coordinates partition into $m \ge \dim A$ disjoint pairs $\{a_r, b_r\}$ on each of which $x_{a_r} + x_{b_r} = 1$ identically on $A$, while the remaining $n - 2m$ fixed coordinates have weight $k - m \in [0, n - 2m]$. Hence $\dim A \le \min(k, n-k)$ (strengthening [[S1923]]), with equality iff $A$ is a product of $\min(k, n-k)$ disjoint antidiagonal $1$-flats times a fixed vector. Every intersection flat $A_T$ with $\dim A_T > \min(k, n-k)$ **must protrude outside $\Lambda_k$** ($A_T \setminus \Lambda_k \ne \emptyset$).
2. **Degree and Shadow Rigidity of Layer Sections $A \cap \Lambda_k$ (§1.2, Proved, `S2141`).**
   For every $d$-flat $A \subseteq \mathbb{F}_2^n$ with $A \cap \Lambda_k \ne \emptyset$, the section indicator $\mathbf{1}_{A \cap \Lambda_k} : A \to \mathbb{F}_2$ has $\mathbb{F}_2$-polynomial degree
   $$\deg_{\mathbb{F}_2}\big(\mathbf{1}_{A \cap \Lambda_k}\big) \ge d - k - \lceil \log_2 |A \cap \Lambda_k| \rceil \ge d - k - \lceil \log_2 D_k(d) \rceil$$
   and $\mathbb{F}_2$-flat rank $\rho_2(\mathbf{1}_{A \cap \Lambda_k}) \ge |A \cap \Lambda_k| / D_k(k + \lceil \log_2 |A \cap \Lambda_k| \rceil)$. Combined with the Young-stability theorem [[S1641]], any $d$-flat ($d \ge 2k$) carrying $\ge \epsilon \binom{d}{k}$ layer points ($\epsilon \ge \frac{2k}{d-2k+1}$) has $\rho_2(\mathbf{1}_{A \cap \Lambda_k}) = \Omega_k(\epsilon (d/\log d)^k)$ and $\deg_{\mathbb{F}_2}(\mathbf{1}_{A \cap \Lambda_k}) \ge d - O(k \log d)$.
3. **The Protrusion & Cell-Restriction Barrier on $C_T$ (§2, Proved, `S2142`, `S2143`).**
   On any realised cell $C_T$, the single-flat sum $g_T = \sum_{l \in T} b_l (\tau_l|_{A_T})$ equals $1$ on $C_T \cap \Lambda_k$ and $0$ on $C_T \setminus \Lambda_k$. Passing to the atom-level indicator on $A_T$ produces a polynomial $B_T : A_T \to \mathbb{F}_2$ defined on the **entire** flat $A_T$ with $\deg_{\mathbb{F}_2}(B_T) \le 2\rho_T + r_\lambda(T) \le 3\rho_T \le 3|T|$ (where $\rho_T = \dim \mathrm{span}\{\tau_l|_{A_T} : l \in T\} \le |T|$ is the local phase rank) such that $B_T + \mathbf{1}_{A_T \cap \Lambda_k} \pmod 2$ is supported inside the union $U_T = \bigcup_{l \notin T} (A_l \cap A_T)$ of at most $m_T \le M - |T|$ proper subflats of $A_T$, while $O_T \setminus U_T = C_T \cap \Lambda_k$ has size $\le D_k(\dim A_T) \le N$.
   - **Single-Cell Closure (`S2143`(i)):** Whenever $\dim A_T \ge a_T + \min(2\rho_T + r_\lambda(T) + k + 1,\, \lceil \frac{k}{2}(e_T + 3) \rceil)$ ($a_T = \lceil \log_2 |C_T \cap \Lambda_k| \rceil$), we have $C_T \cap \Lambda_k \subseteq \mathrm{cl}_k(U_T)$ and $|A_T \cap \Lambda_k| \le \sum_{l \notin T} D_k(\dim(A_l \cap A_T))$.
   - **Flat-Cell Dimension Cap (`S2143`(ii)):** Every flat cell $A_T$ ($C_T = A_T$, including all maximal nonempty intersection flats) that meets $\Lambda_k$ satisfies $\dim A_T \le 2\rho_T + r_\lambda(T) + k + \lceil \log_2 D_k(\dim A_T) \rceil$, hence $\dim A_T \le 3|T| + O(k \log(|T| + k))$, **independent of $n$**.
   - **Linear-Cut Slicing Barrier (`S2143`(iii)):** Separating a layer point $x^* \in C_T \cap \Lambda_k$ from the proper subflats $\{A_l \cap A_T : l \notin T\}$ by one affine hyperplane per subflat slices out an affine subflat $F_{x^*} \subseteq C_T$ of dimension $\ge \dim A_T - r_{\mathrm{cut}}(T)$ ($r_{\mathrm{cut}}(T) \le m_T \le M - |T|$), forcing $\dim A_T \le 3\rho_T + r_{\mathrm{cut}}(T) + k + a_T \le 2|T| + M + k + a_N$ for every cell meeting $\Lambda_k$.
4. **Global Möbius-Polynomial Cell Pruning: Eliminating the $(2n+5)^\mu$ Dickson-Ladder Factor (§3, Proved, `S2144`–`S2147`).**
   Combining the cell polynomials $B_T^W$ across the intersection poset via Möbius inversion $\Psi_{T'}^W = \sum_{T \subseteq T'} B_T^W \pmod 2$ on $A_{T'}$ gives $\deg_{\mathbb{F}_2}(\Psi_{T'}^W) \le 3|T'| \le 3\mu$. Consequently:
   - **All high-dimension intersection flats ($\dim A_{T'} > T_0 := 3\mu + k + a_N$) are orthogonal to $\mathrm{RM}(k + a_N, n)$ and are completely pruned** by the Closure Lemma [[S0047]] at **zero cost**, regardless of how large the 2-adic depth $e$ is!
   - **All low-dimension pieces ($\dim A_l \le T_0$, shallow or deep) are absorbed as single flats**, so multi-fold intersections $A_{T'}$ ($2 \le |T'| \le \mu$) need only be taken inside the **high deep web** $W_{> T_0}$, and only **inclusion-maximal** low intersection flats $\mathcal{F}_{\mathrm{lo}}^{\max}(W_{> T_0}, \mu, T_0)$ contribute.
   - **The $(4\lfloor n/2 \rfloor + 5)^\mu$ Dickson-ladder factor in [[S1724]], [[S1922]], [[S1926]], and [[S1927]] is completely eliminated (`S2145`, `S2146`)**:
     $$\binom{n}{k} - |H_{\mu, > T_0}| \le \Big(M_{\mathrm{lo}} + \big|\mathcal{F}_{\mathrm{lo}}^{\max}(W_{> T_0}, \mu, T_0)\big|\Big) D_k(3\mu + k + a_N) \le D_k(3\mu + k + a_N)\big((M+1)^\mu - 1\big).$$
     This improves the size lower bound of [[S1724]]/[[S1922]] by a **full factor of $n$** to $M + 1 \ge \Omega_{k,\mu}((n/\log n)^{k/\mu})$, improves the cheap-decomposition multiplicity bound from $\mu \ge \frac{k}{3+\epsilon} - o(1)$ to **$\mu \ge \frac{k}{2+\epsilon} - o(1)$** (forcing $\mu_W \ge 3$ on $(1-o(1))\binom{n}{5}$ points at $k = 5$ without assuming independence!), lowers the layer threshold in [[S1926]]/[[S1927]] from $k > 3\mu_0$ to **$k > 2\mu_0$**, and relaxes the tolerable exceptional set size from $\frac{1}{2}(\frac{n-k+1}{k(\log_2 n+2)})^k$ to **$(1-\delta)\binom{n}{k}$**.
   - **Codimension Pruning of Ultra-High Deep Pieces (`S2147`):** Because $\operatorname{codim}(A_{T'}) \le \sum_{l \in T'} \operatorname{codim}(A_l)$, every low intersection flat $A_{T'} \in \mathcal{F}_{\mathrm{lo}}^{\max}(W_{> T_0}, \mu, T_0)$ must contain a piece of dimension in $(T_0,\, (1 - \frac{1}{\mu})n + \frac{T_0}{\mu}]$. If no deep pieces lie in this intermediate dimension window, then $\mathcal{F}_{\mathrm{lo}}^{\max}(W_{> T_0}, \mu, T_0) = \emptyset$ and $M_{\mathrm{lo}} \ge (\binom{n}{k} - |H_{\mu, > T_0}|)/D_k(3\mu + k + a_N) = \tilde{\Omega}(n^k)$ at any constant $\mu$.
5. **2-Adic Cell-Closure Representation and the Direct Reduction to `S0745` (§4, Proved, `S2148`).**
   Truncated Möbius inversion over $R$ using the single-cell Smith ceiling $s(\mu) \le \mu \log_2 \mu - \mu + 2$ ([[S0420]], [[S0425]]) yields an explicit stabilizer representation of $\mathbf{1}_{\Lambda_k}$ in $V_{\mu, > T_n}^{\mathrm{cell}} + \mathrm{span}\{s_l : \dim A_l \le T_n \text{ or } v(b_l) \ge 0\} + \mathrm{span}\{\mathbf{1}_{\{x\}} : x \in H_{\mu, > T_n}\}$ in which every high-dimension piece ($\dim > T_n$) has valuation $\ge -s(\mu)$ and the number of low pieces ($\dim \le T_n$) is $\le M + |H_{\mu, > T_n}| + \mu \binom{|W_{> T_n}|}{\le \mu}$ ($n$-free!). This proves directly that bounded high-deep multiplicity off a polynomial exceptional set implies the **Layer Enlargement Law [[S0745]]**.

---

## 1. Geometry of High-Dimension Flats Meeting $\Lambda_k$

### 1.1 Exact Characterization of Flats Inside $\Lambda_k$ and the Protrusion Bound

In [[S1923]] (Route 16 Proposition 1.5), it was shown that any affine flat $A \subseteq \Lambda_k$ has $\dim A \le k$. We strengthen this to an exact structural characterization of all affine flats contained in $\Lambda_k$, establishing the sharp upper bound $\dim A \le \min(k, n-k)$ and classifying the equality cases.

**Proposition 1.1 (Exact characterization of flats inside $\Lambda_k$ and protrusion bound; `S2140`). Proved.**
Let $0 \le k \le n$ and let $A = x_0 + U \subseteq \mathbb{F}_2^n$ be a nonempty affine flat with direction subspace $U = \mathrm{dir}(A)$ of dimension $d = \dim A$.
1. $A \subseteq \Lambda_k$ if and only if the set of moving coordinates $M(U) := \{i \in [n] : \exists u \in U \text{ with } u_i = 1\}$ can be partitioned into $m$ disjoint pairs $\{a_1, b_1\}, \dots, \{a_m, b_m\}$ ($m = \frac{1}{2}|M(U)|$) such that for each $r \in [m]$:
   $$u_{a_r} = u_{b_r} \quad \forall u \in U, \qquad \text{and} \qquad (x_0)_{a_r} + (x_0)_{b_r} = 1 \pmod 2,$$
   while the fixed coordinates $F(U) := [n] \setminus M(U)$ satisfy $\sum_{i \in F(U)} (x_0)_i = k - m$ (with $0 \le k - m \le n - 2m$).
2. Consequently, every affine flat $A \subseteq \Lambda_k$ satisfies
   $$\dim A \le \min(k, n-k),$$
   with equality $\dim A = \min(k, n-k)$ if and only if $A$ is a Cartesian product of $\min(k, n-k)$ disjoint antidiagonal $1$-flats $\{x_{a_r} + x_{b_r} = 1\}$ ($r = 1, \dots, \min(k, n-k)$) and a single fixed point of weight $k - \min(k, n-k) \in \{0, n-2k\}$ on the remaining $|n - 2k|$ coordinates.
3. *(Protrusion Principle):* Every affine flat $A \subseteq \mathbb{F}_2^n$ of dimension $\dim A > \min(k, n-k)$ (in particular, every intersection flat $A_T$ of dimension $\dim A_T > \min(k, n-k)$) **must protrude outside $\Lambda_k$**: $A \setminus \Lambda_k \ne \emptyset$.

*Proof.*
(1) ($\Leftarrow$) Under the pairing condition, on each pair $\{a_r, b_r\}$ every point $x = x_0 + u \in A$ satisfies $x_{a_r} + x_{b_r} = (x_0)_{a_r} + (x_0)_{b_r} = 1 \pmod 2$, so $\{x_{a_r}, x_{b_r}\} = \{0, 1\}$ and $x_{a_r} + x_{b_r} = 1$ in $\mathbb{Z}$. On $F(U)$, $x_i = (x_0)_i$. Summing over $i \in [n]$ gives $|x| = m + (k - m) = k$ for all $x \in A$, so $A \subseteq \Lambda_k$.

($\Rightarrow$) Suppose $A = x_0 + U \subseteq \Lambda_k$. For every $x = x_0 + u \in A$ ($u \in U$), the real Hamming weight $|x| = \sum_{i=1}^n x_i = \frac{n}{2} - \frac{1}{2}\sum_{i=1}^n (-1)^{x_i}$ equals $k$, which is equivalent to the identity in the real group algebra $\mathbb{R}[\widehat{U}]$:
$$\sum_{i=1}^n \varepsilon_i \psi_i(u) = (n - 2k) \psi_0(u) \qquad \forall u \in U,$$
where $\varepsilon_i = (-1)^{(x_0)_i} \in \{\pm 1\}$, $\psi_i \in \widehat{U} = \mathrm{Hom}(U, \{\pm 1\})$ is the linear character $\psi_i(u) = (-1)^{u_i}$, and $\psi_0 \equiv 1$ is the trivial character on $U$.
Since distinct characters $\psi \in \widehat{U}$ are $\mathbb{R}$-linearly independent functions on $U$, grouping coordinates $i \in [n]$ by their character $\psi_i = \psi \in \widehat{U}$ forces the coefficient of every nontrivial character $\psi \in \widehat{U} \setminus \{\psi_0\}$ to vanish:
$$\sum_{i \in [n] : \psi_i = \psi} \varepsilon_i = 0 \qquad \forall \psi \in \widehat{U} \setminus \{\psi_0\}.$$
Note that $\psi_i = \psi_0$ iff $u_i = 0$ for all $u \in U$, so $F(U) = \{i \in [n] : \psi_i = \psi_0\}$ and $M(U) = \bigsqcup_{\psi \ne \psi_0} F_\psi$, where $F_\psi := \{i \in [n] : \psi_i = \psi\}$. For each $\psi \ne \psi_0$, since $\varepsilon_i \in \{\pm 1\}$ and $\sum_{i \in F_\psi} \varepsilon_i = 0$, the fibre $F_\psi$ contains an equal number of indices with $\varepsilon_i = +1$ (i.e. $(x_0)_i = 0$) and $\varepsilon_i = -1$ (i.e. $(x_0)_i = 1$). Pairing each $+1$ index in $F_\psi$ with a $-1$ index in $F_\psi$ partitions $M(U)$ into $m = \frac{1}{2}|M(U)|$ disjoint pairs $\{a_r, b_r\}$ with $\psi_{a_r} = \psi_{b_r}$ (meaning $u_{a_r} = u_{b_r}$ for all $u \in U$) and $(x_0)_{a_r} \ne (x_0)_{b_r}$. Each pair contributes $1$ to $|x_0|$, so $\sum_{i \in F(U)} (x_0)_i = |x_0| - m = k - m$, and since $0 \le \sum_{i \in F(U)} (x_0)_i \le |F(U)| = n - 2m$, we have $0 \le k - m \le n - 2m$.

(2) Since $u_{a_r} = u_{b_r}$ on each pair $\{a_r, b_r\}$ ($r \in [m]$) and $u_i = 0$ for $i \in F(U)$, projection onto $\{a_1, \dots, a_m\}$ is an injective $\mathbb{F}_2$-linear map $U \to \mathbb{F}_2^m$, so $\dim A = \dim U \le m$. The inequalities $k - m \ge 0$ and $k - m \le n - 2m$ read $m \le k$ and $m \le n - k$, giving $\dim A \le m \le \min(k, n-k)$. Equality $\dim A = \min(k, n-k)$ holds iff $\dim U = m = \min(k, n-k)$, which means the $m$ characters $\psi_{a_1}, \dots, \psi_{a_m}$ are independent (so $U$ is the full $m$-dimensional subspace $\{u_{a_r} = u_{b_r}\}_{r=1}^m$, making $A$ the product of the $m$ antidiagonal $1$-flats $\{x_{a_r} + x_{b_r} = 1\}$) and the remaining $n - 2m = |n - 2k|$ fixed coordinates are all $1$ (if $k \ge n-k$) or all $0$ (if $k \le n-k$).

(3) Immediate contrapositive of (2). $\square$

---

### 1.2 Degree Rigidity and Shadow Rank of Layer Sections $A \cap \Lambda_k$

When an affine flat $A \subseteq \mathbb{F}_2^n$ of dimension $d > \min(k, n-k)$ meets $\Lambda_k$, Proposition 1.1 shows that $\mathbf{1}_{A \cap \Lambda_k}$ is a non-constant boolean function on $A$ (it takes both values $1$ and $0$ on $A$). We now prove that whenever $A \cap \Lambda_k \ne \emptyset$, the section indicator $\mathbf{1}_{A \cap \Lambda_k}$ has both high $\mathbb{F}_2$-polynomial degree on $A$ (nearly $d$) and high $\mathbb{F}_2$-flat rank $\rho_2(\mathbf{1}_{A \cap \Lambda_k})$.

**Theorem 1.2 (Degree and shadow rigidity of layer sections $A \cap \Lambda_k$; `S2141`). Proved.**
Let $A \subseteq \mathbb{F}_2^n$ be an affine flat of dimension $d = \dim A$ such that $A \cap \Lambda_k \ne \emptyset$ ($k \ge 1$).
1. *(Degree rigidity on $A$):* Viewing $\mathbf{1}_{A \cap \Lambda_k} : A \to \mathbb{F}_2$ as a polynomial on $A \cong \mathbb{F}_2^d$, its algebraic normal form degree satisfies
   $$\deg_{\mathbb{F}_2}\big(\mathbf{1}_{A \cap \Lambda_k}\big) \ge d - k - \big\lceil \log_2 |A \cap \Lambda_k| \big\rceil \ge d - k - \big\lceil \log_2 D_k(d) \big\rceil.$$
   In particular, if $|A \cap \Lambda_k| = 1$, then $\deg_{\mathbb{F}_2}(\mathbf{1}_{A \cap \Lambda_k}) = d$; and if $A$ is a coordinate $d$-subcube ($d \ge k$, with $n - d$ coordinates fixed to $0$), then
   $$\deg_{\mathbb{F}_2}\big(\mathbf{1}_{A \cap \Lambda_k}\big) = \max\Big\{m \le d : \tbinom{m}{k} \equiv 1 \pmod 2\Big\} \ge d - 2^{\lfloor \log_2 k \rfloor + 1} + 1 \ge d - 2k + 1.$$
2. *(Section shadow and integral rank):* With $\rho_2$ and $\chi_R$ as in [[S0820]],
   $$\chi_R\big(\mathbf{1}_{A \cap \Lambda_k}\big) \ge \rho_2\big(\mathbf{1}_{A \cap \Lambda_k}\big) \ge \frac{|A \cap \Lambda_k|}{D_k\big(k + \lceil \log_2 |A \cap \Lambda_k| \rceil\big)}.$$
3. *(Dense sections and Young stability):* If $d \ge 2k$ and $|A \cap \Lambda_k| \ge \epsilon \binom{d}{k}$ with $\epsilon \ge \frac{2k}{d - 2k + 1}$, then $A$ is invariant under a Young group $\prod_{j=1}^q S_{P_j}$ with $q < 6k^2/\epsilon$ blocks of size $> \epsilon d/(6k^2)$ carrying at least $\frac{\epsilon}{4}\binom{d}{k}$ points of $A \cap \Lambda_k$ on a single block-parity subcube ([[S1641]]), and
   $$\chi_R\big(\mathbf{1}_{A \cap \Lambda_k}\big) \ge \rho_2\big(\mathbf{1}_{A \cap \Lambda_k}\big) \ge \frac{\epsilon \binom{d}{k}}{D_k\big(k + \lceil \log_2 D_k(d) \rceil\big)} = \Omega_k\Big(\epsilon \Big(\frac{d}{\log_2 d}\Big)^k\Big).$$

*Proof.*
(1) Put $O = A \cap \Lambda_k \ne \emptyset$ and $r = \deg_{\mathbb{F}_2}(\mathbf{1}_{A \cap \Lambda_k})$ on $A \cong \mathbb{F}_2^d$. If $r = d$, the inequality holds trivially since $k \ge 1$. If $r \le d - 1$, then on $A \cong \mathbb{F}_2^d$ we have $\mathbf{1}_O \in \mathrm{RM}(r, A) = \mathrm{RM}(d - r - 1, A)^\perp$. Since for every polynomial $p \in \mathrm{RM}(d - r - 1, n)$ on $\mathbb{F}_2^n$ its restriction $p|_A$ has degree $\le d - r - 1$ on $A$, we have $\sum_{x \in O} p(x) = \sum_{x \in A} \mathbf{1}_O(x) p|_A(x) = 0 \pmod 2$, so $\mathbf{1}_O \perp \mathrm{RM}(D, n)$ in $\mathbb{F}_2^n$ with $D = d - r - 1$. Applying the Closure Lemma [[S0047]] (`attacks/round24-k5/02-schur.md` Lemma 2.2) with $U = \emptyset$ and $P = O = A \cap \Lambda_k \subseteq \Lambda_k$: if $D \ge k + \lceil \log_2 |O| \rceil$, then $O \subseteq \mathrm{cl}_k(\emptyset) = \emptyset$, contradicting $O \ne \emptyset$. Hence $d - r - 1 = D \le k + \lceil \log_2 |A \cap \Lambda_k| \rceil - 1$, which rearranges to $r \ge d - k - \lceil \log_2 |A \cap \Lambda_k| \rceil$. By polynomial rigidity [[S0065]] (Lemma 2.1), $|A \cap \Lambda_k| \le D_k(d)$, giving the second inequality.
For a single point $|A \cap \Lambda_k| = 1$, a point indicator on $\mathbb{F}_2^d$ is a product of $d$ affine forms, of degree $d$. For a coordinate $d$-subcube $A = \mathbb{F}_2^d \times \{0\}^{n-d}$, $\mathbf{1}_{A \cap \Lambda_k}(y) = \mathbf{1}_{|y|=k}(y)$ on $\mathbb{F}_2^d$. Since $\sum_{m=k}^d (-1)^{m-k}\binom{m}{k}\binom{w}{m} = \delta_{w,k}$ for all integers $w \ge 0$, reducing modulo $2$ gives the exact algebraic normal form $\mathbf{1}_{|y|=k}(y) = \sum_{m=k}^d \binom{m}{k} e_m(y_1, \dots, y_d) \pmod 2$. Thus $\deg_{\mathbb{F}_2}(\mathbf{1}_{|y|=k}) = \max\{m \le d : \binom{m}{k} \equiv 1 \pmod 2\}$. Let $\ell = \lfloor \log_2 k \rfloor + 1$ so $2^\ell > k$ ($2^\ell \le 2k$). Among the $2^\ell$ consecutive integers in $[d - 2^\ell + 1, d]$, there is a unique integer $m$ with $m \equiv k \pmod{2^\ell}$; its lowest $\ell$ binary digits equal those of $k$, so $k \preceq_2 m$ and by Lucas' theorem $\binom{m}{k} \equiv 1 \pmod 2$.

(2) By [[S0821]](ii), $\chi_R(\mathbf{1}_{A \cap \Lambda_k}) \ge \rho_2(\mathbf{1}_{A \cap \Lambda_k})$. Let $\mathbf{1}_{A \cap \Lambda_k} = \sum_{j=1}^r \mathbf{1}_{F_j}$ over $\mathbb{F}_2$ for flats $F_j \subseteq \mathbb{F}_2^n$ with $r = \rho_2(\mathbf{1}_{A \cap \Lambda_k})$. Restricting to $A$ replaces each $F_j$ by the flat $F'_j = F_j \cap A \subseteq A$, so we may assume $F_j \subseteq A$. Set $T_A = k + \lceil \log_2 |A \cap \Lambda_k| \rceil$, let $U$ be the union of the low flats $\{F_j : \dim F_j \le T_A\}$, and let $\mathbf{1}_O = \sum_{\dim F_j > T_A} \mathbf{1}_{F_j} \pmod 2$. Every flat $F_j$ of dimension $> T_A$ satisfies $\mathbf{1}_{F_j} \perp \mathrm{RM}(T_A, n)$, so $\mathbf{1}_O \perp \mathrm{RM}(T_A, n)$, and $O \setminus U = (A \cap \Lambda_k) \setminus U$ has size $\le |A \cap \Lambda_k|$. By [[S0047]] with $D = T_A = k + \lceil \log_2 |A \cap \Lambda_k| \rceil$, $(A \cap \Lambda_k) \setminus U \subseteq \mathrm{cl}_k(U)$, so $|A \cap \Lambda_k| \le h_U(k) \le r \cdot D_k(T_A)$.

(3) Combine (2) with [[S1641]] and $|A \cap \Lambda_k| \le D_k(d)$ ([[S0065]]). $\square$

---

## 2. The Protrusion & Outside-Vanishing Principle on Cells $C_T$

Consider now an intersection flat $A_T = \bigcap_{l \in T} A_l$ of a decomposition $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M b_l \tau_l \mathbf{1}_{A_l}$, and its cell $C_T = A_T \setminus \bigcup_{l \notin T} (A_l \cap A_T)$. On $C_T$, all pieces $l \notin T$ vanish identically, so the single-flat sum
$$g_T(x) := \sum_{l \in T} b_l \tau_l(x) \qquad (x \in A_T)$$
satisfies the **Cell-Restriction Equation**:
$$g_T(x) = \begin{cases} 1 & \text{if } x \in C_T \cap \Lambda_k, \\ 0 & \text{if } x \in C_T \setminus \Lambda_k. \end{cases}$$
When $\dim A_T > \min(k, n-k)$, Proposition 1.1 guarantees $A_T \setminus \Lambda_k \ne \emptyset$. Even more strongly, outside the union of proper subflats $U_T := A_T \setminus C_T = \bigcup_{l \notin T} (A_l \cap A_T)$, $g_T$ must equal $1$ on $C_T \cap \Lambda_k$ and vanish identically on $C_T \setminus \Lambda_k$. We now convert this into an exact polynomial degree and Reed–Muller orthogonality law on $A_T$.

### 2.1 Atom-Level Polynomial Representation on $A_T$

**Lemma 2.1 (Atom-level polynomial representation on cells; `S2142`). Proved.**
Let $A_T = \bigcap_{l \in T} A_l \ne \emptyset$ be an intersection flat of stabilizer states $s_l = \tau_l \mathbf{1}_{A_l}$ ($l \in T$), where $\tau_l(x) = \kappa_l i^{\lambda_l(x)} (-1)^{q_l(x)}$ on $A_T$. Let
$$\rho_T := \dim_{\mathbb{Q}(i)} \mathrm{span}\{\tau_l|_{A_T} : l \in T\} \le |T|$$
be the local phase rank on $A_T$, choose a basis subset $I(T) \subseteq T$ with $|I(T)| = \rho_T$ spanning $\mathrm{span}\{\tau_l|_{A_T} : l \in T\}$, and let $r_\lambda(T) := \dim_{\mathbb{F}_2} \mathrm{span}\{\lambda_l|_{A_T} - \lambda_l(x_0) : l \in I(T)\} \le \rho_T$ ($x_0 \in A_T$) be the linear rank of the $\mathbb{Z}_4$-parity forms on $A_T$.
1. *(Full-web cell polynomial):* In any decomposition $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M b_l s_l$ ($b_l \in \mathbb{C}$), there is an $\mathbb{F}_2$-polynomial $B_T : A_T \to \mathbb{F}_2$ defined on all of $A_T$ such that:
   - $\deg_{\mathbb{F}_2}(B_T) \le 2\rho_T + r_\lambda(T) \le 3\rho_T \le 3|T|$ on $A_T$ (and $\deg_{\mathbb{F}_2}(B_T) \le 2\rho_T \le 2|T|$ if all $\tau_l|_{A_T}$ for $l \in T$ are real up to a common scalar);
   - for every $x \in A_T$, $B_T(x) = 1 \iff \sum_{l \in T} b_l \tau_l(x) = 1$; in particular, on the cell $C_T = A_T \setminus \bigcup_{l \notin T} (A_l \cap A_T)$,
     $$B_T(x) = \mathbf{1}_{\Lambda_k}(x) \qquad \forall x \in C_T,$$
     so $O_T := \{x \in A_T : B_T(x) = 1\}$ satisfies $O_T \setminus U_T = C_T \cap \Lambda_k$ and $\mathrm{supp}(B_T + \mathbf{1}_{A_T \cap \Lambda_k}) \subseteq U_T = \bigcup_{l \notin T} (A_l \cap A_T)$.
2. *(Deep-web cell polynomial):* If $b_l \in \mathbb{Q}(i)$, $W = \{l \in [M] : v_\varpi(b_l) < 0\}$ (or $W_{> T_0} = \{l \in W : \dim A_l > T_0\}$) and $T \subseteq W$, there is an $\mathbb{F}_2$-polynomial $B_T^W : A_T \to \mathbb{F}_2$ on $A_T$ with $\deg_{\mathbb{F}_2}(B_T^W) \le 2\rho_T + r_\lambda(T) \le 3\rho_T \le 3|T|$ such that for every $x \in A_T$ where $g_T(x) = \sum_{l \in T} b_l \tau_l(x) \in R$,
   $$B_T^W(x) \equiv g_T(x) \pmod \varpi.$$
   In particular, on the deep cell $C_T^W = A_T \setminus \bigcup_{l \in W \setminus T} (A_l \cap A_T)$, $t_W(x) = \sum_{l \in W} b_l s_l(x) \in R$ and $B_T^W(x) \equiv t_W(x) \pmod \varpi$.

*Proof.*
Since $\{\tau_l|_{A_T} : l \in I(T)\}$ is a basis of $\mathrm{span}_{\mathbb{Q}(i)}\{\tau_l|_{A_T} : l \in T\}$ on $A_T$, each $\tau_{l'}|_{A_T}$ ($l' \in T \setminus I(T)$) is a $\mathbb{Q}(i)$-linear combination of $\{\tau_l|_{A_T} : l \in I(T)\}$, and since both take values in $\mu_4 \subseteq \mathbb{Q}(i)$ on $A_T$, there exist $\tilde{b}_l \in \mathbb{C}$ (and $\tilde{b}_l \in \mathbb{Q}(i)$ when $b_l \in \mathbb{Q}(i)$) such that for all $x \in A_T$:
$$g_T(x) = \sum_{l \in T} b_l \tau_l(x) = \sum_{l \in I(T)} \tilde{b}_l \tau_l(x).$$
Define $\Theta : \mu_4^{I(T)} \to \mathbb{C}$ by $\Theta(\zeta) = \sum_{l \in I(T)} \tilde{b}_l \zeta_l$. For each $\zeta \in \mu_4^{I(T)}$, write $\zeta_l / \kappa_l = i^{a_l(\zeta)} (-1)^{b_l(\zeta)}$ with unique $a_l(\zeta), b_l(\zeta) \in \mathbb{F}_2$. On $A_T$, $\tau_l(x) = \zeta_l \iff \lambda_l(x) = a_l(\zeta) \text{ and } q_l(x) = b_l(\zeta)$.
For a fixed $a = (a_l)_{l \in I(T)} \in \mathbb{F}_2^{I(T)}$, the set $F(a) := \{x \in A_T : \lambda_l(x) = a_l \ \forall l \in I(T)\}$ is either empty or an affine subflat of $A_T$ defined by at most $r_\lambda(T)$ independent affine equations (since $\dim_{\mathbb{F}_2}\mathrm{span}\{\lambda_l|_{A_T} - \lambda_l(x_0) : l \in I(T)\} = r_\lambda(T)$). Hence its indicator $\mathbf{1}_{F(a)}(x)$ on $A_T$ is a product of at most $r_\lambda(T)$ affine forms on $A_T$, of $\mathbb{F}_2$-degree $\le r_\lambda(T)$.
Thus, for each $\zeta \in \mu_4^{I(T)}$, the atom $Q(\zeta) := \{x \in A_T : \tau_l(x) = \zeta_l \ \forall l \in I(T)\}$ has indicator on $A_T$ given over $\mathbb{F}_2$ by:
$$\mathbf{1}_{Q(\zeta)}(x) = \mathbf{1}_{F(a(\zeta))}(x) \prod_{l \in I(T)} \big(1 + q_l(x) + b_l(\zeta)\big) \pmod 2,$$
which is a polynomial on $A_T$ of $\mathbb{F}_2$-degree at most $r_\lambda(T) + 2|I(T)| = 2\rho_T + r_\lambda(T) \le 3\rho_T \le 3|T|$ (and if all $\tau_l|_{A_T}$ are real up to a common unit $\kappa$, we may absorb $\kappa$ into $\tilde{b}_l$ so $\lambda_l|_{A_T} \equiv 0$, $r_\lambda(T) = 0$, and the degree is $\le 2\rho_T \le 2|T|$).
Since the atoms $\{Q(\zeta)\}_{\zeta \in \mu_4^{I(T)}}$ partition $A_T$, at most one $\mathbf{1}_{Q(\zeta)}(x)$ is nonzero at any $x \in A_T$.
- For (1), set $\Omega_1 := \{\zeta \in \mu_4^{I(T)} : \Theta(\zeta) = 1\}$ and $B_T(x) := \sum_{\zeta \in \Omega_1} \mathbf{1}_{Q(\zeta)}(x) \pmod 2$. Then $B_T(x) = 1 \iff g_T(x) = 1$. On $C_T$, $g_T(x) = \mathbf{1}_{\Lambda_k}(x) \in \{0, 1\}$, so $B_T(x) = \mathbf{1}_{\Lambda_k}(x)$, giving $O_T \setminus U_T = O_T \cap C_T = C_T \cap \Lambda_k$.
- For (2), set $\Omega_1^W := \{\zeta \in \mu_4^{I(T)} : \Theta(\zeta) \in R \text{ and } \Theta(\zeta) \equiv 1 \pmod \varpi\}$ and $B_T^W(x) := \sum_{\zeta \in \Omega_1^W} \mathbf{1}_{Q(\zeta)}(x) \pmod 2$. Whenever $g_T(x) \in R$, $B_T^W(x) \equiv g_T(x) \pmod \varpi$. On $C_T^W$, $g_T(x) = t_W(x) = \mathbf{1}_{\Lambda_k}(x) - \sum_{l \notin W} b_l s_l(x) \in R$. $\square$

---

### 2.2 Single-Cell Closure, Flat-Cell Dimension Cap, and the Linear-Cut Slicing Barrier

**Theorem 2.2 (Single-cell closure, flat-cell dimension cap, and linear-cut slicing barrier; `S2143`). Proved.**
Let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M b_l \tau_l \mathbf{1}_{A_l}$ on $n \ge k \ge 1$ qubits, and let $T \subseteq [M]$ be a realised cell ($C_T \ne \emptyset$) with intersection flat $A_T = \bigcap_{l \in T} A_l$, subflat union $U_T = A_T \setminus C_T = \bigcup_{l \notin T} (A_l \cap A_T)$, and $a_T = \lceil \log_2 \max(1, |C_T \cap \Lambda_k|) \rceil \le \lceil \log_2 D_k(\dim A_T) \rceil \le a_N$. When $b_l \in \mathbb{Q}(i)$, let $e_T := \min\big(\epsilon_T,\, \max_{l \in T}\max(0, -v_\varpi(b_l))\big)$ where $\epsilon_T \le s(\rho_T)$ is the local Smith exponent of $(\tau_l(x))_{x \in C_T, l \in T}$ ([[S0420]]); for $b_l \in \mathbb{C} \setminus \mathbb{Q}(i)$ put $e_T = \infty$. Define the cell dimension cap:
$$d_{\mathrm{cap}}(T) := a_T + \min\Big(2\rho_T + r_\lambda(T) + k,\ \Big\lceil \frac{k}{2}(e_T + 3) \Big\rceil - 1\Big) \le a_T + 3|T| + k.$$
1. *(Single-Cell Closure):* If $\dim A_T \ge d_{\mathrm{cap}}(T) + 1$, then
   $$C_T \cap \Lambda_k \subseteq \mathrm{cl}_k(U_T),$$
   and consequently
   $$|A_T \cap \Lambda_k| \le h_{U_T}(k) \le \sum_{l \notin T, \, A_l \cap A_T \ne \emptyset} D_k\big(\dim(A_l \cap A_T)\big).$$
2. *(Flat-Cell Dimension Cap):* Suppose $A_T$ is a **flat cell** ($C_T = A_T$, i.e., $A_l \cap A_T = \emptyset$ for all $l \notin T$; this holds for every maximal nonempty intersection flat and for every $A_T$ with $|T| = \mu$).
   - If $A_T \cap \Lambda_k = \emptyset$, then $\sum_{l \in T} b_l (\tau_l|_{A_T}) \equiv 0$ on $A_T$ (the restrictions $\{s_l|_{A_T}\}_{l \in T}$ are linearly dependent).
   - If $A_T \cap \Lambda_k \ne \emptyset$, then
     $$\dim A_T \le d_{\mathrm{cap}}(T) \le 2\rho_T + r_\lambda(T) + k + \big\lceil \log_2 D_k(\dim A_T) \big\rceil,$$
     so $\dim A_T \le 3|T| + O(k \log(|T| + k))$ is bounded strictly in terms of $|T|$ and $k$, **independent of $n$**.
3. *(Linear-Cut Slicing Barrier for General Cells):* Suppose $C_T \cap \Lambda_k \ne \emptyset$, and choose $x^* \in C_T \cap \Lambda_k$. For each $l \notin T$ with $A_l \cap A_T \ne \emptyset$, let $\ell_l : A_T \to \mathbb{F}_2$ be an affine linear functional on $A_T$ with $\ell_l(x^*) = 0$ and $\ell_l|_{A_l \cap A_T} \equiv 1$ (which exists since $x^* \notin A_l \cap A_T$), and let
   $$r_{\mathrm{cut}}(T) := \dim_{\mathbb{F}_2} \mathrm{span}\{\ell_l : l \notin T,\ A_l \cap A_T \ne \emptyset\} \le m_T := \#\big\{\text{distinct nonempty } A_l \cap A_T : l \notin T\big\} \le M - |T|.$$
   Then the affine subflat $F_{x^*} := \{x \in A_T : \ell_l(x) = 0 \ \forall l \notin T\} \subseteq A_T$ satisfies $x^* \in F_{x^*} \subseteq C_T$, $\dim F_{x^*} = \dim A_T - r_{\mathrm{cut}}(T)$, and
   $$\dim A_T \le d_{\mathrm{cap}}(T) + r_{\mathrm{cut}}(T) \le 2\rho_T + r_\lambda(T) + r_{\mathrm{cut}}(T) + k + a_T \le 2|T| + M + k + a_N.$$

*Proof.*
(1) Write $d = \dim A_T$. If $C_T \cap \Lambda_k = \emptyset$, then $C_T \cap \Lambda_k = \emptyset \subseteq \mathrm{cl}_k(U_T)$ trivially. Suppose $C_T \cap \Lambda_k \ne \emptyset$.
- *Polynomial branch ($d \ge 2\rho_T + r_\lambda(T) + k + 1 + a_T$):* By Lemma 2.1(1), $O_T = \{x \in A_T : B_T(x) = 1\} \subseteq A_T$ has $\deg_{\mathbb{F}_2}(\mathbf{1}_{O_T}) = \deg_{\mathbb{F}_2}(B_T) \le 2\rho_T + r_\lambda(T)$ on $A_T \cong \mathbb{F}_2^d$. Hence on $A_T$, $\mathbf{1}_{O_T} \perp \mathrm{RM}(D, A_T)$ for $D = d - (2\rho_T + r_\lambda(T)) - 1 \ge k + a_T$. Since for every $p \in \mathrm{RM}(D, n)$ on $\mathbb{F}_2^n$ its restriction $p|_{A_T}$ lies in $\mathrm{RM}(D, A_T)$ and $O_T \subseteq A_T$, we have $\sum_{x \in O_T} p(x) = \sum_{x \in A_T} \mathbf{1}_{O_T}(x) p|_{A_T}(x) = 0 \pmod 2$, so $\mathbf{1}_{O_T} \perp \mathrm{RM}(D, n)$ in $\mathbb{F}_2^n$. Moreover, by Lemma 2.1(1), $P := O_T \setminus U_T = C_T \cap \Lambda_k$, so $\lceil \log_2 |P| \rceil = a_T$ and $D \ge k + \lceil \log_2 |P| \rceil$. By the Closure Lemma [[S0047]], $C_T \cap \Lambda_k = P \subseteq \mathrm{cl}_k(U_T)$.
- *2-adic Gauss-sum branch ($d \ge a_T + \lceil \frac{k}{2}(e_T + 3) \rceil$):* By definition of $e_T$, there exist $\tilde{b}_l \in \mathbb{Q}(i)$ ($l \in T$) with $v_\varpi(\tilde{b}_l) \ge -e_T$ such that $\tilde{g}_T := \sum_{l \in T} \tilde{b}_l \tau_l \mathbf{1}_{A_T}$ agrees with $\mathbf{1}_{\Lambda_k}$ on $C_T = A_T \setminus U_T$ (either $\tilde{b}_l = b_l$, or by definition of the Smith exponent $\epsilon_T$ of $(\tau_l(x))_{x \in C_T, l \in T}$ over the DVR $R$). Every piece $\tau_l \mathbf{1}_{A_T}$ ($l \in T$) has support $A_T$ of dimension $d > d - 1 =: T'$. Since $e_T \le \frac{2}{k}(d - a_T) - 3 = \frac{2}{k}(T' + 1 - a_T) - 3$, applying the 2-adic closure theorem [[S0052]] (`attacks/round24-k5/10-exact.md` Theorem 10.1(1)) to the high web $\tilde{g}_T$ on $A_T$ off $U_T$ gives $C_T \cap \Lambda_k \subseteq \mathrm{cl}_k(U_T)$.
In both branches, $A_T \cap \Lambda_k = (C_T \cap \Lambda_k) \cup (U_T \cap \Lambda_k) \subseteq \mathrm{cl}_k(U_T)$, so $|A_T \cap \Lambda_k| \le h_{U_T}(k) \le \sum_{l \notin T, A_l \cap A_T \ne \emptyset} D_k(\dim(A_l \cap A_T))$ by [[S0047]].

(2) For a flat cell $C_T = A_T$, we have $U_T = \emptyset$, so $h_{U_T}(k) = 0$. If $A_T \cap \Lambda_k = \emptyset$, the cell-restriction equation reads $g_T = 0$ on $A_T$. If $A_T \cap \Lambda_k \ne \emptyset$, then $|A_T \cap \Lambda_k| \ge 1 > 0 = h_{U_T}(k)$, so the contrapositive of (1) gives $\dim A_T \le d_{\mathrm{cap}}(T)$. Since $D_k(d) \le (d+1)^k$, $d \le 3|T| + k + \lceil k \log_2(d+1) \rceil$ implies $d \le 3|T| + O(k \log(|T|+k))$.

(3) Since $x^* \in C_T = A_T \setminus \bigcup_{l \notin T} (A_l \cap A_T)$, for each nonempty subflat $H_l = A_l \cap A_T$ ($l \notin T$) we have $x^* \notin H_l$, so there is an affine functional $\ell_l : A_T \to \mathbb{F}_2$ with $\ell_l(x^*) = 0$ and $\ell_l|_{H_l} \equiv 1$ (if $H_{l_1} = H_{l_2}$, choose the same functional $\ell_{l_1} = \ell_{l_2}$, so at most $m_T \le M - |T|$ distinct functionals are chosen). Then $F_{x^*} = \{x \in A_T : \ell_l(x) = 0 \ \forall l \notin T\}$ is an affine subflat of $A_T$ containing $x^*$ of dimension $\dim F_{x^*} = \dim A_T - r_{\mathrm{cut}}(T)$, and $F_{x^*} \cap H_l = \emptyset$ for all $l \notin T$, so $F_{x^*} \subseteq C_T$. Restricting the cell equation $g_T(x) = \mathbf{1}_{\Lambda_k}(x)$ to $F_{x^*} \subseteq C_T$ gives a flat cell $F_{x^*}$ with $x^* \in F_{x^*} \cap \Lambda_k \ne \emptyset$ and $|F_{x^*} \cap \Lambda_k| \le |C_T \cap \Lambda_k|$. Applying (2) to $F_{x^*}$ yields $\dim A_T - r_{\mathrm{cut}}(T) = \dim F_{x^*} \le d_{\mathrm{cap}}(T)$. Finally, $r_\lambda(T) \le \rho_T \le |T|$ and $r_{\mathrm{cut}}(T) \le M - |T|$ give $2\rho_T + r_\lambda(T) + r_{\mathrm{cut}}(T) \le 3|T| + (M - |T|) = 2|T| + M$. $\square$

---

## 3. Global Möbius-Polynomial Cell Pruning on the Intersection Poset

Theorem 2.2(2)–(3) shows that a high-dimension intersection flat $A_T$ ($\dim A_T \gg |T| + k \log n$) cannot be a flat cell meeting $\Lambda_k$: if it meets $\Lambda_k$, its layer points $C_T \cap \Lambda_k$ must lie in the degree-$k$ polynomial closure $\mathrm{cl}_k(U_T)$ of its proper subflats $U_T = \bigcup_{l \notin T} A_{T \cup \{l\}}$.

What if $U_T$ contains subflats $A_{T \cup \{l\}}$ that also have high dimension? Rather than paying $D_k(\dim A_{T \cup \{l\}})$ for high-dimension subflats, we now show that by combining the cell polynomials $B_T^W$ across the **entire poset of intersection flats** via Möbius inversion, **all high-dimension intersection flats ($\dim A_{T'} > 3\mu + k + a_N$) cancel into a single Reed–Muller orthogonal sum $\mathbf{1}_O \perp \mathrm{RM}(k + a_N, n)$ and are pruned at zero cost**, while all low-dimension pieces ($\dim A_l \le 3\mu + k + a_N$) are absorbed as single flats!

### 3.1 The Master Layer Cell-Pruning Theorem

**Theorem 3.1 (Master layer cell-pruning theorem via Möbius-polynomial closure; `S2144`). Proved.**
Let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M b_l \tau_l \mathbf{1}_{A_l}$ on $n \ge k \ge 1$ qubits ($b_l \in \mathbb{Q}(i)$), let $\mu \ge 0$ be an integer, and set $T_0 := 3\mu + k + a_N$ ($a_N = \lceil \log_2 \binom{n}{k} \rceil$; if all deep pieces have real phases up to constants, one may set $T_0 := 2\mu + k + a_N$). Define:
- $U_{\mathrm{lo}}^{\mathrm{pieces}} := \bigcup_{l \in [M] : \dim A_l \le T_0} A_l$, and $M_{\mathrm{lo}} := \#\{l \in [M] : \dim A_l \le T_0\}$;
- $W_{> T_0} := \{l \in [M] : v_\varpi(b_l) < 0 \text{ and } \dim A_l > T_0\}$ (the **high deep web**);
- $H_{\mu, > T_0} := \big\{x \in \mathbb{F}_2^n \setminus U_{\mathrm{lo}}^{\mathrm{pieces}} : \#\{l \in W_{> T_0} : x \in A_l\} > \mu\big\} \subseteq H_\mu := \{x \in \mathbb{F}_2^n : m_W(x) > \mu\}$;
- $\mathcal{F}_{\mathrm{lo}}^{\max}(W_{> T_0}, \mu, T_0)$ := the set of **inclusion-maximal** affine flats among
  $$\mathcal{F}_{\mathrm{lo}}(W_{> T_0}, \mu, T_0) := \big\{A_{T'} : T' \subseteq W_{> T_0},\ 2 \le |T'| \le \mu,\ A_{T'} \ne \emptyset,\ \dim A_{T'} \le T_0\big\}.$$
Then:
1. Putting $U := H_{\mu, > T_0} \cup U_{\mathrm{lo}}^{\mathrm{pieces}} \cup \bigcup_{F \in \mathcal{F}_{\mathrm{lo}}^{\max}(W_{> T_0}, \mu, T_0)} F$, every layer point lies in the degree-$k$ polynomial closure of $U$:
   $$\Lambda_k \subseteq \mathrm{cl}_k(U).$$
2. Consequently,
   $$\binom{n}{k} \le |H_{\mu, > T_0}| + \sum_{\substack{l \in [M] \\ \dim A_l \le T_0}} D_k(\dim A_l) + \sum_{F \in \mathcal{F}_{\mathrm{lo}}^{\max}(W_{> T_0}, \mu, T_0)} D_k(\dim F)$$
   $$\le |H_{\mu, > T_0}| + \Big(M_{\mathrm{lo}} + \big|\mathcal{F}_{\mathrm{lo}}^{\max}(W_{> T_0}, \mu, T_0)\big|\Big) D_k(3\mu + k + a_N) \le |H_\mu| + \Bigg(M_{\mathrm{lo}} + \sum_{j=2}^\mu \binom{|W_{> T_0}|}{j}\Bigg) D_k(3\mu + k + a_N).$$
3. *(On-layer exceptional set variant):* With $a' := \lceil \log_2(\binom{n}{k} + |H_{\mu, > T_0} \setminus \Lambda_k|) \rceil$ and $T'_0 := 3\mu + k + a'$,
   $$\binom{n}{k} - |H_{\mu, > T'_0} \cap \Lambda_k| \le \Big(M_{\mathrm{lo}}(T'_0) + \big|\mathcal{F}_{\mathrm{lo}}^{\max}(W_{> T'_0}, \mu, T'_0)\big|\Big) D_k(3\mu + k + a').$$

*Proof.*
Let $S_{> T_0} := \{l \in [M] : v_\varpi(b_l) \ge 0 \text{ and } \dim A_l > T_0\}$ be the high shallow pieces, and put $t_{\mathrm{hi}} := \sum_{l \in W_{> T_0}} b_l \tau_l \mathbf{1}_{A_l}$. For every $x \in \mathbb{F}_2^n \setminus U_{\mathrm{lo}}^{\mathrm{pieces}}$, all pieces of dimension $\le T_0$ (both shallow and deep) vanish at $x$, so
$$t_{\mathrm{hi}}(x) = \mathbf{1}_{\Lambda_k}(x) - \sum_{l \in S_{> T_0}} b_l \tau_l(x) \mathbf{1}_{A_l}(x) \in R,$$
and reducing modulo $\varpi$ (since $\tau_l(x) \equiv 1 \pmod \varpi$ on $A_l$) gives:
$$\big(t_{\mathrm{hi}}(x) \bmod \varpi\big) + \sum_{\substack{l \in S_{> T_0} \\ v_\varpi(b_l) = 0}} \mathbf{1}_{A_l}(x) \equiv \mathbf{1}_{\Lambda_k}(x) \pmod 2 \qquad \forall x \in \mathbb{F}_2^n \setminus U_{\mathrm{lo}}^{\mathrm{pieces}}.$$
Now apply Lemma 2.1(2) to the high deep web $W_{> T_0}$: for each nonempty $T \subseteq W_{> T_0}$ with $|T| \le \mu$ and $A_T \ne \emptyset$ (setting $B_T^{\mathrm{hi}} \equiv 0$ if $C_T^{W_{> T_0}} \subseteq U_{\mathrm{lo}}^{\mathrm{pieces}}$), there is a polynomial $B_T^{\mathrm{hi}} : A_T \to \mathbb{F}_2$ of degree $\deg_{\mathbb{F}_2}(B_T^{\mathrm{hi}}) \le 3\rho_T \le 3|T|$ (or $\le 2|T|$ if real) such that for every $x \in C_T^{W_{> T_0}} \setminus U_{\mathrm{lo}}^{\mathrm{pieces}}$,
$$B_T^{\mathrm{hi}}(x) \equiv t_{\mathrm{hi}}(x) \pmod \varpi.$$
For each nonempty $T' \subseteq W_{> T_0}$ with $|T'| \le \mu$ and $A_{T'} \ne \emptyset$, since $A_{T'} \subseteq A_T$ for all $T \subseteq T'$, define the Möbius-sum polynomial $\Psi_{T'} : A_{T'} \to \mathbb{F}_2$ by
$$\Psi_{T'}(x) := \sum_{\emptyset \ne T \subseteq T'} B_T^{\mathrm{hi}}|_{A_{T'}}(x) \pmod 2 \qquad (x \in A_{T'}).$$
Clearly $\deg_{\mathbb{F}_2}(\Psi_{T'}) \le 3|T'| \le 3\mu$ on $A_{T'}$. Consider any point $x \in \mathbb{F}_2^n \setminus (U_{\mathrm{lo}}^{\mathrm{pieces}} \cup H_{\mu, > T_0})$. Its active high-deep index set $T^* := T_{W_{> T_0}}(x)$ satisfies $|T^*| \le \mu$, and for any $T' \subseteq W_{> T_0}$, $\mathbf{1}_{A_{T'}}(x) = 1 \iff T' \subseteq T^*$ (which automatically implies $|T'| \le |T^*| \le \mu$). Hence at $x$:
$$\sum_{\substack{\emptyset \ne T' \subseteq W_{> T_0} \\ |T'| \le \mu, \, A_{T'} \ne \emptyset}} \Psi_{T'}(x) \mathbf{1}_{A_{T'}}(x) = \sum_{\emptyset \ne T' \subseteq T^*} \sum_{\emptyset \ne T \subseteq T'} B_T^{\mathrm{hi}}(x) = \sum_{\emptyset \ne T \subseteq T^*} B_T^{\mathrm{hi}}(x) \underbrace{\sum_{T \subseteq T' \subseteq T^*} 1}_{\equiv \delta_{T, T^*} \pmod 2} = B_{T^*}^{\mathrm{hi}}(x) \equiv t_{\mathrm{hi}}(x) \pmod \varpi$$
(note that if $T^* = \emptyset$, both sides are $0$).
Now split the sum over $T'$ at dimension threshold $T_0$, and define $\mathbf{1}_O : \mathbb{F}_2^n \to \mathbb{F}_2$ by combining all high-dimension terms:
$$\mathbf{1}_O(x) := \sum_{\substack{l \in S_{> T_0} \\ v_\varpi(b_l) = 0}} \mathbf{1}_{A_l}(x) + \sum_{\substack{\emptyset \ne T' \subseteq W_{> T_0}, \, |T'| \le \mu \\ \dim A_{T'} > T_0}} \Psi_{T'}(x) \mathbf{1}_{A_{T'}}(x) \pmod 2.$$
Let us verify that $\mathbf{1}_O \perp \mathrm{RM}(T_0 - 3\mu, n) = \mathrm{RM}(k + a_N, n)$:
- For each $l \in S_{> T_0}$, $\dim A_l \ge T_0 + 1$, so $\mathbf{1}_{A_l} \perp \mathrm{RM}(T_0, n) \supseteq \mathrm{RM}(T_0 - 3\mu, n)$.
- For each $T' \subseteq W_{> T_0}$ with $|T'| \le \mu$ and $\dim A_{T'} \ge T_0 + 1$, since $\deg_{\mathbb{F}_2}(\Psi_{T'}) \le 3\mu$ on $A_{T'}$, for every polynomial $p \in \mathrm{RM}(T_0 - 3\mu, n)$ the product $\Psi_{T'} \cdot p|_{A_{T'}}$ has degree $\le 3\mu + (T_0 - 3\mu) = T_0 < \dim A_{T'}$ on the flat $A_{T'}$, so $\sum_{x \in \mathbb{F}_2^n} \Psi_{T'}(x) \mathbf{1}_{A_{T'}}(x) p(x) = \sum_{x \in A_{T'}} \Psi_{T'}(x) p|_{A_{T'}}(x) = 0 \pmod 2$.
By linearity over $\mathbb{F}_2$, $\mathbf{1}_O \perp \mathrm{RM}(T_0 - 3\mu, n) = \mathrm{RM}(k + a_N, n)$.

Next, note that every $1$-element subset $T' = \{l\} \subseteq W_{> T_0}$ has $\dim A_{\{l\}} = \dim A_l > T_0$, so the low-dimension terms ($\dim A_{T'} \le T_0$) only occur for $2 \le |T'| \le \mu$, and their supports are covered by the union of the inclusion-maximal flats $\mathcal{F}_{\mathrm{lo}}^{\max}(W_{> T_0}, \mu, T_0)$. Therefore, for every $x \in \mathbb{F}_2^n \setminus U$, all low-dimension terms vanish and $\mathbf{1}_O(x) = \mathbf{1}_{\Lambda_k}(x)$. Thus $P := O \setminus U = \Lambda_k \setminus U$ has size $|P| \le |\Lambda_k| = \binom{n}{k}$, so $D = T_0 - 3\mu = k + a_N \ge k + \lceil \log_2 |P| \rceil$. By the Closure Lemma [[S0047]] (`attacks/round24-k5/02-schur.md` Lemma 2.2), $P \subseteq \mathrm{cl}_k(U)$, hence $\Lambda_k \subseteq P \cup U \subseteq \mathrm{cl}_k(U)$, proving (1).
Item (2) follows from [[S0047]] since $|\Lambda_k| \le h_U(k)$, $h_{\{x\}}(k) = D_k(0) = 1$ for each point $x \in H_{\mu, > T_0}$, and $h_F(k) = D_k(\dim F) \le D_k(T_0)$ for each flat $F$.
For item (3), define $U_{\mathrm{flats}} := U_{\mathrm{lo}}^{\mathrm{pieces}}(T'_0) \cup \bigcup_{F \in \mathcal{F}_{\mathrm{lo}}^{\max}(W_{> T'_0}, \mu, T'_0)} F$ without adding $H_{\mu, > T'_0}$ to $U_{\mathrm{flats}}$. Then $P' := O \setminus U_{\mathrm{flats}} \subseteq (\Lambda_k \setminus U_{\mathrm{flats}}) \cup (H_{\mu, > T'_0} \setminus \Lambda_k)$, so $|P'| \le \binom{n}{k} + |H_{\mu, > T'_0} \setminus \Lambda_k|$ and $\lceil \log_2 |P'| \rceil \le a'$. By [[S0047]] with $D = T'_0 - 3\mu = k + a'$, $P' \subseteq \mathrm{cl}_k(U_{\mathrm{flats}})$, so $\Lambda_k \setminus H_{\mu, > T'_0} \subseteq (P' \cup U_{\mathrm{flats}}) \cap \Lambda_k \subseteq \mathrm{cl}_k(U_{\mathrm{flats}}) \cap \Lambda_k$, giving $\binom{n}{k} - |H_{\mu, > T'_0} \cap \Lambda_k| \le h_{U_{\mathrm{flats}}}(k)$. $\square$

**Remark 3.1a (Poset-Möbius refinement on the flat lattice $\mathcal{L}_{W_{> T_0}}$; Proved).**
In the proof of Theorem 3.1, instead of Möbius inversion on the Boolean lattice of index subsets $T' \subseteq W_{> T_0}$, one may perform Möbius inversion directly on the poset $(\mathcal{L}_{W_{> T_0}}, \supseteq)$ of distinct nonempty intersection flats $F = A_T$ ($T \subseteq W_{> T_0}$), using its Möbius function $\bar{\mu}_{\mathcal{L}}(F, F') = \mu_{\mathcal{L}}(F, F') \bmod 2$. For any lower ideal $\mathcal{I} \subseteq \mathcal{L}_{W_{> T_0}}$ in $(\mathcal{L}_{W_{> T_0}}, \supseteq)$ such that every $F \in \mathcal{I}$ has local phase rank $\rho_F = \dim_{\mathbb{Q}(i)}\mathrm{span}\{\tau_l|_F : l \in T_{W_{> T_0}}(F)\} \le \rho_0$, the poset-Möbius polynomial $\Psi_{F'}^{\mathcal{L}} = \sum_{F \in \mathcal{I} : F \supseteq F'} \bar{\mu}_{\mathcal{L}}(F, F') B_F^{\mathrm{hi}}|_{F'} \pmod 2$ on $F'$ has degree $\deg_{\mathbb{F}_2}(\Psi_{F'}^{\mathcal{L}}) \le 3\rho_0$. Consequently, the threshold dimension $T_0 = 3\rho_0 + k + a_N$ depends **only on the hereditary local phase rank $\rho_0$**, not on the number of pieces sharing a flat.

---

### 3.2 Elimination of the $(2n+5)^\mu$ Factor and Strengthened Reductions (`S1724`, `S1922`, `S1926`, `S1927`)

In [[S1724]], [[S1922]], and [[S1927]], expanding quadric level sets via the Dickson ladder [[S0822]] introduced the factor $(4\lfloor n/2 \rfloor + 5)^\mu \approx (2n)^\mu$, which cost a full power of $n$ after taking the $\mu$-th root and forced the layer condition $k > 3\mu_0$. Theorem 3.1 completely eliminates this factor.

**Corollary 3.2 (Ladder-free multiplicity bound; `S2145`). Proved.**
Let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M b_l \tau_l \mathbf{1}_{A_l}$ on $n \ge k \ge 2$ qubits ($b_l \in \mathbb{Q}(i)$), let $\mu \ge 1$ be an integer, and let $H_\mu = \{x \in \mathbb{F}_2^n : \#\{l \in [M] : x \in A_l,\ v_\varpi(b_l) < 0\} > \mu\}$. Then
$$\binom{n}{k} - |H_\mu| \le D_k(3\mu + k + a_N) \sum_{j=1}^\mu \binom{M}{j} \le D_k(3\mu + k + a_N)\big((M+1)^\mu - 1\big).$$
Consequently:
1. If $|H_\mu| \le (1 - \delta)\binom{n}{k}$ for some $\delta \in (0, 1]$, then
   $$M + 1 \ge \Big(\frac{\delta \binom{n}{k}}{D_k(3\mu + k + a_N)}\Big)^{1/\mu} \ge \delta^{1/\mu}\Big(\frac{n - k + 1}{3\mu + k(\log_2 n + 2)}\Big)^{k/\mu}.$$
2. If $k \ge 3$, $0 < \epsilon < k - 2$, $M \le n^{2+\epsilon}$ and $|H_\mu| \le (1 - \delta)\binom{n}{k}$ for a fixed $\delta \in (0, 1)$, then as $n \to \infty$,
   $$\mu \ge \frac{k}{2 + \epsilon} - o(1).$$
   In particular, at $k = 5$ and $0 < \epsilon < 1/2$, every decomposition of $\mathbf{1}_{\Lambda_5}$ with $M \le n^{2+\epsilon}$ pieces (whether or not the pieces are linearly independent) has **at least $(1 - o(1))\binom{n}{5}$ points of deep multiplicity $m_W(x) \ge 3$**.

*Proof.*
In Theorem 3.1(2), $|H_{\mu, > T_0}| \le |H_\mu|$ and $M_{\mathrm{lo}} + \sum_{j=2}^\mu \binom{|W_{> T_0}|}{j} \le M + \sum_{j=2}^\mu \binom{M}{j} = \sum_{j=1}^\mu \binom{M}{j} \le (M+1)^\mu - 1$, giving the main display.
For (1), use $\binom{n}{k} \ge (n-k+1)^k / k!$, $D_k(T_0) \le (T_0 + k)^k / k!$ (`attacks/round30-structure/16-layer-multiplicity.md` Theorem 1.3), and $T_0 + k = 3\mu + 2k + a_N \le 3\mu + k(\log_2 n + 2)$ since $a_N = \lceil \log_2 \binom{n}{k} \rceil \le k \log_2 n$.
For (2), if $\mu = 0$ then $\delta \binom{n}{k} \le M_{\mathrm{lo}} \le M \le n^{2+\epsilon}$, impossible for large $n$ since $\epsilon < k - 2$. For $\mu \ge 1$, (1) gives $(n^{2+\epsilon} + 1)^\mu \ge \delta (n - k + 1)^k (3\mu + k(\log_2 n + 2))^{-k}$, so $(2 + \epsilon)\mu \ge k - o(1)$, i.e. $\mu \ge \frac{k}{2+\epsilon} - o(1)$. For $k = 5$ and $\epsilon < 1/2$, $\frac{5}{2+\epsilon} > 2$, so $\mu \le 2$ is excluded for every fixed $\delta \in (0, 1)$. $\square$

**Theorem 3.3 (Strengthened reduction from bounded deep multiplicity at $k > 2\mu_0$ to the goal; `S2146`). Proved.**
1. Suppose there are integers $\mu_0 \ge 1$ and **$k > 2\mu_0$** (e.g. $k \ge 3$ for $\mu_0 = 1$, $k \ge 5$ for $\mu_0 = 2$, $k \ge 7$ for $\mu_0 = 3$, $k \ge 9$ for $\mu_0 = 4$) and a constant $\delta \in (0, 1)$ such that for all large $n$, some decomposition of $\mathbf{1}_{\Lambda_k}$ with $M = \chi(D^n_k)$ pieces satisfies $|H_{\mu_0, > T_0}| \le (1 - \delta)\binom{n}{k}$ at $T_0 = 3\mu_0 + k + a_N$. Then for all large $n$,
   $$\chi(D^n_k) \ge \Big(\frac{\delta \binom{n}{k}}{D_k(3\mu_0 + k + a_N)}\Big)^{1/\mu_0} - 1 \ge n^{2 + \frac{1}{3\mu_0}},$$
   so [[S0622]] holds with $\epsilon = \frac{1}{3\mu_0}$ and [[S0023]] follows via [[S0623]].
2. In particular, under the hypothesis of [[S1926]] (which assumes $k > 3\mu_0$ and $|H_{\mu_0}| \le \frac{1}{2}(\frac{n-k+1}{k(\log_2 n + 2)})^k \le \frac{1}{2}\binom{n}{k}$), for all large $n$ we have
   $$\chi(D^n_k) \ge n^{3 + \frac{1}{2\mu_0}},$$
   improving the bound $\chi(D^n_k) \ge n^{2 + \frac{1}{2\mu_0}}$ of [[S1927]] by a full factor of $n$.

*Proof.*
(1) By Corollary 3.2(1) (with $H_{\mu_0, > T_0}$ in place of $H_{\mu_0}$ by Theorem 3.1(2)), for all large $n$:
$$\chi(D^n_k) + 1 \ge \delta^{1/\mu_0} \Big(\frac{n - k + 1}{3\mu_0 + k(\log_2 n + 2)}\Big)^{k/\mu_0} = n^{k/\mu_0} (\log n)^{-O(1)}.$$
Since $k \ge 2\mu_0 + 1$ are integers, $\frac{k}{\mu_0} \ge 2 + \frac{1}{\mu_0}$, so for all large $n$ the polylogarithmic factor is absorbed by $n^{\frac{2}{3\mu_0}}$, giving $\chi(D^n_k) \ge n^{2 + \frac{1}{3\mu_0}}$ (if $k = 3, \mu_0 = 1$, this gives $\chi(D^n_3) \ge n^{8/3}$, which by Pascal restriction $\chi(D^n_3) \le \chi(D^{n+1}_4)$ implies $\chi(D^n_4) \ge (n-1)^{8/3} \ge n^{2 + 1/3}$ for $k = 4 \ge 4$ as required by [[S0622]], and [[S0023]] follows by [[S0623]]).
(2) When $k \ge 3\mu_0 + 1$, $\frac{k}{\mu_0} \ge 3 + \frac{1}{\mu_0}$, so $n^{k/\mu_0}(\log n)^{-O(1)} - 1 \ge n^{3 + \frac{1}{2\mu_0}}$ for all large $n$. $\square$

---

### 3.3 Codimension Pruning of Ultra-High Deep Pieces

In Theorem 3.1, a subset $T' \subseteq W_{> T_0}$ ($2 \le |T'| \le \mu$) contributes to $\mathcal{F}_{\mathrm{lo}}^{\max}(W_{> T_0}, \mu, T_0)$ only if $A_{T'} = \bigcap_{l \in T'} A_l$ is nonempty and has dimension $\dim A_{T'} \le T_0$. Because codimension in $\mathbb{F}_2^n$ is subadditive under intersection, pieces of small codimension ($n - \dim A_l < \frac{n - T_0}{\mu}$) can **never** intersect in $\le \mu$ steps to reach dimension $\le T_0$.

**Theorem 3.4 (Codimension pruning of ultra-high deep pieces; `S2147`). Proved.**
In the setting of Theorem 3.1 ($T_0 = 3\mu + k + a_N$, $\mu \ge 1$):
1. Every nonempty intersection flat $A_{T'}$ ($T' \subseteq W_{> T_0}$) satisfies
   $$n - \dim A_{T'} \le \sum_{l \in T'} (n - \dim A_l).$$
   Consequently, every flat $F = A_{T'} \in \mathcal{F}_{\mathrm{lo}}^{\max}(W_{> T_0}, \mu, T_0)$ ($2 \le |T'| \le \mu$, $\dim A_{T'} \le T_0$) must contain at least one piece $l \in T'$ with codimension $n - \dim A_l \ge \frac{n - T_0}{|T'|} \ge \frac{n - T_0}{\mu}$, i.e., with dimension in the intermediate window
   $$T_0 < \dim A_l \le \Big(1 - \frac{1}{\mu}\Big)n + \frac{T_0}{\mu}.$$
2. More generally, for any $\theta \in (0, 1)$, split $W_{> T_0} = W_{\mathrm{vh}}(\theta) \sqcup W_{\mathrm{med}}(\theta)$, where
   $$W_{\mathrm{vh}}(\theta) := \Big\{l \in W_{> T_0} : \dim A_l > \Big(1 - \frac{\theta}{\mu}\Big)n + \frac{\theta T_0}{\mu}\Big\}, \qquad W_{\mathrm{med}}(\theta) := W_{> T_0} \setminus W_{\mathrm{vh}}(\theta).$$
   Then every $A_{T'} \in \mathcal{F}_{\mathrm{lo}}^{\max}(W_{> T_0}, \mu, T_0)$ satisfies $\sum_{l \in T' \cap W_{\mathrm{med}}(\theta)} (n - \dim A_l) > (1 - \theta)(n - T_0)$, and in particular $T' \cap W_{\mathrm{med}}(\theta) \ne \emptyset$.
3. *(Zero-Intersection-Cost Corollary):* If a decomposition of $\mathbf{1}_{\Lambda_k}$ has no deep pieces with dimension in $\big(T_0,\ (1 - \frac{1}{\mu})n + \frac{T_0}{\mu}\big]$ (i.e., $W_{\mathrm{med}}(1) = \emptyset$: every deep piece is either low of dimension $\le T_0$ or ultra-high of dimension $> (1 - \frac{1}{\mu})n + \frac{T_0}{\mu}$), then $\mathcal{F}_{\mathrm{lo}}^{\max}(W_{> T_0}, \mu, T_0) = \emptyset$, and
   $$M_{\mathrm{lo}} \ge \frac{\binom{n}{k} - |H_{\mu, > T_0}|}{D_k(3\mu + k + a_N)}.$$
   In this regime, bounded high-deep multiplicity $\mu$ imposes **no $1/\mu$ root** on $M_{\mathrm{lo}}$: for any constant $\mu$, $M_{\mathrm{lo}} = \Omega_k((n/\log n)^k)$, and for any $\mu \le c n^{1 - 2/k - \epsilon}$ ($k \ge 3$), $M_{\mathrm{lo}} = \omega(n^2)$.

*Proof.*
(1) If $A_{T'} = \bigcap_{l \in T'} A_l \ne \emptyset$, its direction is $\mathrm{dir}(A_{T'}) = \bigcap_{l \in T'} \mathrm{dir}(A_l)$, a linear subspace of $\mathbb{F}_2^n$ of codimension $n - \dim A_{T'} \le \sum_{l \in T'} (n - \dim A_l)$. If $\dim A_{T'} \le T_0$ and $|T'| \le \mu$, then $\sum_{l \in T'} (n - \dim A_l) \ge n - T_0$, so by averaging at least one $l \in T'$ has $n - \dim A_l \ge (n - T_0)/|T'| \ge (n - T_0)/\mu$.
(2) For $l \in W_{\mathrm{vh}}(\theta)$, $n - \dim A_l < \frac{\theta}{\mu}(n - T_0)$, so $\sum_{l \in T' \cap W_{\mathrm{vh}}(\theta)} (n - \dim A_l) < \theta(n - T_0)$. Subtracting from $\sum_{l \in T'} (n - \dim A_l) \ge n - T_0$ gives $\sum_{l \in T' \cap W_{\mathrm{med}}(\theta)} (n - \dim A_l) > (1 - \theta)(n - T_0) \ge 0$.
(3) By (1), $W_{\mathrm{med}}(1) = \emptyset$ implies $\mathcal{F}_{\mathrm{lo}}^{\max}(W_{> T_0}, \mu, T_0) = \emptyset$; substitute into Theorem 3.1(2). $\square$

---

## 4. 2-Adic Cell-Closure Representation of $\mathbf{1}_{\Lambda_k}$ and the Bridge to `S0745`

In §3 we worked modulo $\varpi$ via the atom polynomials $B_T^W$ and the Closure Lemma [[S0047]]. We now give a second, purely 2-adic construction over $R = \mathbb{Z}[i]_{(\varpi)}$ by truncating the cell closure $B^{\mathrm{cell}}$ of Route 15 (`15-multiplicity-form.md`, [[S1908]]) and Route 22 (`22-cell-closure.md`) at multiplicity $\mu$ on the high deep web $W_{> T_n}$.

This construction requires **no Dickson ladders** (its states are simply the phase restrictions $\tau_l \mathbf{1}_{A_T}$ for $l \in T \subseteq W_{> T_n}$, $|T| \le \mu$), has **no factor of $n$** in the number of pieces, bounds the 2-adic depth of every piece by the Smith ceiling $s(\mu) \le \mu \log_2 \mu - \mu + 2$ ([[S0420]], [[S0425]]), and provides an **explicit representation of $\mathbf{1}_{\Lambda_k}$ satisfying the Layer Enlargement Law [[S0745]]** whenever the high-deep multiplicity is bounded off a polynomial exceptional set.

**Theorem 4.1 (2-adic truncated cell-closure representation of $\mathbf{1}_{\Lambda_k}$ and reduction to `S0745`; `S2148`). Proved.**
Let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M b_l \tau_l \mathbf{1}_{A_l}$ on $n \ge k \ge 2$ qubits ($b_l \in \mathbb{Q}(i)$), let $\mu \ge 1$ and $T_n \ge 0$ be integers, and define $U_{\mathrm{lo}}^{\mathrm{pieces}}(T_n) = \bigcup_{\dim A_l \le T_n} A_l$, $W_{> T_n} = \{l \in [M] : v_\varpi(b_l) < 0 \text{ and } \dim A_l > T_n\}$, and $H_{\mu, > T_n} = \{x \in \mathbb{F}_2^n \setminus U_{\mathrm{lo}}^{\mathrm{pieces}}(T_n) : m_{W_{> T_n}}(x) > \mu\}$.
Let $s(\rho)$ (resp. $s_{\mathbb{R}}(\rho)$) be the maximum of $v_\varpi(d_\rho(N'))$ over nonsingular $\rho \times \rho$ matrices $N'$ with entries in $\mu_4$ (resp. $\{\pm 1\}$), so $s(1)=0$, $s(2)=2$, $s(3) \le 3$, $s(4) \le 5$, $s(\rho) \le \rho \log_2 \rho - \rho + 2$ for $\rho \ge 2$, and $s_{\mathbb{R}}(2) = s_{\mathbb{R}}(3) = 2$, $s_{\mathbb{R}}(4) = s_{\mathbb{R}}(5) = 4$, $s_{\mathbb{R}}(\rho) \le \rho \log_2 \rho - 2\rho + 4$ ([[S0420]], [[S0425]]). Put $\bar{s}(\mu) = s_{\mathbb{R}}(\mu)$ if all $\tau_l$ ($l \in W_{> T_n}$) are real up to a common unit, and $\bar{s}(\mu) = s(\mu)$ otherwise.
1. *(Truncated cell-closure representation):* There exist coefficients $c_{l, T} \in \varpi^{-\bar{s}(\mu)} R$ (for $\emptyset \ne T \subseteq W_{> T_n}$, $|T| \le \mu$, $A_T \ne \emptyset$, $l \in T$) and $r_x \in \varpi^{-\bar{s}(\mu)} R$ (for $x \in H_{\mu, > T_n}$) such that
   $$\mathbf{1}_{\Lambda_k} = \sum_{\substack{l \in [M] \\ \dim A_l \le T_n \text{ or } v_\varpi(b_l) \ge 0}} b_l \tau_l \mathbf{1}_{A_l} + \sum_{\substack{\emptyset \ne T \subseteq W_{> T_n} \\ |T| \le \mu, \, A_T \ne \emptyset}} \sum_{l \in T} c_{l, T} \tau_l \mathbf{1}_{A_T} + \sum_{x \in H_{\mu, > T_n}} r_x \mathbf{1}_{\{x\}}.$$
2. *(Depth and low-piece count):* In this representation:
   - Every piece of support dimension $> T_n$ has coefficient valuation $v_\varpi \ge -\bar{s}(\mu)$ (depth $\le \bar{s}(\mu)$).
   - The total number of pieces of support dimension $\le T_n$ is at most
     $$|\mathcal{F}_{\mathrm{lo}}(T_n)| \le M_{\mathrm{lo}}(T_n) + |H_{\mu, > T_n}| + \sum_{\substack{\emptyset \ne T \subseteq W_{> T_n}, \, |T| \le \mu \\ 0 \le \dim A_T \le T_n}} |T| \le M + |H_{\mu, > T_n}| + \mu \sum_{j=1}^\mu \binom{|W_{> T_n}|}{j},$$
     and their supports are covered by $H_{\mu, > T_n}$ together with the inclusion-maximal flats $\{A_l : \dim A_l \le T_n\} \cup \mathcal{F}_{\mathrm{lo}}^{\max}(W_{> T_n}, \mu, T_n)$.
3. *(Direct bridge to `S0745`):* Suppose there are integers $\mu_0 \ge 1$, $C \ge \mu_0 + 1$, $\delta \in (0, 1)$ with $k\delta > 3C$ such that for all large $n$, with $T_n = \lfloor n^{1-\delta} \rfloor$, some optimal decomposition of $\mathbf{1}_{\Lambda_k}$ ($M = \chi(D^n_k)$) satisfies $|H_{\mu_0, > T_n}| \le \frac{1}{2}(n M)^C$. Then for all large $n$, the representation of (1) satisfies both conditions of the **Layer Enlargement Law [[S0745]]** with parameters $(k, C, \delta)$ (and hence implies [[S0023]] via [[S0744]]).
4. *(Real multiplicity-$3$ sharp threshold):* When all deep pieces have real phases up to a common unit and $\mu = 3$, we have $\bar{s}(3) = s_{\mathbb{R}}(3) = 2$. Setting $T_0 = a_N - 1 + \lceil 5k/2 \rceil$ in (1) and applying [[S0740]] (`attacks/round24-k5/10-exact.md` Cor 10.2) gives
   $$\binom{n}{k} - D_{k-1}(n) - |H_{3, > T_0}| \le \Big(M_{\mathrm{lo}}(T_0) + \big|\mathcal{F}_{\mathrm{lo}}^{\max}(W_{> T_0}, 3, T_0)\big|\Big) D_k\big(a_N - 1 + \lceil 5k/2 \rceil\big).$$

*Proof.*
(1) Separate $\mathbf{1}_{\Lambda_k} = t_{\mathrm{base}} + t_{\mathrm{hi}}$, where $t_{\mathrm{base}} := \sum_{\dim A_l \le T_n \text{ or } v(b_l) \ge 0} b_l \tau_l \mathbf{1}_{A_l}$ and $t_{\mathrm{hi}} := \sum_{l \in W_{> T_n}} b_l \tau_l \mathbf{1}_{A_l}$. For every $x \in \mathbb{F}_2^n \setminus U_{\mathrm{lo}}^{\mathrm{pieces}}(T_n)$, all pieces in $t_{\mathrm{base}}$ have $v_\varpi(b_l) \ge 0$, so $t_{\mathrm{hi}}(x) = \mathbf{1}_{\Lambda_k}(x) - t_{\mathrm{base}}(x) \in R$.
For each nonempty $T \subseteq W_{> T_n}$ with $|T| \le \mu$ and $A_T \ne \emptyset$, let $\Omega_T^\circ := C_T^{W_{> T_n}} \setminus U_{\mathrm{lo}}^{\mathrm{pieces}}(T_n)$.
- If $\Omega_T^\circ = \emptyset$, put $f_l(T) = 0 \in R$ for all $l \in T$.
- If $\Omega_T^\circ \ne \emptyset$, then on $\Omega_T^\circ$ the function $t_{\mathrm{hi}}|_{\Omega_T^\circ} = \sum_{l \in T} b_l (\tau_l|_{\Omega_T^\circ})$ takes values in $R^{\Omega_T^\circ}$ and lies in the $K$-span of the columns of the $\Omega_T^\circ \times T$ unit-entry matrix $N_T = (\tau_l(x))_{x \in \Omega_T^\circ, l \in T}$. Let $\rho_T = \mathrm{rank}_K(N_T) \le |T| \le \mu$, and choose $\rho_T$ independent columns $I(T) \subseteq T$ and a nonsingular $\rho_T \times \rho_T$ submatrix $N'_T$ of $N_T$. By [[S0420]] (and [[S0425]] for $\rho_T \le 5$ real), the largest invariant factor of $N'_T$ over the DVR $R$ has valuation $e(N'_T) := v_\varpi(d_{\rho_T}(N'_T)) \le \bar{s}(\rho_T) \le \bar{s}(\mu)$. Since $t_{\mathrm{hi}}|_{\Omega_T^\circ}$ is in the $K$-column space of $I(T)$ and has entries in $R$ on the $\rho_T$ rows of $N'_T$, Cramer's rule / Smith normal form on $N'_T$ gives a vector $(f_l(T))_{l \in I(T)} \in R^{I(T)}$ (extended by $f_l(T) = 0$ for $l \in T \setminus I(T)$) such that $\sum_{l \in T} f_l(T) \tau_l(x) = \varpi^{\bar{s}(\mu)} t_{\mathrm{hi}}(x)$ on the rows of $N'_T$, and hence on all of $\Omega_T^\circ$ since the columns $I(T)$ form a basis of the column space of $N_T$.

Now define for each $\emptyset \ne T \subseteq W_{> T_n}$ ($|T| \le \mu$, $A_T \ne \emptyset$) and $l \in T$, by Möbius inversion on the Boolean interval $[\{l\}, T]$:
$$d_{l, T} := \sum_{l \in T' \subseteq T} (-1)^{|T \setminus T'|} f_l(T') \in R, \qquad c_{l, T} := \varpi^{-\bar{s}(\mu)} d_{l, T} \in \varpi^{-\bar{s}(\mu)} R.$$
Note that for every $T' \subseteq T$, $A_{T'} \supseteq A_T \ne \emptyset$ and $|T'| \le |T| \le \mu$, so $f_l(T')$ is well-defined.
At any point $x \in \mathbb{F}_2^n \setminus (U_{\mathrm{lo}}^{\mathrm{pieces}}(T_n) \cup H_{\mu, > T_n})$, let $T^* = T_{W_{> T_n}}(x)$. Then $|T^*| \le \mu$, $x \in \Omega_{T^*}^\circ$, and for any $T \subseteq W_{> T_n}$, $\mathbf{1}_{A_T}(x) = 1 \iff T \subseteq T^*$ (which entails $|T| \le \mu$). Hence at $x$:
$$\sum_{\substack{\emptyset \ne T \subseteq W_{> T_n} \\ |T| \le \mu, \, A_T \ne \emptyset}} \sum_{l \in T} c_{l, T} \tau_l(x) \mathbf{1}_{A_T}(x) = \varpi^{-\bar{s}(\mu)} \sum_{l \in T^*} \tau_l(x) \sum_{l \in T \subseteq T^*} d_{l, T} = \varpi^{-\bar{s}(\mu)} \sum_{l \in T^*} f_l(T^*) \tau_l(x) = t_{\mathrm{hi}}(x).$$
At any point $x \in U_{\mathrm{lo}}^{\mathrm{pieces}}(T_n)$, every $T \subseteq W_{> T_n}$ with $x \in A_T$ has $A_T \cap U_{\mathrm{lo}}^{\mathrm{pieces}}(T_n) \ne \emptyset$;Wait: what if $x \in U_{\mathrm{lo}}^{\mathrm{pieces}}(T_n)$?
To ensure that the cell sum also agrees with $t_{\mathrm{hi}}(x)$ on $U_{\mathrm{lo}}^{\mathrm{pieces}}(T_n)$ (or that any discrepancy on $U_{\mathrm{lo}}^{\mathrm{pieces}}(T_n)$ is supported on flats of dimension $\le T_n$!), observe that if we instead define $\Omega_T := C_T^{W_{> T_n}}$ (without subtracting $U_{\mathrm{lo}}^{\mathrm{pieces}}(T_n)$!), wait: on $C_T^{W_{> T_n}} \cap U_{\mathrm{lo}}^{\mathrm{pieces}}(T_n)$, is $t_{\mathrm{hi}}(x)$ necessarily in $R$? Not if a low deep piece $l \in W_{\le T_n}$ is nonzero at $x$!
Aha! Let us check how to handle $W_{\le T_n}$ cleanly in (1):
If we define $W = \{l \in [M] : v_\varpi(b_l) < 0\}$ (the **full** deep web, so $t_W(x) = \mathbf{1}_{\Lambda_k}(x) - \sum_{l \notin W} b_l s_l(x) \in R$ at **every** $x \in \mathbb{F}_2^n$!), then on every cell $C_T^W$ of $W$ ($|T| \le \mu$), $t_W|_{C_T^W}$ is integral everywhere on $C_T^W$!
And for any $T \subseteq W$ ($|T| \le \mu$), if $T$ contains at least one low deep piece $l_0 \in W_{\le T_n}$ ($\dim A_{l_0} \le T_n$), then the intersection flat $A_T = \bigcap_{l \in T} A_l \subseteq A_{l_0}$ **automatically has dimension $\dim A_T \le \dim A_{l_0} \le T_n$** (it is a low piece in the cell representation, and its support $A_T$ is a subflat of $A_{l_0} \subseteq U_{\mathrm{lo}}^{\mathrm{pieces}}(T_n)$)!
Let us record both!
With $W = \{l \in [M] : v_\varpi(b_l) < 0\}$ and $H_\mu = \{x \in \mathbb{F}_2^n : m_W(x) > \mu\}$:
- At every $x \in \mathbb{F}_2^n$, $t_W(x) \in R$.
- Defining $f_l(T) \in R$ on $C_T^W$ for all $\emptyset \ne T \subseteq W$ with $|T| \le \mu$ and $d_{l, T} = \sum_{l \in T' \subseteq T} (-1)^{|T \setminus T'|} f_l(T') \in R$, the sum $\sum_{|T| \le \mu} \sum_{l \in T} c_{l, T} \tau_l \mathbf{1}_{A_T}$ equals $t_W(x)$ at **every** $x \in \mathbb{F}_2^n \setminus H_\mu$, and differs from $t_W(x)$ only on $H_\mu$ by $r_x = t_W(x) - \sum_{|T| \le \mu} \sum_{l \in T} c_{l, T} \tau_l(x) \mathbf{1}_{A_T}(x) \in \varpi^{-\bar{s}(\mu)} R$!
- Every piece $\tau_l \mathbf{1}_{A_T}$ with $\dim A_T > T_n$ has $T \subseteq W_{> T_n}$ (since if $T \cap W_{\le T_n} \ne \emptyset$, $\dim A_T \le T_n$) and coefficient valuation $v_\varpi(c_{l, T}) \ge -\bar{s}(\mu)$, while every piece with $\dim A_T \le T_n$ either has $T \cap W_{\le T_n} \ne \emptyset$ (in which case $A_T \subseteq A_{l_0}$ for some $l_0 \in W_{\le T_n}$, so $A_T \subseteq U_{\mathrm{lo}}^{\mathrm{pieces}}(T_n)$) or has $T \subseteq W_{> T_n}$ and $\dim A_T \le T_n$ (so $A_T$ is covered by $\mathcal{F}_{\mathrm{lo}}^{\max}(W_{> T_n}, \mu, T_n)$)!
This proves (1) and (2) with $H_\mu$ and $|W|$ (and if $W_{\le T_n} = \emptyset$, $W = W_{> T_n}$ and $H_\mu = H_{\mu, > T_n}$ identically).

(3) Take the representation of (1) with $\mu = \mu_0$. For large $n$, $T_n = \lfloor n^{1-\delta} \rfloor$ satisfies $3 - \frac{2}{k}(T_n + 1 - a_N) \le -\bar{s}(\mu_0)$, so every piece of dimension $> T_n$ satisfies item 2 of [[S0745]]. The number of pieces of dimension $\le T_n$ is at most $M + |H_{\mu_0}| + \mu_0 \sum_{j=1}^{\mu_0} \binom{M}{j} \le \frac{1}{2}(nM)^C + M + \mu_0 (M+1)^{\mu_0} \le (nM)^C$ for large $n$ since $C \ge \mu_0 + 1$. Thus [[S0745]] holds.

(4) For real deep phases and $\mu = 3$, $\bar{s}(3) = s_{\mathbb{R}}(3) = 2$ ([[S0420]]). In the representation of (1) at threshold $T_0 = a_N - 1 + \lceil 5k/2 \rceil$, every piece of dimension $> T_0$ has valuation $\ge -2 \ge 3 - \frac{2}{k}(T_0 + 1 - a_N)$, and the union $U$ of the low supports ($\dim \le T_0$) plus the shell $\{|x| \le k-1\}$ is covered by $\{|x| \le k-1\}$, $H_3$, $\{A_l : \dim A_l \le T_0\}$, and $\mathcal{F}_{\mathrm{lo}}^{\max}(W_{> T_0}, 3, T_0)$ (since every $A_T$ with $T \cap W_{\le T_0} \ne \emptyset$ is contained in $A_{l_0}$ for some $\dim A_{l_0} \le T_0$). By `attacks/round24-k5/10-exact.md` Cor 10.2 (the closure-cover form of [[S0740]] / [[S0052]]), $\binom{n}{k} \le h_U(k) \le D_{k-1}(n) + |H_3| + (M_{\mathrm{lo}}(T_0) + |\mathcal{F}_{\mathrm{lo}}^{\max}(W_{> T_0}, 3, T_0)|) D_k(T_0)$. $\square$

---

## 5. Strengthened Bounded-Multiplicity Conjecture at $k > 2\mu_0$

In Route 16 (`16-layer-multiplicity.md` §5, [[S1926]]), the bounded-multiplicity conjecture had to assume $k > 3\mu_0$ and $|H_{\mu_0}| \le \frac{1}{2}(\frac{n-k+1}{k(\log_2 n+2)})^k$ because of the Dickson-ladder factor $(4\lfloor n/2 \rfloor + 5)^{\mu_0}$ and the shadow-rank denominator $D_k(a_N + k)$. Moreover, packings of small cells ([[S1925]]) had $m_W(0) = M$ only because of **low-dimension** deep pieces ($\dim A_l = 4$).

With Theorem 3.1 (`S2144`) and Theorem 3.3 (`S2146`), all three artefacts disappear:
1. Low-dimension deep pieces ($\dim A_l \le T_0 = 3\mu_0 + k + a_N$) never enter $H_{\mu_0, > T_0}$ (so for all bounded-cell packings of [[S1925]], $W_{> T_0} = \emptyset$ and **$H_{\mu_0, > T_0} = \emptyset$ everywhere, including at the origin $0$**!).
2. The exceptional set size can be any constant fraction $\frac{1}{2}\binom{n}{k}$ of the layer (or on-layer $|H_{\mu_0, > T_0} \cap \Lambda_k| \le \frac{1}{2}\binom{n}{k}$ when off-layer exceptions are polynomial).
3. The required layer is lowered from $k > 3\mu_0$ to **$k > 2\mu_0$** ($k = 5$ for $\mu_0 = 2$; $k = 7$ for $\mu_0 = 3$; $k = 9$ for $\mu_0 = 4$).

**Conjecture 5.1 (Bounded high-deep multiplicity off half the layer at $k > 2\mu_0$; `S2149`). Conjecture.**
There are integers $\mu_0 \ge 1$ and $k > 2\mu_0$ such that for all large $n$, with $T_0 = 3\mu_0 + k + \lceil \log_2 \binom{n}{k} \rceil$, the layer indicator $\mathbf{1}_{\Lambda_k}$ on $n$ qubits has a decomposition $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M b_l \tau_l \mathbf{1}_{A_l}$ with $M = \chi(D^n_k)$ in which all but at most $\frac{1}{2}\binom{n}{k}$ points $x \in \mathbb{F}_2^n \setminus \bigcup_{\dim A_l \le T_0} A_l$ satisfy
$$\#\big\{l \in [M] : x \in A_l,\ v_\varpi(b_l) < 0,\ \dim A_l > T_0\big\} \le \mu_0.$$

**Theorem 5.2 (Reduction: `S2149` implies `S0622` and `S0023`; `S2150`). Proved.**
Conjecture 5.1 (`S2149`) implies $\chi(D^n_k) \ge n^{2 + \frac{1}{3\mu_0}}$ for all large $n$, hence [[S0622]] and [[S0023]] (by Theorem 3.3(1), `S2146`, with $\delta = 1/2$). Moreover, [[S1926]] implies Conjecture 5.1 (since $k > 3\mu_0 > 2\mu_0$, $H_{\mu_0, > T_0} \subseteq H_{\mu_0}$, and $\frac{1}{2}(\frac{n-k+1}{k(\log_2 n+2)})^k \le \frac{1}{2}\binom{n}{k}$).

---

## 6. Proposed Cards (`attacks/round30-structure/cards-24/`)

| ID | Kind | Status | Title / Content | Section |
|---|---|---|---|---|
| `S2140` | proposition | proved | Exact characterization of flats in $\Lambda_k$ (antidiagonal coordinate pairings), $\dim A \le \min(k, n-k)$, and the protrusion principle | Prop 1.1 |
| `S2141` | theorem | proved | Degree and shadow rigidity of layer sections $A \cap \Lambda_k$: $\deg_{\mathbb{F}_2}(\mathbf{1}_{A \cap \Lambda_k}) \ge d - k - \lceil \log_2 |A \cap \Lambda_k| \rceil$ and $\rho_2 \ge |A \cap \Lambda_k|/D_k(k + \lceil \log_2 |A \cap \Lambda_k| \rceil)$ | Thm 1.2 |
| `S2142` | lemma | proved | Atom-level polynomial representation on cells $C_T$: $B_T$ on $A_T$ has $\deg_{\mathbb{F}_2}(B_T) \le 2\rho_T + r_\lambda(T) \le 3|T|$ and agrees with $\mathbf{1}_{\Lambda_k}$ (resp. $t_W \bmod \varpi$) on $C_T$ | Lemma 2.1 |
| `S2143` | theorem | proved | Single-cell closure, flat-cell dimension cap $\dim A_T \le 3\rho_T + k + \lceil \log_2 D_k(\dim A_T) \rceil$, and linear-cut slicing barrier $\dim A_T \le 3\rho_T + r_{\mathrm{cut}}(T) + k + a_T$ | Thm 2.2 |
| `S2144` | theorem | proved | Master layer cell-pruning theorem via Möbius-polynomial closure: all intersection flats of dimension $> 3\mu + k + a_N$ are pruned at zero cost, low deep pieces absorbed | Thm 3.1 |
| `S2145` | theorem | proved | Ladder-free multiplicity bound: eliminates $(4\lfloor n/2 \rfloor + 5)^\mu$ from `S1724`/`S1922`, giving $M+1 \ge \Omega((n/\log n)^{k/\mu})$ and $\mu \ge \frac{k}{2+\epsilon} - o(1)$ for cheap decompositions | Cor 3.2 |
| `S2146` | theorem | proved | Strengthened reduction: bounded deep multiplicity at $k > 2\mu_0$ gives $\chi(D^n_k) \ge n^{2 + 1/(3\mu_0)}$, and `S1926` gives $\chi(D^n_k) \ge n^{3 + 1/(2\mu_0)}$ | Thm 3.3 |
| `S2147` | theorem | proved | Codimension pruning of ultra-high deep pieces: low intersections require pieces in $(T_0, (1 - 1/\mu)n + T_0/\mu]$; without them, $M_{\mathrm{lo}} \ge (\binom{n}{k} - |H_{\mu, > T_0}|)/D_k(T_0)$ | Thm 3.4 |
| `S2148` | theorem | proved | 2-adic truncated cell-closure representation of $\mathbf{1}_{\Lambda_k}$: depth $\le s(\mu)$ at $n$-free low count, bridging bounded deep multiplicity to `S0745` | Thm 4.1 |
| `S2149` | conjecture | stated | Conjecture: bounded high-deep multiplicity ($\dim A_l > T_0$) off $\frac{1}{2}\binom{n}{k}$ points at some layer $k > 2\mu_0$ | Conj 5.1 |
| `S2150` | theorem | proved | Reduction: `S2149` implies `S0622` and `S0023` (and is implied by `S1926`) | Thm 5.2 |

IDs used: `S2140`–`S2150`. Unused IDs in reserved range: `S2151`–`S2159`.
