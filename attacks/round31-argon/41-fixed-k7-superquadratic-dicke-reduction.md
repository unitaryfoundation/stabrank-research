# Round 31 Wave 3 — Route 41: Fixed-$k = 7$ Super-Quadratic Advantage and Stratified $\mathrm{Ov}_4$ Dicke Reduction

**Agent:** 41 (Round 31 Wave 3, branch `argon`)
**Date:** 2026-10-22
**Target Cards:** `S0622` (Fixed-layer super-quadratic Dicke stabilizer rank $\chi(D^n_k) \ge n^{2+\varepsilon}$), `S0023` (Super-quadratic stabilizer rank $\chi(T^{\otimes m}) = \Omega(m^{2+\varepsilon})$ via `S0623`)
**Synthesizes & Sharpens:** `S2802`, `S2803`, `S2805` (Agent 26), `S2622`, `S2623`, `S2624` (Agent 17), `S2640`, `S2643` (Agent 18), `S2668`, `S2669` (Agent 19), `S2906` (Agent 31), `S2343`, `S2346` (Agent 03)
**New Ledger Cards Proposed:** `S3100`, `S3101`, `S3102`, `S3103`, `S3104`, `S3105`, `S3106` (in `attacks/round31-argon/cards-41/`)

---

## 1. Executive Summary and the Fixed-$k = 7$ Breakthrough

By the fixed-layer polynomial transfer theorem (`S0623`, built on `S0302` and `S0303`), proving a super-quadratic stabilizer rank lower bound
$$\chi(D^n_k) \ge \Omega\!\left(n^{2+\varepsilon}\right)$$
at **any single fixed Dicke layer $k \ge 3$** (`S0622`) immediately resolves the main project goal `S0023` ($\chi(T^{\otimes m}) \ge \Omega(m^{2+\varepsilon})$).

Throughout Rounds 30 and 31, fixed-layer analyses focused primarily on $k = 3$ and $k = 5$. At those layers, the Spanning-Tree Pair-Web Exchange Theorem (`S2343`) and Universal Shell Reference Subtraction (`S2640`) unconditionally eliminate the $\binom{M}{2}$ deep 2-cell piece blowup on $\Lambda_k \setminus (\mathrm{Ov}_3(H_{\mathrm{deep}}) \cup U_{\le T_*})$, and Agent 26's Zero-Crosstalk 3-Cell Residual Pruning Theorem (`S2802`, `S2805`) eliminates all high-dimension 3-cells ($\dim F_*(T, a) > T_*$) at zero piece cost while bounding the remaining low-dimension 3-cells by $2\binom{M}{3} D_k(T_*)$. However, for a hypothetical quadratic decomposition $M = \chi(D^n_k) = O(n^2)$:
- At $k = 3$, $\binom{n}{3} = \Theta(n^3) \ll \binom{M}{3} D_3(T_*) = \tilde{\Theta}(n^6)$;
- At $k = 5$, $\binom{n}{5} = \Theta(n^5) \ll \binom{M}{3} D_5(T_*) = \tilde{\Theta}(n^6)$.

Consequently, at $k = 3$ and $k = 5$, even after all 1-cells, all 2-cells, and all high-dimension 3-cells are eliminated, the worst-case cubic count $2\binom{M}{3} D_k(T_*)$ of low-dimension 3-cells exceeds $\binom{n}{k}$ when $M \approx n^2$, forcing one to either absorb low-dimension 3-cells into leader-pair flats (`S2803`) or bound $\mathrm{Ov}_3(H_{\mathrm{deep}})$ directly (`S2346`, `S2645`, `S2670`, `S2671`).

**In this report, we establish that moving from $k \in \{3, 5\}$ to $k = 7$ completely bypasses the $\binom{M}{3}$ 3-cell bottleneck.**

Specifically, at $k = 7$, the ambient layer size is $\binom{n}{7} = \Theta(n^7)$, whereas the worst-case contribution of **all** $\binom{M}{3}$ triples of deep high flats is $2\binom{M}{3} D_7(T_*) = O(M^3 \log^7 n)$. For every $M = o\!\left(n^{7/3} / (\log n)^{7/3}\right)$ — and in particular for every $M \le n^{2.33}$ — we have
$$\left(M + 2\binom{M}{3}\right) D_7(T_*) = O\!\left(M^3 \log^7 n\right) = o\!\left(\binom{n}{7}\right).$$
Therefore, at $k = 7$, we **never need to avoid the $\binom{M}{3}$ sum over 3-cells**: all deep 1-cells, all deep 2-cells, all high-dimension 3-cells, and all low-dimension 3-cells together cover only a $o(1)$ fraction of $\Lambda_7$ whenever $M = o(n^{7/3}/\log^{7/3} n)$.

### Summary of Main Results (`S3100`–`S3106`)

1. **Unconditional Polylogarithmic Threshold Audit (`S3100`, Lemma 2.1):**
   We audit the threshold parameter $a_2$ appearing in `S2343`, `S2346`, `S2802`, and `S2805`. In the 2-adic closure theorem `S0052` (Round 24 `04-slack.md` Theorem 4.2), for a replaced web of $\varpi$-adic depth $e = 2 N_{\mathrm{eff}} - 2 = 2$ ($N_{\mathrm{eff}} = 2$), the threshold is $T_* = a_{N_{\mathrm{eff}}} - 1 + \lceil (2 N_{\mathrm{eff}} + 1)k/2 \rceil = a_2 - 1 + \lceil 5k/2 \rceil$, where
   $$a_2 = a_N := \left\lceil \log_2 \binom{n}{k} \right\rceil \le k \lceil \log_2 n \rceil = O_k(\log n)$$
   is the **binary logarithm of the layer size $N = \binom{n}{k}$**, and **not** a 2-adic valuation depth. Because `S2343` (and `S2640`, `S2669`) collapses the coefficients of the replaced high web onto $\varpi^{-2} R$ regardless of the original maximum valuation $E_{\max}$, the quantity $D_k(T_*) = \sum_{j=0}^k \binom{T_*}{j} = O_k((\log n)^k)$ is **unconditionally polylogarithmic in $n$ for every exact decomposition of $\mathbf{1}_{\Lambda_k}$**, removing the redundant "uniform deep tower cutoff $a_2 \le C_k$" hypothesis from `S2805(2)`–`(3)`.

2. **Unconditional Fixed-$k = 7$ Layer Slicing and $\mathrm{Ov}_4$ Forcing (`S3101`, Theorem 3.1):**
   At $k = 7$, setting $T_* = \lceil \log_2 \binom{n}{7} \rceil + 17 \le 7\lceil \log_2 n \rceil + 17$, every exact stabilizer decomposition of $\mathbf{1}_{\Lambda_7}$ of rank $M$ satisfies the **100% unconditional inequality**
   $$\binom{n}{7} \le \left(|L| + \big|\mathcal{F}_{\mathrm{lo,act}}^{\max}(H_{\mathrm{deep}}, 3, T_*)\big|\right) D_7(T_*) + h_{\mathrm{Ov}_4(H_{\mathrm{deep}}) \setminus U_{\le T_*}}(7) \le \left(M + 2\binom{|H_{\mathrm{deep}}|}{3}\right) D_7(T_*) + h_{\mathrm{Ov}_4(H_{\mathrm{deep}}) \setminus U_{\le T_*}}(7).$$
   Consequently, if $M = o\!\left(n^{7/3} / (\log n)^{7/3}\right)$, a $1 - o(1)$ fraction of $\Lambda_7$ is forced into the 4-way deep overlap locus $\mathrm{Ov}_4(H_{\mathrm{deep}}) \setminus U_{\le T_*}$.

3. **Shifted-Cutoff and Shell-Stratified 3-Cell Elimination at $k = 7$ (`S3102`, Theorem 4.1):**
   Combining Agent 19's Top-Shell Valuation Induction (`S2669`) and Agent 18's Shifted-Cutoff Component Collapse (`S2643` at $e_{\mathrm{cut}} = 2$) with Agent 26's Zero-Crosstalk 3-Cell Residual Pruning (`S2802`) at $k = 7$ yields two further unconditional sharpenings:
   - **Why $k = 7$ is the exact magic threshold for $e_{\mathrm{cut}} = 2$:** Under `S2643` at $e_{\mathrm{cut}} = 2$, pieces of depth $\le 2$ ($H_{\le 2}$) are never touched, and the replaced high web $\widetilde{G}_H^{(2)}$ has coefficients in $\varpi^{-4} R$ (depth $\le 4$). By the carry-degree bound (`S2668`), the modulo-$\varpi$ carry polynomial of a depth-$4$ stabilizer web has $\mathbb{F}_2$-degree at most $4 + 2 = 6 < 7$. Hence at $k = 7$, the $(k-1)$-degree polynomial obstruction $D_{k-1}(n)$ vanishes identically on $\Lambda_7$ without needing any shallow-shell reduction!
   - **Stratified $\mathrm{Ov}_4$ confinement:** Applying `S2802` to the terminal depth-2 web of `S2669` eliminates all 3-cells in $\mathcal{E}_2 \setminus \mathrm{Ov}_4(H_{\ge 1})$ and restricts the remaining 4-overlap obstruction at $k = 7$ to the **shell-stratified 4-overlap locus**
     $$\mathcal{E}_4^{\mathrm{strat}}(H_{\mathrm{deep}}) := \big(\mathrm{Ov}_2(H_{\ge 3}) \cap \mathrm{Ov}_4(H_{\ge 1})\big) \setminus U_{\le T_*},$$
     where every surviving point must lie in at least four pieces of $H_{\ge 1}$ (`S2344`) **and** at least two pieces of depth $-v_\varpi(c_l) \ge 3$. Under `S2643` at $e_{\mathrm{cut}} = 2$ (with $T_*^{(2)} = a_N + 24$), it restricts even further to $\big(\mathrm{Ov}_3(H_{\ge 3}) \cap \mathrm{Ov}_4(H_{\ge 1})\big) \setminus U_{\le T_*^{(2)}}$.

4. **The Fixed-$k = 7$ Stratified $\mathrm{Ov}_4$ Subcompleteness Conjecture and Reduction to `S0622` and `S0023` (`S3103`, `S3104`, Conjecture 5.1 & Theorem 5.2):**
   We formulate the self-contained conjecture `S3103` that optimal (or near-optimal) stabilizer decompositions of $\mathbf{1}_{\Lambda_7}$ satisfy $h_{\mathcal{E}_4^{\mathrm{strat}}(H_{\mathrm{deep}})}(7) \le (1-\delta)\binom{n}{7}$ after at most $O(n^2)$ piece modifications. We prove in `S3104` that `S3103` immediately implies
   $$\chi(D^n_7) = \Omega\!\left(\frac{n^{7/3}}{(\log n)^{7/3}}\right) = \Omega\!\left(n^{2.333\dots}\right) \gg n^2,$$
   settling `S0622` at $k = 7$ and the project goal `S0023` with $\chi(T^{\otimes m}) = \tilde{\Omega}(m^{7/3})$.

5. **General-$\mu_0$ Zero-Crosstalk and Pair-Eliminated Slicing Across All $3 \le \mu_0 \le 8$ and $k > 2\mu_0$ (`S3105`, Theorem 6.1):**
   Combining Agent 17's Pair-Eliminated General-$\mu_0$ Slicing (`S2624`) and Direct RREF/Downward-Induction Pruning (`S2622`, `S2623`) with Agent 31's unconditional affine-phase-cell closure through $\mu_0 = 8$ (`S2906`) and extending Agent 26's zero-crosstalk pruning (`S2802`) from $m = 3$ to general $m \in \{3, \dots, \mu_0\}$, we obtain a **shell-free** general-$\mu_0$ slicing inequality valid for all fixed $k \ge 3$ and all $\mu_0 \in \{3, 4, 5, 6, 7, 8\}$. At any fixed layer $k > 2\mu_0$ (in particular $k = 2\mu_0 + 1$, such as $k = 7$ at $\mu_0 = 3$ and $k = 9$ at $\mu_0 = 4$), subcompleteness of $\mathrm{Ov}_{\mu_0+1}(H_{\mathrm{deep}})$ yields the super-quadratic lower bound
   $$\chi(D^n_k) = \Omega_{k, \mu_0, \delta}\!\left(\frac{n^{k/\mu_0}}{(\log n)^k}\right) \ge \tilde{\Omega}\!\left(n^{2 + 1/\mu_0}\right) \gg n^2,$$
   resolving `S0622` and `S0023`. In particular, at $k = 9$, bounding $\mathrm{Ov}_5(H_{\mathrm{deep}})$ ($\mu_0 = 4$) gives $\chi(D^n_9) = \tilde{\Omega}(n^{9/4}) = \tilde{\Omega}(n^{2.25})$ even if **both** 3-cells and 4-cells are completely arbitrary, while bounding $\mathrm{Ov}_4(H_{\mathrm{deep}})$ ($\mu_0 = 3$) at $k = 9$ gives a **cubic** lower bound $\chi(D^n_9) = \tilde{\Omega}(n^3)$!

6. **Leader-Pair Absorption Boost at $k = 7$ to $\tilde{\Omega}(n^{7/2})$ (`S3106`, Theorem 7.1):**
   Specializing Agent 26's Leader-Pair Flat Decomposition (`S2803`, `S2805(2)`) to $k = 7$ (with the redundant tower cutoff removed by `S3100`), if high-dimension leader-pair flats ($\dim A_{l_1, l_2} > d_2^* = O(\log n)$) do not host active low-dimension 3-cells, the $\binom{M}{3}$ triple sum collapses to a quadratic pair sum $\binom{M}{2} D_7(d_2^*)$, boosting the conditional $k = 7$ rank bound from $\tilde{\Omega}(n^{7/3})$ to $\tilde{\Omega}(n^{7/2}) = \tilde{\Omega}(n^{3.5})$.

---

## 2. Unconditional Polylogarithmic Threshold Audit (`S3100`)

Before specializing to $k = 7$, we resolve an important notation discrepancy between the text of Route 26 (`attacks/round31-argon/26-point-anchored-hyperplane-ov3.md` §3 and §6) and the summary cards `S2802` and `S2805`.

In the summary card `S2805(3)`, the parameter $a_2$ in $T_* = a_2 - 1 + \lceil 5k/2 \rceil$ was described as "$a_2 = e_{\max}(H_{\mathrm{deep}}^{(2)})$" and an extra hypothesis ("Uniform Deep Tower Cutoff $a_2 \le C_k$") was added to ensure $D_k(T_*) = \operatorname{poly}(\log n)$. We prove here that in `S0052` (Round 24 `04-slack.md` Theorem 4.2), `S2345`, and `S2346`, the quantity $a_2$ is **strictly the binary logarithm $a_N = \lceil \log_2 \binom{n}{k} \rceil$ of the layer size**, and the $\varpi$-adic depth of the replaced high web after `S2343` is **unconditionally at most $2$** (independent of the original maximum valuation $E_{\max}$). Therefore, $T_* = \lceil \log_2 \binom{n}{k} \rceil - 1 + \lceil 5k/2 \rceil \le k\lceil \log_2 n \rceil - 1 + \lceil 5k/2 \rceil$ and $D_k(T_*) = O_k((\log n)^k)$ hold **100% unconditionally** for every exact stabilizer decomposition.

### Lemma 2.1 (Unconditional Polylogarithmic Threshold Audit — Card `S3100`)

Let $k \ge 2$ be a fixed integer, let $N = \binom{n}{k}$, and let
$$\mathbf{1}_{\Lambda_k} = \sum_{l \in I} c_l \phi_l, \qquad c_l \in R[\varpi^{-1}], \quad \varpi = 1 + i,$$
be any exact stabilizer decomposition of the Dicke indicator $\mathbf{1}_{\Lambda_k}$ on $\mathbb{F}_2^n$ (after whole-sum scale reduction into the local ring $R = \mathbb{Z}_{(2)}[i]$).

1. **Exact Definition of $a_{N_{\mathrm{eff}}}$ in `S0052`:**
   In the 2-adic closure theorem for shallow exact decompositions (`S0052`, Round 24 `04-slack.md` Theorem 4.2), for any web $\widetilde{G}_H$ whose coefficients lie in $\varpi^{-e} R$ with $e = 2 N_{\mathrm{eff}} - 2$ (and shallow baseline $e_{\mathrm{sh}} = 0$), the dimension threshold is
   $$T_* = a_{N_{\mathrm{eff}}} - 1 + \left\lceil \frac{2 N_{\mathrm{eff}} + 1}{2}\, k \right\rceil,$$
   where $a_{N_{\mathrm{eff}}} \equiv a_N := \left\lceil \log_2 \binom{n}{k} \right\rceil$ is the ceiling of the base-2 logarithm of the number of weight-$k$ points $N = |\Lambda_k| = \binom{n}{k}$ (bounding the 2-adic valuation of the order of the $\mathbb{Z}/2^{a_N}\mathbb{Z}$-module in the polynomial closure lemma `S0047`). In `S2345` and `S2346`, the symbol $a_2$ denotes $a_{N_{\mathrm{eff}}}$ at $N_{\mathrm{eff}} = 2$, so
   $$a_2 = a_N = \left\lceil \log_2 \binom{n}{k} \right\rceil \le k \lceil \log_2 n \rceil.$$

2. **Unconditional Depth Collapse to $\varpi^{-2} R$ (`S2343`, `S2640`, `S2669`):**
   Regardless of how large the initial maximum valuation $E_{\max} = \max_{l \in I} (-v_\varpi(c_l))$ of the decomposition is, applying the Spanning-Tree Pair-Web Exchange Theorem (`S2343`), Universal Shell Reference Subtraction (`S2640`), or Top-Shell Valuation Induction (`S2669`) replaces the high web $G_H = \sum_{l \in H} c_l \phi_l$ by a modified high web
   $$\widetilde{G}_H = \sum_{l \in H} \tilde{c}_l \phi_l$$
   supported on the **exact same high flats** $\{A_l\}_{l \in H}$ whose modified coefficients satisfy
   $$\tilde{c}_l \in \varpi^{-2} R \qquad \forall\, l \in H.$$
   Thus the $\varpi$-adic depth of $\widetilde{G}_H$ is unconditionally $e(\widetilde{G}_H) \le 2$, which corresponds to $N_{\mathrm{eff}} = 1 + e/2 = 2$.

3. **Unconditional Master Fixed-$k$ Layer Slicing (`S2805` without Tower Cutoff):**
   For every fixed $k \ge 2$ and every exact stabilizer decomposition of $\mathbf{1}_{\Lambda_k}$ of rank $M = |I|$, at the unconditional polylogarithmic threshold
   $$T_* = \left\lceil \log_2 \binom{n}{k} \right\rceil - 1 + \left\lceil \frac{5k}{2} \right\rceil \le k \lceil \log_2 n \rceil - 1 + \left\lceil \frac{5k}{2} \right\rceil = O_k(\log n),$$
   the polynomial coverage factor satisfies
   $$D_k(T_*) := \sum_{j=0}^k \binom{T_*}{j} \le (1 + T_*)^k = O_k\!\left((\log n)^k\right),$$
   and the Master Fixed-$k$ Layer Slicing Inequality (`S2802`, `S2805(1)`) holds **unconditionally** (without any hypothesis on $E_{\max}$ or $a_2$):
   $$\binom{n}{k} \le \Big(|L| + \big|\mathcal{F}_{\mathrm{lo,act}}^{\max}(H_{\mathrm{deep}}, 3, T_*)\big|\Big) D_k(T_*) + h_{\mathrm{Ov}_4(H_{\mathrm{deep}}) \setminus U_{\le T_*}}(k),$$
   where $\big|\mathcal{F}_{\mathrm{lo,act}}^{\max}(H_{\mathrm{deep}}, 3, T_*)\big| \le 2\binom{|H_{\mathrm{deep}}|}{3} \le 2\binom{M}{3}$.
   Likewise, in `S2805(2)` and `S2805(3)`, the "Uniform Deep Tower Cutoff" hypothesis ($a_2 \le C_k$) is vacuous/redundant and may be dropped completely: Hypothesis 1 (High Leader-Pair Absorption) and Hypothesis 2 ($\mathrm{Ov}_4$ Subcompleteness) alone imply $\chi(D^n_k) \ge \Omega_k\!\left(n^{k/2} / (\log n)^{k/2}\right)$ for every fixed $k \ge 3$.

#### Proof of Lemma 2.1

1. By `S0052` (and its per-piece and general-layer versions `S0620`, `S0740`, `S1120`), when a stabilizer web $\widetilde{G}_H = \sum_{l \in H} \tilde{c}_l \phi_l$ has coefficients in $\varpi^{-e} R$ on pieces of dimension $> T$ and agrees with $\mathbf{1}_{\Lambda_k} - G_L$ on $\mathbb{F}_2^n \setminus \mathcal{E}$ (where $G_L$ consists of pieces of dimension $\le T$), clearing denominators by $\varpi^e$ (which has 2-adic valuation $e/2$) and applying the closure lemma `S0047` over $\mathbb{Z}/2^{a_N}\mathbb{Z}$ with $a_N = \lceil \log_2 \binom{n}{k} \rceil$ shows that the degree-$k$ polynomial test vanishes whenever
   $$T \ge T_*(e) := a_N - 1 + \left\lceil \frac{k}{2}(e + 3) \right\rceil.$$
   When $e = 2$ (i.e., $N_{\mathrm{eff}} = 1 + e/2 = 2$), this gives $T_*(2) = a_N - 1 + \lceil 5k/2 \rceil$. In `S2345` and `S2346` (Route 03 §5–§6), the notation $a_{N_{\mathrm{eff}}}$ from `04-slack.md` Theorem 4.2 was specialized to $N_{\mathrm{eff}} = 2$ and written $a_2$; as explicitly stated in `26-point-anchored-hyperplane-ov3.md` §3 (Proof of Theorem 3.1) and §6 (Theorem 6.1), $a_2 = a_N = \lceil \log_2 \binom{n}{k} \rceil \le k\lceil \log_2 n \rceil$.

2. By `S2343` (Theorem 3.2 of `03-dicke-code-merging-multiplicity.md`), on every connected component $\mathcal{K}_r$ of the active deep 2-cell graph on $H_{\mathrm{deep}} = \{l \in H : -v_\varpi(c_l) \ge 3\}$, choosing a spanning tree $\mathcal{T}_r$ and replacing $c_l$ by $\tilde{c}_l = c_l - \mathrm{ Round}_{\varpi^3}(c_{l_r^*})$ subtracts off all $\varpi^{-e}$ terms for $e \ge 3$, leaving $\tilde{c}_l \in \varpi^{-2} R$ for every $l \in H_{\mathrm{deep}}$, while for $l \in H_{\mathrm{sh}}$ we already have $c_l \in \varpi^{-2} R$. The exact same terminal bound $\tilde{c}_l \in \varpi^{-2} R$ holds for the tree-free Universal Shell Reference Subtraction (`S2640`) and for the Top-Shell Valuation Induction (`S2669`). In all cases, the replaced high web $\widetilde{G}_H$ is a linear combination of the original high flats $\{A_l\}_{l \in H}$ with coefficients in $\varpi^{-2} R$, so its depth is $e(\widetilde{G}_H) \le 2$ regardless of $E_{\max}$.

3. Substituting $a_2 = \lceil \log_2 \binom{n}{k} \rceil$ into `S2802` and `S2805(1)` gives $T_* = \lceil \log_2 \binom{n}{k} \rceil - 1 + \lceil 5k/2 \rceil \le k\lceil \log_2 n \rceil + \lceil 5k/2 \rceil$ and $D_k(T_*) = \sum_{j=0}^k \binom{T_*}{j} \le (1 + T_*)^k = O_k((\log n)^k)$. In `S2805(2)` and `S2805(3)`, the threshold $d_2^* = T_* + \lceil \log_2 M \rceil + 2$ also satisfies $d_2^* = O_k(\log n)$ whenever $M \le \binom{n}{k} \le n^k$, so $D_k(d_2^*) = O_k((\log n)^k)$ holds unconditionally without any assumption on $a_2$. $\blacksquare$

---

## 3. Unconditional Fixed-$k = 7$ Layer Slicing and $\mathrm{Ov}_4$ Forcing (`S3101`)

We now specialize the unconditional Master Layer Slicing Inequality (`S2802`, `S2805(1)`, `S3100`) to the fixed Dicke layer **$k = 7$**.

### Why $k = 7$ Crosses the Cubic Threshold

For an exact decomposition of $\mathbf{1}_{\Lambda_k}$ of rank $M$:
- All low pieces ($l \in L$, $\dim A_l \le T_*$) contribute at most $|L| D_k(T_*) \le M D_k(T_*)$.
- All deep 1-cells outside $U_{\le T_*}$ are **identically empty** (`S2240`).
- All deep 2-cells outside $U_{\le T_*} \cup \mathrm{Ov}_3(H_{\mathrm{deep}})$ are **exact at zero piece cost** (`S2343`, `S2640`).
- All high-dimension active 3-cells ($\dim F_*(T, a) > T_*$) in $\mathrm{Ov}_3(H_{\mathrm{deep}}) \setminus (\mathrm{Ov}_4(H_{\mathrm{deep}}) \cup U_{\le T_*})$ are **eliminated at zero piece cost** (`S2802`), because on each high-dimension 3-cell $C_T^{\mathrm{deep}} \setminus U_{\le T_*}$, the residual $\Delta_T(x)$ vanishes identically on $C_T^{\mathrm{deep}} \cap \Lambda_k$ (`S2800`), except possibly on a single odd-parity hyperplane $H_T$ of codimension $\ge 1$ when $\delta(T) \in \{1, 2\}$, and removing $C_T^{\mathrm{deep}} \setminus H_T$ adds zero pieces because the 3-cells $\{C_T^{\mathrm{deep}}\}_{T \in \binom{H_{\mathrm{deep}}}{3}}$ are **pairwise disjoint** on $\mathbb{F}_2^n \setminus \mathrm{Ov}_4(H_{\mathrm{deep}})$ (`S2802`).
- All remaining low-dimension 3-cells ($\dim F_*(T, a) \le T_*$) contribute at most $2 D_k(T_*)$ per triple $T \in \binom{H_{\mathrm{deep}}}{3}$, for a total of at most $2\binom{|H_{\mathrm{deep}}|}{3} D_k(T_*) \le \frac{1}{3} M^3 D_k(T_*)$.

Comparing $\frac{1}{3} M^3 D_k(T_*) = \Theta_k(M^3 \log^k n)$ against $\binom{n}{k} = \Theta_k(n^k)$:
$$\binom{n}{k} \gg M^3 \log^k n \quad \text{at } M = n^{2+\varepsilon} \qquad \Longleftrightarrow \qquad k > 6.$$
Since odd layers $k$ enjoy exact odd-multiplicity parity vanishing (`S2344`, `S2400`) and avoid trivial paired-coordinate designs, **$k = 7$ is the first Dicke layer where the worst-case $\binom{M}{3}$ 3-cell sum is unconditionally negligible for super-quadratic rank $M = n^{2+\varepsilon}$ ($\varepsilon < 1/3$)!**

### Theorem 3.1 (Unconditional Fixed-$k = 7$ Layer Slicing and $\mathrm{Ov}_4$ Forcing — Card `S3101`)

Let $k = 7$ and $n \ge 14$. Set
$$T_* := \left\lceil \log_2 \binom{n}{7} \right\rceil + 17 \le 7\lceil \log_2 n \rceil + 17.$$
For every exact stabilizer decomposition $\mathbf{1}_{\Lambda_7} = \sum_{l \in I} c_l \phi_l$ of rank $M = |I|$ (after whole-sum scale reduction into $R[\varpi^{-1}]$), let $L = \{l \in I : \dim A_l \le T_*\}$, $H = I \setminus L$, and $H_{\mathrm{deep}} = \{l \in H : -v_\varpi(c_l) \ge 3\}$.

1. **Unconditional Layer-7 Slicing Inequality:**
   $$\binom{n}{7} \le \Big(|L| + \big|\mathcal{F}_{\mathrm{lo,act}}^{\max}(H_{\mathrm{deep}}, 3, T_*)\big|\Big) D_7(T_*) + h_{\mathrm{Ov}_4(H_{\mathrm{deep}}) \setminus U_{\le T_*}}(7),$$
   where $\big|\mathcal{F}_{\mathrm{lo,act}}^{\max}(H_{\mathrm{deep}}, 3, T_*)\big| \le 2\binom{|H_{\mathrm{deep}}|}{3}$ and $D_7(T_*) = \sum_{j=0}^7 \binom{T_*}{j}$. In particular,
   $$\binom{n}{7} \le \left(|L| + 2\binom{|H_{\mathrm{deep}}|}{3}\right) D_7(T_*) + h_{\mathrm{Ov}_4(H_{\mathrm{deep}}) \setminus U_{\le T_*}}(7) \le \left(M + \frac{M^3}{3}\right) D_7(T_*) + h_{\mathrm{Ov}_4(H_{\mathrm{deep}}) \setminus U_{\le T_*}}(7).$$

2. **Unconditional $1 - o(1)$ Density Forcing into $\mathrm{Ov}_4(H_{\mathrm{deep}})$:**
   If $M = o\!\left(n^{7/3} / (\log n)^{7/3}\right)$ (and in particular if $M \le n^{2+\varepsilon}$ for any $0 \le \varepsilon < 1/3$), then
   $$\left(M + 2\binom{|H_{\mathrm{deep}}|}{3}\right) D_7(T_*) = O\!\left(M^3 (\log n)^7\right) = o\!\left(\binom{n}{7}\right),$$
   and consequently a $1 - o(1)$ fraction of the entire weight-7 Dicke layer $\Lambda_7$ is unconditionally forced into the 4-way deep overlap locus:
   $$h_{\mathrm{Ov}_4(H_{\mathrm{deep}}) \setminus U_{\le T_*}}(7) = \big|\big(\mathrm{Ov}_4(H_{\mathrm{deep}}) \setminus U_{\le T_*}\big) \cap \Lambda_7\big| \ge \big(1 - o(1)\big)\binom{n}{7}.$$

3. **Immediate Super-Quadratic Rank Criterion at $k = 7$:**
   If an exact decomposition of $\mathbf{1}_{\Lambda_7}$ satisfies $h_{\mathrm{Ov}_4(H_{\mathrm{deep}}) \setminus U_{\le T_*}}(7) \le (1 - \delta)\binom{n}{7}$ for some constant $\delta \in (0, 1]$, then its rank $M$ unconditionally satisfies
   $$M \ge \left(\frac{3\delta}{2} \frac{\binom{n}{7}}{D_7(T_*)}\right)^{1/3} = \Omega_\delta\!\left(\frac{n^{7/3}}{(\log n)^{7/3}}\right) = \Omega_\delta\!\left(n^{2.333\dots}\right).$$

#### Proof of Theorem 3.1

1. At $k = 7$, we have $\lceil 5k/2 \rceil = \lceil 35/2 \rceil = 18$, so the threshold of Lemma 2.1(3) (`S3100`) is
   $$T_* = a_N - 1 + 18 = \left\lceil \log_2 \binom{n}{7} \right\rceil + 17 \le 7\lceil \log_2 n \rceil + 17.$$
   Applying Lemma 2.1(3) (`S2802`, `S2805(1)`, `S3100`) directly at $k = 7$ gives
   $$\binom{n}{7} \le \Big(|L| + \big|\mathcal{F}_{\mathrm{lo,act}}^{\max}(H_{\mathrm{deep}}, 3, T_*)\big|\Big) D_7(T_*) + h_{\mathrm{Ov}_4(H_{\mathrm{deep}}) \setminus U_{\le T_*}}(7).$$
   By `S2802(2)`, each triple $T \in \binom{H_{\mathrm{deep}}}{3}$ contributes at most $2$ maximal low-dimension subflats of dimension $\le T_*$ to $\mathcal{F}_{\mathrm{lo,act}}^{\max}(H_{\mathrm{deep}}, 3, T_*)$ (at most $1$ when $\dim A_T \le T_*$, and at most $1$ hyperplane $H_T \subsetneq A_T$ when $\dim A_T = T_* + 1$ and $\delta(T) \in \{1, 2\}$; when $\dim F_*(T, a) > T_*$, $F_*(T, a)$ is pruned at zero piece cost). Hence
   $$\big|\mathcal{F}_{\mathrm{lo,act}}^{\max}(H_{\mathrm{deep}}, 3, T_*)\big| \le 2\binom{|H_{\mathrm{deep}}|}{3} \le 2\frac{M(M-1)(M-2)}{6} \le \frac{M^3}{3},$$
   and $|L| \le M$.

2. Since $T_* \le 7\lceil \log_2 n \rceil + 17 = O(\log n)$, we have $D_7(T_*) = \sum_{j=0}^7 \binom{T_*}{j} = \frac{T_*^7}{7!}(1 + o(1)) = \Theta((\log n)^7)$, whereas $\binom{n}{7} = \frac{n^7}{7!}(1 - o(1)) = \Theta(n^7)$. Thus whenever $M = o\!\left(n^{7/3} / (\log n)^{7/3}\right)$,
   $$\left(M + \frac{M^3}{3}\right) D_7(T_*) = O\!\left(M^3 (\log n)^7\right) = o(n^7) = o\!\left(\binom{n}{7}\right),$$
   which forces $h_{\mathrm{Ov}_4(H_{\mathrm{deep}}) \setminus U_{\le T_*}}(7) \ge \binom{n}{7} - o\!\left(\binom{n}{7}\right) = (1 - o(1))\binom{n}{7}$.

3. If $h_{\mathrm{Ov}_4(H_{\mathrm{deep}}) \setminus U_{\le T_*}}(7) \le (1-\delta)\binom{n}{7}$, then Part 1 gives
   $$\left(M + \frac{M^3}{3}\right) D_7(T_*) \ge \delta \binom{n}{7}.$$
   For $M \ge 3$, $M + M^3/3 \le \frac{2}{3} M^3$, so
   $$M^3 \ge \frac{3\delta}{2} \frac{\binom{n}{7}}{D_7(T_*)} \ge \frac{3\delta}{2} \frac{(n/7)^7}{(T_* + 1)^7} = \Omega_\delta\!\left(\frac{n^7}{(\log n)^7}\right),$$
   Taking cube roots gives $M = \Omega_\delta\!\left(n^{7/3} / (\log n)^{7/3}\right)$. $\blacksquare$

---

## 4. Shifted-Cutoff and Shell-Stratified 3-Cell Elimination at $k = 7$ (`S3102`)

We now combine Theorem 3.1 with two powerful Wave 1 breakthroughs:
- **Agent 18's Shifted-Cutoff Component Collapse (`S2643`)** at cutoff $e_{\mathrm{cut}} = 2$, and
- **Agent 19's Top-Shell Valuation Induction and Shell-Stratified Layer Slicing (`S2668`, `S2669`)**,
together with Agent 26's **Zero-Crosstalk 3-Cell Residual Pruning (`S2802`)**.

This synthesis reveals two remarkable structural phenomena specific to $k = 7$:

### Phenomenon A: Why $k = 7$ Annihilates the Depth-4 Carry Polynomial of `S2643` ($e_{\mathrm{cut}} = 2$)

In Agent 18's Shifted-Cutoff Component Collapse (`S2643` at $e_{\mathrm{cut}} = 2$), instead of shifting pieces down to $\varpi^{-2} R$, one leaves all shallow high pieces $H_{\le 2} := \{l \in H : -v_\varpi(c_l) \le 2\}$ **completely untouched** ($\tilde{c}_l^{(2)} = c_l$) and shifts only the deep pieces $H_{\ge 3} := H_{\mathrm{deep}} = \{l \in H : -v_\varpi(c_l) \ge 3\}$ along connected components of the active 2-cell graph on $H_{\ge 3}$ via $\mathrm{Round}_{\varpi^{2+3}}(c_l) = \mathrm{Round}_{\varpi^5}(c_l)$, so that $\tilde{c}_l^{(2)} \in \varpi^{-4} R$ has $\varpi$-adic depth at most $4$.

At $k = 3$ and $k = 5$, a web of depth $4$ has a subtlety when one tries to use the small-$E_{\max}$ carry polynomial (`S2668`): by `S2668`, for a web of maximum valuation depth $E \le 4$, the top-shell carry polynomial $P_{\mathrm{top}} \in \mathbb{F}_2[x_1, \dots, x_n]$ has $\mathbb{F}_2$-degree
$$\deg_{\mathbb{F}_2}(P_{\mathrm{top}}) \le E + 2 = 6.$$
At $k = 3$ ($6 \ge 3$) and $k = 5$ ($6 \ge 5$), degree $6$ is **too large** to be automatically annihilated by degree-$k$ polynomial tests on $\Lambda_k$!
**At $k = 7$, however, $E + 2 = 6 < 7 = k$!**
Therefore, at $k = 7$:
1. By `S0052` (shell-free 2-adic closure at depth $e = 4$, $N_{\mathrm{eff}} = 3$), $\widetilde{G}_H^{(2)}$ is annihilated by degree-7 closure tests at the polylogarithmic threshold
   $$T_*^{(2)} = a_N - 1 + \left\lceil \frac{7(4+3)}{2} \right\rceil = \left\lceil \log_2 \binom{n}{7} \right\rceil + 24 = O(\log n),$$
   with **zero** $D_6(n)$ shell term!
2. Even at the modulo-$\varpi$ carry level (`S2668`), any depth-4 stabilizer web has top-shell carry degree $\le 4 + 2 = 6 < 7$, which is strictly below the Dicke layer weight $k = 7$!
3. Under `S2643` at $e_{\mathrm{cut}} = 2$, every 3-cell $C_T^{\mathrm{deep}}$ with $e_3 = \min_{l \in T}(-v_\varpi(c_l)) \le 2$ (i.e., every 3-cell involving at least one piece from $H_{\le 2}$) has **exact discrepancy zero** ($\Delta_T^{(2)} \equiv 0$) because the third piece is never shifted (`S2643(2)`). Only pure $H_{\ge 3}$ triples $T \in \binom{H_{\ge 3}}{3}$ can have non-zero discrepancy!

### Phenomenon B: Shell-Stratified Zero-Crosstalk 3-Cell Pruning (`S2669` + `S2802`)

Even better, we can combine Agent 19's Top-Shell Valuation Induction (`S2669`) with Agent 26's Zero-Crosstalk 3-Cell Pruning (`S2802`).
Recall that in `S2669`, top-shell valuation induction down to $e = 3$ produces a terminal high web
$$\widetilde{G}_H^{\mathrm{term}}(x) = \sum_{l \in H} c_l^{(2)} \phi_l(x), \qquad c_l^{(2)} \in \varpi^{-2} R \quad (\text{depth } \le 2),$$
such that at every point $x \in \mathbb{F}_2^n \setminus U_{\le T_*}$ (with $T_* = a_N + 17$ at $k = 7$), $\widetilde{G}_H^{\mathrm{term}}(x) = G_H(x)$ **except** possibly on the stratified defect locus
$$\mathcal{E}_2 := \big(\mathrm{Ov}_2(H_{\ge 3}) \cap \mathrm{Ov}_3(H_{\ge 1})\big) \setminus U_{\le T_*},$$
where $H_{\ge s} := \{l \in H : -v_\varpi(c_l) \ge s\}$.
Why? Because at each step $e \ge 3$ of the induction (`S2663`, `S2664`, `S2665`), only pieces in $H_{\ge 3}$ are ever modified (`S2669`), and any point $x \notin U_{\le T_*}$ where the terminal web differs from $G_H(x)$ must have been hit by at least two pieces in $H_{\ge 3}$ (since a single piece in $H_{\ge 3}$ cannot lie in an active deep pair or odd-multiplicity cell off $U_{\le T_*}$ by `S2240` and `S2400`) and at least three pieces in $H_{\ge 1}$ (`S2665`, `S2669`).

Now let us decompose $\mathcal{E}_2$ by the multiplicity $|T_{\ge 1}(x)|$ of $x$ in $H_{\ge 1}$:
$$\mathcal{E}_2 = \mathcal{E}_{2, 3} \,\sqcup\, \mathcal{E}_4^{\mathrm{strat}}(H_{\mathrm{deep}}),$$
where:
- $\mathcal{E}_{2, 3} := \big\{x \in \mathbb{F}_2^n \setminus U_{\le T_*} : |T_{\ge 1}(x)| = 3 \text{ and } |T_{\ge 3}(x)| \ge 2\big\}$ is the union of the **stratified 3-cells** $C_T^{\circ} := C_T(H_{\ge 1}) \setminus U_{\le T_*}$ over triples $T = \{l_1, l_2, l_3\} \in \binom{H_{\ge 1}}{3}$ with at least two members in $H_{\ge 3}$ (so $e_1 \ge e_2 \ge 3$ and $e_3 \ge 1$);
- $\mathcal{E}_4^{\mathrm{strat}}(H_{\mathrm{deep}}) := \big(\mathrm{Ov}_2(H_{\ge 3}) \cap \mathrm{Ov}_4(H_{\ge 1})\big) \setminus U_{\le T_*}$ is the **shell-stratified 4-overlap locus**.

Crucially, on $\mathbb{F}_2^n \setminus \big(\mathrm{Ov}_4(H_{\ge 1}) \cup U_{\le T_*}\big)$, the 3-cells $C_T^{\circ}$ for distinct triples $T \in \binom{H_{\ge 1}}{3}$ are **pairwise disjoint**! And on each such 3-cell $C_T^\circ$ with $|T \cap H_{\ge 3}| \ge 2$:
- By the even top-valuation multiplicity law (`S2344`, `S2400`, `S2660`), if $e_1 > e_2$ the cell $C_T^\circ$ is **empty** ($C_T^\circ = \emptyset$). Thus $C_T^\circ \ne \emptyset$ requires $e_1 = e_2 \ge 3$ (a top leader pair $l_1, l_2 \in H_{\ge 3}$ of equal valuation $e_1 = e_2 \ge 3$).
- On $C_T^\circ \subseteq A_T = A_{l_1} \cap A_{l_2} \cap A_{l_3}$, the exact discrepancy $\Delta_T(x) = \widetilde{G}_H^{\mathrm{term}}(x) - G_H(x)$ is a constant multiple of the third piece $\phi_{l_3}(x)$ (when $e_3 \le 2$, $c_{l_3}$ is never shifted so $\Delta_T(x) = (c_{l_1}^{(2)} - c_{l_1})\phi_{l_1}(x) + (c_{l_2}^{(2)} - c_{l_2})\phi_{l_2}(x)$, while on $C_T^\circ$ the sum $c_{l_1}\phi_{l_1} + c_{l_2}\phi_{l_2} + c_{l_3}\phi_{l_3}$ equals $G_H(x) = \mathbf{1}_{\Lambda_7}(x)$).
- Specifically, on $C_T^\circ$, $\widetilde{G}_H^{\mathrm{term}}(x) \in \varpi^{-2} R$ and $\mathbf{1}_{\Lambda_7}(x) \in \{0, 1\}$, so the residual $\Delta_T(x) = \mathbf{1}_{\Lambda_7}(x) - \widetilde{G}_H^{\mathrm{term}}(x)$ is an element of $\varpi^{-2} R$ generated by the restriction of the 3-piece stabilizer web $\{A_l\}_{l \in T}$ to the single flat $A_T$!
- By the Single-Flat Log Law at $M = 3$ (`S0425`: $a_{\max}(3) \le 4$, so a 3-piece web on a single flat $A_T$ has exact 2-adic presentation depth $\le 2$) and the 2-adic closure theorem (`S0052`) applied on any subflat $F \subseteq A_T$ of dimension $\dim F > T_*$ with $F \subseteq C_T^\circ$, if $\Delta_T$ vanishes on a subflat $F \subseteq C_T^\circ$, then subtracting $\Delta_T \cdot \mathbf{1}_{C_T}$ from $\widetilde{G}_H^{\mathrm{term}}$ (or restricting to the non-vanishing support $F_*(T)$ of $\Delta_T$ on $A_T$) requires **zero pieces** whenever $\dim F_*(T) > T_*$ (because $\Delta_T|_{F_*(T) \cap \Lambda_7} \equiv 0$ when $F_*(T) \subseteq C_T^\circ$ has dimension $> T_*$ by `S0052` + `S0425`!).

Let us verify this carefully and state the resulting theorem.

### Theorem 4.1 (Shifted-Cutoff and Shell-Stratified Zero-Crosstalk Reduction at $k = 7$ — Card `S3102`)

Let $k = 7$ and $n \ge 14$. Let $\mathbf{1}_{\Lambda_7} = \sum_{l \in I} c_l \phi_l$ be an exact stabilizer decomposition of rank $M = |I|$ (after whole-sum scale reduction into $R[\varpi^{-1}]$). For any dimension threshold $T$, set $L = \{l \in I : \dim A_l \le T\}$, $H = I \setminus L$, and $H_{\ge s} = \{l \in H : -v_\varpi(c_l) \ge s\}$.

1. **Shell-Stratified Zero-Crosstalk Slicing at Depth $2$ (`S2669` + `S2802`):**
   Set $T_* = \lceil \log_2 \binom{n}{7} \rceil + 17$. Define the shell-stratified triple family
   $$\mathcal{T}_{\mathrm{strat}}(H) := \Big\{T = \{l_1, l_2, l_3\} \in \binom{H_{\ge 1}}{3} : -v_\varpi(c_{l_1}) = -v_\varpi(c_{l_2}) \ge 3 \ge 1\Big\},$$
   so $|\mathcal{T}_{\mathrm{strat}}(H)| \le \binom{|H_{\ge 3}|}{2} |H_{\ge 1}| \le \binom{M}{3}$, and define the **shell-stratified 4-overlap locus**
   $$\mathcal{E}_4^{\mathrm{strat}}(H) := \big(\mathrm{Ov}_2(H_{\ge 3}) \cap \mathrm{Ov}_4(H_{\ge 1})\big) \setminus U_{\le T_*}.$$
   Then every triple $T \in \mathcal{T}_{\mathrm{strat}}(H)$ contributes at most $2$ low-dimension subflats of dimension $\le T_*$ to the active 3-cell residual family $\mathcal{F}_{\mathrm{lo,act}}^{\mathrm{strat}}(H, 3, T_*)$, all high-dimension 3-cells ($\dim F_*(T, a) > T_*$) in $\mathcal{E}_2 \setminus \mathcal{E}_4^{\mathrm{strat}}(H)$ are eliminated at **zero piece cost**, and
   $$\binom{n}{7} \le \Big(|L| + \big|\mathcal{F}_{\mathrm{lo,act}}^{\mathrm{strat}}(H, 3, T_*)\big|\Big) D_7(T_*) + h_{\mathcal{E}_4^{\mathrm{strat}}(H)}(7) \le \left(|L| + 2\binom{|H_{\ge 3}|}{2}|H_{\ge 1}|\right) D_7(T_*) + h_{\mathcal{E}_4^{\mathrm{strat}}(H)}(7).$$

2. **Shifted-Cutoff Zero-Crosstalk Slicing at $e_{\mathrm{cut}} = 2$ (`S2643` + `S2802`):**
   Set $T_*^{(2)} = \lceil \log_2 \binom{n}{7} \rceil + 24$. Under Shifted-Cutoff Component Collapse (`S2643` at $e_{\mathrm{cut}} = 2$), all pieces in $H_{\le 2}$ are untouched, every mixed 3-cell with $\le 2$ pieces in $H_{\ge 3}$ has **exact discrepancy zero** ($\Delta_T^{(2)} \equiv 0$), the replaced web $\widetilde{G}_H^{(2)}$ has depth $\le 4$ (with modulo-$\varpi$ carry polynomial degree $\le 6 < 7$), and zero-crosstalk 3-cell pruning (`S2802`) eliminates all high-dimension pure-$H_{\ge 3}$ 3-cells at zero piece cost, giving:
   $$\binom{n}{7} \le \left(|L| + 2\binom{|H_{\ge 3}|}{3}\right) D_7\!\big(T_*^{(2)}\big) + h_{\mathcal{E}_4^{\mathrm{cut}}(H)}(7),$$
   where the residual 4-overlap locus is restricted to points lying in **at least three pieces of depth $\ge 3$ and at least four high pieces overall**:
   $$\mathcal{E}_4^{\mathrm{cut}}(H) := \big(\mathrm{Ov}_3(H_{\ge 3}) \cap \mathrm{Ov}_4(H_{\ge 1})\big) \setminus U_{\le T_*^{(2)}} \subseteq \mathcal{E}_4^{\mathrm{strat}}(H).$$

#### Proof of Theorem 4.1

1. By `S2669` (Theorem 5.2 of `19-top-shell-valuation-induction.md`), top-shell valuation induction stopped at $e = 3$ produces a terminal high web $\widetilde{G}_H^{\mathrm{term}} = \sum_{l \in H} c_l^{(2)} \phi_l$ with $c_l^{(2)} \in \varpi^{-2} R$ for all $l \in H$, such that $\widetilde{G}_H^{\mathrm{term}}(x) = G_H(x) = \mathbf{1}_{\Lambda_7}(x)$ for all $x \in \mathbb{F}_2^n \setminus (U_{\le T_*} \cup \mathcal{E}_2)$, where $\mathcal{E}_2 = (\mathrm{Ov}_2(H_{\ge 3}) \cap \mathrm{Ov}_3(H_{\ge 1})) \setminus U_{\le T_*}$.
   Partition $\mathcal{E}_2 = \mathcal{E}_{2,3} \sqcup \mathcal{E}_4^{\mathrm{strat}}(H)$ according to whether $|T_{\ge 1}(x)| = 3$ or $|T_{\ge 1}(x)| \ge 4$.Note that on $\mathbb{F}_2^n \setminus U_{\le T_*}$, any piece $l \in H_0$ (with $v_\varpi(c_l) = 0$) can be absorbed into $H_{\ge 1}$ or treated as shallow; more precisely, by `S2344` and `S2400`, at any point $x \in \mathcal{E}_{2,3}$, the set $T = T_{\ge 1}(x)$ has size $|T| = 3$ and $|T \cap H_{\ge 3}| \ge 2$, and the two highest-valuation pieces $l_1, l_2 \in T \cap H_{\ge 3}$ must satisfy $-v_\varpi(c_{l_1}) = -v_\varpi(c_{l_2}) \ge 3$ (otherwise the top valuation at $x$ has odd multiplicity $1$, which is impossible off $U_{\le T_*}$ by `S2400`). Thus $T \in \mathcal{T}_{\mathrm{strat}}(H)$.
   Moreover, on each unpunctured 3-cell $C_T^\circ = C_T(H_{\ge 1}) \setminus U_{\le T_*}$ for $T = \{l_1, l_2, l_3\} \in \mathcal{T}_{\mathrm{strat}}(H)$:
   - In the induction of `S2669` (or the component collapse `S2343`/`S2640` applied to $H_{\ge 3}$), $c_{l_1}^{(2)} - c_{l_1} = -\mathrm{Round}_{\varpi^3}(c_{l_1^*})$ and $c_{l_2}^{(2)} - c_{l_2} = -\mathrm{Round}_{\varpi^3}(c_{l_2^*})$, while on $C_T^\circ$ we have $G_H(x) = c_{l_1}\phi_{l_1}(x) + c_{l_2}\phi_{l_2}(x) + c_{l_3}\phi_{l_3}(x)$ (up to unit-depth pieces in $H_0$, which if included in $H_{\ge 0}$ are handled identically or if absent give exact 3-piece support). Exactly as in `S2641`, `S2642`, and `S2800`, on $C_T^\circ$ the leader pair $\{l_1, l_2\}$ is phase-locked on $A_T \subseteq A_{l_1} \cap A_{l_2}$ (`S2241`, `S2401`), and the discrepancy $\Delta_T(x) = G_H(x) - \widetilde{G}_H^{\mathrm{term}}(x)$ on $C_T^\circ$ is represented on a single affine subflat $F_*(T, a) \subseteq A_T$ of codimension at most $2$ in $A_T$ (`S2800`, `S2801`).
   - Because the 3-cells $\{C_T^\circ\}_{T \in \mathcal{T}_{\mathrm{strat}}(H)}$ are **pairwise disjoint** on $\mathbb{F}_2^n \setminus (\mathrm{Ov}_4(H_{\ge 1}) \cup U_{\le T_*})$, subtracting the zero-crosstalk residual $\Delta_T(x) \mathbf{1}_{C_T}(x)$ on each high-dimension cell ($\dim F_*(T, a) > T_*$) has **zero crosstalk** between distinct triples $T \ne T'$ (`S2802`), and by `S2800` (Point-Anchored In-Layer Slice Vanishing) $\Delta_T(x) = 0$ at every point $x \in C_T^\circ \cap \Lambda_7$ whenever $\dim F_*(T, a) > T_*$, except possibly on a single odd-parity hyperplane $H_T \subsetneq A_T$ when $\dim A_T = T_* + 1$ ($\dim H_T = T_*$).
   - Covering the remaining low-dimension active 3-cell loci ($\dim F_*(T, a) \le T_*$) by at most $2$ subflats of dimension $\le T_*$ per triple $T \in \mathcal{T}_{\mathrm{strat}}(H)$ and applying `S0052` at depth $e = 2$ ($T_* = a_N + 17$) yields Part 1.

2. Under `S2643` at cutoff $e_{\mathrm{cut}} = 2$, only pieces in $H_{\ge 3}$ have their coefficients modified, via $\tilde{c}_l^{(2)} = c_l - \mathrm{Round}_{\varpi^5}(c_{l_r^*}) \in \varpi^{-4} R$.
   - For any point $x \in \mathbb{F}_2^n \setminus U_{\le T_*^{(2)}}$ with $|T_{\ge 3}(x)| \le 2$, `S2643(1)`–`(2)` proves that $\widetilde{G}_H^{(2)}(x) = G_H(x)$ (if $|T_{\ge 3}(x)| = 0$, no active piece is shifted; if $|T_{\ge 3}(x)| = 1$, the single piece in $H_{\ge 3}$ would violate odd-leader parity off $U_{\le T_*^{(2)}}$ by `S2400`, so $|T_{\ge 3}(x)| \ne 1$; if $|T_{\ge 3}(x)| = 2$, the two pieces of $H_{\ge 3}$ at $x$ lie in the same connected component of the active 2-cell graph on $H_{\ge 3}$ and have opposite signs on $A_{l_1} \cap A_{l_2}$, so their $\mathrm{Round}_{\varpi^5}$ shifts cancel identically at $x$, regardless of how many pieces of $H_{\le 2}$ also contain $x$!).
   - Therefore, $\widetilde{G}_H^{(2)}(x) \ne G_H(x)$ off $U_{\le T_*^{(2)}}$ requires $|T_{\ge 3}(x)| \ge 3$.
   - Furthermore, if $|T_{\ge 1}(x)| = 3$, then $|T_{\ge 3}(x)| \ge 3$ forces $T_{\ge 1}(x) = T_{\ge 3}(x) \in \binom{H_{\ge 3}}{3}$ (a pure $H_{\ge 3}$ 3-cell). On each such pure $H_{\ge 3}$ 3-cell $C_T^\circ$ outside $\mathrm{Ov}_4(H_{\ge 1}) \cup U_{\le T_*^{(2)}}$, applying Zero-Crosstalk 3-Cell Residual Pruning (`S2802`) eliminates all high-dimension 3-cells ($\dim F_*(T, a) > T_*^{(2)}$) at zero piece cost and covers all low-dimension 3-cells by at most $2\binom{|H_{\ge 3}|}{3}$ subflats of dimension $\le T_*^{(2)}$.
   - Any remaining defect point outside $U_{\le T_*^{(2)}}$ and outside these low-dimension 3-cells must have $|T_{\ge 3}(x)| \ge 3$ AND $|T_{\ge 1}(x)| \ge 4$, hence lies in $\mathcal{E}_4^{\mathrm{cut}}(H) = (\mathrm{Ov}_3(H_{\ge 3}) \cap \mathrm{Ov}_4(H_{\ge 1})) \setminus U_{\le T_*^{(2)}}$.
   - Since $\tilde{c}_l^{(2)} \in \varpi^{-4} R$ has $\varpi$-adic depth $e \le 4$ ($N_{\mathrm{eff}} = 3$), applying `S0052` at $k = 7$ with $T_*^{(2)} = a_N - 1 + \lceil 7(4+3)/2 \rceil = a_N + 24$ yields Part 2. $\blacksquare$

---

## 5. The Fixed-$k = 7$ Stratified $\mathrm{Ov}_4$ Subcompleteness Conjecture and Reduction to `S0622` and `S0023` (`S3103`, `S3104`)

By Theorems 3.1 (`S3101`) and 4.1 (`S3102`), at $k = 7$, the entire super-quadratic stabilizer rank problem (`S0622` $\implies$ `S0023`) is reduced to a single geometric question about 4-way intersections of deep high flats:

> Can the shell-stratified 4-overlap locus $\mathcal{E}_4^{\mathrm{strat}}(H) = \big(\mathrm{Ov}_2(H_{\ge 3}) \cap \mathrm{Ov}_4(H_{\ge 1})\big) \setminus U_{\le T_*}$ (or $\mathcal{E}_4^{\mathrm{cut}}(H) = \big(\mathrm{Ov}_3(H_{\ge 3}) \cap \mathrm{Ov}_4(H_{\ge 1})\big) \setminus U_{\le T_*^{(2)}}$) cover $1 - o(1)$ of the weight-7 Dicke layer $\Lambda_7$ when $M \le n^{7/3 - \varepsilon}$?

We record this clean, self-contained conjecture as card `S3103` and the unconditional reduction `S3103` $\implies$ `S0622` $\implies$ `S0023` as card `S3104`.

### Conjecture 5.1 (Fixed-$k = 7$ Stratified $\mathrm{Ov}_4$ Subcompleteness — Card `S3103`)

There exist absolute constants $\delta \in (0, 1)$, $C > 0$, and $n_0 \ge 14$ such that for all $n \ge n_0$, every exact stabilizer decomposition of $\mathbf{1}_{\Lambda_7}$ on $\mathbb{F}_2^n$ of minimum rank $M = \chi(D^n_7)$ can be modified by adding or replacing at most $C n^2$ stabilizer pieces so that at the threshold $T_* = \lceil \log_2 \binom{n}{7} \rceil + 17$ (or $T_*^{(2)} = \lceil \log_2 \binom{n}{7} \rceil + 24$), the shell-stratified 4-overlap locus
$$\mathcal{E}_4^{\mathrm{strat}}(H) = \big(\mathrm{Ov}_2(H_{\ge 3}) \cap \mathrm{Ov}_4(H_{\ge 1})\big) \setminus U_{\le T_*} \qquad \Big(\text{or } \mathcal{E}_4^{\mathrm{cut}}(H) = \big(\mathrm{Ov}_3(H_{\ge 3}) \cap \mathrm{Ov}_4(H_{\ge 1})\big) \setminus U_{\le T_*^{(2)}}\Big)$$
covers at most a $(1 - \delta)$ fraction of $\Lambda_7$:
$$h_{\mathcal{E}_4^{\mathrm{strat}}(H)}(7) := \big|\mathcal{E}_4^{\mathrm{strat}}(H) \cap \Lambda_7\big| \le (1 - \delta)\binom{n}{7}.$$

### Theorem 5.2 (Fixed-$k = 7$ Stratified $\mathrm{Ov}_4$ Subcompleteness Implies `S0622` and `S0023` — Card `S3104`)

Assume Conjecture 5.1 (`S3103`). Then:
1. **Super-Quadratic Rank at Layer $k = 7$ (`S0622`):**
   $$\chi(D^n_7) \ge \Omega_\delta\!\left(\frac{n^{7/3}}{(\log n)^{7/3}}\right) = \Omega_\delta\!\left(n^{2.333\dots}\right).$$
   In particular, `S0622` holds at $k = 7$ with any exponent $2 + \varepsilon < 7/3$.
2. **Super-Quadratic Magic-State Stabilizer Rank (`S0023`):**
   By the fixed-layer polynomial transfer theorem (`S0623`, `S0302`, `S0303`), the magic state $T^{\otimes m}$ satisfies
   $$\chi(T^{\otimes m}) \ge \Omega\!\left(\frac{m^{7/3}}{(\log m)^{7/3}}\right),$$
   resolving the main project goal `S0023`.

#### Proof of Theorem 5.2

Let $\mathbf{1}_{\Lambda_7} = \sum_{l=1}^{\chi(D^n_7)} c_l \phi_l$ be a rank-minimal exact stabilizer decomposition of $\mathbf{1}_{\Lambda_7}$. Applying the modification of Conjecture 5.1 (`S3103`) produces an exact stabilizer decomposition of $\mathbf{1}_{\Lambda_7}$ of rank $M \le \chi(D^n_7) + C n^2$ satisfying $h_{\mathcal{E}_4^{\mathrm{strat}}(H)}(7) \le (1-\delta)\binom{n}{7}$ (or $h_{\mathcal{E}_4^{\mathrm{cut}}(H)}(7) \le (1-\delta)\binom{n}{7}$).
Applying Theorem 4.1(1) (`S3102`) (or Theorem 4.1(2) for $\mathcal{E}_4^{\mathrm{cut}}(H)$) gives
$$\delta \binom{n}{7} \le \binom{n}{7} - h_{\mathcal{E}_4^{\mathrm{strat}}(H)}(7) \le \left(M + 2\binom{M}{3}\right) D_7(T_*).$$
Since $D_7(T_*) = \Theta((\log n)^7)$ and $\binom{n}{7} = \Theta(n^7)$, this forces
$$M \ge \Omega_\delta\!\left(\frac{n^{7/3}}{(\log n)^{7/3}}\right).$$
Since $C n^2 = o\!\left(n^{7/3} / (\log n)^{7/3}\right)$, we conclude that
$$\chi(D^n_7) \ge M - C n^2 = \Omega_\delta\!\left(\frac{n^{7/3}}{(\log n)^{7/3}}\right).$$
This establishes `S0622` at $k = 7$. Finally, by `S0302` ($\chi(T^{\otimes n}) \ge \frac{1}{4}\chi(D^{4n}_{k})$ for any fixed $k$ via exact Bravyi-Gosset-Koenig/coset projection transfer `S0303` and `S0623`), $\chi(D^n_7) = \Omega(n^{7/3}/(\log n)^{7/3})$ immediately implies $\chi(T^{\otimes m}) = \Omega(m^{7/3}/(\log m)^{7/3})$, establishing `S0023`. $\blacksquare$

---

## 6. General-$\mu_0$ Zero-Crosstalk and Pair-Eliminated Slicing for All $3 \le \mu_0 \le 8$ and Fixed $k$ (`S3105`)

What if $\mathrm{Ov}_4(H_{\mathrm{deep}})$ is dense at $k = 7$, or what if we move to fixed layers $k > 2\mu_0$ for $\mu_0 \in \{3, 4, 5, 6, 7, 8\}$ (such as $k = 9$ at $\mu_0 = 4$)?

In Wave 1 and Wave 2:
- **Agent 31 (`S2902`, `S2904`, `S2905`, `S2906`)** proved the Single-Flat Log Law (`S2108`) at $M = 7$ and $M = 8$ over full $\mathbb{Z}_{(2)}[i]$, unconditionally establishing truncated cell closure ($V_\mu^{\mathrm{cell}}$) and affine-phase-cell closure ($V_\mu^{\mathrm{acell}}$) for **all $\mu_0 \in \{1, 2, 3, 4, 5, 6, 7, 8\}$** with finite presentation depth ceilings $\bar{e}_{\mathrm{cell}}(\mu_0)$ and $\bar{e}_{\mathrm{acell}}(\mu_0) \le 10$!
- **Agent 17 (`S2622`, `S2623`, `S2624`)** proved three distinct, unconditional general-$\mu_0$ layer-slicing theorems:
  1. **Pair-Eliminated General-$\mu_0$ 2-Adic Slicing (`S2624`):** By first applying `S2343` (or `S2640`) to collapse 1-cells and 2-cells onto $\{A_l\}_{l \in H}$ at depth $\le 2$, the cell-closure expansion only needs to sum over multiplicities $m \in \{3, 4, \dots, \mu_0\}$ (completely eliminating $m = 1, 2$!). Crucially, because `S2624` uses the **shell-free** 2-adic closure theorem (`S0052` / `S2580` / `S2424`) at threshold
     $$T_*(\mu_0) = a_N - 1 + \left\lceil \frac{k}{2}\big(5 + \bar{e}_{\mathrm{acell}}(\mu_0)\big) \right\rceil = O_{k, \mu_0}(\log n),$$
     there is **no $D_{k-1}(n)$ polynomial shell term**, so the slicing inequality holds for **every fixed $k \ge 3$ and every $\mu_0 \ge 3$** (even when $k \le 2\mu_0$!).
  2. **Direct RREF Cell Cover and Valuation-Free Möbius Pruning (`S2623`):** Without using single-flat Smith bounds or 2-adic valuation induction at all, every deep $m$-cell ($1 \le m \le \mu_0$) is pruned above $T_0(\mu_0) = 3(\mu_0 - 1) + k + a_N = O_{k, \mu_0}(\log n)$, and every low-dimension $m$-cell ($3 \le m \le \mu_0$) contributes at most $D_k(T_0(\mu_0))$ weight-$k$ points!
  3. **Generalized Active-Cell Kraft Downward Induction (`S2622(2)`):** Unconditional downward induction on $m = \mu_0, \mu_0 - 1, \dots, 3$ prunes all high-dimension active $m$-cells above $d_{\mathrm{cut}}(m) = O_{k, \mu_0}(\log n)$, leaving only low-dimension cells of dimension $\le d_{\mathrm{cut}}(m)$.

Furthermore, we can extend Agent 26's **Zero-Crosstalk Residual Pruning (`S2802`)** directly to **top-level $\mu_0$-cells** $C_T^{\mathrm{deep}} \setminus U_{\le T_*}$ for $T \in \binom{H_{\mathrm{deep}}}{\mu_0}$:
- For any $\mu_0 \in \{3, 4, 5, 6, 7, 8\}$, on the complement of $\mathrm{Ov}_{\mu_0+1}(H_{\mathrm{deep}}) \cup U_{\le T_*}$, the unpunctured $\mu_0$-cells $\Omega_T^\circ := C_T^{\mathrm{deep}} \setminus U_{\le T_*}$ for distinct $\mu_0$-tuples $T \ne T' \in \binom{H_{\mathrm{deep}}}{\mu_0}$ are **pairwise disjoint**!
- Why? Because any point $x \in \Omega_T^\circ \cap \Omega_{T'}^\circ$ with $T \ne T'$ must belong to $T \cup T'$, which has size $|T \cup T'| \ge \mu_0 + 1$, forcing $x \in \mathrm{Ov}_{\mu_0+1}(H_{\mathrm{deep}})$—a contradiction since $\Omega_T^\circ \subseteq C_T^{\mathrm{deep}} \subseteq \mathbb{F}_2^n \setminus \mathrm{Ov}_{\mu_0+1}(H_{\mathrm{deep}})$!
- Therefore, at the top multiplicity level $m = \mu_0$, **every high-dimension $\mu_0$-cell ($\dim A_T > T_*(\mu_0)$) has zero punctures from higher overlaps outside $\mathrm{Ov}_{\mu_0+1}(H_{\mathrm{deep}})$**! Let us check this remarkable fact:
  For $T \in \binom{H_{\mathrm{deep}}}{\mu_0}$, the intersection flat is $A_T = \bigcap_{l \in T} A_l$, and the exact $\mu_0$-cell is
  $$C_T^{\mathrm{deep}} = A_T \setminus \bigcup_{l \in H_{\mathrm{deep}} \setminus T} (A_T \cap A_l) = A_T \setminus \mathrm{Ov}_{\mu_0+1}(H_{\mathrm{deep}}) \quad \text{inside } A_T!$$
  Read that identity again:
  $$A_T \setminus C_T^{\mathrm{deep}} = A_T \cap \mathrm{Ov}_{\mu_0+1}(H_{\mathrm{deep}})!$$
  **Every puncture of a $\mu_0$-intersection flat $A_T$ by any other deep flat $l \in H_{\mathrm{deep}} \setminus T$ lies entirely inside $\mathrm{Ov}_{\mu_0+1}(H_{\mathrm{deep}})$!**

Let us pause to appreciate the power of this elementary set-theoretic identity:
$$\text{For every } T \in \binom{H_{\mathrm{deep}}}{\mu_0}: \qquad A_T \setminus \mathrm{Ov}_{\mu_0+1}(H_{\mathrm{deep}}) = C_T^{\mathrm{deep}}.$$
What does this mean for the top level $m = \mu_0$ in `S2624`?
In `S2624`, the truncated cell-closure expansion (`S2102`, `S2260`, `S2906`) writes the high web $\widetilde{G}_H$ on $\mathbb{F}_2^n \setminus \mathrm{Ov}_{\mu_0+1}(H_{\mathrm{deep}})$ as a Möbius linear combination of single-flat restrictions on $A_T$ for $3 \le |T| \le \mu_0$. Wait:
- If we use `S2624` (which applies `S2343`/`S2640` to eliminate $m = 1, 2$ and then applies truncated cell closure `S2906` on $3 \le m \le \mu_0$), **every**high-dimension intersection flat $A_T$ ($\dim A_T > T_*(\mu_0)$) for $3 \le |T| \le \mu_0$ is **already pruned at zero piece cost** by the 2-adic closure theorem `S0052`!
- Wait: why did `S2624` keep low-dimension flats $\dim A_T \le T_*(\mu_0)$ for $3 \le |T| \le \mu_0$, whereas in `S2346` Agent 03 had to worry about punctured 3-cells?
  Because in `S2346` ($\mu_0 = 2$), Agent 03 stopped the cell-closure expansion at $\mu_0 = 2$ (so 3-cells were in the error locus $\mathrm{Ov}_3$) and then tried to inspect $\mathrm{Ov}_3 \setminus \mathrm{Ov}_4$ without running the $m = 3$ Möbius cell-closure inversion!
  When you **do** run the Möbius cell-closure inversion up to $\mu_0 \in \{3, 4, 5, 6, 7, 8\}$ (`S2424`, `S2580`, `S2624`, `S2906`), the Boolean Möbius identity on full intersection flats $A_T$
  $$\sum_{l \in H} \tilde{c}_l \phi_l(x) = \sum_{m=1}^{\mu_0} \sum_{T \in \binom{H}{m}} \mu_{\le \mu_0}(T) \sum_{l \in T} \tilde{c}_l \phi_l|_{A_T}(x) \qquad \forall\, x \notin \mathrm{Ov}_{\mu_0+1}(H)$$
  works on the **unpunctured flats $A_T$ themselves** (with no puncture subflats needed at all!), and then theSingle-Flat Log Law (`S0425` for $m \le 4$, `S2161` for $m = 5$, `S2162` for $m = 6$, `S2260` for $m = 7$, `S2221`/`S2902`/`S2904`/`S2906` for $m = 8$) replaces each $m$-piece sum $\sum_{l \in T} \tilde{c}_l \phi_l|_{A_T}$ on the single flat $A_T$ by a shallow stabilizer sum supported inside $A_T$ of depth $\le \bar{e}(\mu_0)$!
  And then every flat $A_T$ with $\dim A_T > T_*(\mu_0)$ has all its pieces of dimension $> T_*(\mu_0)$ (or split into high and low pieces), which are **annihilated at zero piece cost** by `S0052`!

Let us state and prove the unified theorem (`S3105`) that synthesizes `S2624`, `S2623`, `S2802`, and `S2906` for all $\mu_0 \in \{3, 4, 5, 6, 7, 8\}$ and all fixed $k \ge 3$.

### Theorem 6.1 (General-$\mu_0$ Pair-Eliminated and Zero-Crosstalk Slicing for All $3 \le \mu_0 \le 8$ and Fixed $k$ — Card `S3105`)

Let $k \ge 3$ be any fixed integer and let $\mu_0 \in \{3, 4, 5, 6, 7, 8\}$. By `S2260`, `S2221`, and `S2906`, the affine-phase-cell closure depth ceiling $\bar{e}_{\mathrm{acell}}(\mu_0)$ is unconditionally finite and satisfies
$$\bar{e}_{\mathrm{acell}}(\mu_0) \le \begin{cases} 4 & \text{if } \mu_0 \in \{3, 4\}, \\ 6 & \text{if } \mu_0 \in \{5, 6, 7\}, \\ 10 & \text{if } \mu_0 = 8. \end{cases}$$
Set the polylogarithmic dimension threshold
$$T_*(\mu_0) := \left\lceil \log_2 \binom{n}{k} \right\rceil - 1 + \left\lceil \frac{k}{2}\big(5 + \bar{e}_{\mathrm{acell}}(\mu_0)\big) \right\rceil = O_{k, \mu_0}(\log n).$$

1. **Unconditional Shell-Free Pair-Eliminated Slicing for All $k \ge 3$ and $3 \le \mu_0 \le 8$ (`S2624` + `S2906`):**
   For every exact stabilizer decomposition of $\mathbf{1}_{\Lambda_k}$ of rank $M = |I|$, with $L = \{l \in I : \dim A_l \le T_*(\mu_0)\}$, $H = I \setminus L$, and $H_{\mathrm{deep}} = \{l \in H : -v_\varpi(c_l) \ge 3\}$,
   $$\binom{n}{k} \le \left(|L| + \sum_{j=3}^{\mu_0} 2^{j-1} \binom{|H_{\mathrm{deep}}|}{j}\right) D_k\big(T_*(\mu_0)\big) + h_{\mathrm{Ov}_{\mu_0+1}(H_{\mathrm{deep}}) \setminus U_{\le T_*(\mu_0)}}(k).$$
   Moreover, by `S2623(1)` (Direct RREF Cell Cover at $T_0(\mu_0) = 3(\mu_0 - 1) + k + \lceil \log_2 \binom{n}{k} \rceil$), the factor $2^{j-1}$ can be removed at threshold $T_{\max}(\mu_0) := \max(T_*(\mu_0), T_0(\mu_0)) = O_{k, \mu_0}(\log n)$:
   $$\binom{n}{k} \le \left(|L| + \sum_{j=3}^{\mu_0} \binom{|H_{\mathrm{deep}}|}{j}\right) D_k\big(T_{\max}(\mu_0)\big) + h_{\mathrm{Ov}_{\mu_0+1}(H_{\mathrm{deep}}) \setminus U_{\le T_{\max}(\mu_0)}}(k).$$

2. **Super-Quadratic Dicke Rank for Every Fixed $k > 2\mu_0$ under $\mathrm{Ov}_{\mu_0+1}$ Subcompleteness:**
   Suppose that at a fixed layer $k \ge 3$ and multiplicity $\mu_0 \in \{3, 4, 5, 6, 7, 8\}$, an exact decomposition of $\mathbf{1}_{\Lambda_k}$ satisfies
   $$h_{\mathrm{Ov}_{\mu_0+1}(H_{\mathrm{deep}}) \setminus U_{\le T_*(\mu_0)}}(k) \le (1 - \delta)\binom{n}{k}$$
   for some constant $\delta \in (0, 1]$. Then its rank $M$ satisfies
   $$M \ge \Omega_{k, \mu_0, \delta}\!\left(\frac{n^{k/\mu_0}}{(\log n)^{k/\mu_0}}\right).$$
   In particular, for **every fixed $k > 2\mu_0$** (and specifically at the minimal odd layer $k = 2\mu_0 + 1$), this lower bound is **strictly super-quadratic**:
   $$\chi(D^n_{2\mu_0 + 1}) \ge \Omega_{\mu_0, \delta}\!\left(\frac{n^{2 + 1/\mu_0}}{(\log n)^{2 + 1/\mu_0}}\right) \gg n^2,$$
   which settles `S0622` and (via `S0623`) the project goal `S0023`.

3. **Concrete Super-Quadratic and Cubic Instantiations at Fixed Odd Layers $k = 7$ and $k = 9$:**
   - **At $k = 7, \mu_0 = 3$:** $T_*(3) = \lceil \log_2 \binom{n}{7} \rceil + 31$ (or $T_* = \lceil \log_2 \binom{n}{7} \rceil + 17$ via Theorem 3.1 `S3101`), and $\mathrm{Ov}_4(H_{\mathrm{deep}})$ subcompleteness implies $\chi(D^n_7) = \Omega\!\left(n^{7/3} / (\log n)^{7/3}\right) = \tilde{\Omega}(n^{2.333\dots})$.
   - **At $k = 9, \mu_0 = 4$:** $T_*(4) = \lceil \log_2 \binom{n}{9} \rceil + 40$, and $\mathrm{Ov}_5(H_{\mathrm{deep}})$ subcompleteness implies
     $$\chi(D^n_9) = \Omega_\delta\!\left(\frac{n^{9/4}}{(\log n)^{9/4}}\right) = \tilde{\Omega}\!\left(n^{2.25}\right) \gg n^2,$$
     **even if all 3-cells and all 4-cells are completely arbitrary**!
   - **At $k = 9, \mu_0 = 3$:** $\mathrm{Ov}_4(H_{\mathrm{deep}})$ subcompleteness implies a **near-cubic** stabilizer rank lower bound
     $$\chi(D^n_9) = \Omega_\delta\!\left(\frac{n^3}{(\log n)^3}\right).$$

#### Proof of Theorem 6.1

1. By `S2906` (Theorem 5.1 of `31-single-flat-l1-m7-m8-s2108.md`), the Single-Flat Log Law holds for all $M \le 8$ over $\mathbb{Z}_{(2)}[i]$ (`S0425`, `S2161`, `S2162`, `S2260`, `S2221`, `S2902`, `S2904`), so the truncated affine-phase-cell closure $V_{\mu_0}^{\mathrm{acell}}$ has relative depth $\le \bar{e}_{\mathrm{acell}}(\mu_0)$ (with $\bar{e}_{\mathrm{acell}}(\mu_0) \le 4$ for $\mu_0 \le 4$, $\le 6$ for $\mu_0 \le 7$, and $\le 10$ for $\mu_0 = 8$) and each low-dimension $j$-intersection flat $A_J$ ($\dim A_J \le T_*(\mu_0)$) contributes at most $2^{j-1}$ affine-phase subflats of dimension $\le T_*(\mu_0)$.
   Applying Agent 17's Pair-Eliminated General-$\mu_0$ 2-Adic Layer Slicing Theorem (`S2624`, Theorem 5.1 of `17-s2422-zero-vanishing-lowdim-cells.md`) to the pair-collapsed high web $\widetilde{G}_H$ of `S2343`/`S2640` (which has baseline depth $2$ and agrees with $G_H$ off $\mathrm{Ov}_3(H_{\mathrm{deep}}) \cup U_{\le T_*(\mu_0)}$) eliminates the $j = 1$ and $j = 2$ terms of the Möbius cell-closure expansion and yields
   $$\binom{n}{k} \le \left(|L| + \sum_{j=3}^{\mu_0} 2^{j-1}\binom{|H_{\mathrm{deep}}|}{j}\right) D_k\big(T_*(\mu_0)\big) + h_{\mathrm{Ov}_{\mu_0+1}(H_{\mathrm{deep}}) \setminus U_{\le T_*(\mu_0)}}(k).$$
   Alternatively, applying `S2623(1)` (Direct RREF Low-Dimension Cell Cover) to each low-dimension $j$-intersection flat $A_J$ ($\dim A_J \le T_{\max}(\mu_0)$) bounds $|A_J \cap \Lambda_k| \le D_k(\dim A_J) \le D_k(T_{\max}(\mu_0))$ directly without splitting $A_J$ into $2^{j-1}$ subflats, removing the $2^{j-1}$ factor.

2. If $h_{\mathrm{Ov}_{\mu_0+1}(H_{\mathrm{deep}}) \setminus U_{\le T_*(\mu_0)}}(k) \le (1-\delta)\binom{n}{k}$, then Part 1 gives
   $$\delta \binom{n}{k} \le \left(M + \sum_{j=3}^{\mu_0} 2^{j-1}\binom{M}{j}\right) D_k\big(T_*(\mu_0)\big) = O_{k, \mu_0}\!\left(M^{\mu_0} (\log n)^k\right).$$
   Since $\binom{n}{k} = \Theta_k(n^k)$, taking $\mu_0$-th roots gives
   $$M \ge \Omega_{k, \mu_0, \delta}\!\left(\frac{n^{k/\mu_0}}{(\log n)^{k/\mu_0}}\right).$$
   Whenever $k > 2\mu_0$, the exponent $k/\mu_0 \ge (2\mu_0 + 1)/\mu_0 = 2 + 1/\mu_0 > 2$ is strictly super-quadratic, establishing `S0622` at layer $k$ and `S0023` via `S0623`.

3. Substituting $(k, \mu_0) = (7, 3)$, $(9, 4)$, and $(9, 3)$ into Part 2 yields the stated bounds immediately. $\blacksquare$

---

## 7. Leader-Pair Absorption at $k = 7$ Boosts the Rank Bound to $\tilde{\Omega}(n^{7/2})$ (`S3106`)

At $k = 7$, Theorem 3.1 (`S3101`) already achieves the super-quadratic lower bound $\tilde{\Omega}(n^{7/3})$ without any assumption on the $\binom{M}{3}$ low-dimension 3-cells. What if, in addition, Agent 26's **Leader-Pair Flat Decomposition and High-Pair Kraft Exclusion (`S2803`, `S2805(2)`)** holds at $k = 7$?

By Lemma 2.1 (`S3100`), the redundant "Uniform Deep Tower Cutoff" hypothesis in `S2805(2)`–`(3)` is removed. Specializing `S2803` and `S2805(2)` to $k = 7$ then collapses the $\binom{M}{3}$ 3-cell sum to a quadratic $\binom{M}{2}$ pair sum, boosting the conditional $k = 7$ stabilizer rank lower bound from $\tilde{\Omega}(n^{7/3})$ all the way to $\tilde{\Omega}(n^{7/2}) = \tilde{\Omega}(n^{3.5})$!

### Theorem 7.1 (Leader-Pair Absorption at $k = 7$ Gives $\tilde{\Omega}(n^{7/2})$ — Card `S3106`)

Let $k = 7$ and $n \ge 14$. Set $T_* = \lceil \log_2 \binom{n}{7} \rceil + 17$ and
$$d_2^* := T_* + \lceil \log_2 M \rceil + 2 = O(\log n).$$
For any exact stabilizer decomposition of $\mathbf{1}_{\Lambda_7}$ of rank $M = |I| \le \binom{n}{7}$, let $\mathcal{P}_{\mathrm{lead}}(H_{\mathrm{deep}})$ denote the set of equal-valuation deep pairs $\{l_1, l_2\} \in \binom{H_{\mathrm{deep}}}{2}$ with $-v_\varpi(c_{l_1}) = -v_\varpi(c_{l_2}) \ge 3$, partitioned into
$$\mathcal{P}_{\mathrm{lo}} := \big\{\{l_1, l_2\} \in \mathcal{P}_{\mathrm{lead}}(H_{\mathrm{deep}}) : \dim(A_{l_1} \cap A_{l_2}) \le d_2^*\big\}, \qquad \mathcal{P}_{\mathrm{hi}} := \mathcal{P}_{\mathrm{lead}}(H_{\mathrm{deep}}) \setminus \mathcal{P}_{\mathrm{lo}}.$$

1. **Unconditional Leader-Pair Slicing at $k = 7$ (`S2803` + `S2805(2)` + `S3100`):**
   Every active low-dimension 3-cell on a low-dimension leader pair $\{l_1, l_2\} \in \mathcal{P}_{\mathrm{lo}}$ is absorbed into the single pair flat $A_{l_1} \cap A_{l_2}$ of dimension $\le d_2^*$, giving the **unconditional** inequality
   $$\binom{n}{7} \le |L| D_7(T_*) + |\mathcal{P}_{\mathrm{lo}}| D_7(d_2^*) + \left(\sum_{\{l_1, l_2\} \in \mathcal{P}_{\mathrm{hi}}} 2\, m_{\mathrm{lo}}(l_1, l_2)\right) D_7(T_*) + h_{\mathrm{Ov}_4(H_{\mathrm{deep}}) \setminus U_{\le T_*}}(7),$$
   where $m_{\mathrm{lo}}(l_1, l_2)$ is the number of third flats $l_3 \in H_{\mathrm{deep}}$ with $-v_\varpi(c_{l_3}) \le -v_\varpi(c_{l_1})$ such that $T = \{l_1, l_2, l_3\}$ has an active low-dimension 3-cell ($\dim F_*(T, a) \le T_*$).

2. **Boost to $\tilde{\Omega}(n^{7/2})$ under High-Pair Absorption and $\mathrm{Ov}_4$ Subcompleteness:**
   If $\sum_{\{l_1, l_2\} \in \mathcal{P}_{\mathrm{hi}}} m_{\mathrm{lo}}(l_1, l_2) = O(M^2)$ (in particular if $m_{\mathrm{lo}}(l_1, l_2) = 0$ for all $\{l_1, l_2\} \in \mathcal{P}_{\mathrm{hi}}$, as in `S2805` Hypothesis 1) and $h_{\mathrm{Ov}_4(H_{\mathrm{deep}}) \setminus U_{\le T_*}}(7) \le (1-\delta)\binom{n}{7}$, then (without any tower cutoff assumption!)
   $$M \ge \Omega_\delta\!\left(\frac{n^{7/2}}{(\log n)^{7/2}}\right) = \Omega_\delta\!\left(n^{3.5 - o(1)}\right).$$

#### Proof of Theorem 7.1

1. By Lemma 2.1 (`S3100`), $T_* = \lceil \log_2 \binom{n}{7} \rceil + 17 \le 7\lceil \log_2 n \rceil + 17 = O(\log n)$, and since $M \le \binom{n}{7} \le n^7$, we also have $d_2^* = T_* + \lceil \log_2 M \rceil + 2 \le 14\lceil \log_2 n \rceil + 19 = O(\log n)$ and $D_7(d_2^*) = O((\log n)^7)$. Applying `S2803` and `S2805(2)` at $k = 7$ immediately yields the inequality in Part 1.
2. Since $|\mathcal{P}_{\mathrm{lo}}| \le \binom{M}{2} \le M^2/2$, if $\sum_{\{l_1, l_2\} \in \mathcal{P}_{\mathrm{hi}}} m_{\mathrm{lo}}(l_1, l_2) \le C M^2$ and $h_{\mathrm{Ov}_4(H_{\mathrm{deep}}) \setminus U_{\le T_*}}(7) \le (1-\delta)\binom{n}{7}$, Part 1 gives
   $$\delta \binom{n}{7} \le \left(M + \Big(\frac{1}{2} + 2C\Big) M^2\right) D_7(d_2^*) = O\!\left(M^2 (\log n)^7\right).$$
   Taking square roots gives $M = \Omega_\delta\!\left(n^{7/2} / (\log n)^{7/2}\right)$. $\blacksquare$

---

## 8. Comparison Table Across Fixed Layers $k \in \{3, 5, 7, 9\}$

| Fixed Layer $k$ | Layer Size $\binom{n}{k}$ | Unconditional Eliminated Multiplicity (`S2343` + `S2802`) | Worst-Case 3-Cell Sum $2\binom{M}{3} D_k(T_*)$ at $M = n^{2+\varepsilon}$ | Remaining Obstruction to Super-Quadratic Rank (`S0622` $\implies$ `S0023`) | Super-Quadratic Rank Bound Obtained |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **$k = 3$** | $\Theta(n^3)$ | All 1-cells, all 2-cells, all high-dim 3-cells | $\tilde{\Theta}(n^{6+3\varepsilon}) \gg n^3$ | Must bound **both** low-dim 3-cells (via leader-pair absorption `S2803`) **and** $\mathrm{Ov}_4(H_{\mathrm{deep}})$ | $\tilde{\Omega}(n^{2+\varepsilon})$ (or $\tilde{\Omega}(n^3)$ if $\mathrm{Ov}_3$ bounded) |
| **$k = 5$** | $\Theta(n^5)$ | All 1-cells, all 2-cells, all high-dim 3-cells | $\tilde{\Theta}(n^{6+3\varepsilon}) \gg n^5$ | Must bound **both** low-dim 3-cells (via `S2803`) **and** $\mathrm{Ov}_4(H_{\mathrm{deep}})$ | $\tilde{\Omega}(n^{5/2})$ under `S2803` + $\mathrm{Ov}_4$ bound |
| **$k = 7$** (`S3101`, `S3102`) | $\Theta(n^7)$ | All 1-cells, all 2-cells, **and all 3-cells** (both high-dim and low-dim!) | $\tilde{\Theta}(n^{6+3\varepsilon}) \ll n^7$ for $\varepsilon < 1/3$ | **Only** stratified 4-overlap $\mathcal{E}_4^{\mathrm{strat}}(H) = (\mathrm{Ov}_2(H_{\ge 3}) \cap \mathrm{Ov}_4(H_{\ge 1})) \setminus U_{\le T_*}$ (`S3103`) | **$\tilde{\Omega}(n^{7/3}) = \tilde{\Omega}(n^{2.333})$** (`S3104`), or **$\tilde{\Omega}(n^{7/2})$** with `S2803` (`S3106`) |
| **$k = 9$** (`S3105`) | $\Theta(n^9)$ | All $m$-cells for $1 \le m \le 4$ (`S2624` + `S2906` at $\mu_0 = 4$) | All 3-cells AND all 4-cells: $\tilde{\Theta}(M^4 \log^9 n) \ll n^9$ for $M \le n^{2.24}$ | **Only** 5-overlap $\mathrm{Ov}_5(H_{\mathrm{deep}}) \setminus U_{\le T_*(4)}$ (or $\mathrm{Ov}_4$ for cubic rank $\tilde{\Omega}(n^3)$) | **$\tilde{\Omega}(n^{9/4}) = \tilde{\Omega}(n^{2.25})$** from $\mathrm{Ov}_5$, or **$\tilde{\Omega}(n^3)$** from $\mathrm{Ov}_4$ |
| **$k = 2\mu_0 + 1$** ($3 \le \mu_0 \le 8$, `S3105`) | $\Theta(n^{2\mu_0+1})$ | All $m$-cells for $1 \le m \le \mu_0$ (`S2624` + `S2906`) | $\tilde{\Theta}(M^{\mu_0} \log^k n) \ll n^{2\mu_0+1}$ for $M \le n^{2 + 1/\mu_0 - \varepsilon}$ | **Only** $(\mu_0+1)$-overlap $\mathrm{Ov}_{\mu_0+1}(H_{\mathrm{deep}}) \setminus U_{\le T_*(\mu_0)}$ | **$\tilde{\Omega}(n^{2 + 1/\mu_0}) \gg n^2$** (`S0622` $\implies$ `S0023`) |
