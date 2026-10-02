# Route 51: quadratic lower bounds for $\gamma$ in the product class

Labels: **Proved** / **Sketch** / **Conjecture** / **False**. Pure reasoning, no computation. Inputs: `25-grid.md` (Entries 5–7: reformulation 6.1, Lemma 5.1, Prop 6.4, Conjecture 7.1, the layered charge), `20-gamma.md` (Thm 5.1, merge calculus).

## Plan
1. Set-up; the row/column form of a decomposition.
2. A shadow dichotomy valid for **all** decompositions: either $\gamma(a,b)\ge ab/(4(T-1))$, or at least $b/4$ terms have $A$-shadows holding $\ge T$ grid points, and symmetrically on $B$.
3. In the product class, a junk-rank bound generalising route 25's Lemma 5.1: $r\ge\lceil a/2\rceil\lceil b/2\rceil/(1+\rho_A)$.
4. What the conservation law would need, and where the attempt stops.

## 1. Set-up

Normal form (route 25 Entry 1): all supports lie in $H=O_A\times O_B$. $P\subset O_A$ ($\lvert P\rvert=a$) and $Q\subset O_B$ ($\lvert Q\rvert=b$) are affine bases, and the target is $\mathbf 1_{P\times Q}=w_a\otimes w_b$. Points of $O_A\setminus P$ are **$A$-junk**. For a term $X_l$, its **$A$-shadow** is $\pi_A(\mathrm{supp}X_l)$, a flat, and $s_l:=\lvert\pi_A(\mathrm{supp}X_l)\cap P\rvert$ is its $A$-grid size; $t_l$ is defined symmetrically. A flat of dimension $d$ holds at most $d+1$ grid points, and every set of grid points is affinely independent.

**Rows and columns (Proved).** For $x\in O_A$, $(\langle x\rvert\otimes I)X_l$ is a stabilizer vector, nonzero iff $x$ lies in the $A$-shadow. So:
- for $p\in P$ the nonzero row slices sum to $w_b$, and at least $\lceil b/2\rceil$ are nonzero;
- for junk $x$ they sum to $0$.

The same holds for columns.

## 2. The shadow dichotomy (all decompositions)

**Theorem 2.1 (Proved).** Let $w_a\otimes w_b=\sum_{l\le r}X_l$ be any decomposition into stabilizer vectors, and for $T\ge2$ let $N_A(T)=\#\{l:s_l\ge T\}$. Then
$$\#\{l:s_l<T\}\ \ge\ \frac{a\,(\lceil b/2\rceil-N_A(T))}{T-1}.$$
Hence **either $N_A(T)\ge b/4$, or $r\ge ab/(4(T-1))$.** The symmetric statement holds with $N_B(T)=\#\{l:t_l\ge T\}$. So a decomposition with $r<ab/(4(T-1))$ has **at least $b/4$ terms with $A$-grid size $\ge T$ and at least $a/4$ terms with $B$-grid size $\ge T$.**
*Proof.* For each $p\in P$, row $p$ has $\ge\lceil b/2\rceil$ living terms, of which at most $N_A(T)$ have $s_l\ge T$. So $\ge\lceil b/2\rceil-N_A(T)$ living terms have $s_l<T$. Summing over $p$ counts each such term $s_l\le T-1$ times. $\square$

**Corollary 2.2 (Proved).** If $r\le ab/f$ with $f=f(a,b)\to\infty$, then at least $b/4$ terms have $A$-shadows containing $\ge f/4$ grid points, hence $A$-shadow dimension $\ge f/4-1$ and at least $2^{f/4-1}-f/4$ $A$-junk points in their shadows. Symmetrically on $B$. (Take $T=f/4+1$.)

**Reading.** This is stronger than route 6's support-dimension statement ("some term has dimension $\ge\sqrt{n^2/r}$"). It says a sub-quadratic decomposition needs **linearly many** terms with **growing** grid shadows on **both** sides. So a quadratic lower bound is equivalent to showing that $\Omega(a+b)$ terms with large grid shadows on both sides cannot coexist cheaply. The record constructions sit exactly on this boundary:
- the $K_{3,3}$ recursion uses $s_l,t_l\le3$, and is quadratic;
- the product of two sieves, $(\tfrac12\mathbf 1+\tfrac12\sigma-J_a)\otimes(\tfrac12\mathbf 1+\tfrac12\sigma-J_b)$, has $\approx\chi(J_b)$ terms with $s_l=a$. It still carries $\chi(J_a)\chi(J_b)$ junk terms, which is presumably quadratic.

## 3. Product class: the junk-rank bound

Group a product decomposition by $B$-ray: $w_a\otimes w_b=\sum_{\psi\in\Psi}a_\psi\otimes\psi$ (distinct rays), so $r\ge\sum_\psi\chi(a_\psi)$. Let $K_B=\{\mu:\sum_\psi\mu_\psi\psi=0\}$ and $\Lambda=\{\lambda:\sum\lambda_\psi\psi=w_b\}$, an affine space over $K_B$. The matrix $A_{x\psi}=a_\psi(x)$ has row $x$ in $w_a(x)\lambda+K_B$ for any $\lambda\in\Lambda$. Define the **$A$-junk rank**
$$\rho_A:=\min_{\lambda\in\Lambda}\mathrm{rank}\big(A-w_a\lambda^T\big)\ \le\ \dim K_B .$$
(At junk rows the matrix $A-w_a\lambda^T$ is just $A$, so $\rho_A\ge$ the rank of the junk block of $A$.)

**Theorem 3.1 (Proved).** $r\ \ge\ \lceil a/2\rceil\cdot\Big\lceil\dfrac{\lceil b/2\rceil}{\rho_A+1}\Big\rceil$, and symmetrically with $\rho_B$.
*Proof.* Fix $\lambda$ attaining $\rho=\rho_A$ and write $A-w_a\lambda^T=\sum_{i\le\rho}e_i\kappa_i^T$ with $e_i$ linearly independent. Every row lies in $K_B$, so each $\kappa_i\in K_B$ (isolate coefficients using rows at which the $e_i$ are independent). Thus $a_\psi=\lambda_\psi w_a+\sum_i\kappa_{i\psi}e_i\in U:=\mathrm{span}(w_a,e_1,\dots,e_\rho)$, $\dim U\le\rho+1$.
- For any functional $\eta$ on $U$: $\sum_\psi\eta(a_\psi)\psi=\eta(w_a)w_b$. So if $\eta(w_a)\ne0$, at least $\lceil b/2\rceil$ of the $\eta(a_\psi)$ are nonzero.
- Greedy step: while $w_a\in\mathrm{span}\{a_\psi:\psi\in R\}$ ($R$ = remaining rays), remove a minimal $I\subseteq R$ with $w_a\in\mathrm{span}(a_I)$; then $\lvert I\rvert\le\rho+1$.
- When this stops there is an $\eta$ on $U$ with $\eta(w_a)=1$ and $\eta\equiv0$ on $a_R$. So at least $\lceil b/2\rceil$ rays were removed, and there are at least $\lceil b/2\rceil/(\rho+1)$ disjoint sets $I$.
- Each $I$ has $w_a=\sum_{I}\mu_\psi a_\psi$, so $\sum_{\psi\in I}\chi(a_\psi)\ge\chi(w_a)=\lceil a/2\rceil$. $\square$

$\rho_A=0$ is route 25's Lemma 5.1 (independent $B$-factors give pairing). **Any product decomposition with bounded junk rank on either side is quadratic:** $r\ge ab/(4(\rho+1))$. This is the first quadratic bound for a class defined by the dependency structure rather than by support size.

**Calibration (Proved by inspection).** In the $K_{3,3}$ recursion (route 25 Thm 4.2) the columns of $A$ are:
- $X=\tfrac12\sum_p\mathbf 1_{O(U_p)}$ (for every ray $\mathbf 1_{O(V_q)}$);
- $Y=\tfrac12\sum_p\sigma_{U_p}$;
- the junk-layer pieces $-(\delta_{1_{U_p}}+\delta_{1_{U_{p'}}})$ (for the junk-line rays).

If the junk grid $W_s\otimes W_t$ is itself paired, every junk-line ray $\{1_{V_q},1_{V_{q'}}\}$ collects the same $A$-part $-J$, $J=\sum_p\delta_{1_{U_p}}$. So the columns of $A$ take only the three values $X$, $Y$, $-J$, with $X+Y=w_a+J$. Hence $\mathrm{rank}(A-w_a\lambda^T)\le3$ and $\rho_A\le3$, and Theorem 3.1 gives $r\ge\lceil a/2\rceil\lceil b/2\rceil/4$ for this decomposition (the truth is $\approx ab/4$). In the same way:
- tensor products of two decompositions (pairing, sieve$\otimes$sieve) have $a_\psi\propto w_a$ for every ray, so $\rho_A=0$;
- iterating the recursion $k$ levels adds $O(1)$ to $\rho_A$ per level, so $\rho_A=O(\log a)$.

**So every known construction has junk rank $O(\log a)$, and Theorem 3.1 already certifies it to be $\Omega(ab/\log a)$.** A decomposition beating $ab/C$ for every constant $C$ would need junk rank $\to\infty$, i.e. many linearly independent junk patterns. That is a genuinely new mechanism, not a variant of the sieves.

## 4. Towards the conservation law: what is missing

Theorems 2.1 and 3.1 give two quadratic regimes: bounded grid shadows on one side, or bounded junk rank on one side. The second contains all known constructions. A general proof must treat decompositions with both
- (i) $\Omega(a+b)$ terms of large grid shadow on each side (Thm 2.1), and
- (ii) junk rank $\rho_A,\rho_B$ growing (Thm 3.1).

Combining them would need a **junk-cost lemma**: "each unit of junk rank costs $\Omega(b)$ terms", e.g. $r\ge c\,\rho_A\lceil b/2\rceil$. With Thm 3.1 this would give $r\ge\max\big(\tfrac{ab}{4(\rho+1)},\,c\rho\tfrac b2\big)\ge\Omega(b\sqrt a)$, a super-linear but not quadratic bound. Quadratic needs the self-similar form: the junk block of $A$ is itself (a Clifford image of) a smaller product problem, as in route 25's layering. For the recursion the junk block is exactly $W_s\otimes W_t$. What I can prove about the junk block in general:

**Lemma 4.1 (Proved).** The junk rows of $A$ satisfy $\sum_\psi a_\psi(x)\psi=0$. So the restriction $A_{\rm junk}$ is a product-type decomposition of the **zero** vector on $(O_A\setminus P)\times O_B$ whose $B$-factors are the rays $\Psi$. Its "rank" $\mathrm{rank}\,A_{\rm junk}\le\rho_A$ counts independent junk patterns.

To iterate one needs to recognise, inside an arbitrary $K_B$, a smaller grid target of size $\approx(\rho_A)\times(\text{something}\cdot b)$ whose decomposition is induced by the terms. In the recursion, the junk points $1_{U_p}$ are **affinely independent** and form a new grid. In general the junk patterns $e_i$ need not have affinely independent supports, and I found no canonical way to extract a grid. This is the gap route 25 identified ("$K_A\otimes K_B$ need not come from nested sieves"). I could not close it.

**Where the merge calculus helps (Sketch).** Every junk pattern must be killed. A Pauli kill (route 20 Lemma 1.2) that merges a junk point with a grid point produces a weighted grid, and one that merges junk with junk produces the next layer. A layering could therefore be defined by processing kills in order of label weight: weight-3 junk first (it arises only from triples of grid points, i.e. $K_{3,\cdot}$-type blocks), then weight 5, and so on. Each weight class would be a grid on "super-vertices" (odd sets). I did not make this rigorous. The difficulty is that a single term can carry junk of several weights, and a charge of $\tfrac14$ per point must then be split among layers.

## Summary

**Asked:** prove $\gamma_{\rm prod}(a,b)\ge\lceil a/2\rceil\lceil b/2\rceil-O(a+b)$, or any quadratic bound in the product class. **Not achieved.**

**Proved:**
1. **Shadow dichotomy (Thm 2.1), valid for all decompositions, not just products.** For every $T\ge2$, either $r\ge ab/(4(T-1))$, or at least $b/4$ terms have $A$-shadow grid size $\ge T$ and at least $a/4$ have $B$-shadow grid size $\ge T$. So a sub-quadratic decomposition needs linearly many terms with growing grid shadows (hence exponentially many junk points) on both sides (Cor 2.2). This strengthens route 6's support-dimension statement from "one term" to "$\Omega(a+b)$ terms".
2. **Junk-rank bound (Thm 3.1), product class.** $r\ge\lceil a/2\rceil\lceil\lceil b/2\rceil/(\rho_A+1)\rceil$, with $\rho_A$ the rank of the junk-correction matrix (dependencies among $B$-factors actually used at junk rows). Bounded junk rank on either side gives $r\ge ab/(4(\rho+1))$; this generalises route 25's Lemma 5.1 ($\rho=0$).
3. **Calibration.** Every known construction has small junk rank:
   - pairing and tensor products of decompositions: $\rho_A=0$;
   - one level of the $K_{3,3}$ recursion with a paired junk layer: $\rho_A\le3$;
   - the full recursion: $O(\log a)$ (Sketch).

   So Thm 3.1 certifies $\Omega(ab)$, respectively $\Omega(ab/\log a)$, for all of them. **A decomposition that is sub-quadratic by more than a constant factor must use unboundedly many linearly independent junk patterns**, a mechanism absent from all constructions so far.

**The gap.** A "junk-cost" lemma ($\Omega(b)$ terms per unit of junk rank) would give $\Omega(b\sqrt a)$. The conservation law (quadratic) needs to extract a smaller grid from an arbitrary junk-dependency structure. In the recursion that grid is affinely independent; in general I found no canonical extraction. The plausible route is layering by junk-label weight via the merge calculus (§4, Sketch).

**Most promising next step.** Prove the junk-cost lemma in the sub-class where all $A$-factors are grid-generated ($\mathrm{supp}\,\phi=\mathrm{aff}(\mathrm{supp}\,\phi\cap P)$, true in every known construction). There the junk labels are odd subsets of the factor's grid set, so weight-3 junk points are exactly triples, and the first layer is a well-defined grid on triples.

---

# Part 2: the grid-generated class

## 5. Correction: grid generation excludes the record constructions

Call a product term $\phi\otimes\psi$ **grid-generated (GG)** if $\mathrm{supp}\,\phi=\mathrm{aff}(U)$ with $U=\mathrm{supp}\,\phi\cap P$, and likewise $\mathrm{supp}\,\psi=\mathrm{aff}(V)$. In barycentric labels, $\mathrm{aff}(U)$ is the set of odd subsets of $U$, and $\phi$ is a full-support stabilizer function on it.

**Correction to Part 1 (False as stated there).** "Every known construction is grid-generated" is wrong. The junk-killing terms have **no** grid points:
- in the $\gamma(3,3)$ identity, the term $-\delta_{1_U}\otimes\delta_{1_V}$;
- in the $K_{3,3}$ recursion, the whole junk layer.

Their supports are affine hulls of their **minimal-weight** points (labels of size 3). The class that contains all constructions is therefore the **level-generated** class: $\mathrm{supp}\,\phi=\mathrm{aff}(\text{points of }\mathrm{supp}\,\phi\text{ of minimal label size})$, and likewise for $\psi$. It contains:
- sieves on $\mathrm{aff}(U)$ (minimal points are the singletons);
- junk lines $\{1_{U_p},1_{U_{p'}}\}$;
- next-level sieves on $\mathrm{aff}\{1_{U_{p}}\}$.

So the $\tfrac14$ law, if true, lives in the level-generated class; pure GG is strictly smaller.

**Proposition 5.1 (Sketch; the key cases are written out).** $\gamma_{\rm GG}(3,3)=4>3=\gamma(3,3)$.
- The sieve pair $\tfrac12\mathbf 1\otimes\mathbf 1+\tfrac12\sigma\otimes\sigma$ leaves the junk $(1_U,1_V)$. A third GG term covering it must have full support on $\mathrm{aff}(U)\times\mathrm{aff}(V)$. It is then nonzero at the junk points $(e_i,1_V)$, where the sieve pair already vanishes ($\tfrac12(1+\sigma(e_i)\sigma(1_V))=\tfrac12(1-1)=0$). ✗
- With all $\lvert U_l\rvert=\lvert V_l\rvert=2$ and 3 terms, row counting forces the $U$'s and $V$'s to be the three pairs. Each term then has constant modulus 1 (it has singly covered grid points). At doubly covered points two units must sum to 1, which needs phases $e^{\pm i\pi/3}$, incompatible with value 1 at the singly covered points. ✗

I did not write out the mixed size patterns.

So in pure GG the natural conjecture is **pairing-exact**: $\gamma_{\rm GG}(a,b)=\lceil a/2\rceil\lceil b/2\rceil$. The $K_{4,4}$ decomposition $\tfrac14(1+\sigma)\otimes(1+\sigma)$ is GG and equals pairing, because $\tfrac12(1+\sigma)=W_4$ exactly on $\mathrm{aff}$ of 4 points: labels of size 3 have $e_2=3$ odd.

## 6. The top-label lemma (GG)

**Lemma 6.1 (Proved).** In a GG decomposition, let $s^\ast=\max_l\lvert U_l\rvert$ be odd, $s^\ast\ge3$, and $G_U=\{l:U_l=U\}$ for a set $U$ of size $s^\ast$. Then
$$\sum_{l\in G_U}c_l\,\phi_l(U)\,\psi_l=0 \qquad(\text{as a }B\text{-vector}).$$
So such terms come in groups of $\ge2$ whose $B$-factors are linearly dependent with all coefficients nonzero. (For even $s^\ast$ the same holds at the labels $U\setminus u$, summed over the terms with $U_l\supseteq U\setminus u$.)
*Proof.* At $(U,M)$, for any $B$-label $M$ (junk, since $\lvert U\rvert\ge3$), only terms with $U\subseteq U_l$ are nonzero, and maximality forces $U_l=U$. The GG values $\phi_l(U)$ are nonzero (full support). $\square$

**What it gives, and what it does not.** In GG every $A$-junk point of a top-level term must be cancelled by terms with the same top grid set. So GG decompositions have no cheap junk killers, which is why (Prop 5.1) the $K_{3,3}$ saving disappears. I could not turn Lemma 6.1 into an induction. Rewriting the group with its dependency ($\sum_{G_U}c_l(\phi_l-\phi_{l_0})\otimes\psi_l$) does not lower the term count, and restrictions to $\mathrm{aff}(U\setminus u)$ shrink grid sets without killing terms. **$\gamma_{\rm GG}(a,b)\ge\lceil a/2\rceil\lceil b/2\rceil-O(a+b)$ remains a Conjecture.**

## 7. What fails without grid generation

1. All known savings below pairing come from **junk-only terms** (supports inside the junk, generated by weight-3 labels): the $\delta\otimes\delta$ of $\gamma(3,3)$ and the junk layer of the recursion. GG forbids them, and then the one saving mechanism we know disappears (Prop 5.1).
2. In the level-generated class a term has a level $(m,n)$ (minimal $A$- and $B$-label sizes). The natural layered statement is Conjecture 7.1 of route 25 refined as follows: **each term of level $(m,n)$ carries at most one unit of charge, where points of label sizes $(m,n)$ count $\tfrac14$ and the junk it leaves at higher levels is handed down at $\tfrac14$ per point.**
   - For $m=n=1$ terms, Lemma 3.1 of route 25 (level sets $e\le8+2j$) is the single-level version.
   - For the handing-down, one needs the level-$(3,3)$ points $\{1_{U}\oplus1_{V}\}$ that actually occur to form an affinely independent grid. This holds in the recursion (disjoint triples). In general, overlapping triples ($\lvert U\cap U'\rvert=1$ or 2) give affinely **dependent** junk points, e.g. $1_{123}+1_{145}+1_{246}+1_{356}=0$ (a Fano-type configuration).
   - Dependent junk is exactly where a junk-only term could cover 4 junk points with one plane, i.e. kill junk at $\tfrac14$ per point. Route 25 Entry 5 checked that the natural 3-flat arrangements are impossible, but the plane case is the break-even case.
3. So the obstruction, outside GG, is **affinely dependent junk configurations from overlapping sieve blocks**. A proof of the $\tfrac14$ law must show that the grid cost of producing such configurations (overlapping $K_{3,3}$ blocks share edges and lose surplus by route 25's slack lemma) outweighs the cheaper junk killing. I did not prove this.

## Summary 2

**Asked:** make the layered $\tfrac14$ charge rigorous in the grid-generated class. **Not achieved.** What changed:
1. **Correction (False in Part 1).** "Every known construction is grid-generated" is wrong: the junk-killing terms ($\delta\otimes\delta$ in $\gamma(3,3)$, the junk layer of the recursion) have no grid points. The class containing all constructions is the level-generated one (support = affine hull of minimal-label points). **Thm 3.1's calibration is unaffected**, since it never used grid generation.
2. **In pure GG the sub-pairing saving disappears:** $\gamma_{\rm GG}(3,3)=4$ (Sketch; main cases written out), and $K_{4,4}$ is GG but pairing-exact. Conjecture: $\gamma_{\rm GG}(a,b)=\lceil a/2\rceil\lceil b/2\rceil$.
3. **Top-label lemma (Proved, Lemma 6.1).** Terms of maximal odd grid size come in groups with the same grid set and dependent $B$-factors (all coefficients nonzero). No induction came out of it.
4. **What fails without GG (§7).** Junk-only terms are the only known saving mechanism. The layered charge needs the junk points produced at level $(3,3)$ to form an affinely independent grid. Overlapping sieve blocks produce affinely dependent (Fano-type) junk, which a single plane term could kill at exactly the break-even rate $\tfrac14$. Proving that overlap costs more grid surplus than it saves in junk (via route 25's slack lemma $e\le8+2j$) is the precise missing step.

**Most promising next step:** the two-level problem. Take decompositions whose terms are level $(1,1)$ sieves plus level-$(3,3)$ junk terms only. Prove $\ge\tfrac14$ per grid point there by combining the slack lemma with a count of affine dependencies among triple-junk points. This is a finite-type statement about triple systems.

---

# Part 3: the two-level problem and a rigorous layered charge

## 8. The template, transplanted

Route 36 Thm 4.1 transplants verbatim to the grid. **Proposition 8.1 (Proved).** Let $\mathbf 1_E=\sum_{i\le s}\mathbf 1_{T_i}+\rho$ with:
- $T_i$ quadric level sets on flats in $H$, each costing 2 terms, with $E_i=T_i\cap E$ pairwise disjoint;
- $F$ the fresh edges and $J_i=T_i\setminus E$ pairwise disjoint and disjoint from $F$;
- $\sigma_i:=8+2\lvert J_i\rvert-e_i\ge0$ (route 25 Lemma 3.1).

Then $\lvert E\rvert-4\,\mathrm{cost}\le2\tau_2(R)-f-\sum_i\sigma_i$, where $R$ is the even relation code of $F\sqcup\bigcup J_i$.
*Proof.* $\lvert E\rvert=8s+2j-\sum\sigma_i+f$, and $\chi(\rho)\ge(j+f-\tau_2)/2$ by route 36 Thm 1.2. $\square$

This is useless for dense packings for the same reason as in route 36 (Prop 5.1 there: restriction bounds are capped by the dimension). For the recursion, the junk is a grid with $\dim R=(s-1)(t-1)$. **The right tool one level up is not the restriction bound but the grid problem itself**, so the proof must be an induction on levels. The next two sections make this rigorous.

## 9. The strong slack lemma

**Lemma 9.1 (Proved).** Let $K$ be a cluster of at most 2 terms with common support, whose nonzero set $T_K$ is a flat or a quadric level set on a flat inside $H$. Put $e_K=\lvert T_K\cap(P\times Q)\rvert$ and $j_K=\lvert T_K\rvert-e_K$. Then
$$e_K\ \le\ 4\lvert K\rvert+j_K .$$
Equality holds for $C_4$ (a plane), for the $K_{2,3}$-hull (3-flat: $6=4+2$), for $K_{2,4}$ ($8=8+0$) and for the $K_{3,3}$ sieve ($9=8+1$). The numerical bounds are also tight at $d=5,6$, but I did not check whether those cases are realised.
*Proof.* Equivalently $2e\le4\lvert K\rvert+\lvert T\rvert$, with inputs $e\le\min(\lvert T\rvert,M_b(d))$ (route 25 Entry 1).
- **Single flats** ($\lvert K\rvert=1$, $T$ a $k$-flat): $2M_b(k)\le4+2^k$, i.e. $2,4,8,12,18,24,32,40,50\le5,6,8,12,20,36,68,132,260$ for $k=0..8$. Beyond that the left side is quadratic and the right exponential.
- **Level sets** ($\lvert K\rvert=2$), $2e\le8+\lvert T\rvert$, case by case as in route 25 Lemma 3.1:
  - $d\le3$: $e\le6$, and $2e\le e+\lvert T\rvert\le8+\lvert T\rvert$ when $e\le8$;
  - $d=4$, $\lvert T\rvert=6,8,10,12$ with $e\le\lvert T\rvert$ and $e\le9$: $12\le14$, $16\le16$, $18\le18$, $18\le20$;
  - $d=5$: $\lvert T\rvert=12$ has $e\le10$ (route 25 excludes 11, 12): $20\le20$; $\lvert T\rvert\ge16$ has $e\le12$: $24\le24$;
  - $d=6$: non-flat level sets have $\lvert T\rvert\ge24$ and $e\le16$: $32\le32$;
  - $d\ge7$: $2M_b(d)\le8+3\cdot2^{d-3}$ ($40\le56$, $50\le104$, …). $\square$

This is route 25's $e\le8+2j$ with the junk counted **once**, which is the form a "$\tfrac14$ handed down per junk point" charge needs.

## 10. The layered class: efficiency 4 exactly

**Definition.** A decomposition of a bipartite $\mathbf 1_E$ ($E\subseteq P_0\times Q_0$) is **layered** if its terms split into levels $\ell=0,1,\dots,L$ such that:
- Level $\ell$ has a point set $T_\ell=P_\ell\times Q_\ell$ with $P_\ell$, $Q_\ell$ affinely independent. $T_0$ is the grid.
- Level-$\ell$ terms are either **honest singles** (support inside $T_\ell$), or **$K_{2,4}$-pairs** (inside $T_\ell$), or **$K_{3,3}$-sieve pairs** on blocks $U\times V$ ($U\subseteq P_\ell$, $V\subseteq Q_\ell$ triples). The blocks are pairwise edge-disjoint, the $A$-triples used at level $\ell$ are pairwise equal or disjoint, and so are the $B$-triples.
- $P_{\ell+1}=\{1_U\}$ and $Q_{\ell+1}=\{1_V\}$ over the triples used at level $\ell$. These are affinely independent, since disjoint odd labels have nonempty symmetric differences. The level-$(\ell+1)$ terms decompose the junk.

The class contains the $\gamma(3,3)$ identity, the whole $K_{3,3}$ recursion of route 25 Thm 4.2 at all depths, pairing, and $K_{4,4}$-type $K_{2,4}$ pieces.

**Theorem 10.1 (Proved).** Every layered decomposition has $r\ge\lvert E\rvert/4$.
*Proof.* Let $m_\ell$ be the number of points of $T_\ell$ where the level-$\ell$ target is nonzero ($m_0=\lvert E\rvert$), $h_\ell$ the number of singles plus $K_{2,4}$-pair terms at level $\ell$, and $s_\ell$ the number of $K_{3,3}$ pairs.
- Every target point of level $\ell$ is covered by a level-$\ell$ piece: level-$\ell'$ terms with $\ell'\ne\ell$ live in $T_{\ell'}$, which is disjoint from $T_\ell$ since label weights differ. Honest singles cover $\le4$ points (a flat inside a product of affinely independent sets has dimension $\le2$, route 25 Entry 1), $K_{2,4}$ pairs cover 8 with 2 terms, and $K_{3,3}$ pairs cover 9. So $m_\ell\le4h_\ell+9s_\ell$.
- Edge-disjoint blocks have distinct junk points, so the level-$(\ell+1)$ target has $m_{\ell+1}=s_\ell$ nonzero points, each $\pm1$.
- Hence $4(h_\ell+2s_\ell)\ge m_\ell-m_{\ell+1}$. Summing over $\ell$, with $m_{L+1}=0$, gives $4r\ge m_0$. $\square$

**Corollary 10.2.** Within the layered class, **$\gamma(a,b)\ge ab/4$ exactly**, and the constructions of route 25 are optimal up to rounding. This is the conservation law "$\tfrac14$ per grid point, $\tfrac14$ handed down per junk point" made rigorous. The inequality $4\cdot2\ge9-1$ is Lemma 9.1's equality case for $K_{3,3}$.

## 11. Overlapping triples: what survives and what is missing

Now drop "pairwise equal or disjoint", keeping edge-disjoint $K_{3,3}$ blocks. The junk set $J=\{(1_{U_i},1_{V_i})\}$ is no longer a product of affinely independent sets. Pasch-type $A$-triples give dependencies, e.g. $1_{123}+1_{145}+1_{246}+1_{356}=0$.

**Lemma 11.1 (planes in the junk; Proved).** Four junk points are coplanar iff, up to swapping $A$ and $B$, their $A$-triples are $\{X,X,Y,Y\}$ with $X\cap Y=\emptyset$ and their $B$-triples are two splits of one 6-set ($V_1\sqcup V_2=V_3\sqcup V_4$). The grid rectangle is the case $V_3=V_1$.
*Proof.* Coplanarity means $\sum u_i=0$ and $\sum v_i=0$, i.e. both families cover every point an even number of times. For four triples this means one of:
- (i) $\{X,X,Y,Y\}$;
- (ii) pairwise intersecting (Pasch, or a common point);
- (iii) two splits of a 6-set.

Edge-disjointness says: $U_i\cap U_j\ne\emptyset\Rightarrow V_i\cap V_j=\emptyset$, and conversely. Pattern (ii) on one side forces pairwise disjoint triples on the other, whose sum is nonzero. ✗ If the $A$-side is (i) with $X\cap Y\ne\emptyset$ (or $X=Y$), then $V_1$ is disjoint from $V_2,V_3,V_4$ yet must be covered twice. ✗ So one side is (i) with $X\cap Y=\emptyset$, and the other is forced into (iii), or into (i) (the rectangle). $\square$

**Lemma 11.2 (no 3-flat inside the junk; Proved).** No eight junk points form a 3-flat.
*Proof.* On a 3-flat, the $A$- and $B$-projections are affine maps with kernels $K_A$, $K_B$ satisfying:
- $K_A\cap K_B=0$, since the points are distinct;
- $\dim K_A,\dim K_B\le1$, since a plane with a single $A$-image would have four equal $A$-triples, forbidden by Lemma 11.1.

By Lemma 11.1, each of the seven 2-dimensional direction subspaces must contain exactly one of $K_A$, $K_B$: an image of size 2 on one side, size 4 on the other. A 1-dimensional kernel lies in exactly 3 of the 7 subspaces, and the span of $K_A,K_B$ contains both. So at most $3+3-1<7$ subspaces are served. ✗ $\square$

**Consequence.** Honest singles on the junk layer still cover $\le4$ junk points each, i.e. $\tfrac14$ per point, break-even, even with overlapping triples. Pasch dependencies create no plane (Lemma 11.1(ii) is excluded). The only planes are rectangles and the new "split rectangles". **What is still missing** for $r\ge\lvert E\rvert/4$ with arbitrary edge-disjoint $K_{3,3}$ blocks is the analogue of Lemma 9.1 on the junk layer. That needs the maximal number of junk points in a $d$-flat and the structure of level sets there, for $d\ge4$, when the junk is not a product grid. With Lemmas 11.1–11.2 the counts for $d\le3$ are the product ones (planes $\le4$, no 3-flat fully inside). I did not do $d\ge4$.

**What fails more generally.** Sieve pieces other than $K_{3,3}$ and $K_{2,4}$ (the $d=5,6$ level sets of Lemma 9.1) leave junk of mixed label weights. Such junk does not form a single next-level grid, and the layer structure itself has to be generalised. Clusters of $\ge3$ terms with a common support (route 26's clusters) are also outside Lemma 9.1.

## Summary 3

**Asked:** the two-level problem ($K_{3,3}$-type sieves plus level-$(3,3)$ junk terms), and at least $\tfrac14$ term per grid point.

**Proved.**
1. **Strong slack lemma (Lemma 9.1).** Every single flat and every quadric level set on a flat inside $H$ satisfies $e_K\le4\lvert K\rvert+j_K$, i.e. junk is counted **once** (route 25 had $e\le8+2j$). It is tight for $C_4$, the $K_{2,3}$-hull, $K_{2,4}$ and the $K_{3,3}$ sieve.
2. **Rigorous layered charge (Thm 10.1).** Take any layered decomposition: honest singles, $K_{2,4}$ pairs and edge-disjoint $K_{3,3}$ sieves at each level, with triples at each level pairwise equal or disjoint, the junk forming the next level's grid. For these, $r\ge\lvert E\rvert/4$ **exactly**. The proof telescopes $4(h_\ell+2s_\ell)\ge m_\ell-m_{\ell+1}$. The class contains every known construction: the $\gamma(3,3)$ identity, route 25's full recursion, pairing and $K_{4,4}$. Within it, **$\gamma\ge ab/4$ and the $K_{3,3}$ recursion is optimal.**
3. **Overlapping triples (Lemmas 11.1, 11.2).**
   - Four junk points are coplanar only in rectangles or "split rectangles"; Pasch dependencies never make planes.
   - No 3-flat lies inside the junk.
   - So honest junk-killing still costs $\ge\tfrac14$ per point.
4. **Template transplant (Prop 8.1).** $\lvert E\rvert-4\,\mathrm{cost}\le2\tau_2(R)-f-\sum\sigma_i$. It is useless for dense junk, which is why the induction on levels, not the restriction bound, is the right tool.

**Not proved.** The general two-level statement with overlapping triples. It needs the Lemma 9.1 analogue on a non-product junk layer, i.e. junk-point counts in $d$-flats for $d\ge4$. Sieves with mixed-weight junk ($d=5,6$ level sets) and clusters of $\ge3$ terms also need a generalised layering. **So route 25's Conjecture 1.1 is now proved exactly for the layered class and open outside it.**

**Next step:** the junk-point count $\lvert F\cap J\rvert\le M_b(\dim F)$ for flats $F$ against the junk of edge-disjoint $K_{3,3}$ families (Lemmas 11.1–11.2 give $\dim F\le3$). With that, Thm 10.1 extends to all edge-disjoint $K_{3,3}$ families by the same telescoping.

---

# Part 4: junk counts in flats, and how far the telescoping goes

Setting: $J=\{(1_{U_i},1_{V_i})\}$ is the junk of pairwise edge-disjoint $K_{3,3}$ blocks. For two distinct junk points, **meeting $A$-triples (or equal ones) force disjoint $B$-triples**, and vice versa. For a flat $F$ let $d_A=\dim\pi_A(F)$ and $d_B=\dim\pi_B(F)$.

What the telescoping needs at level 1 is Lemma 9.1 with $J$ in place of the grid:
- flats: $\lvert F\cap J\rvert\le2+2^{d-1}$;
- level sets: $\lvert T\cap J\rvert\le4+\lvert T\rvert/2$.

The grid values $M_b(d)$ are stronger than needed for large $d$.

## 12. Junk counts

**Lemma 12.1 (3-flats; Proved).** A 3-flat contains at most 6 junk points ($=M_b(3)$). If it contains exactly 6, one projection (say $A$) has kernel $\langle p+q\rangle$, where $p,q$ are the two non-junk points, and the junk is three $A$-fibres of size 2: a "$K_{2,3}$-hull" pattern.
*Proof.*
- **Seven or more.** The 7 planes avoiding one non-junk point cover all 7 direction subspaces. By Lemma 11.1 each such plane has exactly one of $K_A$, $K_B$ in its direction space. A plane with $A$-kernel of dimension 2 would have four equal $A$-triples, which is excluded. This is the contradiction of Lemma 11.2.
- **Exactly six.** Only the 3 direction subspaces containing $\delta=p+q$ carry full-junk planes. A short check shows the only consistent kernels are $K_A=\langle\delta\rangle$, $K_B=0$ (or the reverse); two distinct 1-dimensional kernels leave the third subspace through $\delta$ empty. $\square$

**Lemma 12.2 (general flats; Proved).** $\lvert F\cap J\rvert\le3(d_A+1)(d_B+1)\le3(d+1)^2$.
*Proof.* Let $\mathcal D\subseteq F\cap J$ be maximal with pairwise disjoint $A$-triples. Their $A$-parts are affinely independent in $\pi_A(F)$, so $\lvert\mathcal D\rvert\le d_A+1$, and the union $W$ of their triples has $\le3(d_A+1)$ points. Every junk point in $F$ has an $A$-triple meeting $W$. For fixed $w\in W$, the junk points whose $A$-triple contains $w$ pairwise meet on $A$, hence are pairwise $B$-disjoint and affinely independent in $\pi_B(F)$: at most $d_B+1$ of them. $\square$

**Consequence (Proved).** The level-1 slack inequality $e_K\le4\lvert K\rvert+j_K$ (junk points of $J$ as targets, other points as new junk) holds:
- for single flats of dimension $\le3$ (Lemmas 11.1, 11.2, 12.1: $1,2,4,6\le$ the grid values) and of dimension $\ge10$ ($3(d+1)^2\le2+2^{d-1}$);
- for level sets on flats of dimension $\le3$ (then $e\le6$ and $\lvert T\rvert\le8$) and of dimension $\ge12$ ($3(d+1)^2\le4+3\cdot2^{d-4}$, using $\lvert T\rvert\ge3\cdot2^{d-3}$ for non-flat level sets).

**The gap $4\le d\le11$ is open.** Double counting over hyperplanes gives only $\lvert F\cap J\rvert\le12$ for 4-flats (versus the needed 10, grid value 9). Closing it needs the structure of 6-junk 3-flats (Lemma 12.1) glued across a 4-flat, and similar finite checks up to $d=11$. It is a finite problem, but a large one by hand.

## 13. How far can the telescoping go?

**What the argument really uses.** Thm 10.1 needs, at every level $\ell$:
- (a) the target points of level $\ell$ satisfy the cluster slack inequality $e_K\le4\lvert K\rvert+j_K$ for every cluster touching them;
- (b) every non-target point a cluster touches (its $j_K$) becomes a target point of a later level, and is counted there once;
- (c) clusters have $\le2$ terms with common support (for Lemma 9.1).

**Obstructions, in order of severity.**
1. **Overlapping $K_{3,3}$ blocks** (this Part). This affects (a) only at level 1, and only for $4\le d\le11$, which is finite. What remains is whether their second-level junk again has product-like counts. That is plausible but open, because the recursion of Lemma 12.2 loses a constant factor each level.
2. **Clusters of $\ge3$ terms with a common support.** Their nonzero sets are not level sets. Route 26's cluster calculus would be needed, and I have no slack lemma for them.
3. **Huge sieves**, i.e. level sets on flats of dimension $\gg1$ (e.g. $\tfrac12(\mathbf 1+\sigma)$ on $O_A$ with junk $J_a$ at all label weights $\equiv1\bmod4$). Here (a) holds with enormous slack ($e\le$ poly$(d)$, $j\approx2^{d-1}$). But (b) fails badly: the junk is exponentially large and affinely very dependent. The product of two sieves hands down about $2^{a}b$ junk points, yet the next level kills them with $O(\chi(J_a)\chi(J_b))$ terms, far below $\tfrac14$ per point. **A point-count charge is simply the wrong potential for huge sieves.** The telescoping must charge junk by rank, as in route 36's $\tau_2$, not by cardinality.

**Is obstruction 3 the same as route 21's huge-sieve case?** Yes. In both, a single high-dimensional sieve is individually inefficient, since Lemma 9.1 and route 4's slack lemma give it large $j$. It can only pay off if its junk, of exponential size but linear dimension, is cancelled at a rate far below $\tfrac14$ (resp. $\tfrac12$) per point. Bounding that cost from below is a rank bound on a highly dependent point configuration. That is exactly route 36 §6.4's barrier: restriction bounds are capped by $\dim\mathrm{aff}$, and a bound linear in the number of junk points would be quadratic in the dimension. So the telescoping reduces the general product-class conjecture to the dense-junk problem, the same wall as for $D^n_2$.

**What would suffice.** A **rank-weighted** layered charge: charge $\tfrac14$ per grid point, and hand down junk at weight $\tfrac14\cdot$(its contribution to the affine dimension, or to $\tau_2$) rather than per point. For layered families the junk is affinely independent, so this coincides with Thm 10.1. For huge sieves it matches the real cost. The needed per-cluster inequality becomes
$$e_K\le4\lvert K\rvert+(\text{dimension handed down}).$$
It is false for single clusters ($e$ grows with the flat), so the charge must be amortised across clusters. That is the missing idea.

## Summary 4

**Proved.**
1. **3-flats hold $\le6$ junk points** of an edge-disjoint $K_{3,3}$ family, which equals the grid value $M_b(3)$. Six forces a $K_{2,3}$-hull pattern (Lemma 12.1).
2. **General bound** $\lvert F\cap J\rvert\le3(d_A+1)(d_B+1)$ (Lemma 12.2), by a transversal plus the rule "meeting on one side means disjoint on the other".
3. **Consequence.** The level-1 slack inequality holds for flats of dimension $\le3$ or $\ge10$, and for level sets on flats of dimension $\le3$ or $\ge12$.

**Open.** Dimensions $4$–$11$ (a finite check; double counting gives 12 where 10 is needed for 4-flats), and the second-level junk of overlapping families. So **Thm 10.1 is not yet extended to all edge-disjoint $K_{3,3}$ families**; the extension is reduced to a finite range of flat dimensions plus a recursion.

**Assessment.** The telescoping handles overlap and cluster size in principle. It cannot handle huge sieves: their junk is exponential in size but linear in dimension, and the per-point charge must be replaced by a rank charge. That is exactly the dense-junk / huge-sieve barrier of route 21 and route 36 §6.4, the slope-in-dimension wall. The layered class (Thm 10.1) is the natural maximal class where a point-count potential works.

---

# Part 5: the finite range, $d=4$ and beyond

Notation as in Part 4: $S=F\cap J$; $K_A,K_B\le\mathrm{dir}(F)$ are the kernels of the two projections restricted to $F$, with $K_A\cap K_B=0$. For a 3-flat $G\subseteq F$ with direction $E$, the kernels of the projections restricted to $G$ are $E\cap K_A$ and $E\cap K_B$.

## 14. Four-flats

**Lemma 14.1 (Proved).** A 4-flat contains at most **10** junk points.
*Proof.* Suppose $\lvert S\rvert\ge11$. For each of the 15 three-dimensional directions $E$, the two cosets of $E$ partition $F$ into 3-flats with $\le6$ junk points each (Lemma 12.1). So one coset has exactly 6. By Lemma 12.1 applied to it, $\{\dim(E\cap K_A),\dim(E\cap K_B)\}=\{1,0\}$ for **every** $E$.
- If $\dim K_A\ge2$, some $E$ (any $E\supseteq K_A$ when $\dim K_A=2$, all $E$ when $\dim K_A\ge3$) has $\dim(E\cap K_A)\ge2$. ✗ So $\dim K_A,\dim K_B\le1$.
- A nonzero vector lies in 7 of the 15 hyperplanes, and two independent vectors lie together in 3. So at most $(7-3)+(7-3)=8<15$ directions contain exactly one of the kernels. ✗ $\square$

**Lemma 14.2 (Proved).** No quadric level set of size 10 in a 4-flat consists entirely of junk points.
*Proof.* Otherwise $\lvert S\rvert\ge10$, so $S=T$ by Lemma 14.1. A quadric level set meets every 3-flat in an even number of points, since restrictions are quadric level sets in dimension 3. So every direction splits $10$ as $6+4$ (at most 6 per 3-flat). Every $E$ then has a 6-coset, and the proof of Lemma 14.1 applies verbatim. ✗ $\square$

**Corollary 14.3 (Proved).** The level-1 slack inequality $e_K\le4\lvert K\rvert+j_K$ holds for all clusters on 4-flats:
- flats: $e\le10=2+2^3$;
- level sets: $\lvert T\rvert\le8$ is trivial; $\lvert T\rvert=10$ has $e\le9$ (Lemma 14.2); $\lvert T\rvert=12$ has $e\le10$ (Lemma 14.1).

**So the open range shrinks to $5\le d\le11$.** Whether a 4-flat can hold exactly 10 junk points (grid value 9) is left open. When $\lvert S\rvert=10$ the kernel condition holds only on the directions with a $6{+}4$ split, and pairs $(\dim K_A,\dim K_B)=(2,0)$ allow up to 12 such directions, so the counting no longer closes.

## 15. Five-flats and the induction

**What $d=5$ needs.** Flats need $e\le18$. Non-flat level sets on a 5-flat have sizes $12,16,20,24$ and need $e\le10,12,14,16$ respectively.

**What averaging gives (Proved).** Pairing complementary 4-flats with Lemma 14.1 gives $\lvert S\rvert\le20$. That misses 18 for flats, and it says nothing useful for the level sets (e.g. $\lvert T\rvert=24$ needs 16).

**Why plain induction fails (Proved).** Hyperplane averaging yields $N(d)\le2N(d-1)$, where $N(d)$ is the maximum junk count in a $d$-flat. From $N(4)\le10$ this gives $N(d)\le10\cdot2^{d-4}=\tfrac58 2^d$, but flats need $\tfrac12 2^d+2$. **The deficit is a constant factor at every level**, so no induction on $d$ that uses only hyperplane sections and the per-level maximum can close $5\le d\le9$. (Lemma 12.2 takes over at $d\ge10$ for flats and $d\ge12$ for level sets.)

**What would close it.** A structure theorem for near-extremal $d$-flats, like Lemma 12.1 for $d=3$: "6 junk points force a kernel $\langle p+q\rangle$ and a fibre decomposition". The natural conjecture is the grid one:

> **Conjecture 15.1.** $\lvert F\cap J\rvert\le M_b(d)=\lfloor(d+2)^2/4\rfloor$ for every $d$-flat, with extremal configurations the junk images of product grids $\{1_{U_i}\}\times\{1_{V_j}\}$ of pairwise disjoint triples.

It holds for $d\le3$ and is off by at most 1 at $d=4$. It would give the level-1 slack inequality for flats in every dimension, and for level sets when $d\ge6$ ($M_b(d)\le4+3\cdot2^{d-4}$ there). At $d=5$ the size-12 level sets would still need a separate argument, as route 25 needed for the grid (excluding $e=11,12$). A proof would likely go through the fibre decomposition along one kernel: a 1-dimensional $K_A$ turns $S$ into $A$-fibres of $\le2$ points with pairwise disjoint $B$-triples. It would then reduce to the $(d-1)$-dimensional problem with a "doubled" vertex set, as in route 25's rectangle count $\sum(\lvert I_c\rvert+\lvert J_c\rvert-1)\le d+1$. I did not carry this out.

**Even with Conjecture 15.1,** the extension of Thm 10.1 also needs the **second** level: the new junk of level-1 sieves on $J$ must again satisfy the inequality against their own junk. For overlapping families that junk is a weight-9 configuration with its own intersection rules, and the same analysis would have to be repeated one level up. (The level-1 statements above are what the coordinator asked for.)

## Summary 5

**Proved.**
1. **Lemma 14.1:** a 4-flat holds at most 10 junk points of an edge-disjoint $K_{3,3}$ family. The proof takes the 15 hyperplane directions, finds a 6-coset in each, uses the kernel dichotomy of Lemma 12.1, and counts $8<15$.
2. **Lemma 14.2:** no size-10 quadric level set of a 4-flat is all junk (sections of a quadric are even, forcing $6{+}4$ splits everywhere).
3. **Corollary 14.3:** the level-1 slack inequality holds on 4-flats. Together with Part 4, it now holds in dimensions $\le4$ and $\ge10$ (flats) / $\ge12$ (level sets).

**Not proved.** $5\le d\le9$ for flats, $5\le d\le11$ for level sets, and whether a 4-flat can have exactly 10 junk points (the grid value is 9). **Hyperplane-averaging induction provably cannot close the gap** ($N(d)\le\tfrac58 2^d$ versus the needed $\tfrac12 2^d$). It needs a structure theorem for near-extremal flats (Conjecture 15.1: $\lvert F\cap J\rvert\le M_b(d)$, extremal only for disjoint-triple grids), plus the same analysis at the second level for overlapping families.

**Estimate.** $d=5$ does not follow from $d=4$ by averaging. With Conjecture 15.1 (plausible, true for $d\le3$, off by at most 1 at $d=4$), the level-1 extension would be immediate in all dimensions except for size-12 level sets on 5-flats. The full extension of $\gamma\ge ab/4$ to all edge-disjoint $K_{3,3}$ families also needs the second-level analysis, which I have not started.
