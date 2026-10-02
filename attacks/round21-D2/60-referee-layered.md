# Route 60: referee of route 51 (Thm 2.1, Thm 3.1, Part 3 §§8–11)

Read/Write/Edit only; pure reasoning. Verdicts: **Correct** / **Gap-fixable** / **Wrong**. Inputs used as given:
- route 25 Entry 1 ($M_b(d)=\lfloor(d+2)^2/4\rfloor$; flats inside a product of affinely independent sets have dimension $\le2$) and Lemma 3.1 ($3e\le8+2\lvert L\rvert$, including the $d=5$, $\lvert L\rvert=12\Rightarrow e\le10$ step);
- route 36 Thm 1.2;
- $\chi(W_k)=\lceil k/2\rceil$.

## 1. Thm 2.1 (shadow dichotomy) and Cor 2.2: **Correct**

- For $p\in P$ the row slices $(\langle p\rvert\otimes I)X_l$ are stabilizer vectors, nonzero iff $p\in\pi_A(\mathrm{supp}\,X_l)$, and they sum to $w_b$. So at least $\lceil b/2\rceil$ are nonzero. ✓
- Double counting over $p$: $\sum_p\#\{l\text{ living at }p,\ s_l<T\}=\sum_{s_l<T}s_l\le(T-1)\#\{s_l<T\}$. ✓
- If $N_A<b/4$, then $\lceil b/2\rceil-N_A>b/4$ strictly, which gives the dichotomy. The same strictness makes Cor 2.2 valid with "$\le$". ✓
- The junk count $\ge2^{f/4-1}-f/4$ uses that $2^d-(d+1)$ is increasing. ✓ (Take $f/4$ to be an integer.)
- Valid for **all** decompositions, as claimed.

## 2. Thm 3.1 (junk-rank bound): **Correct**

- Rows of $A$ lie in $w_a(x)\lambda+K_B$. ✓
- Rank factorisation $A-w_a\lambda^T=\sum_{i\le\rho}e_i\kappa_i^T$ with independent $e_i$. Choose rows where $(e_i)$ is invertible; then each $\kappa_i$ is a combination of rows of $A-w_a\lambda^T$, which lie in $K_B$. ✓
- $\sum_\psi\eta(a_\psi)\psi=\eta(w_a)w_b$. ✓
- A minimal $I$ with $w_a\in\mathrm{span}(a_I)$ has $a_I$ independent in $U$, so $\lvert I\rvert\le\rho+1$. ✓
- At termination some $\eta$ vanishes on $a_R$ and has $\eta(w_a)=1$, so $\ge\lceil b/2\rceil$ rays were removed. ✓
- Subadditivity gives $\sum_I\chi(a_\psi)\ge\lceil a/2\rceil$ per block. ✓
- **Calibration.**
  - The three column values $X=\tfrac12\sum\mathbf 1_{O(U_p)}$, $Y=\tfrac12\sum\sigma_{U_p}$, $-J$ satisfy $X+Y=w_a+J$. I checked this via $\tfrac12(\mathbf 1+\sigma)=W_3+\delta_{1_U}$ on each plane.
  - So the column space of $A-w_a\lambda^T$ lies in $\mathrm{span}(X,Y,J)$, and $\rho_A\le3$. ✓
  - The multi-level $O(\log a)$ claim is correctly labelled Sketch.

## 3. Prop 8.1 (template transplant): **Correct**

- $J_i=T_i\setminus E$ may contain grid non-edges as well as off-grid junk. $\sigma_i=8+2\lvert L\rvert-3e_i\ge8+2\lvert L\rvert-3e_{\rm grid}\ge0$ by route 25 Lemma 3.1. ✓
- $\lvert E\rvert=8s+2j-\sum\sigma_i+f$ and $\chi(\rho)\ge(j+f-\tau_2)/2$ (route 36 Thm 1.2, unit values on disjoint points). This gives $\lvert E\rvert-4\,\mathrm{cost}\le2\tau_2-f-\sum\sigma_i$. ✓

## 4. Lemma 9.1 (strong slack $e_K\le4\lvert K\rvert+j_K$): **Correct**; all rows re-derived

The claim is equivalent to $2e\le4\lvert K\rvert+\lvert T\rvert$.

**Single flats** ($M_b(k)=1,2,4,6,9,12,16,20,25$): the check $2M_b(k)\le4+2^k$ gives
- $2\le5$, $4\le6$, $8\le8$, $12\le12$, $18\le20$, $24\le36$, $32\le68$, $40\le132$, $50\le260$;
- then quadratic against exponential. ✓

**Two-term level sets** ($2e\le8+\lvert T\rvert$):
- $d\le3$: $e\le6$, and $2e\le e+\lvert T\rvert$. ✓
- $d=4$ (non-flat $\lvert T\rvert=6,8,10,12$, with $e\le\min(\lvert T\rvert,9)$): $12\le14$, $16\le16$, $18\le18$, $18\le20$. ✓
- $d=5$: $\lvert T\rvert=12$ has $e\le10$ (route 25), giving $20\le20$; $\lvert T\rvert\ge16$ has $e\le12$, giving $24\le24$. ✓
- $d=6$: non-flat $\lvert T\rvert\ge24$, $e\le16$: $32\le32$. ✓
- $d\ge7$: $40\le56$, $50\le104$, …. ✓
- Flat level sets on a $d$-flat with 2 terms satisfy the weaker form of the single-flat check. ✓

**Tightness examples:**
- $C_4$: $4=4$. ✓
- $K_{2,3}$-hull (3-flat): $6=4+2$. ✓
- $K_{2,4}$ (balanced level set, $d=4$): $8=8+0$. ✓
- $K_{3,3}$ sieve ($\lvert T\rvert=10$ on a 4-flat): $9=8+1$. ✓

**Scope note.** The hypothesis "nonzero set is a flat or a level set" excludes two-term clusters of route 26's Lemma 2.1 case (ii), whose nonzero set contains the complement of a hyperplane. Lemma 9.1 is not claimed for those, and Thm 10.1 does not need it.

## 5. Thm 10.1 (layered charge): **Correct**

**The next level is a grid.**
- $P_{\ell+1}=\{\sum_{u\in U}u\}$ over the distinct triples used at level $\ell$, which are pairwise disjoint.
- An even affine relation $\sum_{i\in I}\sum_{U_i}u=0$ ($\lvert I\rvert$ even) would be a relation among $3\lvert I\rvert$ **distinct** points of $P_\ell$, an even number. That contradicts affine independence of $P_\ell$.
- So $P_{\ell+1}$ is affinely independent, and likewise $Q_{\ell+1}$. ✓ **The junk $\{(1_U,1_V)\}$ lies in $T_{\ell+1}=P_{\ell+1}\times Q_{\ell+1}$ and is a subset of that product grid** (a bipartite $\pm1$ pattern), which is all the proof needs.

**Levels are disjoint.** A point of $T_\ell$ has labels (odd subsets of the affine bases $P_0,Q_0$) of size $3^\ell$ on both sides, and labels are unique. ✓

**Coverage.** At $x\in T_\ell$ only these pieces are nonzero:
- level-$\ell$ pieces (their nonzero sets lie in $T_\ell$, plus sieve junk in $T_{\ell+1}$);
- the level-$(\ell-1)$ sieve junk.

The sieve pairs vanish on the mixed points $(1_U,v_j)$ and $(u_i,1_V)$. So the level-$\ell$ pieces decompose $\psi_\ell$ (equal to $\mathbf 1_E$ at $\ell=0$, and to $-J_{\ell-1}$ for $\ell\ge1$) on $T_\ell$.
- Honest singles cover $\le4$ points, since a flat inside a product of affinely independent sets has dimension $\le2$.
- $K_{2,4}$ pairs cover $\le8$ with 2 terms.
- $K_{3,3}$ pairs cover $\le9$ with 2 terms.

Extra covered non-target points only help the inequality. ✓

**Next target.** Distinct blocks $(U,V)$ have distinct junk points, since labels are unique. With triples equal-or-disjoint, distinct blocks are automatically edge-disjoint. So $m_{\ell+1}=s_\ell$. ✓

**Telescoping.** $4(h_\ell+2s_\ell)\ge m_\ell-s_\ell=m_\ell-m_{\ell+1}$. Summing gives $4r\ge m_0=\lvert E\rvert$. ✓ Corollary 10.2 ($\gamma\ge ab/4$ in the class) follows.

**Wording.**
- "The class contains $K_{4,4}$" is true for the decomposition $K_{4,4}=K_{2,4}\sqcup K_{2,4}$ (4 terms).
- It is **not** true for the 4-term common-support cluster $\tfrac14(1+\sigma)\otimes(1+\sigma)$ of route 25 Entry 5, nor for sieve$\otimes$sieve products.
- Those have efficiency $\le4$ anyway. But "contains every known construction" should read "contains a decomposition attaining every known value".

## 6. Lemmas 11.1 and 11.2: **Correct** (one wording slip in 11.2)

**Lemma 11.1.**
- Four distinct points are coplanar iff they sum to 0, iff both multisets of triples cover every point evenly. ✓
- I re-derived the trichotomy for four triples covering evenly:
  - a repeated triple forces $\{X,X,Y,Y\}$;
  - four distinct triples have $Y_1\triangle Y_2=Y_3\triangle Y_4$, so either some pair is disjoint, which forces two splits of a 6-set, or all pairs intersect (Pasch or a common point). ✓
- Edge-disjointness is $U_i\cap U_j\ne\emptyset\Rightarrow V_i\cap V_j=\emptyset$ and conversely.
  - (ii) on the $A$-side forces pairwise disjoint $V$'s, with nonzero sum. ✗
  - (i) with $X\cap Y\ne\emptyset$ or $X=Y$ does the same. ✗
  - (i) with $X\cap Y=\emptyset$ forces $V_1\cap V_2=V_3\cap V_4=\emptyset$, so the $B$-side is (i) (the rectangle) or (iii) (split rectangle).
  - I also checked (iii) on the $A$-side. Cross triples of two distinct splits always meet, which forces the $B$-side into (i). That is the swapped case. ✓

**Lemma 11.2.**
- $K_A\cap K_B=0$ and $\dim K_A,\dim K_B\le1$ are right. A 2-dimensional $K_A$ gives a plane with a single $A$-triple, excluded by 11.1. ✓
- **Wording slip:** "each of the seven 2-dimensional direction subspaces must contain *exactly* one of $K_A,K_B$". A rectangle plane has image size 2 on **both** sides, so it contains both. The argument needs only "**at least** one": by Lemma 11.1 every plane has an image of size 2 on some side, so its direction space contains a nonzero kernel vector there.
- The count still works. $K_A$ lies in 3 of the 7 planes, $K_B$ in 3, and both in at most 1, so at most $3+3-1=5<7$ planes are served. ✓

**Consequence** (honest junk singles cover $\le4$ points): ✓, since any flat of dimension $\ge3$ inside the junk would contain a 3-flat.

## Verdict

- **Thm 2.1 / Cor 2.2 (shadow dichotomy, all decompositions): Correct.**
- **Thm 3.1 (junk-rank bound) and its calibration ($\rho_A\le3$ for one recursion level): Correct.** The $O(\log a)$ multi-level claim remains a Sketch, as labelled.
- **Prop 8.1: Correct.**
- **Lemma 9.1 (strong slack): Correct.** All case-table rows and the four tightness examples were re-derived. Its scope is flats and level sets only, excluding route 26's case-(ii) nonzero sets.
- **Thm 10.1 (layered charge): Correct.**
  - The junk of equal-or-disjoint $K_{3,3}$ triples does form an affinely independent next-level grid: disjoint triples give distinct summands, so an even relation would be one among $P_\ell$.
  - Levels are disjoint by label size, so the telescoping $4(h_\ell+2s_\ell)\ge m_\ell-m_{\ell+1}$ is valid.
  - **So $\gamma(a,b)\ge ab/4$ holds exactly in the layered class.**
  - Wording: the class contains a $K_{4,4}$ decomposition via two $K_{2,4}$ pairs, not the $\tfrac14(1+\sigma)\otimes(1+\sigma)$ cluster.
- **Lemma 11.1: Correct.** **Lemma 11.2: Correct** after changing "exactly one" to "at least one" (rectangles contain both kernels). The inclusion–exclusion count is unaffected.
- No mathematical errors found. The open part is as route 51 states: Lemma 9.1's analogue on a non-product junk layer for $d\ge4$, sieves with mixed-weight junk, and clusters of $\ge3$ terms.
