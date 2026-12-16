# Projection onto stabilizer spans

These statements bound the weight of T powers in particular families of stabilizer spans. The hypotheses on the families matter.

[Pairs and triples](#pairs-and-triples) · [Product alphabets](#product-alphabets) · [Low-weight generators](#low-weight-generators) · [Hadamard orbits](#hadamard-orbits) · [Pauli checks](#pauli-checks) · [Five checks](#five-checks)

These draft statements are awaiting independent review. Each card link opens the sealed statement, dependencies and proof references in the ledger.

## Pairs and triples

### S48002

**A negative real overlap relative to a nearest T product forces relative fidelity at most one quarter**

Let $`T_n=T^{\otimes n}`$, $`F=\cos^2(\pi/8)`$, and $`a`$ a product of $`|+\rangle,|{+i}\rangle`$ with phase chosen so $`\langle a|T_n\rangle=F^{n/2}`$. If $`s`$ is a unit stabilizer with $`\langle s|a\rangle>0`$ real, put $`b=F^{-n/2}\langle s|T_n\rangle`$. Then $`|\operatorname{Im} b|\le1/2`$ and $`\operatorname{Re} b<0`$ implies $`|b|\le1/2`$ ([S0001](../../ledger/cards/S0001-stabilizer-rank.md), [S0040](../../ledger/cards/S0040-capture-and-approximate-rank.md)).

[Ledger card](../../ledger/cards/S48002-relative-phase-of-a-stabilizer.md) · [Proof](README.md)

<!-- S48002 e8530ee947208f32 -->

### S48003

**Any pair of stabilizers above half the best T fidelity has nonnegative interference**

Put $`T_n=T^{\otimes n}`$ and $`F=\cos^2(\pi/8)`$. Let $`s,r`$ be unit stabilizers with squared fidelities with $`T_n`$ both strictly above $`F^n/2`$. Then $`\operatorname{Re}(\langle T_n|s\rangle\langle s|r\rangle\langle r|T_n\rangle)\ge0`$.

[Ledger card](../../ledger/cards/S48003-positive-pairs-above-half.md) · [Proof](README.md)

<!-- S48003 8b03cd76fe5f1e30 -->

### S48004

**A Gram eigenvalue floor for triples separated in a code of dimension at least 128**

Let $`s_1,s_2,s_3`$ be unit stabilizer states on $`n`$ qubits with pairwise overlap moduli at most $`1/4`$. Let $`D=n-\operatorname{rank}(\bigcap_i G(s_i))`$ for their signed stabilizer groups. If $`D\ge7`$, their Gram matrix satisfies $`(1-1/(2\sqrt 2))I\preceq G\preceq (3/2)I`$.

[Ledger card](../../ledger/cards/S48004-triple-gram-eigenvalues.md) · [Proof](README.md)

<!-- S48004 1b656784761c69b6 -->

### S48005

**Three-dimensional stabilizer spans capture strictly less than three times the best T fidelity**

Let $`F=\cos^2(\pi/8)`$. For every $`n`$ and every three-dimensional subspace $`W`$ spanned by stabilizer states,

~~~math
\|P_W T^{\otimes n}\|^2<3F^n.
~~~

The factor three is sharp as a supremum over all $`n`$. If a spanning triple contains any state of squared fidelity less than $`F^n`$, the stronger bound $`(F^{-3}+27/20)F^n<2.959 F^n`$ holds.

[Ledger card](../../ledger/cards/S48005-subadditive-capture-for-every-triple.md) · [Proof](README.md)

<!-- S48005 0a489a779596952e -->

## Product alphabets

### S48006

**Subadditive capture holds through eight qubits**

For $`1\le n\le 8`$, every stabilizer span $`W`$ satisfies $`\|P_W T^{\otimes n}\|^2\le F^n\dim W`$ with $`F=\cos^2(\pi/8)`$.

[Ledger card](../../ledger/cards/S48006-capture-through-eight-qubits.md) · [Proof](README.md)

<!-- S48006 a03ef8441d1c97f2 -->

### S48007

**Polynomial extent for products on a common partition and a weighted extension across blocks**

Fix a partition into blocks of at most $`b\ge1`$ qubits, and put $`D=2^b`$. For $`k`$ stabilizers $`s_i`$ set $`K=\sum_i\prod_B 3/(2+2^{-e_B(s_i)})`$, where $`e_B`$ is the block entropy in bits. For $`v`$ in the span of the $`Cs_i`$ with one Clifford $`C`$,

~~~math
\xi(v)\le K^{2\alpha}\|v\|^2,\qquad \alpha=0.783(D+1).
~~~

For $`D=2,4,8,16`$ one can take $`\alpha=2.04915,3.61003,6.738,13`$ respectively. For block products $`K=k`$. When each term has sum of block entropies at most $`W`$, $`K\le k(6/5)^W`$.

[Ledger card](../../ledger/cards/S48007-polynomial-extent-through-anticommuting-pauli-projections.md) · [Proof](README.md)

<!-- S48007 2a40a186c177c912 -->

### S48008

**Polynomial extent for bounded alphabets on blocks of arbitrary size**

Suppose $`k`$ stabilizer products over one partition have at most $`A\ge2`$ distinct letters on each block. Every vector in their span satisfies

~~~math
\xi(v)\le k^{1.566(A+1)}\|v\|^2.
~~~

There is no bound on block size and the letters may be linearly dependent. For qubit products with at most two Pauli axes at each site the exponent can be taken to be $`2.572`$.

[Ledger card](../../ledger/cards/S48008-polynomial-extent-for-bounded-alphabets-on-arbitrary-blocks.md) · [Proof](README.md)

<!-- S48008 6b89f90179f69096 -->

### S48009

**The uniform state on the complement of c disjoint subcubes has extent at most (c+1)^2.572**

For $`c\ge1`$ pairwise disjoint subcubes of $`\mathbb F_2^n`$ with nonempty complement $`Z`$,

~~~math
\xi(|Z|^{-1/2}1_Z)\le(c+1)^{2.572}.
~~~

In particular [S45263](../../ledger/cards/S45263-Q-HIT-polynomial-extent-of-zero-sets-of-hitting-families.md) has a positive answer, uniformly in $`n`$.

[Ledger card](../../ledger/cards/S48009-hitting-families-have-polynomial-extent.md) · [Proof](README.md)

<!-- S48009 ccbdc9cf937e2fc6 -->

### S48010

**Exponential fixed-error rank for bounded blocks under one shared Clifford**

For a list with span $`V`$ and parameters $`K,\alpha`$ as in [S48007](#s48007), put $`F=\cos^2(\pi/8)`$. Then

~~~math
\|P_V T^{\otimes n}\|^2\le F^n K^{2\alpha}.
~~~

At fixed error below one this gives a lower exponent $`\log_2(1/F)/(2\alpha)`$ for the number of terms when every stabilizer is a block product up to a common Clifford. For blocks of up to $`1,2,3,4`$ qubits this is at least $`0.0557418,0.0316405,0.0169521,0.0087864`$, respectively. With unbounded block sizes but at most $`A\ge2`$ letters per block, one can take $`K=k`$ and $`\alpha=0.783(A+1)`$.

[Ledger card](../../ledger/cards/S48010-exponential-restricted-rank-for-block-lists-under-a-shared-clifford.md) · [Proof](README.md)

<!-- S48010 3711e101bd74ff7d -->

### S48011

**A weighted criterion for T capture via six single-qubit contractions**

Let $`F=\cos^2(\pi/8)`$ and $`p>0`$ be defined by $`F^p+(8(1-F^2))^{-p}=3/2`$. Recursively contract each term of a stabilizer list against the six Pauli eigenstates on the first remaining qubit. Assign positive weights to surviving normalized terms, unit weight to scalars and zero to vanished terms. Each branch must have at most its parent's weight, and the sum of the six child weights must be at most five times that weight. If $`K`$ is the sum of the original weights and $`V`$ the list span, then

~~~math
\|P_V T^{\otimes n}\|^2\le F^n K^{1/p}.
~~~

[Ledger card](../../ledger/cards/S48011-six-pauli-eigenstates-bound-capture-under-postselection.md) · [Proof](README.md)

<!-- S48011 889c72c02df47e3d -->

### S48012

**Unconditional fixed-error T lower exponents 0.1508437738 for product stabilizers and 0.01932657 for arbitrary matchings**

Suppose the span of $`k`$ stabilizer states captures at least $`1-\delta^2`$ of $`T^{\otimes n}`$, $`0\le\delta<1`$. With $`p`$ of [S48011](#s48011), we have $`k\ge(1-\delta^2)^p2^{rn}`$ in the following cases:
- $`r=0.1508437738`$ for products of single-qubit stabilizers.
- $`r=0.01932657`$ for products of one- and two-qubit stabilizers.
- $`r=0.00297489`$ for products of local-Clifford images of GHZ states of any sizes, including singletons.

The factor supports may differ arbitrarily between terms. The conditions concern the actual terms in the T coordinates.

[Ledger card](../../ledger/cards/S48012-fixed-error-exponents-for-products-matchings-and-ghz-lists.md) · [Proof](README.md)

<!-- S48012 0a347b42d2bedc7b -->

### S48013

**Two arbitrary stabilizers on a block admit a rank-one matrix representation with a contractive T functional**

For any two unit stabilizers $`s_0,s_1`$ on $`m`$ qubits, take phases giving $`g=\langle s_0|s_1\rangle\ge0`$, let $`F=\cos^2(\pi/8)`$ and $`a_i=F^{-m/2}\langle T^{\otimes m}|s_i\rangle`$. Then

~~~math
|g-\bar a_0a_1|\le1-g+\sqrt{(1-|a_0|^2)(1-|a_1|^2)}.
~~~

There is a Frobenius isometry $`A`$ on their span taking both to rank-one matrices and a matrix $`C`$ of operator norm at most one such that $`\operatorname{Tr}(C^* A(s_i))=a_i`$.

[Ledger card](../../ledger/cards/S48013-two-letter-trace-dual.md) · [Proof](README.md)

<!-- S48013 acc86ff92e4dd29b -->

### S48014

**Sharp capture for all fifteen one-qubit pairs and for two arbitrary stabilizers per block of any size**

Fix any common partition of $`n`$ qubits into nonempty blocks, with at most two possible stabilizer rays on each block. For the span $`V`$ of any list of products of those letters, writing $`F=\cos^2(\pi/8)`$,

~~~math
\|P_V T^{\otimes n}\|^2\le F^n\dim V.
~~~

The optimal exponent per T for approximation at any fixed Euclidean error in $`(0,1)`$ within this class is $`\log_2(1/F)`$.

[Ledger card](../../ledger/cards/S48014-two-letters-per-block.md) · [Proof](README.md)

<!-- S48014 8fe832773a66a6e8 -->

### S48015

**Sharp capture also holds for larger alphabets with orthogonal residuals from a nearest product**

The conclusion (17) of [S48014](#s48014) also holds if a block uses a stabilizer alphabet containing a nearest product $`s_0`$ for which $`s_j-\langle s_0|s_j\rangle s_0`$ are mutually orthogonal over the other letters. Orthogonal direct sums and tensor products of allowed local alphabets are allowed as well.

[Ledger card](../../ledger/cards/S48015-larger-block-alphabets.md) · [Proof](README.md)

<!-- S48015 c54f0050e75ae0d8 -->

### S48016

**A seventh projection raises the six-outcome capture parameter to 0.684229523927**

Let $`F=\cos^2(\pi/8)`$ and $`p`$ be the unique positive root of $`(4F^2/3)^p+2^{-p}+F^p=5/2`$. Under the branch hypotheses of [S48011](#s48011), suppose in addition that contracting a first qubit against $`T`$ never increases total cost throughout the recursion. Then $`\|P_V T^{\otimes n}\|^2\le F^n K^{1/p}`$, with $`0.6842295239271<p<0.6842295239272`$. Intermediate lists may use any unit vectors for which these branch assumptions hold.

[Ledger card](../../ledger/cards/S48016-seventh-projection.md) · [Proof](README.md)

<!-- S48016 a0131ffc0a1189ef -->

### S48017

**Unconditional restricted exponents of 0.15630997461 for product lists and 0.02479277170 for matchings**

For any span of $`k`$ stabilizers capturing at least $`1-\delta^2`$ of $`T^{\otimes n}`$, $`0\le\delta<1`$, with $`p`$ of [S48016](#s48016), we have $`k\ge(1-\delta^2)^p 2^{rn}`$ in each of the following classes.
- $`r=0.15630997461`$ for products of arbitrary one-qubit stabilizer states.
- $`r=0.02479277170`$ for products of one- and two-qubit stabilizers.
- $`r=0.00844109079`$ for products of arbitrary local-Clifford images of GHZ states, including singletons.

Factor supports may vary between terms.

[Ledger card](../../ledger/cards/S48017-seventh-projection-rates.md) · [Proof](README.md)

<!-- S48017 ce7c2ca410ec1753 -->

## Low-weight generators

### S48018

**A maximum term in the Pauli projection inequality charges less for entangled factors**

Let $`F=\cos^2(\pi/8)`$, $`0<p\le2/3`$ and $`C\ge0`$ satisfy $`(2+C)m^p+2(m/(8(m-F^2)))^p+2F^p\ge5+C`$ on $`[F,1]`$. In the six-outcome recursion of [S48011](#s48011) replace the sum constraint by

~~~math
\sum_\sigma L_\sigma + C\max_\sigma L_\sigma\le(5+C)L,\qquad L_\sigma\le L.
~~~

Then a span with initial total cost $`K`$ captures at most $`F^n K^{1/p}`$ of $`T^{\otimes n}`$.

[Ledger card](../../ledger/cards/S48018-charge-largest-projection.md) · [generators](GENERATORS.md)

<!-- S48018 d32f82bfa1d74876 -->

### S48019

**Unconditional exponents 0.0609573476 for matchings and 0.0430199686 for arbitrary GHZ factors**

Suppose each term has a decomposition into at least $`j`$ nonempty stabilizer factors. For $`(p,C)`$ as in [S48018](#s48018), any list of $`k`$ such terms approximating $`T^{\otimes n}`$ at Euclidean error $`0\le\delta<1`$ satisfies

~~~math
k\ge(1-\delta^2)^p F^{-np}\left(\frac{5+C}{6+C}\right)^{n-j}.
~~~

For a fixed error the lower exponent per T is at least $`0.0952188817\,j/n`$ when $`j/n`$ is fixed. Different optimizations give $`0.0609573476`$ for arbitrary products of one- and two-qubit factors, $`0.0456256302`$ for factors of size at most three, and $`0.0430199686`$ for local-Clifford images of GHZ factors of arbitrary size. Partitions may vary between terms.

[Ledger card](../../ledger/cards/S48019-variable-partition-rates.md) · [generators](GENERATORS.md)

<!-- S48019 af66d7af7a401e46 -->

### S48020

**An upper bound on capture from the intersection dimension of a stabilizer with adaptive product axes**

Let $`F=\cos^2(\pi/8)`$, $`C_*=16F^2-2`$, $`\eta=2/(6+C_*)`$, $`\rho=1-\eta/2`$, $`p_*=\log_F\rho`$. For an unsigned stabilizer space $`S`$ and a string $`b`$ of single-site Pauli axes, let $`B_b`$ be the space of Paulis on those axes. Define

~~~math
W_S(t)=\max \mathbb E_b t^{\dim(S\cap B_b)},
~~~

over laws in a fixed qubit order with every conditional axis probability at least $`\eta`$. Any span $`V`$ of stabilizers with unsigned spaces $`S_1,\ldots,S_k`$ obeys

~~~math
\|P_V T^{\otimes n}\|^{2p_*}\le\sum_i W_{S_i}(1/2).
~~~

[Ledger card](../../ledger/cards/S48020-adaptive-axis-capture.md) · [generators](GENERATORS.md)

<!-- S48020 5df32e67d46e2201 -->

### S48021

**An adaptive axis intersection estimate without disjointness of Pauli supports**

For $`W_S,\eta`$ of [S48020](#s48020), if $`g_j`$ are any linearly independent elements of $`S`$ with Pauli weights $`w_j`$, then

~~~math
W_S(1/2)\le 2^{-\sum_j r_{w_j}},\qquad
 r_w=\frac1{\ln 2}\int_{\eta/(2-\eta)}^\eta\frac{u^{w-1}}{1-u}\,du .
~~~

[Ledger card](../../ledger/cards/S48021-tilted-axis-weights.md) · [generators](GENERATORS.md)

<!-- S48021 e4108d5c165637c4 -->

### S48022

**Unconditional exponential approximate rank for lists with many bounded-weight stabilizer generators**

Suppose each of $`k`$ stabilizers spanning $`V`$ on $`n`$ qubits has at least $`l`$ independent checks of Pauli weight at most $`w`$. With $`p_*`$ of [S48020](#s48020) and $`r_w>0`$ of [S48021](#s48021),

~~~math
\|P_V T^{\otimes n}\|^{2p_*}\le k 2^{-l r_w}.
~~~

For $`l\ge\gamma n`$ with $`\gamma>0`$ and fixed $`w`$, this gives a polynomial amplification bound $`F^n k^{\log_2(1/F)/(\gamma r_w)}`$ on the squared capture. It also gives $`k\ge(1-\delta^2)^{p_*}2^{\gamma n r_w}`$ at Euclidean error $`\delta<1`$.

[Ledger card](../../ledger/cards/S48022-bounded-generator-capture.md) · [generators](GENERATORS.md)

<!-- S48022 5acd6e80b500c5ad -->

## Hadamard orbits

### S48023

**Hadamard orbit capture is determined by one Walsh eigenvalue**

In the real Hadamard frame let $`s`$ be any unit stabilizer and $`C`$ any binary linear space of masks. Write $`K_x=\langle s|H^x|s\rangle`$ for tensor Hadamards and $`p=F^{-n}|\langle s|h^{\otimes n}\rangle|^2`$. For $`p>0`$ the relative capture of the orbit span is $`|C|p/\sum_C K_x`$. Its dimension is the number of positive Walsh coefficients. Nonnegative correlations imply the sharp bound of [S41673](../../ledger/cards/S41673-Question-SA-T-is-the-capture-of-T-powers-by-stabilizer-spans-subadditive.md).

[Ledger card](../../ledger/cards/S48023-hadamard-orbit-capture-identity.md) · [orbits](ORBITS.md)

<!-- S48023 6a7cee840baf4400 -->

### S48024

**Hadamard orbits of seeds above 0.4437 of maximum fidelity obey sharp capture**

If $`p>4437/10000`$ in [S48023](#s48023), then the squared capture of the normalized target by the whole orbit span is at most $`F^n`$ times its dimension, for any number of independent masks.

[Ledger card](../../ledger/cards/S48024-high-overlap-hadamard-orbits.md) · [orbits](ORBITS.md)

<!-- S48024 4e056a3c553391e1 -->

### S48025

**Common signed stabilizers of a Hadamard orbit and compression on a suborbit**

For a basis of masks with nonzero seed correlations the full orbit has the same common signed stabilizers as the seed and its images under the basis masks. With notation of [S48023](#s48023), let $`C=B+\langle z\rangle`$ be a one-generator extension, $`K_z\ne0`$ and $`D_B,D_C`$ the log dimensions of the common codes. Then $`|\sum_{x\in B}K_{x+z}|\le(\sum_{x\in B}K_x)\,2^{e_z/2-D_C+D_B}`$ where $`e_z=-2\log_2|K_z|`$.

[Ledger card](../../ledger/cards/S48025-common-code-of-a-hadamard-orbit.md) · [orbits](ORBITS.md)

<!-- S48025 7d439d7e9e58a6b3 -->

### S48026

**A small negative Hadamard mask forces a fidelity penalty or sharp orbit capture**

Suppose $`K_x<0`$ and $`e=-2\log_2|K_x|\in\{1,2,3,4\}`$. Either [S41673](../../ledger/cards/S41673-Question-SA-T-is-the-capture-of-T-powers-by-stabilizer-spans-subadditive.md) holds for this orbit or $`p\le(12-8\sqrt2)(1+K_x)F^{-e}/2`$ in the notation of [S48023](#s48023).

[Ledger card](../../ledger/cards/S48026-negative-small-hadamard-correlations.md) · [orbits](ORBITS.md)

<!-- S48026 23967c5b23fb4437 -->

### S48027

**Sharp capture for Hadamard orbits generated by at most three masks**

For every unit stabilizer $`s`$ on any number of qubits and every linear space $`C`$ of at most eight binary masks, the span $`W`$ of the states $`H^x s`$ satisfies $`\|P_W h^{\otimes n}\|^2\le F^n\dim W`$. Here $`H^x`$ applies a Hadamard at each selected position and $`h`$ is the Clifford equivalent of $`T`$ in [S48023](#s48023).

[Ledger card](../../ledger/cards/S48027-sharp-capture-through-three-hadamard-generators.md) · [orbits](ORBITS.md)

<!-- S48027 a8b22aad3bb2c7c3 -->

## Pauli checks

### S48028

**Sign flips of Pauli checks give the Hadamard orbit spectrum**

For signed Pauli checks $`U`$ inside the stabilizer of $`s`$, let $`S_U(z)`$ be $`|U|`$ times their acceptance probability on $`Y^z h^{\otimes n}`$, with $`h`$ the positive Hadamard eigenstate. Put $`\theta(U)=\Pr_z[S_U(z)>0]`$. For a mask space $`C`$, take all checks whose X/Z mask lies in $`C`$. Then $`S_U(z)`$ lists the eigenvalues of the orbit Gram matrix with equal repetition, so $`\theta(U)=\dim\operatorname{span}\{H^x s:x\in C\}/|C|`$.

[Ledger card](../../ledger/cards/S48028-orbit-postselection.md) · [checks](CHECKS.md)

<!-- S48028 3cbe7140900430b5 -->

### S48029

**A minimal failure of postselection capture has only full Pauli sites**

Consider $`F^{-n}|\langle s|h^{\otimes n}\rangle|^2\le\theta(U)S_U(0)`$ with $`F=\cos^2(\pi/8)`$, under the hereditary block hypotheses of CHECKS.md. A smallest counterexample has two independent local Pauli labels at each site. For $`U_i`$ acting trivially at site $`i`$, equality of the two positive fractions forces $`S_U(0)<R S_{U_i}(0)`$, with $`R/(1-R)<0.641`$.

[Ledger card](../../ledger/cards/S48029-full-site-test.md) · [checks](CHECKS.md)

<!-- S48029 a742d3200a8490fe -->

### S48030

**Negative conditional Pauli moments have total mass at most half a subspace**

For checks $`B`$, choose $`V<B`$ maximizing the number $`m`$ of lost sites per dimension $`k`$ lost. In $`B/V`$, a subspace of dimension $`j`$ covers at least $`mj/k`$ lost sites. With positive acceptance on $`V`$, the contribution of a coset $`g`$ to $`S_B(0)/S_V(0)`$ is $`2^{-w_g/2}y_g`$, where $`w_g`$ is the weight there and $`|y_g|\le1`$. On every subspace $`J`$, $`\sum_{g\in J}\max(0,-y_g)\le\lfloor|J|/2\rfloor`$.

[Ledger card](../../ledger/cards/S48030-quotient-cosets.md) · [checks](CHECKS.md)

<!-- S48030 5a0ff582583b2ede -->

### S48031

**An average over independent representatives bounds weighted Pauli enumerators**

For the $`m`$ lost sites of [S48030](#s48030), assume all local images have dimension two. There is a distribution on $`k`$ sites admitting independent representatives in the dual quotient, with every site included with probability $`k/m`$. For convex costs in normalized weight, the weighted sum is bounded by the largest selected sum. With nonnegative binomial differences the latter admits a bound by counting closed subsets of a map without fixed points.

[Ledger card](../../ledger/cards/S48031-plane-selection.md) · [checks](CHECKS.md)

<!-- S48031 141a3b935f73e5ba -->

### S48032

**Postselection estimates for quotients of at most six checks**

Suppose all lost sites in [S48030](#s48030) are full and $`k\le6`$. With $`\kappa=-\log_2 F`$, if $`m/k\le1/\kappa`$ then $`2^k\theta(B)\ge F^{-m}\theta(V)`$. Otherwise $`\sum_{g\ne0}\max(0,-y_g)2^{-w_g/2}(1+0.641w_g/m)<0.985`$.

[Ledger card](../../ledger/cards/S48032-small-pauli-quotients.md) · [checks](CHECKS.md)

<!-- S48032 0ae70837392715b9 -->

### S48033

**Postselection estimates with at most four independent masks and arbitrary multiplicities**

Suppose all lost sites in [S48030](#s48030) are full, $`k\ge7`$ and their X/Z masks span at most four dimensions. If $`m/k\le1/(-\log_2 F)`$ then $`2^k\theta(B)\ge F^{-m}\theta(V)`$. Otherwise $`\sum_{g\ne0}\max(0,-y_g)2^{-w_g/2}(1+0.641w_g/m)<0.95`$.

[Ledger card](../../ledger/cards/S48033-small-mask-quotients.md) · [checks](CHECKS.md)

<!-- S48033 6e545c77547bee57 -->

### S48034

**Stabilizer fidelity after imposing small groups of commuting Pauli checks**

Let $`U`$ be signed stabilizers of $`s`$, splitting across disjoint blocks. In each block restrict its labels to sites with two independent local Paulis. If these restrictions have rank at most six or their X/Z masks have rank at most four, then $`|\langle s|h^{\otimes n}\rangle|^2\le F^n\theta(U)S_U(0)`$. The normalized projection of $`h^{\otimes n}`$ onto the code, when defined, has fidelity at most $`|U|F^n\theta(U)`$ with any stabilizer in that code.

[Ledger card](../../ledger/cards/S48034-postselected-magic.md) · [checks](CHECKS.md)

<!-- S48034 0777b19a8ede7c1b -->

### S48035

**Sharp capture for four Hadamard masks and for six masks on seeds of full Y support**

For any stabilizer $`s`$ and binary linear mask space $`C`$, put $`W=\operatorname{span}\{H^x s:x\in C\}`$. Then $`\|P_W h^{\otimes n}\|^2\le F^n\dim W`$ if $`\dim C\le4`$ or $`\dim C+\dim K\le6`$, where $`K`$ consists of stabilizers of $`s`$ with only I and Y letters up to sign. In particular $`\dim K=0`$ for full support in the product Y basis.

[Ledger card](../../ledger/cards/S48035-four-hadamard-masks.md) · [checks](CHECKS.md)

<!-- S48035 c91a185b8a8475cf -->

## Five checks

### S48036

**A choice of sites accounting for all repetitions of active masks**

For the quotient of [S48030](#s48030) with $`\lambda=m/k\ge2`$ and mask kernel $`K`$, there is a set $`D`$ of $`m-2\dim K`$ sites such that $`|D\cap S|\le |S|-2\dim K_S`$ for every support $`S`$, where $`K_S`$ is the shortened kernel. For a prescribed list of independent active masks with prefix unions $`U_i`$, one can require $`|D\cap U_i|\ge\lambda i+(\lambda-2)\mathbf 1_{U_i\not\subseteq D}`$.

[Ledger card](../../ledger/cards/S48036-retaining-mask-supports.md) · [five](FIVE.md)

<!-- S48036 18d70dee9ff3243f -->

### S48037

**The positive sign fraction for five masks through four sites per dimension**

With all lost sites full in [S48030](#s48030), suppose $`k\ge7`$, the X/Z mask dimension is five and $`m/k\le4`$. Then $`2^k\theta(B)\ge F^{-m}\theta(V)`$.

[Ledger card](../../ledger/cards/S48037-five-mask-sign-probability.md) · [five](FIVE.md)

<!-- S48037 99ac4e5acddf3d42 -->

### S48038

**Counting negative contributions with five masks above four sites per dimension**

Assume the same quotient hypotheses as [S48037](#s48037) except that $`\lambda=m/k>4`$. For the retained set $`D`$ chosen using the greedy order there is a strict upper bound of one on $`\sum_{g\text{ active},g\ne0} x_g 2^{-w_g/2}(1+\alpha|\pi(g)\cap D|/|D|)`$, where $`\alpha=0`$ through $`\lambda=1/(-\log_2 F)`$ and $`0.641`$ above it.

[Ledger card](../../ledger/cards/S48038-five-mask-negative-sum.md) · [five](FIVE.md)

<!-- S48038 0448cfe92ee64f9c -->

### S48039

**Sharp capture for any stabilizer under five independent Hadamard masks**

The theorem of [S48034](#s48034) holds also when the mask dimension cutoff in each block is increased to five. In particular $`\|P_W h^{\otimes n}\|^2\le F^n\dim W`$ for $`W=\operatorname{span}\{H^x s:x\in C\}`$ for any stabilizer $`s`$ and binary mask space $`C`$ of dimension at most five.

[Ledger card](../../ledger/cards/S48039-five-hadamard-masks.md) · [five](FIVE.md)

<!-- S48039 1d4b181ff429dbcd -->
