# Seven pairs need at least 39 words in Bevins’s dictionary

Let $`R_n`$ be the minimum length of a sum of product words in the three letters $a,b,-a-b$ equal to $`v^{\otimes n}`$, where $v=a+zb$ and $`z=\exp(\pi i/3)`$. Allow arbitrary complex coefficients. We prove

~~~math
 R_7\ge39,\qquad R_8\ge59 .
~~~

These are lower bounds in a fixed dictionary. Stabilizer rank allows other states. The result rules out one way of improving the exact upper exponent for the face state. A 38-word identity followed by the substitution of [Tang et al., Appendix E](https://arxiv.org/pdf/2612.26983#page=29) would give $`(\log_2(38/3))/10<0.366297`$. Direct substitution at 39 gives $0.370044$ to six places. The [graph construction in PR 241](https://github.com/unitaryfoundation/stabrank-research/pull/241) already gives $`c_F<0.36750482`$. The [next classification](FACE_26.md) rules out both 39 and 40, giving 41 and 62 as lower bounds for seven and eight pairs.

## The obstruction

The [classification through six letters](FACE_RANK.md) gives $`R_6=24`$ and $`R_7\ge38`$. We extend the classification to independent length-six supports of size 25 with all coefficients nonzero. The score of a coefficient is $1$ on $`\{1,z^2,z^4\}`$, $-1$ on $`\{z,z^3,z^5\}`$ and zero elsewhere. The total score is invariant under the symmetries at even length.

| Size | Total score | Classes |
|---:|---:|---:|
| 24 | −18 | 3 |
| 25 | −18 | 20 |
| 25 | −15 | 34 |

Suppose 38 words suffice. Choose such an expansion maximizing the number of positions where some digit occurs 14 times. No digit occurs more often, since killing it must leave at least 24 terms.

At most two positions attain 14. Indeed, if three do, translate the digits in those positions to put the frequent digit at $b$ and rescale the expansion. Killing $b$ in any of the three positions gives a 24-word identity at length six. By [Section 6](FACE_RANK.md#6-the-three-minimum-orbits-at-length-six), its 18 negative units contain each ordered digit pair twice in every pair of positions. In the first contraction take a negative unit with $a$ and $-a-b$ at the other two positions. Its original word survives both other contractions with opposite signs. One of them then contains a positive unit, which is impossible.

Choose a position without a 14. The group sizes are $13,13,12$. Translate so the smallest group is at $-a-b$. Call the three tail sums $A,B,C$ in digit order. With $`V=v^{\otimes6}`$ we have

~~~math
 A-C=V,\qquad (B-C)/z=V .
~~~

No tail in $C$ can occur in $A$ or $B$. If it did, split that term using $-a-b$. Either the number of terms drops, or the other group of 13 grows to 14 with the other positions' counts unchanged. Both contradict the choice.

The two displayed expansions have 25 distinct terms each. They are independent. A dependence would allow a reduction to 24 with the omitted word in the span of a minimum support. The verifier checks that no minimum six-letter support contains an extra word in its span.

At each of the twelve common terms from $C$, the coefficients $u,w$ satisfy $u=zw$, so the two scores cancel. This leaves at most 26 units of negative score. The table requires at least 30, a contradiction. Finally $`2R_8\ge 3R_7`$ by summing the three one-position contractions.

## Enumerating the 25-word supports

Use the symmetries and pivots of [Section 1](FACE_RANK.md#1-normalization-and-contractions). Write $`V=v^{\otimes5}`$ for this part. In any position the largest group has size $r=9$ or 10 because $`R_5=15`$. Move one such group to $b$. As before write $A,B,C$ for the tail sums.

If $A$ and $C$ have a common term, pivot one of the two terms to $b$. There cannot be three terms with this tail since the original support was independent. A zero coefficient would leave a minimum solution with the removed word in its span. This is impossible by closure at length six. Thus the pivot gives a size-10 group and no overlap in the surviving contraction, since that contraction now has 15 terms. We check all inverse pivots on the recovered classes.

So it suffices to consider a disjoint contraction $A-C=V$ with $25-r$ words. It is independent by minimality or by closure at length five. It belongs to one of the 44 classes already known. Any symmetry of this tail can be applied to the full expansion. For reflection, negate all six digits, conjugate, and translate the first digit so $b$ stays put. This exchanges $A,C$ and all splits are tested.

For each representative and each split into two groups of sizes at most $r$, form the missing target

~~~math
 B=zV+C=zV-\sum_{j\in I}c_j\,\ell_{w_j}
~~~

where $I$ selects the tails assigned to $C$ and $`c_j`$ is the coefficient in $A-C$.

| Stage | Count |
|---|---:|
| Allowed splits of one size-15 and 43 size-16 representatives | 1,566,136 |
| Surviving the first contraction test | 697 |
| Independent solutions after completing the missing group, before symmetries | 1,558 |
| Classes after symmetries and all inverse pivots | 54 |

### First test

For a tensor $T$ write $`T_i`$ for the contraction of one slot against the functional whose values on digits $i,i+1,i+2$ are $0,1,-1$ in cyclic order. If $`q_i`$ are lower bounds on the costs of $`T_i`$, use the bound

~~~math
 \max\left(\max_i q_i,\ \left\lceil\frac{q_0+q_1+q_2}2\right\rceil\right).
~~~

Every word survives twice. Start at a scalar with zero for zero and one otherwise. Recurse on every slot and take the maximum.

For two slots, also use the following test for cost at least four. Let $`t_{ij}`$ denote the nine scalar contractions. If at most three words suffice, their positions lie in a row and a column or on a permutation. In the first case one $`t_{ij}`$ vanishes. In the second case $`t_{0,\pi(1)}-t_{1,\pi(0)}=0`$ for that permutation $`\pi`$. This follows on each of the three words $`(j,\pi(j))`$, since relabeling the three cyclic functionals changes all their signs together or none. If all fifteen tests fail, we can use four.

The Python screen tests all splits of one representative at once. It packs one byte per split in a nonnegative integer. For a signed scalar coordinate a bias of 128 puts zero at the high bit. A check on the input coefficients bounds every signed value in magnitude by 127, including differences of contractions. In the lower-bound calculation the counts fit in seven bits, so taking maxima and rounded half sums leaves the bytes independent.

### Completing the missing group

At three slots enumerate the independent supports of at most four words by the normal-vector test of [Section 5](FACE_RANK.md). A miss gives a lower bound of five. Propagate the estimates from three slots to four and five by the contraction inequality.

At a target with $k$ words, try every triple of digit counts $`n_i`$ in a selected slot satisfying $`\sum n_i=k`$ and $`k-n_i\ge q_i`$. For every feasible triple the program requires a tight direction $`k-n_i=q_i`$. Such a slot exists in every surviving branch. Indeed, the sum of the slacks is $`2k-\sum q_i`$, and the program selects a slot with total slack at most two. In each tight contraction every surviving word is needed. Its support is independent, without repeated tails.

Enumerate that contraction recursively and split its terms between the surviving two groups with the prescribed counts. A second contraction then determines the target of the missing group. Recurse on it as well. Each group is independently supported because the full support is independent. At three slots all requested sizes are at most four. Coefficients are recovered in rational coordinates in $1,z$ and checked in every coordinate. Integrality is a consequence of the output.

### An extra check

Normalize each coefficient $u$ at word $w$ to $`u z^{-2\sum_j w_j}`$. Translations and permutations preserve these labels. Reflection at length six conjugates all of them. For every pair of classes and both orientations, compare their multisets after multiplying the second by $z$. The maximum intersection size is six, even if the word positions are ignored.

## Reproduction

Run from the repository root with Python 3.10 or later. The verifier regenerates all inputs and tests every step. The optional output lists the 54 supports in base-three lexicographic indexing starting at zero.

~~~sh
python3 -u scripts/run_capped.py --gib 1 --floor 10 \
    attacks/auto-S47962-cat-contraction/verify_25.py --output /tmp/six-25.txt
~~~
