# Route 38: dense junk. Does $\chi$ track the restriction bound?

Pure reasoning, no computation, no Bash. Labels: **Proved** / **Sketch** / **Conjecture** / **False**.

Notation is as in `36-junk-rank-lower.md`: $t$ points, even relation code $R$ with $k=\dim R$, 2-fold blocking number $\tau_2$, and $\mu$ the maximum number of pairwise disjoint relations. The two general bounds are
$$L:=\Big\lceil\tfrac{t-\tau_2}2\Big\rceil\ \le\ \chi\ \le\ U:=\Big\lceil\tfrac t2\Big\rceil-\mu$$
(route 36 Thm 1.2; route 22 Thm 9.1 and the $\Xi$ joins). The question is which one $\chi$ follows when relations overlap heavily ($\mu\ll k$).

## Plan
1. Decided small examples, graphic ($d=3,4$) and petal-type, placed between $L$ and $U$.
2. The $d\ge8$ test cases $\Pi_7$, Veronese, $\mathrm{Ver}_{16}$, Golay: bounds.
3. A theorem for the "tight-piece" model: rate $\ge3/8$ for every configuration with $d\ge8$, however dense.
4. Verdict and consequence for $c^\ast$.

## 1. Decided examples (values from the cited files; $L$ and $U$ computed here)

For a graph tile, the points are the edges and $R$ is the even part of the cycle space. By route 36 Lemma 1.1, a kept set $K$ (closed and independent) is a set of edges containing no even Eulerian subgraph, and with no even Eulerian subgraph having exactly one edge outside $K$.

| configuration | $t$ | $k$ | $\mu$ | $L$ | $\chi$ | $U$ | source of $\chi$ |
|---|---|---|---|---|---|---|---|
| 3-flat minus 2 points ($=K_4$-type) | 6 | 2 | 1 | 2 | 2 | 2 | (T3) of route 4 |
| $2K_3$ | 6 | 1 | 1 | 2 | 2 | 2 | route 9 |
| $3K_3$ | 9 | 2 | 1 | 3 | **4** | 4 | route 9 (Plausible) |
| $mK_3$, $m$ even | $3m$ | $m-1$ | $m/2$ | $m$ | $m$ | $m$ | route 9 |
| $K_{2,m}$ | $2m$ | $m-1$ | $\lfloor m/2\rfloor$ | $\lceil m/2\rceil$ | $\lceil m/2\rceil$ | $\lceil m/2\rceil$ | route 9 |
| $K_{3,3}$ | 9 | 4 | 1 | 2 | **3** | 4 | route 9 (Plausible) |
| $K_7=D^7_2$ | 21 | 14 | $\ge4$ | $\le4$ | **5 or 6** | $\le7$ | `12`, `01`, route 3 |
| three 4-petals ($[12,2,8]$) | 12 | 2 | 1 | 5 | 5 | 5 | route 22 construction |

**Checks of the less obvious entries (Proved).**
- **$3K_3$.** One edge from each triangle is a 2-fold blocking set, so $\tau_2=3$ and $L=3$. The even relations are the pairs of triangles, and no two are disjoint, so $\mu=1$ and $U=\lceil9/2\rceil-1=4$. So $\chi=U>L$.
- **$K_{3,3}$.**
  - Kept sets are forests whose components are induced subtrees; otherwise an outside edge inside a component closes an even cycle with one outside edge. Induced trees of $K_{3,3}$ are stars, because 2+2 vertices induce a $C_4$. So $\lvert K\rvert\le3$, $\tau_2=6$, and $L=2$.
  - Two edge-disjoint $C_4$'s do not exist: the complement of $\{a,a'\}\times\{b,b'\}$ is the star at $a''$ plus $ab'',a'b''$, which contains no $C_4$. So $\mu=1$ and $U=4$.
  - So $\chi=3$ lies strictly between $L$ and $U$.
- **$K_{2,m}$.** The star at one hub is kept, so $L\ge\lceil m/2\rceil$. Disjoint 4-cycles give $U$. Everything coincides, even though all relations pass through the two hubs (heavy overlap).
- **$K_7$.** The edges span a 6-flat, so an independent set has $\le7$ points and $L\le4$.
  - $\mu\ge4$: three edge-disjoint 4-cycles ($\{1,2\}\times\{3,4\}$, $\{1,2\}\times\{5,6\}$, $\{3,4\}\times\{5,6\}$), plus the bowtie of triangles $712$ and $734$ on the remaining edges. So $U\le7$.
  - $\chi\ge5$ is the main round-21 result.

**Reading.**
- With heavy overlap, the truth can sit at $U$ ($3K_3$), strictly between ($K_{3,3}$, $D^7_2$), or at a common value ($K_{2,m}$).
- $\chi$ never sits at $L$ when $L<U$ in the decided graphic cases. For $K_n$ the gap is linear ($L\le\lceil n/2\rceil$) versus quadratic ($U=\Theta(n^2)$), and $\chi\ge L+1$ already at $n=7$.
- **In the graphic world the restriction bound is not the truth.**

## 2. The $d\ge8$ test cases (bounds Proved; exact values open)

**2.1 $\Pi_7$: Fano petals of size 2** ($t=14$, $R=$ simplex $[7,3,4]$ with every coordinate doubled, a $[14,3,8]$ code).
- A model: $P=\{(e_v,0),(e_v,h_v):v\in\mathbb F_2^3\setminus0\}\subseteq\mathbb F_2^7\times\mathbb F_2^4$ with $h_v=(v,1)$. The relations of the $h_v$ are the complements of Fano lines, i.e. the simplex code.
- $\tau_2=4$: one point from each petal of a Fano frame (4 points, no 3 collinear). So $L=5$.
- Two line complements share 2 petals, so $\mu=1$ and $U=6$.
- Restricting to the 12 points off one petal gives the three-4-petal configuration of §1, which also has $\chi=5$. So $5\le\chi(\Pi_7)\le6$.

**2.2 Veronese junk** ($t=15$, simplex $[15,4,8]$): $\tau_2=5$ (frame), $\mu=1$. So $5\le\chi\le7$ (route 36 §3.2).

**2.3 Full Veronese set $\mathrm{Ver}_{16}=\{(v,v^{(2)}):v\in\mathbb F_2^4\}$** ($t=16$).
- Its relation code is $\mathrm{RM}(2,4)^\perp=\mathrm{RM}(1,4)$, a $[16,5,8]$ code.
- $\tau_2=6$, witnessed by $Q=\{0,e_1,e_2,e_3,e_4,1^4\}$. The hyperplane $a\cdot x=b$ with $a\ne0$ contains $\lvert a\rvert+[\lvert a\rvert\text{ odd}]\in\{2,4\}$ points of $Q$ on its "1" side and $6$ minus that on its "0" side, both $\ge2$. So $L=5$.
- Two complementary affine hyperplanes are disjoint relations, so $\mu\ge2$ and $U\le6$.
- So $5\le\chi(\mathrm{Ver}_{16})\le6$. (The Veronese junk is $\mathrm{Ver}_{16}$ minus the origin.)

**2.4 Golay** ($t=24$, $[24,12,8]$, rate $1/2$). An independent set has $\le t-k=12$ points, so $L\le6$. A trio of disjoint octads gives $\mu\ge3$ and $U\le9$.

These four are the smallest dense $d\ge8$ configurations I found. None is decided by hand. §3 gives the strongest partial statement.

## 3. The tight-piece model: rate $\ge3/8$ for every $d\ge8$ configuration (Proved)

Recall route 36's junk slack lemma (§6.2): if every even relation has length $\ge8$, every cluster with $\le2$ terms satisfies $e_K\le2\lvert K\rvert+j_K$.

**Lemma 3.1 (the tight clusters).** Equality $e_K=2\lvert K\rvert+j_K$ holds only for:
- **L**: a line through two points of $P$ ($\lvert K\rvert=1$, $e=2$, $j=0$);
- **Pl**: a plane with 3 points of $P$ and one aux point ($\lvert K\rvert=1$, $e=3$, $j=1$);
- **E**: a two-term cluster on a 4-flat with $T$ = 5 points of $P$ plus one aux point ($e=5$, $j=1$). $T$ is an elliptic-quadric-type 6-set, so the aux point is the sum of the 5 points.
- **Q4**: a two-term cluster on a 3-flat with $T$ = 4 affinely independent points of $P$ ($e=4$, $j=0$). By (T3), any even subset of a 3-flat is a level set. It costs the same as two lines.

*Proof.* Go through the case table of route 36 §6.2.
- A single point has slack 1.
- Flats of dimension $\ge3$ have $2e<2+2^d$.
- For two-term clusters with $e\le4$, equality needs $\lvert T\rvert=2e-4\le e$, i.e. $e=\lvert T\rvert=4$ and no aux point. If the support is a plane, the 4 points form a length-4 relation, which is excluded. On a 3-flat this is type Q4. On a $d$-flat with $d\ge4$, $\lvert T\rvert\ge2^{d-2}\ge4$ with equality only for a $(d-2)$-flat, i.e. a plane again.
- $e=5$ needs $d=4$ and $\lvert T\rvert=6$.
- $e=6$ needs a level set of size 8 on a 5-flat, which is a 3-flat holding $\le4$ points of $P$: impossible.
- $e\ge7$ has positive slack.

Size-6 level sets on a 4-flat are elliptic-quadric zero sets, whose 6 points sum to 0 (route 4 Lemma 3.3). $\square$

**Theorem 3.2.** Let $P$ have all even relations of length $\ge8$ (arbitrary density). In every decomposition of a unit function on $P$ whose clusters are all of types L, Pl, E, Q4,
$$r\ \ge\ \tfrac38\,t .$$

*Proof.* Let $n_E,n_P,n_L,n_Q$ count the pieces. Then $r=2n_E+n_P+n_L+2n_Q$, and coverage gives $t\le5n_E+3n_P+2n_L+4n_Q$. Each aux point needs $\ge2$ nonzero pieces, since a single unit value cannot cancel.
- Two Pl pieces cannot share an aux point $x$. Otherwise $x=p_1+p_2+p_3=p_4+p_5+p_6$ gives an even relation of length $\le6$, or length 4 if a point is shared, or the two planes coincide.
- E and Pl pieces have exactly one aux point each; L and Q4 have none. So there are at most $(n_E+n_P)/2$ aux points, and each contains at most one Pl. Hence $n_P\le(n_E+n_P)/2$, i.e. $n_P\le n_E$.
- Then $r-\tfrac38t\ge\tfrac18n_E-\tfrac18n_P+\tfrac14n_L+\tfrac12n_Q\ge0$. $\square$

Equality holds exactly for E+Pl pairs sharing aux points and no lines: route 22's $\Xi_6$ blocks, i.e. the record tile.

**Corollary 3.3 (Proved).**
- $\chi(\Pi_7)\ge6$ within the tight-piece model ($\tfrac38\cdot14=5.25$).
- The Veronese junk at rank 5 (rate $1/3$) is impossible in that model. **Any configuration beating rate $3/8$, however dense its relation code, must use non-tight clusters:** clusters with slack, i.e. several aux points or dimension $\ge5$, or clusters of $\ge3$ terms on one flat.
- Dense relation codes alone do not help the E/Pl/L calculus. This extends route 22's Sketch 5.2 from "trees of pieces" to arbitrary configurations.

**3.4 Why non-tight pieces are constrained too (Sketch).** Say an aux point $x$ of a piece has **order** $m$ if $m$ is the least odd number with $x$ a sum of $m$ points of $P$ lying in that piece's support. Two pieces sharing $x$ with orders $m_1,m_2$ produce an even relation of length $\le m_1+m_2$. So $m_1+m_2\ge8$: at each aux point at most one sharing piece has order 3.
- Planes and 3-flats spanned by points of $P$ have only order-3 aux points. So 3-flat terms (4 points of $P$, 4 aux points, "rate $1/4$ if all aux were shared") can share aux points only with pieces of order $\ge5$.
- High-order aux points need higher-dimensional supports, which carry slack that grows like $2^{d-2}-\mathrm{cap}(d)$.

Turning this into an LP bound needs a count of high-order aux points per unit of slack. I did not finish it.

## 4. Verdict and consequence for $c^\ast$

**Undecided in general.** I found no dense $d\ge8$ configuration small enough to settle by hand. The smallest candidates, all with $L<U$, are:
- $\Pi_7$: 5 or 6;
- $\mathrm{Ver}_{16}$: 5 or 6;
- the Veronese junk: 5 to 7;
- Golay: at most 6 to 9.

Evidence that $\chi$ does **not** track $L$ in the dense regime:
1. In every decided graphic case with $L<U$, the truth exceeds $L$: $3K_3$, $K_{3,3}$, $K_7$ (§1).
2. Theorem 3.2: with the pieces that realise all known savings (E, Pl, L, Q4), rate $3/8$ is a hard floor, **independent of how dense the relation code is**. Breaking it needs slack pieces, which are the junk-level analogue of sieves. Their junk-of-junk is route 36 Cor 6.3, again self-similar.
3. For dense packings, $L\le\lceil(n+1)/2\rceil=O(\sqrt t)$. Tracking $L$ would mean junk rank $o(t)$, i.e. a sub-linear-in-size decomposition of a 6-uniform linear hypergraph tile. That is the weight-6 analogue of $c^\ast=0$.

**Consequences for $c^\ast$ (Proved as implications).**
- **(A) If $\chi$ tracks $L$ for some dense family** (junk rank $o(t)$ for $K_6$ designs $S(2,6,n)$ with $t=n(n-1)/30$ blocks), then $\chi(D^n_2)\le2t+o(t)=\tfrac{n^2}{15}(1+o(1))$ along admissible $n$. So $c^\ast\le1/15$, and the $K_6$ mechanism reaches $15/2$.
- **(B) If $\chi(\mathrm{junk})\ge\rho t$ uniformly over realisable packings**, then $K_6$-sieve tiles have $\mathrm{eff}\le15/(2+\rho)<15/2$, and by route 36 Thm 4.1 the whole sieve-packing class is capped strictly below $15/2$.
  - Tight pieces alone give $\rho=3/8$, the cap $120/19$.
  - The Veronese lower bound shows $\rho\le1/3$ would need that tile's junk to reach rank 5.
- Neither (A) nor (B) is proved. **Conjecture 38.1 (low–moderate confidence): (B) holds with $\rho\ge1/3$.** Then sieve packings satisfy $\mathrm{eff}\le45/7$, and $c^\ast\ge7/90$ for that class; this says nothing about $c^\ast$ globally.

## Summary

**Proved.**
1. **Decided small cases (§1).** Using route 9's values, $\chi$ is compared with the restriction bound $L$ and the disjoint-relation bound $U$:
   - $3K_3$ gives $L=3<\chi=U=4$;
   - $K_{3,3}$ gives $L=2<\chi=3<U=4$;
   - $K_7$ gives $L\le4<\chi\in\{5,6\}$;
   - $K_{2,m}$, $mK_3$ ($m$ even), $2K_3$, $K_4$ and three 4-petals have $L=\chi=U$.

   In the graphic world, heavy overlap never lets $\chi$ fall to $L$ when $L<U$.
2. **Dense $d\ge8$ test cases (§2).**
   - $\Pi_7$ (Fano petals, $[14,3,8]$): $5\le\chi\le6$.
   - $\mathrm{Ver}_{16}$ ($\mathrm{RM}(1,4)$, $\tau_2=6$ via $\{0,e_i,1^4\}$): $5\le\chi\le6$.
   - Veronese junk: $5\le\chi\le7$.
   - Golay: $L\le6$, $U\le9$.
3. **Tight-piece theorem (Lemma 3.1, Thm 3.2).**
   - With $d\ge8$, the only zero-slack clusters of size $\le2$ are lines, planes with one aux point, E-pieces (5 points plus one aux point on a 4-flat), and Q4 (4 points on a 3-flat).
   - Any decomposition built from these has $r\ge3t/8$, **for arbitrarily dense relation codes**, since two planes can never share an aux point. Equality is the record's $\Xi_6$ blocks.
   - So beating $3/8$ (e.g. Veronese rank 5) needs slack pieces. The order constraint $m_1+m_2\ge8$ on shared aux points is a Sketch.
4. **Consequences for $c^\ast$.** Junk tracking $L$ in some dense family would give $c^\ast\le1/15$. A uniform $\chi\ge\rho t$ caps the sieve class at $15/(2+\rho)$.

**Open.** The exact values for $\Pi_7$, $\mathrm{Ver}_{16}$ and the Veronese junk. Each would decide whether slack pieces can beat $3/8$. Route 22 is working the Veronese construction side.

**Conjecture 38.1** (low–moderate confidence): uniform $\rho\ge1/3$. So the $K_6$-sieve mechanism would be capped at $45/7$, strictly below $15/2$.

---

# Part 2: attacking $\chi(\Pi_7)$ and $\chi(\mathrm{Ver}_{16})$

`44-veronese.md` did not exist when I checked, so there was nothing to coordinate against yet. Everything below is written to be reusable by route 44.

## 5. The generic slack pieces (Proved)

**Lemma 5.1 (the $S_m$ pieces).** Let $P$ have all even relations of length $\ge8$, and let $p_0,\dots,p_{m-1}\in P$ with $m\le7$. Then:
- they are affinely independent;
- $F=\mathrm{aff}(p_0,\dots,p_{m-1})$ meets $P$ in exactly these $m$ points, since another point would be an odd sum of $\le m$ of them, giving an even relation of length $\le m+1\le8$, and length 8 would need $m=7$ with all seven used.

Use affine coordinates $p_0=0$, $p_i=e_i$ on $F\cong\mathbb F_2^{m-1}$, and let $e_2(x)=\binom{\lvert x\rvert}2\bmod2$. Then $\tfrac12(\mathbf 1_F+(-1)^{e_2}\mathbf 1_F)$ is the indicator of $T=\{\lvert x\rvert\equiv0,1\ (4)\}$. It contains the $m$ points of $P$ (weights $0,1$), and every other point of $T$ has weight $\ge4$, i.e. it is an affine sum of $\ge5$ of the $p_i$ (**order $\ge5$**).
- $S_5=E$: $T$ = 5 points plus 1 aux point.
- $S_6$ (on a 5-flat): 6 points plus 6 aux points, the "sums of the other five".
- $S_7$ (on a 6-flat): 7 points plus 21 aux points.

(For $m=7$ the 7th-point caveat is vacuous, since a relation of length 8 would need 8 points.)

The surplus $e_K-2\lvert K\rvert$ is $1,2,3$ for $S_5,S_6,S_7$, against $6,21$ aux points for $S_6,S_7$.

**Why they matter.** All their aux points have order $\ge5$, so they may share aux points with planes (order 3) and with each other, subject to the codeword condition: two representations of a shared aux point differ by an even relation. For $\mathrm{Ver}_{16}$ that relation must be an affine hyperplane of $\mathbb F_2^4$ (weight 8) or everything (weight 16). For $\Pi_7$ it must be a line complement (weight 8).

**Lemma 5.2 (two $S_6$ pieces cannot pair up; Proved).** Take $S_6$ pieces on disjoint 6-sets $A,B$. The aux points of $A$ are $\sigma_A+p$ ($p\in A$), those of $B$ are $\sigma_B+q$. A coincidence means $p+q=\sigma_A+\sigma_B$. Two coincidences $p+q=p'+q'$ would give a length-4 relation. So **at most one** aux point is shared. The 12 aux points of two $S_6$'s therefore need $\ge11$ distinct partners elsewhere. The same argument shows that a family of pieces whose aux sets are pairwise translates can share at most one point per pair.

## 6. The killing lemma and the good restrictions (Proved)

**Lemma 6.1 (killing).** Let $\sum_{l\le r}t_l=\psi$. Suppose a term's support $A_l$ lies in an affine hyperplane $H'$, and $H$ is the complementary coset. Then $t_l\vert_H=0$, so $\chi(\psi\vert_H)\le r-1$. Hence **in a decomposition with $r=\chi(\psi)$, for every term $l$ and every affine hyperplane $H'\supseteq A_l$, $\chi(\psi\vert_{\text{complement of }H'})\le r-1$.**

To prove $\chi\ge6$ it therefore suffices to show that every rank-5 decomposition has a term lying in a **good** hyperplane, i.e. one whose complementary trace has rank $\ge5$.

**Good hyperplanes for $\mathrm{Ver}_{16}$ (Proved).** Affine functions $f$ on $\mathbb F_2^{10}$ pull back to quadratic polynomials $q_f=f\circ\nu$ on $\mathbb F_2^4$, and this is a bijection mod constants because $\mathrm{RM}(2,4)$ has dimension 11. The trace of $\{f=c\}$ is $\nu(\{q_f=c\})$. Level sets of quadrics on $\mathbb F_2^4$ have sizes $4,6,8,10,12$. For the complement $Z=\{q_f=c+1\}$:
- $\lvert Z\rvert=12$: the complement of a 2-flat. Its relation code is $[12,2,8]$ (three 4-petals), so $\chi=5$ (§1).
- $\lvert Z\rvert=10$: the complement of an elliptic 6-set, which affinely spans $\mathbb F_2^4$. No affine hyperplane fits inside $Z$, so $\nu(Z)$ is affinely independent and $\chi=5$.
- $\lvert Z\rvert\le8$: $\chi\le4$.

So **$H'$ is good iff its trace on $\mathrm{Ver}_{16}$ is a 2-flat (4 points) or an elliptic 6-set.**

**Good hyperplanes for $\Pi_7$ (Proved).** Affine functions correspond to $w\in R^\perp=\{w:\lambda_w\in\text{Hamming }[7,4]\}$ with $\lambda_w(v)=w_{a_v}+w_{b_v}$. The trace of $\{\phi_w=1\}$ is $\mathrm{supp}\,w$. The complementary trace has rank $\ge5$ exactly when $\mathrm{supp}\,w$ is one of:
- (i) a whole petal (the residual is $[12,2,8]$, $\chi=5$);
- (ii) one point from each petal of a Fano line (residual of 11 points with a single relation, $\chi=\lceil11/2\rceil-1=5$);
- (iii) one point from each petal of a line complement (residual of 10 points, no relation, $\chi=5$).

All other $w$ leave $\le10$ points with a relation, or fewer points, so rank $\le4$.

**Corollary 6.2 (constraints on a rank-5 decomposition of $\Pi_7$; Proved).** Call a term *$P$-generated* if $A_l=\mathrm{aff}(S_l)$ with $S_l=A_l\cap P$. For such a term, $\phi_w\equiv1$ on $A_l$ iff $S_l\subseteq\mathrm{supp}\,w$. Any $\le3$ petals lie in a line or a line complement: a non-collinear triple together with the third diagonal point is a line complement. Hence **every $P$-generated term of a rank-5 decomposition has $S_l$ containing a full petal plus another point, or meeting $\ge4$ petals, and not exactly a line complement's transversal if it meets exactly 4.** In particular $\lvert S_l\rvert\ge3$ for all $P$-generated terms, so there are no lines, points or small planes.

**Corollary 6.3 (the same for $\mathrm{Ver}_{16}$; Proved).** A $\mathrm{Ver}$-generated term with $S_l$ inside a 2-flat of $\mathbb F_2^4$, or inside an elliptic 6-set, is killable. So in a rank-5 decomposition every $\mathrm{Ver}$-generated term has $S_l$ in no 2-flat and no elliptic quadric. In particular $\lvert S_l\rvert\ge3$, and every 3- or 4-point $S_l$ must avoid all elliptic quadrics.
- Every 3-set of $\mathbb F_2^4$ lies in a 2-flat. So $\lvert S_l\rvert\ge4$, and a 4-set $S_l$ must be affinely independent (not a 2-flat).
- **Open:** whether every affinely independent 4-set lies in some elliptic quadric. I believe so by counting ($448\cdot\binom64$ incidences against $\binom{16}4-140$ independent 4-sets, with $AGL_4(2)$ transitive on independent 4-sets). Transitivity holds because an affinely independent 4-set is an affine frame of a 3-flat, and $AGL_4(2)$ is transitive on those. So **the claim reduces to exhibiting one elliptic quadric through one independent 4-set, which does exist:** route 4's quadric $\{0000,1000,0100,1110,1101,1111\}$ contains the independent set $\{0000,1000,0100,1101\}$. **Hence (Proved) every $\mathrm{Ver}$-generated term has $\lvert S_l\rvert\ge5$ in a rank-5 decomposition of $\mathrm{Ver}_{16}$.**
- The same transitivity argument applies to 5-sets. Affinely spanning 5-sets form one $AGL_4(2)$-orbit (affine bases), and route 4's quadric contains the basis $\{0000,1000,0100,1110,1101\}$ (differences $1000,0100,1110,1101$ are independent). So spanning 5-sets are killable too. The non-spanning 5-sets lie in a 3-flat, i.e. 5 of its 8 points. **So every $\mathrm{Ver}$-generated term has $S_l$ either a 5-subset of a 3-flat, or of size $\ge6$ and not an elliptic quadric.**

## 7. Where this leaves the two tests

**What is proved.** In a rank-5 decomposition of $\mathrm{Ver}_{16}$, every $\mathrm{Ver}$-generated term carries $\ge5$ points. Five terms cover $\ge16$ incidences, so either all terms are $\mathrm{Ver}$-generated with about 5 points each and aux points everywhere, or some terms have supports that are not $\mathrm{Ver}$-generated (extra directions). The aux accounting of Part 1 applies to the first case:
- a single-term $\mathrm{Ver}$-generated flat with $\ge5$ points has $\ge11$ aux points;
- a two-term cluster has surplus $\le3$ unless it is on a $\ge6$-flat.

**What is not proved.** A complete exclusion needs:
- (a) the killing argument for non-generated supports: extra directions shrink the set of hyperplanes through $A_l$;
- (b) a count showing that 5 terms with $\ge5$ points each cannot cancel their $\ge5\cdot11/2$ aux incidences.

I believe (b) is a finite, doable case analysis via Lemma 5.2's translate obstruction, but I have not finished it. For $\Pi_7$, Cor 6.2 gives the analogous reduction, weaker because petals allow $\lvert S_l\rvert=3$ (full petal plus one point).

**No rank-5 construction was found.** Every attempt ($S_6$/$S_7$ pieces plus planes, E plus remainder, petal-generated 3-flats) either:
- leaves $\ge11$ unshared aux points (Lemma 5.2), or
- reduces to a known rank-6 decomposition (E+Pl on one hyperplane plus $\Xi_6$ on its complement), or
- produces a remainder isomorphic to a translate of $\mathrm{Ver}_{16}$ (the petal 3-flats: their aux set is $s+\mathrm{Ver}_{16}$).

**Status:** $\chi(\Pi_7),\chi(\mathrm{Ver}_{16})\in\{5,6\}$, both undecided. I lean to 6 (moderate confidence), which would support Conjecture 38.1.

## Summary 2

**Proved.**
1. **Generic slack pieces $S_m$ (Lemma 5.1).** For any $m\le7$ points of a configuration with all relations of length $\ge8$, the $e_2$-sieve on their affine hull covers exactly those points plus aux points of order $\ge5$: $S_5=E$ (1 aux), $S_6$ (6 aux, surplus 2), $S_7$ (21 aux, surplus 3). These are the natural candidates for beating rate $3/8$, and they are shared with route 44.
2. **Translate obstruction (Lemma 5.2).** Two $S_6$ pieces on disjoint sets share at most one aux point. More generally, pieces whose aux sets are translates of each other pair up at most once.
3. **Killing lemma plus good restrictions (§6).**
   - For $\mathrm{Ver}_{16}$, a hyperplane is good iff its trace is a 2-flat or an elliptic 6-set: the residuals ($[12,2,8]$ petals, or 10 independent points) have rank 5.
   - For $\Pi_7$, the good traces are a petal, a line transversal, or a line-complement transversal.
   - A rank-5 decomposition can contain no term inside a good hyperplane.
4. **Consequences.**
   - In a rank-5 decomposition of $\mathrm{Ver}_{16}$, every $\mathrm{Ver}$-generated term carries $\ge5$ points, and exactly 5 only if they lie in a 3-flat of $\mathbb F_2^4$. The proof uses $AGL_4(2)$-transitivity on affine frames and bases, plus route 4's elliptic quadric.
   - For $\Pi_7$, every $P$-generated term meets $\ge4$ petals, or contains a full petal plus a point.

**Not decided.** $\chi(\Pi_7)$ and $\chi(\mathrm{Ver}_{16})$ remain in $\{5,6\}$. The remaining gaps are:
- terms with non-generated supports;
- the final aux-cancellation count.

No rank-5 construction exists among $S_m$/E/Pl/L pieces without heavy aux sharing, and Lemma 5.2 limits that sharing. **Lean: both equal 6** (moderate confidence). That would make Conjecture 38.1 ($\rho\ge1/3$) more plausible and keep the $K_6$ mechanism below $15/2$.

---

# Part 3: gaps (a) and (b) for $\mathrm{Ver}_{16}$

## 8. Killability in coding language (Proved)

Write $\nu(v)=(v,v^{(2)})$ and $V=\nu(\mathbb F_2^4)\subseteq\mathbb F_2^{10}$. For a linear functional $\lambda$ on $\mathbb F_2^{10}$ put $q_\lambda:=\lambda\circ\nu$, a quadratic polynomial with $q_\lambda(0)=0$. The map $\lambda\mapsto q_\lambda$ is a bijection onto such polynomials, since $V$ spans.

For a term with support $A$ (dimension $a$) let $L_A=\{\lambda:\lambda\vert_{\mathrm{dir}A}=0\}$, of dimension $10-a$, and
$$C_A:=\{p_\lambda:=q_\lambda+\lambda(A):\lambda\in L_A\}\subseteq\mathrm{RM}(2,4).$$
Then:
- **(i)** $A=\bigcap_{\lambda\in L_A}\{\lambda=\lambda(A)\}$, so $S_A:=\nu^{-1}(A\cap V)=Z(C_A)$, the common zero set.
- **(ii)** The hyperplanes $H'\supseteq A$ correspond to the nonzero $p\in C_A$, and the trace of $H'$ on $V$ is $\nu(Z(p))$. By §6, $H'$ is good iff $\lvert Z(p)\rvert\in\{4,6\}$, iff $\mathrm{wt}(p)\in\{12,10\}$.

So **a term is unkillable iff every word of $C_A$ has weight $\le8$.**

**Lemma 8.1 (every unkillable term meets $V$).** If all nonzero words of a $k$-dimensional $C$ have weight $\le8$, then
$$\lvert Z(C)\rvert=16-2^{1-k}\sum_{c\ne0}\mathrm{wt}(c)\ \ge\ 16-2^{1-k}\cdot8(2^k-1)=2^{4-k}>0 .$$
*Consequence:* **in a rank-5 decomposition every term contains a point of $V$.** Pure cancellation terms are always killable.

**Lemma 8.2 (line terms are killable).** A term supported on a line $\{\nu(v_0),x\}$ with $x\notin V$ is killable.

*Proof.* Here $C_A$ is a hyperplane of $W_0=\{p\in\mathrm{RM}(2,4):p(v_0)=0\}$ (dimension 10). By $AGL_4(2)$ we may take $v_0=0$. Take the elliptic 6-sets
- $Q_1=\{0000,1000,0100,1110,1101,1111\}$ (route 4), and
- $Q_2=\{0000,0010,0001,1100,1010,0101\}$ ($\Xi_4$ in the basis $0010,0001,1100,1010$).

They meet only in $0000$. The words $1+\mathbf 1_{Q_1}$, $1+\mathbf 1_{Q_2}$ and $\mathbf 1_{Q_1}+\mathbf 1_{Q_2}$ all lie in $W_0$, all have weight 10, and they sum to 0. A hyperplane $\ker\psi$ avoiding all three would need $\psi=1$ on each, contradicting additivity. $\square$

(The same trick needs two good sets meeting in $\le1$ point of $S$, so it only works for $\lvert S\rvert=1$ with one extra direction.)

**Proposition 8.3 (the strong form of gap (a) is False).** *Cylinder terms* $A=L\times\mathbb F_2^6$, with $L$ an affine flat of $\mathbb F_2^4$, are unkillable. For them $C_A$ consists of the affine functions of $v$ constant on $L$, all of weight 8, and $Z(C_A)=L$.
- In particular the 6-flat $\{v_0\}\times\mathbb F_2^6$ contains exactly one point of $V$ (and 63 aux points) and is unkillable.
- So killing alone cannot force $\lvert S_l\rvert\ge5$. The earlier "all generated terms have $\ge5$ points" (Cor 6.3) is correct only for generated terms.
- **Any proof of $\chi(\mathrm{Ver}_{16})\ge6$ must use cancellation (gap (b)), not killing alone.**

## 9. Toward gap (b): what the cylinders force (Sketch)

The 16 fibres $F_v=\{v\}\times\mathbb F_2^6$ partition $\mathbb F_2^{10}$, and each contains one point of $V$. So $\mathbf 1_V$ restricted to $F_v$ is $\delta_{\Phi(v)}$ on $\mathbb F_2^6$, and every term restricts to each fibre as a stabilizer state or 0. Hence
$$\text{for each }v:\qquad\delta_{\Phi(v)}=\sum_l t_l\vert_{F_v}.$$
This is a decomposition of a point in $\mathbb F_2^6$ by $\le5$ terms. It is trivially possible, so there is no contradiction fibrewise. The information is in how one term's traces on different fibres are linked. A term on $A$ with $A\cap F_v\ne\emptyset$ for $v\in L_A$ (the projection of $A$) has fibre traces that are cosets of one subspace $K_A=\mathrm{dir}A\cap(0\times\mathbb F_2^6)$, with phases varying quadratically in $v$.

A promising route to (b) is a **fibre-rank count**. For each $v$, the terms whose fibre trace contains $\Phi(v)$, together with those that cancel the rest of the trace, form a "local decomposition". Then use that $\Phi$ is not affine on any 2-flat (§7 of Part 2) to show that one term cannot serve the points of 4 fibres of a 2-flat with a common kernel $K_A$ unless $\dim K_A\ge2$, which forces aux points. I have not completed this.

**Status after Part 3.** $\chi(\mathrm{Ver}_{16})\in\{5,6\}$ and $\chi(\Pi_7)\in\{5,6\}$, still undecided. Proved constraints on a rank-5 decomposition of $\mathrm{Ver}_{16}$:
- every term meets $V$;
- no term is a line through a point of $V$;
- generated terms carry $\ge5$ points (Part 2);
- unkillable terms are exactly those whose $C_A$ has all weights $\le8$, which includes the cylinders.

The gap (b) count must handle cylinder-type terms, and Lemma 8.1's bound $\lvert S\rvert\ge2^{a-6}$ shows that high-dimensional cylinders carry many points. **I did not reach $\Pi_7$ in this part.**

## Summary 3

**Proved.**
1. **Coding form of killability (§8).** A term on $A$ is unkillable iff the code $C_A\subseteq\mathrm{RM}(2,4)$ of affine functions constant on $A$ (pulled back by $\nu$) has all weights $\le8$. Its trace on $V$ is the common zero set $Z(C_A)$.
2. **Lemma 8.1.** Unkillable terms have $\lvert S\rvert\ge2^{4-\dim C_A}>0$. So every term of a rank-5 decomposition of $\mathrm{Ver}_{16}$ contains a point of $V$.
3. **Lemma 8.2.** Line terms through a point of $V$ are killable, via two elliptic quadrics meeting in one point: an odd 3-term relation among weight-10 words.
4. **Prop 8.3 (negative).** Cylinder terms $L\times\mathbb F_2^6$ are unkillable, e.g. a 6-flat meeting $V$ in one point. So gap (a) in the strong form "$\lvert S_l\rvert\ge5$ for all terms" is **False**. Killing arguments alone cannot prove $\chi\ge6$; the missing step is a global cancellation count (gap (b)).

**Sketch.** Fibre decomposition: $\mathbb F_2^{10}=\bigsqcup_vF_v$ with one point of $V$ per fibre. A fibre-rank count exploiting that $\Phi$ is non-affine on every 2-flat is the most promising route to (b).

**Not done.** Gap (b) for $\mathrm{Ver}_{16}$; everything for $\Pi_7$. Both ranks remain in $\{5,6\}$. My lean towards 6 is unchanged but weaker: the cylinders show that rank-5 obstructions are subtler than expected.
