# Route 37: the $\ell^1$ peel (PCC$''$)

**Status (2026-09-27): DONE; see Hand-back.** No unconditional bound (the exponent is unchanged).
- The $\ell^1$ peel is proved in exact form, and it is *equivalent* to a worst-phase capture bound ($\kappa$, §1–§2).
- 35's PCC refutation is an artefact of the uniform charge and the private factor (§3).
- "Spread part automatically conditioned" is Refuted (double Haar chain, §4).
- A coarse/shattered hybrid theorem with route 36 is Proved (§5).
- A new phase-blind barrier question is raised (§6).

Labels: **Proved** (full proof here, or a one-line reduction to a refereed lemma), **Sketch**, **Conjecture**, **Refuted**. Notation as in 30 and 35:
- $N=\binom nk$, $\Lambda=\Lambda_k$, $D(d)=\binom d{\le k}$, $F=\rho_k/N$, $u=N^{-1/2}\mathbf 1_\Lambda$.
- $U$ is any set containing the supports of the low pieces (dimension $\le T$); $u''=\mathbf 1_{U^c}u$.
- For $\sigma:\Lambda\to\mathbb C$ with $\lvert\sigma\rvert\le1$, the **$\sigma$-target** is $u_\sigma=N^{-1/2}\sigma\mathbf 1_\Lambda$ (a sub-target in 30's sense).
- For a vector $f$, $\lVert f\rVert_{1,\Lambda\setminus U}=\sum_{x\in\Lambda\setminus U}\lvert f(x)\rvert$.

## 0. Verdict

1. **Not achieved:** an unconditional $\mathrm{cap}\le CM\,\mathrm{polylog}\,F$. The best exponent is unchanged.
2. **Every round-23 capture tool is phase-blind (Proved, Prop 1.2).** Theorem 2.1 of 30, Lemma 1.2, 10 Thm 1.4, the private lemma and coverage all bound $\max_\sigma\mathrm{cap}(\cdot;u_\sigma)$, not only $\mathrm{cap}(\cdot;u)$.
3. **The phase-blind capture of a subspace is an $\ell^1/\ell^2$ ratio (Proved, Prop 1.1):**
$$\max_{\lvert\sigma\rvert\le1}\mathrm{cap}(W;\mathbf 1_{U^c}u_\sigma)=\frac{\kappa_U(W)}N,\qquad \kappa_U(W):=\sup_{0\ne f\in W}\frac{\lVert f\rVert_{1,\Lambda\setminus U}^2}{\lVert f\rVert^2}.$$
   With this, 30's Theorem 2.1 collapses to a two-line, frame-free, basis-free bound (Thm 1.3):
$$\mathrm{cap}(V;u)\ \le\ \Big(\sqrt{\lvert\Lambda\cap U\rvert/N}+\sqrt{\kappa_U(\mathbf 1_{U^c}V_{\rm hi})/N}\Big)^2 .$$
4. **The $\ell^1$ peel, in its strongest form, is exact (Proved, Thm 2.1 + Prop 2.2).**
   - Decompose each $f\in\mathbf 1_{U^c}V$ as an arbitrary combination of *atoms*: points $\delta_x$ (the "$\ell^1$-localised part", charged by coverage) and restricted stabilizer states $\mathbf 1_{U^c}b$ of any dimension, from *any* dictionary, not only the family (the "spread part", charged by $\lVert b\rVert_{1,\Lambda\setminus U}$).
   - No orthogonality between the two parts is needed: the charge is a norm, so the split is additive by the triangle inequality. No basis and no conditioning number appear.
   - With point atoms available (off-layer points are free), the optimal certificate equals $\kappa_U$ exactly. So **PCC$''$ is equivalent to the worst-phase CCP on $U^c$** (Conj 6.1). It has no content beyond "$\kappa_U(\mathbf 1_{U^c}V)\le CM\,\mathrm{polylog}$".
   - Hierarchy (Proved): $\mathrm{cap}\le\kappa/N=$ (full-dictionary atomic bound) $\le$ (family-dictionary atomic bound) $\le$ Lemma 1.2 with exact charges $\le$ Lemma 1.2 with 30's uniform $\varphi$.
5. **Both of referee 35's gadgets are artefacts of the uniform charge $\varphi$ (Proved, §3).** With the exact restricted per-piece charge $\lvert\langle b,u''\rangle\rvert^2\le\lVert b\rVert^2_{1,\Lambda\setminus U}/N$, Lemma 1.2 in the *presented* basis gives $\le1/N$ (point gadget) and $\le(1+D(T))^2/N$ (pair gadget). Also:
   - dropping the private class ($L=\emptyset$) removes the factor $6M$, so the peeled part only needs $\Psi\le CM\,\mathrm{polylog}\,F$, not $\le F$ (Proved, Remark 1.5);
   - in charge-weighted normalisation, the Lemma 7.2 mechanism (a vector $f\in W$ with small overlaps with every atom) can only be triggered by layer-supported vectors, and then its strength is bounded by $\kappa$ itself (Prop 3.3). **The harmless ($\ell^1$-localised) obstruction disappears.** Ill-conditioning from spread or near-junk directions remains possible (§4), and there re-basing is needed.
6. **"The spread part is automatically well-conditioned" is Refuted (Proved, §4).** The *double Haar chain* has $U=\emptyset$, no low pieces, all $2(L-T)$ pieces of dimension $>T$, and presented Gram $\lambda_{\min}=2^{-(L-T)}$ exactly. Its bad direction $g_L-g'_L$ is maximally spread ($\ell^1$-ratio $\approx2^{L+1}$), and the family-dictionary atomic bound is exponentially large. Re-basing onto the uniform path $g_L,\dots,g_T,\dots,g'_L$ (KMS$(2^{-1/2})$, $\lambda\ge0.1716$) gives $\kappa\le6(2(L-T)+1)\rho_k$. Tameness in $Q=1$ also closes it. So conditioning must be allowed to re-base: in the exact form (full dictionary) it is automatic, and the problem is $\kappa$ itself.
7. **Coarse/shattered hybrid with route 36 (Proved, Thm 5.2).** Split $U^c$ spatially into route 36's coarse parts $C$ and the shattered rest $R$. Then $\sqrt{N\mathrm{cap}}\le\sqrt{\lvert\Lambda\cap U\rvert}+\sqrt{K_C}+\sqrt{\kappa_R}$, and $\kappa_R$ is certified by tame costs and conditioning on $R$ only, or by conditioning on $U^c$ with charges counted on $R$ only. The regions do not interact, so no "$\lambda^\perp$ modulo the tame span" is needed.
8. **New barrier question (Q 6.2):** phase-blind methods can succeed only if no $\sigma$-twisted Dicke vector $N^{-1/2}\sigma\mathbf 1_{\Lambda_k}$ has robust stabilizer rank $\le n^{2}$. This is a necessary condition for the whole round-23 program, and it is untested.

## 1. Phase-blindness and the layer ratio $\kappa$

**Proposition 1.1 (phase-blind capture is an $\ell^1/\ell^2$ ratio). Proved.** For every subspace $W$ and every $U$,
$$\sup_{\lvert\sigma\rvert\le1}\mathrm{cap}(W;\mathbf 1_{U^c}u_\sigma)=\frac1N\sup_{0\ne f\in W}\frac{\lVert f\rVert_{1,\Lambda\setminus U}^2}{\lVert f\rVert^2}=\frac{\kappa_U(W)}N .$$
*Proof.* $\mathrm{cap}(W;t)=\lVert P_Wt\rVert^2=\sup_{f\in W}\lvert\langle f,t\rangle\rvert^2/\lVert f\rVert^2$. For $t=\mathbf 1_{U^c}u_\sigma$, $\lvert\langle f,t\rangle\rvert\le N^{-1/2}\lVert f\rVert_{1,\Lambda\setminus U}$, with equality for $\sigma(x)=f(x)/\lvert f(x)\rvert$ on $\Lambda\setminus U$ (and $\sigma=0$ where $f=0$). Exchange the two suprema. $\square$

*Basic properties (Proved, one line each).*
- $\kappa_U(\mathbb Cf)=\lVert f\rVert^2_{1,\Lambda\setminus U}/\lVert f\rVert^2\le\lvert\Lambda\cap\mathrm{supp}f\setminus U\rvert$. For a stabilizer state $b$ on a $d$-flat $A$: $\kappa_\emptyset(\mathbb Cb)=\lvert A\cap\Lambda\rvert^22^{-d}\le\min(\rho_k,D(d)^22^{-d})$.
- **Orthogonal subadditivity:** if $W=W_1\oplus W_2$ orthogonally, then $\kappa(W)\le\kappa(W_1)+\kappa(W_2)$. Indeed $\lVert f_1+f_2\rVert_1\le\sqrt{\kappa_1}\lVert f_1\rVert+\sqrt{\kappa_2}\lVert f_2\rVert\le\sqrt{\kappa_1+\kappa_2}\,\lVert f\rVert$.
- **Spatial split (the "$\ell^1$ peel by coverage"):** for any set $P$, $\sqrt{\kappa_U(W)}\le\sqrt{\lvert\Lambda\cap P\setminus U\rvert}+\sqrt{\kappa_{U\cup P}(\mathbf 1_{P^c}W)}$. Indeed $f=\mathbf 1_Pf+\mathbf 1_{P^c}f$ with both norms $\le\lVert f\rVert$, and $\lVert\mathbf 1_Pf\rVert_{1,\Lambda\setminus U}\le\sqrt{\lvert\Lambda\cap P\setminus U\rvert}\,\lVert f\rVert$ by Cauchy–Schwarz.

  This answers the task's "key technical issue" (the split must be orthogonal so that captures add): **a spatial split is orthogonal for every vector simultaneously**, which is why 30's $U$ works and a spectral split of $W$ does not (§2.3).
- $\kappa$ is **not** monotone under restriction. For $g$ uniform on a $d$-flat $A$ and $U\supseteq A\setminus\Lambda$, $\kappa_\emptyset(\mathbb Cg)=\lvert A\cap\Lambda\rvert^22^{-d}$ but $\kappa_U(\mathbb C\mathbf 1_{U^c}g)=\lvert A\cap\Lambda\setminus U\rvert$, which is up to $2^d/\lvert A\cap\Lambda\rvert$ times larger. **So $U$ must never swallow the junk of a high piece.** Since $U$ is free (35), this is a constraint on how $U$ is chosen, not on the family. Conversely, the gadgets and the Haar chain show that restriction can make the presented basis exponentially ill-conditioned without raising $\kappa$ (§3, §4).

**Proposition 1.2 (all round-23 bounds are phase-blind). Proved.** 30 Thm 2.1, Lemma 1.2 with the charge $\varphi$, and Cor 2.2 remain valid verbatim with $u$ replaced by any $u_\sigma$, $\lvert\sigma\rvert\le1$. Hence they bound $\kappa_U/N$-type quantities, and **no argument inside that framework can prove more than the worst-phase statement.**
*Proof.* Walk through 30 Thm 2.1:
- step 1 does not see the target;
- step 2 uses $\lvert\langle v,\Pi_Uu_\sigma\rangle\rvert\le\lVert v\rVert\sqrt{\lvert\Lambda\cap U\rvert/N}$ and $\lvert\langle\tau_j,u_\sigma''\rangle\rvert\le2^{-m_j/2}\lvert A_j\cap\Lambda\rvert N^{-1/2}$, both valid for $\lvert\sigma\rvert\le1$;
- step 3 uses 10 Thm 1.4 for sub-targets (verified there for sub-targets);
- step 4 uses $\varphi$, defined as a supremum over sub-targets vanishing on $U$ (referee 35, "The charge $\varphi$").

So the RHS of Thm 2.1 bounds $\sup_\sigma\mathrm{cap}(V;u_\sigma)$. The same holds for 03 Lemma 2.1 / Thm 2.2 (charges via $\rho_k$, phase-free), 04 Cor 2.2 (coverage) and 21 Lemma 1.2. $\square$

**Theorem 1.3 (frame-free form of the window-free hybrid). Proved.** Let $V=\mathrm{span}$ of all pieces, let $V_{\rm hi}$ be the span of the pieces of dimension $>T$, and let $U$ contain the supports of all pieces of dimension $\le T$. Then for every $\lvert\sigma\rvert\le1$
$$\mathrm{cap}(V;u_\sigma)\ \le\ \Big(\sqrt{\frac{\lvert\Lambda\cap U\rvert}N}+\sqrt{\frac{\kappa_U(\mathbf 1_{U^c}V_{\rm hi})}N}\Big)^2 .$$
*Proof.* Let $v\in V$ be a unit vector. Then $\langle v,u_\sigma\rangle=\langle\mathbf 1_Uv,u_\sigma\rangle+\langle\mathbf 1_{U^c}v,u_\sigma\rangle$.
- The first term is at most $\sqrt{\lvert\Lambda\cap U\rvert/N}$ (Cauchy–Schwarz).
- Low pieces vanish on $U^c$, so $f:=\mathbf 1_{U^c}v\in\mathbf 1_{U^c}V_{\rm hi}$. Then $\lvert\langle f,u_\sigma\rangle\rvert\le N^{-1/2}\lVert f\rVert_{1,\Lambda\setminus U}\le N^{-1/2}\sqrt{\kappa_U}\,\lVert f\rVert$, and $\lVert f\rVert\le1$. $\square$

*Relation to 30 Thm 2.1.* With $L=\emptyset$, 30's $\mathrm{cap}(Z_0+\mathrm{span}B';u'')$ is at most $\mathrm{cap}(\mathbf 1_{U^c}V_{\rm hi};u'')\le\kappa_U/N$, and Thm 2.1's $\Psi$ is one particular upper bound on $\kappa_U/N$:
- tame classes bound the $\kappa$ of the tame part by Fourier cost;
- Lemma 1.2 bounds the rest by conditioning.

Theorem 1.3 separates the one genuine quantity, $\kappa_U$, from the certificates for it (§2).

**Remark 1.4 (tame classes are $\kappa$-certificates). Proved.** For $e\in E_i$ (class $i$ in frame $Q_i$), 10 Thm 1.4 for sub-targets gives $\lVert e\rVert_{1,\Lambda\setminus U}\le\sqrt{N\,\mathrm{cost}_i}\,\lVert e\rVert$: take the worst $\sigma$ and apply Prop 1.1 to $\mathbb Ce$. So $\kappa_U(E_i)\le N\,\mathrm{cost}_i$, where 30 needs $\mathrm{cost}_i\le F/\mathrm{poly}(M)$.

**Remark 1.5 (the private factor $6M$ is optional). Proved.** 30 Thm 2.1 allows any partition, including $L=\emptyset$: put private low pieces in $H_{\rm lo}$ and private high pieces in $H_{\rm b}$. The theorem then reads $\sqrt{\mathrm{cap}}\le\sqrt{\lvert\Lambda\cap U\rvert/N}+\sqrt\Psi$, and the target becomes $\Psi\le CM\,\mathrm{polylog}\,F$ rather than $\Psi\le F$.
- Term (B) of referee 35 §2.2 is then $\lvert B'\rvert\varphi/\lambda^\perp\le MD(T)^22^{-T}/(N\lambda^\perp)$. It is $\le CM\,\mathrm{polylog}/N$ as soon as $\lambda^\perp\ge2^{-T}D(T)^2/\mathrm{polylog}$: **tolerance $X_\perp\le T-2\log_2D(T)+O(\log\log n)$, with no $\log M$ loss.**
- The price is that private pieces now enter $\lambda^\perp$ (or $\kappa$). 03 Lemma 2.1 controls them only if their private regions avoid $U$. Which choice is better depends on the family.

## 2. The $\ell^1$ peel, exact form, and why the split must be spatial

Fix $U$ and put $W=\mathbf 1_{U^c}V_{\rm hi}$ (add tame classes as in Remark 1.4 if wanted). An **atom** is any vector $a\in L^2(U^c)$, with **charge** $c(a)=\lVert a\rVert_{1,\Lambda\setminus U}$. For a set $\mathcal D$ of atoms put
$$\lVert f\rVert_{\mathcal D}=\inf\Big\{\sum_a\lvert\alpha_a\rvert c(a):\ f=\sum_a\alpha_aa,\ a\in\mathcal D\Big\}\qquad(\inf\emptyset=\infty).$$

**Theorem 2.1 (atomic $\ell^1$ peel). Proved.** For every $\mathcal D$ and every $f$, $\lVert f\rVert_{1,\Lambda\setminus U}\le\lVert f\rVert_{\mathcal D}$. Hence
$$\kappa_U(W)\le\sup_{0\ne f\in W}\lVert f\rVert_{\mathcal D}^2/\lVert f\rVert^2,$$
and Theorem 1.3 applies with this bound.
*Proof.* Triangle inequality for $\lVert\cdot\rVert_{1,\Lambda\setminus U}$. $\square$

The intended use is the task's split. Atoms are points $\delta_x$ with charge $[x\in\Lambda\setminus U]$ (the localised part, charged by coverage) and restricted stabilizer states $\mathbf 1_{U^c}b$ of **any** dimension, from any dictionary, with charge $\lVert b\rVert_{1,\Lambda\setminus U}\le\lvert A_b\cap\Lambda\setminus U\rvert2^{-d_b/2}$ (the spread part). Several points follow.
- The two parts need **not** be orthogonal. The charge is a norm, so mixed decompositions add by the triangle inequality.
- Re-basing is automatic: the dictionary is not tied to the family.
- No basis and no conditioning number appear.

**Proposition 2.2 (the exact $\ell^1$ peel is a tautology). Proved.** If $\mathcal D$ contains every $\delta_x$ with $x\in U^c$, then $\lVert f\rVert_{\mathcal D}=\lVert f\rVert_{1,\Lambda\setminus U}$ for every $f\in L^2(U^c)$. Consequently the optimal $\ell^1$-peel certificate for $W$ equals $\kappa_U(W)$ exactly.
*Proof.* "$\ge$" is Theorem 2.1. For "$\le$", $f=\sum_xf(x)\delta_x$ costs $\sum_{x\in\Lambda\setminus U}\lvert f(x)\rvert$, since off-layer points have charge $0$. $\square$

*Reading.* The point atoms already realise every "localised plus spread" split optimally, because off-layer points are free. So an $\ell^1$ peel cannot be a *theorem* that removes a hypothesis. It is a *normal form* of the problem: **bound $\sup_{f\in W}\lVert f\rVert_{1,\Lambda\setminus U}/\lVert f\rVert$.** The content lies entirely in certificates, which must bound this ratio **uniformly** over $W$. Stabilizer atoms matter only through such uniform bounds: $\lVert f\rVert_{\mathcal D}\le\sqrt{q/\lambda_w}\,\lVert f\rVert$, as below.

**Proposition 2.3 (certificates; the hierarchy). Proved.** Let $B'=(b_1,\dots,b_q)$ be linearly independent vectors in $L^2(U^c)$ with $W\subseteq\mathrm{span}B'$. They may be anything: restricted stabilizer states of any dimension, points, or other vectors. Let $c_i=\lVert b_i\rVert_{1,\Lambda\setminus U}$. Members with $c_i=0$ are junk and are handled by Prop 2.4(d); assume $c_i>0$. Let $G=\mathrm{Gram}(b_i)$, $G_w=\mathrm{Gram}(b_i/c_i)=C^{-1}GC^{-1}$ with $C=\mathrm{diag}(c_i)$, and $\lambda_w=\lambda_{\min}(G_w)$. Then
$$\kappa_U(W)\ \le\ \min\Big(\frac q{\lambda_w},\ \frac{\sum_ic_i^2}{\lambda_{\min}(G)}\Big).$$
*Proof.* Let $f\in W$. Write $f=\sum_ia_ib_i=\sum_i\beta_i(b_i/c_i)$ with $\beta_i=a_ic_i$. Then
$$\lVert f\rVert_{1,\Lambda\setminus U}\le\sum_i\lvert a_i\rvert c_i=\lVert\beta\rVert_1 .$$
- $\lVert\beta\rVert_1\le\sqrt q\lVert\beta\rVert_2\le\sqrt{q/\lambda_w}\,\lVert f\rVert$.
- $\lVert\beta\rVert_1\le\lVert a\rVert_2(\sum c_i^2)^{1/2}\le(\sum c_i^2/\lambda_{\min}(G))^{1/2}\lVert f\rVert$. $\square$

The weighted form is the natural one when charges vary by exponential factors, as in the gadgets of §3: pieces with tiny restricted charge are allowed a tiny restricted norm.

So the chain is
$$\mathrm{cap}(W;u'')\ \le\ \frac{\kappa_U(W)}N\ \le\ \frac{\sup_f\lVert f\rVert^2_{\mathcal D_{\rm fam}}}{N}\ \le\ \frac{\sum_ic_i^2}{N\lambda_{\min}(G)}\ \le\ \frac{q\,\varphi}{\lambda^\perp},$$
where $\mathcal D_{\rm fam}$ is the family's own restricted pieces. The fourth expression is 30's Lemma 1.2 with the **exact restricted charges** $c_i^2/N$. The last is 30's with the uniform charge $\varphi\ge\max_ic_i^2/N$. Referee 35's refutation of PCC lives entirely in the gap between the last two (§3). The double Haar chain lives in the gap between the second and third (§4).

**Proposition 2.4 (spatial versus spectral peels). Proved.** Let $W_1\subseteq W$ and $W_2=W\ominus W_1$.
- (a) For every orthogonal split, $\kappa(W)\le\kappa(W_1)+\kappa(W_2)$ (§1).
- (b) **Spectral split.** $W_2$ is spanned by $P_{W_1^\perp}b_i$, and certifying $\kappa(W_2)$ from the family costs a cross term:
$$\kappa(W_2)\ \le\ \frac1{\lambda_2}\Big(\big(\textstyle\sum_ic_i^2\big)^{1/2}+\sqrt{\lambda_{\max}(G_{B'})\,\kappa(W_1)}\Big)^2,\qquad \lambda_2=\lambda_{\min}(\mathrm{Gram}\,P_{W_1^\perp}B').$$
  The localised capture $\kappa(W_1)$ is multiplied by $\lambda_{\max}/\lambda_2$. If $\lambda_2$ is exponentially small, this is exactly 30 §4.3's compounding.
- (c) **Spatial split** ($W_1$ replaced by the restriction to a set $P$). $\mathbf 1_{P^c}$ is at once an orthogonal projection and a contraction for $\lVert\cdot\rVert_{1,\Lambda\setminus U}$, so
$$\kappa_{U\cup P}(\mathbf 1_{P^c}W)\ \le\ \Big(\sum_ic_i'^2\Big)\big/\lambda_{\min}(\mathrm{Gram}\,\mathbf 1_{P^c}B'),\qquad c_i'=\lVert\mathbf 1_{P^c}b_i\rVert_{1,\Lambda\setminus U}\le c_i,$$
  with **no cross term**, and $\sqrt{\kappa_U(W)}\le\sqrt{\lvert\Lambda\cap P\rvert}+\sqrt{\kappa_{U\cup P}(\mathbf 1_{P^c}W)}$.
- (d) **Junk peel.** If $J\subseteq W$ consists of vectors vanishing on $\Lambda\setminus U$, then $P_{J^\perp}$ leaves every vector unchanged on $\Lambda\setminus U$. So charges are preserved exactly, and $\kappa(W)=\kappa(W\ominus J)$. Pure-junk directions can always be peeled for free.

*Proof.*
- (b): $f=\sum a_iP_{W_1^\perp}b_i=\sum a_ib_i-P_{W_1}\sum a_ib_i$. Then $\lVert f\rVert_1\le\lVert a\rVert(\sum c_i^2)^{1/2}+\sqrt{\kappa(W_1)}\,\lVert\sum a_ib_i\rVert$, and $\lVert\sum a_ib_i\rVert^2\le\lambda_{\max}\lVert a\rVert^2$ with $\lVert a\rVert^2\le\lVert f\rVert^2/\lambda_2$.
- (c): the same computation with $P_{W_1}$ replaced by $\mathbf 1_P$, whose image is discarded: $\lVert\mathbf 1_{P^c}g\rVert_1\le\lVert g\rVert_1$.
- (d): $P_Jf$ vanishes on $\Lambda\setminus U$, so $f$ and $P_{J^\perp}f$ agree there. Since $\lVert P_{J^\perp}f\rVert\le\lVert f\rVert$, the supremum defining $\kappa$ is attained on $W\ominus J$. $\square$

**This is the answer to the task's "key technical issue".** A split of $W$ along eigenvectors of a localisation operator (route 23/26 style) is orthogonal, so (a) holds. But it certifies the spread part only with the cross term (b), which re-imports the conditioning of the spread part against the localised part. The only splits with no cross term are those by $\ell^1$-contractive orthogonal projections, i.e. **restrictions to sets** (c), plus the free junk peel (d). So the correct $\ell^1$ peel is **"enlarge $U$ by a set $P$, pay $\lvert\Lambda\cap P\rvert$"**: referee 35's PCC$'$ route. The novelty here is to combine it with exact charges, weights, $L=\emptyset$, and atoms of any dimension (Cor 2.5).

**Corollary 2.5 (certified $\ell^1$ peel). Proved.** Let $U$ contain all supports of pieces of dimension $\le T$. Let $P\subseteq U^c$ be any set and $U'=U\cup P$. Let $J\subseteq\mathbf 1_{U'^c}V_{\rm hi}$ be junk (vanishing on $\Lambda$). Let $B'$ be linearly independent vectors in $L^2(U'^c)$ (any atoms) whose span contains $(\mathbf 1_{U'^c}V_{\rm hi})\ominus J$, with charges $c_i=\lVert b_i\rVert_{1,\Lambda}$ and $\lambda_w$ as in Prop 2.3. Then for every $\lvert\sigma\rvert\le1$,
$$\mathrm{cap}(V;u_\sigma)\ \le\ \Big(\sqrt{\frac{\lvert\Lambda\cap U'\rvert}N}+\sqrt{\frac{\min(q/\lambda_w,\ \sum_ic_i^2/\lambda_{\min}(G))}N}\Big)^2 .$$
*Proof.* Theorem 1.3 with $U'$ (which also contains the low supports), Prop 2.4(d) to remove $J$, and Prop 2.3. $\square$

Tame classes can be added as extra orthogonal blocks: $\kappa$ of a tame class is $\le N\,\mathrm{cost}$ (Remark 1.4). Coupling them to the rest costs 30's $\lambda_0$, or the cross term of Prop 2.4(b). This is the one place where a non-spatial peel is unavoidable.

## 3. The gadgets: artefacts of the uniform charge and of the private factor

**Proposition 3.1 (point gadget, exact). Proved.** 35's point gadget ($g$ uniform on a $(T+1)$-flat $A$, low flats partitioning $A\setminus\{p\}$, $U=A\setminus\{p\}$):
- $\mathbf 1_{U^c}V_{\rm hi}=\mathbb C\delta_p$, so $\kappa_U=[p\in\Lambda]\le1$.
- In the **presented** basis $B'=\{\mathbf 1_{U^c}g\}$: $c=2^{-(T+1)/2}[p\in\Lambda]$ and $\lambda_{\min}(G)=2^{-(T+1)}$, so $c^2/\lambda=[p\in\Lambda]$. **Exact.**
- So the family has $\mathrm{cap}\le(\sqrt{D(T+1)/N}+\sqrt{1/N})^2$ by Cor 2.5 with $P=\emptyset$, with no re-basing and no enlargement of $U$.

**Proposition 3.2 (pair gadget, exact). Proved.** Let $g_+=2^{-(T+1)/2}\mathbf 1_A$ and $g_-=2^{-(T+1)/2}(-1)^\ell\mathbf 1_A$ with $\ell$ a nonconstant affine function on $A$, $A_0=A\cap\{\ell=0\}$, $A_1=A\cap\{\ell=1\}$, $p\in A_0$, and $U\supseteq A_0\setminus\{p\}$ with $U\cap A_1=\emptyset$.
- $\mathbf 1_{U^c}g_\pm=2^{-(T+1)/2}(\delta_p\pm\mathbf 1_{A_1})$, so $\mathbf 1_{U^c}V_{\rm hi}=\mathbb C\delta_p\oplus\mathbb C\mathbf 1_{A_1}$ orthogonally.
- By Prop 1.1 and subadditivity, $\kappa_U\le[p\in\Lambda]+\lvert A_1\cap\Lambda\rvert^2/2^T\le1+\rho_k$.
- Presented basis: $G=2^{-(T+1)}\begin{pmatrix}1+2^T&1-2^T\\1-2^T&1+2^T\end{pmatrix}$, eigenvalues $2^{-T}$ and $1$. The exact charges are $c_\pm=2^{-(T+1)/2}([p\in\Lambda]+\lvert A_1\cap\Lambda\rvert)$. So $\sum c^2/\lambda_{\min}=([p\in\Lambda]+\lvert A_1\cap\Lambda\rvert)^2\le(1+D(T))^2$.
- Re-based onto the atoms $\{\delta_p,\ 2^{-T/2}\mathbf 1_{A_1}\}$ (orthonormal, the second of dimension $T$), Prop 2.3 gives $\le1+\rho_k$. **Exact up to the constant.**

*$P$ disjoint copies* of either gadget are block-diagonal. $\kappa$ adds (subadditivity), so $\kappa\le P(1+\rho_k)$ and $\mathrm{cap}\le(\sqrt{PD(T+1)/N}+\sqrt{P(1+\rho_k)/N})^2$, linear in $P\le M$. With the private class present, 30 Thm 2.1 multiplies the second term by $6M$, which gives $M^2$. With $L=\emptyset$ (Remark 1.5) it does not.

**Proposition 3.3 (Lemma 7.2 is never an obstruction at tolerance $2^{-(T+1)}$). Proved.**
- (a) For every $f\ne0$, $\lVert f\rVert_1^2/\lVert f\rVert^2\ge1$. So Lemma 7.2 only ever proves $\lambda^\perp\le q2^{-(T+1)}\cdot r$ with $r\ge1$. It **never forces $\lambda^\perp<2^{-(T+1)}$.**
- (b) With $L=\emptyset$, $H_{\rm t}=\emptyset$ and 30's uniform charge $\varphi\le D(T)^22^{-T}/N$ (valid for $T\ge T_0(k)$): if some admissible $B'$ ($q\le M$) has $\lambda^\perp\ge2^{-(T+1)}/K$, then
$$\mathrm{cap}\ \le\ \Big(\sqrt{\lvert\Lambda\cap U\rvert/N}+\sqrt{2KM\,D(T)^2/N}\Big)^2 .$$
- (c) Hence the **weak-tolerance PCC** — PCC with $L=\emptyset$, optional enlargement of $U$ at layer cost $\le CM\,\mathrm{polylog}$, and $\lambda^\perp\ge2^{-(T+1)}/\mathrm{polylog}(n)$ — is **not** refuted by the point gadget, the pair gadget, or any number of disjoint copies ($\lambda^\perp=2^{-(T+1)}$ and $2^{-T}$ respectively, block-diagonal). At $T=\mathrm{polylog}$ it still implies $\chi_\delta(D^n_k)=\tilde\Omega(n^k)$ (by (b) and $\lvert\Lambda\cap U\rvert\le CM\,\mathrm{polylog}$).
- (d) *Weighted form.* In Prop 2.3's normalisation, the Lemma 7.2 argument gives, for every unit $f\in W$ supported on $\Lambda\setminus U$,
$$q/\lambda_w\ \ge\ 1/\lVert f\rVert_\infty^2,\qquad\text{and}\qquad 1/\lVert f\rVert_\infty^2\ \le\ \lVert f\rVert_1^2\ \le\ \kappa_U(W).$$
  **So in weighted form, the obstruction the Lemma 7.2 mechanism produces is never larger than the truth $\kappa$.**

*Proof.*
- (a): $\lVert f\rVert_2\le\lVert f\rVert_1$.
- (b): 30 Thm 2.1 with $L=\emptyset$ and $C_0=0$ gives $\sqrt{\mathrm{cap}}\le\sqrt{\lvert\Lambda\cap U\rvert/N}+\sqrt{q\varphi/\lambda^\perp}$, and $q\varphi/\lambda^\perp\le M\cdot D(T)^22^{-T}\cdot2^{T+1}K/N$.
- (c): Props 3.1–3.2 give the $\lambda^\perp$ values. The consequence: with $\lvert\Lambda\cap U\rvert\le CM\,\mathrm{polylog}$, $\mathrm{cap}\le C'M\,\mathrm{polylog}/N$, and $\mathrm{cap}\ge1-\delta^2$ forces $M\ge(1-\delta^2)N/(C'\,\mathrm{polylog})$.
- (d): write $f=\sum_i\beta_i(b_i/c_i)$. Then
$$1=\langle f,f\rangle=\sum_i\beta_i\langle b_i/c_i,f\rangle\le\lVert\beta\rVert_1\lVert f\rVert_\infty\le\sqrt{q/\lambda_w}\,\lVert f\rVert_\infty,$$
  using Hölder: $\lvert\langle b_i,f\rangle\rvert\le\lVert b_i\rVert_{1,\Lambda\setminus U}\lVert f\rVert_\infty$ for $f$ supported on $\Lambda\setminus U$. Finally $1=\lVert f\rVert^2\le\lVert f\rVert_1\lVert f\rVert_\infty$. $\square$

*Reading.* Referee 35's refutation of PCC used two lossy features of 30's Cor 2.2: the private factor $6M$ (which forced $\Psi\le F/M$) and the tolerance $2^{-T/2}$. Neither is intrinsic. Lemma 7.2 caps what localisation can do at $\lambda^\perp\approx2^{-(T+1)}$, and that level is affordable once $L=\emptyset$. **So localisation is not a real obstruction to PCC. The only ways a family can defeat the weak-tolerance PCC are ill-conditioning below $2^{-T}$ that survives every re-basing, or unavoidable $\kappa$.** The first is tested in §4.

## 4. Spread ill-conditioning: the double Haar chain

The task hoped that, once the localised part is peeled, the spread part is automatically $2^{-cT}$-conditioned for stabilizer pieces of dimension $>T$. In the presented basis this is false, even with **no low pieces and $U=\emptyset$**.

**Construction.** Take $n\ge2L-T$ and coordinates $x_1,\dots,x_n$. Put
- $A_T=\mathrm{span}(e_1,\dots,e_T)$;
- $A_j=A_T\oplus\mathrm{span}(e_{T+1},\dots,e_j)$ and $A'_j=A_T\oplus\mathrm{span}(e'_{T+1},\dots,e'_j)$ for $T<j\le L$, where $e'_i=e_{L-T+i}$ are fresh coordinates, so $A_i\cap A'_j=A_T$;
- $g_j=2^{-j/2}\mathbf 1_{A_j}$, $g'_j=2^{-j/2}\mathbf 1_{A'_j}$ (with $g'_T=g_T$);
- $\tau_j=2^{-j/2}(-1)^{x_j}\mathbf 1_{A_j}=\sqrt2g_{j-1}-g_j$ and $\tau'_j=2^{-j/2}(-1)^{x'_j}\mathbf 1_{A'_j}$, where $x'_j$ is the coordinate of $e'_j$.

The family is $\{\tau_j,\tau'_j:T<j\le L\}$: $2(L-T)$ stabilizer states, all of dimension $>T$.

**Proposition 4.1 (double Haar chain). Proved.**
- (a) $\langle\tau_i,\tau_j\rangle=\langle\tau'_i,\tau'_j\rangle=\delta_{ij}$ and $\langle\tau_i,\tau'_j\rangle=v_iv_j$ with $v_i=2^{(T-i)/2}$. So
$$G=\begin{pmatrix}I&vv^{\mathsf T}\\vv^{\mathsf T}&I\end{pmatrix},\qquad\lambda_{\min}(G)=1-\lVert v\rVert^2=2^{-(L-T)},$$
  attained at $(v,-v)$.
- (b) The bad direction is maximally spread:
$$\sum_jv_j(\tau_j-\tau'_j)=2^{(T-L)/2}(g'_L-g_L),\qquad\frac{\lVert g'_L-g_L\rVert_1^2}{\lVert g'_L-g_L\rVert^2}=2^{L+1}(1-2^{T-L}).$$
  So no localised part exists to peel. Lemma 7.2 gives nothing, and the presented $\lambda^\perp$ (with $U=\emptyset$, $H_{\rm t}=\emptyset$) is $2^{-(L-T)}$.
- (c) The family-dictionary certificate is exponentially lossy. If $A_T$ contains a layer point, then for $h_0=g_L-g'_L$, $\lVert h_0\rVert_{\mathcal D_{\rm fam}}\ge2^{(L-2T-2)/2}$ while $\lVert h_0\rVert\le\sqrt2$.
- (d) **Re-basing closes it.** $\mathrm{span}(\text{family})\subseteq Y=\mathrm{span}\{g'_L,\dots,g'_{T+1},g_T,g_{T+1},\dots,g_L\}$. $Y$'s Gram is the KMS matrix of ratio $r=2^{-1/2}$ along this path of length $2(L-T)+1$, so $\lambda_{\min}\ge(1-r)/(1+r)>0.1716$. By Cor 2.5 with $U=P=\emptyset$ and these atoms,
$$\kappa_\emptyset(V)\ \le\ \frac{(2(L-T)+1)\max c^2}{0.1716}\ \le\ 5.83\,(2(L-T)+1)\,\rho_k .$$
  This is linear in the number of pieces, i.e. no amplification.
- (e) **Tameness also closes it.** All pieces are characters on flats, so they are tame in $Q=1$ with blocks $\vec A_j$ of dimension $j>T$. With one class and $U=\emptyset$, 30's $\lambda_0=1$.

*Proof.*
- (a): Haar orthogonality within a chain, as in 35 §5.2. Across chains, $A_i\cap A'_j=A_T$, where $\tau_i\equiv2^{-i/2}$ and $\tau'_j\equiv2^{-j/2}$ ($x_i=x'_j=0$ there), so $\langle\tau_i,\tau'_j\rangle=2^T2^{-(i+j)/2}=v_iv_j$. The spectrum of $\begin{pmatrix}I&vv^{\mathsf T}\\vv^{\mathsf T}&I\end{pmatrix}$ is $1\pm\lVert v\rVert^2$ on $(v,\pm v)$ and $1$ elsewhere. Finally $\lVert v\rVert^2=\sum_{i=T+1}^L2^{T-i}=1-2^{T-L}$.
- (b): 35's telescoping $\sum_jv_j\tau_j=g_T-2^{(T-L)/2}g_L$, and the same for the primed chain; subtract. $A_L\cap A'_L=A_T$, so $g_L-g'_L$ has modulus $2^{-L/2}$ on $A_L\triangle A'_L$ (of size $2(2^L-2^T)$) and vanishes elsewhere.
- (c): the family is independent, so the representation of $h_0$ is unique: $h_0=-2^{(L-T)/2}\sum_jv_j(\tau_j-\tau'_j)$. Its cost is $2^{(L-T)/2}\sum_jv_j(c_j+c'_j)\ge2^{(L-T)/2}v_{T+1}c_{T+1}$ with $c_{T+1}=\lvert A_{T+1}\cap\Lambda\rvert2^{-(T+1)/2}\ge2^{-(T+1)/2}$.
- (d): $\tau_j=\sqrt2g_{j-1}-g_j$ gives the containment. $\langle g_i,g_j\rangle=2^{-\lvert i-j\rvert/2}$ within a chain and $\langle g_i,g'_j\rangle=2^{-((i-T)+(j-T))/2}$ across, which is $r$ to the power of the path distance. The KMS symbol $(1-r^2)/(1-2r\cos\vartheta+r^2)\ge(1-r)/(1+r)$ bounds $\lambda_{\min}$ of every finite section. The charges are $c=\lVert g\vert_\Lambda\rVert_1$ with $c^2=\lvert A\cap\Lambda\rvert^22^{-\dim A}\le\rho_k$.
- (e): 10 Thm 1.4's hypothesis holds with $R_j=\vec A_j$. $\square$

**Remark 4.2 (twisted double Haar). Sketch.** Replace $\tau'_j$ by $D_q\tau'_j$, where $D_q=(-1)^{q(x')}$ for a nondegenerate quadratic form $q$ in the primed coordinates only.
- $q$ vanishes on $A_T$, so every cross inner product is unchanged, and so is the Gram: $\lambda_{\min}=2^{-(L-T)}$ still.
- A single frame no longer tames both chains (the $Q=1$ radicals of the twisted pieces lose the primed directions). Two classes (frames $1$ and $D_q$) have $\lambda_0\approx2^{-(L-T)}$, by the same near-dependence. So 30's tame route needs $L-T\lesssim T$. This part is a Sketch: I did not check every frame.
- **Re-basing still works (Proved):** the twisted path $D_qg'_L,\dots,D_qg'_{T+1},g_T,\dots,g_L$ has the same Gram as in (d), since $D_q$ is unitary, fixes $g_T$'s support pointwise up to sign $+1$, and the cross terms live on $A_T$.

*Consequences.*
- (i) **"Spread part automatically $2^{-cT}$-conditioned" is Refuted** for the presented family. It fails even at $U=\emptyset$, with every piece of dimension $>T$ and no localisation at all.
- (ii) Any correct PCC-type statement must **re-base the spread part**, onto atoms outside the family. In the exact form (Cor 2.5 with an arbitrary dictionary) re-basing is built in. The obstruction then disappears, and what remains is $\kappa$ itself (Prop 2.2).
- (iii) The mechanism is the Haar telescoping: two orthonormal families whose spans share one vector ($g_T$) up to an exponentially small correction. Referee 35's Haar chain is the special case in which one of the two families is replaced by low pieces. So "bad conditioning from low covers" and "bad conditioning between high pieces" are the **same** phenomenon. The $U$-restriction is not essential.
- (iv) Route 36's proportionality parts (next section) re-base the double Haar chain automatically: its parts are the shells of both chains plus $A_T$, all flats of dimension $\ge T$, so they are coarse.

## 5. Coarse cells plus shattered region: the hybrid asked for after route 36

Route 36 Thm 2.1: the proportionality parts $\alpha$ of $U^c$ (same covering set of high pieces, same pairwise phase ratios) carry orthonormal atoms $b_\alpha$ with $\lvert b_\alpha\rvert=\lvert\alpha\rvert^{-1/2}\mathbf 1_\alpha$, and every high piece is a combination of them on $U^c$. In the present language this is Prop 2.3 with $\lambda=1$:
$$\kappa_U(\mathbf 1_{U^c}V_{\rm hi})\ \le\ \sum_\alpha\frac{\lvert\alpha\cap\Lambda\rvert^2}{\lvert\alpha\rvert}=:K(\mathcal P).$$
Here the parts are those of **all** high pieces, tame or not. The point is that a part's charge $\lvert\alpha\cap\Lambda\rvert^2/\lvert\alpha\rvert$ never exceeds its coverage $\lvert\alpha\cap\Lambda\rvert$. So a part is never worse off charged as a part than absorbed into $U$.

**Lemma 5.1 (spatial subadditivity). Proved.** For any partition $U^c=C\sqcup R$ and any subspace $W\subseteq L^2(U^c)$,
$$\sqrt{\kappa_U(W)}\ \le\ \sqrt{\kappa_U(\mathbf 1_CW)}+\sqrt{\kappa_U(\mathbf 1_RW)} .$$
*Proof.* $\lVert f\rVert_{1,\Lambda\setminus U}=\lVert\mathbf 1_Cf\rVert_1+\lVert\mathbf 1_Rf\rVert_1\le\sqrt{\kappa_C}\lVert\mathbf 1_Cf\rVert+\sqrt{\kappa_R}\lVert\mathbf 1_Rf\rVert$, since $\mathbf 1_Cf\in\mathbf 1_CW$ and $\mathbf 1_Rf\in\mathbf 1_RW$. Both restricted norms are $\le\lVert f\rVert$. $\square$

(Cauchy–Schwarz even gives $\kappa\le\kappa_C+\kappa_R$.) **No conditioning between the two regions enters.** This is the decisive difference from coupling $\{b_\alpha\}$ to a tame span "modulo" something, the hybrid route 36 left open: done spatially, there is no "modulo".

**Theorem 5.2 (cell/shattered hybrid). Proved.** Fix $U\supseteq$ low supports, and let $C$ be any union of proportionality parts ("coarse region") and $R=U^c\setminus C$ ("shattered region"). Split the high pieces into tame classes $C_1,\dots,C_p$ (costs $\mathrm{cost}_i$, $C_0=\sum\mathrm{cost}_i$) and bad pieces $H_{\rm b}$. For every $\lvert\sigma\rvert\le1$,
$$\sqrt{N\,\mathrm{cap}(V;u_\sigma)}\ \le\ \sqrt{\lvert\Lambda\cap U\rvert}+\sqrt{K_C}+\sqrt{\kappa_R},\qquad K_C=\sum_{\alpha\subseteq C}\frac{\lvert\alpha\cap\Lambda\rvert^2}{\lvert\alpha\rvert},$$
where $\kappa_R:=\kappa_U(\mathbf 1_RV_{\rm hi})$ satisfies **either** of the following.
- (a) *Conditioning on $R$ only.* Apply 30 Thm 2.1 / Prop 2.4(b) with $U$ replaced by $U\cup C$:
$$\kappa_R\ \le\ \frac{NC_0}{\lambda_{0,R}}+\frac1{\lambda^\perp_R}\Big(\big(\textstyle\sum_{b\in H_{\rm b}}c_{b,R}^2\big)^{1/2}+\sqrt{\lambda_{\max}\,NC_0/\lambda_{0,R}}\Big)^2,$$
  with $c_{b,R}=\lVert\mathbf 1_Rb\rVert_{1,\Lambda}$, and $\lambda_{0,R},\lambda^\perp_R$ being 30's $\lambda_0,\lambda^\perp$ computed on the spatial shell $R$ (Lemma 2.3 of 30 with $U^c$ replaced by $R$). The weighted form of Prop 2.3 may replace the bad term.
- (b) *Conditioning on all of $U^c$, charges on $R$ only.* With 30's $\lambda_0,\lambda^\perp$ on $U^c$,
$$\sqrt{\kappa_R}\ \le\ \sqrt{NC_0/\lambda_0}+\frac1{\sqrt{\lambda^\perp}}\Big(\big(\textstyle\sum_bc_{b,R}^2\big)^{1/2}+\sqrt{\lambda_{\max}NC_0/\lambda_0}\Big).$$

*Proof.*
- The first display is Theorem 1.3 plus Lemma 5.1 with $W=\mathbf 1_{U^c}V_{\rm hi}$.
- $\kappa_U(\mathbf 1_CW)\le K_C$: on $C$, every high piece is a combination of the orthonormal $b_\alpha$, $\alpha\subseteq C$ (36 Thm 2.1, first bullet of its proof). Apply Prop 2.3.
- (a): $\mathbf 1_RV_{\rm hi}=\mathbf 1_RE_{\rm t}\oplus W_R$, with $W_R$ the peel of $\mathbf 1_RH_{\rm b}$. Orthogonal subadditivity, Remark 1.4 on $\mathbf 1_RE_{\rm t}$ (the Fourier bound holds for the sub-target $\mathbf 1_Ru_\sigma$, and $\nu(e)\le\lVert\mathbf 1_Re\rVert^2/\lambda_{0,R}$), and Prop 2.4(b) on $W_R$.
- (b): let $f=\mathbf 1_{U^c}v$ be a unit vector. Split $f=f_{\rm t}+f_{\rm b}$ orthogonally along $Z_0=L^2(U)+E_{\rm t}$, with $f_{\rm t}=\mathbf 1_{U^c}e$, $\nu(e)\le1/\lambda_0$, and $f_{\rm b}=\sum_ba_b(\mathbf 1_{U^c}b-P\,\mathbf 1_{U^c}b)$, $\lVert a\rVert^2\le1/\lambda^\perp$. Then bound $\lVert\mathbf 1_Rf_{\rm t}\rVert_1$ by Remark 1.4 and $\lVert\mathbf 1_Rf_{\rm b}\rVert_1$ as in Prop 2.4(b), with charges restricted to $R$. $\square$

**What the hybrid does, on the known families.** All Proved, using the cited refereed or route-36 computations.

| Family | $C$ (coarse cells) | $R$ (shattered) | certificate on $R$ |
|---|---|---|---|
| gadgets, Haar, $\Z_4$ ladders, staircase (36 §2.3) | shells, sheets | isolated points ($\le1$ layer point each) | coverage |
| double Haar (§4) | both shell families and $A_T$ | $\emptyset$ | none needed |
| radical ladder (30 §3.3) | $\emptyset$ | the flat $A$ | (a) with $H_{\rm t}=\emptyset$, KMS $\lambda^\perp_R\ge\tfrac13$ |
| Kerdock / $\mu$ phases on a $d$-flat | large joint level sets, if any | small level sets | Gershgorin, $\lambda^\perp_R\ge1-\mu2^{-d/2}$ on $R\subseteq A$ (see below) |
| route 25 family 4.9, route 29 Thm 5.4 | $\emptyset$ | essentially all layer-bearing points | (b) with the tame classes of 25/29 ($\lambda_0$ as there) |
| 16/15, 32/31 | the 9-flat level sets | — | exact (35) |

*Kerdock caveat.* Gershgorin on $R$ needs the restricted Gram. For pieces on one flat $A$ with $R\subseteq A$, the entries of the restricted Gram are partial Gauss sums over $R$, not the full ones. They are only $\le\lvert R\rvert2^{-d}$ trivially. So (a) needs $\lvert R\rvert$ small or a partial-Gauss-sum bound: this is round 21's "global uncertainty" issue. Using (b) instead, conditioning is on all of $U^c$. If $A\cap U=\emptyset$, Gershgorin gives $\lambda^\perp\ge1-\mu2^{-d/2}$ there, and $\kappa_R\le\mu\lvert A\cap R\cap\Lambda\rvert^22^{-d}/(1-\mu2^{-d/2})$. So **(b) closes Kerdock clusters of size $\mu\ll2^{d/2}$ with charges only on $R$** (Proved).

**Reading.** Theorem 5.2 is the exact combination route 36 asked for.
- Coarse parts cost their part charge.
- The shattered region costs either tame Fourier costs and conditioning *on $R$* (a), or charges *on $R$* with conditioning on $U^c$ (b).
- The two regions never interact.

The residual is sharpened accordingly:

**Residual (R$^\ast$).** A counterexample needs a shattered region $R$ (parts of size $<s_0=n^{O(k)}$) carrying $\Omega(N)$ layer points (36 Cor 2.2) on which, **simultaneously**,
- (i) no tame grouping has $\lambda_{0,R}\ge2^{-X}$ (version (a)), or $\lambda_0\ge2^{-X}$ on $U^c$ (version (b));
- (ii) the bad pieces' $R$-charges $\sum_bc_{b,R}^2$ are not absorbed by the available $\lambda^\perp$;
- (iii) no re-basing onto other atoms (Prop 2.3, any dictionary) fixes (ii).

A piece $b$ on $A_b$ meets $R$ in $\lvert A_b\cap R\rvert$ points, all in parts of size $<s_0=n^{O(k)}$. So the other pieces' supports and phase ratios cut $A_b\cap R$ into $\ge\lvert A_b\cap R\rvert/s_0$ distinct signatures. Since $R$ must carry $\Omega(N)$ layer points and each flat carries $\le D(d)$ of them, the pieces carrying $R$'s layer mass are **mutually crowded on $R$**, unless their $R$-portions are tiny (then coverage $D(T+O(\log n))$ each pays). This is route 21's (K) (crowded wild clusters), now localised to the shattered region. **Sketch** (the "tiny portion" alternative is not quantified).

## 6. What PCC$''$ is, and a necessary condition for the whole approach

**Conjecture 6.1 (PCC$''$, layer-$\ell^1$ form).** Let $M\le n^{2+\epsilon}$ and $T\ge C_k\log^2n$. Every family of $M$ stabilizer states admits $U\supseteq$ (supports of pieces of dimension $\le T$) with $\lvert\Lambda\cap U\rvert\le CM\,\mathrm{polylog}(n)$ and
$$\kappa_U(\mathbf 1_{U^c}V_{\rm hi})\ \le\ CM\,\mathrm{polylog}(n).$$
- By Theorem 1.3 it implies $\max_\sigma\mathrm{cap}_M(u_\sigma)\le C'M\,\mathrm{polylog}/N$, hence $\chi_\delta(D^n_k)=\tilde\Omega(n^k)$ and $\chi(T^{\otimes m})=\tilde\Omega(m^3)$ (Proved conditional).
- By Prop 2.2 it is exactly what an optimal $\ell^1$ peel must certify. By Theorem 5.2 and 36 Thm 2.1 it holds whenever the shattered region carries $\le CM\,\mathrm{polylog}$ layer points, or is certified by tame classes / conditioning at tolerance $2^{-T}/\mathrm{polylog}$ (Prop 3.3).
- It is implied by 35's PCC$'$ **with $L=\emptyset$ and tolerance $2^{-(T+1)}/\mathrm{polylog}$** (Prop 3.3(b)), and it is strictly weaker (§4: no conditioning in the presented family is required).
- **Status: Open.** Tested with no violation on everything in the §5 table, which covers every family the task lists.

**Question 6.2 (phase-blind barrier).** For $\sigma:\Lambda_k\to\{\lvert z\rvert=1\}$ let $\psi_\sigma=N^{-1/2}\sigma\mathbf 1_{\Lambda_k}$. By Prop 1.2, every bound proved in round 23, and anything provable inside the Thm 2.1 / $\kappa$ framework, bounds $\mathrm{cap}_M(\psi_\sigma)$ for all $\sigma$ at once. So:

*If some $\sigma$ has $\chi_\delta(\psi_\sigma)\le n^{2}$ (at constant $\delta$), no phase-blind method can prove $\chi_\delta(D^n_k)\ge n^{2+\epsilon}$.* (Proved: the contrapositive of Prop 1.2.)

What is known:
- If $\sigma$ is the restriction of a stabilizer phase $i^{\ell}(-1)^q$, then $\psi_\sigma=D\psi_1$ with $D$ a diagonal Clifford, so $\chi_\delta(\psi_\sigma)=\chi_\delta(D^n_k)$. No information.
- The fidelity $F$ and every coverage count are target-phase-free, so all such bounds apply equally to $\psi_\sigma$. The pieces' own phases do enter fully, through Gram entries and Gauss sums. Only the **target's** phase is ignored, and $\sigma$ is exactly that phase.
- Nothing is known about non-Clifford $\sigma$, e.g. $\sigma(x)=e^{i\pi c(x)/4}$ with $c$ cubic. Such a $\psi_\sigma$ could a priori have much smaller stabilizer rank than $D^n_k$ (a non-Clifford diagonal can both raise and lower rank).

**Recommendation.** Before investing further in PCC-type conditioning, run the cheap sanity test: route 01's annealer with the target $\psi_\sigma$ and $\sigma$ optimised jointly (or $\sigma$ from $T$-type cubic phases), at $k=3$, $n\le20$. If $\min_\sigma\chi_\delta(\psi_\sigma)$ grows visibly slower than $\chi_\delta(D^n_3)$, the phase-blind framework is capped and the round must use Gauss-sum phases on the flat target itself.

## 7. Tests (summary; all Proved unless marked)

| Family | presented $\lambda^\perp$ | $\kappa$ certificate | where |
|---|---|---|---|
| point gadget (35) | $2^{-(T+1)}$ | $\le1$, exact in the presented basis with exact charge | Prop 3.1 |
| pair gadget (35) | $2^{-T}$ | $\le1+\rho_k$ (atoms $\delta_p$, $\mathbf 1_{A_1}$); presented $\le(1+D(T))^2$ | Prop 3.2 |
| $P$ disjoint gadgets | same | $\le P(1+\rho_k)$, linear | §3 |
| Haar chain (35 §5.2) | $2^{-(L-T)}$ | shells (orthonormal), $\le(L-T)\rho_k$ | 35, 36, Cor 2.5 |
| double Haar (new) | $2^{-(L-T)}$, $U=\emptyset$, spread | uniform path, $\le5.83(2(L-T)+1)\rho_k$; also tame in $Q=1$ | Prop 4.1 |
| twisted double Haar | $2^{-(L-T)}$ | twisted path, same bound; tameness fails (Sketch) | Remark 4.2 |
| nested ladders, KMS $2^{-1/2}$ | $\ge0.1716$ | shells | 30 §3.4, 36 §2.3 |
| radical ladder | $\ge\tfrac13$ | Thm 5.2(a), $R=A$ | 30 §3.3 |
| Kerdock, $\mu\ll2^{d/2}$, $A\cap U=\emptyset$ | $\ge1-\mu2^{-d/2}$ | Thm 5.2(b) | §5 |
| 16/15, 32/31 | $\tfrac{15}{16}$, as in 35 | exact | 35 §2.2 |
| route 25 family 4.9, route 29 Thm 5.4 | via tame classes | Thm 5.2(b) with 25/29's classes, $R$ = everything | 25, 29 (refereed 31, 34) |

## Hand-back

**Unconditional $\tilde\Omega(m^3)$: NOT obtained.** The best exponent is unchanged.

**Main results.**
1. **Proved, Prop 1.1 + Prop 1.2 (phase-blindness).**
   - Every round-23 capture bound (30 Thm 2.1, Lemma 1.2, 10 Thm 1.4, the private lemma, coverage) holds for every target phase $\sigma$ on the layer.
   - The worst-phase capture of a subspace is exactly $\kappa_U(W)/N$, where $\kappa_U(W)=\sup_{f\in W}\lVert f\rVert^2_{1,\Lambda\setminus U}/\lVert f\rVert^2$.
2. **Proved, Theorem 1.3 (frame-free, basis-free window-free hybrid).** $\mathrm{cap}\le(\sqrt{\lvert\Lambda\cap U\rvert/N}+\sqrt{\kappa_U(\mathbf 1_{U^c}V_{\rm hi})/N})^2$. 30's $\Psi$, 36's part charge and all conditioning numbers are certificates for $\kappa_U$.
3. **Proved, Theorem 2.1 / Prop 2.2 (the $\ell^1$ peel, exact form).**
   - Mixed "points + arbitrary stabilizer atoms" decompositions bound $\kappa$ with no orthogonality, no basis and no conditioning number.
   - With point atoms the bound is **equal** to $\kappa$. So PCC$''$ has no content beyond $\kappa_U\le CM\,\mathrm{polylog}$ (Conj 6.1).
   - Prop 2.3: weighted certificates $\kappa\le\min(q/\lambda_w,\sum c_i^2/\lambda_{\min})$ with exact restricted charges.
4. **Proved, Prop 2.4 (why the split must be spatial).**
   - Spectral splits are orthogonal, but certifying the spread part re-imports $\lambda_{\max}\kappa_{\rm loc}/\lambda_2$ (the compounding of 30 §4.3).
   - Restrictions to sets are both orthogonal and $\ell^1$-contractive, so they have no cross term. Pure-junk directions peel for free.
   - The correct $\ell^1$ peel is therefore "enlarge $U$, or charge by parts".
5. **Proved, §3: referee 35's refutation of PCC is an artefact.**
   - With exact restricted charges both gadgets pass in the presented basis ($\le1/N$, $\le(1+D(T))^2/N$).
   - With $L=\emptyset$ (Remark 1.5) the private factor $6M$ disappears.
   - Lemma 7.2 can never force $\lambda^\perp<2^{-(T+1)}$ (Prop 3.3), which is affordable. So **PCC with $L=\emptyset$ and tolerance $2^{-(T+1)}/\mathrm{polylog}$ is not refuted**, and it still gives $\tilde\Omega(n^k)$.
6. **Refuted: "the spread part is automatically $2^{-cT}$-conditioned".** The double Haar chain (Prop 4.1) has $U=\emptyset$, $2(L-T)$ pieces all of dimension $>T$, presented $\lambda_{\min}=2^{-(L-T)}$, and a maximally spread bad direction. It is closed by re-basing onto the uniform path ($\kappa\le5.83(2(L-T)+1)\rho_k$), by tameness in $Q=1$, or by route 36's parts. A twisted variant defeats one-frame tameness (Sketch) but not re-basing. So re-basing is essential, and the $U$-restriction was never the source of ill-conditioning.
7. **Proved, Theorem 5.2 (coarse/shattered hybrid, the coordinator's request after 36).**
   - $\sqrt{N\mathrm{cap}}\le\sqrt{\lvert\Lambda\cap U\rvert}+\sqrt{K_C}+\sqrt{\kappa_R}$: coarse parts pay 36's part charge; the shattered region $R$ is certified separately.
   - On $R$: either tame costs and conditioning **on $R$ only** (a), or conditioning on $U^c$ with bad charges **counted only on $R$** (b).
   - The regions do not interact (spatial subadditivity, Lemma 5.1). So the "$\lambda^\perp$ of $\{b_\alpha\}$ modulo the tame span" that 36 left open is **not needed**.
   - It closes every listed family (§7 table), including Kerdock via (b) and route 25/29 via tame classes.
8. **Residual (R$^\ast$), sharpened.** A counterexample needs $\Omega(N)$ layer points in parts of size $n^{O(k)}$ (36 Cor 2.2), on which tame groupings are $2^{-T}$-ill-conditioned and no re-basing absorbs the $R$-charges. Heuristically this means crowded wild clusters (21's (K)) localised to $R$ (Sketch).
9. **Question 6.2 (new barrier; the contrapositive is Proved).** If some target phase $\sigma$ gives $\chi_\delta(N^{-1/2}\sigma\mathbf 1_{\Lambda_k})\le n^2$, no round-23-style (phase-blind) method can beat the record. This is untested. Stabilizer-phase $\sigma$ are Clifford-equivalent to $D^n_k$ (no information). Non-Clifford $\sigma$ are open.

**Best exponent.** Unconditional: unchanged. Conditional on Conj 6.1 (equivalently, on certifying $\kappa_R$ on the shattered region): $\chi_\delta(D^n_k)=\tilde\Omega(n^k)$ and $\chi(T^{\otimes m})=\tilde\Omega(m^3)$.

**Next steps.**
1. **Cheap numerics for Q 6.2** (decisive for the whole framework): route 01's annealer with target $\psi_\sigma$, $\sigma$ optimised or $T$-type cubic phases, $k=3$, $n\le20$. If $\min_\sigma\chi_\delta(\psi_\sigma)$ scales like $n^{\le2}$, abandon phase-blind conditioning and use target phases.
2. A referee for Theorem 1.3, Prop 2.4, Prop 3.3 and Theorem 5.2. Each is short. The substantive checks are Prop 3.3(b) (the $L=\emptyset$ bookkeeping) and Thm 5.2(b).
3. Attack $\kappa_R$ directly on the shattered region. By 36 Cor 2.2 its parts have size $n^{O(k)}$, so each heavy piece is cut there into $\ge\lvert A\cap R\rvert/n^{O(k)}$ signatures. The natural target is a **partial-Gauss-sum / uncertainty bound for restricted Grams on $R$** (round 21's "global uncertainty statement"), which is what Thm 5.2(a) needs for Kerdock-type clusters.
4. Retire "PCC" and "PCC$'$" as named targets in favour of Conj 6.1 plus the certificate menu (parts, tame costs, weighted conditioning with exact charges). Keep 35's Lemma 7.2 only as the statement that localisation costs at most $\lambda^\perp\approx2^{-(T+1)}$.

**Needs from other routes.**
- Route 36: confirm that its parts may be formed from **all** high pieces, tame ones included, when $L=\emptyset$. I used this in Thm 5.2; the proof of 36 Thm 2.1 does not use heaviness.
- Route 01 or the coordinator: the Q 6.2 numerics.
- Referee: as in next step 2.
