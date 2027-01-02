# A parity check that favors short words

The last check in [BASIS.md](BASIS.md) forces every word of a selected basis out of the kernel. Here we choose a distribution for the last row. It can favor thousands of words at once, even when there are only a few hundred bits in the row. The point is that **only short linear relations among these words can affect the calculation**.

At the same power-of-two list size the new construction saves at least **32% more terms asymptotically** than the best estimate from (2)–(3) of BASIS.md, optimized over all proposal probabilities. Section 2 proves the value of that benchmark. This comparison concerns the certificate. Binary codes could do better still.

The leading upper exponent for unrestricted approximate rank is still $0.228446697$ per T. We improve the coefficient of the term subtracted from the upper bound. At Euclidean error one half we also obtain these existence bounds.

| Copies | Rescaled independent samples | BASIS.md | New bound | Additional terms saved |
|---:|---:|---:|---:|---:|
| 180 | 7,171,280,717,920 | 7,171,120,936,947 | **7,171,111,108,703** | 9,828,244 |
| 200 | 170,209,143,504,525 | 170,208,268,721,827 | **170,208,146,884,614** | 121,837,213 |
| 256 | 1,207,992,236,545,554,229 | 1,207,992,031,806,118,107 | **1,207,992,009,365,908,747** | 22,440,209,360 |

The [explicit lists](LONG.md) through 150 copies are separate. None of these calculations uses a spectral assumption.

## 1. Comparing savings at a fixed list size

Use the [sampling identity](README.md#1-the-error-as-a-sum-over-binary-characters) with
~~~math
 \begin{aligned}
 t&=3-2\sqrt 2,\quad \xi=1+t,\quad Z=\xi^n-1,\quad a=(1-\delta^2)/\delta^2,\\[2pt]
 w(0)&=0,\qquad w(z)=t^{|z|}\quad(z\ne0).
 \end{aligned}
~~~
For an $r$ by $n$ binary matrix $G$ take the $L=2^r$ products indexed by $G^{\mathsf T}v$, counting repetitions. Define
~~~math
             E(G)=\sum_{z\in\ker G}w(z),\qquad S(G)=Z-L E(G).
~~~
A positive $S$ is the saving in the numerator of the bound $E\le (Z-S)/L$. For fixed $0<\delta<1$, choose $L\ge aZ$ with $L=\Theta_\delta(\xi^n)$. This includes the first power of two above $aZ$. By (5) in the [main proof](README.md#3-every-list-size), thinning gives
~~~math
 \chi_\delta(T^{\otimes n})\le
 \left\lceil\frac{a(Z+S/(L-1))}{1+aS/(L-1)}\right\rceil .               \tag{1}
~~~
Before rounding, the difference from $aZ$ is $a(aZ-1)S/(L-1+aS)$. Our comparison is for $S$ at the same $n,L$. It transfers to the number of terms saved in (1), since the two savings tend to infinity and are $o(L)$.

Let $u\in(0,1/2)$ solve $h_2(u)=\log_2\xi$, with $h_2$ binary entropy. Except for explicit bases use natural logarithms below. Define
~~~math
 \begin{aligned}
 \kappa&=\log_2\xi,\quad \lambda=\log_2(1/t),\quad p=2/L,\quad g=(1-u)/u,\\[2pt]
 C&=\ln(2/\xi)=0.5347999967\ldots,\qquad
 B=C+u\ln t=0.4695473557\ldots .
 \end{aligned}
~~~
Think of $Bn/p$ as a budget of proposals. Spend it on the highest weights, counting the last word fractionally. More precisely put
~~~math
       H_n=\max\left\{\sum_{z\ne0} a_z w(z):
          0\le a_z\le1,\quad p\sum_{z\ne0}a_z\le Bn\right\}.              \tag{2}
~~~
This number is explicit. Let $V_j=\sum_{i=1}^j\binom ni$, choose $s$ with $pV_{s-1}<Bn\le pV_s$ and put $b=pV_{s-1}/n$. Use all weights below Hamming weight $s$ and part of the next shell.

**Theorem.** The supremum of the lower estimates for $S$ from (2)–(3) in BASIS.md is $(1+o(1))H_n$. There are binary matrices with
~~~math
                         S(G)\ \ge\ 1.3235\,H_n                         \tag{3}
~~~
for all sufficiently large $n$. In particular, for large $n$, (1) saves at least $1.32$ times as many terms as that optimized estimate with the same thinning rule. These constants apply for each fixed error and the specified range of $L$.

For reference, Stirling's formula gives
~~~math
 \begin{aligned}
 s&=un+\frac{3\log_2 n}{2 h_2'(u)}+O(1),\qquad B/g+o(1)\le b\le B,\\[2pt]
 \frac{pH_n}{nt^s}
     &=B-b+b\frac{g-1}{gt-1}+o(1),\\[2pt]
 H_n&=\Theta_\delta\left(n^{1-3\lambda/(2h_2'(u))}
                         2^{(\kappa-\lambda u)n}\right).
 \end{aligned}                                                         \tag{4}
~~~
For the first line, the cumulative binomial count differs from the final term by a bounded factor near $un$. Consecutive shell sizes there have limiting ratio $g$, and the weighted sizes have ratio $gt>1$. Summing the two geometric tails gives the second line. Thus the power of $n$ is still $0.188582033\ldots$ and the exponential rate of the saving is $0.134307035\ldots$.

## 2. How much the earlier estimate can certify

For proposal probabilities $a_z$ on nonzero words let $V=\sum a_z>0$, $\mu=pV$, and $X$ have distribution $a_z/V$. The earlier certificate gives
~~~math
 S_{\rm basis}=\sum_z a_z w(z)-(D_1+D_2)/p,\qquad
 D_1=\sum_{k\ge2\ {\rm even}}\frac{\mu^k}{k!}
           \mathbb E w(X_1+\cdots+X_k),
 \qquad 0\le D_2\le D_1 .                                                \tag{5}
~~~
Here the draws are independent. This includes the ordered bound in (6) of BASIS.md and the simpler choice $D_2=D_1$. We will also use the following estimates in the new construction.

### Two estimates for sums

* Suppose each draw has all atom masses at most $2^{-\kappa n+o(n)}$ and is supported on words of weight at most $un+o(n)$. For any fixed $\epsilon>0$ and $k\ge\epsilon n$, the largest atom of the sum is at most $2^{-n+o(n)}$. The distributions need not coincide. Indeed each is pointwise bounded by $2^{o(n)}$ times the product distribution with bit probability $u$, since the latter has mass at least $2^{-\kappa n-o(n)}$ throughout that ball. For fixed $j$ take the first $j$ draws. Their sum has largest mass at most
~~~math
                 2^{o(n)}\left(\frac{1+(1-2u)^j}{2}\right)^n .
~~~
Adding more independent variables cannot increase the maximum. Take the upper limit of the log per bit, then let $j$ grow. This proves the assertion, uniformly when the initial bounds are uniform.

* Under the same assumptions, for $k\ge2$ we have
~~~math
 \mathbb E\, t^{|X_1+\cdots+X_k|}
    \le t^{un}\exp(-0.039 n+o(n)).                                      \tag{6}
~~~
For two independent draws of the same distribution, majorize the sum by inserting $8^{2un+o(n)-|x|-|y|}\ge1$ on its support, then sum over the whole cube. The upper bound is
~~~math
         2^{-2\kappa n+o(n)}8^{2un}(1+t/4+1/64)^n .
~~~
The strict margin is checked below. For more draws or different laws, use $t^{|v|}=\mathbb E_Y(-1)^{Y\cdot v}$ where the bits of $Y$ are independent with probability $(1-t)/2$. The remaining character averages have modulus at most one. Apply Cauchy–Schwarz to the first two to recover the bound from two identical draws.

### Matching upper and lower estimates for (5)

If (5) is positive, $\mu=O(n)$. Indeed the probability that any positive number of draws sums to zero is at most $1/V$. Hence $D_1\ge(1-1/V)t^n(\cosh\mu-1)$, while $p\sum a_z w(z)\le\mu$. For $\mu=O(n)$ the latter weighted sum is $O(nt^s)$ by splitting at $s$ and using (4).

Discard proposed words of weight greater than $un+n^{2/3}$ for a lower bound on $D_1$, which is a sum of nonnegative products. Their contribution to the positive term, multiplied by $p$, is $o(nt^s)$. Write $\mu'$ for the remaining mean. Suppose $\mu'\ge (B+\epsilon)n$ on a subsequence. Normalize the retained proposals to a law and take the even integer $k$ closest to $\mu'$. The probability that the sum equals zero is at most $2^{-n+o(n)}$ by the first estimate. The expectation with $t^{|v|}$ in place of $w(v)$ is at least $(\xi/2)^n$, since the character averages to even powers are nonnegative and $Y=0$ alone gives this much. This single term in $D_1$ is at least
~~~math
                \exp(\mu'-Cn+o(n)) .
~~~
This exceeds $O(nt^s)$ exponentially, a contradiction. Thus $\mu'\le Bn+o(n)$. Filling the budget in decreasing order of $w$ bounds (5) above by $(1+o(1))H_n$.

Conversely fill a budget $(B-\epsilon)n$ in units of $p$ in the same order, sharing any partial shell uniformly. The loss relative to (2), multiplied by $p$, is $O(\epsilon n t^s)$ uniformly for small $\epsilon$, since at most the last two shells change. For $2\le k<\eta n$ use (6), choosing $\eta>0$ so small that $\sum_{k\le\eta n}\mu^k/k!\le e^{0.02 n}$ for large $n$. For $k\ge\eta n$, the first estimate bounds the expectation in (5) by $\exp(-Cn+o(n))$ since $\sum w(z)\le\xi^n$. The sum of coefficients is at most $e^\mu$. Thus both charges are $o(nt^s)$. Letting $\epsilon$ tend to zero proves the asserted asymptotic supremum.

## 3. A row that sees more words than its dimension

Take $r-1$ independent uniform rows, and let $K$ be their common kernel. A nonzero word survives with probability $p$. The survival events are independent on linearly independent sets. For the last row $y$ write
~~~math
 u_x=-(-1)^{y\cdot x},\qquad T(y)=\sum_{x\in K}w(x)u_x.
~~~
The last check leaves total weight $(\sum_{x\in K}w(x)-T(y))/2$. Consequently, with any choice of $y$ after seeing $K$,
~~~math
                         \mathbb E S(G)=\mathbb E T(y)/p .              \tag{7}
~~~

We introduce a separate sign variable for each word we want to influence. The signs $u_x$ need not be independent as functions of the row. First do the calculation as if they were formal variables, then remove the terms that could see a dependence.

### A square on a cube of signs

Put disjoint lists of words from $K$ into classes of sizes at most $m_i$. Use dummy positions to complete each list to $m_i$. For each class take nonnegative coefficients $v_i(S)$ on subsets of its positions with $\sum_S v_i(S)^2=1$. They depend only on the size of $S$. Use the following notation for a coefficient of the square, for any fixed $D$ of size $j$.
~~~math
      f_{i,j}=\sum_S v_i(S)v_i(S\mathbin{\triangle}D),\qquad
      f_{i,0}=1,\qquad 0\le f_{i,j}\le1.                                \tag{8}
~~~
Call $f_{i,1}$ the bias of this class. For example, $v_i(S)=2^{-m_i/2}$ gives $f_{i,j}=1$ for every $j$. We call this a hard class. A class supported on $|S|\le d_i$ has $f_{i,j}=0$ for $j>2d_i$.

Take the product $v(S)$ of these coefficients on the full set of positions. A circuit means a minimal nonempty subset of the real words summing to zero. We may delete some coefficients, setting them to zero without rescaling. Require that for any two surviving indices $S,T$, the **real words** in their symmetric difference are linearly independent. Let $\widetilde v$ be the remaining array. One way to satisfy the requirement is to drop $S$ whenever a circuit $D$ has at most $d_i$ members outside $S$ in each class, using $d_i=m_i$ for a hard class. Indeed if $D$ lies in the symmetric difference, its members outside $S$ must lie in $T$.

With dummy signs chosen independently and fairly, and $y$ initially uniform, consider the nonnegative weight
~~~math
     P=\left(\sum_S \widetilde v(S)\prod_{j\in S}u_j\right)^2 .
~~~
Here a real position uses the sign of its word. Any off-diagonal pair averages to zero. It either leaves a dummy sign unpaired or has a nonempty independent set of real words in its symmetric difference. Thus $\mathbb E P=\sum_S\widetilde v(S)^2\le1$. A uniform row gives $\mathbb E T(y)=0$, so
~~~math
                       \max_y T(y)\ge\mathbb E[P T(y)].                  \tag{9}
~~~
This also covers the case when no coefficients remain.

A pair with real symmetric difference $D$ and no unpaired dummy contributes to (9) precisely at the sum of the words of $D$. Its sign is $(-1)^{|D|+1}$. The zero word contributes nothing. Keep the positive singleton terms and drop the other positive terms. Every even difference costs at most $w(\sum D)\prod_i f_{i,j_i}$, where $j_i$ counts its words in class $i$ and $\sum D$ denotes binary addition. In fact the full coefficient is the product in (8), and deletion can only decrease it.

### Averaging the charges

Independently for each nonzero word $x$, give it at most one class, with probabilities $a_{ix}$ summing to at most one. Keep those in $K$ and truncate the class lists to their respective caps. Put $\mu_i=p\sum_x a_{ix}$. Write $X_{ij}$ for independent draws from class $i$ with probabilities proportional to $a_{ix}$. Ignore empty classes. For the expected cost of all even differences in (9) we can use
~~~math
 D_{\rm even}=
 \sum_{\substack{|\mathbf k|\ge2\\ |\mathbf k|\ {\rm even}}}
 \left(\prod_i\frac{\mu_i^{k_i}}{k_i!}f_{i,k_i}\right)
 \mathbb E w\left(\sum_i\sum_{j=1}^{k_i}X_{ij}\right).                  \tag{10}
~~~
Take $|\mathbf k|=\sum_i k_i$. Use zero coefficients above the class size, or any larger nonnegative bounds. For every independent set, inclusion costs at most $p^{|\mathbf k|}\prod a_{ix}$ over its indicated words. Count ordered choices and divide by the factorials. Only then add repetitions and dependent choices in a sum of nonnegative terms. No independence is being claimed for dependent words.

The benefit of a real singleton in class $i$ before deleting coefficients is $f_{i,1}w(x)$. If the sum of squares of the deleted coefficients is $e$, the loss in each singleton coefficient is at most $2\sqrt e$ by Cauchy–Schwarz, since taking a symmetric difference permutes the indices. We next show how to keep that loss small.

## 4. The asymptotic estimate

Use a fixed finite number of classes. Each consists of one shell near $s$ or a union of the shells between $s-O(\ln\ln n)$ and $s+O(1)$, with a constant proposal probability within each class's set of eligible words. Probabilities may vary with $n$. In particular every normalized law in (10) satisfies the hypotheses of Section 2. All $\mu_i$ are $O(n)$. Use $m_i=\lceil\mu_i+n^{2/3}\rceil$.

For a soft class choose $0<\alpha<1/2$, $d=\lfloor \alpha m\rfloor$ and put equal squared mass on each level $d-\lfloor\sqrt m\rfloor,\ldots,d$, uniform within a level. Use this rule for sufficiently large $m$, so all levels are nonnegative. Then
~~~math
                    f_1=2\sqrt{\alpha(1-\alpha)}+o(1)=:\beta+o(1).
~~~
Indeed for a fixed position the coefficient linking consecutive levels $j,j+1$, in one order, is $\sqrt{(j+1)(m-j)}/m$ times the geometric mean of their two level masses. Add both orders. A hard class uses $\beta=1$.

For the soft class take any $q>0$, put $z=q^2/(1+q^2)$ and set
~~~math
 \begin{aligned}
 B_i&=D(\alpha\Vert z)+\frac{2q}{1+q^2},\\[2pt]
 C_i&=\alpha(1+\ln(2/\alpha)).
 \end{aligned}
~~~
Here $D(a\Vert b)=a\ln(a/b)+(1-a)\ln((1-a)/(1-b))$. Use $B_i=C_i=1$ for a hard class.

**Sufficient conditions.** Suppose both inequalities
~~~math
                 \sum_i\mu_i B_i<Bn,\qquad
                 \sum_i\mu_i C_i<Cn                                      \tag{11}
~~~
hold with linear slack. Then
~~~math
           \mathbb E\max_y T(y)\ge
           p\sum_{i,x} a_{ix}\beta_i w(x)-o(nt^s).                        \tag{12}
~~~
For hard classes with no size cutoff on the coefficients one can also use the estimates below by simply extending the sums of exponentials to infinity.

### Proof of the first condition

Write $h(a)=-a\ln a-(1-a)\ln(1-a)$. By the size of the occupied levels, every coefficient on a soft class obeys
~~~math
 v(S)\le\exp(-m h(\alpha)/2+o(m))q^{|S|-\alpha m}.
~~~
This holds also where the coefficient is zero. Substitute in (8). Each of the $j$ changed bits gives $2q$, and each unchanged bit gives $1+q^2$. Therefore
~~~math
 \begin{aligned}
 f_j&\le e^{mD(\alpha\Vert z)+o(m)}
                \left(\frac{2q}{1+q^2}\right)^j,\\[2pt]
 \sum_{j\ge0}\frac{\mu^j}{j!}f_j
     &\le\exp(\mu B_i+o(n)).
 \end{aligned}
~~~
A hard class gives at most $e^\mu$. In (10) the terms of total degree at least $\epsilon n$ thus cost at most $\exp(-Cn+\sum_i\mu_i B_i+o(n))=o(nt^s)$ by the maximum-atom bound of Section 2. Below $\epsilon n$ use $f_j\le1$ and (6). Since the sum of all means is $O(n)$, choosing a sufficiently small fixed $\epsilon$ makes these terms $o(nt^s)$ too.

### Proof of the second condition

Consider a fixed circuit occupying $j$ positions in one soft class. Under the squared coefficient law choose $S$. We need the chance that at most $d$ of these $j$ positions lie outside $S$. The squared law on this class is pointwise at most $\exp(m D(\alpha\Vert v)+o(m))$ times the independent bit law of probability $v=\alpha/2$. This follows by the same level count as above. Apply Markov's inequality to $\alpha$ raised to the number outside $S$. The probability in question is at most
~~~math
      e^{m D(\alpha\Vert v)+o(m)}\,
          \alpha^{-\alpha m}\big(v+(1-v)\alpha\big)^j.                  \tag{13}
~~~
We can always use one instead. Summing the bound (13) with weights $\mu^j/j!$ costs at most $\exp(\mu C_i+o(n))$. Indeed
~~~math
 \begin{aligned}
 D(\alpha\Vert \alpha/2)
     &\le \alpha\ln 2-(1-\alpha)\alpha/2,\\[2pt]
 D(\alpha\Vert v)-\alpha\ln\alpha+v+(1-v)\alpha
     &\le\alpha(1+\ln(2/\alpha)).
 \end{aligned}
~~~
A hard class again gives at most $e^\mu$.

A circuit of size $k$ lies in $K$ with probability $p^{k-1}$. For each circuit present the bound (13) depends only on its counts in the classes, regardless of their ordering and truncation. By a union bound, $\mathbb E e$ is at most the sum over $|\mathbf k|\ge3$ of
~~~math
 \frac1p\left(\prod_i\frac{\mu_i^{k_i}}{k_i!}\,b_{i,k_i}\right)
       \Pr\left[\sum_i\sum_{j=1}^{k_i} X_{ij}=0\right],                  \tag{14}
~~~
where $b_{i,j}$ is the smaller of one and (13), or one for a hard class. As in (10), the extension to all tuples is done after bounding the probability of each actual circuit.

For total degree at least $\epsilon n$, the first estimate in Section 2 and $1/p=\exp(n\ln\xi+O(1))$ bound (14) summed over these degrees by $\exp(-Cn+\sum_i\mu_i C_i+o(n))$. For a smaller degree reveal all but one draw. For a zero sum the revealed sum must have weight at most $un+o(n)$. Its probability of doing so is at most $\exp(-0.039n+o(n))$ by (6), since at least two draws are revealed. The last draw must hit one point with probability at most $2^{-\kappa n+o(n)}$, cancelling $1/p$ up to $e^{o(n)}$. Choose $\epsilon$ sufficiently small as before. This shows $\mathbb E e$ is exponentially small.

Finally, every proposal count in $K$ has variance at most its mean, since different nonzero words are pairwise independent over the binary field. Truncating a class at $m_i$ costs at most $O(\sqrt n)$ words in expectation. The maximum weight of any proposed word is at most $t^s n^{o(1)}$. There are $O(n)$ retained words and the expected maximum bias loss is at most $2\sqrt{\mathbb E e}$. The total expected mass before the biases is $O(nt^s)$ by the geometric tails. Thus truncation, deletion and the $o(1)$ errors in the singleton biases together cost $o(nt^s)$. Apply (9) and (10) to get (12).

## 5. Where the factor 1.3235 comes from

First consider the endpoint of a shell, with the budget in (2) just filling all shells through $j$. The limiting count in the kernel through shell $j$, in units of $n$, is $B$. Make one hard class from the last $\lfloor\ln\ln n\rfloor$ shells strictly below $j$. In addition, make fifteen soft classes, one for each shell $j+i$ with $0\le i\le14$. In this description all eligible words are proposed.

The limiting hard mass is $B/g$. The soft masses and bias parameters are
~~~math
       M_i=B(1-1/g)g^i,\qquad
       \beta_i=2\sqrt{\alpha_i(1-\alpha_i)} .
~~~
Use these values of $\alpha_i$ in order from left to right and then down.

<!-- CHOICES -->

~~~text
0.192      0.001041   0.00001116   1.767e-7   3.3e-9
6.75e-11   1.47e-12   3.33e-14     7.78e-16   1.86e-17
4.58e-19   1.14e-20   2.88e-22     7.35e-24   1.89e-25
~~~

<!-- CHOICES -->

Set $q_0=0.178$ and $q_i=\alpha_i$ for $i>0$. Direct bounds give
~~~math
 \begin{aligned}
 B/g+\sum_i M_i B_i&<0.46870<B,\\[2pt]
 B/g+\sum_i M_i C_i&<0.5232<C .
 \end{aligned}
~~~
The budget in (2), weighted in units of $n t^j/p$, has limiting value
~~~math
          W=\frac{B(1-1/g)}{1-1/(gt)} .
~~~
The hard class alone contributes $W/(gt)$ in these units. Divide the right side of (12) by $nt^j W$. Its limit is
~~~math
        \frac{1}{gt}+
        \left(1-\frac{1}{gt}\right)\sum_{i=0}^{14}(gt)^i\beta_i
            >1.3235 .                                                   \tag{15}
~~~
[verify_radial_rate.py](verify_radial_rate.py) checks these three strict inequalities, the entropy root bracket and the estimate in (6) using rational bounds on logarithms and square roots.

### What happens between shells

The ceiling in the shell index can change the coefficient of the saving. To cover every $n$, take any subsequence on which $b$ from (4) converges to $b_0$. Write
~~~math
                   b_0=\theta B/g+(1-\theta)B,\qquad 0\le\theta\le1.
~~~
Independently for each word, choose the scheme centered at $j=s$ with probability $\theta (B/g)/b_0$ or the scheme at $j=s-1$ with the remaining probability $(1-\theta)B/b_0$. Propose it to the selected scheme only if its weight is eligible. Give the two schemes separate classes so that a word is used at most once.

The actual limiting count through $s-1$ in units of $n$ is $b_0$. By the shell ratios, the limiting masses of the first scheme are therefore $\theta$ times the masses above, and those of the second are $1-\theta$ times those masses. Both costs in (11) interpolate linearly. In units of $nt^s/p$ the reference value (4) is affine in $b_0$, with endpoint values $W$ and $W/t$. Thus its value is $\theta W+(1-\theta)W/t$. The two schemes contribute at least that same mixture times the factor in (15) in the limit. Every subsequence has a further subsequence of this kind. The strict margin in (15) proves (3).

## 6. Three finite bounds

For a finite estimate we can exclude the relevant circuits as we build the lists. This avoids estimating the effect of deletion on singleton biases. The inputs in [radial.json](radial.json) consist of a length $n$ and one or two blocks. Each block gives $n,r,h$ and the soft classes in order.

* Each shell of weight $1$ through $h$ is a hard class. Propose the entire shell, without a size cap.
* Each successive shell has one soft class, specified by a tuple $(f,m,a,c)$. Its proposal probability is $f/10^7$ and its cap is $m$. Set $v(S)$ proportional to $c_{|S|-a}$, starting the array at zero and using zero outside its range. The normalizing divisor is the square root of the sum of $\binom{m}{a+i}c_i^2$ over the array. Use (8) with $d=a+\operatorname{len}(c)-1$ and set $z=\min(m,2d)$. All finite cutoffs are at least two. Use $z=\infty$ in hard classes.

Write $a_j$ for the probability at weight $j$, $b_j=t^j f_{j,1}$ for its benefit per word and $\mu_j=p a_j\binom nj$. Let $l$ be the last shell and put $b_{l+1}=0$. The verifier checks $b_j>b_{j+1}$.

Process the proposed words of $K$ by increasing weight. Skip a word if its class is full. Otherwise skip it if adding it creates a circuit with at most $z_i$ words in each class $i$. Any symmetric difference of two indices of the resulting product of coefficients meets these cutoffs on real words. It is independent, since otherwise it would contain such a circuit. Thus (9) holds without deleting coefficients. Complete partial soft lists by dummy signs as before.

The expected skips due to a full soft class are at most
~~~math
             U_j=\frac{\mu_j-m+\sqrt{(\mu_j-m)^2+\mu_j}}2 .
~~~
Indeed the count $N$ has variance at most its mean, and $2(N-m)_+=N-m+|N-m|$. Use $U_j=0$ for hard classes. Each other skipped word has a distinct witnessing circuit, since the skipped word is the last member in the processing order.

### Counting the losses

For a character of weight $d$ write
~~~math
 \begin{aligned}
 K_j(d)&=[x^j](1+x)^{n-d}(1-x)^d,\qquad X_j=p a_j K_j(d),\\[2pt]
 P_j(x)&=\sum_{k=0}^{z_j} x^k/k!,\qquad
 Q_j(x)=\sum_{k=0}^{z_j}f_{j,k}x^k/k! .
 \end{aligned}
~~~
Use $P_j=Q_j=\exp$ for hard classes. Let $d$ have the binomial distribution with parameters $n,1/2$ in each expectation below. An upper bound on the expected number of eligible circuits through class $j$ is
~~~math
 \begin{aligned}
 A_j&=\sum_{i\le j}X_i,\qquad
 D_j=\frac1p\,\mathbb E_d\left[\prod_{i\le j}P_i(X_i)-1-A_j-A_j^2/2\right].
 \end{aligned}                                                          \tag{16}
~~~
In fact a circuit of size $k$ has survival probability $p^{k-1}$. Sum over ordered tuples, divide by the factorials and extend to tuples with repeats as in (14). Averaging a character of the sum retains exactly the tuples with zero sum. The first three terms of the product cover the excluded lengths zero through two. Summation by parts now bounds the total loss from skipped circuits by $\sum_{j=1}^l(b_j-b_{j+1})D_j$.

The same character calculation evaluates (10) with
~~~math
 \begin{aligned}
 R&=(1+t)^{n-d}(1-t)^d-1,\\[2pt]
 D_{\rm even}&=\mathbb E_d\left[
  R\left(\frac{\prod_{j\le l}Q_j(X_j)+\prod_{j\le l}Q_j(-X_j)}2-1\right)\right].
 \end{aligned}                                                          \tag{17}
~~~
Here $R$ is the character sum of $w$. Averaging the two products selects even total degree. Consequently some matrix in each block has saving at least
~~~math
 S_L=\frac{1}{p}\left[\sum_{j=1}^l b_j(\mu_j-U_j)-
             \sum_{j=1}^l (b_j-b_{j+1})D_j-D_{\rm even}\right].          \tag{18}
~~~

Use row counts $43$ for 180 copies, $47,45$ for 200 and $60,56$ for 256. For two blocks use the whole first block and thin the second. With $k$ terms from a block of size $L$, the error parameter is at most
~~~math
                  \frac{Z-(k-1)S_L/(L-1)}{k}.
~~~
By [BASIS.md](BASIS.md), independent translations and weighting the blocks inversely to their error parameters suffice when the sum of the reciprocals is at least three. This gives the table at the top for error $1/2$. The result guarantees existence. Producing a short description of the actual matrices is a separate problem.

[verify_radial.py](verify_radial.py) encloses (16)–(18) using integer arithmetic and the interval helpers in [verify_basis.py](verify_basis.py). Both scripts below run from the repository root.

~~~sh
python3 -u scripts/run_capped.py --gib 1 --floor 10 attacks/auto-S48042-adaptive-sampling/verify_radial_rate.py
python3 -u scripts/run_capped.py --gib 1 --floor 10 attacks/auto-S48042-adaptive-sampling/verify_radial.py
~~~
