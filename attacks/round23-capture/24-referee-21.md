# Referee report on route 21 (`21-wild-charge.md`)

**Status (2026-09-27): DONE.** No Wrong verdict. Lemma 2.1/Cor 2.2 Correct (re-derived); Thm 3.1, Cor 3.2 (16/15 exactly sharp, KMS Gram verified), Thm 3.3, Prop 3.4, Lemma 3.5, Thm 3.6 Correct (Sketch sentence proved here). Fixes: two inconsistent "crowded" definitions; containment overclaims in Cor 3.3'; Thm 5.1 minor fixes; §5.2 residual misses a plain-Kraft alternative (K$'$), and a closure-form repair is given. See Hand-back.

Referee: agent 24. Scope: 21's Lemmas 1.1, 1.2, Lemma 2.1 / Cors 2.2, 2.3, 2.5, Thm 3.1, Cor 3.2, Thm 3.3 / Cor 3.3', Prop 3.4, Lemma 3.5, Thm 3.6, Thm 5.1, plus the §4 tests. I use freely what is already refereed or verified: 10 Lemmas 1.2, 1.3, Thm 1.4 (coordinator), 10 Lemma 3.2, Thms 3.3, 3.5, Prop 5.2 (referee 15), 03 Lemma 2.1 (referee 09). Notation is 21's.

## (1) Lemma 2.1, Cor 2.2, Cor 2.3, Cor 2.5 (radical lemma)

### Definition of the twisted radical. Verdict: consistent

- For a stabilizer phase $\psi$ on a flat $A$ (form $i^{\ell}(-1)^q$), the second difference $\psi(x+h+h')\psi(x)\overline{\psi(x+h)\psi(x+h')}$ is a sign independent of $x$. So $\beta_\psi$ is a symmetric $\F_2$-bilinear form on $\vec A$, possibly with nonzero diagonal (the $\Z_4$ part). Referee 15 (L1) checked this.
- $\beta$ is additive under products, and $\beta_{\bar\psi}=\beta_\psi$ because the values are signs. So $R_Q(\tau)=\ker(\beta_\omega+\beta_Q)\vert_{\vec A}$ is the kernel of the form of $\bar Q\omega$ on $\vec A$, as 21 states.
- It equals 10 Def 1.1's $R_Q(\tau)$. For $h\in\ker\beta$, $D_h\psi(x)=\psi(x+h)\bar\psi(x)$ is constant in $x$. Conversely, a constant $D_h\psi$ forces $\beta(h,\cdot)=0$.

### Lemma 2.1. Verdict: Correct (every step re-derived)

Let $g=c\psi\mathbf 1_Z$, $Z=a+\vec Z$, $\dim Z=z$, $R_Z=\ker\beta_\psi$, $r=\dim R_Z$.

1. *Support.* $\hat g(\xi)$ depends on $\xi$ only through its restriction to $\vec Z$, i.e. through the class of $\xi$ modulo $\vec Z^\perp$ (classes of size $2^{n-z}$). On $\vec Z$ it is the Gauss sum $S(\lambda)=\sum_{y\in\vec Z}\psi(a+y)\lambda(y)$ with $\lambda=\chi_\xi\vert_{\vec Z}$.
2. *Modulus.* $D_h\psi(y)=D_h\psi(0)(-1)^{\beta(h,y)}$. Hence
$$\lvert S(\lambda)\rvert^2=\sum_h\lambda(h)\sum_yD_h\psi(y)=2^z\sum_{h\in R_Z}\lambda(h)D_h\psi(0).$$
For $h,h'\in R_Z$ we have $D_{h+h'}\psi(0)=D_h\psi(0)D_{h'}\psi(0)(-1)^{\beta(h,h')}$, and $D_h\psi(0)^2=(-1)^{\beta(h,h)}=1$. So $h\mapsto D_h\psi(0)$ is a $\pm1$ character of $R_Z$, and $\lvert S\rvert^2\in\{0,2^{z+r}\}$.
3. *Counting.* The nonzero value occurs for exactly $2^{z-r}$ of the $2^z$ restrictions $\lambda$. So $\mathrm{supp}\,\hat g$ has $2^{z-r}\cdot2^{n-z}=2^{n-r}$ points, it is one coset of $R_Z^\perp$ (10 Lemma 1.2), and $\lvert\hat g\rvert$ is constant on it. By Parseval each point carries the fraction $2^{r-n}$.
4. *Intersection.* $(\xi_t+R_t^\perp)\cap(\eta+R_Z^\perp)$ is empty or a coset of $(R_t+R_Z)^\perp$. The fraction is therefore $\le2^{r-\dim(R_t+R_Z)}=2^{\dim(R_t\cap R_Z)-r_t}$.
5. *Union.* Coordinate projections in one basis satisfy $\hat P_S\preceq\sum_t\hat P_{\xi_t+R_t^\perp}$.

Two sanity checks.
- If $R_Z=0$ (full-rank phase on $Z$), then $\lvert\hat g\rvert$ is constant on **all** of $\F_2^n$, even though $z<n$. So a transverse block costs exactly $2^{-r_t}$. This is the point of Remark 2.4, and it is right.
- If $\psi$ is a character ($R_Z=\vec Z$) and $R_t=\vec Z$, the bound is $1$, as it must be.

### Cor 2.2. Verdict: Correct

- Redefining $\Phi$ on $A\setminus U_C$ is legitimate: every $v\in\mathrm{span}(C)$ vanishes off $U_C$, so neither $\bar\Phi v$ nor the tame hypothesis changes.
- After the redefinition, $\bar\Phi s=\bar\lambda2^{-m/2}\bar Q_s\omega\mathbf 1_A$ on all of $A$. This is a stabilizer function, since products and conjugates of stabilizer phases are stabilizer phases. Lemma 2.1 applies with $R_Z=R(\bar Q_s\omega)$.
- $\lvert\langle s,v\rangle\rvert=\lvert\langle\hat P_S\bar\Phi s,\bar\Phi v\rangle\rvert\le\lVert\hat P_S\bar\Phi s\rVert\lVert v\rVert$.

**How restrictive is the frame hypothesis? (New, Proved.)** For a global $Q$ it is automatic. For a web glued by a non-stabilizer $\Phi$ it can fail even when every web piece is a near-duplicate of $A_s$ with compatible phases. Example: $A_s=\F_2^m$, with three web pieces meeting it in the hyperplanes $\{x_1=0\}$, $\{x_2=0\}$, $\{x_1=x_2\}$, and $\Phi=(-1)^{x_1x_2x_3}$.
- On each hyperplane $\Phi$ is quadratic: $0$, $0$ and $(-1)^{x_1x_3}$ respectively.
- The three hyperplanes cover $\F_2^m$, so $\Phi\vert_{A_s\cap U_C}=\Phi$ is cubic. No stabilizer $Q_s$ exists.

So Remark 2.4's "cut $A_s$ into cells" is genuinely needed outside global frames. 21 says so, and it is consistent.

### Cor 2.3 ("Kraft-full covers are invisible"). Verdict: Correct

The inequality $\dim(R_t\cap R_s)\le\dim R_s\le r_t-g$ is trivial. The claim that the overlap pattern of $A$ with the web never enters is literally true: Lemma 2.1 uses only $R_s$ and the $R_t$. The "Reading" bullets are also right: the per-block term for $R_t=\vec A_l\supseteq R_s$ is $2^{\dim R_s-m_l}$.

**Caveat on scope (wording).** "Invisible" holds for contact with **tame** pieces, i.e. those whose Fourier blocks are large. It does not hold for contact with pieces that a hybrid theorem puts into $H_{\rm lo}$: low, crowded or window pieces. Their contact is priced by the plain Kraft sum $\theta_b$, with no Gauss gain. See (4) and (6) below; this matters for Thm 5.1.

### Cor 2.5 (frame-free fallback). Verdict: Correct

One block: $\lVert\hat P_{\xi+R^\perp}g\rVert^2=2^{-r}\sum_{C'}\lvert\sum_{C'}\chi_\xi g\rvert^2$. Each inner sum is $\le\lvert C'\cap A\cap U_C\rvert2^{-m/2}$, and $\lvert C'\cap A\rvert\le2^{\dim(R\cap\vec A)}$. Summing gives the claim.

### Relation to referee 15's gap (wording)

REPORT says Lemma 2.1 / Cor 2.2 "**fixes** referee 15's gap". More precisely, it **sidesteps** it.
- 15's gap concerned 10 Prop 6.3 / Q 7.3: a *localised* statement, whether $\mathbf 1_FY$ can approximate $\mathbf 1_Fs$ on a subflat $F$.
- Cor 2.2 bounds the *global* cosine between $s$ and $Y$. A small global cosine does not imply the localised "no". The localised statement is still unproved.
- What 21 shows is that the capture bookkeeping (Thms 3.1, 3.3) needs only the global cosine. So Q 7.3 is no longer needed on this route.

21's own Remark 2.4 says "avoids", which is accurate. The REPORT line should say "avoids (makes unnecessary)".

## (2) Lemma 1.1, Lemma 1.2, the Gram–Schmidt identity

### Lemma 1.1 (class additivity). Verdict: Correct

- $\lVert v\rVert^2\ge\sum\lVert v_i\rVert^2-\sum_{i\ne i'}B_{ii'}\lVert v_i\rVert\lVert v_{i'}\rVert\ge(1-\lVert B\rVert)\sum\lVert v_i\rVert^2$. This uses that $B$ is entrywise nonnegative and symmetric, so $x^TBx\le\lVert B\rVert\lvert x\rvert^2$ for $x_i=\lVert v_i\rVert$.
- $\lvert\langle v_i,u'\rangle\rvert\le\sqrt{\kappa_i}\lVert v_i\rVert$ by the definition of $\mathrm{cap}(V_i;u')$. Cauchy–Schwarz finishes.

This is exactly referee 15's check of 10 Thm 5.3.

### Lemma 1.2. Verdict: Correct

$\lvert\langle f,u'\rangle\rvert\le2^{-z/2}N^{-1/2}\lvert Z\cap\Lambda\rvert$. Then use the definition of $\rho_k$ and rigidity. The "Consequence" is right: $D(z)^22^{-z}\le\rho_k/M^2$ once $z\ge2k\log_2z+2\log_2M+O_k(1)$, because $d\mapsto D(d)^22^{-d}$ is eventually decreasing.

### Gram–Schmidt identity. Verdict: Correct

$P_{V+\mathbb Cs}=P_V+\lvert r\rangle\langle r\rvert/\lVert r\rVert^2$ with $r=s-P_Vs$, and $\langle r,u'\rangle=\langle s,u'\rangle-\langle P_Vs,u'\rangle$.

**Reading "the charge is free".** It is correct, and it is the right reframing: every bound in the round has the form $\sum(\text{charges})/(\text{conditioning})$, and the charges of high pieces are $\ll F$. There is one caveat, which 21 states itself in "Caution on the private factor". Inside a hybrid with private pieces, the bad-block charges are multiplied by $(1+\sqrt{M_L/\eta})^2\approx M$. So "free" means $F_j\le F/M^2$, and this needs the wild pieces to have dimension $\ge T+2\log_2M$. In the §0 item 4 phrase "plus the low/private terms", that multiplier is hidden. It is harmless in the residual regime only because the wild pieces are high there.

## (3) Thm 3.1, Cor 3.2 and the tests on them

### Thm 3.1 (bad-block Gershgorin). Verdict: Correct

Take any decomposition $\bar\Phi v=y+w$ (it need not be unique). Then:
- $\lVert w\rVert^2\ge(1-\gamma)A^2$.
- $\lvert\langle y,b_Z\rangle\rvert=\lvert\langle y,\hat P_Sb_Z\rangle\rvert\le\theta_Z\lVert y\rVert$, by Lemma 2.1 applied to the unit stabilizer function $b_Z$. Hence $\lvert\langle y,w\rangle\rvert\le\beta\lVert y\rVert A$.
- $2\beta\lVert y\rVert A\le\beta(\lVert y\rVert^2+A^2)$. This gives $\lVert v\rVert^2\ge(1-\beta)\lVert y\rVert^2+(1-\beta-\gamma)A^2\ge(1-\beta-\gamma)(\lVert y\rVert^2+A^2)$.
- For the target, $\langle v,u'\rangle=\langle y,\hat P_S\bar\Phi u'\rangle+\sum a_Z\langle\Phi b_Z,u'\rangle$. Then 10 Thm 1.4 (with $\sigma'=\bar\Phi\sigma$, $\lvert\sigma'\rvert\le1$) and Cauchy–Schwarz finish.

**Fix (cosmetic).** In "Tools for $\gamma$", $\lvert\langle b_Z,b_{Z'}\rangle\rvert=2^{\dim(Z\cap Z')-(z+z')/2-\mathrm{rk}/2}$ should read $\le$. The Gauss sum vanishes off its support coset, e.g. $\psi_Z=1$, $\psi_{Z'}=\chi$ with $\chi$ nontrivial on $Z\cap Z'$. Only the upper bound is used.

**The Schur step.** With weights $p_Z=2^{z/2}$, $\sum_{Z'}\lvert G_{ZZ'}\rvert p_{Z'}\le p_Z\sum_{Z'}2^{-\mathrm{codim}_Z(Z\cap Z')-\mathrm{rk}/2}$. The Schur test for a symmetric nonnegative kernel gives $\lVert\,\lvert G-I\rvert\,\rVert\le\max_Z(\cdot)$. Operator norm is dominated by the entrywise absolute value. Correct.

### Sharpness on the 16/15 pair. Verdict: Correct, exactly sharp (re-computed)

- The pieces are $\tau_1=2^{-9/2}\mathbf 1_P$ and $\tau_2=2^{-9/2}i^{\lvert x\rvert-3}\mathbf 1_P$, where $P$ is the odd-weight coset of a 10-set.
- $\sum_{x\in P}i^{\lvert x\rvert}=\tfrac12\big((1+i)^{10}-(1-i)^{10}\big)=\tfrac12(32i+32i)=32i$. So $\langle\tau_1,\tau_2\rangle=2^{-9}\cdot i^{-3}\cdot32i=-\tfrac1{16}$.
- The relative phase $i^{\lvert x\rvert}$ has form $\beta(h,h')=h\cdot h'$. On the even-weight directions its radical is $\langle\mathbf 1_{10}\rangle$, so the rank is $8$. Hence $2^{-\mathrm{rk}/2}=\tfrac1{16}$, which equals $\lvert\langle\tau_1,\tau_2\rangle\rvert$. The Gauss bound is attained.
- Both pieces equal $2^{-9/2}$ on the 120 triples. So $F_1=F_2=120^2/(2^9N)=\rho_3/N=F$, using $\rho_3=225/8$ (route 14).
- The true capture is $b^\ast G^{-1}b$ with $b=\sqrt F(1,1)$, an eigenvector of $G$ with eigenvalue $1-\tfrac1{16}$. So $\mathrm{cap}=2F\cdot\tfrac{16}{15}$.
- Thm 3.1 with $\beta=0$, $\mathrm{cost}=0$ and $\gamma=\tfrac1{16}$ gives the same number. **Exact equality.**

The same two-line check shows Thm 3.1 is also exactly sharp on the $M=2$ instance of 32/31. Two 5-dimensional even-weight subcubes of disjoint 6-sets meet only at $0$, so the inner product is $2^{-5}$ and the sign is chosen adversarially.

### Cor 3.2 (Gauss–Kraft singleton theorem). Verdict: Correct

- It is Thm 3.1 with $\Phi=1$, $S=\emptyset$ ($\beta=0$, $\mathrm{cost}=0$) and one bad block per piece, $b_j=\tau_j$. The stated $\lambda_{\min}(G_{\mathcal H})\ge1-\gamma$ is the Schur step.
- The "crowded" reduction is right. A pair with $\rho_{jl}\ge2\log_2(4M)$ contributes $\le2^{-\rho/2}\le1/(4M)$. So $\gamma_j>\tfrac12$ forces $\sum_{\rho<2\log_2(4M)}2^{-c_{jl}-\rho_{jl}/2}>\tfrac14$, hence $\kappa^{\rm c}_j>\tfrac14$.

**Definitional inconsistency (fix needed).** "Crowded" is defined two ways:
- §3.1: compatible plain Kraft mass $\kappa^{\rm c}_j>\tfrac14$. "Uncrowded" then only gives $\gamma\le\tfrac12$.
- §5.1: Gauss-weighted row sum among the wild pieces $>\tfrac14$. "Uncrowded" gives $\gamma\le\tfrac14$.

Cor 3.3' and Thm 5.1 need $\gamma\le\tfrac14$. With the §3.1 notion, $1-\beta-\gamma\ge\tfrac14$ and $\kappa^2\le2\cdot\tfrac18/\tfrac14=1$, so Cor 3.3' fails as written.
- *Fix:* either use the §5.1 definition throughout (recommended), or add $1$ to both gaps in Cor 3.3' (wild $\ge T+2\log_2M+4$, tame $r_t\ge\max(r_\ast+2\log_2M+6,T+2\log_2M+4)$). The latter gives $\theta^2,\theta_b^2\le\tfrac1{16}$, $\beta\le\tfrac18$, $1-\beta-\gamma\ge\tfrac38$ and $\kappa^2\le2\cdot\tfrac1{16}/\tfrac38=\tfrac13$.
- The Hand-back's "any number of uncrowded $Q$-wild pieces" should name the §5.1 notion.

### Referee 15's sliding-window cycle (21 §4.1). Verdict: Correct (re-derived)

Setting: $V_i=\mathrm{span}(e_{i+1},\dots,e_{i+m})$ for $0\le i\le j=\lfloor m/3\rfloor$, $\omega_i=(-1)^{G+H_i}$, $H_i=\sum_{s\le i}y_{j+2s-1}y_{j+2s}$.
- For $i<i'$ and $d=i'-i$: $V_i\cap V_{i'}=\mathrm{span}(e_{i'+1},\dots,e_{i+m})$, of dimension $m-d$. $G$ cancels. The relative phase is $\prod_{s=i+1}^{i'}(-1)^{y_{j+2s-1}y_{j+2s}}$.
- Its coordinates lie in $[j+2i+1,\,j+2i']\subseteq[i'+1,\,m]\subseteq[i'+1,\,i+m]$, using $i'\le j$ and $3j\le m$. The $d$ pairs are disjoint.
- $\sum_{\F_2^2}(-1)^{ab}=2$. So $\sum_{V_i\cap V_{i'}}=2^{m-3d}\cdot2^d=2^{m-2d}$ and $\langle\tau_i,\tau_{i'}\rangle=2^{-m}2^{m-2d}=4^{-d}>0$.
- $G=(4^{-\lvert i-i'\rvert})$ is the Kac–Murdock–Szegő matrix with parameter $q=\tfrac14$. Its eigenvalues are $(1-q^2)/(1-2q\cos\vartheta+q^2)$, so they lie in $[(1-q)/(1+q),(1+q)/(1-q)]=[\tfrac35,\tfrac53]$. Hence $\mathrm{cap}=b^\ast G^{-1}b\le\tfrac53\sum_iF_i$.
- In Cor 3.2: $c_{ii'}=d$ and $\rho_{ii'}=2d$, so each term is $4^{-d}$ and $\gamma\le2\sum_{d\ge1}4^{-d}=\tfrac23$, giving $\lambda_{\min}\ge\tfrac13$. Consistent with the exact $\tfrac35$.
- $Q=(-1)^G$ leaves the form $H_i\vert_{V_i}$, of rank $2i\le2j\le2m/3$. So $\dim R_Q(\tau_i)\ge m/3$: every piece is $Q$-tame. Correct.

### 17 Example 4.3 (21 §4.2). Verdict: Correct

- The copies are $\mathcal C+t_s$ with $t_s\in\mathrm{span}(e_{m+j+1},\dots,e_n)$ pairwise distinct. For $s\ne s'$, $(V_i+t_s)\cap(V_{i'}+t_{s'})\ne\emptyset$ would need $t_s+t_{s'}\in V_i+V_{i'}\subseteq E=\mathrm{span}(e_1,\dots,e_{m+j})$. That is impossible: $t_s+t_{s'}$ is nonzero and supported on coordinates outside $\{1,\dots,m+j\}$.
- So the supports of different copies are disjoint and the Gram matrix is block-diagonal with KMS blocks, giving $\mathrm{cap}\le\tfrac53\sum F_i$.
- The second route also works. The copy phases are functions of $y=(y_1,\dots,y_{m+j})$ (17 translates the pieces, not the phases' variables). So $Q=(-1)^{G(y)}$ leaves $(-1)^{H_i(y)}$ on every copy.

## (4) Thm 3.3 and Cor 3.3'

### Thm 3.3. Verdict: Correct

Each step, re-derived:
- *Gram step.* $\bar Qv_{\rm hi}=t+w$, with $t=\bar Qv_{\rm t}\in\hat F_S$ (10 Lemma 1.2 in frame $Q$) and $w=\sum_jc_jb_j$, $b_j=\bar Q\tau_j$ unit stabilizer functions with radical $R_Q(\tau_j)$. Thm 3.1's first three bullets give $\lVert t+w\rVert^2\ge(1-\beta-\gamma)(\lVert t\rVert^2+A^2)$.
- *$U$-mass step.*
  - $\lVert\mathbf 1_Ut\rVert\le\theta\lVert t\rVert$ is 10 Lemma 3.2 with $\Phi=Q$.
  - $\lVert\mathbf 1_Ub_j\rVert^2=\lvert U\cap A_j\rvert/\lvert A_j\rvert\le\sum_{A\in\mathcal A_{\rm lo}}2^{\dim(A\cap A_j)-m_j}$. So by Cauchy–Schwarz, $\lVert\mathbf 1_Uw\rVert\le A\big(\sum_j\lVert\mathbf 1_Ub_j\rVert^2\big)^{1/2}\le A\theta_b$.
  - Then $\lVert\mathbf 1_U(t+w)\rVert\le\max(\theta,\theta_b)(\lVert t\rVert+A)\le\sqrt2\max(\theta,\theta_b)(\lVert t\rVert^2+A^2)^{1/2}\le\kappa\lVert t+w\rVert$ with $\kappa^2=2\max(\theta,\theta_b)^2/(1-\beta-\gamma)$. Correct.
  - (One can take $\kappa^2=(\theta^2+\theta_b^2)/(1-\beta-\gamma)$ instead, by Cauchy–Schwarz on $(\theta,\theta_b)\cdot(\lVert t\rVert,A)$. This is slightly better.)
- *Off $U$.* $v_{\rm lo}$ vanishes off $U$, so $\mathbf 1_{U^c}\bar Qv_{\rm hi}=\mathbf 1_{U^c}\bar Qy$. With the previous step, $(1-\kappa^2)\lVert t+w\rVert^2\le\lVert y\rVert^2$.
- *Target.* The three-way split is exact (referee 15 §(3)). The last term is $\le(\lVert t\rVert^2+A^2)^{1/2}(\mathrm{cost}+\sum F_j)^{1/2}$ against the sub-target $\Pi_{U^c}u$, which Lemma 1.2 and 10 Thm 1.4 allow. Then $(\lVert t\rVert^2+A^2)^{1/2}\le\lVert y\rVert/\sqrt{(1-\beta-\gamma)(1-\kappa^2)}$ and $\lVert y\rVert\le(1+\sqrt{M_L/\eta})\lVert v\rVert$.

The formula follows. The "Caution on the private factor" is correct and important. Note also the (unstated but harmless) extension used in Thm 5.1: $U$ may be any union of flats containing the $H_{\rm lo}$ supports, e.g. with extra flats $\mathcal Z$, provided $\theta,\theta_b$ are computed over all of them. The proof is verbatim, as in 10 Thm 3.5.

### Cor 3.3'. Verdict: Correct (with the §5.1 notion of "uncrowded"; see (3))

Arithmetic, re-derived:
- $\beta^2\le\lvert H_{\rm w}\rvert\lvert H_{\rm t}\rvert2^{r_\ast-r_t}\le M^2\cdot2^{-2\log_2M-4}=\tfrac1{16}$.
- $\theta^2\le M^22^{T-r_t}\le\tfrac18$ and $\theta_b^2\le M^22^{T-m_j}\le\tfrac18$, using $\dim(R_t\cap\vec A)\le T$ and $\dim(A\cap A_j)\le T$.
- $1-\beta-\gamma\ge\tfrac12$ and $\kappa^2\le\tfrac12$.
- $F_j\le D(m_j)^22^{-m_j}/N\le\rho_k/(M^2N)$, since $m_j>T$ and $D(d)^22^{-d}$ is decreasing in this range. So $\sum_{\rm w}F_j\le F/M$.
- Third term squared: $\le(1+\sqrt{2M})^2\cdot4\cdot\tfrac98F/M\le27F$.
- So $\mathrm{cap}\le3(MD(T)/N+2MF+27F)$, which gives the stated $\chi_\delta$ bound.

### Class-containment claims. Verdict: overstated (wording fix)

Hand-back item 5 says Cor 3.3' "strictly contains the $Q$-glued parts of 10 Cor 3.4 and 17 Thm 3.2". The Best-exponent paragraph says the class is "strictly larger than 10 Cor 3.4 + 10 Thm 5.3 + 17 Thms 3.2/3.3". Both are wrong as containment statements. The classes are **incomparable**:
- **17 Thm 3.2** allows $W\le\eta n/(k+1)$ *arbitrary* terms of any dimension $>T$: crowded, in the radical window, of any radical, overlapping each other Kraft-fully with equal phases. Cor 3.3' excludes such a set as soon as its members crowd each other. Example: $W=\log n$ copies of one wild piece at codimension 1 of each other with equal phase. They are crowded ($\gamma\ge\tfrac12(W-1)$), so they are not in Cor 3.3', but they are in 17 Thm 3.2.
- **10 Thm 5.3** handles several classes glued by arbitrary unimodular $\Phi_i$. A web glued by a non-stabilizer $\Phi$ (my cubic example in (1)) need not be tame for any global $Q$. 21 itself says so ("The price: ...").
- **10 Cor 3.4** allows arbitrary-$\Phi$ glued webs. Only its $Q$-glued part is contained, as item 5 correctly restricts.

**Correct statement:** Cor 3.3' contains 10 Cor 3.4's $Q$-glued part (up to constants in the gaps) and contains families outside every earlier proved class, e.g. $\omega(n)$ uncrowded, embedded, frustrated wild pieces. It does not contain 17 Thm 3.2 or 10 Thm 5.3.

### Embedded Kerdock clusters (21 §4.3). Verdict: Correct after a fix

21 says that for a Kerdock cluster inside a $Q$-glued web, "the cluster pieces are $Q$-wild (at most one is $Q$-close)". Subadditivity of rank gives only this: if $\mathrm{rk}(\bar\omega_j\omega_l)\ge\sigma-c$, then $\mathrm{rk}_Q(j)+\mathrm{rk}_Q(l)\ge\sigma-c$. So all but one member have $Q$-rank $\ge(\sigma-c)/2$, i.e. $Q$-radical $\le\sigma/2+O(1)$. That is **not** $<r_\ast=O(\log n)$.
- A member may be $Q$-tame (fine: it goes to $H_{\rm t}$), $Q$-wild (fine), or have its $Q$-radical in the window $[r_\ast,r_\ast+2\log_2M+4)$. The window case is not covered.
- **Fix:** "an embedded Kerdock cluster lies in Cor 3.3' provided no member's $Q$-radical falls in the window". This holds e.g. when the web's frame $Q$ agrees on $A$ with one member's phase, since then the others have $Q$-radical $\le c=O(1)$. For a general web frame $Q$ it has to be checked. The "window" possibility is exactly (W).

## (5) Prop 3.4, Lemma 3.5, Thm 3.6

### Prop 3.4 (one covering flat instead of a partition). Verdict: Correct; the use of 10 Prop 5.2 is legitimate

- 10 Prop 5.2 uses the partition only to produce a function $\psi$ with $\langle v_1,v_2\rangle=\sum_x\bar g_1\psi g_2$, where $\psi$ is supported on a union of flats, is a stabilizer phase times a constant on each, and has pieces of known radical.
- Here $\langle v_1,v_2\rangle=\sum_x\overline{Q_1g_1}\,Q_2g_2=\sum_x\bar g_1(\bar Q_1Q_2)g_2$. Since $g_2=\bar Q_2v_2$ vanishes off $U_2\subseteq Z$, we may multiply by $\mathbf 1_Z$. So $\psi=\bar Q_1Q_2\mathbf 1_Z$ works exactly. It is a stabilizer function on $Z$ because both frames are global stabilizer phases.
- $g_1$ is *not* supported in $Z$. That is irrelevant: the Schur argument uses only the Fourier supports of $g_1,g_2$ and the kernel $K(\xi,\zeta)=\sum_x\psi(x)\chi_{\xi+\zeta}(x)$.
- The kernel is supported on $\xi+\zeta\in$ one coset of $R_Z^\perp$, with $\lvert K\rvert\le2^{(z+r_Z)/2}$ (verified in (1), step 2). Row and column sums give $\alpha_{12}=\sum_{t\in C_2}2^{(z+r_Z)/2-\dim(R^{(2)}_t+R_Z)}$ and symmetrically $\alpha_{21}$.
- With $\dim(R_t+R_Z)\ge\dim R_t$: $\epsilon_{12}^2\le B_1B_2\,2^{z+r_Z-r^{(1)}_{\min}-r^{(2)}_{\min}}$. Correct.

The single-flat version is in fact *cleaner* than 10's. It avoids referee 15's "count the cells" caveat, because there is one cell. The price is the hull dimension $z$, as 21 says. By symmetry one may instead take $Z\supseteq U_1$.

*Test on the sliding cycle.* Take $C_1=\{\tau_0\}$ with $Q_1=(-1)^{G}$ (block $V_0$, $r=m$), and $C_2=\{\tau_j\}$ with $Q_2=(-1)^{G+H_j}$ (block $V_j$, $r=m$). Put $Z=V_j$ ($z=m$). $\bar Q_1Q_2=(-1)^{H_j}$ on $V_j$ has rank $2j$, so $r_Z=m-2j$. Prop 3.4 gives $\epsilon^2\le2^{m+(m-2j)-2m}=4^{-j}$. The exact value is $\lvert\langle\tau_0,\tau_j\rangle\rvert^2=(4^{-j})^2=4^{-2j}$. So the bound is valid but loses a square root here. That is expected: Prop 5.2's Schur test is not sharp for single vectors.

### Lemma 3.5 (merge or separate). Verdict: Correct

- $h\in R^{(2)}_l\cap R_Z$, $h'\in\vec A_l\subseteq\vec Z$. $(\beta_{\omega_l}+\beta_{Q_1})(h,h')=(\beta_{\omega_l}+\beta_{Q_2})(h,h')+(\beta_{Q_2}+\beta_{Q_1})(h,h')$ over $\F_2$. The first term is $0$ since $h$ is in the radical on $\vec A_l$. The second is $0$ since $h\in R_Z=\ker(\beta_{Q_1}+\beta_{Q_2})\vert_{\vec Z}$ and $h'\in\vec Z$.
- Both subspaces lie in $\vec Z$, so $\dim(R^{(2)}_l\cap R_Z)\ge\dim R^{(2)}_l+r_Z-z$.
- The dichotomy arithmetic is correct. So is §5.2's contrapositive "$Q$-wild members force $r_Z<r_\ast+e$".

### Thm 3.6. Verdict: main statement Correct; the Sketch sentence is Correct, with an explicit constant supplied here

*Main statement.* Lemma 1.1 with nodes = frame clusters and bad singletons. The entries are:
- $\kappa_i=\mathrm{cost}_{Q_i}(C_i)$ (10 Thm 1.4) and $\kappa_Z=F_Z$;
- $B_{i,Z}=\theta^{(i)}_Z$, which is Cor 2.2 in frame $Q_i$ (automatic hypothesis);
- $B_{ii'}$ from Prop 3.4. When no small hull is available, take $Z=\F_2^n$ or the trivial bound $1$; the entry is still a valid upper bound.

Correct.

*The Sketch sentence (combination with low and private pieces). Proved here.* Write $v=v_L+v_{\rm lo}+v_{\rm hi}$ with $v_{\rm hi}=\sum_iv_i+\sum_Za_Zs_Z$, $v_i\in\mathrm{span}(C_i)$, and put $X^2=\sum_i\lVert v_i\rVert^2+A^2$.
1. Lemma 1.1's first display gives $\lVert v_{\rm hi}\rVert^2\ge(1-\lVert B\rVert)X^2$.
2. Apply 10 Lemma 3.2 in frame $Q_i$ to each $v_i$: $\lVert\mathbf 1_Uv_i\rVert\le\theta_i\lVert v_i\rVert$, with $\theta_i=\theta(\mathcal A_{\rm lo},\text{blocks of }C_i)$. Also $\lVert\mathbf 1_U\sum a_Zs_Z\rVert\le\theta_bA$, exactly as in Thm 3.3.
3. By Cauchy–Schwarz, $\lVert\mathbf 1_Uv_{\rm hi}\rVert\le(\sum_i\theta_i^2+\theta_b^2)^{1/2}X\le\kappa\lVert v_{\rm hi}\rVert$, with
$$\kappa^2=\frac{\sum_i\theta_i^2+\theta_b^2}{1-\lVert B\rVert}.$$
4. From here the proof of Thm 3.3 is verbatim: $(1-\kappa^2)\lVert v_{\rm hi}\rVert^2\le\lVert y\rVert^2$, and $\lvert\langle v_{\rm hi},\Pi_{U^c}u\rangle\rvert\le\sum_i\lVert v_i\rVert\sqrt{\mathrm{cost}_i}+\sum\lvert a_Z\rvert\sqrt{F_Z}\le X(\sum_i\mathrm{cost}_i+\sum F_Z)^{1/2}$.

Result:
$$\sqrt{\mathrm{cap}}\le\sqrt{\frac{\lvert\Lambda\cap U\rvert}N}+\sqrt{\frac{M_LF}\eta}+\Big(1+\sqrt{\frac{M_L}\eta}\Big)\sqrt{\frac{\sum_i\mathrm{cost}_{Q_i}(C_i)+\sum_ZF_Z}{(1-\lVert B\rVert)(1-\kappa^2)}} .$$
Note the **sum** $\sum_i\theta_i^2$ over frames, not a max. It is simply the directional Kraft sum of $\mathcal A_{\rm lo}$ against all tame blocks of all frames. So the single-frame gap $2\log_2M$ (at most $M$ blocks in total) still suffices, and no extra loss arises from several frames.

## (6) Thm 5.1 (anatomy) and the §5.2 residual

### Thm 5.1. Verdict: Correct after two small fixes; the §5.2 residual list omits one alternative

*Proof check.*
- Every piece is classified: non-heavy pieces go to $L$ ($\pi\ge\tfrac12=\eta$), heavy pieces of dimension $\le T'$ to $H_{\rm lo}$, and heavy pieces of dimension $>T'$ to $H_{\rm t}$, $H_{\rm win}$ or $W_Q=K_Q\sqcup(W_Q\setminus K_Q)$.
- $\gamma\le\tfrac14$: in the Schur bound, the row of $j\in W_Q\setminus K_Q$ restricted to $W_Q\setminus K_Q$ is at most its row over $W_Q$, which is $\le\tfrac14$. Correct.
- $\beta^2\le\tfrac1{16}$ and $\mathrm{cost}\le F/(8M)$ (item (c) really is vacuous, since $r_\ast\ge k\log_2n+2\log_2M+k\log_2r_\ast+C_k$ suffices). Correct.
- The wild charges satisfy $\sum F_j\le F/M$, since the wild dimension exceeds $T'>T$.

*Fix (T1).* $U$ contains $\bigcup\mathcal Z$, which Thm 3.3 as stated does not allow. The Thm 3.5-style extension noted in (4) covers it, with $\theta,\theta_b$ computed over $\mathcal A_{\rm lo}\cup\mathcal Z$. That is what (b) does. State it.

*Fix (T2).* "$M\,D(T')\le(1+O(\log M/T))^kM\,D(T)$". Since $T\ge2\log_2M+C_k$, only $T'\le2T$ is guaranteed. So the factor is $O_k(1)$, not $1+o(1)$. That is still fine, because $C$ is enlarged by a $k$-dependent constant. Wording only.

*Fix (T3).* The closing claim $\lvert K_Q\cup H_{\rm win}\rvert\ge(1-\delta^2)N/(CD(d_{\max}))$ holds when alternative (a) holds with $\mathcal Z=\emptyset$. Say so.

### The omitted alternative: plain-Kraft contact with $H_{\rm lo}$ (important for the residual)

Alternative (b)'s **second clause** is the plain Kraft sum $\theta_b^2=\sum_{j\in W_Q\setminus K_Q}\sum_{A}2^{\dim(A\cap A_j)-m_j}$ over $A\in\{$low heavy, $K_Q$, $H_{\rm win}\}\cup\mathcal Z$. It has **no Gauss gain**, because pieces moved into $H_{\rm lo}$ are treated as arbitrary support functions.

It is triggered by configurations 21 describes as "paid in full". *Example:* an uncrowded wild $j$ whose codimension-1 near-duplicate $l$ is crowded (so $l\in K_Q$), with relative rank $\rho_{jl}\approx2\log_2(4M)$.
- $l$ contributes only about $2^{-1}/(4M)$ to $j$'s Gauss row, so $j$ stays uncrowded.
- But $l$ contributes $\tfrac12$ to $\theta_b^2$, so (b) fires.

Similarly, heavy low pieces of dimension just below $T'$ meet wild pieces of dimension just above $T'$ with no dimension gap.

§5.2 lists only (W) (tame blocks nested in low or window directions) and (K). The residual must also include:
- **(K$'$)** uncrowded wild pieces in near-duplicate contact (codimension $\lesssim\log_2M$) with crowded, window or near-$T'$ low pieces, at **any** relative rank.

The Hand-back sentence "Uncrowded wild pieces are paid for in full ... any embedding in the web" is right only for contact with the **tame** web.

**Suggested repair (Proved here): closure form of Thm 5.1.** Start with $\mathcal H_0=\{$heavy of dim $\le T'\}\cup K_Q\cup H_{\rm win}$ and the flats $\mathcal Z$. Repeat: move into $\mathcal H$ any piece of $H_{\rm t}\cup(W_Q\setminus K_Q)$ whose own row sum against the current $\mathcal H\cup\mathcal Z$ exceeds $1/(8M)$.
- The row sum is $\sum_A\kappa(A,R_t)$ for tame $t$, and $\sum_A2^{\dim(A\cap A_j)-m_j}$ for wild $j$.
- The process is monotone and stops. At the end $\theta^2\le M\cdot\tfrac1{8M}=\tfrac18$ and $\theta_b^2\le\tfrac18$.
- Removing pieces from $H_{\rm t}$ or $W_Q\setminus K_Q$ only lowers $\beta$, $\gamma$ and the cost.

So Thm 5.1's proof gives: **if $\mathrm{cap}\ge1-\delta^2$, then the final $\mathcal H\cup\mathcal Z$ covers $\ge(1-\delta^2)N/C$ layer points.** This is a one-alternative anatomy. The residual is then exactly "the closure of (crowded $\cup$ window $\cup$ near-$T'$ low) under codimension-$O(\log M)$ contact covers $\Omega(N)$". It is honest about (K$'$), and it is the right object for Conj 5.4.

### Prop 5.2 (reduction). Verdict: labelled correctly, but nearly tautological

The third item, "failure of the $\lVert B\rVert\le\tfrac12$ bookkeeping", is the negation of Thm 3.6's hypothesis. So "Proved for the first two items" amounts to "Thm 3.6, Prop 3.4 and Lemma 3.5 apply otherwise". That is true, but the content lies in the definitions. It must also absorb (K$'$) and the separation margin $r_{\min}(Q)\ge r_\ast+2e+O(\log M)$, which §5.2 notes as a window condition.

## (7) The remaining §4 tests

- **4.4 nested chain.** Correct. $c_{jl}=0$ for $A_j\subset A_l$ and $\rho=0$, so $\gamma_j\ge t-j$. The true Gram with unit steps is KMS with $q=2^{-1/2}$ ($\lambda_{\min}\ge(1-q)/(1+q)\approx0.17$). Treating the chain as tame in $Q=1$ is the right handling, and the window is unchanged.
- **4.5 32/31.** Conclusion correct; one typo. The pieces are the 5-dimensional even-weight subcubes of disjoint 6-sets, meeting only at $0$. So $c=5$ and $\gamma=(M-1)2^{-5}$, not "$\approx M2^{-6}$". The text's "fails for $M>32$" matches $2^{-5}$. At $M=2$, Thm 3.1 is exactly sharp (see (3)).
- **4.7 whole-cube sieve pair.** Correct. On the parity coset the form of $i^{\lvert x\rvert}$ is $h\cdot h'$. The radical is $\langle\mathbf 1_n\rangle$ ($n$ even) or $0$ ($n$ odd), so $\mathrm{rk}\ge n-2$.
- **4.8 Kraft-full embedded wild piece.** Correct.
  - $\lvert\langle s,\tau_l\rangle\rvert=2^{-m}\lvert\sum_{H_l}\omega\rvert\le2^{-m}2^{((m-1)+1)/2}=2^{-m/2}$. Restricting a full-rank form to a hyperplane leaves a radical of dimension $\le1$.
  - So the squared cosine per piece is $\le2^{-m}$, which matches Cor 2.2's per-block term. Cor 2.5 gives $\approx P/2$.
  - Good calibration.
- **4.9 crowded drifting family (Sketch).** The qualitative picture is right, but the displayed arithmetic is inconsistent. Correct it before relying on it for Conj 5.3.
  - The text says members have $Q_a$-rank $\le m/2$. With the frame at the segment midpoint and segment length $m/(2\rho)$ clusters, the rank is $\le\rho\cdot m/(4\rho)=m/4$, so $r_{\min}\approx3m/4$. With rank $m/2$ ($r_{\min}=m/2$), Prop 3.4 is vacuous even for segments two apart: the exponent $z+r_Z-2r_{\min}\ge e'+r_Z\ge0$.
  - With $r_{\min}=3m/4$, segments two apart have $z\approx m+m/(2\rho)$ and $r_Z\gtrsim z-m=m/(2\rho)$. The exponent is $\approx m/\rho-m/2+O(c)$. That is small only for $\rho\ge3$ (with margin $2\log_2M$), **not** for $\rho=2$, where it is $O(c)\ge0$. So "small when $\rho\ge2$ and $r_Z\le m/4$" is off at the boundary.
  - Adjacent segments: exponent $\approx2e'\ge0$, so Prop 3.4 fails, as 21 says.
- **Kerdock (4.3).** Boundary claim correct and consistent with referee 15: $\gamma\le(p-1)2^{-\sigma/2+O(1)}$, applicable iff $p\lesssim2^{\sigma/2}$. The quadratic amplification $p^22^{-\sigma}$ of round 21 lives at $p\gtrsim2^{\sigma/2}$, so there is no conflict with the linear bound $p2^{-\sigma}/(1-\gamma)$ below it. Embedded clusters: see the fix in (4).
- **16/15.** Exactly sharp (see (3)).

No inequality of 21 is contradicted by any test family.

## Hand-back

**Verdicts.**

| item | verdict |
|---|---|
| Lemma 2.1 (radical lemma) | **Correct.** Re-derived: constant Gauss modulus $2^{(z+r)/2}$ on a coset of $R_Z^\perp$ in all of $\F_2^n$ (with the $\Z_4$ diagonal), coset intersection $(R_t+R_Z)^\perp$, union bound. A transverse block costs exactly $2^{-r_t}$. |
| Cor 2.2 | **Correct.** The redefinition of $\Phi$ off $U_C$ is legitimate, and the twisted radical is $\ker(\beta_\omega+\beta_{Q_s})\vert_{\vec A}$ = 10 Def 1.1. The frame hypothesis is genuinely restrictive for non-global $\Phi$: a cubic $(-1)^{x_1x_2x_3}$ is quadratic on three covering hyperplanes. It is automatic for global $Q$. |
| Cor 2.3 | **Correct.** Kraft-full near-duplicate covers **by tame pieces** do not enter. Contact with $H_{\rm lo}$ pieces (low, crowded, window) is still priced by plain Kraft; see Thm 5.1. |
| Cor 2.5 | **Correct.** |
| REPORT "fixes referee 15's gap" | **Wording:** it *sidesteps* the gap. The global cosine suffices for capture bookkeeping; the localised Q 7.3 remains unproved. |
| Lemma 1.1, Lemma 1.2, Gram–Schmidt identity | **Correct.** |
| Thm 3.1 | **Correct.** Cosmetic: the Gauss inner product is "$\le$", since it can be $0$. |
| 16/15 sharpness | **Correct, exactly sharp.** $\langle\tau_1,\tau_2\rangle=-\tfrac1{16}$ (computed), $F_1=F_2=F$, bound $=$ true value $=\tfrac{32}{15}F$. Also exactly sharp on the $M=2$ case of 32/31. |
| Cor 3.2 | **Correct.** Sliding-window Gram re-derived as exactly $(4^{-\lvert i-i'\rvert})$ (KMS, $q=\tfrac14$), spectrum in $[\tfrac35,\tfrac53]$. Schur gives $\gamma\le\tfrac23$. 17 Ex 4.3 is block-diagonal (the translates are disjoint since $t_s+t_{s'}\notin E$). **Fix:** "crowded" has two inequivalent definitions (§3.1 plain compatible Kraft vs §5.1 Gauss row). Cor 3.3'/Thm 5.1 need the §5.1 one ($\gamma\le\tfrac14$); with §3.1's, add $+1$ to the gaps. |
| Thm 3.3 | **Correct.** The $U$-mass step with $\theta_b$ is right ($\lVert\mathbf 1_Ub_j\rVert^2=\lvert U\cap A_j\rvert/\lvert A_j\rvert$). $\kappa^2$ can be improved to $(\theta^2+\theta_b^2)/(1-\beta-\gamma)$. |
| Cor 3.3' | **Correct** (with the §5.1 "uncrowded"). **Overclaim:** it does *not* contain 17 Thm 3.2 (crowded arbitrary sets of $\le\eta n/(k+1)$ pieces) or 10 Thm 5.3 (non-stabilizer gluings). The classes are incomparable; Cor 3.3' adds new members. |
| Embedded Kerdock (§4.3) | **Correct after fix:** only "all but one member have $Q$-radical $\le\sigma/2+O(1)$" follows. Members may fall in the window. |
| Prop 3.4 | **Correct.** Using one covering flat $Z\supseteq U_2$ with $\psi=\bar Q_1Q_2\mathbf 1_Z$ is legitimate (it is cleaner than 10's partition). Lossy by a square root on single pairs (sliding-cycle test). |
| Lemma 3.5 | **Correct.** |
| Thm 3.6 | **Correct.** The Sketch sentence is **Proved here**, with $\kappa^2=(\sum_i\theta_i^2+\theta_b^2)/(1-\lVert B\rVert)$ and the full displayed bound. |
| Thm 5.1 | **Correct after fixes** (T1) $U\supseteq\bigcup\mathcal Z$ needs the Thm 3.5-style form of Thm 3.3; (T2) $D(T')/D(T)=O_k(1)$, not $1+o(1)$; (T3) the $\lvert K_Q\cup H_{\rm win}\rvert$ count needs (a) with $\mathcal Z=\emptyset$. |
| §5.2 residual (W)+(K) | **Incomplete.** Alternative (b)'s $\theta_b$ clause gives a third residual (K$'$): uncrowded wild pieces in near-duplicate contact with crowded, window or near-$T'$ low pieces, at any relative rank. **Repair (Proved here):** closure form of Thm 5.1, a one-alternative anatomy. |
| Prop 5.2 | Labelled correctly but nearly tautological (the third item negates Thm 3.6's hypothesis). |
| 4.9 (Sketch) | Arithmetic inconsistent (rank $m/2$ vs $m/4$). Segments two apart separate only for $\rho\ge3$, not $\rho=2$. |

**No Wrong verdict.** Every inequality in 21 checks. The corrections are to definitions (crowded), scope claims (containment, "paid in full", embedded Kerdock) and the residual list.

**Best exponent.** Unchanged from 21: $a=1+o(1)$ on the Cor 3.3' class, which is new but not a superset of earlier classes. Unconditionally, nothing new.

**What the next step should target.** Take the closure set $\mathcal H^\ast$ of (6), starting from crowded, window and near-$T'$ low pieces and closed under codimension-$O(\log M)$ contact. A counterexample must have $\mathcal H^\ast$ covering $\Omega(N)$ for **every** global $Q$. Conj 5.3/5.4 should be tested against this closure, not against (K) alone. A frame-covering statement must also control (K$'$) contact, i.e. provide Gauss gain for contact between different frames' clusters. That is exactly Conj 5.3 (a local cross-frame bound), so Conj 5.3 is the right next target. Test it first on 4.9 with $\rho=2$ adjacent segments.
- Mutual uncrowdedness is correct: $\gamma\le(p-1)2^{-(\sigma-c)/2}$.

