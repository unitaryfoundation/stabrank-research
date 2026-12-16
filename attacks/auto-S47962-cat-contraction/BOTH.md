# Factoring a grid of nine coefficients

The exact upper bound from the two paths becomes **$c_T<0.394553768798$**. We use the same expansions and the same catalogue of triples as in [Section 35](OFFSETS.md). The first change saves on both paths at once. The second gives us a choice of which path to use for a group one site earlier.

## 1. When two savings multiply

Fix all but the last letter on each path. Divide the coefficient of each remaining word pair by its coefficient in the original cat expansion. Arrange the resulting real numbers in a three-by-three matrix $R$. An entry is zero if the term is missing or already reserved elsewhere. For now suppose all nine entries are present and no earlier mask hits the grid.

Suppose, for example, that
~~~math
 R=\begin{pmatrix}4&2&6\\2&1&3\\4&2&6\end{pmatrix}
     =\begin{pmatrix}2\\1\\2\end{pmatrix}
       \begin{pmatrix}2&1&3\end{pmatrix}.
~~~
The two paths have separate end projections. Before making the joins with the two fixed prefixes, the last sites give the product of the triples with coefficients $(2,1,2)$ and $(2,1,3)$. The normalized price is at most
~~~math
 9(1-2999805/10^9)(1-520467/10^9).
~~~
Using rows alone would give only the second factor as a discount. Using columns alone would give only the first.

More generally use this option exactly when all entries are nonzero and $R$ has rank one. Each row then has the same saving $h$ in parts per billion and each column has the same saving $v$. Indeed, scaling all three entries by the same nonzero factor preserves the price. Write $D=10^9$. In units of $3/D$, the saving is at least
~~~math
                P(R)=3\big(h+v-\lceil hv/D\rceil\big).
~~~
This follows by multiplying the normalized prices and using stabilizer joins. For all other arrays use $P(R)=\max(\sum_i H_i,\sum_j V_j)$, where $H_i$ and $V_j$ are the row and column savings as in [Section 35](OFFSETS.md#3-moving-the-projection-past-one-copy-of-a). The factorization test only needs the four minors containing the top left entry.

## 2. A choice of which projection to move

Fix all but the last two letters on each path. Write $R_{ab}$ for the grid with penultimate letters $a,b$. There are nine such grids. The final letter $A$ allows us to move a projection back one site by [Section 35](OFFSETS.md#3-moving-the-projection-past-one-copy-of-a). Its multiplier is one. The two other multipliers exchange roles at the preceding site. Our catalogue is symmetric under this exchange.

For fixed $a$ write $X=R_{aA}, Y=R_{aB}, Z=R_{aK}$. We may take $P(X)+P(Y)+P(Z)$. Alternatively choose a nonempty subset $I$ of the three row indices. In each row in $I$, take the three first-column entries across $X,Y,Z$. They vary one site earlier on the right. Their savings are the corresponding $H_i(X)$. On each grid we may still use all rows outside $I$ or both columns other than the first. Thus the increase over the initial choice is
~~~math
 \begin{aligned}
 L_I(W)&=P(W)-\max\left(\sum_{i\notin I} H_i(W), V_B(W)+V_K(W)\right),\\[2pt]
 E(X,Y,Z)&=\max\left(0,\max_{I\ne\varnothing}
    \left[\sum_{i\in I}H_i(X)-L_I(X)-L_I(Y)-L_I(Z)\right]\right).
 \end{aligned}
~~~
When a row is incomplete its new group has zero saving and we can leave its entries separate. In this alternative we have given up the rank-one option on all three grids. In particular that option never shares entries with an earlier group.

Let $E_R$ be the sum of these three increases over $a$. Transpose the full array of nine by nine coefficients and repeat the rule to get $E_L$. Both choices use each word at most once. Take the larger one. After the right increases have been counted, the extra saving is just $(E_L-E_R)_+$.

There is no need to try an earlier group if the first grid has zero row savings. If its second and third column savings are both zero, $L_I(X)$ already covers the entire gain on $I$. These two tests let the verifier skip many blocks.

## 3. Multiplicities

At length $\ell$, suppose $u$ words of a given label end in $A$ and each has $h$ letters other than $A$. Exactly $u(\ell-1-h)/(\ell-1)$ of those words end in $AA$. This follows by choosing the $h$ positions in the first $\ell-1$ places. We use $\ell=25$ on the right and $\ell=23$ or $25$ on the left.

First keep the rows where a mask hits and the columns with a separate choice of correction just as in [Section 35](OFFSETS.md#4-counting-the-earlier-changes). For a grid use the same lower bound as there on the number of right prefixes with no mask hit in any row. Credit $P$ on those prefixes, replacing whatever was credited on the rows. For an earlier right group require the same test with the two-letter completion $AA$.

To add $(E_L-E_R)_+$, require the completion $AA$ to avoid the masks at **every** left label among the nine left words. Subtract the sum of the affected counts for the distinct left labels from the right $AA$ count, truncating at zero. Equal labels impose identical right tests. This is a lower bound since the affected counts include even the hits on a last $A$ with other penultimate letters. Changing either $A$ cannot introduce a hit. All prefix tests end before the last two positions.

For each actual prefix we can use each improvement wherever it is eligible. The count underestimates the number of such prefixes. The three increases over the rows, over $P$, and over $E_R$ are all nonnegative. Hence the three lower counts can be used separately.

## 4. Calculation

The following terms are outside the product inequalities. Counts include the factor of three and are multiplied by $10^9$.

| Contribution | Count |
| --- | ---: |
| Ordinary grids before factoring | 9849899257832590787116475472 |
| Additional saving on rank-one grids | 20971345898275190615664 |
| Earlier group on the right | 47081013724970056024731648 |
| Choice of side for the earlier group | 24812291465283164581748736 |
| Rows with mask hits | 80723691348221079650216451 |

Let $D_0$ be the total divided by $10^9$. For products and reserved states round down as in Section 35. Use [both.json](both.json) for the 217 tests in groups of 30, 45, 44, 47, 50 and 1. In units of $3^{48}/10^{12}$, assuming a saving below 2659075000 forces a saving above 2659078814. Use 2659075000 in place of the 2609775000 already used in [Section 33](CROSS.md). In the notation of Section 35,
~~~math
 \begin{aligned}
 \frac{x^{194}}{s^2}
 &\le B_{33}-D_0-49300000\frac{3^{48}}{10^{12}}\\[2pt]
 &=\frac{352386063792385151781174821413510467349653}{5529628284500000000}=B,\\[2pt]
 c_T&\le\max\left\{\frac{\log_2 B}{192},\frac{\log_2(Br^2)}{194}\right\}
 <0.394553768798 .
 \end{aligned}
~~~
Here $x=2^{c_T}$, $r=1.3145375$ and $s=\max(x,r)$. The check reuses the coefficient table and mask counts of Section 35. No optimizer is needed.

~~~sh
python3 -u scripts/run_capped.py --gib 1 --floor 10 attacks/auto-S47962-cat-contraction/verify_both.py
~~~
