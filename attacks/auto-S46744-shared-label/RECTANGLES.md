# What an intermediate CCZ state can buy in the rectangle argument

An exact T lower bound can be obtained by first preparing CCZ states, then proving that they have high stabilizer rank. This note tests one way to do the second step. Even when the two output wire prices differ, the method below gives at most **0.052097612 per T** for one CCZ at a time or **0.064778423 per T** for two together. Both fall below the [Liu–Zhou exponent](https://arxiv.org/abs/2612.02236) of about 0.065626302. The calculation charges four T states per CCZ.

The reason is a bound on the number and sizes of rectangles in a tensor of small border rank. It works for **arbitrary** columns, including entangled ones. The matrix inequalities are unconditional. For the ceilings we use [the general rectangular matrix multiplication upper bound, Theorem 1.2](https://arxiv.org/abs/2610.30054). These are limits on a particular certificate. A larger value for the unsplit tensor is possible.

## 1. Which certificate?

Let $A$ have dimension $2^b$. Suppose a tensor of border rank at most $k$ degenerates to a sum of pieces
~~~math
 W_{p,q}=\sum_{i=1}^p\sum_{j=1}^q a_{ij}\otimes b_i\otimes c_j.
~~~
The $a_{ij}$ in any one piece are independent, so $pq\le 2^b$. They can be chosen separately for each piece. The lists at $B$ and $C$ are independent across all pieces. Write $n_{pq}$ for the counts. An example of a source is a list of $k$ Pauli images of any $b$-qubit state, each tagged with its index on both $B$ and $C$.

Write $v,u,t$ for the wire prices on $AB,AC,BC$ at a complex spectral point. By the [semidirect-sum inequality](README.md), pricing the pieces separately gives the following lower estimate for the source value. The denominator is the [uniform stabilizer bound](README.md#2-sharpness-of-the-stabilizer-bound-in-exponential-rate) used for the Pauli configuration.
~~~math
        R=\frac{\big(\sum_{p,q} n_{pq}\,p^{v/t}q^{u/t}\big)^t}
                 {2^{b(1-t)}k^t}.
        \tag{1}
~~~
For $t=0$ use the largest $p^v q^u$ in the numerator, so $R\le1$. Tensoring the construction and applying the same inequality multiplies the estimates.

**Theorem.** With the rectangular upper bound stated above, $\log_2 R \le b c_b$ for the following values. There is no upper limit on $k$.

| Qubits $b$ | Ceiling $c_b$ per qubit | Shapes $pq\le 2^b$ |
| ---: | ---: | ---: |
| 3 | 0.069463482 | 20 |
| 4 | 0.075745710 | 50 |
| 5 | 0.080744194 | 119 |
| 6 | 0.086371230 | 280 |
| 7 | 0.091012570 | 645 |
| 8 | 0.094824762 | 1,466 |
| 9 | 0.097641360 | 3,280 |
| 10 | 0.100087305 | 7,262 |

For product columns on three qubits with at most 64 labels, the extra [quadratic relations](SMALL.md) give the stronger ceiling 0.065626302.

**Four T states per CCZ.** Set $\zeta=e^{\pi i/4}$. Apply $S^\dagger$ to the two middle T states and project all four bits to even parity. Decode the even words by linear operations over the binary field as $(z,x\oplus z,y\oplus z,x\oplus y\oplus z)$. The exponent of $\zeta$ is
~~~math
   z-(x\oplus z)-(y\oplus z)+(x\oplus y\oplus z)=-2xy+4xyz .
~~~
A Hadamard on $z$ now gives an AND bit $xy$ with phase $(-i)^{xy}$. Apply $S$ to this bit and undo the Hadamard to obtain the phase $(-1)^{xyz}$. All the maps are stabilizer operations. A nonzero output has rank at most the input rank, including on powers. For a certificate charging four T states per CCZ, the two ceilings are $3c_3/4$ and $6c_6/8$, rounded upward. The calculation does not cover a cheaper preparation, unrestricted estimates of the spectral value, or all larger blocks. For three CCZ states, the row for nine qubits gives a ceiling above the Liu–Zhou exponent.

## 2. A matrix bound for all the pieces at once

Take any pair $P,Q\ge1$ and put $d=P+Q-1$. Project $A$ to $E=\mathbb C^d$. A simple tensor with projected first vector $x$ gives a Koszul matrix
~~~math
     \beta\otimes h\longmapsto \beta(b)c\otimes (x\wedge h),
     \qquad B^*\otimes\Lambda^{Q-1}E\to C\otimes\Lambda^QE.
~~~
Each simple term has rank at most $M=\binom{d-1}{Q-1}$. Thus the result has rank at most $kM$, since rank upper bounds are closed. The matrix is block diagonal across the pieces. A lower bound on each block for some projection holds simultaneously for a generic projection, by taking the product of nonzero minors.

The following charges $K_{P,Q}(p,q)$ therefore obey
~~~math
              \sum_{p,q} n_{pq}K_{P,Q}(p,q)\le k .                    \tag{2}
~~~
If $p\ge P$ or $q\ge Q$, take
~~~math
               K_{P,Q}(p,q)=d\min(1,p/P,q/Q).
~~~
Otherwise put $e=p+q-1$ and take
~~~math
 K_{P,Q}(p,q)=\frac{1}{M}\sum_{h=0}^{e}
 \binom{d-e}{Q-1-h}\min\left(p\binom eh,q\binom e{h+1}\right).
 \tag{3}
~~~
Binomial coefficients outside their range are zero.

**Proof.** On a $P$ by $Q$ piece send the first vectors to $e_{i+j}$ with indices starting at zero. The resulting matrix is square and invertible by the [Vandermonde argument](SMALL.md#1-ordinary-and-exterior-flattenings). Retain the needed rows or columns of this matrix. In the first case of (2) at least one side can be retained in full, so the selected rows or columns are independent. Division by $M$ gives the stated charge.

For (3) use the same projection for $p,q$ into a subspace of dimension $e$. The matrix on exterior degree $h$ in that subspace has maximum rank. In degree $q-1$ this is the square case. In lower degree, wedge a kernel vector with every exterior monomial of complementary degree to reach $q-1$. Each resulting vector must vanish. Any nonzero component has a nonzero such product, so the original kernel is zero. In higher degree transpose and identify exterior powers with their complementary duals. This gives the lower-degree case with $p,q$ exchanged. Grouping monomials by their factors in a fixed complement of dimension $d-e$ proves (3).

**Example.** Suppose $b=3$ and all pieces use eight first coordinates. Write $x$ for the number with sides 1 and 8 in either order, $y$ for those with sides 2 and 4. The ordinary flattenings and the matrices for $(P,Q)=(2,4),(4,2)$ give
~~~math
       k\ge \frac92 x+3y,\qquad k\ge\frac{15}8 x+\frac{15}4 y .
~~~
Take five ninths of the first inequality and four ninths of the second. This gives $k\ge(10/3)(x+y)$. For equal prices $u=v$ the exponent to maximize is then $u-1+a t$ per qubit, with $a=1-\frac13\log_2(10/3)$. The rectangular formula bounds it by $a-1/2+1/(16a)=0.06946348158\ldots$. We next allow all smaller rectangles and unequal prices.

## 3. Checking all prices

Take $c=c_b$ and $t>0$. Raising (1) to the power $1/t$ reduces the claim to paying the following amount per piece out of a total budget of $k$.
~~~math
           p^{v/t}q^{u/t}2^{b[1-(1+c)/t]} .
~~~
Use [the two-parameter reduction](ASYMMETRIC.md#1-two-scalar-parameters), swapping $B,C$ if needed. With $z\in[0,1/2]$, $m=\log_2(pq)/(2b)$ and $r\ge1/2$, the log amount is bounded above by
~~~math
 \begin{aligned}
 b(m-c)+z\log_2(p/q) &+ b(1-4z^2)F(r),\\[2pt]
 F(r)&=2m(r-1/2)-(1+c)\frac{(2r-1)^2}{4r-1}.
 \end{aligned}
~~~
The maximum of $F$, by differentiation, is
~~~math
 f(m)=\frac{1+c-m-\sqrt{(1+c)(1+c-2m)}}{2}.
~~~
It increases in $m$ and decreases in $c$. In the ranges $m\le1/2$ and $c\ge1/16$ it lies between 0 and $1/6$. It suffices to bound the sum of the scores
~~~math
        w_{pq}(z)=2^{b(m-c)+z\log_2(p/q)+b(1-4z^2)f(m)} .
~~~

At $z=0,2^{-17},2^{-16},\ldots,1/2$, [the verifier](verify_rectangles.py) constructs nonnegative numbers $\lambda_{PQ}(z)$ and directly checks for **every** shape that
~~~math
         w_{pq}(z)\le\sum_{P,Q}\lambda_{PQ}(z)K_{P,Q}(p,q).
~~~
Putting $L(z)=\sum\lambda_{PQ}(z)$, (2) gives total score at most $kL(z)$ there. For adjacent nodes $s,t'$ separated by $\Delta$, let $z=(1-\theta)s+\theta t'$. The log score is quadratic. Its excess over the chord is $4bf(m)\theta(1-\theta)\Delta^2\le b\Delta^2/6$. By Hölder, the total score at $z$ is at most
~~~math
      k\,2^{b\Delta^2/6} L(s)^{1-\theta}L(t')^\theta .
~~~
The check $`2^{b\Delta^2/6}\max\{L(s),L(t')\}\le1`$ on each interval finishes the proof.

## 4. Finding and checking the coefficients

Call a pair $(P,Q)$ a corner when $PQ\le 2^b$ and increasing either side violates this inequality. For two corners $(p,q)$ and $(P,Q)$, the charge in (2) divided by $q$ is
~~~math
             \frac{P+Q-1}{P}\min(p/q,P/Q).
~~~
Thus a nonnegative combination is a concave piecewise linear function of $p/q$. Draw the upper concave envelope through the origin and above the points $(p/q,w_{pq}/q)$ for corners. Each drop in slope, including the last drop to zero, supplies a coefficient. The verifier uses rounded slopes and checks the resulting combination on all shapes, including those inside the boundary. This check removes the need to prove that the envelope procedure always works.

The main check uses integer arithmetic with outward rounding. It takes $c$ down to a multiple of $2^{-64}$, computes upper binary logarithms by negating lower logarithms of reciprocals, and rounds the square root in $f$ down. Binary roots of 2 rounded up give upper exponentials. The matrix charges are rounded down. The certificate consists of 236,196 shape comparisons and 136 interval tests.

[The separate audit](audit_rectangles.py) checks 385 exterior ranks modulo two and repeats the bound with 40-digit decimal arithmetic, different interpolation nodes and supporting lines in place of the envelope algorithm. Only the integer check is needed for the ceilings.

~~~sh
python3 -u scripts/run_capped.py --gib 1 --floor 10 attacks/auto-S46744-shared-label/verify_rectangles.py
python3 -u scripts/run_capped.py --gib 1 --floor 10 attacks/auto-S46744-shared-label/audit_rectangles.py
~~~
