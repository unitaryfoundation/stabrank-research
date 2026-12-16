# Paying less for the same control terms

The new exact exponent in this draft is **$c_T<0.394555465554$**. Use the two endpoint projections of [Section 27](OPEN.md) and all the prefix corrections of [Section 30](PREFIX.md). We change the coefficients in 327 of the 730 product expansions. The first change leaves every literal coefficient alone. The second one changes some zeros, so we recount them.

## 1. An example that preserves every cancellation

In product 7 of [the table](pairs730.json), take the integer labels $w,t$ of two 25-site words, as in [Section 30](PREFIX.md). Write $H(f)$ for the correction with multiplier $f\cdot w$ on the first word. The direction $f$ is a real pair. The multiplier is measured relative to the original coefficient of the word, with a common scale for the product. A direction on an axis or a diagonal needs only a stabilizer control. Other nonzero directions use a general one-qubit control.

The expansion contains $H(f)\otimes H(g)$ and, for each second word, a correction on the first with direction $R_t$. Here
~~~math
 f=(-48,-48),\qquad g=(0,160).
~~~
Change $g$ to $g'=(80,0)$ and put $R'_t=R_t-f((g'-g)\cdot t)$. This preserves the coefficient on **every** pair of words since
~~~math
 (f\cdot w)(g'\cdot t)+R'_t\cdot w
 = (f\cdot w)(g\cdot t)+R_t\cdot w.
~~~
Both $g$ and $g'$ lie on axes, so the joint term keeps the same price. The saving comes from the individual corrections $R_t$.

For example, take $t=(0,-16)$. The retained multiplier on that label is 1024 and the extra direction in row 7 is $(-73728,0)$. Hence
~~~math
 \begin{aligned}
 R_t&=1024 f+(-73728,0)=(-122880,-49152),\\[2pt]
 R'_t&=R_t-2560 f=(0,73728).
 \end{aligned}
~~~
The new direction lies on an axis. A word of this label has 18 letters other than $A$. The number of negative signs is 2 modulo 4. So this one change replaces a general control by a stabilizer control on
~~~math
 \binom{25}{18}\sum_{i\equiv2\bmod 4}\binom{18}i=31503155200
~~~
words. The same count over all 98 labels gives the following changes.

| Original control | New control | Second words |
| --- | --- | ---: |
| General | Stabilizer | 95,123,922,560 |
| Stabilizer | Absent | 112,451,703,040 |
| Absent | Stabilizer | 116,285,762,560 |

Use $q=1.31506699$ from Section 29.1 and $r=1.3145375$. Write $x=2^{c_T}$. We may assume $x\ge r$ because $\log_2 r<0.394555465554$. Put $h=q(1-1/r)$ and use the Section 29 convention of rounding the discount down,
~~~math
 P=P_{25},\qquad \Delta=10^{-8}\lfloor10^8 hP_{24}\rfloor,\qquad Q=qP-\Delta.
~~~
Price an absent, stabilizer or general control at $0,P,Q$, respectively. The net saving on product 7 is
~~~math
 95123922560(Q-P)-3834059520P
 =\frac{3028079812671550562585439}{6250}.
~~~
This reduces the joint price for one product inequality. The final saving depends on how the inequalities are combined.

## 2. Changing both controls

The starting point is [Section 14.2](README.md#142-which-alternatives-are-paired) with the trimming and child terms of [PRICES.md](PRICES.md). We spell out what stays fixed. Write $r_w,s_t$ for the retained multipliers on labels $w,t$ after trimming and $D_w,E_t$ for the two direction tables. Put
~~~math
 \begin{aligned}
 M&=fg^{\mathsf T}, \qquad L_w=r_w g+D_w,\qquad R_t=s_t f+E_t,\\[2pt]
 Y_{wt}&=r_ws_t-D_w\cdot t-E_t\cdot w.
 \end{aligned}
~~~
After factoring out the two original word coefficients and the common scale, the coefficient is
~~~math
             w^{\mathsf T}M t+L_w\cdot t+R_t\cdot w+Y_{wt}.
~~~
At a label $w$ used as a child by a later product, set aside $L_w\cdot t+Y_{wt}$ as a single state on the right path. That state keeps its original price variable. For the rest of this calculation set $L_w=0$ and $Y_{wt}=0$ there. Any new term at such a label is paid for separately. This allows the child to be used unchanged in later products.

Choose two real matrices $U,V$ of size two by two and set
~~~math
 M'=M+U+V,\quad L'_w=L_w-U^{\mathsf T}w,\quad R'_t=R_t-Vt.
~~~
The extra bilinear terms cancel. We require $M'$ to have rank at most one. A factorization $M'=ab^{\mathsf T}$ implements it by $H(a)\otimes H(b)$, so its price is at most the product of the two control prices. Rescaling either direction by a nonzero real number has no effect on its price. This check needs only the determinant and any nonzero row and column. A zero matrix costs zero. In Section 1 we took $U=0$, $V=f(g'-g)^{\mathsf T}$.

This change works even after every prefix correction. Each prefix term and the coefficient it subtracts can be left in place.

## 3. When the literal coefficients also change

We may add further directions $a_w,b_t$ to $L'_w,R'_t$, respectively, if we subtract
~~~math
                m_{wt}=a_w\cdot t+b_t\cdot w
~~~
from $Y_{wt}$. This allows a new cancellation and can lose an old one. For each fixed first word of label $w$, let $N_{wt}(u)$ count second words of label $t$ on which the prefix corrections subtract $u/8192$ from the original integer entry. All the mass is at zero when there is no prefix correction. This includes every reserved label.

Use the same prefixes and masks as in [PREFIX.md](PREFIX.md). At each rule, a second word hitting $j$ masks with integer direction $d$ contributes to the bin $u=j e(d\cdot t)$, where $e$ is the signed greatest common divisor removed from that row of the literal table. Count those words by the suffix histogram, including the multiplicity of the prefix. Put untouched words in bin zero. Since the prefix classes are disjoint, the bins partition the $n_t$ second words. The change in the number of zeros is
~~~math
 \sum_{w,t} n_w\left[
   N_{wt}\big(8192(Y_{wt}-m_{wt})\big)-N_{wt}(8192Y_{wt})
 \right].
~~~
The factor $n_w$ counts first words. No independence assumption about the masks is needed. The prefix terms cost the same as before. To this net zero count add the old price of the control products and the individual controls minus their new price, with the same multiplicities. Round this **total** saving down to an integer for each product.

## 4. Certificate and final price

[balance.json](balance.json) contains four arrays. Product numbers start at 1 and list indices start at 0.

* A matrix record gives the product number, the four entries of $U$ in row order and then the four entries of $V$.
* Each of the 379 lists gives directions with entries $[x,y,c,d]$. The direction at label $(x,y)$ is $(c,d)$. Missing labels have zero direction.
* A record $[j,i,s,k,t]$ uses list $i$ times $s$ on the left and list $k$ times $t$ on the right in product $j$. A list index of $-1$ with multiplier zero gives an empty table.
* The last array gives the multiplier tests in the format of [QUADRATIC.md](QUADRATIC.md).

Absent changes are zero. The 142 matrix records and 304 pairs of lists overlap in 119 products. Subtract each resulting saving from the joint price in that product and recompute the bounds of [Section 25](QUADRATIC.md). The four stages raise 32, 53, 59 and 62 individual bounds. In units of $3^{48}/10^{12}$, assuming the product saving is below 2606270000 gives more than 2606275034 in the final test. Thus we may deduct 2606270000 units.

Take $B$ and the four mask lists of Section 29.4. At the new $r$, let $M_0$ be the weighted saving from those lists. The 30 other labels outside the products give $L=6406766382033655$. The new product saving replaces the one from Section 30. We obtain
~~~math
 \begin{aligned}
 x^{192}
 &\le B+P_{22}P_{24}/r^2-171370725760\,h P_{22}\\[2pt]
 &\quad -21749089984\,\Delta-M_0-L-2606270000\cdot 3^{48}/10^{12}\\[2pt]
 &=\frac{70493278606738880766013419349101045818629}{1105925656900000000}.
 \end{aligned}
~~~
The base-two logarithm of this price divided by 192 is between $0.394555465553$ and $0.394555465554$. The bound is unconditional. The search selected integer data. The proof checks the data with integer and rational arithmetic.

~~~sh
python3 -u scripts/run_capped.py --gib 1 --floor 10 attacks/auto-S47962-cat-contraction/verify_balance.py
~~~
