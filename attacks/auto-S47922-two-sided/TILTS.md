# Using the exact number of marked positions

This extends [Sections 17–18](README.md#17-using-the-neighbors-of-selected-blocks). We keep the same matched binary code. Two changes let us charge less for finding its zero blocks.

1. In the central bands, use **every** mark of the selected left blocks. Replace the random subset of right positions by independent trials at the middle of the band. The cost of this replacement is quadratic in the band width.
2. If there are too few positions to return to the left, try a shorter list. A separate estimate covers each shortfall.

We also use four steps in the nested covers. The resulting fixed-error exponent is
~~~math
 c=\frac{626339482034589597961}{72127233632220000000000}
   =0.00868381401161623\ldots .
~~~
The only external assumption is the same planar comparison S47912 as before.

## 1. Notation and choices

Keep $24m$ left blocks, $25m$ right blocks, $N=600m$ matched pairs of marks and $k=5072m$ retained bits. There are 25 marks per left block and 24 per right block. Write $j$ for the number of marked ones on each side, $T_0=N-j$ and $t=\sqrt{j/T_0}$. Outside $0.689\le t\le0.86$ use Section 16 with the new outer direction. In the middle $T_0$ is linear in $m$. For $a$ zero left blocks fix the band
~~~math
           l\le z=25a/T_0\le u_0 .
~~~
All choices below are for fixed $a,j$, so this splitting costs at most a polynomial factor.

Choose four steps as in Section 14.1, with
~~~math
 (\alpha_1,\alpha_2,\alpha_3,\alpha_4)=(3,6,9,17)/56,\qquad
 \ell_i=(\alpha_i-\alpha_{i-1})W_u/W_{C_i},\qquad \alpha_0=0.
~~~
Here $u$ is the inner direction, different from $u_0$. Write $\alpha=\alpha_4$, $q=2^{-\lambda}$, $g_i(n)$ for the step savings and $d$ for the total transport term. Use the cover of Section 17.1 to select $h=\lceil\theta a\rceil$ zero left blocks $S$, $0<\theta<1$. Its assignment uses only the left zero set. For the first selection probability $p\in(0,1)$ define
~~~math
 \begin{aligned}
 F(A)&= A^{1-\theta}2^{-\theta g_4(103)}
   \left[\left(\frac{\theta}{p}\right)^\theta
   \left(\frac{1-\theta}{1-p}\right)^{1-\theta}\right]^\alpha,\\[2pt]
 B_*&=(1-p)^{-\alpha}.
 \end{aligned} \tag{1}
~~~
These are (20) without the other left cover. The argument works with a second cover at the **same** outer step, on the blocks outside $S$. In every group all the step-four folds have the same relative power $1/(1+\alpha)$. A fold over $D$ choices charges at most $D^\alpha$ times the sum of the group weights, independently of the inner choices. Thus we can fold the remaining left choices, then the right choices, then $S$. Splitting by the counts of the finitely many block types and the case below costs only polynomial factors.

## 2. First designation

Given $S$, designate the partners of its first $J$ marks in a fixed order. Use one of two rules.

* **Mode 0.** Take $e=l\theta$ and $J=\lfloor eT_0\rfloor$ as in Section 17. Use a parameter $r\ge0$ and put $\sigma=ru_0$, $\tau=\epsilon=0$.
* **Mode 1.** Take $J=25h$. Write $z_0=l\theta$, $z_1=u_0\theta$, requiring $0<z_0<z_1<1$. Take $e=(z_0+z_1)/2$. Allow real $r$ of either sign. Put
~~~math
 \sigma=0,\qquad \tau=\frac{r}{25\theta},\qquad
 \epsilon=\frac{14427}{10000}
 \frac{(z_1-z_0)^2}{8\min(z_0(1-z_0),z_1(1-z_1))}.
~~~

For fixed words conditional on equality of the marks, the designation is a uniform $J$-subset of the $T_0$ right zero marks. In the **counting estimate** use independent choices of probability $e$ with the following multiplier, writing $D$ for the number of designated positions in the independent sample:
~~~math
                 2^{-ra+\sigma T_0/25+\tau D+\epsilon T_0}.              \tag{2}
~~~
This upper bounds the conditional expectation of any nonnegative summand up to a polynomial factor. To see this, first keep only samples with $D=J$. In mode 0 the probability is inverse polynomial and $-ra+\sigma T_0/25\ge0$. In mode 1, $-ra+\tau J=O(1)$ with a two-sided bound. The binomial type bound gives
~~~math
  \Pr[D=J]\ge (T_0+1)^{-1}2^{-T_0 D_2(J/T_0\Vert e)},
~~~
where $D_2(b\Vert e)=b\log_2(b/e)+(1-b)\log_2((1-b)/(1-e))$. Now $J/T_0=\theta z+O(1/T_0)$. The derivative of $D_2$ is bounded on a fixed neighborhood of this interior band. Its value and first derivative at $e$ vanish, and its second derivative in $b$ is $1/((\ln 2)b(1-b))$. Thus
~~~math
               D_2(J/T_0\Vert e)\le\epsilon+O(1/T_0).
~~~
This proves the comparison on $D=J$. The other terms can be added by nonnegativity once the factors have been written block by block.

## 3. Right selection and return levels

A right block has type $s$ if $s$ of its marks have been designated. For each type use the four probabilities in the right profile with (17) at length 104. In the last step use the following version of Section 18.1. For its fourth probability $p_4$ and the first three steps' zero charge $A_3$, take
~~~math
 0<C_s\le(1-p_4)A_3^{-1/\alpha},\quad
 0\le D_s\le p_4\,2^{g_4(104)/\alpha},\qquad
 \beta_s=D_s/(C_s+D_s).
~~~
Use $A^R_s=(C_s+D_s)^{-\alpha}$ and $B^R_s$ from (17). With $a_s$ right zero blocks of type $s$, select $h_s=\lceil\beta_s a_s\rceil$ of them. The bounds follow from (20) with $\theta=\beta_s$ as in Section 18. The cover assignment uses only the right zero set and the designation. Thus
~~~math
                 K=\sum_s(24-s)h_s
~~~
remaining zero marks in the selected right blocks are available before their partners are revealed.

Fix levels $1>y_1\ge\cdots\ge y_L=0$, $H_1=0$, $H_i\ge0$. Use the **first** level $i$ with $K\ge J'_i=\lfloor y_i(T_0-J)\rfloor$. Reveal the partners of the first $J'_i$ available marks in a fixed order. These form a uniform subset of the remaining $T_0-J$ left zero positions, conditional on the entire first designation and the word pair. The choice of level is already fixed under this conditioning. In mode 0 ignore any returns landing inside $S$.

On the remaining left blocks outside $S$, apply all four steps of (17) at length 103 with probabilities indexed by the number $s$ of returns in that block. Denote the factors by $A^L_s,B^L_s$. In the expectation we can use independent returns with probability $y_i$ by the same binomial estimate as in mode 0. With $y=y_i$, put
~~~math
       A=\mathbb E_{\mathrm{Bin}(25,y)} A^L_s,\qquad
       B_b=\mathbb E_{\mathrm{Bin}(25-b,y)} B^L_s .
~~~
There are $a-h$ unselected left zero blocks. Their expectations multiply to $A^{a-h}$, as needed for (1). Every nonzero left block remains outside $S$.

For $i>1$, put $y'=y_{i-1}$ and $H=H_i$. We have
~~~math
       \sum_s(24-s)\beta_s a_s\le K<J'_{i-1}\le y'(T_0-J).
~~~
Hence we may charge a factor $2^{H[y'(T_0-J)-\sum_s(24-s)\beta_s a_s]}$ and then discard the restriction on $K$. In mode 0 replace $T_0-J$ by $(1-e)T_0$ at a cost of at most $2^{Hy'}$. In mode 1 keep $T_0-J$ and absorb the term $-Hy'J$ into the designation tilt on the event $D=J$. At level one set $y'=H=0$. This handles the shortfall without any assumption of independence between different levels.

## 4. Two polynomials per level

For a block word $w$ write $b=|w_J|$ for its marked weight, where here the subscript means the block's fixed set of marked coordinates. Put
~~~math
 (\gamma,\pi)=
 \begin{cases}
 (0,Hy'(1-e)) &\text{in mode 0},\\[2pt]
 (\tau-Hy',\epsilon+Hy') &\text{in mode 1}.
 \end{cases}
~~~
For scale $v>0$, the two polynomials with the normalization $2^{-29}$ **removed** are
~~~math
 \begin{aligned}
 L(t)&=\sum_w q^{|w|-b}(vt)^b 2^{\sigma(1-b/25)}
    \begin{cases}
      2^{-r} F(A) & w=0,\\[2pt]
      B_* B_b & w\ne0,
    \end{cases}\\[2pt]
 R(t)&=\sum_w q^{|w|-b}(t/v)^b 2^{\pi(24-b)}
    \mathbb E_{s\sim\mathrm{Bin}(24-b,e)}
     \left[2^{\gamma s}
     \begin{cases}
       A^R_s\,2^{-H(24-s)\beta_s} & w=0,\\[2pt]
       B^R_s & w\ne0 .
     \end{cases}\right]
 \end{aligned}                                                        \tag{3}
~~~
Each multiplier above comes from (2) or the shortfall estimate. The sum of $25-b$ over left blocks is $T_0$ and the sum of $24-b$ over right blocks is also $T_0$. We may drop the band restriction after inserting the multipliers. The trace test uses the actual charges before these counting multipliers, as in Section 18. In particular (1) has the relative entropy factor at least one and the final zero charges are bounded below by $2^{-nd}$ at length $n$.

Applying the two coefficient bounds of Section 16 gives the sufficient test
~~~math
        \frac{L(t)^{24}R(t)^{25}}{(1+t^2)^{600}}<2^{821-5072(\rho+d)}.     \tag{4}
~~~
Sum over the polynomially many counts and the finitely many cases. Uniform strict slack in (4) makes the corrected moment exponentially small after choosing the random subcode. The rest is Sections 1–6.

## 5. Certificate

Use $X$ from $(2688,9323)$ and $(b,y_b)$ from $(471,1789)$ with the circle parametrization in Section 14. Take $\rho=0.161730970$. For the two tails use the lists in `verify_returns.py` with the new $X$. For the middle, `tilts.json` has entries $[1000l,1000u_0,\mathrm{mode},\mathrm{rows}]$. In each row the data are

* $10^5$ times the lower endpoint in $t$, followed by the pairs for $u,C_1,\ldots,C_4$,
* $400\theta$, then $10^5$ times $v,p,r$,
* the right profile, then the list of levels, each with $10^5y_i,10^5H_i$ and its left profile.

A profile gives the four probabilities times $10^5$ in order of type starting at zero, repeating its last row as needed. The verifier rounds the zero and nonzero charges up. In the final right selection it uses specific rational lower bounds for $C_s,D_s$ computed from the previous upper charge and a lower saving. The ratio $\beta_s$ is then exact for this choice. All roots are enclosed by integer powers. Floating point is used only to propose a starting integer for a search and to display the final rate.

The weighted arithmetic-geometric mean test of Section 18.3 certifies (4) on 26 bands, 222 rows and 699 cases. Including the tails there are 715 interval pieces. Under S47912, for all $n\ge1$ and nonzero $v$ on $n$ qubits,
~~~math
 \chi(v)\ge 2^{cn}\frac{|\langle T^{\otimes n},v\rangle|^2}{\|v\|^2},\qquad
 \chi_\delta(T^{\otimes n})\ge(1-\delta^2)2^{cn}\quad(0\le\delta<1).
~~~
Here $c$ is the fraction at the start of this note. For each fixed error below one the rounded-down exponent $0.00868381401$ works without the prefactor for all sufficiently large $n$. These finite checks do not verify the planar comparison or the asymptotic argument.
