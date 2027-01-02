# Choosing a label after counting the zero neighbors

We obtain the following fixed-error lower exponent per T, conditional on the planar comparison [S47912](../../ledger/cards/S47912-ATG-quantitative-stability-of-two-crossing-wires.md).
~~~math
 c_T=\frac{171880416928108795355779}{19789689318761359920000000}
   =0.008685351960788984\ldots
~~~
The gain over [NONZERO.md](NONZERO.md) is about $`1.16\cdot10^{-7}`$. We use the same matching of 26, 25 and 23 marks. Change the code rate to $`\rho=0.162466063`$ and take the outer direction $X=(x,y)$ from the circle pair $(7853,27139)$.

Consider two blocks with the same degree and the same retained weight. One has no zero neighbors. The other has five. The second block is a better candidate for a positive label because neighboring labels can reduce the cost of a list. We use the number of such neighbors when we choose the probabilities. We also distinguish the largest probability allowed at one block from the average probability across the whole side.

## 1. Two bounds on selection

Use the notation of [MIXTURE.md](MIXTURE.md) and the paths in [NONZERO.md, Section 1](NONZERO.md#1-an-inner-position-shared-by-all-weights). Logs are natural. Let $N=897m$ be the number of edges. At a nonzero block $B$ write $`D_B`$ for the degree, $H$ for the retained weight, $`p_{Bi}`$ for the probability of label $i>0$ and $`p_B=\sum_{i>0}p_{Bi}`$. Put $`p_B=0`$ at zero blocks just for this average. They retain their own label law. We will use
~~~math
  p_B\le P=0.024,\qquad
  E=\frac1N\sum_B D_Bp_B\le M=0.0014.                    \tag{1}
~~~
The second inequality is imposed separately on the two sides. We give a separate count in Section 3 for classes violating either average bound.

As in [NONZERO.md, Section 2](NONZERO.md#2-which-word-classes-require-the-new-labels), the pooled marginal at step $i$ increases by $`e_i`$ from the nonzero blocks. Here $`0\le e_i\le E`$. Use $M$ in place of $P$ in $`v_i`$ and $`L_i`$ there. Take $`\tau=1/2`$ and keep $`(1+\tau)L_i`$ on the old squared deviation. For the other term use $`e_i^2\le ME`$. It suffices to subtract the following amount from the saving at each nonzero block of degree $D$.
~~~math
  C_Dp_B,\qquad C_D=\frac{DM}{2}(1+1/\tau)\sum_i L_i.      \tag{2}
~~~
Equation (2) charges by the edge average in (1). The bound on a single block is still $P$ when paying for an edge between two nonzero blocks.

## 2. Counting marks at one block

Fix the two word lists and the part of the matching between zero blocks, exactly as in [NONZERO.md, Section 3](NONZERO.md#3-what-a-nonzero-block-gains-from-its-neighbors). Write $h$ for the fraction of edges carrying a zero bit. Among these edges let $a,c$ be the fractions touching a zero block at the left and right endpoint, respectively. Let $hz$ be the fraction of all edges between two zero blocks. On the left, a zero bit on a nonzero block has probability
~~~math
 \xi=\frac{c-z}{1-a}
~~~
of meeting a zero block. On the right exchange $a,c$. Call such a meeting a hit. A block with $j$ marked ones has $D-j$ eligible positions.

First choose which of the eligible positions receive hits. Then distribute the incoming marks from zero blocks uniformly on these positions. The remaining zero bits on nonzero blocks match among themselves. The choices of hit positions and the shuffles of incoming marks are independent across the two sides. This follows by counting completions, since the numbers left after each choice are prescribed.

Refine the classes of words by the block words and the counts of each kind of incoming mark at each kind of block. Keep the edge endpoint types as well. The alphabets are fixed. This adds only polynomially many types. At each nonzero block use a label law depending on $D,H$ and $`k=\min(K,10)`$, where $K$ counts hits. All these label draws are independent given the word and the matching, and independent of the zero-block labels. The conditional entropy calculation and concentration in NONZERO.md apply. In particular no information about the opposite label is used to decide $`p_{Bi}`$.

### The second shuffle

On a hit, let $`F_i`$ be the nonnegative credit in NONZERO.md for label $i$. Retain its bound $`r_i`$ on $0.995$ times the mean credit, using the current bounds on total variation and the neighbor proportions. The verifier checks $`P\max F_i<0.01`$. After fixing the hit positions the $`p_{Bi}`$ are known. Thus on a single independent draw of an incoming mark,
~~~math
 \mathbb E\exp\left(-\sum_i p_{Bi} F_i\right)
 \le \exp\left(-\sum_i p_{Bi}r_i\right).
~~~
Conditioning on the empirical frequencies recovers the uniform shuffle at polynomial cost. The total credit is fixed within a refined class, so its weighted count can be bounded by the sum over all shuffles. Use only $k$ of the $K$ credits in this estimate.

### The first shuffle

Use $`u_i`$ and the prefix entropy $`\mathsf H_j`$ from [NONZERO.md, Section 4](NONZERO.md#4-the-nonzero-word-polynomial). For a given $D,H,k$ the certified saving, including (2), is
~~~math
 V_k=\sum_{i>0}p_{Bi}(u_i+k r_i-C_D)+\sum_j\delta_j\mathsf H_j .       \tag{3}
~~~
Use the probability recursion there with $k$ in place of $2.5$. Starting at price $`t=C_D`$, it gives $`V_k=v+(t-C_D)p_B`$, where $v$ is the final value of the recursion. If needed, increase the price by fourteen bisections on $`[C_D,C_D+25]`$. Only the final price and the checked bound on $`p_B`$ enter the proof.

Write $`\underline V_k=\min_{k\le l\le10}V_l`$. Before the first shuffle use independent hit indicators of mean $`\xi`$ on the eligible positions. Conditioning on their total gives the uniform choice, again at polynomial cost. If $`\xi_-\le\xi\le\xi_+`$, replace the term of marked weight $j$ and retained weight $H$ in the nonzero word polynomial by
~~~math
 q^H t^j\,\mathbb E_{K\sim\mathrm{Bin}(D-j,\xi_-)}
 \exp(-\underline V_{\min(K,10)}).                                   \tag{4}
~~~
Here $t$ is the polynomial variable. The multiplier decreases with $K$, so the lower endpoint suffices by stochastic ordering. With $`H\ge55`$ take label zero and multiplier one.

## 3. Counting classes above the average bound

Fix the trial probabilities from (3). At a block of degree $D$ and retained weight $H$ put $`\bar p_k=\max_{0\le l\le k}p_B(l)`$. For a violation on the left, use the original zero-only labels everywhere. In counting words insert
~~~math
 \exp\left(\beta\sum_{B\ \mathrm{left}}D_B p_B-\beta NM\right),
 \qquad \beta=0.22.
~~~
This is at least one on the classes in question. Their count can be bounded by summing the altered weights over all classes. The same first shuffle as in Section 2 gives the following multiplier on the left nonzero word polynomial, in place of the expectation in (4).
~~~math
 \mathbb E_{K\sim\mathrm{Bin}(D-j,\xi_+)}
   \exp\left(\beta D\bar p_{\min(K,10)}\right).                       \tag{5}
~~~
Now the multiplier increases with $K$, which explains the upper endpoint. Keep the original nonzero word polynomial on the right and raise the threshold $`T_0`$ by $`\beta M`$ before division by $h$. Exchange the sides for a violation on the right.

Equations (4) and (5) give three separate tests. In (5) the trial probabilities serve only to count words. The use of $M$ in the marginal bound occurs only in (4), on classes satisfying (1). In all three tests the expectation over the matching gives a bound on the weighted word count. Use the simultaneous Markov argument of [ENTROPY.md](ENTROPY.md) over the refined classes and the finite collection of tests.

## 4. The intervals

Use the 79 central rows of [mixture.json](mixture.json), moving the boundary at $0.634$ to $0.633$. Start with the settings of [MIXTURE.md, Section 5](MIXTURE.md#5-the-four-variable-check). Use the coupled twelve-step settings also at the left endpoints $0.749567$, $0.751324$, $0.753081$ and $0.797031$. For left endpoints in $[0.711100,0.761692)$ take the initial radius on $a,c$ to be $0.062$.

### Shrinking a box

Keep the four variables from MIXTURE.md. Use its four choices of endpoints and its upper bound on the variance for each of the new polynomials. Each choice gives a quadratic majorant for the excess over threshold divided by $h$. The functions in (4) and (5) were bounded uniformly on the box. Thus the polynomial coefficients are fixed throughout this step. The endpoint argument is unchanged, including for the constant threshold shift in (5).

Follow the two preliminary tests of [NONZERO.md, Section 2](NONZERO.md#2-which-word-classes-require-the-new-labels). If a coupled row still requires a bound after its first zero-only test, the verifier encloses all remaining classes in the middle box with radii $(0.035,0.048,0.074)$ on $a,c$ and on the lower and upper deviations of $z/a,z/c$. In the second zero-only test keep a divergence reserve of $0.32$.

For each quadratic use the completed square test in NONZERO.md. Let $A,C,Z$ be the deviations of $a,c,z$ from $`a_0,c_0,z_0`$. Enclose the absolute values of
~~~math
 A,\quad C,\quad Z-\frac{z_0}{a_0}A,\quad Z-\frac{z_0}{c_0}C,\quad
 C-Z+\frac{c_0-z_0}{1-a_0}A,\quad A-Z+\frac{a_0-z_0}{1-c_0}C
~~~
where at least one majorant is nonnegative. For instance the fifth expression equals $`(1-a)(\xi-\xi_0)`$ on the left. Take a common radius for the first two deviations. Divide the remaining bounds by the resulting lower bounds on $a,c,1-a,1-c$, respectively. Take the larger radius for each pair. The last pair gives $`\xi_-,\xi_+`$ on both sides by adding and subtracting the corresponding radius at the two centers. For each side use (3) of NONZERO.md to bound the mean total variation by
~~~math
 \sqrt{\frac{D_* H_*}{2r a_-}},
~~~
where $`H_*`$ is the largest nonnegative height, $r$ is the divergence reserve and $`a_-`$ is the new lower bound on that side. All radii are rounded up and checked.

### Repeating the tests

On the resulting box choose new trial probabilities and check both versions of (5). They exclude all violations of (1) at this step. Use (4) with reserve $0.37$ if another refinement may be needed. The reserve in [MIXTURE.md, Section 4](MIXTURE.md#4-replacing-the-neighbor-counts-by-their-tilted-laws) is available here because the label laws and the tilted neighbor laws on zero blocks are unchanged. The modified polynomials affect only the nonzero blocks.

If the four upper bounds for (4) are strictly negative we are done. Otherwise shrink the box again, using the four new quadratics and the new reserve. All remaining classes must have passed (1) at the previous step. At the new step we check (1) afresh by (5), since the trial probabilities may have changed. Each step applies its own bound to the original charge. We never add savings or divergence reserves from successive steps.

There are finitely many steps. Each negative test and each enclosure is strict on a compact region. Equivalently, if no uniform slack were possible, a limiting table would survive each preliminary test and reach a strictly negative terminal test. Thus polynomial losses in the type counts remain harmless.

## 5. The first tail interval

In the range $`0\le t\le0.042`$ use one rectangle per degree. Take $(u,v)$ from $(9041,30894)$ and $W=2(u+v)$. In degree order $(26,25,23)$ put
~~~math
  P_D=(u-\varepsilon_D,v),\qquad
  \varepsilon=(0.00394965,0.00125117,0).
~~~
These positions depend only on the degree. All the corners obtained by sign changes fit in the rectangle with half-widths $u,v$. With the common semiperimeter $W$, the weight and transport exponents of each retained coordinate are
~~~math
 \lambda_D=\frac{4(\|P_D\|_2-v)}{W},\qquad
 d_D=\frac{4(\|P_D\|_2-X\cdot P_D)}{W}.
~~~
Indeed an identity has length $`4\|P_D\|_2`$ and a swap has length $4v$. Connecting the sites to the outer rectangle gives the second expression to first order in the common inner scale.

Take $`q_D=2^{-\lambda_D}`$, tilt the left mark variable by $`\exp(0.4384407)`$ and the right by its reciprocal. Use the polynomial comparison in Section 6 of MIXTURE.md with these weights and replace $7678d$ by $`2244d_{26}+1339d_{25}+4095d_{23}`$. The verifier checks $`0<\lambda_D<1`$ and $`d_D\ge0`$, so the charge after transport still dominates $`2^{-|w|}`$. Use the original tail settings on the other 22 intervals.

## 6. Result and reproduction

The [verifier](verify_hits.py) recomputes the three marked weight distributions and checks the finite inequalities with Arb. Run from the repository root.

~~~sh
uv run --with python-flint==0.9.0 python -u scripts/run_capped.py --gib 1 --floor 10 attacks/auto-S47922-two-sided/verify_hits.py
~~~

The check covers 23 tail pieces, 597 exterior comparisons and 1,160 quadratic forms. It does not certify the asymptotic proof or the external planar comparison.

Use Section 6 of MIXTURE.md with the new $`\rho,X`$ and the same short-side pair $(6718,25423)$. Under S47912 we obtain for every $`n\ge1`$, every nonzero $n$-qubit vector $v$ and $`0\le\delta<1`$,
~~~math
 \chi(v)\ge 2^{c_T n}\frac{|\langle T^{\otimes n},v\rangle|^2}{\|v\|_2^2},
 \qquad
 \chi_\delta(T^{\otimes n})\ge(1-\delta^2)2^{c_T n}.
~~~
For each fixed $`\delta<1`$ this gives $`\chi_\delta(T^{\otimes n})\ge 2^{0.00868535196n}`$ for all sufficiently large $n$.
