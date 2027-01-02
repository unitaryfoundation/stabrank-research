# Choosing a correction after reading the opposite word

We get the unconditional bound **$c_T<0.394555395762$**. The masks of [Section 32](MASKS23.md) apply to the 23-site path. Here we improve a different part of the sum, the product inequalities on pairs of 25-site paths.

## 1. Why the second word matters

Take one of the products in [Section 31](BALANCE.md). Call the first word the left word and the second the right word. The earlier prefix rules correct the right path separately for each left word. As a result, two right words of the same label can leave different columns of literal coefficients.

Now fix a **word** on the right. It is already a stabilizer. We can expand the column on the left however we wish and tensor each term with this right word. Our choices for different right words need not agree. We pay for every term, including any new literal where the old coefficient was zero. The existing corrections on the right keep their original prices.

For example, take product 178 in [pairs730.json](pairs730.json) and the right label $t=(-32,-32)$. Compare three options on the left with leaving the column alone.

* Option 1 adds $-7247757312(5,-11)$ to the existing control direction.
* Option 2 keeps the control and uses the 20 masks in template 52 of [cross.json](cross.json), each with direction $-1811939328(3,5)$.
* Option 3 uses those same masks with direction $30802968576(3,5)$.

A change by direction $d$ subtracts $d\cdot w$ from the literal at left label $w$. For a mask, do this only when the mask hits. A hit means that all its positions carry $A$.

On the right, count hits on the ten masks in template 3 of [prefix.json](prefix.json). Number templates from zero and products from one. These words have 15 letters other than $A$. For each set of 15 positions there are 8,128 sign choices giving the required label. The other right masks have no effect on which option wins here.

| Right hits | Sets of positions | Best option | Saving per right word, rounded down |
| ---: | ---: | --- | ---: |
| 0 | 2,742,339 | 2 | 48,301,952 |
| 1 | 510,303 | 1 | 16,704,001,965 |
| 2 | 16,017 | 3 | 48,301,952 |
| 3 | 101 | Keep the column | 0 |

The position counts sum to $\binom{25}{15}$. The verifier checks this table as part of the full calculation.

## 2. The price of one option

Use integer labels $w,t$ as in [Section 30](PREFIX.md). Leave all reserved children intact. On a reserved row put $Y_{wt}=0$ for the calculation outside the child. Let $m_{wt}$ be the extra linear change of [Section 31.3](BALANCE.md#3-when-the-literal-coefficients-also-change). For a fixed right word $s$ of label $t$, the literal in its column has coefficient
~~~math
 C_w(s)=Y_{wt}-m_{wt}-u_w(s)/8192.
~~~
Here $u_w(s)$ is the shift from the earlier correction on the right. It vanishes on every reserved row. In every selected product each such correction outside the children uses a prefix of length zero. Therefore $u_w(s)$ depends on $s$ only through $t$ and the hit count of **one** right template. The empty mask hits once.

An option on the left gives a shift $D(l)$ at left word $l$. Denote its change in control price by $F$. Its saving is
~~~math
 -F+\sum_l\left(
    \mathbf 1\{C_{w(l)}(s)=D(l)\}
    -\mathbf 1\{C_{w(l)}(s)=0\}
 \right).
~~~
For option 1 in the example, $F$ is the price of the changed direction minus the old price. Use the rounded discount of Section 31. For options 2 and 3, $F$ is the full price of the added masks. These 20 masks each fix seven positions, so
~~~math
        F=20q\big(P_{18}-(1-1/r)P_{17}\big).
~~~
We use $r=1.3145375$ and $q=1.31506699$ throughout.

More generally, a list of prefix rules on the left may fix the first few letters before using masks on the remaining sites. Use the shortest matching prefix, exactly as in Section 30, and count every eligible literal prefix separately. At left label $w$, let $N_w(d)$ count left words where the shift is $d$. Their total contribution to the sum is $`N_w(C_w(s))-n_w\mathbf 1\{C_w(s)=0\}`$. Thus the saving is a constant plus a sum of functions, each of which uses only one right hit count. Taking the best option, including no change, requires their **joint** distribution.

## 3. Counting the right words

Process the 25 positions in order. Remember the possible masks and one completed count per template. At an $A$, remove and count each still possible mask ending there. At any other letter discard every remaining mask containing that position. A mask shared by several templates increments each of their counts. This gives the joint histogram by induction on the number of processed sites.

For speed [verify_cross.py](verify_cross.py) stores the counts for $h$ positions outside $A$ as the digits of an integer in base $2^{26}$. All the subsets together number only $2^{25}$, so digits never carry. Multiply a bin for label $t$ by $n_t/\binom{25}h$, the number of sign choices with that label. Take the largest nonnegative saving separately in each bin and sum. Round down once for the whole product.

## 4. Reproducing the bound

The four arrays of [cross.json](cross.json) contain the 125 new mask templates, 607 possible actions, a list of choices for each selected column, and the nonnegative multipliers used in [Section 25](QUADRATIC.md). An action contains rows $[p,g,r,k,x,y]$ in the prefix notation of Section 30. The special row $[-1,0,0,-1,x,y]$ changes the existing control. For a choice $[i,b]$ use action $i$, multiplying each direction by $b/2^{27}$. Entries are in the original integer units of the product. Reuse the 25-site prefix and control changes from Sections 30 and 31.

The check uses 4,498 options in 3,557 columns of 177 products. In particular, 368 options change an existing control. The nine rounds of auxiliary tests have sizes $30,41,41,41,44,43,44,47,46$. In units of $3^{48}/10^{12}$, assuming a saving below 2609775000, the last test forces a saving above 2609775363. Use 2609775000. This **replaces** the saving of 2606270000 in the previous price. Thus
~~~math
 \begin{aligned}
 x^{192}
 &\le B_{32}-(2609775000-2606270000)\,3^{48}/10^{12}\\[2pt]
 &=\frac{140985247715595591140434445204940398438901}{2211851313800000000}.
 \end{aligned}
~~~
The base-two logarithm divided by 192 is strictly between $0.394555395761$ and $0.394555395762$. As before, if $x<r$ the desired bound already holds.

~~~sh
python3 -u scripts/run_capped.py --gib 1 --floor 10 attacks/auto-S47962-cat-contraction/verify_cross.py
~~~
