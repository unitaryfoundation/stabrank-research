# Shuffling the face rows gives a common upper exponent below 0.38984

For all symmetric qubit states we obtain
~~~math
 c_T\le c_{\rm sym}<0.38984 .
~~~
Use the face substitution and the balanced interpolation lemma in [Sections 1 and 2](README.md#1-the-face-calculation). The criterion in [Section 3](README.md#3-the-boolean-recursion) works with the parameters below. The change is to use a separate shuffle for each kind of face row. A shuffle bounds how often each bit can appear. We also put one of the four copies of each bit in the second group into a separate pool of six-slot Pauli rows.

## Reproduction

From the repository root with Python 3.10 or later, run

~~~sh
uv run --with python-flint==0.9.0 python -u scripts/run_capped.py --gib 1 --floor 10 attacks/auto-S48242-recursive-qubits/shuffles.py
uv run --with python-flint==0.9.0 python -u scripts/run_capped.py --gib 1 --floor 10 attacks/auto-S48242-recursive-qubits/first_derivative.py
~~~

The first command checks the face calculation, curvature and a second-order Taylor enclosure on 251 intervals. The second checks the profile estimate by the chain rule on 8,651 intervals. Both use the same table, trial parameters and ball arithmetic library. Different platforms may use slightly different rational trials. The acceptance tests use outward rounding. Neither check needs an optimizer. The largest table has 29 rows.

## The two changes

Set
~~~math
 \begin{aligned}
 M&=10^9,\quad m=M\ell,\quad U=(M-1100)\ell,\\[2pt]
 \eta&=1100/M,\quad a=0.41054,\quad d=1-a,
 \end{aligned}
~~~
where $`\ell`$ is a positive multiple of six. Use layers $`1000\ell`$ through $m$ so the marked fraction $x$ is at least $`10^{-6}`$. There are more than $U$ layers. We take
~~~math
 b=0.38984,\quad q=2^{-b},\quad c=1-2^{0.37095992412-b}.
~~~

Use $am$ bits in $A$ and $dm$ in $B$. As in Section 4, take all $A$ singletons except a uniform set of $`6\eta m`$ omissions, and deal $pm$ pairs of type $AB$ and $rm$ pairs of type $BB$ from ten copies per bit shuffled separately in the two groups. Here $p=10a$ and $r=5-p$.

**Pauli shuffles.** Shuffle one copy of each $B$ bit and deal $dm/6$ rows of length six. Separately shuffle four copies per $A$ bit with three per $B$ bit. Deal $`g_6m`$ rows of length six and $`g_7m`$ rows of length seven, where
~~~math
 g_6=7d-4-d/6,\qquad g_7=4-6d.
~~~
Indeed $`6g_6+7g_7=4-d`$ and $`d/6+g_6+g_7=d`$. All Pauli rows together number $6U$.

**Face shuffles.** The list **R** in [shuffles.py](shuffles.py) gives triples $(k,n,j)$. Take $`n\ell`$ rows with $k$ slots each. A negative $j$ uses $A$, a positive $j$ uses $B$ and zero uses all bits. Write $s$ for the size of the indicated population divided by $m$. Shuffle $`\lceil kn/(sM)\rceil`$ copies of every bit in this population and use the first $`kn\ell`$ slots. Ignore the remaining slots. All shuffles and the omissions are independent. The counts sum to $8U$ face rows.

## The profile bound

Take marked fractions $u,v$ with $x=au+dv$, $t=u-v$. Put $`w=x+\rho t`$, where $`\rho=ad/(4-d)`$. Then $w$ is the marked fraction in the mixed Pauli shuffle.

As in [Section 5](README.md#5-bounding-the-sum), let $P,R$ be the pair sums with tilts $V,W$, and use natural logarithms. Write
~~~math
 \begin{aligned}
 H(z)&=-z\ln z-(1-z)\ln(1-z),\\[2pt]
 S_k(z,Y)&=(1-z+Yz)^k-k(1-q)Yz(1-z)^{k-1},\\[2pt]
 J_k(z,Y)&=\ln S_k(z,Y)-kz\ln Y .
 \end{aligned}
~~~
For a face triple let $z$ equal $u,v,x$ according to the selected population. Set $`\mu=s\lceil kn/(sM)\rceil`$. With a separate tilt $Y$ for this triple, its log cost per bit is bounded up to polynomial factors by
~~~math
 \begin{aligned}
 C_{k,n,j}(z,Y)&=\mu(\ln h-z\ln Y)+\frac{n}{M}\ln(1-cA_k(\xi)),\\[2pt]
 h&=1-z+Yz,\quad \xi=Yz/h,\\[2pt]
 A_k(\xi)&=k\xi(1-\xi)^{k-1}.
 \end{aligned}
~~~
Indeed the shuffle contains $`\mu m`$ slots, including those ignored at the end. Give each unmarked slot weight $1-z$ and each marked slot $Yz$. After normalization the chance of one mark in a used row is $`A_k(\xi)`$. Dropping the layer condition in the numerator and using the binomial mode in the denominator gives the formula. There is only one polynomial factor per shuffle, and the number of shuffles is fixed.

The resulting profile bound is $`\operatorname{poly}(m)\exp(mL)`$ with
~~~math
 \begin{aligned}
 L={}&aH(u)+dH(v)+au\ln q+6\eta(1/q-1)u\\[2pt]
 &+p\ln P+r\ln R-pu\ln V-10dv\ln W\\[2pt]
 &+(d/6)J_6(v,T_0)+g_6J_6(w,U_0)+g_7J_7(w,U_0)\\[2pt]
 &+\sum_{(k,n,j)} C_{k,n,j}(z,Y_{k,n,j}) .
 \end{aligned}
~~~
The two tilts $`T_0,U_0`$ belong to the two larger Pauli shuffles, and all Pauli tilts lie in $[q,1/q]$. For $`x\ge0.99`$ the singleton bound still gives $`H(0.99)+(a-0.01-6\eta)\ln q<-0.04`$.

## A curvature bound for shuffled rows

Fix the total marked fraction $x$, the Pauli tilts and face tilts $`0.98\le Y\le1.02`$. We show
~~~math
 L_{tt}\le-\frac{0.05}{x(1-x)} .
~~~
For $k=6,7$, an upper bound on the second derivative of $`J_k`$ in its first argument is
~~~math
 B_k=k(k-1)\left(\frac{(1/q-1)^2}{q}+\frac{2(1-q)}{q^2}\right).
~~~
Indeed $`S_k\ge qh^k`$, $`|Y-1|/h\le1/q-1`$, and $`(1-z)^{k-3}/h^k\le1`$ by differentiation since $`Y\ge q>3/k`$. In $`S_k''`$ the second term is $`k(k-1)(1-q)Y(1-z)^{k-3}(2-kz)`$. Combining this bound with the two pair estimates of Section 5, the Pauli terms contribute at most
~~~math
 -2adp(1-q^2)+2a^2 r(q^{-2}-1)
 +a^2(d/6)B_6+\rho^2(g_6B_6+g_7B_7)<-0.05 .
~~~

For the face terms we use
~~~math
 |A_k'(\xi)|\le k,\qquad -\xi(1-\xi)A_k''(\xi)\le k .
~~~
The first follows by writing $`A_k'/k`$ as the difference of the zero-mark and one-mark probabilities in $k-1$ trials. For $`k\ge3`$, the left side of the second inequality is $`k(k-1)\xi(1-\xi)^{k-2}(2-k\xi)`$. The one-mark probability in $k-1$ trials has maximum $`(1+1/(k-2))^{-(k-2)}\le1/2`$. The cases $k=1,2$ follow directly.

Put $`f(\xi)=\ln(1-cA_k(\xi))`$. We have $`|f'|\le ck/(1-c)`$ and $`f''\le ck/[(1-c)\xi(1-\xi)]`$. Since
~~~math
 \xi'=\frac{\xi(1-\xi)}{z(1-z)}=\frac{Y}{h^2}\le\frac{1}{0.98},
 \qquad |\xi''|=\frac{2|Y-1|}{h}\xi'\le\frac{0.04}{0.98^2},
~~~
the chain rule gives $`(f\circ\xi)''\le1.1ck/[(1-c)z(1-z)]`$. The log normalization in $`C_{k,n,j}`$ is concave in $z$.

For each of the two restricted populations of relative size $s=a,d$, sum the relevant coefficients
~~~math
 D_s=\frac{1.1c}{M(1-c)}\sum_{\text{rows for that population}} kn .
~~~
Here the sum counts each triple once. Both satisfy $`(1-D_s/s)a^2d>0.05`$. The unrestrained population has no $t$ dependence. Combining the remaining terms with the two entropies proves the claimed curvature since $`u(1-u),v(1-v)\le x(1-x)/a`$ and $`ad^2+da^2=ad`$.

## End of the calculation

At an interior trial point $`t_0=\lambda x(1-x)`$ with $`|\lambda|<1`$, the tangent quadratic gives
~~~math
 L(x,t)\le L(x,t_0)+10 x(1-x)L_t(x,t_0)^2.
~~~
The two interval methods from [Section 5](README.md#interval-proof) bound the right side by $`-10^{-7}x`$ on $`[10^{-6},0.99]`$. All tilts and $`\lambda`$ are fixed rational numbers on each test interval. Endpoints in the split variable follow by continuity. Summing the polynomially many profiles gives $`\mathbb E Z\le\operatorname{poly}(m)\exp(-10^{-13}m)`$. The Boolean recursion proves the claimed strict exponent.

## What the face substitution contributes

Hold the layout and verification procedure fixed. With the original face exponent $`(\log_2 1339)/28`$ from [Tang et al.](https://arxiv.org/pdf/2612.26983#page=29), the same test certifies **0.389843** in 222 intervals. It fails at **0.38984**. At $x=0.0618759375$, the tangent upper estimate divided by $x$ is about $`+1.736\cdot10^{-5}`$ with their rate and $`-3.632\cdot10^{-5}`$ with the new rate. The test is only sufficient. This comparison leaves open what a different layout or analysis can do with the original face rate.

~~~sh
uv run --with python-flint==0.9.0 python -u scripts/run_capped.py --gib 1 --floor 10 attacks/auto-S48242-recursive-qubits/compare.py
~~~
