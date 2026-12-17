# A count with general directions and overlapping masks

We obtain **$c_T<0.394553642332$**. The improvement comes from changing which controls we prepare and counting exactly which triples we can still group. The parameters $r=1.31453608$, $q=1.31506699$ and $\lambda=19999/20000$ are those of [Section 37](CONTROLS.md).

## 1. An example in product 2

Read the right word in [product 2](pairs730.json). If its label is $z=(u,v)$, write $D_z$ for the direction of the correction on the left. The first entry in the list of changes in [the certificate](mixed_masks.json) uses
~~~math
         d=(2,3),\qquad f=-64(2,23).
~~~
A mask is a set of sites required to carry the letter $A$. Use list 56, with lists numbered from zero. Its first two masks are
~~~math
       \{7,8,10,11,25\}\quad\text{and}\quad\{1,5,6,22,23\}.
~~~
There are seven masks of size five and 28 of size six. If a word meets $j$ of the 35 masks, change the direction to
~~~math
               D_z+64j(2u+23v)(2,3).
~~~
Take $z=(64,0)$. Here $D_z=(-16384,-24576)$. A word meeting exactly one mask needs **no** correction since
~~~math
           (-16384,-24576)+8192(2,3)=(0,0).
~~~
There are 14 letters other than $A$. The mask histogram gives 564342 choices of their positions with exactly one hit. For label $(64,0)$ the number of minus signs must be 3 modulo 4. Consequently this change removes a control on
~~~math
       564342\left(\binom{14}{3}+\binom{14}{7}+\binom{14}{11}\right)
       =564342\cdot4160=2347662720
~~~
words of this label alone. A second hit makes the direction nonzero again.

For each mask $E$ add $H(d)\otimes H_E(f)$. On a pair of words with labels $t,z$, the added coefficient is $(d\cdot t)(f\cdot z)$ if the right word meets $E$, and zero otherwise. Summing these additions cancels the shift exactly. Thus we keep every coefficient in the table of literal words. This argument holds for **any** real direction $d$.

The two directions in this example both need general controls. With the prices of [Section 37.3](CONTROLS.md#3-prices-and-verification), the cost of the 35 added products is at most
~~~math
             \widetilde Q_{25}(7Q_{20}+28Q_{19}).
~~~
Deleting the sites in any one mask leaves alternating signs. We check this for each mask, independently of its size. In general, charge $P_k$ for an axis or diagonal and $Q_k$ for a general direction on $k$ sites, rounding the latter up to $\widetilde Q_{25}$ when $k=25$.

## 2. Which triples are still available?

Fix the first 24 letters and consider all three choices at site 25. We group the three corrections when their directions lie on one line, subject to the exclusions of [Section 37](CONTROLS.md#2-removing-controls-on-a-specified-set-of-words). In particular, no completion may meet a new mask.

A mask hits some completion if and only if the $A$ completion meets it. Delete position 25 from every mask that contains it. Let $N_{h,j}$ count sets of $h$ positions on the prefix occupied by letters other than $A$ that avoid exactly $j$ of the shortened masks. The number of position sets that pass the mask test is
~~~math
     N_{h,0}=\binom{24}h-\sum_{j\ge1}N_{h,j}.
~~~
Each affected prefix is excluded once, even if several masks apply. For the same 35 masks and $h=14$, summing the separate exclusions would remove 282744 sets. Only 274729 sets meet at least one mask. We keep all $\binom{24}{14}-274729=1686527$ sets for the remaining tests. The same count applies to the 44 masks of [Section 32](MASKS23.md).

For the cost of the changed directions use the analogous histogram on **25** sites with the original masks. A word meeting $j$ masks is charged for just one direction, $D_z-j(f\cdot z)d$. The price is zero when that vector vanishes. The number of sign choices for a given label depends only on $h$. Multiply each histogram entry by that count. The [histogram recursion](verify_prefix.py) tracks the masks still possible after each letter and works without a common mask size.

## 3. Certificate

Use [mixed_masks.json](mixed_masks.json) **in place of** the lists and tests from Section 37. It contains 80 mask lists, 532 changes to the control lists and nine stages of multiplier tests. The indexing and coefficient scales are unchanged. Of the 532 changes, 177 use a direction $d$ off the axes and diagonals, and 76 use more than one mask size. The counts can overlap.

As before, if a reserved child retains the original correction or a choice in Section 33 can change the whole direction, keep that term intact and charge the new shift separately. Section 37 explains the rounding within products and the factor $\lambda$ on the discounts for triples. The two control lists contribute a total deduction of $15546686596278250044688$ across the 730 products before weighting them. Outside the products, the additional saving from grouping the corrections is
~~~math
    \lambda\frac{2609365336359299912232265500000000}{10^{17}} .
~~~

The [multiplier tests](QUADRATIC.md) certify a saving of at least $2670622900$ in units of $3^{48}/10^{12}$. If the saving were smaller, the final test would force it above $2670644088$ in the same units. In units of $3^{48}$ the complete calculation gives the following bounds.

| Quantity | Bound |
| --- | ---: |
| Initial price after both projections | $\le 0.80177344274579$ |
| Saving outside the products | $\ge 0.00019602901846$ |
| Saving from the product inequalities | $\ge 0.00267062290000$ |
| Remaining price | $\le 0.79890679082733$ |

Put $x=2^{c_T}$ and $s=\max(x,r)$. Using exact fractions throughout gives
~~~math
 \frac{x^{194}}{s^2}\le B=
    \frac{1421988277871453547385995025163317189338954082153}{22314115516810000000000000}.
~~~
The cases $s=x$ and $s=r$ give
~~~math
 c_T\le\max\left\{\frac{\log_2 B}{192},\frac{\log_2(Br^2)}{194}\right\}
 <0.394553642332.
~~~

The [checker](verify_mixed_masks.py) verifies the changes, the multiplier tests and the two logarithmic inequalities.

~~~sh
python3 -u scripts/run_capped.py --gib 1 --floor 10 attacks/auto-S47962-cat-contraction/verify_mixed_masks.py
~~~
