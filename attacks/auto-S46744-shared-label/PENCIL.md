# A four-entry test for improving the exact lower exponent

Fix a complex spectral point $\phi$. Write $t=d(B,C)>0$, $u=d(A,C)$ and $v=d(A,B)$. We use the semidirect-sum inequality and the concavity and tripling inequalities of [Amanov, van den Berg and Zuiddam, Lemmas 4.6 and 4.10](https://arxiv.org/pdf/2610.30054#page=23). The numerical application also uses the same rectangular exponent input as Liu–Zhou.

Set
~~~math
 P_n=\sum_{j=0}^{n-1}(a_0 b_j c_j+a_1 b_j c_{j+1}),\qquad
 M_q=\sum_{j=0}^{q-1}(a_0 b_j c_j+a_1 b_j c_{j+1\bmod q}).
~~~
Products of basis vectors denote elementary tensors. The transpose exchanges $B,C$. The tensor $P_n$ multiplies a linear polynomial by one of degree less than $n$. Thus $P_2$ has just four entries
~~~math
       a_0b_0c_0+a_1b_0c_1+a_0b_1c_1+a_1b_1c_2.
~~~
$M_4$ is the full Pauli configuration of $T$ from [Section 1](README.md#1-cut-by-adding-one-shared-label), written in the Fourier basis at $B,C$.

## 1. Equivalence

Use the notation
~~~math
 \begin{aligned}
 g_n&=\phi(P_n)^{1/t},& h_n&=\phi(P_n^\top)^{1/t},\\[2pt]
 K&=(g_1+h_1)/3=(2^{u/t}+2^{v/t})/3,&
 Z&=\phi(M_4)^{1/t}/4.
 \end{aligned}
~~~

**Theorem.** The following statements are equivalent at this point.

1. $Z>K$.
2. $g_2>g_1+K$.
3. $h_2>h_1+K$.
4. Some tensor $R$ of format $2\times m\times m$ satisfies $\phi(R)^{1/t}>mK$.
5. Some tensor $S$ of format $2\times b\times c$ satisfies $\phi(S)^{1/t}+\phi(S^\top)^{1/t}>(b+c)K$.
6. Some tensor $S$ of format $2\times b\times c$ satisfies $\phi(S)^{1/t}>(2K-g_1)b+(g_1-K)c$.

In particular the two orientations in conditions 2 and 3 give equivalent tests even for points without any permutation symmetry. Quantitatively, writing
~~~math
          d=\max(g_2-g_1-K,h_2-h_1-K),
~~~
we have
~~~math
 \frac d4\le Z-K\le\min(g_2-g_1-K,h_2-h_1-K).
 \tag{1}
~~~

### 1.1. The common slope

By the cited Lemma 4.10 both sequences are nondecreasing and concave. They satisfy
~~~math
             g_{3n+1}\ge 2g_n+h_n,\qquad
             h_{3n+1}\ge 2h_n+g_n .
~~~
Each sequence has nonnegative decreasing increments, hence a limiting increment, equal by averaging to the limit of $g_n/n$ or $h_n/n$. Dividing the displayed inequalities by $n$ and taking limits shows that these limits coincide. Call the common value $L$.

The two inequalities at $n=1$ also give $g_2-g_1\ge K$ and $h_2-h_1\ge K$ by concavity. For the stronger fact $L\ge K$, add the inequalities and divide by $2(3n+1)+1=3(2n+1)$. The ratio $(g_n+h_n)/(2n+1)$ does not decrease under $n\mapsto 3n+1$. Iterate from $1$ to get
~~~math
                  K\le L\le\min(g_2-g_1,h_2-h_1).
~~~
In particular $g_n\ge g_1+(n-1)K$ and likewise for $h_n$.

### 1.2. Every square pencil has normalized price at most $L$

For any $R$ of format $2\times m\times m$,
~~~math
                       \phi(R)^{1/t}\le mL.                     \tag{2}
~~~
First, every such $R$ is a degeneration of $P_m$. View the slices as maps on an $m$-dimensional space. Pairs locally equivalent to $(I,X)$ for $X$ with distinct eigenvalues form a dense open subset. For such $X$, take a cyclic vector $w$. On the output of polynomial multiplication apply the map $e_j\mapsto X^jw$ for $0\le j\le m$. The first slice now has the basis $w,Xw,\ldots,X^{m-1}w$ as columns and the second is $X$ times the first. This proves restriction on the dense open set. For an arbitrary pair, perturb linearly towards a point of this open set. For all but finitely many parameters the resulting pair is a restriction. Coefficient extraction on tensor powers by interpolation therefore gives the same spectral upper bound at the limit.

Now apply this fact to $R\otimes E_{BC}(l)$, still a pencil, of size $ml$. This gives
~~~math
            l\phi(R)^{1/t}\le g_{ml}.
~~~
Divide by $l$ and let $l$ tend to infinity to obtain (2). The use of a shared extra label removes the finite endpoint cost in $g_m$.

### 1.3. Two cuts of a cycle

For integers $i,j\ge1$ with $q=i+j+1$ the cyclic tensor degenerates to
~~~math
                         P_i\boxplus_A P_j^\top .
~~~
Give weight $-1$ to $b_0,\ldots,b_{i-1}$ and $+1$ to $c_0,\ldots,c_i$. All other weights are zero. Every term has nonnegative weight, and the weight-zero terms split as claimed. On the second piece reverse the remaining indices on both sides. The two supports are disjoint on both $B,C$.

For $q=4$ the choices $(1,2),(2,1)$ and the semidirect-sum inequality give
~~~math
           4Z\ge \max(g_1+h_2,g_2+h_1)=4K+d .
~~~
Equations (2) and the slope bounds imply $Z\le L\le\min(g_2-g_1,h_2-h_1)$. This proves (1) and the equivalence of conditions 1–3. The same argument gives $q^{-1}\phi(M_q)^{1/t}\ge K+d/q$ for $q\ge4$ by putting the side with larger excess at length two and using the increment bounds on the other.

Condition 1 implies 4 by $m=4$. Condition 4 implies 2 and 3 by (2). Condition 5 implies 4 by taking the semidirect sum of $S$ with its transpose. Conversely condition 1 implies 5 since $M_4\simeq M_4^\top$. Condition 4 implies 6 by $b=c$. For the remaining implication suppose $Z=K$, so (1) gives $d=0$ and hence $L=K$. If $c\ge b$, form a square pencil by adjoining $c-b$ copies of $P_1^\top$ along $A$. Its size is $2c-b$. Using (2) and subtracting the prices of the added summands by the semidirect-sum inequality gives
~~~math
             \phi(S)^{1/t}\le (2c-b)K-(c-b)h_1 .
~~~
If $b\ge c$ adjoin $b-c$ copies of $P_1$ to get $(2b-c)K-(b-c)g_1$. Since $g_1+h_1=3K$, both expressions equal the right side in condition 6. This proves the theorem.

When $u=v$, the right side in condition 6 is simply $K(b+c)/2$. Thus a single rectangular pencil of *any* size beating the indicated linear estimate proves the desired strict inequality at $P_2$. Conversely if the estimate holds at $P_2$, it holds for every pencil.

If none holds, every cyclic $M_q$ with $q\ge3$ has normalized price exactly $K$ and both sequences are affine for all positive integer lengths. Indeed, $d=0$ forces all increments to be $K$ and the cuts and (2) then agree. Even without this equality,
~~~math
               \lim_{q\to\infty}\phi(M_q)^{1/t}/q=L
~~~
by the cut with $i=1$ and $j=q-2$. In view of (2), this is also the supremum over *all square pencils* of the normalized price.

## 2. Consequence at the Liu–Zhou point

Use the point in [Section 5](README.md#5-the-feasible-range-for-the-proposed-m_3-degeneration) with
~~~math
    a=\log_2(4/3),\qquad t=1-\frac1{16a^2},\qquad u=v=\frac12+\frac1{8a}.
~~~
Section 3 there gives the full-orbit lower exponent
$\gamma_\phi=t\log_2(4Z)-1-t$. Replacing $Z$ by $K$ gives exactly
$c_0=a-\frac12+\frac1{16a}=0.0656263017\ldots$. Thus $\gamma_\phi>c_0$ if and only if
~~~math
               \log_2\phi(P_2)>u+t\log_2(5/3)=1.2707486468\ldots .        \tag{3}
~~~
A different point or a different lift might improve the exponent without establishing (3).

More explicitly, put $x=\log_2\phi(P_2)$. Then
~~~math
                \gamma_\phi \ \ge\;
                t\log_2(2^{x/t}+2^{u/t})-1-t .
~~~
The right side exceeds $0.07$ for $x>1.2777366100\ldots$. In particular $x\ge1.278$ would imply $\gamma_\phi>0.07016509$. These are sufficient targets. **The strict inequality (3) is open.** The reduction makes no improvement to the exact lower exponent by itself.

## 3. One obstruction to powering the four-entry tensor

Here is a finite test that rules out some attractive decompositions of powers of $P_2$. It does not use any external exponent assumption.

View a tensor as a bilinear map $T:X\times Y\to Z$. Consider
~~~math
    \mathcal S(T)=\{U:X\to Y\text{ linear}:T(x,Uy)=T(y,Ux)
                   \text{ for all }x,y\in X\}.
~~~
Its dimension cannot decrease in a degeneration with unchanged input dimensions. Indeed $\mathcal S$ is the kernel of a matrix linear in the coefficients. Invertible input maps transport the space isomorphically, and an output map can only add solutions. Singular square input maps are limits of invertible ones. The dimension inequality is closed by the minor equations.

Write $D=2^n$. For $T=P_2^{\otimes n}\otimes E_{BC}(l)$ the first two input dimensions are $D,lD$, and $\dim\mathcal S(T)\ge l$. Multiplication is commutative on the two multilinear inputs, so one can insert the first input into any of the $l$ copies of the second.

For a target that is a semidirect sum along $A$ of univariate polynomial multiplications of sizes $(D,b_j)$, this dimension is
~~~math
                         \sum_j \max(0,b_j-D+1).
~~~
Indeed the output spaces are independent so the equations separate, even after different invertible identifications on $X$. In one summand substituting $x=1$ forces $U(y)=y U(1)$, where $U(1)$ has degree at most $b_j-D$. Conversely every such polynomial gives a solution.

Consequently if $\sum_j b_j=lD$ then degeneration to these pieces requires
~~~math
                     \sum_j \max(0,b_j-D+1)\ge l.                \tag{4}
~~~
In particular, at $n=2,l=3$ one cannot take three pieces of size $(4,2)$ and two of size $(4,3)$. The input and output counts would match exactly, since $3\cdot2+2\cdot3=12$ and $3\cdot5+2\cdot6=27$. But the right side of (4) is three and the left side is zero. This test concerns this full-input construction only. It leaves open degenerations that discard input dimensions, mix orientations or change the pieces.

## 4. A wire exchange and a barrier for exact catalysts

There is a second natural candidate. All three dimensions match at $(4,8,18)$ in the following comparison.
~~~math
            S=P_2^{\otimes2}\otimes E_{BC}(2),\qquad
            T=P_8\otimes E_{AC}(2).                              \tag{5}
~~~
The target is two multiplications of lengths $(2,8)$ sharing the length-eight input. A spectral inequality $\phi(S)\ge\phi(T)$ **at the Liu–Zhou point alone** would give a lower exponent strictly greater than $0.07231488$. We have no proof of that inequality. We can rule out an exact degeneration, even on arbitrary equal powers with an arbitrary common nonzero catalyst.

### 4.1. What the inequality would buy

Put $X=\phi(P_2)^{1/t}/2^{u/t}$ at the point in Section 2. Then $\phi(S)\ge\phi(T)$ would imply
~~~math
 2X^2\ge g_8/g_1\ge X+6K/g_1=X+4
~~~
by the slope bound of Section 1. In particular $X\ge(1+\sqrt{33})/4$. The estimate in Section 2 would give
~~~math
\begin{aligned}
 \gamma_\phi&\ge u+t\log_2(1+X)-1-t\\[2pt]
 &\ge u+t\log_2((5+\sqrt{33})/4)-1-t
 = 0.0723148826858\ldots .
\end{aligned}
~~~
The argument only needs an inequality at one point. A degeneration would impose it at every point.

### 4.2. A multiplicative invariant

Regard $R$ as a bilinear map $A\times B\to C$ and put
~~~math
\begin{aligned}
 &\mathcal E(R)=\{(U,V)\in\operatorname{End}(B)\times\operatorname{End}(C):
                   R(a,Ub)=V R(a,b)\text{ for all }a,b\},\\[2pt]
 &e(R)=\dim\mathcal E(R).
\end{aligned}
~~~
For fixed dimensions of $B,C$, $e$ cannot decrease under degeneration. Changes of basis preserve it, a map on the first leg only removes conditions and a singular map on either of the other legs is a limit of invertible maps. The dimension inequality is closed since the defining equations are linear in $(U,V)$ with coefficients linear in $R$.

If $R$ has full flattening ranks on $B,C$, the two maps from the endomorphism spaces into the space of bilinear maps are injective. Thus $e(R)$ is the dimension of the intersection of their images. For two tensors with this property,
~~~math
                       e(R\otimes R')=e(R)e(R').                 \tag{6}
~~~
Indeed each image for the product is the tensor product of the corresponding images, since the endomorphisms of a tensor product are spanned by product endomorphisms. Intersections commute with these products. In each factor choose a basis for the intersection and extend it separately to bases of the two spaces. The resulting union is independent, so the assertion reduces to intersections of coordinate subspaces.

For $P_n$ one has $e(P_n)=1$. Taking the first polynomial to be $1$ gives $V(b)=U(b)$. Taking it to be the indeterminate $z$ now gives $U(z^i)=zU(z^{i-1})$ for $1\le i<n$. Since $U(z^{n-1})$ has degree below $n$, $U(1)$ is constant. The products span all outputs, so both maps are the same scalar. Also $e(E_{BC}(l))=l^2$ since $B\to C$ is the identity, while $e(E_{AC}(l))=1$ since $B$ has dimension one. These tensors are all concise.

Consequently $e(S)=4$ and $e(T)=1$. For every $N\ge1$ and every nonzero tensor $J$, the degeneration
~~~math
              S^{\otimes N}\otimes J\ \unrhd\ T^{\otimes N}\otimes J
~~~
is impossible. We may always first compress $J$ to its flattening supports, since a restriction can insert its original zero coordinates and another can remove them. The left side has invariant $4^Ne(J)$, strictly larger than $e(J)$ on the right because the scalar pair always belongs to $\mathcal E(J)$. This argument concerns unchanged dimensions at $B,C$. It does not exclude an asymptotic restriction with subexponential overhead.

There is also a one-copy obstruction to changing the identifications on the shared input. If $T'$ consists of any two multiplications of lengths $(2,8)$ with separate invertible identifications on $B$, then taking the length-two input inside either summand shows that $V$ preserves its output summand. The same scalar argument forces $U$ to be scalar and $V$ to be that scalar on both summands. Thus $e(T')=1$ as well. The product argument applies without change.

## Checks

The [verifier](verify_pencil.py) enumerates the cycle cuts, checks the companion construction over the integers, checks sample symmetrizer and endomorphism dimensions, and encloses the constants by rational interval arithmetic. The proof of (1) does not require numerical optimization.
