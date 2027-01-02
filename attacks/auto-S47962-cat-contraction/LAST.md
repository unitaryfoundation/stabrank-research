# Group the three choices at the last site

The exact bound is **$c_T<0.394553997863$**. We use the 23-site and 25-site paths of [Section 33](CROSS.md). There is a saving even on words that survive all the earlier cancellations.

Consider a prefix of 24 letters on the second path. Suppose its three completions have nonzero real coefficients relative to the original expansion. The old count pays for three stabilizers. Fixing the prefix leaves just one six-qubit tensor to price. We show that its three completions together cost at most **$3(1-0.000300011)$** in the normalized count. The coefficients can be different and they can have either sign.

## 1. A correction on 61 copies

Write $x=p(T)=2^{c_T}$ for the price in [PRICES.md](PRICES.md). Put
~~~math
 r=1.3145375,\qquad s=\max(x,r),\qquad q=1.31506699.
~~~
As in [Section 29](README.md#29-choosing-a-direction-for-each-mask), every one-qubit control costs at most $q$. Divide by $s$ on each path after applying the bra $\pi=\langle0|+\zeta^{-1}\langle1|$ at its last site.

This convention keeps all the estimates in [Section 33](CROSS.md) valid even if $x<r$. Ordinary projections cost $x/s\le1$, a free projection costs $1/s\le1/r$, and the product of two normalized prices is the normalized price on the pair. Those are the only properties of the denominator used to price the sums. The target now costs $x^{194}/s^2$.

Use $A,B,K,\alpha$ from [Section 1](README.md#1-the-tree-of-contractions). For nonzero real $a,b,c$ write
~~~math
 D=2aA+\alpha bB+\bar\alpha cK,\qquad
 d=\frac{p(\pi D)}s .
~~~
A fixed prefix costs one stabilizer. We may project the last site before applying the bra that joins it to the prefix. So $d$ is an upper estimate for all three completions together.

Use the correction $H_+=4A-B-K$ and its mirror $H_-=JH_+$ of [Section 8](README.md#8-an-alternating-path). Their coefficient ratios to $D$ are conjugates. In the first orientation they are
~~~math
 \frac2a(1,u,v),\qquad
 u=\frac{a(1+i)}{2b},\qquad v=\frac{a(1-i)}{2c}.
~~~
In $N$ copies take the sum of $H_+^{\otimes N}$ times a complex scalar and the conjugate scalar times $H_-^{\otimes N}$. The scalar absorbs $(2/a)^N$. On a word with $j$ letters $B$ and $k$ letters $K$, this subtracts a fraction
~~~math
                  L(u^j v^k)
~~~
of its coefficient. Here $L$ is any real-linear functional on the complex plane.

Take $N=61$. Ask $L$ to equal one at $(uv)^{20}$ and $u(uv)^{20}$. They are linearly independent over the reals since $u$ is nonreal. This cancels the two classes with counts $(21,20,20)$ and $(20,21,20)$. Their combined size is
~~~math
        M=2\frac{61!}{21!\,20!\,20!}
        =3356924198398764309880363800.
~~~

**The cost of the correction.** In (12) of Section 8, put the projected bit among the four bits fixed by the third term. The other two terms may use the full cost of the projection. Pair each product with its mirror using the single control of Section 8.2. When $h$ of the factors use the third term, the $h$ projected bits are constant in each orientation. Put their phases into the two control amplitudes and use the free bra $\langle0|+\langle1|$ on those bits. This works for every subset of fixed sites. The normalized cost per pair is at most $q/r^h$, including all $N-h$ other projections.

There are $\binom Nh 2^{N-h}$ such pairs. Multiplicativity on the left and subadditivity on the right give
~~~math
 \begin{aligned}
 d^N&\le 3^N-M+q(2+1/r)^N,\\[2pt]
 d&<3(1-300011/10^9) \qquad (N=61).
 \end{aligned}
~~~
All cancellations here are formal coefficient identities, before the projections. This proves the uniform saving. There is no assertion that three terms on one copy can be replaced by two.

## 2. When more words cancel

Write $L(z)=P\operatorname{Re}z+Q\operatorname{Im}z$. If $(P,Q)$ lies on an axis or diagonal, the control starts as a stabilizer. With an even number $h$ of fixed sites its relative phase still changes by a fourth root, so charge one instead of $q$ on those pairs. Since the even binomial sum exceeds the odd sum by $(2-1/r)^N$, we can replace $q$ by $(1+q)/2$ in the upper estimate.

The table gives the full list used in [verify_last.py](verify_last.py). Use the first applicable line. Interchanging $b,c$ only conjugates the multipliers and exchanges $j,k$, so the test allows that interchange. Write $E$ for the condition that $a=b$ or $a=2b$, allowing the same interchange. A star in the control column uses the smaller charge. The last column is the saving $\eta$ in $d\le3(1-\eta/10^9)$.

| Condition | $N$ | Counts to cancel | Control | $\eta$ |
| --- | ---: | --- | :---: | ---: |
| $a^2=2bc$ and $E$ | 36 | $j-k=0,1$ | ★ | 2993497 |
| $a^2=2bc$ | 38 | $j-k=0,1$ | | 2779173 |
| $a^2 b=-2c^3$ | 46 | $3j+k=61,62$ | | 1457920 |
| $a^2=-2bc$ | 51 | $j-k=0,1$ and $j$ even | | 978705 |
| $b=\pm c$ | 51 | $j+k=34$ and $j=1,2\bmod4$ | ★ | 845507 |
| $a=b+c$ | 52 | All three balanced counts | | 561523 |
| $a(b+c)=2bc$ | 53 | All three balanced counts | | 561335 |
| $a^2b=2c^3$ | 58 | $3j+k=77,78$ and $j$ even | | 545951 |
| $E$ | 58 | Two balanced counts | ★ | 320057 |
| Any other triple | 61 | Two balanced counts | | 300011 |

Here are the checks that a single functional works in each case.

* When $uv=1$, the two values are $1,u$. If $uv=-1$ the same reduction holds for even $j$. When $u=v^3$, the two values are consecutive powers of $v$. If $u=-v^3$, restrict to even $j$. Each pair is independent over the reals.
* For $b=\pm c$, the two designated residues give a real value and a purely imaginary value of the same modulus. Increasing $j$ by four at fixed $j+k$ leaves the value unchanged. The functional is diagonal.
* In the rows with three balanced counts the counts of $A,B,K$ differ by at most one. For 52 copies, remove the common real factor $(uv)^{17}$. The three points are $1,u,v$. The functional with $P=1$ needs $Q=2b/a-1=1-2c/a$, which holds for $a=b+c$. For 53 copies divide by $(uv)^{18}$ instead. The points are $1,1/u,1/v$ and one needs $Q=1-a/b=a/c-1$.
* The two balanced counts for $N=3t+1$ consist of $t$ of every letter and one extra $A$ or $B$. These give $1,u$ up to a common real factor. For $E$ we have $Q=2b/a-1$ equal to zero or one. This also explains the first star in the table.

For each line the program sums $\binom Nj\binom{N-j}k$ over the indicated counts to get $M$. It checks the price inequality of Section 1 by raising both sides to the power $N$ and comparing rationals. If a coefficient is zero we use no saving.

## 3. A triple in the original expansion

Fix the 23-site label $z=(-16,16)$ in the integer convention of [Section 30](PREFIX.md). Its control direction is zero. Choose a 24-letter prefix of the second path with eight $A$ letters, seven plus signs and nine minus signs in the multiplier rule. On its three completions the residual coefficient, in units of $1/512$, is $512-32w_2+16(g_1-g_2)$, where $g=32G(w/16)$.

| Last letter | Label $w$ | Direction $g$ | Residual |
| --- | ---: | ---: | ---: |
| $A$ | $(0,-32)$ | $(32,0)$ | 2048 |
| $B$ | $(16,-16)$ | $(0,0)$ | 1024 |
| $K$ | $(-16,-16)$ | $(32,-32)$ | 2048 |

After removing a common factor we have $(a,b,c)=(2,1,2)$. Thus $u=1+i$ and $v=1/u$. The real part of $u^jv^k$ is one whenever $j-k=0$ or $1$. At $N=36$ this cancels 24,072,650,378,629,801 words. The first row of the table gives a price below $2.99102$.

## 4. Which triples can be used together?

First partition each path into triples according to its actual prefix, with only the last letter variable. If $w=(x,y)$ denotes the label on completion by $A$, the three labels are
~~~math
 w,\quad ((x-y)/2,(x+y)/2),\quad ((x+y)/2,(y-x)/2).
~~~
We count signs in the alternating orientation that starts with $H_+$. Both paths have odd length. The number of such prefixes is $n_w(\ell-h)/\ell$, where $\ell$ is the length of the path, $h$ is the number of letters other than $A$ in $w$, and $n_w$ counts all words of that label. Indeed the $h$ positions are interchangeable in the multiplier rule. The verifier checks that summing the three completions recovers the original histogram on each path.

Two prefixes give a three-by-three array of coefficients. Each row fixes a word of the first path. Each column fixes a word of the second. One can apply Section 2 to all the rows or to all the columns. We choose the larger saving for that array. An unavailable entry counts as zero. In particular, none of these triples uses it.

**Earlier corrections.** Some rules depend on positions, so knowing the prefix labels need not tell us the coefficients. In a row with such a rule, we count only right prefixes for which none of the three completions hits a mask. It suffices to avoid every mask on completion by $A$. Replacing the last letter by $B$ or $K$ cannot create a hit.

Use the shortest matching prefix from [Section 30](PREFIX.md). If the rule starts after $p$ positions there are $k=24-p$ right positions before the last letter. A mask using $e$ of them can hit on $\binom{k-e}h$ placements of $h$ letters other than $A$. Add this upper estimate over the masks, capped at $\binom kh$. Multiply by the counts of eligible prefixes and sign choices. This union bound also covers the four lists in [Section 29](README.md#29-choosing-a-direction-for-each-mask), taking $p=0$.

Suppose there are $N$ right prefixes of the given label. Let $b_i$ bound the number excluded in row $i$. Let $H_i$ be the row saving from Section 2, $H=\sum_i H_i$, and $V$ the sum of the column savings. A valid deduction is
~~~math
 \sum_i(N-b_i)H_i+\max(0,N-\textstyle\sum_i b_i)\max(0,V-H).
~~~
Use every eligible row. On a prefix where all three are eligible, switch to the columns if that pays more. The second term counts only the increase.

## 5. The three places that contribute

**Outside the product inequalities.** Omit every 23-site label whose second-path state is used as an input to one of the 730 products. Use the arrays above on the rest. The 44 masks of [Section 32](MASKS23.md) leave these literal coefficients unchanged. The row savings and the extra column savings together give
~~~math
 \begin{aligned}
 10^9 D_0={}&7190789175157492379886000000\\[2pt]
            &+1515218879587661835838308864 .
 \end{aligned}
~~~

**Inside a reserved state.** In the notation of [the price argument](PRICES.md), each of the 498 inputs has a literal sum and a control. Group untouched literals in the sum by the last letter. Keep the control. Add this saving to the earlier prefix saving for that state. Take the maximum with other lower bounds on its saving, including those from self-products.

**Inside a product.** Take the literal coefficients left after the subtractions in [Section 31](BALANCE.md). For a reserved child, use zero as the starting literal outside the child, then apply the outside changes as in [Section 33](CROSS.md). Skip every column considered for a change in Section 33, even when the best action on an individual word made no change. Use the two-prefix count of Section 4. This acts only on terms still charged separately.

Round down once per reserved state and once per product. The verifier checks the new product inequalities with [112 lists of multipliers](last.json) in groups of 30, 40, 41 and 1. In units of $3^{48}/10^{12}$ the final test gives more than 2650758066 if we assume a saving below 2650720000. Use 2650720000 in place of 2609775000.

Write $B_{33}$ for the last price in [Section 33](CROSS.md). This proves
~~~math
 \begin{aligned}
 \frac{x^{194}}{s^2}
 &\le B_{33}-D_0-\frac{40945000}{10^{12}}3^{48}\\[2pt]
 &=\frac{22024807395622862350110166213537192258137}{345601767781250000}
 =B .
 \end{aligned}
~~~
If $x\ge r$ the left side is $x^{192}$. Otherwise it is $x^{194}/r^2$. Thus
~~~math
 c_T\le\max\left\{\frac{\log_2 B}{192},
                  \frac{\log_2(Br^2)}{194}\right\}<0.394553997863 .
~~~
Run the following check from the repository root. It also runs the check from Section 33.

~~~sh
python3 -u scripts/run_capped.py --gib 1 --floor 10 attacks/auto-S47962-cat-contraction/verify_last.py
~~~
