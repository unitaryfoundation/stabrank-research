# A finite family of binomial matrices

**16 December 2026.** Let $R=R_n(\delta)$ be the least number of products of the two nearest one-qubit stabilizers whose complex span approximates $T^{\otimes n}$ at Euclidean error $\delta$. Write
~~~math
\begin{aligned}
 &\rho=1/\sqrt2,\quad F=(1+\rho)/2,\quad \xi=1/F,\\[2pt]
 &\kappa=\log_2\xi,\quad t=\xi-1,\quad a=(1-\delta^2)/\delta^2 .
\end{aligned}
~~~
For fixed $0<\delta<1$ we get
~~~math
 \boxed{\displaystyle
       R_n(\delta)\ge a\xi^n-O_\delta\!\left(n^{-1/2}2^{0.19293387109 n}\right).}       \tag{1}
~~~
This improves the exponent 0.193246 in [BALLS.md](BALLS.md). The improvement concerns the lower bound on the number of terms in this dictionary. Only the constructions giving upper bounds on $R_n$ automatically give upper bounds for unrestricted approximate rank. At error $1/2$ the new finite inequalities give $6343\le R_{50}\le7099$ and $854387\le R_{80}\le922436$, using the lists in the [main note](README.md) for the right endpoints.

## 1. A trace estimate with a cutoff

For complex weights $\mu$ of mass one supported on $R$ points of the binary cube, let
~~~math
 \widehat\mu(z)=\sum_y\mu(y)(-1)^{y\cdot z},\qquad
 E=\sum_{z\ne0} t^{|z|}|\widehat\mu(z)|^2 .
~~~
By Section 1 of the main note we may take $E\le1/a$. We have $R\le aF^{-n}+1$ by independent sampling.

Take nonnegative functions $p_j$ on the cube with
~~~math
 \sum_{j,x}p_j(x)p_j(x+z)\le F^nt^{|z|}.                              \tag{2}
~~~
Omit zero functions. Put $s_j=\sum_x p_j(x)$ and $B=\sum_j s_j^2\le1$. As in [BALLS.md](BALLS.md), the matrix with entries $`\sqrt{p_j(x)p_j(y)}\,\widehat\mu(x+y)`$ has rank at most $R$, since each character gives an outer product. Its diagonal is $p_j$. Write $L_j$ for its off-diagonal sum of squares of moduli, so $\sum L_j\le F^n/a$.

Keep the principal submatrix on $p_j(x)\le F^n s_j$, removing diagonal mass $w_j$. Its squared Frobenius norm is at least $(s_j-w_j)^2/R$ by the trace inequality. Subtract its squared diagonal and sum over $j$, using $RF^n\le a+1$. This gives
~~~math
 \begin{aligned}
 R&\ge a F^{-n}[B-(3+a)D],\\[2pt]
 D&=\sum_{j,x}p_j(x)s_j\min\!\left(1,\frac{p_j(x)}{s_j F^n}\right).
 \end{aligned}                                                       \tag{3}
~~~
Indeed the removed mass costs at most $2s_j w_j$ after multiplication by $R$, and each remaining diagonal entry costs $Rp_j(x)^2$.

## 2. A shorter factorization of the same kernel

Fix $0\le m<n/2$ and $\gamma=\sqrt{1-t^2}$. For $0\le j\le m$ use
~~~math
 f_j(i)=t^i\gamma^j\binom{m-i}{j}\quad(0\le i\le m),
 \qquad f_j(i)=0\quad(i>m).
~~~
Let $K_d=\sum_{j,x} f_j(|x|)f_j(|x+z|)$ for $|z|=d$. We claim
~~~math
 tK_d-K_{d+1}=t^{2m+1}D_d,\qquad
 D_d=[w^m v^m](w+v)^d(1+wv)^{n-d-1}\quad(0\le d<n).                 \tag{4}
~~~
Indeed $f_j(i)=t^m[w^{m-i}](\gamma w/t)^j(1-w/t)^{-j-1}$. Summing the geometric series in $j$ gives
~~~math
 K_d=t^{2m+1}[w^m v^m]
       \frac{(w+v)^d(1+wv)^{n-d}}{t(1+wv)-(w+v)}.
~~~
The difference in (4) cancels the denominator. This is the same normalized correlation as in the Hamming ball construction, now with just $m+1$ matrices. How the mass is distributed among the matrices affects the loss in (3).

Since $D_d\ge0$, take $`p_j(x)=\sqrt{F^n/K_0}\,f_j(|x|)`$ to get (2). Write $S_j=\sum_i\binom ni f_j(i)$ and $L=\sum_j S_j^2$. Then $F^n/K_0=B/L\le 1/L$. For $u>0$ set
~~~math
 X(u)=\frac{1+\gamma u}{t},\qquad Z=X(1),\qquad b=1/(1+Z).
~~~
For $i\le m$ the binomial theorem gives
~~~math
 \sum_j u^j f_j(i)=t^m X(u)^{m-i}.                                  \tag{5}
~~~

## 3. The two losses

All logs are binary. Choose $b<\alpha<1/2$ and take $m=\lfloor\alpha n\rfloor$. Constants below may depend on fixed parameters.

**Normalization.** At $u=1$ in (5),
~~~math
 L\ \gg\ n^{-1/2}\left[t^m Z^m(1+1/Z)^n\right]^2 .                  \tag{6}
~~~
Indeed put $I\sim\mathrm{Bin}(n,b)$. The contribution with $|I-bn|\le C\sqrt n$ has a fixed positive fraction of the indicated mass before squaring, by Chebyshev's inequality. Given $I=i$ in this range the normalized weights in $j$ are binomial with $m-i$ trials and probability $\gamma/(1+\gamma)$. A fixed positive fraction lies in one interval of length $O(\sqrt n)$ about $(m-bn)\gamma/(1+\gamma)$. Cauchy–Schwarz on that interval gives (6).

**First loss.** For $z_0=\alpha/(1-\alpha)$ set $y_0=2z_0/(1+z_0^2)>t$. This follows from $z_0>1/Z$ and $z_0<1$. Coefficient comparison gives
~~~math
 D_h\le z_0^{-2m}(1+z_0^2)^{n-1}y_0^h .
~~~
For $\epsilon n\le h\le 2m$ there is an extra factor $O(1/n)$ for each fixed $\epsilon>0$. At $w=v=z_0$ the ratio to the displayed bound is the probability that a binomial with $h$ fair trials gives $h/2$ and an independent binomial with $n-h-1$ trials of probability $z_0^2/(1+z_0^2)$ gives $m-h/2$. Each point probability is $O(n^{-1/2})$ by Stirling's formula. For $h>2m$, $D_h=0$.

Iterating (4) gives
~~~math
 1-B=\frac{F^n}{K_0}\, t^{2m+1}
       \sum_{d=1}^n\binom nd\sum_{h<d}t^{d-1-h}D_h .
~~~
Summing $t^{d-1-h}y_0^h$ over $h<d$ gives at most $y_0^d/(y_0-t)$. Terms with $h<\epsilon n$ are exponentially negligible in this bound for small enough fixed $\epsilon$. Indeed for $d\ge 2\epsilon n$ they save a factor $O((t/y_0)^{\epsilon n})$, while $d<2\epsilon n$ gives a binomial lower tail with $2\epsilon<y_0/(1+y_0)$. Thus the factor $O(1/n)$ holds after summing. Using $(1+z_0^2)(1+y_0)=(1+z_0)^2$ and (6) gives
~~~math
 1-B=O\!\left(n^{-1/2}2^{-2nD_2(\alpha\|b)}\right),                  \tag{7}
~~~
where $`D_2(\alpha\|b)=\alpha\log(\alpha/b)+(1-\alpha)\log((1-\alpha)/(1-b))`$.

**Second loss.** Choose $0<r<1$ and $s,u>0$ with $s^{1+r}u^{1-r}\ge1$. Put $X=X(s)$ and $Y=X(u)$. Require $1/(1+X^{1+r})<\alpha$. We will show
~~~math
 D\ll\frac{F^{-nr}}{nL}\left[t^mY^m(1+1/Y)^n\right]^{1-r}
          t^{m(1+r)} X^{m(1+r)}(1+X^{-1-r})^n.                      \tag{8}
~~~

Here are details retaining the factor $1/n$. Define
~~~math
 U_j=\frac{u^j S_j}{t^mY^m(1+1/Y)^n},\qquad
 V_{ij}=\frac{s^j f_j(i)}{t^m X^{m-i}},\qquad
 P_i=\frac{\binom ni X^{-i(1+r)}}{(1+X^{-1-r})^n}.
~~~
Then $P_i$ are binomial probabilities with $n$ trials. For $i\le m$, $V_{ij}$ are binomial probabilities with $m-i$ trials. By (5), $U_j$ are the probabilities of the following experiment. Draw $I$ binomial with $n$ trials and success probability $1/(1+Y)$, discard $I>m$, then draw $j$ binomial with $m-I$ trials and probability $u\gamma/(1+u\gamma)$. Hence
~~~math
                  \sum_j U_j^{1-r}=O(n^{r/2}).
~~~
To see this, divide the range of $j$ into intervals of width $\lceil\sqrt n\rceil$ about $(m-\mathbb E I)u\gamma/(1+u\gamma)$. In the $`l`$th interval on either side the mass is $O(\exp(-c l^2))$ for a fixed $c>0$ by the binomial tail bound for $I$ and then for the conditional draw. Apply concavity within each interval and sum.

For positive $f_j(i)$ put $q_{ij}=f_j(i)/(F^n S_j)$ and $J(q)=\min(q^{-r},q^{1-r})$. Using $\min(1,q)=q^rJ(q)$ in (3) and inserting the tilts, the factor needed in (8) is bounded by
~~~math
      \sum_{i,j:f_j(i)>0} P_i\, U_j^{1-r} V_{ij}^{1+r} J(q_{ij}).     \tag{9}
~~~
For fixed $j$, $q_{i+1,j}\le t q_{ij}$, so $\sum_i J(q_{ij})=O(1)$ on the positive range, by geometric summation on either side of one. Choose $\epsilon>0$ with $1/(1+X^{1+r})<\alpha-\epsilon$. For $i\le m-\epsilon n$ both $P_i$ and $V_{ij}$ are $O(n^{-1/2})$. The rest have exponentially small total $P_i$. Consequently (9) is $O(n^{-1/2}n^{-(1+r)/2}n^{r/2})=O(1/n)$, proving (8).

## 4. Numerical constants

From (3), (6)–(8), the saving $a\xi^n-R$ is at most $O_\delta(n^{-1/2}2^{n\max(e_1,e_2)})$, where
~~~math
 \begin{aligned}
 e_1&=\kappa-2D_2(\alpha\|b),\\[2pt]
 e_2&=(1+r)\kappa+(1-r)\log(1+1/Y)+\log(1+X^{-1-r})\\[2pt]
    &\qquad -2\log(1+1/Z)+\alpha\log\frac{X^{1+r}Y^{1-r}}{Z^2}.
 \end{aligned}
~~~
Use the exact decimals
~~~math
\begin{aligned}
 &\alpha=0.125251875,\qquad r=0.44113545,\\[2pt]
 &s=0.810645342,\qquad u=1.718289683626 .
\end{aligned}
~~~
The [verifier](verify_binomial.py) gives $e_1<0.19293387039$ and $e_2<0.19293387109$. It uses $b=(1-2^{-1/4})/2$ and the rational function $X(u)=(1+v^2+2vu)/(1-v^2)$ with $v=2^{-1/4}$. All comparisons for the exponent are rounded outwards.

## 5. Finite estimates

At error $1/2$ take $R_0$ one below each lower bound in the last column. For each matrix use the trace estimate at a threshold $c$ from [BALLS.md](BALLS.md#finite-certificates-at-error-12). With $a_{ji}=t^i\binom{m-i}j$ the necessary inequality at rank at most $R_0$ is
~~~math
 \sum_{j=0}^m (1-t^2)^j
  \max_{c\ge0}\left[-R_0 c^2+\sum_{i=0}^m\binom ni
        \big(2c a_{ji}-a_{ji}^2+(a_{ji}-c)_+^2\big)\right]\le K_0/3.
~~~
The left side exceeds the right side in every row. To check the inequality with finite precision, bound $`2c a_{ji}+(a_{ji}-c)_+^2`$ from below using the lower endpoint for $`a_{ji}`$ and subtract the upper bound on its square. The verifier finds the threshold on the lower endpoints as in the ball proof. The previous column comes from that proof.

| Copies | Radius $m$ | Ball lower bound | Binomial lower bound |
|---:|---:|---:|---:|
| 16 | 6 | 18 | 18 |
| 20 | 4 | 36 | 37 |
| 24 | 5 | 73 | 74 |
| 28 | 5 | 148 | 150 |
| 30 | 5 | 210 | 213 |
| 32 | 5 | 299 | 302 |
| 35 | 6 | 506 | 509 |
| 40 | 7 | 1,191 | 1,194 |
| 45 | 7 | 2,749 | 2,763 |
| 50 | 8 | 6,296 | 6,343 |
| 60 | 9 | 32,978 | 33,129 |
| 80 | 12 | 851,546 | 854,387 |
| 100 | 14 | 21,240,910 | 21,271,557 |
| 128 | 18 | 1,849,877,334 | 1,851,401,656 |
| 150 | 20 | 61,035,123,111 | 61,073,253,270 |
| 200 | 27 |  | 169,524,338,015,204 |
| 256 | 34 |  | 1,206,883,679,241,024,868 |

The verifier also checks (4) in the quadratic field by direct counting for every admissible radius through 24 qubits.
