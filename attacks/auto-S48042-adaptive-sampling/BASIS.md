# A parity check that removes a basis of short words

**Draft, 16 December 2026.** For fixed Euclidean error $0<\delta<1$, let $R_n(\delta)$ count products of the two stabilizers nearest to $T$ as in the [main argument](README.md). Put $a=(1-\delta^2)/\delta^2$, $\xi=4-2\sqrt2$, $t=\xi-1$, $\kappa=\log_2\xi$, and $\lambda=\log_2(1/t)$. Let $h$ be binary entropy, $h(u)=\kappa$ with $0<u<1/2$. We obtain
~~~math
 \chi_\delta(T^{\otimes n})\le R_n(\delta)\le
 a(\xi^n-1)-\Omega_\delta(n^\gamma 2^{\sigma n}),\qquad
 \gamma=1-\frac{3\lambda}{2h'(u)}=0.188582033\ldots,\qquad
 \sigma=\kappa-\lambda u=0.134307035\ldots .                    \tag{1}
~~~
Compared with S48044 the certified saving grows by an extra power $1-\lambda/h'(u)=0.459054689\ldots$ of $n$. The leading exponent stays at $0.2284466968\ldots$.

One check can remove a whole independent set. This principle also occurs in recent improvements to the linear Gilbert–Varshamov bound, including [Yuan and Zhu](https://arxiv.org/abs/2611.16447) and [Saglam](https://arxiv.org/abs/2612.08065). A minimum distance guarantee alone would leave the error from the longer words uncontrolled. Here we bound the total weighted error by charging the even sums of the removed basis vectors. We allow dependent short words throughout. The proof below is self-contained given the elementary sampling identity in the main argument.

## 1. Weighted estimate

Give each nonzero binary word $x$ a nonnegative weight $w(x)$, with $w(0)=0$ and $Z=\sum_x w(x)$. For the two nearest stabilizers we use $w(x)=t^{|x|}$ off zero. For $L=2^r$ with $r\ge1$ use the uniform distribution on $G^{\mathsf T}v$ as $v$ ranges over $r$ bits. Repetitions are allowed. The squared error after rescaling is $E/(1+E)$, where
~~~math
                     E=\sum_{x\in\ker G}w(x).
~~~
This error formula applies to the specified two-letter weights, and also to the weights of the translated span in [Section 7](README.md#7-starting-with-any-stabilizer-span). The estimate for $E$ holds for arbitrary nonnegative weights.

Draw the first $r-1$ rows of $G$ independently and uniformly. Write $K$ for their common kernel and $p=2/L$. A nonzero word is in $K$ with probability $p$. Independently propose each nonzero word with probability $a_x\in[0,1]$. Process the proposals in $K$ in a chosen order, keeping each word independent of those already kept. Call the resulting set $I$. Take the last row $g$ uniformly subject to $g\cdot x=1$ for $x\in I$. This system is consistent by independence.

Conditional on $K,I$, a word outside the span of $I$ has a fair last bit. In that span only the even sums survive. Relative to a fair row, twice the conditional reduction in expected $E$ is therefore
~~~math
     G_*=\sum_{\emptyset\ne S\subseteq I}(-1)^{|S|+1}
                                 w\left(\sum_{x\in S}x\right).
~~~
Every proposed word in $K$ has a unique representation as a sum of elements of $I$. An odd sum earns its weight. An even sum $z$ costs $w(z)$, and costs another $w(z)$ relative to the proposed total if $z$ itself was proposed. Thus, writing $H=\sum a_x w(x)$ and $V=\sum a_x$, we get
~~~math
 \begin{aligned}
 \mathbb E G_* &\ge pH-D_1-D_2,\\[2pt]
 L\mathbb E E &\le Z-S_L,\qquad S_L=H-(D_1+D_2)/p.
 \end{aligned} \tag{2}
~~~
Here $D_1$ bounds the expected weight of nonempty even sums of $I$, and $D_2$ bounds the part of that weight coming from sums that were proposed. The second inequality uses $L/2=1/p$.

For any independent $`k`$-set of nonzero words the probability of inclusion in $I$ is at most $p^k\prod a_x$. If $k\ge2$ their sum is distinct from every summand. To belong to the second charge, the sum must also be proposed and come later than all the summands. For an upper bound we may retain only necessary conditions, count ordered tuples, divide by $k!$, then allow repetitions and dependence because all weights are nonnegative. In particular we can use $D_2=D_1$ with
~~~math
 D_1=\sum_{k\ge2\ {\rm even}}\frac{p^k}{k!}
       \sum_{x_1,\ldots,x_k}a_{x_1}\cdots a_{x_k}
                              w(x_1+\cdots+x_k),\qquad a_0=0 .          \tag{3}
~~~
Independence was used before enlarging the sum. We do not assign survival probability $p^k$ to dependent tuples.

## 2. The power of n

Propose every word of weight 1 through $s$. Let $X_i$ be independent uniform words from that set. Restore the weight of zero to one for an upper bound in (3). For every $k\ge2$,
~~~math
 \mathbb E t^{|X_1+\cdots+X_k|}
 \le\mathbb E t^{|X_1+X_2|}
 \le\frac{8^{2s}(1+t/4+1/64)^n}{V^2}.                             \tag{4}
~~~
Indeed $t^{|x|}=\mathbb E_Y(-1)^{Y\cdot x}$ for independent bits of probability $(1-t)/2$. Given $Y$, the $`k`$th power of the mean sign is at most its square. For the second inequality sum over all pairs with weight $8^{2s-|x|-|y|}t^{|x+y|}$. This factor dominates $t^{|x+y|}$ on the required ball and the sum separates by coordinate.

Let $L$ be the smallest power of two at least $aZ$ and take
~~~math
         s=\left\lfloor un+\frac{3\log_2 n}{2h'(u)}-C\right\rfloor .
~~~
Stirling's formula and Taylor expansion give $V=\Theta_\delta(nL)$ and, by taking the fixed $C$ large enough, $pV\le n/100$ for large $n$. Indeed $nh(s/n)=\kappa n+\tfrac32\log_2 n-Ch'(u)+O(1)$, where rounding costs a bounded term independent of $C$ and the Taylor remainder tends to zero for each fixed $C$.

The right side of (4) divided by $t^s$ is $2^{-\Delta n+O_\delta(\log n)}$ with
~~~math
       \Delta=2\kappa-\lambda u-6u-\log_2(1+t/4+1/64)>0.058 .
~~~
Since $\cosh(pV)-1\le e^{n/100}<2^{0.015n}$, (3) gives $D_1+D_2=o(t^s)$. In contrast $pH\ge pVt^s=\Theta_\delta(nt^s)$. Thus $S_L\ge(1-o(1))Vt^s$, which is $\Omega_\delta(n^\gamma 2^{\sigma n})$.

The thinning argument (5) in the main note gives a list of any size $1\le R\le L$ with
~~~math
           R E_R\le Z-\frac{R-1}{L-1}S_L.                            \tag{5}
~~~
Take $R=\lceil aZ-c_\delta n^\gamma 2^{\sigma n}\rceil$. The fraction is at least $1/3$ eventually, so a sufficiently small $c_\delta>0$ gives $E_R\le1/a$. This proves (1).

## 3. Finite estimates by weight

For sharper finite results, use probabilities $a_j$ for words of weight $`j`$ and process proposals by increasing weight, with ties broken by independent uniform priorities on $[0,1]$. Put
~~~math
 \begin{aligned}
 K_j(d)&=[z^j](1-z)^d(1+z)^{n-d},\\[2pt]
 P_j(d)&=p\sum_{i<j}a_i K_i(d),\qquad Q_j(d)=p a_j K_j(d),\\[2pt]
 C(v)&=\cosh v-1,\qquad
 B(v,w)=\int_0^1 C(v+yw)\,dy .
 \end{aligned}
~~~
Use (3) for the first charge. For the second charge, if the sum has weight $`j`$ and priority $y$, keep its proposal probability $a_j$ and require that all summands precede it. Before allowing dependent tuples, the summands are distinct from each other and from the sum. Their proposal and priority probabilities therefore multiply. The effective probabilities on them are $a_i$ at weights $i<j$, $ya_j$ at weight $`j`$, and zero above $`j`$.

For a function $f$ on the cube write $\widehat f(v)=\sum_z f(z)(-1)^{v\cdot z}$. The transform of the weight-$`j`$ indicator at a word of weight $d$ is $K_j(d)$. The transform of $w$ is $(1+t)^{n-d}(1-t)^d-1$. Transforming the convolutions in (3) and its ordered variant, and summing the even exponential series, gives
~~~math
 \begin{aligned}
 D_1&=2^{-n}\sum_{d=0}^n\binom nd
  \big((1+t)^{n-d}(1-t)^d-1\big) C\left(p\sum_i a_i K_i(d)\right),\\[2pt]
 D_2&=2^{-n}\sum_{d=0}^n\binom nd
       \sum_{j\ge1} a_j t^j K_j(d) B(P_j(d),Q_j(d)).
 \end{aligned} \tag{6}
~~~
These are nonnegative sums in the original coordinates. Some transformed terms are negative, so the verifier uses two-sided enclosures.

Where two lists help, translate them independently and combine their measures with weights proportional to reciprocal error bounds. Every nonconstant character has zero cross term in expectation over translations. Thus bounds $E_i>0$ for lists of sizes $R_i$ yield a list of size at most $\sum_i R_i$ with $E\le1/\sum_i E_i^{-1}$.

### Examples at Euclidean error 1/2

In each triple $(r,s,f)$, take $L=2^r$ and propose every nonzero word below weight $s$, each word at weight $s$ independently with probability $f/10^5$, and none above it. Use (5) to shorten only the last list and require $\sum_i E_i^{-1}\ge3$.

| Copies | Section 6 adaptive bound | Basis method | Profiles |
|---:|---:|---:|---|
| 60 | 39,713 | 39,328 | (15,4,38729), (13,3,100000) |
| 80 | 949,027 | 943,908 | (20,5,61405) |
| 100 | 22,582,172 | 22,541,515 | (25,6,53343) |
| 128 | 1,903,453,989 | 1,902,600,024 | (31,7,58116) |
| 150 | 62,016,306,984 | 62,009,413,352 | (36,8,37688) |
| 200 | | 170,208,268,721,827 | (47,10,22716), (45,10,1559) |
| 256 | | 1,207,992,031,806,118,107 | (60,12,47600), (56,11,63638) |

These are existence results for the two-letter construction, hence upper bounds for unrestricted approximate rank. The explicit lists in Section 6 of the main note are still smaller at 40, 45 and 50 copies.

`verify_basis.py` encloses the entropy root and the exponents with a logarithm series. In (6) it uses $B(v,w)=((\sinh(v+w)-(v+w))-(\sinh v-v))/w$ for nonzero $w$ and $B(v,0)=C(v)$. It scales the argument of the exponential into $[0,1]$, bounds the remainder after degree 60 by twice the next term, squares back and takes reciprocals for negative arguments. All operations use integers and fractions.
