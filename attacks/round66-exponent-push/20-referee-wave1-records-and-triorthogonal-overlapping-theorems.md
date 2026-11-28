# Round 66 — Wave 2, Line 20: Independent Referee Audit of Wave 1 Positive Theorems & Certificates (Lines 02, 03, 07, 10)

**Date:** 2026-11-27  
**Role:** Independent `math-referee`  
**Scope:** Line-by-line adversarial mathematical & computational audit of all Wave 1 positive theorems, barriers, and exact rational certificates underpinning Wave 2 (`Lines 11–14`):
1. **Line 02** (`02-structured-weights-and-non-uniform-subsets-in-S41807.md` & `verify-line02-certificates.py`): Theorems 1–6 and Certificates A, B, C.
2. **Line 03** (`03-overlapping-controls-and-signed-T-codes-smashing-tau-to-2.md` & `verify_line03.py`): Theorems 1–5, infinite $W_2$-fan families, and `Quadric33` exact-rational certificate.
3. **Line 10** (`10-non-partial-swap-stabilizer-tensors-and-multi-copy-contractions.md`): Proposition 5.3 (Complex-Conjugate Two-Copy Transport).
4. **Line 07** (`07-non-swap-low-price-4leg-and-multiparty-operators.md`): Theorems 2.1–2.4 (and Lemma 2.3 / Corollary 2.2a).

---

## Executive Headline Verdict

**ALL FOUR WAVE 1 POSITIVE BREAKTHROUGHS STAND — WAVE 2 (`Lines 11–14`) IS BUILDING ON SOLID GROUND, WITH FOUR SPECIFIC BUGS/GAPS CAUGHT AND REPAIRED BELOW.**

- **Line 02 Theorem 4 (Triorthogonal Generalization, $T_0 = 2K_0 + L$, ZERO extra $T$-states):** **STANDS 100%** (PASS WITH MINOR FIXES). Re-derived every gate, sign, and phase in Eq. (3) from scratch; $C_0 * C_0 \subseteq C_0^\perp$ (even weight only, no mod-4 or mod-8 divisibility) really cancels $\prod_t \omega^{|z^{(t)}|}$ identically by single-qubit $S^{-\alpha_a}$ and two-qubit $CZ^{\beta_{ab}}$ on decoded block controls $c^{(t)}$ with zero cross-block terms and zero extra $|T\rangle$ states.
- **Line 02 Certificates A & B (`0.0133879349` and `0.0133879736`):** **100% IRONCLAD PASS.** Independently re-ran `verify-line02-certificates.py --recompute-cpp` (all $2^{29}$ words of `RM(2,7)` matched all 106 histogram entries identically), independently verified the 3-flat incidence profile across all $188,976$ 3-flats of $\mathbb F_2^7$, verified every `Fraction` inequality directly against `S41807`, and confirmed Certificate B (`58732016/4386923511 = 0.013387973566...`) strictly beats BOTH `S41809` (`0.013387405734...`) AND `RM(2,7)`'s exact unrounded uniform-average maximum (`0.013387947209...`).
- **Line 03 Theorems 1–2, 4–5 (Sign-Invariance, $T_0 \ge 2k + 2r_{\mathrm{eff}}$, `0.016342` ceiling, & Pair-Repeated Overlapping Buckets at $\tau_{\mathrm{inc}} = 2.000$):** **CORE STATEMENTS STAND 100%** (PASS WITH MINOR FIXES — **ONE REAL PROOF BUG IN THM 5 FOR $b_a \ge 2$ CAUGHT & FIXED**, AND **ONE FALSE SUB-CLAIM IN THM 3 REFUTED BY COUNTEREXAMPLE**).
  - **Bug #1 (Line 03 Thm 5 proof, line 174):** The literal shift $\sum_{q=1}^{b_a}(x_{a,q} + y_{a,q})$ works only for $b_a = 1$ (the only case tested in `verify_line03.py`) and **FAILS** (breaks (C4)) for $b_a \ge 2$! **Repaired in 1 line** using the raw all-ones bucket sum $s_a = \sum_{r=1}^{2b_a} v_{a,r}$ plus explicit simultaneous $\hat y^{(i)}_\ell$ shift, and verified directly mod-8 (unsigned & signed) for $b_a = 2, b'_i = 2$, mixed $b_a \in \{0,1,2\}$, and pure overlap $b_a = 0, b'_i = 2$.
  - **Bug #2 (Line 03 Thm 3 sub-claim, lines 130 & 134 — FAIL on sub-claim):** The claim that *"for any irreducible code $Z_1$, $\dim(Z_1^{\star 2}) \ge 2\dim(Z_1) - 1$"* (used to claim `c <= 0.015412` as PROVED for all irreducible $Z$-checked codes) is **FALSE**! Explicit counterexample: Hamming $[15, 11, 3]$ on even blocks $l_i = 4$ gives an indecomposable, self-triorthogonal, $d = 12$ code $Z_1$ with $\dim(Z_1) = 11$ and $\dim(Z_1^{\star 2}) = 15 < 21$ ($\gamma = 15/11 = 1.3636 < 2$). Mirandola–Zémor's Kneser bound requires $\dim(\mathrm{Stab}(Z_1^{\star 2})) = 1$ (indecomposability of $Z_1^{\star 2}$, not $Z_1$). Meanwhile, the unconditional `0.016342` ($\tau \ge 2+2R$) and `0.018828` ($\tau = 2$) ceilings are **100% PROVED**.
- **Bug #3 (Line 02 Thm 2 application to `S41802`, line 87):** Line 02 asserts `S41802`'s triangle inequality requires the $\ell_1$ error sum $E_1(c) = \sum_{x \ne 0}|c(x)|2^{-\lambda d_b(x)} < 1$. Because spectral points $F_S$ are **scalar-invariant** ($F_S(\alpha T) = F_S(T)$ for $\alpha \ne 0$), `S41802` actually uses the **$\ell_0$ sum** $E_0(c) = \sum_{x \ne 0: c(x) \ne 0} 2^{-\lambda d_b(x)}$. For non-PSD/complex $\widehat c$, $|c(x)|$ can exceed $1$ so $E_0(c) < E_1(c)$ (explicit $N=4$ counterexample exhibited). **Completely salvaged in 3 lines:** replacing the $c_z(0) = 1$ triangle inequality inside Line 02's coupling proof by the classical uncertainty principle $|\mathrm{supp}(c_z)| \cdot |\mathrm{supp}(\tilde c_z)| \ge 2^t$ proves the **strictly stronger $\ell_0$ bound** $1 + E_0(c) \ge S^{-1}\prod_i(1 + 2^{-\lambda b_i})$, fully rescuing both non-PSD `S41802` and Theorem 3(3)!
- **Bug #4 (Line 02 Thm 6(3), line 198 — minor numerical slip):** The claimed Primal Transitive Jensen ceiling `<= 0.01346340` on `RM(2,7)` is **violated by $3.2 \times 10^{-8}$**: the true continuous maximum is **`0.013463432013`** at $K \approx 211.7899, u \approx 0.583619$ (and `0.013463427302` at integer $K = 212$). The headline `< 0.013464` still holds.
- **Line 10 Proposition 5.3 (Complex-Conjugate Two-Copy Transport):** **PASS WITH MINOR FIXES.** Genuinely clean proof that avoids assuming $F_S(U^*) = F_S(U)$ by averaging $P(U)$ and $P(U^*)$ and using $|T\rangle^* = S^\dagger |T\rangle$ (exact with zero phase difference).
- **Line 07 Theorems 2.1–2.4 & Lemma 2.3 (4-Party & $(q+1)$-Party Stabilizer Price Caps):** **PASS / PASS WITH MINOR FIXES.** All algebraic proofs, symplectic extraction, derivatives, and boundary domains are 100% verified (plus an analytical tightening showing $\gamma_{\mathrm{EPR+DBFG}}(w) > 0$ on the exact interval $(0, \sqrt{2/3}) \approx (0, 0.8165)$, and fixing a $4 \times 10^{-4}$ typo in the Section 2.4 table at $w = 0.20$).

---

## Master Verdict Table

| Line | Claim / Artifact | Verdict | Key Audit Finding |
|---|---|---|---|
| **Line 02** | **Theorem 1 & Cor 1.1** (`S41803` exact optimality) | **PASS** | 100% airtight Poisson–MacWilliams & Schur-convexity proof. (Tiny wording note: Cor 1.1 unique up to permutation.) |
| **Line 02** | **Theorem 2** (Non-linear/complex Fourier barrier) | **PASS WITH MINOR FIXES** | Eq. (2.1) ($\ell_1$) is proved cleanly, but `S41802` needs the $\ell_0$ sum $E_0(c)$ (scalar invariance of $F_S$). For non-PSD $A$, $E_0 < E_1$ is possible. **3-line fix proved** via $|\mathrm{supp}(c_z)| \cdot |\mathrm{supp}(\tilde c_z)| \ge 2^t$ giving the stronger $\ell_0$ bound. |
| **Line 02** | **Theorem 3** (Quasiconvexity & `0.01414467` int ceiling) | **PASS WITH MINOR FIXES** | Strict quasiconvexity, no block mixing, and `0.0141446697` pure-$b=3$ ceiling all verified (needs Thm 2 $\ell_0$ fix + stripping $b_i=0$ coords before $r_{\mathrm{eff}}$). |
| **Line 02** | **Theorem 4** (Triorthogonal `S41804`–`S41807`, $T_0=2K+L$) | **PASS WITH MINOR FIXES** | **CORE THEOREM 100% PROVED!** Zero extra $T$-states, zero cross-block terms. Minor edge-case fix for $b_i=0$ in standalone statement; remark typo: `[28,6]` omits $\mathbf 1$ and has $d^\perp = 3$ (not $4$); `[28,7]` has $d^\perp=4$. |
| **Line 02** | **Theorem 5** ($b_i=0$ padding & 4-$T$ `AND` barrier) | **PASS WITH MINOR FIXES** | 4-$T$ `AND` mod-8 identity & $S^\dagger H S^\dagger$ exact to phase $+1$. Minor fixes: handle affine $L_k$ in Part 2 ($\deg(\Phi|_{C'}) \le 2 \implies C'$ triorthogonal); cite Meshulam (1989) for $\mathbb F_2$ alternating matrix rank bound. |
| **Line 02** | **Theorem 6** (Transitive Jensen ceilings on `RM(2,7)`) | **PASS WITH MINOR FIXES** | Parts 1–2 airtight. Part 3 numerical slip: true max is `0.0134634320` ($> 0.01346340$, still $< 0.013464$). |
| **Line 02** | **Certificates A & B + `verify-line02-certificates.py`** | **PASS** | **100% IRONCLAD.** Independent C++ $2^{29}$ run, 3-flat profile ($188,976$ flats), moments $0..7$, and all `Fraction` bounds independently verified. Cert B (`0.0133879736`) beats unrounded uniform max (`0.0133879472`). |
| **Line 03** | **Theorem 1** (Sign-invariance & $Z^{\star 2} \subseteq (Z+V)^\perp$) | **PASS** | 100% airtight multilinear mod-8 proof; handles free ancillas and affine shifts cleanly. |
| **Line 03** | **Theorem 2** (Ancilla-immune $T_0 \ge 2k + 2r_{\mathrm{eff}}$) | **PASS** | 100% airtight automatic disjointness $Z \cap V = \{0\}$ and $\dim(Z_1^{\star 2})$ bound. |
| **Line 03** | **Theorem 3** (MacWilliams `0.018828` & `0.016342` ceilings) | **PASS** | Unconditional $\tau = 2$ (`0.018828`) and $\tau \ge 2 + 2R$ (`0.016342`) ceilings are 100% proved. |
| **Line 03** | **Theorem 3 sub-claim** ("Irreducible $Z_1 \implies \gamma \ge 2 \implies 0.015412$") | **FAIL (sub-claim)** | **Counterexample:** Hamming $[15,11,3]$ on even blocks $l=4$ is indecomposable, self-triorthogonal, $d=12$, yet $\dim(Z_1^{\star 2}) = 15 < 21$ ($\gamma = 1.3636 < 2$). Needs $\dim(\mathrm{Stab}(Z_1^{\star 2})) = 1$ (not just irreducible $Z_1$) and large $r$. |
| **Line 03** | **Theorem 4** (Systematic-form classification) | **PASS WITH MINOR FIXES** | All 3 parts 100% proved. Dimension typo on line 145: $\mathrm{rowspan}(W^T\ I_s)$ should be $\mathrm{rowspan}(W\ I_s)$. |
| **Line 03** | **Theorem 5** (Pair-repeated overlapping buckets, $\tau_{\mathrm{inc}}=2.000$) | **PASS WITH MINOR FIXES** | **STATEMENT 100% TRUE!** Proof bug in line 174 for $b_a \ge 2$ (`sum(x+y)` breaks (C4) — verified!). **1-line fix** (`s_a = sum v_{a,r}` + simultaneous $\hat y^{(i)}_\ell$) verified mod-8 on $b_a=2, b'_i=2$, mixed, & pure overlap $b_a=0$. Infinite $W_2$-fans 100% verified. |
| **Line 03** | **`verify_line03.py` & `Quadric33` exact certificate** | **PASS** | Exit 0; `20166300/1659866147 = 0.0121494` strictly beats all non-overlapping `S28` choices (unrounded `0.0121545` even beats `S28`'s Transitive Jensen ceiling `0.0121503`). Minor comment typo on line 467 of script. |
| **Line 10** | **Proposition 5.3** (Complex-conjugate two-copy transport) | **PASS WITH MINOR FIXES** | 100% sound; avoids $F_S(U^*) = F_S(U)$ by averaging; $|T\rangle^* = S^\dagger|T\rangle$ exact. Add omitted $K \ge 1, 0<u,w<1, \eta>0$ to statement. |
| **Line 07** | **Theorem 2.1** (Convex-quadrilateral equal-width no-go) | **PASS** | 100% airtight (even in degenerate/collinear convex order). |
| **Line 07** | **Theorem 2.2 & Cor 2.2a** (Double-BFG cap) | **PASS WITH MINOR FIXES** | 100% airtight ($|M| = S_{ij}(s)$ exact; $e_{ij}=0$ works). Trivial typo line 216: $U_{ab} \to U_{ab}^\dagger$. |
| **Line 07** | **Lemma 2.3** (Simultaneous radial EPR extraction) | **PASS** | 100% airtight symplectic proof; verified on 129 random local-free 4-party stabilizer states. |
| **Line 07** | **Theorem 2.4** (Planar kite, $(q+1)$-pyramid, 3D DBFG caps) | **PASS WITH MINOR FIXES** | All 3 caps 100% proved. Tightened exact positivity range of $\gamma_{\mathrm{EPR+DBFG}}$ to $(0, \sqrt{2/3})$. Fixed $4\times 10^{-4}$ table typo at $w=0.20$ (`0.67379` not `0.67339`). |

---

## Section 1: Detailed Audit of Line 02 (`02-structured-weights-and-non-uniform-subsets-in-S41807.md` & `verify-line02-certificates.py`)

### 1.1 Theorem 1 & Corollary 1.1 — **PASS**
Re-derived from scratch:
- For $f(z) = \prod_{i=1}^N q_i^{z_i}$ with $q_i = 2^{-\lambda b_i} \in (0, 1]$, the Walsh–Hadamard transform is $\widehat f(y) = \prod_{i=1}^N (1 + (-1)^{y_i} q_i) = (\prod_i (1+q_i)) \prod_{i: y_i=1} \alpha_i \ge 0$ (including $b_i = 0 \implies q_i = 1, \alpha_i = 0$).
- Exact character orthogonality gives $\sum_{h \in H} f(h) = \frac{|H|}{2^N} \sum_{y \in H^\perp} \widehat f(y)$.
- For $H \le C := C_1 \times \dots \times C_m$, $C^\perp \subseteq H^\perp$ and $\widehat f \ge 0$ immediately yield (1.3)–(1.5). Edge cases $H = \{0\}$, $H = \mathbb F_2^N$, $b_i = 0$ all hold verbatim.
- Corollary 1.1: $\varphi''(b) = \frac{(\lambda \ln 2)^2 2^{-\lambda b}}{(1 + 2^{-\lambda b})^2} > 0$, so $\sum_i \varphi(b_i)$ is strictly Schur-convex. **Tiny wording note:** in Corollary 1.1 (line 77), "uniquely maximized" should say "uniquely maximized up to permutation of coordinates" (the multiset of values in $\{\lfloor K/L \rfloor, \lceil K/L \rceil\}$ is unique).

### 1.2 Theorem 2 (Non-Linear / Complex Fourier Uncertainty Barrier) — **PASS WITH MINOR FIXES**
1. **The stated inequality (2.1) and its 5-line proof are 100% valid.** Checked all edge cases: $q_i = 1$ ($b_i = 0 \implies 2p_i = 1$), $z = 0$ ($T = \emptyset$, $t = 0$, $|\mathrm{supp}(\tilde c_0)| = 1 \le S$), and $c(0) = 1 \implies S \ge 1$.
2. **Genuine application bug in line 87 (`S41802` uses $\ell_0$, NOT $\ell_1$!):**
   - Line 87 asserts: *"`S41802`'s triangle inequality requires $E(c) := \sum_{x \ne 0} |c(x)| 2^{-\lambda d_b(x)} < 1$."*
   - **Why this is wrong:** By `S41561` and `S41801`, a Strassen spectral point $F_S$ is **invariant under nonzero scalars** ($F_S(\alpha T) = F_S(T)$ for ALL $\alpha \in \mathbb C^\times$, NOT $|\alpha| F_S(T)$!). Therefore, applying subadditivity of $F_S$ to $I = A - \sum_{x \ne 0} c(x) S_x$ (where $A = \sum_x c(x) S_x$ with $c(0) = 1$) yields:
     $$F_S(I) \le F_S(A) + \sum_{x \ne 0 :\, c(x) \ne 0} F_S(S_x) \implies \frac{F_S(A)}{F_S(I)} \ge 1 - E_0(c), \qquad E_0(c) := \sum_{x \ne 0 :\, c(x) \ne 0} 2^{-\lambda d_b(x)}.$$
   - When $A$ is **PSD** ($\widehat c(y) \ge 0$ for all $y$, e.g. any projector $\Pi_{\mathcal S}$ or $U^\dagger U$), $|c(x)| = |2^{-N}\sum_y \widehat c(y)(-1)^{y\cdot x}| \le c(0) = 1$, so $E_0(c) \ge E_1(c)$ automatically and Theorem 2 implies the barrier.
   - When $A$ is **non-PSD / signed / complex** (explicitly emphasized in lines 17 and 87: *"even allows arbitrary complex (non-PSD) eigenvalues $\widehat c(y) = t_v^2 \in \mathbb C$"*), $|c(x)| > 1$ is possible and $E_0(c) < E_1(c)$ strictly! Explicit counterexample (verified computationally): on $N = 4$ with $q = 1/2$, $c(x) = 1 - |x|$ has $c(0) = 1$, $c(x) = 0$ on $|x| = 1$, $|c(1111)| = 3 > 1$, $S = |\mathrm{supp}(\widehat c)| = 5$, and $1 + E_0(c) = 3.0625 < 1 + E_1(c) = 3.6875$. Hence Theorem 2 as written does **not** directly bound $E_0(c)$ for non-PSD $A$.
3. **Exact 3-line salvage (strictly stronger $\ell_0$ bound):**
   Inside the exact same product coupling $X = Z \odot U \sim \mu$ of Theorem 2, fix $z \in \mathbb F_2^N$, $T = \mathrm{supp}(z)$, $t = |T|$. Since $c_z(0) = c(0) \ne 0$, $c_z: \mathbb F_2^T \to \mathbb C$ is nonzero with $|\mathrm{supp}(\tilde c_z)| \le S$. Picking $u_0 \in \mathrm{supp}(c_z)$ maximizing $|c_z(u)|$:
   $$|c_z(u_0)| = \left|\sum_{\xi \in \mathrm{supp}(\tilde c_z)} \tilde c_z(\xi)(-1)^{\xi \cdot u_0}\right| \le \sum_{\xi \in \mathrm{supp}(\tilde c_z)} 2^{-t}\sum_{u \in \mathrm{supp}(c_z)} |c_z(u)| \le |\mathrm{supp}(\tilde c_z)| \cdot \frac{|\mathrm{supp}(c_z)|}{2^t}\,|c_z(u_0)|.$$
   Dividing by $|c_z(u_0)| > 0$ gives $\mathbb E_U[\mathbf 1_{c(z \odot U) \ne 0}] = 2^{-t}|\mathrm{supp}(c_z)| \ge 1/|\mathrm{supp}(\tilde c_z)| \ge 1/S$. Taking expectation over $Z$ proves the **strictly stronger $\ell_0$ uncertainty barrier** (requiring only $c(0) \ne 0$):
   $$\sum_{x \in \mathrm{supp}(c)} 2^{-\lambda d_b(x)} \;=\; 1 + E_0(c) \;\ge\; \frac{1}{S}\prod_{i=1}^N \big(1 + 2^{-\lambda b_i}\big).$$
4. **Minor $b_i = 0$ detail:** If $n_0$ coordinates have $b_i = 0$, they swap zero pairs ($S_{e_i} = I$), so the distinct swap eigenspaces live on the $N_+ = N - n_0$ active coordinates ($b_i \ge 1$), giving $r_{\mathrm{eff}} = N_+ - \log_2 S < 1 + \sum_{i: b_i \ge 1}(1 - \log_2(1 + 2^{-\lambda b_i})) = 1 + \sum_{i=1}^N I_{\max}(b_i)$ since $I_{\max}(0) = 0$.

### 1.3 Theorem 3 (Strict Quasiconvexity & `0.01414467` Ceiling) — **PASS WITH MINOR FIXES**
- **Part 1:** Checked $\psi(R) = \frac{1-u}{C}\frac{R}{1+u-R}$ has $\psi''(R) = \frac{2(1-u)(1+u)}{C(1+u-R)^3} > 0$ on $(0, 1+u)$. Even on a vertical pair $R_1 = R_2, \tau_1 < \tau_2$, $\tau = w_1\tau_1 + w_2\tau_2 > \tau_1$ yields $c(u, R, \tau) < c(u, R_1, \tau_1) = \max_t c(u, R_t, \tau_t)$, so the strict inequality holds unless all $(R_t, \tau_t)$ are identical! (Minor wording fix: the epigraph $\tau \ge \psi(R)$ is convex with strictly convex boundary, not a "strictly convex set", since it contains vertical rays.)
- **Part 2:** Exact since $I(C_1 \times \dots \times C_m) = \sum_t I(C_t)$. (Any block with $K_t = 0$ only inflates $\tau$.)
- **Part 3:** Once the $\ell_0$ salvage of Theorem 2 is used (and applied to the $N_+$ active coordinates with $b_i \ge 1$), dropping $b_i = 0$ coordinates strictly improves $\tau$ without changing $K$ or $r_{\mathrm{eff}}$, and quasiconvexity reduces the supremum to pure integer $b \in \mathbb Z_{\ge 1}$. Independent high-precision check of the entire table and $b \ge 7$:
  - $b = 1$: `0.01255189` ($u^* = 0.65690$)
  - $b = 2$: `0.0140671541` ($u^* = 0.62929$, $I_{\max} = 0.28234$)
  - **$b = 3$: `0.0141446697`** ($u^* = 0.604345$, $I_{\max} = 0.370575$) — **exact global integer-weight ceiling confirmed!**
  - $b = 4, 5, 6, 7, 10, 20, 50$: monotonically decreasing (`0.013828`, `0.013385`, `0.012909`, `0.012437`, `0.011152`, `0.008283`, `0.004825`).
  - Continuous $b$ (unattainable): true peak is `0.0141887313` at $b \approx 2.57540, u \approx 0.61461$ (`0.0141887229` at $b = 2.570$).

### 1.4 Theorem 4 (Triorthogonal Generalization of `S41804`–`S41807`, Zero Extra $T$-States) — **PASS WITH MINOR FIXES**
Re-derived the **entire circuit from $|T\rangle^{\otimes m(2K+L)}$ to $\widetilde U_\sigma$** from scratch:
1. **Group decomposition ($b_i \ge 0$, $l_i = 2b_i + 1$ odd):** Every $w_i^{(t)} \in \mathbb F_2^{l_i}$ decomposes uniquely as $p_i^{(t)} \oplus z_i^{(t)} \mathbf 1_{l_i}$ ($p_i^{(t)} \in E_{l_i}$, $z_i^{(t)} = |w_i^{(t)}| \bmod 2$). Because $|p_i^{(t)}|$ is even,
   $$|w_i^{(t)}| = |p_i^{(t)}| + l_i z_i^{(t)} - 2 z_i^{(t)} |p_i^{(t)}| \equiv |p_i^{(t)}| + (2b_i + 1) z_i^{(t)} + 4 z_i^{(t)} Q_i(p_i^{(t)}) \pmod 8,$$
   including $b_i = 0$ ($l_i = 1, p_i^{(t)} = 0, Q_i = 0, |w_i^{(t)}| = z_i^{(t)}$).
2. **$Z$-checks, decoding, symplectic coordinates, and $S^{-b_i}$:** Commuting $Z$-checks project onto $z = (z^{(1)}, \dots, z^{(m)}) \in H \le C_0^m$. CNOTs decode $w_i^{(t)} \mapsto (p_i^{(t)}, z_i^{(t)})$ and transform $p_i^{(t)}$ to symplectic coordinates $v^{(t)} = (x^{(t)}, y^{(t)})$ where $Q_i(p_i^{(t)}) = \sum_{j=1}^{b_i} x_{ij}^{(t)} y_{ij}^{(t)} \oplus \ell_i(v_i^{(t)})$. $CZ$ gates from $z_i^{(t)}$ cancel $\ell_i(v_i^{(t)})$, and single-qubit $S^{-b_i}$ gates on $z_i^{(t)}$ cancel $\omega^{2b_i z_i^{(t)}}$. The surviving amplitude on $|v, z\rangle$ is:
   $$t_v \cdot \left(\prod_{t=1}^m \omega^{|z^{(t)}|}\right) \cdot (-1)^{\sum_{t,i} z_i^{(t)} \sum_{j=1}^{b_i} x_{ij}^{(t)} y_{ij}^{(t)}}, \qquad t_v := \omega^{\sum_{t,i}|p_i^{(t)}(v)|},\quad |t_v| = 1.$$
   **Crucial check:** $\prod_{t=1}^m \omega^{|z^{(t)}|}$ ALREADY factorizes across blocks $t = 1, \dots, m$ — there are **ZERO cross-block phase terms**! And $z \in H \le C_0^m \implies z^{(t)} \in C_0$ for every block $t$ individually.
3. **Exact within-block Clifford cancellation without mod-4 or mod-8 divisibility:** Fix a basis $g_1, \dots, g_d$ of $C_0$. An invertible CNOT circuit on the $L$ control qubits of block $t$ maps $|z^{(t)}\rangle \mapsto |c^{(t)}, 0^{L-d}\rangle$ ($z^{(t)} = \bigoplus_{a=1}^d c_a^{(t)} g_a$), preserving all diagonal phases. By the exact integer identity $u_1 \oplus \dots \oplus u_d = \frac{1 - \prod_a(1 - 2u_a)}{2} = \sum_{\emptyset \ne S \subseteq [d]} (-2)^{|S|-1} \prod_{a \in S} u_a$, all $|S| \ge 4$ terms are divisible by $8$, giving (4.3) exact mod 8:
   $$|z(c^{(t)})| \equiv \sum_{a=1}^d |g_a| c_a^{(t)} - 2 \sum_{1 \le a < b \le d} |g_a \cap g_b| c_a^{(t)} c_b^{(t)} + 4 \sum_{1 \le a < b < e \le d} |g_a \cap g_b \cap g_e| c_a^{(t)} c_b^{(t)} c_e^{(t)} \pmod 8.$$
   Under $C_0 * C_0 \subseteq C_0^\perp$: $|g_a|, |g_a \cap g_b|, |g_a \cap g_b \cap g_e|$ are ALL even! Hence the cubic term is $0 \pmod 8$, $|g_a| = 2\alpha_a \pmod 8$ ($\alpha_a \in \mathbb Z_4$), and $-2|g_a \cap g_b| \equiv 4\beta_{ab} \pmod 8$ ($\beta_{ab} = (|g_a \cap g_b|/2) \bmod 2$). Thus $\omega^{|z(c^{(t)})|} = \prod_a i^{\alpha_a c_a^{(t)}} \prod_{a<b} (-1)^{\beta_{ab} c_a^{(t)} c_b^{(t)}}$ is cancelled **identically** by $\prod_a S^{-\alpha_a}(c_a^{(t)}) \prod_{a<b} CZ^{\beta_{ab}}(c_a^{(t)}, c_b^{(t)})$ — even when weights are $2 \pmod 4$!
4. **Postselection onto $\sigma$:** Postselecting the $m(L-d)$ deterministically-zero control qubits onto $\langle 0|$ succeeds with amplitude $1$. Since $z \mapsto c$ is an $\mathbb F_2$-linear isomorphism $C_0^m \xrightarrow{\sim} (\mathbb F_2^d)^m$, any character $\sigma: H \to \{\pm 1\}$ transfers to $\tilde \sigma: \widetilde H \to \{\pm 1\}$, extends to $(-1)^{\tau \cdot c}$ on $\mathbb F_2^{md}$, and $X$-basis postselection onto $\bigotimes_{t,a} \langle +| Z^{\tau_{t,a}}$ produces amplitude $t_v \cdot 2^{-md/2} \sum_{z \in H} \sigma(z) \lambda_z(v) = t_v \cdot 2^{-md/2} |H| \mathbf 1_{v \in \mathcal S_\sigma}$. Copying $v$ with CNOTs and converting the original register to $|B_v\rangle_{AB}$ produces $\widetilde U_\sigma$ with $|t_v| = 1$ using **exactly $T_0 = 2K + L$ magic states per block**!
5. **Minor fixes required:**
   - **Standalone $b_i = 0$ edge case:** If $b_i = 0$ is allowed in the standalone statement of Theorem 4 and $H$ contains a nonzero word $z_0$ supported solely on $\{i: b_i = 0\}$, then $S_{z_0} = I$ ($\lambda_{z_0}(v) \equiv +1$), so for every character $\sigma$ with $\sigma(z_0) = -1$ we get $\mathcal S_\sigma = \emptyset$ and $\widetilde U_\sigma = 0$ (the postselection annihilates the state). Add the hypothesis that no nonzero $h \in H$ is supported purely on $\{i: b_i = 0\}$ (which holds **automatically** inside `S41807` because $E(H) < 1$ forbids $d_b^{(m)}(h) = 0$ for $h \ne 0$). Also replace "Discard the $m(L-d)$ zeroed control qubits" with "Postselect the $m(L-d)$ zeroed control qubits onto $\langle 0|$".
   - **Universal Parametrization remark & table typo (lines 171 & 217):** Line 171 omits the degree-0 condition $|S| \equiv 0 \pmod 2$ (implicitly included in $\mathbf 1_S \in \mathrm{RM}(3, d-1)^\perp$). Moreover, $f(x) = x_0 x_1 + x_2 x_3 + x_4 x_5$ lives on $\mathbb F_2^6$, so appending $\mathbf 1$ gives dimension **$d = 7$** (`[28, 7]`, triorthogonal, $d^\perp = 4$), whereas the `[28, 6]` code tested in Certificate C and Table line 217 omits $\mathbf 1$ and actually has **$d^\perp = 3$** (not $4$ as listed on line 217 — explicit weight-3 dual word: $(1,1,0,0,0,0) \oplus (1,0,1,1,0,0) \oplus (0,1,1,1,0,0) = 0$).

### 1.5 Theorem 5 ($b_i = 0$ Padding & 4-$T$ Postselected `AND` Gadgets) — **PASS WITH MINOR FIXES**
- **Part 1 (4-$T$ `AND` gadget):** Exhaustively checked $a + (x \oplus a) + (y \oplus a) - (x \oplus y \oplus a) \equiv 2(a \oplus xy) \pmod 8$ on all 8 inputs $(x, y, a) \in \{0,1\}^3$ and checked $S^\dagger H S^\dagger$:
  - $xy = 0$: $S^\dagger H S^\dagger (|0\rangle + i|1\rangle)/\sqrt 2 = |0\rangle$;
  - $xy = 1$: $S^\dagger H S^\dagger (i|0\rangle + |1\rangle)/\sqrt 2 = i(-i)|1\rangle = +|1\rangle$ (exact relative phase $+1$!).
  Postselecting each ancilla $w_k$ onto $\langle +|$ multiplies every $|c\rangle$ by $2^{-1/2}$ with zero extra $T$-states. (Note: the hypothesis that the residual non-Clifford phase is $(-1)^{\Phi(c)}$ only requires $C_0$ self-orthogonal, $C_0 \subseteq C_0^\perp$, not even doubly-even.)
- **Part 2 (Codimension barrier — minor affine fix):** If any left-hand `AND` input $L_k$ is affine ($L_k = 1 + \ell_k$) rather than homogeneous linear, setting $L_k = 0$ does not define a linear subspace. **Fix:** inductively set the *linear parts* $\ell_1 = \dots = \ell_m = 0$ (codimension $\le m$). On $C' = \{\ell_1 = \dots = \ell_m = 0\}$, every $w_k$ is affine-linear in $c$, so the circuit output has degree $\le 2$ on $C'$, forcing its trilinear third derivative $\Delta_x \Delta_y \Delta_z \Phi = |x \cap y \cap z| \equiv 0 \pmod 2$ for all $x, y, z \in C'$ — hence $C'$ is still a $p = 0$ triorthogonal subcode of codimension $\le m$.
- **Part 3 (Citation precision):** On `RM(2, 6)`, every rank-6 quadratic form on $\mathbb F_2^6$ has all $64$ affine shifts bent of weight $32 \pm 4 \equiv 4 \pmod 8$, so $|f| \equiv 4\,\mathrm{Pf}(A(f)) \pmod 8$ identically. The bound $\dim \le \binom{5}{2} = 10$ for singular spaces of $6 \times 6$ alternating matrices over $\mathbb F_2$ is Meshulam (1989) / Atkinson–Lloyd (1980) (Dieudonné 1949 treated general $n \times n$ matrices over fields with $|\mathbb F| \ge n$).

### 1.6 Theorem 6 (Transitive Jensen Ceilings on `RM(2,7)`) — **PASS WITH MINOR FIXES**
- **Parts 1–2:** Completely airtight. Verified 7-wise independence from $d(\mathrm{RM}(4,7)) = 8$ and 3-flat count $\binom{7}{3}_2 \cdot 2^4 = 11{,}811 \times 16 = 188{,}976$.
- **Part 3 numerical slip caught (Eq. 5.3, line 198):** Line 02 states $c_{\mathrm{RM}(2,7)}(b) \le 0.01346340 < 0.013464$, citing $K \approx 212, u \approx 0.5830 \implies 0.01346339$. Independent high-precision optimization of (5.1) over $(K, u)$ finds:
  - At $K = 212, u = 0.5830$: `0.013463390442` (matches Line 02's coarse point).
  - At integer $K = 212, u = 0.58340778$: **`0.013463427302`** ($> 0.01346340$!).
  - Exact continuous maximum at $K = 211.789872, u = 0.58361899$: **`0.013463432013`** ($> 0.01346340$!).
  **Fix:** Replace `0.01346340` with `0.01346344` in line 28 and Eq. (5.3). The `< 0.013464` ceiling stands.

### 1.7 Certificates A & B (`0.0133879349` and `0.0133879736`) — **PASS (100% IRONCLAD)**
Independently audited every single line of `verify-line02-certificates.py` and executed:
```
uv run --with numpy python -u scripts/run_capped.py --gib 1 --floor 10 \
  attacks/round66-exponent-push/verify-line02-certificates.py --recompute-cpp
```
(Exit 0, peak RSS 0.02 GiB.) Independent checks confirmed:
1. **Pythagorean geometry & $q < q_0$:** $385^2 + 552^2 = 452{,}929 = 673^2$, $\lambda = 242/937$, $q_0 = 8360893/10000000$ satisfies $q_0^{937} \cdot 2^{242} > 1$ in exact integer arithmetic.
2. **Certificate A (uniform $|D|=32$ on `RM(2,7)`):** Exact `RM(2,7)` enumerator matches `S41808`, $K_0 = 224, T_0 = 576$, $M_{\mathrm{unif}}(q_0) < 171761/25000 < 2^{139021/50000}$, $I' = 1310979/50000$, admissibility $0 < v/(1+u-I'/224) < 1$ holds, and `S41807` yields $c_T \ge \frac{146829648}{10967311133} = 0.013387934948\ldots > c_{\mathrm{S41809}}$.
3. **Certificate B (explicit $D_{32}^*$):**
   - Verified `D32_STAR_LO = 0x0c0580094200c049`, `D32_STAR_HI = 0xa126234887004404` matches the explicit 32-element list on line 240 bit-for-bit.
   - Independently enumerated all $188{,}976$ 3-flats of $\mathbb F_2^7$ and verified the exact overlap profile `{0:17192, 1:51306, 2:60376, 3:39430, 4:16280, 5:3878, 6:504, 7:10, 8:0}`.
   - Audited the C++ Gray-code recomputer: basis is exact (`1`, $x_i$, $x_i x_j$), `__builtin_ctz(step)` is an exact bijection over $\mathbb F_2^{29}\setminus\{0\}$, no overflow in `uint32_t N = 1U << 29`, weighted distance $2|z| - |z \cap D_{32}^*|$ exact; all 106 histogram entries matched identically, plus palindrome symmetry and exact moments $k = 0..7$.
   - Exact rational bounds $M_{D_{32}^*}(q_0) < 171753/25000 < 2^{55607/20000}$, $I' = 524393/20000$, admissibility verified, certifying **$c_T \ge \frac{58732016}{4386923511} = 0.013387973566\ldots$** (unrounded optimum `0.013387984386` at $u \approx 0.5721445$), strictly beating `RM(2,7)`'s exact unrounded uniform-average maximum (**`0.013387947209`** at $|D| = 32, u = 0.57214279$, independently verified!).
   - Because `RM(2,7)` is already triply-even, Certificates A and B depend **only** on the already-proved ledger theorem `S41807`.

---

## Section 2: Detailed Audit of Line 03 (`03-overlapping-controls-and-signed-T-codes-smashing-tau-to-2.md` & `verify_line03.py`)

### 2.1 Theorem 1 (Sign-Invariance & Mod-2 Self-Triorthogonal Characterization) — **PASS**
Re-derived from scratch:
- With free stabilizer ancillas $|+\rangle^{\otimes r}_Z$, measuring $P_V(u \oplus c_0 \oplus E_{\mathrm{ctrl}} z) = 0$ via commuting $Z$-type checks and decoding by CNOTs works cleanly even if $Z \cap V \ne \{0\}$.
- Part 1: $(c_0 \oplus \ell)_t = (c_0)_t + (-1)^{(c_0)_t} \ell_t$ makes $\tilde s_t = s_t (-1)^{(c_0)_t} \equiv 1 + 2e_t \pmod 8$; multiplying the mod-8 XOR identity by $2e_t$ annihilates all cubic and higher terms mod 8, leaving purely $2L(v,z) + 4Q(v,z) \pmod 8$ (diagonal Clifford).
- Part 2: Subtracting $\Phi_{\mathbf 1}(v, 0)$ removes any arbitrary unit-modulus pure-$v$ phase $t_v$; unique multilinear polynomial expansion over $\mathbb R / 8\mathbb Z$ (since diagonal Cliffords on $(v, z)$ are exactly $\langle S_i, CZ_{ij} \rangle$ up to global phase, contributing coefficients $\in 2\mathbb Z/8\mathbb Z$ on $z_a$ and $\in 4\mathbb Z/8\mathbb Z$ on $z_a z_b, z_a v_j$) proves (C1a)–(C3) are necessary and sufficient, and trilinearity over $\mathbb F_2$ with $z \wedge z = z$ identifies them identically with $Z^{\star 2} \subseteq (Z + V)^\perp$. Polar form $B_z(v, v') = \langle c(z), w(v) \wedge w(v') \rangle \pmod 2$ is exact because diagonal $j = j'$ terms vanish by (C2).
- Sections 1.3–1.4 (unconstrained even-block $l_i = 2b_i + 2$ peaking at $b = 4$, `0.012445`, and hybrid odd/even blocks) are 100% verified.

### 2.2 Theorem 2 (Ancilla-Immune Dimension Barrier) — **PASS**
Re-derived every part:
1. $c(u, R) = \frac{(1-u)I}{T_0(1+u-I/k)}$ strictly decreases in $k$ for $I > 0$; dropping inactive pairs shrinks $V \to V_{\mathrm{act}}$, weakening $Z^{\star 2} \subseteq (Z + V)^\perp$.
2. Every $v_0 \in Z \cap V$ has $z \wedge v_0 \in Z^{\star 2} \subseteq V^\perp$, so $B_z(v_0, v) = \langle z \wedge v_0, v \rangle = 0$ for all $z \in Z, v \in V$; with all $k$ pairs active under (C4), $\bigcap_{z \in Z} \mathrm{rad}(B_z) = \{0\}$, forcing $Z \cap V = \{0\}$ automatically even with free ancillas!
3. Choosing $Z_1 \subseteq Z$ complementary to $\ker(h)$ gives $\dim Z_1 = r_{\mathrm{eff}} = \dim H$, $Z_1 \cap V = \{0\}$, and $Z_1^{\star 2} \subseteq (Z_1 + V)^\perp$, hence $T_0 \ge 2k + r_{\mathrm{eff}} + \dim(Z_1^{\star 2}) \ge 2k + 2 r_{\mathrm{eff}}$ (since $Z_1 \subseteq Z_1^{\star 2}$ over $\mathbb F_2$). Both direct ($R = r_{\mathrm{eff}}/k$) and `S41803` block-coded ($R = I'/k < I(H)/k \le r_{\mathrm{eff}}/k$) regimes obey $\tau \ge 2 + (1+\gamma) R \ge 2 + 2R$.
4. Per-codeword support bound $|z| \ge 2 d(z) + 2$ is exact (radical of dot product on $E_{|z|}$ for even $|z|$ is $\mathrm{span}(\mathbf 1_{\mathrm{supp}(z)})$). Sharpness equality $2(225) + 29 + 99 = 578$ on `RM(2,7)` (`S41808`) confirmed.

### 2.3 Theorem 3 (MacWilliams Ceilings & **FAILED Irreducible Sub-Claim**) — **PASS (Unconditional) / FAIL (Irreducible Sub-Claim)**
1. **Unconditional ceilings (`0.018828` at $\tau = 2$ and `0.016342` at $\tau \ge 2 + 2R$): PASS.** MacWilliams positivity + Jensen convexity $\left(\frac{1+q}{2}\right)^{b_i} \le \frac{1 + q^{b_i}}{2}$ ($b_i \ge 1$) rigorously prove $R \le 1 - \log_2(1 + q) + o(1)$, and plugging into `S41807` gives `0.018828` ($\tau = 2$) and `0.016342` ($\tau \ge 2 + 2R$).
2. **COUNTEREXAMPLE TO THE "IRREDUCIBLE $\implies \gamma \ge 2 \implies 0.015412$" SUB-CLAIM (lines 16, 130, 134):**
   - Line 134 asserts: *"For any irreducible code $Z_1$, $\dim(Z_1^{\star 2}) \ge 2\dim(Z_1) - 1$, putting the true ceiling of irreducible $Z$-checked codes at `0.015412`!"* (marked **PROVED** on line 130).
   - **Refutation:** Take the $[15, 11, 3]$ binary Hamming code $A \le \mathbb F_2^{15}$ (dual is the $[15, 4, 8]$ simplex code, so $A$ is completely indecomposable/irreducible) placed on even blocks $l_i = 4$ ($T_0 = 60, k = 15$, Section 1.3). Explicitly verified in Python:
     - $Z_1 \le \mathbb F_2^{60}$ satisfies $Z_1^{\star 2} \subseteq (Z_1 + V)^\perp$ and (C4), is **indecomposable**, and has minimum distance $d(Z_1) = 12$.
     - Yet $\dim(Z_1) = 11$ and **$\dim(Z_1^{\star 2}) = 15 < 21 = 2\dim(Z_1) - 1$**, giving **$\gamma = 15/11 \approx 1.3636 < 2$**!
     - More generally, *any* indecomposable high-rate ($\rho > 1/2$) binary code on even blocks (even with linear distance $d = \Omega(T_0)$!) violates $\dim(Z_1^{\star 2}) \ge 2\dim(Z_1) - 1$.
   - **Mathematical diagnosis:** Kneser's theorem for linear codes (Mirandola–Zémor 2015, Thm 2.6) gives $\dim(C^{\star 2}) \ge 2\dim(C) - \dim(\mathrm{Stab}(C^{\star 2}))$, where $\mathrm{Stab}(W) = \{x : x * W \subseteq W\}$. Obtaining $\dim(Z_1^{\star 2}) \ge 2r - 1$ requires **$\dim(\mathrm{Stab}(Z_1^{\star 2})) = 1$** — i.e., indecomposability of the **Schur square $Z_1^{\star 2}$ itself**, NOT merely indecomposability of $Z_1$! (Even when $\dim(\mathrm{Stab}(Z_1^{\star 2})) = 1$, finite $r$ gives $\gamma \ge 2 - 1/r < 2$, which persists under $m$-block powers $Z_1^m$.)
   - **Required fix:** Restate the `0.015412` ceiling as conditional on $\gamma = \dim(Z_1^{\star 2})/\dim(Z_1) \ge 2$ (which holds asymptotically for large $r$ when $\dim(\mathrm{Stab}(Z_1^{\star 2})) = 1$, not for all irreducible $Z_1$). Wave 2 Line 13 should note the **unconditional** $Z$-checked wall is `0.016342`, while `0.015412` is the $\gamma \ge 2$ wall.

### 2.4 Theorem 4 (Exact Systematic-Form Classification) — **PASS WITH MINOR FIXES**
- Re-derived Parts 1–3 from scratch: all three identities are **100% exact**. Note also that the diagonal of $\sum_{a \in g_t} x(a)x(a)^T = \gamma \gamma^T$ over $\mathbb F_2$ automatically enforces $\gamma = \sum_{a \in g_t} x(a) = y_t$!
- **Minor typo fix on line 145:** $V^\perp = \mathrm{rowspan}\begin{pmatrix} W^T & I_s \end{pmatrix}$ has mismatched row counts ($W^T$ is $2k \times s$, $I_s$ is $s \times s$); it must be $V^\perp = \mathrm{rowspan}\begin{pmatrix} W & I_s \end{pmatrix}$ (so $Z = \{(W^T u, u) : u \in U\}$ follows from $Z \subseteq V^\perp$, which holds by (C2)).

### 2.5 Theorem 5 (Pair-Repeated Overlapping Construction at $\tau_{\mathrm{inc}} = 2.000$) — **PASS WITH MINOR FIXES (Proof Bug Repaired!)**
**Headline verdict:** The **statement** of Theorem 5 is **100% TRUE** for all multiplicities $b_1, \dots, b_s \ge 0$ and $b'_1, \dots, b'_m \ge 1$! Every unwanted $z_a z_b v_c$, $CS$, and $z_a z_b z_c$ term cancels identically by Theorems 1 and 4, and the exact partial-swap phase $(-1)^{\sum_a \langle z, x(a)\rangle \sum_q x_{a,q} y_{a,q} + \sum_i \langle z, \gamma_i\rangle \sum_\ell \tilde x^{(i)}_\ell \hat y^{(i)}_\ell}$ is produced with $T_0 = 2k + s$ ($\tau_{\mathrm{inc}} = 2.000$).

**HOWEVER, WE CAUGHT A REAL BUG IN THE PROOF OF THEOREM 5 (line 174) FOR $b_a \ge 2$:**
- Line 174 defines $\tilde y^{(i)}_\ell := e^{(i)}_{2\ell - 1} + \sum_{a \in g^{(i)}} \sum_{q=1}^{b_a} (x_{a, q} + y_{a, q})$.
- When $b_a = 1$ (the **only** case implemented in `build_pair_repeated_code` of `verify_line03.py`), $x_{a,1} = v_{a,1}, y_{a,1} = v_{a,2}$ both have raw weight 1, so $x_{a,1} + y_{a,1} = v_{a,1} + v_{a,2}$ works.
- When **$b_a \ge 2$**, any standard symplectic basis of $J_{2b_a} - I_{2b_a}$ (e.g. $x_{a,q} = v_{a,2q-1} + v_{a,2q}$, $y_{a,q} = \sum_{r=1}^{2q-1} v_{a,r}$) has $B(z)(x_{a,q}, e^{(i)}_1) = 0$ (even raw weight) and $B(z)(y_{a,q}, e^{(i)}_1) = \langle z, x(a) \rangle$ (odd raw weight). Adding $x_{a,q} + y_{a,q}$ produces
  $$B(z)(x_{a,q}, \tilde y^{(i)}_\ell) = 0 + B(z)(x_{a,q}, y_{a,q}) = \langle z, x(a) \rangle \ne 0,$$
  **violating (C4)**! Confirmed directly in Python on `Quadric33` with $b_a = 2, b'_i = 2$: `AssertionError: C4 failed at z_0`.

**Exact 1-line Repair (and Simultaneous Final Shift):**
1. Define $s_a := \sum_{r=1}^{2b_a} v_{a, r}$ (the raw all-ones vector of base bucket $a$; empty sum $0$ if $b_a = 0$) and set
   $$\tilde x^{(i)}_\ell := e^{(i)}_{2\ell - 1} + e^{(i)}_{2\ell}, \qquad \tilde y^{(i)}_\ell := e^{(i)}_{2\ell - 1} + \sum_{a \in g^{(i)}} s_a.$$
   Check all inner products:
   - For every raw column $v_{a, r}$ of base bucket $a$: $B(z)(v_{a,r}, s_a) = (2b_a - 1)\langle z, x(a) \rangle = \langle z, x(a) \rangle = B(z)(v_{a,r}, e^{(i)}_{2\ell-1})$ when $a \in g^{(i)}$, so $B(z)(v, \tilde y^{(i)}_\ell) = 0$ for **every** vector $v$ in **every** base bucket!
   - $B(z)(s_a, e^{(j)}_p) = 2b_a \langle z, x(a) \rangle = 0 \pmod 2$ and $B(z)(s_a, s_{a'}) = 0$ identically!
   - $B(z)(\tilde x^{(i)}_\ell, \tilde x^{(j)}_{\ell'}) = 0$ and $B(z)(\tilde x^{(i)}_\ell, \tilde y^{(j)}_{\ell'}) = \delta_{(i,\ell),(j,\ell')} \langle z, \gamma_i \rangle$.
2. Writing $c_{ij} = \lambda_{ij}\gamma_i + \mu_{ij}\gamma_j$ for $1 \le i < j \le m$, define simultaneously:
   $$\hat y^{(i)}_\ell := \tilde y^{(i)}_\ell \;+\; \sum_{\ell' > \ell} \tilde x^{(i)}_{\ell'} \;+\; \sum_{j > i}\sum_{\ell'=1}^{b'_j} \mu_{ij} \tilde x^{(j)}_{\ell'} \;+\; \sum_{j < i}\sum_{\ell'=1}^{b'_j} \lambda_{ji} \tilde x^{(j)}_{\ell'}.$$
   Then $B(z)(\hat y^{(i)}_\ell, \hat y^{(j)}_{\ell'}) = 0$ for all $(i,\ell), (j,\ell')$, $B(z)(\tilde x^{(i)}_\ell, \hat y^{(j)}_{\ell'}) = \delta_{(i,\ell),(j,\ell')} \langle z, \gamma_i \rangle$, and the basis-change matrix is invertible over $\mathbb F_2$.
3. **Direct mod-8 independent verification of the repaired Theorem 5:** Passed both unsigned ($+T$) and random signed ($+T/-T^\dagger$) direct $\mathbb Z / 8\mathbb Z$ tests on `Quadric33` for:
   - $b_a = 2, b'_i = 2$ ($k = 66, T_0 = 160 < 198$);
   - mixed $b_a \in \{0, 1, 2\}, b'_i \in \{1, 2, 3\}$;
   - pure overlapping $b_a = 0\ (\forall a), b'_i = 2$ ($k = 10, T_0 = 48$).

**Infinite $W_2$-Fan Families (Section 3.3, lines 191–194): 100% VERIFIED.**
- Affine complement $S = \mathbb F_2^r \setminus \mathbb F_2^{r-2}$ ($r \ge 6$): $\deg(\mathbf 1_S \ell_1 \ell_2 \ell_3) \le 5 < r$, $s = 3 \cdot 2^{r-2}$, $m = 2^{r-2} - 1$, $g^{(\gamma)} = (W_2 \oplus \mathrm{span}(\gamma))\setminus\{0,\gamma\} \subset S$, pairwise overlaps $W_2 \setminus \{0\}$ sum to $0$, $\eta \to 1/3$.
- Hyperbolic quadric $q(x) = \sum_{j=1}^d x_{2j-1} x_{2j} = 1$ ($d \ge 3$): $s = 2^{2d-1} - 2^{d-1}$; for elliptic $W_2$, $\mathrm{Arf}(q|_{W_2^\perp}) = 0 - 1 = 1$ (elliptic on $\mathbb F_2^{2d-2}$), giving exact count $m(d) = 2^{2d-3} - 2^{d-2} - 1$ nonzero isotropic vectors ($m(3) = 5, m(4) = 27$), $\eta \to 1/4$.

### 2.6 `verify_line03.py` & Exact-Rational `Quadric33` Certificate — **PASS**
Executed `uv run --with numpy python -u scripts/run_capped.py --gib 1 --floor 10 attacks/round66-exponent-push/verify_line03.py` (exit 0, peak RSS 0.04 GiB).
- Audited `direct_mod8_amplitude_verify`: genuinely tests exact $\mathbb Z / 8\mathbb Z$ amplitudes (unsigned AND random signed $+T/-T^\dagger$) against explicit $S, Z, CZ$ gates with zero mod-2 shortcuts.
- Audited `Quadric33` exact `Fraction` certificate: $u = 2581/4381, v_0 = 3540/4381$, $\lambda = 1682/6121$, $q_0 = 82657/100000 > 2^{-\lambda}$, $I_0 > 2037/500$, $k = 33, T_0 = 94$, certifying $c_{\mathrm{overlap}} \ge \frac{20166300}{1659866147} = 0.01214935\ldots$ (via `S41803` + `S41805`–`S41807` blockwise on $m$ copies of `Quadric33`, where $H \le Z_0^m \implies H^{\star 2} \subseteq (H + V_0^m)^\perp$ and $E(H) < 1$ ensures $\mathcal S_\sigma \ne \emptyset$).
- **Bonus confirmation:** Unrounded `Quadric33` achieves `0.01215451`, which even exceeds the **Primal Transitive Jensen ceiling** of `S28` over ALL real weight vectors $b \in \mathbb R_{\ge 0}^{28}$ (`0.01215025`)! (Minor harmless comment typo on `verify_line03.py` line 467: pure $b=1, 2$ on `S28` give `0.011857` and `0.011765`, not `0.011541` and `0.01190`; the computed `best_no = 0.012072` is accurate.)

---

## Section 3: Detailed Audit of Line 10 (`10-non-partial-swap-stabilizer-tensors-and-multi-copy-contractions.md`, Proposition 5.3)

### Proposition 5.3 (Complex-Conjugate Two-Copy Transport) — **PASS WITH MINOR FIXES**
Audited every step against `S41801`, `S41802`, `S41805`, `S41806`, and `S41561`:
1. **Choi convention:** For $\Pi_{\mathcal S} = \sum_{v \in \mathcal S} |\psi_v\rangle\langle \psi_v|$, $(\Pi_{\mathcal S} \otimes I)\sum_e |e\rangle_{A_1 B_1}|e\rangle_{A_2 B_2} = \sum_{v \in \mathcal S} |\psi_v\rangle_{A_1 B_1} \otimes |\psi_v^*\rangle_{A_2 B_2}$, matching $I \mapsto E_{A_1 A_2}^{\otimes k} \otimes E_{B_1 B_2}^{\otimes k}$ and $S_h$ verbatim.
2. **Exact conjugation of $|T\rangle$ and $\mathcal C$:**
   $$S^\dagger |T\rangle = \begin{pmatrix} 1 & 0 \\ 0 & e^{-i\pi/2} \end{pmatrix} \frac{|0\rangle + e^{i\pi/4}|1\rangle}{\sqrt 2} = \frac{|0\rangle + e^{-i\pi/4}|1\rangle}{\sqrt 2} = |T\rangle^*$$
   (exact, zero global phase difference!). Under computational-basis complex conjugation, Cliffords stay Clifford ($H^* = H, S^* = S^\dagger, \mathrm{CNOT}^* = \mathrm{CNOT}$), stabilizer ancillas stay stabilizer states, and Hermitian Pauli projectors $\frac{I + P}{2}$ map to Hermitian Pauli projectors $\frac{I + P^*}{2}$ (since $Y^* = -Y$). Thus $\widetilde U^*$ is preparable from $|T\rangle^{\otimes N_T}$ with identical $|T\rangle$-budget.
3. **Basis-independence of `S41805`:** All hashing operations (CNOTs into an $\ell$-qubit ancilla, $\langle +|^{\otimes 2k}$ postselection, and spectral-only singleton-bucket inversion $|h(v)\rangle \mapsto t_v^{-1}|v\rangle$) act exclusively on register $C$, never touching $A, B$, and require only $t_v \ne 0$ and $1 \le K \le 2^{2k - r}$.
4. **No unproved $F_S(U^*) = F_S(U)$ assumption:** Crucially, Proposition 5.3 never assumes a general complex Strassen spectral point is conjugation-invariant! Bounding $P(U)$ and $P(U^*)$ separately via `S41806`, averaging to bound $\frac{P(U)+P(U^*)}{2}$, and comparing with the antipodal two-copy contraction $\eta P(U) + \eta P(U^*) + 4k D_\eta \ge P(\Pi_{\mathcal S})$ (using $180^\circ$ rotation $(x, y) \mapsto (-x, -y)$ + $\eta$-scaling invariance of `S41801`) yields (5.2) with zero gap!
5. **Minor statement fixes (line 297):** Explicitly include the standard hypotheses $K \ge 1$ ($\mathcal S \ne \emptyset$), $0 < u, w < 1$, $\eta > 0$, and "up to a nonzero scalar" in the circuit preparation assumption.

---

## Section 4: Detailed Audit of Line 07 (`07-non-swap-low-price-4leg-and-multiparty-operators.md`, Theorems 2.1–2.4)

### 4.1 Theorem 2.1 (Convex-Quadrilateral Equal-Width No-Go) — **PASS**
Completely airtight: for any 4 points in convex order (even degenerate/collinear $x_1 \le x_2 \le x_3 \le x_4$), $[x_1, x_3] \cap [x_2, x_4] \ne \emptyset$; star preparation at any $p^* \in [x_1, x_3] \cap [x_2, x_4]$ gives $P(T) \le k(d_1 + d_2)$, saturated by $E_{13}^{\otimes k} \otimes E_{24}^{\otimes k}$.

### 4.2 Theorem 2.2 & Corollary 2.2a (Double-BFG Factorization Cap) — **PASS WITH MINOR FIXES**
- Verified BFG vertex weights $w_r(\triangle) \ge 0$, $w_r + w_s = \|y_r - y_s\|_2$, $\sum w_r = W(\triangle)$ hold for all triangles including degenerate/collinear/coinciding points.
- Verified exact interface size: grouping $s$ as $(R_i, R_j, R_a \cup R_b)$ and applying `S41567` gives $|M| = e_{i, ab} + e_{j, ab} + g = S(R_a \cup R_b) = S_{ij}(s) = e_{ij}$ identically (since each EPR pair and each GHZ triple crossing the cut contributes 1 ebit). Even the edge case $e_{ij} = 0$ satisfies $P(\tilde\phi_{R_i, R_j}) \le (w_i^{(1)} + w_j^{(1)})\min(k_i, k_j) \le w_i^{(1)} k_i + w_j^{(1)} k_j$.
- Verified Corollary 2.2a on the rectangle at $p = O$: $w_{A_1}^{(1)} = w_{B_2}^{(1)} = v_0$, $w_O^{(1)} = 1 - v_0$, yielding $P(s) \le 4b v_0 + 2(1 - v_0) S_{\mathrm{vert}}(s)$ and symmetrically for $S_{\mathrm{hor}}(s)$.
- **Minor typo fix (line 216):** Since $(U_i \otimes U_j \otimes U_{ab}) s = \phi \otimes |0\rangle$, the Choi state recovering $s$ must use **$U_{ab}^\dagger$** (not $U_{ab}$).

### 4.3 Lemma 2.3 (Simultaneous Radial EPR Extraction) — **PASS**
Re-derived every symplectic step from scratch:
- $\pi_{B_i}(S)^\perp = S_{B_i}$ (by maximal isotropy $S^\perp = S$) gives $\dim(\pi_{B_i}(S)) = 2|B_i| - \dim(S_{B_i})$, hence $g_i = \dim(S_{A_i O}) \ge k_i + k_O - \sum_{j \ne i} k_j$.
- $g_O = 0 \implies \pi_{A_i}|_{S_{A_i O}}$ injective and $S(O) = k_O - g_O = k_O \le \sum_j k_j$, so $r_{\mathrm{eff}} = \sum k_j - k_O \ge 0$.
- Radical bound $\dim(R_i) \le 2k_i - g_i$ gives $m_i = (g_i - \dim(R_i))/2 \ge g_i - k_i \ge k_O - \sum_{j \ne i} k_j$, hence $k_i' = k_i - m_i \in [0, r_{\mathrm{eff}}]$.
- Global abelianness of $S$ matches $\omega_O$ to $\omega_{A_i}$ within each $i$ and forces $\omega_O$-orthogonality across $i \ne i'$; nondegeneracy proves linear independence on $O$; Witt's theorem + local Pauli sign-fixing extracts $\bigotimes_{i=1}^q E_{A_i O}^{\otimes m_i} \otimes s'$ cleanly.
- Independently stress-tested on **129 random local-free 4-party stabilizer states** (random symplectic transvection circuits): 100% passed every bound, symplectic relation, and independence check.

### 4.4 Theorem 2.4 (Planar Kite, $(q+1)$-Party Pyramid, & 3D Pyramid Double-BFG Caps) — **PASS WITH MINOR FIXES**
- **Pre-processing:** Stripping all single-register stabilizers $S_{A_i}, S_O$ by local Cliffords cannot create new single-register stabilizers on other parties (since $S = S_{\text{loc}} \times S_{\text{rest}}$), leaving $\tilde k_i \le k, \tilde k_O \le \ell$ with $g_{A_i}' = g_O' = 0$ and unchanged $P(s)$.
- **Part 1 (Planar Kite, 100% `S41801`):** Exact cancellation of $k_B'$, $d(h) + h - 1 \ge 0$, minimizer $z_0 - h^* = w/\sqrt 3$ admissible iff $w \le \sqrt 3 / 2$, value $z_0 + \sqrt 3 w \in [1, 2]$ on $[0, \sqrt 3 / 2]$ making both coefficients nonnegative: **100% verified!**
- **Part 2 (General $(q+1)$-Party Pyramid):** Exact minimizer $z_0 - h^* = \frac{q-1}{\sqrt{2q-1}} w$ admissible iff $w \le \frac{\sqrt{2q-1}}{q}$, minimum $(q-1)z_0 + \sqrt{2q-1}\,w \in [q-1, q]$ making both coefficients nonnegative: **100% verified!**
- **Part 3 (3D Pyramid + Double-BFG):** Verified cyclic $120^\circ$ averaging, weight algebra $w_C^{(2)} + 2w_p^{(2)} + 2w_O^{(2)} = \frac{1 + \|C-p\| + 3\|O-p\|}{2}$, $\tilde\alpha + \beta - 1 \ge 0$, and $3\tilde\alpha + 2\beta \ge 2 + \frac{\sqrt 3}{2} w > 2$: **100% verified!**
  - **Analytical tightening:** Evaluating at $p = O = (0,0,0)$ gives $3 - 3 = 0$, so $\gamma_{\mathrm{EPR+DBFG}}(w) \ge 0$ holds for **every** $w \in (0, 1)$. Moreover, near $p = O$ the convex objective expands as $3 - \langle p, A + B + \frac{1}{2} C \rangle + \frac{3}{2}\|p\|_2 + O(\|p\|^2)$, where $\|A + B + \frac{1}{2} C\|_2 = \frac{1}{2}\sqrt{25 - 24 w^2} > \frac{3}{2} \iff w < \sqrt{2/3} \approx 0.81650$. Thus $\gamma_{\mathrm{EPR+DBFG}}(w) > 0$ strictly on the exact interval $(0, \sqrt{2/3})$ (sharpening Line 07's conservative `(0, 0.74]`).
- **Minor numerical typos in Section 2.4 table (lines 292–297):**
  - At $w = 0.20$: $\gamma_{\mathrm{kite}}^{\mathrm{star}}(0.20) = 2 - \sqrt{0.96} - 0.2\sqrt 3 = \mathbf{0.67379}$ (printed as `0.67339`, off by $4 \times 10^{-4}$).
  - Minor 5th-decimal drifts: at $w = 0.10$, $\gamma_3^{\mathrm{star}} = 0.78642$ (printed `0.78638`), $\gamma_{\mathrm{EPR+DBFG}} = 0.81220$ (printed `0.81214`); at $w = 0.40$, $\gamma_{\mathrm{kite}}^{\mathrm{star}} = 0.39066$ (printed `0.39070`).

---

## Actionable Implications for Wave 2 (`Lines 11–14`)

1. **Lines 11 & 12 (Building on Line 02 Thm 4 & Line 03 Thms 4–5):** **GREEN LIGHT!** Both the mod-2 triorthogonal lift ($C_0 * C_0 \subseteq C_0^\perp$, zero extra $T$-states) and pair-repeated overlapping buckets ($\tau_{\mathrm{inc}} = 2.000$) are 100% mathematically sound. When implementing overlapping codes with **$b_a \ge 2$** (e.g. `RM(2,7)` / `RM(2,8)` with $b_a = 2$), Line 11 **must** use the repaired bucket shift $s_a = \sum_{r=1}^{2b_a} v_{a,r}$ (and simultaneous $\hat y^{(i)}_\ell$) from Section 2.5 above, NOT the buggy `sum(x+y)` formula in Line 03 line 174!
2. **Line 13 (Breaking $\tau \ge 2 + 2R$):** The **unconditional** $Z$-checked ceiling is **`0.016342`** (Line 03 Thm 2+3, 100% solid). Do **not** cite `0.015412` as an unconditional barrier for all irreducible $Z$-checked codes — it holds only under $\dim(Z_1^{\star 2}) \ge 2\dim(Z_1)$ (e.g., $\dim(\mathrm{Stab}(Z_1^{\star 2})) = 1$ at large $r$).
3. **Line 02 Certificates A & B (`0.0133879736`):** Ready for immediate ledger carding (once any Wave 2 stronger record is compared) — zero dependencies outside `S41807`, 100% exact `Fraction` and independent $2^{29}$ C++ verification passed.
