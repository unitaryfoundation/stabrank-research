# Matching 26 marks to 23

Under the same planar comparison as [the main proof](README.md), the fixed-error T exponent increases from $0.00868451234$ to
~~~math
 c=\frac{321298221413734557483}{36995929413928286500000}
   =0.00868469116747\ldots
~~~
The change is in the code used to bound the signed sum of swaps. The two independent reconstructions and the conditional law in [COUPLING.md](COUPLING.md) stay the same.

## 1. Why change the split?

Take $49m$ copies of $\mathrm{RM}(2,7)$, each of length 128 and dimension 29. Give every left block $D_L$ marks and every right block $D_R$ marks. We need the same total number of marks on both sides. We can do this with $D_R m$ left blocks and $D_L m$ right blocks whenever $D_L+D_R=49$.

| Quantity per $m$ | Previous code | This code |
|---|---:|---:|
| Left blocks × marks | 24 × 25 | 23 × 26 |
| Right blocks × marks | 25 × 24 | 26 × 23 |
| Matching edges | 600 | 598 |
| Retained bits | 5072 | 5076 |
| Dimension lower bound | 821 | 823 |

Match the marks uniformly across the two sides. Equate the two bits at the ends of each edge and remove both. Every edge costs two bits of length and at most one dimension. A word supported on the removed positions would have weight at most 26 in each block. The minimum distance is 32, so the removed bits are recoverable. The coordinatewise product of three lifted words has even weight in each block since its degree is at most six. Removing equal pairs preserves this parity. Thus the code satisfies the triple condition of [Section 7](README.md#7-the-matched-code).

The dimension bound alone cannot determine which split works better. The choice of marks changes how often a block is zero, and a zero block lets us send all its identity wires directly.

Use the following positions, numbered from 0 through 127 by the binary expansion of the evaluation point. The first line is the left set.
```
1 2 7 14 22 29 34 38 40 42 56 57 62 63 76 78 86 87 96 99 100 107 109 110 118 125
2 4 6 14 19 22 33 41 46 54 56 60 63 77 79 81 84 86 87 90 97 114 124
```

For example, among the weight-32 words the counts with zero, one and two marked ones are $(0,0,148)$ on the left and $(0,36,335)$ on the right. [verify.py](verify.py) obtains the full two distributions by enumerating all 28 nonconstant monomials and their linear combinations, then pairing each word with its complement.

## 2. The middle intervals

Set $N=598m$, $k=5076m$, $\rho=0.16194133$ and use the circle pair $(10619,36794)$ for $X$. The target in [ENTROPY.md](ENTROPY.md) becomes
~~~math
 T_0=\frac{\ln 2}{598}\,[823-5076(\rho+d)] .
~~~
Its proof counts blocks and marks separately. For the left lists, every term per block has coefficient $1/26$ per edge, and every right term has coefficient $1/23$. Use these denominators throughout (2)–(7), including the prefix cross-entropies. On each side use the local degree $D$ for the binomial law, the normalization of the distribution seen from an edge, and the fraction $D\beta$ spent on the dependence estimate in COUPLING.md. Each selected block now saves $(128-D)g_i$ in natural units.

For a fixed pair of marks in a right block the probability that they reach the same left block is $25/(N-1)$. There are $\binom{23}{2}$ such pairs per right block. The expected total number of exceptions is therefore bounded independently of $m$. As before we can ignore the choices at repeated neighbors at a cost of $o(1)$ per edge.

Use the 66 central rows of [split.json](split.json) for $0.669\le t\le 0.86$. The first field gives the upper endpoint in millionths. On the 63 rows of mode 1, take
~~~math
 |a-a_0|\le0.056,\qquad s_0-0.061\le s\le s_0+0.099
~~~
on the left, with the corresponding constraints on the right. Bound the marked-weight variance by $8.3$ throughout each tilt interval, checking it separately for each side and row. Keep the other coefficients in Section 6 of ENTROPY.md. On the 27 rows whose left endpoints belong to $[0.767,0.818]$, use the conditional label probabilities of COUPLING.md. The other rows use independent choices.

## 3. The tails

On each of the remaining intervals we can bound the whole sum with one polynomial comparison. Use the no-step or four-step charges $A_D,B_D$ of [Section 14](README.md#141-a-sequence-of-rectangles). Write $C_D(w,j)$ for the number of local words of weight $w$ with $j$ marked ones. With $q=2^{-\lambda}$ and $\epsilon_L=1,\epsilon_R=-1$ put
~~~math
 P_D(t)=A_D+B_D\sum_{w>0,j}C_D(w,j)\,q^{w-j}
                       (te^{\epsilon_D u})^j ,
~~~
where $\epsilon_D$ denotes the sign of that side and $u$ is the fourth field in the row divided by a billion. The exponential tilts cancel whenever the numbers of marked ones agree.

With $j$ marked ones on each side, the matching succeeds with probability $1/\binom{N}{j}$. Bound each coefficient by evaluating the two positive polynomials at $t$ and dividing their product by $t^{2j}$. Choose $t^2=j/(N-j)$, with endpoints understood by limits. Since $j$ is a mode for a binomial variable of mean $j$,
~~~math
 \binom Nj\, t^{2j}\ge (1+t^2)^N/(N+1).
~~~
Thus the charge of that class is at most $N+1$ times the $m$-th power of the left side below. It suffices to check
~~~math
 \frac{P_{26}(t)^{23}P_{23}(t)^{26}}{(1+t^2)^{598}}
       <\exp(598T_0).
~~~
For an interval with endpoints $a/b,c/d$, substitute $t=(a+cz)/(b+dz)$ and clear the denominator. Infinity uses $d=0$. The verifier checks every coefficient of the right side minus the left is strictly positive. One bisection suffices for the first interval. All 21 others pass directly.

## 4. From the code to T

The strict margins cover the whole range. The first moment and replication arguments of ENTROPY.md therefore give a triple code of length $k$ and dimension $\lfloor\rho k\rfloor$ with the required linear saving, for all sufficiently large $m$. The charge also bounds the trace sum exponentially as in Section 1 of that file.

For the triangle take $(b,y_b)$ from $(2963,11243)$. With $X=(x,y_x)$, Section 6 of the main proof gives
~~~math
 c=\frac{(1-b)\rho/2-2(1-xb-y_xy_b)}{3(1+b)}.
~~~
In particular $\chi_\delta(T^{\otimes n})\ge(1-\delta^2)2^{cn}$ for all $n\ge1$ and $0\le\delta<1$ under S47912.

Run [verify_split.py](verify_split.py) from the repository root with

```sh
uv run --with python-flint python -u scripts/run_capped.py --gib 1 --floor 10 attacks/auto-S47922-two-sided/verify_split.py
```

This checks the profiles, 507 exterior tests, 126 quadratic forms, the 23 pieces in the tails and the exact fraction for $c$. The entropy argument and the external planar comparison require separate review.
