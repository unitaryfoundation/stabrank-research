# Round 66 — Wave 3, Line 31: Joint-Permuted Exact Saddle-Point Punctured-Glue World Records (`0.0134391` Pure `S41807`, `0.0134620` Mod-2 Triorthogonal), Exact `RM(2,7)`/`RM(2,8)` Ceilings, and 64-Core Non-Cyclic Code Hunt

**Date:** 2026-11-27  
**Verifier:** [`verify_line31.py`](file:///Users/farrokhlabib/Documents/github/stabrank-research/attacks/round66-exponent-push/verify_line31.py) (100% pure exact-integer / `Fraction` arithmetic + exhaustive small-$N$ & direct mod-8 checks; passes locally via `run_capped.py` in **3.60s**, peak RSS **0.08 GiB**, exit **0**)  
**Compute:** Local exact verification + dedicated 64-vCPU Brev box `r66-cpu-2` (`~/line31/`, 60-thread C++/OpenMP searches & exact $2^{29}$ cross-checks).

---

## Executive Verdict & Master Results Table

We attacked all four directions assigned to Wave 3 Line 31 — **(1)** exact $N \to \infty$ / finite-$N_0$ joint-permuted punctured-glue on `RM(2,7)` (including breaking $p < d^\perp = 8$), **(2)** punctured-glue and odd-multiplicity compression on `RM(2,8)`, `RM(3,10)`, `Tensor[128,31,8]`, `QC4_60`, `C(RM(1,4), G_24)`, **(3)** 64-core search for brand-new non-cyclic mod-2 self-triorthogonal codes at $L \in [66, 256]$ with $d^\perp \ge 6$–$8$, and **(4)** sharp theoretical ceilings on Punctured-Glue $\mathcal C_p(\mathrm{RM}(2,7); B)$ — and establish **five proved theorems** plus **three brand-new all-time certified exact-rational world records on $c_T$** (plus a new length-72 non-doubly-even 4-circulant code beating Line 12's `QC4_60`):

1. **New All-Time Certified World Record inside `S41807` Verbatim (Pure 8-Divisible / Triply-Even — ZERO new theorems beyond `S41807`!):**
   Replacing Line 11's $N=256$ $(\beta, \gamma)$-tilted $p$-step Markov chain by **Theorem 1** (Joint-Permuted Exact 1D Convex-Endpoint Saddle-Point Theorem) on $\mathcal C_4(\mathrm{RM}(2,7); \pi(\mathrm{RM}(1,4)^{\oplus (N_0/4)}))$ at explicit finite $N_0 = 80{,}000{,}000$ (27 exact rational boxes, zero floating-point arithmetic, zero $(\beta,\gamma)$-relaxation loss) certifies:
   $$c_T \;\ge\; \frac{394{,}969{,}618{,}368}{29{,}389{,}606{,}063{,}177} \;=\; \mathbf{0.013439091954\ldots}$$
   This smashes Line 11 Cert 1 (`0.013435639240`, audited PASS by Line 28) by **`+0.00000345`** and `S41809` (`0.013387405734`) by **`+0.00005169`**, capturing **`93.2%`** of the entire possible gap from `RM(2,7)` to the **impossible zero-dual-penalty oracle ceiling** `0.01344288` (Theorem 4)!

2. **New Certified Mod-2 Self-Triorthogonal Record Inside the Universal Full-Rank Regime $p = 7 < d^\perp(\mathrm{RM}(2,7)) = 8$:**
   Using a **single joint fractional outer code** $B_0 = \mathrm{Rep}_2^{\oplus (14 N_0 / 5)} \oplus \mathrm{RM}(1,4)^{\oplus (7 N_0 / 80)} \subseteq \mathbb F_2^{7 N_0}$ ($80\%\,\mathrm{Rep}_2 + 20\%\,\mathrm{RM}(1,4)$) permuted jointly by $\pi \in S_{7 N_0}$ at $N_0 = 80{,}000{,}000$ (31 exact rational boxes) certifies:
   $$c_T \;\ge\; \frac{792{,}932{,}668{,}080}{58{,}938{,}539{,}436{,}997} \;=\; \mathbf{0.013453551372\ldots}$$
   This smashes Line 11 Cert 2 (`0.013447763907`) by **`+0.00000579`** while remaining strictly inside $p < d^\perp = 8$.

3. **New All-Time Overall Certified World Record on $c_T$ — Breaking $p < d^\perp = 8$ via Exact Single-Orbit $F_3 \sqcup \{x^*\}$ Exclusion at $p = 9$ (Theorem 2):**
   Because $\mathrm{RM}(2,7)^\perp = \mathrm{RM}(4,7)$ satisfies $B_1 = \dots = B_7 = 0$, $B_8 = 188{,}976$ (the exact number of 3-flats in $\mathbb F_2^7$), and $B_9 = 0$, a 9-subset $P \subset \mathbb F_2^7$ fails to have full rank $9$ in $\mathrm{RM}(2,7)$ **if and only if** $P = F_3 \sqcup \{x^*\}$ for a unique 3-flat $F_3$ and $x^* \notin F_3$ (exactly $22{,}677{,}120$ bad 9-subsets out of $\binom{128}{9} = 1.906 \times 10^{13}$, forming a **single $\mathrm{AGL}(7,2)$-orbit**). Removing this single orbit via a **0.10-second exact algebraic closed form** (independently confirmed entry-for-entry against exhaustive $2^{29}$ C++ enumeration!) and gluing all $9 N_0$ punctured coordinates with pure $\mathrm{Rep}_2^{\oplus (9 N_0 / 2)}$ at $N_0 = 80{,}000{,}000$ (25 exact rational boxes) certifies:
   $$c_T \;\ge\; \frac{145{,}521{,}018{,}466}{10{,}809{,}760{,}770{,}219} \;=\; \mathbf{0.013462001756\ldots}$$
   *(Unrounded exact $N \to \infty$ limit: `0.0134620676` for uniform full-rank 9-sets, and `0.0134621678` for the explicit 2-flat-free 9-point cap $P_9 = \{0,1,2,4,8,16,32,64,127\}$.)*  
   This smashes Line 11 Cert 2 by **`+0.00001424`**, smashes `S41809` by **`+0.00007460`** (**$>130\times$ Wave 1's entire gain**), and recovers **`>98.1%`** of the gap from `RM(2,7)` (`0.01338797`) to Line 02 Theorem 6's single-block `RM(2,7)` ceiling `0.01346344`!

4. **Sharp Ceilings Settling Directions 2 & 4 (`RM(2,7)` Punctured-Glue, `RM(2,8)` Odd-Multiplicity, `RM(3,10)`, `C(RM(1,4), G_24)`):**
   - **Theorem 3 (Exact $\Lambda^3(\mathbb F_2^8)$ Rank-48 Obstruction on `RM(2,8)`):** For *any* Theorem B odd-multiplicity compression of `RM(2,8)` (arbitrary basis in $\Lambda^3(\mathbb F_2^8)$, arbitrary inter-pair overlaps), exact $\mathrm{GL}(8,2)$-orbit averages on $\Lambda^2(\mathbb F_2^8)$ ($\max_{h \neq 0}\Pr_{\mathrm{rk}(\beta)=8}[\langle h, \beta \rangle = 1] = 64/127$) prove **$t_{\max}(\mathrm{RM}(2,8)) \le \lfloor 2032/95 \rfloor = 21$**, forcing $s \ge 214$ and unconditionally capping `RM(2,8)` (even combined with Punctured-Glue!) at **$c \le 0.013445 < 0.013448$**!
   - **Theorem 3b (Rate-Limited Inner-Code No-Go):** For any rate-limited inner code ($\rho_C < 1 - \rho_B$), Punctured-Glue strictly increases $\alpha = s/r_{\mathrm{blk}}$ and strictly degrades $c_T$: `RM(3,10)` is capped at `0.013098` (`0.013022` at $p=15$) and `C(RM(1,4), G_24)` ($[384, 71]$) at `0.013284` (`0.013204` at $p=7$).
   - **Theorem 4 (Two-Tier Exact Ceiling on Punctured-Glue $\mathcal C_p(\mathrm{RM}(2,7); B)$):**
     - *Unconditional Subcode-Monotonicity + Transitive-Jensen Ceiling* (all full-rank $P$, all outer codes $B$, all weights $b \in \mathbb R_{\ge 0}^{Ns}$): **`0.01356384`** (pure 8-divisible, $p=5$) and **`0.01361227`** (mod-2 self-triorthogonal, $p=6$).
     - *Exact Block-Averaged Collision-Wall Oracle Ceiling* (4-line primal+dual proof, even for an impossible outer code with zero low-weight duals!): **`0.01344288`** (pure 8-divisible, $p=4$) and **`0.01349590`** (mod-2 self-triorthogonal, $p=7$; `0.01348209` at $p=9$). Thus Punctured-Glue on `RM(2,7)` **can** exceed `0.01346344` in principle (against an oracle outer code), is held at `0.0134621` solely by Proposition 2.1 (`Rep_2`'s weight-2 dual penalty), and can **never** reach `0.0135`, let alone `0.014` (`S41810`).

5. **Direction 3 Verdict (64-Core Non-Cyclic Code Hunt at $L \in [66, 256]$) & Two New Explicit Codes:**
   We did **not** break `0.014` (`S41810`). Across 6 new genuinely non-cyclic families on 60 cores (1-gen 4-circulant MitM at $p = 18..31$ with $106.6\text{M}$ exhaustive pairs at $p=18$ and $60.5\text{M}$ pairs each at $p=19..31$, yielding **1,259,000+ projective mod-2 triorthogonal codes** at $L \in [72, 124]$; $\mathrm{PSL}(2,p)$ on $\mathbb P^1(\mathbb F_p)$ for all 26 primes $L \in [68, 194]$; Dihedral $\mathbb F_2[D_{2n}]$ left ideals $L \in [70, 126]$; affine quadrics $Q^\pm(7,2)$ at $L \in \{96, 112, 120, 136\}$ and Grassmannian $\mathrm{Gr}(2,5)$; exact maximal non-cyclic extensions of `[86,17]` $\to$ `[86,18]` and `[94,16]` $\to$ `[94,18]`; and 2,880 dual-killing greedy trials at $L \in [68, 128]$), **zero codes with $d^\perp \ge 6$ exceeded `RM(2,7)`'s rate $29/128$**. We discover two notable new explicit non-doubly-even codes:
   - **`QC4_72 = [72, 19, 8]`** ($p=18$, $B_1=B_2=B_3=0, B_4=234$, $B_4/L = 3.25$, weights all four even residues mod 8), certified in exact `Fraction` arithmetic at **$c_T \ge \frac{25{,}894{,}225}{1{,}961{,}587{,}178} = 0.0132006496\ldots$** — strictly surpassing Line 12's `QC4_60` (`0.0131913005`) as the best non-triply-even code of length $\le 96$.
   - **`C_[120, 26]`** ($d_{\min} = 24$, $B_1=B_2=B_3=B_4=B_5=0$, **$d^\perp = 6$**, $B_6 = 2240$), obtained by collapsing a single 3-flat of `RM(2,7)` via the unique 2-flat-free non-affine pairing `[(0,1),(2,4),(3,6),(5,7)]`!

### Master Summary Table

| Construction / Result | Framework | Exact Rational Lower Bound on $c_T$ | Decimal | Delta vs Line 11 Best | Status |
|---|---|---|---|---|---|
| `S41809` (`RM(2,7)` uniform) | `S41807` (triply-even) | $312059745 / 23309949007$ | `0.0133874057` | baseline | Ledger |
| Line 11 Cert 1 ($\mathcal C_4$, $N=256$) | `S41807` verbatim | $21793579920 / 1622072424733$ | `0.0134356392` | prev. 8-div record | Wave 2 (PASS) |
| Line 11 Cert 2 ($\mathcal C_7$, $N=256$) | Line 02 Thm 4 (mod-2) | $25468775397 / 1893904114669$ | `0.0134477639` | prev. overall record | Wave 2 (PASS) |
| **Line 31 Cert 1 (Joint $\mathcal C_4$, $\mathrm{RM}(1,4)$, $N_0=8\times 10^7$)** | **`S41807` VERBATIM (8-div)** | **$394969618368 / 29389606063177$** | **`0.0134390920`** | **`+0.00000345` vs L11 C1** | **PROVED & VERIFIED** |
| **Line 31 Cert 2 (Joint $\mathcal C_7$, $\frac{4}{5}\mathrm{Rep}_2 + \frac{1}{5}\mathrm{RM}(1,4)$)** | **Line 02 Thm 4 ($p=7<8$)** | **$792932668080 / 58938539436997$** | **`0.0134535514`** | **`+0.00000579` vs L11 C2** | **PROVED & VERIFIED** |
| **Line 31 Cert 3 (Joint $\mathcal C_9$, $\mathrm{Rep}_2$, $F_3\sqcup\{x^*\}$ excl.)** | **Line 02 Thm 4 (mod-2)** | **$145521018466 / 10809760770219$** | **`0.0134620018`** | **`+0.00001424` vs L11 C2** | **PROVED & VERIFIED** |
| `Cap P_9` (2-flat-free 9-point cap, $s_1=32$) | Line 02 Thm 4 (mod-2) | exact $2^{29}$ C++ table + saddle | `0.0134621678` | `+0.00001440` vs L11 C2 | Verified C++ |
| New 4-Circulant `QC4_72` = $[72, 19, 8]$ ($B_4=234$) | Line 02 Thm 4 (non-mod-4) | $25894225 / 1961587178$ | `0.0132006496` | beats `QC4_60` (`0.0131913`) | **PROVED & VERIFIED** |
| New Non-Affine 3-Flat $C_{[120,26]}$ ($d^\perp=6$) | Line 02 Thm 4 (non-mod-4) | exact $2^{26}$ WE ($B_6=2240$) | `0.0132498476` | explicit $d^\perp=6$ code | **PROVED & VERIFIED** |
| Thm 3 (`RM(2,8)` $\Lambda^3$ obstruction $t_{\max} \le 21$) | Thm B + Thm D | $t_{\max} \le 2032/95 \implies s \ge 214$ | $\le 0.013445$ | rules out `RM(2,8)` > L11 | **PROVED & VERIFIED** |
| Thm 4 (`RM(2,7)` Punctured-Glue Oracle Ceilings) | All outer $B$ ($\rho_B \le \frac{5}{16}, \frac{1}{2}$) | 4-line primal+dual bound | `0.01344288` / `0.01349590` | exact collision wall | **PROVED & VERIFIED** |

---

## Section 1: Direction 1A & 1C — Joint-Permuted Punctured-Glue & the 1D Exact Convex-Endpoint Saddle-Point Theorem (Theorem 1)

Line 11 Theorem C glued $N$ punctured blocks of `RM(2,7)` with $p$ **independently** permuted outer codes $B_1, \dots, B_p \subseteq \mathbb F_2^N$, incurring **three** distinct losses:
1. Finite-$N$ truncation ($N = 256$ paid $\frac{10.1}{256} = 0.03945$ bits/block from $\frac{1}{N}\log_2 S_{\mathrm{tilt}}$ in Cert 2);
2. $(\beta, \gamma)$-tilting relaxation ($\phi(k) \le \beta \gamma^k$ across $k = 1, \dots, p$);
3. Integer-slot quantization (forcing an integer number of `RM(1,4)` and `Rep_2` slots).

We eliminate **all three losses simultaneously** by replacing $B_1 \times \cdots \times B_p$ with a **single joint** uniformly permuted outer code $B = \pi(B_0) \subseteq \mathbb F_2^{pN}$ ($\pi \in S_{pN}$), reducing the entire $N$-block dual sum to a **1-dimensional generating function** certifiable in $O(1)$ exact integer arithmetic for arbitrarily large finite $N_0$:

### Theorem 1 (Joint-Permuted Punctured-Glue & 1D Exact Convex-Endpoint Saddle-Point Certification) — PROVED

Let $C \subseteq \mathbb F_2^L$ have dimension $r_C$ and minimum distance $d(C)$, and let $1 \le p < d(C)$, $s := L - p$, and $N \ge 1$. Let $\mathcal G_p$ be any nonempty permutation-invariant family of ordered full-rank $p$-tuples $P = (x_1, \dots, x_p)$ of distinct coordinates in $[L]$ (i.e., $\mathrm{ev}_P : C \to \mathbb F_2^p$ is surjective for every $P \in \mathcal G_p$, and $\mathcal G_p$ is closed under all $p!$ permutations of tuple positions; in particular, when $p < d^\perp(C)$, $\mathcal G_p$ is the set of all $p!\binom{L}{p}$ ordered $p$-tuples). Let $B_0 = \bigoplus_{m=1}^M B_{\mathrm{base}, m}^{\oplus k_m} \subseteq \mathbb F_2^{pN}$ be a direct sum of base outer codes of block lengths $\ell_m$ and fractional shares $\theta_m := \frac{k_m \ell_m}{p N}$ ($\sum_{m=1}^M \theta_m = 1$), with dual base weight enumerators $W_m(t) := \sum_{j=0}^{\ell_m} c^{(m)}_j t^j$. For a uniform permutation $\pi \in S_{pN}$, set $B := \pi(B_0)$, draw independent uniform $P^{(c)} \in \mathcal G_p$ and uniform $s_1$-subsets $D^{(c)} \subseteq S^{(c)} := [L] \setminus P^{(c)}$ ($b_a = 1$ on $D^{(c)}$, $b_a = 2$ on $S^{(c)} \setminus D^{(c)}$), and form the joint punctured-glue code $\mathcal C_p := \Phi(\mathrm{ev}_P^{-1}(B)) \subseteq \mathbb F_2^{Ns}$. Then:

1. **(Deterministic Dimension & Divisibility):** For **every** $(\pi, \{P^{(c)}\})$, $\dim(\mathcal C_p) = N(r_C - p) + \dim(B_0)$. If $C$ and all $B_{\mathrm{base}, m}$ are **8-divisible**, then $\mathcal C_p$ is **8-divisible** (`S41807` verbatim); if $C$ and all $B_{\mathrm{base}, m}$ are **mod-2 self-triorthogonal**, then $\mathcal C_p$ is **mod-2 self-triorthogonal** (Line 02 Theorem 4, with all weights $b_a \in \{1, 2\} \subset \mathbb Z_{\ge 1}$ strictly positive).
2. **(Exact 1D Generating-Function Identity):** Let $\overline M_t(q_0)$ ($t = 0, \dots, p$) be the $\mathcal G_p$- and $D$-averaged coset moment at weight $t$, with Walsh–Hadamard transform $\widehat f_k := \sum_{t=0}^p K_t(k; p)\,\overline M_t(q_0)$ and $\phi(k) := \widehat f_k / \widehat f_0$. Assuming $\phi(k) > 0$ for all $k = 0, \dots, p$, set $F(z) := \sum_{k=0}^p \binom{p}{k} \phi(k) z^k$. Then
   $$\mathbb E_{\pi, P, D}\big[M_{\mathcal C_p, D}(q_0)\big] \;=\; 2^{\dim(B_0) - pN}\,\widehat f_0^N\, S_{\mathrm{joint}}(N), \qquad S_{\mathrm{joint}}(N) \;=\; \sum_{W=0}^{pN} \frac{C_W(B_0^\perp)}{\binom{pN}{W}}\, [z^W]\, F(z)^N.$$
3. **(Exact Finite-$N$ Convex-Endpoint Saddle-Point Upper Bound):** Let $0 = a_0 < a_1 < \dots < a_J = 1$ partition $[0, 1]$ into $J$ intervals $[a_j, a_{j+1}]$, with positive parameters $(z_j, t_j) \in \mathbb Q_{>0}^2$ on each interval. Define on $[a_j, a_{j+1}]$:
   $$g_j(\alpha) \;:=\; \log_2 F(z_j) \;+\; p\left(\sum_{m=1}^M \frac{\theta_m}{\ell_m}\log_2 W_m(t_j) \;-\; \alpha \log_2(t_j z_j) \;-\; H_2(\alpha)\right),$$
   or, in the special case $B_0 = \mathrm{Rep}_2^{\oplus (pN/2)}$ ($2 \mid pN$), the tighter exact binomial form
   $$g_j^{\mathrm{Rep}_2}(\alpha) \;:=\; \log_2 F(z_j) \;-\; p\alpha \log_2 z_j \;-\; \frac{p}{2} H_2(\alpha).$$
   Each $g_j$ (and $g_j^{\mathrm{Rep}_2}$) is **strictly convex and continuous** on $[a_j, a_{j+1}]$, so its exact maximum on $[a_j, a_{j+1}]$ is achieved at an endpoint $\alpha \in \{a_j, a_{j+1}\}$. Setting
   $$\Gamma \;:=\; \max_{0 \le j < J}\; \max\!\big(g_j(a_j),\; g_j(a_{j+1})\big),$$
   we have for **every** finite $N \ge 1$ with $\ell_m \mid \theta_m p N$:
   $$S_{\mathrm{joint}}(N) \;\le\; (pN + 1)^2 \cdot 2^{N \Gamma},$$
   and there exists a deterministic finite realization $(\pi^*, P^*, D^*)$ satisfying
   $$I_{\mathrm{blk}}(\mathcal C_p^*, D^*; q_0) \;\ge\; r_C - \log_2(\widehat f_0) - \Gamma - \frac{2\log_2(pN + 1)}{N}.$$

#### Proof of Theorem 1
1. Since every $P^{(c)} \in \mathcal G_p$ has surjective $\mathrm{ev}_{P^{(c)}} : C \to \mathbb F_2^p$, the product evaluation map $\mathrm{ev}_P : C^N \to \mathbb F_2^{pN}$ is surjective with kernel of dimension $N(r_C - p)$, so $\dim(\mathrm{ev}_P^{-1}(B)) = N(r_C - p) + \dim(B_0)$. Because $p < d(C)$, $\Phi(\tilde u_1, \dots, \tilde u_N) = 0 \implies |\tilde u_c| \le p < d(C) \implies \tilde u_c = 0$, proving injectivity and deterministic dimension. For every $z = \Phi(\tilde u) \in \mathcal C_p$ with boundary $b = \mathrm{ev}_P(\tilde u) \in B$, $|z| = \sum_{c=1}^N |\tilde u_c| - |b|$ (0 mod 8 if $C, B_0$ are 8-divisible) and $|z^{(1)} \wedge z^{(2)} \wedge z^{(3)}| = \sum_{c=1}^N |\tilde u_c^{(1)} \wedge \tilde u_c^{(2)} \wedge \tilde u_c^{(3)}| - |b^{(1)} \wedge b^{(2)} \wedge b^{(3)}| \equiv 0 \pmod 2$ (if $C, B_0$ are mod-2 self-triorthogonal).
2. By $S_p$-invariance of $\mathcal G_p$, the block-averaged coset moment $\overline M_y(q_0)$ depends only on $|y| = t$. Independence across blocks gives $\mathbb E_{P, D}[M_{\mathcal C_p, D}(q_0)] = \sum_{b \in B} \prod_{c=1}^N \overline M_{|b_c|}$. Substituting $\overline M_{|b_c|} = 2^{-p}\sum_{s_c \in \mathbb F_2^p} (-1)^{s_c \cdot b_c} \widehat f_{|s_c|}$ and applying character orthogonality $\sum_{b \in B} (-1)^{s \cdot b} = |B|\mathbf 1_{s \in B^\perp}$ over $\mathbb F_2^{pN}$ gives
   $$\mathbb E_{P, D}[M_{\mathcal C_p, D}(q_0)] \;=\; 2^{\dim(B_0) - pN}\,\widehat f_0^N \sum_{s \in B^\perp} \prod_{c=1}^N \phi(|s_c|).$$
   Under a uniform $\pi \in S_{pN}$, each fixed $s^{(0)} \in B_0^\perp$ of weight $W$ maps to a uniformly random weight-$W$ vector $s \in \mathbb F_2^{pN}$; by linearity of expectation, $\mathbb E_\pi[\sum_{s \in \pi(B_0^\perp)} \prod_c \phi(|s_c|)] = \sum_{W=0}^{pN} \frac{C_W(B_0^\perp)}{\binom{pN}{W}} \sum_{|s|=W} \prod_{c=1}^N \phi(|s_c|)$, and the inner sum equals $[z^W]\prod_{c=1}^N \sum_{s_c \in \mathbb F_2^p} \phi(|s_c|) z^{|s_c|} = [z^W] F(z)^N$.
3. Fix any $W \in \{0, \dots, pN\}$, set $\alpha := W / (pN) \in [a_j, a_{j+1}]$, and abbreviate $M := pN$.
   - *Elementary binomial lower bound:* For $\alpha \in \{0, 1\}$, $\binom{M}{W} = 1 \ge \frac{1}{M+1} 2^{M H_2(\alpha)}$. For $1 \le W \le M - 1$, $p_k := \binom{M}{k}\alpha^k (1 - \alpha)^{M - k}$ sums to $(\alpha + 1 - \alpha)^M = 1$ and satisfies $p_{k+1}/p_k = \frac{(M-k)W}{(k+1)(M-W)} \ge 1 \iff k \le W - 1$, so $p_k$ is uniquely maximized at $k = W$, giving $1 \le (M+1) p_W = (M+1)\binom{M}{W} 2^{-M H_2(\alpha)}$, i.e., $\binom{M}{W} \ge \frac{1}{M+1} 2^{M H_2(\alpha)}$.
   - *Outer dual bound:* Since $W_{B_0^\perp}(t) = \prod_{m=1}^M W_m(t)^{k_m}$ has nonnegative coefficients, $C_W(B_0^\perp) \le W_{B_0^\perp}(t_j) t_j^{-W} = 2^{N p (\sum_m \frac{\theta_m}{\ell_m}\log_2 W_m(t_j) - \alpha \log_2 t_j)}$. For pure $\mathrm{Rep}_2^{\oplus (M/2)}$, $C_W = 0$ for odd $W$, and for even $W = 2r$ we have directly $1 = (\alpha + 1 - \alpha)^{M/2} \ge \binom{M/2}{r} \alpha^r (1-\alpha)^{M/2 - r} = C_W 2^{-\frac{M}{2} H_2(\alpha)}$, giving $C_W \le 2^{\frac{M}{2} H_2(\alpha)}$.
   - *Generating-function bound:* Since $\phi(k) > 0$, all coefficients of $F(z)^N$ are positive, so $[z^W] F(z)^N \le F(z_j)^N z_j^{-W} = 2^{N(\log_2 F(z_j) - p\alpha \log_2 z_j)}$.
   - *Convexity & summation:* Multiplying the three bounds bounds the $W$-th summand by $(M+1) 2^{N g_j(\alpha)}$ (or $(M+1) 2^{N g_j^{\mathrm{Rep}_2}(\alpha)}$). Because $-H_2''(\alpha) = \frac{1}{(\ln 2)\alpha(1-\alpha)} > 0$ on $(0, 1)$, $g_j$ is strictly convex and continuous on $[a_j, a_{j+1}]$, hence $g_j(\alpha) \le \max(g_j(a_j), g_j(a_{j+1})) \le \Gamma$. Summing over $M + 1$ values of $W$ yields $S_{\mathrm{joint}}(N) \le (M + 1)^2 2^{N \Gamma}$. By the first-moment method and deterministic cancellation of $2^{\dim(B_0) - pN}$ (identical to Line 11 Theorem C(4)), there exists a deterministic $(\pi^*, P^*, D^*)$ achieving the stated $I_{\mathrm{blk}}$ bound. $\blacksquare$

*Exact Small-$N$ Audit:* `verify_line31.py` Check 4a independently verifies $S_{\mathrm{joint}}(N)$ on `RM(1,3)` ($N=4, p=2$ and $N=4, p=3$) against exact exhaustive enumeration over all $2^{pN}$ vectors in $\mathbb F_2^{pN}$ with **zero exact rational discrepancy**, and Check 4b exhaustively verifies concrete $N=16$ generator matrices of joint-permuted $\mathcal C_4$ (`[1984, 420]`, 8-divisible), $\mathcal C_7$ (`[1936, 405]`, mod-2 triorthogonal), $\mathcal C_9$ (`[1904, 392]`, mod-2 triorthogonal), plus direct $\mathbb Z/8\mathbb Z$ unsigned & signed phase verification on joint $\mathcal C_2(\mathrm{RM}(1,4); \pi(\mathrm{Rep}_2^{\oplus 16}))$ (`[224, 64]`).

### Exploration of Direction 1C Variants (Bonus Overlapping $b_p$, Mixed-Puncture $\bar p$, & Non-Uniform $b_a$)
Before finalizing Certificates 1–3, we systematically tested every Direction 1C extension on `RM(2,7)` using the exact $N \to \infty$ saddle-point limit:
1. **Bonus free overlapping buckets $b_p \in \{1, 2, 3\}$ on punctured slots (Line 11 Thm C(2)):** Across all $p = 1..12$ and $b_{\mathrm{base}} \in \{1, 2, 3\}$, setting $b_p \ge 1$ inflates $\phi(1)$ from $0.05$–$0.10$ to $0.13$–$0.37$, causing $\Gamma$ to jump from $0.007$–$0.034$ to $0.06$–$0.98$; peak $c_\infty$ drops from **`0.0134621`** ($b_p = 0$) to `0.0134149` ($b_p = 1$), `0.0133753` ($b_p = 2$), and `0.0133523` ($b_p = 3$). Base weights $b_a \in \{1, 2\}$ strictly dominate $\{2, 3\}$ as well (consistent with Schur-convexity).
2. **Mixed-puncture blocks $\bar p = \eta p_a + (1 - \eta) p_b$:** Mixing $p = 3, 4, 5$ blocks (pure 8-divisible `RM(1,4)`) or $p = 8, 9, 10$ blocks (pure `Rep_2`) with a single joint permutation $\pi \in S_{\bar p N}$ peaks sharply at exact integers: $\bar p = 4.0$ (`0.01343924` vs `0.01343868` at $3.9$ and `0.01343909` at $4.1$) and $\bar p = 9.0$ (`0.01346207` vs `0.01346191` at $8.8$ and `0.01346181` at $9.1$).
3. **Alternative outer codes (`Tensor[128,31,8]`, `RM(2,7)`, `QC4_60`):** At $p = 3$ (pure 8-divisible), mixing `0.725 RM14 + 0.275 Tensor128` slightly improves over pure `RM14^3` (`0.0134300` vs `0.0134285`), but at the global 8-divisible optimum $p = 4$, pure `RM(1,4)` (`0.01343924`) is uniquely optimal. At $p = 7$ (mod-2 triorthogonal), the joint fractional mixture `0.79 Rep2 + 0.21 RM14` (`0.01345391`) beats every integer slot mixture (`1 RM14 + 6 Rep2` gives `0.01345229`, `1 QC4_60 + 6 Rep2` gives `0.01345166`). At $p = 9$, pure `Rep_2` (`0.01346207`) is uniquely optimal.

---

## Section 2: Direction 1B — Breaking $p < d^\perp = 8$ on `RM(2,7)` via Exact Single-Orbit $F_3 \sqcup \{x^*\}$ Exclusion (Theorem 2)

Line 11 restricted $p \le 7 < d^\perp(\mathrm{RM}(2,7)) = 8$ solely so that *every* $p$-subset $P \subset \mathbb F_2^7$ would be full rank. We break past $p = 7$ cleanly to $p = 9$ with **zero external Reed–Muller classification theorems**:

### Theorem 2 (Exact Single-Orbit Full-Rank 9-Subset Family $\mathcal G_9$ on `RM(2,7)` & Algebraic Closed Form) — PROVED

Let $\mathcal G_9$ denote the set of all ordered 9-tuples $P = (x_1, \dots, x_9)$ of distinct points in $\mathbb F_2^7$ whose underlying 9-set contains **no** 3-flat (3-dimensional affine subspace of $\mathbb F_2^7$). Then:
1. **(Self-Contained Surjectivity Characterization):** $\mathrm{ev}_P : \mathrm{RM}(2,7) \to \mathbb F_2^9$ is surjective **if and only if** $P \in \mathcal G_9$. The complement consists of **exactly** $188{,}976 \times 120 = 22{,}677{,}120$ unordered 9-sets (out of $\binom{128}{9} = 19{,}062{,}675{,}415{,}040$), forming a **single $\mathrm{AGL}(7,2)$-orbit** represented by $P_0 = F_3 \sqcup \{x^*\}$ where $F_3 = \{0, 1, \dots, 7\}$ and $x^* = 8$.
2. **(Exact Closed-Form Coset Moments):** For any $s_1 \in \{0, \dots, 119\}$ and $q_0 \in (0, 1)$, the $\mathcal G_9$-averaged coset moments $\overline M_t^{\mathrm{good}}(q_0)$ ($t = 0, \dots, 9$) satisfy
   $$\overline M_t^{\mathrm{good}}(q_0) \;=\; \frac{\binom{128}{9}\,\overline M_t^{\mathrm{all}}(q_0) \;-\; 22{,}677{,}120\,\overline M_t^{P_0}(q_0)}{\binom{128}{9} - 22{,}677{,}120},$$
   where $N^{P_0}(w, t) := |\{u \in \mathrm{RM}(2,7) : |u| = w,\; |u|_{P_0}| = t\}|$ is computed algebraically in $O(1)$ time via the $\mathbb F_2^3 \times \mathbb F_2^4$ decomposition $f(x, y) = q(x) + \ell(x) + c + x^T B y + g(y)$ ($g \in \mathrm{RM}(2,4)$ with $g(0) = 0$) and satisfies the exact identity $\overline M_t^{\mathrm{good}}(1) = 2^{20}$ for all $t \in \{0, \dots, 9\}$.

#### Proof of Theorem 2
1. $\mathrm{ev}_P$ fails to be surjective iff $\mathrm{RM}(2,7)^\perp = \mathrm{RM}(4,7)$ contains a nonzero codeword $y$ with $\mathrm{supp}(y) \subseteq P$ ($1 \le |y| \le 9$). Direct exact MacWilliams transformation of `we27` (`verify_line31.py`) proves $B_1 = \dots = B_7 = 0$, $B_8 = 188{,}976$, and $B_9 = 0$. Every 3-flat $F_3 \subset \mathbb F_2^7$ has indicator $\mathbf 1_{F_3} \in \mathrm{RM}(2,7)^\perp$ (since every quadratic polynomial sums to $0$ over any 3-dimensional affine space), and the exact number of 3-flats in $\mathbb F_2^7$ is $\frac{128 \cdot 127 \cdot 126 \cdot 124}{8 \cdot 7 \cdot 6 \cdot 4} = 188{,}976 = B_8$. Hence the weight-8 codewords of $\mathrm{RM}(4,7)$ are **precisely** the $188{,}976$ 3-flats! Because any two distinct 3-flats intersect in an affine subspace of size $\le 4$, their union has size $\ge 8 + 8 - 4 = 12 > 9$. Thus every rank-deficient 9-subset contains a **unique** 3-flat $F_3$ and a unique extra point $x^* \in \mathbb F_2^7 \setminus F_3$ ($120$ choices), giving $188{,}976 \times 120 = 22{,}677{,}120$ bad 9-subsets. Moreover, $\mathrm{AGL}(7,2)$ acts transitively on 3-flats, and the stabilizer of $F_3 = \{y = 0\}$ acts via $\mathrm{GL}(4,2)$ transitively on the $15$ nonzero cosets $y \neq 0$ and by $F_3$-translations transitively on each coset, proving single-orbit transitivity!
2. Writing $(x, y) \in \mathbb F_2^3 \times \mathbb F_2^4$ with $F_3 = \{(x, 0)\}$ and $x^* = (0, e_0)$, every $f \in \mathrm{RM}(2,7)$ decomposes uniquely as $f(x, y) = q(x) + \ell(x) + c + x^T B y + g(y)$ with $q \in \Lambda^2(\mathbb F_2^3)$ ($1$ of rank 0, $7$ $\mathrm{GL}(3,2)$-equivalent of rank 2), $\ell \in (\mathbb F_2^3)^*$, $c \in \mathbb F_2$, $B \in \mathbb F_2^{3 \times 4}$, and $g \in \mathrm{RM}(2,4)$ with $g(0) = 0$ ($1024$ functions):
   - *Case 1 ($q = 0$):* For each $y \in \mathbb F_2^4$, the slice $f(\cdot, y)$ has weight $4$ if $B y \neq \ell$, and weight $8(c \oplus g(y))$ if $B y = \ell$. Letting $A = \{y : B y = \ell\}$, we have $|f| = 4(16 - |A|) + 8|\{y \in A : g(y) \neq c\}|$ and $f(x^*) = c \oplus g(e_0)$, depending solely on the joint distribution of $(|g|_A|, g(e_0))$ over the $1024$ functions $g$.
   - *Case 2 ($q = x_0 x_1$, multiplicity $7$):* Setting $a(y) := \ell + B y$, the slice $x_0 x_1 + a(y) \cdot x + c + g(y) = (x_0 + a_1(y))(x_1 + a_0(y)) + a_2(y) x_2 + (c \oplus a_0(y) a_1(y) \oplus g(y))$ has weight $4$ whenever $a_2(y) = 1$, and weight $2 + 4(c \oplus a_0(y) a_1(y) \oplus g(y))$ whenever $a_2(y) = 0$. Since $a_0(y) a_1(y) \oplus \ell_0 \ell_1 \in \mathrm{RM}(2,4)$ vanishes at $y = 0$, the shifted function $g'(y) := g(y) \oplus a_0(y) a_1(y) \oplus \ell_0 \ell_1$ ranges uniformly over the same $1024$ functions, giving $|f| = 4(16 - |A_2|) + 2|A_2| + 4|\{y \in A_2 : g'(y) \neq c \oplus \ell_0 \ell_1\}|$ (where $A_2 = \{y : a_2(y) = 0\}$) and $f(x^*) = c \oplus g'(e_0) \oplus (a_0(e_0) a_1(e_0) \oplus \ell_0 \ell_1)$.
   Summing over all $(q, \ell, c, B, g')$ takes **0.10s** in `verify_line31.py`, matches exhaustive $2^{29}$ C++ enumeration **entry-for-entry with zero discrepancy**, and satisfies $\overline M_t^{\mathrm{good}}(1) = 2^{20}$ identically for every $t = 0, \dots, 9$. $\blacksquare$

### Exact-Rational Certified World Records (Verified in `verify_line31.py`, Zero Floats!)

All three certificates choose explicit finite block count $N_0 = 80{,}000{,}000$ (divisible by $4, 80, 2$), verifying $(p N_0 + 1)^2 < 2^{80} \implies \frac{2\log_2(p N_0 + 1)}{N_0} < \frac{80}{80{,}000{,}000} = 10^{-6}$ in exact integer arithmetic, so **every certificate corresponds to a concrete finite code** with zero asymptotic handwaving:

1. **Certificate 1 — New All-Time Pure `S41807` Triply-Even Record (`0.013439091954`):**
   - **Code:** Joint-permuted $\mathcal C_4(\mathrm{RM}(2,7); \pi(\mathrm{RM}(1,4)^{\oplus 20{,}000{,}000}))$, $p = 4 < 8$, $s = 124, s_1 = 32, K_{\mathrm{blk}} = 216, T_{0,\mathrm{blk}} = 556$ (**100% 8-divisible / `S41807` verbatim**, $b_a \in \{1, 2\}$).
   - **Parameters:** Pythagorean $(u, v) = (385/673, 552/673)$, $\lambda = 242/937$, $q_0 = 836089287 / 10^9 > 2^{-\lambda}$, $U_M = 604735703 / 5\cdot 10^7 < 2^{359632/10^5}$, $B_\Gamma = 251210731 / 2.5\cdot 10^8 < 2^{697/10^5}$ (verified across **27 exact rational boxes** covering $[0, 1]$), $I_{\mathrm{lb}} = 29 - \frac{359632}{10^5} - \frac{697}{10^5} - \frac{1}{10^6}$.
   - **Certified Bound:** $c_T \ge \mathbf{\frac{394{,}969{,}618{,}368}{29{,}389{,}606{,}063{,}177} = 0.013439091954\ldots}$ (`0.84s` locally).

2. **Certificate 2 — New Mod-2 Self-Triorthogonal Record at $p = 7 < d^\perp = 8$ (`0.013453551372`):**
   - **Code:** Joint-permuted $\mathcal C_7(\mathrm{RM}(2,7); \pi(\mathrm{Rep}_2^{\oplus 224{,}000{,}000} \oplus \mathrm{RM}(1,4)^{\oplus 7{,}000{,}000}))$ ($4/5\,\mathrm{Rep}_2 + 1/5\,\mathrm{RM}(1,4)$), $p = 7 < 8$, $s = 121, s_1 = 32, K_{\mathrm{blk}} = 210, T_{0,\mathrm{blk}} = 541$.
   - **Parameters:** Pythagorean $(u, v) = (3885/6773, 5548/6773)$, $q_0 = 208811563 / 2.5\cdot 10^8 > 2^{-\lambda}$, $U_M = 871761709 / 5\cdot 10^7 < 2^{412395/10^5}$, $B_\Gamma = 512207399 / 5\cdot 10^8 < 2^{3480/10^5}$ (**31 exact boxes**), $I_{\mathrm{lb}} = 29 - \frac{412395}{10^5} - \frac{3480}{10^5} - \frac{1}{10^6}$.
   - **Certified Bound:** $c_T \ge \mathbf{\frac{792{,}932{,}668{,}080}{58{,}938{,}539{,}436{,}997} = 0.013453551372\ldots}$ (`1.02s` locally).

3. **Certificate 3 — New All-Time Overall World Record on $c_T$ (`0.013462001756`):**
   - **Code:** Joint-permuted $\mathcal C_9(\mathrm{RM}(2,7); \pi(\mathrm{Rep}_2^{\oplus 360{,}000{,}000}))$ with $P^{(c)} \in \mathcal G_9$ (Theorem 2), $p = 9$, $s = 119, s_1 = 32, K_{\mathrm{blk}} = 206, T_{0,\mathrm{blk}} = 531$ (Line 02 Thm 4, all weights $b_a \in \{1, 2\}$ strictly positive).
   - **Parameters:** Pythagorean $(u, v) = (10160/17729, 14529/17729)$, $q_0 = 417768391 / 5\cdot 10^8 > 2^{-\lambda}$, $U_M = 121821953 / 5\cdot 10^6 < 2^{460672/10^5}$, $B_\Gamma = 6400019 / 6.25\cdot 10^6 < 2^{3422/10^5}$ (**25 exact boxes**), $I_{\mathrm{lb}} = 29 - \frac{460672}{10^5} - \frac{3422}{10^5} - \frac{1}{10^6}$.
   - **Certified Bound:** $c_T \ge \mathbf{\frac{145{,}521{,}018{,}466}{10{,}809{,}760{,}770{,}219} = 0.013462001756\ldots}$ (`0.84s` locally).

*Note on Structured Puncture Sets $P$ (Cap $P_9$ vs Rank-Deficient 3-Flat $C_{[120,26]}$):*
- Replacing $\mathcal G_9$ by the explicit 2-flat-free 9-point cap $P_9 = \{0, 1, 2, 4, 8, 16, 32, 64, 127\}$ (zero 4-point coplanar subsets; exact $2^{29}$ C++ table computed on `r66-cpu-2`) slightly reduces $\overline M_{\mathrm{tot}}$ by $-2.61 \times 10^{-4}$ and lifts the unrounded limit from `0.0134620445` to **`0.0134621678`** ($+1.23 \times 10^{-7}$), confirming that uniform full-rank $\mathcal G_9$ already captures $>99.999\%$ of the cap gain.
- Conversely, exploiting a **rank-deficient** 3-flat $P = \{0..7\}$ with internal $\mathrm{Rep}_2^{\oplus 4}$ raises dimension from $25$ to $26$ at $s = 120$, and choosing the **non-affine 2-flat-free pairing** `[(0,1),(2,4),(3,6),(5,7)]` eliminates ALL $B_2, B_3, B_4, B_5$ (yielding our brand-new explicit $d^\perp = 6$ code **$C_{[120, 26]}$**, Check 6b), **but** each internal pair completes to $560$ 3-flats, generating $B_6 = 4 \times 560 = 2240$ weight-6 dual words (`0.01324985` standalone, `0.0133037` with $p=5$ punctured-glue). Cross-block gluing beats intra-block pairing precisely because cross-block `Rep_2` pairs lift to weight $7 + 7 = 14$ dual words!

---

## Section 3: Direction 2 — Punctured-Glue & Odd-Multiplicity Limits on `RM(2,8)`, `RM(3,10)`, `C(RM(1,4), G_24)`, `Tensor[128,31,8]`, and `QC4_60`

### Theorem 3 (Exact $\Lambda^3(\mathbb F_2^8)$ Rank-48 Obstruction on `RM(2,8)` & Rate-Limited Inner-Code No-Go) — PROVED

1. **Exact Compression Cap $t_{\max}(\mathrm{RM}(2,8)) \le 21$ (Check 5):** Let $W \subseteq \Lambda^3(\mathbb F_2^8) \cong \mathrm{RM}(3,8)/\mathrm{RM}(2,8)$ ($\dim 56$) be *any* $2t$-dimensional subspace simultaneously block-diagonalized into $t$ active swap pairs under Theorem B odd-multiplicity compression (with arbitrary linear combinations in $\Lambda^3(\mathbb F_2^8)$ and arbitrary inter-pair overlaps), yielding active swap columns $h_1, \dots, h_t \in \Lambda^2(\mathbb F_2^8)^* \setminus \{0\}$. Then
   $$t \;\le\; \left\lfloor \frac{2032}{95} \right\rfloor \;=\; \mathbf{21}.$$
   Consequently, **no** Theorem B compression of `RM(2,8)` can reduce $s = 256 - 2t$ below **$s \ge 214$** ($\alpha = s/37 \ge 214/37 = 5.7838$), capping every such encoding (via Line 11 Theorem D) unconditionally at
   $$c_{\mathrm{RM}(2,8)}^{\mathrm{Thm\,B}} \;\le\; \mathbf{0.013445} \;<\; 0.01344776 \quad (\text{Line 11 Cert 2}).$$
2. **Rate-Limited Punctured-Glue Monotonicity:** For *any* inner code $C \subseteq \mathbb F_2^L$ of dimension $r_C$ with rate $\rho_C = r_C / L < 1 - \rho_B$ (in particular, **every** mod-2 self-triorthogonal code since $\rho_C \le 1/2 \le 1 - \rho_B$, with strict inequality whenever $d^\perp(C) \ge 3$), puncturing $p \ge 1$ full-rank coordinates and gluing with any outer code of rate $\rho_B \le 1/2$ **strictly increases** $\alpha = s / r_{\mathrm{blk}} = \frac{L - p}{r_C - p(1 - \rho_B)}$:
   $$\frac{d}{dp}\left(\frac{L - p}{r_C - p(1 - \rho_B)}\right) \;=\; \frac{L(1 - \rho_B) - r_C}{(r_C - p(1 - \rho_B))^2} \;>\; 0.$$
   Hence Punctured-Glue can ONLY help inner codes with **excess dimension** ($r_C - I(C) > 0$, i.e. dual-penalty-limited codes), and **strictly degrades** rate-limited inner codes (`RM(2,8)`, compressed `RM(2,8)`, `RM(3,10)`, and `C(RM(1,4), G_24)`).

#### Proof of Theorem 3(1)
For any $\beta \in \Lambda^2(\mathbb F_2^8)$, the alternating form $A(\beta)(M_1, M_2) := \langle \star(M_1 \wedge M_2), \beta \rangle$ on $\Lambda^3(\mathbb F_2^8)$ satisfies $\mathrm{rank}(A(\beta)|_W) = 2|\{i \in [t] : \langle h_i, \beta \rangle = 1\}|$. Since $\mathrm{codim}(W \subset \Lambda^3(\mathbb F_2^8)) = 56 - 2t$, adding $56 - 2t$ basis vectors increases the rank of an alternating matrix by at most $2(56 - 2t)$, giving
$$2\big|\{i \in [t] : \langle h_i, \beta \rangle = 1\}\big| \;\ge\; \mathrm{rank}(A(\beta)) - 2(56 - 2t) \;=\; \mathrm{rank}(A(\beta)) + 4t - 112 \qquad \forall \beta \in \Lambda^2(\mathbb F_2^8).$$
By $\mathrm{GL}(8,2)$ transitivity on alternating $8 \times 8$ matrices of fixed rank $2r$, Check 5 verifies the exact ranks $\mathrm{rank}(A(\beta)) = (20, 32, 40, 48)$ for $2r = (2, 4, 6, 8)$ respectively. Using the exact Delsarte–Goethals signed rank sums $P_r(s) := \sum_{\mathrm{rk}(\beta) = 2r} (-1)^{\langle h_{2s}, \beta \rangle}$ (computed exactly from $2s \times 2s$ base matrices for $s = 1, 2, 3$, extended via the exact alternating-matrix rank transition, and closed at $s = 4$ via exact association-scheme symmetry $N_{2s} P_r(s) = N_{2r} P_s(r)$, verified in Check 5!), the exact probability $\Pr_{\mathrm{rk}(\beta)=8}[\langle h, \beta \rangle = 1] = \frac{N_8 - P_4(s)}{2 N_8}$ across the four nonzero $\mathrm{GL}(8,2)$-orbits of $h \in \Lambda^2(\mathbb F_2^8)^*$ equals
$$\text{rk}(h) = 2:\; \frac{64}{127} = 0.503937, \quad \text{rk}(h) = 4:\; 0.499873, \quad \text{rk}(h) = 6:\; 0.500018, \quad \text{rk}(h) = 8:\; 0.499982,$$
with exact maximum $\frac{64}{127}$. Averaging $|\{i : \langle h_i, \beta \rangle = 1\}| \ge 2t - 32$ over uniform rank-8 forms $\beta$ yields
$$\frac{64}{127}\, t \;\ge\; 2t - 32 \;\implies\; \frac{190}{127}\, t \;\le\; 32 \;\implies\; t \;\le\; \frac{2032}{95} = 21.38947\ldots \;\implies\; t \le 21. \quad \blacksquare$$

*(Note on monomial packing in $\Lambda^3(\mathbb F_2^8)$:* We also searched all $280$ nonzero monomial pairs in $\Lambda^3(\mathbb F_2^8)$: while distinct-column zero-cross-overlap pairs *do* exist — e.g., $(x_0 x_1 x_4, x_2 x_3 x_5)$ with $h_1 = e_{x_6 x_7}$ and $(x_0 x_2 x_6, x_1 x_3 x_7)$ with $h_2 = e_{x_4 x_5}$ have all 4 cross-wedges zero — randomized max-clique search (3,000 trials) found maximum monomial zero-cross-overlap size $t = 10$.)*

### Direction 2 Master Inner-Code Summary Table

| Inner Code $C$ | $[L, r], d^\perp$ | Slack $\Delta = L-r-d_2$ | Standalone $c$ | Best Punctured-Glue $c$ (Exact $N \to \infty$) | Unconditional Ceiling (All $p \ge 0$) | Verdict vs `0.013448` / `0.014` |
|---|---|---|---|---|---|---|
| **`RM(2, 7)`** | $[128, 29], d^\perp=8$ | $0$ | `0.01338797` | **`0.01346200`** ($p=9$, Cert 3) | `0.01349590` (oracle) / `0.013612` | **CHAMPION** ($< 0.0135$) |
| `Tensor[128,31,8]` | $[128, 31], d^\perp=4$ | $0$ *(corr.: $d_2=97$!)* | `0.01331584` | `0.01335403` ($p=3<4$); `0.013375` ($p=6$) | $B_4=224$ caps $< 0.01339$ | Trails `RM(2,7)` |
| `QC4_60` | $[60, 16], d^\perp=4$ | $0$ ($d_2=44$) | `0.01319130` | `0.01326126` ($p=3<4$); `0.013295` ($p=5$) | $B_4=195$ caps $< 0.01331$ | Trails `RM(2,7)` |
| `C(RM(1,4), G_24)` | $[384, 71], d^\perp=8$ | $0$ ($d_2=313$) | $\le 0.013284$ | strictly decreasing in $p$ (`0.013204` at $p=7$) | **`0.013284`** (MacWilliams, $p=0$) | **NO** (rate-limited!) |
| `RM(3, 10)` | $[1024, 176], d^\perp=16$ | $0$ ($d_2=848$) | $\le 0.013098$ | strictly decreasing in $p$ (`0.013022` at $p=15$) | **`0.013098`** (int. MW, $p=0$) | **NO** (rate-limited!) |
| `RM(2, 8)` + Thm B | $[256, 37], d^\perp=8$ | $56$ ($d_2=163$) | `0.012468` ($t=10$) | strictly decreasing in $p$ (`0.012864` cap at $t=10, p=7$) | **`0.013445`** (Thm 3: $t \le 21 \implies s \ge 214$) | **NO** (Thm 3 cap $< 0.013448$!) |

*(Correction note:* Direct computation in `explore_d2.py` corrected Line 11's table entry for `Tensor[128,31,8] = C(RM(1,4), H_8)`: its true Schur-square dimension is $d_2 = 97$ (zero slack, $\alpha_{\mathrm{comp}} = 128/31 = 4.1290$), not $85$. Similarly `QC4_60` ($d_2 = 44$) and `C(RM(1,4), G_24)` ($d_2 = 313$) both have zero slack $\Delta = 0$.)*

---

## Section 4: Direction 4 — Sharp Theoretical Ceilings on Punctured-Glue $\mathcal C_p(C; B)$ (Theorem 4)

We settle Direction 4 completely with a **two-tier theorem** giving both the completely unconditional ceiling (across all $P, B, b$) and the razor-sharp block-averaged collision-wall ceiling (across all outer codes $B$, independent or correlated, even an impossible zero-dual-penalty oracle!):

### Theorem 4 (Unconditional & Exact Collision-Wall Ceilings for Punctured-Glue $\mathcal C_p(C; B)$) — PROVED

Let $C \subseteq \mathbb F_2^L$ be any binary linear code of dimension $r_C$ and minimum distance $d(C)$, let $1 \le p < d(C)$, $s = L - p$, and let $\mathcal C_p = \Phi(\mathrm{ev}_P^{-1}(B)) \subseteq \mathbb F_2^{Ns}$ be any punctured-glue code built from full-rank puncture sets $P^{(1)}, \dots, P^{(N)}$ and any linear outer code $B \subseteq \mathbb F_2^{pN}$ of rate $\rho_B := \dim(B)/(pN)$. Then:

1. **(Unconditional Subcode-Monotonicity + Transitive-Jensen Ceiling):** For **every** choice of $P^{(1)}, \dots, P^{(N)}$, **every** linear outer code $B$ (independent or arbitrarily correlated!), and **every** weight vector $b = (b^{(1)}, \dots, b^{(N)}) \in \mathbb Z_{\ge 0}^{Ns}$ with block average $K = \frac{1}{N}\sum_{c=1}^N \sum_{a \in S^{(c)}} b^{(c)}_a$,
   $$I_{\mathrm{blk}}(\mathcal C_p; b) \;\le\; \min\Bigl(r_C - p(1 - \rho_B),\;\; I_{\mathrm{TJ}}^C(K; q),\;\; I_{\mathrm{MW}}^{\mathbb Z}(s, K; q)\Bigr),$$
   where $I_{\mathrm{TJ}}^C(K; q) := r_C - \log_2 \sum_{w} A_w(C)\, q^{w K / L}$ (whenever $\mathrm{Aut}(C)$ is transitive) and $I_{\mathrm{MW}}^{\mathbb Z}(s, K; q)$ is the Schur-optimal integer-weight MacWilliams cap on $s$ coordinates summing to $K$. For **$C = \mathrm{RM}(2, 7)$** across all $p \in \{0, \dots, 20\}$, $u \in (0, 1)$, and $K \ge s$:
   - **Pure 8-divisible ($\rho_B \le 5/16$, Liu 2010):** $c_T(\mathcal C_p) \le \mathbf{0.01356384}$ (peaking at $p = 5$).
   - **Mod-2 self-triorthogonal ($\rho_B \le 1/2$, Line 12 Prop. 2.1):** $c_T(\mathcal C_p) \le \mathbf{0.01361227}$ (peaking at $p = 6$).
2. **(Exact Block-Averaged Collision-Wall Oracle Ceiling — 4-Line Proof):** For *any* linear outer code $B \subseteq \mathbb F_2^{pN}$ of rate $\rho_B$ (even an impossible oracle with $d^\perp(B) = \Omega(N)$!), whenever $\widehat f_k(q_0) \ge 0$ for all $k = 0, \dots, p$, the block-averaged annealed rate $I_{\mathrm{blk}}^{\mathrm{avg}} := \frac{1}{N}\bigl(\dim \mathcal C_p - \log_2 \mathbb E_{P, D}[M_{\mathcal C_p, D}(q_0)]\bigr)$ satisfies
   $$\boxed{I_{\mathrm{blk}}^{\mathrm{avg}}(\mathcal C_p(C; B)) \;\le\; \min\Bigl(\underbrace{r_C - \log_2 \widehat f_0(q_0)}_{\text{punctured } C|_S \text{ dual wall}},\;\; \underbrace{r_C - p(1 - \rho_B) - \log_2 \overline M_0(q_0)}_{\text{shortened } C_0(P) \text{ primal / collision wall}}\Bigr).}$$
   For **$C = \mathrm{RM}(2, 7)$** across all $p \ge 0$, $u \in (0, 1)$, and $b_a \in \{1, 2\}$:
   - **Pure 8-divisible ($\rho_B \le 5/16$):** $c_{\mathrm{ideal, 8div}}^{\mathrm{PG}} \le \mathbf{0.01344288}$ (peaking at $p = 4$; our Cert 1 `0.01343909` captures **`93.2%`** of the entire possible gain over `RM(2,7)`!).
   - **Mod-2 self-triorthogonal ($\rho_B \le 1/2$):** $c_{\mathrm{ideal, mod2}}^{\mathrm{PG}} \le \mathbf{0.01349590}$ (peaking at $p = 7$; `0.01348209` at $p = 9$).

#### Proof of Theorem 4
1. Every codeword of $\mathcal C_p$ restricts to a codeword of $C|_{S^{(c)}}$ on block $c$, so $\mathcal C_p \subseteq \bigoplus_{c=1}^N C|_{S^{(c)}}$. By Subcode Monotonicity (Line 02 Thm 1(3)), $I(\mathcal C_p; b) \le \sum_{c=1}^N I(C|_{S^{(c)}}; b^{(c)})$. Because $p < d(C)$, the map $C \to C|_{S^{(c)}}$ is a bijection, so extending $b^{(c)}$ by $p$ zeros on $P^{(c)}$ to $\tilde b^{(c)} \in \mathbb R_{\ge 0}^L$ preserves the weight enumerator identically: $I(C|_{S^{(c)}}; b^{(c)}) = I(C; \tilde b^{(c)}) \le I_{\mathrm{TJ}}^C(K_c; q)$ by $\mathrm{Aut}(C)$-transitivity and Jensen's inequality on the convex function $t \mapsto q^t$ (and concavity of $K \mapsto I_{\mathrm{TJ}}(K)$ averages over $c = 1..N$). The remaining two bounds are the exact dimension $\dim(\mathcal C_p)/N = r_C - p(1 - \rho_B)$ and Line 02 Thm 1(4) + Schur-convexity (Cor. 1.1).
2. On the primal side, dropping all $b \neq 0$ terms gives $\mathbb E_{P, D}[M_{\mathcal C_p, D}(q_0)] = \sum_{b \in B} \prod_{c=1}^N \overline M_{|b_c|} \ge \overline M_0(q_0)^N$, so dividing $|\mathcal C_p| = 2^{N(r_C - p(1 - \rho_B))}$ by this lower bound yields $I_{\mathrm{blk}}^{\mathrm{avg}} \le r_C - p(1 - \rho_B) - \log_2 \overline M_0(q_0)$. On the dual side, dropping all $s \neq 0$ terms in $\sum_{s \in B^\perp} \prod_{c=1}^N \phi(|s_c|) \ge 1$ (valid since $\phi(k) \ge 0$) gives $\mathbb E_{P, D}[M_{\mathcal C_p, D}(q_0)] \ge 2^{\dim(B) - pN} \widehat f_0(q_0)^N$, yielding $I_{\mathrm{blk}}^{\mathrm{avg}} \le r_C - \log_2 \widehat f_0(q_0)$. $\blacksquare$

**Answering Direction 4's Core Question:** *Can $\mathcal C_p(\mathrm{RM}(2,7); B)$ ever beat Line 02 Thm 6's `0.01346344`?* **Yes in principle** (because deleting $p$ parity qubits lowers $T_{0,\mathrm{blk}} = 2K + 128 - p$ below $2K + 128$, pushing the oracle ceiling to `0.01349590` and the unconditional ceiling to `0.01361227`), **but** Proposition 2.1's rigidity of rate-$1/2$ mod-2 triorthogonal codes (uniquely $\mathrm{Rep}_2$) and Conjecture 2.4's projective $5/16$ rate ceiling force every actual outer code with $\rho_B > 5/16$ to pay $\mathrm{Rep}_2$'s weight-2 dual penalty $\approx \frac{p}{2}\theta_{\mathrm{Rep}}\log_2(1 + \phi_1^2)$, capping actual `RM(2,7)` punctured-glue at **`0.0134621`** — and even an impossible oracle outer code cannot reach **`0.0135`**.

---

## Section 5: Direction 3 — 64-Core Targeted Hunt for Non-Cyclic High-Rate, High-$d^\perp$ Mod-2 Self-Triorthogonal Codes ($L \in [66, 256]$)

Line 12 proved via Delsarte LP that breaking `0.014` inside `S41807` requires $L \ge 66$ ($d^\perp \ge 6$) or $L \ge 72 / 84$ ($d^\perp \ge 8$) with $\rho > 0.2565$ (and Line 11 Thm D requires $\alpha_{\mathrm{comp}} = 1 + d_2/r < 4.89$). Using 60 threads on `r66-cpu-2`, we systematically hunted **six genuinely non-cyclic families** not covered by Line 12:

### Complete 6-Family Direction 3 Benchmark Table (`r66-cpu-2`, `~/line31/`)

| # | Family / Construction | Lengths $L$ / Scope | Projective Triorth Hits | $d^\perp \ge 6$ Hits | Best Rate / Best Code & Key Finding |
|---:|---|---|---:|---:|---|
| 1 | **1-Gen 4-Circulant QC MitM** ($T_0 \oplus T_1 = T_2 \oplus T_3$) | $p \in \{18..22, 24, 25, 27, 28, 30, 31\}$, $L \in [72, 124]$ (**EXHAUSTIVE** $106.6\text{M}$ pairs at $p=18$; $60.5\text{M}$ each at $p=19..31$) | **1,259,000+** (1,224,730 at $p=18$) | **$0$** | **New `QC4_72 = [72, 19, 8]`** ($B_4=234, c_T \ge \mathbf{0.01320065} > \text{QC4\_60}$); `QC4_84=[84,22]` ($B_4=273$); `QC4_96=[96,25]` ($B_4=456$); `QC4_124=[124,32]`! Every $3 \mid p$ hits $B_4 / L = 13/4 = 3.25$ wall! |
| 2 | **$\mathrm{PSL}(2, p)$-Invariant on $\mathbb P^1(\mathbb F_p)$** | All 26 primes $p \in [67, 193]$ ($L = p + 1 \in [68, 194]$) | $0$ | **$0$** | For $p \equiv \pm 3 \pmod 8$: irreducible (dim $p-1$); for $p \equiv \pm 1 \pmod 8$: only nontrivial submodules are self-dual QR codes (dim $(p+1)/2$), never triorthogonal! |
| 3 | **Dihedral $\mathbb F_2[D_{2n}]$ Left Ideals** | $n \in \{35,39,41,43,45,47,51,55,63\}$ ($L \in [70, 126]$, 1,350 trials) | $0$ | **$0$** | Zero projective triorthogonal principal left ideals in $[70, 126]$ |
| 4 | **Affine Quadrics $Q^\pm \subset \mathbb F_2^8$ & Grassmannian $\mathrm{Gr}(2,5)$** | $Q^\pm$ rk 4/6/8 ($L = 96, 112, 120, 136$, 2,400 max-subcode trials); $\mathrm{Gr}(2,5)$ ($L=155$) | many ($B_4 \ge 546$) | **$0$** | Max on $Q^\pm(L=120)$: $[120, 25]$ ($B_4=546$); on rk-4 $Q(L=96)$: $[96, 26]$ ($B_4=840$); $\mathrm{Gr}(2,5)$ deg-1 $[155, 10]$ triorth, deg-2 non-triorth |
| 5 | **Exact Maximal Non-Cyclic Extensions of $d^\perp \ge 6$ Seeds** | Cyclic `[86,17]`, `[94,16]` (exact branch-and-bound in $(C^{\star 2})^\perp/C$); `RM(2,8)` in $\Lambda^3(\mathbb F_2^8)$ | all | **2 new** | **`[86, 17]` $\to$ `[86, 18]`** ($\rho = 0.2093, d^\perp = 6$); **`[94, 16]` $\to$ `[94, 18]`** ($\rho = 0.1915, d^\perp = 6$); `RM(2,8)+V` never exceeded $\dim V = 21$ ($\mathrm{RM}(2,7)^{\oplus 2}$) |
| 6 | **60-Core Greedy Dual-Killer + Non-Affine 3-Flat Collapse** | $L \in \{68..128\}$ (2,880 greedy trials) + 3-flat/4-flat collapses of `RM(2,7)` | 3-flat: $[120,26]$ | **1 new** | **New `C_[120,26]`** ($d^\perp = 6, B_6 = 2240$, $c = 0.013250$); greedy search confirms generic Schur-square explosion $\binom{k+1}{2} \gg L - k$ before $k$ reaches sphere-packing threshold $2\log_2 L$! |

### New Explicit Non-Doubly-Even Code `QC4_72` = $[72, 19, 8]$ (Theorem 5, Check 6a) — PROVED
Let $p = 18$ and let $C_{\mathrm{QC4}, 72} \subseteq \mathbb F_2^{72}$ be the extended 1-generator 4-circulant code spanned by $\mathbf 1_{72}$ and the $18$ simultaneous cyclic shifts of
$$(g_0, g_1, g_2, g_3) \;=\; (3527,\; 18139,\; 3023,\; 26201) \;\in\; \bigl(\mathbb F_2[x]/(x^{18} - 1)\bigr)^4.$$
Then (`verify_line31.py`, Check 6a):
1. $C_{\mathrm{QC4}, 72}$ has length $L = 72$, dimension $19$ ($\rho = 19/72 = 0.26389 > 0.2565$), $d_{\min} = 8$, $d^\perp = 4$, $B_4 = 234$ ($B_4/L = 3.25$), is **mod-2 self-triorthogonal**, and its $524{,}288$ codewords hit all four even residues $\{0, 2, 4, 6\} \pmod 8$.
2. With block weights $b = (1^{18}, 2^{54})$ ($K = 126, T_0 = 324$) at Pythagorean $(u, v) = (308/533, 435/533)$ ($\lambda = 196/743$, $q_0 = 832894/10^6 > 2^{-\lambda}$, $M < 18421/1000 < 2^{42033/10000}$), exact `Fraction` arithmetic certifies
   $$c_T \;\ge\; \frac{25{,}894{,}225}{1{,}961{,}587{,}178} \;=\; \mathbf{0.0132006496\ldots} \;>\; \frac{287525}{21796562} = 0.0131913005\ldots \quad (\text{Line 12 }\mathtt{QC4\_60}).$$

**Diagnosis of the $d^\perp \ge 6$ Non-Cyclic Barrier:** Combining Line 12's 11 families with our 6 additional non-cyclic families (including 1.26 million projective 4-circulant codes up to $L = 124$) illuminates the fundamental structural obstruction: $d^\perp \ge 6$–$8$ requires $k \gtrsim 2\log_2 L$–$3\log_2 L$ (sphere-packing on $C^\perp$), whereas a generic $k$-dim code has Schur square $\binom{k+1}{2} \gg L - k$. Almost every algebraic mechanism that collapses $\dim(C^{\star 2})$ below $3k$ (4-circulants, quadrics, Kronecker/tensor products) simultaneously injects $O(L)$ weight-4 dual checks ($B_4 / L \ge 3.25$ across all $1.26\text{M}$ 4-circulant hits!), leaving **`RM(2,7)` unique and undefeated** at $d^\perp \ge 6$. Breaking `0.014` (`S41810`) therefore belongs to **non-$Z$-checked / non-partial-swap tracks** (such as Wave 3's Ramond / ternary-Dicke / shifted-crossing program!).

---

## Section 6: Verification Artifacts & `## Attempts` Entry for `S41810`

### Local Verification Command & Exact Output
```bash
uv run --with numpy python -u scripts/run_capped.py --gib 1 --floor 10 \
  attacks/round66-exponent-push/verify_line31.py
```
```text
================================================================================
Round 66 — Wave 3, Line 31: Exact-Rational & Algebraic Verification Suite
================================================================================
[PASS] CERT 1 — PURE S41807 TRIPLY-EVEN ALL-TIME WORLD RECORD (p=4, RM(1,4)):
       p=4, s=124, s1=32, K_blk=216, T0_blk=556, N0=80,000,000, boxes=27
       c_T >= 394969618368/29389606063177 = 0.013439091954  (time 0.84s)
[PASS] CERT 2 — MOD-2 SELF-TRIORTHOGONAL RECORD AT p=7 < 8 (JOINT 4/5 Rep2 + 1/5 RM14):
       p=7, s=121, s1=32, K_blk=210, T0_blk=541, N0=80,000,000, boxes=31
       c_T >= 792932668080/58938539436997 = 0.013453551372  (time 1.02s)
[PASS] CERT 3 — ALL-TIME OVERALL WORLD RECORD ON c_T (p=9, PURE Rep2, F3+{x*} EXCLUDED!):
       p=9, s=119, s1=32, K_blk=206, T0_blk=531, N0=80,000,000, boxes=25
       c_T >= 145521018466/10809760770219 = 0.013462001756  (time 0.84s)
[PASS] Check 4 (Exhaustive S_joint + Concrete Joint-Permuted Codes, 0.65s):
       S_joint(N=4, p=2 & p=3) on RM(1,3): 0 exact rational discrepancy vs exhaustive enumeration!
       Joint C_4 [1984, 420] (8-div, 8675 nz pairs), C_7 [1936, 405] (6819 nz pairs), C_9 [1904, 392] (6348 nz pairs): PASS!
       Direct Z/8Z unsigned + signed check on joint C_2(RM(1,4); pi(Rep_2^16)) [224, 64]: PASS!
[PASS] Check 5 (RM(2,8) Odd-Multiplicity Obstruction t_max <= 21, 0.05s):
       Lambda^3(F_2^8) orbit ranks verified = (20, 32, 40, 48); max Pr_rk8[<h,beta>=1] = 64/127;
       t_max(RM(2,8)) <= 2032/95 = 21.389474 => t_max <= 21 => s >= 214 => c <= 0.013445 < 0.013448!
[PASS] Check 6 (New Codes QC4_72 & C_[120,26], 0.19s):
       QC4_72 [72, 19, 8] (non-doubly-even, B_4=234): c_T >= 25894225/1961587178 = 0.0132006496 > QC4_60 (0.0131913005)!
       C_[120, 26] (non-affine 3-flat): mod-2 triorth, B_1=B_2=B_3=B_4=B_5=0 (d^perp=6!), B_6=2240!
================================================================================
ALL LINE 31 CHECKS PASSED IN 3.60s!
  Cert 1 (Pure S41807 Triply-Even, p=4)     : c_T >= 394969618368/29389606063177 = 0.013439091954
  Cert 2 (Mod-2 Triorth, p=7 < 8 Joint)     : c_T >= 792932668080/58938539436997 = 0.013453551372
  Cert 3 (Mod-2 Triorth, p=9 ALL-TIME BEST) : c_T >= 145521018466/10809760770219 = 0.013462001756
================================================================================
[run_capped] done, peak RSS 0.08 GiB, exit 0
```

### Proposed `## Attempts` Entry for `S41810`
- `2026-11-27 (Round 66 Line 31)`: Pushed punctured-glue and non-cyclic mod-2 self-triorthogonal codes to their sharp limits (`r66-cpu-2` 64-core + 100% zero-float exact rational `verify_line31.py`, 3.60s). Proved **three new all-time certified world records on $c_T$** via the **1D Exact Convex-Endpoint Saddle-Point Theorem** for joint-permuted outer codes $\pi(B_0) \subseteq \mathbb F_2^{pN}$ (eliminating finite-$N$ truncation, $(\beta,\gamma)$-relaxation, and integer-slot loss) and **Exact Single-Orbit $F_3 \sqcup \{x^*\}$ Exclusion** breaking $p < d^\perp(\mathrm{RM}(2,7)) = 8$: (i) **Pure `S41807` verbatim (8-divisible)** $c_T \ge 394969618368/29389606063177 = 0.0134390920\ldots$ ($p=4$, $\mathrm{RM}(1,4)$, $N_0 = 8\times 10^7$, capturing $93.2\%$ of the gap to the impossible oracle ceiling `0.01344288`), (ii) **Mod-2 self-triorthogonal ($p = 7 < 8$, joint $\frac{4}{5}\mathrm{Rep}_2 + \frac{1}{5}\mathrm{RM}(1,4)$)** $c_T \ge 792932668080/58938539436997 = 0.0134535514\ldots$, and (iii) **All-Time Overall Record ($p = 9$, pure $\mathrm{Rep}_2$, $22{,}677{,}120$ bad 9-sets excluded algebraically)** $c_T \ge 145521018466/10809760770219 = 0.0134620018\ldots$ (`0.01346217` with 2-flat-free cap $P_9$; $>98.1\%$ of gap to `0.01346344`). Proved exact ceilings ruling out `0.0135` / `0.014` for `RM(2,7)` punctured-glue (`0.01344288` 8-div oracle, `0.01349590` mod-2 oracle, `0.013612` unconditional), proved exact $\Lambda^3(\mathbb F_2^8)$ rank-48 obstruction $t_{\max}(\mathrm{RM}(2,8)) \le 21 \implies c \le 0.013445$, proved rate-limited no-go for `RM(3,10)` (`0.013098`) and `C(RM(1,4), G_24)` (`0.013284`), and searched 6 new non-cyclic families at $L \in [68, 194]$ (1.26M projective 4-circulants up to $L=124$, $\mathrm{PSL}(2,p)$, dihedral $D_{2n}$, quadrics $Q^\pm$, Grassmannian $\mathrm{Gr}(2,5)$, exact `[86,18]`/`[94,18]` extensions, 2,880 greedy dual-killer trials), finding new `QC4_72 = [72,19,8]` ($c_T \ge 25894225/1961587178 = 0.01320065 > \text{QC4\_60}$) and non-affine 3-flat $C_{[120,26]}$ ($d^\perp=6, B_6=2240$), with zero $d^\perp \ge 6$ codes exceeding `RM(2,7)`; did not break `0.014` (`attacks/round66-exponent-push/31-pushing-punctured-glue-and-noncyclic-triorthogonal-past-014.md`).
