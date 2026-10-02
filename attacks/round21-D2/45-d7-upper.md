# Route 45: is $\chi(D^7_2)=5$?

Pure reasoning, hand checks only. Work on $V_7=V_{\rm even}(7)\cong\mathbb F_2^6$, where the target is $\mathbf 1_{K_7}$ (21 points). Write $j_v=1^7+e_v$ for the weight-6 points, $e_2(x)=\binom{\lvert x\rvert}2$ mod 2, and $S$ for the 6-point set $\{\lvert y\rvert\in\{1,5\}\}$ in the odd layer $O_5\subseteq\mathbb F_2^5$.

## Plan
1. A parity lemma for "indicator + one term" decompositions.
2. Route 17's $\Pi$: slot analysis of 3-term decompositions.
3. The junk-calculus attempts: sieve plus shared aux; planes through $0$.
4. Complement splitting: what $\chi(h)=3$ needs.
5. Necessary conditions for rank 5; verdict.

## Log

### Entry 1. Parity lemma (Proved)

**Lemma 1.1.** Let $L\subseteq V_7$ with $\mathbf 1_L$ of $\mathbb F_2$-degree $\le5$ on $V_7$, e.g. any Boolean combination of two quadric level sets (degree $\le4$). If $\mathbf 1_{K_7}=\mathbf 1_L+g$ with $g$ a single stabilizer state, then $g=\pm\delta_p$ is a point term.

*Proof.* A function $F:\mathbb F_2^6\to\mathbb F_2$ has degree 6 iff $\sum_xF(x)=1$, i.e. iff its support is odd. Here $\lvert K_7\rvert=21$ is odd, so $\deg\mathbf 1_{K_7}=6$, while $\deg\mathbf 1_L\le5$ makes $\lvert L\rvert$ even. Hence $\mathrm{supp}\,g=L\triangle K_7$ has odd size. A flat of odd size is a point. $\square$

(Consistency: route 17's $\Pi=\mathbf 1_{\{e_2=1,\ x_6x_7=0\}}$ has degree 4 and $\lvert\Pi\rvert=22$, and $C$ has 3 points, which is odd. ✓)

**Corollary 1.2 (Proved).** No pair of real quadrics $Q_1,Q_2$ on $V_7$ gives a 5-term decomposition of the form $\tfrac14(1\pm\sigma_1)(1\pm\sigma_2)+g$.

*Proof.* By Lemma 1.1, $L=\{Q_1=a,Q_2=b\}$ would be $K_7\cup\{p\}$ or $K_7\setminus\{e\}$. Replacing $Q_k$ by $Q_k+1$ if needed, take $a=b=1$. By route 1's Lemma Q, $Q_k=c_k(1+e_2)+t_k(X)$. Let $F_k$ be the edges with $t_k=0$ and $f_k(X)$ the number of $F_k$-edges inside $X$. Hand computation from $t_k(X)=e_2+f_k(X)$:
- $0\in L$ iff $c_1=c_2=1$;
- a 4-set $X$ is in $L$ iff $f_k(X)\equiv1+c_k$ for $k=1,2$;
- $[7]\setminus v$ is in $L$ iff $f_1,f_2$ are both even on it, i.e. $\lvert F_k\rvert-\deg_{F_k}(v)$ is even;
- an edge is in $L$ iff it is not in $F_1\cup F_2$.

$L\supseteq K_7\setminus\{e\}$ forces $F_1\cup F_2\subseteq\{e\}$. Go through the cases:
- $F_1=F_2=\emptyset$: all seven $j_v$ lie in $L$.
- $(c_1,c_2)=(1,1)$: at least 25 four-sets lie in $L$.
- Exactly one of $F_1,F_2$ equals $\{e\}=\{ab\}$: $j_a,j_b\in L$, and $L\triangle K_7\supseteq\{j_a,j_b\}$ (plus $e$ if $e\notin L$), so it is not a single point.
- $F_1=F_2=\{e\}$ with $(c_1,c_2)=(0,0)$: 10 four-sets lie in $L$.
- $F_1=F_2=\{e\}$ with $(1,0)$ or $(0,1)$: $L\triangle K_7=\{e,j_a,j_b\}$, three points.

All fail. $\square$

So the "four-term quadric product" family is dead. Its best member is exactly route 17's $\Pi+C$, or equivalently $F_1=\{12\}$, $F_2=\{34\}$, $(c_1,c_2)=(0,0)$, which gives $L\triangle K_7=\{12,34,1234\}$. That is three points of the 2-flat $\{0,12,34,1234\}$, costing 2, so total 6.

### Entry 2. Is $\chi(\Pi)=3$? Slot analysis (Proved for three of the four configurations)

Coordinates on $V_7$: $(y,x_6)$ with $y\in\mathbb F_2^5$ and $x_7$ fixed by parity. The *slot* of a point is $(x_6,x_7)$. A term's slot set is an affine subspace of $\mathbb F_2^2$. The slices of $\Pi$ are:
- slot $00$: $D^5_2$ on $V_5$ (rank 2, unique pair $\{\tfrac12,-\tfrac12(-1)^{e_2}\}$, route 1 (F2));
- slots $01$ and $10$: $\mathbf 1_S$ on $O_5$ (6 points, one relation, rank 2);
- slot $11$: $0$.

**Facts used (Proved).**
- (i) Every rank-2 decomposition of $\mathbf 1_S$ is common-support on the 4-flat, with moduli $\tfrac12,\tfrac12$ and both terms equal to $\tfrac12$ on $S$. Distinct supports would need a hyperplane holding $\ge6$ points of $S$ (route 1 Lemma R2(D)), but $S$ spans the 4-flat affinely, so a hyperplane holds $\le5$. On $S$, $\lvert a\rvert=\lvert1-a\rvert=\tfrac12$ forces $a=\tfrac12$.
- (ii) If a stabilizer phase is $\equiv1$ (or const$\cdot$character) on one coset of a hyperplane, then on the other coset it is const$\cdot$character. This follows from route 1 Fact 1: the ratio along a translation is $i^{\ell_1}(-1)^{\text{affine}}$.
- (iii) $(-1)^{e_2}$ is not const$\cdot$character on $V_5$, nor on $O_5$, nor $i^{e_2+\text{lin}}$. On $V_5$: $\ell(e_1+e_2)=\ell(e_1+e_3)+\ell(e_2+e_3)$ would give $1=0$. On $O_5$: the values at weights $1,3,5$ are $0,1,0$, while a character that is constant on the $e_i$ is constant on $O_5$.

Each of slots $00,01,10$ needs $\ge2$ terms, and slot $11$ needs $0$ or $\ge2$. With 3 terms the slot configurations are:
- **(a)** the triangle $\{00,01\},\{00,10\},\{01,10\}$;
- **(b)** two full terms plus a third;
- **(c)** a full term, a line $\{11,s\}$, and the complementary line.

**(a) is impossible.** Let $t_A$ sit on slots $\{00,01\}$ and $t_B$ on $\{00,10\}$.
- Taking $t_A\vert_{00}=\tfrac12$: fact (i) gives $t_A=\tfrac12$ on $S_{01}$. Fact (ii) and "$\equiv1$ on the $e_i$" then give $t_A\equiv\tfrac12$.
- Then $t_B=-\tfrac12(-1)^{e_2}$ on $V_{\rm even}([6])$. This is forced the same way, via $\beta'=-\beta(-1)^{e_2}$.
- So $t_C\vert_{01}=\tfrac12(-1)^{e_2(y)}$ and $t_C\vert_{10}=\tfrac12$. The ratio across the translation is $(-1)^{e_2}$ on $O_5$, contradicting (ii)+(iii).
- The other assignment is the same after swapping $6\leftrightarrow7$.

**(c) is impossible.**
- If the line through $11$ is $\{11,00\}$: $t_2\vert_{00}$ is the other $D^5_2$ term and $t_2\vert_{11}=-t_1\vert_{11}$ is const$\cdot$character. Their ratio would have to be $(-1)^{e_2}$ times a character on $V_5$, contradicting (iii). Both choices of $t_1\vert_{00}$ fail.
- If the line is $\{11,01\}$ (or $\{11,10\}$): the complementary term *is* a stabilizer state, e.g. $t_3=-\tfrac12(-1)^{e_2(y)+\lvert y\rvert}$ on $\{x_7=0\}$, hand-checked. But $t_2$ on $\{x_7=1\}$ is $\tfrac12(-1)^{e_2}$ (or $\tfrac12$) on $O_5$ and const$\cdot$character (or const$\cdot(-1)^{e_2}$) on $V_5$, again contradicting (iii).

**(b1): two full terms, the third inside slot $11$. Impossible.** $t_1,t_2$ carry all three target slots, so on each of them they form the forced pair.
- Hand check: $t_2=-\tfrac12(-1)^{e_2(y)+\lvert y\rvert}$ on $\{x_6=0\}$ is consistent.
- The translate to $x_6=1$ forces $t_2\vert_{11}=\pm\tfrac12(-1)^{e_2}\cdot$const$\cdot$character, while $t_1\vert_{11}$ is const$\cdot$character.
- So $t_3=-(t_1+t_2)\vert_{11}$ is either supported on a level set of $e_2+$linear in $V_5$, of size 6 or 10 and not a flat ($e_2\vert_{V_5}$ is the dot product, nondegenerate on the 4-space), or of modulus $1/\sqrt2$ with phase $i^{e_2+\text{lin}}$, which is not a stabilizer phase by route 1 Fact 1(ii).

**(b2): two full terms, the third meeting a target slot. Open.** It needs a three-term overlap on some target slot.

**Status:** $\chi(\Pi)=3$ is excluded except in configuration (b2) (Proved for (a), (c), (b1)). The route to 5 through $\chi(\Pi\pm\delta_0)=4$ is not analysed here.

### Entry 3. Junk calculus at $n=7$: the aux point is always $0$ (Proved)

All natural corrections have the same shape: junk plus the origin forms a set with one even relation, i.e. a copy of $\Xi$.

- **$K_7$ sieve.** The junk is $\{j_1,\dots,j_7\}$ with $\sum_vj_v=8\cdot1^7=0$. That is a relation of odd length 7, so the $j_v$ are affinely independent: an affine $W_7$, rank 4, total 6. Adding the origin gives 8 points with one even relation, a $\Xi_6$ of rank 3, but then the origin must be cancelled: $3+1$.
- **$K_6([6])$ sieve + star at 7.** The remainder is star$_7-\delta_{j_7}$. Since $\sum_{i\le6}(e_i+e_7)=1^60=j_7$, the only relation has odd length 7. So the remainder is an affine $W_7$ (rank 4, checked: no even subset sums to $0$), total 6. With the origin: $\Xi_6$ (3) plus cancelling the origin (1).
- **Route 17's $\Pi+C$.** $C$ lies on the plane $\{0,67,j_6,j_7\}$, costing a plane term plus $\delta_0$ (2).

**Lemma 3.1 (the origin cannot be paid by the sieve part; Proved).** Let $f$ be a common-support rank-2 function on $V_{\rm even}(U)$, $\lvert U\rvert\ge5$, with $f=1$ on every edge of $K_U$. Then $f$ depends only on $e_2(x)$. So $f(0)=f(\text{every weight-4 point})$: if $f(0)\ne0$, all $\binom{\lvert U\rvert}4$ weight-4 points are junk.

*Proof.* $f=a\varphi_1+b\varphi_2$. On edges, $a\varphi_1+b\varphi_2=1$ and constant modulus force $\varphi_2/\varphi_1$ to be constant on edges. By Lemma Q and route 1 Fact 1 ($i^{\ell}$ constant on edges forces $\ell_i$ equal, and $i^{\ell_1\lvert x\rvert}=(-1)^{\ell_1e_2(x)}$ on even $x$), the ratio is $(-1)^{c(1+e_2)+te_2}$, a function of $e_2$. The same holds for $\varphi_1$ up to a constant. $\square$

(With distinct supports, a rank-2 function equal to 1 on all 21 edges needs a full-constant term on a $K_6$ flat, which has 17 junk points.)

**Consequences (Proved).**
- **Any decomposition containing an exact sieve pair has $\ge6$ terms.** This covers the $K_7$ pair (remainder $\cong W_7$), a $K_6$ pair (remainder = affine $W_7$, as above) and a $K_5$ pair (remainder $K_{1,1,5}$, rank 4 by route 17 Prop 1.1).
- A rank-5 decomposition therefore uses no exact sieve pair. Its "sieve-like" structure must be spread across terms, as in route 17's $\Pi$, where two $K_6$ sieves overlap in a $K_5$ and share terms.

### Entry 4. Complement splitting reduces to a uniqueness lemma (Proved reduction)

Route 1 gives $\chi(D^7_2)\le2+\chi(h)$ with $h=D^7_2-D^7_6$. In the coordinates $y\in\mathbb F_2^6$ of $V_7$, route 4 Entry 6 writes $h'=(D^6_2-\delta_{1^6})$ on even $y$ plus $(W_6-D^6_5)$ on odd $y$. So 5 via this route needs $\chi(h)=3$.

- $D^6_2-\delta_{1^6}$ has rank exactly 3: no rank 2 (route 4, 6.5), and the known decomposition is $\tfrac12\mathbf 1-\tfrac12(-1)^{e_2}-2\delta_{1^6}$. So the even-$y$ restriction is **tight**, and any rank-3 decomposition of $h$ restricts to a minimal decomposition of $D^6_2-\delta_{1^6}$.
- **The known minimal decomposition does not lift (Proved).** Each term's odd part is a twisted translate:
  - $A=\tfrac12\kappa\chi_u$;
  - $B=-\tfrac12\kappa'(-1)^{e_2}\chi_{u'}$, using $e_2(y+d)=e_2(y)+\text{affine}$;
  - $C$, a point or line term covering at most one odd point.

  On the 20 weight-3 points (target $0$, with $e_2=1$), $A+B=0$ forces $\kappa'\chi_{u'}=\kappa\chi_u$ there. A character constant up to a sign on all weight-3 vectors has $u+u'\in\{0,1^6\}$, so $\kappa'\chi_{u'}=\kappa\chi_u$ on all odd $y$. Then $A+B=\tfrac12\kappa\chi_u(1-(-1)^{e_2})$ vanishes on the six weight-1 points, where the target is $+1$, and $C$ fixes at most one of them. ✗

  The variant with $(-1)^{c(1+e_2)}$ prefactors is the same computation.
- **Reduction.** If $D^6_2-\delta_{1^6}$ has a unique rank-3 decomposition (call this **U$'$**, the analogue of route 1's Thm 7 for $D^6_2$), then $\chi(h)\ge4$ and complement splitting never gives 5.
- **Plausibility of U$'$.** The restrictions are $\{x_v=0\}\to D^5_2$ (rank 2, unique) and $\{x_v=1\}\to$ a signed 6-point $\Xi_4$ (rank 2, common support only, Entry 2 fact (i)). Both are rigid, so a Thm-7-style case split should work. I did not write it out.

### Entry 5. Necessary conditions for a 5-term decomposition of $K_7$ (collected)

A rank-5 decomposition $\mathbf 1_{K_7}=\sum_{k=1}^5c_ks_k$, with all terms WLOG in $V_7$ (route 1 Fact 0), must satisfy all of the following.

1. **No exact sieve pair** ($K_5$, $K_6$ or $K_7$) among its terms (Entry 3, Proved).
2. **No four terms form a two-quadric product** $\tfrac14(1\pm\sigma_1)(1\pm\sigma_2)$ (Cor 1.2, Proved, real quadrics). More generally, if four terms sum to a $0/1$ function of $\mathbb F_2$-degree $\le5$, the fifth is a point and $\chi(\mathbf 1_{K_7}\mp\delta_p)=4$ (Lemma 1.1).
3. **Not all terms $S_5$-invariant** (route 17 Prop 2.4). The only open symmetric case is one orbit of five $S_4$-stabilised terms.
4. **Not partitionable** into groups of types $1^5$, $1{+}1{+}1{+}2$, $1{+}2{+}2$, or $2{+}3$ with a $K_5$ group (route 17 Entry 1).
5. **Incidence** (route 1 §26–28):
   - at most one term inside each $\{\lvert x_T\rvert\text{ even}\}$ ($\lvert T\rvert=3$);
   - at most two terms inside each $\{x_v=0\}$, $\{x_v=1\}$, $\{x_v=x_w\}$, $\{x_v\ne x_w\}$;
   - at least 4 terms meet every $\{x_v=0\}$ (Prop 9; its $D^6_2$ input is now route 1's hand Thm 7, the $a\ne0$ subcase is still Sketch);
   - the co-kill graph is not complete.
6. **Not via route 17's $\Pi$ in slot configurations (a), (c), (b1)** (Entry 2). Not via complement splitting if U$'$ holds (Entry 4).
7. **The origin problem.** Every junk-killing correction found needs a nonzero value at $0$, and by Lemma 3.1 no sieve-like pair can supply it.
   - So some term must be nonzero at $0$, i.e. supported on a linear subspace of $V_7$, and carry a useful value there.
   - Its $\{x_v=0\}$ restrictions are nonzero for every $v$. So on each $\{x_v=0\}$ (target $D^6_2$, whose rank-3 decomposition is unique and vanishes at $0$ in total) this term is cancelled at $0$ by others.

   (This last point is a Sketch.)

**Verdict: 6 is plausible (moderate confidence).**
- Every construction family, old and new, stops at exactly 6: sieve+star, $K_5+K_{1,1,5}$, complement splitting, $\Pi+C$, the two-quadric family, junk calculus with shared aux, and $S_5$-symmetric decompositions.
- In each case the obstruction is the same: the cheapest junk configurations need the origin as their shared aux point, and the origin is exactly where every rank-2 edge-covering piece must vanish (Lemma 3.1).
- Against: the lower-bound machinery cannot yet reach 6. Lemma 8's moduli argument is inconclusive at rank 5 (route 1 §32), and configuration (b2) of Entry 2, the route $\chi(\Pi\pm\delta_0)=4$ and a rank-4 $K_7\setminus e$ are unexcluded.

## Summary

- **Proved, parity lemma:** if $\mathbf 1_{K_7}=\mathbf 1_L+g$ with $\deg_{\mathbb F_2}\mathbf 1_L\le5$ on $V_7$ and $g$ one stabilizer term, then $g$ is a point (because $\lvert K_7\rvert=21$ is odd). Hence no two real quadrics cut out $K_7\pm$ point, and **the whole "two-quadric product + 1" family gives at best 6** (route 17's $\Pi+C$ is its optimum).
- **Proved:** $\chi(\Pi)=3$ is impossible in the slot configurations (a) triangle, (c) full+line+line, and (b1) two full terms plus a slot-11 term. The engine is that $(-1)^{e_2}$ is never const$\cdot$character on $V_5$ or $O_5$. Configuration (b2) remains open.
- **Proved:** any decomposition containing an exact $K_5$, $K_6$ or $K_7$ sieve pair has $\ge6$ terms. The remainders are $K_{1,1,5}$, an affine $W_7$ and $\cong W_7$, all rank 4. **Lemma 3.1:** a common-support rank-2 piece equal to 1 on all edges depends only on $e_2$, so it cannot pay the origin without making all weight-4 points junk.
- **Proved reduction:** complement splitting gives 5 iff $\chi(h)=3$. The known minimal decomposition of $D^6_2-\delta_{1^6}$ does not lift, so uniqueness (U$'$) would kill this route.
- **Junk calculus at $n=7$:** every cheap junk configuration ($\{j_v\}$, star$+j_7$, route 17's $C$) becomes a $\Xi$ only with the origin as aux, which costs one extra term. That is exactly the gap between 5 and 6.
- **Verdict:** no 5-term decomposition found. **$\chi(D^7_2)=6$ is plausible (moderate confidence)**, with seven collected necessary conditions (Entry 5). The remaining escape routes are (b2), $\chi(\Pi\pm\delta_0)=4$, $\chi(K_7\setminus e)=4$, and non-symmetric decompositions with a term supported on a linear subspace carrying value at $0$.
- **Most useful next steps:**
  - prove U$'$ (uniqueness for $D^6_2-\delta_{1^6}$) by a Thm-7-style split;
  - decide $\chi(K_7\setminus e)=4$: it has 20 edges at rank 4, the extremal $f(4)$ case, and $\chi(K_7\setminus e)\le4$ would give 5 by adding a point term.

---

# Part 2: $\chi(K_7\setminus e)$

Take $G=K_7\setminus\{67\}=K_5\vee\overline{K_2}$, the complete multipartite graph $K_{2,1,1,1,1,1}$ with 20 edges. Use the slots $(x_6,x_7)$ of Entry 2. The slices of $\mathbf 1_G$ on $V_7$ are:
- slot $00$: $D^5_2$ (rank 2, unique pair $\{\tfrac12,-\tfrac12(-1)^{e_2}\}$, both full on $V_5$);
- slot $01$: $W_5=\{y=e_i\}\subseteq O_5$ (rank 3);
- slot $10$: $W_5$ (rank 3);
- slot $11$: $0$, since $e_6+e_7$ is not an edge.

### Entry 6. Bounds (Proved)

- **Upper bound, $\chi(G)\le5$.** $\Pi=\mathbf 1_G+\delta_{j_6}+\delta_{j_7}$ (route 17, rank $\le4$), and $j_6+j_7=e_6+e_7\ne0$, so $\{j_6,j_7\}$ is a line: $\mathbf 1_G=\Pi-(\delta_{j_6}+\delta_{j_7})$.
- **Lower bound, $\chi(G)\ge4$.** Restricting to $\{\lvert x_T\rvert\text{ odd}\}$ with $T=\{1,2,3\}$ leaves all cross edges between $T$ and $\{4,5,6,7\}$ (the missing edge $67$ is not a cross edge). That is $K_{3,4}\cong W_3\otimes W_4$, rank $\gamma(3,4)=4$ (route 3). The same holds for all $T\subseteq[5]$ and all $T=\{6,7,a\}$, 20 sets in all. **In a 4-term decomposition every term meets all 20 of these sets, and each restriction is a minimal decomposition of $K_{3,4}$.**
- **Projection check.** $\Pi_{+X_6X_7}\mathbf 1_G\cong\lvert+\rangle\otimes\varphi_0$ with $\varphi_0=\tfrac12D^5_2\otimes\lvert0\rangle+W_5\otimes\lvert1\rangle$. Hand check: CNOT $6\to7$ maps $\lvert00\rangle+\lvert11\rangle\mapsto\sqrt2\lvert+\rangle\lvert0\rangle$ and $\lvert01\rangle+\lvert10\rangle\mapsto\sqrt2\lvert+\rangle\lvert1\rangle$. So $\chi(G)\ge\chi(\varphi_0)\ge4$ by route 1 Thm 2, which is consistent. **If $\chi(\varphi_0)=5$, then $\chi(G)=5$.** $\Pi_{-X_6X_7}\mathbf 1_G=\tfrac12K_5\otimes(\lvert00\rangle-\lvert11\rangle)$ has rank 2, so Lemma A with $L_Z$ gives only 3 here.
- **The parity lemma does not apply:** $20$ is even.

### Entry 7. Slot configurations of a 4-term decomposition (Proved enumeration)

A term's slot set is an affine subspace of $\mathbb F_2^2$. Name them:
- $F$: all four slots;
- $A=\{01,10\}$, $B=\{00,01\}$, $C=\{00,10\}$;
- $L_s=\{11,s\}$ for $s\in\{00,01,10\}$;
- points $P_s$.

We need $\ge2$ terms at $00$, $\ge3$ at each of $01$ and $10$, and $0$ or $\ge2$ at $11$. Solving these counts by hand with 4 terms leaves exactly the following configurations (up to $6\leftrightarrow7$):
- **I** $\{A,A,B,C\}$;
- **II** $\{F,L_{00},A,A\}$;
- **III** $\{F,L_{01},A,C\}$;
- **IV** two $F$'s plus two non-full terms;
- **V** $\{F,F,F,A\}$ (three full terms and no $A$ is impossible: slot 01 would carry three full traces, but no minimal $W_5$ decomposition has three 4-dimensional traces, route 1 Thm 8);
- **VI** four $F$'s.

Key count: with $F=0$, slot-11 terms cannot coexist with the requirements. Otherwise $a=\#A$ satisfies $2a+b+c\ge6$ and $a+b+c\le4$, so $a=2$ and $b=c=1$.

### Entry 8. Configurations I, II, III and IV-tight are impossible (Proved)

The tools are Entry 2's facts (ii) and (iii), and route 1 Thm 8 (corrected list): **the only minimal $W_5$ decomposition with a 4-dimensional trace is the sieve type, two full modulus-$\tfrac12$ traces $\tfrac12(-1)^R$, $\tfrac12(-1)^{R+e_2}$ plus the point $\omega$.**
- On $O_5$ with $S=\{e_i\}$, the point is $\omega=1^5$, i.e. $j_6$ at slot 01 and $j_7$ at slot 10.
- The two full traces equal $\tfrac12$ on $S$. Their ratio is $(-1)^{e_2(y)}$ on $O_5$.
- Hand check: on $S$, $\lvert a\rvert=\lvert1-a\rvert=\tfrac12$ forces $a=\tfrac12$, and on the weight-3 points the two traces are opposite.

If slot 00 carries exactly 2 terms, they are the $D^5_2$ pair, full on $V_5$. So each of them is full at every slot it touches, being a flat that contains a 4-dimensional coset.

**I $\{A,A,B,C\}$.**
- Slot 00 is tight, so $B,C$ are full, and slots 01 and 10 are tight and of sieve type. Hence one $A$ is full at both slots (call it $t_1$) and the other is the line $\{j_6,j_7\}$.
- If $B\vert_{00}=\tfrac12$: fact (ii) plus the value $\tfrac12$ on $S$ give $B\vert_{01}\equiv\tfrac12$. Then $t_1\vert_{01}=\tfrac12(-1)^{e_2}$. Also $C=-\tfrac12(-1)^{e_2(x)}$ gives $C\vert_{10}=\tfrac12(-1)^{e_2(y)}$ (hand check: $e_2(x)=e_2(y)+1$ for odd $y$ with $x_6+x_7=1$), so $t_1\vert_{10}=\tfrac12$.
- So $t_1$'s ratio across the translation $e_6+e_7$ is $(-1)^{e_2}$ on $O_5$, contradicting (ii)+(iii). The case $B\vert_{00}=-\tfrac12(-1)^{e_2}$ is symmetric.

**II $\{F,L_{00},A,A\}$.**
- Slot 00 is tight, so $F$ is all of $V_7$ and $L_{00}$ is all of $\{x_6=x_7\}$.
- If $F\vert_{00}=\tfrac12$: $F\vert_{01}=F\vert_{10}\equiv\tfrac12$ and $F\vert_{11}$ is const$\cdot$character. Then $L_{00}\vert_{11}=-F\vert_{11}$ and $L_{00}\vert_{00}=-\tfrac12(-1)^{e_2}$, so the ratio of $L_{00}$ across $e_6+e_7$ is $(-1)^{e_2}\cdot$char on $V_5$, contradicting (iii).
- If $F\vert_{00}=-\tfrac12(-1)^{e_2}$: write $F=-\tfrac12(-1)^{e_2(x)}\varphi'$ with $\varphi'\equiv1$ on slots 00, 01, 10 and const$\cdot$char on 11. Then $L_{00}\vert_{11}\propto(-1)^{e_2(y)}\cdot$char, using $e_2(x)=e_2(y)+1$ on slot 11, while $L_{00}\vert_{00}=\tfrac12$. Contradiction.

**III $\{F,L_{01},A,C\}$.**
- Slot 00 is tight, so $F=V_7$ and $C$ is full on $\{x_7=0\}$.
- Slot 10 is tight with two full traces, so it is of sieve type and $A$ is the line $\{j_6,j_7\}$.
- Slot 01 is tight with $F$ full, so it is of sieve type and $L_{01}$ is full there.
- If $F\vert_{00}=\tfrac12$: $L_{01}\vert_{01}=\tfrac12(-1)^{e_2(y)}$ and $L_{01}\vert_{11}=-F\vert_{11}=$ const$\cdot$char. The two cosets of $\{x_7=1\}$ contradict (ii)+(iii).
- If $F\vert_{00}=-\tfrac12(-1)^{e_2}$: $L_{01}\vert_{01}=\tfrac12$ and $L_{01}\vert_{11}\propto(-1)^{e_2(y)}\cdot$char. Contradiction.
- Along the way, $C=-\tfrac12(-1)^{e_2(y)+\lvert y\rvert}$ (respectively $C=\tfrac12$) is a genuine stabilizer state. The failure is only in $L_{01}$.

**IV-tight (two full terms $t_1,t_2$, with $t_3,t_4$ avoiding slot 00).**
- Slot 00 is tight, so $t_1,t_2$ are all of $V_7$ with $t_1\vert_{00}=\tfrac12$ and $t_2\vert_{00}=-\tfrac12(-1)^{e_2}$. Hence $\psi:=t_2/t_1$ equals $-(-1)^{e_2}\cdot$const on slot 00.
- Every slot-01 and slot-10 incidence with exactly 3 terms is of sieve type, which forces $\psi\propto(-1)^{e_2(y)}\cdot$char there.
- At slot 11, $t_1+t_2=\tfrac12t_1(1+\psi)$ has support a level set of $e_2+$affine on $V_5$ (6 or 10 points, not a flat; $e_2\vert_{V_5}$ is the nondegenerate dot product), or has modulus $1/\sqrt2$ with phase $i^{e_2+\text{aff}}$.
- The possible $t_3,t_4$ are:
  - $\{L_{01},L_{10}\}$: lines, with slot-11 traces of at most 2 points;
  - $\{A,L_s\}$ or $\{A,P_{11}\}$: one term at 11;
  - $\{A,A\}$ or points: none at 11.

  None of them can cancel that set. ✗

### Entry 9. What remains for $\chi(G)=4$ (partial)

- **IV-loose:** two slot-full terms, with $t_3$ or $t_4$ touching slot 00. Slot 00 is then not tight, so the full terms need not be all of $V_7$. Their traces have a common dimension $k$ at all four slots. At least one of slots 01, 10 is tight, and route 1 Thm 8 then restricts $(k,k)$ to $(1,1)$, $(2,2)$, $(3,3)$ or $(4,4)$.
  - $k=4$ reduces to the IV-tight argument, since the ratio is $(-1)^{e_2}$ on the tight slot and slot 11 is covered only by lines.
  - $k\le3$: the two slot-full terms are small flats, and slot 00 ($D^5_2$, 10 edges) must be covered by $t_1,t_2$ plus the one or two terms touching it. For $k\le2$, each of $t_1,t_2$ carries $\le3$ edges of slot 00 (a plane), so $t_3,t_4$ must carry $\ge4$ K5-edges. I did not finish $k=3$.
- **V** $\{F,F,F,A\}$: slot 00 has three slot-full terms (not tight); slot 11 has $t_1+t_2+t_3=0$. Open.
- **VI**, four slot-full terms. In the common-support sub-case ($A_l=V_7$ for all $l$, $d=6$), route 12 §4 applies with $r$ the rank of the $i$-twists:
  - $r=0$: $G=\{Q_2=Q_3=0\}$ for real quadrics (Lemma 4.2). This is **excluded by Cor 1.2** (no two real quadrics cut out $K_7\setminus e$). ✓
  - $r=1$: both pieces are 5-dimensional, so Lemma 4.2 forces $c=\alpha=\beta=\gamma$ up to signs on each nonempty piece. The twists are then real, which collapses to $r=0$. With one piece empty, $G$ would lie in a hyperplane, but $\mathrm{aff}(G)=V_7$. **Excluded (Sketch).**
  - $r=3$: excluded by route 12 Thm 4.5.
  - $r=2$: open. Route 12's parity theorem gives only "$\lvert E\rvert$ even", and $20$ is even.

  Non-common-support VI is open.

**Status: $4\le\chi(K_7\setminus e)\le5$, undecided.**
- Excluded (Proved): configurations I, II, III, IV-tight, and common-support VI with $r\in\{0,3\}$ ($r=1$ Sketch).
- Open: IV-loose with $k\le3$, V, VI with $r=2$, and non-common-support VI.
- Decisive shortcut: $\chi(\varphi_0)=5$ for $\varphi_0=\tfrac12D^5_2\otimes\lvert0\rangle+W_5\otimes\lvert1\rangle$ would give $\chi(G)=5$ at once, because $\Pi_{+X_6X_7}\mathbf 1_G\cong\lvert+\rangle\otimes\varphi_0$.

I lean towards $\chi(G)=5$ (moderate-low confidence). Every configuration built on a $D^5_2$ pair dies on the same $(-1)^{e_2}$-is-not-a-character obstruction that killed $\Pi$.

**U$'$** (uniqueness for $D^6_2-\delta_{1^6}$) was not attempted in this part.

## Summary 2

- **$\chi(K_7\setminus e)$: $4\le\chi\le5$, not decided.**
  - Upper bound: $\Pi$ minus the line $\{j_6,j_7\}$.
  - Lower bound: 20 tight $K_{3,4}$ restrictions, or $\Pi_{+X_6X_7}$ reducing to route 1's $\varphi_0$.
- **Proved:** a 4-term decomposition of $K_7\setminus67$ falls into slot configurations I–VI (Entry 7). **I, II, III and IV-tight are impossible** (Entry 8). Common-support VI is excluded for $r=0$ (Cor 1.2) and $r=3$ (route 12); $r=1$ is Sketch.
  - The single engine is: the tight $D^5_2$ pair plus sieve-type $W_5$ slices force a term whose ratio across a slot translation is $(-1)^{e_2}$, and that is never const$\cdot$character on $V_5$ or $O_5$.
- **Open:** IV-loose ($k\le3$), V $\{F,F,F,A\}$, VI with $r=2$, and non-common-support VI.
- **Shortcut:** $\chi(\varphi_0)=5$ implies $\chi(K_7\setminus e)=5$ and closes this route to $\chi(D^7_2)=5$. $\varphi_0$ is route 1's 6-qubit state, already known to have rank $\ge4$.
- **Lean:** $\chi(K_7\setminus e)=5$ (moderate-low), consistent with $\chi(D^7_2)=6$.

---

# Part 3: $\chi(\varphi_0)$, where $\varphi_0=\tfrac12D^5_2\otimes\lvert0\rangle+W_5\otimes\lvert1\rangle$

### Entry 10. $\chi(\varphi_0)=4$: the shortcut is FALSE (Proved, explicit)

Coordinates: $y\in\mathbb F_2^5$ and $z=\lvert y\rvert\bmod2$. All of $\varphi_0$ lives on $V'=\{(y,\lvert y\rvert\bmod2)\}$. Slice $z=0$ is $V_5$ (target $\tfrac12D^5_2$), and slice $z=1$ is $O_5$ (target $\mathbf 1_S$, $S=\{e_i\}$).

**Theorem 10.1.**
$$\varphi_0=\underbrace{\tfrac14\mathbf 1_{V'}}_{t_1}\ \underbrace{-\ \tfrac14(-1)^{e_2(y)+\lvert y\rvert}\mathbf 1_{V'}}_{t_2}\ +\ \underbrace{\tfrac14(-1)^{y_1y_2}\mathbf 1_{O_5}}_{t_3}\ +\ \underbrace{\tfrac14(-1)^{y_1y_2+e_2(y_1,\dots,y_4)}\mathbf 1_{O_5}}_{t_4}.$$
Here $\mathbf 1_{O_5}$ means the slice $z=1$. Each term is a quadratic phase on a flat, so $\chi(\varphi_0)\le4$, and with route 1 Thm 2, **$\chi(\varphi_0)=4$**.

*Hand check.*
- **Slice $z=0$ ($y$ even, $\lvert y\rvert\in\{0,2,4\}$).** $t_1+t_2=\tfrac14(1-(-1)^{e_2(y)})$, with $e_2=0,1,0$ at weights $0,2,4$. This gives $0,\tfrac12,0$ $=\tfrac12D^5_2$. ✓
- **Slice $z=1$ ($y$ odd).**
  - $t_1+t_2=\tfrac14(1+(-1)^{e_2(y)})$, with $e_2=0,1,0$ at weights $1,3,5$. So it is $\tfrac12$ on $S\cup\{1^5\}$ and $0$ on weight 3.
  - $t_3+t_4=\tfrac12(-1)^{y_1y_2}\,[e_2(y_1..y_4)=0]$. The points of $O_5$ with $\lvert y_{1..4}\rvert\in\{0,1,4\}$ are exactly $e_5$, $e_1..e_4$ and $1^5$, since $y_5$ is fixed by parity. The values are $+\tfrac12$ on $S$ and $-\tfrac12$ at $1^5$ (where $y_1y_2=1$).
  - Total: $1$ on $S$, $0$ at $1^5$, $0$ on weight 3. ✓

**Mechanism.** This is the junk calculus again. The tight $D^5_2$ pair, extended to the odd layer with the twist $(-1)^{\lvert y\rvert}$, leaves $\tfrac12$ on the six-point set $S\cup\{\omega\}$. That set has one relation ($\sum e_i+1^5=0$), so it is a $\Xi_4$, and the signed remainder $\tfrac12(\mathbf 1_S-\delta_\omega)$ costs only 2 (sign freedom, Entry 3 of `22`, with $q=y_1y_2$). This is the gluing that route 1's Thm 2 did not rule out, and Thm 2 is now tight.

**Consequences.**
- The shortcut "$\chi(\varphi_0)=5\Rightarrow\chi(K_7\setminus e)=5$" is dead. $\Pi_{+X_6X_7}$ only certifies $\chi(K_7\setminus e)\ge4$.
- **Why the same trick does not lift to $K_7\setminus e$ (Proved, Entry 8, IV-tight).**
  - In $G$ the slice-0 target has value 1, so the pair has modulus $\tfrac12$. It then produces $\mathbf 1_{S\cup\omega}$ at *both* slots 01 and 10, and it is necessarily nonzero at slot 11: $(-1)^{e_2}$ is not const$\cdot$character, so the pair cannot vanish on the slot-11 coset.
  - The remainders ($-\delta_{j_6}$, $-\delta_{j_7}$, and a 6-point level set at slot 11) cost 3, giving 5.
  - In $\varphi_0$ there is no slot 11, and $\omega$ is absorbed into the $\Xi_4$ remainder. That is exactly what $G$ lacks.
- Route 1's "first open case" $\varphi$ (§9) is now settled at $\eta=0$: rank 4. For $\eta\ne0$, adding $\tfrac\eta2\delta_0$ gives $\le5$, and whether it is 4 is not checked.

## Summary 3

- **FALSE: $\chi(\varphi_0)\ge5$.** Theorem 10.1 gives an explicit 4-term decomposition, hand-checked on both slices:
  - $\tfrac14\mathbf 1$ and $-\tfrac14(-1)^{e_2+\lvert y\rvert}$ on $V'$;
  - $\tfrac14(-1)^{y_1y_2}$ and $\tfrac14(-1)^{y_1y_2+e_2(y_{1..4})}$ on the odd slice.

  Hence **$\chi(\varphi_0)=4$**, and route 1's Thm 2 is tight.
- **Consequence:** the $\Pi_{+X_6X_7}$ shortcut to $\chi(K_7\setminus e)=5$ is closed, and $\chi(K_7\setminus e)\in\{4,5\}$ stays open. The obstruction for $G$ is slot 11 (Entry 8), which $\varphi_0$ does not have.
- **Lesson for the $n=7$ problem:** junk-calculus gluings ($\Xi_4$ remainders with sign freedom) beat naive slice-by-slice counts. Any lower-bound proof for $\chi(D^7_2)\ge6$ or $\chi(K_7\setminus e)\ge5$ must use an argument that sees slot 11, i.e. the missing-edge coset, and not just slices.

---

# Part 4: can slot 11 cost 2? Closing configurations for $G=K_7\setminus67$

### Entry 11. The pair-at-00 gluing cannot reach 4 (Proved)

**Lemma 11.1 (slot-00-tight exclusion).** No 4-term decomposition of $\mathbf 1_G$ has exactly two terms meeting slot 00.

*Proof.* Those two terms restrict to the unique $D^5_2$ pair, so they are full (modulus $\tfrac12$) at every slot they touch. By the enumeration of Entry 7, the configuration is I, II, III, or IV with $t_3,t_4$ avoiding 00. I, II and III are excluded in Entry 8. For IV, here is the sharpened argument, which answers the proposed "joint cancellation with $j_6,j_7$".

- Write the pair as $T=t_1+t_2$, both terms on all of $V_7$. On slot $s\ne00$, $T\vert_s=\tfrac12(a_s+b_s(-1)^{e_2(y)})$ with $a_s,b_s$ each a unit times a character, using $e_2(x)=e_2(y)+1$ on slots 01, 10 and 11 (hand check). So either $T\vert_s=a_s\mathbf 1_{N_s}$ with $N_s$ a level set of $e_2+$affine (6 or 10 points, never a flat), or $\lvert T\vert_s\rvert\equiv1/\sqrt2$.
- **Slot 11.** Target $0$, so $R_{11}=-T\vert_{11}\ne0$ by fact (iii). A single term cannot produce it: a 6- or 10-point non-flat support, or a phase $i^{e_2+\text{aff}}$. So $t_3,t_4$ **both** touch slot 11.
  - Their slot-11 parts form a rank-2 decomposition of $R_{11}$. A 6- or 10-point quadric level set on a 4-flat admits only common-support decompositions: it contains no 3-flat, because $e_2+$affine is not constant on a hyperplane coset. In the $1/\sqrt2$ case, $R_{11}$ is a sum of two full modulus-$\tfrac12$ terms.
  - Either way, both slot-11 traces are **full** (4-dimensional).
- $t_3,t_4$ avoid slot 00 and have full slot-11 traces, so their slot sets are among $L_{01}=\{11,01\}$, $L_{10}=\{11,10\}$, $P_{11}$. The remainders $R_{01}=\mathbf 1_S-T\vert_{01}$ and $R_{10}$ are nonzero ($T\vert_{01}$ is never $\mathbf 1_S$), so the only option is $\{L_{01},L_{10}\}$.
- Then $L_{01}$'s slot-01 trace is full with modulus $\tfrac12$, so $R_{01}$ would have modulus $\tfrac12$ on all 16 points of $O_5$. But $R_{01}$ has zeros and has the value 1 on $S\setminus N_{01}$, or modulus $1/\sqrt2$ off $S$. ✗ $\square$

**Answer to the constructive question: no.** With the $D^5_2$ pair at slot 00, slot 11 forces two full-trace terms there, and they cannot also produce the $W_5$ slots. The cost is $2+3=5$ (Entry 10's discussion). The $\Xi$-cleanup that saved a term for $\varphi_0$ needs the pair's leftover and the $W_5$ target to share a slot, and in $G$ the unavoidable slot-11 leftover shares no slot with any target.

**Lemma 11.2 (vertex lemma; Proved).** In every 4-term decomposition of $\mathbf 1_G$, every term meets $\{x_6=0\}$ and every term meets $\{x_7=0\}$.

*Proof.*
- $\{x_6=0\}$ carries $K_6$ on $[5]\cup7$, i.e. $D^6_2$, of rank 3, so at least 3 terms meet it.
- If exactly 3 do, they restrict to the unique rank-3 decomposition $\{\tfrac12\mathbf 1,-\tfrac12(-1)^{e_2},-\delta_{j_6}\}$ (route 1 Thm 7, by hand). The first two are full on slots 00 and 01, and $j_6$ lies at slot 01.
- So slot 00 is met by exactly two terms, contradicting Lemma 11.1.
- The same argument works for $x_7$. $\square$

**Consequences.**
- No term lies inside $\{x_6=1\}$ (slots 10, 11) or inside $\{x_7=1\}$ (slots 01, 11). So the slot types $L_{01}$, $L_{10}$, $P_{01}$, $P_{10}$, $P_{11}$ never occur.
- $\{x_6=1\}$ carries $W_5$ (rank 3), so at least 3 terms have a nonempty slot-10 part, and likewise at least 3 have a slot-01 part.

### Entry 12. The remaining configurations (partial)

After Lemmas 11.1 and 11.2, a 4-term decomposition has $\ge3$ terms at slot 00, and its terms have slot types in $\{F,A,B,C,L_{00},P_{00}\}$. The enumeration of Entry 7 reduces to:
- **IV$'$:** two $F$ plus $\{t_3,t_4\}\subseteq\{A,B,C,L_{00},P_{00}\}$, at least one touching 00, with slots 01 and 10 each receiving $\ge1$ more. The allowed pairs are $\{B,C\}$, $\{A,B\}$, $\{A,C\}$, $\{A,L_{00}\}$ and $\{A,P_{00}\}$.
- **V:** $\{F,F,F,A\}$.
- **VI:** $\{F,F,F,F\}$.

What I can say:
- **IV$'$ with $\{B,C\}$.** Slots 01 and 10 each have exactly 3 terms (tight).
  - Each slot therefore carries a minimal $W_5$ decomposition containing the traces of $t_1,t_2$, which have a common dimension $k$ at all four slots.
  - Slot 11 carries only $t_1,t_2$, so $t_1\vert_{11}=-t_2\vert_{11}$. The ratio $\psi=t_2/t_1$ is then $-1$ on slot 11 and const$\cdot$char on the other slot traces (fact (ii), applied inside the flats $\{x_7=1\}$, $\{x_6=1\}$, $\{x_6=x_7\}$ restricted to the supports).
  - In a minimal $W_5$ decomposition, two terms with the same trace dimension $k$ and ratio const$\cdot$char would have to be:
    - $k=4$: the sieve pair, ratio $(-1)^{e_2}$, not const$\cdot$char ✗;
    - $k=2$: two plane terms of $\mathcal F_1$, $\mathcal F_2$ or the two-plane family;
    - $k=1$: two lines of $W_4$+L;
    - $k=3$: $W_4$+F.
  - For $k\le3$ both $t_1,t_2$ have supports of dimension $k+2\le5$, and slot 00 must be covered by $t_1,t_2,B,C$ with 10 edges. Each of $t_1,t_2$ carries at most 6 edges at slot 00 (a hyperplane of $V_5$ holds $\le6$). **Not finished:** I checked only that the counts do not immediately contradict.
- **V and VI.** Every term meets both $\{x_6=0\}$ and $\{x_7=0\}$ automatically, so Lemma 11.2 adds nothing. The common-support VI cases $r=0$ (Cor 1.2) and $r=3$ (route 12) stay excluded, $r=1$ is Sketch, and **$r=2$ is open**. The natural sub-case is pieces $=$ slots, $\lambda=(x_6,x_7)$. There, route 12 Lemma 4.1 allows the slot-01/10 pieces to be a single pattern class (for example, $S=\{Q=0,Q'=0\}$ is an intersection of two quadrics on $O_5$, which I checked with $Q'=(y_3+y_4+y_5)y_1$ in the relabelled frame). So Lemma 4.1 alone does not kill it.

**A reformulation (Proved).** Apply CNOT $6\to7$ and then $H_6$ (Cliffords), with a global rescaling by $\sqrt2$:
$$G\ \cong\ D^5_2\otimes\lvert{+}\rangle_6\lvert0\rangle_7\ +\ \sqrt2\,W_5\otimes\lvert0\rangle_6\lvert1\rangle_7.$$
Hand check: $\lvert01\rangle+\lvert10\rangle\mapsto\lvert01\rangle+\lvert11\rangle=\sqrt2\lvert{+}\rangle\lvert1\rangle$, and then $H_6$ sends $\lvert{+}\rangle\mapsto\lvert0\rangle$ and $\lvert0\rangle\mapsto\lvert{+}\rangle$. So $G$ is "$\varphi_0$ with qubit 6 in $\lvert{+}\rangle$ on the $D^5_2$ slice and in $\lvert0\rangle$ on the $W_5$ slice".
- Lifting Entry 10's decomposition with qubit 6 in $\lvert{+}\rangle$ throughout leaves, on the $W_5$ slice, a function on $(y,x_6)$ whose $x_6=1$ half is a signed $\Xi_4$ and whose $x_6=0$ half is $\sqrt2\mathbf 1_S-c'\mathbf 1_{S\cup\omega}$.
- A rank-2 fix would need two full terms with constant modulus on $S\cup\omega$. The character product over the even relation forces an odd number of sign flips on $S$, which is incompatible with a constant value $\sqrt2-c'$ on $S$. ✗ (Proved for real twists; the imaginary twists give modulus $1/\sqrt2$ everywhere and fail.)

## Summary 4

- **Constructive side: no (Proved, Lemma 11.1).** Any 4-term decomposition of $K_7\setminus67$ with exactly two terms at slot 00, i.e. every "$D^5_2$ pair + junk calculus" gluing, is impossible.
  - The pair's slot-11 leftover is nonzero because $(-1)^{e_2}$ is not const$\cdot$char. It is a non-flat quadric level set or an $i^{e_2}$ phase, so it needs two full-trace terms at slot 11.
  - Those terms can only be of types $L_{01}$ and $L_{10}$, and then the $W_5$ slots would need modulus $\tfrac12$ everywhere.
  - **So slot 11 costs 3 on this route, and the cost is exactly 5.**
- **Proved, vertex lemma 11.2:** via route 1's hand-proved uniqueness of the $D^6_2$ decomposition, every term meets $\{x_6=0\}$ and $\{x_7=0\}$. Five slot types are excluded, and at least 3 terms sit at slot 00.
- **Remaining open configurations:**
  - IV$'$ (two slot-full terms plus $\{B,C\}$, $\{A,B\}$, $\{A,C\}$, $\{A,L_{00}\}$ or $\{A,P_{00}\}$): partially analysed, $k\le3$ not finished;
  - V $\{F,F,F,A\}$;
  - VI: common support with $r=2$ (pieces $=$ slots is the live sub-case) and non-common-support.
- **Proved reformulation:** $G\cong D^5_2\otimes\lvert{+}\rangle\lvert0\rangle+\sqrt2W_5\otimes\lvert0\rangle\lvert1\rangle$. The naive lift of the $\varphi_0$ decomposition fails by a character-parity count.
- **Status:** $\chi(K_7\setminus e)\in\{4,5\}$ and $\chi(D^7_2)\in\{5,6\}$ are unchanged. My lean is still 5 and 6 respectively. The most promising closing step is to treat V and VI through the 20 tight $K_{3,4}$ restrictions: each forces all four terms to restrict to a minimal $W_3\otimes W_4$ decomposition, and route 3 shows those are maximally entangled across the cut.
