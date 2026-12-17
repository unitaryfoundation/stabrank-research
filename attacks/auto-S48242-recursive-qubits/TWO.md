# A single tilt and two switches

We obtain $`c_T\le c_{\rm sym}<0.38678`$. The input is [the 40-pair bound](FORTY.md#1-the-40-pair-pattern) $`c_F<p_F=0.367514723`$. [Balanced interpolation](README.md#2-a-product-over-inverse-images) uses the six Pauli and eight face rays. We use the [five-leaf stars](STARS.md) with the same rule at every center. The new face rows can fix a site at as many as four different numbers of marked leaves.

## Reproduction

Run both commands from the repository root. The first also checks the face bound.

~~~sh
uv run --with python-flint==0.9.0 python attacks/auto-S48242-recursive-qubits/two_switches.py
uv run --with python-flint==0.9.0 python attacks/auto-S48242-recursive-qubits/two_derivative.py
~~~

## 1. The mask

Take a positive integer $`\ell`$ and put

~~~math
 M=10^9,\quad m=M\ell,\quad U=(M-1100)\ell,\quad \theta=6600/M.
~~~

Use each bit as the center of one star. Shuffle five copies of each bit uniformly among all $5m$ leaf slots. For a center $t$ and leaves $`z_i`$ take five Pauli rows with multipliers $`1-t-z_i`$. Also take the extra row

~~~math
 1-\sum_{i=1}^5 z_i+3t
~~~

except on a uniform subset of $`6600\ell`$ stars chosen independently of the shuffle. Thus we have $6U$ Pauli rows. The extra row fixes its site at one marked leaf when $t=0$ and at four marked leaves when $t=1$.

For each $(k,l,r,n)$ in the list $R$ of [two_switches.py](two_switches.py) use $`n\ell`$ face rows with multiplier

~~~math
 1-\sum_{i=1}^k z_i+l s+r t .
~~~

Draw each index independently and uniformly from all $m$ bits, with replacement and independently of the stars. These rows account for $8U$ sites. For example the entry $(32,11,19,405048384)$ fixes a site at 1, 12, 20 or 31 marks, according to the two switch bits.

All rows are affine, equal one at zero and take values in a fixed finite set. For a Taylor coefficient of total order at most $U$, the mean on masks of weight $h$ is a polynomial of degree at most $U$ in $h$. Indeed a squarefree monomial on $i$ bits has mean $`\binom hi/\binom mi`$. The $`m-1000\ell+1>U`$ layers from $`1000\ell`$ through $m$ recover the value at zero.

## 2. Bounding a layer

Let $b=0.38678$, $`q=2^{-b}`$, $`c=1-2^{p_F-b}`$ and $`e=(1-q)(1-\theta)`$. Write $x$ for the fraction of marked bits, $a=1-x$ and $`H(x)=-x\ln x-a\ln a`$. For $`B_{ki}=\binom ki x^i a^{k-i}`$ the probability that a face multiplier is zero is

~~~math
 P_{klr}=a^2 B_{k1}+xa(B_{k,1+l}+B_{k,1+r})+x^2 B_{k,1+l+r}.
~~~

To bound the expected cost, first omit every extra Pauli row independently with probability $`\theta`$. Conditioning on exactly $`6600\ell`$ omissions gives the required law. This event has probability at least $1/(m+1)$ by the binomial mode bound. Before conditioning, an extra row whose multiplier vanishes gives a mean cost factor $`\theta+(1-\theta)q=1-e`$.

Give unmarked and marked leaf slots weights $a$ and $v=Vx$ respectively, with $V>0$. Given $i$ marked leaves, a center zero fixes $i$ pairs and a center one fixes $5-i$. Including the extra row gives

~~~math
 Z_0=(a+qv)^5-5e qv a^4,\qquad
 Z_1=(qa+v)^5-5e qa v^4 .
~~~

There are exactly $ma$ zero centers and $mx$ one centers. The shuffle is uniform on leaf sequences with $5mx$ marks. Their total weight is at least $`V^{5mx}/(5m+1)`$ by the same mode bound. Sum over all sequences and divide by this lower bound. Including at most $`\exp(m H(x))`$ masks, the expected cost at this weight is at most $`\operatorname{poly}(m)\exp(m L)`$, where

~~~math
 L=H(x)+a\ln Z_0+x\ln Z_1-5x\ln V
   +\sum_{(k,l,r,n)\in R}\frac nM\ln(1-cP_{klr}).
~~~

## 3. Interval check

For $`x\ge0.9999`$ use just the face rows with $(k,l,r)=(13,6,6)$. All fifteen marks suffice. Their count is $`105933151\ell`$. Since $`\ln(1-u)\le-u`$, the log cost per bit on this layer is at most

~~~math
 H(0.9999)-\frac{105933151}{M}c(0.9999)^{15}<-0.0003 .
~~~

For $`10^{-6}\le x\le0.9999`$, both scripts give $`L<-10^{-8}x`$. Bisect the interval and, for each piece $I$ of midpoint $z$ and radius $h$, choose a positive rational tilt and keep it fixed. [two_switches.py](two_switches.py) uses a degree-two Taylor enclosure and checks

~~~math
 L(z)+h|L'(z)|+\tfrac12 h^2\sup_I|L''|<-10^{-8}\max I
~~~

on 453 intervals. [two_derivative.py](two_derivative.py) rebuilds the star polynomials by enumerating all 64 assignments, sums over the four switch outcomes for every face type and checks $`L(z)+h\sup_I|L'|<-10^{-8}\max I`$ on 3,572 intervals. Both use the same table, proposal routine and Arb arithmetic. Only the proposals use ordinary floating point.

For fixed counts $`f_P,f_F`$ of Pauli and face sites, the relative cost is $`q^{f_P}(1-c)^{f_F}`$. Summing these estimates over the layers gives

~~~math
 \mathbb E\sum_{|y|\ge1000\ell}q^{f_P(y)}(1-c)^{f_F(y)}
 \le \operatorname{poly}(m)\exp(-10^{-14}m).
~~~

This proves the strict upper exponent by [the Boolean recursion](README.md#3-the-boolean-recursion). Group the moving sites by register and multiplier value. The number of groups is bounded independently of $m$, so the constants in the submultiplicative estimates do not affect the exponent.
