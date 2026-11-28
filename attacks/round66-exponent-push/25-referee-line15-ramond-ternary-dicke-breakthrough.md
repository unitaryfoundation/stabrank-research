# Round 66 — Wave 3, Line 25: Independent Adversarial Referee Audit of Line 15 (Khoruzhii Shifted Crossing, Ramond Ternary Dicke Reduction & Explicit Tensor Barriers)

**Date:** 2026-11-27  
**Audited Files:**
- Report: [`attacks/round66-exponent-push/15-khoruzhii-shifted-crossing-and-oai26-explicit-tensors.md`](15-khoruzhii-shifted-crossing-and-oai26-explicit-tensors.md)
- Verifier: [`attacks/round66-exponent-push/verify_line15.py`](verify_line15.py)

---

## Executive Headline Verdict

**THE MAIN BREAKTHROUGH STANDS — WITH SPECIFIC REPAIRS REQUIRED BEFORE WAVE 3 (`Lines 21–23`) BUILDS ON IT.**

Every core quantitative claim of Line 15 is **mathematically sound after targeted repairs**:
1. **Neveu–Schwarz $R = 0$ Collapsed Crossing (Theorem 2.1):** Exact crossing identity, $18K$ postselected Clifford+$|T\rangle$ circuit (including the critical Wallace-tree $|+\rangle$-postselection disentangling trick!), 3-register `S41805` hashing, and exact `Fraction`-certified bound $c_T \ge 0.0041993$ **all hold**.
2. **Ramond Zero-Mode Collapsed Crossing & Ternary Dicke Reduction (Theorem 3.1):** Exact crossing identity, local $Z$-equivalence $V_{m, q} \sim U_{m, q}$, existence of a pure Clifford unitary $\mathcal C_{\mathrm{Clifford}}$ ($0$ $T$-gates!), asymmetric 2-copy transport, uniform BFG triangle verification, 2-register `S41805` hashing, exact `Fraction`-certified bound $c_T \ge 0.0044197$, and exponential exact stabilizer rank $\ge 2^{0.0441970 K - O(\log K)}$ **all hold** — **HOWEVER**, we caught **two concrete bugs** that must be fixed immediately:
   - **Bug 3.1A (Clifford gate-order sign bug in $\mathcal C_{\mathrm{Clifford}}$, line 191):** The author's literal gate sequence $S(u_a), \mathrm{CNOT}(u_a \to B_j), \mathrm{CZ}(u_a, B_1 \dots B_j)$ implements $+i Z_j X_j = -Y_j$ instead of $+Y_j$ (`err = 2.00` on $N = 1, 2, 3$ — missed because `verify_line15.py` claimed to test the Clifford reduction without actually simulating it!). One-gate repair: replace $S(u_a)$ by $S^\dagger(u_a)$ (or put $\mathrm{CZ}(u_a, B_j)$ before $\mathrm{CNOT}(u_a \to B_j)$).
   - **Bug 3.1B (Quantifier mismatch on ternary Dicke states & syntax error in $\tau_{\mathrm{Dicke}_3}$, lines 21–22, 176, 180, 302, 309):** The displayed bound $\liminf_{K \to \infty} \frac{1}{K} \log_2 \chi(|D^K_{\lfloor 0.73 K \rfloor, \lfloor 0.1539 K \rfloor, \lfloor 0.1161 K \rfloor}\rangle) \ge 0.0441970$ is **unproved** for the specific slice $q = \lfloor 0.1161 K \rfloor$. What IS proved (and sharpened by our audit) is an **existential** $q^*(K)$ automatically forced into the strictly ternary band **$0.05668 K \le q^*(K) \le 0.1161 K$** (ruling out binary Dicke $q^* = 0$!). Wave 3 (`Lines 21–23`) MUST prepare ternary Dicke states uniformly across $q \in [0.05668 K, 0.1161 K]$ to obtain $c_T \ge 0.0441970 / \tau_{\mathrm{Dicke}_3}$.
3. **Nullity & 4-$T$-Adder Ceilings (Theorem 4.1):** Part (2) (`0.0128917 < c_{S41809}`) is **airtight**. Part (1) (`0.051567` universal zero-stabilizer ceiling) had a **citation gap** (Line 08 Theorem 2.2(3) only proved the balanced isosceles case and checked general triangles numerically) — **we close this gap completely with a self-contained 5-line analytical proof via Descartes' Inner Soddy Circle!**
4. **Universal Zero-Gap Barrier for `Tag(h, w)` & Group-Action Tensors (Theorem 5.1):** We caught a **real mathematical error on line 270** when $|G| > D^2$ — which **actually hits `Tag(h, w)` itself** for every fixed $w$ and large $h$ (e.g. `Tag(4, 1)` has $16! \approx 2^{44.25} > 2^{32} = D^2$!) — plus a missing complex conjugate in the Fourier transform (line 273). Both have **1-line repairs** ($\sum_{m_\rho > 0} d_\rho^2 \le \min(|G|, D^2)$), salvaging the theorem unconditionally.
5. **Small Dicke Side Remark (Section 4.2(1), lines 228–234):** **FAILS** on three counts: $|D^3_1\rangle$ is **not** preparable from $2$ $|T\rangle$-states (refuted by exhaustive enumeration of all $36{,}720$ 4-qubit stabilizer states!), the CNOT-sandwich circuit omits the mandatory second $\mathrm{CNOT}(k \to x_1, \dots, x_K)$, and the $|D^5_2\rangle$ formula uses $6$ $|T\rangle$-states (not $5$). These errors are completely isolated to Section 4.2(1) and do **not** affect Theorems 2.1, 3.1, 4.1, or 5.1.

---

## Per-Theorem Verdict Table

| Claim / Section | Verdict | Core Truth Stands? | Defects Found & Repair Status |
|---|---|---|---|
| **Proposition 1.1** (Single-block, Wick det, bit-slice) | **PASS WITH MINOR FIXES** | **YES** | Minor entry-bound slip on line 73 ($|x_r| \le E + H + |s| = O(n^2)$, not $\le H$); conclusion $B = O(n^3)$ unchanged. |
| **Theorem 2.1** (Neveu–Schwarz $R = 0$, $18K$, `0.0041993`) | **PASS WITH MINOR FIXES** | **YES** | Wallace-tree + $|+\rangle$-postselection **verified exact** (`max_err <= 5.7e-17`); exact cost $\le 18K - 16$ (no $+O(\log K)$ needed). Clarify Step 2 register allocation. |
| **Theorem 3.1** (Ramond crossing, Clifford to ternary Dicke, `0.044197/K`, `0.0044197`) | **PASS WITH MINOR FIXES** | **YES** | **(1)** Gate-order sign bug on line 191 ($S \to S^\dagger$ or swap $\mathrm{CZ}/\mathrm{CNOT}$); **(2)** Quantifier mismatch on eq. (176) & lines 21–22, 180, 302, 309 — repaired to $\exists q^* \in [0.05668K, 0.1161K]$ and fixed $\tau_{\mathrm{Dicke}_3}$ scope; **(3)** Line 302 hashed nullity typo (`1.428 K` $\to \le 1.3595 K$). |
| **Theorem 4.1** (Nullity ceiling `0.051567` & 4-$T$-adder cap `0.0128917`) | **PASS WITH MINOR FIXES** | **YES** | Part (2) airtight. Part (1) citation gap (Line 08 Thm 2.2(3) was balanced/isosceles only) **closed by 5-line Descartes Soddy-circle proof**; define $c_T(\Psi)$ explicitly, require $\nu \ge 1$, distinguish unhashed ($\dim\mathrm{Stab} \ge 2N$) vs hashed ($\ge 0.719N$, or $\ge 0.311N$ over surviving $q^*$) Ramond states. |
| **Section 4.2(1)** (1-$T$/bit small Dicke states) | **FAIL** *(side remark only)* | **NO** for $|D^3_1\rangle$ (2T) & $|D^5_2\rangle$ (5T); **YES** for $|D^4_2\rangle$ (4T), $|D^6_3\rangle$ (6T) after CNOT fix | Exhaustive check of all 36,720 4-qubit stabilizer states proves $T_{\mathrm{post}}(|D^3_1\rangle) \ge 3$ (not Clifford-equiv to $|\phi_0\rangle$); missing 2nd $\mathrm{CNOT}$ on line 229; $|D^5_2\rangle$ phase $\omega^{-1}$ costs a 6th $|T\rangle$-state. Does NOT affect Theorems 2.1–5.1. |
| **Section 4.2(2)** ($\mathbb Q(\zeta_8)$ Lagrange barrier table) | **PASS** | **YES** | Independently confirmed $M_1(1) = 17$, $M_1(2) = 65$, and at $t = 2$: $48$ pairs $(1, z, w, 0)$ and $4$ values $(1, 1, w, 0)$. Note: line 29 calls this "Theorem 4.2", though Section 4.2 leaves it unnumbered. |
| **Theorem 5.1** (Zero gap for `Tag(h, w)` & $T_{G, \pi}$) | **PASS WITH MINOR FIXES** | **YES** | **(1)** Line 270's stabilizer-cap equality is **FALSE** when $|G| > D^2$ (including `Tag(4, 1)`!) — repaired in 1 line via $\sum_{m_\rho > 0} d_\rho^2 \le \min(|G|, D^2)$; **(2)** Missing complex conjugate in $U_{\mathrm{FT}}$ (line 273) and explicit $(S \otimes (S^{-1})^T \otimes I_C)$ reduction for non-unitary $\pi$. |
| **Sections 4.3 & 5.2** (Structural no-gos & census) | **PASS** | **YES** | All algebraic arguments (finite-mode truncation, cyclic kill, Hurwitz gaps `0.012776`, `0.002920`, `0.011627`, collinear `Lem 3.2`) independently confirmed. |
| **`verify_line15.py`** | **PASS WITH MINOR FIXES** | **YES** | Exact `Fraction` interval library and Certificates A & B are 100% sound. **Script gaps:** Sec `[5]` never tests $\mathcal C_{\mathrm{Clifford}}$; Sec `[3]` prints `PASS` for `|D^3_1> (2T)` without testing it and tests 6-$T$ phase for `|D^5_2>`; Sec `[7]` only tests $|G| \le D^2$. |

---

## Detailed Theorem-by-Theorem Independent Audit & Exact Repairs

### 1. Proposition 1.1 & Section 1.3 (Single-Block Khoruzhii Reduction & $\Omega(n^2)$ Fock Nullity)

- **Re-derivation:**
  - *Block count:* $m \le \sqrt{2H}$ ($O(H^{1/2})$), $h, h' \in \frac{1}{2}\mathbb Z_{\ge 0} \cap [0, H]$ ($O(H^2)$), $a \in \{0, \dots, h+h'-1\}$ ($O(H)$), $e = h(\alpha) \in \frac{1}{2}\mathbb Z_{\ge 0} \cap [0, E]$ ($O(H)$) give $O(H^{4.5}) = O(n^9)$ blocks. Moreover, in $T_+^{(m, h, h', a)}$, $h(\alpha) - h(\gamma) = b_1 + h = -s - h' + a$ and $h(\gamma) - h(\beta) = b_2 + h' = s - a + h'$, so $h(\alpha) = h(\beta)$ holds automatically and $e_\gamma^* = e^* - b_1 - h^* = e^* + b_2 + h'^*$. Local restriction monotonicity drops $C^{-1}$ on $X_+$. **Verified.**
  - *Wick determinant:* Using $(-1)^i \binom{q + i}{i} = \binom{-q - 1}{i}$, normal ordering forces $S_+ = (\alpha \setminus \gamma) \sqcup K$ and $S_- = (\gamma \setminus \alpha) \sqcup K$ with $K \subseteq \alpha \cap \gamma$, $|K| = (m - |\alpha \triangle \gamma|)/2$, automatic $z$-exponent $h(\alpha) - h(\gamma) - h(I) = b_1$, and determinant $\det[\binom{x_r}{i_k}]$. **Verified.**
  - *Bit-slice reduction:* Two's complement on $[-2^{B-1}, 2^{B-1}-1]$ with scale invariance $F_\triangle(\pm 2^b T) = F_\triangle(T)$ and subadditivity gives $\log_2 F_\triangle(W^{(b^*)}) \ge \log_2 F_\triangle(W) - \log_2 B$. **Verified.**
  - *Minor Fix (line 73):* Line 73 writes $|x_r|, i_k \le H$ and $|\binom{x_r}{i_k}| \le 2^{2H}$. Actually, $q \in \gamma$ can reach $e_\gamma^* \le E + H + s$, so $|x_r| \le E + H + |s| + 1 = O(n^2)$ and $|\binom{-q-1}{i_k}| = \binom{q+i_k}{i_k} \le 2^{E + 2H + |s|} = 2^{O(n^2)}$. Since $m \le \sqrt{2H} = O(n)$, we still get $|U_*| \le 2^{O(n^3)}$, $B = O(n^3)$, and $\log_2 B = O(\log n)$.
- **Section 1.3 (line 80, $\nu(|\widetilde U_*\rangle) = \Theta(H) = \Theta(n^2)$):** Rigorously verified. For fixed $m^* \approx 0.292 n$ and $h^* \approx H = (n/c)^2$, the $m^* - 1$ smallest modes consume $\approx 0.0425 n^2 \approx 0.29 H$, so any mode $i \in S := (0.5 H, 0.71 H]$ ($|S| = \Theta(H)$) can be occupied at most once per state (and each $i \in S$ occurs in $\mathrm{supp}$, along with states having $0^S$). Thus no Pauli stabilizer can have nonzero $X$-component on $S$. Projecting $\mathrm{Stab}(|\widetilde U_*\rangle)$ to the $M - |S|$ qubits outside $S$ yields an isotropic subspace of dimension $\le M - |S|$, and its kernel (pure $Z$-stabilizers supported on $S$) is trivial because the $\mathbb F_2$-span of $\{x^{(i)}_S - x^{(0)}_S : i \in S\}$ is all of $\mathbb F_2^{|S|}$. Hence $\nu(|\widetilde U_*\rangle) \ge |S| = \Omega(H) = \Omega(n^2)$.

---

### 2. Theorem 2.1 (Neveu–Schwarz $K$-Species Collapsed $R = 0$ Crossing)

#### Part (1): Exact Collapsed Crossing Identity — **PASS**
- Re-derived completely from the $K$-species OPE $\langle 0 | \psi^{(a)}(z)\psi^{(b)}(w)|0\rangle = \delta_{a,b}/(z-w)$:
  - $(z - w)^{m_X - 1}(Y_I(z)Y_J(w) - (-1)^{m_X^2} Y_J(w)Y_I(z)) = (-1)^{\binom{m_X}{2}} \delta_{I, J} \sum_s z^{-s-1} w^s \mathrm{Id}$.
  - Extracting $[z^{-s-1} w^s]$ gives intermediate energy $2 e_2(a) = m_X + m_Y + 2(s - a)$ in $T_+$ and $2 \tilde e_2(a) = m_Y - m_X + 2(a - s) \le m_X + m_Y - 2s - 2$ in $T_-$.
  - Since $\alpha, \beta$ have no modes $r \ge 1$, each species has at most one occupied mode $r_a \ge 1$ in the intermediate state, giving $(\alpha \oplus \gamma_{\mathrm{lo}}) + S = I$ coordinatewise.
  - Lexicographic mode ordering $(a', r)$ yields exact Jordan–Wigner sign $(-1)^{\sum_{b < a} I_a (\gamma_b \oplus S_b) + \sum_a S_a \gamma_a}$, completely independent of $\mathbf r = (r_a)_{a \in S}$.
  - Adjoint symmetry $Y_J^\dagger = (-1)^{\binom{m_X}{2}} Y_J$ with real entries gives $V = (-1)^{\binom{m_X}{2}} U$, canceling $(-1)^{\binom{m_X}{2}}$ on the LHS, and composition counting over $\sum_{a \in S} (r_a - 1) = (2e_2(a) - w - 3q)/2$ gives $N(M, w, q) = \binom{(M-w-q)/2 - 1}{q - 1}$ for $q \ge 1$ and $\mathbf 1_{M = w}$ for $q = 0$.
  - Independently re-verified in `verify_line15.py` (0/4,788 mismatches).

#### Part (2): Exact Linear Postselected Clifford+$|T\rangle$ Circuit — **PASS WITH MINOR FIXES**
- **Step 1 ($2K$ $|T\rangle$-states):** Verified algebraically and numerically that $(Z_1 \mathrm{CNOT}_{1\to 2} H_1 \mathrm{CNOT}_{1\to 2}) |T\rangle|T^\dagger\rangle = \sqrt{2}|00\rangle + |01\rangle + i|10\rangle$ (with $|T^\dagger\rangle = \omega^{-1} X |T\rangle$ via pure Clifford). Once $|I| = m_X$ and $|S| = q$ are fixed, $(\sqrt{2})^{K - |I|} i^{|d|} = (\sqrt{2})^{K - m_X} i^{m_X - q}$ is a nonzero constant scalar.
- **Step 2 (Register allocation — Minor Fix):** Line 138 says "compute $I_a = d_a \oplus S_a$ and $\gamma_a = \alpha_a \oplus d_a$ via CNOTs" without specifying in-place vs ancilla registers. To leave zero leftover ancillas, allocate one fresh $K$-qubit register $|0\rangle_\gamma^{\otimes K}$, compute $\gamma_a = \alpha_a \oplus d_a$ into it via CNOTs from $\alpha_a, d_a$, and then overwrite $d_a \mapsto d_a \oplus S_a = I_a$ via $\mathrm{CNOT}(S_a \to d_a)$, giving the exact 4-register state $|I\rangle_A |\alpha\rangle_B |\gamma\rangle_{C_1} |S\rangle_{C_2}$.
- **Step 3 (Jordan–Wigner phase):** Computing $p_b = \gamma_b \oplus S_b$ into fresh $|0\rangle$ ancillas, applying $\mathrm{CZ}(I_a, p_b)$ ($b < a$) and $\mathrm{CZ}(S_a, \gamma_a)$, and uncomputing $p_b$ uses $0$ $|T\rangle$-states and restores the $p_b$ ancillas to $|0\rangle$.
- **Step 4 (CRITICAL AUDIT — Wallace-Tree Adder + 4-$|T\rangle$ `AND` + $|+\rangle$-Postselection): VERIFIED 100% EXACT!**
  1. *Exact `AND` gadget:* For every $(u, v, w) \in \{0, 1\}^3$, let $E(a; u, v) = a - (a \oplus u) - (a \oplus v) + (a \oplus u \oplus v)$. When $uv = 0$, $E(a; u, v) \equiv 0$, so $\sum_{a=0}^1 \omega^0 (-1)^{aw} i^w = 2\delta_{w, 0}$. When $u = v = 1$, $E(0) = -2, E(1) = +2$, so $\sum_{a=0}^1 \omega^{E(a)}(-1)^{aw} i^w = i^w(-i + i(-1)^w) = 2\delta_{w, 1}$. Thus the 4-$|T\rangle$ gadget outputs exact $+2|u, v, u \land v\rangle$ with **zero data-dependent phase**. (The four phases $\omega^a, \omega^{-(a\oplus u)}, \omega^{-(a\oplus v)}, \omega^{a\oplus u\oplus v}$ are injected directly into four $|T\rangle / |T^\dagger\rangle$ ancillas via CNOTs and $|0\rangle$-postselection.)
  2. *Exact AND count:* At bit-weight level $j$, reducing $n_j$ wires via full adders (3 wires $\to$ 1 wire at level $j$ + 1 carry at level $j+1$) and at most one half adder (2 wires $\to$ 1 wire at level $j$ + 1 carry at level $j+1$) leaves **exactly one** wire at level $j$ and produces $n_{j+1} = \lfloor n_j / 2 \rfloor$ carries. By Legendre's formula, the exact total number of AND gates is $\sum_{j \ge 1} \lfloor K / 2^j \rfloor = K - w_2(K) \le K - 1$, and the final remaining wires directly equal the binary digits of $|x|$ with **no final ripple adder** (so total cost is $2K + 16(K - w_2(K)) \le 18K - 16$, strictly better than $18K + O(\log K)$!).
  3. *Preserving input qubits & $|+\rangle$-postselection:* To keep input register $|x\rangle$ intact, each full adder on $(a, b, c)$ computes $u = a \oplus b$ and $v = a \oplus c$ into fresh $|0\rangle$ ancillas, applies the `AND` gadget to produce $w = u \land v$, overwrites $w \mapsto a \oplus w = \mathrm{carry}$ and $u \mapsto u \oplus c = \mathrm{sum}$ via CNOTs, and uncomputes $v \mapsto 0$ via CNOTs. Every intermediate sum/carry ancilla is in a deterministic computational basis state $|g_i(x)\rangle \in \{|0\rangle, |1\rangle\}$ for each input $x$, so projecting all $M$ intermediate ancillas onto $\langle +|^{\otimes M}$ multiplies every $|x\rangle$ by the **strictly constant positive real factor $2^{-M/2}$** with zero interference and zero data-dependent phase.
  4. *Independent quantum statevector verification:* We simulated the entire Wallace-tree circuit (all CNOTs, full 4-$|T\rangle$ `AND` gadgets, $|0\rangle$-uncomputation, $|+\rangle$-postselection of garbage ancillas, and computational-basis postselection of output sum bits) on arbitrary random complex initial states $\sum_x c_x |x\rangle$ for $K = 3, 4, 5, 6, 7$ and every target weight $m \in \{0, \dots, K\}$: **max error $\le 5.72 \times 10^{-17}$** across all $K, m$. We also simulated Steps 1–4 of Theorem 2.1(2) on $K = 3$ and matched $U_{w, q}$ to `0.00e+00`.
- **Step 5 (Three-register `S41805` linear hashing):** Sound. Taking $M_A = K+1$, $M_B = K+1$, $M_C = 2K+1$ independent binary linear hashes of output widths $\ell_A = \lceil \log_2 \binom{K}{m_X} \rceil + 1$, $\ell_B = \lceil \log_2 \binom{K}{m_Y} \rceil + 1$, $\ell_C = \lceil \log_2 (\binom{K}{w}\binom{K}{q}) \rceil + 1$, each register admits single-register isolating decoding maps $\sum_i D_A^{(i)} H_{h_A^{(i)}} = \mathrm{Id}_{\mathrm{span}(\mathcal S_A)}$ (and likewise for $B, C$). Taking the tensor product yields
  $$U_{w, q} = \sum_{i, j, k} (D_A^{(i)} \otimes D_B^{(j)} \otimes D_C^{(k)}) \Big((H_{h_A^{(i)}} \otimes H_{h_B^{(j)}} \otimes H_{h_C^{(k)}}) U_{w, q}\Big)$$
  with $M_A M_B M_C \le (2K+1)^3$ terms, giving $\log_2 F(V_{h_A, h_B, h_C}) \ge \log_2 F(U_{w, q}) - 3 \log_2(2K+1)$ for at least one triple.

#### Part (3): Exact Rational `Fraction` Certificate — **PASS**
- Checked every rational interval routine in `verify_line15.py` (`ln_bounds`, `log2_bounds`, `h2_bounds`, `sqrt_bounds`, and Gibbs duality `s_col_upper_bound`): all remainder bounds and upper/lower sign cases are mathematically rigorous.
- Strict slack verified: $2 u_{\mathrm{ns}} t_{\mathrm{lo}} - s_{m,\mathrm{hi}} = +2.628 \times 10^{-6} > 0$, `gap_K_lo = 0.075587496053`, `cT_ns_lo = 0.004199305336 > 0.0041993`. Peak gap at $\theta = 0.228, \sigma = -0.02964$ independently confirmed as `0.091610 n`.

---

### 3. Theorem 3.1 (Ramond Zero-Mode Collapsed Crossing & Ternary Dicke Reduction)

#### Part (1): Exact Ramond Crossing & Local $Z$-Equivalence — **PASS (with 1 minor notation clarification)**
- Re-derived from scratch:
  - Concrete Hilbert-space realization: $\mathcal H = \mathcal H_0 \otimes \mathcal F_{\mathrm{exc}}$ with $\psi_0^{(a)} \mapsto \psi_0^{(a)} \otimes (-1)^{N_{\mathrm{exc}}}$, $c_{r,a} \mapsto \mathrm{Id} \otimes \tilde c_{r,a}$, $a_{r,a} \mapsto \mathrm{Id} \otimes \tilde a_{r,a}$ satisfies $\{\psi_0^{(a)}, \psi_0^{(b)}\} = 2\delta_{a,b}\mathrm{Id}$, $\{a_{r,a}, c_{s,b}\} = 2\delta_{r,s}\delta_{a,b}\mathrm{Id}$, $\{\psi_0^{(a)}, c_{r,b}\} = \{\psi_0^{(a)}, a_{r,b}\} = 0$, and $(-1)^{N_{\mathrm{exc}}} = +1$ on $\mathcal H_0 \otimes |0\rangle_{\mathrm{exc}}$.
  - OPE: $\tilde\psi^{(a)}(z)\tilde\psi^{(a)}(w) = \frac{z+w}{z-w}\mathrm{Id} + R^{(a)}(z, w)$ with $R^{(a)}(z, w) = -R^{(a)}(w, z)$ regular. Multiplying by $(z - w)^{m-1}$ kills all $I \ne J$ terms and all subleading contractions for $I = J$, leaving $(-1)^{\binom{m}{2}}(z+w)^m z^{-1}\delta(w/z) = (-1)^{\binom{m}{2}} 2^m \sum_{s \in \mathbb Z} z^{m-1-s} w^s \mathrm{Id}$. **Exact.**
  - Extracting $[z^{m-1-t} w^t]$ yields $E_+ = t - a$, $E_- = a - t$, orthonormal excited states $\prod_{b \in S}^{\mathrm{inc}} \frac{c_{r_b, b}}{\sqrt{2}}|0\rangle_{\mathrm{exc}}$ giving factor $2^q \binom{E_\pm - 1}{q - 1}$, inversion signs $(-1)^{\mathrm{invs}(S, I\setminus S) + \binom{q}{2}}$ on $U_{m, q}$ and $(-1)^{\mathrm{invs}(J\setminus S, S)}$ on $V_{m, q}$.
  - Local $Z$-equivalence: using $M^\dagger = (-1)^{\binom{m-q}{2}} M$, $\overline{M} = (-1)^{\#\{j : 2j \in J \setminus S\}} M$, and $\mathrm{invs}(J\setminus S, S) + \mathrm{invs}(S, J\setminus S) + \binom{m-q}{2} + \binom{q}{2} = \binom{m}{2}$ yields $V_{m, q}(J, \beta; \gamma_0, S) = (-1)^{\binom{m}{2}} (-1)^{\#\{j: 2j \in J\} + \#\{j: 2j \in S\}} U_{m, q}(J, \beta; \gamma_0, S)$, hence $P_\triangle(V_{m, q}) = P_\triangle(U_{m, q})$ identically.
  - *Minor notation clarification (line 168):* Explicitly note $N_{\mathrm{R}}(E, 0) = \delta_{E, 0}$ (vanishing for $E > 0$, as implemented in `verify_line15.py` line 421).

#### Part (2): Pure-Clifford Reduction $\mathcal C_{\mathrm{Clifford}}$ — **BUG CAUGHT & REPAIRED**
- **DEFECT #1 (Gate-order sign error on line 191):**
  Line 191 instructs: *"for $a = 2j$, apply $S(u_a)$, $\mathrm{CNOT}(u_a \to B_j)$, and $\mathrm{CZ}(u_a, B_1), \dots, \mathrm{CZ}(u_a, B_j)$."*
  Applying these gates in circuit time order (right-to-left in matrix multiplication) acts on qubit $B_j$ when $u_a = 1$ by:
  $$+i \cdot Z_j X_j = +i \cdot (i Y_j) = \mathbf{-Y_j} \ne +Y_j!$$
  Explicit simulation of Line 15's exact circuit on $N = 1, 2, 3$ (8 test cases) yields **error `2.00e+00`** against $|U_{m, q}\rangle$ (the circuit instead prepares $(-1)^{\#\{j: 2j \in I\} + \#\{j: 2j \in S\}} |U_{m, q}\rangle = (-1)^{\binom{m}{2}} |V_{m, q}\rangle$). This slipped past `verify_line15.py` because Section `[5]` never actually constructed or simulated $\mathcal C_{\mathrm{Clifford}}$.
- **Exact Repair:** For $a = 2j$, either:
  - replace $S(u_a)$ by **$S^\dagger(u_a)$** (giving $(-i) Z_j X_j = +Y_j$), **or**
  - apply $\mathrm{CZ}(u_a, B_j)$ **before** $\mathrm{CNOT}(u_a \to B_j)$ (giving $+i X_j Z_j = +Y_j$).
  With this 1-gate fix, independent simulation on all 8 cases for $N = 1, 2, 3$ confirms **error `0.00e+00`** against $|U_{m, q}\rangle$ (up to the global nonzero scalar $(-1)^{\binom{q}{2}} 2^{N/2}$ when $|\mathrm{EPR}\rangle^{\otimes N}$ is unit-normalized).

#### Part (3): Asymmetric 2-Copy Transport, Quantifier Repair, & Exact Certificate — **BUG CAUGHT & REPAIRED**
- **Verified sound components:**
  - *Asymmetric 4-site placement & $T_-$-kill:* $(X_+, X_-, Y_+, Y_-) = (e_1, -e_1, e_2, -e_2)$ with $e_1 = (\cos\phi, \sin\phi)$, $e_2 = (\cos\phi, -\sin\phi)$ gives $P(E) = (2n_X + 2n_Y)N - O(\log N)$ and $P(T_-)/N \le 2n_X + 2n_Y - 2\varepsilon(\|n_X e_1 - n_Y e_2\|_2 - \rho_-) + O(\varepsilon^2) + o(1)$. Certificate B confirms strict slack $\|n_{X,\mathrm{lo}} e_1 - n_Y e_2\|_2^2 - \rho_{-,\mathrm{hi}}^2 = +3.395 \times 10^{-6} > 0$.
  - *Asymmetric 2-copy transport:* Placing $U_{m, q^*}$ on $\eta\triangle$ and $V_{m, q^*}$ on $-\eta\triangle$ with $P_\triangle(V_{m, q^*}) = P_\triangle(U_{m, q^*})$ and $\|e_1 - \eta A\|_2 = 1 - \eta(e_1 \cdot A) + O(\eta^2)$, $\|e_2 - \eta B\|_2 = 1 - \eta(e_2 \cdot B) + O(\eta^2)$ yields $P_\triangle(U_{m, q^*})/N \ge n_X(e_1 \cdot A) + n_Y(e_2 \cdot B) - C_1 \eta - \frac{C_2 \log N}{\eta N}$.
  - *2-register `S41805` hashing on $(A, C_2)$:* Hashing $A$ to $\ell_A = \lceil \log_2 \binom{2N}{m}\rceil + 1$ and $C_2$ to $\ell_{C_2} = \lceil \log_2 \binom{2N}{q^*}\rceil + 1$ while leaving $B, C_1$ unhashed commutes with $(B, C_1)$, costs $0$ $T$-gates, preserves stabilizer rank monotonicity $\chi(|D^{2N}_{2N-m, m-q^*, q^*}\rangle) \ge \chi(|V_{h_A, h_{C_2}}\rangle)$ (with nonzero postselection scalar $2^{-2N}$), and loses at most $\log_2((2N+1)^2) = O(\log N)$ in $\log_2 F_\triangle$.
  - *Uniform BFG stabilizer cap:* Confirmed $r_A \approx 0.6889 > 0$, $r_B \approx 0.6250 > 0$, $r_C \approx 0.3111 > 0$, and $n_{X,\mathrm{hi}} \le 2 = n_Y + 1$, $\rho_{+,\mathrm{hi}} \le n_{X,\mathrm{lo}} + n_Y$, so $P_{\max}^{\mathrm{stab}}(\triangle) \le (r_A n_X + r_B n_Y + r_C \rho_+)N + O(1)$ holds uniformly for **every** $q^* \in \{0, \dots, t\}$ (including $q^* = 0$).
  - *Exact rational certificate & $-O(\log N)$ error:* Exact evaluation gives `gap_N_lo = 0.088394143890 > 0.08839414` (strict slack $\approx 3.89 \times 10^{-9}$), `dicke3_exp_lo = 0.044197071945 > 0.0441970`, and `cT_ram_lo = 0.004419707195 > 0.0044197`. Because `gap_N_lo` exceeds `0.08839414` strictly, fixing a sufficiently small constant $\eta > 0$ absorbs the $O(\eta)$ term into the slack and rigorously yields $\Delta_{\mathrm{Ramond}} \ge 0.08839414 N - O(\log N)$. Moreover, exact $T$-count for $|D^{2N}_{2N-m, m-q^*, q^*}\rangle$ is $4N + 8(2N - w_2(2N)) \le 20N - 8$ (no $+O(\log N)$ needed).
- **DEFECT #2 (Quantifier mismatch on ternary Dicke states & syntax bug in $\tau_{\mathrm{Dicke}_3}$, lines 21–22, 176, 180, 302, 309):**
  - Line 176 (and Executive Verdict lines 21–22, Section 6 line 302, Attempts line 309) asserts the exponential lower bound specifically for $|D^K_{\lfloor 0.73 K \rfloor, \lfloor 0.1539 K \rfloor, \lfloor 0.1161 K \rfloor}\rangle$ (i.e. $q^* = \lfloor 0.1161 K \rfloor$). Subadditivity over $T_+ = \sum_{q=0}^t \tilde c_q^+ (U_{m, q} \circ_C V_{m, q})$ does **not** identify $q^* = t$; it only guarantees existence of *some* surviving $q^*(N) \in \{0, \dots, t\}$.
  - **Bonus sharpening from our referee audit:** Applying the exact same cut bound on the $+$-cut $(X_+, Y_+) \mid (X_-, Y_-)$ shows that any $q$ with $1 + 2 h_2(q/(2N)) < \|n_X e_1 + n_Y e_2\|_2$ has $P(U_{m, q} \circ_C V_{m, q}) \le (2n_X + 2n_Y - c_0)N$ and **cannot survive**! At Line 15's certified parameters, $\|n_{X,\mathrm{lo}} e_1 + n_Y e_2\|_2 = 1.628265$, forcing $h_2(q^*/K) \ge 0.31413$, i.e.:
    $$0.05668\, K \;\le\; q^*(K) \;\le\; 0.1161\, K!$$
    In particular, binary Dicke ($q^* = 0$) is strictly ruled out — the surviving state is genuinely ternary!
  - **Exact Repair of eq. (176) and line 180:**
    1. Replace eq. (176) by:
       $$\liminf_{K \to \infty} \frac{1}{K} \max_{\lceil 0.0566\, K \rceil \le q \le \lfloor 0.1161\, K \rfloor} \log_2 \chi\!\Big(|D^K_{K - \lfloor 0.27 K \rfloor,\; \lfloor 0.27 K \rfloor - q,\; q}\rangle\Big) \;\ge\; 0.0441970,$$
       noting that even $K = 2N$ comes directly from Theorem 3.1 and odd $K = 2N + 1$ follows immediately from Pauli-$Z$ postselection $\langle 00|_{2N+1} |D^{2N+1}_{n_0+1, n_1, n_2}\rangle = |D^{2N}_{n_0, n_1, n_2}\rangle$.
    2. Fix the free-variable scope error on line 180 ($\sup_{0 \le q \le 0.1161 K} \limsup_{K \to \infty}$) to:
       $$\tau_{\mathrm{Dicke}_3} := \limsup_{N \to \infty} \max_{\lceil 0.0566 \cdot 2N \rceil \le q \le \lfloor 0.1161 \cdot 2N \rfloor} \frac{T_{\mathrm{post}}\big(|D^{2N}_{2N - \lfloor 0.54 N \rfloor,\; \lfloor 0.54 N \rfloor - q,\; q}\rangle\big)}{2N}.$$
    3. Fix the minor arithmetic typo on line 302: the $(A, C_2)$-hashed ternary Dicke state at $(0.73 K, 0.1539 K, 0.1161 K)$ occupies $(h_2(0.27) + h_2(0.1161)) K \approx 1.3595 K$ qubits total, so its stabilizer nullity is $\le 1.3595 K$ (not `1.428 K`!).
  - **Critical Guidance for Wave 3 (`Lines 21–23`):** Any sub-$3.301 K$ preparation of ternary Dicke states (or their $(A, C_2)$-hashed images) targeting `S41810` via Theorem 3.1 MUST achieve rate $< 3.3014$ **uniformly for all $q \in [0.05668 K, 0.1161 K]$** (not just at $q = 0.1161 K$).

---

### 4. Theorem 4.1 (Zero-Stabilizer Nullity Ceiling & 3-Register 4-$T$-Adder Impossibility)

#### Part (2): 3-Register 4-$T$-Adder Impossibility — **PASS (100% Airtight)**
- With $R = \frac{4t^2}{1+t^2}$, $\Delta_{\mathrm{Weber}}(R) = \frac{4t^2(1-t)}{(1+t^2)(1+3t)}$ and $16 - 4R = \frac{16}{1+t^2}$, the $(1+t^2)$ factor cancels identically, leaving $\frac{t^2(1-t)}{4(1+3t)}$, uniquely maximized at $t = 1/\sqrt{3}$ ($R = 1$) with value $\frac{2\sqrt{3}-3}{36} \approx 0.01289171 < c_{\mathrm{S41809}}$ (exact rational squaring $12 < (3 + 36 c_{\mathrm{S41809}})^2$ verified).

#### Part (1): Universal Zero-Stabilizer Ceiling — **PASS WITH REPAIRS (Citation Gap Closed Analytically!)**
- **Citation Gap Found (line 219):** Line 15 invokes Line 08 Theorem 2.2(3) for **arbitrary** $(n_A, n_B, n_C)$ and **arbitrary** triangles $\triangle \subset \mathbb R^d$. However, Line 08 Theorem 2.2 only proved the bound for **balanced widths $(k, k, (2-R)k)$ on isosceles triangles**, and merely checked general $(n_A, n_B, n_C, \triangle)$ numerically (Line 08, line 254).
- **Complete 5-Line Analytical Proof (Descartes' Inner Soddy Circle — Closing the Gap Forever):**
  Let $\triangle = (A, B, C) \subset \mathbb R^2$ be any nondegenerate triangle with Gromov products $r_A, r_B, r_C > 0$ and semiperimeter $W_3 = r_A + r_B + r_C$, and let $n_A, n_B, n_C \ge 0$ with $n_{\mathrm{tot}} = n_A + n_B + n_C$.
  1. If $(n_A, n_B, n_C)$ violates the triangle inequality, say $n_A \ge n_B + n_C$, then taking $y = A$ in the `S41801` wire-star upper bound $P_\triangle(\Psi) \le \min_{y \in \mathbb R^2}(n_A\|y-A\|_2 + n_B\|y-B\|_2 + n_C\|y-C\|_2)$ gives $P_\triangle(\Psi) \le n_B d_{AB} + n_C d_{AC} = P_{\max}^{\mathrm{stab}}(\triangle; n_A, n_B, n_C)$, so the gap is $\le 0$.
  2. Otherwise, $(n_A, n_B, n_C)$ satisfies all three triangle inequalities and $P_{\max}^{\mathrm{stab}}(\triangle; n_A, n_B, n_C) = r_A n_A + r_B n_B + r_C n_C$. The three circles centered at $A, B, C$ of radii $r_A, r_B, r_C$ are pairwise externally tangent (since $\|A - B\|_2 = r_A + r_B$, etc.). By **Descartes' Circle Theorem**, there exists a unique inner Soddy circle of radius $\rho > 0$ externally tangent to all three, whose center $y_{\mathrm{S}} \in \mathbb R^2$ satisfies $\|y_{\mathrm{S}} - X\|_2 = r_X + \rho$ ($X \in \{A, B, C\}$) with exact curvature
     $$\frac{1}{\rho} = \frac{1}{r_A} + \frac{1}{r_B} + \frac{1}{r_C} + 2\sqrt{\frac{1}{r_A r_B} + \frac{1}{r_B r_C} + \frac{1}{r_C r_A}}.$$
  3. Plugging $y = y_{\mathrm{S}}$ into the `S41801` wire-star upper bound yields
     $$\log_2 F_\triangle(\Psi) - \frac{P_{\max}^{\mathrm{stab}}(\triangle; n_A, n_B, n_C)}{W_3} \le \frac{\sum_{X \in \{A,B,C\}} n_X (r_X + \rho) - \sum_X n_X r_X}{W_3} = \frac{\rho}{W_3}\, n_{\mathrm{tot}}.$$
  4. By Cauchy–Schwarz and AM–GM:
     $$\frac{W_3}{\rho} = (r_A + r_B + r_C)\!\left(\frac{1}{r_A} + \frac{1}{r_B} + \frac{1}{r_C}\right) + 2\sqrt{\frac{(r_A + r_B + r_C)^3}{r_A r_B r_C}} \ge 9 + 2\sqrt{27} = 9 + 6\sqrt{3},$$
     whence $\frac{\rho}{W_3} \le \frac{1}{9 + 6\sqrt{3}} = \frac{2\sqrt{3} - 3}{9}$, with equality iff $r_A = r_B = r_C$ (equilateral triangle)! $\blacksquare$
  *(Note: this uses only `S41801` wire contraction, not even CAT(0)! Verified numerically across 10,000 random triangles to `1.9e-13`.)*
- **Stabilizer nullity monotonicity ($T_{\mathrm{post}}(|\Psi\rangle) \ge \nu(|\Psi\rangle)$):** Fully verified across all 3 Pauli-postselection cases on a nonzero state $|\phi\rangle$ of $m$ qubits with stabilizer group $S$ ($\dim S = d$): (i) $Z_m \in S \implies \dim S' \ge d - 1, \Delta\nu \le 0$; (ii) $Z_m \notin S$ commuting with $S \implies \dim S' \ge d, \Delta\nu \le -1$; (iii) $Z_m$ anticommuting with some $g_0 \in S \implies$ index-2 centralizer $S_0$ injects into $S'$, $\dim S' \ge d - 1, \Delta\nu \le 0$.
- **Minor Precision Fixes in Statement:**
  1. Explicitly define $c_T(\Psi) := \sup_{\triangle \subset \mathbb R^d} \frac{\log_2 F_\triangle(|\Psi\rangle) - P_{\max}^{\mathrm{stab}}(\triangle; n_A, n_B, n_C)/W_3(\triangle)}{T_{\mathrm{post}}(|\Psi\rangle)}$ and state $\nu(|\Psi\rangle) \ge 1$.
  2. On line 214, distinguish the unhashed Ramond state $|U_{m, q}\rangle$ (on $6N$ qubits, $\dim\mathrm{Stab} \ge 2N$) from the hashed tripartite witness $|V_{h_A, h_{C_2}}\rangle$ (on $\ell_A + 2N + \ell_{C_2} \approx 4.719 N$ qubits): postselecting $A, C_2$ onto $|+\rangle$ destroys EPR stabilizers whose $(A, C_2)$ $Z$-masks lie outside $\mathrm{row}(h_A) \times \mathrm{row}(h_{C_2})$, leaving $\dim\mathrm{Stab}(|V_{h_A, h_{C_2}}\rangle) = n_{\mathrm{tot}} - \nu(|V_{h_A, h_{C_2}}\rangle) \ge \ell_A + \ell_{C_2} - 2N \approx 0.719 N$ (and $\ge 0.311 N$ across the entire surviving band $q^* \ge 0.05668 K$) — still $\Omega(n_{\mathrm{tot}})$, but not $2N$.

---

### 5. Section 4.2 (Small Dicke States & $\mathbb Q(\zeta_8)$ Lagrange-Interpolation Barrier)

- **Section 4.2(1) — FAIL (Three Concrete Errors in a Non-Critical Side Remark):**
  1. **$|D^3_1\rangle$ in 2 $|T\rangle$-states (line 230): FALSE.** $|D^3_1\rangle = |100\rangle + |010\rangle + |001\rangle$ is Clifford-equivalent to $|00\rangle + |01\rangle + |10\rangle$, NOT to $|\phi_0\rangle = \sqrt{2}|00\rangle + |01\rangle + i|10\rangle$ (Pauli 4th-moment invariant $\sum_{P \in \mathcal P_2} \langle P \rangle^4 = 20/9$ vs $9/4$!). Exhaustive enumeration of **all $36{,}720$ 4-qubit stabilizer states** contracted with $|T\rangle^{\otimes 2}$ confirms that the ONLY 4 states of the form $(1, 1, w, 0)$ preparable from 2 $|T\rangle$-states have $w \in \{\pm\sqrt{2}, \pm i\sqrt{2}\}$; thus $T_{\mathrm{post}}(|D^3_1\rangle) \ge 3$ unconditionally!
  2. **Missing second $\mathrm{CNOT}$ (line 229):** Applying $\mathrm{CNOT}(k \to x_1, \dots, x_K)$ before $T^{\otimes K}$ and immediately postselecting $|k\rangle$ onto $|+\rangle$ yields $\sum_x \omega^{|x|}|x\rangle + \sum_x \omega^{|\bar x|}|\bar x\rangle = 2 \sum_x \omega^{|x|}|x\rangle$ (zero cancellation!). A **second** $\mathrm{CNOT}(k \to x_1, \dots, x_K)$ must be applied *after* $T^{\otimes K}$ to map $|\bar x\rangle \mapsto |x\rangle$ and obtain $\omega^{|x|} + \omega^{K - |x|}$.
  3. **$|D^5_2\rangle$ cost undercounted (line 232):** For odd $K = 5$, turning $\omega^{5 - |x|}$ into $\omega^{4 - |x|}$ requires a phase $\omega^{-1}$ on the $|k=1\rangle$ branch — i.e., a $T^\dagger$ gate on $|k\rangle$, which is a **6th $|T\rangle$-state** (not 5!). With the second CNOT included, $|D^4_2\rangle$ ($4T$), $|D^6_3\rangle$ ($6T$), and $|D^5_2\rangle = \langle 1|_6 |D^6_3\rangle$ ($6T$) are exact.
- **Section 4.2(2) — PASS:** Independently verified $M_1(1) = 17$, $M_1(2) = 65$ (finite ratios in $\mathbb Q(\zeta_8)$), and at $t = 2$: exactly $48$ distinct $(1, z, w, 0)$ pairs and $4$ distinct $(1, 1, w, 0)$ values. (Minor editorial note: line 29 refers to "Theorem 4.2", while Section 4.2 leaves it unnumbered.)

---

### 6. Theorem 5.1 (Universal Zero-Gap Barrier for `Tag(h, w)` & Finite Group-Action Tensors)

- **DEFECT #1 (False Stabilizer-Cap Equality When $|G| > D^2$, line 270):**
  Line 270 writes:
  $$F_\triangle(T_{G, \pi}) \le D^{\frac{r_A + r_B}{W_3}} |G|^{\frac{r_C}{W_3}} = 2^{P_{\max}^{\mathrm{stab}}(\triangle;\, \log_2 D,\, \log_2 D,\, \log_2 |G|)/W_3}.$$
  Whenever $|G| > D^2$, the qubit-width triple $(\log_2 D, \log_2 D, \log_2 |G|)$ violates the triangle inequality ($\log_2 |G| > 2\log_2 D$), so the excess $\log_2 |G| - 2\log_2 D$ qubits on $C$ are forced to be local in BFG normal form, and the **true** stabilizer cap is
  $$2^{P_{\max}^{\mathrm{stab}}(\triangle;\, \log_2 D,\, \log_2 D,\, \log_2 |G|)/W_3} = D^{\frac{r_A + r_B + 2r_C}{W_3}} = D^{\theta_{AB}} (D^2)^{\theta_C} \;<\; D^{\theta_{AB}} |G|^{\theta_C}.$$
  Crucially, this regime **actually occurs for OpenAI's `Tag(h, w)` itself** for every fixed $w$ and sufficiently large $h$ (e.g., `Tag(4, 1)` has $N = 16$, $|G| = 16! \approx 2^{44.25} > 2^{32} = D^2$!). Hence the stated bound $D^{\theta_{AB}} |G|^{\theta_C}$ did **not** actually prove zero stabilizer gap for `Tag(h, 1)` at $h \ge 4$!
- **Exact 1-Line Repair:** Restrict the Hölder sum on line 278 to irreps with $m_\rho > 0$ (as already in line 274). Whenever $m_\rho \ge 1$, $d_\rho \le d_\rho m_\rho$, so
  $$\sum_{\rho : m_\rho > 0} d_\rho^2 \;\le\; \min\!\left(|G|,\; \sum_{\rho : m_\rho > 0} (d_\rho m_\rho)^2\right) \;\le\; \min\!\left(|G|,\; \left(\sum_\rho d_\rho m_\rho\right)^2\right) = \min(|G|, D^2).$$
  Applying Hölder's inequality over $\{\rho : m_\rho > 0\}$ immediately gives
  $$F_\triangle(T_{G, \pi}) \;\le\; D^{\theta_{AB}} \big(\min(|G|, D^2)\big)^{\theta_C} \;=\; 2^{P_{\max}^{\mathrm{stab}}(\triangle;\, \log_2 D,\, \log_2 D,\, \log_2 |G|)/W_3}$$
  **unconditionally** for every finite group $G$, every representation $\pi$, and every `Tag(h, w)`.
- **DEFECT #2 (Missing Conjugate in $U_{\mathrm{FT}}$ & Non-Unitary $\pi$, line 273):**
  1. For general (non-unitary) $\pi : G \to \mathrm{GL}(D, \mathbb C)$, Maschke's theorem gives $S \in \mathrm{GL}(D, \mathbb C)$ conjugating $\pi(g)$ into $\bigoplus_\rho (\rho(g) \otimes I_{m_\rho})$ with unitary irreps $\rho$; the matching local linear map on $A \otimes B$ is $S \otimes (S^{-1})^T$.
  2. To apply Schur orthogonality $\sum_{g \in G} \rho(g)_{ij} \overline{\rho'(g)_{i'j'}} = \frac{|G|}{d_\rho}\delta_{\rho,\rho'}\delta_{i,i'}\delta_{j,j'}$ without dualizing $\rho \leftrightarrow \bar\rho$, the unitary Fourier transform on $C$ must use the **complex conjugate**:
     $$|g\rangle_C \;\mapsto\; \sum_{\rho' \in \widehat G} \sqrt{\frac{d_{\rho'}}{|G|}} \sum_{i', j'=1}^{d_{\rho'}} \overline{\rho'(g)_{i', j'}} \, |\rho', i', j'\rangle_C,$$
     followed by the block-diagonal invertible rescaling $|\rho, i, j\rangle_C \mapsto \sqrt{\frac{d_\rho}{|G|}} |\rho, i, j\rangle_C$.

---

### 7. Audit of `verify_line15.py`

We ran `verify_line15.py` via `uv run --with numpy python -u scripts/run_capped.py --gib 1 --floor 10` (exit 0, peak RSS 0.04 GiB) and audited every line of code:
- **Sound:** Exact rational arithmetic (`ln_bounds`, `log2_bounds`, `h2_bounds`, `sqrt_bounds`, `s_col_upper_bound`), Section `[1]` (Weber ceilings & integer squaring), Section `[2]` (octonion identity), Section `[4]` (Neveu–Schwarz collapsed identity), and Section `[6]` (Certificates A & B).
- **Three Script Fixes Needed:**
  1. **Section `[5]` (`verify_ramond_collapsed`):** Currently prints `"Verifying ... & Clifford Reduction..."` without constructing or simulating $\mathcal C_{\mathrm{Clifford}}$. Add an explicit statevector test of the repaired $\mathcal C_{\mathrm{Clifford}}$ (with $S^\dagger(u_a)$ for $a = 2j$) on $N = 1, 2, 3$.
  2. **Section `[3]` (`verify_gadgets_and_small_dicke`):** Remove the false print claim `|D^3_1> (2T)` (which was never tested and is mathematically impossible), update `|D^5_2>` to `(6T)`, and simulate the full CNOT-sandwich circuit (with second CNOT) rather than only checking the algebraic phase sum.
  3. **Section `[7]` (`verify_tag_zero_gap`):** Add a test case in the $|G| > D^2$ regime (e.g., $S_4$ with $q = 1$, or `Tag(4, 1)` dimensions) checking the repaired bound $D^{\theta_{AB}} \min(|G|, D^2)^{\theta_C}$.

---

## Single Sharpest Next Mathematical Move for Wave 3 (`Lines 21–23`)

With Theorem 3.1's Clifford reduction fixed and its surviving slice pinned down to the **strictly ternary band $0.05668 K \le q^* \le 0.1161 K$**, the cleanest attack to smash `S41809` (`0.0133874`) and `0.018828` is:
- **Target:** Construct a postselected Clifford+$|T\rangle$ circuit (or $\mathrm{poly}(K)$-term decomposition) preparing either $|D^K_{K - \lfloor 0.27 K \rfloor, \lfloor 0.27 K \rfloor - q, q}\rangle$ or its $(A, C_2)$-hashed image **uniformly for all $q \in [0.05668 K, 0.1161 K]$** at rate **$< 3.3014$ $|T\rangle$-states per site $K$** (currently $10K$; nullity floor $2K$ before hashing and $\le 1.3595 K$ after hashing!).
- Even more directly: because the Ramond bound only requires preparing the **hashed** state $(H_{h_A} \otimes H_{h_{C_2}}) |D^K_{K-m, m-q, q}\rangle$ (on $\approx 1.3595 K$ qubits, bypassing the $2K$ unhashed nullity floor!), testing whether a **block-structured / concatenated small-block ternary Dicke encoding** or **approximate/postselected threshold-code synthesis** can push $\tau_{\mathrm{Dicke}_3}$ below $3.30$ directly on the hashed space is the highest-leverage move available.
