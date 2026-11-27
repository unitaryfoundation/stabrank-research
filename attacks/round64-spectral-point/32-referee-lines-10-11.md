# Referee report: lines 10 and 11 (round 64)

Referee: independent (did not write the files checked). Files checked, not edited:
`10-short-relations.md`, `11-rank-reducing-instruments.md`. No code was run; every check below is by hand.

## 0. Conventions used in this report

- Verdicts: **Correct**, **Minor** (correct after the stated fix), **Wrong**. "Conditional" is added when a literature input could not be confirmed.
- $\zeta=e^{i\pi/4}$, $\tau_m(x)=\zeta^{|x|}$, pairing $\langle\lambda,f\rangle=\sum_x\lambda_xf(x)$ without conjugation, as in line 10.
- Numerical values used: $\sin\frac\pi8=0.38268$, $\log_2\sin\frac\pi8=-1.3858$, $2\sin\frac\pi8=0.76537$, $\log_2\frac43=0.41504$, $\log_2\frac1{1-e^{-1}}=0.6617$, $\prod_{k\ge1}(1+2^{-k})=2.384$.
- Line 10 works with unnormalised functions with values in $\{0,\pm1,\pm i\}$ and the sup norm; line 11 works with unit vectors and the $\ell_2$ norm. I keep each file's convention and say so where the difference matters (A1, A4).

**Overall.** I redid every step of the nine claims and found no wrong statement and no gap in a proof. All nine verdicts are **Correct**. What I add is listed under "Notes" in each section. The ones a coordinator should act on:

1. (A3) The Bombieri–Vaaler statement is quoted correctly, to my memory. Independently of it, an elementary pigeonhole argument (given in A3) proves the same proposition with $\frac1\beta$ in place of $\frac1{2\beta}$, so nothing in line 10 is conditional on the literature except that constant.
2. (A3, wording outside the refereed claims) Line 10 says "TE is the statement $\tau_m\notin\widetilde W_\beta$" and card S41607 says "equivalent to S41583 up to constants". Only one direction is proved: $\tau_m\notin\widetilde W_\beta$ for all families implies TE. The card should say "implies".
3. (A1, convention) "$B=1.39$" is in the sup-norm convention of `03`, Section 4. In the normalised $\ell_2$ convention of the brief it is $B=1.89$. Harmless, since TE allows any $B$.
4. (A4) The near miss of Proposition 6.1 is realised with bounded coefficients ($\|c\|_1<2$): it is not a rank–extent effect. The Gram statement asked for is in A4.
5. (B3) Three cosmetic points in Corollaries 4.5 to 4.7 and the scope paragraph; none changes a statement.

## A1. Theorem 3.1 of line 10

**Verdict: Correct** (all five items, with Lemmas 1.1, 1.2, 2.1, 2.2, 2.3 and Theorem 1.3 on which they rest).

### A1.1 Product functionals and the pairing with $\tau_m$

- *Entries.* $\Phi=\{(1,0),(0,1),(i^a,-1)\}$. Every entry is in $\{0,\pm1,\pm i\}$, and this set is closed under products, so a tensor product has entries in it. $\psi_a=i^a(1,i^{2-a})$, so $\Phi$ is the full list of six single-qubit stabilizer functions up to scalar, and $\langle\psi_a,(1,i^b)\rangle=i^a-i^b$ vanishes iff $a=b$: each element of $\Phi$ kills exactly one of the six, and the map is a bijection. Confirmed.
- *Type table.* With $(Yf)(0)=-if(1)$, $(Yf)(1)=if(0)$ I recomputed all six rows: $\phi_0$: $(Zf)(0)=f(0)$, sign $+$. $\phi_1$: sign $-$. $\psi_0$: $f(1)-f(0)$, sign $-$. $\psi_2$: $-f(1)-f(0)$, sign $+$. $\psi_1$: $i(-i)f(1)-if(0)=-\langle\psi_1,f\rangle$, sign $-$. $\psi_3$: $(-i)(-i)f(1)-if(0)=-f(1)-if(0)=+\langle\psi_3,f\rangle$, sign $+$. The table is right.
- *Pairing.* $\langle\phi_0,\tau_1\rangle=1$, $\langle\phi_1,\tau_1\rangle=\zeta$, $\langle\psi_a,\tau_1\rangle=i^a-\zeta$, with $|1-\zeta|=|i-\zeta|=2\sin\frac\pi8$ and $|-1-\zeta|=|-i-\zeta|=2\cos\frac\pi8$. None is zero, and the pairing of a tensor product with $\tau_m=\tau_1^{\otimes m}$ is the product. So $\langle\lambda,\tau_m\rangle\ne0$ always.
- *Arithmetic with the norm.* Let $k$ be the number of $\psi$-factors. Then $\|\lambda\|_1=2^k\le2^m$ and $|\langle\lambda,\tau_m\rangle|\ge(2\sin\frac\pi8)^k\ge(2\sin\frac\pi8)^m$ (as $2\sin\frac\pi8=0.765<1$). The ratio is $\prod_j|\langle\lambda_j,\tau_1\rangle|/\|\lambda_j\|_1$ with factors $1$, $\sin\frac\pi8$ or $\cos\frac\pi8$, hence at least $\sin(\frac\pi8)^m=2^{-1.3858m}>2^{-1.39m}$. Hölder (Lemma 1.1) then gives $\|g-\tau_m\|_\infty\ge\sin(\frac\pi8)^m$ for every $g\in W$ as soon as $\lambda\in W^\perp$. Confirmed.
- *Equality case of Lemma 1.1.* $g=\tau_m-\theta\,\overline{\lambda_x}/|\lambda_x|$ has $\langle\lambda,g\rangle=\langle\lambda,\tau_m\rangle-\theta\|\lambda\|_1=0$, and $(W^\perp)^\perp=W$ for a nondegenerate bilinear form in finite dimension. Confirmed. (Used in A4, A5.)

### A1.2 Survival probabilities

- *Lemma 2.1.* $gs=s\ne0$ and $g^2=\omega^2$ give $\omega=\pm1$. On $E_g$ the transpose of $g$ multiplies $\lambda$ by $\omega\prod_{j\in S}\epsilon_j=-1$, so $\langle\lambda,s\rangle=-\langle\lambda,s\rangle$. Under the uniform law on $\Phi^m$ each type has probability $\frac13$ and the sign is uniform given the type, so $\Pr[E_g]=\frac12 3^{-|S|}$ (for $|S|\ge1$). Disjoint supports give independence. Confirmed. With all $w_l\le w$ each factor is at most $1-\frac1{2\cdot3^w}$, so the threshold $R<(1-\frac1{2\cdot3^w})^{-t}$ gives $\sum_i\sigma_{1/3}(s_i)<1$; and $(1-x)^{-t}\ge e^{xt}$ gives $c'=\gamma/(2\cdot3^w\ln2)$. Confirmed.
- *Lemma 2.2.* Contracting a coordinate with $\phi_b$ is a restriction, with $\psi_a$ a postselected $X$- or $Y$-measurement; both preserve stabilizer functions (standard, and I accept it). After contracting all coordinates of a block but one, the result is $0$ or a multiple of one of the six functions, and the last uniform factor kills it with probability exactly $\frac16$ by the bijection above. So each block survives with probability at most $\frac56$, independently. Threshold $R<(6/5)^t$. Confirmed.
- *Lemma 2.3 (Gauss sum).* $\psi_\alpha(t)=i^{\alpha+(2-\alpha)t}$ (values $i^\alpha$, $-1$). So $\langle\lambda,s\rangle=i^{c+\sum\alpha_j}\sum_xi^{q'(x)}$ with $a'_j=a_j+2-\alpha_j$ uniform and independent. I redid the translation identity: for $h_j=1$ the integer $x_j$ changes by $1-2x_j$ and $a'_j(1-2x_j)\equiv a'_j+2y_jx_j\pmod4$; the quadratic part changes by $2x^Tbh+2\sum_{j<k}b_{jk}h_jh_k$; the $x$-dependent part is $2x^T(b+D_y)h\equiv0$ for $h\in\ker(b+D_y)$. Hence $\Sigma=i^{\ell(h)}\Sigma$. Given $y$, $a'=y+2\epsilon$ with $\epsilon$ uniform bits, and $\ell(h)\equiv0$ fixes the bit $\langle\epsilon,h\rangle$ or is impossible; on a basis of the kernel these bits are jointly uniform. So the conditional survival probability is at most $2^{-\mathrm{corank}(b+D_y)}$. Confirmed.
- *Second inequality.* $\mathrm{rank}(b+D_y)\le\mathrm{rk}_\Delta+|y+y_0|$ and $\mathbb E\,2^{-\mathrm{Bin}(m,1/2)}=(\frac34)^m$. Confirmed. For $\mathcal D_{1/3}$: restricting to a subcube replaces $b$ by a principal submatrix and changes $a$ by even numbers only, so $y$ stays uniform on the free coordinates; per coordinate the factor is $\frac13\cdot1+\frac13\cdot1+\frac13\cdot\frac12=\frac56$ (type $Z$; not $Z$ and $y_j\ne y_{0,j}$; not $Z$ and $y_j=y_{0,j}$). Confirmed.

### A1.3 The five items and thresholds

1. Small supports: at most $R\,2^{(1-\gamma)m}<2^m$ points are covered, and $|\tau_m|=1$ at an uncovered point. Correct.
2. $R\cdot2^r(\frac34)^m<1$ iff $R<2^{-r}(\frac43)^m$; with $r=\rho m$ this is $R<2^{(0.415-\rho)m}$. Correct.
3. and 4. as in A1.2. Correct. 5. Lemmas 2.1, 2.2 and the second bound of 2.3 are all for $\mathcal D_{1/3}$, so the survival numbers may be added. Correct.

### A1.4 Tests by hand (mine, in addition to those in the file)

*One qubit.*
- $s=(1,i^a)$, $R=1$ (item 2 with $r=0$, $R<\frac43$). Killed by $\psi_a$ only, so $\sigma_0=\frac34$: equality in Lemma 2.3. The true distance is $\min_c\max(|c-1|,|c\,i^a-\zeta|)=\frac12|i^a-\zeta|$, that is $\sin\frac\pi8$ for $a\in\{0,1\}$ and $\cos\frac\pi8$ for $a\in\{2,3\}$. This equals the bound of Lemma 1.1 (equality case) and is at least $\sin\frac\pi8$. Agrees.
- $s=\delta_0$: killed by $\phi_1$, ratio $|\zeta|/1=1$; true distance $1$. Agrees with item 1.

*Two qubits.*
- $s=(1,i)\otimes(1,i)$, stabilized by $Y_1$ and $Y_2$: Lemma 2.1 gives $(\frac56)^2=\frac{25}{36}$, and the exact value is $\frac{25}{36}$ (survival iff neither factor is $\psi_1$). Equality.
- Bell function $\delta_{00}+\delta_{11}$: I recounted $2+16+12=30$ survivors of $36$. The six killers are exactly the events $E_g$ for $g=Z_1Z_2$ ($\phi_0\otimes\phi_1$, $\phi_1\otimes\phi_0$), $g=X_1X_2$ ($\psi_0\otimes\psi_2$, $\psi_2\otimes\psi_0$) and $g=-Y_1Y_2$ ($\psi_1\otimes\psi_1$, $\psi_3\otimes\psi_3$). So Lemma 2.1 accounts for every kill here. Bound $\frac{17}{18}$ for one $g$, true value $\frac56$.
- $s=(-1)^{x_1x_2}$: $uv-u-v-1=0$ with $u=i^{\alpha_1}$, $v=i^{\alpha_2}$ is $(u-1)(v-1)=2$, solved only by $\{u,v\}=\{i,-i\}$. So $\sigma_0=\frac{14}{16}=\frac78$, and $\frac14(1+1+1+\frac12)=\frac78$ from the coranks of $b+D_y$ (ranks $2,2,2,1$). Agrees. Both kills have $y=11$, as the proof predicts.
- Family $\{1,i^{|x|}\}$: $\lambda=\psi_0\otimes\psi_1=(i,-1,-i,1)$ on $(00,01,10,11)$; $i-1-i+1=0$ and $i-i+1-1=0$; $\langle\lambda,\tau_2\rangle=(1-\zeta)(i-\zeta)$ of modulus $4\sin^2\frac\pi8=0.586$; bound $0.146$. Confirmed. Here $\sigma_0(1)+\sigma_0(i^{|x|})=\frac98>1$, so the union bound is sufficient but not necessary, as expected.
- A single constant function, $s=1$ on $\mathbb F_2^2$: the true distance is the Chebyshev radius of $\{1,\zeta,\zeta,i\}$, which is $\frac1{\sqrt2}=0.707\ge0.146$. Consistent.

*Three qubits, complete graph* ($b=J-I$, $\mathrm{rk}_\Delta=1$): ranks of $b+D_y$ are $2$ ($y=0$), $3$ ($|y|=1$), $2$ ($|y|=2$), $1$ ($y=111$), so the first bound is $\frac18(\frac12+3+\frac32+\frac14)=0.656$, below the second bound $2(\frac34)^3=0.844$. For $y=111$ I checked the kernel condition directly: survival iff $a'_1=a'_2=a'_3$, probability $\frac14=2^{-2}$, and for $a'=(1,1,1)$ the sum is $4+4i\ne0$. Consistent.

### A1.5 Notes

- *Convention for $B$.* The theorem is a sup-norm bound for unnormalised functions: relative pointwise error at least $2^{-1.39m}$. In the normalised $\ell_2$ convention of `00-brief.md` this is $\|g-\tau_m\|_2/2^{m/2}\ge2^{-1.89m}$, so "$B=1.39$" there reads $B=1.89$. No consequence.
- *The classes are closed under complex conjugation*, so it does not matter that `03` writes $\tau$ for $\overline T$ in Section 1 and $\tau_m=\zeta^{|x|}$ in Section 4.
- *Examples after the theorem.* I checked: the graph-state generators $X_v\prod_{u\sim v}Z_u$ fix $(-1)^{\sum_Ex_jx_k}$ under the stated action; the greedy count $m/(1+\Delta^2)$; the light-cone count $m/4^D$; $\mathrm{rank}(J-I)\ge m-1$ and $\mathrm{rk}_\Delta=1$ for the complete graph. All correct.
- The union bound proves existence of the killing functional only; nothing is claimed about finding it.

## A2. Propositions 4.2 and 4.3 of line 10

**Verdict: Correct** (both, with Lemma 4.1).

**Lemma 4.1.** The count of $k$-dimensional affine subspaces is $2^{m-k}\binom mk_2$, and each carries $4^k2^{k(k-1)/2}=2^{k(k+3)/2}$ full-support stabilizer functions up to scalar. So $|\mathcal S_m|=2^m\sum_k\binom mk_22^{k(k+1)/2}$, and the $q$-binomial theorem at $q=t=2$ gives $\prod_{k=0}^{m-1}(1+2^{k+1})=\prod_{k=1}^m(1+2^k)$. Confirmed, and it is the standard count of stabilizer states. Full support: $2^{m(m+3)/2}$, and $2^m\prod_{k\le m}(2^k+1)=2^{m(m+3)/2}\prod_{k\le m}(1+2^{-k})$, so the fraction is $\nu_m$. $\prod_k(1+2^{-k})\le e$. Confirmed (the true limit is $2.384$, so $\nu_m\ge0.419$).

For the last sentence: $\langle\lambda,s\rangle=\langle\bar\lambda|s\rangle$, $\bar\lambda$ is a stabilizer function, the Clifford group is transitive on stabilizer states (standard), and it permutes $\mathcal S_m$. So the number of $s$ with $\langle\lambda,s\rangle\ne0$ equals the number of $s'$ with $s'(0)\ne0$, which is at least the number of full-support ones. Confirmed. $m=1$: $6$ functions, $4$ of full support, and $5$ of $6$ are non-orthogonal to a given one. Confirmed.

**Proposition 4.2.** Exchange of expectations: $\mathbb E_s\Pr_\lambda=\mathbb E_\lambda\Pr_s\ge\nu_m$, so some $s$ has survival number at least $\nu_m$. The three largest survival numbers average at least the mean, so they add up to at least $3\nu_m\ge3/e=1.10>1$. Confirmed. The statement is about distributions on single stabilizer functionals; the product functionals of Section 3 are such, so the barrier applies to every refinement of Theorem 3.1 that keeps one stabilizer functional and a union bound over all of $\mathcal S_m$. It does not apply to restricted classes, as the file says.

**Proposition 4.3.** For a fixed $\lambda$ and uniform $s$, $\Pr[\langle\lambda,s\rangle=0]\le1-\nu_m\le1-e^{-1}$. Union over $|\mathcal S_m|\le e\,2^{m(m+3)/2}$ functionals: failure probability at most $2^{\log_2e+m(m+3)/2-0.6617R}$. With $R\ge m^2+3m+4=2(\frac{m(m+3)}2+2)$: $0.6617R\ge1.32(\frac{m(m+3)}2+2)>\frac{m(m+3)}2+1.443$. So the probability is below $1$ and a family exists. Confirmed.

**Notes.**
- The "Consequence" paragraph after Proposition 4.3 uses $c_T>0$ (so that $\tau_m\notin W$ for $R\approx m^2$). That is a hypothesis of the round, not a theorem; the proposition itself does not use it.
- Proposition 4.3 is an existence statement by the probabilistic method; no explicit family is given.

## A3. Proposition 5.1 and Corollary 5.2 of line 10

**Verdict: Correct.** The literature input is quoted correctly to the best of my memory (no web access, so this part is from memory). The qualitative content does not depend on it: see A3.3.

### A3.1 The Bombieri–Vaaler statement

What I remember (Bombieri and Vaaler, *On Siegel's lemma*, Invent. Math. 1983, Theorem 1): for an $M\times N$ integer matrix $A$ of rank $M<N$ there are $N-M$ linearly independent integer solutions $x_1,\dots,x_{N-M}$ of $Ax=0$ with
$$\prod_{l\le N-M}\|x_l\|_\infty\ \le\ D^{-1}\sqrt{\det(AA^T)},$$
$D$ the greatest common divisor of the $M\times M$ minors of $A$. The form used in line 10 is this with $D^{-1}\le1$ dropped. So the quotation is right: product over a full set of linearly independent solutions (not a basis, and none is needed), sup norms, and no factor depending on $N$.

I can also reconstruct it from two results I am sure of. The lattice $\ker A\cap\mathbb Z^N$ has covolume $D^{-1}\sqrt{\det AA^T}$. Vaaler's cube-slicing theorem says every central section of $[-1,1]^N$ by a $k$-dimensional subspace has $k$-volume at least $2^k$. Minkowski's second theorem for that section and that lattice gives $\lambda_1\cdots\lambda_k\cdot2^k\le2^k\cdot\mathrm{covol}$, and successive minima are attained on linearly independent lattice vectors.

*Do the constants matter?* The factor $D^{-1}$ does not. What matters is that the bound has **no factor growing with the number of unknowns** $2N=2^{m+1}$: the proof counts the long vectors as at most $\log(N^R)/\log K$, and any extra factor $c^{2N}$ (as one gets from Minkowski's second theorem with a cruder volume bound) would destroy the count, since $2N\gg R\log N$. So the dimension-free form is essential to the proof as written. The value of the constant in the conclusion ($\frac1{2\beta}$) is not essential to anything later.

### A3.2 The proof of Proposition 5.1

- Real form: for $\lambda_x=p_x+iq_x$ and $s_i(x)\in\{\pm1\}$ the real part of the equation picks $\pm p_x$, for $s_i(x)\in\{\pm i\}$ it picks $\mp q_x$. So each of the $2R$ real equations has at most $N$ nonzero coefficients, all $\pm1$. Confirmed.
- The real rank is $\rho=2\dim_{\mathbb C}W|_X\le2R$, Hadamard gives $\sqrt{\det AA^T}\le N^{\rho/2}\le N^R$. Confirmed.
- If $j$ of the vectors have sup norm above $K$ then $K^j<N^R$, so $j<R\log_2N/\log_2K$. The remaining ones span a real subspace of real codimension at most $j$ in $W^\perp$. $S_K$ is a complex subspace containing it (the norm $\max(|\mathrm{Re}|,|\mathrm{Im}|)$ is invariant under multiplication by $i$), and complex codimension is half the real one. Confirmed.
- $N=2^m$, $K=2^{\beta m}$: codimension at most $R/(2\beta)$; $|\lambda_x|\le\sqrt2K$ gives $\|\lambda\|_1\le\sqrt2\,2^{(1+\beta)m}$. Confirmed.

### A3.3 An elementary proof of a slightly weaker form (referee's addition, PROVED here)

*Claim.* With the notation of Proposition 5.1, $\dim S_K^\perp\le n-1$ for the least integer $n$ with $n\log_2(K+1)>R\log_2(2nK+1)$. For $N=2^m$, $K=2^{\beta m}$ this gives $\dim\widetilde W_\beta\le(1+\frac1\beta+\frac2{\beta m})R$.

*Proof.* Let $Y$ be any set of $n$ points. The $(K+1)^{2n}$ vectors $c\in\{a+bi:0\le a,b\le K\}^Y$ are sent by $c\mapsto\sum_{x\in Y}c_xv_x$ into $\mathbb Z[i]^R$ with all real and imaginary parts in $[-nK,nK]$, a set of $(2nK+1)^{2R}$ points. By the choice of $n$ two of them collide, and the difference is a nonzero relation supported in $Y$ with $\|\lambda\|_\infty\le K$. Now peel: start with $X_0=X$; while $|X_j|\ge n$ take such a relation $\lambda^j$ supported in $X_j$, pick $x_j$ in its support, and put $X_{j+1}=X_j\setminus\{x_j\}$. The relations $\lambda^0,\dots,\lambda^{N-n}$ are triangular ($\lambda^{j'}(x_j)=0$ for $j'>j$, $\lambda^j(x_j)\ne0$), hence independent, so $\dim S_K\ge N-n+1$. For the cube, $n>R\frac{(1+\beta)m+2}{\beta m}$ suffices. $\square$

So Corollary 5.2 holds unconditionally with $(1+\frac1\beta+o(1))R$ in place of $(1+\frac1{2\beta})R$. Bombieri–Vaaler buys the factor $2$ only.

### A3.4 Corollary 5.2

- $\dim\widetilde W_\beta=N-\dim S_K=\dim W+\dim(W^\perp/S_K)\le(1+\frac1{2\beta})R$. Confirmed.
- Monomial symmetries with unit entries preserve Gaussian integrality and the norm $\max(|\mathrm{Re}|,|\mathrm{Im}|)$, so $S_K$ and $\widetilde W_\beta$ are invariant. $V_b$ is such a map. Confirmed.
- Exactness: I rechecked Proposition 4.1 of `03` ($p^2-iq^2$ is a nonzero Gaussian integer, so $|p+\zeta q|\ge1/(|p|+|q|)$). A relation with $\|\lambda\|_1\le\sqrt2\,2^{(1+\beta)m}$ and nonzero pairing forces error at least $\|\lambda\|_1^{-2}\ge2^{-2(1+\beta)m-1}$. So a strictly smaller error makes every generator of $S_K$ balanced. Confirmed.

### A3.5 Note on wording (outside the refereed statements)

Section 0 and the paragraph after Corollary 5.2 say "TE is the statement $\tau_m\notin\widetilde W_\beta$", and card S41607 says "equivalent to S41583 up to constants". What is proved is one implication: if $\tau_m\notin\widetilde W_\beta$ for every span of $R<2^{c'm}$ stabilizer functions, then TE holds with sup-norm error $2^{-2(1+\beta)m-1}$. The converse is not proved, and without the size hypothesis it is false: for the family of Proposition 6.1, $S_K=0$ for $K<3^{n}$, so $\widetilde W_\beta$ is everything, while $\mathrm{dist}_\infty(\tau_d,W)=|\langle\lambda^0,\tau_d\rangle|/\|\lambda^0\|_1$ is of order $1$ for a positive $\lambda^0$ dominated by its top flat. The card should read "implies S41583".

## A4. Proposition 6.1 and Corollary 6.2 of line 10

**Verdict: Correct.**

### A4.1 The gadget

- Fact (i): a two-point function $\epsilon\delta_u+\epsilon'\delta_v$ with unit values is a stabilizer function (support an affine line, phase $i^{c+\alpha t}$). Fact (ii): on a 2-flat the unit-valued stabilizer functions are those with $v_av_d=\pm v_bv_c$. Both confirmed.
- $f$ has $v_av_d=\eta/(u_bu_c)$ and $v_bv_c=1/(u_bu_c)$, so it is a stabilizer function for both signs $\eta$. $p,p'$ are two-point functions.
- $\langle\lambda,p\rangle=0$ iff $u_b\lambda_a=u_a\lambda_b$, $\langle\lambda,p'\rangle=0$ iff $u_c\lambda_a=u_a\lambda_c$: so $(\lambda_a,\lambda_b,\lambda_c)=\Lambda(u_a,u_b,u_c)$, $\Lambda=\lambda_a/u_a$. Then $\langle\lambda,f\rangle=3\Lambda+\eta\frac{u_a}{u_bu_c}\lambda_d$, zero iff $\lambda_d=-3\Lambda\eta\,u_bu_c/u_a=3\Lambda u_d$. Confirmed.

### A4.2 Smallest instance, written out ($d=2$, $n=1$, points in the order $00,10,01,11$)

$$f=(1,1,1,-1)=(-1)^{x_1x_2},\qquad p=(1,-1,0,0),\qquad p'=(1,0,-1,0),\qquad\lambda^0=(1,1,1,3).$$
$\langle\lambda^0,f\rangle=1+1+1-3=0$, $\langle\lambda^0,p\rangle=1-1=0$, $\langle\lambda^0,p'\rangle=1-1=0$. The three functions are independent, so $W=(\lambda^0)^\perp$ and the relation lattice is $\mathbb Z[i]\lambda^0$, $\|\lambda^0\|_1=6$.

Nearest point to $\delta_{00}$ in sup norm: $g=\delta_{00}-\frac16(1,1,1,1)=(\frac56,-\frac16,-\frac16,-\frac16)$, and explicitly
$$g=\tfrac16f+\tfrac13p+\tfrac13p'$$
(component $11$: $-\frac16$; $10$: $\frac16-\frac13$; $01$: $\frac16-\frac13$; $00$: $\frac16+\frac13+\frac13=\frac56$). So $\mathrm{dist}_\infty(\delta_{00},W)=\frac16=(3^2-3)^{-1}$, and no point of $W$ is closer because $1=\langle\lambda^0,\delta_{00}-w\rangle\le6\|\delta_{00}-w\|_\infty$. Confirmed.

### A4.3 General $d$

With all units $1$ and $\eta=-1$: $u_d=1$, and the links force $\lambda_{a_{t+1}}=\lambda_{d_t}$. So $\lambda_{a_t}=\lambda_{b_t}=\lambda_{c_t}=3^{t-1}\lambda_{a_1}$, $\lambda_{d_t}=3^t\lambda_{a_1}$; count $3n+(n-1)=2^d-1$; $\|\lambda^0\|_1=2\sum_{t\le n}3^t=3^{n+1}-3$. Since $\lambda^0_{a_1}=1$ the relation lattice is $\mathbb Z[i]\lambda^0$. Confirmed.

I also solved for the nearest point $g=\delta_{a_1}-\theta\mathbf 1$, $\theta=(3^{n+1}-3)^{-1}$, in the basis. With $\alpha_t,\beta_t,\gamma_t,\mu_t$ the coefficients of $f_t,p_t,p'_t$ and the link $\delta_{d_t}-\delta_{a_{t+1}}$:
$$\alpha_t=(3^{n-t+1}-2)\theta,\qquad\beta_t=\gamma_t=(3^{n-t+1}-1)\theta,\qquad\mu_t=(3^{n-t+1}-3)\theta .$$
(Check: $b_t$: $\alpha_t-\beta_t=-\theta$. $d_t$: $\mu_t-\alpha_t=-\theta$, with $\mu_n=0$. $a_t$, $t\ge2$: $\alpha_t+\beta_t+\gamma_t-\mu_{t-1}=-\theta$. $a_1$: $(3^{n+1}-4)\theta=1-\theta$.) All coefficients are positive, at most $\frac13$, and $\|c\|_1=2-7n\theta<2$.

### A4.4 In which norm, and what it says about the Gram matrix

- **Norm.** The statement is $\mathrm{dist}_\infty(\delta_{a_1},W)=(3^{n+1}-3)^{-1}$ exactly, in the sup norm on $\mathbb F_2^d$; $W$ is a subspace, so the normalisation of the spanning functions is irrelevant, and the target $\delta_{a_1}$ has sup norm and $\ell_2$ norm $1$ (it is a normalised stabilizer state). In $\ell_2$: $\mathrm{dist}_2(\delta_{a_1},W)=1/\|\lambda^0\|_2$ with $\|\lambda^0\|_2^2=\sum_{t\le n}(3\cdot9^{t-1}+9^t)=\frac32(9^n-1)$, so
$$\mathrm{dist}_2(\delta_{a_1},W)=\Big(\tfrac32(9^n-1)\Big)^{-1/2}\approx0.82\cdot3^{-n},\qquad n=2^{d-2}=\tfrac{R+1}4 .$$
Both distances are $3^{-(R+1)/4}$ up to constants. Padding by $\delta_0$ (Corollary 6.2) changes neither.
- **Gram matrix.** Let $G$ be the Gram matrix of the $R+1=2^d$ unit vectors $\delta_{a_1},\hat s_1,\dots,\hat s_R$ (the family together with the point mass). Taking the coefficient vector $(1,-\hat c)$ of $\delta_{a_1}$ minus its projection, $\lambda_{\min}(G)\le\mathrm{dist}_2(\delta_{a_1},W)^2$, hence
$$\lambda_{\min}(G)\ \le\ \frac2{3(9^n-1)}\ \le\ 9^{-n}=3^{-(R+1)/2}.$$
At $d=2$: $\lambda_{\min}\le\frac1{12}$. So $R+1$ normalised stabilizer states, linearly independent, with Gram entries in $\{0,\pm\frac12,\pm\frac1{\sqrt2},\pm\frac1{2\sqrt2},1\}$, can have smallest Gram eigenvalue exponentially small in the number of states; on $m\ge d$ qubits with $R+1=O(m)$ states this is $2^{-\Theta(m)}$ with any prescribed constant.
- **What it does not say.** Nothing follows for the Gram matrix of the $R$ functions without the point mass, and the near miss is not produced by large coefficients: by A4.3 the approximant has $\|c\|_1<2$ in the unnormalised functions (below $4$ after normalisation). So this is ill-conditioning of an $(R+1)$-family at bounded extent. A rank–extent or stabilizer-fidelity argument does not see it.

### A4.5 Corollary 6.2

The functions $s\otimes\delta_0$ are stabilizer functions supported on $\mathbb F_2^d\times\{0\}$, so the restriction of a relation to that subcube is a relation of the family of Proposition 6.1, equal to $\lambda_{(a_1,0)}\lambda^0$ with $\lambda_{(a_1,0)}\in\mathbb Z[i]$. If that entry is nonzero the norm is at least $\|\lambda^0\|_1$; if it is zero the restriction vanishes. $\lambda^0\otimes\delta_0\in W^\perp$ is not in the span of relations vanishing on the subcube. Confirmed. Constants: the least $d$ with $2^{d-2}\ge Cm$ has $2^{d-2}<2Cm$, so $R<8Cm$ and the norm is at least $3^{Cm+1}-3\ge3^{Cm}$; $R\approx m^2$ gives $2^{d-2}\approx m^2/4$. Confirmed. The file is right that this does not refute TE: the padded family has the short unbalanced relations $\delta_x$ off the subcube.

## A5. Proposition 6.3 of line 10

**Verdict: Correct.** Verified in general and by an explicit computation at $d=3$, where the bound is attained with equality.

### A5.1 The general argument

- *Labelling.* Each coset of $\langle e_1,e_2\rangle$ has two points of even weight, differing by $e_1+e_2$; call them $a,d$ and the odd ones $b=a+e_1$, $c=a+e_2$. $|b|-|c|\in\{-2,0,2\}$, so $u_c=-\zeta^{|b|-|c|}$ is a unit of $\mathbb Z[i]$. $|d_t|-|a_{t+1}|$ and $|d_{n/2}|-|d'_{n/2}|$ are even, so $\epsilon_t$ and $\epsilon$ are units. All functions listed are stabilizer functions by facts (i), (ii). $n=2^{d-2}$ is even for $d\ge3$.
- *Count.* $3n+2(\frac n2-1)+1=4n-1=2^d-1$. Confirmed.
- *One-dimensional annihilator.* From $\lambda_{a_1}$: gadget ($\lambda_b=\Lambda$, $\lambda_c=\Lambda u_c$, $\lambda_d=3\Lambda u_d$), link ($\lambda_{a_{t+1}}=\epsilon_t\lambda_{d_t}$), up to $d_{n/2}$; top link ($\lambda_{d'_{n/2}}=\epsilon\lambda_{d_{n/2}}$); then down the second chain with $\Lambda'=\lambda_{d'}/(3u_{d'})$ and $\lambda_{d'_{t-1}}=\lambda_{a'_t}/\epsilon'_{t-1}$. Every value is determined, with moduli $3^{t-1}$ on $a_t,b_t,c_t,a'_t,b'_t,c'_t$ and $3^t$ on $d_t,d'_t$, and all entries are units times powers of $3$, hence Gaussian integers. $\|\lambda^0\|_1=2\sum_{t\le n/2}(3\cdot3^{t-1}+3^t)=2(3^{n/2+1}-3)$. Since $\lambda^0_{a_1}=1$, every relation is a Gaussian integer multiple of $\lambda^0$. Confirmed.
- *Telescoping.* In a flat, $\lambda_b\zeta^{|b|}+\lambda_c\zeta^{|c|}=\Lambda(\zeta^{|b|}-\zeta^{|b|-|c|}\zeta^{|c|})=0$. On a link, $\lambda_{d_t}\zeta^{|d_t|}+\lambda_{a_{t+1}}\zeta^{|a_{t+1}|}=\lambda_{d_t}(\zeta^{|d_t|}-\zeta^{|d_t|})=0$; the same at the top link and on the second chain. Every point other than $a_1,a'_1$ occurs in exactly one cancelling pair ($b$ with $c$; $d_t$ with $a_{t+1}$; $d_{n/2}$ with $d'_{n/2}$; $d'_t$ with $a'_{t+1}$). So $\langle\lambda^0,\tau_d\rangle=\lambda^0_{a_1}\zeta^{|a_1|}+\lambda^0_{a'_1}\zeta^{|a'_1|}$, a sum of two units of $\mathbb Z[i]$. Confirmed.
- *Choice of sign.* Flipping $\eta$ in the top gadget of the second chain flips $u_{d'_{n/2}}$, hence $\Lambda'_{n/2}$ and every value determined from it (all of the second chain except $d'_{n/2}$), and nothing on the first chain. The cancelling pairs are homogeneous, so they still cancel, and $\lambda^0_{a'_1}$ changes sign. $u+v$ and $u-v$ are not both zero for units. Confirmed. Then Lemma 1.1 (equality case; all entries nonzero) gives $\mathrm{dist}_\infty(\tau_d,W)=|\langle\lambda^0,\tau_d\rangle|/\|\lambda^0\|_1\in\{\sqrt2,2\}/\|\lambda^0\|_1$, at most $(3^{n/2+1}-3)^{-1}$ and positive.

### A5.2 Explicit instance $d=3$

Flat 1: $a=000$, $b=100$, $c=010$, $d=110$; $u_c=-\zeta^{1-1}=-1$. Flat 2: $a'=011$, $b'=111$, $c'=001$, $d'=101$; $u_{c'}=-\zeta^{3-1}=-i$. Top link: $\epsilon=-\zeta^{2-2}=-1$. With $\eta_1=+1$ and $\eta_2$ free, the seven functions are
$$f_1=\delta_{000}+\delta_{100}-\delta_{010}-\delta_{110},\quad p_1=\delta_{000}-\delta_{100},\quad p'_1=-\delta_{000}-\delta_{010},$$
$$f_2=\delta_{011}+\delta_{111}+i\,\delta_{001}+i\eta_2\,\delta_{101},\quad p_2=\delta_{011}-\delta_{111},\quad p'_2=-i\,\delta_{011}-\delta_{001},\quad\text{link}=-\delta_{110}-\delta_{101}.$$
($f_1=(-1)^{x_2}$ on $\{x_3=0\}$; $f_2$ has $v_av_d=i\eta_2=\eta_2v_bv_c$.) Solving from $\lambda_{000}=1$: $u_d=\eta_1=1$, $u_{d'}=-\eta_2u_{c'}=i\eta_2$, and

| $x$ | 000 | 100 | 010 | 110 | 101 | 011 | 111 | 001 |
|---|---|---|---|---|---|---|---|---|
| $\lambda^0_x$ | $1$ | $1$ | $-1$ | $3$ | $-3$ | $i\eta_2$ | $i\eta_2$ | $\eta_2$ |
| $\zeta^{|x|}$ | $1$ | $\zeta$ | $\zeta$ | $i$ | $i$ | $i$ | $\zeta^3$ | $\zeta$ |

Checks: $\langle\lambda^0,f_1\rangle=1+1+1-3=0$; $\langle\lambda^0,f_2\rangle=i\eta_2+i\eta_2+i\eta_2+i\eta_2\cdot(-3)=0$; $\langle\lambda^0,p'_2\rangle=-i\cdot i\eta_2-\eta_2=0$; link: $-3+3=0$; the others are immediate. $\|\lambda^0\|_1=12=2(3^2-3)$.

Pairing: $1+(\zeta-\zeta)+(3i-3i)+i\eta_2\cdot i+\eta_2(i\zeta^3+\zeta)=1-\eta_2$, because $i\zeta^3=\zeta^5=-\zeta$. So:
- $\eta_2=+1$: the pairing is $0$ and $\tau_3\in W$ (seven stabilizer functions spanning a hyperplane that contains $\tau_3$);
- $\eta_2=-1$: the pairing is $2$, $\tau_3\notin W$, and $\mathrm{dist}_\infty(\tau_3,W)=\frac2{12}=\frac16$, equal to the stated bound $(3^{2}-3)^{-1}$.

This is exactly the dichotomy in the proof. (With $\eta_1=-1$ the pairing is $1+\eta_2$; at $d=3$ with this labelling the value $1\pm i$ does not occur.)

### A5.3 Notes

- The three consequences listed after the proposition were rechecked: $2^{d-3}=(R+1)/8$ and $\frac18\log_23=0.198$ ("$0.19R$ bits"); the tensored family has $R=2^m-2^{m-d}$, $W^\perp=\lambda^0\otimes\mathbb C^{\mathbb F_2^{m-d}}$, pairing $\zeta^{|z|}\langle\lambda^0,\tau_d\rangle\ne0$ on each slice, and $2^{d-3}=2Bm$ for $d=\log_2(Bm)+4$. Correct.
- Norm: sup norm against the unimodular $\tau_d$, that is, relative pointwise error; the normalised $\ell_2$ distance is not larger.
- Scope, as the file says: $R=2^d-1$ is one less than the dimension. The proposition says nothing in the regime $R<2^{c'd}$.

## B1. Lemma 1.1 of line 11

**Verdict: Correct.**

- $C=(X+Y)/\sqrt2$: $C|0\rangle=\frac{1+i}{\sqrt2}|1\rangle=\zeta|1\rangle$, $C|1\rangle=\frac{1-i}{\sqrt2}|0\rangle=\zeta^{-1}|0\rangle$. $\zeta XS^\dagger|0\rangle=\zeta|1\rangle$, $\zeta XS^\dagger|1\rangle=-i\zeta|0\rangle=\zeta^{-1}|0\rangle$. So $C=\zeta XS^\dagger$, and $\mathrm{Cl}_c=\prod_{j\in x_0}X_jS_j^\dagger=\zeta^{-|x_0|}C^{x_0}$. Confirmed.
- $\mathrm{Cl}_c$ is monomial with $|y\rangle\mapsto\mathrm{phase}\cdot|y+x_0\rangle$, so $\mathrm{Cl}_c\Pi_Z^{(W)}\mathrm{Cl}_c^{-1}=\Pi_Z^{(x_0+W)}$. With the definition of `03`, $K_c=\mathrm{Enc}^\dagger\Pi_X\mathrm{Cl}_c^{-1}\Pi_Z^{(c)}=\mathrm{Enc}^\dagger\Pi_X\Pi_Z^{(W)}\mathrm{Cl}_c^{-1}=K_W\mathrm{Cl}_c^{-1}$, and $\mathrm{Cl}_c^{-1}=\zeta^{|x_0|}C^{x_0}$ because $C^2=\frac12(2+XY+YX)=1$. So $K_c=\zeta^{|x_0|}K_WC^{x_0}$. Confirmed, including the phase.
- Blocks and permutations: $K_{\vec c}\,\pi=\zeta^{|x_0|}K_W^{\otimes k}C^{x_0}\pi$, and $\{C^{x_0}\pi\}$ is the group generated by the $C_j$ and the permutations ($\pi C_j\pi^{-1}=C_{\pi(j)}$), which fixes $T^{\otimes n}$ since $CT=T$. Confirmed.
- Consequence (iii): $C^{x_0}T_S=(-1)^{\langle x_0,S\rangle}T_S$ reproduces the sign of Lemma 1.1 of `03`. Confirmed. Consequence (ii): $\Pi_X$ and $\Pi_Z^{(W)}$ commute and their product is the rank-2 code projector. Confirmed.
- Lemma 1.2 (used later): $(C^av)(y)=\zeta^{-|a|}i^{|a\wedge y|}v(y+a)$ from $C^a|x\rangle=\zeta^{|a|-2|a\wedge x|}|x+a\rangle$ and $|a\wedge(y+a)|=|a|-|a\wedge y|$. Confirmed. The polar-form rule $\beta'=\beta+\mathrm{diag}(a)$ follows from $|a\wedge(y+h)|=|a\wedge y|+|a\wedge h|-2|a\wedge y\wedge h|$. Confirmed.

**Note (representatives).** $K_c$ as defined in `03` depends on the representative $x_0$ of the coset $c$, through $\mathrm{Cl}_c$. I checked what changes: for $w\in G_0$, $K_WC^w=K_W$ (all overlaps $|w\wedge h|$, $|w\wedge(h+\mathbf 1)|$ are multiples of $4$ and $\zeta^{-8}=1$); for $w=\mathbf 1$, $K_WC^{\mathbf 1}=\zeta\,\mathrm{diag}(1,-i)X\,K_W$, a single-qubit Clifford on the output, which sends $\tau$ to $\zeta^{-1}\tau$. So the branch is well defined up to an output Clifford that fixes the target ray. Kill, merge and rank statements do not depend on the representative. No change needed.

## B2. Proposition 2.2, Corollary 2.3 and the examples of line 11

**Verdict: Correct.**

**Lemma 2.1 (Gauss sum).** $Q(f+f)=0$ gives $2Q(f)+2\beta(f,f)=0$, so on the radical $Q$ takes values in $\{0,2\}$ and is additive. $|\sum_fi^{Q(f)}|^2=\sum_ui^{Q(u)}\sum_g(-1)^{\beta(u,g)}=|F|\sum_{u\in R}i^{Q(u)}=|F||R|[Q|_R\equiv0]$. Confirmed.

**Proposition 2.2.** By Lemma 1.2, $(K_W^{\otimes k}s')(b)=4^{-k}\sum_{h\in G_0^k}s'(h+\iota b)$; the terms with $h+\iota b\in A'$ form the fibre, a coset of $F=V'\cap G_0^k$ or empty. With $Q_b(f)=q'(y_b+f)-q'(y_b)=q'(f)-c'+2\beta'(y_b,f)$ I checked $Q_b(f+f')=Q_b(f)+Q_b(f')+2\beta'(f,f')$ from the polar identity $q'(y+h)=q'(y)+q'(h)-c'+2\beta'(y,h)$ (which I also rederived from $(y+h)_j=y_j+h_j-2y_jh_j$). Lemma 2.1 then gives the criterion and the modulus $4^{-k}(|F||R|)^{1/2}$. Confirmed. Only $\beta'|_{F\times F}$ enters, and it is determined by $s'$ although the ambient extension of $q'$ is not.

**Corollary 2.3.** For full support, $F=G_0^k$, $y_b=\iota b$, and survival at $b$ is the linear system $\beta'(f,\iota b)=\rho(f)$, $f\in R$. Its solvability: the functionals $\beta'(\cdot,\iota b)|_R$, $b\in\mathbb F_2^k$, are exactly the functionals on $R$ vanishing on $R_0=\{f\in R:\beta'(f,\iota b)=0\ \forall b\}$, so the system is inconsistent iff $\rho|_{R_0}\not\equiv0$. An $f\in R_0$ is $\beta'$-orthogonal to $G_0^k$ and to $\iota(\mathbb F_2^k)$, that is $\beta'f\in W_k^\perp=G_1^k$; conversely an $h\in G_0^k$ with $\beta'h\in G_1^k$ lies in $R_0$. Confirmed. The Pauli reading is right: $X^hs'=i^{q'(h)-q'(0)}Z^{\beta'h}s'$, so $q'(h)-q'(0)\equiv2$ puts $-X^hZ^{\beta'h}$ in $\mathcal S'$ while $X^hZ^{\beta'h}\in\mathcal G$ (Hermitian because $\langle\beta'h,h\rangle=0$ for $\beta'h\in G_1^k$, $h\in G_0^k$).

**The three examples.**
1. $|x\rangle$: $C^{x_0}|x\rangle\propto|x+x_0\rangle$, $F=0$, survival iff $x+x_0\in W$: one coset of $2^{10}$. By Lemma 1.3, $\mathcal G_c\cap\mathcal S=\{(-1)^{\langle g,x\rangle}Z^g:g\in G_1\}$ exactly when $x+x_0\in G_1^\perp=W$, order $2^{10}$, norm$^2$ $=2^{10}/2^{14}=\frac1{16}=|\langle\bar b|h+b\mathbf 1\rangle|^2$. Confirmed.
2. $|+\rangle^{\otimes15}$: $q'(y)=|x_0\wedge y|$, $\beta'=\mathrm{diag}(x_0)$; a kill needs $h\in G_0\setminus0$, $u=x_0\wedge h\in G_1$, $|u|\equiv2\pmod4$. The support $D$ of $h$ is $\{p\ne0:\langle a,p\rangle=1\}$, an affine hyperplane of $\mathbb F_2^4$; $W$ restricted to $D$ is the affine functions on $D$, the $[8,4,4]$ code $\mathrm{RM}(1,3)$, self-dual with weights $0,4,8$. So $|u|\in\{0,4,8\}$ and there is no kill. Confirmed. Independent check through the stabilizer groups: $CXC=Y$, $CZC=-Z$, so $C^{x_0}X^hZ^uC^{x_0}=(-i)^{|u|}X^h$ for $u=x_0\wedge h$, which is $+X^h\in\mathcal S$ for $|u|\in\{0,4,8\}$ and would be $-X^h$ for $|u|\equiv2$. Same criterion. Second check: the average of $|\mathcal G_c\cap\mathcal S|=\#\{h\in G_0:x_0\wedge h\in G_1\}$ over $x_0$ is $1+15\cdot\frac{16}{256}=\frac{31}{16}$, the value $16\,m$ of Example 3.2 at $e=0$. Consistent with survival in every coset and Proposition 3.1(b).
3. $Z_j|+\rangle^{\otimes15}$ at $c=W$: $q=2y_j$, $\beta=0$, any $h\in G_0$ with $h_j=1$ has $\beta'h=0\in G_1$ and $q'(h)=2$; directly $X^hs=-s$ with $X^h\in\mathcal G$. Confirmed.

**Two further tests (mine).**
- $Z_j|+\rangle^{\otimes15}$ in the coset $e_j+W$: $C_jZ_j|+\rangle\propto|0\rangle-i|1\rangle$, so $q'=3y_j$, $\beta'=\mathrm{diag}(e_j)$. A kill needs $h_je_j\in G_1$, so $h_j=0$ (as $e_j\not\perp\mathbf 1$), and then $q'(h)=0\ne2$: no kill. Directly, $(K_Ws')(0)=\frac14\sum_{h\in G_0}(-i)^{h_j}=\frac14(8-8i)\ne0$. Agrees, and agrees with Example 3.2 (the state dies in some cosets, not all: bound $\frac{15}{16}$).
- $CZ_{12}|+\rangle^{\otimes15}$ at $c=W$: $q=2y_1y_2$, $\beta h=h_2e_1+h_1e_2$. A kill needs $h_1=h_2=1$ and $e_1+e_2\in G_1$, which fails because the columns of the simplex code are distinct. No kill. Stabilizer side: the elements of $\mathcal S$ with $X$-part $h\ni1,2$ are $-X^hZ^{e_1+e_2}$ up to the other generators, and $Z^{e_1+e_2}\notin\langle Z^g:g\in G_1\rangle$. Agrees.

Hand check 4 (scale $2^{-14k}$ for $R=0$) is also right.

## B3. Theorem 4.4 and Corollaries 4.5 to 4.7 of line 11

**Verdict: Correct** (three cosmetic points and one supplement, listed under Notes).

### B3.1 Inputs: Lemma 1.3 and Proposition 3.3

- *Lemma 1.3.* $\langle s|\Pi_{\mathcal G}|s\rangle=|\mathcal G|^{-1}\sum_g\langle s|g|s\rangle$, a character sum over $\mathcal H=\{g:\pm g\in\mathcal S\}$. The rank count for $\mathcal M$ uses that the left kernel of the commutator pairing $\mathcal G\times\mathcal S\to\mathbb F_2$ is $\mathcal H$ (maximality of $\mathcal S$). Confirmed.
- *Proposition 3.3.* The Clifford group is transitive on the $2(4^n-1)$ Hermitian Paulis other than $\pm1$ and a stabilizer group contains $2^n-1$ of them, so a fixed one lies in a uniform $\mathcal S$ with probability $\frac{2^n-1}{2(4^n-1)}=\frac1{2(2^n+1)}$. Union over the $2^{n-k}-1$ elements $-g$: $\Pr[Ls=0]\le\frac{2^{n-k}-1}{2(2^n+1)}<2^{-k-1}$. Confirmed. Uniformity of the image ray: $\langle0^{n-k}|(U'\otimes1)=U'\langle0^{n-k}|$ and $(U'\otimes1)s$ is uniform, so the law of the image is invariant under the $k$-qubit Clifford group, which is transitive on stabilizer rays. Confirmed.

### B3.2 Theorem 4.4

- Kills: for a fixed $L$ and a fixed $t$-set the events are independent with probability below $2^{-(k+1)}$ each; union over $N$ maps and $\binom rt$ sets. Confirmed.
- Merges: for fixed $L$ and $i\ne j$, condition on $s_j$; $\Pr[Ls_i\propto\phi]=\Pr[Ls_i\ne0]/|\mathrm{Stab}_k|\le2^{-k(k+3)/2}$ for every fixed ray $\phi$. Union over $N\binom r2$. Confirmed.

### B3.3 Corollary 4.5 (arithmetic redone)

- $N\le n!\,2^n\le2^{n\log_2n+n}$. $t=\lceil(2n\log_2n+2n+4)/k\rceil=\lceil30\log_2n+30+4/k\rceil<30\log_2n+31+4/k$.
- $N\binom rt2^{-(k+1)t}\le2^{n\log_2n+n+kt/2-(k+1)t}=2^{n\log_2n+n-kt/2-t}\le2^{-2-t}$, because $kt/2\ge n\log_2n+n+2$. Below $\frac14$. Confirmed. The number of dead terms in any branch is then at most $t-1<30\log_2n+31$, inside the stated $30\log_2n+32$.
- Merges: $N\binom r22^{-k(k+3)/2}\le2^{n\log_2n+n+k-1-k(k+3)/2}\le\frac14$ iff $k(k+3)/2\ge n\log_2n+n+k+1$. At $k=420$: left side $210\cdot423=88830$; right side $6300\cdot12.6211+6300+421=86234$ (the file has $86233$; immaterial). Derivatives: $k+\frac32$ against $15\log_2(15k)+15/\ln2+16=15\log_2(15k)+37.6$; at $k=420$ these are $421.5$ and $227$, and the gap grows. Confirmed. (The inequality first holds near $k=407$.)

### B3.4 Corollary 4.6

The Choi vector of $\lambda U\langle0^{n-k}|V$ is a nonzero stabilizer vector on $n+k=16k$ qubits, and it determines the map up to a scalar. $|\mathrm{Stab}_{16k}|\le2.4\cdot2^{16k(16k+3)/2}=2.4\cdot2^{128k^2+24k}\le2^{128k^2+24k+2}$. With $t=256k+48$: $(\frac k2+1)t=128k^2+280k+48>128k^2+24k+3$, so the failure probability is below $\frac12$. Confirmed.

### B3.5 Corollary 4.7

$\|v-T^{\otimes n}\|\le\delta+\frac\eta{r_1}\sum_j\|u_j\|=\delta+\eta$. A family $u_1,\dots,u_{r_1}$ as in Corollary 4.5 exists (probability above $\frac12$), and $D_\sigma$ of the list of $r_0+r_1$ terms is at least the number of distinct nonzero rays among the $K_\sigma u_j$, at least $r_1-30\log_2n-32$. Confirmed. The parenthesis on generic vectors (finitely many proper subspaces do not cover $E$) is correct.

### B3.6 What exactly is claimed

- Theorem 4.4 and Corollaries 4.5, 4.6 are statements about **independent uniformly random families** of at most $2^{k/2}=2^{n/30}$ stabilizer states. Such a family is not a decomposition of anything near $T^{\otimes n}$: since $\mathbb E|s\rangle\langle s|=2^{-n}$, its span captures about $r2^{-n}$ of $T^{\otimes n}$. The file says this in "Scope of this barrier", and the summary is worded accordingly.
- Corollary 4.7 restores the relation to $T^{\otimes n}$ only through a **non-minimal** decomposition in which the generic terms carry total coefficient weight $\eta$. Those terms can be dropped at cost $\eta$. So the corollary refutes the literal counting target (number of surviving directions at most $r/g$ for every listed decomposition), and nothing more: it does not touch arguments that weigh terms by coefficients (Theorem 5.1 is one), nor minimal decompositions. The file's conclusion "a term-counting proof must use the relation" is the right reading.

### B3.7 Notes

1. *Corollary 4.6.* "$256k+48<18n$" needs $k\ge4$ ($18n=270k$). The statement is non-trivial only when $2^{k/2}>256k+48$, that is $k\ge26$, so nothing is lost.
2. *Corollary 4.5.* $86233$ should be $86234$.
3. *Supplement for the remark on minimality in Corollary 4.7.* The remark needs a random family that is linearly independent; this is not proved in the file. One line suffices: $\mathbb E\sum_{i\ne j}|\langle s_i|s_j\rangle|^2=r(r-1)2^{-n}\le2^{-14k}$, so with probability above $1-2^{-14k+2}$ the Gram matrix differs from the identity by less than $\frac12$ in Frobenius norm and is nonsingular. Then the family is the minimal decomposition of a generic vector of its span, and Corollary 4.5 applies to it.
4. *Scope paragraph.* "A decomposition on which every branch keeps a constant fraction of the terms would have rank $O(2^{n/15})$" is true if "keeps" means linearly independent images. For $D_\sigma$ (distinct rays) the only bound is $|\mathrm{Stab}_k|\approx2^{k^2/2}$, which is no constraint. The sentence is labelled PROVED; it should say which notion it uses. No later statement depends on it.

## B4. Theorem 5.1 and Proposition 5.2 of line 11

**Verdict: Correct.**

### B4.1 Theorem 5.1

- $\sum_{x_0}K_\sigma^\dagger K_\sigma=\pi^{-1}P_{U^k}\pi$ over $2^{10k}$ branches (Lemma 1.1 of `03`, blockwise), so $\mathbb E_{x_0}\|2^{5k}K_\sigma s_i\|^2=\langle s_i|\pi^{-1}P_{U^k}\pi|s_i\rangle=m(s_i,\pi)$. Confirmed. If $a_i=0$ then $c_i=0$ or $\phi_i=0$ in every branch.
- Thresholds $\eta_i=\delta_2a_i^{2/3}/\sum_ja_j^{2/3}$ sum to $\delta_2$. Markov per term: $\Pr[|c_i|\|\phi_i\|\ge\eta_i]\le a_i^2/\eta_i^2$, and $\sum_ia_i^2/\eta_i^2=\delta_2^{-2}(\sum_ja_j^{2/3})^2\sum_ia_i^{2/3}=E$. Confirmed.
- $\Pr[N_{x_0}\ge4E]\le\frac14$ and $\Pr[\|\rho_\sigma\|\ge2\delta]\le\frac14$ (from $\mathbb E\|\rho_\sigma\|^2=\|\mathrm{Rest}\|^2\le\delta^2$), so at least half of the branches are good for both. In such a branch $\|w_{\rm small}\|<\sum_i\eta_i=\delta_2$ and $w_{\rm large}=2^{5k}K_\sigma v-w_{\rm small}$ has rank below $4E$ and is within $2\delta+\delta_2$ of the plane vector $\theta(e_\emptyset\tau^{\otimes k}\pm e_{[n]}(Z\tau)^{\otimes k})$.
- Plane removal (Theorem 2.2 of `03`): with $a=\theta e_\emptyset$, $b=\pm\theta e_{[n]}$, $Q=Z^{\otimes k}$, $u=(a-bQ)w_{\rm large}/(a^2-b^2)$ has rank below $8E$ and $\|u-\tau^{\otimes k}\|\le(|a|+|b|)\|\rho'\|/(|a|^2-|b|^2)=\|\rho'\|/(|a|-|b|)$. From $|e_\emptyset-1|^2+|e_{[n]}|^2\le\delta^2$: $|a|-|b|\ge1-|e_\emptyset-1|-|e_{[n]}|\ge1-\sqrt2\delta>0$. And $\chi_\epsilon(\tau^{\otimes k})=\chi_\epsilon(T^{\otimes k})$ by complex conjugation. So $\chi_{\delta'}(T^{\otimes k})\le8E$ with $\delta'=(2\delta+\delta_2)/(1-\sqrt2\delta)$. Confirmed.
- The Lagrange remark ($\eta_i^3\propto a_i^2$) is right, so $\frac23$ is the exponent of this argument. The alignment remark follows from (1.1): $\|\phi_i\|^2=2^{-4k}|\mathcal G_\sigma\cap\mathcal S_i|$.

### B4.2 Proposition 5.2

- $P_{U^k}$ fixes $T^{\otimes n}=T_\emptyset$ and so does $\pi$. $\sum_ia_i=\sum_i\|c_iP_{U^k}\pi s_i\|\ge\|P_{U^k}\pi v\|\ge|\langle T^{\otimes n}|P_{U^k}\pi v\rangle|=|\langle T^{\otimes n}|v\rangle|\ge1-\delta$. Confirmed.
- $\|a\|_1\le\|a\|_{2/3}$ gives $A^2\le(\sum a_i^{2/3})^3$; the power-mean inequality gives $(\sum a_i^{2/3})^{3/2}\le r^{1/2}A$. Confirmed. Flat case: $(\sum a_i^{2/3})^3\ge r^3\alpha^2$ and $\alpha\ge A/(r\kappa)$. Confirmed.
- Gain condition: $8\delta_2^{-2}A^2r_{2/3}<2r$ iff $A^2r_{2/3}<\frac14\delta_2^2r$. Confirmed.

### B4.3 The two sanity checks and what they rest on

- I rechecked Proposition 3.1(c) and Example 3.2, which the checks use: $\langle s|C^h|s\rangle=2^{-n}\zeta^{-|h|}i^{q(h)-q(0)}\prod_{j\notin h}(1+(-1)^{(\beta h)_j})\prod_{j\in h}(1+i(-1)^{(\beta h)_j})$, which is $i^{q(h)-q(0)-|\beta h|}2^{-|h|/2}$ when $\beta h\subseteq h$; for products the sign is $(-1)^{\langle e,h\rangle}$ and the block factor is $1+\frac1{16}(16[e_b\in U]-1)=\frac{15}{16}+[e_b\in U]$. Correct.
- Basis decomposition: $m(|x\rangle)=|U^k|/2^n=2^{-4k}$, $a_x=2^{-7.5k-2k}$, $A=2^{5.5k}$, bound $8\delta_2^{-2}rA^2=8\delta_2^{-2}2^{26k}$. Correct (the file omits the factor $8$).
- Product decomposition: $T=\alpha|+\rangle+\beta|{+}i\rangle$ with $|\alpha|=|\beta|=\sqrt2\sin\frac\pi8=0.5412$, so $\|c\|_1=(1.0824)^n=\cos(\frac\pi8)^{-n}=2^{0.1142\cdot15k}=2^{1.713k}$; all sign patterns are $e=0$, so $2^{4k}m=(\frac{31}{16})^k$ and $\sqrt m=2^{-2k+0.477k}$; $A=2^{0.19k}$, flat, bound $2^{15k+0.38k}$. Correct.
- General-position floor: $a_i=2^{-2k}|c_i|$ and $A\ge1-\delta$ give $\|c\|_1\ge(1-\delta)2^{2k}$. Correct.

### B4.4 Notes

- Theorem 5.1 is a true inequality with no demonstrated gain; the file says so. The open statement S41629 is what would turn it into a gain.
- The theorem is not affected by the padding of Corollary 4.7: the padded terms have $\sum_ja_j\le\eta$, so they move $(\sum a_i^{2/3})^3$ by a controlled amount only if $r_1$ is not too large. For $r_1$ terms of equal weight $\eta/r_1$ and general-position code mass the contribution to $\sum_ia_i^{2/3}$ is $r_1^{1/3}(\eta2^{-2k})^{2/3}$, small for $r_1\le2^{k/2}$. So 5.1 and 4.7 are consistent.

## Summary table

| claim | verdict | one-line reason |
|---|---|---|
| A1. Line 10, Theorem 3.1 (five items; Lemmas 1.1, 1.2, 2.1–2.3, Theorem 1.3) | Correct | Product pairing is a nonzero product, ratio at least $\sin(\frac\pi8)^m=2^{-1.386m}$; survival bounds and thresholds rederived; one-, two- and three-qubit cases agree, several with equality. |
| A2. Line 10, Propositions 4.2, 4.3 (Lemma 4.1) | Correct | Stabilizer count and $\nu_m\ge e^{-1}$ confirmed; averaging and union bound ($0.6617R>\frac{m(m+3)}2+1.44$) check. |
| A3. Line 10, Proposition 5.1, Corollary 5.2 | Correct | Bombieri–Vaaler is quoted correctly (from my memory; reconstructible from Vaaler's cube slicing and Minkowski II); its dimension-free form is needed, its constant is not; an elementary pigeonhole proof gives the same with $\frac1\beta$ for $\frac1{2\beta}$. |
| A4. Line 10, Proposition 6.1, Corollary 6.2 | Correct | Gadget verified, $d=2$ written out ($\lambda^0=(1,1,1,3)$, nearest point $\frac16f+\frac13p+\frac13p'$); sup distance $(3^{n+1}-3)^{-1}$, $\ell_2$ distance $(\frac32(9^n-1))^{-1/2}$, so $\lambda_{\min}\le3^{-(R+1)/2}$ for the family with the point mass, at coefficient norm below $2$. |
| A5. Line 10, Proposition 6.3 | Correct | Telescoping and the sign choice verified; at $d=3$ the pairing is $1-\eta_2$, so one sign gives $\tau_3\in W$ and the other $\mathrm{dist}_\infty=\frac16$, the stated bound. |
| B1. Line 11, Lemma 1.1 | Correct | $C=\zeta XS^\dagger$, $\mathrm{Cl}_c=\zeta^{-|x_0|}C^{x_0}$, $K_c=K_W\mathrm{Cl}_c^{-1}$; phase included; representative of the coset changes the branch by an output Clifford only. |
| B2. Line 11, Proposition 2.2, Corollary 2.3, three examples | Correct | Gauss-sum reduction and the solvability argument rederived; examples confirmed two ways each; two extra tests agree. |
| B3. Line 11, Theorem 4.4, Corollaries 4.5–4.7 | Correct | Probability bounds and all arithmetic redone ($88830\ge86234$ at $k=420$); the claims concern random families and a non-minimal padded approximant, as the file states; three cosmetic notes and a one-line supplement on linear independence. |
| B4. Line 11, Theorem 5.1, Proposition 5.2 | Correct | Markov with thresholds $\eta_i\propto a_i^{2/3}$, plane removal and the floor $\sum a_i\ge1-\delta$ all check; both sanity checks recomputed. |

**Not verdicts, but to act on.**
- Card S41607 and the sentence "TE is the statement $\tau_m\notin\widetilde W_\beta$" claim an equivalence; only "$\tau_m\notin\widetilde W_\beta$ for all families implies TE" is proved (A3.5).
- Line 10's "$B=1.39$" is in the sup-norm convention; $1.89$ in the normalised $\ell_2$ convention of the brief (A1.5).
- Line 11, Corollary 4.6: "$<18n$" needs $k\ge4$; Corollary 4.5: $86233\to86234$; scope paragraph: say whether "keeps a constant fraction of the terms" means rays or independent images (B3.7).
- Proposed addition to card S41604: the pigeonhole form of A3.3, which makes the card independent of the literature.
- Proposed addition to card S41605: the near miss has coefficient $\ell_1$-norm below $2$, and the Gram bound $\lambda_{\min}\le\frac2{3(9^n-1)}$ for the family with the point mass (A4.3, A4.4).

**What I could not confirm.** Nothing was run and nothing was looked up. The Bombieri–Vaaler statement, the transitivity of the Clifford group on stabilizer states and on non-identity Hermitian Paulis, and the fact that contracting a qubit against a single-qubit stabilizer functional preserves stabilizer functions are standard and taken from memory. Novelty of either file was not assessed.

## Attempts (referee, for the coordinator)

- 2026-11-26 `attacks/round64-spectral-point/32-referee-lines-10-11.md` **partial**: referee of line 10 (Theorem 3.1, Propositions 4.2, 4.3, 5.1, 6.1, 6.3, Corollaries 5.2, 6.2) and line 11 (Lemma 1.1, Proposition 2.2, Corollary 2.3, Theorem 4.4, Corollaries 4.5–4.7, Theorem 5.1, Proposition 5.2): all Correct; S41607 "equivalent" should be "implies"; elementary proof of Proposition 5.1 with constant $\frac1\beta$ added.
