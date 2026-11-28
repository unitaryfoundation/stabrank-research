# Round 66 — Wave 3, Line 29: Independent Referee #2 Audit of Line 11's New All-Time Records on $c_T$

**Date:** 2026-11-27  
**Role:** Independent `math-referee` (#2 — 100% independent of Line 28)  
**Target Audited:**
- [`attacks/round66-exponent-push/11-overlapping-buckets-on-RM27-RM28-and-high-distance-codes.md`](file:///Users/farrokhlabib/Documents/github/stabrank-research/attacks/round66-exponent-push/11-overlapping-buckets-on-RM27-RM28-and-high-distance-codes.md)
- [`attacks/round66-exponent-push/verify_line11.py`](file:///Users/farrokhlabib/Documents/github/stabrank-research/attacks/round66-exponent-push/verify_line11.py)
- Baselines checked: `ledger/cards/S41803`–`S41809`, `attacks/round65-exponent/verify-exponent.py`, Line 02 (`Thm 4`), Line 03 (`Thm 1–5`), and Line 20 (Wave 1 referee report).

---

## Executive Headline Verdict

**BOTH NEW ALL-TIME WORLD RECORDS ON $c_T$ (`Cert 1` & `Cert 2`), THEOREM C (PUNCTURED-GLUE), CHECK 3 (`Cub7_s40` / `Cub7_s48`), AND `verify_line11.py` ARE 100% IRONCLAD (`PASS`).**

- **Cert 1 (Pure Triply-Even inside `S41807` verbatim — ZERO new theorems beyond the ledger!):**
  $$c_T \;\ge\; \frac{21{,}793{,}579{,}920}{1{,}622{,}072{,}424{,}733} \;=\; \mathbf{0.013435639240\ldots} \qquad (\textbf{PASS})$$
- **Cert 2 (Mod-2 Self-Triorthogonal via Line 02 `Thm 4` / Line 03 `Thm 1`):**
  $$c_T \;\ge\; \frac{25{,}468{,}775{,}397}{1{,}893{,}904{,}114{,}669} \;=\; \mathbf{0.013447763907\ldots} \qquad (\textbf{PASS})$$

Every algebraic step of Theorem C (injectivity, exact dimension, 8-divisibility, mod-2 self-triorthogonality, zero-column edge cases, joint $(\pi, P, D)$ non-uniform weight averaging, Walsh–Hadamard dual cancellation of $2^{\sum \dim B_i - pN}$, and the hypergeometric Dual Markov Chain) was re-derived from first principles, verified against **unfactored small-$N$ exact-`Fraction` brute-force enumerations**, and independently re-computed from scratch using **Dickson's closed-form formula** for `RM(2,7)`, **exhaustive $2^{11}$-codeword enumeration** of `RM(2,4)`, and an **independent two-sided floor/ceil integer DP** bracketing $S_{\mathrm{tilt}}$ to relative precision $< 1.1 \times 10^{-21}$.

**However, our adversarial audit caught FIVE genuine mathematical / numerical issues in Theorems A, B, and D** (none affecting Cert 1, Cert 2, or Theorem C):
1. **Theorem A literal statement & line 70 WLOG reduction bug (`PASS WITH MINOR FIXES`):** The literal claim *"Every column multiplicity $n_a$ is even"* fails whenever inactive swap pairs ($h_j = 0$) are present (explicit verified counterexamples on `RM(1,4)`: $W = I_{16}$ with $n_a = 1$, and $W = [I_{16} \mid I_{16} \mid I_{16}]$ with $16$ active + $8$ inactive pairs and $n_a = 3$ odd), and line 70's reduction *"drop inactive pairs, which shrinks $k$ and $T_0$"* is invalid (dropping inactive pairs keeps $T_0$ fixed and *increases* $s \to s + 2k_{\mathrm{inact}}$, breaking tightness). Adding the hypothesis *"all $k$ swap pairs are active"* makes Steps 1–4 100% airtight.
2. **Theorem B general triangular-overlap Hypothesis 2 bug (`PASS WITH MINOR FIXES`):** Line 153's general condition $\sum_{a \in g^{(u_i)} \cap g^{(v_j)}} x(a) \in \{0, h_j\}$ ($j < i$) is **false** at $t = 2$ (shifts swap column $h_2 \mapsto h_2 + h_1$, vanishing if $h_1 = h_2$) and **violates (C4) completely** at $t = 3$ (explicit $6 \times 6$ counterexample with $\sum_{h \in \mathbb F_2^3} \frac{1}{2}\mathrm{rank}(M(h)) = 13 \not\equiv 0 \pmod 4$). The zero-inter-pair-overlap case used by Corollaries B.1 and B.2 is 100% airtight, and a clean one-sided triangular fix is given below.
3. **Corollary B.1 (`RM(1,5)`) misstated Transitive Jensen ceiling (`PASS WITH MINOR FIXES`):** `0.011758` (`0.011759`) is only the **pure $b \equiv 1$** non-overlapping value, NOT the Transitive Jensen ceiling over all non-overlapping `RM(1,5)` encodings (true Transitive Jensen ceiling is **`0.011939675`** at $K \approx 41.00$; uniform integer $b \in \{1, 2\}$ already hits **`0.011873901`**). The certified `0.012500593` still decisively beats the true Transitive Jensen ceiling by **`+4.70%`** certified / **`+4.76%`** unrounded (and `+6.32%` / `+6.38%` vs pure $b \equiv 1$).
4. **Corollary B.2 (`RM(2,8)` $t = 10$) unverified exponent overestimate (`PASS WITH MINOR FIXES`):** The Check 4b code ($k = 266, T_0 = 768$, 10 identical copies of $h_i = e_{x_6 x_7}$) is 100% mod-8 valid, but its true exact $2^{37}$-codeword exponent is **`0.012468`** (not `~0.012663`; even with optimal mixed $b \in \{1, 2\}$ its Transitive Jensen upper bound is `0.012576 < 0.012663`). It still strictly beats both non-overlapping uniform max (`0.012325`, by `+1.16%`) and the unconditional `RM(2,8)` Transitive Jensen ceiling (`0.012386`, by `+0.67%`).
5. **Theorem D table numerical slips (`PASS WITH MINOR FIXES`):** Minor errors of $2 \times 10^{-6}$ to $8.6 \times 10^{-5}$ in 6 table cells (largest: `BC(Steane7, RM27)` full is `0.012546` vs claimed `0.01246`, comp is `0.013515` vs `0.01349`). All `RM(2,7)`, `RM(2,8)`, `RM(3,10)`, `0.014`-wall ($\alpha = 4.889611$), and qualitative conclusions are exact.

---

## Master Verdict Table

| Claim / Artifact | Verdict | Key Independent Audit Finding |
|---|---|---|
| **Cert 1** (`21793579920/1622072424733 = 0.013435639240`) | **PASS** | 100% inside `S41807` verbatim (8-divisible). Independently reproduced via Dickson `RM(2,7)`, brute-force `RM(2,4)`, and floor/ceil DP bracketing $S_{\mathrm{tilt}}$ to rel. gap $1.02 \times 10^{-21}$. |
| **Cert 2** (`25468775397/1893904114669 = 0.013447763907`) | **PASS** | 100% mod-2 self-triorthogonal (Line 02 Thm 4). Independently reproduced with floor/ceil DP bracketing $S_{\mathrm{tilt}}$ to rel. gap $7.31 \times 10^{-22}$. Edge case $P^{(c)} \subset \text{3-flat}$ safe. |
| **`verify_line11.py`** | **PASS** | Ran cleanly via `run_capped.py` (exit 0, 4.86s, peak RSS 0.10 GiB). Zero floats in any cert; `ceil_div` direction verified safe; genuine $\mathbb Z/8\mathbb Z$ unsigned & signed checks. (3 tiny hygiene notes.) |
| **Theorem C** (Punctured-Glue & Tilted Markov Chain) | **PASS** | Algebra, exact dimension, divisibility/triorthogonality, joint $(\pi, P, D)$ non-uniform averaging, WH dual cancellation, and Markov DP all verified from scratch + exact small-$N$ brute-force. |
| **Check 3 / Theorem 2.1** (`Cub7_s40`, `Cub7_s48`, Repaired Thm 5) | **PASS** | Verified $f_{40}, f_{48}$ directly from report equations: $m=14>12$, $m=12>11$, $m=20$ ($\eta = 5/12$). Repaired Thm 5 mod-8 verified for $b=(1,1), (2,2)$, mixed. |
| **Theorem A & Cor A.1** (`RM(d, 3d+1)` Rigidity) | **PASS WITH MINOR FIXES** | Steps 1–4 are airtight **when all $k$ pairs are active**. Literal statement fails for inactive pairs ($W = [I_{16} \mid I_{16} \mid I_{16}]$ has $n_a = 3$ odd) and line 70 WLOG reduction is invalid (increases $s$). Cor A.1 proved for all $d \ge 1$. |
| **Theorem B & Cor B.1–B.2** (Odd-Multiplicity Compression) | **PASS WITH MINOR FIXES** | Zero-overlap Thm B, `RM(1,5)` cert `422837345/33825382368`, $t_{\max}(\mathrm{RM}(1,5))=3$, and `RM(2,8)` $t=10$ mod-8 code all **PASS**. Three fixes needed: (1) Hyp 2 triangular overlap fails at $t=2,3$; (2) `RM(1,5)` true Jensen ceiling is `0.011940` not `0.011759`; (3) `RM(2,8)` $t=10$ exact value is `0.012468` not `~0.012663`. |
| **Theorem D** (Exact $\alpha = s/r$ Ceilings & `0.014` Wall) | **PASS WITH MINOR FIXES** | Analytical bound, `0.014` threshold ($\alpha = 4.889611$), and `RM(2,7)`/`RM(2,8)`/`RM(3,10)` ceilings exact. Six minor numerical slips ($2\times 10^{-6}$ to $8.6\times 10^{-5}$) in table rows (`BC`, `Kron`, `Tensor`, `RM(1,4)`, `Cyclic`). |

---

## Section 1: First-Principles Audit of Theorem C, Cert 1, and Cert 2

### 1.1 Punctured-Glue Algebra, Exact Dimension, and Edge Cases (`PASS`)

Let $C \subseteq \mathbb F_2^L$ have dimension $r_C$, minimum distance $d(C)$, and dual distance $d^\perp(C)$, and let $1 \le p < \min(d(C), d^\perp(C))$. For any $N \ge 1$, outer codes $B_1, \dots, B_p \subseteq \mathbb F_2^N$, and ordered $p$-tuples $P^{(c)} = (P^{(c)}_1, \dots, P^{(c)}_p)$ of distinct coordinates in $[L]$ ($S^{(c)} := [L] \setminus P^{(c)}$, $s := L - p$), define the pre-punctured glued code
$$\widetilde{\mathcal C}_p := \left\{(\tilde u_1, \dots, \tilde u_N) \in C^N : \big(\tilde u_1(P^{(1)}_i), \dots, \tilde u_N(P^{(N)}_i)\big) \in B_i \;\;\forall i \in [p]\right\} \subseteq C^N,$$
and let $\pi_S : \widetilde{\mathcal C}_p \to \mathbb F_2^{N s}$ restrict block $c$ to $S^{(c)}$.

1. **Canonical equivalence with Line 11's definition (line 215):** Because $|P^{(c)}| = p < d^\perp(C)$, no nonzero dual codeword $y \in C^\perp$ is supported in $P^{(c)}$, so $\mathrm{ev}_{P^{(c)}} : C \to \mathbb F_2^p$ is **universally surjective** for *every* $P^{(c)}$. Hence dual lifts $f^{(c)}_1, \dots, f^{(c)}_p \in C$ with $f^{(c)}_i|_{P^{(c)}} = e_i$ always exist, $\mathcal C_p = \pi_S(\widetilde{\mathcal C}_p)$ is independent of the choice of lifts (any difference lies in $C_0(P^{(c)})$), and $\mathrm{EV} : C^N \to (\mathbb F_2^N)^p$ is surjective with kernel $\bigoplus_{c=1}^N \ker(\mathrm{ev}_{P^{(c)}})$ of dimension $N(r_C - p)$. Thus $\dim(\widetilde{\mathcal C}_p) = N(r_C - p) + \sum_{i=1}^p \dim(B_i)$.
2. **Exact dimension & injectivity (no rank drop ever):** If $\pi_S(\tilde u_1, \dots, \tilde u_N) = 0$, then for every $c \in [N]$, $\mathrm{supp}(\tilde u_c) \subseteq P^{(c)}$, giving $|\tilde u_c| \le p < d(C) \implies \tilde u_c = 0$. Hence $\pi_S$ is **always injective**, and
   $$\dim(\mathcal C_p) \;=\; N(r_C - p) + \sum_{i=1}^p \dim(B_i)$$
   holds **identically** for *every* choice of $(\pi_1, \dots, \pi_p)$ and *every* $\{P^{(c)}\}_{c=1}^N$!
   - For `RM(2,7)`: $d(\mathrm{RM}(2,7)) = 2^{7-2} = 32$ and $d^\perp(\mathrm{RM}(2,7)) = d(\mathrm{RM}(4,7)) = 2^{7-4} = 8$, so $\min(d, d^\perp) = 8$. Both Cert 1 ($p = 4 < 8$, $\dim = 256\cdot 25 + 4\cdot 80 = 6720$) and Cert 2 ($p = 7 < 8$, $\dim = 256\cdot 22 + 80 + 6\cdot 128 = 6480$) satisfy $1 \le p < 8$.
3. **Zero-column / repeated-column edge-case check:** At $p = 7$ on `RM(2,7)` ($d^\perp = 8$), if $P^{(c)}$ consists of 7 points of an affine 3-flat $F \subset \mathbb F_2^7$ with 8th point $a \in S^{(c)}$, then $C_0(P^{(c)})$ has a zero column at $a$ (since $z_a = \sum_{x \in P^{(c)}} z_x$ on `RM(2,7)`). In $\mathcal C_7$, $z_{c, a} = \sum_{i=1}^7 b^{(i)}_c$ is still nonzero (since $B_i$ have no zero columns). Moreover, even if a code $C_{\text{big}} \le \mathbb F_2^{L_{\mathrm{tot}}}$ *did* have zero or repeated columns, `S41803`, `S41804`, `S41807`, and Line 02 `Thm 4` all remain 100% valid verbatim: since $b_j \ge 1$, every nonzero codeword $z \in C_{\text{big}}$ has $d_b(z) \ge |z| \ge 1$ (no nonzero codeword can vanish on all coordinates). We explicitly stress-tested this exact 2-flat puncture edge case on `RM(1,4)` ($d^\perp = 4, p = 3, P^{(c)} = \{0,1,2\}$ for all $c \in [16]$): $C_0(P)$ had a zero column, yet $\mathcal C_3$ had exact dimension $47$, zero empty columns, and passed exhaustive 8-divisibility!
4. **Exact 8-divisibility (Cert 1) & mod-2 self-triorthogonality (Cert 2):** For every $z = \pi_S(\tilde u_1, \dots, \tilde u_N) \in \mathcal C_p$ with $b^{(i)}_c = \tilde u_c(P^{(c)}_i)$, because $P^{(c)}_1, \dots, P^{(c)}_p$ are distinct coordinates disjoint from $S^{(c)}$, we have the exact integer identities (with zero cross-terms between $i \neq j$):
   $$|z| \;=\; \sum_{c=1}^N |\tilde u_c| - \sum_{i=1}^p |b^{(i)}|, \qquad |z^{(1)} \wedge z^{(2)} \wedge z^{(3)}| \;=\; \sum_{c=1}^N |\tilde u^{(1)}_c \wedge \tilde u^{(2)}_c \wedge \tilde u^{(3)}_c| - \sum_{i=1}^p |b^{(1,i)} \wedge b^{(2,i)} \wedge b^{(3,i)}|.$$
   - In **Cert 1**, `RM(2,7)` and $\pi_i(\mathrm{RM}(1,4)^{\oplus 16})$ are 100% 8-divisible, so every $z \in \mathcal C_4$ satisfies $8 \mid |z|$ (zero exceptions!) — eligible for **`S41807` verbatim**.
   - In **Cert 2**, `RM(2,7)` and $\pi_1(\mathrm{RM}(1,4)^{\oplus 16})$ are 8-divisible (hence mod-2 self-triorthogonal, as $8 \mid |x \oplus y \oplus z|, |x|, 2|x\wedge y| \implies 2 \mid |x\wedge y\wedge z|$) and $\pi_i(\mathrm{Rep}_2^{\oplus 128})$ has every triple intersection a sum of $0$s and $2$s (hence even), so $\mathcal C_7^{\star 2} \subseteq \mathcal C_7^\perp$ holds with zero exceptions — eligible for **Line 02 Theorem 4** (audited PASS by Line 20).
5. **Bonus overlapping-bucket remark (line 222) & Remark 4.1:** Independently verified both:
   - For $g^{(c,i)} := f^{(c)}_i|_{S^{(c)}} \otimes e_c$, self-triorthogonality of $C$ gives $\langle g^{(c,i)}, z \wedge z' \rangle = b^{(i)}_c(z) b^{(i)}_c(z')$ and $\langle g^{(c,i)} \wedge g^{(c,i')}, z \rangle = 0$ ($i \neq i'$) because $e_i \wedge e_{i'} = 0$ on $P^{(c)}$! (Note: $b_p \ge 1$ requires Line 03 Thm 1/5 and non-zero column $c$ of $B_i$; both Cert 1 & Cert 2 set $b_p = 0$.)
   - In Remark 4.1, any mod-2 self-triorthogonal $B \le \mathbb F_2^N$ satisfies $B \subseteq B^{\star 2} \subseteq B^\perp \implies \dim B \le N/2$, with equality iff $B = B^{\star 2} = B^\perp$ is a unital Boolean subalgebra ($\mathbf 1_N \in B^\perp = B$) whose atoms all have even size $\ge 2$; since $k = N/2$, every atom has size $2$, proving uniqueness of $\mathrm{Rep}_2^{\oplus (N/2)}$ up to permutation.

### 1.2 Joint Non-Uniform Averaging, Walsh–Hadamard Dual Sum, & Exact Small-$N$ Brute-Force (`PASS`)

We audited the critical interaction between the non-uniform weight vector $b = (1^{s_1}, 2^{s-s_1})$ ($D^{(c)} \subset S^{(c)}$ of size $s_1$), the random ordered punctures $P^{(c)}$, and the random outer permutations $\pi_1, \dots, \pi_p \in S_N$:

1. **Joint probability space & single deterministic realization $(\mathcal C^*, D^*)$:** Choose $\pi_1, \dots, \pi_p \stackrel{\text{i.i.d.}}{\sim} \mathrm{Unif}(S_N)$, independently choose $P^{(c)}$ uniformly among all $\binom{L}{p} p!$ ordered $p$-tuples of distinct coordinates in $[L]$, and given $P^{(c)}$ choose $D^{(c)} \subset S^{(c)}$ uniformly among all $\binom{s}{s_1}$ subsets of size $s_1$, independently across $c = 1, \dots, N$. Every single realization $(\pi, P, D)$ in this finite space produces a valid code $\mathcal C_p(\pi, P) \subseteq \mathbb F_2^{N s}$ and weight vector $b(P, D) \in \{1, 2\}^{N s}$ with **identical** $L_{\mathrm{tot}} = Ns$, **identical** $\dim(\mathcal C_p) = N(r_C - p) + \sum_i \dim(B_{i,0})$, **identical** $K_{\mathrm{tot}} = N(2s - s_1)$, and **identical** $T_{0,\mathrm{tot}} = N(2K_{\mathrm{blk}} + s)$. Thus first-moment existence $\min_{\pi, P, D} M_{\mathcal C_p, D}(q_0) \le \mathbb E_{\pi, P, D}[M_{\mathcal C_p, D}(q_0)]$ yields a **single deterministic pair $(\mathcal C^*, D^*)$** with zero quantifier swaps!
2. **Exact derivation of $\overline M_t(q_0)$, $\widehat f_k$, and cancellation of $2^{\sum \dim B_i - pN}$:**
   - By injectivity of $\pi_S$, for fixed $(\pi, P, D)$, $M_{\mathcal C_p, D}(q_0) = \sum_{b \in B_1 \times \dots \times B_p} \prod_{c=1}^N M^{(c)}(y_c(b); P^{(c)}, D^{(c)})$.
   - By independence of $(P^{(c)}, D^{(c)})$ across $c$, taking $\mathbb E_{P, D}[\,\cdot \mid \pi]$ yields $\sum_{b} \prod_{c=1}^N \overline M_{|y_c(b)|}(q_0)$, where a weight-$w$ word $u \in C$ hits a fixed weight-$t$ vector $y \in \mathbb F_2^p$ with exact probability $\frac{\binom{w}{t} t! \binom{L-w}{p-t}(p-t)!}{\binom{L}{p} p!} = \frac{\binom{w}{t}\binom{L-w}{p-t}}{\binom{L}{p}\binom{p}{t}}$, leaving weight $w - t$ on $S^{(c)}$ whose hypergeometric overlap $j_1$ with $D^{(c)}$ gives weighted exponent $2(w-t) - j_1$. Every binomial factor matches line 224 bit-for-bit.
   - Walsh–Hadamard inversion $\overline M_{|y|} = 2^{-p} \sum_{s \in \mathbb F_2^p} (-1)^{s \cdot y} \widehat f_{|s|}$ with $\widehat f_k = \sum_{t=0}^p K_t(k; p) \overline M_t(q_0)$ (where $K_t(k; p) = \sum_{j=0}^t (-1)^j \binom{k}{j}\binom{p-k}{t-j}$) and character orthogonality $\sum_{b^{(i)} \in B_i} (-1)^{s^{(i)} \cdot b^{(i)}} = 2^{\dim B_i} \mathbf 1_{s^{(i)} \in B_i^\perp}$ yield the exact identity (line 245):
     $$\mathbb E_{P, D}[M_{\mathcal C_p, D}(q_0) \mid \pi] \;=\; 2^{\sum_{i=1}^p \dim(B_i) - pN}\,\widehat f_0^N \sum_{s^{(1)} \in B_1^\perp, \dots, s^{(p)} \in B_p^\perp} \prod_{c=1}^N \frac{\widehat f_{|s_c|}}{\widehat f_0}.$$
     *(Note: by Poisson summation on $C$, $\widehat f_k \ge 0$ is even algebraically automatic!)*
   - Whenever $\widehat f_k > 0$ and $\widehat f_k / \widehat f_0 \le \beta \gamma^k$ ($k = 1, \dots, p$), each term is bounded by $\beta^{U} \gamma^{\sum_i |s^{(i)}|}$ where $U = |\bigcup_i \mathrm{supp}(s^{(i)})|$ (since $|s_c| = 0$ contributes $1$, not $\beta$).
   - Averaging over independent uniform $\pi_1, \dots, \pi_p \in S_N$ using $(\pi_i(B_{i,0}))^\perp = \pi_i(B_{i,0}^\perp)$ makes $\mathrm{supp}(s^{(i)})$ independent uniform subsets of size $|s^{(i)}|$, whose union size follows the exact hypergeometric Markov recurrence of line 229, giving $\mathbb E_\pi[\sum \beta^U \gamma^{\sum |s^{(i)}|}] = S_{\mathrm{tilt}}$ identically.
   - Dividing $|\mathcal C^*| = 2^{N(r_C - p) + \sum \dim B_i} = 2^{N r_C} \cdot 2^{\sum \dim B_i - pN}$ by the bound cancels $2^{\sum \dim B_i - pN}$ identically!
3. **Independent small-$N$ exact-`Fraction` brute-force checks (all passed with exact rational equality):**
   - *Unfactored total brute-force ($C = [6, 3, 3]$, $d = d^\perp = 3$, $p = 2$, $s = 4$, $s_1 = 1$, $N = 2$, $B_{1,0} = \{00, 11\}$, $B_{2,0} = \{00, 10\}$, $q_0 = 4/5$):* Enumerated all $4 \times (30 \times 4)^2 = 57{,}600$ realizations $(\pi_1, \pi_2, P^{(1)}, P^{(2)}, D^{(1)}, D^{(2)})$ directly; both direct enumeration and Theorem C's exact Walsh–Hadamard dual formula gave the identical fraction `644675891841/152587890625`.
   - *Exact hypergeometric Markov chain check ($N = 4, p = 3$, asymmetric $B_{1,0}^\perp, B_{2,0}^\perp, B_{3,0}^\perp$, $\beta = 3/17, \gamma = 7/10$):* Brute-force sum over all $(4!)^3 = 13{,}824$ permutation triples matched Theorem C's exact `Fraction` Markov recurrence identically: `9674126436520783/8352100000000000`.

### 1.3 Independent Exact-`Fraction` Re-Computation of Cert 1 & Cert 2 (`PASS`)

We wrote a completely independent scratch Python verifier (zero code copied from `verify_line11.py`), computing:
1. The `RM(2,7)` weight enumerator directly from **Dickson's closed-form formula** $N_{\mathrm{alt}}(m, 2h) = \frac{\prod_{j=0}^{2h-1}(2^m - 2^j)}{2^{h^2}\prod_{i=1}^h(2^{2i}-1)}$ (independent of `alternating_rank_counts`).
2. The `RM(1,4)` dual (`RM(2,4)`) weight enumerator by **exhaustive enumeration of all $2^{11} = 2048$ codewords** (confirming `{0:1, 4:140, 6:448, 8:870, 10:448, 12:140, 16:1}`).
3. Exact `Fraction` $\overline M_t(q_0)$, $\widehat f_k > 0$, and $\widehat f_k \le \widehat f_0 \beta \gamma^k$ ($k = 1, \dots, p$).
4. **Two-sided exact-integer DP bracketing** ($D_s = 10^{22}, D_c = 10^{14}$, running both `floor` and `ceil` recursions!) to prove $S_{\mathrm{lo}} \le S_{\mathrm{tilt}} \le S_{\mathrm{hi}}$ with zero possibility of rounding-direction error.
5. Every strict inequality leading into `S41807`: $2^{-\lambda} < q_0$ (strict $\implies M(2^{-\lambda}) < M(q_0)$ strictly since $\dim \mathcal C_p > 0$), $\overline M_{\mathrm{tot}} < U_M < 2^{n_1/d_1}$, $S_{\mathrm{hi}} < U_S < 2^{n_2/d_2}$ (hence $I_{\mathrm{lb}} < I_{\mathrm{blk}}$ strictly, so $I'_{\mathrm{tot}} = N I_{\mathrm{lb}} < I_{\mathrm{tot}}$ satisfies `S41807`'s strict hypothesis $0 < I' < I$), admissibility $0 < v/(1 + u - R_{\mathrm{lb}}) < 1$, and $T_{0,\mathrm{tot}} = N(2K_{\mathrm{blk}} + s)$.

**Independent Re-Derivation Results:**

| Quantity | Cert 1 (`RM(1,4)^4`, $p=4$, `S41807` verbatim) | Cert 2 (`RM(1,4)+Rep_2^6`, $p=7$, Line 02 Thm 4) |
|---|---|---|
| Exact $\overline M_{\mathrm{tot}}$ vs $U_M$ | `12.9698009084` $< 12969801/10^6 < 2^{36971/10000}$ | `18.0485578343` $< 180485579/10^7 < 2^{41739/10000}$ |
| Two-sided bracket $[S_{\mathrm{lo}}, S_{\mathrm{hi}}]$ | `[2.6643486576, 2.6643486576]` (rel. gap `1.02e-21`) | `[1097.3314242149, 1097.3314242149]` (rel. gap `7.31e-22`) |
| Exact $S_{\mathrm{hi}} < U_S < 2^{n_2/d_2}$ | $< 2664349/10^6 < 2^{707/500}$ | $< 43893257/40000 < 2^{101/10}$ |
| Exact $c_T$ lower bound reproduced | **`21793579920 / 1622072424733`** (`0.013435639240`) | **`25468775397 / 1893904114669`** (`0.013447763907`) |

### 1.4 Audit of `verify_line11.py` (`PASS`)

Executed `uv run --with numpy python -u scripts/run_capped.py --gib 1 --floor 10 attacks/round66-exponent-push/verify_line11.py`: **exit 0 in 4.86s, peak RSS 0.10 GiB**.
- Every certified inequality in `verify_tilted_dual_markov_cert` and `verify_check4a_rm15_t3_s26` uses pure Python integers / `Fraction` (zero floating-point operations). Every `ceil_div` rounds upward on non-negative terms, guaranteeing $S_{\mathrm{ub}} \ge S_{\mathrm{tilt}}$.
- `exhaustive_verify_code_divisibility` verifies the necessary and sufficient generator conditions for all $2^r$ codewords ($8 \mid |g_i|, 4 \mid |g_i \wedge g_j|, 2 \mid |g_i \wedge g_j \wedge g_k|$ for 8-divisibility; $2 \mid |g_i|, 2 \mid |g_i \wedge g_j|, 2 \mid |g_i \wedge g_j \wedge g_k|$ for $C^{\star 2} \subseteq C^\perp$).
- `direct_mod8_verify` genuinely verifies (C1)–(C4) and direct $\mathbb Z/8\mathbb Z$ phases (both unsigned $+T$ and random signed $+T/-T^\dagger$) against explicit diagonal Cliffords with zero mod-2 shortcuts.
- *Minor non-blocking code hygiene notes:* (i) `verify_tilted_dual_markov_cert` does not assert `N % 16 == 0` / `N % 2 == 0` (exact for $N = 256$); (ii) `verify_check4b_rm28_t10` omits `bit_rank(np.hstack([G_V_symp, G_Z]).T) == 2*k_tot + 37` (automatically implied by (C4) on 266 active pairs); (iii) print line 957 attaches `+6.38%` next to the certified `RM(1,5)` number `0.012500593` and mislabels `0.011759` as the all-non-overlapping ceiling (see Section 3.2).

---

## Section 2: Audit of Theorem A & Corollary A.1 (`PASS WITH MINOR FIXES`)

### 2.1 Genuine Statement & Proof-Reduction Bug (Inactive Swap Pairs)

Theorem A (lines 62–66) claims for **ANY** $Z$-checked linear encoding $(G_V, G_Z)$ in systematic form on base code $U$ (without assuming all $k$ pairs are active) that *"Every column multiplicity $n_a := |\{t \in [2k] : y_t = x(a)\}|$ is even ($n_a = 2 b_a$)"*. Its proof (line 70) attempts to reduce to the active case by writing:
> *"Without loss of generality (Line 03 Theorem 2(1)), drop any inactive swap pairs ($h_j = 0$), which only shrinks $k$ and $T_0$ while preserving $H_{\mathrm{act}}(z)$ and $Z^{\star 2} \subseteq (Z + V)^\perp$; thus assume all $k$ pairs are active."*

**Both the literal statement without "all pairs active" AND the line 70 WLOG reduction are FALSE:**
1. **Explicit counterexamples to literal Bullet 1 (verified in Python):** On $U = \mathrm{RM}(1,4)$ ($s = 16, r = 5, d_2 = 11$, satisfying Hypotheses 1–3):
   - $W = I_{16}$ ($k = 8, T_0 = 32$, all 8 pairs inactive, $H = \mathbf 0$) satisfies (C1)–(C4) with **$n_a = 1$ (ODD)** for every $a \in [16]$.
   - $W = [I_{16} \mid I_{16} \mid I_{16}]$ ($k = 24, T_0 = 64$, 16 active pairs with swap columns $\{x(a)\}_{a=1}^{16}$ and 8 inactive pairs formed from the 16 radical vectors $e_a + e_{a+16} + e_{a+32}$) satisfies (C1)–(C4) identically (explicitly verified!) with **$n_a = 3$ (ODD)** for every $a \in [16]$.
2. **Why line 70's reduction fails:** In Line 03 Theorem 2(1), dropping $k_{\mathrm{inact}}$ inactive pairs shrinks $V \to V_{\mathrm{act}} \subset \mathbb F_2^{T_0}$ while keeping **$T_0$ fixed** (NOT shrinking $T_0$!). Re-putting $(V_{\mathrm{act}}, Z)$ into systematic form **increases** the bottom code length from $s$ to $s' = T_0 - 2k_{\mathrm{act}} = s + 2k_{\mathrm{inact}} > s$, replacing $U$ by a longer non-tight code $U'$ (e.g., $(U, U)$ of length $32$ in our counterexamples) that **no longer satisfies Hypotheses 1–3**!
   - Also minor typo on line 56: states "four hypotheses" then enumerates 1, 2, 3.

### 2.2 Clean Fix & Full Verification of Steps 1–4 and Corollary A.1

**Required fix:** Add the hypothesis **"with all $k$ swap pairs active ($h_j \neq 0$ for all $j \in [k]$)"** to the statement of Theorem A (and remove the invalid line 70 reduction).

Under this hypothesis, **Steps 1–4 of Theorem A's proof are 100% airtight and genuinely beautiful:**
- **Step 1:** $\ker(\Phi) = (U^{\star 2})^\perp = U$ (since $U \subseteq (U^{\star 2})^\perp$ and $\dim(U^{\star 2})^\perp = s - d_2 = r = \dim U$) plus Hypothesis 2 gives unique $W = E + C$ with $c_t \in U$.
- **Step 2:** Over $\mathbb F_2$, $(C^T D(u) C)_{t, t'} = |c_t \wedge u \wedge c_{t'}| \equiv 0 \pmod 2$ and $\mathrm{diag}(E^T D(u) C + C^T D(u) E) = 0$, giving $B(z) = J(u) + E^T D(u) C + C^T D(u) E$ identically on all entries. Rank subadditivity gives $2|H(z)| \le \sum_a 2\lfloor n_a/2 \rfloor u_a + 2\dim(U|_{\mathrm{supp}(u)})$, expectation over uniform $z$ gives $n_0 + |m_{\mathrm{odd}}| \le 4\mathbb E_u[\dim(U|_{\mathrm{supp}(u)})]$, and (C1) gives $m_{\mathrm{odd}} \in (U^{\star 3})^\perp \implies m_{\mathrm{odd}} = \mathbf 0$ by Hypothesis 3.
- **Step 3:** On $L = \ker(E_{\mathrm{in}}) \oplus \mathbb F_2^{I_{\mathrm{out}}}$ ($\mathrm{codim}(L) = |S_u^+|$), $B(z)|_{L \times L}$ reduces to $x^T y$ on $\bigoplus_{a \in S_u^+} K_a$, where each even-length $K_a$ has 1D radical $\mathrm{span}(\mathbf 1_{2 b_a})$, so $\mathrm{rank}(B(z)|_{L \times L}) = N_{\mathrm{in}} - 2|S_u^+|$ and extending by $\mathrm{codim}(L) = |S_u^+|$ yields $2|H(z)| \le N_{\mathrm{in}} = \sum_a 2 b_a u_a$ pointwise!
- **Step 4:** Taking expectation forces $n_0 = 0$ and $|H(z)| = \sum_a b_a (x(a)\cdot z)$ for all $z$; Walsh–Hadamard inversion $-2^{-(r-1)}\sum_z |H(z)|(-1)^{v \cdot z} = |\{j : h_j = v\}|$ proves multiset identity $\{h_1, \dots, h_k\} = \{x(a)^{b_a}\}$.
- **Corollary A.1 (`RM(d, 3d+1)`, all $d \ge 1$):** All three hypotheses verified cleanly: $s = r + d_2$ by binomial symmetry, $\mathcal X(\mathrm{RM}(d, 3d+1)) = \{0\} \cup \{\mathrm{ev}_p\}$, $(U^{\star 3})^\perp = \{\mathbf 0, \mathbf 1_s\}$, $4\mathbb E = 125/8 = 15.625 < 16$ at $d = 1$, and for all $d \ge 2$ we verified algebraically that $p_d := r/s$ satisfies $2^{3d+4}(p_{d+1} - p_d) = \binom{3d+1}{d+1} - 4\binom{3d+1}{d} - \binom{3d+1}{d-1} < 0$ (since $\binom{3d+1}{d+1}/\binom{3d+1}{d} = \frac{2d+1}{d+1} < 2 < 4$), so $4r/s \le 116/128 < 1$ for every $d \ge 2$.

---

## Section 3: Audit of Check 3 (`Cub7_s40` / `Cub7_s48`), Theorem B, and Theorem D

### 3.1 Check 3 / Theorem 2.1 (`Cub7_s40`, `Cub7_s40+1`, `Cub7_s48` & Repaired Thm 5) — **`PASS`**

Independently evaluated the explicit cubic polynomials $f_{40}(x)$ (line 125) and $f_{48}(x)$ (line 130) from the report text:
- `Cub7_s40`: exact shape $(40, 7)$, mod-2 self-triorthogonal ($|u_i \wedge u_j \wedge u_k|$ even for all $i \le j \le k$), $d_2 = 28 \implies s - d_2 = 12$, packs $m = 14 > 12$ linearly independent buckets ($\eta = 0.350 > 1/3$), cleanly refuting Line 03 Open Problem 1 ($m \le s - d_2$).
- `Cub7_s40+1`: $(40, 8)$, $d_2 = 29 \implies s - d_2 = 11$, packs $m = 12 > 11$.
- `Cub7_s48`: $(48, 7)$, mod-2 self-triorthogonal, $d_2 = 28$, packs $m = 20$ ($\eta = 20/48 = 5/12 = 0.4167 > 1/3$).
- `build_repaired_thm5_code` faithfully implements Line 20's repaired raw all-ones bucket sum $s_a = \sum_{r=1}^{2 b_a} v_{a, r}$ and simultaneous $\hat y^{(i)}_\ell$ shift, verified directly mod-8 (unsigned & signed) for $b = (1,1), (2,2)$, and mixed $b_a \in \{0, 1, 2\}$.

### 3.2 Theorem B & Corollaries B.1–B.2 (Odd-Multiplicity Punctured Compression) — **`PASS WITH MINOR FIXES`**

**What is 100% Proved:**
- **Theorem B in the zero inter-pair overlap case** (used by both Corollary B.1 and Corollary B.2) is **100% airtight** for all $b_a \ge 0, b'_u \ge 0$: the diagonal of Hypothesis 1 ($\sum_{a \in g^{(u)}} x(a) x(a)^T = x(u) x(u)^T$) automatically forces $\sum_{a \in g^{(u)}} x(a) = x(u)$, guaranteeing $\mathrm{rank}(C|_S) = r$ without needing $2t < d(C)$; (C1) cancels via $(2 b'_u + 1) \equiv 1 \pmod 2$ restoring the punctured $P$-terms inside $\sum_{a \in [L]} x(a)^{\otimes 3} = 0$; and the symplectic basis change on $\{e^{(u)}_0, \dots, e^{(u)}_{2 b'_u}\}$ has $\mathbb F_2$-determinant $1 + 2 b'_u \equiv 1 \pmod 2$ and cleanly decouples all base, extra-pair, and odd pairs (including when $b_a = 0$). *(Minor wording note in lines 169 & 171: $B(\tilde e^{(u)}_r, \tilde e^{(u)}_{r'}) = x(u)$ arises from $3 x(u) \equiv x(u)$ across $(r, r'), (r, 0), (0, r')$ rather than "solely at index $e^{(u)}_0$", and $B(\tilde e^{(u)}_r, \hat e^{(u)}_0) = 4 b'_u x(u) \equiv 0$; final identities are exact.)*
- **Corollary B.1 (`RM(1,5)`, $t = 3, s = 26, k = 35, T_0 = 96$):** Construction, all 12 zero cross-overlaps, direct mod-8 verification, exact weight enumerator `{0:1, 16:30, 19:32, 32:1}`, exact rational certificate
  $$c_{\mathrm{odd}}(\mathrm{RM}(1, 5)) \;\ge\; \frac{422{,}837{,}345}{33{,}825{,}382{,}368} \;=\; 0.012500593\ldots,$$
  and the exact sharpness proof **$t_{\max}(\mathrm{RM}(1,5)) = 3$** are all **100% verified**! *(Minor proof completeness note on line 188: explicitly note why $\dim(W) = 2t$ — if $\sum_{u \in P} \lambda_u \mathrm{lt}_2(c^{(u)}) = 0$ with $\lambda \neq 0$, then $\lambda$ lies in the common radical $\bigcap_{\alpha} \ker G(\alpha)$, forcing an inactive swap column $h_i = 0$.)*
- **Corollary B.2 (`RM(2,8)`, $t = 10, s = 236, k = 266, T_0 = 768$):** The $\Lambda^3(\mathbb F_2^8)$ complementary-split construction, all 180 identically zero cross-overlaps, and 100% direct mod-8 verification are **100% verified**.

**THREE Genuine Bugs / Numerical Errors Caught in Section 3:**
1. **Bug B-1 (Theorem B general triangular-overlap Hypothesis 2, line 153 — FALSE AS STATED):**
   Line 153 allows arbitrary $\sum_{a \in g^{(u_i)} \cap g^{(v_j)}} x(a) \in \{0, h_j\}$ for all $u_i \in \{p_i, q_i\}, v_j \in \{p_j, q_j\}$ ($j < i$).
   - *Counterexample at $t = 2$:* If $B(\hat p_2, \hat p_1) = h_1$ and $B(\hat q_2, \hat q_1) = h_1$ (other cross-overlaps $0$), decoupling $\tilde p_2 = \hat p_2 + \hat q_1, \tilde q_2 = \hat q_2 + \hat p_1$ shifts $B(\tilde p_2, \tilde q_2) = h_2 + h_1 \neq h_2$ (and vanishes completely when $h_1 = h_2$!).
   - *Counterexample at $t = 3$ (fails (C4) altogether!):* Take linearly independent $h_1, h_2, h_3$ with $B(\hat p_2, \hat p_1) = h_1$, $B(\hat p_3, \hat p_2) = h_2$, $B(\hat p_3, \hat q_1) = h_1$ (all other inter-pair overlaps $0$). Every inter-pair overlap satisfies Hypothesis 2 verbatim, yet evaluating $\mathrm{rank}(M(h))/2$ over all $h \in \mathbb F_2^3$ gives $0 + 2 + 1 + 1 + 2 + 2 + 2 + 3 = \mathbf{13} \not\equiv 0 \pmod 4$, proving $M(z)$ is **not simultaneously symplectic-diagonalizable at all**!
   - *Required fix:* Restrict Hypothesis 2 either to **all inter-pair overlaps $= 0$** (sufficient for B.1 & B.2) or to the **one-sided triangular condition** $B(\hat p_i, \hat p_j) = B(\hat p_i, \hat q_j) = B(\hat q_i, \hat q_j) = 0$ and $B(\hat q_i, \hat p_j) \in \{0, h_j\}$ for all $j < i$ (where $\tilde p_i = \hat p_i$ and $\tilde q_i = \hat q_i + \sum_{j < i} \alpha_{ij} \tilde q_j$ decouples cleanly while preserving all $h_i$).
2. **Bug B-2 (Corollary B.1 `RM(1,5)` baseline mislabeling, lines 29, 41, 185–186):**
   Line 186 claims `0.011759` (`0.0117586`) is *"the unconditional Transitive Jensen ceiling of all non-overlapping `RM(1,5)` encodings"*. Independent computation on `RM(1,5)` (`{0:1, 16:62, 32:1}`) gives:
   - Pure $b \equiv 1$ non-overlapping: **`0.011757634`** (this is where `0.011758` and `+6.38%` unrounded / `+6.32%` certified came from!).
   - Non-overlapping uniform integer $b \in \{1, 2\}$ max: **`0.011873901`** ($> 0.011759$).
   - True unconditional **Transitive Jensen ceiling** over all $b \in \mathbb R_{\ge 0}^{32}$: **`0.011939675`** (at $K \approx 41.003$, $b_{\mathrm{avg}} \approx 1.2814$).
   - *Fix:* Replace `0.011759` / `+6.38%` with **`0.011940` (`+4.70%` certified / `+4.76%` unrounded over the true Transitive Jensen ceiling; `+6.32%` / `+6.38%` over pure $b \equiv 1$)**. The breakthrough still stands decisively!
3. **Bug B-3 (Corollary B.2 `RM(2,8)` $t = 10$ unverified exponent overestimate, lines 42 & 202):**
   Line 11 claims `~0.012663` (`+2.74%` vs non-overlapping max `0.012325`), which is not checked by `verify_line11.py`. Using exact bordering of $\mathrm{Alt}_8(\mathbb F_2)$ from the $2 \times 2$ block $\{x_6, x_7\}$, we computed the **exact $2^{37}$-codeword joint weight distribution** $(|z|_{\mathrm{RM}(2,8)}, z_{x_6 x_7})$:
   - Non-overlapping `RM(2,8)` uniform $b \in \{1, 2\}$ max: **`0.012325`** (matches Line 11); unconditional Transitive Jensen ceiling: **`0.012386`**.
   - Exact exponent of Corollary B.2's Check 4b code ($k = 266, T_0 = 768$, 10 identical copies of $h_i = e_{x_6 x_7}$): **`0.012468`** (`+1.16%` vs `0.012325`, **`+0.67%`** vs the unconditional Transitive Jensen ceiling `0.012386`!).
   - Even optimizing mixed $b \in \{1, 2\}$ on the 256 original coordinates alongside the 10 identical copies of $e_{x_6 x_7}$, the Transitive Jensen upper bound is **`0.012576 < 0.012663`**. (The `0.012663` figure overestimates by ignoring the weight-2 dual collisions among the 10 identical swap columns.)
   - *Fix:* Replace `~0.012663` (`+2.74%`) with **`0.012468`** (`+1.16%` vs `0.012325`, `+0.67%` vs `RM(2,8)` Transitive Jensen ceiling `0.012386`).

### 3.3 Theorem D (Exact $\alpha = s/r$ Ceilings & `0.014` Wall) — **`PASS WITH MINOR FIXES`**

Re-derived from scratch: $\tau = 2 + s/k \ge 2 + (s/r) R = 2 + \alpha R$, and $\frac{\partial}{\partial R}\frac{R}{(2 + \alpha R)(1 + u - R)} = \frac{2(1+u) + \alpha R^2}{(2 + \alpha R)^2(1+u-R)^2} > 0$, so maximizing $c(u, R)$ over $0 < R \le 1 - \log_2(1 + 2^{-\lambda(u)})$ occurs at $R = R_{\max}(u)$ (where admissibility $0 < v/(1+u-R) < 1$ holds throughout).
- **Exact `0.014` threshold verified:** $\alpha = 4.889611$ ($\rho = 0.204515$), matching `4.890` / `0.2045`.
- **Headline ceilings verified identically:** Unconditional $\alpha = 2$ (`0.016342`), conditional $\alpha = 3$ (`0.015412`), `RM(2,7)` (`0.014321`), `RM(2,8)` full (`0.012821`) & compressed (`0.013673 < 0.014`), `RM(3,10)` (`0.013426 < 0.014`), and `Cyclic [86,17]` compressed (`0.014201`).
- **Six minor numerical slips in the Table (lines 299–306) to correct:**
  - `RM(1,4)` ($\alpha = 3.2$): **`0.015244`** (claimed `0.015247`).
  - `Tensor[128,31,8]`: full **`0.014524`** (claimed `0.014526`), compressed **`0.014812`** (claimed `0.014817`).
  - `Kron[240,69,8]`: **`0.015018`** (claimed `0.015024`).
  - `BC(Steane7, RM27)`: full **`0.012546`** (claimed `0.01246`, off by $+8.6 \times 10^{-5}$), compressed **`0.013515`** (claimed `0.01349`, off by $+2.5 \times 10^{-5}$).
  - `Cyclic [86,17]` full: **`0.013890`** (claimed `0.013888`).

---

## Sharpest Next Mathematical Move

Both Cert 1 (`0.013435639240`, pure `S41807`) and Cert 2 (`0.013447763907`, Line 02 `Thm 4`) are 100% ready for ledger promotion (after applying the clean fixes to Theorems A, B, D). To push punctured-glue even closer to — or past — `0.0135+` inside the $Z$-checked framework, the sharpest immediate moves are: (1) check whether punctured-glue on `RM(2,7)` at $N = 512$–$1024$ with mixed outer codes (or higher-rate $d^\perp \ge 4$ mod-2 self-triorthogonal outer codes, or $b_p \ge 1$ overlapping buckets on non-`RM(2,7)` inner codes) can squeeze past `0.01345+`; and (2) to actually break `0.014` (`S41810`), Theorem D proves one must either construct a **non-cyclic** mod-2 self-triorthogonal code with $\alpha_{\mathrm{comp}} < 4.89$ and $d^\perp \ge 6$–$8$, or leave $Z$-checked encodings altogether (non-diagonal gadgets / higher-dimensional / $q$-ary swap geometries).
