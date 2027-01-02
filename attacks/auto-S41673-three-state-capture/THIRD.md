# A third projection improves the bound for product states

Let $V$ be spanned by $K$ products of single-qubit stabilizer states. Each factor can be any of the six Pauli eigenstates. Write $`F=\cos^2(\pi/8)`$ and $p=0.7128$. We obtain
~~~math
 \|P_V T^{\otimes n}\|^2 \le F^n K^{1/p}.
 \tag{1}
~~~
At any Euclidean error $`0\le\delta<1`$ this requires
~~~math
 K\ge(1-\delta^2)^p\,2^{0.16283680550n}.
~~~
The [two-site argument](ERASURE.md) gave $0.16216436625$. This improvement is unconditional for product lists. The unrestricted approximate-rank exponent is unchanged.

After contracting two qubits, project a third onto the target. Every single-qubit stabilizer survives the last projection, so both tests count exactly the same terms. Their squared norms differ. Combining the two estimates removes a joint probability from the two-site proof.

## 1. What a counterexample would have to satisfy

Use the frame and notation of [the two-site proof, Sections 1–3](ERASURE.md#1-what-failure-would-imply). In particular
~~~math
 c=1/\sqrt2,\quad t=\sqrt2-1,\quad D=t^2,\quad
 h=\sqrt F(1,t),\quad g=\sqrt F(-t,1),\quad a=h/\sqrt F.
~~~
The target in this frame is $`h^{\otimes n}`$. Put the letters in pairs A, M and B according as the ratio of their $g$ and $h$ coordinates is $`\pm t`$, $`\pm i`$ or $`\pm1/t`$.

Suppose a unit vector $f$ violates (1) at the smallest possible $n$. One product has fidelity at most $`F^n`$. For $`K\ge2`$ and $`n\le6`$ the bound follows from $`2F^{6p}>1`$. Thus $`n\ge7`$.

For a bra $b$ on a nonempty set $S$, write $`q_b`$ for the squared norm after contracting $f$, and $`d_b`$ for the surviving fraction of the list. Define
~~~math
 u_S=\frac{(I_S\otimes\langle a^{\otimes(n-|S|)}|)f}
             {\langle a^{\otimes n}|f\rangle}.
~~~
Induction on the surviving products gives
~~~math
 |b u_S|^2\le d_b^{1/p}q_b,
 \tag{2}
~~~
strictly if the left side is nonzero. This holds for every bra, including entangled ones. Thus the reduced density matrix $`\rho_S`$ of $f$ satisfies $`\rho_S-u_Su_S^*\succeq0`$.

Write $`u_i=\sqrt F(h+t\zeta_i g)`$ on site $i$, with $`z_i=|\Re\zeta_i|`$, $`y_i=\Im\zeta_i`$ and $`Q_i=\langle h|\rho_i|h\rangle`$. Then $`Q_i\ge F`$ and $`|\zeta_i|\le1`$. On sites $i,j$ write
~~~math
 u_{ij}=F(hh+t\zeta_i gh+t\zeta_j hg+\theta_{ij}gg).
~~~
By (2), $`|\theta_{ij}|\le\sqrt{1-F}/F<r=0.45`$. Section 5 below sharpens the single-site estimate to $`z_i<0.59`$.

## 2. Three sites and five tests

At least three sites lie in the same row of the table. Choose those sites. In the last column $x$ is a reference value used only in the linear estimates.

| Range of $`z_i`$ | $W$ | $v$ | $x$ |
| --- | ---: | ---: | ---: |
| $[0,0.28]$ | 6.76 | 0.994 | 0.85705 |
| $[0.28,0.466]$ | 6.90 | 0.9942 | 0.85727 |
| $[0.466,0.59]$ | 8 | 0.974 | $F$ |

Average over a uniform order $i,j,k$ of these sites and independent uniform signs in each test. Write $Q$ for the mean $`Q_i`$, $L$ for the mean probability of $hh$ on a pair, and $J$ for the probability of $hhh$ on the triple. Put $N=1-2Q+L$. In bras, letters denote their duals. An omitted site is untouched.

| Test | Bra on the first one or two sites | Mean $`q_b`$ | Weight |
| --- | --- | ---: | ---: |
| AB | $`(h\pm g/t)\otimes(h\pm t g)`$ | $1+4(Q-L)$ | $W$ |
| M | $`h\pm i g`$ | $1$ | $W-2$ |
| X | $`hh\pm i gg/t`$ | $L+N/D$ | $1$ |
| Y | $`hh\pm gg`$ | $L+N$ | $2$ |
| Z | $`hh\pm i t gg`$ | $L+DN$ | $1$ |

The entries in the third column follow by averaging the signs, which removes all cross terms. Let $`\mathcal D`$ be the weighted sum of mean surviving fractions. For $`P_{AB}`$ the probability of an unordered AB pair on a random list entry and random pair of sites, the count from [Section 2 of the two-site proof](ERASURE.md#2-five-tests-on-the-same-pair) gives
~~~math
 \mathcal D=3W/2+2-(1-W/8)P_{AB}\ \le\ 3W/2+2 .
 \tag{3}
~~~
Indeed AB and M together kill an average of $`1/2-P_{AB}/8`$ with unit weights. Start at $W=8$ and subtract $8-W$ times their combined survival.

**The additional projection.** In AB and X one may append the bra $a$ at the remaining site $k$. It kills no letter. The normalized amplitude $`b u_{ij}`$ is unchanged since contracting $`u_{ijk}`$ with $a$ at $k$ gives $`u_{ij}`$. The new mean squared norms are
~~~math
 q'_{AB}=(Q+4L-4J)/F,\qquad
 q'_X=(J+(Q-2L+J)/D)/F.
 \tag{4}
~~~
For example, the probability of $ggh$ on a uniform ordering is $Q-2L+J$. An arbitrary convex mixture of each old and new test preserves its contribution to (3).

## 3. Combining the two norms

Use $`\nu=2p/(1+p)`$ and
~~~math
 G(w)=\frac{|1+w|^\nu+|1-w|^\nu}{2},\qquad
 \eta(b)=\frac{1-G(b)}{b^2},\qquad
 \omega(b)=\frac{(1+b^2)^{\nu/2}-1}{b^2}.
~~~
The following two facts are [equations (5)–(7) of the two-site proof](ERASURE.md#3-lower-bounds-for-survival). They hold for the present $0<p<1$.

* If $`|\Re w|\le b\le1`$ and $`|\Im w|\le e`$, then $`G(w)\ge1+\omega(e)(\Im w)^2-\eta(b)(\Re w)^2`$. At $b=1$ the real part is unrestricted. One may also use $`(1+(\Im w)^2)^{\nu/2}`$ in place of $`1+\omega(e)(\Im w)^2`$.
* If $`|b u_S|^2=B|w|^2`$, choose $`q_0>0`$, $v>0$ and set $`R=(Bv/q_0)^p`$. Minimizing in the surviving fraction in (2) gives
~~~math
 d_b+pRv\,q_b/q_0\ \ge\ (1+p)R|w|^\nu .
 \tag{5}
~~~
Here $`B=F^2`$ for pair tests, even after (4), and $B=F$ for M. For M the averaged version of (2) also gives $`d_M\ge F^pG(i t\zeta_i)^{1+p}`$ at each site.

Use the table value $v$ for AB, and one for the other tests. Define
~~~math
 \begin{aligned}
 \ell&=F^2+(x-F)/t,\quad q=1+4(x-\ell),\\
 A&=W(F^2v/q)^p,\qquad M=(W-2)F^p,\\
 s_w&=\ell+w(1-2x+\ell),\qquad H_w=m_w(F^2/s_w)^p,\\
 (m_{1/D},m_1,m_D)&=(1,2,1),\qquad (X,Y,Z)=(H_{1/D},H_1,H_D).
 \end{aligned}
~~~
The reference norms $`q_0`$ are $`q,1,s_{1/D},s_1,s_D`$ in the order of the tests. Without the extra projection, the linear part of the lower estimate is $`g_Q(Q-x)+g_L(L-\ell)`$, where
~~~math
 g_Q=p\left(-4Av/q+\sum_w2wH_w/s_w\right),\qquad
 g_L=p\left(4Av/q-\sum_w(1+w)H_w/s_w\right).
~~~
Put
~~~math
 u=-g_L/[p(2-1/F)],\quad
 \alpha=uq/(4Av),\quad \beta=us_{1/D}/((1+1/D)X).
~~~
Apply (4) with probability $`\alpha`$ on AB and $`\beta`$ on X. Both numbers lie in $(0,1)$. Substituting (4) changes the linear part by
~~~math
 -pu\{2(Q-F)-(2-1/F)(L-F^2)\}.
~~~
The terms in $J$ cancel. Our choice of $u$ cancels $L$ as well. Set
~~~math
 \begin{aligned}
 R_Q&=g_Q-2pu>0,\\
 C&= A(1+p-pv)+X+Y+Z-(3W/2+2)+g_Q(F-x)+g_L(F^2-\ell),\\
 R_{\rm re}&=X\omega(r/t)/D-Y\eta(r),\\
 R_{\rm im}&=Y\omega(r)-X\eta(1)/D-ZD\eta(tr).
 \end{aligned}
~~~
Both coefficients in the last two lines are positive. For the AB amplitude use
~~~math
 U=\mathbb E_{\epsilon,\tau}
 |1+\epsilon\zeta_i+\tau D\zeta_j+\epsilon\tau\theta_{ij}|^\nu .
~~~
Averaging (5) and applying the bound on $G$ to X, Y and Z gives
~~~math
 \begin{aligned}
 \mathcal D-(3W/2+2)\ge {}&
 C+M+R_Q(Q-F)\\
 &+(1+p)\mathbb E_{i,j}\left[
 A(U-1)+M(G(i t\zeta_i)-1)
 +R_{\rm re}(\Re\theta_{ij})^2+R_{\rm im}(\Im\theta_{ij})^2\right].
 \tag{6}
 \end{aligned}
~~~
All coefficients in (6) refer to a single row of the table in Section 2.

## 4. The three ranges

### 4.1. Small real parts

For the first row set $b=0.28$, $e=(Db+r)/(1-b)<1$ and
~~~math
 P=A\eta(e)/(1-b)^{2-\nu},\qquad
 H=(1+b(1+D)+r)^2+(1+D+r)^2,\qquad \lambda=(\nu/2)H^{\nu/2-1}.
~~~
Taking the real part first and averaging the second sign as in [Section 4 of the pair proof](ERASURE.md#4-when-both-real-parts-are-small) gives
~~~math
 A\mathbb E_{i,j}(U-1)\ge
 \mathbb E_{i,j}\left[
 -(A\eta(b)+PD^2)z_i^2-P(\Re\theta_{ij})^2+A\lambda y_i^2\right].
~~~
In detail, for fixed $`\epsilon`$ the two real parts have mean at least $1-b$ and half-difference at most $Db+r$ in modulus. Apply the estimate for $G$ to the ratio, and average the squared half-difference over $`\epsilon`$. The derivative of $`s^{\nu/2}`$ at $H$ bounds the gain from the imaginary part since $H$ bounds the squared modulus. Its mean squared imaginary part is at least $`y_i^2`$.

The checker verifies
~~~math
 R_{\rm re}>P,\quad MD\omega(tb)>A\eta(b)+PD^2,\qquad
 A\lambda>MD\eta(t).
~~~
Thus (6) is bounded below by $C+M>0.00016$, contradicting (3).

### 4.2. Grouping two signs

In the remaining rows fix $i,j,k$ and the first AB sign $`\epsilon`$. Write $`d_+,d_-`$ for the two surviving fractions as the second sign varies. Put $`d=(d_++d_-)/2`$, $`e=(d_+-d_-)/2`$ and let $`\bar q`$ be the mean of the squared norms. For $R=A/W$ set $`d_0=R|1+\epsilon\zeta_i|^\nu>0`$. We use
~~~math
 d+pRv\,\bar q/q\ge(1+p)d_0-0.28\,e^2/d_0 .
 \tag{7}
~~~
To prove it, set $`D_0=d/d_0`$, $`E=e/d_0`$, $`J_0=2^{1-p}`$ and $`S=((d_+^{1/p}+d_-^{1/p})/2)^p/d_0`$. Cauchy–Schwarz applied to the two amplitudes in (2) shows that the left side divided by $`d_0`$ is at least $`D_0+pS^{-1/p}`$. The even coefficient argument in [Section 5 of the pair proof](ERASURE.md#5-when-one-sign-can-nearly-cancel) gives $`S/J_0\le D_0\le S`$ and $`S^2\le D_0^2+(J_0^2-1)E^2`$. Thus it suffices to minimize
~~~math
 D_0+p S^{-1/p}+0.28\,(S^2-D_0^2)/(J_0^2-1)
~~~
on the interval in $`D_0`$. It is concave there. At $`D_0=S`$ it is at least $1+p$. At $`D_0=S/J_0`$, take the tangent to $`pS^{-1/p}`$ at $0.937$. The resulting quadratic in $S$ has minimum above $1+p$. This proves (7) for either choice in (4).

### 4.3. Bounding the error in (7)

Let $[l,b]$ be the row interval and write $`s=\sqrt{Q_j-F}`$. For either B sign the fraction of all list entries with that letter at $j$ is at most
~~~math
 B(s)=1-\left(1+
 \frac{(s+t\sqrt{(1-F)(1-l^2)-s^2})^2}{F(1-Db)^2}\right)^{-p}.
 \tag{8}
~~~
Indeed for the bra $`h\pm t g`$ the squared amplitude on $`u_j`$ is at least $`F(1-Db)^2`$. The positive semidefinite matrix $`\rho_j-u_ju_j^*`$ has diagonal entries $`s^2`$ and $`1-Q_j-(1-F)|\zeta_j|^2`$. Bounding the off-diagonal entry by the geometric mean gives the numerator of the fraction in (8) as an upper bound on the excess norm. Use (2) and the fact that this bra kills exactly one B letter. Switching the second sign in AB can change survival only on the two B letters, with losses in opposite directions. Hence $`|e|\le B(s)/2`$.

After averaging the first sign, the total subtraction in (7), including the weight $W$, is at most
~~~math
 \frac{0.28\,W^2}{8A}\left((1+b)^{-\nu}+(1-b)^{-\nu}\right) B(s)^2
 <0.00095+R_Q s^2.
~~~
The checker verifies this on the whole interval where the square root is real. The mean of $`s^2`$ is $Q-F$, so the linear term in (6) pays for the second term.

Use the stronger M estimate following (5). Its loss from $`y_i^2`$ is at most $`(1+p)MD\eta(t)(1+Db^2)^{p\nu/2}y_i^2`$, less than the gain $`(1+p)A\omega(1)y_i^2`$ from $`G(\zeta_i)`$. Thus (6) with (7) gives
~~~math
 \mathcal D-(3W/2+2)\ge
 \mathbb E_i\left[C+(1+p)A(G(z_i)-1)+M(1+Dz_i^2)^p\right]-0.00095 .
~~~
The bracket is concave in $`z_i^2`$ and exceeds $0.0011$ at both endpoints of each remaining row. This contradicts (3).

## 5. Sharpening the single-site cutoff

We give the details since the cutoff makes it possible to use just three ranges. Drop the site index and, after a local Hadamard, take $`\Re\zeta=z\ge0`$. As in [Section 7.1](README.md#71-a-one-qubit-inequality) write
~~~math
 u=(x-itv,y+iv),\quad y=c(1+z)/2,\quad x=1-ty,\quad
 R=x^2+y^2=F+(1-F)z^2 .
~~~
Here $v$ denotes an imaginary coordinate. We have $`\|u\|^2=R+v^2/F`$. For the six normalized Pauli bras the sum of $`(|b u|^2/q_b)^p`$ must be less than five by (2), with $0/0$ counted as zero. The concavity proof in Section 7.1 implies $z<0.7$. Its scalar condition $1-p>tc(1+p)/(4-tc)$ holds here and its lower bound exceeds five at $0.7$.

It remains to exclude $`0.59\le z\le0.7`$. For signs $`\sigma=\pm1`$ put
~~~math
 y_\sigma=c(1+\sigma z)/2,\quad x_\sigma=1-ty_\sigma,\quad
 f_\sigma(q)=(x_\sigma^2/q)^p+(y_\sigma^2/(1-q))^p.
~~~
The Z and X pairs contribute at least $`f_\sigma(q_\sigma)+2pv^2`$ each, where $`q_+,q_-`$ are the positive Z and X probabilities. Indeed the second term gains at least $`pv^2/(1-q_\sigma)`$ since the argument of the power stays at most one. Also $`q_\sigma\ge x_\sigma^2\ge1/2`$. The Y pair contributes at least $`2R^p-2pv^2/(Fc)`$ by the same AM–GM estimate as in Section 7.1.

Take the two tangents at
~~~math
 \bar q_\sigma=x_\sigma^2+\gamma_\sigma(1-R),\qquad
 (\gamma_+,\gamma_-)=(0.31,0.045),\qquad b_\sigma=f_\sigma'(\bar q_\sigma).
~~~
The functions are convex. Let $`P_+,P_-`$ denote the positive Z and X projectors and $`\lambda`$ be the least eigenvalue of $`b_+P_++b_-P_-`$. Thus
~~~math
 \lambda=(b_++b_--\sqrt{b_+^2+b_-^2})/2 .
~~~
The residual matrix $`\rho-uu^*`$ is positive with trace $`1-R-v^2/F`$. The two linear terms in the tangents use
~~~math
 q_\sigma-x_\sigma^2=Dv^2+\operatorname{Tr}(P_\sigma(\rho-uu^*)).
~~~
Consequently the six ratios sum to at least
~~~math
 \begin{aligned}
 &2R^p+\sum_\sigma[f_\sigma(\bar q_\sigma)-b_\sigma\gamma_\sigma(1-R)]+\lambda(1-R)\\
 &\quad+\left[p(4-2/(Fc))+D(b_++b_-)-\lambda/F\right]v^2.
 \end{aligned}
~~~
On the indicated interval the first line exceeds five and the coefficient of $`v^2`$ is positive, a contradiction.

## Checks

Run the [interval checker](verify_third.py) with Python 3 and python-flint 0.9.0. It checks every ordered pair of letters, the coarse cutoff, the two tangents on 241 subintervals, the mixing probabilities in (4), the coefficients of the linear estimate directly on the eight basis vectors, the quadratic in (7), and both remaining bounds on (8). All comparisons use outwardly rounded intervals. The final conversion gives $`0.16283680550<p\log_2(1/F)<0.16283680551`$.
