# Adding matrix wires to a pencil

**Question.** Can one improve the exact T lower bound by tensoring a single matrix pencil with extra wires, splitting the result into rectangular pieces and applying the semidirect-sum inequality?

We rule out two versions of this proposal, at all wire sizes. The first allows arbitrary restrictions. The second allows degenerations that keep all three dimensions. The shared leg may be any of the three. For the usual choice of shared leg we also get bounds when a degeneration discards dimensions. They exclude a gain whenever the smaller of the two original matrix dimensions is at most nine, or the product of the two added wire dimensions is less than 150.

These finite statements bound the contribution obtained by pricing pieces separately. In particular, the [strict pencil inequality](PENCIL.md) and an improvement over the exact lower exponent $0.0656263017\ldots$ remain open.

## 1. Setup and result

Let $P$ be any complex tensor of format $2\times b\times c$. Write $E_{UV}(d)$ for the two-party tensor $\sum_{i=1}^d e_i\otimes e_i$ on legs $U,V$. Consider
~~~math
 S=P\otimes E_{AB}(s)\otimes E_{AC}(r)
 \quad\text{of format}\quad (2sr,bs,cr).                              \tag{1}
~~~
A further wire on $BC$ is already covered by replacing $P$ by its product with that wire and scaling $b,c$ accordingly.

A **full piece** on a designated shared leg $U$ of dimension $D$ is
~~~math
 W_{p,q}=\sum_{i=1}^p\sum_{j=1}^q a_{ij}\otimes b_i\otimes c_j,
 \qquad pq=D,
~~~
in leg order $U,V,W$, with all three families bases. We study sums of $N$ such pieces with the same $U$ and independent spaces on both other legs. Each piece can use a different basis of $U$, including when its shape coincides with another. By a restriction we mean three linear maps. A degeneration allows a limit of such restrictions.

**Theorem.** Suppose (1) restricts to such a sum, allowing dimensions to drop on the two unshared legs. The conclusions also hold for a degeneration if the target uses all dimensions on those legs.

| Shared leg | Dimensions of the piece | Necessary inequality |
| --- | --- | --- |
| $A$ | $p_i$ on $B$, $q_i$ on $C$ | $3N\le b+c$ |
| $B$ | $p_i$ on $A$, $q_i$ on $C$ | $3N\le 2r(1+c/b)$ |
| $C$ | $p_i$ on $A$, $q_i$ on $B$ | $3N\le 2s(1+b/c)$ |

With $A$ shared and no dimension loss, **every** pair $(p_i,q_i)$ is either $(s,2r)$ or $(2s,r)$. Consequently the two counts are $(2c-b)/3$ and $(2b-c)/3$. These are the elementary wire shapes obtained by splitting the pencil before attaching the two extra wires.

**Why this matters.** Take a spectral point with wire prices $d(A,B)=d(A,C)=u\ge t=d(B,C)>0$. The [pencil test](PENCIL.md) would give a better lower bound if we could find a counterexample to
~~~math
                  \phi(P)\le 2^u\big((b+c)/3\big)^t .                 \tag{2}
~~~
It suffices to do this at the Liu–Zhou point. We show that the lower bound obtained by pricing the output pieces separately cannot do so. The dimension theorem uses no spectral input.

For $A$ shared the [semidirect-sum inequality](README.md) gives the lower estimate $N^t(2sr)^u$ on $\phi(S)$. Divide by $(sr)^u$ and use the first row. For $B$ shared the estimate raised to $1/u$ is $\sum_i p_i q_i^\alpha$, with $\alpha=t/u\le1$. Jensen and $\sum_i p_i\le2sr$ give
~~~math
 \sum_i p_iq_i^\alpha
 \le(2sr)^{1-\alpha}(bsN)^\alpha
 \le2sr\left(\frac{b+c}3\right)^\alpha .                             \tag{3}
~~~
Use $p_iq_i=bs$ and the second row. This proves the same ceiling. Exchanging $B,C$ gives the last case. The argument concerns this particular lower estimate. The price of the whole sum could be higher.

## 2. How much space each block needs

Consider any source with a wire of size $s$ on the shared leg $U$ and one other leg $V$. Write $\dim U=sh$, $\dim V=m$. In suitable coordinates the algebra $M_s(\mathbb C)\otimes I_h$ acts on $U$. Acting there with a matrix on the wire is the same as acting on $V$ with its transpose.

Suppose the target has pieces of shapes $p_i\times q_i$ on $V,W$, with $p_iq_i=sh$. Along any sequence of restrictions converging to the target the maps $L_j$ on $U$ must eventually be invertible, since the target has full flattening rank on $U$. Let
~~~math
            H_j=L_j(M_s(\mathbb C)\otimes I_h)L_j^{-1}.
~~~
Pass to a subsequence on which these subspaces converge. Their limit $H$ is a unital algebra of dimension $s^2$. To see this, take limits of orthonormal bases of the matrix spaces. Sums and products of convergent sequences converge, and limits of elements in $H_j$ belong to $H$.

**Space bound.** There are faithful unital $H$-modules $D_i$ of dimensions $d_i$ such that
~~~math
 \sum_i d_i\le m,\qquad d_i\ge p_i,\qquad
                    D_i\otimes W_i^\vee\twoheadrightarrow U.             \tag{4}
~~~
The surjections are $H$-linear and $W_i$ is the $q_i$-dimensional space on the last leg of piece $i$.

Indeed, carry out the maps on $U,W$ but omit the map on $V$. The image of the $V$ flattening in the new $U\otimes W$ is invariant under $H_j$ and has dimension at most $m$. Take a further subsequence of constant dimension whose images converge. The limit is invariant under $H$ and contains the target flattening image, since a map on $V$ can only take linear combinations of its columns. Let $F_i\subset U\otimes W_i$ be the span of the $p_i$ target columns of piece $i$. Set $D_i=H F_i$. These spaces are independent because they use disjoint $W_i$. Evaluation on $W_i^\vee$ already maps $F_i\otimes W_i^\vee$ onto $U$ by the basis assumption. This proves (4), including faithfulness.

**Restrictions.** For a single restriction $H$ is a copy of $M_s$. Thus $d_i$ is a multiple of $s$, since the diagonal matrix units cut the module into $s$ isomorphic subspaces. We can now prove the entire restriction part of the theorem.

* With $A$ shared, use (4) twice. There are $d_i\ge p_i$ and $e_i\ge q_i$, multiples of $s,r$ respectively, with sums at most $bs,cr$. Since $p_i q_i=2sr$, the positive integers $d_i/s,e_i/r$ have product at least two. Their sum is at least three. Summing over $i$ proves the first row.
* With $B$ shared, apply (4) to the $AB$ wire. We have $\sum_i d_i\le2sr$ and $\sum_i q_i\le cr$. Set $x=p_i/s$, so $q_i=b/x$. For $x>0$ one has $\lceil x\rceil+2/x\ge3$ by splitting at $1,2$. Therefore $d_i/s+2q_i/b\ge3$. Summing proves the second row. The last row follows by symmetry.

## 3. The matrix algebra in a degeneration

A limiting algebra need not have the matrix units of $M_s$. Here is the substitute. Put
~~~math
             f(s)=\left\lceil\frac{3+\sqrt{8s(s-1)+1}}{2}\right\rceil .
~~~
For every $i$ in (4),
~~~math
          d_i\ge s,\qquad p_i>s\quad\Longrightarrow\quad
                      d_i\ge f(s)>\sqrt2 s.                          \tag{5}
~~~
The first inequality follows by faithfulness and dimension. We prove the second.

### 3.1. Ranks of idempotents

For $x\in H$ its characteristic polynomial on $U$ is the $h$-th power of a monic polynomial $a_x$ of degree $s$, and $a_x(x)=0$. Moreover,
~~~math
 \operatorname{tr}_{H}(y\mapsto xyx)=\left(\operatorname{tr}_U(x)/h\right)^2 .
~~~
All three facts hold for each $H_j$ by the matrix representation and Cayley–Hamilton. They pass to the limit. In fact the coefficients of the monic root are continuous functions obtained successively by comparing coefficients of the power. The trace identity can be passed to the limit in converging orthonormal bases.

In particular, an idempotent $e$ has rank $hk$ on $U$ for some integer $k$ and $\dim eHe=k^2$, since $y\mapsto eye$ is a projection. Split the identity of $H$ into orthogonal nonzero idempotents $e$ that cannot be split further, by splitting any nontrivial idempotent in a corner. The corresponding $k$ sum to $s$.

For one such $e$ every element in $eHe$ has only one eigenvalue on $eU$. Otherwise a polynomial spectral projection splits $e$. Thus the subspace of trace-zero elements consists of nilpotents and has dimension $k^2-1$. It is closed under products. Indeed the trace of a product of two of them vanishes by polarizing the trace of the square. For each such $x$, apply the polynomial identity above to $x+I-e$. Its monic root is $z^k(z-1)^{s-k}$. Restricting to $eU$ proves $x^k=0$.

### 3.2. Counting entries above the diagonal

A matrix algebra consisting of nilpotents is simultaneously strictly upper triangular in some basis. For completeness, take a member $T$ of smallest positive rank, if one exists. For every member $X$, $TXT=0$ since otherwise its rank would equal that of $T$, making $TX$ surjective on the image of $T$, contrary to nilpotence. The span of the image of $T$ and all its translates under the algebra is invariant, nonzero and contained in the kernel of $T$. Induct on that subspace and the quotient.

In dimension $m_0$, a space of strictly upper triangular matrices in which every $X$ satisfies $X^k=0$ has dimension at most the number of pairs in different parts of a balanced partition of $m_0$ objects into $k$ parts. Here is a direct argument. Conjugate by a diagonal matrix with entries $\epsilon^{2^j}$ for $j=1,\dots,m_0$. Its weights on the strictly upper entries are distinct. Row reduction in order of increasing weight, followed by rescaling each pivot to one, gives a limiting space spanned by matrix units. It still satisfies $X^k=0$. Draw one directed edge per unit. The sum of the units shows that there is no directed path of length $k$. Group vertices by the length of the longest path ending there. Edges join different groups. Balancing the group sizes maximizes the count.

Apply this to the trace-zero space in $eHe$ acting on $eD_i$, where $m_0=\dim eD_i$. The action is faithful. By (4) we have $m_0 q_i\ge hk$, so $p_i>s$ implies $m_0>k$. If $m_0\le2k$, each balanced part has one or two entries and we obtain
~~~math
       k^2-1\le\frac{m_0^2-3m_0+2k}{2},\qquad m_0\ge f(k).
~~~
The latter conclusion also holds for $m_0>2k$ because $f(k)\le2k$. Finally the unrounded expression for $f(k)$ lies strictly between $\sqrt2 k+1/2$ and $\sqrt2 k+1$ for all integers $k\ge1$, by squaring. A single corner gives (5) directly. For two or more corners the lower bounds sum to more than $\sqrt2 s+1$, proving (5) as well.

## 4. The pencil leg shared

Now apply (4) and (5) to both wires. On each piece write $x=p_i/s$ and $y=q_i/r$, so $xy=2$. If no dimensions drop then $d_i=p_i$ and $e_i=q_i$ on every piece, since the sums of the original dimensions are already saturated. Both $x,y$ are at least one. If both exceeded one, (5) would give $xy>2$. This proves the two-shape conclusion in Section 1.

**Allowing dimension loss.** Whenever $x\le1$ or $y\le1$, we have $x+y\ge3$. Otherwise the piece uses at least
~~~math
           \max(x,f(s)/s)+\max(y,f(r)/r)                              \tag{6}
~~~
in the sum of the two normalized dimensions. Thus $3N\le b+c$ still follows if
~~~math
             f(s)/s+f(r)/r\ge3.
~~~
For example, $f(s)/s\ge1.6$ for $1\le s\le6$ or $s=8$, so in these cases $r$ can be arbitrary. For $1\le s\le14$ we have $f(s)/s\ge1.5$. These facts and symmetry exclude all $sr<150$. Indeed if $s\le r$, $sr<150$ and $r\ge15$, the only additional cases are $s=7$ with $r\le21$ and $s=9$ with $r\le16$. Substitution verifies them. The sum test falls short at $s=10,r=15$, where $p=15,q=20$ give $15/10+22/15<3$ in (6). This is a gap in the estimate only.

We can also bound the pencil size independently of the wires. If $3N>b+c$, let $m_0$ count the pieces with both $x,y>1$. The integer deficit satisfies
~~~math
           1\le3N-b-c < (3-2\sqrt2)m_0 .
~~~
Thus $m_0\ge6$. Each of those pieces takes more than $\sqrt2$ on each side, and every other piece takes at least one. If $\min(b,c)\le9$, this forces $N=m_0=6$. Both $b,c$ must then be at least nine, contrary to $3N>b+c$. This proves the stated cutoff. In particular it covers the four-entry polynomial multiplication tensor and the three- and four-letter cycles, with arbitrary $s,r$.

## 5. A matrix leg shared

We give the proof for $B$. In this section the target uses all dimensions. Thus $p_iq_i=bs$, $\sum_i p_i=2sr$, $\sum_i q_i=cr$. In case $b\ge2c$, Cauchy–Schwarz gives
~~~math
        N\le r\sqrt{2c/b}\le 2r(1+c/b)/3.
~~~
Suppose henceforth that $b<2c$.

Apply (4) and (5) on $B$ to the $AB$ wire. We have $d_i=p_i$. Either some $p_i=s$ or every $p_i>\sqrt2 s$. In the first case $H$ acts faithfully on a space of dimension $s$ and has dimension $s^2$, so is a full matrix algebra. All $p_j$ are then multiples of $s$ and the argument for restrictions finishes the proof. We exclude the second case using the other wire.

### 5.1. A dimension bound for algebras

Let $J$ be a unital subalgebra of $\bigoplus_a\operatorname{End}(V_a)$. If no idempotent in $J$ has total rank one, then
~~~math
                         \dim J\le \tfrac12\sum_a(\dim V_a)^2.        \tag{7}
~~~
To prove it, split the identity into orthogonal idempotents that cannot be split further. If $e$ has ranks $m_a$ on the spaces $V_a$, then $\sum_a m_a\ge2$. As in Section 3.1, the corner $eJe$ consists of scalars on $e$ plus an algebra of nilpotents. Triangularize the latter separately on each $eV_a$. This gives
~~~math
        \dim eJe\le 1+\tfrac12\sum_a m_a(m_a-1)
                 \le \tfrac12\sum_a m_a^2 .
~~~
For two different idempotents $e,f$ with ranks $m_a,n_a$, the dimensions of $eJf$ and $fJe$ sum to at most $\sum_a m_a n_a$. Indeed if the two spaces pair to zero under trace of the product, use the nondegenerate trace pairing on the ambient rectangular spaces. Otherwise take $X\in eJf$, $Y\in fJe$ with $\operatorname{tr}(XY)\ne0$. Both $XY$ and $YX$ have nonzero trace and hence are invertible on their corners by the single-eigenvalue property. Therefore $X$ is an isomorphism from $fV_a$ to $eV_a$ in each block. Multiplication by $Y$ embeds $eJf$ into $eJe$, and likewise for $fJe$ and $fJf$. The two diagonal bounds give the claim. Summing all bounds yields (7).

### 5.2. Maps between two pieces

Regard the target as the list of isomorphisms
~~~math
                  T_i:B^*\longrightarrow A_i\otimes C_i,
                   \qquad \dim A_i=p_i,\quad \dim C_i=q_i .
~~~
Consider pairs $(X,Y)$ such that acting by $X$ on $A$ is the same as acting by $Y$ on $C$ on this tensor. The $(i,j)$ blocks satisfy
~~~math
         (X_{ij}\otimes I_{C_j})T_j=(I_{A_i}\otimes Y_{ji})T_i.        \tag{8}
~~~
Each block determines its partner. A nonzero pair requires $p_j\ge p_i$, since the two images in (8) are $\operatorname{im}X_{ij}\otimes C_j$ and $A_i\otimes\operatorname{im}Y_{ji}$, which must then both be full.

In fact the space of pairs in (8) has dimension at most $p_j/p_i$. Stack $d$ independent solutions with an extra output of size $d$. The two descriptions of the joint image have the forms $U\otimes C_j$ and $A_i\otimes V$, with spaces in the order $A_i,\mathbb C^d,C_j$. A space of both forms is $A_i\otimes D\otimes C_j$ for a subspace $D$ of the middle output. Indeed it is invariant under every matrix unit on the outside factors, so one can isolate and move each middle coordinate vector. If $D$ were proper, a nonzero functional killing it would give a dependence of the solutions. Hence $d p_i q_j\le p_j q_j$, as claimed.

For equal $p_i,p_j$, a nonzero solution is a pair of isomorphisms, unique up to a common scalar. The relation of admitting such an isomorphism is an equivalence relation, by composing pairs with the second component in reverse order. Within each equivalence class choose bases using the isomorphisms to one representative. The blocks in that class are then scalar matrices on $A_i$ and the same scalars in transposed positions on $C_i$.

### 5.3. The remaining wire

Before taking the limit, the $AC$ wire acts by all $r\times r$ matrices on $A$ with the transpose action on $C$. Along the degeneration the maps on these two legs are eventually invertible. Conjugate the two actions by the respective maps and take a limit of the resulting spaces of pairs. As in Section 2 this gives an $r^2$-dimensional unital algebra $\mathcal R$, with multiplication $(X,Y)(X',Y')=(XX',Y'Y)$. Its members obey (8). Projection to either component is faithful by conciseness of the target on those legs.

For an idempotent in $\mathcal R$ the ranks on $A,C$ must be $2sk,ck$ for the same integer $k$. Indeed the characteristic polynomials of the two components are powers $2s,c$ of a common polynomial of degree $r$, a relation closed under limits as in Section 3.

Sort the pieces by increasing $p_i$. Then $X$ is block upper triangular and $Y$ block lower triangular. Record the scalar matrices on the equal-size equivalence classes from Section 5.2, retaining one scalar per block, and use the $X$ orientation. This is an algebra homomorphism with image $J\subseteq\bigoplus_a M_{n_a}$, where $n_a$ counts the pieces of class $a$.

The image has no idempotent of total rank one. Any such idempotent lifts to an idempotent of $\mathcal R$. To see this, choose a preimage. Its two matrices have only eigenvalues zero and one by triangularity. Apply a polynomial that is zero modulo $z^M$ and one modulo $(z-1)^M$ with $M$ larger than both dimensions. The result is idempotent and has unchanged image. By the ranks of the diagonal blocks its ranks on $A,C$ would be $p_i,q_i$ from one class. But $p_iq_i=bs<2sc$ is smaller than the minimum product of the two positive ranks $2sk,ck$.

Apply (7) to the image and the estimate in Section 5.2 to the strictly off-diagonal blocks. This gives
~~~math
             r^2\le \tfrac12\sum_a n_a^2
                       +\sum_{p_i<p_j}\frac{p_j}{p_i}.                 \tag{9}
~~~
If all $p_i>\sqrt2 s$, put $x_i=p_i/s$. Each diagonal contribution $n_a^2/2$ is strictly smaller than $(\sum_{i\in a}x_i)^2/4$. Each cross contribution $p_j/p_i$ is strictly smaller than $x_i x_j/2$. Adding, and allowing all pairs of distinct classes, bounds the right side of (9) strictly below
~~~math
                        \frac14\left(\sum_i x_i\right)^2=r^2 .
~~~
This contradiction finishes the proof.

## 6. Scope and checks

The result permits arbitrary identifications on the shared leg and arbitrary linear maps on the other legs. The pieces must use the full shared dimension. For degenerations with dimension loss on an unshared leg, Section 4 gives partial results for the pencil leg shared. The argument does not exclude asymptotic restrictions with overhead, other kinds of output pieces, or a stronger estimate for the unsplit tensor.

[verify_registers.py](verify_registers.py) checks the integer dimension estimates, enumerates the first numerical gap in (6) and solves the intertwining equations (8) on examples with equal and unequal shapes. The proof of the all-size assertions does not rely on that enumeration.
