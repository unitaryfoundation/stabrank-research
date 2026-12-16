# Corrections after fixing the first few letters

We obtain **$c_T<0.394555972143$**. This strengthens [Section 29](README.md#29-choosing-a-direction-for-each-mask). Most of the gain comes from cutting the cost of individual terms in the same 730 product expansions. We keep both endpoint projections.

## 1. A calculation with seven labels

Consider product 433 in [the list](pairs730.json), counting from one. Fix a word with integer label $(64,0)$ on its left path. On the right path we have a correction and a table of residual coefficients, one per word of length 25. Leave the correction alone. Divide the table by $-7247757312$ and write $Y(w)$ for its entries. Here and below $w$ is the integer label, 16 times the label of Section 13.2.

Focus on words whose first four letters are all $B$ or $K$. On each of these 16 prefixes subtract $15w_2$ from $Y(w)$, where $w_2$ is the second coordinate. We must add back the vector that we subtracted. Section 2 below gives a cost of $P_{21}=701408733$ for each prefix. These seven labels account for every change in the zero set.

| $w$ | $Y(w)$ | $15w_2$ | Letters other than $A$ | Change in zeros |
| --- | ---: | ---: | ---: | ---: |
| $(32,32)$ | 0 | 480 | 15 | −2,912,023,296 |
| $(-32,-32)$ | 0 | −480 | 15 | −2,866,875,648 |
| $(0,32)$ | 0 | 480 | 16 | −4,815,749,120 |
| $(-8,-8)$ | −120 | −120 | 19 | +7,098,599,424 |
| $(8,8)$ | 120 | 120 | 19 | +7,126,382,592 |
| $(-8,8)$ | 120 | 120 | 19 | +7,098,599,424 |
| $(-4,4)$ | 60 | 60 | 21 | +3,134,799,360 |

For example, a word of label $(8,8)$ has 19 letters other than $A$. Four positions are already prescribed. Choose 15 of the last 21, then choose signs at all 19. If $t$ signs are negative the argument is $(19-2t)\pi/4$. This gives
~~~math
 \binom{21}{15}\sum_{19-2t\equiv1\bmod8}\binom{19}{t}
      =54264\cdot131328=7126382592 .
~~~
The net saving on this one right-hand state is
~~~math
       24458380800-10594648064-16P_{21}=2641193008 .
~~~
This is a reduction in the estimate for a term inside one product inequality. It has yet to be multiplied by the left-word count and combined with the other inequalities.

## 2. The cost for a fixed prefix

Use the integer labels
~~~math
 w=8192\prod_{j=1}^{25} b_j,\qquad
 b_j\in\left\{1,\frac{1+i}2,\frac{1-i}2\right\}.
~~~
We identify a complex number with its pair of coordinates. The letter $A$ gives 1. The two other letters give the two signs, exchanging roles at alternate sites. This is the multiplier rule of [Section 8.3](README.md#83-which-coefficients-vanish) with the scale of Section 13.2.

Fix an actual prefix of length $p$ and let $E$ be a mask on the remaining $n=25-p$ sites. Suppose $\ell=n-|E|>0$ and the alternating signs still alternate after deleting $E$ on this suffix. For any real pair $d$ we can subtract
~~~math
    \mathbf 1_{\{\text{chosen prefix}\}}\,
    \mathbf 1_{\{E\subseteq Z\}}\, d\cdot w
~~~
from the residual, where $Z$ is the set of $A$ positions on the suffix. For $d\ne 0$ the cost is at most
~~~math
   \begin{cases}
   P_\ell &\text{on an axis or diagonal},\\[2pt]
   Q_\ell=q\big(P_\ell-(1-1/r)P_{\ell-1}\big) &\text{otherwise}.
   \end{cases}
~~~
Here $x=p(T)=2^{c_T}$, $r=1.3145381$, and $q=1.31506699$ comes from Section 29.1. We may suppose $x\ge r$.

**Proof.** Work in the expansion before the edge projections, with coefficients relative to the original product of weighted letters. Take the specified literal letters at the first $p$ sites. Their product is a single stabilizer up to scale. Pair the two orientations on the suffix only. Use $4A$ at each site of $E$, as in [Section 23](README.md#23-correcting-two-unused-labels). This enforces both indicators. If $g$ prefix letters differ from $A$ and $u$ of them have a minus sign, the missing multiplier is
~~~math
       \prod_{j\le p}b_j=2^{-g/2}\exp\big(i(g-2u)\pi/4\big).
~~~
Absorb it in the direction of the suffix correction, together with the common scale. A rotation by a multiple of $\pi/4$, reflection and a nonzero real scale all preserve the axis-or-diagonal test. Thus the two orientations have precisely the required dot product and the same type of control. Multiplying the residual table by a common nonzero real factor back at the end has the same property.

Use the free-input expansion from the prefix end of the suffix. We can tensor on the fixed prefix and apply all remaining edge bras after pairing. The designated end bit is at the far end of the suffix, so [the endpoint discount](OPEN.md#3-where-the-saving-comes-from) still applies to all general directions. This proves the price, including the case $E=\varnothing$ used in the example.

## 3. Counting words with several masks

A rule applies to each prefix of one type $(p,g,u\bmod 4)$. Start with one empty prefix. Unless a rule is taken, send the count at $(p,g,u)$ once to each of
~~~math
   (p+1,g,u),\quad(p+1,g+1,u),\quad(p+1,g+1,u+1\bmod4).
~~~
Stop splitting a prefix when a rule is taken. The covered sets of words for different prefixes are disjoint. The charge is per actual prefix, even if many of them have the same type.

A rule specifies a list of masks on the suffix and a single direction for that list. Let $F_{h,j}$ count sets of $h$ positions for the letters $B$ and $K$ on the suffix that avoid exactly $j$ of those masks. For a placement with $t$ negative signs use
~~~math
 w=8192\cdot2^{-(g+h)/2}\exp\big(i(g+h-2u-2t)\pi/4\big).
~~~
The net increase in zeros for this prefix is
~~~math
 \sum_{h,j,t}F_{h,j}\binom ht
  \big(\mathbf 1_{\{8192Y(w)=jD\cdot w\}}-\mathbf 1_{\{Y(w)=0\}}\big).
~~~
Here $Y$ is the residual divided by the signed greatest common divisor of its entries and $d=D/8192$ in that normalization. Choose the sign to make the first nonzero entry positive, ordering labels by the number of letters other than $A$ and then by the least possible number of positive signs. Thus the example uses $D=(0,122880)$. Subtract the cost of all masks, including any overlaps, and round down once per state.

For completeness, compute $F$ by reading the suffix from left to right. A mask stays active until a required site carries $B$ or $K$ (failure) or the last required site is $A$ (success). At a $B$ or $K$ step increment $h$. At an $A$ step increment $j$ by the number of newly successful masks. The verifier stores the count at $(h,j)$ in digit $h+(n+1)j$ in base $2^{n+1}$. There are at most $2^n$ subsets, so the additions do not carry. An empty mask always succeeds.

## 4. Where the savings enter

The four arrays in [prefix.json](prefix.json) are the mask lists, the rules, the assignments and the multiplier tests. A mask list gives its suffix length and decimal bit sets with bit 0 first. The entry $[-1,[0]]$ denotes the single empty mask at any length. A rule is $[p,g,u,i,D_1,D_2]$ with mask-list index $i$. An assignment is $[a,b,c,k]$ for the state with reference $(a,b,c)$ and rule-list index $k$. List indices start at zero. The first coordinate of a state reference is zero for an original 25-site state (a root) and otherwise gives the product row counting from one, as in [PRICES.md](PRICES.md). The last array has the format of [QUADRATIC.md](QUADRATIC.md).

Use the same 730 rows as in Section 29. The 6,115 assignments use 2,303 rule lists and 138 mask lists, counting the empty mask. Every saving is charged in exactly one place.

* On 352 of the 498 states used as factors, raise the starting lower bound on the saving $d_i$ to at least the value just proved. The product inequalities already contain $d_i$.
* The 5,733 children that never occur as factors have no such variable. Subtract their savings times their multiplicities from the joint cost $J$ of their own row. This affects 295 rows. Recompute the smaller-root bounds in [Equation (2)](QUADRATIC.md#1-a-sharper-inequality) with these reduced costs.
* The other 30 states are roots outside the products and outside the four lists of Section 29. Their weighted saving is $L=6406770437005255$.

The new multiplier tests have five auxiliary stages of sizes 32, 37, 40, 41 and 39. Write $S$ for the saving on roots used in the products, measured in units of $3^{48}/10^{12}$. Assuming $S<2552390000$, the last test gives $S>2552395119$. This proves $S\ge2552390000$. It replaces the estimate of Section 29.

Use $B,h,\Delta$ and the four lists from Section 29.4, all evaluated at the new $r$. Write $M$ for the weighted saving on those four lists. Then
~~~math
 \begin{aligned}
 x^{192}
 &\le B+P_{22}P_{24}/r^2-171370725760\,h P_{22}\\[2pt]
 &\quad -21749089984\,\Delta-M-L-2552390000\cdot 3^{48}/10^{12}\\[2pt]
 &=\frac{44061309820526501536722094863758042750947449}{691204166540644000000}.
 \end{aligned}
~~~
The base-two logarithm of the last fraction divided by 192 lies between $0.394555972142$ and $0.394555972143$. Since $\log_2 r<0.394555972142$, the result covers the other case $x<r$ as well.

~~~sh
python3 -u scripts/run_capped.py --gib 1 --floor 10 attacks/auto-S47962-cat-contraction/verify_prefix.py
~~~
