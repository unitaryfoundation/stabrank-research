# Reusing differences of mask bits

We prove $`c_T\le c_{\rm sym}<0.386723`$. The [27-pair graph](TWENTY_SEVEN.md) gives the same input $`c_F<0.36750482`$ as in the [0.386727 argument](REGULAR.md). The new face rows reuse pairs of bits from the Pauli sites.

A pair with different bits fixes the Pauli site and discounts the cost by $q$. The masks that cost the most per term therefore tend to have fewer disagreements. On such masks a sum of independent signed differences has smaller variance. We make some face sites depend on this sum. The main point is that we can account for its dependence on the Pauli cost with a single scalar.

## Reproduction

From the repository root with Python 3.10 or later, run

~~~sh
dir=attacks/auto-S48242-recursive-qubits
uv run --with python-flint==0.9.0 python -u scripts/run_capped.py --gib 1 --floor 10 "$dir/differences.py"
uv run --with python-flint==0.9.0 python -u scripts/run_capped.py --gib 1 --floor 10 "$dir/differences_der.py"
~~~

The first program also checks the graph. The programs share the row counts, the routine that proposes weights and the Arb library. They compute the walk probabilities and the bounds on intervals by different methods.

## 1. Extra rows on the same stars

Use [balanced interpolation and the Boolean recursion](README.md#2-a-product-over-inverse-images) at the six Pauli and eight face rays. Take
~~~math
 M=10^9,\quad m=M\ell,\quad U=(M-1100)\ell,\quad
 b=0.386723,\quad q=2^{-b},\quad c=1-2^{0.36750482-b}
~~~
for positive integers $`\ell`$. Use layers with fraction of ones $`x\ge 10^{-6}`$ in the mask. There are more than $U$ such layers. Write $y=1-x$.

Keep the [five leaves per star and four face rows](REGULAR.md#1-choosing-the-multipliers). Each mask bit is the center $t$ of one star. Shuffle five copies of each bit into the leaf slots $`z_i`$. Each of the five multipliers $`1-t-z_i`$ fixes a Pauli site precisely when $`t\ne z_i`$. On all but a uniformly chosen set of $`6600\ell`$ stars take one more Pauli multiplier $`1-\sum_i z_i+3t`$. This gives $6U$ Pauli sites. The four face rows have multipliers
~~~math
 1-t-\sum_{i=1}^{15} w_i+7(z_a+z_j),\qquad aj\in\{12,13,23,45\}
~~~
with 60 copies of each bit shuffled into the ordinary slots $`w_i`$.

Use the table R in [differences.py](differences.py) for the separate shuffles. Each entry $h=(k,l,r,n)$ gives $`n\ell`$ face sites with multiplier $`1-\sum_{i=1}^k w_i+l s+r t'`$. Draw both switches uniformly with replacement. Shuffle $`D_h=\lceil kn/M\rceil`$ copies of every bit, fill the $`kn\ell`$ slots and ignore the unused entries.

The last $`357257404\ell`$ face sites have multiplier
~~~math
 1-w_1-w_2-\sum_{i=1}^{K} \sigma_i (z_i'-t_i'),\qquad K=150.
~~~
Draw $`w_1,w_2`$ uniformly from the mask and each pair $`(t_i',z_i')`$ uniformly from the $5m$ center–leaf positions. Use independent uniform signs $`\sigma_i`$. All these draws use replacement. The shuffles, the omitted set and all random choices for individual rows are independent. Each pair reads the bits at its positions after the leaf shuffle. The total number of face sites is $8U$. Every multiplier is affine, equals one at zero and has bounded range independent of $`\ell`$.

## 2. A single statistic

Condition on the mask and on the leaf shuffle. Let $u$ be the fraction of the $5m$ pairs that disagree. Each signed difference has probabilities $u/2,1-u,u/2$ for the values $-1,0,1$. Let $`p_h(u)`$ denote the probability that the sum of $K$ independent such steps is $h$. Each of the new multipliers vanishes with probability
~~~math
 P(u)=2xy\, p_0(u)+(x^2+y^2)p_1(u).
~~~
Exactly one marked ordinary slot calls for zero. Otherwise we need $1$ or $-1$, which have equal probabilities. Their conditional expected contribution to the cost is $`\exp(mC(u))`$, where
~~~math
 C(u)=\rho\ln(1-cP(u)),\qquad \rho=357257404/M .
~~~
Primes on $P$ and $C$ denote derivatives in $u$ at fixed $x$.

**Curvature.** For $0<u<1$,
~~~math
 u(1-u)C''(u)\le \tfrac12 . \tag{1}
~~~
To see this, let $`Y=1-\cos t`$ for uniform $t$ on $`[0,2\pi]`$. Extracting a Fourier coefficient gives
~~~math
 P(u)=\mathbb E[(1-(x^2+y^2)Y)(1-uY)^K].
~~~
Since $K$ is even, only $`Y\ge1`$ can contribute positively to $-P''$. On this range the first factor after negation is at most $Y/2$ and
~~~math
 (K-1)u(1-u)|1-uY|^{K-2}\le 1/2 .
~~~
For $`u\le 2/3`$ use $`|1-uY|\le1-u`$ and maximize at $u=1/K$, giving $`(1-1/K)^K<1/2`$. For $`u\ge 2/3`$ put $`v=(2u-1)^2`$. The expression is at most $`(K-1)(1-v)v^{K/2-1}/4`$, with maximum below $1/2$ at $v=1-2/K$. Since $`\mathbb E Y^3=5/2`$, we get $`-u(1-u)P''(u)\le 5K/8`$. The squared derivative term in the second derivative of the logarithm is nonpositive. Hence
~~~math
 u(1-u)C''(u)\le\frac{5K\rho c}{8(1-c)}<\tfrac12 ,
~~~
as the program checks.

## 3. Removing the dependence on the shuffle

Write $`D(u\Vert v)`$ for the relative entropy in nats of Bernoulli variables of means $u,v$. Its second derivative in $u$ is $1/(u(1-u))$. For any $0<r<1$, (1) gives
~~~math
 C(u)\le C(r)+C'(r)(u-r)+\tfrac12 D(u\Vert r).
 \tag{2}
~~~
This follows by taking the tangent at $r$ after subtracting half the relative entropy. The bound extends to both endpoints.

Use [the shuffle bound](REGULAR.md#2-the-effect-of-a-shuffle) with weights $`V,T,W_h>0`$ for the leaves, the sixty ordinary slots per star and each separate shuffle. Replace the uniform omission set by independent omissions of probability $`\theta=6600/M`$, at polynomial cost. For clarity, write
~~~math
 p_W=\frac{Wx}{y+Wx},\quad J(W)=\ln(y+Wx)-x\ln W,\quad B_{a,i}(p)=\binom ai p^i(1-p)^{a-i}.
~~~
The leaves now have mean $`p_V`$. For center $t$ and leaf pattern $z$ put $i=|z|$ and $`d=\#\{a:z_a\ne t\}`$. The sixth Pauli row hits exactly at $d=1$ if it was kept. Define
~~~math
 \begin{aligned}
 S&=\exp(C'(r)/5),\qquad e=(1-q)(1-\theta),\\[2pt]
 g_t(z)&=p_V^i(1-p_V)^{5-i}(qS)^d(1-e{\bf1}_{d=1})\\[1pt]
 &\qquad \times \prod_{aj\in E}\left(1-cB_{15,1-t+7(z_a+z_j)}(p_T)\right),\\[2pt]
 Z_t&=\sum_z g_t(z),\qquad \pi_t(z)=g_t(z)/Z_t,\quad E=\{12,13,23,45\}.
 \end{aligned}
~~~
The product of the factors $`S^d`$ over the stars is $`\exp(mC'(r)u)`$. This accounts for the linear term of (2). Under the product law of the $`\pi_t`$, let $`\mu`$ be the mean fraction of pairs that disagree,
~~~math
 \mu=\tfrac15\big(y\,\mathbb E_{\pi_0} d+x\,\mathbb E_{\pi_1}d\big).
~~~
Each star contributes an independent value in $[0,1]$ to the average $u$. For any real $a$, convexity on this interval and AM–GM give
~~~math
 \mathbb E\exp(amu)\le(1-\mu+\mu\exp(a))^m .
~~~
Minimizing the exponential bound on the mass of any value $u$ gives $`\Pr(u)\le\exp(-mD(u\Vert\mu))`$. There are at most $5m+1$ possible values. Finally,
~~~math
 \max_{0\le u\le1}\big(\tfrac12D(u\Vert r)-D(u\Vert\mu)\big)
 =\tfrac12\ln\left(\frac{\mu^2}{r}+\frac{(1-\mu)^2}{1-r}\right).
~~~
Indeed the difference from the maximum is half the relative entropy to the probability vector proportional to the two summands. Thus the entire contribution of the new rows, after including $`S^d`$ in the stars, is bounded by $`(5m+1)\exp(mG)`$ with
~~~math
 G=C(r)-rC'(r)+\tfrac12\ln\left(1+\frac{(\mu-r)^2}{r(1-r)}\right).
~~~

## 4. Final inequality

For $h=(k,l,r',n)$ in R write $`B_j=B_{k,j}(p_{W_h})`$ and $`P_h=y^2B_1+xy(B_{1+l}+B_{1+r'})+x^2B_{1+l+r'}`$. Counting masks by binary entropy $`H(x)=-x\ln x-y\ln y`$, the expected cost on this layer is at most $`\operatorname{poly}(m)\exp(mL)`$ with
~~~math
 \begin{aligned}
 L={}&H(x)+y\ln Z_0+x\ln Z_1+5J(V)+60J(T)+G\\[2pt]
 &+\sum_{h=(k,l,r',n)}\left[D_hJ(W_h)+(n/M)\ln(1-cP_h)\right].
 \end{aligned}
~~~
The weights and the reference value $r$ only affect this upper estimate. We may choose them separately on every interval of $x$.

For $`x\ge0.9999`$, keep only the rows $(24,9,14,83183390)$ with shuffle weight one. Marking all 26 slots fixes a site. This gives a layer exponent at most $`H(0.9999)-(83183390/M)c(0.9999)^{26}<-0.00005`$.

For $`x\in[10^{-6},0.9999]`$ both verifiers bisect into intervals $I$ of midpoint $z$ and radius $a$, choosing positive rational $`V,T,W_h`$ and a rational $0<r<1$ on each interval. They certify $`L<-10^{-9}x`$ by outward rounding.

* [differences.py](differences.py) groups the leaves by their counts in the triangle and in the pair. It conditions on the binomial number of nonzero walk steps and checks $`L(z)+a|L'(z)|+\tfrac12a^2\sup_I |L''|<-10^{-9}\max I`$ on 2,034 intervals.
* [differences_der.py](differences_der.py) enumerates all 64 assignments to the center and leaves. It extracts both walk probabilities by a discrete Fourier sum modulo $K+2$. A walk of length $K$ cannot attain another integer congruent to zero or one modulo $K+2$. The program checks $`L(z)+a\sup_I|L'|<-10^{-9}\max I`$ on 10,485 intervals.

Derivatives of $L$ are taken in $x$. The values and first derivatives agree within $`10^{-28}`$ at fifteen test points. Summing over the layers with $`f_P,f_F`$ fixed Pauli and face sites gives
~~~math
 \mathbb E\sum_{|v|\ge 1000\ell}2^{-b f_P(v)-(b-0.36750482)f_F(v)}
 \le\operatorname{poly}(m)\exp(-10^{-15}m).
~~~
The [mask recursion](README.md#3-the-boolean-recursion) gives the strict bound.
