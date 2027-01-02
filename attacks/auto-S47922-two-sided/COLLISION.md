# What the residual phase costs

The measured construction in [Sections 3–5](README.md) works without the triple condition on the code. The loss depends on the distribution of the measured syndrome. This gives a separate way to search for codes. The numerical example here does not improve the bound in [TILTS.md](TILTS.md).

## 1. Statement

Use the notation of Section 1 with $m=3k$. Let $G$ have $r$ independent rows, let $z(h)=G^{\mathsf T}h$ for $h\in\mathbb F_2^r$, and keep the swap and sector bounds. More precisely, assume that the partial swap sum in (2) with **arbitrary** scalar coefficients has a uniform linear saving and that $|\mathcal S_s|\le 2M$ for every $s$, with $M=2^{2k-r}$. Condition (1) is sufficient. The weighted tests in Sections 10–18 also suffice, since each nonzero scalar can be absorbed by a local map and zero terms can be omitted.

Allow any diagonal Clifford phase $C$ on the $r$ bits. Write $\zeta=e^{i\pi/4}$, and define
~~~math
\begin{aligned}
 &f(h)=C(h)\zeta^{3|z(h)|},\qquad b_s=2^{-r}\sum_h f(h)(-1)^{s\cdot h},\\[2pt]
 &p_s=|b_s|^2,\qquad Z=\sum_s p_s^2 .
\end{aligned}
~~~
We have $\sum_s p_s=1$. The collision entropy is $H_2=-\log_2 Z\in[0,r]$.

**Claim.** Under the planar comparison S47912, (7) holds for T with $\rho$ replaced by
~~~math
 \rho_{\rm eff}=\liminf_k (r-H_2)/k .
~~~
The substitution applies to the triangle estimate. The swap test still uses the whole code. For families on all multiples of a fixed block length, the squared-fidelity bound of Section 6 follows at every length with this exponent.

With the triple condition, the inverse of the phase in Section 3 gives $p_0=1$. For a general code one may calculate $Z$ without Fourier transforming all amplitudes. The autocorrelation formula is
~~~math
 Z=2^{-r}\sum_u\left|2^{-r}\sum_h f(h+u)\overline{f(h)}\right|^2 .
~~~
Indeed the expression inside the absolute value is the unnormalized Walsh transform of $p$.

## 2. Keep a weighted set of syndromes

Fix an approximant at distance at most $1/2$, expand its error in the coefficients $c_e$ of Section 3, and put $\Delta_e=G(e_1+e_2+e_3)$. Define
~~~math
 d_s=\sum_e |c_e|^2p_{s+\Delta_e},\qquad
 \mathcal G=\{s:p_s>0,\ d_s\le p_s/3\},\qquad
 Z_*=\sum_{s\in\mathcal G} p_s^2 .
~~~
For every shift $\Delta$, Cauchy–Schwarz gives $\sum_s p_s p_{s+\Delta}\le Z$, so $\sum_s p_s d_s\le Z/4$. The complement of $\mathcal G$ carries at most $3Z/4$ in squared probabilities. Hence $Z_*\ge Z/4$.

Set $`\mu_s=\mathbf1_{\mathcal G}(s)p_s^2/Z_*`$ and write $`s(a)=Gp(a)`$, where $`p(a)=v*w`$ as before. Define $U|a\rangle=\sqrt{\mu_{s(a)}}B_a$. Then
~~~math
 2^r UU^*=I+R,\qquad
 R=\sum_{u\ne0}\left(\sum_s\mu_s(-1)^{u\cdot s}\right)S_{z(u)} .
~~~
This follows by evaluating both sides on each Bell vector. All choices of the weights, including the use of the unknown error coefficients, are confined to the proof and the arbitrary column maps.

## 3. Approximate each column

Use the trial of Section 3 with $C$ in place of the phase cancellation. Postselect the control after Hadamards onto zero. Up to a common scalar, the fault word gives
~~~math
 V_e=\sum_a \tau_a\epsilon_e(a)b_{s(a)+\Delta_e}B_a\langle H(a)| .
~~~
Here $H$ is the uniform linear hash, independent of the input signs. Take
~~~math
 \ell=\left\lceil 2k-(r-H_2)/2+2\log_2(k+1)\right\rceil,\qquad L=M2^{-\ell}.
~~~
For $s=s(a)\in\mathcal G$, divide the column of the trial $V$ indexed by $H(a)$ by $\tau_a b_s$ and write it as $\beta_a B_a+e_a$ with $e_a\perp B_a$. As in Section 4, the input characters give
~~~math
 \mathbb E|1-\beta_a|^2=d_s/p_s\le 1/3,\qquad
 \mathbb E\|e_a\|^2\le (9/2)L/p_s .
~~~
For the second inequality, the sum of squared amplitudes before division and hashing, for any one fault, is at most $\sum_t|\mathcal S_t|p_{t+\Delta_e}\le 2M$. Each other Bell vector collides with probability $2^{-\ell}$. The sum of squared coefficients including the ideal term is at most $9/4$.

Project onto the joint column span of $J=6k$ independent trials and use $W=P_JU$. By the recurrence in Section 4 the projection residual of a unit $B_a$ has expected squared norm at most
~~~math
 \theta_s=(2/3)^J+27L/p_s .
~~~
A small $p_s$ can make this bound large. Its contribution to the final estimate is weighted by $\mu_s^2$.

## 4. Product of errors

Apply the separate bilateral Pauli average of Section 5. The expected error Gram matrix is diagonal with entries at most $\mu_s\theta_s$ on good sectors and zero elsewhere. For $`X=2^r[W_1U^*+(U-W_1)W_2^*]-R`$ we obtain
~~~math
 \frac{\mathbb E\|I-X\|_F^2}{2^{2k}}
 \le 2^{r+1}\sum_{s\in\mathcal G}\mu_s^2\theta_s^2
 \le 2^{r+2}\left((2/3)^{2J}+27^2 L^2/Z_*\right)=o(1).
~~~
In fact $\sum_{\mathcal G}\mu_s^2/p_s^2=1/Z_*$ and $2^r L^2\le Z/(k+1)^4$. Each reconstruction uses at most $J$ times the original rank in preparations. Applying Section 2 and S47912 proves the claim, since $(2k-\ell)/k=(r-H_2)/(2k)+o(1)$. Section 6 then gives the assertion for finite lengths.

The same argument applies to groups of $g=2$ pairs in Section 9.2. Use $5|z(h)|$ in the phase with $z$ counting the groups, repeat the code bit twice for the swap test, and replace $3$ by $5/2$ in the denominator of (7). The sign shift now uses the sum of the five fault bits in a group.

## 5. Bounds from the cubic form

For the columns $g_i$ of $G$ take any list of binary vectors $v_1,\dots,v_p$ in $\mathbb F_2^r$ with
~~~math
 \sum_{i=1}^k g_i^{\otimes3}=\sum_{j=1}^p v_j^{\otimes3}\qquad\text{over }\mathbb F_2 .
~~~
Repeated indices in this tensor matter. For $u\in\mathbb F_2^r$ define
~~~math
 I(u)=\{j:v_j\cdot u=1\},\quad
 d(u)=\dim\operatorname{span}\{v_j:j\in I(u)\},\quad
 A(u)=\sum_{j\in I(u)} v_jv_j^{\mathsf T}.
~~~
Optimizing over the allowed diagonal Cliffords gives
~~~math
 (3/4)^p\sum_{\substack{J\subseteq[p]\\ \sum_{j\in J}v_j=0}}3^{-|J|}
 \ \le\ \mathbb E_u2^{-d(u)}
 \ \le\ \max_C Z
 \ \le\ \mathbb E_u2^{-\operatorname{rank} A(u)}. \tag{*}
~~~
The first inequality uses $d(u)\le |I(u)|$ and $2^{-(v_j\cdot u)}=(3+(-1)^{v_j\cdot u})/4$, with the exponent read as a bit. Expand the product and average.

For the middle inequality, the binary tensor equality makes the original phase equivalent up to a diagonal Clifford to
~~~math
 f_\sigma(h)=\prod_{j=1}^p \zeta^{\sigma_j(v_j\cdot h)},\qquad \sigma_j\in\{1,-1\}
~~~
for **every** choice of signs. Indeed the difference of the two phase polynomials modulo eight has even linear coefficients, quadratic coefficients divisible by four, and zero cubic coefficients. This follows by expanding each parity with coefficients $1,-2,4$ through degree three. Terms of higher degree vanish.

Choose independent uniform signs. Expand the squared derivative average in Section 1 using two independent inputs $h,h'$. For $j\in I(u)$ the factor is
$\zeta^{\sigma_j[(-1)^{v_j\cdot h}-(-1)^{v_j\cdot h'}]}$.
Averaging the sign gives one when the bits agree and zero otherwise. Other indices contribute one. Thus $\mathbb E_\sigma Z=\mathbb E_u2^{-d(u)}$, proving the middle bound.

Finally put $F_u(h)=f(h+u)\overline{f(h)}$. Then
~~~math
 F_u(h+w)\overline{F_u(h)}
 =c(u,w)(-1)^{h^{\mathsf T}A(u)w}
~~~
for a scalar of modulus one. Each active parity contributes the derivative of $i$ or $-i$ to the power of that parity. Its contribution to the character is $(-1)^{(v_j\cdot h)(v_j\cdot w)}$. The second derivative of any diagonal Clifford phase is constant in $h$. Averaging first in $h$ and then in $w$ bounds $|\mathbb E_h F_u(h)|^2$ by the fraction of $w$ in the kernel of $A(u)$. This proves the last bound.

When the list is linearly independent, $A(u)$ has rank $|I(u)|$ and the equality $\max_C Z=(3/4)^p$ follows. The choice of signs alone achieves the optimum. Thus, for example, removing $p$ positions from a triple code while preserving the row rank costs at most $p\log_2(4/3)$ bits of effective dimension, with equality when the removed columns are independent. The swap test must still be checked on the punctured words.

## 6. An example with a strict gain within one code

Take $r/k=8317/50000$, $m'=(k-r)/2$ integral and $G=[I_r\mid A\mid A]$ for a binary $r\times m'$ matrix $A$. The paired part contributes a removable Clifford phase, since $i$ to the power of a parity is a diagonal Clifford. On the systematic bits use another Clifford to replace $\zeta^{3|h|}$ by $\zeta^{|h|}$. Each bit now has probabilities $(1\pm1/\sqrt2)/2$, so $Z=(3/4)^r$. The effective dimension is $r\log_2(3/2)$.

Every subcode obeying the triple condition has dimension at most $r/2$. Indeed, repeated arguments in the triple condition imply self-orthogonality, and the dot product of two codewords here is exactly the ordinary dot product of their systematic parts. The bound is attained up to rounding by taking those parts constant on coordinate pairs and zero on any leftover coordinate. Thus the effective dimension exceeds that of **every** such subcode by a factor of at least $2\log_2(3/2)>1.1699$.

This comparison persists with a nontrivial swap test. Choose $A$ uniformly. With $q=2^{-\lambda}$ the expected sum in (1) is
~~~math
 \big((1+q)^r-1\big)\big((1+q^2)/2\big)^{m'}.
~~~
For $(x,y_x),(u,y_u),(b,y_b)$ use $(2ij,j^2-i^2)/(i^2+j^2)$ with $(i,j)=(45,142),(31,65),(89,294)$ respectively. The following bounds give exponential slack, writing $\rho=r/k$.
~~~math
 \lambda=1922/3647,\quad q<0.693992271,\quad
 \frac{1-\rho}{2}\frac{393}{908}-\rho\frac{711}{935}
 >\frac{4L_x(u)}{W_u},
~~~
~~~math
\begin{aligned}
 &-\log_2((1+q^2)/2)>393/908,\\[2pt]
 &\log_2(1+q)<711/935,\qquad
 \log_2(3/2)>389/665 .
\end{aligned}
~~~
Some $A$ achieves the expected upper bound. The new formula gives more than $0.00450248$ per T. At the same outer and triangle directions, the right side of (7) with any triple subcode is less than $0.00382768$. The comparison is restricted to those subcodes and directions. In particular the matched construction in Section 18 remains stronger.

## Check

Run `verify_collision.py` from this directory under the repository resource cap. It checks the rational inequalities, all generators $[I_r\mid A]$ of positive dimension and length through five, several Clifford phases, the Walsh identities and the squared weights for a family of errors. It also tests the sign average in (*) and the paired example for small matrices. These are finite checks of the algebra. The claim still depends on the asymptotic argument and the unchecked planar comparison.
