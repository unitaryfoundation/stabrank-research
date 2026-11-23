# Line 69 (adversary): sub-cubic third layer?

Status: DONE. No sub-cubic decomposition of $\delta_{n,3}$; [[S0351]] stands. New record $c^*_3\le\frac1{15}$, i.e. $\chi(D^n_3)\le(\frac1{15}+o(1))\binom n3$, from a 21-vertex, 210-edge tile with 14 terms (six 7-block sieve pairs whose junk points form a zero-sum hexad, cleaned by two planes sharing a link). Proved: the hexad lemma, a ceiling of 15 triples per term for 7-block sieve schemes with planar cleaners (tight) and $\frac{140}9$ with 3-dimensional cleaners, the transfer identity (cleaning a Hamming large set costs $\chi(D^n_3)\pm(n-2)$), and the block-restriction lemma (junk on a block of size $s$ has rank $\ge\chi(D^s_3)-2$). Everything by hand, exact.

Ids: S34760–S34789 (used S34760–S34764). Proposed cards: `cards-69/`.

## 0 Inputs read

- `00-brief.md`, `README.md`; the task brief of line 69.
- Ledger: [[S0309]], [[S0312]], [[S0334]], [[S0351]], [[S0064]] (the record $\chi(D^n_3)\le\frac1{14}\binom n3(1+o(1))$, round 23: two 7-set sieve pairs plus one 2-point cleaner), [[S0031]]; `attacks/round23-capture/REPORT.md` (grep for the 1/14 tile).
- Round 52: `31-quadratic-third-layer.md` in full (S33560–S33565), `cards-36/S33710`; `47-fresh-quadratic-third-layer.md` in full (S34130–S34139); `66-referee-62.md` in full; `cards-66/S34671`, `S34672`; grep of `42-junk-charge-third-layer.md` for the parity charge (S33891).
- INDEX and cards searched for upper bounds on $\chi(D^n_3)$ and $c^*_3$: only [[S0312]] ($\frac1{12}$) and [[S0064]] ($\frac1{14}$). Nothing on zero-sum junk configurations.

Notation. $L_w=\{x:|x|=w\}$, $M=\{x:|x|\equiv3\ (4)\}$, $E=M\setminus L_3$. For a set $B$ of coordinates, $O_B$ is the set of odd-weight vectors supported in $B$ and $\mathrm{sv}_B=\frac12\mathbf 1_{O_B}+\frac i2S^{\otimes n}\mathbf 1_{O_B}$ the *sieve pair* on $B$ (two stabilizer states). By [[S34132]], $\mathrm{sv}_B=\mathbf 1_{O_B\cap M}$. A 3-graph $H$ is identified with $\mathbf 1_H=\sum_{Q\in H}|\mathbf 1_Q\rangle$, and $\chi(H)=\chi(\mathbf 1_H)$.

## 1 Claims

### 1.1 Hexad lemma (PROVED, S34760)

**Lemma 1.1.** Let $j_1,\dots,j_6\in\mathbb F_2^n$ be distinct with $j_1+\dots+j_6=0$, and $J=\{j_1,\dots,j_6\}$. Then $\chi(\mathbf 1_J)\le2$, and $\chi(\sum_a\epsilon_a|j_a\rangle)\le2$ for all signs $\epsilon_a\in\{\pm1\}$.

Proof. Put $\ell=j_1+j_2+j_3=j_4+j_5+j_6$. Then $\ell\notin J$: $\ell=j_1$ gives $j_2=j_3$, $\ell=j_4$ gives $j_5=j_6$, and the other cases are the same. So $P_1=\{j_1,j_2,j_3,\ell\}$ and $P_2=\{j_4,j_5,j_6,\ell\}$ are four distinct points with zero sum, i.e. affine planes. On a plane $a+\{0,u,v,u+v\}$ every function $(\alpha,\beta)\mapsto\pm(-1)^{g(\alpha,\beta)}$ is a stabilizer state, since every Boolean function of two bits has degree $\le2$. Take $s_1=\epsilon_1|j_1\rangle+\epsilon_2|j_2\rangle+\epsilon_3|j_3\rangle+\lambda|\ell\rangle$ and $s_2=\epsilon_4|j_4\rangle+\epsilon_5|j_5\rangle+\epsilon_6|j_6\rangle-\lambda|\ell\rangle$ with $\lambda\in\{\pm1\}$ (either choice). Both are $\pm1$-valued on a plane, hence stabilizer states, and $s_1+s_2=\sum_a\epsilon_a|j_a\rangle$. $\square$

The point $\ell$ is a *link*: it lies in two cleaners and cancels. Six points in general position cost $3$ terms (pairs); a zero-sum hexad costs $2$.

### 1.2 The hexad tile: $c^*_3\le\frac1{15}$ (PROVED, S34761)

**Construction.** Let $G=K_6\cup C_6$ be the multigraph on the vertex set $\{1,\dots,6\}$ with one edge for every pair and a second edge for each pair $\{a,a+1\}$ (indices mod 6). Its 21 edges are the coordinates. Let $B_a$ be the set of edges at vertex $a$, and $H_6=\bigcup_{a=1}^6\binom{B_a}3$.

**Theorem 1.2.** $|B_a|=7$, $|B_a\cap B_b|\in\{1,2\}$ for $a\ne b$, $|H_6|=210$, and
$$\mathbf 1_{H_6}=\sum_{a=1}^6\mathrm{sv}_{B_a}+s_1+s_2$$
with $s_1=-\mathbf 1_{P_1}$, $s_2=-|j_4\rangle-|j_5\rangle-|j_6\rangle+|\ell\rangle$, $j_a=\mathbf 1_{B_a}$, $\ell=j_1+j_2+j_3$, $P_1,P_2$ as in Lemma 1.1. So $\chi(H_6)\le14$. Consequently $c^*_3\le\frac{14}{210}=\frac1{15}$ and $\chi(D^n_3)\le(\frac1{15}+o(1))\binom n3$, improving $\frac1{14}$ ([[S0064]]) and $\frac1{12}$ ([[S0312]]).

Proof.
- Degrees. Vertex $a$ has 5 edges of $K_6$ and 2 of $C_6$, so $|B_a|=7$. $B_a\cap B_b$ is the set of edges between $a$ and $b$: 2 if $b=a\pm1$, else 1.
- Disjoint triple sets. A triple in $B_a\cap B_b$ would need $|B_a\cap B_b|\ge3$. So the $\binom{B_a}3$ are disjoint and $|H_6|=6\cdot35=210$.
- Sieve pairs. By [[S34132]] (proof: on odd $x$, $\frac12(1+i\cdot i^{|x|})$ is $1$ at $|x|\equiv3$ and $0$ at $|x|\equiv1$ mod 4), $\mathrm{sv}_{B_a}=\mathbf 1_{O_{B_a}\cap M}$. The odd subsets of a 7-set have weights $1,3,5,7$, so $\mathrm{sv}_{B_a}=\mathbf 1_{\binom{B_a}3}+|j_a\rangle$. Both terms are stabilizer states: $O_{B_a}$ is affine and $S^{\otimes n}$ is Clifford.
- Zero sum. Every edge lies in exactly two of the $B_a$, so $\sum_aj_a=0$ in $\mathbb F_2^{21}$. The $j_a$ are distinct.
- Cleaners. By Lemma 1.1 (all $\epsilon_a=-1$, $\lambda=-1$), $s_1,s_2$ are stabilizer states and $s_1+s_2=-\sum_a|j_a\rangle$. (In the parametrisation $j_4+\alpha(j_4+j_5)+\beta(j_4+j_6)$ of $P_2$, $s_2=-(-1)^{\alpha\beta}$.)
- Sum. $\sum_a\mathrm{sv}_{B_a}+s_1+s_2=\mathbf 1_{H_6}+\sum_a|j_a\rangle-\sum_a|j_a\rangle=\mathbf 1_{H_6}$. That is 12 + 2 = 14 terms.
- Packing. [[S0309]] gives $c^*_3=\inf_H\chi(H)/|E(H)|$ over finite 3-graphs, by near-perfect packing of copies of $H$ (Frankl–Rödl) plus point masses for the uncovered $o(n^3)$ triples. $\square$

Checks by hand. The link $\ell$ is the set of edges with exactly one end in $\{1,2,3\}$: the 9 edges of $K_{3,3}$ and the two cycle edges $\{3,4\},\{6,1\}$, so $|\ell|=11$. It is not a subset of any $B_a$, so no sieve pair is nonzero at $\ell$; it is not a triple; it equals $j_4+j_5+j_6$ (same edge set). No point of weight $3$ or $7$ is touched by $s_1,s_2$ other than the $j_a$.

Per block the cost is $2+\frac13$ for 35 triples. The round-23 tile pays $2+\frac12$ (2-point cleaner), Note 6d's tile pays $3$ for 36.

### 1.3 The 7-block sieve class: cleaning cost and the ceiling 15 (PROVED, S34762)

**Class $\mathcal S_7(d)$.** A decomposition $T$ of $\mathbf 1_H$, $H$ any 3-graph on $n$ vertices, of the form $T=\{\mathrm{sv}_B:B\in\mathcal B\}\cup C$, where $\mathcal B$ is a family of $N$ 7-sets with pairwise intersections $\le2$ (each $\mathrm{sv}_B$ counted as its two stabilizer states, coefficient 1) and every *cleaner* $c\in C$ is a stabilizer state whose support has dimension $\le d$. Write $j_B=\mathbf 1_B$, $J=\{j_B\}$.

**Lemma 1.3 (junk points are Sidon).** No four distinct points of $J$ sum to $0$, and any three of them sum to a vector of weight $\ge9$.

Proof. If $j_1+j_2+j_3+j_4=0$, every coordinate lies in $r_c\in\{0,2,4\}$ of the four blocks. Then $\sum_cr_c=28$ and $\sum_c\binom{r_c}2=\sum_{a<b}|B_a\cap B_b|\le12$, but $\binom r2\ge\frac r2$ for $r\ge2$ gives $\sum_c\binom{r_c}2\ge14$. For three blocks, $|B_1\triangle B_2\triangle B_3|=21-2\sum_{a<b}|B_a\cap B_b|+4|B_1\cap B_2\cap B_3|\ge21-12=9$. $\square$

So inside any flat $A$ (an affine copy of $\mathbb F_2^k$, where 4-term zero sums are intrinsic), $A\cap J$ is a Sidon set: $|A\cap J|\le2$ for $k=1$, $\le3$ for $k=2$, $\le4$ for $k=3$ (five points of $\mathbb F_2^3$ have 10 pairs and only 7 nonzero differences; two pairs with equal difference share no point, so they form a zero 4-sum).

**Theorem 1.3.** For $T\in\mathcal S_7(2)$: $|H|\le15\,|T|$. For $T\in\mathcal S_7(3)$: $|H|\le\frac{140}9|T|$. If moreover the cleaners avoid $L_3$ (pure cleaners), $|C|\ge N/3$, resp. $N/4$. The hexad tile (Theorem 1.2) is in $\mathcal S_7(2)$, pure, and attains $|H|=15|T|$.

Proof. For a cleaner $c$ let $J_c=|\operatorname{supp}c\cap J|$ and $T_c$ the number of triples in $\operatorname{supp}c$ lying in no block.
- Every $j_B$ lies in some cleaner. At $j_B$ the target is $0$ (weight 7), $\mathrm{sv}_B$ gives $1$, and $\mathrm{sv}_{B'}$ gives $0$ for $B'\ne B$ ($B\not\subseteq B'$). So $N\le\sum_cJ_c$.
- Every triple of $H$ lies in a block or in a cleaner support (the support of $\mathrm{sv}_B$ meets $L_3$ only in $\binom B3$). So $|H|\le35N+\sum_cT_c$. And $|T|=2N+|C|$.
- Hence $|H|\le R|T|$ follows from $(35-2R)J_c+T_c\le R$ for every cleaner.
- $d\le2$, $R=15$: need $5J_c+T_c\le15$. $J_c\le3$. If $J_c=3$ the fourth point of the plane is $j_1+j_2+j_3$, weight $\ge9$, so $T_c=0$: $15$. If $J_c\le2$: $5J_c+T_c\le5J_c+(4-J_c)\le12$.
- $d\le3$, $R=\frac{140}9$: need $\frac{35}9J_c+T_c\le\frac{140}9$. $J_c\le4$. $J_c=4$: the four junk points are affinely independent, span the 3-flat, and the other four points are sums of three junk points, weight $\ge9$: $T_c=0$, equality. $J_c=3$: the three span a plane $P$; its fourth point is not a triple, and two triples in the other coset would differ by some $j_a+j_b$, of weight $\ge10>6$: $T_c\le1$, total $\le\frac{105+9}9<\frac{140}9$. $J_c\le2$: $T_c\le8-J_c$, total $\le\frac{70}9+6<\frac{140}9$.
- Pure cleaners: $T_c=0$ and $N\le\sum J_c\le3|C|$ (resp. $4|C|$). $\square$

Reading. In this class the junk point of a 7-block costs at least $\frac13$ of a term with planar cleaners, and no family of planar cleaners beats the hexad. Dimension-3 cleaners could reach $\frac{140}9$ only with four junk points per cleaner and all four links cancelled by other cleaners (Section 1.5). With pure cleaners of unbounded dimension the class bound is the trivial $|H|<\frac{35}2|T|$, since the sieve pairs alone cost $2N$. For general cleaners the block triples still cost $\frac2{35}$ term each: **a 7-block scheme whose blocks cover all but $o(n^3)$ triples has $\ge(\frac2{35}-o(1))\binom n3$ terms; it is cubic.**

### 1.4 Cleaning cost of a covering family; block-sieve schemes (PROVED, S34763)

**(a) Transfer.** For any vector $\psi$ and any $r$ stabilizer states $u_1,\dots,u_r$ with coefficients, the cleaning cost $\kappa=\chi(\psi-\sum_jc_ju_j)$ satisfies $|\kappa-\chi(\psi)|\le r$. (Subadditivity of $\chi$, both ways.)

Consequences.
- A large set of $n-2$ odd Hamming halves ([[S33563]]), with any phases, has cleaning cost $\chi(D^n_3)\pm(n-2)$. The same holds for the global sieve pair ($r=2$: $|\chi(\mathbf 1_E)-\chi(D^n_3)|\le2$, which is [[S34132]]), for any $O(n)$ five-block flats ([[S34671]]), and for every other covering family of linear size. So the junk of such a family is exactly as hard to clean as $\delta_{n,3}$ is to decompose, up to $O(n)$; by Theorem 1.2 its cleaning cost is $\le(\frac1{15}+o(1))\binom n3+n$. Covering $\binom{[n]}3$ cheaply is never the difficulty; sub-cubic cleaning of a Hamming large set is equivalent to refuting [[S0351]].

**(b) Block-sieve schemes.** Let $\mathcal B$ be a family of $b$ blocks of any sizes $\ge3$ with pairwise intersections $\le2$, and $T=\{\mathrm{sv}_B\}\cup C$ a decomposition of $\mathbf 1_H$ with $H\supseteq\bigcup_B\binom B3$ (cleaners arbitrary). For $B\in\mathcal B$ let $R_B$ postselect every coordinate outside $B$ on $|0\rangle$, and $K(c)=\#\{B:R_Bc\ne0\}$. Then
$$\#\{c\in C:R_Bc\ne0\}\ \ge\ \chi(\mathbf 1_{E_{|B|}})\ \ge\ \chi(D^{|B|}_3)-2\quad\text{for every }B,\qquad\sum_{c\in C}K(c)\ \ge\ \sum_{B}\big(\chi(D^{|B|}_3)-2\big),$$
where $E_s$ is the essential junk set on $s$ coordinates.

Proof. $R_B$ maps stabilizer states to stabilizer states or $0$. $R_B\mathbf 1_H=\mathbf 1_{\binom B3}$, since every triple inside $B$ lies in $H$ and nothing else of $H$ lies in $2^B$. For $B'\ne B$, $R_B\mathrm{sv}_{B'}$ is supported on vectors of weight $\equiv3\ (4)$ inside $B\cap B'$, which has $\le2$ points: $R_B\mathrm{sv}_{B'}=0$. $R_B\mathrm{sv}_B=\mathbf 1_{\binom B3}+\mathbf 1_{E\cap2^B}$. So $\sum_cR_Bc=-\mathbf 1_{E\cap2^B}$, a copy of $-\mathbf 1_{E_{|B|}}$, and the nonzero $R_Bc$ decompose it. Finally $\delta_{s,3}=\mathbf 1_{M_s}-\mathbf 1_{E_s}$ with $\chi(\mathbf 1_{M_s})\le2$. Sum over $B$. $\square$

Reading.
- The junk of a block-sieve scheme is a sum of pieces $\mathbf 1_{E\cap2^B}$ on subcubes that pairwise meet only in weights $\le2$; each piece has the full rank of the third layer on $|B|$ coordinates, so one big block is as hard as the original problem, and blocks of bounded size give cubic cost by covering. A sub-cubic scheme needs cleaners that are *active in unboundedly many block subcubes at once*: if $K(c)\le K$ for all $c$, then $|C|\ge\frac1K\sum_B(\chi(D^{|B|}_3)-2)$, and $\sum_B\chi(D^{|B|}_3)\ge c^*_3\sum_B\binom{|B|}3$ by [[S0309]]. (Conditional on $c^*_3>0$ this is circular; it describes what a counterexample to [[S0351]] inside this class must do.)
- The hexad tile is exactly such sharing at the smallest scale: $s=7$, each piece is one point, $K(s_1)=K(s_2)=3$, and the link $\ell$ is active in no subcube.

### 1.5 Other constructions tried, and where each stops

All identities below were checked by hand at every point of the support; each is an upper bound only.

1. **Linked 2-flat cleaners (PROVED, dominated).** Four 7-sets $B_a=\{p_a\}\cup\bigcup_{b\ne a}S_{ab}$ ($|S_{ab}|=2$, all disjoint, so $|B_a\cap B_b|=2$) have $\sum_aj_a=\mathbf 1_{\{p_1,\dots,p_4\}}$. With a new vertex $z$, $Q=\{p_1,p_2,z\}$, $Q'=\{p_3,p_4,z\}$ and $x=j_1+j_2+\mathbf 1_Q$ (weight 9), the planes $\{j_1,j_2,\mathbf 1_Q,x\}$ with values $(-1,-1,1,1)$ and $\{j_3,j_4,x,\mathbf 1_{Q'}\}$ with values $(-1,-1,-1,1)$ are stabilizer states, and the four sieve pairs plus these two give a 142-edge 3-graph with 10 terms (ratio $14.2$). Cleaners that also cover a triple are worth less than hexad cleaners (Theorem 1.3, the case $J_c=2$).
2. **8-blocks (PROVED, ratio 14).** Put two coordinates on each edge of $K_5$ and let $B_v$ be the 8 coordinates at $v$. The junk of $\mathrm{sv}_{B_v}$ is $\{j_v+e_c:c\in B_v\}$, and for an edge $vw$ carrying $\{c,c'\}$ the four points $j_v+e_c,j_v+e_{c'},j_w+e_c,j_w+e_{c'}$ sum to $0$. So 5 sieve pairs (10 terms) and 10 planar cleaners give $5\cdot56=280$ triples with 20 terms: $\frac1{14}$ again. Each 8-block carries 8 junk points, so it would need 5 or more per cleaner to beat the hexad.
3. **Flat families (PROVED small facts).** If the block vectors $j_v$ form an affine $d$-flat, the whole junk $\sum_v\epsilon_v|j_v\rangle$ is one stabilizer state. But then blocks share triples (Lemma 1.3 forbids $d\ge2$ under pairwise intersections $\le2$). A block with a private triple needs coefficient $1$, and for unimodular junk values $\epsilon_v$ a sum of $2^k\ge2$ of them is even, never $1$, so shared triples are over-covered and must be corrected. The $d=2$ unit (multigraph on 4 vertices with edge multiplicities $3,3,2,2,2,2$) gives 138 triples with 10 terms. The $d=3$ unit (coordinates = the 14 planes of $AG(3,2)$, blocks = its 8 points) has 28 doubly covered triples, one per line; each parallel class of 4 lines gives a zero-sum 4-set of them, so 7 planar corrections: 252 triples, 24 terms. Both are worse than the hexad.
4. **Dimension-3 cleaners (reduction PROVED, design OPEN).** The ceiling $\frac{140}9$ of Theorem 1.3 needs cleaners with four junk points and four links. Every such configuration in which each link lies in exactly two cleaners has this form: a 4-regular simple graph $\Gamma$ (the link graph; two shared links between the same pair of cleaners would give a zero 4-sum of junk points, contradicting Lemma 1.3), a link vector $\lambda_e\in\mathbb F_2^n$ per edge, and blocks $\mathbf 1_{B_{t,e}}=\sum_{e'\ni t,\,e'\ne e}\lambda_{e'}$. Indeed $\sum_{e'\ni t,e'\ne e}\mathbf 1_{B_{t,e'}}=\lambda_e$, so the cleaner at $t$ is the 3-flat $\{\mathbf 1_{B_{t,e}}\}\cup\{\lambda_e:e\ni t\}$. Signs: $-1$ at junk, and $\mp1$ at $\lambda_e$ by an Eulerian orientation of $\Gamma$; a $\pm1$ function on $\mathbb F_2^3$ has degree $\le2$ iff it has an even number of $-1$s, and out-degree $2$ gives $4+2$. What remains is to choose the $\lambda_e$ so that all $B_{t,e}$ are 7-sets with pairwise intersections $\le2$. Necessary conditions: $|\lambda_e+\lambda_{e'}|\ge10$ for $e,e'$ at a common vertex (from $|B_{t,e}\cap B_{t,e'}|\le2$), and $|\Sigma_t+\Sigma_s|\ge10$ for $ts\in E(\Gamma)$, $\Sigma_t=\sum_{e\ni t}\lambda_e$ (from $|B_{t,ts}\cap B_{s,ts}|\le2$). A coordinate $c\in\lambda_e$ lies in $B_{t,e}$ iff it lies in an even number of the four $\lambda$'s at $t$; so with $a_t(e)$ the number of such $c$, $|B_{t,e}\cap B_{s,e}|\ge a_t(e)+a_s(e)-|\lambda_e|$. *Constant-intersection designs (PROVED counts).* If at a vertex the four $\lambda$'s have common weight $w$, pairwise intersection $\mu$ and triple intersection $\nu$, the Venn regions are symmetric ($x_k$ points in each region lying in exactly $k$ sets) and $3w-6\mu+4\nu=7$, $2w-2\mu\ge10$, $x_k\ge0$ force $\nu\equiv1\ (3)$, $\nu\ge1+3x_4$, $8+4\nu\le3\mu\le7+5\nu-3x_4$. The smallest solution $(w,\mu,\nu)=(9,4,1)$ has $x=(0,2,1,0)$, so $a_t(e)=a_s(e)=6$ and $|B_{t,e}\cap B_{s,e}|\ge3$: it always fails. The next, $(13,8,4)$ with $x=(1,0,4,0)$, has $a_t(e)=0$ and passes this test. Two attempts on $\Gamma=K_5$: all 12 Hamiltonian cycles plus the five $K_4$'s as coordinates (type $(9,4,1)$) give $|B_{t,s}\cap B_{s,t}|=6$; the 10 edges plus four copies of each $K_4$ (type $(13,8,4)$) give 7-sets with $|B_{t,s}\cap B_{t,s'}|=2$ and $|B_{t,s}\cap B_{s,t}|=0$, but $|B_{t,s}\cap B_{t',s}|=5$ (the four copies of $K_4$ on $V\setminus s$ lie in every $B_{\cdot,s}$). A realization needs a larger $\Gamma$ and coordinate subgraphs with degrees in $\{0,1,3\}$ that separate these slots. OPEN.
5. **Big blocks, several sieve scales, products.** By 1.4(b) a block of size $s$ carries junk of rank $\ge\chi(D^s_3)-2$, so a second sieve inside it reproduces the problem on $s$ coordinates. Products give $\chi(D^{a+b}_3)\le\chi(D^a_3)+\chi(D^b_3)+\chi(D^a_2)\chi(W_b)+\chi(W_a)\chi(D^b_2)$, which is cubic with every known value. Sub-cubic products would need $\chi(D^a_2)=o(a^2)$, i.e. $c^*_2=0$, which already gives $c^*_3=0$ by [[S0353]].
6. **Hamming large sets.** By 1.4(a) their cleaning is the whole problem. Their junk lies at every odd weight from 5 to $n-4$ and at $\mathbf 1$ ([[S33563]]); all $n-2$ terms contain $\mathbf 1$ and $n-2$ is odd, so at least one cleaner is needed there ([[S33891]]); nothing better is known to me.

## 2 Obstruction

No sub-cubic construction. The constant improves from $\frac1{14}$ to $\frac1{15}$ (Theorem 1.2); [[S0351]] is not threatened by anything found here. What forces cubic, construction by construction:

1. **Bounded terms (PROVED, known).** A decomposition whose terms each contain $\le K$ weight-3 points has $\ge\binom n3/K$ terms. A term whose support misses $E$ contains $\le130$ of them ([[S34672]]). So a sub-cubic decomposition covers all but $o(n^3)$ triples by terms of unbounded dimension, each with $\ge2^{d-5}-1$ points of $E$ above every triple it covers ([[S34131]]), and all of that junk cancels exactly. Every tile packing ([[S0309]]) has bounded terms.
2. **Sieve schemes on bounded blocks (PROVED).** Each block costs its sieve pair, so blocks of size $\le s$ give $\chi\ge\frac2{\binom s3}\binom n3$ before any cleaning; 7-blocks give $\ge\frac2{35}$, and with planar cleaners $\ge\frac1{15}$, attained (Theorem 1.3).
3. **Sieve schemes on unbounded blocks (PROVED reduction).** The junk on a block of size $s$ has rank $\ge\chi(D^s_3)-2$, seen inside that block's subcube alone (1.4(b)). So big blocks only move the problem into the block, and a scheme beats the layer constant of its own blocks only if cleaners are active in unboundedly many block subcubes simultaneously. At $s=7$ the junk set is Sidon (Lemma 1.3), so a flat holds at most $s(k)$ junk points, $s(k)$ the largest Sidon set of $\mathbb F_2^k$ ($s(2)=3$, $s(3)=4$); any further sharing must come through links, points off the junk set that cancel between cleaners. That is the exact-cancellation problem of [[S34135]] again, now among cleaners.
4. **Covering families of linear size (PROVED, 1.4(a)).** Hamming large sets, the global sieve pair and five-block flats have cleaning cost $\chi(D^n_3)\pm O(n)$. Their junk is the whole problem; they carry no advantage unless the cleaners are adapted to them, and I found no adapted cleaner.
5. **Products and several sieve scales.** Cubic, or need $c^*_2=0$ (Section 1.5, item 5).

Smallest precise open statements.
- **(S34764)** $\rho^*=\inf_{\mathcal B}\chi(\sum_{B\in\mathcal B}|\mathbf 1_B\rangle)/|\mathcal B|$ over finite families of 7-sets with pairwise intersections $\le2$. PROVED: $c^*_3\le\frac{2+\rho^*}{35}$ and $\rho^*\le\frac13$ (hexads). Is $\rho^*=0$? A yes gives $c^*_3\le\frac2{35}$. The junk sets are Sidon; no lower bound on $\chi(\mathbf 1_J)$ for Sidon sets $J$ beyond $\chi\ge2$ is known to me (for $J=\{e_1,\dots,e_n\}$ it is $\lceil n/2\rceil$, [[S0030]]).
- The dimension-3 cleaner design of Section 1.5, item 4. A realization gives $\rho\le\frac14$, $c^*_3\le\frac9{140}$.
- For the goal direction nothing new: a counterexample to [[S0351]] must, in any block-sieve form, have cleaners shared by unboundedly many block subcubes. I have no candidate.

Not used: 2-adic arguments (none); NORM-BASED arguments (none).

## Hand-back

Line 69 (adversary): no sub-cubic construction; [[S0351]] ($c^*_3>0$) stands. By hand, exact identities, no 2-adic, nothing NORM-BASED. Cards in `cards-69/`, S34760–S34764 (S34765–S34789 unused).
- PROVED (S34761) **new record $c^*_3\le\frac1{15}$**: $\chi(D^n_3)\le(\frac1{15}+o(1))\binom n3$, improving $\frac1{14}$ (S0064) and $\frac1{12}$ (S0312). Tile: the 21 edges of $K_6\cup C_6$ as vertices, $B_a$ = edges at $a$ (7-sets, pairwise meeting in 1 or 2), $H_6=\bigcup\binom{B_a}3$ (210 triples). Six sieve pairs give $\mathbf 1_{H_6}$ plus the junk points $\mathbf 1_{B_a}$, which sum to 0 and are cleaned by two stabilizer planes sharing the link $\ell=\mathbf 1_{B_1}+\mathbf 1_{B_2}+\mathbf 1_{B_3}$ (weight 11): $\chi(H_6)\le14$. Then S0309.
- PROVED (S34760) hexad lemma: six distinct points with zero sum (any signs) have stabilizer rank $\le2$.
- PROVED (S34762) ceiling for 7-block sieve schemes (pairwise intersections $\le2$): junk points are Sidon (no zero 4-sum, 3-sums of weight $\ge9$); with cleaners of dimension $\le2$, $|H|\le15|T|$ (hexad tile tight; pure cleaners cost $\ge N/3$); with dimension $\le3$, $|H|\le\frac{140}9|T|$; with pure cleaners always $|H|<\frac{35}2|T|$. A 7-block scheme whose blocks cover almost all triples is cubic with $c\ge\frac2{35}$.
- PROVED (S34763) (a) transfer: cleaning any $r$-term covering family costs $\chi(D^n_3)\pm r$, so cleaning a Hamming large set costs $\chi(D^n_3)\pm(n-2)$, the whole problem (same for the global sieve pair, five-block flats). (b) In any block-sieve scheme, the cleaners active in the subcube of a block $B$ number $\ge\chi(D^{|B|}_3)-2$: big blocks only move the problem inside the block, and beating the layer constant needs cleaners shared by unboundedly many block subcubes.
- PROVED, dominated examples: linked cleaners (142 triples, 10 terms), 8-blocks on $K_5$ (280/20, ratio 14), flat families of 7-blocks (138/10, 252/24). Dimension-3 cleaners reduce to a link-graph design; the constant-intersection type $(9,4,1)$ provably fails, others OPEN (would give $\frac9{140}$).
- What forces cubic: bounded terms cover $O(1)$ triples (S34672); sieve pairs cost 2 per block; junk on big blocks has full layer rank inside the block; 7-block junk is Sidon, so sharing beyond factor 3 (planes) or 4 (3-flats) needs links cancelling between cleaners, which is the exact-cancellation problem of S34135 again.
- OPEN (S34764): $\rho^*=\inf\chi(\sum_B|\mathbf 1_B\rangle)/|\mathcal B|$ over 7-set packings; proved $c^*_3\le\frac{2+\rho^*}{35}$, $\rho^*\le\frac13$; $\rho^*=0$ would give $c^*_3\le\frac2{35}$. No lower bound for indicators of Sidon sets beyond 2 is known to me.
