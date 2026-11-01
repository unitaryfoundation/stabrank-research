# L05 note: structured subclasses of full-support decompositions

Round 39, line L05, id block S4490-S4499. Every proof is here in full. All math is by hand; no script was run.

Plan of the note: 0 conventions; 1 pinning; 2 covering inequality; 3 isotropic subspaces and low-rank classes; 4 the norm-form decomposition; 5 overlap and clusters; 6 symmetry; 7 groups; 8 class counts, product phases, one class; 9 coefficient norm and depth; 10 anatomy of a cheap decomposition.

## 0. Conventions

A *phase* on a finite $\mathbb F_2$-space $Z$ is a function $\phi:Z\to\mu_4$ of the form $\phi(x)=i^{\sum_kc_kx_k}(-1)^{\sum_{k<l}d_{kl}x_kx_l}$ in some basis, with $c_k\in\mathbb Z_4$, $d_{kl}\in\mathbb F_2$, where $x_k\in\{0,1\}$ are read as integers. These are normalised: $\phi(0)=1$. Scalars are absorbed in the coefficients. A decomposition of $f$ is $f=\sum_{j\le s}c_j\phi_j$ with distinct normalised phases.

**The class.** Put $B_{kk}=c_k\bmod2$ and $B_{kl}=B_{lk}=d_{kl}$. Then $B\in\mathrm{Sym}_n(\mathbb F_2)$ is the *class* of $\phi$. From $x\oplus y=x+y-2xy$ coordinatewise one gets, mod 4,
$$a(x\oplus y)=a(x)+a(y)-2\sum_kc_kx_ky_k+2\sum_{k\ne l}d_{kl}x_ky_l,$$
that is,
$$\phi(x\oplus y)=\phi(x)\phi(y)(-1)^{x^TBy}.\tag{0.1}$$
Taking $y=x$: $\phi(x)^2=(-1)^{x^TBx}$, and $x\mapsto x^TBx=\sum_kB_{kk}x_k$ is linear.

Consequences of (0.1), used without comment. The class of $\phi\phi'$ and of $\phi\bar\phi'$ is $B+B'$. Every symmetric $B$ is a class. A real character has class $0$, and a phase of class $0$ is a real character, since then $\phi$ is a homomorphism with $\phi^2=1$. The translate $x\mapsto\phi(x\oplus a)/\phi(a)$ has class $B$, since it equals $\phi\cdot(-1)^{x^TBa}$. The restriction of $\phi$ to a subspace $Z$ is a phase of class $B|_Z$, the restricted bilinear form. For coordinates $C\subseteq[n]$ this is the principal submatrix $B[C]$.

**Lemma 0.1 (Gauss sum).** Let $\theta$ be a phase on $Z$, $\dim Z=d$, with class $C$ of rank $\rho$. Then $|\mathbb E_{z}\theta(z)|^2\in\{0,2^{-\rho}\}$. Hence $S=\sum_z\theta(z)\in\mathbb Z[i]$ is $0$ or a unit times $\pi^{2d-\rho}$, $\pi=1+i$.

*Proof.* By (0.1), $|\mathbb E\theta|^2=\mathbb E_{z,w}\theta(z\oplus w)\bar\theta(z)=\mathbb E_w\theta(w)\,\mathbb E_z(-1)^{z^TCw}$, and $\mathbb E_z(-1)^{z^TCw}=\mathbf 1[w\in R]$ with $R$ the radical of $C$ on $Z$, $|R|=2^{d-\rho}$. So $|\mathbb E\theta|^2=2^{-d}\sum_{w\in R}\theta(w)$. On $R$, $\theta$ is a homomorphism by (0.1), and real since $\theta(r)^2=(-1)^{r^TCr}=1$. So the sum is $|R|$ or $0$, and $|\mathbb E\theta|^2$ is $2^{-\rho}$ or $0$. Then $|S|^2=N(S)=2^{2d-\rho}$ or $0$, and an element of $\mathbb Z[i]$ of norm $2^e$ is a unit times $\pi^e$. $\square$

**Lemma 0.2 (spectrum).** With $\phi$ on $Z$ of class $B|_Z$, rank $\rho$, the function $\phi$ has at most $2^\rho$ nonzero Fourier coefficients on $Z$.

*Proof.* For $\xi\in\widehat Z$, $\phi\xi$ has class $B|_Z$, so Lemma 0.1 says $\widehat\phi(\xi)=\mathbb E\phi\xi$ is $0$ or of modulus $2^{-\rho/2}$. Parseval gives at most $2^\rho$ nonzero coefficients. $\square$

**Overlap.** For distinct phases, $\langle\phi,\phi'\rangle=\mathbb E\bar\phi\phi'$ is $0$ or of modulus $2^{-\mathrm{rk}(B+B')/2}$, and it is $0$ when $B=B'$, since then $\bar\phi\phi'$ is a nontrivial character.

**Ranks.** $\rho(B,B')=\mathrm{rk}(B+B')$ is the rank distance. For a subspace $Z$, $\mathrm{rk}_Z(C)$ is the rank of $C|_Z$, and $\mathrm{cork}_Z(C)=\dim Z-\mathrm{rk}_Z(C)$. Note $\mathrm{rk}_Z(C)\le\mathrm{rk}(C)$.

**Isotropy.** $Z$ is *totally isotropic* for $C$ if $x^TCy=0$ for all $x,y\in Z$, including $x=y$. Then $\mathrm{rk}_Z(C)=0$.

## 1. Pinning: from layers to a point

**Lemma 1.1.** Let $\mathbf 1_{\Lambda_k}=\sum_{j\le s}c_j\phi_j$ on $\mathbb F_2^n$, let $A\subseteq[n]$, $|A|=k$, $C=[n]\setminus A$, $a=\mathbf 1_A$. Put $\psi_j(y)=\phi_j(y\oplus a)/\phi_j(a)$ for $y\in\mathbb F_2^C$. Then $\delta_0^{(C)}=\sum_jc_j\phi_j(a)\psi_j$, and $\psi_j$ is a phase of class $B_j[C]$. Terms with equal $\psi_j$ may be merged, so this is a decomposition of $\delta_0$ on $n'=n-k$ bits with at most $s$ terms.

*Proof.* $|y\oplus a|=|y|+k$, so $y\oplus a\in\Lambda_k$ iff $y=0$. The class claim is the translate rule of Section 0 followed by restriction. $\square$

The hypotheses used below (span dimension, rank bounds, being a group) pass from $B_j$ to $B_j[C]$. So each theorem stated for $\delta_0$ on $n$ bits holds for $\mathbf 1_{\Lambda_k}$ with $n-k$ for $n$, for the pinned classes.

## 2. The covering inequality (S4490)

**Theorem 2.1.** Let $\delta_0=\sum_{j\le s}c_j\phi_j$ on $\mathbb F_2^n$, with classes $B_j$. Let $Z\le\mathbb F_2^n$ be a subspace, $d=\dim Z$, and $B\in\mathrm{Sym}_n(\mathbb F_2)$. Put $\rho_j=\mathrm{rk}_Z(B_j+B)$. Then:

(1) $\sum_{j\le s}2^{\rho_j}\ge2^d$.

(2) Some $j$ has $\mathrm{cork}_Z(B_j+B)\le\log_2s$.

(3) If $c_j\in\mathbb Q(i)$ for all $j$, put $D_j=-v_\pi(c_j)$, where $v_\pi$ is the $(1+i)$-adic valuation. Then $\sum_{j:\ \rho_j\ge2d-D_j}2^{\rho_j}\ge2^d$. In particular, with $D=\max_jD_j$, some $j$ has $\rho_j\ge2d-D$.

*Proof.* Let $\psi$ be the phase $i^{\sum_kB_{kk}x_k}(-1)^{\sum_{k<l}B_{kl}x_kx_l}$, of class $B$. Since $\bar\psi\delta_0=\delta_0$ and $\psi(0)=1$, we have $\delta_0=\sum_jc_j\phi_j\bar\psi$, with $\theta_j:=(\phi_j\bar\psi)|_Z$ a phase on $Z$ of class $(B_j+B)|_Z$. (Two $\theta_j$ may coincide. The argument below does not care.) For $\xi\in\widehat Z$,
$$1=\sum_{z\in Z}\delta_0(z)\xi(z)=\sum_jc_jS_j(\xi),\qquad S_j(\xi)=\sum_{z\in Z}\theta_j(z)\xi(z).\tag{2.1}$$
So every $\xi$ lies in the set $\mathrm{Spec}_j=\{\xi:S_j(\xi)\ne0\}$ of some $j$, and $|\mathrm{Spec}_j|\le2^{\rho_j}$ by Lemma 0.2. This is (1). For (2), some $\rho_j\ge d-\log_2s$. For (3), $\theta_j\xi$ has class $(B_j+B)|_Z$, so Lemma 0.1 gives $S_j(\xi)=0$ or $v_\pi(S_j(\xi))=2d-\rho_j$. Equation (2.1) has $v_\pi(1)=0$, so some $j$ with $S_j(\xi)\ne0$ has $v_\pi(c_j)+2d-\rho_j\le0$, that is, $\rho_j\ge2d-D_j$. Hence the sets $\mathrm{Spec}_j$ with $\rho_j\ge2d-D_j$ already cover $\widehat Z$. $\square$

*Tests.* $n=1$, $\delta_0=\frac12(1+(-1)^x)$, $Z=\mathbb F_2$, $B=0$: both ranks $0$, $1+1=2$. Equality. In (3), $D_j=2\ge2d-0=2$. Good.

$n=2$: $\delta_{00}=\frac12(1+\epsilon)$ with $\epsilon=(-1)^{x_1+x_2+x_1x_2}$, class $\begin{pmatrix}0&1\\1&0\end{pmatrix}$ of rank 2, $Z=\mathbb F_2^2$, $B=0$: in (1), $1+4\ge4$. In (3), $D_j=2$, and the condition $\rho_j\ge2$ selects only $\epsilon$, and $4\ge4$. Equality. The term $1$ is not needed: its spectrum $\{0\}$ is covered by $\epsilon$, consistent with (2.1) at $\xi=0$, where $\frac12(4+\sum\epsilon)=\frac12(4-2)=1$. Here $v_\pi(c_1S_1)=-2+4=2>0$.

$s=1$ cannot occur for $n\ge1$. In (1) with $Z$ a coordinate line and $B=B_1$ it would read $1\ge2$, which is the contradiction. Zero targets are excluded by the form of the statement.

**Remark.** Theorem 2.1(1) at $Z=\mathbb F_2^n$, $B=0$ is S4487 of line L04. The additional freedom in $Z$ and $B$ drives everything below. For $\mathbf 1_{\Lambda_k}$ apply Lemma 1.1.

**Corollary 2.2 (far terms).** For every $B$ some $j$ has $\mathrm{rk}(B_j+B)\ge n-\log_2s$. Taking $B=B_1$, the rank diameter of the classes is at least $n-\log_2s$. If all classes lie within rank distance $\rho$ of one $B$, then $s\ge2^{n-\rho}$.

**Sharpness.** The characters, $\rho=0$, $s=2^n$, give equality. At $\rho=n$, $s=2^{n/2}$ is the truth up to rounding of the known upper bound, while the corollary gives only $s\ge1$. The best upper bound I have for rank at most $\rho$ ($\rho$ even) is a tensor of the tower on $\rho$ bits with characters on $n-\rho$ bits: $s=2^{n-\rho/2}$. So for rank radius $\rho$ the optimal $\log_2s$ lies in $[n-\rho,n-\rho/2]$.

## 3. Common isotropic subspaces and low-rank classes (S4491)

**Lemma 3.1.** Let $C$ be a symmetric bilinear form on an $\mathbb F_2$-space $W$, of rank $\rho$. Then $C$ has a totally isotropic subspace of dimension at least $\dim W-\lceil\rho/2\rceil$.

*Proof.* Passing to $W/\mathrm{rad}\,C$ and taking preimages, it suffices to find, for a nondegenerate form of dimension $\rho$, a totally isotropic subspace of dimension $\lfloor\rho/2\rfloor$. Induct on $\rho$. For $\rho\le1$ take $0$. For $\rho\ge2$: $x\mapsto C(x,x)$ is linear, so its kernel has dimension at least $\rho-1\ge1$. Pick $v\ne0$ in it. Then $v\in v^\perp$, and $v^\perp/\langle v\rangle$ is nondegenerate of dimension $\rho-2$: if $u\in v^\perp$ is orthogonal to $v^\perp$, then $u\in(v^\perp)^\perp=\langle v\rangle$. The preimage in $v^\perp$ of a totally isotropic subspace of the quotient, of dimension $\lfloor(\rho-2)/2\rfloor$, has dimension one more, and is totally isotropic. Total $\lfloor\rho/2\rfloor$, and $\dim W-\rho+\lfloor\rho/2\rfloor=\dim W-\lceil\rho/2\rceil$. $\square$

For $U\le\mathrm{Sym}_n(\mathbb F_2)$ let $\mathrm{iso}(U)$ be the largest dimension of a subspace totally isotropic for all members of $U$. Since $x^T(C+C')y=x^TCy+x^TC'y$, it is enough to check a spanning set.

**Lemma 3.2.** Let $U$ have dimension $m$.
(1) $\mathrm{iso}(U)\ge\lfloor n/(m+1)\rfloor$.
(2) For every spanning set $C_1,\dots,C_t$ of $U$, $\mathrm{iso}(U)\ge n-\sum_{b\le t}\lceil\mathrm{rk}(C_b)/2\rceil$.

*Proof.* (2) Put $W_0=\mathbb F_2^n$ and let $W_b\le W_{b-1}$ be totally isotropic for $C_b|_{W_{b-1}}$, of dimension at least $\dim W_{b-1}-\lceil\mathrm{rk}(C_b)/2\rceil$, by Lemma 3.1 and $\mathrm{rk}(C_b|_{W_{b-1}})\le\mathrm{rk}(C_b)$. Then $W_t$ is totally isotropic for every $C_b$.

(1) Let $C_1,\dots,C_m$ be a basis. Let $W=\{x:x^TC_bx=0,\ b\le m\}$, of codimension at most $m$, since these conditions are linear. Suppose $v_1,\dots,v_t\in W$ are independent with $v_a^TC_bv_{a'}=0$ for all $a,a',b$. The space $W_t=W\cap\{x:v_a^TC_bx=0,\ a\le t,\ b\le m\}$ contains the $v_a$ and has dimension at least $n-m-mt$. If $n-m-mt>t$ there is $v_{t+1}\in W_t$ outside $\mathrm{span}(v_1,\dots,v_t)$. Starting from $t=0$, we reach $t=d$ as soon as $n-m-m(d-1)>d-1$, that is, $n\ge(m+1)d$. So $d=\lfloor n/(m+1)\rfloor$ is reached. $\square$

**Theorem 3.3.** Let $\delta_0=\sum_{j\le s}c_j\phi_j$. Let $B_0+U$ be an affine subspace of $\mathrm{Sym}_n(\mathbb F_2)$, $\dim U=m$, and suppose that for every $j$ there is $C_j\in B_0+U$ with $\mathrm{rk}(B_j+C_j)\le\rho$. Then
$$s\ge2^{\mathrm{iso}(U)-\rho}\ge2^{\lfloor n/(m+1)\rfloor-\rho}.$$
In particular, if the classes $B_j$ have affine span of dimension $m$, then $s\ge2^{\lfloor n/(m+1)\rfloor}$, and for every spanning set $(C_b)$ of $\mathrm{span}\{B_j+B_1\}$, $\log_2s\ge n-\sum_b\lceil\mathrm{rk}(C_b)/2\rceil$.

*Proof.* Let $Z$ be totally isotropic for $U$, $\dim Z=\mathrm{iso}(U)$. Apply Theorem 2.1(1) with $B=B_0$. On $Z$, $B_j+B_0=(B_j+C_j)+(C_j+B_0)$, and $C_j+B_0\in U$ vanishes on $Z$. So $\rho_j=\mathrm{rk}_Z(B_j+C_j)\le\rho$, and $s2^\rho\ge2^{\dim Z}$. The rest is Lemma 3.2, with $\rho=0$. $\square$

**Tests and sharpness.** $m=0$, $\rho=0$: all terms are characters and $s\ge2^n$, the truth. $n=2$, $m=1$: $s\ge2$, the truth. Tower on $n=2c$ bits, $\delta_0=\prod_{r\le c}\frac12(1+\epsilon_r)$, with $\epsilon_r$ the elliptic plane on block $r$, of class $H_r$: here $U=\mathrm{span}(H_r)$, $m=c$, and the half-rank form of Lemma 3.2(2) gives $\log_2s\ge2c-c=c$. This is exact: $s=2^c$. So the half-rank form is tight on the tower, while $\lfloor n/(m+1)\rfloor=1$ is not. Rank radius: Corollary 2.2 is the case $m=0$.

What the theorem cannot see: diagonal classes have $U$ containing all diagonal matrices, $\mathrm{iso}(U)=0$, yet Section 8 shows $s\ge(4/3)^n$ for them. And for fixed $m$ the bound is far from the upper bounds of Section 8.

**Remark.** Theorem 2.1(3) gives depth at least $2\,\mathrm{iso}(U)$ for a decomposition over $\mathbb Q(i)$ with classes in $B_1+U$. A decomposition of depth at most $2\lceil\log_2s\rceil$, as the open S2107 suggests (Fact 6 of the brief), would therefore have $\mathrm{iso}(U)\le\lceil\log_2s\rceil$. Theorem 3.3 with $\rho=0$ proves this inequality unconditionally. It is a comparison only; S2107 is not used.

## 4. The norm-form decomposition (S4492)

Let $c\ge1$, $E=\mathbb F_{2^c}\subset F=\mathbb F_{2^{2c}}$, $\bar y=y^{2^c}$, $N(x)=x\bar x\in E$, $\mathrm{Tr}=\mathrm{Tr}_{E/\mathbb F_2}$. Fix an $\mathbb F_2$-linear identification $F\cong\mathbb F_2^{2c}$. For $\lambda\in E$ put $q_\lambda(x)=\mathrm{Tr}(\lambda N(x))$ and $\psi_\lambda=(-1)^{q_\lambda}$.

**Theorem 4.1.** On $\mathbb F_2^n$, $n=2c$:

(1) Each $\psi_\lambda$ is a real phase, normalised, and $\psi_\lambda\psi_\mu=\psi_{\lambda+\mu}$. So $\{\psi_\lambda\}$ is a group of order $2^c$, and its classes form an $\mathbb F_2$-subspace of dimension $c$.

(2) $\delta_0=2^{-c}\sum_{\lambda\in E}\psi_\lambda$.

(3) For $\lambda\ne\mu$, $\mathrm{rk}(B_\lambda+B_\mu)=n$ and $\langle\psi_\lambda,\psi_\mu\rangle=-2^{-c}$.

(4) The Gram matrix is $(1+2^{-c})I-2^{-c}\mathbf 1\mathbf 1^T$. Its least eigenvalue is $2^{-c}=1/s$, and the $2^c$ phases form a regular simplex.

*Proof.* (1) Expanding, $N(x+y)=N(x)+N(y)+x\bar y+\bar xy$, and $x\bar y+\overline{x\bar y}=\mathrm{Tr}_{F/E}(x\bar y)$. So $q_\lambda(x+y)+q_\lambda(x)+q_\lambda(y)=\mathrm{Tr}(\lambda\mathrm{Tr}_{F/E}(x\bar y))=\mathrm{Tr}_{F/\mathbb F_2}(\lambda x\bar y)=:b_\lambda(x,y)$, an $\mathbb F_2$-bilinear form. So $q_\lambda$ with $q_\lambda(0)=0$ is a polynomial of degree at most 2 in the coordinates, and $\psi_\lambda$ is a real phase, whose class $B_\lambda$ is the Gram matrix of $b_\lambda$. Linearity in $\lambda$ of $q_\lambda$ gives the group law. The map $\lambda\mapsto\psi_\lambda$ is injective by (3).

(2) The trace form on $E$ is nondegenerate, so $2^{-c}\sum_\lambda(-1)^{\mathrm{Tr}(\lambda t)}=\mathbf 1[t=0]$ for $t\in E$. And $N(x)=0$ iff $x=0$, since $F$ is a field.

(3) By the group law, $B_\lambda+B_\mu=B_{\lambda+\mu}$, with $\nu=\lambda+\mu\ne0$. If $x\ne0$ then $y\mapsto\nu x\bar y$ is onto $F$, and $\mathrm{Tr}_{F/\mathbb F_2}$ is nonzero, so $b_\nu(x,\cdot)\ne0$. So $B_\nu$ has rank $n$. Then $\mathbb E\psi_\nu=:g_\nu$. For $\theta\in F^*$, $q_\nu(\theta x)=q_{\nu N(\theta)}(x)$, and $N:F^*\to E^*$ is onto, as $|\ker N|=2^c+1$. So all $g_\nu$, $\nu\ne0$, equal one number $g$. Averaging (2) over $x$: $2^{-2c}=2^{-c}(1+(2^c-1)g)$, so $g=-2^{-c}$.

(4) follows from (3). On $\mathbf 1$ the eigenvalue is $1+2^{-c}-1=2^{-c}$. On $\mathbf 1^\perp$ it is $1+2^{-c}$. $\square$

*Test $c=1$.* $E=\mathbb F_2$, $N(x)=x_1+x_2+x_1x_2$ in a basis $1,\theta$ with $\theta^2=\theta+1$: indeed $N(x_1+x_2\theta)=x_1^2+x_1x_2+x_2^2$, and over $\mathbb{F}_2$ this is the elliptic plane $\epsilon$ of Section 2. Fact 4 of the brief: $\mathbf 1^TG^{-1}\mathbf 1=2^c\cdot2^c=2^n$, correct.

**Comparison with the tower.** Both have $s=2^{n/2}$, both are groups, both have coefficient norm $\sum|c_j|=1$, both have $\lambda_{\min}=1/s$. The tower has rank distances from 2 to $n$. The norm form has all rank distances equal to $n$. Tensor products of norm forms on blocks of size $2c_i$ interpolate, with least rank distance $2\min c_i$. So a decomposition at $s=2^{n/2}$ need not have any close pair. The class set of the norm form is an $\mathbb F_2$-subspace of $\mathrm{Sym}_n$ in which every nonzero element is nonsingular, a linear Kerdock-type set. Fact 5 of the brief says additive structure is the only known source of ill-conditioning. This example fits that: the additive structure is in $\lambda$, and it comes with no low-rank differences at all.

**Isotropy.** $\mathrm{iso}$ of the class space is exactly $c$ here. Upper bound: Theorem 3.3 with $s=2^c$. Lower bound: for $\theta\in F^*$ the line $\theta E$ is isotropic for every $b_\lambda$: $b_\lambda(\theta a,\theta a')=\mathrm{Tr}(\lambda N(\theta)(aa'+aa'))=0$ for $a,a'\in E$. So Theorem 3.3 is exact here too.

## 5. Overlap and clusters (S4493)

**Theorem 5.1.** Let $\delta_0=\sum_{j\le s}c_j\phi_j$ on $\mathbb F_2^n$, $\Sigma=\max_j\sum_{k\ne j}|\langle\phi_j,\phi_k\rangle|$. Then $\Sigma\ge1-s2^{-n}$. If $s\le2^{n-1}$, there are $j\ne k$ with $\langle\phi_j,\phi_k\rangle\ne0$ and $\mathrm{rk}(B_j+B_k)\le2\log_2(2(s-1))$.

*Proof.* If $\Sigma\ge1$ we are done. Otherwise Gershgorin on the Hermitian Gram matrix $G$ (unit diagonal) gives $\lambda_{\min}(G)\ge1-\Sigma>0$. So $2^{-n}=\mathbb E|\delta_0|^2=c^*Gc\ge(1-\Sigma)\|c\|_2^2$, while $1=|\sum_jc_j|\le\sqrt s\|c\|_2$. So $2^{-n}\ge(1-\Sigma)/s$. For the second claim: $s\ge2$, as a single phase has no zero. If $s\le2^{n-1}$ then $\Sigma\ge\frac12$, so some $j$ has $\sum_{k\ne j}|\langle\phi_j,\phi_k\rangle|\ge\frac12$, and some $k$ has $|\langle\phi_j,\phi_k\rangle|\ge\frac1{2(s-1)}$. By the overlap rule of Section 0 this number is $2^{-\mathrm{rk}(B_j+B_k)/2}$. $\square$

This is the dispersed regime of S2385, written as a statement about every decomposition. Theorem 4.1 gives equality: $\Sigma=(s-1)2^{-c}=1-2^{-c}=1-s2^{-n}$. The rank bound is tight within 2: there the rank distance is $n$ and $2\log_2(2(s-1))<n+2$. So the threshold of the dispersed regime cannot be improved.

Consequence: if $\rho$ is the least rank distance among non-orthogonal pairs of a decomposition of $\delta_0$, then $s\ge\min(2^{n-1},\,1+2^{\rho/2-1})$. If all pairs are orthogonal, $\Sigma=0$ and $s\ge2^n$.

**Theorem 5.2 (clusters).** Let $\delta_0=\sum_{j\le s}c_j\phi_j$ on $\mathbb F_2^n$, $L=\log_2(2s)$. Run the merging of S2300(3) at threshold $(2s)^{-1}$ with no size cap: start from singletons with their one-dimensional codes, and while two current clusters have code projectors with $\|P_aP_b\|_{\mathrm{op}}\ge(2s)^{-1}$, merge them, using the code of S2300(2). Let $I_1,\dots,I_h$ be the final clusters, $q_m=|I_m|$, $\mathcal C_m$ their codes, $q=\max_mq_m$.

(1) $q\ge1+(n-L)/3$, and $q\ge1+(n-L)/2$ if all phases are real.

(2) For every integer $r$ with $2\le r\le q$ there is a set $I$ of terms, $r\le|I|\le2r-2$, contained in a stabilizer code of dimension at most $(2s)^{4r-6}$.

(3) If a set $I$ of terms lies in a stabilizer code of dimension $2^a$, there is a subspace $W\le\mathbb F_2^n$ of codimension $a$ such that for all $j,k\in I$ the phase $\phi_j\bar\phi_k$ is $W$-periodic. So it is a function of $a$ linear forms, and $\mathrm{rk}(B_j+B_k)\le a$.

*Proof.* (1) Set $r=q+1\ge2$. The run ended with all clusters of size at most $r-1$, so the "In particular" clause of S2384, applied to $g=\delta_0$, gives $1\le2s\cdot2^{3(r-2)}2^{-n}$, resp. $2s\cdot2^{2(r-2)}2^{-n}$ for real phases. So $3(q-1)\ge n-L$, resp. $2(q-1)\ge n-L$.

(2) Consider the first moment at which a cluster of size at least $r$ appears. It is the union of two clusters of size at most $r-1$, so its size $q'$ satisfies $r\le q'\le2r-2$. By S2300(2) with $\eta\ge(2s)^{-1}$ and induction on merges, a cluster of size $q'$ has code dimension at most $(2s)^{2(q'-1)}\le(2s)^{4r-6}$.

(3) Let $H$ be the stabilizer group of the code, $|H|=2^{n-a}$. Write $h\in H$ as $h=\gamma X^vZ^w$. If $v=0$ and $h\ne I$ then $h=\pm Z^w$ with $w\ne0$ (since $-I\notin H$), and $h$ cannot fix a function with full support. So $h\mapsto v$ is injective on $H$, with image a subspace $W$ of dimension $n-a$. Fix $h$, with $v\in W$. Then for $j\in I$, $h$ fixes the state of $\phi_j$: $\phi_j(x\oplus v)=\gamma'(-1)^{w\cdot x}\phi_j(x)$ for all $x$, with $\gamma'$ determined by $h$ alone. Comparing with (0.1), $B_jv=w$ and $\phi_j(v)=\gamma'$. So for $j,k\in I$, $(B_j+B_k)v=0$ and $\phi_j(v)=\phi_k(v)$, and (0.1) gives $(\phi_j\bar\phi_k)(x\oplus v)=(\phi_j\bar\phi_k)(x)$. $\square$

*Honest limits.* The code bound in (2) is vacuous as soon as $(4r-6)L\ge n$. So (2) with (3) carries structure only up to $r\approx n/(4L)$. Above that, (1) only says that a large cluster exists in the sense of the merging run. At polynomial $s$ this is a cluster of $n/3-O(\log n)$ terms in that weak sense, and of $\Omega(n/\log n)$ terms sharing a subspace $W$ of positive dimension.

*Tests.* Characters: all orthogonal, all clusters singletons, $q=1$. With $s=2^n$, $L=n+1$, so (1) reads $1\ge\frac23$. Tower $n=2$: $s=2$, $L=2$, overlap $\frac12\ge\frac14$, $q=2\ge1$. Norm form: $s=2^c$, $L=c+1$, overlap $2^{-c}\ge2^{-c-1}$, so all merge, $q=2^c\ge1+(c-1)/3$ (real: $1+(c-1)/2$). For $r=2$ in (2),(3): a pair in a code of dimension at most $(2s)^2$, so rank distance at most $2L$, which agrees with Theorem 5.1.

## 6. Symmetry (S4495, S4496)

Round 15 and S1664: a $\mathrm{Sym}(\Omega)$-invariant full-support phase sees only weight mod 4. The following makes this exact.

**Notation.** $\mathrm{Av}f(w)=\binom nw^{-1}\sum_{|x|=w}f(x)$ for $0\le w\le n$. For symmetric $f$, $f(x)=\mathrm{Av}f(|x|)$. Let $\mathcal P_\delta$ be the space of $F:\{0,\dots,n\}\to\mathbb C$ such that for each residue $r$ mod 4, $F$ on $\{w\equiv r\}$ is the restriction of a polynomial of degree at most $\delta$. Let $\delta(F)$ be the least such $\delta$ (with $\delta(0)=0$). The defect $\delta(\phi)=n-|\Omega(\phi)|$ is that of S1663: for normalised $\phi$, $P_\tau\phi\in\mathbb C\phi$ means $\phi\circ\tau=\phi$, by evaluating at $0$.

**Theorem 6.1.** Let $f$ be symmetric on $\mathbb F_2^n$ with weight function $F$, and $\delta\ge0$.

(1) If $f$ is a combination of phases of defect at most $\delta$, then $F\in\mathcal P_\delta$.

(2) Conversely, if $F\in\mathcal P_\delta$, then $f\in\mathrm{span}\,\mathcal F_\delta$, where $\mathcal F_\delta=\{\phi_{E,\omega}:\ \omega\in\mu_4,\ E\subseteq[n],\ |E|\le\delta\}$ and $\phi_{E,\omega}(x)=\omega^{|x|}(-1)^{|x_E|}$.

(3) So $\delta(F)$ is the least possible value of $\max_j\delta(\phi_j)$ over decompositions of $f$. Always $\delta(F)\le\lfloor n/4\rfloor$. And for $f=\mathbf 1_{\Lambda_k}$, $\delta(F)=N_k-1$, with $N_k=\#\{w\in[0,n]:w\equiv k\bmod 4\}\ge\lfloor(n+1)/4\rfloor$.

*Proof.* (1) By linearity of $\mathrm{Av}$ and nesting of the $\mathcal P_\delta$, take one phase $\phi$ of defect $d\le\delta$, with block $\Omega$, $\Delta=[n]\setminus\Omega$, $|\Delta|=d$. For $a\in\mathbb F_2^\Delta$, the slice $y\mapsto\phi(a,y)$ on $\mathbb F_2^\Omega$ is a scalar times a $\mathrm{Sym}(\Omega)$-invariant phase. Invariance forces equal $c_k$ and equal $d_{kl}$ on $\Omega$, so the slice is $\theta_a(|y|)$, with $\theta_a(u)=\lambda_ai^{c_au}(-1)^{e_a\binom u2}$. This has period 4 on all integers $u$, as $\binom{u+4}2-\binom u2=4u+6$ is even. Then
$$\mathrm{Av}\phi(w)=\sum_a\frac{w^{\underline{|a|}}(n-w)^{\underline{d-|a|}}}{n^{\underline d}}\,\theta_a(w-|a|),$$
where the fraction is $\Pr[x_\Delta=a\mid|x|=w]$, and vanishes when $w<|a|$ or $n-w<d-|a|$. It is a polynomial of degree $d$ in $w$. On $w\equiv r$ the factor $\theta_a(w-|a|)$ is constant. So $\mathrm{Av}\phi\in\mathcal P_d$.

(2) For $|E|=e$, $\mathrm{Av}\phi_{E,\omega}(w)=\omega^w\kappa_e(w)$ with
$$\kappa_e(w)=\mathbb E\big[(-1)^{|x_E|}\,\big|\,|x|=w\big]=\sum_{j\le e}(-1)^j\binom ej\frac{w^{\underline j}(n-w)^{\underline{e-j}}}{n^{\underline e}}.$$
The coefficient of $w^e$ in $\kappa_e$ is $\sum_j(-1)^j\binom ej(-1)^{e-j}/n^{\underline e}=(-2)^e/n^{\underline e}\ne0$ for $e\le n$. So $\kappa_0,\dots,\kappa_\delta$ is a basis of the polynomials of degree at most $\delta$, for $\delta\le n$. (For $\delta>n$ the claim follows from $\delta=n$, as $\mathcal P_\delta=\mathcal P_n$ on these points.) Let $G_r$ be polynomials of degree at most $\delta$ with $F=G_r$ on $w\equiv r$. Put $R_\omega=\frac14\sum_{r\in\mathbb Z_4}\omega^{-r}G_r=\sum_{e\le\delta}b_{\omega,e}\kappa_e$. Then $\sum_\omega\omega^wR_\omega(w)=\sum_rG_r(w)\cdot\frac14\sum_\omega\omega^{w-r}=F(w)$. The function
$$\tilde f=\sum_\omega\sum_{e\le\delta}b_{\omega,e}\binom ne^{-1}\sum_{|E|=e}\phi_{E,\omega}$$
is symmetric, with $\mathrm{Av}\tilde f=\sum_\omega\omega^w\sum_eb_{\omega,e}\kappa_e=F$. So $\tilde f=f$.

(3) Each $\phi_{E,\omega}$ has defect at most $|E|$: it is invariant under $\mathrm{Sym}([n]\setminus E)$. So (1) and (2) give the first claim. Each residue class has at most $\lceil(n+1)/4\rceil=\lfloor n/4\rfloor+1$ points, and Lagrange interpolation gives $\delta(F)\le\lfloor n/4\rfloor$. For the layer, on the class of $k$ the function $[w=k]$ vanishes at $N_k-1$ points and not at $k$, so it needs degree exactly $N_k-1$, and it is zero on the other classes. Finally $N_k\ge\lfloor(n+1)/4\rfloor$. $\square$

*Tests.* $n=3$: $N_k=1$, $\delta=0$: $\delta_0=\frac14\sum_\omega\omega^{|x|}$, correct. $n=4$, $k=0$: class $\{0,4\}$, $\delta=1$, $G_0=1-w/4$, $R_\omega=\frac14(1-w/4)$, and with $\kappa_1=1-w/2$ one has $1-w/4=\frac12\kappa_0+\frac12\kappa_1$. So
$$\delta_0^{(4)}=\frac18\sum_\omega\Big(\phi_{\emptyset,\omega}+\frac14\sum_{k\le4}\phi_{\{k\},\omega}\Big).$$
At $x=1^4$: $\phi_{\emptyset,\omega}=1$ and $\phi_{\{k\},\omega}=-1$, total $0$. At $x=1100$: the average of $\phi_{\{k\},\omega}$ over $k$ is $0$, and $\sum_\omega\omega^2=0$. At $x=0$: $\frac18\cdot4\cdot2=1$. Correct. $n=4$, $k=1$: $N_1=1$, $\delta=0$: $\mathbf 1_{\Lambda_1}=\frac14\sum_\omega\omega^{-1}\omega^{|x|}$, which is $1$ iff $|x|\equiv1$, correct on $0\le|x|\le4$.

**Definition.** For symmetric $f$, $\mathrm{fs}_{S_n}(f)$ is the least size of an $S_n$-invariant set $\mathcal F$ of normalised phases with $f\in\mathrm{span}\,\mathcal F$. An orbit-closed decomposition is one whose set of terms is such an $\mathcal F$.

**Theorem 6.2.** Let $n\ge9$, $f\ne0$ symmetric, $\delta=\delta(F)$.

(1) If $\delta=0$, $\mathrm{fs}_{S_n}(f)\le4$.

(2) If $\delta\ge1$, every decomposition of $f$, closed or not, has a term whose $S_n$-orbit has at least $\binom n\delta$ elements, and
$$\binom n\delta\le\mathrm{fs}_{S_n}(f)\le6\binom n\delta.$$

(3) In particular, for all $0\le k\le n$, with $\delta_k=N_k-1\ge\lfloor(n-3)/4\rfloor$, $\binom n{\delta_k}\le\mathrm{fs}_{S_n}(\mathbf 1_{\Lambda_k})\le6\binom n{\delta_k}$, so $\mathrm{fs}_{S_n}(\mathbf 1_{\Lambda_k})=2^{H(1/4)n-\frac12\log_2n+O(1)}$, with $H(1/4)=0.8112\ldots$. There is no dependence on $k$ beyond the constant, and the same order holds for $\delta_0$.

*Proof.* (1) $\mathcal F_0$ has 4 elements. (2) Upper bound: $\mathcal F_\delta$ is $S_n$-invariant, and $|\mathcal F_\delta|\le4\sum_{e\le\delta}\binom ne$. As $\delta\le\lfloor n/4\rfloor$, for $e\le\delta$ we have $\binom n{e-1}/\binom ne=\frac e{n-e+1}\le\frac\delta{n-\delta+1}\le\frac13$. So $\sum_{e\le\delta}\binom ne\le\frac32\binom n\delta$. Lower bound: by Theorem 6.1(1), every decomposition has a term $\phi$ of defect at least $\delta$. Apply S1665(b) with $c=\delta-1$, to the state of $\phi$. Its hypotheses: $n\ge9$; $c+1=\delta\le n/2$; and $\binom n\delta\le\frac12\binom n{\lfloor n/2\rfloor}$, which holds since $\frac{n-\delta}{\delta+1}\ge\frac{3n/4}{n/4+1}=\frac{3n}{n+4}\ge\frac{27}{13}>2$ and $\delta+1\le\lfloor n/2\rfloor$ for $n\ge9$. As $\delta(\phi)>c$, S1665(b) gives $|S_n\cdot[\phi]|\ge\binom n{c+1}$. In an orbit-closed decomposition the whole orbit is present. (3) is (2), with Stirling. $\square$

*Reading.* The set $\mathcal F_\delta$ uses no quadratic terms: only products of one-qubit phases. So for $S_n$-closed sets, quadratic terms never help by more than the constant 6. The price of closure is the jump from about $2^{n/2}$ (S4481 of line L04, which breaks the symmetry into triples) to $2^{0.81n}$. This cleanly separates symmetric-looking from real decompositions. It gives no bound on $\mathrm{fs}$ itself, since closure costs up to $n!$.

**Proposition 6.3 (twin covering).** Let $\delta_0=\sum_{j\le s}c_j\phi_j$ on $\mathbb F_2^n$. Let $Y_1,\dots,Y_p$ be disjoint pairs in $[n]$, and let $u_j$ be the number of $Y_i$ that are not twin pairs of $\phi_j$. Then $\sum_j2^{u_j}\ge2^p$. Taking $p=\lfloor n/2\rfloor$ and using $u_j\le\delta(\phi_j)$: $\sum_j2^{\delta(\phi_j)}\ge2^{\lfloor n/2\rfloor}$, so some term has defect at least $\lfloor n/2\rfloor-\log_2s$.

*Proof.* Let $Z=\mathrm{span}(v_i)$, $v_i=\mathbf 1_{Y_i}$, $\dim Z=p$. If $Y_i=\{a,b\}$ is a twin pair of $\phi$ of class $B$, then $B_{aa}=B_{bb}$ and $B_{al}=B_{bl}$ for $l\ne a,b$. So $v_i^TBv_i=B_{aa}+B_{bb}=0$, and $v_i^TBv_{i'}=0$ for $i'\ne i$. Hence $v_i$ is in the radical of $B|_Z$, and $\mathrm{rk}_Z(B)\le u$. Apply Theorem 2.1(1) with $B=0$. A pair not inside the block $\Omega(\phi)$ contains a point outside it, and the pairs are disjoint, so $u\le\delta(\phi)$. $\square$

The twin relation here is $\phi\circ(ab)=\phi$. For $n$ even and the tower, with $Y_i$ the tower blocks, $u_j=0$ and $s=2^p$: equality.

A random family of pairs should extend this to terms whose twin blocks have size only $\tau n$, $\tau<\frac12$. I did not write out the concentration step and make no claim.

## 7. Groups (S4497)

**Theorem 7.1.** Let $\delta_0=\sum_{j\le s}c_j\phi_j$ on $\mathbb F_2^n$, and let $H$ be the group generated by the normalised phases $\phi_j\bar\phi_1$ under pointwise product. Then $|H|\ge2^{\lceil n/2\rceil}$. In particular, if the terms $\phi_j\bar\phi_1$ form a group, then $s\ge2^{\lceil n/2\rceil}$. This is exact: the tower, with a two-term factor $\frac12(1+(-1)^x)$ when $n$ is odd, and the norm form when $n$ is even, are groups of order $2^{\lceil n/2\rceil}$.

*Proof.* Multiplying by $\bar\phi_1$ fixes $\delta_0$ (as $\phi_1(0)=1$), so $\delta_0\in\mathrm{span}\,H$. If $x\ne0$ had $\theta(x)=1$ for all $\theta\in H$, every element of $\mathrm{span}\,H$ would take equal values at $x$ and at $0$, contradicting $\delta_0$. So $0$ is the only common solution of $\theta(x)=1$, $\theta\in H$.

$H$ is abelian of exponent dividing 4, so $H\cong\mathbb Z_4^a\times\mathbb Z_2^b$, $\log_2|H|=2a+b$. Take generators. It suffices to impose $\theta(x)=1$ on generators.

For a generator $\eta$ of order at most 2: $\eta$ is real, so all $c_k$ are even, and $\eta=(-1)^q$ with $q=\sum_k(c_k/2)x_k+\sum_{k<l}d_{kl}x_kx_l$. The condition is one equation of degree at most 2.

For a generator $\theta$ of order 4: write $c_k=c_k^0+2c_k^1$ with bits. Let $T=\{k:c_k^0=1\}$. As integers $|x_T|\equiv\ell(x)+2e(x)\pmod 4$, where $\ell=\bigoplus_{k\in T}x_k$ and $e=\sum_{k<l\in T}x_kx_l$ mod 2, the second binary digit. So $\theta(x)=1$ iff $\ell(x)=0$ and $e(x)+\sum_kc_k^1x_k+\sum_{k<l}d_{kl}x_kx_l=0$ over $\mathbb F_2$. This is one linear and one quadratic equation.

All these polynomials vanish at $0$, and the sum of their degrees is at most $2b+3a$. By Chevalley-Warning, if $n>2b+3a$ there is a nonzero common zero. So $n\le2b+3a\le2(2a+b)=2\log_2|H|$. Since $|H|$ is a power of 2, $|H|\ge2^{\lceil n/2\rceil}$. $\square$

*Tests.* $n=1$: $H=\{1,(-1)^x\}$, order 2. $n=3$: $\frac14\sum_\omega\omega^{|x|}$ is a group $\mathbb Z_4$, order $4=2^{\lceil3/2\rceil}$: exact, and here $a=1$, $b=0$, $2b+3a=3=n$. The bound $n\le2b+3a$ is also tight for $\mathbb Z_4$ blocks of size 3.

**Remark (doubling; literature).** If $|\mathcal F\cdot\mathcal F|\le K|\mathcal F|$ for $\mathcal F=\{\phi_j\bar\phi_1\}$, Ruzsa's theorem for groups of bounded exponent (Ruzsa 1999: $|\langle\mathcal F\rangle|\le K^2r^{K^4}|\mathcal F|$ in exponent $r$) gives $s\ge2^{n/2}K^{-2}4^{-K^4}$. So $s<n^3$ forces $K^4\ge(1-o(1))n/4$. This quotes an external theorem and is a remark only, not part of the card's Statement. It is the counterweight to Fact 5 of the brief: exact additive structure cannot coexist with small $s$.

## 8. Class counts, product phases, one class (S4498), and the class QUP (S4494)

Let $\mathcal Q$ be the set of distinct classes, $K=|\mathcal Q|$. Two terms of the same class differ by a real character: $\phi_j\bar\phi_{j'}=\chi_{u_{jj'}}$. Let $L$ be the span of all such $u_{jj'}$, and $\ell=\dim L$. So $\ell\le s-K$.

**Proposition 8.1.** For every decomposition of $\delta_0$ on $\mathbb F_2^n$:

(1) $K\log_2(2s)>n$.

(2) $n-\ell\le4\sqrt{K\log_2(2K)}$.

*Proof.* (1) The affine span of $\mathcal Q$ has dimension $m\le K-1$. By Theorem 3.3, $\lfloor n/(m+1)\rfloor\le\log_2s$, so $n/K\le n/(m+1)<\log_2s+1$.

(2) Let $V=L^\perp$. If $j,j'$ have the same class then $\phi_j|_V=\phi_{j'}|_V$, as $\chi_{u_{jj'}}$ is trivial on $V$. So $\delta_0|_V$ is a combination of at most $K$ phases on $V$, $\dim V\ge n-\ell$. It is nonzero, as $0\in V$. The last clause of S4391 gives $1\le2^{4\sqrt{KL_K}}2^{-\dim V}$, $L_K=\log_2(2K)$. $\square$

*Tests.* Characters: $K=1$, $s=2^n$: (1) reads $n+1>n$. (2): $\ell=n$. Norm form: $K=s$, $\ell=0$, (2) reads $n\le4\sqrt{2^{n/2}(n/2+1)}$, true for all $n\ge2$.

Reading of (2): with $K\le n^{2-\epsilon}$ classes, $\ell\ge n-o(n)$: the within-class characters, taken together, must span almost everything. Theorem 8.5 below is the much stronger per-class form.

**Proposition 8.2 (product phases).** Let $a(n)$ be the least size of a set of phases of the form $\prod_k\omega_k^{x_k}$, $\omega\in\mu_4^n$ (all classes diagonal), whose span contains $\delta_0$ on $\mathbb F_2^n$. Then $a(n)\ge\lceil\frac43a(n-1)\rceil$, so $a(n)\ge(4/3)^n$, and $a(n)\le4^{\lceil n/3\rceil}$.

*Proof.* Group the terms by $\omega_n=r\in\mu_4$: $A_r$, with $G_r$ the sum of the terms of $A_r$ with $x_n$ removed. Setting $x_n=0,1$: $\sum_rG_r=\delta_0'$ and $\sum_rrG_r=0$, with $\delta_0'$ on $n-1$ bits. Let $r_0$ minimise $|A_r|$. Then $r_0\sum_rG_r-\sum_rrG_r=\sum_{r\ne r_0}(r_0-r)G_r=r_0\delta_0'$. So $\delta_0'$ lies in the span of the restrictions of at most $\frac34$ of the terms. Hence $a(n-1)\le\frac34a(n)$, and $a(0)=1$. Upper bound: $\delta_0^{(3)}=\frac14\sum_\omega\omega^{|x|}$, a one-bit block by $\frac12(1+(-1)^x)$, and tensoring: $a(n+n')\le a(n)a(n')$, with $a(1)\le2\le4$, $a(2)\le4$. $\square$

The induction is optimal for what it is: a linear functional on the $2^n$ evaluation equations is a multilinear polynomial on $\mu_4^n$, and by Alon-Furedi such a nonzero polynomial is nonzero on at least $3^n$ points of $\mu_4^n$. So no single functional eliminates more than a fraction $1-(3/4)^n$ of $\mu_4^n$. Values: $a(1)=2$, $a(2)=3$ (the three phases $1$, $(-1)^{x_1+x_2}$, $i^{x_1+x_2}$), $a(3)=4$ by the recursion and the construction. Here $\mathrm{iso}=0$ and $m=n$ can both hold, so Proposition 8.2 is a mechanism that Theorem 3.3 does not contain.

**Proposition 8.3 (one nontrivial class).** Let $\tau(y,z)=(-1)^{y\cdot z}$ on $\mathbb F_2^{2c}$, $n=2c$. There is a decomposition of $\delta_0$ with all classes in $\{0,B_\tau\}$, so $m=1$, and $s\le2^{c+1}3^{\lfloor c/2\rfloor}\le2\cdot12^{n/4}\le2^{0.8963n+1}$. With Theorem 3.3, the optimum over decompositions with $m=1$ lies between $2^{n/2}$ and this. So for large $n$ the value $2^{n-m}$ of a tower block tensored with characters is not the truth for $m=1$.

*Proof.* Let $w(y,z)=|y\wedge z|$, $W=\lfloor c/2\rfloor$ and
$$h=\sum_{S\subseteq[c],\,|S|\le W}(-2)^{|S|}\prod_{i\in S}y_iz_i=\sum_{j\le W}\binom wj(-2)^j.$$
Since $\tau=(-1)^w=\sum_j\binom wj(-2)^j$, $e:=\tau-h$ is supported on $E=\{w>W\}$, and $|E|=\sum_{j>W}\binom cj3^{c-j}\le2^c3^{c-W-1}$. The Walsh spectrum of $\prod_{i\in S}y_iz_i$ lies in the characters $(a,b)$ with $(a_i,b_i)=(0,0)$ for $i\notin S$. So the spectrum $A$ of $h$ has $|A|\le\sum_{j\le W}\binom cj3^j\le2^c3^W$. Write $h=\sum_{u\in A}a_u\chi_u$.

From $\tau^2=1$: $1=\tau h+\tau e$. Apply $\mathcal Wf(\xi)=\sum_xf(x)(-1)^{\xi\cdot x}$. We have $\mathcal W1=2^{2c}\delta_0$ and $\mathcal W(\tau e)=\sum_{x\in E}(\tau e)(x)\chi_x$, a combination of at most $|E|$ characters in $\xi$. Next $\mathcal W\tau(a,b)=\sum_y(-1)^{a\cdot y}\sum_z(-1)^{z\cdot(y+b)}=2^c\tau(a,b)$, so by (0.1)
$$\mathcal W(\tau\chi_u)(\xi)=2^c\tau(\xi\oplus u)=2^c\tau(u)\,\tau(\xi)(-1)^{\xi^TB_\tau u},$$
a phase of class $B_\tau$. So $\delta_0$ is a combination of at most $|A|$ terms of class $B_\tau$ and $|E|$ of class $0$. Finally $3^{c-W-1}=3^{\lceil c/2\rceil-1}\le3^W$. $\square$

*Test $c=1$.* $W=0$, $h=1$, $E=\{(1,1)\}$, $e(1,1)=-2$, so $4\delta_0=2\tau+2\chi_{(1,1)}$: $\delta_0=\frac12((-1)^{\xi_1\xi_2}+(-1)^{\xi_1+\xi_2})$, correct at all four points.

Conversely the same transform turns an identity $\delta_0=g_0+\tau g_1$, with $g_0,g_1$ of sparsities $s_0,s_1$, into a function with $s_1$ Walsh coefficients that equals $\tau$ off a set of $s_0$ points. So the case $m=1$ is a Fourier-sparse form of the rigidity of the Hadamard matrix.

### The class QUP

The rest of this section gives a trade-off of the type asked for in item (b) of the line: it replaces the number of terms in the QUP by the number of classes, at the cost of the rank of the spectrum in each class.

For a stabilizer code $\mathcal C$ with signed stabilizer group $H$ (abelian, $-I\notin H$, $\dim\mathcal C=2^n/|H|$, projector $P=|H|^{-1}\sum_{h\in H}h$) put $\tau(\mathcal C)=\log_2|H\cap\mathcal Z|$, with $\mathcal Z$ the diagonal signed Paulis $\pm Z^w$. For a vector $v$ put $\mathrm{pk}(v)=\max_x|\langle x|v\rangle|$.

**Lemma 8.4.** (a) For $v\in\mathcal C$: $2^n\mathrm{pk}(v)^2\le2^{\tau(\mathcal C)}\dim\mathcal C\,\|v\|^2$.

(b) Let $h\ne\pm I$ be a Hermitian signed Pauli and $Q_h=(I-h)/2$. Then either $Q_h\mathcal C=0$, or $Q_h\mathcal C$ lies in a stabilizer code $\mathcal C'$ with $\dim\mathcal C'\le\dim\mathcal C$ and $\tau(\mathcal C')\le\tau(\mathcal C)+1$.

*Proof.* (a) $|\langle x|v\rangle|=|\langle x|P|v\rangle|\le\langle x|P|x\rangle^{1/2}\|v\|$, and $\langle x|P|x\rangle=|H|^{-1}\sum_{g\in H}\langle x|g|x\rangle\le|H\cap\mathcal Z|/|H|=2^{\tau(\mathcal C)}\dim\mathcal C\,2^{-n}$, since a non-diagonal Pauli has zero diagonal.

(b) If $h\in H$, $Q_h\mathcal C=0$. If $-h\in H$, $Q_h$ is the identity on $\mathcal C$; take $\mathcal C'=\mathcal C$. If $h$ commutes with $H$ and $\pm h\notin H$, put $H'=\langle H,-h\rangle$. If $h$ anticommutes with an element of $H$, let $H^0\le H$ be the centraliser of $h$, of index 2, and put $H'=\langle H^0,-h\rangle$. In both cases $H'$ is abelian, and $-I\notin H'$: an element $-gh=-I$ would need $h=g\in H$, which is excluded, since in the second case $h$ does not commute with the abelian group $H$. For the same reason $-h\notin H$, so $|H'|=2|H|$, resp. $2|H^0|=|H|$, and $\dim\mathcal C'\le\dim\mathcal C$. For $u\in\mathcal C$, $Q_hu$ is fixed by $-h$, since $-hQ_h=Q_h$, and by every $g\in H$ commuting with $h$, as $gQ_hu=Q_hgu=Q_hu$. So $Q_hu\in\mathcal C'$. Finally the subgroup $H$, resp. $H^0$, has index 2 in $H'$, so $|H'\cap\mathcal Z|\le2|H\cap\mathcal Z|$. $\square$

**Theorem 8.5 (code-term QUP).** Let $d\ge1$, $\tau\ge0$, integers $r\ge2$, $K\ge1$. Put $E=d^{2r-2}(2K)^{4r-6}$ and $c_t=(4^{\lfloor t/r\rfloor+1}-1)/3$. Let $0\le t\le K$ and $v=\sum_{i\le t}v_i$ with $v_i\in\mathcal C_i$, stabilizer codes with $\dim\mathcal C_i\le d$, $\tau(\mathcal C_i)\le\tau$. Then
$$2^n\mathrm{pk}(v)^2\le2^\tau E\,c_t\,\|v\|^2.$$

*Proof.* Induct on $t$, for all $\tau$ at once, with $d,r,K$ fixed. For $t=0$, $v=0$. Let $t\ge1$. Run the merging of S2300(3) on the codes $\mathcal C_i$: start with singleton clusters, and while no cluster has size at least $r$ and two clusters have $\|P_aP_b\|_{\mathrm{op}}\ge(2K)^{-1}$, merge them with S2300(2). Write $\eta=(2K)^{-1}$. A cluster of size $q$ has a code of dimension at most $d^q(2K)^{2(q-1)}$, by induction on merges, and $\tau$ of it is at most $\tau$, since the group of a merged code is a subgroup of the group of each part.

*Terminal case:* all final clusters have size at most $r-1$. Let $v_a$ be the sum of the $v_i$ in cluster $a$, $h\le K$ the number of clusters, $d_a\le d^{r-1}(2K)^{2(r-2)}$ their code dimensions. Since $|\langle v_a,v_b\rangle|=|\langle v_a|P_aP_b|v_b\rangle|\le\eta\|v_a\|\|v_b\|$ for $a\ne b$ and $\sum_{a\ne b}\|v_a\|\|v_b\|\le(h-1)\sum_a\|v_a\|^2$, we get $\|v\|^2\ge\frac12\sum_a\|v_a\|^2$. By Lemma 8.4(a) and Cauchy-Schwarz,
$$2^n\mathrm{pk}(v)^2\le2^\tau\Big(\sum_a\sqrt{d_a}\|v_a\|\Big)^2\le2^\tau\Big(\sum_ad_a\Big)\Big(\sum_a\|v_a\|^2\Big)\le2^\tau d^{r-1}(2K)^{2r-3}\|v\|^2\le2^\tau E\|v\|^2,$$
and $c_t\ge1$.

*Stop case:* a cluster $I$ with $r\le|I|=q\le2r-2$ appears, in a code $\mathcal C$ with group $H$, projector $P$, $\dim\mathcal C\le E$. Then $t\ge q\ge r$. Let $w=(I-P)v$. By Lemma 8.4(a), $2^n\mathrm{pk}(Pv)^2\le2^\tau E\|Pv\|^2$. Now $\frac1{|H|}\sum_{h\in H}Q_h=\frac12(I-P)$, with $Q_I=0$, and $Q_hP=0$ for $h\in H$. So
$$w=\frac2{|H|}\sum_{h\in H\setminus\{I\}}Q_hv,\qquad\frac1{|H|}\sum_{h\in H}\|Q_hw\|^2=\frac12\|w\|^2.$$
Fix $h\in H\setminus\{I\}$; then $h\ne\pm I$. Since $Q_hv_i=0$ for $i\in I$, $Q_hv=Q_hw=\sum_{i\notin I}Q_hv_i$. By Lemma 8.4(b) this is a sum of at most $t-q$ vectors from codes of dimension at most $d$ with $\tau$ at most $\tau+1$. By induction, and as $c_u$ is nondecreasing in $u$ and $q\ge r$,
$$2^n\mathrm{pk}(Q_hv)^2\le2^{\tau+1}E\,c_{t-r}\|Q_hw\|^2.$$
Averaging over $H$, with Cauchy-Schwarz for the average of $\|Q_hw\|$:
$$2^{n/2}\mathrm{pk}(w)\le2\sqrt{2^{\tau+1}Ec_{t-r}}\cdot\frac{\|w\|}{\sqrt2}=\sqrt{2^\tau\cdot4Ec_{t-r}}\,\|w\|.$$
Then $2^{n/2}\mathrm{pk}(v)\le2^{n/2}(\mathrm{pk}(Pv)+\mathrm{pk}(w))\le2^{\tau/2}\big(\sqrt E\|Pv\|+\sqrt{4Ec_{t-r}}\|w\|\big)\le2^{\tau/2}\sqrt{E(1+4c_{t-r})}\,\|v\|$, using $\|v\|^2=\|Pv\|^2+\|w\|^2$. Finally $1+4c_{t-r}=c_t$. $\square$

This is the induction of S4271 and S4394(A), run on code terms in place of states. At $d=1$ it is S4271(1) with the same $D+4b$.

**Corollary 8.6 (class QUP).** Let $\delta_0=\sum_{\beta\le K}f_\beta$ on $\mathbb F_2^n$, where each $f_\beta$ is a phase $\psi_\beta$ times a function with Walsh support in a subspace $L_\beta$, $\dim L_\beta\le\ell$. (Equivalently $f_\beta=\psi_\beta G_\beta\circ\Pi_\beta$, an arbitrary function of $\ell$ linear forms times one phase.) Put $L_K=\log_2(2K)$. Then for every integer $r\ge2$,
$$n<(2r-2)\ell+(4r-6)L_K+2\lfloor K/r\rfloor+1,$$
and consequently
$$n<4\sqrt{K(\ell+2L_K)}+2\ell+2L_K+1.$$
In particular if $\ell\le n/4$ and $L_K\le n/16$ then $K(\ell+2L_K)>(3n/8-1)^2/16$.

*Proof.* Let $\phi=\psi_\beta$, class $B$, $\mathcal C_\beta=\phi\cdot\mathrm{span}\{\chi_u:u\in L_\beta\}$. For $v\in L_\beta^\perp$ let $h_v$ be the operator $(h_vf)(x)=\overline{\phi(v)}\,(-1)^{x^TBv}f(x\oplus v)$. This is a signed Pauli with $X$-part $v$. By (0.1) it fixes $\phi$, and it fixes $\phi\chi_u$, $u\in L_\beta$, as $\chi_u(x\oplus v)=\chi_u(x)$. It is Hermitian with square $I$ because it fixes the full-support $\phi$: a Pauli $\gamma X^vZ^w$ has $(\gamma X^vZ^w)^2=\pm\gamma^2 I$, a scalar, and that scalar must be 1. The $h_v$ commute, because a product of two of them in either order fixes $\phi$ and they differ by a sign. So $\{h_v\}$ is a stabilizer group of order $2^{n-\dim L_\beta}$, and $-I$ is not in it. Its code has dimension $2^{\dim L_\beta}$ and contains the independent functions $\phi\chi_u$, so it equals $\mathcal C_\beta$. Only $h_0=I$ is diagonal, so $\tau(\mathcal C_\beta)=0$.

Take $v$ the vector of $\delta_0$: $|v\rangle=2^{-n/2}|0\rangle$ in the normalisation $|f\rangle=2^{-n/2}\sum_xf(x)|x\rangle$. Then $2^n\mathrm{pk}(v)^2=1$, $\|v\|^2=2^{-n}$. Theorem 8.5 with $t=K$, $d=2^\ell$, $\tau=0$ gives $2^n\le2^{(2r-2)\ell}(2K)^{4r-6}c_K$, and $c_K<\frac434^{\lfloor K/r\rfloor}$, with $\log_2\frac43<1$. This is the first inequality.

For the second let $\Theta=2\ell+4L_K>0$, and $r=\max(2,\lceil\sqrt{2K/\Theta}\rceil)$. Then $\sqrt{2K/\Theta}\le r\le\sqrt{2K/\Theta}+2$. So $2\lfloor K/r\rfloor\le\sqrt{2K\Theta}$, and $(2r-2)\ell+(4r-6)L_K=r\Theta-2\ell-6L_K\le\sqrt{2K\Theta}+2\ell+2L_K$. Add, and note $2\sqrt{2K\Theta}=4\sqrt{K(\ell+2L_K)}$. For the last claim, $n-2\ell-2L_K-1\ge n-\frac n2-\frac n8-1$. $\square$

*Tests.* $\ell=0$: the phases themselves, and the bound is the QUP in the number of terms, $n\lesssim4\sqrt{K\cdot2L_K}$. $K=1$: a single function $\psi G\circ\Pi$, the first inequality at $r=2$ reads $n<2\ell+2+0+1$. Truth is $n\le\ell$; the factor 2 in front of $\ell$ is the price of $d^{2r-2}$. Characters: $K=1$, $\ell=n$, no contradiction. Tower with $\ell=0$, $K=2^{n/2}$: no contradiction. $n=1$: $\delta_0=\frac12(1+(-1)^x)$, $K=1$, $\ell=1$, $r=2$: $1<2+2+1$.

**Reading.** Take $\ell=\log_2\sigma$: each class has a structured spectrum of up to $\sigma$ characters inside a subspace of size $\sigma$. Then the number of classes alone satisfies $K\gtrsim n^2/(\log_2\sigma+\log_2K)$, although the number of terms can be as large as $K\sigma$. Previously only $K\gtrsim n/\ell$ was available, from Proposition 8.1. So the QUP bound is really a bound on classes when the within-class spectra have small rank. Allowing arbitrary juntas on $n^{0.9}$ linear forms in each class costs only a factor $n^{0.9}$ in $K$.

Grouping: a class with $\sigma_\beta$ terms splits into $\lceil\sigma_\beta/(\ell+1)\rceil$ pieces of spectral rank at most $\ell$. So for every $\ell\ge0$ the corollary applies with $K'\le K+s/(\ell+1)$. At $\ell\approx\log_2s$ this reads $K\log s+s\gtrsim n^2$: the $\log$ of the QUP is removed unless the classes are almost all singletons.

**Where it stops.** A class of $\sigma$ generic characters has spectral rank $\sigma-1$, and its code has dimension $2^{\sigma-1}$. To eliminate the class with a Pauli, the Pauli must stabilise all of its characters. So nothing here gives $s\ge n^{2+\epsilon}$ for unstructured spectra: with $\ell=\sigma$ the bound is $K\sigma\gtrsim n^2$, which is the QUP again. This is the exact place where structure in the spectrum is needed.

## 9. Coefficient norm (S4498) and depth (S4490)

**Proposition 9.1 (sampling).** Let $f=\sum_jc_j\phi_j$ on $\mathbb F_2^n$, $\Lambda=\sum_j|c_j|>0$, $\epsilon\in(0,1]$ and $t\ge4\Lambda^2(n+2)/\epsilon^2$. There are $j_1,\dots,j_t$ with
$$\Big\|f-\frac\Lambda t\sum_{a\le t}\omega_{j_a}\phi_{j_a}\Big\|_\infty\le\epsilon,\qquad\omega_j=c_j/|c_j|.$$
In particular, from the tower or the norm form, which have $\Lambda=1$: $\delta_0$ is within $\frac13$ in sup norm of an average of $36(n+2)$ phases.

*Proof.* Sample $j_a$ independently with probability $|c_j|/\Lambda$. For fixed $x$, $\Lambda\omega_{j_a}\phi_{j_a}(x)$ has mean $f(x)$, and real and imaginary parts in $[-\Lambda,\Lambda]$. By Hoeffding each part deviates by more than $\epsilon/\sqrt2$ with probability at most $2\exp(-t\epsilon^2/(4\Lambda^2))\le2e^{-(n+2)}$. A union bound over $2^n$ points and two parts gives $4\cdot2^ne^{-(n+2)}<1$. $\square$

**Reading for item (d).** The class of decompositions of bounded coefficient norm contains the two optimal examples. By 9.1, for this class no method that tolerates a sup-norm error of $\frac13$ can prove more than $O(n)$. So a bound on $\Lambda$ alone gives nothing through approximation, and any use of it must be exact. For the exact statement at $\Lambda=1$: normalising $\phi_j(0)=1$, $\sum c_j=1=\sum|c_j|$ forces $c_j>0$, so $\delta_0$ is a convex combination. In the real case, this is a probability distribution on quadratic forms such that $q(x)$ is an unbiased bit at each $x\ne0$. I found no proof that such a distribution needs $s\gg n^2$.

**Corollary 9.2 (depth).** In a decomposition of $\delta_0$ over $\mathbb Q(i)$ of depth $D=\max_j(-v_\pi(c_j))$, for every $B$ some term has $\mathrm{rk}(B_j+B)\ge2n-D$. If the classes lie within rank distance $\rho$ of $B_0+U$, then $D\ge2\,\mathrm{iso}(U)-\rho$. At the minimal depth $D=n$: for every $B$ some $B_j+B$ is nonsingular.

*Proof.* Theorem 2.1(3) with $Z=\mathbb F_2^n$, and with $Z$ as in the proof of Theorem 3.3. $\square$

*Test.* Characters: $B=0$, rank 0, $D=2n$: equality. Tower at $n=2$: $D=2$. For $B=\begin{pmatrix}a&b\\b&c\end{pmatrix}$, $\det B=ac+b$ and $\det(B+H)=ac+b+1$, so exactly one of $B$, $B+H$ is nonsingular, for each of the 8 forms.

Together with S1481 ($\deg\le D$), this says nothing new about $Q$: no bound on $s$ in terms of $D$ alone comes out. The depth question remains S1485.

## 10. Anatomy of a cheap decomposition (S4499)

Fix $0\le k<n$, a set $A$ of size $k$, $C=[n]\setminus A$, $n'=n-k$. Let $\mathbf 1_{\Lambda_k}=\sum_{j\le s}c_j\phi_j$, $\ell_0=\log_2s$. Let $\psi_j$ be as in Lemma 1.1, of class $B_j[C]$; $s'\le s$ is the number of distinct $\psi_j$.

**Theorem 10.1.**

(1) *No compression.* For every $B\in\mathrm{Sym}_C(\mathbb F_2)$ and every subspace $Z\le\mathbb F_2^C$, some $j$ has $\mathrm{cork}_Z(B_j[C]+B)\le\ell_0$. In particular the rank diameter of the pinned classes is at least $n'-\ell_0$.

(2) *Not near a small space.* If every $B_j[C]$ is within rank distance $\rho$ of an affine subspace of dimension $m$, then $\lfloor n'/(m+1)\rfloor\le\ell_0+\rho$. For every spanning set $(C_b)$ of $\mathrm{span}\{B_j[C]+B_1[C]\}$, $\sum_b\lceil\mathrm{rk}(C_b)/2\rceil\ge n'-\ell_0$.

(3) *Close pairs and clusters.* If $s\le2^{n'-1}$, two distinct non-orthogonal $\psi_j$ have rank distance at most $2\log_2(2(s-1))$. The merging run of S2300(3) on the $\psi_j$ ends with a cluster of at least $1+(n'-\ell_0-1)/3$ terms.

(4) *Spectral structure.* If the terms split into $K$ groups, each group of the form (one phase)$\cdot$(function with Walsh support in a subspace of dimension at most $\ell$), then $n'<4\sqrt{K(\ell+2L_K)}+2\ell+2L_K+1$.

(5) *Not a group.* The group generated by the $\phi_j\bar\phi_1$ has order at least $2^{\lceil n'/2\rceil}$.

(6) *Asymmetry.* Some term has defect at least $\lfloor n'/2\rfloor-\ell_0$. If $n\ge9$, some term has defect at least $N_k-1$ and $S_n$-orbit at least $\binom n{N_k-1}$, with $N_k-1\ge\lfloor(n-3)/4\rfloor$.

*Proof.* Merge equal $\psi_j$ (Lemma 1.1). (1) is Theorem 2.1(2) on $\mathbb F_2^C$, with $s'\le s$. (2) is Theorem 3.3 on $\mathbb F_2^C$, and ranks and span dimensions do not increase on principal submatrices. (3) is Theorems 5.1 and 5.2(1) on $\mathbb F_2^C$; there $L'=\log_2(2s')\le\ell_0+1$, and $s'\ge2$ since $n'\ge1$.

(4) A group of the stated form restricts to a function of the same form on the affine set $\{x_A=1\}$: the phase restricts to a phase, up to a character and a scalar (Section 0), and a Walsh support in $L$ projects to a Walsh support in the image of $L$ under coordinate projection, of dimension at most $\ell$. Apply Corollary 8.6 on $\mathbb F_2^C$.

(5) The map $\theta\mapsto\theta(\cdot\oplus\mathbf 1_A)/\theta(\mathbf 1_A)$ from normalised phases on $\mathbb F_2^n$ to normalised phases on $\mathbb F_2^C$ is a homomorphism, and it maps $\phi_j\bar\phi_1$ to $\psi_j\bar\psi_1$. So the group upstairs has order at least that of the group generated by the $\psi_j\bar\psi_1$, and Theorem 7.1 applies on $\mathbb F_2^C$.

(6) Twins of $\phi_j$ inside $C$ are twins of $\psi_j$, as $(ab)$ fixes $\mathbf 1_A$ for $a,b\in C$. So $\delta(\psi_j)\le\delta(\phi_j)$, the defect of $\psi_j$ being taken in $C$. Apply Proposition 6.3 on $\mathbb F_2^C$. The second claim is Theorems 6.1(3), 6.2(2). $\square$

**For $s<n^3$.** Then $\ell_0<3\log_2n$. For fixed $k$:

- the pinned classes are not within rank distance $\rho$ of any affine subspace of dimension $m$ when $\lfloor n'/(m+1)\rfloor\ge\rho+3\log_2n$. In particular $m\ge n'/(3\log_2n+1)-1$, and every reference form has a class at rank distance at least $n'-3\log_2n$;
- some two terms are at rank distance at most $6\log_2n+2$, and a merging cluster has at least $n'/3-\log_2n-O(1)$ terms;
- the group generated has order at least $2^{n'/2}$, a factor $2^{n/2-o(n)}$ above $s$;
- some term has defect at least $n'/2-3\log_2n-1$, and $S_n$-orbit at least $\binom n{\lfloor(n-3)/4\rfloor}$. A set of low-defect or low-orbit phases never suffices;
- if the spectrum in each of $K$ classes has rank at most $\ell\le n/8$, then $K(\ell+2L_K)\gtrsim n^2$.

Each item is exact on some example. Tower: (2) half-rank form, (5), (6) twin form. Norm form: (3) close-pair threshold, (2) isotropy, (5). Characters: (1). $\mathcal F_\delta$: (6) orbit form.
