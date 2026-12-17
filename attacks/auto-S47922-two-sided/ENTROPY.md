# Counting the lists at each rectangle

The new estimate in this draft, conditional on the planar comparison S47912, is
~~~math
  c=\frac{4060987751010465853}{467619414973200000000}
     =0.00868438653524\ldots
~~~
per T at fixed error. It uses the same code as [Section 16](README.md#16-matching-between-types). In [AVERAGE.md](AVERAGE.md) the two lists of zero blocks share information at the last rectangle. Here we count their possible **histories**. If many of the chosen left and right blocks touch each other, fewer pairs of lists need to be covered. This works at each rectangle and keeps the step at which each block was chosen.

Only the estimate for the signed sum of swaps changes. This proof uses Sections 1–6 and 10–16 of [the main argument](README.md). Sections 17 and 18 and the other follow-ups can be skipped.

## 1. Setup

In this file logs are **natural** and entropies are in nats. Put $N=600m$. Use $N/25$ left and $N/24$ right copies of $\mathrm{RM}(2,7)$. In a block with $D$ marks, $D=25$ or $24$, retain $n=128-D$ bits. Use the two fixed sets in Section 16 and a uniform bipartite matching of the marks. Equate the bits at the ends of each edge, then remove them. The length is $5072m$ and the dimension is at least $821m$. Every word has a unique lift since the minimum distance before deletion is 32. A zero block means the whole lifted block is zero.

Use Section 14.1 with $X$ given by the circle pair $(493,1710)$. Write $d$ for its transport cost, $q=2^{-\lambda}$ for the weight of a retained one and $g_i$ for the direct saving at step $i$ per retained coordinate, **multiplied** by $\ln 2$. Thus choosing a zero block at step $i$ saves $ng_i$. Set
~~~math
 \rho=0.161730835,\qquad
 T_0=\frac{\ln 2}{600}\,[821-5072(\rho+d)].
~~~
It suffices that the log of the total charge before transport, divided by $N$, be strictly below $T_0$. The charge includes $q^{|w|}$ for a retained word $w$ and the cost of covering the chosen blocks. Indeed a random linear map into this code from $\lfloor5072m\rho\rfloor$ bits costs at most $\exp((5072m\rho-821m)\ln 2)$ in the first moment over nonzero inputs. The remaining transport factor is $\exp(5072m d\ln 2)$. A constant amount of slack per edge absorbs all subexponential factors.

All bounds below apply to each subset of words in a class. The choices of trial lists can depend on that subset. We use the class charge to bound its cardinality times the cost per word. As in Section 14.1, $ng_i\le nd\ln 2$, the information costs are nonnegative, and $\lambda<1$. The charge of a word after transport is therefore at least $2^{-|w|}$. This also tests injectivity and bounds the Bell sector sizes.

## 2. A cover for histories

Give each block a label in $`\{0,1,\ldots,L\}`$. A positive label $i$ means sending its identity wires directly at rectangle $i$. Only zero blocks may have positive labels. Reveal the labels from $L$ down to 1. Write $Y_j$ for the whole prefix at level $j$, recording labels at least $j$ and replacing the rest by 0. The relative increases in semiperimeter are $\alpha_j$ as in Section 14, with $\alpha_0=0$. Put $\delta_j=\alpha_j-\alpha_{j-1}$.

For a class of words choose any probability law on valid labels conditional on a word. For any distribution of the random word $W$ in the class, use the log charge
~~~math
 H(W)+\mathbb E|W|\ln q-\mathbb E\!\sum_{\text{chosen blocks}} ng_i
    +\sum_{j=1}^L\delta_j I(W;Y_j).                                  \tag{1}
~~~
An upper bound uniform over the word distribution suffices for the swap estimate.

**Justification.** Fix the finite code and take the $p$-th tensor power of its swap sum. Split the word sequences into empirical types. For a given type approximate the chosen conditional distribution by conditional types with these row totals. The joint frequencies can be rounded to within $O(1/p)$ on the fixed alphabet, preserving forbidden pairs. Starting with the empty prefix, extend each parent of level $j+1$ by a list of at most
~~~math
 \exp\{p[I(W;Y_j)-I(W;Y_{j+1})]+o(p)\}
~~~
children, with $Y_{L+1}$ constant. To see this, sample the child uniformly in its conditional type given the parent. For any word sequence of the required joint type with the parent, the probability of the desired joint type with the child is the ratio of two multinomial counts. Its log is $-p I(W;Y_j\mid Y_{j+1})+O(\log p)$. An extra polynomial factor gives a list covering every such sequence by the union bound. Assign each sequence to one child and continue.

Now fold from level 1 up to $L$. Section 14.1 charges $\alpha_j$ times the log of the number of children at level $j$ by Hölder's inequality. Summation by parts gives the last term of (1). The charge of the underlying sequences uses the first three terms since their joint type is fixed. There are polynomially many types for this fixed code. Divide by $p$ and let $p$ tend to infinity using multiplicativity and continuity of entropy on the fixed alphabet. The original tensor is unchanged by the assignment, including arbitrary scalar coefficients. Only after this argument do we let $m$ grow.

## 3. Counting the matched words

Let $h=1/(1+t^2)$ be the fraction of matched edges carrying zero bits. Write $ha,hc$ for the fractions of all blocks on each side that are zero blocks, and $hz$ for the fraction of all edges joining two such blocks. Thus among the zero-bit edges the indicators of zero blocks have means $a,c$ and joint success probability $z$. Denote their mutual information by $I(a,c,z)$, and binary entropy by $H_2$.

On the left set $s=z/a$. Record the distribution $p_k$ of the number $k$ of zero right neighbors of a zero left block, counting edges. It has mean $Ds$. At the end of a uniform edge between zero blocks the distribution is $\hat p_k=kp_k/(Ds)$. On the right interchange $a,c$, set $s=z/c$ and use primes on the distributions. Let $P$ be the joint law of these counts on the edges between zero blocks. Write $\mathcal D$ for relative entropy. Use
~~~math
 F_D(u)=\sum_{w\ne0}q^{|w|-b(w)}u^{b(w)},
~~~
where the sum is over one original block and $b(w)$ counts its marked ones.

Partition words by all these statistics, including the two frequency tables of original block words. There are polynomially many classes. For a fixed class, the first two terms of (1), per edge, are bounded up to $o(1)$ by
~~~math
 \begin{aligned}
 &-H_2(h)-hI(a,c,z)-hz\,\mathcal D(P\Vert\hat p\otimes\hat p')\\[2pt]
 &\quad+\sum_{\text{sides}}\left[
 \frac{H_2(ha)+(1-ha)\ln F_D(e^w)}D
 -(1-h)w-\frac{ha}D\mathcal D\big(p\Vert\mathrm{Bin}(D,s)\big)\right].
 \end{aligned} \tag{2}
~~~
In a side sum use $a,c$ in the order appropriate to that side. The real tilt $w$ is arbitrary on each side. On the exterior of the box below we can omit the two count distributions and their divergences.

For the count, first specify the zero blocks and bound the weighted sum over the others by the generating function at $e^w$. A uniform matching respects the bits with probability $1/\binom{N}{Nh}$. Conditional on this event, the contingency table on zero-bit edges costs $\exp(-NhI(a,c,z)+O(\log N))$ by the factorial formula. Given that table, the marks connecting two zero blocks are uniform subsets on each side independently. On the left this is independent binomial sampling per zero block conditioned on the total $Nhz$, and likewise on the right. The conditioning probability is at least $1/(N+1)$ on each side. Finally, the uniform bijection between these two subsets gives the divergence involving $P$ by the same contingency table count. This proves (2) in expectation for the weighted number of words, with the exponential taken. Markov's inequality and the polynomial number of classes give the estimates simultaneously on a set of matchings of probability tending to one. Use the actual number of words as an upper bound on $\exp H(W)$.

The subcode step may be done **after** this choice. In the first moment use the actual number in each class times its per-word charge. After restriction use (1) with the new cardinality and the same bound on the last two terms.

## 4. Prefix entropy

On a zero block choose labels independently with probabilities $p_{ki}$ of label $i>0$, given its count $k$. Put $x_{kj}=\sum_{i\ge j}p_{ki}$ and give the leftover probability to 0. On nonzero blocks always use 0. Write $X_j=ha\mathbb E_p x_{kj}$ and similarly $`X'_j=hc\mathbb E_{p'}x'_{kj}`$. These are the probabilities of being selected by step $j$ at the two endpoints of a uniform edge. Use $\mathcal X_j,\mathcal Y_j$ for the full prefix labels at those endpoints. Their joint cumulative entries with both labels positive are
~~~math
       hz\,\mathbb E_P x_{ki}x'_{lb},\qquad i,b\ge j.
~~~
Here $k,l$ are the two counts on an edge between zero blocks.

The contribution of $H(Y_j)/N$ to (1) is bounded up to $o(1)$ by
~~~math
     \frac{H(\mathcal X_j)}{25}+\frac{H(\mathcal Y_j)}{24}
                         - I(\mathcal X_j;\mathcal Y_j).                \tag{3}
~~~
Indeed count all prefix labelings of the vertices with a prescribed edge table. The expected count over the matching is bounded by the exponential of $N$ times (3), up to a polynomial factor. Multiply the two multinomial counts by the probability of the table in a random bijection. Every block has the same degree on its own side, so the vertex frequencies on that side agree with the endpoint frequencies. Again Markov's inequality works simultaneously for all the polynomially many tables on the original random graph. Intersect this event with the event in Section 3.

For every word of our class the empirical prefix table concentrates at the same table. Its entries are sums of bounded variables with a dependency graph of bounded degree, since disjoint edges use independent coins. Their normalized variances are $O(1/N)$. This uniform concentration also holds for any mixture of the words. Describing the empirical table costs $O(\log N)$ and conditional on it the entropy is bounded by the log count. This proves (3) by continuity, even for a multigraph. The conditional entropy $H(Y_j\mid W)$ is simply the sum of the individual conditional entropies.

### Linear and quadratic terms

The following elementary estimate will be used twice. For a strictly positive reference table $R$ use $V=R/(R_L\otimes R_R)$ entrywise. For a table $B$ write $Z=\mathbb E_{B_L\otimes B_R}V$. Then
~~~math
 -I(B)=-\mathbb E_B\ln V+\ln Z
       -\mathcal D\big(B\Vert V(B_L\otimes B_R)/Z\big).
                                                                        \tag{4}
~~~
Here the multiplication by $V$ is entrywise. In particular $\ln Z\le Z-1$, which equals the bilinear form in the two marginal deviations from $R$ with matrix $V$. For a single label, cross entropy at a fixed reference exceeds entropy by the relative entropy. On merging labels into selected and unselected classes, the latter is at least
~~~math
 D_{\rm bin}(u\Vert v)\ge \frac{(u-v)^2}{2\max(u,v)}
~~~
for their selected probabilities, by the second derivative of negative binary entropy. Merging only reduces relative entropy, by the log-sum inequality.

Use positive reference probabilities $\pi_i,\pi_i'$ for the individual positive labels and $X^0_i=\sum_{b\ge i}\pi_b$, with the primed convention on the right. The reference joint table has positive cumulative entries $`z_*\mu_i\nu_b`$ for the event that both labels are at least $i,b$ respectively. Here $`z_*>0`$ and $\mu,\nu$ are decreasing lists. Fill in row and column zero from the marginals. At each prefix merge the lower labels into 0. The verifier checks positivity.

Expand $\ln V$ in the two sets of indicators of the events that a label is at least $i$ or at least $b$. The coefficients are first and mixed differences. Sum with weights $\delta_j$ over the prefixes, padding by zeros outside each prefix. Call the first differences $U,U'$ and the mixed matrix $J$. Denote the corresponding mixed matrix for $V$ by $\Gamma$. For example, a mixed coefficient at the first visible row and column uses the merged row and column zero as predecessors. Define
~~~math
 \begin{aligned}
 K_0&=\sum_j\delta_j[-\ln V_{00}^{(j)}
    -\ln(1-X^0_j)/25-\ln(1-X^{0\prime}_j)/24],\\[2pt]
 r_i&=\sum_b|J_{ib}|,\quad T=\sum_i r_i,\quad
 G_i=\max\left(0,\sum_b|\Gamma_{ib}|
           -\frac{\delta_i}{D\max(X_i^0,ha_+)}\right),
 \end{aligned}
~~~
where $`a_+`$ is an upper bound for $a$. On the right transpose the matrices and exchange sides.

Use (4) in (3), discarding its last divergence. For $Z-1$ use $2|uv|\le u^2+v^2$ on pairs of cumulative deviations and subtract the binary marginal penalties just derived. This leaves at most $\tfrac12\sum_i G_i(X_i-X_i^0)^2$ on each side. The term in (3) involving both actual endpoints that is still to be accounted for is $`-hz\,\mathbb E_P x_k^{\mathsf T}Jx_l'`$.

## 5. Averaging over the neighbors

Center that last product at $\mu,\nu$ and put
~~~math
 f_{kl}=-(x_k-\mu)^{\mathsf T}J(x_l'-\nu).
~~~
Using the edge divergence in (2) gives
~~~math
 \begin{aligned}
 \mathbb E_P f-\mathcal D(P\Vert\hat p\otimes\hat p')
 &\le\ln\mathbb E_{\hat p\otimes\hat p'}e^f\\[2pt]
 &\le \mathbb E_{\hat p\otimes\hat p'}(f+e^T f^2/2).
 \end{aligned}
~~~
The first line follows by tilting the product law by $e^f$ and dropping a divergence. The second uses $|f|\le T$. Bound the first moment by half the row and column sums of $|J|$ times squared deviations of the means. For the second, Cauchy–Schwarz gives $f^2\le T\sum_{ib}|J_{ib}|(x_{ki}-\mu_i)^2(x'_{lb}-\nu_b)^2$. Bound each product by the mean of the two fourth powers.

On the left collect the following charge for one zero block with $k$ zero neighbors.
~~~math
 \begin{aligned}
 C_k={}&\sum_i p_{ki}\left[\alpha_i\ln(p_{ki}/\pi_i)-ng_i\right]\\[2pt]
 &+\sum_i\left[\delta_i(1-x_{ki})\ln(1-x_{ki})
           +x_{ki}\{\delta_i\ln(1-X_i^0)-DU_i\}\right]\\[2pt]
 &+k\left[(\mu/2-x_k)^{\mathsf T}J\nu+
                \frac{Te^T}{4}\sum_i r_i(x_{ki}-\mu_i)^4\right].
 \end{aligned}                                                         \tag{5}
~~~
Indeed $\sum_{j\le i}\delta_j=\alpha_i$. This explains the coefficient of the individual positive probabilities when subtracting the conditional prefix entropies. The factor $k$ comes from $`hz\hat p_k=ha\,kp_k/D`$. For the right use $\nu,\mu$ in reverse roles and transpose $J$.

In (2) remove the divergences involving $P,p,p'$. Add $K_0$ and for each side add
~~~math
 \begin{aligned}
 &\frac{ha}D\left[\mathbb E_p C_k-\mathcal D(p\Vert\mathrm{Bin}(D,s))\right]\\[2pt]
 &\quad+\frac12\sum_i\big[
    G_i(ha\mathbb E_p x_{ki}-X_i^0)^2+
    hz\,r_i(\mathbb E_{\hat p}x_{ki}-\mu_i)^2\big].
 \end{aligned}                                                         \tag{6}
~~~
The resulting expression bounds (1) per edge up to $o(1)$. The binary information term $-hI(a,c,z)$ remains in (2).

### Removing the degree distributions

For any real $\lambda_0$ set
~~~math
 \begin{aligned}
 B(s)&=\sum_k \Pr[\mathrm{Bin}(D,s)=k]\exp[C_k+\lambda_0(k-Ds)],\\[2pt]
 M_i(s)&=\mathbb E_{Q_s}x_{ki},\\[2pt]
 N_i(s)&=x_{Di}-\mu_i+\mathbb E_{Q_s}[k(x_{ki}-x_{Di})]/(Ds),
 \end{aligned}
~~~
where $Q_s$ normalizes the summands in $B(s)$. The first bracket in (6) equals $\ln B(s)-\mathcal D(p\Vert Q_s)$ since the mean under $p$ is $Ds$. For $s\ge s_->0$, put
~~~math
 \omega=\frac14\sum_i\left[
   Dh a_+G_i\,\operatorname{range}_k(x_{ki})^2+
   \frac{r_i}{Ds_-}\operatorname{range}_k(k(x_{ki}-x_{Di}))^2\right].
~~~
When $\omega<1$, (6) is at most
~~~math
 \frac{ha}D\ln B(s)+
 \frac{1}{2(1-\omega)}\sum_i\big[
       G_i(haM_i(s)-X_i^0)^2+hz\,r_iN_i(s)^2\big].                      \tag{7}
~~~
To see this, write each deviation in (6) as its displayed replacement plus a difference of means. When $\omega=0$, use the bound directly. For the edge deviation use the known mean $Ds$ under $p$ to subtract $x_{Di}$ inside the expectation. Pinsker's inequality bounds each difference by its range times $\sqrt{\mathcal D(p\Vert Q_s)/2}$. This inequality also follows by grouping positive and negative deviations and using the binary second derivative bound $H_2''\le-4$. Apply $(u+v)^2\le u^2/(1-\omega)+v^2/\omega$. The latter terms are paid for by $`ha\,\mathcal D(p\Vert Q_s)/D`$.

## 6. The interval certificate

[entropy.json](entropy.json) covers $0.674\le t\le0.86$. Each row starts with $10^6$ times its upper endpoint. Its lower endpoint is the previous upper endpoint, starting at $0.674$. The check is strict on the closed intervals. Outside this range use Section 16 with the directions and tilts in [verify_returns.py](verify_returns.py), replacing the last low row by $(65500,13,30,4,20000)$ and stopping at $0.674$.

Rows of mode 0 use a four-step cover from Section 14 with $\alpha=(3,6,9,17)/56$. Mode 1 uses eight steps, $\alpha_i=13i/320$, in a box around $a_0,c_0,z_0$. Write $s_0=z_0/a_0$ for the left and use $z_0/c_0$ for the right. On each side the box requires
~~~math
 |a-a_0|\le 0.054,\qquad s_0-0.064\le s\le s_0+0.096.
~~~

### Complement of the box

Apply the four-step cover to any one violated inequality. For a bound $\ell(a-\tau)\ge0$ we can add $h\ell(a-\tau)$ to (2). For an inequality $v(s-\tau)\ge0$, the zero count tests have already passed. Thus
~~~math
 -I(a,c,z)\le -a_- D_{\rm bin}(s\Vert c)
 \le a_-\left[-v\tau+\ln R-1+\frac{1+c(e^v-1)}R\right]
~~~
for any $R>0$, by conditioning, the exponential tilt and the tangent of the log. Here $a_-=a_0-0.054$. This gives a linear term on the opposite side. After collecting all tilts, a term $h\ell a$ on one side changes the block contribution to
~~~math
 \frac1D\ln\big(Ae^{D\ell}+BF_D(e^w)\big)-(1-h)w,
~~~
where $A,B$ are the Section 14 charges. This uses the binary entropy variational formula, maximizing over the zero fraction $ha$. Include the constant parts of the tilts. For mode 0 take no tilts on the counts and drop $-hI$. In both cases the result is convex in $h$, so both endpoints suffice.

### Inside the box

Use (2) with the three degree and edge divergences removed, adding (7) for each side and $K_0$ once. Fix $G_i,\omega$ using the **larger** endpoint of the $h$ interval throughout. In (2) choose $w=w_0+0.9(a-a_0)$ on each side. For fixed $a,c,z$ the bound is convex in $h$. Indeed the only nonlinear terms are positive multiples of squares of affine functions and
~~~math
             H_2(ha)/25+H_2(hc)/24-H_2(h).
~~~
The latter is convex since $a/(1-ha)$ and $c/(1-hc)$ are at most $1/(1-h)$. It suffices to test both endpoints before dividing by $h$.

At either endpoint subtract $T_0$ and divide by $h$. The verifier gives a quadratic upper bound in $A=a-a_0$, $C=c-c_0$, $Z=z-z_0$ as follows.

* In $H_2(ha)$ use the second derivative at $`ha_+`$ as an upper bound since $`ha_+<1/2`$. For the log generating function $\ln F_D(e^w)$ bound its second derivative by 8 on the whole tilt interval. This is the variance of the marked weight. In the quadratic remainder use $1-ha\le1-ha_-$.
* Apply (4) to $-I(a,c,z)$ at the binary reference $a_0,c_0,z_0$. Now the normalization is $P_0=1+\gamma AC$, with $\gamma=(z_0-a_0c_0)/(a_0c_0(1-a_0)(1-c_0))$. Use $\ln P_0\le\gamma AC$. Keep the binary penalty for the event that both ends are zero blocks. If $b$ bounds both $z$ and $z_0ac/(a_0c_0P_0)$ above and $p$ bounds $P_0$ above, subtract at least
~~~math
  \frac{[Z-(z_0/a_0)A-(z_0/c_0)C+(\gamma z-z_0/(a_0c_0))AC]^2}{2bp^2}.
~~~
Use $(u+v)^2\ge0.83u^2-(1/0.17-1)v^2$ with $v$ the term in $AC$, and $A^2 C^2\le 0.054^2(A^2+C^2)/2$.
* Expand $\ln B(s)$ around $s_0$ with an upper bound on the second derivative. Multiply by $a$ and use $a(s-s_0)=Z-s_0 A$. In the quadratic remainder use the endpoint of $`[a_-,a_+]`$ giving the larger coefficient.
* Bound the squares of the secant slopes of $M_i$ and $N_i$ from $s_0$, including a factor $s$ in the latter squared slope. In $haM_i(s)-X_i^0$ separate the term $ha(M_i(s)-M_i(s_0))$. In $N_i(s)$ separate $N_i(s)-N_i(s_0)$. Use $(u+v)^2\le(1+\epsilon)u^2+(1+1/\epsilon)v^2$ with the separated term as $v$ and with $\epsilon=0.57$ and $6$, respectively.

The second derivative and secant bounds are polynomial ratio bounds. The exponential factor $\exp(-D\lambda_0 s)$ in $B$ contributes only a linear term to its log and cancels from $Q_s$. The numerator in $N_i$ containing $k$ has zero constant term before division by $s$. After subtracting the values at $s_0$, division by $s-s_0$ is exact. On each interval the largest ratio of corresponding Bernstein coefficients bounds the function since every denominator coefficient is positive. The verifier checks these signs and eliminates $Z,C,A$ by completing squares. The remaining constant is strictly negative.

## 7. Replication

Run from the repository root with Python and python-flint.
~~~sh
uv run --with python-flint python -u scripts/run_capped.py --gib 1 --floor 10 attacks/auto-S47922-two-sided/verify_entropy.py
~~~

The direction lists give integer pairs as in Section 14, first for the initial rectangle and then for each step. Other parameters below are integers in billionths.

* A four-step test stores the directions, the two values of $w$ followed by any count tilt parameters, and the two lists of selection probabilities. Count tests store $|\ell|$ for a zero fraction, or $|v|,\ln R$ for a neighbor fraction. The sign is negative for a lower violation and positive for an upper violation.
* A mode 1 row stores the central calculation followed by eight four-step tests. Their order is left then right, lower then upper within each side, and zero fraction then neighbor fraction for each sign. The central calculation stores directions, $(a_0,c_0,z_0,h_0)$ and one record per side. Set $`z_*=h_0z_0`$. The left record consists of $\pi,\mu,\lambda_0,w_0$, and the right uses $\pi',\nu$ and its own two tilts.
* For reproducibility the function **posterior** specifies $p_{ki}$. It starts with value $v_0=0$. At step $i$ compute
~~~math
  b_i=ng_i+\alpha_i\ln\pi_i+
       \sum_{j\le i}[DU_j-\delta_j\ln(1-X^0_j)+k(J\nu)_j].
~~~
Take $v_i=\alpha_i\ln(e^{v_{i-1}/\alpha_i}+e^{b_i/\alpha_i})$. In descending order choose step $i$ with conditional probability $\exp((b_i-v_i)/\alpha_i)$ if no later step was chosen. This is just a choice of probabilities. The proof needs no optimality claim.

The verification uses 256-bit ball arithmetic for the middle interval and rational inequalities for the tails. There are 47 middle intervals, 334 exterior tests and 82 quadratic forms. The tails take 17 pieces. The calculation checks the numerical inequalities, leaving the entropy reduction and the external comparison to be reviewed separately.

With the circle pair $(407,1546)$ for $(b,y_b)$, (7) in the main argument gives the fraction at the start. The fidelity step of Section 6 then gives
~~~math
   \chi_\delta(T^{\otimes n})\ge (1-\delta^2)2^{cn}
~~~
for every positive integer $n$ and every $0\le\delta<1$, conditional on S47912. In particular the exponent $0.00868438653$ works without the prefactor for sufficiently large $n$ at fixed error below one.
