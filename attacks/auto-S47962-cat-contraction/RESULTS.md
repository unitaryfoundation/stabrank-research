# Exact upper bounds for T powers and symmetric states

[S48151](#s48151) gives the strongest bound on T powers here. The earlier estimates show which savings enter the final calculation. The separate [dictionary classification](#s48155) gives lower bounds of 41 and 62 words on seven and eight pairs.

[Magic cats](#magic-cats) · [Symmetric qubit states](#symmetric-qubit-states) · [Face states and repeated controls](#face-states-and-repeated-controls) · [Product inequalities](#product-inequalities) · [Projecting both endpoints](#projecting-both-endpoints) · [Corrections after fixing a prefix](#corrections-after-fixing-a-prefix) · [Changing the control coefficients](#changing-the-control-coefficients) · [Using the opposite word to choose a correction](#using-the-opposite-word-to-choose-a-correction) · [Grouping completions at the last site](#grouping-completions-at-the-last-site) · [Counting the surviving words in triples](#counting-the-surviving-words-in-triples) · [Factoring a grid and choosing which path to group](#factoring-a-grid-and-choosing-which-path-to-group) · [Grouping corrections with a common direction](#grouping-corrections-with-a-common-direction) · [General directions and overlapping masks](#general-directions-and-overlapping-masks) · [The 25-word classification](#the-25-word-classification) · [The 26-word classification](#the-26-word-classification)

These draft statements are awaiting independent review. Each card link opens the sealed statement, dependencies and proof references in the ledger.

## Magic cats

### S47962

**A 110-qubit magic cat uses at most 7624915067835 stabilizers, saving 682417152 from the six-qubit tree**

For the magic cat of [S0002](../../ledger/cards/S0002-cat-state.md), the exact complex stabilizer rank ([S0001](../../ledger/cards/S0001-stabilizer-rank.md)) satisfies

~~~math
\chi(\mathrm{cat}_{110})\le 3^{27}-682\,417\,152=7\,624\,915\,067\,835 .
~~~

[Ledger card](../../ledger/cards/S47962-exact-magic-cat-110-saving.md) · [Proof](README.md)

<!-- S47962 61f25f7bf2914da3 -->

### S47963

**Exact T upper exponent at most log2(7624915067835)/108 = 0.396239429689... below log2(3)/4**

For every integer $`n\ge1`$,

~~~math
\chi(T^{\otimes(n+108)})\le 7\,624\,915\,067\,835\,\chi(T^{\otimes n}).
~~~

In particular the exact stabilizer rank exponent of [S0300](../../ledger/cards/S0300-spanning-number-and-exponents.md) satisfies

~~~math
c_T\le \frac{\log_2(7\,624\,915\,067\,835)}{108}
 <\frac{\log_2 3}{4}.
~~~

[Ledger card](../../ledger/cards/S47963-exact-T-exponent-below-log2-3-over-4.md) · [Proof](README.md)

<!-- S47963 4a5a1ffb43f817c8 -->

### S47964

**Five copies of the six-leaf shared-bit term cost at most 191163085434553 stabilizers**

Let $`g=\sum_{x\in\mathbb F_2^5,\ |x|\ {\rm even}}i^{|x|/2}|x\rangle`$ be the unnormalized five-qubit magic cat ([S0002](../../ledger/cards/S0002-cat-state.md)), with $`\bar g`$ its coordinatewise complex conjugate. For $`F=|0\rangle g^{\otimes6}-i|1\rangle\bar g^{\otimes6}`$ we have

~~~math
\chi(F^{\otimes5})\le 191\,163\,085\,434\,553.
~~~

[Ledger card](../../ledger/cards/S47964-five-copies-of-the-shared-bit-branch.md) · [Proof](README.md)

<!-- S47964 3536bcf2d2a43375 -->

### S47965

**Exact T upper exponent at most log2(1458 + 191163085434553^(1/5))/28 = 0.395986937592... below 0.396**

Let $`H=191\,163\,085\,434\,553`$. The exact complex stabilizer rank exponent of the T state ([S0001](../../ledger/cards/S0001-stabilizer-rank.md), [S0300](../../ledger/cards/S0300-spanning-number-and-exponents.md)) satisfies

~~~math
c_T\le\frac{\log_2(1458+H^{1/5})}{28}<0.396 .
~~~

[Ledger card](../../ledger/cards/S47965-exact-T-upper-exponent-below-0.396.md) · [Proof](README.md)

<!-- S47965 60351e1193cbb6f8 -->

### S47966

**A path of six-qubit cats gives exact T upper exponent below 0.39596**

Let $`\lambda=996115/10^6`$. For all positive integers $`M`$, the magic cat on $`20M+2`$ qubits has complex stabilizer rank at most $`O((3^5\lambda)^M)`$ with an absolute implied constant. The exact T exponent ([S0001](../../ledger/cards/S0001-stabilizer-rank.md), [S0300](../../ledger/cards/S0300-spanning-number-and-exponents.md)) therefore satisfies

~~~math
c_T\le\frac{\log_2(3^5\lambda)}{20}
 =0.39595983588152\ldots <0.39596.
~~~

[Ledger card](../../ledger/cards/S47966-cat-path-exact-T-rate.md) · [Proof](README.md)

<!-- S47966 43617b40dc466a1e -->

### S47967

**Alternating six-qubit corrections give exact T upper exponent below 0.395551**

Let $`R=1256131143487044953`$. The complex stabilizer rank of the magic cat on 154 qubits is at most $`R`$. Therefore the exact T exponent ([S0001](../../ledger/cards/S0001-stabilizer-rank.md), [S0300](../../ledger/cards/S0300-spanning-number-and-exponents.md)) satisfies

~~~math
c_T\le\log_2(R)/152=0.39555061053504\ldots <0.395551 .
~~~

[Ledger card](../../ledger/cards/S47967-alternating-six-cat-exact-T.md) · [Proof](README.md)

<!-- S47967 f35c463ad58845e6 -->

### S47968

**Conditioning on one bit gives exact T upper exponent below 0.394965**

The magic cat on 98 qubits has complex stabilizer rank at most $`R'=259436314306`$. Therefore the exact T exponent ([S0001](../../ledger/cards/S0001-stabilizer-rank.md), [S0300](../../ledger/cards/S0300-spanning-number-and-exponents.md)) satisfies

~~~math
c_T\le\log_2(R')/96=0.39496447371978\ldots <0.394965 .
~~~

[Ledger card](../../ledger/cards/S47968-adaptive-six-cat-exact-T.md) · [Proof](README.md)

<!-- S47968 c1ebc04a415378f9 -->

### S47969

**Thirty additional corrections give an exact T upper exponent below 0.394951**

The exact stabilizer rank of the 98-qubit magic cat is at most $`259196178864`$. Thus $`c_T\le\log_2(259196178864)/96=0.39495055722461\ldots<0.394951`$.

[Ledger card](../../ledger/cards/S47969-additional-cat-corrections.md) · [Proof](README.md)

<!-- S47969 40e492e56687dfe9 -->

### S47970

**Eight sets and their rotations give exact T upper exponent below 0.3949505**

The exact stabilizer rank of the 98-qubit magic cat is at most $`259194796898`$. Thus $`c_T\le\log_2(259194796898)/96=0.39495047709865\ldots<0.3949505`$.

[Ledger card](../../ledger/cards/S47970-rotating-cat-corrections.md) · [Proof](README.md)

<!-- S47970 1bbbc83863a2238e -->

### S47971

**Coupling two blocks of 24 sites gives exact T upper exponent below 0.3946513**

The 194-qubit magic cat has exact stabilizer rank at most $`R=64559542556453036356356`$. Hence $`c_T\le\log_2(R)/192=0.39465129397814\ldots<0.3946513`$.

[Ledger card](../../ledger/cards/S47971-coupled-cat-blocks.md) · [Proof](README.md)

<!-- S47971 e8efcc0f8780d1da -->

### S47972

**Charging repeated one-qubit controls gives exact T exponent strictly below 0.3946**

Write $`\gamma=3^{1/4}`$. The exact exponent for powers of T satisfies

~~~math
\begin{aligned}
 c_T&\le\log_2(62092830844559293555843+1540529742949037530176\gamma)/192\\[2pt]
 &=0.3945999940526\ldots<0.3946
\end{aligned}.
~~~

[Ledger card](../../ledger/cards/S47972-repeated-cat-controls.md) · [Proof](README.md)

<!-- S47972 c5e0d53434cfc7b2 -->

### S47973

**Pairing terms across copies gives exact T exponent below 0.3945875**

With $`q=13160741/10^7`$ and

~~~math
\begin{aligned}
 B'&=62100497942464676189443+1540529742949037530176q\\[2pt]
 &\quad-145649\cdot3^{48}/10^8
\end{aligned},
~~~

the exact exponent for powers of T satisfies $`c_T\le\log_2(B')/192<0.3945875`$.

[Ledger card](../../ledger/cards/S47973-cat-across-copies.md) · [Proof](README.md)

<!-- S47973 cb7c3b09159cf69c -->

## Symmetric qubit states

### S47974

**Two ways to span the low Taylor coefficients of a qubit tensor power**

Let $`J_n(v,m)`$ be the span of the first $`m+1`$ coefficients of $`(v+sw)^{\otimes n}`$ at $`s=0`$ for any independent qubit vectors $`v,w`$. Take $`m=\lfloor\alpha n\rfloor`$, $`0<\alpha<1`$, and put $`c=c_{\rm sym}`$ ([S0300](../../ledger/cards/S0300-spanning-number-and-exponents.md)). The limsup of $`n^{-1}\log_2 S(J_n(v,m))`$ is at most

* $`\frac14\log_2(1+2r)-\alpha\log_2 r`$ if $`v`$ is a stabilizer, for every $`0<r<1`$,
* $`1/L+b+(c-b)L\alpha`$ if $`c_v\le b<c`$, for every fixed positive integer $`L<1/\alpha`$.

The coefficient spaces of distinct lines $`[v_i]`$ at orders $`m_i`$ span $`\mathrm{Sym}_n`$ whenever $`\sum_i(m_i+1)>n`$.

[Ledger card](../../ledger/cards/S47974-spanning-taylor-coefficients.md) · [Proof](README.md)

<!-- S47974 7a842b77dd512386 -->

### S47975

**The six stabilizer lines and eight face lines give a symmetric spanning exponent below 0.3957**

The spanning number of the symmetric subspace satisfies $`c_{\rm sym}<0.3957`$ ([S0300](../../ledger/cards/S0300-spanning-number-and-exponents.md)). Thus for all sufficiently large $`n`$ a single family of fewer than $`2^{0.3957n}`$ stabilizers spans a space containing all symmetric $`n`$-qubit vectors, including every Dicke state.

[Ledger card](../../ledger/cards/S47975-symmetric-spanning-below-03957.md) · [Proof](README.md)

<!-- S47975 6cf303c191f83b9d -->

### S47976

**Adding the twelve T lines lowers the symmetric spanning exponent below 0.3955521**

With the notation of [S0300](../../ledger/cards/S0300-spanning-number-and-exponents.md), $`c_{\rm sym}<0.3955521`$. This also bounds the exact rank exponent of any sequence of symmetric vectors, with limsup if no limit exists.

[Ledger card](../../ledger/cards/S47976-symmetric-spanning-with-T-lines.md) · [Proof](README.md)

<!-- S47976 a5543de920da9c72 -->

### S47977

**The symmetric spanning bound lowers the exact T upper exponent to 0.39458716**

Let $`q=13154461/10^7`$ and

~~~math
\begin{aligned}
 B&=62100497942464676189443+1540529742949037530176q\\[2pt]
 &\quad-14567174\cdot 3^{48}/10^{10}.
\end{aligned}
~~~

Then $`c_T\le(\log_2 B)/192=0.3945871514595\ldots<0.39458716`$ ([S0300](../../ledger/cards/S0300-spanning-number-and-exponents.md), [S0040](../../ledger/cards/S0040-capture-and-approximate-rank.md)).

[Ledger card](../../ledger/cards/S47977-lower-cost-control-qubits.md) · [Proof](README.md)

<!-- S47977 7ee65ab0e967c011 -->

### S47978

**63 terms per sixteen extra face states, giving exact upper exponent log2(63)/16**

For the face-state dictionary of [S4315](../../ledger/cards/S4315-face-centre-word-rank-recursion-c-F-le-3-over-8.md), $`R_{j+8}\le63R_j`$ for all $`j\ge1`$. In particular $`\chi(F^{\otimes(4+16l)})\le3\cdot63^l`$ for $`l\ge0`$ and $`c_F\le(\log_2 63)/16=0.37357999521874\ldots<3/8`$. Here $`F=(1+\sqrt3,1+i)`$ as in [S3611](../../ledger/cards/S3611-face-centre-magic-state-F.md).

[Ledger card](../../ledger/cards/S47978-face-state-sixty-three.md) · [Proof](README.md)

<!-- S47978 e22f700e019ce467 -->

### S47979

**The face-state substitution gives symmetric exponent below 0.3954738 and exact T exponent below 0.39458714**

One has $`c_{\rm sym}<0.395554`$ independently of the new T bounds, $`c_{\rm sym}<0.3954738`$ with [S47977](#s47977), and $`c_T\le(\log_2 B_{16})/192=0.39458713836974\ldots <0.39458714`$, where

~~~math
\begin{aligned}
 B_{16}&=62100497942464676189443+1540529742949037530176\cdot13153747/10^7\\[2pt]
 &\quad-14567364\cdot 3^{48}/10^{10}.
\end{aligned}
~~~

[Ledger card](../../ledger/cards/S47979-face-state-interpolation.md) · [Proof](README.md)

<!-- S47979 992fd99351a0809c -->

### S47980

**Splitting first words among 44 pairs gives exact T exponent below 0.394580563**

With $`q=13153747/10^7`$, write

~~~math
\begin{aligned}
 B&=62100497942464676189443+1540529742949037530176q\\[2pt]
 &\quad-2158669261\cdot3^{48}/10^{12}.
\end{aligned}
~~~

Then $`c_T\le\log_2(B)/192=0.39458056290085\ldots <0.394580563`$.

[Ledger card](../../ledger/cards/S47980-split-pairs.md) · [Proof](README.md)

<!-- S47980 ccfa4d01c5e7f75c -->

### S47981

**Grouping blocks by linear span bounds the number of stabilizers required for the first Taylor coefficients**

Let $`c_v\le b<C\le c_{\rm sym}`$, $`0<r<1`$, $`L\ge1`$ an integer and $`0<\alpha<1`$. Write $`N_d`$ for the number of $`d`$-dimensional subspaces of $`\mathbb F_2^7`$. If

~~~math
\sum_{d=0}^7 N_d r^d 2^{-(C-b)L(128-2^d)} < r^{127L\alpha},
~~~

then the first $`\lfloor\alpha n\rfloor+1`$ coefficient spaces at $`v`$ in [S47974](#s47974), taken together, have stabilizer spanning exponent strictly below $`c_{\rm sym}`$.

[Ledger card](../../ledger/cards/S47981-subspace-taylor.md) · [Proof](README.md)

<!-- S47981 23a7ead47002d226 -->

### S47982

**Linear subspaces give symmetric exponent below 0.3952347 and T exponent below 0.394580523**

We have $`c_{\rm sym}<0.3953141`$ independently of the new T constructions. Including [S47980](#s47980) gives $`c_{\rm sym}<0.3952347`$ and $`c_T<0.394580523`$.

[Ledger card](../../ledger/cards/S47982-subspace-interpolation.md) · [Proof](README.md)

<!-- S47982 2ce69768c78fd149 -->

### S47983

**3945 words per 32 extra face states give exact exponent log2(3945)/32**

In the dictionary of [S4315](../../ledger/cards/S4315-face-centre-word-rank-recursion-c-F-le-3-over-8.md), $`R_{j+16}\le3945R_j`$ for every $`j\ge1`$. Hence $`\chi(F^{\otimes(4+32l)})\le3\cdot3945^l`$ for $`l\ge0`$ and $`c_F\le(\log_2 3945)/32=0.37330654952815\ldots <0.37330655`$.

[Ledger card](../../ledger/cards/S47983-face-middle.md) · [Proof](README.md)

<!-- S47983 59a4d5f4c7481513 -->

### S47984

**The second face identity gives symmetric exponent below 0.395219 and exact T exponent below 0.394580520**

We have $`c_{\rm sym}<0.3952977`$ using [S47983](#s47983) independently of the new T constructions. Including [S47980](#s47980) gives $`c_{\rm sym}<0.395219`$ and $`c_T<0.394580520`$.

[Ledger card](../../ledger/cards/S47984-middle-jet.md) · [Proof](README.md)

<!-- S47984 bc11e0a1efc6c6df -->

## Face states and repeated controls

### S47985

**Exact word counts 2, 3, 6, 9, 15 and 24 for one through six pairs of face states**

In the three-letter face-state dictionary of [S4315](../../ledger/cards/S4315-face-centre-word-rank-recursion-c-F-le-3-over-8.md) the first six word ranks are $`(2,3,6,9,15,24)`$. Up to slot permutations, cyclic shifts in individual slots and simultaneous reflection with conjugation, the 15-word minimum at length five is unique. These lower bounds concern word rank only.

[Ledger card](../../ledger/cards/S47985-face-minima.md) · [face rank](FACE_RANK.md)

<!-- S47985 28e6691a34df2a54 -->

### S47986

**Three minimum six-letter face orbits and their common 18-word orthogonal array**

In the notation and symmetry group of [S47985](#s47985) there are 43 orbits of independent 16-word solutions at length five with all coefficients nonzero, and three orbits of minimum 24-word solutions at length six. With letters $`a,b,-c`$ and $`z=e^{i\pi/3}`$, each 24-word solution has 18 coefficients in $`\{-1,-z^2,-z^4\}`$ and none in $`\{1,z^2,z^4\}`$. On these 18 words every ordered letter pair occurs twice in each pair of slots.

[Ledger card](../../ledger/cards/S47986-face-orbits.md) · [face rank](FACE_RANK.md)

<!-- S47986 7c3149eee35123e9 -->

### S47987

**At least 38 words for seven pairs in the face-state dictionary**

For the three-letter face-state dictionary of [S4315](../../ledger/cards/S4315-face-centre-word-rank-recursion-c-F-le-3-over-8.md) we have $`R_7\ge38`$. This gives no lower bound on unrestricted stabilizer rank.

[Ledger card](../../ledger/cards/S47987-face-seven.md) · [face rank](FACE_RANK.md)

<!-- S47987 f11488ddf38e7ced -->

### S47988

**A second round of pairings gives exact T exponent below 0.394578909**

The exact stabilizer rank of tensor powers of T has exponent $`c_T<0.394578909`$.

[Ledger card](../../ledger/cards/S47988-nested-pairs.md) · [Proof](README.md)

<!-- S47988 33ad6eed1140e78f -->

### S47989

**One qubit supplies the last T phase and the control at a fixed end, giving c_T below 0.394567261848**

For the exact stabilizer rank exponent of T, $`c_T<0.394567261848`$. With $`x=2^{c_T}`$, $`q=1.3151424`$ and $`B_{20}`$ as in [S47988](#s47988), one has $`x^{193}\le x(B_{20}-qD)+qD`$ for $`D=314690103538836721280`$.

[Ledger card](../../ledger/cards/S47989-one-control-at-the-fixed-end.md) · [Proof](README.md)

<!-- S47989 ee0e97bd5f11d2db -->

### S47990

**Taylor coefficients grouped modulo a different subspace at each order**

For a qubit line $`v`$ with exact exponent at most $`b<C\le c_{\rm sym}`$, the coefficient spaces through degree $`\lfloor\alpha n\rfloor`$ at $`v`$ have spanning exponent strictly below $`c_{\rm sym}`$ under the weighted subspace test (21) of Section 22.1.

[Ledger card](../../ledger/cards/S47990-flag-taylor-spans.md) · [Proof](README.md)

<!-- S47990 6185822873592900 -->

### S47991

**Symmetric stabilizer spanning exponent below 0.39513749**

The symmetric spanning exponent satisfies $`c_{\rm sym}<0.39513749`$. The argument using only the six stabilizer and eight face lines gives $`c_{\rm sym}<0.39521166`$. Both bounds apply to every family of Dicke states.

[Ledger card](../../ledger/cards/S47991-symmetric-flag-upper.md) · [Proof](README.md)

<!-- S47991 958bcaca1f8e469c -->

### S47992

**Exact T exponent below 0.394567248626 using the new control price**

The exact stabilizer rank exponent of T is strictly less than $`0.394567248626`$.

[Ledger card](../../ledger/cards/S47992-cat-flag-controls.md) · [Proof](README.md)

<!-- S47992 4618fe653638d79d -->

### S47993

**Two unused labels give exact T exponent below 0.394566885211**

The complex exact stabilizer rank exponent of T powers is strictly below $`0.394566885211`$.

[Ledger card](../../ledger/cards/S47993-two-unused-labels.md) · [Proof](README.md)

<!-- S47993 3a2847f85f3dacb4 -->

## Product inequalities

### S47994

**Asymptotic exact stabilizer rank is a maximum of multiplicative functions**

For each pure state $`X`$ the asymptotic exact stabilizer rank $`\lim_m\chi(X^{\otimes m})^{1/m}`$ is the maximum of $`p(X)`$ over nonnegative functions on all state vectors that are multiplicative on tensor products, subadditive on vector sums, invariant under nonzero scaling, normalized on zero and unit scalars and monotone under postselected stabilizer operations.

[Ledger card](../../ledger/cards/S47994-asymptotic-rank-duality.md) · [prices](PRICES.md)

<!-- S47994 9d1bb6cc21699f33 -->

### S47995

**A linear inequality for a pair of exact stabilizer rank decompositions**

For an admissible function $`p`$ and states with estimates $`a_i\ge p(V_i)`$ let $`d_i=a_i-p(V_i)`$. If omissions leave estimates $`a,b`$ in two states $`i,j`$ as in PRICES.md and the product of the reduced states costs $`J`$ including child terms with multiplicities $`n_k`$, then $`b d_i+a d_j-\sum_k n_k d_k\ge ab-J`$.

[Ledger card](../../ledger/cards/S47995-common-savings.md) · [prices](PRICES.md)

<!-- S47995 c04ca004dd14b194 -->

### S47996

**Combining 502 inequalities gives exact T exponent below 0.394566484611**

The exact stabilizer rank exponent of T powers is strictly below $`0.394566484611`$.

[Ledger card](../../ledger/cards/S47996-shared-savings-exact-T.md) · [prices](PRICES.md)

<!-- S47996 1b593a6d460755bd -->

### S47997

**Bounds on individual savings strengthen the common price inequalities**

For a pair with costs $`a,b`$, initial expansion price $`J`$, and children $`k`$ of multiplicities $`N_k`$, let $`0\le l_i\le d_i`$ be known lower bounds on the savings. Put $`u=\min(a,l_i)`$, $`w=\min(b,l_j)`$. Then $`(b-w)d_i+(a-u)d_j-\sum_k N_k d_k\ge ab-J-uw`$.

[Ledger card](../../ledger/cards/S47997-lower-prices-for-products.md) · [quadratic](QUADRATIC.md)

<!-- S47997 cd18058b6febf60a -->

### S47998

**Keeping the product of savings gives exact T exponent below 0.3945663948352**

The exact stabilizer rank exponent of T powers is strictly below $`0.3945663948352`$.

[Ledger card](../../ledger/cards/S47998-quadratic-exact-t.md) · [quadratic](QUADRATIC.md)

<!-- S47998 94f87ded58cde2b7 -->

### S47999

**The last T phase can pass through a literal A into a neighboring path**

In the 23-site and 25-site construction place the final projection at the joining site on the first path. For the $`m_z`$ first words of label $`z`$, let $`\theta_z`$ be the fraction ending in $`A`$. With $`p(T)=x`$ the cost for each such group and state $`V`$ on the second path is at most $`xm_z[(1-\theta_z)p(V)+\theta_z p(DV)/x]`$, where $`D=\operatorname{diag}(1,\zeta^{-1})`$ acts at the incident port of the second path. In the averaged price the bound for a general correction is reduced by $`\theta_z q(1-1/x)P_{24}`$.

[Ledger card](../../ledger/cards/S47999-junction-phase.md) · [junction](JUNCTION.md)

<!-- S47999 8c2eee05b76e9bf4 -->

### S48000

**Projecting at the join gives exact T exponent below 0.394562728796**

The exact complex stabilizer rank exponent of $`T^{\otimes n}`$ is strictly less than $`0.394562728796`$.

[Ledger card](../../ledger/cards/S48000-junction-exact-exponent.md) · [junction](JUNCTION.md)

<!-- S48000 2d52e2c92c81e96d -->

## Projecting both endpoints

### S48001

**Two independent phase projections give exact T exponent below 0.394557121154**

The exact complex stabilizer rank exponent of $`T^{\otimes n}`$ satisfies $`c_T<0.394557121154`$.

[Ledger card](../../ledger/cards/S48001-two-capped-paths.md) · [open](OPEN.md)

<!-- S48001 6e08cdeaf038381d -->

### S48122

**A general correction on a masked path retains the endpoint discount**

In the normalized price of [S48001](#s48001), a path correction in a general direction with $`j\ge1`$ unmasked sites and alternating surviving signs costs at most $`q P_j-q(1-1/r)P_{j-1}`$. This applies even when an end of the path is masked.

[Ledger card](../../ledger/cards/S48122-project-masked-corrections.md) · [Proof](README.md) · [open](OPEN.md)

<!-- S48122 343d9f409f82504c -->

### S48123

**Projected masked paths and 730 product inequalities give exact T exponent below 0.394556967152**

The exact complex stabilizer rank exponent of $`T^{\otimes n}`$ satisfies $`c_T<0.394556967152`$.

[Ledger card](../../ledger/cards/S48123-exact-T-with-projected-masks.md) · [Proof](README.md) · [open](OPEN.md)

<!-- S48123 86164f3a19b6a5cb -->

### S48124

**The two-endpoint T bound gives a symmetric spanning exponent below 0.39513629**

The exponent $`c_{\rm sym}`$ of the stabilizer spanning number of the symmetric subspace satisfies $`c_{\rm sym}<0.39513629`$. Thus a general single-qubit state costs at most $`1.31506699`$ under any admissible price from [S47994](#s47994).

[Ledger card](../../ledger/cards/S48124-control-price-from-two-endpoints.md) · [Proof](README.md)

<!-- S48124 64869fdd2f22a868 -->

### S48125

**Each mask can use a separate direction on the same label**

Fix a first-block label in the two-path construction of [S48123](#s48123). Let $`\mathcal M`$ be a finite list of masks leaving alternating signs, each with its own direction $`d_E`$. Write $`H_s(d)`$ for the number of second words satisfying $`R_z(w)=d\cdot w`$ for a specified exact set of $`s`$ sites carrying $`A`$, and $`\Delta_a f(u)=f(u+a)-f(u)`$. The net number of extra zeros is

~~~math
\sum_{\varnothing\ne I\subseteq\mathcal M}
     \sum_{s\ge l_I}\binom{25-l_I}{s-l_I}
          \left(\prod_{E\in I}\Delta_{d_E}\right)H_s(0),
  \qquad l_I=\left|\bigcup_{E\in I}E\right|.
~~~

Each mask has its individual cost from [S48122](#s48122).

[Ledger card](../../ledger/cards/S48125-different-mask-directions.md) · [Proof](README.md)

<!-- S48125 5e2d00655185d6d9 -->

### S48126

**Four mask lists give an exact T exponent below 0.394556772404**

The exact complex stabilizer rank exponent of $`T^{\otimes n}`$ satisfies $`c_T<0.394556772404`$.

[Ledger card](../../ledger/cards/S48126-exact-T-four-mask-lists.md) · [Proof](README.md)

<!-- S48126 02c894a2eebbe488 -->

## Corrections after fixing a prefix

### S48127

**A fixed prefix leaves the endpoint discount available on the suffix**

Fix the first $`p`$ letters of a 25-site word. On the remaining sites take a mask $`E`$ whose deletion leaves $`\ell>0`$ alternating sites. On words with this prefix and $`A`$ at the masked sites, a directional correction costs at most $`P_\ell`$ on an axis or diagonal and $`q(P_\ell-(1-1/r)P_{\ell-1})`$ otherwise, under the price assumptions of [S48122](#s48122). It leaves the other words unchanged.

[Ledger card](../../ledger/cards/S48127-prefix-mask.md) · [prefix](PREFIX.md) · [Proof](README.md)

<!-- S48127 5aeab28373ee9753 -->

### S48128

**Four fixed letters reduce the cost of a term in product 433 by 2641193008**

In row 433 of pairs730.json the child at integer label $`(64,0)`$ admits a reduction of 2641193008 from its initial cost.

[Ledger card](../../ledger/cards/S48128-four-letters.md) · [prefix](PREFIX.md) · [Proof](README.md)

<!-- S48128 bd9002cc8c4e6851 -->

### S48129

**Fixed prefixes give an exact T exponent below 0.394555972143**

The exact complex stabilizer rank exponent of $`T^{\otimes n}`$ satisfies $`c_T<0.394555972143`$.

[Ledger card](../../ledger/cards/S48129-prefix-bound.md) · [prefix](PREFIX.md) · [Proof](README.md)

<!-- S48129 c7b9b1e6034ea01a -->

## Changing the control coefficients

### S48130

**A rank-one update can preserve the entire residual table of a pair of paths**

For labels $`w,t`$ and control terms $`w^{\mathsf T}Mt+L_w\cdot t+R_t\cdot w`$, replace $`M,L_w,R_t`$ by $`M+U+V,L_w-U^{\mathsf T}w,R_t-Vt`$. Every coefficient is unchanged. If the new matrix has rank at most one, the new bilinear term needs at most one product of directional corrections.

[Ledger card](../../ledger/cards/S48130-move-control-coefficients.md) · [balance](BALANCE.md) · [prefix](PREFIX.md) · [Proof](README.md)

<!-- S48130 f821c2dfe6a37f7a -->

### S48131

**Changing an axis in product 7 replaces 95123922560 general controls by stabilizer controls**

In product 7 take $`f=(-48,-48)`$, replace $`g=(0,160)`$ by $`g'=(80,0)`$ and subtract $`f((g'-g)\cdot t)`$ from $`R_t`$. The joint control price stays fixed. At $`q=1.31506699`$, $`r=1.3145375`$ and with the discount rounded down as in [S48129](#s48129), the individual control prices decrease in total by $`3028079812671550562585439/6250`$.

[Ledger card](../../ledger/cards/S48131-control-change-row-seven.md) · [balance](BALANCE.md) · [prefix](PREFIX.md) · [Proof](README.md)

<!-- S48131 101c385dc2d4566c -->

### S48132

**Changing control coefficients gives an exact T exponent below 0.394555465554**

The exact complex stabilizer rank exponent of $`T^{\otimes n}`$ satisfies $`c_T<0.394555465554`$.

[Ledger card](../../ledger/cards/S48132-reprice-control-products.md) · [balance](BALANCE.md) · [prefix](PREFIX.md) · [Proof](README.md)

<!-- S48132 abdfe9a1f6833cd0 -->

## Using the opposite word to choose a correction

### S48133

**One product of corrections pays for a change on every matching word**

Use the integer labels $`z,w=(u,v)`$ of Section 13.2 and $`32G(w/16)=(a,b)`$. Let $`E`$ be a set of sites on the 25-site path whose complement is nonempty and retains alternating signs. On all words having $`A`$ on $`E`$, replace $`(a,b)`$ by $`(a+9u/4,b)`$. One product of corrections costing at most $`P_{23}P_{25-|E|}`$ restores every coefficient. No other term of the expansion has to change.

[Ledger card](../../ledger/cards/S48133-mask-first-control.md) · [masks23](MASKS23.md) · [Proof](README.md) · [balance](BALANCE.md)

<!-- S48133 0d81f3d1b1a03b66 -->

### S48134

**Forty-four masks on the opposite path give an exact T exponent below 0.394555428721**

The exact complex stabilizer rank exponent of $`T^{\otimes n}`$ satisfies $`c_T<0.394555428721`$.

[Ledger card](../../ledger/cards/S48134-masks23-exact.md) · [masks23](MASKS23.md) · [Proof](README.md) · [balance](BALANCE.md)

<!-- S48134 0665dddc7ed0f099 -->

### S48135

**A correction on the left may depend on the complete word on the right**

Fix the corrections and the reserved children of a product in Section 31. For a right word $`s`$, let $`C_w(s)`$ be the remaining literal coefficient at left label $`w`$. An option on the left with shift $`D(l)`$ on word $`l`$ and extra correction cost $`F`$ saves

~~~math
-F+\sum_l \left(\mathbf 1\{C_{w(l)}(s)=D(l)\}-\mathbf 1\{C_{w(l)}(s)=0\}\right).
~~~

One may take the largest saving including zero separately for each $`s`$ and add the results.

[Ledger card](../../ledger/cards/S48135-other-word-columns.md) · [cross](CROSS.md) · [masks23](MASKS23.md) · [balance](BALANCE.md) · [prefix](PREFIX.md)

<!-- S48135 f1198c3bb2b94ab2 -->

### S48136

**Choosing corrections on both paths gives an exact T exponent below 0.394555395762**

The exact complex stabilizer rank exponent of $`T^{\otimes n}`$ satisfies $`c_T<0.394555395762`$.

[Ledger card](../../ledger/cards/S48136-cross-exact.md) · [cross](CROSS.md) · [masks23](MASKS23.md) · [balance](BALANCE.md) · [prefix](PREFIX.md)

<!-- S48136 358cef5e4e700646 -->

## Grouping completions at the last site

### S48137

**Three nonzero coefficients at the last site admit a common saving**

Let $`A=|0^6\rangle-i|1^6\rangle`$, let $`B`$ be the indicator of even strings on six bits and let $`K`$ equal $`(-1)^{|y|/2}`$ on even strings and zero elsewhere. Put $`\alpha=(-1+i)/2`$ and apply $`\pi=\langle0|+e^{-i\pi/4}\langle1|`$ to one bit. If $`a,b,c`$ are nonzero real numbers and $`p`$ is an admissible price attaining $`x=p(T)=2^{c_T}`$, then for $`s=\max(x,1.3145375)`$

~~~math
p(\pi(2aA+\alpha bB+\bar\alpha cK))/s < 3(1-300011/10^9).
~~~

[Ledger card](../../ledger/cards/S48137-last-letter-power.md) · [last](LAST.md) · [Proof](README.md)

<!-- S48137 42d91d9f0871fcb9 -->

### S48138

**Extra savings when the last coefficients satisfy a relation**

Under the hypotheses of [S48137](#s48137), if $`a^2=2bc`$ and either $`a`$ or $`a/2`$ is among $`b,c`$, the upper estimate improves to $`3(1-2993497/10^9)`$.

[Ledger card](../../ledger/cards/S48138-last-letter-equalities.md) · [last](LAST.md) · [Proof](README.md)

<!-- S48138 637c3fd05733cbed -->

### S48139

**Grouping completions at the last site gives an exact T exponent below 0.394553997863**

The exact complex stabilizer rank exponent of $`T^{\otimes n}`$ satisfies $`c_T<0.394553997863`$.

[Ledger card](../../ledger/cards/S48139-last-letter-exact.md) · [last](LAST.md)

<!-- S48139 7c70a03301a3a8ea -->

## Counting the surviving words in triples

### S48140

**Price the surviving terms of a last-site power in triples**

In the normalization of [S48137](#s48137), every triple of nonzero real coefficients has price at most $`3(1-304691/10^9)`$. For the ratio $`(2,1,3)`$ the price is at most $`3(1-520467/10^9)`$. The 635 estimates in offsets.json hold in the same normalization.

[Ledger card](../../ledger/cards/S48140-three-counts.md) · [offsets](OFFSETS.md)

<!-- S48140 b48043b407cc9496 -->

### S48141

**A final A permits grouping at the preceding site**

Suppose the last site on a projected path is $`A`$. The normalized price of three completions that vary at the preceding site is bounded by the same single-site estimate as in [S48140](#s48140), using the three coefficients at that site.

[Ledger card](../../ledger/cards/S48141-last-a.md) · [offsets](OFFSETS.md)

<!-- S48141 2a2581816d50dc9c -->

### S48142

**Grouping the surviving words gives an exact T exponent below 0.394553781424**

The exact complex stabilizer rank exponent of $`T^{\otimes n}`$ satisfies $`c_T<0.394553781424`$.

[Ledger card](../../ledger/cards/S48142-remaining-exact.md) · [offsets](OFFSETS.md)

<!-- S48142 0d9096ce640a79a9 -->

## Factoring a grid and choosing which path to group

### S48143

**Two final triples can be used together on a rank-one grid**

On two separately projected paths, suppose the real multipliers of the nine last-letter coefficients have rank one and are all nonzero. If the savings per letter on rows and columns are $`h,v`$ in parts per billion as in [S48140](#s48140), the normalized price of all nine terms is at most $`9(1-h/10^9)(1-v/10^9)`$.

[Ledger card](../../ledger/cards/S48143-two-last-sites.md) · [both](BOTH.md) · [offsets](OFFSETS.md)

<!-- S48143 712c079808d16a78 -->

### S48144

**Either path can supply a group one site earlier**

In a block with both two-letter suffixes free of mask hits, one can add $`\max(E_L,E_R)`$ to the sum of the nine grid savings, in the units and notation of BOTH.md, Section 2. Here $`E_L,E_R`$ are the separate increases from moving either projection past a final $`A`$.

[Ledger card](../../ledger/cards/S48144-either-projection.md) · [both](BOTH.md) · [offsets](OFFSETS.md)

<!-- S48144 655cdcd9b26f2ed7 -->

### S48145

**Using both paths gives an exact T exponent below 0.394553768798**

The exact complex stabilizer rank exponent of $`T^{\otimes n}`$ satisfies $`c_T<0.394553768798`$.

[Ledger card](../../ledger/cards/S48145-both-paths.md) · [both](BOTH.md) · [offsets](OFFSETS.md)

<!-- S48145 87c4c60e8b70d67c -->

## Grouping corrections with a common direction

### S48146

**Three collinear corrections have a common factor**

On two separately projected paths, suppose the three completions of a fixed prefix have nonzero correction directions $`af,bf,cf`$ on the other path. If $`L`$ is the common price allowance for those corrections and $`\eta`$ is a fractional last-site saving for $`(a,b,c)`$, the three terms together cost at most $`3L(1-\eta)`$.

[Ledger card](../../ledger/cards/S48146-control-triples.md) · [controls](CONTROLS.md) · [offsets](OFFSETS.md)

<!-- S48146 56aeecf338b75d2d -->

### S48147

**A product of masked corrections can lower the price of a control list**

For words with label $`z`$ meeting $`j`$ masks, changing a correction direction $`D_z`$ to $`D_z-j(f\cdot z)d`$ and adding one product $`H_E(f)\otimes H(d)`$ per mask preserves every literal coefficient in a two-path expansion. On prefixes avoiding all these masks the original collinear triples remain available.

[Ledger card](../../ledger/cards/S48147-masked-control-lists.md) · [controls](CONTROLS.md)

<!-- S48147 5c6265ac9c997eca -->

### S48148

**Grouping corrections gives an exact T exponent below 0.394553725728**

The exact complex stabilizer rank exponent of $`T^{\otimes n}`$ satisfies $`c_T<0.394553725728`$.

[Ledger card](../../ledger/cards/S48148-control-bound.md) · [controls](CONTROLS.md) · [both](BOTH.md) · [offsets](OFFSETS.md)

<!-- S48148 2d0d09bcdfc25365 -->

## General directions and overlapping masks

### S48149

**A masked change of a control list can use any real direction**

In the product expansion of [S48147](#s48147), the direction $`d`$ on the unmasked path can be any nonzero real pair. The masks may have different sizes as long as each leaves a nonempty alternating path. Price each added product by multiplying the price for $`d`$ on 25 sites by the price for $`f`$ on that mask's remaining sites.

[Ledger card](../../ledger/cards/S48149-general-control-directions.md) · [mixed masks](MIXED_MASKS.md) · [controls](CONTROLS.md) · [prefix](PREFIX.md) · [balance](BALANCE.md)

<!-- S48149 1f564738bc2739ba -->

### S48150

**Counting prefixes that avoid every masked change**

For any list in [S48149](#s48149), delete the final position from each mask. The eligible prefixes for the mask exclusion in [S48146](#s48146) are precisely the prefixes on which none of these shortened masks is met.

[Ledger card](../../ledger/cards/S48150-eligible-control-triples.md) · [mixed masks](MIXED_MASKS.md) · [controls](CONTROLS.md)

<!-- S48150 5f1bd8f740fe573a -->

### S48151

**The exact T exponent is below 0.394553642332**

The exact stabilizer rank exponent of the qubit $`T`$ state satisfies
~~~math
  c_T=\lim_{n\to\infty}\frac{\log_2\chi(T^{\otimes n})}{n}<0.394553642332.
~~~

[Ledger card](../../ledger/cards/S48151-exact-t-mixed-masks.md) · [mixed masks](MIXED_MASKS.md) · [controls](CONTROLS.md) · [both](BOTH.md) · [offsets](OFFSETS.md)

<!-- S48151 3c0bcdd0b532aa38 -->

## The 25-word classification

### S48152

**The 54 classes one above the six-letter minimum**

In the dictionary and under the symmetries of [S47985](#s47985) there are 54 classes of independent 25-word expansions at length six with all coefficients nonzero. Twenty classes have total score $-18$ and 34 have score $-15$, where a coefficient in $`\{1,z^2,z^4\}`$ scores $1$, its negative scores $-1$ and other coefficients score zero.

[Ledger card](../../ledger/cards/S48152-face-size-25.md) · [size-25 classification](FACE_25.md) · [verifier](verify_25.py)

<!-- S48152 bf9c8bad18d982a3 -->

### S48153

**Seven and eight face pairs need at least 39 and 59 product words**

In Bevins's three-letter dictionary, $`R_7\ge39`$ and $`R_8\ge59`$ over arbitrary complex coefficients. These bounds apply only to the minimum number of product words.

[Ledger card](../../ledger/cards/S48153-face-size-seven.md) · [size-25 classification](FACE_25.md) · [verifier](verify_25.py)

<!-- S48153 c53d97b0accbdd33 -->

## The 26-word classification

### S48154

**Six-letter expansions with 26 words in the face dictionary**

Under the symmetries of [S47985](#s47985) there are 5,397 independent classes of 26-word expansions at length six, with every coefficient nonzero. The largest total score as in [S48152](#s48152) is $-12$. On a dependent support of 26 distinct words the largest score is $-15$.

[Ledger card](../../ledger/cards/S48154-face-26-classes.md) · [classification and proof](FACE_26.md) · [CPU verifier](seven/)

<!-- S48154 8f9be16e4184fe72 -->

### S48155

**Seven and eight face pairs need at least 41 and 62 product words**

In Bevins’s dictionary of product words in $a,b,-a-b$, $`R_7\ge 41`$ and $`R_8\ge 62`$ with arbitrary complex coefficients. These are bounds for this fixed dictionary only.

[Ledger card](../../ledger/cards/S48155-face-seven-41.md) · [classification and proof](FACE_26.md) · [CPU verifier](seven/)

<!-- S48155 fcd7955e42cc33de -->
