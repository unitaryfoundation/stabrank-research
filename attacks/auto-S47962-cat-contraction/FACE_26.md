# Seven face pairs need at least 41 product words

Let $`R_n`$ be the minimum number of product words in the three letters $a,b,-a-b$ needed for $`v^{\otimes n}`$, with $v=a+zb$ and $`z=\exp(\pi i/3)`$. Here $a,b$ are linearly independent and the coefficients in an expansion may be any complex numbers. We prove
~~~math
 R_7\ge 41,\qquad R_8\ge 62.
~~~

These bounds concern Bevins’s dictionary. The distinction matters because the stabilizer rank allows other states. Direct substitution of a length-eight identity in [Tang et al., Appendix E](https://arxiv.org/pdf/2612.26983#page=29) beats [the face exponent in PR 241](https://github.com/unitaryfoundation/stabrank-research/pull/241) for 62 or 63 words. The substitution at 64 gives $`\log_2(64/3)/12>0.3679`$.

The idea is to count a term each time it survives one of seven contractions. We assign signed weights so that each original term contributes zero in total. A finite classification shows that every contraction has strictly positive total weight if the proposed expansion has at most 40 terms.

[The verifier](seven/) needs Python 3.10 or later and a C++17 compiler. Run `bash seven/run.sh 3` here to use three CPU workers. It prints the directory containing the intermediate lists and requires no downloaded tables.

## 1. A six-letter calculation

Label the three letters $0,1,2$. Write $A,B,C$ for the three sums of tails obtained by grouping an expansion by the letter in one position. Put $`V=v^{\otimes(n-1)}`$. Comparing coefficients of $a,b$ gives
~~~math
 V=A-C=(B-C)/z=z(A-B).
~~~

Give each coefficient a score of $+1$ on $`\{1,z^2,z^4\}`$, $-1$ on $`\{z,z^3,z^5\}`$ and zero elsewhere. For a six-letter word, let $u,w$ count its occurrences of $0,2$ respectively. If its coefficient has score $e$, put
~~~math
 q(e,u,w)=\frac{1}{1+u+w}
 \begin{cases}
 \min(u,w)&e=-1,\\[1pt]
 -\max(u,w)&e=+1,\\[1pt]
 0&e=0.
 \end{cases}
~~~

**Finite claim.** In every expansion of $`v^{\otimes 6}`$ with at most 26 distinct words and a nonzero coefficient on each, the sum of $q$ is strictly positive.

Here are the smallest sums, multiplied by $`420=\operatorname{lcm}(1,\ldots,7)`$. The columns count terms of score $+1$. A dash means there are no such cases.

| Six-letter expansions | 0 | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|---:|
| 24 or 25 words | 1472 | 1052 | 737 | — | — |
| 26 independent words | 1304 | 1031 | 652 | 312 | **2** |
| 26 dependent words | 1304 | 982 | 712 | 422 | — |

We use [the symmetries of the dictionary](FACE_RANK.md#1-normalization-and-contractions). Cycle the digits independently in each position. The cycle sends $v$ to $-zv$, so restoring the normalization preserves scores. One can also swap digits $0,1$ in **every** position and conjugate the coefficients. On six letters the normalizing factor is one. This reflection followed by a shift can be taken to exchange $0,2$ everywhere, which preserves $q$. Permutations of positions also preserve $q$. Independent shifts may change $q$, so [finish.py](seven/finish.py) tests all $`3^6`$ shifts of every representative.

[The minimum is 24](FACE_RANK.md). There are three classes with 24 words and [54 with 25](FACE_25.md). All are independent, meaning the product vectors are linearly independent. Sections 3–5 give 5,397 independent classes at size 26 and at most 62 dependent ones. For each independent support the coefficients are unique.

In the dependent case the coefficients have the form $`c_j+t d_j`$ for one complex parameter $t$. A nonconstant coefficient can be a sixth root of unity at just six points. Test all such points for all coefficients and the common score pattern away from them. Discard any choice giving a zero coefficient. This gives 435 pairs of support and score pattern before shifts, including all complex solutions. No floating point tests enter the table.

## 2. Why the calculation gives a contradiction

Suppose $`L=R_7\le40`$. For each position take its largest digit count. Among the expansions with $L$ terms choose one maximizing the **sum** of these seven counts. Shift each position so that digit $1$ is a most frequent digit. Contract each position in turn by killing $1$ and taking $A-C$. This gives seven expansions of $`v^{\otimes6}`$, each with at most
~~~math
 L-\lceil L/3\rceil\le26
~~~
terms.

In each contraction the surviving words are distinct. Indeed, suppose two terms in $A,C$ have the same tail. No third term can have this tail, since a shortest expansion is independent. Replace the letter $0$ in one of these terms by the negative sum of the other letters and collect like terms. A cancellation shortens the expansion. Otherwise digit $1$ gains one occurrence, and the six other positions keep their counts. Both outcomes contradict the choice of expansion.

For a fixed original term let $s$ be the number of these contractions it survives. Write $p$ for the number in which it has positive score. When $s>0$ the contribution of the term to each contraction it survives is
~~~math
 \frac ps-\mathbf 1_{\{\text{positive score here}\}}.
~~~
Each original term contributes zero when summed over all contractions, also when $s=0$.

Now consider that term in a single contraction. If its surviving tail has counts $u,w$, then $s=1+u+w$. The contractions deleting $0$ preserve the coefficient and those deleting $2$ negate it. If this occurrence has positive score, its contribution is either $-u/s$ or $-w/s$. If it has negative score, the contribution is $u/s$ or $w/s$. A zero score contributes zero. In every case the contribution is at least $q(e,u,w)$.

By Section 1 each of the seven contractions has positive total contribution. This contradicts the zero sum and proves $`R_7\ge41`$. Finally each word on eight letters survives two of the three contractions in any fixed position. Thus $`2R_8\ge3R_7`$ and $`R_8\ge62`$.

## 3. How to test a split

To generate the lists in Section 1 we work upwards from three letters. Choose a globally largest group $B$ of size $k$ in a proposed expansion. Given the expansion $S$ of $A-C$ with coefficients $`c_j`$, try every subset $E$ assigned to $C$ with both groups of size at most $k$. For each split the remaining group must represent
~~~math
 B=zV-\sum_{j\in E}c_j\ell_j
~~~
using $k$ terms, where $`\ell_j`$ is the product word of term $j$. We may normalize $S$ by the symmetries above. A reflection of the tails is accompanied by the reflection exchanging $A,C$ in the deleted position.

Throughout, a price is a certified lower bound on the number of product words for a tensor, which need not be a power of $v$. At a chosen position write a tensor as $`a\otimes X+b\otimes Y`$ and put $`(G_0,G_1,G_2)=(X,Y,0)`$. Contraction killing digit $i$ gives $`G_{i+1}-G_{i+2}`$, with indices taken modulo three.

If the three prices are $`p_i`$, then the uncontracted price is at least
~~~math
 J(p_0,p_1,p_2)=\max\bigl(p_0,p_1,p_2,\lceil(p_0+p_1+p_2)/2\rceil\bigr).
~~~
Indeed, for an expansion of size $k$ with counts $`n_i`$, the contraction uses at most $`k-n_i`$ words. When pricing the missing group $B$, let $`m_i`$ be the counts already supplied in that position by $A,C$. We chose a globally largest group, so $`n_i+m_i\le k`$. Thus we may replace $`p_i`$ by $`\max(p_i,m_i)`$ in this test.

The base of the first test is an array of nine scalar contractions at two positions. A single word gives four nonzeros. Two words give at most seven since their four-point supports intersect. Eight or nine nonzeros therefore cost at least three. With nine nonzeros there is a further test. Three letter pairs lying in a row together with a column would give a zero at their intersection. The only remaining configuration lies on a permutation $`\pi`$. Then the contractions at $`(0,\pi(1))`$ and $`(1,\pi(0))`$ agree, since only the third term contributes and the two signs change together. If none of the six equalities holds, the price is four.

At four and five positions we take the best order of contraction. [screen.cpp](seven/screen.cpp) evaluates this first test. Next we strengthen the price at three positions by testing all independent supports of sizes through four, using [verify_face.py](verify_face.py). The zero tensor has price zero.

## 4. Why the enumeration is exhaustive

We need four lists of independent supports. In every list all coefficients are nonzero. The last column gives an upper bound on how many distinct dependent supports need consideration, up to symmetry.

| Letters | Size | Independent classes | Candidate dependent classes |
|---:|---:|---:|---:|
| 3 | 7 | 61 | 6 |
| 4 | 11 | 5,069 | 98 |
| 5 | 17 | 35,520 | 25 |
| 6 | 26 | 5,397 | 62 |

### Dependent supports

A minimum support is closed if its span contains no other dictionary word. The minimum supports at lengths four through six are closed. For a dependent support two above a closed minimum, remove a term by varying the coefficients along a dependence. If one term disappears, the remainder is independent by closure at the minimum. Its span contains the removed word. If two disappear, the removed words have nonzero proportional images modulo the span of a minimum support. More than two cannot disappear. Thus the nullity is exactly one.

[common.py](seven/common.py) enumerates both alternatives. It computes the images by rational elimination, normalizes each nonzero image by its first nonzero entry, and tests every pair in a common class. At length three we only need the simpler case one above a minimum. Delete one term and restore any extra dictionary word in the span.

### Independent supports and repeated tails

[small.py](seven/small.py) reproduces the earlier lists through 25 words. For seven words on three letters, translate one word to zero and test every choice of six other words. For each subsequent row choose a globally largest group $B$ and consider $A-C$.

If a tail is repeated in $A,C$, pivot it to $B$ as in Section 2. The new support spans the same space. If a coefficient vanishes the result has one fewer term, and we recover the original support by splitting one of those terms. Otherwise the largest count has increased. Iterating therefore suffices. The verifier includes all single-term splittings from the preceding size and closes the list under inverse pivots. This argument concerns independent expansions even when their size exceeds the minimum.

At length four we allow either kind of seven-word projection and solve for $B$ by testing independent three-letter supports against their annihilating linear forms. A projection with one free coefficient gives an affine line of possible targets. A successful independent lift requires a unique intersection with the span of the missing group, since a nonunique intersection gives a dependence in the lift.

At lengths five and six we first use every possible independent projection. Consider a class missed by these tests and the inverse pivots. Every projection killing a globally most frequent digit must then have distinct words and be dependent. Hence every position has counts $6,6,5$ at length five or $9,9,8$ at length six. Indeed a larger count leaves at most one term above a closed minimum.

Two projections killing the two largest groups in the same position must share the smallest group. [classes.cpp](seven/classes.cpp) tries all relative permutations, shifts and orientations of two dependent supports and every choice of that group in their intersection. It permits other intersections. At length five 151,424 choices obey the count constraints, and at length six 8,792 do. None has all its other largest-group projections on the appropriate dependent list.

## 5. Completing each split

For an independent projection, Section 3 gives the target for the missing group. The first screen of Section 3 leaves 113,047 of 4,773,348 splits at length five. At length six it leaves 55,318 of 1,729,239,954. The next test using three-letter supports leaves 17,974 at length six. Exact four-letter tests reduce this to 3,565.

The reconstruction in [four.py](seven/four.py) and [lift.py](seven/lift.py) repeats the contraction argument on the missing group. For any position, enumerate all triples $`n_i`$ compatible with its prices and counts. For a chosen digit $i$ let $l=i+1$ and $h=i+2$ modulo three. An expansion of $`G_l-G_h`$ in $`k-n_i`$ occurrences, together with its split between the two groups, determines their sums $`U_l,U_h`$. Negate the coefficients assigned to $`U_h`$. Now the missing sum is
~~~math
 U_i=G_i-G_l+U_l.
~~~
The support of $`U_i`$ must be independent since it is part of the full support.

The verifier chooses a position where for every feasible triple it can choose $i$ with $`k-n_i`$ at most one above the computed lower bound. It increases a price only after excluding equality, which can be tested on independent supports alone. An inconclusive test never increases a price.

* At equality, the projection is independent. Enumerate its bases and splits, then solve for $`U_i`$.
* With one extra occurrence, also allow a dependent projection. Delete one redundant occurrence, enumerate the minimum bases, and add any word in the span, including repetitions. The coefficients vary along a line. Split as before and intersect the resulting line of targets for $`U_i`$ with each candidate span. A constant target or a whole line in the span would give a dependence before projection.

In the three-letter subproblems the intersection is tested directly with linear forms. For the four-letter projections the extra case occurs in just 16 of the 3,565 splits. Every nonzero line direction in that case is a scalar multiple of a dictionary word $D$, as checked by the code. For the line $Y+tD$ we need a four-word support whose span meets the line in just one point and uses all four terms. Adjoining $D$ gives five independent words spanning both $Y+13D$ and $Y+17D$. In at least one expansion the coefficient of $D$ is nonzero. Enumerate both targets and remove $D$ from each successful support containing it. This covers the full complex line without sampling its parameter.

Finally the verifier checks all reconstructed supports. [classes.cpp](seven/classes.cpp) first works modulo $`2^{31}-1`$. A full column rank with a larger augmented rank proves nonmembership over the rationals. A rank drop is accepted only with an integer dependence checked on every row. For a solution the verifier lifts both coefficient columns and checks every binary coordinate over the integers. It checks every representative and closes the list under pivots. The final 5,397 classes have the following total scores.
~~~math
\begin{array}{c|rrrrrrr}
\text{score}&-24&-21&-18&-17&-16&-15&-12\\[1pt]
\text{classes}&11&64&1133&16&13&2466&1694 .
\end{array}
~~~
