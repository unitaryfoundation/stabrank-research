# Round 66 — Wave 3, Line 28: Independent Adversarial Referee Audit #1 of Line 11's New All-Time Records on $c_T$

**Date:** 2026-11-27  
**Role:** Independent `math-referee` (Referee #1)  
**Target Under Audit:**
- Report: [`attacks/round66-exponent-push/11-overlapping-buckets-on-RM27-RM28-and-high-distance-codes.md`](file:///Users/farrokhlabib/Documents/github/stabrank-research/attacks/round66-exponent-push/11-overlapping-buckets-on-RM27-RM28-and-high-distance-codes.md)
- Exact Verifier: [`attacks/round66-exponent-push/verify_line11.py`](file:///Users/farrokhlabib/Documents/github/stabrank-research/attacks/round66-exponent-push/verify_line11.py)
- Baselines Checked Against: `ledger/cards/S41803`–`S41809`, `attacks/round65-exponent/verify-exponent.py`, Line 02 (`Thm 4`), Line 03 (`Thm 1`–`Thm 5`), and Line 20 (Wave 1 referee audit & repaired Theorem 5).

---

## Executive Headline Verdict

**BOTH NEW ALL-TIME CERTIFIED EXACT-RATIONAL WORLD RECORDS FOR $c_T$ STAND 100% IRONCLAD (`PASS`)!**

1. **Certificate 1 (Pure Triply-Even — 100% inside ledger theorem `S41807` verbatim, zero new theorems):**
   $$c_T \;\ge\; \frac{21{,}793{,}579{,}920}{1{,}622{,}072{,}424{,}733} \;=\; \mathbf{0.013435639240\ldots} \qquad \text{\textbf{— PASS (100\% IRONCLAD)}}$$
   Every algebraic hypothesis of `S41807`, the deterministic dimension formula (zero possibility of rank collapse), exact 8-divisibility, Walsh–Hadamard dual identity, $(\beta, \gamma)$-tilted hypergeometric Dual Markov Chain, first-moment cancellation of $2^{\sum \dim B_i - pN}$, and every integer/rational inequality in `verify_line11.py` were re-derived from scratch and independently verified (including exact small-$N$ enumeration with $0$ discrepancy and independent 12-digit exact `[S_lb, S_ub]` bracketing at $N = 256$).

2. **Certificate 2 (Mod-2 Self-Triorthogonal — via Line 02 `Thm 4` / Line 03 `Thm 1`, audited PASS in Line 20):**
   $$c_T \;\ge\; \frac{25{,}468{,}775{,}397}{1{,}893{,}904{,}114{,}669} \;=\; \mathbf{0.013447763907\ldots} \qquad \text{\textbf{— PASS (100\% IRONCLAD)}}$$
   Exact mod-2 self-triorthogonality $\mathcal C_7^{\star 2} \subseteq \mathcal C_7^\perp$, positive integer weights $b_a \in \{1, 2\}$ (avoiding Line 20's $b_i = 0$ edge case completely), zero hidden $T$-gate/sign/ancilla overhead ($T_0 = 2K + L$), deterministic dimension $6480$, exact Markov chain, and exact integer inequalities all check out 100%.

3. **Companion Theorems (`Theorems A, B, D`) & `Cub7_s40`/`Cub7_s48`:**
   - **Theorem 2.1 (`Cub7_s40`, `Cub7_s40+1`, `Cub7_s48` refutation of $m \le s - d_2$ & repaired Thm 5):** **`PASS`** (100% verified).
   - **Theorem A (`RM(d, 3d+1)` rigidity):** **`PASS WITH MINOR FIXES`** — the active-pairs rigidity proof (Steps 1–4) is **100% airtight**, but **Bullet 1 is literally FALSE when inactive swap pairs ($h_j = 0$) are allowed** (explicit mod-8 verified counterexample on `RM(1,4)` with ALL $n_a = 3$ odd!), and **line 70's WLOG step dropping inactive pairs is broken** (Line 03 Thm 2(1) keeps $T_0$ fixed and enlarges $s$, changing the base code $U$). Clean 1-line fix supplied below.
   - **Theorem B & Corollaries B.1–B.2 (Odd-Multiplicity Punctured Compression):** **`PASS WITH MINOR FIXES`** — the zero-cross-overlap construction (used in both `RM(1,5)` $t=3$ and `RM(2,8)` $t=10$) and the exact rational `RM(1,5)` certificate (`0.012500593`) and $t_{\max}(\mathrm{RM}(1,5)) = 3$ proof all **STAND**, **HOWEVER**:
     1. **Hypothesis 2's general nonzero inter-pair overlap clause ($\in \{0, h_j\}$) is FALSE** at $t = 2$ (shifts $h_2 \mapsto h_2 + (\alpha\delta+\beta\gamma)h_1$, potentially killing Pair 2) and **unfixably breaks (C4) at $t = 3$** (rank jumps from $2$ to $4$)! Clean repair supplied.
     2. **Cor B.1 numerical error:** `0.011759` is only the constant-$b=1$ value (`0.01175763`), NOT `RM(1,5)`'s Transitive Jensen ceiling (`0.01193967` at $K \approx 41$); `0.012500593` still smashes it by **`+4.70%` certified (`+4.76%` unrounded)** rather than `+6.38%`.
     3. **Cor B.2 numerical overstatement:** Check 4b's verified `RM(2,8)` $t=10$ code (10 identical copies of $h_i = e_{x_6 x_7}$) actually achieves **`0.01246833`** (`+1.16%` vs `0.012325`, `+0.67%` vs `RM(2,8)`'s TJ ceiling `0.012386`), or `0.012522` with mixed $b \in \{1,2\}$ — **NOT `0.012663` (`+2.74%`)**, which came from treating the 10 new swap columns as independent rather than identical!
   - **Theorem D ($\alpha = s/r$ ceilings & `0.014` wall):** **`PASS WITH MINOR FIXES`** — core inequality and all `Can Break 0.014?` conclusions stand; needs a subcode caveat for $\alpha_{\mathrm{comp}}$ when $r_{\mathrm{eff}} < r$, plus 6 small numerical table fixes ($2\times 10^{-6}$ to $8.6 \times 10^{-5}$).

---

## Master Verdict Table

| Item / Artifact | Verdict | Headline Audit Finding |
|---|---|---|
| **Cert 1 (`0.013435639240`, Pure `S41807`)** | **PASS** | **100% IRONCLAD.** All `S41807` hypotheses, deterministic $\dim = 6720$, exact 8-divisibility, WH dual Markov chain, and exact integer inequalities independently verified & bracketed to 12 digits. |
| **Cert 2 (`0.013447763907`, Mod-2 Triorth)** | **PASS** | **100% IRONCLAD.** Exact $\mathcal C_7^{\star 2} \subseteq \mathcal C_7^\perp$, deterministic $\dim = 6480$, all $b_a \in \{1,2\}$ (no $b_i=0$ edge case), Line 02 Thm 4 $T_0=2K+L$, and exact integer inequalities independently verified & bracketed to 12 digits. |
| **Theorem C (Punctured-Glue + Dual Markov Chain)** | **PASS** | **100% PROVED.** Verified against exact exhaustive enumeration on $N=4, 8$ (`RM(1,3)`, `RM(1,4)`, `Rep_2`, `Rep_4`) with **0.000000 discrepancy** on $\overline M_t$, WH identity, and $S_{\mathrm{tilt}}$. Bonus overlapping-bucket claim & Remark 4.1 $\mathrm{Rep}_2$ uniqueness also verified! |
| **`verify_line11.py`** | **PASS** | Runs cleanly in `3.83s` (`0.10 GiB` RSS, exit `0`), zero floats in any certified inequality. Minor code-hygiene suggestions (assert `N%16==0`, `rank(P_mat)` in Check 4b, fix `0.011759` comment in Check 4a). |
| **Theorem 2.1 (`Cub7_s40`, `Cub7_s48`, Repaired Thm 5)** | **PASS** | **100% PROVED & VERIFIED.** Refutes $m \le s - d_2$ (`m=14>12`, `m=12>11`) and $\eta \le 1/3$ (`20/48=5/12`); polynomial formulas, ranks, and repaired Thm 5 ($b_a \ge 2$) all confirmed. |
| **Theorem A & Cor A.1 (`RM(d, 3d+1)` Rigidity)** | **PASS WITH MINOR FIXES** | Active-pairs core (Steps 1–4) is **100% airtight**. **BUG caught:** Bullet 1 (*all $n_a$ even*) is FALSE with inactive pairs (explicit mod-8 verified `RM(1,4)` counterexample with all $n_a=3$ odd), and line 70's WLOG reduction via Line 03 Thm 2(1) breaks $s$ and $U$. Fix: add active-pairs hypothesis. |
| **Theorem B (Odd-Multiplicity Compression)** | **PASS WITH MINOR FIXES** | Zero-cross-overlap core is **100% airtight** (including $b_a=0$, and $\dim U = r$ holds automatically). **BUG caught:** Nonzero inter-pair overlap clause ($\in \{0, h_j\}$) is **FALSE** at $t=2$ and breaks (C4) at $t=3$. Fix: require zero (or one-sided $q_j$-free) inter-pair overlaps. |
| **Cor B.1 (`RM(1,5)` $t=3$ Cert & Sharpness)** | **PASS WITH MINOR FIXES** | Exact cert `422837345/33825382368 = 0.012500593` & $t_{\max}=3$ proof **STAND** (add 1-line $\dim W = 2t$ justification). **Numerical fix:** true `RM(1,5)` TJ ceiling is `0.01193967` (not `0.011759`, which is $b\equiv 1$), so gain is `+4.70%` certified / `+4.76%` unrounded (still strictly beats all non-overlapping!). |
| **Cor B.2 (`RM(2,8)` $t=10$ Construction)** | **PASS WITH MINOR FIXES** | Explicit $t=10, s=236, k=266, T_0=768$ mod-8 construction & `P_mat` invertibility (`532/532`) **PASS**. **Numerical error caught:** exact exponent of Check 4b's 10-identical-$e_{x_6 x_7}$ code is **`0.01246833`** (`+1.16%` vs `0.012325`, or `0.012522` with mixed $b$), **NOT `0.012663` (`+2.74%`)**! Still beats `RM(2,8)`'s TJ ceiling `0.012386`. |
| **Theorem D ($\alpha = s/r$ Ceilings & `0.014` Wall)** | **PASS WITH MINOR FIXES** | Core bound & all `Can Break 0.014?` verdicts **STAND** (`alpha = 4.889611` wall exact). Add $r_{\mathrm{eff}} = r$ caveat for $\alpha_{\mathrm{comp}}$ (subcodes can have smaller $\alpha_{\mathrm{comp}}$) and fix 6 small table entries. |

---

## Section 1: Deep Adversarial Audit of Theorem C, Certificate 1, and Certificate 2

### 1.1 Exact Punctured-Glue Construction & Impossibility of Dimension Collapse (`Theorem C(1)`)
We re-derived the construction from scratch specifically hunting for permutation-dependent rank/dimension drop:
- Let $C \subseteq \mathbb F_2^L$ have dimension $r_C$, minimum distance $d(C)$, and dual distance $d^\perp(C)$, with $1 \le p < \min(d(C), d^\perp(C))$.
- For any ordered $p$-tuple $P^{(c)} = (P^{(c)}_1, \dots, P^{(c)}_p)$ of distinct coordinates in $[L]$, the coordinate evaluation map $\mathrm{ev}_{P^{(c)}} : C \to \mathbb F_2^p$ is **always surjective**: any nonzero $a \in \mathbb F_2^p$ orthogonal to $\mathrm{im}(\mathrm{ev}_{P^{(c)}})$ would yield a nonzero dual codeword in $C^\perp$ of weight $\le p < d^\perp(C)$, impossible.
- Hence the product map $\mathrm{ev}_P : C^N \to (\mathbb F_2^N)^p$ sending $(\tilde u_1, \dots, \tilde u_N) \mapsto (((\tilde u_c)_{P^{(c)}_i})_{c=1}^N)_{i=1}^p$ is **always surjective**, with kernel $\bigoplus_{c=1}^N \ker(\mathrm{ev}_{P^{(c)}})$ of exact dimension $N(r_C - p)$.
- Setting $\widetilde{\mathcal C}_p := \mathrm{ev}_P^{-1}(B_1 \times \cdots \times B_p) \subseteq C^N$, exactness yields
  $$\dim(\widetilde{\mathcal C}_p) \;=\; N(r_C - p) + \sum_{i=1}^p \dim(B_i)$$
  for **every** choice of $B_1, \dots, B_p$ and $P^{(1)}, \dots, P^{(N)}$.
- The restriction map $\Phi : \widetilde{\mathcal C}_p \to \mathbb F_2^{Ns}$, $\Phi(\tilde u_1, \dots, \tilde u_N) = (\tilde u_1|_{S^{(1)}}, \dots, \tilde u_N|_{S^{(N)}})$ has image identically equal to $\mathcal C_p$ (independent of the choice of dual lifts $f^{(c)}_i$).
- **Injectivity (no dimension collapse possible):** If $\Phi(\tilde u_1, \dots, \tilde u_N) = 0$, then for every $c \in [N]$, $\mathrm{supp}(\tilde u_c) \subseteq P^{(c)}$, so $|\tilde u_c| \le p < d(C)$, forcing $\tilde u_c = 0$. Therefore $\Phi$ is **always an isomorphism**, and
  $$\dim(\mathcal C_p) \;=\; N(r_C - p) + \sum_{i=1}^p \dim(B_{i,0})$$
  is **strictly deterministic** — completely independent of $(\pi_1, \dots, \pi_p)$ and $(P^{(1)}, \dots, P^{(N)})$.
- **Parameter check for `RM(2,7)` ($L = 128, r_C = 29, d = 32, d^\perp = 8$):**
  - Cert 1 ($p = 4 < 8$, $N = 256$, four copies of $\mathrm{RM}(1,4)^{\oplus 16}$ of dim $80$): $L_{\mathrm{tot}} = 256 \cdot 124 = 31{,}744$, $\dim(\mathcal C_4) = 256 \cdot 25 + 4 \cdot 80 = 6{,}720$. Exact!
  - Cert 2 ($p = 7 < 8$, $N = 256$, one $\mathrm{RM}(1,4)^{\oplus 16}$ of dim $80$ + six $\mathrm{Rep}_2^{\oplus 128}$ of dim $128$): $L_{\mathrm{tot}} = 256 \cdot 121 = 30{,}976$, $\dim(\mathcal C_7) = 256 \cdot 22 + 80 + 6 \cdot 128 = 6{,}480$. Exact!

### 1.2 Exact Divisibility, Self-Triorthogonality, & Bonus Claim (`Theorem C(2)`)
- **8-divisibility (Cert 1):** For every $z = \Phi(\tilde u_1, \dots, \tilde u_N) \in \mathcal C_p$ with boundary vectors $b^{(i)} \in B_i$, exact integer summation over the disjoint partitions $[L] = S^{(c)} \sqcup P^{(c)}$ gives
  $$|z| \;=\; \sum_{c=1}^N \big(|\tilde u_c| - |\tilde u_c|_{P^{(c)}}|\big) \;=\; \sum_{c=1}^N |\tilde u_c| - \sum_{i=1}^p |b^{(i)}| \;\equiv\; 0 \pmod 8$$
  whenever $C$ and all $B_i$ are 8-divisible. Both $\mathrm{RM}(2,7)$ (weights in $\{0,32,48,56,64,72,80,96,128\}$) and $\pi_i(\mathrm{RM}(1,4)^{\oplus 16})$ (weights multiples of $8$) are 8-divisible. Every hypothesis of **`S41807` verbatim** is satisfied (linear binary code $\mathcal C_4$, all weights $0 \pmod 8$, all coordinate weights $b_a \in \{1, 2\} \subset \mathbb Z_{\ge 1}$ strictly positive).
- **Mod-2 Self-Triorthogonality (Cert 2):** For any three codewords $z^{(1)}, z^{(2)}, z^{(3)} \in \mathcal C_p$ (including repeated entries $z^{(1)} = z^{(2)}$ or $z^{(1)} = z^{(2)} = z^{(3)}$):
  $$|z^{(1)} \wedge z^{(2)} \wedge z^{(3)}| \;=\; \sum_{c=1}^N |\tilde u^{(1)}_c \wedge \tilde u^{(2)}_c \wedge \tilde u^{(3)}_c| - \sum_{i=1}^p |b^{(1,i)} \wedge b^{(2,i)} \wedge b^{(3,i)}| \;\equiv\; 0 \pmod 2.$$
  Since 8-divisibility implies mod-2 self-triorthogonality (by inclusion-exclusion, $8 \mid |x| \implies 4 \mid |x \wedge y| \implies 2 \mid |x \wedge y \wedge z|$) and $\mathrm{Rep}_2 = \{00, 11\}$ trivially has $|x \wedge y \wedge z| \in \{0, 2\}$, every $\mathcal C_7$ satisfies $\mathcal C_7^{\star 2} \subseteq \mathcal C_7^\perp$. Because all weights $b_a \in \{1, 2\}$ are strictly positive, Line 20's $b_i = 0$ edge case for Line 02 Theorem 4 does not occur; $T_0 = 2K + L$ with zero extra $T$-states, zero sign/ancilla overhead, and exact applicability of `S41803`–`S41807`.
- **Bonus overlapping-bucket claim (line 222) — VERIFIED!** We checked algebraically and computationally on $\mathcal C_2(\mathrm{RM}(1,4); \mathrm{RM}(1,4), \mathrm{Rep}_2^8)$: for any $z, z' \in \mathcal C_p$, $\langle g^{(c,i)}, z \wedge z' \rangle = |f^{(c)}_i|_{S^{(c)}} \wedge \tilde u_c|_{S^{(c)}} \wedge \tilde u'_c|_{S^{(c)}}| \equiv |e_i \wedge \tilde u_c|_{P^{(c)}} \wedge \tilde u'_c|_{P^{(c)}}| = b^{(i)}_c(z) b^{(i)}_c(z') \pmod 2$ (using $C^{\star 2} \subseteq C^\perp$), and for $(c, i) \neq (c', i')$, the overlap is $0$ (disjoint blocks if $c \neq c'$, and $e_i \wedge e_{i'} = 0$ if $c = c'$). *(Tiny edge-case note: the bucket is active iff $b^{(i)}_c \not\equiv 0$ on $B_i$.)*
- **Remark 4.1 (`Rep_2` uniqueness & collision threshold):**
  - Uniqueness of $\mathrm{Rep}_2^{\oplus (N/2)}$ at rate $1/2$: **100% airtight** ($\dim B = N/2$ and $B \subseteq B^{\star 2} \subseteq B^\perp$ force $B = B^{\star 2} = B^\perp$, a Boolean subalgebra containing $\mathbf 1$ with $N/2$ even-sized atoms, forcing every atom to have size $2$).
  - Minor heuristic note on line 254: for typical dual words of weight $N/2$, the expected union size is $(1 - 2^{-p}) N$ rather than $N$, giving the slightly sharper heuristic condition $\sum_i (1 - \rho_i) < -(1 - 2^{-p})\log_2(\beta) - \frac{p}{2}\log_2(\gamma)$ (line 254's formula corresponds to maximal union size $N$; Cert 2 satisfies both with room to spare).

### 1.3 Re-Derivation & Exhaustive Small-$N$ Verification of the $(\beta, \gamma)$-Tilted Dual Markov Chain (`Theorem C(3)`)
We checked every single step of the expectation, Walsh–Hadamard duality, hypergeometric transition, and first-moment cancellation:
1. **Block averaging:** For fixed $(\pi_1, \dots, \pi_p)$ and independent uniform ordered $p$-tuples $P^{(c)}$ and uniform $s_1$-subsets $D^{(c)} \subseteq S^{(c)}$, a fixed $u \in C$ of weight $w$ hits a fixed $y \in \mathbb F_2^p$ of weight $t$ on $P^{(c)}$ with exact probability $\frac{\binom{w}{t} t! \binom{L-w}{p-t}(p-t)!}{\binom{L}{p} p!} = \frac{\binom{w}{t}\binom{L-w}{p-t}}{\binom{L}{p}\binom{p}{t}}$. Conditioned on $u|_{P^{(c)}} = y$, $|u|_{S^{(c)}}| = w - t$, and $d_b(u|_{S^{(c)}}) = 2(w - t) - |u|_{S^{(c)}} \cap D^{(c)}|$ averages to $\overline M_t(q_0)$ independently across $c = 1, \dots, N$.
2. **Walsh–Hadamard inversion & Krawtchouk sign convention:** For $f(y) = \overline M_{|y|}$, $\widehat f(s) = \sum_{y \in \mathbb F_2^p} (-1)^{s \cdot y} \overline M_{|y|} = \sum_{t=0}^p K_t(|s|; p) \overline M_t$ where $K_t(k; p) = \sum_{j=0}^t (-1)^j \binom{k}{j} \binom{p-k}{t-j}$ matches `krawtchouk(t, k, p)` in `verify_line11.py` line 414 verbatim. Character orthogonality over $b^{(i)} \in B_i$ gives the **exact identity**
   $$\mathbb E_{P, D}[M_{\mathcal C_p, D}(q_0)] \;=\; 2^{\sum_{i=1}^p \dim(B_i) - pN} \widehat f_0^N \sum_{s^{(1)} \in B_1^\perp, \dots, s^{(p)} \in B_p^\perp} \prod_{c=1}^N \frac{\widehat f_{|s_c|}}{\widehat f_0}.$$
3. **$(\beta, \gamma)$-tilting & linearity of expectation over $\pi_1, \dots, \pi_p$:** With $\widehat f_k > 0$ and $\widehat f_k / \widehat f_0 \le \beta \gamma^k$ ($k = 1, \dots, p$), every coordinate with $|s_c| = 0$ contributes $1$ and every coordinate with $|s_c| \ge 1$ contributes $\le \beta \gamma^{|s_c|}$, yielding $\prod_c (\widehat f_{|s_c|}/\widehat f_0) \le \beta^{|\bigcup_i \mathrm{supp}(s^{(i)})|} \gamma^{\sum_i |s^{(i)}|}$ (exact at $s^{(1)} = \dots = s^{(p)} = 0$: $1 = \beta^0 \gamma^0$). Crucially, although different codewords within the same $B_i^\perp$ share $\pi_i$, **linearity of expectation** over $(y^{(1)}, \dots, y^{(p)}) \in B_{1,0}^\perp \times \cdots \times B_{p,0}^\perp$ only ever evaluates one codeword from each $B_{i,0}^\perp$ per summand, using $p$ mutually independent uniform permutations $\pi_1, \dots, \pi_p \in S_N$! Therefore the supports $A_i = \pi_i(\mathrm{supp}(y^{(i)}))$ are genuinely independent uniform $w_i$-subsets of $[N]$, and $\mathbb E_\pi[\sum \beta^U \gamma^{\sum |s^{(i)}|}] = \sum_{v=0}^N \widetilde W_p[v] \beta^v = S_{\mathrm{tilt}}$ **identically**.
4. **First-moment existence & exact cancellation of $2^{\sum \dim(B_i) - pN}$:** Since $|\mathcal C_p| = 2^{N(r_C - p) + \sum \dim(B_{i,0})}$ is **deterministic** for every $(\pi, P)$, any deterministic realization $(\pi^*, P^*, D^*)$ achieving $M_{\mathcal C^*, D^*}(q_0) \le \mathbb E_{\pi, P, D}[M_{\mathcal C_p, D}(q_0)]$ satisfies
   $$\mathbb E_{z \in \mathcal C^*}\big[2^{-\lambda d_{b^*}(z)}\big] \;<\; \frac{M_{\mathcal C^*, D^*}(q_0)}{|\mathcal C^*|} \;\le\; \frac{2^{\sum \dim(B_i) - pN} \widehat f_0^N S_{\mathrm{tilt}}}{2^{N r_C + \sum \dim(B_i) - pN}} \;=\; \frac{\widehat f_0^N S_{\mathrm{tilt}}}{2^{N r_C}},$$
   where the strict inequality uses $2^{-\lambda} < q_0$ and $d_{b^*}(z) \ge 1$ for all $z \neq 0$ (since $b^*_a \in \{1, 2\}$ and $\dim \mathcal C^* \ge 1$). Dividing by $N$ gives $I_{\mathrm{blk}} > r_C - \log_2(\widehat f_0) - \frac{1}{N}\log_2(S_{\mathrm{tilt}})$ strictly.
5. **Exhaustive Small-$N$ Independent Verification (0.000000 discrepancy!):** We wrote an independent Python script enumerating **all** ordered $p$-tuples $P$, **all** $s_1$-subsets $D$, **all** codewords of $\mathcal C_p$, **all** permutations in $S_N^p$ (via exact orbits), and **all** subset tuples for $S_{\mathrm{tilt}}$:
   - `RM(1,3)`, $N=4, p=2$, $(\mathrm{Rep}_2^2, \mathrm{Rep}_2^2)$, $s_1=2$: $\overline M_t$ exact, WH diff $= 0$, $S_{\mathrm{tilt}}$ diff $= 0$ (`2.40716445`), $\mathbb E_{\text{exact}} = 75.2516 \le 179.5282$, $|\mathcal C_p| = 4096$ exact.
   - `RM(1,3)`, $N=4, p=3$, $(\mathrm{Rep}_4, \mathrm{Rep}_2^2, \mathrm{Rep}_2^2)$, $s_1=1$: $\overline M_t$ exact, WH diff $= 0$, $S_{\mathrm{tilt}}$ diff $= 0$ (`8.58752422`), $\mathbb E_{\text{exact}} = 24.9240 \le 206.6388$, $|\mathcal C_p| = 512$ exact.
   - `RM(1,4)`, $N=4, p=2$, $(\mathrm{Rep}_4, \mathrm{Rep}_2^2)$, $s_1=3$: $\overline M_t$ exact, WH diff $= 0$, $S_{\mathrm{tilt}}$ diff $= 0$ (`2.15040241`), $\mathbb E_{\text{exact}} = 10.5781 \le 17.9013$, $|\mathcal C_p| = 32768$ exact.
   - `RM(1,4)`, $N=8, p=2$, $(\mathrm{RM}(1,3), \mathrm{Rep}_2^4)$, $s_1=3$: $S_{\mathrm{direct}} = S_{\mathrm{tilt}} = 1.76498812$ exact, $\mathbb E_{\text{exact}} = 302.7114$ (400-trial MC $302.7114 \pm 0.0385$) $\le 489.2492$.

### 1.4 Line-by-Line Audit of `verify_line11.py` & Independent 12-Digit Bracketing
- Executed `uv run --with numpy python -u scripts/run_capped.py --gib 1 --floor 10 attacks/round66-exponent-push/verify_line11.py`: **exit 0 in 3.83s, peak RSS 0.10 GiB**, reproducing every output line verbatim.
- Checked `rm2_weights(7)` against `attacks/round65-exponent/verify-exponent.py` (identical algorithm and identical 9-entry weight table `{0:1, 32:10668, 48:5291328, 56:112881664, 64:300503590, 72:112881664, 80:5291328, 96:10668, 128:1}`, independently verified 7-wise independent moments $k = 0..7$ and 8-divisibility).
- Independently brute-forced `RM(1,4)^perp` over all $2^{16}$ vectors in $\mathbb F_2^{16}$, confirming `{0:1, 4:140, 6:448, 8:870, 10:448, 12:140, 16:1}` (`2048` words).
- Verified the inductive invariant $W_j[v] \ge D \cdot \widetilde W_j[v]$ of the `ceil_div` integer DP (lines 430–483): all arguments to `comb` are in-bounds, `k_lo..k_hi` covers every nonzero hypergeometric term, and `ceil_div(a, b)` is exact for $a \ge 0, b \ge 1$.
- **Independent From-Scratch Exact Bracketing (`floor_div` lower bound & `ceil_div` upper bound at $D = 10^{24}, D_0 = 10^{18}$, zero code imported from `verify_line11.py`):**
  - **Cert 1:** $\overline M_{\mathrm{tot}} = 12.969800908358 < U_M = 12.969801 < 2^{36971/10000}$; $S_{\mathrm{tilt}} \in [2.664348657595,\, 2.664348657595] < U_S = 2.664349 < 2^{707/500}$; exact rational lower bound confirmed: **$21{,}793{,}579{,}920 / 1{,}622{,}072{,}424{,}733 = 0.013435639240\ldots$**.
  - **Cert 2:** $\overline M_{\mathrm{tot}} = 18.048557834254 < U_M = 18.0485579 < 2^{41739/10000}$; $S_{\mathrm{tilt}} \in [1097.331424214901,\, 1097.331424214901] < U_S = 1097.331425 < 2^{101/10}$; exact rational lower bound confirmed: **$25{,}468{,}775{,}397 / 1{,}893{,}904{,}114{,}669 = 0.013447763907\ldots$**.
- **Minor code-hygiene remarks on `verify_line11.py`:**
  1. Line 424–425: add `assert N % 16 == 0` (when `p1_rm14 > 0`) and `assert N % 2 == 0` (when `p2_rep2 > 0`) for defensive generality (both hold at $N = 256$).
  2. Line 1062 (Check 4b): add `assert bit_rank(P_mat) == 2 * k_tot` and `assert bit_rank(np.hstack([G_V_symp, G_Z]).T) == 2 * k_tot + 37` (independently verified: `rank(P_mat) = 532/532` and `rank([G_V_symp, G_Z]) = 569/569`).
  3. Lines 22, 937, 957 (Check 4a): update the `0.011759` / `+6.38%` comment to `0.01193967` / `+4.70%` certified (`+4.76%` unrounded) vs `RM(1,5)`'s true Transitive Jensen ceiling (see Section 3.2).

---

## Section 2: Detailed Audit of Theorem A & Corollary A.1 (`RM(d, 3d+1)` Rigidity) — `PASS WITH MINOR FIXES`

### 2.1 What Is 100% Proved (Active-Pairs Core)
Under Hypotheses 1–3 of Theorem A (all three of which we independently verified for $\mathrm{RM}(d, 3d+1)$, $d \ge 1$, in Corollary A.1) **together with the hypothesis that all $k$ swap pairs are active ($h_j \neq 0$ for all $j \in [k]$)**, Steps 1–4 are **100% airtight**:
- Step 1: $s = r + d_2$ forces $\ker(\Phi) = (U^{\star 2})^\perp = U$, giving unique $W = E + C$ with columns of $C$ in $U$.
- Step 2: $U^{\star 2} \subseteq U^\perp$ kills $C^T D(u) C$ identically (diagonal and off-diagonal), leaving $B(z) = J(u) + E^T D(u) C + C^T D(u) E$ over $\mathbb F_2$. Subadditivity of rank plus $\mathbb E[|H(z)|] = k/2$ (which uses **all $k$ pairs active**!) yields $n_0 + |m_{\mathrm{odd}}| \le 4\mathbb E_u[\dim(U|_{\mathrm{supp}(u)})]$, while (C1) puts $m_{\mathrm{odd}} \in (U^{\star 3})^\perp$, forcing $m_{\mathrm{odd}} = \mathbf 0$ ($n_a = 2 b_a$ even).
- Step 3 (Subspace restriction to $L = \ker(E_{\mathrm{in}}) \oplus \mathbb F_2^{I_{\mathrm{out}}}$): Verified every edge case including $S_u^+ = \emptyset$ ($B(z) = 0$) and $b_a = 1$ ($\mathrm{rank}(x^T y|_{K_a}) = 0$). Since $2 b_a$ is even, $\mathbf 1_{2b_a} \in K_a = \mathrm{rad}(K_a)$, giving $\mathrm{rank}(B(z)|_{L \times L}) = N_{\mathrm{in}} - 2|S_u^+|$ and hence $2|H(z)| \le N_{\mathrm{in}} = \sum_a 2 b_a u_a$ pointwise!
- Step 4: Taking expectation gives $n_0 = 0$ and $|H(z)| = \sum_a b_a (x(a) \cdot z)$ identically, and Walsh–Hadamard inversion proves $\{h_1, \dots, h_k\} = \{x(a)^{b_a}\}_{a=1}^s$ as multisets.

### 2.2 Real Bug & Explicit Counterexample When Inactive Pairs Are Allowed
1. **Counterexample to Bullet 1 (line 63):** Bullet 1 claims for *any* systematic $Z$-checked encoding $(G_V, G_Z)$ on $U$ (without assuming all $k$ pairs are active!) that *"Every column multiplicity $n_a$ is even ($n_a = 2b_a$)"*. **FALSE!**
   - Take $U = \mathrm{RM}(1, 4)$ ($s = 16, r = 5$, satisfying all Hypotheses 1–3). Set $k = 24$ ($2k = 48, T_0 = 64$) and let $W \in \mathbb F_2^{16 \times 48}$ contain **$n_a = 3$ (ODD)** copies of $e_a$ for every $a \in \{1, \dots, 16\}$ (or simply $W = I_{16}, k = 8, T_0 = 32, n_a = 1$).
   - Then (C3) holds ($\Phi(e_a) = x(a)x(a)^T$), (C1) holds ($\sum_a (3 + 1) x(a)^{\otimes 3} = 0$), and $B(z) = \bigoplus_{a=1}^{16} u_a (J_3 - I_3)$ simultaneously diagonalizes into $16$ active swap pairs ($x_a = v_{a,1} + v_{a,2}, y_a = v_{a,1} + v_{a,3}$, $h_a = x(a)$) plus $8$ inactive pairs formed from the $16$ radical vectors $r_a = v_{a,1} + v_{a,2} + v_{a,3}$ ($h_j = 0$).
   - Independently verified in Python against (C1)–(C4) and direct $\mathbb Z/8\mathbb Z$ unsigned & signed phase checks: **100% valid encoding in systematic form on `RM(1,4)`, yet every single $n_a = 3$ is odd ($m_{\mathrm{odd}} = \mathbf 1_{16} \neq \mathbf 0$)!**
2. **Broken WLOG reduction on line 70:** Line 70 asserts *"Without loss of generality (Line 03 Theorem 2(1)), drop any inactive swap pairs ($h_j = 0$), which only shrinks $k$ and $T_0$ ... thus assume all $k$ pairs are active."*
   - **Why this fails:** Line 03 Theorem 2(1) restricts $V \to V_{\mathrm{act}}$ inside the **fixed** ambient space $\mathbb F_2^{T_0}$ — it does **NOT** shrink $T_0$! Instead, $2k \to 2k_{\mathrm{act}}$ strictly **increases** the base-code length $s \to s + 2(k - k_{\mathrm{act}})$ (e.g., from `RM(1,4)` of length $16$ to doubled `RM(1,4)` of length $32$), destroying Hypotheses 1–3 of Theorem A!
   - Furthermore, when $n_a = 2 b_a + 1$ is odd, the Step 3 radical on $K_a$ vanishes ($\mathbf 1_{n_a} \notin K_a$), weakening Step 3 to $|H(z)| \le \sum_a \lceil n_a/2 \rceil u_a$, so Step 3 alone does not cover $m_{\mathrm{odd}} = \mathbf 1_s$ with $C \neq 0$ and inactive pairs.
3. **Required Fixes for Theorem A:**
   - Add **"Assume all $k$ swap pairs are active ($h_j \neq 0$ for all $j \in [k]$)"** (or more generally, $2(k - k_{\mathrm{act}}) + 4\mathbb E_u[\dim(U|_{\mathrm{supp}(u)})] < \min_{0 \neq w \in (U^{\star 3})^\perp} |w|$, or $m_{\mathrm{odd}} = \mathbf 0$) to the hypotheses of Theorem A, and delete the broken WLOG sentence on line 70.
   - Minor typo on line 56: *"satisfying four hypotheses:"* $\to$ *"satisfying three hypotheses:"*.

---

## Section 3: Detailed Audit of Theorem 2.1, Theorem B, Corollaries B.1–B.2, and Theorem D

### 3.1 Theorem 2.1 (`Cub7_s40`, `Cub7_s40+1`, `Cub7_s48` & Repaired Theorem 5) — `PASS`
- Verified the cubic-surface triorthogonality argument: homogeneous cubic $f \in \mathrm{RM}(3, 7)$ vanishes at $0$, and $\deg(f \ell_1 \ell_2 \ell_3) \le 6 < 7$ forces $U(f)$ and $U^+(f)$ to be mod-2 self-triorthogonal.
- Verified that the explicit polynomial strings on lines 125 and 130 match `terms_s40` and `terms_s48` in `verify_line11.py` term-for-term.
- Independently confirmed full ranks $\mathrm{rk}(U_{40}) = 7$, $\mathrm{rk}(U_{40}^+) = 8$, $\mathrm{rk}(U_{48}) = 7$, and full linear independence of the overlapping vectors (`14/14`, `12/12`, `20/20`), refuting $m \le s - d_2$ (`14 > 12`, `12 > 11`) and $\eta \le 1/3$ (`20/48 = 5/12 = 0.4167`).
- Confirmed `build_repaired_thm5_code` implements Line 20's exact repaired raw-sum shift $s_a = \sum_{r=1}^{2 b_a} v_{a,r}$ and simultaneous $\hat y^{(i)}_\ell$ shift, passing direct unsigned & signed mod-8 verification for $b = (1,1)$, $b = (2,2)$, and mixed $b_a \in \{0, 1, 2\}$.

### 3.2 Theorem B & Corollaries B.1–B.2 — `PASS WITH MINOR FIXES`
1. **Zero-cross-overlap core of Theorem B: 100% PROVED.**
   - Checked edge cases: Condition 1 ($\sum_{a \in g^{(u)}} x(a) x(a)^T = x(u) x(u)^T$) automatically forces $\dim(C|_S) = r$ (any $z$ vanishing on $S$ has $(x(u) \cdot z)^2 = 0$ on all $u \in P$, hence $z = 0$) and enforces $\sum_{a \in g^{(u)}} x(a) = x(u)$ (via the diagonal). Base weights $b_a = 0$ ($s_a = 0$) also work cleanly.
   - All inner products of $\tilde e^{(u)}_r = e^{(u)}_r + e^{(u)}_0$ and $\hat e^{(u)}_0 = e^{(u)}_0 + \sum_{r=1}^{2 b'_u} e^{(u)}_r + \sum_{a \in g^{(u)}} s_a$ were re-derived from scratch and confirmed exact.
2. **Real Bug in Hypothesis 2's Nonzero Inter-Pair Overlap Clause (line 153):**
   Line 153 allows $\sum_{a \in g^{(u_i)} \cap g^{(v_j)}} x(a) \in \{0, h_j\}$ for all $1 \le j < i \le t$ and $u_i \in \{p_i, q_i\}, v_j \in \{p_j, q_j\}$. **This is FALSE:**
   - **Failure at $t = 2$:** Writing $B(z)(P_2, P_1) = \alpha h_1, B(z)(P_2, Q_1) = \beta h_1, B(z)(Q_2, P_1) = \gamma h_1, B(z)(Q_2, Q_1) = \delta h_1$, the unique vectors orthogonal to $(P_1, Q_1)$ are $\tilde P_2 = P_2 + \beta P_1 + \alpha Q_1$ and $\tilde Q_2 = Q_2 + \delta P_1 + \gamma Q_1$, giving
     $$B(z)(\tilde P_2, \tilde Q_2) \;=\; \big(h_2 + (\alpha\delta + \beta\gamma) h_1\big) \cdot z \;\neq\; h_2 \cdot z$$
     whenever $\alpha\delta + \beta\gamma = 1$ (e.g. $\alpha = \delta = 1, \beta = \gamma = 0$; if $h_2 = h_1$ it annihilates Pair 2!).
   - **Unfixable (C4) breakdown at $t = 3$:** Take $h_1, h_2, h_3$ distinct, $B(P_2, P_1) = h_1$, $B(P_3, Q_1) = h_1$, and all other inter-pair overlaps $0$ (satisfies line 153 verbatim). At any $z$ with $h_1 \cdot z = 1$ and $h_2 \cdot z = h_3 \cdot z = 0$, the $6 \times 6$ Gram matrix on $(P_1, Q_1, P_2, Q_2, P_3, Q_3)$ has **rank $4$**, whereas $\bigoplus_{i=1}^3 (h_i \cdot z) J_2$ has **rank $2$** — simultaneous block-diagonalization (C4) is impossible!
   - **Clean Repair:** Replace line 153 with **zero inter-pair overlaps** ($\sum_{a \in g^{(u_i)} \cap g^{(v_j)}} x(a) = 0$ for all $i \neq j$ — the exact case used in Corollaries B.1 and B.2!), or with **one-sided triangular overlaps**: for all $1 \le j < i \le t$ and $u_i \in \{p_i, q_i\}$, $\sum_{a \in g^{(u_i)} \cap g^{(q_j)}} x(a) = 0$ and $\sum_{a \in g^{(u_i)} \cap g^{(p_j)}} x(a) \in \{0, h_j\}$ (so shifts only add mutually orthogonal $\tilde q_j$'s, creating zero cross-terms and preserving $h_1, \dots, h_t$ identically).
3. **Corollary B.1 (`RM(1,5)` $t = 3$):**
   - Exact rational certificate $c_{\mathrm{odd}}(\mathrm{RM}(1,5)) \ge 422{,}837{,}345 / 33{,}825{,}382{,}368 = 0.012500593205\ldots$ (`0.01250809` unrounded): **100% independently verified** (both mod-8 construction and `Fraction` arithmetic).
   - Sharpness proof $t_{\max}(\mathrm{RM}(1,5)) = 3$: **100% airtight** once one adds the 1-line justification that $\dim(W) = 2t$ (any linear dependence $\sum_{u \in T} \mathrm{lt}_2(c^{(u)}) = 0$ puts $\mathbf 1_T$ in $\bigcap_z \mathrm{rad}(M(z))$, contradicting $h_i \neq 0$ for all $i \in [t]$).
   - **Numerical fix (lines 29, 41, 185–186):** Line 11 cites `0.011759` as *"the unconditional Transitive Jensen ceiling of all non-overlapping `RM(1,5)` encodings"*. In fact, `0.01175763` is ONLY the constant-$b = 1$ ($K = 32$) value! Non-overlapping uniform mixed $b \in \{1, 2\}$ ($s_1 = 23, K = 41$) already reaches `0.01187391`, and `RM(1,5)`'s **true Primal Transitive Jensen ceiling** over all $b \in \mathbb R_{\ge 0}^{32}$ is **`0.01193967`** (at $K \approx 41.0, u \approx 0.5580$). The exact certificate `0.012500593` (`0.01250809` unrounded) still strictly smashes `0.01193967`, by **`+4.70%` certified (`+4.76%` unrounded)** (and `+6.32%` / `+6.38%` over pure $b = 1$).
4. **Corollary B.2 (`RM(2,8)` $t = 10$):**
   - Explicit $\Lambda^3(\mathbb F_2^8)$ construction ($L = 256 \to s = 236, k = 266, T_0 = 768$, all 180 inter-pair cross-overlaps $= 0$, `rank(P_mat) = 532/532`): **100% verified**.
   - **Numerical overstatement caught (lines 42 & 202):** Report claims `~0.012663` (`+2.74%` over `0.012325`). Computing the exact weight enumerator of Check 4b's actual swap code (via exact alternating-matrix rank splitting on $a_{67} \in \{0, 1\}$, verified against brute force on `RM(2,4)` and `RM(2,5)`) shows that Check 4b's verified code (`k = 266, s = 236, T_0 = 768`, all 10 new swap columns equal to $e_{x_6 x_7}$) achieves **`0.01246833`** (`+1.16%` over uniform mixed-$b$ `0.012325`, and `+0.67%` over `RM(2,8)`'s true Primal Transitive Jensen ceiling `0.01238562`), and even optimizing mixed $b \in \{1, 2\}$ on Check 4b yields at most **`0.012522`** (`+1.60%`). The reported `0.012663` matches a hypothetical calculation treating the 10 new swap columns as *independent* (`0.012662` with mixed $b$) rather than 10 identical copies of $e_{x_6 x_7}$! The qualitative win (`0.012468 > 0.012386`) still stands.

### 3.3 Theorem D ($\alpha = s/r$ Ceilings & `0.014` Wall) — `PASS WITH MINOR FIXES`
- The core inequality $\tau = 2 + s/k \ge 2 + (s/r) R$ (since $I(H) \le r_{\mathrm{eff}} \le r$) combined with MacWilliams $R \le 1 - \log_2(1 + 2^{-\lambda(u)})$ is **100% rigorous** for $\alpha_{\mathrm{full}} = s/r$ (unconditionally, even if $r_{\mathrm{eff}} < r$).
- **Subcode precision caveat:** For the compressed bound $\alpha_{\mathrm{comp}}(U) = 1 + d_2(U)/r$, add the condition $r_{\mathrm{eff}} = r$ (faithful on $U$), since passing to a strict subcode $U_1 \subsetneq U$ can yield a smaller $\alpha_{\mathrm{comp}}(U_1)$ (e.g., doubled `RM(2,7)` inside `RM(2,8)` has $\alpha_{\mathrm{comp}} = 4.4138 < 5.4054$).
- **Small numerical table corrections (all `Can Break 0.014?` conclusions unchanged; exact `0.014` wall is $\alpha = 4.889611$):**
  - `RM(1,4)` ($\alpha = 3.2$): true `0.015244` (reported `0.015247`);
  - `Tensor[128,31,8]`: full `0.014524` (rep `0.014526`), comp `0.014812` (rep `0.014817`);
  - `Kron[240,69,8]`: `0.015018` (rep `0.015024`);
  - `BC(Steane7, RM27)` ($L=896, r=120, d_2=560$): full `0.012546` (rep `0.01246`), comp `0.013515` (rep `0.01349`);
  - `Cyclic [86,17]` full: `0.013890` (rep `0.013888`).
  - All other entries (`alpha = 2, 3`, `RM(2,7)`, `RM(2,8)`, `RM(3,10)`, `Cyclic [86,17]` comp) match to all 6 reported decimals.

---

## Section 4: Sharpest Next Mathematical Move

Both record certificates are **100% solid** and immediately ready for ledger promotion (Cert 1 as a pure `S41807` update, Cert 2 alongside Line 02 Theorem 4). Inside Theorem C's punctured-glue framework on `RM(2,7)`:
- Scaling Cert 2 to $N = 512$–$1024$ and replacing $\mathrm{Rep}_2$ with a **higher-$d^\perp$ rate-$\approx 0.4$–$0.45$ mod-2 self-triorthogonal outer code** (if one exists) or optimizing the per-block structured puncture-plus-weight correlation can squeeze the remaining $\sim 1.5 \times 10^{-5}$ toward `RM(2,7)`'s single-block ceiling `0.013463` — **however**, because punctured-glue `RM(2,7)` still sits behind Theorem D's $\alpha_{\mathrm{RM}(2,7)} = 4.4138$ ceiling (`0.014321`) and `RM(2,7)`'s dual penalty, breaking `0.014` (`S41810`) inside $Z$-checked codes requires discovering a **new inner base code $C$** with $\alpha_{\mathrm{comp}} < 4.5$ and $d^\perp \ge 6$–$8$ (or escaping $Z$-checked codes altogether via non-diagonal Clifford gadgets / higher-dimensional spectral points).
