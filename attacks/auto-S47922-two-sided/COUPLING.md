# Choosing neighboring blocks together

In [ENTROPY.md](ENTROPY.md) each zero block draws its own label. All the labels are independent once we fix the word. Here the left blocks draw first. Each right block can see the labels of its zero neighbors before it makes its choice.

There are two effects. When selected blocks meet more often, the matching admits fewer pairs of lists. On the other hand, each word has fewer choices of lists. We keep the probability of each single label unchanged and bound the two effects separately.

Conditional on S47912 this gives
~~~math
 \begin{aligned}
 \chi_\delta(T^{\otimes n})&\ge (1-\delta^2)2^{cn},\\[2pt]
 c&=\frac{23546147355444207215353}{2711280314177876400000000}
  =0.00868451234360\ldots
 \end{aligned}
~~~
for every positive integer $n$ and every $0\le\delta<1$. This is a small refinement of the exponent $0.00868438653524\ldots$ from independent labels.

Use the setup and equations (1)–(4) of [ENTROPY.md](ENTROPY.md). Logs here are natural. The word count (2), the individual label probabilities and the reference tables all stay the same.

## 1. Preserve the marginal probabilities

Fix the word $W$. For a zero block on the left with $k$ zero neighbors let $I$ have the old distribution $p_{ki}$, including label 0. For a zero block on the right with $l$ zero neighbors write $B$ for a draw from the old distribution $p'_{lb}$. Nonzero blocks always get label 0.

Use scores $F_i,G_b$ in $[0,1]$ with means $m_k=\mathbb E F_I$ and $m'_l=\mathbb E G_B$. Draw all the left labels independently. For a right zero block let
~~~math
 S=\sum_{v}\tau_{k_v l}(F_{I_v}-m_{k_v}),\qquad
 \Pr[B=b\mid W,\text{left labels}]=p'_{lb}[1+(G_b-m'_l)S].
~~~
The sum runs over its zero neighbors. Draw the right labels independently given the left labels and the word. For $k,l\ge1$ require
~~~math
 \tau_{kl}\ge0,\qquad
 l\tau_{kl}\max\{m_k(1-m'_l),(1-m_k)m'_l\}\le\sigma_l\le1.
 \tag{8}
~~~
Each summand after multiplication by $G_b-m'_l$ is at least $-\sigma_l/l$. The displayed probabilities are nonnegative and sum to one. Since $\mathbb E S=0$, every marginal remains unchanged. For $l=0$ take $S=0$.

If a right vertex has a repeated neighbor, use $S=0$ there too. Among the 24 edges at a right vertex, any given pair meets the same left vertex with probability $24/(N-1)$. Thus the expected number of exceptions is bounded independently of $N$. We may require at most $\sqrt N$ exceptions on the high probability event used in Sections 3–4 of ENTROPY.md. Omitting their contributions in the estimates below costs $o(1)$ per edge, uniformly over words.

Put
~~~math
 A_{ki}=\mathbb E[\mathbf{1}_{I\ge i}(F_I-m_k)],\qquad
 A'_{lb}=\mathbb E[\mathbf{1}_{B\ge b}(G_B-m'_l)].
~~~
On an edge between two zero blocks the joint cumulative entries now equal
~~~math
     x_{ki}x'_{lb}+\tau_{kl}A_{ki}A'_{lb}.
~~~
Only the summand from the current edge survives by independence. Formula (3) still applies. The empirical table concentrates because each entry is an average of bounded functions of independent coins within distance two of the edges. Only $O(N)$ pairs of edges can share any coins, so the variance is $O(1/N)$. The expected table is fixed up to $o(1)$ within each word class by the joint count distribution $P$. The argument applies to any distribution on a subset of that class.

In (4) the normalization term only involves the marginals. The linear term with the mixed matrix $J$ therefore saves
~~~math
       hz\,\mathbb E_P\big[\tau_{kl}A_k^{\mathsf T}J A'_l\big]
~~~
per edge, up to $o(1)$. The direct wire savings in (1) are unchanged.

## 2. Price the dependence

For the conditional entropy in (1), first reveal the left prefix. Bound the remaining entropy from below by conditioning on the **full** left labels. This makes the right prefixes independent. At a single right block the decrease from the old conditional entropy is then the expected divergence of the new prefix law from its marginal.

Write $B_j$ for the prefix of $B$ at step $j$. For a given value of $S$ the density relative to the marginal at that prefix equals $1+u$, with
~~~math
 u=S\,\mathbb E[G_B-m'_l\mid B_j].
~~~
The expectation in this formula uses the old law. The divergence is the average of $\Phi(u)=(1+u)\ln(1+u)-u$ under the old prefix law. The linear term integrates to zero. For $u\ge-\sigma$ and $0<\sigma\le1$,
~~~math
 \begin{aligned}
 \Phi(u)&\le \tfrac12 u^2-\tfrac16u^3+d(\sigma)u^4,\\[2pt]
 d(\sigma)&=\frac{(1-\sigma)\ln(1-\sigma)+\sigma-\sigma^2/2-\sigma^3/6}{\sigma^4}.
 \end{aligned}
~~~
Indeed the Taylor remainder divided by $u^4$ is decreasing by its integral formula, since $\Phi^{(4)}(u)=2/(1+u)^3$ is decreasing. Use continuity at $-1$, so $d(1)=1/3$.

For $r=2,3,4$ set
~~~math
 W_{kr}=\mathbb E(F_I-m_k)^r,\qquad
 Q_{lr}=\sum_j\delta_j\,\mathbb E\left[(\mathbb E[G_B-m'_l\mid B_j])^r\right].
~~~
The summands of $S$ are independent and centered. Its second and third moments are sums of individual moments. In the fourth moment each pair contributes six times the product of their variances. Using $2ab\le a^2+b^2$ gives
~~~math
 \mathbb E S^4\le
 \sum_v \tau_{k_vl}^{\,4}\big[W_{k_v,4}+3(l-1)W_{k_v,2}^2\big].
~~~
Thus the net saving in the upper bound on (1) per edge is at least $hz\mathbb E_P D_{kl}$ up to $o(1)$, where
~~~math
 \begin{aligned}
 D_{kl}={}&\tau A_k^{\mathsf T}J A'_l
    -\tfrac12\tau^2 W_{k2}Q_{l2}
    +\tfrac16\tau^3 W_{k3}Q_{l3}\\[2pt]
   &-d(\sigma_l)\tau^4[W_{k4}+3(l-1)W_{k2}^2]Q_{l4},
       \qquad \tau=\tau_{kl}.
 \end{aligned} \tag{9}
~~~
Here the comparison uses the linear contribution of the actual edge table in (4) for both choices. In particular we compare two upper bounds on the charge.

## 3. Keep the saving when the counts vary

We must allow every feasible joint law $P$. Use the centered product $f_{kl}=-(x_k-\mu)^{\mathsf T}J(x'_l-\nu)$ from Section 5 of ENTROPY.md. Define the signed table
~~~math
 L_{kl}=1+f_{kl}-\exp(f_{kl}-D_{kl}).
~~~
Exponential tilting and $\ln t\le t-1$ give
~~~math
 \mathbb E_P(f-D)-\mathcal D(P\Vert\hat p\otimes\hat p')
 \le\ln\mathbb E_{\hat p\otimes\hat p'}e^{f-D}
 \le\mathbb E_{\hat p\otimes\hat p'}(f-L).
~~~
As before, the mean of $f$ is bounded by the two sums of squared deviations with coefficients $r_i/2$ and $r'_i/2$. In (5) **omit the fourth-power term**. The table $L$ already accounts for the exponential remainder. Denote this shortened coefficient by $C_k$.

For the left degree $D=25$ let $s_0=z_0/a_0$ be the box center and form
~~~math
 Q^0(k)=\frac{\mathrm{Bin}(D,s_0)(k)\exp(C_k+\lambda_0(k-Ds_0))}{B_0},
 \qquad R_k=\frac{kQ^0(k)}{\sum_i iQ^0(i)}.
~~~
Here $B_0$ normalizes the law. Use primes on the right, with $D=24$ and $s_0=z_0/c_0$. Only positive indices occur in the table. Put
~~~math
 \begin{aligned}
 b&=R^{\mathsf T}LR',\qquad
 u_k=(LR')_k-b/2,\qquad v_l=(L^{\mathsf T}R)_l-b/2,\\[2pt]
 \beta&\ge\tfrac14\max_{k,i,l,j}|L_{kl}-L_{il}-L_{kj}+L_{ij}|.
 \end{aligned}
~~~
Then
~~~math
 \mathbb E_{\hat p\otimes\hat p'}L
 \ge\mathbb E_{\hat p}u+\mathbb E_{\hat p'}v
    -\frac\beta2\left(\|\hat p-R\|_1^2+\|\hat p'-R'\|_1^2\right).
~~~
Indeed each difference of probability vectors is half its 1-norm times a difference of distributions. Expanding the product gives the four entries above.

The error can be paid for from the two count divergences. Given count $k$, toss a coin with success probability $k/D$. Starting from $p$, its success probability is $s=z/a$ and the count conditional on success has law $\hat p$. Starting from $Q^0$, the corresponding conditional law is $R$. The chain rule and Pinsker give
~~~math
 \mathcal D(p\Vert Q^0)\ge s\,\mathcal D(\hat p\Vert R)
 \ge \tfrac12s\|\hat p-R\|_1^2.
~~~
The mean of $Q^0$ need not equal $Ds_0$. Since $hz=ha s$, this costs at most $\eta\mathcal D(p\Vert Q^0)$ inside the bracket in (6), for $\eta=D\beta$.

## 4. Reduction to the same interval test

Assume $0<\eta<1$ on both sides. The bracket on the left of (6) is now replaced by
~~~math
 \mathbb E_p(C_k-ku_k)-\mathcal D(p\Vert\mathrm{Bin}(D,s))
                         +\eta\mathcal D(p\Vert Q^0).
~~~
On the right use $lv_l$. Define $\widetilde C_k=C_k-ku_k/(1-\eta)$, and let $\widetilde B(s),\widetilde Q_s$ be the normalizer and distribution using $\widetilde C_k+\lambda_0(k-Ds)$ and the binomial at $s$. The new bracket equals
~~~math
 \begin{aligned}
 &(1-\eta)\big[\ln\widetilde B(s)-\mathcal D(p\Vert\widetilde Q_s)\big]\\[2pt]
 &\quad+\eta\big[\ln B_0-D\lambda_0(s-s_0)+D D_{\rm bin}(s\Vert s_0)\big].
 \end{aligned} \tag{10}
~~~
Expand both divergences and use $\mathbb E_p k=Ds$.

In (7) replace $\ln B(s)$ by the two lines of (10) with the negative divergence removed. Calculate $M_i,N_i$ with $\widetilde Q_s$, and replace $\omega$ by $\omega/(1-\eta)$. The proof of (7) applies because the available divergence has coefficient $1-\eta$. The check requires the new ratio to be below one. On each box $0<s_-\le s\le s_+<1/2$, so Taylor's theorem gives
~~~math
 D_{\rm bin}(s\Vert s_0)\le\frac{(s-s_0)^2}{2s_-(1-s_-)}.
~~~
All of Section 6 of ENTROPY.md now applies, including convexity in $h$ and the three-variable quadratic test.

## 5. Reproduction

Use the same [entropy.json](entropy.json) with $X$ from $(6242,21651)$ and $\rho=0.161730805$. The new calculation concerns the 18 rows with left endpoint in $[0.774400,0.823906)$. All other rows use independent choices. Recompute the tails and all the four-step tests with the new parameters too.

For each score start at 0 and use the successive partial sums of the following list divided by its total.

| Score | Increments before normalization |
| --- | --- |
| Left | 706, 721, 836, 1071, 1392, 1711, 1913, 1649 |
| Right | 0, 1464, 1164, 1160, 1388, 1645, 1743, 1438 |

Use $100\sigma_l=40,55,72,87,87,97,97,97$ in order for $1\le l\le8$, then $100\sigma_l=100$. For each pair the verifier starts at the stationary point of the quadratic part of (9) and takes three Newton steps for its full derivative, clipping at the upper limit in (8) throughout. It rounds down to billionths, checks (8), and evaluates (9). The proof only uses feasibility. The verifier rounds the maximum divided by four up to a grid of spacing $10^{-7}$.

~~~sh
uv run --with python-flint python -u scripts/run_capped.py --gib 1 --floor 10 attacks/auto-S47922-two-sided/verify_coupling.py
~~~

The test covers 47 middle intervals, 334 exterior tests and 82 quadratic forms, with 19 rational pieces for the tails. With $(983,3734)$ for $(b,y_b)$, equation (7) in the [main proof](README.md) gives $c$ at the start of this note. Use Section 6 of that proof for the all-length bound. The finite checks leave the entropy argument and the external planar comparison for review.
