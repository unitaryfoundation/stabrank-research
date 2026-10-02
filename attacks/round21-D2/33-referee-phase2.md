# Route 33 (round 21): adversarial referee of the phase-2 positive results

Pure reasoning; every step below re-derived by hand from the cited files. Verdict scale per item: **Correct** / **Gap-fixable** (with the fix) / **Wrong** (with a counterexample). Route 15 referees the $n=7$ chain, so those items are skipped. Items 3 and 8 are my own earlier routes (29 and 1), refereed with the same adversarial standard.

## 1. Route 18: Thm 2.1, Cor 2.2, Cor 2.3, and $\chi\le1+P(n)$

**Thm 2.1: Correct.**
- *Normal form of the ratio.* A stabilizer phase is $i^{\ell}(-1)^{q}$ with $\ell$ the $0/1$ lift of an affine form. For two such, with $a=\ell_j$, $b=\ell_1$: $i^{a-b}=i^{a\oplus b}(-1)^{ab+b}$ (from $a+b=(a\oplus b)+2ab$). So $\omega_j/\omega_1=\kappa_j i^{\lambda_j}(-1)^{q_j}$ with $\lambda_j=\ell_j\oplus\ell_1$ affine and $q_j$ quadratic (it absorbs $\ell_j\ell_1+\ell_1$). ✓
- *Degree.* $\mathbf 1[\lambda=\epsilon]$ is the indicator of an affine subspace of codimension $\le\rho$, so it is a product of $\le\rho$ affine factors. ✓ The product $\prod_j(1+q_j+z_j)$ has degree $\le2(k-1)$. ✓
- *Weight.* A nonzero $\mathbb F_2$-function of degree $\le D\le p$ has $\ge2^{p-D}$ ones (minimum distance of $\mathrm{RM}(D,p)$). ✓
- Only full support of every term is used (so $c_1\omega_1$ never vanishes), which is exactly the hypothesis. ✓

**Cor 2.2: Correct.**
- (a), (b): restricting to $P=\mathrm{aff}(E)$, or to the given flat, keeps every term a full-support stabilizer phase. ✓
- (c): from $2^{p-3(k-1)}\le M(p)=\binom{p+1}2<p^2$ ($p\ge3$), the case $p>4k$ gives $p/4+3<2\log_2p$, false for $p\ge32$. So $p\le4k$ for $k\ge8$, and then $p<3k+2\log_2k+O(1)$. ✓ Hence $\lvert E\rvert\le M(\gamma(k))=\tfrac92k^2+O(k\log k)$. ✓
- Caveat, already in the file: the branch $(k-1)(k+2)/2$ imports route 6's Lemma 5.1 (Plausible). Only the $3(k-1)$ branch is needed for (c).

**Cor 2.3: Correct.**
- $\mathrm{aff}(\Lambda_2)=\mathrm{Even}(n)$ for $n\ge3$. In coordinates $y=x_{[n-1]}$, $\lvert x\rvert=2\iff\lvert y\rvert\in\{1,2\}$. ✓
- The Möbius coefficient of $y_T$ is $\lvert T\rvert+\binom{\lvert T\rvert}2=\binom{\lvert T\rvert+1}2$, odd iff $\lvert T\rvert\equiv1,2\pmod4$. ✓
- Three consecutive residues mod 4 always meet $\{1,2\}$, so $\deg\ge n-3$. With $\deg\le3(k-1)$ this gives $k\ge n/3$. ✓

**Reduction $\chi(D^n_2)\le1+P(n)$: Correct.** Each $\mathbf 1_{F_i}$ is a stabilizer state, and the $F_i$ partition $\mathrm{Even}(n)\setminus\Lambda_2$, which contains $0$. The popcount bound is also right: $2^{n-1}-m=(2^{n-1}-1)-(m-1)$ has popcount $n-1-\mathrm{pop}(m-1)\ge n-2-\log_2m$.

## 2. Route 26: Lemma 2.1, Thm 2.2, Cor 2.3, Lemma 4.1

**Lemma 2.1 (two-term zero sets): Correct.**
- The zero set $\{\rho=u\}$ sits in one level $H$ of $\lambda=\ell\bmod2$.
- On $H$, $i^{\ell}$ is a constant times $(-1)^{(\ell-\lambda)/2}$, and $(\ell-\lambda)/2$ is quadratic. So the zero set is a quadric level set of $H$. ✓
- The size statement in (ii) is immediate. ✓

**Thm 2.2 / Cor 2.3: Correct.** Theorem 2.2 cites route 4's slack lemma ($e\le12+3j$ for quadric level sets), so I re-derived that lemma independently. Put $\sigma=12+3\lvert L\rvert-4e$, with $e\le e(d)$. Quadric level-set sizes on a $d$-flat are $2^d$, $2^{d-1}$ and $2^{d-1}\pm2^{d-1-h}$; the minimum size $2^{d-2}$ occurs only for $(d-2)$-flats.
- $d\le4$: $e\le\lvert L\rvert$ and $e\le10\le12$, so $\sigma>0$.
- $d=5$ ($e\le15$), sizes $8,12,14,16,18,20,24,32$:
  - $\lvert L\rvert=8$ is a 3-flat: $e\le6$.
  - $\lvert L\rvert=12$: $\sigma\ge0$ needs $e\le12$, and $e=12$ means zero junk, i.e. a 12-edge rank-2 tile, against $f(2)=10$. So $\sigma>0$.
  - $\lvert L\rvert=14$: $e\le13$ by the same $f(2)$ argument, and $\sigma\ge2$.
  - $\lvert L\rvert=16$: $\sigma\ge0$, with equality iff $e=15$. That needs the flat $\mathrm{Even}(6)$ and a level set containing all its edges, hence $\{e_2=1\}$ by Lemma Q: the $K_6$ sieve.
  - $\lvert L\rvert\ge18$: $\sigma>0$.
- $d=6$ ($e\le21$):
  - $\lvert L\rvert=16$ is a 4-flat: $e\le10$.
  - $\lvert L\rvert=24$: $\sigma\ge0$ with equality iff $e=21$. That needs a level set of $\mathrm{Even}(7)$ containing all 21 edges. By Lemma Q it is then $\{e_2=1\}$ (28 points) or the whole flat, never 24 points. So $\sigma>0$.
  - $\lvert L\rvert\ge28$: $\sigma>0$.
- $d=7$: the non-flat sizes are $\ge48$, so $\sigma\ge12+144-112>0$. The flat of size 32 has $e\le15$. For $d\ge8$ the gap only grows.

The rest of Theorem 2.2 checks as written:
- $\lvert K\rvert=1$ needs $4e\le6+3\cdot2^d$, which holds.
- Case (ii) with $\lvert K\rvert=2$: the four bounds hold ($\sigma\ge2,20,3,24$).

Cor 2.3 is the sum over clusters. **Correct**, and the equality statement is right.

**Lemma 4.1 (Jamison): Correct.**
- Halving reaches $U\cap X=\{p\}$ after $\le\lfloor\log_2s\rfloor$ steps.
- The traces are flats avoiding $p$, and each lies in a hyperplane avoiding $p$.
- Jamison / Brouwer–Schrijver: $\mathrm{AG}(k,2)\setminus\{pt\}$ needs $\ge k$ hyperplanes. ✓

## 3. Route 29: Thm 2.3 and Cor 2.4 (my own route)

**Lemma 2.1 (differences of $W$): Correct.** The third difference: for $y_i=0$ the four odd-$\lvert\epsilon\rvert$ terms each give $+1$, for a total of $+4$. ✓

**Lemma 2.2: Correct.** A $\mathbb Z_4$-valued $\Phi$ on a flat is a stabilizer exponent **iff** all $\Delta_u\Delta_v\Phi$ are even and all $\Delta_u\Delta_v\Delta_w\Phi\equiv0\pmod4$. The converse direction: $\Phi\bmod2$ is affine, $\lambda$ say, and $\Phi-\mathrm{lift}(\lambda)=2g$ with $\Delta^3g\equiv0\pmod2$, so $g$ is quadratic.

**Thm 2.3: Wrong in the sufficiency direction ("if").** Necessity ("stabilizer phase $\Rightarrow$ $U$ self-orthogonal") is correct. Sufficiency fails.
- *Where the proof breaks.* It claims $W(u)/2$ is a $\mathbb Z_4$-quadratic form, because its cross term is $-\lvert u\wedge u'\rvert$ with $\lvert u\wedge u'\rvert$ even. But $\lvert u\wedge u'\rvert/2\bmod2$ is **not** bilinear:
$$\tfrac12\lvert u\wedge(u'+u'')\rvert=\tfrac12\lvert u\wedge u'\rvert+\tfrac12\lvert u\wedge u''\rvert-\lvert u\wedge u'\wedge u''\rvert.$$
  Equivalently, Lemma 2.1 gives $\Delta^3(W/2)=2(m_0-m_1)\equiv2\lvert u\wedge v\wedge w\rvert\pmod4$, and Lemma 2.2 needs this $\equiv0$.
- *Counterexample.* $u=\{1,2,3,4\}$, $v=\{1,2,5,6\}$, $w=\{1,3,5,7\}$, $x_0=0$.
  - Pairwise overlaps are $\{1,2\},\{1,3\},\{1,5\}$ (even), so $U=\mathrm{span}(u,v,w)$ is self-orthogonal.
  - $u\wedge v\wedge w=\{1\}$ is odd.
  - All 7 nonzero vectors of $U$ have weight 4 (e.g. $u+v+w=\{1,4,6,7\}$). So $\omega^{W}=(-1)^{[y\ne0]}=\mathbf 1_U-2\delta_0$, which is not a stabilizer state (its exponent $[y\ne0]$ is cubic in the 3 coordinates).
- **Correct statement (Proved by the argument above).** $\omega^W$ is a stabilizer phase on $x_0+U$ iff $\lvert u\wedge v\rvert$ and $\lvert u\wedge v\wedge w\rvert$ are even for all $u,v,w\in U$. The $x_0$-dependent part $-\lvert x_0\wedge u\rvert$ is always a stabilizer exponent. Both parities are multilinear, so it suffices to check basis tuples, repetitions allowed. This is the triorthogonality condition familiar from transversal $T$.

**Cor 2.4: Correct as stated.** It assumes only self-orthogonality, and its proof never uses sufficiency. Both existence examples also satisfy the triple condition:
- For the matching flat $ab+\mathrm{span}\{ab+p_i\}$, every pair and every triple of generators meets in exactly $\{a,b\}$.
- The $C_4$ flat has $\dim U=2$, so the triple condition reduces to the pairwise one.

So "matchings of any size occur" stands. The case analysis ("exactly one of $b,c$", then "exactly one of $a,d$") re-checks.

**Downstream.** Only necessity feeds the mod-4 wall (29 Interpretation and Prop 3.1, 32 Lemma 1.1, 26 §5), so all of those stand. The "iff" should be replaced by the corrected statement wherever Thm 2.3 is quoted, including the coordinator's REPORT. I have fixed 29 and 32.

## 4. Route 25: $K_{3,3}$ recursion, slack lemma, $g_w(2)=8$, Lemma 5.1

**Thm 4.2 ($\gamma(3s,3t)\le2st+\gamma(s,t)$): Correct.**
- The sieve identity: on $V_{\rm odd}(U)$, $x_{u_1}x_{u_2}=[x=1_U]$, so the bracket is $[a=b]$. ✓
- Supports are pairwise disjoint (an odd vector cannot live in two disjoint triples). ✓
- The junk is the image of $W_s\otimes W_t$ under an injective linear map, realised by ancillas plus a CNOT circuit. ✓
- The values $9,5,21,183$ and $(9^k+3)/4$ re-check.
- $\gamma(3,3t)\le2t+\lceil t/2\rceil$ follows from $\gamma(1,t)=\chi(W_t)$. ✓

**Lemma 3.1 (bipartite slack, $e\le8+2j$): Correct.** I re-checked every row. The only non-routine case is $d=5$, $\lvert L\rvert=12$, $e=11$, where the extremal hull is forced ($3\times4$ is the only $\ge11$ configuration). Then:
- rows $e_2$, $e_3$ and $1_P$ exclude $z$ by $\mathrm{RM}(2,3)$ evenness;
- row $e_1$ forces $z=(e_1,v)$ with $\lvert v\rvert=3$;
- the two 3-flats $\{e_1,e_2\}\times\mathrm{aff}(f_1,f_2,f_3)$ and $\ldots f_4$ force two different values of $v$.

The file omits row $1_P$, which carries 0 grid points; it is harmless. The case $\lvert L\rvert=16$ at $d=4$ is covered by the flat row.

**$g_w(2)=8$: Correct.** I re-checked every branch:
- common support: second case $d\le3$; first case with the even sizes at $d=4$ and $K_{3,4}$ at $d=5$;
- disjoint supports;
- nested supports;
- the $K_{2,3}$-hull cases with $B$ a line or a plane;
- the parallel-$C_4$ case: the direction space $\{xy,cd,xycd\}$ determines the grid coset, since $e_i+e_x+e_y$ is a unit vector only for $i\in\{x,y\}$;
- the remainder bound $5+3$.

**Lemma 5.1: Correct.** Dual functionals to the independent $\psi$'s give $u_\psi=\lambda_\psi w_a$ and $w_b=\sum\lambda_\psi\psi$. The general $N_{\rm out}$ form also checks: $\chi(w_a)\le n_\psi+N_{\rm out}$.

## 5. Route 19: the odd-coset theorem (Thm 5.1 + Lemma 5.2 + Cor 5.3)

**Correct.**
- Gauss fact: $\lvert\Gamma\rvert^2\in\{0,2^{a+\dim\ker}\}$ and $N(\Gamma)=2^{v_\pi(\Gamma)}$, so $v_\pi\ge a$. ✓
- Odd-flat lemma (i): $\nu=0$, and each summand has valuation $\ge\dim(A_l\cap F)-\kappa_l$. ✓
- Thm 5.1: if $l\notin H$ then $\mu_l\ge\kappa_l+1$ (or $\kappa_l<0$), and $z+W_l\subseteq A_l\cap F$ gives $\dim(A_l\cap F)\ge\mu_l>\kappa_l$. So $l\in H$ and $A_l\subseteq z+U=F$. ✓
- Lemma 5.2: the sums $\bar e_i+\bar e_j$ over a basis are distinct and nonzero, and at most $u(n-1)$ edges touch $O$. ✓
- Cor 5.3: $\binom{n-u}2-u(n-1)$ decreases in $u$, so $\dim U\le\mu$ may be substituted. $(1-t)^2\le2t\iff t\ge2-\sqrt3$. ✓
- Cosmetic: REPORT's formula $\mu=\sum\min(\kappa_l+1,\dim A_l)$ should read $\sum\max(0,\min(\kappa_l+1,\dim A_l))$ for $\kappa_l<0$. The file itself is right.

## 6. Route 23: Lemmas 1.1, 1.2, $e(d)$, Thm 7.2

**Lemma 1.1 (contraction): Correct.**
- $\phi(y)=0$ for $1\le\lvert y\rvert\le2$, because $\mathrm{supp}\,\phi$ is a linear code of distance $\ge3$.
- $Z^{C^Ty}$ acts trivially on $D_0$ only through $y=0$.
- $\Gamma$ maps stabilizer states to stabilizer states or $0$.

The weighted version and the distance-2 remark ($\bar\omega\delta_0$) also check.

**Lemma 1.2 (one Pauli): Correct.** At $x_j=x_k=x_l=0$ the point $x+a$ has weight $\ge3$.

**$e(d)$ (Lemma 3.1): Correct.**
- Linear case: one clique of size $d+1$.
- Affine case: bicliques over matched classes. Splitting a pair $s_1+s_2$ costs one dimension, and $(s_1+s_2-1)^2\ge s_1^2+s_2^2$ once $(s_1-1)(s_2-1)\ge\tfrac12$, so a single pair is optimal: $\lfloor(d+2)^2/4\rfloor$.
- Values $1,2,4,6,10,15,21$. Cor 3.2's maximum $15/\sqrt{32}$ at $d=5$ re-checks against $d=4$ ($2.5$) and $d=6$ ($2.625$).

**Thm 7.2 (case split): Correct, and exhaustive.** For an optimal decomposition:
- (R1) if some $A_k\subseteq\{x_i=1\}$;
- else (R2) if some non-orthogonal pair has a common $X$-weight-$\ge3$ element (Lemma 6.1 plus Lemma 1.2);
- else (R3) if no pair is $\theta$-close, where $\theta_{D_0}=2^{-(D_0-2)/2}=1/(2r)=\theta$, so the definitions agree;
- else, if some window $(D,D+g]$ with $D\in[D_0,D^\ast]$ is empty, (R4) via Thm 7.1;
- otherwise (Res) by definition.

"Both dimensions $\le D_0$" follows from Lemma 6.2(ii), whose proof I re-checked: dimension-3 codes with all weights $\le2$ do not exist, and the pure-$Z$ part has dimension $n-\dim(L_k+L_l)$.

Thm 7.1's arithmetic re-checks:
- $r^22^{-g}=1/16$;
- $\lVert c_H\rVert^2\le\tfrac{16}7N$;
- $N^2/4\le\tfrac{16}7\cdot\tfrac{225}{32}Nr$ gives $r\ge\tfrac7{450}N$.

## 7. Route 21: Lemma 1.1, Lemma 2.1, Thm 3.1, Thm 5.1

**Lemma 1.1 ($\delta_0$-class group kill): Correct.**
- Every $a_S$ is even, since the terms are even and $a_k\in U_{s_k}$. So $x+a_S\in\Lambda_2$ at $x_T=0$ forces $\lvert a_S\rvert=2$, $x=0$; the weight-1 case cannot occur.
- $\Pi\ne0$, because the group generated has no $\pm I$ besides $I$.
- WLOG even terms: $\tfrac12(1+Z^{\otimes m})$ fixes $\psi_\gamma$.

**Lemma 2.1 (commuting killers): Correct.**
- A dependency among $c\mapsto a_j\cdot c$ on $B_k$ means $\sum_Ja_j\in U_{s_k}$, which $(\ast)$ and independence exclude.
- The prescriptions ($a_i\cdot c_j=0$ and $a_j\cdot c_i=a_i\cdot b_j+a_j\cdot b_i$ for $i<j$) assign exactly one value per ordered pair, so they never conflict, and $\omega(q_i,q_j)=0$.

**Thm 3.1 (cherry): Correct.**
- The four non-membership conditions give $(\ast)$ for both terms.
- $v\ne u$ and $w\ne u$ follow from the definition ($u\in C_l(u)$).
- The hand check gives $\gamma'=\gamma-1$ with signs $-,-,+$. ✓

Prop 3.2 is also right.

**Thm 5.1 (reduction): Correct.** Optimal is either cherry or laminar, and the induction step needs $3(\tfrac12+\epsilon)\le2$, i.e. $\epsilon\le\tfrac16$. ✓

## 8. Route 1: Thm 7 ($D^6_2$ unique) and Thm 8 ($W_5$) (my own route)

### Thm 7: Gap-fixable. The conclusion is right; two sub-steps are wrong or unjustified as written.

**Gap 1 (Case A, both extend, $\kappa=\pm i$).** "Modulus $\tfrac1{\sqrt2}$ everywhere, so $t_3$ cannot fix 11 zeros" is not a proof: a full-layer $t_3$ of constant modulus $\tfrac1{\sqrt2}$ is not excluded by moduli alone.

*Fix (Proved).* Write $(t_1+t_2)\vert_1=z/\sqrt2$ with $z=\omega^{a(y)}$, $a$ odd. Then:
- $\lvert1-z/\sqrt2\rvert=\tfrac1{\sqrt2}$ on $S$ forces $z\in\{\omega,\bar\omega\}$ there, and then $t_3=\bar z/\sqrt2$ on $S$;
- $t_3=-z/\sqrt2$ on the 11 zeros.

So $\sqrt2\,t_3=\omega^{b}$ with $b=-a$ on $S$ and $b=a+4$ on the zeros.
- Write $a=2j+\sigma$ with $\sigma=\pm(-1)^{e_2+m}=1-2\tau$, so $\tau=e_2+m+{\rm const}$.
- Then $\beta:=(b-1)/2$ satisfies $\beta\equiv\tau+j+[y\in S]\pmod2$.
- On the layer, $e_2=[w=3]$, so $\beta\bmod2=[w=5]+\text{affine}$. That is a single-point indicator on a 4-flat, not affine.
- So $t_3$ is not a stabilizer term. ✓

**Gap 2 (Case B, lines).** The claim "$W_5-c\delta_q$ of rank 2 forces $q$ to be an edge through $v$ with $c=1$" is **false**. Rank 2 also holds for:
- $q=h_T$ (a weight-4 point), $c=\pm1$ (the $h$-type family);
- $q=1^6$, via the sieve-type family and the new family below.

So the argument as written does not exclude, e.g., the line $\{0,1^6\}$, or $\{p,p+1^6\}$ with $p$ an edge.

*Fix (Proved).* Use the $\{x_v=0\}$ side instead, where $D^5_2$ has rank 2, and the line's trace there is one point.
- *$p=0$ (line $\{0,1^6\}$).* The other two terms give a rank-2 decomposition of $D^5_2-a\delta_0$. That is impossible for every $a\ne0$:
  - common support: the zero set would be the 5 weight-4 points, but quadric level sets inside a $\lambda$-level have even size;
  - one support $V_5$: the other must contain the 5 weight-4 points, whose hull is $V_5$;
  - two 3-flats: the zeros force $\lvert B\rvert=4$, and then the uncovered plane would consist of 4 weight-4 points, whose sum $e_a+e_b+e_c+e_d$ is $\ne0$;
  - a 3-flat and a plane: $\lvert B\rvert\le1$. If $B=\emptyset$, all 5 zeros must lie among the 4 uncovered points. If $\lvert B\rvert=1$, the 3-flat would lie inside $\{0\}\cup\Lambda_2$, but $1+e(3)=7<8$;
  - smaller supports cover $<11$ points.
- *$p$ an edge $\{a,b\}$, the line's value there $\alpha$ (the case $p$ of weight 4 is symmetric).*
  - *Step 1.* At $v=a$ the trace on $\{x_a=1\}$ is $\alpha\delta_p$ with $p\in S$. The remainder $W_5-\alpha\delta_p$ has rank 2 only if $\alpha=1$; otherwise it is a $W_5$ with all five weights nonzero. Such a weighted $W_5$ has rank $\ge3$:
    - common support: 11 zeros, an odd number;
    - distinct supports: every $A_l\setminus B$ lies in $S$, and $S$ contains no plane;
    - two planes meeting in a line $\{s_3,z\}$: this forces $s_1+s_2=s_4+s_5$, a contradiction.
  - *Step 2.* Now pick $v\notin p$. The set $\{x_v=0\}$ contains $p$ but not $p+1^6$, so the remainder there is $D^5_2-\delta_p=K_5-e$, which has rank 3 (route 9: odd $m\ge7$). ✗

With both fixes Theorem 7 is proved. The remaining steps re-check:
- the odd-part reduction (31-of-32 ratio; $e_2=[w_3]$ is not affine on the odd layer);
- Case A with $\kappa=\pm1$ ($\lvert L\triangle S\rvert$ is a power of 2 only for $L=S\cup\{1^5\}$);
- "only $t_1$" and "only $t_2$" (degree-4 obstructions);
- B1 (equal plane traces, so one 3-flat; $6+6<15$);
- B2. It uses only the full-term part (c) of Theorem 8, which is unaffected below.

### Thm 8: Wrong (the list misses a family, so the count 157 is false)

**Counterexample (Proved).** On the 5-qubit odd layer, with $S=\{e_1,\dots,e_5\}$,
$$W_5=\delta_{11111}+(-1)^{x_3}\mathbf 1_{\{11111,\,10000,\,01000,\,00111\}}+\mathbf 1_{\{00100,\,00010,\,00001,\,00111\}}.$$
- Both 4-sets are planes: $11111+10000+01000+00111=0$, and $00111$ is the fourth point of $\mathrm{aff}(e_3,e_4,e_5)$.
- $(-1)^{x_3}$ takes the values $-1,1,1,-1$ on the first plane.
- The sum is $1-1=0$ at $11111$, $-1+1=0$ at $00111$, and $1$ on $S$.

The support dimensions are $(0,2,2)$ and the moduli are $(1,1,1)$. This is none of the listed families:
- $\mathcal F_{1,2}$ have no point term;
- $W_4$+point has its point in $S$;
- $h$-type has its point at a weight-3 $h_T$ and a line;
- sieve-type has two 4-dimensional terms.

**Where the proof breaks.** In (b), $q\notin S$ with distinct supports, the proof only considers "plane $\sqcup$ line" and 3-flat shapes. It misses two planes meeting in a single zero point $z$, which cancels there.

**Complete (b) analysis (Proved).** Supports: two planes $P_1,P_2$ with $P_1\cap P_2=\{z\}$ and $z\notin S\cup\{q\}$. Then:
- $(S\cup\{q\})\setminus\{z\}$ splits into two triples, each summing to $z$;
- the triple containing $q$ is $\{q,s_1,s_2\}$, so $q=\sum S=\omega$ and $z=h_{\{s_3,s_4,s_5\}}$;
- the values are $t_2=(1,1,1,x)$ and $t_1=(-c,1,1,-x)$, and the plane condition requires $cx=\pm1$, i.e. $c,x\in\{\pm1\}$.

This gives $10\cdot4=40$ decompositions. I re-checked the other overlap patterns (line intersection; point intersection at a support point; 3-flat shapes): none survive.

**Corrected statement (Proved modulo `14` Thm 2.1 and `03`'s $g_3$ list).** $W_5$ has exactly $157+40=197$ rank-3 decompositions. The new "two-plane" family is
$$c\,\delta_\omega\ +\ (\text{plane }\{\omega,s_1,s_2,h_{T}\},\ \text{values }(-c,1,1,-x))\ +\ (\mathrm{aff}(T)\ni h_T,\ \text{values }(1,1,1,x)),$$
with $T=S\setminus\{s_1,s_2\}$ and $c,x\in\{\pm1\}$.

**Consequences.**
- **Cor 8.1 still holds** (every rank-3 $K_{2,5}$ decomposition is a trivial lift, now of 197):
  - the new family is the only one with dimension profile $(0,2,2)$;
  - a plane $\{\omega,s_a,s_b,h\}$ has direction $\{e_a+e_b,\text{two weight-4 vectors}\}$, so it is parallel only to itself and never to an $\mathrm{aff}(T)$;
  - the twists are forced ($x'=x$ from the plane test, then $c'=c$).
- **(G3) still holds:** the moduli are in $\{1,\tfrac12\}$.
- **§32 is unchanged:** the modulus type $\{1,1,1\}$ was already present.
- **Thm 6 ($\chi(D^7_2)\ge5$) is unaffected:** it excluded point traces separately, so only $\mathcal F_1\cup\mathcal F_2$ enter, as the coordinator already noted for the other extra families.
- **Thm 7 is unaffected:** B2 uses only part (c), and the fixed Case B no longer uses the $W_5$ point list.

## Verdict

| # | item | verdict |
|---|---|---|
| 1 | 18 Thm 2.1; Cor 2.2 ($\tfrac92k^2$); Cor 2.3 ($k\ge n/3$); $\chi\le1+P(n)$ | **Correct** (Cor 2.2's alternative branch imports route 6 Lemma 5.1, which is not needed) |
| 2 | 26 Lemma 2.1, Thm 2.2 / Cor 2.3, Lemma 4.1 | **Correct**; route 4's slack lemma, on which Thm 2.2 rests, was re-derived independently (§2) |
| 3 | 29 Thm 2.3 | **Wrong** ("if" direction): self-orthogonal $\mathrm{span}\{1234,1256,1357\}$ gives $\omega^W=\mathbf 1_U-2\delta_0$. Correct criterion: pairwise **and triple** intersections even. The "only if" direction, which the mod-4 wall uses, is correct |
| 3 | 29 Cor 2.4 | **Correct** (uses only self-orthogonality; its examples satisfy the triple condition) |
| 4 | 25 Thm 4.2, Lemma 3.1, $g_w(2)=8$, Lemma 5.1 | **Correct** |
| 5 | 19 odd-coset theorem (5.1, 5.2, Cor 5.3) | **Correct** (cosmetic: REPORT's $\mu$ formula needs $\max(0,\cdot)$) |
| 6 | 23 Lemmas 1.1, 1.2, $e(d)$, Thm 7.2 | **Correct**; the case split is exhaustive |
| 7 | 21 Lemma 1.1, Lemma 2.1, Thm 3.1, Thm 5.1 | **Correct** |
| 8 | 01 Thm 7 ($D^6_2$ unique) | **Gap-fixable**, fixes given in §8: (Case A, $\kappa=\pm i$) a mod-2 exponent parity argument; (Case B, lines) the false "$q$ must be an edge" claim, replaced by $\{x_v=0\}$ remainders $D^5_2-a\delta_0$ and $K_5-e$. The conclusion stands |
| 8 | 01 Thm 8 ($W_5$: 157) | **Wrong**: explicit 3-term decomposition $\delta_{11111}+(-1)^{x_3}\mathbf 1_{\{11111,10000,01000,00111\}}+\mathbf 1_{\{00100,00010,00001,00111\}}$ is missing. Corrected count $197$ (a new two-plane family of 40). Cor 8.1, (G3), §32 and Thm 6 ($\chi(D^7_2)\ge5$) are unaffected |

**For the paper.**
- Items 1, 2, 4, 5, 6, 7 can be used as written.
- Thm 2.3 of route 29 must be stated with the triple condition, or as a one-directional "only if".
- Thm 7 of route 1 needs the two patched sub-steps.
- Thm 8 of route 1 must use the 197-list. Any argument that enumerates $W_5$ decompositions containing a point term must include the two-plane family. The two uses I know of do not: Thm 6 (point traces excluded) and Thm 7 B2 (uses only full-term decompositions).
