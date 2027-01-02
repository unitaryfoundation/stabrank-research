# An exact upper exponent below 0.386723 for every symmetric qubit state

One stabilizer list spans the entire symmetric subspace, including every Dicke state. We obtain
~~~math
 c_T\le c_{\rm sym}<0.386723,\qquad
 c_F<0.36750482 .
~~~

[Tang, Zhu, Bai and Wang](https://arxiv.org/pdf/2612.26983) prove $`c_{\rm sym}<0.390`$ and $`c_F\le(\log_2 1339)/28=0.3709621516\ldots`$. They give a strict inequality with an unspecified margin for the symmetric subspace.

## Shortest path through the proof

1. [Disjoint directed cycles](CYCLES.md) give the new face bound using a six-letter identity from [#237](https://github.com/unitaryfoundation/stabrank-research/pull/237). A split at a vertex with two possible incoming edges cancels all nonempty configurations. [Counting distinct words on 27 pairs](TWENTY_SEVEN.md#1-counting-distinct-outputs) gives the face exponent above. The word and graph calculations use rational arithmetic.
2. [The product over inverse images](#2-a-product-over-inverse-images) gives balanced interpolation for two arbitrary finite sets of rays. [The Boolean recursion](#3-the-boolean-recursion) reduces the common spanning problem to a sum over masks.
3. [Reusing the differences of paired bits](DIFFERENCES.md) gives the **0.386723** bound. The new face multipliers depend on the same pairs as the Pauli multipliers. A relative entropy estimate controls this dependence. The [two checks](DIFFERENCES.md#reproduction) use different formulas for the resulting one-variable inequality.

The graph argument proves existence. It gives an asymptotic list-size bound and does not require a fast search for the best graph. Independent mathematical review is pending.

## Earlier calculations

Sections 1, 4 and 5 retain the first versions for comparison. They use the counting argument of [#237](https://github.com/unitaryfoundation/stabrank-research/pull/237) in the four-block identity of Tang et al. This gives **0.38987** with a simple mask distribution and **0.38984** with [separate face shuffles](SHUFFLES.md). The [first graph count](CYCLES.md#3-counting-words) gives [0.38832](CYCLE_MASKS.md). [A 19-pair walk count](WALKS.md) gives [0.38797](WALK_MASKS.md). [A 12-pair version](PAIRS.md#2-a-short-proof-with-twelve-pairs) improves just the face bound to **0.367616672** before the [13-pair count](PAIRS.md). That gives the [0.38764 bound](SIGNED.md). The [two-population mask](FORTY.md#3-the-face-rows) gives 0.387594. The [first five-leaf stars](STARS.md) give 0.38685. [Two switches with the 40-pair graph](TWO.md) give 0.38678. The [same method on 27 pairs](TWENTY_SEVEN.md#4-from-the-face-state-to-all-symmetric-states) gives 0.38677. [Sharing Pauli and face bits](LINKED.md) gives 0.386745. [Fixing the number of copies of each mask bit](REGULAR.md) gives 0.386727.

## Reproduction

For **0.38984** run the [two shuffled-row verifiers](SHUFFLES.md#reproduction). For **0.38987** run the following from the repository root with Python 3.10 or later. The first command checks the face calculation, the curvature bounds and the full scalar inequality. The second checks that inequality by a different formula with a second derivative. Both use python-flint 0.9.0. No optimizer is required.

~~~sh
uv run --with python-flint==0.9.0 python -u scripts/run_capped.py --gib 1 --floor 10 attacks/auto-S48242-recursive-qubits/verify.py
uv run --with python-flint==0.9.0 python -u scripts/run_capped.py --gib 1 --floor 10 attacks/auto-S48242-recursive-qubits/taylor.py
~~~

The two runs certified 4,607 and 494 intervals respectively. The rational trial points may vary in the last digit across platforms. The acceptance tests use enclosing balls. The largest table has 30 rows.

## 1. The face calculation

Use the [Bevins](https://arxiv.org/abs/2610.17500) two-qubit encoding. With $a,b$ an abstract basis and $c=a+b$, use the images
~~~math
 a\mapsto(i,i,i,-i),\quad b\mapsto(1-i,0,0,1+i),\quad
 c\mapsto(1,i,i,1).
~~~
They are proportional to stabilizers. For example the first is a controlled-Z applied to two plus states. The third has an additional phase gate on each qubit. Put $`z=e^{i\pi/3}`$ and $v=a+zb$. Its image is proportional to $`F^{\otimes2}`$ for $`F=(1,(1+i)/(1+\sqrt3))`$.

We use the matrix $M$ from [Tang et al., Appendix E](https://arxiv.org/pdf/2612.26983#page=29). [face.py](face.py) gives every entry. Here is a short way to check the identity. Set $`T=M^\top`$, $`n=(1,1,-1)^\top`$, $e=(-z,1,1-z)$, $`r=(1,z,0)^\top`$ and $`\pi(x,y,t)=(x+t,y+t)^\top`$. With $`A=a^{\otimes4}`$, $`B=b^{\otimes4}`$ and $`C=c^{\otimes4}`$, the sixteen coordinates in the binary basis give
~~~math
 \begin{aligned}
 Tn&=Nn, & N&=(z-1)(A+B)-zC,\\[2pt]
 eT&=De, & D&=A-zB+C,\\[2pt]
 \pi Tr&=v^{\otimes4}\otimes v .
 \end{aligned}
~~~
Here the last $v$ is the two-dimensional index after applying $`\pi`$. In a basis adapted to $`\langle n\rangle\subset\ker e\subset\mathbb C^3`$, the diagonal is $`(N,v^{\otimes4},D)`$. Matrix multiplication puts successive entries on disjoint registers. Hence
~~~math
 v^{\otimes16}=\operatorname{tr}(T^4)-N^{\otimes4}-D^{\otimes4}.
~~~

Count this trace as closed walks in $M$ by reversing the order of its four blocks if needed. The matrix of entry lengths is $X$ below. Every entry has two nonconstant words. The matrix of counts of constant words is $Y=X-2J$ with $J$ all ones.
~~~math
 X=\begin{pmatrix}2&3&2\\3&2&3\\4&3&2\end{pmatrix},\qquad
 L=\begin{pmatrix}623&350&350\\350&697&300\\350&300&697\end{pmatrix}.
~~~
The rows and columns of $L$ count the **first two letters** of the expansion, in order $a,b,c$. A nonconstant first word in entry $(i,j)$ has $`(X^3)_{ji}`$ completions. A constant first word gets $`(X^3-Y^3)_{ji}`$ completions before collecting terms with all four blocks constant. The two subtractions also have only constant blocks. Allow all 81 such strings once each, adding 27 to each diagonal entry of $L$. This counts 4,017 words, with zero coefficients allowed.

Write the resulting expansion as $aA'+bB'+cC'$ by its first letter. Then $`A'+C'=v^{\otimes15}`$ and $`B'+C'=zv^{\otimes15}`$. These equalities and $`z^2=z-1`$ give a linear substitution
~~~math
 E(a)=C',\quad E(b)=(1-z)A',\quad E(c)=-zB',\quad E(v)=v^{\otimes15}.
~~~
Always apply $E$ at the first letter. Tracking the new first letter permutes the rows of $L$ into the order $c,a,b$. Thus the count vector, written as a row, is bounded after one step by its product with
~~~math
 K=\begin{pmatrix}350&300&697\\623&350&350\\350&697&300\end{pmatrix}.
~~~
For $`h=(1017853170755,1000000000000,1013770253051)^\top`$, direct integer multiplication gives
~~~math
 1338942114h-10^6Kh=(51505676070,51785000000,50870889814)^\top>0.
~~~
The total weight, assigning weight $`h_i`$ to a word starting in letter $i$, grows by at most $1338.942114$ per 28 added qubits. All weights are positive. Start with a single $v$ and use the computational basis for a bounded remainder. For some constant $`C_F`$,
~~~math
 \chi(F^{\otimes n})\le C_F(1338.942114)^{n/28},\qquad
 c_F<p_F=0.37095992412 .
~~~
All eight face rays are related by single-qubit Cliffords, so one such bound works for a product of any of them.

## 2. A product over inverse images

Here is a general form of the balancing step in [Tang et al., Appendix B](https://arxiv.org/pdf/2612.26983#page=23). It is useful to keep the registers distinct.

**Lemma.** Let $`\mathcal P,\mathcal F`$ be two disjoint sets of qubit rays of positive sizes $p,f$. Write $`g=\gcd(p,f)`$ and $s=(p+f)/g$. Take $s$ registers of $gU$ qubits each. Use $s$ cyclic shifts of a pattern of $p/g$ registers of type $`\mathcal P`$ followed by $f/g$ of type $`\mathcal F`$. For every choice of a ray of the indicated type in each register, take all Taylor coefficients of total order at most $U$ of the product of the register powers in independent local coordinates. Together these vectors span the tensor product of the $s$ symmetric subspaces.

**Proof.** A functional on this tensor product is a polynomial $H$ in $s$ binary vectors, homogeneous of degree $gU$ in each. Assume $H$ annihilates the indicated coefficients. It then vanishes to order at least $U+1$ at every indicated tuple. Take homogeneous forms $P,Q$ of degree $D=pf/g$ with roots respectively at the two sets, of multiplicities $D/p$ and $D/f$. For $`i=1,\ldots,s`$ let $`I_i`$ be the nodes in $`\{1,\ldots,s\}`$ where register $i$ has type $`\mathcal P`$. With free nonzero constants $`\lambda_i`$, form the binary polynomials
~~~math
 R_i(t,X)= P(X)\prod_{j\notin I_i}(t-j)^{D/f}
     -\lambda_i Q(X)\prod_{j\in I_i}(t-j)^{D/p}.
~~~
Their coefficients have degree at most $D/g$ in $t$. Choose an affine chart in which all special rays are finite. Write $`b_i(t)`$ for the leading coefficient of $`R_i`$ in this chart. Take all $`D^s`$ tuples of roots, counted with multiplicity, and form
~~~math
 B(t)=\prod_i b_i(t)^{gU D^{s-1}}
       \prod_{R_i(t,x_i)=0\ (1\le i\le s)} H(x_1,\ldots,x_s).
~~~
This expression is polynomial in the coefficients of the $`R_i`$, homogeneous of degree $`gU D^{s-1}`$ in each block of coefficients. Indeed it is symmetric separately in each list of roots, with individual root degree at most $`gU D^{s-1}`$. A symmetric polynomial of individual degree at most $k$ is a polynomial of ordinary degree at most $k$ in the elementary symmetric functions. To see this, eliminate leading monomials in lexicographic order. The leading exponent of the first variable counts the number of elementary factors used. The displayed leading coefficients clear all Vieta denominators. Hence $`\deg B\le s U D^s`$.

At a node $j$ every root of every $`R_i`$ is within $O(|t-j|)$ of a ray of the indicated type. For example at a root of $P$ the local equation has a unit times $`(x-x_0)^{D/p}`$ equal to a unit times $`(t-j)^{D/p}`$. Also $`b_i(j)\ne0`$. Thus $B$ has order at least $`(U+1)D^s`$ at each of $s$ nodes, and vanishes identically. Suppose $`H\ne0`$. Fix a non-node $t$ and choose the $`\lambda_i`$ successively. For each nonzero polynomial in the remaining variables only finitely many values of the next variable make it identically zero. Exclude those values for all previously chosen root tuples. Each excluded ray, including the point at infinity, rules out at most one $`\lambda_i`$ since $P,Q$ have no common root. At the end every factor of $B(t)$ is nonzero, a contradiction. This proves the lemma.

For the application take the six Pauli rays and the eight face rays. There are seven registers of width $2U$ and $N=14U$ qubits. Each tuple has $6U$ Pauli and $8U$ face sites. The full symmetric subspace is contained in the tensor product in the lemma.

## 3. The Boolean recursion

For an integer $`\ell\ge1`$ let
~~~math
 M=10^7,\qquad m=M\ell,\qquad U=(M-11)\ell,\qquad \eta=11/M.
~~~
At one tuple in Section 2 write each site as $`v_i+t_j w_i`$ in its register coordinate. Multiply its displacement $`t_j w_i`$ by an affine form $`s_i(y)`$ in $m$ bits, with $`s_i(0)=1`$. Any coefficient of total order at most $U$ has multilinear degree at most $U$ in the bits. Its mean on the layer of weight $h$ is polynomial in $h$ of degree at most $U$, since a squarefree monomial on $j$ bits has mean $`\binom{h}{j}/\binom{m}{j}`$. Interpolation on $`h=10\ell,\ldots,m`$ recovers the value at zero.

Each $`s_i`$ is one minus the sum of the bits in a row of slots, allowing repetitions. A row with exactly one marked slot fixes its site at $`v_i`$. Write $`f_P,f_F`$ for the two fixed counts and put
~~~math
 b=0.38987,\qquad q=2^{-b},\qquad c=1-2^{p_F-b},\qquad
 Z=\sum_{|y|\ge10\ell}q^{f_P(y)}(1-c)^{f_F(y)}.
~~~

Here is why $`\mathbb E Z\le\exp(-\Omega(m))`$ suffices. For one mask group all moving sites by register and multiplier. Each group needs a list spanning a full symmetric subspace. There are at most a constant number of groups because the largest row length is fixed. Fixed Pauli sites cost one term and all fixed face sites together cost at most $`C_F2^{p_F f_F}`$. The tensor product list spans the polynomial for the mask and therefore every coefficient of that polynomial. The number of nodes and tuples in Section 2 is constant.

Write $S(n)$ for the least common list size, and $`\gamma=\lim_n(\log_2 S(n))/n`$, which exists by submultiplicativity. Suppose $`\gamma\ge b`$ and take $`t>\gamma`$. Then $`S(k)\le C_t 2^{tk}`$ for all $k$. After division by $`2^{tN}`$ the list cost for each mask is bounded by a constant times $`q^{f_P}(1-c)^{f_F}`$. Summing and averaging gives $`S(N)\le O_t(1)2^{tN}\mathbb E Z`$. This would imply $`\gamma\le t-\epsilon`$ for some $`\epsilon>0`$ independent of $t$, a contradiction as $t$ decreases to $`\gamma`$. This argument proves existence. No approximation error enters the expansion.

## 4. The new layout

Put $a=0.41035$, $d=1-a$, $p=10a$ and $r=5-p$. Split the bits into groups $A,B$ of sizes $am,dm$. Use independent random choices in the following steps.

1. Give each bit in $A$ a singleton Pauli row, omitting a uniform subset of $`6\eta m`$ bits.
2. Shuffle ten copies per bit separately in the two groups. Make $pm$ pairs of type $AB$ and $rm$ pairs of type $BB$.
3. Shuffle four copies per bit together, using the full population. Make $`g_6m`$ rows of length six and $`g_7m`$ rows of length seven, where $`g_6=7d-4`$ and $`g_7=4-6d`$.
4. For the face rows use the 30 triples in [verify.py](verify.py) under **ROWS**. A triple $(k,n,h)$ means $`n\ell`$ rows of length $k$. Draw the slots independently with replacement. For $h=0$ use all bits. For $h=1$ use only $B$. These last two triples are $(1,52034,1)$ and $(7,14319460,1)$.

The counts are integers. In step 2, $p+2r=10d$. In step 3, $`g_6+g_7=d`$ and $`6g_6+7g_7=4`$. Thus we use $6U$ Pauli sites. The sum of the second entries of the face triples is $8(M-11)$, giving $8U$ face sites.

## 5. Bounding the sum

Use natural logarithms here. Let $u,v$ be the marked fractions in $A,B$ and set
~~~math
 x=au+dv,\qquad t=u-v,\qquad u=x+dt,\quad v=x-at .
~~~
There are at most $`\exp(m[a H(u)+d H(v)])`$ masks at this profile, with $`H(w)=-w\ln w-(1-w)\ln(1-w)`$.

For each shuffle with $L$ slots and marked fraction $w$, assign unmarked slots weight $1-w$ and marked slots weight $Vw$ with $V>0$. On the layer with $Lw$ marks the resulting law after normalization is uniform. Its weight is at least $`V^{Lw}/(L+1)`$ because $Lw$ is a binomial mode at probability $w$. Extend the numerator to all mark patterns and divide by this lower bound. Each row with one mark in the numerator gets the factor $q$. Use independent tilts $V,W$ for the separate shuffles in step 2 and $`U_0`$ for step 3. The row sums are
~~~math
 \begin{aligned}
 P&=(1-u)(1-v)+qVu(1-v)+qWv(1-u)+VWuv,\\[2pt]
 R&=(1-v)^2+2qWv(1-v)+W^2v^2,\\[2pt]
 S_k&=(1-x+U_0 x)^k-k(1-q)U_0 x(1-x)^{k-1}.
 \end{aligned}
~~~
For the singleton omissions the expected multiplier is bounded by $`(1+(1/q-1)u)^{6\eta m}`$ by the elementary symmetric mean inequality. For a face row put $`B_k(w)=1-ckw(1-w)^{k-1}`$ and take $`w_0=x`$, $`w_1=v`$. The profile's contribution to $`\mathbb E Z`$ is at most a polynomial in $m$ times $`\exp(mL(x,t))`$, where
~~~math
 \begin{aligned}
 L={}&aH(u)+dH(v)+au\ln q+6\eta(1/q-1)u\\[2pt]
 &+p\ln P+r\ln R-pu\ln V-10dv\ln W\\[2pt]
 &+g_6\ln S_6+g_7\ln S_7-4x\ln U_0\\[2pt]
 &+\sum_{(k,n,h)}(n/M)\ln B_k(w_h).
 \end{aligned}
~~~
At $`x\ge0.99`$ the singleton rows alone give the upper bound $`H(0.99)+(a-0.01-6\eta)\ln q<-0.04`$ for the log cost per bit. It remains to handle $`10^{-6}\le x\le0.99`$.

### Curvature in the split

Fix $x$ and the three tilts with $`q\le V,W,U_0\le1/q`$. The six- and seven-slot terms depend only on $x$. Put $D=1-q(V+W)+VW$. Then $`D/P\ge1-q^2`$ by checking the four corners of the unit square. At $(0,0)$ use $`(V-q)(W-q)\ge0`$ and at $(1,1)$ apply this to the reciprocals. At either mixed corner $`P\le1`$. Similarly $`R\ge qW`$, by the three Bernstein coefficients $`1,qW,W^2`$. Thus
~~~math
 (\ln P)_{tt}\le-2ad(1-q^2),\qquad
 (\ln R)_{tt}\le 2a^2(q^{-2}-1).
~~~
For the second bound use $`W+1/W\le q+1/q`$. Also $`B_k\ge 1-c`$ and $`B_k''\le 2ck(k-1)`$, directly for $k=1,2$ and by differentiating for $`k\ge3`$. The nonentropy terms therefore contribute to $`L_{tt}`$ at most
~~~math
 -2adp(1-q^2)+2a^2r(q^{-2}-1)
  +\frac{2a^2c}{1-c}\sum_{(k,n,1)}\frac{n}{M}k(k-1)<-0.34.
~~~
By concavity of $w(1-w)$, both $u(1-u)$ and $v(1-v)$ are at most $x(1-x)/a$. The two entropy terms give curvature at most $`-a^2 d/[x(1-x)]`$. Taking $`\kappa=0.09<a^2d`$, the tangent quadratic at any interior $`t_0`$ gives
~~~math
 L(x,t)\le L(x,t_0)+\frac{x(1-x)}{2\kappa}L_t(x,t_0)^2 . \tag{1}
~~~
Continuity covers the boundary of the feasible interval in $t$.

### Interval proof

On each interval $I$ the program chooses rational $`\lambda,V,W,U_0`$ from the midpoint, checks the tilt constraints and $`|\lambda|<1`$, and sets $`t_0=\lambda x(1-x)`$. This choice is interior throughout $I$. The guesses need not be optimal.

Let $`A(x)=L(x,t_0(x))`$. For midpoint $z$ and radius $h$, the first check encloses
~~~math
 A(z)+h\sup_I |A'|+\frac{\sup_I x(1-x)}{2\kappa}\sup_I|L_t(x,t_0(x))|^2 .
~~~
It evaluates the derivatives in coordinates $u,v$ and uses the chain rule. The second check expands the right side of (1) as a univariate power series through degree two around $z$. It bounds the quadratic remainder by an interval enclosure of half the second derivative over $I$. Both bisect until the upper bound is less than $`-10^{-7}\max I`$.

Consequently $`L(x,t)<-10^{-7}x`$ for all retained profiles in this range. Since $`x\ge10^{-6}`$ and there are at most $`(m+1)^2`$ profiles, $`\mathbb E Z\le\operatorname{poly}(m)\exp(-10^{-13}m)`$. Section 3 gives the result.
