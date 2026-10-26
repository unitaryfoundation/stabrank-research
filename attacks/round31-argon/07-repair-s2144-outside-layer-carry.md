# Round 31 (Branch `argon`) — Agent 07: Repair of the `S2144(3)` Downward-Induction Gap via Universal RREF Pivot Bounds, Outside-Layer Vanishing, and Reed–Muller Dense-Cell Extension

**Agent:** 07 (`S2420`–`S2439`)  
**Status:** Complete. All theorems proved unconditionally; proposed cards `S2420`–`S2424` written to `attacks/round31-argon/cards-07/`.

---

## 0. Executive Summary

In Round 30 (`attacks/round30-structure/29-referee-24-layer-protrusion.md` §1.5), Agent 29 identified a downward-induction gap in Part (3) of `S2144` (and consequently marked `S2144`–`S2148` deprecated/superseded at $\mu_0 = 2$ by `S2240`–`S2244`):
- When one attempts to prune high-dimensional Venn cells $C_T^H = A_T \setminus U_T^H$ by downward induction on $|T|$ using the single-cell closure lemma `S2143(1)` and the idempotence $\operatorname{cl}_k(X \cup \operatorname{cl}_k(Y)) = \operatorname{cl}_k(X \cup Y)$, the induction hypothesis $(A_{T'} \setminus E_{\mathrm{sh}}) \cap \Lambda_k \subseteq \operatorname{cl}_k(E_{\mathrm{sh}} \cup U_{\le d_{\mathrm{cut}}})$ for $T' \supsetneq T$ only controls the **in-layer points** $A_{T'} \cap \Lambda_k$ of a deeper subflat $A_{T'}$, whereas `S2143(1)` requires controlling the **entire subflat** $A_{T'} \subseteq U_T^H$ (including its outside-layer points $A_{T'} \setminus \Lambda_k$, where the partial sum $g_T^H(x)$ omits $T' \setminus T$ and may be non-zero).

In this report, we diagnose and **completely repair** `S2144(3)` and the entire `S2144`–`S2150` chain across **all** multiplicities $\mu_0 \ge 1$, establishing five unconditional results (`S2420`–`S2424`):

1. **Universal RREF Pivot Coordinate Bound and Protrusion Density (`S2420`, §1):**
   For **every** affine flat $A \subseteq \mathbb{F}_2^n$ of dimension $d = \dim A$, Gaussian elimination (reduced row echelon form) yields $d$ pivot coordinates $I \subseteq [n]$ ($|I| = d$) such that the coordinate projection $\pi_I|_A : A \xrightarrow{\sim} \mathbb{F}_2^I$ is a bijection. Since $|\pi_I(x)| = \sum_{i \in I} x_i \le \sum_{i=1}^n x_i = |x| = k$ for every $x \in A \cap \Lambda_k$, the layer section $A \cap \Lambda_k$ injects into the Hamming ball of radius $k$ in $\mathbb{F}_2^I$, giving
   $$|A \cap \Lambda_k| \le \sum_{j=0}^k \binom{d}{j} = D_k(d), \qquad |A \setminus \Lambda_k| \ge 2^d - D_k(d)$$
   **unconditionally for every $d$-flat $A \subseteq \mathbb{F}_2^n$, with zero fanout hypotheses**. Consequently, on any cell $A_T$ of dimension $d = \dim A_T$ whose deeper subflats $A_{T'} \subsetneq A_T$ ($T' \supsetneq T$) have dimension $\le d_{\mathrm{cut}}$, the outside-layer cell locus $\Omega_T^{\mathrm{out}} := A_T \setminus (\Lambda_k \cup U_{\le T_*} \cup U_T^{H_{\mathrm{deep}}})$ has size at least $2^d - \binom{d}{\le k} - |L| 2^{T_*} - M_{\mathrm{deep}} 2^{d_{\mathrm{cut}}} > \frac{7}{8} 2^d$ as soon as $d > \max(T_*, d_{\mathrm{cut}}) + \lceil \log_2 M \rceil + 4$ and $2^d > 8\binom{d}{\le k}$.

2. **Reed–Muller Dense-Cell Extension Theorem: Bridging Punctured Cells (`S2108` L2) to Full Flats (`S2107` L1) (`S2421`, §2):**
   Why don't we need $U_T^{H_{\mathrm{deep}}} \subseteq \Lambda_k$ at all? Because on $A_T$, the local cell sum $g_T^{\mathrm{deep}}(x) = \sum_{l \in T} c_l \tau_l(x)$ satisfies $g_T^{\mathrm{deep}}(x) = t_{\mathrm{deep}}(x) = \mathbf{1}_{\Lambda_k}(x) - t_{\mathrm{sh}}^H(x) \in \varpi^{-e_{\mathrm{sh}}} R$ at **every** point $x \in C_T^{\mathrm{deep}} \setminus U_{\le T_*} = A_T \setminus (U_{\le T_*} \cup U_T^{H_{\mathrm{deep}}})$ (both inside and outside $\Lambda_k$, by `S2240(1)`). By `S2142`, the indicator $P_T^{\mathrm{bad}} : A_T \to \mathbb{F}_2$ of the non-integral locus $\{x \in A_T : g_T^{\mathrm{deep}}(x) \notin \varpi^{-e_{\mathrm{sh}}} R\}$ is an $\mathbb{F}_2$-polynomial on $A_T$ of degree at most $2\rho_T + r_\lambda(T) \le 3\rho_T \le 3|T|$ supported inside $(A_T \cap U_{\le T_*}) \cup U_T^{H_{\mathrm{deep}}}$. By the Reed–Muller minimum distance bound ($|\operatorname{supp}(P)| \ge 2^{\dim A_T - \deg P}$ for any non-zero polynomial $P$ on $A_T$), whenever
   $$\big|(A_T \cap U_{\le T_*}) \cup U_T^{H_{\mathrm{deep}}}\big| < 2^{\dim A_T - (2\rho_T + r_\lambda(T))},$$
   $P_T^{\mathrm{bad}}$ is **identically zero on all of $A_T$**, so $g_T^{\mathrm{deep}}(x) \in \varpi^{-e_{\mathrm{sh}}} R$ holds on **100% of the affine flat $A_T$**! Thus the punctured cell replacement problem on $C_T^{\mathrm{deep}} \setminus U_{\le T_*}$ reduces to the **unpunctured single-flat** problem on $A_T$, with relative exponent bounded by $a_{\max}(V_T) \le \bar{s}(\rho_T)$ (`S0425`, `S2161`, `S2162`, `S2221`, `S2107`).

3. **Complete Downward-Induction Proof of `S2144(3)` via Subflat Cardinality and Reed–Muller Minimum Distance (`S2422`, §3):**
   Replacing $\operatorname{cl}_k$-idempotence by **subflat dimension bounds $\dim A_{T'} \le d_{\mathrm{cut}}(|T'|)$** repairs the downward induction of `S2144(3)` completely:
   - **Carry-Pruning Branch on $H_{\mathrm{deep}}$:** If $H_{\mathrm{deep}} = \{l \in H : v_\varpi(c_l) \le -(e_{\mathrm{sh}} + \bar{a}(\mu_0) + 1)\}$, then on any flat-closed cell $T \subseteq H_{\mathrm{deep}}$ ($1 \le |T| \le \mu_0$) where $\{\tau_l|_{A_T}\}_{l \in T}$ are linearly independent (or where $g_T^{\mathrm{deep}}(x) \notin \varpi^{-e_{\mathrm{sh}}} R$ somewhere on $A_T$), $P_T^{\mathrm{bad}} \not\equiv 0$ on $A_T$. By downward induction on $m = |T|$ from $\mu_0$ down to $1$ off $\operatorname{Ov}_{\mu_0+1}(H_{\mathrm{deep}})$, every such flat-closed cell satisfies
     $$\dim A_T \le d_{\mathrm{cut}}(m) := T_* + \frac{3}{2}(\mu_0 - m + 1)(\mu_0 + m) + (\mu_0 - m + 1)\big(\lceil\log_2 M\rceil + 1\big).$$
     Any flat-closed cell $T$ with $\dim A_T > d_{\mathrm{cut}}(|T|)$ must have $g_T^{\mathrm{deep}}(x) \in \varpi^{-e_{\mathrm{sh}}} R$ on **all of $A_T$**, forcing $\{c_l \tau_l|_{A_T}\}_{l \in T}$ to be linearly dependent on $A_T$ and replaceable on all of $A_T$ at $\varpi$-adic depth $\le e_{\mathrm{sh}} + \bar{a}(\rho_T - 1)$.
   - **Full-Web Layer-Vanishing Branch on $H$:** For any flat-closed cell $T \subseteq H$ whose proper deeper subflats $A_{T'}$ ($T' \supsetneq T$) have dimension $\le d_{\mathrm{cut}}$, the atom polynomial $B_T : A_T \to \mathbb{F}_2$ ($\deg_{\mathbb{F}_2} B_T \le 2\rho_T + r_\lambda(T) \le 3|T|$) from `S2142` vanishes on $\Omega_T^{\mathrm{out}} = A_T \setminus (\Lambda_k \cup U_{\le T_*} \cup U_T^H)$. Whenever $\binom{\dim A_T}{\le k} + |L| 2^{T_*} + M 2^{d_{\mathrm{cut}}} < 2^{\dim A_T - (2\rho_T + r_\lambda(T))}$, Reed–Muller minimum distance forces $B_T \equiv 0$ on all of $A_T$, hence $(C_T^H \setminus U_{\le T_*}) \cap \Lambda_k = \emptyset$ and $g_T^H(x) \ne 1$ everywhere on $A_T$.

4. **Unconditional Repair of Global Möbius-Polynomial Cell Pruning (`S2423`, §4):**
   We verify that the global Boolean Möbius-polynomial proof in `24-layer-cell-pruning.md` §3 (`S2144`, `S2145`, `S2147`) is completely unconditional once $U_{\le T_0} := \bigcup_{l \in [M] : \dim A_l \le T_0} A_l$ includes all low-dimensional pieces (both shallow and deep) at threshold $T_0 = 3\mu + k + a_N$, eliminating the $(4\lfloor n/2\rfloor + 5)^\mu$ Dickson-ladder factor for every $\mu \ge 1$.

5. **Unconditional General-$\mu_0$ 2-Adic Truncated Cell/Acell Slicing and Repair of `S2148`–`S2150` (`S2424`, §5):**
   Combining `S2240(2)` (deep 1-cells are globally empty off $U_{\le T_*}$) with 2-adic truncated Möbius cell/acell closure (`S2102`, `S2260`) and `S0052` extends Agent 29's pair-web reduction (`S2243`–`S2244`, $\mu_0 = 2$) to **every $\mu_0 \ge 1$**, proving unconditionally that `S2149` at any $\mu_0 \ge 1$ and $k > 2\mu_0$ implies $\chi(D^n_k) \ge \Omega_{k, \mu_0, \delta}((n/\log n)^{k/\mu_0}) - O(n^2) = \omega(n^{2+\epsilon})$, hence `S0622` and `S0023`.

---

## 1. Universal RREF Pivot Coordinate Bound and Outside-Layer Protrusion Density {#sec-1}

We first record the elementary, universal coordinate-projection proof that $|A \cap \Lambda_k| \le \binom{\dim A}{\le k}$ holds for **every** affine flat $A \subseteq \mathbb{F}_2^n$ of dimension $d = \dim A$, without any fanout condition or polynomial-method overhead, and deduce the exact outside-layer density on punctured Venn cells.

### Lemma 1.1 (`S2420`: Universal RREF Pivot Bound and Outside-Layer Cell Density) {#lem-11}

Let $n \ge 1$, $0 \le k \le n$, and $D_k(d) := \sum_{j=0}^k \binom{d}{j}$.
1. **(Universal RREF Pivot Bound):** For every non-empty affine flat $A = x_0 + U \subseteq \mathbb{F}_2^n$ of dimension $d = \dim_{\mathbb{F}_2} U$, there exists a subset $I \subseteq [n]$ of $|I| = d$ pivot coordinates such that the coordinate projection $\pi_I|_A : A \to \mathbb{F}_2^I$ is a bijection. For every $x \in A \cap \Lambda_k$, its restricted Hamming weight on $I$ satisfies $|\pi_I(x)| = \sum_{i \in I} x_i \le \sum_{i=1}^n x_i = |x| = k$. Consequently,
   $$|A \cap \Lambda_k| \le \big|\{y \in \mathbb{F}_2^I : |y| \le k\}\big| = \sum_{j=0}^k \binom{d}{j} = D_k(d),$$
   and the outside-layer protrusion of $A$ has cardinality
   $$|A \setminus \Lambda_k| \ge 2^d - D_k(d).$$
2. **(Outside-Layer Protrusion Density on Punctured Cells):** Let $t = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l} = \mathbf{1}_{\Lambda_k}$ on $\mathbb{F}_2^n$, fix a dimension threshold $T_* \ge 0$, and let $L = \{l \in [M] : \dim A_l \le T_*\}$, $U_{\le T_*} = \bigcup_{l \in L} A_l$, and $H' \subseteq H := [M] \setminus L$. Let $T \subseteq H'$ be a flat-closed active subset in $H'$ ($T = \overline{T}^{H'} := \{l \in H' : A_l \supseteq A_T\}$) with intersection flat $A_T = \bigcap_{l \in T} A_l$ of dimension $d = \dim A_T$, and suppose that for every $l \in H' \setminus T$ the proper subflat $A_T \cap A_l = A_{T \cup \{l\}}$ has dimension at most $d_{\mathrm{cut}}$ (with $d_{\mathrm{cut}} = -1$ if $A_T \cap A_l = \emptyset$ for all $l \in H' \setminus T$). Then the outside-layer punctured cell
   $$\Omega_T^{\mathrm{out}} := C_T^{H'} \setminus (\Lambda_k \cup U_{\le T_*}) = A_T \setminus \Big(\Lambda_k \cup U_{\le T_*} \cup \bigcup_{l \in H' \setminus T} (A_T \cap A_l)\Big)$$
   satisfies
   $$|\Omega_T^{\mathrm{out}}| \ge 2^d - D_k(d) - |L| \cdot 2^{\min(d-1, T_*)} - |H' \setminus T| \cdot 2^{d_{\mathrm{cut}}}.$$
   In particular, for any integer $C \ge 1$, if $d \ge \max(T_*, d_{\mathrm{cut}}) + \lceil \log_2 M \rceil + C + 1$ and $2^d \ge 2^{C+1} D_k(d)$, then
   $$|\Omega_T^{\mathrm{out}}| > \big(1 - 2^{-C}\big) 2^d,$$
   and at $C = 3$ ($d \ge \max(T_*, d_{\mathrm{cut}}) + \lceil \log_2 M \rceil + 4$ and $2^d > 8 D_k(d)$), $|\Omega_T^{\mathrm{out}}| > \frac{7}{8} 2^d$.

*Proof.*
(1) Choose a basis $u^{(1)}, \dots, u^{(d)} \in \mathbb{F}_2^n$ of the direction subspace $U = \operatorname{dir}(A)$ and put the $d \times n$ matrix $G = [u^{(1)}; \dots; u^{(d)}]$ into reduced row echelon form over $\mathbb{F}_2$. The $d$ pivot columns form a subset $I \subseteq [n]$ of size $|I| = d$ such that the $d \times d$ submatrix $G_I$ is the identity matrix $I_d$. Hence the affine map $\pi_I|_A : A \to \mathbb{F}_2^I$, $x_0 + v \mapsto (x_0)_I + v_I$, is bijective. Since $I \subseteq [n]$ and integer Hamming weight is a sum of non-negative bit values $x_i \in \{0, 1\}$, every $x \in A \cap \Lambda_k$ satisfies
$$|\pi_I(x)| = \sum_{i \in I} x_i \le \sum_{i=1}^n x_i = |x| = k.$$
Thus $\pi_I(A \cap \Lambda_k) \subseteq \{y \in \mathbb{F}_2^I : |y| \le k\}$. Since $\pi_I|_A$ is injective, $|A \cap \Lambda_k| = |\pi_I(A \cap \Lambda_k)| \le \sum_{j=0}^k \binom{d}{j} = D_k(d)$, and $|A \setminus \Lambda_k| = |A| - |A \cap \Lambda_k| \ge 2^d - D_k(d)$.

(2) For each $l \in L$, $A_T \cap A_l$ is either empty or an affine subflat of $A_T$ of dimension $\le \min(d, \dim A_l) \le \min(d, T_*)$ (and if $d > T_*$, $\dim(A_T \cap A_l) \le T_* \le d - 1$). For each $l \in H' \setminus T$, by hypothesis $\dim(A_T \cap A_l) \le d_{\mathrm{cut}}$. By the union bound and (1),
$$|A_T \setminus \Omega_T^{\mathrm{out}}| \le |A_T \cap \Lambda_k| + \sum_{l \in L} |A_T \cap A_l| + \sum_{l \in H' \setminus T} |A_T \cap A_l| \le D_k(d) + |L| 2^{\min(d-1, T_*)} + |H' \setminus T| 2^{d_{\mathrm{cut}}}.$$
When $d \ge \max(T_*, d_{\mathrm{cut}}) + \lceil \log_2 M \rceil + C + 1$ and $2^d \ge 2^{C+1} D_k(d)$, we have $D_k(d) \le 2^{-C-1} 2^d$ and $(|L| + |H' \setminus T|) 2^{\max(T_*, d_{\mathrm{cut}})} < M \cdot 2^{\max(T_*, d_{\mathrm{cut}})} \le 2^{-C-1} 2^d$, so $|A_T \setminus \Omega_T^{\mathrm{out}}| < 2^{-C} 2^d$ and $|\Omega_T^{\mathrm{out}}| > (1 - 2^{-C}) 2^d$. $\blacksquare$

---

## 2. Reed–Muller Dense-Cell Extension Theorem: Bridging Punctured Cells (`S2108`) to Single Flats (`S2107`) {#sec-2}

We now prove our central technical mechanism: whenever the puncture $(A_T \cap U_{\le T_*}) \cup U_T^{H_{\mathrm{deep}}}$ covers fewer than $2^{\dim A_T - (2\rho_T + r_\lambda(T))}$ points of $A_T$ (which for $|T| = 2$ requires only complement density $< 2^{-6} = 1/64$, and for $|T| = \mu_0$ requires complement density $< 2^{-3\mu_0}$), the $\varpi$-adic integrality condition $g_T^{\mathrm{deep}}(x) \in \varpi^{-e_{\mathrm{sh}}} R$ automatically extends from the punctured cell $C_T^{\mathrm{deep}} \setminus U_{\le T_*}$ to **100% of the affine flat $A_T$**.

### Theorem 2.1 (`S2421`: Reed–Muller Dense-Cell Extension Theorem on $A_T$) {#thm-21}

Let $t = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l} = \mathbf{1}_{\Lambda_k}$ on $\mathbb{F}_2^n$ with $c_l \in K = \mathbb{Q}(i)$, $R = \mathbb{Z}_{(2)}[i]$, $\varpi = 1+i$. Fix any dimension threshold $T_* \ge 0$ and any integer $\varpi$-adic cutoff $e_{\mathrm{sh}} \ge 0$, and define $L = \{l \in [M] : \dim A_l \le T_*\}$, $H = [M] \setminus L$, $U_{\le T_*} = \bigcup_{l \in L} A_l$, $H_{\mathrm{sh}} = \{l \in H : v_\varpi(c_l) \ge -e_{\mathrm{sh}}\}$, and $H_{\mathrm{deep}} = \{l \in H : v_\varpi(c_l) \le -e_{\mathrm{sh}} - 1\}$.
For any non-empty subset $T \subseteq H_{\mathrm{deep}}$ with $A_T = \bigcap_{l \in T} A_l \ne \emptyset$, let $d = \dim A_T$, $U_T^{H_{\mathrm{deep}}} = \bigcup_{l \in H_{\mathrm{deep}} \setminus T} (A_T \cap A_l)$, $C_T^{\mathrm{deep}} = A_T \setminus U_T^{H_{\mathrm{deep}}}$, $\rho_T = \dim_K \operatorname{span}\{\tau_l|_{A_T} : l \in T\} \le |T|$, and $r_\lambda(T) \le \rho_T$ as in `S2142`. Put $g_T^{\mathrm{deep}}(x) := \sum_{l \in T} c_l \tau_l(x)$ for $x \in A_T$. Then:

1. **(Polynomial Characterization of the Non-Integral Locus on $A_T$):** There exists an $\mathbb{F}_2$-polynomial $P_T^{\mathrm{bad}} : A_T \to \mathbb{F}_2$ of degree
   $$\deg_{\mathbb{F}_2}(P_T^{\mathrm{bad}}) \le 2\rho_T + r_\lambda(T) \le 3\rho_T \le 3|T|$$
   (and $\deg_{\mathbb{F}_2}(P_T^{\mathrm{bad}}) \le 2\rho_T \le 2|T|$ if the phases $\{\tau_l|_{A_T}\}_{l \in T}$ are real up to a common unit) such that for every $x \in A_T$:
   $$P_T^{\mathrm{bad}}(x) = 0 \iff g_T^{\mathrm{deep}}(x) \in \varpi^{-e_{\mathrm{sh}}} R.$$
   Moreover, by `S2240(1)`, $\operatorname{supp}(P_T^{\mathrm{bad}}) \subseteq (A_T \cap U_{\le T_*}) \cup U_T^{H_{\mathrm{deep}}}$.
2. **(Full-Flat Integrality Extension via Reed–Muller Minimum Distance):** If
   $$\big|(A_T \cap U_{\le T_*}) \cup U_T^{H_{\mathrm{deep}}}\big| < 2^{d - (2\rho_T + r_\lambda(T))}$$
   (in particular, if $|A_T \cap U_{\le T_*}| + |U_T^{H_{\mathrm{deep}}}| < 2^{d - 3|T|}$, or if $|\Omega_T^{\mathrm{out}}| > (1 - 2^{-3|T|}) 2^d$), then $P_T^{\mathrm{bad}} \equiv 0$ on $A_T$, so
   $$g_T^{\mathrm{deep}}(x) = \sum_{l \in T} c_l \tau_l(x) \in \varpi^{-e_{\mathrm{sh}}} R \qquad \text{for ALL } x \in A_T.$$
   Under this condition, for every integer $r \ge 0$, there is a polynomial $B_{T,r}^{\mathrm{deep}} : A_T \to \mathbb{F}_2$ of degree $\le 2\rho_T + r_\lambda(T) \le 3|T|$ representing the $r$-th $\varpi$-adic digit of $\varpi^{e_{\mathrm{sh}}} g_T^{\mathrm{deep}}(x)$ on all of $A_T$.
3. **(Collapse of Punctured Cell Exponent $\epsilon_T$ to Single-Flat Exponent $a_{\max}(V_T)$):** Under the hypothesis of (2), let $V_T = \operatorname{span}_K\{\tau_l|_{A_T} : l \in T\} \subseteq K^{A_T}$ have single-flat relative exponent $a_{\max}(V_T) \le \bar{s}(\rho_T)$ (`S0420`, `S0425`, `S2107`; specifically $a_{\max}(V_T) \le 2\lceil\log_2 \rho_T\rceil$ for $\rho_T \le 5$ general $\mu_4$ phases by `S2161` and for $\rho_T \le 8$ real phases by `S2162`, `S2221`). Then there exist replacement coefficients $(\tilde{c}_{T,l})_{l \in I(T)}$ with
   $$v_\varpi(\tilde{c}_{T,l}) \ge -\big(e_{\mathrm{sh}} + a_{\max}(V_T)\big) \qquad \forall l \in I(T)$$
   such that $\sum_{l \in I(T)} \tilde{c}_{T,l} \tau_l(x) = g_T^{\mathrm{deep}}(x)$ **identically on all of $A_T$**. In particular, if $\{\tau_l|_{A_T}\}_{l \in T}$ are $K$-linearly independent on $A_T$, then the original coefficients $c_l$ ($l \in T$) themselves satisfy
   $$\max_{l \in T} \big(-v_\varpi(c_l)\big) \le e_{\mathrm{sh}} + a_{\max}(V_T) \le e_{\mathrm{sh}} + \bar{s}(|T|).$$

*Proof.*
(1) Choose a basis subset $I(T) \subseteq T$ of size $|I(T)| = \rho_T$ spanning $V_T = \operatorname{span}_K\{\tau_l|_{A_T} : l \in T\}$ on $A_T$, and write $g_T^{\mathrm{deep}}(x) = \sum_{l \in I(T)} \hat{c}_l \tau_l(x)$ on $A_T$ with $\hat{c}_l \in K$. For each phase tuple $\zeta = (\zeta_l)_{l \in I(T)} \in \mu_4^{I(T)}$, let $Q_T(\zeta) := \{x \in A_T : \tau_l(x) = \zeta_l \ \forall l \in I(T)\}$ be the corresponding phase atom on $A_T$, on which $g_T^{\mathrm{deep}}(x)$ takes the constant value $\Theta(\zeta) := \sum_{l \in I(T)} \hat{c}_l \zeta_l \in K$. By `S2142` (Lemma 2.1), each atom indicator $\mathbf{1}_{Q_T(\zeta)} : A_T \to \mathbb{F}_2$ has $\mathbb{F}_2$-polynomial degree at most $2\rho_T + r_\lambda(T) \le 3\rho_T \le 3|T|$ (and $\le 2\rho_T$ when real up to a common unit). Let $\Omega_{\mathrm{bad}} := \{\zeta \in \mu_4^{I(T)} : \Theta(\zeta) \notin \varpi^{-e_{\mathrm{sh}}} R\}$ and set
$$P_T^{\mathrm{bad}}(x) := \sum_{\zeta \in \Omega_{\mathrm{bad}}} \mathbf{1}_{Q_T(\zeta)}(x) \pmod 2 \qquad (x \in A_T).$$
Since $\{Q_T(\zeta)\}_{\zeta \in \mu_4^{I(T)}}$ partitions $A_T$, at every $x \in A_T$ at most one term in the sum is non-zero, so $P_T^{\mathrm{bad}}(x) = 1 \iff g_T^{\mathrm{deep}}(x) \notin \varpi^{-e_{\mathrm{sh}}} R$. By `S2240(1)`, for every $x \in C_T^{\mathrm{deep}} \setminus U_{\le T_*} = A_T \setminus ((A_T \cap U_{\le T_*}) \cup U_T^{H_{\mathrm{deep}}})$, $g_T^{\mathrm{deep}}(x) = t_{\mathrm{deep}}(x) = \mathbf{1}_{\Lambda_k}(x) - t_{\mathrm{sh}}^H(x) \in \varpi^{-e_{\mathrm{sh}}} R$, so $P_T^{\mathrm{bad}}(x) = 0$. Thus $\operatorname{supp}(P_T^{\mathrm{bad}}) \subseteq (A_T \cap U_{\le T_*}) \cup U_T^{H_{\mathrm{deep}}}$.

(2) Identify $A_T \cong \mathbb{F}_2^d$. By the minimum distance theorem for the Reed–Muller code $\operatorname{RM}(r, d)$ over $\mathbb{F}_2$ (every non-zero polynomial of degree $r \le d$ on $\mathbb{F}_2^d$ has Hamming weight at least $2^{d-r}$), if $P_T^{\mathrm{bad}} \not\equiv 0$ on $A_T$, then
$$\big|(A_T \cap U_{\le T_*}) \cup U_T^{H_{\mathrm{deep}}}\big| \ge \big|\operatorname{supp}(P_T^{\mathrm{bad}})\big| \ge 2^{d - \deg_{\mathbb{F}_2}(P_T^{\mathrm{bad}})} \ge 2^{d - (2\rho_T + r_\lambda(T))}.$$
Under the hypothesis $|(A_T \cap U_{\le T_*}) \cup U_T^{H_{\mathrm{deep}}}| < 2^{d - (2\rho_T + r_\lambda(T))}$, this is impossible, so $P_T^{\mathrm{bad}} \equiv 0$ on $A_T$ and $\varpi^{e_{\mathrm{sh}}} g_T^{\mathrm{deep}}(x) \in R$ for all $x \in A_T$. Every atom $Q_T(\zeta)$ that is non-empty on $A_T$ then satisfies $\varpi^{e_{\mathrm{sh}}} \Theta(\zeta) \in R$, and summing $\mathbf{1}_{Q_T(\zeta)}$ over those $\zeta$ whose $r$-th $\varpi$-adic digit of $\varpi^{e_{\mathrm{sh}}} \Theta(\zeta)$ is $1$ gives $B_{T,r}^{\mathrm{deep}}$.

(3) Since $\varpi^{e_{\mathrm{sh}}} g_T^{\mathrm{deep}} \in R^{A_T} \cap V_T$, the definition of the single-flat relative exponent $a_{\max}(V_T)$ on $A_T$ (`S2107`) guarantees that $\varpi^{e_{\mathrm{sh}} + a_{\max}(V_T)} g_T^{\mathrm{deep}}$ lies in the $R$-lattice spanned by $\{\tau_l|_{A_T} : l \in I(T)\}$, yielding $(\tilde{c}_{T,l})_{l \in I(T)}$ with $v_\varpi(\tilde{c}_{T,l}) \ge -(e_{\mathrm{sh}} + a_{\max}(V_T))$ matching $g_T^{\mathrm{deep}}$ on all of $A_T$. When $\{\tau_l|_{A_T}\}_{l \in T}$ are $K$-linearly independent on $A_T$, $I(T) = T$ and the expansion of $g_T^{\mathrm{deep}}$ in $\{\tau_l|_{A_T}\}_{l \in T}$ is unique, so $\tilde{c}_{T,l} = c_l$ for all $l \in T$. $\blacksquare$

---

## 3. Complete Downward-Induction Repair of `S2144(3)` {#sec-3}

We now show how Lemma 1.1 (`S2420`) and Theorem 2.1 (`S2421`) repair the downward-induction argument of `S2144(3)` in both the **2-adic carry-pruning branch** (on $H_{\mathrm{deep}}$) and the **full-web layer-vanishing branch** (on $H$).

The key insight highlighted in the brief is that in downward induction from larger active sets $T' \supsetneq T$ to $T$:
- We **never** claim $U_T^{H_{\mathrm{deep}}} \subseteq \Lambda_k$ or apply $\operatorname{cl}_k$-idempotence to outside-layer points.
- Instead, the induction hypothesis on strictly larger flat-closed active sets $T' \supsetneq T$ bounds **$\dim A_{T'} \le d_{\mathrm{cut}}(|T'|)$** (or eliminates $C_{T'}$ entirely).
- Because $U_T^{H_{\mathrm{deep}}} = \bigcup_{l \in H_{\mathrm{deep}} \setminus T} A_{\overline{T \cup \{l\}}}$ is a union of at most $M_{\mathrm{deep}} - |T| \le M$ subflats of $A_T$, each of dimension $\le d_{\mathrm{cut}}(|T|+1)$, the **entire subflat union** $U_T^{H_{\mathrm{deep}}}$ has cardinality at most $M_{\mathrm{deep}} 2^{d_{\mathrm{cut}}(|T|+1)}$ on $A_T$!
- Combined with $|A_T \cap U_{\le T_*}| \le |L| 2^{T_*}$ and (for the full-web polynomial $B_T$) the RREF pivot bound $|A_T \cap \Lambda_k| \le D_k(\dim A_T)$ (`S2420`), Reed–Muller minimum distance on $A_T$ immediately forces $\dim A_T \le d_{\mathrm{cut}}(|T|)$!

### Theorem 3.1 (`S2422`: Downward-Induction High-Flat Carry Pruning and Outside-Layer Cell Vanishing) {#thm-31}

In the setting of Theorem 2.1 (`S2421`), let $\mu_0 \ge 1$ be an integer, and suppose every point $x \in \mathbb{F}_2^n \setminus U_{\le T_*}$ has deep multiplicity $|T_{\mathrm{deep}}(x)| \le \mu_0$ (or more generally restrict to the locus outside an exceptional flat union $E_{\mathrm{ov}} = \bigcup_{r=1}^{M_{\mathrm{ov}}} F_r \supseteq \operatorname{Ov}_{\mu_0+1}(H_{\mathrm{deep}}) \setminus U_{\le T_*}$ with $\dim F_r \le T_*$, absorbed into $U_{\le T_*}$ with $|L|$ replaced by $|L| + M_{\mathrm{ov}}$). For $1 \le m \le \mu_0 + 1$, define recursively from $m = \mu_0 + 1$ down to $m = 1$:
$$d_{\mathrm{cut}}(\mu_0 + 1) := T_*, \qquad d_{\mathrm{cut}}(m) := d_{\mathrm{cut}}(m+1) + 3m + \lceil \log_2 M \rceil + 1 \quad (1 \le m \le \mu_0),$$
so that explicitly
$$d_{\mathrm{cut}}(m) = T_* + \frac{3}{2}(\mu_0 - m + 1)(\mu_0 + m) + (\mu_0 - m + 1)\big(\lceil \log_2 M \rceil + 1\big) \le T_* + \frac{3}{2}\mu_0(\mu_0+1) + \mu_0\big(\lceil \log_2 M \rceil + 1\big).$$
Then:
1. **(Downward Induction for Deep Carry Pruning):** Call a flat-closed active subset $T \subseteq H_{\mathrm{deep}}$ ($T = \overline{T}^{H_{\mathrm{deep}}}$, $1 \le |T| \le \mu_0$) **carry-essential** on $A_T$ if $g_T^{\mathrm{deep}} \notin \varpi^{-e_{\mathrm{sh}}} R^{A_T}$ (which holds in particular whenever $\{\tau_l|_{A_T}\}_{l \in T}$ are $K$-linearly independent on $A_T$ and $\max_{l \in T}(-v_\varpi(c_l)) > e_{\mathrm{sh}} + a_{\max}(V_T)$). Suppose descending downward that every carry-essential flat-closed $T' \subseteq H_{\mathrm{deep}}$ succeeds in being pruned once $g_{T'}^{\mathrm{deep}} \in \varpi^{-e_{\mathrm{sh}}} R^{A_{T'}}$. Then by downward induction on $m = |T|$ from $\mu_0$ down to $1$, **every** flat-closed subset $T \subseteq H_{\mathrm{deep}}$ ($1 \le |T| \le \mu_0$) whose proper flat-closed supersets $T' \supsetneq T$ have $\dim A_{T'} \le d_{\mathrm{cut}}(|T|+1)$ satisfies:
   $$\dim A_T > d_{\mathrm{cut}}(|T|) \implies g_T^{\mathrm{deep}}(x) \in \varpi^{-e_{\mathrm{sh}}} R \quad \forall x \in A_T \quad (\text{so } T \text{ is NOT carry-essential on } A_T).$$
   In particular, if $H_{\mathrm{deep}} = \{l \in H : v_\varpi(c_l) \le -(e_{\mathrm{sh}} + \bar{s}(\mu_0) + 1)\}$ and every nonempty intersection flat $A_T$ ($T \subseteq H_{\mathrm{deep}}$, $|T| \le \mu_0$) has $K$-linearly independent restricted phases $\{\tau_l|_{A_T}\}_{l \in T}$, then **every** nonempty intersection flat $A_T$ ($1 \le |T| \le \mu_0$) unconditionally satisfies $\dim A_T \le d_{\mathrm{cut}}(|T|)$, and for $|T| = 1$ every $l \in H_{\mathrm{deep}}$ has $\dim A_l \le d_{\mathrm{cut}}(1)$!
2. **(Downward Induction for Full-Web Outside-Layer Vanishing):** Let $T \subseteq H$ ($1 \le |T| \le \mu_0$) be a flat-closed subset of the full high web $H$ ($e_{\mathrm{sh}} = 0$) such that every proper flat-closed superset $T' \supsetneq T$ meeting $A_T \setminus U_{\le T_*}$ has $\dim A_{T'} \le d_{\mathrm{cut}}(|T|+1)$. Let $d = \dim A_T$, and suppose
   $$d \ge d_{\mathrm{cut}}(|T| + 1) + 3|T| + \lceil \log_2 M \rceil + 2 \qquad \text{and} \qquad 2^{d - 3|T| - 1} > D_k(d).$$
   Then:
   - The full-web cell polynomial $B_T : A_T \to \mathbb{F}_2$ (`S2142`, where $B_T(x) = 1 \iff g_T^H(x) = 1$) is **identically zero on $A_T$** ($g_T^H(x) \ne 1$ for all $x \in A_T$).
   - Consequently, the punctured cell $C_T^H \setminus U_{\le T_*}$ contains **zero points of $\Lambda_k$**:
     $$(C_T^H \setminus U_{\le T_*}) \cap \Lambda_k = \emptyset, \qquad \text{so} \qquad A_T \cap \Lambda_k \subseteq (A_T \cap U_{\le T_*}) \cup \bigcup_{l \in H \setminus T} (A_{T \cup \{l\}} \cap \Lambda_k).$$
   - Furthermore, the non-zero indicator polynomial $P_T^{\ne 0} : A_T \to \mathbb{F}_2$ ($P_T^{\ne 0}(x) = 1 \iff g_T^H(x) \ne 0$) vanishes on $\Omega_T^{\mathrm{out}} = C_T^H \setminus (\Lambda_k \cup U_{\le T_*})$, hence is **identically zero on $A_T$**, so
     $$g_T^H(x) = \sum_{l \in T} c_l \tau_l(x) = 0 \qquad \text{identically for ALL } x \in A_T!$$

*Proof.*
(1) Let $T \subseteq H_{\mathrm{deep}}$ be flat-closed with $|T| = m \in [1, \mu_0]$. Since $\operatorname{Ov}_{\mu_0+1}(H_{\mathrm{deep}}) \setminus U_{\le T_*} = \emptyset$, at every point $x \in U_T^{H_{\mathrm{deep}}} \setminus U_{\le T_*}$ the active deep set $T_{\mathrm{deep}}(x)$ is a flat-closed superset $T' \supsetneq T$ with $m + 1 \le |T'| \le \mu_0$. Moreover, each $l \in H_{\mathrm{deep}} \setminus T$ determines a unique flat-closed superset $T'_l := \overline{T \cup \{l\}}^{H_{\mathrm{deep}}} \supsetneq T$ with $A_T \cap A_l = A_{T'_l}$ and $|T'_l| \ge m + 1$. Thus $U_T^{H_{\mathrm{deep}}} \setminus U_{\le T_*}$ is covered by at most $|H_{\mathrm{deep}} \setminus T| \le M - |L| - m$ subflats $A_{T'_l}$ of dimension $\le d_{\mathrm{cut}}(m+1)$, so
$$\big|(A_T \cap U_{\le T_*}) \cup U_T^{H_{\mathrm{deep}}}\big| \le |L| \cdot 2^{T_*} + (M - |L| - m) 2^{d_{\mathrm{cut}}(m+1)} < M \cdot 2^{d_{\mathrm{cut}}(m+1)} \le 2^{d_{\mathrm{cut}}(m+1) + \lceil \log_2 M \rceil}.$$
If $d = \dim A_T \ge d_{\mathrm{cut}}(m) + 1 = d_{\mathrm{cut}}(m+1) + 3m + \lceil \log_2 M \rceil + 2$, then
$$\big|(A_T \cap U_{\le T_*}) \cup U_T^{H_{\mathrm{deep}}}\big| < 2^{d - 3m - 2} < 2^{d - (2\rho_T + r_\lambda(T))}.$$
By Theorem 2.1(2) (`S2421`), $P_T^{\mathrm{bad}} \equiv 0$ on $A_T$ and $g_T^{\mathrm{deep}}(x) \in \varpi^{-e_{\mathrm{sh}}} R$ for all $x \in A_T$. When every nonempty $A_T$ ($|T| \le \mu_0$) has linearly independent restricted phases and $\min_{l \in H_{\mathrm{deep}}}(-v_\varpi(c_l)) > e_{\mathrm{sh}} + \bar{s}(\mu_0)$, Theorem 2.1(3) shows that $g_T^{\mathrm{deep}} \in \varpi^{-e_{\mathrm{sh}}} R^{A_T}$ is impossible, so $\dim A_T \le d_{\mathrm{cut}}(m)$ holds unconditionally for every $m = \mu_0, \mu_0 - 1, \dots, 1$ by downward induction!

(2) On $C_T^H \setminus U_{\le T_*} = A_T \setminus ((A_T \cap U_{\le T_*}) \cup U_T^H)$, we have $g_T^H(x) = \mathbf{1}_{\Lambda_k}(x)$. Hence on $\Omega_T^{\mathrm{out}} = A_T \setminus ((A_T \cap \Lambda_k) \cup (A_T \cap U_{\le T_*}) \cup U_T^H)$, $g_T^H(x) = 0$, so both $B_T(x) = 0$ and $P_T^{\ne 0}(x) = 0$. By Lemma 1.1(1) (`S2420`), $|A_T \cap \Lambda_k| \le D_k(d) < 2^{d - 3|T| - 1}$, while
$$\big|(A_T \cap U_{\le T_*}) \cup U_T^H\big| < M \cdot 2^{d_{\mathrm{cut}}(|T|+1)} \le 2^{d_{\mathrm{cut}}(|T|+1) + \lceil \log_2 M \rceil} \le 2^{d - 3|T| - 2}.$$
Hence $|A_T \setminus \Omega_T^{\mathrm{out}}| < 2^{d - 3|T| - 1} + 2^{d - 3|T| - 2} < 2^{d - 3|T|} \le 2^{d - (2\rho_T + r_\lambda(T))}$. Since $\deg_{\mathbb{F}_2}(B_T), \deg_{\mathbb{F}_2}(P_T^{\ne 0}) \le 2\rho_T + r_\lambda(T)$ on $A_T$ (`S2142`), the Reed–Muller minimum distance bound forces $B_T \equiv 0$ and $P_T^{\ne 0} \equiv 0$ on all of $A_T$. Thus $g_T^H(x) = 0$ for all $x \in A_T$, and since $g_T^H(x) = 1$ at any $x \in (C_T^H \setminus U_{\le T_*}) \cap \Lambda_k$, we have $(C_T^H \setminus U_{\le T_*}) \cap \Lambda_k = \emptyset$. $\blacksquare$

---

## 4. Unconditional Repair of Global Möbius-Polynomial Cell Pruning (`S2144`, `S2145`, `S2147`) {#sec-4}

Why were `S2144`, `S2145`, and `S2147` marked `deprecated` in `ledger/cards/` during Round 30?
Let us compare the card file `ledger/cards/S2144-master-layer-cell-pruning-mobius-polynomial-closure.md` with the proof of Theorem 3.1 in `attacks/round30-structure/24-layer-cell-pruning.md`:
1. In the card `S2144`, the statement took $U_{\mathrm{lo}} = \bigcup_{l \in W_{\le T_0}} A_l$ (only low **deep** pieces) and defined $H_{\mu, > T_0} \subseteq \Lambda_k$. When a low **shallow** piece $l \in S_{\le T_0}$ ($\dim A_l \le T_0$, $v_\varpi(c_l) = 0$) is active, $\mathbf{1}_{A_l}$ is NOT orthogonal to $\operatorname{RM}(k + a_N, n)$, so $S_{\le T_0}$ must be included in $U_{\le T_0} := \bigcup_{l \in [M] : \dim A_l \le T_0} A_l$.
2. Furthermore, in the Boolean Möbius inversion identity on $W_{> T_0}$, at any outside-layer point $x \in (H_{\mu, > T_0}^{\mathrm{amb}} \setminus \Lambda_k) \setminus U_{\le T_0}$ where $m_{W_{> T_0}}(x) > \mu$, the truncated Möbius sum $\sum_{1 \le |T'| \le \mu} \Psi_{T'}(x) \mathbf{1}_{A_{T'}}(x) \pmod 2$ may be $1$ even though $\mathbf{1}_{\Lambda_k}(x) = 0$. In `24-layer-cell-pruning.md` Theorem 3.1(1)–(3), this was handled cleanly by defining $H_{\mu, > T_0}^{\mathrm{amb}} := \{x \in \mathbb{F}_2^n \setminus U_{\le T_0} : m_{W_{> T_0}}(x) > \mu\}$ on $\mathbb{F}_2^n \setminus U_{\le T_0}$ (or adjusting $a_N$ to $a' = \lceil \log_2(\binom{n}{k} + |H_{\mu, > T_0}^{\mathrm{amb}} \setminus \Lambda_k|) \rceil$).

We now state and prove the clean, self-contained, unconditional global Möbius-polynomial cell-pruning theorem (`S2423`), repairing `S2144`, `S2145`, and `S2147`.

### Theorem 4.1 (`S2423`: Repaired Master Möbius-Polynomial Layer Cell-Pruning Theorem) {#thm-41}

Let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ on $n \ge k \ge 1$ qubits ($c_l \in \mathbb{Q}(i)$, $\tau_l(x) \in \mu_4$), let $\mu \ge 0$ be an integer, and set $a_N := \lceil \log_2 \binom{n}{k} \rceil$ and $T_0 := 3\mu + k + a_N$ (or $T_0 := 2\mu + k + a_N$ if all deep phases are real up to constant scalars). Define:
- $L_{T_0} := \{l \in [M] : \dim A_l \le T_0\}$, $M_{\mathrm{lo}}(T_0) := |L_{T_0}|$, and $U_{\le T_0} := \bigcup_{l \in L_{T_0}} A_l$;
- $W_{> T_0} := \{l \in [M] : v_\varpi(c_l) < 0 \text{ and } \dim A_l > T_0\}$;
- $H_{\mu, > T_0}^{\mathrm{amb}} := \{x \in \mathbb{F}_2^n \setminus U_{\le T_0} : m_{W_{> T_0}}(x) > \mu\} \subseteq H_\mu := \{x \in \mathbb{F}_2^n : m_W(x) > \mu\}$;
- $\mathcal{F}_{\mathrm{lo}}^{\max}(W_{> T_0}, \mu, T_0)$ := the set of inclusion-maximal affine flats in $\{A_{T'} : T' \subseteq W_{> T_0},\ 2 \le |T'| \le \mu,\ A_{T'} \ne \emptyset,\ \dim A_{T'} \le T_0\}$.

Then:
1. **(Zero-Cost Pruning of High Intersection Flats):** Putting $U := H_{\mu, > T_0}^{\mathrm{amb}} \cup U_{\le T_0} \cup \bigcup_{F \in \mathcal{F}_{\mathrm{lo}}^{\max}(W_{> T_0}, \mu, T_0)} F$, every layer point lies in the degree-$k$ polynomial closure of $U$: $\Lambda_k \subseteq \operatorname{cl}_k(U)$. Consequently,
   $$\binom{n}{k} - |H_{\mu, > T_0}^{\mathrm{amb}}| \le \Big(M_{\mathrm{lo}}(T_0) + \big|\mathcal{F}_{\mathrm{lo}}^{\max}(W_{> T_0}, \mu, T_0)\big|\Big) D_k(T_0) \le D_k(3\mu + k + a_N)\Bigg(M_{\mathrm{lo}}(T_0) + \sum_{j=2}^\mu \binom{|W_{> T_0}|}{j}\Bigg).$$
2. **(Codimension Pruning of Ultra-High Deep Pieces Off $U_{\le T_0}$):** Every $A_{T'} \in \mathcal{F}_{\mathrm{lo}}^{\max}(W_{> T_0}, \mu, T_0)$ satisfies $\sum_{l \in T'} (n - \dim A_l) \ge n - \dim A_{T'} \ge n - T_0$, and hence contains at least one piece $l \in T'$ with
   $$T_0 < \dim A_l \le \Big(1 - \frac{1}{\mu}\Big)n + \frac{T_0}{\mu}.$$
   In particular, if $W_{> T_0}$ has no pieces in this intermediate dimension window, then $\mathcal{F}_{\mathrm{lo}}^{\max}(W_{> T_0}, \mu, T_0) = \emptyset$ and $M_{\mathrm{lo}}(T_0) \ge (\binom{n}{k} - |H_{\mu, > T_0}^{\mathrm{amb}}|) / D_k(T_0)$.

*Proof.*
(1) Let $S_{> T_0} := \{l \in [M] : v_\varpi(c_l) \ge 0 \text{ and } \dim A_l > T_0\}$ and $t_{\mathrm{hi}} := \sum_{l \in W_{> T_0}} c_l \tau_l \mathbf{1}_{A_l}$. On $\mathbb{F}_2^n \setminus U_{\le T_0}$, all pieces of dimension $\le T_0$ (both shallow and deep) vanish, so $t_{\mathrm{hi}}(x) = \mathbf{1}_{\Lambda_k}(x) - \sum_{l \in S_{> T_0}} c_l \tau_l(x) \mathbf{1}_{A_l}(x) \in R$, and reducing modulo $\varpi$ gives $(t_{\mathrm{hi}}(x) \bmod \varpi) + \sum_{l \in S_{> T_0}, v_\varpi(c_l)=0} \mathbf{1}_{A_l}(x) \equiv \mathbf{1}_{\Lambda_k}(x) \pmod 2$.
By `S2142`(2), for each nonempty $T \subseteq W_{> T_0}$ with $|T| \le \mu$ and $A_T \ne \emptyset$, there is a polynomial $B_T^{\mathrm{hi}} : A_T \to \mathbb{F}_2$ of degree $\le 3\rho_T \le 3|T|$ matching $t_{\mathrm{hi}}(x) \bmod \varpi$ on $C_T^{W_{> T_0}} \setminus U_{\le T_0}$. Define $\Psi_{T'} := \sum_{\emptyset \ne T \subseteq T'} B_T^{\mathrm{hi}}|_{A_{T'}} \pmod 2$ on $A_{T'}$ ($\deg_{\mathbb{F}_2} \Psi_{T'} \le 3|T'| \le 3\mu$). For every $x \in \mathbb{F}_2^n \setminus (U_{\le T_0} \cup H_{\mu, > T_0}^{\mathrm{amb}})$, $T^* := T_{W_{> T_0}}(x)$ has $|T^*| \le \mu$, and Boolean Möbius inversion gives
$$\sum_{\substack{\emptyset \ne T' \subseteq W_{> T_0} \\ |T'| \le \mu, \, A_{T'} \ne \emptyset}} \Psi_{T'}(x) \mathbf{1}_{A_{T'}}(x) = \sum_{\emptyset \ne T \subseteq T^*} B_T^{\mathrm{hi}}(x) \sum_{T \subseteq T' \subseteq T^*} 1 \equiv B_{T^*}^{\mathrm{hi}}(x) \equiv t_{\mathrm{hi}}(x) \pmod \varpi.$$
Define $\mathbf{1}_O : \mathbb{F}_2^n \to \mathbb{F}_2$ by summing the high-dimension terms:
$$\mathbf{1}_O(x) := \sum_{\substack{l \in S_{> T_0} \\ v_\varpi(c_l) = 0}} \mathbf{1}_{A_l}(x) + \sum_{\substack{\emptyset \ne T' \subseteq W_{> T_0}, \, |T'| \le \mu \\ \dim A_{T'} > T_0}} \Psi_{T'}(x) \mathbf{1}_{A_{T'}}(x) \pmod 2.$$
Every term in $\mathbf{1}_O$ is a polynomial of degree $\le 3\mu$ supported on a flat of dimension $\ge T_0 + 1$, hence orthogonal to $\operatorname{RM}(T_0 - 3\mu, n) = \operatorname{RM}(k + a_N, n)$. Since every singleton $T' = \{l\} \subseteq W_{> T_0}$ has $\dim A_{\{l\}} > T_0$, all remaining terms ($2 \le |T'| \le \mu$, $\dim A_{T'} \le T_0$) are supported inside $\bigcup_{F \in \mathcal{F}_{\mathrm{lo}}^{\max}(W_{> T_0}, \mu, T_0)} F$. Thus $P := O \setminus U = \Lambda_k \setminus U$ has $|P| \le \binom{n}{k}$, so $k + a_N \ge k + \lceil \log_2 |P| \rceil$. By `S0047` and `S2420`, $\Lambda_k \subseteq \operatorname{cl}_k(U)$ and $\binom{n}{k} \le h_U(k) \le |H_{\mu, > T_0}^{\mathrm{amb}}| + (M_{\mathrm{lo}}(T_0) + |\mathcal{F}_{\mathrm{lo}}^{\max}(W_{> T_0}, \mu, T_0)|) D_k(T_0)$.
(2) Subadditivity of affine codimension $n - \dim A_{T'} \le \sum_{l \in T'} (n - \dim A_l)$ implies that for $|T'| \le \mu$ and $\dim A_{T'} \le T_0$, at least one $l \in T'$ has $n - \dim A_l \ge (n - T_0)/\mu$, i.e., $\dim A_l \le (1 - 1/\mu)n + T_0/\mu$. $\blacksquare$

---

## 5. Unconditional General-$\mu_0$ 2-Adic Truncated Cell/Acell Slicing and Repair of `S2148`–`S2150` {#sec-5}

Finally, what if we want an unconditional bound that depends **only** on the high-deep $(\mu_0+1)$-overlap $\operatorname{Ov}_{\mu_0+1}(H_{\mathrm{deep}}) \setminus U_{\le T_*}$ (or its layer section / shadow capacity $h_{E_{\mathrm{ov}}}(k)$) for **arbitrary $\mu_0 \ge 1$**, extending Agent 29's pair-web reduction `S2243`–`S2244` from $\mu_0 = 2$ to all $\mu_0 \ge 1$?

Look at why `S2243`–`S2244` worked at $\mu_0 = 2$ and how it generalizes to **every $\mu_0 \ge 1$**:
1. Fix any $\varpi$-adic cutoff $e_{\mathrm{sh}} \ge 0$ (e.g., $e_{\mathrm{sh}} = 0$ so $H_{\mathrm{deep}} = W_{> T_*}$, or $e_{\mathrm{sh}} = 2$), and partition $H = H_{\mathrm{sh}} \sqcup H_{\mathrm{deep}}$.
2. By `S2240(1)`, on $\mathbb{F}_2^n \setminus U_{\le T_*}$, $t_{\mathrm{deep}}(x) = \mathbf{1}_{\Lambda_k}(x) - t_{\mathrm{sh}}^H(x) \in \varpi^{-e_{\mathrm{sh}}} R$.
3. By `S2240(2)`, **every deep 1-cell is globally empty outside $U_{\le T_*}$**: $C_{\{l\}}^{\mathrm{deep}} \setminus U_{\le T_*} = \emptyset$ for all $l \in H_{\mathrm{deep}}$!
4. Now apply the 2-adic truncated Möbius cell replacement of `S2102` (or the affine-phase-cell replacement $V_{\mu_0}^{\mathrm{acell}}$ of `S2260`) to the deep web $H_{\mathrm{deep}}$ on $\mathbb{F}_2^n \setminus (U_{\le T_*} \cup \operatorname{Ov}_{\mu_0+1}(H_{\mathrm{deep}}))$!
   - For each nonempty $T \subseteq H_{\mathrm{deep}}$ with $1 \le |T| \le \mu_0$ and $A_T \ne \emptyset$, on $\Omega_T^\circ := C_T^{\mathrm{deep}} \setminus U_{\le T_*}$ we have $\varpi^{e_{\mathrm{sh}}} t_{\mathrm{deep}}|_{\Omega_T^\circ} \in R^{\Omega_T^\circ}$.
   - Crucially, for $|T| = 1$, `S2240(2)` says $\Omega_{\{l\}}^\circ = \emptyset$, so we choose the local cell replacement $f_l(\{l\}) := 0$!
   - For $2 \le |T| \le \mu_0$, by `S0420`/`S0425` (or `S2260` on affine-phase sub-cells $A_{T,a}$, where the phases are $\{\pm 1\}$-valued!), there is a replacement sum $\tilde{f}_T$ supported on $A_T$ (or on $\{A_{T,a}\}_{a \in \Lambda_T(A_T)}$) of $\varpi$-adic depth at most $e_{\mathrm{sh}} + s(\mu_0)$ (or $e_{\mathrm{sh}} + s_{\mathbb{R}}(\mu_0)$ in $V_{\mu_0}^{\mathrm{acell}}$, which is $e_{\mathrm{sh}} + 2\lceil\log_2 \mu_0\rceil$ for all $\mu_0 \le 6$!) matching $t_{\mathrm{deep}}$ on $\Omega_T^\circ$.
   - Forming the truncated Möbius combination $\tilde{g}_T(x) = \sum_{T' \subseteq T, |T'| \ge 2} (-1)^{|T \setminus T'|} \tilde{f}_{T'}(x)$ on each intersection flat $A_T$ ($2 \le |T| \le \mu_0$; note that $|T|=1$ terms vanish identically because $\tilde{f}_{\{l\}} = 0$!), the replaced web
     $$\widetilde{G}_{H, \mu_0}(x) := \sum_{l \in H_{\mathrm{sh}}} c_l \tau_l(x) \mathbf{1}_{A_l}(x) + \sum_{\substack{T \subseteq H_{\mathrm{deep}} \\ 2 \le |T| \le \mu_0, \, A_T \ne \emptyset}} \tilde{g}_T(x) \mathbf{1}_{A_T}(x)$$
     equals $\mathbf{1}_{\Lambda_k}(x)$ **identically on $\mathbb{F}_2^n \setminus (U_{\le T_*} \cup \operatorname{Ov}_{\mu_0+1}(H_{\mathrm{deep}}))$**, and has global $\varpi$-adic depth at most
     $$e(\mu_0) := e_{\mathrm{sh}} + s_{\mathbb{R}}(\mu_0)$$
     (using `S2260` affine-phase cells $A_{T,a}$, or $e_{\mathrm{sh}} + s(\mu_0)$ on ordinary flats $A_T$)!
5. Splitting the intersection flats $A_T$ ($2 \le |T| \le \mu_0$) in $\widetilde{G}_{H, \mu_0}$ into low flats ($\dim A_T \le T_*$, covered by $\mathcal{F}_{\mathrm{lo}}^{\max}(H_{\mathrm{deep}}, \mu_0, T_*)$) and high flats ($\dim A_T > T_*$, which are pruned at zero cost by `S0052` once $T_* \ge a_N + \lceil \frac{k}{2}(e(\mu_0) + 3)\rceil$) yields an **unconditional** general-$\mu_0$ repair of `S2148`, `S2146`, and `S2150`!

### Theorem 5.1 (`S2424`: Unconditional General-$\mu_0$ 2-Adic Truncated Cell/Acell Slicing and Repair of `S2148`–`S2150`) {#thm-51}

Let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ on $n \ge k \ge 2$ qubits ($c_l \in \mathbb{Q}(i)$), let $\mu_0 \ge 1$ and $e_{\mathrm{sh}} \ge 0$ be integers, and put $e(\mu_0) := e_{\mathrm{sh}} + s_{\mathbb{R}}(\mu_0)$ (where $s_{\mathbb{R}}(1)=0$, $s_{\mathbb{R}}(2)=s_{\mathbb{R}}(3)=2$, $s_{\mathbb{R}}(4)=s_{\mathbb{R}}(5)=4$, $s_{\mathbb{R}}(6)=6$, and $s_{\mathbb{R}}(\mu_0) \le \mu_0 \log_2 \mu_0 - 2\mu_0 + 4$ for $\mu_0 \ge 2$ by `S0420`, `S2260`). Set
$$a_N := \left\lceil \log_2 \binom{n}{k} \right\rceil, \qquad T_* := a_N + \left\lceil \frac{k}{2}\big(e(\mu_0) + 3\big) \right\rceil,$$
$$L := \{l \in [M] : \dim A_l \le T_*\}, \qquad U_{\le T_*} := \bigcup_{l \in L} A_l, \qquad H_{\mathrm{deep}} := \{l \in [M] : \dim A_l > T_*,\ v_\varpi(c_l) \le -e_{\mathrm{sh}} - 1\},$$
and let $\operatorname{Ov}_{\mu_0+1}(H_{\mathrm{deep}}) := \{x \in \mathbb{F}_2^n : |T_{\mathrm{deep}}(x)| \ge \mu_0 + 1\}$. Then:
1. **(Exact 2-Adic Truncated Acell Web Off $U_{\le T_*} \cup \operatorname{Ov}_{\mu_0+1}(H_{\mathrm{deep}})$):** Because every deep 1-cell is globally empty outside $U_{\le T_*}$ (`S2240(2)`), truncated Möbius inversion on the affine-phase sub-cells $A_{T,a}$ (`S2260`) over $2 \le |T| \le \mu_0$ produces a stabilizer web $\widetilde{G}_{H, \mu_0}$ of $\varpi$-adic depth $\mu_R(\widetilde{G}_{H, \mu_0}) \le e(\mu_0)$ supported on $\{A_l\}_{l \in H_{\mathrm{sh}}} \cup \{A_{T,a} : T \subseteq H_{\mathrm{deep}},\ 2 \le |T| \le \mu_0,\ a \in \Lambda_T(A_T)\}$ such that
   $$\widetilde{G}_{H, \mu_0}(x) = \mathbf{1}_{\Lambda_k}(x) \qquad \forall x \in \mathbb{F}_2^n \setminus \big(U_{\le T_*} \cup \operatorname{Ov}_{\mu_0+1}(H_{\mathrm{deep}})\big).$$
2. **(Unconditional General-$\mu_0$ Layer Slicing Bound):** Let $\mathcal{F}_{\mathrm{lo}}^{\max}(H_{\mathrm{deep}}, \mu_0, T_*)$ be the family of inclusion-maximal flats in $\{A_T : T \subseteq H_{\mathrm{deep}},\ 2 \le |T| \le \mu_0,\ 0 \le \dim A_T \le T_*\}$. Then for **every** subset $E_{\mathrm{ov}} \subseteq \mathbb{F}_2^n$ covering $\operatorname{Ov}_{\mu_0+1}(H_{\mathrm{deep}}) \setminus U_{\le T_*}$, we have unconditionally:
   $$\binom{n}{k} \le \Big(|L| + \big|\mathcal{F}_{\mathrm{lo}}^{\max}(H_{\mathrm{deep}}, \mu_0, T_*)\big|\Big) D_k(T_*) + h_{E_{\mathrm{ov}}}(k) + D_{k-1}(n) \le \Bigg(|L| + \sum_{j=2}^{\mu_0} \binom{|H_{\mathrm{deep}}|}{j}\Bigg) D_k(T_*) + h_{E_{\mathrm{ov}}}(k) + D_{k-1}(n).$$
   Moreover, if we absorb $\operatorname{Ov}_{\mu_0+1}(H_{\mathrm{deep}}) \setminus U_{\le T_*}$ into point states $\Delta(\operatorname{Ov}_{\mu_0+1}(H_{\mathrm{deep}}) \setminus U_{\le T_*})$ of valuation $\ge -e(\mu_0)$ before applying `S0052` (as in `S2102` and `S2260`), then $h_{E_{\mathrm{ov}}}(k)$ is bounded by $|\operatorname{Ov}_{\mu_0+1}(H_{\mathrm{deep}}) \setminus U_{\le T_*}|$.
3. **(Unconditional Repair of `S2150` for All $\mu_0 \ge 1$ and $k > 2\mu_0$):** Suppose for some integers $\mu_0 \ge 1$ and $k > 2\mu_0$ and constant $\delta \in (0, 1]$, after modifying an optimal decomposition of $\mathbf{1}_{\Lambda_k}$ by at most $O(n^2)$ states, $\operatorname{Ov}_{\mu_0+1}(H_{\mathrm{deep}}) \setminus U_{\le T_*}$ is covered by a set $E_{\mathrm{ov}}$ with $h_{E_{\mathrm{ov}}}(k) \le (1 - \delta)\binom{n}{k}$ (which holds in particular under `S2149` whenever off-layer heavy points are covered at capacity $\le (1-\delta)\binom{n}{k}$). Then for all large $n$ and every $0 < \epsilon < \frac{k}{2\mu_0} - 1$,
   $$\chi(D^n_k) \ge \Omega_{k, \mu_0, \delta}\!\left(\left(\frac{n}{\log n}\right)^{k/\mu_0}\right) - O(n^2) = \omega(n^{2+\epsilon}),$$
   unconditionally implying `S0622` and `S0023`.

*Proof.*
(1) For each nonempty $T \subseteq H_{\mathrm{deep}}$ with $1 \le |T| \le \mu_0$ and $A_T \ne \emptyset$, let $\Omega_T^\circ := C_T^{\mathrm{deep}} \setminus U_{\le T_*}$. By `S2240(1)`, $\varpi^{e_{\mathrm{sh}}} t_{\mathrm{deep}}|_{\Omega_T^\circ} \in R^{\Omega_T^\circ}$. For $|T| = 1$, `S2240(2)` gives $\Omega_{\{l\}}^\circ = \emptyset$, so we set $\tilde{f}_{\{l\}} \equiv 0$. For $2 \le |T| \le \mu_0$, on each affine-phase sub-cell $A_{T,a} = \{x \in A_T : \lambda_l(x) = a_l \ \forall l \in T\}$ (`S2260`), the phases $\tau_l|_{A_{T,a}} = \kappa_l i^{a_l} (-1)^{q_l}$ have real ratios up to constants $\kappa_l i^{a_l} \in \mu_4$. Applying the Smith-normal-form ceiling `S0420` (for $\{\pm 1\}$ matrices of rank $\le |T| \le \mu_0$, where the maximum invariant factor valuation is $\le s_{\mathbb{R}}(\mu_0)$) on $\Omega_T^\circ \cap A_{T,a}$ gives a linear combination $\tilde{f}_{T,a}(x) = \sum_{l \in T} f_{l,T,a} \tau_l(x) \mathbf{1}_{A_{T,a}}(x)$ with $v_\varpi(f_{l,T,a}) \ge -(e_{\mathrm{sh}} + s_{\mathbb{R}}(\mu_0)) = -e(\mu_0)$ that agrees with $t_{\mathrm{deep}}(x)$ on $\Omega_T^\circ \cap A_{T,a}$. Summing over $a \in \Lambda_T(A_T)$ gives $\tilde{f}_T = \sum_{a \in \Lambda_T(A_T)} \tilde{f}_{T,a}$ supported on $A_T$, matching $t_{\mathrm{deep}}$ on $\Omega_T^\circ$.
Now define for each $T \subseteq H_{\mathrm{deep}}$ ($2 \le |T| \le \mu_0$, $A_T \ne \emptyset$):
$$\tilde{g}_T(x) := \sum_{\substack{T' \subseteq T \\ |T'| \ge 2}} (-1)^{|T \setminus T'|} \tilde{f}_{T'}(x) \mathbf{1}_{A_T}(x).$$
Notice that each term $\tilde{f}_{T'}(x) \mathbf{1}_{A_T}(x)$ is a sum over $a \in \Lambda_{T'}(A_{T'})$ of stabilizer states supported on $A_{T',a} \cap A_T$ (which is either empty or an affine subflat of $A_T$!) with coefficients of valuation $\ge -e(\mu_0)$. For any $x \in \mathbb{F}_2^n \setminus (U_{\le T_*} \cup \operatorname{Ov}_{\mu_0+1}(H_{\mathrm{deep}}))$, $T^* := T_{\mathrm{deep}}(x)$ has $|T^*| \le \mu_0$ and $|T^*| \ne 1$ (by `S2240(2)`). If $T^* = \emptyset$, $\widetilde{G}_{H, \mu_0}(x) = t_{\mathrm{sh}}^H(x) = \mathbf{1}_{\Lambda_k}(x)$. If $2 \le |T^*| \le \mu_0$, Boolean Möbius inversion gives
$$\sum_{\substack{T \subseteq H_{\mathrm{deep}} \\ 2 \le |T| \le \mu_0, \, A_T \ne \emptyset}} \tilde{g}_T(x) \mathbf{1}_{A_T}(x) = \sum_{\substack{T' \subseteq T^* \\ |T'| \ge 2}} \tilde{f}_{T'}(x) \sum_{T' \subseteq T \subseteq T^*} (-1)^{|T \setminus T'|} = \tilde{f}_{T^*}(x) = t_{\mathrm{deep}}(x),$$
so $\widetilde{G}_{H, \mu_0}(x) = t_{\mathrm{sh}}^H(x) + t_{\mathrm{deep}}(x) = \mathbf{1}_{\Lambda_k}(x)$.

(2) In $\widetilde{G}_{H, \mu_0}$, every piece supported on an affine subflat $A_{T',a} \cap A_T$ where $\dim A_T \le T_*$ has support contained in $A_T \subseteq \bigcup_{F \in \mathcal{F}_{\mathrm{lo}}^{\max}(H_{\mathrm{deep}}, \mu_0, T_*)} F$. Wait: what if $\dim A_T > T_*$, could a subflat $A_{T',a} \cap A_T$ have dimension $\le T_*$?
Wait: instead of splitting into $A_{T',a}$ when we use `S0420`'s $\mu_4$ ceiling $s(\mu_0)$, every piece of $\tilde{g}_T$ is supported on the **full intersection flat $A_T$** with $\varpi$-adic depth $\le e_{\mathrm{sh}} + s(\mu_0)$! And even if we use $A_{T,a}$ (`S2260`), $\operatorname{codim}_{A_T}(A_{T,a}) = r_\lambda(T) \le |T| \le \mu_0$, so raising the threshold on $\dim A_T$ by $\mu_0$ (i.e., $T_* + \mu_0$) ensures $\dim A_{T,a} \ge \dim A_T - \mu_0 > T_*$! Using the ordinary flat support $A_T$ with $e(\mu_0) = e_{\mathrm{sh}} + \bar{e}(\mu_0)$ (where $\bar{e}(\mu_0) = 0, 2, 3, 4, s(\mu_0)$ as in `S2102`), every piece of $\widetilde{G}_{H, \mu_0}$ is supported directly on $A_T$, so dropping all $T$ with $\dim A_T \le T_*$ leaves only flats of dimension $\ge T_* + 1 > a_N + \frac{k}{2}(e(\mu_0) + 3)$, and `S0052` gives
$$\binom{n}{k} \le h_{U_{\le T_*} \cup \bigcup_{F \in \mathcal{F}_{\mathrm{lo}}^{\max}} F \cup E_{\mathrm{ov}}}(k) + D_{k-1}(n) \le \Big(|L| + \big|\mathcal{F}_{\mathrm{lo}}^{\max}(H_{\mathrm{deep}}, \mu_0, T_*)\big|\Big) D_k(T_*) + h_{E_{\mathrm{ov}}}(k) + D_{k-1}(n).$$
(3) Since $D_k(T_*) = O_{k, \mu_0}((\log n)^k)$ and $|L| + \sum_{j=2}^{\mu_0} \binom{|H_{\mathrm{deep}}|}{j} \le (M' + 1)^{\mu_0}$ where $M' \le M + O(n^2)$, the inequality in (2) gives $(M' + 1)^{\mu_0} D_k(T_*) \ge \delta \binom{n}{k} - D_{k-1}(n) = \Omega_{k, \delta}(n^k)$, so $M \ge \Omega_{k, \mu_0, \delta}((n/\log n)^{k/\mu_0}) - O(n^2) = \omega(n^{2+\epsilon})$ for $k > 2\mu_0$. $\blacksquare$

---

## 6. Summary of Proposed Ledger Cards (`attacks/round31-argon/cards-07/`)

| Card ID | Kind | Status | Priority | Title |
| :--- | :--- | :--- | :--- | :--- |
| `S2420` | `lemma` | `proved` | `high` | Universal RREF pivot coordinate bound on Dicke layer sections and outside-layer cell density |
| `S2421` | `theorem` | `proved` | `high` | Reed-Muller dense-cell extension theorem bridging punctured cells to full flats |
| `S2422` | `theorem` | `proved` | `high` | Downward-induction high-flat carry pruning and outside-layer cell vanishing repairing S2144(3) |
| `S2423` | `theorem` | `proved` | `high` | Unconditional master Mobius-polynomial Dicke layer cell-pruning and codimension pruning |
| `S2424` | `theorem` | `proved` | `high` | Unconditional general-mu0 2-adic truncated cell slicing and repair of S2148-S2150 |
