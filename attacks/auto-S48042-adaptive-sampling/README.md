# Fewer terms in approximate decompositions of T powers

**Proposed results for S48042, 15–16 December 2026.** Write $F=\cos^2(\pi/8)$, $\xi=1/F$, $a=(1-\delta^2)/\delta^2$ and $\kappa=\log_2\xi=0.2284466968\ldots$. For each fixed Euclidean error $0<\delta<1$, the construction below gives
~~~math
\begin{aligned}
 &\boxed{\displaystyle
 \chi_\delta(T^{\otimes n})\le a(\xi^n-1)
       -\Omega_\delta\!\left(n^{\gamma}2^{\sigma n}\right)}\\[2pt]
 &\sigma=0.134307035\ldots,\qquad \gamma=0.188582033\ldots .
\end{aligned}
~~~
The [basis construction](BASIS.md) proves this form by removing many short words with the last parity check. A [biased parity check](RADIAL.md) increases the asymptotic number of terms saved by at least **32%** over the optimized basis estimate at the same list size. At error $1/2$ it gives existence bounds through 256 copies. Sections 1–4 below give the simpler saving with $n^{-0.270472655\ldots}$ in place of $n^\gamma$. The leading exponent remains $\kappa$. The new term measures the number of summands saved relative to independent sampling followed by rescaling. This is an unconditional bound on rank. No running-time guarantee is claimed.

There is also a converse for the specific products used here. Let $R_n(\delta)$ count the fewest products of $|+\rangle$ and $|+i\rangle$ whose complex span contains an approximant at error $\delta$. Even for arbitrary complex coefficients,
~~~math
 R_n(\delta)=a\xi^n(1+o(1)).
~~~
Section 5 bounds the exponent of the saving in this dictionary from above by $0.198470$. A [family of matrices](BALLS.md) improves that exponent to 0.193246. The [binomial matrices](BINOMIAL.md) sharpen this to **0.19293387109**. The converse does not apply to unrestricted stabilizers.

## 1. The error as a sum over binary characters

Apply the same single-qubit Clifford to each position, taking $T$ to $H=\sqrt F(1,\sqrt2-1)$ and the two nearest stabilizers to $s_0=|0\rangle$ and $s_1=|+\rangle$, up to phases. For example take $(I-iX)/\sqrt2$, which fixes $|+\rangle$ up to a phase and takes $|+i\rangle$ to $|0\rangle$. Let $s_x=\bigotimes_i s_{x_i}$. Set
~~~math
 \rho=2^{-1/2},\qquad t=\frac{1-\rho}{1+\rho}=3-2\sqrt2,\qquad 1+t=\xi.
~~~
All logs below are binary. For weights $\mu(x)$ of total mass one on the binary cube, define
~~~math
 \widehat\mu(z)=\sum_x\mu(x)(-1)^{x\cdot z},\qquad
 E(\mu)=\sum_{z\ne0} t^{|z|}|\widehat\mu(z)|^2 .
~~~
As in S41670 the Gram kernel satisfies
~~~math
 \langle s_x,s_y\rangle=\rho^{|x+y|}
    =F^n\sum_z t^{|z|}(-1)^{z\cdot(x+y)}.
~~~
Thus $v=\sum_x\mu(x)s_x$ has squared norm $F^n(1+E(\mu))$ and inner product $F^{n/2}$ with $H^{\otimes n}$. Its line captures $1/(1+E)$, so the best squared Euclidean error on the line is $E/(1+E)$. It suffices to get $E\le1/a$. Conversely every useful line in this dictionary has a representation of total mass one by rescaling, since a zero sum has zero overlap.

For $R$ independent uniform samples the mean $E$ of the empirical distribution is $(\xi^n-1)/R$, because every nonconstant character has mean zero and variance one. This gives the reference count $\lceil a(\xi^n-1)\rceil$. We compare with this explicit formula throughout.

## 2. Each new row removes a shortest surviving word

Take $1\le r\le n$, $L=2^r$, and an $r$ by $n$ binary matrix $G$. The uniform distribution of $G^\mathsf{T}u$, $u\in\mathbb F_2^r$, costs at most $L$ products. Its transform is the indicator of $\ker G$, so
~~~math
                 E=\sum_{0\ne z\in\ker G}t^{|z|}.                 \tag{1}
~~~
This is the dual form of the linear-code construction of [Bravyi and Gosset, Section V, Eqs. (33)–(37)](https://arxiv.org/abs/1601.07601).

Choose rows in order. At every step let $w$ be a shortest nonzero vector in the current kernel, breaking ties arbitrarily. Choose a uniform row $g$ subject to $g\cdot w=1$. This increases the row rank by one and removes $w$. Every other nonzero vector in the current kernel survives with probability $1/2$.

Fix a radius $s\ge1$. Let $V_s=\sum_{i=1}^s\binom ni$ and let $N_j$ count nonzero vectors of weight at most $s$ after $j$ rows, starting at $N_0=V_s$. Condition on the current rows and write $N=N_j$, $Y=N_{j+1}$. If $N>0$ then $w$ is among these $N$. Two distinct other vectors survive together with probability $1/4$ if independent together with $w$, and zero if they sum to $w$. Hence
~~~math
 \mathbb E Y=(N-1)_+/2,\qquad
 \mathbb E[Y(Y+1)]\le N(N+1)/4 .                                  \tag{2}
~~~
For $N>0$ the second bound follows by adding $2\mathbb E Y$ to $\mathbb E[Y(Y-1)]\le(N-1)(N-2)/4$. For $N=0$ both sides are zero.

For any integer $m\ge3$ and integer $N\ge0$,
~~~math
 \frac{(N-1)_+}2\le \frac{N(N+1)}{4m}+\frac{m-3}4.
~~~
For $N>0$ this is $(N-m+1)(N-m)\ge0$. Apply this to the last row and iterate the second part of (2) for all earlier rows. Also iterate $\mathbb E Y\le N/2$. Thus
~~~math
 L\mathbb E N_r\le U_s:=
 \min\left\{V_s,\ \min_{m\ge3,\ m\in\mathbb Z}
 \left[\frac{V_s(V_s+1)}{mL}+\frac{(m-3)L}4\right]\right\}.          \tag{3}
~~~
Set $d_s=t^s-t^{s+1}$ for $s<n$ and $d_n=t^n$. Summing over radii in (1) gives
~~~math
 L\mathbb E E\le Z-S_L,\qquad Z=\xi^n-1,\qquad
 S_L=\sum_{s=1}^n d_s(V_s-U_s).                                      \tag{4}
~~~
Indeed $\sum_s d_s V_s=Z$ and $\sum_s d_s N_r=E$. These counts use a single random matrix for all radii. Only the total needs to be at most its mean.

## 3. Every list size

Fix any code of size $L$ attaining (4). For $1\le R\le L$ sample $R$ distinct labels uniformly from it. The diagonal terms in the squared character average have value one. For every nonzero character the average over distinct labels is unchanged by this sampling. Therefore
~~~math
 R\,\mathbb E E_R
 = Z+\frac{R-1}{L-1}(L E_L-Z)
 \le Z-\frac{R-1}{L-1}S_L .                                         \tag{5}
~~~
This proves $R_n(\delta)\le R$ whenever the right side is at most $R/a$.

There is a second option for uneven sizes. Choose independent uniform translations of lists of sizes $L_i$ with $\sum_i L_i=R$ and pool their entries. For each $z\ne0$ the translations give independent signs of mean zero. Thus $R^2\mathbb E E_R=\sum_i L_i^2 E_{L_i}$. In (5) we can instead subtract $\sum_i L_i S_{L_i}/R$ for any partition into powers of two, with $S_1=0$. Repeated entries can be combined.

## 4. Size of the saving

Write $h$ for the binary entropy function. Let $u$ solve $h(u)=\kappa$ on $(0,1/2)$, and put
~~~math
 \lambda=\log_2(1/t),\quad
 \sigma=\kappa-\lambda u,\quad
 \beta=\frac{\lambda}{2 h'(u)},\qquad
 h'(u)=\log_2\frac{1-u}u.
~~~
Take the smallest power of two $L\ge aZ$. For large $n$ we have $L\le2^n$ and $L=\Theta_\delta(2^{\kappa n})$. Choose
~~~math
             s=\left\lfloor un+\frac{\log_2 n}{2h'(u)}-C\right\rfloor.
~~~
Stirling's formula gives $V_s=\Theta(2^{n h(s/n)}/\sqrt n)$, since the successive binomial coefficients going down from $s$ decrease at least geometrically. Taylor expansion gives
~~~math
 nh(s/n)=n\kappa+\tfrac12\log_2 n-Ch'(u)+O(1)
~~~
where the rounding term is bounded independently of the fixed $C$ and the Taylor remainder tends to zero. With $C$ sufficiently large depending on $\delta$, we have $V_s=\Theta_\delta(L)$ and $V_s+1\le L$ eventually. In (3) use $m=3$ to get $U_s\le V_s/3$. This single radius already gives
~~~math
 S_L\ge \tfrac23 (1-t)t^s V_s
      =\Omega_\delta(n^{-\beta}2^{\sigma n}).
~~~
Take $R=\lceil aZ-c_\delta n^{-\beta}2^{\sigma n}\rceil$ with a sufficiently small positive $c_\delta$. We have $(R-1)/(L-1)\ge1/3$ eventually. Thus (5) gives the claimed bound, with rounding absorbed by decreasing the saving constant.

## 5. A converse for the two nearest stabilizers

The marginal estimate of S41670 already implies $R_n(\delta)\sim a\xi^n$ by separating the binomial and tilted binomial tails at $\log_2 R$. The following matrix argument gives a smaller error term.

Put $b=(1-\sqrt\rho)/2$, $b_2=b^2/F$ and
~~~math
       \theta=\frac{\log_2((1-b)/F)}{\log_2((1-b)/b)} .
~~~
Then $b_2<\theta<b$ and $\sigma'=h(\theta)=0.198469986\ldots$. We obtain
~~~math
  a\xi^n-O_\delta(n^{-1/2}2^{\sigma' n})
  \ \le\ R_n(\delta)
  \ \le\ a(\xi^n-1)-\Omega_\delta(n^{-\beta}2^{\sigma n}).            \tag{6}
~~~
Consequently the best possible prefactor in this dictionary is $a$, including for signed or complex coefficients.

**Proof.** Let $u_j=(\sqrt{1-b},(-1)^j\sqrt b)$ for $j=0,1$. The Frobenius Gram matrix of the two projectors $u_j u_j^*$ equals the Gram matrix of $s_0,s_1$ since $(1-2b)^2=\rho$. For any weights from Section 1 supported on at most $R$ words, let
~~~math
              M=\sum_x\mu(x)\bigotimes_i u_{x_i}u_{x_i}^* .
~~~
Then $\operatorname{rank} M\le R$, $`\|M\|_F^2=F^n(1+E)`$ and the diagonal of $M$ is the probability vector $p(z)=b^{|z|}(1-b)^{n-|z|}$, regardless of the coefficients. Its squared length is $F^n$.

For any subset $D$ of indices, the principal submatrix on $D$ has trace $p(D)$ and rank at most $R$. By the trace norm inequality it has squared Frobenius norm at least $p(D)^2/R$. Count the other diagonal entries separately. Subtract the full squared diagonal to obtain
~~~math
       F^n E\ge p(D)^2/R-\sum_{z\in D}p(z)^2 .                       \tag{7}
~~~
Use $`D=\{z:|z|>\theta n\}`$. The missing mass $1-p(D)$ and the normalized tail $F^{-n}\sum_{z\in D}p(z)^2$ are respectively the lower tail of $\mathrm{Bin}(n,b)$ and the upper tail of $\mathrm{Bin}(n,b_2)$. The binary relative entropies are equal,
~~~math
 D_2(\theta\|b)=D_2(\theta\|b_2)=\kappa-h(\theta)>0,
~~~
since $b^\theta(1-b)^{1-\theta}=F$, $b_2=b^2/F$ and $1-b_2=(1-b)^2/F$. Both tails are $O(n^{-1/2}2^{-n(\kappa-h(\theta))})$ by the same binomial estimate as in Section 4. Now $E\le1/a$ and (7) give (6).

A useful finite form follows from the same lift. Let $P$ be the orthogonal projector onto the columns of $M$ and put $\ell_z=P_{zz}$. Then $0<\ell_z\le1$, $\sum_z\ell_z\le R$ and $`\|M e_z\|^2\ge p(z)^2/\ell_z`$ by Cauchy–Schwarz. For any $c>0$,
~~~math
 \frac{p^2}{\ell}\ \ge\ 2cp-c^2\ell+(p-c)_+^2\qquad(0<\ell\le1).
~~~
Indeed the difference before subtracting the positive-part term is $(p-c\ell)^2/\ell$. Summing and subtracting the diagonal gives the explicit necessary condition
~~~math
 R\ \ge\ \frac{2c-F^n(1+1/a)+\sum_z(p(z)-c)_+^2}{c^2}.           \tag{8}
~~~
One can evaluate this bound with $n+1$ distinct diagonal values. The choice $c=F^n/a$ suffices for a simple numerical check. The best choice satisfies $\sum_z\min(1,p(z)/c)=R$ at a tight bound.


## 6. Finite bounds at Euclidean error $1/2$

The [basis construction](BASIS.md#examples-at-euclidean-error-12) lowers the upper bounds at 60 through 150 copies. For example it gives 39,328 at 60 and 22,541,515 at 100. The [Hamming ball argument](BALLS.md) strengthens all 15 lower bounds below. The [finite binomial estimates](BINOMIAL.md#5-finite-estimates) improve 14 of these 15 bounds. At 50 copies they give $6343\le R_{50}(1/2)\le7099$.

The two columns on the right are also upper bounds on **unrestricted** approximate rank. Only the lower bound is restricted to the two nearest products. The middle column gives an explicit comparison with rescaled independent samples. These are certificates of upper and lower bounds, with no optimality claim for any individual entry.

| Copies | Two-letter lower (8) | Independent | Adaptive (5) | Explicit list |
| ---: | ---: | ---: | ---: | ---: |
| 16 | 17 | 35 | 31 | 20 |
| 20 | 34 | 69 | 61 | 42 |
| 24 | 69 | 132 | 120 | 87 |
| 28 | 135 | 250 | 225 | 175 |
| 30 | 192 | 344 | 318 | 239 |
| 32 | 274 | 474 | 436 | 349 |
| 35 | 465 | 763 | 719 | **576** |
| 40 | 1,114 | 1,688 | 1,615 | **1,363** |
| 45 | 2,613 | 3,728 | 3,609 | **3,094** |
| 50 | 6,004 | 8,231 | 8,086 | **7,099** |
| 60 | 31,005 | 40,110 | 39,713 | **36,844** |
| 80 | 823,844 | 952,061 | 949,027 | **922,436** |
| 100 | 20,667,700 | 22,597,064 | 22,582,172 | **22,370,698** |
| 128 | 1,817,092,977 | 1,903,674,526 | 1,903,453,989 | **1,900,381,471** |
| 150 | 60,288,049,817 | 62,017,960,262 | 62,016,306,984 | **61,988,712,377** |

For (5) take the least power of two at least as large as the independent count. For (8) try $c=(F^n/a+\sum_{|z|\ge j}p(z)^2)/\sum_{|z|\ge j}p(z)$ at a few $j$ near $\theta n$ with rational rounding. Each choice is valid.

For the explicit lists through 80 copies, the table `WEIGHTED` in `verify.py` gives $R$ and $n$ integers $v_i$ encoding binary columns. For 100, 128 and 150 copies the [larger examples](LONG.md) use `CASES` in `verify_long.py` with the same convention. For $j=0,\ldots,R-1$ take $x_j$ with bit $i$ equal to the parity of the bitwise AND of $v_i$ and $j$. The products are $s_{x_j}$ from Section 1. Choose the coefficients by the following recursion and project the target onto the line of the resulting sum.

Let $m=2^b$. Write $U_b$ for the mean of the first $m$ products and $`V_b=\|U_b\|^2`$. Then
~~~math
 W_b=\frac1m\sum_{j=m}^{2m-1}\rho^{|x_j|},\qquad
 V_0=1,\qquad V_{b+1}=(V_b+W_b)/2.
~~~
Indeed averaging over the first $m$ labels against any fixed label in the next $m$ gives exactly $W_b$, since their pairwise differences run through the second interval once. Translation by $m$ in binary coordinates preserves all inner products within the first interval. These facts give the recurrence and the following rule for any prefix.

Write $R=m+r$ with $0\le r<m$. For $r=0$ use $U_b$. Otherwise take the recursively weighted mean for $r$, translated to labels $m,\ldots,m+r-1$, and call it $Y$. Its norm is unchanged by translation. All coefficients are nonnegative and sum to one. Consequently $\langle U_b,Y\rangle=W_b$. The convex combination $pU_b+(1-p)Y$ has squared norm
~~~math
              p^2 V_b+2p(1-p)W_b+(1-p)^2\|Y\|^2.
~~~
The verifier uses upper bounds from replacing $\rho$ by its rational upper enclosure. At each step take $p$ nearest to the minimizer of the upper quadratic on the grid of multiples of $2^{-48}$, breaking ties to even. All chosen numerators lie between zero and $2^{48}$. Through 80 copies the verifier computes $n-2|x_j|$ by one Walsh transform of the frequency table of the columns. For 100 copies and up it streams the Hamming weights in Gray order within each shell. Finally, if the certified squared norm is $D$, then $3D<4F^n$ gives the claimed error. This calculation is independent of the adaptive estimate.

The original uniform lists of S48046 remain in `CODES`. For those lists two Walsh transforms yield exact autocorrelations, giving the multiplicity of each difference.

The search changed single columns to lower the weighted sum of squared character averages and reordered the binary coordinates by choosing nested hyperplanes of low kernel mass. The verification needs only the final columns. The script also checks the conditional moments for every kernel, pivot of minimum weight and radius through four bits. The logarithmic constants are enclosed by rational series.

## 7. Starting with any stabilizer span

Let $W$ have dimension $d$ and be spanned by stabilizers. Take $h=H^{\otimes n}$ as in Section 1 and write $`c=\|P_W h\|^2>0`$. In the eigenbasis of the single-qubit Hadamard, indexed by bits for eigenvalues $+1,-1$ in that order, write
~~~math
 y=P_W h/c=h+\sum_{z\ne0}y_z|z\rangle_H .
~~~
Here $|z\rangle_H$ uses the tensor product of this eigenbasis. Then $Z=\sum_{z\ne0}|y_z|^2=1/c-1$. Acting on $y$ by the Hadamards indexed by a binary word $x$ multiplies these coefficients by $(-1)^{x\cdot z}$ and fixes $h$. Each such translate costs at most $d$ stabilizers, since Hadamard is Clifford. Thus any distribution on $R$ words gives rank at most $dR$ and squared error $E/(1+E)$ after rescaling, now with $E=\sum_{z\ne0}|y_z|^2|\widehat\mu(z)|^2$.

In particular independent sampling gives
~~~math
 \chi_\delta(h)\le d\max\{1,\lceil a(1/c-1)\rceil\}
       \le \max(1,a)d/c.                                             \tag{9}
~~~
This sharpens the upper constant in S41671. The second bound follows from $1+a(1/c-1)\le\max(1,a)/c$. One consequence is
~~~math
 \chi_\delta(T^{\otimes(m+n)})\le
 \left\lceil 1+\frac1{1-\delta^2}\right\rceil
 \chi_\delta(T^{\otimes m})\chi_\delta(T^{\otimes n}).                 \tag{10}
~~~
Indeed take the product of two approximating spans, which has capture at least $(1-\delta^2)^2$. Substitution into (9) gives (10). For $0<\delta\le1/\sqrt2$ the multiplier is three. For small errors the multiplier from applying the two bounds of S41671 to this product grows as $2/\delta^2$.

The adaptive estimate applies too. Sort the $2^n-1$ numbers $|y_z|^2$ in nonincreasing order $b_1,\ldots,b_{2^n-1}$, append $b_{2^n}=0$ and take $V_j=j$, $d_j=b_j-b_{j+1}$ in (3)–(5). Each step kills the first remaining vector. If the first $j$ vectors have a survivor then that step kills one of them, so (2) applies to that prefix without change. The result follows by the same summation. This gives an explicit test for how much is saved for the given span.

## 8. Scope and reproduction

The starting points are the random subspaces of [Bravyi and Gosset](https://arxiv.org/abs/1601.07601), the extent upper bound of [Bravyi et al.](https://arxiv.org/abs/1808.00128), and S41670. Correlated sampling also appears in [Kocia and Tulloch](https://arxiv.org/abs/2202.01233). The quantity studied here is the Euclidean error of a single vector after optimal rescaling. An algorithm estimating outcome probabilities from an ensemble has a different error criterion.

S48043 proves (2)–(5), S48044 gives the exponential additive saving, S48045 gives the converse (6)–(8), and S48046 records the finite examples. S48047 extends the sampling argument to all stabilizer spans. S48048 and S48049 improve the restricted converse with a family of matrices. S48050–S48052 improve the weighted construction and the finite estimates in [BASIS.md](BASIS.md). S48053 gives the weighted lists through 80 copies. S48054–S48055 improve the restricted converse with a finite family of binomial matrices. S48056 reduces the lengths at 35, 45 and 60 copies. S48057 gives the rule for extending a partially prescribed matrix, and S48058 gives the explicit lists through 150 copies. S48059–S48063 give the optimized comparison with the earlier estimate and the larger finite bounds in [RADIAL.md](RADIAL.md). S48042 asks for the growth rate of the saving and remains open between the two exponents. This does not settle the unrestricted question S41673.

Run from the root of the research repository. The programs use the Python standard library. The large examples use a C++20 helper by default. Pass `--python` to `verify_long.py` to run without the helper.

~~~sh
python3 -u scripts/run_capped.py --gib 1 --floor 10 attacks/auto-S48042-adaptive-sampling/verify.py
python3 -u scripts/run_capped.py --gib 1 --floor 10 attacks/auto-S48042-adaptive-sampling/verify_balls.py
python3 -u scripts/run_capped.py --gib 1 --floor 10 attacks/auto-S48042-adaptive-sampling/verify_basis.py
python3 -u scripts/run_capped.py --gib 1 --floor 10 attacks/auto-S48042-adaptive-sampling/verify_binomial.py
python3 -u scripts/run_capped.py --gib 1 --floor 10 attacks/auto-S48042-adaptive-sampling/verify_radial_rate.py
python3 -u scripts/run_capped.py --gib 1 --floor 10 attacks/auto-S48042-adaptive-sampling/verify_radial.py
python3 -u scripts/run_capped.py --gib 1 --floor 10 attacks/auto-S48042-adaptive-sampling/verify_long.py
~~~

**15 December log.** Checked the dossier for S41673 and the approximate-rank indexes of S0001 and S0040. I chose S48042 to quantify the gap left by S41670. Conditioning just the last row removes a single short character. Making the same choice at every row gives (2). The matrix calculation then improves the control of the opposite end of this gap. All arguments here await independent review.
