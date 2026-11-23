# NC3 (round 52 numerics): dimension-5 gadgets and amplifiers

Status: DONE. Tasks 2 and 3 are settled for at most three terms by a complete exact enumeration: no amplifier, and three-term gadgets have $D\le2$. Task 1 ([[S33506]]) is not decided; there is no dimension-5 five-term gadget in the searched Young classes.

Ids: S35090-S35119. Cards: `cards-NC3/`. Scripts: `numerics/nc3_*`. Logs: `numerics/logs/nc3_*`.

## 0 Inputs read

`00-brief-numerics.md`, `00-brief.md`; `29-gadgets-dimension-5.md`, `34-referee-29.md`, `40-coefficient-bound-W.md` (Sections 1.1-1.2); cards [[S33000]], [[S33001]], [[S33004]], [[S33211]] (INDEX row), [[S33313]], [[S33500]]-[[S33506]] (INDEX rows and S33506), [[S33530]], [[S33532]], [[S33533]], [[S33830]], [[S33832]], [[S33980]], [[S0316]], [[S1664]], [[S33865]] (INDEX row); `scripts/run_capped.py`. Searched INDEX for gadgets, amplifiers, $F(r)$ and Young-symmetric states; nothing beyond these.

Notation as in line 29: $E_a$ the weight-one vectors, $O_a$ the odd vectors of $\mathbb F_2^a$; $A_t,d_t$ support and support dimension of a stabilizer state $t$. A *weighted $(a,b)$-gadget with $s=\frac{a-b}2$ terms* ([[S33830]]) is a set of $s$ stabilizer states whose span contains $g=\mathbf 1_{E_a}+\sum_{p\in P}\alpha_p\delta_p$, $P\subseteq\mathbb F_2^a\setminus E_a$ linearly independent, $|P|=b$, $\alpha_p\in\rho e^{i\theta}\mu_4$ (a common phase $e^{i\theta}$ is harmless in the recursion of [[S33001]], and only $\rho=|\alpha_p|$ enters [[S33830]](b)). $\rho=1$, $\theta=0$ is a gadget of [[S33001]].

## 1 Three-term weighted gadgets: complete enumeration (tasks 2 and 3)

### 1.1 Reduction to a lifting chain (PROVED)

**Lemma R.** Let $G$ be a weighted $(a,b)$-gadget with $s$ terms and target $g$ as above.
(i) Every term lies in $O_a$, every $p\in P$ has odd weight $\ge3$, and $G$ is linearly independent.
(ii) If $i$ lies in the support of exactly one $p_0\in P$, the restrictions $t|_{x_i=0}$ ($t\in G$) are all nonzero and form a weighted $(a-1,b-1)$-gadget with $s$ terms, target $\mathbf 1_{E_{a-1}}+\sum_{p\ne p_0}\alpha_p\delta_p$, the same $\rho$, and dimensions dropping by at most one.
(iii) If $a$ is even the supports of the points of $P$ are pairwise disjoint. If $a$ is odd every coordinate lies in at most two of them, and some coordinate lies in exactly one.

Proof. (i) Pair the weighted points ($\alpha_p\delta_p+\alpha_q\delta_q$ is a multiple of a stabilizer state because $\alpha_q/\alpha_p\in\mu_4$) and, if $b$ is odd, keep one point alone. With the terms of $G$ this is a set of $s+\lceil b/2\rceil=\lceil a/2\rceil$ stabilizer states spanning $W_a$, an optimal decomposition ([[S0030]]). [[S0316]] puts every member in $O_a$, so each pair or point lies in $O_a$, and $|p|\ne1$ since $P\cap E_a=\emptyset$. Optimal decompositions are independent. (ii) Restrict the identity to $\{x_i=0\}$: $\mathbf 1_{E_{a-1}}=\sum_tc_tt|_{x_i=0}-\sum_{p\ne p_0}\alpha_p\delta_p$. Pairing the $b-1$ remaining points as in (i), a vanishing restriction would span $W_{a-1}$ by $s-1+\lceil(b-1)/2\rceil<s+\lceil(b-1)/2\rceil=\lceil(a-1)/2\rceil$ states. The remaining points keep their weights and stay independent and outside $E_{a-1}$. (iii) If $i$ lies in $k\ge2$ points, the same restriction spans $W_{a-1}$ by $s+\lceil(b-k)/2\rceil$ states; this is below $\lceil(a-1)/2\rceil=s+\lceil(b-1)/2\rceil$ when $k\ge3$, and when $k=2$ with $b$ even. If $a$ is odd and every covered coordinate lay in exactly two points, then $\sum_{p\in P}p=0$, against independence. $\square$

So (ii)+(iii) give a chain of restrictions, each keeping $s$ and $\rho$:
- $s=3$: (9,3) $\to$ (8,2) $\to$ (7,1) $\to$ (6,0) $=$ an optimal decomposition of $W_6$. One more restriction, at any coordinate, gives an optimal 3-term decomposition of $W_5$, with no vanishing term since $3$ terms are needed for $W_5$.
- $s=2$: (7,3) $\to$ (6,2) $\to$ (5,1) $\to$ (4,0) $=$ an optimal decomposition of $W_4$.
These are all the types with $s\le3$: for even $a$, (iii) gives $3b\le a=2s+b$, so $b\le s$; for odd $a$, one restriction as in (ii) gives an even type, so $b-1\le s$, and $b$ is odd. (For $\rho=1$ this is [[S33500]].)

**Lemma L (lift).** If $t=|0\rangle u+|1\rangle v$ is a stabilizer state on $n+1$ qubits with $u\ne0$, then $v=0$ or $v=i^cZ^zX^xu$ for some $c\in\mathbb Z_4$, $x,z\in\mathbb F_2^n$. Proof: write $t=\lambda\mathbf 1_Ai^{q}$, $q(y)=l\cdot y+2Q(y)$. If both halves are nonempty, $A\cap\{x_{n+1}=1\}=w+(A\cap\{x_{n+1}=0\})$ for some $w$, and $q(y\oplus w)-q(y)=l\cdot w-2\sum_kl_kw_ky_k+2(Q(y\oplus w)-Q(y))$ is a constant plus twice an $\mathbb F_2$-affine function of $y$. $\square$

Hence every gadget of a level is obtained from a gadget of the level below (up to a permutation of coordinates, which fixes the new coordinate) by choosing, for each term $u$, $v\in\{0\}\cup\mu_4\cdot\{Z^zX^xu:|x|\text{ odd}\}$ (odd $|x|$ keeps $t$ in $O_{n+1}$) such that the $x_{n+1}=1$ slice of the target is met: $\sum_jc_jv_j=\delta_0+\alpha\delta_{p'}$ with exactly one new point $p'\ne0$ (an exported coordinate), or $=\delta_0$ (the free coordinate of $W_5\to W_6$). The coefficients $c_j$ are inherited unchanged (unique by (i)), and $\alpha$ is read off.

### 1.2 Algorithm and exactness

Program `numerics/nc3_chain.cpp` (C++, OpenMP; modes `16 4 full` and `16 4 two`).
1. **States.** All stabilizer states supported in $O_5$ (resp. $O_4$), up to a global phase: flats of $O_n\cong\mathbb F_2^{n-1}$ times all $\mathbb Z_4$-quadratic phases, deduplicated. Counts $36720$ and $1080$, the numbers of stabilizer states on $4$ and $3$ qubits, as they must be.
2. **Base.** All 3-term decompositions of $W_5$ (2-term of $W_4$): for every pair $\{s_i,s_j\}$, the span $U=\langle W,s_i,s_j\rangle$ is $3$-dimensional; three pivot coordinates where $U$ is invertible determine each vector of $U$, and a stabilizer state has pivot values in $\{0\}\cup\mu_4$ up to scale (31 normalized patterns). Each pattern is solved by the adjugate over $\mathbb Z[i]$ and looked up in the state table. This finds every third state, hence every decomposition (each once, from its two smallest indices).
3. **Lifts** as in Lemma L, with all $1+4\cdot2^{n-1}$ choices per term (zero, or a unit times one of the $2^{n-1}$ distinct Pauli images in the even sector), the third choice bucketed by its value at $0$.
4. **Exactness.** Coefficients are stored as $c_j=N_j/\Delta$ with $N_j,\Delta\in\mathbb Z[i]$ (Cramer), states have values in $\{0\}\cup\mu_4$, and every decomposition at every level is checked pointwise, $\sum_jN_jt_j=\Delta\,(\mathbf 1_{E_a}+\sum_p\alpha_p\delta_p)$ on all of $\mathbb F_2^a$, in integer arithmetic. $\alpha_p=S_p/\Delta$ is exact; "$\alpha_p\in\mu_4$" and "$\alpha_q/\alpha_p\in\mu_4$" are exact unit tests. Floating point is not used.

### 1.3 Results (PROVED: exhaustive computation plus Lemmas R, L)

Run on the box, 16 threads: 148 s for the 3-term chain (113 s of it the $W_5$ base), under 1 s for the 2-term chain; peak RSS 0.08 GiB. Logs `logs/nc3_chain_fullkeep.log`, `logs/nc3_chain_two.log`. Zero verification failures at every level.

| level | decompositions found | support dimensions (sorted) : count | exported points |
|---|---|---|---|
| $W_4$, 2 terms | 15 | $(1,1)$:3, $(1,2)$:8, $(3,3)$:4 | none |
| (5,1), 2 terms | 84 | $(1,2)$:12, $(2,2)$:40, $(4,4)$:32 | weight 3 or 5 |
| (6,2), 2 terms | 24 | $(2,2)$:24 | weights $3+3$ |
| (7,3), 2 terms | 0 | - | - |
| $W_5$, 3 terms | 197 | $(0,1,1)$:15, $(0,1,2)$:60, $(0,2,2)$:40, $(0,3,3)$:20, $(0,4,4)$:32, $(1,2,2)$:10, $(2,2,2)$:20 | - |
| $W_6=(6,0)$, 3 terms | 827 | $(1,1,1)$:15, $(1,1,2)$:120, $(1,2,2)$:280, $(1,3,3)$:60, $(1,4,4)$:192, $(2,3,3)$:160 | none |
| (7,1), 3 terms | 7354 | $(1,1,2)$:90, $(1,2,2)$:840, $(1,4,4)$:480, $(2,2,2)$:2240, $(2,3,3)$:120, $(2,4,4)$:3584 | weight 3, 5 or 7 |
| (8,2), 3 terms | 4680 | $(1,2,2)$:360, $(2,2,2)$:2400, $(2,4,4)$:1920 | $3+3$ or $3+5$, disjoint |
| (9,3), 3 terms | 720 | $(2,2,2)$:720 | $3+3+3$, disjoint |

(The lists from (5,1) on contain, up to a permutation of coordinates, every gadget of the type: those whose last coordinate lies in the newest exported point.) Calibration: the $15$ two-term decompositions of $W_4$ are exactly [[S33865]]; the $(4,4)$ rows are the 5-gadget of [[S33000]] and its sign variants, the $(1,3,3)$ row of $W_6$ is a $W_4$-block plus a pairing ($15\times4=60$), the $(1,4,4)$ row is the 5-gadget plus the line of [[S33000]] ($6\times32$), and $(2,2,2)$ at (9,3) is three copies of $\mathbf 1_{O_3}$.

**Theorem N1 (S35090).** Every weighted gadget with at most three terms has every exported weight in $\mu_4$; in particular $\rho=1$. Hence no weighted gadget with $s\le3$ terms is an amplifier: the cases $(7,1)$, $(8,2)$, $(9,3)$ of [[S33832]] Q1 (and the two-term cases $(5,1)$, $(6,2)$, $(7,3)$ left open by [[S33830]](d)) do not occur. An amplifier needs at least four terms.

Proof. $s=1$ is [[S33830]](d). For $s=2,3$ and $b\ge1$, Lemma R(ii),(iii) restricts at a coordinate lying in exactly one exported point to a weighted gadget with $b-1$ exported points carrying the same weights. After $b-1$ steps one point $p$ is left, in a weighted gadget of type (5,1) or (7,1), so $\alpha_p\in\mu_4$ by the table. All ratios $\alpha_q/\alpha_p$ lie in $\mu_4$ by definition, so every weight does. $\square$

**Theorem N2 (S35091).** Every gadget with exactly three terms has support dimension $D\le2$, and every gadget with two terms has $D\le4$ with $D\ge3$ only for $W_4$ ($D=3$) and the 5-gadget family ($D=4$). So there is no three-term gadget of dimension $3$ or $4$: the open part of [[S33505]] (types (7,1), (8,2), (9,3) at dimension 4) is answered negatively, and [[S33504]]'s bound $D\le4$ at $s=3$ improves to $D\le2$, which is attained at every three-term type.

Proof. The table lists all three-term gadgets up to permutations of coordinates; the largest least dimension is $2$ at each of (6,0), (7,1), (8,2), (9,3). $\square$

## 2 Five-term gadgets of dimension 5 (task 1, S33506)

### 2.1 The searched class

A complete enumeration as in Section 1 is out of reach for five terms (the base would be all optimal 5-term decompositions of $W_{10}$, or 4-term decompositions of $W_6$ with excess and parametric coefficients). The exhaustive part is therefore restricted to a symmetry class that contains every known gadget.

**Young class $\mathcal Y(Y)$.** Fix a partition of $[a]$ into blocks $B_1,\dots,B_k$, each of size $1$ or $\ge3$, and $Y=\prod_j\mathrm{Sym}(B_j)$. A gadget is in $\mathcal Y(Y)$ if every term is $Y$-invariant up to a scalar. (For blocks of size $\ge3$ the scalar is $1$: a sign-twisted invariant vanishes at every string, since every string has two equal coordinates in the block.) The 5-gadget, the $W_4$-block, $\mathbf 1_{O_3}$, the $(10,2,4)$-gadget of [[S33650]] and all their products over blocks lie in such classes.

Facts used (PROVED). (a) The target $\mathbf 1_{E_a}+\sum\lambda_p\delta_p$ of a gadget in $\mathcal Y(Y)$ is $Y$-invariant, so $P$ is $Y$-stable, and by [[S33500]] distinct points of $P$ have disjoint supports. If $\operatorname{supp}p$ met a block $B$ in a proper nonempty subset, a transposition $\tau\in\mathrm{Sym}(B)$ exchanging a coordinate $u\in\operatorname{supp}p$ with one outside it would give $\tau p\in P$, $\tau p\ne p$, with $\operatorname{supp}\tau p\supseteq\operatorname{supp}p\setminus\{u\}\ne\emptyset$ ($|p|\ge3$). Hence every exported point is a union of blocks. (b) A $Y$-invariant function is a function of the block weights $(w_1,\dots,w_k)$, a point of the grid $\prod_j\{0,\dots,|B_j|\}$, and linear relations among $Y$-invariant functions are relations among grid functions. (c) Every restriction of a $Y$-invariant stabilizer state along one block (other block weights fixed) is $0$ or a $\mathrm{Sym}(B_j)$-invariant stabilizer state ([[S0373]](1), [[S1664]](a)).

Program `numerics/nc3_young.cpp`.
1. Symmetric states on $m$ qubits: candidates from [[S1664]](a), each tested; for $m\le7$ also by brute force over all $5^{m+1}$ weight functions (agreement printed in the logs, 18 rays for $m\ge3$).
2. All $Y$-invariant stabilizer states in $O_a$ with support dimension $\ge D_{\min}$: backtracking over the grid in lexicographic order (cells of even total weight forced to $0$; along each block the prefix of the line must be a prefix of a symmetric state or of $0$, by (c); with three or more blocks also the lexicographic prefix on every pair of blocks must be a prefix of a $\mathrm{Sym}(B_j)\times\mathrm{Sym}(B_l)$-invariant stabilizer state on $B_j\cup B_l$ or of $0$, these being enumerated first in the same way; if the node cap is hit, a supports-first enumeration over invariant flats is used instead), then an exact stabilizer test of the pull-back to $\mathbb F_2^a$ (support a flat, phase a $\mathbb Z_4$-quadratic form). This is exhaustive: (c) is only a necessary condition and the final test is exact.
3. All $r$-subsets ($r=5$; $r=4$ for the cross-check) whose span contains $\mathbf 1_{E_a}+\sum_p\lambda_p\delta_p$ for some weights on the $Y$-fixed odd points of weight $\ge3$: work modulo those cells; for each triple, reduce all later states modulo $\langle T,t_i,t_j,t_l\rangle$ by fraction-free elimination over $\mathbb Z[i]$, make the residues primitive (Gaussian gcd, unit fixed) and hash; parallel residues give the candidates, zero residues the $(r-1)$-subsets. Every candidate is solved by Cramer's rule over $\mathbb Z[i]$ and checked on the whole cube $\mathbb F_2^a$. Fast path: the residues are computed modulo $p=10^9+9$ ($p\equiv1\bmod4$, $i\mapsto\iota$, $\iota^2=-1$) and hashed after scaling the first nonzero entry to $1$. This loses nothing: if the four spanning vectors stay independent mod $p$ (otherwise the triple is redone exactly), the residue map mod $p$ is the reduction of the exact one, and a relation $\delta v-\beta v'\in\langle T,t_i,t_j,t_l\rangle$ with coprime coefficients reduces either to two parallel nonzero residues or to a zero residue (both coefficients vanishing mod the prime above $p$ would make the four vectors dependent mod $p$). Vertices with zero residue mod $p$ give the $(r-1)$-subset candidates. Those whose exact residue is nonzero are also paired with every other candidate. An exactly zero residue, $t_u\in\langle T,t_i,t_j,t_l\rangle$, cannot lie in a hit: either the five states are dependent, or $T$ lies in the span of four of them and its unique representation has a zero coefficient. (The logs `_a10` and `_a11_12` come from a version that paired every zero residue, which is also complete.) Every candidate is decided exactly, so hash collisions cost time only.
A **gadget hit** is a subset with $r$ terms, all coefficients nonzero, $b=a-2r$ exported points, all $\lambda_p\in\mu_4$; a **dimension-5 hit** has all terms of dimension $\ge5$.

Pruning, each step a proved necessary condition for gadget terms (so the search stays exhaustive for gadget hits):
- (P1) [[S33500]](iii): no term lies in a half $\{x_i=1\}$; for $Y$-invariant terms, no block is constantly $\mathbf 1_B$ on the support. Such states are discarded.
- (P2) [[S33530]](b), applied to the frame (gadget terms plus the pairs of exported points, an optimal decomposition of $W_a$ when $b=a-2r$ and $\lambda_p\in\mu_4$): two terms are orthogonal or $|\langle t,t'\rangle|^2=|A_t\cap A_{t'}|$ (values in $\mu_4$). Computed exactly from the grid (cell sizes $\prod_j\binom{|B_j|}{w_j}$); only compatible pairs are combined.
- (P3) only for $r=5$, $D_{\min}=5$: if two terms missed $\{x_i=1\}$, the slice identity of line 29 would span the point or line $\tau_i$ by at most three slices of dimension $\ge4$, against $F(3)=2$ ([[S33501]], checked in 3.2). So two terms with the same block constantly $0$ are incompatible. (P3) is not used in the $r=4$ cross-check, which therefore does not presuppose [[S33504]]'s method.

### 2.2 Results

Calibration (log `logs/nc3_young_cal_r4.log`): with $r=4$, $D_{\min}=4$, blocks $5+5$ the search returns exactly one gadget hit, the $(10,2,4)$-gadget of [[S33650]] (two 5-gadgets), with $\lambda\in\mu_4$ and the full-cube check passed. Main search ($r=5$, $D_{\min}=5$, (P1)-(P3); logs `logs/nc3_young_r5_a10.log`, `nc3_young_r5_a11_12.log`, `nc3_young_r5_a12.log`, `nc3_young_r5_a13_15.log`): **no hit of any kind** (no 5-subset of invariant states of dimension $\ge5$ spans $\mathbf 1_{E_a}+\sum\lambda_p\delta_p$ with all coefficients nonzero, whatever the weights $\lambda_p$), in every partition listed below. Numbers are invariant states of dimension $\ge5$ after (P1), and run times.

| $a$ | blocks: states (time) |
|---|---|
| 10 | $10$: 2; $9+1$: 10; $7+3$: 34; $6+4$: 34; $6+3+1$: 314; $5+5$: 40; $5+4+1$: 376; $4+3+3$: 1184 (26 s) |
| 11 | $11$: 2; $10+1$: 10; $8+3$: 34; $7+4$: 34; $7+3+1$: 314; $6+5$: 42; $6+4+1$: 378; $5+5+1$: 408; $5+3+3$: 1216 (17 s); $4+4+3$: 1256 (79 s) |
| 12 | $12$: 2; $11+1$: 10; $9+3$: 34; $8+4$: 34; $8+3+1$: 314; $7+5$: 42; $7+4+1$: 378; $6+6$: 44; $6+5+1$: 410; $6+3+3$: 1218 (24 s); $5+4+3$: 1288 (61 s); $4+4+4$: empty class |
| 13 | $7+3+3$: 1218 (19 s); $5+5+3$: 1320 (40 s); every other partition with at most three blocks: empty class |
| 14, 15 | every partition with at most three blocks is an empty class ($b=4,5$ exported points need at least $4,5$ blocks) |

A partition gives an **empty class** when it has no $b=a-10$ disjoint unions of blocks of odd size $\ge3$ (fact (a)); then no gadget of the type has $Y$-invariant terms, and the program skips it (from $a=13$ on; at $a=12$ the empty classes $12$, $11+1$, $8+4$, $6+6$ were also searched and gave nothing, as they must).

Enumerations of the invariant states with different pruning (lines only; lines and pairs of blocks; supports first) agree wherever more than one was run: $9+1$: 12, $8+1+1$: 120, $7+1+1+1$: 2160 states before (P1), $6+3+1$: 314 after (P1).

## 3 Cross-checks of S33501, S33504, S33505

**3.1 Gadgets with at most three terms (S33504, S33505).** Section 1 is a complete check of the three-term case, and it is stronger than the proved bound: $D\le2$ (Theorem N2) against $D\le4$. With two terms the largest dimension is $4$, at (5,1) only, as in [[S33003]], [[S33211]] and [[S33533]](b). The $(6,0)$ row confirms [[S33505]](b) (no optimal decomposition of $W_6$ with all dimensions $\ge4$; in fact none with all $\ge3$). [[S33505]](c) narrowed a three-term gadget of dimension $4$ to (7,1) with $P=\{\mathbf 1_7\}$, (8,2) with weights $3,5$, or (9,3) with weights $3,3,3$; all three types occur (rows $(2,4,4)$ with $P=7$, $3+5$, and $(2,2,2)$ with $3+3+3$), but only with $D=2$. Four terms: see 3.3.

**3.2 The span gap $F(3)$ (S33501) on $\mathbb F_2^n$, $n=3,4,5$** (mode `fcheck`, log `logs/nc3_fcheck.log`, 128 s, all stabilizer states on $n$ qubits: $1080$, $36720$, $2423520$). For the point $\delta_0$ and the line $\delta_0+\delta_{e_1}$ the program finds every set of three stabilizer states spanning the target with all three coefficients nonzero, with the first state running over orbit representatives (the stabilizer of $\delta_0$ in the Clifford group contains $GL_n(\mathbb F_2)$ and all diagonal Cliffords, so a state is determined up to it by its support dimension and whether the support contains $0$; for the line the representatives are listed in the code, classified by the position of $0,e_1$ relative to the support and the $\mathbb Z_4$-phase along $e_1$), and the other two over all states.

| $n$ | point: spans found | largest least dimension | line: spans found | largest least dimension |
|---|---|---|---|---|
| 3 | 1399 | 2 | 7502 | 3 |
| 4 | 4037 | 2 | 26706 | 3 |
| 5 | 13381 | 2 | 103640 | 3 |

So on $n\le5$ qubits no point is spanned by three states of dimension $\ge3$ and no line by three of dimension $\ge4$ ([[S33501]], Corollary 5 of line 29), and both are attained: the gap is exactly $F(3)=2$ for points and for lines.

**3.3 Four terms (S33504) in the Young class** (log `logs/nc3_young_r4.log`, $r=4$, $D_{\min}=5$, pruning (P1), (P2) only, so the gap function is not used). For $8\le a\le12$ and all Young subgroups with at most three blocks (sizes $\ge3$, at most one singleton): no four-term gadget of dimension $5$, in agreement with [[S33504]]. Searched non-empty classes: $a=8$: $8$, $7+1$, $5+3$, $4+4$, $4+3+1$; $a=9$: $9$, $8+1$, $6+3$, $5+4$, $5+3+1$, $4+4+1$, $3+3+3$ (1104 states); $a=10$: $7+3$, $6+3+1$, $5+5$, $5+4+1$, $4+3+3$; $a=11$: $5+3+3$. All the others are empty classes, and every class at $a=12$ is empty. With $D_{\min}=4$ the same search at $5+5$ returns the $(10,2,4)$-gadget (2.2), so the test does detect four-term gadgets.

## 4 Run times and reproduction

All runs on the box `stabrank-r52` under `run_capped.py --gib 48`, 16 threads, compiled with `g++ -O3 -march=native -fopenmp`. Sources and logs are in this directory.

| run | command | time | peak RSS |
|---|---|---|---|
| 3-term chain | `nc3_chain 16 4 full` | 148 s | 0.08 GiB |
| 2-term chain | `nc3_chain 16 4 two` | < 1 s | 0.00 GiB |
| $F(3)$ check | `nc3_chain 16 4 fcheck` | 128 s | 0.72 GiB |
| Young calibration | `nc3_young 16 10 4 4 5 5` | < 1 s | 0.00 GiB |
| Young, $a=10$ | `nc3_young 16 10 5 5 auto 15 1 3 100000000` (stopped after $a=10$ at $3+3+3+1$) | 32 s | |
| Young, $a=11,12$ | `nc3_young 16 11 5 5 auto 15 1 3 100000000 3` (stopped at $4+4+4$, an empty class) | about 4 min | |
| Young, $a=12..15$ | `nc3_young 16 12 ...` (logs `_a12`), then `16 13 5 5 auto 15 1 3 100000000 3` (log `_a13_15`) | 3 min, 1 min | 0.01 GiB |
| Young, four terms | `nc3_young 16 8 5 4 auto 12 1 3 100000000 3` | 5 s | 0.01 GiB |
| Young, four blocks | `nc3_young 16 12 5 5 auto 14 0 3 100000000 4` | stopped by hand in the enumeration for $3+3+3+3$ after about 6 min (log `_4blocks_partial`) | |

Several runs were stopped and restarted after faster versions of `nc3_young.cpp` were written. Only the final source is kept. All the reported summaries come from versions with the same enumeration and the same exact checks; the faster versions differ only in pruning and candidate generation. Where two versions ran the same partition, the state counts and the zero hit counts agree.

## Hand-back

- **PROVED (S35090, exact exhaustive computation plus Lemmas R, L).** Every weighted gadget with at most three terms has all exported weights in $\mu_4$, so $\rho=1$. There is no amplifier at (7,1), (8,2), (9,3) ([[S33832]] Q1), nor at the two-term types (5,1), (6,2), (7,3). An amplifier needs at least four terms; the first open types are (9,1), (10,2), (11,3), (12,4).
- **PROVED (S35091).** Every three-term gadget has $D\le2$, attained at (6,0), (7,1), (8,2) and (9,3). Two-term gadgets have $D\ge3$ only for the $W_4$-blocks ($D=3$) and the 5-gadget family ($D=4$). This sharpens [[S33504]] at $s=3$ from $4$ to $2$, and answers the open part of [[S33505]] (no three-term gadget of dimension $4$, or even $3$).
- **PROVED (S35092).** $W_4$, $W_5$, $W_6$ have exactly $15$, $197$, $827$ optimal decompositions, with the dimension profiles listed. The count $15$ reproduces [[S33865]]. No decomposition of $W_6$ has all dimensions $\ge3$.
- **PROVED (S35093).** Checked $F(3)=2$ ([[S33501]]) on all stabilizer states on $n\le5$ qubits: three states spanning a point have least dimension $\le2$, spanning a line $\le3$. Both bounds are attained.
- **S33506 (Q-G5) stays OPEN.** S35094: there is no $(a,a-10,5)$-gadget with Young-invariant terms for $10\le a\le15$, over all Young subgroups with at most three blocks (blocks of size $\ge3$, at most one singleton). The search is exhaustive and exact in that class: candidates come from residues mod $10^9+9$, and every candidate is verified over $\mathbb Z[i]$. It is calibrated by recovering the $(10,2,4)$-gadget of [[S33650]] as the unique four-term hit at $5+5$. With at most three blocks the classes are empty at $a=14,15$, so the content is at $10\le a\le13$. Not covered: four or more blocks, two or more singletons, and non-symmetric gadgets. The same search with four terms finds no dimension-5 gadget for $8\le a\le12$, consistent with [[S33504]] (3.3).
- **Method limit.** A complete five-term search needs all optimal 5-term decompositions of $W_{10}$, or the excess-one 4-term decompositions of $W_6$ with parametric coefficients; neither was attempted.
- **Files.** Report `numerics/NC3-gadgets.md`; programs `numerics/nc3_chain.cpp` and `numerics/nc3_young.cpp`; logs `numerics/logs/nc3_*`; cards `cards-NC3/S35090`-`S35094`. Ids S35095-S35119 are unused. No ledger edits. Every result still needs an independent referee.
