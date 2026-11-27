# Referee report on line 21 (bent families)

File refereed: `attacks/round64-spectral-point/21-bent-families.md`. The referee did not write that file and did not edit it.

Method: every step redone by hand; no code was run.

## 0. Summary

No claim is Wrong. Five of the seven are Correct as stated; two are Minor.

- **Correct:** A1 (Gauss sums, survival equality, $\sigma_0\ge(3/4)^m$), A2 (fourth moment, all recomputations agree), A3 (one cluster; Theorem 3.2 and Corollary 3.3), A4 (Theorem 4.2 and Corollary 4.3 as stated), A6 (barriers and their counts).
- **Minor:** A5 (two decimal bounds rounded the wrong way; the exact forms are right), A7 (the reduction of two clusters to Question AN needs spread centres, and the "smallest open instance" $U_1+s^0U_2$ has the centre $1$, where Theorem 3.2 is vacuous).

Main points for the coordinator.

1. Theorem 3.2 is solid. Linear dependence, conditioning and coefficient size play no role: the certificate is a set of functionals that annihilates every generator. "Generic centre" means more than half of all $b^0$ (Markov), a condition on $b^0$ only. An explicit centre that is spread and $1$-bent is the path: $\mathcal E_{P_m}=(2^{m+2}-(-1)^m)/3$ (end of A2).
2. Theorem 4.2 is solid. Constants of Corollary 4.3 recomputed: the file has $\log_2C=0.88587$ for $0.88578$, which changes two intermediate decimals and no conclusion; $m\ge128$ is right and sharp. The first cases in which the hypotheses can hold are $m=10$ (one function), $m=11$ (two functions), $m=26$ (mixture), $m=128$ (part 2); at $m=10$ and $m=11$ I checked the conclusion independently, and it holds with a large margin.
3. The reduction to AN is conditional on small captures of *all* clusters. For an untwisted cluster the file has no proved capture bound; Remark 2 of Section 3 (HEURISTIC in the file) supplies one for at most $2^{0.016m}$ terms and I confirmed its numbers. Card S41730 should carry this restriction. Line 40 should not assume that AN alone settles $U_1+s^0U_2$ for $|\mathcal W_1|$ up to $2^{c'm}$ with $c'>0.016$.
4. Lemma 3.1 was recomputed by a method different from the file's at $m=1$, $m=2$ (every $b$) and $m=3$ (all four graph types): $24$; $576$ and $320$; $13824$, $7680$, $5632$, $7680$.

## A1. Exact Gauss-sum lemma

**Verdict: Correct** (Lemma 1.1, Corollary 1.2, Lemma 1.2a; also Lemmas 1.3, 1.4, which the later sections use).

Steps redone.

- Identity (1). As integers $x_j\oplus h_j=x_j+h_j-2x_jh_j$, so the linear part of $\ell_\beta$ changes by $(a-\beta)\cdot h-2\sum_j(a_j-\beta_j)x_jh_j\equiv(a-\beta)\cdot h+2x^TD_yh\pmod4$. For the quadratic part $Q_b(x\oplus h)\equiv Q_b(x)+Q_b(h)+x^Tbh\pmod2$ because $b$ is symmetric with zero diagonal. So (1) holds.
- Lemma 1.1(1): (1) at $x=h\in K_y$ gives $0=\ell_\beta(0)\equiv2\ell_\beta(h)$, and (1) for $x,h\in K_y$ gives additivity. (2): the substitution $x'=x\oplus h$ gives $|\Sigma|^2=\sum_hi^{\ell_\beta(h)}\sum_x(-1)^{x^T(b+D_y)h}=2^m\sum_{h\in K_y}\chi_\beta(h)$, which is $2^{m+\kappa_y}$ or $0$. (3): $\chi_{\beta+2\epsilon}=\chi_\beta\cdot(-1)^{\epsilon\cdot h}$, and the $\epsilon$ that make it trivial form a coset of $K_y^\perp$, of size $2^{m-\kappa_y}$.
- Corollary 1.2(a). There is exactly one frame for each $y\in\mathbb F_2^m$, and in it a fraction $2^{-\kappa_y}$ of the points survives. So $\sigma_0(s)=\mathbb E_y2^{-\kappa_y}$, and the first inequality of line 10, Lemma 2.3, is an equality. (The second inequality there, $\le2^{\mathrm{rk}_\Delta}(3/4)^m$, is of course not.)
- Corollary 1.2(c). The multilinear expansion of $\det(b+D_y)$ in the columns is right, the coefficient of $\prod_jy_j$ is $1$, and $\sum_y\prod_{j\in S}y_j=2^{m-|S|}$. So the number of nonsingular diagonals is odd.
- Corollary 1.2(d). $\bar ss'$ has data $(a'-a,\ b+b')$ and at $\beta=0$ the matrix is $M_s+M_{s'}$; the value $2^{m-d/2}$ follows from Lemma 1.1(2) with $\kappa=m-d$.
- Lemma 1.2a. The Schur complement step is right: with $N=M'[I,I]$ nonsingular of size $\rho=\mathrm{rank}\,M'$, the principal submatrix on $I\cup\{m\}$ has determinant $\det N\cdot(y_m+v^TN^{-1}v)$, nonsingular for exactly one $y_m$. That value gives corank at most $\mathrm{corank}\,M'$ and the other at most $\mathrm{corank}\,M'+1$, so $\mathbb E_{y_m}2^{-\kappa_y}\ge\frac34\,2^{-\mathrm{corank}M'}$ and the induction closes. Equality at $b=0$: $\mathbb E_y2^{-(m-|y|)}=(3/4)^m$.
- Lemma 1.3 (junta form) and Lemma 1.4 (frame duality): redone, both correct. In 1.4 the sign bookkeeping $i^{\ell(h)}(-1)^{e\cdot h}=i^{3\ell(h)}=i^{-\ell(h)}$ uses $2\ell(h)\equiv2h^TMh=2e\cdot h$, which is (1) at $x=h$.

Hand checks (mine, independent of the file).

- $m=1$, $s=(1,i^a)$: $Fs(\beta)=1+i^{a-\beta}$. For $a-\beta$ odd ($y=1$, $\kappa_y=0$): $|Fs|^2=2=2^{1+0}$. For $a-\beta$ even ($y=0$, $\kappa_y=1$): $Fs\in\{2,0\}$, $|Fs|^2\in\{2^{1+1},0\}$, one of each in the frame. $\sigma_0=\frac12(1+\frac12)=\frac34$.
- $m=2$, $s=(-1)^{x_1x_2}$: $Fs(0,0)=2$ ($y=00$, $\kappa=0$, $2^{2+0}$); $Fs(1,1)=1-2i+1=2-2i$ ($y=11$, $\kappa=1$, $|Fs|^2=8=2^{2+1}$); $Fs(1,3)=1-i+i-1=0$ (same frame, the non-trivial character). $b+D_y$ is nonsingular for $y=00,10,01$ and singular for $y=11$: three and one, both odd, and $\sigma_0=\frac14(3+\frac12)=\frac78$, the value line 10 found by enumeration.
- Lemma 1.4 on the same $s$ at $\beta_0=0$: $N=b$, $\tilde q(e)=2e_1e_2$, and directly $Fs(2e)=2,2,2,-2$ for $e=00,10,01,11$.

Remarks, none affecting the verdict.

1. $d(s,s')=\mathrm{rank}(M_s+M_{s'})$ is a metric on the matrices $M_s$ and a pseudo-metric on functions: $d(s,s')=0$ exactly when $s'$ is $s$ times a unit and a sign character. The file uses it this way in Lemma 4.1.
2. Remark 1.5: the change of $B$ between the two pictures is at most $\log_2C<1$ in one direction and $1-\log_2C$ in the other, so "at most $1$" is right.

## A2. Lemma 3.1 (fourth moment)

**Verdict: Correct**, including $2^m\le\mathcal E_b\le3^m$, the Paley–Zygmund density, $\mathbb E_b\mathcal E_b=2^{m+1}-1$ and the matching value $5^{m/2}$.

Proof redone.

- $\sum_\beta|\Phi(\beta)|^4=4^m\sum f(x_1)\overline{f(x_2)}f(x_3)\overline{f(x_4)}$ over $x_1+x_3\equiv x_2+x_4\pmod4$; the entries of $x_1+x_3-x_2-x_4$ lie in $[-2,2]$, so the congruence is an equality in $\mathbb Z^m$. The parametrisation by $(S,u,v,w)$ is a bijection, with $2^{m-|S|}4^{|S|}$ quadruples for each $S$.
- The $\tau_m$ factors cancel because $|x_1|+|x_3|=|x_2|+|x_4|$.
- The phase: $q(x_1)+q(x_1\oplus h)\equiv2q(x_1)+\ell_0(h)+2x_1^T(b+D_y)h$ and $2q(x_1)\equiv2c+2y\cdot x_1$, with $y=a\bmod2$ and $h=\mathbf 1_S$. Subtracting the same for $x_2$ leaves $2(x_1\oplus x_2)\cdot((b+D_y)h+y)$. On $S$ the vector $(b+D_y)h+y$ equals $b_S\mathbf 1_S+y_S+y_S=b_S\mathbf 1_S$, and $x_1\oplus x_2$ is supported on $S$. So the phase is $(-1)^{(v\oplus w)\cdot b_S\mathbf 1_S}$, independent of $a$, and the sum is $4^m\sum_S2^{m-|S|}4^{|S|}[b_S\mathbf 1_S=0]=8^m\mathcal E_b$.
- Bounds: Cauchy–Schwarz gives $64^m\le4^m\cdot8^m\mathcal E_b$; $\sum_S2^{|S|}=3^m$. Paley–Zygmund with mean $2^m$ and second moment $2^m\mathcal E_b$ gives density $(1-\theta)^22^m/\mathcal E_b$.
- $\mathbb E_b\mathcal E_b$: the map $b_S\mapsto b_S\mathbf 1_S$ is linear onto the even-weight vectors of $\mathbb F_2^S$ (an edge $\{j,k\}$ goes to $e_j+e_k$), so $\Pr[b_S\mathbf 1_S=0]=2^{-(|S|-1)}$ for $S\ne\emptyset$ and $\mathbb E\,\mathcal E_b=1+2(2^m-1)$. Markov: $\mathcal E_b\le2^{m+2}$ for more than half of all $b$.

Recomputation by a method different from the file's. Put $u_j=\zeta i^{-\beta_j}$ (after shifting $\beta$ by $a$ one may take $a=0$). Each $u_j$ is a primitive 8th root of unity, $\mathrm{Re}\,u_j=r_j/\sqrt2$, $\mathrm{Im}\,u_j=\iota_j/\sqrt2$, and as $\beta_j$ runs over $\mathbb Z_4$ the pair $(r_j,\iota_j)$ runs over the four sign pairs.

- $m=1$ (only $b=0$): $|\Phi|^2=2+\sqrt2\,r$, so $\sum_\beta|\Phi|^2=8$ and $\sum_\beta|\Phi|^4=2(2+\sqrt2)^2+2(2-\sqrt2)^2=24=8\cdot3$. $\mathcal E=1+2=3$.
- $m=2$, $b=0$: product, $24^2=576=8^2\cdot9$, and $\mathcal E=9$.
- $m=2$, edge: $\Phi=1+u_1+u_2-u_1u_2$. Expanding, $|\Phi|^2=4+2\,\mathrm{Re}(u_1\bar u_2)-2\,\mathrm{Re}(u_1u_2)$. With $u_j=\zeta^{p_j}$, $p_j$ odd, exactly one of $p_1-p_2$, $p_1+p_2$ is divisible by $4$, so $|\Phi|^2=4\pm2$. Going through the 16 points ($\beta=0,1,2,3\mapsto p=1,7,5,3$): $|\Phi|^2=6$ at $(0,0),(0,3),(3,0),(3,3),(1,1),(1,2),(2,1),(2,2)$ and $2$ at the other eight. So $\sum|\Phi|^2=64$, $\sum|\Phi|^4=8\cdot36+8\cdot4=320=8^2\cdot5$, and $\mathcal E=1+2+2=5$. This agrees with the file point by point.
- So at $m=1$ and $m=2$ the lemma holds for every $b$ (and every $a$), and $\mathbb E_b\mathcal E_b=3$ and $(9+5)/2=7$, equal to $2^{m+1}-1$.
- $m=3$, path $1{-}2{-}3$: summing over $x_2$ first, $\Phi=(1+u_1)(1+u_3)+u_2(1-u_1)(1-u_3)$. With $|1\pm u|^2=2\pm\sqrt2\,r$ and $(1+u)\overline{(1-u)}=2i\,\mathrm{Im}\,u$:
$$|\Phi|^2=(2+\sqrt2r_1)(2+\sqrt2r_3)+(2-\sqrt2r_1)(2-\sqrt2r_3)-8\,\mathrm{Im}u_1\,\mathrm{Im}u_3\,\mathrm{Re}u_2=8+4r_1r_3-2\sqrt2\,\iota_1\iota_3r_2 .$$
The two sign products are independent and uniform, so the mean is $8$ and the mean square is $64+16+8=88$. $\sum_\beta|\Phi|^4=64\cdot88=5632=8^3\cdot11$. Independent sets of the path: $1+3\cdot2+4=11$. Confirmed.
- $m=3$, triangle: $(-1)^{Q}=(-1)^{\binom{|x|}2}=\frac{1-i}2i^{|x|}+\frac{1+i}2i^{-|x|}$, so $\Phi=\frac{1-i}2A+\frac{1+i}2B$ with $A=\prod_j(1+iu_j)$, $B=\prod_j(1-iu_j)$, and $|\Phi|^2=\frac12(|A|^2+|B|^2)+\mathrm{Im}(A\bar B)$. Here $|1\pm iu|^2=2\mp\sqrt2\,\iota$ and $(1+iu)\overline{(1-iu)}=i\sqrt2\,r$, so
$$|\Phi|^2=8+4(\iota_1\iota_2+\iota_1\iota_3+\iota_2\iota_3)-2\sqrt2\,r_1r_2r_3 .$$
Mean $8$; mean square $64+16\cdot3+8=120$. $\sum_\beta|\Phi|^4=64\cdot120=7680=8^3\cdot15$. Even induced subgraphs: $\emptyset$, three singletons, the whole triangle: $1+6+8=15$. Confirmed.
- The two remaining graphs on three vertices are disjoint unions, where both sides are multiplicative: empty graph $24^3=13824=8^3\cdot27$, edge plus a point $320\cdot24=7680=8^3\cdot15$. Over the eight labelled graphs $\sum\mathcal E_b=27+3\cdot15+3\cdot11+15=120$, mean $15=2^4-1$.

Both formulas for $|\Phi|^2$ at $m=3$ coincide with the file's stabilizer expansions, and their minima $8(1-\frac12-\frac1{2\sqrt2})>0$ confirm "no zeros" in these examples.

A remark for line 40. The path $P_m$ is an explicit centre that is both spread and bent-like: a set $S$ has even induced degrees in a path only if it is independent, so $\mathcal E_{P_m}=a_m$ with $a_m=a_{m-1}+2a_{m-2}$, that is $\mathcal E_{P_m}=(2^{m+2}-(-1)^m)/3<2^{m+1}$; and $b+D_y$ is tridiagonal with unit off-diagonal, so its rank is at least $m-1$ for every $y$: the path state is $1$-bent. The file has only an existence statement by counting and the matching ($\gamma=0.161$, not bent-like).

## A3. Theorem 3.2 and Corollary 3.3

**Verdict: Correct.**

Every inequality of Theorem 3.2, in order.

1. $|\Lambda^c|\le\eta\,4^m$: union bound over $i$, since $\sigma_0(s_i\overline{s^0})$ is the density of $\{\beta:F(s_i\overline{s^0})(\beta)\ne0\}$.
2. For $\beta\in\Lambda$ and $g=\sum_ic_is_i$: $F(\overline{s^0}g)(\beta)=\sum_ic_iF(s_i\overline{s^0})(\beta)=0$. This is linear in $g$ and uses nothing about the $c_i$ or about independence of the $s_i$.
3. Parseval (F1) for $\overline{s^0}(\tau_m-g)$, and $|s^0|=1$: $4^m\|\tau_m-g\|_2^2\ge\sum_{\beta\in\Lambda}|\Phi(\beta)|^2=8^m-\sum_{\beta\notin\Lambda}|\Phi(\beta)|^2$.
4. Cauchy–Schwarz and Lemma 3.1: $\sum_{\beta\notin\Lambda}|\Phi|^2\le(\eta4^m\cdot8^m\mathcal E_{b^0})^{1/2}=8^m(\eta\,\mathcal E_{b^0}2^{-m})^{1/2}=8^m\delta$. Lemma 3.1 is applied to $\overline{s^0}$, whose data are $(-a^0,b^0)$, so the matrix is $b^0$.
5. $\|f\|_\infty^2\ge2^{-m}\|f\|_2^2$.

Corollary 3.3: $\ell_i=s_i\overline{s^0}$, $\sigma_0(\ell_i)\le2^r(3/4)^m$ (line 10, Lemma 2.3, refereed), so $\delta^2\le R\,2^r(3/4)^m2^{\gamma m}<\frac14$, $1-\delta>\frac12$. With $\gamma m=2$ the condition is $R<2^{-r-4}(4/3)^m$, as in the summary.

Does linear dependence matter? No. The certificate is a set $\Lambda$ of functionals annihilating every generator, hence the whole span; the bound is on the distance from $\tau_m$ to the subspace $W$ in $\ell_2$. Dependence, conditioning and the size of the coefficients do not enter. The theorem also does not need the $s_i$ to have full support (only $s^0$), although Corollary 3.3 uses it through Lemma 2.3 of line 10.

The role of "generic centre".

- The only property of the centre that is used is $\mathcal E_{b^0}\le2^{(1+\gamma)m}$. It depends on $b^0$ alone, not on $a^0$.
- "Generic" means "more than half of all $b^0$" (Markov on $\mathbb E\,\mathcal E_b=2^{m+1}-1$). No concentration is proved. Markov gives more precisely: all but a fraction $2^{-j}$ of the $b^0$ have $\mathcal E_{b^0}\le2^{m+1+j}$, at the price of a factor $2^{-j}$ in $R$.
- For full-support terms the theorem is non-vacuous only when $\mathcal E_{b^0}<(8/3)^m$, because then $\eta\ge(3/4)^m$ (Lemma 1.2a). For $s^0=1$ ($\mathcal E=3^m$) it is vacuous: $\delta^2\ge(9/8)^m$. This matters in A7.
- Existence of a centre that is spread and bent-like at once: two events of probability above $\frac12$ intersect; the second event uses count (2) of Proposition 5.3 with $d=m$, $k=\lceil2\sqrt m\rceil+1$, where $k(k+1)/2\ge2m+3\sqrt m+1$ and the failure probability is at most $2^{1-3\sqrt m}<\frac12$. Correct. An explicit example is the path, see the end of A2.

Small test of the theorem (the smallest non-vacuous case I found). $m=2$, $s^0=(-1)^{x_1x_2}$, one term $s_1=s^0$: $\eta=\sigma_0(1)=\frac9{16}$, $\mathcal E=5$, $\delta=(45/64)^{1/2}=0.839$, so the theorem claims $\|cs^0-\tau_2\|_2^2\ge0.65$. Truth: $|\langle s^0,\tau_2\rangle|^2=|\Phi(0,0)|^2=6$, so the squared distance is $4-\frac64=2.5$. Inside the proof: $\Lambda$ is the set of the seven $\beta$ with an entry equal to $2$, and by the table of A2 $\sum_{\beta\in\Lambda}|\Phi|^2=2+6+6+2+2+6+2=26\ge64(1-\delta)=10.3$, and $26/16\le2.5$. Consistent at every step.

Other statements of Section 3.

- $\mathrm{rk}_\Delta(s^0\ell)\ge\mathrm{rk}_\Delta(s^0)-\mathrm{rk}_\Delta(\ell)$: correct (rank subadditivity as written).
- Matching centre: $\mathrm{rk}_\Delta=m/2$ and $R\,2^r<\frac142^{0.254m}$: correct ($0.41504-0.161=0.25404$).
- Remark 1 (union-bound form, error $2^{-2m}$ by the Galois bound): correct.
- Remark 2 is labelled HEURISTIC for the constant. I recomputed it: with $G(p)=2C^{2p}+2S^{2p}$, Hölder gives capture at most $e^{m\phi(p)}$, $\phi(p)=(1-\frac1p)\ln(4\eta_1)+\frac1p\ln G(p)-\ln8$ for $\eta=\eta_1^m$, and $\phi'(1)=\ln(4\eta_1)-1.1096$. This is negative exactly for $\eta_1<0.7583=2^{-0.399}$. So the numbers $0.277$ nats, $2^{-0.40m}$ and the window $R\,2^r<2^{0.016m}$ are right, and the statement can be upgraded to PROVED by fixing one $p>1$. It is needed in A7.
- Remark 3 ($m=2$: the only stabilizer states orthogonal to $T^{\otimes2}$ are the two listed): correct. In $1+\sum_{g\ne I}\pm2^{-\mathrm{wt}(g)/2}=0$ the weight-one terms must cancel, which leaves $-\frac12-\frac12$ from two commuting elements of $\{X,Y\}^{\otimes2}$, and the commuting pairs are $\{XX,YY\}$ and $\{XY,YX\}$.
- Remark 4: recomputed, correct.

## A4. Theorem 4.2 and Corollary 4.3

**Verdict: Correct** for Lemma 4.1, Theorem 4.2 and both parts of Corollary 4.3 as stated. Three decimals in the proof of Corollary 4.3 are wrong in the last digit (no effect), and Remark 1 of Section 4 overstates (**Minor**, fix below).

Lemma 4.1 and the definition of well-conditioned.

- With $\rho'>2r$, "$d\le r$" is transitive: $d(s,s'')\le2r<\rho'$ forces $d(s,s'')\le r$. Representatives of different classes are members of $B$ at distance above $r$, hence at least $\rho'$.
- Hull elements of one class are $s^0_k(-1)^{w\cdot x}$, orthogonal for different $w$. Across classes the sign characters do not change $M$, so the Gram entry is $0$ or $2^{m-d/2}\le2^{m-\rho'/2}$ (Corollary 1.2(d), Hermitian inner product).
- Gershgorin: $\lambda_{\min}\ge2^m-(|\Phi_B|-1)2^{m-\rho'/2}$. With $|\Phi_B|\le|B|2^r$ this is at least $2^{m-1}$ when $|B|\,2^r\le2^{\rho'/2-1}$, that is $\rho'\ge2\log_2(|B|2^r)+2$. This is the definition used in the summary, and it implies $\rho'>2r$. Correct.
- Check at $m=11$: $s=$ path state, $s'=s\cdot i^{x_1+x_2+x_3+x_4}$. $d(s,s')=\mathrm{rank}\,D_{1111}=4$, and directly $|\langle s,s'\rangle|=|1+i|^4\,2^7=2^9=2^{11-4/2}$. $\lambda_{\min}=2^{11}-2^9\ge2^{10}$.

Theorem 4.2, step by step.

1. $\sum_{\beta\in\Lambda_A}|Fg_B|^2=\sum_{\beta\in\Lambda_A}|Fg|^2\le4^m\|g\|_2^2\le4^m(1+\epsilon)^22^m\le4\cdot8^m$ for $\epsilon\le1$. The case $\epsilon>1$ is trivial since $2^{-m-1}\Theta_k<1$.
2. $\sum_{\beta\in\Lambda_A}|Fg_B|^2\ge4^m\|g_B\|_2^2-\eta4^m\max_\beta|Fg_B(\beta)|^2$, with $\|g_B\|_2^2\ge2^{m-1}\|c\|_2^2$ and $|Fg_B(\beta)|^2\le\|c\|_1^22^{m+\kappa}\le\widehat R\|c\|_2^22^{m+\kappa}$. With (ii) the bracket is at least $2^{m-2}$. Hence $\|c\|_2\le4$, $\|c\|_1\le4\widehat R^{1/2}$.
3. (i) puts a point of level $k$ in $\Lambda_A$ (the complement has density at most $\eta$, the level has density $2^{-m}\binom mk$).
4. At that point $\Theta_k\le4\widehat R^{1/2}2^{(m+\kappa)/2}+2^m\epsilon$, and (iii) is exactly $4\widehat R^{1/2}2^{(m+\kappa)/2}<\frac12\Theta_k$.

All correct. The decomposition $g=g_A+g_B$ need not be unique and $g_A$ is unconstrained.

Constants of Corollary 4.3, recomputed.

- $\log_2(C^2/2)=\log_2(1+2^{-1/2})=0.771553$ (I summed the series for $\ln\cos^2\frac\pi8=-0.158347$). So $\log_2C=0.885777$ and $\log_2S=\frac12-\log_2C=-0.385777$ (exactly, since $CS=\sqrt2$). **The file's "$\log_2C=0.88587$" is a transposition of $0.88578$**; its two values do not add up to $\frac12$.
- Part 1: $0.77<0.771553$, so $|B|2^r\le2^{0.77m-\kappa-6}$ implies (iii) at $k=0$ strictly. Correct.
- Part 2, (i): $h(\frac14)=0.5+0.75\cdot0.415037=0.811278>0.81$, so $2^{-m}\binom m{m/4}\ge2^{-0.1888m}/(m+1)>\eta$. Correct.
- Part 2, (iii): $\log_2\Theta_{m/4}^2=(1.5\cdot0.885777-0.5\cdot0.385777)m=1.135777m$. The file's $1.1359$ should read $1.1358$; the bound used, $>2^{1.135m}$, holds.
- Part 2, (ii): $\eta\widehat R2^{\kappa+2}<2^{-0.055m-4}/(m+1)\le1$. Correct.
- Part 2, conclusion: $\log_2(2^{-m-1}\Theta_{m/4})=-1-0.432112m$ (from $C^3S=C^2\sqrt2$: $(1.771553+0.5)/4-1$). The file's $0.43204$ should read $0.43211$. The claim $>2^{-0.44m}$ needs $0.007888m>1$, that is $m\ge127$. At $m=128$: $56.310<56.32$, true with a margin of $2^{0.01}$; at $m=124$ it fails ($54.582>54.56$). So "$m\ge128$" is right and sharp among multiples of $4$.
- $|A|2^r\le2^{0.22m}/(m+1)$ gives $\eta\le2^{-0.195m}/(m+1)$. Correct.

Small cases: where the constants can first be tested, and what I found.

- No full-support function is $0$-bent (Corollary 1.2(c)), so $\kappa\ge1$, and $1$-bent functions exist for every $m$ (path state, end of A2). Corollary 4.3(1) needs $|B|\ge1$, so $0.77m\ge\kappa+6\ge7$: **the first admissible case is $m=10$**, with $|B|=1$, $r=0$, $\kappa=1$. Claim there: $\|c\,\phi-\tau_{10}\|_\infty>\frac12\cos^{10}\frac\pi8=0.2265$. True: comparing the points $0$ and $e_j$, $|i^{a_j}-\zeta|\le2\epsilon$, so $\epsilon\ge\sin\frac\pi8=0.383$.
- First case with two functions: $m=11$, $\kappa=1$, $d\ge4$ (the pair above; $2\le\min(2^{4/2-1},2^{1.47})$). Claim: distance above $\frac12\cos^{11}\frac\pi8=0.2093$. True: on the subcube of coordinates $5,7$ both functions are constant, and a constant is at distance at least $|1-i|/2=0.707$ from $(1,\zeta,\zeta,i)$.
- Theorem 4.2 with a nonempty full-support $A$ and a nonempty $B$: (i) needs $\binom mk>(3/2)^m$ and (iii) needs $0.771553m-2.543108k>\kappa+6\ge7$. No $k$ works for $m\le25$ ($m=25$: $k\le4$, $\binom{25}4=12650<1.5^{25}=25251$). **First admissible case: $m=26$, $k=5$, $\widehat R=1$** ($\binom{26}5=65780>37877$; $\log_2\Theta_5^2=33.35>33$).
- Corollary 4.3(2) starts at $m=128$.

So the final inequalities cannot be stressed by hand: where the hypotheses first hold the bound is far from tight, because it is built for exponentially many terms. What can be checked, and was, is each inequality of the chain and the arithmetic of the constants.

**Minor (Remark 1 of Section 4 and the summary).**

- "replacing each member $s$ with arbitrarily many functions within rank distance $r$" is too strong. The hull has up to $\min(|B|2^r,\,n_02^m)$ elements ($n_0$ centres), and Theorem 4.2 needs $\widehat R\le2^{\rho'/2-1}$ and $\widehat R<2^{0.77m-\kappa-6}$. Fix: "with any number of functions, as long as the total satisfies $|B|\,2^r\le\min(2^{\rho'/2-1},2^{0.77m-\kappa-6})$", as in Corollary 4.3(1).
- Lemma 4.1 asks for pairwise distances at most $r$ inside a class (diameter $r$). For clusters of *radius* $r$ around a centre the same proof works if the centres are taken as representatives (they need not belong to $B$); otherwise apply the lemma with $2r$. The summary's "clusters of radius $r$" should say which.
- The statement about random families holds for $m$ large (it needs $2^{m/8}\le2^{0.77m-3\sqrt m-6}$, roughly $m\ge40$) and is a sketch; it is not labelled, but the Hand-back lists "generic families and their clusters" under PROVED.

## A5. Collision relations and coefficient mass

**Verdict: Minor.** The arguments and the exact forms of the bounds are correct. Two decimal restatements are rounded in the wrong direction and are false as written.

Proposition 2.1 (coefficient mass).

- Proof redone: at a level-$0$ point, $C^m\le\|c\|_1\max_i|Fs_i(\beta)|+2^m\epsilon\le\|c\|_12^{(m+\kappa)/2}+2^m\epsilon$. So $\|c\|_1\ge2^{-(m+\kappa)/2}(C^m-2^m\epsilon)$, and for $\epsilon\le\frac12\cos^m\frac\pi8$ this is $\frac12(C/\sqrt2)^m2^{-\kappa/2}$. Correct.
- $C/\sqrt2=1/S=2^{0.385777}$. The file writes $\|c\|_1\ge\frac12\,2^{0.386m-\kappa/2}$, which is larger than what is proved by the factor $2^{0.00022m}$. **Fix:** write $\frac12S^{-m}2^{-\kappa/2}=\frac12(\sqrt2\cos\frac\pi8)^m2^{-\kappa/2}$, or $0.385$ in place of $0.386$. The same applies to Idea 4, item 1, and to the summary and the Hand-back.

Lemma 2.2 (collision principle): correct. $\lambda=\lambda_\beta-\omega\lambda_{\beta'}$ kills $W$ by hypothesis, $\|\lambda\|_1\le2^{m+1}$, and $|\Theta_k-\Theta_{k'}|\ge(1-t)\Theta_{\min(k,k')}\ge(1-t)S^m$.

Proposition 2.3 (covered family plus one function): correct. The classes $\Lambda^\kappa$ have at most $2^m\binom m{\lfloor m/2\rfloor}\le4^m/\sqrt m$ points if they sit in one level, and at most $4^m2^{-\kappa}$ by Parseval; the total is at most $4^m(\frac12\log_2m+3)/\sqrt m$, which is $0.632\cdot4^m$ at $m=100$ and decreasing, below the $\frac34 4^m$ points of $\Lambda_A$. The unit $\omega=Fs_1(\beta)/Fs_1(\beta')$ also satisfies $Fs(\beta)=\omega Fs(\beta')$ for $s\in A$ because both sides vanish.

Proposition 2.4 (Chevalley–Warning).

- By Lemma 1.4, $Fs_i(\beta_0+2e)=Fs_i(\beta_0)i^{-\tilde q_i(e)}$, and a common value $\tilde q_i(e^*)=\tilde q_1(e^*)$ gives the relation with $\omega=i^{\tilde q_1(e^*)}$. Correct.
- On $E_0$ (codimension at most $k-1$) the differences are even; $P_i=(\tilde q_i-\tilde q_1)/2$ has $P_i(0)=0$ and polar form $e^T(N_i+N_1)d$, hence degree at most $2$. Chevalley–Warning needs $2(k-1)<\dim E_0$, and $\dim E_0\ge m-k+1$, so $3(k-1)<m$ suffices. Correct.
- Levels $0$ and $|e^*|\ge1$ because $\beta_0\in\{0,1\}^m$; the pairing is at least $C^m(1-t)$ and $\|\lambda\|_1\le2^{m+1}$. Correct.
- The file's check at $m=1$, $k=1$: recomputed, correct ($|1+(\sqrt2-1)i|=1.0824=C-S$).
- My test at $m=4$, $k=2$ (the smallest case with two functions): $s_1=i^{|x|}$, $s_2=(-1)^{x_1x_2+x_3x_4}$, $\beta_0=0$. $M_1=I$, $M_2=b_2$, both nonsingular. Directly $Fs_1(2e)=(1+i)^4(-i)^{|e|}$, so $\tilde q_1(e)=|e|$; $Fs_2(2e)=4(-1)^{e_1e_2+e_3e_4}$, so $\tilde q_2(e)=2(e_1e_2+e_3e_4)$; both agree with $\ell_0(N_ie)$. $E_0$ is the even-weight space, of dimension $3$, and $P_2$ vanishes at $0000,1100,0011,1111$: four zeros, an even number, as Chevalley–Warning says. With $e^*=1100$, $\omega=-1$: $\langle\lambda,s_1\rangle=(1+i)^4(1+(-i)^2)=0$, $\langle\lambda,s_2\rangle=4-4=0$, and $|\langle\lambda,\tau_4\rangle|=C^2\,|(1+\zeta)^2+(1-\zeta)^2|=C^2\cdot2\sqrt2=9.66\ge C^4(1-t)=6.83$.
- Rounding: the bound is $\frac{1-t}2\cos^m\frac\pi8=0.29289\cdot2^{-0.114223m}$. The file adds "$>0.29\cdot2^{-0.114m}$", which is **false for $m\ge65$** (the ratio is $1.00998\cdot2^{-0.000223m}$, below $1$ from $m=65$ on). **Fix:** $0.29\cdot2^{-0.115m}$, or keep only the exact form.

The comment after Proposition 2.4 (two terms kill about $m/3$ functions bent in a common frame, compare $8mL$ for generic functions in Proposition 5.1) is a fair reading of what is proved.

## A6. Barriers

**Verdict: Correct** (Proposition 5.1 parts 1 to 3, Lemma 5.2, Proposition 5.3). One degenerate case in 5.1(2), not used.

Proposition 5.1(1).

- Second moment: $\mathbb E_a\,i^{a\cdot(x-x')}=[x=x']$. Correct.
- Fourth moment: after the average over $a$ the quadruples are those of Lemma 3.1. The coefficient of $b_{jk}$ in $Q_b(x_1)+Q_b(x_2)+Q_b(x_3)+Q_b(x_4)$ is $4u_ju_k\equiv0$ for $j,k\notin S$; $u_j(v_k+\bar v_k+w_k+\bar w_k)\equiv0$ for $j\notin S$, $k\in S$; and $v_jv_k+\bar v_j\bar v_k+w_jw_k+\bar w_j\bar w_k\equiv v_j+v_k+w_j+w_k$ for $j,k\in S$. The average over $b$ keeps $v\oplus w$ constant on $S$, that is $(x_2,x_4)\in\{(x_1,x_3),(x_3,x_1)\}$, where the product of the four values of $s$ is $1$. Hence $2\|\lambda\|_2^4-\|\lambda\|_4^4$. Correct.
- Cauchy–Schwarz: $\Pr[\langle\lambda,s\rangle\ne0]\ge\|\lambda\|_2^4/(2\|\lambda\|_2^4-\|\lambda\|_4^4)>\frac12$. Correct.
- $m=1$, $\lambda=(1,-1)$: $|1-i^a|^4=0,4,16,4$, mean $6=2\cdot4-2$; survival $\frac34\ge\frac23$. Agrees.

Proposition 5.1(2). The rank process is right: while $r_{i-1}<L$ there is $z\ne0$, a function of $s_1,\dots,s_{i-1}$, orthogonal to $v_1,\dots,v_{i-1}$; $\lambda=\sum_lz_l\mu_l\ne0$ by independence of the $\mu_l$; and $\langle\lambda,s_i\rangle\ne0$ with conditional probability at least $\frac12$ forces $v_i\notin\mathrm{span}(v_1,\dots,v_{i-1})$. So $r_R$ dominates $\min(L,\mathrm{Bin}(R,\frac12))$ and $\Pr[r_R<L]\le2^{-R}\sum_{j<L}\binom Rj\le R^L2^{-R}$ for $R\ge2$. For $R=1<L$ the left side is $1$ and the right side is $\frac12$: add "$R\ge2$" (or "$L\le R$"). Part 3 has $L\le R/8$, so nothing changes.

Proposition 5.1(3), the counts (not tested by the author).

- Subsets of $\Phi^m$ of size at most $L$: $\sum_{j\le L}\binom{6^m}j\le2\cdot6^{mL}$. Subsets of points: at most $2\cdot2^{mL}$. Each independent subset of size $L'\le L$ fails with probability at most $R^{L'}2^{-R}\le R^L2^{-R}$.
- (a) $L=\lfloor R/8m\rfloor$, $\log_2R\le m$: $\log_2(6^{mL}R^L)\le(2.585+1)mL\le0.449R$, total at most $2^{1-0.55R}$.
- (b) $L=\lfloor R/4m\rfloor$: $\log_2(2^{mL}R^L)\le2mL\le R/2$, total at most $2^{1-R/2}$. Sum at most $4\cdot2^{-R/2}$. Correct.
- The statement has content only for $R\ge8m$ (otherwise $L=0$), so with $R\le2^m$ from $m=6$ on. It cannot be tested by enumeration by hand; the arithmetic above is the test.

Lemma 5.2 (restriction principle): correct. $\zeta^{w_lt_l}=\zeta^{t_l}i^{\frac{w_l-1}2t_l}$ for odd $w_l$; a product $x_jx_k$ inside one block is $t_l$, linear. The statement on the symmetries $V_h$ is also correct: $\beta'_j=1-\beta_j$ preserves the level ($0\leftrightarrow1$, $2\mapsto3$, $3\mapsto2$) and $V_{e_j}\tau_m=\zeta\tau_m$.

Proposition 5.3, the counts (not tested by the author).

- The number of $k$-dimensional subspaces of $\mathbb F_2^d$ is at most $2^{k(d-k)}\prod_{j\ge1}(1-2^{-j})^{-1}=3.47\cdot2^{k(d-k)}$.
- Symmetric $M$ with $MV=0$: $2^{(d-k)(d-k+1)/2}$. The matrices $b'+D$ form a coset of size $2^{d(d-1)/2}$, so the fraction killing $V$ is at most $2^{(d-k)(d-k+1)/2-d(d-1)/2}=2^{d-kd+k(k-1)/2}$. Product: $4\cdot2^{d-k(k+1)/2}$; union over the $2^d$ diagonals: $4\cdot2^{2d-k(k+1)/2}$. Count (2) is correct, and so is the free-diagonal variant $4\cdot2^{-k(k+1)/2}$.
- Exact small cases against (2): $d=3$, $k=3$: probability $\frac18$ for $D=0$ (only $b'=0$), bound $\frac12$. $d=3$, $k=2$: for every $D$ exactly one $b'$ gives rank at most $1$ (namely $vv^T+D_v$ with $v=\mathrm{diag}\,D$, or $0$), probability $\frac18$, bound $4$. $d=4$, $k=4$: probability at most $\frac1{64}$, bound $\frac1{16}$. Consistent.
- Uniformity of $b'$: the entries $b'_{ll'}$ are sums over disjoint nonempty sets of independent uniform bits. Correct (oddness of the blocks is not needed here).
- Patterns up to $z$: a map $[m]\to\{\text{fixed},1,\dots,m\}$, at most $(m+1)^m\le(m+2)^m$.
- Union: $(m+2)^m\cdot4\cdot2^{2m-k_0(k_0+1)/2}\le2^{-m}$ iff $k_0(k_0+1)\ge2m\log_2(m+2)+6m+4$, true since $k_0^2$ is already that large.
- Survival: $\kappa_y\le d-\mathrm{rk}_\Delta(b')\le k_0-1$, so $\sigma_0(s')\ge2^{-(k_0-1)}$. A type-$Z$ factor on coordinate $l$ fixes the block $B_l$ and gives a pattern with $d-1$ blocks; the unit function changes only by a linear phase, which does not affect $\sigma_0$ (Corollary 1.2(a) depends on $b$ only). So $\sigma_p(s')>2^{-k_0}$ for every $p$. Correct.
- Range: the statement is non-trivial only for $k_0\le m$, that is $m\ge15$, and it is a barrier against the union bound only when $2^{k_0}<(4/3)^m$, roughly $m\ge120$. It is an asymptotic statement and is stated as such.

Scope of the barrier. Proposition 5.3 excludes the union-bound hypothesis of line 10 after any block restriction, which is what the file claims. It says nothing about other uses of a restricted family; the file does not claim more. The paragraph "Idea 3" is, in the file's own words, a comparison of exponents and not a theorem (and it uses the hypothesis $c_T>0$); the summary nevertheless lists it as barrier (iii). See the list of flags.

## A7. Proposition 6.1 and Question AN

**Verdict: Proposition 6.1 and the three partial results on AN are Correct. The reduction of two clusters to AN is Minor**: it needs a hypothesis on the centres that the text does not state, and the "smallest open instance" does not satisfy it.

Proposition 6.1. With $P_W\tau_m=\sum_kg_k$: $\|P_W\tau_m\|^2=\sum_k\langle\tau_m,g_k\rangle=\sum_k\langle P_{W_k}\tau_m,g_k\rangle\le(\sum_k\|P_{W_k}\tau_m\|^2)^{1/2}(\sum_k\|g_k\|^2)^{1/2}$, and the angle condition bounds the last factor by $(1-\gamma)^{-1/2}\|P_W\tau_m\|$. Correct. With $\gamma\le\frac12$ and $\sum_k\delta_k\le\frac14$ the capture is at most $\frac12$ and the sup distance at least $1/\sqrt2$. Correct. Pairwise cosines at most $\gamma'$ give $\gamma\le(K-1)\gamma'$: correct.

Partial results on AN.

- Rank one: $4^m\|\phi-f\|_2^2\ge\sum_{\beta\in\Lambda}|F\phi(\beta)|^2\ge8^m-\eta4^m2^{m+\kappa}$, so $\|P_U\phi\|_2^2\le\eta2^\kappa2^m$. Correct.
- Trace bound: $|F(\sigma v)(\beta)|=|\langle\overline{\lambda_\beta\sigma},v\rangle|\le\|P_{U'}\overline{\lambda_\beta\sigma}\|\,\|v\|$ for $v\in U'$, and $\overline{\lambda_\beta\sigma}$ is $\kappa$-bent, so $\|P_U(\sigma v)\|^2\le\eta\eta'2^{m+\kappa}\|v\|^2$. Correct, and correctly judged insufficient: $\eta\eta'2^m\ge(9/8)^m$.
- Junta clusters: $\bar uv$ is constant on cosets of $\ker\Pi\cap\ker\Pi'$ (codimension at most $2d$), restricting the polar form $M_\sigma$ to a subspace of codimension $c$ lowers its rank by at most $2c$, and the Gauss sum of Lemma 1.1(2) on the coset has modulus at most $2^{-(\rho'-4d)/2}$ times the size of the coset. Correct.

The reduction to AN, and what is missing.

- For clusters $W_k=s^0_k\cdot\mathrm{span}(L_k)$, $\langle s^0_ku,s^0_{k'}v\rangle=\langle u,\overline{s^0_k}s^0_{k'}v\rangle$, so AN with $\sigma=\overline{s^0_k}s^0_{k'}$ gives $\gamma'\le2^{-cm}$ when the centres are bent-separated, and then $\gamma\le\frac12$ for $K\le2^{cm-1}$ clusters. This part is right.
- Proposition 6.1 also needs every capture $\delta_k$ to be small, and $\delta_k=(\eta_k\mathcal E_{b^0_k}2^{-m})^{1/2}$ is small only for a *spread* centre. Bent-separated centres need not be spread. The sentence "So TE for families made of covered clusters around bent-separated centres follows from [AN]" must read "around bent-separated centres with $\mathcal E_{b^0_k}\le2^{(1+\gamma)m}$ and $\sum_k\delta_k\le\frac14$".
- **The smallest open instance $U_1+s^0U_2$ has the centre $1$ for $U_1$, with $\mathcal E=3^m$, and there Theorem 3.2 is vacuous** ($\delta_1^2\ge(3/4)^m(3/2)^m=(9/8)^m$). The file says "$U_1$ alone is line 10's case", but line 10 gives a sup-norm certificate, not a capture bound, and Proposition 6.1 adds captures. The only capture bound for an untwisted covered span in the file is Remark 2 of Section 3, labelled HEURISTIC and "not used elsewhere", and it holds only for $|\mathcal W_1|\le2^{0.016m}$.
- So the proposed card S41730 ("TE for $U_1+s^0U_2$; implied by S41729") is not proved as stated. **Fix:** (a) prove Remark 2 of Section 3 for one fixed $p>1$ (the computation is in A3: capture at most $e^{m\phi(p)}$ with $\phi'(1)<0$ as long as $\eta\le2^{-(0.399+\epsilon)m}$); (b) state the implication for $|\mathcal W_1|\le2^{c_0m}$ with an explicit $c_0<0.016$, and for a spread $s^0$. With (a) and (b) the implication AN $\Rightarrow$ TE for $U_1+s^0U_2$ is correct: $\mathrm{cap}_{U_1}$ and $\mathrm{cap}_{s^0U_2}$ are both small, $\gamma\le\gamma'\le2^{-cm}$, and Proposition 6.1 applies. Question AN as stated ("when $c',\rho$ are small") is compatible with this.
- For $|\mathcal W_1|$ between $2^{0.016m}$ and $(4/3)^m$ the instance $U_1+s^0U_2$ is not reduced to AN by anything in the file: one would need a way to combine a sup-norm kill of $U_1$ with a capture bound for $s^0U_2$, which is exactly what the "Main obstruction" paragraph says is missing. The Hand-back sentence "Reduced here to Question AN plus its multi-scale version" should carry this restriction; the file itself says "I have no precise reduction" for the general case, which is accurate.

Idea 4, items 1 to 4: each follows from the cited result (item 1 with the decimal of A5; item 2 because $\frac12\cos^m\frac\pi8>2^{-m}$ for $m\ge2$; item 4 with the member of the other cluster being $(\kappa+r)$-bent, so the rank-one bound is $\eta\,2^{\kappa+r}$). Correct as necessary conditions.

## Statements labelled PROVED that are only heuristic

No lemma, proposition, theorem or corollary carrying the label PROVED turned out to be heuristic: each has a complete proof in the file and I could redo it. The following statements are presented as established, or sit under the PROVED heading of the Hand-back, and are weaker than they look.

1. **Reduction to AN (Section 6, Hand-back OPEN list, card S41730).** "TE for families made of covered clusters around bent-separated centres follows from AN" and "TE for $U_1+s^0U_2$ ... implied by S41729". Needs spread centres; for $U_1+s^0U_2$ it rests on Remark 2 of Section 3, which the file labels HEURISTIC, and then only for $|\mathcal W_1|\le2^{0.016m}$. See A7 for the fix.
2. **"Generic families and their clusters" (Hand-back, PROVED list; Remark 1 of Section 4).** A sketch valid for large $m$; "arbitrarily many functions" must be replaced by the size condition of Corollary 4.3(1); radius versus diameter in Lemma 4.1. See A4.
3. **Barrier (iii) of the summary ("the exact bound on small subcubes and type counting never apply at the same dimension").** The body (Idea 3) says "only a comparison of exponents, not a theorem" and marks it stalled; it also assumes $c_T>0$. It should not be listed among the barriers, or should carry the label HEURISTIC there.
4. **Decimal forms inside PROVED statements.** Proposition 2.1: $2^{0.386m}$ should be $S^{-m}=2^{0.3857m}$. Proposition 2.4: "$>0.29\cdot2^{-0.114m}$" is false for $m\ge65$. Proof of Corollary 4.3: $\log_2C=0.88578$ (not $0.88587$), $\Theta_{m/4}^2=2^{1.1358m}$, $2^{-m-1}\Theta_{m/4}=2^{-1-0.43211m}$; the statement of the corollary is unaffected.
5. **Proposition 5.1(2)** fails in the degenerate case $R=1<L$; add $R\ge2$. Not used.
6. **"Generic centre", "most $b$" (summary, Corollary 3.3, Hand-back).** Proved: more than half of all $b^0$, by Markov. No concentration of $\mathcal E_b$ is proved.
7. **"The class is new" (Section 3) and the novelty sentence of Remark 4, Section 4.** New relative to line 10 only; the file says itself that nothing was checked against the literature. The brief asks for exactly that qualification next to every claim of novelty; Section 3's heading lacks it.
8. **Remark 1.5** is labelled PROVED. The equivalence of TE in the two pictures is proved as sketched (the shift in $B$ is at most $\log_2C$). The two sentences "low rank of $b+D_y$ is small support" and "item 2 of line 10's Theorem 3.1 is item 1 in a random frame" are interpretation, not statements with a proof; harmless.

Not checked by me: novelty against the literature; the results of line 10 and of note 03 that the file quotes (refereed elsewhere); the quoted multiplicativity of the stabilizer fidelity in Remark 4 of Section 4 (the file does not use it).

## Verdict table

| claim | verdict | one-line reason |
|---|---|---|
| A1. Gauss-sum lemma, survival equality, $\sigma_0(s)\ge(3/4)^m$ | Correct | identity (1), the character sum and the Schur-complement induction all check; verified at $m=1$ and on the edge at $m=2$ ($\sigma_0=\frac78$) |
| A2. Lemma 3.1, $2^m\le\mathcal E_b\le3^m$, $\mathbb E_b\mathcal E_b=2^{m+1}-1$ | Correct | recomputed directly: $m=1$: $24$; $m=2$: $576$, $320$; $m=3$: path $5632=8^3\cdot11$, triangle $7680=8^3\cdot15$, means $3,7,15$ |
| A3. Theorem 3.2, Corollary 3.3 | Correct | Parseval, Cauchy–Schwarz and Lemma 3.1; only the annihilator of the generators is used, so dependence is irrelevant; "generic" is "more than half of the $b^0$" |
| A4. Lemma 4.1, Theorem 4.2, Corollary 4.3 | Correct | Gershgorin and the definition $\rho'\ge2\log_2(R2^r)+2$ are right; constants recomputed ($\log_2C=0.88578$, typo in the file, no effect); first testable cases $m=10,11$ pass; Remark 1 overstates ("arbitrarily many") |
| A5. Proposition 2.4 (Chevalley–Warning), Proposition 2.1 | Minor | proofs right, tested at $m=4$, $k=2$; fix the decimals: $2^{0.386m}\to S^{-m}=2^{0.3857m}$, and "$>0.29\cdot2^{-0.114m}$" is false for $m\ge65$ |
| A6. Proposition 5.1 (1)–(3), Proposition 5.3 | Correct | fourth moment $2\|\lambda\|_2^4-\|\lambda\|_4^4$ and all counts verified; 5.1(2) needs $R\ge2$ (degenerate case, unused) |
| A7. Proposition 6.1; reduction to AN | Correct; Minor | 6.1 and the three partial results are right; the reduction needs spread centres, and for $U_1+s^0U_2$ a capture bound for $U_1$ that the file has only as a heuristic remark, for $|\mathcal W_1|\le2^{0.016m}$ |
