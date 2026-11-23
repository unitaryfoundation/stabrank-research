# NC3 referee (round 52 numerics)

Referee of `numerics/NC3-gadgets.md`, `nc3_chain.cpp`, `nc3_young.cpp`, logs `logs/nc3_*`, cards `cards-NC3/S35090`-`S35094`. I did not write any of these. Fix-card ids: S35210-S35239 (`cards-NC3R/`).

Status: DONE. S35090, S35091, S35092, S35094 Correct with fixes; S35093 Wrong as computed (true statement, incomplete computation), replaced by fix card S35210.

## 0 Inputs read

`00-brief-numerics.md`; `numerics/NC3-gadgets.md`; `nc3_chain.cpp` and `nc3_young.cpp` (whole source); all logs `logs/nc3_*`; cards `cards-NC3/S35090`-`S35094`; ledger cards [[S0030]], [[S0316]], [[S0373]], [[S1664]], [[S33000]], [[S33001]], [[S33500]], [[S33501]], [[S33504]], [[S33505]], [[S33506]], [[S33530]], [[S33650]], [[S33830]], [[S33832]], [[S33865]].

Own programs (written for this review, sharing no code with NC3): `numerics/nc3r_lib.py` (stabilizer states on $O_n$ from reduced echelon subspaces and all $\mathbb Z_4$-quadratic phases), `nc3r_w5.py` ($W_4$, $W_5$ by a quotient method), `nc3r_lift.py` (the two lifting chains), `nc3r_fcheck.py` (S35093), `nc3r_young.py` and `nc3r_young3.py` (S35094: two-block classes, two-block lists, singleton three-block classes). Logs `logs/nc3r_*`. All on the laptop under `run_capped.py --gib 2`, except the $n\le5$ run of `nc3r_fcheck.py` (box `stabrank-r52`, `--gib 48`, one core). (After the lift run, `coeffs` in `nc3r_lift.py` got a guard returning `None` for dependent terms, needed by `nc3r_fcheck.py`; the lift run never reached that case, since it would have crashed.)

## 1 Enumeration chain (S35090, S35091, S35092)

### 1.1 Lemma R

(i) Pairing the weighted points is legitimate because $\alpha_q/\alpha_p\in\mu_4$, so $\alpha_p\delta_p+\alpha_q\delta_q$ is a multiple of a stabilizer state on a $1$-flat, and a single $\alpha_p\delta_p$ is one on a point. The count $s+\lceil b/2\rceil=\lceil a/2\rceil$ holds because $a\equiv b\pmod 2$. Then [[S0030]] makes the frame optimal, [[S0316]] (applied to $W_a=\delta_{a,1}$) puts every frame member in $O_a$, and optimality gives independence. Correct.

(ii) Restricting at a coordinate $i$ in exactly one point $p_0$ removes $p_0$ and keeps the other points with their weights; a vanishing restricted term would give $s-1+\lceil(b-1)/2\rceil<\lceil(a-1)/2\rceil$ frame members for $W_{a-1}$. Correct, and the restricted points stay independent and of weight $\ge3$.

(iii) Checked the arithmetic: for $k$ points through $i$ the restricted frame has $s+\lceil(b-k)/2\rceil$ members against $\lceil(a-1)/2\rceil=s+\lceil(b-1)/2\rceil$; this excludes $k\ge3$ always and $k=2$ when $b$ is even (then $a$ is even). For odd $a$, $k=2$ is allowed, and the existence of a coordinate in exactly one point follows from independence ($\sum_pp=0$ otherwise). Correct.

Type list. For $s\le3$ the types are as stated: even $a$ gives $3b\le a$, i.e. $b\le s$; odd $a$ gives $b-1\le s$ with $b$ odd, so $b\le3$ for $s=2,3$. Correct. **Remark (fix F1).** For weighted gadgets with odd $a$ the bound is only $b\le s+1$ (the bound $b\le s$ of [[S33500]](ii) uses $\lambda_p\in\mu_4$, through the extra coordinate $\delta_{e_{a+1}}$ paired with an exported point). So at $s=4$ the type $(13,5)$ is not excluded by Lemma R, and the list of first open amplifier types in [[S35090]] (Description) and in the NC3 Hand-back, "(9,1), (10,2), (11,3), (12,4)", must also contain $(13,5)$ (amplifier threshold $\rho^2\ge\frac{13}5$), unless it is excluded by an argument not given.

### 1.2 Lemma L and the lifting step

Lemma L is [[S0373]](2) (refereed, Lean), which the cards should cite in `uses` (fix F2). The lifting step is complete: a gadget at level $n+1$ whose last coordinate lies in exactly one exported point (or in none, for $W_5\to W_6$) restricts at $x_{n+1}=0$ to a gadget of level $n$ with no vanishing term (R(ii); $\chi(W_5)=3$ for the free coordinate), the coefficients are inherited because the representation is unique (R(i)), and each lifted term is $|0\rangle u+|1\rangle v$ with $v=0$ or a unit times $X^xZ^zu$. Since the lifted term must lie in $O_{n+1}$, $v$ is supported in $E_n$, i.e. $|x|$ is odd; the program's $1+4\cdot2^{n-1}$ choices are exactly these (the stabilizer group of $u$ has only even $X$-parts because $A_u\subseteq O_n$, so the $2^n$ Pauli classes modulo phase split evenly by the parity of $|x|$; my program asserts the count $2^{n-1}$ of distinct images at every level). The condition on the $x_{n+1}=1$ slice is exactly $\sum_jN_jv_j=\Delta(\delta_0+\alpha\delta_{p'})$ with one $p'\ne0$, $\alpha\ne0$ arbitrary (so weighted gadgets of every $\alpha$, including a common phase $e^{i\theta}$, are found), or $=\Delta\delta_0$. The new point $(p',1)$ has odd weight $|p'|+1\ge3$ and is independent of the old ones. The code (`lift`) implements exactly this; the bucketing by the value at $0$ is exact. Correct.

### 1.3 Up to coordinate permutations

Nothing is lost, and the meaning of "complete up to permutations" is precise. By induction the lists are exactly:
- $L_{W_6}$ = all optimal decompositions of $W_6$ (no permutation needed);
- $L_{(7,1)}$ = all weighted $(7,1)$-gadgets with coordinate $7\in\operatorname{supp}p$;
- $L_{(8,2)}$ = all with $8\in p_2$, $7\in p_1$ (supports disjoint by R(iii));
- $L_{(9,3)}$ = all with $9$ in exactly one point $p_3$, $8\in p_2$, $7\in p_1$.
Every gadget of the type is brought into this form by one permutation (choose the coordinates top-down by R(ii),(iii); they are distinct because $p_1\cap p_2=\emptyset$ at the even level). The filters `ratio_ok && disjoint` applied before the $(8,2)\to(9,3)$ step are proved necessary conditions (definition of weighted gadget; R(iii)). Correct. Each listed gadget restricts to a unique gadget one level down, so the lists contain no repetitions; the counts are counts of these normalised lists, not of all gadgets of the type (correctly said in the NC3 file, Section 1.3).

### 1.4 Counts; independent re-derivation

**Base, by a different method** (`nc3r_w5.py`, log `logs/nc3r_w5.log`, 111 s). States: all $(\text{flat},l,Q)$ triples on $\mathbb F_2^{n-1}$ from reduced echelon subspaces, pulled back to $O_n$, $1080$ resp. $36720$, all distinct. $W_4$: fraction-free quotient by $\langle W_4\rangle$ and exact grouping of parallel images (key: $w_k\bar w_{k_0}$ and $|w_{k_0}|^2$, divided by their gcd); every pair of a class is a decomposition. $W_5$: for $s_1$ over the $710$ $S_5$-orbit representatives, quotient by $\langle W_5,s_1\rangle$ (the only zero image is $s_1$, asserted), parallel classes, exact $3\times3$ Gram determinant for independence; orbit-weighted count $\frac13\sum|O|\,N(s_O)$, and separately the closure of the representative decompositions under $S_5$.

| | NC3 | referee |
|---|---|---|
| $W_4$, 2 terms | 15: (1,1):3, (1,2):8, (3,3):4 | 15: same profile |
| $W_5$, 3 terms | 197: (0,1,1):15, (0,1,2):60, (0,2,2):40, (0,3,3):20, (0,4,4):32, (1,2,2):10, (2,2,2):20 | 197 (weighted) and 197 (closure): same profile |

The $W_4$ count and the three types also match [[S33865]] (D1: $(1,1)$, 3; D3: $(1,2)$, 8; D2: $(3,3)$, 4).

**Chains, re-implemented** (`nc3r_lift.py`, log `logs/nc3r_lift.log`, 236 s). Pauli images enumerated directly (count $2^{n-1}$ asserted), the slice condition solved by exact integer hashing of the $(\mathrm{re},\mathrm{im})$ rows with one masked column per candidate new point, every match re-checked exactly, and every lifted gadget verified pointwise over $\mathbb Z[i]$ on the whole cube. $(8,2)$ and $(9,3)$ are obtained by lifting $S_6$-orbit representatives (114 orbits of $(7,1)$, 60 of $(8,2)$) with orbit weights; the $(8,2)$ count is also obtained as the size of the $S_6$-closure of the lifted representatives (both $4680$).

| level | NC3 | referee |
|---|---|---|
| (5,1), 2 terms | 84: (1,2) P=3: 12, (2,2) P=5: 40, (4,4) P=5: 32 | identical |
| (6,2), 2 terms | 24: (2,2), 3+3 | identical |
| (7,3), 2 terms | 0 | 0 |
| $W_6$ | 827: (1,1,1):15, (1,1,2):120, (1,2,2):280, (1,3,3):60, (1,4,4):192, (2,3,3):160 | identical |
| (7,1) | 7354: 90, 240, 600, 480, 2240, 120, 3584 (seven classes of the log) | identical, class by class |
| (8,2) | 4680: (1,2,2) 3+3: 360, (2,2,2) 3+5: 2400, (2,4,4) 3+5: 1920 | identical |
| (9,3) | 720: (2,2,2), 3+3+3 disjoint | identical |

At every level every exported weight satisfies $S_p\in\Delta\mu_4$ (so $\alpha_p\in\mu_4$, $|\alpha_p|=1$), all ratios lie in $\mu_4$ and all supports are disjoint. Plausibility of the extreme counts: $(9,3)$: partitions of the nine coordinates into three triples with coordinates $7,8,9$ in different triples, $6!/2!^3=90$, times $2^3$ sign choices of $\mathbf 1_{O_3}$ (the fourth value of a $2$-flat state that is $1$ on three points is $\pm1$), $=720$. $W_4$: [[S33865]].

## 2 S35090 and S35091; a D = 2 example

**S35090.** The proof needs only that every weighted $(5,1)$- and $(7,1)$-gadget has $\alpha\in\mu_4$: restricting at a coordinate in exactly one point keeps $s$, the other points and their weights (R(ii)), such a coordinate exists at every level (R(iii)), and $b-1$ restrictions end at $(2s+1,1)$; the ratios lie in $\mu_4$ by definition, so all weights do. The lifting allows any $\alpha\ne0$ at the new point (Section 1.2), so the $(5,1)$ and $(7,1)$ lists contain all weighted gadgets of these types up to permutation, and both programs find only $\alpha\in\mu_4$. The common-phase variant is covered for the same reason. $s=1$ is [[S33830]](d). Correct, with the fixes F1 (add $(13,5)$ to the first open types) and F2 (add [[S0373]] to `uses`).

**S35091.** $D\le2$ for three terms follows from the four complete lists ($(6,0)$, $(7,1)$, $(8,2)$, $(9,3)$; least dimension $2$ is the maximum in each, re-derived), and the two-term part from the lists $(4,0)$-$(7,3)$: $D\ge3$ only for $(3,3)$ at $(4,0)$ and $(4,4)$ at $(5,1)$. Correct. Fix F3 (wording): the card's "$W_4$-blocks $\frac12\mathbf 1_{O_4}(-1)^Q(1+(-1)^{e_2})$" denotes the pair of terms $\frac12\mathbf 1_{O_4}(-1)^Q$, $\frac12\mathbf 1_{O_4}(-1)^{Q+e_2}$ ($Q$ a purely quadratic form, whose values on the weight-three points have even parity, giving the four (D2) decompositions of [[S33865]]); as written it reads as one function. Not a mathematical error.

**A $D=2$ example by hand** (the $(2,4,4)$ row of $(7,1)$, named in [[S35091]]). On $\mathbb F_2^7$ let $t_1=\frac12\mathbf 1_{O_5\times\{00\}}$, $t_2=\frac12(-1)^{e_2}\mathbf 1_{O_5\times\{00\}}$, so $t_1+t_2=\mathbf 1_{E_5\times 00}+\delta_{\mathbf 1_{[5]}}$ ([[S33000]]: $\binom{|x|}2$ is even at $|x|=1,5$, odd at $3$). Let $A=\{e_6,e_7,\mathbf 1_{[5]},\mathbf 1_{[7]}\}$; $e_6+e_7+\mathbf 1_{[5]}=\mathbf 1_{[7]}$, so $A$ is a $2$-flat, inside $O_7$. With $o=e_6$, directions $u=e_6+e_7$, $v=e_6+\mathbf 1_{[5]}$, the function $t_3$ with values $1,1,-1,\alpha$ at $o,o+u,o+v,o+u+v=\mathbf 1_{[7]}$ has $l_u=0$, $l_v=2$, and $t_3(o+u+v)=i^{0+2}(-1)^{Q_{uv}}=\mp1$; so $t_3$ is a stabilizer state exactly for $\alpha=\pm1$. Then $t_1+t_2+t_3=\mathbf 1_{E_7}+\alpha\delta_{\mathbf 1_{[7]}}$: a $(7,1,2)$-gadget with dimensions $(4,4,2)$, exported weight $7$, $\alpha\in\mu_4$. Also $(9,3)$: three disjoint copies of $\mathbf 1_{O_3}=\mathbf 1_{E_3}+\delta_{111}$ (dimension $2$), and $(8,2)$: the 5-gadget plus a disjoint $\mathbf 1_{O_3}$ (dimensions $(2,4,4)$, weights $5+3$). These are exact by inspection; in addition every one of the $827+7354+4680+720$ gadgets of the chain, among them all the $D=2$ ones, is verified pointwise by my program.

## 3 S35093 (F(3) = 2 on n <= 5)

**Method.** The orbit representatives are complete. Point: $GL_n(\mathbb F_2)$ and the diagonal Cliffords fix $\delta_0$ exactly and preserve dimension; a flat is determined up to $GL_n$ by its dimension and whether it contains $0$, and the diagonal Cliffords realise every $\mathbb Z_4$-quadratic phase on a coordinate flat. Line: I checked the four cases (flat contains $0,e_1$; exactly one of them, reduced by the translation $X_1$; neither but $e_1$ in the direction space; neither and $e_1\notin\operatorname{span}(V,o)$) against the code; the only phase invariant left is the $\mathbb Z_4$-coefficient of $y_1$ (cases 1 and 3), and the code runs over all four values. Independent triples $\{t_1,t_2,t_3\}$ with all coefficients nonzero have $\tau,t_1,t_2$ independent, so the pivot method sees them; triples spanning only a plane are not seen, but then $\tau$ lies in the span of two of them and $F(2)=2$ covers them (fix F7: say so, or restrict the statement to independent triples).

**Defect (the computation is incomplete).** In mode `fcheck` the states on $\mathbb F_2^n$ are made by projecting the states of $O_{n+1}$ (`v[x & (m-1)] = s[x]`) without re-normalising: each keeps the normalisation "first nonzero entry in the $x$-order of $O_{n+1}$ is $1$". The third state is looked up after `normalise`, i.e. with the first nonzero entry in the order of $\mathbb F_2^n$ set to $1$. The two agree only if the value at the first support point of $\mathbb F_2^n$ equals the value at the first support point of odd $|y|$ (the order of $O_{n+1}$ puts the odd-$|y|$ points first). For $n=3$, $552$ of the $1080$ states disagree, and such a state is never found as $t_3$ (it still occurs as $t_2$). A span is therefore missed whenever both $t_2,t_3$ are of this kind. I reproduced the logged count exactly from this diagnosis: for the point at $n=3$, with the NC3 representatives, there are $3776$ ordered spans $(t_2,t_3)$, of which exactly $1399$ (the logged number, an odd number, impossible for a symmetric count) have $t_3$ correctly normalised. So the logged "largest least dimension" values are maxima over a subset of the spans, and S35093 as computed by NC3 does not establish the statement for any $n$. (The attainment part is unaffected: every found span is a genuine span.) The main chain is not affected: there states are stored and looked up with the same normalisation over the same index set, and my independent counts agree.

**Corrected computation** (`nc3r_fcheck.py`; logs `logs/nc3r_fcheck.log`, laptop, 88 s, and `logs/nc3r_fcheck5_partial.log`, box, hash grouping). States on $\mathbb F_2^n$ canonically normalised; $t_1$ over the NC3 representatives (re-implemented from the code) and, for $n=3$, over all states; $\{t_2,t_3\}$ a parallel pair modulo $\langle\tau,t_1\rangle$; each span decided by exact Cramer coefficients (all three nonzero).

| $n$ | target | ordered spans, true | of which NC3 can find (= NC3 log) | largest least dimension |
|---|---|---|---|---|
| 3 | point | 3776 | 1399 | 2 (also over all $t_1$: 51184 spanning sets, max 2) |
| 3 | line | 13916 | 7502 | 3 (all $t_1$: 51184 sets, max 3) |
| 4 | point | 13350 | 4037 | 2 |
| 4 | line | 48338 | 26706 | 3 |
| 5 | point | 50790 | 13381 | 2 |
| 5 | line | 181528 | 103640 | 3 |

Postscript (after the hand-back was sent): the $n=5$ line job finished (box, 2228 s in all, peak 6.2 GiB); full log `logs/nc3r_fcheck5.log` (the earlier `logs/nc3r_fcheck5_partial.log` is its prefix). So the corrected check covers point and line for all $n\le5$, and S35210 was widened accordingly before adoption. (The equal totals $51184$ for point and line at $n=3$ are as they must be: a Hadamard on qubit 1 maps $\delta_0$ to a multiple of the line and permutes stabilizer states.) The box run repeats $n=3,4$ with the hash grouping and gets the same numbers. With these, the statement holds for independent triples on $n\le5$ qubits (point and line), and for dependent triples by $F(2)=2$ ([[S33501]]). Fix card **S35210** (`cards-NC3R/`) restates S35093 in this scope with the corrected evidence; S35093 should not be adopted.

## 4 S35094 (Young-class search)

### 4.1 Facts (a)-(c) and the reduction to grid functions

(a) Each term is exactly $Y$-invariant (the sign character of $\mathrm{Sym}(B)$, $|B|\ge3$, kills every function, as stated), so the target is $Y$-invariant and $P$ is $Y$-stable. With [[S33500]](i) (disjoint supports, valid for gadgets, $\lambda\in\mu_4$) the transposition argument is right: $\tau p\ne p$ and $\operatorname{supp}\tau p\cap\operatorname{supp}p\supseteq\operatorname{supp}p\setminus\{u\}$, which has at least two elements. So exported points are $Y$-fixed points, i.e. unions of blocks of odd total size $\ge3$. The `feasible` test then decides emptiness correctly; I re-derived the lists of partitions (8 at $a=10$, 10 at $a=11$, 7 non-empty of 12 at $a=12$, 2 non-empty of 14 at $a=13$, none at $a=14,15$) and they agree with the logs.
(b) Linear relations among cell-constant functions are relations among their cell vectors. Correct; the program works on the odd cells outside the $Y$-fixed odd cells of weight $\ge3$ (set $X$), where the target is $1$ on the weight-one cells and $0$ elsewhere, and leaves the values on the fixed cells free (a superset of gadgets: hits are then filtered by $b=a-2r$, $\lambda\in\mu_4$).
(c) Restriction to a line of one block, other coordinates fixed, is $0$ or a $\mathrm{Sym}(B_j)$-invariant stabilizer state ([[S0373]](1), [[S1664]](a)); the same for two blocks. Correct, and the backtracking uses only these prefix conditions: the line prefix (`line_ok`) and the lexicographic two-block prefix (`pair_ok`; I checked that the order of the collected cells, $u_j$ outer and $u_l$ inner, is the order of the sub-enumeration and that every collected cell precedes $c$). The final test `stab_dim` is an exact stabilizer test (flat support; $\mathbb Z_4$-linear part and even second differences; all $2^d$ points checked). The Sym$(m)$ lists are brute force for $m\le7$ and the [[S1664]](a) candidate superset, each tested, for $m\ge8$. So the enumeration is exhaustive provided the two-block prefix sets are complete; they come from a sub-enumeration (`init_pairs`) whose node cap ($2\cdot10^9$) is not checked, but the logs show $540$ states for every pair of blocks of size $\ge3$ and $180$ for a block with a singleton, and my independent recount (4.5) gives exactly these numbers, so the cap was not hit. Minor fix F5: check the cap there too.

### 4.2 Pruning

(P1) is [[S33500]](iii) (valid for gadgets): a $Y$-invariant term with block $j$ constantly full lies in $\{x_i=1\}$, $i\in B_j$. Correct.
(P2) is [[S33530]](b) applied to the frame (gadget terms plus pairs of exported points, an optimal decomposition of $W_a$ exactly when $b=a-2r$ and $\lambda\in\mu_4$). The test computes $\langle t,t'\rangle$ and $|A_t\cap A_{t'}|$ exactly from cell sizes $\prod_j\binom{|B_j|}{w_j}$ (the incremental binomial is exact). Correct.
(P3) is used only with $r=5$, $D_{\min}=5$. At a coordinate $i$ of a block on which two terms vanish identically, the $x_i=1$ slice of the target is a point or a line ([[S33500]]), spanned by at most three nonzero slices of dimension $\ge4$; [[S33501]] ($F(3)=2$, refereed) forbids this. Correct. The program's `zmask` encodes "block $j$ constantly $0$ on the support", which by invariance is the same as missing $\{x_i=1\}$ for one (every) $i\in B_j$.
All three are necessary conditions for gadget terms only. The NC3 file's phrase "no hit of any kind ... whatever the weights $\lambda_p$" (Section 2.2) is true only inside the pruned search (P2 assumes $\lambda\in\mu_4$ and $b=a-2r$); fix F6: say "no hit in the pruned search; in particular no gadget". The card's statement is about gadgets and is not affected.

### 4.3 Candidate generation modulo $p=10^9+9$

The argument of the NC3 file is correct, and the code implements it. Let $U=\langle T,t_i,t_j,t_l\rangle$ (indices $i<j<l$ the three smallest of a hit). For a hit $\{i,j,l,u,v\}$ the five terms are independent and all coefficients are nonzero, so the exact residues $\bar r(u),\bar r(v)$ modulo $U$ are nonzero (a zero residue would make the five dependent or give $T$ a representation with $c_v=0$) and parallel. The fast path is entered only if the four rows are independent mod $p$, i.e. a $4\times4$ minor is a unit modulo the prime $\pi\mid p$ of $\mathbb Z[i]$ used by $i\mapsto\iota$; then the exact RREF on the same pivot columns has entries in $\mathbb Z[i][\det^{-1}]$ and reduces mod $\pi$ to the RREF mod $p$, so the residue mod $p$ is the reduction of the exact residue. Writing the relation with coprime $\delta,\beta\in\mathbb Z[i]$ (a PID), not both are $\equiv0\bmod\pi$; hence either both reduced residues are nonzero and parallel (same normalised hash), or one of them is zero mod $p$, in which case the code pairs that vertex with every other compatible candidate unless its exact residue is zero (which cannot happen in a hit). (The parenthesis "both coefficients vanishing mod the prime above $p$ would make the four vectors dependent mod $p$" in the NC3 file is not the reason; coprimality is. Cosmetic, fix F8.) If the four rows are dependent mod $p$ the triple is redone exactly with Gaussian gcd normalisation, where exact dependence of $T,t_i,t_j,t_l$ correctly excludes the triple. Hash collisions only add exact checks. Every candidate is decided by `check` (exact independence, exact membership, Cramer numerators all nonzero, identity on all of $X$), and hits are re-checked on the whole cube. For $r=4$ the same loop runs with $l=j$ and three spanning rows. Nothing is lost by working mod $p$. Two small points of code review: the loop `if (!A(i,j)) break;` sits inside the $l$-loop, so it skips only that $j$, as intended; and the node cap `NMAX`/`CAP` exits are flagged in the summaries, none of which says INCOMPLETE or SKIPPED (I read all `SUMMARY` lines of the five `nc3_young_*` logs).

### 4.4 Calibration and independent check of the two-block classes

The calibration log (`nc3_young_cal_r4.log`) shows, for blocks $5+5$, $D_{\min}=4$, $r=4$: $48$ states, $44$ after (P1), one hit, dimensions $(4,4,4,4)$, $b=2$, weights at the two cells $\mathbf 1_{F_1},\mathbf 1_{F_2}$ in $\mu_4$, cube check passed; this is the $(10,2,4)$-gadget of [[S33650]] (the only two $\mathrm{Sym}(5)$-invariant $O_5$-rays are $\mathbf 1_{O_5}$ and $(-1)^{e_2}\mathbf 1_{O_5}$, so the invariant 5-gadget is unique, and two disjoint copies are the only option).

Independent check (`nc3r_young.py`, log `logs/nc3r_young.log`, 36 s): Sym$(m)$-rays by brute force over all unions of weight classes that are flats and all phases ($18$ for $3\le m\le7$), two-block invariant states by rows and columns with my own exact stabilizer test, and then **all** $r$-subsets of the invariant states of dimension $\ge D_{\min}$, with no (P1)-(P3) pruning, tested for $T$ in the span with independent terms and nonzero coefficients (float SVD; gaps printed: smallest singular value of independent sets $\ge0.41$ against $\le3\cdot10^{-15}$ for dependent ones, residual $\ge0.25$ outside the span against $\le2\cdot10^{-15}$ inside; every hit re-verified with exact rational Gauss-Jordan over $\mathbb Q(i)$).

| blocks | $D_{\min}$, $r$ | states (NC3 / referee) | after (P1) (NC3 / referee) | subsets tested | hits | gadget hits |
|---|---|---|---|---|---|---|
| 5+5 | 4, 4 | 48 / 48 | 44 / 44 | 194580 | 1 | 1 (exported values $1,1$) |
| 7+3 | 5, 5 | 36 / 36 | 34 / 34 | 376992 | 0 | 0 |
| 6+4 | 5, 5 | 36 / 36 | 34 / 34 | 376992 | 0 | 0 |
| 5+5 | 5, 5 | 40 / 40 | 40 / 40 | 658008 | 0 | 0 |
| 7+4 | 5, 5 | 36 / 36 | 34 / 34 | 376992 | 0 | 0 |
| 6+5 | 5, 5 | 44 / 44 | 42 / 42 | 1086008 | 0 | 0 |
| 7+5 | 5, 5 | 44 / 44 | 42 / 42 | 1086008 | 0 | 0 |

The intermediate counts agree too: the number of complete grids passing the line prefixes is $1191$, $3193$, $2799$ in my run against NC3's "leaves" $1190$, $3192$, $2798$ (mine includes the zero grid), and the sets $X$ have the same sizes. So on these classes both the enumeration and the "no hit" result are confirmed without using any pruning, and the calibration hit is the unique unpruned four-term hit. The three-block classes (the bulk of the claim, about $300$-$1300$ states each) are not searched independently; for them see 4.5. The four-term cross-check of NC3 Section 3.3 was also repeated without pruning on $5+3$, $4+4$ ($a=8$), $6+3$, $5+4$ ($a=9$), $7+3$, $5+5$ ($a=10$) (`nc3r_young.py ... r4`, log `logs/nc3r_young_r4.log`): states $32,24,34,32,34,40$ after (P1) as in `nc3_young_r4.log`, no hit.

### 4.5 Three-block classes: the inputs of the pruning and the singleton counts

`nc3r_young3.py` (log `logs/nc3r_young3.log`). (1) The two-block lists of all parities, which feed NC3's pair pruning: $540$ invariant stabilizer states for every pair of blocks $(m,m')$ with $3\le m'\le m\le7$ that occurs, and $180$ for $(m,1)$, $3\le m\le7$, exactly NC3's numbers. (2) For a singleton third block the states are pairs of planes $(P_0,P_1)$ from the two-block lists (with the odd-sector parity), every $(w_1,s)$-plane checked against the $(m_1,1)$-list, survivors tested exactly on $\mathbb F_2^a$:

| blocks | invariant odd states | dim $\ge5$ (NC3 / referee) | after (P1) (NC3 / referee) |
|---|---|---|---|
| 6+3+1 | 540 | 360 / 360 | 314 / 314 |
| 5+4+1 | 540 | 416 / 416 | 376 / 376 |
| 7+3+1 | 540 | 360 / 360 | 314 / 314 |
| 6+4+1 | 540 | 424 / 424 | 378 / 378 |
| 5+5+1 | 540 | 464 / 464 | 408 / 408 |

A plain row-by-row version for $4+3+3$ (rows from the $(3,3)$-list, only column prefixes) exceeded the $2$ GiB cap and was dropped, so the classes without a singleton ($4+3+3$, $5+3+3$, $4+4+3$, $6+3+3$, $5+4+3$, $7+3+3$, $5+5+3$) rest on code review alone; their searches (the largest, $1184$-$1320$ states) are not reproduced.

## 5 Verdicts

| card | verdict | basis |
|---|---|---|
| S35090 (no amplifier with $\le3$ terms) | **Correct with fixes** | logic of Lemmas R, L and of the chain checked (1.1-1.3); $(5,1)$ and $(7,1)$ lists re-derived independently, all $\alpha\in\mu_4$. Fixes F1, F2. |
| S35091 ($D\le2$ for three terms; two-term profile) | **Correct with fixes** | all four three-term lists and all two-term lists re-derived class by class. Fixes F2, F3. |
| S35092 ($15$, $197$, $827$ decompositions) | **Correct with fixes** | $15$, $197$ by a different method, $827$ by an independent lifting code, all profiles identical; $15$ = [[S33865]]. Fix F2. |
| S35093 ($F(3)=2$ check on $n\le5$) | **Wrong** (statement true, computation incomplete) | normalisation defect in mode `fcheck`, reproduced exactly (Section 3). Replaced by fix card S35210 (recomputed, same conclusion, independent triples, point and line on $n\le5$; dependent ones by $F(2)=2$). |
| S35094 (Young class, five terms, dimension 5) | **Correct with fixes** | facts (a)-(c), (P1)-(P3), the mod-$p$ candidate generation and the calibration checked (4.1-4.4); the six two-block classes with both blocks in $[3,7]$ ($7+3$, $6+4$, $5+5$, $7+4$, $6+5$, $7+5$) recomputed without any pruning (no hit; calibration hit unique); the two-block lists behind the pair pruning recounted; three-block classes by code review and the singleton counts of 4.5 only. Fixes F4 (uses), F5, F6, F8. |

Fixes (for the coordinator; none touches a Statement except S35093, which is replaced):
- **F1** (S35090 Description, NC3 Hand-back): the first open amplifier types with four terms are $(9,1)$, $(10,2)$, $(11,3)$, $(12,4)$ **and $(13,5)$** ($\rho^2\ge\frac{13}5$): for weighted gadgets of odd $a$ Lemma R only gives $b\le s+1$.
- **F2** (S35090, S35091, S35092 `uses`): add [[S0373]] (the lift, item 2; the restriction of optimal decompositions, item 4).
- **F3** (S35091 Statement wording, harmless; Description may explain): "$W_4$-blocks $\frac12\mathbf 1_{O_4}(-1)^Q(1+(-1)^{e_2})$" means the pair $\frac12\mathbf 1_{O_4}(-1)^Q$, $\frac12\mathbf 1_{O_4}(-1)^{Q+e_2}$ with $Q$ purely quadratic.
- **F4** (S35094 `uses`): add [[S0373]] (fact (c)) and [[S0316]] (odd sector).
- **F5** (`nc3_young.cpp`, `init_pairs`): check the node cap of the two-block sub-enumeration (harmless in all logged runs: 540 and 180 states, confirmed by my recount).
- **F6** (NC3 file, Section 2.2): "no hit of any kind ... whatever the weights" holds only inside the pruned search, whose (P2) assumes $\lambda\in\mu_4$ and $b=a-2r$.
- **F7** (S35093/S35210): the computation covers linearly independent triples; dependent triples follow from $F(2)=2$.
- **F8** (NC3 file, Section 2.1, cosmetic): the reason a relation does not degenerate mod $p$ is coprimality of $\delta,\beta$, not independence of the four vectors.
- **F9** (NC3 file, Section 2.1 (P3), and Section 3.2): "$F(3)=2$ ... checked in 3.2" should point to S35210; (P3) itself rests on the refereed [[S33501]], not on the check, so S35094 is unaffected by the S35093 defect.

## Hand-back

- **S35090 Correct with fixes, S35091 Correct with fixes, S35092 Correct with fixes.** Lemma R, Lemma L (= [[S0373]](2)) and the chain logic checked; "complete up to permutations" is precise (each list = all gadgets with prescribed coordinates in prescribed points) and loses nothing. Independent programs (`nc3r_w5.py`, quotient method; `nc3r_lift.py`, own lifting) reproduce every count and profile: $W_4$ 15 (= [[S33865]]), $W_5$ 197, $W_6$ 827, (5,1) 84, (6,2) 24, (7,3) 0, (7,1) 7354, (8,2) 4680, (9,3) 720, class by class; all exported weights in $\mu_4$; least dimension $\le2$ at every three-term type. A $D=2$ example, $(7,1)$ with dimensions $(4,4,2)$, checked by hand.
- **Fixes:** F1 add $(13,5)$ ($\rho^2\ge13/5$) to the first open amplifier types (weighted odd $a$ only gives $b\le s+1$); F2 add [[S0373]] to `uses`; F3 wording of the $W_4$-block formula.
- **S35093 Wrong as computed.** Mode `fcheck` stores states with the $O_{n+1}$ normalisation but looks the third state up with the $\mathbb F_2^n$ one; about half of all states can never be $t_3$. Reproduced exactly: true ordered spans point/line 3776/13916 ($n=3$), 13350/48338 ($n=4$), 50790/181528 ($n=5$), against the logged 1399/7502, 4037/26706, 13381/103640; NC3's counts equal exactly the spans whose $t_3$ is correctly normalised. Corrected run (`nc3r_fcheck.py`): least dimension still $\le2$ (point), $\le3$ (line), attained, for all $n\le5$. Fix card **S35210** replaces S35093 (independent triples; dependent ones by $F(2)=2$).
- **S35094 Correct with fixes.** Facts (a)-(c), (P1)-(P3) are proved necessary conditions for gadget terms; the mod-$10^9{+}9$ residue hashing loses nothing (argument checked, coprimality is the reason); every candidate is decided exactly; calibration recovers the $(10,2,4)$-gadget. Recomputed without any pruning on the six two-block classes with both blocks in $[3,7]$ (no hit; the calibration hit is the unique unpruned 4-term hit); the two-block lists (540/180) and the five singleton three-block classes recounted, all equal. Classes without a singleton: code review only. Fixes F4-F6, F8 (uses; cap check in `init_pairs`; "no hit of any kind" only within the pruned search).
- Files: `numerics/NC3-referee.md`; scripts `numerics/nc3r_*.py`; logs `numerics/logs/nc3r_*`; card `cards-NC3R/S35210`. Ids S35211-S35239 unused. No ledger edits. (The $n=5$ line job finished after the hand-back was sent; this file and S35210 were updated to the full $n\le5$ result.)
