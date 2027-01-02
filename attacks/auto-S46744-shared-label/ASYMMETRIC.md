# Checking unequal wire prices

This proves (2) of [SMALL.md](SMALL.md). Use the same notation and assume the general rectangular upper bound in [Amanov, van den Berg and Zuiddam, Theorem 1.2](https://arxiv.org/abs/2610.30054). The remaining argument uses the finite matrix bounds of that note and rational comparisons in [verify_asymmetric.py](verify_asymmetric.py). Write $\log$ for $\log_2$ and $\ln$ for the natural logarithm.

## 1. Two scalar parameters

For $0<t\le1$ it suffices to handle
~~~math
\begin{aligned}
 &\frac vt= \frac12+D(r-\tfrac12)+z,\quad
 \frac ut= \frac12+D(r-\tfrac12)-z,\\[2pt]
 &D=1-4z^2,\qquad 0\le z<\tfrac12,\quad r\ge\tfrac12 ,
\end{aligned}
~~~
where $1/t=1+D y(r)$ and $y(r)=(2r-1)^2/(4r-1)$.

Here is the reduction. For nonnegative $l,m,n$, the assumed rectangular upper bound gives
~~~math
    4(tmn+uln+vlm)\le(l+m+n)^2.
~~~
Indeed apply it to the shape $(mn,ln,lm)$. In the region where the answer is the sum of the two largest entries this is still an upper bound by the square of a difference. Zero entries follow by continuity. Minimize the resulting quadratic in $l\ge0$. For every $m,n\ge0$ we obtain
~~~math
  (2v-1)m+(2u-1)n
    \le\sqrt{(1-t)(m+n)^2+t(m-n)^2}.
~~~
The right side is the maximum of $m X+n Y$ for
~~~math
 (X,Y)=\left(\sqrt{1-t}\,\alpha+\sqrt t\,\beta,\,
              \sqrt{1-t}\,\alpha-\sqrt t\,\beta\right),\qquad
                 \alpha^2+\beta^2\le1.
~~~
The ellipse plus the negative quadrant is closed and convex. A separating normal must be nonnegative. Hence some point of this ellipse dominates $(2v-1,2u-1)$ coordinatewise. Increase $\alpha$ to the upper boundary and swap $B,C$ if necessary. We may use $0\le\beta\le\sqrt t$, since on the boundary both coordinates are nonincreasing after $\beta=\sqrt t$. At $t=1$ we may take limits from below.

Put $z=\beta/(2\sqrt t)$ and $x=1/t-1$. Then the mean price divided by $t$ is $\frac12(1+x+\sqrt{x(x+D)})$. For $D>0$ put $y=x/D$ and $r=(1+y+\sqrt{y(y+1)})/2$. This has the stated inverse $y(r)$. The boundary $D=0$ follows by taking $z\uparrow1/2$ at fixed $x$.

## 2. The score of a block

After taking the $1/t$ power in (2), it suffices to bound the total score by $k$. Put $h=z\ln2$, $\gamma=\log(p/q)$, $m=\log(pq)/(2b)$ and
~~~math
  F(r)=2m(r-1/2)-(1+c)y(r),\qquad
  A(r)=2^{b(m-c+F(r))}.
~~~
The block score and its rescaling are
~~~math
 \begin{aligned}
 w &=p^{v/t}q^{u/t}2^{b[1-(1+c)/t]},\\[2pt]
 e^{b h^2}w&=A(r)\exp\{\gamma h+L(r)h^2\},\qquad
 L(r)=b\big(1-4F(r)/\ln 2\big).
 \end{aligned}
~~~
Here $r$ is common to all blocks. We seek a sum at most $k e^{b h^2}$ after rescaling.

Since $y'(r)=1-(4r-1)^{-2}$, maximizing the concave function $F$ gives
~~~math
     f=\max_r F(r)=\frac{1+c-m-\sqrt{(1+c)(1+c-2m)}}2.
~~~
We have $0\le f\le1/(16a)<\ln(2)/4$ by taking $r=1/2$ for the lower bound and $m=1/2$ for the upper. Thus $L(r)\ge0$. Write $`A_*=2^{b(m-c+f)}`$ and $`L_*=b(1-4f/\ln 2)`$. For full pieces $A_*=(3/2)^b$. At each $h\le(\ln2)/2$ replacing $F(r)$ by $f$ increases the rescaled score, since the coefficient of $F$ in its logarithm is $b(\ln2-4h^2/\ln2)\ge0$.

## 3. The resource inequalities

For every shape the following vector $V_{pq}$ is available. Each coordinate summed over all pieces is at most $k$.

- For $b=1$ take $(p,q)$.
- For $b=2$ take $(p,q,K)$, using the normalized three-dimensional Koszul bound of Section 1 in the small-block proof.
- For $b=3$ take $(p,q,K,K',J)$, using the two five-dimensional Koszul bounds divided by four and the quadratic bound in Section 3. We use the stronger entries $5/2$ and $25/8$. The script computes the entries by elimination over the two-element field, which gives lower bounds on the complex ranks of the integer matrices.

Consequently a nonnegative combination of coordinates with coefficient sum at most one can pay for any pointwise smaller vector of scores. The constant lists in the verifier are witnesses for such comparisons.

## 4. The interval away from zero

Take $H=1/8$. On $[H,(\ln2)/2]$, majorize each rescaled score by $A_*\exp(\gamma h+L_*h^2)$. This is convex, so interpolate by chords at
~~~math
               0.125,\quad0.16,\quad0.20,\quad0.25,\quad0.30,\quad0.347.
~~~
The last point extends just the majorant. At each endpoint the script uses the corresponding row of DUAL divided by $10^4$ to bound the majorant divided by $1+b h^2$ by a combination of $V_{pq}$. Each row has nonnegative entries of sum at most $0.997$. Thus the sum of the chords is at most $0.997 k(1+b h^2+b/1600)$, since each interval has length at most $1/20$. This is at most $k(1+b h^2)\le k e^{b h^2}$.

## 5. Three coefficients near zero

Put $\theta=h/H\in[0,1]$. For each shape write $A=A(r)$, $L=L(r)$. Its rescaled score is bounded by
~~~math
\begin{aligned}
 &(1-\theta)^2 A + 2\theta(1-\theta)A(1+\gamma H/2)+\theta^2 U,\\[2pt]
 &U=A_*\left[\exp(|\gamma| H+L_* H^2)+(\gamma-|\gamma|)H\right].
\end{aligned}
~~~
Indeed, keep the constant and linear terms in the exponential. Bound the remaining terms by replacing $\gamma$ by $|\gamma|$ and $\theta^j$ by $\theta^2$ for $j\ge2$. This first gives the same expression for $U$ at $A,L$. To see why one can use $`A_*,L_*`$, differentiate this last coefficient in $F$. After dividing by $b A\ln 2$, the derivative is
~~~math
 (1-4H^2/(\ln2)^2)\exp(|\gamma|H+L H^2)+(\gamma-|\gamma|)H>0,
~~~
since $|\gamma|\le3$ and $L\ge0$.

It therefore suffices to show that the respective sums of $A$, $A(1+\gamma H/2)$ and $U$ are bounded by $k,k,k(1+b H^2)$. The first row of DUAL proves the last inequality. For $b=1,2$ use $A_*$ in the first two inequalities and the coefficients in the function named short. They sum to one in each case.

## 6. The integer step for three qubits

For each of the first two coefficients use $A_*$ provisionally and round the resulting bound **up** to multiples of $1/160000000$. Write $u_i$ for these rounded bounds by shape. Use respectively the vectors
~~~math
\begin{aligned}
 \lambda&=10^{-6}(271552,271552,0,0,465518)\\[2pt]
 \text{or}\quad \lambda&=10^{-6}(360049,184268,28126,0,436423).
\end{aligned}
~~~
The verifier checks $g_i=\lambda\cdot V_i-u_i\ge0$. Any possible violation then satisfies
~~~math
                 \sum_i n_i g_i <64\left(\sum_j\lambda_j-1\right).
~~~
Every partial shape has positive slack. Five partial shapes already violate this strict inequality. Generate the allowed multisets of partial shapes recursively, pruning at the displayed threshold. For the four full shapes the ordinary flattenings give upper counts $8,8,16,16$ in order $(1,8),(8,1),(2,4),(4,2)$. Their sum is at most 19 by Section 4 in the small-block proof.

For each multiset take $k_0=\lceil\max_j\sum_i n_i V_{ij}\rceil$. Discard $k_0>64$. If $\sum_i n_i u_i\le k_0$ the check is finished, since $k_0\le k$. There are 212,612 cases for the first coefficient and 265,718 for the second after pruning. Only three and four, respectively, require using the same $r$ for every shape.

For these few cases bound
~~~math
              \log A(r)=r\log(pq)-bc-b(1+c)y(r)
~~~
on intervals of length $1/200$ starting at $1/2$. The tangent at the left endpoint is an upper bound by concavity. Use its larger endpoint value for the whole interval, exponentiate and sum the resulting bounds, including the factor $1+\gamma H/2$ for the second coefficient. All log scores are decreasing past $1.3$ by the derivative formula. Each comparison passes. Summing the three coefficients now gives $k(1+b h^2)$ as required.

The script uses downward binary logarithms by repeated squaring, reciprocals for upward logarithms, integer square roots and a degree-24 exponential series with a geometric tail. It requires no optimization package or floating-point inputs.
