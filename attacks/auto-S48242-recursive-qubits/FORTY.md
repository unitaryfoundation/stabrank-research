# An exact upper exponent below 0.387594

A common list of stabilizer states spans the full symmetric subspace. We obtain

~~~math
 c_T\le c_{\rm sym}<0.387594,\qquad c_F<0.367514723 .
~~~

Two changes from the [13-pair argument](PAIRS.md) and [first signed rows](SIGNED.md) give this bound. We count visits in a larger graph and keep the cubic term in the local bound. Each face row can now sample either group of bits or the whole population.

## Reproduction

Run from the repository root.

~~~sh
dir=attacks/auto-S48242-recursive-qubits
uv run --with python-flint==0.9.0 python -u scripts/run_capped.py --gib 1 --floor 10 "$dir/restricted_masks.py"
uv run --with python-flint==0.9.0 python -u scripts/run_capped.py --gib 1 --floor 10 "$dir/restricted_derivative.py"
~~~

The first script includes the exact [word checks](cycles.py), [pair counts](pairs.py), [40-pair certificate](forty.py) and [curvature inequalities](bernstein.py). The second gives a separate formula for the profile bound. The two interval calculations use different derivatives and share trial parameters and ball arithmetic. The largest matrix in the graph calculation is four by four. The polynomial checks use lists of at most 201 rational coefficients.

## 1. The 40-pair pattern

Apply the [cycle cancellation](CYCLES.md) and the local count from [Section 1 of PAIRS.md](PAIRS.md#1-the-building-block). Take 40 pairs. In the first 12 omit the left port $`B_L`$. The list EDGES in [forty.py](forty.py) gives the 74 external edges, two entries per edge. Use the same random bijections between $N$ copies. There are $504N$ physical qubits. The empty set of cycles contributes an expected

~~~math
 (189^{40}/3^{74})^N=(21^{40}3^6)^N
~~~

words. The frequency estimate of [Section 3](PAIRS.md#3-a-sharper-count-with-thirteen-pairs) bounds the total expectation by this quantity times a polynomial in $N$ and the product of the local bounds raised to the power $N$. For this instance use the entries of ALPHA divided by $`10^8`$ as the port scalings and the entries of SPECTRAL divided by $`10^7`$ as the respective upper bounds $`\rho`$ for the matrix norms.

## 2. Retaining the cubic term

Use [Section 4 of PAIRS.md](PAIRS.md#4-a-local-estimate-on-four-ports) through its bound $`Q\le 1+\rho s/2+d s^2v`$. To recall the notation, the denominator squared is $`D=\prod_i(1+sh_i)`$, where $`h_i`$ are nonnegative, sum to one and have $`L'=\sum h_i^2\le L<1/2`$. Here $L$ denotes the sum of squares from filling the port caps, called $H$ in that section. Also $`v=\sqrt{\prod h_i}`$.

The quadratic coefficient of $D$ is $`(1-L')/2\ge 6v`$ by AM–GM over the six products of two masses. Its cubic coefficient satisfies

~~~math
 \sum_{i<j<k}h_i h_j h_k
 =\frac{1-3L'+2\sum_i h_i^3}{6}
 \ge\frac{(1-L')(1-2L')}{6}
 \ge\frac{(1-L)(1-2L)}{6}.
~~~

Here $`\sum_i h_i^3\ge (L')^2`$ by Cauchy–Schwarz. The quartic coefficient is $`v^2`$. Thus, using $`d\le1`$ and $`v\le 1/16`$,

~~~math
 \begin{aligned}
 Q^2-D&\le(\rho-1)s-gs^2-hs^3,\\[2pt]
 g&=(1-L)(1/2-d/6)-\rho^2/4,\\[2pt]
 h&=(1-L)(1-2L)/6-\rho d/16 .
 \end{aligned}
~~~

The rational checks give $g>0$ and $`h\ge0`$. Given $`u,e\ge0`$, use $`s^3\ge2us^2-u^2s`$ and $`D\ge1+s+(1-L)s^2/2`$. Hence $`Q^2\le(1+e)D`$ provided

~~~math
 \rho-1+hu^2-e\le 2\sqrt{e\left(g+2hu+e(1-L)/2\right)}.
~~~

The rational program [forty.py](forty.py) checks this last inequality by squaring only when the left side is positive. It verifies $`\prod(1+e)<1.0351909`$ and the logarithm bound. Choosing matchings and shifts with count at most the mean gives

~~~math
 c_F\le\frac{40\log_2 21+6\log_2 3+\frac12\log_2(1.0351909)}{504}<0.367514723 .
~~~

## 3. The face rows

Use [balanced interpolation](README.md#2-a-product-over-inverse-images) and [the Boolean recursion](README.md#3-the-boolean-recursion). Retain the Pauli rows and all sizes from [Section 1 of SIGNED.md](SIGNED.md#1-rows-and-interpolation), with new values

~~~math
 b=0.387594,\qquad p_F=0.367514723,\qquad q=2^{-b},\qquad c=1-2^{p_F-b}.
~~~

The 42 rows of the table R in [restricted_masks.py](restricted_masks.py) are quadruples $(k,j,h,n)$. For each take $`n\ell`$ independent face rows. Sample $k$ indices independently with replacement. The value $h=-1,0,1$ selects group $A$, all bits or group $B$ respectively. Use one minus the sum of the sampled bits, adding $`(j-1)y_w`$ when $j>0$ for an independent uniform index $w$ in $A$.

Let $u,v$ be the marked fractions in $A,B$, with $a=0.36$, $d=1-a$, $x=au+dv$ and $t=u-v$. Put $z=u,x,v$ according to the population and $`B_i(z)=\binom ki z^i(1-z)^{k-i}`$. The hit probability is

~~~math
 A=(1-u)B_1(z)+u B_{j'}(z),\qquad j'=\max(1,j).
~~~

Use this value for the face term $`(n/10^9)\ln(1-cA)`$ in [the profile estimate](SIGNED.md#2-the-profile-estimate). All other terms of $L$ are unchanged.

## 4. Checking curvature with Bernstein polynomials

At fixed $x$, the unrestricted rows have affine hit probability in $t$ and contribute nonpositive second derivatives. For a restricted row

~~~math
 \partial_t^2\ln(1-cA)\le\frac{c}{1-cA}(-A_{tt}),\qquad
 0<\frac{c}{1-cA}<\frac1{70}.
~~~

For rows on $A$, we have $`-A_{tt}=-d^2 A''(u)`$. For rows on $B$, the polynomial $`-A_{tt}=2ad A_{uv}-a^2 A_{vv}`$ is affine in $u$ at fixed $v$.

Form the coefficients of $`-z(1-z)A_{tt}`$ in the degree-200 Bernstein basis in $z$. For rows on $B$ do this separately at $u=0,1$. Replace negative coefficients by zero and multiply by $`n/(70\cdot10^9)`$. This bounds the weighted second derivative times $z(1-z)$ from above. Indeed the basis functions are nonnegative and the two endpoint bounds interpolate linearly in $u$ before taking an upper bound. Sum these lists within each group. The maximum coefficient bounds the represented polynomial since the basis sums to one.

[bernstein.py](bernstein.py) implements this calculation using rational numbers. In degree $k$ a derivative takes consecutive coefficient differences times $k$. Multiplication by $z(1-z)$ sends index $i$ to $i+1$ in degree $k+2$ with factor $(i+1)(k+1-i)/[(k+2)(k+1)]$. Elevation to degree 200 uses the binomial convolution.

| Ordinary slots | Divide maximum by | Upper bound on fraction |
| --- | ---: | ---: |
| $A$ | $`ad^2`$ | 0.804422 |
| $B$ at $u=0$ | $`da^2`$ | 0.789371 |
| $B$ at $u=1$ | $`da^2`$ | 0.352231 |

Each fraction is below 0.81, leaving at least 19% of the negative curvature of each entropy term. The pair terms together have negative second derivative as in [Section 3 of SIGNED.md](SIGNED.md#3-curvature-and-verification). Therefore

~~~math
 -L_{tt}\ge 0.19\,ad\left(\frac{d}{u(1-u)}+\frac{a}{v(1-v)}\right)
 \ge\frac{0.19\cdot4a^2d^2}{x(1-x)}
 >\frac1{25x(1-x)} .
~~~

## 5. Interval verification

For $`t_0=\lambda x(1-x)`$ with $`|\lambda|<1`$ this gives

~~~math
 L(x,t)\le L(x,t_0)+\tfrac{25}2x(1-x)L_t(x,t_0)^2 .
~~~

The two tests of [SIGNED.md](SIGNED.md#3-curvature-and-verification) apply to this right side. [restricted_masks.py](restricted_masks.py) verified 862 intervals using quadratic Taylor bounds. [restricted_derivative.py](restricted_derivative.py) verified 16,772 intervals using only first derivatives. The bound is $`-10^{-7}x`$ on $`[10^{-6},0.99]`$ and the singleton estimate is below $-0.03$ for larger densities. Thus the sum over masks is at most $`\operatorname{poly}(m)\exp(-10^{-13}m)`$ in expectation. This proves the stated strict upper exponent.
