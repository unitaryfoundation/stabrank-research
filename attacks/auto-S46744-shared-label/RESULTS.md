# Exact lower bounds from tensor inequalities

These results study the scope of specific methods. They leave the best lower exponent for unrestricted T powers unchanged.

[Configurations and shared labels](#configurations-and-shared-labels) · [Small blocks](#small-blocks) · [Pencils](#pencils) · [Products of pencils](#products-of-pencils) · [Mixed flattenings](#mixed-flattenings) · [Four input qubits](#four-input-qubits) · [One input and three parties](#one-input-and-three-parties) · [Stabilizer maps on two or more inputs](#stabilizer-maps-on-two-or-more-inputs) · [Five inputs with a qubit output](#five-inputs-with-a-qubit-output) · [The other five-input split and the general count](#the-other-five-input-split-and-the-general-count) · [Six inputs with a binary output](#six-inputs-with-a-binary-output) · [Extra wires on a single pencil](#extra-wires-on-a-single-pencil) · [Pauli configurations with entangled columns](#pauli-configurations-with-entangled-columns) · [Unitaries with one binary output](#unitaries-with-one-binary-output)

These draft statements are awaiting independent review. Each card link opens the sealed statement, dependencies and proof references in the ledger.

## Configurations and shared labels

### S48082

**CUT holds for every Pauli subset by adding one shared register**

For $`b\ge1`$, every nonempty $`S\subseteq G=\mathbb Z_4^b`$ and every spectral point $`\phi`$ on $`A,B,C`$, with $`t=d_\phi(B,C)`$, the configuration of [S44023](../../ledger/cards/S44023-the-Pauli-configuration-of-T-powers-lies-in-one-Z4-orbit.md) satisfies

~~~math
\phi(\Theta_S)\le\phi(L_T)^b(|S|/4^b)^t.
~~~

This proves the statement of [S46744](../../ledger/cards/S46744-Conj-CUT-every-cut-of-the-T-configuration-is-worth-at-most-the-cut-fraction-to-the-power-d-BC-times-the-full-one.md). The same inequality holds for a multiset with a separate label for each occurrence.

[Ledger card](../../ledger/cards/S48082-CUT-by-a-replicated-label.md) · [Proof](README.md)

<!-- S48082 c7d250ef2e3e1ba3 -->

### S48083

**Every CONF witness forces FULL at every spectral point**

A positive answer to [S43146](../../ledger/cards/S43146-Q-CONF-Pauli-configuration-of-T-powers-degenerates-to-matrix-multiplication.md) implies a positive answer to [S46743](../../ledger/cards/S46743-Q-FULL-does-every-spectral-point-place-L-T-squared-above-2-by-2-by-2-to-the-91-over-32-matrix-multiplication.md). In detail, a CONF witness would give

~~~math
2\log_2\phi(L_T)\ge d_\phi(A,B)+d_\phi(A,C)+\tfrac{91}{32}d_\phi(B,C)
~~~

at every three-party spectral point.

[Ledger card](../../ledger/cards/S48083-CONF-implies-FULL.md) · [Proof](README.md)

<!-- S48083 16f17cb96cc780d6 -->

### S48084

**The worst stabilizer for a Pauli configuration reaches the concavity bound within a factor of two**

Let $`S`$ consist of $`m\ge1`$ distinct projective $`n`$-qubit Paulis, $`D=2^n`$, $`t=d_\phi(B,C)`$ and $`K_S=\max_{s\text{ stabilizer}}\phi(\Lambda_S s)`$ as in [S43147](../../ledger/cards/S43147-configuration-bound-rank-from-any-degeneration-of-a-Pauli-configuration-tensor.md). Then

~~~math
m^t\left(\frac{m(D+1)}{m+D}\right)^{1-t}\le K_S\le m^t\min(D,m)^{1-t}.
~~~

[Ledger card](../../ledger/cards/S48084-Pauli-configuration-price-by-collisions.md) · [Proof](README.md)

<!-- S48084 d6eaf1bb9f093a72 -->

### S48085

**The full Pauli orbit attains the best asymptotic ratio even against the true worst stabilizer price**

For $`n\ge1`$, every finite nonempty multiset $`S`$ of projective $`n`$-qubit Pauli labels with separate occurrence indices, and every $`\phi`$, put $`t=d_\phi(B,C)`$, $`\gamma=\log_2\phi(L_T)-1-t`$ and $`K_S=\max_{s\text{ stabilizer}}\phi(\Lambda_Ss)`$. Then

~~~math
\phi(\Lambda_S(T^{\otimes n}))/K_S\le(2n+1)2^{n\gamma+1-t}.
~~~

For distinct labels the factor $`2n+1`$ can be removed. For the full set the ratio equals $`2^{n\gamma}`$. Thus the optimal asymptotic exponent of this ratio is $`\sup_\phi\gamma`$.

[Ledger card](../../ledger/cards/S48085-full-orbit-optimal-rate.md) · [Proof](README.md)

<!-- S48085 c87f567069528525 -->

### S48086

**Keeping asymmetric wire prices in the Liu-Zhou split cannot raise its exponent under the AVZ upper bound**

Assume the upper bound in Amanov, van den Berg and Zuiddam, arXiv:2610.30054, Theorem 1.2, over $`\mathbb C`$. Put $`u=d_\phi(A,C), v=d_\phi(A,B), t=d_\phi(B,C)`$ and $`a=\log_2(4/3)`$. Then at every spectral point

~~~math
t\log_2(2^{u/t}+2^{v/t})-1-t\log_2(3/2)\le a-1/2+1/(16a),
~~~

where the first term at $`t=0`$ means $`\max(u,v)`$.

[Ledger card](../../ledger/cards/S48086-three-letter-asymmetric-ceiling.md) · [Proof](README.md)

<!-- S48086 22cb51952ab433d0 -->

### S48087

**Bounds on the proposed extra BC wire in an asymptotic restriction of the three-letter pencil**

Assume $`\omega_{\mathbb C}(1,k,1)=1+k+1/(4k)`$ for $`k>1/2`$ as in Vassilevska Williams, rectangularmultopt.pdf, Corollary 2. Let $`M_3=\sum_{j=1}^3 v_j\otimes e_j\otimes e_j`$ for three distinct qubit lines. An asymptotic restriction of $`M_3`$ to wires of binary rates $`(1/2,1/2,s)`$ on $`(AB,AC,BC)`$ with $`s\ge1`$ requires

~~~math
s\le(h+\sqrt{h^2-1/4})/2<1.023922740,\qquad h=\log_2 3-1/2.
~~~

If such a restriction held at $`s=1.007`$ then [S43147](../../ledger/cards/S43147-configuration-bound-rank-from-any-degeneration-of-a-Pauli-configuration-tensor.md) would give $`c_T>0.070128605`$.

[Ledger card](../../ledger/cards/S48087-M3-wire-target-window.md) · [Proof](README.md)

<!-- S48087 46eaf6ac53e75ad3 -->

### S48088

**No finite full-piece count beats the three-letter split on any power of a three-letter configuration**

Let $`D=2^b`$, $`\dim A=D`$. If $`\sum_{g=1}^k v_g\otimes e_g\otimes e_g`$ degenerates to a sum sharing $`A`$ and split at $`B,C`$ of $`N`$ pieces $`E_{AB}(p_i)\otimes E_{AC}(q_i)`$ with $`p_iq_i=D`$ in arbitrary bases of $`A`$, then

~~~math
N\le\min_{0\ne f\in A^*}|\{g:f(v_g)\ne0\}|.
~~~

If the $`v_g`$ are products from at most three qubit lines per coordinate, $`N\le(2/3)^b k`$, sharp for the complete three-letter product.

[Ledger card](../../ledger/cards/S48088-three-letter-slice-obstruction.md) · [Proof](README.md)

<!-- S48088 0b4636126d06f3ab -->

### S48089

**Two-qubit full pieces cost at least 9/4 each in border rank for arbitrary identifications of the shared space**

For $`\dim A=4`$, let a tensor be a sum sharing $`A`$ and split at $`B,C`$ of $`x`$ pieces $`E_{AB}(p)\otimes E_{AC}(q)`$ of shape $`(1,4)`$ or $`(4,1)`$ and $`y`$ of shape $`(2,2)`$. Each uses its own basis of $`A`$. Its border rank $`k`$ satisfies $`2k\ge\max(5x+4y,3x+6y)`$, hence $`k\ge9(x+y)/4`$.

[Ledger card](../../ledger/cards/S48089-two-qubit-Koszul-all-bases.md) · [Proof](README.md)

<!-- S48089 10d5359d7f8793f6 -->

## Small blocks

### S48090

**CONF has no witness through twelve qubits by the square Koszul bound**

Every degeneration from a configuration with $`k`$ labels to the sum along $`A`$ of $`2^Q`$ pieces $`E_{AB}(p)\otimes E_{AC}(p)`$ with $`p=2^P`$ requires $`k\ge(2p-1)2^Q`$, even with different bases at $`A`$. Consequently [S43146](../../ledger/cards/S43146-Q-CONF-Pauli-configuration-of-T-powers-degenerates-to-matrix-multiplication.md) has no witness for $`1\le P\le6`$.

[Ledger card](../../ledger/cards/S48090-configuration-conf-small.md) · [small](SMALL.md)

<!-- S48090 7202ff8dfb69a724 -->

### S48091

**Quadrics on product columns give a rank inequality for three-qubit configuration degenerations**

Let $`A=(\mathbb C^2)^{\otimes3}`$ and let $`\sum_{i=1}^k v_i\otimes e_i\otimes e_i`$ with $`v_i`$ product vectors degenerate to pieces $`W_{p,q}`$ as in SMALL.md, each with independent first vectors and split at $`B,C`$. For counts $`n_{pq}`$, $`\sum n_{pq}J_{pq}\le k`$, where $`J_{pq}=J_{qp}`$, $`J_{1q}=2-2^{1-q}`$ for $`q<8`$, $`J_{1,8}=2`$, $`J_{2,2}=5/2`$, $`J_{2,3}=25/8`$ and $`J_{2,4}=15/4`$.

[Ledger card](../../ledger/cards/S48091-quadric-Clifford-flattening.md) · [small](SMALL.md)

<!-- S48091 7bae77de40829457 -->

### S48092

**Through three qubits the three-letter count is sharp even with partial rectangles at symmetric prices**

For $`1\le b\le3`$, $`k\le4^b`$, suppose the configuration $`\sum_{i=1}^k v_i\otimes e_i\otimes e_i`$ with $`v_i`$ products of $`b`$ qubit vectors degenerates to a sum of rectangles $`W_{p,q}`$ split at $`B,C`$ with arbitrary independent first vectors in each rectangle. Then, for $`s\ge5/4`$,

~~~math
\sum_{p,q} n_{pq}(pq/2^b)^s\le (2/3)^b k .
~~~

Equality holds on powers of the three-letter split.

[Ledger card](../../ledger/cards/S48092-three-qubit-rectangles.md) · [small](SMALL.md)

<!-- S48092 7342a962520e37b5 -->

### S48093

**All wire prices and rectangular pieces through three qubits obey the Liu-Zhou ceiling under the rectangular upper bound**

With the hypotheses and notation of [S48092](#s48092), let $`v=d(A,B)`$, $`u=d(A,C)`$, $`t=d(B,C)>0`$ at a spectral point. Under the rectangular upper bound in Amanov–van den Berg–Zuiddam, arXiv:2610.30054, Theorem 1.2,

~~~math
\left(\sum n_{pq}p^{v/t}q^{u/t}\right)^t
       \le 2^{bc} 2^{b(1-t)} k^t,\qquad c=a-1/2+1/(16a),\quad a=\log_2(4/3).
~~~

[Ledger card](../../ledger/cards/S48093-asymmetric-price-ceiling.md) · [small](SMALL.md) · [asymmetric](ASYMMETRIC.md)

<!-- S48093 43a9033bc0b64c59 -->

## Pencils

### S48094

**Four-Pauli improvement at a fixed point is equivalent to a strict test on the four-entry polynomial multiplication tensor**

For $`t=d(B,C)>0`$, put $`P_n=\sum_{j=0}^{n-1}(a_0 b_j c_j+a_1 b_j c_{j+1})`$, $`g_n=\phi(P_n)^{1/t}`$, $`h_n=\phi(P_n^\top)^{1/t}`$ with transpose exchanging $`B,C`$, $`K=(g_1+h_1)/3`$ and $`Z=\phi(L_T)^{1/t}/4`$ for the full one-copy orbit of [S48085](#s48085). Let $`d=\max(g_2-g_1-K,h_2-h_1-K)`$. Under AVZ Lemmas 4.6 and 4.10, $`0\le d/4\le Z-K\le\min(g_2-g_1-K,h_2-h_1-K)`$. Equivalently $`Z>K`$ iff some $`2\times b\times c`$ tensor $`S`$ has $`\phi(S)^{1/t}>(2K-g_1)b+(g_1-K)c`$.

[Ledger card](../../ledger/cards/S48094-pencil-test.md) · [pencil](PENCIL.md)

<!-- S48094 e1df4475c427ea71 -->

### S48095

**The exact T lower exponent at the Liu-Zhou point improves precisely above the linear polynomial multiplication threshold**

Use the spectral point of [S48087](#s48087) with $`a=\log_2(4/3)`$, $`t=1-1/(16a^2)`$ and $`u=v=1/2+1/(8a)`$. The full-orbit exponent at that point is greater than $`a-1/2+1/(16a)`$ iff $`\log_2\phi(P_2)>u+t\log_2(5/3)=1.2707486468\ldots`$ with $`P_2`$ from [S48094](#s48094). A lower bound $`\log_2\phi(P_2)\ge1.278`$ would give exponent greater than $`0.07016509`$.

[Ledger card](../../ledger/cards/S48095-pencil-threshold.md) · [pencil](PENCIL.md)

<!-- S48095 6132fa7b7534eb0d -->

### S48096

**A symmetry of the multilinear product obstructs a split into univariate polynomial multiplications with short second inputs**

Put $`D=2^n`$ and consider $`P_2^{\otimes n}\otimes E_{BC}(l)`$. A degeneration to a semidirect sum along $`A`$ of univariate polynomial multiplications with input sizes $`(D,b_j)`$ and $`\sum b_j=lD`$ must satisfy $`\sum_j\max(0,b_j-D+1)\ge l`$. This excludes sizes $`(4,2)`$ three times and $`(4,3)`$ twice at $`n=2,l=3`$.

[Ledger card](../../ledger/cards/S48096-commutative-inputs.md) · [pencil](PENCIL.md)

<!-- S48096 b2089f3e63149e41 -->

### S48097

**The dimension of commuting input and output map pairs multiplies on concise tensors**

For $`R:A\times B\to C`$ let $`e(R)`$ be the dimension of the space of pairs $`(U,V)`$ with $`R(a,Ub)=V R(a,b)`$ for every $`a,b`$. With the last two dimensions unchanged this cannot decrease in a degeneration. For tensors of full flattening rank on these two legs it multiplies under tensor product.

[Ledger card](../../ledger/cards/S48097-endomorphism-pair-dimension.md) · [pencil](PENCIL.md)

<!-- S48097 0fd0040efd4f9599 -->

### S48098

**An equal-format wire exchange fails on all equal powers even with an arbitrary catalyst**

Put $`P_n`$ for multiplication of polynomials of lengths $`2,n`$. Set $`S=P_2^{\otimes 2}\otimes E_{BC}(2)`$ and $`T=P_8\otimes E_{AC}(2)`$, both of format $`(4,8,18)`$. For any $`N\ge1`$ and nonzero $`J`$ there is no degeneration of $`S^{\otimes N}\otimes J`$ to $`T^{\otimes N}\otimes J`$. This still holds with different identifications of the shared input in the two pieces of the target.

[Ledger card](../../ledger/cards/S48098-obstruction-to-exchanging-wires.md) · [pencil](PENCIL.md)

<!-- S48098 dcd5b045ad4b6ef8 -->

## Products of pencils

### S48099

**Koszul rank formula for the product of two matrix pencils**

Let $`X,Y`$ be matrix pencils of formats $`(2,b,c)`$ and $`(2,d,e)`$, compressed on the last two legs. A generic projection of the first space of their product to dimension three gives Koszul rank $`3bd-(2b-c)(2d-e)`$.

[Ledger card](../../ledger/cards/S48099-pencil-product-rank.md) · [products](PRODUCTS.md)

<!-- S48099 db6fbd3c0f65fae2 -->

### S48100

**Two dimension charges multiply on pencil products and add over independent blocks**

For any $`\alpha,\beta\ge0`$ assign to a compressed matrix pencil with final dimensions $`b,c`$ the number $`\alpha b+\beta c`$. Multiply the numbers for a pair and add them over sums of such pairs with independent spaces on the last two legs. No degeneration from such a sum to another can increase the total.

[Ledger card](../../ledger/cards/S48100-pencil-product-cost.md) · [products](PRODUCTS.md)

<!-- S48100 83a68d42514eaf85 -->

### S48101

**Projected rank obstruction for replicated label exchanges with smaller outputs**

If $`P_2^{\otimes2}\otimes E_{BC}(l)`$ degenerates to $`j`$ independent blocks on $`B,C`$ of $`P_s\otimes E_{AC}(2)`$, then $`11l\ge3sj`$. This holds for arbitrary invertible identifications on the common length-$`s`$ input within a block.

[Ledger card](../../ledger/cards/S48101-pencil-exchange-koszul.md) · [products](PRODUCTS.md)

<!-- S48101 d77627c994f6c00a -->

## Mixed flattenings

### S48102

**Mixed flattening test for a degeneration of diagonal configurations**

For a diagonal configuration with vectors $`v_a`$ in $`n`$ qubits, suppose a sequence of local maps with first map $`L_j`$ tends to a sum of pieces $`Y_i`$ with independent spaces at $`B,C`$. Write $`r_S`$ for the rank across $`BA_S`$ versus $`CA_{S^c}`$, omitting absent legs. For all sufficiently large $`j`$ and all subsets $`S`$, $`\sum_i r_S(Y_i)\le\sum_a r_S(L_j v_a)`$.

[Ledger card](../../ledger/cards/S48102-mixed-flattening-ranks.md) · [mixed](MIXED.md)

<!-- S48102 9983dc2b923dc4b5 -->

### S48103

**The CONF target requires exponentially large average Schmidt rank**

For the matrix multiplication target in S43146 on $`2P`$ qubits, $`m\le 2^{Q+37P/32}`$ diagonal labels require average Schmidt rank at least $`2^{27P/32}`$ of the mapped labels across the two $`P`$-qubit registers in the specified target basis. The same lower bound applies to the operator Schmidt rank of the first map for product inputs.

[Ledger card](../../ledger/cards/S48103-configuration-average-rank.md) · [mixed](MIXED.md)

<!-- S48103 cfc7f34a9706a484 -->

### S48104

**Paired and single bit pivots for any binary alternating subspace**

Let $`U`$ be a binary subspace on $`n`$ Pauli sites with restricted form of rank $`2k`$ and radical of dimension $`z`$. Projection onto both bits of some $`k`$ sites and one bit on each of $`z`$ further sites is injective on $`U`$.

[Ledger card](../../ledger/cards/S48104-symplectic-pivots.md) · [mixed](MIXED.md)

<!-- S48104 c974166aa3d94176 -->

### S48105

**One placement of stabilizer pairs lower bounds every mixed rank**

Suppose a tripartite stabilizer state on $`n`$ qubits at $`A`$ and arbitrary registers at $`B,C`$ has $`k,l,h`$ pairs on $`AB,AC,BC`$ and $`g`$ GHZ factors. There exist disjoint sets $`I,J`$ of sizes $`k,l`$ such that $`r_S\ge2^{h+g+|I\setminus S|+|J\cap S|}`$ for all $`S`$, in the original qubit coordinates.

[Ledger card](../../ledger/cards/S48105-stabilizer-mixed-ranks.md) · [mixed](MIXED.md)

<!-- S48105 61f1d5339fcac87d -->

### S48106

**First-map entanglement cost for pricing stabilizer pieces**

For output stabilizer pieces with the assumptions of S48102 and $`m`$ input labels, put $`t=d(B,C)>0`$, $`U=2^{d(A,C)/t}`$, $`V=2^{d(A,B)/t}`$, $`K=(U+V)/3`$. Include each site in $`S`$ independently with probability $`2-V/K`$ and let $`R`$ be the average of $`r_S(L_jv_a)`$ over labels and cuts. Then $`(\sum_i\phi(Y_i)^{1/t})^t/(m^t2^{n(1-t)})\le R^t 2^{n\max(0,t\log_2 K+t-1)}`$ for all sufficiently large $`j`$.

[Ledger card](../../ledger/cards/S48106-mixed-rank-price.md) · [mixed](MIXED.md)

<!-- S48106 a105549ecb5c1457 -->

### S48107

**All-length monomial obstruction for full rectangles on products of paths or cycles**

On a product of binary-labeled paths or cycles of the form in MIXED.md, use an arbitrary first map and monomial maps at $`B,C`$ in the indicated coordinates. In a limit of disjoint full rectangles with independent vectors per rectangle and sizes $`p_i,q_i`$, $`\sum_i p_i^{v/t}q_i^{u/t}\le m_0\prod_j(\alpha b_j+\beta c_j)`$. Here $`b_j,c_j`$ are the two factor dimensions, $`m_0`$ the shared multiplicity, $`2\alpha+\beta=2^{v/t}`$ and $`\alpha+2\beta=2^{u/t}`$ with both coefficients nonnegative.

[Ledger card](../../ledger/cards/S48107-monomial-cycle-pieces.md) · [mixed](MIXED.md)

<!-- S48107 bc1b473487ee7b83 -->

### S48108

**Cycle bound for partial rectangles under a product estimate on column norms**

On products of cycles in S48107, allow disjoint partial rectangles with independent vectors within each. Assume the first-map column norms are uniformly comparable to a positive product of one-coordinate weights. Then $`\sum_i p_i^{v/t} q_i^{u/t}\le m\max(1,K)^n`$ with $`K=(2^{u/t}+2^{v/t})/3`$ and $`m`$ the input row count.

[Ledger card](../../ledger/cards/S48108-monomial-partial-pieces.md) · [mixed](MIXED.md)

<!-- S48108 9ca36915ddd90fde -->

## Four input qubits

### S48109

**Disjoint input groups constrain the row relations of an isomorphism**

For an isomorphism from a tensor product to $`B\otimes C`$ with $`\dim B=b`$, choose one row relation on each of $`b`$ disjoint input groups. The tensor determinant of their $`b`$ rows is zero. For $`b=2`$, if two disjoint groups have nonzero relations then all of these have a common one-dimensional direction in $`B^*`$. The ranks across $`B`$ and either input group are at least $`3/2`$ times that group's input dimension.

[Ledger card](../../ledger/cards/S48109-disjoint-relations.md) · [fibers](FIBERS.md)

<!-- S48109 95c89bfd0f3b354e -->

### S48110

**An injective evaluation propagates to all larger mixed cuts**

Let $`r_S`$ be the flattening rank of a tensor across $`BA_S`$ and the remaining registers. For a qubit $`i`$ outside $`S`$, write $`z=r_{S\cup\{i\}}`$, $`q=r_S`$. The generic rank $`a`$ of evaluation at $`i`$ on the larger contraction space satisfies $`3a\ge z+q`$. If $`q\ge2z-2`$, then $`r_{R\cup\{i\}}\le r_R`$ for every $`R\supseteq S`$ omitting $`i`$.

[Ledger card](../../ledger/cards/S48110-generic-evaluation.md) · [fibers](FIBERS.md)

<!-- S48110 6756a309ea45ec9a -->

### S48111

**Small complementary ranks force an isomorphism to factor**

For an isomorphism $`X\otimes Y\to B\otimes C`$, let $`r,s`$ be its tensor ranks across the bipartitions $`XB\mid YC`$ and $`XC\mid YB`$, respectively. If $`r\le\dim B`$ and $`s\le\dim C`$, then equality holds in both and the map is a tensor product on $`X,Y`$ up to basis changes at $`B,C`$. In particular $`\dim X`$ is a square. If $`r<\dim B`$, then $`s\ge\dim C+\lceil\dim C/(\dim X-1)\rceil`$.

[Ledger card](../../ledger/cards/S48111-complementary-split.md) · [fibers](FIBERS.md)

<!-- S48111 8eaf1bd82448be02 -->

### S48112

**The mixed ranks of any four-qubit isomorphism sum to at least 81**

For $`n\le4`$ and arbitrary complex isomorphisms $`(\mathbb C^2)^{\otimes n}\to B\otimes C`$, the sum over all $`2^n`$ ranks across $`BA_S`$ and $`CA_{\bar S}`$ is at least $`3^n`$. The bound is sharp and tensorizes over disjoint input groups of size at most four.

[Ledger card](../../ledger/cards/S48112-four-input-sum.md) · [fibers](FIBERS.md)

<!-- S48112 c3a4a96dc190de16 -->

### S48113

**Four-qubit product columns give at most 16m/81 full pieces**

Take $`m`$ product columns on $`n`$ qubits in a diagonal configuration as in [S48102](#s48102). In a degeneration with product columns after the first map, a sum of $`h`$ full rectangular pieces with independent spaces on the last two registers has $`h\le m(2/3)^n`$ for $`n\le4`$. Each piece may use a separate arbitrary first-register identification. The same holds in all lengths when each identification factors into groups of at most four inputs up to separate changes at the last two registers.

[Ledger card](../../ledger/cards/S48113-four-input-pieces.md) · [fibers](FIBERS.md)

<!-- S48113 5cf6ee7d78cf1f8b -->

## One input and three parties

### S48114

**The triangle parity map sends a stabilizer to Bell triangles and four-level GHZ states**

For a one-qubit vector $`w`$ set $`W(w)=\sum_{x,y,z}w_{x+y+z}|x,y\rangle_A|x,z\rangle_B|y,z\rangle_C`$ with indices in the binary field. If an $`n`$-qubit stabilizer has affine support of dimension $`d`$, its image under the tensor power of $`W`$ is locally Clifford equivalent up to scale to $`d`$ Bell triangles and $`n-d`$ four-level GHZ states. At any tripartite spectral point with sum $`s`$ of the three wire distances, the largest log-base-two value on these images is $`n\max(2,s)`$.

[Ledger card](../../ledger/cards/S48114-triangle-parity-cost.md) · [lifts](LIFTS.md)

<!-- S48114 ed1f51b09aabb1cd -->

### S48115

**Five cases suffice for one-qubit stabilizer maps into three parties**

Fix a complex tripartite spectral point $`\phi`$ and let $`s`$ be the sum of its wire distances. Let $`D`$ be a product of $`n`$ maps, one per input qubit, each with a nonzero stabilizer Choi vector and three output registers. Group the output registers by party. Write $`K(D)`$ for the largest value of $`\phi(Dv)`$ on stabilizers $`v`$. All logarithms are binary.

For every $`n`$ the maximum of $`\log(\phi(DT^{\otimes n})/K(D))/n`$ over these maps equals the maximum of zero and five numbers. Three are $`\log\phi(L_J(T))-1-d(K,N)`$ for the full Pauli map of [S46740](../../ledger/cards/S46740-the-Pauli-configuration-of-a-product-state-is-a-cut-of-a-power-of-one-2x4x4-tensor-and-the-value-window-of-L-T.md) on party $`J`$ with labels at the two other parties $`K,N`$. The others are $`\log\phi(W((1,a)))-\max(2,s)`$ for $`a=e^{i\pi/4}`$ or $`a=\sqrt2-1`$ in [S48114](#s48114). One repeated map attains the maximum.

[Ledger card](../../ledger/cards/S48115-one-qubit-stabilizer-maps.md) · [lifts](LIFTS.md)

<!-- S48115 8b11032cc72d9ef3 -->

### S48116

**The two remaining triangle cases are weighted products and one is an eight-cycle**

The two triangle tensors in [S48115](#s48115) are each equivalent under invertible local maps to two-by-two matrix multiplication with one entry weighted by $`-1`$ or $`17-12\sqrt{2}`$ respectively. The first is also equivalent to the sum of $`|a,b\bmod 2\rangle_A|b\rangle_B|b+a\rangle_C`$ over bits $`a`$ and integers $`b`$ modulo four, using addition modulo four on the last party. If $`\phi`$ extends to a fourth party with distances to the original three summing to $`s/2`$, neither triangle term in [S48115](#s48115) is positive.

[Ledger card](../../ledger/cards/S48116-weighted-multiplication-and-cycles.md) · [lifts](LIFTS.md)

<!-- S48116 d86012666e304e57 -->

## Stabilizer maps on two or more inputs

### S48117

**A binary comparison space counts GHZ triples after any logical stabilizer input**

Let $`S`$ be the stabilizer check space of a code encoding $`k`$ qubits into three sites with no local checks. Work with binary Pauli labels. Write $`V=S^\perp/S`$ and $`W_i\subset V`$ for the logical subspace supported on site $`i`$. In the space $`X`$ of triples of local labels $`(p_A,p_B,p_C)`$ whose pair sums lie in $`S^\perp`$, define $`Y_A=[p_B+p_C]`$ and cyclically. Let $`Q`$ be the image of $`(Y_A,Y_B)`$, and $`g_0`$ its kernel dimension.

Then $`\dim Q=2k`$ and the two components of every pair in $`Q`$ commute. For any logical Lagrangian $`L`$ the number $`s_i`$ of pure bits at site $`i`$ is $`\dim(W_i\cap L)`$ and the number $`g`$ of GHZ triples of the encoded stabilizer satisfies

~~~math
g+\sum_i s_i=g_0+\dim(Q\cap (L\oplus L)).
~~~

[Ledger card](../../ledger/cards/S48117-logical-syndromes.md) · [joint](JOINT.md)

<!-- S48117 e41d4cd5f74d6910 -->

### S48118

**Worst stabilizer cost of any three-party stabilizer map within one bit and exactly on powers**

Let $`D`$ be a nonzero map with stabilizer Choi vector and three output sites. Reduce to a stabilizer isometry of $`k`$ logical qubits, removing projected input bits and local pure output bits. Let the remaining site sizes be $`n_i`$. In [S48117](#s48117) put $`w_i=\dim W_i`$ and let $`r_A,r_B,r_C`$ be the dimensions in $`Q`$ of the subspaces of pairs of forms $`(0,v),(v,0),(v,v)`$ respectively. Write $`e_i=(w_i-k)_+`$ and $`d_0=(\max_i r_i-k)_+`$, where $`x_+=\max(x,0)`$.

Take a tripartite spectral point $`\phi`$ with pair distances $`a_i+a_j`$ and $`h=\sum_i a_i-1\ge0`$. For $`K(D)=\max_\sigma\phi(D\sigma)`$ over all stabilizers put

~~~math
B=\sum_i a_i n_i-h(g_0+d_0)-\sum_i(a_i-h)e_i.
~~~

Then $`B-1\le\log_2 K(D)\le B`$ and $`\lim_{m\to\infty}m^{-1}\log_2 K(D^{\otimes m})=B`$. The quantity $`B`$ is superadditive on products with outputs grouped by site.

[Ledger card](../../ledger/cards/S48118-joint-stabilizer-cost.md) · [joint](JOINT.md)

<!-- S48118 10a331a83cf97180 -->

### S48119

**A necessary dimension gap for three-party stabilizer maps at a common center**

Assume the log prices of [S48118](#s48118) extend to a fourth site at distances $`a_i`$ from the three sites, allowing a common positive scaling of the extended log prices. Then every input $`v`$ with $`Dv\ne0`$ satisfies

~~~math
\log_2\phi(Dv)\le B+h\left(d_0-\sum_i e_i\right).
~~~

In particular if every $`r_i\le k`$, the ratio $`\phi(Dv)/K(D)`$ is at most two, independently of the number of inputs.

[Ledger card](../../ledger/cards/S48119-joint-target-cap.md) · [joint](JOINT.md)

<!-- S48119 1ba96702f27d7ab8 -->

### S48120

**A full comparison kernel forces a Pauli configuration on the logical inputs**

Use the notation of [S48117](#s48117) and [S48118](#s48118) with $`k>0`$. If $`r_A=2k`$, the isometry on the logical inputs, up to fixed stabilizer factors, a logical input Clifford and invertible local output maps, has the form

~~~math
\psi\longmapsto\sum_{y\in\mathbb F_2^{2k-w_A}}P_y\psi\otimes |y\rangle_B|y\rangle_C
~~~

for Paulis $`P_y`$ at $`A`$. The same holds with the sites permuted.

[Ledger card](../../ledger/cards/S48120-full-comparison-kernel.md) · [joint](JOINT.md)

<!-- S48120 5fb59dee09771875 -->

### S48121

**A common center reduces pairwise stabilizer maps above h over two to the full Pauli price**

Fix a tripartite spectral point $`\phi`$ as in [S48119](#s48119). For the full single-input Pauli maps $`L_i`$ in [S46740](../../ledger/cards/S46740-the-Pauli-configuration-of-a-product-state-is-a-cut-of-a-power-of-one-2x4x4-tensor-and-the-value-window-of-L-T.md) define $`\gamma`$ as the maximum of zero and $`\log_2\phi(L_i(T))-1-d_\phi(j,\ell)`$ over the three choices of $`i`$, with $`j,\ell`$ the other two sites. Let $`D`$ be a product of stabilizer maps on disjoint blocks of one or two inputs, with outputs grouped at the three sites. For $`n`$ total inputs,

~~~math
\log_2\frac{\phi(DT^{\otimes n})}{K(D)}\le n\max(\gamma,h/2)+1.
~~~

When $`\gamma\ge h/2`$ the best asymptotic exponent in this class equals $`\gamma`$.

[Ledger card](../../ledger/cards/S48121-paired-input-reduction.md) · [joint](JOINT.md)

<!-- S48121 3097f6b09f40ff7c -->

## Five inputs with a qubit output

### S48162

**A missing evaluation direction forces a missing dimension at every larger cut**

For an isomorphism from qubits to two outputs let $`r_S`$ be the mixed rank from [S48110](#s48110), and let $`a_S`$ be the generic evaluation rank from $`W_{Si}`$ to $`W_S`$ at a site $`i`$ outside $`R`$, with $`S`$ contained in $`R`$. Put $`d=2^{|R|-|S|}`$. Then $`r_R-a_R\ge\lceil(r_S-a_S)/d\rceil`$ and $`r_{Ri}-a_R\le d(r_{Si}-a_S)`$.

[Ledger card](../../ledger/cards/S48162-mixed-evaluation-transfer.md) · [transfer](TRANSFER.md) · [fibers](FIBERS.md) · [mixed](MIXED.md)

<!-- S48162 7618c79323249130 -->

### S48163

**A tight evaluation on a triple forces a large complementary rank**

For five input qubits with output dimensions 2 and 16, let $`S`$ be a pair, $`i`$ another site and $`T`$ their union. Take ranks from the two-dimensional output. If $`r_S=8`$, $`r_T=7`$ and the generic evaluation at $`i`$ from $`W_T`$ to $`W_S`$ has rank 5, then $`r_{\bar i}\ge11`$ or $`r_{\bar S}\ge15`$.

[Ledger card](../../ledger/cards/S48163-tight-mixed-pencil.md) · [transfer](TRANSFER.md) · [fibers](FIBERS.md) · [mixed](MIXED.md)

<!-- S48163 9978188ffc14857b -->

### S48164

**Five qubits with output dimensions two and sixteen have mixed rank sum at least 243**

For every complex linear isomorphism from five qubits to outputs of dimensions 2 and 16 the sum of the 32 mixed flattening ranks is at least $`3^5=243`$. Equality holds for the ordinary placement of the input wires.

[Ledger card](../../ledger/cards/S48164-five-input-mixed.md) · [transfer](TRANSFER.md) · [fibers](FIBERS.md) · [mixed](MIXED.md)

<!-- S48164 0ef465b7dba0e4c3 -->

### S48165

**Five-qubit product columns give at most 32m over 243 full pieces of shape two by sixteen**

Under the product-column condition of [S48113](#s48113), $`m`$ columns on five qubits give at most $`32m/243`$ full pieces with independent spaces on the last two sides and output dimensions 2 and 16 in either order. The estimate $`m(2/3)^n`$ holds for products of groups of up to four qubits and groups of five with this output split.

[Ledger card](../../ledger/cards/S48165-five-input-pieces.md) · [transfer](TRANSFER.md) · [fibers](FIBERS.md) · [mixed](MIXED.md)

<!-- S48165 57efb4aa882a1d8e -->

## The other five-input split and the general count

### S48166

**A bound on degrees and independent coefficient rows in a matrix pencil**

Let $`M+tN`$ be a complex matrix pencil of size $`p`$ by $`z`$, with generic rank $`a`$, zero joint kernel and images together spanning the target. There is a basis of its polynomial left relations with independent leading coefficients. Its $`p-a`$ degrees are positive and sum to at most $`2a-z`$. All coefficient rows of all its basis elements are linearly independent.

[Ledger card](../../ledger/cards/S48166-pencil-coefficients.md) · [five-inputs](FIVE-INPUTS.md) · [transfer](TRANSFER.md) · [fibers](FIBERS.md) · [mixed](MIXED.md)

<!-- S48166 2562a853e34829c8 -->

### S48167

**One restriction removes all short relations across the smaller cuts**

In the setting of [S48110](#s48110), fix a site $`i`$. For the evaluation from the full support let $`P`$ be the degree list from [S48166](#s48166), and let $`L_S`$ be the list for the evaluation on $`Si`$ to $`S`$. For every nonnegative integer $`h`$ there is a single subspace of the dual second output of codimension $`\sum_{\ell\in P,\ell\le h}\ell`$ such that restricting the transposed isomorphism to that subspace gives mixed rank at most $`r_S-\sum_{\ell\in L_S,\ell\le h}(\ell+1)`$ for every $`S`$ omitting $`i`$.

[Ledger card](../../ledger/cards/S48167-pencil-projection.md) · [five-inputs](FIVE-INPUTS.md) · [transfer](TRANSFER.md) · [fibers](FIBERS.md) · [mixed](MIXED.md)

<!-- S48167 1562a1dcce2c58e3 -->

### S48168

**Five input qubits with output dimensions four and eight have mixed rank sum at least 243**

For every complex isomorphism from five qubits to outputs of dimensions 4 and 8, the 32 mixed ranks sum to at least $`3^5=243`$. Equality holds for the ordinary placement of wires.

[Ledger card](../../ledger/cards/S48168-four-by-eight-ranks.md) · [five-inputs](FIVE-INPUTS.md) · [transfer](TRANSFER.md) · [fibers](FIBERS.md) · [mixed](MIXED.md)

<!-- S48168 87fffc0a28eed322 -->

### S48169

**Product columns give at most 32m over 243 full pieces for every five-input split**

Under the product-column condition of [S48113](#s48113), $`m`$ columns on five qubits give at most $`32m/243`$ full pieces with independent output spaces. Each piece may use its own split and arbitrary invertible identification. More generally the bound is $`m(2/3)^n`$ whenever the full pieces factor on groups of at most five inputs up to basis changes at the two outputs. Different pieces may use different groups.

[Ledger card](../../ledger/cards/S48169-all-five-input-pieces.md) · [five-inputs](FIVE-INPUTS.md) · [transfer](TRANSFER.md) · [fibers](FIBERS.md) · [mixed](MIXED.md)

<!-- S48169 450595577a485c51 -->

## Six inputs with a binary output

### S48170

**Disjoint relations force kernel dimensions after an output restriction**

Let $`U:X\otimes Y\to B\otimes C`$ be any complex linear map with $`\dim B=2`$, $`\dim X=A`$, $`\dim Y=D`$. If its mixed ranks on $`B,X^*`$ and $`B,Y^*`$ are at most $`P\le2A`$ and $`f\le2D`$, then

~~~math
\dim\ker U\ge(2D-f)\min(A-P,(2A-P)/4).
~~~

[Ledger card](../../ledger/cards/S48170-loss-disjoint-relations.md) · [six-binary](SIX-BINARY.md) · [five-inputs](FIVE-INPUTS.md) · [transfer](TRANSFER.md) · [fibers](FIBERS.md) · [mixed](MIXED.md)

<!-- S48170 bc858de65e6994af -->

### S48171

**A binary kernel projected onto triples gives ten simultaneous bounds**

For an isomorphism from six qubits to outputs of dimensions 2 and 32, let $`m`$ be the kernel dimension of a generic evaluation at $`i`$ on the full support $`W_F`$ of [S48110](#s48110). Let $`k_T`$ be the kernel dimension on $`W_{T\cup\{i\}}`$ for triples $`T`$ omitting $`i`$. For $`m=10,\ldots,15`$, respectively, the sum of $`\min(m,k_T)`$ over all ten triples is at least $`47,50,51,54,55,56`$.

[Ledger card](../../ledger/cards/S48171-kernel-projection-triples.md) · [six-binary](SIX-BINARY.md) · [five-inputs](FIVE-INPUTS.md) · [transfer](TRANSFER.md) · [fibers](FIBERS.md) · [mixed](MIXED.md)

<!-- S48171 3e1e22d0eef8eac2 -->

### S48172

**Six input qubits with output dimensions two and 32 have mixed rank sum at least 729**

For every complex isomorphism from six qubits to outputs of dimensions 2 and 32, the sum of the 64 mixed ranks is at least $`3^6=729`$. Ordinary placement of wires attains equality.

[Ledger card](../../ledger/cards/S48172-six-binary-sum.md) · [six-binary](SIX-BINARY.md) · [five-inputs](FIVE-INPUTS.md) · [transfer](TRANSFER.md) · [fibers](FIBERS.md) · [mixed](MIXED.md)

<!-- S48172 7cae86879dd0df89 -->

### S48173

**A limit on full pieces for six inputs with a binary output**

Under the product-column assumption of [S48113](#s48113), $`M`$ columns on six inputs give at most $`64M/729`$ full pieces with output dimensions 2 and 32 in either order. Each piece may use its own complex isomorphism. The bound $`M(2/3)^n`$ also holds for pieces that factor on disjoint groups, each of at most five qubits or of six with this output split, with the grouping allowed to vary among pieces.

[Ledger card](../../ledger/cards/S48173-six-binary-pieces.md) · [six-binary](SIX-BINARY.md) · [five-inputs](FIVE-INPUTS.md) · [transfer](TRANSFER.md) · [fibers](FIBERS.md) · [mixed](MIXED.md)

<!-- S48173 dcea4c7dc6d78335 -->

## Extra wires on a single pencil

### S48174

**A surviving wire forces independent faithful modules on the output pieces**

Suppose a complex tensor with an $`s`$-dimensional wire between $`U,V`$ degenerates to a sum of full rectangles sharing $`U`$ of dimension $`sh`$ and using independent spaces of sizes $`p_i,q_i`$ on $`V,W`$. Here $`p_iq_i=sh`$ and each piece identifies $`U^*`$ with the full matrix space. There is a limit $`H\subseteq\operatorname{End}(U)`$ of conjugates of $`M_s\otimes I_h`$ and faithful unital $`H`$-modules $`D_i`$ of dimensions $`d_i\ge p_i`$, with $`\sum_i d_i\le\dim V`$ for the original $`V`$ and $`H`$-linear surjections $`D_i^{\oplus q_i}\to U`$. For a restriction each $`d_i`$ is a multiple of $`s`$.

[Ledger card](../../ledger/cards/S48174-wire-action.md) · [registers](REGISTERS.md)

<!-- S48174 22ab062c89454eaa -->

### S48175

**A matrix algebra limit requires extra space on a rectangle wider than the wire**

In [S48174](#s48174) we have $`d_i\ge s`$. If $`p_i>s`$, then

~~~math
d_i\ge f(s)=\left\lceil(3+\sqrt{8s(s-1)+1})/2\right\rceil>\sqrt2\,s.
~~~

[Ledger card](../../ledger/cards/S48175-wire-corner.md) · [registers](REGISTERS.md)

<!-- S48175 0715fd006aa16464 -->

### S48176

**Dimension bounds for full pieces sharing the two-slice leg of a pencil with two extra wires**

For a complex $`2\times b\times c`$ tensor $`P`$ set $`S=P\otimes E_{AB}(s)\otimes E_{AC}(r)`$. If $`S`$ restricts to $`N`$ full rectangles sharing $`A`$ with independent $`B,C`$ spaces, each using a basis of the $`2sr`$-dimensional shared space, then $`3N\le b+c`$. For a degeneration using all dimensions, each rectangle has shape $`(s,2r)`$ or $`(2s,r)`$. Even with dimensions discarded on $`B,C`$, the same count bound holds for degenerations when $`\min(b,c)\le9`$, $`sr<150`$, or $`f(s)/s+f(r)/r\ge3`$ with $`f`$ from [S48175](#s48175).

[Ledger card](../../ledger/cards/S48176-wired-pencil-count.md) · [registers](REGISTERS.md)

<!-- S48176 d63bb0843ce624c8 -->

### S48177

**A rank-one idempotent above half the dimension of a product of matrix algebras**

If a unital complex subalgebra $`J\subseteq\bigoplus_a\operatorname{End}(V_a)`$ has no idempotent of total rank one, then $`\dim J\le\frac12\sum_a(\dim V_a)^2`$.

[Ledger card](../../ledger/cards/S48177-idempotent-half.md) · [registers](REGISTERS.md)

<!-- S48177 504b3834981f9caf -->

### S48178

**Rectangles sharing a matrix leg of a pencil with extra wires**

With $`S`$ as in [S48176](#s48176), suppose the full rectangles instead share $`B`$, using independent spaces on $`A,C`$ and an arbitrary isomorphism of the entire $`bs`$-dimensional $`B`$ space in each piece. Then $`3N\le 2r(1+c/b)`$ for any restriction and for any degeneration using all dimensions on $`A,C`$. If $`C`$ is shared instead, $`3N\le 2s(1+b/c)`$.

[Ledger card](../../ledger/cards/S48178-wired-matrix-leg.md) · [registers](REGISTERS.md)

<!-- S48178 a755feea1938a7b3 -->

### S48179

**A single pencil enlarged by arbitrary wires cannot improve the full-piece certificate without a lossy degeneration**

Let $`d(A,B)=d(A,C)=u\ge t=d(B,C)>0`$ at a complex spectral point satisfying the semidirect-sum inequality. For a $`2\times b\times c`$ pencil $`P`$, attach arbitrary matrix wires, absorbing any $`BC`$ wire into $`P`$ first. Restrict to independent full rectangular pieces on any one shared leg as in [S48176](#s48176) and [S48178](#s48178), or degenerate to them with all dimensions retained. Pricing the pieces separately by the semidirect-sum inequality and dividing out the added $`AB,AC`$ wires gives a lower estimate on $`\phi(P)`$ no greater than $`2^u((b+c)/3)^t`$. For $`A`$ shared this ceiling also holds in the dimension-loss cases of [S48176](#s48176).

[Ledger card](../../ledger/cards/S48179-wired-price.md) · [registers](REGISTERS.md) · [pencil](PENCIL.md)

<!-- S48179 8a1d519cbdff3778 -->

## Pauli configurations with entangled columns

### S48180

**A single exterior matrix charges every piece of a rectangular semidirect sum**

Let a tensor of border rank at most $`k`$ degenerate to a sum of $`W_{p,q}`$ with independent first vectors within each piece and disjoint direct summands at the last two legs. For every pair $`P,Q`$ of positive integers, $`\sum n_{pq} K_{P,Q}(p,q)\le k`$, with the charges in equations (2) and (3) of RECTANGLES.md. When $`p\ge P`$ or $`q\ge Q`$ the charge is $`(P+Q-1)\min(1,p/P,q/Q)`$. The first vectors of different pieces can use unrelated bases.

[Ledger card](../../ledger/cards/S48180-exterior-rectangle-charges.md) · [rectangles](RECTANGLES.md) · [small](SMALL.md) · [asymmetric](ASYMMETRIC.md)

<!-- S48180 4efaf3159402e5b5 -->

### S48181

**Full rectangles on eight coordinates require border rank at least ten thirds of their count**

An arbitrary sum of $`N`$ full rectangular pieces with first dimension eight, split at both other legs as in [S48180](#s48180), has border rank at least $`10N/3`$. Both orientations of the two shapes may occur.

[Ledger card](../../ledger/cards/S48181-eight-coordinate-count.md) · [rectangles](RECTANGLES.md) · [small](SMALL.md) · [asymmetric](ASYMMETRIC.md)

<!-- S48181 b754aa441c96f743 -->

### S48182

**Ceilings for the separate prices of arbitrary rectangles on three to ten qubits**

Assume the general rectangular exponent upper bound of Amanov, van den Berg and Zuiddam. For a degeneration as in [S48180](#s48180) on $`b`$ first qubits with $`3\le b\le10`$, and a complex spectral point with $`t=d(B,C)>0`$, $`v=d(A,B)`$, $`u=d(A,C)`$, we have $`(\sum n_{pq}p^{v/t}q^{u/t})^t\le 2^{bc_b}2^{b(1-t)}k^t`$. The eight values of $`10^9 c_b`$ in order are 69463482, 75745710, 80744194, 86371230, 91012570, 94824762, 97641360 and 100087305. At $`t=0`$ the maximum of the individual prices suffices.

[Ledger card](../../ledger/cards/S48182-rectangular-price-table.md) · [rectangles](RECTANGLES.md) · [small](SMALL.md) · [asymmetric](ASYMMETRIC.md)

<!-- S48182 dcbab1728362a16b -->

### S48183

**One or two CCZ states at four T states each cannot beat Liu-Zhou by the separate rectangle prices**

Under the assumption of [S48182](#s48182), prepare one or two CCZ states with four T states per CCZ. Use a Pauli configuration of the resulting block, the uniform stabilizer bound and the semidirect-sum estimate from pricing rectangular pieces separately. The exponent certified per T is at most 0.052097612 for one CCZ and 0.064778423 for two, even allowing all shapes with independent output spaces and all wire prices.

[Ledger card](../../ledger/cards/S48183-CCZ-rectangle-ceilings.md) · [rectangles](RECTANGLES.md) · [small](SMALL.md) · [asymmetric](ASYMMETRIC.md)

<!-- S48183 54985dd70dca56ae -->

## Unitaries with one binary output

### S48184

**A rank inequality for two complementary cuts of a bipartite unitary**

Let $`W:B\otimes C\to Y\otimes X`$ be unitary in dimensions $`bc=ld`$. Let $r$ be its rank with row labels $`(Y,B)`$ and column labels $`(X,C)`$. In normalized Hilbert-Schmidt norm conjugate a traceless orthonormal basis at $B$ tensored with $`I_C`$ by $W$. Write $v$ for the total squared mass acting nontrivially on $X$ and $u$ for the part acting trivially on $Y$. Then $`br/l-1\ge (2/b^2)(v+blu/r)`$.

[Ledger card](../../ledger/cards/S48184-unitary-cut.md) · [Proof](UNITARY.md) · [Check](verify_unitary.py)

<!-- S48184 29a6e663040850de -->

### S48185

**The sum of mixed ranks of a unitary with one binary output is at least three to the n**

For a unitary on $n$ qubits with output dimensions $2$ and $`2^{n-1}`$, write $`r_S`$ for its rank with the binary output and inputs in $S$ against the other legs. Conjugate the three Pauli operators at the binary output back to the inputs. If $m$ is their total squared coefficient mass on Pauli strings of weight at least three in normalized Hilbert-Schmidt norm, then $`\sum_S r_S\ge 3^n(1+m/54)`$. The sum is $`3^n`$ exactly when a single input goes to the binary output by a one-qubit unitary independently of all remaining inputs.

[Ledger card](../../ledger/cards/S48185-unitary-mixed-sum.md) · [Proof](UNITARY.md) · [Check](verify_unitary.py)

<!-- S48185 5e78f92cf5727ea4 -->

### S48186

**The same sharp rank sum for permutations with independent nonzero weights**

For a permutation of the binary strings of length $n$ with arbitrary nonzero complex weights on the columns and output dimensions $2$ and $`2^{n-1}`$, the sum of the mixed ranks of [S48185](#s48185) is at least $`3^n`$. Equality holds exactly when the map factors into independent maps sending a single input to the binary output and the remaining inputs to the other output.

[Ledger card](../../ledger/cards/S48186-weighted-permutation-sum.md) · [Proof](UNITARY.md) · [Check](verify_unitary.py)

<!-- S48186 5df612883f77377f -->

### S48187

**An all-length count for full pieces with unitary or weighted permutation identifications**

In the setting of [S48102](#s48102), suppose that the mapped source columns stay in product form. Allow full pieces on $n$ inputs that factor on disjoint groups, each with one binary output and identified by a unitary or an independently weighted permutation. The grouping, ordering of the outputs and identifications may differ between pieces. Arbitrary invertible basis changes at either output and within each single input are allowed. With $M$ source columns the number of such pieces is at most $`M(2/3)^n`$.

[Ledger card](../../ledger/cards/S48187-unitary-pieces.md) · [Proof](UNITARY.md) · [Check](verify_unitary.py)

<!-- S48187 d9b62f62d04a0418 -->
