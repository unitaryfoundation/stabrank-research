# Switching the number of marks that fixes a site

Using [the face exponent](PAIRS.md) in the Boolean recursion gives $`c_T\le c_{\rm sym}<0.38764`$. The new ingredient is an affine multiplier with one positive coefficient. It lets one row fix a site on two different layers of its input bits. For example, a row of 12 bits can fix the site with one mark when its switch is off, and with nine when the switch is on.

## Reproduction

From the repository root run

~~~sh
dir=attacks/auto-S48242-recursive-qubits
python3 -u scripts/run_capped.py --gib 1 --floor 10 "$dir/pairs.py"
uv run --with python-flint==0.9.0 python -u scripts/run_capped.py --gib 1 --floor 10 "$dir/signed_masks.py"
uv run --with python-flint==0.9.0 python -u scripts/run_capped.py --gib 1 --floor 10 "$dir/signed_derivative.py"
~~~

The first command checks the simpler 12-pair bound. The second includes the 13-pair proof via [pressure.py](pressure.py) and the exact word checks via [pairs.py](pairs.py) and [cycles.py](cycles.py). The interval checks use different formulas and share the trial parameters and ball arithmetic. They used 523 and 6,390 intervals respectively. The graph checks use matrices of size at most four by four. The other checks evaluate scalar expressions on one interval at a time. No optimizer is needed.

## 1. Rows and interpolation

Apply [Section 2](README.md#2-a-product-over-inverse-images) with the six Pauli rays and eight face rays. Use [Section 3](README.md#3-the-boolean-recursion) with the following parameters for positive multiples $`\ell`$ of six.

~~~math
 M=10^9,\quad m=M\ell,\quad U=(M-1100)\ell,\quad \eta=1100/M,\quad N=14U .
~~~
~~~math
 b=0.38764,\qquad p_F=0.367547,\qquad q=2^{-b},\qquad c=1-2^{p_F-b}.
~~~

Split the $m$ bits into groups $A,B$ of sizes $am,dm$ with $a=0.36$ and $d=1-a$. For each Pauli site the displacement multiplier is one minus the sum of its row of bits. Use the following random rows, making all omissions and shuffles independently.

* Give each bit of $A$ a singleton except for a uniform subset of $`6\eta m`$ bits.
* Shuffle ten copies of each bit separately within the two groups. Make $pm$ pairs of type $AB$ and $rm$ of type $BB$ with $p=10a$, $r=5-p$.
* Shuffle four copies of every bit together. Form $`g_6m`$ rows of length six and $`g_7m`$ rows of length seven, with $`g_6=7d-4`$ and $`g_7=4-6d`$.

Indeed $p+2r=10d$, $`g_6+g_7=d`$ and $`6g_6+7g_7=4`$. The number of Pauli rows is $6U$.

The table gives triples $(k,j,n)$, three per line. Take $`n\ell`$ independent face rows of each type. Sample $k$ uniform bits independently with replacement from the entire mask. With $j=0$ use the ordinary multiplier. With $j>0$ also sample an independent uniform index $w$ in $A$ and use

~~~math
 1-\sum_{s=1}^k y_{i_s}+(j-1)y_w.
~~~

The site is fixed for exactly one ordinary mark when $`y_w=0`$ and exactly $j$ ordinary marks when $`y_w=1`$. Repeated indices are allowed.

~~~text
     2   0  497641700       105  88  173401886     10277   0    3044339
    12   9 1397994559       119  21   67329307     16752   0     107450
    14   7  690791957       119 102  123706141     18929   0    2260958
    15   7  508159559       230 196  242237111     30855   0     236177
    15  11  422813171       485   0   73505686     34864   0     970916
    16  12 1679907198       548   0   41124708     56830   0     513438
    33  27  316225379      1009   0    7731574     72557   0     249076
    38  31  536380240      1140   0   42449169    118272   0     401029
    41  34  727355041      2373   0   20465663    246141   0     184362
    53  21   10690049      2681   0    1970867    278121   0      69401
    65  25   88671528      4938   0   10193129    738986   0     121912
    80  68  309090189      9095   0    1980116    835000   0      16215
~~~

These counts total $8U$ face rows. Every multiplier is affine, equals one at zero and takes values in a fixed finite set. Thus each coefficient of Taylor order at most $U$ still has degree at most $U$ on the Boolean cube. Interpolate the layer averages on $`1000\ell,\ldots,m`$. If $`f_P,f_F`$ count the vanishing multipliers of each type, Section 3 reduces the result to

~~~math
 Z=\sum_{|y|\ge1000\ell} q^{f_P(y)}(1-c)^{f_F(y)},\qquad
 \mathbb E Z\le \operatorname{poly}(m)\exp(-10^{-13}m).
~~~

## 2. The profile estimate

Write $u,v$ for the fractions of marked bits in $A,B$ and $x=au+dv$, $t=u-v$. Then $u=x+dt$ and $v=x-at$. Use natural logarithms and $`H(z)=-z\ln z-(1-z)\ln(1-z)`$. There are at most $`\exp(m[aH(u)+dH(v)])`$ masks with this profile.

With $`B_{ki}(x)=\binom ki x^i(1-x)^{k-i}`$, the probability that a face multiplier vanishes is

~~~math
 A_{k,0}=B_{k1}(x),\qquad A_{k,j}=(1-u)B_{k1}(x)+uB_{kj}(x)\quad(j>0).
~~~

For a fixed mask all the samples are independent, so the expected cost of one such row is $`1-c A_{k,j}`$. The singleton omissions give at most $`(1+(1/q-1)u)^{6\eta m}`$ on top of $`q^{amu}`$ by the elementary symmetric mean inequality.

For a shuffle on $L$ slots of marked fraction $z$, give the unmarked and marked slots weights $1-z,Yz$ respectively. The layer of $Lz$ marks has uniform weights summing to at least $`Y^{Lz}/(L+1)`$ by the binomial mode. Upper bound the weighted cost by summing over all layers and dividing by this lower bound as in [Tang et al., Appendix D](https://arxiv.org/pdf/2612.26983).

Use tilts $V,W$ for the two pair shuffles and $`U_0`$ for the last shuffle. Write

~~~math
 \begin{aligned}
 P&=(1-u)(1-v)+qVu(1-v)+qWv(1-u)+VWuv,\\[2pt]
 R&=(1-v)^2+2qWv(1-v)+W^2v^2,\\[2pt]
 J_k&=\ln\big((1-x+U_0x)^k-k(1-q)U_0x(1-x)^{k-1}\big)-kx\ln U_0 .
 \end{aligned}
~~~

Up to a polynomial factor the profile contributes at most $`\exp(mL)`$ where

~~~math
 \begin{aligned}
 L(x,t)={}&aH(u)+dH(v)+au\ln q+6\eta(1/q-1)u\\[2pt]
 &+p\ln P+r\ln R-pu\ln V-10dv\ln W\\[2pt]
 &+g_6J_6+g_7J_7+\sum_{(k,j,n)}(n/M)\ln(1-cA_{k,j}).
 \end{aligned}
~~~

For $`x\ge0.99`$ the singleton rows alone give log cost per bit at most $`H(0.99)+(a-0.01-6\eta)\ln q<-0.03`$.

## 3. Curvature and verification

Keep $x$ fixed and the three tilts in $[q,1/q]$. The face terms are concave in $t$ because their log arguments are affine. The longer Pauli rows are independent of $t$.

For the pair terms put $D=1-q(V+W)+VW$. We have $`D/P\ge1-q^2`$ by checking the corners of the unit square. At $(0,0)$ use $`(V-q)(W-q)\ge0`$, at $(1,1)$ apply this to the reciprocals and at the other corners use $`P\le1`$. Also $`R\ge qW`$ by the three Bernstein coefficients and $`W+1/W\le q+1/q`$. It follows that

~~~math
 (p\ln P+r\ln R)_{tt}\le -2adp(1-q^2)+2a^2r(q^{-2}-1)<0 .
~~~

The entropies contribute negative curvature of magnitude

~~~math
 ad\left(\frac d{u(1-u)}+\frac a{v(1-v)}\right)
 \ge\frac{4a^2d^2}{au(1-u)+dv(1-v)}
 \ge\frac{1}{5x(1-x)} .
~~~

The first step is Cauchy–Schwarz. Therefore for $`t_0=\lambda x(1-x)`$ with $`|\lambda|<1`$, the tangent quadratic gives, including the endpoints by continuity,

~~~math
 L(x,t)\le L(x,t_0)+\tfrac52 x(1-x)L_t(x,t_0)^2=:G(x).
~~~

The interval checks bisect $`[10^{-6},0.99]`$. On each interval $I$ with midpoint $z$ and radius $h$, round trial values of $`\lambda,V,W,U_0`$ to rational numbers, check their ranges and keep them fixed. [signed_masks.py](signed_masks.py) checks

~~~math
 G(z)+h|G'(z)|+\tfrac12h^2\sup_I|G''|<-10^{-7}\max I .
~~~

It encloses the coefficients through degree two of a univariate series. [signed_derivative.py](signed_derivative.py) expands the row sums by mark count and uses the total first derivative of $`L(x,t_0(x))`$ along with a direct interval bound on $`L_t(x,t_0(x))`$. Floating point is used to choose the trial values only.

Both tests give $`L(x,t)<-10^{-7}x`$ for all retained profiles with $`x\le0.99`$. Since $`x\ge10^{-6}`$ and there are at most $`(m+1)^2`$ profiles, summing proves the desired bound on $`\mathbb E Z`$. The strict exponent follows by the Boolean recursion.
