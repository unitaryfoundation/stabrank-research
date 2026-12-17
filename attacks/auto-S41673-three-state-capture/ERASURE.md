# A two-qubit projection bound for products of Pauli eigenstates

**Proposed proof, 16 December 2026.** Let $V$ be spanned by $K$ products of single-qubit stabilizer states. Every site can use all six letters. Set $F=\cos^2(\pi/8)$ and $p=0.709856472$. We prove
~~~math
 \|P_V T^{\otimes n}\|^2\le F^n K^{1/p}.                             \tag{1}
~~~
Thus a vector in $V$ within Euclidean distance $\delta<1$ of the target requires
~~~math
 K\ge(1-\delta^2)^p 2^{0.16216436625 n}.
~~~
The one-site argument in [Section 9](README.md#9-an-extra-projection-in-the-six-outcome-bound) gave **0.15630997461**. A two-qubit contraction can kill both letters in the same word. Counting the two hits separately overestimates how many words disappear. Three entangled tests correct for this overlap.

The proof allows entanglement in the test because we discard both tested sites. It uses the product restriction on the list to ensure that contraction leaves all the other factors unchanged.

## 1. What failure would imply

Use the local Clifford frame of [Section 1](README.md#1-phases-relative-to-a-nearest-product-state). Write $c=1/\sqrt2$, $t=\sqrt2-1$, $D=t^2$, $h=\sqrt F(1,t)$ and $g=\sqrt F(-t,1)$. The target is $h^{\otimes n}$. The ratio $\langle g|\sigma\rangle/\langle h|\sigma\rangle$ sorts the six letters into three pairs.

| Pair | Letters | Ratios, up to order |
| --- | --- | --- |
| A | $0,+$ | $\pm t$ |
| M | the two Y eigenstates | $\pm i$ |
| B | $1,-$ | $\pm1/t$ |

We use induction on $n$. One product has fidelity at most $F^n$. For $K\ge2$ and $n\le3$ the right side of (1) exceeds one. Suppose a unit vector $f\in V$ violates the bound on squared overlap in (1). Put $a=h/\sqrt F$. For one or two sites $S$, define
~~~math
 u_S=\frac{(I_S\otimes\langle a^{\otimes (n-|S|)}|)f}{\langle a^{\otimes n}|f\rangle}.
~~~
For a bra $b$ on $S$, let $d_b$ be the fraction of list entries surviving contraction, and $q_b$ the squared norm of the contracted vector. The bra need not be normalized. By induction on the surviving list,
~~~math
 |b u_S|^2\le d_b^{1/p}q_b,                                         \tag{2}
~~~
strictly if the left side is nonzero. Indeed the remaining vector lies in a span of at most $Kd_b$ products, and the original squared overlap with $a^{\otimes n}$ is greater than $K^{1/p}$.

Write $u_i=\sqrt F(h+t\zeta_i g)$ and $Q_i=q_{\langle h|}$ at site $i$. Then $Q_i\ge F$ and $|\zeta_i|\le1$ by (2) in the $h,g$ basis. Put $z_i=|\Re\zeta_i|$. We have
~~~math
                         z_i<0.673.                                  \tag{3}
~~~
Here is the calculation using [Section 7.1](README.md#71-a-one-qubit-inequality). For the six normalized Pauli bras the surviving fractions sum to five. Thus (2) requires the sum of the six ratios $(|bu_i|^2/q_b)^p$ to be strictly below five, counting $0/0$ as zero. Section 7.1 bounds this sum below by
~~~math
 2+b(z_i)^p+b(-z_i)^p+2(F+(1-F)z_i^2)^p,\qquad
 b(z)=\frac{c(1+z)/2}{2t-Dc(1+z)/2}.
~~~
In the notation there the real part of the second coordinate is $c(1+\Re\zeta_i)/2$. The proof through the concavity step applies since $1-p>tc(1+p)/(4-tc)$. This lower bound is concave in $z_i^2$, exceeds $5.0001$ at $0.673$ and equals five at one. This proves (3).

## 2. Five tests on the same pair

Choose two sites, temporarily called 1 and 2. Write
~~~math
\begin{aligned}
 u_{12}&=F(hh+t\zeta_1 gh+t\zeta_2 hg+\theta gg),\\[2pt]
 Q&=(Q_1+Q_2)/2,\qquad L=q_{\langle hh|},\\[2pt]
 N&=q_{\langle gg|}=1-2Q+L .
\end{aligned}
~~~
The first three coordinates follow by contraction with $h$. Since $N\le1-F$, (2) gives $|\theta|\le\sqrt{1-F}/F<0.45$.

In the table, $h,g$ in a bra denote their duals. Average over independent uniform signs and both orders of the two sites. The single-site M test discards just the site it tests. Each $d$ or $q$ with a test subscript denotes this average. Use any $0\le k\le1$.

| Test | Bra | Average $q$ | Weight |
| --- | --- | ---: | ---: |
| AB | $(h\pm g/t)\otimes(h\pm t g)$ | $1+4(Q-L)$ | $8$ |
| M | $h\pm i g$ | $1$ | $8-2k$ |
| X | $hh\pm i gg/t$ | $L+N/D$ | $k$ |
| Y | $hh\pm gg$ | $L+N$ | $2$ |
| Z | $hh\pm i t gg$ | $L+DN$ | $k$ |

**Counting.** Let $P_{UV}$ be the fraction of entries of unordered type $UV$ on these two sites, and $m$ the mean fraction of M letters. AB kills on average $(1-m)/2-P_{AB}/8$. The subtraction corrects for a double count when the order and both signs match. M kills $m/2$. By multiplying the two ratios, X kills $P_{AM}/2$, Y kills $(P_{AB}+P_{MM})/2$, and Z kills $P_{MB}/2$. Since $2m=P_{AM}+2P_{MM}+P_{MB}$, the weighted survival is
~~~math
 \mathcal D=8d_{AB}+(8-2k)d_M+kd_X+2d_Y+kd_Z
            =14-(1-k)P_{MM}\le14.                                   \tag{4}
~~~
We will show that (2) forces this same quantity to exceed 14 for a suitable pair.

## 3. Lower bounds for survival

Set $\nu=2p/(1+p)$ and
~~~math
\begin{aligned}
 G(w)&=\frac{|1+w|^\nu+|1-w|^\nu}{2},\\[2pt]
 \eta(b)&=\frac{1-G(b)}{b^2},\qquad
 \omega(b)=\frac{(1+b^2)^{\nu/2}-1}{b^2}.
\end{aligned}
~~~
For real $x,y$ with $|x|\le b\le1$ and $|y|\le e$,
~~~math
 G(x+iy)\ge (1+y^2)^{\nu/2}-\eta(b)x^2
           \ge 1+\omega(e)y^2-\eta(b)x^2.                             \tag{5}
~~~
For real inputs the nonconstant even binomial coefficients are negative, so $G$ is concave in the square on $[0,1]$. For the complex case, factor out $(1+y^2)^{\nu/2}$. The two bases raised to $\nu/2$ have the same mean as for the real input $x/\sqrt{1+y^2}$ and smaller separation. Concavity proves the first bound. For $b=1$ it holds for arbitrary $x$ since $G$ increases on $[1,\infty)$. The second bound is the chord in $y^2$.

**Linear estimate.** If $|bu_S|^2=F^j|w|^2$ on $j$ sites, then for any $q_0,v>0$, with $R=(F^j v/q_0)^p$,
~~~math
        d_b+p R v\,q_b/q_0\ \ge\ (1+p)R|w|^\nu .                    \tag{6}
~~~
Substitute $q_b\ge F^j|w|^2 d_b^{-1/p}$ and minimize over $d_b$ at $R|w|^\nu$. The zero case is immediate. For a family with average $q$ one can also apply Hölder to (2), giving
~~~math
 \overline d\ge (F^j/\overline q)^p
                     \big(\mathbb E |w|^\nu\big)^{1+p}.               \tag{7}
~~~

Use the following parameters. The three intervals cover (3), so at least two of the $n\ge4$ sites belong to the same interval. Choose this pair in (4).

| Range of both $z_i$ | $k$ | $v$ for AB | $\ell$ |
| --- | ---: | ---: | ---: |
| $[0,0.30]$ | 1 | 1 | 0.735231449217105 |
| $[0.30,0.55]$ | 1 | 1 | 0.735231449217105 |
| $[0.55,0.673]$ | 0.8 | 0.97 | 0.729121202707601 |

Use (6) with $q_0$ from the table of tests at $Q=F,L=\ell$ and with $v=1$ except on AB. Put $q=1+4(F-\ell)$ and define the coefficients
~~~math
\begin{aligned}
 A&=8(F^2v/q)^p,\qquad M=(8-2k)F^p,\\[2pt]
 s_w&=\ell+w(1-2F+\ell),\qquad H_w=m_w(F^2/s_w)^p,\\[2pt]
 (m_{1/D},m_1,m_D)&=(k,2,k).
\end{aligned}
~~~
Write $(X,Y,Z)=(H_{1/D},H_1,H_D)$ and $C=A(1+p-pv)+X+Y+Z-14$. The terms from the differences of the actual average norms and the reference values in (6) sum to $B_Q(Q-F)+B_L(L-\ell)$, where
~~~math
\begin{aligned}
  B_Q&=p\left(-4Av/q+\sum_w2wH_w/s_w\right)>2.2,\\[2pt]
  B_L&=p\left(4Av/q-\sum_w(1+w)H_w/s_w\right),\qquad |B_L|<10^{-10}.
\end{aligned}
~~~
Thus the choice of $\ell$ makes the dependence on $L$ negligible, even allowing the entire interval $[0,1]$. With $\mathbb E_i$ denoting the mean over the two orders, put
~~~math
 U=\mathbb E_{i,\epsilon,\tau}
 |1+\epsilon\zeta_i+\tau D\zeta_j+\epsilon\tau\theta|^\nu,\qquad j\ne i.
~~~
Using (6) on AB, X, Y and Z, we obtain
~~~math
 \begin{aligned}
 \mathcal D-14\ \ge\ &C+2.2(Q-F)-10^{-10}+(8-2k)d_M\\[2pt]
 &+(1+p)\left[A(U-1)+X(G(i\theta/t)-1)
                +Y(G(\theta)-1)+Z(G(it\theta)-1)\right].
 \end{aligned}\tag{8}
~~~
For $r=0.45$, the last three terms inside the brackets are at least $R_\theta(\Re\theta)^2+I_\theta(\Im\theta)^2$ with
~~~math
\begin{aligned}
 R_\theta&=X\omega(r/t)/D-Y\eta(r)>0,\\[2pt]
 I_\theta&=Y\omega(r)-X\eta(1)/D-ZD\eta(tr)>0.
\end{aligned}
~~~
This follows by applying (5) to each term and dropping the positive real contribution from Z.

## 4. When both real parts are small

Write $y_i=\Im\zeta_i$, $a_0=0.30$, $b=(Da_0+r)/(1-a_0)<1$ and
~~~math
\begin{aligned}
 J&=\frac{A\eta(b)}{(1-a_0)^{2-\nu}},\\[2pt]
 H&=(1+a_0(1+D)+r)^2+(1+D+r)^2,\qquad
 \alpha=(\nu/2)H^{\nu/2-1}.
\end{aligned}
~~~
For the AB test,
~~~math
 A(U-1)\ge
 \mathbb E_i\big[-(A\eta(a_0)+JD^2)z_i^2+A\alpha y_i^2\big]
             -J(\Re\theta)^2.                                       \tag{9}
~~~
To verify this, take real parts first. For fixed $i,\epsilon$ the real amplitude is $u+\tau v'$ where $u=1+\epsilon\Re\zeta_i\ge1-a_0$ and $v'=D\Re\zeta_j+\epsilon\Re\theta$. Its mean absolute $\nu$-power over $\tau$ is $u^\nu G(v'/u)$. Since $|v'/u|\le b$, this is at least $u^\nu-J(v')^2/A$. The mean over $\epsilon$ removes the cross term in $(v')^2$. The squared modulus of the full complex amplitude is at most $H$, so restoring its imaginary part adds at least $\alpha$ times the square of that part by the derivative bound. After averaging signs this square contributes at least $y_i^2$.

For M apply (6) and (5). This gives
~~~math
 (8-2k)d_M\ge M+(1+p)MD\,\mathbb E_i
             [\omega(ta_0)z_i^2-\eta(t)y_i^2].
~~~
The following inequalities make all quadratic coefficients in (8) nonnegative.
~~~math
 R_\theta>J,\qquad MD\omega(ta_0)>A\eta(a_0)+JD^2,\qquad
 A\alpha>MD\eta(t).
~~~
The remaining constant is positive since $C+M>1.9\cdot10^{-9}$. This contradicts (4).

## 5. When one sign can nearly cancel

For the other two intervals, the ratio $v'/u$ in Section 4 may be large. We combine the two signs on the B site **before** taking the power. This works because switching that sign can only affect entries with a B letter there.

Let $B_j$ denote that fraction. Apply (7) to the two single-site bras $h\pm t g$ at site $j$. Their mean survival is $1-B_j/2$, so
~~~math
 B_j\le2-2\left(\frac{F}{Q_j+D(1-Q_j)}\right)^pG(D\zeta_j)^{1+p}
 \le 0.044+1.4(Q_j-F).                                               \tag{10}
~~~
For the second inequality, first drop the imaginary part and then bound $G(D\zeta_j)$ below by $G(0.673D)$ using (3). Take the tangent of the resulting concave upper bound at $Q_j=F$.

**Grouping two signs.** In the AB test fix $i,\epsilon$. Denote the two surviving fractions by $d_+,d_-$, their mean by $d$, half their difference by $e$, and the mean of the two squared norms by $\bar q$. Then $|e|\le B_j/2$. By (2), the triangle inequality and Cauchy–Schwarz,
~~~math
 F^2 |1+\epsilon\zeta_i|^2
 \le \bar q\,(d_+^{1/p}+d_-^{1/p})/2.
~~~
Put $R=A/8$ and $d_0=R|1+\epsilon\zeta_i|^\nu>0$. We claim
~~~math
 d+pRv\,\bar q/q\ge (1+p)d_0-0.39\,e^2/d_0.                          \tag{11}
~~~
Here $q$ is the reference value from Section 3. To see the error term, write $W=((d_+^{1/p}+d_-^{1/p})/2)^p$ and $j_0=2^{1-p}$. Then
~~~math
        d\le W\le j_0 d,\qquad W^2\le d^2+(j_0^2-1)e^2.
~~~
For the second bound divide by $d^2$. The mean of $(1\pm e/d)^{1/p}$ has nonnegative even coefficients since $1<1/p<2$. It is convex in $(e/d)^2$, and raising to $2p>1$ preserves convexity. Use the chord between zero and one. The first bound follows from convexity and the endpoint maximum.

With $s=W/d_0$ the left side of (11) divided by $d_0$ is at least $d/d_0+p s^{-1/p}$. If $s\le0.7$, then $s/j_0+p s^{-1/p}$ is decreasing there and exceeds $1+p$ at $0.7$. Otherwise
~~~math
 W-d\le\frac{(j_0^2-1)e^2}{W+d}
 \le\frac{j_0^2-1}{0.7(1+1/j_0)}\frac{e^2}{d_0}<0.39\, e^2/d_0
~~~
when $e\ne0$, and $s+p s^{-1/p}\ge1+p$. This proves (11), also for $e=0$.

Use (11) in place of (6) on AB. In (8) we may replace $U$ by $\mathbb E_i G(\zeta_i)$ at a cost bounded by
~~~math
 \frac{0.39\cdot8}{A}\big((1+a_1)^{-\nu}+(1-a_1)^{-\nu}\big)
        \mathbb E_j B_j^2
 \le 2.15\,\mathbb E_j B_j^2 < 0.00417+(Q-F),                        \tag{12}
~~~
where $a_1$ is the upper endpoint of the interval. Indeed the sign average of $|1\pm\zeta_i|^{-\nu}$ is largest for a real part of magnitude $a_1$ and zero imaginary part. Then use (10) and the chord for the square on $0\le Q_j-F\le0.15$.

For M use (7) separately at each site. By (5) and the tangent to the convex power $1+p$,
~~~math
 G(it\zeta_i)^{1+p}\ge(1+Dz_i^2)^p
    -(1+p)(1+Da_1^2)^{p\nu/2}D\eta(t)y_i^2.
~~~
The positive contribution from $G(\zeta_i)$ covers this loss, since $A\omega(1)>M(1+Da_1^2)^{p\nu/2}D\eta(t)$. We are left with
~~~math
 \mathcal D-14\ge \mathbb E_i
   \big[C+(1+p)A(G(z_i)-1)+M(1+Dz_i^2)^p\big]-0.00417-10^{-10}.
~~~
The bracket is concave in $z_i^2$. It exceeds $0.0045$ at **both** endpoints in each of the two intervals. This again contradicts (4), proving (1) by induction.

## 6. Reproduction

Run [verify_erasure.py](verify_erasure.py) in this directory with Python 3.10 or later. The script enumerates all 36 ordered pairs in (4). It encloses every scalar comparison using rational endpoints and the log and exponential series from [verify.py](verify.py). The smallest margin is in Section 4. The check includes the possible loss from $L-\ell$. There is no discretization of the possible complex amplitudes.

To obtain the rank bound, any vector in $V$ within distance $\delta$ of the unit target gives squared projection at least $1-\delta^2$. Apply (1) and $p\log_2(1/F)>0.16216436625$.
