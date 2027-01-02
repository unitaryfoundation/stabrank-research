# Allowing a selected block to contain swaps

Conditional on S47912, the proposed lower exponent per T at fixed error is
~~~math
 c_T=\frac{1346489565969950784091}{155032002617664048000000}
     =0.00868523623016487\ldots .
~~~
The change from [MIXTURE.md](MIXTURE.md) is $`1.33\cdot 10^{-7}`$. Keep its blocks, marks and uniform matching. Take $\rho=0.162464455$ and the circle pair $(1099,3798)$ for $X$. All logs here are natural.

The gain comes from a choice of paths. Suppose a block has 102 retained bits, of which 22 are ones. Requiring every selected block to be zero rules out that block at every step. Instead we can select it with small probability. Its 80 identity coordinates still take the shortest paths. We pay an extra charge on the other 22 coordinates. In return, seeing a selected block tells us less about the word. This helps only after we include the cost of revealing the list of selected blocks.

## 1. An inner position shared by all weights

Use the rectangles $U,V_i$ and lengths $s_i$ of [Section 14.1](README.md#141-a-sequence-of-rectangles). Let $V_0=U$, write $W=2(U_x+U_y)$, and use the convention of [ENTROPY.md](ENTROPY.md) that $`g_i=4(\ln 2)(s_i-\|V_i\|_2)/W`$. The positive directions used here decrease the ratio of the first coordinate to the second at every step. For a block assigned label $i>0$, place its initial four sites at the four sign choices of
~~~math
    P_i=\frac{U_y}{V_{i,y}}V_i.
~~~
Thus $0<P_{i,x}\le U_x$ and $P_{i,y}=U_y$. Keep those sites fixed during all folds below $i$. At level $i$ connect them directly to the corners of $V_i$. Thereafter use the common path. For label 0 keep the original path.

This prescription gives a single placement for every sum. At the initial word sum all labels are known. At the fold at level $j$ the parent records all labels above $j$. Sites for those labels are fixed inside $U$. Every other site has reached $V_j$. The hull therefore has semiperimeter at most $W_{V_j}$. The ordinary sum estimate with this upper bound follows from the same estimate at the actual semiperimeter by monotonicity of the power sum. One may equivalently pad the rectangle corners with trivial legs. Consequently the list cost is still (1) of ENTROPY.md. It matters here that $P_i$ is independent of the word once the label is known.

For a block with $D$ marks write $n=128-D$ and let $H$ be the retained weight. An identity coordinate travels a total distance proportional to $`\|P_i\|_2+\|V_i-P_i\|_2=\|V_i\|_2`$. A swap shortens the initial part by $`4(\|P_i\|_2-U_y)`$ in place of $4(1-U_y)$. Relative to label 0 the saving in the log charge is
~~~math
 n g_i-H\Delta_i,\qquad
 \Delta_i=\frac{4\ln 2}{W}(1-\|P_i\|_2)\ge0 .                         \tag{1}
~~~
It can be negative. The old gain for $H=0$ is unchanged. Since the saving is at most $nd\ln 2$, the lower bound on the charge needed for injectivity and sector sizes in MIXTURE.md still holds.

## 2. Which word classes require the new labels?

Use Sections 2–5 of MIXTURE.md. We write the left-side formulas. Exchange $a,c$ and transpose $J,\Gamma$ for the other side. Keep the original conditional label law on zero blocks, including the dependence from [COUPLING.md](COUPLING.md). On nonzero blocks make independent choices given the word, independent also of all choices at zero blocks. Let $P$ bound the probability of a positive label on each nonzero block. Use $P=0$ for the preliminary estimates and $P=0.016$ for the last estimate.

Refine a class by the full endpoint types on each edge, recording degrees, block words and counts of zero neighbors. There are polynomially many such tables. Conditional label marginals and their joint edge means are fixed within a class up to the exceptional repeated neighbors already treated in COUPLING.md. The bounded dependence argument there still proves concentration. We can use different choices on different classes.

### Marginal divergence

At prefix $i$ write $x=X_i^0$ for the reference probability of selection and $y$ for the probability under the new pooled law. Put $y=X_i+e_i$ where $X_i$ counts only zero blocks and $0\le e_i\le P$. For $u(t)=x+t(y-x)$, Jensen's inequality with density $2(1-t)$ gives
~~~math
 D_{\rm bin}(y\Vert x)
  =(y-x)^2\int_0^1\frac{1-t}{u(t)(1-u(t))}\,dt
  \ \ge\ \frac{(y-x)^2}{2v(1-v)},\qquad v=(2x+y)/3 .
~~~
This uses the convexity of $1/u+1/(1-u)$, with endpoint values by continuity of the divergence. In the box under consideration $v\le v_i=(2x+\max(x,h_{\max}a_+)+P)/3<1/2$. In place of $G_i$ in MIXTURE.md set
~~~math
 L_i=\max\left(0,\sum_b|\Gamma_{ib}|-
          \frac{\delta_i}{D_*v_i(1-v_i)}\right).
~~~
For $P=0$ simply use $G_i=L_i$. For the last estimate set $\tau=0.91$ and use $G_i=(1+\tau)L_i$ on the old deviation $X_i-x$. Indeed,
~~~math
 L_i(y-x)^2\le (1+\tau)L_i(X_i-x)^2+(1+1/\tau)L_i e_i^2.
~~~
If a nonzero block has probability $p$ of a positive label, $e_i^2$ is bounded by the edge average of $p^2$ with 0 on zero blocks. Including the factor $1/2$ from the marginal bound, it suffices to charge each nonzero block
~~~math
 C_Dp^2/2,\qquad C_D=D(1+1/\tau)\sum_i L_i.                         \tag{2}
~~~

### Two preliminary tests with $P=0$

Keep the four variables of Section 5 of MIXTURE.md. Write $\Delta$ for the radius in both $a,c$, and $r_-,r_+$ for the radii below and above the central values of $z/a,z/c$. The verifier uses these three boxes on the relevant rows.

| Test | $\Delta$ | $r_-$ | $r_+$ | Divergence held back |
| --- | ---: | ---: | ---: | ---: |
| Outer | 0.061 | 0.048 | 0.106 | 0 |
| Middle | 0.032 | 0.048 | 0.066 | 0.32 |
| Inner | 0.017 | 0.026 | 0.026 | 0 |

All entries in the table are exact. The test entering the middle box uses radius 0.066 in both directions, intersected with the outer box. In both preliminary tests, consider the four quadratic upper bounds on the excess over $T_0$, divided by $h$. If each is strictly negative everywhere we are done. Otherwise any class not already covered satisfies at least one nonnegative quadratic inequality. We enclose each such region in the next box.

For detail, write one quadratic as $`M-(t-t_*)^{\mathsf T}B(t-t_*)`$ with $B$ positive definite. When $M\ge0$, each linear form $\ell^{\mathsf T}t$ in that region has absolute value at most
~~~math
 |\ell^{\mathsf T}t_*|+\sqrt{M\ell^{\mathsf T}B^{-1}\ell}.
~~~
The four forms are $A=a-a_0$, $C=c-c_0$, $Z-s_0 A$, $Z-s'_0 C$, where $Z=z-z_0$, $s_0=z_0/a_0$, $s'_0=z_0/c_0$. Divide the last two bounds by the current lower bounds for $a,c$. This proves the claimed enclosure. The verifier evaluates the formula by completing squares. The four endpoint tests still suffice by the convexity and affine dependence proved in MIXTURE.md.

In the middle test reserve $r=0.32$ in (4) of MIXTURE.md by replacing $1-\phi$ in the denominator defining $\omega$ by $1-\phi-r$. The logarithmic normalizers and $\phi$ stay unchanged. This leaves, on the left, the additional **negative** term
~~~math
 -ra\sum_D\frac{\eta_D}{D}\,
             \mathcal D(p_D\Vert\widetilde Q_{D,s})
~~~
after division by $h$. The right side has its own such term. Let $M$ now be the largest height among the middle quadratics, or zero if all are negative. A class that still needs a bound must satisfy, on each side,
~~~math
 \sum_D\eta_D\,\mathrm{TV}(p_D,\widetilde Q_{D,s})
    \le\sqrt{\frac{D_*M}{2r a_-}}\le 0.086.                          \tag{3}
~~~
Here $a_-$ is the **inner** lower bound, available from the enclosure. The first inequality is Pinsker followed by Cauchy–Schwarz. The second is checked separately on each row. These preliminary estimates use one choice of labels. We are now free to use a second choice for the remaining classes. No divergence is spent twice in the same estimate.

## 3. What a nonzero block gains from its neighbors

The mixed differences $J$ of the prefix log likelihoods are as in Section 4 of ENTROPY.md. A nonzero block that takes label $i>0$ has cumulative indicator $1$ at steps $1,\ldots,i$. If its opposite endpoint has label $b>0$, the saving from the mixed term on that edge is
~~~math
      K_{ib}=\sum_{u\le i,v\le b}J_{uv}.
~~~
Use 0 when either label is 0. Edges with two zero blocks retain their original contribution. For a zero neighbor of degree $D'$ with $k$ zero neighbors of its own, write
~~~math
 B_i(D',k)=\sum_{u\le i,v}J_{uv}x'_{D'kv}.
~~~
This is the conditional mean saving given label $i$ on the nonzero block. The marginal $x'$ is unchanged by the dependence on the labels of other zero blocks.

For each side take
~~~math
 b_i=\max\{0,-\min_{D',k}B_i(D',k),-(P/2)\min_b K_{ib}\}.
~~~
Charge $b_i$ on every incident edge if the nonzero block takes label $i$. On an edge with two nonzero ends, the conditional chance of a positive label at the other end is at most $P$. Thus the expected charge at each end covers half the possible expected loss. This uses independence given the word. On an edge to a zero block we can credit back
~~~math
       F_i(D',k)=b_i+B_i(D',k)\ge0.
~~~
This accounts for the full mixed term on all three kinds of edge.

### Averaging over the available marks

We need a lower bound $d_i$ for the mean of $F_i$ at a uniform mark on a right zero block that goes to a nonzero block. Here the opposite side has $s'=z/c$. Such marks have law proportional to
~~~math
       \eta'_{D'}p'_{D'}(k)(1-k/D'),
~~~
with normalizer $1-s'$. In each degree take the increasing minorant $f_i(k)=\min_{l\ge k}F_i(D',l)$. Under $\widetilde Q_{D',s'}$ reweighted by $1-k/D'$, the mean of $f_i$ is smallest at the lower endpoint of the inner interval for $s'$. Indeed the ratio of the probabilities at two parameters is a constant times a geometric sequence in $k$, increasing with $k$ for a larger parameter. Pairing terms in the covariance of two increasing functions gives the claim.

Let $m_i$ be the smallest of those endpoint means over the opposite degrees. Then at every allowed $s'$ the reference mean of $(1-k/D')(F_i-m_i)$ is nonnegative in each degree. With
~~~math
 R_i=\max_{D'}\operatorname{range}_k\big[(1-k/D')(F_i(D',k)-m_i)\big],
~~~
(3) shows we may take
~~~math
 d_i=\max\left\{\min_{D',k}F_i(D',k),
              m_i-\frac{0.086 R_i}{1-s'_+}\right\}.                   \tag{4}
~~~
The zero counts here are weighted by edge frequencies.

### Charging the assignment of the other marks

Fix the two block word lists, all hit positions on zero blocks and the matching on the edges between two zero blocks, as in Section 2 of MIXTURE.md. Among the $Nh(1-a)$ zero bits on nonzero left blocks, exactly $Nh(c-z)$ receive a mark from a zero right block. A fraction
~~~math
      \xi=\frac{c-z}{1-a}\ \ge\ \xi_-=
                \frac{c_-(1-s'_+)}{1-a_-}
~~~
of these bits therefore receives a credit. The types of the incoming marks are uniformly shuffled, including a blank for a nonzero neighbor. The corresponding shuffle on the right is independent. This follows by first matching the remaining marks of zero blocks to distinct eligible positions on the other side and then matching the two lists still left. Bits equal to 1 always have nonzero neighbors.

Suppose the probabilities of positive labels on a given nonzero block are $p_i$, with $p=\sum_i p_i\le P$. Use the expected log credit $Y=\sum_i p_i F_i(D',k)$ on a mark from a zero block and $Y=0$ on a blank. The verifier checks $P\max F_i\le 0.01$. Hence $0\le Y\le0.01$ and
~~~math
 \mathbb E e^{-Y}\le 1-0.995\,\mathbb E Y
 \le \exp\left(-\xi_-\sum_i p_i r_i\right),
 \qquad r_i=0.995 d_i.                                               \tag{5}
~~~
The expectation is over one independent draw from the empirical distribution of incoming marks. Conditioning independent draws on the prescribed histogram gives the uniform shuffle. The conditioning event has inverse polynomial probability by the multinomial type bound, since the alphabet is fixed. Thus the product of (5) over eligible positions, times a polynomial, bounds the expectation of the exponential of minus the total log credit.

This is a word count estimate. Within a refined class the total credit is fixed. In bounding its expected weighted count we can sum over all shuffles, since all weights are nonnegative. We then apply the simultaneous Markov argument of Section 3 of ENTROPY.md. This retains the old divergence charges for the zero counts and their joint table. The label law on a nonzero block depends only on its degree and retained weight, both fixed **before** the shuffles. The two expectations, over the labels and over the matching, enter in that order.

## 4. The nonzero word polynomial

For each degree and retained weight $H$ define
~~~math
 u_i=ng_i-H\Delta_i+\alpha_i\ln\pi_i-D b_i+
                 \sum_{j\le i}[D U_j-\delta_j\ln(1-X_j^0)] .
~~~
Here $U_j$ is the first difference of the log likelihood from ENTROPY.md, unrelated to the coordinates of the rectangle $U$. Write $y_j=\sum_{i\ge j}p_i$ and let $\mathsf H_j$ be the entropy of $(1-y_j,p_j,\ldots,p_L)$. Relative to label 0 the saving, before (5), is at least
~~~math
 A_H=\sum_i p_i u_i+\sum_j\delta_j\mathsf H_j-C_Dp^2/2.              \tag{6}
~~~
Indeed (1) supplies the path gain. The change in marginal cross entropy and the linear part of the joint likelihood give the terms with $\pi_i,X_j^0,U_j$. The conditional prefix entropy adds $\mathsf H_j$, since these draws are independent of the zero-block labels given the word. Equations (2) and (5) account for the remaining marginal and edge terms.

For a full block word of weight $w$ with $j$ marked ones, $H=w-j$. Replace its summand in the nonzero word polynomial $F_D(t)$ by
~~~math
       q^H t^j \exp\left[-A_H-(D-j)\xi_-\sum_i p_i r_i\right].        \tag{7}
~~~
There are $D-j$ eligible positions. For $H\ge55$ always use label 0. The minimum distance gives $H\ge 32-D$ for a nonzero block. The zero word is excluded from this polynomial. The three resulting polynomials have positive coefficients wherever the originals do, so all the tilt and variance bounds apply after recomputation.

### Choice of probabilities

Fix $H$ and choose a trial price $t\ge0$. Start with $v=0$ and process $i=1,\ldots,L$, setting
~~~math
 f_i=\exp[(u_i+2.5r_i-t-v)/\alpha_i],\qquad
 v\leftarrow v+\alpha_i\ln(1+f_i).
~~~
Given that no larger label has been chosen, take label $i$ with probability $f_i/(1+f_i)$. Thus $p_i=f_i/\prod_{l\ge i}(1+f_l)$. For this law the final value of $v$ equals $\sum_i p_i(u_i+2.5r_i-t)+\sum_j\delta_j\mathsf H_j$. This follows by induction. Adding the new largest label adds its binary entropy to every prefix through that level and multiplies the old conditional terms by $1/(1+f_i)$. The coefficient of this binary entropy is $\alpha_i$. Substitution gives the stated update. In particular (6) equals
~~~math
     v+tp-2.5\sum_i p_i r_i-C_Dp^2/2 .
~~~
The program uses thirteen bisections on $[0,12]$, moving the lower endpoint up if $t<C_Dp$ or $p>P$. It uses the final upper endpoint and checks $0<p<P$. Optimality of this choice is unnecessary. The number 2.5 is a parameter in the choice, and is subtracted back before using (7).

## 5. Certificate and conclusion

Use the same [mixture.json](mixture.json) as in MIXTURE.md. All intervals are in the parameter $t$ of that file, with the endpoints stored in millionths. They cover the central range $[0.625,0.848]$ and both tails. Here are the changes to the finite checks.

* Use the new $X,\rho$ throughout. Between endpoints 715400 and 754838 set the initial radius $\Delta$ to $0.062$. Include the interval starting at 753081 in the dependent calculation. These changes give 25 intervals with dependent labels.
* On those 25 intervals use the marginal curvature of Section 2 with $P=0$. Five pass directly. On the remaining 20, use the middle test, then use (7) in the inner box with the choice of $G_i$ preceding (2). Each test rechecks the bounds for the whole relevant box, including the variance along the tilt. Other intervals keep their old estimates at the new parameters.
* The first tail interval splits into three pieces. There are 25 tail pieces, 79 central intervals, 597 exterior tests and 296 final quadratic forms. The middle and inner tests together add 160 forms to the initial 296. Every final excess divided by $h$ on the rows with a box has upper bound below $-10^{-8}$. This last number refers only to the terminal quadratic test.

Each exclusion uses a strict test on a compact set. Equivalently, for a fixed row the maximum of the finitely many quadratic upper bounds is continuous, as are the total variation constraints on the pooled count tables in the boxes. The region on which a preliminary cost could reach the threshold lies strictly inside the next valid region. The finite bounds therefore leave a uniform positive margin in the first moment argument. Taking a smaller margin absorbs the polynomial factors from the additional types.

Apply Section 6 of MIXTURE.md to get a code of rate $\rho$, then use the same circle pair $(6718,25423)$ for the short side of the reconstruction. For every positive integer $n$, nonzero $n$-qubit vector $v$ and $0\le\delta<1$ the conclusion is
~~~math
 \begin{aligned}
   \chi(v)&\ge 2^{c_T n}\frac{|\langle T^{\otimes n},v\rangle|^2}{\|v\|_2^2},\\[2pt]
   \chi_\delta(T^{\otimes n})&\ge(1-\delta^2)\,2^{c_T n}.
 \end{aligned}
~~~
In particular the exponent $0.00868523623$ without the prefactor works for each fixed $\delta<1$ and all sufficiently large $n$.

Run the [verifier](verify_nonzero.py) from the repository root.

~~~sh
uv run --with python-flint python -u scripts/run_capped.py --gib 1 --floor 10 attacks/auto-S47922-two-sided/verify_nonzero.py
~~~

It recomputes the three profiles from their marked sets, uses outward rounding for the inequalities and checks the stated exponent by rational arithmetic. It does not verify the asymptotic argument or the external planar comparison.
