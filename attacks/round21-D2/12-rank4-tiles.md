# Rank-4 graph tiles and the question $\chi(K_7)=4$?

Pure reasoning, no computation. Labels: **Proved** / **Sketch** / **Conjecture** / **False**. Notation follows route 5 (`05-rank3-tiles.md`): $\mathbf 1_E=\sum_{l\le r}c_l\omega_l\mathbf 1_{A_l}$ with $\omega_l$ taking values in $U=\{\pm1,\pm i\}$. $f(r)$ is the largest number of edges of a graph with $\chi\le r$. Known: $f(1),f(2),f(3)=4,10,16$ (route 5, refereed in `11`) and $f(5)\ge30$ (route 4).

## Plan

1. Constructions: $f(4)\ge20$, and why every natural merge stops at $20$.
2. A structural necessary condition for any rank-4 tile with $\ge21$ edges: no sub-sum of terms is a 0/1 function below $\mathbf 1_E$.
3. "Sieve + rank-2 remainder": prove $\le20$. This also excludes the most natural shape of a 4-term $K_7$.
4. Common support at rank 4. Route 5's Theorem 3.3 fails, because up to three zero sign patterns can occur per piece. Classify the patterns and give a big-piece lemma. Then a **degree/parity obstruction**: a common-support 4-term decomposition with pieces of dimension $\ge5$ has an even number of edges, which excludes $K_7$ with $r\le1$.
5. What remains for $K_7$, and the summary.

## 1. Constructions: $f(4)\ge20$

**Proposition 1.1 (Proved).** $f(4)\ge20$. Each of the following has $20$ edges and rank $\le4$:
- $K_5\sqcup K_5$, or two $K_5$'s sharing a vertex (two sieves);
- ($K_6$ + pendant edge) $\sqcup C_4$ (a 3-term tile plus a flat);
- $K_5\sqcup K_{2,4}$ ($K_{2,4}$ is a balanced rank-2 quadric, route 5 Remark 2.2);
- $K_5\sqcup 2C_4$.

The per-term efficiency is $5$, below the $16/3$ of rank 3 and the $6$ of route 4's rank-5 tile. So a tile with $\ge22$ edges would be needed at rank 4 just to match $16/3$, and $\ge24$ to reach route 4's density $6$.

**Lemma 1.2 (partition obstruction; Proved).** If $\chi(\mathbf 1_E)\le4$ and $\lvert E\rvert\ge21$, then in every 4-term decomposition no nonempty proper sub-sum of the terms equals $\mathbf 1_{E'}$ for any $E'\subseteq E$.
*Proof.* Otherwise $\mathbf 1_{E\setminus E'}$ is the complementary sub-sum, and $\lvert E\rvert\le f(a)+f(4-a)\le\max(f(1)+f(3),f(2)+f(2))=20$. $\square$

So a 21-edge rank-4 tile (for instance $K_7$) must be "genuinely interacting": its partial sums are never 0/1 below $\mathbf 1_E$. The rank-5 30-edge tile *is* partitionable ($2+2+1$ with the junk line). This is exactly why its pattern stops working at rank 4, as the next section makes precise.

**Why the obvious merges stop at 20 (Proved, hand check).** Start from the $K_6$ sieve $\mathbf 1_{K_6(S)}+\delta_{1_S}$ (two terms).
- Adding one term on a flat $S'\ni1_S$ whose other points are new edges: a 2-flat would need three edges summing to $1_S$, hence a perfect matching of $S$, already used. So $S'$ is a line and we get the 16-tile.
- A fourth term $t_4$ on a flat $A_4$ can meet $\mathrm{Even}(S)\cup\{e\}$ only in edges, where it must equal $-1$ and so deletes them. It cannot meet the non-edges: there it would create a nonzero value, and at $1_S$ it would need $t_4=0$.
  - So $B=A_4\cap(\mathrm{Even}(S)\cup\{e\})$ is a flat of edges, and $A_4\setminus B$ consists of new edges.
  - $A_4\setminus B$ contains a flat of size $\lvert A_4\rvert/2$, so $\lvert A_4\rvert\le8$.
  - The net gain $\lvert A_4\rvert-2\lvert B\rvert$ is at most $4$ (at $B=\emptyset$). The pattern $(8,B=2)$ would need a 6-edge 3-flat whose two non-edges are edges, which is impossible, and $(8,1)$ would need 7 edges in a 3-flat.
  - Total $\le16+4=20$.

Section 3 turns this into a theorem covering *all* rank-2 remainders.

## 3. $K_6$ sieve plus an arbitrary rank-2 remainder

**Theorem 3.1 (Proved).** Let $S$ be a 6-set and $\sigma=\tfrac12(\mathbf 1_A-(-1)^{e_2}\mathbf 1_A)=\mathbf 1_{K_6(S)}+\delta_{1_S}$ ($A=\mathrm{Even}(S)$). If $\mathbf 1_E=\sigma+h$ with $\chi(h)\le2$, then $\lvert E\rvert\le20$. In particular **no 4-term decomposition of $K_7$ (or of $D^n_2$, $n\ge7$) contains the exact $K_6$ sieve pair as two of its terms.**

*Proof.* $h=\mathbf 1_E-\sigma$ takes the values:
- $-1$ at $j:=1_S$;
- $-1$ on a set $D\subseteq K_6(S)$ of deleted edges, and $0$ on the rest of $K_6(S)$;
- $0$ on the other non-edges of $A$;
- $+1$ on the new edges $N=E\setminus K_6(S)$;
- $0$ elsewhere.

So $h$ is unimodular with support $\Sigma=N\sqcup D\sqcup\{j\}$, and $\lvert E\rvert=15-\lvert D\rvert+\lvert N\rvert$. We show $\lvert N\rvert-\lvert D\rvert\le5$ in each case of the rank-2 structure (`09` Lemma 4.1, whose proof holds verbatim for unimodular functions: flat / common-support quadric / symmetric difference).

Two facts about $j$.
- (F1) Three edges summing to $1_S$ are a perfect matching of $S$. They cover the six vertices of $S$ an odd number of times with only six endpoints. So a 2-flat $\{j\}\cup M$ with $M$ edges has $M\subseteq D$.
- (F2) Let a 3-flat through $j$ have its other seven points in $\Sigma$. Each of its seven 2-flats through $j$ is then a perfect matching, so any two of the seven edges would be disjoint: impossible in six vertices. Similarly, suppose all seven points are edges except one or two points $b$. The 2-flats through $j$ avoiding the $b$'s cover all remaining points and are matchings, so all remaining edges lie in $D$. With exactly one exception point it is impossible outright: the 6 edges would have at most 3 intersecting pairs, but $6$ edges on $6$ vertices have $\sum_v\binom{\deg v}2\ge6$.

*Case flat.* $\Sigma$ is a line $\{j,x\}$ (gain $\le1$), or a 2-flat (then $N=\emptyset$ by F1), or larger (excluded by F2).

*Case common-support quadric.* $\Sigma$ is a level set $L$ of a quadratic on a flat $F$, with $\lvert L\rvert\le M(\dim F)+1$. A gain $\ge6$ needs $\lvert L\rvert\ge7$. The possible sizes with $\lvert L\rvert\ge7$ are:
- $\dim F=3$: $8$ (a flat; F2).
- $\dim F=4$: $8$ (balanced) or $10$.
  - $10$: nine edges in a 4-flat plus the weight-6 point $j$. That is the $K_{3,3}$-hull with $j=1_{P\cup Q}$, so $S=P\cup Q$ and all nine edges lie in $K_6(S)$: $N=\emptyset$.
  - Balanced $8$: $L$ is a union of four lines of one direction $r$. The partner of $j$ is an edge $x$, so $r=1_S+x$. The other lines are edge pairs, so $\lvert r\rvert\le4$. Hence $x\subseteq S$ and $r=S\setminus x$, and every edge pair $\{y,r\setminus y\}$ lies inside $S$: $N=\emptyset$.
- $\dim F=5$: $8$ (a flat), $12$, or $16$.
  - $12$: the radical is 1-dimensional, $\{0,u\}$, and $L$ is six pairs. As above, $j$'s partner forces $u=S\setminus x$, and every pair lies inside $S$: $N=\emptyset$.
  - $16$: fifteen edges in a 5-flat containing $j$. That is $\mathrm{Even}(S')$ with $1_{S'}=j$, so $S'=S$: $N=\emptyset$.
- $\dim F\ge6$: nonflat level sets have $\ge24>M(6)+1$ points, and a 16-point level set in dimension 6 is a 4-flat; excluded. Dimension $\ge7$ is similar.

So in this case either $N=\emptyset$ or $\lvert L\rvert\le6$, and the gain is $\le5$.

*Case symmetric difference* $\Sigma=(A_1\setminus B)\sqcup(A_2\setminus B)$ (or the nested and disjoint variants). By F1 and F2, flats inside $\Sigma$ have $\le4$ points, so $\lvert A_i\rvert\le8$ and each piece has $1,2,3,4,6$ or $7$ points.
- A piece containing $j$:
  - $\lvert A_i\rvert=8$ gives $j$ plus five $D$-edges, or a 2-flat $j$ + matching, or is impossible (F2): gain $\le0$ from that piece.
  - $\lvert A_i\rvert\le4$ gives $\{j,x,y\}$ or $\{j,x\}$: $N\le2$.
- A piece without $j$ has $\le6$ edges, with $6$ only for a $K_4$/$K_{2,3}$-hull whose two non-edges form $B$.
- In the $(4,8)$ pattern with $\lvert B\rvert=2$: $B\subseteq A_1=\{j,x,b_1,b_2\}$ gives $b_1+b_2=1_S+x$.
  - A $K_4$ junk pair would force the $K_4$ onto $S\setminus x$, inside $K_6(S)$. Its edges would carry the constant nonzero value of the second term, so they would be $D$-edges: loss.
  - A $K_{2,3}$ junk pair has sum of weight $2$, while $1_S+x$ has weight $\ge4$: impossible.
- Hence the best is $2+3$ ($\lvert B\rvert=1$) or $1+4$ ($B=\emptyset$): gain $\le5$. $\square$

*Remark.* For the rank-5 tile of route 4, the remainder after one $K_6$ sieve has rank 3 (the second sieve plus the junk line), not 2. Theorem 3.1 says that the second sieve cannot be squeezed into two terms.

## 4. Common support at rank 4

Setting: $A_1=\dots=A_4=A$. Restrict to $A=\mathrm{aff}(E)$, $d=\dim A$. Put $\phi_j=\omega_j/\omega_1$ ($j=2,3,4$). By (S1), $\phi_j^2=\pm(-1)^{\lambda_j}$ with $\lambda_j$ affine. Let $r$ be the rank of the linear parts of $\lambda_2,\lambda_3,\lambda_4$. The pieces $P$ (common level sets) are $2^r$ flats of dimension $p=d-r$. On a piece,
$$\bar\omega_1f=v_P(s,t,w):=c+\alpha_Ps+\beta_Pt+\gamma_Pw,\qquad s=(-1)^{Q_2},\ t=(-1)^{Q_3},\ w=(-1)^{Q_4},$$
with $Q_j$ quadratic on $P$ and $\alpha_P,\beta_P,\gamma_P\ne0$. Moving from one piece to another multiplies each of $\alpha,\beta,\gamma$ by a power of $i$ determined by $\lambda_2,\lambda_3,\lambda_4$.

**Lemma 4.1 (zero patterns; Proved).** Let $Z_P\subseteq\{\pm1\}^3$ be the set of patterns with $v_P=0$. Then $\lvert Z_P\rvert\le3$.
- Two zero patterns never differ in exactly one coordinate.
- If $\lvert Z_P\rvert=3$, then $Z_P$ consists of three vertices of one parity class. Up to renaming signs it is $\{(-1,-1,1),(-1,1,-1),(1,-1,-1)\}$, and this occurs (e.g. $c=\alpha=\beta=\gamma$: the mod-4 sieve mechanism).

*Proof.* Two zeros differing only in $s$ give $2\alpha_P=0$. So $Z_P$ is a code of minimum distance $\ge2$ in $\{\pm1\}^3$, of size $\le4$, and a size-4 code is a parity class. For the parity class $\{stw=1\}$, summing the four equations gives $4c=0$; then $v(1,1,1)=v(1,-1,-1)=0$ gives $2\alpha=0$. $\square$

Route 5's Theorem 3.3 used $\lvert Z_P\rvert=1$. The new feature at rank 4 is $\lvert Z_P\rvert\in\{2,3\}$.

**Lemma 4.2 (big pieces; Proved).** If $p\ge5$ then either $E\cap P=\emptyset$, or $\lvert Z_P\rvert=3$ and, after renaming, $Q_4=Q_2+Q_3$ on $P$ and
$$E\cap P=\{x\in P:\ Q_2(x)=Q_3(x)=0\}.$$

*Proof.* Any quadric level set on $P$ that lies inside $E\cap P\subseteq\Lambda_2$ is empty. It is a common-support rank-2 tile, and on a flat of dimension $\ge5$ a nonempty one has 8 points (a 3-flat, impossible inside $\Lambda_2$) or $\ge12>10=f(2)$ points. Since $p\ge3$, $Z_P\ne\emptyset$.
- $\lvert Z\rvert=1$: $E\cap P\supseteq\{s\ne s_0\}$, and likewise for $t,w$. All three are empty, so every point has the zero pattern and $E\cap P=\emptyset$.
- $\lvert Z\rvert=2$, patterns at distance 2 agreeing in $s$: $E\cap P\supseteq\{s\ne s_0\}$, so this is empty. Then $E\cap P=\{tw\ne t_0w_0\}$ (a level set of $Q_3+Q_4$), also empty.
- Distance 3, $Z=\{z,-z\}$: $E\cap P=\{st\ne s_0t_0\}\cup\{sw\ne s_0w_0\}$, both empty.
- $\lvert Z\rvert=3$ as in Lemma 4.1: $E\cap P=\{stw=-1\}\cup\{s=t=w=1\}$. The first set is a level set of $Q_2+Q_3+Q_4$, hence empty, so $stw\equiv1$ on $P$. $\square$

Note that the $Q_j$ are restrictions of **global** quadratics. $\phi_j=\kappa_ji^{\ell_j}(-1)^{q_j}$ on all of $A$, and $\ell_j$ is constant on each piece, so $Q_j=q_j\vert_P$ up to an additive constant.

**Theorem 4.3 (degree/parity obstruction; Proved).** In a common-support 4-term decomposition with $d-r\ge5$ (all pieces of dimension $\ge5$), $\lvert E\rvert$ is **even**.

*Proof.* Use coordinates on $A\cong\mathbb F_2^d$. By Lemma 4.2, $\mathbf 1_E=\sum_P\mathbf 1_P\,(1+q_2+a_P)(1+q_3+b_P)$, summed over the pieces with $E\cap P\ne\emptyset$. Here $\mathbf 1_P$ is a product of $r$ affine functions, so $\deg\mathbf 1_E\le r+4\le d-1$. The coefficient of $x_1\cdots x_d$ in the algebraic normal form of $\mathbf 1_E$ is $\sum_x\mathbf 1_E(x)=\lvert E\rvert\bmod2$. So $\lvert E\rvert$ is even. $\square$

**Corollary 4.4 (Proved).** A common-support 4-term decomposition of a graph with $\dim\mathrm{aff}(E)=d$ and an odd number of edges has $r\ge d-4$. For $K_7$ ($d=6$, $21$ edges) this means $r\ge2$. For $K_6$ ($d=5$, $15$ edges) it means $r\ge1$.

**Theorem 4.5 ($r=3$ is impossible when $d\ge6$; Proved).** No common-support 4-term decomposition of a 0/1 function supported in $\Lambda_2$ has $r=3$ and $d\ge6$.

*Proof.* With $r=3$ the vector $(\lambda_2,\lambda_3,\lambda_4)$ takes all values $\varepsilon\in\mathbb F_2^3$. On the piece $P_\varepsilon$ the coefficients are $(i^{\varepsilon_2}\alpha,i^{\varepsilon_3}\beta,i^{\varepsilon_4}\gamma)$, with signs absorbed into $s,t,w$. Every piece has dimension $d-3\ge3$, so it is not inside $\Lambda_2$ and has a zero pattern.

Normalise $\alpha=1$, put $x=\beta$, $y=\gamma$, and flip global signs so that the zero on $P_{000}$ reads $c+1+x+y=0$. Subtracting this from the zero equations on $P_{100},P_{010},P_{001}$ gives, with $M=\{\mu_\pm=\tfrac{-1\pm i}2\}$ and $1/\mu_\pm=2\mu_\mp$:
- (100): $x\in M$, or $y\in M$, or $x+y\in M$;
- (010): $x\in 2M\cup 2My\cup 2M(1+y)$;
- (001): $y\in 2M\cup 2Mx\cup 2M(1+x)$.

Products: $\mu_+^2=-\tfrac i2$, $\mu_-^2=\tfrac i2$, $\mu_+\mu_-=\tfrac12$. The cases:
- **$x\in M$.** (010) gives $y=x\mu\in\{\pm\tfrac i2,\tfrac12\}$ or $y=x\mu-1\in\{-1\pm\tfrac i2,-\tfrac12\}$. But every element of the (001) sets has modulus $\sqrt2$ or $1$: $\lvert2Mx\rvert=1$, and $\lvert 2M(1+x)\rvert=\sqrt2\cdot\tfrac1{\sqrt2}=1$. Contradiction. $y\in M$ is symmetric.
- **$x+y\in M$ with $x,y\notin M$.**
  - (A) $x\in2M$: then $y\in\{\tfrac{1\pm i}2,\tfrac{1\pm3i}2\}$. The (001) sets are $2M$, $\{2,\pm2i\}$, and $\{\pm1\pm i\}$; none contains such a $y$.
  - (B) $x=2\bar\mu y$: then $x+y=\mp iy\in M$, so $y\in-M$ and $x\in\{-1,\pm i\}$. The (001) sets have moduli $\sqrt2$, $\sqrt2$, and $\{0,2\}$, while $\lvert y\rvert=\tfrac1{\sqrt2}$.
  - The symmetric cases (A$'$), (B$'$) for $y$ fail in the same way.
  - (C)+(C$'$): $x=p(1+y)$, $y=q(1+x)$ with $p,q\in\{-1\pm i\}$, so $x=\tfrac{p(1+q)}{1-pq}$.
    - $p=q$: $x=y=\tfrac{-3\pm i}5$ and $x+y=\tfrac{-6\pm2i}5\notin M$.
    - $p\ne q$: $\{x,y\}=\{-1-i,-1+i\}$ and $x+y=-2\notin M$.

No case survives. $\square$

So for **$K_7$ with a common support, only $r=2$ remains**.

**The case $r=2$ (Sketch/Conjecture).** Here the zero system *is* solvable, so a finer argument is needed. Take the image $\{0,e_1,e_2,e_1+e_2\}$ ($\gamma$ constant across pieces). One solution is
$$\alpha=1,\quad\beta=\mu_+=\tfrac{-1+i}2,\quad\gamma=-\tfrac i2,\quad c=-\tfrac12 .$$
In bit notation ($q=0\leftrightarrow+1$) I enumerated by hand the eight patterns on each of the four pieces and kept those with $\lvert v\rvert\in\{0,1\}$ (the others must have empty cells). Writing $v$ for the value on edge patterns:

| piece | zero pattern | edge patterns ($v$) | $E\cap P$ |
|---|---|---|---|
| $P_{00}$ | $000$ | $001\,(i)$, $011\,(1)$, $111\,(-1)$ | $\{q_4=1\}$ |
| $P_{10}$ | $010$ | $011\,(i)$, $111\,(-i)$, $101\,(-1)$ | $\{q_4=1\}$ |
| $P_{01}$ | $001$ | $000\,(-i)$, $010\,(1)$, $110\,(-1)$ | $\{q_4=0\}$ |
| $P_{11}$ | $111$ | $000\,(-1)$, $010\,(i)$, $110\,(-i)$ | $\{q_4=0\}$ |

On every piece the allowed patterns form a monotone chain, and $E\cap P$ is a single quadric level set. By Lemma 4.3 of route 5, such a set has even size on a 4-flat, so $\lvert E\rvert$ is even and $K_7$ is again excluded.

**Conjecture 4.6.** In every common-support 4-term decomposition with $r=2$ and $d\ge6$, each $E\cap P$ has even size. Hence no graph with an odd number of edges and $d=6$ (in particular $K_7$) has a common-support 4-term decomposition.

The proof would be a finite enumeration by hand:
- the three types of image plane ($\langle e_1,e_2\rangle$, $\langle e_1,e_2+e_3\rangle$, the even-weight plane);
- all solutions $(x,y)$ of the zero system for each;
- the allowed-pattern sets on each piece;
- the parity of $\lvert E\cap P\rvert$ via $\lvert\mathrm{cell}(a,b,c)\rvert\equiv\tau+(1+a)\tau_{34}+(1+b)\tau_{24}+(1+c)\tau_{23}$, where $\tau=T(q_2q_3q_4)$, $\tau_{jk}=T(q_jq_k)$, and $T$ is the top ANF coefficient on the piece.

I did not finish it.

## 5. General supports at rank 4: what transfers

These statements are local to a flat and hold verbatim at rank 4 (**Proved**, same proofs as route 5, checked in `11`):
- (T1) A flat lying in exactly two supports and of dimension $\ge5$ contains no edges (route 5 Lemma 3.1(b)).
- (T2) A flat lying in exactly three supports behaves as route 5 Theorem 3.3: the affine hull of its edges has dimension $\le5$, so it holds $\le15$ edges.
- (T3) A free support ($R_l\ne\emptyset$) has $R_l\subseteq E$ and $c_l\omega_l\equiv1$ on $R_l$. Moreover $R_l$ contains a flat of codimension $\le3$ in $A_l$: choose hyperplanes through the three intersections $B_{lm}$ in general position, with the same degenerate exceptions as in route 5 Lemma 3.2. Hence $d_l\le5$.
- (T4) Partition obstruction (Lemma 1.2), and the $K_6$-sieve exclusion (Theorem 3.1).

For $K_7$ ($d=6$, $\mathrm{aff}=\mathrm{Even}(7)$), a 4-term decomposition must therefore:
- be non-partitionable;
- not contain an exact $K_6$ sieve pair;
- if common-support, have $r=2$;
- have every free support of dimension $\le5$;
- have every flat of dimension $\ge5$ in exactly two supports free of edges.

The full case analysis by support types (C/H/F generalised to four supports, with 3-way overlaps) is much larger than route 5's rank-3 analysis. I did not attempt it.

## Summary

**Status of $f(4)$:** $20\le f(4)$. The upper bound and the question $\chi(K_7)=4$? are **undecided**. I found no rank-4 tile with $\ge21$ edges, and no proof that none exists.

**Proved.**
1. $f(4)\ge20$ ($K_5\sqcup K_5$; the 16-tile $\sqcup\,C_4$; $K_5\sqcup K_{2,4}$). Per-term efficiency $5$.
2. *Partition obstruction:* a rank-4 tile with $\ge21$ edges admits no sub-sum of terms equal to $\mathbf 1_{E'}$ with $E'\subseteq E$, because $f(1)+f(3)=f(2)+f(2)=20$. Route 4's 30-edge rank-5 tile is partitionable ($2+2+1$), which is why its pattern cannot be compressed to rank 4.
3. *$K_6$ sieve plus any rank-2 remainder gives $\le20$ edges* (Theorem 3.1). So no 4-term decomposition of $K_7$ (or of $D^n_2$) contains an exact $K_6$ sieve pair. The proof classifies unimodular rank-2 functions with one $-1$ at $1_S$. The key facts: three edges summing to $1_S$ are a perfect matching of $S$, and a Fano-plane blocking argument handles 3-flats through $1_S$.
4. *Common support at rank 4* (the case where route 5's Theorem 3.3 breaks):
   - (a) at most 3 zero sign patterns per piece, with the $3$-pattern configuration unique (Lemma 4.1);
   - (b) a piece of dimension $\ge5$ carries either no edges or exactly $\{q_2=q_3=0\}$ (Lemma 4.2);
   - (c) degree/parity: if all pieces have dimension $\ge5$ then $\lvert E\rvert$ is even (Theorem 4.3);
   - (d) $r=3$ is impossible once $d\ge6$, by a hand-solved modulus system (Theorem 4.5).
   
   Consequence: **a common-support 4-term decomposition of $K_7$ must have $r=2$.**

**Conjecture.** 4.6: $r=2$ also forces $\lvert E\rvert$ even, so $K_7$ has no common-support 4-term decomposition. Evidence: in the explicit solution family I worked out, each piece carries a single quadric level set.

**What this means for the $\chi(D^7_2)\in\{4,5\}$ question.** Every *structured* way to reach $21$ edges with 4 terms is closed:
- partitions;
- sieve + remainder;
- the common-support shapes with $r\ne2$.

A 4-term $K_7$ would have to be a genuinely interacting configuration of four distinct flats, or common-support with $r=2$. This slightly favours route 1 ($\chi(D^7_2)\ge5$) over route 4's formula $\lceil n(n-1)/12\rceil$, which predicts $4$. But it is not a proof.

**Next steps.**
- (i) Finish Conjecture 4.6 by the finite enumeration described after it: three plane types, solutions of the zero system, allowed-pattern chains, and parity via $\tau,\tau_{jk}$.
- (ii) Extend the C/H/F analysis to four supports, using (T1)–(T4). The free supports have dimension $\le5$ and the two-support flats of dimension $\ge5$ are edge-free, so the case tree is finite. For $K_7$ one can also use its large symmetry group to normalise one support.
- (iii) For constructions, the only remaining source of a $\ge21$-edge rank-4 tile is an interacting 4-flat configuration. The first place to look is a common support with $r=2$ on a 6-flat whose pieces carry level sets of sizes $(10,10,\cdot,\cdot)$. Such a tile would have an even number of edges if Conjecture 4.6 holds, so $22$ is the natural target.

---

# Part 2: finishing the common-support case; the first four-support cases for $K_7$

## 6. Conjecture 4.6 is true: common support at rank 4 forces an even edge count

**Parity criterion (Proved).** Work on a 4-dimensional piece $P$ with quadratics $q_2,q_3,q_4$. For a pattern $z\in\mathbb F_2^3$ (bit $0\leftrightarrow$ sign $+1$), let $\mathrm{cell}(z)=\{x\in P:(q_2,q_3,q_4)(x)=z\}$. Let $T(g)=\sum_{x\in P}g(x)\bmod2$ be the top ANF coefficient on $P$. Expanding $\prod_j(1+q_j+z_j)$ gives
$$\lvert\mathrm{cell}(z)\rvert\equiv L(z):=\tau+(1+z_2)\tau_{34}+(1+z_3)\tau_{24}+(1+z_4)\tau_{23}\pmod2,$$
where $\tau=T(q_2q_3q_4)$ and $\tau_{jk}=T(q_jq_k)$. Terms of degree $\le3$ in $x$ have $T=0$.
- $L$ is an affine function of $z$.
- Call a pattern **forbidden** if $v_P(z)\notin\{0\}\cup U$. Its cell must be empty, so $L$ vanishes on the forbidden set $F_P$.
- $\lvert E\cap P\rvert\equiv\sum_{z\ \mathrm{allowed},\ v\ne0}L(z)$.
- Hence **if $F_P$ affinely spans $\mathbb F_2^3$, then $L\equiv0$ and $\lvert E\cap P\rvert$ is even.** This happens whenever at most 4 patterns are allowed and the allowed set is not an affine plane, i.e. its four elements do not sum to $0$.

Here "allowed" means $v\in\{0,\pm1,\pm i\}$ exactly. Indeed $f=\omega_1v$ with $\omega_1$ taking values in $U$, and $f\in\{0,1\}$.

**Theorem 6.1 (Proved; this is Conjecture 4.6).** Let $\mathbf 1_E$ ($E\subseteq\Lambda_2$) have a common-support 4-term decomposition on a flat of dimension $d\ge6$. Then $\lvert E\rvert$ is even. In particular **$K_7$ has no common-support 4-term decomposition.**

*Proof.* The cases $r\le1$ (and all $r$ when $d\ge7$) are Theorem 4.3, and $r=3$ is excluded by Theorem 4.5. Remaining: $d=6$, $r=2$, with four 4-dimensional pieces.

The image of $(\lambda_2,\lambda_3,\lambda_4)$ is a 2-dimensional subspace $W\le\mathbb F_2^3$; constants are absorbed into $\alpha,\beta,\gamma$. Up to permuting the three coordinates, there are three types:
- I: $W=\{000,100,010,110\}$;
- II: $W=\{000,100,011,111\}$;
- III: $W$ = the even-weight plane.

Normalise $\alpha=1$, write $b=\beta$, $g=\gamma$, and normalise signs so that the zero on $P_{000}$ reads $c+1+b+g=0$. Subtracting it from the zero equations of the other three pieces gives relations of the shape used in Theorem 4.5, with $M=\{\mu_\pm=\tfrac{-1\pm i}2\}$:
- **Type I:** $\mu\in\{b,g,b+g\}$, $\ b\mu'\in\{1,g,1+g\}$, $\ \mu''+b\mu'''\in\{0,g\}$.
- **Type II:** $\mu\in\{b,g,b+g\}$, $\ b\mu'+g\mu''\in\{0,1\}$, $\ \mu'''+b\mu^{(4)}+g\mu^{(5)}=0$.
- **Type III:** $\mu+b\mu'\in\{0,g\}$, $\ \mu''+g\mu'''\in\{0,b\}$, $\ b\mu^{(4)}+g\mu^{(5)}\in\{0,1\}$.

Here each $\mu$ is some element of $M$. I solved these by hand (details in 6.2), using the products $\mu_+^2=-\tfrac i2$, $\mu_-^2=\tfrac i2$, $\mu_+\mu_-=\tfrac12$ and $1/\mu_\pm=2\mu_\mp$. Up to complex conjugation and the evident $b\leftrightarrow g$ symmetries, the complete solution lists are:
- **Type I:**
  - $S_1$: $(b,g)=(\mu_+,-\tfrac i2)$;
  - $S_2$: $(\mu_+,-\tfrac12)$;
  - $S_3$: $(-1+i,\mu_-)$;
  - $S_4$: $(i,\mu_-)$;
  - $S_5$: $(-1,\mu_+)$;
  - $S_6$: $(-1-i,\tfrac{1+i}2)$;
  - $S_7$: $(-1,\tfrac{1+i}2)$.
- **Type II:**
  - $(\mu_+,\pm\mu_\pm)$, where $(\mu_+,\mu_-)$ has $c=0$ and is discarded;
  - $U_1$: $(-\tfrac12,\tfrac i2)$.
- **Type III:** $(b,g)\in\{(-1,-1),(-1,\pm i),(\pm i,-1),(i,-i),(-i,i),(-1,1)\}$ and permutations.

For each solution I evaluated $v$ on all $8$ patterns of each of the $4$ pieces, starting from the value at $(1,1,1)$ and adding the flip increments $-2\alpha_P$, $-2\beta_P$, $-2\gamma_P$, and kept the allowed patterns:
- **$S_3,\dots,S_7$, the type-II solutions $(\mu_+,\mu_+),(\mu_+,-\mu_\pm)$, and all type-III solutions:** every allowed pattern is a zero. So $E=\emptyset$. (In these solutions all coefficients lie in $\{\pm1,\pm i,\pm1\pm i,\mu_\pm\}$ with $c\in\{\pm1,\pm i,\dots\}$, and every nonzero value has modulus $\ge\sqrt2$.)
- **$S_1$, $S_2$, $U_1$ (and conjugates):** on every piece the allowed set has exactly four patterns, one zero and three edge patterns, and these do not sum to $0$:
  - $S_1$: $\{000,001,011,111\}$, $\{010,011,111,101\}$, $\{001,000,010,110\}$, $\{111,000,010,110\}$;
  - $S_2$: $\{000,001,101,111\}$, $\{010,001,011,101\}$, $\{111,000,010,110\}$, $\{001,000,010,110\}$;
  - $U_1$: $\{000,001,010,110\}$, $\{011,001,010,110\}$, $\{010,000,011,111\}$, $\{001,000,011,111\}$.

  So the forbidden set spans and $\lvert E\cap P\rvert$ is even by the parity criterion.

Hence every piece has an even number of edges, and so does $E$. $\square$

### 6.2 Solving the zero systems (details)

**Type I.** From the first relation:
- (1a) $b=\mu_1\in M$. Then $b\mu'\ne1$ (modulus $\tfrac12$), and $\mu''+b\mu'''$ is never $0$: the six sums are $-\tfrac12,\tfrac i2,\tfrac{-1\pm2i}2,-\tfrac i2$. So $g$ lies in both $\{\mu_1\mu',\,\mu_1\mu'-1\}$ and $\{\mu''+\mu_1\mu'''\}$. For $\mu_1=\mu_+$ the intersection is $g\in\{-\tfrac i2,-\tfrac12\}$, giving $S_1,S_2$.
- (1b) $g=\mu_1$. Then $b\in2M$, $b\in\{\pm i,1\}$ (as $\mu_1/\mu'$), or $b\in\{-1,\pm i\}$ (as $2\bar\mu'(1+\mu_1)$).
  - $b\in2M$: the third relation needs $\mu''+b\mu'''=\mu_1$, i.e. $b\mu'''=\mp i$, giving $S_3$.
  - $b\in\{\pm i\}$ with $\mu''+b\mu'''=0$: gives $S_4$. The case $b=1$ fails.
  - $b=-1$ with $\mu''=\mu'''$: gives $S_5$.
- (1c) $b+g=\mu_1$ with $b,g\notin M$. The three choices in the second relation give:
  - $b\in2M$: the third relation forces $b=-1-i$, $g=\tfrac{1+i}2$ ($S_6$).
  - $g=b\mu'$: $b=\mu_1/(1+\mu')\in\{\pm i,-1\}$, and $b=-1$ gives $S_7$ (the $\pm i$ cases fall back to (1b)).
  - $b(1+\mu')=1+\mu_1$: gives $b\in\{1,\pm i\}$; $b=1$ fails the third relation.

**Type II.**
- (1a) $b=\mu_+$: the second and third relations admit exactly $g\in\pm M$, all four checked. By the $b\leftrightarrow g$ symmetry, (1b) is the same.
- (1c) $g=\mu_1-b$: the second relation forces $\mu'\ne\mu''$ and $b\in\{-\tfrac12,-\tfrac12+i,\tfrac i2,-\tfrac i2\}$; the third forces $b\in\{\tfrac i2,-1+\tfrac i2,-\tfrac12,\tfrac12\}$. The intersection $b\in\{-\tfrac12,\tfrac i2\}$ gives $U_1$ and its swap.

**Type III.**
- Both first relations $=0$: $b,g\in\{-1,\pm i\}$, filtered by the third relation. The pairs $(i,i)$ and $(-i,-i)$ fail.
- Mixed cases: give additionally $(b,g)=(-1,1)$. The other candidates, e.g. $g\in\{1-2i,-2-i\}$, fail the third relation.
- Both $=g$, $=b$: $b(1-\mu'\mu^{(5)})=\mu''+\mu\mu^{(5)}$ gives candidates such as $b=-1-2i$, $\tfrac{-2+i}5$, $\tfrac{-4-3i}5$, $\pm\tfrac{1+2i}5$; all fail the third relation (explicit sums checked), except those already listed.

This is a hand enumeration. It is exhaustive by the case tree above, but each arithmetic step was done once, so it deserves an independent check.

## 7. Four-term decompositions of $K_7$ with non-identical supports: first cases

Standing assumptions (route 1, now unconditional):
- All supports $A_l\subseteq V_7=\mathrm{Even}(7)$ (6-dimensional).
- $\dim A_l\ge3$.
- No term is a $-1$ eigenvector of $X_kX_l$ or $Y_kY_l$, or an eigenvector of $X_kY_l$ (not needed below).

Write $n_6$ for the number of supports equal to $V_7$ (the only 6-flat). Case $n_6=4$ is Theorem 6.1. The tool for the remaining cases:

**Lemma 7.1 (coset sections of $K_7$; Proved).** Let $V\le V_7$ be a 4-dimensional linear subspace. Its four cosets are the sections $G_{\sigma,\beta}$ ($\beta\in\mathbb F_2^2$) of $K_7$ for a colouring $\sigma:[7]\to\mathbb F_2^2$ with class sizes $(n_1,\dots,n_4)$, $\sum n_i=7$ (Lemma 1.4 of `09`). The edge counts are $\sum\binom{n_i}2$ for the coset through $0$, and the three pairing sums $n_pn_q+n_rn_s$ for the others.
- Each coset is a 4-flat, so it holds $\le10$ edges. This leaves the class vectors $(5,1,1,0)$, $(4,2,1,0)$, $(4,1,1,1)$, $(3,3,1,0)$, $(3,2,2,0)$, $(3,2,1,1)$, $(2,2,2,1)$.
- Their coset counts are $(10;5,5,1)$, $(7;8,4,2)$, $(6;5,5,5)$, $(6;9,3,3)$, $(5;6,6,4)$, $(4;7,5,5)$, $(3;6,6,6)$.
- Call a coset **valid** if its edge set is a nonempty quadric level set of the coset. Then **every class vector has at most one valid coset**:
  - the valid ones are $K_5$ (10), $K_{2,4}$ (8, balanced), $2K_3$ (6), $C_4$ (4);
  - odd counts are never valid (Lemma 4.3 of `09`);
  - $K_4$ and $K_{2,3}$ have hull dimension 3, while a 6-point level set of a 4-flat has hull dimension 4 (route 5, 4.3(b));
  - $C_4\sqcup P_2$ contains a 2-flat, which a 6-point level set never does;
  - a star $K_{1,4}$ and a triangle plus an edge are not 2-flats.

**Theorem 7.2 (Proved).** $K_7$ has no 4-term decomposition with exactly one support equal to $V_7$.

*Proof.* Let $A_1=V_7$. Since $d_1=6>5$, $A_1$ is not free (T3), so $A_2\cup A_3\cup A_4\supseteq V_7$ with all three proper.

**Covering lemma.** Three proper flats covering $\mathbb F_2^6$ either contain two complementary hyperplanes (case B), or there is a 4-dimensional $V$ such that $V_7=K_0\sqcup K_1\sqcup K_2\sqcup K_3$ ($V$-cosets) and each $A_j$ is a union of one or two $V$-cosets (case A).
- One of them is a hyperplane $H$, since $3\cdot16<64$.
- Its complement is covered by two flats of size $\le16$ unless one of them is the complementary hyperplane. So both are $16$, disjoint and parallel: the cosets of some $V$.
- Any flat containing a $V$-coset and meeting $H'$ only there is a union of $V$-cosets.

*Case A.* Every coset $K$ lies in $A_1$ and in a nonempty set $S_K$ of the other supports, with $\sum_K\lvert S_K\rvert=\sum_{j\ge2}(\#\text{cosets in }A_j)\le2+2+2=6$. A coset with $\lvert S_K\rvert=1$ is a 4-dimensional two-term flat, so by (T1)/route 5 Lemma 3.1(b) its edge set is empty or a quadric level set. By Lemma 7.1 all coset counts are $\ge1$, so it must be valid. At most one coset is valid, so at least three cosets have $\lvert S_K\rvert\ge2$, and $\sum\lvert S_K\rvert\ge7$. Contradiction.

*Case B.* $A_2=H$, $A_3=H'=V_7\setminus H$.
- If $A_4\subseteq H$, then $H'$ is a 5-dimensional two-term flat, so it carries no edges (T1). But every hyperplane section of $K_7$ has $\ge6$ edges. So $A_4$ meets both halves, and similarly $A_4\ne H,H'$.
- $d_4=5$: $H\setminus A_4$, $H\cap A_4$, $H'\setminus A_4$, $H'\cap A_4$ are the four cosets of a 4-dimensional $V$, and the first and third are two-term. Two valid cosets are needed. Contradiction by Lemma 7.1.
- $d_4\in\{3,4\}$: $\lvert A_4\cap H\rvert\le8<16$. On $H\setminus A_4$ (covered by two-term 4-flats) route 5's Lemma 3.1(b) gives $c_2/c_1\in U$ and $\rho=\omega_2/\omega_1\in\{\pm1\}$ there. The affine character $\rho^2$ equals $1$ on more than half of $H$, so $\rho=\pm(-1)^{q}$ on all of $H$.
  - Put $T=\{\rho=1\}\subseteq H$, a quadric level set, and $u=2c_1\omega_1$ on $H$, so that terms $1+2$ equal $u\mathbf 1_T$ on $H$. Likewise $u'\mathbf 1_{T'}$ on $H'$.
  - If $T\setminus A_4=\emptyset$ then $K_7\cap H\subseteq A_4\cap H$, at most a 3-flat with $\le6$ edges. Only the star $K_{1,6}$ has $6$ edges in a hyperplane section, and its hull is 5-dimensional. Contradiction. So $u=1$ somewhere and $u$ takes values in $U$; likewise $u'$.
  - On $A_4$: $f=u\mathbf 1_T+u'\mathbf 1_{T'}+t_4$ with $\lvert t_4\rvert$ constant. If $A_4\not\subseteq T\cup T'$, then $t_4=1$ somewhere, so $t_4$ takes values in $U$ and all points of $A_4\cap(T\cup T')$ are zeros (a sum of two elements of $U$ is never $1$). If $A_4\subseteq T\cup T'$: a zero needs $\lvert t_4\rvert=1$, an edge needs $\lvert t_4\rvert=\lvert1-u\rvert\in\{\sqrt2,2\}$, so $A_4$ is all zeros or all edges. All edges would mean $A_4\subseteq\Lambda_2$, impossible for $\dim A_4\ge3$.
  - Either way $E=(T\sqcup T')\,\triangle\,A_4$, so $\mathbf 1_E\equiv\mathbf 1_H(1+q+a)+\mathbf 1_{H'}(1+q'+a')+\mathbf 1_{A_4}\pmod2$. This has degree $\le\max(3,\operatorname{codim}A_4)\le3<6$. But $\deg\mathbf 1_{K_7}=6$, because $\lvert K_7\rvert$ is odd. Contradiction. $\square$

**Remaining cases for $K_7$ at rank 4:**
- (i) $n_6=3$: three common-support terms on $V_7$ plus one proper support.
- (ii) $n_6=2$.
- (iii) $n_6=0$: all supports of dimension $3..5$.

What carries over:
- In (i) and (ii), the hyperplanes of $V_7$ missing the proper supports are 3-term or 2-term common-support regions. Route 5's Theorem 3.3 (for 3 terms) and (T1) (for 2 terms) apply there.
- In (i), each hyperplane $F$ missing $A_4$ must have rank exactly $1$ for the two ratio characters restricted to $F$. Rank $0$ gives no edges, but $K_7\cap F\ne\emptyset$; rank $2$ is excluded by route 5's modulus argument.
- In (iii), the free supports have dimension $\le5$ (T3) and every two-term flat of dimension $\ge5$ is edge-free (T1).

I did not complete these cases.

## Summary 2

**Proved (Part 2).**
1. **Theorem 6.1 (Conjecture 4.6 settled):** a common-support 4-term decomposition of a set $E\subseteq\Lambda_2$ on a flat of dimension $\ge6$ has $\lvert E\rvert$ even. So **$K_7$ (21 edges) has no common-support 4-term decomposition**.
   - The proof finishes the case $r=2$. The zero systems for the three plane types are solved completely by hand: seven type-I solutions, a few type-II solutions, and a lattice-type family for type III.
   - For each solution, the allowed sign patterns (values in $\{0\}\cup U$) are listed on all four pieces.
   - A parity criterion finishes it: $\lvert\mathrm{cell}(z)\rvert\bmod2$ is an affine function of the pattern $z$ that vanishes on forbidden patterns, so every piece has an even number of edges. In fact only three solution families carry edges at all, each with a 4-pattern allowed set.
2. **Theorem 7.2:** $K_7$ has no 4-term decomposition in which exactly one support is $V_7$.
   - The other three supports must cover $V_7$. Either they are coset-unions of a 4-dimensional subspace or two of them are complementary hyperplanes.
   - Coset case: $K_7$'s coset sections admit at most one valid two-term coset (Lemma 7.1). A counting of coverages ($\le6$ against the $\ge7$ needed) kills it.
   - Complementary-hyperplane case: either the coset argument again ($d_4=5$), or the structure $E=(T\sqcup T')\triangle A_4$ ($d_4\le4$). This forces $\deg\mathbf 1_E\le3$, while $\lvert K_7\rvert$ odd means degree $6$.

**Status of $\chi(D^7_2)=4$?** Still open. A rank-4 decomposition of $K_7$ must now have:
- $n_6\in\{0,2,3\}$ supports equal to $V_7$;
- all supports of dimension $\ge3$ inside $V_7$;
- no sub-sum equal to a sub-indicator (partition obstruction);
- no exact $K_6$ sieve pair;
- terms avoiding the route-1 eigenvector classes.

**Next steps.**
- (i) $n_6=3$: combine route 5's Theorem 3.3 on the 5-dimensional three-term hyperplanes missing $A_4$ (each must have rank exactly 1) with a parity/degree count like Theorem 7.2's.
- (ii) $n_6=2$: the two-term region $V_7\setminus(A_3\cup A_4)$ carries level sets. The coset-section Lemma 7.1 and the degree trick should again be decisive when $A_3,A_4$ are hyperplanes or cosets.
- (iii) $n_6=0$: the genuinely new case, with at most $4$ flats of dimension $3..5$. Here route 1's Lemma A$^+$ exclusions and the (S1)–(S3) incidence constraints are the natural filters.

The odd parity of $\lvert K_7\rvert$ (degree $6$) was the decisive invariant in every case closed so far. That suggests trying to prove directly that "rank 4 plus hull dimension 6 implies $\deg\mathbf 1_E\le5$". This is false for general $E$ ($K_5\sqcup K_3$ has 13 edges and $d=6$), so any such argument must use that $E$ is large.

---

# Part 3: closing the remaining support cases for $K_7$

I checked `01-d7-exact.md` first. Its latest material (Sections 14–15, "Summary 3") gives Proposition 5.3: every support of a rank-4 decomposition is one of five subspaces ($V_7$; $\{x_i=0\}$; $\{x_i=x_k\}$; $\{x_i=x_k=0\}$; $\{x_i=x_k=x_l\}$), or an affine hyperplane of one of them not through $0$ that spans it. Route 1 has not (yet) excluded $\mathbf 1_{V_7}$ or $(-1)^{e_2}\mathbf 1_{V_7}$ as terms, so no shortcut is available. I proceed independently.

## 8. The case $n_6=3$

**Lemma 8.1 (three terms on a common flat give one level set per piece; Proved).** Let $F$ be a flat on which exactly three terms live, all with support $\supseteq F$, and let $P$ be a piece of $F$ (common level set of the two ratio characters) with $\dim P\ge3$. Then $E\cap P$ is a single quadric level set of $P$ (possibly empty). In particular it has even size.

*Proof.* On $P$, $\bar\omega_1f=c_1+\alpha s+\beta t$.
- There is exactly one zero pattern $z_0=(s_0,t_0)$: $P\not\subseteq\Lambda_2$ gives one, and two would force $\alpha=0$, $\beta=0$ or $c_1=0$.
- Nonempty nonzero cells are edges, so their $v$ lies in $U$. The single flips have $v=u_1:=-2\alpha s_0$ and $u_2:=-2\beta t_0$, and the double flip has $v=u_1+u_2$.
- If both single-flip cells are nonempty, then $u_1,u_2\in U$, so $u_1+u_2\notin U$; and $u_1+u_2\ne0$, else $c_1=0$. Hence the double cell is empty and $E\cap P=\{q_2+q_3=\text{const}\}$.
- If a single-flip cell, say $(s_0,-t_0)$, is empty, then $E\cap P\subseteq\{s\ne s_0\}$, and equality holds because the remaining cells with $s\ne s_0$ are nonzero. So $E\cap P$ is again a level set.

Even size follows from Lemma 4.3 of `09`. $\square$

(This sharpens route 5's "$E\cap P=L_2\cup L_3$": the union is always a single level set.)

**Lemma 8.2 (no hyperplane section of $K_7$ is a three-term common-support region; Proved).** Let $F$ be an affine hyperplane of $V_7$. Then $K_7\cap F$ is not the edge set of a 3-term common-support function on $F$.

*Proof.* By route 5's Theorem 3.3 modulus argument (pieces of dimension $3$ contain zeros), $r_F\le1$.
- $r_F=0$: $E\cap F$ is a single level set on a 5-flat inside $\Lambda_2$. It is either a 3-flat or has $\ge12>f(2)$ points, so it is empty. But every hyperplane section of $K_7$ has $\ge6$ edges.
- $r_F=1$: $E\cap F=L_0\sqcup L_1$, where $L_j$ is a level set of the 4-flat half $F_j$. The size of each is in $\{0,4,6,8,10\}$, with $4$ only for a 2-flat and $6$ only with hull dimension $4$ and no 2-flat (route 5, 4.3). The six hyperplane sections are:
  - $\{\lvert x_T\rvert\text{ even}\}$: $K_6$ (15), $K_5\sqcup K_2$ (11), $K_4\sqcup K_3$ (9). All odd, not a sum of two even numbers.
  - $\{x_i=1\}$: the star $K_{1,6}$. A star contains no 2-flat, and 6 star edges have hull dimension $5$. So both $L_j=\emptyset$.
  - $\{x_i+x_k=1\}$: $K_{2,5}$. Its hyperplane splits are $2\vert8$, $4\vert6$ (a $C_4$ and a $K_{2,3}$, whose hull dimension is $3$), or $5\vert5$. None is a pair of valid level sets.
  - $\{\lvert x_T\rvert\text{ odd}\}$, $\lvert T\rvert=3$: $K_{3,4}$. Its splits are $0\vert12$, $3\vert9$, $4\vert8$, $5\vert7$, $6\vert6$ (route 5, 4.3(f)).
    - $12>10$ is too many for one half, and $3,9,5,7$ are odd.
    - The 4-part of $4\vert8$ is a star $K_{1,4}$, not a 2-flat.
    - In $6\vert6$, each part is either $K_{3,2}$ (hull dimension $3$) or contains the 4-cycle $P'\times Q_i$.

  So no section works. $\square$

For the $K_{2,5}$ splits: functionals $x_R$ with $R\subseteq J$ give $2\lvert R\rvert\,\vert\,2(5-\lvert R\rvert)$, and functionals involving one of the two hubs give $5\vert5$.

**Theorem 8.3 (Proved).** $K_7$ has no 4-term decomposition with exactly three supports equal to $V_7$.

*Proof.* Let $A_1=A_2=A_3=V_7$. $A_4$ is proper, so it lies in some affine hyperplane, whose complement $F$ misses $A_4$. On $F$ only the three $V_7$-terms live, so $K_7\cap F$ is the edge set of a 3-term common-support function on $F$. This contradicts Lemma 8.2. $\square$

(This case needs neither route 1's type list nor any parity input, and it is short.)

## 9. The case $n_6=2$

Setting: $A_1=A_2=V_7$; $A_3,A_4$ proper of the Proposition 5.3 types. Let $\rho:=c_2\omega_2/(c_1\omega_1)$ on $V_7$; $\rho^2$ is a global affine character. Put $\alpha:=x_a+x_b$, $\gamma:=x_c+x_d$ when needed.

**Lemma 9.1 (a hyperplane missing one extra support; Proved).** Let $F$ be an affine hyperplane of $V_7$ missing $A_4$. Then:
- (a) $B:=A_3\cap F$ is nonempty and $\ne F$. Otherwise $F$ is a two-term 5-flat, which carries no edges (T1), while $\lvert K_7\cap F\rvert\ge6$; or $F$ is a three-term region, excluded by Lemma 8.2.
- (b) $\lvert B\rvert\ge4$: either $A_3\subseteq F$ (so $\lvert B\rvert\ge8$), or $B$ is a hyperplane of $A_3$, of dimension $\ge2$ since $d_3\ge3$.
- (c) If $\lvert B\rvert\le8$: $F\setminus B$ is covered by two-term 4-flats, so $c_2/c_1\in U$ and $\rho\in\{\pm1\}$ on $F\setminus B$ (route 5, 3.1(b)). Then $\rho^2\equiv1$ on $F$ (majority), and $T:=\{\rho=1\}\cap F$ is a quadric level set of $F$. With $u=2c_1\omega_1$, the argument of Theorem 7.2 gives:
  - $E\cap F=T\triangle B$, or $E\cap F=T$ (when $B$ is a 2-flat of edges inside $T$);
  - the degenerate case $T\subseteq B$ would put $K_7\cap F$ inside a 3-flat, which is impossible.
- (d) If $\lvert B\rvert=16$ ($B$ a hyperplane of $F$): $F\setminus B$ is a two-term 4-flat (level set or empty), and $B$ is a three-term 4-flat. By Lemma 8.1 its pieces carry single level sets, and $r_B=2$ is excluded by route 5's modulus argument. That argument needs three pieces with zeros, and two distinct parallel 4-cycles never exist: a $C_4$ is determined by its direction set $\{ab,cd,abcd\}$. So $\lvert E\cap F\rvert$ is even.

**Step 1: no extra support lies in some $\{x_i=0\}$, or is of type 5c.**
- If $A_4\subseteq\{x_i=0\}$, take $F=\{x_i=1\}$, where $E\cap F$ is the star $K_{1,6}$, an affine basis of $F$.
  - $\lvert B\rvert\le8$: $T$ alone has size $\ne6$. For $T\triangle B$, compare degrees on $F$: the indicator of an affine basis of $\mathbb F_2^5$ has degree $4$, while $\deg(\mathbf 1_T+\mathbf 1_B)$ is $\le2$ or equals $\operatorname{codim}_FB$. So $B$ would be a line, contradicting (b).
  - $\lvert B\rvert=16$: the star meets the two-term half in a level set inside a star, i.e. $\emptyset$. So the star lies in the 4-flat $B$, but its hull is 5-dimensional.
- If $A_4=\{\lvert x_T\rvert\text{ odd}\}$ (type 5c), take $F=\{\lvert x_T\rvert\text{ even}\}$, with $\lvert K_7\cap F\rvert\in\{15,11,9\}$ odd. Case (c) gives parity $\equiv\lvert B\rvert$ or $0$, odd only if $\lvert B\rvert=1$, contradicting (b). Case (d) gives even.
- The same holds for $A_3$.
- The remaining types (5b, 4b, 4b′, 3b) all lie in some $X_{ij}:=\{x_i=x_j\}$.

**Step 2: $A_3\subseteq X_{ab}$ and $A_4\subseteq X_{cd}$ force $\{a,b\}\cap\{c,d\}=\emptyset$.** The flat $\{\alpha=1,\gamma=1\}$ misses both extra supports.
- If $\{a,b\}=\{c,d\}$, it is the 5-flat $K_{2,5}$ and two-term: excluded by (T1).
- If $\{a,b\}=\{a,d\}$ (one vertex shared), it is a two-term 4-flat carrying $5$ edges (the $4$ edges $a\cdot j$ with $j\notin\{b,d\}$, and $bd$). This is odd, so it is not a level set.

**Step 3: $A_4\in\{X_{cd},\ X_{cd}\cap\{\alpha=1\}\}$, and symmetrically $A_3\in\{X_{ab},\ X_{ab}\cap\{\gamma=1\}\}$.** Take $F=\{\alpha=1\}$ (it misses $A_3$), where $E\cap F=K_{2,5}$ with hubs $a,b$, and $B=A_4\cap F\subseteq F\cap X_{cd}$.
- Case (c) is impossible:
  - $E\cap F=T$ would need $\lvert T\rvert=10$, not a level-set size in dimension 5.
  - $T\triangle B$ with $\lvert B\rvert=4$ needs $\lvert T\rvert=8$ ($T$ a 3-flat with $7$ edges) or $\lvert T\rvert=12$ with $\lvert T\cap B\rvert=3$. A 12-point level set in dimension 5 is a union of $6$ cosets of a line $\{0,u\}$. Its 9 edges force $u=ab$, and then the partner of the last edge is the deleted edge.
  - $\lvert B\rvert=8$ needs $\lvert T\cap B\rvert$ odd, but $T\cap B$ is a level set on a 3-flat, hence even.
- So $\lvert B\rvert=16$, i.e. $B=F\cap X_{cd}$ and $A_4\supseteq\{\alpha=1,\ x_c=x_d\}$. By the type list, $A_4=X_{cd}$ or $A_4=X_{cd}\cap\{\alpha=1\}$ (type 4b′).

**Step 4: the four cosets.** Let $Q_{\alpha\gamma}$ be the cosets of $\{\alpha=\gamma=0\}$, and label $a,b,c,d=1,2,3,4$, $J'=\{5,6,7\}$.

| coset | $E\cap Q$ | terms on it |
|---|---|---|
| $Q_{11}$ | $C_4=\{13,14,23,24\}$ | 1, 2 |
| $Q_{01}$ | $K_{2,3}(\{3,4\};J')$ | 1, 2, 3 |
| $Q_{10}$ | $K_{2,3}(\{1,2\};J')$ | 1, 2, 4 |
| $Q_{00}$ | $\{12,34,56,57,67\}$ (5 edges) | 1, 2, $+3$ iff $A_3=X_{ab}$, $+4$ iff $A_4=X_{cd}$ |

If $Q_{00}$ carries only two or three terms, its edge count is even (T1, or Lemma 8.1 plus the modulus exclusion of $r=2$; the 5 edges contain no 4-cycle, so every piece has a zero). But $5$ is odd. Hence $A_3=X_{12}$ and $A_4=X_{34}$.

**Step 5: the configuration $A_3=X_{12}$, $A_4=X_{34}$ is impossible.** On $Q_{11}$ (two-term, 12 non-edges) we get $c_2/c_1\in U$, $\rho\in\{\pm1\}$, $\{\rho=1\}\cap Q_{11}=C_4$, and $u:=2c_1\omega_1=1$ on $C_4$. So $u$ takes values in $U$ on $V_7$.

Consider $F=\{\gamma=1\}=Q_{01}\sqcup Q_{11}$.
- *(A) $\rho^2\equiv1$ on $F$.* Then $T=\{\rho=1\}\cap F$ is a level set of $F$ with $T\cap Q_{11}=C_4$. On $Q_{01}$, $f=u\mathbf 1_T+t_3$. As in Theorem 7.2, $E\cap Q_{01}=Q_{01}\setminus T$ (the alternative $Q_{01}\subseteq T$ makes $Q_{01}$ all zeros or all edges). So $\lvert T\rvert=4+(16-6)=14$, not a level-set size. Contradiction.
- *(B) $\rho^2=-1$ on $Q_{01}$.* Then $\rho=i(-1)^q$ on $Q_{01}$ with $q$ a global quadratic (the constant is fixed by $Q_{11}$). Write $u=i^{U}$ and $t_3=\tfrac{1+i}2\,i^{E_3}$, where $\lvert t_3\rvert$ is forced to be $1/\sqrt2$ by the zeros. From $t_3=\mathbf 1_K-\tfrac u2(1+i(-1)^q)$ on $Q_{01}$ ($K=K_{2,3}$), with $D:=U-q\bmod4$:
  - the zeros give $E_3=D+2$;
  - the edges force $D\in\{0,3\}$ and $E_3=3-D$.

  So $E_3\equiv D+\mathbf 1_K\equiv U+q+\mathbf 1_K\pmod2$. For stabilizer phases, $E_3\bmod2$ and $U\bmod2$ are affine, so $\mathbf 1_K$ would be quadratic on $Q_{01}$. But in coordinates $(y_1,x_3,z_5,z_6)$ of $Q_{01}$ ($x_1=x_2=y_1$, $x_4=1+x_3$, $z_7=1+z_5+z_6$), $\mathbf 1_K=(1+y_1)(1+z_5z_6)$, which is cubic. Contradiction.

Since $\rho^2$ is an affine character equal to $1$ on the half $Q_{11}$ of $F$, (A) and (B) are the only cases.

**Theorem 9.2 (Proved).** $K_7$ has no 4-term decomposition with exactly two supports equal to $V_7$. $\square$ (Steps 1–5.)

## 10. The case $n_6=0$ (not closed)

All four supports are proper, of dimension $3$–$5$, from route 1's list of ten shapes. None of the previous tools applies directly, because there is no common-support term pair on $V_7$ to anchor a ratio $\rho$. What is available (all Proved):
- For every vertex $i$, at least three supports meet $\{x_i=1\}$ (the star, of rank 3) and at least three meet $\{x_i=0\}$ (a $K_6$, of rank 3). Equivalently, route 1's (S1): at most one support lies inside $\{x_i=0\}$ and at most one inside $\{x_i=1\}$.
- A flat $G$ met by $k$ supports has $\lvert K_7\cap G\rvert\le f(k)$, with $f(1),f(2),f(3)=4,10,16$. In particular a hyperplane section with $11$, $12$ or $15$ edges meets at least three supports.
- Two-term regions of dimension $\ge4$ carry quadric level sets; three-term common-support flats obey Lemma 8.1; free regions $R_l\subseteq E$ contain flats of codimension $\le3$ in $A_l$.
- $\sum_l\lvert K_7\cap A_l\rvert\ge21$. The per-shape maxima are $15$ ($\{x_i=0\}$), $12$ (cut $K_{3,4}$), $11$ ($\{x_i=x_k\}$), $10$ ($K_5$ or $K_{2,5}$), $9$ ($K_{3,3}$), $8$ ($K_{2,4}$), $6$, $5$, $4$, $3$.

A plan for closing it: split by how many supports have dimension $5$. Then use Lemma 9.1's "hyperplane missing one support" analysis with the dimension-5 support playing the role of $V_7$. On a hyperplane $A_l$ of dimension 5, the other supports cut out a configuration of the same kind as in §§7–9, one dimension down, and the same level-set, parity and degree arguments apply to the $K_7$-sections inside it. I did not carry this out.

## Summary 3

**Proved (Part 3).**
1. **Lemma 8.1:** on a flat where exactly three terms live, all with support containing the flat, every piece of dimension $\ge3$ carries a *single* quadric level set, so an even number of edges. This sharpens route 5's "union of two level sets". The double-flip pattern is forced empty, because a sum of two elements of $U$ is never in $\{0\}\cup U$ unless it vanishes.
2. **Lemma 8.2:** no affine-hyperplane section of $K_7$ is the edge set of a 3-term common-support function. The odd sections ($15,11,9$) fail by parity. The star, $K_{2,5}$ and $K_{3,4}$ fail because none of their splits into two 4-flat halves consists of valid level sets.
3. **Theorem 8.3 ($n_6=3$ impossible):** the complement of any hyperplane containing $A_4$ is such a section. A three-line proof.
4. **Theorem 9.2 ($n_6=2$ impossible):**
   - Lemma 9.1 gives the structure $E\cap F=T\triangle B$ on hyperplanes $F$ missing one extra support, where $\lvert B\rvert\ge4$ because every support has dimension at least 3 (route 1).
   - Degree and parity exclude supports inside some $\{x_i=0\}$ and supports of the form $\{\lvert x_T\rvert\text{ odd}\}$.
   - A $K_{2,5}$ level-set analysis forces $A_3=X_{ab}$, $A_4=X_{cd}$ with disjoint pairs. The 5-edge coset $\{12,34,56,57,67\}$ needs all four terms.
   - The last configuration dies by a level-set count ($\lvert T\rvert=14$) or by a phase computation showing that $\mathbf 1_{K_{2,3}}$ would have to be quadratic on a 4-flat, while it is cubic.
5. Together with Theorem 6.1 ($n_6=4$) and Theorem 7.2 ($n_6=1$): **a 4-term decomposition of $K_7$ has no support equal to $V_{\rm even}(7)$.** All four supports are proper, of route 1's ten shapes.

**Open:** the case $n_6=0$ (four proper supports of dimension $3$–$5$). If it closes, then $\chi(D^7_2)\ge5$ (by hand). The plan is in §10.

**Relation to route 1.** Route 1 is trying to exclude $\mathbf 1_{V_7}$ and $(-1)^{e_2}\mathbf 1_{V_7}$ as terms. That is now implied by my results in the strong form "no term has support $V_7$": Theorems 6.1, 7.2, 8.3 and 9.2 cover $n_6=4,1,3,2$, including any phases on $V_7$. So route 1 can concentrate on the ten proper support shapes, and the two routes now meet exactly at $n_6=0$.

**Checks needed.**
- The Type I–III zero-system enumeration in §6.2.
- The $K_{2,5}$ and $K_{3,4}$ split tables in Lemma 8.2 and Step 3.
- The exponent computation in Step 5(B).

Each is short, but each was done once, by hand.

---

# Part 4: $n_6=0$ with at least one 5-dimensional support (my share)

Split agreed with route 1: I take the sub-cases in which some support has dimension $5$. By route 1's Prop 5.3, such a support is a hyperplane of $V_7$ of type $\{x_i=0\}$, $X_{ik}=\{x_i=x_k\}$, or $\{\lvert x_T\rvert\text{ odd}\}$ ($\lvert T\rvert=1,2,3$). The $K_7$-sections are, respectively, $K_6$ (15), $K_5\sqcup K_2$ (11), and $K_{1,6}$ (6), $K_{2,5}$ (10), $K_{3,4}$ (12). The symmetry $S_7\times\langle U\rangle$ ($U=\prod CZ$, which maps $D_2\mapsto-D_2$ and preserves supports) is used only to fix labels.

## 11. General incidence lemmas (any 4-term decomposition of $K_7$)

**Lemma 11.1 (every hyperplane meets three supports; Proved).** Every affine hyperplane $F$ of $V_7$ meets at least three of the four supports. Equivalently, no hyperplane misses two supports, i.e. **$\mathrm{aff}(A_l\cup A_m)=V_7$ for every pair $l\ne m$.**

*Proof.* Restricting to $F$ kills the terms whose support misses $F$. Every hyperplane section of $K_7$ has rank $\ge3$:
- $K_6$, $K_5\sqcup K_2$ and $K_{3,4}$ have more than $10=f(2)$ edges;
- $K_4\sqcup K_3$ has an odd number $9\ge7$ of edges (`09` Thm 4.4);
- $K_{1,6}=W_6$ and $K_{2,5}\cong W_5$ have rank $3$ (round 3-W). $\square$

**Lemma 11.2 (a 5-dimensional support is met by all other supports; Proved).** Let $A_l$ be a support of dimension $5$ (a hyperplane of $V_7$). Then:
- no other support equals $A_l$ or its complement $F_l$;
- every other support meets both $A_l$ and $F_l$;
- consequently $A_m\cap A_l$ is a hyperplane of $A_m$ for every $m\ne l$.

*Proof.*
- If $A_m=A_l$, the hyperplane $F_l$ misses two supports, contradicting Lemma 11.1. Every other $A_m$ meets $F_l$ by Lemma 11.1 (since $F_l$ misses $A_l$), and $A_m\not\subseteq A_l$ by pair-spanning.
- Suppose $A_q\cap A_l=\emptyset$ for some $q$. By Lemma 11.1 the other two, $A_m,A_n$, meet $A_l$. On $A_l$ exactly three terms live: $l$ (full) and $m,n$ restricted to proper subflats $B_m,B_n$.
  - Route 5's Lemma 3.2 (a free support of dimension $d$ contains a flat of dimension $d-2$ inside $E$) forbids $R_l\ne\emptyset$ when $d_l=5$. So $A_l=B_m\cup B_n$, and these are complementary 4-flats.
  - Each is a two-term 4-flat, so $K_7\cap A_l$ would be a disjoint union of two halves, each empty or a quadric level set (route 5, 3.1(b)). This fails for all five sections. $K_6$ and $K_5\sqcup K_2$ are odd. The star, $K_{2,5}$ and $K_{3,4}$ fail by the split tables of Lemma 8.2 (a star contains no level set; $K_{2,5}$ splits $2\vert8,4\vert6,5\vert5$; $K_{3,4}$ splits $0\vert12,4\vert8,6\vert6,$ odd).
  - Hence $A_l$ meets all three others. $\square$

**Corollary 11.3 (Proved).**
- (a) Two terms never share a 5-dimensional support.
- (b) Two 5-dimensional supports are never complementary.
- (c) If $A_1,A_2$ are 5-dimensional, they meet in a 4-flat $C$, and $V_7=C\sqcup(A_1\setminus C)\sqcup(A_2\setminus C)\sqcup D$ with $D$ a 4-flat seen only by terms $3,4$. So $K_7\cap D$ has rank $\le2$.
- (d) For each 5-dimensional $A_l$, the complement $F_l$ carries a **3-term decomposition of the complementary section**: star, $K_{2,5}$, $K_6$, $K_5\sqcup K_2$ or $K_4\sqcup K_3$, respectively for $A_l=\{x_i=0\}$, $X_{ik}$, $\{x_i=1\}$, $\{x_i+x_k=1\}$, $\{\lvert x_T\rvert\text{ odd},\ \lvert T\rvert=3\}$. All three supports there, $A_m\cap F_l$, have dimension $\le4$ (hyperplanes of the $A_m$), and they are proper in $F_l$.

## 12. The complement trick, and the case $A_l=\{x_i=1\}$

**Complement trick (Proved).** Keep the setting of Cor. 11.3(d), and write $C_m:=A_m\cap F_l$ ($m\ne l$) for the three supports on the 5-flat $F_l$. If $G$ is a hyperplane of $F_l$ (a 4-flat of $V_7$) whose $K_7$-section has rank $3$, then $G$ meets all three $C_m$: $A_l$ is disjoint from $F_l\supseteq G$, so at most the three terms $m\ne l$ live on $G$. Hence every hyperplane $H$ of $F_l$ that contains some $C_m$ has complement $F_l\setminus H$ of section rank $\le2$.

**Theorem 12.1 (Proved).** No 4-term decomposition of $K_7$ has $\{x_i=1\}$ as a support.

*Proof.* Let $A_l=\{x_i=1\}$ and $S=[7]\setminus\{i\}$, so $F_l=\{x_i=0\}\cong\mathrm{Even}(S)$ carries $K_6$.
- *Hyperplane sections of $\mathrm{Even}(S)$.* A hyperplane is $\{x_W=\varepsilon\}$ with $W$ up to complement in $S$. The sections are:
  - $\{x_j=0\}$: $K_5$, rank 2;
  - $\{x_j=1\}$: $K_{1,5}\cong W_5$, rank 3;
  - $\{x_j=x_k\}$: $K_4\sqcup K_2$, $7$ edges, rank 3;
  - $\{x_j\ne x_k\}$: $K_{2,4}$, rank 2;
  - $\{\lvert x_W\rvert\text{ even},\ \lvert W\rvert=3\}$: $2K_3$, rank 2;
  - $\{\lvert x_W\rvert\text{ odd},\ \lvert W\rvert=3\}$: $K_{3,3}$, rank 3.
- *Which hyperplanes may contain a $C_m$.* By the complement trick, a hyperplane $\{x_W=\varepsilon\}$ containing some $C_m$ must have a rank-2 complement. So it is one of $\{x_j=1\}$, $\{x_j=x_k\}$, $\{\lvert x_W\rvert\text{ odd}\}$ ($\lvert W\rvert=3$). In all three, $\varepsilon\equiv\lvert W\rvert\pmod2$. So for every $\lambda$ in the annihilator of $\vec C_m$ (in $\mathrm{Even}(S)^\ast$), the constant value $\lambda(C_m)$ equals $\lambda(1_S)$.
- *Consequence.* Pick $c\in C_m$. Then $c+1_S$ is annihilated by all of $\mathrm{ann}(\vec C_m)$, so $c+1_S\in\vec C_m$. Hence **$1_S\in C_m$ for all three $m$**, and the three supports on $F_l$ have a common point, which is a non-edge.
- *Route 5's rank-3 type analysis* (Prop 5.1 and Thm 6.4; all supports have dimension $\le4$ here).
  - The types "1F+2H", "2F+1H" and "3H" all have empty triple intersection.
  - The type "3F" puts the triple intersection inside $E$ (a sum of three elements of $U$ is nonzero). But $1_S\notin E$.
  - So some support is contained in another, say $C_a\subseteq C_b$. Then $E\setminus C_b=C_c\setminus C_b$, where $C_c$ is the third support.
    - $C_c\not\subseteq C_b$: otherwise $E\subseteq C_b$, a 4-flat with at most $M(4)=10<15$ edges.
    - $C_c\cap C_b\ne\emptyset$ (both contain $1_S$), so $C_c\setminus C_b$ contains a hyperplane coset of $C_c$ inside $\Lambda_2$. Hence $\dim C_c\le3$ and $\lvert C_c\setminus C_b\rvert\le6$.
    - So $\lvert K_6\cap C_b\rvert\ge9$. The 4-flat $C_b$ must be $\{x_W\text{ odd}\}$ with $\lvert W\rvert=3$ ($K_{3,3}$, 9 edges); $K_5=\{x_j=0\}$ is not allowed by the previous step.
    - Then $C_c\setminus C_b$ must be the remaining $2K_3$, six edges inside a 3-flat. But $2K_3$ has hull dimension 4. Contradiction. $\square$

## 13. What remains in my share, and the structural constraints found

The 5-dimensional support types left are $A_l\in\{\{x_i=0\},\ X_{ik},\ \{x_i+x_k=1\},\ \{\lvert x_T\rvert\text{ odd},\ \lvert T\rvert=3\}\}$. Their complements carry the star, $K_{2,5}$, $K_5\sqcup K_2$ and $K_4\sqcup K_3$ respectively. The complement trick gives:
- **$A_l=X_{ik}$ ($F_l$ carries $K_{2,5}$ with hubs $i,k$):** the hyperplanes $\{x_i+x_R=\varepsilon\}$ ($R\subseteq J$) cut $K_{2,5}$ into two 5-edge forests, each of rank 3. So no $C_m$ lies in such a hyperplane, i.e. **every $C_m$ is invariant under translation by $e_i+e_k$** (Proved). Averaging with $\Pi_{+X_iX_k}$ then turns the 3-term decomposition on $F_l$ into a 3-term decomposition of $W_5$ on the quotient. So the complement side alone is consistent, and the contradiction must come from $A_l$'s own side (4 terms on the $K_5\sqcup K_2$-free 5-flat).
- **$A_l=\{x_a+x_b=1\}$ ($F_l=X_{ab}$ carries $K_5\sqcup\{ab\}$):** the rank-3 hyperplane sections of $X_{ab}$ are $K_{1,4}\sqcup\{ab\}$ and $K_{2,3}\cup\{ab\}$. Hence each $C_m$ either contains the point $ab$, or is invariant under $+(e_a+e_b)$, or is one of the two halves $\{x_a=\varepsilon\}\cap X_{ab}$ (Proved; the linear-algebra argument of Thm 12.1). This is weaker than a common point, so route 5's case list has to be run with this trichotomy. Not done.
- **$A_l=\{\lvert x_T\rvert\text{ odd}\}$, $\lvert T\rvert=3$ ($F_l$ carries $K_4\sqcup K_3$):**
  - The rank-3 hyperplane sections of $F_l\cong\mathrm{Even}(T)\times\mathrm{Even}(T^c)$ are $K_3\sqcup2K_2$, $K_2\sqcup K_4$ and $P_2\sqcup K_{1,3}$.
  - The allowed pairs (functional, value) for hyperplanes containing a $C_m$ are all compatible with the point $1_{T^c}$, but they do not force $1_{T^c}\in C_m$, because some functionals allow both values.
  - Not done.
- **$A_l=\{x_i=0\}$ ($F_l$ carries the star, an affine basis of $F_l$):** the complement trick only says that no $C_m$ lies in $\{x_j=1\}$. The star has many 3-term decompositions (e.g. pairs of lines combined with $W_4$-sieves), and supports of dimension $\ge2$ do not obviously kill them. Here the contradiction has to come from the $K_6$ inside $A_l$, where 4 terms live.

**Plan for the rest.** For each remaining type, combine the complement-side constraint with the inside of $A_l$. There, term $l$ is either free (then $R_l\subseteq E$ and all non-edges of $A_l$ are covered by the three hyperplanes $A_m\cap A_l$) or covered (the covering lemma of Thm 7.2, one dimension down: a pencil of three 4-flats through a 3-flat, or two complementary 4-flats). In the covered case, Lemma 7.1's coset method applies verbatim inside $A_l$ with 3-dimensional cosets. In the free case, the non-edge sets ($17$ for $K_6$; $21$, $22$, $20$ for the others) must be covered by three flats of dimension $\le4$ that also meet $F_l$.

## Summary 4

**Proved (Part 4).**
1. **Lemma 11.1:** in any 4-term decomposition of $K_7$, every affine hyperplane of $V_7$ meets at least three supports, because every hyperplane section of $K_7$ has rank $\ge3$. Equivalently, any two supports affinely span $V_7$.
2. **Lemma 11.2 / Cor. 11.3:** a 5-dimensional support $A_l$ is met by all three other supports, no other term shares it, and no support is its complement. If $A_l$ were met by only two, the three-term structure on $A_l$ would force $K_7\cap A_l$ to split into two level sets, which fails for all five sections. The complement $F_l$ then carries a 3-term decomposition of the complementary section, with supports of dimension $\le4$.
3. **Theorem 12.1:** **$\{x_i=1\}$ is never a support.** The "complement trick" (a hyperplane containing a support must have a rank-2 complement section) forces all three supports on $F_l=\{x_i=0\}$ through the non-edge $1_S$. Route 5's rank-3 type list then leaves only "one support inside another", which cannot produce $K_6$.
4. Structural constraints for the other complements. For $X_{ik}$: all supports on $F_l$ are $(e_i+e_k)$-invariant. For $\{x_a+x_b=1\}$: a trichotomy.

**Not closed:** $A_l\in\{\{x_i=0\},\ X_{ik},\ \{x_i+x_k=1\},\ \{\lvert x_T\rvert\text{ odd},\ \lvert T\rvert=3\}\}$. The plan (§13) is to combine the complement constraints with the covered-or-free analysis inside $A_l$.

**Status of $\chi(D^7_2)$:**
- A 4-term decomposition of $K_7$ has no support equal to $V_7$ (Parts 2–3), never uses $\{x_i=1\}$ (Thm 12.1), and every 5-dimensional support is met by all other supports.
- Open: my four remaining 5-dimensional types, and route 1's all-$\le4$-dimensional case.

---

# Part 5: the four remaining 5-dimensional types

I read route 3 (`03-WxW.md`, Theorem 4.1: $\gamma(3,4)=4$ by hand) for input. Its proof is a rank-3 exclusion and gives no classification of rank-4 decompositions of $W_3\otimes W_4$, so it enters below only through the value $\chi(K_{3,4})=4$.

## 14. Two new global lemmas

**Lemma 14.1 ($K_{3,4}$-hyperplanes meet all supports; Proved).** For every 3-set $T$, the hyperplane $\{\lvert x_T\rvert\text{ odd}\}$ of $V_7$ meets all four supports of a 4-term decomposition of $K_7$. Consequently no support lies in any $\{\lvert x_T\rvert\text{ even}\}$ with $\lvert T\rvert=3$.

*Proof.* Its section is $K_{3,4}\cong W_3\otimes W_4$, of rank $\gamma(3,4)=4$ (route 3, Thm 4.1). A missed support leaves at most 3 terms. $\square$

**Lemma 14.2 (local-to-global; Proved).** If an affine hyperplane $F$ misses a support $A_m$, then the traces $A_n\cap F$ ($n\ne m$) carry a 3-term decomposition of $K_7\cap F$, and every trace is nonempty (Lemma 11.1). Each trace is either $F$ itself (then $A_n=F$ is a 5-dimensional support), or a proper subflat of $F$ of dimension $\ge2$ (a hyperplane of $A_n$, or $A_n\subseteq F$ with $\dim A_n\ge3$).

**Theorem 14.3 (no support inside $\{x_i=1\}$; Proved).** No support of a 4-term decomposition of $K_7$ is contained in a hyperplane $\{x_i=1\}$.

*Proof.* Suppose $A_m\subseteq\{x_i=1\}$. Then $F=\{x_i=0\}$ misses $A_m$.
- If some $A_n=F$, then $A_n$ is a 5-dimensional support disjoint from $A_m$, contradicting Lemma 11.2.
- Otherwise all three traces on $F\cong\mathrm{Even}(S)$ are proper subflats. The proof of Theorem 12.1 applies verbatim: the complement trick forces all traces through $1_S$, and route 5's rank-3 type analysis then leaves only nesting, which cannot produce $K_6$. $\square$

(Theorem 12.1 is the special case $A_m=\{x_i=1\}$.)

**Effect on route 1's type list.** An off-origin support $\{\text{span}\}\cap\{\mu=1\}$ with $\mu=x_i$ is excluded: for example $\{x_j=0,\ x_i=1\}$, $\{x_j=x_k,\ x_i=1\}$ ($i\notin\{j,k\}$), $\{x_j=x_k=1\}\cap V_7$, and their 3-dimensional analogues. So are the 5-dimensional $\{x_i=1\}$ (Thm 12.1) and everything inside some $\{\lvert x_T\rvert\text{ even}\}$, $\lvert T\rvert=3$ (Lemma 14.1). Route 1 may want these exclusions for its $\le4$-dimensional case.

## 15. Status of the four types, and the surviving configurations

For a 5-dimensional support $A_l$ with complement $F_l$, the other three supports meet both halves (Lemma 11.2). So on $F_l$ there is a 3-term decomposition of the complementary section with traces of dimension $2$–$4$ (Lemma 14.2). The four types:

**(a) $A_l=\{\lvert x_T\rvert\text{ odd}\}$, $\lvert T\rvert=3$ (inside: $K_{3,4}$; outside: $K_4\sqcup K_3$).**
- *Inside:* all four terms are needed ($\gamma(3,4)=4$), with term $l$ of full support on $A_l$ and three terms on hyperplanes of the other supports. This is consistent with Lemma 14.1 (the other $K_{3,4}$-hyperplanes $\{\lvert x_{T'}\rvert\text{ odd}\}$ are never parallel to $A_l$).
- *Outside:* $K_4\sqcup K_3$ (rank 3) must have a 3-term decomposition with traces of dimension $\ge2$. The only rank-3 decomposition I found is
$$\mathbf 1_{K_4\sqcup K_3}=(-1)^{\mathbf 1_{\{0,1_{T^c}\}}}\mathbf 1_{\mathrm{Even}(T^c)}+\delta_{1_{T^c}}+\mathbf 1_{\{0\}\cup K_3},$$
  whose middle term is a point (dimension $0<2$), so it cannot come from traces.
- The complement trick on $F_l\cong\mathrm{Even}(T)\times\mathrm{Even}(T^c)$ forbids traces inside $\{x_{uu'}=1\}$ ($C_4$ side), $\{x_t=1\}$ and $\{x_t+x_u=0\}$. All the allowed (functional, value) pairs are consistent with the point $1_{T^c}$, but the constraint does not force $1_{T^c}$ into the traces.
- **Surviving configuration:** three traces $C_m\subseteq F_l$ of dimension $2$–$4$, none inside a forbidden hyperplane, giving a rank-3 decomposition of $K_4\sqcup K_3$. Glued to them: a 4-term decomposition of $K_{3,4}$ on $A_l$ with a full-support term.

**(b) $A_l=\{x_i=0\}$ (inside: $K_6$; outside: the star, 6 affinely independent points).**
- By Theorem 14.3 no support lies in $\{x_i=1\}$, so every trace on $F_l=\{x_i=1\}$ is a hyperplane of its support.
- I checked by hand that the natural 3-term decompositions of $W_6$ with supports of dimension $\ge2$ fail:
  - a pair of $W_3$-planes with a line correction has a line support;
  - one plane with a full-support pair on a 4-flat fails the plane test, because the line $L$ must meet $\mathrm{aff}(P_b)$, creating a 2-flat inside a 6-point level set;
  - nested supports need $\lvert C_b\setminus C_a\rvert\ge8>6$.
- But I did not complete the classification of 3-term decompositions of $W_6$ with supports of dimension $\ge2$.
- **Surviving configuration:** such a decomposition of $W_6$ on $F_l$, together with a 4-term decomposition of $K_6$ on $A_l$ with one full-support term and three terms on hyperplanes of the other supports. On the $A_l$ side the non-edges ($0$, the 15 weight-4 points, $1_S$) lie in the union of the three traces, or $A_l$ is covered by them.

**(c) $A_l=\{x_a+x_b=1\}$ (inside: $K_{2,5}$; outside: $K_5\sqcup K_2$ on $X_{ab}$).**
- On $X_{ab}$ each trace contains $ab$, or is $(e_a+e_b)$-invariant, or is a half $\{x_a=\varepsilon\}$ (§13).
- If $K_5\sqcup K_2$ had no 3-term decomposition with traces of dimension $\le4$, Lemma 14.2 would force $X_{ab}$ to be a support whenever a support lies inside $\{x_a+x_b=1\}$. That contradicts Lemma 11.2, which would kill (c) outright. I could not prove that non-existence.
- **Surviving configuration:** a 3-term decomposition of $K_5\sqcup\{ab\}$ (11 edges, odd) on $X_{ab}$ with traces obeying the trichotomy, glued to a 4-term decomposition of $K_{2,5}$ inside $A_l$.

**(d) $A_l=X_{ik}$ (inside: $K_5\sqcup K_2$; outside: $K_{2,5}$).**
- On $F_l$ every trace is $(e_i+e_k)$-invariant, and the decomposition descends to a 3-term decomposition of $W_5$ on the 4-dimensional quotient (§13).
- **Surviving configuration:** that, glued to a 4-term decomposition of $K_5\sqcup\{ik\}$ on $X_{ik}$ with one full term.

**Construction attempts.** For each surviving configuration I tried the natural completion: sieve-type full terms on $A_l$, plus the known rank-3 decompositions of the complementary section. In every case one of two things happened. Either the complementary decomposition needs a point or line term, which a dimension-$\ge3$ support cannot restrict to. Or the full term on $A_l$ cannot be shared, by Cor. 11.3(a), while the sieve needs two full terms. I found no rank-4 $K_7$.

## Summary 5

**Proved (Part 5).**
1. **Lemma 14.1:** every $K_{3,4}$-hyperplane $\{\lvert x_T\rvert\text{ odd}\}$ meets all four supports, because $\gamma(3,4)=4$. So no support lies inside $\{\lvert x_T\rvert\text{ even}\}$ ($\lvert T\rvert=3$).
2. **Lemma 14.2 (local-to-global):** a hyperplane missing a support carries a 3-term decomposition of its $K_7$-section by traces of dimension $\ge2$, unless one trace is the whole hyperplane.
3. **Theorem 14.3:** no support lies inside any $\{x_i=1\}$. This extends Thm 12.1 and removes several of route 1's off-origin support shapes.

**Not closed.** None of the four remaining 5-dimensional types (a)–(d) is excluded, and none completed to a construction. Each reduces to a precise pair of sub-problems (§15): a rank-3 decomposition of the complementary section ($K_4\sqcup K_3$, $W_6$, $K_5\sqcup K_2$ or $K_{2,5}$) with traces of dimension $\ge2$ obeying the complement-trick constraints, glued to a 4-term decomposition of the inside section with one full-support term.

**Most useful next lemmas.**
- (i) *$K_4\sqcup K_3$, $W_6$ and $K_5\sqcup K_2$ have no rank-3 decompositions with all supports of dimension $\ge2$.* This is finite work in the style of route 3's Lemma 2.2, one size up. It would close (a), (b) and (c) through Lemma 14.2 and Lemma 11.2.
- (ii) For (d), a rank-3 classification of $W_5$ up to Pauli classes (route 3's suggested next step) plus the lift condition.

I expect no rank-4 $K_7$ (Conjecture): every surviving configuration requires a low-dimensional correction term that the dimension-$\ge3$ supports cannot supply.

---

# Part 6: the closing lemma — it is false for $W_6$

## 16. $W_6$ has rank-3 decompositions with all supports of dimension $\ge2$

**Proposition 16.1 (counterexample; Proved).** Let $P=\{0,e_1,\dots,e_5\}\subseteq\mathbb F_2^5$ (six affinely independent points, affinely equivalent to the star $K_{1,6}$ in $\{x_i=1\}$). Put $r=e_1+e_2+e_3$, the 2-flat $C_c=\{e_1,e_2,e_3,r\}$, and the 3-flat $C_b=\mathrm{span}(e_4,e_5,r)$ with coordinates $(u,v,w)\mapsto ue_4+ve_5+wr$. Then
$$\mathbf 1_P=\tfrac12(-1)^{w}\mathbf 1_{C_b}+\tfrac12(-1)^{w+uv+uw+vw}\mathbf 1_{C_b}+\mathbf 1_{C_c}.$$
The supports have dimensions $3,3,2$.

*Check.*
- On $C_b$ the first two terms sum to $(-1)^w[e_2(u,v,w)=0]$, and $e_2=0$ exactly at weight $\le1$. This gives $+1$ at $0,e_4,e_5$, $-1$ at $r$, and $0$ elsewhere.
- Adding $\mathbf 1_{C_c}$ cancels $r$ and adds $e_1,e_2,e_3$ (which are not in $C_b$). $\square$

So the $W_6$ part of the proposed closing lemma is **False**, and type (b) is *not* closed by the Lemma 14.2 route. The mechanism is the $W_4$ full-support pair of route 3's Lemma 2.2 on the four points $\{0,e_4,e_5,r\}$, merged with a $W_3$-plane through $r$.

**Proposition 16.2 (the nested-type decompositions of $W_6$; Proved).** Let $\mathbf 1_P=t_a+t_b+t_c$ with supports $C_a,C_b,C_c$ proper subflats of $\mathrm{aff}(P)$ of dimension $\ge2$, and suppose $C_a\subseteq C_b$. Then $C_a=C_b$ is a 3-flat, $C_c$ is a 2-flat $\{p,p',p'',p+p'+p''\}$ through three points of $P$ with $C_c\cap C_b=\{p+p'+p''\}$, and $C_b=\mathrm{aff}\big((P\setminus\{p,p',p''\})\cup\{p+p'+p''\}\big)$. So every such decomposition has exactly the shape of Proposition 16.1.

*Proof.*
- Outside $C_b$ only term $c$ lives, so $P\setminus C_b=C_c\setminus C_b\ne\emptyset$ ($P$ spans dimension 5).
- $C_c\cap C_b=\emptyset$ would put the flat $C_c$ inside $P$, forcing dimension $\le1$. Otherwise $C_c\setminus C_b$ contains a flat of size $\lvert C_c\rvert/2$ inside $P$, so $\lvert C_c\rvert=4$.
- If $C_c\cap C_b$ is a line $\{r,r'\}$: then $C_b\supseteq P_b$ (4 points of $P$) and $r'=r+(p_5+p_6)$. As $p_5+p_6$ is not a direction of $\mathrm{aff}(P_b)$, one of $r,r'$ lies in $\mathrm{aff}(P_b)$.
  - $g:=t_a+t_b$ on $C_b$ is supported on at most $P_b\cup\{r,r'\}$.
  - The common-support case needs a level set of size $4$ or $6$ in a 4-flat. A 4-point one is a 2-flat, and none fits (every candidate 4-set has nonzero sum by independence of $P$). A 6-point one contains the 2-flat $\{p_i,p_j,p_k,r\}$ (or $r\in P_b$ reduces the size to $\le5$).
  - The nested case needs $\lvert C_b\setminus C_a\rvert\ge8$ points of support.
  - Contradiction.
- So $C_c\cap C_b=\{r\}$ and $C_c=\{p,p',p'',r\}$. By the plane rule $t_c(r)=\pm1$, so $g=\mathbf 1_{P\cap C_b}\mp\delta_r$.
  - Its support $Q\cup\{r\}$ ($Q=P\cap C_b$, three points) is not a flat, since its sum is the sum of all of $P$.
  - Nesting would make the support a flat-minus-subflat of size 4 containing a flat of size $\lvert C_b\rvert/2$; impossible.
  - Hence $C_a=C_b$, and the support is a 4-point level set not forming a flat, which forces $\dim C_b=3$. $\square$

The free types ("3F", "2F+1H", "3H") of $W_6$ decompositions I did not classify. At least "3H" admits candidates: three 3-dimensional pieces each carrying two points of $P$ as a level-set line.

**Consequence for type (b).** The trace configuration of Prop. 16.1 lifts to $V_7$ as follows:
- two 4-dimensional supports $A_a,A_b$ with the *same* 3-dimensional trace on $F_l=\{x_i=1\}$;
- a 3-dimensional $A_c$ through a $W_3$-plane of the star.

Inside $A_l=\{x_i=0\}\cong\mathrm{Even}(S)$, the three traces then have total size $\le8+8+4=20<32$. So $t_l$ is free, $R_l\subseteq K_6$, and all 17 non-edges must be covered by the traces.
- I proved that a 3-flat of $\mathrm{Even}(S)$ holds at most 7 non-edges: an isotropic 3-space for $e_2$ would have to contain $1_S$, where $e_2(1_S)=1$.
- So the covering needs two 3-flats with exactly 7 non-edges each, meeting only in $1_S$, plus a 2-flat of non-edges.
- The obvious 7-non-edge 3-flats $e_{ij}+\mathrm{Even}(S\setminus\{i,j\})$ pairwise share two non-edges, which is too many. But I have not classified all 7-non-edge 3-flats.

So **type (b) stays open**, reduced to this covering question and to the unclassified free types of $W_6$.

## 17. Partial results for $K_4\sqcup K_3$

Setting: $F\cong\mathrm{Even}(T)\times\mathrm{Even}(T^c)$ ($\lvert T\rvert=3$), $E=K_3\sqcup K_4$ (9 edges), three terms with proper supports of dimension $2$–$4$. The only flats inside $E$ are points, lines and the three 4-cycles of $K_4$. By route 5's type list:
- **"3H" excluded (Proved).** The three pieces must span $\mathrm{aff}(E)$ (dimension 5), so the supports are 4-dimensional and the pieces 3-dimensional. Each piece is a two-term 3-flat carrying a level set or a 2-flat, hence an even number of edges; but $9$ is odd.
- **"1F+2H" excluded (Proved).**
  - For $d=3$, the free region $R_3=A_3\setminus(B_{13}\cup B_{23})$ is a whole 3-flat inside $E$.
  - For $d=2$, it is a $C_4$, and then $\lvert E\rvert\le4+2+2<9$.
- **"C" (nesting $C_a\subseteq C_b$): all sub-cases excluded except one (Proved).** The possible $C_c\setminus C_b$ are: a $C_4$ disjoint from $C_b$; $K_4$ with junk line $\{0,1_{T^c}\}$; a $W_3$-plane through $0$ or $1_{T^c}$; a line of two $K_3$-edges; or a $C_4$ coset inside $\mathrm{Even}(T^c)$. In each case the remainder $g=t_a+t_b$ on $C_b$ has odd support ($5$, $7$ or $9$ points), or support $K_3\cup\{0,1_{T^c},x\}$ containing the 2-flat $\{0\}\cup K_3$, or a non-quadratic indicator. None of these is a nested or common-support rank-2 function.
  - The one sub-case not finished: $C_c$ a 3-flat containing a $C_4$ of $K_4$ whose other coset has a nonzero $\mathrm{Even}(T)$-component.
- **"2F+1H" and "3F": not done.** Here $E=R_1\sqcup R_2(\sqcup A_3)$ resp. $E=R_1\sqcup R_2\sqcup R_3\sqcup K$. The size bookkeeping of route 5's Lemma 5.2 allows $9$ in several ways.

$K_5\sqcup K_2$: not attempted beyond the §13 trichotomy.

## 18. How the lemma would have closed (a) and (c), and what is left

For the record, the intended deduction is correct: if the section $K_7\cap F_l$ has no rank-3 decomposition with proper supports of dimension $\ge2$, then type $A_l$ is impossible.
- By Lemma 11.2 all three other supports meet $F_l$ in proper traces of dimension $\ge2$ (Lemma 14.2).
- A trace equal to $F_l$ would make $F_l$ a support. That is excluded by Cor. 11.3(b) for (c), and by Lemma 14.1 for (a) ($F_l=\{\lvert x_T\rvert\text{ even}\}$ contains no support).

So (a) needs "no such decomposition of $K_4\sqcup K_3$" (open cases: 2F+1H, 3F, one C sub-case), and (c) needs the same for $K_5\sqcup K_2$ (not attempted). For (b) the corresponding statement for $W_6$ is **False** (Prop. 16.1), so (b) needs the gluing analysis sketched in §16.

## Summary 6

- **False:** "$W_6$ has no rank-3 decomposition with all supports of dimension $\ge2$."
  - Explicit counterexample (Prop. 16.1): $\mathbf 1_P=\tfrac12(-1)^w\mathbf 1_{C_b}+\tfrac12(-1)^{w+e_2}\mathbf 1_{C_b}+\mathbf 1_{C_c}$, with supports of dimensions $3,3,2$. It is a $W_4$ full-support pair merged with a $W_3$-plane.
  - Prop. 16.2 (Proved): these are exactly the nested-type decompositions.
  - Type (b) is therefore not closed by the Lemma 14.2 route. It reduces to: the free types of $W_6$ (not classified), and for the Prop. 16.1 shape, covering the 17 non-edges of $\mathrm{Even}(6)$ by two 7-non-edge 3-flats meeting only in $1_S$ plus a 2-flat. I proved that 3-flats hold at most 7 non-edges, but did not settle the covering.
- **$K_4\sqcup K_3$ (Proved parts):** no decomposition of types "3H" (parity) or "1F+2H" (free region contains a 3-flat or $\le8$ edges), and all but one nesting sub-case excluded. Open: "2F+1H", "3F", one nesting sub-case.
- **$K_5\sqcup K_2$:** not done.
- **Status:** types (a), (b), (c) all remain open; (d) is with route 3. The deduction "no restricted rank-3 decomposition of the complementary section $\Rightarrow$ type impossible" is valid for (a) and (c).
- **Next:** finish $K_4\sqcup K_3$ (2F+1H and 3F via route 5's Lemma 5.2 bookkeeping plus Lemma 6.2-style fibre counting), then $K_5\sqcup K_2$ the same way.

---

# Part 7: closing types (a) and (c)

Setting for this part: $F$ is a 5-flat, $E\subseteq F\cap\Lambda_2$ with $\mathrm{aff}(E)=F$, and $\mathbf 1_E=t_1+t_2+t_3$ with supports $A_1,A_2,A_3$ that are proper subflats of $F$ of dimension $\ge2$ (so of codimension $\le3$ in $F$). Route 5's types (Lemma 3.2): each support is C (contained in another), H (the union of its two intersections, which are complementary halves), or F (free, $R_l\ne\emptyset$, $c_l\omega_l\equiv1$ on $R_l$).

## 19. A degree lemma for the free types

**Lemma 19.1 (Proved).** In types 3F and 2F+1H, $\mathbf 1_E\equiv\mathbf 1_{A_1}+\mathbf 1_{A_2}+\mathbf 1_{A_3}\pmod2$ as functions on $F$. Hence $\deg\mathbf 1_E\le3$ (a flat of codimension $c$ has an indicator of degree $c$).

*Proof.*
- *3F.* Pair regions are zeros (a sum of two elements of $U$ is never $1$), and the triple region $K$ lies in $E$ (route 5, §6). So $E$ is exactly the set of points lying in an odd number of supports.
- *2F+1H* ($A_3=B_{13}\sqcup B_{23}$, $K=\emptyset$, $A_3\subseteq A_1\cup A_2$). The points lying in exactly one support are $R_1\sqcup R_2$. By the fix to route 5's Prop 5.1 in `11`, $A_3$ is all zeros or all edges.
  - If all zeros: $E=R_1\sqcup R_2$, and this is the odd-coverage set.
  - If all edges: $E=R_1\sqcup R_2\sqcup A_3$, and $\mathbf 1_E=\mathbf 1_{A_1}+\mathbf 1_{A_2}+\mathbf 1_{A_3}+\mathbf 1_{A_3}$. In both cases the degree is $\le3$. $\square$

**Corollary 19.2 (Proved).** If $\lvert E\rvert$ is odd (so $\deg\mathbf 1_E=5$), or if $E$ is an affine basis of $F$ ($\deg=4$), then types 3F and 2F+1H are impossible.

**Lemma 19.3 (types 3H and 1F+2H; Proved).**
- *3H.* The three pieces are cosets of one subspace, and their union spans $F$, so they are 3-flats. Each piece is a two-term 3-flat, so it carries a level set or a 2-flat, i.e. an even number of edges. Hence $\lvert E\rvert$ is even.
- *1F+2H.* Route 5 gives common dimension $d\le3$ for the two H supports and $d_3\ge d+1$.
  - For $d=3$: the free region $R_3$ is a 3-flat inside $E$, which is impossible.
  - For $d=2$ with $d_3=4$: $R_3$ contains a 3-flat, which is impossible.
  - For $d=2$ with $d_3=3$: $E\subseteq B_{12}\cup A_3$, so $\lvert E\rvert\le2+6=8$. $\square$

## 20. $K_4\sqcup K_3$

$F=\mathrm{Even}(T)\times\mathrm{Even}(T^c)$, $E=K_3\times\{0\}\ \sqcup\ \{0\}\times K_4$ (9 edges, odd, $\mathrm{aff}(E)=F$). The only flats inside $E$ are points, lines and the three $C_4$'s of $K_4$.

**Theorem 20.1 (Proved).** $K_4\sqcup K_3$ has no 3-term decomposition with proper supports of dimension $\ge2$.

*Proof.* Types 3F and 2F+1H are excluded by Cor. 19.2, and 3H and 1F+2H by Lemma 19.3. Remaining: type C.

Take $A_b$ maximal containing $A_a$ ($A_a=A_b$ allowed), and let $A_c$ be the third support.
- $E\not\subseteq A_b$ (hull), and $E\setminus A_b=A_c\setminus A_b\subseteq E$. So $A_c$ is a $C_4$ disjoint from $A_b$, or $A_c\setminus A_b$ contains a flat of size $\lvert A_c\rvert/2$ inside $E$ (so $d_c\le3$).
- On $A_b$, $g:=t_a+t_b=\mathbf 1_{E\cap A_b}-t_c\vert_{A_c\cap A_b}$ has rank 2 with nested or equal supports. Two facts are used throughout:
  - Nested supports: $\operatorname{supp}g\supseteq A_b\setminus A_a$, which has at least $\lvert A_b\rvert/2$ points and constant modulus.
  - Equal supports: the zero set is $\{\ell=c\}\cap\{q=c'\}$. So a nonempty zero set is a hyperplane, or a quadric level set (of even size once the dimension is $\ge3$), or such a level set inside a hyperplane. In particular a support of odd size, or with an indicator of degree $\ge3$ that is not of that shape, is impossible.

The cases:
1. **$A_c$ a $C_4$ disjoint from $A_b$.** $E\cap A_b=K_3\cup\{2\text{ matching edges}\}$, 5 unimodular points. Equal supports need an even level set; nested supports need $5=\lvert A_b\setminus A_a\rvert$ or $\lvert A_b\rvert$. Both fail.
2. **$d_c=2$, $A_c\cap A_b=\{r\}$.** $A_c\setminus A_b$ is three edges, $t_c(r)=\pm1$ (plane rule), and $\operatorname{supp}g=(E\cap A_b)\cup\{r\}$.
   - If $r\notin E$: $7$ unimodular points (odd). Impossible, as nested would need $A_a$ to be a single point.
   - If $r\in E$ (a $C_4$ of $K_4$ with one edge in $A_b$): $\operatorname{supp}g$ has 5 points (odd), or 6 points with one value $2$ and five values $1$.
     - Equal supports: the modulus ratio $2$ is not available.
     - Nested supports: $E\cap A_b=K_3\cup\{r,m_1,m_2\}$ is neither a $K_4$ nor a $K_{2,3}$, so $A_b$ is a 4-flat, and $\lvert A_b\setminus A_a\rvert\ge8>5$.
3. **$d_c=2$, $A_c\cap A_b$ a line $L$.** $A_c\setminus A_b=\{x,x'\}$ are two edges and $E\cap A_b$ is 7 edges with hull dimension $\le4$. This forces $\{x,x'\}$ to be two $K_3$-edges at a common vertex. Then $E\cap A_b=K_4\sqcup\{e\}$ ($e$ the third $K_3$-edge), $A_b=\{0,e\}\times\mathrm{Even}(T^c)$, and $L=\{(0,y),(e,y)\}$ for some $y$.
   - The support of $g$ has 7, 8 or 9 points.
   - An 8-point support would be $\{0\}\times(K_4\cup\{0\})\cup\{(e,0)\}$ or $\{0\}\times K_4\cup\{(e,0),(e,y)\}$. It is not a 3-flat (it meets the coset $\{0\}\times\mathrm{Even}$ in 7, resp. 6, points). Its indicator has degree 4, resp. 3, so it is not a level set.
   - 7 and 9 are odd (for 9, a nested 3-flat inside the support would need 4 points on the side $\{e\}\times\mathrm{Even}$, which carries only 2).
4. **$d_c=3$, $\lvert A_c\setminus A_b\rvert=6$.** Then $A_c=\{0\}\times\mathrm{Even}(T^c)$, $A_c\cap A_b=\{0,(0,1_{T^c})\}$, and $t_c=\pm1$ there. $\operatorname{supp}g=K_3\cup L$ has 5 points (odd).
5. **$d_c=3$, $\lvert A_c\setminus A_b\rvert=4$** ($A_c\setminus A_b$ a $C_4$ of $K_4$, $A_c\cap A_b=\Pi$ its parallel coset).
   - If $\Pi\subseteq\{0\}\times\mathrm{Even}(T^c)$: this is Part 6 §17. The support contains the 2-flat $\{0\}\cup K_3$, which a 6-point level set cannot contain, or the size is wrong.
   - Otherwise (the leftover sub-case), the hull forces $A_b=\mathrm{Even}(T)\times\{0,ab,cd,1_{T^c}\}$ and $\Pi=\{e\}\times\{0,ab,cd,1\}$.
     - $\operatorname{supp}g$ has 7 or 8 points.
     - An 8-point support has, in coordinates $(\alpha_1,\alpha_2,y_1,y_2)$, a cubic indicator: its cubic part is $\alpha_2y_1y_2+\alpha_1\alpha_2(y_1+y_2)$. It is neither a level set nor a hyperplane nor a 3-flat coset.
     - 7 points is odd.

All cases fail. $\square$

## 21. $K_5\sqcup K_2$

$F=X_{ab}\cong\mathbb F_2\,(y)\times\mathrm{Even}(R)$, $\lvert R\rvert=5$, $E=\{0\}\times K_5\ \sqcup\ \{(1,0)\}$ (11 edges, odd, $\mathrm{aff}(E)=F$). The only 2-flats inside $E$ are the $C_4$'s of $K_5$: a 2-flat through $(1,0)$ has a point $(1,z)$ with $z\ne0$, which is a non-edge.

**Theorem 21.1 (Proved).** $K_5\sqcup K_2$ has no 3-term decomposition with proper supports of dimension $\ge2$.

*Proof.* The free types and 3H/1F+2H are excluded as in §20 (odd, spanning). Type C, with the same notation:
1. **$A_c$ a $C_4$ disjoint from $A_b$.** $E\cap A_b$ is 7 unimodular points (odd). Impossible.
2. **$d_c=2$, $A_c\cap A_b=\{r\}$.** $\lvert E\cap A_b\rvert=8$, and $\operatorname{supp}g$ is 9 unimodular points if $r\notin E$ (odd, and $9\ne16-8$).
   - If $r\in E$ ($A_c$ a $C_4$ of $K_5$): the support is 7 points (odd), or 8 points with one value $2$. That is excluded for equal supports (ratio $2$). For nested supports, the constant-modulus coset $A_b\setminus A_a$ (at least 8 points) would contain both moduli.
3. **$d_c=2$, $A_c\cap A_b$ a line.** $E\cap A_b$ is 9 edges with hull dimension $\le4$, which forces $E\cap A_b=K_5-e$, $A_b=\{y=0\}$ and $A_c\setminus A_b=\{ab,e\}$. But then the line $A_c\cap A_b$ would have direction $ab+e$, which has $y=1$. Contradiction.
4. **$d_c=3$, $\lvert A_c\setminus A_b\rvert=6$** ($K_4$ or $K_{2,3}$ inside $K_5$, junk line $L$). Then $\operatorname{supp}g$ is $5+2=7$ unimodular points (odd).
5. **$d_c=3$, $\lvert A_c\setminus A_b\rvert=4$** ($A_c\setminus A_b$ a $C_4$ of $K_5$). $E\cap A_b$ then contains the 7 edges $K_5\setminus C_4\cup\{ab\}$, which span dimension $5>\dim A_b$. $\square$

## 22. Types (a) and (c) are impossible

**Theorem 22.1 (Proved).** No 4-term decomposition of $K_7$ has a support of the form $\{\lvert x_T\rvert\text{ odd}\}$ ($\lvert T\rvert=3$) or $\{x_a+x_b=1\}$.

*Proof.* Let $A_l$ be such a support and $F_l$ its complement, $\{\lvert x_T\rvert\text{ even}\}$ resp. $X_{ab}$.
- By Lemma 11.2 the other three supports meet $F_l$. Their traces $A_m\cap F_l$ carry the terms $t_m\vert_{F_l}$, which are stabilizer states, and $\mathbf 1_{K_7\cap F_l}=\sum_{m\ne l}t_m\vert_{F_l}$.
- Each trace is a proper subflat of $F_l$ of dimension $\ge2$ (Lemma 14.2). The alternative, $A_m=F_l$, is excluded:
  - for (a), by Lemma 14.1 (no support lies inside $\{\lvert x_T\rvert\text{ even}\}$);
  - for (c), by Cor. 11.3(b) (no two 5-dimensional supports are complementary).
- $K_7\cap F_l$ is $K_4\sqcup K_3$, resp. $K_5\sqcup K_2$. Theorems 20.1 and 21.1 say no such decomposition exists. $\square$

**Remark (for route 3's $W_6$ classification).** Cor. 19.2 and Lemma 19.3 also apply to $W_6$ (six affinely independent points in a 5-flat, whose indicator has degree 4):
- types 3F and 2F+1H are impossible by degree;
- 1F+2H is impossible because the free region would contain a 2-flat or 3-flat of $P$.

So, with supports of dimension $\ge2$, the only possible types for $W_6$ are the nested type (completely described by my Props 16.1 and 16.2) and **3H**. Route 3's agent needs to classify only 3H.

## Summary 7

**Proved.**
1. **Lemma 19.1 / Cor. 19.2 (degree lemma):** in the free 3-term types (3F, 2F+1H), $\mathbf 1_E\equiv\sum_m\mathbf 1_{A_m}\pmod2$. So with supports of codimension $\le3$, an edge set of odd size spanning a 5-flat (or an affine basis of it) cannot occur. Lemma 19.3 handles 3H (parity) and 1F+2H (free region contains a 3-flat, or $\le8$ edges).
2. **Theorem 20.1:** $K_4\sqcup K_3$ has no 3-term decomposition with proper supports of dimension $\ge2$. The nesting sub-cases fail by parity, the modulus ratio $2$, the hull, or degree-3 support shapes, including the leftover sub-case of Part 6.
3. **Theorem 21.1:** the same for $K_5\sqcup K_2$.
4. **Theorem 22.1:** **types (a) $\{\lvert x_T\rvert\text{ odd}\}$ and (c) $\{x_a+x_b=1\}$ are impossible** as supports of a 4-term decomposition of $K_7$.

**Status of the 5-dimensional support types in $n_6=0$ (my share):**

| Type | Status |
|---|---|
| $\{x_i=1\}$ | excluded (Thm 12.1) |
| $\{\lvert x_T\rvert\text{ odd}\}$, $\lvert T\rvert=3$ | excluded (Thm 22.1) |
| $\{x_a+x_b=1\}$ | excluded (Thm 22.1) |
| $\{x_i=0\}$, type (b) | **open**; the complementary $W_6$ does have restricted decompositions (Prop. 16.1) |
| $X_{ik}$, type (d) | with route 3 |

**For route 3's agent (`14-W5-rank3.md`):**
- My Prop. 16.1 gives an explicit $W_6$ decomposition with supports of dimensions $3,3,2$.
- My Prop. 16.2 classifies all nested-type decompositions of $W_6$ (exactly that shape).
- The remark after Thm 22.1 shows that the only other type that can occur, with supports of dimension $\ge2$, is 3H. So only 3H needs classifying.
- The degree lemma 19.1 may also cut down the $W_5$ work: $W_5$ is an affine basis of a 4-flat, with indicator of degree 4 (it has 5 points, an odd number). So in types 3F and 2F+1H, some support must have codimension 4, i.e. be a single point.

---

# Part 8: type (b) $\{x_i=0\}$ is impossible

Input: route 3's agent (`14-W5-rank3.md`, Thm 5.1) proved that type 3H is empty for $W_6$. Together with Cor. 19.2, Lemma 19.3 and Prop. 16.2, **every rank-3 decomposition of $W_6$ with proper supports of dimension $\ge2$ has the nested shape of Prop. 16.1.** No phase information is needed below; the argument is a count.

## 23. Lifting the nested shape and counting non-edges

**Theorem 23.1 (Proved).** No 4-term decomposition of $K_7$ has a support $\{x_i=0\}$.

*Proof.* Say $i=7$, $S=[6]$, $A_l=\{x_7=0\}\cong\mathrm{Even}(S)$ (carrying $K_6$), and $F_l=\{x_7=1\}$ (carrying the star $s_j=e_j+e_7$, an affine basis of $F_l$).
- By Lemma 11.2 the other three supports meet both halves. Their traces on $F_l$ are proper, since $F_l$ is not a support (Thm 12.1), and have dimension $\ge2$ (Lemma 14.2). They carry a rank-3 decomposition of the star.
- So, by the input, for some 3-set $J=\{j_1,j_2,j_3\}\subseteq S$ with complement $K=S\setminus J$ and $r=s_{j_1}+s_{j_2}+s_{j_3}$:
  - two supports $A_a\ne A_b$ have the same trace $C_b=\mathrm{aff}(\{s_k\}_{k\in K}\cup\{r\})$, a 3-flat;
  - the third, $A_c$, has trace the 2-flat $\{s_{j_1},s_{j_2},s_{j_3},r\}$.

  (If $A_a=A_b$, then $B_a=B_b$ below, and the covering count is even smaller, at most $8+4=12<17$. So assume $A_a\ne A_b$.)
- Every support meets $A_l$, so each trace on $F_l$ is a hyperplane of its support. Hence $\dim A_a=\dim A_b=4$ and $\dim A_c=3$. Their traces on $A_l$ are:
  - $B_a=A_a\cap A_l$ and $B_b=A_b\cap A_l$, both cosets of $D:=\vec C_b$ (distinct when $A_a\ne A_b$);
  - $B_c=A_c\cap A_l$, a 2-flat.
- *The full term on $A_l$ is free.* The traces cover at most $8+8+4=20<32$ points of $A_l$. So $R_l\ne\emptyset$, and by route 5's Lemma 3.2 every point of $A_l$ outside $B_a\cup B_b\cup B_c$ is an edge. Hence **all 17 non-edges of $\mathrm{Even}(S)$** ($0$, the fifteen weight-4 points, $1_S$) lie in $B_a\cup B_b\cup B_c$.
- *The direction space.* $D$ is spanned by $e_{k_1}+e_{k_2}$, $e_{k_1}+e_{k_3}$ and $e_{k_1}+e_J$. So
$$D=\{v\in\mathbb F_2^S:\ v_{j_1}=v_{j_2}=v_{j_3},\ \lvert v\rvert\text{ even}\}.$$
  Its four cosets in $\mathrm{Even}(S)$ are $Q_{\alpha\beta}=\{x_{j_1}+x_{j_2}=\alpha,\ x_{j_1}+x_{j_3}=\beta\}$. Hand count (with $J=\{1,2,3\}$, $K=\{4,5,6\}$):
  - $Q_{00}$: edges $45,46,56$; non-edges $0,1234,1235,1236,1_S$ — **5** non-edges.
  - $Q_{10}$: edges $24,25,26,13$; non-edges $2456,1345,1346,1356$ — **4** non-edges. By symmetry $Q_{01}$ and $Q_{11}$ also have $4$.
  - Totals: $3+4+4+4=15$ edges and $5+4+4+4=17$ non-edges, as they must be.
- *Contradiction.* $B_a$ and $B_b$ are two distinct cosets of $D$, so together they hold at most $5+4=9$ non-edges, and the 2-flat $B_c$ holds at most $4$. So $B_a\cup B_b\cup B_c$ contains at most $13<17$ non-edges. $\square$

(This is sharper than the Part 6 plan, which only used "at most 7 non-edges per 3-flat". Knowing the exact direction space $D$ of the lifted $W_6$ shape gives at most 5 per coset.)

## Summary 8

**Proved.**
- **Theorem 23.1: type (b) $\{x_i=0\}$ is impossible.**
  - With route 3's Thm 5.1, the star on $\{x_i=1\}$ can only be decomposed in the nested shape of Prop. 16.1. This forces two 4-dimensional supports with a common 3-dimensional trace on $\{x_i=1\}$ and a 3-dimensional third support.
  - Inside $\{x_i=0\}$ their traces are two cosets of $D=\{v_J\text{ constant},\ \lvert v\rvert\text{ even}\}$ and a 2-flat, covering at most $5+4+4=13$ of the 17 non-edges. But the free full term forces all 17 to be covered.
  - No phase computation was needed.

**Status of $n_6=0$ with a 5-dimensional support (my share):**

| Type | Status |
|---|---|
| $\{x_i=1\}$ | excluded (Thm 12.1) |
| $\{x_i=0\}$ | excluded (Thm 23.1) |
| $\{\lvert x_T\rvert\text{ odd}\}$, $\lvert T\rvert=3$ | excluded (Thm 22.1) |
| $\{x_a+x_b=1\}$ | excluded (Thm 22.1) |
| $X_{ik}=\{x_i=x_k\}$ | open; needs route 3's $W_5$ classification plus the gluing step |
| $\{\lvert x_T\rvert\text{ odd}\}$, $\lvert T\rvert=2$ | this is $\{x_a+x_b=1\}$ |

**Overall for $\chi(D^7_2)=4$?**
- A 4-term decomposition of $K_7$ has no support equal to $V_7$ (Parts 2–3).
- Its only possible 5-dimensional supports are of type $X_{ik}$.
- All other shapes have dimension $\le4$ (route 1's case).
- Closing $X_{ik}$ and route 1's $\le4$ case gives $\chi(D^7_2)\ge5$ by hand.

