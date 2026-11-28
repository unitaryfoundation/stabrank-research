# Round 66 — Line 02: Structured Non-Uniform Weights $b_i$, Expurgated / Non-IID / Non-Linear Outer Codes, Triorthogonal Generalization, & Exact Enumerator Optimization in `S41807`

**Date:** 2026-11-27  
**Verifier:** [verify-line02-certificates.py](file:///Users/farrokhlabib/Documents/github/stabrank-research/attacks/round66-exponent-push/verify-line02-certificates.py) (exact `fractions.Fraction` arithmetic + optional `--recompute-cpp` independent $2^{29}$ recomputation)  
**Compute:** Local verification + dedicated 64-vCPU Brev box `r66-cpu-1` (`~/line02/`, C++/OpenMP exact $2^{29}$ weighted enumerators in 36 ms/eval).

---

## Executive Summary & Main Verdicts

We systematically resolve **both** theoretical levers and **both** computational optimization questions inside the `S41802`–`S41809` partial-swap pipeline:

1. **Exact Optimality of `S41803` & Universal Non-Linear Uncertainty Barrier (BARRIER / PROVED — Theorems 1–3):**
   - **No expurgation or non-IID linear outer code can beat `S41803`:** By exact weighted Poisson summation on $\mathbb F_2^{mL}$ (Theorem 1), for *every* binary linear code $C_0 \le \mathbb F_2^L$, *every* nonnegative weight vector $b \in \mathbb R_{\ge 0}^L$, and *every* linear subcode $H \le C_0^m$,
     $$1 + \sum_{0 \ne h \in H} 2^{-\lambda d_b^{(m)}(h)} \;\ge\; |H| \cdot 2^{-m I_0(C_0, b)}.$$
     Hence $E(H) < 1 \implies \dim(H) < m I_0(C_0, b) + 1$: expurgating low-weight words or choosing structured/AG/non-IID linear subcodes of $C_0^m$ cannot beat the annealed rate $I_0(C_0, b)$ even asymptotically.
   - **No non-linear or non-uniformly weighted swap combination can beat the MacWilliams limit either:** By a 5-line biased product-coupling proof ($X = Z \odot U$, Theorem 2), for *every* complex function $c: \mathbb F_2^N \to \mathbb C$ with $c(0) = 1$ and Fourier support size $S = |\mathrm{supp}(\widehat c)|$ (covering arbitrary non-linear, signed, or indefinite swap combinations $A = \sum_x c(x) S_x$ of rank $\le S \cdot 2^{2k - N}$),
     $$\sum_{x \in \mathbb F_2^N} |c(x)| \, 2^{-\lambda \sum_{i=1}^N b_i x_i} \;\ge\; \frac{1}{S} \prod_{i=1}^N \big(1 + 2^{-\lambda b_i}\big).$$
   - **Exact Universal Integer-Weight Ceiling (`0.01414467...`, strictly below the `0.01418872` continuous-$b$ heuristic):** Because $g_u(R, \tau) = \frac{(1-u)R}{\tau(1+u-R)}$ is **strictly quasiconvex** in $(R, \tau)$ (Theorem 3), mixing distinct code blocks $(C_t, b^{(t)})$ can never beat $\max_t c(C_t, b^{(t)})$, and maximizing over *all* integer weight vectors $b \in \mathbb Z_{\ge 0}^N$ and *all* swap operators $A = \sum c(x) S_x$ inside `S41802` + `S41804`–`S41807` is achieved at **pure $b_i \equiv 3$** ($u^* \approx 0.6043$, $\tau = 7/3$, $I_{\max}/L \approx 0.37053$), giving the unconditional integer-weight ceiling
     $$c_{\max}^{\mathrm{int}} \;=\; 0.01414467\ldots \;<\; 0.014145.$$
     (At pure $b_i \equiv 2$, the ceiling is $0.01406715\ldots$, requiring rate $\rho > 0.28235$.)

2. **Triorthogonal Generalization of `S41804`–`S41807` & Analysis of $b_i = 0$ Padding / Cubic Phase Oracles (PROVED — Theorems 4–5):**
   - **Triply-evenness ($8 \mid |z|$) is unnecessary:** `S41804`–`S41807` holds verbatim with **zero extra $T$-states** ($T_0 = 2K_0 + L$) for *every* **triorthogonal** binary linear code $C_0 \le \mathbb F_2^L$ satisfying $C_0 * C_0 \subseteq C_0^\perp$ (equivalently $\forall x, y, z \in C_0,\ |x \cap y \cap z| \equiv 0 \pmod 2$), even when weights are only $\equiv 0 \pmod 2$ (not mod 4 or mod 8). The residual phase $\omega^{|z(c)|}$ on decoded block controls $c \in \mathbb F_2^d$ is cancelled identically by single-qubit $S^{\alpha_a}$ and two-qubit $CZ^{\beta_{ab}}$ gates (Theorem 4; verified exhaustively in Certificate C on $[6,2,4]$, $[28,6]$, and Bravyi–Haah `BH50` $[50,14]$).
   - **$b_i = 0$ padding and 4-$T$ postselected `AND`-gate phase oracles:** Allowing $b_i = 0$ ($l_i = 1$ magic state, zero pairs) is valid in `S41804`, and any non-Clifford phase $(-1)^{\Phi(c)}$ can be cancelled using $4m$ extra $|T\rangle$ states via $m$ postselected Gidney–Jones `AND` gates (with free $X$-postselection uncomputation). However, Theorem 5 proves every such circuit forces a $p = 0$ triorthogonal subcode of codimension $\le m$, and paying even $p = 4$ extra $T$-states per extra dimension adds $+0.8\,\Delta\rho$ relative tax to $\tau$, outweighing the marginal gain in $c_T$ (explicitly verified via Dieudonné's theorem on `RM(2,6)` and on `RM(2,7) + x_1 x_2 \mathrm{RM}(1,5)`).

3. **Exact `RM(2,7)` Ceiling & Two New Certified Exact Rational Records Strictly Beating `S41809` (PROVED — Theorems 6–7):**
   - **Exact Transitive Jensen Ceiling on `RM(2,7)`:** For *every* real weight vector $b \in \mathbb R_{\ge 0}^{128}$ on `RM(2,7)`, $\mathrm{AGL}(7,2)$ transitivity + Jensen's inequality proves $c_{\mathrm{RM}(2,7)}(b) \le 0.01346340 < 0.013464$ (ruling out reaching `RM(2,7)`'s idealized rate cap `0.013809`). Moreover, because $d^\perp(\mathrm{RM}(2,7)) = 8$, the first 8 moments ($k = 0, \dots, 7$) of $d_b(z)$ are **100% invariant** across all $\binom{128}{s}$ subsets $D$ of size $s$; all structure dependence enters at weight $\ge 8$ dual codewords (the $188,976$ 3-flats of $\mathbb F_2^7$). By Schur-convexity of $\sum_i \ln(1 + q^{b_i})$, introducing $b_i = 0$ or $b_i \ge 3$ on `RM(2,7)` strictly degrades $c_T$.
   - **New Certified Exact Record A (Pure-Python uniform $|D|=32$ tightening of `S41808`–`S41809`):**
     $$c_T \;\ge\; \frac{146829648}{10967311133} \;=\; 0.013387934948\ldots \;>\; \frac{312059745}{23309949007} \;=\; 0.013387405734\ldots\ (\mathtt{S41809}).$$
   - **New Certified Exact Record B (Explicit Structured Subset $D_{32}^* \subset \mathbb F_2^7$ beating even the unrounded real-valued uniform-average ceiling `0.013387947209...` of `RM(2,7)`!):**
     Using the explicit 32-subset $D_{32}^*$ (`lo = 0x0c0580094200c049`, `hi = 0xa126234887004404`), which avoids *all* 3-flats of $\mathbb F_2^7$ (max 3-flat overlap $7$, only $10$ flats at overlap $7$) and raises minimum nonzero weighted distance from $32$ to $50$, with exact $2^{29}$-codeword weighted enumerator verified independently on `r66-cpu-1` and local C++ plus exact rational moments $k = 0, \dots, 7$:
     $$c_T \;\ge\; \frac{58732016}{4386923511} \;=\; 0.013387973566\ldots \;>\; 0.013387947209\ldots$$

4. **Code-Search Verdict vs. `0.014` (`S41810`):**
   - Exhaustive cyclic triorthogonal search ($n \le 511$), Bravyi–Haah `BH49`/`BH50`, Vuillot–Breuckmann $D=6$ pin codes ($L = 128, 192, 256, 288, 512$), quadric/monomial triorthogonal codes, and Delsarte LP bounds (proving $c \le 0.01328$ for *all* triply-even codes of length $L \le 64$ with constant $b$) reveal a sharp coding-theoretic obstruction: magic-state distillation distance $d_Z$ only excludes *odd-weight* duals, whereas `S41807`'s dual-code penalty $\Delta(C_0, b)$ penalizes *all* nonzero dual codewords (including even-weight $Z$-stabilizers). Reaching `0.014` inside `S41807` remains open and requires an explicit $p = 0$ triorthogonal code with rate $\rho > 0.2565$ *and* full classical dual distance $d^\perp \ge 6$–$8$; breaking past `0.014145` is provably impossible inside `S41802` + `S41804`–`S41807` and requires breaking $\tau = 2 + L/K$ (Lines 03–04) or planar binary-swap geometry (Lines 05–08, 10).

---

## Section 1: Exact Weighted Poisson–MacWilliams Optimality of `S41803`

Recall the `S41802`–`S41803` setup. For a binary linear code $H \le \mathbb F_2^N$, nonnegative real weights $b = (b_1, \dots, b_N) \in \mathbb R_{\ge 0}^N$, and $\lambda > 0$, put $d_b(h) := \sum_{i=1}^N b_i h_i$ (viewing $h_i \in \{0, 1\} \subset \mathbb R$), $q_i := 2^{-\lambda b_i} \in (0, 1]$, and
$$E(H) := \sum_{0 \ne h \in H} 2^{-\lambda d_b(h)} = \sum_{h \in H} \prod_{i=1}^N q_i^{h_i} - 1.$$
For a block inner code $C_0 \le \mathbb F_2^L$ with weights $b \in \mathbb R_{\ge 0}^L$, `S41803` defines the annealed first-moment rate
$$I_0(C_0, b) := -\log_2 \!\left(\frac{1}{|C_0|} \sum_{z \in C_0} 2^{-\lambda d_b(z)}\right)$$
and constructs a random linear subcode $H \le C_0^m$ of dimension $r = \lfloor m I'\rfloor$ ($0 < I' < I_0$) with $E(H) < 2^{-m(I_0 - I')}$.

### Theorem 1 (Exact Poisson–MacWilliams Identity & Optimality of `S41803`)
*Let $b_1, \dots, b_N \ge 0$, $\lambda > 0$, $q_i = 2^{-\lambda b_i} \in (0, 1]$, and $\alpha_i := \frac{1 - q_i}{1 + q_i} \in [0, 1)$. For **every** binary linear code $H \le \mathbb F_2^N$:*
1. *(Exact weighted MacWilliams identity)*
   $$1 + E(H) = \sum_{h \in H} 2^{-\lambda d_b(h)} = \frac{|H|}{2^N} \left(\prod_{i=1}^N (1 + q_i)\right) \left(1 + \sum_{0 \ne y \in H^\perp} \prod_{i : y_i = 1} \alpha_i\right). \tag{1.1}$$
2. *(Exact dual-penalty decomposition for any inner code $C_0 \le \mathbb F_2^L$)*
   $$I_0(C_0, b) = \underbrace{\sum_{i=1}^L \Big(1 - \log_2(1 + q_i)\Big)}_{I_{\max}(b)} \;-\; \underbrace{\log_2\!\left(1 + \sum_{0 \ne y \in C_0^\perp} \prod_{i : y_i = 1} \alpha_i\right)}_{\Delta(C_0, b) \,\ge\, 0}. \tag{1.2}$$
3. *(Exact optimality of `S41803` — no linear expurgation or non-IID subcode can beat $I_0$)* For **every** linear subcode $H \le C_1 \times C_2 \times \cdots \times C_m \le \mathbb F_2^{\sum_t L_t}$ (with arbitrary inner codes $C_t \le \mathbb F_2^{L_t}$ and arbitrary weights $b^{(t)} \in \mathbb R_{\ge 0}^{L_t}$),
   $$1 + E(H) \;\ge\; |H| \cdot \prod_{t=1}^m 2^{-I_0(C_t, b^{(t)})}. \tag{1.3}$$
   In particular, for $C_1 = \dots = C_m = C_0$ and $b^{(1)} = \dots = b^{(m)} = b$, if $E(H) < 1$ then necessarily
   $$\dim(H) < m I_0(C_0, b) + 1. \tag{1.4}$$
4. *(Unconditional linear-code MacWilliams bound)* For **every** binary linear code $H \le \mathbb F_2^N$ (with no block structure or divisibility restriction whatsoever),
   $$1 + E(H) \;\ge\; \frac{|H|}{2^N} \prod_{i=1}^N (1 + q_i), \tag{1.5}$$
   so $E(H) < 1$ implies $\dim(H) < 1 + \sum_{i=1}^N \big(1 - \log_2(1 + 2^{-\lambda b_i})\big)$.

**Proof.** Define $f: \mathbb F_2^N \to (0, 1]$ by $f(z) = \prod_{i=1}^N q_i^{z_i}$. Its Walsh–Hadamard transform is
$$\widehat f(y) := \sum_{z \in \mathbb F_2^N} (-1)^{y \cdot z} f(z) = \prod_{i=1}^N \big(1 + (-1)^{y_i} q_i\big) = \left(\prod_{i=1}^N (1 + q_i)\right) \prod_{i : y_i = 1} \alpha_i.$$
Because $q_i \in (0, 1]$, we have $\alpha_i \in [0, 1)$, so **$\widehat f(y) \ge 0$ for every $y \in \mathbb F_2^N$**. By exact character orthogonality (Poisson summation) on $\mathbb F_2^N$, for any subgroup $H \le \mathbb F_2^N$,
$$\sum_{h \in H} f(h) = \frac{|H|}{2^N} \sum_{y \in H^\perp} \widehat f(y),$$
which immediately yields (1.1). Dividing (1.1) by $|C_0|$ and taking $-\log_2$ yields (1.2). For (1.3), write $C := C_1 \times \dots \times C_m$. Since $H \le C$, we have $C^\perp = C_1^\perp \times \dots \times C_m^\perp \subseteq H^\perp$. Because every term $\widehat f(y)$ is nonnegative, dropping all $y \in H^\perp \setminus C^\perp$ gives
$$\sum_{h \in H} f(h) = \frac{|H|}{2^N} \sum_{y \in H^\perp} \widehat f(y) \ge \frac{|H|}{2^N} \sum_{y \in C^\perp} \widehat f(y) = |H| \cdot \frac{1}{|C|} \sum_{z \in C} f(z) = |H| \prod_{t=1}^m 2^{-I_0(C_t, b^{(t)})},$$
using Poisson summation on $C$ in the penultimate equality and product factorization of $f$ in the last. If $E(H) < 1$, then $2 > 1 + E(H) \ge |H| 2^{-m I_0}$, giving (1.4). Taking $C = \mathbb F_2^N$ ($C^\perp = \{0\}$) yields (1.5). $\blacksquare$

**Remark (Why Gilbert–Varshamov expurgation cannot beat `S41803`).** One might expect that expurgating low-weight words from a random linear code $H$ of rate $\rho$ up to the GV distance $\delta = H_2^{-1}(1 - \rho)$ would eliminate the saddle point $\alpha^* = \frac{q}{1+q}$ of $\sum_{h \ne 0} q^{|h|}$ and lift $I_0$ toward $\frac{\lambda}{2} K_0$. In fact, at the annealed rate $\rho = 1 - \log_2(1 + q)$,
$$H_2(\alpha^*) = \log_2(1+q) + \frac{q}{1+q} \lambda b > \log_2(1+q) = 1 - \rho = H_2(\delta),$$
so $\delta < \alpha^*$ always: the GV distance falls strictly short of the saddle point, and Theorem 1 shows that *no* linear code — even hypothetical codes far exceeding the GV bound — can ever bypass (1.5).

### Corollary 1.1 (Schur-Convexity of the Dominant Factor $I_{\max}(b)$)
*For fixed $\lambda > 0$, the function $\varphi(b) := \ln(1 + 2^{-\lambda b})$ satisfies*
$$\varphi''(b) = \frac{(\lambda \ln 2)^2 \, 2^{-\lambda b}}{(1 + 2^{-\lambda b})^2} > 0 \quad \forall b \in \mathbb R.$$
*Hence $\sum_{i=1}^L \ln(1 + 2^{-\lambda b_i})$ is strictly Schur-convex in $b = (b_1, \dots, b_L)$. For any fixed total pair count $K = \sum_{i=1}^L b_i$, the upper bound $I_{\max}(b) = L - \frac{1}{\ln 2}\sum_{i=1}^L \varphi(b_i)$ is **uniquely maximized** over $b \in \mathbb Z_{\ge 0}^L$ by taking all $b_i \in \{\lfloor K/L \rfloor, \lceil K/L \rceil\}$ (at most two consecutive integers).*

This explains quantitatively why replacing any pair $(2, 2)$ by $(1, 3)$ or $(1, 1)$ by $(0, 2)$ on a high-dual-distance code such as `RM(2,7)` strictly lowers $c_T$ (Section 4).

---

## Section 2: Universal Non-Linear / Weighted-Character Uncertainty Barrier

Could one evade Theorem 1 by replacing the uniform character projector $\Pi_\sigma = |H|^{-1}\sum_{h \in H}\sigma(h) S_h$ of `S41802` with a **non-linear** subset of swaps or a **non-uniformly weighted** linear combination
$$A = \sum_{x \in \mathbb F_2^N} c(x) S_x, \qquad c(0) = 1, \quad c: \mathbb F_2^N \to \mathbb C,$$
whose Bell-basis diagonal eigenvalues are $\widehat c(y) = \sum_{x \in \mathbb F_2^N} c(x) (-1)^{y \cdot x}$? Note that $A = U^T U$ with $U = \sum_v t_v |B_v\rangle |v\rangle$ even allows arbitrary *complex* (non-PSD) eigenvalues $\widehat c(y) = t_v^2 \in \mathbb C$. To compress the third register $C$ to $l = 2k - r_{\mathrm{eff}}$ qubits via `S41805`, the operator $A$ must be supported on at most $S := |\mathrm{supp}(\widehat c)|$ swap eigenspaces (giving $r_{\mathrm{eff}} := N - \log_2 S$), and `S41802`'s triangle inequality requires $E(c) := \sum_{x \ne 0} |c(x)| 2^{-\lambda d_b(x)} < 1$.

### Theorem 2 (Universal Weighted Fourier Uncertainty Barrier — Linear, Non-Linear, & Complex)
*Let $b_1, \dots, b_N \ge 0$, $\lambda > 0$, and $q_i = 2^{-\lambda b_i} \in (0, 1]$. For **every** complex function $c: \mathbb F_2^N \to \mathbb C$ with $c(0) = 1$ and $B := \mathrm{supp}(\widehat c)$ of size $S = |B| \ge 1$,*
$$\sum_{x \in \mathbb F_2^N} |c(x)| \, 2^{-\lambda d_b(x)} \;\ge\; \frac{1}{S} \prod_{i=1}^N \big(1 + 2^{-\lambda b_i}\big). \tag{2.1}$$
*Consequently, if $E(c) = \sum_{x \ne 0} |c(x)| 2^{-\lambda d_b(x)} < 1$, then necessarily*
$$r_{\mathrm{eff}} := N - \log_2 S \;<\; 1 + \sum_{i=1}^N \Big(1 - \log_2(1 + 2^{-\lambda b_i})\Big). \tag{2.2}$$

**Proof.** Define the product probability measure $\mu$ on $\mathbb F_2^N$ by $\mu(x) := \frac{\prod_{i=1}^N q_i^{x_i}}{\prod_{i=1}^N (1 + q_i)}$, under which coordinates $X_i \sim \mathrm{Bernoulli}(p_i)$ are independent with $p_i := \frac{q_i}{1 + q_i}$. Since $q_i \in (0, 1]$, we have $p_i \in (0, \tfrac{1}{2}]$, hence $2 p_i = \frac{2 q_i}{1 + q_i} \in (0, 1]$ is a valid probability. Let $Z_i \sim \mathrm{Bernoulli}(2 p_i)$ independently across $i$, and independently let $U \sim \mathrm{Unif}(\mathbb F_2^N)$. Then the coordinatewise product $X := Z \odot U$ has independent coordinates with $\Pr[X_i = 1] = (2 p_i)\cdot\tfrac{1}{2} = p_i$, so $X \sim \mu$.

Fix any realization $z \in \mathbb F_2^N$ of $Z$, let $T := \mathrm{supp}(z) \subseteq \{1, \dots, N\}$ with $t = |T|$, and define the restricted function $c_z: \mathbb F_2^T \to \mathbb C$ by $c_z(u) := c(z \odot u)$. Writing $c(x) = \sum_{y \in B} \tilde c(y) (-1)^{y \cdot x}$ with $\tilde c(y) := 2^{-N}\widehat c(y)$, we have
$$c_z(u) = \sum_{y \in B} \tilde c(y) (-1)^{(y|_T)\cdot u} = \sum_{\xi \in \mathbb F_2^T} \tilde c_z(\xi) (-1)^{\xi \cdot u}, \qquad \tilde c_z(\xi) := \sum_{y \in B :\, y|_T = \xi} \tilde c(y).$$
Thus $\mathrm{supp}(\tilde c_z) \subseteq B|_T := \{y|_T : y \in B\}$, so $|\mathrm{supp}(\tilde c_z)| \le |B| = S$. By Fourier inversion and the triangle inequality on $\mathbb F_2^T$, every $\xi \in \mathbb F_2^T$ satisfies
$$|\tilde c_z(\xi)| = \left|2^{-t} \sum_{u \in \mathbb F_2^T} c_z(u) (-1)^{\xi \cdot u}\right| \le 2^{-t} \sum_{u \in \mathbb F_2^T} |c_z(u)| = \mathbb E_{u \sim \mathrm{Unif}(\mathbb F_2^T)}[|c_z(u)|].$$
Summing over $\xi \in \mathrm{supp}(\tilde c_z)$ gives
$$1 = |c(0)| = |c_z(0)| = \left|\sum_{\xi \in \mathrm{supp}(\tilde c_z)} \tilde c_z(\xi)\right| \le \sum_{\xi \in \mathrm{supp}(\tilde c_z)} |\tilde c_z(\xi)| \le S \cdot \mathbb E_U\big[|c(z \odot U)|\big].$$
Dividing by $S$ and taking expectation over $Z$,
$$\frac{\sum_{x \in \mathbb F_2^N} |c(x)| \prod_{i=1}^N q_i^{x_i}}{\prod_{i=1}^N (1 + q_i)} = \mathbb E_{X \sim \mu}\big[|c(X)|\big] = \mathbb E_Z\Big[\mathbb E_U\big[|c(Z \odot U)|\big]\Big] \ge \frac{1}{S},$$
which is (2.1). If $E(c) < 1$, then $2 > 1 + E(c) \ge S^{-1}\prod_{i=1}^N (1 + q_i)$, and taking $\log_2$ gives (2.2). $\blacksquare$

*(Numerical sanity check: direct LP minimization of $\sum_x |c(x)| q^{|x|}$ over both PSD and signed complex-valued $\widehat c$ on $N \in \{5, 6, 7\}$, $q \in \{0.5, 0.7, 0.85\}$ across Hamming balls, spheres, subspaces, and random $B$ gave minimum ratio $\ge 1.0660$ against $S^{-1}(1+q)^N$, with subspaces matching the exact MacWilliams lower bound.)*

---

## Section 3: Strict Quasiconvexity, No Block Mixing, & the Exact Integer-Weight Ceiling `0.01414467...`

In `S41807`, the exponent is
$$c(u, R, \tau) = \frac{(1 - u) R}{\tau (1 + u - R)}, \qquad R = \frac{I}{K}, \quad \tau = \frac{T}{K}.$$

### Theorem 3 (Strict Quasiconvexity & Exact Universal Integer-Weight Ceiling)
*Fix $u \in (0, 1)$. On the open domain $\Omega_u := \{(R, \tau) \in \mathbb R^2 : 0 < R < 1 + u,\ \tau > 0\}$:*
1. *(Strict quasiconvexity)* For every $C > 0$, the lower level set $\{(R, \tau) \in \Omega_u : c(u, R, \tau) \le C\}$ is **strictly convex**. Consequently, for any convex combination $(R, \tau) = \sum_{t=1}^m w_t (R_t, \tau_t)$ ($w_t > 0$, $\sum w_t = 1$) of points in $\Omega_u$,
   $$c(u, R, \tau) \;\le\; \max_{1 \le t \le m} c(u, R_t, \tau_t),$$
   with strict inequality unless all $(R_t, \tau_t)$ are equal.
2. *(No gain from mixing distinct code blocks)* For any non-IID product $C_1 \times \dots \times C_m$ with weights $b^{(t)}$ (total $I = \sum I_t$, $K = \sum K_t$, $T = \sum T_t$), writing $w_t = K_t / K$ gives $(R, \tau) = \sum_t w_t (I_t/K_t, T_t/K_t)$, so mixing distinct blocks never beats $\max_t c(C_t, b^{(t)})$.
3. *(Exact Universal Integer-Weight Ceiling)* For **every** partial-swap operator $A = \sum_{x \in \mathbb F_2^N} c(x) S_x$ (Theorem 2) using disjoint magic-state groups of sizes $l_i = 2 b_i + 1$ with arbitrary nonnegative integers $b_i \in \mathbb Z_{\ge 0}$ ($K = \sum b_i > 0$, $T = \sum (2 b_i + 1) = 2K + N$), any achievable asymptotic exponent satisfies
   $$c_T \;\le\; \sup_{u \in (0, 1)} \;\max_{b \in \mathbb Z_{\ge 1}} \; c\!\left(u,\; \frac{1 - \log_2(1 + 2^{-\lambda(u) b})}{b},\; 2 + \frac{1}{b}\right) \;=\; 0.01414467\ldots \;<\; 0.014145, \tag{3.1}$$
   attained uniquely at **pure constant $b = 3$** ($u^* \approx 0.60430$, $\tau = 7/3$, $I_{\max}/L \approx 0.37053$).

**Proof.**
1. For $C > 0$, $c(u, R, \tau) \le C \iff \tau \ge \psi(R) := \frac{1-u}{C} \cdot \frac{R}{1 + u - R}$. Since $\psi'(R) = \frac{1-u}{C}\frac{1+u}{(1+u-R)^2}$ and $\psi''(R) = \frac{2(1-u)(1+u)}{C(1+u-R)^3} > 0$ on $(0, 1+u)$, the epigraph $\{(R, \tau) : \tau \ge \psi(R)\}$ is strictly convex.
2. Immediate from part (1) since $R = \frac{\sum I_t}{\sum K_t} = \sum w_t \frac{I_t}{K_t}$ and $\tau = \frac{\sum T_t}{\sum K_t} = \sum w_t \frac{T_t}{K_t}$.
3. Let $n_b := |\{i : b_i = b\}|$ for $b \in \mathbb Z_{\ge 0}$. By Theorem 2, $r_{\mathrm{eff}} \le \sum_{b \ge 0} n_b I_{\max}(b) + 1$, where $I_{\max}(b) = 1 - \log_2(1 + 2^{-\lambda b})$. Notice $I_{\max}(0) = 0$, whereas each $b_i = 0$ coordinate contributes $+1$ to $T = 2K + N$ without changing $K$ or $r_{\mathrm{eff}}$; hence dropping $n_0$ only decreases $\tau$ and strictly increases $c(u, R, \tau)$. Setting $n_0 = 0$ and $w_b := \frac{b \, n_b}{K}$ (so $w_b \ge 0$, $\sum_{b \ge 1} w_b = 1$), we have
   $$\frac{\sum_{b \ge 1} n_b I_{\max}(b)}{K} = \sum_{b \ge 1} w_b \frac{I_{\max}(b)}{b}, \qquad \frac{T}{K} = \frac{\sum_{b \ge 1} n_b (2b + 1)}{K} = \sum_{b \ge 1} w_b \left(2 + \frac{1}{b}\right).$$
   By part (1) and monotonicity of $c(u, R, \tau)$ in $R$, for every fixed $u \in (0, 1)$ the maximum over all integer distributions $\{n_b\}$ is achieved at a single pure integer $b \in \mathbb Z_{\ge 1}$. Evaluating pure $b = 1, 2, 3, 4, 5, 6$ (and noting for $b \ge 7$ that $R \le 1/b \le 1/7$ and $\tau > 2$, while $\frac{1-u}{1+u-R} R$ with $R \le I_{\max}(b)/b$ decreases monotonically for $b \ge 4$) gives the table below, whose global maximum is $b = 3$ at $0.01414467\ldots$. $\blacksquare$

| Integer weight $b$ | $\tau = 2 + 1/b$ | Optimal $u^*$ | Required rate $I_{\max}(b)/L$ | Universal ceiling $c_{\max}(b)$ |
|---:|---:|---:|---:|---:|
| $b = 1$ | $3.0000$ | $0.65690$ | $0.16386$ | $0.01255189$ |
| $b = 2$ | $2.5000$ | $0.62930$ | $0.28235$ | $0.01406715$ |
| **$b = 3$** | **$2.3333$** | **$0.60430$** | **$0.37053$** | **$0.01414467$** |
| $b = 4$ | $2.2500$ | $0.58190$ | $0.43825$ | $0.01382773$ |
| $b = 5$ | $2.2000$ | $0.56180$ | $0.49172$ | $0.01338491$ |
| $b = 6$ | $2.1667$ | $0.54370$ | $0.53495$ | $0.01290915$ |
| *(non-integer $b = 2.570$)* | *(2.3891)* | *(0.6150)* | *(0.33587)* | *(0.01418872 — unattainable!)* |

**Crucial Correction to the `0.014189` Heuristic:** The Round 66 brief cited `0.014189` as the rate-1 ceiling of `S41807`; that value arises from plugging *non-integer* $b = 2.570$ into $1 - \log_2(1 + 2^{-\lambda b})$. By strict concavity of $I_{\max}(b)$ and strict quasiconvexity of $c(u, R, \tau)$, no integer mixture of $b_i \in \{2, 3\}$ can match continuous $b = 2.570$: the true universal integer-weight ceiling inside `S41802` + `S41804`–`S41807` is **`0.01414467...`** (pure $b \equiv 3$).

---

## Section 4: Triorthogonal Generalization of `S41804`–`S41807`, $b_i = 0$ Padding, & Cubic Phase Oracles

### Theorem 4 (Triorthogonal Generalization of `S41804`–`S41807` with Zero Extra $T$-States)
*Let $C_0 \le \mathbb F_2^L$ be **any** binary linear code of dimension $d$ satisfying the **triorthogonality condition***
$$C_0 * C_0 \subseteq C_0^\perp \qquad \Longleftrightarrow \qquad \forall x, y, z \in C_0:\quad |x \cap y \cap z| \equiv 0 \pmod 2, \tag{4.1}$$
*and let $b_1, \dots, b_L \in \mathbb Z_{\ge 0}$ be nonnegative integers with $K = \sum_{i=1}^L b_i > 0$. Then `S41804` and `S41807` hold **verbatim** with $T_0 = 2K + L$ and $\tau = T_0 / K$ — **without requiring $8 \mid |z|$ (or even $4 \mid |z|$)!** Specifically, for every $m \ge 1$, every linear subcode $H \le C_0^m$, and every character $\sigma: H \to \{\pm 1\}$, there is a Clifford circuit with stabilizer ancillas and Pauli postselection preparing $\widetilde U_\sigma = \sum_{v \in \mathcal S_\sigma} t_v |B_v\rangle_{AB}|v\rangle_C$ ($|t_v| = 1$) from $|T\rangle^{\otimes m(2K+L)}$.*

**Proof.** Fix a basis $g_1, \dots, g_d \in \mathbb F_2^L$ of $C_0$. Taking $(x, y, z) = (g_a, g_a, g_a)$, $(g_a, g_a, g_b)$, and $(g_a, g_b, g_e)$ in (4.1) gives
$$|g_a| \equiv 0 \pmod 2, \qquad |g_a \cap g_b| \equiv 0 \pmod 2, \qquad |g_a \cap g_b \cap g_e| \equiv 0 \pmod 2 \tag{4.2}$$
for all $1 \le a < b < e \le d$. For each coordinate $i \in \{1, \dots, L\}$, use $l_i = 2 b_i + 1$ magic states $|T\rangle$. When $b_i = 0$, $l_i = 1$, the even-weight subspace of $\mathbb F_2^1$ is $\{0\}$ (zero data qubits, $Q_i \equiv 0$), and $w_i = z_i \in \mathbb F_2^1$ carries amplitude $\omega^{z_i} = \omega^{(2 b_i + 1) z_i}$. As in `S41804`, project $|T\rangle^{\otimes m(2K+L)}$ via commuting $Z$-type parity checks onto the subspace where the parity word $z = (z^{(1)}, \dots, z^{(m)})$ lies in $H \le C_0^m$, decode each group $w_i^{(t)} \mapsto (p_i^{(t)}, z_i^{(t)})$ by CNOTs, change $p_i^{(t)}$ to symplectic coordinates, and cancel the linear part of $Q_i(p_i^{(t)})$ via $CZ$ gates from $z_i^{(t)}$. The surviving amplitude on $|p, z\rangle$ is
$$\omega^{\sum_{t,i} |p_i^{(t)}|} \cdot \omega^{\sum_{t,i} (2 b_i + 1) z_i^{(t)}} \cdot (-1)^{\sum_{t,i} z_i^{(t)} \sum_{j=1}^{b_i} x_{ij}^{(t)} y_{ij}^{(t)}}.$$
Apply single-qubit Clifford phase gates $S^{-b_i}$ on every control qubit $z_i^{(t)}$ (multiplying by $\omega^{-2 b_i z_i^{(t)}}$), reducing the middle factor to $\prod_{t=1}^m \omega^{|z^{(t)}|}$.

Now, within each block $t \in \{1, \dots, m\}$, since $z^{(t)} \in C_0$, apply an invertible $\mathbb F_2$-linear CNOT map on the $L$ control qubits of block $t$ sending $z^{(t)} \mapsto (c^{(t)}, 0^{L-d})$, where $z^{(t)} = \bigoplus_{a=1}^d c_a^{(t)} g_a$ with $c^{(t)} \in \mathbb F_2^d$. Because the remaining data-control phase is already diagonal in the computational basis, this reversible CNOT relabeling preserves all phases. For any $c \in \{0, 1\}^d$, the exact integer inclusion-exclusion identity for XOR gives at each coordinate $i$:
$$z_i(c) = \bigoplus_{a=1}^d c_a (g_a)_i = \sum_{\emptyset \ne S \subseteq [d]} (-2)^{|S| - 1} \prod_{a \in S} c_a (g_a)_i.$$
Since $(-2)^{|S| - 1} \equiv 0 \pmod 8$ for all $|S| \ge 4$, summing over $i = 1, \dots, L$ yields the exact mod-8 identity
$$|z(c)| \;\equiv\; \sum_{a=1}^d |g_a| c_a \;-\; 2 \sum_{1 \le a < b \le d} |g_a \cap g_b| c_a c_b \;+\; 4 \sum_{1 \le a < b < e \le d} |g_a \cap g_b \cap g_e| c_a c_b c_e \pmod 8. \tag{4.3}$$
By (4.2), let $\alpha_a := (|g_a|/2) \bmod 4 \in \mathbb Z_4$ and $\beta_{ab} := (|g_a \cap g_b|/2) \bmod 2 \in \mathbb F_2$; the cubic term vanishes modulo 8, and $-2 |g_a \cap g_b| = -4 \beta_{ab} \equiv 4 \beta_{ab} \pmod 8$. Thus
$$\omega^{|z(c^{(t)})|} \;=\; \prod_{a=1}^d i^{\alpha_a c_a^{(t)}} \prod_{1 \le a < b \le d} (-1)^{\beta_{ab} c_a^{(t)} c_b^{(t)}},$$
which is cancelled identically by applying the diagonal Clifford gates $\prod_{a=1}^d S^{-\alpha_a}(c_a^{(t)}) \prod_{a<b} CZ^{\beta_{ab}}(c_a^{(t)}, c_b^{(t)})$ independently on each block $t = 1, \dots, m$. Discard the $m(L - d)$ zeroed control qubits and postselect the remaining $md$ control qubits $c = (c^{(1)}, \dots, c^{(m)}) \in H$ in the $X$-basis onto an outcome realizing $\sigma$, then copy $v$ and map the original register to Bell states exactly as in `S41804`. $\blacksquare$

*(Exhaustive computational verification: Certificate C in `verify-line02-certificates.py` checks (4.3) and exact cancellation on all codewords of $[6, 2, 4]$ (weights $\equiv 0, 4 \pmod 8$), the non-duplicated quadric code $[28, 6]$ (weights $0, 12, 16$), and Bravyi–Haah's `BH50` $[50, 14]$ (weights $\equiv 0, 2 \pmod 8$, not even doubly even).)*

### Universal Parametrization of Non-Duplicated Triorthogonal Codes
If $C_0 \le \mathbb F_2^L$ has dimension $d$, $\mathbf 1 \in C_0$, and no repeated columns (hence $d^\perp \ge 4$), writing a generator matrix with first row $\mathbf 1$ identifies the columns with a subset $S \subseteq \mathbb F_2^{d-1}$ of size $L$. Condition (4.1) holds if and only if $\sum_{v \in S} v_a v_b v_e \equiv 0 \pmod 2$ for all $a \le b \le e$, i.e., $\mathbf 1_S \in \mathrm{RM}(3, d-1)^\perp = \mathrm{RM}(d - 5, d - 1)$. For example, $d = 6$ with $f(x) = x_0 x_1 + x_2 x_3 + x_4 x_5$ gives the non-duplicated, non-triply-even $[28, 6]$ triorthogonal code of weights $\{0, 12, 16\}$.

### Theorem 5 ($b_i = 0$ Padding & Postselected 4-$T$ `AND`-Gate Cubic Phase Oracles — Capability & Barrier)
*Suppose $C_0 \le \mathbb F_2^L$ is an arbitrary binary linear code (not necessarily triorthogonal) whose residual non-Clifford phase in (4.3) is a pure $\pm 1$ phase $(-1)^{\Phi(c)}$ (this holds for every doubly-even self-orthogonal code $C_0$, where $\Phi(c) = \sum_{a<b<e} |g_a \cap g_b \cap g_e| c_a c_b c_e \bmod 2$).*
1. *(4-$T$ postselected `AND` gadget)* Using 4 $|T\rangle$ states and 1 stabilizer ancilla, a Clifford + Pauli-postselection circuit maps $|x, y\rangle|0\rangle \mapsto |x, y\rangle|x \land y\rangle$ via the exact mod-8 identity $a + (x \oplus a) + (y \oplus a) - (x \oplus y \oplus a) = 2(a \oplus xy)$ followed by $S^\dagger H S^\dagger$ on $a$. Applying $CZ(w_k, M_k(c))$ and postselecting each ancilla $w_k$ onto $|+\rangle$ uncomputes $w_k$ with **zero extra $T$-states** (multiplying every $|c\rangle$ by the $c$-independent factor $2^{-1/2}$). Thus if $\Phi(c)$ is realized by $m$ `AND` gates plus arbitrary Clifford $S, CZ$ gates, `S41804`–`S41807` holds with $T_0 = 2K_0 + L + 4m$.
2. *(Codimension barrier)* Every circuit of $m$ `AND` gates (even adaptive/cascaded, with arbitrary degree-4 $CZ(w_k, w_l)$ gates) computing $\Phi(c)$ vanishes identically on a linear subspace $C' \subseteq C_0$ of codimension at most $m$ (obtained inductively by setting the $m$ left-hand `AND` inputs $L_1 = \dots = L_m = 0$). Hence $C'$ is a $p = 0$ triorthogonal subcode of dimension $\ge \dim(C_0) - m$, so each `AND` gate ($p = +4$ $T$-states) can add **at most $+1$ dimension** above a maximal triorthogonal subcode.
3. *(Why $p = 4m$ and $b_i = 0$ padding fail to reach `0.014`)*
   - For **`RM(2,6)`** ($L = 64, d = 22$, weights $0, 16, 24, 28, 32, 36, 40, 48, 64$, $d^\perp = 8$), $\Phi(c) = \mathrm{Pf}(A(c))$ is the $6 \times 6$ Pfaffian on $\bigwedge^2 \mathbb F_2^6$ ($\dim = 15$). By Dieudonné's theorem on singular spaces of $6 \times 6$ alternating matrices, every subspace with $\mathrm{Pf} \equiv 0$ has dimension $\le 10$, forcing $m \ge e - 10$ for any subcode with $e$ quadratic variables ($m \ge 5$, $p \ge 20$ for full `RM(2,6)`). Exact evaluation gives:
     - `C_17` ($e = 10, p = 0$, triply even): $c = 0.0130779$ (pure $b=2$) / $0.0131036$ (opt $b$);
     - `C_18` ($e = 11, p \ge 4$): $c \le 0.0132360$;
     - `C_19` ($e = 12, p \ge 8$): $c \le 0.0133046$;
     - `C_20` ($e = 13, p \ge 12$): $c \le 0.0133035$;
     - `RM(2,6)` ($e = 15, p \ge 20$): $c \le 0.0131616$ (even though $p = 0$ would give $0.0139842$!).
   - For **`C_{29+k} = RM(2,7) + \mathrm{span}\{x_1 x_2 x_3, \dots, x_1 x_2 x_{2+k}\}`** ($L = 128$, $k = 1, \dots, 5$, computed via exact 4-coset FWHT factorization on `r66-cpu-1`), the phase for $k = 5$ (`C_34`) is exactly $\Phi(u, A) = \sum_{j=3}^7 u_j \mathrm{Pf}(A_{\setminus j})$, forcing $m \ge 5$ ($p \ge 20$), where $c = 0.0133217 < 0.013388$ (and for $k = 1$, `C_30` has $\Phi = u_1(a_{45}a_{67} + a_{46}a_{57} + a_{47}a_{56})$, costing $m = 3$, $p = 12$, giving $c = 0.0132129$).
   - **Asymptotic trade-off:** Adding $\Delta\rho \cdot L$ extra dimensions at $b = 2$ via $1$ `AND` gate/dim ($p = 4\Delta\rho L$) increases $\tau = 2.5$ to $2.5 + 2\Delta\rho$ (a $+0.8\,\Delta\rho$ relative penalty). Lifting $\rho$ from `RM(2,7)`'s $0.2266$ (idealized $0.013763$) to $0.28235$ (idealized $0.014068$) yields only a $+2.2\%$ gain in $c_T$, while $p = 4\Delta\rho L$ imposes a $+4.46\%$ penalty! Likewise, padding an arbitrary code $D$ with $b_i = 0$ dummy bits (such as duplicating coordinates $x \mapsto (x, x)$ with $b = (b_1, 0)$) raises $\tau$ to $2 + 2/b_1$ (max $c \approx 0.0124$).

---

## Section 5: Exact `RM(2,7)` Ceilings, 7-Wise Independence Rigidity, & Non-Transitive Structured-$b$ Gains

### Theorem 6 (Primal & Dual Transitive Jensen Ceilings on `RM(2,7)`)
*Let $C_0 \le \mathbb F_2^L$ be any binary linear code whose automorphism group $\mathrm{Aut}(C_0)$ acts transitively on $\{1, \dots, L\}$, with Hamming weight enumerator $\{A_w\}$. Then for **every** real weight vector $b \in \mathbb R_{\ge 0}^L$ with $K = \sum_{i=1}^L b_i$ and every $q \in (0, 1)$:*
1. *(Primal Transitive Jensen lower bound)*
   $$M(C_0, b; q) := \sum_{z \in C_0} q^{d_b(z)} \;\ge\; \sum_{w=0}^L A_w \, q^{w K / L}. \tag{5.1}$$
2. *(Dual Transitive Jensen lower bound, for $b \in \mathbb R_{>0}^L$)* Putting $\alpha_i = \frac{1 - q^{b_i}}{1 + q^{b_i}}$ and $\bar\alpha_{\mathrm{geom}} := \left(\prod_{i=1}^L \alpha_i\right)^{1/L}$,
   $$M(C_0, b; q) \;\ge\; |C_0| \, 2^{-L} \left(\prod_{i=1}^L (1 + q^{b_i})\right) W_{C_0^\perp}(1, \bar\alpha_{\mathrm{geom}}). \tag{5.2}$$
3. *(Hard ceiling for `RM(2,7)`)* Applying (5.1) to `RM(2,7)` ($L = 128$, $\mathrm{Aut} = \mathrm{AGL}(7, 2)$ transitive) and optimizing over all $K \in \mathbb R_{>0}$ and $u \in (0, 1)$ proves that for **every** weight vector $b \in \mathbb R_{\ge 0}^{128}$ (arbitrary integers $b_i \in \{0, 1, 2, 3, \dots\}$ or even arbitrary positive reals!),
   $$c_{\mathrm{RM}(2, 7)}(b) \;\le\; 0.01346340 \;<\; 0.013464. \tag{5.3}$$

**Proof.** For each fixed Hamming weight $w$, $\mathrm{Aut}(C_0)$ preserves $W_w = \{z \in C_0 : |z| = w\}$ and acts transitively on coordinates, so $\frac{1}{|W_w|} \sum_{z \in W_w} z_i = \frac{w}{L}$ for every $i$, giving $\frac{1}{|W_w|} \sum_{z \in W_w} d_b(z) = \frac{w K}{L}$. Convexity of $x \mapsto q^x$ yields (5.1). Applying the exact same argument to $\ln\prod_{i \in y}\alpha_i$ on each dual weight class $W_w^\perp \subseteq C_0^\perp$ and substituting into (1.1) yields (5.2). Evaluating (5.1) on the exact 9-entry weight table of `RM(2,7)` peaks at $K \approx 212$ ($s \approx 44$), $u \approx 0.5830$, yielding $0.01346339 < 0.01346340$. $\blacksquare$

### Why Structured $b_i$ on `RM(2,7)` Gives Only $+4 \times 10^{-8}$ Over Uniform Random, Whereas Non-Transitive / Low-$d^\perp$ Codes Gain Substantially
Because $\mathrm{RM}(2,7)^\perp = \mathrm{RM}(4,7)$ has minimum distance **$d^\perp = 8$**, the coordinates of a uniform random codeword $z \in \mathrm{RM}(2,7)$ are **7-wise independent** uniform bits. Consequently:
- For any fixed $s = |D|$ ($b_i = 1$ on $D$, $b_i = 2$ off $D$), the exact moments $\mathbb E_{z \in \mathrm{RM}(2,7)}[d_b(z)^k]$ for **$k = 0, 1, 2, 3, 4, 5, 6, 7$** are **identically equal** across all $\binom{128}{s}$ subsets $D$, matching $\mathbb E[(X_1 + 2 X_2)^k]$ for independent $X_1 \sim \mathrm{Bin}(s, \tfrac{1}{2})$, $X_2 \sim \mathrm{Bin}(128-s, \tfrac{1}{2})$.
- In (1.1), the first factor $2^{29 - 128} (1+q)^s (1+q^2)^{128 - s}$ ($\approx 5.496$ at $s=32, u=0.57215$) is invariant across all $D$ of size $s$; all dependence on the geometry of $D$ enters through the dual sum $\sum_{0 \ne y \in \mathrm{RM}(4,7)} \alpha_2^{|y|}(\alpha_1/\alpha_2)^{|y \cap D|}$, whose leading term is the sum over the **$188,976$ 3-flats** ($|y| = 8$) of $\mathbb F_2^7$ (contributing $\approx 0.0628$ at $s=32$).
- Minimizing this dual weight-8 sum forces $D$ to avoid 3-flats (low 4th-order additive energy / blocking-balanced distribution), lowering $M(q)$ from $6.8687$ (worst-case 5-flat) and $6.8409$ (uniform random average at $u = 0.57215$) to $6.84058$ (our optimum $D_{32}^*$; at $u = 385/673$, $M$ drops from $6.870438$ to $6.870118$).

By contrast, on **non-transitive or $d^\perp \le 4$ codes**, exact coordinate optimization of $b \in \{0, 1, 2, 3, 4\}^L$ on `r66-cpu-1` yields order-of-magnitude larger relative gains:

| Code $C_0$ | $[L, d]$ | Type | $d^\perp$ | Best pure $b$ | Optimized non-uniform $b$ | Gain $\Delta c$ |
|---|---|---|---:|---:|---:|---:|
| `RM(2,7)` | $[128, 29]$ | Triply even | $8$ | $0.01331978$ ($b=2$) | **$0.01338798$** ($D_{32}^*$) | $+6.8 \times 10^{-5}$ vs pure ($+3.7 \times 10^{-8}$ vs unif. $|D|=32$) |
| `RM(1,4)` | $[16, 5]$ | Triply even | $4$ | $0.01304105$ ($b=2$) | $0.01305603$ ($|D|=2$) | $+1.50 \times 10^{-5}$ |
| `BH49` ($G_0$) | $[49, 13]$ | Triply even | $4$ | $0.01269751$ ($b=2$) | $0.01281635$ | $+1.19 \times 10^{-4}$ |
| `BH50` ($G_{\mathrm{ext}}$) | $[50, 14]$ | Triorthogonal (non-8-div) | $4$ | $0.01297537$ ($b=2$) | $0.01302618$ | $+5.08 \times 10^{-5}$ |
| `C_17` ($\mathrm{RM}(2,5)+x_6$) | $[64, 17]$ | Triply even | $2$ | $0.01307790$ ($b=2$) | $0.01310360$ | $+2.57 \times 10^{-5}$ |
| `Quadric [28,6]` | $[28, 6]$ | Triorthogonal (non-8-div) | $4$ | $0.01185683$ ($b=1$) | $0.01208576$ | $+2.29 \times 10^{-4}$ |
| `C_44` ($p=0$, non-trans.) | $[128, 44]$ | Doubly even | $8$ | $0.01390013$ ($b=2$) | $0.01393575$ ($b_A=2, b_B=3$) | $+3.56 \times 10^{-5}$ |

And on `RM(2,7)` at fixed $K = 224$, introducing $b_i = 3$ or $b_i = 0$ strictly hurts (confirming Corollary 1.1): $(n_1, n_2, n_3) = (32, 96, 0)$ gives $0.01338798$, $(33, 94, 1)$ drops to $0.01338278$, $(37, 86, 5)$ drops to $0.01336202$, and replacing $(1,1)$ by $(0,2)$ drops to $0.01338264$.

---

## Section 6: Exact Rational Certificates Strictly Beating `S41809`

We provide two fully verified, self-contained exact rational certificates in [verify-line02-certificates.py](file:///Users/farrokhlabib/Documents/github/stabrank-research/attacks/round66-exponent-push/verify-line02-certificates.py), both using the compact Pythagorean triple $(385, 552, 673)$ ($385^2 + 552^2 = 673^2$):
$$u = \frac{385}{673}, \qquad v_0 = \frac{552}{673}, \qquad \lambda = \frac{2(1 - v_0)}{u + v_0} = \frac{242}{937}, \qquad q_0 = \frac{8360893}{10000000},$$
where the exact integer inequality $8360893^{937} \cdot 2^{242} > 10000000^{937}$ proves $q = 2^{-\lambda} < q_0$.

### Theorem 7A (Certificate A — Pure-Python Uniform $|D| = 32$ Tightening on `RM(2,7)`)
*Using `RM(2,7)` ($L = 128, d = 29$) with $|D| = 32$ ($K_0 = 224, T_0 = 576$), exact rational evaluation of the uniform average $M_{\mathrm{unif}}(q_0)$ over all $\binom{128}{32}$ subsets satisfies*
$$M_{\mathrm{unif}}(q_0) < \frac{171761}{25000}, \qquad 171761^{50000} < 2^{139021} \cdot 25000^{50000}.$$
*Hence $I_0 > I' := 29 - \frac{139021}{50000} = \frac{1310979}{50000}$, the admissibility condition $0 < \frac{v_0}{1 + u - I'/224} < 1$ holds, and `S41807` yields*
$$c_T \;\ge\; \frac{146829648}{10967311133} \;=\; 0.013387934948\ldots \;>\; \frac{312059745}{23309949007} \;=\; 0.013387405734\ldots$$

### Theorem 7B (Certificate B — Explicit Structured Subset $D_{32}^* \subset \mathbb F_2^7$ Beating Even `RM(2,7)`'s Exact Uniform-Average Ceiling)
*Let $D_{32}^* \subset \mathbb F_2^7$ (identifying $x \in \{0, \dots, 127\}$ with its 7-bit binary vector) be the explicit 32-element subset specified by the 128-bit mask*
$$\mathrm{lo} = \mathtt{0x0c0580094200c049}, \qquad \mathrm{hi} = \mathtt{0xa126234887004404},$$
*explicitly*
$$D_{32}^* = \{0, 3, 6, 14, 15, 25, 30, 32, 35, 47, 48, 50, 58, 59, 66, 74, 78, 88, 89, 90, 95, 99, 102, 104, 105, 109, 113, 114, 117, 120, 125, 127\}.$$
*Assign $b_x = 1$ for $x \in D_{32}^*$ and $b_x = 2$ for $x \notin D_{32}^*$ ($K_0 = 224, T_0 = 576$).*

Properties of $D_{32}^*$ (obtained by 64-core multistart minimization of the exact weight-8 dual 3-flat sum on `r66-cpu-1`, where 3 independent starts converged to the exact same 3-flat overlap profile):
- **3-flat incidence profile across all $188,976$ 3-flats of $\mathbb F_2^7$:**
  $(0: 17192,\; 1: 51306,\; 2: 60376,\; 3: 39430,\; 4: 16280,\; 5: 3878,\; 6: 504,\; 7: 10,\; 8: 0)$ — **zero** 3-flats contained in $D_{32}^*$, and only $10$ 3-flats meeting $D_{32}^*$ in $7$ points!
- **Weighted distance spectrum:** Minimum nonzero weighted distance jumps from $32$ (5-flat) to **$50$** (unique codeword of weighted support $50$; max overlap of $D_{32}^*$ with any weight-32 codeword of `RM(2,7)` is $14$).
- **Exact enumerator & independent verification:** All $106$ nonzero entries of $A_w(D_{32}^*)$ (summing to $2^{29} = 536,870,912$) are verified independently by: (i) 64-core OpenMP Gray-code enumeration on `r66-cpu-1`, (ii) local single-core C++ Gray-code recomputation (`verify-line02-certificates.py --recompute-cpp`, ~1.5 s), and (iii) exact integer-arithmetic checks of palindrome symmetry $A_w = A_{224 - w}$ and all 8 exact 7-wise-independence moments $k = 0, 1, \dots, 7$.
- **Exact rational inequalities:**
  $$M_{D_{32}^*}(q_0) < \frac{171753}{25000} < M_{\mathrm{unif}}(q_0), \qquad 171753^{20000} < 2^{55607} \cdot 25000^{20000}.$$
  Hence $I_0(D_{32}^*) > I' := 29 - \frac{55607}{20000} = \frac{524393}{20000}$, admissibility $0 < \frac{v_0}{1 + u - I'/224} < 1$ holds, and `S41807` certifies
  $$\boxed{\displaystyle c_T \;\ge\; \frac{58732016}{4386923511} \;=\; 0.013387973566\ldots}$$
  This **strictly beats** both `S41809` ($0.013387405734\ldots$) and the **unrounded real-valued uniform-average maximum** of `RM(2,7)` over all $|D| \in \{0..128\}$ and $u \in (0, 1)$, which equals $0.013387947209\ldots$ (at $|D|=32, u = 0.572142$).

*(Note on `GF(128)` algebraic sets: the explicit algebraic 4th-power residue set $\{\alpha^{4k} : 0 \le k \le 31\} \subset \mathbb F_{128}$ also beats the uniform average at $c = 0.0133879568$, while $D_{32}^*$ achieves $0.0133879844$ unrounded and $0.0133879736$ rationally certified.)*

---

## Section 7: Comprehensive Audit of High-Rate Triply-Even & Triorthogonal Code Families

To test whether any explicit $p = 0$ triply-even or triorthogonal code beats `RM(2,7)` or crosses `0.014` (`S41810`), we conducted a broad algebraic and computational sweep on `r66-cpu-1`:

1. **Exact Delsarte LP Bounds for Triply-Even Codes ($8 \mid w$, constant $b \in \{2, 3\}$):**
   Using numerically stable normalized Krawtchouk polynomials $P_k(w; L) = K_k(w; L)/\binom{L}{k}$ for $L \le 96$:
   - $L = 16$: $c \le 0.01304096$ (tight: attained by `RM(1,4)`!).
   - $L = 32$: $c \le 0.01319204$.
   - $L = 48$: $c \le 0.01319750$ (rules out *all* 10 Betsumiya–Munemasa maximal triply-even codes of length 48 with constant $b$ — and Delsarte LP proves $d^\perp \ge 6$ is **infeasible** for triply-even codes of lengths $L = 48$ and $64$!).
   - $L = 64$: $c \le 0.01327637$.
   - $L = 80$: $c \le 0.01346685$; $L = 96$: $c \le 0.01371727$.
2. **Exhaustive Extended Cyclic Triorthogonal Code Search (all odd $n \le 511$, $L = n + 1$):**
   Condition $C(S) * C(S) \subseteq C(S)^\perp \iff 0 \notin S + S + S \pmod n$ (for cyclotomic-closed $S \subseteq \mathbb Z/n\mathbb Z \setminus \{0\}$).
   - Unconstrained ($n \le 350$): all high-rate solutions ($\rho \ge 0.268$) are multiples of $15$ ($n = 15, 45, 75, 105, \dots, 225$) inheriting $d^\perp = 4$ from `RM(1,4)` (explicitly: `[46, 13]` gives $c = 0.012851$, `[226, 65]` has rate $0.2876$ but $d^\perp = 4$ on every coset of $15\mathbb Z/225\mathbb Z$).
   - Requiring BCH dual distance $d^\perp \ge 6$ (forcing $\{0, 1, 2, 3, 4\} \subseteq S \cup \{0\}$) across all odd $n \le 511$: the **only** solutions with rate $\ge 0.20$ are $n = 127$ (`RM(2,7)`, rate $29/128 = 0.22656$, $d^\perp = 8$) and its 3-fold lift $n = 381$ (rate $85/382 = 0.22251$).
3. **Magic-State Distillation Triorthogonal Codes (`BH49`/`BH50` `[[49,1,5]]` and Vuillot–Breuckmann $D = 6$ Pin Codes):**
   - **Key structural diagnosis:** Quantum distillation distance $d_Z$ (e.g. $d_Z = 5$ for Bravyi–Haah `[[49,1,5]]`, $d_Z = 7$ for `[[95,1,7]]`) only lower-bounds **odd-weight** dual codewords (logical $Z$ errors), whereas even-weight dual codewords ($Z$-stabilizers) of weight $4$ remain abundant and inflate `S41807`'s dual penalty $\Delta(C_0, b)$. Explicitly, `BH50` $[50, 14]$ (rate $0.2800$, $d_Z = 5$) still has $32$ weight-8 primal words and weight-4 even dual words, capping at $c = 0.013026$.
   - For Vuillot–Breuckmann $D = 6$ pin codes (variations of `RM(2,7)` of lengths $128, 192, 256, 288, 512$), replacing binary hypercube levels by $2k$-cycles $C_{2k}$ strictly decreases the rate below `RM(2,7)`'s $29/128$ (e.g., $41/192 = 0.2135$, $57/288 = 0.1979$).

---

## Section 8: Open Questions & Recommended Next Priorities

1. **Inside `S41807` (with Theorem 4's triorthogonal generalization):** Can one construct an explicit binary linear code $C_0 \le \mathbb F_2^L$ satisfying $C_0 * C_0 \subseteq C_0^\perp$ with **rate $\rho \ge 0.26$** *and* **full classical dual distance $d^\perp \ge 6$** (or $d^\perp \ge 8$)? By Section 3, any such code with small $\Delta(C_0, 2)/L$ immediately crosses `0.014` (`S41810`), though Theorem 3 proves no code in `S41807` with disjoint $l_i = 2b_i + 1$ groups can ever exceed **`0.01414467...`**.
2. **Beyond `0.014145` (Strategic Verdict):** Because Theorems 1–3 prove an unconditional ceiling of **`0.01414467...`** for *all* linear, non-linear, expurgated, non-IID, and arbitrarily integer-weighted swap operators under `S41802` + `S41804`–`S41807`, reaching `0.02+` requires escaping either the disjoint-group preparation cost $\tau = 2 + L/K$ (Lines 03–04) or the planar 2-copy binary partial-swap geometry (Lines 05–08, 10).

---

## Verification Command

```bash
uv run --with numpy python -u scripts/run_capped.py --gib 1 --floor 10 \
  attacks/round66-exponent-push/verify-line02-certificates.py --recompute-cpp
```
*(Passes in ~2 s on a laptop; omit `--recompute-cpp` for pure-Python verification in < 0.2 s.)*
