# Referee 22 on route 20 (Q 7.3, localised exceptional set)

**Status (2026-09-27): DONE.** No Wrong verdict on any theorem or lemma. Thm 6.1 needs quantifier/bookkeeping fixes (Q1)–(Q3). One Wrong side claim: the "exact" value $\tfrac18$ in §5.2 is not the true capture (smallest instance $m=3$ gives $\tfrac1{16}$; in general the truth is in $[\tfrac1{16},\tfrac3{32}]$). §5.3's "far pieces cost $2^{-j}$" is misstated: they cost a factor $2$. §6.2's "Proved (negative)" is a Remark. Thm 6.1 needs a quantifier fix. New (Proved here): the fully incoherent nested chain, which 20 lists as the open test case of Conj 6.2, is resistant, with capture $<3\cdot2^{-\rho/2}$. See the Hand-back.

Referee: agent 22. I read 20 in full, 03 §§2 and 6, 10 §§1, 5.3 and 6, and 15 §§(5)–(7). Notation is 20's: $F$ is a flat (the cell), $f=\dim F$, $\sigma=\mathbf 1_Fs$, $G_l=F\cap B_l$, $a_l=\mathrm{codim}_FG_l$, and $F_{\rm fid}$ is the fidelity.

## 1. Lemma 1.1 and Lemma 1.2

### Lemma 1.1. Verdict: Correct

I re-derived it line by line.
- **Setup.** $P=\mathbf 1_{F\setminus Z}$, and $Pw=Py$ with $y\in Y$. Then $\lVert P(\sigma-w)\rVert=\lVert P\sigma-Py\rVert\ge\mathrm{dist}(P\sigma,PY)$.
- **Distance to $PY$.** $\mathrm{dist}^2=\lVert P\sigma\rVert^2-\sup_{u\in PY}\lvert\langle P\sigma,u\rangle\rvert^2/\lVert u\rVert^2$.
- **The case $Py'=0$ is harmless.** If $y'\in Y$ has $Py'=0$, then $\lVert y'\rVert^2=\lVert\mathbf 1_Zy'\rVert^2\le\theta^2\lVert y'\rVert^2$, so $y'=0$ since $\theta<1$. Hence $P$ is injective on $Y$, and parametrising $u=Py'$ loses nothing.
- **Numerator.** $\langle P\sigma,Py'\rangle=\langle\sigma,y'\rangle-\langle\mathbf 1_Z\sigma,\mathbf 1_Zy'\rangle$. The first term is $\le\sqrt\kappa\lVert\sigma\rVert\lVert y'\rVert$, since $\langle\sigma,y'\rangle=\langle P_Y\sigma,y'\rangle$. The second is $\le\sqrt z\lVert\sigma\rVert\cdot\theta\lVert y'\rVert$.
- **Denominator.** $\lVert Py'\rVert^2\ge(1-\theta^2)\lVert y'\rVert^2$.
- **Simplified form.** $\epsilon(1+\sqrt\epsilon)^2\le\tfrac94\epsilon$, then divide by $\tfrac34$ to get $3\epsilon$, and add $z\le\epsilon$. Correct.

The two sanity reductions are right:
- $Y=0$ gives $1-z$ (private mass).
- $Z=\emptyset$ gives $1-\kappa$. That is exactly 10 Prop 6.3's conclusion once $\kappa$ is taken as the exact capture $\lVert P_Y\sigma\rVert^2/\lVert\sigma\rVert^2$, and Lemma 2.2(1) computes it by 10's coset count.

*Break attempts.*
- Take $Y$ spanned by one vector concentrated on $Z$. Then $\theta\to1$ and the bound degrades continuously, as it should.
- Take $\sigma$ supported on $Z$. Then $z=1$ and $g^2\le0$, vacuous as it should be.

No counterexample is possible: the proof is a two-line Hilbert-space argument.

**Remark on §0's wording.** §0 lists "$\beta\le\epsilon$" among the constants. The $1-4\epsilon$ statement needs the **combined** $\kappa=\sum\kappa_i/(1-\beta)$ and $\theta^2=\sum\theta_i^2/(1-\beta)$ to be $\le\epsilon$, as Thm 2.3 correctly says. Cosmetic.

### Lemma 1.2. Verdict: Correct

- **Gram step.** $\sum_{i\ne i'}B_{ii'}\lVert y_i\rVert\lVert y_{i'}\rVert\le\lVert B\rVert\sum\lVert y_i\rVert^2$, because $B$ is symmetric and entrywise nonnegative, so $v^{\mathsf T}Bv\le\lVert B\rVert\lVert v\rVert^2$. The decomposition $y=\sum y_i$ need not be unique. The inequality holds for every decomposition, and it forces the sum to be direct when $\beta<1$.
- **Capture constant.** $\lvert\langle\sigma,y\rangle\rvert\le\sum_i\lVert P_{Y_i}\sigma\rVert\lVert y_i\rVert$, then Cauchy–Schwarz, then the Gram step.
- **$\theta$ constant.** $\lVert\mathbf 1_Zy\rVert\le\sum_i\theta_i\lVert y_i\rVert$, then the same two steps.
- **Remark after Prop 4.3** (replace $\sum\theta_i^2$ by $\lVert T\rVert$ with $T_{ii'}=\sup\lvert\langle\mathbf 1_Zy_i,\mathbf 1_Zy_{i'}\rangle\rvert/(\lVert y_i\rVert\lVert y_{i'}\rVert)$). Correct. With $t_i=\lVert y_i\rVert$ we get $\lVert\mathbf 1_Zy\rVert^2\le\sum_{i,i'}T_{ii'}t_it_{i'}\le\lVert T\rVert\sum t_i^2$. Here $T$ includes its diagonal $T_{ii}=\theta_i^2$.

## 2. Lemma 2.1, Lemma 2.2 and Theorem 2.3

### Lemma 2.1. Verdict: Correct

(2) is 10 Lemma 1.2 with ambient space $F$. For $h$ in the radical $X_l$, $\psi_l\mathbf 1_{G_l}$ is multiplied by a $\pm1$ character $c_h$ under translation by $h$, because $G_l+h=G_l$. So its $F$-transform lives on one coset of $X_l^{\perp_F}$.

The support is the **whole** coset, with constant modulus. Parseval checks this: the total mass is $2^{f+g}$, the Gauss modulus squared is $2^{g+\dim X_l}$, so there are $2^{f-\dim X_l}$ points. I use this below for the class–singleton entry.

### Lemma 2.2. Verdict: Correct (all five parts re-derived)

1. **$\kappa_C$.** $\bar\Phi_C\sigma$ is a full-support stabilizer phase on $F$ (this needs $F\subseteq B_s$, which is assumed). So its $F$-transform is flat on a full coset $\zeta+R_C^{\perp_F}$. $Y_C$ is the $\bar\Phi_C$-twist of a coordinate subspace in the character basis. So the captured fraction is exactly $\lvert S_C\cap(\zeta+R_C^{\perp_F})\rvert2^{r_C-f}$.
   - Two cosets of $X_l^{\perp_F}$ and $R_C^{\perp_F}$ meet in $\emptyset$ or in a coset of $(X_l+R_C)^{\perp_F}$.
   - The refinement via $K\le X_l$ is right.
2. **$\theta_C$.** On the flat $Z_e=z_0+\vec Z_e$, characters $\xi,\xi'$ with $\xi-\xi'\in\vec Z_e^{\perp_F}$ restrict to the same character up to the constant $\chi_{\xi-\xi'}(z_0)$. Grouping $S$ into classes modulo $\vec Z_e^{\perp_F}$ and applying Cauchy–Schwarz inside each class gives
$$\lVert\mathbf 1_{Z_e}g\rVert^2\le2^{\dim Z_e}\max_\xi\lvert S\cap(\xi+\vec Z_e^{\perp_F})\rvert\sum\lvert a_\xi\rvert^2 .$$
   Also $\lVert g\rVert^2=2^f\sum\lvert a_\xi\rvert^2$. The second form is
$$2^{\dim Z_e-f}\cdot2^{f-\dim(X_l+\vec Z_e)}=2^{\dim(X_l\cap\vec Z_e)-\dim X_l}.$$
   The union bound over $e$ is fine.
3. **Singletons.** $\lvert\langle\sigma,\mathbf 1_F\tau_l\rangle\rvert^2/(\lVert\sigma\rVert^2\lVert\mathbf 1_F\tau_l\rVert^2)=\gamma^2\lvert G_l\rvert^2/(\lvert F\rvert\lvert G_l\rvert)=\gamma^22^{-a_l}$. Also $\theta_l^2=\lvert G_l\cap Z\rvert/\lvert G_l\rvert$, because $\tau_l$ has constant modulus on $G_l$. Correct.
4. **Cross cosines** (the part singled out for checking). I re-derived all three directly, without going through 10 Prop 5.2.
   - **Class–class.** In the orthonormal character bases of $Y_C$ and $Y_{C'}$, the cross Gram is $K_{\xi\xi'}=2^{-f}\widehat\Psi(\xi-\xi')$ up to unimodular factors, with $\Psi=\bar\Phi_C\Phi_{C'}$. So $\lvert K_{\xi\xi'}\rvert=2^{(r-f)/2}\mathbf 1[\xi-\xi'\in\zeta+R^{\perp_F}]$.
     - The sup cosine is $\lVert K\rVert$.
     - A row of $K$ at $\xi\in S_C$ sums to at most $2^{(r-f)/2}\sum_{l\in C'}2^{f-\dim(X_l+R)}=\alpha_{CC'}$.
     - The Schur test gives $B_{CC'}^2\le\alpha_{CC'}\alpha_{C'C}$. **Correct.**
   - **Class–singleton.** $Y_l$ is one-dimensional, so $B_{C,l}^2$ is exactly the captured fraction of $u=\mathbf 1_F\tau_l$ by $Y_C$. Now $\bar\Phi_Cu$ is a constant times $\psi\mathbf 1_{G_l}$, where $\psi$ has radical $R\le\vec G_l$. By the Parseval count under Lemma 2.1, its $F$-transform is flat on a **full** coset of $R^{\perp_F}$, of size $2^{f-r}$. Hence
$$B_{C,l}^2=\frac{\lvert S_C\cap\text{coset}\rvert}{2^{f-r}}\le\sum_{t\in C}2^{r-\dim(X_t+R)}=\sum_{t\in C}2^{\dim(X_t\cap R)-\dim X_t}.$$
     This is the stated formula, and the calibration $2^{g-f}$ is right. **Correct.** The product-of-two-factors derivation in 20's proof also lands on it, but the direct route is cleaner.
   - **Singleton–singleton.** Exact. For $l,l'$ both different from $s$, "$\gamma_{ll'}$" must mean $\lvert\mathbb E_{G_l\cap G_{l'}}\bar\omega_l\omega_{l'}\rvert$: the overlap on $F\cap B_l\cap B_{l'}$, not on $B_l\cap B_{l'}$. Cosmetic.
5. **$z$.** Union bound. **Correct.**

### Theorem 2.3. Verdict: Correct

- On $F\setminus Z$, $w$ is a combination of $\mathbf 1_F\tau_l$ over classes and singletons. Exceptional pieces vanish there because $Z\supseteq G_e$. Pieces not meeting $F$ vanish on $F$.
- These restrictions lie in $Y=\sum Y_C+\sum Y_l$, which over-approximates the true span. Lemma 1.1 only needs the constants of some $Y$ containing them.

**The claim "$Z$ is measured in $s$'s own support".** Correct and elementary: $\sigma$ has constant modulus on $F\subseteq B_s$, so $z=\lvert Z\rvert/\lvert F\rvert\le\sum_e2^{-a_e}$.

The substance is elsewhere. $z$ is small **by the choice of $\mathcal E$**, and the whole price of the exceptional set moves into $\theta$. 20 says this itself (§4.2). So "a large exceptional set never occurs by itself" (Prop 4.2(2)) is **correct but tautological**, given the threshold rule.

**Answer to referee 15's gap.** Correct. The objection concerned blocks with $X_t=\{0\}$ inside a class. There are two ways around it:
- 20's way: declare such a piece exceptional, at cost $2^{-a}$ in $z$ and $\sum_t2^{-\dim X_t}$ in $\theta_C^2$;
- or (my addition) keep it as a **singleton**. By the class–singleton formula, a piece meeting $F$ in a point has $R=\{0\}$, so $B_{C,l}^2\le\sum_t2^{-\dim X_t}\le\lvert C\rvert2^{b_C-f}$. It is equally cheap.

So localisation plus either choice removes the "contributes exactly 1" artefact.

## 3. Theorems 3.1–3.3 (resistant-mass capture)

### Theorem 3.1. Verdict: Correct (one wording point)

- **Per-cell inequality.** On $F$, $\mathbf 1_Fv=y+e$, with $e$ supported in $Z_F$. Then
$$\lVert\mathbf 1_Fv\rVert^2\ge\lVert\mathbf 1_{F\setminus Z_F}y\rVert^2\ge(1-\theta_F^2)\lVert y\rVert^2\ge(1-\theta_F^2)(1-\beta_F)\sum_{\rm groups}\lVert y_i\rVert^2 .$$
  Dropping the class terms leaves the singletons, with $\lVert y_l\rVert^2=\lvert c_l\rvert^2\lvert G_l\rvert2^{-m_l}$. The $\theta_F^2$ used is the combined one of Lemma 1.2, which is what the theorem defines.
- **Summing.** Disjoint cells give $\lVert v\rVert^2\ge\sum_l\lvert c_l\rvert^2\varrho_l$.
- **Capture step.** This is 03 Thm 2.2 verbatim. It uses $\lvert\langle\Pi_{R^c}\tau_l,u\rangle\rvert\le N^{-1/2}2^{-m_l/2}\lvert B_l\cap\Lambda\rvert\le\sqrt{F_{\rm fid}}$, valid for the flat target, as referee 09 noted.
- **Wording.** The theorem asks $\beta_F<1$ and $\theta_F<1$ on **every** cell. A cell with bad constants should simply be left out of $\mathcal K$ (cells are free). State this, because Thm 6.1 says "for every system of cells".

**Containment claims.** I checked all four.
- **03 Lemma 2.1 / Thm 2.2.** Correct. The private part is a union of points, and points are flats, so the partition into flats is trivial. Each point cell carries one piece, with $\beta=\theta=0$, so $\varrho_l=\pi_l$ exactly.
- **03 Thm 6.4 (clean form).** Correct, and with the **same** constant. In 03 the cells are the single-cover points of $B_j\setminus Q$ and the whole clean flats $W_{jl}$.
  - A clean $W_{jl}$ meets no third support, so only $j,l$ are present.
  - Both are singletons with $B_{jl}=\gamma_{jl}\le2^{-1/2}$ (non-constant relative phase, 03 Lemma 6.3), and $\theta=0$.
  - So $\varrho_j\ge(1-2^{-1/2})\pi'_j$. Thm 3.1 with $\eta'=(1-2^{-1/2})\eta$ and $L=\{\pi'_j\ge\eta\}$ reproduces 03 Thm 6.4's display exactly.
  - Thm 3.1 allows any $L$ with $\varrho_l\ge\eta'$. Its heavy union is $\subseteq R'$, which can only help.
  - Referee 13 found that 11's Thm 3.2 row 2 was only a weaker variant of 03 Thm 6.4. **Here the containment is full.**
- **Multiplicity at high rank.** $\beta\le$ the maximum row sum $\le(\mu-1)2^{-r/2}$. Correct.
- **"New" bullet.** Correct. It is just the theorem applied to a piece with no private mass.

### Theorem 3.2. Verdict: Correct

- If $c_l\ne0$, then $\mathbf 1_Fv=c_l\mathbf 1_F(\tau_l-w)$ with $w=-c_l^{-1}(v-c_l\tau_l)\in\mathrm{span}(\mathcal S\setminus l)$.
- Pointwise, $\sum_{l\in L:\,x\in U_l}\mu_l^{-1}\le1$: each $\mu_l$ is at least the number of $L$-sets through $x$.

### Theorem 3.3. Verdict: Correct

- **Arithmetic.** $(\sqrt a+\sqrt b)^2\le2a+2b$, with $b=\lvert L\rvert F_{\rm fid}/\eta\le2MF_{\rm fid}\le(1-\delta^2)/8$. Hence $\lvert\Lambda\cap R\rvert/N\ge\tfrac38(1-\delta^2)$.
- **Second statement.** It needs $D_\ast$ defined by $M\,D(D_\ast)\le\tfrac14(1-\delta^2)N$, as in 11 Thm 4.3(4). Fine.
- **Hand-back item 3 wording.** It says "not certified on $\tfrac19$ of their support". It should read "certified on less than $\tfrac89$ of their support".

## 4. Lemma 5.0 and the adversary tests of §5

### Lemma 5.0. Verdict: Correct

- $X\supseteq X'$ implies $X^{\perp_F}\subseteq X'^{\perp_F}$. So $\xi_l+X_l^{\perp_F}\subseteq\xi_l+X_{l_q}^{\perp_F}$, and the congruence hypothesis makes these all one coset.
- $\theta_C$ for a single coset $X^{\perp_F}$: $2^{\dim Z-f}\lvert X^{\perp_F}\cap\vec Z^{\perp_F}\rvert=2^{\dim(X\cap\vec Z)-\dim X}$. Correct.

### §5.2, referee 15's cycle. Verdict: bound Correct; "exact" WRONG

**What is right.**
- *Setup.* 15's phases are $\omega_i=(-1)^{G+H_i}$ on $V_i$. The pairs of $H_i$ lie in $\{j+1,\dots,3j\}\subseteq\{j+1,\dots,m\}$.
- *$F_1$.* $F_1=V_0\cap\{y_1=1\}$ meets no $V_i$ with $i\ge1$.
- *$F_2$.* $F_2=\mathrm{span}(e_2,\dots,e_m)$, and $G_i=\mathrm{span}(e_{i+1},\dots,e_m)$ has codimension $i-1$.
- *Twisted pieces.* $\psi_i=(-1)^{\sum_{2\le s\le i}y_{j+2s-1}y_{j+2s}}$, since $G$ cancels. Its radical is as stated, and the character is trivial: for $h$ in the radical of a sum of disjoint products, $q(x+h)-q(x)=q(h)=0$.
- *Nesting.* The $X_i$ decrease, so Lemma 5.0 applies with $S=X_j^{\perp_F}$.
- *Test piece.* The twisted test phase is $(-1)^{y_{j+1}y_{j+2}}$. Its Fourier support is all of $R^{\perp_F}$ (4 points), and $X_j^{\perp_F}\cap R^{\perp_F}=(X_j+R)^{\perp_F}=\{0\}$. So $\kappa=\tfrac14$ **exactly** (not only $\le$).
- *Conclusion.* $\min_w\lVert s-w\rVert^2\ge\tfrac12+\tfrac34\cdot\tfrac12=\tfrac78$. So the web captures $\le\tfrac18$. **Correct.**

**What is wrong.** 20 says "Piece 1 alone captures $\gamma^2\cdot2^{-1}=\tfrac14\cdot\tfrac12=\tfrac18$", and "bound $=$ truth".
- Piece 1 alone captures
$$\lvert\langle\tau_0,\tau_1\rangle\rvert^2=\big(2^{-m}\gamma\lvert V_0\cap V_1\rvert\big)^2=\big(2^{-m}\cdot\tfrac12\cdot2^{m-1}\big)^2=\tfrac1{16}.$$
- The value $\tfrac18$ is the capture of $\mathbf 1_{F_2}s$ by $\mathbf 1_{F_2}\tau_1$ measured in $s$'s norm, i.e. $\kappa_1\lVert\mathbf 1_{F_2}s\rVert^2$. But $\mathbf 1_{F_2}\tau_1$ is not in the span.
- The cell-local bound throws away the mass that web pieces carry **outside** $F$ (here outside $V_0$), and that mass counts in $\lVert w\rVert$.

**Smallest counterexample ($m=3$, $j=1$).** Coordinates $y_1,\dots,y_4$ and $G=y_1y_2+y_2y_3+y_3y_4$. The pieces are $\tau_0=2^{-3/2}(-1)^G\mathbf 1_{V_0}$ and $\tau_1=2^{-3/2}(-1)^{G+y_2y_3}\mathbf 1_{V_1}$. The web is $\{\tau_1\}$.
- Its capture of $\tau_0$ is $(2^{-3}\sum_{y_2,y_3}(-1)^{y_2y_3})^2=(2/8)^2=\tfrac1{16}$.
- The claimed exact value is $\tfrac18$.

**True value for general $m$ (Proved here): it lies in $[\tfrac1{16},\tfrac3{32}]$.**
- *Reduction.* Let $U=\{\omega_1h\,\mathbf 1_{F_2}:h\text{ invariant along }e_{j+1},e_{j+2}\}\oplus L^2(\F_2^{m+j}\setminus V_0)$.
  - Every web piece lies in $U$: on $V_0$ it vanishes off $F_2$, and on $F_2$ it has this form.
  - $P_Us=\tfrac12\,2^{-m/2}\omega_1\mathbf 1_{F_2}$, since the average of $(-1)^{ab}$ over $(a,b)\in\F_2^2$ is $\tfrac12$. So $\lVert P_Us\rVert^2=\tfrac18$.
  - Hence $\mathrm{cap}(s)=\tfrac18\,\mathrm{cap}(\hat u)$, with $\hat u=2^{-(m-1)/2}\omega_1\mathbf 1_{F_2}$.
- *Lower bound.* $\lvert\langle\hat u,\tau_1\rangle\rvert^2=\lvert F_2\rvert/\lvert V_1\rvert=\tfrac12$, which gives $\tfrac1{16}$.
- *Upper bound.* On $V_1\cap\{y_2=1\}$ only $\tau_1$ lives: every $V_i$ with $i\ge2$ has $y_2=0$. Write $w=\sum c_i\tau_i$, $p=\lVert c_1\tau_1\mathbf 1_{y_2=1}\rVert=\lvert c_1\rvert/\sqrt2$ and $X=\lVert w\mathbf 1_{y_2=0}\rVert$.
  - $\langle\hat u,\tau_1\mathbf 1_{y_2=1}\rangle=2^{-3/2}$ and $\lVert\hat u\mathbf 1_{y_2=0}\rVert^2=\tfrac12$.
  - So $\lvert\langle\hat u,w\rangle\rvert\le p/2+X/\sqrt2$, while $\lVert w\rVert^2\ge p^2+X^2$.
  - Hence $\mathrm{cap}(\hat u)\le\tfrac14+\tfrac12=\tfrac34$, and $\mathrm{cap}(s)\le\tfrac3{32}<\tfrac18$.

**Consequence.** The theorem's bound is valid but not sharp: it loses at least a factor $\tfrac43$ here. Calibration statements ("bound $=$ truth", REPORT line "captured at most $1/8$, which is exact") must be corrected to "within a factor $2$".

The loss is structural. Cell-local resistance is a lower bound on $\lVert\mathbf 1_F(s-w)\rVert$ only, and it cannot see that the imitating combination pays norm off $F$. That is a possible future gain: a "two-sided" localisation that also charges $\lVert\mathbf 1_{F^c}w\rVert$.

*Non-agreeing variant.* Correct.
- $\mathrm{rk}(Q+H_1)\ge\mathrm{rk}\,Q-2\ge f-3$, so $r\le3$.
- $z=2^{-j'}$.
- $\theta^2\le\tfrac12$ by Lemma 5.0: $X_{j'}\cap\vec G_{j'+1}$ drops only $e_{j'+1}$.
- $\kappa\le2^{\dim(X_{j'}\cap R)-\dim X_{j'}}\le2^{3-(m-3j'+2)}$.
- So $g^2\ge1-O(2^{-m/8})$ on $F_2$, and the captured fraction is $2^{-\Omega(m)}$.

### §5.3, far pieces. Verdict: Correct after fix

- **Ambient space.** $V_i$ for $i\le m$ needs coordinates up to $y_{2m}$, not $y_{m+j}$. Enlarge the ambient space.
- **The arithmetic is right:** $g^2\ge1-2^{-j}-2(\tfrac12+2^{-(j+1)/2})^2=\tfrac12-O(2^{-j/2})$, since $\theta^2=\tfrac12$ exactly.
- **But "the complementary and far pieces cost $2^{-j}$ in total" is wrong.**
  - Adding them changes the $F_2$-capture bound from $\tfrac14$ to $\tfrac12+O(2^{-j/2})$. The factor $1/(1-\theta^2)=2$ applies to $\kappa$.
  - So the bound on $s$ goes from $\tfrac18$ to $\tfrac14+o(1)$.
  - $z=2^{-j}$ is small, but $\theta^2=\tfrac12$ is not.
- **Alternatives do not help.**
  - Making the far pieces singletons fails with the crude class–singleton bound: for $i$ just above $j$, $\dim G_i=m-i>\dim X_t$, so the bound exceeds 1.
  - Splitting $F_2$ along $y_{j+1}$ gives the same $\tfrac12$.
- Replace the sentence by: "the far pieces cost a factor $2$ (through $\theta^2=\tfrac12$), not a vanishing amount".

### §5.4, complete nested chains. Verdict: Correct

**Resistance bound.**
- The class $\{A_i:i\ge f-a\}$ with $\Phi=1$ has blocks $\vec A_i$ and $\xi=0$.
- $Z=A_{f-a-1}$, so $z=2^{-a-1}$.
- $\theta^2\le2^{\dim(\vec A_{f-a}\cap\vec A_{f-a-1})-(f-a)}=\tfrac12$.
- $\kappa\le2^{r-\dim(\vec A_{f-a}+R)}\le2^{a-\rho}$.
- Hence $1-g^2\le2^{-a-1}+2(2^{(a-\rho)/2}+2^{-(a+2)/2})^2\le\tfrac32\cdot2^{-a}+4\cdot2^{a-\rho}$.
- At $a=\rho/2$ this is $5.5\cdot2^{-\rho/2}$. For odd $\rho$, $a=\lfloor\rho/2\rfloor$ gives $\le3.5\sqrt2\cdot2^{-\rho/2}<5.5\cdot2^{-\rho/2}$.

**Haar cross-check.** Correct.
- The $e_i=\mathbf 1_{A_i}-2\cdot\mathbf 1_{A_{i-1}}$ are orthogonal to one another and to $\mathbf 1_{A_f}$: $e_{i'}\equiv-1$ on $A_{i'-1}\supseteq A_i$, and $\sum e_i=0$.
- They span the chain, and $\lVert e_i\rVert^2=2^i$.
- $\lvert\langle s,e_i\rangle\rvert^2/2^i=2^{i-f}\lvert\mu_i-\mu_{i-1}\rvert^2$, where $\mu_i=\mathbb E_{A_i}\bar\omega$.
- Rank drops by $\le2$ per codimension.

### §5.5. Verdict: Correct

- **Kerdock.** $\beta\le(p-1)2^{-(f-1)/2}$ and $\kappa\le p2^{-(f-1)}/(1-\beta)$. The loss is actually $O(p2^{-f})$ while $\beta\le\tfrac12$, which is better than the stated $O(p2^{-f/2})$. It is vacuous at $p\approx2^{f/2}$.
- **Route 11 Example 1.1.** $\kappa_1=\kappa_2=\lvert1\pm i\rvert^2/4=\tfrac12$ and $\beta=0$, so $g^2=0$. Correct.

### New (Proved): the fully incoherent nested chain is resistant

20 §5.4 and Conj 6.2 leave open the chain with characters that are incoherent modulo the class block. The natural test case is **not** an obstruction, because it should be grouped as singletons, not as one class.

**Proposition R.1. Proved.** Let $A_0\subset A_1\subset\dots\subset A_f=F$ be nested flats with $\dim A_i=i$, and let $p_i=\chi_{\eta_i}\mathbf 1_{A_i}$ (a $\pm1$ character times a constant, on an affine $A_i$). Assume **pairwise disagreement on the smaller flat**: for $i<i'$, $\bar\chi_{\eta_i}\chi_{\eta_{i'}}$ is non-constant on $A_i$. Let $s=2^{-f/2}\omega\mathbf 1_F$ be a stabilizer state whose phase $\omega$ has rank $\rho$ on $F$ relative to every character. Then
$$\mathrm{cap}_{\{p_i\}}(s)=\sum_{i=0}^f2^{i-f}\lvert\mathbb E_{A_i}\bar\omega\chi_{\eta_i}\rvert^2\ \le\ \sum_{c\ge0}2^{-c}2^{-\max(0,\rho-2c)}\ <\ 3\cdot2^{-\rho/2}\quad(\rho\text{ even}).$$
*Proof.*
- **Orthogonality.** For $i<i'$, $\langle p_i,p_{i'}\rangle=\sum_{A_i}\bar\chi_{\eta_i}\chi_{\eta_{i'}}=0$, since a non-constant character on a flat sums to $0$. So the $p_i$ are orthogonal, and the capture is $\sum_i\lvert\langle s,p_i\rangle\rvert^2/\lVert p_i\rVert^2$.
- **Each term.** $\lvert\langle s,p_i\rangle\rvert^2/2^i=2^{-f}2^{2i}\gamma_i^2/2^i$, with $\gamma_i=\lvert\mathbb E_{A_i}\bar\omega\chi_{\eta_i}\rvert$.
- **Rank on $A_i$.** A $\pm1$ character does not change the second-difference form, so $\bar\omega\chi_{\eta_i}$ has the rank of $\omega$ on $A_i$. Compressing to codimension $c=f-i$ drops the rank by at most $2c$ (15, Lemma 5.5 fix). So $\gamma_i\le2^{-\max(0,\rho-2c)/2}$.
- **Summing.** $\sum_{c<\rho/2}2^{c-\rho}<2^{-\rho/2}$ and $\sum_{c\ge\rho/2}2^{-c}=2\cdot2^{-\rho/2}$. $\square$

**In 20's language.** This is Theorem 2.3 with every chain member a singleton and $Z=\emptyset$. Then $B=0$, $\theta=0$ and $\kappa=\sum_l\kappa_l$. No exceptional set is needed.

**What stays open.** Mixed chains, where some pairs agree on the smaller flat and others do not, remain open. Agreement on the smaller flat is not transitive in general: if $i<i'<i''$ with $i\sim i'$ and $i\sim i''$, then $\eta_{i'}$ and $\eta_{i''}$ need only agree on $A_i$. So the coherent sub-chains can interleave, and the cross-class entries of the Fourier over-approximation need not be small.

I tried a Gram–Schmidt induction from the bottom. It loses a factor $\rho$ per level and does not close. So Conj 6.2 should be restated with this mixed chain as its test case, not the fully incoherent one.

**Side lesson for Thm 6.1's (L).** Prop 4.3's closure, started from the members of codimension $\ge f/2$, climbs the whole chain in $f/2$ generations. So a fully incoherent chain would be flagged as a long covering ladder (L), yet Prop R.1 shows that it is harmless. **(L) is a sufficient condition for the procedure to fail, not evidence of non-resistance.** A grouping that makes a low trace a singleton whenever its $B$-row is small should precede the closure.

## 5. Props 4.1–4.4 and Theorem 6.1

### Prop 4.1. Verdict: Correct

**(1)**
- Some term $2^{\dim(X_t\cap R)-\dim X_t}$ is $\ge\kappa_0/\lvert C\rvert$.
- The quasi-invariance argument is right. $h\in X_t\cap R\subseteq\vec G_t$ preserves $G_t$, and quotients of quasi-invariant phases are quasi-invariant.
- Hence $R(\bar\omega_l\omega_t\vert_{G_t})\supseteq X_t\cap R$.

*Scope note.* The conclusion bounds the rank on $G_t$ but not $a_t$. A class member meeting $F$ in a point satisfies (1) vacuously. So "(K) means web membership at codimension $O(\log M)$" holds only because Thm 6.1 restricts classes to block codimension $\le b$, which forces $a_t\le f-\dim X_t\le b$. 20 says so ("if the classes are built from near-duplicates"). Fine.

**(2)** Exact: $B_{ll'}=2^{-\mathrm{rk}/2}2^{-a_{l'}/2}$, or $0$.

### Prop 4.2. Verdict: Correct, but (2) is tautological

- (1)–(2) follow from the definitions.
- (3): $\dim(X_t\cap\vec Z_e)-\dim X_t\le(f-a_e)-\dim X_t\le b_C-a_Z$.
- (4) is right under its general-position hypothesis.
- The headline "a large exceptional set never occurs by itself" only says that the threshold rule makes $z$ small by construction. The content is (3)/(4) and Prop 4.3: the price sits in $\theta$.

### Prop 4.3. Verdict: Correct

- The growth bound is right: $\lvert Z_{s+1}\rvert\le\lvert Z_s\rvert(1+P_sM/\zeta_0)$, and $\sum_sP_s\le M$ even gives the sharper $\lvert Z\rvert\le\lvert Z_0\rvert\prod_s(1+P_sM/\zeta_0)$.
- The remaining singletons have $\theta_i^2<\zeta_0/M$ each.
- The class bound $\sum_e2^{\dim Z_e-f}\le M2^{-a_Z}+M^2\hat z/\zeta_0\le2M^2\hat z/\zeta_0$ is right.

### Prop 4.4. Verdict: Correct

- (1): each entry is $\le\gamma\le2^{-\rho/2}$.
- (2): $\alpha_{CC'}\le\lvert C'\rvert2^{(f+r)/2-(f-b)}$, and $B^2\le\alpha\alpha'$.

### Theorem 6.1. Verdict: Correct after fixes (Q1)–(Q3)

**First part.** Correct: $\tfrac89\cdot\tfrac9{16}=\tfrac12$, then Thm 3.3. Drop bad cells as in §3.

**"Moreover" part.** I checked the arithmetic.
- **$\beta$.** A non-$P$ row sums to $\le\tfrac18+\lvert P\rvert/(8M)\le\tfrac14$. A $P$ row has at most $M$ entries, each $<1/(8M)$.
- **$\theta$ from classes.** Not-(L) gives $(1+16M^2)^{t^\ast}<2^{f/2-b}M^{-C}$. Hence $\hat z<M^{1-C}2^{-b}$, and the classes contribute $\le32M^3\hat z\,2^b\le32M^{4-C}\le\tfrac1{16}$ for $C\ge13$. Correct.

Three fixes are needed.
- **(Q1) Quantifiers.** (B) says "no choice of classes …", while (K) and (L) are stated "for that choice". As written, the disjunction is not the negation of what the proof uses. The correct statement:

  > $F$ is good if **there exists** a choice of classes (block codimension $\le b$) such that, for that choice, the $B$ row sums outside $P$ are $\le\tfrac18$, (K) fails, and the closure runs fewer than $t_0$ generations.

  So the trichotomy should read: "for **every** admissible class choice, (K) or (B') or (L) holds for that choice". Here (B') is the row-sum failure. This is a pure restatement, and the proof is unchanged.
- **(Q2) $P$ must be excluded from the closure.** Prop 4.3's closure adds "every trace not in a class". A member of $P$ has trace $F$, so it would be added, and then $Z=F$, as soon as $z_s\ge\zeta_0/M$.
  - Under not-(L), $\hat z<M^{1-C}2^{-b}<\zeta_0/M$, so this never happens. But the text should say that $P$ is excluded from the closure.
  - The $P$ singletons then contribute $\theta_l^2=z\le\hat z$ each, so $\le M\hat z$ in total. This is absorbed by taking $C$ one larger.
  - As written, "the singletons contribute $<\tfrac1{16}$" silently includes them.
- **(Q3) What (B) is.** Thm 6.1 correctly defines (B) as "no good grouping": it is the residual **by definition**. The gloss "(B) = local frustration" (§6.2 and the Hand-back) is **not proved**.
  - (B) also contains local (R3)-type configurations: many singletons with medium traces whose pairwise overlaps are Kraft-full and whose relative ranks are too small for Prop 4.4(1) to apply.
  - It also contains consistent drifting families whose accumulated relative rank exceeds $b$. These need several classes, and the Fourier over-approximation makes the cross-class entries large even without frustration.
  - The claim that (B) forces a frustrated cycle through Lemma 5.5 would need an argument that every non-frustrated local family admits classes with row sums $\le\tfrac18$. That is Obs 5.4's colouring heuristic, not a theorem.

**Why the logic still delivers "no propagation".** The theorem says only that a piece failing certification sits in cells with (K), (B') or (L). It does not say that (B') or (L) cells actually lose resistance. Prop R.1 shows that (L) can occur on resistant cells. So the replacement of 11's "propagated" category is correct as a *classification*. It is not a proof that propagation is harmless outside (B)/(L); it is a proof that it is harmless when a good grouping exists. That is what Thm 6.1 literally says, so the theorem is fine and only the reading must be kept precise.

## 6. The "proved negative" of §6.2

**Verdict: mislabelled. What is proved is Correct but weak; the negative conclusion is a Remark (Sketch).**

**What is actually proved.**
- (a) $z\le M2^{-f/2}$ at threshold $a_Z=f/2$. This holds by construction.
- (b) If (L) holds, at least $t^\ast$ distinct pieces meet the cell, since every generation adds at least one new trace. And $t^\ast\approx f/\log M$ is far below $M$.

So *this particular* piece count cannot exclude (L). That is correct.

**What is not proved.**
- "A single ladder can serve every cell of many supports." No construction is given. It is not clear that one family of $\sim f/\log M$ pieces can give (L) on cells in many different supports at once, while the web still captures a constant fraction of the layer.
- "No layer-coverage lower bound follows." This is based on 11 Prop 5.2, which referee 13 downgraded to Remark/Sketch beyond its first bullet.
- "(B) needs frustrated cycles of length $n^{\Omega(1)}/\log n$." See (Q3): not proved.
- More basically, "cannot be excluded by counting" is a statement about **all** counting arguments. The file shows only that its own counts are too weak.
- (L) is not even a sign of non-resistance: Prop R.1 exhibits (L) on a resistant cell. So "a large exceptional set means a long covering ladder" is right as a statement about Prop 4.3's procedure. It is not right as a statement about the obstruction.

**Suggested relabel.** "Remark: the counts available here (at least $t^\ast$ pieces per ladder, $z\le M2^{-a_Z}$) do not exclude (L) or (B) at $M\le n^{2+\epsilon}$. No explicit ladder adversary is known." The REPORT line "Proved negative: a large exceptional set costs pieces but no layer coverage, so it cannot be excluded by counting" should become **Remark**.

## Hand-back

**Verdicts.**

| item | verdict |
|---|---|
| Lemma 1.1 | **Correct.** Re-derived, including injectivity of $P$ on $Y$ and the $1-4\epsilon$ arithmetic. The reductions to 03 private mass ($Y=0$) and 10 Prop 6.3 ($Z=\emptyset$) are right. §0 should say that the *combined* $\kappa,\theta^2$ are $\le\epsilon$. |
| Lemma 1.2 | **Correct.** The $\lVert T\rVert$ remark is also correct. |
| Lemma 2.1 | **Correct.** The Fourier support is a *full* coset with flat modulus (Parseval). |
| Lemma 2.2 (1)–(3), (5) | **Correct.** |
| Lemma 2.2 (4) | **Correct.** Re-derived directly: Schur on the cross Gram for class–class; the class–singleton formula is the *exact* captured fraction of the singleton by $Y_C$. Cosmetic: define $\gamma_{ll'}$ on $G_l\cap G_{l'}$. |
| Thm 2.3 | **Correct.** "$Z$ measured in $s$'s support, trace of codimension $a$ costs $2^{-a}$" is right and elementary; the real price is $\theta$. Referee 15's transverse-block gap is closed. Point contacts can alternatively be singletons: $B_{C,l}^2\le\lvert C\rvert2^{b-f}$. |
| Thm 3.1 | **Correct.** Say that bad cells are dropped. Contains 03 Lemma 2.1 exactly and **03 Thm 6.4 with the same constant** (full containment, unlike 11's Thm 3.2 row 2). |
| Thms 3.2, 3.3 | **Correct.** Hand-back wording: "certified on less than $\tfrac89$". |
| Lemma 5.0 | **Correct.** |
| §5.2 bound $\le\tfrac18$ | **Correct** ($\kappa=\tfrac14$ exactly on $F_2$). |
| §5.2 "exact / bound $=$ truth" | **WRONG.** Piece 1 alone captures $\tfrac1{16}$, not $\tfrac18$ (the counterexample is the smallest instance $m=3$, $j=1$). For general $m$ the true capture is in $[\tfrac1{16},\tfrac3{32}]$ (Proved here). Cell-local bounds ignore the off-cell norm of $w$. |
| §5.2 non-agreeing variant | **Correct**, $2^{-\Omega(m)}$. |
| §5.3 | **Correct after fix.** Enlarge the ambient space to $y_{2m}$. The far pieces cost a **factor 2** via $\theta^2=\tfrac12$, not $2^{-j}$: the bound on $s$ becomes $\tfrac14+o(1)$. |
| §5.4, $5.5\cdot2^{-\rho/2}$ | **Correct.** The Haar cross-check is correct. |
| §5.5 Kerdock, Ex 1.1 | **Correct.** |
| Props 4.1, 4.3, 4.4 | **Correct.** |
| Prop 4.2 | **Correct.** (2) is tautological; the content is (3)/(4). |
| Thm 6.1 | **Correct after (Q1)–(Q3).** (Q1) Quantify the trichotomy over all admissible class choices. (Q2) Exclude $P$ from the closure and count $P$'s $\theta_l^2=z$. (Q3) (B) is "no good grouping" by definition; "(B) = local frustration" is not proved. |
| §6.2 "Proved negative" | **Mislabelled.** It should be a **Remark**. Only (a) $z\le M2^{-f/2}$ and (b) "(L) needs at least $t^\ast$ pieces" are proved. The layer-coverage and "one ladder serves many cells" claims are unsupported. |

**New results in this report.**
- **Proved, Prop R.1.** The fully incoherent nested chain (pairwise non-constant relative character on the smaller flat) is orthogonal and captures $<3\cdot2^{-\rho/2}$ of a rank-$\rho$ piece. So Conj 6.2's named test case is **not** an obstruction. The open case is mixed chains with interleaved coherent sub-chains.
- **Proved.** (L) can hold on resistant cells (Prop R.1 under Prop 4.3's closure). So (L) diagnoses the procedure, not the obstruction. Run a "singleton if the row is small" grouping before the closure.
- **Proved.** On referee 15's cycle, the true capture lies in $[\tfrac1{16},\tfrac3{32}]$. Cell-local resistance loses at least $\tfrac43$ there, by ignoring $\lVert\mathbf 1_{F^c}w\rVert$. A two-sided localisation that also charges the off-cell norm of the imitating combination is a possible sharpening.

**Net for the round.**
- Route 20's machinery (Lemmas 1.1/1.2, Lemma 2.2, Thm 2.3, Thm 3.1, Lemma 5.0) is sound. It can be used as refereed.
- Thm 3.1 really does contain 03's private-mass theorem and 03's clean-pair theorem.
- The answer to Q 7.3 is "no" **whenever a good grouping exists**. The residual (B')/(L) is defined as the failure of that. Its identification with local frustration (R2) and local ladders (R1) is heuristic.
- REPORT lines to correct:
  - "captured at most $1/8$, which is exact" should read "at most $1/8$; truth in $[1/16,3/32]$";
  - "Proved negative" should read "Remark";
  - the Conj 6.2 test case should be updated per Prop R.1.
