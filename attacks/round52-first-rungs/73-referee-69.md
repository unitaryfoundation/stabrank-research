# Line 73 (referee of line 69): sub-cubic third layer, the 1/15 tile

Status: DONE. **The new record $c^*_3\le\frac1{15}$ (S34761) is Correct**, checked on explicit labels at every point of every support. S34760, S34762 and S34764 are Correct, with Description fixes for S34762. S34763's Statement is Correct, but its Reading is wrong: "sub-cubic needs unboundedly shared cleaners" fails for the one-block scheme. The corrected form is in fix card S34880.

Object: `69-subcubic-third-layer.md` and `cards-69/` (S34760–S34764). Ids for fix cards: S34880–S34909 (`cards-73/`).

## 0 Inputs read

- `00-brief.md`; line 69 in full; its five cards S34760–S34764.
- Ledger: [[S0309]] (and its referee note in History), [[S0312]], [[S0064]] with `attacks/round23-capture/REPORT.md` (the 1/14 tile, lines 867–870), [[S0351]].
- Round 52: `56-referee-47.md` in full (checks of [[S34131]], [[S34132]]); cards [[S34132]], [[S34672]], [[S34671]], [[S33563]], [[S33891]]; `68-bounded-E-multiplicity.md` (headings and the tile remarks of 1.3; nothing there bears on line 69).
- Novelty grep: no card or round file other than line 69 states $c^*_3\le\frac1{15}$ or anything below $\frac1{14}$; INDEX lists only [[S0064]] and [[S0312]] as upper bounds at $k=3$.

Notation as in line 69: $O_B$ = odd vectors supported in $B$ (padded by $0$ outside $B$), $\mathrm{sv}_B=\frac12\mathbf 1_{O_B}+\frac i2S^{\otimes n}\mathbf 1_{O_B}$, $j_B=\mathbf 1_B$, $M=\{|x|\equiv3\ (4)\}$, $E=M\setminus L_3$.

All checks by hand. No computation, no 2-adic arguments, nothing NORM-BASED.

## 1 S34761: the hexad tile, $c^*_3\le\frac1{15}$

Verdict: **Correct.** Every step rechecked on explicit labels. No fix card. One cosmetic wording point (1.6).

### 1.1 The tile written out

Coordinates (21): the 15 edges $ab$ of $K_6$ and six second copies $12',23',34',45',56',61'$ of the cycle edges.

| block | 7 coordinates |
|---|---|
| $B_1$ | $12,13,14,15,16,12',61'$ |
| $B_2$ | $12,23,24,25,26,12',23'$ |
| $B_3$ | $13,23,34,35,36,23',34'$ |
| $B_4$ | $14,24,34,45,46,34',45'$ |
| $B_5$ | $15,25,35,45,56,45',56'$ |
| $B_6$ | $16,26,36,46,56,56',61'$ |

Each row has 5 $K_6$-edges and 2 cycle copies: $|B_a|=7$. All 15 intersections, listed: $B_1\cap B_2=\{12,12'\}$, $B_2\cap B_3=\{23,23'\}$, $B_3\cap B_4=\{34,34'\}$, $B_4\cap B_5=\{45,45'\}$, $B_5\cap B_6=\{56,56'\}$, $B_6\cap B_1=\{16,61'\}$ (size 2); the other nine are the single $K_6$-edge $ab$ (size 1). An edge lies in $B_a$ iff $a$ is an end, so $B_a\cap B_b$ is the set of edges between $a$ and $b$, as the file says.

### 1.2 $|H_6|=210$, no triple twice

A triple in $\binom{B_a}3\cap\binom{B_b}3$ is a 3-subset of $B_a\cap B_b$, which has $\le2$ elements. So the six triple sets are pairwise disjoint and $|H_6|=6\binom73=210$. $H_6$ is an ordinary (simple) 3-graph on the 21 coordinates. Checked.

### 1.3 Sieve pairs on a 7-set

$S^{\otimes n}|x\rangle=i^{|x|}|x\rangle$, so $\mathrm{sv}_B(x)=\frac12(1+i\cdot i^{|x|})$ for $x\in O_B$ and $0$ elsewhere. At odd weights $1,3,5,7$: $i\cdot i^{w}=i^{w+1}=-1,1,-1,1$, values $0,1,0,1$. Hence $\mathrm{sv}_B=\mathbf 1_{\binom B3}+|j_B\rangle$ exactly: nothing outside the subcube $2^B$ (both terms are supported in $O_B$), and outside the layer $L_3$ only the single point $j_B$ (weight 7). This is [[S34132]] applied on the 7 qubits of $B$, padded by $|0\rangle$. Both terms are stabilizer states: $O_B$ is a coset of the even code of $\mathbb F_2^B$ (cut out by $x_i=0$, $i\notin B$, and one parity equation), and $i^{|x|}\mathbf 1_{O_B}$ is a $Z$-type Pauli projection of $(|0\rangle+i|1\rangle)^{\otimes n}$. Checked.

So $\sum_a\mathrm{sv}_{B_a}=\mathbf 1_{H_6}+\sum_a|j_a\rangle$, using disjointness of the triple sets and $j_a\ne j_b$ ($|B_a\triangle B_b|=14-2|B_a\cap B_b|\ge10$). Also $j_a\notin O_{B_b}$ for $b\ne a$, since $B_a\not\subseteq B_b$.

### 1.4 Zero sum, the link, the two cleaners

Every coordinate is an edge with exactly two ends, so it lies in exactly two blocks: $\sum_aj_a=0$. The six $j_a$ are distinct.

$\ell=j_1+j_2+j_3$, computed from the table: multiplicity 2 for $12,13,23,12',23'$; multiplicity 1 for $14,15,16,24,25,26,34,35,36,34',61'$. So $\ell$ = these 11 coordinates, the edges with exactly one end in $\{1,2,3\}$ ($K_{3,3}$ plus $34',61'$). Recomputed $j_4+j_5+j_6$ from rows 4–6: multiplicity 2 for $45,46,56,45',56'$, multiplicity 1 for the same 11. Equal, as it must be. $|\ell|=11$: not a triple, not of weight 7, and not supported in any $B_a$ (11 > 7), so no sieve term is nonzero at $\ell$.

$P_1=\{j_1,j_2,j_3,\ell\}$, $P_2=\{j_4,j_5,j_6,\ell\}$: four distinct points with zero sum, hence affine planes ($j_1+\langle j_1+j_2,j_1+j_3\rangle$, the two directions distinct and nonzero). $P_1\cap P_2=\{\ell\}$. $s_1=-\mathbf 1_{P_1}$ is a stabilizer state. For $s_2$: with $(\alpha,\beta)\mapsto j_4+\alpha(j_4+j_5)+\beta(j_4+j_6)$ the points are $j_4,j_5,j_6,\ell$ at $(0,0),(1,0),(0,1),(1,1)$, values $-1,-1,-1,+1$, i.e. $-(-1)^{\alpha\beta}$, a quadratic phase on a plane. Checked.

### 1.5 The identity pointwise, and the count

Let $V=\sum_a\mathrm{sv}_{B_a}+s_1+s_2$. Its support lies in $H_6\cup\{j_1,\dots,j_6\}\cup\{\ell\}$.
- At a triple $Q\in\binom{B_a}3$: $\mathrm{sv}_{B_a}$ gives 1, no other sieve pair is nonzero (disjointness), $s_1,s_2$ vanish (weights 7, 11). $V(Q)=1$.
- At $j_a$: $\mathrm{sv}_{B_a}$ gives 1, the other sieve pairs give 0, exactly one of $s_1,s_2$ contains $j_a$ and gives $-1$. $V(j_a)=0$.
- At $\ell$: sieve pairs 0, $s_1=-1$, $s_2=+1$. $V(\ell)=0$.

So $V=\mathbf 1_{H_6}$ and $\chi(H_6)\le6\cdot2+2=14$. Checked.

### 1.6 The packing step

[[S0309]] (refereed) gives $c^*_3=\inf_H\chi(H)/|E(H)|$ over finite 3-graphs with an edge, and $\chi(D^n_3)/\binom n3\to c^*_3$. $H_6$ is such a 3-graph, so $c^*_3\le\frac{14}{210}=\frac1{15}$ and $\chi(D^n_3)\le(\frac1{15}+o(1))\binom n3$. I also checked that the packing argument applies directly. Near-perfect packing (Frankl–Rödl, Pippenger–Spencer) holds for any fixed 3-graph $H$, so it holds for $H_6$. It gives $b$ edge-disjoint copies $\phi_i(H_6)$ in $K^{(3)}_n$, where $\phi_i:[21]\to[n]$ are injections, plus a leftover $R$ with $|R|=o(n^3)$. Each copy's identity is the tile's identity transported along $\phi_i$ and padded by $|0\rangle$, which maps stabilizer states to stabilizer states. The identity is exact on all of $\mathbb F_2^n$. So the junk and the links of different copies never need to interact: each copy cancels its own. Summing gives $\delta_{n,3}$ with $14b+|R|\le\frac{14}{210}\binom n3+o(n^3)$ terms. Checked.

Novelty: the record improves [[S0064]] ($\frac1{14}$; round 23, two 7-set sieve pairs plus one line cleaner, 70 triples for 5 terms) and [[S0312]] ($\frac1{12}$). Nothing in the ledger or the round files states a value below $\frac1{14}$ at $k=3$. The ratio comparison $\frac{35}{2+1/3}=15$ against $\frac{35}{2+1/2}=14$ is right.

Optimality inside the class (the card's last sentence, via [[S34762]](b)): checked in Section 3.

Cosmetic wording (no card): in the card's Description, "$\ell$ ... lies in no $B_a$" should read "is supported in no $B_a$" ($\ell$ is a vector, the $B_a$ are coordinate sets). One remark (not needed for the card): the second 2-factor $C_6$ can be replaced by two disjoint triangles. A double perfect matching cannot be used, since it gives multiplicity 3 on three pairs.

## 2 S34760: hexad lemma

Verdict: **Correct.** No fix.

- $\ell=j_1+j_2+j_3=j_4+j_5+j_6$ by the zero sum. $\ell\ne j_1$ since that would force $j_2=j_3$, and similarly $\ell\ne j_2,j_3$. $\ell\ne j_4$ since that would force $j_5=j_6$, and similarly $\ell\ne j_5,j_6$. So $\ell\notin J$.
- Four distinct points $a,b,c,d$ with $a+b+c+d=0$ form the plane $a+\langle a+b,a+c\rangle$: the two directions are nonzero and distinct because $b\ne c$. So $P_1,P_2$ are planes, and $P_1\cap P_2=\{\ell\}$ because the $j_a$ are distinct.
- A $\pm1$ function on a plane is $\pm(-1)^{g(\alpha,\beta)}$ with $\deg g\le2$, which is a stabilizer state. So $s_1,s_2$ are stabilizer states for either $\lambda$, and $s_1+s_2=\sum_a\epsilon_a|j_a\rangle$, because the link values $\lambda,-\lambda$ cancel.

Scope remarks (Description only, no card).
- The rank is exactly 2: six points are never an affine flat, so the rank is not 1.
- The signs matter for the proof. For arbitrary complex $\epsilon_a$ the two-plane construction does not extend. A stabilizer state on a plane has all values in $c\{\pm1,\pm i\}$ and cross-ratio $f(00)f(11)/(f(10)f(01))\in\{\pm1\}$, so the values on each plane are constrained, and one free $\lambda$ cannot meet the constraints of both planes in general. I did not decide whether the rank bound itself fails for complex $\epsilon_a$; nothing in line 69 needs that case. The card says $\pm1$, which is right.
- "Six points in general position cost three terms" is exact: an affinely independent 6-set is affinely equivalent to $\{e_1,\dots,e_6\}$ (by a CNOT/X circuit), and $\chi(W_6)=3$ ([[S0030]]).

## 3 S34762: 7-block sieve schemes

Verdict: **Correct** (Statement (a)–(e)). Two fixes, both in the Description (no card): the overreach "every 7-block scheme is cubic" needs the covering hypothesis (3.5), and the purity hypothesis of (e) can be dropped (3.4).

### 3.1 (a) Sidon property

Four blocks with $j_1+\dots+j_4=0$: every coordinate has multiplicity $r_c\in\{0,2,4\}$. Then $\sum_cr_c=28$, and $\sum_c\binom{r_c}2=\sum_{a<b}|B_a\cap B_b|\le12$. But $\binom22=1=\frac22$ and $\binom42=6\ge\frac42$, so $\sum_c\binom{r_c}2\ge14$. Contradiction. Checked.

Three blocks: let $n_t$ be the number of coordinates of multiplicity $t$, and $P=\sum_{a<b}|B_a\cap B_b|=n_2+3n_3$. Then $n_1+2n_2+3n_3=21$ and $|B_1\triangle B_2\triangle B_3|=n_1+n_3=21-2n_2-2n_3=21-2P+4n_3\ge21-12=9$. Checked. Two blocks: $|j_a+j_b|=14-2|B_a\cap B_b|\ge10$ (used below).

Flats: four points of a flat with zero sum is an affine notion, so $A\cap J$ is a Sidon set of $A\cong\mathbb F_2^k$. For $k=2$, at most 3, since a plane's four points sum to 0. For $k=3$, at most 4: five points give 10 pairs but only 7 nonzero differences, two pairs with equal sum are disjoint, and they give a zero 4-sum. Checked. A Sidon 4-subset of a 3-flat is affinely independent, since four points in a plane are the whole plane.

### 3.2 The reduction to a per-cleaner inequality

- Junk: at $j_B$ the target is 0 (weight 7), $\mathrm{sv}_B=1$, and $\mathrm{sv}_{B'}=0$ for $B'\ne B$ (no 7-set contains another). So $\sum_cc(j_B)=-1$, and some cleaner support contains $j_B$: $N\le\sum_cJ_c$. Checked.
- Triples: a triple $Q\in H$ lying in no $\binom B3$ lies in no $O_B$, so every sieve term, not only every pair, vanishes there. Hence some cleaner support contains $Q$, and $|E(H)|\le35N+\sum_cT_c$. This is (d), using that the $\binom B3$ are pairwise disjoint. Checked.
- With $|T|=2N+|C|$ and $35-2R\ge0$: $|E(H)|-R|T|\le(35-2R)N+\sum_cT_c-R|C|\le\sum_c\big((35-2R)J_c+T_c-R\big)$. So the per-cleaner inequality suffices. Checked.

### 3.3 The cases

$R=15$, cleaner supports of dimension $\le2$ (at most 4 points; $J_c\le3$; for dimension $\le1$, $J_c\le2$).
- $J_c=3$: the fourth point of the plane is $j_1+j_2+j_3$, weight $\ge9$, so $T_c=0$. Value 15.
- $J_c\le2$: $5J_c+(4-J_c)\le12$. Checked.

$R=\frac{140}9$ (so $35-2R=\frac{35}9$), dimension $\le3$, $J_c\le4$.
- $J_c=4$: the four junk points are affinely independent and span the 3-flat. The other four points are $p_0+p_1+p_2$-type 3-sums (in coordinates $p_0=0$, $p_i=e_i$, they are $e_1+e_2,e_1+e_3,e_2+e_3,e_1+e_2+e_3$), each of weight $\ge9$. So $T_c=0$, value exactly $\frac{140}9$.
- $J_c=3$: if the support is a plane, $T_c=0$. If it is a 3-flat, the three junk points span a plane $P$ whose fourth point has weight $\ge9$. Two points of the other coset differ by a direction of $P$, i.e. by some $j_a+j_b$ of weight $\ge10$, while two triples differ by weight $\le6$. So $T_c\le1$, value $\le\frac{114}9$.
- $J_c\le2$: $T_c\le8-J_c$, value $\le\frac{26}9J_c+8\le\frac{124}9$.

All checked. The ceilings 15 and $\frac{140}9$ are proved. The hexad tile is in $\mathcal S_7(2)$, pure, with $|E(H)|=210=15\cdot14$: tight.

### 3.4 (e) and the pure ceiling $\frac{35}2$

(e) is correct. Its purity hypothesis is not needed, because $N\le\sum_cJ_c$ holds for all cleaners (3.2) and $J_c\le3$ (resp. 4) holds for every support of dimension $\le2$ (resp. $\le3$). So $|C|\ge N/3$ (resp. $N/4$) for all planar (resp. dimension-$\le3$) cleaners. The Statement as written is true, so this is a Description remark, not a fix.

Pure cleaners of any dimension: $T_c=0$ for all $c$, so $|E(H)|\le35N$, and $|C|\ge1$ once $N\ge1$ (junk must be cleaned). Hence $|E(H)|<\frac{35}2|T|$, strictly, **for $H\ne\emptyset$**: with pure cleaners a nonempty $H$ forces $N\ge1$. For $H=\emptyset$, $T=\emptyset$ the strict inequality reads $0<0$. Cosmetic: the title's "below $\frac{35}2$" should carry "$H\neq\emptyset$".

### 3.5 The $\frac2{35}$ bound and an overreach in the Description

The bold claim of the file (Section 1.3, Reading) is correct as stated there: a 7-block scheme whose blocks cover all but $o(n^3)$ triples has $|T|\ge2N\ge\frac2{35}(1-o(1))\binom n3$ terms. The block triple sets are disjoint, so $35N\ge(1-o(1))\binom n3$. The card's third Description paragraph states the same, correctly.

**Fix (Description, no card).** The card's second paragraph says "the sieve pairs alone force $c\ge\frac2{35}$ for any cleaners, so every 7-block scheme is cubic." Without the covering hypothesis this is not proved, and as an unconditional claim it is equivalent to [[S0351]]. The class allows $N$ small, even $N=0$, with the cleaners doing all the covering, and then it contains every decomposition of $\delta_{n,3}$. Replace by: "if the blocks cover all but $o(n^3)$ triples, the sieve pairs alone cost $\ge(\frac2{35}-o(1))\binom n3$ terms; with cleaners of dimension $\le d$ every term covers $O_d(1)$ triples, so such schemes are cubic whatever the blocks cover." The second clause is true: each cleaner covers $\le2^d$ triples and each sieve pair $\le35$.

Section 2 item 2 of the file ("blocks of size $\le s$ give $\chi\ge\frac2{\binom s3}\binom n3$ before any cleaning") and 1.4(b) Reading ("blocks of bounded size give cubic cost by covering") need the same hypothesis: the blocks must cover all but $o(n^3)$ triples.

## 4 S34763: transfer and block restriction

Verdict: **Statement (a), (b) Correct.** The Reading in the card's Description and three sentences of the file overreach. Fixed in fix card **S34880** (proposition, the correct form of the sharing corollary, with the one-block example) and by the wording in 4.4.

### 4.1 (a) Transfer

$\chi(\psi-\sum_{j\le r}c_ju_j)\le\chi(\psi)+r$ and $\chi(\psi)\le\chi(\psi-\sum_jc_ju_j)+r$, by subadditivity. Correct, and trivial. The consequences check:
- odd Hamming large set ([[S33563]]), $r=n-2$: cleaning cost $\chi(D^n_3)\pm(n-2)$;
- global sieve pair, $r=2$: $|\chi(\mathbf 1_{E_n})-\chi(D^n_3)|\le2$, which is [[S34132]];
- the upper bound $(\frac1{15}+o(1))\binom n3+n$ from S34761.
- "Sub-cubic cleaning of a Hamming large set is equivalent to refuting [[S0351]]": correct. The cost is $\chi(D^n_3)\pm O(n)$, and $\chi(D^n_3)=o(n^3)$ iff $c^*_3=0$ by [[S0309]].

Wording (no card): the five-block flats of [[S34671]] avoid weights 1 and 3, so they are not a *covering* family. The transfer applies to them because it applies to any $r$ stabilizer states, but "and every other covering family of linear size" should read "and any $O(n)$ stabilizer states whatsoever".

### 4.2 (b) Block restriction

- $R_B=\bigotimes_{i\notin B}\langle0|_i$ is a postselection of single qubits, so it sends stabilizer states to stabilizer states or 0. Checked.
- $R_B\mathbf 1_H=\mathbf 1_{H\cap\binom B3}=\mathbf 1_{\binom B3}$, since $H\supseteq\binom B3$. Checked.
- $B'\ne B$: the *pair* $\mathrm{sv}_{B'}=\mathbf 1_{O_{B'}\cap M}$ restricts to vectors supported in $B\cap B'$ of weight $\equiv3$ (4), and there are none, since $|B\cap B'|\le2$. So $R_B\mathrm{sv}_{B'}=0$. Its two terms are individually nonzero after $R_B$ (they live on the odd vectors of $B\cap B'$). That is harmless: the count is over cleaners only. Checked.
- $R_B\mathrm{sv}_B=\mathbf 1_{O_B\cap M}=\mathbf 1_{\binom B3}+\mathbf 1_{E\cap2^B}$. So $\sum_cR_Bc=-\mathbf 1_{E\cap2^B}$, and the nonzero $R_Bc$ decompose a copy of $-\mathbf 1_{E_{|B|}}$. Hence $\#\{c:R_Bc\ne0\}\ge\chi(\mathbf 1_{E_{|B|}})\ge\chi(D^{|B|}_3)-2$, by [[S34132]] on $|B|$ qubits. Checked.
- Edge cases: $|B|\le6$ gives $E_{|B|}=\emptyset$ and the bound $\le0$, trivially true. $|B|=7$ gives $E_7=\{1^7\}$ and $\chi(\mathbf 1_{E_7})=1$, against $\chi(D^7_3)-2\le1$ ([[S34132]]).
- Summing over $B$: $\sum_cK(c)\ge\sum_B\chi(\mathbf 1_{E_{|B|}})\ge\sum_B(\chi(D^{|B|}_3)-2)$. Checked.

### 4.3 The hexad tile in this language

$R_{B_a}s_1\ne0$ iff $j_a\in P_1$ iff $a\le3$. Here $\ell$ (weight 11) and $j_b$ for $b\ne a$ are not supported in $B_a$. So $K(s_1)=K(s_2)=3$, each block has exactly one active cleaner, and the sharper bound $1\ge\chi(\mathbf 1_{E_7})=1$ is attained. As the file says, the link is active in no subcube. Checked.

### 4.4 The overreach: "sub-cubic needs unboundedly shared cleaners" (Wrong as stated)

Three places say the same thing:
- the file's 1.4(b) Reading: "A sub-cubic scheme needs cleaners that are active in unboundedly many block subcubes at once ... it describes what a counterexample to [[S0351]] inside this class must do";
- the file's Section 2, last bullet: "a counterexample to [[S0351]] must, in any block-sieve form, have cleaners shared by unboundedly many block subcubes";
- the card's Description: "a scheme beats the layer constant of its own blocks only if cleaners are shared by unboundedly many block subcubes".

**Counterexample (PROVED).** Take the one-block family $\mathcal B=\{[n]\}$ (allowed: size $\ge3$, no pairs to check) and $H=K^{(3)}_n$. Take $C$ to be an optimal decomposition of $-\mathbf 1_{E_n}$. Then $\delta_{n,3}=\mathrm{sv}_{[n]}+\sum_{c\in C}c$ is a block-sieve scheme with $|T|=2+\chi(\mathbf 1_{E_n})\le\chi(D^n_3)+4$ ([[S34132]]) and $K(c)=1$ for every $c$. So if $c^*_3=0$, which is what a counterexample to [[S0351]] means, there are sub-cubic block-sieve schemes with no sharing at all. If $c^*_3>0$ there are no sub-cubic schemes of any kind. In both cases the sharing condition says nothing about [[S0351]]. The file's own parenthesis ("conditional on $c^*_3>0$ this is circular") sees half of this. The other half, "it describes what a counterexample must do", is false.

**What (b) does give (PROVED, fix card S34880).** Let $K=\max_cK(c)$. Then
$$|T|\ \ge\ 2|\mathcal B|+\frac1K\sum_{B}\chi(\mathbf 1_{E_{|B|}})\ \ge\ 2|\mathcal B|+\frac1K\sum_B\big(\chi(D^{|B|}_3)-2\big).$$
So a scheme improves on "decompose each block's junk separately" by at most the factor $K$. That is the correct reading of "beats the layer constant of its own blocks only through sharing". It is a statement about the scheme compared with its blocks' own ranks, not about $c^*_3$. The one-block example shows it is attained at $K=1$. The hexad tile shows the gain is real at $K=3$ and is also attained there. Each cleaner is shared by three blocks, and $|C|=2=\frac13\sum_{a=1}^6\chi(\mathbf 1_{E_7})$, against 6 cleaners for separate cleaning.

Corrected wording for the card Description (replacing its last paragraph's final clause): "...so with $K=\max_cK(c)$ the cleaners number at least $\frac1K\sum_B\chi(\mathbf 1_{E_{|B|}})$: a scheme beats separate cleaning of its blocks by at most the factor $K$. This does not constrain counterexamples to [[S0351]]: the one-block scheme $\mathcal B=\{[n]\}$ has $K=1$ and is sub-cubic iff $c^*_3=0$ ([[S34880]])." The two sentences of the file should be struck or replaced the same way.

## 5 S34764: $\rho^*$

Verdict: **well-posed; the proved parts are Correct.** No fix card.

- $c^*_3\le\frac{2+\rho(\mathcal B)}{35}$. The $\binom B3$ are disjoint and $\mathrm{sv}_B=\mathbf 1_{\binom B3}+|j_B\rangle$ (1.3). Adding a $\chi(\mathbf 1_J)$-term decomposition of $-\mathbf 1_J$ (same rank as $\mathbf 1_J$) decomposes the 3-graph $\bigcup_B\binom B3$, which has $35|\mathcal B|$ edges, with $(2+\rho)|\mathcal B|$ terms. Then [[S0309]]. Checked. Taking the infimum gives $c^*_3\le\frac{2+\rho^*}{35}$.
- $\rho^*\le\frac13$: the hexad family has $\rho=\frac26$, and $(2+\frac13)/35=\frac1{15}$. The pair family has $\rho=\frac12$, giving $\frac1{14}$. Checked.
- "Flats inside $J$ have at most 2 points", meaning flats *contained in* $J$, follows from Sidon. So a decomposition all of whose supports lie in $J$ has $\ge|J|/2$ terms, and $\rho<\frac12$ needs links. The bounds $|J|/3$ and $|J|/4$ for supports of dimension $\le2$, $\le3$ also check (3.1, 3.4).
- "Is $\rho^*=0$?" is a precise question. It concerns a constant, and is unrelated to [[S0351]] in either direction: a yes gives only $c^*_3\le\frac2{35}$. Priority low is right.

On the Description's "I know no lower bound beyond 2 for Sidon sets". Here is a small one (PROVED, not carded, offered for the Description): **a Sidon set $J$ with $\chi(\mathbf 1_J)\le2$ has $|J|\le64$.** Proof. Suppose $\mathbf 1_J=s_1+s_2$, with supports $A_1,A_2$.
- Case $A_1\ne A_2$, say $A_1\not\subseteq A_2$. Then $A_1\setminus A_2\subseteq J$ contains a coset of a hyperplane of $A_1$, a flat inside $J$, so $\dim A_1\le2$. Either $A_2\subseteq A_1$, or the same argument gives $\dim A_2\le2$. Either way $|J|\le8$.
- Case $A_1=A_2=A$, $\dim A=d$, $J\ne\emptyset$. The ratio $s_2/s_1$ on $A$ is $\kappa\,i^{\lambda}(-1)^Q$, with $\lambda$ affine and $Q$ quadratic in affine coordinates. (With $s_k=c_ki^{l_k}(-1)^{q_k}$: $i^{l_2-l_1}=i^{l_1\oplus l_2}(-1)^{l_1+l_1l_2}$.) $J$ is the complement in $A$ of the level set $\{i^\lambda(-1)^Q=-1/\kappa\}$. Let $A'$ be a level set of $\lambda$ that meets $J$. It is $A$ or a hyperplane of $A$, so $m:=\dim A'\ge d-1$, and $i^\lambda$ is constant on $A'$. Hence $J\cap A'$ is either all of $A'$ or a nonempty level set $\{Q=a\}$ of $Q|_{A'}$.
  - If $J\supseteq A'$, then $|A'|\le2$ (Sidon), so $d\le2$.
  - Otherwise $J\cap A'$ has $\ge2^{m-2}$ points: its indicator $1+a+Q$ is a nonzero function of degree $\le2$, and $\mathrm{RM}(2,m)$ has minimum distance $2^{m-2}$. It is also a Sidon set of $A'\cong\mathbb F_2^m$, so $\binom{|J\cap A'|}2\le2^m-1$. At $m=6$ this gives $|J\cap A'|\le11<16$. The gap only grows with $m$, so $m\le5$, $d\le6$, and $|J|\le|A|\le64$.

So $\chi(\mathbf 1_J)\ge3$ for Sidon $|J|>64$. This is weak and changes nothing in the question. Whether $\chi(\mathbf 1_J)\to\infty$ for Sidon sets is open to me too.

## 6 Section 1.5 examples and Section 2 (uncarded)

1. **Linked 2-flat cleaners, 142/10: Correct.** $|B_a|=1+3\cdot2=7$ and $B_a\cap B_b=S_{ab}$, so $\sum_aj_a=\mathbf 1_{\{p_1,\dots,p_4\}}$. $x=j_1+j_2+\mathbf 1_Q$: $j_1+j_2$ has weight 10 ($p_1,p_2$ and $S_{13},S_{14},S_{23},S_{24}$), and adding $Q$ removes $p_1,p_2$ and adds $z$, giving weight 9. Plane 2 has zero sum: $j_3+j_4+x+\mathbf 1_{Q'}=\sum_aj_a+\mathbf 1_Q+\mathbf 1_{Q'}=0$. The total is $\mathbf 1_{\bigcup\binom{B_a}3}+|Q\rangle+|Q'\rangle$, with $Q,Q'\ni z$ outside every block: 142 triples, 10 terms. Checked.
2. **8-blocks on $K_5$, 280/20: Correct.** On an 8-set the weights $\equiv3$ (4) are 3 and 7, so the junk is the eight points $j_v+e_c$. The four points of an edge $vw$ carrying $c,c'$ are distinct and sum to 0, so they form a plane. The 40 junk points are partitioned by the 10 edge planes, no plane point is a triple or lies in another block's subcube, and $|B_v\cap B_w|=2$. Checked.
3. **Flat families, 138/10 and 252/24: Correct.**
   - $d=2$ unit: degrees $3+2+2=7$, two triples each covered twice, corrected by one line term: $140-2=138$ triples, $8+1+1=10$ terms.
   - $d=3$ unit: $p\mapsto j_p$ is affine and injective, since membership in a plane is an affine function of the point. So $J$ is a 3-flat, $|B_p\cap B_q|=3$ (planes through the line $pq$), and each shared triple lies in exactly two blocks (three points of $AG(3,2)$ span a unique plane). A parallel class of lines gives four triples with zero sum: each plane containing the direction holds two of the lines. Total $280-28=252$ triples, $16+1+7=24$ terms.
   - The side sentence "for unimodular junk values a sum of $2^k\ge2$ of them is even, never 1" needs reading. Junk values of one stabilizer state on a flat lie in $c\{\pm1,\pm i\}$, $|c|=1$; a sum of an even number of them is $c(a+bi)$ with $a+b$ even, so its modulus$^2$ is even, never 1. As literally written for arbitrary unimodular numbers it is false ($e^{i\pi/3}+e^{-i\pi/3}=1$). Cosmetic. It is not needed, since every block has a private triple and so has coefficient 1.
4. **Dimension-3 cleaner design: the reduction is Correct, the design is OPEN, as labelled.** In a 3-flat with affinely independent junk $p_0,\dots,p_3$ and $\Sigma=\sum p_i$, the links are $\lambda_i=\Sigma+p_i$. Then $\sum_{i'\ne i}\lambda_{i'}=p_i$, $\sum_{i'\ne i}p_{i'}=\lambda_i$, and $\sum_i\lambda_i=\Sigma$. Two shared links give $p_i+p_k=q_{i'}+q_{k'}$, a zero 4-sum of distinct junk points (junk points are in exactly one cleaner at equality), so $\Gamma$ is simple. A $\pm1$ function on $\mathbb F_2^3$ has degree $\le2$ iff it has an even number of $-1$s, and $4+2=6$ is even. The two necessary conditions check ($\lambda_e+\lambda_{e'}=p_e+p_{e'}$; $B_{t,ts}+B_{s,ts}=\Sigma_t+\Sigma_s$). The Venn equation $3w-6\mu+4\nu=7$ holds at $(9,4,1)$ and $(13,8,4)$. I did not recheck the $K_5$ attempts beyond these counts; nothing is claimed from them.
5. **Products: Correct.** $D^{a+b}_3=\sum_{t=0}^3D^a_t\otimes D^b_{3-t}$, unnormalised. The contrapositive of [[S0353]] as cited in [[S0351]] gives $c^*_2=0\Rightarrow c^*_3=0$. The phrase "sub-cubic products would need $c^*_2=0$" is a heuristic about this recursion, not a theorem; read it as SKETCH.
6. **Hamming large sets.** The transfer part is in 4.1. The parity remark needs the equality regime of [[S33891]] (every triple covered once, which forces coefficients that make the values at $\mathbf 1$ fourth roots of unity), not "any phases". Unchecked beyond that: the list of junk weights is not carded.

Section 2: items 1, 4, 5 are correct readings. Item 1 needs supports odd for [[S34131]], which is WLOG after the Pauli projection $\frac12(1-Z^{\otimes n})$. Item 2 needs the covering hypothesis (3.5). Item 3's last clause and the final bullet are wrong (4.4). The open statements are well-posed. $(2+\frac14)/35=\frac9{140}$ checks.

## 7 Fix cards and adoption

- **S34880** (proposition, proved, `cards-73/`): (i) $|C|\ge\frac1K\sum_B\chi(\mathbf 1_{E_{|B|}})$ when every cleaner is active on $\le K$ blocks; (ii) the one-block scheme $\{[n]\}$ has $K=1$ and $|T|\le\chi(D^n_3)+4$, so sharing does not bear on [[S0351]]. It replaces the Reading of S34763.
- Adopt unchanged: S34760, S34761 (optionally "supported in no $B_a$"), S34764.
- Adopt S34762 with the Description fix of 3.5 (covering hypothesis for "cubic") and, optionally, the remarks of 3.4 ((e) holds without purity; "$H\ne\emptyset$" in the title).
- Adopt S34763 (Statement unchanged) with the Description fix of 4.4 (cite S34880) and 4.1 (five-block flats are not covering).
- Ids S34881–S34909 unused.

## Hand-back

Referee 73 on line 69 (S34760–S34764). Everything checked by hand: no numerics, no 2-adic arguments, nothing NORM-BASED.
- **S34761** ($c^*_3\le\frac1{15}$): **Correct.** I wrote the tile out on explicit labels and checked it:
  - $|B_a|=7$; the intersections are $\{12,12'\},\dots,\{16,61'\}$ (size 2) and nine single $K_6$-edges.
  - The triple sets are disjoint, so there are 210 triples.
  - $\mathrm{sv}_B=\mathbf 1_{\binom B3}+|j_B\rangle$, values $0,1,0,1$ at weights $1,3,5,7$, and zero off $2^B$.
  - $\sum j_a=0$; $\ell$ (11 edges) is recomputed from both triples; the two planes are stabilizer states ($-\mathbf 1$ and $-(-1)^{\alpha\beta}$).
  - The identity holds at every triple, at each $j_a$ and at $\ell$, so $\chi\le14$. The S0309 packing applies (exact per-copy identities).
  - New against S0064 (1/14) and S0312 (1/12).
- **S34760** (hexad lemma): **Correct** ($\ell\notin J$; zero-sum 4-sets are planes; $\pm1$ on a plane is stabilizer). The rank is exactly 2.
- **S34762**: **Correct** ((a) Sidon, the reduction, all cases of 15 and $\frac{140}9$, tightness). Description fix: "every 7-block scheme is cubic" needs "blocks cover all but $o(n^3)$ triples", or bounded cleaner dimension; as written it is equivalent to S0351. Also (e) holds without purity, and $\frac{35}2$ is strict only for $H\neq\emptyset$.
- **S34763**: **Statement Correct** ((a) subadditivity; (b) $R_B$ kills other pairs, leaves $-\mathbf 1_{E_{|B|}}$). **Reading Wrong:** "a sub-cubic scheme / counterexample to S0351 needs cleaners shared by unboundedly many blocks". The one-block scheme $\{[n]\}$ has $K=1$ and $|T|\le\chi(D^n_3)+4$. Correct form: fix card **S34880**. Also, five-block flats are not a covering family.
- **S34764**: **well-posed; proved parts Correct** ($c^*_3\le\frac{2+\rho}{35}$, $\rho^*\le\frac13$). Small addition: Sidon $J$ with $\chi(\mathbf 1_J)\le2$ has $|J|\le64$.
- Section 1.5: examples 1–3 Correct (142/10, 280/20, 138/10, 252/24); the item-4 reduction is Correct and its design OPEN; products are a SKETCH; the item-6 parity needs S33891's equality regime.
- File: `attacks/round52-first-rungs/73-referee-69.md`; fix card `cards-73/S34880` (S34881–S34909 unused).
