# Counting the words at each pair

The same [local identities and cancellation](CYCLES.md) give two bounds on the exact face exponent. A walk calculation with 12 pairs gives $`c_F<0.367616672`$. Tracking all three possible states of each port with 13 pairs gives

~~~math
 c_F\le\frac{13\log_2 21+2\log_2 3+\tfrac12\log_2(1.01056)}{164}
     \le0.367546519<0.367547 .
~~~

Only the second calculation is needed for [the symmetric bound](SIGNED.md). Both use rational arithmetic.

## 1. The building block

Join the two ports numbered 0 in a pair and fix the shift to be 1, with the left digit minus the right digit taken modulo 3. In each pair call the four external ports $`A_L,B_L,A_R,B_R`$, with $A,B$ the original ports 1 and 2. In the first four pairs the left vertex has degree two. Its port $`B_L`$ is absent. The two-port identity simply leaves one more letter as output.

Number the pairs from zero. Pair $h$ gets labels $`4h,\ldots,4h+3`$ in the indicated order, with $1,5,9,13$ absent. In both constructions take $N$ copies of each pair. For every external edge $`i,\pi(i)`$ in the specified pattern join the two sets of $N$ ports by a uniform random bijection. Use independent bijections and independent uniform shifts on all external edges.

An unvisited pair has 189 choices. A pair visited once has $`T_{ij}`$ choices for incoming port $i$ and outgoing port $j$. A pair visited twice has one incoming port on each side, say $i,k$, and must leave by the other ports $j,l$ on the same sides. There are $`C_{ik}`$ choices. In local order,

~~~math
 T=\begin{pmatrix}
 0&30&9&18\\48&0&18&36\\9&18&0&30\\18&36&48&0
 \end{pmatrix},\qquad
 C=\begin{pmatrix}4&8\\8&12\end{pmatrix},\qquad
 189C_{ik}\le T_{ij}T_{kl}+T_{il}T_{kj}.
~~~

Delete missing ports throughout. These counts follow from [cycles.py](cycles.py). For a visit on one side use $`D_{21}`$ or $`D_{12}`$ according to whether entry is at $A$ or $B$. On port 0 these have multiplicities $(2,2,0)$ and $(2,2,2)$ against $(9,9,6)$ for $W$. Take shifted dot products. For a visit across the internal edge multiply the lengths of the two correction lists. The four margins in the inequality are 468, 252, 252 and 360.

With $h$ pairs in the pattern, the empty cycle set gives an expected word count

~~~math
 B^N=\left(189^h/3^{2h-2}\right)^N=(9\cdot21^h)^N .
~~~

Every traversed external edge saves a factor of three since it need not satisfy a shift constraint. Assign that saving to its incoming end. Relative to the empty set the weights for zero, one and two visits are therefore $`1,T_{ij}/63,C_{ik}/21`$. There are $(12h+8)N$ physical qubits.

## 2. A short proof with twelve pairs

Read consecutive entries as the endpoints of each external edge.

~~~text
3 42   41 12   29 24   44 46    4 33    6 19   43 14   26 38
23 2   40 15   16 25   36 31   35 10    0 21   39 34
7 20   17  8   32 37   30 45   18 27   22 11   47 28
~~~

Bound a double visit by summing the two possible routings from Section 1. From a port $i$ the walk exits through a port $j$ of the same pair and continues at $`\pi(j)`$, with weight $`T_{ij}/63`$. This defines a matrix $K$ on the 44 ports. Iterating $`v\mapsto\lceil Kv\rceil`$ from $`10^6\mathbf 1`$ gives largest entry 604949 after 2048 steps, checked by [pairs.py](pairs.py). Thus $`\|K^{2048}\|_\infty\le0.604949`$. [The closed-walk argument](WALKS.md#4-bounding-the-total-number-of-words) applies unchanged. It yields $`O(B^N)`$ words on $152N$ qubits, proving $`c_F\le\log_2(9\cdot21^{12})/152<0.367616672`$.

## 3. A sharper count with thirteen pairs

Use the matching

~~~text
45 24   40 43   48 21    6 29   31  8   42  3   11 34   39 28
26 37   12 35   36 17   20 22   23 18   33 14    2 15   50 16
30 47    7 32   51 38   46 49   19 44   10 27    4 25    0 41
~~~

This time count visits directly. On each port use three variables $`(o_i,x_i,y_i)`$ for unused, incoming and outgoing. For a pair take the polynomial whose monomials specify its port states, one factor per port, with the normalized weights of Section 1. For instance a single visit has monomial $`x_i y_j\prod_{a\ne i,j}o_a`$. The orientation and the unused ports determine the local visit, including for a double visit. We count all consistent collections, with no rerouting.

Choose positive numbers $`\alpha_i`$ on the ports. Scale $`x_i`$ by $`\alpha_i`$ and $`y_i`$ by $`1/\alpha_{\pi(i)}`$. This changes no weight of a consistent collection. Write $`P_h`$ for the scaled polynomial of pair $h$.

**Claim.** Suppose $`P_h\le L_h`$ for nonnegative inputs with $`o_i^2+x_i^2+y_i^2=1`$ on each port. The expected word count is at most

~~~math
 \operatorname{poly}(N)B^N\prod_{h=0}^{12}L_h^N .
~~~

To see this, group the port assignments by their three counts among the $N$ copies. There are polynomially many count vectors. On an edge, counts at opposite ends must agree after interchanging incoming and outgoing. Given these counts $`N p_s`$, the probability of a correct match is the reciprocal of the multinomial coefficient $`\binom N{Np_0,Np_1,Np_2}`$. Edge events are independent.

Evaluate $`\prod_h P_h^N`$ with variables equal to the square roots of the corresponding frequencies. All coefficients are nonnegative. To bound a coefficient divide by the value of its monomial, which contributes $`\prod_s p_s^{Np_s}`$ per edge, using both ends. A zero count contributes one. Including the matching probability leaves a factor at most $`(N+1)^2`$ per edge, since $Np$ is a mode of the multinomial distribution with probabilities $p$. This proves the claim.

## 4. A local estimate on four ports

Divide out $`\prod o_i`$ and write $`x_i,y_i`$ for the ratios to $`o_i`$. It suffices by continuity to bound

~~~math
 \frac{Q}{\prod_i\sqrt{1+x_i^2+y_i^2}},\qquad
 Q=1+x^\top M y+\sum_{i,k}D_{ik}x_i y_j x_k y_l ,
~~~

where $i,k$ in the last sum are on opposite sides as in Section 1, with the left one listed first. Use the scaled coefficients

~~~math
 M_{ij}=\frac{T_{ij}\alpha_i}{63\alpha_{\pi(j)}},\qquad
 D_{ik}=\frac{C_{ik}\alpha_i\alpha_k}{21\alpha_{\pi(j)}\alpha_{\pi(l)}} .
~~~

Pad missing ports with zeros. In particular $`D_{ik}\le M_{ij}M_{kl}+M_{il}M_{kj}`$. Put $`d=\max D_{ik}`$, zero for three ports, and $`\rho=1.014591`$.

Maximize the quotient on $`r_i=\sqrt{x_i^2+y_i^2}\le R`$ for each $i$, with $R$ arbitrary and finite. At a maximizer write $`Q=A_i+B_i x_i+C_i y_i`$ keeping the other ports fixed. Here $`A_i\ge1`$. Maximizing first over direction and then radius gives

~~~math
 r_i^2\le \frac{B_i^2+C_i^2}{A_i^2}.
~~~

The double-visit inequality gives $`B_i\le(My)_i A_i`$ and $`C_i\le(M^\top x)_i A_i`$ coefficientwise. Indeed the two routings occur as the two corresponding products between the linear form and the terms of $`A_i`$ that avoid $i$. Let $`m_i`$ be the larger squared Euclidean norm of row $i$ and column $i$ of $M$. Its diagonal is zero. By Cauchy–Schwarz,

~~~math
 r_i^2\le m_i(s-r_i^2),\qquad s=\sum_i r_i^2 .
~~~

For $s=0$ the quotient is one. Otherwise $`h_i=r_i^2/s`$ has sum one and is at most $`m_i/(1+m_i)<1/2`$. Fill the largest caps first up to total mass one, and let $H$ be the sum of squares of the resulting vector. Its ordered partial sums dominate those of any feasible vector, so $`\sum h_i^2\le H`$.

The program [pressure.py](pressure.py) verifies $`\|M\|_2<\rho`$ by positive pivots of $`\rho^2 I-MM^\top`$. It also checks $`\rho d\le1/2`$. Put $`v=\sqrt{\prod h_i}\le1/16`$. Then

~~~math
 Q\le 1+\rho s/2 +d s^2 v .
~~~

For the quartic part group the two possible orientations on each side and use $`x_i y_j+x_j y_i\le r_i r_j`$. The squared denominator is $`\prod(1+s h_i)`$. Its quadratic coefficient is at least $(1-H)/2$. Its cubic coefficient is at least $v/2$. Indeed for the decreasing rearrangement $a,b,c,e$ of the masses, $`ab\ge a(1-a)/3\ge1/16`$ and $`ab(c+e)\ge2\sqrt{ab}\,v`$. Its quartic coefficient is $`v^2`$.

Subtracting the squared denominator now gives

~~~math
 Q^2-\prod_i(1+s h_i)\le(\rho-1)s-gs^2,\qquad
 g=(1-H)/2-\rho^2/4-d/8>0.
~~~

Take $`\epsilon\ge0`$ with $`\rho-1\le\epsilon+2\sqrt{\epsilon g}`$. The right side is at most $`\epsilon(1+s)`$, so we can use $`L_h=\sqrt{1+\epsilon}`$, uniformly in $R$.

## 5. Rational certificate

The four entries on each row after its index give $`10^7\alpha_i`$ in local order, with zero for an absent port.

~~~text
 0   14123026         0  12610271   5460631
 1   27582329         0  22441433   8311737
 2   28169532         0  22962844   7580634
 3   19977794         0  16249678   5958284
 4   22715145  15398846  27007081  13884736
 5   26143771  18430164  26156420  18410897
 6   25435300   6624709  24421718   8696240
 7   24126358   9188294  25461120   6399870
 8   17548124   6612788  18183670   4827718
 9   24386719  11238747  24299539  11554510
10   10821942   3489294  10191112   4594906
11   25751171  10131274  25803717  10112944
12   26990178  13867157  22574938  15556845
~~~

For each pair [pressure.py](pressure.py) finds a suitable $`\epsilon`$ on the grid of spacing $`10^{-8}`$, verifies the inequalities above and checks $`\prod_h L_h^2<1.01056`$. It checks the logarithms with rational series bounds. Section 3 gives at most $`\operatorname{poly}(N)(9\cdot21^{13}\sqrt{1.01056})^N`$ words for some choices of matchings and shifts on $164N$ qubits. This proves the bound at the top of the page. See [reproduction commands](SIGNED.md#reproduction).
