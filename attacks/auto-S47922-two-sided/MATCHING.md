# Matching the marks with a bias

A word of small marked weight is more likely to put its few ones on some marks than on others. This happens on both sides. A uniform matching sometimes pairs two such positions and makes it easier for the words to agree. We can make those pairs less frequent.

The change raises the exponent in [TILTS.md](TILTS.md) from $0.0086838140116\ldots$ to
~~~math
 c=\frac{6263396905471127139373}{721272336322200000000000}
   =0.0086838169025\ldots .
~~~
The gain comes from $0.016\le t\le0.03$. Elsewhere we only need to bound the cost of changing the matching law. The code, covers and directions are the same as in TILTS.md.

## 1. The distribution on matchings

Keep $N=600m$ marks on each side. In each block give the first 12 marks of the order in [marks.cpp](marks.cpp) tag $-1$ and the last 12 tag $+1$. The extra mark in the blocks of size 25 has tag zero. Write $u_i,v_i$ for the two tag lists. With respect to the uniform matching law, use density proportional to
~~~math
             W(\pi)=\prod_{i=1}^N (1-\gamma u_i v_{\pi(i)}),
             \qquad \gamma=19/500 .
~~~
This law is fixed before choosing the words, their common marked weight $j$ or the covering parameters. All factors are positive. The normalizer is at least one. In fact, with $e_s$ the elementary symmetric polynomial,
~~~math
 \mathbb E W=\sum_{s=0}^N
    \frac{(-\gamma)^s e_s(u)e_s(v)}{\binom Ns}\ge 1 .
~~~
The generating polynomials of the two lists are powers of $1-z^2$. The odd terms vanish and the even terms have the same sign on the two sides.

We estimate expectations under the uniform law, with the extra weight $W$. Partition the positions into matching classes. In the tails these are the ones and zeros. In the middle they are the ones, the first designations, the returns and the remaining zeros. Include any returns later ignored in mode 0. On a class $i$ of size $n_i$ write $S_i,T_i$ for the left and right tag sums.

For a fixed word pair impose equality and reveal both sets of positions of each class, without revealing individual pairs. Under the uniform law, there remain independent uniform bijections within the classes. For the middle, fix the order of the blocks and use independent uniform orders of the marks within each block. The first left selection uses only the left zero blocks. The selection of right blocks uses only the right zero blocks and the **counts** of designations in the blocks. The level and the set to return on the right are known before exposing their inverse image. Thus every bijection respecting the revealed sets gives the same observations. These auxiliary orders can be included in the first moment and fixed with the matching.

Conditionally on these sets,
~~~math
 \mathbb E[W\mid\text{sets}]
 \le \operatorname{poly}(m)\exp\left(-\gamma\sum_i\frac{S_i T_i}{n_i}\right). \tag{1}
~~~
Omit empty classes throughout. In a class, draw the right tags independently with their empirical frequencies. Conditioning on the exact histogram gives the uniform permutation and costs at most a polynomial by the multinomial type bound. Before conditioning the expectation is the product of $1-\gamma u_j T_i/n_i$ over its left positions. Apply $1-x\le e^{-x}$. There are at most four classes.

## 2. A general bound for the change of law

We will apply (1) to sums of nonnegative block weights. In [Section 16](README.md#16-matching-between-types) evaluate the two polynomials at $vt,t/v$ before dropping the marked-weight constraints. In the middle use the analogous block weights in [TILTS.md, (3)](TILTS.md#4-two-polynomials-per-level). Normalize each block weight to a probability when estimating the cost of (1). The verifier takes upper bounds on the positive weights **before** this normalization.

For a block of at most 25 positions let $I_j$ be the class of slot $j$ and $u_j$ its tag. Set
~~~math
 \mu_i=\frac{\mathbb E\sum_{j:I_j=i}u_j}{\mathbb E\#\{j:I_j=i\}} .
~~~
A class with zero expected count can be dropped. For all real $h_i$,
~~~math
 \mathbb E\exp\left(\sum_j
  \left[h_{I_j}(u_j-\mu_{I_j})-\frac{25}2h_{I_j}^2\right]\right)\le1 .       \tag{2}
~~~
For a block of size $p$, convexity bounds the left side by the expectation for one uniformly chosen slot with its exponent multiplied by $p$. Given its class the tag has mean $\mu_i$ and lies in $[-1,1]$. Hoeffding's lemma gives (2) since $p^2\le25p$. No independence of the slots of a block is used.

For independent blocks, first fix the aggregate class counts for each group with the same centers, and fix the aggregate tag sums. This costs only a polynomial for a fixed number of groups. Write $\bar\mu_i$ for the average center weighted by the fixed counts. Multiply (2) and take $h_i=(S_i-\bar\mu_i n_i)/(25n_i)$. The mass of the specified totals is at most
~~~math
       \exp\left(-\sum_i\frac{(S_i-\bar\mu_i n_i)^2}{50n_i}\right) .
~~~
Do the same on the right with centers $\bar\nu_i$. Using $-ST\le(S^2+T^2)/2$ in (1) and maximizing each quadratic separately gives the following bound on the extra factor, up to a polynomial.
~~~math
 \exp\left(P\sum_i n_i(\bar\mu_i^2+\bar\nu_i^2)\right),
 \qquad P=\frac{\gamma}{2(1-25\gamma)}=\frac{19}{50}.                   \tag{3}
~~~

### Applying (2) after the two selections

The two selections require care since the events defining the classes are dependent. Use the following order of summation.

1. Fix the two sets of zero blocks. In the middle, also fix the counts in the zero blocks of each designation and return. Keep all the restrictions on the totals for now. Within a zero block the classes are exchangeable. This follows from the independent orders and the two uniform subsets in TILTS.md. It remains true in a partly used block. Conditional on these counts the partitions within different zero blocks are independent. Their centers are zero by the tag balance in each block. Thus (2) applies with zero centers even if the cover has chosen particular blocks.
2. On the remaining, nonzero blocks apply the independent-trial comparisons of TILTS.md with the exponential factors of (2) inserted. At fixed counts these additional factors are nonnegative. The first designation on the right and the return on the left are the only random trials on these blocks. In particular a nonzero left block cannot be selected first, and a nonzero right block cannot send a return. Insert the same shortfall and band multipliers as before, then drop restrictions in the nonzero-block sums. Their tilted block weights now multiply. Use (2) for each, with the nonzero-block centers computed below.
3. Sum the zero-block counts with their original comparison weights. In step 1 the exponential factor of (2) averaged to at most one conditionally on those counts. The remaining sum is exactly bounded by the old binomial averages, including the $a-h$ left zero blocks outside the selected set. Sum over the zero sets with their weights. There is no union bound over zero sets or over per-block counts. Only the **aggregate** counts for zero and nonzero blocks and the aggregate tag sums are charged polynomial factors.

Equivalently, for fixed aggregate data the product of the tests (2) is constant on that event. Retain the event until its value has been taken out of the sum, then bound the weighted exponential moment as above. All previous coefficient and entropy multipliers remain valid. In the tails there are no selections and one uses the full block law directly in (2).

### Computing the centers

Write $f_b$ for the coefficient of $t^b$ in the appropriate unnormalized polynomial, and $p$ for the number of marks. For a block word let $B$ be the marked weight and $Z$ the sum of the tags on its marked ones. At fixed $B=b$ the weights on words are proportional to $q^{|w|-b}$ except for the zero word. Write $m_b$ for the corresponding mean of $Z$. We have $m_0=m_p=0$.

In a tail the two centers are the ratios of $\sum_b f_b m_b t^b$ to $\sum_b f_b b t^b$ and of its negative to $\sum_b f_b(p-b)t^b$. At $j=0,N$ all the class sums vanish. In the middle compute the means on nonzero blocks. In bounding their absolute values one can discard the $b=0$ terms in both numerator and denominator since they have zero tag sum in expectation. This also removes the zero word.

The ones use the same ratio as before with this deletion. For the two classes of zeros, let $e$ be the trial probability and $V_s$ the corresponding nonzero weight for $s$ successes, including the exponential tilt. Define $U_a(k)=\mathbb E_{s\sim\mathrm{Bin}(a,e)}V_{s+k}$. Multiply each term of both sums for the zero center by
~~~math
         U_{p-b-1}(k)/U_{p-b}(0),
         \qquad k=1\text{ for success},\quad k=0\text{ for failure}.
~~~
Indeed, condition on the trial at one specified zero mark. Its probability $e$ or $1-e$ cancels from the ratio. The $b=p$ term contributes zero and an absent class needs no estimate. On all middle cases the verifier checks $|\mu_i|,|\nu_i|\le\eta=1/20000$. Equation (3) then costs at most $\exp(1200mP\eta^2)$.

## 3. The gain at small marked weight

For $0.016\le t\le0.03$ let $S,T$ be the two sums on ones. The zero sums are $-S,-T$. Set
~~~math
        a=S/j,\qquad b=T/j,\qquad h=\gamma(1+t^2)\le 1/25 .
~~~
The exponent in (1) is $-hjab$. The two centers $\mu,\nu$ of the ones are positive in this range. We retain the sign of the product.

For each full block law set $\mu=\mathbb E Z/\mathbb E B$ on the left, and analogously on the right. With $\kappa=5/4$ we check
~~~math
       \mathbb E\exp\left(v(Z-\mu B)-\kappa v^2B/2\right)\le1
                         \qquad (|v|\le 1/25).                         \tag{4}
~~~
Indeed $0<\mu\le1/4$ and $|Z|\le B$, so the exponent is at most $B/20$. Use the second-order Taylor bound with remainder at most the squared exponent times $(263/250)^B/2$, since $\exp(1/20)<263/250$. It suffices to check
~~~math
       \mathbb E\left[(Z-yB)^2(263/250)^B\right]\le\kappa\mathbb E B
~~~
at the two endpoints of an enclosure of $\mu+[-\kappa/50,\kappa/50]$, by convexity. The program uses the first two moments of $Z$ at each marked weight.

Put $I_\mu(a)=\max_{|v|\le1/25}(v(a-\mu)-\kappa v^2/2)$. Multiplying (4) over blocks with the totals fixed bounds their mass by $\exp(-j I_\mu(a))$. Including the other side and (1), the saving in the exponent per one is at least
~~~math
 \begin{aligned}
 I_\mu(a)+I_\nu(b)+hab
 &\ge I_\nu(b)+h\mu b-\kappa h^2 b^2/2\\[2pt]
 &\ge D=\frac{h\mu\nu-\kappa h^2(\mu^2+\nu^2)/2}{1-\kappa^2 h^2}>0 .
 \end{aligned}                                                       \tag{5}
~~~
The first line uses $v=-hb$. Outside $|b-\nu|\le\kappa/25$ the derivative of $I_\nu$ is $\pm1/25$, and $|h\mu-\kappa h^2 b|<1/25$ on $[-1,1]$. The minimum therefore lies in the quadratic part. Minimizing that quadratic over the real line proves the second line. The positivity check is numerical with rational bounds.

## 4. Final inequality and checks

In [TILTS.md, (4)](TILTS.md#4-two-polynomials-per-level) add the following to $d$, with $s=t^2/(1+t^2)$.
~~~math
 \frac{600\log_2 e}{5072}
 \begin{cases}
 -sD & 0.016\le t\le0.03,\\[2pt]
 2P\eta^2 & 0.689\le t\le0.86,\\[2pt]
 P\big[s(\mu_1^2+\nu_1^2)+(1-s)(\mu_0^2+\nu_0^2)\big] & \text{elsewhere}.
 \end{cases}
~~~
Here the subscripts in the tails indicate ones and zeros. This changes only the first-moment estimate. The trace comparison uses the original transport cost. Use $\rho=0.161731021$ and the same directions as in TILTS.md. The verifier substitutes the endpoints into homogeneous polynomials as in Section 16, rounding ratios outwards. It checks the logarithm conversion with $1.442<\log_2 e<1.443$. All 27 tail pieces and 699 middle cases satisfy the strict test.

Using [Sections 1–6](README.md) under the planar input S47912, for every $n\ge1$, nonzero $n$-qubit vector $v$ and $0\le\delta<1$,
~~~math
 \chi(v)\ge 2^{cn}\frac{|\langle T^{\otimes n},v\rangle|^2}{\|v\|^2},
 \qquad
 \chi_\delta(T^{\otimes n})\ge (1-\delta^2)2^{cn}.
~~~
The fraction at the top equals
~~~math
       \frac{(1-b)\rho/2-2(1-X\cdot(b,y_b))}{3(1+b)}
~~~
with the circle parameters in TILTS.md. Thus the rounded-down exponent $0.00868381690$ also works without the prefactor for sufficiently large $n$ at any fixed error below one.

Run [verify_matching.py](verify_matching.py) as in the [reproduction instructions](README.md#reproduction). It compiles [marks.cpp](marks.cpp) with a C++20 compiler. The finite checks establish the numerical inequalities. The probability argument and the external planar comparison require separate review.
