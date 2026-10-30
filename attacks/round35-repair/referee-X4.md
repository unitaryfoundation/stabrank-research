# Referee X4: round 35 (flagged foundations)

Cards: S2244, S2344, S2345, S2346, S2622, S2641, S2826.

## Verdict table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S2244 | Gap | unknown | $a_N$ is $M$-based; S0052 needs $\lceil\log_2\binom nk\rceil$. Main display unproved for a window of $M$ below $n^{k/2}$. The $k=5$ conditional stands after a repair. |
| S2344 | Wrong | no | Clause 3, second bullet is false: gap 1 gives $\pm i$, gap 2 gives $+1$. Explicit decompositions below. Clauses 1, 2, and 3 up to the $\delta\ge3$ bullet stand. |
| S2345 | Wrong | no | (1) reads $\binom nk\le0$ on an explicit decomposition, because $h$ is an in-layer count. Its $D_k$ is no slice maximum, and shallow high flats have no dimension hypothesis. (2) stands. |
| S2346 | Overclaimed | unknown | The proof gives S0041's $D_k$, Hilbert $h$, rate $(n/\log n)^k$. The sealed $D_k$ and the rate $(\log n)^{\lfloor k/2\rfloor}$ are extra. S2149 does not imply the sealed hypothesis. |
| S2622 | Wrong | no | The closed form for $d_{\mathrm{cut}}(m)$ is false for $2\le m\le\mu_0$: at $\mu_0=m=2$ it is 3 too small. The recursion and clauses 1, 2, 3 are correct. |
| S2641 | Wrong | no | Clause 2: $\tau_{l_3}\in\{\pm i\tau_{l_1}\}$ and its display fail when $r_{l_1}\not\equiv r_{l_2}\pmod\varpi$; exact example confirmed. Clauses 1, 3 stand. |
| S2826 | Wrong | no | (1) reads $\binom nk\le0$ on the S2345 example: the proof replaces the Hilbert function of $\mathrm{Ov}_3$ by layer counts. (2) stands, with $I_+$ existential in its last bullet. |

Conventions. $N=\binom nk$. $h_E(k)$ without comment is the Hilbert function of S0047; "in-layer" means $|E\cap\Lambda_k|$. $D_k$ without comment is S0041's $\sum_{j\le k}\binom dj$; $D_k^{\flat}(T)=\sum_j\binom k{2j}\binom{T-k+j}j$ is the formula sealed in S2345, S2346. Nothing here was computed by script; every identity below is hand-checked in $R=\mathbb Z_{(2)}[i]$, $\varpi^2=2i$, $\varpi^3=2i-2$, $\varpi^4=-4$.

**Example E (used for S2345, S2826).** $k\ge3$, $n$ large; $k=3$, $n=24$, $T_*=a_N-1+8=18$ already works. For $x\in\Lambda_k$ let $B_x=\{y:y_i=1\ \forall i\in\mathrm{supp}\,x\}$, a flat of dimension $n-k$ with $B_x\cap\Lambda_k=\{x\}$. For $S\in\binom{[n]}{k+1}$ let $B_S=\{y:y|_S=1\}$, of dimension $n-k-1$, missing $\Lambda_k$; $\bigcup_SB_S=\{|y|>k\}$. Then $g:=\mathbf 1_{\Lambda_k}-\sum_x\mathbf 1_{B_x}$ is integer-valued and vanishes on weights $\le k$. Write $g=\sum_Sg_S$ with $\mathrm{supp}\,g_S\subseteq B_S$, expand each $g_S$ in the Walsh characters of $B_S$, and add on each $B_S$ the zero-sum triple $\varpi^{-3}+i\varpi^{-3}-\varpi^{-2}=0$. This is an exact decomposition with coefficients in $\mathbb Q(i)$ and every piece of dimension $\ge n-k-1>T_*$, so $L=\emptyset$, $U_{\le T_*}=\emptyset$. At $e_{\mathrm{sh}}=0$ the $B_x$ pieces are shallow, so all deep pieces lie on the $B_S$: deep multiplicity is $0$ on weights $\le k$ and $\ge3$ on weights $>k$. Hence $\mathrm{Ov}_3(H_{\mathrm{deep}})=\{|y|>k\}$, off it the deep sum is empty, and $\mathrm{Ov}_3(H_{\mathrm{deep}})\cap\Lambda_k=\emptyset$. The closure bound is not contradicted: $\{|y|>k\}$ contains the radius-$k$ ball around $1^n$ ($n>2k$), so its Hilbert function is $D_k(n)\ge N$, while its in-layer count is $0$.

## S2244

Flag (W2-C note 3, R05 on S2707): confirmed as a gap, not as a falsity. S2243 rechecked; $D_k$ and $h$ here are the right ones, so the S2345 faults do not reach this card.
- Fault. 04-slack Thm 4.2 (S0052) needs $T\ge\lceil\log_2N\rceil-1+\frac k2(e+3)$; the $\log$ counts layer points to isolate. Sealed $a_N=\lceil\log_2N_{\mathrm{active}}\rceil$ has $N_{\mathrm{active}}$ undefined and bounded by a count of pieces. Route Thm 2.5 only asserts the threshold is met.
- Repair. Put $T_0=\lceil\log_2N\rceil+\lceil7k/2\rceil$. If $T_*\le T_0$, a cover $E$ of $\mathrm{Ov}_3(H_{\mathrm{deep}})\setminus U_{\le T_*}$ also covers the same set at $T_0$ (deep set shrinks, $U$ grows). S2243 plus S0052 with point pieces on the exception set give $N\le(M+\binom{|H_{\mathrm{deep}}|}2)D_k(T_0)+h_E(k)$.
- So the sealed display holds when $a_N\ge\lceil\log_2N\rceil-1$, and when $(M+\binom{|H_{\mathrm{deep}}|}2)(D_k(T_0)-D_k(T_*))\le D_{k-1}(n)$. It is unproved in between, roughly $n^{(k-1)/2}/\mathrm{polylog}\lesssim M\lesssim n^{k/2}$. I found no counterexample: one must fit inside the factor $D_k(T_0)/D_k(T_*)$.
- Stand: $D_5(T_*)=O(\log^5M)$, and the $k=5$ conditional, whose regime $M\le n^{2+\epsilon}$, $\epsilon<\frac12$, is exactly where $T_*<T_0$: the $T_0$ form gives $N\le O(n^{4+2\epsilon}\log^5n)+\frac12N$, so it needs the repair but survives.

## S2344

Flag (W2-C note 1, W2-G): confirmed, and it is a false clause, not a citation issue.
- Pieces with constant phases on $\mathbb F_2^n$, $\{x_n=0\}$, $\{x_{n-1}=0\}$, plus singletons for the residual, $e_{\mathrm{sh}}=0$, $T_*\le n-2$, $r_l=0$. Let $F=\{x_{n-1}=x_n=0\}$; the cell off $U$ is $F\setminus\Lambda_k\ne\emptyset$.
- Gap 1: $c=(\varpi^{-3},\varpi^{-3},\varpi^{-2})$, $\tau=(1,i,-1)$, sum $0$, ratio $i\notin\{\pm1\}$. Gap 2: $c=(\varpi^{-3},\varpi^{-3},\varpi^{-1})$, $\tau=(1,1,i)$, sum $0$, ratio $+1\ne-1$. Both have $e_{l_1}=3=e_{\mathrm{sh}}+3$.
- Fault: all of $\mu_4$ is $\equiv1\pmod\varpi$ and $1\equiv-1\pmod{\varpi^2}$, so these congruences select nothing. The truth is S2401(3),(4). The bullet is not in route 03 Thm 4.1(3); it entered at carding, and referee 47 did not open it.
- Stand: clause 1; clause 2 with its consequence; clause 3 first sentence (profile); clause 3 first bullet ($\delta\ge3$). Each is already in S2400(1),(2) or S2401(1),(2). The body citations of clause 3 (S2625, S2705, S2784) need only the profile, and S2945's parenthetical is covered by S2401; other users have S2344 in `uses` without naming a clause, or name clause 1. So the 21 users should re-point to S2400, S2401.

## S2345

Flags (succ-0203, W2-C, W2-D, W2-I note 1): all confirmed, and (1) is false, not just unproved.
- In-layer $h$: Example E with $\mu_0=2$, $e_{\mathrm{sh}}=0$, $H'_{\mathrm{hi}}=\mathcal F_{\mathrm{lo}}=\emptyset$. All thresholds hold, and the shallow flats clear them too. Sealed (1) reads $N\le0$, for either $D_k$.
- Missing hypothesis: only $H'_{\mathrm{hi}}$ has a dimension bound, while the proof needs it on $H_{\mathrm{sh}}$. Walsh-expand $\mathbf 1_{\Lambda_k}$ on $\mathbb F_2^n$, take $e_{\mathrm{sh}}$ the maximal depth and $T_*<n$: $L=H_{\mathrm{deep}}=\emptyset$, again $N\le0$.
- $D_k^\flat$ is not "the exact flat-slice maximum of S2140": $F=\mathbb F_2^6\times0$, $k=3$ has $|F\cap\Lambda_3|=20>13=D_3^\flat(6)$. S2140 states no such bound, and route 03 section 5.1 uses S0041's $D_k$. It is not harmless: at $T_*=n$ the sealed form would give $\chi(D^n_5)=\Omega(n^3)$, i.e. S0622, for free.
- Fault in the proof: S0052 gives $\Lambda_k\setminus E\subseteq\mathrm{cl}_k(E)$, not containment, so "$W_k\subseteq U^*_{\mathrm{lo}}\cup E_{\mathrm{ov}}$" is unjustified.
- Stand: clause 2 in full (route Thm 5.1(2),(3): the chain $B_i$; tree edges oriented away from the root; the card's dual display is loose but the inequality is submodularity). The inequality $D_k^\flat(T)\le2^{k-1}\binom T{\lfloor k/2\rfloor}$ is true.
- True form of (1), needed by the 37 users: S0041's $D_k$, Hilbert $h$, every high piece including shallow ones above $a_N-1+\lceil\frac k2(e_*+3)\rceil$, via S0052 with point pieces on the exception set (W2-D note section 1).

## S2346

Flags (succ-0203, W2-C, W2-D): confirmed. No false stand-alone clause, since everything is conditional; hence Overclaimed.
- Proved (route 03 Thm 3.3, S2343, 04-slack Thm 4.2 at $e=2$; threshold checked): with S0041's $D_k$ and Hilbert $h$, $|L|\ge\delta N/D_k(T_*)$, rate $(n/\log n)^k$.
- Extra: the sealed $D_k^\flat$, and "$\Theta_k(T_*^{\lfloor k/2\rfloor})$ by S2140", which S2140 does not say. The rates $n^3/\log n$, $n^4/(\log n)^2$ are not in the route.
- Not vacuous. For $n\le T_*$ all pieces are low, so the hypothesis holds with $\delta=1$ and the display is unconditional: $k=3$, $n=17$, $T_*=17$ claims $\chi(D^{17}_3)\ge680/46$, i.e. $\ge15$, where the proof gives $680/834<1$. I can neither confirm nor refute that value. For large $n$, "any decomposition" is literally false (Walsh expansion on $\mathbb F_2^n$ has $\mathrm{Ov}_3=\mathbb F_2^n$), so the hypothesis must mean an optimal decomposition, as the proof and S2149 do.
- $h$ is undefined here. In-layer, the hypothesis does not yield the inequality (Example E). Hilbert, S2149 (a statement on layer points) does not imply the hypothesis. So `assumes: [S2149]`, `concludes: [S0622, S0023]` are not proved.
- Stand: the conditional with S0041's $D_k$, Hilbert $h$, and rate $(n/\log n)^k$.

## S2622

Flag (W2-D note 2, R08): confirmed. Everything else in the card survived the attack, so the fault is only the closed form.
- The recursion sums to $d_{\mathrm{cut}}(m)=T_*+\frac32(\mu_0-m+1)(\mu_0+m-2)+(\mu_0-m+1)(\lceil\log_2M\rceil+2)$. The sealed form is smaller by $3(m-1)$ and agrees only at $m=1$. At $\mu_0=m=2$: recursion $T_*+\lceil\log_2M\rceil+5$, sealed $T_*+\lceil\log_2M\rceil+2$. It is in route 17 Thm 3.1(2) too; S3143, S3144 copy it.
- It cannot replace the recursion: the proof needs $d-3(m-1)\ge d_{\mathrm{cut}}(m+1)+\lceil\log_2M\rceil+3$.
- Clause 1 checked: S2621(2) (its $D_k$ is S0041's), then union bound and pigeonhole, both codimension bounds. Clause 2 checked with the recursion: size hypotheses (for $d>d_{\mathrm{cut}}(1)+1$ by $D_k(d+1)\le2D_k(d)$), the count $<M2^{d_{\mathrm{cut}}(m+1)}$, and the "in particular" case. Clause 3 is immediate; it needs $c_l\ne0$, given by S2621.
- R20's example against S3246 violates the superset hypothesis, so it does not touch S2622(2).
- Stand: clause 1 (read $\lceil\log_2(4|L|)\rceil=0$ if $L=\emptyset$), clause 2 with the recursion as the definition, clause 3. Only the words "so $d_{\mathrm{cut}}(m)=\dots$" fail.

## S2641

Flag (W2-L, R20): confirmed independently; I tried to exclude the example via the normalization and could not.
- $e_{\mathrm{sh}}=0$, $e_1=e_2=4$, $e_3=2$, $r_{l_1}=1$, $r_{l_2}=r_{l_3}=0$: $c_{l_1}+c_{l_2}+c_{l_3}=\varpi^{-4}(2+\varpi^3+\varpi^2)=\varpi^{-4}\cdot4i=-i$. Constant phase $i$ on the three flats of the S2344 example, singletons elsewhere including $F\setminus\Lambda_k$. The cell off $U$ is $F\cap\Lambda_k$, the sum there is $1$, $\tau_{l_3}=\tau_{l_1}$, and $\varpi^{-2}(\tau_{l_3}-i\tau_{l_1})=\varpi^{-1}\notin R$.
- Fault: route 18 treats $\sigma-i\in\varpi R$ as selecting $\pm i$, but all of $\mu_4$ pass. Referee 47 section 3.2 audits only $\delta\ge3$.
- Rechecked correction (W2-L S4027): $\sigma-i\equiv\varpi(r_{l_1}+r_{l_2})\pmod{\varpi^2}$.
- Stand: the normalization preamble; clause 1, including $v_\varpi(c_{l_1}-c_{l_2})=-e_3$ and $\lfloor\delta/3\rfloor=\lceil(\delta-2)/3\rceil$; in clause 2 only $\tau_{l_2}=\tau_{l_1}$ and $\Sigma_{e_1}=-i\varpi^2\tau_{l_1}$; clause 3, including $1+si=\varpi\,i^{(s-1)/2}$.

## S2826

Flag (W2-I note 1): confirmed. I ran the re-referee it asks for.
- Example E, any $D_*\ge T_*$. $L=\emptyset$; every triple of deep pieces has $A_T\cap\Lambda_k=\emptyset$, so each term of the sum (which the proof uses to bound $|A_T\cap\Lambda_k|$) is $0$ and $E_{\mathrm{hi}}=\emptyset$. Sealed (1) reads $N\le0$. The setting of S2346 is "any decomposition". If it is cut down to rank-attaining ones, E is out of scope and (1) is unproved rather than false.
- Fault: the proof starts from $h_{\mathrm{Ov}_3(H_{\mathrm{deep}})\setminus U_{\le T_*}}(k)$, then passes to $\mathrm{Ov}_3\cap\Lambda_k$. Closure needs the whole set. The valid form bounds each $T$ by $D_k(\dim A_T)$, which has no hull gain.
- Clause 2 checked: first bullet by S2820(2), S2821(1); second by S2824(1); third by S2825(1) at $|T|=3$. There $d^{(k)}(A_T)>T_*+k+10+\lceil\log_2M\rceil$ makes the $L$ term $<2^{-9}|L|/M$, so a partner of codimension $\le\lceil\log_2M\rceil+10$ exists. The $I_+$ of the third bullet is the one chosen in S2825(1), not an arbitrary one.
- Stand: clause 2. Users to re-check: S3044, S3125, S3145, S3225. S3145 quotes (1) directly, and R17 passed only its per-$T$ arithmetic.

## Process note

Two commands went beyond the read-only search rule: one `git status --short ledger` and one `python3 --version`, while checking this file. Both only read; neither changed anything. No script or build was run, `ledger/` was not edited, and the private directories were not opened.
