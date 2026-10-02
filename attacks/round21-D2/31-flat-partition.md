# Route 31: flat-partition numbers $P(n)$, $B(a,b)$

Pure reasoning, no computation. Labels: **Proved** / **Sketch** / **Conjecture** / **False**. Origin: route 18, §5.1 (Question 5.1).

## Plan
1. Definitions and the relations to $\chi(D^n_2)$ and $\gamma(a,b)$ (restriction monotonicity, $P\ge B$).
2. Exact small values by hand: $Q'(d)$ for $d\le4$, $P(4),P(5),P(6)$, $B(3,3)$.
3. Upper bounds: recursive constructions ($Q'=O(d\log d)$, $B,P=O(n^2)$), and whether $o(n^2)$ is plausible.
4. Lower bounds by linear algebra:
   - binary weight (popcount);
   - Fourier support;
   - a Graham–Pollak reformulation: a partition gives a biclique partition of the Kneser graph $KG(n,2)$;
   - what each gives and exactly why each stops at linear.
5. Cancellation: which parts survive for signed sums $\sum\pm\mathbf 1_F$, and which die for stabilizer phases.
6. Summary.

## 1. Definitions and relations

- $X_n:=\mathrm{Even}(n)\setminus\Lambda_2$ (the junk, including $0$). $P(n)$ is the least number of affine flats partitioning $X_n$.
- $Q'(d)$ is the least number of flats partitioning $\mathbb F_2^d\setminus\{0,e_1,\dots,e_d\}$, the complement of an affine basis. Equivalently, it partitions $\mathrm{Odd}(d+1)\setminus\Lambda_1$.
- $B(a,b)$ is the least number of flats partitioning $\mathbb F_2^{a-1}\times\mathbb F_2^{b-1}\setminus(X\times Y)$, with $X,Y$ affine bases. Equivalently, it partitions $(\mathrm{Odd}(a)\times\mathrm{Odd}(b))\setminus(\Lambda_1\times\Lambda_1)$. This is exactly the restriction of $X_{a+b}$ to $\{\lvert x_A\rvert,\lvert x_B\rvert\ \text{odd}\}$.

**Proposition 1.1. Proved.**
- (a) $\chi(D^n_2)\le1+P(n)$, $\chi(W_{d+1})\le1+Q'(d)$, $\gamma(a,b)\le1+B(a,b)$. Write the target as $\mathbf 1_{\rm ambient}-\sum_F\mathbf 1_F$; every flat indicator is a stabilizer state.
- (b) *Restriction.* Intersecting a partition with a flat $W$ gives a partition of the restricted set, with at most as many parts. Hence:
  - $P(n)\ge P(n-1)$ (restrict to $x_n=0$);
  - $P(n)\ge B(a,n-a)$ for every $a$ (restrict to $\{\lvert x_A\rvert\ \text{odd}\}$);
  - $P(n)\ge Q'(n-2)$ (restrict to $x_n=1$, where the edges form a star: an affine basis of $\mathrm{Odd}([n-1])$);
  - $B$ is monotone in each argument;
  - $B(a,b)\ge Q'(b-1)$ (restrict to a row $x\in X$).
- (c) $B(2,b)=Q'(b-1)$. When $a=2$, $X=\mathbb F_2^1$ is the whole factor, so the problem is $\mathbb F_2\times(\mathbb F_2^{b-1}\setminus Y)$. Parts of a partition of $\mathbb F_2^{b-1}\setminus Y$ lift to products, and conversely restriction to a row gives $\ge$.

**The link to $c^\ast$.** $c^\ast\le\liminf_n P(n)/n^2$, and $c^\ast>0$ forces $P(n)\ge c^\ast n^2-o(n^2)$. Equivalently, a proof that $P(n)=\Omega(n^2)$ is the "cancellation-free, trivial-phase" case of $f(r)=O(r)$, while $P(n)=o(n^2)$ would refute $c^\ast>0$. For $W$, (a) is tight up to a log (§3), so cancellation-free decompositions are not intrinsically wasteful.

## 2. Exact small values (all Proved by hand)

A basic fact used repeatedly: **no affine hyperplane of $\mathbb F_2^d$ avoids an affine basis**, since an affine function constant on an affine basis is constant. The same holds for a product of two affine bases. So every part has codimension $\ge2$ in these problems.

- $Q'(1),Q'(2),Q'(3),Q'(4)=0,1,2,4$.
  - $d=3$: the four points of weight $\ge2$ do not form a flat (their sum is $111\ne0$), so two lines are needed.
  - $d=4$: the complement has 11 points, and parts have $\le4$ points by the fact above, so at least $4+4+2+1$, i.e. 4 parts. Four are enough: $\{x_1=x_2=1\}$, $\{x_3=1,\ x_1+x_2=1\}$, a line, a point.
  - Compare $\chi(W_{d+1})=1,2,2,3$ with $1+Q'(d)=1,2,3,5$.
- $P(4)=1$: $X_4=\{0,1^4\}$ is a line.
- $P(5)=3$: $X_5=\{0,\bar1,\dots,\bar5\}$ ($\bar p$ = complement of $p$). A 2-flat through $0$ contains $\bar p+\bar q=pq$, an edge. Four complements sum to $p+q+r+s\ne0$. So parts are lines and $6=2+2+2$.
- $P(6)=5$. $X_6=\{0,1^6\}\cup\{\bar e:e\in E(K_6)\}$, 17 points.
  - *No 3-flat lies in $X_6$.* Through $0$ it would be a 3-dimensional even code of length 6 with no weight-2 words. It cannot contain $1^6$ (then $1^6+c$ has weight 2 for $c$ of weight 4), so its 7 nonzero words have weight 4 and pairwise share 2 coordinates. Their complements would be 7 pairwise disjoint pairs in $[6]$: impossible.
  - Not through $0$: translating by $1^6$ maps $\bar e\mapsto e$. So either it contains $1^6$, and $V$ would have 7 nonzero weight-2 vectors; or it is the image of a 3-flat with 8 edges. Both are impossible (route 5 Cor 1.3: $\le6$ edges in a 3-flat).
  - Hence parts have $\le4$ points and $P(6)\ge\lceil17/4\rceil=5$.
  - *Construction with 5 parts.* Fix a perfect matching $M$ of $K_6$. Then:
    - $\{0\}\cup\{\bar e:e\in M\}$ is a linear 2-flat ($\bar e_1+\bar e_2=\bar e_3$);
    - $K_6-M=K_{2,2,2}$ is the union of three 4-cycles (the three $K_{2,2}$ between pairs of parts), and $\{\bar e:e\in C_4\}$ is a 2-flat (four edges of a 4-cycle sum to $0$);
    - the fifth part is $\{1^6\}$.
  - Parity rules out the other natural shapes. $K_6$ minus a perfect matching and a triangle is Eulerian with 9 edges, so it is never two 4-cycles plus an edge. This is why $1^6$ must be a singleton.
- $B(3,3)=3$: $7=4+2+1$ points, and a 3-flat is too big. $3\le B(3,4)\le4$:
  - lower bound: no 4-flat, and $20\ne16+4$;
  - upper bound: $\mathbb F_2^2\times G_1$ and $\mathbb F_2^2\times G_2$ ($Y^c$ is two lines), plus $\{11\}\times Y$ as two lines.

Compare $1+P(n)=2,4,6$ with $\chi(D^n_2)=2,2,3$ ($n=4,5,6$), and $1+B$ with $\gamma(3,3)=3$, $\gamma(3,4)=4$. At small sizes the cancellation-free model loses a factor of about 2 against true stabilizer rank. This matches the sieve saving: one sieve pair replaces a whole quadric level set.

## 3. Upper bounds (constructions)

Let $T(a,b)$ be the least number of flats partitioning $(\mathbb F_2^a\setminus0)\times(\mathbb F_2^b\setminus0)$.

**Proposition 3.1. Proved.**
- (a) $Q'(d)\le2d-3+Q'(p-1)+Q'(q-1)$ for $p+q=d$, hence $Q'(d)=O(d\log d)$ (route 18 §5.1: split by the parities of $x_P,x_Q$).
- (b) $T(a,b)\le a+b-1+T(a-1,b-1)$. The four parts are $\{v_1=w_1=1\}$, $\{v_1=1\}\times(\{w_1=0\}\setminus0)$, $(\{v_1=0\}\setminus0)\times\{w_1=1\}$, and the recursion on $\{v_1=w_1=0\}$. Hence $T(m,m)\le m^2$.
- (c) $B(a,b)\le\sum_{i,j\in\{1,2\}}B(a_i,b_j)+2(a+b)-8$ for $a=a_1+a_2$, $b=b_1+b_2$. Split both coordinate sets and classify by which halves carry the odd parity. In the class $(A_i,B_j)$ the bad points need $x_{A_{3-i}}=0$ and $y_{B_{3-j}}=0$. So the part where $(x_{A_{3-i}},y_{B_{3-j}})\ne0$ is (a punctured space of dimension $a_{3-i}+b_{3-j}-2$) $\times\ \mathrm{Odd}(A_i)\times\mathrm{Odd}(B_j)$, and the rest is a $B(a_i,b_j)$ instance. With $B(1,1)=B(2,2)=0$ this gives $B(m,m)\le4m^2$. Also $B(a,b)\le Q'(a-1)+\lceil a/2\rceil Q'(b-1)=O(ab\log b)$ (rows $\notin X$ times everything, plus pairs of rows in $X$ times a partition of $Y^c$).
- (d) $P(\ell+r)\le P(\ell)+P(r)+r+T(\ell-1,r-1)+B(\ell,r)$. Split $[n]=L\sqcup R$. The (odd, odd) class is a $B$ instance. The (even, even) class splits into $\{x_R=0\}$ (a $P(\ell)$ instance), $\{x_L=0\neq x_R\}$ (a $P(r)$ instance minus $0$; the part through $0$ is a linear flat of dimension $\le r$ and loses $0$ at a cost of $\le r$ extra flats), and $\{x_L\ne0\ne x_R\}$ (a $T$ instance). Hence $P(n)=O(n^2)$ (crudely $P(n)\le\tfrac52n^2$).

**Assessment.** Every recursive scheme I tried loses at the grid. $X\times Y$ is a product of two sets that contain no 2-flats (an affine basis is affinely independent, so its flats are points and lines). Splitting one side leaves the other side intact ($B(s,t)\approx s\cdot B(1,t)$), and splitting both gives four half-size instances. "Diagonal" flats $\{(x,\phi(x)+c)\}$ avoid the grid iff $c\notin Y+\phi(X)$. The bad offsets number $\ge\lvert Y\rvert$, each needs $\approx s$ further parts, and bad offsets can be merged only in pairs (lines of $Y$). I found no $o(m^2)$ construction for $B(m,m)$ or $P(n)$. The constants of the cancellation-free constructions are far above $1/12$ ($P(6)=5$ versus $\chi(D^6_2)=3$). So the partition route gives no threat to $c^\ast=1/12$ from above.

**Conjecture 3.2.** $B(m,m)=\Theta(m^2)$ and $P(n)=\Theta(n^2)$.

## 4. Lower bounds by linear algebra

### 4.1 Binary weight and Fourier support (both linear)

**Proposition 4.1. Proved.** $P(n)\ge s_2(2^{n-1}-\binom n2)=n-O(\log n)$, $Q'(d)\ge d-s_2(d)$ and $B(a,b)\ge s_2(2^{a+b-2}-ab)$, where $s_2$ is the binary digit sum. The part sizes are powers of $2$ with the given total.

**Fourier.** Write $\hat g(u)=\sum_xg(x)(-1)^{u\cdot x}$. Then $\hat{\mathbf 1}_{a+V}=\lvert V\rvert(-1)^{u\cdot a}\mathbf 1_{V^\perp}$, and $\hat{\mathbf 1}_{X_n}(u)=-K_2(\lvert u\rvert)=-\tfrac12\big((n-2\lvert u\rvert)^2-n\big)$ for $u\ne0,\mathbf 1$. So
- every $u$ with $K_2(\lvert u\rvert)\ne0$ lies in some $V_F^\perp$ (a covering of $\mathbb F_2^n$ by the duals), and
- $\sum_{F:u\in V_F^\perp}\pm\lvert F\rvert=-K_2(\lvert u\rvert)$.

The first gives $\sum_F2^{\operatorname{codim}F}\gtrsim2^n$ together with $\sum_F2^{-\operatorname{codim}F}\approx\tfrac12$, which one point plus one hyperplane-half already satisfies. The second has $\lvert K_2\rvert\le n^2/2$ on the right. Its signed-binary weight gives only $O(\log n)$ flats per character, and a single flat serves many characters. **Both are linear or worse.** For $u=e_i+e_j$ the identity reads "$\sum$ over flats on which $x_i+x_j$ is constant", which is the same information as in 4.2.

### 4.2 A Graham–Pollak reformulation

For $g:\mathbb F_2^n\to\mathbb R$ let $M_g$ be the $\binom n2\times\binom n2$ matrix $M_g[e,f]=g(e+f)$ (rows and columns are edges of $K_n$). Then $g\mapsto M_g$ is linear, and:
- $M_{\mathrm{Even}}=J$;
- $M_{\Lambda_2}=A_{T(n)}$, the adjacency matrix of the triangular graph (edges sharing a vertex);
- $M_{X_n}=J-A_{T(n)}=I+A_{KG(n,2)}$, where $KG(n,2)$ is the Kneser graph (disjoint edges).

**Lemma 4.2 (flat matrices are clique or biclique sums). Proved.** Let $F=a+V$ be a flat. Call edges $e,f$ *$V$-equivalent* if $e+f\in V$; call the classes $C$.
- If $a\in V$ ($F$ linear): $M_F=\sum_CJ_C$, which is PSD of rank $c(F)=\#$classes.
- If $a\notin V$: $M_F=\sum_{\{C,C'\}}(J_{C\times C'}+J_{C'\times C})$, over the unordered pairs of distinct classes with $C'=C+a$. Its inertia is $(p(F),p(F))$, where $p(F)$ is the number of such pairs.

Moreover $p(F)\le\tfrac12\binom{m_F}2$, where $m_F$ is the number of classes of coordinates under $i\approx j\iff e_i+e_j\in V$; and $p(F)\le3\,\lvert F\cap\Lambda_4\rvert$.
*Proof.* $e+f\in a+V$ depends only on the classes of $e,f$. In the affine case the partner class $C+a$ is unique and differs from $C$. The rank-one blocks $J_{C\times C'}+J_{C'\times C}$ have inertia $(1,1)$ and disjoint supports. For the bounds: the classes of edges are the elements of $\{\bar e_i+\bar e_j\}\setminus\{0\}$ in $\mathbb F_2^n/V$, and there are at most $\binom{m_F}2$ of them. A pair of classes is realised by a disjoint pair $e,f$ with $e+f\in F$ of weight 4, and a weight-4 point is $e+f$ in 3 ways. $\square$

So **a partition of $X_n$ is literally a partition of the edges of $KG(n,2)$ into bicliques** (from the affine parts), plus cliques (from the one linear part $F_0\ni0$) covering the diagonal. By Weyl, $n_+$ is subadditive. $KG(n,2)$ has eigenvalues $\binom{n-2}2$, $-(n-3)$ (multiplicity $n-1$) and $1$ (multiplicity $\binom n2-n$). $F_0$ contributes $J_C-I_C$ ($n_+=1$ each) only for classes of size $\ge2$, of which there are $\le\binom n2/2$.

**Theorem 4.3. Proved.** For every partition of $X_n$ into flats, $\sum_{F\ne F_0}p(F)\ \ge\ 1+\tfrac{n(n-3)}2-\tfrac{n(n-1)}4=\tfrac{n^2-5n}4+1$.
In particular, a partition all of whose affine parts have $p(F)\le p_0$ has $\ge(n^2-5n+4)/(4p_0)$ parts. This holds for instance when every part has at most $m$ coordinate classes ($p_0=\binom m2/2$), or at most $w$ points of weight 4 ($p_0=3w$). The block-parity ("profile") flats $\{\lvert x_{P_i}\rvert\equiv s_i\}$ have $p\le3$. **So partitions built from profile flats need $\ge(n^2-5n+4)/12$ parts.** Compare $c^\ast\le1/12$: the constant is the same, but only through the $3$.

### 4.3 The connection to hypergraph Graham–Pollak, and the obstruction

Theorem 4.3 uses only the values of $\mathbf 1_{X_n}$ on $\{e+f\}=\Lambda_0\cup\Lambda_2\cup\Lambda_4$. Restricting a partition of $X_n$ to $\Lambda_4$ gives a partition of the complete 4-graph $K^{(4)}_n$ into the **weight-4 traces** $F\cap\Lambda_4$ of flats avoiding $\Lambda_2$. For a profile flat the trace is a complete 4-partite 4-graph (one vertex from each of the four odd blocks).

So on profile flats Theorem 4.3 *is* the $r=4$ case of the hypergraph Graham–Pollak problem: partition $K^{(r)}_n$ into complete $r$-partite $r$-graphs. Alon (1986) showed this needs $\Theta(n^{\lfloor r/2\rfloor})$ parts, quadratic for $r=4$, by an inertia argument on a pair-indexed matrix; later papers improved the constants. This is a recollection of the literature and has not been re-checked here. Lemma 4.2 generalises the setting: a general flat's trace is a union of $p(F)$ "product" pieces $\{e\cup f:e\in C,f\in C+a\}$, with $C$ running over edge classes.

**Relaxation R4.** Let $R_4(n)$ be the least number of flats avoiding $\Lambda_2$ whose weight-4 traces partition $\binom{[n]}4$. Then $P(n)\ge R_4(n)$, and Theorem 4.3 gives $R_4(n)\ge(n^2-5n+4)/(4\max p)$.

**Proposition 4.4 (large $p$; the obstruction). Proved.** Let $n=4\cdot2^s$, index coordinates by $(i,\delta)$ with $i\in[4]$, $\delta\in D=\mathbb F_2^s$, and put
$$F=\Big\{x:\ \lvert x_{B_i}\rvert\ \text{odd}\ (i=1..4),\ \ \sum_{(i,\delta)}x_{(i,\delta)}\,\delta=0\in D\Big\},\qquad B_i=\{i\}\times D.$$
Then $F\subseteq\mathrm{Even}(n)$, $F$ avoids $\Lambda_2\cup\{0\}$ (every point meets all four blocks), and $p(F)=3n/4$.
*Proof.* $F$ is a fibre of $\phi:e_{(i,\delta)}\mapsto(w_i,\delta)\in\mathbb F_2^4\oplus D$ over $q=(1111,0)$. Edge classes are the values $(w_i+w_j,\delta+\delta')$ ($i\ne j$) and $(0,\gamma)$ ($\gamma\ne0$). The pairs of classes summing to $q$ are $\{(w_i+w_j,\gamma),(w_k+w_l,\gamma)\}$ with $\{i,j,k,l\}=[4]$ and $\gamma\in D$. That is $3\lvert D\rvert=3n/4$ pairs, all realised. $\square$

Its weight-4 trace is the "linear" 4-partite 4-graph $\{(1,\delta_1),\dots,(4,\delta_4):\sum\delta_i=0\}$, which has $k^3$ edges for $k=n/4$. It splits into $3k$ bicliques of $KG$ where a complete 4-partite graph gives $3$. So:
- **Theorem 4.3 alone cannot give more than a linear bound unless one controls how many large-$p$ flats a partition can use.**
- *Heuristic (Sketch):* quotient maps $\phi:\mathbb F_2^n\to\mathbb F_2^h$ with random images of the $e_i$ and $2^h=Cn^2$ give fibres avoiding $\Lambda_2$ with $p=\Theta(n^2/C)$. So in principle one flat can supply a constant fraction of the required inertia.
- Whether such flats can coexist in a partition is exactly the open part. Replacing complete 4-partite by affine-constrained 4-partite pieces is where Alon's argument stops.

**Question 4.5.** Is $R_4(n)=\Omega(n^2)$? This is a hypergraph Graham–Pollak problem for "affine" 4-partite 4-graphs (traces of flats), and a necessary step towards $P(n)=\Omega(n^2)$. It is also a place to look for a counterexample: an $o(n^2)$ partition of $\binom{[n]}4$ into traces of Proposition 4.4 type, for instance from a group structure on $[n]$, would be the first step of an $o(n^2)$ construction.

## 5. What survives cancellation

**5.1 Signed flat sums (real coefficients, trivial phases): everything survives, at the same strength.**

**Theorem 5.1. Proved.** Let $\mathbf 1_{X_n}=\sum_F\epsilon_F\mathbf 1_F$ with real $\epsilon_F\ne0$ and arbitrary overlaps (flats may contain edges; the cancellation is exact). Then
$$\sum_{F\ \text{affine}}p(F)\ +\sum_{F\ \text{linear},\ \epsilon_F>0}c_{\ge2}(F)\ +\sum_{F\ \text{linear},\ \epsilon_F<0}\big(\#\text{edges}-c(F)\big)\ \ge\ 1+\tfrac{n(n-3)}2 ,$$
where $c_{\ge2}(F)$ counts edge classes of size $\ge2$.
*Proof.* $M$ is linear. The diagonal of $\sum\epsilon_FM_F$ is $\sum_{F\ \text{linear}}\epsilon_F=\mathbf 1_{X_n}(0)=1$, so $A_{KG}=\sum_{\rm lin}\epsilon_F\sum_C(J_C-I_C)+\sum_{\rm aff}\epsilon_FM_F$. Count $n_+$ term by term: $+(J_C-I_C)$ has $n_+=1$ if $\lvert C\rvert\ge2$, $-(J_C-I_C)$ has $n_+=\lvert C\rvert-1$, and $\pm M_F$ (affine) has $n_+=p(F)$. Then apply Weyl. $\square$

Since $\mathbf 1_{\Lambda_2}=\mathbf 1_{\mathrm{Even}}-\mathbf 1_{X_n}$, the same bound holds (with one extra term) for every signed flat decomposition of $K_n$. So:
- the popcount bound survives as the signed-binary (NAF) weight;
- Theorem 4.3 survives verbatim with bounded or unbounded multiplicity;
- both remain linear unless $p$ is controlled, exactly as in the partition case.

Cancellation-freeness buys nothing for these methods. Conversely, a proof of $R_4(n)=\Omega(n^2)$ by inertia would automatically cover signed flat decompositions.

**5.2 Stabilizer phases: the method dies, and the reason is exact.** $M_g$ only sees $g$ on the radius-4 ball $\Lambda_0\cup\Lambda_2\cup\Lambda_4$. There
$$\mathbf 1_{\Lambda_2}=\tfrac12\mathbf 1_{\mathrm{Even}}-\tfrac12(-1)^{e_2}\mathbf 1_{\mathrm{Even}}\quad\text{on }\Lambda_{\le4},$$
because the sieve's junk starts at weight 6. In matrix form, $M_{(-1)^{e_2}\mathbf 1_{\rm Even}}=J-2A_{T(n)}$, since $e_2(e+f)=0,1,0$ for $\lvert e\cap f\rvert=2,1,0$. This matrix has eigenvalues $\binom n2-4(n-2)$, $-2(n-4)$ (multiplicity $n-1$) and $4$ (multiplicity $\binom n2-n$). **So a single quadratic-phase term supplies all of the inertia that Theorem 4.3 demands** (**Proved**). More generally:
- Any lower-bound method that depends only on the restriction to $\Lambda_{\le4}$ is capped at $2$ for stabilizer decompositions.
- On $\Lambda_{\le2k+2}$ the analogous cap is the stabilizer rank of $\mathbf 1_{\Lambda_2}$ restricted to $\Lambda_{\le 2k+2}$, which is $\le2$ while the sieve junk is invisible, i.e. for $2k+2<6$.

So a stabilizer lower bound must look at weights $\ge6$, where the sieve junk lives. This is the matrix-level form of route 4's self-similarity ("the junk costs as much as the target"). For flat partitions and signed flats there is no sieve, and the radius-4 ball already carries the full difficulty (R4 and Theorem 4.3).

## Summary

**Bounds obtained.** Neither direction is settled: $n-O(\log n)\le P(n)=O(n^2)$ and $\Omega(\text{linear})\le B(m,m)\le4m^2$. No $o(n^2)$ construction was found, so nothing threatens $c^\ast>0$ from this side.

**Proved:**
- *Relations.*
  - $\chi(D^n_2)\le1+P(n)$, $\gamma(a,b)\le1+B(a,b)$, $\chi(W_{d+1})\le1+Q'(d)$.
  - Restriction monotonicity: $P(n)\ge B(a,n-a)$, $P(n)\ge Q'(n-2)$, $B(2,b)=Q'(b-1)$.
- *Exact values.*
  - $P(4),P(5),P(6)=1,3,5$. The $P(6)$ proof: no 3-flat lies in $X_6$; the optimum is (perfect matching $\cup\,0$) + three 4-cycles of $K_{2,2,2}$ + $\{1^6\}$.
  - $Q'(1..4)=0,1,2,4$; $B(3,3)=3$; $3\le B(3,4)\le4$.
  - So the cancellation-free model loses a factor of about 2 against $\chi$ at small $n$.
- *Constructions.* $Q'(d)=O(d\log d)$, which is near-optimal for $W$. $T(m,m)\le m^2$, $B(m,m)\le4m^2$, $P(n)\le\tfrac52n^2$. Every scheme loses at the grid $X\times Y$ (a product of two sets containing no 2-flats).
- *Lower bounds.*
  - Binary weight: linear.
  - Fourier: at most linear.
  - **Graham–Pollak reformulation (Lemma 4.2, Thm 4.3).** $M_g[e,f]=g(e+f)$ turns a partition of $X_n$ into a partition of $E(KG(n,2))$ into bicliques: a flat $F$ gives $p(F)$ bicliques, the part through $0$ gives cliques. Inertia gives $\sum_Fp(F)\ge(n^2-5n)/4+1$.
  - Hence **partitions by block-parity (profile) flats need $\ge(n-1)(n-4)/12$ parts.** On such flats this is the $r=4$ hypergraph Graham–Pollak (Alon: $\Theta(n^2)$; literature not re-checked).
- *Obstruction (Prop 4.4).* An explicit flat avoiding $\Lambda_2$ with $p(F)=3n/4$ (a "linear" 4-partite trace); heuristically $p=\Theta(n^2)$ is possible. So inertia alone gives only linear bounds unless large-$p$ flats can be shown to be rare in a partition.
- *Cancellation (Thm 5.1, §5.2).*
  - Everything survives for signed real flat sums with any multiplicity, at the same strength.
  - With stabilizer phases the method dies exactly: $M$ sees only the radius-4 ball, where $\mathbf 1_{\Lambda_2}$ equals the rank-2 sieve. The sieve matrix $J-2A_{T(n)}$ alone carries all the required inertia.
  - So any stabilizer lower bound must use weights $\ge6$ (the sieve junk).

**Open questions, in order of promise:**
- (i) **Question 4.5**, $R_4(n)=\Omega(n^2)$: hypergraph Graham–Pollak for traces of flats avoiding $\Lambda_2$ (affine 4-partite pieces). It is necessary for $P(n)=\Omega(n^2)$, and it would also cover signed flat decompositions.
- (ii) A trade-off lemma: flats with large $p(F)$ have codimension $\ge\log_2p$ and structured quotients. Can a partition use many of them?
- (iii) Conjecture 3.2: $B(m,m),P(n)=\Theta(n^2)$.
- (iv) Search for an $o(n^2)$ partition of $\binom{[n]}4$ by Prop 4.4-type traces (group-structured $[n]$). That would be the first step towards $P(n)=o(n^2)$, i.e. towards refuting $c^\ast>0$.

**Relation to $c^\ast$.** $P(n)=\Omega(n^2)$ is the cancellation-free case of $f(r)=O(r)$. $P(n)=o(n^2)$ would refute $c^\ast>0$. The present bounds decide neither. Any real proof in the stabilizer setting must go beyond $\Lambda_{\le4}$ (§5.2).

---

# Part 2: attacking $R_4(n)=\Omega(n^2)$; sumset matrices of all orders

## 7. Alon's $r=4$ bound, re-derived, and the labelling form of traces

**Proposition 7.1 (hypergraph Graham–Pollak, $r=4$). Proved.** If $\binom{[n]}4$ is partitioned into $t$ complete 4-partite 4-graphs, then $t\ge\binom{n-1}2/3$.
*Proof.* Rows and columns are the pairs, and $A_{KG}[e,f]=[e\cap f=\emptyset]$. A disjoint pair $(e,f)$ determines the 4-set $e\cup f$, hence a unique part $H$ with classes $(A,B,C,D)$. Exactly one of the three splits $AB\vert CD$, $AC\vert BD$, $AD\vert BC$ matches $(e,f)$: $e$ has one vertex in each of two classes, and $f$ is in the other two. So
$$A_{KG}=\sum_H\sum_{3\ \text{splits}}\big(J_{P\times Q}+J_{Q\times P}\big),$$
with $P$, $Q$ the sets of pairs of the two sides of the split. Each summand has inertia $(1,1)$. The eigenvalues of $KG(n,2)$ are $\binom{n-2}2$, $-(n-3)$ (multiplicity $n-1$) and $1$ (multiplicity $\binom n2-n$), so $n_+=1+\binom n2-n=\binom{n-1}2\le3t$ by Weyl subadditivity. $\square$

This re-derives the quadratic bound I attributed to Alon in Part 1. Compared with Theorem 4.3 there is no clique correction, because no part contains $0$.

**Lemma 7.2 (traces are labelled 4-sums). Proved.** Every flat $F\subseteq\mathrm{Even}(n)$ is a fibre $\{x:\sum_ix_iu_i=q\}$ of a linear map $e_i\mapsto u_i\in Q:=\mathbb F_2^n/\vec F$. Here parity is automatic, since $\mathbf 1\in\vec F^\perp$ can be taken as one coordinate of $Q$. Moreover:
- $F$ avoids $\Lambda_2\cup\{0\}$ iff $q\notin\Sigma_2\cup\{0\}$, where $\Sigma_2=\{u_a+u_b:a\ne b\}$;
- its weight-$2k$ trace is $\{y\in\binom{[n]}{2k}:\sum_{i\in y}u_i=q\}$;
- $p(F)=\#\{\{\beta,\beta'\}\subseteq\Sigma_2\setminus0:\ \beta\ne\beta',\ \beta+\beta'=q\}$.

So **$R_4(n)$ is the least number of pairs $(u,q)$ (labelling, target outside $\Sigma_2(u)\cup0$) whose "4-sets summing to $q$" partition $\binom{[n]}4$.** Complete 4-partite parts are the labellings $u_i=w_{b(i)}$ by block indicators, with $\lvert q\rvert=4$.

## 8. Sumset matrices of order $k$ (weight $2k$ visible)

For $k\ge2$ put $N^{(k)}_g[a,b]=g(a+b)$ on $\binom{[n]}k$. Here $a+b$ has weight $2(k-i)$ with $i=\lvert a\cap b\rvert$, so $N^{(k)}$ sees exactly the weights $0,2,\dots,2k$. The case $k=3$ is the first one that sees weight 6.

**Lemma 8.1. Proved.** Let $F$ be the fibre over $q$ of a labelling $u$, and $\Sigma_k=\{\sum_{i\in a}u_i:a\in\binom{[n]}k\}$.
- If $q=0$: $N^{(k)}_F=\sum_CJ_C$ over the classes $C$ (fibres of $a\mapsto\sum_{i\in a}u_i$), which is PSD.
- If $q\ne0$: $N^{(k)}_F$ is a sum of $p_k(F):=\tfrac12\lvert\Sigma_k\cap(q+\Sigma_k)\rvert$ bicliques $J_{C\times C'}+J_{C'\times C}$, and its inertia is $(p_k,p_k)$.

(Same proof as Lemma 4.2; $p_2=p$.)

**Theorem 8.2 (order-$k$ inertia bound for partitions of $X_n$). Proved.** For $n\ge3k-1$ and every partition of $X_n$ into flats,
$$\sum_{F\ne F_0}p_k(F)\ \ge\ \tfrac12\tbinom nk-\tbinom n{k-1}+1 .$$
*Proof.* $N^{(k)}_{X_n}=J-A_{J(n,k)}$, since $a+b$ has weight 2 iff $\lvert a\cap b\rvert=k-1$. The Johnson graph has eigenvalue $(k-j)(n-k-j)-j$ on $V_j$ ($0\le j\le k$). This is positive for $j<k$ when $n\ge3k-1$, and equals $-k$ for $j=k$. So $N^{(k)}_{X_n}-I$ is positive on $V_k$ (eigenvalue $k-1$) and on the all-ones vector, and negative on $V_1,\dots,V_{k-1}$. Hence $n_+(N^{(k)}_{X_n}-I)=1+\binom nk-\binom n{k-1}$. Decompose $N^{(k)}_{X_n}-I=\sum_C(J_C-I_C)+\sum_{F\ne F_0}N^{(k)}_F$, with $C$ the classes of $F_0$. A term $J_C-I_C$ has $n_+=1$ only if $\lvert C\rvert\ge2$, so at most $\binom nk/2$ of them count. Apply Weyl. $\square$

**Corollary 8.3 (a strictly larger quadratic class). Proved.** A partition of $X_n$ in which every affine part has $p_3(F)\le Cn$ has $\ge\big(\tfrac12\binom n3-\binom n2\big)/(Cn)=\tfrac{n^2}{12C}-O(n)$ parts. Parts with $p_3=O(n)$ include:
- *profile flats* with any number $m$ of blocks: $p_3\le4+3(m-4)\le3n$ for $\lvert s\rvert=4$ (pairs $w_i\,\vert\,s\setminus i$, and $3$-profiles sharing one block outside $s$), $10$ for $\lvert s\rvert=6$, and $0$ beyond;
- *the linear-constraint flats of Prop 4.4* (Theorem 4.3 could not handle these, since $p=3n/4$): here $\Sigma_3=\{(\text{weight }1\text{ or }3),\ \gamma\}$ and the pairs summing to $(1111,0)$ are $(w_i,\gamma),(w_{[4]\setminus i},\gamma)$, so $p_3=4\lvert D\rvert=n$;
- *every flat with $O(1)$ points of weight $\le6$*: a weight-4 point is a sum of two triples in $3(n-4)$ ways, a weight-6 point in $10$ ways, so $p_3(F)\le3n\,\lvert F\cap\Lambda_{\le6}\rvert$.

So weight-6 information *does* help in the phase-free setting. The obstruction flat of Part 1 defeated Theorem 4.3, but under Theorem 8.2 it supplies only $O(n)$ of the $\Theta(n^3)$ inertia required.

## 9. Two no-go theorems for sumset inertia

**Theorem 9.1 (the sieve saturates every order). Proved.** For every $k\ge1$ and $n\ge3k-1$, let $s=(-1)^{e_2}\mathbf 1_{\mathrm{Even}(n)}$. Then $N^{(k)}_s$ has eigenvalue $2^k$ on $V_k$ (dimension $\binom nk-\binom n{k-1}$). The target $N^{(k)}_{\mathbf 1_{\Lambda_2}}=A_{J(n,k)}$ has $n_-=\dim V_k$ exactly (eigenvalue $-k$ there, positive elsewhere). So in $\mathbf 1_{\Lambda_2}=\tfrac12\mathbf 1_{\mathrm{Even}}-\tfrac12s-\mathbf 1_{J}$ the single term $-\tfrac12s$ supplies all the negative inertia of the target, at every order $k$. Hence no inequality of the form "$\#\text{terms}\ge n_\pm(\text{target})/\max_{\text{stabilizer term}}n_\pm$" with these matrices gives more than a constant.
*Proof.* Over $\mathbb F_2$, $e_2(a+b)=e_2(a)+e_2(b)+\lvert a\rvert\lvert b\rvert+\lvert a\cap b\rvert$, because $\sum_{i\ne j}a_ib_j=\lvert a\rvert\lvert b\rvert-\lvert a\cap b\rvert$. For $\lvert a\rvert=\lvert b\rvert=k$ this is $\lvert a\cap b\rvert+k\pmod2$, so $N^{(k)}_s=(-1)^k\sum_d(-1)^{k-d}A_d$, where $A_d$ is the distance-$d$ relation of $J(n,k)$ ($\lvert a\cap b\rvert=k-d$). On $V_k$ the Eberlein eigenvalue is $E_d(k)=(-1)^d\binom kd$ (only the $l=d$ term survives in $\sum_l(-1)^l\binom kl\binom{0}{d-l}\binom{n-2k}{d-l}$). So the eigenvalue is $(-1)^k\sum_d(-1)^{k-d}(-1)^d\binom kd=2^k$. The Johnson eigenvalue on $V_j$ is $(k-j)(n-k-j)-j$. $\square$

Checks: $k=2$ gives $J-2A_{T(n)}$ with eigenvalue $4$ on $V_2$ (Part 1, §5.2). For $k=3$: $\lambda_{V_3}=8$, and on $V_2$ the eigenvalue of $\sum_d(-1)^{3-d}A_d$ is $-1+(n-7)+(2n-11)+(n-5)=4n-24$, using $E_d(2)=1,\ n-7,\ 11-2n,\ n-5$ (they sum to $0$). So $-\tfrac12s$ has eigenvalue $2n-12>0$ there too: the sieve also covers most of the positive inertia.

**This answers the coordinator's weight-6 question negatively:** the order-3 matrix sees weight 6 but its inertia does *not* survive the sieve. The reason is structural. For a quadratic phase, $(-1)^{q(a+b)}=(-1)^{q(a)}(-1)^{q(b)}(-1)^{\beta(a,b)}$ with $\beta$ bilinear. Up to a diagonal $\pm1$ congruence, a stabilizer term's sumset matrix is therefore a "Hadamard–Gram" matrix $[(-1)^{\beta(a,b)}]$, which can have inertia comparable to the whole space. A stabilizer lower bound needs an invariant that is *not* a congruence-invariant of $g(a+b)$ matrices.

**Theorem 9.2 (phase-free: every fixed order is defeated by code-quotient flats). Sketch.** For each $k$ there are edge-free flats $F$ with $p_k(F)=\Theta(n^k)$. Take the labelling $u$ = columns of a parity-check matrix of a binary code of length $n$, distance $\ge2k+1$ and redundancy $h\approx k\log_2n$ (BCH). Then:
- all $k$-sums are distinct, so $\lvert\Sigma_k\rvert=\binom nk\approx2^h/k!$;
- $\lvert\Sigma_2\rvert=\binom n2=o(2^h)$;
- averaging over the $2^h-o(2^h)$ targets $q\notin\Sigma_2\cup0$ gives $\tfrac12\lvert\Sigma_k\cap(q+\Sigma_k)\rvert\approx\binom nk^2/2^{h+1}=\Theta(n^k)$ for some $q$ (the remaining step is the uniformity of the $2k$-sums, which is where the Sketch label comes from).

So one flat can supply a constant fraction of the order-$k$ inertia $\approx\tfrac12\binom nk$ of Theorem 8.2. For finitely many orders $k\le K$, $O(K)$ such flats suffice. **Hence no fixed finite family of sumset-inertia inequalities proves a superconstant lower bound on $P(n)$, and a fortiori not on $R_4(n)$** (which only has order 2). For $k=2$ an explicit Proved instance of a large-$p$ flat is Prop 4.4 ($p=3n/4$). The $\Theta(n^2)$ version for $k=2$ uses $u_x=(x,x^3)\in\mathbb F_{2^s}^2$ (a Sidon set; $\Sigma_2$ is "half the plane" by a trace condition), and counting the $4$-sums to a target $q$ outside $\Sigma_2$ needs a Weil bound. Not carried out: Sketch.

What remains is not an inertia problem: a partition cannot contain two overlapping code-quotient flats, and inertia is additive, so it cannot see this. The real content of $R_4,P=\Omega(n^2)$ is a *packing* statement: flats with large $p_k$ are small or badly shaped, so they cover little, and the rest must be covered by flats with small $p_k$.

## 10. Where $R_4$ stands; a trade-off that is not enough

- **Proved classes.** For partitions of $\binom{[n]}4$:
  - complete 4-partite parts need $\ge\binom{n-1}2/3$ (Prop 7.1);
  - more generally, affine parts with $p\le p_0$ need $\ge\binom{n-1}2/p_0$ (the $R_4$ form of Theorem 4.3, again without a clique correction).

  For partitions of $X_n$, Corollary 8.3 also covers the linear-constraint flats.
- **Trace versus inertia.** Every class pair is realised by a 4-set in the trace, and each 4-set realises 3 pairs, so $\lvert T(F)\rvert\ge p(F)/3$.

  The examples suggest the trade-off $\lvert T(F)\rvert\cdot p(F)\le Cn^4$ (**Conjecture 10.1**):

  | flat | $p$ | $\lvert T\rvert$ | $\lvert T\rvert\,p$ |
  |---|---|---|---|
  | balanced profile | $3$ | $n^4/256$ | $\approx n^4/85$ |
  | Prop 4.4 | $3n/4$ | $n^3/64$ | $\approx n^4/85$ |
  | code quotient (all 2-sums distinct) | $\approx n^2/16$ | $\approx p/3$ | $O(n^4)$ |

  But this plus $\sum\lvert T\rvert=\binom n4$ plus $\sum p\ge\binom{n-1}2$ is still satisfiable by $O(1)$ parts: one huge profile-like part and one code-quotient part with $p\approx n^2$. Only a *disjointness* argument can exclude this.
- **A disjointness handle.** **Lemma 10.2 (Proved):** if the labelling $u$ is injective (no $e_i+e_j\in\vec F$), two 4-sets of the trace share at most 2 points. Two 4-sets $\{a,b,c,d\},\{a,b,c,d'\}$ in the trace would give $u_d=u_{d'}$. So the trace is a partial Steiner quadruple system and $\lvert T(F)\rvert\le\binom n3/4$.
  - Dense traces ($\gg n^3$) therefore need identified coordinates ($e_i+e_j\in\vec F$), as profile flats have.
  - Code-quotient and Prop 4.4 flats are sparse ($O(n^3)$).
  - So a proof of $R_4=\Omega(n^2)$ could split parts into dense ones (few by counting? no: dense means only $>n^3$, so up to $n$ of them fit) and sparse ones. A proof of $R_4=\Omega(n^2)$ could split parts into dense ($\ge\epsilon n^4$ edges, few of them by counting) and sparse, and control the sparse ones by the pair-inertia of the region left uncovered by the dense ones. I did not find the inequality that closes this.

**Status of Question 4.5:** open. Inertia alone provably cannot settle it. Nothing I found suggests $R_4(n)=o(n^2)$ either: every construction I tried (group-structured labellings over $\mathbb F_2^s$, APN/BCH labellings, profile recursions) needed $\ge cn^2$ parts, because each target class $c$ required about $n/2$ parts to separate a perfect matching of edges.

## Summary 2

**Proved.**
- *Alon's $r=4$ hypergraph Graham–Pollak bound, re-derived (Prop 7.1).* Partitioning $\binom{[n]}4$ into complete 4-partite 4-graphs needs $\ge\binom{n-1}2/3$ parts. Each part contributes three $(1,1)$-inertia bicliques to $A_{KG(n,2)}$, whose $n_+=\binom{n-1}2$.
- *Labelling form (Lemma 7.2).* Edge-free flats are fibres $\{\sum x_iu_i=q\}$ with $q\notin\Sigma_2\cup0$. Traces are "4-sets summing to $q$", and $p=\tfrac12\lvert\Sigma_2\cap(q+\Sigma_2)\rvert$.
- *Order-$k$ inertia (Thm 8.2).* Every partition of $X_n$ satisfies $\sum_{F\ne F_0}p_k(F)\ge\tfrac12\binom nk-\binom n{k-1}+1$.
  - At $k=3$ (the first order that sees weight 6) this gives **$\Omega(n^2)$ for all partitions whose parts have $p_3=O(n)$** (Cor 8.3).
  - That class includes profile flats with any number of blocks, the linear-constraint flats that defeated the order-2 bound, and flats with $O(1)$ points of weight $\le6$.
- *Weight-6 question, answered negatively (Thm 9.1).* For every order $k$, the global sieve $-\tfrac12(-1)^{e_2}\mathbf 1_{\mathrm{Even}}$ alone has eigenvalue $-2^{k-1}$ on the whole negative eigenspace $V_k$ of the target $A_{J(n,k)}$. The reason: $e_2(a+b)=\lvert a\cap b\rvert+k$ on $k$-sets, so a quadratic phase makes the sumset matrix congruent to a Hadamard–Gram matrix. **No sumset-matrix inertia bound, of any order, survives the sieve.** A stabilizer lower bound needs a non-congruence-invariant.
- *Sparse/dense dichotomy (Lemma 10.2).* An edge-free flat with injective labels has a trace that is a partial Steiner quadruple system ($\le\binom n3/4$ 4-sets). Dense traces require identified coordinates, i.e. profile-like structure.

**Sketch.** *Phase-free no-go (Thm 9.2).* Code-quotient flats (BCH labellings of redundancy $k\log n$) have $p_k=\Theta(n^k)$. So for any fixed finite set of orders, $O(1)$ flats meet all the inertia constraints. Inertia cannot prove $R_4(n)$ or $P(n)$ superconstant against arbitrary flats. An explicit $p=3n/4$ instance is Proved (Prop 4.4); the $\Theta(n^2)$ instance for $k=2$ needs a Weil bound.

**Open.**
- Question 4.5 ($R_4=\Omega(n^2)$) remains open in both directions. Conjecture 10.1 ($\lvert T\rvert p\le Cn^4$) holds on all examples but is insufficient alone.
- The missing ingredient is a disjointness/packing argument. For instance: sparse (Sidon-type) traces are partial Steiner systems of size $O(n^3)$, while dense traces are few.

**Most promising next step.** Use Lemma 10.2's dichotomy. Parts with injective labels have traces of size $\le\binom n3/4$. Parts with non-injective labels factor through a coarser labelling of the coordinate classes, i.e. they are "profile-like" over the classes. The goal is to show, by induction on the number of classes, that non-injective parts contribute $O(\#\text{classes})$ inertia per unit of trace. That is an inertia bound proportional to trace size for the profile-like parts, which would leave the sparse parts to a counting argument. If instead a code-quotient-heavy partition of $\binom{[n]}4$ with $o(n^2)$ parts exists, it is the first step towards $P(n)=o(n^2)$. If instead a code-quotient-heavy partition of $\binom{[n]}4$ with $o(n^2)$ parts exists, it is the first step towards $P(n)=o(n^2)$.
