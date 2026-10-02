# Route 30: the radical window (W)

**Status (2026-09-27): DONE; see Hand-back.**
- (W) is removed as a gap problem (Proved, Thm 2.1).
- The residual collapses to one conditioning number, needed only at exponential tolerance (Conj 5.1, open).
- The shell-pigeonhole route (task item 1) is Refuted as a method (§4).

Labels: **Proved** (full proof here, or a one-line reduction to a refereed lemma), **Sketch**, **Conjecture**, **Refuted**.

Notation as in `21-wild-charge.md` and `25-crossframe.md`:
- $N=\binom nk$, $\Lambda=\Lambda_k$, $D(d)=\binom d{\le k}$, $F=\rho_k/N$.
- $u=N^{-1/2}\mathbf 1_\Lambda$. A **sub-target** is $N^{-1/2}\sigma\mathbf 1_{\Lambda'}$ with $\Lambda'\subseteq\Lambda$, $\lvert\sigma\rvert\le1$.
- Pieces are $\tau_j=2^{-m_j/2}\omega_j\mathbf 1_{A_j}$.
- For a subspace $V$ and a vector $w$, $\mathrm{cap}(V;w)=\lVert P_Vw\rVert^2$.
- For a global stabilizer frame $Q$, $R_Q(\tau)$ is the $Q$-radical and $\rho_Q(\tau)=\dim R_Q(\tau)$.
- $\mathrm{cost}$ is 10 Thm 1.4's Fourier cost $\sum_tD(r_t)2^{-r_t}$.

## 0. Verdict

1. **The window is an artefact of Friedrichs bookkeeping.** Every earlier hybrid theorem (10 Thm 3.3, 21 Thm 3.1/3.3, 25 Thm 4.1/6.1) pays the angle between classes as a factor $1/(1-\cos)$. That forces $\cos\le1-\Omega(1)$, hence a radical gap of $2\log_2M$ between wild radicals and tame blocks, and a dimension gap between low pieces and tame blocks.
2. **Exact orthogonal peeling (Proved, Lemma 1.2 + Thm 2.1).** Two changes remove the window:
   - peel the bad (wild, window, crowded, anything) pieces off $Z_0=L^2(U)+\mathrm{span}(\text{tame})$ *orthogonally*;
   - split the target along $U$, so that the peeled numerator never sees the coverage mass.

   Then capture adds **exactly** across the interface. The only multiplicative factors are two conditioning numbers:
   - $\lambda_0$: the tame span restricted to $U^c$;
   - $\lambda^\perp$: the bad span restricted to $U^c$, modulo the restricted tame span.

   Both factors multiply only **exponentially small** quantities: Fourier costs $\le MD(s)2^{-s}$ and high-piece charges $\le D(T)^22^{-T}/N$. So $\lambda_0,\lambda^\perp\ge2^{-X}$ with $X\approx T/2$ suffices, instead of $1-\cos\ge\Omega(1)$.
3. **Consequences.**
   - (a) No radical gap and no dimension gap is needed. Pieces with radical in $[r_\ast,r_\ast+O(\log M))$ are simply declared tame or bad. **(W) as defined in 21 §5.2 disappears.**
   - (b) Crowding (K), (K$'$) contact, and 25's (C1)/(C2) rows also enter only through $\lambda^\perp$ / $\lambda_0$ at exponential tolerance.
   - (c) Thm 2.1 contains 21 Thm 3.3 / Cor 3.3' ($\lambda^\perp\ge(1-\kappa^2)(1-\beta-\gamma)$, Prop 3.1). It also closes families where 21 Thm 3.1 fails at every threshold in the frame $Q=1$ (the radical ladder, §3.3). With several frames it contains 25 Thm 4.1 (Prop 3.2).
   - (d) The spatial part of $\lambda^\perp$ is exactly 04 Cor 5.2's shell restriction: $\lambda^\perp=\inf_a\mathrm{dist}(\mathbf 1_{U^c}Ba,\mathbf 1_{U^c}E_{\rm t})^2/\lVert a\rVert^2$ (Lemma 2.3). This is the requested "radical-shell Cor 5.2": tame radical shells add with zero loss (one Fourier multiplier), and the spatial shell $U^c$ is peeled exactly.
4. **What is not proved.** A lower bound $\lambda^\perp\ge2^{-X}$ for all families (Conjecture 5.1, the Peeled-Conditioning Conjecture, PCC). The (W)/(K)/(C1)/(C2) residuals are all instances of "PCC fails". PCC is target-free, but the fattening reductions behind BG-hardness produce tame families, so no hardness transfer is known (Sketch, §5).
5. **The shell-pigeonhole route (item 1) cannot work as posed (Refuted as a method, §4).**
   - There are $K=O(n/\log M)\ll M$ candidate shells, so no empty shell is forced.
   - The union-bound cross term $\beta^2$ of 21 Thm 3.1 is **additive over disjoint copies**. For $P$ orthogonal copies of one straddling pair it grows like $P$ (exact coset union) or $P^2$ (union bound), while the true $\lambda^\perp=\tfrac34$ is unchanged.
   - Shell-by-shell peeling compounds multiplicatively (§4.3).

   The single joint peel (Thm 2.1) is the additive replacement.
6. **Best exponent.** Unconditionally, unchanged. On the new class (Thm 2.1, Cor 2.2), $a=1+o(1)$ and $\chi_\delta=\Omega_k(n^k/T^k)$, superquadratic for $T\le n^{1-2/k-\epsilon}$. The class requires only conditioning $\ge2^{-cT}$, i.e. $2^{-n^{1/3-\epsilon}}$ at $k=3$ and $2^{-n^{3/5-\epsilon}}$ at $k=5$.

## 1. Two exact lemmas

**Lemma 1.1 (sum of subspaces with a conditioning number). Proved.** Let $E_1,\dots,E_p$ be subspaces, $E=E_1+\dots+E_p$, and
$$\lambda_{\rm cl}:=\inf\Big\{\frac{\lVert\sum_ie_i\rVert^2}{\sum_i\lVert e_i\rVert^2}\Big\}\in[0,1],$$
the infimum over all tuples $e_i\in E_i$, not all zero. If $\lambda_{\rm cl}>0$, then for every vector $f$
$$\lVert P_Ef\rVert^2\ \le\ \frac1{\lambda_{\rm cl}}\sum_i\lVert P_{E_i}f\rVert^2 .$$
*Proof.* Write $P_Ef=\sum_ie_i$ with $e_i\in E_i$. Then
$$\lVert P_Ef\rVert^2=\langle\textstyle\sum_ie_i,f\rangle=\sum_i\langle e_i,P_{E_i}f\rangle\le\Big(\sum_i\lVert e_i\rVert^2\Big)^{1/2}\Big(\sum_i\lVert P_{E_i}f\rVert^2\Big)^{1/2}\le\frac{\lVert P_Ef\rVert}{\sqrt{\lambda_{\rm cl}}}\Big(\sum_i\lVert P_{E_i}f\rVert^2\Big)^{1/2}.$$
Divide by $\lVert P_Ef\rVert$. $\square$

*Remarks.*
- 21 Lemma 1.1's first display gives $\lambda_{\rm cl}\ge1-\lVert B\rVert$ for any cosine matrix $B$. So Lemma 1.1 contains the Gershgorin form.
- Lemma 1.1 does not need $\lVert B\rVert<1$. It needs only $\lambda_{\rm cl}>0$, and it pays $1/\lambda_{\rm cl}$ **multiplicatively on the captures $\lVert P_{E_i}f\rVert^2$ only**. When those captures are exponentially small, $\lambda_{\rm cl}$ may be exponentially small too.

**Lemma 1.2 (orthogonal peeling). Proved.** Let $Z_0$ be a subspace, and $B'=(b_1,\dots,b_q)$ any vectors. Put $b_i^\perp=P_{Z_0^\perp}b_i$, $G^\perp=(\langle b^\perp_i,b^\perp_{i'}\rangle)$ and $\lambda^\perp=\lambda_{\min}(G^\perp)$. Then for every vector $w$
$$\mathrm{cap}\big(Z_0+\mathrm{span}B';\,w\big)\ =\ \mathrm{cap}(Z_0;w)+\mathrm{cap}(W;w)\ \le\ \mathrm{cap}(Z_0;w)+\frac1{\lambda^\perp}\sum_{i=1}^q\Big(\lvert\langle b_i,w\rangle\rvert+\sqrt{\mathrm{cap}(Z_0;w)}\Big)^2,$$
where $W=\mathrm{span}\{b_i^\perp\}$.
*Proof.*
- $Z_0+\mathrm{span}B'=Z_0\oplus W$ is an orthogonal direct sum, since $b_i=P_{Z_0}b_i+b_i^\perp$. Projections onto orthogonal summands add, which gives the identity.
- Every element of $W$ is $\sum_ia_ib_i^\perp$. Its inner product with $w$ is $\sum_i\bar a_i\langle b_i,P_{Z_0^\perp}w\rangle$. Its squared norm is $a^\ast G^\perp a\ge\lambda^\perp\lVert a\rVert^2$. By Cauchy–Schwarz, $\mathrm{cap}(W;w)\le\sum_i\lvert\langle b_i,P_{Z_0^\perp}w\rangle\rvert^2/\lambda^\perp$.
- Finally $\lvert\langle b_i,P_{Z_0^\perp}w\rangle\rvert=\lvert\langle b_i,w\rangle-\langle b_i,P_{Z_0}w\rangle\rvert\le\lvert\langle b_i,w\rangle\rvert+\lVert b_i\rVert\,\lVert P_{Z_0}w\rVert$. Here $\lVert b_i\rVert=1$ for unit $b_i$. $\square$

If the $b_i^\perp$ are linearly dependent, delete members until the remaining $b_i^\perp$ form a basis of $W$. This does not change $Z_0+\mathrm{span}B'$, because a dependent $b_i$ lies in $Z_0$ plus the span of the others. So $\lambda^\perp$ is always evaluated on a family whose peeled images are independent.

**Why this is the right tool for (W).** Lemma 1.2 is the spectral dichotomy of route 23 Thm 2.1 in its sharpest form: a Gram–Schmidt step between two blocks. Compare 21 Lemma 1.1 / Thm 3.1, which need
$$\sup\{\lvert\langle z,b\rangle\rvert:z\in Z_0,\ b\in\mathrm{span}B',\text{ unit}\}\le1-\Omega(1).$$
Lemma 1.2 needs nothing of the sort. The angle enters only through $\lambda^\perp\ge\lambda_{\min}(G_{B'})\sin^2\angle(\mathrm{span}B',Z_0)$ (minimal angle), and it multiplies only
- the charges $\lvert\langle b_i,w\rangle\rvert^2$, and
- the capture $\mathrm{cap}(Z_0;w)$.

Both are exponentially small in the regime of interest, once $w$ is chosen correctly (§2: the target restricted to $U^c$).

## 2. The window-free capture theorem

**Setting.** Fix $\eta\in(0,1]$ and partition the pieces as $L\sqcup H_{\rm lo}\sqcup H_{\rm t}\sqcup H_{\rm b}$:
- $L$: private fraction $\pi_j\ge\eta$ relative to all other pieces (03 §0);
- $H_{\rm lo}$: arbitrary. Let $U$ be a union of flats containing all their supports;
- $H_{\rm t}$: split into **tame classes** $C_1,\dots,C_p$. Class $C_i$ has a global stabilizer frame $Q_i$ with $\bar Q_i\,\mathrm{span}(C_i)\subseteq\hat F_{S_i}$, where $S_i$ is a union of cosets $\xi+R^\perp$ of blocks $R$. Put $E_i=\mathrm{span}(C_i)$, $E_{\rm t}=\sum_iE_i$ and $\mathrm{cost}_i=\sum_{\text{blocks of }C_i}D(\dim R)2^{-\dim R}$. With one global frame $Q$, $p=1$ and the blocks are the $Q$-radicals.
- $H_{\rm b}$: **all other pieces, with no condition except $\dim A_j>T$.** Any radical (window included), any crowding, any contact with $H_{\rm lo}$ or $H_{\rm t}$.

Define:
- $Z_0=L^2(U)+E_{\rm t}$;
- $\lambda_0=\inf\{\lVert\mathbf 1_{U^c}e\rVert^2/\nu(e):\ e\in E_{\rm t},\ \mathbf 1_{U^c}e\ne0\}$, where $\nu(e)=\inf\{\sum_i\lVert e_i\rVert^2:\ e_i\in E_i,\ \sum_ie_i-e\in L^2(U)\}$. The slack "modulo $L^2(U)$" makes $\lambda_0$ insensitive to $E_{\rm t}\cap L^2(U)$. Any lower bound of the form $\lVert\mathbf 1_{U^c}\sum e_i\rVert^2\ge\lambda\sum\lVert e_i\rVert^2$ for all tuples gives $\lambda_0\ge\lambda$;
- $B'$: any family of unit vectors with $\mathrm{span}(H_{\rm b})\subseteq Z_0+\mathrm{span}B'$ (for example $B'=H_{\rm b}$), such that $\lvert\langle b,u''\rangle\rvert^2\le\varphi$ for every $b\in B'$ and every sub-target $u''$ vanishing on $U$;
- $\lambda^\perp=\lambda_{\min}$ of the Gram matrix of $P_{Z_0^\perp}B'$ (after the reduction in Lemma 1.2).

**Theorem 2.1 (window-free hybrid). Proved.** With $M_L=\lvert L\rvert$ and $C_0=\sum_i\mathrm{cost}_i$,
$$\sqrt{\mathrm{cap}}\ \le\ \sqrt{\frac{\lvert\Lambda\cap U\rvert}N}+\sqrt{\frac{M_LF}\eta}+\Big(1+\sqrt{\frac{M_L}\eta}\Big)\sqrt{\Psi},\qquad \Psi=\frac{C_0}{\lambda_0}+\frac{\lvert B'\rvert}{\lambda^\perp}\Big(\sqrt\varphi+\sqrt{\frac{C_0}{\lambda_0}}\Big)^2 .$$
For $B'=H_{\rm b}$ one may take $\varphi=\max_{j\in H_{\rm b}}D(m_j)^22^{-m_j}/N\le D(T)^22^{-T}/N$ when $T\ge T_0(k)$ (21 Lemma 1.2; $d\mapsto D(d)^22^{-d}$ is decreasing for $d\ge T_0(k)$).

*Proof.*
1. **Private part.** Let $v=\sum_jc_j\tau_j$ and $v=v_L+y$, with $y$ the sum over $H_{\rm lo}\cup H_{\rm t}\cup H_{\rm b}$. By 03 Lemma 2.1 (refereed), $\sum_{j\in L}\lvert c_j\rvert\le\sqrt{M_L/\eta}\,\lVert v\rVert$. Hence $\lVert v_L\rVert\le\sqrt{M_L/\eta}\,\lVert v\rVert$ and $\lVert y\rVert\le(1+\sqrt{M_L/\eta})\lVert v\rVert$.
2. **Target split.** Put $u''=\Pi_{U^c}u=N^{-1/2}\mathbf 1_{\Lambda\setminus U}$, a sub-target vanishing on $U$. Then
$$\langle v,u\rangle=\langle v,\Pi_Uu\rangle+\langle v_L,u''\rangle+\langle y,u''\rangle .$$
   - $\lvert\langle v,\Pi_Uu\rangle\rvert\le\lVert v\rVert\sqrt{\lvert\Lambda\cap U\rvert/N}$.
   - $\lvert\langle v_L,u''\rangle\rvert\le\sum_L\lvert c_j\rvert\,2^{-m_j/2}\lvert A_j\cap\Lambda\rvert N^{-1/2}\le\sqrt{M_LF/\eta}\,\lVert v\rVert$, by the definition of $\rho_k$.
3. **The tame-plus-low space against $u''$.** $Z_0=L^2(U)\oplus\mathbf 1_{U^c}E_{\rm t}$ orthogonally, and $u''\perp L^2(U)$. So
$$\mathrm{cap}(Z_0;u'')=\sup_{e\in E_{\rm t},\,\mathbf 1_{U^c}e\ne0}\frac{\lvert\langle\mathbf 1_{U^c}e,u''\rangle\rvert^2}{\lVert\mathbf 1_{U^c}e\rVert^2}=\sup\frac{\lvert\langle e,u''\rangle\rvert^2}{\lVert\mathbf 1_{U^c}e\rVert^2}.$$
   Pick $e_i\in E_i$ with $\sum_ie_i-e\in L^2(U)$ and $\sum\lVert e_i\rVert^2\le(1+o(1))\nu(e)$. Since $u''$ vanishes on $U$, $\langle e,u''\rangle=\langle\sum_ie_i,u''\rangle$. By 10 Thm 1.4 in frame $Q_i$ (verified; valid for sub-targets), $\lvert\langle e_i,u''\rangle\rvert\le\lVert e_i\rVert\sqrt{\mathrm{cost}_i}$. By Cauchy–Schwarz, $\lvert\langle e,u''\rangle\rvert^2\le C_0\sum\lVert e_i\rVert^2\le(1+o(1))C_0\lVert\mathbf 1_{U^c}e\rVert^2/\lambda_0$. Hence $\mathrm{cap}(Z_0;u'')\le C_0/\lambda_0$.
4. **Peeling.** $y\in\mathrm{span}(H_{\rm lo})+E_{\rm t}+\mathrm{span}(H_{\rm b})\subseteq Z_0+\mathrm{span}B'$. By Lemma 1.2 with $w=u''$ and step 3, $\mathrm{cap}(Z_0+\mathrm{span}B';u'')\le\Psi$. So $\lvert\langle y,u''\rangle\rvert\le\lVert y\rVert\sqrt\Psi\le(1+\sqrt{M_L/\eta})\lVert v\rVert\sqrt\Psi$.
5. Add the three bounds, divide by $\lVert v\rVert$ and take the supremum over $v$. $\square$

**The two points that make this window-free.**
- (i) In step 3 the low space $L^2(U)$ contributes **nothing**, since $u''$ vanishes on $U$. The angle between $L^2(U)$ and $E_{\rm t}$ enters only as $1/\lambda_0$, which multiplies $C_0$. 10 Thm 3.3 paid the same angle as $1/(1-\theta)$ on the whole vector norm. That is where the dimension gap $T\to T+2\log_2M$ came from.
- (ii) In step 4 the bad pieces never need to be nearly orthogonal to $Z_0$. The angle enters as $1/\lambda^\perp$, multiplying $\varphi$ and $C_0/\lambda_0$. 21 Thm 3.1 paid it as $1/(1-\beta-\gamma)$ on the norm. That is where the radical gap $r_\ast\to r_\ast+2\log_2M+4$ came from (the window (W)), and also the uncrowdedness requirement (K).

**Lemma 2.3 ($\lambda^\perp$ is a spatial-shell quantity). Proved.** For every vector $f$,
$$\mathrm{dist}(f,Z_0)=\mathrm{dist}(\mathbf 1_{U^c}f,\ \mathbf 1_{U^c}E_{\rm t}).$$
Hence
$$\lambda^\perp=\inf_{a\ne0}\frac{\mathrm{dist}\big(\mathbf 1_{U^c}\sum_ba_bb,\ \mathbf 1_{U^c}E_{\rm t}\big)^2}{\lVert a\rVert^2},$$
and $\lambda_0$ is by definition a ratio of $U^c$-restricted norms to class norms.
*Proof.* $\inf_{x\in L^2(U),e\in E_{\rm t}}\lVert f-e-x\rVert^2=\inf_e\lVert\mathbf 1_{U^c}(f-e)\rVert^2$, since the optimal $x$ is $\mathbf 1_U(f-e)$. $\square$

So both conditioning numbers live on the **spatial shell $U^c$**: the complement of the low supports. This is 04 Lemma 5.1 / Cor 5.2 (restriction to disjoint shells), with one shell $U^c$, and with the Fourier-tame span removed as a single block. The tame radical shells never need to be separated from each other: within one frame they form one Fourier multiplier, and 10 Thm 1.4 is additive over blocks with no angle.

**Corollary 2.2 (explicit class; exponential tolerance). Proved.** Take $\eta=\tfrac12$ and $M\ge1$. Put in $L$ the non-heavy pieces, in $H_{\rm lo}$ the heavy pieces of dimension $\le T$ (so $\lvert\Lambda\cap U\rvert\le MD(T)$), and in $H_{\rm t}$ tame classes all of whose blocks have dimension $\ge s$ (so $C_0\le MD(s)2^{-s}$). Put everything else in $H_{\rm b}=B'$. Suppose $\lambda_0\ge2^{-X}$ and $\lambda^\perp\ge2^{-X}$ with $X\ge0$, and
- (a) $2X\le T-2\log_2D(T)-2\log_2M-\log_2(36/\rho_k)$, with $T\ge T_0(k)$;
- (b) $s\ge2X+3\log_2M+\log_2N+\log_2D(s)+\log_2(36/\rho_k)$.

Then
$$\mathrm{cap}\ \le\ 3\Big(\frac{M\,D(T)}N+2MF+F\Big),$$
so a $\delta$-approximant in this class has
$$M\ \ge\ \frac{(1-\delta^2)N/3-\rho_k}{D(T)+2\rho_k}=\Omega_k\Big(\frac{(1-\delta^2)\,n^k}{T^k+1}\Big).$$
*Proof.* With $\varphi\le D(T)^22^{-T}/N$ and $\lvert B'\rvert\le M$: $\Psi\le C_02^X+M2^X\cdot2(\varphi+C_02^X)\le3M2^{2X}(\varphi+C_0)$. Also $(1+\sqrt{2M})^2\le6M$. By (a), $18M^22^{2X}\varphi\le F/2$. By (b), $18M^22^{2X}C_0\le18M^32^{2X}D(s)2^{-s}\le F/2$. So the third term squared is $\le F$, the second is $2MF$ and the first is $\le MD(T)/N$. Use $(x+y+z)^2\le3(x^2+y^2+z^2)$. The $\chi_\delta$ bound is the contrapositive at $\mathrm{cap}\ge1-\delta^2$, with $M\le N$. $\square$

*Scale of the tolerance.* At $M\le n^{2+\epsilon}$ and $T=n^{1-2/k-\epsilon'}$, (a) allows $X=\tfrac12T-O(k\log n)$. So the conditioning may be as bad as $2^{-n^{1/3-\epsilon'}/2}$ at $k=3$, or $2^{-n^{3/5-\epsilon'}/2}$ at $k=5$. Then (b) only asks $s\ge T+O(k\log n)$.

**No window survives the bookkeeping.**
- A piece with $Q$-radical in any band $[r,r+O(\log M))$ is tame if $r\ge s$, and bad otherwise. Nothing asks the two sides to be separated.
- A heavy piece of dimension just above $T$ is bad. Its contact with low pieces is peeled exactly: Lemma 2.3 restricts it to $U^c$.
- The only link between the tame threshold $s$ and $T$ is (b), a lower bound on $s$. It creates no forbidden band: every piece of dimension $>T$ is either tame (all blocks $\ge s$) or bad.

## 3. What Theorem 2.1 contains, and tests

**Proposition 3.1 (contains 21 Thm 3.3, hence Cor 3.3' and the non-window part of Thm 5.1). Proved.** Suppose the hypotheses of 21 Thm 3.3 hold with one frame $Q$ and constants $\beta,\gamma,\kappa$, and $\theta$ (10 Lemma 3.2) against $U$. Then in Theorem 2.1, with $H_{\rm t}$ = 21's tame set (one class) and $B'=H_{\rm w}$,
$$\lambda_0\ \ge\ 1-\theta^2,\qquad\lambda^\perp\ \ge\ (1-\kappa^2)(1-\beta-\gamma).$$
*Proof.*
- $\lambda_0$: for $e\in E_{\rm t}\subseteq Q\hat F_S$, 10 Lemma 3.2 gives $\lVert\mathbf 1_Ue\rVert^2\le\theta^2\lVert e\rVert^2$.
- $\lambda^\perp$: by Lemma 2.3 we must bound $\lVert\mathbf 1_{U^c}(Ba-e)\rVert$ from below, for $e\in E_{\rm t}$.
  - 21 Thm 3.3's $U$-mass step gives $\lVert\mathbf 1_U(t+w)\rVert\le\kappa\lVert t+w\rVert$ for every $t\in Q\hat F_S$ and $w\in\mathrm{span}(H_{\rm w})$ (refereed Correct by 24). Hence $\lVert\mathbf 1_{U^c}(Ba-e)\rVert^2\ge(1-\kappa^2)\lVert Ba-e\rVert^2$.
  - 21 Thm 3.1's Gram step gives $\lVert Ba-e\rVert^2\ge(1-\beta-\gamma)(\lVert e\rVert^2+\lVert a\rVert^2)\ge(1-\beta-\gamma)\lVert a\rVert^2$. $\square$

With Cor 3.3' constants this is $\lambda_0\ge\tfrac78$ and $\lambda^\perp\ge\tfrac14$, i.e. $X=2$. So Theorem 2.1 reproduces Cor 3.3' up to constants. Everything beyond $X=2$ is new room.

**Proposition 3.2 (contains 25 Thm 4.1(b), with no row condition). Proved.** Let the $C_i$ be glued clusters as in 25 §4, with Prop 2.1 entries $b_{ii'}$ and directional Kraft sums $\theta_i$ of $\mathcal A_{\rm lo}$ against $\mathrm{core}_i$. Then
$$\lambda_0\ \ge\ 1-\lVert(b_{ii'})\rVert-\sum_i\theta_i^2 .$$
*Proof.* $\lVert\sum e_i\rVert^2\ge(1-\lVert b\rVert)\sum\lVert e_i\rVert^2$ (21 Lemma 1.1, first display). Also $\lVert\mathbf 1_U\sum e_i\rVert\le\sum\theta_i\lVert e_i\rVert\le(\sum\theta_i^2)^{1/2}(\sum\lVert e_i\rVert^2)^{1/2}$, by 10 Lemma 3.2 in frame $Q_i$ with the single block $\mathrm{core}_i$. Subtract. $\square$

But Theorem 2.1 needs only $\lambda_0\ge2^{-X}$, not $\lVert b\rVert\le\tfrac14$. So 25's seed condition "cluster row $>\tfrac14$", which is the source of (C1)/(C2), is **not** an obstruction here. A cluster assignment fails only if the clusters are $2^{-X}$-nearly dependent on $U^c$. Rows $\ge1$ with polynomial conditioning are fine. Any cluster that one does not want to keep in $H_{\rm t}$ may be demoted to $H_{\rm b}$ at no cost except its contribution to $\lambda^\perp$.

**Proposition 3.3 (restricted-Gram criterion; frames only for costs). Proved.** Let $H_{\rm hi}=H_{\rm t}\cup H_{\rm b}$ (all heavy pieces of dimension $>T$) and let $G_U$ be the Gram matrix of $\{\mathbf 1_{U^c}\tau_j\}_{j\in H_{\rm hi}}$. If $\lambda_{\min}(G_U)\ge\mu$, then for every split of $H_{\rm hi}$ into one tame class (spanned by its pieces) and bad pieces,
$$\lambda^\perp\ \ge\ \mu,\qquad\lambda_0\ \ge\ \mu/\lVert G_{\rm t}\rVert\ \ge\ \mu/M .$$
In particular, with $H_{\rm t}=\emptyset$ ($C_0=0$) Theorem 2.1 gives $\Psi\le M\varphi/\mu$, with **no frame at all**.
*Proof.* Every $e\in E_{\rm t}$ is $\sum_tc_t\tau_t$. By Lemma 2.3,
$$\mathrm{dist}(\mathbf 1_{U^c}Ba,\mathbf 1_{U^c}E_{\rm t})^2=\min_c\big\lVert\mathbf 1_{U^c}\big(\textstyle\sum_ba_b\tau_b-\sum_tc_t\tau_t\big)\big\rVert^2\ge\mu(\lVert a\rVert^2+\lVert c\rVert^2)\ge\mu\lVert a\rVert^2 .$$
Also $\lVert\mathbf 1_{U^c}e\rVert^2\ge\mu\lVert c\rVert^2\ge\mu\lVert e\rVert^2/\lVert G_{\rm t}\rVert$. $\square$

*Reading.* This is 05 Prop 2.5(ii) (conditioning down to $2^{-n^s}$ allowed for a high part) upgraded in two ways:
- the low/high angle of 05 Thm 2.2 is no longer needed, because the target is split along $U$ and the low space is peeled exactly;
- the conditioning is measured **after restriction to $U^c$**.

Frames (tame classes) are needed only when the high part is ill-conditioned *beyond* $2^{-X}$ in the presented basis but coherent. Examples are glued webs, Kerdock clusters and near-duplicate thickenings. Such a part is then paid by its Fourier cost, which needs no conditioning.

### 3.3 Test: the radical ladder (a window + crowded family closed with no gap)

*Family (Proved).* Let $A=\F_2^m\times0$ with $m$ even, $Q=1$, and
$$\tau_j=2^{-m/2}(-1)^{q_j(x)}\mathbf 1_A,\qquad q_j=\sum_{i=j+1}^{m/2}x_{2i-1}x_{2i},\qquad 0\le j\le m/2 .$$
- $R_Q(\tau_j)=\mathrm{span}(e_1,\dots,e_{2j})$. The radicals form a complete ladder $0=R_0\subset R_1\subset\dots$ in steps of $2$, so every threshold $s$ has a bad radical of dimension $2j<s$ with a tame radical $R_{j+1}\supset R_j$ at codimension $2$.
- $q_i+q_j$ consists of $\lvert i-j\rvert$ disjoint pairs, each with $\sum_{\F_2^2}(-1)^{ab}=2$. So $\langle\tau_i,\tau_j\rangle=2^{-m}\cdot2^{m-2\lvert i-j\rvert}\cdot2^{\lvert i-j\rvert}=2^{-\lvert i-j\rvert}$. The Gram is KMS with $q=\tfrac12$, with spectrum in $[\tfrac13,3]$.

*21's bookkeeping fails at every threshold in the frame $Q=1$ (Proved; other frames not checked).*
- All pieces share $A$ ($c_{ij}=0$) with relative rank $2\lvert i-j\rvert$. So a bad piece with bad neighbours on both sides has Gauss–Kraft row $\ge\tfrac12+\tfrac12$: $\gamma\ge1$ as soon as three consecutive pieces are bad.
- The top bad piece $j=J-1$ against the tame piece $J$ contributes $2^{-2}$ to $\theta_Z^2$. So Thm 3.1 ($\beta+\gamma<1$) fails for every $s\ge6$. Cor 3.2 fails for the same reason.
- With $s<6$ the tame cost $D(s)2^{-s}$ is not small. So there is no admissible split.

*Theorem 2.1 closes it (Proved).* Take $U=\emptyset$, tame $\{\tau_j:j\ge J\}$ and $B'=\{\tau_j:j<J\}$.
- $\lambda_0=1$.
- By Prop 3.3, $\lambda^\perp\ge\lambda_{\min}(\mathrm{KMS})=\tfrac13$.

Explicitly, the KMS correlations are Markov: $P_{E_{\rm t}}\tau_i=2^{-(J-i)}\tau_J$ for $i<J$, since $2^{-(j-i)}-2^{-(J-i)}2^{-(j-J)}=0$ for $j\ge J$. So $G^\perp$ is the Schur complement of the KMS matrix, whose $\lambda_{\min}\ge\tfrac13$. The same holds with the full Fourier space $Y=\hat F_{R_J^\perp}$ in place of $E_{\rm t}$: averaging over $R_J$ sends $\tau_i\mapsto2^{-(J-i)}\tau_J$.

This family is a toy (one flat, so coverage alone bounds it). It shows the mechanism: the window and the crowding are both invisible to $\lambda^\perp$.

### 3.4 Test: nested chains crossing both thresholds (Proved)

$A_1\subset\dots\subset A_L$, $\dim A_j=j$, $\tau_j=2^{-j/2}\mathbf 1_{A_j}$ (any $\pm1$-linear phases give the same moduli below). Low pieces are $j\le T$ (so $U=A_T$), and every piece $j>T$ is bad ($H_{\rm t}=\emptyset$).
- The shells $E_i=A_i\setminus A_{i-1}$ ($i>T$) are disjoint with $\lvert E_i\rvert=2^{i-1}$. Put $e_i=2^{-(i-1)/2}\mathbf 1_{E_i}$, an orthonormal family.
- $\mathbf 1_{U^c}\tau_j=\sum_{i=T+1}^{j}2^{(i-1-j)/2}e_i$. So the restricted Gram is $LL^\ast$ with $L=2^{-1/2}(I-qS)^{-1}$, $q=2^{-1/2}$, $S$ the lower shift.
- $\sigma_{\min}(L)\ge2^{-1/2}/\lVert I-qS\rVert\ge2^{-1/2}/(1+q)$. So $\lambda^\perp=\lambda_{\min}(LL^\ast)\ge\frac1{2(1+2^{-1/2})^2}>0.17$.

By Prop 3.3 and Cor 2.2 ($X=3$) the chain is closed **with no gap between $T$ and anything**: pieces of dimension $T+1,T+2,\dots$ sit directly on top of the low part. This is 04 Cor 5.2 recovered inside the hybrid. By contrast, 10 Cor 3.4 needs a gap $2\log_2M$ between $T$ and the tame blocks, and in 21 the pieces in the gap are crowded wild ($c=0$). That was the "nested directions" half of (W).

### 3.5 Remark: stationary creeping chains (25's (C1)). Sketch

Suppose the bad pieces form a shift-invariant chain, $\langle\tau_i,\tau_j\rangle=c_{j-i}$ with $\lvert c_d\rvert\le2^{-d}$ (25 Lemma 4.2 moduli), possibly thickened.
- The symbol $f(\vartheta)=\sum_dc_de^{id\vartheta}$ is real-analytic, $\ge0$ (limit of Grams), and not identically $0$ ($c_0=1$). So its zeros are finitely many, of bounded even order $2p$.
- Standard Toeplitz asymptotics give $\lambda_{\min}(T_L(f))\ge c_fL^{-2p}$.

Hence $\lambda^\perp\ge n^{-O(1)}$ (without $U$), i.e. $X=O(\log n)$, and Theorem 2.1 closes stalled rank-2 and rank-1 $\Z_4$ chains, **whatever the signs**. 25's Conj 6.2 asked for more than is needed: Gershgorin row sums are irrelevant. Only super-polynomially small $\lambda_{\min}$ could hurt. The non-stationary case and the constant $c_f$ (uniformity over the phase patterns) are **not** checked, so this is a Sketch. The cheap Gram computation requested by 25 (chains with $m\le14$) now needs only to show that $\lambda_{\min}$ does not decay exponentially in $L$.

## 4. Why the shell-pigeonhole route fails (task items 1 and 2)

**4.1 No empty shell (Proved, trivial).** Radical shells of width $g=2\log_2M+O(1)$ between the cost threshold $\approx k\log_2n$ and the maximal dimension $\le n$ number $K\le n/g$. With $M=n^{2+\epsilon}$ pieces, $M\gg K$, so pigeonhole only gives a shell with $\le M/K\approx n^{1+\epsilon}\log n$ pieces. A light shell is not enough: see 4.2.

**4.2 The union-bound cross term is additive over orthogonal copies (Proved).** Take $P$ copies of the straddling pair of §3.3, $\{\tau_{J-1},\tau_J\}$, on pairwise disjoint translates $a_c+A$. Declare $\tau_{J-1}$ bad and $\tau_J$ tame in each copy.
- Translation multiplies Fourier transforms by characters, so all $P$ tame pieces have the **same** Fourier coset $R_J^\perp$.
- Even with the exact coset union (not the union bound), each bad piece has $\theta_Z^2=\lVert\hat P_S b_Z\rVert^2=2^{-2}$.
- So 21 Thm 3.1's $\beta^2=\sum_Z\theta_Z^2=P/4$, and $\beta\ge1$ for $P\ge4$. (With the union bound over blocks, $\beta^2=P^2/4$.)
- The truth: supports are disjoint, so everything is block-diagonal. With $E_{\rm t}=\mathrm{span}$(tame pieces), $\lambda^\perp=1-\lvert\langle\tau_{J-1},\tau_J\rangle\rvert^2=1-\tfrac14=\tfrac34$ for every $P$.

So a shell carrying $P$ straddling pairs, however light relative to $M$, defeats Thm 3.1 once $P\ge4$. Pigeonhole would need an **empty** shell, i.e. $K>M$, which fails. The loss is the Cauchy–Schwarz step $\sum_Z\lvert a_Z\rvert\theta_Z\le\beta A$: a Frobenius-type quantity where an operator norm is needed. Lemma 1.2 replaces it by $\lambda^\perp$, a minimum eigenvalue, which is a **minimum over orthogonal blocks**, not a sum.

**4.3 Shell-by-shell peeling compounds (Proved, as arithmetic of the bound).** Peel radical shells one at a time: $Z_{i}=Z_{i-1}+\mathrm{span}(\text{shell }i)$, with $c_i=\mathrm{cap}(Z_i;u'')$. Lemma 1.2 gives
$$c_i\le c_{i-1}+\frac{\lvert B_i\rvert}{\lambda_i}\big(\sqrt\varphi+\sqrt{c_{i-1}}\big)^2\le c_{i-1}\Big(1+\frac{2\lvert B_i\rvert}{\lambda_i}\Big)+\frac{2\lvert B_i\rvert\varphi}{\lambda_i}.$$
Over $K$ shells the factors multiply, e.g. to $3^K$ even with $\lvert B_i\rvert=1$ and $\lambda_i=1$. This is exactly the "per-scale constants compound" phenomenon of rounds 21/23 (04 §6: "Friedrichs constants compound"). The cure is Theorem 2.1's **single joint peel**: all bad shells are peeled together, against one $Z_0$ whose $U^c$-capture is exponentially small. Then there is one factor $1/\lambda^\perp$, and it multiplies only exponentially small numbers. In this sense capture **adds** across the tame/bad interface (Lemma 1.2 is an identity), and the only loss is the one conditioning number.

**4.4 What became of items (1) and (2).**
- (1) A separator shell is not needed: Theorem 2.1 has no forbidden band.
- (2) The cross terms across the interface are never bounded. They are absorbed exactly by the orthogonal decomposition $Z_0\oplus W$ (route 23's dichotomy in Gram–Schmidt form).
- The radical lemma (Gauss factors $2^{-\mathrm{codim}}$) remains useful only as one sufficient condition for $\lambda^\perp\ge\tfrac14$ (Prop 3.1).

## 5. The precise remaining obstruction

After Theorem 2.1 and Cor 2.2, (W), (K), (K$'$), (C1) and (C2) are all instances of one failure. Some unit combination of bad pieces, restricted to $U^c$, lies within $2^{-X/2}$ of the restricted tame span. Or some tame combination puts all but $2^{-X}$ of its mass on $U$.

**Conjecture 5.1 (Peeled-Conditioning Conjecture, PCC$_T$).** Suppose $M\le n^{2+\epsilon}$ and $T\ge C_k\log^2n$, with $s$ as in Cor 2.2(b). Every family of $M$ stabilizer pieces admits:
- tame classes (glued clusters or single-frame classes) with all blocks $\ge s$;
- a family $B'$ of $\le M$ unit stabilizer states of dimension $>T$ with $\mathrm{span}(H_{\rm b})\subseteq Z_0+\mathrm{span}B'$;

such that $\lambda_0,\lambda^\perp\ge2^{-c_kT}$.

**Consequences (Proved, from Cor 2.2).**
- PCC$_T$ with $T=\mathrm{polylog}(n)$ gives $\chi_\delta(D^n_k)=\tilde\Omega(n^k)$, hence $\chi(T^{\otimes m})=\tilde\Omega(m^3)$ via the transfer.
- PCC$_T$ with $T=n^{1-2/k-\epsilon'}$ (weaker: larger tolerance) gives $\Omega(n^{2+k\epsilon'})$, which beats the record.

**Status of PCC: Conjecture (Plausible).** Evidence:
- Every family tested in rounds 21–23 satisfies it with $X=O(1)$ or $O(\log n)$:
  - the 21 Thm 3.3 class (Prop 3.1);
  - glued webs, Kerdock clusters and near-duplicate thickenings (tame, with $\lambda_0$ bounded by Prop 3.2 or by direct $U^c$-restriction);
  - nested chains (§3.4), radical ladders (§3.3), the sliding cycle (Gram $\ge\tfrac35$) and 25 §5 (rows $<\tfrac12$);
  - stationary creeping chains ($\lambda\ge L^{-O(1)}$, §3.5, Sketch).
- Rigid towers (the $\beta^\ast\ge1.0458$ obstruction to $\Lambda^+$) have dimension $O(\log r)\le T$. They lie in $H_{\rm lo}$ and are peeled exactly, so they are **not** obstructions to PCC (Proved: low pieces enter Theorem 2.1 only through $\lvert\Lambda\cap U\rvert$).

**Hardness (Sketch).** PCC is target-free apart from $T$, and route 26 warns that target-free conditioning statements tend to be BG-hard. But the reductions behind that warning (05 Prop 3.1, 26) go through fattening:
- $V\otimes\ket+^{\otimes D}$: every fattened piece has $Q=1$ radical $\supseteq\F_2^D$, hence is tame, and with $U=\emptyset$ one gets $\lambda_0=1$. So PCC holds trivially on fattened families (Proved).
- Graph-state fattening $V\otimes\ket g$: tame in the frame $1\otimes g$ (Proved, same argument).
- Mixing different graph states $g_1,g_2$ on the same coordinates makes the cross Gram entries $\langle g_1,g_2\rangle=2^{-\mathrm{rk}(\bar g_1g_2)/2}$. Either the rank is $<D-s$, so that the $g_2$-members are tame in the $g_1$ frame, or the entries are $\le2^{-(D-s)/2}$ and the parts decouple into separately tame clusters.

So no known reduction transfers BG-hardness to PCC. A violation needs **exponentially deep, frame-incoherent cancellation**: a telescoping identity of depth $\gtrsim X$ among pieces that are wild for every frame assignment, surviving restriction to $U^c$. The one known deep identity (05 §2.6: $\mathbf 1_{A_t}=2^t(\delta_0-\sum_j2^{-j}\hat s_j)$) uses characters, which are tame in $Q=1$, and a low point, which is peeled.

**A failed shortcut (Refuted as a route).** Integrality does not give PCC. $G_U=DMD$ with $M$ Hermitian over $\Z[i]$ (restricted inner products are sums of fourth roots of unity), so a nonsingular $G_U$ has $\lambda_{\min}\ge2^{-q(m_{\max}+\log_2q)}$ for $q$ pieces. That is far below $2^{-T}$ as soon as $q\ge2$ and $m_{\max}\ge T$.

## Hand-back

**Does it close (W)?** Yes as a *bookkeeping* obstruction, no as a *theorem for all families*.
- (W) as defined in 21 §5.2 / 25 §6 is a forbidden radical band $[r_\ast,r_\ast+O(\log M))$ plus nested directions. It **no longer exists**: Theorem 2.1 needs no gap between wild and tame radicals, and none between low dimensions and anything above them (Proved).
- The price is one conditioning number at exponential tolerance, which is not proved in general (PCC, Conjecture 5.1).
- So the requested bound "cap(window pieces) $\le CM\,\mathrm{polylog}\,F$" holds on the class $\{\lambda_0,\lambda^\perp\ge2^{-cT}\}$ (Proved). That class contains every window family tested. It is not proved for all families.

**Main results.**
1. **Proved, Lemma 1.1 + Lemma 1.2 (exact peeling).**
   - $\mathrm{cap}(Z_0+\mathrm{span}B';w)=\mathrm{cap}(Z_0;w)+\mathrm{cap}(W;w)$ exactly.
   - $\mathrm{cap}(W;w)\le\sum_b(\lvert\langle b,w\rangle\rvert+\sqrt{\mathrm{cap}(Z_0;w)})^2/\lambda^\perp$.
   - Sums of subspaces pay $1/\lambda_{\rm cl}$ only on their individual captures.
2. **Proved, Theorem 2.1 (window-free hybrid).** Private + low (any) + tame classes (any number of frames) + bad (**any** pieces of dimension $>T$):
$$\sqrt{\mathrm{cap}}\le\sqrt{\tfrac{\lvert\Lambda\cap U\rvert}N}+\sqrt{\tfrac{M_LF}\eta}+\big(1+\sqrt{\tfrac{M_L}\eta}\big)\sqrt{\tfrac{C_0}{\lambda_0}+\tfrac{\lvert B'\rvert}{\lambda^\perp}\big(\sqrt\varphi+\sqrt{C_0/\lambda_0}\big)^2}.$$
   The key is splitting the target along $U$: the low space then costs nothing in the peeled numerator, and the only angles enter as $1/\lambda_0$, $1/\lambda^\perp$ multiplying exponentially small costs and charges.
3. **Proved, Lemma 2.3.** $\lambda^\perp=\inf_a\mathrm{dist}(\mathbf 1_{U^c}Ba,\mathbf 1_{U^c}E_{\rm t})^2/\lVert a\rVert^2$. It is a spatial-shell quantity. This is the radical-shell form of 04 Cor 5.2: one spatial shell $U^c$, with tame radical shells forming a single Fourier block with zero mutual loss.
4. **Proved, Cor 2.2 (explicit).** If $\lambda_0,\lambda^\perp\ge2^{-X}$ with $2X\le T-2\log_2D(T)-2\log_2M-O(1)$ and $s\ge2X+3\log_2M+\log_2N+\log_2D(s)+O(1)$, then $\mathrm{cap}\le3(MD(T)/N+2MF+F)$ and $\chi_\delta=\Omega_k(n^k/T^k)$. The tolerance is $2^{-n^{1/3-\epsilon}/2}$ at $k=3$ and $2^{-n^{3/5-\epsilon}/2}$ at $k=5$.
5. **Proved, containment.**
   - Prop 3.1: 21 Thm 3.3 / Cor 3.3' sit inside, with $\lambda^\perp\ge(1-\kappa^2)(1-\beta-\gamma)$ and $\lambda_0\ge1-\theta^2$.
   - Prop 3.2: 25 Thm 4.1(b) sits inside, with $\lambda_0\ge1-\lVert b\rVert-\sum\theta_i^2$. **But only $\lambda_0\ge2^{-X}$ is needed**, so 25's seed "row $>\tfrac14$" is not an obstruction.
   - Prop 3.3: restricted-Gram criterion $\lambda_{\min}(G_U)\ge\mu$ gives $\lambda^\perp\ge\mu$, with no frames at all.
6. **Proved, tests.**
   - Radical ladder (§3.3): 21's bookkeeping fails at every threshold in $Q=1$ (crowded and window). Theorem 2.1 gives $\lambda^\perp\ge\tfrac13$.
   - Nested chains crossing $T$ (§3.4): $\lambda^\perp>0.17$ with no gap at all.
   - $P$ disjoint straddling pairs (§4.2): $\beta\ge\sqrt P/2$ in 21 Thm 3.1, while the truth is $\lambda^\perp=\tfrac34$.
7. **Refuted as a method.** Pigeonholing an empty radical shell (§4.1–4.2): $K\ll M$, and the union-bound cross term is additive over orthogonal copies. Shell-by-shell peeling compounds (§4.3). Integrality does not give PCC (§5).
8. **Sketch.** Stationary creeping chains (25's (C1)): Toeplitz symbol analytic and $\ge0$ gives $\lambda_{\min}\ge L^{-O(1)}$, so they are closed by Theorem 2.1 whatever the signs. Non-stationary chains are not checked.
9. **Conjecture 5.1 (PCC).** For every family there are tame classes and a stabilizer re-basing $B'$ of the rest with $\lambda_0,\lambda^\perp\ge2^{-c_kT}$. It implies $\chi(T^{\otimes m})=\tilde\Omega(m^3)$ at $T=\mathrm{polylog}$, and a superquadratic bound at $T=n^{1-2/k-\epsilon}$. Rated **Plausible**. No known family violates it, and the fattening reductions behind BG-hardness produce PCC-satisfying (tame) families (Sketch).

**Best exponent.** Unconditionally, unchanged. On the class of Cor 2.2, $a=1+o(1)$ and $\chi_\delta=\Omega_k(n^k/T^k)$. This is superquadratic for $T\le n^{1-2/k-\epsilon}$, and $\tilde\Omega(n^k)$ for $T=\mathrm{polylog}$. The class strictly contains 21 Cor 3.3' and the non-window part of 25 Thm 6.1. It adds window families, crowded families with conditioning $\ge2^{-cT}$, and cluster assignments with Gershgorin rows $\ge1$.

**The residual, restated.** The round's residual list (W), (K), (K$'$), (C1), (C2) collapses to **one** statement: PCC. A counterexample to the Dicke bound needs exponentially deep ($\gtrsim T$ levels), frame-incoherent near-dependence among high pieces restricted to the complement of the low supports.

**Next step.**
1. Try to prove PCC on the natural intermediate class of **locally finite** families: each point of $U^c$ lies in $\le\mathrm{polylog}$ bad supports. There the restricted Gram is a banded operator, and a Toeplitz / transfer-matrix argument (§3.5) may give $\lambda\ge n^{-O(1)}$.
2. Look for a PCC violation: a depth-$X$ telescoping identity among pieces that are wild in every frame assignment. The natural candidate is a nested ladder whose steps change the Hessian by rank $1$ ($\Z_4$ diagonal), so no single frame tames a long stretch. Compute $\lambda^\perp$ for it: small cases $m\le14$ numerically, which is the same computation as 25's request.
3. Referee Theorem 2.1. The new points are the target split in step 3 (the low space contributes $0$ to $\mathrm{cap}(Z_0;u'')$) and Lemma 1.2's numerator bound. Everything else is 03 Lemma 2.1 and 10 Thm 1.4.

**Needs from other routes.**
- Referee (new route): Lemma 1.2, Theorem 2.1 (steps 3–4), Lemma 2.3, Props 3.1–3.3, §3.3–3.4 computations.
- Experiment (01 or coordinator): the chain Grams requested by 25, now read as "does $\lambda_{\min}$ decay exponentially in $L$?". Also $\lambda^\perp$ for rank-1 $\Z_4$ ladders.
- 25/26: check whether any of their residual configurations violates PCC. If none does, PCC is the single open core of round 23.

