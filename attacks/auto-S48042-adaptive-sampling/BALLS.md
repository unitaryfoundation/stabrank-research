# How much can the two nearest stabilizers save?

Write $R=R_n(\delta)$ for the minimum number of products of $|+\rangle$ and $|+i\rangle$ needed to approximate $T^{\otimes n}$ to Euclidean error $\delta$. Allow arbitrary complex coefficients. For each fixed $0<\delta<1$,
~~~math
              R\ \ge\ a\xi^n-O_\delta(2^{0.193246 n}).                \tag{1}
~~~
Here $a=(1-\delta^2)/\delta^2$, $\rho=1/\sqrt2$, $F=(1+\rho)/2$, $\xi=1/F$, $\kappa=\log_2\xi$, and $t=(1-\rho)/(1+\rho)$. All logs are binary.

The [sampling construction](README.md) saves $\Omega_\delta(n^{-0.270473}2^{0.134307 n})$ terms compared with $a\xi^n$. This note improves the exponent in the upper bound on those savings from $0.198470$ to $0.193246$. The restriction to two local letters matters. The proof uses their particular Gram matrix.

## A family of matrices

By Section 1 of the sampling argument, there are weights $w$ of total mass one on at most $R$ binary words such that
~~~math
   E=\sum_{z\ne0}t^{|z|}|\widehat w(z)|^2\le 1/a,\qquad
   \widehat w(z)=\sum_y w(y)(-1)^{y\cdot z}.
~~~
We have $R\le aF^{-n}+1$ by independent sampling and rescaling.

Take any countable family of nonnegative functions $p_j$ on the cube such that
~~~math
    \sum_{j,x}p_j(x)p_j(x+z)\le F^n t^{|z|}.                          \tag{2}
~~~
Set $s_j=\sum_xp_j(x)$, $B=\sum_j s_j^2\le1$ and for $0<r<1$ set
~~~math
    M_r=\sum_j s_j^{1-r}\sum_x p_j(x)^{1+r}.
~~~
We claim
~~~math
             R\ge aF^{-n}\big[B-(3+a)F^{-nr}M_r\big].                \tag{3}
~~~

For each $j$, use the matrix with entries
~~~math
   M^{(j)}_{xy}=\sqrt{p_j(x)p_j(y)}\,\widehat w(x+y).
~~~
It has diagonal $p_j$ and rank at most $R$ by the character expansion. Write $L_j$ for the sum of the squared moduli of its off-diagonal entries. Equation (2) gives $\sum_j L_j\le F^n E$.

Omit rows and columns with $p_j(x)>F^n s_j$. If their total mass is $u$, the remaining principal submatrix has squared Frobenius norm at least $(s_j-u)^2/R$ by the trace inequality. Subtracting its diagonal yields
~~~math
     R L_j\ge s_j^2-2s_j u - R\sum_{p_j(x)\le F^n s_j}p_j(x)^2.
~~~
For the omitted entries, $p_j(x)\le p_j(x)^{1+r}(F^n s_j)^{-r}$. For the others, $p_j(x)^2\le p_j(x)^{1+r}(F^n s_j)^{1-r}$. Summing and using $RF^n\le a+1$ proves (3). Zero functions can be dropped.

## Starting from a Hamming ball

Fix an integer $0\le m<n/2$. Write $C(z)=(1+z)/(1-z)$ and define
~~~math
    f_j(x)=[z^{m-|x|}]\frac{C(z)^j}{1-z},\qquad j=0,1,\ldots
~~~
A negative coefficient index gives zero. The first function is the indicator of a Hamming ball. Each subsequent one is obtained by multiplying by $1+2z+2z^2+\cdots$ before reading the coefficients. For fixed $n,m$ the entries grow at most polynomially in $j$.

For $|y|=d$ let $K_d=\sum_{j,x}\rho^j f_j(x)f_j(x+y)$. The key identity is
~~~math
 (1+\rho)(t K_d-K_{d+1})=D_d,\quad
 D_d=[z^m u^m](z+u)^d(1+zu)^{n-d-1}\ge0\quad(0\le d<n).             \tag{4}
~~~
Indeed each agreeing coordinate contributes $1+zu$ and each differing one contributes $z+u$. Summing a geometric series gives
~~~math
 K_d=[z^m u^m]\frac{(z+u)^d(1+zu)^{n-d}}
 {(1-z)(1-u)-\rho(1+z)(1+u)}.
~~~
The denominator is $(1+\rho)[t(1+zu)-(z+u)]$, proving (4). Thus
~~~math
       p_j(x)=\sqrt{F^n/K_0}\,v^j f_j(x),\qquad v=\sqrt\rho,
~~~
satisfies (2).

## Two estimates

Let $b=(1-v)/2$. Choose $b<\alpha<1/2$, $m=\lfloor\alpha n\rfloor$, and put $Z=C(v)=(1-b)/b$. Write $U_j=\sum_x f_j(x)$ and $L=\sum_j v^{2j} U_j^2$. We first bound $L$ below. For $0<q<1$,
~~~math
   \sum_j q^j f_j(x)=\frac{C(q)^{m-|x|}}{1-q}
        \mathbf1_{\{|x|\le m\}},                                       \tag{5}
~~~
by the geometric series. Take $q=v(1-1/n)$ for $n\ge2$. Summing (5) over $x$ and keeping a single weight nearest $bn$ gives
~~~math
  \sum_j q^j U_j\ge
  \frac{Z^m(1+1/Z)^n}{\operatorname{poly}(n)} .
~~~
Indeed $C(q)/Z=1+O(1/n)$ and that weight has binomial probability of order $n^{-1/2}$. Cauchy–Schwarz gives $L\ge(1-(q/v)^2)(\sum_j q^j U_j)^2$. Consequently
~~~math
        \frac{F^n}{K_0}=\frac B L\le\frac1L
           \le\frac{\operatorname{poly}(n)}{Z^{2m}(1+1/Z)^{2n}}.       \tag{6}
~~~

**Lost mass.** Expanding (4) from $0$ to $d$ gives
~~~math
  1-B=\frac{F^n}{(1+\rho)K_0}
      \sum_{d=1}^n\binom nd\sum_{h=0}^{d-1}t^{d-1-h}D_h .
~~~
Take $z_0=\alpha/(1-\alpha)$ and $y_0=2z_0/(1+z_0^2)>t$, since $z_0>1/Z$. Positivity of coefficients in (4) gives
~~~math
 D_h\le z_0^{-2m}(1+z_0^2)^{n-1} y_0^h.
~~~
Use $\sum_{h<d}t^{d-1-h}y_0^h=(y_0^d-t^d)/(y_0-t)$. The double sum is at most a constant times $z_0^{-2m}(1+z_0)^{2n}$. Substituting (6) yields
~~~math
    1-B\le\operatorname{poly}(n)\,2^{-2nD_2(\alpha\|b)},\qquad
 D_2(\alpha\|b)=\alpha\log\frac{\alpha}{b}+
      (1-\alpha)\log\frac{1-\alpha}{1-b}.                              \tag{7}
~~~

**Moment.** Choose $s,u>0$ with $vs,vu<1$ and $s^{1+r}u^{1-r}\ge1$. Put $X=C(vs)$ and $Y=C(vu)$. For each $x$,
~~~math
 \sum_j s_j^{1-r}p_j(x)^{1+r}
 \le \left(\sum_j u^j s_j\right)^{1-r}
       \left(\sum_j s^j p_j(x)\right)^{1+r}.
~~~
To see this, insert the tilts in each summand, bound $u^j s_j$ by its sum, and use $\sum a_j^{1+r}\le(\sum a_j)^{1+r}$ for nonnegative entries. Using (5) twice and extending each binomial sum through weight $n$ gives
~~~math
 M_r\le\frac{F^n}{K_0}\,
  \frac{Y^{m(1-r)} X^{m(1+r)}(1+1/Y)^{n(1-r)}
       (1+X^{-1-r})^n}{(1-vu)^{1-r}(1-vs)^{1+r}} .                  \tag{8}
~~~

By (3), (6)–(8), the saving $a\xi^n-R$ is bounded by a polynomial times $2^{n\max(e_1,e_2)}$, where
~~~math
 \begin{aligned}
 e_1&=\kappa-2D_2(\alpha\|b),\\[2pt]
 e_2&=(1+r)\kappa+(1-r)\log(1+1/Y)+\log(1+X^{-1-r})\\[2pt]
 &\qquad -2\log(1+1/Z)+\alpha\log\frac{X^{1+r}Y^{1-r}}{Z^2}.
 \end{aligned}
~~~
Take $(\alpha,r,s,u)=(0.12504,0.43583,0.98359,1.043009646)$. The [integer verifier](verify_balls.py) checks the tilt conditions and $e_1<0.193242$, $e_2<0.19324523$. The strict margin absorbs the polynomial in (1).

## Finite certificates at error 1/2

Since $K_{2m+1}=0$, solving (4) backwards gives
~~~math
  K_0=\frac{1}{1-\rho}\sum_{i=0}^m
       \binom{2i}i\binom{n-1-2i}{m-i}t^{-2i}.
~~~
For an integer trial rank $R_0$, apply the column projection argument of Section 5 of the sampling note to each unscaled matrix with diagonal $f_j$. If $R\le R_0$, its off-diagonal sum of squares is at least
~~~math
 H_j(c)=-R_0 c^2+\sum_x\big[2c f_j(x)-f_j(x)^2+(f_j(x)-c)_+^2\big].
~~~
Zero rows contribute zero. Any $c\ge0$ is valid. Start with $k=0$ and total mass $S=\sum f_j$. While some remaining value exceeds $S/(R_0-k)$, remove all occurrences of that largest value, subtract their mass from $S$ and increase $k$ by their multiplicity. The strict inequality keeps $k<R_0$. At termination $c=S/(R_0-k)$ gives $H_j(c)=S^2/(R_0-k)-\sum_{\rm remaining} f_j(x)^2$.

Therefore if $\sum_{j=0}^{18m+70}\rho^j H_j(c_j)>K_0/3$, the trial rank cannot attain $E\le1/3$. The cutoff can be any finite integer because the discarded squared norms are nonnegative. The verifier takes $R_0$ one below the last column and rounds each contribution down.

| Copies | Radius $m$ | Single matrix | Family of matrices |
| ---: | ---: | ---: | ---: |
| 16 | 6 | 17 | 18 |
| 20 | 7 | 34 | 36 |
| 24 | 5 | 69 | 73 |
| 28 | 5 | 135 | 148 |
| 30 | 5 | 192 | 210 |
| 32 | 6 | 274 | 299 |
| 35 | 6 | 465 | 506 |
| 40 | 7 | 1,114 | 1,191 |
| 45 | 7 | 2,613 | 2,749 |
| 50 | 8 | 6,004 | 6,296 |
| 60 | 9 | 31,005 | 32,978 |
| 80 | 12 | 823,844 | 851,546 |
| 100 | 14 | 20,667,700 | 21,240,910 |
| 128 | 18 | 1,817,092,977 | 1,849,877,334 |
| 150 | 21 | 60,288,049,817 | 61,035,123,111 |

The verifier also checks (4) coefficient by coefficient in $\rho$ against direct Hamming sphere counts for $n\le18$ and $j\le2n$.
