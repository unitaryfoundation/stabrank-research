# Line 67: referee of line 59 (robust rank of $W$) (round 52)

Status (2026-11-22, complete): every claim of line 59 checks. S34462 ($\chi^{(2)}(W_5)=5$) has one wrong step: a false intersection count in Case II (c), for two $(3,5)$ hyperplanes with disjoint index pairs. I closed that sub-case here (PROVED, Section 1.5), so the theorem and its consequence $\chi^{(2)}(W_b)\ge\lceil b/2\rceil+2$ ($b\ge4$) stand. S34466 needs its normalization written into the Statement (fix card S34700). The other fixes are cosmetic. Everything is by hand; `ledger/` is untouched.

## 0 Inputs read

`00-brief.md`; `59-robust-rank-W.md` (all) and `cards-59/S34460`–`S34468` (all); `41-product-milestone.md` (all); `49-referee-41.md` (all); `30-adaptive-w-stability.md` Lemma 1 and `cards-30/S33530`; `09-w-stability-proof.md` Lemma F; `writeup/wstate/main.tex` (`lem:upper`, `lem:reduce`, `lem:sep`, `lem:xsparse`, `prop:cert`, `prop:weighted`); ledger `S0319`; `cards-18/S33375`; `ledger/TEMPLATE.md`. I did not read `35-referee-30.md`; I checked the parts of S33530 that line 59 uses myself (Section 5.1). Notation as in line 59.

## 1 S34462: $\chi^{(2)}(W_5)=5$

Verdict: Correct with fixes. One step of Case II (c) is wrong as written (a false intersection count), but the case closes by a short support argument, given below. Every other case checks.

### 1.1 Setup and tools

- Odd projection: it keeps $2$-admissibility (Lemma 1), and killing a member would leave $3<\chi(W_5)+1$ members. Correct.
- Lemma 4 (d) with $r=\chi(W_5)=3$: $\dim V=3$, any three members independent, no pair spans $W_5$. Correct.
- Flat list of $O_5$. I recounted: $\{x_m=0\}$ is $(4,4)$, $\{x_m=1\}$ is $(1,7)$, $\{x_i=x_k\}$ is $(3,5)$, $\{x_i\ne x_k\}$ is $(2,6)$; $10+20=30$ hyperplanes, all of $\mathrm{AG}(4,2)$. Hulls: three frame points span $P_{abc}$; four span $\{x_m=0\}$ (affinely independent); five span $O_5$. Correct.
- (T1): $\mathrm{ev}_{e_i}(W_5)=1$, so at most two members vanish at $e_i$. Correct.
- (T2): $\Pi_H=\frac12(1\pm Z^c)$ on $\mathcal O_5$, then restriction to the qubits outside $I$ (Lemma 1 twice). The four bounds use $\chi_2(1)=\chi_2(2)=2$ ($W_1,W_2$ are stabilizer states), $\chi_2(3)=3$, $\chi_2(4)=4$ ([[S33862]] (d)). Correct.
- (T3): the $3$-flat used is $\{x_i=1\}$ (its direction is the even vectors on $[5]\setminus i$). The ratio of two full stabilizer states is $i^{l\oplus l'}(-1)^{q''}$, again a stabilizer phase; plane rule at $e_i$, then the product rule on a real $\pm1$ stabilizer phase of a $3$-flat (top coefficient $\sum_xg(x)=0$). Correct.

### 1.2 Step 1 ($K=\mathbb CW$)

- $\dim K=3$: $\sum f\le8<10$. Correct.
- $\dim K=2$, all five sub-cases. Full: $N_0$ is all junk, so every junk-type member is full; (T3). $(4,4)$: the hull of $\bar E^{(m)}$ is $\{x_m=0\}$ (four points, sum $\ne0$). $(3,1)$: flats with junk exactly $\{p_{abc}\}$ are the point, lines $\{e_x,p_{abc}\}$, and $P_{abc}$. The count is slightly loose (the $K$-member may cover one of $e_a,e_b,e_c$ if it does not cover both outside points), but every split fails: $K$ covers both outside points, then two lines and one member give $\le3<6$ incidences on $e_a,e_b,e_c$; $K$ covers one, then three lines leave $\le1$; $K$ covers none, then four line incidences from three members is impossible. $(3,5)$: the five junk points of $\{x_i=x_k\}$ have that hyperplane as hull ($p_{ika}+p_{ikb}+p_{abc}=e_c$). Remainder: $\sum f\le8$. Correct, also when $K$ holds no member.

### 1.3 Step 2 (J1)–(J3)

$j_k\ne0$ (else $s_k\propto W_5$); (J1) and (J2) are the evaluation-kernel argument in the plane $J_V$; (J3) as stated. Correct.

### 1.4 Step 3 (a full member)

- One full member: misses $\ge3+f$ for the others give $\sum f\le7$. Correct.
- Three or more: Lemma A of line 49 works verbatim in $\mathbb C^{11}$. The low bit of $r=i^h$ is affine; $\rho_\beta=(\beta/\beta_1)^{[x\notin H]}$ is $(-1)^l$ or $(\pm i)^l$, a stabilizer phase; (T3) puts all full members in $\operatorname{span}\{\Pi_Hs_1,\Pi_{H^c}s_1\}$. Correct.
- Exactly two. I rechecked the four combinations for $q(N_3)$, $q(N_4)$: only $\zeta_4=\pm i\zeta_3$ with $q(N_3)\subseteq\{\pm i\zeta_3\}$, $q(N_4)\subseteq\{\pm\zeta_3\}$ survives, and then $N_3\cap N_4=\emptyset$, $N_3=Z_4$, so $q$ is constant on each $N$. Sizes: $|A_3|+|A_4|=11+f_3+f_4$ forces $(8,4)$ (needs $\{x_m=1\}$, excluded by (T2)) or $(8,8)$; two hyperplanes with disjoint junk are parallel (a common plane would lie in $E$). The $\{x_i=x_k\}$ case: both planes named lie where stated and sum to $0$; $r(e_a)r(e_b)r(e_c)=1$ against $r=-1$ on the frame. Correct. The $\{x_i=0\}/\{x_i=1\}$ branch is already excluded by (T2); its argument is redundant but right.

### 1.5 Step 4 (no full member)

(a) Two $(4,4)$ members. Same hyperplane: members through $e_m$ meet $\{x_m=1\}$ only in $e_m$, so they are lines $\{e_m,\bar e\}$ (a flat meeting one half in one point has $\le2$ points), and two $3$-subsets of a $4$-set meet. Different hyperplanes: $|\bar E^{(m)}\cap\bar E^{(m')}|=1$, $n=7$, and the member with $N=X_J$ is full. Correct (also with three or more $(4,4)$ members).

(b) One $(4,4)$ member. $A_l\cap\{x_m=1\}=\{e_m\}\cup Y$ is a flat, so $|Y|\in\{0,1,3,7\}$. I rechecked each value. $|Y|=1$: three members through $e_m$ would miss $\ge1+2+2+2>5$; with two, both have $(f,j)=(1,3)$ and $\sum f\le9$. $|Y|=3$: the seven $2$-dimensional $D_0$ split into four triangles $\{ab,bc,ac\}$ and three $\{ab,cd,abcd\}$. For the triangle type the cosets give $\{x_d=0\}$ and $\{x_m\ne x_d\}$ (checked point by point); for the other type they give $\{x_c=x_d\}$ and $\{x_a=x_b\}$, with misses $\{p_{abc},p_{abd}\}$ and $\{p_{acd},p_{bcd}\}$, and $|Z_1|+2+2=7=n$. Correct.

(c) No $(4,4)$ member, at least two members with $f=3$.

- Some $(3,1)$ member: correct. Two $(3,1)$ members leave the fifth frame point uncovered; with one, $n=5$ gives three members on one $\{x_i=x_k\}$ or $\sum f\le9$ (the hull of four of its five junk points is $H$ or a plane, and a plane holding four junk points has $f=0$); $n=6$ puts two members on one $(2,6)$ hyperplane, against (T2).
- No $(3,1)$ member, two $(3,5)$ members on one hyperplane: correct.
- No $(3,1)$ member, two $(3,5)$ members on different hyperplanes. **This step is wrong as written.** The file says their junk sets meet in two points, so $n\ge8$. That holds only when the two index pairs share an index. For disjoint pairs it fails: $\{x_1=x_2\}\cap\{x_3=x_4\}=\{e_5,p_{125},p_{345},\mathbf 1\}$, so the junk sets meet in three points and $n=7$. The inequality $4n-22\le n$ then allows $n=7$, with misses $2+2+1+1=6\le7$, so the count does not close this case.

Fix (PROVED here). Let the pairs be $\{i,k\}$ and $\{i',k'\}$ with fifth index $h$. Then $X_J=N_1\cup N_2$ is all the junk except the four points $T_{ab}=e_a+e_b+e_h$ with $a\in\{i,k\}$, $b\in\{i',k'\}$ (each contains exactly one index from each pair, so it lies in neither junk set; $11-7=4$). By (J2), $|Z_3|+|Z_4|\le7-2-2=3$, so $j_3+j_4\ge11$. In Case II (c) a member has $j\le6$: the $(1,7)$ hyperplanes are excluded by (T2), planes have $j\le4$, and $j\ge5$ only for $(3,5)$ and $(2,6)$ hyperplanes. So one of $s_3,s_4$ is a $(2,6)$ hyperplane $\{x_c\ne x_d\}$ with junk inside $X_J$, i.e. avoiding all four $T_{ab}$. None exists. If $h\in\{c,d\}$, say $c=h$, pick $a,b$ with $d\notin\{a,b\}$; then $T_{ab}$ contains $c$ and not $d$. If $\{c,d\}$ is one of the two pairs, every $T_{ab}$ contains exactly one of $c,d$. If $c\in\{i,k\}$ and $d\in\{i',k'\}$, take $b$ the other element of $\{i',k'\}$; then $T_{cb}$ contains $c$ and not $d$. In each case $T_{ab}$ lies in the junk of $\{x_c\ne x_d\}$. So $j_3,j_4\le5$ and $j_3+j_4\le10<11$, a contradiction.

With this fix every case of Case II is closed, and Theorem 8 holds.

### 1.6 Consequence $\chi^{(2)}(W_b)\ge\lceil b/2\rceil+2$ for $b\ge4$

$D(4)=2$ ([[S33862]] (d)), $D(5)\ge2$ (Theorem 8), and $D(b)\ge D(b-2)$ (Corollary 3 (a), checked in Section 3). Also checked: "no $b\ge4$ has a family of size $\chi(W_b)+1$" (since $D(b)\ge2$), and "no point pencil at odd $a\ge5$" (Proposition 7 (a) forces $D(a)=1$). Correct. The upper bound $3+2$ comes from Corollary 2 (d) with $\chi_2(3)=3$, $\chi_2(2)=2$. Correct.

Required fix to S34462: no change to the Statement, and no new card. Add this file to `proofs` (the complete proof is line 59 Section 1.4 with Case II (c) as corrected in Section 1.5 here), and record the repair in History.

Cosmetic, Case II (c) with one $(3,1)$ member $P_{abc}$ and $n=5$: the reason given for the third member ("$f\ge1$ forces the same hyperplane") is not the operative one. Its junk is exactly $X_J\setminus p$. Write $H=\{x_i=x_k\}$, $\{u,v,w\}=[5]\setminus\{i,k\}$. The only plane among the five junk points of $H$ is $\{p_{iku},p_{ikv},p_{ikw},\mathbf 1\}$. If $X_J\setminus p$ is not that plane, its hull is $H$ and $j$ would be $5$: impossible. If it is that plane, the flats with exactly this junk have $f=0$ (no $(4,4)$ hyperplane contains $\mathbf 1$), so $\sum f\le9$. The conclusion stands.

## 2 S34463: $\chi^{(2)}(W_6)=5$, $\chi^{(2)}(W_7)=6$

Verdict: Correct.

Definitions (as in the card): on the triple $T_g$ ($T_1=\{1,2,3\}$, $T_2=\{4,5,6\}$), $p_g=\sum_{i\in T_g}e_i$, $u_g=\mathbf 1_{E^{(g)}}+\delta_{p_g}$, $w_g=\mathbf 1_{E^{(g)}}-\delta_{p_g}$, all other qubits $0$; $n_g=\delta_{e_7}+\delta_{p_g}$. Each is a stabilizer state: $u_g,w_g$ have support the plane $O_3$ of the triple with values $1,1,1,\pm1$; $n_g$ is a two-point line with constant phase.

The identity $\frac{1-c}2u_g+\frac{1+c}2w_g=\mathbf 1_{E^{(g)}}-c\,\delta_{p_g}$ holds for every $c$. So
$$\mathbf 1_{E_7}=\tfrac{1-a}2u_1+\tfrac{1+a}2w_1+\tfrac a2u_2+\tfrac{2-a}2w_2+a\,n_1+(1-a)\,n_2\qquad(a\in\mathbb C).$$
Check: the $\delta_{p_1}$ coefficient is $-a+a=0$, the $\delta_{p_2}$ coefficient is $-(1-a)+(1-a)=0$, and $\delta_{e_7}$ gets $a+(1-a)=1$. The six states span a $5$-dimensional space with the single relation $n_2-n_1+\frac12(u_1-w_1)-\frac12(u_2-w_2)=0$, so this line is the full set of representations. The six deletions, checked exactly:

| deleted | $a$ | representation |
|---|---|---|
| $u_1$ | $1$ | $w_1+\frac12u_2+\frac12w_2+n_1$ |
| $w_1$ | $-1$ | $u_1-\frac12u_2+\frac32w_2-n_1+2n_2$ |
| $u_2$ | $0$ | $\frac12u_1+\frac12w_1+w_2+n_2$ |
| $w_2$ | $2$ | $-\frac12u_1+\frac32w_1+u_2+2n_1-n_2$ |
| $n_1$ | $0$ | as for $u_2$ |
| $n_2$ | $1$ | as for $u_1$ |

I expanded each row on the points $E_7\cup\{p_1,p_2\}$. For example, the $w_1$ row is $(\mathbf 1_{E^{(1)}}+\delta_{p_1})+(\mathbf 1_{E^{(2)}}-2\delta_{p_2})+(\delta_{e_7}-\delta_{p_1}+2\delta_{p_2})=\mathbf 1_{E_7}$, and the $w_2$ row is $(\mathbf 1_{E^{(1)}}-2\delta_{p_1})+(\mathbf 1_{E^{(2)}}+\delta_{p_2})+(\delta_{e_7}+2\delta_{p_1}-\delta_{p_2})$. All six are right, so $M_7$ is $2$-admissible and $\chi^{(2)}(W_7)\le6$. The lower bound $6=4+2$ is $D(7)\ge D(5)\ge2$ (Section 1 and Corollary 3 (a)).

$W_6$: with $m=\delta_{p_1}+\delta_{p_2}$ (a line), the representations are $\sum_g\bigl(\frac{1-c}2u_g+\frac{1+c}2w_g\bigr)+c\,m$; $c=1,-1,0$ avoid the $u$'s, the $w$'s and $m$. So $\chi^{(2)}(W_6)\le5$. The lower bound $D(6)\ge D(4)=2$ uses only the peel and [[S33862]] (d), not Theorem 8. The route through [[S0319]] ($\gamma(3,6)\le4+\gamma(1,2)=5$, a product decomposition) and [[S33862]] (c) is also valid.

The remark at the end of Section 1.5 of the file (anchors $7,8$ at $b=8$ need $|N|\ge3$) is right, though terse. Each member $n$ is proportional to some $R(c)$ by (i), so its support lies in $\{e_7,e_8,p_1,p_2\}$, which is not a plane (its sum has weight $8$), and contains $e_7,e_8$. So $n\propto\delta_{e_7}+\delta_{e_8}$, and then $\operatorname{span}N$ holds only $R(0)$, against (ii).

## 3 S34460 (toolkit) and S34461 (linear algebra)

### 3.1 S34460: verdict Correct

- (a) Lemma 1. $\eta=\eta'\circ\Phi$ is nonzero at $\psi$, hence on at least $A$ members $s$, and $\eta'(\Phi s)\ne0$ forces $\Phi s\ne0$. Multiplicities are respected. Correct.
- (b), monotonicity: restriction to $x_b=0$; the CNOT circuit $U$ of `lem:reduce` ($x_n\mapsto x_n+\sum_{i<n}x_i$) gives $\chi^{(A)}(W_n)=\chi^{(A)}(g_{n-1})$ in both directions. Correct.
- (b), robust peel. I rederived the slice: $(\sigma_q\mathbf 1_{E_b})(y,0)$ is nonzero only at $y=\bar a$, coming from $e_b$, so $(\Pi_{\epsilon\sigma_q}\mathbf 1_{E_b})|_{x_b=0}=\frac12(\mathbf 1_{E_{b-1}}+\epsilon\theta\delta_{\bar a})$. Branches:
  - $\bar a=0$: the odd projector removes $\delta_0$ and leaves $\frac12W_{b-1}$. (The file's further step through $U$ to $g_{b-2}$ is a detour, but valid.)
  - $\bar a=e_k$: restrict $x_k=0$.
  - $|\bar a|\ge2$: restrict $x_p=0$.
  
  Every step is a Pauli projector, a restriction or a Clifford, and the image of $W_b$ is never $0$. Lemma 1 bounds the members killed by the composite, which include those killed by $\Pi$. Correct.
- (b), $\min(Ab,\chi^{(A)}(W_{b-2})+1)$: the all-computational branch uses $\langle e_i|$; otherwise a stabilizer element with nonzero $X$-part and (P1). Correct.
- (c) Subadditivity: $\eta$ nonzero at $W_{b_1+b_2}$ is nonzero at one of the two block targets. Fekete. Correct.
- (d) $\chi_2(b-2)+1\le2\lceil(b-2)/2\rceil+1\le b<2b$, so the peel gives $\chi_2(b)\ge\chi_2(b-2)+1$ and $D(b)\ge D(b-2)$. $D+1$ is subadditive because $\lceil b_1/2\rceil+\lceil b_2/2\rceil=\lceil(b_1+b_2)/2\rceil+[b_1,b_2\text{ odd}]$. Then $\lambda^{(2)}=\frac12+\lim D/b=\frac12+\inf(D+1)/b$, and the even-block bound $\lambda^{(2)}\le\frac12+D(b)/b$ follows from plain subadditivity. Correct.

### 3.2 S34461: verdict Correct

- (a) is the definition read on the affine space of representations. Least size: if $\kappa_j=0$ on all relations, coordinate $j$ is constant on $\mathcal A$, the constant is $0$, and $M\setminus s_j$ stays admissible. A coordinate in the support of a relation is not a coloop, so it lies in a circuit. Correct.
- (b) The affine combination with $\lambda=a_t/(a_t-a'_t)$ kills $t$. The example $W_3=u-\delta_{111}=w+\delta_{111}$ is right. Cosmetic: identify proportional states of $T_1$ and $T_2$ as one member, rescaling the coefficients, before comparing $a_t$ with $a'_t$.
- (c) A family of size $r+1$: each $r$-subset spans $\psi$, so it is independent (else $\chi(\psi)<r$). $\dim V=r+1$ would force a unique representation with all coordinates $0$. Expanding $s_0$ in the basis $M\setminus s_0$ gives no zero coefficient. Converse: $(T\setminus t)\cup s_0$ spans $\operatorname{span}T$. Correct.

## 4 S34465 (larger $A$) and S34464 (pencil blocks)

### 4.1 S34465: verdict Correct (cosmetic fixes only)

- (a) Deleting $A+A'-1$ members of $M\sqcup M'$ deletes at most $A-1$ from $M$ or at most $A'-1$ from $M'$. Correct.
- (b) $\chi^{(A)}\le\lfloor A/2\rfloor\chi^{(2)}+[A\text{ odd}]\chi$, so the slope is at most $\lfloor A/2\rfloor\frac56+\frac12[A\text{ odd}]$. That is $\frac{5A}{12}$ for even $A$ and $\frac{5A+1}{12}$ for odd $A$ ($\frac43$ at $A=3$). Correct.
- (c) Second moment over all $N_n$ stabilizer states (a $2$-design): every nonzero functional is nonzero on at least $\frac{(2^n+1)N_n}{2^{n+1}}$ of them. Take $m=\bigl\lceil A\,2^{n+1}/((2^n+1)N_n)\bigr\rceil$ copies; then $mN_n<\frac{2^{n+1}}{2^n+1}A+N_n$. Correct.
- The refutation of "$\chi^{(A)}(W_b)\ge cAb$ for all $A,b$": at $A=N_b$ the left side is $<3N_b$, which is below $cN_bb$ once $b>3/c$. Correct.
  - Cosmetic: the sufficient form stated for Q18 ([[S33375]], $j=0$) should read $A\le\lceil n/2\rceil$, not $A\le n/2$. With $a\le b$ one takes $A=\lceil a/2\rceil\le\lceil b/2\rceil$, and $A=(b+1)/2$ occurs when $a=b$ is odd.
  - The deduction itself is right: $P_0(a,b)\ge\chi^{(\lceil a/2\rceil)}(W_b)\ge c\lceil a/2\rceil b\ge\frac c2ab$.
- (d) Upper bound: deleting two of the five members leaves two of $\{u,w,\delta_{111}\}$ or leaves $\{\pi_{12},\delta_{e_3}\}$. Correct. Lower bound, two cosmetic gaps:
  - Lemma 12 is stated in $\mathcal O_3$, so project first. The odd projector kills none of the four members, since a $3$-admissible family needs at least $\chi+2=4$ members. Pairwise non-proportionality is automatic.
  - The proof of Lemma 12 lists the cases "line plus plane" and "two full states" but omits "point $\{111\}$ plus plane". There $\alpha s=(1,1,1,c)$ forces $c=\pm1$ (plane rule), so $s\in\{u,w\}$ and $s'=\delta_{111}$, inside $\operatorname{span}\{\mathbf 1_{E_3},\delta_{111}\}$.
  
  Lemma 12's conclusion is unchanged, and I checked the remaining cases. A line plus a plane needs $a-c\zeta=1$ in $\mu_4$, which is impossible. Two full states need $|1-\rho_i|$ constant with an even number of $\pm i$, which forces all $\rho_i=-1$. Lines through $111$ alone cover at most two frame points.
- (d), consequence $\chi^{(3)}(W_b)\ge\lceil b/2\rceil+3$: monotonicity gives $b=4$; the peel gives $\chi^{(3)}(W_b)\ge\chi^{(3)}(W_{b-2})+1$, because $\chi^{(3)}(W_{b-2})+1\le3\lceil(b-2)/2\rceil+1<3b$. Correct.

### 4.2 S34464: verdict Correct

- (a) Theorem 6. To avoid $s\in S_g$, use $\sum_h(\mathbf 1_{E^{(h)}}+\gamma_sJ^{(h)})-\gamma_sJ^{(l)}$. Each other block lies in $\operatorname{span}S_h$ because $\mathbf 1_{E_a},J\in\operatorname{span}S$. To avoid a member of $N$, take $\gamma=0$. Correct.
  - Cosmetic: $\chi(J^{(l)})=\lceil l/2\rceil$ needs $p\ne0$ (for $p=0$ it is $1$). Only $\le$ is used, so nothing changes.
  - Point-mass corollary: $\mathbf 1_{E_a}=v+c\delta_x$ with $v\in\operatorname{span}(M\setminus\{s,\delta_x\})$, then $\gamma_s=-c$. Correct.
- (b) Proposition 7 (a). Forward: Theorem 6 at $l=1$. Converse: Lemma 4 (d). Distinct $\gamma_s$: a common value would put $\mathbf 1_{E_a}+\gamma\delta_p$ in a $(B-2)$-span, while $\chi(\mathbf 1_{E_a})\le\chi(\mathbf 1_{E_a}+\gamma\delta_p)+1$. Correct. The extra hypothesis $p\notin E_a$ in the file is not used. "No odd $a\ge5$" follows from $D(a)\ge2$. Correct.
- (c) Lemma 9.
  - Sufficiency: the identity $\mathbf 1_{E^{(g)}}=\frac{1-c_g}2u_g+\frac{1+c_g}2w_g+c_g\delta_{p_g}$ is right.
  - Lower bound: an affine combination of the (ii) vectors avoids the finitely many proper affine hyperplanes $\{c_g=0\}$ and keeps the $F_0$-coordinates equal to $1$. The $l+k$ points $P\cup F_0$ are linearly independent (disjoint supports), so a CNOT circuit sends them to $e_1,\dots,e_{l+k}$, and `prop:weighted` ($\mu(m)=\lceil m/2\rceil$, `main.tex`) applies.
  - Correct.
- Description: "$|M|=\chi(W_a)+2$ at odd $a\ge7$ gives $\frac{a+4}{2a}<\frac56$" ($\iff a>6$). Correct.

## 5 S34466 (rigidity); well-posedness of S34467, S34468

### 5.1 S34466: verdict Correct with fixes (Statement (b) needs the normalization)

- (a) The peel kills at most $\chi_2(b)-\chi_2(b-2)=D(b)-D(b-2)+1=1$ member. The fold $t\mapsto t_{00}+\mu Pt_{11}$ is a Pauli projector followed by a restriction, and it maps $\mathbf 1_{E_b}$ to $\mathbf 1_{E_{b-2}}$ (line 09, Lemma F (1), checked). A member supported in $\{x_i\ne x_{i'}\}$ has both slices $0$, so every fold kills it; hence at most one such member. Two proportional non-computational members share a signed $X$-Pauli. Correct.
- (b) Non-orthogonality forces equal signs on $L_t\cap L_{t'}$ (distinct eigenvalues of a Hermitian Pauli give orthogonal vectors), and (a) then removes every element with nonzero $X$-part. With the stabilizer groups $G=L_t\cap L_{t'}$ of $Z$-type, $|\langle\hat t,\hat t'\rangle|^2=|G|/2^b$, $|A_t|=2^b/|L^Z_t|$, $|A_t\cap A_{t'}|=2^b/|L^Z_tL^Z_{t'}|$. This gives $|\langle t,t'\rangle|=|A_t\cap A_{t'}|^{1/2}$ **in the unimodular normalization** (entries of modulus $1$ on the support), which is the normalization of [[S33530]]. The Statement of S34466 omits it, and for arbitrary scalings (b) is false. Fix: card S34700 restates (b) with the normalization, and S34466 gets `superseded_by: S34700`. The bound $|\langle\hat t,\hat t'\rangle|\le2^{-\max(d_t,d_{t'})/2}$ is right.
- (c) Pair the circuit relation with $\hat t$ for $|\kappa_t|$ maximal: $1\le\sum_{t'\ne t}|\langle\hat t,\hat t'\rangle|\le\#\{\text{partners}\}\cdot2^{-d_t/2}$. Computational members have $d=0$, so the bound is trivial for them. Correct.
- (d) A bounded, nondecreasing integer sequence on each parity class is eventually constant. Correct.

Sanity check on $M_7$ ($D(7)=D(5)$), which must satisfy (a). $n_1$ lies in $\{x_i\ne x_7\}$ for $i\in T_1$, and $n_2$ for $i\in T_2$. No pair $\{i,i'\}$ has both: $e_7$ forces $7\in\{i,i'\}$, and then $p_1,p_2$ force $i\in T_1\cap T_2$. On three qubits, the stabilizer groups of $u=\mathbf 1_{O_3}$ and $w=CZ_{12}u$ meet in $\{I,-Z_1Z_2Z_3\}$, so $\langle u,w\rangle=2=|O_3|^{1/2}$, as (b) predicts. Consistent.

The Description's summary is heuristic and is labelled as such in the file: "the average member covers about four frame points and has dimension $\ge3$".

### 5.2 S34467, S34468: well posed

- S34467. It is a finite question (finitely many $8$-qubit stabilizer states). By [[S34462]] the value is $\ge6$, and $\chi^{(2)}(W_6)+\chi^{(2)}(W_2)=7$ is an upper bound. So the question is exactly "$D(8)=2$?". The consequences check:
  - yes gives $\lambda^{(2)}\le\frac12+\frac28=\frac34$ (even blocks);
  - no gives $D(8)=3$;
  - the triple-plus-two-anchors scheme needs $7$ (Section 2 above).
- S34468. Well posed, and (ii) is equivalent to $\lambda^{(2)}>\frac12$ since $\lim D(b)/b$ exists ([[S34460]] (d)). Cosmetic, Description:
  - "Q4 ([[S33863]]), which concerns $\lambda^{(3)}>1$" should read "which asks for some $A$ with $\liminf_b\chi^{(A)}(W_b)/b>1$, first case $A=3$";
  - "(ii) is a step toward Q4" overstates the link, since neither implies the other. Suggest "(ii) is the $A=2$ analogue of Q4".

### 5.3 Remaining text of line 59 (not carded)

- Obstruction, Section 2: "$D(7)=2$ gives only $\frac12+\frac{2.5}7>\frac56$". It gives $\frac12+\frac{2.5}7=\frac{6}{7}$, which is indeed $>\frac56$. Correct.
- Hand-back: consistent with the cards, except the S34462 repair above.

## Hand-back

Referee line 67 on line 59. Everything is by hand; `ledger/` is untouched. Fix id used: S34700 (S34701–S34729 free).
- S34462 ($\chi^{(2)}(W_5)=5$; $D(b)\ge2$ for $b\ge4$): Correct with fixes. Case II (c) wrongly says two $(3,5)$ members on different hyperplanes have junk sets meeting in two points, so $n\ge8$. For disjoint index pairs the junk sets meet in three points, $n=7$, and the count does not close. Fixed here (Section 1.5): no $(2,6)$ hyperplane has its junk inside $X_J$, so $j_3+j_4\le10<11$. Add this file to `proofs`; the Statement is unchanged. Also cosmetic: the reason given in the one-$(3,1)$, $n=5$ sub-case. All other cases were rechecked.
- S34463 ($\chi^{(2)}(W_6)=5$, $\chi^{(2)}(W_7)=6$): Correct. All six deletions of $M_7$ were checked exactly (table in Section 2); the representations form one line.
- S34460 (transfer, robust peel, subadditivity, $\lambda^{(2)}=\frac12+\inf(D+1)/b$): Correct.
- S34461 (avoidable coordinates; $D=1$ iff a circuit): Correct. Cosmetic: identify proportional shared terms in (b).
- S34465 (subadditivity in $A$, $\lambda^{(A)}\le\frac{5A+[A\text{ odd}]}{12}$, $\chi^{(A)}<2A+N_n$, $\chi^{(3)}(W_3)=5$, uniform $cAb$ refuted): Correct. Cosmetic:
  - project to $\mathcal O_3$ before Lemma 12;
  - Lemma 12 omits the point-plus-plane case (it gives $u$ or $w$ with $\delta_{111}$);
  - the Q18 range should be $A\le\lceil n/2\rceil$.
- S34464 (pencil blocks, point pencils, triple-block bound): Correct. Cosmetic: $\chi(J^{(l)})=\lceil l/2\rceil$ needs $p\ne0$; only $\le$ is used.
- S34466 (rigidity): Correct with fixes. Statement (b) holds only in the unimodular normalization of S33530, which the Statement omits. Supersede by S34700.
- S34467, S34468: well posed. Cosmetic in S34468's Description: Q4 asks for some $A$ (not $\lambda^{(3)}>1$), and (ii) is its $A=2$ analogue, not a step toward it.

Fix card (`cards-67/`): S34700 (proposition, proved), S34466 restated with $t=\omega_t\mathbf 1_{A_t}i^{q_t}$, $|\omega_t|=1$.
