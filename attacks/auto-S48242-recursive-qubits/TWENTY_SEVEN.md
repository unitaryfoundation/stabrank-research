# An exact upper exponent below 0.38677

We obtain

~~~math
 c_T\le c_{\rm sym}<0.38677,\qquad c_F<0.36750482 .
~~~

Two changes sharpen the face estimate. A pair visited twice can give the same output word in several ways. We count that word once. We also control how the mass at a pair is distributed among its ports when the quadratic term is large. This lets us use a pattern with only 27 pairs. The conversion to the full symmetric subspace uses [the same two switches](TWO.md) with different row counts.

## Reproduction

From the repository root run

~~~sh
dir=attacks/auto-S48242-recursive-qubits
uv run --with python-flint==0.9.0 python -u scripts/run_capped.py --gib 1 --floor 10 "$dir/one_tilt.py"
uv run --with python-flint==0.9.0 python -u scripts/run_capped.py --gib 1 --floor 10 "$dir/one_derivative.py"
~~~

The first command checks the word identities, pair counts, graph estimate and the scalar inequality for interpolation. The second repeats the interpolation check by a different formula. The graph proof uses rational arithmetic throughout. Its largest matrix is eight by eight.

## 1. Counting distinct outputs

Use [cycle cancellation](CYCLES.md) with the pairs in [Section 1 of PAIRS.md](PAIRS.md#1-the-building-block). Number the 27 pairs from zero. Remove the left port $`B_L`$ for pairs 0 through 7. An external port has number $4h+i$ for pair $h$ and local index $i=0,1,2,3$ in order $`A_L,B_L,A_R,B_R`$. Read EDGES in [twenty_seven.py](twenty_seven.py) two entries at a time to get the matching $`\pi`$. For each of the 50 edges, join the two sets of $N$ copies by an independent uniform bijection. Use independent uniform external shifts. The internal edge has shift one from left to right.

Use the same counts 189 for no visit and $`T_{ij}`$ for one visit. For two visits, both vertices use their two external ports. Fix the incoming ports on the left and right. Use $`D_{21}`$ for entry at $A$ and $`D_{12}`$ for entry at $B$. In each list the first digit belongs to the internal edge. It disappears when that edge is summed. With the cycles and their directions fixed, only the two tails matter. No external shift tests these tails. Thus for lists $L,R$ we can use the number of distinct words

~~~math
 \left|\{uv:au\in L,\;bv\in R,\; a-b=1\bmod 3\}\right| .
~~~

We add all coefficients of a given word, allowing the sum to vanish. The resulting matrix of upper bounds is

~~~math
 C=\begin{pmatrix}4&7\\7&9\end{pmatrix},\qquad
 189C_{ik}\le T_{ij}T_{kl}+T_{il}T_{kj}.
~~~

Here $i,k$ are the incoming ports and $j,l$ their respective partners on the same sides. A pair with a missing port cannot be visited twice.

There are $46N$ vertices of degree three and $8N$ of degree two. They leave $340N$ physical qubits. The empty cycle set contributes an expected

~~~math
 B^N=(189^{27}/3^{50})^N=(21^{27}3^4)^N
~~~

words. The [frequency calculation](PAIRS.md#3-a-sharper-count-with-thirteen-pairs) applies with local weights $`1,T_{ij}/63,C_{ik}/21`$ and this new $B$. Use ALPHA divided by $`10^8`$ on the active ports and SPECTRAL divided by $`10^7`$ for the respective $`\rho`$ below.

## 2. Bounding the mass on the ports

Use the [local quotient](PAIRS.md#4-a-local-estimate-on-four-ports) with the new $C$ and scalings. Recall that $M$ is the scaled matrix for single visits, $d$ bounds the scaled double-visit coefficients and $`s=\|x\|^2+\|y\|^2`$. Set missing coordinates to zero. At a maximizer with bounded port radii and $s>0$, put

~~~math
 u=(x,y)/\sqrt s,\quad h_i(u)=u_i^2+u_{i+4}^2,\quad L=\sum_i h_i(u)^2.
~~~

The cap argument in that section gives $`L\le0.36`$ by filling the largest caps first, as checked separately for all pairs. Here is a second bound on $L$. Set

~~~math
 A=\begin{pmatrix}0&M\\ M^\top&0\end{pmatrix},\qquad
 \lambda=0.7.
~~~

For each pair we exhibit a nonnegative unit vector $v$ supported on the active coordinates such that

~~~math
 A\prec \lambda I+(\rho-\lambda)vv^\top .
~~~

To reproduce it, start with ones on the active coordinates and zeros elsewhere. Multiply by $I+A$, divide by the largest entry, multiply by $`10^8`$ and round to nearest integers, ties to even. Repeat this step 84 times. Normalize the result to obtain $v$. The test uses only the rational matrix $`vv^\top`$ and checks positive pivots of the difference. No convergence assumption is needed.

Write $`t=\sqrt{1-(u^\top v)^2}`$. Then

~~~math
 2x^\top M y/s\le\rho-(\rho-\lambda)t^2 .
~~~

Also $`\|h(u)-h(v)\|_1\le\|u-v\|_2\|u+v\|_2=2t`$ by Cauchy–Schwarz. The difference has sum zero. Its positive and negative parts each have mass at most $t$, so its Euclidean norm is at most $`\sqrt2 t`$. If $k$ ports are active, the squared distance of $h(u)$ from the uniform vector on these ports is $L-1/k$. Thus, with $`\sigma^2=\sum h_i(v)^2-1/k`$,

~~~math
 L\le \min\{0.36,\;1/k+(\sigma+\sqrt2 t)^2\}.
~~~

## 3. The local inequality

Divide $`0\le t\le1`$ into 1,000 equal intervals. On each take $K$ from the left endpoint of the quadratic bound and $H$ from the right endpoint of the bound on $L$. Round $`\sigma`$ up to the next multiple of $`10^{-5}`$, replace $`\sqrt2`$ by $1.41422$ and round $d$ up to a multiple of $`10^{-6}`$.

Apply the [cubic estimate](FORTY.md#2-retaining-the-cubic-term) with $K,H$ in place of $`\rho,L`$. The numerator $Q$ and squared denominator $D$ of the local quotient satisfy

~~~math
 \begin{aligned}
 Q^2-D&\le (K-1)s-gs^2-hs^3,\\[2pt]
 g&=(1-H)(1/2-d/6)-K^2/4,\\[2pt]
 h&=(1-H)(1-2H)/6-Kd/16.
 \end{aligned}
~~~

Checking at $`K=\rho`$, $H=0.36$ gives $g>0$ and $`h\ge0`$ throughout. For $`K\le1`$ this suffices. Otherwise take $a=(K-1)/(2g+(1+2h/g)(K-1))$ rounded to six decimal places. Use $`s^3\ge2as^2-a^2s`$. Then $`Q^2\le(1+e)D`$ for any $`e\ge0`$ with

~~~math
 K-1+ha^2-e\le 2\sqrt{e\left(g+2ha+e(1-H)/2\right)} .
~~~

The program finds one $e$ per pair on the grid of spacing $`10^{-9}`$ that works on all its intervals. The product of the 27 factors $1+e$ is below $1.0270001$. Thus some graph and shifts give at most $`\operatorname{poly}(N)(B\sqrt{1.0270001})^N`$ words. Consequently

~~~math
 c_F\le\frac{27\log_2 21+4\log_2 3+\tfrac12\log_2(1.0270001)}{340}
 <0.36750482=:p_F.
~~~

## 4. From the face state to all symmetric states

Use [balanced interpolation](README.md#2-a-product-over-inverse-images) with the six Pauli rays and the eight face rays. Use the [mask and layer estimate](TWO.md#1-the-mask) with $b=0.38677$, the new $`p_F`$ and the 24 rows of the list R in [one_tilt.py](one_tilt.py). All other parameters and the formulas for $`Z_0,Z_1,P_{klr},L`$ in [Section 2 of TWO.md](TWO.md#2-bounding-a-layer) stay the same. There are still $6U$ Pauli and $8U$ face sites.

For $`x\ge0.9999`$ the type $(13,6,6)$ now has $`97037737\ell`$ rows. Having all fifteen slots marked fixes the site. This gives the upper bound

~~~math
 H(0.9999)-\frac{97037737}{10^9}(1-2^{p_F-b})(0.9999)^{15}<-0.0002 .
~~~

Over $`10^{-6}\le x\le0.9999`$ the two interval checks give $`L<-10^{-8}x`$. [one_tilt.py](one_tilt.py) bounds the Taylor remainder on 603 intervals. [one_derivative.py](one_derivative.py) enumerates the 64 assignments at a star and the four switch outcomes for each face row. It bounds the first derivative on 5,388 intervals. Both share the input table, the routine suggesting rational tilts and Arb ball arithmetic. These estimates give

~~~math
 \mathbb E\sum_{|y|\ge1000\ell} 2^{-b f_P(y)-(b-p_F)f_F(y)}
 \le \operatorname{poly}(m)\exp(-10^{-14}m).
~~~

The [Boolean recursion](README.md#3-the-boolean-recursion) gives $`c_T\le c_{\rm sym}<0.38677`$. The estimate is asymptotic and existential.
