# Route 23: Cell Decoupling for 0/1 Vectors and Rank-Attainment (S0925 / S0627)

**Status (2026-10-14): DONE.** Pure asymptotic theory and structural proofs.
1. **Cell decomposition of $0/1$ rank-attaining targets (§1, Proved):** Exact isomorphism $V^{\mathrm{cell}} = \bigoplus_{T \in \mathcal{T}} V(C_T)$ and $L_{B^{\mathrm{cell}}} = \bigoplus_{T \in \mathcal{T}} \Lambda_T$ (`S2120`); private-cell rigidity for $0/1$ rank-attaining targets (`S2121`: $t|_{C_{\{l\}}} \equiv 1$, $b_l \in \mu_4$, $v_\varpi(b_l) = 0$, $\tau_l|_{C_{\{l\}}} \equiv 1$); complete classification of $2$-way overlap cells $C_{\{l,l'\}}$ for $0/1$ targets (`S2122`: $\rho_T = 1$ cancellation/constant-sum vs. $\rho_T = 2$ depth-$2$ sieve pair, depth-$1$ Gaussian split, or depth-$0$ unit pair, forcing $v_\varpi(b_l) = v_\varpi(b_{l'}) \ge -2$ whenever $\rho_T = 2$); $k$-way cell $0/1$ cofactor valuation bound (`S2123`).
2. **Glue-rank vs. rank-deficit tradeoff (§2, Proved):** Exact linear-algebraic glue sequence and Pinned-Piece Theorem (`S2124`: any piece $l$ independent of $T \setminus \{l\}$ on some cell $C_T$ is pinned at $-v_\varpi(b_l) \le \epsilon_T(V,t) \le s(\rho_T)$); Saturated Local Kernel Theorem (`S2125`: for $\Delta e = e(B,t) - e_{\mathrm{loc}}(t) > 0$, $\varpi^e b|_T \equiv \tilde{\kappa}_T \pmod{\varpi^{\Delta e} R^T}$ for an integral kernel vector $\tilde{\kappa}_T \in \ker_R(N_T)$ on every cell $T$); Universal Bridge-Forest Gluing and Forced Cell-Constancy Dichotomy (`S2126`: in any bridge forest with arbitrary Clifford phases, depth $> 2$ propagation across an edge forces $\rho_{N_p} \le 1$ and $\rho_{F_b} = 1$ with distinct constant phases, automatically triggering the $0/1$ edge-gluing rank loss).
3. **Truncated-Spine Edge Theorem & Logarithmic Depth Law for All Same-Mode Chains (§2.4, Proved — Settles `S1063` and `S1222`):** Cutting any same-mode sign chain (`S0920`(i),(iii), arbitrary level quadratics, arbitrary unpairable doubly non-flat leaves) at an arbitrary level $k_0 \in \{0,\dots,L\}$ (`S2127`) gives $M - \chi(t) \ge \sum_{k=0}^{k_0 - 1} \beta_k - \beta^{\mathrm{nf}}_{k_0}$ for every $0/1$ vector $t \in V$, where $\beta^{\mathrm{nf}}_{k_0} \le \beta^{\mathrm{br}}_{k_0} \le \beta_{k_0}$ counts blocks at level $k_0$ with non-flat $Z_p$ (which for $k_0 < L$ must branch into $r_p \ge 2$ children!). Consequently:
   - Every fan chain of `S1063` with $L \ge 2$ (parallel or unpairable leaves, any $s \ge 1$) satisfies $\chi(t) \le M - 1 < M$ (cutting at $k_0 = 1$ or $k_0 = L-1$), answering the asymptotic question of `S1063` **NO** (`S2128`).
   - Every rank-attaining $0/1$ vector ($\chi(t) = M$) in any same-mode chain satisfying `S0920`(i),(iii) must satisfy $\beta_{k_0} \ge \beta^{\mathrm{nf}}_{k_0} \ge \sum_{k=0}^{k_0 - 1} \beta_k$ for all $1 \le k_0 \le L'$, forcing $\sum_{k=0}^{L'} \beta_k \ge 2^{L'} \beta_0$, $M \ge 2^{L'+1}$, and $e^{\min}(V,t) \le 2(L'+1) \le 2\log_2 M$ (`S2129`). This proves **`S0925` with exact constant $C = 2$** on the entire class of same-mode sign chains (`S0920`(i),(iii)) and answers the asymptotic question of `S1222` **NO**.
4. **Carry recursion & valuation-class cell structure (§3, Proved):** Pure-$W_j$ cell exponent vanishing and interface localization of carries $c_j$ (`S2130`), and correspondence between valuation prefixes $W_{e-2k-1}$ (`S0165`) and truncated spines $W_{\le L-k}$ (`S2131`).

Cards proposed in `attacks/round30-structure/cards-23/`: `S2120`–`S2131`.

---

## 0. Setup and notation

We follow the conventions of `S0100`, `S0164`, `S0165`, `S1908`, and Route 22 (`22-cell-closure.md`):
- $K = \mathbb{Q}(i)$, $\varpi = 1 + i$, $v = v_\varpi$ ($v(2) = 2$), $R = \mathbb{Z}[i]_{(\varpi)}$ (a DVR with residue field $\mathbb{F}_2 = R/\varpi R$ and group of fourth roots of unity $\mu_4 = \{\pm 1, \pm i\} \subset R^\times$).
- $B = (s_1, \dots, s_M)$ is a basis of a stabilizer-spanned subspace $V \subseteq K^{2^n}$ of dimension $M$, where $s_l = \tau_l \mathbf{1}_{A_l}$ are unit-entry stabilizer states ($A_l \subseteq \mathbb{F}_2^n$ an affine flat, $\tau_l = \kappa_l i^{\lambda_l}(-1)^{q_l}: A_l \to \mu_4$ a Clifford phase with $\kappa_l \in \mu_4$, $\lambda_l: A_l \to \mathbb{F}_2$ affine, $q_l: A_l \to \mathbb{F}_2$ quadratic).
- For each point $x \in \mathbb{F}_2^n$, let $T(x) = \{l \in [M] : x \in A_l\}$ and define the **multiplicity** $\mu = \mu_B = \max_x |T(x)|$.
- For $\emptyset \ne T \subseteq [M]$, let $A_T = \bigcap_{l \in T} A_l$ be the intersection flat, and let
  $$C_T = \Omega_T = A_T^\circ = A_T \setminus \bigcup_{l \notin T} A_l = \{x \in \mathbb{F}_2^n : T(x) = T\}$$
  be the **atomic cell** (exact region) of $T$. We say $T$ is **realised** if $C_T \ne \emptyset$, and write $\mathcal{T} = \{T \subseteq [M] : T \ne \emptyset,\ C_T \ne \emptyset\}$ for the poset of realised cells. The cells $\{C_T\}_{T \in \mathcal{T}}$ form a partition of $\bigcup_{l=1}^M A_l$.
- For each $T \in \mathcal{T}$, let $N_T \in \mu_4^{C_T \times T}$ be the local evaluation matrix $N_T(x, l) = \tau_l(x)$ ($x \in C_T, l \in T$), let
  $$V(C_T) = \mathrm{span}_K \{ s_l|_{C_T} : l \in T \} = N_T(K^T) \subseteq K^{C_T}, \qquad \rho_T = \dim_K V(C_T) = \mathrm{rank}_K(N_T) \le |T|,$$
  and let $\Lambda_T = N_T(R^T) \subseteq R^{C_T}$ be the local $R$-lattice of cell phases. As in `22-cell-closure.md` §1.1, $\epsilon_T = v_\varpi(d_{\rho_T}(N_T))$ is the exponent of $\mathrm{tors}(R^{C_T}/\Lambda_T) = (V(C_T) \cap R^{C_T})/\Lambda_T$, bounded by the Smith ceiling $\epsilon_T \le s(\rho_T)$ (`22-cell-closure.md` Lemma 1.3, `S0420`), where $s(1) = 0$, $s(2) = 2$, $s(3) \le 3$, $s(4) = 5$, and $s(\rho) \le \rho \log_2 \rho - \rho + 2$. For $t \in L_V = V \cap R^{2^n}$, put $\epsilon_T(V, t) = \min\{e \ge 0 : \varpi^e t|_{C_T} \in \Lambda_T\} \le \epsilon_T(V) \le \epsilon_T \le s(\rho_T)$, and $e_{\mathrm{loc}}(t) = \max_{T \in \mathcal{T}} \epsilon_T(V, t) \le e(B^{\mathrm{cell}})$.

---

## 1. Cell decomposition of a 0/1 target and k-way cell constraints

### 1.1 Exact direct-sum structure of the cell closure

Recall from `S1908` and `22-cell-closure.md` that the cell basis is $B^{\mathrm{cell}} = \{\tau_l \mathbf{1}_{A_T} : l \in T \subseteq [M],\ A_T \ne \emptyset\}$ with span $V^{\mathrm{cell}} = \mathrm{span}_K(B^{\mathrm{cell}})$ and $R$-lattice $L_{B^{\mathrm{cell}}} = \mathrm{span}_R(B^{\mathrm{cell}})$. Route 22 Theorem 1.2 proved $e(B^{\mathrm{cell}}) = \max_{T \in \mathcal{T}} \epsilon_T(V)$ via Boolean Möbius inversion. We first observe that the same Boolean Möbius inversion establishes an **exact direct-sum decomposition** of both $V^{\mathrm{cell}}$ and $L_{B^{\mathrm{cell}}}$ over the realised cells $T \in \mathcal{T}$.

**Proposition 1.1 (Exact cell-closure decomposition — Proved; Card `S2120`).**
For every stabilizer basis $B = \{\tau_l \mathbf{1}_{A_l}\}_{l=1}^M$, every $T \in \mathcal{T}$, and every $l \in T$, the single-cell restricted phase $\tau_l \mathbf{1}_{C_T}$ belongs to $L_{B^{\mathrm{cell}}}$. Consequently, under the orthogonal decomposition $\mathbb{F}_2^n \supseteq \bigcup_{l=1}^M A_l = \bigsqcup_{T \in \mathcal{T}} C_T$:
$$V^{\mathrm{cell}} = \bigoplus_{T \in \mathcal{T}} \mathbf{1}_{C_T} V(C_T) \cong \bigoplus_{T \in \mathcal{T}} V(C_T), \qquad L_{B^{\mathrm{cell}}} = \bigoplus_{T \in \mathcal{T}} \mathbf{1}_{C_T} \Lambda_T \cong \bigoplus_{T \in \mathcal{T}} \Lambda_T,$$
and
$$\dim_K V^{\mathrm{cell}} = \sum_{T \in \mathcal{T}} \rho_T \le \sum_{T \in \mathcal{T}} |T| \le \mu \, |\mathcal{T}|.$$

*Proof.* For any $T \subseteq [M]$ with $A_T \ne \emptyset$ and $l \in T$, the state $\tau_l \mathbf{1}_{A_T}$ vanishes outside $\bigcup_{m=1}^M A_m = \bigsqcup_{U \in \mathcal{T}} C_U$, and on each realised cell $C_U$ ($U \in \mathcal{T}$) its restriction is $\tau_l|_{C_U} \in \Lambda_U$ if $T \subseteq U$ and $0$ otherwise. Thus $L_{B^{\mathrm{cell}}} \subseteq \bigoplus_{U \in \mathcal{T}} \mathbf{1}_{C_U} \Lambda_U$ and $V^{\mathrm{cell}} \subseteq \bigoplus_{U \in \mathcal{T}} \mathbf{1}_{C_U} V(C_U)$.
Conversely, fix $T_0 \in \mathcal{T}$ and $l_0 \in T_0$. Since $C_{T_0} = A_{T_0} \setminus \bigcup_{m \notin T_0} A_{T_0 \cup \{m\}}$, inclusion-exclusion over subsets $U \supseteq T_0$ (dropping terms with $A_U = \emptyset$, which are zero functions) gives the exact pointwise identity:
$$\tau_{l_0} \mathbf{1}_{C_{T_0}} = \sum_{\substack{U \supseteq T_0 \\ A_U \ne \emptyset}} (-1)^{|U \setminus T_0|} \tau_{l_0} \mathbf{1}_{A_U} \in L_{B^{\mathrm{cell}}}.$$
Since $\{\tau_l \mathbf{1}_{C_T} : l \in T\}$ generates $\mathbf{1}_{C_T} \Lambda_T$ over $R$ and spans $\mathbf{1}_{C_T} V(C_T)$ over $K$, and the supports $C_T$ ($T \in \mathcal{T}$) are pairwise disjoint, the direct-sum decompositions and dimension formula follow immediately. $\square$

---

### 1.2 Private cells $C_{\{l\}}$ (`|T| = 1`): phase and coefficient rigidity

Now let $t = \sum_{l=1}^M f_l = \sum_{l=1}^M b_l s_l \in V \cap \{0,1\}^{2^n}$ be a $0/1$ vector. If $V$ is a **rank-attaining** span of $t$ ($\chi(t) = M$), then every coefficient $b_l$ is non-zero ($b_l \in K^\times$, else omitting $s_l$ gives a decomposition of $t$ with $\le M - 1$ terms). Even without rank-attainment, any decomposition with $b_l \ne 0$ for all $l$ (a *non-redundant* decomposition) obeys strong local restrictions on every realised cell $C_T$.

For a general integral target $t \in L_V$, a private point $x \in C_{\{l\}}$ only implies $b_l \tau_l(x) = t(x) \in R$, hence $v_\varpi(b_l) \ge 0$, leaving $b_l$ free to have arbitrarily positive valuation or non-unit archimedean modulus and leaving $\tau_l$ free to vary across $C_{\{l\}}$. For a $0/1$ target with $b_l \ne 0$, the constraint is vastly stronger:

**Theorem 1.2 (Private-cell rigidity for $0/1$ targets — Proved; Card `S2121`).**
Let $t = \sum_{l=1}^M b_l s_l \in V \cap \{0,1\}^{2^n}$ with $b_l \ne 0$. If piece $l$ has a non-empty private cell $C_{\{l\}} \ne \emptyset$, then:
1. **(Support and coefficient pinning):** $t|_{C_{\{l\}}} \equiv 1$ on $C_{\{l\}}$ (so $C_{\{l\}} \subseteq \mathrm{supp}(t)$), $b_l \in \mu_4$ is a fourth root of unity (so $v_\varpi(b_l) = 0$ and $|b_l| = 1$), and $f_l = b_l s_l$ satisfies $f_l|_{C_{\{l\}}} \equiv 1$ on $C_{\{l\}}$.
2. **(Affine phase pinning on the affine hull):** Absorbing $b_l \in \mu_4$ into $s_l$ so that $b_l = 1$ and $f_l = s_l = i^{\lambda_l}(-1)^{q_l}\mathbf{1}_{A_l}$ (with $0 \in C_{\{l\}}$ after translation, $\lambda_l$ linear, $q_l(0) = 0$), the linear $\mathbb{F}_2$-form $\lambda_l$ vanishes identically on the affine hull $\mathrm{aff}(C_{\{l\}}) \subseteq A_l$, and $q_l|_{C_{\{l\}}} \equiv 0$. Hence $s_l|_{\mathrm{aff}(C_{\{l\}})} = (-1)^{q_l}\mathbf{1}_{\mathrm{aff}(C_{\{l\}})}$ is real on $\mathrm{aff}(C_{\{l\})}$.
3. **(Full flat pinning under density $> 3/4$):** If $|C_{\{l\}}| > \frac{1}{2}|A_l|$, then $\mathrm{aff}(C_{\{l\}}) = A_l$ and $s_l = (-1)^{q_l}\mathbf{1}_{A_l}$ is real on all of $A_l$. If $|C_{\{l\}}| > \frac{3}{4}|A_l|$ (in particular, if the overlaps $A_l \cap A_{l'}$ for $l' \ne l$ cover less than $\frac{1}{4}$ of $A_l$), then $q_l \equiv 0$ on $A_l$ and $f_l = \mathbf{1}_{A_l}$ is a pure flat indicator on the entire flat $A_l$.

*Proof.*
(1) For every $x \in C_{\{l\}}$, all $s_m$ ($m \ne l$) vanish at $x$, so $t(x) = b_l \tau_l(x) \in \{0, 1\}$. Since $b_l \ne 0$ and $\tau_l(x) \in \mu_4$ is non-zero, $b_l \tau_l(x) \ne 0$, forcing $t(x) = 1$ for every $x \in C_{\{l\}}$. Thus $b_l = \overline{\tau_l(x)} \in \mu_4$, giving $v_\varpi(b_l) = 0$, $|b_l| = 1$, and $f_l|_{C_{\{l\}}} \equiv 1$.
(2) After absorbing $b_l \in \mu_4$ into $\tau_l$, we have $\tau_l(x) = \kappa_l i^{\lambda_l(x)} (-1)^{q_l(x)} = 1$ for all $x \in C_{\{l\}}$. Squaring gives $(-1)^{\lambda_l(x)} = \kappa_l^{-2}$ constant on $C_{\{l\}}$, so the affine function $\lambda_l: A_l \to \mathbb{F}_2$ is constant on $C_{\{l\}}$, hence constant on $\mathrm{aff}(C_{\{l\}})$. Absorbing $i^{\lambda_l(x_0)}$ ($x_0 \in C_{\{l\}}$) into $\kappa_l$ makes $\lambda_l|_{\mathrm{aff}(C_{\{l\}})} \equiv 0$, and evaluating at $x_0 \in C_{\{l\}}$ forces $\kappa_l = (-1)^{q_l(x_0)}$, which absorbed into $q_l$ gives $\tau_l|_{\mathrm{aff}(C_{\{l\}})} = (-1)^{q_l}$ with $q_l|_{C_{\{l\}}} \equiv 0$.
(3) Any proper subflat of $A_l$ has size $\le \frac{1}{2}|A_l|$, so $|C_{\{l\}}| > \frac{1}{2}|A_l|$ forces $\mathrm{aff}(C_{\{l\}}) = A_l$. By the Reed-Muller minimum distance bound on $A_l \cong \mathbb{F}_2^d$ ($\mathrm{RM}(2, d)$ has minimum weight $2^{d-2} = \frac{1}{4}|A_l|$), any non-zero polynomial $q_l \in \mathrm{RM}(2, d)$ vanishes on at most $\frac{3}{4}|A_l|$ points of $A_l$. Hence $|C_{\{l\}}| > \frac{3}{4}|A_l|$ forces $q_l \equiv 0$ on $A_l$ and $f_l = \mathbf{1}_{A_l}$. $\square$

---

### 1.3 Two-way overlap cells $C_{\{l, l'\}}$ (`|T| = 2`): complete classification

Next consider a realised two-way overlap cell $C_T$ with $T = \{1, 2\}$ ($C_{\{1,2\}} \ne \emptyset$). On $C_T$,
$$t(x) = b_1 \tau_1(x) + b_2 \tau_2(x) \in \{0, 1\} \qquad \forall x \in C_T.$$
Let $\omega(x) = \tau_2(x)/\tau_1(x) \in \mu_4$ be the phase ratio on $C_T$, and partition $C_T = Z_T \sqcup O_T$ into the zero locus $Z_T = \{x \in C_T : t(x) = 0\}$ and the one locus $O_T = \{x \in C_T : t(x) = 1\}$.

**Theorem 1.3 (Complete classification of 2-way cells for $0/1$ targets — Proved; Card `S2122`).**
Let $t = \sum_{l=1}^M b_l s_l \in V \cap \{0,1\}^{2^n}$ with $b_1, b_2 \ne 0$, and let $T = \{1, 2\} \in \mathcal{T}$ be a realised $2$-way cell.
1. **(Rank-1 cell: $\rho_T = 1$, i.e. $\omega(x) \equiv \omega_0 \in \mu_4$ constant on $C_T$):** Either:
   - **(1a) Cancellation cell:** $b_1 + b_2 \omega_0 = 0$, $t|_{C_T} \equiv 0$ ($O_T = \emptyset$), and $b_2 = -\bar{\omega}_0 b_1$ (so $b_2/b_1 \in \mu_4$ and $v_\varpi(b_1) = v_\varpi(b_2)$); or
   - **(1b) Constant-sum cell:** $b_1 + b_2 \omega_0 = \zeta \in \mu_4$, $t|_{C_T} \equiv 1$ ($Z_T = \emptyset$), and both phases are constant on $C_T$: $\tau_1|_{C_T} \equiv \bar{\zeta}$, $\tau_2|_{C_T} \equiv \omega_0 \bar{\zeta}$. (If $\min(v_\varpi(b_1), v_\varpi(b_2)) < 0$, then $v_\varpi(b_1) = v_\varpi(b_2)$ and $b_1 + b_2 \omega_0 \equiv 0 \pmod{R}$.)
2. **(Rank-2 cell: $\rho_T = 2$, i.e. $\omega(x) = \tau_2(x)/\tau_1(x)$ takes at least two distinct values on $C_T$):**
   Then $O_T \ne \emptyset$ ($t|_{C_T}$ cannot vanish identically), $\omega$ is **constant on $Z_T$** ($\omega(x) = -b_1/b_2$ for all $x \in Z_T$), and up to absorbing fourth roots of unity into $s_1, s_2$, the pair $(b_1, b_2)$ and phase values $(\tau_1, \tau_2)|_{C_T}$ belong to one of **three exact families**:
   - **(2a) Depth-2 Sieve / Real Half-Sum Cell ($v_\varpi(b_1) = v_\varpi(b_2) = -2$):**
     $$b_1 = b_2 = \frac{1}{2}, \qquad Z_T \ne \emptyset, \quad O_T \ne \emptyset,$$
     with $(\tau_1(x), \tau_2(x)) = (1, 1)$ for all $x \in O_T$ and $\tau_2(x) = -\tau_1(x)$ ($\omega(x) = -1$) for all $x \in Z_T$. Here $\omega|_{C_T} \in \{\pm 1\}$ is real and $t|_{C_T} = \frac{1}{2}(1 + \omega)\tau_1|_{C_T} = \mathbf{1}_{O_T}$.
   - **(2b) Depth-1 Gaussian Split Cell ($v_\varpi(b_1) = v_\varpi(b_2) = -1$):**
     $$b_1 = \frac{1-i}{2} = \frac{1}{\varpi}, \qquad b_2 = \frac{1+i}{2} = \frac{i}{\varpi},$$
     with $(\tau_1(x), \tau_2(x)) \in \{(1, 1), (i, -i)\}$ on $O_T$ (where $\omega(x) \in \{\pm 1\}$) and $\omega(x) = i$ on $Z_T$.
   - **(2c) Depth-0 Unit Pair Cell ($v_\varpi(b_1) = v_\varpi(b_2) = 0$):**
     $$\{b_1, b_2\} = \{-1 + i,\ 2 - i\} \text{ or } \{-1 - i,\ 2 + i\} \subset R^\times, \qquad Z_T = \emptyset \ (t|_{C_T} \equiv 1),$$
     attained when $t|_{C_T} \equiv 1$ and $(\tau_1, \tau_2)$ takes two values $(1, 1)$ and $(\alpha, \beta) \in \{(-1, \pm i), (\pm i, -1)\}$ on $C_T$.

In particular, on **every** realised $2$-way cell $C_{\{1,2\}}$ with $\rho_{\{1,2\}} = 2$, one has $v_\varpi(b_1) = v_\varpi(b_2) \in \{0, -1, -2\}$; hence no piece with $v_\varpi(b_l) \le -3$ (or $v_\varpi(b_l) > 0$) can participate in any rank-$2$ two-way cell!

*Proof.*
(1) When $\omega(x) \equiv \omega_0$ on $C_T$, $t(x) = (b_1 + b_2 \omega_0)\tau_1(x) \in \{0, 1\}$. If $b_1 + b_2 \omega_0 = 0$, we are in (1a). Otherwise $\zeta := b_1 + b_2 \omega_0 \ne 0$, so for every $x \in C_T$, $t(x) = \zeta \tau_1(x) \in \{0, 1\} \setminus \{0\} = \{1\}$, forcing $\tau_1(x) = \bar{\zeta} \in \mu_4$ and $\zeta \in \mu_4$, which is (1b).
(2) Suppose $\rho_T = 2$, so there exist $x, y \in C_T$ with $\omega(x) \ne \omega(y)$. Then the $2 \times 2$ matrix $\begin{pmatrix} \tau_1(x) & \tau_2(x) \\ \tau_1(y) & \tau_2(y) \end{pmatrix}$ has determinant $\Delta(x, y) = \tau_1(x)\tau_1(y)(\omega(y) - \omega(x)) \ne 0$.
For any $z \in Z_T$, $b_1 \tau_1(z) + b_2 \tau_2(z) = 0 \implies \omega(z) = -b_1/b_2$, so $\omega$ takes at most one value on $Z_T$. Since $\omega$ takes at least two values on $C_T$, $O_T = C_T \setminus Z_T$ must be non-empty.
- **Case I ($Z_T \ne \emptyset$):** Fix $x_0 \in Z_T$ and $x_1 \in O_T$. Since $b_2 = -\overline{\omega(x_0)} b_1$ and $t(x_1) = 1 \ne 0$, we have $\omega(x_1) \ne \omega(x_0)$ and
  $$b_1 \tau_1(x_1) \big(1 - \overline{\omega(x_0)}\omega(x_1)\big) = 1.$$
  Absorb $\tau_1(x_1), \tau_2(x_1) \in \mu_4$ into $s_1, s_2$ so that $\tau_1(x_1) = \tau_2(x_1) = 1$ ($\omega(x_1) = 1$), and put $\zeta = \overline{\omega(x_0)} \in \mu_4 \setminus \{1\} = \{-1, i, -i\}$. Then $b_1 = \frac{1}{1 - \zeta}$ and $b_2 = -\zeta b_1 = \frac{-\zeta}{1 - \zeta}$.
  - If $\zeta = -1$: $b_1 = b_2 = \frac{1}{2}$ ($v_\varpi = -2$). Then for every $x \in O_T$, $\frac{1}{2}(\tau_1(x) + \tau_2(x)) = 1$ with $|\tau_l(x)| = 1$ forces $\tau_1(x) = \tau_2(x) = 1$, while for $x \in Z_T$, $\tau_1(x) + \tau_2(x) = 0 \implies \tau_2(x) = -\tau_1(x)$. This is (2a).
  - If $\zeta = i$ (or $\zeta = -i$ after swapping $1 \leftrightarrow 2$): $b_1 = \frac{1}{1-i} = \frac{1+i}{2}$, $b_2 = \frac{-i}{1-i} = \frac{1-i}{2}$ ($v_\varpi = -1$). For $x \in O_T$, $\frac{1+i}{2}\tau_1(x) + \frac{1-i}{2}\tau_2(x) = 1$. Since $\frac{1\pm i}{2}\tau \in \{\frac{\pm 1 \pm i}{2}\}$, the real parts must both equal $+\frac{1}{2}$ and the imaginary parts must cancel, forcing $(\tau_1(x), \tau_2(x)) \in \{(1, 1), (-i, i)\}$ (and on $Z_T$, $\omega(x) = \bar{\zeta} = -i$). Up to swapping $1 \leftrightarrow 2$, this is (2b).
- **Case II ($Z_T = \emptyset$, so $t|_{C_T} \equiv 1$):** Choose $x_1, x_2 \in C_T$ with $\omega(x_1) \ne \omega(x_2)$, and absorb $\tau_l(x_1)$ into $s_l$ so $(\tau_1(x_1), \tau_2(x_1)) = (1, 1)$ and $b_1 + b_2 = 1$. Put $(\alpha, \beta) = (\tau_1(x_2), \tau_2(x_2)) \in \mu_4^2$ with $\alpha \ne \beta$ (since $\omega(x_2) = \beta/\alpha \ne 1$). From $\alpha b_1 + \beta b_2 = 1$ and $b_1 + b_2 = 1$, Cramer's rule gives $b_1 = \frac{1-\beta}{\alpha-\beta}$ and $b_2 = \frac{\alpha-1}{\alpha-\beta}$. Since $b_1, b_2 \ne 0$, we must have $\alpha \ne 1$ and $\beta \ne 1$, so $\{\alpha, \beta\}$ is a $2$-element subset of $\{-1, i, -i\}$.
  - If $\{\alpha, \beta\} = \{i, -i\}$, then $\{b_1, b_2\} = \{\frac{1-i}{2}, \frac{1+i}{2}\}$, which falls in family (2b) with $Z_T = \emptyset$.
  - If $\{\alpha, \beta\} = \{-1, \pm i\}$, then $\{b_1, b_2\} = \{\frac{1 - (\pm i)}{-1 - (\pm i)}, \frac{-2}{-1 - (\pm i)}\} = \{-1 \pm i, 2 \mp i\} \subset R^\times$ ($v_\varpi = 0$), which is (2c). $\square$

---

### 1.4 General $k$-way cells $C_T$ (`|T| = k`): $0/1$ column reduction

On a general realised cell $C_T$ ($|T| = k$) of rank $\rho_T = \mathrm{rank}_K(N_T) \le k$, Route 22 Lemma 1.3 (`S0420`) shows that for any integral $t \in L_V$, the local cell exponent $\epsilon_T(V, t)$ is bounded by $\epsilon_T \le s(\rho_T) \le \max_{N'} v_\varpi(\det N') - (\rho_T - 2)$ (and $\le v_\varpi(\det N') - 2(\rho_T - 2)$ when all phase ratios on $C_T$ are real), because every $(\rho_T - 1) \times (\rho_T - 1)$ minor of a unit-entry matrix has $\varpi$-valuation at least $\rho_T - 2$ (resp. $2(\rho_T - 2)$ for $\pm 1$ entries). For a $0/1$ target $t$, we obtain an additional structural refinement from the $0/1$ column in Cramer's rule:

**Proposition 1.4 ($k$-way cell $0/1$ Cramer cofactor bound — Proved; Card `S2123`).**
Let $T \in \mathcal{T}$ be a realised cell with $\rho_T = \mathrm{rank}_K(N_T)$, and let $N'_T = (\tau_l(x_i))_{1 \le i \le \rho_T, l \in T'}$ be a nonsingular $\rho_T \times \rho_T$ submatrix on points $x_1, \dots, x_{\rho_T} \in C_T$ and independent columns $T' \subseteq T$ ($|T'| = \rho_T$). For any $t \in V \cap \{0,1\}^{2^n}$, let $w = \sum_{i=1}^{\rho_T} t(x_i)$ be the Hamming weight of $t$ on $\{x_1, \dots, x_{\rho_T}\}$, and write $t|_{\{x_1,\dots,x_{\rho_T}\}} = N'_T c_{T'}$ with $c_{T'} \in K^{T'}$. If $w \ge 1$, then for every $l \in T'$:
$$c_{T', l} = \frac{\Delta_l}{\det N'_T}, \qquad v_\varpi(\Delta_l) \ge \max(\rho_T - 2,\ w - 1),$$
and if all entries of $N'_T$ lie in $\{\pm 1\}$ (up to row/column units), then $v_\varpi(\Delta_l) \ge 2\max(\rho_T - 2,\ w - 1)$. Consequently:
$$\max_{l \in T'} (-v_\varpi(c_{T', l})) \le v_\varpi(\det N'_T) - \max(\rho_T - 2,\ w - 1) \quad (\text{resp. } v_\varpi(\det N'_T) - 2\max(\rho_T - 2,\ w - 1)).$$

*Proof.* By Cramer's rule, $\Delta_l = \det(N'^{(l \leftarrow t)}_T)$, where column $l$ of $N'_T$ is replaced by $(t(x_1), \dots, t(x_{\rho_T}))^\mathsf{T} \in \{0, 1\}^{\rho_T}$. On the one hand, expanding along column $l$ expresses $\Delta_l$ as a sum of $(\rho_T - 1) \times (\rho_T - 1)$ minors of $N'_T$, each of which has valuation $\ge \rho_T - 2$ (resp. $2(\rho_T - 2)$ in the real case) by `S0420`. On the other hand, since $w \ge 1$, pick $i_0 \in \{1, \dots, \rho_T\}$ with $t(x_{i_0}) = 1$, and subtract row $i_0$ from each of the other $w - 1$ rows $i \ne i_0$ that have $t(x_i) = 1$. This does not change $\Delta_l$, reduces column $l$ to the standard basis vector $e_{i_0}$, and replaces each of the $w - 1$ modified rows by $\tau_m(x_i) - \tau_m(x_{i_0}) \in \varpi R$ (resp. $\in 2R = \varpi^2 R$ when entries are $\pm 1$). Expanding along column $l$ then gives a $(\rho_T - 1) \times (\rho_T - 1)$ determinant with $w - 1$ rows divisible by $\varpi$ (resp. $\varpi^2$), so $v_\varpi(\Delta_l) \ge w - 1$ (resp. $2(w - 1)$). $\square$

---

## 2. Glue-rank vs. rank-deficit tradeoff: general poset gluing theorem

### 2.1 The exact linear-algebraic glue sequence and the Pinned-Piece Theorem

Why can $e(B, t) = \max_{l \in [M]} (-v_\varpi(b_l))$ be linear in $M$ (`S0663`: $2(L+1) = (M+2)/2$ at $\mu = 3$) while the cell-closure depth $e_{\mathrm{loc}}(t) = \max_{T \in \mathcal{T}} \epsilon_T(V, t) \le e(B^{\mathrm{cell}})$ is bounded by $s(\mu)$ ($= 2$ for real $\mu = 3$, `S1909` and `22-cell-closure.md` Cor 1.4(b))?
To answer this in complete generality, we formulate the exact linear-algebraic glue sequence connecting the decoupled cell space $V^{\mathrm{cell}} = \bigoplus_{T \in \mathcal{T}} V(C_T)$ to $V = \mathrm{span}_K(B)$.

Define the **local coefficient space** $\widetilde{V}^{\mathrm{cell}} := \bigoplus_{T \in \mathcal{T}} K^T$ with integral lattice $\widetilde{L}^{\mathrm{cell}} := \bigoplus_{T \in \mathcal{T}} R^T$. We have:
1. The **diagonal (glue) embedding** $\iota: K^M \hookrightarrow \bigoplus_{T \in \mathcal{T}} K^T$, sending a global coefficient vector $b = (b_1, \dots, b_M) \in K^M$ to $\iota(b) = (b|_T)_{T \in \mathcal{T}}$ where $b|_T = (b_l)_{l \in T}$. Its image $\iota(K^M)$ is cut out by the **inter-cell glue equations** $c_{T, l} = c_{T', l}$ for all $T, T' \in \mathcal{T}$ with $l \in T \cap T'$.
2. The **block-diagonal cell evaluation map** $\mathcal{E} := \bigoplus_{T \in \mathcal{T}} N_T : \bigoplus_{T \in \mathcal{T}} K^T \twoheadrightarrow \bigoplus_{T \in \mathcal{T}} V(C_T) = V^{\mathrm{cell}}$, with kernel
   $$\mathcal{K} := \ker(\mathcal{E}) = \bigoplus_{T \in \mathcal{T}} \ker_K(N_T), \qquad \dim_K \mathcal{K} = \sum_{T \in \mathcal{T}} \delta_T, \quad \delta_T := |T| - \rho_T \ge 0.$$
Since $B = (s_1, \dots, s_M)$ is linearly independent, the composite map $\mathcal{E} \circ \iota : K^M \xrightarrow{\sim} V \subseteq V^{\mathrm{cell}}$ is an isomorphism onto $V$, which is equivalent to:
$$\iota(K^M) \cap \mathcal{K} = \{0\}.$$
For each cell $T \in \mathcal{T}$, define its **kernel support**:
$$K_T := \bigcup_{\kappa \in \ker_K(N_T)} \mathrm{supp}(\kappa) = \big\{ l \in T : s_l|_{C_T} \in \mathrm{span}_K \{s_m|_{C_T} : m \in T \setminus \{l\}\} \big\} \subseteq T.$$

**Theorem 2.1 (Pinned-Piece Theorem — Proved; Card `S2124`).**
Let $B = \{s_1, \dots, s_M\}$ be a stabilizer basis of $V$. For each $l \in [M]$, define the set of cells that **pin** $l$:
$$\mathcal{T}_{\mathrm{pin}}(l) := \{ T \in \mathcal{T} : l \in T \setminus K_T \}.$$
1. If $\mathcal{T}_{\mathrm{pin}}(l) \ne \emptyset$, then for **every** integral vector $t = \sum_{m=1}^M b_m s_m \in L_V$:
   $$-v_\varpi(b_l) \le \min_{T \in \mathcal{T}_{\mathrm{pin}}(l)} \epsilon_T(V, t) \le \min_{T \in \mathcal{T}_{\mathrm{pin}}(l)} \epsilon_T \le \min_{T \in \mathcal{T}_{\mathrm{pin}}(l)} s(\rho_T) \le e(B^{\mathrm{cell}}).$$
2. Consequently, for any threshold $e \ge e_{\mathrm{loc}}(t) = \max_{T \in \mathcal{T}} \epsilon_T(V, t)$, every piece $l$ in the **excess-depth set** $U_e(t) := \{l \in [M] : -v_\varpi(b_l) > e\}$ has $\mathcal{T}_{\mathrm{pin}}(l) = \emptyset$: in **every** realised cell $T \in \mathcal{T}$ containing $l$, one has $l \in K_T$, $\delta_T = |T| - \rho_T \ge 1$, and $|K_T| \ge 2$.

*Proof.*
Fix $T \in \mathcal{T}$ and $t = \sum_{m=1}^M b_m s_m \in L_V$. By definition of $\epsilon_T(V, t)$, there exists a local coefficient vector $c_T \in \varpi^{-\epsilon_T(V, t)} R^T$ such that $t|_{C_T} = N_T(c_T)$. Since $t|_{C_T} = N_T(b|_T)$ as well, we have
$$b|_T - c_T =: \kappa_T \in \ker_K(N_T).$$
If $T \in \mathcal{T}_{\mathrm{pin}}(l)$, then $l \notin K_T$, so $\kappa_{T, l} = 0$ for every $\kappa_T \in \ker_K(N_T)$. Hence $b_l = c_{T, l} \in \varpi^{-\epsilon_T(V, t)} R$, giving $-v_\varpi(b_l) \le \epsilon_T(V, t) \le \epsilon_T \le s(\rho_T)$. Taking the minimum over $T \in \mathcal{T}_{\mathrm{pin}}(l)$ proves (1), and (2) is the contrapositive. $\square$

---

### 2.2 The Saturated Local Kernel Theorem for inter-cell depth propagation

When $e = e(B, t) = \max_{l \in [M]} (-v_\varpi(b_l)) > e_{\mathrm{loc}}(t)$, the equation $b|_T - c_T = \kappa_T \in \ker_K(N_T)$ from the proof of Theorem 2.1 clears denominators into the **saturated integral kernel** $\ker_R(N_T) = \ker_K(N_T) \cap R^T$:

**Theorem 2.2 (Saturated Local Kernel Theorem — Proved; Card `S2125`).**
Let $t = \sum_{l=1}^M b_l s_l \in L_V$ have presented depth $e = \max_{l \in [M]} (-v_\varpi(b_l))$ and local cell depth $e_{\mathrm{loc}} = e_{\mathrm{loc}}(t) = \max_{T \in \mathcal{T}} \epsilon_T(V, t) \le e(B^{\mathrm{cell}})$. Put $g = \varpi^e b \in R^M$ and $\Delta e := e - e_{\mathrm{loc}} \ge 0$.
Then for **every** realised cell $T \in \mathcal{T}$, there exists an **integral local kernel vector**
$$\tilde{\kappa}_T \in \ker_R(N_T) = \big\{ \kappa \in R^T : \sum_{l \in T} \kappa_l s_l|_{C_T} = 0 \text{ identically on } C_T \big\}$$
such that:
$$g|_T \equiv \tilde{\kappa}_T \pmod{\varpi^{\Delta e} R^T}.$$
Across any two realised cells $T, T' \in \mathcal{T}$ sharing a piece $l \in T \cap T'$, the integral kernel vectors satisfy the **modular glue congruence**:
$$\tilde{\kappa}_{T, l} \equiv \tilde{\kappa}_{T', l} \equiv g_l \pmod{\varpi^{\Delta e} R}.$$

*Proof.* For each $T \in \mathcal{T}$, choose $c_T \in \varpi^{-e_{\mathrm{loc}}} R^T$ with $N_T(c_T) = t|_{C_T} = N_T(b|_T)$. Set $\tilde{\kappa}_T := \varpi^e(b|_T - c_T) = g|_T - \varpi^e c_T$. Since $g|_T \in R^T$ and $\varpi^e c_T \in \varpi^{e - e_{\mathrm{loc}}} R^T = \varpi^{\Delta e} R^T \subseteq R^T$ (as $\Delta e \ge 0$), we have $\tilde{\kappa}_T \in R^T \cap \ker_K(N_T) = \ker_R(N_T)$ and $g|_T - \tilde{\kappa}_T = \varpi^e c_T \in \varpi^{\Delta e} R^T$. For $l \in T \cap T'$, both $\tilde{\kappa}_{T, l}$ and $\tilde{\kappa}_{T', l}$ are congruent to $g_l$ modulo $\varpi^{\Delta e} R$. $\square$

*Reading.* Theorem 2.2 explains precisely what inter-cell propagation is: above the local cell ceiling $e_{\mathrm{loc}}(t) \le \max_T s(\rho_T)$, the inhomogeneous target $t|_{C_T}$ disappears completely, and the top $\Delta e = e - e_{\mathrm{loc}}(t)$ digits of the global coefficient vector $g = \varpi^e b$ are **locally exact phase dependencies** $\tilde{\kappa}_T \in \ker_R(N_T)$ on every cell $C_T$, glued across overlapping cells modulo $\varpi^{\Delta e} R$.

---

### 2.3 Universal Bridge-Forest Gluing and the Forced Cell-Constancy Dichotomy

We now show how the local kernel dependencies required by Theorems 2.1 and 2.2 interact with $0/1$ targets in general **bridge forests** (abstracting sign chains by dropping the level coordinate $\mathbb{F}_2^m \times \{k\}$, allowing arbitrary Clifford phases $\tau_p$ on blocks, and dropping the assumption that child cells lie inside a level set $Z_p$).

**Definition 2.3a (Bridge forest in $\mathbb{F}_2^n$).**
A **bridge forest** $(\mathcal{F}, \{B_p\}_{p \in V(\mathcal{F})}, \{F_b\}_{b \notin \mathcal{R}})$ in $\mathbb{F}_2^n$ consists of:
- a finite rooted forest $\mathcal{F}$ with root set $\mathcal{R}$ ($\beta_0 = |\mathcal{R}|$) and non-root nodes $V(\mathcal{F}) \setminus \mathcal{R}$ ($E = |V(\mathcal{F}) \setminus \mathcal{R}|$), with parent map $p(b)$ for $b \notin \mathcal{R}$;
- a family of **pairwise disjoint nonempty flats** $\{B_p\}_{p \in V(\mathcal{F})}$ in $\mathbb{F}_2^n$ (the *blocks*);
- for each $b \notin \mathcal{R}$ with parent $p = p(b)$, a subflat $F_b \subseteq B_p$ (the *parent cell* of $b$) such that the sibling cells $\{F_b : p(b) = p\}$ inside $B_p$ are pairwise disjoint, and $B_b = F_b + c_b$ is a translate of $F_b$ (so $S_b := F_b \sqcup B_b$ is a flat in which $F_b$ and $B_b$ are complementary hyperplane cosets).
Write $N_p := B_p \setminus \bigsqcup_{b:\, p(b) = p} F_b$ for the non-child region of block $p$.
A **standard bridge-forest basis** $B$ on $\mathcal{F}$ assigns to each root $r \in \mathcal{R}$ two states $s^{\mathrm{br}}_r = \gamma_r \mathbf{1}_{B_r}$ and $s_r = \tau_r \mathbf{1}_{B_r}$, and to each non-root block $b \notin \mathcal{R}$ one **bridge state** $s^{\mathrm{br}}_b = \alpha_b \mathbf{1}_{F_b} + \gamma_b \mathbf{1}_{B_b}$ ($\alpha_b, \gamma_b \in \mu_4$, a stabilizer state on $S_b$) and one **local state** $s_b = \tau_b \mathbf{1}_{B_b}$ (with $\tau_b: B_p \to \mu_4$ an arbitrary Clifford phase on $B_b$). Thus $|B| = 2\beta_0 + 2E$.

In `S0920` and `S1060`, it was assumed by definition that $\tau_p = (-1)^{q_p}$ is real and that every child flat $F_b$ ($p(b) = p$) lies inside a single level set $Z_p = \{\tau_p = \epsilon_p\}$, so that $\tau_p$ is constant on $N_p$ and constant on each $F_b$. Our next theorem shows via **Cell Decoupling** that this constancy is **not an extra assumption**: any violation of cell-constancy on $N_p$ or $F_b$ makes the cell locally rank-$2$ ($\rho = 2$) and **immediately blocks depth $> 2$ propagation at $p$**!

**Theorem 2.3 (Forced Cell-Constancy Dichotomy in Bridge Forests — Proved; Card `S2126`).**
Let $B$ be a standard bridge-forest basis of $V = \mathrm{span}_K(B)$ ($\dim V = M = 2\beta_0 + 2E$), and write $t \in L_V$ as $t = \sum_{p \in V(\mathcal{F})} (x_p s^{\mathrm{br}}_p + y_p s_p)$. Fix any block $p \in V(\mathcal{F})$ and any child $b \in \mathrm{ch}(p)$ ($p(b) = p$).
1. **(Non-constant phase on $N_p$ pins $p$ at depth $\le 2$):** If $N_p \ne \emptyset$ and $\tau_p$ is non-constant on $N_p$, then $N_p = C_{\{s^{\mathrm{br}}_p, s_p\}}$ is a realised $2$-way cell with $\rho_{N_p} = 2$. By Theorem 2.1 (and Theorem 1.3(2) for $0/1$ targets),
   $$-v_\varpi(x_p) \le 2 \qquad \text{and} \qquad -v_\varpi(y_p) \le 2$$
   (with $v_\varpi(x_p) = v_\varpi(y_p) \in \{0, -1, -2\}$ if $t \in \{0,1\}^{2^n}$ and $x_p, y_p \ne 0$). In particular, no depth $> 2$ from $\mathrm{ch}(p)$ can propagate to $x_p$.
2. **(Non-constant phase on $F_b$ pins $(p, b)$ at depth $\le 2$):** If $\tau_p$ is non-constant on $F_b$, then $F_b = C_{\{s^{\mathrm{br}}_p, s_p, s^{\mathrm{br}}_b\}}$ has $\rho_{F_b} = 2$ with local kernel spanned by $s^{\mathrm{br}}_p|_{F_b} = \gamma_p \mathbf{1}_{F_b}$ and $s^{\mathrm{br}}_b|_{F_b} = \alpha_b \mathbf{1}_{F_b}$, while $s_p \notin K_{F_b}$. Hence
   $$-v_\varpi(y_p) \le 2 \qquad \text{and} \qquad -v_\varpi(\gamma_p x_p + \alpha_b x_b) \le 2.$$
   If in addition $N_p \ne \emptyset$ (whether $\tau_p|_{N_p}$ is constant or not), then $-v_\varpi(x_p) \le 2$ and $-v_\varpi(x_b) \le 2$: the edge $(p, b)$ cannot carry depth $> 2$.
3. **(Equal constant phases on $F_b$ and $N_p$ kills depth on $b$):** If $N_p \ne \emptyset$ and $\tau_p$ takes the **same** constant value $\tau_{p,0} \in \mu_4$ on both $N_p$ and $F_b$, then $v_\varpi(x_b) \ge 0$ ($x_b = \bar{\alpha}_b (t|_{F_b} - t|_{N_p}) \in \{0, \pm \bar{\alpha}_b\}$ if $t \in \{0,1\}^{2^n}$).
4. **(Universal Forest-Gluing Bound on cell-constant blocks):** Let $V_{\mathrm{cc}} \subseteq V(\mathcal{F})$ be any set of blocks $p$ on which $t$ is constant on $N_p$ ($t|_{N_p} \equiv n_p \in \{0,1\}$, arbitrary in $\{0,1\}$ if $N_p = \emptyset$) and constant on $F_b$ ($t|_{F_b} \equiv g_b \in \{0,1\}$) for every child $b \in \mathrm{ch}(p)$. (By (1)–(3), every block $p$ with $N_p \ne \emptyset$ that propagates depth $-v_\varpi(x_p) > 2$ or $-v_\varpi(x_b) > 2$ must satisfy this constancy!) Then for every choice of block constants $\beta_p \in \{0,1\}$ ($p \in V(\mathcal{F})$):
   $$t = \sum_{r \in \mathcal{R}} \beta_r \mathbf{1}_{B_r} + \sum_{b \notin \mathcal{R}} \Big((g_b - \beta_{p(b)})\mathbf{1}_{F_b} + \beta_b \mathbf{1}_{B_b}\Big) + \sum_{p \in V(\mathcal{F})} \Big((t - \beta_p)\mathbf{1}_{N_p} + \sum_{b \in \mathrm{ch}(p)} (t - g_b)\mathbf{1}_{F_b}\Big),$$
   where each edge term $E_b(\beta) := (g_b - \beta_{p(b)})\mathbf{1}_{F_b} + \beta_b \mathbf{1}_{B_b}$ has $\chi(E_b(\beta)) \le 1$ by `S0921` Lemma 2.1, and on every cell-constant block $p \in V_{\mathrm{cc}}$, setting $\beta_p = n_p$ makes $(t - \beta_p)\mathbf{1}_{N_p} + \sum_{b \in \mathrm{ch}(p)} (t - g_b)\mathbf{1}_{F_b} = 0$, so block $p$ costs at most $1$ state against its budget of $2$, **saving $1$ dimension of rank**!

*Proof.*
(1) Since the blocks $\{B_q\}$ are pairwise disjoint and $N_p = B_p \setminus \bigsqcup_{b \in \mathrm{ch}(p)} F_b$, the only pieces of $B$ meeting $N_p$ are $s^{\mathrm{br}}_p$ (which equals $\gamma_p \mathbf{1}_{N_p}$) and $s_p$ (which equals $\tau_p \mathbf{1}_{N_p}$). Thus $N_p = C_{\{s^{\mathrm{br}}_p, s_p\}}$. If $\tau_p$ is non-constant on $N_p$, then $\rho_{N_p} = 2$, $K_{N_p} = \emptyset$, and Theorem 2.1(1) with $s(2) = 2$ gives $-v_\varpi(x_p), -v_\varpi(y_p) \le 2$ (and Theorem 1.3(2) gives the exact $0/1$ classification).
(2) On $F_b \subseteq B_p$, the only pieces of $B$ meeting $F_b$ are $s^{\mathrm{br}}_p$ ($= \gamma_p \mathbf{1}_{F_b}$), $s_p$ ($= \tau_p \mathbf{1}_{F_b}$), and $s^{\mathrm{br}}_b$ ($= \alpha_b \mathbf{1}_{F_b}$). Thus $t|_{F_b} = (\gamma_p x_p + \alpha_b x_b)\mathbf{1}_{F_b} + y_p \tau_p|_{F_b}$. If $\tau_p$ is non-constant on $F_b$, then $\mathbf{1}_{F_b}$ and $\tau_p|_{F_b}$ are linearly independent on $F_b$, so Lemma 1.3 (`s(2) = 2`) applied to the $2$-element basis $\{\mathbf{1}_{F_b}, \tau_p|_{F_b}\}$ on $F_b$ gives $-v_\varpi(y_p) \le 2$ and $-v_\varpi(\gamma_p x_p + \alpha_b x_b) \le 2$. If $N_p \ne \emptyset$, then either $\tau_p$ is non-constant on $N_p$ (giving $-v_\varpi(x_p) \le 2$ by (1)) or $\tau_p|_{N_p} \equiv \tau_{p,0}$ is constant (giving $\gamma_p x_p + \tau_{p,0} y_p = t|_{N_p} \in R$, hence $-v_\varpi(x_p) \le \max(0, -v_\varpi(y_p)) \le 2$); in both cases $-v_\varpi(x_p) \le 2$ and therefore $-v_\varpi(x_b) \le \max(-v_\varpi(\gamma_p x_p + \alpha_b x_b), -v_\varpi(x_p)) \le 2$.
(3) If $\tau_p|_{N_p} \equiv \tau_p|_{F_b} \equiv \tau_{p,0}$, then $t|_{N_p} = (\gamma_p x_p + \tau_{p,0} y_p)\mathbf{1}_{N_p} \in R$ and $t|_{F_b} = (\gamma_p x_p + \tau_{p,0} y_p + \alpha_b x_b)\mathbf{1}_{F_b} \in R$, so $\alpha_b x_b = t|_{F_b} - t|_{N_p} \in R$ ($v_\varpi(x_b) \ge 0$).
(4) For each block $p \in V(\mathcal{F})$, $B_p = N_p \sqcup \bigsqcup_{b \in \mathrm{ch}(p)} F_b$, so decomposing $t \mathbf{1}_{B_p} = \beta_p \mathbf{1}_{B_p} + \sum_{b \in \mathrm{ch}(p)} (g_b - \beta_p)\mathbf{1}_{F_b} + (t - \beta_p)\mathbf{1}_{N_p} + \sum_{b \in \mathrm{ch}(p)} (t - g_b)\mathbf{1}_{F_b}$ and regrouping $(g_b - \beta_{p(b)})\mathbf{1}_{F_b}$ with $\beta_b \mathbf{1}_{B_b}$ along each edge $b \notin \mathcal{R}$ gives the identity. Since $g_b, \beta_{p(b)}, \beta_b \in \{0,1\}$ and $S_b = F_b \sqcup B_b$ is a flat split by a hyperplane into $F_b$ and $B_b$, `S0921` Lemma 2.1 gives $\chi(E_b(\beta)) \le 1$. $\square$

---

### 2.4 The Truncated-Spine Edge Theorem: settling `S1063`, `S1222`, and `S0925` ($C=2$) on all same-mode chains

In Round 29, Route 23 (`23-zero-one-shallow.md`, `S1060`, `S1061`, `S1063`) and Route 31 (`31-fan-rank.md`, `S1220`, `S1221`, `S1222`) applied the edge decomposition globally to all levels $0, \dots, L$ simultaneously. In that full-chain decomposition, a leaf $b$ at level $L$ whose quadratic $u'_b$ has neither level set flat ("doubly non-flat leaf") costs up to $3$ states ($1$ for the edge plus $2$ for $\mathbf{1}_{Y_b}$) against its budget of $2$ owned pieces ($B_{F_b}$ and $u'_b$), over-spending by $1$ and creating the fan-chain obstruction (`S1063`, `S1222`).

We now eliminate this obstruction completely. The key insight comes from **sub-sum / valuation-prefix decoupling** (`S0203`, `S0165`): for **any** cut level $k_0 \in \{0, \dots, L\}$, we can partition the basis $B = W_{\le k_0} \sqcup W_{> k_0}$ into the pieces owned by levels $\le k_0$ and the pieces owned by levels $> k_0$. If we **keep the basis pieces in $W_{> k_0}$ in their original basis form** (rather than decomposing them into $\mathbf{1}_{T_b}$ and $\mathbf{1}_{Y_b}$), they tautologically cost at most $|W_{> k_0}| = 2 \sum_{k = k_0 + 1}^L \beta_k$ states—**zero over-spend above level $k_0$!** Meanwhile, on the truncated chain $W_{\le k_0}$ (levels $0, \dots, k_0$), the subtracted upper sum $t_{> k_0}$ vanishes identically on levels $0, \dots, k_0 - 1$ and on every non-child cell $N_p \times \{k_0\}$ at level $k_0$! Thus the edge lemma (`S1060` Lemma 1.1) still applies to every edge in $W_{\le k_0}$!

Even better: at any internal level $k_0 < L$, by definition of a sign chain (`S0562`, `S0920`), the positive-sign cell $Z_p = T_p \cap Z_{k_0}$ of a block $p$ at level $k_0$ is partitioned into the child flats $F_b$ ($b \in \mathrm{ch}(p)$):
$$Z_p = \bigsqcup_{b \in \mathrm{ch}(p)} F_b.$$
Therefore, if $p$ has at most one child ($r_p = |\mathrm{ch}(p)| \le 1$, i.e. $p$ does **not** branch at level $k_0$), then $Z_p$ is either $\emptyset$ or a single child flat $F_b$, so **$Z_p$ is automatically a flat**! A block $p$ at level $k_0 < L$ can have $Z_p$ non-flat **only if $p$ branches into $r_p \ge 2$ children at level $k_0 + 1$**!

**Theorem 2.5 (Truncated-Spine Edge Theorem — Proved; Card `S2127`).**
Let $V$ be the span of a same-mode sign chain satisfying conditions (i) and (iii) of `S0920`, with levels $0, \dots, L$ ($L \ge 0$), arbitrary level quadratics $q^k_a$ at every level, and linearly independent pieces. Let $\beta_k$ be the number of blocks at level $k$ ($0 \le k \le L$), so $M = \dim V = 2 \sum_{k=0}^L \beta_k$.
For each cut level $k_0 \in \{0, \dots, L\}$, partition $B = W_{\le k_0} \sqcup W_{> k_0}$, where $W_{> k_0} = \{B_{F_b}, u'_b : b \text{ at level } k > k_0\}$ ($|W_{> k_0}| = 2 \sum_{k = k_0 + 1}^L \beta_k$) and $W_{\le k_0} = B \setminus W_{> k_0}$ ($|W_{\le k_0}| = 2 \sum_{k=0}^{k_0} \beta_k$).
Then for **every** $t \in V \cap \{0,1\}^{2^n}$, writing $t = t_{\le k_0} + t_{> k_0}$ with $t_{\le k_0} \in \mathrm{span}(W_{\le k_0})$ and $t_{> k_0} \in \mathrm{span}(W_{> k_0})$:
1. $\chi(t_{> k_0}) \le 2 \sum_{k = k_0 + 1}^L \beta_k$, and
   $$\chi(t_{\le k_0}) \le \sum_{k=0}^{k_0} \beta_k + \sum_{p \text{ at level } k_0} c^*_p(t),$$
   where for a block $p$ at level $k_0$: $c^*_p(t) = 0$ if $t_{\le k_0}$ is constant on $T_p \times \{k_0\}$ or $Z_p = \emptyset$; $c^*_p(t) \le 1$ if $Z_p$ is a flat (or if $k_0 = L$ and $N_p$ is a flat); and $c^*_p(t) \le 2$ always.
2. Consequently, for **every** cut level $k_0 \in \{0, \dots, L\}$:
   $$M - \chi(t) \ \ge \ \sum_{k=0}^{k_0 - 1} \beta_k + \sum_{p \text{ at level } k_0} \big(1 - c^*_p(t)\big) \ \ge \ \sum_{k=0}^{k_0 - 1} \beta_k - \beta^{\mathrm{nf}}_{k_0},$$
   where $\beta^{\mathrm{nf}}_{k_0} := \#\{p \text{ at level } k_0 : Z_p \text{ is non-flat and } Z_p \ne \emptyset\} \le \beta_{k_0}$.
3. For every internal cut level $k_0 \in \{0, \dots, L - 1\}$, any block $p$ at level $k_0$ with $r_p = |\mathrm{ch}(p)| \le 1$ has $Z_p = \emptyset$ ($r_p = 0$) or $Z_p = F_b$ a single flat ($r_p = 1$), hence $c^*_p(t) \le 1$. Thus
   $$\beta^{\mathrm{nf}}_{k_0} \le \beta^{\mathrm{br}}_{k_0} := \#\{p \text{ at level } k_0 : |\mathrm{ch}(p)| \ge 2\} \le \beta_{k_0 + 1} - \beta_{k_0} + \#\{p \text{ at level } k_0 : |\mathrm{ch}(p)| = 0\}.$$

*Proof.*
Fix $k_0 \in \{0, \dots, L\}$ and write $t = t_{\le k_0} + t_{> k_0}$. Since $t_{> k_0}$ is a linear combination of the $|W_{> k_0}| = 2 \sum_{k = k_0 + 1}^L \beta_k$ stabilizer states in $W_{> k_0}$, $\chi(t_{> k_0}) \le 2 \sum_{k = k_0 + 1}^L \beta_k$.
Now examine $t_{\le k_0} = \sum_{l \in W_{\le k_0}} b_l s_l$. Every piece in $W_{\le k_0}$ is supported on levels $0, \dots, k_0$, so $t_{\le k_0}$ vanishes on levels $> k_0$. Conversely, every piece in $W_{> k_0}$ is either $u'_b$ at a level $k \ge k_0 + 1$ (supported on level $k \ge k_0 + 1$) or a protrusion $B_{F_b}$ from level $k - 1 \ge k_0$ to level $k \ge k_0 + 1$ (supported on $F_b \times \{k-1\} \sqcup T_b \times \{k\}$, where for $k - 1 = k_0$, $F_b \subseteq Z_{p(b)}$ is disjoint from $N_{p(b)} = T_{p(b)} \setminus Z_{p(b)}$). Therefore:
- On every block $b$ at levels $0 \le k \le k_0 - 1$, $t_{> k_0}$ vanishes identically, so $t_{\le k_0}|_{T_b \times \{k\}} = t|_{T_b \times \{k\}} \in \{0, 1\}^{T_b \times \{k\}}$. By `S0923`, $t_{\le k_0} = t$ takes a constant value $n_b \in \{0,1\}$ on $N_b \times \{k\}$ (choose $n_b \in \{0,1\}$ arbitrarily if $N_b = \emptyset$) and a constant value $g_{b'} \in \{0,1\}$ on each child flat $F_{b'} \times \{k\}$ ($p(b') = b$).
- On each block $p$ at level $k_0$, the only pieces of $W_{\le k_0}$ meeting $T_p \times \{k_0\}$ are $B_{F_p}$ (or $u^0_p$ if $k_0 = 0$), which is constant on $T_p \times \{k_0\}$, and $u'_p = (-1)^{q_p}\mathbf{1}_{T_p \times \{k_0\}}$, which is $+\epsilon_{k_0}$ on $Z_p \times \{k_0\}$ and $-\epsilon_{k_0}$ on $N_p \times \{k_0\}$. Thus $t_{\le k_0}$ takes a constant value $z^*_p \in K$ on $Z_p \times \{k_0\}$ and a constant value $n_p$ on $N_p \times \{k_0\}$. Moreover, since $t_{> k_0}$ vanishes on $N_p \times \{k_0\}$, we have $n_p = t|_{N_p \times \{k_0\}} \in \{0, 1\}$ whenever $N_p \ne \emptyset$ (and if $N_p = \emptyset$, then $Z_p = T_p$, so we may choose $n_p \in \{0, 1\}$ arbitrarily). In either case, on $T_p \times \{k_0\}$ we have the exact identity:
  $$t_{\le k_0}\mathbf{1}_{T_p \times \{k_0\}} = n_p \mathbf{1}_{T_p \times \{k_0\}} + (z^*_p - n_p)\mathbf{1}_{Z_p \times \{k_0\}}.$$
Summing $t_{\le k_0}$ over levels $0, \dots, k_0$ and regrouping along the edges of the truncated chain on levels $1, \dots, k_0$ gives:
$$t_{\le k_0} = \sum_{r \text{ at level } 0} n_r \mathbf{1}_{T_r \times \{0\}} + \sum_{\substack{b \text{ at levels} \\ 1, \dots, k_0}} \Big((g_b - n_{p(b)})\mathbf{1}_{F_b \times \{k-1\}} + n_b \mathbf{1}_{T_b \times \{k\}}\Big) + \sum_{p \text{ at level } k_0} (z^*_p - n_p)\mathbf{1}_{Z_p \times \{k_0\}}.$$
Here every $g_b, n_{p(b)}, n_b$ lies in $\{0, 1\}$ ($g_b - n_{p(b)} \in \{0, \pm 1\}$, $n_b \in \{0, 1\}$), so by `S1060` Lemma 1.1 (`S0921` Lemma 2.1), each of the $\sum_{k=1}^{k_0} \beta_k$ edge groups is $0$ or a unit multiple of one stabilizer state. Each root term $n_r \mathbf{1}_{T_r \times \{0\}}$ is at most one stabilizer state. Finally, on each block $p$ at level $k_0$, $(z^*_p - n_p)\mathbf{1}_{Z_p \times \{k_0\}} = \frac{z^*_p - n_p}{2}(\mathbf{1}_{T_p \times \{k_0\}} + \epsilon_{k_0} u'_p)$ costs $0$ states if $z^*_p = n_p$ or $Z_p = \emptyset$, at most $1$ state if $Z_p$ is a flat, and at most $2$ states always (and if $k_0 = L$, $z^*_p = z_p \in \{0,1\}$, so if $N_p$ is a flat we may take $z_p$ as the block constant on $T_p$ as in `S1060` Theorem 1.2). Subadditivity of $\chi$ gives (1) and (2).
For (3), at any level $k_0 < L$, by `S0562` and `S0920`(i),(iii), $Z_p = \bigsqcup_{b \in \mathrm{ch}(p)} F_b$ is the disjoint union of the child flats of $p$. If $|\mathrm{ch}(p)| = 0$, $Z_p = \emptyset$; if $|\mathrm{ch}(p)| = 1$, $Z_p = F_b$ is a single flat; in both cases $Z_p$ is flat or empty, so $p$ is not counted in $\beta^{\mathrm{nf}}_{k_0}$. $\square$

Theorem 2.5 immediately settles the open chain/fan questions `S1063` and `S1222` and proves `S0925` with $C = 2$ for the entire class of same-mode sign chains:

**Corollary 2.6 (No $0/1$ rank-attainment in fan chains with $L \ge 2$, parallel or unpairable — Proved; Card `S2128`, settles `S1063`).**
Let $V$ be the span of any same-mode sign chain satisfying (i) and (iii) of `S0920` with $L \ge 2$ and linearly independent pieces ($M = \dim V$), such that for at least one level $k_0 \in \{1, \dots, L - 1\}$, $\beta^{\mathrm{nf}}_{k_0} < \sum_{k=0}^{k_0 - 1} \beta_k$ (which holds whenever:
- some internal level $k_0 \in \{1, \dots, L - 1\}$ has all $Z_p$ flat, e.g. affine or quarter steps at level $k_0$; OR
- some internal level $k_0 \in \{1, \dots, L - 1\}$ has fewer branching blocks than the total number of blocks on levels $0, \dots, k_0 - 1$, $\beta^{\mathrm{br}}_{k_0} < \sum_{k=0}^{k_0 - 1} \beta_k$, e.g. a non-branching spine at level $k_0 = 1$!).
Then **every** $t \in V \cap \{0,1\}^{2^n}$ satisfies
$$\chi(t) \le M - \Big(\sum_{k=0}^{k_0 - 1} \beta_k - \beta^{\mathrm{nf}}_{k_0}\Big) \le M - 1 < M.$$
In particular, in **Question `S1063`** (two-strand spine of length $L \ge 2$ with affine or quarter steps, and $s \ge 1$ doubly non-flat leaves per strand at level $L$, with **arbitrary** leaf quadratics and **arbitrary** parallel or unpairable parent cells), taking $k_0 = L - 1$ gives $\beta^{\mathrm{nf}}_{L-1} = 0$ (as $Z_p$ is a hyperplane or codimension-$2$ subflat at level $L-1$) and $\sum_{k=0}^{L-2} \beta_k = 2L - 3$, so
$$\chi(t) \le M - (2L - 3) \le M - 1 < M \qquad \forall L \ge 2,\ \forall s \ge 1,$$
answering the second question of `S1063` (*"Is there a family of such pairs with $L \to \infty$ and $s = O(L)$?"*) **NO**.

*Proof.* Direct substitution into Theorem 2.5(2),(3). $\square$

**Theorem 2.7 (`S0925` with $C = 2$ on all same-mode sign chains — Proved; Card `S2129`, settles `S1222`).**
Let $V$ be the span of **any** same-mode sign chain satisfying conditions (i) and (iii) of `S0920`, with levels $0, \dots, L$ ($L \ge 0$), **arbitrary** level quadratics $q^k_a$ at all levels, **arbitrary** branching, and linearly independent pieces ($M = \dim V = 2 \sum_{k=0}^L \beta_k$).
If $t \in V \cap \{0,1\}^{2^n}$ is a rank-attaining $0/1$ vector ($\chi(t) = M$), let $L' \in \{0, \dots, L\}$ be the highest level on which $t$ has a non-zero piece coefficient (so $t \in \mathrm{span}(W_{\le L'})$). Then:
1. For every level $k_0 \in \{1, \dots, L'\}$,
   $$\beta_{k_0} \ge \beta^{\mathrm{nf}}_{k_0} \ge \sum_{k=0}^{k_0 - 1} \beta_k,$$
   and for $1 \le k_0 \le L' - 1$, at least $\sum_{k=0}^{k_0 - 1} \beta_k$ blocks at level $k_0$ must branch into $\ge 2$ children at level $k_0 + 1$.
2. By induction on $k_0$, $\sum_{k=0}^{k_0} \beta_k \ge 2^{k_0} \beta_0$ for all $0 \le k_0 \le L'$; hence
   $$M \ge 2 \sum_{k=0}^{L'} \beta_k \ge 2^{L' + 1} \beta_0 \ge 2^{L' + 1}.$$
3. Consequently,
   $$e^{\min}(V, t) \le e(B, t) \le 2(L' + 1) \le 2 \log_2(M / \beta_0) \le 2 \log_2 M.$$
In particular, **Conjecture `S0925` holds with $C = 2$ on every same-mode sign chain satisfying (i) and (iii) of `S0920`**, and in Question `S1222` any pair $(V, t)$ with $\chi(t) = M$ and $e^{\min}(V, t) = 2(L+1)$ must have $M \ge 2^{L+1}$ and $e^{\min}(V, t) \le 2\log_2 M$.

*Proof.*
Since $t \in \mathrm{span}(W_{\le L'})$, we have $t_{> k_0} = 0$ for $k_0 \ge L'$; in particular $\chi(t) = M$ forces $L' = L$ (if $L' < L$, Theorem 2.5 at $k_0 = L'$ with $t_{> L'} = 0$ gives $\chi(t) \le |W_{\le L'}| = M - 2\sum_{k > L'} \beta_k < M$, impossible).
For every $k_0 \in \{1, \dots, L\}$, Theorem 2.5(2) combined with $\chi(t) = M$ gives
$$0 = M - \chi(t) \ge \sum_{k=0}^{k_0 - 1} \beta_k - \beta^{\mathrm{nf}}_{k_0} \implies \beta_{k_0} \ge \beta^{\mathrm{nf}}_{k_0} \ge \sum_{k=0}^{k_0 - 1} \beta_k,$$
and for $k_0 < L$, Theorem 2.5(3) gives $\beta^{\mathrm{br}}_{k_0} \ge \beta^{\mathrm{nf}}_{k_0} \ge \sum_{k=0}^{k_0 - 1} \beta_k$, proving (1).
For (2), let $S_{k_0} = \sum_{k=0}^{k_0} \beta_k$. Then $S_0 = \beta_0 \ge 1$, and for $1 \le k_0 \le L$, $S_{k_0} = S_{k_0 - 1} + \beta_{k_0} \ge 2 S_{k_0 - 1}$, so $S_L \ge 2^L \beta_0$ and $M = 2 S_L \ge 2^{L+1} \beta_0 \ge 2^{L+1}$.
For (3), by `S0923` (Route 16 Lemma 3.1), every piece coefficient of $t \in \mathrm{span}(W_{\le L'})$ has valuation $v_\varpi(b_l) \ge -2(L' + 1)$, so $e^{\min}(V, t) \le e(B, t) \le 2(L' + 1) \le 2 \log_2(M/\beta_0) \le 2 \log_2 M$. $\square$

---

## 3. Carry recursion and valuation-class cell structure (S0165)

We now connect **Cell Decoupling** (`22-cell-closure.md`, §1–§2 above) directly to the **valuation-class carries** of `S0164` and `S0165`.
Let $t = \sum_{l=1}^M b_l s_l \in V \cap \{0,1\}^{2^n}$ be a rank-attaining decomposition ($\chi(t) = M$) of presented depth $e = \max_{l \in [M]} (-v_\varpi(b_l)) \ge 1$.
Put $g_l = \varpi^e b_l \in R$, $J_j = \{l \in [M] : v_\varpi(g_l) = j\}$, and $W_j = \bigsqcup_{i=0}^j J_i = \{l \in [M] : v_\varpi(g_l) \le j\}$ for $0 \le j < e$.
By `S0165`, the valuation-class prefix carry
$$c_j := \varpi^{-(j+1)} \sum_{l \in W_j} g_l s_l = \varpi^{e - (j+1)} \sum_{l \in W_j} b_l s_l \in L_{V_{W_j}}$$
(denoted $y_{j+1}$ in Route 01 Remark 3.1, with $Y_{j+1} = W_j$) satisfies the carry recursion $\varpi c_j = c_{j-1} + \sum_{h \in J_j} g'_h s_h$ ($g'_h = g_h/\varpi^j \in R^\times$) and **attains rank in its class**:
$$\chi(c_j) = |W_j| \qquad \text{for every } 0 \le j < e.$$

### 3.1 Pure-$W_j$ cell vanishing and interface localization of carries

For a fixed level $0 \le j < e$, partition each realised cell $T \in \mathcal{T}$ into its deep part $S := T \cap W_j$ and its shallower part $U := T \setminus W_j$. On $C_T$, define the local deep and shallow subspaces and lattices:
$$V_S(C_T) = \mathrm{span}_K \{s_l|_{C_T} : l \in S\}, \quad \Lambda_S(C_T) = \mathrm{span}_R \{s_l|_{C_T} : l \in S\},$$
$$V_U(C_T) = \mathrm{span}_K \{s_m|_{C_T} : m \in U\}, \quad \Lambda_U(C_T) = \mathrm{span}_R \{s_m|_{C_T} : m \in U\}.$$

**Theorem 3.1 (Cell structure and interface localization of valuation-class carries — Proved; Card `S2130`).**
Let $t = \sum_{l=1}^M b_l s_l \in V \cap \{0,1\}^{2^n}$ have presented depth $e \ge 1$ and local cell depth $e_{\mathrm{loc}} = \max_{T \in \mathcal{T}} \epsilon_T(V, t) \le e(B^{\mathrm{cell}})$. Fix any level $0 \le j < e$.
1. **(Dual representation of $c_j$):** On the entire cube $\mathbb{F}_2^n$,
   $$c_j = \varpi^{-(j+1)} \sum_{l \in W_j} g_l s_l = \varpi^{e - (j+1)} t - \sum_{m \notin W_j} \tilde{g}_m s_m, \qquad \tilde{g}_m := \varpi^{-(j+1)} g_m \in R.$$
   In particular, $c_j$ vanishes outside $\bigcup_{l \in W_j} A_l$, and on every **pure-$W_j$ cell** $C_T$ ($T \subseteq W_j$, i.e. outside $\bigcup_{m \notin W_j} A_m$),
   $$c_j|_{C_T} = \varpi^{e - (j+1)} t|_{C_T} \in \{0,\ \varpi^{e - (j+1)}\}^{C_T}.$$
2. **(Zero local cell exponent on pure-$W_j$ cells above $e_{\mathrm{loc}}$):** If $j < e - e_{\mathrm{loc}}$, then on every pure-$W_j$ cell $C_T$ ($T \subseteq W_j$):
   - $\delta_T = |T| - \rho_T \ge 1$ and $T = K_T$ (no piece of $T$ is locally independent on $C_T$; in particular $|T| \ge 2$);
   - $c_j|_{C_T} \in \varpi^{e - (j+1) - \epsilon_T(V, t)} \Lambda_T \subseteq \Lambda_T$, so the local cell exponent of $c_j$ on $C_T$ is **zero**: $\epsilon_T(V_{W_j}, c_j) = 0$;
   - if $|T| = 2$ and $j \le e - 3$, then $\rho_T = 1$ (by Theorem 1.3(2)), so $c_j|_{C_T}$ is constant on $C_T$ ($= 0$ on cancellation cells, $= \varpi^{e-(j+1)}\mathbf{1}_{C_T}$ on constant-sum cells).
3. **(Interface intersection law):** If $j < e - e_{\mathrm{loc}}$, then on every **interface cell** $C_T$ ($S = T \cap W_j \ne \emptyset$ and $U = T \setminus W_j \ne \emptyset$),
   $$c_j|_{C_T} \in \Lambda_S(C_T) + \big( V_S(C_T) \cap \Lambda_U(C_T) \big).$$
   In particular, if $V_S(C_T) \cap V_U(C_T) = \{0\}$ (the deep pieces $S$ and shallow pieces $U$ are linearly independent of each other on $C_T$), then $c_j|_{C_T} \in \varpi^{e - (j+1) - \epsilon_T(V,t)} \Lambda_S(C_T) \subseteq \Lambda_S(C_T)$ has local cell exponent $0$ on $C_T$. Thus $c_j|_{C_T} \notin \Lambda_S(C_T)$ can occur **only on interface cells where $V_S(C_T) \cap V_U(C_T) \ne \{0\}$**.

*Proof.*
(1) Since $\sum_{l \in W_j} g_l s_l + \sum_{m \notin W_j} g_m s_m = \varpi^e t$, dividing by $\varpi^{j+1}$ gives the identity; for $m \notin W_j$, $v_\varpi(g_m) \ge j + 1$, so $\tilde{g}_m \in R$. On $C_T$ with $T \subseteq W_j$, all $s_m$ ($m \notin W_j$) vanish, leaving $c_j|_{C_T} = \varpi^{e - (j+1)} t|_{C_T}$.
(2) For $T \subseteq W_j$, every $l \in T$ has $-v_\varpi(b_l) = e - v_\varpi(g_l) \ge e - j > e_{\mathrm{loc}} \ge \epsilon_T(V, t)$, so Theorem 2.1(2) gives $T = K_T$ and $\delta_T \ge 1$. Moreover, since $\varpi^{\epsilon_T(V, t)} t|_{C_T} \in \Lambda_T$ and $e - (j + 1) \ge e_{\mathrm{loc}} \ge \epsilon_T(V, t)$, we have $c_j|_{C_T} = \varpi^{e - (j+1) - \epsilon_T(V, t)} (\varpi^{\epsilon_T(V, t)} t|_{C_T}) \in \varpi^{e - (j+1) - \epsilon_T(V, t)} \Lambda_T \subseteq \Lambda_T$. The $|T| = 2$ statement follows from Theorem 1.3.
(3) On an interface cell $C_T$ ($T = S \sqcup U$) with $e - (j + 1) \ge e_{\mathrm{loc}} \ge \epsilon_T(V, t)$, write $\varpi^{e - (j+1)} t|_{C_T} = \sum_{l \in S} d_{T, l} s_l|_{C_T} + \sum_{m \in U} d_{T, m} s_m|_{C_T}$ with $d_{T, l}, d_{T, m} \in \varpi^{e - (j+1) - \epsilon_T(V, t)} R \subseteq R$. Subtracting the identity $\varpi^{e - (j+1)} t|_{C_T} = c_j|_{C_T} + \sum_{m \in U} \tilde{g}_m s_m|_{C_T}$ from (1) gives
$$c_j|_{C_T} - \sum_{l \in S} d_{T, l} s_l|_{C_T} = \sum_{m \in U} (d_{T, m} - \tilde{g}_m) s_m|_{C_T} \in V_S(C_T) \cap \Lambda_U(C_T),$$
since the left-hand side lies in $V_S(C_T)$ and the right-hand side lies in $\Lambda_U(C_T)$. If $V_S(C_T) \cap V_U(C_T) = \{0\}$, both sides vanish and $c_j|_{C_T} = \sum_{l \in S} d_{T, l} s_l|_{C_T} \in \varpi^{e - (j+1) - \epsilon_T(V, t)} \Lambda_S(C_T) \subseteq \Lambda_S(C_T)$. $\square$

---

### 3.2 Valuation-prefix carries as truncated spines in chains

Finally, we show how the Truncated-Spine Edge Theorem (Theorem 2.5) and the carry rank-attainment theorem `S0165` ($\chi(c_j) = |W_j|$) are two faces of the same filtration: in any same-mode sign chain (`S0920`), the valuation filtration $W_j$ (`S0164`, `S0165`) is **automatically subordinate to the level filtration $W_{\le k_0}$**!

**Proposition 3.2 (Valuation filtration vs. level filtration in chains — Proved; Card `S2131`).**
Let $V$ be the span of a same-mode sign chain satisfying (i) and (iii) of `S0920` with levels $0, \dots, L$, and let $t = \sum_{l=1}^M b_l s_l \in V \cap \{0,1\}^{2^n}$ have presented depth $e = \max_{l} (-v_\varpi(b_l)) \ge 1$.
1. **(Level bound on valuations):** For every level $k \in \{0, \dots, L\}$ and every block $b$ at level $k$, the owned pieces $B_{F_b}$ (or $u^0_b$ if $k=0$) and $u'_b$ have coefficients $x_{F_b}, y_b \in \mathbb{Z}[1/2]$ satisfying
   $$-v_\varpi(x_{F_b}) \le 2(L - k + 1), \qquad -v_\varpi(y_b) \le 2(L - k + 1).$$
2. **(Valuation prefixes lie in truncated spines):** Consequently, for every integer $1 \le r \le L$ with $2r < e$, the valuation prefix $W_{e - 2r - 1} = \{l \in [M] : -v_\varpi(b_l) \ge 2r + 1\} = \{l \in [M] : -v_\varpi(b_l) \ge 2r + 2\}$ satisfies
   $$W_{e - 2r - 1} \subseteq W_{\le L - r}.$$
   In particular, for $r = 1$ ($e \ge 4$), $W_{e - 3} = \{l \in [M] : v_\varpi(b_l) \le -4\} \subseteq W_{\le L - 1}$ contains **no leaf pieces** $B_{F_b}, u'_b$ ($b$ at level $L$).
3. **(Carry rank bound via `S0165`):** If $W_{e - 2r - 1} = W_{\le L - r}$ (which holds whenever every block at level $L - r$ has a deep descendant leaf with $z_b \ne n_b$ and $e = 2(L+1)$), then the carry $c_{e - 2r - 1} = \varpi^{2r} t_{\le L - r}$ is a scalar multiple of the truncated-spine vector $t_{\le L - r}$ of Theorem 2.5, so Theorem 2.5(1) directly bounds the carry rank:
   $$\chi(c_{e - 2r - 1}) = \chi(t_{\le L - r}) \le |W_{e - 2r - 1}| - \sum_{k=0}^{L - r - 1} \beta_k + \beta^{\mathrm{nf}}_{L - r},$$
   violating `S0165`'s requirement $\chi(c_{e - 2r - 1}) = |W_{e - 2r - 1}|$ whenever $\beta^{\mathrm{nf}}_{L - r} < \sum_{k=0}^{L - r - 1} \beta_k$.

*Proof.*
(1) By `S0923` (Route 16 Lemma 3.1), at level $L$ every leaf $b$ has $x_{F_b} = \frac{1}{2}\epsilon_b(z_b + n_b)$ and $y_b = \frac{1}{2}\epsilon_b(z_b - n_b)$ with $z_b, n_b \in \{0,1\}$, so $2 x_{F_b}, 2 y_b \in \mathbb{Z}$ and $-v_\varpi(x_{F_b}), -v_\varpi(y_b) \le v_\varpi(2) = 2$. By downward induction on $k$ from $L-1$ to $0$, the recurrence $x_{F_b} = \frac{1}{2}(\epsilon_b(g_1 + n_b) - x_{F'_1})$ and $y_b = \frac{1}{2}(\epsilon_b(g_1 - n_b) - x_{F'_1})$ (`S0923`) gives $2^{L - k + 1} x_{F_b}, 2^{L - k + 1} y_b \in \mathbb{Z}$, hence $-v_\varpi(x_{F_b}), -v_\varpi(y_b) \le 2(L - k + 1)$.
(2) By (1), every piece owned by a block at level $k > L - r$ has $-v_\varpi(b_l) \le 2(L - k + 1) \le 2r$, so it cannot belong to $W_{e - 2r - 1} = \{l : -v_\varpi(b_l) \ge 2r + 1\}$. Thus $W_{e - 2r - 1} \subseteq W_{\le L - r}$.
(3) When $W_{e - 2r - 1} = W_{\le L - r}$, by definition $c_{e - 2r - 1} = \varpi^{2r} \sum_{l \in W_{e - 2r - 1}} b_l s_l = \varpi^{2r} t_{\le L - r}$, so scale-invariance of $\chi$ and Theorem 2.5(1) give the bound, which contradicts `S0165`(2) ($\chi(c_j) = |W_j|$) if $\beta^{\mathrm{nf}}_{L - r} < \sum_{k=0}^{L - r - 1} \beta_k$. $\square$

---

## 4. Proposed cards (`attacks/round30-structure/cards-23/`)

| Card ID | Kind | Status | Title / Content |
|---|---|---|---|
| `S2120` | proposition | proved | Prop 1.1: Exact cell-closure decomposition $V^{\mathrm{cell}} = \bigoplus_{T \in \mathcal{T}} V(C_T)$, $L_{B^{\mathrm{cell}}} = \bigoplus_{T \in \mathcal{T}} \Lambda_T$, $\dim V^{\mathrm{cell}} = \sum_{T \in \mathcal{T}} \rho_T$ |
| `S2121` | theorem | proved | Thm 1.2: Private-cell rigidity for $0/1$ targets ($t|_{C_{\{l\}}} \equiv 1$, $b_l \in \mu_4$, $v_\varpi(b_l) = 0$, $\tau_l|_{C_{\{l\}}} \equiv 1$, density $>3/4 \Rightarrow f_l = \mathbf{1}_{A_l}$) |
| `S2122` | theorem | proved | Thm 1.3: Complete classification of $2$-way overlap cells $C_{\{l,l'\}}$ for $0/1$ targets ($\rho_T=1$ cancellation/constant-sum vs. $\rho_T=2$ depth-$2$ sieve, depth-$1$ Gaussian split, depth-$0$ unit pair) |
| `S2123` | proposition | proved | Prop 1.4: $k$-way cell $0/1$ Cramer cofactor valuation bound $v_\varpi(\Delta_l) \ge \max(\rho_T - 2, w - 1)$ (resp. $2\max(\rho_T - 2, w - 1)$ real) |
| `S2124` | theorem | proved | Thm 2.1: Pinned-Piece Theorem ($l \in T \setminus K_T \Rightarrow -v_\varpi(b_l) \le \epsilon_T(V,t) \le s(\rho_T)$; deep pieces above $e_{\mathrm{loc}}$ lie in $K_T$ on every cell $T \ni l$) |
| `S2125` | theorem | proved | Thm 2.2: Saturated Local Kernel Theorem ($\varpi^e b|_T \equiv \tilde{\kappa}_T \pmod{\varpi^{e - e_{\mathrm{loc}}} R^T}$ with $\tilde{\kappa}_T \in \ker_R(N_T)$ on every cell $T$) |
| `S2126` | theorem | proved | Thm 2.3: Universal Bridge-Forest Gluing and Forced Cell-Constancy Dichotomy (arbitrary Clifford phases, no level coordinates) |
| `S2127` | theorem | proved | Thm 2.5: Truncated-Spine Edge Theorem ($M - \chi(t) \ge \sum_{k=0}^{k_0 - 1} \beta_k - \beta^{\mathrm{nf}}_{k_0}$ for every cut level $k_0$, with $\beta^{\mathrm{nf}}_{k_0} \le \beta^{\mathrm{br}}_{k_0}$ for $k_0 < L$) |
| `S2128` | proposition | proved | Cor 2.6: Fan chains with $L \ge 2$ and arbitrary (parallel or unpairable) doubly non-flat leaves never attain rank for $0/1$ vectors (settles `S1063` negatively for $L \ge 2$) |
| `S2129` | theorem | proved | Thm 2.7: `S0925` holds with $C = 2$ ($e^{\min}(V,t) \le 2\log_2 M$) on all same-mode sign chains satisfying `S0920`(i),(iii) with arbitrary quadratics and arbitrary leaves (settles `S1222` negatively) |
| `S2130` | theorem | proved | Thm 3.1: Cell structure and interface localization of valuation-class carries $c_j$ (`S0165`) |
| `S2131` | proposition | proved | Prop 3.2: Valuation prefixes $W_{e-2r-1} \subseteq W_{\le L-r}$ as truncated spines in same-mode chains |

---

## 5. Hand-back

**Status: DONE.** Pure asymptotic theory and structural proofs; no ledger edits; proposed cards `S2120`–`S2131` in `attacks/round30-structure/cards-23/`.

1. **Cell decomposition of $0/1$ targets (§1, Proved; `S2120`–`S2123`).**
   - `S2120` (Prop 1.1): Boolean Möbius inversion shows $\tau_l \mathbf{1}_{C_T} \in L_{B^{\mathrm{cell}}}$ for every realised cell $T \in \mathcal{T}$ and $l \in T$, yielding the exact direct-sum decompositions $V^{\mathrm{cell}} = \bigoplus_{T \in \mathcal{T}} V(C_T)$ and $L_{B^{\mathrm{cell}}} = \bigoplus_{T \in \mathcal{T}} \Lambda_T$, with $\dim V^{\mathrm{cell}} = \sum_{T \in \mathcal{T}} \rho_T$.
   - `S2121` (Thm 1.2): On any private cell $C_{\{l\}} \ne \emptyset$ of a $0/1$ decomposition with $b_l \ne 0$, $t|_{C_{\{l\}}} \equiv 1$, $b_l \in \mu_4$ ($v_\varpi(b_l) = 0$), and (after absorbing $b_l$) $\tau_l|_{C_{\{l\}}} \equiv 1$, killing the affine phase $\lambda_l$ on $\mathrm{aff}(C_{\{l\}})$ and forcing $f_l = \mathbf{1}_{A_l}$ on $A_l$ whenever $|C_{\{l\}}| > \frac{3}{4}|A_l|$.
   - `S2122` (Thm 1.3): Complete classification of $2$-way cells $C_{\{1,2\}}$ for $0/1$ targets: if $\rho_T = 2$, $\omega = \tau_2/\tau_1$ is constant on $\{t=0\} \cap C_T$, and up to $\mu_4$-units $(b_1, b_2)$ is one of $(1/2, 1/2)$ (depth $2$), $((1-i)/2, (1+i)/2)$ (depth $1$), or $(-1\pm i, 2\mp i)$ (depth $0$), so $v_\varpi(b_1) = v_\varpi(b_2) \in \{0, -1, -2\}$.
   - `S2123` (Prop 1.4): On $k$-way cells, row subtraction on the $0/1$ column gives $v_\varpi(\Delta_l) \ge \max(\rho_T - 2, w - 1)$ (resp. $2\max(\rho_T - 2, w - 1)$ real).
2. **Glue-rank vs. rank-deficit tradeoff (§2, Proved; `S2124`–`S2126`).**
   - `S2124` (Thm 2.1, Pinned-Piece Theorem): Any piece $l$ with $s_l|_{C_T} \notin \mathrm{span}_K\{s_m|_{C_T} : m \in T \setminus \{l\}\}$ on some cell $C_T$ has $-v_\varpi(b_l) \le \epsilon_T(V,t) \le s(\rho_T) \le e(B^{\mathrm{cell}})$.
   - `S2125` (Thm 2.2, Saturated Local Kernel Theorem): For $\Delta e = e(B,t) - e_{\mathrm{loc}}(t) \ge 0$, $\varpi^e b|_T \equiv \tilde{\kappa}_T \pmod{\varpi^{\Delta e} R^T}$ for an integral kernel vector $\tilde{\kappa}_T \in \ker_R(N_T)$ on every cell $T$.
   - `S2126` (Thm 2.3): In any bridge forest with arbitrary Clifford phases $\tau_p$, non-constancy of $\tau_p$ on $N_p$ or $F_b$ makes $\rho = 2$ and pins bridge depth at $\le 2$; thus depth $> 2$ propagation forces cell-constancy ($\rho_{N_p} \le 1, \rho_{F_b} = 1$), automatically triggering the $0/1$ forest-gluing rank loss.
3. **Truncated-Spine Edge Theorem — settles `S1063`, `S1222`, and proves `S0925` ($C=2$) on all same-mode chains (§2.4, Proved; `S2127`–`S2129`).**
   - `S2127` (Thm 2.5): Cutting at ANY level $k_0 \in \{0, \dots, L\}$ (keeping the $2\sum_{k > k_0} \beta_k$ basis states above $k_0$ untouched and applying the edge lemma on levels $\le k_0$) gives $M - \chi(t) \ge \sum_{k=0}^{k_0 - 1} \beta_k - \beta^{\mathrm{nf}}_{k_0}$, with $\beta^{\mathrm{nf}}_{k_0} \le \beta^{\mathrm{br}}_{k_0}$ for $k_0 < L$ (since $Z_p = \bigsqcup_{b \in \mathrm{ch}(p)} F_b$ is a single flat whenever $|\mathrm{ch}(p)| = 1$!).
   - `S2128` (Cor 2.6): Settles `S1063` negatively for all $L \ge 2$ and all $s \ge 1$ (parallel or unpairable leaves).
   - `S2129` (Thm 2.7): If $\chi(t) = M$ in ANY same-mode chain satisfying `S0920`(i),(iii), then $\beta_{k_0} \ge \beta^{\mathrm{nf}}_{k_0} \ge \sum_{k < k_0} \beta_k$ for all $1 \le k_0 \le L'$, forcing $\sum_{k \le L'} \beta_k \ge 2^{L'} \beta_0$, $M \ge 2^{L'+1}$, and $e^{\min}(V,t) \le 2(L'+1) \le 2\log_2 M$. This proves `S0925` with $C = 2$ on all same-mode chains and settles `S1222` negatively.
4. **Carry recursion & cell structure (§3, Proved; `S2130`–`S2131`).**
   - `S2130` (Thm 3.1): For $j < e - e_{\mathrm{loc}}$, $c_j|_{C_T} \in \Lambda_T$ on pure-$W_j$ cells ($\epsilon_T(V_{W_j}, c_j) = 0$), and $c_j|_{C_T} \notin \Lambda_S(C_T)$ on interface cells requires $V_S(C_T) \cap V_U(C_T) \ne \{0\}$.
   - `S2131` (Prop 3.2): In same-mode chains, $W_{e-2r-1} \subseteq W_{\le L-r}$, linking `S0165` directly to Theorem 2.5.
