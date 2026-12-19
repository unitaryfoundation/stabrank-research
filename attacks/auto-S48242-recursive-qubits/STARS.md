# Five pairs and a shared switch

We prove

~~~math
 c_T\le c_{\rm sym}<0.38685
~~~

using [the 40-pair face-state bound](FORTY.md#1-the-40-pair-pattern) $`c_F<p_F=0.367514723`$ and [the interpolation and recursion in Sections 2 and 3](README.md#2-a-product-over-inverse-images). The key step is to use a bit twice, first as the common endpoint of five pairs and then as the switch in a sixth row.

## Reproduction

Run both commands at the repository root. Each uses less than 100 MiB. The first includes the 40-pair checks.

~~~sh
uv run --with python-flint==0.9.0 python attacks/auto-S48242-recursive-qubits/stars.py
uv run --with python-flint==0.9.0 python attacks/auto-S48242-recursive-qubits/star_derivative.py
~~~

## 1. The rows

Let $`M=10^9`$, $`m=M\ell`$ and $`U=(M-1100)\ell`$ for a positive integer $`\ell`$. For a mask $y$ on $m$ bits make $m$ stars. Uniformly shuffle one copy of each bit into the centers. Independently shuffle five copies of each bit into the five leaf positions per star. A bit may occur more than once in a star.

If a star has center $t$ and leaves $`z_1,\ldots,z_5`$, take the five Pauli multipliers

~~~math
 1-t-z_i,\qquad i=1,\ldots,5.
~~~

For a star of type $j>0$ also take the Pauli multiplier

~~~math
 1-\sum_{i=1}^{5}z_i+(j-1)t .
~~~

The counts are as follows.

| Type | Stars divided by $`\ell`$ |
| --- | ---: |
| 0 | 6,600 |
| 3 | 119,268,685 |
| 4 | 832,821,918 |
| 5 | 47,902,797 |

These add up to $m$ stars and $6U$ Pauli rows. If the center is zero and exactly one leaf is marked, both that leaf's pair and the extra row vanish. If the center is one, the extra row can still vanish when most leaves are marked. For instance a type-four star with four marked leaves fixes one pair and the extra site.

For each triple $(k,j,n)$ in the list $R$ of [stars.py](stars.py) take $`n\ell`$ face rows. Draw $k$ independent uniform bit indices with replacement. The multiplier is one minus the sum of their bits. If $j>0$, add $(j-1)t$ using one further independent uniform bit index. All these draws are independent of the stars. There are $8U$ such rows.

## 2. One variable suffices

Use $b=0.38685$, $`q=2^{-b}`$ and $`c=1-2^{p_F-b}`$. Write $x=|y|/m$, $a=1-x$, $`H(x)=-x\ln x-a\ln a`$. In a face row let $`B_{ki}=\binom ki x^i a^{k-i}`$. The probability of a zero multiplier is

~~~math
 A_{kj}=\begin{cases}
 B_{k1},&j=0,\\[2pt]
 aB_{k1}+xB_{kj},&j>0.
 \end{cases}
~~~

Give a center the weights $a,Vx$ and a leaf the weights $a,Wx$ for zero and one respectively, with $V,W>0$. If $i$ leaves are marked, the five pairs fix $i$ sites at a zero center and $5-i$ at a marked center. Let

~~~math
 h_j(t,i)=\mathbf 1\{j>0,\ i=1+(j-1)t\}.
~~~

Write $`s_j\ell`$ for the type counts. Including the extra site gives the star polynomial

~~~math
 S_j=\sum_{t=0}^1\sum_{i=0}^5
 \binom5i a^{6-i-t}(Vx)^t(Wx)^i
 q^{i+(5-2i)t+h_j(t,i)} .
~~~

On the layer of weight $xm$, all center sequences with $xm$ marks are equally likely. Independently, all leaf sequences with $5xm$ marks are equally likely. Their joint total weight is at least $`V^{xm}W^{5xm}/((m+1)(5m+1))`$ by the binomial mode bound. Sum the nonnegative weighted costs over all patterns and divide by this lower bound. Including at most $`\exp(mH(x))`$ masks, the contribution of the layer to the expected cost is at most $`\operatorname{poly}(m)\exp(mL)`$ for

~~~math
 L=H(x)-x\ln V-5x\ln W+\frac1M\sum_j s_j\ln S_j
   +\frac1M\sum_{(k,j,n)\in R}n\ln(1-c A_{kj}).
~~~

Because both shuffles use the full mask, there is no second density to optimize. The tilts may be chosen separately at every $x$.

## 3. Certification

For $`x\ge0.999`$, at most $6(1-x)m$ stars have a zero in any slot. Every all-one type-five star fixes its extra site. Even ignoring all other savings, the log cost per bit is at most

~~~math
 H(0.999)+(s_5/M-0.006)\ln q<-0.003.
~~~

For $`10^{-6}\le x\le0.999`$ both scripts certify $`L<-10^{-7}x`$. They bisect the interval and choose positive rational tilts at each midpoint. On each accepted interval $I$ of midpoint $z$ and radius $r$ the tilts are held fixed throughout. [stars.py](stars.py) checks

~~~math
 L(z)+r|L'(z)|+\tfrac12r^2\sup_I|L''|<-10^{-7}\max I
~~~

on 670 intervals using enclosures of the first three Taylor coefficients. [star_derivative.py](star_derivative.py) reconstructs each star polynomial by enumerating the 64 assignments and checks $`L(z)+r\sup_I|L'|<-10^{-7}\max I`$ on 7,851 intervals. Both use the same row counts, trial tilt routine and Arb arithmetic. Floating-point proposals need only pass the interval tests.

Summing over the layers gives

~~~math
 \mathbb E\sum_{|y|\ge1000\ell}
 q^{f_P(y)}(1-c)^{f_F(y)}
 \le \operatorname{poly}(m)\exp(-10^{-13}m).
~~~

Here $`f_P`$ and $`f_F`$ count the fixed sites of the two types. All multipliers are affine, equal one at the origin and take values in a fixed finite set. The layer averages for a Taylor coefficient of order at most $U$ are polynomial in the weight of degree at most $U$. There are $`m-1000\ell+1>U`$ retained layers. Interpolating at zero and using [the spanning argument](SIGNED.md) proves the strict exponent above.
