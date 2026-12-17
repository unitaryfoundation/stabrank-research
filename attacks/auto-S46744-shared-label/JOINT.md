# Stabilizer maps on pairs of input qubits

Can preprocessing two T states together improve the exact lower bound? For a spectral point with a common center, any improvement on $1/16$ by this method is already available from one of the three full Pauli maps, under the square matrix multiplication upper bound. The [Liu–Zhou exponent](https://arxiv.org/abs/2612.02236) is $0.0656263017\ldots>1/16$. Thus searching over two-input maps cannot give a new route past that number at these points. The price of the full Pauli tensor itself remains open.

The main calculation works for **any number of inputs**. It gives the largest log price of a stabilizer output to within one bit, even when stabilizers entangle all the inputs. It gives the exact rate on powers. All the required dimensions come from binary linear algebra. The formula for the stabilizer cost assumes only that the sum of the three arm lengths is at least one. We use the common center to bound the price of the target.

## 1. Statement for pairs

Use a complex tripartite spectral point $\phi$ with binary log price $H=\log_2\phi$. Write the three wire prices as $a_i+a_j$ for $i,j$ in $A,B,C$, with all $a_i\ge0$. Write
~~~math
                   h=a_A+a_B+a_C-1.
~~~
A **common center** is a placement of a fourth site with log prices extending $H$ and distances $a_i$ to the three original sites. More precisely one may use a positive multiple of the logarithm of a four-party spectral point, requiring agreement on every tensor with a trivial fourth leg. Equivalently the three distances from that site sum to half the perimeter. We require this extension when specified. It need not be part of the original data. Transport from the center gives $H(Y)\le\sum_i a_i\log_2 R_i(Y)$ for the three local ranks $R_i(Y)$. Applying this to a qubit GHZ state gives $h\ge0$. The bound on each wire by one gives $h\le a_i$ for all $i$.

A stabilizer map is a nonzero linear map with a stabilizer Choi vector, as in [LIFTS.md](LIFTS.md). For such a map $D$ on $n$ inputs define
~~~math
 K(D)=\max_{\sigma\ {\rm stabilizer}}\phi(D\sigma),\qquad
 G(D)=H(DT^{\otimes n})-\log_2 K(D).
~~~
Take $H(0)=-\infty$. Subadditivity of $\phi$ gives $\log_2\chi(T^{\otimes n})\ge G(D)$. For the full one-input Pauli map $L_i$ on site $i$, put
~~~math
 \gamma_i=H(L_i(T))-1-a_j-a_\ell,\qquad
 \gamma=\max(0,\gamma_A,\gamma_B,\gamma_C).
~~~
Here $j,\ell$ are the other two sites. Equation (1) of the [Pauli subset proof](README.md#1-cut-by-adding-one-shared-label) uses the semidirect-sum inequality. We use that equation in Section 6.

**Theorem.** Assume a common center. If $D$ is a product of maps on disjoint blocks of one or two inputs, with outputs grouped at the three sites, then
~~~math
                         G(D)\le n\max(\gamma,h/2)+1.                  \tag{1}
~~~
The maps, the partition and the sizes of the output registers can all depend on $n$. Repeating a full Pauli map or a constant output attains $n\gamma$. Thus when $\gamma\ge h/2$, the best asymptotic rate in this class is exactly $\gamma$.

The [square matrix multiplication upper bound](https://arxiv.org/abs/2610.30054) gives $2\sum_i a_i\le9/4$ by pricing the three wires. Under this external input, $h/2\le1/16$. No estimate for rectangular multiplication enters (1). We use the Liu–Zhou value only for comparison.

## 2. Computing the stabilizer cost for a general map

Put a map in the form of a stabilizer isometry on $k$ logical qubits preceded by an input Clifford and a projection of the remaining inputs onto zeros. This follows by the bipartite stabilizer normal form for the input versus the output of the Choi state. All stabilizer inputs on $k$ logical qubits can be realized by appending the projected zeros and undoing that Clifford. In the other direction, projecting a stabilizer gives zero or a stabilizer up to scale. This reduction preserves $K$ on products too. Remove fixed local pure qubits at the outputs. Retain the notation $D$ for the original map.

Use phase-free Pauli labels with their binary commutation form. Let $V_i$ be the Pauli space at site $i$ with $n_i$ qubits, and $N=\sum_i n_i$. The image of the isometry is a stabilizer code with check space $S$ of dimension $N-k$ in the direct sum of the $V_i$. It has no checks on any one site. Its logical space
~~~math
                   V=S^\perp/S,\qquad \dim V=2k
~~~
is symplectic. Let $W_i$ denote the logical labels supported on site $i$, namely the image of $V_i\cap S^\perp$ in $V$. Put $w_i=\dim W_i$. The map into $V$ is injective on this intersection.

Say three local Pauli labels agree on the syndrome if they commute or anticommute in the same way with every check. Form the space
~~~math
 X=\{(p_A,p_B,p_C):p_i\in V_i,\quad
                         p_i+p_j\in S^\perp\text{ for all }i,j\}.
~~~
For $p\in X$ put $Y_i(p)=[p_j+p_\ell]$ in $V$ using the two sites other than $i$. The three labels sum to zero. Define
~~~math
 \begin{aligned}
 Q&=\{(Y_A(p),Y_B(p)):p\in X\}\subseteq V\oplus V,\\[2pt]
 g_0&=\dim\ker(X\longrightarrow Q),\\[2pt]
 r_A&=\dim\{v:(0,v)\in Q\},\qquad
 r_B=\dim\{v:(v,0)\in Q\},\qquad
 r_C=\dim\{v:(v,v)\in Q\}.
 \end{aligned}                                                        \tag{2}
~~~
Every vector in $Q$ has commuting components, since $p_B+p_C$ and $p_A+p_C$ pair to zero. Also $\dim Q=2k$. Indeed $X$ is the kernel of the two syndrome differences for $AC,BC$. A linear dependence among these $2(N-k)$ equations is a pair of checks, the first zero at $A$, the second zero at $B$ and both equal at $C$. Such pairs correspond bijectively to triples in the kernel defining $g_0$. Thus $\dim X=2k+g_0$.

Set
~~~math
 e_i=(w_i-k)_+,\quad d_0=(\max_i r_i-k)_+,\qquad
 B=\sum_i a_i n_i-h(g_0+d_0)-\sum_i(a_i-h)e_i .                      \tag{3}
~~~
Here $(x)_+=\max(x,0)$. Each $r_i\ge w_i$ by putting a representative of $W_i$ at site $i$ and zero elsewhere in $X$. The $W_i$ for distinct sites are mutually orthogonal, so at most one $w_i$ exceeds $k$. In particular $0\le\sum_i e_i\le d_0\le k$.

**Stabilizer cost.** For $h\ge0$, even without a common center,
~~~math
              B-1\le\log_2 K(D)\le B,\qquad
              \lim_{m\to\infty}\frac{\log_2 K(D^{\otimes m})}{m}=B .    \tag{4}
~~~
For any product of maps, the parameters $k,n_i,w_i,r_i,g_0$ add. Recompute $e_i,d_0$ after adding the parameters. This permits an entangled stabilizer in the maximization across all blocks of any product.

## 3. Proof of the cost formula

A stabilizer input specifies a Lagrangian $L$ in $V$. Let $S_L$ be its inverse image in $S^\perp$, the output stabilizer. The number of local pure bits at site $i$ is $s_i=\dim(W_i\cap L)$. Set
~~~math
                   d=\dim(Q\cap(L\oplus L)).
~~~
The number $g$ of output GHZ triples in the [tripartite normal form](https://arxiv.org/pdf/quant-ph/0504208#page=8) satisfies
~~~math
                            g+\sum_i s_i=g_0+d.                       \tag{5}
~~~
To see this, count the dimension of triples with $p_i+p_j\in S_L$ for every pair. It is $g_0+d$ by definition. In the tripartite normal form the count adds across tensor factors. A pure local bit contributes one, a Bell pair contributes zero and a GHZ triple contributes one from the three equal Z labels. This proves (5). The local ranks are $2^{n_i-s_i}$, so the wire and GHZ prices give
~~~math
                    H(D\sigma)=\sum_i a_i n_i-h(g_0+d)
                                           -\sum_i(a_i-h)s_i.        \tag{6}
~~~
This applies to nonzero outputs. Dimensions force $s_i\ge e_i$ and $d\ge d_0$, the latter by intersecting any one of the three spaces in (2) with $L$. This proves the upper estimate on $K$.

Choose $L$ uniformly and put $M=2^k$. Each nonzero vector belongs to $L$ with probability $1/(M+1)$. Two independent commuting vectors both belong with probability $2/((M+1)(M+2))$. For the second formula fix the first vector and pass to its perpendicular modulo its span, which removes one symplectic pair. When $k<2$ there are no such pairs. These probabilities follow by transitivity on nonzero vectors and counting.

In $Q$ the number of nonzero pairs whose two components span a line is $m_1=\sum_i(2^{r_i}-1)$. All other nonzero pairs span commuting planes. Thus
~~~math
 \begin{aligned}
 \mathbb E 2^{s_i}&=1+\frac{2^{w_i}-1}{M+1}\le 2\cdot2^{e_i},\\[2pt]
 \mathbb E 2^d&=1+\frac{m_1}{M+1}
        +\frac{2(M^2-1-m_1)}{(M+1)(M+2)}\le6\cdot2^{d_0}.
 \end{aligned}
~~~
We need the slightly sharper estimate
~~~math
                 \mathbb E(d-d_0)\le2.                               \tag{7}
~~~
Relabel the sites so $r=r_A=\max_i r_i$. If $r\le k-2$, the formula for $\mathbb E 2^d$ gives $\mathbb E 2^d\le3+3/4<4$, which suffices by Jensen.

For the other cases, project $Q$ to its first component $P\subseteq V$. Its kernel has second components precisely $P^\perp$. Indeed the inclusion follows by expanding $\langle x+x',y+y'\rangle=0$ for two pairs in $Q$ with $x'=0$, and the dimensions agree. Thus
~~~math
            F(x,x')=\langle y,x'\rangle,\qquad (x,y)\in Q,\quad x'\in P
~~~
is a well-defined alternating bilinear form on $P$. Put $U=L\cap P$, with $u=\dim U$. For $x\in U$, one can choose $(x,y)\in Q$ with $y\in L$ exactly when any lift of $x$ lies in $L+P^\perp=U^\perp$ on the second component. Equivalently $x$ lies in the radical of $F$ restricted to $U$. The ambiguity in $y$ has dimension $\dim(L\cap P^\perp)=r-k+u$. It follows that
~~~math
              d=r-k+2u-\operatorname{rank}(F|_U).
~~~
If $r\ge k$, then $\dim P=2k-r\le k$, so $\mathbb E 2^u\le2$ by the first moment calculation for a fixed subspace. This gives (7). If $r=k-1$, then $d$ is odd because an alternating matrix has even rank. In this case $\mathbb E 2^d\le3+3/2$. The inequality $2^d\ge3d-1$ for odd positive integers gives (7) again.

Finally $\mathbb E(s_i-e_i)\le1$ by Jensen. The expected loss in (6) compared with $B$ is at most
~~~math
                          2h+\sum_i(a_i-h)=1 .
~~~
Some stabilizer therefore has price at least $B-1$. The direct sum of codes gives direct sums of $X,Q,W_i$ and their defining kernels. On powers, (3) scales exactly with the number of copies. This proves (4). For a product of different maps $B$ is superadditive because $d_0$ and the $e_i$ are subadditive.

## 4. Bounding the target at a common center

Every nonzero output $Y$ of the map, even on a nonstabilizer, satisfies
~~~math
      H(Y)\le \sum_i a_i(n_i-e_i)-h g_0
           =B+h\left(d_0-\sum_i e_i\right).                           \tag{8}
~~~
To prove this, take a basis of the kernel defining $g_0$. At each site the corresponding local labels are independent, because the code has no local checks. They commute there, since $p_A+p_B$ and $p'_A+p'_C$ are checks and pair only at $A$, and likewise for the other sites. Local Clifford transformations can therefore make these labels Z operators on $g_0$ bits at each site. The pair checks in $S$ identify the three strings up to fixed offsets, which we absorb by local flips.

For each fixed string and site $i$, the local rank of the output is at most $2^{n_i-g_0-e_i}$. The count of available qubits gives $2^{n_i-g_0}$. For the other bound, use the Choi state of the isometry. Across the cut consisting of site $i$ and the reference qubits against the other two sites it has Schmidt rank $2^{n_i+k-w_i}$. Indeed exactly $w_i$ independent checks are supported on the first side. Each is the product of a logical Pauli at site $i$ and its partner on the reference. The absence of local checks and the full reference rank exclude extra generators. Both sides of the cut know the common string. All $2^{g_0}$ strings occur since there are no local checks, and the sectors have equal rank by the Pauli symmetries of the Choi state. Explicitly, the shifts of the string induced by the stabilizer group must span the string space, since otherwise a nonzero local Z character would be a stabilizer. Each sector therefore has rank $2^{n_i+k-w_i-g_0}$ before contracting the reference with the input. Contraction cannot increase rank.

Send the three compressed registers of one sector from the common center. Add the costs in multiplicative units over the $2^{g_0}$ sectors. The log price is at most $g_0+\sum_i a_i(n_i-g_0-e_i)$, proving (8).

Consequently, a sequence of maps on $n$ inputs seeking an exponent above $c>0$ must have
~~~math
        h\left((\max_i r_i-k)_+-\sum_i(w_i-k)_+\right)>cn-1
~~~
whenever $G(D)>cn$. If $h\le1/8$, the Liu–Zhou rate $0.0656263017\ldots$ requires an asymptotic dimension difference of at least $8(0.0656263017\ldots)>0.525$ per input. In particular a map with all $r_i\le k$ has $G(D)\le1$ at every point with a common center.

## 5. The case of a kernel of dimension $2k$

Assume $k>0$ and $r_A=2k$. We prove that on the logical inputs the map is equivalent, up to fixed stabilizer factors, invertible local output maps and a logical input Clifford, to
~~~math
               \psi\longmapsto \sum_y P_y\psi\otimes |y\rangle_B|y\rangle_C,       \tag{9}
~~~
where $y$ runs over all strings of $2k-w_A$ bits and each $P_y$ is a Pauli. The proof works for general $k$. In (9) a logical input Clifford can be moved to the output at $A$ by conjugating the Paulis.

### Counting common labels on each edge

Write $S_{BC}$ for checks supported on $B,C$. Give this space the alternating form obtained by pairing just the components at $B$. Pairing at $C$ gives the same form. Let $m_{BC}$ be the dimension of its radical. We claim
~~~math
                         r_A=w_A+m_{BC}-g_0.                          \tag{10}
~~~
In $X$ impose $Y_A=0$. Thus $p_B+p_C\in S_{BC}$. Its $B$ component must pair to zero with all checks in $S_{BC}$ because $p_A+p_B\in S^\perp$. Conversely for any element of the radical the functional $s\mapsto\langle p_B,s_B\rangle$ on $S$ vanishes on $S_{BC}$. It therefore depends only on $s_A$ and is represented there by some $p_A$. This gives both syndrome equalities. The ambiguity in $p_A$ has dimension $w_A$. Passing to $Q$ removes exactly $g_0$ dimensions. This proves (10) and its two permutations.

Split off all fixed Bell pairs between pairs of sites. Indeed a noncommuting pair in the projected checks at $B$ gives a noncommuting pair at $C$, which local Clifford maps take to the two standard Bell checks. Their joint pure state factors out. Repeating this process leaves just the radical on each edge and preserves (2). To see preservation, a fixed Bell pair has zero logical space and contributes no common bit to $X$ since the third site is absent. From now on take $n_i$ after removing these pairs. We have
~~~math
            m_{BC}=\dim S_{BC}=N-k-2n_A+w_A,
~~~
because the projection of $S$ to $V_A$ has perpendicular of dimension $w_A$ there. The same formula holds on both other edges.

### Recovering the Pauli labels

Since $r_A=2k$, we have $Q=0\oplus V$, so $r_B=r_C=w_B=w_C=0$. By (10) the edge dimensions are
~~~math
          m_{BC}=2k-w_A+g_0,\qquad m_{AB}=m_{AC}=g_0 .
~~~
Solving the three equations for the local sizes gives $n_A=k+g_0$ and $n_B=n_C=2k-w_A+g_0$. In particular the commuting checks on $BC$ identify **all** their bits in suitable local Clifford bases. Use the common checks from Section 4 for the first $g_0$ positions. The three registers are now of the form
~~~math
                  (z,k\text{ qubits}),\qquad (z,y),\qquad (z,y).
~~~
Here and below we absorb fixed binary offsets. As $w_B=0$, the joint marginal of $B$ and the reference in the Choi state is maximally mixed. Conditional on any $(z,y)$ the remaining $k$ qubits at $A$ and the reference are therefore maximally entangled. Stabilizer measurement gives the Choi state of a Clifford unitary, up to scale.

The shifts on $(z,y)$ induced by Choi stabilizers span all strings, as in Section 4. Choose one stabilizer for each basis shift and use their ordered products. All conditional Choi vectors are obtained from the one at zero by Paulis on the remaining $A$ qubits and on the reference, up to nonzero scalars. Move the reference Paulis through the Clifford. Modulo phases the resulting Pauli depends linearly on $(z,y)$, so it factors into a product depending on $z$ and one depending on $y$. Undo the first by a controlled Pauli at $A$ and absorb all nonzero branch scalars by a local diagonal map at $B$. The $z$ bits factor out as $g_0$ GHZ states. This proves (9) up to local equivalence.

## 6. Proof for products of one-input and two-input maps

First suppose a block uses $k$ original input qubits and all $k$ reach the logical space. When $r_A=2k$, write $m=2k-w_A$. If $m\ge k$, the [Pauli subset inequality](README.md#1-cut-by-adding-one-shared-label) with $2^m$ labels, permitting repetitions, gives
~~~math
 \begin{aligned}
 H(DT^{\otimes k})&\le g_0+kH(L_A(T))+(m-2k)(a_B+a_C)\\[2pt]
                 &=g_0+(1-a_B-a_C)k+(a_B+a_C)m+k\gamma_A\\[2pt]
                 &=B+k\gamma_A .
 \end{aligned}
~~~
We have again removed fixed local bits and Bell factors, whose contributions to the target and $B$ are equal. The last equality uses the sizes from Section 5, $d_0=k$ and all $e_i=0$. If $m<k$, then $e_A=k-m$ and $B=g_0+m$. Subadditivity over the $2^m$ labels gives $H(DT^{\otimes k})\le g_0+m$. This proves $H(DT^{\otimes k})\le B+k\gamma$ in both cases and for all choices of distinguished site.

Now take a block of size $b=1$ or $2$, possibly with projections, so $k\le b$. If $k=b$ and some $r_i=2k$, the preceding paragraph applies. Otherwise $d_0\le b-1$, since $r_i\le2k$. By (8) its log price on the target is then at most $B+h(b-1)\le B+bh/2$. This includes the case of no remaining logical qubits.

For the product, sum the target prices. By superadditivity of (3), the sum of the individual values of $B$ is at most the value for the product. Apply (4) to the entire product once, losing just one bit. This proves (1). Conversely each $L_i$ achieves the cost $2^{(1+a_j+a_\ell)n}$ on every stabilizer input on $n$ qubits by [LIFTS.md](LIFTS.md). This proves the attainment assertion.

## Finite checks

The [verifier](verify_joint.py) constructs $Q$ by solving the syndrome equations. It independently obtains the actual GHZ count from the codimension of the span of the checks missing at least one party. It also enumerates the 270 totally singular four-spaces in the eight-dimensional binary model, tests the two expectations, the restricted alternating forms and the size formulas in Section 5.

~~~sh
python3 -u scripts/run_capped.py --gib 1 --floor 10 attacks/auto-S46744-shared-label/verify_joint.py --all
~~~

The extended run includes the three-input three-output Choi graphs. It checks 33,464 maps against 1,794,946 input spaces, counting repetitions. These are phase-free checks, so different stabilizer signs need no separate tests. Omitting the flag gives a shorter check. These are finite checks of the binary algebra. The price estimates and the asymptotic statement follow from the proofs above.
