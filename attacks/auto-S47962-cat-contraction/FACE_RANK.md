# The minimum word counts through six pairs of face states

This is the search behind [Section 19](README.md#19-a-second-24-word-identity). The upper bound in that section can be verified without the search.

We consider **only** [Bevins's three letters](https://arxiv.org/abs/2610.17500), as in S4315. A minimum in this dictionary bounds unrestricted stabilizer rank from above. The lower bounds here apply only to the word rank $R_n$.

| Pairs of face states $n$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| $R_n$ | 2 | 3 | 6 | 9 | 15 | 24 | $`\ge 41`$ | $`\ge 62`$ |

There is one orbit of minimum supports at length five. There are **three** at length six. All three have an orthogonal array on 18 of the 24 words. Section 7 uses that array to exclude 37 words. The [25-word classification](FACE_25.md) excludes 38. The [26-word classification and counting argument](FACE_26.md) give the last two entries.

The last command includes the earlier classifications. It needs Python 3.10 or newer and a C++17 compiler. All decisions are exact.

```sh
python3 -u scripts/run_capped.py --gib 1 --floor 10 attacks/auto-S47962-cat-contraction/verify_face.py
python3 -u scripts/run_capped.py --gib 1 --floor 10 attacks/auto-S47962-cat-contraction/verify_25.py
bash attacks/auto-S47962-cat-contraction/seven/run.sh 3
```

## 1. Normalization and contractions

Take $a,b$ as a basis, $c=a+b$, $z=\exp(i\pi/3)$, $v=a+zb$. Use letters $\ell_0=a,\ell_1=b,\ell_2=-c$, indexed by $\mathbb Z/3$. Signs are absorbed into coefficients. A shortest expansion is independent and all coefficients are nonzero. For any independent support, solve in the basis $a,b$ using the two rational coordinates of $1,z$. This covers arbitrary complex coefficients because the target is in $\mathbb Q(z)$ and an independent expansion is unique.

The symmetries we use are as follows.

* Permute slots freely. Add $h_j$ to the letter in slot $j$, independently in each slot. Cycling a slot takes $v$ to $-zv$. Restore the target by multiplying the coefficients by $z^{2\sum h_j}$.
* Negate **all** letter indices and conjugate the coefficients, then multiply by $z^{-n}$. The index reflection takes $\bar v$ to $zv$ in the chosen basis. This operation is conjugate-linear.

These generate the group meant by "orbit" here. In particular any chosen permutation of the three letters in the first slot is possible, allowing a simultaneous reflection on the other slots. When reducing the first member of a **pair** of expansions to an orbit representative, use both orientations of the representative. This way we need only complex-linear operations on the pair, preserving the coefficient ratio tested below. The function `both` implements this convention.

Write an expansion grouped in one slot as
~~~math
\begin{aligned}
 &a\otimes A+b\otimes B-c\otimes C,\\[2pt]
 &A-C=V,\quad (B-C)/z=V,\quad (A-B)/(1-z)=V,\quad V=v^{\otimes(n-1)} .
\end{aligned}
~~~
Each of these contractions kills one group. Thus any two group sizes sum to at least $R_{n-1}$, and $2R_n\ge3R_{n-1}$, as in S3603. A contraction with exactly $R_{n-1}$ terms has distinct tail words and is independent.

If $A-C$ and $(B-C)/z$ are written as normalized expansions, each tail from the $C$ group occurs with coefficients $u,w$ satisfying $u=zw$, provided that tail occurs only in $C$. To count matches, fix a permutation and a possible reflection of the second support. Each pair of words determines the only translation taking one to the other. Count the pairs with the required coefficient ratio by translation. The phase of a translation depends only on its coordinate sum, so it can be tested before applying the permutation.

Two other facts will be useful.

* A minimum support is called closed here if its span contains no further dictionary word. If all minimum supports at a length are closed, a list of $R_n+1$ distinct words giving $v^{\otimes n}$ with nonzero coefficients is independent. Otherwise a basis of the list would give a minimum support spanning an extra word.
* A **pivot** is a change on two words that differ in one slot only. Replace one letter by the negative sum of the other two letters. Keep the other word and adjust its coefficient. The span is unchanged. Independence is preserved, and any zero coefficient permits a shorter representation.

## 2. Lengths one through four

We have $R_1=2$, and $R_2=3$ by the contraction bound and $v^{\otimes2}=(1-z)aa-bb+zcc$. At length three translate a word to $000$ and check the $\binom{26}{5}=65780$ possible six-word supports containing it. Any smaller independent solution could be extended to an independent six-word support since the dictionary spans. Such an extension would have a zero coefficient. The scan finds no zero coefficient and 186 independent solutions, in nine orbits. Thus $R_3=6$. It follows that $R_4\ge9$, with equality by tensoring the two-letter solution.

At length four we need all independent nine- and ten-word solutions with no zero coefficients. In a fixed slot call a largest group $B$. Its size $k$ is three or four, respectively, since the contraction killing it needs six terms. Fix $A-C$ using the nine length-three orbits. For each split of its six terms between $A,C$ with $6-k\le |C|\le k$, enumerate all independent $k$-subsets of the 27 tail words that span $zV+C$. This is the required $B$. The test uses a basis of normals to each subset. A bit set for each normal records which targets it annihilates.

Score a coefficient $+1$ if it is one of $1,z^2,z^4$, $-1$ if it is one of their negatives, and zero otherwise. Sum the scores over a solution. At even length the score is invariant under the stated symmetries.

| Length four | Orbits | Score distribution |
| --- | ---: | --- |
| Nine words | 4 | All have score 9 |
| Ten words | 96 | 61 have score 6, 26 have score 3, 9 have score 0 |

The verifier adds each unused dictionary word in turn to each minimum representative and checks that independence is preserved. Thus all minimum supports are closed.

## 3. Fifteen words at length five

The contraction bound gives $R_5\ge14$. A 14-word solution would have group sizes $(5,5,4)$ in any slot. Set $|C|=4$. Both $A-C$ and $(B-C)/z$ have nine terms. A common tail from $C$ would have positive score in both, impossible since multiplication by $z$ flips the sign. The same argument rules out $(6,6,3)$ for a 15-word solution.

Consider $(|A|,|B|,|C|)=(5,6,4)$. Groups $B,C$ cannot share a tail. Pivoting the $C$ letter into $A,B$ would give $(6,6,3)$ or a shorter solution. Hence the two contractions have nine and ten distinct words, respectively. The latter is independent by closure. The matching test on all nine- and ten-word orbits finds no pair with four matches.

It remains to consider $(5,5,5)$. No two groups can share a tail because a pivot would give an excluded pattern. Each contraction is an independent ten-word solution. Their three scores sum to zero. In fact every original term occurs twice, with multipliers of opposite score, as one sees from the three displayed contractions. All three scores are nonnegative, so they are all zero.

Match the nine score-zero orbits against one another. We require exactly five common tails, all with the prescribed ratio. Reconstruct $A,B,C$ and solve on the resulting support. Up to symmetry there is exactly one solution, so $R_5=15$. Its support is closed by the same extra-column test as before.

## 4. Twenty-four words at length six

The lower bound is initially 23. The only possible sizes at 23 are $(8,8,7)$. Taking $|C|=7$ gives two 15-word contractions that must have seven matches. The maximum over all relative symmetries is six. The verifier also reconstructs a 24-word solution from six matches, proving $R_6=24$. This completes the proof of all six minima.

## 5. The 16-word supports needed for the classification

Here we classify **independent** 16-word expansions at length five, again requiring nonzero coefficients. Call the largest group in a chosen slot $B$ and take $|A|\ge |C|$. Its size $k=|B|$ is six or seven. At seven, $A-C$ is minimal. At six, if $A,C$ share a tail, pivot one into $B$ and the other group. The coefficient in the other group cannot vanish, since equal original coefficients would cancel in $A-C$ and leave at most eight terms. So one pivot takes us to the seven case. It suffices to enumerate disjoint $A,C$ and check that all pivots with nonzero coefficients are accounted for.

With no repeated tail, $A-C$ is an independent solution of size $16-k$ by closure. Each split gives a target $D=zV+C$ for the expansion of $B$ in $k$ words of length four. There are 90,180 cases before filtering, counting both orientations in the search.

**Contraction filter.** In each slot of $D$ write the two slices as $x,y$ in the basis $a,b$. The contractions killing the three letters have values $y,x,x-y$, up to sign. For each value compute its minimum word count truncated at five. Enumerate all independent supports of sizes one through four on the 27 words of length three, checking membership by normals, with zero handled separately. Let the three truncated values be $r_0,r_1,r_2$. If an expansion of $D$ has counts $p_0,p_1,p_2$ in this slot then
~~~math
 \sum_i p_i=k,\qquad r_i\le k-p_i,\qquad \sum_i r_i\le2k.
~~~
Checking the last inequality at all four slots leaves 1,812 cases.

**Completing the support.** For each surviving case the verifier finds one slot with the following property. For every feasible triple of counts there is an index $d$ with $r_d=k-p_d\le4$. The verifier explicitly checks this condition. The contraction killing $d$ is minimal. Enumerate all its minimum expansions and all splits according to the two surviving counts. This determines those two groups completely.

More explicitly put $(G_0,G_1,G_2)=(x,y,0)$ and take $l=d+1,\ h=d+2$ modulo three. The two surviving groups $U_l,U_h$ have difference $G_l-G_h$. Split the expansion of this difference, negating the terms assigned to $U_h$. The missing group is now $U_d=G_d-G_h+U_h$. The verifier checks $1\le p_d\le4$ throughout, so the same support table gives every possible independent expansion of $U_d$. Independence of all three groups separately is necessary for an independent full expansion.

Solve each reconstructed support and keep independent 16-word solutions with no zero coefficient. There are 43 orbits. Pivoting at every pair differing in one slot leaves this list unchanged whenever all coefficients remain nonzero.

## 6. The three minimum orbits at length six

In any one slot the three possible patterns give the following two shortest contractions. Label the groups so that $C$ is smallest and $B$ largest.

| Sizes in decreasing order | Contraction sizes | Required matches | Orbits found |
| --- | --- | ---: | ---: |
| 9, 9, 6 | 15, 15 | 6 | 1 |
| 9, 8, 7 | 15, 16 | 7 | 1 |
| 8, 8, 8 | 16, 16 | 8 | 3 |

For the first row the two contractions are minimal, so each tail of $C$ occurs in neither other group. Every pair reaching six matches has exactly six common words. In particular it has no further overlap between $A,B$. For the second row, an overlap between $B,C$ would give the first row by pivoting the $C$ word into $A,B$. The first row has no pair of words differing at one slot anywhere, as checked by the verifier. Such a pivot is reversible, so this is impossible. The second contraction is therefore independent by closure. The same reasoning rules out any overlaps for the third row, since a pivot would give the second row. The verifier checks at each cutoff that the number of common words and the number of matches are exactly the required count.

Taking the union gives three orbits, since the first two rows already occur in the third with another choice of slot. No orbit has a pair differing at one slot. All three have 18 coefficients of score $-1$ and six of score zero. In every two slots, among the 18 negative units each ordered pair of letters occurs exactly twice. This property is invariant under the symmetries at length six.

## 7. Why 37 words fail at length seven

Suppose a solution had at most 37 words. In each slot cycle a most frequent letter to $b$. Killing $b$ leaves at most 24 terms, and hence exactly 24 since $R_6=24$. These contractions are already independent. At any surviving word the coefficient in the contraction is the original coefficient for $a$, and its negative for $-c$.

Contract the first slot. By the two-column property there is a negative unit with $a$ in the second slot and $-c$ in the third. Its original word survives contraction of the second and of the third slots as well. These two contractions give it opposite coefficients, both units. One has score $+1$, impossible in a minimum six-letter expansion. Thus $R_7\ge38$.
