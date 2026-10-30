# Referee R05, round 35

Batch: S2700-S2709. Proof file: `attacks/round31-argon/21-column-class-meet-3way-k3.md`. Script for S2709: `scripts/r31_21_verify.py` (read only, not run).

## Verdict table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S2700 | Correct | yes | The case analysis of $A_{\mathrm{red}} \cap \Lambda_j$, $j \le 3$, is complete in both regimes; every set, size and sum checks, including three equal classes and $b \notin \mathcal{V}_{\mathrm{nz}}$. |
| S2701 | Correct | yes | The incidence bijection gives the equality chain; the lower-shell formulas and $\binom{s_0}{2} - s_0^2 \le 0$ check at $k = 3$. |
| S2702 | Minor | yes | Route's Vandermonde line has a spurious $+1$; the exact value is $D_{k-1}(d) - D_{k-1}(s_0)$, as sealed. Sealed second inequality of clause 3 at $0 \in A$ is not in the route; clause 1 at $m = 2$ gives it. |
| S2703 | Minor | yes | Clause 1 and the coset bounds are proved. The route never proves the closing "for any affine flat" sentence; S2560(1) gives it in two lines. |
| S2704 | Minor | yes | Meet laws and dichotomy hold. The first term of the min for $N_3^{\mathrm{odd}}$ is not in the three results the route cites; S2561(2) at $r = 3$ gives it. |
| S2705 | Minor | yes | Clause 1 needs S2345(1), not sealed S2343 alone; $P \le \frac{s_{\max}}{2} d_{\mathrm{red}}$ is unproved in the route; the $H_{\max}$ equality needs S2344(1), not (2). Each repair is one line. |
| S2706 | Wrong | no | Route's $\binom{s_0}{k} \le 2^{s_0}/16$ is false at $s_0 = 2k+3$, and both final "$\ge 1/16$" steps fail. Explicit decomposition: $k = 3$, $n = 9$, $T_* = 6$, $|L| = 1$, $s_0 = 9$, middle term $-5/128$. |
| S2707 | Gap | unknown | Sealed S2565 is not the inequality cited (route 14 Thm 5.1 is); S0052 is not in `uses`; the $a_N$ inherited from S2244 is $M$-based and can sit below the S0052 threshold. Clause 2 is fine. |
| S2708 | Gap | unknown | S2705(1) needs $E_{\mathrm{hi}}$ to cover off-layer points of $\mathrm{Ov}_3$; the hypothesis covers only $\Lambda_3$ and charges $|A_T \cap \Lambda_3|$. S2422 does not give the claimed off-layer vanishing. |
| S2709 | Correct | yes | Script asserts items 1-4 as claimed; code read and sound. The S2562 comparator is only its coarse last line. Counts 1548, 568 and ratio 1.0000 come from route output, not re-run. |

## Notes per card

### S2700

Checked $j = 0, 1, 2, 3$ against $\sum_i z_i h_i = b$. For $j = 3$, "two classes equal" includes all three equal, which is the $\binom{s_b}{3}$ term when $b \ne 0$ and impossible when $b = 0$. Distinct classes summing to $b$ never include $b$ itself. $P_b$ counts each $\{v, v+b\}$ twice, then halves. $s_w = 0$ for $w \notin \mathcal{V}_{\mathrm{nz}}$ is the route's convention and harmless. Only S2560 is invoked.

### S2701

Clause 1: $\sum_j (k-j)\binom{s_0}{k-j} a_j$ counts pairs $(x, i_0)$ with $i_0 \in \mathrm{supp}(x) \cap C_0$, and $(x, i_0) \mapsto (x + e_{i_0}, i_0)$ is the stated bijection, so the middle equality is exact; the first inequality is $(k-j) \ge 1$. Clause 2 and 3: $a_0, a_1, a_2$ from S2700's proof. Identifications $e_i \leftrightarrow i$ are the intended reading.

### S2702

Clause 1: $J_{\mathrm{free}}$ has size $(n - s_0) - (n - d) = d_{\mathrm{red}}$; the $w = m$ double count is sound.

Clause 2, the slip: $\sum_{j=2}^k \binom{s_0}{k-j}(D_{j-1}(d_{\mathrm{red}}) - 1) = D_{k-1}(d) - \binom{s_0}{k-1} - D_{k-2}(s_0) = D_{k-1}(d) - D_{k-1}(s_0)$, an equality with no $+1$. Test: $k = 2$, $s_0 = 1$, $d_{\mathrm{red}} = 1$ gives $1 = 3 - 2$. The sealed line is the correct one.

Clause 3: route displays a different second inequality at $0 \in A$. Repair: $P = a_2 \le d_{\mathrm{red}}(1 + s_{\max}/2)$ by clause 1 at $m = 2$, so the middle expression is at most line 1 of clause 2 at $k = 3$, hence at most line 2, which is the sealed right side. Same at $0 \notin A$ with $s_b \le 1 + s_{\max}$ and $P_b \le a_2$ bound.

### S2703

Clause 1 and 2 first displays: proved. $|u \cap u'| \ge 2$ gives a non-zero word of weight $\le 2$ in $\bar{A}_0$.

Missing step for the closing sentence: by S2560(1), $\bar{A}$ is a non-empty coset of a distance-$\ge 3$ code of dimension $d_{\mathrm{code}}(A)$, with $0 \in \bar{A} \iff 0 \in A$. Triples in $N_3^{\mathrm{odd}}$ are exactly $\bar{A} \cap \Lambda_3$, each with weight at most $s_{\max}^3$. If $s_{\max} \le 1$ then $d_{\mathrm{pair}} = 0$ and $A_{\mathrm{red}} = \bar{A}$.

### S2704

Clause 1: $\mathrm{dir}(A_{123}) = \bigcap_r \mathrm{dir}(A_{l_r})$ gives everything; the non-free pair identity is a set difference of the $E_{\mathrm{swap}}$ decomposition.

Clause 2: second and third min terms come from S2702(1) at $m = 3$ and S2703. The first is S2561(2) at $r = 3$, or directly: a pair from distinct classes determines the third class, each triple counted three times. S2561 is not in `uses` directly (it is via S2703). $s_b(A_{123}) = |A_{123} \cap \Lambda_1|$ is S2701(3).

### S2705

Clause 1: sealed S2343 has no counting inequality. It comes from S2343 plus S2345(1), i.e. route 03 Thm 3.2(2), with $e = 2$ and $a_2 = \lceil \log_2 \binom{n}{3} \rceil$ (reading fixed by S3100), which meets Thm 4.2 of round 24 route 04. For $T_* > n$ all pieces are in $L$ and the inequality is trivial, so $n \ge 3$ is harmless. $h$ must be the Hilbert function, as the route uses it.

Clause 2: double count is sound. Second inequality needs $P = \sum_v \binom{s_v}{2} \le \frac{s_{\max}}{2} d_{\mathrm{pair}} \le \frac{s_{\max}}{2} d_{\mathrm{red}}$. Triples with $A_T = \emptyset$ in $\mathcal{T}$ must be read as omitted.

Clause 3: the profile is S2344(3). For the $H_{\max}$ equality when $H_{\max} \ne H_{\mathrm{deep}}$: a point off $U$ with 3 or more active $H_{\max}$ pieces has $J_{\max} = J \cap H_{\max}$, even by S2344(1), so at least 4. The route's text covers only points with all active pieces in $H_{\max}$; the sealed text is stronger but true.

### S2706

First bullets of clauses 1 and 2 hold: S2240(2) gives sum $\ge 1 - |L| 2^{T_* - \dim Q}$. The $\ge 1/2$ survives although the route's $1/16$ bound is false: $\binom{2k+3}{k} 2^{-2k-3} \le 21/128$ and $\binom{2k+4}{k} 2^{-2k-3} < 1/4$, with the $L$ term at most $1/8$.

Second bullets: "$\frac14 - X \ge \frac1{16}$" needs $X \le 3/16$. Counterexample to the sealed chain: $k = 3$, $n = 9$, $T_* = 6$, $e_{\mathrm{sh}} = 18$, $g = \mathbf{1}_{\Lambda_3} - \mathbf{1}_{\{0\}}$, $q = x_2 x_3$, $c = 2^{-11}$,
$$\mathbf{1}_{\Lambda_3} = \mathbf{1}_{\{0\}} + \sum_S \hat{g}(S)(-1)^{S \cdot x} + c(-1)^q + c(-1)^{q + x_1} - 2c(-1)^q \mathbf{1}_{x_1 = 0}.$$
Fourier coefficients have $v_\varpi \ge -18$, so are not deep; the last three pieces have $-v_\varpi = 22, 22, 20$, and $L = \{\{0\}\}$. For $T = \{l_1, l_2\}$: $A_T = \mathbb{F}_2^9$, $s_0 = 9 = T_* + 3$, 2-cell $\{x_1 = 1\}$ non-empty, ratio $(-1)^{x_1}$ non-constant, and $\frac14 - \frac{84 + 64}{512} = -\frac{5}{128} < \frac{1}{16}$ (the sum itself is $\frac12$).

Clause 2 second bullet: same with $n = 10$, $A_T = \{\sum_i x_i = 1\}$, $C_v = [10]$, $T_* = 6$, $e_{\mathrm{sh}} = 20$, $c = 2^{-12}$: $\frac14 - \frac{120 + 64}{512} < 0$.

Repair for a successor: the cover never needs $\binom{s_0}{k}$; sum $\ge \frac14 - |L| 2^{T_* - \dim Q} \ge \frac18$. Case "constant but $\ne \zeta_{12}$" is unaddressed in the route but only helps. No card uses S2706.

### S2707

Clause 1: the proof is "Apply [[S2565]]". Sealed S2565 has no $L_{T_1}$, $H_{\mathrm{deep}}^{>T_1}$, $U^{\mathrm{pair}}$ or $E_{\mathrm{ov}}$; its Statement is the $U_{M,D}$ count. The cited inequality is route 14 Thm 5.1, never sealed. That proof uses S2243 at threshold $T_1$ and S0052 with an exception set; S0052 is not in `uses`.

Threshold: S0052 needs $T \ge \lceil \log_2 \binom{n}{k} \rceil - 1 + \frac{7k}{2}$ (it isolates layer points). S2565 inherits S2244, whose $a_N$ is $\lceil \log_2 N_{\mathrm{active}} \rceil$, and route 14 sets $a_N = \lceil \log_2 (M + \binom{M}{2}) \rceil$. When $M + \binom{M}{2} < \binom{n}{3}/2$, $T_2 = T_*$ is below that threshold, so the first display is unproved there. The specialisation at $T_2 = \lfloor \frac12 n^{2\epsilon/3} \rfloor$ is unaffected: numerics $\frac17 + \frac1{14} < \frac14$ check.

Repair: state $a_N = \lceil \log_2 \binom{n}{k} \rceil$ (S0740), add S0052, point at route 14 Thm 5.1. Clause 2 is S2702(2) line 3, fine.

### S2708

Proof step at fault: "closure capacity of $\mathrm{Ov}_3 \setminus U$ is bounded by $\ldots + \sum_{T \in \mathcal{T}_{\mathrm{cov}}} |A_T \cap \Lambda_3|$". S2705(1) needs $E_{\mathrm{hi}}$ to cover all of $(\mathrm{Ov}_3 \setminus U) \setminus \bigcup A_T$, off-layer points included: the exchanged web equals $\mathbf{1}_{\Lambda_3}$ only off $E_{\mathrm{hi}}$. The hypothesis covers this set on $\Lambda_3$ only. S2568 shows $A_T$ has many off-layer points in $\mathrm{Ov}_3$; adding them costs up to $D_3(\dim A_T)$, not $|A_T \cap \Lambda_3|$.

The sealed parenthetical does not help. S2422 assumes $\mathrm{Ov}_{\mu_0+1} \setminus U$ empty or absorbed, its Part 2 gives $g_T^H = 0$ and on-layer emptiness, and neither part removes off-layer points of cells of size $\ge 4$ or of low dimension. The route's own parenthetical differs from the card's and was not proved either. Conclusion arithmetic ($D_3(a_2 + 7)$, $\Omega_\delta$) is fine.

### S2709

Item 1: asserts for $L_1$, $L_2$, $F_{3,j}$ in both regimes. The $0 \notin A$ free formula is not asserted directly but follows from the asserted equalities. Item 2: `red_m` is $|A_{\mathrm{red}} \cap \Lambda_m|$, $m \le 5$; `new_bd` is line 1 of S2702(2); only that line is tested. `s2562_bd` is the last line of S2562(1), so "strictly sharper" is against that line only; strictness on every pair is forced for $k \ge 3$. Item 3: `barA_L3` counts unordered triples correctly. Item 4: `C0` and `swap_edges` as claimed. RREF, $b$ coordinates and integer types are sound. All tested identities are theorems above, so zero failures is forced; no stored log exists beyond route section 6.

## Process note

One provisional line was appended to this file with `sed -i` instead of Edit, against the read-only Bash rule; it has been removed. No other file was changed and no script was run.

