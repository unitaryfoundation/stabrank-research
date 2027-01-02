# Approximate upper bounds for T powers

[S48051](#s48051) gives the asymptotic saving and [S48058](#s48058) gives the largest explicit examples. [S48062](#s48062) increases the asymptotic saving by at least 32% over the optimized basis estimate. [S48063](#s48063) gives existence bounds at 180, 200 and 256 copies. The lower bounds in [S48045](#s48045) and [S48055](#s48055) apply to products with factors $|+\rangle$ or $|+i\rangle$.

[Independent sampling and its limits](#independent-sampling-and-its-limits) · [Hamming balls](#hamming-balls) · [Choosing the last check](#choosing-the-last-check) · [Bounds on savings](#bounds-on-savings) · [Explicit examples](#explicit-examples) · [Biasing the last parity check](#biasing-the-last-parity-check)

These draft statements are awaiting independent review. Each card link opens the sealed statement, dependencies and proof references in the ledger.

## Independent sampling and its limits

### S48042

**How many terms can be saved over independent sampling of the nearest product states for T powers?**

Let $`R_n(\delta)`$ be the least number of products with factors $`|+\rangle,|+i\rangle`$ needed to approximate $`T^{\otimes n}`$ within Euclidean error $`\delta`$, allowing arbitrary complex coefficients. Write $`\xi=1/\cos^2(\pi/8)`$, $`a=(1-\delta^2)/\delta^2`$. At each fixed $`0<\delta<1`$ what is the growth rate of the additive saving $`\lceil a(\xi^n-1)\rceil-R_n(\delta)`$?

[Ledger card](../../ledger/cards/S48042-saving-over-independent-sampling-of-the-nearest-products.md) · Open question

<!-- S48042 89d5d54aa3a45e6b -->

### S48043

**Removing the first remaining character at each step improves the sampling bound at every list size**

Put $`F=\cos^2(\pi/8)`$, $`\xi=1/F`$, $`Z=\xi^n-1`$, $`a=(1-\delta^2)/\delta^2`$ and $`t=3-2\sqrt2`$. Let $`L`$ be a power of two with $`1<L\le2^n`$. For $`1\le s\le n`$ set $`V_s=\sum_{j=1}^s\binom nj`$, $`d_s=t^s-\mathbf1_{s<n}t^{s+1}`$ and

~~~math
S_L=\sum_{s=1}^n d_s\max\left(0,\max_{m\in\mathbb Z,\,m\ge3}
 \left\{V_s-\frac{V_s(V_s+1)}{mL}-\frac{(m-3)L}4\right\}\right).
~~~

At Euclidean error $`0<\delta<1`$ we have $`\chi_\delta(T^{\otimes n})\le R_n(\delta)\le R`$ for every integer $`1\le R\le L`$ satisfying $`R\ge a(Z-(R-1)S_L/(L-1))`$, where $`R_n`$ is as in [S48042](#s48042).

[Ledger card](../../ledger/cards/S48043-adaptive-walsh-rows.md) · [Proof](README.md)

<!-- S48043 73c36bf032a10692 -->

### S48044

**An exponentially growing additive saving over rescaled independent sampling for T powers**

Write $`\xi=4-2\sqrt2`$, $`\kappa=\log_2\xi`$, $`\lambda=\log_2(3+2\sqrt2)`$. Take $`u\in(0,1/2)`$ with $`h_2(u)=\kappa`$, where $`h_2`$ is binary entropy. Put $`\sigma=\kappa-\lambda u=0.134307035\ldots`$ and $`\beta=\lambda/(2h_2'(u))=0.270472655\ldots`$. For every fixed Euclidean error $`0<\delta<1`$, with $`a=(1-\delta^2)/\delta^2`$,

~~~math
\chi_\delta(T^{\otimes n})\le R_n(\delta)
 \le a(\xi^n-1)-\Omega_\delta(n^{-\beta}2^{\sigma n}).
~~~

[Ledger card](../../ledger/cards/S48044-additive-saving.md) · [Proof](README.md)

<!-- S48044 6e934c0f9d4a1826 -->

### S48045

**The optimal leading count for the two nearest products is a times the extent with a quantitative remainder**

Let $`F=\cos^2(\pi/8)`$, $`b=(1-2^{-1/4})/2`$ and $`\theta=\log_2((1-b)/F)/\log_2((1-b)/b)`$. For $`R_n`$ of [S48042](#s48042), $`a=(1-\delta^2)/\delta^2`$, $`p(z)=b^{|z|}(1-b)^{n-|z|}`$ and every $`c>0`$,

~~~math
R_n(\delta)\ \ge\ \frac{2c-F^n(1+1/a)+\sum_{z\in\mathbb F_2^n}(p(z)-c)_+^2}{c^2}.
~~~

For fixed $`0<\delta<1`$ this dictionary requires $`R_n(\delta)\ge aF^{-n}-O_\delta(n^{-1/2}2^{nh_2(\theta)})`$, with $`h_2(\theta)=0.198469986\ldots`$.

[Ledger card](../../ledger/cards/S48045-nearest-dictionary-converse.md) · [Proof](README.md)

<!-- S48045 06e076d7d1a4d040 -->

### S48046

**Explicit approximate T lists at error one half through fifty copies**

At Euclidean error $`1/2`$ the approximate ranks of $`T^{\otimes n}`$ for $`n=16,20,24,28,30,32,35,40,45,50`$ are respectively at most $`20,42,87,176,243,351,587,1373,3116,7106`$.

[Ledger card](../../ledger/cards/S48046-prefix-lists.md) · [Proof](README.md)

<!-- S48046 7e2f0241de7b2766 -->

### S48047

**An improved conversion from capture to approximate rank and a threefold bound for joining two approximations**

For $`a=(1-\delta^2)/\delta^2`$ and any stabilizer span of dimension $`d`$ capturing squared weight $`c>0`$ of $`T^{\otimes n}`$,

~~~math
\chi_\delta(T^{\otimes n})\le d\max(1,\lceil a(1/c-1)\rceil)\le\max(1,a)d/c.
~~~

For $`0<\delta<1`$ this implies

~~~math
\chi_\delta(T^{\otimes(m+n)})\le
 \left\lceil 1+\frac1{1-\delta^2}\right\rceil
 \chi_\delta(T^{\otimes m})\chi_\delta(T^{\otimes n}).
~~~

[Ledger card](../../ledger/cards/S48047-rescaled-capture.md) · [Proof](README.md)

<!-- S48047 e3fb2dfffc92633e -->

## Hamming balls

### S48048

**A Hamming ball and its cumulative sums give a family of low-rank matrices**

Put $`C(z)=(1+z)/(1-z)`$, $`f_j(x)=[z^{m-|x|}] C(z)^j/(1-z)`$ on the binary cube of dimension $`n`$, $`0\le 2m<n`$, $`\rho=1/\sqrt2`$, $`t=(1-\rho)/(1+\rho)`$ and $`K_d=\sum_{j\ge0}\sum_x\rho^j f_j(x)f_j(x+y)`$ for $`|y|=d`$, where $`x`$ runs over the cube. Then

~~~math
(1+\rho)(tK_d-K_{d+1})=[z^m u^m](z+u)^d(1+zu)^{n-1-d}\ge0
~~~

for $`0\le d<n`$. In particular $`K_d/K_0\le t^d`$.

[Ledger card](../../ledger/cards/S48048-hamming-ball-lift.md) · [balls](BALLS.md)

<!-- S48048 37588e6940fe70f1 -->

### S48049

**Improved remainder exponent 0.193246 for approximation by the two nearest products**

For $`R_n`$ of [S48042](#s48042), $`\xi=\sec^2(\pi/8)`$, $`a=(1-\delta^2)/\delta^2`$ and every fixed $`0<\delta<1`$,

~~~math
R_n(\delta)\ \ge\ a\xi^n-O_\delta(2^{0.193246n}).
~~~

At $`\delta=1/2`$, $`R_{40}\ge1191`$ and $`R_{50}\ge6296`$. These are bounds in the two-letter dictionary only.

[Ledger card](../../ledger/cards/S48049-two-letter-remainder.md) · [balls](BALLS.md)

<!-- S48049 d9f3f0422caae5bd -->

## Choosing the last check

### S48050

**One final parity check removes a basis with a weighted error estimate**

Take $`w\ge0`$ on the binary cube with $`w(0)=0`$, $`p=2/L`$ for $`L=2^r`$ and $`r\ge1`$, and independent word proposal probabilities $`a_x`$ with $`a_0=0`$. There is an $`r`$-row binary matrix $`G`$ with

~~~math
\begin{aligned}
 &L\sum_{x\in\ker G}w(x)\le \sum_xw(x)-\sum_x a_x w(x)+2D_1/p,\\[2pt]
 &D_1=\sum_{j\ge1}\frac{p^{2j}}{(2j)!}\sum_z w(z) a^{*(2j)}(z),
\end{aligned}
~~~

where $`*`$ is ordinary unnormalized convolution on the binary cube.

[Ledger card](../../ledger/cards/S48050-weighted-basis.md) · [basis](BASIS.md)

<!-- S48050 8ac920a0f0e4f370 -->

### S48051

**The approximate T sampling saving gains a factor of n to the power 0.459054689…**

With the notation of [S48044](#s48044) put $`\gamma=1-3\lambda/(2h_2'(u))=0.188582033\ldots`$. For every fixed Euclidean error $`0<\delta<1`$,

~~~math
\chi_\delta(T^{\otimes n})\le R_n(\delta)
 \le a(\xi^n-1)-\Omega_\delta(n^\gamma 2^{\sigma n}).
~~~

[Ledger card](../../ledger/cards/S48051-basis-saving.md) · [basis](BASIS.md)

<!-- S48051 5897e832ee2a1664 -->

### S48052

**Ordering the word proposals bounds the approximate rank at 60 to 256 T copies**

At Euclidean error $`1/2`$ the rank of $`T^{\otimes n}`$ is at most $`39328,943908,22541515,1902600024,62009413352`$ at $`n=60,80,100,128,150`$, respectively. The last rows in BASIS.md give bounds at 200 and 256 copies too.

[Ledger card](../../ledger/cards/S48052-ordered-basis.md) · [basis](BASIS.md)

<!-- S48052 95c6c940e2b85d18 -->

### S48053

**Weighted approximate T lists at error one half through eighty copies**

At Euclidean error $`1/2`$, $`\chi_{1/2}(T^{\otimes n})`$ is at most $`175,239,349,579,1363,3107,7099,36849,922436`$ at $`n=28,30,32,35,40,45,50,60,80`$, respectively.

[Ledger card](../../ledger/cards/S48053-weighted-prefix-lists.md) · [Proof](README.md)

<!-- S48053 f9e32ba620026958 -->

## Bounds on savings

### S48054

**Binomial coefficients factor the Hamming ball kernel into finitely many matrices**

For $`t=3-2\sqrt2`$, $`0\le m<n/2`$, take $`f_j(i)=t^i(1-t^2)^{j/2}\binom{m-i}j`$ for $`i\le m`$ and $`f_j(i)=0`$ otherwise. Then $`K_d=\sum_{j=0}^m\sum_{x\in\mathbb F_2^n}f_j(|x|)f_j(|x+z|)`$, $`|z|=d`$, satisfies

~~~math
tK_d-K_{d+1}=t^{2m+1}[w^m v^m](w+v)^d(1+wv)^{n-d-1}
~~~

for $`0\le d<n`$. In particular $`K_d\le t^d K_0`$.

[Ledger card](../../ledger/cards/S48054-binomial-matrices.md) · [binomial](BINOMIAL.md)

<!-- S48054 cf4e8e5b89011a13 -->

### S48055

**The exponent of savings with the two nearest products is at most 0.19293387109**

Take any fixed Euclidean error $`0<\delta<1`$, $`a=(1-\delta^2)/\delta^2`$ and $`\xi=4-2\sqrt2`$. The number $`R_n(\delta)`$ of products of the two nearest one-qubit stabilizers needed to approximate $`T^{\otimes n}`$, even with arbitrary complex coefficients, satisfies

~~~math
R_n(\delta)\ge a\xi^n-O_\delta(n^{-1/2}2^{0.19293387109n}).
~~~

At $`\delta=1/2`$ the finite inequalities give $`R_{50}\ge6343`$ and $`R_{80}\ge854387`$.

[Ledger card](../../ledger/cards/S48055-binomial-savings-limit.md) · [binomial](BINOMIAL.md)

<!-- S48055 3328d18174939245 -->

## Explicit examples

### S48056

**Shorter approximate T decompositions at 35, 45 and 60 copies**

At Euclidean error $`1/2`$ the unrestricted approximate stabilizer rank of powers of $`T`$ satisfies

~~~math
\chi_{1/2}(T^{\otimes35})\le576,\qquad
 \chi_{1/2}(T^{\otimes45})\le3094,\qquad
 \chi_{1/2}(T^{\otimes60})\le36844.
~~~

[Ledger card](../../ledger/cards/S48056-weighted-lists-reduced.md) · [Proof](README.md)

<!-- S48056 190691e3a3286124 -->

### S48057

**Completing a partial parity map preserves the expected weight off its domain**

Give binary words weights $`w_z\ge0`$ with $`w_0=0`$. For a binary matrix $`G`$ with $`d`$ rows set $`S(G)=\sum_z w_z-2^d\sum_{Gz=0}w_z`$. For $`A\le\ker G`$ and $`f:A\to\mathbb F_2^s`$ linear, some extension $`Y`$ to all words satisfies

~~~math
S\binom GY-S(G)\ge 2^d\left(\sum_{z\in A}w_z-2^s\sum_{z\in\ker f}w_z\right).
~~~

[Ledger card](../../ledger/cards/S48057-short-syndromes.md) · [Proof](README.md) · [long](LONG.md)

<!-- S48057 34f646b39e2ebf00 -->

### S48058

**Explicit approximate T decompositions at 100, 128 and 150 copies**

At Euclidean error $`1/2`$ the unrestricted approximate rank of $`T^{\otimes n}`$ is at most $`22\,370\,698`$, $`1\,900\,381\,471`$, and $`61\,988\,712\,377`$ for $`n=100,128,150`$, respectively.

[Ledger card](../../ledger/cards/S48058-large-binary-lists.md) · [Proof](README.md) · [long](LONG.md)

<!-- S48058 d5d41608520a0b09 -->

## Biasing the last parity check

### S48059

**The best full-list saving from the even-sum estimate on a basis**

Take $`t=3-2\sqrt2`$, $`\xi=1+t`$, $`w(x)=t^{|x|}`$ for $`x\ne0`$ and $`w(0)=0`$. Let $`L=2^r=\Theta(\xi^n)`$, $`p=2/L`$, $`h_2(u)=\log_2\xi`$ with $`0<u<1/2`$, and $`B=\ln(2/\xi)+u\ln t`$. Define

~~~math
H_n=\max\left\{\sum_{x\ne0}a_x w(x):0\le a_x\le1,\quad p\sum a_x\le Bn\right\}.
~~~

The supremum over proposal probabilities of the certificate $`\sum a_x w(x)-(D_1+D_2)/p`$ with $`D_1`$ as in [S48050](#s48050) and $`0\le D_2\le D_1`$ is $`(1+o(1))H_n`$.

[Ledger card](../../ledger/cards/S48059-basis-optimum.md) · [radial](RADIAL.md) · [basis](BASIS.md)

<!-- S48059 def5795a95335b5d -->

### S48060

**A square of sign monomials bounds the gain from a last parity check**

Let $`K`$ be a binary subspace with nonnegative weights $`w`$ vanishing at zero. Label positions by distinct nonzero words of $`K`$ and allow additional dummy positions. Take nonnegative coefficients $`v(S)`$ indexed by subsets of the positions, with $`\sum_S v(S)^2\le1`$. Assume that between any two indices with positive coefficients the real words in the symmetric difference are independent. For a set $`D`$ of real positions put $`f(D)=\sum_S v(S)v(S\triangle D)`$. Then

~~~math
\max_y\sum_{x\in K}-(-1)^{y\cdot x}w(x)
 \ \ge\sum_{D\ne\emptyset}(-1)^{|D|+1}f(D)\,w\left(\sum_{i\in D}x_i\right)
~~~

with the sum over real positions only.

[Ledger card](../../ledger/cards/S48060-square-row.md) · [radial](RADIAL.md)

<!-- S48060 0ca138749b3a5124 -->

### S48061

**Two entropy inequalities suffice for biasing several shells at once**

Under the hypotheses of RADIAL.md Section 4 on a fixed number of classes of shells with proposal probabilities $`a_{ix}`$ and means $`\mu_i=p\sum_x a_{ix}`$, use $`B,C,s,p`$ there. Assign the three parameters $`(B_i,C_i,\beta_i)`$ of that section to each class. If

~~~math
\sum_i\mu_i B_i\le (B-\epsilon)n,\qquad
 \sum_i\mu_i C_i\le (C-\epsilon)n
~~~

for some fixed $`\epsilon>0`$, some binary matrix $`G`$ with $`r`$ rows satisfies

~~~math
\sum_x w(x)-2^r\sum_{Gx=0} w(x)\ \ge\ \sum_{i,x} a_{ix}\beta_i w(x)-o(nt^s/p).
~~~

[Ledger card](../../ledger/cards/S48061-bias-budgets.md) · [radial](RADIAL.md)

<!-- S48061 6525940c34c5c267 -->

### S48062

**A biased parity check saves at least 32 percent more terms than the optimized basis estimate**

Use $`H_n,L`$ from [S48059](#s48059), $`Z=\xi^n-1`$ and $`a=(1-\delta^2)/\delta^2`$ with fixed $`0<\delta<1`$. For $`L\ge aZ`$ and all sufficiently large $`n`$, a binary list of length $`L`$ has saving $`S\ge1.3235H_n`$. Hence

~~~math
\chi_\delta(T^{\otimes n})\le
 \left\lceil\frac{a(Z+1.3235H_n/(L-1))}{1+1.3235aH_n/(L-1)}\right\rceil .
~~~

The saving over rescaled independent samples is eventually at least $`1.32`$ times that from the optimized certificate in [S48059](#s48059) with the same $`L`$ and thinning rule.

[Ledger card](../../ledger/cards/S48062-bias-factor.md) · [radial](RADIAL.md) · [Proof](README.md)

<!-- S48062 89934a6792575a28 -->

### S48063

**Approximate T rank at 180, 200 and 256 copies from a biased parity check**

At Euclidean error $`1/2`$ the unrestricted approximate rank of $`T^{\otimes n}`$ is at most $`7\,171\,111\,108\,703`$, $`170\,208\,146\,884\,614`$ and $`1\,207\,992\,009\,365\,908\,747`$ for $`n=180,200,256`$, respectively.

[Ledger card](../../ledger/cards/S48063-bias-finite.md) · [radial](RADIAL.md) · [basis](BASIS.md)

<!-- S48063 4a09d4d65d85b399 -->
