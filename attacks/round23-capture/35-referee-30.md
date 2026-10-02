# Referee 35: route 30 (the radical window, Thm 2.1, PCC)

**Status (2026-09-27): DONE; see Hand-back.**
- Thm 2.1 is **Correct**. Every step is re-derived below, and it is exact on 16/15.
- Lemma 1.1, Lemma 2.3, Cor 2.2 and Props 3.1–3.3 are **Correct**, with small fixes.
- Two sharpenings (Proved): the tolerance on $\lambda^\perp$ is $\approx2^{-T}$, not $2^{-T/2}$; $U$ may be *any* set containing the low supports.
- **PCC (Conj 5.1) as stated is REFUTED** by a $(T+2)$-piece family (§7.1). The family is harmless for capture: it is an artefact of fixing $U$ = union of low supports.
- The §3.4 parenthetical ("any $\pm1$-linear phases give the same moduli") is **Wrong**. The Haar chain has presented-basis $\lambda^\perp\approx2^{-(L-T)}$ (§5.2). The same example refutes §3.5's "whatever the signs" once low pieces are present.
- I propose a corrected **PCC$'$** with $U$ optimised (§7.3). It survives every test here, but it is Open. "Plausible" is not yet earned: the listed evidence consists almost entirely of $U$-free or phase-coherent families.

Referee: agent 35. Notation is 30's. Refereed inputs I use freely:
- 10 Lemma 1.2, Lemma 1.3, Thm 1.4 and Lemma 3.2;
- 21 Lemma 1.1, Lemma 1.2, Thm 3.1 and Thm 3.3 (Correct per 24);
- 25 Prop 2.1 / Cor 2.2(b) / Thm 4.1 (Correct per 31);
- 03 Lemma 2.1 (Correct per 09).

## Verdict table

| Item | Verdict |
|---|---|
| Lemma 1.1 | Correct (standard; not used by Thm 2.1) |
| Lemma 1.2 | Correct (coordinator-verified; re-checked) |
| Thm 2.1 | **Correct** (all 5 steps); two improvements (§2.3) |
| Lemma 2.3 | Correct |
| Cor 2.2 | Correct (arithmetic re-done); tolerance can be doubled (§3.2) |
| Prop 3.1 | Correct; "up to constants" should be "up to one extra $\log_2M$ in $s$" |
| Prop 3.2 | Correct (strictly glued clusters) |
| Prop 3.3 | Correct |
| §3.3 radical ladder | Correct after one fix ($\gamma\ge1$ needs 4 bad pieces, not 3) |
| §3.4 nested chain | Correct for compatible phases; **parenthetical Wrong** (Haar chain) |
| §3.5 Toeplitz | Sketch stands for $U=\emptyset$; "whatever the signs" **Wrong** with low pieces |
| §4.1–4.3, integrality | Correct |
| Conj 5.1 (PCC) as stated | **Refuted** (§7.1) |
| "Low pieces enter only through $\lvert\Lambda\cap U\rvert$" | **Wrong** (they also enter through $U$ in $\lambda_0,\lambda^\perp$) |
| Fattening "PCC holds trivially" | Correct only when $D\ge s$ (true automatically iff $s\le T$) |
| "Not BG-hard" | Remark only: no transfer is known, and none is proved absent |

## 1. Lemmas 1.1 and 1.2

**Lemma 1.1. Correct.**
- $\lVert P_Ef\rVert^2=\langle P_Ef,f\rangle=\sum_i\langle e_i,f\rangle=\sum_i\langle e_i,P_{E_i}f\rangle$ is valid because $e_i\in E_i$.
- Cauchy–Schwarz and $\sum\lVert e_i\rVert^2\le\lVert P_Ef\rVert^2/\lambda_{\rm cl}$ finish the proof.
- $\lambda_{\rm cl}>0$ forces the sum to be direct.
- The remark "contains the Gershgorin form" is right: 21 Lemma 1.1's first display is $\lambda_{\rm cl}\ge1-\lVert B\rVert$.
- Theorem 2.1 does not use Lemma 1.1. Its $\lambda_0$ is defined through the infimal decomposition norm $\nu$, which is insensitive to intersections $E_i\cap E_{i'}$. This is strictly better than $\lambda_{\rm cl}$, which is $0$ as soon as two classes share a vector.

**Lemma 1.2. Correct.**
- $Z_0+\mathrm{span}B'=Z_0\oplus W$ orthogonally, so the captures add.
- $\langle\sum a_ib_i^\perp,w\rangle=\sum\bar a_i\langle b_i,P_{Z_0^\perp}w\rangle$, and $\lVert\sum a_ib_i^\perp\rVert^2=a^\ast G^\perp a\ge\lambda^\perp\lVert a\rVert^2$. Hence $\mathrm{cap}(W;w)\le\sum_i\lvert\langle b_i,P_{Z_0^\perp}w\rangle\rvert^2/\lambda^\perp$.
- Finally $\lvert\langle b_i,P_{Z_0}w\rangle\rvert\le\lVert P_{Z_0}w\rVert=\sqrt{\mathrm{cap}(Z_0;w)}$.
- The reduction to independent $b_i^\perp$ is legitimate: deleting a member whose $b^\perp$ is dependent does not change $Z_0+\mathrm{span}B'$.

*Improvement (Proved).* Expand the square instead of using the triangle inequality termwise:
$$\sum_i\lvert\langle b_i,P_{Z_0^\perp}w\rangle\rvert^2\le2\sum_i\lvert\langle b_i,w\rangle\rvert^2+2\sum_i\lvert\langle P_{Z_0}b_i,P_{Z_0}w\rangle\rvert^2\le2\lvert B'\rvert\varphi+2\,\lambda_{\max}(G_{P_{Z_0}B'})\,\mathrm{cap}(Z_0;w).$$
So the factor $\lvert B'\rvert$ in front of $\mathrm{cap}(Z_0;w)$ can be replaced by $\lambda_{\max}$ of the Gram of the *projections* $P_{Z_0}b_i$. That is $\le\lambda_{\max}(G_{B'})$, and it is often $O(1)$.

## 2. Theorem 2.1, line by line

### 2.1 The five steps. Verdict: Correct

1. **Private part.** 03 Lemma 2.1 gives $\lVert v\rVert^2\ge\sum_j\lvert c_j\rvert^2\pi_j\ge\eta\sum_{j\in L}\lvert c_j\rvert^2$. The private regions are disjoint, and on its private region $v=c_j\tau_j$. Then $\sum_L\lvert c_j\rvert\le\sqrt{M_L/\eta}\lVert v\rVert$ by Cauchy–Schwarz, $\lVert v_L\rVert\le\sum_L\lvert c_j\rvert$ (unit pieces), and $\lVert y\rVert\le\lVert v\rVert+\lVert v_L\rVert$. Correct.
2. **Target split.** $u=\Pi_Uu+u''$ and $v=v_L+y$ give the three terms.
   - The first bound is Cauchy–Schwarz.
   - For the second, $\lvert\langle\tau_j,u''\rangle\rvert\le2^{-m_j/2}\lvert A_j\cap\Lambda\rvert N^{-1/2}\le\sqrt{\rho_k/N}$, by the definition of $\rho_k$ (a max over all flats, phase-free).
   - **Nothing uses that $U$ is a union of flats.** Any set $U\supseteq\bigcup_{H_{\rm lo}}A_j$ works in every step.
3. **$\mathrm{cap}(Z_0;u'')\le C_0/\lambda_0$.**
   - $L^2(U)+E_{\rm t}=L^2(U)\oplus\mathbf 1_{U^c}E_{\rm t}$, since $e=\mathbf 1_Ue+\mathbf 1_{U^c}e$ and the two summands have disjoint supports.
   - $u''\perp L^2(U)$, so $\mathrm{cap}(Z_0;u'')=\sup_e\lvert\langle\mathbf 1_{U^c}e,u''\rangle\rvert^2/\lVert\mathbf 1_{U^c}e\rVert^2$, and $\langle\mathbf 1_{U^c}e,u''\rangle=\langle e,u''\rangle=\langle\sum e_i,u''\rangle$ for any decomposition modulo $L^2(U)$.
   - 10 Thm 1.4 in frame $Q_i$ (unimodular, as required) gives $\lvert\langle e_i,u''\rangle\rvert\le\lVert e_i\rVert\lVert\hat P_{S_i}\bar Q_iu''\rVert\le\lVert e_i\rVert\sqrt{\mathrm{cost}_i}$. Here $\bar Q_iu''$ is again a sub-target, and Lemma 1.3 bounds each block.
   - Cauchy–Schwarz over $i$ gives $C_0\,\nu(e)$, and $\nu(e)\le\lVert\mathbf 1_{U^c}e\rVert^2/\lambda_0$.
   - **Correct.** The key claim (i) is right: $L^2(U)$ contributes nothing to the numerator, and the angle between $L^2(U)$ and $E_{\rm t}$ enters only through $\lambda_0$.
4. **Peeling.**
   - $\mathrm{span}(H_{\rm lo})\subseteq L^2(U)$, so $y\in Z_0+\mathrm{span}B'$.
   - Lemma 1.2 with $w=u''$ gives $\mathrm{cap}\le\Psi$, using only the hypothesis $\lvert\langle b,u''\rangle\rvert^2\le\varphi$ at the single sub-target $u''$.
   - Then $\lvert\langle y,u''\rangle\rvert=\lvert\langle y,P u''\rangle\rvert\le\lVert y\rVert\sqrt\Psi$. **Correct.**
5. Adding the three bounds is right.

**The charge $\varphi$.** For a stabilizer $b$ of dimension $m$, $\sup_{u''}\lvert\langle b,u''\rangle\rvert^2=(\sum_{x\in A\cap\Lambda\setminus U}\lvert b(x)\rvert)^2/N\le D(m)^22^{-m}/N$. This uses 04 Lemma 2.1 (rigidity). The function $d\mapsto D(d)^22^{-d}$ is decreasing for $d\ge T_0(k)$. **Correct.**

### 2.2 Check of every term of $\Psi$, and whether it is small

$$\Psi=\underbrace{C_0/\lambda_0}_{\rm (A)}+\frac{\lvert B'\rvert}{\lambda^\perp}\Big(\underbrace{\sqrt\varphi}_{\rm (B)}+\underbrace{\sqrt{C_0/\lambda_0}}_{\rm (C)}\Big)^2 .$$
The theorem multiplies $\Psi$ by $(1+\sqrt{M_L/\eta})^2\le6M$, and we need the product $\le F$.
- **(A):** $6M\,C_0\,2^{X_0}\le6M^2D(s)2^{-s+X_0}$. This is small once $s\ge X_0+2\log_2M+\log_2N+\log_2D(s)+O(1)$.
- **(B):** $6M\cdot2\lvert B'\rvert2^{X_\perp}\varphi\le12M^2D(T)^22^{-T+X_\perp}/N$. This is $\le F/2$ iff $X_\perp\le T-2\log_2D(T)-2\log_2M-\log_2(24/\rho_k)$. **So $\lambda^\perp$ may be as small as $2^{-T+O(\log)}$.** Cor 2.2's $2X\le T-\dots$ (i.e. $2^{-T/2}$) comes only from using one $X$ for both numbers.
- **(C):** $12M^2C_02^{X_0+X_\perp}\le F/2$ iff $s\ge X_0+X_\perp+3\log_2M+\log_2N+\log_2D(s)+O(1)$. With the improvement of §1 the $3\log_2M$ becomes $2\log_2M+\log_2\lambda_{\max}(G_{P_{Z_0}B'})$.

So the answer to the question asked is **yes**. With $\lvert B'\rvert\le M$ and $\varphi\le D(T)^22^{-T}/N$, everything is small when $\lambda\ge2^{-X}$ and $2X\le T-2\log_2D(T)-2\log_2M-O(1)$. In fact the requirement is weaker ($X_\perp$ up to $\approx T$), provided $s$ is raised accordingly.

**Sanity check: 16/15 (sieve pair on a 10-set, $k=3$), exact.**
- Two pieces on the 9-flat $P$ with $\langle\tau_1,\tau_2\rangle=\tfrac1{16}$. Put both in $B'$, with $U=\emptyset$ and $L=H_{\rm t}=\emptyset$.
- Then $\lambda^\perp=\tfrac{15}{16}$, and each $\lvert\langle\tau_i,u\rangle\rvert^2=120^2/(512N)=\rho_3/N$.
- Lemma 1.2 with $Z_0=0$ gives $\mathrm{cap}\le2\rho_3/N\cdot\tfrac{16}{15}=\tfrac{32}{15}F$. That is exactly the true value: the charges are aligned with the $\lambda_{\min}$ eigenvector $(1,-1)$.
- So Lemma 1.2 is sharp. Theorem 2.1 loses only through the choice of $\varphi$ (here $\varphi$ would be $D(9)^2/(512N)=33/N$ instead of $28.1/N$).

### 2.3 What the theorem really says (Remark)

Theorem 2.1 is an honest bookkeeping theorem. Its whole content sits in $\lambda_0$ and $\lambda^\perp$:
- With $H_{\rm t}=\emptyset$ and $U=\emptyset$ it is "$\mathrm{cap}\le\sum\lvert\langle b,u\rangle\rvert^2/\lambda_{\min}$", which is 05 Prop 2.5(ii).
- With singleton classes (every piece of dimension $\ge s$ is tame in its own frame), tameness buys nothing: $\lambda_0$ becomes the restricted Gram conditioning.
- Frames help only through **within-class** freedom: 10 Thm 1.4 needs no conditioning inside a class.

So the claims (i) and (ii) of 30 ("window-free") are correct, but they **relocate** the window. Nothing is lost at the interface, and everything is now in the conditioning numbers. Whether this is progress depends entirely on PCC (§7).

## 3. Lemma 2.3 and Corollary 2.2

**Lemma 2.3. Correct.**
- $\inf_{x\in L^2(U)}\lVert f-e-x\rVert^2=\lVert\mathbf 1_{U^c}(f-e)\rVert^2$, attained at $x=\mathbf 1_U(f-e)$.
- $\lambda^\perp=\inf_a\mathrm{dist}(Ba,Z_0)^2/\lVert a\rVert^2$ is the Rayleigh quotient of $G^\perp$ on the reduced family.
- The reading "spatial shell $U^c$" is right.

**Cor 2.2. Correct.** Arithmetic re-derived:
- $\Psi\le3M2^{2X}(\varphi+C_0)$ and $(1+\sqrt{2M})^2\le6M$ (at $M=1$: $5.83$).
- (a) gives $18M^22^{2X}\varphi\le F/2$, and (b) gives $18M^32^{2X}D(s)2^{-s}\le F/2$.
- $C_0\le MD(s)2^{-s}$: each tame piece contributes one block of dimension $\ge s\ge T_0$.
- The contrapositive at $\mathrm{cap}\ge1-\delta^2$ gives $M(D(T)+2\rho_k)\ge(1-\delta^2)N/3-\rho_k$. The "$M\le N$" in the proof is not needed.
- The scale paragraph is right: $X=T/2-O(k\log n)$, and then $s=T+\log_2M+\log_2N+O(k\log T)$.

Three remarks.
1. **Two separate exponents (Proved, §2.2).** It suffices to have $\lambda^\perp\ge2^{-X_\perp}$ with $X_\perp\le T-2\log_2D(T)-2\log_2M-O(1)$, together with $\lambda_0\ge2^{-X_0}$ and $s\ge X_0+X_\perp+3\log_2M+\log_2N+\log_2D(s)+O(1)$. So the bad-part tolerance is $\approx2^{-T}$, twice the exponent stated.
2. **$U$ is free (Proved, §2.1 step 2).** $U$ may be any set containing the $H_{\rm lo}$ supports. Only $\lvert\Lambda\cap U\rvert$ enters the bound, so Cor 2.2 holds verbatim with $\lvert\Lambda\cap U\rvert\le C\,M\,D(T)$ in place of "union of the low supports". This freedom is exactly what repairs PCC (§7).
3. **Placement of $s$ relative to $T$.** The minimal admissible $s$ is $\le T$ iff $X_0+X_\perp\le T-3\log_2M-\log_2N-O(k\log T)$.
   - If $s\le T$, every heavy piece of dimension $>T$ is tame in its own frame (a singleton class with block $\vec A_j$). Then "bad" is a choice, not a necessity.
   - If $s>T$ (e.g. at $X_0=X_\perp=T/2$), pieces of dimension in $(T,s)$ with full radical are bad. §7.4 uses this dichotomy.

## 4. Propositions 3.1–3.3

**Prop 3.1. Correct.**
- $\lambda_0\ge1-\theta^2$: 10 Lemma 3.2 gives $\lVert\mathbf 1_Ue\rVert^2\le\theta^2\lVert e\rVert^2$ on $Q\hat F_S$ ($\bar Q$ preserves $\mathbf 1_U$-norms), and $\nu(e)\le\lVert e\rVert^2$ with one class.
- $\lambda^\perp\ge(1-\kappa^2)(1-\beta-\gamma)$: 21 Thm 3.3's $U$-mass step bounds $\lVert\mathbf 1_U(t+w)\rVert\le\theta\lVert t\rVert+\theta_bA\le\kappa\lVert t+w\rVert$ for **all** $t\in\hat F_S$ and $w\in\mathrm{span}\{\bar Q\tau_j\}$ (I re-derived it: $\sqrt2\max(\theta,\theta_b)(\lVert t\rVert^2+A^2)^{1/2}$ and the Gram step). Apply it to $t=-\bar Qe$, $w=\bar QBa$.
- Constants: $\lambda_0\ge\tfrac78$ and $\lambda^\perp\ge\tfrac12\cdot\tfrac12=\tfrac14$. Correct.
- *Fix to the wording "reproduces Cor 3.3' up to constants".* Theorem 2.1's (C) term has $\lvert B'\rvert C_0$, where 21 Thm 3.3 has $C_0$. So the tame threshold needs one more $\log_2M$ (cost $\le F/M^2$ instead of $F/(8M)$). It is harmless, but it is not "constants". With the §1 improvement, $\lvert B'\rvert$ becomes $\lambda_{\max}(G_{P_{Z_0}B'})$, which is $O(1)$ under Cor 3.3' (since $\gamma\le\tfrac14$), and then it is constants.
- The containment needs the wild pieces to have dimension $>T$, for $\varphi$. Under Cor 3.3' they do ($\ge T+2\log_2M+3$). For low-dimensional wild pieces one must take $\varphi=F$, and then the private factor $6M$ bites, as 21 already cautions.

**Prop 3.2. Correct** for strictly glued clusters (31's caveat on Cor 2.2(b)).
- The Gershgorin display is 21 Lemma 1.1's first line with 25 Prop 2.1 cosines.
- The $\mathbf 1_U$ bound is 10 Lemma 3.2 with one block $\mathrm{core}_i$ through the origin ($s_i=1$).
- Subtracting gives the claim.
- *Wording.* "Rows $\ge1$ with polynomial conditioning are fine" is a statement about the **true** $\lambda_0$, not a consequence of Prop 3.2, whose bound is vacuous when $\lVert b\rVert\ge1$. No tool here lower-bounds $\lambda_0$ in that regime.

**Prop 3.3. Correct.**
- $\min_c\lVert\mathbf 1_{U^c}(\sum a\tau-\sum c\tau)\rVert^2\ge\mu(\lVert a\rVert^2+\lVert c\rVert^2)$ is $\lambda_{\min}(G_U)\ge\mu$ applied to the joint coefficient vector.
- $\lVert\mathbf 1_{U^c}e\rVert^2\ge\mu\lVert c\rVert^2\ge\mu\lVert e\rVert^2/\lVert G_{\rm t}\rVert\ge\mu\,\nu(e)/\lVert G_{\rm t}\rVert$.
- The "no frame" corollary $\Psi\le M\varphi/\mu$ is right. $\lambda_{\min}(G_U)\ge\mu>0$ already forces independence, so no reduction is needed.

## 5. The tests

### 5.1 Radical ladder (§3.3). Correct after one fix

- $\langle\tau_i,\tau_j\rangle=2^{-m}2^{m-2d}2^d=2^{-d}$ with $d=\lvert i-j\rvert$. Correct.
- The KMS($\tfrac12$) symbol $\tfrac34/(\tfrac54-\cos\vartheta)$ has range $[\tfrac13,3]$. Correct.
- $R_1(\tau_j)=\mathrm{span}(e_1,\dots,e_{2j})$. Correct.
- The Markov identity $P_{E_{\rm t}}\tau_i=2^{-(J-i)}\tau_J$ is correct. The Schur complement satisfies $\lambda_{\min}\ge\lambda_{\min}(\mathrm{KMS})\ge\tfrac13$.
- The averaging over $R_J$ is correct: $\mathbb E_{\F_2^2}(-1)^{ab}=\tfrac12$ per pair.
- **Fix.** "$\gamma\ge1$ as soon as three consecutive pieces are bad" confuses the row sum with $\lVert G_{\mathcal B}-I\rVert$.
  - For three pieces the off-diagonal part $\begin{pmatrix}0&1/2&1/4\\1/2&0&1/2\\1/4&1/2&0\end{pmatrix}$ has norm $(\tfrac14+\sqrt{\tfrac1{16}+2})/2=0.843<1$.
  - With four pieces the norm is $\approx1.08>1$.
- The conclusion "no admissible split in $Q=1$ for $s\ge6$" still holds.
  - At $s=6$, $\beta^2=\sum_{z<J\le t}4^{-(t-z)}\approx0.44$, so $\beta+\gamma\approx1.5$.
  - At $s=4$ it already holds ($\beta\approx0.65$, $\gamma=\tfrac12$).

### 5.2 Nested chains (§3.4). Correct for compatible phases; the parenthetical is WRONG

For $\tau_j=2^{-j/2}\mathbf 1_{A_j}$ (or any compatible linear phases, i.e. restrictions of one global character) the computation is correct: $L=2^{-1/2}(I-qS)^{-1}$ and $\lambda\ge1/(2(1+2^{-1/2})^2)=0.1716$. This agrees with referee 32's KMS($2^{-1/2}$) limit.

**Counterexample to "any $\pm1$-linear phases give the same moduli below" (Proved): the Haar chain.**
- *Setup.* $A_j=\mathrm{span}(e_1,\dots,e_j)$, $g_j=2^{-j/2}\mathbf 1_{A_j}$, and
$$\tau_j=2^{-j/2}(-1)^{x_j}\mathbf 1_{A_j}=\sqrt2\,g_{j-1}-g_j\qquad(j\ge1).$$
  These are the Haar wavelets, a $\pm1$-linear phase on each $A_j$. They are pairwise **orthogonal**: for $i<j$, $x_j=0$ on $A_i$ and $\sum_{A_i}(-1)^{x_i}=0$.
- *Restriction.* Let the low pieces be $j\le T$, so $U=A_T$, and let every piece $T<j\le L$ be bad. On $U$, $\mathbf 1_U\tau_j=v_j\,g_T$ with $v_j=2^{(T-j)/2}$, a rank-one structure. Since the full Gram is $I$,
$$G_U=I-vv^\ast,\qquad \lambda_{\min}(G_U)=1-\lVert v\rVert^2=1-\sum_{j=T+1}^L2^{T-j}=2^{-(L-T)} .$$
- *Explicitly.* $\sum_{j=T+1}^L2^{(L-j)/2}\tau_j=2^{(L-T)/2}g_T-g_L$ telescopes: exponentially large coefficients give a vector concentrated on $U$.
- So in the presented basis $\lambda^\perp=2^{-(L-T)}$, and Cor 2.2 fails as soon as $L-T>X$. The moduli of the shell coefficients are those of the coherent chain, but the signs change $\sigma_{\min}$ from $0.41$ to $2^{-(L-T)/2}$.
- *Tameness does not help (Proved).* Declare the $\tau_j$ with $j\ge s$ tame ($Q=1$, full radical $\vec A_j$). Then $\lambda_0\ge1-2^{T-s+1}$ is fine. But the bad part $T<j<s$ has, by the Schur complement of $I-vv^\ast$,
$$\lambda^\perp=1-\frac{\lVert v_{\rm b}\rVert^2}{1-\lVert v_{\rm t}\rVert^2}=\frac{2^{T-L}}{1-2^{T-s+1}+2^{T-L}}\approx2^{-(L-T)} .$$
  The reason: the tame span contains $2^{(L-s+1)/2}g_{s-1}-g_L$, so $\mathbf 1_{U^c}g_{s-1}$ lies within $2^{-(L-s+1)/2}$ of $\mathbf 1_{U^c}E_{\rm t}$. Making everything tame instead gives $\lambda_0=1-\lVert v\rVert^2=2^{-(L-T)}$. **Every split of the presented pieces fails.**
- *Repair.* Re-base everything: $\mathrm{span}\{\tau_j\}_{j>T}\subseteq L^2(U)+\mathrm{span}\{g_j\}_{j>T}$, with $H_{\rm t}=\emptyset$ and $B'=\{g_j\}_{T<j\le L}$. This is the coherent chain, with $\lambda^\perp\ge0.1716$. Mixed choices (re-based bad part plus tame $\tau_{j\ge s}$) fail again, for the reason just given.
- So the Haar chain is **not** a counterexample to Thm 2.1 or to PCC. It is a counterexample to the §3.4 claim as written. It shows that PCC's re-basing clause is essential: the natural tame/bad splits of an orthonormal family of Fourier-tame pieces can all be exponentially ill-conditioned on $U^c$.

**Consequence for §3.5 (Toeplitz, Sketch).** The Haar chain is stationary with $c_d=0$ for $d\ne0$ (symbol $f\equiv1$), yet its restricted Gram has $\lambda_{\min}=2^{-(L-T)}$. So "Theorem 2.1 closes stationary chains **whatever the signs**" is **Wrong** once low pieces are present. The Toeplitz argument controls only the unrestricted Gram ($U=\emptyset$), as 30 itself notes in passing ("without $U$"). The Hand-back's item 8 must carry that restriction.

### 5.3 $P$ disjoint straddling pairs (§4.2). Correct

- Translation does not move Fourier supports, so all $P$ tame pieces share the coset $R_J^\perp$.
- $\theta_Z^2=\tfrac14$ per bad piece, so $\beta^2=P/4$ (exact union) or $P^2/4$ (union bound).
- The true $G^\perp$ is $\tfrac34I$: disjoint supports make everything block-diagonal, and in each block $\mathrm{dist}(\tau_{J-1},\mathbb C\tau_J)^2=1-\tfrac14$.
- The diagnosis is right: a Frobenius-type sum is used where a minimum eigenvalue is needed.

## 6. The refutations of methods (§4, §5 last paragraph)

- **4.1 Correct** (pigeonhole count).
- **4.2 Correct** (as §5.3).
- **4.3 Correct as arithmetic of the bound.** With $(a+b)^2\le2a^2+2b^2$, $c_i\le c_{i-1}(1+2\lvert B_i\rvert/\lambda_i)+2\lvert B_i\rvert\varphi/\lambda_i$, and this compounds to $3^K$. It refutes shell-by-shell peeling via Lemma 1.2's bound. It does not refute peeling with the exact identity; but that is just the joint peel.
- **Integrality: Correct.**
  - $G_U=DMD$ with $M$ Hermitian over $\Z[i]$ and $D=\mathrm{diag}(2^{-m_j/2})$: restricted inner products are sums of 4th roots of unity.
  - A nonsingular $M$ has $\det M\ge1$, and $\lambda_{\min}(M)\ge\det M/\lVert M\rVert^{q-1}$.
  - This gives $2^{-q(m_{\max}+\log_2q)}$, which is useless.

## 7. Conjecture 5.1 (PCC)

### 7.1 PCC as stated is false (Refuted; the example is Proved)

In PCC the partition is Cor 2.2's: $L$ = non-heavy ($\pi_j\ge\tfrac12$), $H_{\rm lo}$ = heavy of dimension $\le T$, $U$ = union of the $H_{\rm lo}$ supports; the rest is tame or bad.

**The point gadget.**
- Let $A$ be a $(T+1)$-flat, identified with $\F_2^{T+1}$, with a point $p$ ($y=0$).
- Let $F_i=\{y:y_1=\dots=y_{i-1}=0,\ y_i=1\}$ for $i=1,\dots,T+1$. These flats have dimensions $T,T-1,\dots,0$ and partition $A\setminus\{p\}$.
- The family is the $T+2$ pieces $g=2^{-(T+1)/2}\mathbf 1_A$ and $h_i=\lvert F_i\rvert^{-1/2}\mathbf 1_{F_i}$. Any number of far-away private pieces may be added to reach any $M\le n^{2+\epsilon}$.

**Classification.**
- Every $F_i\subseteq A=\mathrm{supp}\,g$, so $\pi(h_i)=0$ and $h_i\in H_{\rm lo}$. Hence $U=A\setminus\{p\}$.
- $\pi(g)=2^{-(T+1)}$, so $g$ is heavy of dimension $T+1>T$: it must be tame or bad.

**Proposition 7.1. Proved.** For this family:
- if $g$ is tame, then $\lambda_0=2^{-(T+1)}$;
- if $g$ is bad, then every admissible $B'$ (stabilizer states of dimension $>T$, reduced to a basis of size $q\le\lvert B'\rvert$) has $\lambda^\perp\le q\,2^{-(T+1)}\le M2^{-(T+1)}$.

So PCC$_T$ fails whenever $\log_2M<(1-c_k)T+1$. That holds throughout PCC's range, since Cor 2.2 forces $c_k<\tfrac12$ and $T\ge C_k\log^2n$.

*Proof.*
- **Tame.** $E_{\rm t}=\mathbb Cg$ and $E_{\rm t}\cap L^2(U)=0$, so $\nu(g)=1$. Then $\lVert\mathbf 1_{U^c}g\rVert^2=\lvert g(p)\rvert^2=2^{-(T+1)}$.
- **Bad.** $Z_0=L^2(U)$ and $f:=\delta_p=2^{(T+1)/2}P_{Z_0^\perp}g$ lies in $W=\mathrm{span}\{P_{Z_0^\perp}b_i\}$. Write $f=\sum a_iP_{Z_0^\perp}b_i$. Since $f\in Z_0^\perp$,
$$1=\langle f,f\rangle=\sum_i\bar a_i\langle b_i,f\rangle=\sum_i\bar a_i\,b_i(p),$$
  and $\lvert b_i(p)\rvert\le2^{-(T+1)/2}$ because $\dim b_i\ge T+1$. So $\lVert a\rVert_1\ge2^{(T+1)/2}$ and $\lVert a\rVert_2^2\ge2^{T+1}/q$. Hence $\lambda^\perp\le\lVert f\rVert^2/\lVert a\rVert^2\le q2^{-(T+1)}$. $\square$

*Why it is harmless.* The true capture of the gadget is $\le\lvert\Lambda\cap A\rvert/N\le D(T+1)/N$. Theorem 2.1 loses because it charges $g$ through its $U^c$-restriction, whose norm is $2^{-(T+1)/2}$, while its charge $\varphi$ is computed from its full norm.

**A naive repair fails: the pair gadget (Proved).**
- One might absorb into $H_{\rm lo}$ every high piece with $\lVert\mathbf 1_{U^c}\tau\rVert^2\le2^{-X}$. Such pieces have dimension $\le\log_2\lvert U\rvert+1\le T+\log_2M+1$, and absorbing them barely enlarges $U$.
- But take $g_+=2^{-(T+1)/2}\mathbf 1_A$ and $g_-=2^{-(T+1)/2}(-1)^{\ell}\mathbf 1_A$ with a linear $\ell$, and cover $A\cap\{\ell=0\}\setminus\{p\}$ (a $T$-flat minus a point) by $T$ low flats.
- Each $g_\pm$ has $U^c$-mass $\approx\tfrac12$, so nothing is absorbed.
- Yet $\mathbf 1_{U^c}(g_++g_-)=2^{(1-T)/2}\delta_p$, and $\delta_p\in W$. The proof of Prop 7.1 gives $\lambda^\perp\le q2^{-(T+1)}$ again. Tame options give $\lambda_0\le2^{-T}$ (one class $\{g_+,g_-\}$ in $Q=1$, with $e=g_++g_-$ and $\nu(e)=2$).

### 7.2 The general obstruction to re-basing (Proved)

**Lemma 7.2 ($\ell^1$-localisation bound).** Let $W=P_{Z_0^\perp}\mathrm{span}(H_{\rm b})$. For every admissible $B'$ (unit stabilizer states of dimension $>T$, reduced basis of size $q$),
$$\lambda^\perp\ \le\ q\,2^{-(T+1)}\,\min_{f\in W,\ \lVert f\rVert=1}\lVert f\rVert_1^2 .$$
*Proof.* As in Prop 7.1: $1=\sum\bar a_i\langle b_i,f\rangle\le\lVert a\rVert_1\lVert f\rVert_1\max_i\lVert b_i\rVert_\infty$, and $\lVert b_i\rVert_\infty\le2^{-(T+1)/2}$. $\square$

This answers the referee question "can the bad part always be re-based by stabilizer states of dimension $>T$?". **No.** Re-basing at tolerance $2^{-X}$ is impossible as soon as the peeled space $W$ contains a unit vector with $\lVert f\rVert_1^2<2^{T+1-X}/q$, e.g. one supported on fewer than $2^{T+1-X}/M$ points.

**The obstruction is exactly the harmless part.** Such an $f$ has $\lvert\langle f,u''\rangle\rvert^2\le\lVert f\vert_\Lambda\rVert_1^2/N\le\lVert f\rVert_1^2/N$, which is tiny. So the directions that defeat $\lambda^\perp$ are the ones whose capture is trivially controlled by $\ell^1$. This suggests the right repair is an **$\ell^1$ peel**, not a conditioning hypothesis (Hand-back, next step 1).

### 7.3 A corrected conjecture (PCC$'$)

Theorem 2.1 allows any $U\supseteq\bigcup_{H_{\rm lo}}A_j$ (§2.1 step 2). Only $\lvert\Lambda\cap U\rvert$ is paid, and **points off $\Lambda$ are free**. So:

**Conjecture 7.3 (PCC$'_T$).** Suppose $M\le n^{2+\epsilon}$ and $T\ge C_k\log^2n$. Every family of $M$ stabilizer pieces admits:
- a set $U\supseteq\bigcup_{H_{\rm lo}}A_j$ with $\lvert\Lambda\cap U\rvert\le C\,M\,D(T+\log_2M)$;
- tame classes with blocks $\ge s$ (Cor 2.2(b), or the two-exponent version of §3);
- an admissible $B'$ with $\lvert B'\rvert\le M$;

such that $\lambda_0\ge2^{-X_0}$ and $\lambda^\perp\ge2^{-X_\perp}$, with $X_\perp\le T-O(k\log T+\log M)$ and $X_0=O(T)$.

- Cor 2.2 with the §3 remarks shows that PCC$'$ gives $\chi_\delta(D^n_k)=\Omega_k(n^k/(T+\log M)^k)$ (Proved conditional).
- *Status against the tests (Proved).*
  - Point gadget: $U'=U\cup\{p\}=A$ costs $\le1$ layer point. Then $g\in L^2(U')\subseteq Z_0$, so $P_{Z_0^\perp}g=0$ and $g$ is deleted in Lemma 1.2's reduction.
  - Pair gadget: $U'=A\cap\{\ell=0\}$; then $\mathbf 1_{U'^c}g_+=-\mathbf 1_{U'^c}g_-$ is an exact dependence, so $B'=\{g_+\}$ and $\lambda^\perp=\tfrac12$.
  - Haar chain: re-base (§5.2).
  - Ladder, straddling pairs, 16/15, 32/31, Kerdock clusters with $p\ll2^{d/2}$ (Gershgorin), 21 Cor 3.3' and 25 §5 are as in 30.
- *Gadget budget.* Each localisation gadget needs a high piece at most $\log_2M+O(1)$ dimensions above the covering flats: a $d$-flat covered up to a set $P$ by $\le M$ flats of dimension $\le T$ needs $2^d-\lvert P\rvert\le M2^T$. So repairing all of them costs $\le M\,D(T+\log_2M+1)$ layer points, which is within the budget. **This is only a Sketch**: gadgets can be nested or chained, and I have not proved that one $U$ repairs all of them at once.
- **Status of PCC$'$: Open.** 30's "Plausible" should be downgraded to Open until PCC$'$ (or an $\ell^1$-peel theorem) is tested on families that combine low covers with re-basing-resistant (rigid) high spans. 30's evidence list consists of families with $U=\emptyset$, coherent phases, or $X=O(1)$. None of them probes the interaction with $U$, which is where both counterexamples here live.

### 7.4 The hardness discussion (§5 of 30)

- **"Low pieces enter Theorem 2.1 only through $\lvert\Lambda\cap U\rvert$ (Proved)": Wrong as a general statement.** They enter $\lambda_0$ and $\lambda^\perp$ through $U$ (Prop 7.1 is built entirely from low pieces). What is true: a family consisting only of low pieces, such as a rigid tower, pays only $\lvert\Lambda\cap U\rvert$. Towers *combined with* high pieces are untested.
- **Fattening $V\otimes\ket+^{\otimes D}$ gives tame families: Correct iff $D\ge s$.** The block is $R_1(\tau)\oplus\F_2^D$.
  - If $s\le T$ (small $X_0+X_\perp$, §3 remark 3), this is automatic for $D>T$.
  - If $s>T$, fattenings with $D\in(T,s)$ are bad. Then PCC on them is a re-basing statement for $V$ itself.
  - Graph-state fattening: the same.
- **Mixed graph states (Sketch in 30):** the dichotomy has a gap. Entries $\le2^{-(D-s)/2}$ decouple $\le M$ graph-state classes only if $D-s\ge2\log_2M+2$. The cross-class cosine is exactly $\lvert\langle g_1,g_2\rangle\rvert$ for tensor spans, so Lemma 1.1 applies. Fix: use threshold $D-s-2\log_2M-2$ for "tame in the $g_1$ frame". It remains a Sketch.
- **Does PCC$'$ transfer BG-hardness? My attempt fails (Remark).**
  - With $H_{\rm t}=\emptyset$, PCC$'$ gives an $\ell^2$ coefficient bound $\sum\lvert a_b\rvert^2\le2^{X_\perp}$. With $U=\emptyset$ and $\psi\otimes\ket+^{\otimes D}$ in the span, that gives stabilizer extent $\xi(\psi)\le q2^{X_\perp}$ ($\xi$ is multiplicative against stabilizer factors). For $\psi=\ket T^{\otimes m}$ this would force $\chi\ge1.17^m2^{-X_\perp}/2$.
  - But this regime needs every piece to be non-tamable, i.e. all dimensions in $(T,s)$. That window is empty if $s\le T$, and has width $O(\log n)$ if $X_0+X_\perp\approx T$. So $m=O(\log n)$, and nothing transfers.
  - With tame classes of size $\ge2$ there is no coefficient bound at all.
  - So I agree with 30's conclusion "no known transfer", and it is a Remark, not a Sketch of non-hardness.

## Hand-back

**Verdicts.**
1. **Correct:**
   - Lemma 1.1 and Lemma 1.2;
   - **Theorem 2.1**: all five steps, including the target split (step 3: $L^2(U)$ contributes nothing to $\mathrm{cap}(Z_0;u'')$) and the peel (step 4);
   - Lemma 2.3;
   - Cor 2.2 (arithmetic re-done);
   - Props 3.1, 3.2 (strict gluing) and 3.3;
   - §4.1–4.3 and the integrality remark.

   Theorem 2.1 is exact on 16/15. The window and crowding are indeed invisible to it: they are moved into $\lambda_0$ and $\lambda^\perp$.
2. **Correct after fixes:**
   - Prop 3.1: "up to constants" should be "up to one extra $\log_2M$ in $s$", or constants with the §1 improvement.
   - §3.3: $\gamma\ge1$ needs four consecutive bad pieces ($0.843$ for three). The conclusion stands.
   - Prop 3.2's reading: rows $\ge1$ are fine only if the true $\lambda_0$ is not tiny, which nothing proves.
3. **Wrong:**
   - §3.4's parenthetical "any $\pm1$-linear phases give the same moduli". **Haar chain:** $G_U=I-vv^\ast$ with $\lambda_{\min}=2^{-(L-T)}$ exactly. Every tame/bad split of the presented pieces is exponentially ill-conditioned; only re-basing by the uniform chain works.
   - §3.5 "whatever the signs": holds only with $U=\emptyset$.
   - §5 "low pieces enter only through $\lvert\Lambda\cap U\rvert$".
4. **Refuted: Conjecture 5.1 (PCC) as stated.**
   - A $(T+2)$-piece point gadget (Prop 7.1) has $\lambda_0=2^{-(T+1)}$ or $\lambda^\perp\le M2^{-(T+1)}$ for every choice.
   - The pair gadget defeats the naive absorption repair.
   - Both are harmless for capture. So "every residual collapses into PCC" is false as worded: PCC also fails on benign families.
5. **New, Proved:**
   - (i) $U$ in Thm 2.1 / Cor 2.2 may be any superset of the low supports; only $\lvert\Lambda\cap U\rvert$ is paid.
   - (ii) Separate exponents: $\lambda^\perp\ge2^{-X_\perp}$ with $X_\perp\approx T-2\log_2(MD(T))$ suffices. That is **tolerance $2^{-T}$, not $2^{-T/2}$**; $\lambda_0$ is paid in $s$.
   - (iii) Lemma 1.2's $\lvert B'\rvert$ on the $\mathrm{cap}(Z_0)$ term can be replaced by $\lambda_{\max}(G_{P_{Z_0}B'})$.
   - (iv) **Lemma 7.2:** $\lambda^\perp\le q2^{-(T+1)}\min_{f\in W}\lVert f\rVert_1^2/\lVert f\rVert^2$. So re-basing by states of dimension $>T$ is impossible whenever the peeled space contains an $\ell^1$-localised vector. Those are exactly the directions with trivially small capture.
6. **Conjecture 7.3 (PCC$'$):** PCC with $U$ optimised at layer cost $\le CMD(T+\log_2M)$. It survives every test here: both gadgets, Haar, the ladder, straddling pairs, 16/15, 32/31, Kerdock. **Status: Open.** Downgrade 30's "Plausible": its evidence never combines low covers with high spans, which is where both counterexamples live.

**Best exponent.** Unconditionally unchanged. Conditionally on PCC$'$, $\chi_\delta(D^n_k)=\Omega_k(n^k/(T+\log M)^k)$, as 30 says. The tolerance on $\lambda^\perp$ is $2^{-T+O(\log)}$, i.e. $2^{-n^{1/3-\epsilon}}$ at $k=3$ and $2^{-n^{3/5-\epsilon}}$ at $k=5$.

**Is PCC decisive?** Not yet. Theorem 2.1 is a correct and clean reduction, but PCC-type hypotheses are about the presented or re-based span *on $U^c$*. Two phenomena make them fail for harmless reasons:
- $\ell^1$-localised peeled directions (the gadgets);
- orthonormal families whose $U$-parts are nearly one vector (Haar).

A decisive version must price these by $\ell^1$ / coverage, not by conditioning.

**Next steps.**
1. **$\ell^1$ peel (the natural fix of Lemma 7.2).** Split $W=W_{\rm loc}\oplus W_{\rm spr}$, where $W_{\rm loc}$ is spanned by near-minimisers of $\lVert f\rVert_1/\lVert f\rVert$ below $2^{(T-X)/2}$. Charge $W_{\rm loc}$ by $\lVert f\vert_\Lambda\rVert_1^2/N$ (coverage-type), and apply Lemma 1.2 to $W_{\rm spr}$ only. The open question is whether $W_{\rm spr}$ then has an admissible basis with $\lambda^\perp\ge2^{-X}$. That would be PCC$''$, a statement with the gadget obstruction removed by construction.
2. Test PCC$'$ on **low covers + Haar-type high chains with non-compatible phases** (mixed interleaved chains, 22's open test), where re-basing by uniform chains is unavailable.
3. Small numerics: for the nested ladder with rank-1 $\Z_4$ steps (30's next step 2), compute the restricted Gram **and** the best re-basing, not just the presented $\lambda_{\min}$. The Haar chain shows the presented $\lambda_{\min}$ can be $2^{-L}$ while PCC holds.

**For the coordinator / REPORT.** Replace "Conjecture 5.1 (PCC) ... Plausible, no known violation" with:
- "PCC as stated **Refuted** (35, point gadget)";
- "corrected PCC$'$ ($U$ optimised) Open";
- "Thm 2.1 Correct; tolerance on $\lambda^\perp$ is $2^{-T}$".
