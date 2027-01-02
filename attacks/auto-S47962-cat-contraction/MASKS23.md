# One correction for many controls on the 23-site path

Start from the bound in [Section 31](BALANCE.md). We get **$c_T<0.394555428721$** by changing only the corrections on the first path indexed by words of the second path. In particular, all the 25-site states in the product inequalities stay the same.

## 1. When one control disappears

Let $z$ and $w=(u,v)$ be the integer labels of the 23-site and 25-site words. They are 16 times the labels of [Section 13.2](README.md#132-a-23-site-block-followed-by-a-25-site-block). Write
~~~math
 (a,b)=32G(w/16).
~~~
The relative coefficient supplied by the correction on the first path for this second word is $(a,b)\cdot z/512$.

Choose a set $E$ of positions on the second path. If every position in $E$ carries $A$, change the first direction from $(a,b)$ to $(a+9u/4,b)$. For example, $w=(-128,0)$ has $(a,b)=(288,0)$. The new direction vanishes. We still owe the opposite of the change on every affected pair of words.

For an integer label $y$, let $H(1,0)$ denote the correction with relative coefficient $y_1$. Use the appropriate label scale and length on each path. Let $H_E(1,0)$ be the corresponding second correction with the alternating factors in $E$ replaced by $4A$. Subtract
~~~math
 \frac9{2048}\,H(1,0)\otimes H_E(1,0).
~~~
Its relative coefficient is $9z_1 u/2048$ on the affected words and zero on the others. This restores the original coefficient on every word. The subtraction costs $P_{23}P_{25-|E|}$ if the remaining signs alternate, by [Section 23.1](README.md#231-the-two-lists). The scalar costs nothing. Projection on the two endpoints keeps this price valid.

## 2. Applying several changes at once

Use the 44 masks listed in [verify_masks23.py](verify_masks23.py). Each set is written as an integer with the first site in the least significant bit. One has size seven and 43 have size eight. Each leaves alternating signs. The total price of the subtractions is
~~~math
 P_{23}(P_{18}+43P_{17})=681093305P_{23}.
~~~
A word meeting $j$ masks uses direction $(4a+9ju,4b)$ up to scale. For the example above, a second hit brings the control back. We count the hits on each word before taking the price.

Write $h$ for the number of letters other than $A$. The middle column counts sets of $h$ positions for which just one mask lies entirely among the $A$ positions.

| $h$ | One hit | Two or more hits |
| ---: | ---: | ---: |
| 11 | 534,059 | 14,884 |
| 12 | 280,495 | 2,073 |
| 13 | 110,650 | 129 |
| 15 | 6,664 | 0 |
| 16 | 884 | 0 |
| 17 | 61 | 0 |
| 18 | 1 | 0 |

These are the only values of $h$ at which a control changes class. Use the histogram in [Section 30](PREFIX.md) with no fixed prefix. For a fixed set of $h$ positions, a label $w$ of squared norm $2^{26-h}$ occurs $n_w/\binom{25}h$ times, where $n_w$ is its full multiplicity. For example, when $h=12$ there are 992 sign choices giving $w=(-128,0)$. When $h=11$ there are 496 each for $(-128,\pm128)$. Thus $992(534059+280495)=808037568$ controls disappear.

| Before | After | Number of words |
| --- | --- | ---: |
| Stabilizer | Absent | 808,037,568 |
| Absent | Stabilizer | 4,079,104 |
| Stabilizer | General | 527,121,152 |
| General | Stabilizer | 230,152,000 |

Use $r=1.3145375$, $q=1.31506699$ and assume $x=2^{c_T}\ge r$, as in Section 31. The 23-site prices are $0,P_{23}$ and $Q_{23}=q(P_{23}-(1-1/r)P_{22})$. The net reduction is
~~~math
 \begin{aligned}
 D&=(808037568-4079104-681093305)P_{23}\\[2pt]
   &\quad -(527121152-230152000)(Q_{23}-P_{23})\\[2pt]
  &=\frac{51341833102410150777801979657}{164317187500}.
 \end{aligned}
~~~
Subtract this from the Section 31 price. The result is
~~~math
 B_{32}=\frac{14098586610804485929091499921153499799361}{221185131380000000}.
~~~
The base-two logarithm of $B_{32}$ divided by 192 lies strictly between $0.394555428720$ and $0.394555428721$. If $x<r$, the exponent is already below $0.394555299$.

Run [verify_balance.py](verify_balance.py) for the starting price and the following command for the new count.

~~~sh
python3 -u scripts/run_capped.py --gib 1 --floor 10 attacks/auto-S47962-cat-contraction/verify_masks23.py
~~~
