# Round 31 (Branch `argon`, Wave 2) — Agent 21: Exact Weight-3 Flat Decomposition, RREF Reduced-Flat Layer Bounds, and 3-Way Column-Class Meet Law on $\mathrm{Ov}_3(H_{\mathrm{deep}})$ at $k = 3, 5$ (`S0351`, `S0045`, `S2149`, `S2346`, `S2560`–`S2562`)

**Author:** Agent 21 (Round 31 Wave 2, branch `argon`)  
**Date:** 2026-10-22  
**Assigned ID Block:** `S2700`–`S2719` (used: `S2700`–`S2709` in `attacks/round31-argon/cards-21/`)  
**Status:** Complete — 9 proved theorems/lemmas (`S2700`–`S2708`) and 1 capped computational verification (`S2709`).

---

## 0. Executive Summary

By the Spanning-Tree Pair-Web Exchange Theorem (`S2343`) and the Strengthened $\mu_0 = 2$ Reduction (`S2346`), for every fixed $k \ge 3$ (and specifically $k = 3$ and $k = 5$), setting $e_{\mathrm{sh}} = 0$ and $T_* = a_2 - 1 + \lceil 5k/2 \rceil = O_k(\log n)$ yields the **unconditional linear-in-$M$ slicing inequality**:
$$\binom{n}{k} \le |L| \cdot D_k(T_*) + h_{\mathrm{Ov}_3(H_{\mathrm{deep}}) \setminus U_{\le T_*}}(k),$$
without the quadratic $\binom{|H_{\mathrm{deep}}|}{2} D_k(T_*)$ blowup of `S2244` (`S2544`). At $k = 3$, $D_3(T_*) = \Theta(\log^3 n)$ (and even if one adds the entire lower weight shell $\Sigma_2 = \Lambda_0 \cup \Lambda_1 \cup \Lambda_2$ to the exceptional set, its capacity is $D_2(n) = \binom{n}{2} + n + 1 = O(n^2) = o(\binom{n}{3})$). Thus at $k = 3$, proving a super-quadratic / near-cubic lower bound $\chi(D^n_3) = \Omega(n^3 / \log^3 n)$ (`S0351`) reduces completely to bounding $\mathrm{Ov}_3(H_{\mathrm{deep}}) \setminus U_{\le T_*}$ via 3-way intersections $A_{123} = A_{l_1} \cap A_{l_2} \cap A_{l_3}$ ($l_1, l_2, l_3 \in H_{\mathrm{deep}}$).

In this report, we carry out all four tasks of the Wave 2 brief for Agent 21:

1. **Exact Four-Family Weight-3 Structure Theorem for $A \cap \Lambda_3$ (§1, Theorem 1.1, `S2700`):**
   Using the canonical Cartesian factorization $A = \mathbb{F}_2^{C_0(A)} \times A_{\mathrm{red}}$ (`S2560`, where $C_0(A) = \{i \in [n] : e_i \in \mathrm{dir}(A)\}$ has size $s_0(A)$ and $C_0(A_{\mathrm{red}}) = \emptyset$), we establish the exact disjoint partition
   $$A \cap \Lambda_3 = \mathcal{F}_{3,0}(A) \sqcup \mathcal{F}_{3,1}(A) \sqcup \mathcal{F}_{3,2}(A) \sqcup \mathcal{F}_{3,3}(A), \qquad \mathcal{F}_{3,j}(A) := \Lambda_{3-j}\big(C_0(A)\big) \times \big(A_{\mathrm{red}} \cap \Lambda_j([n] \setminus C_0(A))\big),$$
   and determine the exact combinatorial structure and cardinality of every family in both regimes:
   - **Origin-Containing Regime ($0 \in A \iff b = 0$):**
     1. $\mathcal{F}_{3,0}(A) = \binom{C_0(A)}{3} \times \{0\}$ has exact size $\binom{s_0(A)}{3}$;
     2. $\mathcal{F}_{3,1}(A) = \emptyset$ has exact size **$0$** (since $A_{\mathrm{red}} = W_{\mathrm{red}}$ is linear with $C_0(W_{\mathrm{red}}) = \emptyset$, killing the $\binom{s_0(A)}{2}$ cross-term completely!);
     3. $\mathcal{F}_{3,2}(A) = C_0(A) \times \bigsqcup_{v \ne 0} \binom{C_v(A)}{2}$ has exact size $s_0(A) P(A)$, where $P(A) = \sum_{v \ne 0} \binom{s_v(A)}{2}$;
     4. $\mathcal{F}_{3,3}(A) = \{0\} \times (W_{\mathrm{red}} \cap \Lambda_3)$ consists of weight-3 codewords with all 3 coordinates in distinct non-zero column classes $C_{v_1}(A), C_{v_2}(A), C_{v_3}(A)$ satisfying $v_1 + v_2 + v_3 = 0$, of exact size $N_3^{\mathrm{odd}}(A) = \sum_{\{v_1, v_2, v_3\} \in \bar{A}_0 \cap \Lambda_3} s_{v_1}(A) s_{v_2}(A) s_{v_3}(A)$.
   - **Origin-Avoiding Regime ($0 \notin A \iff b \ne 0$):**
     1. $\mathcal{F}_{3,0}(A) = \emptyset$ has exact size **$0$** (killing the $\binom{s_0(A)}{3}$ pure free-cone term completely!);
     2. $\mathcal{F}_{3,1}(A) = \binom{C_0(A)}{2} \times C_b(A)$, where all weight-1 vectors of $A_{\mathrm{red}}$ are confined to the **single** column class $C_b(A)$ of size $s_b(A) \le s_{\max}(A)$, giving exact size $\binom{s_0(A)}{2} s_b(A)$;
     3. $\mathcal{F}_{3,2}(A) = C_0(A) \times \bigsqcup_{\{v, v+b\}} (C_v(A) \times C_{v+b}(A))$ has exact size $s_0(A) P_b(A)$, where $P_b(A) = \frac{1}{2}\sum_{v \notin \{0, b\}} s_v(A) s_{v+b}(A)$;
     4. $\mathcal{F}_{3,3}(A) = \mathcal{F}_{3,3}^{\mathrm{pair}}(A) \sqcup \mathcal{F}_{3,3}^{\mathrm{odd}}(A)$ has exact size $\binom{s_b(A)}{3} + s_b(A)\sum_{v \notin \{0,b\}} \binom{s_v(A)}{2} + N_3^{\mathrm{odd}}(A)$.

2. **Lower-Shell Outside-Layer Witness Identities (§2, Lemma 2.1, `S2701`):**
   Every vector $x \in (A \cap \Lambda_k) \setminus (A_{\mathrm{red}} \cap \Lambda_k)$ has at least one free coordinate $i_0 \in \mathrm{supp}(x) \cap C_0(A)$, and flipping $i_0$ produces a weight-$(k-1)$ outside-layer witness $y = x + e_{i_0} \in A \cap \Lambda_{k-1}$. At $k = 3$, the free-touching families $\mathcal{F}_{3,0}(A), \mathcal{F}_{3,1}(A), \mathcal{F}_{3,2}(A)$ are completely determined by $s_0(A)$ and the lower-weight outside-layer sections $A \cap \Lambda_1$ and $A \cap \Lambda_2$:
   - when $0 \in A$: $|A \cap \Lambda_1| = s_0(A)$, $|A \cap \Lambda_2| = \binom{s_0(A)}{2} + P(A)$, and
     $$|\mathcal{F}_{3,0}(A)| + |\mathcal{F}_{3,2}(A)| = \binom{|A \cap \Lambda_1|}{3} + |A \cap \Lambda_1|\left(|A \cap \Lambda_2| - \binom{|A \cap \Lambda_1|}{2}\right);$$
   - when $0 \notin A$: $|A \cap \Lambda_1| = s_b(A)$, $|A \cap \Lambda_2| = s_0(A) s_b(A) + P_b(A)$, and
     $$|\mathcal{F}_{3,1}(A)| + |\mathcal{F}_{3,2}(A)| = \binom{s_0(A)}{2}|A \cap \Lambda_1| + s_0(A)\Big(|A \cap \Lambda_2| - s_0(A)|A \cap \Lambda_1|\Big).$$

3. **Universal RREF Information-Set Layer Bound on $A_{\mathrm{red}}$ and Sharpening of `S2562` for All $k \ge 2$ (§3, Theorem 3.1 & Lemma 3.2, `S2702`, `S2703`):**
   By projecting $A_{\mathrm{red}}$ onto an affine information set $J_{\mathrm{free}} \subseteq [n] \setminus C_0(A)$ of size $d_{\mathrm{red}} = d - s_0(A)$, we prove that for every $m \ge 1$, the $0 \le w \le m-1$ slices in $J_{\mathrm{free}}$ contain at most $D_{m-1}(d_{\mathrm{red}}) - \mathbf{1}_{0 \in A}$ vectors **with no factor of $s_{\max}(A)$**, while the $w = m$ slice (supported entirely inside $J_{\mathrm{free}}$) has size at most $\frac{s_{\max}(A)}{m}\binom{d_{\mathrm{red}}}{m-1}$:
   $$\big|A_{\mathrm{red}} \cap \Lambda_m\big| \le D_{m-1}(d_{\mathrm{red}}) - \mathbf{1}_{0 \in A} + \frac{s_{\max}(A)}{m}\binom{d_{\mathrm{red}}}{m - 1}.$$
   Convolving across $A = \mathbb{F}_2^{C_0(A)} \times A_{\mathrm{red}}$ yields, for all $k \ge 2$:
   $$|A \cap \Lambda_k| \le \binom{s_0(A)}{k}\mathbf{1}_{0 \in A} + D_{k-1}(d) - \binom{s_0(A)}{k-1}\mathbf{1}_{0 \in A} + s_{\max}(A)\sum_{j=1+\mathbf{1}_{0 \in A}}^k \frac{1}{j}\binom{s_0(A)}{k-j}\binom{d - s_0(A)}{j-1} \le \binom{s_0(A)}{k}\mathbf{1}_{0 \in A} + D_{k-1}(d) + \frac{s_{\max}(A)}{1 + \mathbf{1}_{0 \in A}}\binom{d}{k-1},$$
   which **strictly improves `S2562` on 100% of all 3096 tested `(flat, k)` instances** (`scripts/r31_21_verify.py`). Furthermore, for the distance-$\ge 3$ quotient code $\bar{A}_0$ and its coset $\bar{A}$ (`S2703`), we prove $m_2 + 3 m_3 \le \binom{d_{\mathrm{code}}(A)}{2}$, giving $|\bar{A} \cap \Lambda_3| \le D_2(d_{\mathrm{code}}(A)) - \mathbf{1}_{0 \in A}$ and $|\bar{A}_0 \cap \Lambda_3| \le \binom{d_{\mathrm{code}}(A)+1}{2}$ (eliminating the $\frac{1}{3}\binom{d_{\mathrm{code}}}{2}$ excess of `S0740` and `S2561`–`S2562` at $k = 3$).

4. **3-Way Column-Class Meet Law on $A_{123} = A_{l_1} \cap A_{l_2} \cap A_{l_3}$, Subcube Kraft Forcing, and Application to $\mathrm{Ov}_3(H_{\mathrm{deep}})$ at $k = 3, 5$ (§4–§5, Lemma 4.1 & Theorems 4.2–5.3, `S2704`–`S2708`):**
   We prove the exact 3-way swap-graph and weight-2 graph intersection laws $E_{\mathrm{swap}}(A_{123}) = \bigcap_{r=1}^3 E_{\mathrm{swap}}(A_{l_r})$ and $G_2(A_{123}) = \bigcap_{r=1}^3 G_2(A_{l_r})$, decompose $\mathrm{Ov}_3(H_{\mathrm{deep}}) \setminus U_{\le T_*}$ at $k = 3$ into its 4 exact families across 3-way intersections, prove the Free-Cone and Even-Swap Subcube Kraft Sum Rules (`S2706`), specialize Two-Scale Pair-Web Slicing (`S2707`), and formulate the explicit 4-family sufficient condition on 3-way intersections for $\chi(D^n_3) = \Omega(n^3 / \log^3 n)$ (`S2708`).

---

## 1. Exact Weight-3 Structure Theorem for $A \cap \Lambda_3$ (`S2700`)

Let $A = \{x \in \mathbb{F}_2^n : M x = b\} \subseteq \mathbb{F}_2^n$ be a non-empty affine flat of dimension $d = \dim A$ and codimension $c = n - d = \mathrm{rank}(M)$, with parity-check columns $h_i := M e_i \in \mathbb{F}_2^c$ ($i \in [n]$). Recall from [[S2560]] that:
- $C_0(A) := \{i \in [n] : h_i = 0\} = \{i \in [n] : e_i \in \mathrm{dir}(A)\}$ is the free coordinate cone, of size $s_0(A) = |C_0(A)|$;
- $R_{\mathrm{nz}}(A) := [n] \setminus C_0(A) = \bigsqcup_{v \in \mathcal{V}_{\mathrm{nz}}(A)} C_v(A)$ is partitioned into $q_{\mathrm{nz}}(A) = |\mathcal{V}_{\mathrm{nz}}(A)|$ non-empty non-zero column equivalence classes $C_v(A) := \{i \in [n] : h_i = v\}$ ($v \in \mathbb{F}_2^c \setminus \{0\}$) of sizes $s_v(A) = |C_v(A)| \ge 1$, with $s_{\max}(A) := \max_{v \in \mathcal{V}_{\mathrm{nz}}(A)} s_v(A)$ ($0$ if $C_0(A) = [n]$);
- $A$ factors as the exact Cartesian product
  $$A = \mathbb{F}_2^{C_0(A)} \times A_{\mathrm{red}}, \qquad A_{\mathrm{red}} := \left\{z \in \mathbb{F}_2^{R_{\mathrm{nz}}(A)} : \sum_{i \in R_{\mathrm{nz}}(A)} z_i h_i = b\right\},$$
  where $\dim A_{\mathrm{red}} = d_{\mathrm{red}}(A) := d - s_0(A) = d_{\mathrm{pair}}(A) + d_{\mathrm{code}}(A)$ and $W_{\mathrm{red}} := \mathrm{dir}(A_{\mathrm{red}})$ has **no weight-1 vectors** ($C_0(A_{\mathrm{red}}) = \emptyset$, so $d_{\min}(W_{\mathrm{red}}) \ge 2$).

Because every $x = (x_{\mathrm{free}}, z) \in \mathbb{F}_2^{C_0(A)} \times \mathbb{F}_2^{R_{\mathrm{nz}}(A)}$ has Hamming weight $|x| = |x_{\mathrm{free}}| + |z|$, we have for every $k \ge 0$ the exact disjoint partition
$$A \cap \Lambda_k = \bigsqcup_{j=0}^k \mathcal{F}_{k, j}(A), \qquad \mathcal{F}_{k, j}(A) := \Lambda_{k-j}\big(C_0(A)\big) \times \big(A_{\mathrm{red}} \cap \Lambda_j(R_{\mathrm{nz}}(A))\big),$$
and $|A \cap \Lambda_k| = \sum_{j=0}^k \binom{s_0(A)}{k-j} |A_{\mathrm{red}} \cap \Lambda_j|$. Moreover, $w_{\min}(A) := \min_{x \in A} |x| = \min_{z \in A_{\mathrm{red}}} |z|$, so $A \cap \Lambda_k = \emptyset$ whenever $w_{\min}(A) > k$.

We now classify the four families $\mathcal{F}_{3,0}(A), \mathcal{F}_{3,1}(A), \mathcal{F}_{3,2}(A), \mathcal{F}_{3,3}(A)$ at $k = 3$ completely.

**Theorem 1.1 (Exact four-family Cartesian weight-3 decomposition of $A \cap \Lambda_3$; `S2700`). Proved.**
*Let $A = \{x \in \mathbb{F}_2^n : M x = b\} \subseteq \mathbb{F}_2^n$ be a non-empty affine flat of dimension $d$. Define the non-free swap-pair count $P(A) := \sum_{v \in \mathcal{V}_{\mathrm{nz}}(A)} \binom{s_v(A)}{2}$, the syndrome-complementary pair count $P_b(A) := \frac{1}{2}\sum_{v \in \mathcal{V}_{\mathrm{nz}}(A) \setminus \{b\}} s_v(A) s_{v+b}(A)$ (for $b \ne 0$, setting $s_w(A) = 0$ if $w \notin \mathcal{V}_{\mathrm{nz}}(A)$), and the odd-class weight-3 count*
$$N_3^{\mathrm{odd}}(A) := \sum_{\substack{\{v_1, v_2, v_3\} \in \binom{\mathcal{V}_{\mathrm{nz}}(A)}{3} \\ v_1 + v_2 + v_3 = b}} s_{v_1}(A) s_{v_2}(A) s_{v_3}(A).$$
*Then $A \cap \Lambda_3 = \mathcal{F}_{3,0}(A) \sqcup \mathcal{F}_{3,1}(A) \sqcup \mathcal{F}_{3,2}(A) \sqcup \mathcal{F}_{3,3}(A)$ satisfies:*
1. **(Origin-Containing Regime $0 \in A \iff b = 0$):**
   - *$\mathcal{F}_{3,0}(A) = \binom{C_0(A)}{3} \times \{0\}$ (pure free-cone triples), with $|\mathcal{F}_{3,0}(A)| = \binom{s_0(A)}{3}$;*
   - *$\mathcal{F}_{3,1}(A) = \emptyset$, with $|\mathcal{F}_{3,1}(A)| = 0$;*
   - *$\mathcal{F}_{3,2}(A) = C_0(A) \times \bigsqcup_{v \in \mathcal{V}_{\mathrm{nz}}(A)} \binom{C_v(A)}{2}$ (one free coordinate plus one non-free swap pair), with $|\mathcal{F}_{3,2}(A)| = s_0(A) P(A)$;*
   - *$\mathcal{F}_{3,3}(A) = \{0\} \times (W_{\mathrm{red}} \cap \Lambda_3)$ consists purely of triples $\{i_1, i_2, i_3\} \subseteq R_{\mathrm{nz}}(A)$ lying in three distinct column classes $C_{v_1}(A), C_{v_2}(A), C_{v_3}(A)$ with $v_1 + v_2 + v_3 = 0$, and has exact size $|\mathcal{F}_{3,3}(A)| = N_3^{\mathrm{odd}}(A)$.*
   *Consequently, when $0 \in A$:*
   $$\boxed{|A \cap \Lambda_3| = \binom{s_0(A)}{3} + s_0(A) P(A) + N_3^{\mathrm{odd}}(A)}.$$
2. **(Origin-Avoiding Regime $0 \notin A \iff b \ne 0$):**
   - *$\mathcal{F}_{3,0}(A) = \emptyset$, with $|\mathcal{F}_{3,0}(A)| = 0$;*
   - *$\mathcal{F}_{3,1}(A) = \binom{C_0(A)}{2} \times C_b(A)$ (two free coordinates plus one coordinate in the single syndrome class $C_b(A) = A_{\mathrm{red}} \cap \Lambda_1$), with $|\mathcal{F}_{3,1}(A)| = \binom{s_0(A)}{2} s_b(A) \le \binom{s_0(A)}{2} s_{\max}(A)$ (which vanishes whenever $b \notin \mathcal{V}_{\mathrm{nz}}(A)$, i.e. $w_{\min}(A) \ge 2$);*
   - *$\mathcal{F}_{3,2}(A) = C_0(A) \times \bigsqcup_{\{v, v+b\} \subseteq \mathcal{V}_{\mathrm{nz}}(A) \setminus \{b\}} (C_v(A) \times C_{v+b}(A))$ (one free coordinate plus one syndrome-complementary pair), with $|\mathcal{F}_{3,2}(A)| = s_0(A) P_b(A)$;*
   - *$\mathcal{F}_{3,3}(A) = \mathcal{F}_{3,3}^{\mathrm{pair}}(A) \sqcup \mathcal{F}_{3,3}^{\mathrm{odd}}(A)$, where $\mathcal{F}_{3,3}^{\mathrm{pair}}(A) = \binom{C_b(A)}{3} \sqcup \big(C_b(A) \times \bigsqcup_{v \in \mathcal{V}_{\mathrm{nz}}(A) \setminus \{b\}} \binom{C_v(A)}{2}\big)$ consists of triples containing a swap pair in some $C_v(A)$ and a third coordinate in $C_b(A)$, and $\mathcal{F}_{3,3}^{\mathrm{odd}}(A)$ consists of triples in three distinct classes summing to $b$, giving $|\mathcal{F}_{3,3}(A)| = \binom{s_b(A)}{3} + s_b(A)\sum_{v \notin \{0, b\}} \binom{s_v(A)}{2} + N_3^{\mathrm{odd}}(A)$.*
   *Consequently, when $0 \notin A$:*
   $$\boxed{|A \cap \Lambda_3| = \binom{s_0(A)}{2} s_b(A) + s_0(A) P_b(A) + \binom{s_b(A)}{3} + s_b(A)\sum_{v \in \mathcal{V}_{\mathrm{nz}}(A) \setminus \{b\}} \binom{s_v(A)}{2} + N_3^{\mathrm{odd}}(A)}.$$

*Proof.*
We evaluate $A_{\mathrm{red}} \cap \Lambda_j$ for each $j \in \{0, 1, 2, 3\}$:
- **$j = 0$:** $0 \in A_{\mathrm{red}} \iff b = 0 \iff 0 \in A$. Hence $A_{\mathrm{red}} \cap \Lambda_0 = \{0\}$ when $0 \in A$ and $\emptyset$ when $0 \notin A$, giving $|\mathcal{F}_{3,0}(A)| = \binom{s_0(A)}{3}\mathbf{1}_{0 \in A}$.
- **$j = 1$:** For $i \in R_{\mathrm{nz}}(A)$, $e_i \in A_{\mathrm{red}} \iff h_i = b$. Since $h_i \ne 0$ for all $i \in R_{\mathrm{nz}}(A)$, if $b = 0$ ($0 \in A$) then $A_{\mathrm{red}} \cap \Lambda_1 = \emptyset$; if $b \ne 0$ ($0 \notin A$), then $e_i \in A_{\mathrm{red}} \iff i \in C_b(A)$, so $A_{\mathrm{red}} \cap \Lambda_1 = C_b(A)$ has size $s_b(A)$.
- **$j = 2$:** For $\{i_1, i_2\} \in \binom{R_{\mathrm{nz}}(A)}{2}$, $e_{i_1} + e_{i_2} \in A_{\mathrm{red}} \iff h_{i_1} + h_{i_2} = b$.
  - If $b = 0$ ($0 \in A$), $h_{i_1} + h_{i_2} = 0 \iff h_{i_1} = h_{i_2} \iff \exists v \in \mathcal{V}_{\mathrm{nz}}(A)$ with $\{i_1, i_2\} \in \binom{C_v(A)}{2}$, so $A_{\mathrm{red}} \cap \Lambda_2 = \bigsqcup_{v \in \mathcal{V}_{\mathrm{nz}}(A)} \binom{C_v(A)}{2}$ of size $P(A)$.
  - If $b \ne 0$ ($0 \notin A$), $h_{i_1} + h_{i_2} = b \iff h_{i_2} = h_{i_1} + b$ with $h_{i_1} \in \mathcal{V}_{\mathrm{nz}}(A) \setminus \{b\}$ (since $h_{i_2} \ne 0$), so $A_{\mathrm{red}} \cap \Lambda_2 = \bigsqcup_{\{v, v+b\} \subseteq \mathcal{V}_{\mathrm{nz}}(A) \setminus \{b\}} (C_v(A) \times C_{v+b}(A))$ of size $P_b(A)$.
- **$j = 3$:** For $\{i_1, i_2, i_3\} \in \binom{R_{\mathrm{nz}}(A)}{3}$, $e_{i_1} + e_{i_2} + e_{i_3} \in A_{\mathrm{red}} \iff h_{i_1} + h_{i_2} + h_{i_3} = b$.
  - If $h_{i_1}, h_{i_2}, h_{i_3}$ are pairwise distinct, they form an unordered triple $\{v_1, v_2, v_3\} \in \binom{\mathcal{V}_{\mathrm{nz}}(A)}{3}$ with $v_1 + v_2 + v_3 = b$ and $i_t \in C_{v_t}(A)$, giving $N_3^{\mathrm{odd}}(A)$ triples.
  - If two of $h_{i_1}, h_{i_2}, h_{i_3}$ are equal, say $h_{i_1} = h_{i_2} = v \in \mathcal{V}_{\mathrm{nz}}(A)$, then $h_{i_1} + h_{i_2} + h_{i_3} = h_{i_3}$, so $h_{i_1} + h_{i_2} + h_{i_3} = b \iff h_{i_3} = b$. When $b = 0$ ($0 \in A$), this is impossible since $h_{i_3} \ne 0$. When $b \ne 0$ ($0 \notin A$), either $v = b$ (all three coordinates $i_1, i_2, i_3$ lie in $C_b(A)$, giving $\binom{s_b(A)}{3}$ triples) or $v \in \mathcal{V}_{\mathrm{nz}}(A) \setminus \{b\}$ ($\{i_1, i_2\} \in \binom{C_v(A)}{2}$ and $i_3 \in C_b(A)$, giving $s_b(A)\sum_{v \notin \{0, b\}} \binom{s_v(A)}{2}$ triples). $\blacksquare$

---

## 2. Lower-Shell Outside-Layer Witness Identities (`S2701`)

A remarkable consequence of $A = \mathbb{F}_2^{C_0(A)} \times A_{\mathrm{red}}$ is that every vector in $A \cap \Lambda_k$ touching $C_0(A)$ projects directly into the lower outside-layer shells $A \cap \Lambda_{k-1}, A \cap \Lambda_{k-2}, \dots$ by flipping free coordinates in $C_0(A)$ from $1$ to $0$.

**Lemma 2.1 (Lower-shell outside-layer witness identities for free-touching flat sections; `S2701`). Proved.**
*Let $A = \{x \in \mathbb{F}_2^n : M x = b\} \subseteq \mathbb{F}_2^n$ be an affine flat. For any $k \ge 1$, partition $A \cap \Lambda_k = (A \cap \Lambda_k)_{\mathrm{free}} \sqcup (A \cap \Lambda_k)_{\mathrm{red}}$, where $(A \cap \Lambda_k)_{\mathrm{free}} := \{x \in A \cap \Lambda_k : \mathrm{supp}(x) \cap C_0(A) \ne \emptyset\} = \bigsqcup_{j=0}^{k-1} \mathcal{F}_{k, j}(A)$ and $(A \cap \Lambda_k)_{\mathrm{red}} := \{0\} \times (A_{\mathrm{red}} \cap \Lambda_k) = \mathcal{F}_{k, k}(A)$. Then:*
1. *(Universal Downward Free-Flip Witness Map):* For every $x \in (A \cap \Lambda_k)_{\mathrm{free}}$ and every $r \in \{1, \dots, |\mathrm{supp}(x) \cap C_0(A)|\}$, flipping any $r$-subset $R \in \binom{\mathrm{supp}(x) \cap C_0(A)}{r}$ produces an outside-layer point $y = x + \mathbf{1}_R \in A \cap \Lambda_{k-r}$. Counting incidences at $r = 1$ gives
   $$\big|(A \cap \Lambda_k)_{\mathrm{free}}\big| \le \sum_{j=0}^{k-1} (k - j)\binom{s_0(A)}{k-j}|A_{\mathrm{red}} \cap \Lambda_j| = \sum_{y \in A \cap \Lambda_{k-1}} \big|C_0(A) \setminus \mathrm{supp}(y)\big| \le s_0(A)\big|A \cap \Lambda_{k-1}\big|.$$
   *In particular, if $A \cap \Lambda_{k-1} = \emptyset$, then $(A \cap \Lambda_k)_{\mathrm{free}} = \emptyset$ and $A \cap \Lambda_k = A_{\mathrm{red}} \cap \Lambda_k$.*
2. *(Exact Lower-Shell Formulas at $k = 3$ for $0 \in A$):* When $0 \in A$, we have $A \cap \Lambda_0 = \{0\}$, $A \cap \Lambda_1 = \{e_i : i \in C_0(A)\}$ ($|A \cap \Lambda_1| = s_0(A)$), and $A \cap \Lambda_2 = \binom{C_0(A)}{2} \sqcup \bigsqcup_{v \in \mathcal{V}_{\mathrm{nz}}(A)} \binom{C_v(A)}{2}$ ($|A \cap \Lambda_2| = \binom{s_0(A)}{2} + P(A)$). Consequently, $\mathcal{F}_{3,0}(A)$ and $\mathcal{F}_{3,2}(A)$ are completely determined by the outside-layer sections $A \cap \Lambda_1$ and $A \cap \Lambda_2$:
   $$\mathcal{F}_{3,0}(A) = \binom{A \cap \Lambda_1}{3}, \qquad \mathcal{F}_{3,2}(A) = (A \cap \Lambda_1) \times \left((A \cap \Lambda_2) \setminus \binom{A \cap \Lambda_1}{2}\right),$$
   $$\big|(A \cap \Lambda_3)_{\mathrm{free}}\big| = |\mathcal{F}_{3,0}(A)| + |\mathcal{F}_{3,2}(A)| = \binom{|A \cap \Lambda_1|}{3} + |A \cap \Lambda_1|\left(|A \cap \Lambda_2| - \binom{|A \cap \Lambda_1|}{2}\right).$$
3. *(Exact Lower-Shell Formulas at $k = 3$ for $0 \notin A$):* When $0 \notin A$, we have $A \cap \Lambda_0 = \emptyset$, $A \cap \Lambda_1 = C_b(A)$ ($|A \cap \Lambda_1| = s_b(A)$), and $A \cap \Lambda_2 = (C_0(A) \times C_b(A)) \sqcup (A_{\mathrm{red}} \cap \Lambda_2)$ ($|A \cap \Lambda_2| = s_0(A) s_b(A) + P_b(A)$). Consequently:
   $$\big|(A \cap \Lambda_3)_{\mathrm{free}}\big| = |\mathcal{F}_{3,1}(A)| + |\mathcal{F}_{3,2}(A)| = \binom{s_0(A)}{2}|A \cap \Lambda_1| + s_0(A)\Big(|A \cap \Lambda_2| - s_0(A)|A \cap \Lambda_1|\Big) \le s_0(A)|A \cap \Lambda_2|.$$

*Proof.*
(1) Since $e_i \in \mathrm{dir}(A)$ for all $i \in C_0(A)$, for any $x \in A \cap \Lambda_k$ and $R \subseteq \mathrm{supp}(x) \cap C_0(A)$ of size $r$, $y = x + \mathbf{1}_R \in A$ has weight $|x| - r = k - r$. At $r = 1$, the map $(x, i_0) \mapsto (x + e_{i_0}, i_0)$ is a bijection between $\{(x, i_0) : x \in (A \cap \Lambda_k)_{\mathrm{free}},\, i_0 \in \mathrm{supp}(x) \cap C_0(A)\}$ and $\{(y, i_0) : y \in A \cap \Lambda_{k-1},\, i_0 \in C_0(A) \setminus \mathrm{supp}(y)\}$, giving the exact double-counting identity.
(2) & (3) Apply $A \cap \Lambda_m = \bigsqcup_{j=0}^m (\Lambda_{m-j}(C_0(A)) \times (A_{\mathrm{red}} \cap \Lambda_j))$ at $m = 1, 2$ using the exact descriptions of $A_{\mathrm{red}} \cap \Lambda_j$ ($j = 0, 1, 2$) from the proof of Theorem 1.1. Note that for $s_0 \ge 0$, $\binom{s_0}{2} - s_0^2 = -\frac{s_0(s_0+1)}{2} \le 0$, so when $0 \notin A$, $|\mathcal{F}_{3,1}(A)| + |\mathcal{F}_{3,2}(A)| = s_0(A)|A \cap \Lambda_2| - \frac{s_0(A)(s_0(A)+1)}{2}|A \cap \Lambda_1| \le s_0(A)|A \cap \Lambda_2|$. $\blacksquare$

---

## 3. Universal RREF Information-Set Layer Bound on $A_{\mathrm{red}}$ and Sharpening of `S2562` for All $k \ge 2$ (`S2702`, `S2703`)

In [[S1640]](b) and [[S2562]], the reduced flat section $|A_{\mathrm{red}} \cap \Lambda_m|$ was bounded by $\big(1 + (\frac{m-1}{2} + \frac{1}{m}) s_{\max}(A)\big) D_{m-1}(d_{\mathrm{red}})$, which multiplies the entire binomial tail sum $D_{m-1}(d_{\mathrm{red}}) = \sum_{w=0}^{m-1} \binom{d_{\mathrm{red}}}{w}$ by $(\frac{m-1}{2} + \frac{1}{m}) s_{\max}(A)$. We now prove that by projecting $A_{\mathrm{red}}$ onto an affine information set $J_{\mathrm{free}} \subseteq R_{\mathrm{nz}}(A)$ of size $d_{\mathrm{red}} = d - s_0(A)$, the $0 \le w \le m-1$ slices in $J_{\mathrm{free}}$ have **no factor of $s_{\max}(A)$ at all**, and only the $w = m$ slice ($z$ supported inside $J_{\mathrm{free}}$) carries a factor of $\frac{s_{\max}(A)}{m}\binom{d_{\mathrm{red}}}{m-1}$!

**Theorem 3.1 (Universal RREF information-set layer bound on $A_{\mathrm{red}}$ and sharpened decoupled split bound; `S2702`). Proved.**
*Let $A = \{x \in \mathbb{F}_2^n : M x = b\} \subseteq \mathbb{F}_2^n$ be a non-empty affine flat of dimension $d$, with $s_0(A) = |C_0(A)|$, $s_{\max}(A) = \max_{v \ne 0} |C_v(A)|$, and $A = \mathbb{F}_2^{C_0(A)} \times A_{\mathrm{red}}$ where $d_{\mathrm{red}} := \dim A_{\mathrm{red}} = d - s_0(A)$. Then:*
1. *(Universal Reduced-Flat Layer Bound for All $m \ge 1$):* For every integer $m \ge 1$,
   $$\boxed{\big|A_{\mathrm{red}} \cap \Lambda_m\big| \le D_{m-1}(d_{\mathrm{red}}) - \mathbf{1}_{0 \in A} + \frac{s_{\max}(A)}{m}\binom{d_{\mathrm{red}}}{m - 1}}.$$
2. *(Sharpened Decoupled Free-Subcube / Swap-Class Layer Bound for All $k \ge 2$):* Convolving across $A = \mathbb{F}_2^{C_0(A)} \times A_{\mathrm{red}}$ yields, for every $k \ge 2$:
   $$\begin{aligned}
   |A \cap \Lambda_k| &\le \binom{s_0(A)}{k}\mathbf{1}_{0 \in A} + \sum_{j = 1 + \mathbf{1}_{0 \in A}}^k \binom{s_0(A)}{k - j} \left(D_{j-1}(d - s_0(A)) - \mathbf{1}_{0 \in A} + \frac{s_{\max}(A)}{j}\binom{d - s_0(A)}{j - 1}\right) \\
   &\le \binom{s_0(A)}{k}\mathbf{1}_{0 \in A} + D_{k-1}(d) - D_{k-1}(s_0(A))\mathbf{1}_{0 \in A} + \frac{s_{\max}(A)}{1 + \mathbf{1}_{0 \in A}}\binom{d}{k - 1} \\
   &\le \binom{s_0(A)}{k}\mathbf{1}_{0 \in A} + D_{k-1}(d) + \frac{s_{\max}(A)}{1 + \mathbf{1}_{0 \in A}}\binom{d}{k - 1}.
   \end{aligned}$$
3. *(Explicit Specialization at $k = 3$ and $k = 5$):*
   - *At $k = 3$ with $0 \in A$: $|A \cap \Lambda_3| \le \binom{s_0(A)}{3} + s_0(A) P(A) + d_{\mathrm{red}} + \left(1 + \frac{s_{\max}(A)}{3}\right)\binom{d_{\mathrm{red}}}{2} \le \binom{s_0(A)}{3} + d_{\mathrm{red}} + \binom{d_{\mathrm{red}}}{2} + \frac{s_{\max}(A)}{2} s_0(A) d_{\mathrm{red}} + \frac{s_{\max}(A)}{3}\binom{d_{\mathrm{red}}}{2}$.*
   - *At $k = 3$ with $0 \notin A$: $|A \cap \Lambda_3| \le \binom{s_0(A)}{2} s_b(A) + s_0(A) P_b(A) + D_2(d_{\mathrm{red}}) + \frac{s_{\max}(A)}{3}\binom{d_{\mathrm{red}}}{2} \le D_2(d) + s_{\max}(A)\binom{d}{2}$.*
   - *At $k = 5$: $|A \cap \Lambda_5| \le \binom{s_0(A)}{5}\mathbf{1}_{0 \in A} + D_4(d) + \frac{s_{\max}(A)}{1 + \mathbf{1}_{0 \in A}}\binom{d}{4}$.*

*Proof.*
(1) Since $\dim A_{\mathrm{red}} = d_{\mathrm{red}}$, Gaussian elimination (RREF) on $M|_{R_{\mathrm{nz}}(A)}$ yields a set of $d_{\mathrm{red}}$ free (non-pivot) coordinates $J_{\mathrm{free}} \subseteq R_{\mathrm{nz}}(A)$ such that the coordinate projection $\mathrm{proj}_{J_{\mathrm{free}}} : A_{\mathrm{red}} \to \mathbb{F}_2^{J_{\mathrm{free}}}$ is a bijection. Partition $z \in A_{\mathrm{red}} \cap \Lambda_m$ according to $w := |\mathrm{proj}_{J_{\mathrm{free}}}(z)| \in \{0, 1, \dots, m\}$:
- **For $0 \le w \le m - 1$:** Since $\mathrm{proj}_{J_{\mathrm{free}}}$ is injective, the number of $z \in A_{\mathrm{red}} \cap \Lambda_m$ with $|\mathrm{proj}_{J_{\mathrm{free}}}(z)| = w$ is at most the total number of weight-$w$ vectors in $\mathbb{F}_2^{J_{\mathrm{free}}}$, which is $\binom{d_{\mathrm{red}}}{w}$. Moreover, when $0 \in A_{\mathrm{red}}$ ($\iff 0 \in A$), the unique vector $z \in A_{\mathrm{red}}$ with $\mathrm{proj}_{J_{\mathrm{free}}}(z) = 0$ is $z = 0 \notin \Lambda_m$ ($m \ge 1$), so the $w = 0$ count is $0 = \binom{d_{\mathrm{red}}}{0} - \mathbf{1}_{0 \in A}$. Summing over $0 \le w \le m - 1$ gives at most $D_{m-1}(d_{\mathrm{red}}) - \mathbf{1}_{0 \in A}$ vectors.
- **For $w = m$:** Any $z \in A_{\mathrm{red}} \cap \Lambda_m$ with $|\mathrm{proj}_{J_{\mathrm{free}}}(z)| = m = |z|$ has $\mathrm{supp}(z) = \{i_1, \dots, i_m\} \subseteq J_{\mathrm{free}}$ and satisfies $h_{i_1} + \dots + h_{i_m} = b$. For any $(m-1)$-subset $\{i_1, \dots, i_{m-1}\} \in \binom{J_{\mathrm{free}}}{m-1}$, the $m$-th coordinate $i_m \in J_{\mathrm{free}} \setminus \{i_1, \dots, i_{m-1}\}$ must satisfy $h_{i_m} = b + h_{i_1} + \dots + h_{i_{m-1}}$. Since $J_{\mathrm{free}} \subseteq R_{\mathrm{nz}}(A)$ and $h_i \ne 0$ on $R_{\mathrm{nz}}(A)$, $i_m$ must belong to the single non-zero column class $C_{b + h_{i_1} + \dots + h_{i_{m-1}}}(A) \cap J_{\mathrm{free}}$, which has size at most $s_{\max}(A)$. Since each $m$-subset $\{i_1, \dots, i_m\}$ contains $m$ subsets of size $m - 1$, there are at most $\frac{s_{\max}(A)}{m}\binom{d_{\mathrm{red}}}{m-1}$ vectors with $w = m$.

(2) Substituting (1) into $|A \cap \Lambda_k| = \binom{s_0(A)}{k}\mathbf{1}_{0 \in A} + \sum_{j=1+\mathbf{1}_{0 \in A}}^k \binom{s_0(A)}{k-j} |A_{\mathrm{red}} \cap \Lambda_j|$ (using $|A_{\mathrm{red}} \cap \Lambda_1| = 0$ when $0 \in A$), and applying the Vandermonde identities
$$\sum_{j=1}^k \binom{s_0(A)}{k-j} D_{j-1}(d - s_0(A)) = D_{k-1}(d), \qquad \sum_{j=1}^k \binom{s_0(A)}{k-j}\binom{d - s_0(A)}{j-1} = \binom{d}{k-1},$$
together with $\sum_{j=2}^k \binom{s_0(A)}{k-j}(D_{j-1}(d_{\mathrm{red}}) - 1) = D_{k-1}(d) - \binom{s_0(A)}{k-1} - \sum_{j=2}^k \binom{s_0(A)}{k-j} = D_{k-1}(d) - D_{k-1}(s_0(A)) + 1 \le D_{k-1}(d) - \binom{s_0(A)}{k-1}$ when $0 \in A$, and $\frac{1}{j} \le \frac{1}{1 + \mathbf{1}_{0 \in A}}$ for all $j \ge 1 + \mathbf{1}_{0 \in A}$, gives Part 2. Part 3 is the immediate specialization to $k = 3, 5$. $\blacksquare$

We also sharpen the weight-3 codeword bound for distance-$\ge 3$ codes $\bar{A}_0$ and their affine cosets $\bar{A}$:

**Lemma 3.2 (Exact weight-3 codeword bound for distance-$\ge 3$ linear codes and affine cosets; `S2703`). Proved.**
*Let $\bar{A}_0 \subseteq \mathbb{F}_2^q$ be a linear code of dimension $d_{\mathrm{code}}$ and minimum Hamming distance $d_{\min}(\bar{A}_0) \ge 3$, and let $\bar{A} = u_0 + \bar{A}_0 \subseteq \mathbb{F}_2^q$ be any affine coset of $\bar{A}_0$. Let $I_{\mathrm{piv}} \subseteq [q]$ be an information set of size $d_{\mathrm{code}}$ for $\bar{A}_0$, and for $w \in \{0, 1, 2, 3\}$ let $m_w := |\{u \in \bar{A} \cap \Lambda_3 : |u \cap I_{\mathrm{piv}}| = w\}|$. Then:*
1. $m_0 \le 1 - \mathbf{1}_{0 \in \bar{A}}$, $m_1 \le d_{\mathrm{code}}$, and
   $$m_2 + 3 m_3 \le \binom{d_{\mathrm{code}}}{2}.$$
2. *Consequently:*
   $$|\bar{A} \cap \Lambda_3| = m_0 + m_1 + m_2 + m_3 \le D_2(d_{\mathrm{code}}) - \mathbf{1}_{0 \in \bar{A}} - 2 m_3 \le D_2(d_{\mathrm{code}}) - \mathbf{1}_{0 \in \bar{A}},$$
   *and in particular, when $0 \in \bar{A}$ ($\bar{A} = \bar{A}_0$):*
   $$|\bar{A}_0 \cap \Lambda_3| \le \binom{d_{\mathrm{code}} + 1}{2} - 2 m_3 \le \binom{d_{\mathrm{code}} + 1}{2}.$$
   *For any affine flat $A \subseteq \mathbb{F}_2^n$, this yields $N_3^{\mathrm{odd}}(A) \le s_{\max}(A)^3 \big(D_2(d_{\mathrm{code}}(A)) - \mathbf{1}_{0 \in A}\big)$, and if $s_{\max}(A) \le 1$, $|A_{\mathrm{red}} \cap \Lambda_3| \le D_2(d - s_0(A)) - \mathbf{1}_{0 \in A}$.*

*Proof.*
 Since $\mathrm{proj}_{I_{\mathrm{piv}}} : \bar{A} \to \mathbb{F}_2^{I_{\mathrm{piv}}}$ is a bijection, $m_0 \le 1$ (and $m_0 = 0$ if $0 \in \bar{A}$ since $\mathrm{proj}_{I_{\mathrm{piv}}}(0) = 0 \notin \Lambda_3$) and $m_1 \le \binom{d_{\mathrm{code}}}{1} = d_{\mathrm{code}}$.
Moreover, because $d_{\min}(\bar{A}_0) \ge 3$, no two distinct vectors $u, u' \in \bar{A} \cap \Lambda_3$ can share $\ge 2$ coordinates in $[q]$: if $|u \cap u'| \ge 2$, then $0 \ne u + u' \in \bar{A}_0$ would have weight $|u| + |u'| - 2|u \cap u'| \le 3 + 3 - 4 = 2 < 3$, a contradiction.
Now consider the $\binom{d_{\mathrm{code}}}{2}$ coordinate pairs $\{a, b\} \in \binom{I_{\mathrm{piv}}}{2}$:
- Each of the $m_2$ vectors $u \in \bar{A} \cap \Lambda_3$ with $|u \cap I_{\mathrm{piv}}| = 2$ has $u \cap I_{\mathrm{piv}} = \{a, b\}$ for a unique pair $\{a, b\} \in \binom{I_{\mathrm{piv}}}{2}$ (since $\mathrm{proj}_{I_{\mathrm{piv}}}$ is injective).
- Each of the $m_3$ vectors $u \in \bar{A} \cap \Lambda_3$ with $|u \cap I_{\mathrm{piv}}| = 3$ has $\mathrm{supp}(u) = \{a, b, c\} \subseteq I_{\mathrm{piv}}$ and therefore contains $3$ pairs $\{a, b\}, \{a, c\}, \{b, c\} \in \binom{I_{\mathrm{piv}}}{2}$.
Since no two distinct vectors in $\bar{A} \cap \Lambda_3$ can share a pair $\{a, b\} \in \binom{I_{\mathrm{piv}}}{2} \subseteq \binom{[q]}{2}$, the $m_2$ single pairs and the $m_3$ triples of pairs in $\binom{I_{\mathrm{piv}}}{2}$ are pairwise disjoint! Hence $m_2 + 3 m_3 \le \binom{d_{\mathrm{code}}}{2}$, and $m_2 + m_3 \le \binom{d_{\mathrm{code}}}{2} - 2 m_3$. $\blacksquare$

---

## 4. Three-Way Column-Class Meet Law on $A_{123} = A_{l_1} \cap A_{l_2} \cap A_{l_3}$ and Four-Family Splitting of $\mathrm{Ov}_3(H_{\mathrm{deep}})$ at $k = 3$ (`S2704`, `S2705`)

We now apply Theorem 1.1 (`S2700`), Lemma 2.1 (`S2701`), Theorem 3.1 (`S2702`), and Lemma 3.2 (`S2703`) together with the Column-Class Meet Law (`S2560`(2)) to 3-way intersections $A_{123} := A_{l_1} \cap A_{l_2} \cap A_{l_3}$ ($T = \{l_1, l_2, l_3\} \in \binom{H_{\mathrm{deep}}}{3}$).

**Lemma 4.1 (Three-way intersection swap-graph, lower-shell, and column-class meet law on $A_{123}$; `S2704`). Proved.**
*Let $A_{l_1}, A_{l_2}, A_{l_3} \subseteq \mathbb{F}_2^n$ be affine flats with non-empty 3-way intersection $A_{123} := A_{l_1} \cap A_{l_2} \cap A_{l_3}$ of dimension $d_{123} := \dim A_{123}$. For any flat $A$, let $E_{\mathrm{swap}}(A) := \{\{i, j\} \in \binom{[n]}{2} : e_i + e_j \in \mathrm{dir}(A)\} = \binom{C_0(A)}{2} \sqcup \bigsqcup_{v \in \mathcal{V}_{\mathrm{nz}}(A)} \binom{C_v(A)}{2}$ be its swap-pair cluster graph and $G_2(A) := ([n], A \cap \Lambda_2)$ its weight-2 section graph (`S2540`). Then:*
1. *(Exact Graph and Lower-Shell Meet Laws):*
   $$C_0(A_{123}) = C_0(A_{l_1}) \cap C_0(A_{l_2}) \cap C_0(A_{l_3}), \qquad E_{\mathrm{swap}}(A_{123}) = E_{\mathrm{swap}}(A_{l_1}) \cap E_{\mathrm{swap}}(A_{l_2}) \cap E_{\mathrm{swap}}(A_{l_3}),$$
   $$A_{123} \cap \Lambda_1 = \bigcap_{r=1}^3 (A_{l_r} \cap \Lambda_1), \qquad G_2(A_{123}) = G_2(A_{l_1}) \cap G_2(A_{l_2}) \cap G_2(A_{l_3}).$$
   *In particular, the non-free swap pairs of $A_{123}$ are precisely*
   $$\bigsqcup_{w \in \mathcal{V}_{\mathrm{nz}}(A_{123})} \binom{C_w(A_{123})}{2} = \left(\bigcap_{r=1}^3 E_{\mathrm{swap}}(A_{l_r})\right) \setminus \binom{\bigcap_{r=1}^3 C_0(A_{l_r})}{2},$$
   *and every non-zero column class of $A_{123}$ has the form $C_{(v_1, v_2, v_3)}(A_{123}) = C_{v_1}(A_{l_1}) \cap C_{v_2}(A_{l_2}) \cap C_{v_3}(A_{l_3})$ for $(v_1, v_2, v_3) \ne (0, 0, 0)$.*
2. *(Exact 3-Way Origin-Containing vs. Origin-Avoiding Dichotomy on $A_{123} \cap \Lambda_3$):*
   - *If $0 \in A_{l_1}, 0 \in A_{l_2}, 0 \in A_{l_3}$ ($0 \in A_{123}$), then $\mathcal{F}_{3,1}(A_{123}) = \emptyset$ and*
     $$|A_{123} \cap \Lambda_3| = \binom{s_0(A_{123})}{3} + s_0(A_{123}) P(A_{123}) + N_3^{\mathrm{odd}}(A_{123}),$$
     *where $s_0(A_{123}) = |\bigcap_{r=1}^3 C_0(A_{l_r})|$, $P(A_{123}) \le \min_{r \in \{1,2,3\}} (|A_{l_r} \cap \Lambda_2| - \binom{s_0(A_{123})}{2})$, and*
     $$N_3^{\mathrm{odd}}(A_{123}) \le \min\!\left(\frac{s_{\max}(A_{123})}{3}\binom{n - s_0(A_{123})}{2},\; d_{\mathrm{red}}(A_{123}) + \left(1 + \frac{s_{\max}(A_{123})}{3}\right)\binom{d_{\mathrm{red}}(A_{123})}{2},\; s_{\max}(A_{123})^3 \binom{d_{\mathrm{code}}(A_{123}) + 1}{2}\right).$$
   - *If $0 \notin A_{l_r}$ for at least one $r \in \{1, 2, 3\}$ ($0 \notin A_{123}$), then $\mathcal{F}_{3,0}(A_{123}) = \emptyset$, $s_b(A_{123}) = |\bigcap_{r=1}^3 (A_{l_r} \cap \Lambda_1)| \le \min_{r: 0 \notin A_{l_r}} s_{b_r}(A_{l_r}) \le \min_{r: 0 \notin A_{l_r}} s_{\max}(A_{l_r})$, and*
     $$\begin{aligned}
     |A_{123} \cap \Lambda_3| &= \binom{s_0(A_{123})}{2} s_b(A_{123}) + s_0(A_{123}) P_b(A_{123}) + |\mathcal{F}_{3,3}(A_{123})| \\
     &\le \binom{s_0(A_{123})}{2} s_b(A_{123}) + s_0(A_{123}) P_b(A_{123}) + D_2\big(d_{\mathrm{red}}(A_{123})\big) + \frac{s_{\max}(A_{123})}{3}\binom{d_{\mathrm{red}}(A_{123})}{2} \\
     &\le D_2(d_{123}) + s_{\max}(A_{123})\binom{d_{123}}{2}.
     \end{aligned}$$

*Proof.*
(1) Since $\mathrm{dir}(A_{123}) = \bigcap_{r=1}^3 \mathrm{dir}(A_{l_r})$, $e_i \in \mathrm{dir}(A_{123}) \iff \forall r,\, e_i \in \mathrm{dir}(A_{l_r})$ and $e_i + e_j \in \mathrm{dir}(A_{123}) \iff \forall r,\, e_i + e_j \in \mathrm{dir}(A_{l_r})$, giving the meet laws for $C_0(A_{123})$ and $E_{\mathrm{swap}}(A_{123})$. The identities $A_{123} \cap \Lambda_1 = \bigcap_{r=1}^3 (A_{l_r} \cap \Lambda_1)$ and $G_2(A_{123}) = \bigcap_{r=1}^3 G_2(A_{l_r})$ hold because $A_{123} = \bigcap_{r=1}^3 A_{l_r}$.
(2) Immediate by applying Theorem 1.1 (`S2700`), Theorem 3.1 (`S2702`), and Lemma 3.2 (`S2703`) to $A = A_{123}$. $\blacksquare$

Combining Lemma 4.1 with `S2343`/`S2346` and `S2344`/`S2401` yields the master 3-way intersection coverage decomposition for $\mathrm{Ov}_3(H_{\mathrm{deep}}) \setminus U_{\le T_*}$ at $k = 3$:

**Theorem 4.2 (Three-way intersection weight-3 coverage bound and four-family splitting of $\mathrm{Ov}_3(H_{\mathrm{deep}})$ at $k = 3$; `S2705`). Proved.**
*Let $\mathbf{1}_{\Lambda_3} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ on $\mathbb{F}_2^n$ ($n \ge 3$), fix $e_{\mathrm{sh}} = 0$ and $T_* = a_2 - 1 + 8 = O(\log n)$, and let $L = \{l \in [M] : \dim A_l \le T_*\}$, $U_{\le T_*} = \bigcup_{l \in L} A_l$, and $H_{\mathrm{deep}} = \{l \in [M] : \dim A_l > T_*,\ v_\varpi(c_l) \le -1\}$.*
1. *(Unconditional Linear-in-$M$ Reduction to $\mathrm{Ov}_3(H_{\mathrm{deep}}) \setminus U_{\le T_*}$):*
   *For any dimension threshold $T_3 \ge T_*$, let $\mathcal{T}_{\mathrm{lo}}(T_3) := \{T \in \binom{H_{\mathrm{deep}}}{3} : A_T \ne \emptyset,\ \dim A_T \le T_3\}$ and $\mathcal{T}_{\mathrm{hi}}(T_3) := \{T \in \binom{H_{\mathrm{deep}}}{3} : \dim A_T > T_3\}$, and let $\mathcal{F}_{\mathrm{lo}}^{\max}(T_3)$ be the inclusion-maximal flats in $\{A_T : T \in \mathcal{T}_{\mathrm{lo}}(T_3)\}$. Then for every cover $E_{\mathrm{hi}} \subseteq \mathbb{F}_2^n$ of $\big(\mathrm{Ov}_3(H_{\mathrm{deep}}) \setminus U_{\le T_*}\big) \setminus \bigcup_{T \in \mathcal{T}_{\mathrm{lo}}(T_3)} A_T$:*
   $$\binom{n}{3} \le |L| \cdot D_3(T_*) + \big|\mathcal{F}_{\mathrm{lo}}^{\max}(T_3)\big| D_3(T_3) + h_{E_{\mathrm{hi}}}(3).$$
2. *(Exact Four-Family Coverage Bound on Layer Points of $\mathrm{Ov}_\mu(H_{\mathrm{deep}})$):*
   *For any integer $\mu \ge 3$ and any subset $Y_\mu \subseteq \big(\mathrm{Ov}_\mu(H_{\mathrm{deep}}) \setminus U_{\le T_*}\big) \cap \Lambda_3$ covered by a family of triples $\mathcal{T} \subseteq \binom{H_{\mathrm{deep}}}{3}$ (such that every $x \in Y_\mu$ has $\binom{T_{\mathrm{deep}}(x)}{3} \subseteq \mathcal{T}$):*
   $$\begin{aligned}
   \binom{\mu}{3} |Y_\mu| &\le \sum_{\substack{T \in \mathcal{T} \\ 0 \in A_T}} \Big[\binom{s_0(A_T)}{3} + s_0(A_T) P(A_T) + N_3^{\mathrm{odd}}(A_T)\Big] + \sum_{\substack{T \in \mathcal{T} \\ 0 \notin A_T}} \Big[\binom{s_0(A_T)}{2} s_b(A_T) + s_0(A_T) P_b(A_T) + |\mathcal{F}_{3,3}(A_T)|\Big] \\
   &\le \sum_{\substack{T \in \mathcal{T} \\ 0 \in A_T}} \left[\binom{s_0(A_T)}{3} + d_{\mathrm{red}}(A_T) + \binom{d_{\mathrm{red}}(A_T)}{2} + \frac{s_{\max}(A_T)}{2} s_0(A_T) d_{\mathrm{red}}(A_T) + \frac{s_{\max}(A_T)}{3}\binom{d_{\mathrm{red}}(A_T)}{2}\right] \\
   &\quad + \sum_{\substack{T \in \mathcal{T} \\ 0 \notin A_T}} \left[D_2(\dim A_T) + s_{\max}(A_T)\binom{\dim A_T}{2}\right].
   \end{aligned}$$
3. *(3-Cell Valuation Hierarchy Restriction):*
   *By [[S2344]](3) and [[S2401]], the pure 3-cell locus $\bigsqcup_{T \in \binom{H_{\mathrm{deep}}}{3}} (C_T^{\mathrm{deep}} \setminus U_{\le T_*})$ receives non-empty contributions **only** from triples $T = \{l_1, l_2, l_3\} \in \binom{H_{\mathrm{deep}}}{3}$ whose $\varpi$-adic valuations $e_r = -v_\varpi(c_{l_r})$ satisfy the strict $2+1$ hierarchy $e_1 = e_2 > e_3 \ge 1$, while every point $x \in \mathrm{Ov}_3(H_{\mathrm{deep}}) \setminus U_{\le T_*}$ whose active high-deep pieces all lie in the deepest shell $H_{\max}$ automatically lies in $\mathrm{Ov}_4(H_{\max}) \setminus U_{\le T_*}$ ($\mu \ge 4$, gaining a factor of $\binom{\mu}{3} \ge 4$ in Part 2).*

*Proof.*
(1) By Theorem S2343 (`S2343`) at $e_{\mathrm{sh}} = 0$ and $T_* = a_2 - 1 + 8$, setting $E_{\mathrm{ov}} = \big(\bigcup_{F \in \mathcal{F}_{\mathrm{lo}}^{\max}(T_3)} F\big) \cup E_{\mathrm{hi}} \supseteq \mathrm{Ov}_3(H_{\mathrm{deep}}) \setminus U_{\le T_*}$ gives $\binom{n}{3} \le |L| D_3(T_*) + h_{E_{\mathrm{ov}}}(3)$. Subadditivity of $h_{\cdot}(3)$ and $h_F(3) = D_3(\dim F) \le D_3(T_3)$ for each $F \in \mathcal{F}_{\mathrm{lo}}^{\max}(T_3)$ yield the bound.
(2) Every $x \in Y_\mu$ has $|T_{\mathrm{deep}}(x)| \ge \mu$, so $x \in A_T \cap \Lambda_3$ for at least $\binom{\mu}{3}$ triples $T \in \mathcal{T}$. Summing Lemma 4.1(2) and Theorem 3.1(3) over $T \in \mathcal{T}$ gives the inequality.
(3) Immediate from [[S2344]](2)–(3) and [[S2401]]. $\blacksquare$

---

## 5. Free-Cone and Even-Swap Subcube Outside-Layer Kraft Laws, Two-Scale Slicing at $k = 3, 5$, and Conditional Cubic Lower Bound (`S2706`–`S2708`)

Why can't a high-deep flat $A_l$ or an intersection flat $A_T$ ($T \subseteq H_{\mathrm{deep}}$) have an unconstrainedly large origin-containing free cone $s_0(A_T)\mathbf{1}_{0 \in A_T}$ or a large non-zero swap class $s_{\max}(A_T)$ without forcing still higher overlaps $T \cup \{l'\}$ of small relative codimension? Because by Proposition 5.4 of Agent 14 (`S2568`), $Q_0(A_T) = \mathbb{F}_2^{C_0(A_T)} \times \{0\} \subseteq A_T$ (when $0 \in A_T$) and $Q_{v, \mathrm{even}}(x_0) = x_0 + \mathrm{Even}(C_v(A_T)) \subseteq A_T$ (when $x_0 \in A_T \cap \Lambda_k$) are affine subflats of $A_T$ whose points lie overwhelmingly **outside $\Lambda_k$**!

**Theorem 5.1 (Free-cone and even-swap subcube outside-layer Kraft sum rules on $H_{\mathrm{deep}}$; `S2706`). Proved.**
*Let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ ($k \ge 2$), fix $e_{\mathrm{sh}} \ge 0$ and $T_* \ge 2k$, and let $L, U_{\le T_*}, H_{\mathrm{deep}}$ be as in [[S2240]]. Let $T \subseteq H_{\mathrm{deep}}$ be a non-empty subset with $A_T = \bigcap_{l \in T} A_l \ne \emptyset$.*
1. **(Free-Cone Subcube Outside-Layer Kraft Rule):**
   *Suppose $0 \in A_T$ and $s_0(A_T) = |\bigcap_{l \in T} C_0(A_l)| \ge T_* + \lceil \log_2(8\max(1, |L|)) \rceil$, and let $Q_0(A_T) := \mathbb{F}_2^{C_0(A_T)} \times \{0\} \subseteq A_T$. Then:*
   - *For $|T| = 1$ ($T = \{l\}$, $l \in H_{\mathrm{deep}}$): $100\%$ of $(Q_0(A_l) \setminus \Lambda_k) \setminus U_{\le T_*}$ is covered by $\bigcup_{l' \in H_{\mathrm{deep}} \setminus \{l\}} (Q_0(A_l) \cap A_{l'})$, and*
     $$\sum_{l' \in H_{\mathrm{deep}} \setminus \{l\}} 2^{-\mathrm{codim}_{Q_0(A_l)}(Q_0(A_l) \cap A_{l'})} \ge 1 - \frac{\binom{s_0(A_l)}{k} + |L| 2^{T_*}}{2^{s_0(A_l)}} \ge \frac{1}{2}.$$
     *In particular, there exists $l' \in H_{\mathrm{deep}} \setminus \{l\}$ such that $Q_0(A_l) \cap A_{l'} \ne \emptyset$ and $\dim(Q_0(A_l) \cap A_{l'}) \ge s_0(A_l) - \lceil \log_2(|H_{\mathrm{deep}}| - 1) \rceil - 1$.*
   - *For $|T| = 2$ ($T = \{l_1, l_2\}$ with $\min(-v_\varpi(c_{l_1}), -v_\varpi(c_{l_2})) \ge e_{\mathrm{sh}} + 3$ and $C_{\{l_1, l_2\}}^{\mathrm{deep}} \setminus U_{\le T_*} \ne \emptyset$): either $\bar{\tau}_{l_1}\tau_{l_2}|_{Q_0(A_{12})} \equiv \zeta_{12}$ is constant on the entire coordinate subcube $Q_0(A_{12})$, or $|Q_0(A_{12}) \setminus Q_{12}(\zeta_{12})| \ge \frac{1}{4} 2^{s_0(A_{12})}$ and*
     $$\sum_{l_3 \in H_{\mathrm{deep}} \setminus \{l_1, l_2\}} 2^{-\mathrm{codim}_{Q_0(A_{12})}(Q_0(A_{12}) \cap A_{l_3})} \ge \frac{1}{4} - \frac{\binom{s_0(A_{12})}{k} + |L| 2^{T_*}}{2^{s_0(A_{12})}} \ge \frac{1}{16},$$
     *forcing some $l_3 \in H_{\mathrm{deep}} \setminus \{l_1, l_2\}$ with $\dim(Q_0(A_{12}) \cap A_{l_3}) \ge s_0(A_{12}) - \lceil \log_2(|H_{\mathrm{deep}}| - 2) \rceil - 4$.*
2. **(Even-Swap Parity Subcube Outside-Layer Kraft Rule):**
   *Suppose $x_0 \in A_T \cap \Lambda_k$ and $C_v(A_T)$ is a non-zero column class of $A_T$ of size $s_v := |C_v(A_T)| \ge T_* + \lceil \log_2(8\max(1, |L|)) \rceil + 1$, and let $Q_{v, \mathrm{even}}(x_0) := x_0 + \mathrm{Even}(C_v(A_T)) \subseteq A_T$ of dimension $s_v - 1$. Then:*
   - *For $|T| = 1$ ($T = \{l\}$):*
     $$\sum_{l' \in H_{\mathrm{deep}} \setminus \{l\}} 2^{-\mathrm{codim}_{Q_{v, \mathrm{even}}(x_0)}(Q_{v, \mathrm{even}}(x_0) \cap A_{l'})} \ge 1 - \frac{\binom{s_v}{k} + |L| 2^{T_*}}{2^{s_v - 1}} \ge \frac{1}{2}.$$
   - *For $|T| = 2$ ($T = \{l_1, l_2\}$ with $\min(-v_\varpi(c_{l_1}), -v_\varpi(c_{l_2})) \ge e_{\mathrm{sh}} + 3$ and $C_{\{l_1, l_2\}}^{\mathrm{deep}} \setminus U_{\le T_*} \ne \emptyset$): either $\bar{\tau}_{l_1}\tau_{l_2}|_{Q_{v, \mathrm{even}}(x_0)} \equiv \zeta_{12}$ is constant on $Q_{v, \mathrm{even}}(x_0)$, or*
     $$\sum_{l_3 \in H_{\mathrm{deep}} \setminus \{l_1, l_2\}} 2^{-\mathrm{codim}_{Q_{v, \mathrm{even}}(x_0)}(Q_{v, \mathrm{even}}(x_0) \cap A_{l_3})} \ge \frac{1}{4} - \frac{\binom{s_v}{k} + |L| 2^{T_*}}{2^{s_v - 1}} \ge \frac{1}{16}.$$

*Proof.*
(1) By [[S2568]](1), $Q_0(A_T) \subseteq A_T$ is an affine flat of dimension $s_0 := s_0(A_T)$ with $|Q_0(A_T) \cap \Lambda_k| = \binom{s_0}{k}$. Moreover, $|Q_0(A_T) \cap U_{\le T_*}| \le |L| 2^{T_*} \le \frac{1}{8} 2^{s_0}$ since $s_0 \ge T_* + \lceil\log_2(8\max(1,|L|))\rceil$. Since $s_0 \ge T_* + 3 \ge 2k + 3$, $\binom{s_0}{k} \le \frac{1}{16} 2^{s_0}$.
For $|T| = 1$ ($A_T = A_l$), by [[S2240]](2), $C_{\{l\}}^{\mathrm{deep}} \setminus U_{\le T_*} = \emptyset$, so every point of $(Q_0(A_l) \setminus \Lambda_k) \setminus U_{\le T_*}$ (and in fact $Q_0(A_l) \setminus U_{\le T_*}$) lies in $Q_0(A_l) \cap A_{l'}$ for some $l' \in H_{\mathrm{deep}} \setminus \{l\}$. Dividing $|Q_0(A_l) \cap A_{l'}| = 2^{s_0 - \mathrm{codim}_{Q_0(A_l)}(Q_0(A_l) \cap A_{l'})}$ by $2^{s_0}$ yields the Kraft inequality.
For $|T| = 2$ ($A_T = A_{12}$), if $\bar{\tau}_{l_1}\tau_{l_2}$ is non-constant on $Q_0(A_{12})$, then by Reed–Muller minimum distance (as in [[S2242]](3) and [[S2566]](2)), $|Q_0(A_{12}) \setminus Q_{12}(\zeta_{12})| \ge \frac{1}{4} 2^{s_0(A_{12})}$. By [[S2242]](2), no point of $C_{\{l_1, l_2\}}^{\mathrm{deep}} \setminus U_{\le T_*}$ can lie outside $Q_{12}(\zeta_{12})$, so $Q_0(A_{12}) \setminus (Q_{12}(\zeta_{12}) \cup U_{\le T_*})$ is covered by $\bigcup_{l_3 \in H_{\mathrm{deep}} \setminus \{l_1, l_2\}} (Q_0(A_{12}) \cap A_{l_3})$, yielding the second Kraft inequality.
(2) Identical, replacing $Q_0(A_T)$ of dimension $s_0$ by $Q_{v, \mathrm{even}}(x_0)$ of dimension $s_v - 1$ using [[S2568]](2), where $|Q_{v, \mathrm{even}}(x_0) \cap \Lambda_k| = \binom{s_v}{|x_0 \cap C_v(A_T)|} \le \binom{s_v}{k}$. $\blacksquare$

Next, we specialize the Two-Scale Pair-Web Slicing Theorem (`S2565`) to $k = 3$ and $k = 5$ and combine it with our sharpened RREF layer bound `S2702`:

**Theorem 5.2 (Two-scale pair-web slicing at $k = 3$ and $k = 5$ with sharpened RREF reduced-flat bounds; `S2707`). Proved.**
*In the setting of [[S2565]], let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ for $k \in \{3, 5\}$, fix $e_{\mathrm{sh}} = 2$, and let $T_1 \ge T_2 \ge T_* = a_N + \lceil 7k/2 \rceil$ be dimension thresholds.*
1. **(Specialization to $k = 3$, Target `S0351`):**
   *For any cover $E_{\mathrm{ov}} \subseteq \mathbb{F}_2^n$ of $\mathrm{Ov}_3(H_{\mathrm{deep}}^{> T_1}) \setminus U_{T_1, T_2}^{\mathrm{pair}}$:*
   $$\binom{n}{3} \le |L_{T_1}| \cdot D_3(T_1) + \binom{|H_{\mathrm{deep}}^{> T_1}|}{2} D_3(T_2) + h_{E_{\mathrm{ov}}}(3) + D_2(n).$$
   *In particular, if $M \le n^{3/2 - \epsilon}$ ($0 < \epsilon < 1/2$), setting $T_1 = \lfloor \frac{1}{2} n^{1/2 + \epsilon/3} \rfloor$ and $T_2 = \lfloor \frac{1}{2} n^{2\epsilon/3} \rfloor$ gives $|L_{T_1}| D_3(T_1) + \binom{|H_{\mathrm{deep}}^{> T_1}|}{2} D_3(T_2) + D_2(n) \le \frac{1}{4}\binom{n}{3}$ for all sufficiently large $n$, so every remaining 3-overlap point $x \in \mathrm{Ov}_3(H_{\mathrm{deep}}^{> T_1}) \setminus U_{T_1, T_2}^{\mathrm{pair}}$ has $\dim A_l > \frac{1}{2} n^{1/2 + \epsilon/3}$ for all $l \in T_{\mathrm{deep}}(x)$ and $\dim(A_{l_1} \cap A_{l_2}) > \frac{1}{2} n^{2\epsilon/3}$ for all $\{l_1, l_2\} \in \binom{T_{\mathrm{deep}}(x)}{2}$.*
2. **(Sharpened RREF Layer Bound on Pairwise and 3-Way Intersections at $k = 3, 5$):**
   *Every remaining intersection flat $A_T$ ($T \subseteq H_{\mathrm{deep}}^{> T_1}$) of dimension $d_T = \dim A_T$ satisfies the sharpened decoupled RREF bound of Theorem 3.1 (`S2702`):*
   $$|A_T \cap \Lambda_3| \le \binom{s_0(A_T)}{3}\mathbf{1}_{0 \in A_T} + D_2(d_T) + \frac{s_{\max}(A_T)}{1 + \mathbf{1}_{0 \in A_T}}\binom{d_T}{2},$$
   $$|A_T \cap \Lambda_5| \le \binom{s_0(A_T)}{5}\mathbf{1}_{0 \in A_T} + D_4(d_T) + \frac{s_{\max}(A_T)}{1 + \mathbf{1}_{0 \in A_T}}\binom{d_T}{4}.$$

*Proof.*
(1) Apply [[S2565]] at $k = 3$. Since $|L_{T_1}| \le M \le n^{3/2 - \epsilon}$ and $D_3(T_1) \le \frac{(T_1+3)^3}{6} \le (\frac{1}{48} + o(1)) n^{3/2 + \epsilon}$, we have $|L_{T_1}| D_3(T_1) \le (\frac{1}{48} + o(1)) n^3 \le \frac{1}{7}\binom{n}{3}$. Similarly, $\binom{|H_{\mathrm{deep}}^{> T_1}|}{2} \le \frac{1}{2} n^{3 - 2\epsilon}$ and $D_3(T_2) \le (\frac{1}{48} + o(1)) n^{2\epsilon}$, so $\binom{|H_{\mathrm{deep}}^{> T_1}|}{2} D_3(T_2) \le (\frac{1}{96} + o(1)) n^3 \le \frac{1}{14}\binom{n}{3}$, while $D_2(n) = O(n^2) = o(\binom{n}{3})$. Their sum is $\le \frac{1}{4}\binom{n}{3}$ for large $n$.
(2) Immediate from Theorem 3.1(2)–(3) (`S2702`). $\blacksquare$

Finally, we record the explicit conditional cubic rank theorem at $k = 3$ combining `S2343`/`S2346` with our exact 4-family 3-way intersection formula `S2705`:

**Theorem 5.3 (Conditional cubic Dicke rank lower bound at $k = 3$ via 4-family 3-way intersection control; `S2708`). Proved.**
*Let $k = 3$, $e_{\mathrm{sh}} = 0$, and $T_* = a_2 - 1 + 8 = O(\log n)$. Suppose that for an optimal stabilizer decomposition of $\mathbf{1}_{\Lambda_3}$ of rank $M = \chi(D^n_3)$, there exist a low-3-intersection cutoff $T_3 \ge T_*$ and a triple family $\mathcal{T}_{\mathrm{cov}} \subseteq \binom{H_{\mathrm{deep}}}{3}$ covering $(\mathrm{Ov}_3(H_{\mathrm{deep}}) \setminus U_{\le T_*}) \setminus \bigcup_{T \in \mathcal{T}_{\mathrm{lo}}(T_3)} A_T$ (when $\mathrm{Ov}_3(H_{\mathrm{deep}}) \setminus U_{\le T_*} \subseteq \Lambda_3$, or after absorbing outside-layer 3-cells of dimension $\le T_3$ via [[S2422]]) such that:*
$$\big|\mathcal{F}_{\mathrm{lo}}^{\max}(T_3)\big| D_3(T_3) + \sum_{\substack{T \in \mathcal{T}_{\mathrm{cov}} \\ 0 \in A_T}} \Big[\binom{s_0(A_T)}{3} + s_0(A_T) P(A_T) + N_3^{\mathrm{odd}}(A_T)\Big] + \sum_{\substack{T \in \mathcal{T}_{\mathrm{cov}} \\ 0 \notin A_T}} \Big[\binom{s_0(A_T)}{2} s_b(A_T) + s_0(A_T) P_b(A_T) + |\mathcal{F}_{3,3}(A_T)|\Big] \le (1 - \delta)\binom{n}{3}$$
*for some constant $\delta \in (0, 1]$. Then:*
$$\chi(D^n_3) \ge |L| \ge \frac{\delta \binom{n}{3}}{D_3(a_2 + 7)} = \Omega_\delta\!\left(\frac{n^3}{\log^3 n}\right).$$

*Proof.*
By Theorem 4.2(1) (`S2705`) and Theorem 1.1 (`S2700`), the closure capacity of $\mathrm{Ov}_3(H_{\mathrm{deep}}) \setminus U_{\le T_*}$ is bounded by $|\mathcal{F}_{\mathrm{lo}}^{\max}(T_3)| D_3(T_3) + \sum_{T \in \mathcal{T}_{\mathrm{cov}}} |A_T \cap \Lambda_3|$, which by hypothesis is at most $(1 - \delta)\binom{n}{3}$. Substituting this into $\binom{n}{3} \le |L| D_3(T_*) + h_{\mathrm{Ov}_3(H_{\mathrm{deep}}) \setminus U_{\le T_*}}(3)$ gives $|L| D_3(T_*) \ge \delta\binom{n}{3}$, and $D_3(T_*) = \Theta(\log^3 n)$ yields $\chi(D^n_3) \ge |L| = \Omega_\delta(n^3 / \log^3 n)$. $\blacksquare$

---

## 6. Capped Computational Verification (`S2709`)

We verified all identities and inequalities in §§1–4 via `scripts/r31_21_verify.py` executed under `scripts/run_capped.py`:
```bash
uv run --with numpy python -u scripts/run_capped.py --gib 4 --floor 6 scripts/r31_21_verify.py
```
Output:
```text
[PASS] Verified 1548 flats and 568 3-way intersections (n=7..10).
[PASS] Strictly sharper than S2562 on 3096/3096 (flat, k) pairs; max_ratio_new=1.0000, max_ratio_s2562=0.4390
[run_capped] done, peak RSS 0.00 GiB, exit 0
```
Every single tested flat and 3-way intersection satisfied:
1. Exact equality in the 4-family decomposition of $A \cap \Lambda_3$ (`S2700`) for both $0 \in A$ and $0 \notin A$;
2. Exact equality in the lower-shell witness formulas (`S2701`) for $|A \cap \Lambda_1|$, $|A \cap \Lambda_2|$, and $|(A \cap \Lambda_3)_{\mathrm{free}}|$;
3. The universal RREF information-set bound on $|A_{\mathrm{red}} \cap \Lambda_m|$ for $m = 1, \dots, 5$ and its convolved bound on $|A \cap \Lambda_k|$ for $k = 3, 5$ (`S2702`), which achieved tight ratio `1.0000` and was **strictly sharper than `S2562` on 3096 out of 3096 (`100%`) of tested `(flat, k)` pairs**;
4. The distance-$\ge 3$ quotient code weight-3 bound $|\bar{A} \cap \Lambda_3| \le D_2(d_{\mathrm{code}}(A)) - \mathbf{1}_{0 \in A}$ (`S2703`);
5. The exact 3-way meet laws $C_0(A_{123}) = \bigcap_{r=1}^3 C_0(A_{l_r})$ and $E_{\mathrm{swap}}(A_{123}) = \bigcap_{r=1}^3 E_{\mathrm{swap}}(A_{l_r})$ (`S2704`).

---

## 7. Summary of Proposed Cards (`attacks/round31-argon/cards-21/`)

| Card ID | Kind | Status | Priority | Title |
|---|---|---|---|---|
| `S2700` | `theorem` | `proved` | `high` | Exact four-family Cartesian weight-3 decomposition of affine flats meeting the third Dicke layer |
| `S2701` | `lemma` | `proved` | `high` | Lower-shell outside-layer witness identities for free-touching weight-3 and weight-k flat sections |
| `S2702` | `theorem` | `proved` | `high` | Universal RREF information-set layer bound on reduced flats and sharpened decoupled split bound for all k |
| `S2703` | `lemma` | `proved` | `high` | Exact weight-3 codeword bound for distance-3 linear codes and affine cosets |
| `S2704` | `lemma` | `proved` | `high` | Three-way intersection swap-graph, lower-shell, and column-class meet law on A_123 |
| `S2705` | `theorem` | `proved` | `high` | Three-way intersection weight-3 coverage bound and four-family splitting of Ov_3(H_deep) at k = 3 |
| `S2706` | `theorem` | `proved` | `high` | Free-cone and even-swap subcube outside-layer Kraft sum rules on high-deep flats and intersections |
| `S2707` | `theorem` | `proved` | `high` | Two-scale pair-web slicing at k = 3 and k = 5 with sharpened RREF reduced-flat bounds |
| `S2708` | `theorem` | `proved` | `high` | Conditional cubic Dicke rank lower bound at k = 3 via four-family three-way intersection control |
| `S2709` | `computation` | `proved` | `normal` | Exact numerical verification of four-family weight-3 decomposition, RREF reduced-flat bound, and 3-way meet law |
