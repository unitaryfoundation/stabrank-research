# Round 66 — Wave 3, Line 34: Independent Referee #2 Audit of Line 31's Three All-Time $c_T$ World Records

**Date:** 2026-11-27  
**Audited Target:**
- Report: [`31-pushing-punctured-glue-and-noncyclic-triorthogonal-past-014.md`](file:///Users/farrokhlabib/Documents/github/stabrank-research/attacks/round66-exponent-push/31-pushing-punctured-glue-and-noncyclic-triorthogonal-past-014.md)
- Verifier: [`verify_line31.py`](file:///Users/farrokhlabib/Documents/github/stabrank-research/attacks/round66-exponent-push/verify_line31.py)
- References Checked: `ledger/cards/S41804`–`S41809`, Line 01, Line 02 (`Thm 1, 4, 6`), Line 11 (`Thm A–D`), Line 12 (`Prop 2.1`, `Thm 5.2`). *(100% independent of Line 33 / Referee #1 — `33-*` was never accessed.)*

---

## 1. Executive Verdict & Component Verdict Table

**HEADLINE VERDICT: ALL THREE NEW ALL-TIME CERTIFIED EXACT-RATIONAL $c_T$ WORLD RECORDS STAND (100% PASS).**

Every algebraic proof and exact-rational inequality underlying **Certificates 1, 2, and 3**, **Theorem 1** (Joint-Permuted Punctured-Glue & 1D Convex-Endpoint Saddle-Point Theorem), **Theorem 2** (Exact Single-Orbit $F_3 \sqcup \{x^*\}$ Exclusion at $p = 9$), **Theorem 5** (`QC4_72`), and **`C_[120,26]`** was re-derived from first principles and independently re-verified with brand-new exact `Fraction` and zero-algebra $2^{29}$ verification code. Zero bugs, zero edge-case failures, and zero discrepancies were found in any of the three world-record certificates.

For **Theorems 3 & 4** and **`verify_line31.py`**, the verdict is **PASS WITH MINOR FIXES**: the algebraic obstructions and inequalities are 100% mathematically sound (we also supply a 3-line proof of an implicit linear-independence step in Theorem 3(1)), **but** our high-precision golden-section re-optimization caught **downward truncation / coarse-grid kink understatements** ($5 \times 10^{-8}$ to $3.8 \times 10^{-6}$) in several uncertified floating-point ceiling decimals reported in Theorems 3 & 4 (none of which affect any qualitative conclusion or any certified lower bound).

| Component | Claimed Result | Verdict | Key Independent Audit Finding |
|---|---|---|---|
| **Cert 1** (`S41807` verbatim, 8-div, $p=4$) | $c_T \ge \frac{394{,}969{,}618{,}368}{29{,}389{,}606{,}063{,}177} = 0.013439091954\ldots$ | **PASS** | 100% independent exact `Fraction` check (direct $4q$-power without $U_W$); strict margin below $c_\infty = 0.013439160543$. *(Prose gap recovery is `92.2%`, not `93.2%`, after Thm 4(2) fix.)* |
| **Cert 2** (Mod-2 triorth, $p=7<8$) | $c_T \ge \frac{792{,}932{,}668{,}080}{58{,}938{,}539{,}436{,}997} = 0.013453551372\ldots$ | **PASS** | 100% independent exact `Fraction` check; exact tiling $224\text{M}\,\mathrm{Rep}_2 + 7\text{M}\,\mathrm{RM}(1,4)$; universal full rank ($7<8$); strict margin below $c_\infty = 0.013453598471$. |
| **Cert 3** (ALL-TIME, Mod-2, $p=9$, $\mathcal G_9$) | $c_T \ge \frac{145{,}521{,}018{,}466}{10{,}809{,}760{,}770{,}219} = 0.013462001756\ldots$ | **PASS** | 100% independent zero-algebra $2^{29}$ check of all 68 entries of $N^{F_3\sqcup\{x^*\}}(w,t)$ + exact `Fraction` 25-box check; strict margin below $c_\infty = 0.013462100270$. |
| **Theorem 1** (Joint-Permuted 1D Saddle-Point) | Deterministic dim/divisibility + exact $S_{\mathrm{joint}}(N)$ + $(pN+1)^2 2^{N\Gamma}$ bound | **PASS** | Re-derived every step incl. endpoints $W \in \{0, pN\}$, convexity on $[0, a_1]$ & $[a_{J-1}, 1]$; verified end-to-end by brute-forcing all $24$ perms in $S_4$ and all $720$ perms in $S_6$ (0 discrepancy). |
| **Theorem 2** (Single-Orbit $F_3 \sqcup \{x^*\}$ Exclusion) | $|\mathrm{Bad}_9| = 22{,}677{,}120$, single $\mathrm{AGL}(7,2)$-orbit, exact algebraic closed form | **PASS** | Self-contained MacWilliams + 3-flat proof airtight; zero-algebra $2^{29}$ evaluation on two orbit reps $x^*=(0,e_0)$ and $(7,e_3)$ matches `exact_f3_plus1_table()` on all 68 entries. |
| **Theorem 3** (`RM(2,8)` $t_{\max} \le 21$ & No-Go) | $t_{\max} \le \lfloor 2032/95 \rfloor = 21 \implies s \ge 214$, rate-limited monotonicity | **PASS WITH MINOR FIXES** | Algebraic core 100% confirmed via Delsarte–Goethals $q$-Krawtchouk; **Fix:** $\alpha = 214/37$ ceiling is **`0.01344583`** $\to$ round up to **`0.013446`** (not `0.013445`, still $< 0.013448$); `RM(3,10)` cap is `0.01309912` $\to$ `0.013100` (not `0.013098`); `C(RM(1,4), G_24)` is `0.01328499` $\to$ `0.013285`; clarify sequential PG scope. |
| **Theorem 4** (`RM(2,7)` Two-Tier Ceilings) | Unconditional & block-averaged collision-wall oracle ceilings | **PASS WITH MINOR FIXES** | Both algebraic proofs 100% airtight; **Fix:** coarse-grid kink understatements in floating-point upper bounds: Tier 1 8-div `0.01356762` (not `0.01356384`), Mod-2 `0.01361232` (not `0.01361227`); Tier 2 8-div `0.01344343` (not `0.01344288`), Mod-2 `0.01349596` at $p=7$ (not `0.01349590`) and `0.01348249` at $p=9$ (not `0.01348209`). |
| **Theorem 5** (`QC4_72`) & **`C_[120,26]`** | `QC4_72` $[72,19,8]$, $c_T \ge \frac{25{,}894{,}225}{1{,}961{,}587{,}178}$; `C_[120,26]` $d^\perp=6, B_6=2240$ | **PASS** | Independently verified full $2^{19}$ WE, MacWilliams $B_4=234$, mod-8 Clifford cancellation, and exact cert on `QC4_72`; independently verified full $2^{26}$ WE, $d_{\min}=24$, non-mod-4, $B_6=2240$, $c \approx 0.01324985$ on `C_[120,26]`. |
| **`verify_line31.py`** | Exact-rational & algebraic verification suite | **PASS WITH MINOR FIXES** | Passes via `run_capped.py` in **3.56s**, peak RSS **0.08 GiB**, exit 0; zero floats in all certified bounds. **Fix:** hardcoded unverified print string `c <= 0.013445` at line 877 (should be `0.013446`); Check 4a tests only the GF polynomial step; docstring lists "Check 7" separately though embedded in lines 343–348. |

---

## 2. First-Principles Audit of Theorem 1 (Joint-Permuted Punctured-Glue & 1D Saddle-Point)

### 2.1 Deterministic Dimension, Divisibility, and Eligibility for `S41807` / Line 02 Thm 4
Re-derived from scratch for any inner code $C \subseteq \mathbb F_2^L$ with $1 \le p < d(C)$, nonempty $S_p$-invariant full-rank family $\mathcal G_p$, outer code $B_0 = \bigoplus_m B_{\mathrm{base}, m}^{\oplus k_m} \subseteq \mathbb F_2^{pN}$, and $B = \pi(B_0)$ ($\pi \in S_{pN}$):

1. **Deterministic Dimension:** Every $P^{(c)} \in \mathcal G_p$ has surjective $\mathrm{ev}_{P^{(c)}} : C \to \mathbb F_2^p$, so $\mathrm{ev}_P : C^N \to \mathbb F_2^{pN}$ is surjective with kernel of dimension $N(r_C - p)$, whence $\dim(\mathrm{ev}_P^{-1}(B)) = N(r_C - p) + \dim(B_0)$. If $\Phi(\tilde u_1, \dots, \tilde u_N) = 0$, then $|\tilde u_c| \le p < d(C)$ for all $c$, forcing $\tilde u_c = 0$; hence $\Phi$ is injective on $C^N$ and $\dim(\mathcal C_p) = N(r_C - p) + \dim(B_0)$ deterministically for **every** $(\pi, \{P^{(c)}\})$. For `RM(2,7)`, $d(\mathrm{RM}(2,7)) = 32 > p \in \{4, 7, 9\}$.
2. **8-Divisibility (Cert 1, `S41807` verbatim):** For $z = \Phi(\tilde u) \in \mathcal C_p$ with boundary $b = \mathrm{ev}_P(\tilde u) = \pi(b_0) \in B$, disjointness $[L] = S^{(c)} \sqcup P^{(c)}$ gives $|z| = \sum_{c=1}^N |\tilde u_c| - |b|$. Since coordinate permutation $\pi \in S_{pN}$ preserves Hamming weight ($|b| = |b_0|$) and direct sums add Hamming weights, $8 \mid |z|$ whenever $C$ and every $B_{\mathrm{base}, m}$ are 8-divisible. All weights $b_a \in \{1, 2\}$ are strictly positive integers, so `S41807` applies **verbatim** to the single finite code $\mathcal C_p^* \subseteq \mathbb F_2^{N_0 s}$ with $K_{\mathrm{tot}} = N_0 K_{\mathrm{blk}}$, $T_{0,\mathrm{tot}} = 2 K_{\mathrm{tot}} + N_0 s = N_0 T_{0,\mathrm{blk}}$, and invariant $\tau = T_{0,\mathrm{blk}}/K_{\mathrm{blk}}$, $R = I_{\mathrm{lb}}/K_{\mathrm{blk}}$.
3. **Mod-2 Self-Triorthogonality (Certs 2–3, Line 02 Thm 4):** For any $z^{(1)}, z^{(2)}, z^{(3)} \in \mathcal C_p$ (including repeated entries),
   $$|z^{(1)} \wedge z^{(2)} \wedge z^{(3)}| = \sum_{c=1}^N |\tilde u_c^{(1)} \wedge \tilde u_c^{(2)} \wedge \tilde u_c^{(3)}| - |b^{(1)} \wedge b^{(2)} \wedge b^{(3)}| \equiv 0 \pmod 2,$$
   because $\pi(b_0^{(1)}) \wedge \pi(b_0^{(2)}) \wedge \pi(b_0^{(3)}) = \pi(b_0^{(1)} \wedge b_0^{(2)} \wedge b_0^{(3)})$ preserves triple-intersection weight, $\mathrm{Rep}_2 = \{(0,0), (1,1)\}$ has even triple weights, and 8-divisibility of `RM(2,7)` and `RM(1,4)` implies mod-2 self-triorthogonality. All weights $b_a \in \{1, 2\}$ are strictly positive, satisfying every hypothesis of Line 02 Theorem 4.

### 2.2 Exact Walsh–Hadamard Expectation & True End-to-End Brute-Force Check
- **$S_p$-invariance:** Because $\mathcal G_p$ is closed under $S_p$ and $S^{(c)} = [L] \setminus P^{(c)}$ is order-independent, $M_{\sigma(y)}^{(P, D)}(q_0) = M_y^{(\sigma^{-1}(P), D)}(q_0)$, so $\overline M_y(q_0) := \mathbb E_{P, D}[M_y^{(P, D)}(q_0)]$ depends only on $t = |y|$.
- **Krawtchouk argument-order audit:** For $|s| = k$, $\sum_{|y|=t} (-1)^{s \cdot y} = \sum_{j=0}^t (-1)^j \binom{k}{j} \binom{p-k}{t-j} = K_t(k; p)$. Both Line 31's statement and `verify_line31.py` line 381 (`krawtchouk(t, k, p)`) use the **exact correct argument order** (verified: $k=0 \implies \widehat f_0 = \sum_{t=0}^p \binom{p}{t} \overline M_t$).
- **Joint-permutation identity:** Since $(\pi(B_0))^\perp = \pi(B_0^\perp)$ and $S_{pN}$ acts transitively on weight-$W$ vectors in $\mathbb F_2^{pN}$, linearity of expectation over $\pi \in S_{pN}$ gives $\mathbb E_{\pi, P, D}[M_{\mathcal C_p, D}(q_0)] = 2^{\dim(B_0) - pN}\widehat f_0^N S_{\mathrm{joint}}(N)$ with $S_{\mathrm{joint}}(N) = \sum_{W=0}^{pN} \frac{C_W(B_0^\perp)}{\binom{pN}{W}} [z^W] F(z)^N$.
- **Independent End-to-End Brute-Force Audit (stronger than Check 4a):** Whereas `verify_line31.py` Check 4a only verified $[z^W] F(z)^N = \sum_{|s|=W} \prod_c \phi(|s_c|)$, we wrote an independent exact `Fraction` test constructing actual punctured-glue codes $\mathcal C_p = \Phi(\mathrm{ev}_P^{-1}(\pi(B_0)))$ and enumerating **every** $\pi \in S_{pN}$, **every** $P^{(c)} \in \mathcal G_p$, and **every** $D^{(c)}$:
  1. *Test 1A (`RM(1,3)` $[8,4,4]$, $N=2, p=2, s_1=2$, $q_0 = 3/4$, $B_0 = \mathrm{Rep}_2^{\oplus 2}$, all $4! = 24$ permutations):* Literal codeword enumeration verified deterministic $\dim(\mathcal C_2) = 6$, and exact brute-force expectation matched Theorem 1(2) at $\frac{165{,}295{,}154{,}590{,}729}{27{,}487{,}790{,}694{,}400}$ with **0 exact `Fraction` discrepancy**.
  2. *Test 1B (Custom $[10, 4, 4]$ code with $d^\perp = 2$ and non-trivial rank-deficient 2-set exclusion $|\mathcal G_2| = 86 < 90$, $N=3, p=2, s_1=3$, $q_0 = 2/3$, non-uniform mixed $B_0 = \mathrm{Rep}_2 \oplus \mathrm{Rep}_4$, all $6! = 720$ permutations):* Exact brute-force expectation over all $720$ permutations matched Theorem 1(2) with **0 exact `Fraction` discrepancy**.

### 2.3 Exact Finite-$N$ Convex-Endpoint Saddle-Point Upper Bound Audit
Re-verified every inequality and edge case ($W = 0$, $W = pN$, boundary intervals $[0, a_1]$ and $[a_{J-1}, 1]$):
1. **Binomial lower bound $\binom{M}{W} \ge \frac{1}{M+1} 2^{M H_2(W/M)}$ ($M := pN$):** Exact at $W \in \{0, M\}$ ($1 \ge \frac{1}{M+1}$). For $1 \le W \le M - 1$, $p_k = \binom{M}{k}\alpha^k (1-\alpha)^{M-k}$ obeys $p_{k+1}/p_k = \frac{(M-k)W}{(k+1)(M-W)}$, which is $> 1$ for $k \le W - 1$ and $< 1$ for $k \ge W$, so $p_W$ is the unique maximum and $1 = \sum_{k=0}^M p_k \le (M+1) p_W = (M+1)\binom{M}{W} 2^{-M H_2(\alpha)}$.
2. **Outer dual bound:** Since $W_{B_0^\perp}(t) = \prod_m W_m(t)^{k_m}$ has nonnegative coefficients, $C_W(B_0^\perp) \le W_{B_0^\perp}(t_j) t_j^{-W}$ for all $t_j > 0$ and all $W \in \{0, \dots, M\}$. For pure $\mathrm{Rep}_2^{\oplus (M/2)}$ ($2 \mid M$), $C_W = 0$ for odd $W$, and for even $W = 2r$ with $\alpha = W/M = r/(M/2)$, $C_{2r} = \binom{M/2}{r} \le 2^{\frac{M}{2} H_2(\alpha)}$ holds identically at $r \in \{0, M/2\}$ and by $1 = (\alpha + 1 - \alpha)^{M/2} \ge \binom{M/2}{r} \alpha^r (1-\alpha)^{M/2 - r}$ for $1 \le r \le M/2 - 1$.
3. **Generating-function bound:** Because $\widehat f_k > 0$ for all $k = 0, \dots, p$ (explicitly verified in all 3 certs), $[z^W] F(z)^N \le F(z_j)^N z_j^{-W}$ for all $z_j > 0$ and all $W \in \{0, \dots, M\}$.
4. **Strict convexity & endpoint maximization on $[a_j, a_{j+1}]$:** On $(0, 1)$, $(-H_2)''(\alpha) = \frac{1}{(\ln 2)\alpha(1-\alpha)} > 0$, and $H_2$ is continuous on $[0, 1]$ with $H_2(0) = H_2(1) = 0$. Therefore both $g_j(\alpha)$ and $g_j^{\mathrm{Rep}_2}(\alpha)$ are continuous on $[a_j, a_{j+1}]$ and smooth with strictly positive second derivative on $(a_j, a_{j+1})$, precluding any interior maximum — including on the boundary boxes $[0, a_1]$ and $[a_{J-1}, 1]$.
5. **Summation & deterministic cancellation:** Summing $(M+1) 2^{N \Gamma}$ over all $M + 1$ indices $W \in \{0, \dots, M\}$ gives $S_{\mathrm{joint}}(N) \le (pN + 1)^2 2^{N \Gamma}$. By the first-moment method, there exists a deterministic $(\pi^*, P^*, D^*)$ with $M_{\mathcal C_p^*, D^*}(q_0) \le 2^{\dim(B_0) - pN}\widehat f_0^N (pN+1)^2 2^{N \Gamma}$. Subtracting $\log_2 M$ from $\dim(\mathcal C_p^*) = N(r_C - p) + \dim(B_0)$ cancels $\dim(B_0) - pN$ identically, leaving $I_{\mathrm{blk}}(\mathcal C_p^*, D^*; q_0) \ge r_C - \log_2 \widehat f_0 - \Gamma - \frac{2\log_2(pN+1)}{N}$. Moreover, because $q_0 > 2^{-\lambda}$ strictly (and $b_a \ge 1, \dim \mathcal C_p^* \ge 1$), $I(\mathcal C_p^*, D^*; 2^{-\lambda}) > N I_{\mathrm{blk}}(\mathcal C_p^*, D^*; q_0)$ strictly, fulfilling `S41807`'s strict $I' < I$ requirement.

*(Minor typographical note: Theorem 1 uses $M$ for the number of base code types in the statement and $M := pN$ in line 91 of the proof; harmless, easy editorial fix.)*

---

## 3. First-Principles Audit of Theorem 2 (Exact Single-Orbit $F_3 \sqcup \{x^*\}$ Exclusion at $p = 9$)

### 3.1 Surjectivity Characterization & Single-Orbit Proof
Independently verified every link:
1. $\mathrm{ev}_P : \mathrm{RM}(2, 7) \to \mathbb F_2^9$ fails to be surjective $\iff$ $\exists 0 \ne y \in \mathrm{RM}(2, 7)^\perp = \mathrm{RM}(4, 7)$ with $\mathrm{supp}(y) \subseteq P$.
2. Exact MacWilliams transform of our independently evaluated `RM(2, 7)` weight enumerator gives:
   $$B_0 = 1,\qquad B_1 = B_2 = B_3 = B_4 = B_5 = B_6 = B_7 = 0,\qquad B_8 = 188{,}976,\qquad B_9 = 0,\qquad B_{10} = 0.$$
   (In fact $B_9 = 0$ also follows trivially from $\mathbf 1_{128} \in \mathrm{RM}(2, 7)$ forcing all dual weights even.)
3. Every 3-flat $F_3 \subset \mathbb F_2^7$ is cut out by 4 independent affine linear forms, so $\mathbf 1_{F_3} \in \mathrm{RM}(4, 7)$ has weight 8. The exact number of 3-flats in $\mathbb F_2^7$ is $2^{7-3} \begin{bmatrix} 7 \\ 3 \end{bmatrix}_2 = 16 \cdot \frac{127 \cdot 63 \cdot 31}{7 \cdot 3 \cdot 1} = 188{,}976 = B_8$. Hence the weight-8 codewords of $\mathrm{RM}(4, 7)$ are **precisely** the 3-flat indicators.
4. Any two distinct 3-flats meet in an affine subspace of dimension $\le 2$ (size $\le 4$), so $|F_3 \cup F_3'| \ge 8 + 8 - 4 = 12 > 9$. Thus every rank-deficient 9-subset decomposes uniquely as $P = F_3 \sqcup \{x^*\}$ ($x^* \notin F_3$, $120$ choices), giving $|\mathrm{Bad}_9| = 188{,}976 \times 120 = 22{,}677{,}120$ out of $\binom{128}{9} = 19{,}062{,}675{,}415{,}040$.
5. Mapping any origin $p_0 \in F_3 \mapsto 0$, a basis of $F_3 - p_0$ to $(e_1, e_2, e_3)$, and $x^* - p_0 \mapsto e_4$ produces an element of $\mathrm{AGL}(7, 2) \subseteq \mathrm{Aut}(\mathrm{RM}(2, 7))$, proving $\mathrm{Bad}_9$ is a **single $\mathrm{AGL}(7, 2)$-orbit**.
6. Therefore $\mathcal G_9$ (all ordered 9-tuples whose underlying 9-set is outside $\mathrm{Bad}_9$) is nonempty, $S_9$-invariant, and universally full-rank ($\dim \mathcal C_9 = 20 N + \dim B_0$ deterministically for every realization), and the exact subtraction identity for $\overline M_t^{\mathrm{good}}(q_0)$ holds without approximation.

### 3.2 Zero-Algebra Independent Verification of $N^{F_3 \sqcup \{x^*\}}(w, t)$
Rather than reusing Line 31's $\mathrm{GL}(3, 2)$ orbit reduction or $g'(y) = g(y) \oplus a_0(y) a_1(y) \oplus \ell_0 \ell_1$ shift, we wrote a **zero-algebra** direct evaluation over all $2^{18} = 262{,}144$ triples $(q, \ell, B)$ on $\mathbb F_2^3 \times \mathbb F_2^4$ (exact deduplication of the 17-tuples $(w_0(0), \dots, w_0(15), f_0(x^*))$ to 1,784 profiles for $x^* = (0, e_0)$ and 3,502 profiles for $x^* = (7, e_3)$), crossed with all $2^{11} = 2048$ explicit functions $g \in \mathrm{RM}(2, 4)$ (summing to all $2^{29} = 536{,}870{,}912$ codewords in 0.4s):
- Exact $2^{29}$ tables for $x^* = (0, e_0)$ and $x^* = (7, e_3)$ matched **entry-for-entry** (confirming orbit invariance).
- Matched `verify_line31.exact_f3_plus1_table()` on **all 68 nonzero $(w, t)$ entries** with **0 discrepancy**.
- Its marginal $\sum_t N^{P_0}(w, t)$ matched `rm2_weights(7)` identically on all 9 nonzero weights (simultaneously giving a direct $2^{29}$ proof of `rm2_weights(7)`!).
- Confirmed $\overline M_t^{\mathrm{good}}(1) = 2^{20}$ identically for every $t \in \{0, \dots, 9\}$.

---

## 4. Independent Exact `Fraction` Re-Derivation of Certificates 1, 2, 3

Using our own independently computed `we27`, our own zero-algebra `tab_01`, brute-force verified `RM(1,4)^perp = RM(2,4)` weight enumerator $\{0:1, 4:140, 6:448, 8:870, 10:448, 12:140, 16:1\}$, our own rational upper bounds `um_own` and `B_own`, and direct $4q$-power verification on Cert 1 (eliminating `U_W`), we independently re-certified all three exact rational bounds (plus verified every certificate lies strictly below its true $N \to \infty$ saddle-point limit $c_\infty$):

| Certificate | Exact Certified $c_T$ Lower Bound | Decimal | Exact $\log_2 \widehat f_0$ vs Cert | Exact $\Gamma$ vs Cert | True $c_\infty$ (at cert $u$) | Margin $c_\infty - c_{\mathrm{cert}}$ |
|---|---|---|---|---|---|---|
| **Cert 1** (`S41807`, $p=4$, $\mathrm{RM}(1,4)$) | $\frac{394{,}969{,}618{,}368}{29{,}389{,}606{,}063{,}177}$ | `0.013439091954` | `3.5963047` $< 3.59632$ | `0.0068664` $< 0.00697$ | `0.013439160543` | $+6.86 \times 10^{-8} > 0$ |
| **Cert 2** (Mod-2, $p=7$, $\frac{4}{5}\mathrm{Rep}_2 + \frac{1}{5}\mathrm{RM}(1,4)$) | $\frac{792{,}932{,}668{,}080}{58{,}938{,}539{,}436{,}997}$ | `0.013453551372` | `4.1239338` $< 4.12395$ | `0.0347368` $< 0.03480$ | `0.013453598471` | $+4.71 \times 10^{-8} > 0$ |
| **Cert 3** (Mod-2, $p=9$, $\mathrm{Rep}_2$, $\mathcal G_9$) | $\frac{145{,}521{,}018{,}466}{10{,}809{,}760{,}770{,}219}$ | `0.013462001756` | `4.6067021` $< 4.60672$ | `0.0340740` $< 0.03422$ | `0.013462100270` | $+9.85 \times 10^{-8} > 0$ |

All box partitions cover $[0, 1]$ contiguously without gaps, all finite-$N_0$ divisibilities ($16 \mid 4 N_0$, $80 \mid 7 N_0$, $2 \mid 9 N_0$) and polynomial-factor checks ($(p N_0 + 1)^2 < 2^{80}$) pass, all Pythagorean identities $u^2 + v^2 = 1$ and $2^{-\lambda} < q_0$ pass in exact integer arithmetic, and all admissibility conditions $0 < v / (1 + u - R_{\mathrm{lb}}) < 1$ pass.

*(Minor note on unrounded $p=9$ prose: Line 31 line 26 quotes `0.0134620676` while line 146 quotes `0.0134620445`; our independent exact saddle-point evaluation gives `0.0134621003` at Cert 3's $u = 10160/17729$ and `0.0134621147` at optimal $u = 0.573078, s_1 = 32$. We also independently verified `Cap P_9 = {0, 1, 2, 4, 8, 16, 32, 64, 127}` has 0 coplanar 4-tuples and full rank 9 in `RM(2,7)`.)*

---

## 5. Audit of Theorems 3, 4, 5, `C_[120,26]`, and `verify_line31.py`

### 5.1 Theorem 3 (`RM(2,8)` $t_{\max} \le 21$ & Rate-Limited No-Go) — PASS WITH MINOR FIXES
- **Algebraic proof confirmed from first principles:**
  1. *Implicit linear-independence check closed:* In Theorem B on `RM(2,8)`, let $m_1, \dots, m_{2t} \in \Lambda^3(\mathbb F_2^8)$ be the degree-3 leading terms of the $2t$ lifts $c^{(u)} \in \mathrm{RM}(3,8)$, and let $\tilde m_1, \dots, \tilde m_{2t}$ be their invertible triangular Gram–Schmidt combinations whose $A(\beta)$-Gram matrix is block-diagonal with blocks $\langle h_i, \beta \rangle \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$ ($h_i \in \Lambda^2(\mathbb F_2^8)^* \setminus \{0\}$, vanishing on $\mathrm{RM}(1,8)$ since $\deg \le 7$). Any nontrivial linear relation $\sum_i (\tilde\lambda_i \tilde m_{2i-1} + \tilde\mu_i \tilde m_{2i}) = 0$ with (say) $\tilde\lambda_k = 1$ yields $0 = A(\beta)(0, \tilde m_{2k}) = \langle h_k, \beta \rangle$ for all $\beta \in \Lambda^2(\mathbb F_2^8)$, contradicting $h_k \neq 0$. Thus $W = \mathrm{span}\{m_1, \dots, m_{2t}\}$ is **automatically** $2t$-dimensional!
  2. *Independent Delsarte–Goethals closed-form check:* Using Delsarte–Goethals (1975, Thm 4) $q$-Krawtchouk polynomials ($b = 4, m = 4, c = 128$) independently of `verify_line31.py`'s recursive rank-extension method, we confirmed the exact alternating rank counts $\{0:1, 2:10795, 4:5622036, 6:149920960, 8:112881664\}$ and the exact probabilities $\Pr_{\mathrm{rk}(\beta)=8}[\langle h, \beta \rangle = 1] = (64/127,\; 1968/3937,\; 13780/27559,\; 13779/27559)$ across the 4 nonzero $\mathrm{GL}(8,2)$-orbits, with exact maximum $64/127$.
  3. Independently confirmed $\mathrm{rank}(A(\beta)) = (20, 32, 40, 48)$ on $\Lambda^3(\mathbb F_2^8)$ via direct exterior product $M_1 \wedge M_2 \wedge \beta$, yielding $\frac{64}{127} t \ge 2t - 32 \implies t \le \frac{2032}{95} = 21.38947\ldots \implies t \le 21 \implies s \ge 214$.
  4. Independently confirmed in closed form Line 31's correction of Line 11's Schur-square dimension: $d_2(\mathrm{Tensor}[128, 31, 8]) = 16 \cdot 4 + 11 \cdot 3 = \mathbf{97}$ (not 85) and $d_2(C(\mathrm{RM}(1,4), G_{24})) = 16 \cdot 12 + 11 \cdot 11 = \mathbf{313}$ (both zero slack $\Delta = 0$).
- **Minor fixes required:**
  1. **Downward truncation of upper-bound decimals:** At $\alpha = 214/37$, exact golden-section maximization of Line 11 Theorem D gives $c_{\max}(214/37) = \mathbf{0.0134458298}$ (at $u = 0.55640850$) — strictly above `0.013445`! An upper bound must be rounded UP to **`0.013446`** (`0.01344583 < 0.013446 < 0.01344776` Line 11 Cert 2). Similarly, the integer-weight MacWilliams + dimension supremum is **`0.01309912`** for `RM(3,10)` at $p=0$ (`0.01302352` at $p=15$) — round up to **`0.013100`** (`0.013024`) instead of `0.013098` (`0.013022`) — and **`0.01328499`** for `C(RM(1,4), G_24)` at $p=0$ — round up to **`0.013285`** instead of `0.013284` (`p=7` is `0.01320397` $\le 0.013204$, fine).
  2. **Scope wording:** Theorem 3(2)'s monotonicity $\frac{d}{dp}\alpha(p) > 0$ proves that Punctured-Glue strictly degrades the **rate-limited ceiling** (Theorem D / Int-MW+Dim cap) whenever $\rho_C < 1 - \rho_B$. In the executive summary (line 30), "(even combined with Punctured-Glue!)" for `RM(2,8)` rigorously covers *sequential* Punctured-Glue on a Theorem-B-compressed `RM(2,8)` block (simultaneous intra-block Theorem B + Punctured-Glue on a shortened code $C_0(P)$ is outside Theorem 3(1)'s hypothesis and should be distinguished). Also clarify why Table line 182 lists `0.012468` for `RM(2,8)` ($t=10$) vs Line 11's `0.012663` (different weight choice $b$).

### 5.2 Theorem 4 (`RM(2,7)` Two-Tier Punctured-Glue Ceilings) — PASS WITH MINOR FIXES
- **Both algebraic proofs are 100% airtight:**
  - *Tier 1 (Unconditional):* $\mathcal C_p \subseteq \bigoplus_{c=1}^N C|_{S^{(c)}}$, Subcode Monotonicity (Line 02 Thm 1(3)), bijection $C \xrightarrow{\sim} C|_{S^{(c)}}$ ($p < d(C)$), Primal Transitive Jensen (Line 02 Thm 6(1)), concavity of $K \mapsto I_{\mathrm{TJ}}^C(K; q)$ (negative log-sum-exp), Schur-optimal piecewise-linear integer MacWilliams bound (valid even for non-integer block averages $K = \frac{1}{N}\sum_c K_c$), Liu's (2010) 8-divisible rate ceiling $\rho_B \le 5/16$, and Line 12 Prop. 2.1's mod-2 ceiling $\rho_B \le 1/2$. We also verified $K < s$ and $p \in \{21, \dots, 31\}$ are strictly suboptimal.
  - *Tier 2 (Block-averaged oracle collision wall):* Dropping $b \ne 0$ gives $\mathbb E_{P,D}[M] \ge \overline M_0^N$, and dropping $s \ne 0$ (valid whenever $\widehat f_k \ge 0$, which we checked at all $p \le 14$) gives $\mathbb E_{P,D}[M] \ge 2^{\dim B - pN}\widehat f_0^N$. We also verified $b_a \in \{2, 3\}$ peaks strictly lower (`0.0133599` 8-div / `0.0134283` mod-2).
- **Minor fix required (coarse-grid kink understatement of floating-point ceilings):**
  Because both $\min(r_{\mathrm{blk}}, I_{\mathrm{TJ}}, I_{\mathrm{MW}}^{\mathbb Z})$ and $\min(I_{\mathrm{dual}}, I_{\mathrm{prim}})$ achieve their maxima at sharp kinks in $u$, Line 31's numerical sweep missed the true kink peaks slightly. Exact golden-section ceilings (rounded UP):

| Theorem 4 Ceiling | Line 31 Reported | Exact Golden-Section Supremum | Corrected Upper Bound |
|---|---|---|---|
| Tier 1 Unconditional, 8-div ($\rho_B \le 5/16$, $p=5$) | `0.01356384` | `0.0135676116` ($K=215, u=0.573157$) | **`0.01356762`** |
| Tier 1 Unconditional, Mod-2 ($\rho_B \le 1/2$, $p=6$) | `0.01361227` | `0.0136123129` ($K=208.82, u=0.5866$) | **`0.01361232`** |
| Tier 2 Oracle, 8-div ($\rho_B \le 5/16$, $p=4$) | `0.01344288` | `0.0134434201` ($s_1=32, u=0.572171$) | **`0.01344343`** |
| Tier 2 Oracle, Mod-2 ($\rho_B \le 1/2$, $p=7$) | `0.01349590` | `0.0134959524` ($s_1=27, u=0.572684$) | **`0.01349596`** |
| Tier 2 Oracle, Mod-2 ($\rho_B \le 1/2$, $p=9$) | `0.01348209` | `0.0134824828` ($s_1=32, u=0.573076$) | **`0.01348249`** |

All qualitative verdicts (`RM(2,7)` punctured-glue oracle ceiling $< 0.0135$, unconditional ceiling $< 0.01362$, impossible to reach `0.014`) remain 100% intact. With the corrected $p = 4$ oracle ceiling `0.01344342`, Cert 1 (`0.01343909`) captures **`92.2%`** (not `93.2%`) of the gap above `RM(2,7)` (`0.01338797`).

### 5.3 Theorem 5 (`QC4_72`) & Explicit Code `C_[120, 26]` — PASS
- **`QC4_72 = [72, 19, 8]`:** Reconstructed from scratch from $\mathbf 1_{72}$ and the 18 shifts of $(3527, 18139, 3023, 26201)$; verified dimension 19, mod-2 self-triorthogonality on all basis triples, exhaustive $2^{19}$ weight enumerator ($d_{\min} = 8$, all 4 even residues $\{0, 2, 4, 6\} \pmod 8$), exact MacWilliams dual weights $B_0..B_5 = [1, 0, 0, 0, 234, 0]$, direct mod-8 diagonal Clifford ($S, CZ$) cancellation on 500 random codewords, and exact `Fraction` bound $c_T \ge 25{,}894{,}225 / 1{,}961{,}587{,}178 = 0.0132006496\ldots > 287525/21796562 = 0.0131913005\ldots$ (`QC4_60`).
- **`C_[120, 26]`:** Reconstructed from scratch from `RM(2,7)` constrained by $[(0,1),(2,4),(3,6),(5,7)]$ on $F_3 = \{0..7\}$ (pairwise XORs $\{1, 6, 5, 2\}$ are all distinct, explaining $B_4 = 0$). Independently computed its **exact $2^{26}$ weight enumerator** (not checked in `verify_line31.py`): verified $\dim = 26$, $d_{\min} = 24$ (also proved in 2 lines from $d(\mathrm{RM}(2,7)) = 32$ and the explicit 5-flat $(1+x_5)(1+x_6)$), non-mod-4 weights, mod-2 self-triorthogonality, exact MacWilliams dual weights $B_0..B_6 = [1, 0, 0, 0, 0, 0, 2240]$ (matching $4 \times \frac{60 \cdot 56}{6} = 4 \times 560 = 2240$), and standalone $c \approx 0.01324985$.

### 5.4 Audit of `verify_line31.py` — PASS WITH MINOR FIXES
- **Execution:** `uv run --with numpy python -u scripts/run_capped.py --gib 1 --floor 10 attacks/round66-exponent-push/verify_line31.py` exits **0** in **3.56s** (peak RSS **0.08 GiB**).
- **Exactness:** Audited all uses of `float` via line-by-line inspection and grep: **zero** floating-point operations enter any certified bound (Certs 1–3, Check 5, Check 6a `QC4_72`). Check 4b uses `float64` matrix multiplication for integer dot products of length $\le 1984 \ll 2^{53}$ (IEEE-754 exact, though `int64` would be cleaner).
- **Minor fixes:** (1) Line 877 hardcodes the unverified truncated string `c <= 0.013445` (change to `0.013446` and optionally verify via exact arithmetic); (2) Check 4a checks only the GF coefficient step rather than end-to-end code construction (now independently verified above); (3) module docstring labels "Check 7" separately though those assertions live inside `verify_exact_saddle_cert` (lines 343–348), and Theorems 3b/4 floating-point ceilings are not checked in the script.

---

## 6. Sharpest Next Mathematical Move

Line 31 (now double-audited on Certs 1–3) closes the `RM(2,7)` punctured-glue track to within $1.4 \times 10^{-6}$ of `0.01346344` and proves that even an impossible zero-dual-penalty outer oracle on `RM(2,7)` cannot reach `0.0135`. Consequently, **no further optimization of punctured-glue on `RM(2,7)` can cross `0.014` (`S41810`)**. The single sharpest next move is to **leave `RM(2,7)` and $Z$-checked binary partial-swap codes altogether** and concentrate certification and algebraic search on non-$Z$-checked / higher-alphabet / shifted-crossing tracks (such as Wave 3's Ramond / ternary-Dicke / bent-function crossing programs), while applying the minor ceiling-decimal fixes above to Line 31 before ledger adoption of Certs 1–3.
