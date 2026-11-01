# M01 note: Phase re-basing

Round 40, line M01, 2026-10-31. Conventions: $\langle f,g\rangle=\mathbb E_x\bar fg$, phases as in S4461, S4462.

Results: Prop 1.1 and Lemma 1.2 (S4540), Theorem 2.3 (S4541), Theorem 3.3 and Corollary 3.4 (S4542), Props 4.1, 4.2, 4.3 (S4543), Theorems 5.1, 5.2 (S4544, S4545), Prop 5.3 (S4546), Prop 7.1 and the table of $\tau$ (S4547). Prop 6.1 has no card.

## 0. Conventions

A *phase* on $\mathbb F_2^n$ is $\phi=c\,i^{Q}$, $|c|=1$, $Q(x)=\sum_ja_jx_j+2\sum_{j<l}b_{jl}x_jx_l$ mod $4$, with $x_j\in\{0,1\}$, $a_j\in\mathbb Z_4$, $b_{jl}\in\mathbb F_2$. Phases are counted up to scalars. A *stabilizer state* is a function of constant modulus on an affine flat, zero elsewhere, whose values on the flat are $t\,c\,i^{Q}$. A full-support stabilizer state is a phase. Three facts are used all the time.

- (P1) A phase takes values in $c\mu_4$. On a stabilizer state, the quotient of two nonzero values lies in $\mu_4$.
- (P2) $\phi(x+h)\overline{\phi(x)}=c_h(-1)^{\lambda_h(x)}$ with $\lambda_h$ linear in $x$. Reason: $(x+h)_j=x_j+h_j-2x_jh_j$ as integers.
- (P3) For an affine form $\ell:\mathbb F_2^n\to\mathbb F_2$, $i^{\ell}$ is a phase, since $\bigoplus_ub_u\equiv\sum_ub_u-2e_2(b)$ mod $4$. Also $\phi^2$ is a scalar times a character, since $Q$ mod $2$ is linear.

**Lemma 0.1.** Let $g=c\,\omega^{q}$ be a phase with $\omega=\pm i$ and $q:\mathbb F_2^n\to\{0,1\}$. Then $q$ is affine.

*Proof.* By (P2), $\omega^{q(x+h)-q(x)}$ lies in $\{c_h,-c_h\}$ for all $x$. If $q(x+h)+q(x)$ were nonconstant in $x$, this set would contain $1$ and one of $\pm i$, which are not $\pm$ each other. So every derivative of $q$ is constant, and $q$ is affine. $\square$

**Warning (W).** A nonempty level set of a phase on $\mathbb F_2^n$ has at least $2^{n-3}$ points. The condition $\phi=c'$ is one linear and one quadratic equation over $\mathbb F_2$, and Warning's second theorem applies. This is the argument in the Description of S4462.

Means: $|\mathbb E p|\in\{0\}\cup\{2^{-\mathrm{rk}/2}\}$ for a phase $p$ with bilinear form of rank $\mathrm{rk}$ (S3505).

## 1. Phases in a span: lines and the ratio criterion

**Proposition 1.1 (two phases).** Let $p$ be a nonconstant phase and $V=\mathrm{span}(1,p)$.

1. If $f=a+bp$ is unimodular with $ab\ne0$, then $p$ takes exactly two values.
2. If $p$ is a function of one nonconstant affine form $\ell$, then $V$ is the space of all functions of $\ell$, it contains exactly the four phases $\omega^\ell$, $\omega\in\mu_4$, and $(1,(-1)^\ell)$ is an orthonormal phase basis, so $\lambda^*(V)=1$.
3. Otherwise $V$ contains exactly the phases $1,p$, and $\lambda^*(V)=1-|\mathbb Ep|\ge\frac12$.

So $\lambda^*\ge\frac12$ for all two-dimensional spans of phases, with equality at $p=(-1)^{x_1x_2}$.

*Proof.* (1) $z\mapsto a+bz$ maps the unit circle to the circle of centre $a\ne0$ and radius $|b|$, which is not the unit circle, so it meets the unit circle in at most two points. So $p$ has at most two values.

(3), (2). Let $f=a+bp$ be a phase with $ab\ne0$. Scale $p$ so that its values are $1,\omega$, $\omega\in\mu_4\setminus\{1\}$, $p=\omega^q$. Then $f$ takes the values $a+b$, $a+b\omega$, which are distinct, and $f=f_0\omega'^q$ with $\omega'\in\mu_4\setminus\{1\}$ by (P1). If $\omega=\omega'=-1$ then $a+b=-(a-b)$, so $a=0$, excluded. So one of $\omega,\omega'$ is $\pm i$, and Lemma 0.1 gives $q$ affine, nonconstant. That is the case of (2), where the claim is immediate from (P3). In the remaining case no such $f$ exists, the phases are $1,p$, and $G$ has eigenvalues $1\pm|\mathbb Ep|$. By S3505, $|\mathbb Ep|\le\frac12$ unless $\mathrm{rk}=1$ and $\mathbb Ep\ne0$. If $\mathrm{rk}=1$, the form is $uu^T$, so by (P2) $p$ is a character times a function of $u\cdot x$, and $\mathbb Ep\ne0$ forces the character to be a function of $u\cdot x$, which is the case of (2). $\square$

**Lemma 1.2 (ratio criterion).** Let $\phi_1,\dots,\phi_s$ be pairwise non-proportional unimodular functions.

1. If the $s^2-s+1$ functions $1$, $\bar\phi_j\phi_l$ ($j\ne l$) are linearly independent, then every unimodular function in $\mathrm{span}(\phi_j)$ is a scalar multiple of some $\phi_j$.
2. If the $\phi_j$ are real, the $\binom s2+1$ functions $1$, $\phi_j\phi_l$ ($j<l$) are linearly independent, and no $\phi_j\phi_l$ is $\pm(-1)^\ell$ with $\ell$ affine, then every phase in the span is a scalar multiple of some $\phi_j$.

*Proof.* Let $f=\sum c_j\phi_j$ with $|f|=1$. (1) $1=|f|^2=\sum|c_j|^2+\sum_{j\ne l}\bar c_jc_l\bar\phi_j\phi_l$, so $\bar c_jc_l=0$ for $j\ne l$. (2) Now the identity reads $1=\sum|c_j|^2+\sum_{j<l}2\mathrm{Re}(\bar c_jc_l)\phi_j\phi_l$, so the $c_j$ are pairwise perpendicular in $\mathbb R^2$, and at most two are nonzero, say $f=c_1\phi_1(1+ir\phi_1\phi_2)$ with $r\in\mathbb R\setminus\{0\}$. Since $\phi_1\phi_2$ is nonconstant, the ratio of the two values of $f\bar\phi_1$ is $(1+ir)/(1-ir)\ne-1$. If $f$ is a phase, this ratio is $\pm i$, and Lemma 0.1 applied to $f\bar\phi_1$ makes $\phi_1\phi_2$ of the excluded form. $\square$

**Remark.** The hypothesis fails on one bit for $1,i^x,(-i)^x$, where the ratio $(-1)^x$ occurs twice, and that is the source of the extra phases in S4461. It is sufficient, not necessary: on the gadget of Section 3 the list has the relation $e_2(\chi)-2e_1(\chi)-3=0$ among $1,\chi_j,\chi_j\chi_l$, yet there are no extra phases. Generic lists are closed: if the means of all $\bar\phi_j\phi_l$ and of all $\bar\phi_j\phi_l\phi_{j'}\bar\phi_{l'}$, for distinct ordered pairs $(j,l)\ne(j',l')$, have modulus below $s^{-2}$, Gershgorin gives the independence in (1).

**Number of phases.** Three benchmark counts for a span of dimension $s$. A closed span: $s$. The chain space $C_L$ of Section 2 contains at least $3L+1=3s-2$ phases, namely $\psi_{k}$, $B_k$, $e_k$. The span of $1,Z_1,\dots,Z_{s-1}$ contains exactly $s^2$: a phase has Walsh support an affine flat, and here the flats are points and pairs, and each pair carries two phases beyond its two characters. The whole space on $m$ bits has $s=2^m$ and at least $2^{m(m-1)/2}$ real phases, $s^{(\log_2s-1)/2}$. Trivially, a phase in $V$ is determined by its values on $s$ suitable points, so the number is at most $4^{s-1}$. I do not know if it can be superquasipolynomial.

## 2. The two-arm chain: a closed span with $\lambda^*=2^{-s/2}$

**Setting.** Put $\alpha=\frac{1-i}2$, $\beta=\frac{1+i}2=\bar\alpha$, so $\alpha+\beta=1$, $\alpha-\beta=-i$, $|\alpha|^2=\frac12$. On $\mathbb F_2^L$ let $\psi_k=i^{x_1+\dots+x_k}$ (integer sum), $\psi_0=1$, and $B_k=\psi_{k-1}(-i)^{x_k}$ as in S4461(1). Let $A_L=\mathrm{span}(B_1,\dots,B_L)$, $C_L=\mathrm{span}(1,B_1,\dots,B_L)$, $e_0=1$, $e_k=\psi_{k-1}(-1)^{x_k}$.

**Lemma 2.1.**

1. $(\psi_L,B_1,\dots,B_L)$ is orthonormal.
2. $1=\alpha^L\psi_L+\beta\sum_{k\le L}\alpha^{k-1}B_k$, so $\psi_L\in C_L$, $\dim C_L=L+1$, $A_L=C_L\cap\psi_L^\perp$, $1\notin A_L$.
3. $\mathbb EB_k=\beta^{k-1}\alpha$, $\mathbb E\psi_L=\beta^L$. The projection of $1$ on $A_L$ is $u=\beta\sum_k\alpha^{k-1}B_k$, with $\|u\|^2=\mathbb Eu=1-2^{-L}$.
4. $(e_0,\dots,e_L)$ is an orthonormal basis of $C_L$.
5. The only characters in $C_L$ are $1$ and $Z_1=(-1)^{x_1}$. For a nonconstant character $\chi$, $A_L\cap\mathrm{span}(1,\chi)$ is $\mathbb CB_1$ if $\chi=Z_1$, and is $0$ otherwise.

*Proof.* (1) For $j<k$, $\bar B_jB_k$ contains the factor $i^{2x_j}=(-1)^{x_j}$ and no other $x_j$, so it has mean $0$. Likewise $\bar\psi_LB_k$ contains $(-i)^{2x_k}=(-1)^{x_k}$.

(2) $\alpha i^x+\beta(-i)^x=1$ at $x=0,1$. Multiply by $\psi_{k-1}$: $\psi_{k-1}=\alpha\psi_k+\beta B_k$. Iterate from $k=1$. The rest follows from (1), since $\langle\psi_L,1\rangle=\bar\beta^L\ne0$.

(3) Independence of the bits, and $\langle B_k,1\rangle=\overline{\mathbb EB_k}=\alpha^{k-1}\beta$. Then $\|u\|^2=\sum_k\frac12 2^{-(k-1)}=1-2^{-L}$, and $\mathbb Eu=\langle1,u\rangle=\|u\|^2$.

(4) By (2) with smaller $L$, all $\psi_k\in C_L$. As $(-1)^x=(i^x-\beta)/\alpha$, $e_k=(\psi_k-\beta\psi_{k-1})/\alpha\in C_L$. For $j<k$, $\bar e_je_k$ contains the factor $(-1)^{x_k}$ alone.

(5) Let $\chi=(-1)^{\sum_{j\in T}x_j}$, $T\ne\emptyset$, $m=\max T$. If $k\ne m$ then $\langle e_k,\chi\rangle=0$: for $k>m$ the bit $x_k$ occurs in $e_k$ through $(-1)^{x_k}$ only, for $k<m$ the bit $x_m$ occurs through $\chi$ only, for $k=0$ the mean of $\chi$ is $0$. And $|\langle e_m,\chi\rangle|=2^{-(m-1)/2}$. So $\chi\in C_L$ forces $m=1$. If $a\in A_L\cap\mathrm{span}(1,\chi)$ is nonzero, it is nonconstant by (2), so $\chi\in C_L$, $\chi=Z_1$. Now $B_1=\alpha+\beta Z_1\in A_L$ and $1\notin A_L$, so the intersection is the line $\mathbb CB_1$. $\square$

**Proposition 2.2 (stabilizer states in $A_L$).** Every stabilizer state in $A_L$ is a scalar multiple of some $B_k$.

*Proof.* Induction on $L$; $L=1$ is trivial. Let $f=g+cB_L$ be a stabilizer state with $g\in A_{L-1}$, a function of $x'=(x_1,\dots,x_{L-1})$. If $c=0$, use induction, since $f$ does not depend on $x_L$. Let $c\ne0$ and $h=g\bar\psi_{L-1}$. Then $f(x',0)\bar\psi_{L-1}(x')=h(x')+c$, $f(x',1)\bar\psi_{L-1}(x')=h(x')-ic$, and $\mathbb Eh=\langle\psi_{L-1},g\rangle=0$ by Lemma 2.1(1). Let $t$ be the modulus of $f$ on its support. Fix $x'$ and put $p=h+c$, $q=h-ic$, so $p-q=c(1+i)\ne0$. One of three things happens.

- $q=0$: $h=ic$, $t=|p|=\sqrt2|c|$.
- $p=0$: $h=-c$, $t=\sqrt2|c|$.
- $p,q\ne0$: by (P1) $q=\omega p$, $\omega\in\mu_4\setminus\{1\}$, so $p=c(1+i)/(1-\omega)$. For $\omega=-1$: $h=c\frac{i-1}2$, $t=|c|/\sqrt2$. For $\omega=i$: $p=ic$, $h=c(i-1)$, $t=|c|$. For $\omega=-i$: $p=c$, $h=0$, $t=|c|$.

As $t$ is one number, one of three cases holds for all $x'$. If $t=\sqrt2|c|$, $h\in\{ic,-c\}$, and $\mathbb Eh=c(iP-(1-P))\ne0$. If $t=|c|/\sqrt2$, $h$ is a nonzero constant. If $t=|c|$, $h\in\{0,c(i-1)\}$ and $\mathbb Eh=0$ gives $h\equiv0$, so $g=0$ and $f=cB_L$. $\square$

**Setting of the theorem.** On $\mathbb F_2^{L}\times\mathbb F_2^{L}$ with variables $(x,y)$ let $V_L=A_L(x)+A_L(y)$, $F_L=\{B_k(x)\}\cup\{B_k(y)\}$, $W_L=C_L(x)+C_L(y)$, $\sigma=B_1(x)-B_1(y)$. So $s=|F_L|=2L$.

**Theorem 2.3.**

1. $\dim V_L=2L$, and the Gram matrix of $F_L$ has eigenvalues $2^{-L}$, $2-2^{-L}$, and $1$ with multiplicity $2L-2$.
2. The phases in $V_L$ are exactly the $2L$ elements of $F_L$, up to scalars. So $F_L$ is the only phase basis, and $\lambda^*(V_L)=2^{-L}=2^{-s/2}$.
3. The stabilizer rays in $V_L$ are exactly those of $F_L$ and $\sigma$, and $\sigma$ is supported on $\{x_1+y_1=1\}$. Every stabilizer basis of $V_L$ has $\lambda_{\min}\le2^{1-L}$.
4. $W_L$ has the orthonormal phase basis $(1,e_k(x),e_k(y))_{k\le L}$, $\dim W_L=2L+1$, and $V_L$ is a hyperplane of $W_L$. So $\xi(v)\le(2L+1)\|v\|^2$ on $V_L$, in the normalisation of S2301.

*Proof.* (1) $A_L(x)\cap A_L(y)$ consists of constants, so it is $0$ by Lemma 2.1(2). Within each arm the $B_k$ are orthonormal. Across, $\langle B_k(x),B_l(y)\rangle=\overline{w_k}w_l$ with $w_k=\mathbb EB_k$, a rank one matrix $M$ of norm $\sum_k|w_k|^2=1-2^{-L}$. The eigenvalues of $\begin{pmatrix}I&M\\M^*&I\end{pmatrix}$ are $1\pm\sigma_i(M)$.

(2) Let $f=a(x)+a'(y)$ be a phase, $a,a'$ in the two arms. If $a$ is constant then $a=0$ by Lemma 2.1(2), and $f=a'$ is in $F_L$ up to a scalar by Prop 2.2. The same holds if $a'$ is constant. Suppose both are nonconstant. For $y_1,y_2$ with $a'(y_1)\ne a'(y_2)$, all values of $a$ lie on two distinct unit circles, so $a$ takes exactly two values, and likewise $a'$. Write $a=\mu+\nu g$, $a'=\mu'+\nu'g'$ with $g,g'$ nonconstant $\pm1$-valued, $\nu,\nu'\ne0$. The four numbers $(\mu+\mu')\pm\nu\pm\nu'$ are all values of $f$, so they lie in a square $c\mu_4$. If $\nu=\pm\nu'$, three of them are distinct and collinear, which is impossible for vertices of a square. So they are the four vertices of the square, their mean is $\mu+\mu'=0$, and the parallelogram with sides $2\nu,2\nu'$ is the square, so $\nu'=\pm i\nu$.

Fix $y_0$. The phase $p=f(\cdot,y_0)=\nu g+\nu'g'(y_0)$ takes two values with quotient $\pm i$. By Lemma 0.1, $g=\pm\chi$ with $\chi$ a nonconstant character. So $a\in A_L\cap\mathrm{span}(1,\chi)$, and Lemma 2.1(5) gives $\chi=Z_1$, $a=\kappa B_1(x)=\kappa\alpha+\kappa\beta Z_1$. Likewise $a'=\kappa'B_1(y)$. Then $\mu'=-\mu$ gives $\kappa'=-\kappa$, so $\nu'=\pm\nu$, contradicting $\nu'=\pm i\nu$.

(3) Let $f=a(x)+a'(y)$ be a stabilizer state with proper support $D$, a flat. If $a$ or $a'$ is constant, then as before $f$ is an element of $A_L(x)\cup A_L(y)$, and Prop 2.2 applies. Suppose both are nonconstant. For $y$ put $D_y=\{x:(x,y)\in D\}$. If $D_y=\emptyset$, then $a\equiv-a'(y)$ is constant, excluded. So all $D_y$ are translates of one linear subspace $D^0$, and $D^0\ne\mathbb F_2^L$, or else $D$ would be everything. On the complement of $D_y$, $a=-a'(y)$. Taking $y_1,y_2$ with $a'(y_1)\ne a'(y_2)$, the complements are disjoint, so $D_{y_1}\cup D_{y_2}$ is everything, $D^0$ is a hyperplane, and $a$ is constant on each of its two cosets. So $a\in\mathrm{span}(1,\chi)$, and $a=\kappa B_1(x)$ by Lemma 2.1(5). Likewise $a'=\kappa'B_1(y)$. The value sets obey $\{\kappa,-i\kappa\}=\{-\kappa',i\kappa'\}$, and $\kappa=i\kappa'$, $-i\kappa=-\kappa'$ is inconsistent, so $\kappa'=-\kappa$ and $f=\kappa\sigma$. Direct evaluation: $\sigma=0$ if $x_1=y_1$, and $\sigma=\pm(1+i)$ otherwise. So $\sigma$ is a stabilizer state, with $\|\sigma\|^2=1$.

Since $\sigma,B_1(x),B_1(y)$ are dependent, a stabilizer basis other than $F_L$ is $F_L$ with one of $B_1(x),B_1(y)$ replaced by $\sigma$. Let $n=u(x)-u(y)$. Then $\|n\|^2=2\|u\|^2-2\|u\|^4=2^{1-L}(1-2^{-L})$, using $\langle u(x),u(y)\rangle=\mathbb E\bar u\,\mathbb Eu$. In the replaced basis $n=\beta\sigma+\beta\sum_{k\ge2}\alpha^{k-1}(B_k(x)-B_k(y))$, with coefficient norm squared $\frac32-2^{1-L}$. This is at least $1$ for $L\ge2$, so $\lambda_{\min}\le\|n\|^2\le2^{1-L}$. At $L=1$ all three pairs of rays have overlap $\frac12$, so $\lambda_{\min}=\frac12$.

(4) Lemma 2.1(4): the $e_k$ have mean $0$ for $k\ge1$, so $e_k(x)\perp e_l(y)$. $\dim W_L=2L+1$. For $\xi$ expand in this orthonormal stabilizer basis and use Cauchy-Schwarz. $\square$

**Corollary 2.4.** No bound $\lambda^*(V)\ge2^{-s^c}$, $c<1$, holds for all spans, nor for stabilizer bases of $V$. The same example is in the class of product phases of S4498(3). Yet $\xi_{V_L}\le s+1$: the conclusion wanted in the brief holds on $V_L$, through a superspace of dimension $s+1$, and no phase basis of $V_L$ sees it.

**Tests.** $L=1$, $s=2$: $F_1=\{(-i)^{x},(-i)^{y}\}$, ratio values $\{1,i,-i\}$, mean $\frac12$, $\lambda=\frac12$, as in Prop 1.1. Unbalanced arms $L\ne L'$: the proof of (2) is unchanged, and $\lambda_{\min}=1-\sqrt{(1-2^{-L})(1-2^{-L'})}$, which handles odd $s$. Three arms: two small eigenvalues of size about $2^{-L}$ with $s=3L$, so two arms is the best shape in this family.

**Why this shape.** A near-dependency among phases completed by a single phase puts that phase in the span, which is how S4461 re-bases. Here the near-dependency $u(x)-u(y)$ is completed by $\psi_L(x)-\psi_L(y)$, a difference of two phases, neither in $V_L$. The hub $1$ is not in $V_L$. The mechanism is that $1$ is close to both arms.

## 3. The gadget of S4532: exact Gram matrix, only seven phases

**Setting.** Let $\omega_j=(-1)^{q_j}$ be the seven phases of S4532, $f_j=q_j+q_6$ and $\chi_j=(-1)^{f_j}=\omega_j\omega_6$ for $j\in J=\{1,2,3,4,5,7\}$. Multiplying by $\omega_6$ is an isometry that permutes phases and stabilizer states, so we work with $\mathcal V=\mathrm{span}(1,\chi_j:j\in J)$ and $\omega_6\leftrightarrow1$. S4532 reads $\sum_{j\in J}\chi_j=8\delta_0-2$. So for $x\ne0$ exactly two of the $f_j$ vanish at $x$. Let $P(x)\subset J$ be that pair, and $n_P=\#\{x\ne0:P(x)=P\}$. Put $X=\{1,2,5\}$, $Y=\{3,4,7\}$.

Explicitly, with $(a,b,c,d,e,g)=(x_0,\dots,x_5)$: $f_5=a+c+ac$; $f_2=c+e+g+cg+eg$; $f_1=a+b+d+e+ab+ad+ae+bd+be$; $f_3=b+c+d+e+g+ac+ae+ag+bc+bd+be+bg+cd+cg+de+dg$; $f_4=a+b+c+d+e+g+ab+ae+ag+bd+bg+ce+de+eg$; $f_7=a+b+d+g+ad+ae+bc+bd+cd+ce+dg$.

**Table of $P(x)$.** Rows $(a,c)$, columns $(b,d,e,g)$ in binary order $0000,0001,\dots,1111$. An entry $37$ means $P=\{3,7\}$.

| $(a,c)$ | 0000 | 0001 | 0010 | 0011 | 0100 | 0101 | 0110 | 0111 | 1000 | 1001 | 1010 | 1011 | 1100 | 1101 | 1110 | 1111 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 00 | $x=0$ | 15 | 57 | 35 | 25 | 45 | 15 | 15 | 25 | 57 | 45 | 57 | 25 | 35 | 35 | 45 |
| 10 | 23 | 37 | 37 | 34 | 24 | 34 | 37 | 47 | 27 | 34 | 13 | 17 | 12 | 14 | 47 | 47 |
| 01 | 17 | 14 | 23 | 37 | 47 | 37 | 12 | 13 | 47 | 34 | 24 | 37 | 34 | 34 | 27 | 47 |
| 11 | 34 | 47 | 23 | 47 | 37 | 37 | 27 | 47 | 34 | 37 | 12 | 17 | 14 | 13 | 24 | 34 |

Computed by hand from the $f_j$; three entries (slices 11, 01, 10) were rechecked from the $q_j$ directly. On the row $00$, $F$ is constant on the five punctured planes of a spread of $\mathbb F_2^4$, and $P\ni5$ there.

**Proposition 3.1.** All $15$ pairs occur. $n_P=9$ for $P\subset Y$, and $n_P=3$ for the other twelve pairs. Hence: $\mathbb E\chi_j=-\frac12$ for $j\in X$, $\mathbb E\chi_j=-\frac18$ for $j\in Y$; $\mathbb E\chi_j\chi_l=\frac14$ for $j\ne l$ in $X$, and $-\frac18$ for all other pairs $j\ne l$. The Gram matrix $G$ of $(1,\chi_j)$ has eigenvalues $\frac34$ (twice), $\frac98$ (twice), and $t/8$ for the three roots $t$ of $t^3-26t^2+156t-108$. In particular $\lambda_{\min}(G)=0.09928\ldots$ (as stated in S4532).

*Proof.* The counts are read off the table. With $z_j=\#\{x:f_j(x)=0\}=1+\sum_{P\ni j}n_P$: $z_j=16$ on $X$, $z_j=28$ on $Y$. Then $\mathbb E\chi_j=(2z_j-64)/64$, and $64\,\mathbb E\chi_j\chi_l=64-2(z_j-1)-2(z_l-1)+4n_{\{j,l\}}$. The sum-zero vectors on $X$ and on $Y$ are eigenvectors with eigenvalues $\frac34$, $\frac98$. On the span of $e_0$, $\mathbf 1_X/\sqrt3$, $\mathbf 1_Y/\sqrt3$, $8G$ is $\begin{pmatrix}8&-4\sqrt3&-\sqrt3\\-4\sqrt3&12&-3\\-\sqrt3&-3&6\end{pmatrix}$, with trace $26$, second invariant $156$, determinant $108$. $\square$

*Checks.* $Gc=\mathbf 1$ for $c=(16,8,\dots,8)$, which is $64\delta_0=16+8\sum\chi_j$: row $0$ is $16-15=1$, row $X$ is $-8+9=1$, row $Y$ is $-2+3=1$. And $\mathbf 1^TG^{-1}\mathbf 1=64$, as S4460(c) requires. Also $\sum_{j<l}\mathbb E\chi_j\chi_l=\frac34-\frac98-\frac38=-\frac34$, and from $e_2(\chi)=16\delta_0-1$ the same value.

**Parametrisation.** A function $v=u+\sum_jv_j\chi_j$ equals $\rho\circ P$ off $0$, where for $P=\{a,b\}$ one has $\rho(P)=u'+w_a+w_b$, with $w_j=2v_j$, $u'=u-\sum v_j$; and $v(0)=u'+\sum_jw_j$. Put $y_j=w_j+u'/2$. Then $\rho(\{a,b\})=y_a+y_b$, and $v(0)$ is a free parameter once $y$ is given, since $v(0)=\sum_jy_j-2u'$.

**Lemma 3.2.** Let $\Sigma=\{0,\pm1,\pm i\}$ and $y\in\mathbb C^6$ with $y_a+y_b\in\Sigma$ for all $a\ne b$. Up to a factor in $\mu_4$ and a permutation, $y$ is one of

- (A) $(0,0,0,0,0,0)$;
- (B) $(1,0,0,0,0,0)$;
- (C) $(1,-1,0,0,0,0)$;
- (D) $\frac12$ on $p$ places, $-\frac12$ on $6-p$ places, $3\le p\le6$;
- (E) $\frac12$ on five places and $\zeta$ on one, $\zeta\in\{-\frac32,-\frac12+i,-\frac12-i\}$;
- (F) $\frac12$ on four places, $-\frac12+i$ and $-\frac12-i$ on the other two.

*Proof.* $m_a=2y_a=(y_a+y_b)+(y_a+y_c)-(y_b+y_c)\in\mathbb Z[i]$, $|m_a|\le3$, and $m_a+m_b\in2\Sigma$, so all $m_a$ are congruent mod $2$. Equal values $m_a=m_b$ force $m_a\in\Sigma$.

Class $1+i$: $m\in\{\pm1\pm i\}$, not in $\Sigma$, so the $m_a$ are six distinct values among four, impossible.

Class $0$: $v=m/2\in\{0,\pm1,\pm i,\pm1\pm i\}$, nonzero values are not repeated. If some $v_a=0$, the others are in $\Sigma$, and two nonzero ones sum to an element of $\Sigma$ only if they are $\epsilon,-\epsilon$. That gives (A), (B), (C). If no $v_a=0$, there are six distinct nonzero values. In the graph on the eight values, joining $v,v'$ when $v+v'\in\Sigma$, each vertex has degree $3$, so there is no $6$-clique.

Class $1$ (class $i$ is the same after multiplying by $i$): $y\in\{\pm\frac12,\pm\frac32,\pm\frac12\pm i\}$, and only $\pm\frac12$ may repeat. Write $a=\frac12$, $b=-\frac12$. The pairs with sum in $\Sigma$ are $ab$, $aa$, $bb$, $a(-\frac32)$, $b(\frac32)$, $(\frac32)(-\frac32)$, $a(-\frac12\pm i)$, $b(\frac12\pm i)$, $(\frac12+i)(\frac12-i)$, $(-\frac12+i)(-\frac12-i)$, $(\frac12+i)(-\frac12-i)$, $(\frac12-i)(-\frac12+i)$. No value other than $a,b$ is compatible with both $a$ and $b$. If both occur we get (D). If only $a$ occurs, the rest is a clique in $\{-\frac32,-\frac12\pm i\}$, where only $-\frac12\pm i$ are compatible. That gives (D) with $p=6$, (E), (F). If only $b$ occurs, multiply by $-1$. If neither occurs, we need a $6$-clique among the other six values, and $\frac32$ has only one neighbour among them. $\square$

**Theorem 3.3.** The stabilizer rays in $\mathcal V$ are exactly the seven phases $1,\chi_j$, the point $\delta_0$, and the three indicators $\mathbf 1_{D_a}=\frac{1+\chi_a}2$, $a\in X$, of the four-dimensional flats $D_a=\{f_a=0\}$. In particular $\mathrm{span}(\omega_1,\dots,\omega_7)$ contains exactly seven phases, and $\lambda^*=\lambda_{\min}(G)=0.09928\ldots$

*Proof.* Let $v\ne0$ be a stabilizer state, scaled so that its nonzero values are in $\mu_4$. All pairs occur, so $y$ is as in Lemma 3.2. Let $\rho_0=v(0)\in\Sigma$. Let $E_a=\{x\ne0:a\in P(x)\}$, of size $15$ on $X$ and $27$ on $Y$.

*No zeros off $0$:* (D) with $p=6$, (E), (F). If $\rho_0=0$ the support has $63$ points, not a flat. So $v$ is a phase. In (D) $v$ is constant off $0$. If $v(0)$ differs, $\{0\}$ is a level set, against (W). So $v$ is constant. In (E), with $a$ the place carrying $\zeta$, $v=1$ on $\{x\ne0\}\setminus E_a$, and $v=z_1:=\frac12+\zeta\in\{-1,\pm i\}$ on $E_a$. By (W), $\rho_0\in\{1,z_1\}$. If $\rho_0=z_1$ then $v$ is a function of $\chi_a$, so $v\in\mathrm{span}(1,\chi_a)$. Since $\mathbb E\chi_a\notin\{0,\pm1\}$, $\chi_a$ is not $\pm$ a character, so Prop 1.1(3) applies and $v=-\chi_a$. If $\rho_0=1$, $v$ is two-valued with level set $E_a$ of odd size. For $z_1=\pm i$, Lemma 0.1 makes $\mathbf 1_{E_a}$ affine, of size $0,32,64$. For $z_1=-1$, $\mathbf 1_{E_a}$ has degree at most $2$, hence even weight. Both are false.

In (F), let $a,d$ carry $-\frac12\pm i$. Off $0$, $v=c(\chi_a+i\chi_d)$ with $c=\frac{i-1}2$, up to swapping, and so $v^2=\chi_a\chi_d$ off $0$. By (P3), $v^2=\kappa(-1)^\ell$ with $\ell$ linear, and $\kappa=\pm1$ since $v^2$ is $\pm1$ off $0$. So two functions $(-1)^{\deg\le2}$ agree off one point, hence everywhere, since a polynomial of degree at most $2$ on six variables has even weight. So $\chi_a\chi_d$ would have mean $0$ or $\pm1$, against Prop 3.1.

*Zeros off $0$:* (A), (B), (C), (D) with $p\le5$. The support has size $\sigma+[\rho_0\ne0]$, where $\sigma$ is the number of $x\ne0$ with $\rho\ne0$. (A): $\sigma=0$, $v=\delta_0$. (B): $\sigma=|E_a|$, so we need $\sigma+1=16$, $a\in X$, $v=\mathbf 1_{D_a}$ by (W) on the flat. That $D_a$ is a flat: $\mathbb E\chi_a=-\frac12$ means rank $2$ and $f_a=1+\ell\ell'$. (C): $\sigma=|E_a|+|E_b|-2n_{ab}\in\{24,36\}$. (D), $p=5$: $\sigma=63-|E_a|\in\{48,36\}$. $p=4$, with $B$ the pair carrying $-\frac12$: $\sigma=\sum_{P\subset A}n_P+n_B\in\{27,39\}$. $p=3$: $\sigma\in\{24,36\}$. None of these, nor these plus one, is a power of $2$. $\square$

**Corollary 3.4 (S0137(a), rigidity).** Let $V^{(j)}=\mathrm{span}(\omega_l:l\ne j)$. Each contains exactly its six phases. Since all coefficients of $\delta_0$ are nonzero, $\delta_0\notin V^{(j)}$. And $\mathbf 1_{D_a}\in V^{(j)}$ iff $j\notin\{6,a\}$. So $V^{(6)}$ has exactly six stabilizer rays, so it is rigid in the sense of S0120, and $V^{(j)}$ has eight rays for $j\in X$ and nine for $j\in Y$, so these are not rigid. The values are $\lambda^*(V^{(6)})=\frac{9-3\sqrt2}8\approx0.595$; for $j\in X$, $\lambda^*\approx0.176$, $8\lambda^*$ the least root of $t^3-24t^2+147t-162$; for $j\in Y$, $\lambda^*\approx0.192$, $8\lambda^*$ the least root of $t^3-27t^2+180t-216$.

So the gadget minus a phase is well conditioned and closed: no tiny $\lambda^*$ comes from there. For the tensor powers, $K\le s/\lambda$ and S4532 give $\lambda^*(V_t)\le(7/64)^t$ for any phase basis, against $0.09928^t$ for the product basis. So $\theta\ge\log_7(64/7)=1.137$, and at most $1.187$ on this family.

## 4. Down-sets: the list is polynomially conditioned

**Proposition 4.1.** In the setting of S4464(2): $Y_i$ blocks, $p_i$ a nonconstant phase on $Y_i$ with mean $m_i$, $\phi_T=\prod_{i\in T}p_i$, $\Delta$ a nonempty down-set, $s=|\Delta|$. Then the Gram matrix $G$ of $(\phi_T)_{T\in\Delta}$ has
$$\lambda_{\min}(G)\ \ge\ \Big(\sum_{U\in\Delta}\prod_{i\in U}\frac{1+|m_i|^2}{1-|m_i|^2}\Big)^{-1}\ \ge\ \Big(\sum_{U\in\Delta}3^{|U|}\Big)^{-1}\ \ge\ s^{-2}.$$

*Proof.* $|m_i|^2\le\frac12$, as a nonconstant phase has mean of modulus at most $2^{-1/2}$ (S3505). Let $\sigma_i^2=1-|m_i|^2$ and $u_i=(p_i-m_i)/\sigma_i$. The $u_U=\prod_{i\in U}u_i$ are orthonormal, and for $U\in\Delta$
$$u_U=\sigma^{-U}\sum_{T\subseteq U}(-m)^{U\setminus T}\phi_T,$$
where all $T\subseteq U$ lie in $\Delta$. Also $\phi_T$ is a combination of the $u_U$, $U\subseteq T$, so $(u_U)_{U\in\Delta}$ is an orthonormal basis of the span. Let $f=\sum_Tc_T\phi_T=\sum_Ud_Uu_U$, so $\|f\|^2=\|d\|^2$. Substituting, and using linear independence, $c_T=\sum_{U\supseteq T}d_U\sigma^{-U}(-m)^{U\setminus T}$. By Cauchy-Schwarz,
$$\|c\|^2\le\|d\|^2\sum_{U}\sum_{T\subseteq U}\sigma^{-2U}|m|^{2(U\setminus T)}=\|f\|^2\sum_{U\in\Delta}\prod_{i\in U}\frac{1+|m_i|^2}{\sigma_i^2}.$$
Then $(1+t)/(1-t)\le3$ for $t\le\frac12$, and the last inequality is S4464(2). $\square$

*Tests.* $s=2$: the bound is $(1-|m|^2)/2\le1-|m|$. The full cube with $|m_i|=2^{-1/2}$: true value $(1-2^{-1/2})^{\log_2s}=s^{-1.77}$, as in S1365(i). So on down-sets the given list is already polynomially conditioned, with no re-basing, and the exponent $\theta\le2$ agrees with $K\le s^2$ up to the factor $s$ of $K\le s/\lambda$.

**Proposition 4.2 (complexes over independent letters).** Let $Y_1,\dots,Y_m$ be blocks, $L_j$ a list of nonconstant phases on $Y_j$ such that the Gram matrix of $(1,L_j)$ has least eigenvalue at least $\lambda_0>0$. Let $\Delta$ be a finite family of partial words $w$, with support $T(w)\subseteq[m]$ and $w_j\in L_j$ for $j\in T(w)$, closed under restriction of $w$ to subsets of $T(w)$, $s=|\Delta|$, and $\phi_w=\prod_{j\in T(w)}w_j$. Then
$$\lambda_{\min}\big(G(\phi_w)_{w\in\Delta}\big)\ge s^{-\log_2(3/2)-\log_2(1/\lambda_0)-1}.$$
So $\lambda^*(\mathrm{span}\,\phi_w)\ge s^{-O(1)}$ for bounded alphabets with $\lambda_0$ bounded below.

*Proof.* For a letter $\ell$ let $m_\ell=\mathbb E\ell$, $a_\ell=\ell-m_\ell$, and $a_w=\prod_{j\in T(w)}a_{w_j}$. Then $a_w=\sum_{w'\le w}\prod_{j\in T(w)\setminus T(w')}(-m_{w_j})\phi_{w'}$, with $w'\le w$ meaning restriction, and conversely. So the $a_w$ form a basis of the span. If $T(w)\ne T(w')$ then $a_w\perp a_{w'}$, since $a_\ell$ has mean $0$ on its block. For fixed support $T$ the Gram matrix of the $a_w$ is a principal submatrix of $\bigotimes_{j\in T}G_j^0$, where $G_j^0$ is the Gram matrix of the $a_\ell$, $\ell\in L_j$. This is the Schur complement of the entry $1$ in the Gram matrix of $(1,L_j)$, so $\lambda_{\min}(G^0_j)\ge\lambda_0$. A word with support of size $t$ has $2^t$ restrictions in $\Delta$, so $t\le\log_2s$, and the least eigenvalue on support $T$ is at least $\lambda_0^{\log_2s}$. Thus $f=\sum_wd_wa_w$ has $\|f\|^2\ge\lambda_0^{\log_2s}\|d\|^2$. The coefficients of $f$ in the $\phi$ are $c_{w'}=\sum_{w\ge w'}d_w\prod_{j\in T(w)\setminus T(w')}(-m_{w_j})$, so by Cauchy-Schwarz $\|c\|^2\le\|d\|^2\sum_{w}\sum_{w'\le w}\prod_{j\in T(w)\setminus T(w')}|m_{w_j}|^2=\|d\|^2\sum_w\prod_{j\in T(w)}(1+|m_{w_j}|^2)\le\|d\|^2s(3/2)^{\log_2s}$. $\square$

**Proposition 4.3 (down-sets in products of trees).** Let $T_1,\dots,T_r$ be rooted trees. To each edge $e$ of each tree assign a nonconstant phase $\pi_e$ on its own block, all blocks pairwise disjoint, with mean $m_e$. For a vertex $v$ of $T_i$ let $\phi_{i,v}$ be the product of $\pi_e$ along the path from the root to $v$. Order $\prod_iT_i$ by the coordinatewise ancestor relation, let $\Delta$ be a nonempty down-set, $s=|\Delta|$, and $\phi_w=\prod_i\phi_{i,w_i}$. For $w\in\Delta$ let $N(w)=\{i:w_i\text{ is not the root}\}$ and $e_i(w)$ the edge from $w_i$ to its parent. Then the $\phi_w$ are linearly independent, and
$$\lambda_{\min}\ge\Big(\sum_{w\in\Delta}\prod_{i\in N(w)}\frac{1+|m_{e_i(w)}|^2}{1-|m_{e_i(w)}|^2}\Big)^{-1}\ge\Big(\sum_{w\in\Delta}3^{|N(w)|}\Big)^{-1}\ge s^{-1-\log_23}.$$
For one tree, $r=1$, this is $\lambda_{\min}\ge1/(3s-2)$. Prop 4.1 is the case where all trees have one edge.

*Proof.* In one tree let $p(v)$ be the parent of $v$, $e$ the edge, $\sigma_e^2=1-|m_e|^2$, and $u_{v}=(\phi_{v}-m_e\phi_{p(v)})/\sigma_e=\phi_{p(v)}(\pi_e-m_e)/\sigma_e$, $u_{\mathrm{root}}=1$. These are orthonormal. For $v\ne v'$, say $v'$ is not an ancestor of $v$. Then the block of the edge above $v'$ occurs in $u_{v'}$ through a mean-zero factor, and does not occur in $u_v$. Also $\|u_v\|=1$, since $\phi_{p(v)}$ is unimodular. Each $\phi_v$ is a combination of $u_{v'}$ with $v'$ an ancestor of $v$ or $v$ itself. Products over $i$ give orthonormal $u_w$, and for $w\in\Delta$
$$u_w=\prod_{i\in N(w)}\sigma_{e_i(w)}^{-1}\ \sum_{S\subseteq N(w)}\ \prod_{i\in S}(-m_{e_i(w)})\ \phi_{w[S]},$$
where $w[S]$ replaces $w_i$ by its parent for $i\in S$. All $w[S]$ are distinct and in $\Delta$. So $(u_w)_{w\in\Delta}$ is an orthonormal basis of the span. Write $f=\sum c_w\phi_w=\sum d_wu_w$. As in Prop 4.1, Cauchy-Schwarz gives $\|c\|^2\le\|f\|^2\sum_w\sum_S|\text{coefficient}|^2$, and $\sum_{S\subseteq N(w)}\prod_{i\in S}|m_{e_i(w)}|^2=\prod_{i\in N(w)}(1+|m_{e_i(w)}|^2)$. For the last bound, the $2^{|N(w)|}$ words $w[S]$ lie in $\Delta$, so $|N(w)|\le\log_2s$. For $r=1$, $|N(w)|\le1$, and the sum is at most $1+3(s-1)$. $\square$

*Tests.* $s=2$, as before. A star with petal mean $\frac12$: the bound is about $1/(\frac53s)$, and the true value is of order $1/s$ (S4464), so the tree bound is sharp up to a constant. A path with $|m|=\frac12$: the true value is a constant, so the bound is weak there.

**What separates these classes from the chain.** The chain of S4461 lies in a grid with letters $1,i^{x},(-i)^{x}$. There $\lambda_0=0$, as the three letters are dependent, and the list is not closed under restriction: the truncations $\psi_k$ are missing. Theorem 2.3 shows that a list of this kind can have no good phase basis at all. So the down-set hypothesis cannot be dropped at the level of $V$. Section 5 drops it by leaving $V$.

## 5. The heavy-letter recursion on block-product lists

**Setting.** Partition the qubits into blocks $Y_1,\dots,Y_N$. A *string* is a product $\phi_w=\bigotimes_jw_j$ of stabilizer states $w_j$ on $Y_j$, the *letters*, which are taken up to scalars. A *block list* is a set $S$ of strings, and $A_j(S)$ is the number of distinct letters at block $j$. Every list of stabilizer states is a block list with $N=1$, so what follows has content only when $N$ is large and letters are few. Clifford images of block lists are covered too, since $\xi$ is Clifford invariant. Write $\Lambda=\sqrt\xi$, a norm with $\Lambda(a\otimes b)\le\Lambda(a)\Lambda(b)$. Two distinct letters have overlap at most $2^{-1/2}$. Let $\mathcal S_2(t)=2^{2\sqrt2\sqrt{t\log_2(2t)}}$, the bound of S4391.

**Theorem 5.1.** Let $S$ be a block list of $s\ge2$ strings, $A\ge2$, $m=\lfloor\log_{A/(A-1)}s\rfloor\le A\ln s$.

(a) If $A_j(S)\le A$ for all $j$, $r_0=\lceil2\log_2(2s)\rceil$ and $N_0=(r_0-1)\binom s2$, then for every $v\in\mathrm{span}(S)$,
$$\xi(v)\le2s\,(1+2N_0)^m\,\|v\|^2.$$
So $\log_2(\xi(v)/\|v\|^2)=O(A\log^2s)$. This beats S4391 when $A\le s^{1/2-\epsilon}$.

(b) If $[N]=J\sqcup R$, $A_j(S)\le A$ for $j\in J$, and the strings of $S$ have $s_R$ distinct restrictions to the blocks of $R$, then for every $v\in\mathrm{span}(S)$,
$$\xi(v)\le(1+2|J|)^m\,\mathcal S_2(s_R)\,\|v\|^2.$$

*Proof.* **Step 1: few blocks matter.** Set $J=\emptyset$. While there are strings $u\ne v$ in $S$ differing in between $1$ and $r_0-1$ blocks outside $J$, add those blocks to $J$. A pair is treated at most once, since afterwards it agrees outside $J$. So $|J|\le N_0$. At the end, any two strings of $S$ agree on all blocks of $R=[N]\setminus J$, or differ in at least $r_0$ blocks of $R$. Call this property $(\star)$.

**Step 2: recursion.** Let $h(a,0)=h(0,k)=1$ and $h(a,k)=h(a,k-1)+2h(a-1,k)$ for $a,k\ge1$. Then $h(a,k)\le(1+2k)^a$: by induction, using $(2k+1)^a-(2k-1)^a\ge2(2k+1)^{a-1}$. Let $\rho=1-1/A$, $a(t)=\lfloor\log_{1/\rho}t\rfloor$. Let $B\ge1$ be a number such that $\xi(v)\le B\|v\|^2$ for every $v$ in the span of a list of at most $s$ strings on the blocks of $R$ with property $(\star)$, or with at most $s_R$ strings in case (b).

Claim: for $1\le t\le s$, $J'\subseteq J$, $|J'|=k$, and any list $L$ of at most $t$ strings on the blocks $J'\cup R$, with at most $A$ letters at each block of $J'$, whose restrictions to $R$ are among those of $S$, every $v\in\mathrm{span}(L)$ has $\xi(v)\le B\,h(a(t),k)\|v\|^2$.

If $k=0$ this is the definition of $B$, as $L$ has at most $s$ distinct strings and they satisfy $(\star)$. If $t=1$, $v$ is a multiple of a stabilizer state.

Let $t\ge2$, $k\ge1$, $a=a(t)\ge1$, since $1/\rho\le2\le t$. Fix $j\in J'$ and let $\ell$ be a letter at $j$ occurring in at least $|L|/A$ strings. Let $H$ be the signed stabilizer group of $\ell$ on $Y_j$, $P=\mathbb E_{g\in H}\,g=|\ell\rangle\langle\ell|$, acting on block $j$, and $Q_g=\frac{I-g}2$, so $I-P=2\,\mathbb E_gQ_g$.

- $Pv=\ell\otimes v_0$, with $v_0$ in the span of at most $t$ strings on $(J'\setminus j)\cup R$. So $\Lambda(Pv)\le\Lambda(v_0)\le(B\,h(a,k-1))^{1/2}\|Pv\|$.
- $Q_g$ kills strings with $w_j=\ell$ and sends the others to multiples of strings, or to $0$, since $Q_gw_j$ is $0$ or a multiple of a stabilizer state. So $Q_gv$ lies in the span of at most $\lfloor\rho t\rfloor$ strings on the same blocks, with at most $A-1$ letters at $j$, and restrictions to $R$ unchanged. As $a(\lfloor\rho t\rfloor)\le a-1$, $\Lambda(Q_gv)\le(B\,h(a-1,k))^{1/2}\|Q_gv\|$.

Since $\mathbb E_g\|Q_gv\|^2=\langle v,\mathbb E_gQ_gv\rangle=\frac12\|(I-P)v\|^2$, Jensen gives
$$\Lambda((I-P)v)\le2\,\mathbb E_g\Lambda(Q_gv)\le(2B\,h(a-1,k))^{1/2}\|(I-P)v\|,$$
which is the step of S2301(1). Adding the two parts and using Cauchy-Schwarz with $\|Pv\|^2+\|(I-P)v\|^2=\|v\|^2$,
$$\xi(v)\le B\big(h(a,k-1)+2h(a-1,k)\big)\|v\|^2=B\,h(a,k)\|v\|^2.$$
Induction on $t+k$ proves the claim.

**Step 3: the base.** For (a), use $J$ of Step 1 and $B=2s$: after removing repeats, a list on $R$ with $(\star)$ is a list of $t'\le s$ unit vectors with pairwise overlaps at most $2^{-r_0/2}\le1/(2s)$, Gershgorin gives $\|c\|^2\le2\|v\|^2$ for $v=\sum c_j\phi_j$, and $\xi(v)\le\|c\|_1^2\le2s\|v\|^2$. For (b), skip Step 1, and take the given $J$, $R$ and $B=\mathcal S_2(s_R)$, by S4391. Finally $\ln\frac A{A-1}\ge\frac1A$ gives $m\le A\ln s$. $\square$

**Theorem 5.2 (a good phase basis of a superspace, for product phases).** Let $S$ be a list of $s\ge2$ product phases $\prod_k\omega_k^{x_k}$, $\omega\in\mu_4^n$. Then there is $W\supseteq\mathrm{span}(S)$ with a phase basis, itself of product phases, of Gram least eigenvalue at least $\frac12$, and
$$\dim W\le s\,(1+N_0)^{\lfloor\log_{4/3}s\rfloor},\quad\text{so}\quad\log_2\dim W=O(\log^2s).$$
So $V_L$ of Section 2, S4461(1), and all spans of product phases satisfy the relaxed form of the line with quasipolynomial dimension, whatever $\lambda^*(V)$ is.

*Proof.* Take $J$, $R$ from Step 1 of Theorem 5.1, with blocks equal to single bits. There are at most four letters $\omega^{x}$. Let $L$ be a list of $t$ strings on $J'\cup R$. Pick $j\in J'$ and a letter $\ell$ at $j$ occurring in at least $t/4$ strings, and put $e_0=\ell$, $e_1=\ell(-1)^{x_j}$. Both are phases, they are orthonormal, and each letter $\ell'$ is $\tau_0e_0+\tau_1e_1$, with $\tau_1=0$ for $\ell'=\ell$. Let $L_b$ be the list of $w'$ with $\tau_b(w_j)\ne0$, so $|L_1|\le\frac34t$. Put $W(L)=e_0\otimes W(L_0)\oplus e_1\otimes W(L_1)$, and at a leaf ($J'=\emptyset$ or $t=1$) let $W(L)=\mathrm{span}(L)$ with basis the distinct strings of $L$. Then $\mathrm{span}(L)\subseteq W(L)$. The sum is orthogonal, so the Gram matrix of the union of bases is block diagonal, and leaves have $\lambda_{\min}\ge\frac12$ by Gershgorin, as in Step 3. Dimensions obey $D(t,k)\le D(t,k-1)+D(\lfloor\frac34t\rfloor,k-1)$, $D(t,0)\le s$, $D(1,k)=1$. With $g(a,k)=\sum_{i\le a}\binom ki$, which satisfies $g(a,k)=g(a,k-1)+g(a-1,k-1)$ and $g(a,k)\le(1+k)^a$, we get $D(t,k)\le s\,g(\lfloor\log_{4/3}t\rfloor,k)$. $\square$

**Proposition 5.3 (elimination for product targets, exact).** Let $\psi=\bigotimes_{j\le N}\psi_j$ with no $\psi_j$ a stabilizer state. If $\psi$ is a combination of $s$ strings with $A_j$ letters at block $j$, then all $A_j\ge2$ and
$$s\ge\prod_{j\le N}\frac{A_j}{A_j-1}\ge\exp\Big(\sum_j\frac1{A_j}\Big).$$
In particular $T^{\otimes n}$, $T$ a non-stabilizer qubit state, needs $s\ge(6/5)^n$ as a sum of product stabilizer states, and $s\ge(4/3)^n$ over one local basis pair as in S4498(3).

*Proof.* If $A_N=1$, $\psi_N$ is proportional to the letter, a contradiction. Let $\ell$ be a most frequent letter at block $N$, and $\eta\perp\ell$ with $\langle\eta,\psi_N\rangle\ne0$, which exists as $\psi_N\notin\mathbb C\ell$. Applying $\langle\eta|$ on block $N$ yields $\bigotimes_{j<N}\psi_j$, up to a nonzero scalar, as a combination of at most $s(1-1/A_N)$ strings. Induct on $N$, with $s\ge1$ at $N=0$. $\square$

This is exact, and does not survive approximation. Theorem 5.1 does: if $|\phi\rangle$ is a unit vector, $V$ the span of a block list and $P_V|\phi\rangle\ne0$, then, as in S2305(1), $\|P_V|\phi\rangle\|^2\le F_S(|\phi\rangle)\,\sup_{v\in V}\xi(v)/\|v\|^2$. So for a fixed non-stabilizer qubit state and $\delta<1$ fixed, a block list of $s$ strings with $A$ letters per block capturing $1-\delta^2$ of $|\phi\rangle^{\otimes n}$ has $A\log^2s\ge cn$, where $c$ depends on $\phi,\delta$. For bounded $A$, $s\ge2^{\Omega(\sqrt n)}$.

**Tests of Section 5.** $v=0$ is trivial. $s=2$, $A=2$: $r_0=4$, $N_0=3$, $m=1$, and Theorem 5.1(a) gives $\xi\le28\|v\|^2$, against the true bound $3$ of S2301(2). $V_1$ in Theorem 5.2: the bound is $32$, and $W_1$ has dimension $3$. Prop 5.3 is tight at $A_j=2$: $T^{\otimes n}$ is a sum of $2^n$ strings with two letters per qubit. Theorem 5.1(b) on the tensor powers of the gadget of S4532, with $t$ blocks of size six, $A=7$, $R=\emptyset$, $s_R=1$: $\xi\le(1+2t)^{\lfloor t\log_{7/6}7\rfloor}\mathcal S_2(1)$, which is $2^{O(t\log t)}$ and exceeds the peak $64^t$, as it must. On the single gadget, $N=1$, $A=7$, it says nothing new.

## 6. Where the recursion stops for general lists

The relevant number is the *fraction* of the list removed at one step. In S2301 a step removes $r$ states at factor $2$, with $r$ limited by the code dimension, and the exponent is $t/r+r\log t$. In Theorem 5.1 a step removes a fraction $1/A$, so only $A\ln s$ removals occur on any path, and the depth enters through a logarithm. The same proof gives the following.

**Proposition 6.1 (heavy Paulis).** Let $0<h\le\frac12$, $s\ge2$. Say that a list $L$ of at most $s$ stabilizer states in a stabilizer code $C$ of dimension $2^k$ is *heavy* if the distinct elements of $L$ have Gram least eigenvalue at least $\frac12$, or there is a signed Pauli $g$ with $g\notin\pm\mathrm{Stab}(C)$ such that $g\sigma=\sigma$ for at least $h|L|$ elements $\sigma$ of $L$, and for both signs the list of normalised nonzero $\frac{I\pm g}2\sigma$ is heavy in $\frac{I\pm g}2C$. Then for $v\in\mathrm{span}(L)$,
$$\xi(v)\le2s(1+k)^{\lfloor\log_{1/(1-h)}s\rfloor}\|v\|^2.$$

*Proof.* $g$ stabilizes an element of $C$, so it commutes with $\mathrm{Stab}(C)$, and the two images of $C$ are stabilizer codes of dimension $2^{k-1}$. Write $v=v_++v_-$, orthogonally. $v_-$ lies in the span of at most $(1-h)|L|$ states. So $b(t,k)\le b(t,k-1)+b(\lfloor(1-h)t\rfloor,k-1)$, as $\Lambda(v)\le\Lambda(v_+)+\Lambda(v_-)$ and $\|v\|^2=\|v_+\|^2+\|v_-\|^2$. The base: if $\lambda_{\min}\ge\frac12$ then $\xi(v)\le\|c\|_1^2\le2s\|v\|^2$. At $k=0$ the list has one distinct element. Solve as in Theorem 5.2. $\square$

So a proof of $\log_2\xi\le s^{1/2-\epsilon}$ by this route needs hereditary heaviness $h\ge s^{-1/2+\epsilon}$ on the non-conditioned part of the list.

**Where this fails.** A full-support phase with form $B$ is an eigenvector of a Pauli with $X$-part $a\ne0$ and $Z$-part $b$ iff $Ba=b$, and of no nontrivial $Z$-type Pauli. So $h$ is the largest fraction of the list on which $j\mapsto B_ja$ is constant, over $a\ne0$. Take a chain $B_i=R_1+\dots+R_i$, $i\le L$, on $\mathbb F_2^n$, with $\mathrm{rk}(R_{i+1}+\dots+R_{i'})\ge\min(2(i'-i),n)$ for $i<i'$, which is the rank-two chain of the test family of line M03. If $B_ia=B_{i'}a$ with $a\ne0$ then $2(i'-i)<n$. So on such a chain $h\le n/(2L)$, and with $L=s\approx n^2$ this is $h\approx\frac12s^{-1/2}$. The recursion gives exponent about $\sqrt s$ up to logarithms there, the same as S4391. Nothing here is a lower bound on $\xi$ of that family: its list has geometrically decaying overlaps. It only says that heaviness alone cannot pass $\sqrt s$.

The numerology of the barrier is this. In a cluster of $q$ phases with consecutive rank distances at most $r$, there is a common Pauli as long as $(q-1)r<n$. So $h\gtrsim n/(rs)$, while the whole space on $n$ bits costs $2^n$. Balancing $n$ against $(rs/n)\log s$ gives $\sqrt s$ up to logarithms at $r\approx\log s$. To go below, one needs either a Pauli stabilizing many more phases than the common-kernel count, or a replacement of the leaf test by something weaker than Gershgorin at scale $r\approx\log s$.

## 7. The right quantity

For a span $V$ put $\tau(V)=\min_{W\supseteq V}\dim W/\lambda^*(W)$, over spaces $W$ with a phase basis. By S4509's argument and S4460, $\xi_V\le\tau(V)$ and $\sup_xK_V(x)\le\tau(V)$, as both are monotone in $W$ and bounded by $\dim W/\lambda$. The results above read as follows.

| span | $\dim$ | $\lambda^*$ | $\tau$ |
|---|---|---|---|
| chain of S4461 | $s$ | $1$ | $s$ |
| two-arm $V_L$, Theorem 2.3 | $s$ | $2^{-s/2}$ | at most $s+1$ |
| gadget, Theorem 3.3 | $7$ | $0.0993$ | between $64$ and $70.5$ |
| gadget powers | $7^t$ | at most $(7/64)^t$ | at least $s^{2.137}$ |
| down-sets, Prop 4.1 | $s$ | at least $s^{-2}$ | at most $s^3$ |
| product phases, Theorem 5.2 | $s$ | can be $2^{-s/2}$ | at most $s^{O(\log s)}$ |

So $\lambda^*$ of the span is the wrong target. The statement $\tau(V)\le2^{s^c}$, $c<\frac12$, for all spans would suffice for the main line of the brief, since it bounds $\xi_V$. It is not known to be necessary: I do not know if $\tau(V)$ is bounded by a function of $\xi_V$ and $s$. Sparsification as in S4498(5) gives containment in the span of few stabilizer states only up to a small error, and with no conditioning. A family with $\tau(V)$ superpolynomial and $\xi_V$ polynomial would show that $\tau$ is also too crude. I have no such family.

**Proposition 7.1 (closure of $\tau$).**

1. $\tau(V_1\otimes V_2)\le\tau(V_1)\tau(V_2)$ for spaces on independent blocks.
2. Let $V_1,\dots,V_q$ live on independent blocks, and let $W_i\supseteq V_i+\mathbb C1$ have a phase basis $P_i\ni1$ of Gram least eigenvalue at least $\lambda$. Then the union $P$ of the $P_i$, with $1$ counted once, is a phase basis of $\sum_iW_i$, with Gram least eigenvalue at least $\lambda/(2q)$.

*Proof.* (1) Product bases have Kronecker Gram matrices. (2) Let $f=c_0+\sum_i\sum_{p\in P_i\setminus1}c_pp$, $c_i=(c_p)_{p\in P_i\setminus1}$, $m_i=\sum_{p\in P_i\setminus1}c_p\mathbb Ep$, $f_i=\sum_{p\in P_i\setminus1}c_p(p-\mathbb Ep)$, $\mu=c_0+\sum_im_i$. The $f_i$ have mean $0$ on independent blocks, so $\|f\|^2=|\mu|^2+\sum_i\|f_i\|^2$. In $W_i$, $f_i$ has coefficient $-m_i$ on $1$, so $\|f_i\|^2\ge\lambda(|m_i|^2+\|c_i\|^2)$. Now $|c_0|^2\le2|\mu|^2+2q\sum_i|m_i|^2$. So $|c_0|^2+\sum\|c_i\|^2\le(2q/\lambda)\|f\|^2$. In particular $P$ is independent. $\square$

This is the general form of the repair in Theorem 2.3(4). On $V_L$ itself the arms' hub-completed bases are orthonormal with mean-zero elements, and no factor $q$ is lost.

**Open at the end of this note.** Is $\inf\lambda^*(V)$ over spans of dimension $s$ of size $2^{-s/2+o(s)}$? It lies between $(16s)^{-(s-1)}$ (S4462) and $2^{-\lfloor s/2\rfloor}$ up to a constant. Among two independent arms with orthonormal lists, $2^{-s/2}$ is optimal. Let the arms have sizes $t,t'$ and $d=\mathrm{dist}^2(1,\text{arm})$. Then $\lambda_{\min}=1-\sqrt{(1-d)(1-d')}\ge\frac{d+d'}2\ge\sqrt{dd'}$. And $1-d$ is a sum of $t$ squared means, each $0$ or a power of $\frac12$ at most $\frac12$, and it is below $1$ as long as $1$ is not in the arm, so $d\ge2^{-t}$: the least term $2^{-r}$ divides the sum, and if it is unique or repeated one inducts on $t$. A non-orthonormal arm might do better.
