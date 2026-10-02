# Route 36: lower bounds for junk rank in terms of the relation code

Pure reasoning, no computation, no Bash. Labels: **Proved** / **Sketch** / **Conjecture** / **False**.

Notation follows route 22 Entry 1.
- $P=\{p_1,\dots,p_t\}\subseteq\mathbb F_2^N$ are distinct points.
- $R\subseteq\mathbb F_2^t$ is the **even** (affine) relation code: $c\in R$ iff $\lvert c\rvert$ is even and $\sum_ic_ip_i=0$. Put $k=\dim R$.
- A **unit function on $P$** is $\psi=\sum_iu_i\delta_{p_i}$ with all $u_i\in U=\{\pm1,\pm i\}$. Junk $-\sum\delta_{p}$, and junk plus fresh edges, are of this type.

## Plan
1. The restriction bound: closed independent sets and a 2-fold blocking number $\tau_2(R)$.
2. $k+1\le\tau_2\le2k$, which gives $\chi\ge\lceil t/2\rceil-k$. Exactness for codes spanned by disjoint words.
3. Examples: $\Xi_m$, the record tile, the Veronese junk of $PG(3,2)$ (new lower bound $5$), and $D^n_2$ as a sanity check.
4. Combination with the slack lemma: an efficiency inequality for the whole sieve-packing class.
5. Limits of the method.

## 1. The restriction bound (Proved)

For $K\subseteq[t]$ write $P_K=\{p_i:i\in K\}$ and $Q=[t]\setminus K$.

**Lemma 1.1 (affine closure).** $p_j\in\mathrm{aff}(P_K)$ for $j\notin K$ iff some $c\in R$ has $j\in c\subseteq K\cup\{j\}$.

*Proof.* $p_j\in\mathrm{aff}(P_K)$ iff $p_j=\sum_{i\in S}p_i$ for some $S\subseteq K$ of odd size, iff $c=S\cup\{j\}$ is an even relation. $\square$

**Definition.** $K$ is **closed** if $P\cap\mathrm{aff}(P_K)=P_K$, and **independent** if no nonzero $c\in R$ satisfies $c\subseteq K$. By Lemma 1.1, $K$ is closed and independent iff
$$\lvert c\cap Q\rvert\ge2\qquad\text{for every nonzero }c\in R .$$
Let $\tau_2(R)$ be the least $\lvert Q\rvert$ with this property: the **2-fold blocking number** of $R$.

**Theorem 1.2.** For every unit function $\psi$ on $P$,
$$\chi(\psi)\ \ge\ \Big\lceil\frac{t-\tau_2(R)}2\Big\rceil .$$

*Proof.* Take $Q$ optimal, $K=[t]\setminus Q$, and $F=\mathrm{aff}(P_K)$.
- Restricting to a flat does not increase stabilizer rank, since restrictions of stabilizer states are stabilizer states or $0$.
- Since $K$ is closed, $\psi\vert_F=\sum_{i\in K}u_i\delta_{p_i}$.
- Since $K$ is independent, the points $P_K$ are affinely independent.
- On affinely independent points every $U$-pattern is a stabilizer phase: multiply by $i^{\mathrm{lift}(\phi_1)}(-1)^{\phi_2}$ with $\phi_1,\phi_2$ affine functionals; $i^{\mathrm{lift}(\phi)}$ is a stabilizer phase because $\mathrm{lift}(a\oplus b)=a+b-2ab$.
- An affine injection then identifies $\psi\vert_F$ with $W_{\lvert K\rvert}$ up to a Clifford, and $\chi(W_m)=\lceil m/2\rceil$ (round 3-W theorem). $\square$

*Remark.* Only coverage-type information about $R$ enters, and signs are irrelevant. The bound depends on $R$ alone, as it must by route 22's Lemma 1.1(c).

## 2. Bounds on $\tau_2$; the $g=\dim R$ theorem

**Lemma 2.1 (Proved).** If $R\ne0$, then $k+1\le\tau_2(R)\le2k$. More precisely, $\tau_2\le k+h$, where for some information set $I$ with systematic basis $c_i$ ($c_i\cap I=\{i\}$), $h$ is the least size of a set meeting every $c_i\setminus I$.

*Proof.*
- Lower bound. If every nonzero word meets $Q$, then projection $R\to\mathbb F_2^Q$ is injective. If it meets $Q$ twice, the image is a $[\lvert Q\rvert,k,\ge2]$ code, so $\lvert Q\rvert\ge k+1$.
- Upper bound. Take $Q=I\cup Y$, with $Y$ meeting every $c_i\setminus I$; these sets are nonempty since $\lvert c_i\rvert\ge2$. A nonzero word $c$ has $c\cap I\ne\emptyset$ because $I$ is an information set. If $\lvert c\cap I\rvert\ge2$ we are done. Otherwise $c=c_i$ for the unique $i$ with $c\cap I=\{i\}$, since the projection onto $I$ is bijective, and then $c$ also meets $Y$. $h\le k$ gives $2k$. $\square$

**Theorem 2.2 (junk rank vs. dimension of the relation code; Proved).** For every unit function $\psi$ on $t$ distinct points with even relation code of dimension $k$,
$$\chi(\psi)\ \ge\ \Big\lceil\frac t2\Big\rceil-k .$$
So $g(R)=\dim R$ works, and in fact $g(R)=\tau_2(R)/2\in[\tfrac{k+1}2,k]$.

**Theorem 2.3 (exactness for disjoint relations; Proved).** Suppose $R$ is spanned by pairwise disjoint words $c_1,\dots,c_k$ (each of even length $\ge4$). Then
$$\chi(\mathbf 1_P)=\Big\lceil\frac t2\Big\rceil-k,$$
and the same holds for every $\pm1$-valued function on $P$. For general unit ($\pm i$) values, only the lower bound is claimed.

*Proof.*
- Lower bound: $\tau_2\le2k$ (two points from each $c_j$ suffice; any nonzero word is a union of some of the $c_j$).
- Upper bound: $\mathbf 1_P=\sum_j\mathbf 1_{P_{c_j}}+\mathbf 1_{P_{\rm rest}}$.
  - $P_{c_j}$ has the single relation $c_j$, so it is an affine $\Xi_{\lvert c_j\rvert-2}$ of rank $\lvert c_j\rvert/2-1$ (route 22 Thm 3.1, which also covers all sign patterns).
  - $P_{\rm rest}$ is affinely independent, of rank $\lceil\lvert{\rm rest}\rvert/2\rceil$.
  - The sum is $\lceil t/2\rceil-k$. $\square$

This makes rigorous, for all decompositions and not only for E/P/line pieces, route 22's Entry 7.2(c) and Sketch 5.2.

**Corollary 2.4 (Proved).** If the even relation code of a junk set is spanned by disjoint words of length $\ge L$, the junk costs at least $(\tfrac12-\tfrac1L)$ terms per point. For $K_6$ packings ($L\ge8$) this is $\ge3/8$ per point, so such packings have efficiency $\le15/(2+3/8)=120/19$. **Route 22's record is optimal among $K_6$ packings whose relation code has disjoint generators.** Here "efficiency" means within the class of sieve pairs plus junk correction, without fresh edges. §4 adds fresh edges.

## 3. Examples

**3.1 $\Xi_m$ and the record tile (Proved).** One relation of length $t$: $\tau_2=2$, so $\chi\ge t/2-1$. This is route 22's lower bound, and it is exact. For $L(K_{2,2,2,2})$: $t=8$, $\chi(g)=3$.

**3.2 The Veronese junk of $PG(3,2)$ minus a spread: $\chi\ge5$ (Proved, given that $R$ is the simplex code as in route 22 Entry 6.3).**
- $t=15$ (points of $PG(3,2)$), and $R$ is the simplex code $[15,4,8]$, whose nonzero words are the complements of the 15 planes.
- Take $Q$ to be a frame: 5 points, no 4 coplanar. Every plane contains at most 3 of them, so every plane complement contains at least 2 points of $Q$. Hence $\tau_2\le5$. Also $\tau_2\ge k+1=5$, so $\tau_2=5$.
- Theorem 1.2 gives $\chi\ge\lceil10/2\rceil=5$.

Concretely: restricting to the affine hull of the 10 non-frame points leaves an affine $W_{10}$. Hence:
- **Route 22's hoped-for rank 4 (efficiency $6.62$) is impossible.**
- Rank 5 would give $225/35=45/7\approx6.43$, the best this tile can do in the sieve class.
- The status is $5\le\chi\le7$.

If $R$ is larger than the simplex code, Lemma 2.1 still gives $\chi\ge\lceil15/2\rceil-\dim R$.

**3.3 General simplex junk (Proved).** For $\mathrm{PG}(m-1,2)$ with $R=$ simplex $[2^m-1,m,2^{m-1}]$, a frame of $m+1$ points gives $\tau_2=m+1$. So $\chi\ge\lceil(2^m-m-2)/2\rceil$ and the rate tends to $1/2$. Simplex-type junk is only interesting at $m=4$.

**3.4 Sanity check on $D^n_2$ (Proved).** $D^n_2=\Omega(\text{cycle code of }K_n)$, whose even part consists of the even-size Eulerian subgraphs.
- The spanning star $K_{1,n-1}$ is closed and independent. It contains no cycle. The only Eulerian subgraphs with one edge outside it are triangles, which are odd.
- So $\tau_2\le\binom n2-(n-1)$, and Theorem 1.2 gives $\chi(D^n_2)\ge\lceil(n-1)/2\rceil$: the classical linear bound.
- The bound is not tight in general. At $n=7$ the edges span a 6-flat, so $t-\tau_2\le7$ and the method gives at most $\lceil7/2\rceil=4$, while $\chi(D^7_2)\ge5$.

So the restriction bound is exact for sparse, disjoint relation codes, and weak when short relations (length 4 at $d=3$) are abundant.

## 4. Efficiency inequality for the sieve-packing class (Proved)

**Setting.** This is class $\mathcal S$ of route 4 Entry 11, with its correction left arbitrary: $\mathbf 1_E=\sum_{i\le s}\mathbf 1_{T_i}+\rho$.
- Each $T_i$ is a quadric level set on a flat, costing 2 terms.
- The $E_i=T_i\cap E$ are pairwise disjoint.
- $F=E\setminus\bigcup E_i$ is the set of fresh edges, $J_i=T_i\setminus E$ the junk sets, and $\rho=\mathbf 1_F-\sum_i\mathbf 1_{J_i}$.
- Assume the $J_i$ are pairwise disjoint and disjoint from $F$ (true for $K_6$ packings). Then $\rho$ is a $\pm1$ function on $P=F\sqcup\bigcup J_i$.

Let $R$ be the even relation code of $P$, $j=\sum\lvert J_i\rvert$, $f=\lvert F\rvert$, and $\sigma_i:=12+3\lvert J_i\rvert-e_i$. Then $\sigma_i\ge\sigma(T_i)\ge0$ by route 4's slack lemma: non-edges of weight 2 only increase $\sigma_i$. $\sigma_i=0$ only for the $K_6$ sieve.

**Theorem 4.1.** With $\mathrm{cost}=2s+\chi(\rho)$,
$$\lvert E\rvert-6\cdot\mathrm{cost}\ \le\ 3\,\tau_2(R)-2f-\sum_i\sigma_i\ \le\ 6\dim R-2f-\sum_i\sigma_i .$$

*Proof.* $\lvert E\rvert=\sum_ie_i+f=12s+3j-\sum\sigma_i+f$. By Theorem 1.2, $\chi(\rho)\ge(j+f-\tau_2)/2$, so $6\,\mathrm{cost}\ge12s+3j+3f-3\tau_2$. Subtract, then use Lemma 2.1. $\square$

**Reading.** Each independent even relation among the junk and fresh points buys at most 6 edges beyond efficiency 6. **The record tile attains this exactly:** $120-6\cdot19=6=3\tau_2$ with $\tau_2=2$, $f=0$, $\sigma=0$. So Theorem 4.1 is sharp.

**Corollary 4.2 (Proved).**
1. $\mathrm{eff}>6$ requires $3\tau_2(R)>2f+\sum\sigma_i$; in particular $R\ne0$. This recovers route 4's cap-6 statement for affinely independent junk, now with fresh edges allowed.
2. $\mathrm{eff}\ge6+\epsilon$ requires $\dim R\ge\epsilon\cdot\mathrm{cost}/6\ge\epsilon s/3$. The relation code must have dimension linear in the number of blocks.
3. For $K_6$ packings without fresh edges, $\mathrm{eff}\le\dfrac{30s}{5s-\tau_2(R)}$. So:
   - beating $120/19$ needs $\tau_2>s/4$, hence $\dim R>s/8$;
   - reaching efficiency 7 needs $\tau_2\ge5s/7$, hence $\dim R\ge5s/14$;
   - the class ceiling $15/2$ corresponds to $\tau_2\to s$.
4. For the $PG(3,2)$-minus-spread tile ($s=15$, $\tau_2=5$), $\mathrm{eff}\le45/7$. For line graphs of 6-regular graphs ($\tau_2=2$), $\mathrm{eff}\le30h/(5h-2)$, which is exact (route 22's 5.1 is now a theorem for all decompositions of the junk).

**Link to route 26.** Theorem 4.1 is the $\mathcal S$-class instance of route 26's Theorem 7.1. There the excess was bounded by $3j_K$ per cluster. Here the rank of the whole correction is bounded below, and the excess collapses to $3\tau_2(R)$.

## 5. Limits of the method, and the open question

**Proposition 5.1 (the ceiling of restriction bounds; Proved).** $t-\tau_2(R)\le\dim\mathrm{aff}(P)+1=t-k$, since an independent set is affinely independent. So Theorem 1.2 never gives more than $\lceil(\dim\mathrm{aff}P+1)/2\rceil$.

For a dense $K_6$ packing on $n$ vertices ($s\approx n^2/30$ junk points in $\mathbb F_2^n$), $k\ge s-n-1$ and $\tau_2\ge k+1$. The bound is then $\le(n+1)/2$, which is useless there, exactly as for $D^n_2$ itself (3.4). Theorem 4.1 therefore caps the sieve mechanism per tile, not asymptotically for dense packings. That is enough for any fixed tile used in a Wilson-type design, provided its junk is affinely spread ($k$ small compared with $s$).

**Question 5.2 (the dichotomy).** For even relation codes of minimum distance $\ge8$, is $\chi(\Omega(R))=\lceil(t-\tau_2(R))/2\rceil$?
- It is exact for disjointly generated codes (Thm 2.3).
- It predicts $\chi=5$ for the Veronese junk.
- If it holds for dense codes, $K_6$-sieve tiles approach efficiency $15/2$ (route 22's Conj 22.B ceiling), since $\tau_2\approx k\approx s$.
- If it fails, some genuinely non-restriction lower bound is needed. That is the same obstacle as for $D^n_2$, where the analogous formula is already false at $n=7$.

I lean towards failure for dense codes (low confidence), by analogy with $D^7_2$. But $d\ge8$ removes the length-4 and length-6 relations that power the $D^n_2$ lower bounds.

**Test cases for route 22 (constructions).**
- Veronese junk: is $\chi=5$? That would be Question 5.2 at $m=4$.
- A 6-regular linear hypergraph with $\tau_2(R)>s/4$: this is the necessary condition to beat $120/19$ (Cor 4.2.3). The frame shows that the simplex code has $\tau_2/s=1/3>1/4$, so the Veronese tile passes the necessary condition.

## 6. The high-rate regime (after the coordinator's refocus)

Route 22's Thm 9.1 already contains the basic bound. Here the target is $\eta=\dim R\approx t$: dense packings, with column-weight-6, 4-cycle-free LDPC relation codes.

**6.1 Exact self-similarity (Proved, trivial).** For a $K_6$ packing $\mathcal B$ on $[n]$, the junk is $\sum_{B}\delta_{1_B}=\Psi_{\mathcal B}$, the **hypergraph tile** of the 6-uniform linear hypergraph $\mathcal B$ inside $\Lambda_6\subseteq\mathbb F_2^n$. So junk rank is to linear 6-uniform hypergraphs what $\chi(\Psi_G)$ is to graphs ($D^n_2=\Psi_{K_n}$). The relation code is $\ker N$, with $N$ the $n\times s$ incidence matrix.

**6.2 Junk slack lemma (Proved).** Let $P$ be a point set whose even relations all have length $\ge8$. Let $\psi$ be a unit function on $P$ and consider any decomposition of it. For a cluster $K$ (terms on one flat), let $e_K=\lvert T_K\cap P\rvert$ and $j_K=\lvert T_K\setminus P\rvert$, where $T_K$ is the nonzero set as in route 26. Every cluster with $\lvert K\rvert\le2$ satisfies
$$e_K\ \le\ 2\lvert K\rvert+j_K,$$
with equality for both pieces of route 22's $\Xi_6$ decomposition.

*Proof.* Let $\mathrm{cap}(d)$ be the largest subset of a $d$-flat with no even relation of length $\le6$. The vectors $(1,p)\in\mathbb F_2^{d+1}$ then have no dependency of size $\le7$, since dependencies have even size. So $\mathrm{cap}(d)=d+1$ for $d\le5$ (any $\le7$ such vectors are independent), $\mathrm{cap}(6)=8$, and for $d\ge7$ the Hamming bound gives $2^{d+1}\ge\sum_{i\le3}\binom{m}{i}$, e.g. $\mathrm{cap}(7)\le11$ and $\mathrm{cap}(8)\le14$. Up to 7 points of $P$ are affinely independent, so $e$ points of $P$ need a flat of dimension $\ge\min(e,7)-1$.
- $\lvert K\rvert=1$, a $d$-flat: $j=2^d-e$, and $2e\le2+2^d$ holds ($d\le1$ trivially; $d=2$: $e\le3$, since 4 points of $P$ in a plane would be a length-4 relation; $d\ge3$: $e\le\mathrm{cap}(d)$).
- $\lvert K\rvert=2$: we need $2e\le4+\lvert T\rvert$. For $e\le4$ use $\lvert T\rvert\ge e$. Otherwise, by route 26's Lemma 2.1, $\lvert T\rvert\ge2^{d-2}$, and on a 4-flat the level-set sizes are $4,6,8,10,12$ with the size-4 sets being planes.
  - $e=5$ forces $d\ge4$ and $\lvert T\rvert\ge6$ (a plane holds $\le3$ points of $P$): $10\le10$.
  - $e=6$ forces $d\ge5$ and $\lvert T\rvert\ge8$: $12\le12$.
  - $e=7$ forces $d\ge6$ and $\lvert T\rvert\ge16$: $14\le20$.
  - $e=8$ forces $d\ge6$: $16\le20$.
  - $e\ge9$ forces $d\ge7$: $2\,\mathrm{cap}(d)\le4+2^{d-2}$ ($22\le36$, $28\le68$, then increasing).
- Equality in $\Xi_6$: the sieve pair on the 4-flat has $T=\{0,e_1,\dots,e_4,r\}$, so $5=4+1$. The plane has $3=2+1$. $\square$

**Corollary 6.3 (Proved).** In any decomposition of a unit function on such a $P$ with all clusters of size $\le2$,
$$r\ \ge\ \frac{t-J_{\rm res}}2 ,$$
where $J_{\rm res}=\sum_Kj_K$ counts the residual (second-order) junk incidences. **Every term saved below $t/2$ costs two residual-junk incidences.** Each residual point lies in $\ge2$ nonzero sets and cancels there. This turns route 22's E/P "aux point" calculus into a theorem for all decompositions with clusters of size $\le2$.

**6.4 Why this does not give $\ge ct$, and the barrier (Proved / Sketch as marked).**
- *Proved:* the second-order junk is again a unit-type cancellation problem. The residual points must cancel among $\ge2$ clusters, and nothing bounds $J_{\rm res}$ by $t$. This is the same circularity as route 26 §3, one layer up (junk of junk).
- *Proved:* restriction bounds are capped at $\lceil(\dim\mathrm{aff}P+1)/2\rceil\le\lceil(n+1)/2\rceil$ (Prop 5.1). For a dense packing, $t\approx n^2/30$, so any bound $\chi(\mathrm{junk})\ge ct$ is a lower bound of order $(\dim)^2$ for an explicit configuration.
- *Sketch:* such a bound would therefore break the slope-$1/2$-in-dimension barrier that caps every current lower-bound technique (routes 2, 19, 21, 24, 27). The high-rate junk problem is at least as hard as the slope problem for $D^n_2$. By 6.1 it is literally the weight-6 analogue of $\chi(D^n_2)=\Omega(n^2)$.

**6.5 What a proof would give (conditional, Proved as an implication).** If $\chi(\mathrm{junk})\ge\rho\,t$ for every realisable $K_6$ packing, then Theorem 4.1's argument gives $\mathrm{eff}\le15/(2+\rho)$ for $K_6$-sieve tiles without fresh edges. Extending this to the whole class $\mathcal S$ (fresh edges, other sieves) would need the same bound $\chi(\rho)\ge\rho'(j+f)$ for the mixed configuration. I state only the $K_6$ case as proved.
Known values: $\rho\le3/8$ (the record); $\rho\ge1/3$ for the Veronese junk.

**Conjecture 6.6 (low confidence).** $\rho=\inf\chi(\mathrm{junk})/t\ge1/3$ over realisable packings. This would give sieve efficiency $\le45/7$.

## Summary

**Proved.**
1. **Restriction bound (Thm 1.2).** For any $\pm1$ or $\pm i$ valued function on $t$ points with even relation code $R$, $\chi\ge\lceil(t-\tau_2(R))/2\rceil$. Here $\tau_2$ is the least size of a set meeting every nonzero relation at least twice, which is exactly the complement of a closed, affinely independent subset (Lemma 1.1).
2. **$g=\dim R$ (Lemma 2.1, Thm 2.2).** $k+1\le\tau_2\le2k$, so $\chi\ge\lceil t/2\rceil-\dim R$.
3. **Exactness (Thm 2.3).** If $R$ is spanned by disjoint words, $\chi=\lceil t/2\rceil-\dim R$ exactly. So junk with relations of length $\ge L$ generated disjointly costs $\ge\tfrac12-\tfrac1L$ per point, and **$120/19$ is optimal for $K_6$ packings with disjointly generated relation codes** (Cor 2.4), for all decompositions of the junk.
4. **Veronese junk of $PG(3,2)$: $\chi\ge5$** (frame, $\tau_2=5$). Route 22's rank-4 hope ($6.62$) is impossible; that tile gives at most $45/7\approx6.43$.
5. **Efficiency inequality (Thm 4.1).** For sieve packings with disjoint junk and fresh points, $\lvert E\rvert-6\,\mathrm{cost}\le3\tau_2(R)-2f-\sum\sigma_i\le6\dim R-2f-\sum\sigma_i$. It is sharp at the record tile ($120-114=6$). Beating $120/19$ needs $\tau_2>s/4$; beating 6 by $\epsilon$ needs $\dim R\ge\epsilon s/3$.

6. **High-rate regime (§6).**
   - Junk equals the hypergraph tile of the 6-uniform linear hypergraph of blocks (exact self-similarity with $D_2$).
   - **Junk slack lemma:** $e_K\le2\lvert K\rvert+j_K$ for clusters of size $\le2$ when all relations have length $\ge8$, tight on $\Xi_6$. So $r\ge(t-J_{\rm res})/2$: each saved term costs two second-order junk incidences.
   - A bound $\ge ct$ for dense packings would be quadratic in dimension, i.e. it would break the slope-1/2 barrier. It is not proved.
   - Conditional: $\chi\ge\rho t$ gives $K_6$-sieve efficiency $\le15/(2+\rho)$.
   - Conjecture 6.6: $\rho\ge1/3$ (low confidence).

**Limits (Prop 5.1).** Restriction bounds never exceed $\lceil(\dim\mathrm{aff}P+1)/2\rceil$. So they cap fixed tiles with spread junk, but say nothing for dense packings (as for $D^n_2$).

**Open (Question 5.2).** Is $\chi(\Omega(R))=\lceil(t-\tau_2)/2\rceil$ for codes with $d\ge8$? It is exact in the disjoint case and predicts 5 for the Veronese junk. For dense codes it would push the $K_6$-sieve class to $15/2$.
