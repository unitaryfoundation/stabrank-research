# Which changes of basis could improve the exact T lower bound?

**Draft, 16 December 2026.** The results below constrain two ways of splitting a Pauli configuration. They hold for every number of qubits. The first allows arbitrary maps at the last two registers. The second allows arbitrary maps at the first register. Neither gives a bound on the full spectral value of the unsplit configuration.

For the specific matrix multiplication target in S43146 there is a simple test. On $2P$ input qubits the change of basis must produce average matrix rank at least $2^{27P/32}$ across the prescribed split into $P$ and $P$ qubits. In particular, preserving product vectors there cannot work. Section 2 gives the general result for sums of stabilizer tensors with unrelated bases at the first register.

## 1. Mixed flattenings

Use $A=A_1\otimes\cdots\otimes A_n$ with qubit factors. For $S\subseteq[n]$ write $r_S(T)$ for the flattening rank across
~~~math
                     (B,A_S)\ \mid\ (C,A_{S^c}).
~~~
For an $n$-qubit vector $w$, write $r_S(w)$ for its rank across $S\mid S^c$. Let
~~~math
   \Theta=\sum_{i=1}^m v_i\otimes e_i\otimes e_i
~~~
with product vectors $v_i$, including the Pauli translates of $T^{\otimes n}$ or a subset with repetitions. Suppose that along a sequence of local maps
~~~math
 (L_j\otimes M_j\otimes N_j)\Theta\ \longrightarrow\;
             \boxplus_A Y_i .                                            \tag{1}
~~~
The right side is a sum with independent spaces at $B,C$ and a common $A$. The index $i$ on that side runs over the output pieces, independently of the input indices. The maps need not be bounded. Enlarging $B,C$ and taking arbitrary restrictions there is allowed. For all sufficiently large $j$, simultaneously for all $S$,
~~~math
                 \sum_i r_S(Y_i)\le\sum_{a=1}^m r_S(L_jv_a).             \tag{2}
~~~
Indeed the left matrix is block diagonal. Each input summand after applying the maps has rank at most $r_S(L_jv_a)$ in this flattening. A nonzero minor of the limit stays nonzero eventually. There are only finitely many cuts at a fixed length.

### The matrix multiplication target

Take $n=2P$ and a partition $I,J$ into two $P$-qubit registers. In the specified output coordinates the target of S43146 is
~~~math
       \left(\sum_{b,c}|b,c\rangle_A |b\rangle_B |c\rangle_C\right)
                         \otimes E_{BC}(2^Q).
~~~
For $S=J$ all $2P$ pairs and the $Q$ additional wires cross the cut. If $\log_2 m\le Q+37P/32$, (2) gives
~~~math
             \frac1m\sum_a r_J(L_jv_a)\ge2^{2P+Q}/m\ge 2^{27P/32}.       \tag{3}
~~~
A fixed output change of basis on $A$ is absorbed into $L_j$ before using (3). Thus the restriction on $L_j$ refers to the map **in the target coordinates**. Since the $v_a$ are product states, the operator Schmidt rank of $L_j$ across the same partition must also be at least $2^{27P/32}$. Indeed an expansion into $d$ tensor products gives output rank at most $d$ on each product input.

For $d(J,S)=|J\mathbin{\triangle}S|$, the lower bound before division by $m$ is $2^{2P+Q-d(J,S)}$ at every $S$. Arbitrary independent basis changes on $B,C$ leave these ranks unchanged.

## 2. Stabilizer pieces in arbitrary Clifford bases

Here is a bound that allows different choices of $I,J$ for the pieces. In particular it works with Clifford maps that entangle the qubits of $A$ within each output piece.

**Lemma.** Let $Y$ be a tripartite stabilizer state on $A,B,C$, up to nonzero scaling and changes of basis acting separately on each $A_j$ and jointly within $B$ and within $C$. In its tripartite stabilizer normal form let
~~~math
   k=\#AB\text{ pairs},\quad l=\#AC\text{ pairs},\quad
   h=\#BC\text{ pairs},\quad g=\#\text{GHZ triples}.
~~~
There are disjoint subsets $I,J\subseteq[n]$ of sizes $k,l$ such that **all** the following inequalities hold:
~~~math
          r_S(Y)\ge 2^{h+g+|I\setminus S|+|J\cap S|}.                    \tag{4}
~~~
One placement of the pairs suffices to give a lower bound on every mixed rank. The canonical placement attains the right side simultaneously.

### 2.1. Choosing binary coordinates

Represent Pauli labels by interleaved pairs of bits, with the alternating form pairing the two bits at each site. Let $U$ be any binary subspace of this space on $n$ sites. Suppose its restricted form has rank $2k$ and its radical $R=U\cap U^\perp$ has dimension $z$. There is a projection injective on $U$ retaining both bits of $k$ sites $I$ and one bit at each of $z$ other sites $Z$.

To prove this, first select $z$ coordinates on distinct sites making projection injective on $R$. For a nonzero isotropic space choose a coordinate that occurs. In the kernel of that coordinate delete its site. This loses no dimension, since a nonzero vector supported on just the other bit of that site would pair nontrivially with a vector using the selected bit. The projected kernel is isotropic, as the deleted site contributes zero between any two of its vectors. Induct on the dimension.

In $U$, set these $z$ selected coordinates to zero, obtaining a complement of $R$. Its form is nondegenerate and receives no contribution from the sites $Z$. Let $D$ be a row basis matrix of the complement restricted to the remaining sites, and $J_0$ the permutation matrix interchanging the bits within each remaining pair. Then $\det(DJ_0D^{\mathsf T})\ne0$. In the binary Cauchy–Binet expansion the terms for a $2k$-subset of columns and its image under $J_0$ are equal. The terms cancel in pairs except for subsets consisting of whole sites. Some such subset of $k$ sites gives a nonzero minor. This proves the claim, including $k=0$ with the empty minor. In particular
~~~math
        \dim\{u\in U:\operatorname{supp}u\subseteq S\}
                    \le 2|S\cap I|+|S\cap Z|.                           \tag{5}
~~~

### 2.2. Proof of (4)

Remove the allowed changes of basis, which preserve $r_S$. Compress out local stabilizer factors at $B,C$ using only transformations on their own registers. Leave $A$ in its original qubit coordinates. Then $B$ has $b=k+h+g$ qubits. Take the signed stabilizers acting trivially on $C$ and project their unsigned labels to $A$. This is injective since there are no stabilizers on $B$ alone. Let $U$ be the resulting binary space.

Its dimensions are read off from the [Bravyi–Fattal–Gottesman normal form, Theorem 5](https://arxiv.org/pdf/quant-ph/0504208#page=8) and local factors (S41567). For each $AB$ pair there are two symplectically paired labels. For each GHZ factor and each local factor at $A$ there is one radical dimension. Thus $\dim U=2k+z$ with $z=n-k-l$. The Clifford change on $A$ preserves the restricted alternating form. We use it only to compute these parameters.

The reduced density on $B,A_S$ is proportional to the projector of its supported checks, by tracing the Pauli expansion of the state projector. Each independent check halves its rank. Thus
~~~math
              \log_2 r_S(Y)= b+|S|-\dim U_S ,
~~~
where $U_S$ consists of the vectors of $U$ supported in $S$. Apply (5) and take $J=[n]\setminus(I\cup Z)$ to get (4).

## 3. How much the first map has to do

Write $u=d_\phi(A,C), v=d_\phi(A,B), t=d_\phi(B,C)>0$ for the three wire prices at a spectral point. Define
~~~math
 U_0=2^{u/t},\quad V_0=2^{v/t},\quad K=(U_0+V_0)/3,\quad
 \lambda=\frac{2V_0-U_0}{U_0+V_0}.
~~~
The triangle inequalities give $0\le\lambda\le1$. Note
$1+\lambda=V_0/K$ and $2-\lambda=U_0/K$.
Choose $S$ by including each position independently with probability $1-\lambda$. For a piece as in (4),
~~~math
 \mathbb E_S r_S(Y)\ge 2^{h+g}(1+\lambda)^k(2-\lambda)^l .
~~~
On the other hand $\phi(Y)^{1/t}=2^{h+g/t} V_0^k U_0^l$. Since $k+l+g\le n$,
~~~math
 \phi(Y)^{1/t}\le K_*^n\mathbb E_S r_S(Y),\qquad
 K_*=\max\{K,2^{1/t-1}\}.
~~~
Apply (2). With $R_j=m^{-1}\sum_a\mathbb E_S r_S(L_jv_a)$, this proves the following bound on the **lower estimate obtained by pricing the pieces separately** using [Li's inequality](README.md).
~~~math
 \boxed{\quad
 \frac{\big(\sum_i\phi(Y_i)^{1/t}\big)^t}{m^t 2^{n(1-t)}}
 \le R_j^t\, 2^{n\max\{0,t\log_2 K+t-1\}} .
 \quad}                                                                 \tag{6}
~~~
The denominator is the stabilizer upper estimate for the Pauli lift. The inequality is a necessary condition on a proposed certificate. It does not upper-bound the actual price of the sum in (1).

By [Section 4 of the main note](README.md#4-asymmetric-prices-do-not-improve-the-standard-three-letter-argument), under the indicated rectangular exponent upper bound, the exponent in braces is at most
~~~math
 c_0=a-\tfrac12+\frac1{16a}=0.0656263017\ldots,\qquad a=\log_2(4/3).
~~~
Consequently any certificate of this form with exponent $c>c_0$ needs $R_j\ge 2^{n(c-c_0)/t}$. A sequence with subexponential average ranks cannot yield a strict improvement in the limiting exponent. This applies in particular to product-preserving first maps, or such maps followed by one common Clifford that can be undone on the outputs while preserving the hypothesis of Section 2. At $t=0$ the corresponding separate-piece estimate is a maximum. It is at most $2^n$ since $u,v\le1$.

For distinct Pauli labels with $m\ge 2^n$, using the exact worst-case stabilizer denominator saves at most one bit in the logarithm by [Section 2](README.md#2-sharpness-of-the-stabilizer-bound-in-exponential-rate). For $m<2^n$ even the full numerator divided by that denominator is at most two. The bound (6) itself holds for arbitrary multiplicities with the displayed denominator.

### Sharpness for a symmetric split

When $u=v$, $\lambda=1/2$. For each piece with $k+l=n$, $h=g=0$, (4) gives $\sum_S r_S(Y)\ge3^n$ with equality for the standard pair placement. On $M_3^{\otimes n}$ an input with $m=3^n$ and product-preserving first map can therefore produce at most $2^n$ such pieces. Taking the usual two oriented stars in each length-three cycle attains this count.

## 4. Arbitrary first maps and monomial maps in Fourier bases

We can remove the restriction on the first map in a different setting. On $B,C$, restrict to selecting distinct basis elements, scaling and permuting them **in the following coordinates**. Allow the first map and all scalings to vary along the sequence in (1). By passing to a subsequence we can take all index selections fixed. No linear combinations of rows or columns are allowed in this section.

Use any product of $n$ paths or cycles, and optionally an additional factor $E_{BC}(m_0)$. A cycle is
~~~math
 M_q=\sum_{b\in\mathbb Z_q,\ a\in\{0,1\}} e_a\otimes e_b\otimes e_{b+a},\qquad q\ge3.
~~~
In Fourier bases it is the diagonal configuration of the $`q`$th roots. In particular $q=4$ gives the full Pauli orbit and $q=3$ gives the three-letter pencil up to local changes of basis. A path uses $0\le b<h$ and ordinary addition at the last leg. Transposed paths are also allowed. Write $b_\mu,c_\mu$ for the numbers of rows and columns of factor $\mu$. Each one-factor support is a bipartite graph with degree at most two and no four-cycle. Its binary edge labels are distinct at each vertex.

Suppose in these coordinates the limit consists of disjoint rectangular blocks. This means disjoint row sets $R_i$ and disjoint column sets $C_i$, with every entry of $R_i\times C_i$ nonzero and all off-block entries zero. Require the first vectors in each block to be linearly independent. Put $p_i=|R_i|$, $q_i=|C_i|$. A **full** block has $p_iq_i=2^n$. The different blocks need not be identified the same way on $A$. Define
~~~math
 \alpha=(2V_0-U_0)/3,\qquad\beta=(2U_0-V_0)/3.
~~~
Thus $\alpha,\beta\ge0$, $\alpha+\beta=K$, $2\alpha+\beta=V_0$ and $\alpha+2\beta=U_0$.

**Proposition.** For full blocks, with arbitrary first maps, the separate-piece prices satisfy
~~~math
 \boxed{\quad
 \sum_i p_i^{v/t} q_i^{u/t}
      \le m_0\prod_{\mu=1}^n(\alpha b_\mu+\beta c_\mu).
 \quad}                                                                 \tag{7}
~~~
A cycle of length $`q`$ costs $qK$ and a path of length $h$ costs $U_0+(h-1)K$. This gives the same linear prices as the [two-pencil inequality](PRODUCTS.md), here for all numbers of factors under the monomial restriction. For cycles $m=m_0\prod b_\mu$ and (7) gives $\sum_i\phi(Y_i)^{1/t}\le m K^n$. It implies (6) with $R_j=1$ even when the first map creates arbitrarily large Schmidt ranks.

### 4.1. Cells in a product of paths and cycles

A block is in a single copy of the shared label. At a given site the row and column projections form a complete bipartite graph. Thus one side is constant and the other has at most two choices. Since the block is full, one side has exactly two choices at each site, and all these choices occur independently within the block. Write $I_i$ for the sites with varying rows and $J_i$ for the sites with varying columns. The labels of the entries are the entire binary cube. Rows correspond bijectively to the labels on $I_i$, columns to those on $J_i$.

For any $T\subseteq[n]$, count cells indexed by the shared label, the row coordinates on $T$ and the column coordinates off $T$. Block $i$ meets
~~~math
                      2^{|I_i\cap T|+|J_i\setminus T|}
~~~
cells. We claim **no cell is met by two different blocks**.

Write $`w_j(a)=\|L_j e_a\|`$ for a binary word $a$. These numbers are eventually positive if there is a full block. Write $x_j(b),y_j(c)>0$ for the magnitudes of the row and column scalings, including the shared label in the indices. Within any full block,
~~~math
                     x_j(b)y_j(c)w_j(a)\asymp1,
~~~
where the ratios are bounded above and below by positive constants independent of $j$. Consequently $f_j(a)=\log w_j(a)$ is, up to $O(1)$, a sum of a function on $I_i$ and a function on $J_i$. For blocks with row sets of sites $I,I'$ this also gives additivity up to $O(1)$ across $I\cap I'$ and its complement. Indeed, in the unique multilinear expansion in the bits of $a$, coefficients of monomials meeting both sides of either split are bounded by inclusion-exclusion. Every monomial crossing the intersection split crosses at least one of the original splits.

Suppose the two blocks meet a cell. Choose entries $(b,c),(b',c')$ from the two blocks in this cell, site by site as follows.

- Where both rows vary and the columns are fixed by the cell, the two columns coincide. Choose identical rows from their two neighbors. Where both rows vary and the rows are fixed by the cell, use the prescribed rows.
- Where both columns vary and the rows are fixed by the cell, choose identical columns. Where both columns vary and the columns are fixed by the cell, use the prescribed columns.
- Where the orientations differ, one endpoint of the edge is specified by the cell. Of the two remaining endpoints, one is constant in its own block. Choose the variable one equal to it. This is allowed because all neighbors occur on the varying side.

In the two crossed entries $(b,c'),(b',c)$ the original labels $a,d$ thus exchange exactly their $I\cap I'$ parts, allowing exchanges of identical bits. Both entries are supported in the source. For their labels $a',d'$ additivity gives
~~~math
                       w_j(a') w_j(d')\asymp w_j(a) w_j(d).
~~~
Row and column scalings cancel in the ratio of the corresponding products. The two crossed entries cannot both converge to zero, a contradiction.

For every $T$ we can therefore sum the cell counts to obtain
~~~math
 \sum_i2^{|I_i\cap T|+|J_i\setminus T|}
     \le m_0\prod_{\mu\in T} b_\mu \prod_{\mu\notin T}c_\mu.             \tag{8}
~~~
Multiply by $\alpha^{|T|}\beta^{n-|T|}$ and sum over all $T$. The term for block $i$ is $(2\alpha+\beta)^{|I_i|}(\alpha+2\beta)^{|J_i|}=p_i^{v/t} q_i^{u/t}$. This proves (7).

At $u=v$, (7) bounds the full-block count on cycles by $m(2/3)^n$. It rules out the count in (3) for the full four-letter product with this choice of maps, even if every output block has its own invertible identification at $A$.

## 5. Partial rectangles

Keep the monomial restriction on rows and columns. Drop the assumption that $p_i q_i=2^n$. Instead suppose
~~~math
 \|L_j e_a\|\asymp d_j\prod_{\mu=1}^n f_{j,\mu}(a_\mu)                 \tag{9}
~~~
with positive factors for all words. For example this allows a fixed invertible first map, or a varying invertible product of local maps. For cycles we then have
~~~math
       \sum_i p_i^{v/t} q_i^{u/t}\le m\max(1,K)^n .                      \tag{10}
~~~
In particular one again gets (6) with $R_j=1$.

For two entries in a common cell, the crossed entries are supported and have the same unordered pair of labels at each site. By (9) the products of the resulting norms are comparable. As before the cell cannot meet two distinct blocks. Within a block the number of cells is $|\pi_T R_i|\cdot|\pi_{T^c} C_i|$, where $\pi$ denotes coordinate projection. The varying coordinates of the two sets are disjoint and each is binary there.

Include each coordinate of $T$ independently with probability $\lambda=\alpha/K$. For any nonempty binary set $E$,
~~~math
                \mathbb E|\pi_T E|\ge |E|^{\log_2(1+\lambda)}.
~~~
Indeed put $\gamma=\log_2(1+\lambda)$ and use induction on the number of coordinates. If the first bit has two nonempty fibers of sizes $r\ge s$, the expected size when omitted is at least $r^\gamma$, and when retained at least $r^\gamma+s^\gamma$. Their weighted sum $r^\gamma+\lambda s^\gamma$ is at least $(r+s)^\gamma$, since $((1+x)^\gamma-1)/x^\gamma$ is nondecreasing on $(0,1]$ with endpoint $\lambda$. An empty fiber or no coordinates gives the claim directly.

The two projections in each block are independent, so the expected cell count is at least
~~~math
 p_i^{\log_2(1+\lambda)}q_i^{\log_2(2-\lambda)}
           = p_i^{v/t}q_i^{u/t} K^{-\log_2(p_i q_i)}.
~~~
At most $m$ cells are available on cycles for every $T$. Using $1\le p_i q_i\le 2^n$ proves (10).

### Scope and checks

Equations (4), (7) and (10) use different hypotheses. General degenerations with arbitrary changes of basis on all three registers are still open. Even a tight bound for these separate-piece estimates need not determine the spectral value of the source.

The adjacent verifier enumerates all binary spaces through four sites. It selects projections and independently counts vectors supported on every subset. At four sites it tests 417,199 spaces and 6,675,184 cuts. For products of up to three copies of $M_4$ it checks every pair of full rectangles up to translation of the first center and every subset $T$. In every overlap it searches for two entries whose crossed labels preserve the unordered pair of label substrings on each of the four orientation classes. These finite tests are not needed for the proofs.
