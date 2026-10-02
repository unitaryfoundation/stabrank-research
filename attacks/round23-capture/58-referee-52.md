# 58 -- Referee report on 52-exact-delta.md

Status (2026-09-28): DONE. All theorem-level claims of 52 Correct; two small text fixes (gadget identity sign in §1; "$C\supseteq\mathrm{RM}(1,n)$" false in §5.4, conclusion stands); new remark $r(e)\le h-1$ makes Conj 6.3 a near-restatement. See Hand-back.

Scope: 52 §1-§6 (the file has six sections; the brief's "§7 real-phase case" and "§8 capped closure" are 52 §6.1 and §6.2). Dependencies read: 39 §6 (Lemmas 6.1-6.2, Cor 6.3, Problem 6.4), 48 §4.2. Every step below was re-derived by hand.

Labels for verdicts: **Correct**, **Correct after fixes** (fix stated), **Gap**, **Wrong** (counterexample).

---

## 1. Lemma 4.1 (radical splitting): **Correct**

Re-derivation.
- *Translation rule, including $\Z_4$ linear parts.* Write $Q(y)=\sum_sa_sy_s+2\sum_{s<t}b_{st}y_sy_t\bmod4$ with $y_s\in\{0,1\}$. Over the integers $y_s\oplus e_s=y_s+e_s-2y_se_s$. So $a_s(y_s\oplus e_s)-a_sy_s\equiv a_se_s-2a_se_sy_s\pmod 4$, whose $y$-dependent part is $(-1)^{(a_s\bmod2)e_sy_s}$. The quadratic term changes by $2b_{st}(e_sy_t+y_se_t)$ plus a constant. Hence $\omega(y+e)\overline{\omega(y)}=c_e(-1)^{\beta(e,y)}$ with $\beta_{ss}=a_s\bmod2$ and $\beta_{st}=b_{st}$, exactly 52's convention. Since $D_e$ is multiplicative, $r_j=\omega_j\bar\omega_1$ has form $B_j=\beta_j-\beta_1$.
- *The subspace $M$.* $B_j(e,m)=(B_je)\cdot m$, so $M=\bigcap_j(B_je)^\perp$ has codimension exactly $r(e)$. It contains $e$ because $B_j(e,e)=0$ (admissibility), and $B(e,e)=\sum_sB_{ss}e_s$ is linear in $e$, as claimed.
- *$c_j=\pm1$.* For $y\in M$: $r_j(y+e)=c_jr_j(y)(-1)^{B_j(e,y)}=c_jr_j(y)$, with $c_j=r_j(e)/r_j(0)$. Applying this twice gives $r_j(y)=c_j^2r_j(y)$, and $r_j$ never vanishes, so $c_j^2=1$. The $\Z_4$ linear parts are harmless: an odd linear coefficient enters $B_{ss}$, and admissibility constrains exactly that. Examples: $r=i^{y_1}$ with $e=e_1$ is not admissible. $r=i^{y_1+y_2}$ with $e=e_1+e_2$ is admissible and gives $c=i^2=-1$. $r=i^{y_1+3y_2}$ gives $c=i^4=1$. The constant $\kappa$ cancels in $c_j$.
- *Eigen-splitting.* $T_er_j=c_jr_j$, so $P_\pm=\frac12(1\pm T_e)$ maps $V'=\mathrm{span}(r_j)$ onto $\mathrm{span}\{r_j:c_j=\pm1\}$. Also $\bar\omega_1(0)\delta_0^M=\sum_jc'_jr_j\in V'$ with $\bar\omega_1(0)\ne0$, and $T_e\delta_0=\delta_e$. So $\delta_0\pm\delta_e\in\mathrm{span}\{r_j:c_j=\pm1\}$.
- *Restriction.* If $K$ is a complement of $\langle e\rangle$ in $M$, then $e\notin K$, so $(\delta_0\pm\delta_e)\vert_K=\delta_0^K$. The $r_j\vert_K$ are Clifford phases on $K$, and multiplying by $\omega_1\vert_K$ returns the original $\omega_j\vert_K$. So each class, which is nonempty, has at least $E(\dim K)$ members, with $\dim K=h-1-r(e)$ exactly. Duplicates among the $r_j\vert_K$ only help.

*Sharpness (wording).* On the gadget, $\beta_S=\bigoplus_{i\in S}\begin{pmatrix}0&1\\1&0\end{pmatrix}$. This is right: $(-1)^{y_1}=i^{2y_1}$ has zero diagonal. For $e=e_1$ we get $r(e_1)=1$ and $c_S=-1$ iff $1\in S$. The two classes are $2^{t-1}$-element gadget families on $K=\{y_1=y_2=0\}$, so the gadget realises the recursion with equality *relative to its own subfamilies*. Equality in $p\ge2E(h-1-r)$ as a statement about $E$ is known only where $E(2t-2)=2^{t-1}$ is known, i.e. for $t\le3$ (using $E(0)=1$, $E(2)=2$, $E(4)=4$). Suggested wording: "sharp for $t\le3$, and tight along the gadget recursion in general".

*Side remark (Proved, new).* $B_j(e,e)=0$ means $B_je\in e^\perp$, so $r(e)\le h-1$ always, in addition to $r(e)\le p-1$. This matters for §6.3; see below.

## 2. Theorem 4.2 ($E(h)\ge h/2+1$) and the small values: **Correct**

- *Existence of an admissible $e$.* The maps $e\mapsto B_j(e,e)$, $j=2,\dots,p$, are $p-1$ linear functionals. So their common kernel has dimension $\ge h-p+1\ge1$ when $p\le h$. Then $r(e)\le p-1$ gives $h-1-r(e)\ge h-p$, and (F1) gives $E(h-1-r(e))\ge E(h-p)$.
- *Induction.* Suppose $p\le h$ and $E(k)\ge(k+2)/2$ for all $k<h$. Then $p\ge2E(h-p)\ge h-p+2$, so $p\ge(h+2)/2$. The case $p>h$ is trivial. Base cases: $E(0)=1$ ($\delta_0$ on a point is a constant) and $E(1)=2$. Correct.
- *Small values.* I recomputed $\mathrm{lb}(h)=\min\{p:\ p>h\ \text{or}\ p\ge2\,\mathrm{lb}(h-p)\}$ from $\mathrm{lb}(0..4)=1,2,2,4,4$:
  - $h=5$: $p=4$ passes ($2\,\mathrm{lb}(1)=4$); $p\le3$ fails. So $\ge4$.
  - $h=6$: $p=3$ fails ($2\,\mathrm{lb}(3)=8$), $p=4$ passes. So $\ge4$.
  - $h=7$: $p=4$ fails ($8$), $p=5$ passes ($2\,\mathrm{lb}(2)=4$). So $\ge5$.
  - $h=8$: $p=4$ fails ($2\,\mathrm{lb}(4)=8$), $p=5$ fails ($2\,\mathrm{lb}(3)=8$), $p=6$ passes. So $\ge6$.
  - $h=9$: $p=4,5,6$ fail ($2\,\mathrm{lb}(5),2\,\mathrm{lb}(4),2\,\mathrm{lb}(3)=8$), $p=7$ passes. So $\ge7$.
  - $h=10$: $p=4..7$ fail ($2\,\mathrm{lb}(6..3)=8$), $p=8$ passes. So $\ge8$.

  All four claimed values are confirmed. (The recursion is legitimate because $\mathrm{lb}$ is a valid lower bound at each smaller $h$, and $E$ is monotone.) Continuing: $E(11..14)\ge8$ and $E(15)\ge9$. So the plateau pattern is $h/2+O(1)$, as stated.
- *Cor 4.3 (iterated splitting): Correct*, and in fact simpler than the iteration.
  - For $e\in R$ the map $e\mapsto c_j(e)$ is a character of $R$: $r_j(y+e+e')=c_j(e)c_j(e')r_j(y)$ on $M$.
  - So $V'$ decomposes into $R$-isotypic parts $\mathrm{span}\{r_j:c_j=\chi\}$, and the isotypic projection of $\delta_0$ is $2^{-\rho}\sum_{e\in R}\chi(e)\delta_e$.
  - This restricts to $2^{-\rho}\delta_0^K$ on a complement $K$ of $R$ in $M$. Hence $p\ge2^\rho E(\dim M-\rho)$ in one step. No care about choosing successive complements is needed.
  - The consequence $p\ge2^{\lfloor h/(t+1)\rfloor}$ follows from the greedy isotropic construction (39 Cor 3.3), with $\mathrm{codim}\,M\le t\rho$.

## 3. Theorem 2.2 ($E(h)\ge4$ for $h\ge3$; $E(3)=E(4)=4$): **Correct**

- *(F2).* If $f$ vanishes off $0$, then $f=f(0)\prod_s(1+y_s)$, which has degree $h$ unless $f(0)=0$. Correct.
- *Bit degrees.* Write $Q(0)=0$ and $a_s=\alpha_s+2\gamma_s$. Then $L=\sum\alpha_sy_s$ and $H=\sum_s\gamma_sy_s+\sum_{s<t}(\alpha_s\alpha_t+b_{st})y_sy_t$, since the high bit of a sum of bits mod 4 is $e_2$. So $\deg L\le1$ and $\deg H\le2$. A nonzero constant $Q(0)$ adds a carry $L\cdot[\text{const}]$, which keeps $\deg\le2$. Lemma 2.1 is then immediate from (F2).
- *Case analysis.* All of it re-derived.
  - $c_3=0$ and $c_2=0$: correct.
  - $c_1=0$: $a\bar b$ is a Clifford phase, constant off $0$, hence constant, so $c_2a+c_3b=(c_2\kappa+c_3)b$. Correct.
- *Circle step.* $\lvert a(y)+c_1/c_2\rvert=\lvert c_3/c_2\rvert$ with $\lvert a(y)\rvert=1$. The two circles have distinct centres ($0$ and $-c_1/c_2\ne0$), so they meet in at most two points. Correct.
- *Two-value step.* This is the nice part, and it is correct.
  - Off $0$, each of the four bits is a function of one bit $\theta\in\{L_a,H_a\}$, so it equals $\epsilon+\lambda\theta$.
  - $\text{bit}+\epsilon+\lambda\theta$ has degree $\le2<h$ and vanishes off $0$, so it vanishes at $0$ as well.
  - Since $\theta$ takes both values off $0$, some $y\ne0$ has $\theta(y)=\theta(0)$. At that $y$ all bits agree with their values at $0$, so $\phi(y)=\phi(0)$, which contradicts $\langle c,\phi(y)\rangle=0\ne\langle c,\phi(0)\rangle$.
- $E(4)\le4$ is (F3). Fewer than three phases are covered by the $c_j=0$ cases. So $E(3)=E(4)=4$ holds for all families. Correct.

## 4. Lemma 3.1 and Theorem 3.2 (image size): **Correct** (two wording points)

- *Lemma 3.1.* $G\circ P$ has ordinary degree $\le$ the weighted degree of $G$. It vanishes off $0$, so $G(P(0))=G(0)=0$ by (F2). Also $2(\lceil h/2\rceil-1)\le h-1$. Correct.
  - **Wording:** the hypothesis "$\delta_0\in V$" is never used; Lemma 3.1 holds for every family.
  - The Chevalley–Warning remark is right. $G=\prod(1+\text{bits})$ over the $p-1$ nontrivial phases has weighted degree $3(p-1)$, and it vanishes on $W$ iff $0\notin W$.
- *Theorem 3.2.* Re-derived.
  - Let $S=W\cup\{0\}$ with $0\notin W$, and $k=\lceil h/2\rceil-1$.
  - If $\delta_0\vert_S$ lies in the image of $\mathrm{RM}(k,2p)$, this contradicts Lemma 3.1.
  - Otherwise some $\mu\in(\mathrm{image})^\perp$ has $\mu(0)=1$. Extending it by zero puts it in $\mathrm{RM}(k,2p)^\perp=\mathrm{RM}(2p-k-1,2p)$. Its weight is then $\ge2^{k+1}$, and its support lies inside $S$.
  - If $k\ge2p$, $\mathrm{RM}(k,2p)$ is everything and the first case applies.
  - $\phi\leftrightarrow P$ is a bijection given $Q_j(0)=0$, since $(L,H)\leftrightarrow i^Q$. So "distinct values of $\phi$" is "distinct points of $W$". Correct.
  - **Wording:** the theorem uses only $0\notin W$, which is weaker than $\delta_0\in V$. State it that way.
- *Sharpness.*
  - Even $h$: $\phi$ on the gadget is the character table evaluated at $o(y)\in\F_2^t\setminus0$. That gives exactly $2^t-1$ values. Correct.
  - Odd $h=2t+1$: the gadget with one extra single-bit block also attains $2^{t+1}-1=2^{\lceil h/2\rceil}-1$. So the bound is sharp for all $h$, not only even $h$.
- *Counting remark.* The hyperplane $w_2=w_1$ holds $4^{p-2}$ points of $\{1\}\times\mu_4^{p-1}$. So counting gives only $p\ge h/4+2$. Correct.

## 5. §1 (dual formulation) and §5 (exterior algebra, Prop 5.3)

**Lemma 1.1, Cor 1.2, Cor 1.3: Correct after one fix.**
- Checked:
  - Full support $\iff$ no pure-$Z$ stabilizer.
  - $H^{\otimes h}$ exchanges this with "no pure-$X$".
  - $cX^v$ stabilizes $i^{Q^\ast}\mathbf 1_{a+U}$ iff $v\in U$ and $D_vi^{Q^\ast}$ is constant on $a+U$, i.e. $v\in\mathrm{rad}(\beta^\ast\vert_U)$. Then $c=\pm1$ by applying $v$ twice.
  - Support size $2^r$ comes from the Fourier-support fact.
  - $H^{\otimes h}\delta_0\propto\lvert+\rangle^{\otimes h}$, and points are $X$-free with $U=0$.
  - Cor 1.3 (the dual supports must cover $\F_2^h$) is correct.
- **Fix (sign error):** the displayed self-duality identity $\mathbf 1_{\F_2^2}=(-1)^{y_1\vee y_2}+2\delta_{00}$ is false. At $00$ the right side is $3$; at $y\ne00$ it is $-1$.
  - Correct form: $\mathbf 1_{\F_2^2}=2\delta_{00}-(-1)^{y_1\vee y_2}$.
  - Also $H^{\otimes2}(-1)^{y_1\vee y_2}=-(-1)^{x_1\vee x_2}$, computed directly as $\tfrac12(-2,2,2,2)$. So the gadget is self-dual up to sign.

**5.1 (exterior algebra, $\mathrm{GL}_h$-action, $\Gamma_h=\{(1+\lambda)\mathrm{Exp}(\omega)\}$): Correct.**
- $\F_2[z]/(z_s^2)\cong\Lambda(\F_2^h)$ in characteristic 2, and linear substitutions are endomorphisms.
- $1+\ell=\mathrm{pm}(vv^\top)$: a rank-one form has vanishing $2\times2$ and larger minors.
- $1+\ell\ell'$ equals the product of the edge generators of the alternating form $a\wedge b$. The divided powers $\omega^{(k)}$, $k\ge2$, are Pfaffians of a rank-2 alternating form, hence $0$.
- The decomposition $\beta=dd^\top+A$ ($d$ the diagonal, $A$ alternating) gives $\mathrm{pm}(\beta)=(1+\lambda_d)\,\mathrm{pm}(A)$ with $\mathrm{pm}(A)=\sum_S\mathrm{Pf}(A_S)z^S=\mathrm{Exp}(\omega_A)$. This justifies the displayed description of $\Gamma_h$, which 52 states without proof. Check: $\prod_{s\in T}(1+z_s)=(1+\lambda_T)\mathrm{Exp}(\sum_{s<t\in T}z_sz_t)$; for $T=\{1,2\}$ this is verified by expansion.

**Prop 5.3: Correct.**
- The pairing $[ab]_{\mathrm{top}}$ is nondegenerate ($z^S\leftrightarrow z^{S^c}$).
- $\langle\mathrm{pm}\beta,\mathrm{pm}\gamma\rangle=\det(\beta+\gamma)$ by the homomorphism property.
- $\langle z^{[h]},g\rangle=g_\emptyset=1$.
- The reduction to diagonal $X$ is valid because $\{\mathrm{pm}(\mathrm{diag}\,d)\}=\{\prod_{s\in T}(1+z_s)\}$ already spans $\mathcal A_h$, by the expansion of $z^S$ given in 52.
- Gadget check: $\det X+\det(X+E_{12}+E_{21})=(x_{11}x_{22}+x_{12})+(x_{11}x_{22}+x_{12}+1)=1$.
- Reminder (not an error): $m(h)$ bounds $E(h)$ only through 39 Cor 6.3, i.e. for pm-independent families. 52 does not claim more.

**5.4 (RM duality gives only $m\ge4$): Correct after fix.**
- The characterisation "$1_B\in C^\perp$ with $\langle1_B,\det\rangle=1$" is correct.
- The implication "$C\supseteq\mathrm{RM}(r,n)\Rightarrow m\ge2^{r+1}$" is correct.
- The argument that $\beta_{11}\beta_{23}\notin C$ for $h\ge3$ is correct. Monomials that are not vertex-disjoint loop/edge sets occur in no $\det_X$, and each monomer–dimer monomial occurs in exactly one $\det_X$. So an element of $C$ containing $\beta_{11}\beta_{23}$ contains all of $\det_{123}$, which also has, e.g., $\beta_{12}\beta_{33}$.
- **Fix:** the closing claim "this route yields only $C\supseteq\mathrm{RM}(1,n)$" is false for the same reason. $\beta_{12}$ lies only in $\det_{\{1,2\}}=\beta_{11}\beta_{22}+\beta_{12}$, so $\beta_{12}\notin C$.
  - What is true: $C\supseteq\mathrm{RM}(0,n)$, and $C^\perp$ has no word of weight $2$. That is 39's argument: $\mathrm{pm}(\beta+\gamma)=1+z^{[h]}$ forces $\beta=\gamma$ for $h\ge3$.
  - So the minimum weight is $\ge4$, which gives exactly $m(h)\ge4$.
  - The conclusion of 5.4 stands; only the stated reason changes.
- **$\mathrm{GL}$ claim: Correct**, with a shorter proof. For $R\in\F_2^{h\times k}$, Cauchy–Binet gives $\det(R^\top\beta R)=\sum_{X,Y}\det R_{X}\det\beta_{X,Y}\det R_{Y}$. The $(X,Y)$ and $(Y,X)$ terms are equal ($\beta$ symmetric) and cancel mod 2. What is left is $\sum_X\det(R_X)\det\beta_X$, a combination of principal minors.

## 6. §6 (what a superlinear bound needs)

**6.1 (real phases $=s_2(\mathrm{OR}_h)$): Correct.** These all check:
- $(-1)^q=1-2q$.
- Evaluation at $0$ gives $\sum c_j=1$.
- $\mathrm{OR}=2\sum c_jq_j$.
- The converse uses $p+1$ real phases, with the constant $1=(-1)^0$.

So $E_{\mathbb R}-1\le s_2\le E_{\mathbb R}$. Further:
- $s_1(\mathrm{OR}_h)=2^h-1$: affine Boolean functions span $\{1,\chi_a\}$, and $\mathrm{OR}$ has full Fourier support. $2^h-1$ functions suffice, via $q_a=(1-\chi_a)/2$ with coefficients $2^{-h}$.
- The gadget gives $s_2(\mathrm{OR}_{2t})\le2^t-1$, because $q_\emptyset=0$ drops out.
- The transfer $E(h)\ge E_{\mathbb R}(h-E(h)+1)$ holds. On $\ker(L_2,\dots,L_p)$ all normalised phases are $\pm1$-valued.

**6.2 (closure framework capped at linear): Sketch, acceptable as labelled.**
- The layer hyperplane avoids $\phi(0)=\mathbf 1$ for $k\ge1$.
- Restricting a separator to the face $\{L=0\}$ does not raise its degree.
- High bits have weight 2, so $D(U)\ge2k$ follows from the recalled Hegedűs bound.
- The dependence on Hegedűs (degree $\ge k$ for polynomials vanishing on the weight-$k$ layer with $f(0)\ne0$, $k=2^s$, $m\ge2k$) is recalled, not proved. That is acceptable for a Sketch.
- The conclusion (hyperplane plus degree information cannot beat $\Omega(h)$) is sound modulo that citation.

**6.3 (Conjecture 6.3 and its reduction): the reduction Sketch is Correct. Two corrections to the discussion.**
- *Reduction.* The recursion $E(h)\ge2E(h-1-f(E(h)))$ is legitimate as an induction on $h$. It needs the conjecture only for minimal families at each $h$, because Lemma 4.1 uses only $E(\dim K)$, not the classes themselves. The three growth rates are computed correctly:
  - doubling cost $1+2^{(i+1)(1-\epsilon)}$, geometric, gives $h^{1/(1-\epsilon)}$;
  - cost $Ci$ gives $h\approx Ci^2/2$;
  - $O(1)$ cost gives $2^{\Omega(h)}$.
- *Correction 1: the conjecture is nearly a restatement.* Since $r(e)\le h-1$ always (§1 above), Conj 6.3 with $f(p)=Cp^{1-\epsilon}$ holds automatically, whenever an admissible $e$ exists, for families with $p\ge(h/C)^{1/(1-\epsilon)}$. So its entire content lies in the window $h/2<p<h^{1/(1-\epsilon)}$, which is exactly the regime it is meant to exclude.
  - It remains a legitimate target: it asks for a *structural witness*, a cheap radical direction.
  - It should not be presented as weaker than superlinearity; it is close to equivalent. This also bears on the numerics request (52 Next step 2). At $h\le7$ one always has $r(e)\le6$, and $\rho\le2$ there is weak evidence at best.
- *Correction 2: the "adding $h$ random phases" example.* It does not show that the conjecture "must be about minimal families" for $f=o(p)$. The gadget-plus-$h$ family has $p\approx2^{h/2}$ and $r(e)\le h-1\approx2\log_2p=o(p)$. So it satisfies $f=p^{1-\epsilon}$ and even $f=O(\log p)$. It refutes only the $f=O(1)$ form for non-minimal families. The sentence should say "$r(e)\approx\min(p,h)$" and restrict the minimality remark to $f=O(1)$.
- *Partial splitting (Sketch).*
  - $\mathrm{span}\{r_j,r_j\chi_j\}$ is $T_e$-invariant, where $\chi_j=(-1)^{B_j(e,\cdot)}$ on $M$ (codimension taken over $J$ only).
  - The eigenvectors $r_j(1\pm c_j\chi_j)$ are supported on half of the space.
  - The count is plausible as stated. I did not check that the half-supported pieces cannot be cheaper after restriction to $K$.
  - It is labelled Sketch, which is appropriate.

---

## Summary of verdicts

| Item | Verdict |
|---|---|
| (F1)–(F3) standing facts | Correct |
| Lemma 4.1 (radical splitting), including $c_j=\pm1$ with $\Z_4$ linear parts | **Correct**; "sharp" should read "sharp for $t\le3$, tight along the gadget recursion" |
| Thm 4.2 ($E(h)\ge h/2+1$), $E(7..10)\ge5,6,7,8$ | **Correct** (all four recomputed; also $E(11..14)\ge8$, $E(15)\ge9$) |
| Cor 4.3 (iterated splitting) | **Correct** (one-step isotypic proof suffices) |
| Lemma 2.1, Thm 2.2 ($E(3)=E(4)=4$) | **Correct** |
| Lemma 3.1 | **Correct**; hypothesis $\delta_0\in V$ superfluous |
| Thm 3.2 (image size $\ge2^{\lceil h/2\rceil}-1$) | **Correct**; needs only $0\notin W$; sharp for odd $h$ too |
| Lemma 1.1, Cor 1.2, Cor 1.3 (dual) | **Correct after fix**: gadget identity is $\mathbf 1=2\delta_{00}-(-1)^{y_1\vee y_2}$ |
| §5.1 exterior algebra, $\Gamma_h$ description | **Correct** (proof of the $(1+\lambda)\mathrm{Exp}(\omega)$ form supplied above) |
| Prop 5.3 | **Correct** |
| §5.4 RM duality negative | **Correct after fix**: $C\not\supseteq\mathrm{RM}(1,n)$ ($\beta_{12}\notin C$); $m\ge4$ comes from dual distance $\ge4$ |
| §6.1 real case $=s_2(\mathrm{OR}_h)$ | **Correct** |
| §6.2 closure capped at linear | Sketch, acceptable (rests on recalled Hegedűs) |
| §6.3 Conj 6.3 reduction | Sketch correct; discussion needs Corrections 1–2 |

No Gap and no Wrong verdict on any theorem-level claim.

---

## Hand-back

**Main results (referee).**
- Every Proved claim in 52 survives. **Lemma 4.1, Thm 4.2 ($E(h)\ge h/2+1$), Thm 2.2 ($E(3)=E(4)=4$ for all families) and Thm 3.2 (image size) are Correct**, each re-derived line by line.
- The $c_j=\pm1$ step is sound with $\Z_4$ linear parts. Odd linear coefficients live on the diagonal of $B_j$, and admissibility constrains exactly that diagonal.
- Two small fixes to the text:
  - the sign in the self-dual gadget identity;
  - the false parenthetical "$C\supseteq\mathrm{RM}(1,n)$" in 5.4. The conclusion $m\ge4$ stands via dual distance 4.
- Wording:
  - Lemma 3.1 needs no hypothesis, and Thm 3.2 needs only $0\notin W$.
  - "Sharp" for Lemma 4.1 means tight along the gadget recursion; it is literally sharp for $t\le3$.
- **New observation (Proved): $r(e)\le h-1$ always.** Hence Conj 6.3 with $f=p^{1-\epsilon}$ is automatic once $p\ge h^{1/(1-\epsilon)}$. It is a structural *reformulation* of superlinearity, not a weakening. Its content lies only in the window $h/2<p<h^{1/(1-\epsilon)}$. The "gadget plus $h$ random phases" example refutes only the $f=O(1)$ form for non-minimal families.

**Best exponent.** Unchanged: $E(h)\ge h/2+O(1)$ (linear). There is no gain for the program's exponent.

**Next step.**
1. Update 52 with the fixes above, and REPORT line "Route 52" from "unrefereed" to "refereed Correct (2 minor fixes)".
2. For numerics (route 53): record $\rho$ **relative to $h-1$**. A minimal family at $h\le7$ with $\rho\ge3$ would be informative; $\rho\le2$ is weak evidence.
3. The most promising sharpening of Thm 4.2 is to use Thm 3.2 inside the classes. Each class restricted to $K$ must itself have $\ge2^{\lceil\dim K/2\rceil}-1$ row types. Whether row-type counts across the two classes can be combined with the hyperplane constraint is untested (Sketch-level idea only).

**Needs from other routes.** The $\rho$ values of minimal families (route 53), and exact $E(5)$ ($4\le E(5)\le8$).

