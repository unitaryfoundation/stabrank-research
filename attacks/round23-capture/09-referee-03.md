# Referee 09 on route 03 (cluster capture bounds)

**Status (2026-09-27): complete.** Every priority item is Correct or Correct after minor fixes. There is no Wrong verdict. There is one Gap, Thm 6.1(4), which is informal and should be relabelled Sketch. Hand-back at the end.

Labels used below: **Correct**, **Correct after fixes**, **Gap**, **Wrong**. Notation is as in 03 §0.

## 1. Lemma 2.1, Thm 2.2, Cor 2.3

**Lemma 2.1 (private Gram): Correct.**
- On $I^c$ every point lies in at most one support. So $\Pi_{I^c}v=\sum_jc_j\Pi_{P_j}\tau_j$ with pairwise disjoint $P_j$, and the identity $\lVert\Pi_{I^c}v\rVert^2=\sum_j\lvert c_j\rvert^2\pi_j$ is exact.
- Linear dependence is harmless. If $\tau_l\in\mathrm{span}\{\tau_j\}_{j\ne l}$, then $B_l\subseteq\bigcup_{j\ne l}B_j$, so $\pi_l=0$. Duplicate rays likewise have $\pi=0$. The inequality therefore holds for every coefficient representation.

**Thm 2.2 (private-mass theorem): Correct.** I checked each step.
1. The bound $\lvert\langle\Pi_Rv,u\rangle\rvert\le\lVert v\rVert\,\lVert\Pi_Ru\rVert$ is Cauchy–Schwarz.
2. Heavy pieces vanish on $R^c$, so $\Pi_{R^c}v=\sum_{\rm light}c_j\Pi_{R^c}\tau_j$.
3. $\lvert\langle\Pi_{R^c}\tau_j,u\rangle\rvert\le N^{-1/2}2^{-m_j/2}\lvert B_j\cap\Lambda\rvert\le\sqrt F$. This uses $u\ge0$ with constant value on $\Lambda$, together with $\lvert B_j\cap\Lambda\rvert^22^{-m_j}\le\rho$.
4. $\sum_{\rm light}\lvert c_j\rvert^2\le\eta^{-1}\sum_j\lvert c_j\rvert^2\pi_j\le\eta^{-1}\lVert v\rVert^2$, by Lemma 2.1.

Two remarks (no fix needed):
- (a) The proof only needs "light $\Rightarrow\pi_j\ge\eta$" and "$R\supseteq$ the supports of all non-light pieces". One may therefore declare extra pieces heavy. Cor 6.2's "in general" clause and Thm 4.4 use exactly this freedom, and it is legitimate.
- (b) Step 3 is the only place the target enters, through $\sup_{\Lambda'\subseteq\Lambda}\lvert\langle\tau,N^{-1/2}\mathbf 1_{\Lambda'}\rangle\rvert^2\le F$. The theorem therefore holds verbatim for every nonnegative target whose restrictions obey the same bound, e.g. any sub-layer target $N^{-1/2}\mathbf 1_{\Lambda'}$. It does **not** hold for targets with signs, where restriction can increase the overlap. This is worth stating, because it is the whole reason the layer differs from a flat with a Gauss-sum overlap.

**Cor 2.3: Correct.** $M_L=M$ and $R=\emptyset$, and $\mathrm{Gram}\succeq\eta I$ follows directly from Lemma 2.1.

**Sharpness on the 32/31 family: Correct, with two provisos.** I re-derived it at $k=2$.
- *Supports.* $B_j$ is the even-weight code on a 6-set $S_j$ (dimension $5$, $32$ points). The $S_j$ are pairwise disjoint, so $B_j\cap B_l=\{0\}$, $I=\{0\}$ and $\pi_j=31/32$.
- *Two phase types, both with maximal overlap $\lvert a_j\rvert^2=15^2/(32N)=F$.*
  - Type P: constant phase.
  - Type Q: $-(-1)^{\lvert x\rvert/2}$. This is a valid quadratic form on the even-weight code, since $\lvert x\oplus y\rvert/2\equiv\lvert x\rvert/2+\lvert y\rvert/2+\lvert x\wedge y\rvert\pmod 2$.
  - With the phases normalised so that $a_j>0$, the origin values are $+2^{-5/2}$ for P and $-2^{-5/2}$ for Q.
- *Gram matrix.* $G=(1-\theta)I+\theta ss^T$, with $\theta=2^{-5}$ and $s_j=\pm1$ the type sign.
- *Capture.* For $M$ even and $s$ balanced, $\mathbf 1\perp s$, so $\mathrm{cap}=F\,\mathbf 1^TG^{-1}\mathbf 1=MF/(1-2^{-5})=\tfrac{32}{31}MF$. This is exactly Cor 2.3's bound. Equivalently, $\lambda_{\min}(G)=1-\theta=\pi_j$, so Lemma 2.1 is tight as well.
- *Provisos.*
  1. Equality needs $M$ even. For odd $M$ with $\mathbf 1\cdot s=1$, $\mathrm{cap}=F\big[(M-1/M)/(1-\theta)+(1/M)/(1-\theta+M\theta)\big]$, which is asymptotically the same.
  2. At even $k\ge4$ the analogous sharpness needs $\rho_k$ to be attained by the parity subflat used. That is known only for small $n$ (brief, item "Fidelity").

  Neither proviso affects the claim at $k=2$.
- *Caution for the reader.* With a single phase type, $G=(1-\theta)I+\theta J$ and capture is $MF/(1+(M-1)\theta)<MF$. The $32/31$ excess comes entirely from mixing the two origin signs. The 03 text should say "two phase types, balanced", or the family looks like a counterexample to itself.

## 2. Lemma 1.1 and Thm 3.1

**Lemma 1.1: Correct.**
- Affine combinations over $\mathbb F_2$ are odd sums, so every $z\in A\cap\Lambda_k$ is supported in $U=\bigcup_i\mathrm{supp}\,z_i$, where $\lvert U\rvert\le k(r+1)\le k(d+1)$.
- 03 itself notes that route 04's $\binom d{\le k}$ supersedes it. Both bounds are $\Theta_k(d^k)$, so nothing asymptotic changes.

**Thm 3.1: Correct.** I checked each step.
1. $B_j\cap I=\bigcup_{l\ne j}(B_j\cap B_l)$ holds because a triple point of $B_j$ already lies in some $B_j\cap B_l$. Hence $\lvert B_j\cap I\rvert\le(M-1)2^t$.
2. A heavy piece has $\mathrm{cov}_j>1/2$, so $2^{m_j-1}<(M-1)2^t$, i.e. $m_j<t+1+\log_2(M-1)$. So heavy pieces have dimension $\le t+1+\log_2M$.
3. Lemma 1.1 is monotone in $d$, which gives $\lvert\Lambda\cap R\rvert\le M_H\binom{k(t+2+\log_2M)}k$. Here the binomial is read as $\binom{\lfloor\cdot\rfloor}k$.
4. Thm 2.2 at $\eta=1/2$ with $(x+y)^2\le2x^2+2y^2$ gives the displayed bound.
5. For the $\chi_\delta$ consequence: either $M\ge\binom nk$, or $\log_2M<k\log_2n$. The $\Omega_k$ form uses $\rho_k=O_k(1)$, which follows from Lemma 1.1 since $\max_d\binom{k(d+1)}k^22^{-d}=O_k(1)$. It also uses $\binom nk\ge(n/k)^k$.
6. The bound is only nontrivial while $k(t+2+k\log_2n)\le n$. Beyond that point it is vacuous, not false.

**"Pieces of any dimension, any phases, any overlap graph": true as a statement about the hypotheses, but one sentence in §3 is wrong.**
- *What is true.*
  - Phases never enter: only Thm 2.2 and Lemma 1.1 are used.
  - The overlap graph never enters: only $\lvert B_j\cap B_l\rvert\le2^t$ is used.
  - Dimensions never enter: a piece of dimension $\ge t+2+\log_2M$ is automatically light, whatever its size.
- *What is wrong.* The sentence "any number of full-dimensional pieces as long as they meet pairwise in small flats" (§3, "The class") is incorrect.
  - Two affine flats of dimensions $m,m'$ in $\mathbb F_2^n$ are either disjoint or meet in dimension $\ge m+m'-n$.
  - So a piece of dimension $n$ forces every other piece to have dimension $\le t$.
  - More generally, pieces of dimension $>(n+t)/2$ must be pairwise disjoint. That requires their linear parts to meet in dimension $\ge 2m-n+1$, i.e. they must be near-parallel disjoint cosets.
- *Fix.* Replace the sentence by: "pieces of any dimension, but those of dimension $>(n+t)/2$ are pairwise disjoint".
- *Consequence for the class.* This does not weaken the theorem. It does show that the class's high-dimensional part is essentially a disjoint family plus low-dimensional stuff. In particular, the class can never contain the round-21 dangerous configurations: near-duplicates, nested chains of large flats, common-support clusters. 03 says as much.

**Adversarial checks (consistent, no counterexample).**
- *Path basis* (consecutive pieces sharing a point, $\lambda_{\min}=\Theta(d^{-2})$).
  - $t=0$. Interior pieces with 1-flat supports have $\pi_j=0$, so they are heavy.
  - They have dimension $1<t+1+\log_2M$ and are paid $\binom{2k}k$ layer points each.
  - The ill-conditioning never enters. Consistent.
- *Nested chain* $A_1\subset\dots\subset A_s$. Here $t=\dim A_{s-1}$, all but the top are heavy, and the bound is $M\binom{k(t+2+\log M)}k/N$. It is correct, but gives nothing once $t$ is large. Consistent with 03's own table.
- *Kraft-full piece.* A $B$ of dimension $m$ partitioned by $2^c$ partners into codimension-$c$ cosets has $t=m-c$. It is heavy only if $2^{c-1}<M$, exactly as the proof's step 2 predicts.
- *32/31 family.* $t=0$ and $\pi_j=31/32$ for every $M$, so all pieces are light, and the bound $4MF$ is above $\tfrac{32}{31}MF$. Consistent.
- *Kerdock duals, 16/15 sieve pair* (common support, $t=\sigma$). These are outside any useful range of the class. Consistent.

**Verdict on Thm 3.1: Correct.** Fix the one false descriptive sentence about full-dimensional pieces. The theorem genuinely allows arbitrary phases and overlap graphs, and dimensions constrained only by the geometry noted above.

## 3. Cor 6.2 (Kraft criterion)

**Correct.**
- $\lvert B_j\cap I\rvert\le\sum_{l\ne j}\lvert B_j\cap B_l\rvert$ by the union identity of §2, so $\pi_j\ge1-\kappa_j$.
- The first bullet is Cor 2.3.
- The second bullet is Thm 2.2, with the heavy set enlarged to $\{\kappa_j>1-\eta\}$ (legitimate by remark (a) of §1). The factor $2$ comes from $(x+y)^2\le2x^2+2y^2$ with $M_L\le M$.
- Degree $\Delta$ and codimension $\ge\log_2(2\Delta)$ give $\kappa_j\le1/2$, hence $\mathrm{Gram}\succeq\tfrac12I$ and $\mathrm{cap}\le2MF$. Correct.

**Two cautions on the commentary (not the statement).**
1. "Route 04's Lemma 5.4 and my Thm 3.1 are special cases up to constants" is inaccurate for Thm 3.1.
   - Thm 3.1 allows heavy pieces: $\kappa_j$ up to $(M-1)2^{t-m_j}$, which is huge for small $m_j$.
   - It then pays them by rigidity. That is the "in general" clause of Cor 6.2 plus Lemma 1.1, not the Kraft criterion alone.
   - Fix: say "follows from the general clause of Cor 6.2 combined with Lemma 1.1".
2. "Intermediate codimension is not the obstruction" is right only in the Kraft-sum sense.
   - A web in which each piece has about $2^c$ partners at codimension $c$ has $\kappa_j\approx1$ at every $c$.
   - So a hub-like web at *intermediate* codimension $c\approx\log_2\Delta$ is still uncovered.
   - The accurate reading: codimension helps exactly when it exceeds $\log_2$ of the degree.

## 4. Lemma 6.3, Thm 6.4, Cor 6.5 (agreement)

**Lemma 6.3: Correct. One justification should be expanded.**
- *The expansion and the AM–GM step are right.* The cross term is at most $2\lvert c_j\rvert\lvert c_l\rvert2^{-(m_j+m_l)/2}\cdot2^{-1/2}\lvert W\rvert$, and this is at most $2^{-1/2}(\lvert c_j\rvert^22^{-m_j}+\lvert c_l\rvert^22^{-m_l})\lvert W\rvert$.
- *The step to expand is closure of stabilizer phases under restriction and products.* With the brief's form $i^{\ell}(-1)^q$, $\ell$ $\mathbb Z_4$-linear on $0/1$ lifts, restriction to $W=x_0\oplus G\,\mathbb F_2^s$ is not visibly of the same form, because $\oplus$ is not integer addition. It is of the same form after all:
  - $\ell(a\oplus b)=\ell(a)+\ell(b)-2\ell(a\wedge b)$, and the last term contributes $(-1)^{\text{bilinear}}$.
  - By induction, $i^{\ell(x_0\oplus Gy)}=c\,i^{\ell'(y)}(-1)^{q'(y)}$.
  - The class $\{c\,i^{\ell}(-1)^q\}$ is a group under products and conjugation.
  - Hence $\lvert W\rvert^{-1/2}\bar\omega_j\omega_l\vert_W$ is a stabilizer state on $W$.

  If it is not proportional to $\mathbf 1_W$, its overlap with the uniform state is $2^{-s/2}$ with $s\ge1$. 03's parenthetical asserts this; one line of proof should be added.
- *The constant $1-2^{-1/2}$ is sharp for a pair.* Take $W=\{0,e\}$ with pieces $\mathbf 1_W$ and $(1,i)$ on $W$; the overlap is $2^{-1/2}$.

**Thm 6.4: Correct.** I checked the partition argument.
- A point of $Q^c$ lies in one support, or in exactly two supports forming a clean pair. A triple point lies in a non-clean $W$, hence in $Q$.
- A clean $W_{jl}$ is disjoint from $Q$, since a common point would be a triple point.
- For fixed $j$, distinct clean $W_{jl}$ and $W_{jl'}$ are disjoint, again by the no-triple-point property.
- So $B_j\setminus Q=P_j\sqcup\bigsqcup_{l\ \rm clean}W_{jl}$, and summing Lemma 6.3 gives $\lVert v\rVert^2\ge(1-2^{-1/2})\sum_j\lvert c_j\rvert^2\pi'_j$.
- The rest is the proof of Thm 2.2 verbatim.
- Notation fix: 03 writes $P'_j$ for the single-cover region. That set is just $P_j$ of §0, and the text should say so.

**Cor 6.5: the bound is Correct; one containment claim is wrong.**
- *The bound.* With no triple points and no agreeing pairs, $Q=\emptyset$, $\pi'_j=1$, $\mathrm{Gram}\succeq(1-2^{-1/2})I$, and $\mathrm{cap}\le MF/(1-2^{-1/2})\approx3.414\,MF$.
- *The wrong claim.* "Contains the paper's Cor cluster(ii) in its support form (components of size 2)" is false as stated. Components of size 2 include agreeing pairs, and Cor 6.5 excludes those. Two examples:
  - $\tau_1=2^{-m/2}\mathbf 1_{B}$ and $\tau_2=2^{-(m+1)/2}\mathbf 1_{B'}$ with $B\subset B'$ of codimension 1. The relative phase is constant on $B$.
  - Two pieces meeting in a single point.
- Size-2 components are covered instead by 03's own §4 Remark (Lemma 4.2 with $\lambda\ge1-2^{-1/2}$, when weakly exposed).
- *Fix.* Replace the claim by "contains the non-agreeing part of Cor cluster(ii); the agreeing part is covered by the §4 Remark".

**Adversarial checks.**
- *16/15 sieve pair of 02-zoo.* Two pieces on the odd coset $S$ of a 10-set ($\sigma=9$), with phases $1$ and $i^{\lvert x\rvert}$.
  - The overlap is $2^{-9}\lvert\tfrac12((1+i)^{10}-(1-i)^{10})\rvert=2^{-9}\cdot32=2^{-4}$, and the relative phase is non-constant.
  - There are no triple points, so Cor 6.5 applies and gives $\mathrm{cap}\le3.41\cdot2F$.
  - The true value is $2F/(1-2^{-4})=\tfrac{32}{15}F$, i.e. the 16/15 ratio. It saturates Gershgorin, not Lemma 6.3. Consistent.
- *Path basis.* Point intersections always agree, so the path basis is excluded. It shows that "no triple points" alone does not suffice ($\lambda_{\min}=\Theta(d^{-2})$), exactly as 03 says. Consistent.
- *Kerdock-dual clusters.* $p\ge3$ pieces on one support give triple points everywhere, so they are excluded. Consistent.
- *A non-agreeing ring.* Pieces $B_1,\dots,B_L$ in a cycle, each consecutive pair meeting in a 1-flat where the relative phase differs. Cor 6.5 says $\lambda_{\min}\ge1-2^{-1/2}$ for every $L$. There is no conflict with the path-basis phenomenon, because the cross terms on each $W$ are bounded by $2^{-1/2}$ *pointwise on the pair*, not just in aggregate.

## 5. Thm 6.1 (anatomy)

**Items 1–3: Correct.**
1. Thm 2.2 at $\eta=1/2$ in the $2x+2y$ form gives $1-\delta^2\le2\lvert\Lambda\cap R\rvert/N+4MF$. The hypothesis $M\le(1-\delta^2)/(8F)$ then gives $\lvert\Lambda\cap R\rvert\ge\tfrac14(1-\delta^2)N$.
2. Minimality of $D_\ast$ bounds the coverage of heavy pieces of dimension $\le D_\ast-1$ by $M\binom{kD_\ast}k<\tfrac18(1-\delta^2)N$. The explicit bound $m\ge\frac nk(\frac{1-\delta^2}{4M})^{1/k}-1$ for the largest heavy piece follows from item 1 and $\binom nk/\binom{k(m+1)}k\ge(n/(k(m+1)))^k$. If $k(m+1)>n$, the conclusion holds trivially.
3. This is pigeonhole over at most $M-1$ flats covering more than $2^{m_j-1}$ points of $B_j$.

**Item 4: Gap (informal; relabel Sketch).**
- "The heavy part is not a union of weakly exposed, well-conditioned blocks, nor of bounded-radical clusters meeting in dimension $O(\log n)$" is not a statement with quantifiers.
- The constants do not match. Thm 6.1 assumes $M\le(1-\delta^2)/(8F)$, while Cor 4.5 needs $M\big((8+2^{2+r/2})F+2\binom{k(t+3+2\log_2M)}k/N\big)<1-\delta^2$.
- Also, what is excluded is the *whole family* lying in those classes, not "the heavy part".
- *Fix.* State it as: "if in addition $M<(1-\delta^2)/\big((8+2^{2+r/2})F+2\binom{k(t+3+2\log_2M)}k/N\big)$, then $\mathcal S$ is not in the class of Cor 4.5 with parameters $(r,t)$". The analogous statement holds for Thm 4.1.

**§6.3 "residual, sharpest form": Correct after a constant fix.**
- With Thm 6.4 at $\eta=1/2$, the hypothesis must read $M\le(1-2^{-1/2})(1-\delta^2)/(8F)$. 03's "$c$" hides this, which is fine.
- The partner statement survives, because $B_j\cap Q\subseteq\bigcup_{l\ne j}(B_j\cap B_l)$.
- The same holds for hand-back item 7(iii). Only the pieces of dimension $\ge D_\ast$ are guaranteed to have properties (i)–(iii) *simultaneously*. Hand-back item 7 should say "the heavy pieces of dimension $\ge D_\ast$", not "pieces that".

## 6. Thm 4.1, Lemma 4.2, Lemma 4.3, Thm 4.4, Cor 4.5 (clusters)

**Thm 4.1: Correct.**
- The $P_a$ are pairwise disjoint: a point of $P_a\cap P_b$ lies in some $B_j\cap B_l$ with $j\in C_a$ and $l\in C_b$, hence in $I_{\rm ext}$.
- Each $v_a$ lives on $U_a$, so $\Pi_{I_{\rm ext}^c}v=\sum_a\Pi_{P_a}v_a$, and the norms add.
- The rest parallels Thm 2.2. The inequality holds for every decomposition $v=\sum v_a$, and one exists by definition of $V$.

**Lemma 4.2: Correct.** It is the triangle inequality on $\Pi_{I_{\rm ext}}$ plus $\lVert c\rVert^2\le\lVert w\rVert^2/\lambda_a$. The $\kappa_a$ bound uses $\lvert\beta_j\rvert\le\sqrt F$ for the sub-target, as in Thm 2.2.

**Lemma 4.3: Correct.**
- *Small branch.* Gershgorin with $(p-1)2^{-(\sigma-r)/2}<1/2$ gives $\mathrm{Gram}\succeq\tfrac12I$ and $\mathrm{cap}\le2pF$.
- *Big branch.* $\mathrm{cap}\le\lVert\Pi_Su'\rVert^2\le\lvert S\cap\Lambda\rvert/N\le\sqrt\rho\,2^{\sigma/2}/N<2^{1+r/2}p\sqrt\rho/N\le2^{1+r/2}pF$, using $\rho\ge1$ (a point is a $0$-flat).
- The maximum of the two branches is $2^{1+r/2}pF$.
- The comparison with round 21 (a target's mass on $S$ of $2^{\sigma-d}$ for a flat, against $\sqrt\rho\,2^{\sigma/2}/N$ for the layer) is correct and is the real content.
- *Kerdock test.* A Kerdock set on $S$ ($r=0$, $p=2^{\sigma/2}$) is in the big branch and captures $\le\min(2pF,\ b_k(\sigma)/N)$. This is consistent with route 04 Thm 4.2, which is sharper (polylog) at large $\sigma$.
- *16/15 sieve pair.* $r=1$, $p=2$ gives $2^{3/2}\cdot2F\approx5.7F$, against a true $2.13F$. Consistent.

**Thm 4.4: Correct, with one clarification.**
- *Small clusters.* Lemma 4.2 gives $\eta_a\ge1-p_a\epsilon_a/\lambda_0\ge\tfrac12$ and $\kappa_a\le p_aF/\lambda_0$. The light term is $2\cdot\eta^{-1}\sum\kappa_a\le4M_{\rm small}F/\lambda_0$. This is correct because every piece of a common-support cluster has $\epsilon_j=\epsilon_a$.
- *Big and exposed clusters* are declared heavy (legitimate by remark (a) of §1).
- *Big term.* $2\sum_{\rm big}\lvert S_a\cap\Lambda\rvert/N<2\cdot2^{1+r/2}\sqrt\rho\sum_{\rm big}p_a/N=2^{2+r/2}M_{\rm big}F/\sqrt\rho$. Correct.
- *Clarification.* $M_{\rm big}$ must be the number of *pieces* in big clusters, $\sum_{\rm big}p_a$, not the number of big clusters. The proof uses $p_a$, but the statement leaves this implicit.

**Cor 4.5: Correct.**
- A non-big cluster has $p_a\le2^{(\sigma_a-r)/2}/2$. Lemma 4.3 then gives Gram $\succeq\tfrac12I=\lambda_0I$, so the only way to be exposed is $p_a\epsilon_a>1/4$.
- $S_a\cap I_{\rm ext}\subseteq\bigcup_{b\ne a}(S_a\cap S_b)$ gives $\lvert S_a\cap I_{\rm ext}\rvert\le M2^t$. Hence $2^{\sigma_a}<4p_aM2^t\le4M^22^t$.
- Dropping $1/\sqrt\rho\le1$ gives the displayed bound, and the $\chi_\delta$ form follows with $\rho=O_k(1)$.
- *Scope remark.* Pieces with the same support must lie in the same cluster, otherwise $t\ge\sigma$. So in practice the clusters are the full same-support classes, and the hypothesis "relative radical $\le r$" is imposed on each whole class.

## 7. Prop 7.1 and Prop 7.2

**Prop 7.1: Correct after a definitional fix.**
- *What must be defined.* "Radical" of a full-support $\mathbb Z_4$ phase $i^{Q}$ must be taken as the radical of the $\mathbb F_2$-bilinear form $\beta(a,y)=\tfrac12\big(Q(a\oplus y)-Q(a)-Q(y)\big)\bmod2$. This form is symmetric but *not* alternating: it has a diagonal.
- *Why the alternating form is wrong.* Take $d=1$ and $s=2^{-1/2}(1,i)$. The $(-1)^q$ part is trivial, yet $Hs=\tfrac12(1+i,1-i)$ has full support. With $\beta$ one gets $\beta(1,1)=1$, radical $0$ and support dimension $1$, which is correct. Using the alternating form of $q$ alone would give the wrong support dimension.
- *With $\beta$ everything checks.* The support-dimension formula $d-\dim K$, the converse $(d-s)+(s-\dim K')$, and the reduction of $\hat\chi_x$ to the flat state by a diagonal Pauli (a Clifford that preserves "nondegenerate on its support") are all correct.
- *Conclusion.* The equivalence holds: Conj 3.2 is exactly CCP for relatively nondegenerate pieces, without R5.

**Prop 7.2: Correct item by item.**
1. *Bounded radical.* Gershgorin gives $2N2^{-d}$. In the other case $2^d<4\cdot2^rN^2$, so the bound exceeds $1$.
2. *Groups.* This rests on route 04 Lemma 3.1, refereed Correct by 06: fibre-function span plus a Warning lower bound on fibre size, then monotonicity in $V$.
3. *Few phases.* $V\subseteq\omega_1\cdot\mathrm{span}\langle\bar\omega_1\omega_j\rangle$ (multiplying by a unimodular function preserves point capture), and point capture of the fibre-function space is $1/\lvert\mathrm{fibre}\rvert$.
   - Each ratio $i^{\ell}(-1)^q$ imposes two bit equations: bit 0 is $\ell\bmod2$ (degree 1), and bit 1 is $\sum\ell^1_iy_i+e_2(y_{\{\ell^0_i=1\}})+q$ (degree 2).
   - The degree sum is therefore $3(N-1)$. Warning gives $\lvert\mathrm{fibre}\rvert\ge2^{d-3(N-1)}$.
   - This is a small improvement ($N-1$ versus $N$) on 06's $2^{3N-d}$.
4. *Isotropic family.*
   - Parseval on $H$ gives $\lvert w(0)\rvert^2\le N\,\mathbb E_{y\in H}\lvert w(y)\rvert^2$. Averaging over $H$ gives $\le N(2^{-h}\lvert w(0)\rvert^2+C'2^{-d}\lVert w\rVert^2)$, and $N2^{-h}\le1/2$ absorbs the first term.
   - The Kerdock remark is correct: $h=d/2$ and $N=2^{d/2}$ give $N2^{-h}=1$, which misses the absorption by exactly a factor 2.

**"What the layer actually needs": Correct, with a notation fix.**
- §7 uses $N$ both for the cluster size and for $\binom nk$ (in "$/N_{\rm layer}$"). Rename the cluster size to $p$, as in §4.
- The threshold $N\le\sigma/6$ for $\epsilon=1/2$ is right: $3N-\sigma\le-\sigma/2$.
- Conj 7.3 (weak Nikolskii) is correctly identified as sufficient for single-flat clusters on the layer and as still open. It is weaker than Conj 3.2, and so weaker than CCP. It is not implied by items 1–4 when $p\ge\sigma/6$ and radicals are large. Agreed.

## 8. Minor items (not in the priority list)

- **Thm 1.2 and its consequences: Correct.** The coverage step is simply that $P_Vu$ is supported on $\bigcup B_l$. The $D^n_2$ corollary (some term of dimension $\ge cn^{\eta/2}$ when $M=n^{2-\eta}$) is right.
- **Cor 2.3, "strictly contains the paper's multiplicity class": plausible, not checked against the paper.**
  - The inequality "average multiplicity $\le2-\eta$ on $B_j$ $\Rightarrow\pi_j\ge\eta$" is correct.
  - Whether the paper's Cor multiplicity averages over $B_j$ or over the union, I did not read `main.tex` to confirm. If it averages over the union, containment needs a separate argument.
- **Cor 2.4: Correct** (Thm 2.2 plus Lemma 1.1).
- **§5 table row "rigid tower: outside every class": agreed.**
- **Route 47's interlacing example.** I did not re-derive it here. As a mixed component with large pairwise intersections, it lies outside Thm 3.1 unless its intersections are small. It lies in Thm 6.4's range only if its overlaps are non-agreeing and triple-free. This matches 06's remark on 04: it is in no proved class. No verdict on 03 depends on it.

## Hand-back

**Verdicts, in priority order.**
1. **Lemma 2.1: Correct.**
   - **Thm 2.2: Correct.** It holds for every family, with no hypotheses. The only property of the target used is that sub-layer restrictions have overlap $\le\sqrt F$. This should be stated, since it fails for signed targets.
   - **Cor 2.3: Correct.**
   - **32/31 sharpness: Correct** at $k=2$ for $M$ even. It needs *two* origin-sign types (constant phase and $-(-1)^{\lvert x\rvert/2}$) in balanced numbers. A single type gives $\mathrm{cap}<MF$. 03 should spell this out.
2. **Thm 3.1: Correct.** It genuinely allows any phases, any overlap graph and pieces of any dimension. Heavy pieces are automatically of dimension $<t+1+\log_2M$ and are paid by rigidity.
   - **Fix (descriptive only):** "any number of full-dimensional pieces" is false. By dimension counting, pieces of dimension $>(n+t)/2$ must be pairwise disjoint, and a dimension-$n$ piece forces all others to dimension $\le t$.
   - The adversaries I tried (path basis, nested chains, Kraft-full partitions, 32/31, Kerdock, 16/15 sieve pair) are all consistent with it.
3. **Cor 6.2 (Kraft): Correct.**
   - Commentary fix: Thm 3.1 is not a special case of the Kraft criterion alone. It needs the general clause plus Lemma 1.1.
   - Hub-like webs with about $2^c$ partners at codimension $c$ remain uncovered at any codimension.
4. **Lemma 6.3: Correct.** Add the one-line closure argument for $\mathbb Z_4$ phases under restriction ($\ell(a\oplus b)=\ell(a)+\ell(b)-2\ell(a\wedge b)$). The constant $1-2^{-1/2}$ is sharp for a pair.
   - **Thm 6.4: Correct.**
   - **Cor 6.5: Correct**, but the claim "contains Cor cluster(ii) in support form" is **wrong**: agreeing pairs, such as nested codimension-1 flats or point intersections, are excluded. Those are covered by the §4 Remark instead.
5. **Thm 6.1: items 1–3 Correct; item 4 a Gap** (informal, with mismatched constants).
   - Restate item 4 with Cor 4.5's explicit threshold on $M$.
   - For the §6.3 clean version, use $M\le(1-2^{-1/2})(1-\delta^2)/(8F)$.
   - Hand-back item 7 should refer to "heavy pieces of dimension $\ge D_\ast$".
6. **Lemma 4.3: Correct.** **Thm 4.4: Correct**, with the clarification that $M_{\rm big}$ counts pieces. **Cor 4.5: Correct.** The linear-versus-$p^2$ comparison with flat targets is right and is the key point.
7. **Prop 7.1: Correct after fixing the definition of radical.** It must be the radical of the symmetric, non-alternating $\mathbb F_2$-form $\beta$ derived from the $\mathbb Z_4$ phase, as the example $d=1$, $(1,i)$ shows.
   - **Prop 7.2 items 1–4: Correct.** Item 2 rests on route 04 Lemma 3.1, which 06 refereed.
   - Notation fix: in §7, $N$ is used for both the cluster size and $\binom nk$.

**No Wrong verdicts and no counterexamples found.** All class theorems are genuine one-shot PSD inequalities, and I could not break them with any adversary family.

**What they do not do.** None of them touches the transfer-relevant case: heavy, high-dimensional, phase-agreeing near-duplicate webs. 03's residual statement (§6.3, and Thm 6.1 items 1–3) is an accurate description of what a counterexample must look like.
