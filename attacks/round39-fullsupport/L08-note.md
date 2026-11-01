# L08 note: constructions for full-support rank

Agent L08, round 39, 2026-10-31. Every proof is here in full.

Conventions. $\mathrm{fs}$, $Q(n)$, $\Lambda_k$ are as in `00-brief.md`. A *quadric* is a polynomial map $q:\mathbb F_2^n\to\mathbb F_2$ of degree at most 2 (constant and linear terms allowed). $(-1)^{q}$ is a scalar times a full-support Clifford phase. $e_j(x)$ is the elementary symmetric polynomial mod 2. $\mathrm{fs}_{\mathbb R}$ is $\mathrm{fs}$ with only phases $(-1)^q$.

## 1. Every symmetric function has fs at most $2^{\lfloor n/2\rfloor+1}$

**Lemma 1.1.** If $f=F(q_1,\dots,q_r)$ with $q_i$ quadrics and $F:\mathbb F_2^r\to\mathbb C$ arbitrary, then $\mathrm{fs}_{\mathbb R}(f)\le2^r$.

*Proof.* Expand $F=\sum_{u\in\mathbb F_2^r}\widehat F(u)(-1)^{u\cdot y}$. Then $f=\sum_u\widehat F(u)(-1)^{\sum_iu_iq_i}$, and each $\sum_iu_iq_i$ is a quadric. $\square$

Let $r(n)$ be the least $r$ such that some quadrics $q_1,\dots,q_r$ on $\mathbb F_2^n$ determine $|x|$: $|x|$ is a function of $(q_1(x),\dots,q_r(x))$. Then $\mathrm{fs}_{\mathbb R}(f)\le 2^{r(n)}$ for every function $f$ of $|x|$.

**Lemma 1.2 (triple identity).** For $y\in\mathbb F_2^3$, the integer $|y|$ equals $\pi(y)+2\theta(y)$, where $\pi(y)=y_1+y_2+y_3\bmod2\in\{0,1\}$ and $\theta(y)=y_1y_2+y_1y_3+y_2y_3\bmod2\in\{0,1\}$.

*Proof.* By weight: $|y|=0$: $(\pi,\theta)=(0,0)$. $|y|=1$: $(1,0)$. $|y|=2$: $(0,1)$. $|y|=3$: $(1,1)$, since $3\equiv1$. $\square$

**Lemma 1.3 (three into one).** If $0\le p\le m$, then $r(m+2p)\le p+r(m)$.

*Proof.* Put $n=m+2p$. Partition $[n]$ into $p$ triples $B_1,\dots,B_p$ and $m-p$ singletons $\{u_1\},\dots,\{u_{m-p}\}$. This uses $3p+(m-p)=n$ coordinates, and $m-p\ge0$. Define the $\mathbb F_2$-linear map
$$\Pi:\mathbb F_2^n\to\mathbb F_2^m,\qquad\Pi(x)=\big(\pi(x_{B_1}),\dots,\pi(x_{B_p}),x_{u_1},\dots,x_{u_{m-p}}\big),$$
and the $p$ quadrics $\theta_j(x)=\theta(x_{B_j})$. Lemma 1.2 on each triple and summing over all parts gives the integer identity
$$|x|=|\Pi(x)|+2\sum_{j\le p}\theta_j(x).\tag{1.1}$$
Let $g_1,\dots,g_{r(m)}$ be quadrics on $\mathbb F_2^m$ determining the weight on $\mathbb F_2^m$. Each $g_i\circ\Pi$ is a quadric on $\mathbb F_2^n$, because $\Pi$ is linear. By (1.1) the $p+r(m)$ quadrics $\theta_j$, $g_i\circ\Pi$ determine $|x|$. $\square$

**Theorem 1.4.** $r(n)\le(n+1)/2$ for odd $n$, and $r(n)\le n/2+1$ for even $n$. That is, $r(n)\le\lfloor n/2\rfloor+1$ for all $n\ge1$.

*Proof.* $r(1)=1$, with $q_1=x_1$. Let $n\ge3$ be odd and suppose the bound holds for all smaller odd numbers. Let $m$ be the least odd integer with $3m\ge n$. Since $n-2$ is odd and $3(n-2)\ge n$ for $n\ge3$, we have $m\le n-2$. Put $p=(n-m)/2$, a positive integer; $p\le m$ because $n\le3m$. Lemma 1.3 gives $r(n)\le(n-m)/2+(m+1)/2=(n+1)/2$.

For even $n$, restrict a weight-determining family on $\mathbb F_2^{n+1}$ to $x_{n+1}=0$. The weight is unchanged and the restrictions are quadrics, so $r(n)\le r(n+1)\le n/2+1$. $\square$

Examples, with every quadric explicit.

- $n=3$: $m=1,p=1$. Quadrics $\theta(x)$, $x_1+x_2+x_3$: this is $|x|=\pi+2\theta$.
- $n=5$: $m=3,p=1$. With $y=(x_1+x_2+x_3,x_4,x_5)$, the quadrics are $\theta(x_1,x_2,x_3)$, $y_1+y_2+y_3$, $\theta(y)$.
- $n=7$: $m=3,p=2$. With $y=(x_1+x_2+x_3,x_4+x_5+x_6,x_7)$, the quadrics are $\theta(x_1,x_2,x_3)$, $\theta(x_4,x_5,x_6)$, $y_1+y_2+y_3$, $\theta(y)$.
- $n=9$: $m=3,p=3$: five quadrics. $n=27$: $m=9,p=9$: fourteen.

**Theorem 1.5.** Every $f:\mathbb F_2^n\to\mathbb C$ that depends only on $|x|$ has $\mathrm{fs}(f)\le\mathrm{fs}_{\mathbb R}(f)\le2^{\lfloor n/2\rfloor+1}$, and $\le2^{(n+1)/2}$ for odd $n$. In particular, for all $0\le k\le n$,
$$\mathrm{fs}(D^n_k)\le2^{\lfloor n/2\rfloor+1},\qquad\mathrm{fs}\big(\zeta_8^{|x|}\big)\le2^{\lfloor n/2\rfloor+1},\qquad\mathrm{fs}\big((-1)^{e_{2^j}}\big)\le2^{\lfloor n/2\rfloor+1},$$
and the same bound holds for $\mathbf 1[|x|\equiv r\bmod3]$ and for majority.

*Proof.* Lemma 1.1 with Theorem 1.4. $\square$

**Proposition 1.6 (sharpness of $r$).** $r(n)\ge\lceil n/2\rceil$, so $r(n)=(n+1)/2$ for odd $n$. Also $r(2)=2$ and $r(4)=3$.

*Proof.* Let $q_1,\dots,q_r$ determine $|x|$, normalised by adding constants so that $q_i(0)=0$. The fibre of $0$ is $\{0\}$, since $\Lambda_0$ is a point. If $2r<n$, the Chevalley-Warning theorem gives a nonzero common zero, a contradiction. For $n=2$, three weights need 2 bits. For $n=4$, five weights need 3 bits, and $r(4)\le r(5)=3$. $\square$

**Remark 1.7 (what this says about Fact 1 of the brief).** Unconditionally, $\mathrm{fs}(D^n_k)\le2^{\lfloor n/2\rfloor+1}$ for every $k$, against $\binom nkQ(n)$ with the known upper bound on $Q$. If $Q(n)=2^{\lceil n/2\rceil}$, then $\mathrm{fs}(D^n_k)\le Q(n)$ for odd $n$ and $\le2Q(n)$ for even $n$: no direct-sum gain over $\delta_0$ exists at all, at any $k$. The inequality is not black-box: it compares with the value of $Q$, and if $Q(n)$ were far below $2^{n/2}$ it would say nothing. Whether $\mathrm{fs}(D^n_k)\le\mathrm{poly}(n)\,Q(n)$ holds unconditionally is open.

**Remark 1.8 (no conflict with stabilizer rank).** Since full-support phases are stabilizer states, Theorem 1.5 also bounds $\chi$, but this is weaker than the rate $\log_2(3)/4$ of S0362 for $\chi$ on the symmetric subspace. That decomposition uses stabilizer states with small support. Full-support rank cannot use them: $\delta_0$ is symmetric, so any full-support spanning set of the symmetric subspace has size at least $Q(n)$.

## 2. Exact values: $Q(1)=Q(2)=2$, $Q(3)=Q(4)=4$, $Q(5)\ge5$

**Normal form.** A *phase* is $\phi=i^{a}$ with $a(x)=m\cdot x+2q(x)\bmod4$, $m\in\mathbb Z_4^n$, $q$ a quadric, up to a scalar. Take a decomposition of $\delta_0$ with $s=Q(n)$ terms. The phases are independent and all $c_j\ne0$, by minimality. Scale so that $a_j(0)=0$. Multiply by $\overline{\phi_1}$: as $\delta_0\overline{\phi_1}=\delta_0$, we get
$$\delta_0=\sum_{j\le s}c_j\phi_j,\qquad\phi_1=1,\quad a_j(0)=0,\quad\sum_jc_j=1.\tag{2.1}$$
Restriction to a subspace $U$ gives a decomposition of $\delta_0$ on $U$, with possibly fewer classes, so $Q$ is nondecreasing. Real phases stay real under this normalisation.

**(N1)** Row $0$ is not in the span of the rows $x\ne0$ of the table $(\phi_j(x))$, since $c$ kills the latter and not the former. So there are $x_0=0,x_1,\dots,x_{s-1}$ with $M=(\phi_j(x_i))$ invertible, and $Mc=e_0$. Also, no row $x\ne0$ equals $(1,\dots,1)$, since $\sum c_j=1\ne0$.

**(N2)** Each exponent satisfies $a(x+y)=a(x)+a(y)+2B(x,y)\bmod4$ with $B$ an $\mathbb F_2$-bilinear form. For the linear part use $(x+y)_i=x_i+y_i-2x_iy_i$; for $2q$ use the polar form. So $a\bmod2$ is $\mathbb F_2$-linear. Taking second differences, $a(x+h_1+h_2)-a(x+h_1)-a(x+h_2)+a(x)=2B(h_1,h_2)$ does not depend on $x$. Hence the third difference vanishes: on a 3-dimensional subspace with basis $h_1,h_2,h_3$,
$$\sum_{\lambda\in\mathbb F_2^3}(-1)^{|\lambda|}a\big(\textstyle\sum_i\lambda_ih_i\big)\equiv0\pmod4.\tag{2.2}$$

**Theorem 2.1.** $Q(1)=Q(2)=2$ and $Q(3)=Q(4)=4$.

*Proof.* A phase has no zero, so $Q(n)\ge2$ for $n\ge1$. $Q(2)\le2$: $\delta_0=\frac12(1-(-1)^{(1+x_1)(1+x_2)})$. $Q(4)\le4$ by the tensor square. It remains to exclude $s\le3$ at $n=3$, where (2.2) applies with the standard basis. Write $\sigma(B)=\sum_{x\in B}(-1)^{|x|}$, and note $\sigma(\mathbb F_2^3\setminus0)=-1$.

*$s=2$.* $c_1+c_2\phi_2=0$ off $0$, so $a_2$ is a constant $\alpha$ off $0$, and (2.2) reads $-\alpha\equiv0$. So $\phi_2=1$, contradicting independence.

*$s=3$.* For $x\ne0$, $c_2\phi_2(x)+c_3\phi_3(x)=-c_1$ with $c_2,c_3\ne0$. So $c_2\phi_2(x)$ lies on the circle of radius $|c_2|$ about $0$ and on the circle of radius $|c_3|$ about $-c_1\ne0$. These two circles are distinct and meet in at most two points, and $c_2\phi_2(x)$ determines $\phi_3(x)$. So $(\phi_2,\phi_3)$ takes at most two values off $0$. One value would make $\phi_2$ constant off $0$, which the case $s=2$ excludes. So there are exactly two values $P_t=(i^{\alpha_t},i^{\beta_t})$ on a partition $B_1\sqcup B_2$ of $\mathbb F_2^3\setminus0$, and neither is $(1,1)$ by (N1). As $\sigma(B_1)+\sigma(B_2)=-1$, exactly one is odd: say $\sigma_1=\sigma(B_1)$ odd, $\sigma_2=\sigma(B_2)$ even. By (2.2),
$$\alpha_1\sigma_1+\alpha_2\sigma_2\equiv0,\qquad\beta_1\sigma_1+\beta_2\sigma_2\equiv0\pmod4.$$
If $\sigma_2\equiv0\pmod4$, then $\alpha_1\equiv\beta_1\equiv0$, so $P_1=(1,1)$: excluded. So $\sigma_2\equiv2\pmod4$, and then $\alpha_1\equiv2\alpha_2$, $\beta_1\equiv2\beta_2$. Since $P_1\ne(1,1)$, one of $\alpha_2,\beta_2$ is odd, say $\alpha_2$, swapping $\phi_2,\phi_3$ if needed. Then $\alpha_1$ is even, and the linear function $\ell=a_2\bmod2$ is $1$ exactly on $B_2$. So $B_2=\{c\cdot x=1\}$ with $c\ne0$. But
$$\sigma(\{c\cdot x=1\})=\tfrac12\Big(\prod_i(1-1)-\prod_i\big(1-(-1)^{c_i}\big)\Big)\in\{0,-4\},$$
so $\sigma_2\equiv0\pmod4$, a contradiction. $\square$

**Lemma 2.2 (depth bounds).** Let (2.1) hold on $\mathbb F_2^n$. Let $L(x)=(a_j(x)\bmod2)_{2\le j\le s}$, an $\mathbb F_2$-linear map, with rank $\rho$ and kernel $K$.

(a) If $\rho=s-1$, then $n\le s-1$.

(b) If $\rho=0$ and $s\le5$, then $n\le4$.

*Proof.* The coefficients are in $\mathbb Q(i)$ since $c=M^{-1}e_0$. By S1481, last sentence, $n=\deg_{\mathbb F_2}\delta_0\le D=\max(0,-\min_jv_\pi(c_j))$. Also $c_j=C_j/\det M$ with $C_j$ a cofactor of the first row.

(a) Choose $x_1,\dots,x_{s-1}$ with $L(x_i)$ a basis of $\mathbb F_2^{s-1}$. Subtracting row $0$ gives $\det M=\det(\phi_j(x_i)-1)_{i\ge1,j\ge2}$. Now $i^{a}-1=\pi b$ with $b\in\mathbb Z[i]$ and $b$ a unit mod $\pi$ iff $a$ is odd: the values $b$ are $0,\,i,\,i-1,\,-1$ for $a=0,1,2,3$. So $\det M=\pi^{s-1}\det b$ with $\det b\equiv\det(L(x_i))\equiv1\pmod\pi$. So $M$ is invertible, $v_\pi(\det M)=s-1$, and $v_\pi(c_j)\ge-(s-1)$.

(b) $M$ is a $\pm1$ matrix by $\rho=0$, with invertible choice by (N1). An $m\times m$ $\pm1$ determinant is divisible by $2^{m-1}$. For $s=4$: $|\det M|\le16$, so $v_2(\det M)\le4$, and $v_2(C_j)\ge2$. For $s=5$: $|\det M|\le5^{5/2}<56$ and $16\mid\det M$, so $v_2(\det M)\le5$, and $v_2(C_j)\ge3$. For $s\le3$, $n\le2$ by Theorem 2.1. In each case $v_2(c_j)\ge-2$, that is $v_\pi(c_j)\ge-4$. $\square$

**Corollary 2.3.** $\mathrm{fs}_{\mathbb R}(\delta_0)\ge6$ on $\mathbb F_2^5$.

*Proof.* Lemma 2.2(b), since the normal form of a real decomposition has $\rho=0$. $\square$

**Lemma 2.4 (reality of coefficients).** Let (2.1) hold with $s=4$, $K=\ker L$, $\dim K\ge3$. Then $c$ is a real vector up to a common scalar, hence real as $\sum_jc_j=1$.

*Proof.* On $K$ all $a_j$ are even, so the rows $r(y)=(\phi_j(y))_j$, $y\in K\setminus0$, lie in $\{\pm1\}^4$ with first entry $1$. Let $W$ be their real span. As $c\ne0$ annihilates $W$, $\dim_{\mathbb R}W\le3$. If $\dim_{\mathbb R}W=3$, the complex annihilator of $W$ is the complexification of its real annihilator, a line spanned by a real vector, and $c$ lies on it. Suppose $\dim_{\mathbb R}W\le2$. The rows lie in a line of the affine hyperplane "first entry $1$", which meets $\{1\}\times\{\pm1\}^3$ in at most two points. Write these rows as $(-1)^{p_1},(-1)^{p_2}$ with $p_t\in\mathbb F_2^3$ (second to fourth entries), and $p_t\ne0$ by (N1). Choose $u\in\mathbb F_2^3$ with $u\cdot p_1=u\cdot p_2=1$. This exists: $p_1,p_2$ are equal or linearly independent. On $K$, $\phi_{j+1}=(-1)^{q_j}$, with $q_j$ a quadric by (N2), and $q=\sum u_jq_j$ equals $1$ on $K\setminus0$ and $0$ at $0$. So $q=1+\prod_i(1+y_i)$ in coordinates on $K$, of degree $\dim K\ge3$, a contradiction. $\square$

**Theorem 2.5.** $Q(5)\ge5$. So $Q(5)\in\{5,6,7,8\}$.

*Proof.* Suppose $s\le4$ at $n=5$. By Theorem 2.1 and monotonicity, $s=4$. Take (2.1), $\rho\le3$, $\dim K=5-\rho$. Lemma 2.2 excludes $\rho=3$ and $\rho=0$.

*Case $\rho=1$.* Here $L$ factors through one linear form: $a_j\equiv\varepsilon_j\ell\pmod2$ with $\ell\ne0$, $\varepsilon_j\in\{0,1\}$. Put $E=\{j:\varepsilon_j=0\}\ni1$ and $O=\{j:\varepsilon_j=1\}\ne\emptyset$. $\dim K=4$, so $c$ is real by Lemma 2.4. On the coset $K'=\{\ell=1\}$, $\phi_j$ is real for $j\in E$ and in $\{\pm i\}$ for $j\in O$. Taking real and imaginary parts of $\sum_jc_j\phi_j=0$ on $K'$,
$$\sum_{j\in E}c_j\phi_j\equiv0,\qquad\sum_{j\in O}c_j\phi_j\equiv0\quad\text{on }K'.$$
As $c_j\ne0$, neither set is a singleton, so $E=\{1,b\}$, $O=\{d,e\}$. Then $\phi_b$ and $\phi_e\overline{\phi_d}$ are constant on $K'$, with $c_b=\tau c_1$, $c_e=\tau'c_d$, $\tau,\tau'=\pm1$. Each of these two has an exponent that is even everywhere, equal to $2f$ with $f$ a quadric by (N2). If $f$ is constant on $K'$ and $x\in K'$, $y\in K$, then $f(x)=f(x+y)=f(x)+f(y)+B(x,y)$, so $f|_K$ is linear. So $\phi_b|_K=\chi$ and $(\phi_e\overline{\phi_d})|_K=\chi'$ are characters of $K$, and
$$\delta_0|_K=c_1(1+\tau\chi)+c_d\phi_d(1+\tau'\chi')=2c_1\mathbf 1_{R_1}+2c_d\phi_d\mathbf 1_{R_2},$$
where $R_1=\{\tau\chi=1\}$ and $R_2=\{\tau'\chi'=1\}$ are each empty, or a flat with 8 or 16 points. If $R_1$ is empty, the right side has support $R_2$, of size $0,8$ or $16$; similarly for $R_2$. So both are nonempty. Off $R_2$, the value on $R_1$ is $2c_1\ne0$, so $R_1\setminus R_2\subseteq\{0\}$, and likewise $R_2\setminus R_1\subseteq\{0\}$. So $|R_1\triangle R_2|\le1$, and as $|R_1|,|R_2|$ are even, $R_1=R_2=:R$. The support contains $0$, so $R$ is a subspace of dimension at least 3, and $\delta_0|_R=2c_1+2c_d\phi_d|_R$ has two terms. This contradicts $Q(3)=4$.

*Case $\rho=2$.* $\dim K=3$, and $c$ is real by Lemma 2.4. Let $e_j=a_j\bmod2$, viewed as a functional on $F=\mathbb F_2^5/K\cong\mathbb F_2^2$, with $e_1=0$. Fix $x\notin K$. By (N2), for $y\in K$, $\phi_j(x+y)=\phi_j(x)\psi_{j,x}(y)$ with $\psi_{j,x}(y)=\phi_j(y)(-1)^{B_j(x,y)}\in\{\pm1\}$. The scalar $\phi_j(x)$ is real iff $e_j(x)=0$. Taking real and imaginary parts of $\sum_jc_j\phi_j(x)\psi_{j,x}=0$ on $K$, each of the classes $\{j:e_j(x)=0\}$, $\{j:e_j(x)=1\}$ has a vanishing sum on $K$. Neither class is a singleton, and the first contains $1$. The second is nonempty since $x\notin K$. So both have size 2, for each of the three nonzero points of $F$.

Summing over those three points, $\#\{(\bar x,j):e_j(\bar x)=1\}=6$, and each nonzero $e_j$ contributes 2. So $e_2,e_3,e_4$ are all nonzero. They are distinct: if $e_2=e_3=f$, then at both $\bar x$ with $f(\bar x)=1$ we need $e_4(\bar x)=0$, forcing $e_4=0$. So they are the three nonzero functionals on $F$. Fix $j\in\{2,3,4\}$ and let $\bar x\ne0$ be the unique nonzero point with $e_j(\bar x)=0$. Its class containing $1$ is $\{1,j\}$, with vanishing sum on $K$: $c_1+c_j\phi_j(x)\psi_{j,x}\equiv0$, as $\psi_{1,x}=1$. So $\psi_{j,x}$ is constant on $K$, equal to $\psi_{j,x}(0)=1$, that is $\phi_j|_K=(-1)^{B_j(x,\cdot)}$, a character of $K$. So $\delta_0|_K$ is a combination of at most 4 characters of $K\cong\mathbb F_2^3$. But its Fourier transform has 8 nonzero coefficients. $\square$

**Remark 2.6 ($a_{\max}$ does not see $Q$).** Let $n=2m$, $X_j=(-1)^{t_j}$ with $t_j$ the OR of the pair $(x_{2j-1},x_{2j})$, and $V=\bigotimes_j\mathrm{span}\{1,X_j\}$, of dimension $2^m$. Then $\delta_0\in V$. $V$ is the space of functions constant on the atoms $\prod_jC_j$, $C_j\in\{\{00\},\{01,10,11\}\}$. So $L_V$ is the $R$-module of $R$-valued functions on atoms, and it has the $R$-basis of products $\prod_{j\in S}\delta_{00}(x_{2j-1},x_{2j})$, $S\subseteq[m]$, by a unimodular triangular change from atom indicators. Each product is a unit-entry stabilizer state on a flat. So $L_V=L_S(V)$ and $a_{\max}(V)=0$ in the sense of S0100, while $\delta_0=\prod_j\frac12(1+X_j)$ has coefficients of depth $n$ in the phase basis. So S2107, a bound on $a_{\max}$, does not bound the depth in a phase basis. The step in Fact 6 of the brief, from S2107 to $\mathrm{fs}(f)\ge2^{\deg f/2}$, needs a basis-level hypothesis such as S1485.

## 3. Natural classes that cannot beat $2^{\lceil n/2\rceil}$

**Proposition 3.1 (subgroup sieves).** Let $\Gamma$ be a finite group of exponents $a=m\cdot x+2q$ with $a(0)=0$, under addition mod 4, and $Z=\{x:a(x)\equiv0\ \forall a\in\Gamma\}$. Then $\frac1{|\Gamma|}\sum_{a\in\Gamma}i^{a}=\mathbf 1_Z$. If $Z=\{0\}$, then $|\Gamma|\ge2^{\lceil n/2\rceil}$. This covers $\mu_4$ sieves.

*Proof.* The formula is orthogonality on the finite abelian group $\Gamma$: the map $a\mapsto i^{a(x)}$ is a character of $\Gamma$, trivial iff $x\in Z$. Write $\Gamma\cong\mathbb Z_4^u\times\mathbb Z_2^v$ with generators $a_1,\dots,a_u$ of order 4 and $2g_1,\dots,2g_v$ of order 2, $g_l$ quadrics by (N2). Then $Z$ is the common zero set of the $v$ quadrics $g_l$, and for each $a_t$ of a linear form $\ell_t=a_t\bmod2$ and the second bit $\kappa_t$ of $a_t$. The bit $\kappa_t$ is a quadric: with $a_t=\sum_im_ix_i+2q$ and $m_i=m_i'+2m_i''$, $m_i'\in\{0,1\}$, the integer $\sum_im_i'x_i$ has second bit $e_2$ of the selected coordinates, so $\kappa_t=e_2(x_{\mathrm{supp}\,m'})+m''\cdot x+q$. The degrees sum to $3u+2v$. If $3u+2v<n$, Chevalley-Warning gives a nonzero point of $Z$. So $3u+2v\ge n$, and $\log_2|\Gamma|=2u+v\ge(3u+2v)/2\ge n/2$. $\square$

Each $\mathbb Z_4$ generator costs 2 bits and buys degree 3, against degree 4 for two real quadrics. So $\mu_4$ sieves are worse than real ones: they have $|\Gamma|\ge2^{2n/3}$ if all generators have order 4.

**Proposition 3.2 (exactly $\lceil n/2\rceil$ quadrics).** Let $r=\lceil n/2\rceil$ and let $q_1,\dots,q_r$ be quadrics with $q_i(0)=0$ and only common zero $0$. Then $\Phi=(q_1,\dots,q_r)$ maps onto $\mathbb F_2^r$. So the only $F$ with $F\circ\Phi=\delta_0$ is $\delta_0$ on $\mathbb F_2^r$, and every decomposition of $\delta_0$ inside the group generated by the $(-1)^{q_i}$ is the full $2^r$-term product, with no term omitted.

*Proof.* Let $y\ne0$ in $\mathbb F_2^r$ and $u_1,\dots,u_{r-1}$ a basis of $y^\perp$. The $r-1$ quadrics $u_t\cdot\Phi$ have degree sum at most $2r-2<n$, so they have a nonzero common zero $x$. Then $\Phi(x)\in\{0,y\}$ and $\Phi(x)\ne0$. So $y$ is in the image. The rest: functions of $\Phi$ correspond bijectively to functions on $\mathbb F_2^r$, and all Fourier coefficients of $\delta_0$ on $\mathbb F_2^r$ equal $2^{-r}\ne0$. $\square$

So a decomposition below $2^{\lceil n/2\rceil}$ needs a spectrum that is not a subgroup and spans more than $\lceil n/2\rceil$ dimensions. The same argument shows the image of any $\Phi$ with $\Phi^{-1}(0)=\{0\}$ meets every subspace of codimension less than $n/2$ outside $0$. Theorem 1.4 shows this is not a matter of richness: for odd $n$, the $\lceil n/2\rceil$ quadrics of Theorem 1.4 already resolve all weights and are of the type in Proposition 3.2.

## 4. Weight bits and $T$-type phases

Throughout, $E_j(n)=\mathrm{fs}((-1)^{e_{2^j}})$ on $\mathbb F_2^n$. By Lucas, the binary digits of $|x|$ are $e_{2^j}(x)$.

**Proposition 4.1.** (a) $\frac14E_2(n)\le\mathrm{fs}(\zeta_8^{|x|})\le4E_2(n)$. (b) $(-1)^{e_3}=\frac12\big(1+(-1)^{e_1}+(-1)^{e_2}-(-1)^{e_1+e_2}\big)$ for every $n$. (c) For $n<2^m$, $m\ge3$: $Q(n)\le4\prod_{j=2}^{m-1}(1+E_j(n))$. (d) For $2^j\le n$: $E_j(n)\ge Q(2^j)-1$.

*Proof.* (a) $\zeta_8^{|x|}=\zeta_8^{e_1}i^{e_2}(-1)^{e_4}$ with $e_1,e_2\in\{0,1\}$. Each of $\zeta_8^{\pm e_1},i^{\pm e_2}$ is a combination of $1$ and $(-1)^{e_1}$, resp. $(-1)^{e_2}$, and products of phases are phases, so $\mathrm{fs}(fg)\le\mathrm{fs}(f)\mathrm{fs}(g)$. (b) Lucas gives $e_3=e_1e_2$ mod 2. (c) $\delta_0=\prod_{j<m}\frac12(1+(-1)^{e_{2^j}})$ and the factors $j=0,1$ give 4 terms. (d) Pin all but $2^j$ coordinates to $0$: $e_{2^j}$ becomes $\mathrm{AND}_{2^j}$, and $\delta_{1\cdots1}=\frac12(1-(-1)^{\mathrm{AND}})$ has $\mathrm{fs}\ge Q(2^j)$. $\square$

Clause (c) with (d) cannot beat the tower: the product is at least $4\prod_{j=2}^{m-1}Q(2^j)$, which is $2^{2^{m-1}}$ if $Q(2^j)=2^{2^{j-1}}$, and is reached only if $E_j(n)$ did not grow with $n$. The digits should be treated jointly, as in Theorem 1.5, where all digits share one family of quadrics.

**Proposition 4.2.** Let $f(n)=\mathrm{fs}(\zeta_8^{|x|})$ on $\mathbb F_2^n$. Then $f(1)=2$, $f(2)=3$, and $f(m+2p)\le2^pf(m)$ for $0\le p\le m$. Hence $f(n)\le2^{(n+1)/2}$ for odd $n$ and $f(n)\le3\cdot2^{n/2-1}$ for even $n$.

*Proof.* $f(1)=2$: $\zeta_8^{x}$ is not a multiple of a phase. $f(2)\le3$: on $|x|\in\{0,1,2\}$ the functions $1,i^{|x|},(-1)^{|x|}$ are independent (Vandermonde), so span all functions of $|x|$. $f(2)\ge3$: Let $t=\zeta_8^{|x|}$. $s=1$ fails as $t(01)/t(00)\notin\mu_4$. Suppose $t=\alpha\phi+\beta\phi'$ with phases normalised to $1$ at $00$ and $\phi=(1,u,v,w)$, $u,v\in\mu_4$, $w=\pm uv$ by (N2). Then $t\overline\phi=\alpha+\beta\phi'\overline\phi$ has entries on the unit circle and on the circle of radius $|\beta|$ about $\alpha$, where $\alpha\neq0$ since $t$ is not a phase multiple. So it takes at most two values. Its entries are $1,\zeta_8u,\zeta_8v,iw$, and $\zeta_8u\ne1$. So $iw\in\mu_4$ must equal $1$ and $u=v$. Then $w=-i$, but $w=\pm u^2=\pm1$, a contradiction.

Recursion: in (1.1), $\zeta_8^{|x|}=\zeta_8^{|\Pi(x)|}\prod_{j\le p}i^{\theta_j}$, each $i^{\theta_j}$ is a combination of $1,(-1)^{\theta_j}$, and $\zeta_8^{|\Pi x|}$ is a pullback under the linear map $\Pi$, which takes phases to phases. Induction as in Theorem 1.4 from $f(1),f(2)$: for $n\ge3$ take $m\equiv n\pmod 2$ least with $3m\ge n$. Then $m\le n-2$ for $n\ge3$ ($n=3$: $m=1$; $n=4$: $m=2$), and $p=(n-m)/2\le m$. $\square$

**Proposition 4.3 (reduction to magic tensor powers).** Let $g_b=(-1)^{x_1\cdots x_b}$ on $\mathbb F_2^b$. Then $Q(bp)\le2^p\,\mathrm{fs}(g_b^{\otimes p})$.

*Proof.* Translating, $\mathrm{fs}(\delta_0)=\mathrm{fs}(\delta_{1\cdots1})$, and with $p$ blocks $B$ of size $b$,
$$\delta_{1\cdots1}=\prod_B\tfrac12\big(1-g_b(x_B)\big)=2^{-p}\sum_{S\subseteq\{\text{blocks}\}}(-1)^{|S|}h_S,\qquad h_S=\prod_{B\in S}g_b(x_B).$$
Pinning one coordinate to $0$ in each block outside $S$ turns $g_b^{\otimes p}$ into $g_b^{\otimes|S|}$ on the blocks in $S$, so $\mathrm{fs}(g_b^{\otimes|S|})\le\mathrm{fs}(g_b^{\otimes p})$. A phase on the blocks in $S$ extends to a phase on $\mathbb F_2^{bp}$ not depending on the other blocks, so $\mathrm{fs}(h_S)\le\mathrm{fs}(g_b^{\otimes p})$. Sum over the $2^p$ sets $S$. $\square$

So beating the tower at block size $b$ needs $\mathrm{fs}(g_b^{\otimes p})<2^{(b/2-1)p}$: at $b=3$, rate below $1/2$ per $CCZ$ copy; at $b=4$, rate below $1$ per $CCCZ$ copy. Single copies are nowhere near this ($\mathrm{fs}(g_3)\ge3$, since 2 terms would put $\delta_{111}$ in a 3-term span, against $Q(3)=4$). No such tensor-power saving is known.

Note on pullbacks, used in Proposition 4.2: an exponent is exactly a function $a:\mathbb F_2^n\to\mathbb Z_4$ with $a(0)=0$ and the identity of (N2). Given such $a$, $a(x)=\sum_ia(e_i)x_i+2\sum_{i<j}B(e_i,e_j)x_ix_j$. So $a\circ\Pi$ is an exponent for every $\mathbb F_2$-linear $\Pi$.

## 5. What failed

**Beating $2^{\lceil n/2\rceil}$.** No construction found. Every family tried stops exactly at $2^{\lceil n/2\rceil}$: real product towers, $\mu_4$ sieves (worse, Prop. 3.1), functions of $\lceil n/2\rceil$ quadrics (Prop. 3.2), weight digits (Prop. 4.1(c)), and the weight-resolving quadrics of Theorem 1.4. To beat it for some $n$ it suffices to reach $Q(5)\le5$, $Q(6)\le7$, $Q(7)\le11$ or $Q(8)\le15$, by tensor powers. $Q(5)\le5$ is the first open case.

**Why the $\rho$-splitting stops at $s=5$, $n=5$.** Lemma 2.2 still excludes $\rho=4$ and $\rho=0$. For $\rho\le3$ the proof of Theorem 2.5 needs the reality of $c$, which came from $\mathrm{rank}=s-1$ on $K\setminus0$. At $s=5$, $\dim K\le4$ and $Q(4)=4$, so the five phases may be dependent on $K$, and $c$ may be non-real. At $\rho=3$, $\dim K=2$, and $K$ alone says nothing. Explicit obstruction to the method: on $K\cong\mathbb F_2^4$, the tower $1,X,Y,XY$ plus a fifth phase equal on $K$ to one of the four is consistent with all constraints on $K$.

**Real $n=5$, $s=6$.** The determinant count allows it: $c_j=m_j/8$ with $|m_j|\le3$. Weight patterns $(2,2,1,1,1,1)$ and $(3,1,1,1,1,1)$ with all signs $+$ at $0$ die by hand, but the signed patterns were not finished, so $\mathrm{fs}_{\mathbb R}(\delta_0)\in\{6,7,8\}$ on $\mathbb F_2^5$ remains open.

**Separation by $(t,\text{few quadrics})$.** Before Theorem 1.4 I used the pair map, $t_j=x_a\vee x_b$, which gives $\mathrm{fs}(D^n_k)\le4\cdot2^{\lceil n/2\rceil}$ for $k\le3$ and an $O_k(\log n)$ overhead by perfect hashing. Theorem 1.5 supersedes this, and it is not written here.
