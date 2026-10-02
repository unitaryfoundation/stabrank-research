# Route 4: upper bounds and constructions for $\chi(D^n_2)$

Pure reasoning; every identity checked by hand below. Notation: $\Lambda_2$ = weight-2 layer, a graph tile $E\subseteq\Lambda_2$, $\Psi_E=\mathbf 1_E$, $\mathrm{eff}=\lvert E\rvert/\chi$. $V_{\rm even}(S)$ = even-weight vectors supported in $S$. A stabilizer state = $c\,i^{\ell(x)}(-1)^{q(x)}\mathbf 1_A(x)$, $A$ a flat, $\ell$ affine-$\mathbb Z_4$ (sum of coordinates), $q$ quadratic. A signed indicator $\mathbf 1_{P}-\mathbf 1_{N}$ on a flat $P\sqcup N$ is a stabilizer state iff $\mathbf 1_N$ is (the restriction of) a polynomial of degree $\le2$ on the flat.

## Plan

1. General principle: bookkeeping for "sieve + corrections" tiles; where can junk go? Try to find tiles with $\mathrm{eff}>16/3$ (several merge terms; two sieves sharing junk; non-$V_{\rm even}$ flats).
2. Small $n$: try $\chi(D^7_2)\le5$, $D^8_2\le6$, $D^9_2\le7$, ... by hand constructions.
3. Table $n\le16$ of best upper bounds (explicit tilings), conjectured formula.

## Log

### Entry 1. Toolkit of cheap stabilizer states (Proved, elementary)

(T1) Any two distinct points $p\ne q$ form a 1-flat $p+\{0,p+q\}$; any amplitudes $(a,\pm a)$ or $(a,\pm i a)$ on it give a stabilizer state. So **any two target points cost one term**, with signs $(+,+)$, $(+,-)$ or $(-,-)$. In particular two weight-2 points (any two edges), an edge and a junk point (value $+1,-1$), or two junk points (value $-1,-1$).

(T2) A 2-flat inside $\Lambda_2$ is a 4-cycle $\{a,b\}\times\{c,d\}$ (paper Prop. `prop:rank1`); cost one term.

(T3) If $A$ is a 3-flat and $T\subseteq A$ has even size, then $\mathbf 1_T$ has degree $\le2$ on $A$ ($\mathrm{RM}(2,3)$ = even-weight code), so $\mathbf 1_T=\tfrac12(\mathbf 1_A-(-1)^{\mathbf 1_T}\mathbf 1_A)$ has rank $\le2$, and $\mathbf 1_{A\setminus T}-\mathbf 1_T=(-1)^{\mathbf 1_T}\mathbf 1_A$ has rank $1$.

(T4) Mod-4 sieve (paper `lem:sieve`): on $A=V_{\rm even}(S)$, $\tfrac12\mathbf 1_A-\tfrac12(-1)^{e_2(x)}\mathbf 1_A=\mathbf 1_{\{x\in A:\ \lvert x\rvert\equiv2\ (4)\}}$. Hand check: $e_2(x)=\binom{\lvert x\rvert}2$ mod 2, which for even $\lvert x\rvert=0,2,4,6,8$ is $0,1,0,1,0$; the combination is $\tfrac12(1-(-1)^{e_2})$, i.e. $1$ iff $e_2$ odd iff $\lvert x\rvert\equiv2\pmod 4$. For $\lvert S\rvert=5$: $\Psi_{K_5}$ exactly; for $\lvert S\rvert=6$: $\Psi_{K_6}+\delta_{1_S}$ (one junk point $1_S$).

(T5) Cost bookkeeping. If $E(K_n)$ is split into edge-disjoint blocks $K_5$ and $K_6$ (pairwise sharing $\le1$ vertex) and a leftover edge set $L$, then
$$D^n_2=\sum_{\text{blocks}}(\text{sieve pair})\ +\ \big(\mathbf 1_L-\textstyle\sum_{K_6\text{ blocks }B}\delta_{1_B}\big),$$
because every weight-2 string lies in exactly one block or in $L$, and two sieve supports $V_{\rm even}(B)$, $V_{\rm even}(B')$ with $\lvert B\cap B'\rvert\le1$ meet only in $0$, where each sieve pair vanishes ($e_2(0)=0$). Hence
$$\chi(D^n_2)\ \le\ 2\,\#\text{blocks}\ +\ c_4\ +\ \Big\lceil\tfrac{\lvert L\rvert-4c_4+\#K_6\text{-blocks}}2\Big\rceil,$$
where $c_4$ is the number of pairwise disjoint 4-cycles packed into $L$, and the remaining edges and all junk points are paired arbitrarily by (T1). **(Proved.)**

(Coordinator note received: no Bash at all from here on; only Read/Write/Edit. Complied.)

### Entry 2. NEW RECORD TILE: two $K_6$'s with their junk points on one line, $\mathrm{eff}=6$ (Proved)

**Theorem 2.1.** Let $S_1,S_2$ be 6-sets with $\lvert S_1\cap S_2\rvert\le1$ and $G=K_6(S_1)\cup K_6(S_2)$ (30 edges). Then
$$\Psi_G=\Big[\tfrac12\mathbf 1_{A_1}-\tfrac12(-1)^{e_2}\mathbf 1_{A_1}\Big]+\Big[\tfrac12\mathbf 1_{A_2}-\tfrac12(-1)^{e_2}\mathbf 1_{A_2}\Big]-\big(\delta_{1_{S_1}}+\delta_{1_{S_2}}\big),\qquad A_l=V_{\rm even}(S_l),$$
so $\chi(G)\le5$ and $\mathrm{eff}(G)\ge30/5=6>16/3$. Hence
$$c^\ast\le\frac{\chi(G)}{2\lvert E(G)\rvert}=\frac5{60}=\frac1{12}=0.0833\ \ (\text{was }3/32=0.09375),\qquad \chi(D^n_2)\le\frac{n^2}{12}+o(n^2).$$

*Hand check.* Terms: (i) each bracket is two stabilizer states ($A_l$ a flat, $e_2$ quadratic). (ii) The last term has support $\{1_{S_1},1_{S_2}\}$, two distinct points, a 1-flat, with constant amplitude $-1$: a stabilizer state. Pointwise, by classes:
- $x=0$: lies in $A_1$ and $A_2$; each bracket is $\tfrac12-\tfrac12(-1)^0=0$. Total $0$. ✓
- $x\in A_1\setminus\{0\}$, $\lvert x\rvert=2$ (an edge of $K_6(S_1)$): not in $A_2$ (its support is not inside $S_2$, since $\lvert S_1\cap S_2\rvert\le1$); bracket 1 gives $\tfrac12-\tfrac12(-1)^{1}=1$; not $1_{S_l}$. Total $1$. ✓
- $x\in A_1$, $\lvert x\rvert=4$: $e_2=\binom42=6$ even, bracket $0$; not in $A_2$. Total $0$. ✓
- $x=1_{S_1}$: $e_2=\binom62=15$ odd, bracket 1 gives $1$; last term $-1$; not in $A_2$ ($6>1$). Total $0$. ✓
- Symmetrically for $A_2$. Points outside $A_1\cup A_2$: all terms $0$; such a point is not an edge of $G$. ✓
- $A_1\cap A_2=\{x \text{ even},\ \mathrm{supp}\,x\subseteq S_1\cap S_2\}=\{0\}$ (a single vertex supports no nonzero even vector). ✓

So the sum is exactly $\sum_{e\in E(G)}\delta_e$. $\square$

*Remark.* This is the same principle as the paper's Theorem `thm:tile16`: there the junk point $1_S$ shares a line with a pendant edge (bonus 1 edge for the line); here it shares a line with **another sieve's junk point** (bonus: half a term saved). A $K_6$ block effectively costs $2+\tfrac12$ terms for 15 edges.

**Corollary 2.2 (Proved).** $\chi(D^{31}_2)\le78$. Take the 31 lines of $PG(2,5)$, an $S(2,6,31)$: every pair of points lies in exactly one line, two lines meet in exactly one point. Apply (T5) with 31 $K_6$ blocks, $L=\emptyset$, 31 junk points paired into 15 lines plus 1 point: $2\cdot31+16=78$. Note $\binom{31}2/6=77.5$, so this equals $\lceil n(n-1)/12\rceil$. More generally for every $n$ admitting an $S(2,6,n)$ with $b=n(n-1)/30$ blocks, $\chi(D^n_2)\le 2b+\lceil b/2\rceil=\lceil n(n-1)/12\rceil$ (using $\lceil 5b/2\rceil$).

### Entry 3. Why junk pairing stops at $\mathrm{eff}=6$ for $K_6$ blocks (Proved for the family)

**Lemma 3.1 (Proved).** Let $S_1,\dots,S_t$ be 6-sets, pairwise $\lvert S_i\cap S_j\rvert\le1$, and $j_i=1_{S_i}$. If $\sum_{i\in I}j_i=0$ for a nonempty $I$ then $\lvert I\rvert\ge7$.
*Proof.* Fix $i\in I$. Each $v\in S_i$ is covered an even number of times by $\{S_k\}_{k\in I}$, so by some $k\in I\setminus\{i\}$; two distinct $v,v'\in S_i$ cannot use the same $k$ since $\lvert S_i\cap S_k\rvert\le1$. So $\lvert I\rvert-1\ge6$. $\square$
In particular the junk set $J=\{j_i\}$ is a Sidon set (no 4 distinct points sum to $0$) and has no 6-term zero sums.

**Lemma 3.2 (Proved).** A flat $F$ of dimension $\ge1$ containing $\ge2$ junk points and one edge $a$ does not exist unless $F$ is a line (so: a flat containing 2 junk points and further target points is impossible).
*Proof.* If $\dim F\ge2$ and $j_1,j_2,a\in F$, then $j_1+j_2+a\in F$ and the plane $\{j_1,j_2,a,j_1+j_2+a\}$ lies in $F$; for $F\cap(\text{targets})$ to be the support we need $j_1+j_2+a$ to be an edge or junk. $\lvert j_1+j_2\rvert\ge10$, so $j_1+j_2+a$ has weight $\ge8$: not an edge; if it were a junk $j_3$ we would get $j_1+j_2+j_3=a$, but $\lvert S_1\triangle S_2\triangle S_3\rvert\ge18-2\cdot3=12$. $\square$
(Similarly a plane $\{j,a,b,c\}$ with one junk and three edges needs $a+b+c=1_S$, i.e. a perfect matching of $S$, whose edges are already in the block; this is the paper's remark after `prop:merge`.)

**Lemma 3.3 (Proved).** A rank-2 term $-\mathbf 1_{T'}$ ($T'$ a quadratic level set on a flat $A'$) with $T'\subseteq J$ has $\lvert T'\rvert\le4$.
*Proof.* Level sets that are flats of dim $\ge2$ contain 2-flats (excluded by Sidon). Non-flat level sets on $\dim A'=m$ have size $\ge3\cdot2^{m-3}$ (paper, Cor. S3 in round 7). $m=3$: even subsets of an 8-point 3-flat of size 6 contain the 3 planes avoiding the 2 missing points (count: $14-7-7+3=3$), excluded; size 4 allowed. $m=4$: sizes $6$ (elliptic quadric; hand check with $Q=x_1x_2+x_3x_4+x_3+x_4$: zeros $\{0000,1000,0100,1110,1101,1111\}$, whose total sum is $1100+1100=0$, a 6-term zero sum, excluded by Lemma 3.1, and all elliptic quadrics are affinely equivalent), $10$ or $12$ (exceed the Sidon bound $\binom s2\le15$, $s\le6$). $m\ge5$: $\binom{3\cdot2^{m-3}}2>2^m-1$, again beyond Sidon. $\square$

**Consequence.** In any decomposition built from $K_5$/$K_6$ sieve pairs on edge-disjoint blocks plus signed indicators on flats and rank-2 level-set terms, each junk point costs at least $\tfrac12$ term, and each such term carries at most one edge together with junk. So a $K_6$ block costs $\ge2.5$ terms for 15 edges; $\mathrm{eff}\le6$ within the family. Beating 6 needs junk killed at sub-$\tfrac12$ cost by genuinely higher-rank pieces, i.e. $\chi(\sum_{i\le t}\delta_{j_i})<t/2$ for a Sidon, 6-free point set (for linearly independent points it is $\approx t/2$ by $\chi(W_t)=\lceil t/2\rceil$). **Open lead.**

### Entry 4. Other sieves: accounting shows $K_6$ is the best single block (Sketch/Proved as stated)

A sieve on a $d$-flat with level set $T$, $e=\lvert T\cap\Lambda_2\rvert$ edges and $j=\lvert T\rvert-e$ junk points, with junk paid at $\tfrac12$ each, has $\mathrm{eff}=e/(2+j/2)$; $>6$ iff $e>12+3j$. Non-flat level sets have $\lvert T\rvert\in\{2^{d-1}\pm2^{d-1-h}\}\cup\{2^{d-1}\}$, $\lvert T\rvert\ge3\cdot2^{d-3}$, and $e\le\max(\binom{d+1}2,\lfloor(d+2)^2/4\rfloor)$ (round 4 F1). Hand table:
- $d=4$: $\lvert T\rvert\in\{6,8,10,12\}$, $e\le10$: $e>12$ impossible.
- $d=5$: $\lvert T\rvert=12$: $j=12-e$, need $e>12+36-3e$, $e>12$: impossible ($e\le12$, and $e=12,j=0$ is a rank-2 tile of 12 edges, excluded by the paper's Thm `prop:rank2`). $\lvert T\rvert=16$: need $e>12+48-3e$, $e\ge16$: impossible ($e\le15$; $e=15$ is $K_6$ with $\mathrm{eff}=6$ exactly). $\lvert T\rvert\ge20$: worse.
- $d=6$: $\lvert T\rvert\ge24$: need $4e>84$, $e\ge22>21$. Impossible. $d\ge7$: $\binom{d+1}2$ vs $3\cdot2^{d-3}$: hopeless.
So **among single sieves with half-cost junk, $K_6$ (eff exactly 6) is optimal (Proved, given the half-cost junk model).**

Variant with fresh-edge merges: a junk pair $\{1_{acde},1_{bcde}\}$ (sum $=ab$) lies in the 3-flat $\mathrm{aff}(K_{2,3}(\{a,b\},\{c,d,e\}))$ whose other 6 points are the edges of that $K_{2,3}$; likewise $\{0,1_{pqrs}\}$ with $K_4(pqrs)$. Hand check for $K_{2,3}$: $ac+\mathrm{span}(cd,ab,ce)=\{ac,ad,bc,ae,bd,be,acde,bcde\}$ ✓. So one rank-1 term kills 2 junk and adds 6 edges, giving $\mathrm{eff}=(e+3j)/(2+j/2)>6$ iff $e>12$. But the fresh edges lie on the vertex set of the junk, hence of the sieve flat, so the whole tile sits inside $K_v$ with $v\le d+c+1$ (paper Lemma `lem:hulldim`); the vertex count kills it: $d=6$ gives $v\le8$ and $\binom82=28<6(2+j/2)$ once $j\ge6$, while $j\ge24-21=3$ and $j$ is even, $j=4$ needs $e\ge20$ on $V_{\rm even}(7)$, where $K_7-$edge has $j=12$ (computed below in Entry 6 notes); $d=5$ caps at $16/3$. **(Sketch: the case list is complete for the graph shapes with $e\ge13$, $d\le6$; I did not write out every disconnected shape.)**

### Entry 5. Explicit small constructions via (T5), all checked by edge count and pointwise classes

Pointwise correctness of every line below follows from (T5): sieve pairs are exact on their blocks and vanish elsewhere; each leftover edge lies in exactly one listed 4-cycle or in one listed line/point; each junk point $1_B$ gets $+1$ from its sieve and $-1$ from exactly one line/point. So it suffices to check (a) blocks pairwise share $\le1$ vertex, (b) the listed pieces partition $E(K_n)$, (c) each 4-cycle is $\{p,q\}\times\{r,s\}$ with all four edges leftover.

Rectangle lemma used for $K_{5,5}$ (hand check): rows $1..5$, columns $1..5$; $R_1=\{1,2\}\times\{1,2\}$, $R_2=\{2,3\}\times\{3,4\}$, $R_3=\{3,4\}\times\{5,1\}$, $R_4=\{4,5\}\times\{2,3\}$, $R_5=\{5,1\}\times\{4,5\}$. Row 1 cells used: $1,2$ ($R_1$), $4,5$ ($R_5$), free $3$; row 2: $1,2$ ($R_1$), $3,4$ ($R_2$), free $5$; row 3: $3,4$, $5,1$, free $2$; row 4: $5,1$, $2,3$, free $4$; row 5: $2,3$, $4,5$, free $1$. Disjoint, 20 cells, free transversal $\{13,25,32,44,51\}$. So $\Psi_{K_{5,5}}$ = 5 four-cycles + 5 single edges, giving $\gamma(5,5)\le5+3=8$ (**new, Proved**; was $\lceil5/2\rceil^2=9$).

- $n=8$, **6** (new vs round 4's 7; agrees with coordinator): $K_6$ on $A=[6]$ (2); 4-cycles $\{7,8\}\times\{1,2\},\{7,8\}\times\{3,4\},\{7,8\}\times\{5,6\}$ (3); line $\{e_7+e_8,\,1_A\}$ with $(+,-)$ (1). Edges $15+12+1=28$ ✓.
- $n=9$, **8** (round 4): $K_5$ on $\{1..5\}$ and on $\{5..9\}$ (4); $\{1..4\}\times\{6..9\}$ as $\{12,34\}\times\{67,89\}$ four-cycles (4). $10+10+16=36$ ✓.
- $n=10$, **11**: $K_6$ on $[6]$, $K_5$ on $\{6..10\}$ (4); $\{1,2\},\{3,4\}\times\{7,8\},\{9,10\}$ (4 cycles); points $5\text{-}7,5\text{-}8,5\text{-}9,5\text{-}10,1_{[6]}$ paired as 2 lines + 1 point (3). $15+10+16+4=45$ ✓.
- $n=11$, **13** (was 14): $K_6$ on $\{1..6\}$ and $\{6..11\}$ (4); $K_{5,5}=\{1..5\}\times\{7..11\}$ as 5 four-cycles + 5 edges; these 5 edges + 2 junk = 7 points → 4 terms. $15+15+25=55$ ✓; total $4+5+4=13$.
- $n=12$, **14** (was 15): $K_6$ on $\{1..6\}$, $\{7..12\}$ (4); $K_{6,6}$ as $\{12,34,56\}\times\{78,9\,10,11\,12\}$, 9 four-cycles; junk line $\{1_{[6]},1_{\{7..12\}}\}$ $(-,-)$ (1). $30+36=66$ ✓.
- $n=13$, **18**: windmill $K_5$'s $\{1,2,3,4,5\},\{1,6,7,8,9\},\{1,10,11,12,13\}$ (6); the three $K_{4,4}$ between $\{2..5\},\{6..9\},\{10..13\}$, 4 four-cycles each (12). $30+48=78$ ✓.
- $n=14$, **21**: $K_6$ on $\{1..6\},\{7..12\}$ (4); $K_{6,6}$ (9 cycles); $\{13,14\}\times[12]$ as $\{13,14\}\times$(6 pairs) (6 cycles); points $e_{13}+e_{14}$, two junk → 2 terms. $30+36+24+1=91$ ✓.
- $n=15$, **26**: $K_6$ on $A=\{1,..,6\}$, $B=\{6,..,11\}$, $C=\{1,7,12,13,14,15\}$; $A\cap B=\{6\},A\cap C=\{1\},B\cap C=\{7\}$ (6 terms). With $a=\{2..5\},b=\{8..11\},c=\{12..15\}$ the leftover is exactly $a\times(b\cup\{7\})$, $b\times(c\cup\{1\})$, $c\times(a\cup\{6\})$ (checked pair-type by pair-type: $1$–$b$, $6$–$c$, $7$–$a$ and $a$–$b$, $b$–$c$, $c$–$a$ are the only uncovered types), 60 edges; each $4\times5$ grid = 4 cycles + 4 edges; so 12 cycles + 12 edges + 3 junk = 15 points → 8. Total $6+12+8=26$. $45+60=105$ ✓.
- $n=16$, **28**: $K_6$ on $\{1..6\},\{7..12\}$ (4); $K_{6,6}$ (9); $\{13,14\},\{15,16\}\times$(6 pairs of $[12]$) (12); $K_4(13..16)$ = cycle $\{13,14\}\times\{15,16\}$ (1) + line $\{e_{13}+e_{14},e_{15}+e_{16}\}$ (1); junk line (1). $30+36+48+6=120$ ✓; total $4+9+12+1+1+1=28$.

### Entry 6. The coordinator's target $h=D^7_2-D^7_6$

Note first: with Entry 2, $\chi(h)=3$ would give $\chi(D^8_2)\le5$ ($\mathrm{eff}=5.6<6$, no longer a record) and $\chi(D^7_2)\le5$ (still valuable). Reduced coordinates: $h$ lives on $V_{\rm even}(7)\cong\mathbb F_2^6$ ($y=x_{1..6}$, $x_7=\lvert y\rvert$ mod 2), and becomes
$$h'(y)=+1\ (\lvert y\rvert\in\{1,2\}),\qquad -1\ (\lvert y\rvert\in\{5,6\}),\qquad 0\ \text{else}.$$
So $h'=\underbrace{(D^6_2-\delta_{1^6})}_{\text{on }V_{\rm even}(6)}+\underbrace{(W_6-D^6_5)}_{\text{on }V_{\rm odd}(6)}$.

**6.1 (Proved, new): $\chi(W_6-D^6_5)\le2$.** Let $\varphi(y)=(-1)^{\binom{\lvert y\cap\{1,2,3\}\rvert}2}$ (quadratic: $y_1y_2+y_1y_3+y_2y_3$) and $r(y)=(-1)^{\binom{\lvert y\rvert}2}$. On $V_{\rm odd}(6)$:
$$\tfrac12\varphi\,\mathbf 1_{V_{\rm odd}}+\tfrac12\varphi r\,\mathbf 1_{V_{\rm odd}}=W_6-D^6_5 .$$
Check: $r=+1,-1,+1$ at $\lvert y\rvert=1,3,5$ ($\binom12=0,\binom32=3,\binom52=10$), so the sum is $\varphi\cdot\mathbf 1_{\lvert y\rvert\in\{1,5\}}$. At $y=e_i$: $\lvert y\cap123\rvert\le1$, $\varphi=+1$ ✓. At $y=1+e_i$: $\lvert y\cap123\rvert=3$ ($i\ge4$, $\binom32=3$ odd) or $2$ ($i\le3$, $\binom22=1$ odd), so $\varphi=-1$ ✓. $\square$
(The triangle is essential: a symmetric phase has period 4 in $\lvert y\rvert$ and cannot separate weight 1 from weight 5.)

**6.2 (Proved): $\chi(h)\le5$** ($V_{\rm even}$ part: sieve $+$ point $=3$; $V_{\rm odd}$ part: 2). Not useful for $D^7_2$ (gives 7), recorded for completeness.

**6.3 (Proved): no single phase trick.** There is no stabilizer phase $\Phi$ on $\mathbb F_2^6$ with $\Phi=+1$ on $\lvert y\rvert\in\{1,2\}$ and $\Phi=-1$ on $\lvert y\rvert\in\{5,6\}$ (which would give $h'=\Phi\cdot\mathbf 1_{\lvert y\rvert\equiv1,2\,(4)}$, rank $3$ via the three $\mathbb Z_4$ characters $\tfrac12-\tfrac{1+i}4i^{\lvert y\rvert}+\tfrac{i-1}4i^{-\lvert y\rvert}$; hand check of that Fourier formula: at $w\equiv0,1,2,3$ it gives $\tfrac12-\tfrac{1+i}4+\tfrac{i-1}4=0$, $\tfrac12-\tfrac{(1+i)i}4+\tfrac{(i-1)(-i)}4=\tfrac12-\tfrac{i-1}4+\tfrac{1+i}4=1$, $\tfrac12+\tfrac{1+i}4-\tfrac{i-1}4=1$, $\tfrac12-\tfrac{(1+i)(-i)}4+\tfrac{(i-1)i}4=\tfrac12-\tfrac{1-i}4+\tfrac{-1-i}4=0$ ✓). Proof: $\Phi(e_i)=1$ for all $i$ forces the $i$-linear part to be trivial up to a global phase that would make $\Phi$ non-real at weight 2; so $\Phi=(-1)^Q$, and $Q$ vanishing on weights 1,2 is determined by $Q(0)=c_0$: $c_0=0\Rightarrow Q\equiv0$; $c_0=1\Rightarrow Q=1+w+\binom w2$, which is $0$ at $w=5$ ($1+5+10$). Either way $\Phi(\text{weight }5)=+1$. $\square$

**6.4 (Proved): $h$ is not a difference $\mathbf 1_{T_a}-\mathbf 1_{T_b}$ of two quadratic level sets** (the natural rank-4 shape). $\Lambda_2\subseteq T_a$ forces $\mathrm{aff}(T_a)\supseteq V_{\rm even}(7)$, and $T_a\cap V_{\rm even}(7)$ is a level set of a quadratic on $V_{\rm even}(7)$ equal to 1 on all edges; by the S1 parametrisation $Q=c_0(1+\lvert x\rvert/2)+e_H$ this forces $H=K_7$, so $T_a\cap V_{\rm even}=\Lambda_2\cup\Lambda_6$ ($c_0=0$) or all of $V_{\rm even}$ ($c_0=1$, then $Q\equiv1$ since $\binom w2\equiv w/2$). In the first case a weight-6 point has $\mathbf 1_{T_a}=1$, so $h=-1$ there needs $\mathbf 1_{T_b}=2$; in the second, weight-4 points need $\mathbf 1_{T_b}=1$ and weight-6 points need $2$. Contradiction. $\square$

**6.5 Where a rank-3 decomposition must live (Sketch).** Restricting to $V_{\rm even}(6)$ gives $D^6_2-\delta_{1^6}$, which has no rank-2 decomposition (common support: values $1,0,-1$ would need three 4th roots $r_1,r_2,r_3$ with $r_2$ the midpoint of $r_1,r_3$, impossible; distinct supports: the paper's `prop:rank2general` argument bounds each support by a 3-flat inside $\Lambda_2\cup\{1^6\}$, and such a 3-flat would need 7 pairwise disjoint edges on 6 vertices). So all three terms of a rank-3 decomposition of $h'$ meet $V_{\rm even}$, and if (as round 4 found for $D^6_2$) the $V_{\rm even}$ restriction is forced to be sieve pair $+$ point, the lifts are constant-on-$V_{\rm even}$ up to $(-1)^{c_0(1+w/2)}$, hence affine-phase on $V_{\rm odd}$; checking the values at $0,e_i+e_6$ and the five weight-4 points $[5]\setminus i$ (reduced base $e_6$) shows such a phase is $+1$ at those five points where $-1$ is needed, and the point term can repair only one point. This is route 1's excluded ansatz, re-derived. **No rank-3 or rank-4 decomposition of $h$ found; $3\le\chi(h)\le5$.**

### Entry 7. $D^7_2$: why the sieve-based routes give 6 (Sketch)

Any $V_{\rm even}(7)$-sieve with graph $H=K_7-F$ ($c_0=0$) has junk $J=\{4\text{-sets }S:e_F(S)\text{ odd}\}\cup\{[7]\setminus v:\lvert F\rvert-\deg_F v\text{ even}\}$. Hand counts: $F=\emptyset$: $j=7$; one edge: $10+2=12$; path of 2 edges: $12+5=17$; two disjoint edges: $18+3=21$; triangle: $22+\dots$; star $K_{1,3}$: $10+4=14$. With $c_0=1$ dense $H$ is worse (e.g. $K_7-$edge: $25$ four-sets). So every sieve on $V_{\rm even}(7)$ with $\ge18$ edges has $\ge7$ junk, and the leftover (junk $+$ missing edges) needs $\ge4$ terms by the pairing count unless the junk has flat structure; for $K_7$ the junk is $1+e_v$, a translate of $W_7$, rank 4. Sub-block sieves ($K_6$ + star, $K_5$ + join) also give 6 (Entry 5 style counts: $K_6$: $2+\lceil7/2\rceil$; $K_5$: $2+2$ cycles $\{6,7\}\times\{12\},\{34\}$ $+\lceil3/2\rceil$). **Nothing better than 6 found for $n=7$.**

### Entry 8. Table ($n\le16$) and conjectured formula

| $n$ | edges | old UB (round 4) | new UB | how | lower bound | $\lceil n(n-1)/12\rceil$ |
|---|---|---|---|---|---|---|
| 4 | 6 | 2 | 2 | sieve | 2 (exact) | 1 |
| 5 | 10 | 2 | 2 | sieve | 2 (exact) | 2 |
| 6 | 15 | 3 | 3 | sieve + point | 3 (exact) | 3 |
| 7 | 21 | 6 | 6 | $K_6$ + star | 4 (computer) | 4 |
| 8 | 28 | 7 | **6** | Entry 5 | 4 | 5 |
| 9 | 36 | 8 | 8 | 2 $K_5$ + $K_{4,4}$ | 4 | 6 |
| 10 | 45 | 11 | 11 | $K_6+K_5$ | 5 | 8 |
| 11 | 55 | 14 | **13** | 2 $K_6$ sharing a vertex + $K_{5,5}$ | 5 | 10 |
| 12 | 66 | 15 | **14** | 2 disjoint $K_6$ + junk line + $K_{6,6}$ | 6 | 11 |
| 13 | 78 | — | 18 | windmill of 3 $K_5$ | 6 | 13 |
| 14 | 91 | — | 21 | 2 $K_6$ + 15 cycles | 7 | 16 |
| 15 | 105 | — | 26 | 3 $K_6$ in a triangle | 7 | 18 |
| 16 | 120 | — | 28 | 2 $K_6$ + 21 cycles | 8 | 20 |
| 31 | 465 | — | **78** | $PG(2,5)$, Cor. 2.2 | 15 | 78 |

(Lower bounds $\lceil(n-1)/2\rceil$, plus monotonicity $\chi(D^n_2)\ge\chi(D^{n-1}_2)$ and the computer $\ge4$ at $n=7$.)

**Conjecture 8.1 (low confidence).** $\sup_G\mathrm{eff}(G)=6$, i.e. $c^\ast=1/12$ and $\chi(D^n_2)=\tfrac{n^2}{12}(1+o(1))$; and $\chi(D^n_2)\ge\lceil n(n-1)/12\rceil$ for all $n\ge5$, with equality whenever an $S(2,6,n)$ exists (e.g. $n=31$) and at $n=5,6$. Evidence: exact at $n=5,6$ (where $\lceil n(n-1)/12\rceil=2,3$), consistent with the computer bound at $n=7$ ($=4$), every mechanism found (sieve, merge, junk pairing) is capped at 6 (Entries 3-4), and the formula is attained by the $K_6$-design construction. Against: the record moved from $5$ to $16/3$ to $6$ in three rounds, each time by a cheap trick; and at $n=7..16$ the gap between the formula and the best construction is large (design-theoretic losses at small $n$). If $\chi(D^7_2)=6$ (as the searches suggest), the "equality" half fails at small $n$ and the conjecture should be read as the lower bound only.

## Summary

**Proved (all by hand in this file):**
1. **New record tile, $\mathrm{eff}=6$** (Entry 2): two $K_6$'s sharing at most one vertex, $\chi\le5$ for 30 edges. The two sieve junk points $1_{S_1},1_{S_2}$ lie on a single line and cancel with one term $-(\delta_{1_{S_1}}+\delta_{1_{S_2}})$. Hence $c^\ast\le1/12$ (was $3/32$), i.e. $\chi(D^n_2)\le n^2/12+o(n^2)$. This supersedes the paper's Thm `thm:tile16` and Conj. `conj:eff` ($\mathrm{eff}\le16/3$ is **False**).
2. $\chi(D^{31}_2)\le78=\lceil\binom{31}2/6\rceil$ via $PG(2,5)$; more generally $\chi(D^n_2)\le\lceil n(n-1)/12\rceil$ whenever an $S(2,6,n)$ exists.
3. Improved small bounds: $\chi(D^8_2)\le6$, $\chi(D^{11}_2)\le13$, $\chi(D^{12}_2)\le14$; table for $n\le16$ (Entry 8). Also $\gamma(5,5)=\chi(W_5\otimes W_5)\le8$ (5 disjoint 4-cycles in $K_{5,5}$ plus a transversal).
4. Limits (Entries 3-4): for edge-disjoint $K_6$ blocks the junk set is Sidon with no zero sums of length $<7$, so a rank-$\le2$ level-set term absorbs at most 4 junk points, and flats with 2 junk points carry no edges. Junk therefore costs $\ge\tfrac12$ term in these families, capping them at 6. Among single sieves with half-cost junk, $K_6$ is optimal.
5. Coordinator's target $h=D^7_2-D^7_6$ (Entry 6): $\chi(W_6-D^6_5)\le2$ (new twisted sieve with a triangle phase), so $\chi(h)\le5$. No single phase makes $h$ a twisted mod-4 sieve. $h$ is not a difference of two quadratic level sets. So no rank-3 or rank-4 decomposition was found, and $3\le\chi(h)\le5$.

**Failed:** $\chi(D^7_2)\le5$. All sieve-based routes give 6 (Entry 7, Sketch). $\chi(h)\le4$ was not reached.

**Conjecture (low confidence):** $c^\ast=1/12$, and $\chi(D^n_2)\ge\lceil n(n-1)/12\rceil$ for $n\ge5$, with equality on $S(2,6,n)$ designs.

**Most promising next step:** beat 6 by killing junk at below $\tfrac12$ term per point. Concretely, decide whether $\chi(\sum_{i\le t}\delta_{p_i})<t/2$ is possible for a Sidon point set with no short zero sums, such as the block vectors of a $K_6$-design. Separately, compute $\chi$ of the 5-edge transversal to see whether $\gamma(5,5)\le7$.

---

# Part 2 (coordinator follow-up: beat 6 or cap a broad class)

### Entry 9. Sanity check (d) (hand)

The conjecture "$\mathrm{eff}(G)\le6$ for all $G$" is equivalent to $\chi(D^n_2)\ge\binom n2/6$ for all $n$ (take $G=K_n$; conversely tiles of $K_n$). It needs $M(r)\le6r$ where $M(r)$ = max edges at rank $r$. Known: $M(1)=4\le6$, $M(2)=10\le12$, $M(3)\le16\le18$ (route 5), $M(5)\ge30=6\cdot5$ (Entry 2, tight). At $n=7$: $\binom72/6=3.5$, so the conjecture says $\chi(D^7_2)\ge4$ — the computer value, consistent. At $n=4$: $\lceil1\rceil=1<2$, harmless (the bound is only a lower bound). Rank 4 would need $M(4)\le24$; known $M(4)\ge20$. No contradiction anywhere.

### Entry 10. The slack lemma: every sieve has $e\le12+3j$, with equality only for $K_6$ (Proved)

Let $T$ be a level set of a quadratic on a $d$-flat $A$ (any flat), $e=\lvert T\cap\Lambda_2\rvert$, $j=\lvert T\rvert-e$. Define the **slack** $\sigma(T):=12+3j-e=12+3\lvert T\rvert-4e$.

**Lemma 10.1.** $\sigma(T)\ge0$ always; $\sigma=0$ iff $T$ is the $K_6$ sieve ($\lvert T\rvert=16$, $e=15$); and $\sigma<3$ iff $T$ is the $K_6$ sieve or the $K_5$ sieve ($\sigma=2$, $j=0$).

*Proof (case table).* Inputs: (i) $e\le E(d):=1,2,4,6,10,15,21,28,36,\dots$ for $d=0,1,2,\dots$ ($\binom{d+1}2$ for $d\ge3$; round 4 F1); (ii) possible $\lvert T\rvert$ on a $d$-flat: $0,2^d$, $2^{d-1}$ (then $T$ is a hyperplane or $Q$ nonzero on the radical), $2^{d-1}\pm2^{d-1-h}$ ($1\le h\le d/2$); when $\lvert T\rvert=2^{d-2}$ ($h=1$, minus) $T$ is a single coset, a $(d-2)$-flat.
- $\lvert T\rvert\le12$: $e\le\lvert T\rvert$, so $\sigma\ge12-\lvert T\rvert\ge0$; $\sigma<3$ needs $\lvert T\rvert\in\{10,11,12\}$ and $e\ge\lvert T\rvert-\dots$: explicitly $4e>9+3\lvert T\rvert$ gives $e=\lvert T\rvert\in\{10,12\}$ ($\lvert T\rvert$ even for $d\ge1$), i.e. $j=0$ rank-2 tiles with 10 or 12 edges; 12 is impossible and 10 is $K_5$ (paper Thm `prop:rank2`, `prop:rank2general`). $\sigma=0$ would need $e=\lvert T\rvert=12$: impossible.
- $\lvert T\rvert\ge13$ and $T$ a flat (of dim $d-1$ or $d-2$, size $\ge16$): $e\le E(\log_2\lvert T\rvert)$; for sizes $16,32,64$: $10,15,21<3+\tfrac34\lvert T\rvert=15,27,51$, so $\sigma\ge3\cdot\ldots>3$ (e.g. size 16: $\sigma\ge12+48-40=20$).
- $d=5$, non-flat $\lvert T\rvert\in\{16,20,24\}$: $E(5)=15$. $\lvert T\rvert=16$: $\sigma=60-4e\ge0$, $=0$ iff $e=15$; $\sigma<3$ iff $e=15$. $e=15$ in a 5-flat forces the graph $K_6$ (15 edges with hull dim 5 needs $v\le6$), $A=V_{\rm even}(6)$, $Q=1$ on every edge, hence $Q=\binom{\lvert x\rvert}2$ (the S1 parametrisation with $H=K_6$; $c_0=1$ gives $Q\equiv1$, $\lvert T\rvert=32$) — the $K_6$ sieve. $\lvert T\rvert=20,24$: $\sigma\ge72-60,84-60>3$.
- $d=6$: non-flat $\lvert T\rvert\ge24$, $E(6)=21$: $\sigma\ge12+72-84=0$ with equality iff $e=21,\lvert T\rvert=24$; $e=21$ forces $K_7$ on $V_{\rm even}(7)$ with $Q=\binom{\lvert x\rvert}2$ (or $Q\equiv1$), $\lvert T\rvert=28$ (or 64), so $\sigma\ge12+84-84=12$. Any $e\le20$ at $\lvert T\rvert=24$: $\sigma\ge4$.
- $d\ge7$: non-flat $\lvert T\rvert\ge3\cdot2^{d-3}$, so $\sigma\ge12+9\cdot2^{d-3}-4\binom{d+1}2$: $d=7$: $12+144-112=44$; $d=8$: $12+288-144=156$; increasing. $\square$

### Entry 11. A cap for the whole "sieves + corrections" class (Proved, as a reduction)

**Class $\mathcal S$.** A tile $E$ written as $\mathbf 1_E=\sum_{i=1}^s\mathbf 1_{T_i}+\rho$, where each $\mathbf 1_{T_i}$ is a sieve pair (level set $T_i$ of a quadratic on a flat, cost 2), the sets $T_i\cap\Lambda_2$ are pairwise disjoint, and $\rho$ is an arbitrary correction. Write $E_i=T_i\cap\Lambda_2$, $F=E\setminus\bigcup E_i$ (the fresh edges), and $g=\sum_i\mathbf 1_{T_i\setminus\Lambda_2}$ (the junk function, with multiplicities; $j_{\rm tot}=\sum_i j_i$). Then $\rho=\mathbf 1_F-g$ exactly (compare pointwise: on $\Lambda_2$, the $T_i$ cover $E\setminus F$ once; off $\Lambda_2$, $\mathbf 1_E=0$), and the cost is $2s+\chi(\mathbf 1_F-g)$.

**Theorem 11.1.** For $E$ in class $\mathcal S$,
$$\mathrm{eff}>6\iff 6\,\chi(\mathbf 1_F-g)\ <\ \lvert F\rvert+3j_{\rm tot}-\sum_i\sigma(T_i).$$
*Proof.* $\lvert E\rvert=\sum_ie_i+\lvert F\rvert=\sum_i(12+3j_i-\sigma_i)+\lvert F\rvert$, and cost $=2s+\chi(\mathbf 1_F-g)$; compare with $6\cdot$cost. $\square$

**Corollaries (Proved).**
1. *No fresh edges* ($F=\emptyset$): beating 6 needs $\chi(g)<\tfrac12j_{\rm tot}-\tfrac16\sum\sigma_i$. So the **junk must be killable at strictly less than half a term per junk point**, and every sieve other than $K_5,K_6$ costs at least $\tfrac12$ extra term of slack ($\sigma\ge3$).
2. *$K_5/K_6$ block designs with $\le1$ shared vertex:* $\sigma=0$ for $K_6$, $2$ for $K_5$ (and $j=0$). With $t$ blocks $K_6$ the condition is $6\chi(\mathbf 1_F-\sum_{B}\delta_{1_B})<\lvert F\rvert+3t-2\,\#K_5$. For $F=\emptyset$: $\chi(\sum_B\delta_{1_B})<t/2$. If the $1_B$ are affinely independent, the junk state is an affine-Clifford image of $W_t$, so $\chi=\lceil t/2\rceil$ exactly (round 3-W theorem; affine bijections of $\mathbb F_2^N$ are Clifford): **no gain**. Gains can only come from affine dependencies, which by Lemma 3.1 have length $\ge8$.
3. *Correction purely "rank-1 per piece" with disjoint supports:* a piece with $f$ fresh edges and $\iota$ junk points contributes $f+3\iota$ to the right side and $6$ to the left; the pieces that pay are exactly those with $f+3\iota>6$: a line with two junk ($6$, break-even), a 2-flat with two junk and two edges ($8$), a 3-flat with two junk and six edges ($12$), four junk on a 2-flat ($12$), etc. For $K_6$ junk all of these are excluded (Lemmas 3.1–3.2), which re-proves the cap 6 in Entry 3 more generally: **any tile in $\mathcal S$ whose blocks are $K_5/K_6$ on sets meeting in $\le1$ vertex and whose correction is a sum of signed flat indicators with disjoint supports has $\mathrm{eff}\le6$.**

*Remark (honest reading).* Since $3j_i-\sigma_i=e_i-12$, Theorem 11.1 is just $\lvert E\rvert-12s>6\chi(\rho)$. The content is Lemma 10.1, read as: **each edge a sieve has beyond 12 forces at least $1/3$ of a junk point**, with equality only for $K_6$. So every "surplus" edge must be bought back by killing junk at a rate better than $\tfrac12$ term per point, or by fresh edges in the correction.

### Entry 12. The coordinator's ideas (a)–(c)

**(a) Shared junk (Proved negative for small sieves).** Junk shared by $m$ sieves at one point $p$ costs one term $-m\delta_p$. But a sieve contributes positively only if $e_i>12$ (net $e_i-12\le3j_i$), whatever the junk costs. So $K_5$-type sieves on 5-sets ($e\le10$) never help. That includes the $c_0=1$ sieves with junk $\{0\}$: e.g. $H=K_5-$triangle has $T=\{0\}\cup7$ edges (all five 4-sets have $e_H=\lvert E\rvert-\deg=7-4$ or $7-2$, odd, so none is junk; hand check), $e=7$. Sharing can only help sieves with $e\ge13$, i.e. $d\ge5$. Such a sieve is $K_6$ (junk $1_S$, determined by $S$, so not shareable between edge-disjoint blocks), or a sieve on $V_{\rm even}(6)$ with $\lvert T\rvert\ge20$, or one on a 6-flat with $\lvert T\rvert\ge24$. Sharing weight-4 junk $1_P$ among $m\ge3$ sieves on $V_{\rm even}(U_i)$ forces $P\subseteq U_i$ for all $i$. Such a family is edge-disjoint only if the six edges of $P$ are split among the $U_i$, and then the other junk (at least $24-e_i\ge3$ points each) is not shared. Example count: $U_i=P\cup R_i$ with $\lvert R_i\rvert=3$ has $e_i\le17$ and $j_i\ge7$ with only $1_P$ shared, so net $\le(17-12)-6\cdot(\text{cost of }6\text{ unshared junk})/6<0$. **No gain found (Sketch beyond these cases).**

**(b) Junk-killing terms that carry new edges (Sketch negative).** The paying pieces ($f+3\iota>6$) are:
- 2-flats $\{j_1,j_2,u,v\}$ with $j_1+j_2=u+v$ of weight 2 or 4;
- 3-flats $\mathrm{aff}(K_4(pqrs))=\{0,1_{pqrs}\}\cup K_4$;
- 3-flats $\mathrm{aff}(K_{2,3})=\{1_{pcde},1_{p'cde}\}\cup K_{2,3}$ (hand-checked in Entry 4).

A 3-flat piece's fresh edges lie on the vertex set of its junk. For a sieve on $V_{\rm even}(U)$ this means edges inside $U$ that the sieve left out, and each such piece uses at least 3 of them. Test case $K_6-ab$ ($e=14$, $j=6$, junk $\{a,b,x,y\}$, $xy\subseteq R$, $\sigma=16$):
- 3-flat pieces are impossible, since their fresh edges would lie inside $[6]\setminus\{ab\}\subseteq E_1$;
- 2-flat pieces are possible with a new vertex $w$. For example $\{ab12,ab14,2w,w4\}$ has sum $24+24=0$ ✓, and the pairing $(12,14),(23,24),(13,34)$ of $K_4(R)$ covers the junk. Each such piece gains $8-6=2$, total $6<\sigma=16$; the tile has 20 edges and 5 terms, $\mathrm{eff}=4$.

Taking $V_{\rm even}(7)$ with $F=K_{1,3}$ missing: $j=14$ and $\sigma=36$, but only 3 missing edges are available for 3-flat pieces. **Nothing beats 6.**

**(c) Twisted quadrics on 6- to 8-flats (Proved for $d=6$ given route 5; Sketch for $d=7$).**
- Single sieve, correction $\rho$: we need $6\chi(\rho)<\lvert F\rvert+e-12$.
- $d=6$: $e\le21$, so either $\chi(\rho)=1$ with $e\ge19$, giving a rank-3 tile with at least 19 edges (excluded by route 5's rank-3 bound of 16), or fresh edges are needed and the same bound applies to the rank-3 total.
- $d=7$: $e\le28$ forces $\chi(\rho)\le2$ and $e\ge25$, so $A=V_{\rm even}(8)$ with $\le3$ missing edges.
  - $F=\emptyset$: the junk is the 28 weight-6 points, $=X^{\otimes8}D^8_2$, with $\chi\ge4$.
  - $F=\{ab\}$ ($c_0=0$): the junk is the 4-sets containing $ab$ (15), the 6-sets not containing both $a,b$ (13) and $1^8$. Restricting to $x_a=1,x_b=0$ leaves the 6 points $[8]\setminus\{b,c\}$, an affine copy of $W_6$ with $\chi=3>2$, and fresh edges cannot reach that slice except $a$–$c$ edges. Correcting: the slice then also contains fresh edges $e_a+e_c$ (weight 2), so the restricted target is $1_{\text{fresh}}-W_6$-copy. Its rank is still at least the rank of a signed 6-point set, whose points (with the fresh ones) are affinely independent after adding at most 6 more points. I did not finish this case cleanly.
  - $c_0=1$ variants have $\ge35$ junk.

  **Likely closed, not written in full.**

**A recursion that would beat 6, and why it fails (Proved).** If the block vectors $1_B$ of a $K_6$ packing formed a graphic matroid, i.e. an injective linear map sending each $1_B$ to an edge vector of a graph $G$, then the junk state would be a copy of $\Psi_G$. Each $K_6$ would then cost $2+1/\mathrm{eff}(G)$, and iterating would give $\mathrm{eff}^\ast$ solving $2x^2-15x+1=0$, $x\approx7.43$. But by Lemma 3.1, $G$ would have girth $\ge7$, and its vertex count is at most $n+c$. The Moore bound then gives $\lvert E(G)\rvert=O(n^{4/3})$, while a near-complete packing needs about $n^2/30$ blocks. **So this fails for dense packings.** It is valid only for sparse packings, where the savings are $o(n^2)$.

## Summary 2

**Efficiency 6 was not beaten.** New results:

1. **Slack lemma (Proved, Entry 10).** Every quadratic level set $T$ on any flat has $e\le12+3j$ ($e$ edges, $j$ junk points). Equality holds only for the $K_6$ sieve, and slack $<3$ only for $K_5$ and $K_6$. The proof is a case table over $d$ and $\lvert T\rvert$, using the flat-count bound and the level-set sizes.
2. **Reduction theorem for class $\mathcal S$ (Proved, Entry 11).** $\mathcal S$ = edge-disjoint sieves plus an arbitrary correction. A tile in $\mathcal S$ beats 6 iff $6\chi(\mathbf 1_F-g)<\lvert F\rvert+\sum_i(e_i-12)\le\lvert F\rvert+3j_{\rm tot}$, where $F$ is the fresh edges and $g$ the junk. So beating 6 means killing junk at under $\tfrac12$ term per point, or adding fresh edges to the correction at a better rate.
3. **Clean cap (Proved).** A tile has $\mathrm{eff}\le6$ if its blocks are $K_5/K_6$ sieves on vertex sets meeting in at most one vertex and its correction is a sum of signed flat indicators with disjoint supports. Also, when the $K_6$ junk vectors are affinely independent the junk costs exactly $\lceil t/2\rceil$ (it is an affine copy of $W_t$), so any gain must come from affine relations of length $\ge8$.
4. **Coordinator's ideas.**
   - (a) Shared junk: sieves with $e\le12$ can never contribute, so the $c_0=1$ sieves with shared $0$-junk (e.g. $K_5-$triangle, 7 edges) are useless. Other sharing patterns: no gain found (Sketch).
   - (b) Junk-killing terms carrying edges: the paying pieces need fresh edges on the sieve's own vertex set, which dense sieves have already used. $K_6-ab$ with new-vertex 2-flat pieces reaches only $\mathrm{eff}=4$ (Sketch).
   - (c) Twisted quadrics: $d=6$ reduces to a rank-3 tile with $\ge19$ edges, excluded by route 5. For $d=7$ only $V_{\rm even}(8)$ with $\le3$ missing edges remains: $F=\emptyset$ gives junk $\cong D^8_2$, and $F=\{ab\}$ is killed by a $W_6$-slice restriction in the case without fresh edges on that slice. Not fully written.
5. **Sanity check (d) (Entry 9).** Conjecture $\mathrm{eff}\le6$, equivalently $\chi(D^n_2)\ge\binom n2/6$, is consistent with $M(1..3)=4,10,\le16$, with $M(5)\ge30$, and with $\chi(D^7_2)\ge4$.

**Failed.** Every mechanism tried is capped at 6. The graphic-matroid recursion would give about 7.43 but is killed by the Moore bound (girth $\ge7$).

**Most promising lead.** Beating 6 inside $\mathcal S$ is equivalent to a junk-killing inequality $\chi(\sum_{B}\delta_{1_B}+\ldots)<t/2$ for the junk vectors of a dense $K_6$ packing. These form a set of about $n^2/30$ points of rank $\le n$ with no affine relations shorter than 8, a "code-like" $\Lambda_6$ analogue of $D^n_2$ itself. So beating 6 by sieves is at least as hard as showing that such $\Lambda_6$ point sets have sub-half rank, which is the same kind of question as the original. I now hold Conjecture 8.1 with moderate rather than low confidence.
