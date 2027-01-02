# Approximate lower bounds for T powers

[S48213](#s48213) gives the strongest bound here. The proof uses the planar comparison from *Arithmetic tensor geometry*. Earlier cards record the intermediate exponents.

[Reconstruction](#reconstruction) · [Code constructions](#code-constructions) · [Matching and return positions](#matching-and-return-positions) · [Counting marked positions](#counting-marked-positions) · [Choosing both lists together](#choosing-both-lists-together) · [Counting the selection steps](#counting-the-selection-steps) · [Choosing neighboring blocks together](#choosing-neighboring-blocks-together) · [Matching 26 marks to 23](#matching-26-marks-to-23) · [One matching for three block sizes](#one-matching-for-three-block-sizes) · [Selecting blocks that contain swaps](#selecting-blocks-that-contain-swaps) · [Using zero neighbors](#using-zero-neighbors)

These draft statements are awaiting independent review. Each card link opens the sealed statement, dependencies and proof references in the ledger.

## Reconstruction

### S47922

**Two independent reconstructions from one approximant give a product of errors small enough for planar stability**

Let $`k,D,G,r,M,\mathcal S_s,U=U_s`$ be as in [S47915](../../ledger/cards/S47915-sectors-of-the-partial-swap-characters.md), including the weight condition there, with $`|\mathcal S_s|\le M`$. Put $`d=4^k`$, $`J=2k`$, $`\ell=\lceil2k-r/2+2\log_2(k+1)\rceil`$ and $`\theta=2^{-2k}+16M2^{-\ell}`$. Let $`\psi`$ be either $`(CCZ|+++\rangle)^{\otimes k}`$ or $`T^{\otimes3k}`$, where $`T=(|0\rangle+e^{i\pi/4}|1\rangle)/\sqrt2`$. In the T case suppose additionally that $`\sum_i z_i z'_i z''_i=0`$ in $`\mathbb F_2`$ for every $`z,z',z''\in D`$, including repetitions.

If $`\|f-\psi\|_2\le1/2`$ and $`\chi(f)\le R`$ ([S0001](../../ledger/cards/S0001-stabilizer-rank.md)), there exist two complex $`d\times d`$ matrices $`W_1,W_2`$ such that

1. Each $`W_i`$, read as a tensor on registers of $`k,k,2k`$ qubits, is the sum of at most $`JR`$ tensors $`(\mathrm{id}\otimes\mathrm{id}\otimes K)s'`$ with $`s'`$ a scaled stabilizer state on registers of $`k,k,\ell`$ qubits and $`K`$ an arbitrary linear map from $`\ell`$ to $`2k`$ qubits.
2. With $`*`$ denoting conjugate transpose,

~~~math
\frac{2^{2r}}{d}\|(U-W_1)(U-W_2)^*\|_F^2\le 2^r\theta^2.
~~~

The right side tends to zero as $`k\to\infty`$ uniformly for $`0\le r\le k`$.

[Ledger card](../../ledger/cards/S47922-two-sided-reconstruction-from-a-single-approximant.md) · [Proof](README.md)

<!-- S47922 e78855124e0e712f -->

### S47923

**The planar rank budget with arbitrary maps on the opposite side of each reconstruction**

Let $`x,u,b\in(0,1)`$, $`y_t=\sqrt{1-t^2}`$, $`W_t=2(t+y_t)`$, $`L_x(t)=1-xt-y_xy_t`$ and $`\lambda=4(1-y_u)/W_u\in(0,1)`$. Along any infinite sequence of increasing integers $`k`$ let $`D\le\mathbb F_2^k`$ be a subspace of dimension $`r`$ satisfying

~~~math
\sum_{z\in D\setminus\{0\}}2^{-\lambda|z|}\le 2^{-\gamma k}
 \quad\text{for a fixed }\gamma>4L_x(u)/W_u .
~~~

Let $`U=U_s`$ for a basis matrix and any sector as in [S47915](../../ledger/cards/S47915-sectors-of-the-partial-swap-characters.md). Let $`W_1,W_2`$ be complex $`4^k\times4^k`$ matrices each of which, read as a tensor on $`k,k,2k`$ qubits, is a sum of at most $`N\ge1`$ tensors $`(\mathrm{id}\otimes\mathrm{id}\otimes K)s'`$ with $`s'`$ a scaled stabilizer state on $`k,k,\ell`$ qubits ([S0001](../../ledger/cards/S0001-stabilizer-rank.md)) and $`K`$ an arbitrary linear map from $`\ell`$ to $`2k`$ qubits. Suppose

~~~math
2^{2r-2k}\|(U-W_1)(U-W_2)^*\|_F^2\longrightarrow0.
~~~

Then

~~~math
\liminf_{k\to\infty}\frac{(1+b)\log_2 N-(1-b)(2k-\ell)+2kL_x(b)}{k}\ge0 .
~~~

[Ledger card](../../ledger/cards/S47923-one-reduced-triangle-suffices-for-each-reconstruction.md) · [Proof](README.md)

<!-- S47923 f5be9b5f1de446ee -->

### S47924

**A matched RM(2,7) subcode meets the triple condition with moment exponent 0.20665 at lambda = 578/1279**

Let $`\lambda=578/1279`$, $`I_*=0.20665`$, and fix $`0<\rho<I_*`$. For all sufficiently large multiples $`k`$ of $`120`$ there exists $`D\le\mathbb F_2^k`$ of dimension $`r=\lfloor\rho k\rfloor`$ such that $`\sum_i z_i z'_i z''_i=0`$ in $`\mathbb F_2`$ for all $`z,z',z''\in D`$, including repetitions, and

~~~math
\sum_{z\in D\setminus\{0\}}2^{-\lambda|z|}\le 2^{-(I_*-\rho)k+O(\log k)} .
~~~

[Ledger card](../../ledger/cards/S47924-matched-RM-code-for-direct-T-reconstruction.md) · [Proof](README.md)

<!-- S47924 f72640e3d66681b1 -->

### S47925

**Fixed-error lower exponents 0.008519 for T and 0.027226 for CCZ, with rank at least 2^(cm) times squared fidelity at every length**

Let $`(\psi_m,c)`$ be either $`(T^{\otimes m},0.008519)`$, with $`T=(|0\rangle+e^{i\pi/4}|1\rangle)/\sqrt2`$, or $`((CCZ|+++\rangle)^{\otimes m},0.027226)`$. For every $`m\ge1`$ and every nonzero vector $`v`$ on the qubits of $`\psi_m`$,

~~~math
\chi(v)\ge 2^{cm}\frac{|\langle\psi_m,v\rangle|^2}{\|v\|_2^2}.
~~~

Consequently $`\chi_\delta(\psi_m)\ge (1-\delta^2)2^{cm}`$ for every $`m\ge1`$ and $`0\le\delta<1`$, and $`\chi_\delta(\psi_m)\ge2^{cm}`$ for all sufficiently large $`m`$ at each fixed $`0\le\delta<1`$ ([S0001](../../ledger/cards/S0001-stabilizer-rank.md), [S0040](../../ledger/cards/S0040-capture-and-approximate-rank.md)).

[Ledger card](../../ledger/cards/S47925-fixed-error-rates-T-0.008519-and-CCZ-0.027226.md) · [Proof](README.md)

<!-- S47925 24dc2da1cee3adcc -->

### S47926

**Mixing eight and nine marked coordinates gives fixed-error T lower exponent 0.008523886**

Put $`T=(|0\rangle+e^{i\pi/4}|1\rangle)/\sqrt 2`$ and $`c=337119181047991/39549939000000000`$. For every $`m\ge1`$ and every nonzero $`m`$-qubit vector $`v`$,

~~~math
\chi(v)\ge 2^{cm}\frac{|\langle T^{\otimes m},v\rangle|^2}{\|v\|_2^2}.
~~~

In particular $`\chi_\delta(T^{\otimes m})\ge (1-\delta^2)2^{cm}`$ for all $`0\le\delta<1`$, and $`\chi_\delta(T^{\otimes m})\ge2^{0.008523886m}`$ for all sufficiently large $`m`$ at each such fixed $`\delta`$ ([S0001](../../ledger/cards/S0001-stabilizer-rank.md), [S0040](../../ledger/cards/S0040-capture-and-approximate-rank.md)).

[Ledger card](../../ledger/cards/S47926-mixed-mark-T-lower-bound.md) · [Proof](README.md)

<!-- S47926 960a83dba0e19e02 -->

### S47927

**ATG comparison on three antipodal identity wires in the plane**

Place three identity wires of respective qubit widths $`n_1,n_2,n_3\ge1`$ at three fixed antipodal pairs on the unit circle. Suppose $`X`$ is an arbitrary complex tensor of this format and $`\|I-X\|_F/\|I\|_F=o(1)`$ along a sequence of such widths. Then $`\sup_H H(X)\ge 2(n_1+n_2+n_3)-o(1)`$ over the compatible planar systems of [S47900](../../ledger/cards/S47900-compatible-planar-systems.md).

[Ledger card](../../ledger/cards/S47927-atg-three-antipodal-wires.md) · [Proof](README.md)

<!-- S47927 ef0e848ed13fb1d3 -->

### S47928

**Two-sided reconstruction gives a small-error CCZ lower rate above 0.0587595**

If $`\delta_m\le2^{-0.0576m}`$ then

~~~math
\liminf_{m\to\infty}\frac{\log_2\chi_{\delta_m}(CCZ^{\otimes m})}m
 \ge \frac{516195545888809}{8784883720000000}>0.0587595 .
~~~

[Ledger card](../../ledger/cards/S47928-two-sided-error-exponent-ccz.md) · [Proof](README.md)

<!-- S47928 bd3d0c73710ad13e -->

## Code constructions

### S47929

**An unmeasured control gives small-error T lower rates 0.0195129 and 0.0195865**

For complex approximate stabilizer rank of $`T^{\otimes m}`$ let $`c(\kappa)`$ denote the liminf of the base-two log rank divided by $`m`$ at Euclidean error $`2^{-\kappa m}`$. Using [S47927](#s47927),

~~~math
c(0.0163)\ge0.0195129,\qquad c(0.0192)\ge0.0195865 .
~~~

Using only the four-site comparison [S47912](../../ledger/cards/S47912-ATG-quantitative-stability-of-two-crossing-wires.md) in place of [S47927](#s47927), $`c(0.0163)\ge0.019329`$.

[Ledger card](../../ledger/cards/S47929-control-wire-approximate-T.md) · [Proof](README.md)

<!-- S47929 4be8b3087b0a8474 -->

### S47930

**The partial swaps may use different rectangles for different codewords**

In [S47923](#s47923) one may replace the moment condition with the following. Fix a finite list $`u_i`$ with $`0<u_i<1`$, $`\lambda_i=4(1-y_{u_i})/W_{u_i}\in(0,1)`$ and $`d_i=4L_x(u_i)/W_{u_i}`$. If there is a partition of the nonzero codewords into classes $`D_i`$ such that

~~~math
\sum_i\sum_{z\in D_i}2^{k d_i-\lambda_i |z|}\le 2^{-\epsilon k}
~~~

for a fixed $`\epsilon>0`$, the same rank budget follows.

[Ledger card](../../ledger/cards/S47930-separate-swap-rectangles.md) · [Proof](README.md)

<!-- S47930 6cf992cd22db7ebb -->

### S47931

**Grouping partial swaps by the number of marked ones gives fixed-error T lower exponent 0.008664**

Set $`c=4440973777247/512577468750000`$. For every $`n\ge1`$ and every nonzero $`n`$-qubit vector $`v`$,

~~~math
\chi(v)\ge 2^{cn}\frac{|\langle T^{\otimes n},v\rangle|^2}{\|v\|_2^2}.
~~~

In particular $`\chi_\delta(T^{\otimes n})\ge (1-\delta^2)2^{cn}`$ for $`0\le\delta<1`$. For each fixed such $`\delta`$ this gives $`\chi_\delta(T^{\otimes n})\ge 2^{0.008664n}`$ eventually ([S0001](../../ledger/cards/S0001-stabilizer-rank.md), [S0040](../../ledger/cards/S0040-capture-and-approximate-rank.md)).

[Ledger card](../../ledger/cards/S47931-twenty-five-mark-T-lower-bound.md) · [Proof](README.md)

<!-- S47931 f0664ef68a27f7a7 -->

### S47932

**Fixing 25 Reed–Muller positions gives a fixed-error T lower exponent of 0.00866523**

Put $`c=16104879678163/1858561403437500`$. Every nonzero $`n`$-qubit vector $`v`$ satisfies

~~~math
\chi(v)\ge 2^{cn}\frac{|\langle T^{\otimes n},v\rangle|^2}{\|v\|_2^2}.
~~~

Consequently $`\chi_\delta(T^{\otimes n})\ge (1-\delta^2)2^{cn}`$ for all $`n\ge1`$ and $`0\le\delta<1`$. For each fixed such $`\delta`$ this gives $`\chi_\delta(T^{\otimes n})\ge2^{0.00866523n}`$ eventually ([S0001](../../ledger/cards/S0001-stabilizer-rank.md), [S0040](../../ledger/cards/S0040-capture-and-approximate-rank.md)).

[Ledger card](../../ledger/cards/S47932-fixed-marked-set-T-lower-bound.md) · [Proof](README.md)

<!-- S47932 83a8d59912dcd453 -->

### S47933

**A cover of the zero blocks lowers the price of a partial-swap sum**

In [S47930](#s47930) allow the following additional choice in any class. Write $`k=103m`$ and $`j(z)`$ for the number of zero blocks in a partition into blocks of length 103. For directions $`X,U,C`$ at parameters $`x,u,a`$, choose $`l>0`$ and $`0\le p<1`$. Put $`\alpha=lW_a/W_u`$, $`g=412(1+l-\|U+lC\|)/W_u`$ and $`d=4(L_x(u)+l L_x(a))/W_u`$. Keep $`\lambda=4(1-y_u)/W_u\in(0,1)`$. In the moment condition for that class one may use

~~~math
2^{kd-\lambda|z|}
 (1-p+p2^{g/\alpha})^{-\alpha j(z)}(1-p)^{-\alpha(m-j(z))}
~~~

as the contribution of $`z`$.

[Ledger card](../../ledger/cards/S47933-zero-block-cover.md) · [Proof](README.md)

<!-- S47933 d44debaafd3fe566 -->

### S47934

**Sending zero blocks directly gives a fixed-error T lower exponent of 0.00867617**

Put $`c=147145865215531/16959764765400000`$. Every nonzero $`n`$-qubit vector $`v`$ satisfies

~~~math
\chi(v)\ge 2^{cn}\frac{|\langle T^{\otimes n},v\rangle|^2}{\|v\|_2^2}.
~~~

Consequently $`\chi_\delta(T^{\otimes n})\ge (1-\delta^2)2^{cn}`$ for all $`n\ge1`$ and $`0\le\delta<1`$. For each fixed such $`\delta`$ this gives $`\chi_\delta(T^{\otimes n})\ge2^{0.00867617n}`$ eventually ([S0001](../../ledger/cards/S0001-stabilizer-rank.md), [S0040](../../ledger/cards/S0040-capture-and-approximate-rank.md)).

[Ledger card](../../ledger/cards/S47934-fixed-error-with-zero-blocks.md) · [Proof](README.md)

<!-- S47934 490cf722be84a0f2 -->

### S47935

**A joint matching of affine and quadratic blocks gives fixed-error T lower exponent 0.00867751**

Put $`c=794797649372329/91592778615000000`$. Every nonzero $`n`$-qubit vector $`v`$ satisfies

~~~math
\chi(v)\ge 2^{cn}\frac{|\langle T^{\otimes n},v\rangle|^2}{\|v\|_2^2}.
~~~

Consequently $`\chi_\delta(T^{\otimes n})\ge (1-\delta^2)2^{cn}`$ for all $`n\ge1`$ and $`0\le\delta<1`$. For each fixed such $`\delta`$ this gives $`\chi_\delta(T^{\otimes n})\ge 2^{0.00867751n}`$ eventually ([S0001](../../ledger/cards/S0001-stabilizer-rank.md), [S0040](../../ledger/cards/S0040-capture-and-approximate-rank.md)).

[Ledger card](../../ledger/cards/S47935-mixed-block-cover.md) · [Proof](README.md)

<!-- S47935 766773f405a46802 -->

### S47936

**Four nested covers give a fixed-error T lower exponent of 0.008680069**

Put $`c=52071332708669657/5998953201756000000`$. Every nonzero $`n`$-qubit vector $`v`$ satisfies

~~~math
\chi(v)\ge 2^{cn}\frac{|\langle T^{\otimes n},v\rangle|^2}{\|v\|_2^2}.
~~~

Consequently $`\chi_\delta(T^{\otimes n})\ge (1-\delta^2)2^{cn}`$ for all $`n\ge1`$ and $`0\le\delta<1`$. For each fixed such $`\delta`$ this gives $`\chi_\delta(T^{\otimes n})\ge 2^{0.008680069n}`$ eventually ([S0001](../../ledger/cards/S0001-stabilizer-rank.md), [S0040](../../ledger/cards/S0040-capture-and-approximate-rank.md)).

[Ledger card](../../ledger/cards/S47936-nested-block-covers.md) · [Proof](README.md)

<!-- S47936 a1c34ec07b95a49e -->

### S47937

**Twelve nested covers give a fixed-error T lower exponent of 0.0086801805**

Let $`c=1173015548044327122431/135137229808911000000000`$. Under [S47912](../../ledger/cards/S47912-ATG-quantitative-stability-of-two-crossing-wires.md), for any nonzero $`n`$-qubit vector $`v`$,

~~~math
\chi(v)\ \ge\ 2^{cn}\frac{|\langle T^{\otimes n},v\rangle|^2}{\|v\|_2^2}.
~~~

In particular $`\chi_\delta(T^{\otimes n})\ge(1-\delta^2)2^{cn}`$ for $`n\ge1`$ and $`0\le\delta<1`$. At fixed $`\delta`$ this gives $`\chi_\delta(T^{\otimes n})\ge 2^{0.0086801805n}`$ for all sufficiently large $`n`$ ([S0001](../../ledger/cards/S0001-stabilizer-rank.md), [S0040](../../ledger/cards/S0040-capture-and-approximate-rank.md)).

[Ledger card](../../ledger/cards/S47937-twelve-steps-for-approximate-T.md) · [Proof](README.md)

<!-- S47937 15e010a802202477 -->

## Matching and return positions

### S47938

**Matching across block types gives the T lower exponent 0.00868020028**

Under [S47912](../../ledger/cards/S47912-ATG-quantitative-stability-of-two-crossing-wires.md), for $`c=4766790054119239519/549156689842000000000`$ and every nonzero $`n`$-qubit vector $`v`$,

~~~math
\chi(v)\ge 2^{cn}\frac{|\langle T^{\otimes n},v\rangle|^2}{\|v\|_2^2}.
~~~

Thus $`\chi_\delta(T^{\otimes n})\ge (1-\delta^2)2^{cn}`$ at $`n\ge1`$ and $`0\le\delta<1`$. At each fixed error below one this gives at least $`2^{0.00868020028n}`$ for all sufficiently large $`n`$ ([S0001](../../ledger/cards/S0001-stabilizer-rank.md), [S0040](../../ledger/cards/S0040-capture-and-approximate-rank.md)).

[Ledger card](../../ledger/cards/S47938-bipartite-marked-pairing.md) · [Proof](README.md)

<!-- S47938 f8cad6e7923fe831 -->

### S47939

**Counting known zero positions gives the T lower exponent 0.00868312829**

Under [S47912](../../ledger/cards/S47912-ATG-quantitative-stability-of-two-crossing-wires.md), for $`c=6029178798117061/694355604957812500`$ and every nonzero $`n`$-qubit vector $`v`$,

~~~math
\chi(v)\ge 2^{cn}\frac{|\langle T^{\otimes n},v\rangle|^2}{\|v\|_2^2}.
~~~

Thus $`\chi_\delta(T^{\otimes n})\ge (1-\delta^2)2^{cn}`$ at $`n\ge1`$ and $`0\le\delta<1`$. For fixed error below one this gives at least $`2^{0.00868312829n}`$ at all sufficiently large $`n`$ ([S0001](../../ledger/cards/S0001-stabilizer-rank.md), [S0040](../../ledger/cards/S0040-capture-and-approximate-rank.md)).

[Ledger card](../../ledger/cards/S47939-conditional-neighbors.md) · [Proof](README.md)

<!-- S47939 2ff40cd69cb14fe5 -->

### S47940

**A right cover can reveal more zero positions on the left**

For the two-width bipartite cover of [S47939](#s47939), let $`T_0`$ count the marked zeros, $`J`$ the first designation, and $`K`$ the number of undesignated marks in selected zero right blocks. On $`K\ge J'=\lfloor y(T_0-J)\rfloor`$, the left preimages of $`J'`$ such marks form a uniform subset of the remaining left zero marks conditional on the first images and fixed words, provided the right assignment ignores the residual matching. This gives the two-case sufficient test of Section 18.2.

[Ledger card](../../ledger/cards/S47940-returning-zero-marks.md) · [Proof](README.md)

<!-- S47940 f73fe058a3c13e1e -->

### S47941

**Return positions give the fixed-error T lower exponent 0.00868362120**

Under [S47912](../../ledger/cards/S47912-ATG-quantitative-stability-of-two-crossing-wires.md) take $`c=81071435371455282449/9336132175749600000000`$. For every nonzero $`n`$-qubit vector $`v`$,

~~~math
\chi(v)\ge 2^{cn}\frac{|\langle T^{\otimes n},v\rangle|^2}{\|v\|_2^2}.
~~~

Consequently $`\chi_\delta(T^{\otimes n})\ge(1-\delta^2)2^{cn}`$ for all $`n\ge1`$ and $`0\le\delta<1`$. For fixed error below one, $`2^{0.00868362120n}`$ is a lower bound at all sufficiently large $`n`$ ([S0001](../../ledger/cards/S0001-stabilizer-rank.md), [S0040](../../ledger/cards/S0040-capture-and-approximate-rank.md)).

[Ledger card](../../ledger/cards/S47941-t-return-bound.md) · [Proof](README.md)

<!-- S47941 9bc84afc14a6daca -->

### S47942

**Measured T controls lose at most the collision entropy of their residual phase**

Under [S47912](../../ledger/cards/S47912-ATG-quantitative-stability-of-two-crossing-wires.md), let $`G`$ be a binary $`r\times k`$ matrix of rank $`r`$ as in [S47915](../../ledger/cards/S47915-sectors-of-the-partial-swap-characters.md). Impose the stronger swap test

~~~math
\begin{aligned}
 & \sum_{h\ne0}2^{4k L_x(u)/W_u-\lambda|G^{\mathsf T}h|}\le 2^{-\sigma k},\\[2pt]
 &W_u=2(u+\sqrt{1-u^2}),\qquad \lambda=4(1-\sqrt{1-u^2})/W_u
\end{aligned}
~~~

for fixed $`x,u\in(0,1)`$, $`0<\lambda<1`$ and $`\sigma>0`$. For any diagonal Clifford phase $`C`$ on $`r`$ bits define

~~~math
f(h)=C(h)e^{3\pi i|G^{\mathsf T}h|/4},\qquad Z=\sum_s\left|2^{-r}\sum_h (-1)^{s\cdot h} f(h)\right|^4 .
~~~

Along a family with uniform exponential slack take $`\rho_{\rm eff}=\liminf_k (r+\log_2 Z)/k`$. For any fixed $`b`$ in $`(0,1)`$, with outer parameter $`x`$ as in the test,

~~~math
\liminf_k\frac{\log_2\chi_{1/2}(T^{\otimes 3k})}{3k}\ge
 \frac{(1-b)\rho_{\rm eff}/2-2L_x(b)}{3(1+b)} .
~~~

Here $`L_x(b)=1-xb-\sqrt{(1-x^2)(1-b^2)}`$. For all multiples of a fixed length this gives the squared-fidelity bound at every length as in [S47925](#s47925) ([S0001](../../ledger/cards/S0001-stabilizer-rank.md), [S0040](../../ledger/cards/S0040-capture-and-approximate-rank.md)). No triple condition is needed.

[Ledger card](../../ledger/cards/S47942-collision-entropy.md) · [Proof](README.md) · [collision](COLLISION.md)

<!-- S47942 31bd6d69d8f5c69b -->

### S47943

**The ranks of active parity lists bound the collision probability after a diagonal Clifford**

For the matrix and collision probability of [S47942](#s47942), let the binary column cubics sum to $`\sum_{j=1}^p v_j^{\otimes 3}`$, with all tensor entries included. For uniform $`u\in\mathbb F_2^r`$, put $`I=\{j:v_j\cdot u=1\}`$, $`d=\dim\operatorname{span}\{v_j:j\in I\}`$, $`A=\sum_{j\in I}v_jv_j^{\mathsf T}`$. Without a swap test or external comparison,

~~~math
(3/4)^p\le\mathbb E_u2^{-d}\le\max_C Z\le\mathbb E_u2^{-\operatorname{rank} A}.
~~~

All three inequalities are equalities when the $`v_j`$ are independent.

[Ledger card](../../ledger/cards/S47943-cubic-signs.md) · [Proof](README.md) · [collision](COLLISION.md)

<!-- S47943 b6369029c3300b41 -->

### S47944

**A measured code can give a stronger bound than any triple subcode at the same directions**

Let $`r/k=8317/50000`$, $`G=[I_r\mid A\mid A]`$ over the binary field with $`(k-r)/2`$ integral. There exist such matrices with effective dimension $`r\log_2(3/2)`$ for which [S47942](#s47942) at the directions in COLLISION.md gives a T exponent above $`0.00450248`$ under [S47912](../../ledger/cards/S47912-ATG-quantitative-stability-of-two-crossing-wires.md). Every subcode obeying the triple condition gives less than $`0.00382768`$ in the original formula at the same outer and triangle directions. These are bounds delivered by the formulas on this family, with no upper bound on the true exponent ([S0001](../../ledger/cards/S0001-stabilizer-rank.md), [S0040](../../ledger/cards/S0040-capture-and-approximate-rank.md)).

[Ledger card](../../ledger/cards/S47944-systematic-pairs.md) · [Proof](README.md) · [collision](COLLISION.md)

<!-- S47944 977cb6eba5c8743e -->

## Counting marked positions

### S47945

**Using all selected marks with a quadratic loss in the band width**

In the matched code of [S47938](#s47938), suppose $`j`$ marks are one on each side, $`T_0=N-j`$ is linear in the code length and $`a`$ left blocks vanish. On a fixed band $`0<l\le25a/T_0\le u<1`$ select $`\lceil\theta a\rceil`$ of those blocks by [S47939](#s47939), with $`0<\theta<1`$. Designate the partners of all $`25\lceil\theta a\rceil`$ marks of these blocks. For a nonnegative summand, its conditional expectation given equality is bounded, up to a polynomial, by the expectation under independent designation with probability $`e=\theta(l+u)/2`$, weighted by

~~~math
2^{-ra+rD/(25\theta)+\epsilon T_0},\qquad
 \epsilon=\frac{14427}{10000}
 \frac{\theta^2(u-l)^2}{8\min_{s\in\{l,u\}}\theta s(1-\theta s)}.
~~~

Here $`D`$ counts independent designations and $`r`$ is any fixed real number. One may use a finite decreasing list of return fractions terminating at zero with the shortfall multipliers in TILTS.md.

[Ledger card](../../ledger/cards/S47945-exact-designation.md) · [Proof](README.md) · [tilts](TILTS.md)

<!-- S47945 0de27300aa247538 -->

### S47946

**Four cover steps give the fixed-error T lower exponent 0.00868381401**

Under [S47912](../../ledger/cards/S47912-ATG-quantitative-stability-of-two-crossing-wires.md), put $`c=626339482034589597961/72127233632220000000000`$. For every $`n\ge1`$, every nonzero $`n`$-qubit vector $`v`$ and $`0\le\delta<1`$,

~~~math
\chi(v)\ge2^{cn}\frac{|\langle T^{\otimes n},v\rangle|^2}{\|v\|_2^2},
 \qquad
 \chi_\delta(T^{\otimes n})\ge(1-\delta^2)2^{cn}.
~~~

For fixed $`\delta<1`$ the lower bound $`2^{0.00868381401n}`$ holds at all sufficiently large $`n`$ ([S0001](../../ledger/cards/S0001-stabilizer-rank.md), [S0040](../../ledger/cards/S0040-capture-and-approximate-rank.md)).

[Ledger card](../../ledger/cards/S47946-tilted-return-exponent.md) · [Proof](README.md) · [tilts](TILTS.md)

<!-- S47946 0094101a13992baf -->

### S47947

**Opposite tags suppress agreement at small marked weights**

Use the two sets of marks in [S47938](#s47938). Give the first and last twelve marks in each block tags $`-1`$ and $`+1`$ in the orders in marks.cpp, with tag zero on a remaining mark. For the two lists $`u,v`$ give the matching $`\pi`$ probability proportional to $`\prod_i(1-\gamma u_i v_{\pi(i)})`$, where $`\gamma=19/500`$. Revealing the sets of ones, designations, returns and remaining zeros in [S47945](#s47945) costs at most a polynomial factor times

~~~math
\exp\left(-\gamma\sum_i S_iT_i/n_i\right)
~~~

relative to the uniform matching, where $`S_i,T_i`$ are the two tag sums in a nonempty class of size $`n_i`$. Use exchangeable orders within blocks for partial selections. For the unselected tails of [S47946](#s47946) with $`0.016\le t\le0.03`$ the tilted marked-weight sum at $`j=600mt^2/(1+t^2)`$ is bounded, up to a polynomial, by the uniform polynomial majorant times $`\exp(-jD)`$, with $`D>0`$ given by (5) in MATCHING.md.

[Ledger card](../../ledger/cards/S47947-matching-bias.md) · [Proof](README.md) · [tilts](TILTS.md) · [matching](MATCHING.md)

<!-- S47947 f4f59f8e6162bbbe -->

### S47948

**Biased matching gives the fixed-error T lower exponent 0.00868381690**

Under [S47912](../../ledger/cards/S47912-ATG-quantitative-stability-of-two-crossing-wires.md), put $`c=6263396905471127139373/721272336322200000000000`$. For every $`n\ge1`$, nonzero $`n`$-qubit vector $`v`$ and $`0\le\delta<1`$,

~~~math
\chi(v)\ge 2^{cn}\frac{|\langle T^{\otimes n},v\rangle|^2}{\|v\|^2},
 \qquad
 \chi_\delta(T^{\otimes n})\ge (1-\delta^2)2^{cn}.
~~~

For each fixed $`0\le\delta<1`$ the lower bound $`2^{0.00868381690n}`$ holds for all sufficiently large $`n`$ ([S0001](../../ledger/cards/S0001-stabilizer-rank.md), [S0040](../../ledger/cards/S0040-capture-and-approximate-rank.md)).

[Ledger card](../../ledger/cards/S47948-biased-return-exponent.md) · [Proof](README.md) · [tilts](TILTS.md) · [matching](MATCHING.md)

<!-- S47948 297a6ca4cbc72520 -->

## Choosing both lists together

### S47949

**A common outer fold can charge word-dependent choices by relative entropy**

In the outer cover of [S47936](#s47936) with relative width $`\alpha>0`$, let $`i`$ specify a pair of lists of blocks to send directly and a profile for the remaining blocks. Let $`Q`$ be a word-independent prior on these choices with nonzero masses at least $`2^{-O(m)}`$. Suppose the number of words is at most exponential in $`m`$ and their possible positive charges $`C_i`$ take only polynomially many values per word. For any word-dependent distribution $`K`$ on valid choices of positive prior mass, one can use the charge

~~~math
2^{\mathbb E_K \log_2 C_i+\alpha D_2(K\Vert Q)}
~~~

for that word up to a common polynomial factor, where $`D_2`$ denotes relative entropy in bits. Here a choice must work on every group assigned to it with factor $`C_i`$, before the final fold over choices.

[Ledger card](../../ledger/cards/S47949-joint-cover.md) · [Proof](README.md) · [tilts](TILTS.md) · [average](AVERAGE.md)

<!-- S47949 3e22484682b07008 -->

### S47950

**Two conditional means suffice to count the return positions**

Use the uniform matching of [S47938](#s47938) and the conditional distributions of AVERAGE.md, Section 2. Retain matchings with at most $`\lceil\log m\rceil`$ vertices whose radius-two neighborhood is not a tree. They have probability $`1-o(1)`$. For fixed compatible words, reveal which right marks meet zero left blocks and let $`k`$ count them on each right block. For an edge to a zero right block the two conditional return probabilities are

~~~math
b_k^0=\mathbb E_{\mathrm{Bin}(k-1,\theta)}\beta_{ks},\qquad
 b_k^1=\mathbb E_{\mathrm{Bin}(k,\theta)}\beta_{ks},
~~~

with $`b_0^0=0`$. With the monotonicities in (3), the expected left charge multiplied by the indicator of retention is bounded up to a polynomial by the product of binomial averages in (5) with means per trial (4). The expectation is over the remaining uniform permutations, before conditioning on retention.

[Ledger card](../../ledger/cards/S47950-conditional-returns.md) · [Proof](README.md) · [tilts](TILTS.md) · [average](AVERAGE.md)

<!-- S47950 db5b6c5b049681d1 -->

### S47951

**A two-coordinate correction for the cost of atypical returns**

In the setting of [S47950](#s47950), use the counting polynomials and constants of AVERAGE.md, Sections 4–5, with $`\kappa_i l_i^2>B_i'`$ for both coordinates. The first moment on a joint row is controlled by the two polynomials at the anchor with a multiplier $`\exp(25m\Lambda)`$ up to polynomial factors. In particular the sufficient test for that row is

~~~math
\frac{L_*^{24}R(t)^{25}e^{25\Lambda}}{(1+t^2)^{600}}<2^{821-5072(\rho+d)} .
~~~

This test does not require independence between the two empirical means.

[Ledger card](../../ledger/cards/S47951-two-return-means.md) · [Proof](README.md) · [tilts](TILTS.md) · [average](AVERAGE.md)

<!-- S47951 b94a6f985a4e243c -->

### S47952

**Joint selection gives the fixed-error T lower exponent 0.00868412305**

Under [S47912](../../ledger/cards/S47912-ATG-quantitative-stability-of-two-crossing-wires.md), put $`c=3262437233994228721/375678374673900000000`$. For every $`n\ge1`$, nonzero $`n`$-qubit vector $`v`$ and $`0\le\delta<1`$,

~~~math
\chi(v)\ge 2^{cn}\frac{|\langle T^{\otimes n},v\rangle|^2}{\|v\|^2},
 \qquad
 \chi_\delta(T^{\otimes n})\ge (1-\delta^2)2^{cn}.
~~~

At each fixed $`0\le\delta<1`$, rank is at least $`2^{0.00868412305n}`$ for all sufficiently large $`n`$ ([S0001](../../ledger/cards/S0001-stabilizer-rank.md), [S0040](../../ledger/cards/S0040-capture-and-approximate-rank.md)).

[Ledger card](../../ledger/cards/S47952-joint-return-exponent.md) · [Proof](README.md) · [tilts](TILTS.md) · [average](AVERAGE.md)

<!-- S47952 97ca0bd152cca78b -->

## Counting the selection steps

### S47953

**Counting the information revealed at successive rectangles**

Use the nested rectangles of [S47936](#s47936) and natural logs. Suppose each zero block may be supplied directly at a step of its choice, with saving $`ng_i`$ at step $`i`$ for a block of length $`n`$. For a fixed class of words and any conditional law of valid labels given the word, its log charge before transport is at most the supremum over word distributions of

~~~math
H(W)+\mathbb E |W|\ln q-\mathbb E\sum_{\rm selected} n g_i
   +\sum_{j=1}^L(\alpha_j-\alpha_{j-1})I(W;Y_j).
~~~

Here $`\alpha_0=0`$, the other $`\alpha_j`$ are the relative increases of semiperimeter from the first rectangle, and $`Y_j`$ lists the selected blocks and step labels at levels $`j`$ and above.

[Ledger card](../../ledger/cards/S47953-prefix-cover.md) · [Proof](README.md) · [entropy](ENTROPY.md)

<!-- S47953 896e33f406927f80 -->

### S47954

**The matching reduces the entropy bound for the two lists**

Take the uniform matching of [S47938](#s47938) with $`N=600m`$ edges. Classify the words by the block frequencies on both sides and the joint counts of zero neighbors on edges joining zero blocks, as in ENTROPY.md, Section 3. Independently label each zero block using a law depending on its side and number of zero neighbors. On a set of matchings of probability tending to one, the word count bound (2) there holds together with

~~~math
H(Y_j)/N\le H(\mathcal X_j)/25+H(\mathcal Y_j)/24
       -I(\mathcal X_j;\mathcal Y_j)+o(1)
~~~

for every word distribution in each class. The script letters are the two endpoint labels of a uniform edge at level $`j`$. All entropies use natural logs.

[Ledger card](../../ledger/cards/S47954-matched-prefixes.md) · [Proof](README.md) · [entropy](ENTROPY.md)

<!-- S47954 0d36e1d5e1b3d5fe -->

### S47955

**Eliminating both empirical distributions of neighbor counts**

In the interior of the box of ENTROPY.md, Section 6, use the positive reference tables and conditional label laws of Sections 4–5. When both side parameters $`\omega`$ are below one, an upper bound per edge for the charge of [S47953](#s47953) up to $`o(1)`$ is (2) of ENTROPY.md with the three degree and edge divergences omitted, plus $`K_0`$ and one copy of (7) per side. The binary penalty for the joint zero fractions remains.

[Ledger card](../../ledger/cards/S47955-neighbor-entropy-cost.md) · [Proof](README.md) · [entropy](ENTROPY.md)

<!-- S47955 cb3f967e30470af3 -->

### S47956

**Eight steps give an admissible swap rate of 0.161730835**

For the uniform matching of [S47938](#s47938), take $`X`$ from $`(493,1710)`$ in the circle parametrization of [S47936](#s47936) and $`\rho=0.161730835`$. For every sufficiently large $`m`$ there is a triple code of length $`k=5072m`$ and dimension $`\lfloor\rho k\rfloor`$ for which the nonidentity signed swap sum has a uniform linear saving in all the compatible planar systems at $`X`$. The trace sum $`\sum_{z\ne0}2^{-|z|}`$ is exponentially small in $`k`$.

[Ledger card](../../ledger/cards/S47956-eight-step-matching.md) · [Proof](README.md) · [entropy](ENTROPY.md)

<!-- S47956 8f4b28cb350fb272 -->

### S47957

**Counting the selection steps gives the fixed-error T lower exponent 0.00868438653**

Under [S47912](../../ledger/cards/S47912-ATG-quantitative-stability-of-two-crossing-wires.md), put $`c=4060987751010465853/467619414973200000000`$. For each $`n\ge1`$, nonzero $`n`$-qubit vector $`v`$ and $`0\le\delta<1`$,

~~~math
\chi(v)\ge 2^{cn}\frac{|\langle T^{\otimes n},v\rangle|^2}{\|v\|^2},
 \qquad
 \chi_\delta(T^{\otimes n})\ge (1-\delta^2)2^{cn}.
~~~

For each fixed $`0\le\delta<1`$ the approximate rank is at least $`2^{0.00868438653n}`$ for all sufficiently large $`n`$ ([S0001](../../ledger/cards/S0001-stabilizer-rank.md), [S0040](../../ledger/cards/S0040-capture-and-approximate-rank.md)).

[Ledger card](../../ledger/cards/S47957-prefix-t-exponent.md) · [Proof](README.md) · [entropy](ENTROPY.md)

<!-- S47957 ac63b05ddd22376e -->

## Choosing neighboring blocks together

### S47958

**Making neighboring zero blocks more likely to be chosen together**

In the matched code of [S47954](#s47954) use the conditional law of Section 1 of COUPLING.md, with scores in $`[0,1]`$ and parameters satisfying (8). For each word, the marginal law at every block stays unchanged. On a set of matchings of probability tending to one, the upper bound on the charge of [S47953](#s47953) per edge obtained from (2)–(4) of ENTROPY.md can be reduced by

~~~math
hz\,\mathbb E_P D_{kl}
~~~

up to $`o(1)`$, with $`D_{kl}`$ from (9) of COUPLING.md. This holds uniformly over distributions on subsets of each word class. Here the independent-label bound uses (4) with the last divergence discarded and the same reference tables.

[Ledger card](../../ledger/cards/S47958-neighbor-labels.md) · [Proof](README.md) · [entropy](ENTROPY.md) · [coupling](COUPLING.md)

<!-- S47958 843616fd7de8b354 -->

### S47959

**Controlling the dependence cost for all neighbor count distributions**

Use [S47958](#s47958) inside the boxes of ENTROPY.md, Section 6. Choose the signed table $`L`$ and the bound $`\beta`$ of Section 3 of COUPLING.md. Suppose $`0<\eta=D\beta<1`$ on each side and $`\omega/(1-\eta)<1`$. Then (7) of ENTROPY.md with the replacements of Section 4 of COUPLING.md gives a valid per-side bound in the estimate for [S47953](#s47953), keeping $`K_0`$ and the binary information penalty once. The signed table replaces the fourth-power term in (5) of ENTROPY.md.

[Ledger card](../../ledger/cards/S47959-centered-label-cost.md) · [Proof](README.md) · [entropy](ENTROPY.md) · [coupling](COUPLING.md)

<!-- S47959 d0399e429271f8f9 -->

### S47960

**An admissible swap rate of 0.161730805 at a new direction**

For the uniform matching of [S47938](#s47938), take $`X`$ from $`(6242,21651)`$ in the circle parametrization of [S47936](#s47936) and $`\rho=0.161730805`$. For every sufficiently large $`m`$ there is a triple code of length $`k=5072m`$ and dimension $`\lfloor\rho k\rfloor`$ for which the nonidentity signed swap sum has a uniform linear saving in all the compatible planar systems at $`X`$. The trace sum $`\sum_{z\ne0}2^{-|z|}`$ is exponentially small in $`k`$.

[Ledger card](../../ledger/cards/S47960-coupled-swap-rate.md) · [Proof](README.md) · [entropy](ENTROPY.md) · [coupling](COUPLING.md)

<!-- S47960 51f559a6950a857b -->

### S47961

**Neighboring choices give the fixed-error T lower exponent 0.00868451234**

Under [S47912](../../ledger/cards/S47912-ATG-quantitative-stability-of-two-crossing-wires.md), put $`c=23546147355444207215353/2711280314177876400000000`$. For each $`n\ge1`$, nonzero $`n`$-qubit vector $`v`$ and $`0\le\delta<1`$,

~~~math
\chi(v)\ge 2^{cn}\frac{|\langle T^{\otimes n},v\rangle|^2}{\|v\|^2},
 \qquad
 \chi_\delta(T^{\otimes n})\ge (1-\delta^2)2^{cn}.
~~~

For each fixed $`0\le\delta<1`$ the approximate rank is at least $`2^{0.00868451234n}`$ for all sufficiently large $`n`$ ([S0001](../../ledger/cards/S0001-stabilizer-rank.md), [S0040](../../ledger/cards/S0040-capture-and-approximate-rank.md)).

[Ledger card](../../ledger/cards/S47961-coupled-t-exponent.md) · [Proof](README.md) · [entropy](ENTROPY.md) · [coupling](COUPLING.md)

<!-- S47961 6cac7bdfff78eaad -->

## Matching 26 marks to 23

### S48202

**A 26 and 23 mark split gives an admissible swap rate of 0.16194133**

Use $`23m`$ left blocks of $`\mathrm{RM}(2,7)`$ with 26 marks each and $`26m`$ right blocks with 23 marks each as in SPLIT.md. Take $`X`$ from $`(10619,36794)`$ in the parametrization of [S47936](#s47936) and $`\rho=0.16194133`$. For every sufficiently large $`m`$ the construction yields a triple code of length $`k=5076m`$ and dimension $`\lfloor\rho k\rfloor`$ with a uniform linear saving for the nonidentity signed swap sum in the compatible planar systems at $`X`$. The trace sum $`\sum_{z\ne0}2^{-|z|}`$ is exponentially small in $`k`$.

[Ledger card](../../ledger/cards/S48202-split-swap-code.md) · [Proof](README.md) · [entropy](ENTROPY.md) · [coupling](COUPLING.md) · [split](SPLIT.md)

<!-- S48202 8a0f227da5bcf563 -->

### S48203

**Changing the marked coordinates gives a fixed-error T lower exponent of 0.00868469116**

Under [S47912](../../ledger/cards/S47912-ATG-quantitative-stability-of-two-crossing-wires.md), put $`c=321298221413734557483/36995929413928286500000`$. For each $`n\ge1`$, nonzero $`n`$-qubit vector $`v`$ and $`0\le\delta<1`$,

~~~math
\chi(v)\ge 2^{cn}\frac{|\langle T^{\otimes n},v\rangle|^2}{\|v\|^2},
 \qquad
 \chi_\delta(T^{\otimes n})\ge (1-\delta^2)2^{cn}.
~~~

For each fixed $`0\le\delta<1`$ the approximate rank is at least $`2^{0.00868469116n}`$ for all sufficiently large $`n`$ ([S0001](../../ledger/cards/S0001-stabilizer-rank.md), [S0040](../../ledger/cards/S0040-capture-and-approximate-rank.md)).

[Ledger card](../../ledger/cards/S48203-split-t-exponent.md) · [Proof](README.md) · [entropy](ENTROPY.md) · [coupling](COUPLING.md) · [split](SPLIT.md)

<!-- S48203 23d3511768f41732 -->

## One matching for three block sizes

### S48204

**The entropy of zero blocks pays for the degree seen on a matched edge**

In the history bound of [S47953](#s47953) allow positive fractions $`w_D`$ of the left edges to come from blocks of different degrees $`D`$. Write $`D_{\max}=\max D`$ and $`p_D`$ for the fraction of degree-$`D`$ blocks that are zero. Let $`p=\sum_D w_D p_D>0`$ and $`r_D=w_Dp_D/p`$. Use strictly interior references $`p_D^0`$ and the corresponding $`p^0,r^0`$. The loss per edge on replacing the tangents to the binary entropies by the entropies themselves is at least

~~~math
\frac{D_{\rm bin}(p\Vert p^0)+p\mathcal D(r\Vert r^0)}{D_{\max}}.
~~~

Thus for $`\beta D_{\max}<1`$ the conditional label estimate of [S47959](#s47959) on types that include the degree can use a common fraction $`\beta D_{\max}`$ of each count divergence. It requires only a pooled mean for the fraction of zero neighbors.

[Ledger card](../../ledger/cards/S48204-zero-block-degree-cost.md) · [Proof](README.md) · [entropy](ENTROPY.md) · [coupling](COUPLING.md) · [split](SPLIT.md) · [mixture](MIXTURE.md)

<!-- S48204 b5dcb5eebac2e175 -->

### S48205

**A mixture of 25 and 26 marks gives an admissible swap rate of 0.162464497**

Use $`22m`$ blocks with 26 marks and $`13m`$ with 25 on the left and $`39m`$ with 23 on the right as in MIXTURE.md. All blocks are copies of $`\mathrm{RM}(2,7)`$. Take $`X`$ from $`(11138,38491)`$ in the parametrization of [S47936](#s47936). For all sufficiently large $`m`$ this construction yields a code satisfying the triple condition of length $`k=7678m`$ and dimension $`\lfloor 0.162464497k\rfloor`$. The signed sum of the nonidentity swaps admits a uniform linear saving in the compatible planar systems at $`X`$, and the trace sum $`\sum_{z\ne0}2^{-|z|}`$ is exponentially small in $`k`$.

[Ledger card](../../ledger/cards/S48205-mixed-left-swap-code.md) · [Proof](README.md) · [entropy](ENTROPY.md) · [coupling](COUPLING.md) · [split](SPLIT.md) · [mixture](MIXTURE.md)

<!-- S48205 2bfaa6a55172aa34 -->

### S48206

**Mixed block sizes give a fixed-error T lower exponent of 0.00868510330**

Under [S47912](../../ledger/cards/S47912-ATG-quantitative-stability-of-two-crossing-wires.md), put $`c=27658945958538723061529/3184642139502061680000000`$. For each $`n\ge1`$, nonzero $`n`$-qubit vector $`v`$ and $`0\le\delta<1`$,

~~~math
\chi(v)\ge 2^{cn}\frac{|\langle T^{\otimes n},v\rangle|^2}{\|v\|^2},
 \qquad
 \chi_\delta(T^{\otimes n})\ge (1-\delta^2)2^{cn}.
~~~

For each fixed $`0\le\delta<1`$ the approximate rank is at least $`2^{0.00868510330n}`$ for all sufficiently large $`n`$ ([S0001](../../ledger/cards/S0001-stabilizer-rank.md), [S0040](../../ledger/cards/S0040-capture-and-approximate-rank.md)).

[Ledger card](../../ledger/cards/S48206-mixed-left-t-exponent.md) · [Proof](README.md) · [entropy](ENTROPY.md) · [coupling](COUPLING.md) · [split](SPLIT.md) · [mixture](MIXTURE.md)

<!-- S48206 b786dba31b4832b4 -->

## Selecting blocks that contain swaps

### S48207

**A selected block may contain swaps**

Use the nested rectangles of [S47936](#s47936) with decreasing ratios of first to second coordinates of the corners $`V_i`$, starting with $`V_0=U`$. In the information bound of [S47953](#s47953) a block of retained length $`n`$ and retained weight $`H`$ may take any positive label $`i`$, with saving in nats

~~~math
n g_i-H\frac{4\ln 2}{W_U}(1-\|P_i\|_2),\qquad
 P_i=\frac{U_y}{V_{i,y}}V_i .
~~~

Here $`g_i=4(\ln 2)(s_i-\|V_i\|_2)/W_U`$ and $`W_U=2(U_x+U_y)`$. The disclosure term is unchanged.

[Ledger card](../../ledger/cards/S48207-nonzero-block-path.md) · [Proof](README.md) · [entropy](ENTROPY.md) · [coupling](COUPLING.md) · [split](SPLIT.md) · [mixture](MIXTURE.md) · [nonzero](NONZERO.md)

<!-- S48207 c10594eb2d9d2b89 -->

### S48208

**A conditional mark count for selected nonzero blocks**

Use the uniform matching of [S48204](#s48204) and the paths in [S48207](#s48207). Impose the total variation and probability bounds of NONZERO.md, Sections 2–3. For nonzero blocks drawn independently given the word, with label law depending only on degree and retained weight, the word count bound holds with the following replacement for each nonzero monomial of degree $`j`$ and retained weight $`H`$.

~~~math
q^H t^j\exp\left(-A_H-(D-j)\xi_-\sum_i p_i r_i\right).
~~~

Here $`D`$ is the block degree, $`p_i`$ its positive label probabilities, and $`A_H,\xi_-,r_i`$ are given by (4)–(6) and the mark fraction in Section 3. Use the revised marginal coefficients in Section 2 of NONZERO.md.

[Ledger card](../../ledger/cards/S48208-nonzero-mark-average.md) · [Proof](README.md) · [entropy](ENTROPY.md) · [coupling](COUPLING.md) · [split](SPLIT.md) · [mixture](MIXTURE.md) · [nonzero](NONZERO.md)

<!-- S48208 6c93eab54af5bf8e -->

### S48209

**An admissible swap rate of 0.162464455 at a new direction**

Use the three block sizes of [S48205](#s48205) with $`X`$ from $`(1099,3798)`$ in the circle parametrization of [S47936](#s47936). For every sufficiently large $`m`$ there is a code satisfying the triple condition of length $`k=7678m`$ and dimension $`\lfloor 0.162464455 k\rfloor`$. The signed sum of nonzero partial swaps has uniform planar price at most $`4k-\Omega(k)`$ at $`X`$, and the nonzero trace sum $`\sum_{z\ne0}2^{-|z|}`$ tends to zero.

[Ledger card](../../ledger/cards/S48209-nonzero-swap-rate.md) · [Proof](README.md) · [entropy](ENTROPY.md) · [coupling](COUPLING.md) · [split](SPLIT.md) · [mixture](MIXTURE.md) · [nonzero](NONZERO.md)

<!-- S48209 a4f2196a1de110ed -->

### S48210

**Allowing swaps in selected blocks gives a fixed-error T lower exponent of 0.00868523623**

Under [S47912](../../ledger/cards/S47912-ATG-quantitative-stability-of-two-crossing-wires.md), put $`c=1346489565969950784091/155032002617664048000000`$. For every $`n\ge1`$, nonzero $`n`$-qubit vector $`v`$ and $`0\le\delta<1`$,

~~~math
\chi(v)\ge 2^{cn}\frac{|\langle T^{\otimes n},v\rangle|^2}{\|v\|_2^2},
 \qquad
 \chi_\delta(T^{\otimes n})\ge(1-\delta^2)\,2^{cn}.
~~~

For fixed $`0\le\delta<1`$ the approximate rank is at least $`2^{0.00868523623n}`$ for all sufficiently large $`n`$ ([S0001](../../ledger/cards/S0001-stabilizer-rank.md), [S0040](../../ledger/cards/S0040-capture-and-approximate-rank.md)).

[Ledger card](../../ledger/cards/S48210-nonzero-t-exponent.md) · [Proof](README.md) · [entropy](ENTROPY.md) · [coupling](COUPLING.md) · [split](SPLIT.md) · [mixture](MIXTURE.md) · [nonzero](NONZERO.md)

<!-- S48210 6e5193eeb1999f2f -->

## Using zero neighbors

### S48211

**A nonzero block can choose its label using the number of zero neighbors**

Use the matching in [S48204](#s48204) and the label paths in [S48207](#s48207). In the setting of HITS.md, Sections 1–3, a nonzero block of degree $D$, retained weight $H$ and $j$ marked ones can choose label probabilities after learning $`k=\min(K,10)`$, where $K$ counts marks that meet a zero block. Impose $`p_B\le0.024`$ at each such block. If $`\sum_B D_Bp_B/N\le0.0014`$ on each side, the multiplier on the nonzero word polynomial is bounded above by (4) of HITS.md with the charge (2). If one side violates its average bound, (5) on that side with the threshold raised by $`0.22\cdot0.0014`$ gives an upper bound using only labels on zero blocks.

[Ledger card](../../ledger/cards/S48211-conditional-hit-count.md) · [Reconstruction](README.md) · [matching](MIXTURE.md) · [nonzero blocks](NONZERO.md) · [proof](HITS.md) · [verifier](verify_hits.py)

<!-- S48211 614ede4ecb3eb2ca -->

### S48212

**A code rate of 0.162466063 for partial swaps with labels chosen from neighbor counts**

Use the three block degrees of [S48205](#s48205) with outer direction $X$ given by the circle pair $(7853,27139)$ in [S47936](#s47936). For all sufficiently large $m$ there is a code satisfying the triple condition of length $k=7678m$ and dimension $`\lfloor0.162466063 k\rfloor`$. The signed sum of nonzero partial swaps has uniform planar price at most $`4k-\Omega(k)`$ at $X$, and the trace sum $`\sum_{z\ne0}2^{-|z|}`$ tends to zero.

[Ledger card](../../ledger/cards/S48212-hit-count-swap-rate.md) · [Reconstruction](README.md) · [matching](MIXTURE.md) · [nonzero blocks](NONZERO.md) · [proof](HITS.md) · [verifier](verify_hits.py)

<!-- S48212 a0bbfa2b3a4bd35b -->

### S48213

**A fixed-error T lower exponent of 0.00868535196 from the number of zero neighbors**

Under [S47912](../../ledger/cards/S47912-ATG-quantitative-stability-of-two-crossing-wires.md), put $c=171880416928108795355779/19789689318761359920000000$. For every $`n\ge1`$, nonzero $n$-qubit vector $v$ and $`0\le\delta<1`$,
~~~math
\chi(v)\ge 2^{cn}\frac{|\langle T^{\otimes n},v\rangle|^2}{\|v\|_2^2},
\qquad
\chi_\delta(T^{\otimes n})\ge(1-\delta^2)2^{cn}.
~~~
For fixed $`0\le\delta<1`$ the approximate rank is at least $`2^{0.00868535196n}`$ for all sufficiently large $n$ ([S0001](../../ledger/cards/S0001-stabilizer-rank.md), [S0040](../../ledger/cards/S0040-capture-and-approximate-rank.md)).

[Ledger card](../../ledger/cards/S48213-hit-count-t-exponent.md) · [Reconstruction](README.md) · [matching](MIXTURE.md) · [nonzero blocks](NONZERO.md) · [proof](HITS.md) · [verifier](verify_hits.py)

<!-- S48213 f9f8b159c0e68e11 -->
