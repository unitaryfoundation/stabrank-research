# Referee check of route 5, Thm 7.1 ($\chi(\Psi_G)\le3\Rightarrow\lvert E\rvert\le16$)

Checked line by line against `05-rank3-tiles.md`, by hand, with no computation. Verdicts: **Correct** / **Gap-fixable** (fix given) / **Wrong**. Notation as in route 5: $\mathbf 1_E=\sum_lc_l\omega_l\mathbf 1_{A_l}$, $\omega_l$ with values in $U=\{\pm1,\pm i\}$, $B_{lm}=A_l\cap A_m$, $K=A_1\cap A_2\cap A_3$, $R_l$ the one-term region.

## §1 Counting lemmas

- **Lemma 1.1** ($d=v-c-[\text{all bipartite}]$). **Correct.** It agrees with my `09` Lemma 1.3.
- **Cor 1.2** ($M(d)$ and the bipartite bound when $0\notin F$). **Correct.** If $0\notin F$ then $0\notin\mathrm{aff}(H)$, so there is no odd cycle and $H$ is bipartite; the bound comes from superadditivity of $\lfloor v^2/4\rfloor$.
- **Cor 1.3** (3-flats: $\le6$ edges, with equality only for the hulls of $K_4$ and $K_{2,3}$, and the non-edge pairs as listed). **Correct.** I derived the same independently (`09` Lemma 4.2). I rechecked the $K_{2,3}$ non-edges $xabc$ and $yabc$.

## §2 Prop 2.1 (distinct supports at rank 2 give $\le8$ edges)

**Correct.** It agrees with my rank-2 structure lemma (`09` Lemma 4.1 / Thm 4.4). With distinct supports, $E=A_1\triangle A_2$ (or $A_2\setminus A_1$ when nested), and the only size patterns are $(4,4)$, $(6,2)$ and $\le6$, so the maximum is $8$ (two 4-cycles, $K_{2,4}$).
- Cosmetic: the statement says "$\le9$" and then proves "$\le8$". State $\le8$.
- The case "$\lvert E\rvert\le7$ when $B\subseteq E$" that route 5 inherits from the paper is in fact vacuous: on $B$ both terms are fourth roots of unity, and $u+v=1$ is impossible.

**Remark 2.2** (balanced quadrics; $K_{2,4}$ as a common-support tile). **Correct**, and it matches my own finding. Rechecked the formula.
- The $T$-part $e_a+\sum_j\beta_j(e_a+e_j)$ has weight $1+\lvert\beta\rvert$ when $\lvert\beta\rvert$ is even and weight $\lvert\beta\rvert$ when it is odd, so it has weight 1 iff $\lvert\beta\rvert\le1$.
- For $\beta\in\mathbb F_2^3$, $e_2(\beta)=\binom{\lvert\beta\rvert}2\bmod2$ is $0,0,1,1$ at $\lvert\beta\rvert=0,1,2,3$, so $e_2(\beta)=0$ iff $\lvert\beta\rvert\le1$.

The two conditions agree, so the identity $\mathbf 1_{K_{2,4}}=\tfrac12(\mathbf 1_A+(-1)^{e_2(\beta)}\mathbf 1_A)$ holds.

## §3 Structure lemmas

- **(S1)** **Correct.** The ratio is $\kappa i^{\ell}(-1)^q$, so its square is $\kappa^2(-1)^\ell$. If the ratio is $\pm1$-valued then $\ell$ is constant (otherwise two values would differ by $i$), and the ratio is $\pm(-1)^q$.
- **(S2)** **Correct.** A proper nonempty level set is the support of a nonzero word of $\mathrm{RM}(2,p)$ (namely $q$ or $q+1$). The minimum weight is $2^{p-2}$, attained only by $(p-2)$-flats.
- **(S3)** **Correct** (restriction kills the terms that miss $F$).

**Lemma 3.1(a).** **Correct.**

**Lemma 3.1(b)** (priority item). **Correct.** I went through each step.
1. A flat of dimension $\ge3$ is not contained in $\Lambda_2$, so $f$ has a zero on $F$. There $c_l\omega_l=-c_m\omega_m$, hence $c_m/c_l\in U$. Absorb the unit into $\omega_m$.
2. Now $f=c\,\omega_l(1+\rho)$ with $\rho\in U$ pointwise, and $\lvert1+\rho\rvert\in\{0,\sqrt2,2\}$ for $\rho\in\{-1,\pm i,1\}$. Every point with $\rho\ne-1$ has $f\ne0$, so it is an edge with $\lvert f\rvert=1$. Hence $F$ can contain points with $\rho=1$ or points with $\rho=\pm i$, but not both.
3. The $\pm i$ exclusion. If only $\rho\in\{-1,\pm i\}$ occur, then $E\cap F=\{\rho^2=-1\}$. Since $\rho^2$ is an affine character, this set is empty, a hyperplane coset, or all of $F$ (excluded, since there is a zero). A hyperplane coset of dimension $\ge3$ cannot lie in $\Lambda_2$. So the set is empty, i.e. $\rho\equiv-1$, which is again $\pm1$-valued. This is sound.
4. The case $\dim F\ge5$. A nonempty level set of size $8$ in a 5-flat would be a 3-flat, which cannot lie in $\Lambda_2$. The next possible size is $12$, which exceeds the rank-2 bound $10$. The rank-2 bound itself is now fully hand-proved (route 5's Prop 2.1 plus the paper's common-support theorem with Remark 2.2, or my `09` Thm 4.4). No circularity.

**Lemma 3.2.** **Correct.**
- A hyperplane $H\supseteq B_{lm}$ and a hyperplane $H'\supseteq B_{ln}$ that are not complementary always exist, unless both $B$'s are complementary hyperplanes or one of them is all of $A_l$. The reason: a flat of codimension $\ge2$ lies in $\ge3$ hyperplanes, only one of which can be the complement of $H$.
- $A_l\setminus(H\cup H')$ is then a flat of codimension $\le2$ inside $R_l\subseteq\Lambda_2$.
- For the "consequently" part: a flat covered by two proper subflats must be the union of two disjoint parallel hyperplanes, by counting points.

**Theorem 3.3** (common support; priority item). **Correct.**
- Restricting to $\mathrm{aff}(E)$ keeps three nonzero terms with a common support.
- On a piece $P$ (a common level set of the affine characters $\phi^2,\psi^2$), $\phi=a_P(-1)^{Q_2}$ with $a_P\in U$, because $\phi$ is $U$-valued and the exponent of $i$ is constant on $P$. The same holds for $\psi$.
- At most one zero sign pattern. Two zero patterns differing in $s$ only give $2c_2a_Ps=0$. Differing in both, adding the two equations gives $2c_1=0$. Both are excluded.
- Every piece has dimension $\ge3$, so it contains a zero and exactly one pattern $(s_0,t_0)$ vanishes. Every other point has $f\ne0$, hence $f=1$. So $E\cap P=\{s\ne s_0\}\cup\{t\ne t_0\}$ exactly, and each $L_j$ is a quadric level set inside $\Lambda_2$. For $p\ge5$ a nonempty one has $\ge12>10$ points or is a 3-flat, so it is empty.
- The modulus contradiction for $r=2$. When the linear parts of $\lambda,\mu$ are independent, all four pieces exist and each has dimension $d-2\ge3$, so each has a zero. On $P_{10}$, $\phi^2$ changes sign and $\psi^2$ does not, so one may take $a_{10}=ia$, $b_{10}=b$ (signs are absorbed into $s,t$). Subtracting the two zero equations gives $c_2a(s-is')=c_3b(t'-t)$. The left side is nonzero with modulus $\sqrt2\lvert c_2\rvert$, which forces $t'=-t$ and $\sqrt2\lvert c_2\rvert=2\lvert c_3\rvert$. Symmetrically, $\sqrt2\lvert c_3\rvert=2\lvert c_2\rvert$. Multiplying gives $2=4$. Contradiction. Sound.
- The case $r\le1$ with $d\ge6$, or $d=5,r=0$, gives $E=\emptyset$; $d=5,r=1$ gives $\le M(5)=15$. **Correct.**

Counterexample attempt: the $K_6$ sieve $+$ correction has three terms but distinct supports. A common-support candidate on $\mathrm{Even}(7)$ ($d=6$) would need a piece of dimension $\ge5$ carrying edges. The theorem forbids this, and I could not produce one: any such piece would contain a rank-2 common-support tile with $\ge12$ edges.

**Lemma 4.1.** **Correct.** All points of $B+w$ share the part $w_O$ of $w$ outside $S$. Here $w_O\ne0$ because the points are not in $A$, and $\lvert w_O\rvert\le2$. The case $\lvert w_O\rvert=1$ gives a flat of unit vectors, which has $\le2$ points.

## §4 A support of dimension $\ge5$

**Theorem 4.2 (type C).** **Correct.** Checked bullet by bullet.
- $A_1\subseteq A_m$ with $d_1$ maximal forces $A_1=A_m$, so "type C" is exactly $A_1=A_2$.
- $A_3\subsetneq A$. For $x\in A\setminus A_3$ there is an affine $\ell$ on $A$ with $\ell\vert_{A_3}=0$ and $\ell(x)=1$. Then $\{\ell=1\}$ is a two-term hyperplane through $x$. Fine.
- The main case $R_3\ne\emptyset$, $d=5$. The hyperplanes of $A$ missing $B$ also miss $A_3$ (since $A\cap A_3=B$), and they cover $A\setminus B$. On a hyperplane with $E\cap H=\emptyset$, Lemma 3.1(b)'s normalisation gives $\rho\equiv-1$, still $\pm1$. The ratio $c_2/c_1\in U$ is a global constant, so the normalisation is consistent across hyperplanes. Then $\rho^2$ is an affine character equal to $1$ off $B$ with $\lvert B\rvert\le4<16$, so $\rho^2\equiv1$.
- The identity $f=u\mathbf 1_T+\omega_3\mathbf 1_B$ and $E=T\triangle A_3$ is correct. On $B\cap T$, $u+\omega_3$ is a sum of two fourth roots of unity and never $1$.
- Size list. The level sets on $\mathbb F_2^5$ are $8,24$ (radical dimension $3$), $12,20$ (radical dimension $1$), $16$ (balanced), and $0,32$. Each subcase check holds:
  - $\lvert T\rvert=12$, $\lvert A_3\rvert=8$: $\lvert A_3\setminus(T\cap B)\rvert\le6$, so $\lvert T\cap B\rvert\ge2$.
  - $\lvert T\rvert=16$: the patterns $(\lvert A_3\rvert,\lvert T\cap B\rvert)$ with $\lvert E\rvert\ge17$ are $(4,1),(8,2),(8,3)$. The pattern $(8,1)$ is excluded by $M(3)$.
- The claim $\lvert E\cap A\rvert\ge14$ implies $A=\mathrm{Even}(S)$ holds: $A$ is the hull, since $M(4)=10<14$.
- $(4,1)$: the level set containing all of $K_6$ is unique, because two such sets differ in $\le2$ points, below the minimum weight $8$. It equals $K_6\cup\{1_S\}$. The matching argument then applies. **Correct.**
- $(8,2)$: correct via Cor 1.3.

**Lemma 4.3.** **Correct.**
- (a): the radical dimension is even in dimension 4, so the sizes are $6,10$ ($\rho=0$), $4,12$ ($\rho=2$), $8$ (balanced), $0,16$.
- (b): if $Q$ is constant on a 2-flat $y+L$, then $L$ is totally isotropic, hence Lagrangian. $Q\vert_L$ is linear, equal to $B(y_0,\cdot)$, so $Q$ is constant on exactly one coset of $L$ and balanced on the other three. The level set containing the flat therefore has $4+6=10$ points, and the 6-set contains no 2-flat. The hyperplane claim uses divisibility of $Q+c+1$ by $\ell+1$, which is valid.
- (d), (e), (f): recomputed.
  - (f): the odd class has $a(4-b)+(3-a)b$ edges. The values are $0,3,6$ for $a=0$, $b=0,1,2$, and $4,5,6$ for $a=1$. The 6/6 splits are as stated.

**Theorem 4.4 (type H; case list, priority item).** **Correct.**
- Reduction to the triangle configuration: all subcases check ($A_2=A_1$ or $A_2=A_3$ contradict $B_{12}=X$; $A_2=X$ forces $A_3=Y$).
- Constraints. $e_\bullet\in\{0,4,6,8,10\}$, with $\le8$ off $0$ (bipartite bound $9$, and $9$ is not a level-set size). Pairs sum to $\le15$ (a 5-flat), and to $\le12$ if the pair does not contain $0$.
- $e_X=10$: the other half of $\mathrm{Even}(S)$ is a 5-star, which contains no 2-flat, so $e_Y=0$. Correct.
- $e_X=8$: I add a step route 5 leaves implicit. Since $e_X+e_Y\le15$, $e_Y,e_Z\le6$. Then $\ge17$ needs one of them to be $6$, so the pair has $14$ edges and is $\mathrm{Even}(S)$. $X$ then has $\ge8$ edges, so $X=X_T$ with $\lvert T\rvert=1$ ($10$ edges; $\lvert T\rvert=2,3$ give $7,6$), and the other half is a 5-star. Correct.
- $e_X=6$: $\ge17$ needs $e_Y+e_Z\ge11$, i.e. $12$ edges in $Y\cup Z$ (sizes $4,6,8$). That is a $K_{3,4}$-hull split $4/8$ or $6/6$, excluded by 4.3(b),(f). Correct.
- $0\notin X\cup Y\cup Z$: with pairs $\le12$ and values $\le8$, the only triple with sum $\ge17$ is $(6,6,6)$. Correct.
- Completeness: the case "$0\in Y$ or $Z$" is covered by relabelling, and "$e_X\le4$" gives $\le4+12$.

**Cor 4.5.** **Correct.** By Lemma 3.2 a maximal support of dimension $\ge5$ is of type C or type H.

## §5 All supports of dimension $\le4$

**Prop 5.1.** Bullets 1–3 are **Correct**. The type list is complete: $R_l=\emptyset$ means C or H, so the possibilities are "some C", "all H", "1 free + 2 H", "2 free + 1 H" and "3 free".

Bullet 4 (two free terms, $A_3$ of type H) is **Gap-fixable**. The step "$\lvert\tau\rvert=1$ if anything is nonzero, so $\tau\in\{-1,e^{\pm2\pi i/3}\}$" is unjustified. Nothing forces $\lvert c_3\rvert=1$: at an edge we need $\omega_1(1+\tau)=1$, i.e. $1+\tau=\bar\omega_1\in U$, which allows $\tau\in\{-2,-1\pm i\}$.

**Fix.** On $B_{13}\cup B_{23}=A_3$, $\tau=c_3\omega_3/\omega_{1\text{ or }2}$ has constant modulus $\lvert c_3\rvert$. At a zero $\tau=-1$, so the modulus is $1$. At an edge, $\tau\in\{-2,-1\pm i\}$, so the modulus is $2$ or $\sqrt2$. Hence $A_3$ consists entirely of zeros or entirely of edges. That is route 5's dichotomy ("$A_3$ zeros, or $A_3\subseteq E$ with $d_3\le2$"), and the rest of the bullet goes through unchanged.
- The $e^{\pm2\pi i/3}$ values route 5 lists cannot occur at all: $1+\tau\in U$ with $\lvert\tau\rvert=1$ forces $\tau=-1$, i.e. a zero, not an edge. The only possibilities are the three moduli listed above.
- Conclusion unaffected: $\le8+8$ or $\le6+6+4$.

**Lemma 5.2.** **Correct.**
- The pattern list: $16-b_1-b_2+k\le10$ forces $(4,4,k\le2)$ or $(4,2,0)$; $k=4$ would mean $B_{lm}=B_{ln}$.
- The $K_5$-hull exclusion: the six non-edges $\{0,\bar p,\dots,\bar t\}$ contain no 2-flat. A 2-flat through $0$ adds $\bar p+\bar q=pq$, and four complements sum to $pq+rs\ne0$. Correct.
- The $\lvert R_l\rvert=9$ structure. For $K_5$ the point $K$ must be the unique edge in $B_{lm}\cup B_{ln}$. For $K_{3,3}$, $K$ is a non-edge; this is all that §6 uses, and uniqueness of the flats is not needed. Correct.

## §6 Three free terms

**Preliminaries.** **Correct.**
- $c_l=1$ comes from Lemma 3.2.
- Pair regions are zeros: a sum of two elements of $U$ is never $1$.
- $K\subseteq E$: in a sum of three elements of $U$, the quantity $\lvert\mathrm{Re}\rvert+\lvert\mathrm{Im}\rvert$ is odd (each element contributes exactly one unit), so the sum is nonzero, hence equals $1$.

**Lemma 6.1.** **Correct.**
- Disjoint flats $a+V_1$ and $b+V_3$ have $a-b\notin V_1+V_3$, so a separating functional exists.
- On $\{\lambda=1\}$ the two surviving supports are $A_1$ and $A_2'=A_2\cap\{\lambda=1\}$. They are distinct because $A_1\not\subseteq A_2$, $A_1$ being free. Prop 2.1 applies, including the nested and empty cases ($\le6$, resp. $A_1\subseteq E$).

**Lemma 6.2** (fibre counting; priority item). **Correct.** I rederived each step.
1. The image of $\rho$. With $B_{13}\ne\emptyset$ and $J=\mathrm{aff}(A_1\cup A_3)$, an affine function on $A_1$ vanishing on $B_{13}$ extends uniquely to one on $J$ vanishing on $A_3$. So the image is the 2-dimensional space of functions vanishing on the 2-flat $B_{13}$, and every fibre has size $2^{m-2}$.
2. The decomposition $E\cap\{\lambda=1\}=(E\cap C_i)\sqcup(R_2\cap\{\lambda=1\})$. It uses $R_3,K\subseteq A_3$, that pair regions are zeros, and that $E\cap A_1\cap\{\lambda=1\}\subseteq R_1$. All hold.
3. The per-functional bound $\le2$. It comes from Prop 2.1 when the supports differ ($\le8$), and is $0$ when $A_2\cap\{\lambda=1\}=C_i$.
4. The half-count $2^{m-3}$ for $x\notin J$. Evaluation at $x$ is a nonzero linear map on $\mathrm{ann}(J)$, so it is $1$ on exactly half of each fibre.
5. For $x\in J\setminus A_3$, exactly two of the three nonzero $\tilde\varphi$ equal $1$. They sum to $0$, and their common zero set is $A_3$ (the annihilator of the annihilator).
6. The final inequalities $a+2n_i\le4$ and $n_1+n_2\ge b$ are exact.

**Lemma 6.3.** **Correct.** The 4-cycle $acbd$ has directions $ab$, $cd$, $abcd$.

**Theorem 6.4** (case list; priority item). **Correct.**
- $K=\emptyset$, $\lvert R_1\rvert=8$. In the coordinates $P=\{\gamma=\varepsilon=0\}$, $P'=\{\beta=0,\varepsilon=1\}$:
  - The hyperplanes through $P'$ are $\{\beta=0\}$, $\{\varepsilon=1\}$, $\{\beta+\varepsilon=1\}$. Their complements meet $P$ in $2,4,2$ points, so $\lvert E\cap C\rvert=6,4,6$.
  - The hyperplanes through $P$ are $\{\gamma=0\}$, $\{\varepsilon=0\}$, $\{\gamma+\varepsilon=0\}$. Their complements meet $P'$ in $2,4,2$ points.
  - So Lemma 6.2 applies both ways and gives $8+4+4$. Correct.
- $K=\emptyset$, all $\lvert R_l\rvert\le6$. The structure of $\lvert R_l\rvert=6$ and $5$ is correct: in dimension 4 with a 3-dimensional $B$, the other $B$ lies in $C_l$ because $K=\emptyset$, and $\lvert R\rvert=5$ would need $\lvert B\rvert=3$. The "$d_1=d_2$" comparison is correct.
  - $d_1=d_2=4$: correct. With $d_3=4$ and both $B$'s of size $2$ we would get $\lvert R_3\rvert=12>10$, which is impossible.
  - $d_1=d_2=3$: the closing-triangle analysis is correct. I rechecked both $K_{2,3}$ sub-cases. With $n_{12}=uT_1$, the direction of $N_2$ is $uw$ or $vw$. For $uw$ with $w\in T_1$ one gets $n_{23}=uT_1+uw=T_1\setminus w$, of weight $2$: an edge, not a $K_{2,3}$ non-edge, so it is excluded. For $vw$ with $w\notin T_1$ the weight is $6$, also excluded. The two listed options remain, and each shares an edge with $A_1$.
  - The case $n=0$ is correct: $0$ is a non-edge only for the $K_4$ type, and then $A_1\cap A_2\supseteq\mathrm{Even}(T)$.
- $\lvert K\rvert=1$. Route 5 asserts that $d_l=4$ forces the $K_5$ case. I supply the reason.
  - If some $B_{lm}=S$ is a 3-flat, then $B_{ln}$ meets the hyperplane $S$ exactly in $K$, a single point. So $B_{ln}=\{k,c\}$ is a line, and $R_l=C\setminus\{c\}$ would be $7$ edges in a 3-flat. Impossible.
  - Otherwise $\lvert B\rvert=4,4$ with $k=1$, which gives $\lvert R\rvert=9$. The $K_{3,3}$ alternative has $K$ a non-edge, contradicting $K\subseteq E$.
  - The complements of the hyperplanes through $P'$ are $\mathrm{Even}(qrst)$, $\mathrm{Even}(prst)$, and the $K_{2,3}$ between $\{p,q\}$ and $\{r,s,t\}$. The complements through $P$ are the cuts $\{x_r+x_s=1\}$ and so on. All carry $6$ edges and avoid $pq$. Correct.
  - The Lemma 6.3 step and the count $1+9+3+3$ are correct.
- $\lvert K\rvert=2$: correct. The pattern with both $B$'s small gives $\lvert R\rvert+\lvert K\rvert=12>10$. A flat meeting a 3-flat in the line $K$ has $4$ points. $N_1=N_2$ would force $C_1=C_2\subseteq B_{12}$. The final count is $6+6+2+2$.
- $\lvert K\rvert=4$: correct. For $d_l=3$, $B_{lm}\ne K$ would make $B_{lm}=A_l$ (type C). For $d_l=4$, $B_{ln}=K$ would leave a 3-flat in $R_l$, and $B_{lm}=B_{ln}=K$ gives $12$. So every $\lvert R_l\rvert=4$ and the total is $16$.
- Completeness: $\lvert K\rvert\in\{0,1,2,4\}$ (a flat in $\Lambda_2$). The $K=\emptyset$ values $\lvert R_l\rvert\in\{0,\dots,6,8\}$ are exhaustive.

## §7 Coverage of Thm 7.1

The case split is exhaustive: rank $\le2$ ($\le10$); some support of dimension $\ge5$ (C or H by Lemma 3.2; Thms 4.2, 4.4); all dimensions $\le4$ (Prop 5.1 bullets: some C, all H, 1F+2H, 2F+1H; then 3F by Thm 6.4). I found no uncovered configuration. Cor 7.2 ($21>16$, so $\chi(D^7_2)\ge4$) follows.

## Counterexample attempts (all failed)

1. **Merge-family extensions.** From the $K_6$ sieve ($T=K_6\cup\{1_S\}$), a third term on a flat $S'\ni1_S$ with $S'\setminus\{1_S\}$ new edges. A 2-flat needs three edges summing to $1_S$, i.e. covering each vertex of $S$ an odd number of times. This forces a perfect matching inside $S$, already used. So the bonus is $\le1$ and the total is $16$, matching Thm 4.2 $(4,1)$.
2. **Disjoint unions of tiles.** $K_5\sqcup C_4$ gives $14$, and a rank-2 tile plus a rank-1 tile gives $\le10+4$.
3. **Three free 4-flats with $\lvert K\rvert=1$ around a $K_5$-hull.** The fibre count caps each of the other two free regions at $4$, and Lemma 6.3 lowers this to $3$. The total is $1+9+3+3=16$. No room.
4. **Common support on $\mathrm{Even}(7)$** (a direct $3$-term $D^7_2$). This needs a piece of dimension $\ge5$ carrying a rank-2 tile of $\ge12$ edges. Excluded.

## Verdict

- **Thm 7.1 is correct**, and so is the corollary $\chi(D^7_2)\ge4$ by hand ($\chi(G)\ge4$ for every graph with $\ge17$ edges).
- **Gap-fixable (1):** Prop 5.1, bullet "two free, $A_3$ of type H". The modulus of $\tau$ is not forced to be $1$. With the fix above (constant modulus $\lvert c_3\rvert\in\{1,\sqrt2,2\}$ separates "all zeros" from "all edges") the dichotomy and the bound are unchanged.
- **Cosmetic:** Prop 2.1 should state $\le8$ rather than $\le9$. The inherited "$B\subseteq E$" case is vacuous. In Thm 4.4 case $e_X=8$, make explicit that $e_Y,e_Z\le6$ (from $e_X+e_Y\le15$). In Thm 6.4 case $\lvert K\rvert=1$, make explicit why $d_l=4$ forces the second alternative of Lemma 5.2 (a 3-dimensional $B$ would leave 7 edges in a 3-flat).
- Priority items: Lemma 3.1(b), Thm 3.3, Lemma 6.2 and the case lists of Thms 4.4 and 6.4 are all correct as written, modulo the small additions above.
- Prop 2.1 agrees exactly with my independent rank-2 structure lemma (`09` Lemma 4.1 and Thm 4.4): distinct supports give $A_1\triangle A_2$ with $\le8$ edges. My lemma also confirms route 5's Remark 2.2 ($K_{2,4}$ is a balanced common-support tile).
