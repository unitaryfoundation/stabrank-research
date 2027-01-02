# Pauli configurations through three qubits

Take $`b\in\{1,2,3\}`$, $k\le4^b$, $A=(\mathbb C^2)^{\otimes b}$ and
~~~math
           T=\sum_{g=1}^k v_g\otimes e_g\otimes e_g
~~~
with each $v_g$ a product of $b$ qubit vectors. In particular this allows **any subset of the Pauli images** of the magic state power. Suppose the configuration degenerates to a sum of pieces
~~~math
     W_{p,q}=\sum_{i=1}^p\sum_{j=1}^q a_{ij}\otimes b_i\otimes c_j.
~~~
Within each piece the $a_{ij}$ are independent in $A$. The families at $B$ and $C$ are independent across all pieces. The first space is shared, with an arbitrary identification for each piece. Write $n_{pq}$ for the counts. A shared $BC$ index of size $r$ on one piece counts as $r$ copies. We allow $pq<2^b$, and even the sum of the first supports may be proper.

**Finite theorem.** For $s\ge5/4$,
~~~math
       \sum_{p,q} n_{pq}\left(\frac{pq}{2^b}\right)^s
                  \le (2/3)^b k.                                     \tag{1}
~~~
This bound is unconditional. The product of the three-letter degeneration in [Section 6](README.md#6-a-finite-obstruction-at-the-three-letter-pencil) attains equality.

**Consequence for unequal prices.** Write $v=d(A,B)$, $u=d(A,C)$ and $t=d(B,C)$. Under the [rectangular upper bound of Amanov, van den Berg and Zuiddam, Theorem 1.2](https://arxiv.org/abs/2610.30054), the exponent obtained by pricing these pieces separately with the semidirect-sum inequality and using the uniform stabilizer bound is at most
~~~math
  c=a-\tfrac12+\frac1{16a}=0.0656263017\ldots,\qquad a=\log_2(4/3).
~~~
Precisely, for $t>0$ we prove
~~~math
 \left(\sum_{p,q} n_{pq}\,p^{v/t}q^{u/t}\right)^t
       \le 2^{bc}\,2^{b(1-t)} k^t .                                  \tag{2}
~~~
When $t=0$, use $\max p^v q^u\le2^b$. At the symmetric Liu–Zhou prices $v=u=\frac12+\frac1{8a}$ and $t=1-\frac1{16a^2}$, (1) suffices since $u/t=1/(2-1/(2a))>5/4$ by $a<5/12$. The [asymmetric proof](ASYMMETRIC.md) covers all prices at once.

The inequality limits the lower estimate obtained by this split. It gives no upper bound on the spectral value of the resulting sum. It also leaves open larger blocks, unbounded label replication and asymptotic restrictions.

## 1. Ordinary and exterior flattenings

The two ordinary flattenings give
~~~math
                  \sum n_{pq}p\le k,\qquad \sum n_{pq}q\le k.         \tag{3}
~~~
For a projection $A\to E$ of dimension $`d`$, write $w$ for the image of an input vector. The Koszul matrix for a simple term $w\otimes b\otimes c$ sends $\beta\otimes z$ to $\beta(b)c\otimes(w\wedge z)$, from $B^*\otimes\Lambda^l E$ to $C\otimes\Lambda^{l+1}E$. Its rank is at most $\binom{d-1}l$. Hence the target rank divided by this number is at most $k$. The ranks add over pieces and one generic projection works for all of them. Indeed a nonzero minor for any one piece gives a nonempty open condition, and the finitely many conditions hold simultaneously over $\mathbb C$.

Here is an elementary way to check the ranks we need. For a single $W_{p,q}$ take $d=p+q-1$, $l=q-1$, indices starting at zero and project $a_{ij}$ to $e_{i+j}$. The matrix is square and invertible. In the kernel one has $\sum_i e_{i+j}\wedge Y_i=0$ for $0\le j<q$. Evaluate at $q$ covectors $(1,z,\dots,z^{d-1})$ with distinct parameters $z_1,\ldots,z_q$. The $q$ equations are a Vandermonde system in the quantities
~~~math
          (-1)^{h-1}\sum_i z_h^i Y_i(z_1,\dots,\widehat z_h,\dots,z_q).
~~~
All vanish. Vary $z_h$ with the others fixed. Each coefficient vanishes, and the evaluation covectors span $E^*$, giving $Y_i=0$. Dividing the rank $p\binom{d}l$ by $\binom{d-1}l$ gives $p+q-1$.

**A consequence for CONF (S43146).** When all pieces have the same square shape $p=q=2^P$ and there are $2^Q$ pieces, $k\ge(2^{P+1}-1)2^Q$. This is the [Landsberg–Ottaviani bound, Corollary 1.2](https://arxiv.org/pdf/1112.6007#page=2) in this case, with the projection argument allowing independent identifications. For $1\le P\le6$ we have $(2^{P+1}-1)^{32}>2^{37P}$. Thus the proposed condition $32\log_2 k\le32Q+37P$ cannot hold through **twelve qubits**. The comparison reverses at $P=7$.

For $b=1$, the average of (3) proves (1). For $b=2$ take $d=3,l=1$. The normalized Koszul rank is at least $1$ on the singleton, $3$ on $(2,2)$ by the square calculation, and $3/2$ on every other shape. The combination of three quarters of the average in (3) and one quarter of this bound dominates $\frac94(pq/4)^{5/4}$ on each shape.

For $b=3$ take $d=5,l=1$. The following are **unnormalized** lower bounds, so their sums cost at most $4k$ each. The two columns exchange $B$ and $C$.

| Shape with $p\le q$ | Forward | Reversed |
| --- | ---: | ---: |
| $1,1$ | 4 | 4 |
| $1,q$ with $2\le q\le 8$ | 5 | $10-\binom{\max(5-q,0)}2$ |
| $2,q$ with $2\le q\le 4$ | 10 | $5q$ |

For $(1,q)$ use the intersection of the kernels of wedging by $q$ generic vectors, and in reverse the span of their products with $E$. For $(2,q)$ and its reverse use the invertible matrix for $(4,2)$ above. Keep the required number of its four input indices, and if there are extra output indices set their projected coefficients to zero. We will also need a bound that uses the product structure of the source columns.

## 2. A quadratic form that survives degeneration

Here $b=3$. On eight coordinates the space of quadratic forms has dimension 36. Restricting to product vectors leaves at most $3^3=27$ coefficients, since the polynomial has degree two on each of three pairs. Thus at least nine independent quadrics vanish on all the first columns. This property persists after any linear change of coordinates. Even for a singular map, the span of the squares of its output columns still has dimension at most 27.

Take a sequence of restrictions converging to the target. At every stage choose a nine-dimensional space of vanishing quadrics. By compactness of the Grassmannian, pass to a subsequence with a limiting space $I$. Every $Q\in I$ is a limit of vanishing $Q_j$ along this subsequence. One may take the orthogonal projections of $Q$ onto the successive spaces.

Let $N=2^{\dim A}=256$. On the exterior algebra of $A$ form the matrix
~~~math
      G_Q(x)=x\wedge(\cdot)+\iota_{Q(x,\cdot)},
~~~
where $Q(x,y)$ is the symmetric polarization with $Q(x,x)=Q(x)$ and $\iota$ denotes contraction. This is linear in $x$ and satisfies $G_Q(x)^2=Q(x)I_N$. In particular its rank is at most $N/2$ on every zero of $Q$, with no nonsingularity assumption.

Replace the first vector of each term of a tensor by $G_Q$ applied to that vector, obtaining a matrix from $B^*\otimes\Lambda A$ to $C\otimes\Lambda A$. On the approximating restrictions with forms $Q_j$ the rank is at most $kN/2$. By continuity of entries and closedness of the rank bound, the target has rank at most $kN/2$ **for every $Q\in I$**.

For any full piece, the $a_{ij}$ identify $A$ with the space of $p\times q$ matrices. At most $\binom p2\binom q2$ independent quadrics vanish on all rank-one matrices. Indeed the restriction has dimension $\binom{p+1}2\binom{q+1}2$ by the independent products of the row and column monomials. For $pq=8$ the kernel has dimension at most six. Since $\dim I=9$, we can choose a single $Q\in I$ nonzero at some rank-one vector of **each** full piece. This excludes a finite union of proper subspaces.

## 3. Ranks of the quadratic matrices

Normalize ranks by $N/2$. The following table gives lower bounds. The two orientations give the same bounds.

| Shape | Normalized rank at least |
| --- | ---: |
| $(1,q)$ for $q<8$ | $2(1-2^{-q})$ |
| $(1,8)$ | $2$ |
| $(2,2)$ | $5/2$ |
| $(2,3)$ | $25/8$ |
| $(2,4)$ | $15/4$ |

Here are the details of the reduction to small matrices. Replacing all vectors $x$ by $Sx$ for an invertible $S$ changes $G_Q(Sx)$ by conjugation with $\Lambda S$ to $G_{Q\circ S}(x)$. We can use a different basis to **compute the rank** of each block. On a full block choose row and column bases so that $Q(a_{11})\ne0$, then rescale to make this value one. Scale all other rows and all other columns by a parameter going to zero. These scalings act as invertible operations on the two sides of the block for nonzero parameter. Conjugating as above and passing to the limit gives the lower bound from $Q_0=x_{11}^2$. On a smaller block one can simply use the zero form, by uniformly scaling all vectors and conjugating. The elementary wedge matrices on the selected $pq$ generators then repeat $2^{8-pq}$ times.

For the single-row case with zero form the common wedge kernel consists of monomials containing all $q$ generators. In reverse the image consists of monomials containing at least one of them. The pivot $G_{Q_0}(a_{11})$ is invertible on a full block. For the two small rectangles $(2,2),(2,3)$ the exterior matrices have ranks at least 20 and 100 on 4 and 6 generators respectively. The adjacent verifier constructs them on the subset basis and exhibits these ranks by elimination modulo two. A nonzero minor modulo two is nonzero over $\mathbb C$.

For $(2,4)$ write the block matrix in four rows and two columns, with the invertible pivot in the upper left. All entries except the pivot are wedge operators. Clear the first column and first row. Each of the three remaining entries is the original wedge by its generator minus a product of the two margin operators and the inverse pivot. Conjugate by the exterior action that multiplies the three interior generators by $R$. This multiplies the original wedges by $R$ and leaves the correction terms fixed. Divide the remaining column by $R$ and take $R\to\infty$. Its limiting rank is $7N/8$ by the single-row calculation with three generators, in the column orientation. The reverse case uses the row orientation. Adding the pivot gives $N+7N/8$, hence normalized rank $15/4$. The verifier also checks both pivot matrices directly.

In particular the potential exception of 18 full pieces with four skew and fourteen middle shapes would require $k\ge4\cdot2+14\cdot15/4=60.5$. For $k=60$ the matrix would have rank at most 7,680 and at least 7,744.

## 4. Integer counts

For a short verification of (1), let $F_{pq}=(p+q)/2$ and let $J_{pq}$ be the bound just proved. One may relax the two entries $5/2,25/8$ to $19/8,93/32$ respectively. Charge $(7F_{pq}+6J_{pq})/13$ per piece. These charges sum to at most $k$. Each full piece costs $87/26$. For $d=pq$ an upper bound on $(27/8)(d/8)^{5/4}$ in thousandths is the $`d`$th entry of
~~~math
                (251,597,991,1420,1876,2356,2857,3375).
~~~
Each partial charge exceeds its rounded bound by at least $1/5$. At most 19 full pieces fit. Their total shortfall is at most $19(27/8-87/26)<3/5$. Only zero, one or two partial pieces need be considered.

Enumerate the two full counts $x,y$ with $x+y\le19$ and an unordered list of up to two partial shapes from the nine unoriented possibilities. Compare the sum of the rounded bounds to the ceiling of the larger of the two sums of $F_{pq}$ and $J_{pq}$. Among 11,550 cases only $x=4,y=13$ with no partial shapes can fail, at $k=57$. Here the two ordinary flattenings must both be 57. The skew counts in the two orientations are $1,3$, and the middle counts are $10,3$, up to simultaneous reversal, by solving the two dimension equations. One of the five-dimensional Koszul ranks is then at least $255>4\cdot57$, a contradiction. This proves (1).

Run from the repository root.

~~~sh
python3 -u scripts/run_capped.py --gib 1 --floor 10 attacks/auto-S46744-shared-label/verify_small.py
python3 -u scripts/run_capped.py --gib 1 --floor 10 attacks/auto-S46744-shared-label/verify_asymmetric.py
~~~
