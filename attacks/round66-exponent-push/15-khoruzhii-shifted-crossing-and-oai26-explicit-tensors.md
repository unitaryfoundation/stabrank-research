# Round 66 — Wave 2, Line 15: Mining OpenAI's Nov 24 Preprint (`Thm 4.1` Khoruzhii's Shifted Crossing & All Explicit Tensors) for Low-$T$-Count Witnesses

**Date:** 2026-11-27  
**Target:** Extract the exact definition and spectral proof of Khoruzhii's shifted crossing (`OAI26 Thm 4.1`, attaining the full Weber–Fermat ceiling $\Delta_{\mathrm{Weber}}(4/5) = 0.1600$ and $\Delta_{\mathrm{eq}} = \frac{2}{\sqrt{3}} - 1 \approx 0.1547$) and EVERY other explicit tensor in OpenAI's November 24, 2026 preprint (*Euclidean geometry in the asymptotic spectrum of tensors*, commit `3344da59`) and its cited crossing literature (Anthropic `2610.00577v1`), slash the postselected Clifford+$|T\rangle$ cost from $\Omega(n^2)$ down to $O(n)$, and test whether this breaks `S41809` ($c_T \ge 0.0133874$) toward `0.03–0.10+`.  
**Verifier:** [`attacks/round66-exponent-push/verify_line15.py`](verify_line15.py) (exact integer / `Fraction` arithmetic; all 7 test suites pass with 0 errors).  
**Brev Box (`r66-gpu-3`):** Exact $\mathbb Q(\zeta_8)$ enumeration of all $2,423,520$ 5-qubit stabilizer states (`~/line15/exact_m1.py`).

---

## Executive Verdict

**Two major discoveries — one sharp positive breakthrough (slashing Khoruzhii's crossing $T$-count from $\Omega(n^2)$ to strictly linear $O(n)$ and proving exponential exact stabilizer rank for ternary Dicke states), and one airtight ceiling theorem proving why 4-$T$-per-bit energy-filtered crossings still cannot beat `0.0133874`:**

1. **POSITIVE BREAKTHROUGH — Strictly Linear $O(n)$ $T$-Count Free-Fermion Crossings (Shattering Line 08's $\Omega(n^2)$ Barrier):**
   By lifting Khoruzhii's single-species ($K = 1$, $H = \Theta(n^2)$) free-fermion vertex superalgebra to **$K = \Theta(n)$ independent Majorana fermion species**, restricting the external legs to mode $r = 0$, and proving an **Exact High-Mode Collapse Theorem** (showing that all excited modes $r \ge 1$ in the intermediate register collapse into a single species-indicator bit $S_a \in \{0, 1\}$ with pure scalar multiplicity), we obtain **two completely new, zero-derivative, zero-determinant, non-partial-swap witness families** with strictly linear $T$-count:
   - **Family 1 — Neveu–Schwarz $K$-Species Collapsed $R = 0$ Crossing (Theorem 2.1):** Real $\{-1, 0, +1\}$-valued tensor with Jordan–Wigner signs implemented by pure Clifford `CZ` gates ($0$ $T$-gates), local constraint $(d_a, S_a) \in \{00, 10, 01\}$ implemented in $2K$ $|T\rangle$-states, and four Hamming-weight checks in $16K$ $|T\rangle$-states (total $T(\Psi) = 18K$). Achieves spectral-over-stabilizer gap **$\Delta = 0.09161\, n$** (at $\theta = 0.228$, **$2.66\times$ larger** than `S41808`'s `0.03439` and $57.3\%$ of the Weber ceiling!), and exact-rational `Fraction`-certified exponent
     $$c_T \;\ge\; \mathbf{0.0041993} \qquad (\text{at } \theta = 0.286,\; T = 18K,\; \text{strictly } 3.4\times \text{ above `S41569`'s } 0.001228\text{ ceiling}).$$
   - **Family 2 — Ramond Zero-Mode Collapsed Crossing (Theorem 3.1):** Replacing Neveu–Schwarz modes by the **Ramond sector** (zero-energy Clifford Majorana modes $\psi_0^{(1)}, \dots, \psi_0^{(2N)}$ plus excited modes $r \ge 1$) eliminates **all** weight constraints on registers $B$ and $C_1$ and reduces the entire crossing tensor **by a pure Clifford circuit ($0$ $T$-gates!)** to a **single ternary Dicke state** $|D^{2N}_{2N - m,\; m - q^*,\; q^*}\rangle$ tensored with $N$ EPR pairs! Exact-rational `Fraction` certification at $\theta = 0.27, \alpha = 0.43$ proves:
     - **Spectral-over-stabilizer gap:** $\Delta_{\mathrm{Ramond}} \ge \mathbf{0.088394}\, N$ (per $N = K/2$),
     - **Exponential exact stabilizer rank of ternary Dicke states** (despite product-tensor rank only $\binom{K+2}{2} = O(K^2)$!):
       $$\chi\!\Big(|D^K_{\lfloor 0.73 K \rfloor,\; \lfloor 0.1539 K \rfloor,\; \lfloor 0.1161 K \rfloor}\rangle\Big) \;\ge\; 2^{\mathbf{0.044197\, K} - O(\log K)},$$
     - **Non-partial-swap exact $T$-exponent:** $c_T \ge \mathbf{0.0044197}$ (at $T = 10K = 20N$), and **sharp conditional threshold:** any postselected Clifford+$|T\rangle$ preparation of ternary Dicke states with rate $\tau_{\mathrm{Dicke}_3} := \lim T_{\mathrm{post}}(|D^K_{0.73K, 0.1539K, 0.1161K}\rangle)/K < \mathbf{3.3014}$ immediately beats `S41809` (`0.0133874`), reaching **`0.02210`** at the stabilizer-nullity floor $\tau_{\mathrm{Dicke}_3} = 2$!

2. **SHARP STRUCTURAL BARRIERS EXPLAINING WHY `0.0133874` IS NOT YET BEATEN:**
   - **Universal Zero-Stabilizer Nullity Ceiling & 3-Register 4-$T$-Adder Impossibility (Theorem 4.1):**
     - Every zero-stabilizer tripartite witness $|\Psi\rangle$ on $(n_A, n_B, n_C)$ qubits ($\nu(|\Psi\rangle) = n_A + n_B + n_C$) satisfies $c_T(\Psi) \le \frac{2\sqrt{3} - 3}{9} \approx \mathbf{0.0515668}$ unconditionally (breaking `0.0516` toward `0.10+` **requires** an extensive cross-party Pauli stabilizer subgroup $\dim\mathrm{Stab}(|\Psi\rangle) = \Omega(n_A + n_B + n_C)$, which our Ramond witness achieves via its $N$ EPR pairs!).
     - Even at the **absolute Weber–Fermat ceiling** $\Delta_{\mathrm{Weber}}(R)$, **any** $(n, n, (2-R)n)$-qubit crossing witness whose preparation uses $4$ $|T\rangle$-states per bit across all three registers ($T \ge 4(n + n + (2-R)n) = (16 - 4R)n$, such as Gidney/Boyar–Peralta Hamming-weight or energy adders) satisfies the exact closed-form ceiling
       $$\frac{\Delta_{\mathrm{Weber}}(R)}{16 - 4R} \;=\; \frac{t^2(1-t)}{4(1+3t)} \;\le\; \frac{2\sqrt{3} - 3}{36} \;\approx\; \mathbf{0.0128917} \;<\; 0.0133874 \;=\; c_{\mathrm{S41809}} \qquad (\forall R \in (0, 2)).$$
   - **Exact $\mathbb Q(\zeta_8)$ Lagrange-Interpolation Barrier (Theorem 4.2):** Bypassing binary adders by interpolating $|D^K_{n_0, n_1, n_2}\rangle$ from $(|00\rangle + z|10\rangle + w|01\rangle)^{\otimes K}$ via subadditivity requires $\Omega(K)$ distinct amplitudes; exact $\mathbb Q(\zeta_8)$ enumeration of all $2,423,520$ 5-qubit stabilizer states on `r66-gpu-3` proves $M_1(1..4) = (17, 65, 401, 2201)$ distinct 1-qubit ratios and only $48$ (at $t=2$) and $480$ (at $t=3$) distinct 2-qubit triples $(1, z, w, 0)$, so reaching the $K \gtrsim 1000$ needed to beat $O(\log K)$ losses forces $t \ge 4$ per variable — matching or exceeding Wallace-tree adders.
   - **Complete Census of All Other Explicit Tensors in OpenAI Nov 24 & Companion Papers (Section 5):**
     - `Definition 8.1` (`Tag(h, w)` tagged permutation): **Theorem 5.1** gives a 3-line representation-theoretic Hölder proof that `Tag(h, w)` and **every** finite group-action tensor $T_{G, \pi} = \sum_{g \in G} \pi(g)_{AB} \otimes |g\rangle_C$ has **strictly zero** spectral-over-stabilizer gap on every triangle $\triangle \subset \mathbb R^d$.
     - `Lemma 3.2` (exterior algebra), `Proposition 5.2` (copying / Behrend 3-AP), `Theorem 12.1` (existential 6-party motif), and Anthropic's Hurwitz crossings ($N = 2, 4, 8$: gaps `0.01278`, `0.00292`, `0.01163`) and Heisenberg free boson VOA (`App. B`, slower convergence than free fermions at every finite $\mu$) are completely audited.

| Explicit Tensor Family | Source | Max Gap $\Delta$ | $T$-Count $T(\Psi)$ | Certified $c_T$ | Verdict vs `S41809` (`0.0133874`) |
|---|---|---:|---:|---:|---|
| Khoruzhii $K=1$ Free Fermion (`Thm 4.1`) | OAI26 §4.1 | `0.16000 n` (Weber) | $\Omega(n^2)$ (Fock nullity) | $O(1/n) \to 0$ | Blocked by $H = \Theta(n^2)$ modes & Wick determinants |
| Anthropic $K=1$ Free Boson (`App. B`) | `2610.00577v1` | `0.16000 n` (Weber) | $\Omega(n^2)$ | $O(1/n) \to 0$ | Same $E = \Theta(n^2)$ partition wall |
| $K$-Species Free Fermion ($\mu = 0.50..100$) | **This work (§2.1)** | `0.1476..0.1599 n` | $O(n)$ (with $R$-collapse) | $< 0.01289$ (3-reg adders) | Hits Weber ceiling at $H = O(n)$, capped by `Thm 4.1` |
| **Neveu–Schwarz $K$-Species Collapsed $R = 0$** | **This work (Thm 2.1)** | **`0.09161 n`** (`0.07559 K`) | **`18 K`** (linear!) | **`0.0041993`** (exact cert) | Linear $O(n)$, zero derivatives/dets; $3.4\times$ above `S41569` |
| **Ramond Zero-Mode Collapsed Crossing** | **This work (Thm 3.1)** | **`0.08839 N`** | **`20 N`** (`10 K`, linear!) | **`0.0044197`** (exact cert) | Pure Clifford on $\|D^{2N}\rangle \otimes \text{EPR}^{\otimes N}$; beats `S41809` iff $\tau_{\mathrm{Dicke}_3} < 3.301$ |
| Hurwitz Octonion ($N = 8$) / Singlet ($N = 2$) | `2610.00577v1` §4, H | `0.01163` / `0.01278` | $\ge 2n$ | $\le 0.00639$ | Strict sub-Weber ($\rho_+^2 + \rho_-^2 \ge 6.425$) |
| `Tag(h, w)` & All Group-Action Tensors $T_{G,\pi}$ | OAI26 Def 8.1 | **`0.00000`** | — | `0` | **Zero gap identically** (Thm 5.1, Weyl–Hölder) |
| Exterior Relocation (`Lem 3.2`) / Behrend (`Prop 5.2`) | OAI26 §3.2, §5.1 | **`0.00000`** | — | `0` | Collinear / stabilizer-saturated |

---

## 1. Exact Anatomy of Khoruzhii's Shifted Crossing (`OAI26 Thm 4.1`), Single-Block & Bit-Slice Reductions

### 1.1 Exact Formula from OpenAI Nov 24 Section 4.1 (pp. 16–19)

In OpenAI's November 24 preprint (`Theorem 4.1`), consider the free neutral (Majorana) fermion Fock space $\mathcal F = \bigwedge(\bigoplus_{i \ge 0} \mathbb Z e_i)$ on modes $i \in \mathbb Z_{\ge 0}$, with basis states given by finite subsets $I = \{i_1 < \dots < i_m\} \subset \mathbb Z_{\ge 0}$ of energy
$$h(I) := \sum_{i \in I}\!\left(i + \frac{1}{2}\right) \in \frac{1}{2}\mathbb Z_{\ge 0}.$$
Let $\mathcal S(H) := \{I \subset \mathbb Z_{\ge 0} : h(I) \le H\}$ and $D(H) := |\mathcal S(H)|$ (partitions of integers $2h \le 2H$ into distinct odd positive parts $1, 3, 5, \dots$), so $\log_2 D(H) \sim c\sqrt{H}$ with $c = \frac{\pi}{\sqrt{3}\ln 2} \approx 2.6169137$. With canonical anticommutation relations $\{c_i, c_j\} = \{a_i, a_j\} = 0$ and $\{a_i, c_j\} = \delta_{ij}\mathrm{Id}$, define the divided-derivative fields and normal-ordered vertex operators:
$$\psi(z) = \sum_{r \ge 0}\big(c_r z^r + a_r z^{-r-1}\big), \qquad \psi_i(z) = \partial_z^{(i)}\psi(z) = \sum_{r \ge 0}\!\left(\binom{r}{i} c_r z^{r-i} + (-1)^i\binom{r+i}{i} a_r z^{-r-1-i}\right),$$
$$Y_I(z) := \;\;:\psi_{i_1}(z)\cdots\psi_{i_m}(z):.$$
For nonempty $I, J \in \mathcal S_+(H)$ with $|I| = |J| = m$, $h = h(I)$, $h' = h(J)$, and $L = h + h' - 1 \in \mathbb Z_{\ge 0}$, eq. (4.1) of OAI26 proves:
$$(z - w)^L \Big(Y_I(z) Y_J(w) - (-1)^{m^2} Y_J(w) Y_I(z)\Big) = C_{IJ} \sum_{s \in \mathbb Z} z^{-s-1} w^s \,\mathrm{Id}, \qquad C_{IJ} = (-1)^{\binom{m}{2} + \sum_{i \in I} i}\det\!\left[\binom{i+j}{i}\right]_{i \in I,\, j \in J}.$$
Because the Pascal matrix $P_{i\ell} = \binom{i}{\ell}$ is unit lower triangular, Cauchy–Binet gives $C^{[m]} = D_{\mathrm{sign}} P^{[m]}(P^{[m]})^T$ unimodular over $\mathbb Z$ on each fixed-$m$ block. Extracting $[z^{-s-1} w^s]$ between $\alpha, \beta \in \mathcal S(E)$ gives $C \otimes \mathrm{Id}_{D(E)} = \sum_{m, h, h', a} (T_+^{(m, h, h', a)} + T_-^{(m, h, h', a)})$, where for $b_1 = -s - 1 - L + a$ and $b_2 = s - a$:
$$T_+^{(m, h, h', a)}(I, \alpha;\; J, \beta) = (-1)^a \binom{L}{a} \sum_{\gamma \in \mathcal S(E + H + s)} \langle \alpha \mid [z^{b_1}] Y_I \mid \gamma \rangle \langle \gamma \mid [w^{b_2}] Y_J \mid \beta \rangle.$$
Setting $H = (nt/c)^2$, $E = (nu/c)^2$, $s = \lfloor \delta n^2 / c^2 \rfloor$ yields $E_{X_+ X_-}(d_X) E_{Y_+ Y_-}(d_Y) = T_+ + T_-$ with $\log_2 d_X = nt + o(n)$, $\log_2 d_Y = nu + o(n)$, and flattening ranks $r_\pm = 2^{n\sqrt{t^2 + u^2 \pm \delta} + o(n)}$.

### 1.2 Three Exact Algebraic Simplifications of Khoruzhii's Witness

Before moving to $K$ species, we record three general simplifications that immediately strip away the apparent syntactic complexity of `OAI26 Thm 4.1`:

> **Proposition 1.1 (Single-Block Reduction, Eliminating $C^{-1}$, and Exact Wick-Determinant Form).**
> 1. **Elimination of $C^{-1}$, binomial multipliers, and energy sums:** Applying $C^{-1}$ at $X_+$ yields $E_{X_+ X_-}(d_X) E_{Y_+ Y_-}(d_Y) = \sum_{m, h, h', a, e} \big((C^{-1} \otimes I) T_+^{(m,h,h',a,e)} + (C^{-1}\otimes I) T_-^{(m,h,h',a,e)}\big)$, with at most $O(H^{4.5}) = O(n^9)$ summands. On the rectangle of Line 08 Theorem 1.3 (where $P(T_-) < 4n - \Omega(n)$), subadditivity over the $O(n^9)$ summands plus restriction monotonicity under the local map $C^{-1}$ on $X_+$ yields a **single** tuple $(m^*, h^*, h'^*, a^*, e^*)$ such that the **un-inverted**, scalar-stripped single-block tensor $T_+^* = U_* \circ_\gamma V_*$ has $P_{\mathrm{rect}}(T_+^*) \ge 4n - O(\log n)$, with intermediate energy fixed to $e_\gamma^* = e^* - b_1 - h^* = e^* + b_2 + h'^*$.
> 2. **Exact matrix entry:** Writing $\mathcal S_{m, h} = \{I : |I| = m,\, h(I) = h\}$, the factor $U_*(I, \alpha, \gamma) = \langle \alpha \mid [z^{b_1}] Y_I \mid \gamma \rangle$ has the exact Wick-determinant expansion
>    $$U_*(I, \alpha, \gamma) = \sum_{\substack{K \subseteq \alpha \cap \gamma \\ |K| = (m - |\alpha \triangle \gamma|)/2}} \mathrm{sgn}(\alpha, \gamma, K)\, \det\!\left[\binom{x_r}{i_k}\right]_{1 \le r, k \le m},$$
>    where $\{x_1, \dots, x_m\} = \big((\alpha \setminus \gamma) \cup K\big) \cup \big\{-q - 1 : q \in (\gamma \setminus \alpha) \cup K\big\} \subset \mathbb Z$.
> 3. **Bit-Slice Boolean Reduction:** For *any* integer tensor $W \in \mathbb Z^{2^{n_A} \times 2^{n_B} \times 2^{n_C}}$ with $|W_{ijk}| < 2^{B-1}$, expanding every entry in two's complement $W = -2^{B-1} W^{(B-1)} + \sum_{b=0}^{B-2} 2^b W^{(b)}$ with $W^{(b)} \in \{0, 1\}^{2^{n_A} \times 2^{n_B} \times 2^{n_C}}$ and applying scale invariance $F_\triangle(\pm 2^b T) = F_\triangle(T)$ plus subadditivity yields a **single Boolean bit-slice** $W^{(b^*)}$ satisfying
>    $$\log_2 F_\triangle(W^{(b^*)}) \;\ge\; \log_2 F_\triangle(W) - \log_2 B.$$
>    For Khoruzhii's $U_*$, $m \le \sqrt{2H}$, $|x_r|, i_k \le H$, and $|\alpha| \le \sqrt{2E}$, so $|U_*(I, \alpha, \gamma)| \le 2^{\sqrt{2E}}\, m!\, 2^{2mH} = 2^{O(n^3)}$, giving $B = O(n^3)$ and $\log_2 B = O(\log n) = o(n)$. Thus there exists a pure $\{0, 1\}$-valued Boolean tensor on $(n, n, \sqrt{2+\delta}\,n)$ qubits attaining the exact Weber–Fermat ceiling $\Delta_{\mathrm{Weber}} = 0.1600$.

**Proof.** (1) In the identity $E = (C^{-1} \otimes I) T_+ + (C^{-1} \otimes I) T_-$, $T_-$ is bounded globally as a single tensor of rank $\le \mathrm{poly}(H) D(E + H - s)$, giving $P_{\mathrm{rect}}((C^{-1}\otimes I)T_-) \le P_{\mathrm{rect}}(T_-) < 4n - \Omega(n)$. Hence $P_{\mathrm{rect}}((C^{-1}\otimes I)T_+) \ge 4n - o(n)$. Splitting $T_+$ into its $O(H^{4.5})$ blocks $(m, h, h', a, e)$ (with $e = h(\alpha) = h(\beta)$ since $\delta_{\alpha,\beta}$ preserves energy), subadditivity selects one block with $P_{\mathrm{rect}}((C^{-1}\otimes I) T_+^*) \ge 4n - O(\log n)$. Since $C^{-1}$ acts locally on $X_+$, restriction monotonicity gives $P_{\mathrm{rect}}(T_+^*) \ge P_{\mathrm{rect}}((C^{-1}\otimes I) T_+^*)$, and scale invariance drops the nonzero scalar $(-1)^{a^*}\binom{L^*}{a^*}$. (2) Normal ordering in $Y_I(z) = :\psi_{i_1}(z)\cdots\psi_{i_m}(z):$ requires every mode in $\alpha \setminus \gamma$ to be created, every mode in $\gamma \setminus \alpha$ to be annihilated, and some subset $K \subseteq \alpha \cap \gamma$ of size $(m - |\alpha \triangle \gamma|)/2$ to be annihilated and re-created; summing over all bijections from $I$ to $S_+ \sqcup S_-$ with fermion permutation signs produces $\det[\binom{x_r}{i_k}]$ since $(-1)^i\binom{q+i}{i} = \binom{-q-1}{i}$. The total $z$-exponent $\sum_{p \in S_+} p - \sum_{q \in S_-}(q+1) - \sum_{i \in I} i = h(\alpha) - h(\gamma) - h(I) = b_1$ is automatic. (3) Immediate from $F_\triangle(W) \le \sum_{b=0}^{B-1} F_\triangle(\pm 2^b W^{(b)}) = \sum_{b=0}^{B-1} F_\triangle(W^{(b)}) \le B \max_b F_\triangle(W^{(b)})$. $\blacksquare$

### 1.3 Why Original Single-Species Khoruzhii ($K = 1$) Remains Stuck at $\Omega(n^2)$ $T$-Count

Despite Proposition 1.1, two quantitative obstructions keep the original $K = 1$ construction above linear $T$-count:
1. **Uncompressed Fock-basis stabilizer nullity $\Omega(n^2)$:** In the uncompressed Fock encoding on $H = \Theta(n^2)$ mode qubits, every mode $i \in (H/2, H]$ can be occupied at most once per state, so (exactly as for $|W_M\rangle$, which has $\nu(|W_M\rangle) = M - 1$) the stabilizer nullity of the uncompressed state $|\widetilde U_*\rangle$ is $\nu(|\widetilde U_*\rangle) = \Theta(H) = \Theta(n^2)$. Since stabilizer nullity is non-increasing under Clifford unitaries, stabilizer ancillas, and Pauli postselection (Beverland–Campbell–Howard–Kliuchnikov 2020), preparing $|\widetilde U_*\rangle$ and then hashing down to $(n, n, \sqrt{2+\delta}\,n)$ qubits via `S41805` requires $T_{\mathrm{post}}(|\widetilde U_*\rangle) \ge \Omega(n^2)$.
2. **Intrinsic Wick-entry & finite-$H$ overhead:** Even in a compact encoding, typical states $I \in \mathcal S(H)$ have $m = |I| \approx \frac{6(\ln 2)^2}{\pi^2} n \approx 0.2921\, n$ parts with typical index magnitude $i_k = \Theta(n)$, so the individual binomial coefficients $\binom{x_r}{i_k}$ have bit-length $\Theta(n)$ (and $m$ of them require $\Omega(n^2)$ bit operations even per permutation term). Moreover, exact dynamic programming on $D(H)$ (computed in Section 5) shows that while $\frac{\log_2 D(2H)}{\log_2(D(H)-1)} = 1.4641$ already at $H = 100$ ($n = 22.79$), the polynomial prefactor $2H^3$ of OAI26's full sum delays compression past $H \gtrsim 250$ ($n \gtrsim 37$).

*(Warning against mod-2 reduction: Although `OAI26 Thm 4.1` holds modulo $2$, reducing $U_* \bmod 2$ and lifting $\{0,1\}$ back to $\mathbb C$ adds a $2 R'$ error term that breaks $T_+ + T_- = C \otimes \mathrm{Id}$ over $\mathbb C$, so mod-2 reduction cannot be used for complex stabilizer rank $\chi_{\mathbb C}$.)*

---

## 2. Breakthrough #1: $K$-Species Free-Fermion Lift & Exact High-Mode Collapse (Neveu–Schwarz $R = 0$)

### 2.1 Why $K = \Theta(n)$ Independent Fermion Species Slashes Energy $H$ from $\Theta(n^2)$ to $O(n)$

Take **$K \ge 1$ independent Majorana fermion species** $\psi^{(1)}(z), \dots, \psi^{(K)}(z)$, with anticommuting modes $\{a_{r, a}, c_{s, b}\} = \delta_{r, s}\delta_{a, b}\mathrm{Id}$ ($r, s \in \mathbb Z_{\ge 0}$, $a, b \in [K]$) and energy $h(r, a) = r + \frac{1}{2}$ independent of species $a$. The two-point contraction $\langle 0 | \psi_i^{(a)}(z)\psi_j^{(b)}(w)|0\rangle = \delta_{a, b} (-1)^i \binom{i+j}{i}/(z-w)^{i+j+1}$ is block-diagonal across species, so **eq. (4.1) of OAI26 holds verbatim for every $K \ge 1$**, with unimodular matrix $C_{IJ} = \pm \prod_{a=1}^K C_{I_a, J_a}$.

Setting energy per species $\mu = H / K$ fixed as $K \to \infty$, the free-fermion entropy per species is
$$s(\mu) = \frac{1}{\ln 2}\!\left(\beta \mu + \sum_{r \ge 0} \ln(1 + e^{-\beta(r + 1/2)})\right), \qquad \mu = \sum_{r \ge 0} \frac{r + 1/2}{e^{\beta(r + 1/2)} + 1}.$$
Because $\log_2 D_K(\mu K) \sim K s(\mu)$ and $s(\mu) \sim c\sqrt{\mu}$ already approaches $\sqrt{\mu}$ rapidly at small $\mu$:
- At $\mu = 0.25$: $s(0.25) = 1.2527$, $\Delta = \mathbf{0.135458}$ ($84.7\%$ of the Weber ceiling!), with $H = 0.20\, n$ (**sub-linear in $n$**!);
- At $\mu = 0.50$: $s(0.50) = 1.8114$, $\Delta = \mathbf{0.147622}$ ($92.3\%$ of Weber!), with $H = 0.276\, n$;
- At $\mu = 2.00$: $s(2.00) = 3.6813$, $\Delta = \mathbf{0.156883}$ ($98.1\%$ of Weber!);
- At $\mu = 100$: $s(100) = 26.1649$, $\Delta = \mathbf{0.159937}$ ($99.96\%$ of Weber!).

### 2.2 Exact High-Mode Collapse at $R = 0$: Zero Derivatives, Zero Determinants, $\{-1, 0, +1\}$ Entries!

To eliminate **all** derivatives $\partial_z^{(i)}$, **all** binomial coefficients, **all** Wick determinants, **and** $C^{-1}$ simultaneously, we restrict the external legs $I, J$ (on $X_+, X_-$) and $\alpha, \beta$ (on $Y_+, Y_-$) **exclusively to mode $r = 0$**:
- $I, J \subseteq [K]$ with $|I| = |J| = m_X$ (energy $h(I) = h(J) = m_X/2$, so $Y_I(z) = \prod_{a \in I} \psi^{(a)}(z)$ needs **no normal ordering** and satisfies $C_{IJ} = (-1)^{\binom{m_X}{2}}\delta_{I, J}$ identically!);
- $\alpha, \beta \subseteq [K]$ with $|\alpha| = |\beta| = m_Y$ occupying mode $r = 0$ only (energy $m_Y/2$).

Crucially, we do **not** truncate the field operator $\psi^{(a)}(z) = \sum_{r \ge 0}(c_{r,a} z^r + a_{r,a} z^{-r-1})$ (which would destroy VOA locality — see Section 4.3). Instead, we keep the **100% exact** infinite-mode crossing identity and observe that the external projection onto $r = 0$ **collapses all intermediate excited modes $r \ge 1$ into a single indicator bit $S_a \in \{0, 1\}$ per species**:

> **Theorem 2.1 (Neveu–Schwarz $K$-Species Collapsed $R = 0$ Crossing & Strictly Linear $T$-Count Witness).**  
> Fix integers $K \ge 1$, $1 \le m_X, m_Y \le K$, and $s \in \mathbb Z$, and set $L = m_X - 1$. For $I, \alpha, \gamma, S \in \{0, 1\}^K$, define the $\{-1, 0, +1\}$-valued 3-party tensor
> $$U(I, \alpha;\; \gamma, S) := \mathbf 1_{(\alpha \oplus \gamma) + S = I} \cdot (-1)^{\sum_{1 \le b < a \le K} I_a (\gamma_b \oplus S_b) + \sum_{a=1}^K S_a \gamma_a},$$
> where $(\alpha \oplus \gamma) + S = I$ holds coordinatewise in $\mathbb Z$ (equivalently $d_a := \alpha_a \oplus \gamma_a$ satisfies $(d_a, S_a) \in \{00, 10, 01\}$ and $I_a = d_a \oplus S_a$). For $w, q \in \{0, \dots, K\}$, let $U_{w, q}$ denote the restriction of $U$ to $|I| = m_X$, $|\alpha| = m_Y$, $|\gamma| = w$, $|S| = q$.
> 1. **(Exact Collapsed Crossing Identity):** On $\mathbb C^{\binom{K}{m_X}}_{X_+} \otimes \mathbb C^{\binom{K}{m_X}}_{X_-} \otimes \mathbb C^{\binom{K}{m_Y}}_{Y_+} \otimes \mathbb C^{\binom{K}{m_Y}}_{Y_-}$,
>    $$E_{X_+ X_-}\!\left(\binom{K}{m_X}\right) E_{Y_+ Y_-}\!\left(\binom{K}{m_Y}\right) \;=\; T_+ + T_-,$$
>    where $T_+ = \sum_{w, q} c^+_{w, q}\, (U_{w, q} \circ_C U_{w, q})$ is supported exclusively on $(w, q)$ satisfying $w + 3q \le m_X + m_Y + 2s$, and $T_- = \sum_{w, q} c^-_{w, q}\, (U_{w, q}^{\mathrm{col}} \circ_{C'} U_{w, q}^{\mathrm{col}})$ (across the swapped cut $(X_+, Y_-) \mid (X_-, Y_+)$) is supported exclusively on $(w, q)$ satisfying $w + 3q \le m_X + m_Y - 2s - 2$, with exact integer scalars
>    $$c^+_{w, q} = \sum_{a=0}^L (-1)^a \binom{L}{a} N(m_X + m_Y + 2(s - a),\, w,\, q), \qquad c^-_{w, q} = -(-1)^{m_X^2} \sum_{a=0}^L (-1)^a \binom{L}{a} N(m_Y - m_X + 2(a - s),\, w,\, q),$$
>    where $N(M, w, q) := \binom{(M - w - q)/2 - 1}{q - 1}$ when $q \ge 1$, $M - w - 3q \in 2\mathbb Z_{\ge 0}$ (and $N(M, w, 0) = \mathbf 1_{M = w}$, $0$ otherwise).
> 2. **(Exact Linear Postselected $T$-Count):** For every $(m_X, m_Y, w, q)$ and every triple of binary linear hashes $(h_A, h_B, h_C)$, the hashed tensor $(H_{h_A} \otimes H_{h_B} \otimes H_{h_C}) U_{w, q}$ is preparable (up to a global nonzero scalar) from at most **$18 K + O(\log K)$** copies of $|T\rangle$ by a postselected Clifford circuit.
> 3. **(Exact Certified Non-Partial-Swap Lower Bound):** Setting $\theta = m_X/K = m_Y/K$ and $\sigma = s/K$ with collapsed entropy $s_{\mathrm{col}}(\mu) := \max_{\frac{1}{2}\alpha_w + \frac{3}{2}\alpha_q \le \mu} \big(h_2(\alpha_w) + h_2(\alpha_q)\big)$ achieves:
>    - Peak spectral-over-stabilizer gap **$\Delta = 0.091610\, n$** at $\theta = 0.228, \sigma = -0.02964$ ($2.66\times$ larger than `S41808`'s `0.03439`),
>    - Exact-rational `Fraction`-certified stabilizer-rank exponent (verified at $\theta = 286/1000$, $\sigma = -45474/1000000$, $u = 82098/100000$ in `verify_line15.py`):
>      $$c_T \;\ge\; \mathbf{0.0041993} \qquad (\text{strictly } > 0.004199).$$

**Proof.**
*(1) Exact High-Mode Collapse.* Start from the $K$-species version of OAI26 eq. (4.1) for $I, J \subseteq [K]$ of size $m_X$ (all mode $r = 0$, so $L = m_X - 1$ and $C_{IJ} = (-1)^{\binom{m_X}{2}}\delta_{I, J}$):
$$(z - w)^{m_X - 1}\Big(Y_I(z) Y_J(w) - (-1)^{m_X^2} Y_J(w) Y_I(z)\Big) = (-1)^{\binom{m_X}{2}}\delta_{I, J} \sum_{s \in \mathbb Z} z^{-s-1} w^s \,\mathrm{Id}.$$
Take $[z^{-s-1} w^s]$ between $\langle \alpha |$ and $| \beta \rangle$ where $\alpha, \beta$ occupy mode $r = 0$ only ($|\alpha| = |\beta| = m_Y$). In the $a$-th term of $(z - w)^{m_X - 1} = \sum_{a=0}^{m_X - 1} (-1)^a \binom{m_X - 1}{a} z^{m_X - 1 - a} w^a$, the intermediate state $\gamma$ in $T_+$ has exact energy $e_2(a) = \frac{m_X + m_Y}{2} + s - a$ (and in $T_-$, $\tilde e_2(a) = \frac{m_Y - m_X}{2} + a - s \le \frac{m_X + m_Y}{2} - s - 1$).

Because $\alpha, \beta$ contain no modes $r \ge 1$ and each species $a' \in [K]$ is acted on at most once by $Y_I = \prod_{a' \in I} \psi^{(a')}$ and at most once by $Y_J$, any intermediate state $\gamma$ contributing a nonzero term must have **at most one** occupied mode $r_{a'} \ge 1$ per species $a'$. Write $\gamma_{\mathrm{lo}} \in \{0, 1\}^K$ for its mode-$0$ occupations, $S \subseteq [K]$ for the set of species with an occupied mode $r_{a'} \ge 1$, and $\mathbf r = (r_{a'})_{a' \in S} \in \mathbb Z_{\ge 1}^{|S|}$.
- For $a' \notin I$: $\alpha_{a'} = \gamma_{\mathrm{lo}, a'}$ and $S_{a'} = 0$.
- For $a' \in I$: either $S_{a'} = 0$ and $\gamma_{\mathrm{lo}, a'} = \alpha_{a'} \oplus 1$ (creation/annihilation of mode $0$), or $S_{a'} = 1$ and $\gamma_{\mathrm{lo}, a'} = \alpha_{a'}$ (annihilation of $r_{a'} \ge 1$).
Thus $(\alpha \oplus \gamma_{\mathrm{lo}}) + S = I$ identically. Ordering modes lexicographically by $(a', r)$, applying $Y_I = \psi^{(i_1)} \cdots \psi^{(i_{m_X})}$ right-to-left on $|\gamma\rangle$ moves $\psi^{(a')}$ past untouched species $b < a'$ (picking up $(-1)^{\sum_{b < a'} (\gamma_{\mathrm{lo}, b} \oplus S_b)}$) and, if $S_{a'} = 1$, annihilates mode $r_{a'} \ge 1$ past mode $0$ (picking up $(-1)^{\gamma_{\mathrm{lo}, a'}}$). Hence $\langle \alpha | [z^{b_1}] Y_I | \gamma_{\mathrm{lo}}, S, \mathbf r \rangle = U(I, \alpha; \gamma_{\mathrm{lo}}, S)$ is **identically independent of $\mathbf r$**! Similarly, because each $\psi^{(a')}$ is Hermitian on modes ($c_r^\dagger = a_r$), $Y_J^\dagger = (-1)^{\binom{m_X}{2}} Y_J$, so $\langle \gamma_{\mathrm{lo}}, S, \mathbf r | [w^{b_2}] Y_J | \beta \rangle = (-1)^{\binom{m_X}{2}} U(J, \beta; \gamma_{\mathrm{lo}}, S)$, canceling the global sign $(-1)^{\binom{m_X}{2}}$ on the LHS! Summing over all $\mathbf r \in \mathbb Z_{\ge 1}^q$ with $\sum_{a' \in S}(r_{a'} + \frac{1}{2}) = e_2(a) - \frac{1}{2} w$ (i.e. $\sum (r_{a'} - 1) = (2 e_2(a) - w - 3q)/2$) yields the exact scalar $N(2 e_2(a), w, q)$, proving (1). (Independently verified with 0/4,788 mismatches in `verify_line15.py`.)

*(2) Exact $18 K + O(\log K)$ Postselected Clifford+$|T\rangle$ Circuit.*
1. **Local constraint $(d_a, S_a) \in \{00, 10, 01\}$ ($2 K$ $|T\rangle$-states):** On each species $a \in [K]$, apply the Clifford unitary $Z_1 \mathrm{CNOT}_{1\to 2} H_1 \mathrm{CNOT}_{1\to 2}$ to $|T\rangle|T^\dagger\rangle$ (verified in `verify_line15.py`), producing the exact 2-qubit state
   $$|\phi_0\rangle_{d_a, S_a} = \sqrt{2}\,|00\rangle + |01\rangle + i\,|10\rangle.$$
   Across $K$ species, the extra local amplitudes give $(\sqrt{2})^{K - |I|} i^{|d|}$, which reduces to the **constant global scalar** $(\sqrt{2})^{K - m_X} i^{m_X - q}$ once $|I| = m_X$ and $|S| = q$ are fixed!
2. **Free register $\alpha$ and linear copies ($0$ $T$-gates):** Initialize $|\alpha\rangle = |+\rangle^{\otimes K}$ and compute $I_a = d_a \oplus S_a$ and $\gamma_a = \alpha_a \oplus d_a$ via CNOTs ($0$ $T$-gates).
3. **Exact Jordan–Wigner phase ($0$ $T$-gates):** Compute parity ancillas $p_b = \gamma_b \oplus S_b$ via CNOTs, apply $\mathrm{CZ}(I_a, p_b)$ for all $1 \le b < a \le K$ and $\mathrm{CZ}(S_a, \gamma_a)$ for all $a \in [K]$, and uncompute $p_b$ by CNOTs ($0$ $T$-gates!).
4. **Four exact Hamming-weight projections ($16 K + O(\log K)$ $|T\rangle$-states):** To enforce $|x| = m$ on any $K$-bit register $x \in \{0, 1\}^K$, run a carry-save Wallace tree of $K - w_2(K) \le K$ full/half adders (Boyar–Peralta 2005), where each full adder $(a, b, c) \mapsto (a \oplus b \oplus c,\, a \oplus ((a \oplus b) \land (a \oplus c)))$ uses **1 postselected `AND` gadget**: on $|u, v\rangle$ with ancillas $|w\rangle = |a\rangle = |+\rangle$, apply phase $\omega^{a - (a \oplus u) - (a \oplus v) + (a \oplus u \oplus v)}$ (using exactly **$4$ $|T\rangle$-states**), $\mathrm{CZ}(a, w)$, $S(w)$, and postselect $|a\rangle$ onto $|+\rangle$, yielding exact output $2 |u, v, u \cdot v\rangle$ (verified on all 8 inputs in `verify_line15.py`). Postselect the $\lceil \log_2(K+1) \rceil$ output sum bits onto the binary digits of $m$, and **postselect every intermediate carry/sum ancilla onto $|+\rangle$** — since $\langle + | 0 \rangle = \langle + | 1 \rangle = 2^{-1/2}$, this disentangles all intermediate ancillas at **$0$ extra $T$-gate cost** with uniform constant amplitude! Performing this on $I, \alpha, \gamma, S$ uses $4 \cdot (4 K + O(\log K)) = 16 K + O(\log K)$ $|T\rangle$-states.
5. **Three-register `S41805` linear hashing ($0$ $T$-gates):** Compute $h_A(I) \in \mathbb F_2^{\ell_A}$, $h_B(\alpha) \in \mathbb F_2^{\ell_B}$, $h_C(\gamma, S) \in \mathbb F_2^{\ell_C}$ into fresh registers by CNOTs and postselect the original $I, \alpha, \gamma, S$ registers onto $|+\rangle$, costing **$0$ $T$-gates** and producing $(H_{h_A} \otimes H_{h_B} \otimes H_{h_C}) U_{w, q}$ on $(\ell_A, \ell_B, \ell_C)$ qubits.

Total magic-state cost: $2K + 16K + O(\log K) = 18 K + O(\log K)$.

*(3) Spectral Lower Bound & Exact Rational Certificate.* By subadditivity over the $\le (K+1)^2$ pairs $(w, q)$, the `S41805` isolation bound over $(2K+1)^3$ hash triples, and `S41806`–`S41807` 2-copy transport on the rectangle $(u, v_0)$ with $2 u h_2(\theta) > s_{\mathrm{col}}(\theta - \sigma)$, we obtain $c_T \ge \frac{1}{18} \Delta_K(\theta, \sigma, u, w)$, where exact Gibbs convex duality $s_{\mathrm{col}}(\mu) \le \log_2(1 + x^{-1}) + \log_2(1 + x^{-3}) + 2\mu \log_2 x$ ($\forall x \ge 1$) yields the exact `Fraction` certificate $c_T \ge 0.00419931 > 0.004199$ in `verify_line15.py`. $\blacksquare$

---

## 3. Breakthrough #2: Ramond Zero-Mode Collapsed Crossing & Exponential Exact Stabilizer Rank of Ternary Dicke States

Can we eliminate the weight constraints on registers $B$ and $C_1$ entirely by giving the mode-$0$ fermions **energy zero**? Yes — this is the **Ramond sector** of $K = 2N$ Majorana fermions!

### 3.1 Exact Ramond Zero-Mode Crossing Identity & Clifford Reduction

Let $K = 2N$ ($N \ge 1$). Take $2N$ Hermitian Majorana zero modes $\psi_0^{(1)}, \dots, \psi_0^{(2N)}$ acting on the $2^N$-dimensional ground space $\mathcal H_0 = (\mathbb C^2)^{\otimes N}$ via Jordan–Wigner Pauli strings:
$$\psi_0^{(2j-1)} = Z_1 \cdots Z_{j-1} X_j, \qquad \psi_0^{(2j)} = Z_1 \cdots Z_{j-1} Y_j \qquad (j = 1, \dots, N),$$
satisfying $\{\psi_0^{(a)}, \psi_0^{(b)}\} = 2 \delta_{a, b}\mathrm{Id}$. Adjoin anticommuting excited modes $c_{r, a}, a_{r, a}$ ($r \ge 1, a \in [2N]$) of integer energy $r$ with $\{a_{r, a}, c_{s, b}\} = 2 \delta_{r, s}\delta_{a, b}\mathrm{Id}$ and $\{\psi_0^{(a)}, c_{r, b}\} = \{\psi_0^{(a)}, a_{r, b}\} = 0$, and form the Ramond fields
$$\tilde\psi^{(a)}(z) := \psi_0^{(a)} + \sum_{r \ge 1}\big(c_{r, a} z^r + a_{r, a} z^{-r}\big), \qquad Y_I(z) := \prod_{a \in I} \tilde\psi^{(a)}(z) \quad (I \subseteq [2N]).$$
The two-point vacuum contraction is $\langle 0 | \tilde\psi^{(a)}(z)\tilde\psi^{(b)}(w)|0\rangle = \delta_{a, b}\frac{z + w}{z - w}$, giving the **exact Ramond crossing identity** for $|I| = |J| = m$:
$$(z - w)^{m - 1}\Big(Y_I(z) Y_J(w) - (-1)^{m^2} Y_J(w) Y_I(z)\Big) = (-1)^{\binom{m}{2}} 2^m \, \delta_{I, J} \sum_{s \in \mathbb Z} z^{m - 1 - s} w^s \,\mathrm{Id}.$$

> **Theorem 3.1 (Ramond Zero-Mode Collapsed Crossing, Clifford Reduction to Ternary Dicke States, and Exponential Exact Stabilizer Rank).**  
> Fix integers $N \ge 1$ ($K = 2N$), $1 \le m \le 2N$, and $0 \le t \le m - 1$. For $0 \le q \le m$, define the 3-party tensor $U_{m, q}$ on $\mathbb C^{\binom{2N}{m}}_A \otimes (\mathbb C^2)^{\otimes N}_B \otimes \big((\mathbb C^2)^{\otimes N} \otimes \mathbb C^{\binom{2N}{q}}\big)_C$ by
> $$U_{m, q}(I, \alpha;\; \gamma_0, S) := \mathbf 1_{S \subseteq I}\, (-1)^{\mathrm{invs}(S, I \setminus S) + \binom{q}{2}} \langle \alpha \mid \prod_{b \in I \setminus S} \psi_0^{(b)} \mid \gamma_0 \rangle,$$
> and let $V_{m, q}(J, \beta; \gamma_0, S) := \mathbf 1_{S \subseteq J}(-1)^{\mathrm{invs}(J \setminus S, S)} \langle \gamma_0 | \prod_{b \in J \setminus S} \psi_0^{(b)} | \beta \rangle$.
> 1. **(Exact Collapsed Crossing & Local $Z$-Equivalence):** Extracting $[z^{m - 1 - t} w^t]$ on $\mathcal H_0 \cong (\mathbb C^2)^{\otimes N}$ yields
>    $$(-1)^{\binom{m}{2}} 2^m \, E_{X_+ X_-}\!\left(\binom{2N}{m}\right) E_{Y_+ Y_-}(2^N) \;=\; \sum_{q = 0}^{t} \tilde c_q^+\, (U_{m, q} \circ_C V_{m, q}) \;+\; \sum_{q = 0}^{m - 1 - t} \tilde c_q^-\, (U_{m, q}^{\mathrm{col}} \circ_{C'} V_{m, q}^{\mathrm{col}}),$$
>    with $\tilde c_q^+ = \sum_{a = 0}^{t - q} (-1)^a \binom{m-1}{a} N_{\mathrm{R}}(t - a, q)$, $\tilde c_q^- = -(-1)^{m^2} \sum_{a = t + q}^{m - 1} (-1)^a \binom{m-1}{a} N_{\mathrm{R}}(a - t, q)$, where $N_{\mathrm{R}}(E, q) = 2^q \binom{E - 1}{q - 1}$ for $q \ge 1, E \ge q$ ($N_{\mathrm{R}}(0, 0) = 1$). Moreover, $V_{m, q}$ is **locally Clifford-equivalent** to $U_{m, q}$ via single-qubit $Z$ gates on the even-indexed Majoranas of $A$ and $C_2$:
>    $$V_{m, q}(J, \beta;\; \gamma_0, S) \;=\; (-1)^{\binom{m}{2}} (-1)^{\#\{j : 2j \in J\} + \#\{j : 2j \in S\}} \, U_{m, q}(J, \beta;\; \gamma_0, S),$$
>    so $P_\triangle(V_{m, q}) = P_\triangle(U_{m, q})$ identically for every triangle $\triangle \subset \mathbb R^d$.
> 2. **(Pure-Clifford Reduction to a Single Ternary Dicke State):** Let $|D^K_{n_0, n_1, n_2}\rangle := \sum_{\substack{u, S \in \{0, 1\}^K \\ u \cap S = \emptyset,\, |u| = n_1,\, |S| = n_2}} |u\rangle |S\rangle$ be the $2K$-qubit ternary Dicke state ($n_0 + n_1 + n_2 = K$). There exists an explicit **pure Clifford unitary** $\mathcal C_{\mathrm{Clifford}}$ ($0$ $T$-gates!) such that
>    $$|U_{m, q}\rangle \;=\; \mathcal C_{\mathrm{Clifford}}\Big( |D^{2N}_{2N - m,\; m - q,\; q}\rangle_{A, C_2} \otimes |\mathrm{EPR}\rangle_{B, C_1}^{\otimes N} \Big).$$
> 3. **(Exponential Exact Stabilizer Rank of Ternary Dicke States & Non-Partial-Swap $c_T$ Bound):** Taking $\theta = m/(2N) = 27/100$ and $\alpha = t/m = 43/100$ on the explicit rational asymmetric triangle certified in `verify_line15.py`:
>    - There exists $q^* \in \{0, \dots, t\}$ ($q^* \le 0.1161 K$) such that for $n_X = 2 h_2(\theta) \approx 1.6829$, $n_Y = 1$, $n_C \le 1 + 2 h_2(\alpha\theta) \approx 2.0361$, the compressed Ramond tensor $|V_{h_A, h_{C_2}}\rangle$ achieves spectral-over-stabilizer gap $\Delta_{\mathrm{Ramond}} \ge \mathbf{0.08839414}\, N - O(\log N)$.
>    - Consequently, the ternary Dicke states satisfy the **exponential exact stabilizer-rank lower bound**:
>      $$\liminf_{K \to \infty} \frac{1}{K} \log_2 \chi\!\Big(|D^K_{\lfloor 0.73 K \rfloor,\; \lfloor 0.1539 K \rfloor,\; \lfloor 0.1161 K \rfloor}\rangle\Big) \;\ge\; \mathbf{0.0441970} \qquad (\text{strictly } > 0.04419).$$
>      *(In fact, the bound holds for the surviving slice $(2N-m, m-q^*, q^*)$ for some $q^* \le 0.1161 K$; because $U_{m, q^*}$ is a single pure-Clifford image of $|D^{2N}_{2N-m, m-q^*, q^*}\rangle \otimes |\mathrm{EPR}\rangle^{\otimes N}$, $\max_{0 \le q \le \lfloor 0.1161 K \rfloor} \chi(|D^K_{K-m, m-q, q}\rangle) \ge 2^{0.044197 K - O(\log K)}$.)*
>    - Preparing $|D^{2N}_{2N - m, m - q^*, q^*}\rangle$ in $10 K + O(\log K) = 20 N + O(\log N)$ $|T\rangle$-states (via $2K$ for $u_a S_a = 0$ plus $4K + 4K$ for $|u| = m - q^*$ and $|S| = q^*$) certifies the exact non-partial-swap bound
>      $$c_T \;\ge\; \mathbf{0.0044197} \qquad (\text{strictly } > 0.004419).$$
>    - More generally, if $\tau_{\mathrm{Dicke}_3} := \sup_{0 \le q \le 0.1161 K} \limsup_{K \to \infty} \frac{T_{\mathrm{post}}(|D^K_{K-m, m-q, q}\rangle)}{K}$, then
>      $$c_T \;\ge\; \frac{0.0441970}{\tau_{\mathrm{Dicke}_3}},$$
>      which beats `S41809` (`0.0133874`) whenever $\tau_{\mathrm{Dicke}_3} < \mathbf{3.3014}$ and attains **`0.02210`** at the stabilizer-nullity floor $\tau_{\mathrm{Dicke}_3} = 2$.

**Proof.**
*(1)* In $[z^{m-1-t} w^t]\big((z-w)^{m-1}(Y_I(z)Y_J(w) - (-1)^{m^2}Y_J(w)Y_I(z))\big)$, the $a$-th term $z^{m-1-a}w^a$ gives intermediate energy $E_+ = t - a$ in $T_+$ and $E_- = a - t$ in $T_-$. Since $\alpha, \beta \in \mathcal H_0$ have zero excited modes, any surviving intermediate state has at most one excited mode $r_a \ge 1$ in each species $a \in S \subseteq I \cap J$ with $\sum_{a \in S} r_a = E_\pm$ ($q = |S|$ choices, multiplicity $2^q \binom{E_\pm - 1}{q - 1}$ from $\{a_{r,a}, c_{r,a}\} = 2$). Moving all $a_{r,a}$ ($a \in S$) to the right of $\psi_0^{(b)}$ ($b \in I \setminus S$) yields $(-1)^{\mathrm{invs}(S, I\setminus S) + \binom{q}{2}}$; moving $c_{r,a}$ ($a \in S$) to the left of $\psi_0^{(b)}$ ($b \in J \setminus S$) yields $(-1)^{\mathrm{invs}(J\setminus S, S)}$. For the local equivalence $V_{m, q} \sim U_{m, q}$: since each $\psi_0^{(b)}$ is Hermitian and pairwise anticommuting,
$$\langle \gamma_0 | \psi_0^{(b_1)} \cdots \psi_0^{(b_{m-q})} | \beta \rangle = (-1)^{\binom{m-q}{2}} \overline{\langle \beta | \psi_0^{(b_1)} \cdots \psi_0^{(b_{m-q})} | \gamma_0 \rangle}.$$
Using $\mathrm{invs}(J \setminus S, S) + \mathrm{invs}(S, J \setminus S) = q(m - q)$ and $q(m-q) + \binom{m-q}{2} + \binom{q}{2} = \binom{m}{2}$ gives $V_{m, q} = (-1)^{\binom{m}{2}} \overline{U_{m, q}}$. Complex conjugation fixes real $\psi_0^{(2j-1)} = Z^{\otimes(j-1)}X_j$ and negates pure-imaginary $\psi_0^{(2j)} = Z^{\otimes(j-1)}Y_j$, multiplying by $(-1)^{\#\{j : 2j \in J \setminus S\}} = (-1)^{\#\{j : 2j \in J\}} (-1)^{\#\{j : 2j \in S\}}$ (a local $Z$-gate on $A$ and a local $Z$-gate on $C_2$). (Verified to $10^{-12}$ on all 10 cases $N = 1, 2, 3$ in `verify_line15.py`.)

*(2)* Start from $|D^{2N}_{2N-m, m-q, q}\rangle_{u, S} \otimes \sum_{\gamma_0 \in \{0,1\}^N} |\gamma_0\rangle_B |\gamma_0\rangle_{C_1}$.
- Apply $\mathrm{CZ}(S_a, u_b)$ for all $1 \le a < b \le 2N$ (implements $(-1)^{\mathrm{invs}(S, u)}$ with $0$ $T$-gates; global sign $(-1)^{\binom{q}{2}}$ is trivial).
- For $a = 2N, 2N-1, \dots, 1$ (in decreasing order!), apply controlled-$\psi_0^{(a)}$ from control $u_a$ onto register $B$: for $a = 2j - 1$, apply $\mathrm{CNOT}(u_a \to B_j)$ and $\mathrm{CZ}(u_a, B_1), \dots, \mathrm{CZ}(u_a, B_{j-1})$; for $a = 2j$, apply $S(u_a)$, $\mathrm{CNOT}(u_a \to B_j)$, and $\mathrm{CZ}(u_a, B_1), \dots, \mathrm{CZ}(u_a, B_j)$ (all pure Clifford!). Because gates are applied in decreasing order of $a$, they produce the exact matrix product $\big(\prod_{b \in u} \psi_0^{(b)}\big) |\gamma_0\rangle$ on $B$.
- Apply $\mathrm{CNOT}(S_a \to u_a)$ for all $a \in [2N]$ to transform $|u\rangle_A \mapsto |u \oplus S\rangle_A = |I\rangle_A$ ($0$ $T$-gates).

*(3) Asymmetric 2-Copy Transport & Rational Certificate.* Place $(X_+, X_-, Y_+, Y_-) = (e_1, -e_1, e_2, -e_2)$ in $\mathbb R^2$ with unit vectors $e_1 = (\cos\phi, \sin\phi)$, $e_2 = (\cos\phi, -\sin\phi)$. Then $P(E) = (2n_X + 2n_Y)N - O(\log N)$. Across cut $(X_+, Y_-) \mid (X_-, Y_+)$, placing centers at $\pm \varepsilon z_-$ with $z_- = \frac{n_X e_1 - n_Y e_2}{\|n_X e_1 - n_Y e_2\|_2}$ gives
$$\frac{P(T_-)}{N} \le 2n_X + 2n_Y - 2\varepsilon\big(\|n_X e_1 - n_Y e_2\|_2 - \rho_-\big) + O(\varepsilon^2) + o(1),$$
so choosing $\phi$ with $\|n_X e_1 - n_Y e_2\|_2 > \rho_-$ kills $T_-$ and forces $P(T_+) \ge (2n_X + 2n_Y)N - O(\log N)$. Subadditivity selects $q^* \in \{0, \dots, t\}$ with $P(U_{m, q^*} \circ_C V_{m, q^*}) \ge (2n_X + 2n_Y)N - O(\log N)$. Placing $U_{m, q^*}$ on $\eta \triangle = (\eta A, \eta B, 0)$ and $V_{m, q^*}$ on $-\eta \triangle$, using $P_\triangle(V_{m, q^*}) = P_\triangle(U_{m, q^*})$, letting $N \to \infty$ then $\eta \downarrow 0$ yields
$$\liminf_{N \to \infty} \frac{P_\triangle(U_{m, q^*})}{N} \ge n_X (e_1 \cdot A) + n_Y (e_2 \cdot B).$$
Hashing $A$ and $C_2$ via `S41805` gives widths $(n_X N, N, n_C N) + O(1)$ with $1 \le n_C \le \rho_+ = 1 + 2h_2(\alpha\theta) \approx 2.0361$. Because $n_X \approx 1.6829 \le 1 + 1 = n_Y + \min(n_C)$ and $\rho_+ \le n_X + n_Y$, **all three BFG triangle inequalities hold uniformly for every $q^* \in \{0, \dots, t\}$**, and since $r_C > 0$, $P_{\max}^{\mathrm{stab}}(\triangle) \le (r_A n_X + r_B n_Y + r_C \rho_+) N + O(1)$. The exact-rational `Fraction` certificate at $\theta = 27/100$, $\alpha = 43/100$, $\tan(\phi/2) = 523571/1000000$, $\tan(\theta_1/2) = 42777/100000$, $\tan(\theta_2/2) = -35494/100000$, $r_2 = 93611/100000$ in `verify_line15.py` proves $\Delta_{\mathrm{Ramond}} / N \ge 0.08839414$, hence both $\chi(|D^{2N}_{2N-m, m-q^*, q^*}\rangle) \ge \chi(|V_{h_A, h_{C_2}}\rangle) \ge 2^{0.0441970 K - O(\log K)}$ (since Clifford+postselection preserves stabilizer states!) and $c_T \ge 0.08839414 / 20 = 0.00441970$. $\blacksquare$

*(Note on careful quantifier: As stated in the proof, subadditivity guarantees the exponential stabilizer-rank lower bound for at least one surviving $q^* \in \{0, \dots, \lfloor 0.1161 K \rfloor\}$ — we do not know a priori which $q^* \le 0.1161 K$ survives, though $c_T \ge 0.0044197$ holds unconditionally because every $q^* \le 0.1161 K$ has preparation cost $\le 20 N + O(\log N)$.)*

---

## 4. Sharp $T$-Count & Structural Barriers: Why `0.0133874` Is Not Yet Beaten

### 4.1 Universal Zero-Stabilizer Nullity Ceiling & 3-Register 4-$T$-Adder Impossibility

Why did both our Neveu–Schwarz $R = 0$ crossing (`0.00420`) and Ramond zero-mode crossing (`0.00442`) — and in fact **every** $K$-species higher-$R$ crossing ($R = 1, 2, \dots, \infty$) even at the full Weber ceiling — stay below `S41809` (`0.0133874`)? We prove a 3-line exact theorem explaining this completely:

> **Theorem 4.1 (Zero-Stabilizer Nullity Ceiling & 3-Register 4-$T$-Adder Impossibility).**  
> Let $|\Psi\rangle \in (\mathbb C^2)^{\otimes n_A} \otimes (\mathbb C^2)^{\otimes n_B} \otimes (\mathbb C^2)^{\otimes n_C}$ be *any* 3-party state on $n_{\mathrm{tot}} = n_A + n_B + n_C$ qubits, with postselected Clifford+$|T\rangle$ cost $T_{\mathrm{post}}(|\Psi\rangle)$ and stabilizer nullity $\nu(|\Psi\rangle) := n_{\mathrm{tot}} - \dim_{\mathbb F_2}\mathrm{Stab}(|\Psi\rangle)$.
> 1. **(Universal Zero-Stabilizer Ceiling):** By Line 08 Theorem 2.2(3) and stabilizer nullity monotonicity $T_{\mathrm{post}}(|\Psi\rangle) \ge \nu(|\Psi\rangle)$:
>    $$c_T(\Psi) \;\le\; \frac{2\sqrt{3} - 3}{9} \cdot \frac{n_{\mathrm{tot}}}{\nu(|\Psi\rangle)} \;\approx\; 0.0515668 \cdot \frac{n_{\mathrm{tot}}}{\nu(|\Psi\rangle)}.$$
>    In particular, **every** zero-stabilizer tripartite Euclidean witness ($\nu(|\Psi\rangle) = n_{\mathrm{tot}}$) is unconditionally capped at $c_T \le \mathbf{0.0515668}$. Reaching `0.06–0.10+` via `S41568` **requires** an extensive cross-party Pauli stabilizer subgroup $\dim\mathrm{Stab}(|\Psi\rangle) = \Omega(n_{\mathrm{tot}})$ (as in our Ramond EPR construction, which has $\dim\mathrm{Stab} \ge 2N$).
> 2. **(3-Register 4-$T$-Adder Impossibility Even at the Absolute Weber Ceiling):** Suppose $|\Psi\rangle$ has balanced outer widths $(n, n, (2 - R)n)$ ($R \in (0, 2)$) and its preparation enforces an energy/weight constraint on all three registers via 4-$T$-per-bit Hamming-weight/energy adders, so $T_{\mathrm{post}}(|\Psi\rangle) \ge 4(n + n + (2-R)n) = (16 - 4R)n$. Then **even if $|\Psi\rangle$ attains the absolute Weber–Fermat ceiling $\Delta_{\mathrm{Weber}}(R)$**,
>    $$\frac{\Delta_{\mathrm{Weber}}(R)}{16 - 4R} \;=\; \frac{t^2(1-t)}{4(1+3t)} \;\le\; \frac{2\sqrt{3} - 3}{36} \;\approx\; \mathbf{0.01289171} \;<\; \frac{312059745}{23309949007} \;=\; c_{\mathrm{S41809}} \qquad (\forall R \in (0, 2)).$$

**Proof.**
(1) By Line 08 Theorem 2.2(3), $\log_2 F_\triangle(|\Psi\rangle) - P_{\max}^{\mathrm{stab}}(\triangle)/W_3 \le \frac{2\sqrt{3}-3}{9} n_{\mathrm{tot}}$ for every triangle $\triangle$. Since Pauli stabilizers map to Pauli stabilizers under Clifford unitaries, adjoining $|0\rangle$ leaves $\nu$ unchanged, and Pauli postselection cannot increase $\nu$ (an anticommuting stabilizer is replaced and then eliminated with the qubit, leaving $\nu$ unchanged; a commuting non-stabilizer adds a stabilizer and reduces $\nu$ by 1), $T_{\mathrm{post}}(|\Psi\rangle) \ge \nu(|\Psi\rangle)$.  
(2) Parameterize $R = \frac{4t^2}{1+t^2}$ ($t = \sqrt{\frac{R}{4-R}} \in (0, 1)$). By Line 08 Theorem 2.2(2), $\Delta_{\mathrm{Weber}}(R) = \frac{4t^2(1-t)}{(1+t^2)(1+3t)}$, while $16 - 4R = \frac{16}{1+t^2}$. Dividing cancels $(1+t^2)$ identically:
$$\frac{\Delta_{\mathrm{Weber}}(R)}{16 - 4R} = \frac{t^2(1-t)}{4(1+3t)} \le \frac{2\sqrt{3} - 3}{36},$$
with unique maximum at $t = 1/\sqrt{3}$ ($R = 1$). Exact rational squaring in `verify_line15.py` confirms $12 < (3 + 36 c_{\mathrm{S41809}})^2 \approx 12.123952$, hence $\frac{2\sqrt{3}-3}{36} < c_{\mathrm{S41809}}$ strictly. $\blacksquare$

### 4.2 Exact 1-$T$/bit Small Dicke States & the $\mathbb Q(\zeta_8)$ Lagrange-Interpolation Barrier

Can we beat $4$ $T$-gates per bit for Dicke states $|D^K_m\rangle$ or $|D^K_{n_0, n_1, n_2}\rangle$? We test two natural approaches and establish their exact limits:

1. **Direct mod-8 phase interference (beats $4K$ for $K \le 6$, hits period-8 wall at $K \ge 7$):**
   Using a single ancilla $|k\rangle = |+\rangle$, applying $\mathrm{CNOT}(k \to x_1, \dots, x_K)$ before a single layer $T^{\otimes K}$ and postselecting $|k\rangle$ onto $|+\rangle$ produces the interference amplitude $\omega^{|x|} + \omega^{K - |x|}$ at cost **$1.0$ $|T\rangle$-state per bit**! Combined with a parity check ($0$ $T$-gates), this yields exact 1-$T$/bit preparations (verified in `verify_line15.py`):
   - $|D^3_1\rangle$ ($3$ qubits): **$2$ $|T\rangle$-states** ($0.667$/bit, Clifford-equivalent to $|\phi_0\rangle$);
   - $|D^4_2\rangle$ ($4$ qubits, $|x|$ even): $\omega^{|x|} + \omega^{4 - |x|} = 2i\,\mathbf 1_{|x|=2}$ (**$4$ $|T\rangle$-states**);
   - $|D^5_2\rangle$ ($5$ qubits, $|x|$ even): $\omega^{|x|} + \omega^{-1}\omega^{5 - |x|} = 2i\,\mathbf 1_{|x|=2}$ (**$5$ $|T\rangle$-states**);
   - $|D^6_3\rangle$ ($6$ qubits, $|x|$ odd): $\omega^{|x|} + \omega^{6 - |x|} = 2\omega^3\,\mathbf 1_{|x|=3}$ (**$6$ $|T\rangle$-states**).
   At $K = 7$ (odd parity $|x| \in \{1, 3, 5, 7\}$), $\omega^{|x|} + \omega^{6-|x|}$ leaves both $|x|=3$ and $|x|=7$ alive due to period $8$ of $\omega = e^{i\pi/4}$; separating $\Delta \equiv 4 \pmod 8$ from $\Delta = 0$ reverts to $4$ $T$-gates per bit (matching $T_{\mathrm{post}}(|CCZ\rangle) = 4$ from Line 04 Theorem 4).

2. **Lagrange interpolation of $|D^K_{n_0, n_1, n_2}\rangle$ via product states $(|00\rangle + z|10\rangle + w|01\rangle)^{\otimes K}$:**
   Because linear hashing $(H_{h_A} \otimes I_B \otimes H_{h_C})$ commutes with linear combinations, applying Lagrange interpolation to $(|00\rangle + z|10\rangle + w|01\rangle)^{\otimes K} = \sum_{a+b \le K} z^a w^b |D^K_{K-a-b, a, b}\rangle$ over $\binom{K+2}{2}$ points $(z_j, w_\ell)$ lets subadditivity select a **single** product-state witness $W_{h_A, h_C}(z^*, w^*)$ with **zero** binary adders and log-loss $\le 2\log_2(K+1)$ (plus $\sim 3\log_2 K$ from hashing and $q^*$). However, overcoming this $\sim 5 \log_2 K$ finite-$K$ loss in Ramond ($\Delta = 0.0884\, N = 0.0442\, K$) requires $K \gtrsim 1500$, which requires $\gtrsim 1500$ distinct interpolation points per variable. Exact $\mathbb Q(\zeta_8)$ enumeration of **all** $(t+1)$-qubit stabilizer states contracted with $|T\rangle^{\otimes t}$ on `r66-gpu-3` (`~/line15/exact_m1.py`, $2,423,520$ 5-qubit stabilizer states) gives:

| $t$ (`|T>` copies) | Exact distinct 1-qubit ratios $M_1(t)$ in $\mathbb Q(\zeta_8)$ | Exact distinct 2-qubit $(1, z, w, 0)$ pairs | Exact distinct $(1, 1, w, 0)$ values |
|---:|---:|---:|---:|
| $t = 1$ | **17** | 0 | 0 |
| $t = 2$ | **65** | **48** | **4** |
| $t = 3$ | **401** | **480** | **16** |
| $t = 4$ | **2,201** | — | — |

   Consequently, reaching $K \gtrsim 1500$ requires $t \ge 4$ $|T\rangle$-states per variable — giving $T_{\mathrm{post}} \ge 4K$ per variable (no improvement over Boyar–Peralta/Gidney 4-$T$-per-bit Wallace trees, which achieve $K \to \infty$ with zero finite-$K$ loss!).

### 4.3 Three Additional Structural No-Go Diagnostics

1. **Unconstrained-register energy penalty ($R = 0$ is optimal among unconstrained fermion registers):** Eliminating weight adders on $A$ and $B$ by setting $\theta_X = \theta_Y = 0.50$ (unconstrained $|+\rangle^{\otimes K}$ on $A, B$, projected onto $|I| = |\alpha| = K/2$ only inside the spectral proof by restriction monotonicity) slashes $T$-count to $10K$ (Neveu–Schwarz, $c_T = 0.00308$) or $12N$ (Ramond, $c_T = 0.00287$), or even $6K$ if only $|S| = q^*$ is checked (Neveu–Schwarz Test 1: $\Delta = 0.00920$, $c_T = 0.00153$). Why does $\Delta$ drop $3\times$? Because uniform $\{0, 1\}^n$ has average energy $1.499\times$ above the Gibbs energy at $R = 0$ ($0.25$ vs $0.1668$), worsening to $1.667\times$ at $R = 1$ and $\frac{\pi^2}{12(\ln 2)^2} = 1.712\times$ at $K = 1$ (giving only $\Delta \approx 0.006$ at $K = 1$). Moreover, no binary linear code $\mathcal C \subseteq \mathbb F_2^K$ without zero columns can lower average Hamming weight below $K/2$, so linear codes cannot replicate low-weight Gibbs ensembles at $0$ $T$-gates.
2. **Blocked $k_0$-out-of-$b$ free-fermion crossings:** Restricting each block of $b$ species to weight $k_0$ eliminates global $A, B$ adders at $b = 2^q, k_0 = 1$, but shrinks entropy per species to $\frac{\log_2 b}{b}$: peak gap for $k_0 = 1$ is only $\Delta = 0.01030$ at $b = 16$ ($k_0 = 4, b = 16$ gives $\Delta = 0.02486$).
3. **Why finite-mode / cyclic $\mathbb Z_N$ truncation and finite exterior algebra fail:**
   - Truncating $\psi^{(a)}(z)$ to $M$ modes yields $(z - w)\{\psi_M(z), \psi_M(w)\} = z^M w^{-M} - z^{-M} w^M \ne 0$ in $\mathbb C[z, z^{-1}, w, w^{-1}]$ (an integral domain). Passing to $\mathbb C[z]/(z^{2M} - 1)$ makes $(z - w)\delta_{2M}(z, w) \equiv 0$, which kills the **diagonal** $I = J$ term $\delta_{2M}(z, w)^m = (2M)^{m-1}\delta_{2M}(z, w)$ as soon as $m \ge 2$!
   - In the finite exterior algebra $\bigwedge \mathbb C^Q$ (without spectral variable $z$), expanding $D_J L_I = \sum_{k=0}^a \pm T_k$ across $D_J L_I$ (column rank $\binom{Q}{a+b}$) leaves partial-contraction terms $T_k = \sum_{|S|=k} L_{I\setminus S} D_{J\setminus S}$ in which $S$ and $\tilde\gamma$ **can overlap** (because $\delta_{ij} = D_j L_i + L_i D_j$ acts on both $\beta_i = 0$ and $\beta_i = 1$), forcing the $k = a - 1$ term to have full row-cut rank $\binom{Q}{a-1}\binom{Q}{b-1} = 2^{(n_X + n_Y) - O(\log Q)}$ ($\rho_{\mathrm{row}} = 2$, zero gap!). Thus VOA locality $(z - w)^L$ is strictly essential to cancel $k \le a - 1$.

---

## 5. Complete Census of All Other Explicit Tensors in OpenAI Nov 24 & Companion Crossing Literature

### 5.1 Universal Zero-Gap Theorem for `Tag(h, w)` (`OAI26 Definition 8.1`) & All Group-Action Tensors

In OpenAI Nov 24 Section 8 (Definition 8.1, p. 31), the tagged permutation tensor $\mathrm{Tag}(h, w)$ on $N = 2^h$ records with $w$-bit payloads is the 3-party tensor
$$|\mathrm{Tag}(h, w)\rangle = \sum_{\pi \in S_N} \sum_{p \in (\{0, 1\}^w)^N} |p\rangle_A |\pi(p)\rangle_B |\pi\rangle_C \in \mathbb C^{D}_A \otimes \mathbb C^{D}_B \otimes \mathbb C^{N!}_C \qquad (D = 2^{wN}).$$
For $N = 2, w = 1$, this is the 5-qubit controlled-SWAP (Fredkin) tensor $|I_{AB}\rangle|0\rangle_C + |\mathrm{SWAP}_{AB}\rangle|1\rangle_C$. We prove that **neither `Tag(h, w)` nor any finite group-action tensor can ever beat the BFG stabilizer cap on any triangle**:

> **Theorem 5.1 (Universal Zero-Gap Barrier for `Tag(h, w)` and All Finite Group-Action Tensors).**  
> Let $G$ be any finite group and $\pi : G \to \mathrm{GL}(D, \mathbb C)$ any finite-dimensional complex representation. Define the 3-party controlled group-action tensor
> $$T_{G, \pi} := \sum_{g \in G} \sum_{x, y = 1}^D \pi(g)_{x, y} \, |x\rangle_A |y\rangle_B |g\rangle_C \in \mathbb C^D \otimes \mathbb C^D \otimes \mathbb C^{|G|}.$$
> Then for **every** nondegenerate triangle $\triangle = (A, B, C) \subset \mathbb R^d$ with Gromov products $r_A, r_B, r_C > 0$ and semiperimeter $W_3 = r_A + r_B + r_C$,
> $$F_\triangle(T_{G, \pi}) \;\le\; D^{\frac{r_A + r_B}{W_3}} |G|^{\frac{r_C}{W_3}} \;=\; 2^{P_{\max}^{\mathrm{stab}}(\triangle;\, \log_2 D,\, \log_2 D,\, \log_2 |G|)/W_3}.$$
> In particular, OpenAI Definition 8.1's $\mathrm{Tag}(h, w)$ ($G = S_{2^h}$, $D = 2^{w 2^h}$) has **zero** spectral-over-stabilizer gap on every triangle $\triangle \subset \mathbb R^d$.

**Proof.** By Maschke's theorem, decompose $\mathbb C^D \cong \bigoplus_{\rho \in \widehat G} V_\rho \otimes \mathbb C^{m_\rho}$ into irreducible representations of dimensions $d_\rho = \dim V_\rho$ and multiplicities $m_\rho \ge 0$, so that $\sum_{\rho} d_\rho m_\rho = D$. On register $C = \mathbb C[G]$, apply the unitary non-abelian Fourier transform $|g\rangle \mapsto \sum_{\rho \in \widehat G} \sqrt{\frac{d_\rho}{|G|}} \sum_{i, j=1}^{d_\rho} \rho(g)_{ij} |\rho, i, j\rangle$ (an invertible local linear map on $C$, preserving $F_\triangle$). By Schur orthogonality $\sum_{g \in G} \rho(g)_{ij} \overline{\rho'(g)_{i'j'}} = \frac{|G|}{d_\rho}\delta_{\rho,\rho'}\delta_{i,i'}\delta_{j,j'}$ (and local basis change on $A, B$ into the irrep decomposition), $T_{G, \pi}$ is locally equivalent to the direct sum over $\rho \in \widehat G$:
$$T_{G, \pi} \;\cong\; \bigoplus_{\rho \in \widehat G,\, m_\rho > 0} \Big( E_{AB}(m_\rho) \otimes E_{AC}(d_\rho) \otimes E_{BC}(d_\rho) \Big).$$
Each summand is a product of three identity wires, whose exact Euclidean price on $\triangle$ is
$$P_\triangle\big(E_{AB}(m_\rho) E_{AC}(d_\rho) E_{BC}(d_\rho)\big) = (r_A + r_B)\log_2 m_\rho + (r_A + r_C + r_B + r_C)\log_2 d_\rho = (r_A + r_B)\log_2(d_\rho m_\rho) + r_C \log_2(d_\rho^2).$$
Using additivity of $F_\triangle$ on direct sums, $\theta_{AB} := \frac{r_A + r_B}{W_3} \in (0, 1)$, $\theta_C := \frac{r_C}{W_3} = 1 - \theta_{AB}$, and Hölder's inequality together with $\sum_{\rho} d_\rho^2 = |G|$:
$$F_\triangle(T_{G, \pi}) = \sum_{\rho} (d_\rho m_\rho)^{\theta_{AB}} (d_\rho^2)^{\theta_C} \;\le\; \left(\sum_\rho d_\rho m_\rho\right)^{\theta_{AB}} \left(\sum_\rho d_\rho^2\right)^{\theta_C} = D^{\theta_{AB}} |G|^{\theta_C}. \qquad \blacksquare$$

*(Verified directly on $S_2, S_3, S_4$ Weyl modules in `verify_line15.py`; for $N=2, w=1$ Fredkin, $F_\triangle(\mathrm{Fredkin}) = 3^{\theta_{AB}} + 1 < 2 \cdot 2^{\theta_{AB}}$ strictly.)*

### 5.2 Remaining Explicit Constructions in OpenAI Nov 24 & Anthropic `2610.00577v1`

1. **OAI26 `Lemma 3.2` (Exterior-Algebra One-Index Relocation):** Uses $D_j L_i + L_i D_j = \delta_{ij} I$ on $\bigwedge^b k^Q$ across **collinear** sites $A, C, B$ ($d(A, C) + d(C, B) = d(A, B)$), where $W_3 = d(A, B)$ and every price is bounded by flattening ranks (zero stabilizer gap).
2. **OAI26 `Proposition 5.2` (Label Copying & Behrend 3-AP Triangle):** Both the supply tensor $E_{AB}(n)E_{BC}(n)E_{CA}(n) = \langle n, n, n\rangle$ and target $\Delta_3(n^{2-o(1)})$ are stabilizer states (zero gap).
3. **OAI26 `Theorem 12.1` & `Lemma 12.2` (Six-Party Motif):** Purely existential via Strassen strict spectral comparison (`Lemma 2.2`), supplying no explicit tensor.
4. **Anthropic `2610.00577v1` Section 4 & Appendix H (Hurwitz Crossings $N = 2, 4, 8$):**
   For the octonion 8-square identity $R + C = 2 E(8)$ (verified on all $8^4 = 4096$ tuples in `verify_line15.py`), $R = N\Pi_+$ and $C = 2I - R$ commute across the row cut with eigenspaces of dimensions $d_1 = N$ and $d_2 = N^2 - N$ (and $d_1 = 1, d_2 = 3$ for the single-bit singlet identity $E(2) = \mathrm{SWAP} - 2|\Psi^-\rangle\langle\Psi^-|$). Expanding $(R + TC)^{\otimes t} = \sum_{i=0}^t A_i T^i$ gives exact rank exponents $\rho_{\mathrm{row}}(\alpha) = \min\!\big(2,\, \frac{h_2(\alpha) + \alpha\log_2 d_2 + (1-\alpha)\log_2 d_1}{\log_2 N}\big)$ and $\rho_{\mathrm{col}}(\alpha) = \rho_{\mathrm{row}}(1 - \alpha)$:
   - Single-bit singlet ($N=2$, $1$ vs $3$): $\rho_{\mathrm{row}} = 1.7796$, $\rho_{\mathrm{col}} = 1.8050$, $\Delta = 0.012776$ ($\rho_+^2 + \rho_-^2 = 6.425$; strictly weaker than `S41802`'s linear-code partial swaps!).
   - Quaternion ($N=4$, $4$ vs $12$): $\rho_{\mathrm{row}} = 1.8931$, $\rho_{\mathrm{col}} = 1.8994$, $\Delta = 0.002920$. Note also $\widehat C = \frac{1}{2} C = I - 2\Pi_+$ is a unitary involution, so by Line 07 Theorem 1.2 its rectangle price satisfies $P(\widehat C) \ge P(\mathrm{SWAP}^{\otimes 2}) = 8 v_0$ (strictly worse than SWAP).
   - Octonion ($N=8$, $8$ vs $56$): $\rho_{\mathrm{row}} = 1.7899$, $\rho_{\mathrm{col}} = 1.8123$, $\Delta = 0.011627$.
   All three cap at $c_T \le \Delta / 2 \le 0.00639 < c_{\mathrm{S41809}}$.
5. **Anthropic `2610.00577v1` Appendix B (Heisenberg Free-Boson VOA Crossing):** Uses integer partitions $p(E) \sim 2^{c_{\mathrm{HR}}\sqrt{E}}$ ($c_{\mathrm{HR}} = \frac{\pi\sqrt{2/3}}{\ln 2} \approx 3.7009$). Lifting to $K$ boson species at energy $\mu = E/K$ converges strictly *slower* to the Weber ceiling than $K$ free fermions at every finite $\mu$: e.g., at $\mu = 0.25$, $K$-boson gives $\Delta = 0.0552$ vs $K$-fermion `0.1355`; at $\mu = 1.0$, `0.0793` vs `0.1538`; at $\mu = 100$, `0.1385` vs `0.1599`. Furthermore, bosonic Fock modes allow arbitrary occupation multiplicities (no Pauli exclusion!), preventing the $R = 0$ binary high-mode collapse of Theorems 2.1 and 3.1.

---

## 6. Strategic Takeaway & Next Attack Priority

This line resolves the Khoruzhii / OAI26 explicit-tensor program sharply:
- **What we broke:** We demolished the $\Omega(n^2)$ $T$-count wall of Khoruzhii's Theorem 4.1 via $K$-species high-mode collapse, delivering two explicit, elementary, strictly linear-$T$-count non-partial-swap witnesses (**Neveu–Schwarz $R = 0$**: $c_T \ge 0.0041993$; **Ramond zero-mode**: $c_T \ge 0.0044197$) and proving the first **exponential exact stabilizer-rank lower bound $\chi(|D^K\rangle) \ge 2^{0.044197 K - O(\log K)}$ for ternary Dicke states**.
- **What remains blocked (and the exact door it opens):** Theorem 4.1 proves that **no** crossing witness using 4-$T$-per-bit energy adders on all three registers can beat `0.0133874` (exact cap $\frac{2\sqrt{3}-3}{36} \approx 0.0128917$). **However**, our **Ramond Zero-Mode Reduction (Theorem 3.1)** isolates an extraordinarily clean single-state target that **bypasses all binary partial-swap ceilings (`0.018828`) AND the zero-stabilizer nullity ceiling (`0.05157`)**:
  > **Concrete Target to Smash `S41809` (`0.0133874`) and `0.020+`:** Find a postselected Clifford+$|T\rangle$ preparation (or $\mathrm{poly}(K)$-term decomposition) of the ternary Dicke state $|D^K_{0.73K, 0.1539K, 0.1161K}\rangle$ (or its $(A, C_2)$-hashed image) using **fewer than $3.301\, K$** $|T\rangle$-states (current upper bound $10K$, nullity lower bound $2K$ before hashing and $1.428 K$ after hashing!).
  - Alternatively, find a **Clifford-code-friendly** (non-Hamming-weight) crossing decomposition whose external legs $X, Y$ are unconstrained binary spaces $\{0, 1\}^n$ and whose intermediate cut is constrained by a low-$T$ algebraic condition rather than a global integer sum.

---

## Ledger `## Attempts` Record for Open Goal `S41810`

- `2026-11-27 (round66-line15)` Mined OpenAI Nov 24 (`Thm 4.1` Khoruzhii shifted crossing, `Def 8.1` `Tag(h,w)`, `Lem 3.2`, `Prop 5.2`, `Thm 12.1`) and Anthropic `2610.00577v1` (§4 Hurwitz, App. B boson VOA) for low-$T$ witnesses: no exponent $> 0.0133874$ yet, but shattered Line 08's $\Omega(n^2)$ Khoruzhii barrier down to strictly linear $O(n)$ via two new $K$-species collapsed free-fermion crossing witnesses — Neveu–Schwarz $R=0$ ($\Delta = 0.0916\,n$, $T=18K$, exact `Fraction` cert $c_T \ge 0.0041993$) and Ramond zero-mode ($\Delta = 0.08839\,N$, pure Clifford Majorana circuit on ternary Dicke $|D^{2N}\rangle \otimes \text{EPR}^{\otimes N}$, proving $\chi(|D^K_{0.73K, 0.1539K, 0.1161K}\rangle) \ge 2^{0.044197 K - O(\log K)}$ and exact `Fraction` cert $c_T \ge 0.0044197$, beating `S41809` whenever $\tau_{\mathrm{Dicke}_3} < 3.3014$); proved exact 3-register 4-$T$-adder impossibility ceiling $(2\sqrt{3}-3)/36 \approx 0.0128917 < c_{\mathrm{S41809}}$ even at the Weber ceiling, zero-stabilizer nullity ceiling $(2\sqrt{3}-3)/9 \approx 0.051567$, exact $\mathbb Q(\zeta_8)$ Lagrange-interpolation barrier ($M_1(1..4) = (17, 65, 401, 2201)$ from all $2{,}423{,}520$ 5-qubit stabilizer states on `r66-gpu-3`), and universal zero-gap barrier for `Tag(h,w)` and all finite group-action tensors $T_{G,\pi}$. See `attacks/round66-exponent-push/15-khoruzhii-shifted-crossing-and-oai26-explicit-tensors.md` and `verify_line15.py`.
