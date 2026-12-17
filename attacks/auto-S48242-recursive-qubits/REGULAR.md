# Fixing how often each mask bit is used

We obtain $`c_T\le c_{\rm sym}<0.386727`$. The [27-pair graph](TWENTY_SEVEN.md#1-counting-distinct-outputs) gives the same input $`c_F<p_F=0.36750482`$. We change how the face rows use the bits of the mask. In [the preceding calculation](LINKED.md) a bit could occur arbitrarily often among the ordinary slots. Now we shuffle a prescribed number of copies of each bit. We also fix the four pairs of leaves at each star.

## Reproduction

With Python 3.10 or later, run these commands from the repository root.

~~~sh
dir=attacks/auto-S48242-recursive-qubits
uv run --with python-flint==0.9.0 python -u scripts/run_capped.py --gib 1 --floor 10 "$dir/regular.py"
uv run --with python-flint==0.9.0 python -u scripts/run_capped.py --gib 1 --floor 10 "$dir/regular_der.py"
~~~

The first program includes the graph checks. Both mask programs use the same layout of 25 additional face row types, one routine for choosing rational weights and Arb ball arithmetic. One groups the leaf assignments by counts and the other enumerates all 64 assignments to the center and leaves.

## 1. Choosing the multipliers

Use [balanced interpolation](README.md#2-a-product-over-inverse-images) on the six Pauli and eight face rays. For each positive integer $`\ell`$ set
~~~math
 \begin{aligned}
 M&=10^9,\quad &m&=M\ell,\quad &U&=(M-1100)\ell,\\[2pt]
 b&=0.386727, &q&=2^{-b}, &c&=1-2^{p_F-b}.
 \end{aligned}
~~~
A site is fixed if its multiplier vanishes. Each multiplier equals one at the origin and is affine in the mask bits. The [Boolean recursion](README.md#3-the-boolean-recursion) needs more than $U$ layers. We use every weight from $`1000\ell`$ through $m$.

Use each of the $m$ bits once as a center $t$. Uniformly shuffle five copies of each bit into the $5m$ leaf slots. At a star with leaves $`z_1,\ldots,z_5`$ take the five Pauli multipliers $`1-t-z_i`$ and the extra multiplier $`1-\sum_i z_i+3t`$. Omit the extra multiplier on a uniformly random set of $`6600\ell`$ stars, independent of the shuffle. There are $6U$ Pauli rows.

For each of the four pairs
~~~math
 E=\{12,13,23,45\}
~~~
of leaf positions at a star use one face row. For pair $ad$ it has multiplier
~~~math
 1-t-\sum_{j=1}^{15} w_j+7(z_a+z_d).
~~~
The $`w_j`$ are ordinary slots. Fill all $60m$ of them by a uniform shuffle of 60 copies of each bit.

For each entry $h=(k,l,r,n)$ of the list R in [regular.py](regular.py) take $`n\ell`$ further face rows with multiplier
~~~math
 1-\sum_{j=1}^k w_j+l s+r t'.
~~~
Draw each switch $s,t'$ independently and uniformly from the mask, with replacement. For the ordinary slots of this entry set $`D_h=\lceil kn/M\rceil`$. Shuffle $`D_h`$ copies of each bit, fill the $`kn\ell`$ slots with the first entries of the shuffle and ignore the rest. All shuffles and all switch draws are independent of each other and of the omitted set. Positions may hold equal bits. There are $`4m+\ell\sum_h n=8U`$ face rows.

## 2. The effect of a shuffle

Fix the mask. Let $x$ be its fraction of ones and put $y=1-x$. A shuffle of $D$ copies per bit is uniform among bit strings with $Dmx$ ones, including the ignored slots. For $W>0$ put
~~~math
 p_W=\frac{Wx}{y+Wx},\qquad J(W)=\ln(y+Wx)-x\ln W .
~~~
We can bound the expectation of any nonnegative function on this shuffle by its expectation on independent bits of mean $`p_W`$, times
~~~math
 (Dm+1)\exp(DmJ(W)).
~~~
Indeed the original law is the independent law conditioned on the prescribed number of ones. Under mean $x$ this event has probability at least $1/(Dm+1)$ by the binomial mode bound. Under mean $`p_W`$ its probability is multiplied by $`\exp(-DmJ(W))`$. The same argument at $W=1$ allows independent omissions at rate $`\theta=6600/M`$ for a factor of $m+1$. All factors outside the exponent have polynomial product because the number of shuffles is constant.

## 3. Computing the cost

Take weights $V$ for the leaves, $T$ for the ordinary slots of the four rows per star and $`W_h`$ for each additional entry. Define
~~~math
 B_{kj}(p)=\binom kj p^j(1-p)^{k-j},\qquad e=(1-q)(1-\theta).
~~~
For center $t$ and leaf vector $z$ let $i=|z|$ and let $d$ be the number of leaves different from the center. The extra Pauli multiplier vanishes exactly when $d=1$. Once $z,t$ are fixed, the pair $aj$ needs $`1-t+7(z_a+z_j)`$ ones in its fifteen ordinary slots to fix the site. The cost on a star with this center under the independent law is
~~~math
 Z_t=\sum_{z\in\{0,1\}^5}p_V^i(1-p_V)^{5-i}
 q^d(1-e{\bf1}_{d=1})
 \prod_{aj\in E}\Big(1-c B_{15,1-t+7(z_a+z_j)}(p_T)\Big).
~~~
For an additional entry the hit probability is
~~~math
 P_h=y^2 B_{k1}(p_{W_h})+xy\big(B_{k,1+l}(p_{W_h})+B_{k,1+r}(p_{W_h})\big)
      +x^2B_{k,1+l+r}(p_{W_h}).
~~~

There are $my$ centers with bit zero, $mx$ with bit one and at most $`\exp(mH(x))`$ masks in the layer, where $`H(x)=-x\ln x-y\ln y`$. Under the independent law all contributions from separate stars and additional rows multiply. Section 2 therefore bounds the expected cost of the layer by $`\operatorname{poly}(m)\exp(mL)`$ for
~~~math
 \begin{aligned}
 L={}& H(x)+y\ln Z_0+x\ln Z_1+5J(V)+60J(T)\\[2pt]
 &+\sum_{h=(k,l,r,n)}
 \left[D_h J(W_h)+\frac nM\ln(1-cP_h)\right].
 \end{aligned}
~~~
The programs combine the $5J(V)$ term with $`Z_t`$ by using $Vx$ and $y$ as leaf weights and subtracting $`5x\ln V`$. The positive weights only enter the bound. We can choose them afresh on each interval of densities without changing the random construction.

## 4. Checking the sign

For $`x\ge0.9999`$ set all weights to one and retain only the cost of the $`166744562\ell`$ rows with $(k,l,r)=(13,6,6)$. All fifteen ones fix a site. Thus
~~~math
 L\le H(0.9999)-\frac{166744562}{M}c(0.9999)^{15}<-0.0002 .
~~~
On $`[10^{-6},0.9999]`$ each program certifies $`L<-10^{-9}x`$. The weights are positive rationals chosen at the midpoint $u$ of an interval $I$ of radius $a$ and held fixed on $I$. The Taylor enclosure in [regular.py](regular.py) checks
~~~math
 L(u)+a |L'(u)|+\tfrac12 a^2\sup_I |L''|<-10^{-9}\max I
~~~
on 864 intervals. The first derivative enclosure in [regular_der.py](regular_der.py) checks $`L(u)+a\sup_I|L'|<-10^{-9}\max I`$ on 7,954 intervals. The values and first derivatives returned by the two formulas agree to within $`10^{-28}`$ at fifteen test points. Only the interval enclosures enter the proof.

Write $`f_P,f_F`$ for the counts of fixed Pauli and face sites. Summing over layers gives
~~~math
 \mathbb E\sum_{|u|\ge1000\ell}
  2^{-b f_P(u)-(b-p_F)f_F(u)}
 \le\operatorname{poly}(m)\exp(-10^{-15}m).
~~~
The multipliers take a bounded number of values independent of $m$. The [recursion](README.md#3-the-boolean-recursion) proves the claimed strict exponent.
