# Capture after postselecting commuting Pauli measurements

**Draft, 16 December 2026.** We prove sharp capture for the span of any stabilizer state under **up to four** commuting Hadamard masks. With up to six masks we prove it when the seed has full support in the Y basis. The statement below also allows more masks. Linear dependence within the orbit is allowed.

The main inequality concerns Pauli postselection. A code with $r$ checks has $2^r$ syndromes. We count how often its acceptance probability on a product of magic states is positive when we flip the local signs. This fraction appears in the bound and accounts exactly for the dimension of a Hadamard orbit.

## 1. Statement and application

As in [ORBITS.md](ORBITS.md) put
~~~math
\begin{aligned}
 &h=\sqrt F(1,t),\quad F=(2+\sqrt2)/4,\quad t=\sqrt2-1,\\[2pt]
 &\rho=1/\sqrt2,\quad \xi=1/F,\quad y_n=F^{-n/2}h^{\otimes n}.
\end{aligned}
~~~
A single-qubit Clifford takes T to $h$. Let $U$ be a subgroup of the signed stabilizers of a unit stabilizer state $s$. Write $r=\dim U$, using binary dimension. For a Pauli $g$ let $\pi(g)$ be its binary mask with ones at the X and Z positions only. This is linear, since on binary Pauli labels it adds the X and Z bits. Define
~~~math
 \begin{aligned}
 S_U(z)&=\sum_{g\in U}(-1)^{z\cdot\pi(g)}\langle h^{\otimes n}|g|h^{\otimes n}\rangle,\\[2pt]
 \theta(U)&=\Pr_{z\in\mathbb F_2^n}[S_U(z)>0],\qquad S_U=S_U(0),\\[2pt]
 p_s&=|\langle s|y_n\rangle|^2 .
 \end{aligned}
~~~
The signs are obtained by conjugating by a product of Y operators. Thus $S_U(z)$ is $2^r$ times a projection probability and its average is one. Indeed every nonidentity Pauli with $\pi(g)=0$ has zero expectation. If $V\le U$ then $S_V(z)=0$ implies $S_U(z)=0$, so $\theta(U)\le\theta(V)$. Both $S$ and $\theta$ multiply for groups on disjoint registers.

At a site the unsigned Pauli image of $U$ has binary dimension zero, one or two. Call a site full if it has dimension two.

**Theorem.** Suppose the group $U$ is a direct product of groups on disjoint blocks. A single block is allowed. For each block restrict the unsigned labels of its group to the full sites of that block. Suppose either this restriction has dimension at most six or the X/Z masks of this restriction have dimension at most four. Then
~~~math
                        p_s\ \le\ \theta(U) S_U.                       \tag{1}
~~~
There is no factorization requirement on $s$. In particular the theorem applies to any six commuting independent checks with prescribed signs that stabilize $s$. For a nonzero projection $P_U h^{\otimes n}$, its normalized squared fidelity with any stabilizer **in the code** is at most $2^r F^n\theta(U)$.

### Hadamard orbits

Let $H$ be the Hadamard, $C\le\mathbb F_2^n$, and
$`W_C=\operatorname{span}\{H^x s:x\in C\}`$ with $H^x=\bigotimes_i H^{x_i}$. Take
~~~math
              U=\{g\in\operatorname{Stab}(s):\pi(g)\in C\}.
~~~
Since $H=\rho(X+Z)$, expanding $H^x$ shows that $\langle s|H^x|s\rangle$ is the sum in $S_U$ at mask $x$. Only Paulis with no Y contribute, with their stabilizer signs. Thus $S_U(z)$ are the Walsh eigenvalues of the orbit Gram matrix, each repeated equally often as $z$ varies. In particular
~~~math
 \theta(U)=\frac{\dim W_C}{|C|},\qquad
 \|P_{W_C}y_n\|^2=\frac{|C|p_s}{S_U}\quad(p_s>0)
~~~
by Section 1 of [ORBITS.md](ORBITS.md). If $p_s=0$ the orbit is orthogonal to the target. Hence under the theorem's hypotheses
~~~math
                 \boxed{\ \|P_{W_C}h^{\otimes n}\|^2\le F^n\dim W_C.\ }  \tag{2}
~~~
The mask dimension of $U$ is at most $\dim C$, so (2) holds for $\dim C\le4$. It also holds if $\dim C+\dim\ker(\pi|_{\operatorname{Stab}(s)})\le6$. The kernel consists of stabilizers supported on Y and identity. It is zero exactly when $s$ has full support in the product Y basis. Indeed the distribution in that basis has Walsh coefficients equal to the expectations of these Y strings. Each nonidentity expectation is zero unless the signed string stabilizes $s$, in which case half the outcomes are absent.

## 2. How a counterexample would look at each site

We prove (1) by induction on $n$, with the empty product as base case. Suppose (1) fails, so $p_s>0$ and $S_U>0$. At site $i$ write $U_i$ for the subgroup acting trivially there, viewed on the other qubits. After postselection on a Pauli eigenstate, we can retain all checks acting trivially there and any checks on the measured axis, substituting its eigenvalue. The surviving signed group fixes the normalized postselected state. The hypotheses persist because both the set of full sites and the restricted label spaces can only decrease, and only one original block is changed.

For an entangled site write $s=(|0\rangle s_0+|1\rangle s_1)/\sqrt2$ with orthonormal stabilizers $s_0,s_1$, and $s_+=(s_0+s_1)/\sqrt2$. This follows from the one-site reduced density $I/2$ and Pauli postselection. For $b_j=\langle s_j|y_{n-1}\rangle$ we have
~~~math
              p_s=|b_0+t b_1|^2/2=t^2|b_0+b_+|^2 .                 \tag{3}
~~~

If there is no check at the site, or only a Y axis, $S_U(z)=S_{U_i}(z)$ with the deleted bit ignored. Induction applied to $s_0,s_+$ and (3) give the factor $4t^2<1$. For a product site, the normalized squared one-qubit overlap is at most one, so induction also suffices.

If only X or only Z occurs, use a local Hadamard if necessary to take it to Z. This fixes $h$ and preserves the masks. Write $S_0=S_{U_i}$. The extra coset contributes $\rho z S_0$ for some $-1\le z\le1$. Indeed its representative on the other sites commutes with the code projector there, so the ratio before the local factor is an expectation of a signed Pauli. This holds for every choice of sign flips with $S_0>0$, and zero stays zero. In particular $\theta(U)=\theta(U_i)$.

For an entangled site, after the positive Z projection we may use the group of value $(1+z)S_0$, whose positive fraction is at most $\theta(U_i)$. For $s_+$ retain $U_i$. Applying (3) and induction gives
~~~math
 p_s\le t^2(\sqrt{1+z}+1)^2\theta(U_i)S_0
        \le 2t(1+\rho z)\theta(U_i)S_0.
~~~
The last step is weighted Cauchy–Schwarz with weights $\rho,1-\rho$, since $t^2/(\rho(1-\rho))=2t<1$. For a product site the local factor must be a Z eigenstate. On $|0\rangle$ use the lesser of the two bounds from $U_i$ and the positive Z projection, since $\min(1,1+z)\le1+\rho z$. If the projected check is redundant one can just use $U_i$ since then $z=1$. On $|1\rangle$ use $t^2<1-\rho$ and $U_i$.

Thus **every site is full**. In particular every site is entangled with the rest. Suppose now that $\theta(U_i)=\theta(U)$. The two cosets with local X and Z give
~~~math
\begin{aligned}
 S_U&=S_0(1+\rho(x+z)),\\[2pt]
 S_{\text{positive X projection}}&=S_0(1+x),\\[2pt]
 S_{\text{positive Z projection}}&=S_0(1+z).
\end{aligned}
~~~
Here $S_0=S_{U_i}$ and the coset with local Y contributes zero. No retained extra check is redundant, since $U$ cannot contain a one-site Pauli at a full site. Both projected groups contain $U_i$. By (3) and induction
~~~math
 p_s\le t^2(\sqrt{1+x}+\sqrt{1+z})^2\theta(U) S_0
        \le 2t^2(2+x+z)\theta(U)S_0 .
~~~
Failure of (1) requires $1+\rho(x+z)<2t^2(2+x+z)$. Equivalently
~~~math
      S_U<R S_{U_i},\qquad R=\frac{2t^3}{\rho-2t^2},\qquad
                               R/(1-R)<0.641 .                         \tag{4}
~~~

## 3. Choosing a quotient of checks

For a signed group $B$, write $\Omega(B)$ for its support and $r(B)$ for its rank. Put $\kappa=\log_2\xi$. For nontrivial $B$ let
~~~math
 \lambda(B)=\max_{V<B}\frac{|\Omega(B)\setminus\Omega(V)|}{r(B)-r(V)} .
~~~
Choose $V$ attaining the maximum. Let $M=\Omega(B)\setminus\Omega(V)$, $m=|M|$, $G=B/V$, $k=\dim G$ and $\lambda=m/k$. For every subspace $J\le G$ the union of its supports on $M$ has size at least $\lambda\dim J$. Apply maximality to the preimage of $J$ if $J<G$ and use equality at $`G`$. In particular, projection to $M$ is injective on $`G`$. Also $\lambda(V)\le\lambda(B)$ whenever $V$ is nontrivial, by applying maximality to proper subgroups of $V$.

Fix any sign flips for which $S_V>0$ and incorporate the signs into the groups. Each $g\in G$ has a representative with an unsigned Pauli string on $M$ and a signed Pauli on the complement. Let $w_g$ count its nonidentity letters on $M$. Call $g$ active if it has no Y on $M$. Its coset contributes $\rho^{w_g}y_g S_V$ to $S_B$. Here $y_g\in[-1,1]$ is the expectation of the complementary Pauli in the normalized projection onto the code of $V$ on the complement. This is independent of the representative. For inactive $g$ set $y_g=0$. Thus $y_0=1$ and
~~~math
                      S_B/S_V=\sum_{g\in G} \rho^{w_g} y_g .          \tag{5}
~~~

Write $x_g=\max(0,-y_g)$. We need a bound on the total negative part on subspaces. If $a,b,a+b$ are all active, then on $M$ the two strings for $a,b$ agree wherever both are nonidentity. Their product has positive sign. The complementary Paulis commute and their product represents the third on the code of $V$. For two commuting signs $`p,q\in\{\pm1\}`$ one has $p+q+pq\ge-1$. Thus $y_a+y_b+y_{a+b}\ge-1$ for such a triple. Consequently
~~~math
                \sum_{g\in J}x_g\le\lfloor |J|/2\rfloor
                              \quad\text{for every subspace }J\le G. \tag{6}
~~~
Indeed if some $x_a>0$ in $J$, pair $b$ with $a+b$. If both contributions are positive their sum is at most $1-x_a$ by the triple inequality, otherwise their sum is at most one.

We will use two estimates, proved below. Here **every site in $M$ is full** for $B$, and we assume either $k\le6$ or that the X/Z masks on $M$ have dimension at most four. In particular $k\ge2$.

* If $\lambda>1/\kappa$, then
~~~math
           \sum_{g\ne0}x_g\rho^{w_g}(1+0.641 w_g/m)<1.               \tag{7}
~~~
* If $\lambda\le1/\kappa$, then
~~~math
                      2^k\theta(B)\ \ge\ \xi^m\theta(V).             \tag{8}
~~~

### 3.1. Deduction of the theorem

First suppose $B$ has rank at most six or mask dimension at most four and $\lambda(B)\le1/\kappa$. Then
~~~math
                       2^{r(B)}\theta(B)\ge\xi^{|\Omega(B)|}.          \tag{9}
~~~
Prove this by induction on $r(B)$. Take a subgroup $D\le B$ of least rank with $\theta(D)=\theta(B)$. Then every site in $\Omega(D)$ is full, because a site with only one axis could be removed by restricting to the subgroup trivial there, preserving $\theta$ by Section 2. We claim
~~~math
                    2^{r(D)}\theta(D)\ge\xi^{|\Omega(D)|}.
~~~
This holds for the trivial group. Otherwise choose the maximizing subgroup $V$ for **$D$** as in Section 3. If $\lambda(D)>1/\kappa$, then (7) and (5) show that every sign choice positive on $V$ stays positive on $D$, contrary to minimality. Hence $\lambda(D)\le1/\kappa$. Apply (8) to $D,V$ and the induction hypothesis to $V$, since $\lambda(V)\le\lambda(D)$ if $V$ is nontrivial. This proves the claim. Finally $|\Omega(B)\setminus\Omega(D)|\le (r(B)-r(D))/\kappa$ by the assumed bound on $\lambda(B)$, so (9) follows.

Return to a counterexample from Section 2, with every site full. We have $p_s\le \xi^n S_U/2^r$ by projecting onto the code containing $s$. Thus $2^r\theta(U)<\xi^n$. Since both sides multiply over the chosen blocks, one block $B$ violates (9). This block has rank at most six or mask dimension at most four because all sites are full. Therefore $\lambda(B)>1/\kappa$.

Choose its maximizing subgroup $V$. By (7) and (5), $\theta(V)=\theta(B)$. For this step one can work with the entire group by adjoining all the other blocks to both $B$ and $V$, without changing the quotient on $M$ or the ratio (5). Thus for every $i\in M$, $\theta(U_i)=\theta(U)$ by inclusion between $V$ with the other blocks adjoined and $U$. Now (4) applies at all these sites. A coset contributes to $S_{U_i}$ precisely when its letter at $i$ is the identity. Averaging (4) over $M$ and dividing by the positive value of the enlarged subgroup gives
~~~math
              \sum_g \rho^{w_g} y_g \big(1-R+R w_g/m\big)<0 .
~~~
The identity contributes $1-R$. Dividing by $1-R$ and keeping the negative terms contradicts (7). It remains to prove the two estimates.

### 3.2. Sign probabilities and repeated masks

Keep the signs outside $M$ fixed with $S_V>0$. Now flip signs by a uniform Y string on $M$. For active $g$, its mask $a$ on $M$ has weight $|a|=w_g$. The random variable $Z=S_B/S_V$ has mean one because the only active element with empty mask is the identity, by the support inequality in Section 3. Its second moment is
~~~math
         \mathbb E Z^2=1+\sum_{a\ne0}2^{-|a|}
                      \left(\sum_{g\ \mathrm{active\ at}\ a}y_g\right)^2.    \tag{10}
~~~
For a mask of weight $w$, the subspace supported in that set has dimension at most $w/\lambda$. Elements with that mask form part of a coset of codimension at least one in that subspace. Hence their number is at most $2^{w/\lambda-1}$. In particular
~~~math
  \mathbb E Z^2\le 1+\tfrac12\sum_{g\ne0}2^{-(1-1/\lambda)w_g}.
~~~
We may alternatively bound $Z\le1+\sum_{g\ne0}\rho^{w_g}$. Either an upper bound for $\mathbb E Z^2$ or one for $Z$ of at most $2^k F^m$ proves (8) by Cauchy–Schwarz and averaging over the exterior signs. Another sufficient condition is that the left side of (7) with $0.641$ replaced by zero be less than one for every sign choice. Then $Z>0$ throughout.

## 4. Quotients of dimension at most six

The proof uses the two-dimensional local Pauli image at each site of $M$. Put $q=k/m$. We show how to control sums over all $2^k-1$ nonzero elements using a calculation on $k$ coordinates. This works even if $m$ is arbitrarily large.

### 4.1. Selecting coordinates

Each site $i$ supplies a plane $`L_i\le G^*`$ spanned by its two binary Pauli labels as functions on $`G`$. For any $`W\le G^*`$,
~~~math
                q\cdot\#\{i:L_i\subseteq W\}\le\dim W                 \tag{11}
~~~
by applying the support inequality to the annihilator of $W$.

The constant vector with entries $q$ is a convex combination of incidence vectors of choices of $k$ sites admitting linearly independent representatives, one vector per plane. To prove this, give the sites arbitrary real scores and process them in decreasing order. Select a site when its plane contains a vector outside the span already selected and take such a vector. After any prefix all the planes seen are in the resulting span. Thus (11) guarantees at least $q$ times the prefix length selected. At the end exactly $k$ have been chosen. Summation by parts shows their total score is at least $q$ times the sum of all scores. Separation proves the convex combination.

Write $d_g$ for the number of selected sites where $g$ acts nontrivially. Its mean under this combination is $q w_g=w_g/\lambda$, and $1\le d_g\le k$ for $g\ne0$. Thus for any convex function $f$ on $[1,k]$ and any fixed nonnegative weights $b_g$,
~~~math
           \sum_{g\ne0} b_g f(w_g/\lambda)
                 \le\max_{\mathrm{choices}}\sum_{g\ne0} b_g f(d_g).    \tag{12}
~~~

### 4.2. Counting simultaneous zeros

Use the selected representatives $e_i$ as a basis of $G^*$. A second vector in each plane has a nonzero coordinate at some $j(i)\ne i$. If a set $I$ of selected sites has $j(I)\not\subseteq I$, its planes span dimension at least $|I|+1$. Otherwise the lower bound $|I|$ suffices. Thus the subspace acting trivially on $I$ has dimension at most
~~~math
                 h_I=k-|I|-\mathbf1_{j(I)\not\subseteq I}.
~~~
Write $f(k-l)=\sum_{a=0}^l\binom la D_a$ for $0\le l<k$. When $D_a\ge0$, the last sum in (12) is at most
~~~math
             \sum_{I\subsetneq[k]}D_{|I|}\,b(h_I),                    \tag{13}
~~~
where $b(h)=2^h-1$ for weights one and $b(h)=\lfloor2^h/2\rfloor$ for weights $x_g$ by (6). Indeed $\binom{k-d_g}a$ counts the subsets of size $a$ on which $g$ acts trivially. For $f(z)=v^z$ with $0<v\le1$ we have $D_a=v^{k-a}(1-v)^a$.

### 4.3. Numerical bounds

Assume $\lambda>1/\kappa$. Since $m$ is integral, $\lambda\ge L$ where $L=22/5$ for $k\le5$ and $L=9/2$ for $k=6$. Put $a=0.641/k$ and $z=w_g/\lambda$. The factor in (7) is at most
~~~math
                   (1+a z)2^{-\max(5,Lz)/2}.                          \tag{14}
~~~
Here $w_g$ is an integer at least five. For a convex majorant take the piecewise linear interpolation of $(1+a z)2^{-Lz/2}$ at $2,3,\ldots,k$. On $[1,2]$ use the line through the values at $5/L$ and 2. This line is decreasing and bounds (14) also to the left of $5/L$. The exponential part is convex since $L\ln(2)/2>2a$. The script rounds the node values up, uses the rounded chord at 1 and checks convexity of the interpolation and nonnegativity of the binomial coefficients $D_j$ after rounding. Apply (12) and (13) with weights $x_g$.

For (8) the range is $\lceil k/2\rceil\le m\le\lfloor k/\kappa\rfloor$ by injectivity into the binary Pauli labels on $M$. Use the upper bound on $Z$ in Section 3.2 with $v=2^{-\lambda/2}$ or the second moment bound with $v=2^{1-\lambda}$, the latter only for $\lambda>1$. In the last column below use (14) with $a=0$ and $L=\lambda>4$, proving that no new zero occurs.

| $k$ | Maps $j$ | Upper bound in (7) | Direct through $m$ | Second moment at $m$ | Nonvanishing at $m$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 2 | 1 | 0.156 | 7 | 8 | |
| 3 | 8 | 0.346 | 10 | 11–12 | 13 |
| 4 | 81 | 0.546 | 13 | 14–16 | 17 |
| 5 | 1,024 | 0.766 | 15 | 16–20 | 21 |
| 6 | 15,625 | 0.985 | 17 | 18–24 | 25–26 |

The [verifier](verify_checks.py) enumerates all $(k-1)^k$ maps in each row. It stores the counts of proper subsets $I$ with $j(I)\subseteq I$ by cardinality, which determine (13). For exponential functions it uses an upper bound for $v$ before expansion, increasing the summands in (12). All the stated bounds are strict in (7).

## 5. At most four independent masks and $k\ge7$

The X/Z masks restricted to $M$ span a space of dimension $d\le4$. Only masks without a Y in the associated Pauli on $M$ contribute, but many cosets can now give the same mask. We allow all such repetitions.

### 5.1. Up to four sites per quotient dimension

For $\lambda<2$ the random variable $Z$ in Section 3.2 depends on at most four random signs. Thus its probability of being positive is at least $1/16$. For $k=7$ we have $m\le13$ and $\xi^{13}<8$. For $k\ge8$ use $\kappa<1/4$ and $m<2k$. These give (8).

For $2\le\lambda\le7/2$, the contribution to the variance in (10) at a nonzero mask of weight $w$ is at most
~~~math
                    2^{-2-(1-2/\lambda)w}\le2^{-\lambda},
~~~
since $w\ge\lambda$ on active masks. There are at most 15 masks. On each subinterval $[a,b]$ with successive endpoints $2,2.8,3.2,3.5$ we have $1+15\cdot2^{-a}<2^7F^{7b}\le2^kF^m$.

For $7/2\le\lambda\le4$ we have $m\ge25$. Each mask contributes at most $1/16$, since at weights four through six there is at most one representative and from seven on the bound is $2^{-2-3w/7}$. Thus for $d<4$ the second moment is at most $1+7/16<2^7 F^{28}$. For $d=4$ use the line
~~~math
                     L_m(w)=\frac{(m-w)/16+(w-4)/4096}{m-4}.
~~~
It dominates the contribution also for masks without any active representatives. Check weights four to six directly at $m=25$ and use convexity of the exponential on $[7,m]$, checking the two endpoints. For fixed $w\ge4$ the line increases with $m$. Since the sites in $M$ are full, the 15 masks have total weight $8m$. Thus the second moment is at most
~~~math
                 1+\frac{7m/16+(8m-60)/4096}{m-4}.
~~~
At $m=25$ compare this with $2^7 F^{25}$. From 26 on it decreases and is below $2^7F^{28}\le2^k F^m$. This proves (8) through $\lambda=4$.

### 5.2. More than four sites per quotient dimension

We check two cases. For $4<\lambda\le1/\kappa$ we prove strict positivity in (5) whenever $S_V>0$. For $\lambda>1/\kappa$ we prove (7). The following parameters satisfy $\lambda>L$ and $m\ge m_0$ in their respective cases.

| Case | $L$ | $m_0$ | $a$ | Upper bound on the sum of negative contributions |
| --- | ---: | ---: | ---: | ---: |
| Positivity | 4 | 29 | 0 | 0.92 |
| Weighted | 4.377 | 31 | 0.641 | 0.95 |

For one active representative of a mask of weight $w$, the cost multiplying $x_g$ is bounded by $u(w)=(1+aw/m_0)\rho^w$. For the whole mask, ignoring the restriction (6), it is bounded by
~~~math
                 b(w)=2^{\lceil w/L\rceil-2}u(w),\qquad w\ge5.
~~~
Indeed the subspace supported on these positions has dimension strictly less than $w/L$, and specifying this nonzero mask costs at least one dimension. Since $L\ge4$, we have $b(w+4)<b(w)$. Thus for any fixed parity the maximum at or beyond $w$ of that parity is at most $\max(b(w),b(w+2))$. Also $u(w)$ is decreasing.

Select independent active masks in order of increasing weight until they span the active masks. First suppose their weights $v_1\le\cdots\le v_p$ are at most 30. We have $p\le4$. For $p=4$ they span all masks, so they cover all of $M$ and $t=\sum v_i\ge m_0$. When $p<4$ put $t=\sum v_i$ without the lower bound.

Each nonzero mask in this span is the sum of a unique nonempty subset $I$ of the basis. On singletons use $b(v_i)$. For $q=|I|>1$ put $v=\sum_{i\in I} v_i$ and $H_q=1+\lfloor Lq\rfloor$. If the mask has an active representative, its weight $w$ satisfies
~~~math
 \begin{aligned}
 w&\equiv v\pmod2,\qquad w\le v,\qquad w\ge v_{\max I},\\[2pt]
 w&\ge 2H_q-v,\qquad w\ge v+2(m_0-t)\quad(p=4).
 \end{aligned}
~~~
The first lower bound follows from the greedy order. The union of the $q$ supports has at least $H_q$ positions by independence of their representatives in $`G`$. It also has at least $m_0-(t-v)$ positions when $p=4$. In a sum of binary vectors each position in the union either survives or counts at least twice, giving the other two bounds.

If the mask has at least two active representatives, their difference is nonzero, supported in the union and has zero mask. This increases the guaranteed dimension on the union to $q+1$. Impose also $w\ge2H_{q+1}-v$ in this case. The verifier uses $u$ at the first allowed weight for a single representative and the same-parity tail of $b$ at the first allowed weight for several. Take the larger bound, using zero for an impossible range.

There is one subtraction. If $p\ge2$ and $v_1+v_2<H_3$, the space supported in the first two supports has dimension exactly two. Their three nonzero masks have at most one representative each in that space and all active representatives of those masks are in it. By (6), the sum of their $x_g$ is at most two. Subtract the least of the three bounds.

Enumerating these nondecreasing lists gives the following upper bounds rounded up.

| Case | $p=1$ | $p=2$ | $p=3$ | $p=4$ |
| --- | ---: | ---: | ---: | ---: |
| Positivity | 0.177 | 0.354 | 0.688 | 0.914 |
| Weighted | 0.196 | 0.391 | 0.753 | 0.937 |

If any greedy basis weight exceeds 30, apply the calculation to the first $p\le3$ short vectors only. Every other active mask outside their span has weight at least 31. There are at most $16-2^p$ of them. Use the maximum of $b$ at weights 31 through 34 for each. This includes $p=0$, and the first table bounds still hold. This proves (7) and (8), finishing the induction.

## Reproduction

~~~sh
python3 -u scripts/run_capped.py --gib 1 --floor 10 attacks/auto-S41673-three-state-capture/verify_checks.py
~~~

The script uses only the Python standard library. Its comparisons use rational powers and integer rounding. The result is unconditional within the stated class. It leaves open the capture problem for general stabilizer lists.
