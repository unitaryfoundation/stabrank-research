# One matching for three block sizes

Under the planar comparison S47912 the proposed lower exponent for fixed-error T rank increases from $0.00868469116$ in [SPLIT.md](SPLIT.md) to
~~~math
 c_T=\frac{27658945958538723061529}{3184642139502061680000000}
       =0.008685103301077\ldots
~~~
The difference is about $`4.12\cdot10^{-7}`$ per copy. The two reconstructions in [Sections 3–5](README.md#3-one-trial-from-a-single-noisy-state) stay the same.

## 1. The matching

Giving one left block 25 marks in place of 26 changes both its retained length and its contribution to the swap sum. We can choose how often to do this by pooling the marks of two kinds of left blocks before matching them to the right blocks.

Use the following numbers times a common factor $m$. All blocks are copies of $\mathrm{RM}(2,7)$. For 26 and 23 marks use [the two lists in SPLIT.md](SPLIT.md#1-why-change-the-split). For 25 use [Section 11](README.md#11-fixing-the-25-marked-positions).

| Side | Blocks | Marks per block | Marks | Bits kept |
| --- | ---: | ---: | ---: | ---: |
| Left | 22 | 26 | 572 | 2244 |
| Left | 13 | 25 | 325 | 1339 |
| Right | 39 | 23 | 897 | 4095 |

Choose one uniform matching between the two sides. Equate the bits at both ends of each edge and delete them. Each block has distance 32, so its retained bits determine the deleted ones. The product of any three lifted words has even weight on every block, and deleting equal pairs preserves this parity. There are $N=897m$ edges, $k=7678m$ retained bits and at least $(74\cdot29-897)m=1249m$ dimensions. We will take a random subspace of dimension $\lfloor\rho k\rfloor$ with $\rho=0.162464497$.

The counting issue is easiest to see in one example. If precisely the 25-mark blocks on the left are zero, a uniform left block is zero with probability $13/35$. A uniform edge sees a zero left block with probability $325/897=25/69$. We have to keep both counting measures.

## 2. Counting by edges

We give the changes to [ENTROPY.md](ENTROPY.md) and [COUPLING.md](COUPLING.md). Logs in this calculation are natural. On each side let $D$ denote the number of marks on a block and $w_D$ the fraction of the edges incident to blocks of that degree. Thus
~~~math
 (w_{26},w_{25})=(44/69,25/69),\qquad w_{23}=1.
~~~
There are $Nw_D/D$ blocks of degree $D$. Write $`D_*`$ for the largest degree on that side. The rate test now uses
~~~math
 T_0=\frac{\ln 2}{897}[1249-7678(\rho+d)] ,
~~~
where $d$ is the transport loss. Fix a class of words as in Section 3 of ENTROPY.md, keeping the full block and neighbor counts separately for each degree. Write $h$ for the fraction of matched bits that are zero. For $h>0$ let $ha_D$ be the fraction of blocks with $D$ marks that are zero. On the left put
~~~math
 a=\sum_D w_D a_D,\qquad \eta_D=\frac{w_D a_D}{a}.
~~~
On the right use $c$ in place of $a$. As before $hz$ is the fraction of edges joining two zero blocks. The next formulas involving division by $a,c,z$ are used only in the interior boxes where all three are positive.

Let $p_D$ be the law of the number $j$ of zero neighbors of a zero block with $D$ marks. Count neighbors with multiplicity. For $s=z/a$ the required mean identity is
~~~math
 \sum_D\eta_D\,\mathbb E_{p_D}(j/D)=s .
 \tag{1}
~~~
The mean need only hold after averaging over $D$. On an edge between two zero blocks the law of the left endpoint is
$`\widehat p(D,j)=\eta_D p_D(j)j/(Ds)`$. Record the joint law $P$ of both endpoint types on these edges. Each type includes the degree.

In (2) of ENTROPY.md replace the left side contribution by
~~~math
 \begin{aligned}
 &\sum_D\frac{w_D}{D}
  \left[H_2(ha_D)+(1-ha_D)\ln F_D(e^u)\right]-(1-h)u\\[2pt]
 &\qquad -ha\sum_D\frac{\eta_D}{D}
       \mathcal D(p_D\Vert \mathrm{Bin}(D,s)).
 \end{aligned}
 \tag{2}
~~~
Here $u$ is a single tilt on the left. The right uses its own tilt. Indeed, after fixing the total number of hits on the zero blocks, their positions form a uniform subset of the available marks. Independent Bernoulli draws of mean $s$ give this law on conditioning on their sum, an event of polynomial probability by (1). The block counts therefore have the binomial divergence cost in (2). Once both hit sets are known, matching between them is uniform. This gives the same $`-hz\mathcal D(P\Vert\widehat p\otimes\widehat p')`$ term with the enlarged types. The terms $-H_2(h)-hI(a,c,z)$ are unchanged.

For the label count (3) of ENTROPY.md, sum the individual prefix entropies by degree with coefficients $w_D/D$. In the edge table pool the degrees using $w_D$. A uniform matching of the two lists of marks gives the mutual information cost for that pooled table. Given a word, a right label may depend on both the degree and the count of each left neighbor as in COUPLING.md. A given pair of marks on the right meets one left block with probability at most $25/(N-1)$. The expected number of exceptional blocks is bounded, so the same convention of suppressing dependence there costs $o(1)$ per edge.

Use one reference label law per side. In $K_0$ replace the coefficient of the left marginal log by $\sum_D w_D/D=35/897$. For the marginal penalty use
~~~math
 G_i=\max\left(0,\sum_b|\Gamma_{ib}|-
       \frac{\delta_i}{D_*\max(X_i^0,h_{\max}a_+)}\right).
~~~
Indeed, in the marginal divergence bound one can replace $1/D$ by $`1/D_*`$ and pool the laws by convexity. Use the actual $D$ in (5) of ENTROPY.md and $n=128-D$ for the direct wire gain. Denote the resulting coefficient by $C_{Dj}$. The square terms of (6) use the averages under $\eta_D p_D(j)$ and $`\widehat p(D,j)`$, respectively.

## 3. Conditioning on the degree

Write $a_D^0,a_0,s_0$ for the box center and $\eta_D^0=w_D a_D^0/a_0$. Use a common real $\lambda_0$ on the left. Normalize
~~~math
 B_D(s)=\sum_j \Pr[\mathrm{Bin}(D,s)=j]\,
     \exp[C_{Dj}+\lambda_0(j-Ds)]
~~~
to obtain $Q_{D,s}$. The $\lambda_0$ terms cancel in the sum with weights $\eta_D/D$ by (1). Use the same convention on the right. The following argument works with or without dependent labels.

For the dependent case, use the conditional law (8) and the saving (9) in COUPLING.md, with a left index $(D,j)$. As there, omit the fourth-power term in $C_{Dj}$. Form the reference law $R$ on the left by drawing $(D,j)$ from $\eta_D^0 Q_{D,s_0}(j)$ and conditioning on a coin of bias $j/D$ coming up heads. In particular, normalize across both degrees after multiplying by $j/D$. Compute the row and column corrections $u_{Dj},v_l$ and $\beta$ from Section 3 of COUPLING.md.

The chain rule for this coin gives
~~~math
 \begin{aligned}
 \tfrac12s\|\widehat p-R\|_1^2
 &\le s\mathcal D(\widehat p\Vert R)\\[2pt]
 &\le\mathcal D(\eta\Vert\eta^0)
       +\sum_D\eta_D\mathcal D(p_D\Vert Q_{D,s_0}).
 \end{aligned}
 \tag{3}
~~~
Thus the left part of the error for the signed table costs at most $ha\beta$ times the last line. Set $`\phi=D_*\beta<1`$. We can charge the second term in (3) at rate $\phi/D\ge\beta$. For independent labels set $\phi=\beta=0$, all corrections zero and retain the fourth-power term of ENTROPY.md.

Replace $C_{Dj}$ by $C_{Dj}-ju_{Dj}/(1-\phi)$ in the normalizer and law, writing $\widetilde B_D,\widetilde Q_{D,s}$ for the results. Up to the separate cost $ha\beta\mathcal D(\eta\Vert\eta^0)$, the left count contribution after the correction is bounded by
~~~math
 ha\sum_D\frac{\eta_D}{D}
  \left[L_D(s)-(1-\phi)\mathcal D(p_D\Vert\widetilde Q_{D,s})\right],
 \tag{4}
~~~
where
~~~math
 \begin{aligned}
 L_D(s)={}&(1-\phi)\ln\widetilde B_D(s)\\[2pt]
 &+\phi\left[\ln B_D(s_0)-D\lambda_0(s-s_0)
                    +D D_{\rm bin}(s\Vert s_0)\right].
 \end{aligned}
~~~
To check (4), expand the logarithms of the two laws. For any coefficient independent of $D$, the weighted sum of $\mathbb E_{p_D}(j-Ds)$ with weights $\eta_D/D$ vanishes. This applies to the log ratio of the two binomials as well as to the linear tilt. It is why $\phi$ and $\lambda_0$ must be common within a side in this calculation.

### Where the degree cost goes

The degree cost in (3) comes out of the entropy of the zero blocks. Write $A_D=a_D-a_D^0$, $A=a-a_0$, and put $a_\pm=a_0\pm\Delta$. Subtracting the block entropies in (2) from their tangents at $a_D^0$ gives a loss
~~~math
 \sum_D\frac{w_D}{D}D_{\rm bin}(ha_D\Vert ha_D^0).
~~~
Separate the common coefficient $`1/D_*`$. For that part use the chain rule, revealing the zero indicator before the degree. Discard the conditional divergence on nonzero blocks. For the excess coefficient on each degree use Pinsker. The loss is at least
~~~math
 \begin{aligned}
 &\frac{D_{\rm bin}(ha\Vert ha_0)+ha\mathcal D(\eta\Vert\eta^0)}{D_*}\\[2pt]
 &\quad+2h^2\sum_D w_D(1/D-1/D_*)A_D^2 .
 \end{aligned}
~~~
This pays $ha\beta\mathcal D(\eta\Vert\eta^0)$. On dividing the remaining loss by $h$, the first line still contributes at least
~~~math
 \frac{A^2}{2D_*a_+(1-ha_+)}
 +\frac{2(1/D_*-\beta)w_{26}^2}{a_+}
      \left(A_{26}-\frac{a_{26}^0}{a_0}A\right)^2 .
 \tag{5}
~~~
The first term uses $`ha_+<1/2`$. The second uses Pinsker for the two values of $D$. Omit this second term on the right.

## 4. Replacing the neighbor counts by their tilted laws

Write $x_{Dji}$ for the probability of a label at least $i$ on a zero block of degree $D$ with $j$ zero neighbors. Set $`b_i=x_{D_*,D_*,i}`$. For each degree take the following expectations under $\widetilde Q_{D,s}$.
~~~math
 \begin{aligned}
 M_{Di}(s)&=\mathbb E x_{Dji},\\[2pt]
 N_{Di}(s)&=b_i-\mu_i+\frac{\mathbb E[j(x_{Dji}-b_i)]}{Ds}.
 \end{aligned}
~~~
Use **one** $b_i$ for the side. With the actual laws $p_D$ in place of the tilted laws, (1) makes the $\eta$-average of $N_{Di}$ exactly the deviation of the edge mean from $\mu_i$.

In (7) of ENTROPY.md use $\sum_D\eta_D M_{Di}$ and $\sum_D\eta_D N_{Di}$ for the two functions, and use (4) without its negative divergence for the log term. Set
~~~math
 \begin{aligned}
 4(1-\phi)\omega=\sum_i\bigg[&
 h_{\max}a_+ G_i\max_D D\,\operatorname{range}_j(x_{Dji})^2\\[2pt]
 &+\frac{r_i}{s_-}\max_D
   \frac{\operatorname{range}_j(j(x_{Dji}-b_i))^2}{D}\bigg].
 \end{aligned}
~~~
Indeed, by Pinsker and Cauchy–Schwarz, for any functions $f_D$ the squared change in their averaged mean is at most
~~~math
 \frac12\max_D\left[D\operatorname{range}(f_D)^2\right]
      \sum_D\frac{\eta_D}{D}\mathcal D(p_D\Vert\widetilde Q_{D,s}).
~~~
Apply this first to $x_{Dji}$ and then to $j(x_{Dji}-b_i)/(Ds)$. The resulting square errors are paid by the negative term in (4), using the factor $1/(1-\omega)$ for the squares of the replacement means. The verifier requires $\omega<1$.

## 5. The four-variable check

Use $X$ from $(11138,38491)$ in the circle parametrization of the main proof. Write $t^2=(1-h)/h$. For $0.625\le t\le0.848$ the 79 intervals in [mixture.json](mixture.json) cover the whole range. The first entry in each row is its upper endpoint in millionths. Use the following choices at the interval midpoint $t_m$.

| Condition | Choice |
| --- | --- |
| $0.744\le t_m<0.802$ | 12 equal steps up to $\alpha_{12}=0.345$ |
| Other midpoints | 8 equal steps up to $\alpha_8=0.310$ |
| $0.755\le t_m<0.795$ | Dependent labels, with the scores below |
| Other midpoints | Independent labels |

Use the same four-step test as in Section 6 of ENTROPY.md outside each box and for the five rows in mode 0. A tilt on $a$ applies to every left degree through the same multiplier per edge. Use the degree-specific cover probabilities from the row. In mode 1 impose $|A|\le\Delta$ and the corresponding constraint on the right. Set $\Delta=0.054$ for $t_m<0.653$ and $0.061$ otherwise. On either side restrict $s$ to $`[s_-,s_+]=[s_0-0.048,s_0+0.106]`$. The two lists of score increments for (8) of COUPLING.md are
~~~text
47071 47571 48071 55739 63573 71407 92809 103444 114078 127546 118745 109944
0 48790 97580 77584 77451 77318 92515 101080 109645 116177 106012 95847
~~~
Normalize each list by its sum and take partial sums beginning with 0. The right degree is 23, so use the first 23 caps of COUPLING.md.

### The quadratic bound

As in Section 6 of ENTROPY.md, test both endpoints in $h$ before dividing by $h$. For fixed proportions the twice differentiated entropy combination is nonnegative, since $`a_D\le a_+/w_D<1`$ and $\sum_D w_D/D$ summed over both sides is less than one. The other terms are affine or positive multiples of squares of affine functions. Use $h_{\max}$ for $G_i$ and $\omega$ throughout.

After division, use the four variables $A$, $C=c-c_0$, $Z=z-z_0$ and $A_{26}-A_{25}$. The individual deviations are recovered from $A=\sum_D w_D A_D$ and their difference. The binary edge information estimate of ENTROPY.md is unchanged. The following details specify the other terms of [verify_mixture.py](verify_mixture.py).

* Use (5) and the excess loss preceding it. Expand the log of each nonzero word polynomial at the common tilt $u_0$, using $u=u_0+0.9A$. The verifier bounds each variance by $8.3$ over the entire tilt interval. The sum of the quadratic remainders has weight at most $`\sum_D w_D/D-ha_-/D_*`$ before division.
* For $L_D(s)$ use the constant, slope and upper bound on half the second derivative from the same polynomial tests as in ENTROPY.md and COUPLING.md. Write $V=Z-s_0 A$, so $a(s-s_0)=V$. Set $l_D=L_D'(s_0)/D$ and $\bar l=\sum_D\eta_D^0 l_D$. The slope terms sum to
~~~math
 \bar l V+\frac{V}{a}\sum_D w_D(l_D-\bar l)A_D .
~~~
  Bound the second-order term by the largest curvature bound divided by its degree, times $V^2/a$, taking the larger endpoint bound for the resulting coefficient. Only the displayed slope term still depends on $1/a$ outside the four variables. Test both $`a_-`$ and $`a_+`$ in that denominator. The dependence on the reciprocal is affine.
* Let $d_i$ bound the squared secant slope of each $M_{Di}$, and $e_i$ bound $s$ times that of each $N_{Di}$, from $s_0$ to $s$. Use the same coefficient-ratio tests as in ENTROPY.md. In the first square of (7) the deviation is
  $h\sum_Dw_Da_D M_{Di}(s_0)-X_i^0$ plus a remainder of squared size at most $h^2 d_i V^2$. In the second, after multiplying by $z$, use
~~~math
 z\left(\sum_D\eta_D N_{Di}(s)\right)^2\le
 \frac{7s_+}{a_-}\left(\sum_Dw_Da_DN_{Di}(s_0)\right)^2+
 \frac{7e_i V^2}{6a_-}.
~~~
  These follow by averaging the secant bounds and using $(u+v)^2\le(1+\epsilon)u^2+(1+1/\epsilon)v^2$, with $\epsilon=0.57$ for the first square and $6$ for the second.

Each of the 74 rows with a box now needs four quadratic forms. Elimination gives a strictly negative upper bound for the charge minus $T_0$, divided by $h$, on all 296 forms. The right side has only one degree, so no further variable or reciprocal test is needed.

## 6. Tails and conclusion

Use the tail argument in [SPLIT.md](SPLIT.md#3-the-tails), with the same mark tilt on both left degrees. The required comparison is
~~~math
 P_{26}(t)^{22} P_{25}(t)^{13} P_{23}(t)^{39}
   <(1+t^2)^{897}\exp(897T_0).
~~~
The power on the right comes from matching a single pool of marks. Clearing the denominator gives a polynomial test of degree 1794. The 23 intervals pass in 24 pieces.

The first moment and replication argument in ENTROPY.md now gives the desired code. In particular, its word charges still dominate $`2^{-|w|}`$, since the direct gain on a block is at most $nd\ln 2$. Use $(6718,25423)$ for $(b,y_b)$ in Section 6 of the main proof. With $X=(x,y_x)$ the fixed-error conclusion is
~~~math
 \begin{aligned}
 c_T&=\frac{(1-b)\rho/2-2(1-xb-y_xy_b)}{3(1+b)},\\[2pt]
 \chi_\delta(T^{\otimes n})&\ge(1-\delta^2)2^{c_Tn}
 \quad(n\ge1,\ 0\le\delta<1).
 \end{aligned}
~~~
Run the check from the repository root with

~~~sh
uv run --with python-flint python -u scripts/run_capped.py --gib 1 --floor 10 attacks/auto-S47922-two-sided/verify_mixture.py
~~~

The program recomputes the three profiles, the tail comparisons, 597 exterior tests, the 296 forms and the stated fraction. The argument above and the external planar comparison require separate review.
