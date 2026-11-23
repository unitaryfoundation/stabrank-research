# Round 59, referee 06: line 03 (choice of decomposition)

Status: DONE. Referee of `03-choice-of-decomposition.md` and cards S38680–S38687. No Statement is wrong, so no card is superseded and no new card is written (S38790–S38819 unused).
- **Correct:** S38680, S38681, S38684, S38686, S38687 (wording remarks only).
- **Correct with fixes** (Description and line text; Statement correct): S38682, S38683, S38685.
- **Gap (line text, not a Statement):** the "kill form" of the Pauli-pair route is not proved. The killed space $\Pi^{\mp}_PY_P(V)$ need not be spanned by stabilizer states (explicit two-qubit counterexample, §1.3). So (S1) of §2.3 and the hand-back's "which gives even BK" hold in kernel form only. The kill form needs the hypothesis on the stabilizer part $Y^\Sigma_P(V)=\mathrm{span}\{s\in\Sigma(V):Ps\in V\}$.
- **Transfer principle (S38683):** correct in its precise form, Theorem 1.4 with $\kappa_0<\delta'K$. The claim that "the one stall consequence that does not transfer is the size bound" is too narrow: every rank-drop bound fails to transfer, including the sub-web rank-drop sums of S38681(3). With line 04's S38721 the barrier concerns only high steps; at stall steps BK$^*_{\dim}$ is TG$'$.
- **S38685 as a target:** the $\ell$-block form of S38721(i) gives BK$^*_{\dim,\ell}\iff$ TG$''$ $\wedge$ (its restriction to $\ell$-high steps). So it is never easier than TG$''$ (S38297), and TG$''$ is the smaller statement that finishes.
- Strengthening (optional, PROVED below): S38684 holds with $K\ge2^{n-1}-n$ in place of $\binom n3$, so the constraints $\epsilon<1$ and $m\ge88^{1/(1-\epsilon)}$ can be replaced by $m\ge33$, for every $\epsilon\in(0,1]$.

## 0 Inputs read

- `attacks/round59-bk-star/00-brief.md`; `03-choice-of-decomposition.md` (full); all eight cards in `cards-03/` (full).
- Round 58: `cards-08/S38501-…`, `cards-08/S38502-…` (full); `08-referee-03.md` (full: S38331 (i)–(iii), RB, S38500, BK$^*$); `01-near-full-rigidity.md` (full: Lemma C, Theorems F, S, R); `02-tower-across-heights.md` (full: TG$''$ S38297, S38298); `07-referee-02.md` lines 1–109 (S38297/S38298 verdicts); `README.md`.
- Line 04 for context: `cards-04/S38721-…` (full). I did not read `04-calibration-adversary.md` itself.
- Ledger: `INDEX.md` rows S0001–S0206 and S0364–S0481. Cards [[S0122]], [[S0141]], [[S0316]], [[S4221]] (full).
- Not read: the card files of S38297 and S38298, which I checked against the line-02 text and referee 07 (both Correct). Also not read: S0057, S0380, S0120 and S0136 beyond their INDEX titles. Line 03 uses none of them beyond counting, and I do not either.
- Method: every proof re-derived by hand. Small examples: $W_3$ (R empty) for Lemma 1.3, $T\otimes T$ for S38680–S38683, and a two-qubit counterexample for the stabilizer-spanning claim. No code, no numerics beyond hand arithmetic, nothing 2-adic, nothing NORM-BASED.

## 1 Checks

### 1.1 S38680 (span form, symmetries)

Notation as in the line: $V=\mathrm{span}\,T$ for an optimal $T$, $K=\chi(\Phi)$, $\kappa_V(F)=\dim(V\cap\ker F)$, $\mathcal M$ = admissible $F$ with $\chi(F\Phi)\ge g=\chi(\Psi)$.

- **Independence.** An optimal $T$ is independent: otherwise a basis of $\mathrm{span}\,T$ chosen inside $T$ has fewer than $K$ members and still spans $\Phi$. So $\dim V=K$. ✓
- **(1) Span form.** $F(V)=\mathrm{span}\{Ft\}$. One representative per ray of the nonzero $Ft$ spans it, so the number of rays is at least $\dim F(V)$. $F\Phi=\sum c_tFt\in F(V)$, and a basis of $F(V)$ can be taken among stabilizer states (the nonzero $Ft$), so $\chi(F\Phi)\le\dim F(V)$. Rank–nullity on $V$ gives $\kappa_V(F)\le K-\chi(F\Phi)$. ✓
  - BK$^*\Rightarrow$ BK$^*_{\dim}$: at most $(1-\delta')K$ rays gives $\dim F(V)\le(1-\delta')K$. ✓
  - BK$^*_{\dim}\Rightarrow$ TG$'$ at that step: $g\le\dim F(V)\le(1-\delta')K$, i.e. $K\ge(1+\delta)g$. ✓
- **Near-optimal spans** (line Thm 1.1(2), card Description). If $\dim V'\le(1+\eta)K$ and $\kappa_{V'}(F)\ge\delta'\dim V'$, then $g\le\dim F(V')\le(1-\delta')(1+\eta)K$. This is a gain factor $>1$ iff $(1-\delta')(1+\eta)<1$ iff $1+\eta<1+\delta$, i.e. $\eta<\delta$. Since $\delta'<\delta$, remark 1's $\eta<\delta'$ suffices. The factor obtained is $\frac1{(1-\delta')(1+\eta)}$, not $1+\delta$ ("adjusted constants"). ✓
  - "Enlarging never helps" means the certificate $\dim F(V')$ can only grow with $V'$. ✓
- **(2) Exchange.** A basis $T'\subseteq\Sigma(V)$ has $K$ members and spans $\Phi$, and every coefficient is nonzero (else $\chi(\Phi)<K$). So $T'$ is optimal with span $V$. ✓
  - Ray-count remark: the $Ft'$ are stabilizer states of $F(V)$ or $0$, so they lie on at most $|\Sigma(F(V))|$ rays. ✓
- **(3) $\Phi$-fixing maps.** $A$ admissible with $A\Phi=\lambda\Phi\ne0$. $AV=\mathrm{span}\{At\}$ is stabilizer-spanned and contains $\Phi$, so $K\le\dim AV\le\dim V=K$. Hence $A|_V$ is injective, the $At$ are nonzero and independent, and $\{At\}$ is an optimal decomposition. ✓
  - For $v\in V$: $FAv=0$ iff $Av\in AV\cap\ker F$. With $A|_V:V\to AV$ an isomorphism, $\dim(V\cap\ker FA)=\dim(AV\cap\ker F)$. ✓
  - $FA$ is admissible (a composition of admissible maps), and $\chi(FA\Phi)=\chi(\lambda F\Phi)=\chi(F\Phi)$. ✓
  - Equality for invertible Clifford symmetries: apply the inequality to $A^{-1}$ and $AV$. ✓
- **Examples checked.**
  - $D_G$, CZ networks on a block: $\sum_{ab\in G}x_ax_b=0$ on unit vectors.
  - $S^{\otimes m}$: phase $i$ on every unit vector.
  - $\frac12(I-Z^{\otimes m})$: $W_m$ has odd weight. It is a Pauli projector, so it is admissible.
  - Permutations.
  - Extra, not in the line: the complete bipartite CZ network between two blocks, $(-1)^{(\sum_{B_1}x)(\sum_{B_2}x)}$, is $-1$ on every pair of unit vectors. So it is a cross-block Clifford symmetry of the tower. The brief's "cross-block CZ is not a symmetry" holds for a single CZ only. Theorem 1.1(4) covers it anyway, so nothing changes.
- **(4) Two optimal spans.** If $\Phi\in U=\mathrm{span}\,\Sigma(V\cap V')$, then $K\le\dim U\le\dim(V\cap V')\le K$, which forces $V=V\cap V'=V'$. ✓
- **$T\otimes T$.** $(|0\rangle+\omega|1\rangle)^{\otimes2}=(|00\rangle+i|11\rangle)+\omega(|01\rangle+|10\rangle)$ with $\omega=e^{i\pi/4}$, and $K=g=2$. So $\kappa=0$ for every $F$ of image rank $\ge2$. ✓
- **Wording.** The card's Description "For the tower these are: …" should read "These include: …". The list is not proved complete; see the bipartite example above.

**Verdict: Correct.**

### 1.2 S38681 (sub-web calculus, collapse, rank drop)

- **(1) Union of optimal decompositions of the sub-sums.**
  - By [[S0141]] (checked: its last clause) $\chi(w_i)=|W_i|$. The union of chosen optimal decompositions of the $w_i$ therefore has $\sum_i|W_i|=K$ members and sums to $\Phi$, so it is optimal.
  - An optimal family is independent: a repeated ray across two parts would be a dependence. So $V'=\bigoplus_iV_i'$.
  - $F(V')=\sum_iF(V_i')$ gives $\dim F(V')\le\sum_i\dim F(V_i')$, hence $K-\dim F(V')\ge\sum_i(\dim V_i'-\dim F(V_i'))$. ✓
- **(2) Superadditivity.**
  - $\mathrm{cd}$: maximise each $V_i'$ in (1). ✓
  - $\mathrm{rd}$: $\chi(F\Phi)\le\sum_i\chi(Fw_i)$ (subadditivity of $\chi$) and $\chi(\Phi)=\sum_i\chi(w_i)$. ✓
  - $\mathrm{rd}_F(w_i)\ge\mathrm{cd}_F(w_i)$: fact (K) for $w_i\ne0$. A sub-sum of an optimal decomposition is never $0$. ✓
- **(3) Hierarchy.**
  - $\mathrm{rd}_F(c_tt)=1$ iff $Ft=0$. ✓
  - Coarsening: apply (2) inside each $W_i$ with the singleton partition. ✓
  - $\mathrm{rd}_F(\Phi)=K-\chi(F\Phi)\le K-g$ on $\mathcal M$. ✓
  - Size-2 bound. Let $k_0$ be the number of kills and $k_1,\dots,k_p$ the class sizes of the nonzero $Ft$ by ray, with $p\le(1-\delta')K$. Then $k_0+\sum_c(k_c-1)=K-p\ge\delta'K$. A pair inside a class has $\chi(w)=2$ and $\chi(Fw)\le1$ (its image lies on one stabilizer ray), so its rank drop is $\ge1$. The class therefore contributes $\ge\lfloor k_c/2\rfloor\ge\frac{k_c-1}2$, and the total is $\ge\frac12(k_0+\sum_c(k_c-1))\ge\frac{\delta'}2K$. ✓
  - $\max_{F\in\mathcal M}\mathrm{rd}_F(\Phi)=K-g$, attained by $\langle e_1|_C$ (image $\Psi$). Then $K-g\ge\delta'K$ iff $K\ge(1+\delta)g$. ✓
  - Description: "every level implies TG$'$" holds since $g\le\chi(F\Phi)\le\sum_i\chi(Fw_i)$. ✓
- **(4) Heredity.** By (1), some optimal $V'$ has $\kappa_{V'}(F)\ge\sum_i\mathrm{cd}_F(w_i)$, and $\kappa_{V'}(F)\le\kappa_0$. ✓
- **$T\otimes T$.** $\langle\sigma|_1(|00\rangle+i|11\rangle)=\bar\sigma_0|0\rangle+i\bar\sigma_1|1\rangle$ and $\langle\sigma|_1(|01\rangle+|10\rangle)=\bar\sigma_1|0\rangle+\bar\sigma_0|1\rangle$.
  - Parallel iff $\bar\sigma_0^2-i\bar\sigma_1^2=0$, i.e. $\sigma\propto|0\rangle\pm e^{i\pi/4}|1\rangle$. ✓
  - No kill, since both images vanish only for $\sigma=0$. Stabilizer bras have ratio $\sigma_1/\sigma_0\in\{0,\infty,\pm1,\pm i\}$. ✓
- **Reading (line §1.2, §1.6(2)).** "The choice of $T$ produces BK$^*_{\dim}$ iff some optimal decomposition has sub-webs whose sums admit optimal spans with large kernel" is true but tautological: the trivial partition $r=1$, $w_1=\Phi$ satisfies it. The content of the theorem is the superadditivity in (1)–(2) and the heredity (4), not this "iff". "Sub-web exchange acts additively" should read "superadditively (direct sum of spans)".

**Verdict: Correct.**

### 1.3 S38682 (operator lemma)

- **Lemma.** For $y\in Y_A$: $(A-\mu)y=Ay-\mu y\in V$ and $F(A-\mu)y=\mu Fy-\mu Fy=0$. The dimension form is rank–nullity of $A-\mu$ on $Y_A$. ✓
  - Involution: $Y_A=V\cap A^{-1}V=V\cap AV$. It is $A$-invariant: $v\in V\cap AV$ gives $Av\in V$ and $Av\in AV$. On it $A$ is diagonalisable with eigenvalues $\pm1$, and $A-1$ is $0$ on the $+$ part and $-2$ on the $-$ part. ✓
  - Converse ($A=I-|a\rangle\langle\sigma|_C$, $\mu=0$): $FA=\langle\sigma|_C-\langle\sigma|a\rangle\langle\sigma|_C=0$, and $Av=v$ for $v\in V\cap\ker F$. ✓
- **Instances.**
  - Transposition $(ab)$: $\langle\sigma|(ab)=\langle\sigma|$ iff $\sigma$ is symmetric in $a,b$. $\langle e_c|$ ($c\ne a,b$) and $\langle{+}^m|$ are, and both lie in $\mathcal M$ ($\langle{+}^m|W_m\rangle=m2^{-m/2}\ne0$). ✓
  - CZ network: $\langle e_i|D_G=\langle e_i|$, since $D_G$ is real diagonal and $1$ at $e_i$. ✓ The bound is weak, though. $(V\cap D_GV)^{-}$ consists of the vectors of $V$ supported on $\{q_G=1\}$; any such vector is automatically in $D_GV$, and it is killed by $\langle e_i|_C$ simply because $q_G(e_i)=0$. Correct, but nothing beyond "vectors of $V$ vanishing on the unit strings are killed by unit bras".
  - Pauli pairs: $P_C|\sigma\rangle=\epsilon'|\sigma\rangle$ gives $\langle\sigma|P_C=\epsilon'\langle\sigma|$. Since $\Pi^\eta_{P_R}P_R=\eta\Pi^\eta_{P_R}$, we get $FP=\epsilon'\eta F$. Then $P-\mu=-2\mu\Pi^{-\mu}_P$, so the killed space is $\Pi^{-\mu}_PY_P(V)=Y_P(V)\cap E_{-\mu}$, where $E_\pm$ are the eigenspaces of $P$. ✓
  - Availability (a): the $\epsilon'$-eigenspace of $P_C\ne\pm I$ is a stabilizer code, spanned by stabilizer states. If $\Pi^{\epsilon'}W_m\ne0$, some code state $\sigma$ has $\langle\sigma|W_m\rangle=\langle\sigma|\Pi W_m\rangle\ne0$. ✓
  - $W_m$ ($m\ge3$) is an eigenvector of a Hermitian Pauli $P_C=\pm X^aZ^b$ (up to phase) iff $a=0$ and $b\in\{0,\mathbf 1\}$. Here $X^a$ must permute $\{e_i\}$, which forces $a=0$ when $m\ge3$; then $(-1)^{b_i}$ must be constant. So "both signs iff $P_C\notin\langle iI,Z^{\otimes m}\rangle$" is right. ✓ It fails at $m=2$: $XX\,W_2=W_2$. The setting assumes $m\ge3$.
  - Availability (b): [[S0316]] (read) is exactly $\chi(\Pi^\epsilon_Q\phi)=\chi(\phi)$ for $Q$ anticommuting with a Pauli symmetry of $\phi$. Direct proof: $\Psi=2\Pi^{\lambda}_{Q'}\Pi^\eta_{P_R}\Psi$, where $Q'\Psi=\lambda\Psi$ and $Q'$ anticommutes with $P_R$. ✓
  - Larger half: $Y_P=(Y_P\cap E_+)\oplus(Y_P\cap E_-)$. ✓
  - Item 3: $Y_P=V$ gives $\kappa\ge K/2$, and (K) then gives $K\ge2g$. ✓ [[S4221]] (read) gives the same via $K=\chi(\Pi^+\Phi)+\chi(\Pi^-\Phi)$ and $\chi(\Pi^\pm\Phi)\ge g$ (contract with a code state $\sigma$). ✓
- **Gap: "that space is spanned by the stabilizer states $\Pi^\mp_Ps$".** False in general. Since $V\cap PV=(V\cap E_+)\oplus(V\cap E_-)$, the claim says that $V\cap E_\pm$ is stabilizer-spanned whenever $V$ is. Counterexample on two qubits $D,p$, with $P=I_D\otimes Z_p$:
  - Take $s_1=|0\rangle|{+}\rangle$, $s_2=|00\rangle+|11\rangle$ and $s_3=|{+}\rangle(i|0\rangle+|1\rangle)$. All three are stabilizer states and they are independent ($s_3$ alone has a $|10\rangle$ entry), so $V=\mathrm{span}\{s_1,s_2,s_3\}$ has dimension 3.
  - $V\cap E_+$: the $p=1$ slices are $|0\rangle,|1\rangle,|{+}\rangle$, whose only relation is $(1,1,-1)$. So $V\cap E_+=\mathrm{span}\{s_1+s_2-s_3\}=\mathrm{span}\{((2-i)|0\rangle-i|1\rangle)\otimes|0\rangle\}$.
  - That vector is not a stabilizer state: its two amplitudes have moduli $\sqrt5$ and $1$. So $\Pi^+_PY_P(V)$ contains no stabilizer state.
  - (By contrast $V\cap E_-=\mathrm{span}\{|{-}\rangle|1\rangle\}$ is stabilizer-spanned.)

  So the kernel bound stands, but "can be exchanged into an optimal decomposition as kills" holds only for $\Pi^{-\mu}_PY^\Sigma_P(V)$, $Y^\Sigma_P(V):=\mathrm{span}\{s\in\Sigma(V):Ps\in V\}$.
  - $Y^\Sigma_P(V)$ is spanned by the stabilizer states $\Pi^{-\mu}_Ps=\frac12(s-\mu Ps)\in V$.
  - An independent set of them extends to a basis of $V$ from $\Sigma(V)$ (Steinitz), which is optimal by (E).
  - Hence BK in kill form, with $\dim\Pi^{-\mu}Y^\Sigma_P(V)$ kills. ✓ This is the correct form of the kill clause.
- **Small tests.**
  - $\Phi=W_3$ ($R=\emptyset$, $g=1$), $V=\mathrm{span}\{a=|010\rangle+|100\rangle,\ b=|001\rangle\}$.
  - $A=(13)$, $F=\langle e_2|$: $V\cap AV=\mathrm{span}\{W_3\}$, whose $(-1)$-part is $0$. The bound $0\le\kappa=1$ is true but weak.
  - $P=Z_3$: $V$ is $P$-invariant and both signs are available. Item 3 gives $K\ge2g=2=\chi(W_3)$, tight. $\sigma=|{+}{+}0\rangle$ kills $\Pi^-V=\mathrm{span}\{b\}$. ✓
- **$T\otimes T$.** $M_v=\begin{psmallmatrix}a&b\\b&ia\end{psmallmatrix}$. With $A=\begin{psmallmatrix}p&q\\r&s\end{psmallmatrix}$, $AM_v$ has the required shape iff $r=iq$ and $s=p$. So $A=pI+qJ$ with $J^2=iI$.
  - Left eigenvectors of $J$: $(x,y)J=(iy,x)=\lambda(x,y)$ gives $\lambda^2=i$, so $\sigma\propto|0\rangle\pm e^{i\pi/4}|1\rangle$. ✓

**Verdict: Correct with fixes** (Statement correct; Description's spanning sentence false, kill form needs $Y^\Sigma_P$).

### 1.4 S38683 (rigidity profile, transfer principle)

**Every basis: yes.** Each item uses $V$ only through $\kappa_V(F)\le\kappa_0$ for specific $F\in\mathcal M$. It uses a basis $T\subseteq\Sigma(V)$ only through "killed basis vectors are independent elements of $V\cap\ker F$", i.e. $|\mathrm{Kill}_T(F)|\le\kappa_V(F)$. Nothing uses optimality or a coefficient. Checked item by item against the round-58 proofs (`01-near-full-rigidity.md`, `08-referee-03.md`):
- **Item 1** (F(a)): $\dim\langle e_i|_CV=K-\kappa_V(\langle e_i|)\ge K-\kappa_0$, and that space is spanned by the nonzero slices. So $|T^{(i)}|\ge K-\kappa_0$; summing over $i$ gives $\sum_t(m-n_t)\le m\kappa_0$. Here $\langle e_i|_C\in\mathcal M$ (image $\Psi$). ✓
- **Triples and item 4** (F(c),(d)):
  - Lemma C(ii): $F_{i,x,Q,\alpha}\Phi=\Psi$, and the map is admissible for $\alpha\in\{\pm1,\pm i\}$ (refereed in round 58). So it lies in $\mathcal M$ and kills $\le\kappa_0$ basis vectors.
  - The four $\alpha$ give $4\kappa_0$, and $\mathrm{Kill}(\langle e_i|)$ gives another $\kappa_0$, so item 4 has $5\kappa_0$.
  - Choosing $i\notin\{j,k\}$ needs $m\ge3$, which is assumed. ✓
- **Item 2** (Theorem S): the averaged maps ($\langle e_i|$ w.p. $\frac37$, $F_{i,e_i+e_j+e_k,I,\alpha}$ w.p. $\frac47$) all lie in $\mathcal M$.
  - The per-term kill probabilities $w(1-\nu_t)+\frac{1-w}4\frac{(n_t-2)_+\kappa_t}{m(m-1)(m-2)}$ and $\kappa_t\ge n_t^22^{-r_t}-n_t$ are properties of single terms.
  - So $\kappa_0\ge\mathbb E|\mathrm{Kill}|\ge\frac17\sum_t2^{-r_t}-\frac{3K}{7(m-1)}$. ✓
- **Item 3** (RB), direct form: $\mathbb E|\mathrm{Kill}_T(\sigma)|=\sum_tp_t\le\kappa_0\Pr[\langle\sigma|W_m\rangle\ne0]+K\Pr[\langle\sigma|W_m\rangle=0]\le\kappa_0+\frac{40}mK$, using S38331(iii) (refereed, $<33/m$). ✓
- **Item 5.** Take independent $s_k\in\Sigma(V)$ with $r_{s_k}\le r\le m-1$.
  - $p_s\ge2^{-r_s}/12$: from S38331(ii) for $1\le r_s\le m-1$, and from $p=\frac13(1-2^{-m})\ge\frac1{12}$ for $r_s=0$ (S38500).
  - Killed $s_k$ are independent kernel vectors, so $\rho2^{-r}/12\le\kappa_0+\frac{40}mK$. ✓
- **Item 6.**
  - The spaces $V_x=V\cap(U|x\rangle\otimes\mathbb C^R)$ lie in mutually orthogonal subspaces, so their sum is direct, and $\langle\sigma|_C$ kills all of $V_x$ iff $\langle\sigma|U|x\rangle=0$.
  - By Clifford invariance of the uniform measure that has probability exactly $\frac13(1-2^{-m})$ (S38500).
  - Average: $\frac13(1-2^{-m})\sum_x\dim V_x\le\mathbb E\,\kappa_V(\sigma)\le\kappa_0+\frac{40}mK$. ✓
  - The $R$-parts are arbitrary vectors, as claimed. ✓
- **Line item 4** (operator content) is Lemma 1.3. "$\dim Y_P\le2\kappa_0$ with both signs" ✓; kernel form only, see §1.3.
- **$T\otimes T$ analogue** ($\phi=T$, $\kappa_0\le K-g=0$, no $\perp$ term).
  - $\Sigma(V)$ consists of exactly the two Bell-type terms: product vectors in $V$ need $\det M_v=ia^2-b^2=0$, i.e. multiples of $(|0\rangle\pm\omega|1\rangle)^{\otimes2}$. Entangled vectors with $ab\ne0$ have amplitude ratio $\notin\mu_4$.
  - This agrees with [[S0122]]: the terms are orthogonal and not Pauli-related (stabilizer groups $\langle XY,ZZ\rangle$ vs $\langle XX,-ZZ\rangle$). ✓

**Transfer principle: precise form correct, scope too narrow in one sentence.**
- **Precise content (PROVED).** A stall gives $\kappa_V(F)\le\Delta=K-g<K-\frac K{1+\delta}=\delta'K$ on every optimal span. Failure of BK$^*_{\dim}$ gives $\kappa_V(F)<\delta'K$ on every optimal span. So both satisfy the hypothesis of Theorem 1.4 with $\kappa_0<\delta'K$, the same threshold.
  - Note: the two hypotheses are nested, not parallel. A stall is itself a failure of BK$^*_{\dim}$ at that step: S38721(i), equivalently (K).
- **"Every kill-type consequence of a stall proved in rounds 57–58"** is a meta-statement and should be labelled SKETCH. Its proved instances are the ones listed: S38251(a),(c),(d),(e), S38252, S38332, plus the shared-slice bound in the form $|T^{(i)}\cap T^{(j)}|\ge K-2\kappa_0$.
- **What does not transfer is wider than "the size bound".** Every consequence that bounds a *rank drop* $\chi(X)-\chi(FX)$ by $\Delta$, rather than a kernel dimension, fails to transfer:
  - the slice-size bound $|T^{(i)}|<(1+\delta)g$ (S38251(b) second half, S38255, IR$_m$; this is $\mathrm{rd}_{\langle e_i|}(\Phi)=\Delta$);
  - the sub-web sums $\sum_i\mathrm{rd}_F(w_i)\le\Delta$ of S38681(3), e.g. the number of disjoint coefficient-matched pairs ($c_tFt+c_{t'}Ft'$ one stabilizer state with $Ft\not\parallel Ft'$). In a stall it is $\le\Delta$. Under a BK$^*_{\dim}$ failure at a high step it is bounded only by $K-g$, because $\mathrm{rd}\ge\mathrm{cd}$ is the wrong direction.

  The status line's "the one stall consequence that does not transfer is the size bound" should read "the rank-drop consequences (slice size, sub-web rank drops) do not transfer".
- **The exception is right.** At a high step with BK$^*_{\dim}$ failing, $\dim\langle e_i|V\ge K-\kappa_0>(1-\delta')K\ge g$, and nothing bounds $|T^{(i)}|$ by $(1+\delta)g$. "Can exceed $(1+\delta)g$ by any factor" is a possibility, not a theorem (SKETCH).
- **Barrier reading.** A proof that derives a contradiction from "$\kappa_V(F)<\delta'K$ for all $F\in\mathcal M$ on an optimal $V$" alone proves BK$^*_{\dim}$. So a proof of BK$^*_{\dim}$ at high steps cannot use the size bound. That is all the barrier says, and it is correct.

**Verdict: Correct with fixes** (Statement and proof correct for every basis and every stabilizer-spanned $V\ni\Phi$; Description/status wording on what transfers; meta-claim SKETCH).

### 1.5 S38684 (no CZ-invariant collapse-free span)

- **Step 1.** $|T^{(i)}|\ge\dim\langle e_i|_CV\ge K-\kappa_0$. Summing, $\sum_tn_t\ge m(K-\kappa_0)$, so some $t$ has $n_t\ge m(1-\kappa_0/K)$, hence $n_t\ge n$ (integer). ✓
- **Step 2.** The $C$-support $P_t$ is the projection of the affine support of $t$, so it is an affine flat. A flat over $\mathbb F_2$ contains the sum of any odd number of its points. So $e_a+e_b+e_c\in P_t$ and $\langle x|_CV\ni\langle x|_Ct\ne0$. ✓
- **Step 3.**
  - $D_GD_{G'}=D_{G\triangle G'}$, so $\mathcal D_C\cong\mathbb F_2^{\binom m2}$, and each $\Pi_\chi$ is a polynomial in the $D_G$. Hence $\Pi_\chi V\subseteq V$.
  - $|x\rangle$ has character $G\mapsto(-1)^{|G\cap E_x|}$, $E_x=\binom{\mathrm{supp}\,x}2$. Characters of $\mathbb F_2^{\binom m2}$ correspond to subsets, so the character determines $E_x$, and $E_x$ determines $\mathrm{supp}\,x$ iff $|x|\ge2$. (Weight $0$ and weight $1$ share the trivial character.)
  - So $\Pi_{\chi_x}=|x\rangle\langle x|_C\otimes I_R$ for $|x|\ge2$, and $|x\rangle\otimes\langle x|_CV\subseteq V$. These spaces are independent. ✓
- **Step 4 (constants).**
  - $\kappa_0\le K/2$ gives $n\ge\lceil m/2\rceil$.
  - For $m\ge12$: $\frac m2-1\ge\frac{5m}{12}$ (iff $m\ge12$) and $\frac m2-2\ge\frac m3$ (iff $m\ge12$). So $\binom{\lceil m/2\rceil}3\ge\frac{5m^3}{432}>\frac{m^3}{87}$, and $\frac{432}5=86.4$.
  - $m\ge88^{1/(1-\epsilon)}$ gives $m^{1-\epsilon}\ge88>87$, contradicting $K<m^{2+\epsilon}$. ✓
  - Stall with $\delta\le1$: $\kappa_0\le K-g<\frac\delta{1+\delta}K\le\frac K2$. BK$^*_{\dim}$ failing with $\delta'\le\frac12$: $\kappa_0<\delta'K\le\frac K2$ (unit bras lie in $\mathcal M$). ✓
- **Non-uniqueness.** $D_G\otimes I$ fixes $\Phi$, and S38680(3) makes $D_GV$ optimal. A unique optimal span would therefore be $\mathcal D_C$-invariant. ✓
- **Partial invariance remark.** Characters of $\mathcal D_A$ determine $\mathrm{supp}(x)\cap A$ when it has $\ge2$ points, so $\Pi=|x_A\rangle\langle x_A|_A\otimes I$. $\langle x_A|_At\ne0$ for $x=e_a+e_b+e_c$ with $a,b,c\in A\cap S_t$. Then $\binom{k}3\ge\frac{(k-2)^3}6$ gives $k\le(6K)^{1/3}+2$. ✓
- **Strengthening (PROVED here).** Step 2 gives more than weight-3 points.
  - $P_t$ contains the whole affine hull of $\{e_i:i\in S_t\}$, i.e. all $\sum_{i\in B}e_i$ with $B\subseteq S_t$ of odd size. That is $2^{n_t-1}$ points, of which $2^{n_t-1}-n_t$ have weight $\ge3$.
  - Step 3 then gives $K\ge2^{n-1}-n$. With $n\ge\lceil m/2\rceil$: $2^{\lceil m/2\rceil-1}-\lceil m/2\rceil\ge m^3$ for every $m\ge33$. At $m=33$, $2^{16}-17=65519>35937$. Going from $m$ to $m+2$ the left side doubles while $((m+2)/m)^3<1.2$. At $m=32$ it fails: $32752<32768$.
  - So the conclusion holds for every $\epsilon\in(0,1]$ and $m\ge33$. The hypotheses $\epsilon<1$, $m\ge\max(12,88^{1/(1-\epsilon)})$ are artifacts of using only weight 3.
  - Partial version: $|A\cap S_t|\le\log_2(K+|A\cap S_t|)+1$.
- **Wording.** In the Description, "their intersections carry *exactly* the kernel of S38682" should read "carry a part of the kernel". Lemma 1.3 is a lower bound, and the CZ instance is the trivial part (§1.3).

**Verdict: Correct** (optional strengthening; one wording fix).

### 1.6 S38685 (BK* dim ell)

- **Well posed.** Constants $\delta'\in(0,1)$, $\epsilon\in(0,1]$, $\theta\in[0,\frac\epsilon2)$, $m_0$; quantifiers over $m\ge m_0$ and $1\le j\le\ell s$, under the cap $r_{j+\ell}<m^{2+\epsilon}$. A set of $r_{j+\ell}$ stabilizer states spanning a space that contains $W_m^{\otimes(j+\ell)}$ is an optimal decomposition. These are exactly the ranges of TG$''$ as stated in `02-tower-across-heights.md` §1.6. ✓
- **Not trivially true.** The $\ell$-block bra $\bigotimes_b\langle e_1|_{B_b}$ has image rank $r_j$, so $\kappa\le K-r_j$. Nothing forces $\kappa\ge\delta'K$, since the intermediate contractions may be wasteful. **Not trivially false** either: no obstruction is known at $\ell$-high steps.
- **Restatement checks 1–5.** Correct.
  - (1): it is not TG$''$. It asks for a witness, and TG$''\Rightarrow$ S38685 is unknown.
  - (2): the $T^{\otimes2}$ analogue fails, since $\kappa\le K-g=0$.
  - (3): uniform version too strong (S38190 check (5)).
  - (4): product sanity. Images lie on $\le K/\lceil m/2\rceil^\ell$ rays.
  - (5): one-block contractions have image rank $r_{j+\ell-1}\ge r_j$, so they lie in the witness class.
- **Ranking against TG$''$ (fix).** The $\ell$-block form of S38721(i) holds with the same proof.
  - If $r_{j+\ell}<(1+\delta)r_j$ (an $\ell$-stall), then every admissible $F$ with $\chi(F\Phi)\ge r_j$ has $\dim\mathrm{span}\{Ft\}\ge r_j>(1-\delta')r_{j+\ell}$. So no witness exists. (PROVED, two lines.)
  - Hence S38685 $\iff$ TG$''$ $\wedge$ (S38685 at $\ell$-high window steps), the $\ell$-block analogue of S38721(iii).
  - S38685 is therefore never easier than TG$''$, which is the weaker statement and also finishes (S38298). The line's "smallest precise open statement isolated here" holds only within the family of collapse-witness forms. Line §1.6(3) already says this for $\ell=1$ (BK$^*_{\dim}$ = TG$'$ + LC).
- **$\theta=0$ wording.** At $\theta=0$ the range is $j\le s=\lceil J_0\rceil$, $J_0=\frac{3\log_2m}{\log_2(1+\delta)}$, while BK$^*_{\dim}$ (the kernel form of S38501) has $j\le J_0$. The two are equivalent after enlarging $m_0$ to $\max(m_0,\lceil2(1+\delta)\rceil)$: the extra $j=\lfloor J_0\rfloor+1$ is vacuous by the cap argument of S38687. This is the same point referee 07 made for S38298's remark.

**Verdict: Correct as a conjecture** (well posed, not a restatement), **with Description fixes** (ranking against TG$''$; $\theta=0$ range).

### 1.7 S38686 (BK* dim ell implies TG'')

- If $r_{j+\ell}\ge m^{2+\epsilon}$, the minimum $\min\{(1+\delta)r_j,m^{2+\epsilon}\}$ is at most $r_{j+\ell}$.
- Otherwise S38685 gives $T$ with $|T|=r_{j+\ell}$ and $F$. Then $F\Phi\in\mathrm{span}\{Ft\}$, which has a basis of stabilizer states. So $r_j\le\chi(F\Phi)\le(1-\delta')r_{j+\ell}$, i.e. $r_{j+\ell}\ge\frac1{1-\delta'}r_j=(1+\delta)r_j$. ✓
- Constants and ranges match TG$''$ verbatim ($\delta>0$ since $\delta'>0$; same $\epsilon,\theta,m_0$; $j\le\ell s$).
- S38298(ii) is Correct (referee 07: chain $j_i=1+i\ell$, height $1+s\ell\le m^\eta$ with $\theta<\eta<\frac\epsilon2$, [[S38018]]). So S0023 follows. ✓
- The $\theta=0$ remark ("contains TG$'$ on $j\le J_0$") holds since $J_0\le s$. ✓
- Front matter: `assumes: [S38685]`, `concludes: [S38297]`, open cards not in `uses`. ✓

**Verdict: Correct.**

### 1.8 S38687 (BK* implies BK* dim ell)

- S38502 gives TG$'$ with $\delta$, same $\epsilon,m_0$.
- Induction $r_{1+i}\ge\min\{(1+\delta)^ir_1,M\}$, $M=m^{2+\epsilon}$, for $0\le i\le\lfloor J_0\rfloor$. Step $i-1\to i$ is TG$'$ at height $i\in[1,J_0]$, with $\min\{(1+\delta)\min\{A,M\},M\}=\min\{(1+\delta)A,M\}$. ✓
- At $i=\lfloor J_0\rfloor>J_0-1$: $(1+\delta)^i\lceil m/2\rceil\ge(1+\delta)^{J_0-1}\frac m2=\frac{m^4}{2(1+\delta)}$, using $(1+\delta)^{J_0}=m^3$. This is $\ge m^{2+\epsilon}$ iff $m^{2-\epsilon}\ge2(1+\delta)$, which follows from $m^{2-\epsilon}\ge m\ge2(1+\delta)$ ($\epsilon\le1$). ✓
- Also $J_0>1$: $m^3\ge m\ge2(1+\delta)>1+\delta$. Monotonicity then gives $r_J\ge M$ for $J\ge1+\lfloor J_0\rfloor$. ✓
- So $r_{j+\ell}<M$ forces $j+\ell\le\lfloor J_0\rfloor$. Then $j'=j+\ell-1\in[1,J_0]$ with $r_{j'+1}<M$, so BK$^*$ applies at $j'$. It gives an optimal $T$ for $W_m^{\otimes(j+\ell)}$ and $F$ with $\chi(F\Phi)\ge r_{j'}\ge r_j$ ($\ell\ge1$), and the ray bound gives the dimension bound by S38680(1). ✓
- The ranges $j\le\ell s$ and $\theta<\frac\epsilon2$ are not used. The proof works for every $\theta\ge0$. ✓
- The "verbatim from BK$^*_{\dim}$" remark ✓: the kernel form gives TG$'$ by S38680(1), and the rest is identical.

**Verdict: Correct.**

### 1.9 Section 2.3 sufficient conditions S1-S4

Each condition is the contrapositive of a proved bound, on one optimal span $V$ of $W_m^{\otimes(j+1)}$, for some block as $C$.
- **(S1)** $\dim Y_P(V)\ge2\delta'K$ with both signs available. The larger eigen-half of $Y_P$ is killed by an $F\in\mathcal M$, so $\kappa\ge\delta'K$. **Kernel form PROVED.** The clause "even gives BK in kill form" is **not proved** (§1.3 counterexample). Correct form: $\dim\Pi^{-\mu}_PY^\Sigma_P(V)\ge\delta'K$ for an available sign $\mu$ (for instance $\dim Y^\Sigma_P(V)\ge2\delta'K$, taking the larger half) gives BK in kill form.
- **(S2)** $\dim(V\cap AV)^{A,-}\ge\delta'K$ with $FA=F$, $F\in\mathcal M$. Lemma 1.3. ✓ ($A$ need not even be a symmetry for the bound; symmetry only makes $AV$ optimal.) The CZ example is the trivial "support off the unit strings" part (§1.3).
- **(S3)** $\sum_x\dim V_x>\frac3{1-2^{-m}}(\delta'+\frac{40}m)K$ gives $\max_F\kappa_V(F)>\delta'K$ by item 6, realised by a random bra with $\langle\sigma|W_m\rangle\ne0$. ✓
- **(S4)** By item 5. ✓ (Needs $r\le m-1$; for $r\ge\log_2\frac m{480}$ the threshold exceeds $K$ and the condition is void.)
- **Remark (use for TG$'$).** By S38721(i), none of (S1)–(S4) can hold at a stall step. In particular any one of them at threshold $\Delta$ in place of $\delta'K$, proved for some optimal span *under the stall hypothesis*, contradicts the stall and proves TG$'$. That version may use the size bound. This is the route S38721 recommends, and (S1)–(S4) serve it equally well.

### 1.10 Effect of line 04 (S38721)

S38721 (context, not refereed here): at stall steps no collapse exists (i). So BK$^*_{\rm stall}\iff$ TG$'$, and BK$^*$ = TG$'$ + BK$^*_{\rm high}$.
- **Consistent with line 03.** Line §1.6(3) proves the same split in other words: BK$^*_{\dim}(\delta')\Rightarrow$ TG$'$ $\wedge$ LC$_{\delta'}$, and TG$'$ $\wedge$ LC$_\eta\Rightarrow$ BK$^*_{\dim}(\eta\delta')$. LC is the witness part, vacuous when $K=g$. ✓ No conflict.
- **S38683 (transfer principle): stands, with sharper scope.**
  - Stalls are a subcase of BK$^*_{\dim}$ failure, so "Theorem 1.4 holds in both cases" is immediate.
  - The barrier has content only at high steps, where it says: a BK$^*_{\rm high}$ counterexample has the full kill-type profile and no size bound.
  - Together with S38721, the only part of BK$^*$ beyond TG$'$ must be proved without the size bound or any rank-drop bound (§1.4). This reinforces line 03's "IR-type arguments give at most TG$'$" and S38721's "BK$^*$ is not the right target".
- **S38685/S38686.**
  - S38686 is unaffected (Correct).
  - S38685 inherits the split (§1.6): S38685 $\iff$ TG$''$ $\wedge$ S38685$_{\rm high}$. So it is a stronger target than TG$''$ (S38297), not a weakening of it. It is weaker than BK$^*$ and BK$^*_{\dim}$ (S38687), but not a better route to S0023 than TG$''$.
  - By S38721(iv), the step $(m,1)$ is high for large $m$. So any BK-type conjecture, S38685 at $\theta=0$ included, contains a statement about optimal decompositions of $W_m^{\otimes2}$, where TG$'$ is a theorem and no witness is known.
- **Line-level claim §1.6(1)** ("every kill-counting proof of growth is a proof of BK$^*_{\dim}$ for every optimal span at once"): true only for averaged kill bounds that hold for every optimal $T$ without the stall hypothesis (RB, Theorem S), or whose inputs all transfer by Theorem 1.4. A kill count that uses the stall (the size bound, near-optimal slices) proves only TG$'$ (S38721(ii)). Fix: add that qualifier.

### 1.11 Labels and hygiene

- PROVED labels in the line stand, except the kill-form clause of 1.3(2)/(S1) (§1.3). Not labelled but should be SKETCH: the "every kill-type consequence" meta-claim, and "slice decompositions can exceed $(1+\delta)g$ by any factor".
- "No NORM-BASED claims": agreed. S38331(iii) is a Chebyshev count, not a norm argument.
- S38683 cites S38250, S38251, S38252, S38331, S38332 and S38500 in `related` but uses them in its proof. Move them to `uses` when round 58 is adopted (they are proved; leaving them in `related` keeps `build.py` clean until then). Same for S38680 in S38684 (used for non-uniqueness).

## 2 Verdicts table

| card | kind | verdict | note |
|---|---|---|---|
| S38680 span form, symmetries, exchange | theorem | **Correct** | all four items re-derived; Description "these are" should read "these include" (cross-block bipartite CZ networks are also symmetries) |
| S38681 sub-web calculus | theorem | **Correct** | (1)–(3) and heredity re-derived; the "iff" reading is tautological (trivial partition); "additively" should read "superadditively" |
| S38682 operator lemma | lemma | **Correct with fixes** | Statement correct; Description's "spanned by the stabilizer states $\Pi^\mp_Ps$" is false (counterexample §1.3); the kill form needs $Y^\Sigma_P(V)$ |
| S38683 rigidity profile | theorem | **Correct with fixes** | proved for every basis of every stabilizer-spanned $V\ni\Phi$; transfer principle correct in precise form; non-transferring class = all rank-drop bounds, not only slice size; meta-claim SKETCH |
| S38684 no CZ-invariant span | theorem | **Correct** | constants check; optional strengthening $K\ge2^{n-1}-n$ (any $\epsilon\le1$, $m\ge33$); "exactly" should read "a part of" |
| S38685 Conj BK$^*_{\dim,\ell}$ | conjecture | **Correct** (well posed, restatement checks pass), **with fixes** | equivalent to TG$''$ plus its $\ell$-high part, so never easier than TG$''$; $\theta=0$ range is $\lceil J_0\rceil$ vs $J_0$ (equivalent after enlarging $m_0$) |
| S38686 BK$^*_{\dim,\ell}\Rightarrow$ TG$''$ | theorem | **Correct** | constants and ranges verbatim; S38298 refereed Correct |
| S38687 BK$^*\Rightarrow$ BK$^*_{\dim,\ell}$ | theorem | **Correct** | cap arithmetic checked ($m\ge2(1+\delta)$, $J_0>1$); works for every $\theta\ge0$ |

Line file (`03-choice-of-decomposition.md`):
- "BK$^*$ not proved, no regime": agreed.
- Sufficient conditions (S1)–(S4): Correct in kernel form; (S1)'s kill form is a Gap, with the fix below.
- Status line and §1.4: what does not transfer is wider than the size bound.
- §1.6(1) needs a qualifier.
- §2.1 "smallest open statement" holds only within witness forms; TG$''$ is smaller.

## 3 Fixes

No Statement is wrong, so nothing is superseded and no new card is written. The fixes below are Description and line-text changes for the coordinator to apply at adoption.

1. **S38682 Description.** Replace "That space is spanned by the stabilizer states $\Pi_P^\mp s\in V$ for $s\in\Sigma(V)$ with $Ps\in V$, which can be exchanged into an optimal decomposition as kills" by: "That space contains the stabilizer states $\Pi^\mp_Ps\in V$ ($s\in\Sigma(V)$, $Ps\in V$), which span $\Pi^\mp_PY^\Sigma_P(V)$, $Y^\Sigma_P(V)=\mathrm{span}\{s\in\Sigma(V):Ps\in V\}$; these, and in general only these, can be exchanged into an optimal decomposition as kills. $V\cap E_\pm$ need not be stabilizer-spanned (example: $V=\mathrm{span}\{|0\rangle|{+}\rangle,|00\rangle+|11\rangle,|{+}\rangle(i|0\rangle+|1\rangle)\}$, $P=I\otimes Z$, $V\cap E_+=\mathrm{span}\{((2-i)|0\rangle-i|1\rangle)|0\rangle\}$)." Also add to the CZ bullet: "this kernel is the part of $V$ supported off the unit strings".
2. **Line §1.3(2), §2.3 (S1), hand-back.** Replace "This even gives BK in kill form" and "which gives even BK" by: "kernel form; BK in kill form if $\dim\Pi^{-\mu}_PY^\Sigma_P(V)\ge\delta'K$ for an available sign".
3. **S38683 Description and line status/§1.4.** Replace "What does not transfer is the size bound …" by: "What does not transfer is every bound on a rank drop $\chi(X)-\chi(FX)$ by $\Delta$: the slice-size bound ([[S38251]](b), [[S38255]], IR$_m$ [[S38256]]) and the sub-web rank-drop sums of [[S38681]](3) (for example coefficient-matched pairs)." Label "every kill-type consequence of a stall proved in rounds 57–58" as SKETCH, with the listed items as its proved content. Add: "A stall is a special case of a BK$^*_{\dim}$ failure ([[S38721]](i)); the barrier has content at high steps." When round 58 is adopted, move S38250, S38251, S38252, S38331, S38332, S38500 from `related` to `uses`.
4. **S38685 Description.** Add: "By the $\ell$-block form of [[S38721]](i) (an $\ell$-stall admits no witness), S38685 is equivalent to TG$''$ together with its restriction to $\ell$-high steps. It is never easier than TG$''$ ([[S38297]]), which also finishes. It is the weakest collapse-witness form, not the weakest statement that finishes. At $\theta=0$ the range $j\le\lceil J_0\rceil$ agrees with BK$^*_{\dim}$ ($j\le J_0$) after enlarging $m_0$ to $\max(m_0,\lceil2(1+\delta)\rceil)$." Line §2.1 and §2.3 last paragraph: same qualifier on "smallest precise open statement".
5. **S38680 Description.** "For the tower these are:" should read "These include:". Optionally add the complete bipartite CZ network between two blocks (sign $-1$ on unit pairs); the brief's remark 3 should read "a single cross-block CZ is not a symmetry".
6. **S38684 Description.** "carry exactly the kernel" should read "carry a part of the kernel". Optional strengthening (PROVED in §1.5): $K\ge2^{n-1}-n$, so the conclusion holds for every $\epsilon\in(0,1]$ once $m\ge33$, and partial invariance needs $|A\cap S_t|\le\log_2(K+|A\cap S_t|)+1$.
7. **S38681 Description / line §1.2, §1.6(2).** "acts additively" should read "acts superadditively (direct sum of spans)". Note that the "iff" of §1.6(2) holds trivially through the trivial partition; the content is (1), (2), (4).
8. **Line §1.6(1).** After "Every kill-counting proof of growth is a proof of BK$^*_{\dim}$", add: "if its averaged kill bound holds for every optimal $T$ without the stall hypothesis, or uses only consequences that transfer by Theorem 1.4; a kill count that uses the size bound proves only TG$'$ ([[S38721]](ii))".

## Hand-back

Referee 06 of line 03 (choice of decomposition), file `attacks/round59-bk-star/06-referee-03.md`. Every proof re-derived by hand. No Statement is wrong, so no card is superseded. No new cards; ids S38790–S38819 unused.
- **Correct:** S38680 (span form; $\eta<\delta$ is the exact near-optimal condition; $\kappa_{AV}(F)=\kappa_V(FA)$; distinct optimal spans), S38681 (superadditivity, size-2 hierarchy, heredity), S38684, S38686, S38687 (constants and ranges match S38297/S38298 and S38501/S38502; cap arithmetic needs $m\ge2(1+\delta)$, as stated).
- **Correct with fixes:**
  - S38682: the lemma is right. "The killed space is spanned by stabilizer states $\Pi^\mp_Ps$" is false; two-qubit counterexample: $V\cap E_+$ is spanned by $((2-i)|0\rangle-i|1\rangle)|0\rangle$. So (S1)'s "even BK in kill form" is a Gap. It holds with $Y^\Sigma_P(V)=\mathrm{span}\{s\in\Sigma(V):Ps\in V\}$ in place of $Y_P(V)$; the kernel form is unaffected.
  - S38683: profile proved for every basis of every stabilizer-spanned $V\ni\Phi$. The transfer principle is correct in its precise form ($\kappa_0<\delta'K$ in both cases). What does not transfer is every rank-drop bound (slice size *and* sub-web rank drops, e.g. coefficient-matched pairs), not only the slice size. The "every kill-type consequence" claim is SKETCH.
  - S38685: well posed, not a restatement. But an $\ell$-stall admits no witness ($\ell$-block S38721(i)), so S38685 $\iff$ TG$''$ $\wedge$ its high part. It is never easier than TG$''$, which also finishes.
- **Line 04 (S38721):** consistent with line 03's own split (§1.6(3)). The barrier S38683 stands, with content only at high steps. S38686 unaffected. S38685 is demoted as a target below TG$''$.
- **Optional strengthening (PROVED):** S38684 with $K\ge2^{n-1}-n$ holds for every $\epsilon\le1$, $m\ge33$.
- **Fixes** for the coordinator (Descriptions and line text only): §3 items 1–8.
