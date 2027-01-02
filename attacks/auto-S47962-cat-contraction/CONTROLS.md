# Grouping corrections with a common direction

We obtain **$c_T<0.394553725728$**. The three completions of a word can share a correction on the other path. Factoring out that correction leaves one six-qubit state, the same one priced in [Section 35](OFFSETS.md).

## 1. Three words with the same correction

Use the integer labels and directions of [Section 32](MASKS23.md). Suppose a prefix of length 24 has label $(4,0)$ upon completion by $A$. The three possible last letters give the following entries in the table $G$ of [Section 13.2](README.md#132-a-23-site-block-followed-by-a-25-site-block), evaluated by the function **rule32**.

| Last letter | Label | Direction on the 23-site path |
| --- | --- | --- |
| $A$ | $(4,0)$ | $(24,0)$ |
| $B$ | $(2,2)$ | $(28,0)$ |
| $K$ | $(2,-2)$ | $(28,0)$ |

There are $22$ letters other than $A$ in the prefix. The number of minus signs is $3$ modulo $4$. Hence the table applies to
~~~math
 \binom{24}{22}\sum_{j\equiv3\bmod4}\binom{22}{j}
 =276\cdot1049600=289689600
~~~
prefixes. None can meet a mask of Section 32 since even the first completion has only three copies of $A$.

Write $H(f)$ for the correction in direction $f$. Its coefficient on a word is linear in $f$ over the reals. Factor $4H(1,0)$ out of the three terms above. After setting aside the fixed prefix, the remaining tensor is
~~~math
                   12 A+7\alpha B+7\bar\alpha K.
~~~
So we can use the discount for $(6,7,7)$ on the last site, including the rule for two equal final coefficients.

In general suppose the three nonzero directions are $af,bf,cf$, with $a,b,c$ real. Before the joins to the fixed prefix the three terms together have the factor
~~~math
           H(f)\otimes(2a A+b\alpha B+c\bar\alpha K).
~~~
The final projection on each path can take place before those joins. By multiplicativity, if $L$ is the price assigned to each correction and $\eta$ is a valid fractional discount on the triple, we may deduct $3L\eta$ from the previous allowance $3L$. For a nonzero direction, its price depends only on its line. The same proof works with the two paths exchanged.

## 2. Removing controls on a specified set of words

In a product of two 25-site paths we can also change the common directions. Use the two lists of individual corrections obtained in [Section 31](BALANCE.md). Write $D_z$ for one such direction on the second path when the first word has label $z$. A mask $E$ is a set of positions required to carry $A$ on the first path. Choose a list of masks and two directions $d$ and $f$. If a word meets $j$ masks change its correction to
~~~math
                    H(D_z-j(f\cdot z)d).
~~~
For each mask add back $H_E(f)\otimes H(d)$, where the first factor is supported on words meeting $E$. Use the same scale for the relative coefficient $f\cdot z$ as in [Section 30](PREFIX.md). On a word pair with labels $z,t$ the change is $-j(f\cdot z)(d\cdot t)$ and the added terms contribute exactly its opposite. Thus **every literal coefficient stays the same**. This also works on exchanging the paths.

For example, product 209 changes directions on the first path according to the second word. Its twelve masks have four sites each. Put $d=(0,1)$ and $f=-5096079360(1,2)$. On a word with label $(u,v)$ meeting $j$ masks, add $5096079360j(u+2v)$ to the second coordinate of the direction. The twelve added products together cost at most $12P_{25}Q_{21}$ in the notation below.

We use the following conventions in this count.

* The two lists start **after** all matrix and direction changes of Section 31. At a reserved child the original direction stays inside that child. Its contribution to the separate list starts at zero.
* In [Section 33](CROSS.md), some options can change an entire direction on the first path after reading the second word. At every label with such an option, keep the earlier direction and pay separately for the added shift. This is precisely the cost of the change starting at zero. Exclude that label from the triples of Section 1 here. The other prefix and mask corrections remain separate terms.
* Count the number of hits on a word before taking its new price. The [prefix histogram](PREFIX.md) counts sets of $h$ positions occupied by $B$ or $K$ with each hit count. Multiply by the number of sign choices for the given label.
* For triples we only use prefixes whose three completions avoid the new masks. A mask hitting any completion also hits the $A$ completion. For a prefix with $h$ letters other than $A$, subtract at most the following number of position sets, capped at the full count $\binom{24}h$.
~~~math
                \sum_E\binom{24-|E\cap\{1,\ldots,24\}|}{h}.
~~~
Here positions are numbered from one. This union bound can discard an eligible triple. It never charges a triple twice.

Outside the products we use the same exclusion with all 44 masks from Section 32. On the other side we omit every root used in the product inequalities. The unreserved corrections can be grouped even where there are separate changes to the literal coefficients.

## 3. Prices and verification

As in [Section 34](LAST.md), put $x=2^{c_T}$ and $s=\max(x,r)$. Use $r=1.31453608$ and $q=1.31506699$. A general direction on a path of length $k$ costs at most
~~~math
 Q_k=q(P_k-(1-1/r)P_{k-1}).
~~~
An axis or diagonal costs $P_k$. With $G_0=10^8$, round the general price up on a 25-site path by using
~~~math
 \widetilde Q_{25}=qP_{25}
     -\lfloor G_0 q(1-1/r)P_{24}\rfloor/G_0 .
~~~
For the saving on 23-site triples round $Q_{23}$ down to a multiple of $1/G_0$. For an added product in Section 2 with a mask of size $k$, use $P_{25}$ for $H(d)$ since $d$ lies on an axis or a diagonal. The other factor costs $P_{25-k}$ or $Q_{25-k}$ according to $f$. All listed masks leave alternating signs.

Changing $r$ affects the earlier calculations as well. Recompute the charges through Section 33 with this $r$. For Section 34 the 61-copy bound still gives a saving of $300008/10^9$. Substitute this saving in equation (1) of Section 35. [The verifier](verify_controls.py) checks all the resulting inequalities for **$\lambda=19999/20000$ times** the Section 35 discounts. For the equal triple use the bound on $x^4$ already proved in Section 36. In a grid with fractional discounts $h,v$, we can likewise retain a fraction $\lambda$ of the old joint saving since
~~~math
 \lambda h+\lambda v-\lambda^2hv\ \ge\ \lambda(h+v-hv).
~~~
All the earlier choices of disjoint groups thus remain valid. Their counts were lower bounds for every permitted Section 33 choice.

[controls.json](controls.json) contains 64 mask lists, 356 changes and the multiplier tests. In a change $[i,k,d_1,d_2,a,b,l]$, product numbers start at one and list numbers at zero. Use mask list $l$, $d=(d_1,d_2)$ and $f=(a,b)/16384$. For $k=0$ the word is on the left and for $k=1$ it is on the right. The first position occupies the least significant bit of a mask.

Within a product, round the two new savings down separately and add them to the scaled Section 36 saving, also rounded down. Across all 730 products the two new deductions sum to $9717851381591194956451$ before applying multipliers. For any reserved state add the scaled and rounded Section 36 saving on its remaining words to its recomputed prefix saving.

In units of $3^{48}/10^{12}$, suppose the total product saving is less than $2661677500$. The [multiplier tests](QUADRATIC.md) imply a saving greater than $2661706013$. Thus at least $2661677500$ units may be deducted. Outside the products, the two control lists together give an additional deduction of
~~~math
 \lambda\frac{2499328044752298645139580700000000}{10^{17}} .
~~~
The full count, with outward rounding and using $3^{48}$ as the unit, is as follows.

| Quantity | Bound |
| --- | ---: |
| Initial price after both projections | $\le 0.80177344274579$ |
| Saving outside the products | $\ge 0.00019601522421$ |
| Saving from the product inequalities | $\ge 0.00266167750000$ |
| Remaining price | $\le 0.79891575002158$ |

Before rounding, $x^{194}/s^2\le B$ with
~~~math
 B=\frac{1422004224499198522207459725776163313659424560409}
             {22314115516810000000000000}.
~~~
The two cases for $s$ give
~~~math
 c_T\le\max\left\{\frac{\log_2 B}{192},\frac{\log_2(Br^2)}{194}\right\}
      <0.394553725728 .
~~~

~~~sh
python3 -u scripts/run_capped.py --gib 1 --floor 10 attacks/auto-S47962-cat-contraction/verify_controls.py
~~~
