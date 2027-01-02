# Adding a second list to the nearest products

Work in the local Clifford frame where $T$ becomes
~~~math
 h=\sqrt F (|0\rangle+(\sqrt2-1)|1\rangle),\qquad
 F=\cos^2(\pi/8),\qquad \xi=1/F.
~~~
The two nearest stabilizer rays are $0,+$. Write $`\mathcal A=\{0,+\}`$ and $`\mathcal B=\{1,-,{+i},{-i}\}`$. The letters denote unit vectors. For the projection estimates use
~~~math
 y_k=F^{-k/2}h^{\otimes k},\qquad
 y_1=\frac{|0\rangle+|+\rangle}{1+1/\sqrt2}.
~~~

**Theorem.** Take any list of words over $`\mathcal A`$. Add a second list of product stabilizers. Fix a set of $k$ sites. Every added word uses a letter of $`\mathcal B`$ on each of those sites and a letter of $`\mathcal A`$ elsewhere. Let $j$ count how many of the $k$ sites use all four letters of $`\mathcal B`$ across the second list. For the combined span $V$ we have
~~~math
 \|P_V h^{\otimes n}\|^2\le F^n\dim V
 \qquad\text{if}\qquad
 k\le64 \quad\text{or}\quad j\le k/4+19.                     \tag{1}
~~~
In particular one can add **any single product stabilizer** to any list of nearest products. For longer lists with the same set of changed sites, three letters per changed site are always allowed. There is no bound on the number of words.

[Section 6](#6-a-second-list-that-can-contain-entangled-states) gives a separate criterion for a second list that can include entangled stabilizers.

Any strict violation of (1) would improve the unrestricted approximate upper exponent by [S41671](../../ledger/cards/S41671-approximate-rank-of-T-powers-is-the-capture-normalised-rank.md). These results exclude two families of possible violations. The unrestricted exponent remains open.

## 1. Discarding sites where both lists use nearest letters

Take an independent sublist spanning $V$. We may count its terms throughout. It suffices to prove the inequality with the list length on the right.

On a site with only the two nearest letters set $`c=1/\sqrt2`$. If $`f=|0\rangle f_0+|+\rangle f_1`$, then
~~~math
 \|f\|^2=(1-c)(\|f_0\|^2+\|f_1\|^2)+c\|f_0+f_1\|^2,
 \qquad
 \langle y_n|f\rangle=\langle y_{n-1}|f_0+f_1\rangle .
~~~
Suppose the desired bound holds on the remaining sites for the lists of lengths $`m_0,m_1`$ and their concatenation. By Cauchy–Schwarz the squared overlap is at most $`(m_0+m_1)(\|f_0\|^2+\|f_1\|^2)`$, and by concatenation it is at most $`(m_0+m_1)\|f_0+f_1\|^2`$. Take the displayed weighted average. This proves the reduction and, down to the scalar case, the bound for the first list alone. This is the erasure argument of [S41670](../../ledger/cards/S41670-product-dictionary-plus-plus-i-capture-of-T-powers-is-subadditive.md).

It remains to work on the $k$ changed sites. Write $U,W$ for the spans of the first and second lists, of lengths $m,b$. We can assume $b>0$ and $`m+b<\xi^k`$, since $`\|y_k\|^2=\xi^k`$. For $`k\le4`$ this leaves at most one term. The overlap of any one product with $`y_k`$ has modulus at most one. For the rest of the proof take $`k\ge5`$.

## 2. A projection estimate for two lists

For a list of $L$ product vectors, fix the first site. Choose vectors $`z_i`$ with $`\sum_i z_i z_i^*=I`$ and let $`d_i`$ be an upper bound on the fraction of terms that survive contraction against $`z_i`$. For a positive exponent $q$ put
~~~math
 N=\sum_i d_i^{-q} z_i z_i^*,\qquad Z=N^{-1}.
~~~
We can first use positive bounds on empty branches and take limits at the end. The operator $Z$ depends only on the local data of the list. With a single local letter $a$, using the orthogonal basis $`a,a^\perp`$ gives $`Z=aa^*`$ in the limit.

Suppose the two lists use exponents $q,s$ and give matrices $`Z_U,Z_W`$ on the chosen site. A bound $`\operatorname{tr}(Z_UZ_W)\le D`$ costs a factor $D$ in the estimate for squared inner products. More precisely, if the same upper bounds $`D_i`$ on each site hold for every pair of surviving sublists, then
~~~math
 \|P_U P_W\|^2\le m^q b^s\prod_i D_i.                         \tag{2}
~~~

To prove the step take $`f\in U`$, $`g\in W`$ and $`M=\operatorname{Tr}_{\rm rest}(|f\rangle\langle g|)`$. By matrix Cauchy–Schwarz,
~~~math
 |\langle g|f\rangle|^2=|\operatorname{tr} M|^2
 \le\operatorname{tr}(Z_U Z_W)
       \|N_U^{1/2}M N_W^{1/2}\|_F^2.
~~~
If the two sets of tests are $`z_i,w_l`$ with surviving fractions bounded by $`d_i,e_l`$, the squared norm on the right is
~~~math
 \sum_{i,l} d_i^{-q} e_l^{-s}
 |\langle g_{w_l}|f_{z_i}\rangle|^2.
~~~
Here $`f_z=(\langle z|\otimes I)f`$, and similarly for $g$. The induction hypothesis on each inner product gives factors $`(m d_i)^q(b e_l)^s`$ and the remaining $`D_i`$ factors. The fractions cancel. Sum the squared norms by the two resolutions of the identity. This proves (2), starting with scalars. To bound $`\|P_W y_k\|^2`$, use one word $`h^{\otimes k}`$ on the other side and multiply the result by $`\xi^k`$.

## 3. The one-site matrices

Let $`p_i`$ be the fraction of entries with letter $`a_i`$ on this site. Write $`P_i=a_i a_i^*`$ and $`Q_i=I-P_i`$. Choose nonnegative weights with $`\sum_i w_i Q_i\preceq I`$. Use the tests with matrices $`w_i Q_i`$ and any rank-one splitting of the positive remainder. The survival bounds are $`1-p_i`$ for the first tests, and one for the remainder. Then
~~~math
 l_i=w_i((1-p_i)^{-q}-1),\quad
 S=\sum_i l_i,\quad
 H=\sum_{i<j}(1-|\langle a_i|a_j\rangle|^2)l_i l_j,\qquad
 Z=\frac{I+\sum_i l_i P_i}{1+S+H}.                            \tag{3}
~~~
Indeed $`N=I+\sum_i l_iQ_i`$ has determinant $1+S+H$ and the numerator of $Z$ is its adjugate. A fraction one can be treated by a limit.

### The nearest letters

Use $q=71/40$ and weight $1/(1+c)$ on each of the two tests. The sum of the two unweighted $`Q_i`$ has largest eigenvalue $1+c$. For $`p\in(0,1)`$,
~~~math
 (p^{-q}-1)((1-p)^{-q}-1)\ge(2^q-1)^2.                       \tag{4}
~~~
The logarithmic derivative is nonpositive for $`p\le1/2`$ because
$`(1-p)^{q+1}-p^{q+1}\le1-2p`$ there. The function on the left of this last inequality is convex on the half interval and agrees with the right side at both endpoints. Symmetry gives (4).

By $`2^q>1/(1-c)`$, (4) gives $`H=l_0l_+/2\ge1`$, so $`\operatorname{tr} Z_U\le1`$. Normalize $`Z_U`$ by its trace and write it as $`(I+v_X X+v_Z Z_{\rm P})/2`$, using the Pauli matrices $`X,Z_{\rm P}`$. Both coefficients are nonnegative. Also
~~~math
 v_X+v_Z=S/(2+S)\ge2(1-c)>117/200=:\gamma .
~~~
Indeed $`l_0l_+\ge2`$ gives $`S\ge2\sqrt2`$. A singleton nearest letter and the projector $`hh^*`$ meet the same requirements.

### The four remaining letters

Use (3) with exponent $s$ and subscripts $`1,-,{+i},{-i}`$. Taking the trace against the normalized first matrix gives
~~~math
 \operatorname{tr}(Z_U Z_W)
 \le\frac{2+S-v_Z l_1-v_X l_-}{2(1+S+H)}.
~~~
The Y eigenstates have zero X and Z coordinates. Thus a sufficient condition for a factor $r/2$ in (2) is
~~~math
 r(1+S+H)\ \ge\ 2+S-\gamma\min(l_1,l_-).                     \tag{5}
~~~
It applies to $`hh^*`$ as well. Missing letters can have fraction zero.

| Allowed letters | $s$ | Weights in the indicated order | $r$ |
|---|---:|---|---:|
| $1,-$ and either Y eigenstate | $121/50$ | $0.4226,0.4226,0.4226$ | $1$ |
| Either real letter and both Y eigenstates | $121/50$ | $1/3,2/3,2/3$ | $1$ |
| All four | $121/50$ | $0.31,0.31,0.47,0.47$ | $28/25$ |
| All four | $57/20$ | $0.31,0.31,0.47,0.47$ | $1$ |

All decimals here are exact. The largest eigenvalue of the weighted sum of $`Q_i`$ in the three different weight choices is respectively
$`0.4226(3+\sqrt3)/2`$, $1$ and $0.47+0.31(1+c)$. Each is at most one. For the first two rows pad a shorter alphabet to three letters. For a given site we may keep a row valid for its original alphabet through all restrictions.

## 4. Verifying the local inequalities

[verify_two_lists.py](verify_two_lists.py) checks (5) by integer comparisons. If $`p=\max_i p_i\ge4/5`$, then
~~~math
 H\ge\tfrac12(0.31)^2 ((1-p)^{-s}-1)s(1-p)>1.
~~~
Use all terms involving a largest fraction, and $`(1-u)^{-s}-1\ge su`$ on the others. The lower bound increases with $p$ and $s$, so it suffices to check $4/5$ and $121/50$.

For the remaining simplex the left side of (5) minus the right side is nondecreasing in every $`l_i`$, since $`r\ge1`$. The script covers the scaled fractions by boxes with integer endpoints in $[0,4M/5]$, where $`M=5\cdot2^{17}`$. It imposes the sum $M$ by tightening each endpoint. At lower endpoint $x$ it bounds $`(1-x/M)^{-s}-1`$ below by $a/U$ with $`U=10^7`$. For $s=l/d$ the only check needed for this lower bound is
~~~math
 (a+U)^d (M-x)^l\le U^d M^l .
~~~
An unproved box is split across a longest interval, with both children containing the split point. This proves the continuous inequalities, including boundary points. The four rows close in 4,325, 153, 42,338 and 243,418 boxes, respectively.

## 5. From the angle to capture

Here is the step used to combine the two lists. Suppose
~~~math
 \|P_U y_k\|^2\le m,\qquad
 \|P_W y_k\|^2\le b\theta,\qquad
 \|P_U P_W\|^2\le J .
~~~
It suffices that
~~~math
 \sqrt{\theta}+\sqrt{(1+m/b)J}<1.                              \tag{6}
~~~
Indeed $`U+W=U\oplus(I-P_U)W`$ is an orthogonal sum. For unit $`g\in W`$,
~~~math
 \|(I-P_U)g\|^2\ge1-J,\qquad
 |\langle y_k|(I-P_U)g\rangle|\le\sqrt{b\theta}+\sqrt{mJ}.
~~~
The second summand therefore captures at most $b$ if
$`(\sqrt{\theta}+\sqrt{mJ/b})^2+J\le1`$. The Euclidean triangle inequality gives this from (6). The proof includes $U=0$, with $J=0$.

Use $R$ for the product of the $r$ factors. Equations (2) and (5) give
~~~math
 J=2^{-k}R m^q b^s,\qquad
 \theta=(\xi/2)^k R b^{s-1}.
~~~
By $`m+b<\xi^k`$ the left side of (6) is at most
~~~math
 \sqrt R\left[
   \left(\xi^s/2\right)^{k/2}
   +C_s\left(\xi^{q+s}/2\right)^{k/2}\right],
 \qquad C_s=\left(t^q(1-t)^{s-1}\right)^{1/2},
 \quad t=\frac{q}{q+s-1}.                                     \tag{7}
~~~
Here $t$ maximizes $`u^q(1-u)^{s-1}`$ on the unit interval.

* For $`5\le k\le64`$ use $s=57/20$ at every site. Then $R=1$ and (7) is bounded by $`0.88610^k+0.28481(1.019798)^k`$. This convex function is below one at both endpoints.
* For $`k\ge65`$ use $s=121/50$ and $`R=(28/25)^j`$. If $`j\le k/4+19`$, (7) is at most $`(28/25)^{19/2}(0.869^k+0.334)<1`$. In particular $`(28/25)^{1/4}\xi^{q+s}<2`$.

This proves (1). The script verifies each rounding by clearing powers using $`\xi<1.171573`$.

## 6. A second list that can contain entangled states

Keep the first list. On the $k$ specified sites allow any list of unit vectors $`g_1,\ldots,g_b`$ with
~~~math
 \lambda_{\min}(\operatorname{Gram}(g_i))\ge(24/25)^2,\qquad
 |\langle a|g_i\rangle|\le 2^{-0.435k}
 \quad\text{for every word } a\in\mathcal A^k.                 \tag{8}
~~~
Outside the specified sites, keep the nearest-letter products. Then (1) holds for every $`k\ge5`$ without any condition on $j$. In (8) the Gram matrix refers to the restrictions to the $k$ sites. Each sublist inherits the same lower eigenvalue bound, so Section 1 applies. For example the second list can consist of a fixed product of two-qubit singlets tensored with distinct Y-basis words on the remaining sites. A singlet has maximum overlap $1/2$ with a two-site nearest product.

We record the conditioning fact behind this estimate. For a list of $m$ distinct nearest words with coefficients $`a_i`$,
~~~math
 \sum_i|a_i|^2\le m^q\left\|\sum_i a_i s_i\right\|^2,
 \qquad q=71/40.                                             \tag{9}
~~~
This is the split argument of [S44380](../../ledger/cards/S44380-two-letter-product-lists-are-their-own-polynomial-stabilizer-frames.md) with (4). The sharp two-letter exponent in [S44460](../../ledger/cards/S44460-block-product-lists-with-independent-letters-are-their-own-polynomial-frames.md) already implies (9). To see the constants, split the list by the first letter, with proportions $p,1-p$ and suffix vectors $`f_0,f_1`$. Write the norm squared as in Section 1. If the smallest Gram eigenvalue for shorter lists of length $r$ is at least $`r^{-q}`$, the two individual terms have bounds using lengths $mp,m(1-p)$. For $`f_0+f_1`$ merge identical suffixes and use the bound $`m^{-q}`$ on the resulting list. After multiplying by $`m^q`$ and subtracting the squared coefficient norm, a suffix present in both halves leaves a two-by-two matrix with diagonal
~~~math
 (1-c)(p^{-q}-1),\qquad (1-c)((1-p)^{-q}-1)
~~~
and off-diagonal $c$. Its determinant is nonnegative by (4). A suffix in only one half leaves a nonnegative diagonal. A single first letter can be removed. This proves (9) from the scalar case.

Put $`\epsilon=2^{-0.435k}`$. Since the sum of the positive coefficients of $`y_k`$ in the nearest basis is $`\xi^k`$, every $`|\langle y_k|g_i\rangle|`$ is at most $`\epsilon\xi^k`$. By (8), (9) and Cauchy–Schwarz on the two coefficient lists we may take
~~~math
 \sqrt{\theta}=(25/24)\epsilon\xi^k,\qquad
 \sqrt J=(25/24)\epsilon\sqrt{b m^{1+q}} .
~~~
Use $`m\le\xi^k-1`$ in (6). It is enough to show
~~~math
 0.867^k+(1-\xi^{-k})^{(1+q)/2}0.9974^k<24/25 .
~~~
The script verifies this for $`5\le k<40`$. For larger $k$ drop the middle factor and check both decreasing powers at $40$.

## Reproduction

From this directory run
~~~sh
python3 verify_two_lists.py
~~~
The verifier uses the Python standard library. It checks the scalar inequalities in Sections 3–6. The projection and induction arguments are given above.
