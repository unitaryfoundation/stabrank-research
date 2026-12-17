# A second count on the surviving words

We obtain **$c_T<0.394553781424$**. The six-qubit cats, the two paths and the 730 product identities are the ones in [Section 34](LAST.md). Two observations improve the count. The surviving terms of a power still come in triples. And for some coefficient ratios there are three groups of words we can cancel with a single correction.

## 1. An example with three groups

Keep $A,B,K,\alpha,\pi$ and the price notation from [Section 34](LAST.md#1-a-correction-on-61-copies). In particular
~~~math
 \begin{aligned}
 D&=2aA+\alpha bB+\bar\alpha cK,\quad d=p(\pi D)/s,\\[2pt]
 x&=p(T)=2^{c_T},\quad r=1.3145375,\quad s=\max(x,r),\quad q=1.31506699 .
 \end{aligned}
~~~
The coefficients $a,b,c$ are real and nonzero. In $N$ copies we may subtract a fraction $L(u^jv^k)$ of the original coefficient on every word with $j$ letters $B$ and $k$ letters $K$. Here $L$ is real-linear and
~~~math
 u=\frac{a(1+i)}{2b},\qquad v=\frac{a(1-i)}{2c}.
~~~

Take $(a,b,c)=(2,1,3)$, so $u=1+i$ and $v=(1-i)/3$. Divide out the common factor $u^{17}v^{18}$ from the three ratios below.

| Copies of $A$ | Copies of $B$ | Copies of $K$ | Remaining ratio |
| ---: | ---: | ---: | ---: |
| 20 | 17 | 18 | $1$ |
| 18 | 19 | 18 | $2i$ |
| 17 | 19 | 19 | $2(1+i)/3$ |

All three points satisfy $X+Y/2=1$. Take the functional that first divides by the common factor and then returns $X+Y/2$. It cancels every ordering in each row, a total of 7,250,162,047,462,623,284,745,750 words.

### Price the remaining words in threes

Fix the first 54 letters. If a completion appears in the table, count its surviving siblings separately. Otherwise take the three completions together. Their new coefficients are real multiples of the three original weights because $L$ is real-valued. If all are nonzero, Section 34 bounds the normalized price of their sum by $3(1-\eta)$ with $\eta=300011/10^9$. If another word happens to vanish, we pay at most two.

In general, let $S$ be the selected pairs of counts. Let $U$ be the pairs of nonnegative counts $(j,k)$ with $j+k<N$ for which none of $(j,k),(j+1,k),(j,k+1)$ belongs to $S$. Write
~~~math
 \begin{aligned}
 M&=\sum_{(j,k)\in S}\binom Nj\binom{N-j}k,\\[2pt]
 F&=\sum_{(j,k)\in U}
             \binom{N-1}j\binom{N-1-j}k.
 \end{aligned}
~~~
So $F$ counts the prefixes on which we can use the 61-copy result. Multiplicativity gives
~~~math
 d^N\le 3^N-M-3\eta F+Q(2+1/r)^N . \tag{1}
~~~
Here $Q=q$, or $Q=(1+q)/2$ when the control is on an axis or a diagonal as in Section 34. For the example, $N=55$, $`F=51\,732\,898\,907\,932\,407\,725\,887\,419`$ and $Q=q$. Thus $d<3(1-520467/10^9)$.

## 2. Other choices of counts

Apply (1) to every row of [the earlier table](LAST.md#2-when-more-words-cancel), using the same copies, counts and controls. For an arbitrary triple this raises the saving from 300011 to **304691** parts per billion. The new calculation also uses these cases.

* If $a=-b$, take 54 copies and fix $k=18$. At $j=17,18,20$ divide the ratios by $(uv)^{18}$. The results $-1+i,1,i/2$ lie on $X+2Y=1$.
* If $a=-2b$, use $j=16,18,19$ instead. The results $-i/2,1,-1-i$ lie on $X-2Y=1$. Both choices save 509157 parts per billion. Interchanging $b,c$ works by conjugation.
* If $a=b=c$, the projected tensor is proportional to five copies of $T$. Its normalized price is at most $x^4$. The bound of Section 34 gives a saving of 4665406 parts per billion.
* For 635 particular triples, [offsets.json](offsets.json) lists $[a,b,c,\text{saving},N,S]$. Remove the common factor, choose $a>0$ and sort $b,c$. The verifier finds the unique real-linear functional taking value one on two independent ratios. It checks every specified ratio against that functional, tests the control direction, counts the words and verifies (1) by rational arithmetic.

A smaller valid saving also suffices. Use the largest one available in the table. We assign zero saving to any triple with a missing term.

## 3. Moving the projection past one copy of A

Let the final letter be $A$. Its six bits are equal. Let $z$ be the bit on the preceding site that enters the join. After contracting against $A$ and applying $\pi$ to one of its other bits, we have four copies of $z$ and a factor
~~~math
            (-i)^z(-i)^z\zeta^{-z}=(-1)^z\zeta^{-z}.
~~~
On the preceding site, $z$ equals the parity of its other five bits. So we can first apply $\pi$ to that site, compute the parity into four fresh bits and apply $Z$ to one of them. These last operations are Clifford. Any joins to the earlier prefix can still be applied afterwards. This proves the same price estimate when the varying letter comes one site earlier. The order of $B,K$ in the multiplier rule is reversed there, which leaves our estimate unchanged.

### Which groups can we use together?

Fix all but the last letter on the left and the last two on the right. There is one array for each value of the next-to-last right letter. Each array has three rows and three columns. The first column means that the last right letter is $A$.

Let $H_i$ be the saving on row $i$ and $V_j$ the saving on column $j$ of an array, including a zero for any incomplete triple. Without the new choice its saving is
~~~math
             B=\max\left(\sum_i H_i,\sum_j V_j\right).
~~~
For a nonempty set $I$ of rows, group their first-column entries across the three arrays. By the projection argument these new groups have the same savings as the corresponding rows in the first array. In each array we may still take either all rows outside $I$ or both columns other than the first. We lose
~~~math
             B-\max\left(\sum_{i\notin I}H_i,V_B+V_K\right).
~~~
Deduct the three losses from the saving on the new groups. Add only the largest positive increase, or zero if none is positive. All seven choices are small enough to check directly. A group with zero saving can simply be omitted.

## 4. Counting the earlier changes

### Rows with masks

Keep the [Section 34](LAST.md#4-which-triples-can-be-used-together) allocation between rows and columns. This time we calculate the actual row savings even where a mask changes a coefficient.

Fix a right prefix ending just before the final letter. For every list of masks record two counts. The first is how many masks hit when the last letter is $A$. The second is how many of these do not require that final $A$. The second count applies to both $B$ and $K$. Thus we know the three shifts to the coefficients. The shortest prefix rule is the same on all three words. All prefix tests end before the final two letters.

For the count, process one position at a time, as in [Section 33](CROSS.md#3-counting-the-right-words). An $A$ completes any live mask whose last requirement before the final letter occurs here. At a different letter discard every mask requiring this position and increment the number of letters outside $A$. Count a mask with no requirement before the last letter immediately. At completion, restore the multiplicities of the signs using the binomial count in [Section 30](PREFIX.md#3-counting-words-with-several-masks). Apply the recorded shifts to the coefficients after the changes of [Section 31](BALANCE.md), with the scale of the rule computed before those changes. A reserved child keeps its own correction. Changes outside it stay outside it.

Use rows on these affected prefixes. For a switch to columns, keep only prefixes where no row has a hit on completion by $A$. For a move to the preceding site use the same test on completion by $AA$. Changing either $A$ cannot create a hit. In both tests subtract the sum of the three affected counts from the number of eligible prefixes, taking zero if negative. For $AA$ the affected count on completion by the last $A$ can overestimate the number rejected. This only reduces the claimed gain.

### Columns with a choice of correction

Section 34 set aside all 3,557 columns considered for a change in Section 33. Price the literals in these columns separately. Fix the right label $t$ and a triple of left labels obtained by varying the final left letter.

First exclude right words on which any of the three left labels has a nonconstant right mask hit. For $h$ letters outside $A$, a mask on $e$ positions can hit on at most $\binom{25-e}h$ of the $\binom{25}h$ placements. Sum this bound over the masks, retaining the exact common multiplicity of the signs. Always apply a constant change.

Each remaining right word can use any of the listed actions on the left, including no action. For each action and each left label take the most frequent change of the literal coefficient. Subtract the total number of exceptions across those three labels from the left prefix count, again taking zero if negative. Each exception can invalidate at most one prefix. Charge the resulting triples using their three representative coefficients. A change of a whole control acts on every word of that label, so it has no exceptions.

If counts tie, choose the larger shift before applying the multiplier of the action. Take the **minimum** saving across the actions and multiply by the retained right-word count. This works even if the action chosen in Section 33 varies with the word. No column in this calculation appears in the earlier row or column groups.

## 5. Final bound

Start with the price $B_{33}$ from [Section 33](CROSS.md). Replace the Section 34 savings by the ones above. Outside the product inequalities the three contributions, multiplied by $10^9$, are

| Contribution | Count |
| --- | ---: |
| Ordinary arrays | 9849899257832590787116475472 |
| Using the preceding site | 47081013724970056024731648 |
| Rows where a mask hits | 80723691348221079650216451 |

Write $D_0$ for their sum divided by $10^9$. Inside the inequalities, round down the saving for each of the 498 reserved states. For each product, round down separately on the columns of Section 33 and on the rest. Use [remaining.json](remaining.json) to check 204 multiplier tests in groups of 29, 43, 40, 43, 48 and 1. The last test gives more than 2658038821 units under the assumption of a saving below 2658030000. The unit is $3^{48}/10^{12}$. Since Section 33 already used 2609775000 units, we have
~~~math
 \begin{aligned}
 \frac{x^{194}}{s^2}
 &\le B_{33}-D_0-48255000\frac{3^{48}}{10^{12}}\\[2pt]
 &=\frac{704773324076844942755980228803467389930311}{11059256569000000000}=B .
 \end{aligned}
~~~
When $x\ge r$ the left side is $x^{192}$. Otherwise it is $x^{194}/r^2$. Hence
~~~math
 c_T\le\max\left\{\frac{\log_2 B}{192},\frac{\log_2(Br^2)}{194}\right\}
 <0.394553781424 .
~~~
Run this from the repository root. It rechecks Sections 33 and 34 before performing the count above.

~~~sh
python3 -u scripts/run_capped.py --gib 1 --floor 10 attacks/auto-S47962-cat-contraction/verify_offsets.py
~~~
