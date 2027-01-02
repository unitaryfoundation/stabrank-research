# Choosing both sets of zero blocks together

For a fixed error below one this gives a lower exponent per T of
~~~math
 c=\frac{3262437233994228721}{375678374673900000000}
       =0.00868412305293356\ldots .
~~~
We use the planar comparison S47912 from *Arithmetic tensor geometry*. The rest of the proof starts from [Sections 1–6 and 14–18](README.md).

Selecting a zero block on the left tells us that its 25 partners are zero positions on the right. The converse holds for a selected right block. Previously we chose a list of left blocks, chose a list on the right, then estimated how many zero positions came back to the left. Here we cover each word by a **pair** of lists. The two lists can depend on each other. For example, if two right blocks have the same number of known zeros, we can prefer the one that gives more useful information to the left. We pay for this preference explicitly.

We return to the uniform matching of Section 16. The improvement here is independent of the biased matching in [MATCHING.md](MATCHING.md).

## 1. A bound for pairs of lists

Fix the matching and all rectangle directions. Use the four steps of [TILTS.md](TILTS.md), with relative widths $(3,6,9,17)/56$. Write $\alpha=17/56$ and use base-two logarithms unless marked $\ln$. Write $A_j,B_j,g_j$ for the zero charge, nonzero charge and direct saving in (17). Denote binary relative entropy in bits by $D_2$.

A pair $i=(S,U)$ lists left and right blocks to be sent directly at step four. It is valid for a word if all the listed blocks are zero. Its charge $C_i$ on that word is the product of these factors.

* For each listed block of length $n$ take $2^{-g_4(n)}$.
* On each unlisted right block take $A_3$ or $B_3$ at length 104, with probabilities indexed by the number of edges from $S$.
* On each unlisted left block use all four steps at length 103, with probabilities indexed by the number of edges from $U$.

For a fixed pair these counts are known. The left blocks still have one selection at step four. Fold that selection first, holding the pair fixed. Then fold the pairs at the same rectangle as in Section 14.1. The common charge $q^{|w|}$ on the retained coordinates is kept separately.

Let $Q$ be a distribution on pairs independent of the word. Suppose its nonzero masses are at least $2^{-O(m)}$. Let $K$ be **any** distribution supported on valid pairs with positive $Q$ mass. It may depend on the word. In the weighted sum we may use, up to a polynomial factor, the charge
~~~math
    2^{\mathbb E_K[\log_2 C_i+\alpha\log_2(K_i/Q_i)]}.                 \tag{1}
~~~

**Proof.** For each word group the valid pairs by their charge. The number of charges is polynomial in $m$ since there are finitely many block types. A group of charge $C$ and mass $q_C$ can be hit by $O(m/q_C)$ independent samples from $Q$. To do this for all words at once, let each word choose the group minimizing $Cq_C^{-\alpha}$. Bin its mass between consecutive powers of two. There are $O(m)$ bins. In a bin with mass at least $b$ and at most $2b$, take $\lceil Dm/b\rceil$ samples with $D$ a sufficiently large constant. A union bound works since there are at most exponentially many words. Assign each word to a single hit. The fold over these samples costs a factor at most $\lceil Dm/b\rceil^\alpha$. Folding the bins costs a polynomial factor.

Put $Z=\sum_{\rm valid} Q_i C_i^{-1/\alpha}$. One charge group contributes at least $Z/\mathrm{poly}(m)$, so this cover costs at most $\mathrm{poly}(m)Z^{-\alpha}$ per word. Jensen's inequality applied under $K$ to $Q_i C_i^{-1/\alpha}/K_i$ gives (1). This proof applies to every subset of words, in particular after selecting a subcode.

All actual charges $C_i$ are at least $2^{-d\cdot5072m}$ by Section 14.1. The relative entropy in (1) is nonnegative. Hence the trace and injectivity tests there still apply. In those tests use (1) before inserting any counting multipliers below.

## 2. The choices for a fixed word

There are $24m$ left blocks with 25 marks each and $25m$ right blocks with 24 marks each. Set $N=600m$. Fix the number $j$ of marked ones on each side and the number $a$ of zero left blocks. Put
~~~math
 T_0=N-j,\qquad t=\sqrt{j/T_0},\qquad
 l\le z=\frac{25a}{T_0}\le u,\qquad z_c=(l+u)/2 .
~~~
The new estimate uses $0<l<u<1$ and $0.689\le t\le0.86$. Outside these ranges or when a row calls for the previous estimate we use the specified tests in Section 6 below.

The prior $Q$ selects each left block independently with probability $p_L$. It then selects each right block independently with probability $P_s$, where $s$ counts edges from selected left blocks. Here $P_s$ is the fourth entry of right profile $s$.

For $K$, select each **zero** left block with probability $\theta$ independently. Other left blocks are never selected. On each zero right block let $k$ count all edges from zero left blocks. Of these, $s$ come from selected left blocks. Select this right block with probability $\beta_{ks}$ independently given the first list. Other right blocks are never selected. Only $K$ uses the extra information $k$.

We use matchings for which at most $\lceil\log m\rceil$ vertices have a radius-two neighborhood that is not a tree. A uniform matching has this property with probability tending to one. Indeed the expected counts of double edges and four-cycles are bounded by a constant, by specifying their two or four pairs of marks before matching. Each affects only a bounded number of neighborhoods. We discard the other matchings **before** taking the first moment. When bounding it we replace all exceptional neighborhoods of a retained matching by the tree formulas at polynomial cost, then drop the restriction on the matching. Every local charge and entropy contribution has bounded logarithm on the fixed finite list of parameters and allowed choices. The probability of a discarded matching need not be small conditional on a word pair.

### Right blocks

Write $w_{ks}=\Pr[\mathrm{Bin}(k,\theta)=s]$. On a right block with distinct neighbors this is the actual law of $s$. Choose signed numbers $m_0,m_1$ and define
~~~math
 \eta_{ks}=m_0\frac{k-s}{1-\theta}+m_1(24-k).
~~~
For a zero right block with the first three steps priced at $A_3^R(s)$, choose rational numbers
~~~math
 \begin{aligned}
 &0<C_s\le(1-P_s)A_3^R(s)^{-1/\alpha},\\[2pt]
 &0\le D_{ks}\le P_s\,2^{(g_4(104)-\eta_{ks})/\alpha},\qquad
 \beta_{ks}=\frac{D_{ks}}{C_s+D_{ks}} .
 \end{aligned}
~~~
For $\beta=\beta_{ks}$ its contribution in the logarithm in (1), **plus** $\beta\eta_{ks}$, is at most
~~~math
 (1-\beta)\log_2 A_3^R(s)-\beta(g_4(104)-\eta_{ks})
       +\alpha D_2(\beta\Vert P_s)
 \ \le\ -\alpha\log_2(C_s+D_{ks}).
~~~
The inequality follows by substituting the ratio, with the zero terms interpreted by continuity. For nonzero blocks the factor is $B_4^R(s)$. Average the logarithms over $s$ to obtain the two factors
~~~math
 M_k=\prod_s(C_s+D_{ks})^{-\alpha w_{ks}},\qquad
 N_k=\prod_s B_4^R(s)^{w_{ks}}.                                         \tag{2}
~~~
We will subtract the extra term exactly.

### Left blocks

Consider an edge ending on a zero right block. Conditional on its left endpoint being unselected, the probabilities of a selection coming back over this edge are
~~~math
 \begin{aligned}
 b_k^0&=\mathbb E_{s\sim\mathrm{Bin}(k-1,\theta)}\beta_{ks}
         &&\text{for a zero left block, } k>0,\\[2pt]
 b_k^1&=\mathbb E_{s\sim\mathrm{Bin}(k,\theta)}\beta_{ks}
         &&\text{for a nonzero left block}.
 \end{aligned}
~~~
Set $b_0^0=0$. A nonzero right block never sends a selection back. In a tree neighborhood the trials on the different edges of one left block are independent after conditioning on that block being unselected. They use disjoint sets of other left vertices and different right coins. No independence between distinct left blocks is required in (1).

Let $h$ count returning selections. Jensen's inequality bounds the geometric means on a zero or nonzero left block by the expectations over $h$ of
~~~math
 \begin{aligned}
 Z_h&=2^{-\theta g_4(103)+\alpha D_2(\theta\Vert p_L)-r}
                A_4^L(h)^{1-\theta},\\[2pt]
 B_h&=(1-p_L)^{-\alpha}B_4^L(h).
 \end{aligned}                                                           \tag{3}
~~~
Here we inserted $2^{-r}$ per zero left block for counting. It will cancel a factor on the right. We require $Z_h$ nonincreasing and $B_h$ nondecreasing, checked on the rounded charges.

## 3. Averaging the return positions

Fix both words and condition on compatibility of the matching. The partners of the marks in zero left blocks form a uniform subset of size $25a$ among the $T_0$ right zero marks. Reveal this subset. This fixes $k$ for every right block. The remaining assignments to the two classes of left zero marks are independent uniform permutations. The mean return probabilities in the two classes are
~~~math
 p_0=\frac{\sum_{\rm zero\ right} k b_k^0}{25a},\qquad
 p_1=\frac{\sum_{\rm zero\ right}(24-k)b_k^1}{T_0-25a}.                    \tag{4}
~~~
The identity $k b_k^0=\sum_s w_{ks}(k-s)\beta_{ks}/(1-\theta)$ shows that the total extra term in (2) in bits is exactly $m_0(25a)p_0+m_1(T_0-25a)p_1$.

For each class, the expected product of the left factors over the permutation is at most the product of their expectations. Here is an elementary argument. A factor is a symmetric function of the assigned probabilities. All factors in a class are monotone in the same direction, by coupling the trials in (3). Sort the available list. Given the ordered indices of a uniform subset for the first block, its factor is monotone in those indices. The average product over the remaining blocks is monotone in the opposite direction, since increasing the chosen indices decreases the sorted complementary list. The ordered indices can be generated as increasing functions of independent uniforms. For a subset of size $s$ from $n$ indices, sample the maximum from the distribution with CDF $\binom{i}{s}/\binom{n}{s}$ at $i$, then recurse below it. The quantile is increasing in $n$. Two oppositely monotone functions of independent uniforms have nonpositive covariance, by conditioning one coordinate at a time and using the one-variable covariance inequality. This bounds the product by the mean of the first factor times the mean product on the remaining blocks. Iterate.

Within each block we may now sample positions with replacement at bounded total cost. For a block taking $s\le25$ positions from $n$, conditioning on distinct draws costs at most $\prod_{i=0}^{s-1}(1-i/n)^{-1}$. Its log is $O(s^2/n)$ for large $n$, and $\sum s=n$ in each class. This proves the claim even after multiplying over blocks. Independent draws give binomial counts of returns with means per trial $p_0,p_1$.

## 4. Counting polynomials

Write $b$ for the marked weight of a block word $w$, $q=2^{-\lambda}$ and $v>0$ for the scale in Section 16. For any fixed values of (4), put
~~~math
 \begin{aligned}
 F_0(p_0)&=\mathbb E_{\mathrm{Bin}(25,p_0)} Z_h,\\[2pt]
 F_1(t,p_1)&=\sum_{w\ne0}q^{|w|-b}(vt)^b\mathbb E_{\mathrm{Bin}(25-b,p_1)}B_h,\\[2pt]
 L(t,p)&=F_0(p_0)+F_1(t,p_1).
 \end{aligned}                                                           \tag{5}
~~~
The left word sum is over the same marked code as in Section 16, without the $2^{-29}$ normalization. Here $p=(p_0,p_1)$.

Replace the uniform subset in Section 3 by independent trials with probability $z_c$. By the binomial bound in [TILTS.md, Section 2](TILTS.md#2-first-designation), the cost is at most a polynomial times $2^{\epsilon T_0}$ for
~~~math
 \epsilon=\frac{14427}{10000}\frac{(u-l)^2}{8\min(l(1-l),u(1-u))}.
~~~
We first keep only samples of total size $25a$. Fix anchors $y_0,y_1$ for (4). Associate to a right block word and its subset count $k$ the weight
~~~math
 \begin{aligned}
 R_{w,k}={}&q^{|w|-b}(t/v)^b\,\Pr[\mathrm{Bin}(24-b,z_c)=k]\\[2pt]
           &{}\cdot2^{rk/25+\epsilon(24-b)-m_0ky_0-m_1(24-b-k)y_1}
             \begin{cases}M_k&w=0,\\[2pt] N_k&w\ne0.\end{cases}\\[2pt]
 R(t)={}&\sum_{w,k}R_{w,k}.
 \end{aligned}                                                            \tag{6}
~~~
The factors $2^{rk/25}$ cancel the $2^{-r}$ in (3). The two terms involving $y_i$ pay for part of the extra term in (2). We bound the residual next.

## 5. Controlling both means

For the row's reference point $t_c$ set
~~~math
 \begin{aligned}
 (C_0',C_1')&=\frac{24}{1+t_c^2}(z_c,1-z_c),\\[2pt]
 (h_0 C_0', h_1 C_1')&=\frac{24}{1+t^2}(z,1-z),\qquad
 \gamma_i=(\ln 2)m_i C_i'.
 \end{aligned}
~~~
Use the probability law $R_{w,k}/R(t)$. Define a pair of statistics $H$ equal to $(kb_k^0/C_0',(24-k)b_k^1/C_1')$ on a zero right word and $(0,0)$ otherwise. Since $25m h_0 C_0'=25a$ and $25m h_1 C_1'=T_0-25a$, their empirical means are $h_i p_i$ on the constrained sum. The residual multiplier is
~~~math
    \exp\left(-25m\sum_i\gamma_i h_i(p_i-y_i)\right).
~~~
Split the sum into the polynomially many types of right words and counts $k$. In each type (4) is fixed. We can sum the left contributions independently using (5), dropping restrictions on their counts after recording the powers of $t$. Bound the weight of the right type by $R(t)^{25m}$ times the probability of the specified empirical means in $25m$ independent draws. This retains the cost of atypical returns even after dropping the other restrictions.

Let $\mu_i=\mathbb E H_i$, $\Delta_i=h_i p_i-\mu_i$ and choose $0<l_i\le h_i\le u_i$. Use $(c_0,c_1)=(1,2)$, $(w_0,w_1)=(0.34,0.66)$ and set
~~~math
   V_i=\frac{\mathbb E[\exp(c_i u_i H_i)-1-c_i u_i H_i]}{u_i^2},
   \qquad \kappa_i=w_i(c_i-V_i).
~~~
For any $\Delta_i\le u_i$ the logarithm of the centered exponential moment at $c_i\Delta_i$ is at most $\Delta_i^2 V_i$. Indeed $\ln x\le x-1$, and $`(e^v-1-v)/v^2=\int_0^1(1-s)e^{sv}\,ds`$ is increasing, while $H_i\ge0$. Apply the exponential bound on the event of the specified mean separately for each coordinate. The smaller bound is at most the weighted geometric mean. This gives at most
~~~math
                 \exp\left(-25m\sum_i\kappa_i\Delta_i^2\right).             \tag{7}
~~~
In particular we never assume that the two coordinates are independent.

Write $`L_*=L(t,y)`$, $x_i=p_i-y_i$, and $`f_i=(24/25)F'_i(y_i)/L_*`$, differentiating in the probability argument. Choose $B_i'\ge0$ such that
~~~math
 \frac{24}{25L_*}\big(F_i(p_i)-F_i(y_i)-F_i'(y_i)x_i\big)
                  \le B_i' x_i^2 \qquad (0\le p_i\le1).
~~~
After division by $x_i^2$ the polynomial has degree at most 23. The largest Bernstein coefficient bounds it from above on the entire unit interval. By $\ln x\le x-1$, the log of $`(L(t,p)/L_*)^{24/25}`$ is at most $\sum_i(f_i x_i+B_i' x_i^2)$.

Take $D_i'\ge |h_i y_i-\mu_i|$ and $E_i\ge|f_i-\gamma_i h_i|$. Adding the log residual and (7) gives a sum of quadratics. For fixed $h_i$ and $d_i=h_i y_i-\mu_i$ the summand is
~~~math
       (f_i-\gamma_i h_i)x_i+B_i' x_i^2-\kappa_i(h_i x_i+d_i)^2.
~~~
Complete the square first, then bound the numerator and denominator. If $\kappa_i l_i^2>B_i'$ for both coordinates, the sum is at most
~~~math
 \Lambda=\sum_i
 \frac{E_i^2/4+\kappa_i u_iD_i'E_i+\kappa_i B_i'(D_i')^2}
      {\kappa_i l_i^2-B_i'} .
~~~
The two coefficient bounds from Section 16 now give the sufficient test
~~~math
    \frac{L_*^{24}R(t)^{25}e^{25\Lambda}}{(1+t^2)^{600}}
                       < 2^{821-5072(\rho+d)}.                             \tag{8}
~~~
Here $821=49\cdot29-600$ restores both word normalizations and accounts for all matching equations. Uniform strict slack absorbs the polynomial factors. The first moment and trace argument of Sections 10 and 14 give a suitable subcode, and Sections 1–6 give the rank bound.

## 6. Reproducing the estimate

Take $\rho=0.161730885$. In the circle parametrization of Section 14 use $(1142,3961)$ for $X$ and $(253,961)$ for $(b,y_b)$. Then $((1-b)\rho/2-2(1-X\cdot(b,y_b)))/(3(1+b))$ gives the fraction at the start.

Run [verify_average.py](verify_average.py) from the repository root with

~~~sh
python3 -u scripts/run_capped.py --gib 1 --floor 10 attacks/auto-S47922-two-sided/verify_average.py
~~~

* On the two tails use Section 16 with the lists in `verify_returns.py` and the new $X$. Replace the last low row by $(65500,13,30,4,20000)$ and $(67400,193,441,4,20000)$.
* For the middle range, [average.json](average.json) consists of bands $[1000l,1000u,\mathrm{rows}]$. Each row is $[10^5 t_{\rm left},\mathrm{mode},10^5t_c,\mathrm{data}]$. The next row or $0.86$ gives its upper endpoint. Modes 0 and 1 use [TILTS.md](TILTS.md) with the same data format there after the left endpoint. Their reference point field is unused.
* Mode 2 uses (8). The fields are five direction pairs for $U,C_1,\ldots,C_4$, then $1000\theta,10^6v,10^6p_L,10^6r$, right profile, left profile, $10^7(m_0,m_1)$ and $10^6(y_0,y_1)$. A profile lists the four selection probabilities in millionths in order of the number of incoming selections, starting at zero. Repeat the final row as needed.

The verifier uses rational lower bounds for $C_s,D_{ks}$ and uses their actual ratio. In (5) it rounds up the monotone arrays and the nonnegative weights of the block words. Any additional rounding of the value at the anchor is an additive constant independent of the two probabilities, so the derivatives and remainders still apply. In (6) it rounds up the zero weights separately by $k$ and the nonzero weights by $b$. Use these enlarged masses throughout (7) with the same statistics, treating all nonzero masses as having statistic zero. The bounds on logarithms follow by rounding down after normalization and each squaring. The checks of powers, radicals and interval endpoints reduce to integer inequalities. Floating point only proposes starting values and prints the exponent.

There are 31 bands, 302 middle rows including 183 joint rows, and 516 middle tests before subdivision. Including the tails the arithmetic uses 833 interval pieces. This verifies the inequalities in the certificate. It leaves the asymptotic argument and S47912 open to review.

For every $n\ge1$, every nonzero $n$-qubit vector $v$ and $0\le\delta<1$, the resulting bounds under S47912 are
~~~math
 \chi(v)\ge 2^{cn}\frac{|\langle T^{\otimes n},v\rangle|^2}{\|v\|_2^2},
 \qquad
 \chi_\delta(T^{\otimes n})\ge (1-\delta^2)2^{cn}.
~~~
For any fixed such $\delta$, rounding the exponent down to $0.00868412305$ absorbs the prefactor for all sufficiently large $n$.
