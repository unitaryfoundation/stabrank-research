# Line 40: two clusters and the general full-support case

Round 64, wave 4. Continues line 21 (`21-bent-families.md`). Card block S41740 to S41759.

Date: 2026-11-26. Pure reasoning, no computation, nothing refereed. Reads `00-brief.md`, `21-bent-families.md` (all), `10-short-relations.md` (Sections 1 to 3). Cards proposed: S41740 to S41748.

## 0. Summary

**Question AN is answered yes** (Corollary 2.3), and TE follows at constant $\ell_2$ error for two clusters with any centre and for any bounded number of clusters at arbitrary mutual distances (Theorem 4.3). TE for all full-support families is **not proved**: exponentially many clusters without gaps between scales remain open, and the obstruction is stated as Question FB. No counterexample to AN exists in the stated regime; AN does fail, trivially, when the cluster sizes reach $2^{\mathrm{rk}_\Delta(s^0)}$ (Proposition 2.4), and that failure is an intersection of spans, not a near miss.

The one new idea is an operator form of the exact kills of line 10. If a span $U$ is killed by the product functionals $\lambda_\beta$, $\beta\in\Lambda$, then $P_U\le A_{\Lambda^c}=4^{-m}\sum_{\beta\notin\Lambda}|e_\beta\rangle\langle e_\beta|$ (Lemma 1.1), and for one linear phase this majorant is a conjugate of the noise operator $T_{1/2}$ (Lemma 1.2). Hence, for a *pencil* $\mathcal H$ (full-support functions with one common quadratic part $b$, any linear phases, any conditioning),
$$P_{\mathrm{span}\mathcal H}\ \le\ \sum_{h\in\mathcal H}N_h,\qquad N_h=D_hT_{1/2}D_h^* .$$
Three consequences, none using $c_T$:

- **Angles (Lemma 2.1, Theorem 2.2, Corollary 2.3).** $\|T_\rho D_\sigma T_\rho\|\le10\cdot2^{-d/16}$ for a multiplier $\sigma$ with $\mathrm{rank}\,M_\sigma=d$, $\rho=2^{-1/2}$: noise damps the high Walsh levels and a multiplier of rank $d$ has matrix entries $2^{-d/2}$ on the low ones. So two pencils with matrices $b_1,b_2$ satisfy $\|P_{V_1}P_{V_2}\|\le10\sqrt{|\mathcal H_1||\mathcal H_2|}\,2^{-d_\Delta(b_1,b_2)/16}$, and $\|P_{U_1}D_{s^0}P_{U_2}\|\le10\cdot2^r\sqrt{R_1R_2}\,2^{-\mathrm{rk}_\Delta(s^0)/16}$ for covered spans. Bentness of $s^0$ is not needed, only $\mathrm{rk}_\Delta(s^0)\ge16(\log_2(R2^r)+cm)$.
- **Capture (Lemma 3.1, Theorem 3.2).** $2^{-m}\|T_\rho(s\tau_m)\|^2\le\gamma_0^m$, $\gamma_0=\frac34+\frac1{4\sqrt2}=2^{-0.1097}$, for every full-support $s$. So a pencil captures at most $|\mathcal H|\gamma_0^m$ of $\tau_m$, for every centre. This replaces line 21's Theorem 3.2 and removes the factor $\mathcal E_{b^0}$.
- **Several pencils (Theorem 4.1, Corollary 4.2, Theorem 4.3).** With a weighted Schur test in place of Gershgorin: $\mathrm{cap}\le(1-\gamma)^{-1}\widehat R\gamma_0^m$ when $\gamma=\max_k\sum_{k'\ne k}10|\mathcal H_{k'}|2^{-d_{kk'}/16}<1$. This covers $d_\Delta$-codes of minimum distance $16\log_2(20R)$ with arbitrary pencils, gap families, and families with all scales present under a growth condition (number of matrices within $\varrho$ at most $A2^{\varrho/32}$). For $K$ pencils with no condition on the distances: TE when $17^{K-1}\log_2(40R)+\log_2R\le0.109m-2$.

**Loss per scale.** In the Schur form nothing is lost per scale: all distances enter one geometric sum. In the unconditional form (Theorem 4.3) a scale is a single-linkage merge level; each gapless scale multiplies the admissible exponent by $17$ ($16$ from Lemma 2.1, $1$ from the cost $2^{d_\Delta}$ of moving a pencil to another centre), there are at most $K-1$ scales, and at most $\log_{17}(0.109/c')$ of them are tolerated for $R=2^{c'm}$. No logarithm of $m$ is lost; the admissible $c'$ decays like $17^{-K}$.

**Main obstruction.** Two pencils of size $R$ at distance $\varrho$ can intersect when $R\ge2^{\varrho}$ and are nearly orthogonal when $R\le2^{\varrho/16}$. In between, the method can only merge them at cost $2^{\varrho}$. A gapless family keeps some pair in this window at every scale. Proposition 5.1 shows that majorants compose along a merge tree with loss $(1-\theta)^{-1}$ per merge, so everything reduces to a majorant $P_{V_1+V_2}\le C(B_1+B_2)$ with $C=O(1)$ for two pencils in the intermediate window (Question FB), where a sum of pairwise norms provably cannot work (barrier at the end of Section 5).

## 1. Noise majorants of covered spans

Notation of line 21: $Ff(\beta)=\sum_xi^{-\beta\cdot x}f(x)$ for $\beta\in\mathbb Z_4^m$; $M_s=b+D_{a\bmod2}$; $d(s,s')=\mathrm{rank}(M_s+M_{s'})$. New notation. $\langle f,g\rangle=\sum_x\overline{f(x)}g(x)$ is the Hermitian product on $\mathbb C^{\mathbb F_2^m}$ and all projectors $P_V$ are orthogonal. $e_\beta(x)=i^{\beta\cdot x}$ (the *linear phases*; $Ff(\beta)=\langle e_\beta,f\rangle$). $D_f$ is multiplication by $f$; for a stabilizer function of full support $D_f$ is unitary. $\chi_w(x)=(-1)^{w\cdot x}$, and $T_\theta$ is the noise operator, $T_\theta\chi_w=\theta^{|w|}\chi_w$. Throughout $\rho=2^{-1/2}$, so $T_\rho^2=T_{1/2}$. For a full-support stabilizer function $h$ put
$$N_h=D_h\,T_{1/2}\,D_h^*\qquad(0\le N_h\le I,\quad N_hh=h).$$
For symmetric zero-diagonal $b,b'$ let $d_\Delta(b,b')=\min_y\mathrm{rank}(b+b'+D_y)$; it is a metric on such matrices (triangle inequality by subadditivity of rank; $d_\Delta=0$ forces $b+b'$ diagonal, hence $0$), and $d(h,h')\ge d_\Delta(b_h,b_{h'})$ for all $h,h'$.

A **pencil** is a finite set $\mathcal H$ of full-support stabilizer functions with one common quadratic matrix $b_{\mathcal H}$. Two functions with the same $b$ differ by a unit and a linear phase, so a pencil is $\{c\,e_\beta:\beta\in\mathcal B\}$ for a fixed full-support $c$ and a set $\mathcal B\subseteq\mathbb Z_4^m$, up to units. A pencil may contain up to $4^m$ functions, in all $2^m$ frames, and its span may be arbitrarily ill-conditioned.

**Lemma 1.1 (kill majorant). PROVED.** Let $U$ be a subspace and $\Lambda\subseteq\mathbb Z_4^m$ with $Fu(\beta)=0$ for all $u\in U$, $\beta\in\Lambda$. Then
$$P_U\ \le\ A_{\Lambda^c}:=4^{-m}\sum_{\beta\notin\Lambda}|e_\beta\rangle\langle e_\beta| .$$

*Proof.* By (F1) of line 21, $4^{-m}\sum_{\beta\in\mathbb Z_4^m}|e_\beta\rangle\langle e_\beta|=I$, so $0\le A_{\Lambda^c}\le I$. For $u\in U$: $\langle u,A_{\Lambda^c}u\rangle=4^{-m}\sum_{\beta\notin\Lambda}|Fu(\beta)|^2=\|u\|^2$. Since $I-A_{\Lambda^c}\ge0$ and $\langle u,(I-A_{\Lambda^c})u\rangle=0$, we get $A_{\Lambda^c}u=u$. So $A_{\Lambda^c}$ is the identity on $U$, leaves $U^\perp$ invariant (it is Hermitian), and $A_{\Lambda^c}=P_U+(I-P_U)A_{\Lambda^c}(I-P_U)\ge P_U$. $\square$

**Lemma 1.2 (the majorant of one linear phase is a noise operator). PROVED.** For $a\in\mathbb Z_4^m$ let $\Omega_a=\{\beta:Fe_a(\beta)\ne0\}$. Then $\Omega_a=\prod_j\{a_j,a_j+1,a_j-1\}$ and $A_{\Omega_a}=N_{e_a}$.

*Proof.* $Fe_a(\beta)=\prod_j(1+i^{a_j-\beta_j})$ vanishes iff some $\beta_j=a_j+2$. So $A_{\Omega_a}$ is a tensor product of the single-qubit operators
$$\frac14\sum_{\beta\in\{a,a\pm1\}}\begin{pmatrix}1&i^{-\beta}\\ i^{\beta}&1\end{pmatrix}=\frac14\begin{pmatrix}3&i^{-a}\\ i^{a}&3\end{pmatrix},$$
because $1+i+i^{-1}=1$. This matrix has eigenvectors $(1,\pm i^a)$ with eigenvalues $1$ and $\frac12$. It is therefore $D_{(1,i^a)}\big(|{+}\rangle\langle{+}|+\frac12|{-}\rangle\langle{-}|\big)D_{(1,i^a)}^*$, and $|{+}\rangle\langle{+}|+\frac12|{-}\rangle\langle{-}|$ is $T_{1/2}$ on one qubit. $\square$

**Lemma 1.3 (pencil majorant; card S41740). PROVED.** For every pencil $\mathcal H$:
$$P_{\mathrm{span}\,\mathcal H}\ \le\ \sum_{h\in\mathcal H}N_h .$$
No hypothesis on the size, the frames or the conditioning of $\mathcal H$.

*Proof.* Write $\mathcal H=\{c\,e_\beta:\beta\in\mathcal B\}$ (units do not change spans or $N_h$) and $U=\mathrm{span}\{e_\beta:\beta\in\mathcal B\}$. Every $u\in U$ has $Fu=0$ outside $\bigcup_{a\in\mathcal B}\Omega_a$. By Lemma 1.1, the inequality $1_{\bigcup\Omega_a}\le\sum_a1_{\Omega_a}$ (which passes to $A$ because $A$ is a sum of positive rank-one operators with these indicator weights) and Lemma 1.2: $P_U\le\sum_{a\in\mathcal B}N_{e_a}$. Conjugating with the unitary $D_c$: $P_{\mathrm{span}\mathcal H}=D_cP_UD_c^*\le\sum_aD_cN_{e_a}D_c^*=\sum_aN_{ce_a}$. $\square$

*What is new here.* For an ill-conditioned family $P_{\mathrm{span}\{h_i\}}\le\sum_iP_{\mathbb Ch_i}$ is false. Lemma 1.3 says that it becomes true when each rank-one projector is fattened to $N_h$, an operator of trace $(3/2)^m$ with top eigenvector $h$. It is the operator form of line 10's exact kills: the union bound is taken over kill sets (Lemma 1.1), never over the vectors. Line 21's trace bound used $\mathrm{tr}\,A_{\Lambda^c}$; everything below uses instead that $N_h^{1/2}=D_hT_\rho D_h^*$ is a noise operator, which damps high Walsh levels.

*Check $m=1$.* $\mathcal H=\{(1,1),(1,i)\}$ spans $\mathbb C^2$, so $P=I$. $N_{(1,1)}+N_{(1,i)}=\frac14\begin{pmatrix}6&1-i\\1+i&6\end{pmatrix}$ has eigenvalues $(6\pm\sqrt2)/4\ge1.14$. Consistent. And directly from Lemma 1.1: $\Omega_0\cup\Omega_1=\{0,1,3\}\cup\{0,1,2\}=\mathbb Z_4$, $A=I$.

**Lemma 1.4 (hull of a $d_\Delta$-ball; from line 21, Lemma 1.3). PROVED.** Let $s$ be a full-support stabilizer function with matrix $b_s$ and $b^0$ a symmetric zero-diagonal matrix with $d_\Delta(b_s,b^0)=r$. Then $s$ lies in the span of a pencil with matrix $b^0$ and $2^r$ elements.

*Proof.* Let $y_0$ attain the minimum, pick any full-support $c$ with matrix $b^0$ and diagonal $a_c\equiv a_s+y_0\pmod2$. Then $d(s,c)=\mathrm{rank}(b_s+b^0+D_{y_0})=r$, and line 21's Lemma 1.3 puts $s$ in the span of $2^r$ functions $c\,\chi_w=c\,e_{2w}$. $\square$

## 2. Question AN holds

### 2.1 A multiplier of rank distance $d$ between two noise operators

**Lemma 2.1 (uncertainty principle with noise; card S41741). PROVED.** Let $\sigma$ be a full-support stabilizer function with $\mathrm{rank}(M_\sigma)=d$ (that is, $d(\sigma,1)=d$). Then for every $0\le k\le d/3$
$$\|T_\rho D_\sigma T_\rho\|\ \le\ 2^{1-(k+1)/2}+2^{-d/2}(k+1)\binom dk2^{-k},\qquad\text{and}\qquad\|T_\rho D_\sigma T_\rho\|\le10\cdot2^{-d/16}.$$

*Proof.* Work in the orthonormal basis $\tilde\chi_w=2^{-m/2}\chi_w$. The matrix of $D_\sigma$ is $\langle\tilde\chi_w,\sigma\tilde\chi_{w'}\rangle=2^{-m}\hat\sigma(w+w')$ with $\hat\sigma(e)=F\sigma(2e)$. By line 21, Lemma 1.1 (frame $\beta_0=0$, $y=a\bmod2$, $K=\ker M_\sigma$, $\dim K=m-d$): $|\hat\sigma(e)|^2=2^{2m-d}$ on an affine subspace $E_1=e_1+K^\perp$ and $\hat\sigma=0$ elsewhere. So the entries have modulus $2^{-d/2}$ for $w+w'\in E_1$ and vanish otherwise.

*Blocks.* For a coset $\mathsf c$ of $K^\perp$ let $\mathcal H_{\mathsf c}=\mathrm{span}\{\tilde\chi_{w}:w\in\mathsf c\}$. Then $D_\sigma\mathcal H_{\mathsf c}\subseteq\mathcal H_{\mathsf c+e_1}$, and $T_\rho$ and the projector $P_L$ onto $\mathrm{span}\{\tilde\chi_w:|w|\le k\}$ are diagonal. So each of the operators below is a direct sum of maps $\mathcal H_{\mathsf c}\to\mathcal H_{\mathsf c+e_1}$ and its norm is the maximum over $\mathsf c$.

*Counting in a coset.* $K^\perp$ has dimension $d$, so it has an information set: a set $I$ of $d$ coordinates with $w\mapsto w_I$ injective on $K^\perp$, hence on every coset. Since $|w|\ge|w_I|$,
$$\sum_{w\in\mathsf c,\ |w|\le k}2^{-|w|}\ \le\ \sum_{z\in\mathbb F_2^I,\ |z|\le k}2^{-|z|}=\sum_{j\le k}\binom dj2^{-j}\ \le\ (k+1)\binom dk2^{-k},$$
the last step because the terms increase for $j\le d/3$ (ratio $\frac{d-j}{2(j+1)}\ge1$ iff $j\le\frac{d-2}3$).

*Splitting.* With $P_H=I-P_L$: $T_\rho D_\sigma T_\rho=T_\rho P_LD_\sigma P_LT_\rho+T_\rho P_HD_\sigma T_\rho+T_\rho P_LD_\sigma P_HT_\rho$. The last two have norm at most $\|T_\rho P_H\|=\rho^{k+1}$ each. The first, on a block, has Hilbert–Schmidt norm squared $\sum_{w\in\mathsf c+e_1,w'\in\mathsf c,|w|,|w'|\le k}2^{-|w|-|w'|}2^{-d}\le2^{-d}\big((k+1)\binom dk2^{-k}\big)^2$. This is the first bound.

*Constants.* Take $k=\lfloor d/8\rfloor$. Then $2^{1-(k+1)/2}\le2\cdot2^{-d/16}$, $\binom dk\le2^{h(1/8)d}$ with $h(\frac18)=0.5436$, $2^{-k}\le2\cdot2^{-d/8}$, so the second term is at most $(d/4+2)\,2^{(0.5436-0.125-0.5)d}=(d/4+2)2^{-0.0814d}=2^{-d/16}\cdot(d/4+2)2^{-0.0189d}$, and $(d/4+2)2^{-0.0189d}\le8$ for all $d\ge0$ (maximum near $d=68$, value $19.1\cdot2^{-1.29}<7.9$). $\square$

*Remarks.* (i) The exponent is linear in $d$ with no logarithm: the count uses the dimension $d$ of the coset, not $m$. Without the block decomposition the same argument gives only $d/\log(m/d)$. (ii) Balancing the two terms gives $2^{-0.066d}$. The truth is not $2^{-d/2}$: for $\sigma=i^{|x|}$ ($d=m$) the operator is a tensor power and the one-qubit norm is $0.9057=2^{-0.143}$ (check below). So $0.066\le$ (best exponent) $\le0.143$. (iii) The Hilbert–Schmidt norm of the whole operator is $2^{-d/2}(3/2)^d>1$: this is the trace bound of line 21, and the level cut is what replaces it.

*Check $m=1$, $\sigma=(1,i)$, $d=1$.* In the basis $|{\pm}\rangle$: $D_\sigma=\frac12\begin{pmatrix}1+i&1-i\\1-i&1+i\end{pmatrix}$, so $T_\rho D_\sigma T_\rho=\frac{1+i}2\begin{pmatrix}1&-i\rho\\-i\rho&\rho^2\end{pmatrix}=:\frac{1+i}2Y$. $Y^*Y=\begin{pmatrix}3/2&-i\rho/2\\ i\rho/2&3/4\end{pmatrix}$ has trace $\frac94$ and determinant $\frac98-\frac18=1$, top eigenvalue $\frac12(\frac94+\sqrt{\frac{81}{16}-4})=1.6404$. So the norm is $\sqrt{1.6404/2}=0.9057<1$, and the first bound with $k=0$ gives $2^{1/2}+2^{-1/2}>1$: consistent, and the lemma is only useful for large $d$. For $\sigma=(1,-1)$ ($M_\sigma=0$, $d=0$): $D_\sigma$ swaps $|{\pm}\rangle$ and the norm is $\rho$; the lemma claims nothing.

### 2.2 Angles between pencils

**Theorem 2.2 (pencils at large $d_\Delta$ are nearly orthogonal; card S41742). PROVED.** Let $\mathcal H_1,\mathcal H_2$ be pencils with matrices $b_1,b_2$ and $V_j=\mathrm{span}\,\mathcal H_j$. Then
$$\|P_{V_1}P_{V_2}\|^2\ \le\ \sum_{h\in\mathcal H_1,\,h'\in\mathcal H_2}\|T_\rho D_{\bar hh'}T_\rho\|^2\ \le\ 100\,|\mathcal H_1|\,|\mathcal H_2|\,2^{-d_\Delta(b_1,b_2)/8}.$$

*Proof.* Put $B_j=\sum_{h\in\mathcal H_j}N_h\ge P_{V_j}$ (Lemma 1.3). For operators $0\le P\le B$ and any $Y$: $\|PY\|^2=\|Y^*P^2Y\|\le\|Y^*BY\|=\|B^{1/2}Y\|^2$ (for a projector $P$). Hence $\|P_{V_1}P_{V_2}\|\le\|B_1^{1/2}P_{V_2}\|=\|P_{V_2}B_1^{1/2}\|\le\|B_2^{1/2}B_1^{1/2}\|$. Next, $\|B_2^{1/2}B_1^{1/2}\|^2=\|B_1^{1/2}B_2B_1^{1/2}\|\le\sum_{h'}\|B_1^{1/2}N_{h'}B_1^{1/2}\|=\sum_{h'}\|N_{h'}^{1/2}B_1N_{h'}^{1/2}\|\le\sum_{h,h'}\|N_{h'}^{1/2}N_hN_{h'}^{1/2}\|=\sum_{h,h'}\|N_h^{1/2}N_{h'}^{1/2}\|^2$, using $\|X^*X\|=\|XX^*\|$ and the triangle inequality for sums of positive operators. Finally $N_h^{1/2}N_{h'}^{1/2}=D_hT_\rho D_{\bar hh'}T_\rho D_{h'}^*$ has the norm of $T_\rho D_{\bar hh'}T_\rho$; $\bar hh'$ is a full-support stabilizer function with $\mathrm{rank}\,M_{\bar hh'}=d(h,h')\ge d_\Delta(b_1,b_2)$; Lemma 2.1. $\square$

**Corollary 2.3 (Question AN, card S41729 of line 21: answered yes; card S41743). PROVED.** Let $U_1,U_2$ be spans of $R_1,R_2$ full-support stabilizer functions with $\mathrm{rk}_\Delta\le r$, and $s^0$ a full-support stabilizer function with matrix $b^0$. Then
$$\|P_{U_1}\,D_{s^0}\,P_{U_2}\|\ \le\ 10\cdot2^{r}\sqrt{R_1R_2}\ 2^{-\mathrm{rk}_\Delta(s^0)/16}.$$
In particular, for $R_j\le2^{c'm}$, $r\le\epsilon m$ (the radius called $\rho m$ in line 21; here $\rho$ is the noise parameter) and $s^0$ $\kappa$-bent: $\|P_{U_1}D_{s^0}P_{U_2}\|\le10\cdot2^{-cm}$ with $c=\frac1{16}(1-\frac\kappa m)-c'-\epsilon$, positive when $c'+\epsilon<\frac1{16}-\frac\kappa{16m}$. Bentness is not needed: $\mathrm{rk}_\Delta(s^0)\ge16(c'+\epsilon+c)m$ suffices, so centres at any linear $d_\Delta$-distance are separated once $c'+\epsilon$ is small against that distance.

*Proof.* By Lemma 1.4 (with $b^0=0$), $U_j\subseteq V_j$, the span of a pencil $\mathcal B_j$ of at most $R_j2^r$ linear phases. Then $s^0V_2$ is the span of the pencil $s^0\mathcal B_2$ with matrix $b^0$, $P_{s^0V_2}=D_{s^0}P_{V_2}D_{s^0}^*$, and $\|P_{U_1}D_{s^0}P_{U_2}\|\le\|P_{V_1}D_{s^0}P_{V_2}\|=\|P_{V_1}P_{s^0V_2}\|$. Theorem 2.2 with $d_\Delta(0,b^0)=\mathrm{rk}_\Delta(s^0)$. $\square$

*Why line 21's attempts lost.* The trace bound replaced $\|A_1^{1/2}D_{s^0}A_2^{1/2}\|$ by its Hilbert–Schmidt norm, which is at least $(9/8)^{m/2}$ already for $R_1=R_2=1$. The operator $T_\rho D_\sigma T_\rho$ has $(3/2)^m$ singular directions of comparable Hilbert–Schmidt weight, but its norm is carried by the low Walsh levels, where the bent multiplier has small matrix entries, and the high levels are damped by $\rho^{k}$. This is the "uncertainty principle for a bent multiplier, quantified for spans" asked for in the brief: the frame is the Walsh frame of each pair $(h,h')$ separately (the conjugation by $D_h$, $D_{h'}$ in the proof of Theorem 2.2), and no common frame for the cluster is needed.

**Proposition 2.4 (the hypothesis on the sizes cannot be dropped). PROVED.** For every full-support $s^0$ with $\mathrm{rk}_\Delta(s^0)=\varrho$ there are a pencil $\mathcal B_2$ of $2^{\varrho}$ linear phases and $U_1=\mathbb C\cdot1$ with $\|P_{U_1}D_{s^0}P_{U_2}\|=1$, $U_2=\mathrm{span}\,\mathcal B_2$. So Corollary 2.3 fails when $R_1R_2\ge2^{\mathrm{rk}_\Delta(s^0)}$; the true threshold for $\sqrt{R_1R_2}$ lies between $2^{\mathrm{rk}_\Delta(s^0)/16}/10$ and $2^{\mathrm{rk}_\Delta(s^0)/2}$.

*Proof.* $\overline{s^0}$ has $\mathrm{rk}_\Delta=\varrho$, so by Lemma 1.4 it lies in the span $U_2$ of $2^\varrho$ linear phases, and $s^0\cdot\overline{s^0}=1\in U_1$. $\square$

*Check $m=2$, $s^0=(-1)^{x_1x_2}$, $\varrho=1$.* $(-1)^{x_1x_2}=\frac{1-i}2i^{|x|}+\frac{1+i}2i^{-|x|}$: at $x=00$: $1$; at $01$ and $10$: $\frac{(1-i)i+(1+i)(-i)}2=1$; at $11$: $\frac{-(1-i)-(1+i)}2=-1$. So $1\in s^0\cdot\mathrm{span}\{i^{|x|},i^{-|x|}\}$ and the norm is $1$ with $R_1R_2=2=2^{\varrho}$. With $R_2=1$, $U_2=\mathbb C i^{|x|}$: $|\langle1,s^0i^{|x|}\rangle|/4=|1+i+i+1|/4=2^{-1/2}<1$.

This is not a near miss for TE: the two spans merely intersect. Part (3) of the brief does not arise.

## 3. Capture of $\tau_m$ by a pencil, for every centre

Line 21's Theorem 3.2 bounds the capture by a cluster around $s^0$ through $\mathcal E_{b^0}$ and is vacuous for centres with $\mathcal E_{b^0}\ge(4/3)^m2^m$ (for instance $b^0=0$, where line 10's sup-norm certificate was used instead). The noise majorant gives a bound that is uniform in the centre. Put
$$\gamma_0=\frac34+\frac1{4\sqrt2}=0.92678,\qquad\log_2\gamma_0=-0.1097.$$

**Lemma 3.1 (noise stability of twisted magic functions; card S41744). PROVED.** For every full-support stabilizer function $s$ with matrix $b$ and diagonal $a$:
$$2^{-m}\|T_\rho(s\,\tau_m)\|_2^2=\sum_{S\subseteq[m]}\Big(\frac34\Big)^{m-|S|}\Big(\frac14\Big)^{|S|}\xi_S,\qquad|\xi_S|=2^{-|S|/2}\big[(b\mathbf 1_S)_j=0\ \forall j\notin S\big],$$
and therefore $2^{-m}\|T_\rho(s\tau_m)\|_2^2\le\gamma_0^m$, with equality for $s=1$.

*Proof.* $T_{1/2}=\bigotimes_j(\frac34I+\frac14X_j)$ (eigenvalues $1,\frac12$ on $|{\pm}\rangle$), so the left side is $\sum_S(\frac34)^{m-|S|}(\frac14)^{|S|}\xi_S$ with $\xi_S=2^{-m}\sum_x\overline{f(x)}f(x\oplus\mathbf 1_S)$, $f=s\tau_m$. For $h=\mathbf 1_S$: $\overline{\tau_m(x)}\tau_m(x\oplus h)=\zeta^{|S|-2|x_S|}=\zeta^{|S|}(-i)^{|x_S|}$, and by identity (1) of line 21 at $\beta=0$, $\overline{s(x)}s(x\oplus h)=i^{\ell_0(h)}(-1)^{x\cdot v}$ with $v=(b+D_a)h$. So
$$\xi_S=2^{-m}\zeta^{|S|}i^{\ell_0(h)}\prod_{j\notin S}\big(1+(-1)^{v_j}\big)\prod_{j\in S}\big(1-i(-1)^{v_j}\big),$$
of modulus $2^{-m}\cdot2^{m-|S|}[v_j=0\ \forall j\notin S]\cdot2^{|S|/2}$; and $v_j=(b\mathbf 1_S)_j$ for $j\notin S$. Summing the moduli over all $S$ gives $(\frac34+\frac14 2^{-1/2})^m$. For $s=1$: $\xi_S=(\mathrm{Re}\,\zeta)^{|S|}=2^{-|S|/2}$. $\square$

*Checks.* $m=1$, $s=1$: $\cos^2\frac\pi8+\frac12\sin^2\frac\pi8=0.8536+0.0732=0.9268$. $m=1$, $s=(1,-1)$: $\frac34+\frac14\mathrm{Re}\,\zeta^5=0.573$. $m=2$, $s=(-1)^{x_1x_2}$: $\psi=\frac12(1,\zeta,\zeta,-i)$ on $(00,01,10,11)$; $\langle\psi,X_1\psi\rangle=\frac14(\zeta-i\bar\zeta+\bar\zeta+i\zeta)=\frac14(\sqrt2-\sqrt2)=0$, as predicted ($b\mathbf 1_{\{1\}}$ has the entry $1$ outside $S$); $\langle\psi,X_1X_2\psi\rangle=\frac14(-i+1+1+i)=\frac12=2^{-|S|/2}$. So the value is $\frac9{16}+\frac1{32}=0.594\le\gamma_0^2=0.859$.

**Theorem 3.2 (one pencil, any centre, any conditioning; card S41745). PROVED.** For every pencil $\mathcal H$ and $V=\mathrm{span}\,\mathcal H$:
$$\mathrm{cap}_V(\tau_m)=2^{-m}\|P_V\tau_m\|_2^2\ \le\ \sum_{h\in\mathcal H}2^{-m}\|T_\rho(\bar h\tau_m)\|^2\ \le\ |\mathcal H|\,\gamma_0^m .$$
Consequently a family of $R$ full-support functions inside one $d_\Delta$-ball of radius $r$ (any centre $b^0$) captures at most $R\,2^r\gamma_0^m$ of $\tau_m$: TE at constant $\ell_2$ error for $R\,2^r<\frac12 2^{0.1097m}$.

*Proof.* Lemma 1.3: $\langle\tau_m,P_V\tau_m\rangle\le\sum_h\langle\tau_m,D_hT_{1/2}D_h^*\tau_m\rangle=\sum_h\|T_\rho(\bar h\tau_m)\|^2$; Lemma 3.1 for $s=\bar h$; Lemma 1.4 for the ball. $\square$

This removes the factor $\mathcal E_{b^0}$ of line 21, Theorem 3.2, and its restriction to spread centres; for $b^0=0$ it improves the range $R2^r<2^{0.016m}$ of line 21, Section 3, Remark 2, to $2^{0.1097m}$. For generic $b^0$ few sets $S$ contribute and the bound is close to $|\mathcal H|(3/4)^m$, the value in line 21. Not checked against the literature; for $b=0$ it says that $2^{0.1097m}$ product states with factors $(1,i^a)$ are needed to capture half of $T^{\otimes m}$ in $\ell_2$, with arbitrary coefficients (near-orthogonal product states need $2^{0.228m}$).

## 4. Several pencils

A **pencil cover** of a family $X$ of full-support stabilizer functions is a list of pencils $\mathcal H_1,\dots,\mathcal H_K$ with distinct matrices $b_1,\dots,b_K$ such that every member of $X$ lies in some $\mathrm{span}\,\mathcal H_k$. Its size is $\widehat R=\sum_k|\mathcal H_k|$. The trivial cover groups $X$ by quadratic part ($\widehat R=|X|$); by Lemma 1.4 a member with matrix $b$ can be moved to the pencil of $b'$ at the price of $2^{d_\Delta(b,b')}$ elements (*rehoming*). Write $d_{kk'}=d_\Delta(b_k,b_{k'})$.

**Theorem 4.1 ($K$ pencils, weighted Schur test; card S41746). PROVED.** Let $\mathcal H_1,\dots,\mathcal H_K$ be pencils with distinct matrices, $W=\sum_k\mathrm{span}\,\mathcal H_k$, and
$$\gamma=\max_k\ \sum_{k'\ne k}10\,|\mathcal H_{k'}|\,2^{-d_{kk'}/16}\ <1 .$$
Then $\mathrm{cap}_W(\tau_m)\le(1-\gamma)^{-1}\,\widehat R\,\gamma_0^m$. So if $\gamma\le\frac12$ and $\widehat R\le\frac18\gamma_0^{-m}$, every $g\in W$ has $\|g-\tau_m\|_2^2\ge\frac34 2^m$ and $\|g-\tau_m\|_\infty\ge\frac{\sqrt3}2$. No hypothesis on $c_T$, on conditioning inside the pencils, or on bentness.

*Proof.* Put $W_k=\mathrm{span}\,\mathcal H_k$ and $\gamma_{kk'}=10\sqrt{|\mathcal H_k||\mathcal H_{k'}|}\,2^{-d_{kk'}/16}$ for $k\ne k'$, $\gamma_{kk}=0$. By Theorem 2.2, $|\langle g_k,g_{k'}\rangle|\le\gamma_{kk'}\|g_k\|\|g_{k'}\|$ for $g_k\in W_k$. So $\|\sum_kg_k\|^2\ge(1-\|\Gamma\|)\sum_k\|g_k\|^2$ for the symmetric nonnegative matrix $\Gamma=(\gamma_{kk'})$. For such a matrix and any positive vector $w$, $\|\Gamma\|\le\max_k(\Gamma w)_k/w_k$ (Schur test). With $w_k=|\mathcal H_k|^{1/2}$ this is $\gamma$. Line 21's Proposition 6.1 gives $\mathrm{cap}_W\le(1-\gamma)^{-1}\sum_k\mathrm{cap}_{W_k}$, and Theorem 3.2 bounds each term by $|\mathcal H_k|\gamma_0^m$. $\square$

The weights $w_k=|\mathcal H_k|^{1/2}$ are the point: a row sum of $\Gamma$ is then a sum over the *elements* of the other pencils with the weight $2^{-d/16}$ of their distance. All scales enter one geometric sum, and nothing is lost per scale. Gershgorin in line 21 (Lemma 4.1) needed every distance to exceed $2\log_2\widehat R$.

**Corollary 4.2 (explicit classes). PROVED.** Let $X$ be a family of $R$ full-support stabilizer functions with set of matrices $\mathcal M$. In each case every $g\in\mathrm{span}\,X$ has $\|g-\tau_m\|_\infty\ge\frac{\sqrt3}2$.
1. *$d_\Delta$-codes with arbitrary pencils.* $R\le\frac18\gamma_0^{-m}$ and all distinct matrices at $d_\Delta\ge16\log_2(20R)$.
2. *Gap families.* The distances in $\mathcal M$ lie in $[0,r]\cup[\varrho',m]$ with $\varrho'>2r$, $\varrho'\ge16(r+\log_2(20R))$ and $R\,2^r\le\frac18\gamma_0^{-m}$.
3. *Growth condition (all scales present).* $R\le\frac18\gamma_0^{-m}$, at most $R_0$ members per matrix, and for every $b\in\mathcal M$ and every $\varrho$: $\#\{b'\in\mathcal M\setminus\{b\}:d_\Delta(b,b')\le\varrho\}\le A\,2^{\varrho/32}$, with minimum distance $\varrho_0\ge32\log_2(40AR_0)$.

*Proof.* (1) Trivial cover: $\gamma\le10R\,2^{-\log_2(20R)}=\frac12$. (2) As in line 21, Lemma 4.1, "$d_\Delta\le r$" is an equivalence relation on $\mathcal M$; rehome each class to one of its matrices: $\widehat R\le R2^r$, centres at distance at least $\varrho'$, $\gamma\le10R2^r2^{-\varrho'/16}\le\frac12$. (3) Trivial cover. With $n(\varrho)$ the number of $b'$ at distance exactly $\varrho$ from $b$ and $N(\varrho)=\sum_{\varrho'\le\varrho}n(\varrho')$, summation by parts gives $\sum_{\varrho\ge\varrho_0}n(\varrho)2^{-\varrho/16}=\sum_{\varrho\ge\varrho_0}N(\varrho)(2^{-\varrho/16}-2^{-(\varrho+1)/16})\le A(1-2^{-1/16})\sum_{\varrho\ge\varrho_0}2^{-\varrho/32}=A(1+2^{-1/32})2^{-\varrho_0/32}$, so $\gamma\le20AR_02^{-\varrho_0/32}\le\frac12$. $\square$

*Example for item 3.* $\mathcal M=\{\sum_jw_jB_j:w\in\{0,1\}^t\}$ with $d_\Delta$ between the matrices of $w,w'$ at least $\varrho_0\,d_H(w,w')$: there are $\binom tj\le t^j$ matrices at distance $j\varrho_0$, so the row sum is at most $(1+2^{-\varrho_0/16})^t-1$, and $\varrho_0\ge16\log_2(40tR_0)$ suffices. The family has $2^t$ matrices at all distances from $\varrho_0=O(\log m)$ to $t\varrho_0$, and no gap. Line 21's Theorem 4.2 does not apply to it (minimum distance far below $2\log_2R$).

Compared with line 21, Theorem 4.2 and Corollary 4.3: there the clusters were balls of the finer metric $d$ (one frame each), the hull had to be $\kappa$-bent, and the conclusion was sup error $2^{-0.44m}$. Here the clusters are $d_\Delta$-balls (all frames, the open case of line 21, Section 4, Remark 3), no bentness is used, and the conclusion is at constant error; the price is the constant $16$ in place of $2$.

**Theorem 4.3 (a bounded number of pencils at arbitrary mutual distances; card S41747). PROVED.** Let $X$ be covered by $K$ pencils of total size $R$, with no condition on the distances $d_{kk'}$. If
$$17^{K-1}\log_2(40R)+\log_2R\ \le\ 0.109\,m-2,$$
then $\mathrm{cap}_{\mathrm{span}X}(\tau_m)\le\frac13$, hence $\|g-\tau_m\|_\infty\ge\sqrt{2/3}$ for all $g\in\mathrm{span}\,X$. For $K=2$ this is $R\le2^{0.006m}$ (for $m$ large): **two clusters $U_1+s^0U_2$ are covered for every centre $s^0$, bent-separated or not.**

*Proof.* Let $\Lambda=16\log_2(40R)$. Take a minimum spanning tree of the complete graph on $[K]$ with weights $d_{kk'}$, with edge lengths $\varrho_1\le\dots\le\varrho_{K-1}$, and $S_j=\sum_{i\le j}\varrho_i$. Let $j^*$ be the least $j\in\{0,\dots,K-1\}$ with $j=K-1$ or $\varrho_{j+1}>16S_j+\Lambda$. For $j<j^*$, $S_{j+1}\le17S_j+\Lambda$, so $S_{j^*}\le\Lambda(17^{K-1}-1)/16<17^{K-1}\log_2(40R)$.

Delete the tree edges $j^*+1,\dots,K-1$. Two vertices of one component are joined by a tree path of distinct edges among the first $j^*$, so their distance is at most $S_{j^*}$. Two vertices of different components are joined by a tree path containing a deleted edge, and in a minimum spanning tree the direct edge is at least as long as every edge of that path; so their distance is at least $\varrho_{j^*+1}$. Rehome every pencil to one fixed matrix of its component (Lemma 1.4). The new cover has $\widehat R\le R\,2^{S_{j^*}}$ and, if more than one component remains, $\gamma\le10\widehat R\,2^{-\varrho_{j^*+1}/16}<10R\,2^{S_{j^*}}2^{-S_{j^*}-\Lambda/16}=\frac14$. Theorem 4.1: $\mathrm{cap}\le\frac43R\,2^{S_{j^*}}\gamma_0^m\le\frac43 2^{0.109m-2-0.1097m}\le\frac13$. $\square$

**The loss per scale, exactly.** In Theorem 4.3 a *scale* is a merge level of single-linkage clustering of the $K$ matrices; there are at most $K-1$. Passing a scale without a gap multiplies the exponent that must stay below $0.109m$ by $17=16+1$: $16$ is the reciprocal of the exponent in Lemma 2.1 and $1$ is the rehoming cost $2^{d_\Delta}$ of Lemma 1.4. Independently of $K$, at most $\log_{17}\big(0.109m/\log_2(40R)\big)$ consecutive gapless scales fit below $0.109m$, so for $R=2^{c'm}$ the method tolerates about $J(c')=\log_{17}(0.109/c')$ gapless scales, a number that depends on $c'$ only and tends to infinity as $c'\to0$. There is no factor $\log m$; what is lost is that $c'$ must decrease like $17^{-K}$ with the number $K$ of gapless scales. With the best exponent that Lemma 2.1 can have (between $0.066$ and $0.143$, Remark (ii) there) the factor $17$ becomes a number between $8$ and $16.2$; Proposition 2.4 allows $3$ at best, and reaching it needs a majorant other than $\sum_hN_h$.

## 5. What is left: exponentially many pencils without gaps

Theorems 4.1 and 4.3 do **not** give TE for all full-support families. A general family of $R=2^{c'm}$ members can have $2^{c'm}$ distinct matrices with gapless single-linkage scales from $O(1)$ to $m$, and then neither a gap (Corollary 4.2(2)), nor the growth condition (4.2(3)), nor the bound on the number of scales (Theorem 4.3) is available.

**The smallest uncovered configurations.**
1. *Two pencils.* PROVED (as a statement about the two theorems): they are covered if $d_{12}\ge16\log_2(20R)$ (Corollary 4.2(1)) or if $d_{12}+\log_2R\le0.1097m-3$ (one ball, Theorem 3.2), and both conditions fail only if $17\log_2R>0.1097m-73$. So for two pencils of size $2^{c'm}$ the uncovered range is $c'\in(0.0064,0.1097)$, $d_{12}\in(0.1097m-c'm,\ 16c'm)$. Part of it is covered by other means: when $b_1=0$, line 10's Theorem 3.1(2) gives TE in sup norm for $d_{12}+\log_2R<0.415m$.
2. *A geometric chain.* HEURISTIC. Pencils $b_0,\dots,b_J$ of $2^{c'm}$ elements each with $d_\Delta(b_j,b_{j'})$ about $q^{\max(j,j')}\varrho_0$, $1<q\le17$, $\varrho_0\le16c'm$, $q^J\varrho_0\ge0.11m$: in the single-linkage construction of Theorem 4.3 every threshold either merges a ball whose hull is too large for the next pencil or exceeds $0.11m$. I did not prove that no other pencil cover satisfies the Schur condition; rehoming to a matrix outside the list saves at most a factor $2$ in the exponent, since one of two rehomed pencils moves by at least half their distance.

**Why the hull factor is not an artefact.** Rehoming costs $2^{d_\Delta}$ because pencils at distance $\varrho$ with $2^{\varrho}$ elements can intersect (Proposition 2.4): for such pencils no angle bound exists, and they must be treated as one object. The method has two regimes per pair, *merge* (cost $2^{\varrho}$ in $\widehat R$) and *separate* (gain $2^{-\varrho/16}$ per pair of elements), and a chain with ratio below $17$ keeps every scale in the window where neither is cheap.

**Question FB (frame bound; card S41748). OPEN.** Is there $C=2^{o(m)}$ such that for every family $X$ of at most $2^{c'm}$ full-support stabilizer functions
$$P_{\mathrm{span}X}\ \le\ C\sum_{h\in X}N_h\ ?$$
Equivalently: is $\|w\|^2\le C\sum_{h\in X}\|T_\rho(\bar hw)\|^2$ for all $w\in\mathrm{span}\,X$ (a lower frame bound on $\mathrm{span}X$ for the $3^m|X|$ stabilizer functions $h\,e_\beta$, $\beta\in\{0,\pm1\}^m$). By Lemma 3.1, FB gives $\mathrm{cap}_{\mathrm{span}X}(\tau_m)\le C|X|\gamma_0^m$, hence TE at constant error for all full-support families with $c'<0.1097$. PROVED cases: one pencil with $C=1$ (Lemma 1.3); pencil covers satisfying the Schur condition with $C=(1-\gamma)^{-1}$ and the rehomed cover in place of $X$ (next proposition). FB with $C=1$ is false in general only in the trivial sense that the right side must be allowed a constant: for $X=\{1,i^{|x|^2}\}$, whose span contains the parity character $\chi_{\mathbf 1}$, one computes $\langle\chi_{\mathbf 1},(N_1+N_{i^{|x|^2}})\chi_{\mathbf 1}\rangle/2^m=2^{-m}+\frac12+2^{-m-1}$, so $C\ge2-o(1)$. I have no example forcing $C$ to grow with $m$. HEURISTIC that FB is as hard as TE for full-support families.

**Proposition 5.1 (majorants compose along a tree). PROVED.** Let $V_1,V_2$ be subspaces with $P_{V_j}\le C_jB_j$ ($B_j\ge0$) and $\theta:=(C_1C_2)^{1/2}\|B_1^{1/2}B_2^{1/2}\|<1$. Then
$$P_{V_1+V_2}\ \le\ \frac{\max(C_1,C_2)}{1-\theta}\,(B_1+B_2).$$
So along any binary tree of merges with $\sum_v\theta_v\le\frac12$, the root satisfies FB with $C\le\prod_v(1-\theta_v)^{-1}\le e^{2\sum\theta_v}\le e$.

*Proof.* As in Theorem 2.2, $\|P_{V_1}P_{V_2}\|\le\theta$. For $v=v_1+v_2$, $v_j\in V_j$: $\|v\|^2\ge(1-\theta)(\|v_1\|^2+\|v_2\|^2)$. Let $G=P_{V_1}+P_{V_2}$ and $u\in V_1+V_2$. Write $Gu=v_1+v_2$ with $v_j=P_{V_j}u$; then $\langle u,Gu\rangle=\|v_1\|^2+\|v_2\|^2\le(1-\theta)^{-1}\|Gu\|^2$, that is $G^2\ge(1-\theta)G$ on $V_1+V_2$, which $G$ leaves invariant and on which it is injective (if $Gu=0$ then $P_{V_j}u=0$, so $u\perp V_1+V_2$). Hence $G\ge(1-\theta)I$ on $V_1+V_2$ and, $G$ vanishing on the orthogonal complement, $P_{V_1+V_2}\le(1-\theta)^{-1}G\le(1-\theta)^{-1}(C_1B_1+C_2B_2)$. $\square$

Proposition 5.1 is the chain decomposition asked for in the brief: the loss per merge is the factor $(1-\theta_v)^{-1}$, with no logarithm, and the cosines $\theta_v$ are computed from the original elements, $\theta_v^2\le C_1C_2\sum_{h\in X_1,h'\in X_2}100\cdot2^{-d(h,h')/8}$, without rehoming. It does not go beyond Theorem 4.1, because the first merges of a gapless family already have $\theta_v\ge1$: the leaves must be pencils, and two pencils closer than $16\log_2R$ can only be merged by rehoming. What it shows is where the problem sits: **FB for two pencils at $d_\Delta$-distance $\varrho$ with $2^{\varrho/16}\le R\le2^{\varrho}$, with $B_1+B_2$ built from the original elements.** If this intermediate regime had a majorant with $C=O(1)$ and no rehoming, Proposition 5.1 would propagate it up every tree whose merges above the leaves are separated, and the factor $17$ per scale would disappear. OPEN.

**Barrier for the present majorant. PROVED.** (i) $\|N_h^{1/2}N_{h'}^{1/2}\|\ge|\langle h,h'\rangle|/2^m$, because $N_h^{1/2}h=h$; this is $2^{-d(h,h')/2}$ when the overlap is nonzero. So if all overlaps between two pencils of size $R$ at mutual distances $d$ are nonzero, the sum in Theorem 2.2 is at least $R^22^{-d}$ and certifies nothing for $d<2\log_2R$. (ii) Any bound $\|T_\rho D_\sigma T_\rho\|\le C2^{-\alpha d}$ valid for all $\sigma$ with $\mathrm{rank}M_\sigma=d$ has $\alpha\le0.143$ (the product twist $\sigma=e_a$, $a$ odd on $d$ coordinates, has norm exactly $0.9057^d$, by the check after Lemma 2.1). So Theorem 2.2 with a uniform lemma is confined to $d>3.5\log_2R$ whatever the proof of the lemma. The intermediate regime needs a cancellation between different pairs $(h,h')$ that a sum of norms cannot see.

## 6. Small cases checked by hand

- Lemma 1.2 and Lemma 1.3 at $m=1$: $A_{\Omega_a}=\frac14\begin{pmatrix}3&i^{-a}\\i^a&3\end{pmatrix}$; $\{(1,1),(1,i)\}$ gives $N+N'\ge1.14\,I\ge P=I$.
- Lemma 2.1 at $m=1$: $\|T_\rho D_{(1,i)}T_\rho\|=0.9057$, $\|T_\rho D_{(1,-1)}T_\rho\|=\rho$.
- Theorem 2.2 at $m=1$: $V_1=V_2=\mathbb C(1,1)$ twisted by $(1,i)$: $\|P_{V_1}D_{s^0}P_{V_2}\|=|1+i|/2=0.707\le0.9057$.
- Proposition 2.4 at $m=2$: $(-1)^{x_1x_2}=\frac{1-i}2i^{|x|}+\frac{1+i}2i^{-|x|}$ at all four points.
- Lemma 3.1 at $m=1$ ($0.9268$ and $0.573$) and $m=2$ for the edge ($\xi_{\{1\}}=0$, $\xi_{\{1,2\}}=\frac12$, value $0.594$).
- Theorem 3.2 at $m=1$: $\mathrm{cap}_{\mathbb C(1,1)}(\tau_1)=|1+\zeta|^2/4=\cos^2\frac\pi8=0.854\le\gamma_0$.
- Question FB example, any $m$: $X=\{1,\phi\}$, $\phi=i^{|x|^2}$ ($1$ on even weight, $i$ on odd): $\phi=\frac{1+i}2+\frac{1-i}2\chi_{\mathbf 1}$, so $\chi_{\mathbf 1}\in\mathrm{span}X$; $\langle\chi_{\mathbf 1},T_{1/2}\chi_{\mathbf 1}\rangle=2^{-m}\cdot2^m$; $\bar\phi\chi_{\mathbf 1}=\phi$ and $2^{-m}\|T_\rho\phi\|^2=\frac12+\frac122^{-m}$.

Theorems 4.1 and 4.3 and Corollary 4.2 are asymptotic and were not tested on small cases; their proofs use only Theorem 2.2, Theorem 3.2, the Schur test and line 21's Proposition 6.1.

## Hand-back

### PROVED (complete proofs in this file; nothing refereed; no use of $c_T$; no 2-adic depth)

- Lemma 1.1 (kill majorant $P_U\le A_{\Lambda^c}$), Lemma 1.2 ($A_{\Omega_a}=D_{e_a}T_{1/2}D_{e_a}^*$), **Lemma 1.3** (pencil majorant $P_{\mathrm{span}\mathcal H}\le\sum_hN_h$, any conditioning), Lemma 1.4 (a function at $d_\Delta$-distance $r$ from $b^0$ lies in the span of $2^r$ elements with matrix $b^0$; restates line 21, Lemma 1.3).
- **Lemma 2.1**: $\|T_\rho D_\sigma T_\rho\|\le10\cdot2^{-\mathrm{rank}(M_\sigma)/16}$, $\rho=2^{-1/2}$; exponent linear in the rank, no logarithm.
- **Theorem 2.2, Corollary 2.3 (Question AN, yes)**: $\|P_{U_1}D_{s^0}P_{U_2}\|\le10\cdot2^r\sqrt{R_1R_2}\,2^{-\mathrm{rk}_\Delta(s^0)/16}$ for spans of $R_j$ full-support functions of $\mathrm{rk}_\Delta\le r$ and any full-support $s^0$. Proposition 2.4: the bound fails for $R_1R_2\ge2^{\mathrm{rk}_\Delta(s^0)}$.
- Lemma 3.1, **Theorem 3.2**: $2^{-m}\|T_\rho(s\tau_m)\|^2\le\gamma_0^m$ for all full-support $s$, with the exact expansion over the sets $S$ with $(b\mathbf 1_S)_{S^c}=0$; a pencil captures at most $|\mathcal H|\gamma_0^m$ of $\tau_m$, $\gamma_0=2^{-0.1097}$; a $d_\Delta$-ball of radius $r$ around any centre at most $R2^r\gamma_0^m$.
- **Theorem 4.1** (several pencils under the weighted Schur condition), Corollary 4.2 ($d_\Delta$-codes, gap families, growth condition with all scales present), **Theorem 4.3** ($K$ pencils at arbitrary distances when $17^{K-1}\log_2(40R)+\log_2R\le0.109m-2$; two clusters with any centre for $R\le2^{0.006m}$).
- Proposition 5.1 (majorants compose along a merge tree with factor $(1-\theta)^{-1}$) and the barrier for sums of pairwise norms ($d>2\log_2R$ with nonzero overlaps; uniform exponent at most $0.143$).

Checked by hand: the items of Section 6 ($m=1$, $m=2$). A referee should redo: the operator inequality of Lemma 1.1 and its use with $1_{\bigcup\Omega}\le\sum1_\Omega$; the block decomposition and the information-set count in Lemma 2.1 and the constant $10$; the chain of inequalities in Theorem 2.2; the modulus of $\xi_S$ in Lemma 3.1; the spanning-tree step of Theorem 4.3.

Novelty: checked only against lines 10 and 21 of this round (the trace bound, Theorem 3.2 and Theorem 4.2 of line 21 are superseded in the stated ranges). Not checked against the literature or the ledger; the capture bound for product states with factors $(1,i^a)$ in particular may be known.

### OPEN

- TE for all full-support families: exponentially many pencils with gapless scales.
- Question FB: $P_{\mathrm{span}X}\le C\sum_{h\in X}N_h$ with $C=2^{o(m)}$ for every full-support family; first for two pencils of size $R$ at $d_\Delta$-distance $\varrho$ with $2^{\varrho/16}\le R\le2^{\varrho}$.
- The best exponent in Lemma 2.1 (between $0.066$ and $0.143$).
- Whether the hull factor $2^r$ in Corollary 2.3 is needed for the angle (it is needed for intersection only when $R2^r\ge2^{\mathrm{rk}_\Delta(s^0)}$).

### Proposed cards

| id | kind | claim | uses |
|---|---|---|---|
| S41740 | lemma | For full-support stabilizer functions with a common quadratic part: $P_{\mathrm{span}\mathcal H}\le\sum_{h\in\mathcal H}D_hT_{1/2}D_h^*$ | S41720 |
| S41741 | lemma | $\|T_\rho D_\sigma T_\rho\|\le10\cdot2^{-\mathrm{rank}(M_\sigma)/16}$ for $\rho=2^{-1/2}$ and $\sigma$ full-support stabilizer | S41720 |
| S41742 | theorem | Pencils with matrices $b_1,b_2$: $\|P_{V_1}P_{V_2}\|\le10\sqrt{|\mathcal H_1||\mathcal H_2|}\,2^{-d_\Delta(b_1,b_2)/16}$ | S41740, S41741 |
| S41743 | corollary | Answer to S41729: $\|P_{U_1}D_{s^0}P_{U_2}\|\le10\cdot2^r\sqrt{R_1R_2}\,2^{-\mathrm{rk}_\Delta(s^0)/16}$; fails for $R_1R_2\ge2^{\mathrm{rk}_\Delta(s^0)}$ | S41742 |
| S41744 | lemma | $2^{-m}\|T_\rho(s\tau_m)\|^2\le(\frac34+\frac1{4\sqrt2})^m$ for every full-support stabilizer $s$ | S41720 |
| S41745 | theorem | A pencil captures at most $|\mathcal H|\gamma_0^m$ of $\tau_m$ in $\ell_2$; a $d_\Delta$-ball of radius $r$ at most $R2^r\gamma_0^m$ | S41740, S41744 |
| S41746 | theorem | Pencils with $\max_k\sum_{k'\ne k}10|\mathcal H_{k'}|2^{-d_{kk'}/16}=\gamma<1$ capture at most $(1-\gamma)^{-1}\widehat R\gamma_0^m$; codes, gap families, growth condition | S41742, S41745, S41728 |
| S41747 | theorem | $K$ pencils of total size $R$ at arbitrary distances: capture at most $\frac13$ when $17^{K-1}\log_2(40R)+\log_2R\le0.109m-2$; settles S41730 for $R\le2^{0.006m}$ | S41746 |
| S41748 | question | FB: is $P_{\mathrm{span}X}\le2^{o(m)}\sum_{h\in X}N_h$ for all full-support families of size $2^{c'm}$ | S41740 |

Ids S41749 to S41759 unused. S41720, S41728, S41729, S41730 are line 21's proposed cards (not yet in the ledger).

### Attempts

- 2026-11-26 `attacks/round64-spectral-point/40-two-clusters.md` **partial**: operator form of exact kills ($P_U\le4^{-m}\sum_{\beta\notin\Lambda}|e_\beta\rangle\langle e_\beta|$, equal to a conjugate of $T_{1/2}$ per linear phase) with a level cut for $T_\rho D_\sigma T_\rho$: proves Question AN, $\|P_{U_1}D_{s^0}P_{U_2}\|\le10\cdot2^r\sqrt{R_1R_2}2^{-\mathrm{rk}_\Delta(s^0)/16}$; needs $R2^r<2^{\mathrm{rk}_\Delta(s^0)/16}$.
- 2026-11-26 `attacks/round64-spectral-point/40-two-clusters.md` **partial**: noise stability of $s\tau_m$ at parameter $\frac12$ in place of the fourth moment $\mathcal E_b$: capture of $\tau_m$ by a pencil at most $|\mathcal H|2^{-0.1097m}$ for every centre.
- 2026-11-26 `attacks/round64-spectral-point/40-two-clusters.md` **partial**: weighted Schur test (weights $|\mathcal H_k|^{1/2}$) in place of Gershgorin: TE at constant error for pencil covers with $\sum_{k'\ne k}|\mathcal H_{k'}|2^{-d_{kk'}/16}\le\frac1{20}$, including gapless families of bounded growth; no loss per scale.
- 2026-11-26 `attacks/round64-spectral-point/40-two-clusters.md` **partial**: single-linkage thresholds on the spanning tree of the matrices: $K$ pencils at arbitrary distances for $\log_2R\le0.109m/17^{K-1}$; loss a factor $17$ per gapless scale, fails for exponentially many pencils.
- 2026-11-26 `attacks/round64-spectral-point/40-two-clusters.md` **reduced**: composition of majorants along a merge tree (factor $(1-\theta)^{-1}$ per merge): the general full-support case reduces to Question FB for two pencils of size $R$ at distance $\varrho$ with $2^{\varrho/16}\le R\le2^{\varrho}$.
- 2026-11-26 `attacks/round64-spectral-point/40-two-clusters.md` **barrier**: sums of pairwise norms $\|N_h^{1/2}N_{h'}^{1/2}\|$: each is at least $2^{-d/2}$ when the overlap is nonzero and the uniform exponent is at most $0.143$, so pair-by-pair estimates cannot separate pencils at distance below $2\log_2R$ (uniformly: $3.5\log_2R$), and pencils of size $2^{\varrho}$ at distance $\varrho$ can intersect.
- 2026-11-26 `attacks/round64-spectral-point/40-two-clusters.md` **stalled**: counterexample to AN or a near miss: none in the regime $R2^r<2^{\mathrm{rk}_\Delta(s^0)/16}$ (AN is proved there); beyond it only intersections of spans, which give no combination close to $\tau_m$.
