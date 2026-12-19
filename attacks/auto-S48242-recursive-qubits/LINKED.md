# Sharing bits between Pauli and face sites

We obtain $`c_T\le c_{\rm sym}<0.386745`$. The [27-pair graph](TWENTY_SEVEN.md#1-counting-distinct-outputs) still supplies $`c_F<p_F=0.36750482`$. The change is in the interpolation masks. Four face sites now use bits that already control Pauli sites. Averaging over the leaves of a star accounts for the resulting dependence.

## Reproduction

From the repository root run

~~~sh
dir=attacks/auto-S48242-recursive-qubits
uv run --with python-flint==0.9.0 python -u scripts/run_capped.py --gib 1 --floor 10 "$dir/linked.py"
uv run --with python-flint==0.9.0 python -u scripts/run_capped.py --gib 1 --floor 10 "$dir/linked_der.py"
~~~

The first command includes the graph proof. Each mask calculation uses 25 additional face row types, 12 possible center and leaf counts, and intervals of bisection depth at most 47.

## 1. The rows

Use [balanced interpolation](README.md#2-a-product-over-inverse-images) with the six Pauli and eight face rays. Fix a positive integer $`\ell`$. Set

~~~math
 \begin{aligned}
 M&=10^9,\qquad &m&=M\ell,\quad &U&=(M-1100)\ell,\\[2pt]
 b&=0.386745, &q&=2^{-b}, &c&=1-2^{p_F-b}.
 \end{aligned}
~~~

The $m$ mask bits each serve once as the center of a star. Place five copies per bit into all $5m$ leaf positions by a uniform shuffle. A center $t$ with leaves $`z_1,\ldots,z_5`$ has five Pauli multipliers $`1-t-z_j`$ and one extra multiplier $`1-\sum_{j=1}^5 z_j+3t`$. Omit this last multiplier on a uniform subset of $`6600\ell`$ stars chosen independently of the shuffle. This gives $6U$ Pauli sites.

Give every star four face sites. Independently for each site select an unordered pair $a,d$ of distinct leaf positions uniformly among the ten pairs. Draw fifteen fresh indices independently and uniformly from all $m$ positions of the mask, with replacement, and let $`w_j`$ be their bits. The multiplier is

~~~math
 1-t-\sum_{j=1}^{15}w_j+7(z_a+z_d).
~~~

Two distinct leaf positions may hold copies of the same bit. Conditional on the mask and shuffle, the four choices are independent, even when the selected indices happen to coincide.

For each $(k,l,r,n)$ in the list R of [linked.py](linked.py) take another $`n\ell`$ face sites with multiplier

~~~math
 1-\sum_{j=1}^k w_j+l s+r t' .
~~~

Draw every index in these rows independently and uniformly from all $m$ mask positions with replacement, independently of all previous choices. There are $`4m+\ell\sum n=8U`$ face sites in total.

All multipliers are affine and equal one at the origin. Since $`m-1000\ell+1>U`$, the layers from $`1000\ell`$ through $m$ suffice for [the Boolean recursion](README.md#3-the-boolean-recursion).

## 2. Averaging one star

Fix a mask with marked fraction $x$, write $y=1-x$ and put

~~~math
 H(x)=-x\ln x-y\ln y,\qquad B_{kj}=\binom kj x^j y^{k-j}.
~~~

When the center is $t$ and $i$ of its leaves are marked, a face site on that star is fixed with probability

~~~math
 A_{ti}=\frac1{10}\sum_{h=0}^2
       \binom ih\binom{5-i}{2-h} B_{15,1-t+7h}.
~~~

Indeed $h$ is the number of marks in the chosen pair, leaving a prescribed count among the fifteen fresh indices. Write $`d_{0i}=i`$ and $`d_{1i}=5-i`$ for the number of fixed Pauli pairs. The extra Pauli site is fixed exactly when $`d_{ti}=1`$, if present. For the estimate omit the extra sites independently with probability $`\theta=6600/M`$. Conditioning on exactly $`6600\ell`$ omissions costs at most $m+1$ by the binomial mode bound. Put $`e=(1-q)(1-\theta)`$.

Give a marked leaf weight $Vx$ and an unmarked leaf weight $y$ for any $V>0$. Including the cost of the four face sites on the star gives

~~~math
 Z_t=\sum_{i=0}^5\binom5i (Vx)^i y^{5-i}q^{d_{ti}}
     \big(1-e\,{\bf1}_{d_{ti}=1}\big)(1-cA_{ti})^4 .
~~~

The other face sites have hit probabilities

~~~math
 P_{klr}=y^2 B_{k1}+xy(B_{k,1+l}+B_{k,1+r})+x^2B_{k,1+l+r}.
~~~

The shuffle is uniform on leaf patterns with $5mx$ marks. Their total weight is at least $`V^{5mx}/(5m+1)`$ by the same binomial bound. Extend the numerator to all patterns and divide by this lower bound. There are $my,mx$ centers of the two kinds and at most $`\exp(mH(x))`$ masks on this layer. Its expected cost is therefore at most $`\operatorname{poly}(m)\exp(mL)`$ for

~~~math
 L=H(x)+y\ln Z_0+x\ln Z_1-5x\ln V
   +\sum_{k,l,r,n}\frac nM\ln(1-cP_{klr}).
~~~

## 3. Checking the sign

For $`x\ge0.9999`$ keep only the $`170912366\ell`$ independent rows with $(k,l,r)=(13,6,6)$. All fifteen marks fix the site. The log cost per bit is at most

~~~math
 H(0.9999)-\frac{170912366}{M}c(0.9999)^{15}<-0.0002 .
~~~

On $`10^{-6}\le x\le0.9999`$ both programs verify $`L<-10^{-9}x`$. Each bisects the interval. On a piece $I$ with midpoint $z$ and radius $h$, a positive rational tilt is chosen at $z$ and held fixed over $I$. The Taylor check in [linked.py](linked.py) verifies

~~~math
 L(z)+h|L'(z)|+\tfrac12h^2\sup_I|L''|<-10^{-9}\max I
~~~

on 916 pieces. The second program [linked_der.py](linked_der.py) enumerates the 64 assignments and the ten leaf pairs. It checks $`L(z)+h\sup_I|L'|<-10^{-9}\max I`$ on 9,104 pieces. Both use the same row counts, tilt proposal routine and Arb ball arithmetic. The enclosures use rational inputs. The programs also compare values and first derivatives at fifteen densities.

Summing over the retained layers gives

~~~math
 \mathbb E\sum_{|u|\ge1000\ell}2^{-b f_P(u)-(b-p_F)f_F(u)}
 \le\operatorname{poly}(m)\exp(-10^{-15}m).
~~~

Here $`f_P,f_F`$ count fixed Pauli and face sites. Applying [the recursion](README.md#3-the-boolean-recursion) proves the strict upper exponent. The number of distinct multiplier values is bounded independently of $m$.
