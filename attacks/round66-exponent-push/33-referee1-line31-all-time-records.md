# Round 66 — Wave 3, Line 33: Independent Adversarial Referee Audit #1 of Line 31's Three New All-Time $c_T$ World Records

**Date:** 2026-11-27  
**Role:** Independent `math-referee` (Referee #1)  
**Target Under Audit:**
- Report: [`attacks/round66-exponent-push/31-pushing-punctured-glue-and-noncyclic-triorthogonal-past-014.md`](file:///Users/farrokhlabib/Documents/github/stabrank-research/attacks/round66-exponent-push/31-pushing-punctured-glue-and-noncyclic-triorthogonal-past-014.md)
- Exact Verifier: [`attacks/round66-exponent-push/verify_line31.py`](file:///Users/farrokhlabib/Documents/github/stabrank-research/attacks/round66-exponent-push/verify_line31.py)
- Baselines & Dependencies Checked: `ledger/cards/S41804`–`S41809`, Line 01 (`Fact 2.3`), Line 02 (`Thm 1, 4, 6`), Line 11 (`Thm B, C, D`), Line 12 (`Prop 2.1`, `Thm 5.2`, `QC4_60`), and Double-Referee Audits Line 28 & Line 29.

---

## Executive Headline Verdict

**ALL THREE NEW ALL-TIME CERTIFIED EXACT-RATIONAL WORLD RECORDS ON $c_T$ (`Cert 1`, `Cert 2`, `Cert 3`), THEOREM 1 (JOINT-PERMUTED 1D EXACT SADDLE-POINT), THEOREM 2 (EXACT SINGLE-ORBIT $F_3 \sqcup \{x^*\}$ EXCLUSION AT $p = 9$), THEOREM 5 (`QC4_72` & $C_{[120, 26]}$), AND `verify_line31.py` STAND 100% IRONCLAD (`PASS`)!**

1. **Cert 1 — Pure `S41807` Verbatim (8-Divisible / Triply-Even, $p = 4$, joint $\mathrm{RM}(1,4)^{\oplus 20{,}000{,}000}$, $N_0 = 8\times 10^7$):**
   $$c_T \;\ge\; \frac{394{,}969{,}618{,}368}{29{,}389{,}606{,}063{,}177} \;=\; \mathbf{0.013439091953766\ldots} \qquad \text{\textbf{— PASS (100\% IRONCLAD)}}$$
2. **Cert 2 — Mod-2 Self-Triorthogonal ($p = 7 < d^\perp = 8$, joint $\frac{4}{5}\mathrm{Rep}_2 + \frac{1}{5}\mathrm{RM}(1,4)$, $N_0 = 8\times 10^7$, Line 02 `Thm 4`):**
   $$c_T \;\ge\; \frac{792{,}932{,}668{,}080}{58{,}938{,}539{,}436{,}997} \;=\; \mathbf{0.013453551371553\ldots} \qquad \text{\textbf{— PASS (100\% IRONCLAD)}}$$
3. **Cert 3 — ALL-TIME OVERALL WORLD RECORD (Mod-2 Self-Triorthogonal, $p = 9$, pure $\mathrm{Rep}_2$, $F_3 \sqcup \{x^*\}$ excluded, $N_0 = 8\times 10^7$, Line 02 `Thm 4`):**
   $$c_T \;\ge\; \frac{145{,}521{,}018{,}466}{10{,}809{,}760{,}770{,}219} \;=\; \mathbf{0.013462001755571\ldots} \qquad \text{\textbf{— PASS (100\% IRONCLAD)}}$$

**Non-Blocking Minor Issues Caught (None Affecting Any Exact Rational Record):**
1. **Decimal-truncation slip on all 3 records (CRITICAL FOR LEDGER FORMATTING!):** In the Master Summary Table, body (`= 0.0134...`), and proposed `## Attempts` entry, Line 31 printed **round-to-nearest** 10- and 12-digit decimals (`0.0134390920` / `0.013439091954`, `0.0134535514` / `0.013453551372`, `0.0134620018` / `0.013462001756`) which **overshoot** the exact certified rationals by $2.3\times 10^{-13}$ to $4.6\times 10^{-11}$! Strict truncations MUST be used whenever writing `$c_T \ge \dots$` or `...`:
   - Cert 1: **`0.0134390919`** (10-digit) / **`0.013439091953...`** (12-digit);
   - Cert 2: **`0.0134535513`** (10-digit) / **`0.013453551371...`** (12-digit);
   - Cert 3: **`0.0134620017`** (10-digit) / **`0.013462001755...`** (12-digit).
   *(By contrast, `QC4_72`'s `0.0132006496` IS strictly truncated: exact `0.0132006496017...`.)*
2. **Theorems 3, 3b, & 4 (`PASS WITH MINOR FIXES`):** All algebraic proofs are **100% sound**, and every qualitative verdict (`< 0.013448`, `< 0.0135`, `< 0.014`) stands, **but** 9 uncertified numerical ceiling values were slightly **understated** (by $4.3\times 10^{-8}$ to $3.77\times 10^{-6}$, mostly from coarse grids missing sharp piecewise kinks — notably Thm 4(1) 8-div `0.01356761` vs `0.01356384`, Thm 4(2) 8-div oracle `0.01344342` vs `0.01344288`, and Thm 3(1) `RM(2,8)` `0.01344583` vs `0.013445`). Minor statement clarifications are also recommended for Thm 3(1), Thm 3b, and Thm 4(2).

---

## Master Verdict Table

| Claim / Artifact | Verdict | Headline Audit Finding |
|---|---|---|
| **Cert 1** ($394969618368 / 29389606063177$) | **PASS** | **100% IRONCLAD** inside `S41807` verbatim (8-divisible). Independently verified from scratch with ZERO intermediate rounding across all 27 boxes. *(Fix rounded-up decimal `0.0134390920` $\to$ strict truncation `0.0134390919` / `0.013439091953...`; gap capture vs exact oracle `0.01344342` is `92.2%`, not `93.2%`.)* |
| **Cert 2** ($792932668080 / 58938539436997$) | **PASS** | **100% IRONCLAD** via Line 02 `Thm 4` ($p=7 < 8$, all $b_a \in \{1,2\}$). Independently verified across all 31 boxes at $10^{12}$ exact rational scale. *(Fix rounded-up decimal `0.0134535514` $\to$ strict truncation `0.0134535513` / `0.013453551371...`.)* |
| **Cert 3** ($145521018466 / 10809760770219$) | **PASS** | **100% IRONCLAD ALL-TIME RECORD** via Line 02 `Thm 4` + Thm 2 ($p=9$, $F_3 \sqcup \{x^*\}$ excluded). Independently verified with ZERO intermediate rounding across all 25 boxes. *(Fix rounded-up decimal `0.0134620018` $\to$ strict truncation `0.0134620017` / `0.013462001755...`; gap capture from `RM(2,7)` `0.01338797` to `0.01346344` is `98.094%`.)* |
| **Theorem 1** (Joint-Permuted & 1D Saddle-Point) | **PASS** | **100% PROVED.** Exact dimension, 8-divisibility, mod-2 triorthogonality, 1D GF identity, $(pN+1)^2$ finite-$N$ bound, and strict convexity all re-derived from scratch AND verified with **0 exact rational discrepancy** against unfactored brute force over all $\pi \in S_{pN}, P^{(c)} \in \mathcal G_p, D^{(c)}$. *(Minor: reuse of symbol $M$.)* |
| **Theorem 2** (Exact Single-Orbit $F_3 \sqcup \{x^*\}$ Excl.) | **PASS** | **100% PROVED.** Self-contained MacWilliams proof ($B_8 = 188{,}976$, $B_9 = 0$), unique $F_3 \sqcup \{x^*\}$ decomposition, $\mathrm{AGL}(7,2)$ transitivity, $S_9$-invariance, and $\mathbb F_2^3 \times \mathbb F_2^4$ closed form all re-derived line-by-line and validated with **0 exact discrepancy** against 100% brute force on `RM(2,4)`, `RM(2,5)`, `RM(2,6)` ($4.19\text{M}$ codewords) plus exact `RM(2,7)` marginals & 200k MC check! |
| **`verify_line31.py`** | **PASS** | Ran cleanly under `run_capped.py` (`3.59s`, `0.08 GiB` RSS, exit `0`). 100% zero floating-point operations in every certified inequality; all box endpoints & admissibility checks verified exact. *(3 tiny defensive hygiene suggestions below.)* |
| **Theorem 3 & 3b** (`RM(2,8)` $t_{\max} \le 21$, Rate-Limited No-Go) | **PASS WITH MINOR FIXES** | Algebraic proof of $t_{\max}(\mathrm{RM}(2,8)) \le 21$ is **100% AIRTIGHT** (independently confirmed via closed-form Delsarte–Goethals $q$-Krawtchouk $P_r(s)$ and verified even with inactive odd pairs). **Fixes:** exact `c_max(214/37) = 0.01344583` (not `<= 0.013445`); add 2-line $\dim W = 2t$ & full-code note; update 4 slightly understated Thm 3b numbers (`0.01309924`, `0.01302380`, `0.01328535`, `0.01320433`) and tighten Thm 3b prose. Confirmed `Tensor[128,31,8]` $d_2 = 97$ correction! |
| **Theorem 4** (`RM(2,7)` Two-Tier PG Ceilings) | **PASS WITH MINOR FIXES** | Both proofs (4(1) unconditional & 4(2) 4-line primal+dual oracle) are **100% AIRTIGHT** (plus $\mathcal C_p$ 8-div/triorth $\iff B$ is!). **Fixes:** update 4 slightly understated upper bounds missed at sharp kinks (`0.01356761` vs `0.01356384`; `0.01361231` vs `0.01361227`; `0.01344342` vs `0.01344288`; `0.01349595` vs `0.01349590`; `0.01348248` vs `0.01348209`), and explicitly state i.i.d. $(P^{(c)}, D^{(c)})$ in 4(2). |
| **Theorem 5** (`QC4_72`, $C_{[120,26]}$, `Cap P_9`) | **PASS** | `QC4_72 = [72, 19, 8]` independently rebuilt, passed **direct $\mathbb Z/8\mathbb Z$ unsigned & signed phase check**, exact cert $25894225/1961587178 = 0.013200649601\ldots$ verified. $C_{[120, 26]}$ verified $d^\perp = 6, B_6 = 2240$ and exact $d_{\min} = 24$ proved. `Cap P_9` verified 2-flat-free & rank $9/9$. |

---

## Section 1: Deep Adversarial Audit of Theorem 1 (Joint Permutation & 1D Saddle-Point) — `PASS`

### 1.1 Algebraic Soundness of Joint Permutation $B = \pi(B_0) \subseteq \mathbb F_2^{pN}$ (`Theorem 1(1)`)
We actively tried to break the transition from Line 11's $p$ separate codes $B_1, \dots, B_p \subseteq \mathbb F_2^N$ to Line 31's **single jointly permuted** code $B = \pi(B_0) \subseteq \mathbb F_2^{pN}$ ($\pi \in S_{pN}$), specifically checking the worst-case scenario where $\pi$ maps multiple coordinates of a single outer block (e.g. both coordinates of a $\mathrm{Rep}_2$ pair or multiple bits of $\mathrm{RM}(1,4)$) into the **same** inner block $c \in [N]$:

1. **Deterministic dimension (zero rank collapse):** Because every $P^{(c)} = (P^{(c)}_1, \dots, P^{(c)}_p) \in \mathcal G_p$ has surjective $\mathrm{ev}_{P^{(c)}} : C \to \mathbb F_2^p$, the product map $\mathrm{ev}_P : C^N \to (\mathbb F_2^p)^N \cong \mathbb F_2^{pN}$ is surjective with kernel $\bigoplus_{c=1}^N \ker(\mathrm{ev}_{P^{(c)}})$ of dimension $N(r_C - p)$. Hence $\widetilde{\mathcal C}_p := \mathrm{ev}_P^{-1}(\pi(B_0))$ ALWAYS has dimension $N(r_C - p) + \dim(B_0)$, completely independent of $\pi$ and $\{P^{(c)}\}$. Since $p < d(C)$, any $\tilde u = (\tilde u_1, \dots, \tilde u_N) \in \widetilde{\mathcal C}_p$ with $\Phi(\tilde u) = 0$ satisfies $|\tilde u_c| \le |P^{(c)}| = p < d(C) \implies \tilde u_c = 0$ for all $c$, so $\Phi$ is ALWAYS injective and
   $$\dim(\mathcal C_p) \;=\; N(r_C - p) + \dim(B_0)$$
   is **100% deterministic** for every $(\pi, \{P^{(c)}\})$.
2. **Exact 8-divisibility (Cert 1) & mod-2 self-triorthogonality (Certs 2 & 3):** Even when $\pi$ couples distinct puncture slots $(c, i)$ and $(c, j)$ inside the same block $c$, the coordinates $P^{(c)}_1, \dots, P^{(c)}_p$ are **distinct** and disjoint from $S^{(c)} = [L] \setminus P^{(c)}$, and the $pN$ coordinates of $\mathbb F_2^{pN}$ biject onto $\{(c, i) : c \in [N], i \in [p]\}$. Because coordinate permutations preserve Hamming weight and triple-intersection weight identically ($|\pi(x)| = |x|$ and $|\pi(x) \wedge \pi(y) \wedge \pi(z)| = |x \wedge y \wedge z|$), for every $z = \Phi(\tilde u), z^{(r)} = \Phi(\tilde u^{(r)}) \in \mathcal C_p$ with boundaries $b = \mathrm{ev}_P(\tilde u), b^{(r)} = \mathrm{ev}_P(\tilde u^{(r)}) \in \pi(B_0)$:
   $$|z| \;=\; \sum_{c=1}^N |\tilde u_c| - \sum_{c=1}^N |b_c| \;=\; \sum_{c=1}^N |\tilde u_c| - |b|,$$
   $$|z^{(1)} \wedge z^{(2)} \wedge z^{(3)}| \;=\; \sum_{c=1}^N |\tilde u^{(1)}_c \wedge \tilde u^{(2)}_c \wedge \tilde u^{(3)}_c| - |b^{(1)} \wedge b^{(2)} \wedge b^{(3)}|.$$
   Since direct sums of 8-divisible (resp. mod-2 self-triorthogonal) base codes remain 8-divisible (resp. mod-2 self-triorthogonal), $\mathcal C_p$ is unconditionally 8-divisible in Cert 1 (100% eligible for **`S41807` verbatim**) and unconditionally mod-2 self-triorthogonal in Certs 2 & 3 (100% eligible for **Line 02 `Thm 4`**, with all weights $b_a \in \{1, 2\} \subset \mathbb Z_{\ge 1}$ strictly positive, avoiding any $b_a = 0$ edge case). Even if some realization produces repeated or zero columns on $S^{(c)}$ (e.g., if $P^{(c)}$ contains 7 points of a 3-flat), neither `S41804`/`S41807` nor Line 02 `Thm 4` requires projectivity, and every nonzero codeword $z \in \mathcal C_p$ satisfies $d_b(z) \ge |z| \ge 1$ so $2^{-\lambda} < q_0 \implies M(2^{-\lambda}) < M(q_0)$ strictly.

### 1.2 Exact 1D Generating-Function Identity & Unfactored Brute-Force Verification (`Theorem 1(2)`)
We re-derived every line of Theorem 1(2) from first principles:
- **Symmetry depends ONLY on $S_p$-invariance of $\mathcal G_p$:** For any $\sigma \in S_p$, permuting the ordering of $P = (x_1, \dots, x_p) \mapsto \sigma \cdot P$ preserves $S = [L] \setminus P$ (hence the distribution of $D \sim \mathrm{Unif}\binom{S}{s_1}$) and satisfies $M(\sigma \cdot y; \sigma \cdot P, D) = M(y; P, D)$. Thus $S_p$-invariance of $\mathcal G_p$ forces $\overline M_y(q_0)$ to depend ONLY on $|y| = t$.
- **Automatic nonnegativity of $\widehat f_k$ for ANY $\mathcal G_p$:** Applying weighted Poisson summation on $C$ for any fixed $P$ and $s \in \mathbb F_2^p$ gives
  $$\widehat f_P(s) = \sum_{u \in C} (-1)^{s \cdot u|_P} q_0^{d_D(u|_S)} = \frac{|C|}{2^L} \sum_{y \in C^\perp} \left(\prod_{i \in P} \bigl(1 + (-1)^{y_i + s_i}\bigr)\right) \left(\prod_{j \in S} \bigl(1 + (-1)^{y_j} q_0^{b_j}\bigr)\right) \ge 0,$$
  because every factor lies in $\{0, 2\}$ (on $P$) or $(0, 2)$ (on $S$). Averaging over $(P, D)$ proves $\widehat f_k \ge 0$ automatically for **every** nonempty $S_p$-invariant family $\mathcal G_p$ (including $p > d^\perp$!). Strict positivity $\widehat f_k > 0$ is additionally asserted explicitly in `verify_line31.py` line 382 (for Cert 3 at $p=9$, $\min_k \widehat f_k = \widehat f_9 \approx 0.9999864 > 0$, slightly below $1$ because $|s|=9$ kills the $y = 0$ dual term and removing $F_3 \sqcup \{x^*\}$ removes the extra weight-8 dual contributions).
- **Exact joint-$\pi$ expectation:** For fixed $\pi \in S_{pN}$, independence of $(P^{(c)}, D^{(c)})$ across $c \in [N]$, Walsh–Hadamard inversion $\overline M_{|b_c|} = 2^{-p}\sum_{s_c} (-1)^{s_c \cdot b_c} \widehat f_{|s_c|}$, character orthogonality on $B = \pi(B_0)$, and $(\pi(B_0))^\perp = \pi(B_0^\perp)$ give $\mathbb E_{P,D}[M_{\mathcal C_p, D}(q_0) \mid \pi] = 2^{\dim(B_0) - pN} \widehat f_0^N \sum_{s \in \pi(B_0^\perp)} \prod_{c=1}^N \phi(|s_c|)$. By **linearity of expectation** over $s^{(0)} \in B_0^\perp$ (no independence between dual codewords needed!), each fixed weight-$W$ vector $s^{(0)}$ maps under uniform $\pi \in S_{pN}$ to a uniform weight-$W$ vector in $\mathbb F_2^{pN}$, yielding
  $$S_{\mathrm{joint}}(N) \;=\; \sum_{W=0}^{pN} \frac{C_W(B_0^\perp)}{\binom{pN}{W}} \sum_{|s|=W} \prod_{c=1}^N \phi(|s_c|) \;=\; \sum_{W=0}^{pN} \frac{C_W(B_0^\perp)}{\binom{pN}{W}} [z^W]\, F(z)^N.$$
- **Independent Unfactored End-to-End Brute-Force Check (0.000000 Exact Rational Discrepancy!):** Because `verify_line31.py` Check 4a only checked the polynomial coefficient identity $[z^W] F(z)^N = \sum_{|s|=W}\prod_c \phi(|s_c|)$, we wrote an independent script enumerating **all** permutations $\pi \in S_{pN}$ (or full orbit of matchings), **all** ordered $p$-tuples $P^{(1)}, P^{(2)} \in \mathcal G_p$, **all** subsets $D^{(c)}$, and **all** codewords of $\mathcal C_p$ in exact `Fraction` arithmetic:
  1. Self-dual $[6, 3, 3]$ ($d = d^\perp = 3$), $p = 2, N = 2, s_1 = 1, q_0 = 3/4$, all $24$ permutations $\pi \in S_4 \times 30^2$ ordered pairs $(P_1, P_2)$:
     - $B_0 = \mathrm{Rep}_2^{\oplus 2}$: `24014171969/6710886400` (**exact 0 discrepancy**);
     - Asymmetric $B_0 = \mathrm{span}\{1110, 0111\}$: `4345264749/1342177280` (**exact 0 discrepancy**);
     - $B_0 = \mathrm{Rep}_4$: `3109844429/1342177280` (**exact 0 discrepancy**).
  2. **Non-universal orbit-excluded $p > d^\perp$ exact analog:** `RM(1,4)` ($[16, 5, 8]$, $d^\perp = 4$, $B_4 = 140$ 2-flats, $B_5 = 0$) at $p = 5 > d^\perp = 4$, $s_1 = 3, q_0 = 4/5$, $N = 2$, $B_0 = \mathrm{Rep}_2^{\oplus 5}$, excluding all $140 \times 12 = 1{,}680$ rank-deficient 5-subsets ($F_2 \sqcup \{x^*\}$) to leave $2{,}688$ good 5-subsets, summed over all $945$ perfect matchings of $S_{10}$: single-orbit subtraction matches all $2{,}688$ good 5-sets identically, and direct matching enumeration matches Theorem 1(2) with **exact 0 rational discrepancy** (`1.7796859892...`).

### 1.3 Exact Finite-$N$ Convex-Endpoint Saddle-Point Bound (`Theorem 1(3)`)
Every step of Proof step 3 (lines 91–95) checks out 100% cleanly at all interior and boundary points ($W = 0$, $1 \le W \le pN - 1$, $W = pN$):
- **Binomial lower bound:** $p_k = \binom{M}{k}\alpha^k (1-\alpha)^{M-k}$ ($M := pN$) is strictly increasing for $k \le W - 1$ and strictly decreasing for $k \ge W$, so $1 = \sum_{k=0}^M p_k \le (M+1) p_W \implies \binom{M}{W} \ge \frac{1}{M+1} 2^{M H_2(\alpha)}$ for all $W \in \{0, \dots, M\}$ (including $W = 0, M$).
- **Outer dual upper bound:** For general $B_0 = \bigoplus_m B_{\mathrm{base}, m}^{\oplus k_m}$ with $\ell_m \mid \theta_m p N$, nonnegativity of $W_{B_0^\perp}(t) = \prod_m W_m(t)^{k_m}$ gives $C_W(B_0^\perp) \le W_{B_0^\perp}(t_j) t_j^{-W}$ for all $t_j > 0$. For pure $\mathrm{Rep}_2^{\oplus (M/2)}$ ($2 \mid M$), $C_W = 0$ for odd $W$ and $C_{2r} = \binom{M/2}{r} \le 2^{\frac{M}{2} H_2(\alpha)}$ directly from $(\alpha + 1 - \alpha)^{M/2} = 1$ (exact at $\alpha \in \{0, 1\}$ too).
- **Generating-function upper bound:** Strict positivity $\phi(k) > 0$ makes all coefficients of $F(z)^N$ positive, so $[z^W] F(z)^N \le F(z_j)^N z_j^{-W}$ for all $z_j > 0$.
- **Strict convexity & summation:** Since $-H_2(\alpha)$ is continuous on $[0, 1]$ and strictly convex on $(0, 1)$ ($-H_2''(\alpha) = \frac{1}{(\ln 2)\alpha(1-\alpha)} > 0$), both $g_j(\alpha)$ and $g_j^{\mathrm{Rep}_2}(\alpha)$ attain their exact maximum on $[a_j, a_{j+1}]$ at an endpoint $\alpha \in \{a_j, a_{j+1}\}$. Summing over all $M + 1$ values of $W \in \{0, \dots, M\}$ multiplies the $(M+1)$ binomial factor by $(M+1)$, yielding $S_{\mathrm{joint}}(N) \le (pN + 1)^2 2^{N \Gamma}$ with zero missing prefactors or boundary terms.
- **No limit-order swap:** Every certificate fixes an **explicit finite** $N_0 = 80{,}000{,}000$ (checking $16 \mid 4 N_0$, $80 \mid 7 N_0$, $2 \mid 9 N_0$, and $(p N_0 + 1)^2 < 2^{80} \implies \frac{2\log_2(p N_0 + 1)}{N_0} < 10^{-6}$), producing a **single deterministic finite code** $\mathcal C_p^* \subseteq \mathbb F_2^{N_0 s}$ fed directly into `S41807` / Line 02 `Thm 4`.
- *(Minor notation hygiene:* Theorem 1 uses $M$ for the number of outer base codes on line 70 and reuses $M := pN$ on line 91; rename one to avoid collision.)*

---

## Section 2: Deep Adversarial Audit of Theorem 2 ($p = 9$ Single-Orbit $F_3 \sqcup \{x^*\}$ Exclusion) — `PASS`

1. **Self-contained surjectivity characterization (`Theorem 2(1)`):**
   - For $P \subset \mathbb F_2^7$ with $|P| = 9$, $\mathrm{ev}_P : \mathrm{RM}(2,7) \to \mathbb F_2^9$ fails to be surjective iff $\mathrm{RM}(2,7)^\perp$ contains a nonzero codeword $y$ with $\mathrm{supp}(y) \subseteq P$ ($1 \le |y| \le 9$).
   - Exact MacWilliams transformation of `we27` (recomputed independently via Dickson's closed-form alternating-rank count) confirms $B_1 = \dots = B_7 = 0$, $B_8 = 188{,}976$, and $B_9 = 0$ (all dual codewords have even weight since $\mathbf 1_{128} \in \mathrm{RM}(2,7)$).
   - Every 3-flat $F_3 \subset \mathbb F_2^7$ satisfies $\mathbf 1_{F_3} \in \mathrm{RM}(2,7)^\perp$ (every degree-$\le 2$ polynomial on $\mathbb F_2^3$ sums to $0 \pmod 2$), and the exact number of 3-flats is $2^4 \begin{bmatrix} 7 \\ 3 \end{bmatrix}_2 = 16 \cdot 11{,}811 = 188{,}976 = B_8$. Hence the weight-8 dual codewords are **precisely** the 3-flats (zero external Reed–Muller theorems needed!).
   - Any two distinct 3-flats intersect in an affine subspace of size $\le 4$, so their union has size $\ge 8 + 8 - 4 = 12 > 9$. Thus every rank-deficient 9-subset decomposes **uniquely** as $P = F_3 \sqcup \{x^*\}$ ($x^* \in \mathbb F_2^7 \setminus F_3$), giving exactly $N_{\mathrm{bad}} = 188{,}976 \times 120 = 22{,}677{,}120$ bad unordered 9-subsets out of $\binom{128}{9} = 19{,}062{,}675{,}415{,}040$.
   - $\mathrm{AGL}(7,2)$ maps any affine basis of $F_3$ plus $x^* \notin F_3$ (4 affinely independent points) onto any other, proving single-orbit transitivity.
   - Every $P \in \mathcal G_9$ satisfies both surjectivity ($\mathrm{rk} = 9$) and injectivity ($9 < d(\mathrm{RM}(2,7)) = 32$), and $\mathcal G_9$ is $S_9$-invariant, so exact subtraction $\overline M_t^{\mathrm{good}}(q_0) = \frac{\binom{128}{9} \overline M_t^{\mathrm{all}}(q_0) - N_{\mathrm{bad}} \overline M_t^{P_0}(q_0)}{\binom{128}{9} - N_{\mathrm{bad}}}$ is 100% exact.

2. **Line-by-line & brute-force audit of `exact_f3_plus1_table()` (`Theorem 2(2)`):**
   - Re-derived the $\mathbb F_2^3 \times \mathbb F_2^4$ decomposition $f(x, y) = q(x) + \ell \cdot x + c + x^T B y + g(y)$ ($g \in \mathrm{RM}(2,4), g(0) = 0$) from scratch:
     - All $7$ nonzero quadratic forms $q$ on $\mathbb F_2^3$ have alternating rank $2$, hence transform to $x_0 x_1 + \tilde \ell \cdot x$ under $x \mapsto T x$ ($T \in \mathrm{GL}(3,2)$) with $y$ fixed — a bijection preserving $F_3 = \{(x, 0)\}$, fixing $x^* = (0, e_0)$, and preserving the uniform measure on $(\ell, B)$.
     - In Case 2 ($q = x_0 x_1$), the shift $h_{01}(y) := a_0(y) a_1(y) \oplus \ell_0 \ell_1 \in \mathrm{RM}(2,4)$ vanishes at $y = 0$, so $g' := g \oplus h_{01}$ bijects the $1024$ functions $g$ onto themselves. Since $h_{01}(e_0)$ depends ONLY on bit 0 of $b_0$ and bit 0 of $b_1$, the remaining $3 + 3 = 6$ bits of $(b_0, b_1)$ factor out as exact multiplicity $8 \times 8 = 64$, confirming `7 * 64 * cnt_g` and `flip = ((l0 ^ b0_bit) & (l1 ^ b1_bit)) ^ (l0 & l1)` bit-for-bit!
   - **Independent Exhaustive Brute-Force Validation:** We generalized the exact same algebraic formula to `RM(2, m)` on $\mathbb F_2^3 \times \mathbb F_2^{m-3}$ and compared against 100% brute-force enumeration of ALL codewords:
     - `RM(2, 4)` ($2^{11} = 2{,}048$ codewords): **0 discrepancy** across all $(w, t)$;
     - `RM(2, 5)` ($2^{16} = 65{,}536$ codewords): **0 discrepancy** across all $(w, t)$;
     - `RM(2, 6)` ($2^{22} = 4{,}194{,}304$ codewords): **0 discrepancy** across all $(w, t)$!
   - **Four Additional Independent Checks on `RM(2, 7)`:**
     - Exact $w$-marginal $\sum_t N^{P_0}(w, t) == A_w(\mathrm{RM}(2,7))$ matches Dickson's exact weight table on **all 9 weights**!
     - Exact $t$-marginal $\sum_w N^{P_0}(w, t)$ matches exact rank-8 theory ($\binom{8}{t} 2^{21}$ for even $t$, $\binom{8}{t-1} 2^{21}$ for odd $t$) for **all $t = 0..9$** (explaining $\overline M_t^{\mathrm{good}}(1) = 2^{20}$)!
     - Exact complement symmetry $N^{P_0}(w, t) = N^{P_0}(128 - w, 9 - t)$ holds on all 68 nonzero entries!
     - 200,000 random `RM(2,7)` codewords: 0 unseen $(w, t)$ entries, $\chi^2 = 32.7$ on 46 bins ($\chi^2/\text{dof} = 0.712$).

---

## Section 3: Independent From-Scratch Verification of Certs 1–3 & `verify_line31.py` — `PASS`

1. **Execution of `verify_line31.py`:** Ran `uv run --with numpy python -u scripts/run_capped.py --gib 1 --floor 10 attacks/round66-exponent-push/verify_line31.py`: **exit 0 in `3.59s`, peak RSS `0.08 GiB`**, reproducing every single line of Line 31 Section 6 verbatim.
2. **Zero floating-point audit:** Confirmed 100% pure Python `int`/`Fraction` arithmetic across every certified inequality in `verify_exact_saddle_cert` (lines 285–528) and `QC4_72` (lines 884–962). Every box-endpoint power clearing (`2q` for pure `Rep_2`, `q` with `U_W^4 > W` for `RM(1,4)` and `U_W^80 > W1^224 W2^7` for joint $4/5+1/5$), `rat_ceil` upward rounding, `E_fin = (N0 * n_fin) // d_fin` floor direction, strict $2^{-\lambda} < q_0$, strict $M_{\mathrm{tot}} < U_M < 2^{n_1/d_1}$, strict $B_{\mathrm{gam}} < 2^{n_2/d_2}$, and admissibility $0 < v/(1 + u - R_{\mathrm{lb}}) < 1$ are 100% exact.
3. **Independent From-Scratch Zero-Rounding Verification:** Re-computed all three certificates from scratch (independent Dickson `RM(2,7)` WE, brute-force `RM(1,4)^perp` WE, independent `exact_f3_plus1_table`, and **ZERO intermediate `U_F`/`U_W` rounding** on Cert 1 & Cert 3 plus independent $10^{12}$-scale verification on Cert 2):

| Certificate | Exact Rational Bound | Exact 18-Digit Expansion | Report 10- / 12-Digit (Rounded UP!) | Strict Truncation (10- / 12-Digit) | Max Box $\Gamma$ vs $\log_2 B_{\mathrm{gam}}$ |
|---|---|---|---|---|---|
| **Cert 1** (`S41807`, $p=4$) | $\frac{394{,}969{,}618{,}368}{29{,}389{,}606{,}063{,}177}$ | `0.013439091953766188...` | `0.0134390920` / `0.013439091954` | **`0.0134390919`** / **`0.013439091953`** | `0.00694779 < 0.00697000` |
| **Cert 2** (Mod-2, $p=7$) | $\frac{792{,}932{,}668{,}080}{58{,}938{,}539{,}436{,}997}$ | `0.013453551371553991...` | `0.0134535514` / `0.013453551372` | **`0.0134535513`** / **`0.013453551371`** | `0.03477531 < 0.03480000` |
| **Cert 3** (Mod-2, $p=9$) | $\frac{145{,}521{,}018{,}466}{10{,}809{,}760{,}770{,}219}$ | `0.013462001755571860...` | `0.0134620018` / `0.013462001756` | **`0.0134620017`** / **`0.013462001755`** | `0.03419540 < 0.03422000` |
| **`QC4_72`** (Thm 5) | $\frac{25{,}894{,}225}{1{,}961{,}587{,}178}$ | `0.013200649601717574...` | `0.0132006496` (already truncated!) | **`0.0132006496`** | — |

4. **Non-blocking code-hygiene suggestions for `verify_line31.py`:**
   - Add `assert 0 < q0 < 1` in `verify_exact_saddle_cert` (line 312).
   - Add the exact $w$-marginal assertion `assert marg_w == we27` inside `exact_f3_plus1_table()` / `sub_f3_plus1` (line 350) alongside `M_good(1)[t] == 2^20`.
   - Note in Check 4a docstring that it checks $[z^W] F(z)^N = \sum_{|s|=W} \prod_c \phi(|s_c|)$ (our independent audit additionally checked the full end-to-end $(\pi, P, D)$ code expectation).

---

## Section 4: Audit of Theorems 3, 3b, 4, and 5

### 4.1 Theorem 3(1) (`RM(2,8)` $t_{\max} \le 21$) & Theorem 3(2) (Rate-Limited No-Go) — `PASS WITH MINOR FIXES`
- **Algebraic Proof of $t_{\max}(\mathrm{RM}(2,8)) \le 21$: 100% AIRTIGHT.**
  - Confirmed $\mathrm{RM}(4,8)^\perp / \mathrm{RM}(2,8) = \mathrm{RM}(3,8)/\mathrm{RM}(2,8) \cong \Lambda^3(\mathbb F_2^8)$ ($\dim 56$), that $\langle g^{(u)} \wedge g^{(v)}, z|_S \rangle = \langle \star(M_u \wedge M_v), \beta \rangle$ vanishes on degree-$\le 1$ parts of $z$, and that $h_i \neq 0$ for all $i \in [t]$ automatically forces $\dim W = 2t$ (any linear dependence in $W$ lies in $\bigcap_\beta \ker G(\beta)$, contradicting $h_i \neq 0$).
  - Independently verified all four $\mathrm{GL}(8,2)$-orbit ranks $(20, 32, 40, 48)$ of $A(\beta)$ on $\Lambda^3(\mathbb F_2^8)$, AND independently verified all signed rank sums $P_r(s)$ using the **closed-form Delsarte–Goethals (1975) $q$-Krawtchouk polynomial** (brute-force validated on $\mathrm{Alt}(4,2)$ and $\mathrm{Alt}(6,2)$ with 0 discrepancy!):
    - $\mathrm{rk}(h) = 2$: $P_4(1) = -888{,}832 \implies \Pr_{\mathrm{rk}(\beta)=8}[\langle h, \beta \rangle = 1] = \mathbf{64/127} = 0.50393701$;
    - $\mathrm{rk}(h) = 4$: $P_4(2) = 28{,}672 \implies 1968/3937 = 0.49987300$;
    - $\mathrm{rk}(h) = 6$: $P_4(3) = -4{,}096 \implies 13780/27559 = 0.50001814$;
    - $\mathrm{rk}(h) = 8$: $P_4(4) = 4{,}096 \implies 13779/27559 = 0.49998186$.
    Averaging $|\{i : \langle h_i, \beta \rangle = 1\}| \ge 2t - 32$ over rank-8 $\beta$ gives $t \le \frac{32}{2 - 64/127} = \frac{2032}{95} = 21.38947\ldots \implies t \le 21$. (Ranks $2, 4, 6$ give weaker bounds $30.7, 26.7, 24.0$.)
  - **Extra adversarial check (inactive odd pairs $h_i = 0$):** Even if one modifies Theorem B to permit $t_{\mathrm{inact}}$ inactive odd pairs ($h_i = 0$, e.g. lifts in $\mathrm{RM}(2,8)$), every inactive pair reduces $s$ by $2$ while adding $+2$ to $2k$, keeping effective parity overhead $s_{\mathrm{eff}} = T_0 - 2k_{\mathrm{act}} = 256 - 2 t_{\mathrm{act}} \ge 214$ unchanged!
- **Required Minor Fixes for Theorem 3 & 3b:**
  1. **Theorem 3(1) numerical upper bound (lines 30, 54, 158, 268):** Exact golden-section evaluation of Line 11 Theorem D at $\alpha = 214/37$ gives **`0.0134458298`** (at $u = 0.55640850$) — Line 31 truncated downward on an upper bound to `0.013445`! Fix to **$c \le 0.01344583 < 0.013446 < 0.01344776$**.
  2. **Theorem 3(1) completeness notes:** Add the 2-line proof that $h_i \neq 0 \implies \dim W = 2t$, and note the full-code caveat ($r = 37$; subcodes $C' \subset \mathrm{RM}(2,8)$ could enlarge $(C'^{\star 2})^\perp$).
  3. **Theorem 3(2) / Direction 2 table numerical fixes & prose refinement (lines 31, 159–161, 180–181):**
     - `RM(3,10)` ($p=0$): exact int-MW+rate ceiling is **`0.01309924`** (not `0.013098`); at $p=15$: **`0.01302380`** (not `0.013022`).
     - `C(RM(1,4), G_24)` ($p=0$): exact int-MW+rate ceiling is **`0.01328535`** (not `0.013284`); at $p=7$: **`0.01320433`** (not `0.013204`).
     - Prose fix on line 161: The derivative $\frac{d}{dp}\frac{L-p}{r_C - p(1-\rho_B)} > 0$ holds for `RM(2,7)` too ($\rho_C = 29/128 < 1/2$) and every code has $r_C - I(C) = \log_2 M_C > 0$; state precisely that puncturing strictly degrades the **dimension-limited ceiling** $c_{\max}(\alpha(p))$ and $c_{\mathrm{MW}}^{\mathbb Z}(s(p), r_{\mathrm{blk}}(p))$ (which for `RM(3,10)` and `C(RM(1,4), G_24)` already cap $p \ge 1$ strictly below $0.01310$ and $0.01329$).
  4. **Confirmed Line 31's correction to Line 11 (line 184):** Direct $\mathbb F_2$ Schur-square rank computation independently confirmed `Tensor[128,31,8] = C(RM(1,4), H_8)` has $d_2 = 97$ (not $85$), `QC4_60` has $d_2 = 44$, and `C(RM(1,4), G_24)` has $d_2 = 313$ (all zero slack).

### 4.2 Theorem 4 (`RM(2,7)` Two-Tier Punctured-Glue Ceilings) — `PASS WITH MINOR FIXES`
- **Both Proofs Are 100% Sound:**
  - **Theorem 4(1):** Subcode monotonicity $\mathcal C_p \subseteq \bigoplus_c C|_{S^{(c)}}$, zero-padding bijection $I(C|_{S^{(c)}}; b^{(c)}) = I(C; \tilde b^{(c)}) \le I_{\mathrm{TJ}}^C(K_c; q)$, concavity of $K \mapsto I_{\mathrm{TJ}}^C(K; q)$ (cumulant generating function variance $\ge 0$), and concavity of the piecewise-linear integer-weight MacWilliams interpolation $I_{\mathrm{MW}}^{\mathbb Z}(s, K; q)$ (valid even for non-integer block-average $K = \frac{1}{N}\sum_c K_c$!) are all 100% rigorous. Moreover, since `RM(2,7)` is 8-divisible and mod-2 triorthogonal, $\mathcal C_p(\mathrm{RM}(2,7); B)$ is 8-divisible (resp. mod-2 triorthogonal) **if and only if** $B$ is, so Liu (2010) ($\rho_B \le 5/16$, valid even with repeated/zero columns) and Line 12 Prop 2.1 ($\rho_B \le 1/2$) apply unconditionally. We also verified $0 < K < s$ gives $\le 0.012535$ and $p \in \{21..31\}$ gives strictly smaller values.
  - **Theorem 4(2):** The 4-line primal ($b = 0$ term) + dual ($s = 0$ term, using $\phi(k) \ge 0$) proof is 100% airtight (for i.i.d. uniform $(P^{(c)}, D^{(c)})$ on any $S_p$-invariant $\mathcal G_p$ and $\binom{S^{(c)}}{s_1}$). Also confirmed $b_a \in \{2, 3\}$ gives $\le 0.013085$, so restricting to $b_a \in \{1, 2\}$ loses nothing, and universal vs $\mathcal G_9$-excluded averages agree to 8 digits at $p = 9$.
- **Required Minor Fixes for Theorem 4 (5 slightly understated upper bounds from coarse grids missing sharp kinks, plus 1 hypothesis clarification):**

| Ceiling in Theorem 4 | Report Value | Exact Kink-Split Value (Audit) | Delta | Still $< 0.0135$ / Qualitative Verdict? |
|---|---:|---:|---:|---|
| Thm 4(1) Pure 8-div ($\rho_B \le 5/16$, $p=5$) | `0.01356384` | **`0.01356761`** ($u=0.57313, K=214.74$) | $+3.77\times 10^{-6}$ | Yes (`< 0.01357`) |
| Thm 4(1) Mod-2 triorth ($\rho_B \le 1/2$, $p=6$) | `0.01361227` | **`0.01361231`** ($u=0.58661, K=208.82$) | $+4.3\times 10^{-8}$ | Yes (`< 0.01362`) |
| Thm 4(2) Pure 8-div oracle ($\rho_B \le 5/16$, $p=4$) | `0.01344288` | **`0.01344342`** ($s_1=32, u=0.57217$) | $+5.4\times 10^{-7}$ | Yes *(Cert 1 gap capture `92.2%`, not `93.2%`)* |
| Thm 4(2) Mod-2 triorth oracle ($\rho_B \le 1/2$, $p=7$) | `0.01349590` | **`0.01349595`** ($s_1=27, u=0.57268$) | $+5.2\times 10^{-8}$ | Yes (`< 0.0135`!) |
| Thm 4(2) Mod-2 triorth oracle ($\rho_B \le 1/2$, $p=9$) | `0.01348209` | **`0.01348248`** ($s_1=32, u=0.57308$) | $+3.9\times 10^{-7}$ | Yes |

*(Also explicitly state in Theorem 4(2) that $P^{(c)} \stackrel{\text{i.i.d.}}{\sim} \mathrm{Unif}(\mathcal G_p)$ and $D^{(c)} \stackrel{\text{i.i.d.}}{\sim} \mathrm{Unif}\binom{S^{(c)}}{s_1}$, and reconcile line 26's unrounded `0.0134620676` vs line 146's `0.0134620445`.)*

### 4.3 Theorem 5 (`QC4_72`, $C_{[120, 26]}$, and `Cap P_9`) — `PASS`
- **`QC4_72 = [72, 19, 8]`:** Rebuilt directly from $(3527, 18139, 3023, 26201)$ at $p = 18$; confirmed $\dim = 19$, $d_{\min} = 8$, $d^\perp = 4, B_4 = 234$, all four even residues $\{0, 2, 4, 6\} \pmod 8$, mod-2 self-triorthogonality, **direct $\mathbb Z/8\mathbb Z$ unsigned and random signed phase cancellation** with $b = (1^{18}, 2^{54})$, and exact rational certificate $c_T \ge \frac{25{,}894{,}225}{1{,}961{,}587{,}178} = 0.013200649601\ldots > \frac{287525}{21796562}$ (`QC4_60`).
- **`C_[120, 26]`:** Confirmed exact $\dim = 26$, mod-2 self-triorthogonal, $B_1 = \dots = B_5 = 0$ ($d^\perp = 6$), $B_6 = 2{,}240$, AND proved exact $d_{\min} = 24$ (since every nonzero $u \in \mathrm{RM}(2,7)$ has $|u| \ge 32$ and $|u|_{F_3}| \le 8 \implies |u|_{[128]\setminus F_3}| \ge 24$, attained by the 5-flat $\{0, \dots, 31\} \setminus F_3$ whose restriction to $F_3$ is $\mathbf 1_8$, satisfying all 4 pairing constraints).
- **`Cap P_9 = {0, 1, 2, 4, 8, 16, 32, 64, 127}`:** Confirmed 0 coplanar 4-tuples (2-flat-free) and full rank $9/9$ in `RM(2,7)`.

---

## Sharpest Next Mathematical Move

1. **Promote Cert 1 (`394969618368/29389606063177 = 0.013439091953...`, Pure `S41807` verbatim) and Cert 3 (`145521018466/10809760770219 = 0.013462001755...`, Mod-2 self-triorthogonal)** to ledger cards (using strict truncations, NOT rounded-up decimals!) once Referee #2 independently concurs, and apply the minor numerical/text fixes to Theorems 3 & 4 above.
2. **Close the `RM(2,7)` punctured-glue track & pivot 100% away from $Z$-checked partial swaps for `0.014` (`S41810`):** With Cert 3 at `0.01346200` and Theorem 4's verified oracle ceiling at `0.01349595 < 0.0135`, `RM(2,7)` punctured-glue is mathematically squeezed to the wall; breaking `0.014` (`S41810`) requires non-$Z$-checked / non-partial-swap tracks (Ramond / ternary-Dicke / shifted-crossing programs).
