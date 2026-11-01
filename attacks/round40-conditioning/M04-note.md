# M04 note: the gadget of S4532, constant-weight maps, the exponent

Round 40, line M04. Every proof in full. Ids S4570-S4579.

Conventions. $\mathbb F_4=\{0,1,\omega,\omega^2\}$, $\bar x=x^2$, $N(x)=x\bar x$, $\mathrm{Tr}(x)=x+\bar x$. So $N(x)=1$ iff $x\ne0$, and on $\mathbb F_4^*$, $\bar x=x^{-1}$. A $(h,m,k)$ **map** is $F=(f_1,\dots,f_m):\mathbb F_2^h\to\mathbb F_2^m$ with quadratic coordinates, $F(0)=0$, $|F(x)|=k$ for all $x\ne0$. By Lemma 2.2 of `attacks/round23-capture/53-compute-E.md`, $\sum_j(-1)^{f_j}=(m-2k)+2k\delta_0$. For a quadratic $f$ with $f(0)=0$ let $2\rho$ be the rank of its polar form. Then $\mathrm{wt}(f)=2^{h-1}(1+\eta2^{-\rho})$ with $\eta\in\{0,\pm1\}$. We call $f$ **of type L** if $\rho=1,\eta=1$; equivalently $f=1+\mathbf 1_W$ with $W$ a subspace of codimension 2.

## 1. Divisibility

**Proposition 1.1 (S4570).** Let $F$ be an $(h,m,k)$ map, $k\ge1$. Then $2^{\lceil h/2\rceil-1}$ divides $k$, and
$$m\ \ge\ \tfrac43(1-2^{-h})\,k\ \ge\ \tfrac23(1-2^{-h})\,2^{\lceil h/2\rceil}.$$
No independence hypothesis is needed. More generally, if $\sum_{j}n_j(-1)^{f_j}=N\delta_0$ with integers $n_j$ of gcd 1, $N\ne0$, and quadratic $f_j$, $f_j(0)=0$, then $2^{\lceil h/2\rceil}$ divides $N$. Hence $\sum_j|n_j|\ge 2^{\lceil h/2\rceil}$.

*Proof.* A quadratic $f$ has weight $0$ or $2^{h-1}$ or $2^{h-1}\pm2^{h-1-\rho}$, $\rho\le\lfloor h/2\rfloor$ (Dickson), so $2^{\lceil h/2\rceil-1}\mid\mathrm{wt}(f)$. Summing $|F(x)|$ over $x$ gives $\sum_j\mathrm{wt}(f_j)=(2^h-1)k$, and $2^h-1$ is odd. This gives the first claim. If $f\ne0$ and $f(0)=0$, then $1+f\ne0$ is quadratic, so it has weight at least $2^{h-2}$ and $\mathrm{wt}(f)\le\frac342^h$. Terms $f_j=0$ only help. So $(2^h-1)k\le\frac34m2^h$.

For the second claim sum $\sum_jn_j(-1)^{f_j}=N\delta_0$ over $x$: $2^hN'-2\sum_jn_j\mathrm{wt}(f_j)=N$, where $N'=\sum_jn_j=N$ (evaluate at $0$). So $(2^h-1)N=2\sum_jn_j\mathrm{wt}(f_j)$, whose right side is divisible by $2^{\lceil h/2\rceil}$. Finally $\sum_j|n_j|\ge|\sum_jn_j|=|N|$. $\square$

*Remarks.* (1) This removes pm-independence, and the parity of $h$, from Lemma 2.3 of `53-compute-E.md`. The proof there used 39 Cor 6.3. Weight divisibility is enough. (2) The class of "bounded integer coefficients" is the true scope: a real decomposition with $|n_j|\le B$ has $s\ge2^{\lceil h/2\rceil}/B$. The gadget has $B=2$ and the $t$-fold tensor has $B=2^t$, so the bound reads $7^t\ge4^t$. (3) Tight at $h=2,4$ and $h=6$: $(2,1,1)$, $(4,3,2)$, $(6,6,4)$, with $\lceil\frac23(1-2^{-h})2^{h/2}\rceil=1,3,6$. Restriction of the gadget to a hyperplane gives $(5,6,4)$, also tight.

**Corollary 1.2 (class exponent).** Let $E_{\rm cw}(h)$ be the least number of phases in a decomposition of $\delta_0$ coming from an $(h,m,k)$ map, that is, $m+1$, or $m$ if $m=2k$. Then $E_{\rm cw}(h)>\frac232^{h/2}$ for all $h$. Hence $h/\log_2E_{\rm cw}(h)<h/(\frac h2-\log_2\frac32)$, which is below $2.49$ at $h=6$, below $2.35$ at $h=8$, below $2.27$ at $h=10$, and tends to $2$. So $E_{\rm cw}(h)>2^{0.4h}$ whenever $2^{0.1h}\ge\frac32$, that is, for $h\ge6$. For $h\le5$, $E(h)\ge2^{0.4h}$ by the table of S0039 and S4523: $E(1..4)=2,2,4,4$, $E(5)\ge5>4$. **So no constant-weight map at any $h$, taken alone, has exponent above $\frac52$.** Tensor powers do not change the ratio $h/\log_2E$.

*Proof.* If $m=2k$ then $m\ge2^{\lceil h/2\rceil}$ by 1.1. Otherwise $m+1\ge\frac232^{h/2}(1-2^{-h})+1>\frac232^{h/2}$. $\square$

## 2. Structure of the gadget

Let $f_j=q_j+q_6$ for $j\ne6$, with $q_j$ as in S4532. Then $|F(x)|=4$ for $x\ne0$ is the identity of S4532 multiplied by $8\omega_6$.

**Theorem 2.1 (S4571).** Put $a_1=x_0+x_1$, $a_2=x_0+x_3+x_4$, $b_1=x_5$, $b_2=x_2+x_4$, $c_1=x_0$, $c_2=x_2$. These six forms are a basis of the dual of $\mathbb F_2^6$. Put $a=a_1\omega+a_2\omega^2$, $b=b_1\omega+b_2\omega^2$, $c=c_1\omega^2+c_2\omega$ in $\mathbb F_4$, and
$$G(a,b,c)=a\bar b+\omega^2b\bar c+c\bar a .$$
Then $f_1=N(a)$, $f_2=N(b)$, $f_5=N(c)$, and $f_3,f_4,f_7$ are $N(a)+N(b)+N(c)+\mathrm{Tr}(\lambda G)$ for $\lambda=\omega,\omega^2,1$ respectively. Moreover:

1. $G(x)=0$ iff at most one of $a,b,c$ is nonzero.
2. All six functions are Hermitian forms on $\mathbb F_4^3$: three of rank 1, $E_1,E_2,E_3$ (the sides of a triangle in $PG(2,4)$), and three of rank 3, $H_\lambda$ (three Hermitian curves). So $F$ is a map on the 21 points of $PG(2,4)$: every point lies on exactly two of the six curves.
3. Each $\mathrm{Tr}(\lambda G)$, $\lambda\ne0$, and each $H_\lambda$ is bent. So $G:\mathbb F_2^6\to\mathbb F_2^2$ is vectorial bent. Its fibres have sizes 10, 18, 18, 18.
4. The sum of the six functions is $0$. So $F$ lands in the even-weight code. With $\mathrm{wt}/2$ mod 2 as quadratic form, it is a quadratic map onto a subset of the 15 singular points of the parabolic quadric $Q(4,2)$, with no nontrivial zero.

*Proof of the formulas.* Direct substitution, using $x_0=c_1$, $x_1=a_1+c_1$, $x_2=c_2$, $x_3=a_2+b_2+c_1+c_2$, $x_4=b_2+c_2$, $x_5=b_1$ (here $c_1,c_2$ are the coordinates of the theorem, before the conjugation below). Write $\hat c=c_1\omega+c_2\omega^2=\bar c$. First,
$q_6=1+(1+x_0+x_1)(1+x_0+x_3+x_4)=a_1+a_2+a_1a_2$, $q_2+q_6=x_2+x_4+x_5+x_2x_5+x_4x_5=b_1+b_2+b_1b_2$, $q_5+q_6=x_0+x_2+x_0x_2=c_1+c_2+c_1c_2$. Next, expanding,
$$\begin{aligned}
f_3&=\textstyle\sum_{\rm blocks}+a_1b_1+a_2b_2+a_2b_1+a_1c_1+a_1c_2+a_2c_1+b_1c_1+b_2c_2,\\
f_4&=\textstyle\sum_{\rm blocks}+a_1b_1+a_1b_2+a_2b_2+a_1c_2+a_2c_1+a_2c_2+b_1c_2+b_2c_1+b_2c_2,\\
f_7&=\textstyle\sum_{\rm blocks}+a_1b_2+a_2b_1+a_1c_1+a_2c_2+b_1c_1+b_1c_2+b_2c_1,
\end{aligned}$$
where $\sum_{\rm blocks}=N(a)+N(b)+N(c)$ and $N(a)=a_1+a_2+a_1a_2$. In the basis $\omega,\omega^2$: $\mathrm{Tr}(uv)=u_1v_1+u_2v_2$, $\mathrm{Tr}(\omega uv)=u_1v_2+u_2v_1+u_2v_2$, $\mathrm{Tr}(\omega^2uv)=u_1v_1+u_1v_2+u_2v_1$, $\mathrm{Tr}(u\bar v)=u_1v_2+u_2v_1$, $\mathrm{Tr}(\omega u\bar v)=u_1v_1+u_2v_2+u_2v_1$, $\mathrm{Tr}(\omega^2u\bar v)=u_1v_1+u_2v_2+u_1v_2$. Comparing, $f_3,f_4,f_7$ have cross terms $\mathrm{Tr}(\lambda a\bar b+\bar\lambda a\hat c+\omega^2\lambda b\hat c)$, with $\lambda=\omega,\omega^2,1$. Since $\mathrm{Tr}(\bar\lambda a\hat c)=\mathrm{Tr}(\lambda\bar a\bar{\hat c})=\mathrm{Tr}(\lambda c\bar a)$ and $\hat c=\bar c$, this is $\mathrm{Tr}(\lambda G)$.

*Proof of 1.* If two coordinates vanish, $G=0$. If exactly one vanishes, $G$ is a product of two nonzero elements, times a unit. If none vanishes, put $p=a/b$, $q=\omega^2b/c$, $r=c/a$, using $\bar y=y^{-1}$. Three nonzero elements of $\mathbb F_4$ sum to $0$ iff they are distinct, and then their product is $1$. Here $pqr=\omega^2\ne1$.

*The count.* Let $z$ be the number of zero coordinates of $x\ne0$. If $z=2$, then $N(a)+N(b)+N(c)=1$ and $G=0$, so all $H_\lambda=1$, and $|F|=1+3$. If $z=1$, the sum of norms is $0$, and $G\ne0$, so two of the three $\mathrm{Tr}(\lambda G)$ are 1, and $|F|=2+2$. If $z=0$, the sum of norms is 1, two of the $H_\lambda$ vanish, and $|F|=3+1$. This reproves S4532 by hand.

*Proof of 2.* $N(x_i)$ and $\mathrm{Tr}(\lambda a\bar b)$ are Hermitian, and the Gram matrix of $H_\lambda$ has unit diagonal and entries of norm 1 off it. Its determinant is $1+1+1+1+\mathrm{Tr}(\lambda\cdot\omega^2\lambda\cdot\lambda)=\mathrm{Tr}(\omega^2)=1$, using $\lambda^3=1$ and the formula $\det=d_1d_2d_3+\sum_id_i+\mathrm{Tr}(t_{12}t_{23}t_{31})$ for norm-one off-diagonal entries. All forms are invariant under $\mathbb F_4^*$. A point lies on two curves by the count.

*Proof of 3.* The Hermitian rank of $T_\lambda=\mathrm{Tr}(\lambda G)$ is 3 by the same formula: $\det T_\lambda=\mathrm{Tr}(\omega^2)=1$. A nondegenerate Hermitian form on $\mathbb F_4^3$ is equivalent to $N(u_1)+N(u_2)+N(u_3)$, which has polar rank 6 and weight $9+27=36$. So all $H_\lambda,T_\lambda$ are bent of weight 36. If $n_y=|G^{-1}(y)|$, then each $T_\lambda$ gives $n_y+n_{y'}=36$ for a pair of nonzero values, so $n_y=18$ for $y\ne0$, and $n_0=10$, in agreement with 1.

*Proof of 4.* $|F(x)|$ is even. Weight-4 words are singular for $\mathrm{wt}/2$, and $F\ne0$ off $0$. $\square$

*Remark 2.2 (geometry).* Each side of the triangle is tangent to each unital: a side has 2 vertices, which lie on no unital, and 3 further points, each on exactly one unital, and a line meets a unital in 1 or 3 points. Two unitals meet in 3 points, off the triangle. The vertices of the triangle lie on no $H_\lambda$. The 9 side points form the unital of $I=N(a)+N(b)+N(c)$, for which the triangle is self-polar.

*Remark 2.3 (spread family).* Restricting to $c=0$ gives, on $\mathbb F_4^2$, the five forms $N(a),N(b),N(a)+N(b)+\mathrm{Tr}(\lambda a\bar b)$, $\lambda\in\mathbb F_4^*$, the last three with Gram determinant $1+N(\lambda)=0$. These are all five rank-1 Hermitian forms on $\mathbb F_4^2$, the spread family of S4471. So S4471 is the $(4,5,4)$ map, and the gadget is a $(6,6,4)$ map extending it.

**Proposition 2.4 (symmetry).** The group $\mathrm{Aut}$ of $g\in GL_6(2)$ permuting $\{f_j\}$ has order 54. Its elements are the $\mathbb F_4$-linear monomial maps with an even permutation of the coordinates and with $G\circ g=\mu G$, $\mu\in\mathbb F_4^*$, and the conjugate-linear monomial maps with an odd permutation and with $G\circ g=\mu G$. Its kernel on the six functions is the scalars, its image is $S_3\times\mathbb Z_3$ of order 18, and $g_9(a,b,c)=(c,a,\omega^2b)$ has order 9 and fixes every $H_\lambda$.

*Proof.* $g$ preserves rank, so it permutes the three $E_i$, hence the subspaces $\{x_i=0\}$, hence the three axes. So $g$ is a block permutation $\pi$ composed with $g_i\in GL_2(2)$, and $GL_2(2)=\{y\mapsto sy\}\cup\{y\mapsto s\bar y\}$. It also permutes $\{H_\lambda\}$, so it permutes $\{T_\lambda\}$, which means $G\circ g=L\circ G$ with $L$ additive and bijective: $L(y)=\mu y$ or $\mu\bar y$.
If the $g_i$ are neither all linear nor all conjugate-linear, some pair of blocks gets a cross term $\kappa uv$ or $\kappa\bar u\bar v$. In the basis $\omega,\omega^2$ the forms $\mathrm{Tr}(\lambda uv)$, $\lambda\in\mathbb F_4^*$, have matrices $\{1_2,P,P^2\}$ and the forms $\mathrm{Tr}(\lambda u\bar v)$ have matrices $\{J,PJ,P^2J\}$, where $P$ has rows $(1,1),(1,0)$ and $J$ is the swap. These triples are disjoint, and all cross terms of $T_\lambda$ lie in the second. So nonuniform patterns fail.
Write $G=\kappa_1a\bar b+\kappa_2b\bar c+\kappa_3c\bar a$ with $\kappa=(1,\omega^2,1)$. Monomial maps preserve the product $\kappa_1\kappa_2\kappa_3$, since $s\bar t\cdot t\bar r\cdot r\bar s=N(s)N(t)N(r)=1$. Even permutation with no conjugation, and odd permutation with conjugation, keep the shape $a\bar b,b\bar c,c\bar a$. Then $L(y)=\mu\bar y$ is impossible by shape, and $L(y)=\mu y$ agrees with the product since $\mu^3=1$. Even permutation with conjugation, and odd permutation with no conjugation, give the shape $\kappa_1'\bar ab+\kappa_2'\bar bc+\kappa_3'\bar ca$ with product $\omega^2$. The shape forces $L(y)=\mu\bar y$, so the target is $\mu\bar G=\mu(\bar ab+\omega\bar bc+\bar ca)$, of product $\mu^3\omega=\omega$. This is a contradiction.
Count: for each of the 3 admissible permutations in each of the two families, the scalars $(s,t,r)$ map onto the 9 triples of product 1 with fibres of size 3, and 3 of those 9 triples are allowed (one for each $\mu$). This gives $3\cdot3\cdot3=27$ elements in each family. The kernel on functions has trivial permutation and $\mu=1$, so it is the scalars. The rest is direct: $g_9^3=\omega^2$. $\square$

**Theorem 2.5 (field form; S4571).** $\mathbb F_2[g_9]\cong\mathbb F_{64}$, so identify $\mathbb F_2^6$ with $\mathbb F_{64}$, $g_9$ being multiplication by $\zeta$ of order 9. Let $\mathcal N(x)=x^9$ be the norm to $\mathbb F_8$, and $\psi_\gamma(x)=(-1)^{\mathrm{Tr}_{8/2}(\gamma\mathcal N(x))}$. Then, after rescaling $x$ so that $\{x:\mathcal N(x)=1\}$ is the union of the three punctured axes,
$$\{H_\lambda\}=\{\gamma\in\mathbb F_8:\mathrm{Tr}\,\gamma=1,\gamma\ne1\},\qquad N(a)+N(b)+N(c)=\mathrm{Tr}_{8/2}\mathcal N,\qquad\{T_\lambda\}=\ker\mathrm{Tr}_{8/2}\setminus0 .$$
So the seven rank-3 forms $T_\lambda,H_\lambda,I$ are exactly the nonzero elements of the norm-form group of S4492 at $c=3$.

*Proof.* Since $g_9^3=\omega^2$ is a scalar, $g_9^6+g_9^3+1=0$. The polynomial $y^6+y^3+1$ is the ninth cyclotomic polynomial, irreducible over $\mathbb F_2$ because 2 has order 6 mod 9. So $\mathbb F_2[g_9]\cong\mathbb F_{64}$, $\mathbb F_2^6$ is one-dimensional over it, and $\mathbb F_2[g_9^3]$ is the original $\mathbb F_4$.

The quadratic forms on $\mathbb F_{64}$ with $Q(0)=0$ are uniquely $\mathrm{Tr}_{64/2}(\beta_0x+\beta_1x^3+\beta_2x^5)+\mathrm{Tr}_{8/2}(\gamma x^9)$ (dimension $6+6+6+3=21$). Invariance under $x\mapsto\omega x$ kills $\beta_0,\beta_2$. Invariance under $x\mapsto\zeta x$ gives $\beta_1\zeta^3=\beta_1$, so $\beta_1=0$. So the $g_9$-invariant forms invariant under scalars are exactly the eight forms $\mathrm{Tr}_{8/2}(\gamma x^9)$. Now $G\circ g_9=G$ by direct substitution, and $I\circ g_9=I$. So $\{0,I,T_\lambda,I+T_\lambda\}$ is this group of eight forms.

Let $\Pi\subset\mathbb F_8$ be the plane of the $T_\lambda$. The common zeros of $\Pi$ are the $x$ with $\mathcal N(x)\in\Pi^\perp=\{0,\nu_0\}$. Replacing $x$ by $x_0x$ with $\mathcal N(x_0)=\nu_0$ we get $\nu_0=1$, $\Pi=\ker\mathrm{Tr}_{8/2}$, and the punctured axes are $\mu_9$.

It remains to see that $I$ is $\gamma=1$. The element $g:(a,b,c)\mapsto(a,\omega b,\omega^2c)$ has $G\circ g=\omega^2G$, by substitution. So $g\in\mathrm{Aut}$, $g$ has order 3, it fixes $I$, and it acts on the $T_\lambda$ as a 3-cycle. The Sylow 3-subgroup of $\mathrm{Aut}$ has index 2, so it is normal and contains both $g$ and $g_9$. It has order 27, so $\langle g_9\rangle$ has index 3 in it and is normal, and $g$ normalises $\langle g_9\rangle$. Hence $g$ normalises the field $\mathbb F_2[g_9]$, and $g(x)=\kappa x^{2^i}$ for some $\kappa,i$. On forms this acts as $\gamma\mapsto(\gamma\mathcal N(\kappa))^{2^{-i}}$. Since it preserves $\ker\mathrm{Tr}_{8/2}$ and Frobenius does too, $\mathcal N(\kappa)$ preserves $\ker\mathrm{Tr}_{8/2}$ under multiplication, so $\mathcal N(\kappa)=1$. Thus $g$ acts on $\mathbb F_8$ as a power of Frobenius, nontrivial since it moves the $T_\lambda$. Its only fixed element outside $\Pi$ is $\gamma=1$. As $I\notin\Pi$ is fixed, $I$ is $\gamma=1$. $\square$

So in field form, with $P_i=\mathbb F_4\zeta^i+\mathbb F_4\zeta^{i+1}$, $i=0,1,2$, and $\gamma_1,\gamma_2,\gamma_3$ the roots of $y^3+y^2+1$ in $\mathbb F_8$,
$$8\delta_0(x)=2+\sum_{i=0}^2(2\cdot\mathbf 1_{P_i}(x)-1)+\sum_{l=1}^3(-1)^{\mathrm{Tr}_{8/2}(\gamma_lx^9)}\quad\text{on }\mathbb F_{64}.$$
Check at $x=1$: $1\in P_0,P_2$, so the middle sum is $1$; each $\gamma_l$ has trace 1, so the last sum is $-3$; total $0$.

## 3. Classification of (6,6,4) maps

By 1.1 an $(6,m,k)$ map with $m\le6$ has $m=6,k=4$. So these are the shortest constant-weight maps at $h=6$.

**Theorem 3.1 (S4572).** Up to $GL_6(2)$ and permutation of the $f_j$ there are exactly two $(6,6,4)$ maps.

- **Class A:** the map of Theorem 2.1. Weights $48,48,48,36,36,36$. Automorphism group of order 54.
- **Class B:** on $(p,q,s)\in(\mathbb F_2^2)^3$, with $L(u)=u_1+u_2$, $N(u)=u_1+u_2+u_1u_2$, $\langle u,v\rangle=u_1v_1+u_2v_2$, $t(u,v)=N(u)+L(v)+\langle u,v\rangle$,
$$f_1=e(p_1,q_1,s_1),\ f_2=e(p_2,q_2,s_2),\ f_3=N(p)+N(q)+N(s),\ f_4=t(q,s),\ f_5=t(s,p),\ f_6=t(p,q),$$
where $e(y_1,y_2,y_3)=0$ iff $y_1=y_2=y_3$. Weights $48,48,36,40,40,40$. Automorphism group of order 6.

So S4532 is not unique: class B is a second, genuinely different 7-term decomposition $8\delta_0=2+\sum_j(-1)^{f_j}$. It has rank distances $2,2,4,4,4,6$ from the doubled phase, against $2,2,2,6,6,6$ for class A.

*Step 0: weights.* Write $\mathrm{wt}(f_j)=32(1+\eta_j2^{-\rho_j})$. Then $\sum_j\mathrm{wt}(f_j)=252$ gives $\sum_j\eta_j2^{-\rho_j}=\frac{15}8$. A non-L function has $\eta2^{-\rho}\le\frac14$, so the number $a$ of type-L functions satisfies $\frac a2+\frac{6-a}4\ge\frac{15}8$, that is, $a\ge2$. If $a=2$, the other four have values summing to $\frac78$, each in $\{\frac14,\frac18\}$ or $\le0$. So three have $\rho=2,\eta=1$ (weight 40) and one has $\rho=3,\eta=1$ (weight 36).

*Step 1: restriction.* Let $f_1$ be of type L, $f_1=1+\mathbf 1_W$. Each nonzero $x\in W$ lies in exactly one further zero set, so the sets $(Z_j\cap W)\setminus0$, $j\ne1$, partition the 15 points of $W\setminus0$. Each has at least 3 points, because $1+f_j|_W$ is a nonzero quadratic on $\mathbb F_2^4$ and so has weight at least 4. So each has exactly 3 points, and $Z_j\cap W$ is a 2-dimensional subspace, being a minimum-weight word of $\mathrm{RM}(2,4)$ through $0$. They form a spread of $W$, and $f_j|_W$ has weight 12. In particular $W_i\cap W_j$ has dimension 2 for two type-L functions.

*Step 2: $a\le3$.* Suppose $f_1,\dots,f_4$ have type L. Any three $W_i$ meet only in $0$. By Step 1, exactly $6\cdot3=18$ points lie in two $W_i$, $4\cdot6=24$ in one, and $21$ in none. A point in no $W_i$ lies on $Z_5$ and $Z_6$. By Step 1, $Z_5$ meets each $W_i$ in 3 nonzero points, which lie in only that $W_i$. So $|Z_5|=1+21+12=34$ and $\mathrm{wt}(f_5)=30$, which is not divisible by 4. This contradicts 1.1.

*Step 3: $a=3$.* The triple intersection is $0$, so $\mathbb F_2^6=A\oplus B\oplus C$ with $W_1=\{a=0\}$, $W_2=\{b=0\}$, $W_3=\{c=0\}$. Let $h_1,h_2,h_3$ be the other functions, and for $x\ne0$ let $z$ be the number of zero blocks. Then exactly $2-z$ of the $h_i$ vanish at $x$. So $\sum_ih_i\equiv z+1\equiv\epsilon:=N(a)+N(b)+N(c)$, also at $x=0$. Put $T_i=h_i+\epsilon$. Then $T_1+T_2+T_3=0$, and $T_i$ vanishes on the three axes (where $z=2$, $h_i=1=\epsilon$). A quadratic form vanishing on the blocks is a sum of cross bilinear forms: $T_i=\phi^i_{AB}+\phi^i_{AC}+\phi^i_{BC}$. Put $\Phi=(T_1,T_2)$, with values in $V=\mathbb F_2^2$. For $z=1$, say $c=0$, $a,b\ne0$: $\epsilon=0$ and exactly one $h_i$ vanishes, so $\Phi(a,b,0)\ne0$. For $z=0$: $\epsilon=1$, two $h_i$ vanish, so exactly one $T_i$ vanishes, $\Phi\ne0$. So $\Phi_{AB},\Phi_{AC},\Phi_{BC}$ are nonsingular bilinear maps $\mathbb F_2^2\times\mathbb F_2^2\to V$, and $\Phi\ne0$ on triples of nonzero blocks.

A nonsingular bilinear map gives a 2-dimensional subspace $\{M_a\}$ of $M_2(\mathbb F_2)$ with invertible nonzero elements. Then $\{M_aM_{a_0}^{-1}\}$ contains $1$ and an element with no eigenvalue in $\mathbb F_2$, so it is a copy of $\mathbb F_4$. This identifies $A,B,V$ with $\mathbb F_4$ so that $\Phi_{AB}=ab$. Next, for fixed $c\ne0$, $a\mapsto\Phi_{AC}(a,c)$ is an additive bijection of $\mathbb F_4$: $y\mapsto sy$ or $y\mapsto s\bar y$. A sum $sy+t\bar y$ with $st\ne0$ is singular, so the three nonzero $c$ all give the same kind. So $\Phi_{AC}=a^{\alpha}\kappa(c)$, $\alpha\in\{\pm1\}$ on nonzero $a$, with $\kappa$ an additive bijection. Identify $C$ with $\mathbb F_4$ via $\kappa$. Likewise $\Phi_{BC}=\ell\,b^\beta c^\gamma$ with $\ell\in\mathbb F_4^*$, $\beta,\gamma\in\{\pm1\}$.

Put $a=\omega^{A}$ etc. Then $p=ab,q=a^\alpha c,r=\ell b^\beta c^\gamma$ have exponents $P=A+B$, $Q=\alpha A+C$, $R=l+\beta B+\gamma C$ in $\mathbb Z_3$. We need $p+q+r\ne0$, that is, $P,Q,R$ never pairwise distinct. Fix $P,Q$; then $A$ is free and $R=l+\beta P+\gamma Q-(\beta+\alpha\gamma)A$. If $\beta+\alpha\gamma\ne0$, every $R$ occurs, a contradiction. So $\beta=-\alpha\gamma$. For $P\ne Q$ we need $R\ne-(P+Q)$, that is, $l+(\beta+1)P+(\gamma+1)Q\ne0$. This fails for all $l$ unless $\beta=\gamma=-1$, and then it says $l\ne0$. So $\alpha=\beta=\gamma=-1$, $\ell\ne1$: $\Phi=ab+\bar ac+\ell\bar b\bar c$. Replacing $b$ by $\bar b$ gives $G_\ell=a\bar b+\ell b\bar c+c\bar a$, and $\{T_i\}=\{\mathrm{Tr}(\lambda G_\ell)\}_{\lambda\ne0}$. Theorem 2.1 is $\ell=\omega^2$. Since $G_\ell(\bar a,\bar b,\bar c)=\overline{G_{\bar\ell}(a,b,c)}$, coordinatewise conjugation carries $\ell$ to $\bar\ell$. So $a=3$ gives exactly class A.

*Step 4: $a=2$.* Let $f_1,f_2$ be of type L, $f_3$ of weight 36, and $f_4,f_5,f_6$ of weight 40. Put $\phi_j=(-1)^{f_j}$ and $\hat\phi(u)=\sum_x\phi(x)(-1)^{u\cdot x}$. From $\sum_j\phi_j=8\delta_0-2$ we get $\sum_j\hat\phi_j(u)=8$ for $u\ne0$. The transforms are as follows.

- Type L: $\hat\phi(u)=32$ on $W^\perp\setminus0$ and $0$ off $W^\perp$.
- $j=4,5,6$: let $R_j$ be the radical, of dimension 2. As $\eta\ne0$, $f_j$ vanishes on $R_j$ and descends to a bent $b_j$ on $\mathbb F_2^6/R_j$ of weight 10. So $\hat\phi_j$ is supported on $S_j=R_j^\perp$, with values $\pm16$ and $\hat\phi_j(0)=-16$.
- $j=3$: $\hat\phi_3=\pm8$, $\hat\phi_3(0)=-8$. Let $\mathcal M=\{u:\hat\phi_3(u)=-8\}$. Since $\sum_u\hat\phi_3(u)=64$, $|\mathcal M|=28$.

Reduce $\sum_j\hat\phi_j(u)=8$ mod 32: for $u\ne0$, $u\in\mathcal M$ iff $u$ lies in an odd number of $S_4,S_5,S_6$. This also holds at $u=0$. So $\mathbf 1_{\mathcal M}=\mathbf 1_{S_4}+\mathbf 1_{S_5}+\mathbf 1_{S_6}$ over $\mathbb F_2$. The left side is the dual of the quadratic bent $f_3$, so it is a quadratic bent function. Each $\mathbf 1_{S_j}$ is a product of two affine forms from $R_j$, of polar rank 2. Polar rank 6 forces $\mathbb F_2^6=R_4\oplus R_5\oplus R_6$. Write $u=(u_4,u_5,u_6)$ in the dual blocks, so $S_j=\{u_j=0\}$. Let $z(u)$ be the number of zero blocks. Then $\mathcal M=\{z\text{ odd}\}$.

By Step 1, $f_j|_{W_1}$ has weight 12 for $j\ne1$, so $\sum_{u\in W_1^\perp}\hat\phi_j(u)=4\sum_{x\in W_1}\phi_j(x)=-32$. For $j=3$ this gives $\hat\phi_3=-8$ on the three points of $W_1^\perp\setminus0$, so these have $z=1$. For $j=4,5,6$ it gives $\sum_{u\in W_1^\perp\setminus0}\hat\phi_j(u)=-16$. As each of the three points lies in exactly one $S_j$, each $S_j$ contains exactly one of them, and $\hat\phi_j=-16$ there. Hence $W_1^\perp=\{0,(0,\alpha_5,\alpha_6),(\alpha_4,0,\alpha_6),(\alpha_4,\alpha_5,0)\}$ with $\alpha_j\ne0$, that is, $W_1=\{\alpha_4(r_4)=\alpha_5(r_5)=\alpha_6(r_6)\}$. Likewise $W_2$ with $\alpha_j^*$.

If $\alpha_4=\alpha_4^*$, the nonzero $r\in R_4$ with $\alpha_4(r)=0$ gives a point of $W_1\cap W_2\cap Z_4$, which is impossible. So $\alpha_j\ne\alpha_j^*$, and $(\alpha_j,\alpha_j^*)$ are coordinates on $R_j$: write $x=(p,q,s)$ with $p\in R_4$, $q\in R_5$, $s\in R_6$. Then $f_1=e(p_1,q_1,s_1)$ and $f_2=e(p_2,q_2,s_2)$. Let $e_1,e_2,e_3=e_1+e_2$ be the nonzero functionals on each block.

Now $f_4=b_4(q,s)$ is bent of weight 10. Let $\sigma(v,w)=\hat b_4(v,w)/4$. Consider $u=(0,v,w)$. If $v,w\ne0$, then $z=1$, so the sum over $j\ne3$ is $16$, and $\sigma(v,w)=1$ unless $u\in W_1^\perp\cup W_2^\perp$, where $\sigma=-1$. So $D=\{\sigma=-1\}$ contains $(0,0),(e_1,e_1),(e_2,e_2)$, no other point with $v,w\ne0$, and $|D|=6$ since $\hat b_4$ sums to $16$. Also $\mathbf 1_D$ is quadratic on $\mathbb F_2^4$, so $\sum_{d\in D}d=0$. Thus the three further points, all on the axes, sum to $(e_3,e_3)$. This leaves $\{(e_3,0),(0,e_1),(0,e_2)\}$ or $\{(0,e_3),(e_1,0),(e_2,0)\}$.

For $u=(0,v,0)$, $v\ne0$: $z=2$, so $\hat\phi_4(u)+\hat\phi_6(u)=0$. So on the block $q$, the minus sets of $f_4$ and $f_6$ are complementary in $\{e_1,e_2,e_3\}$. The same holds for the other two blocks. If $f_4$ has minus set $\{e_3\}$ in block $q$, then $f_6$ has $\{e_1,e_2\}$ in $q$, and so $\{e_3\}$ in $p$, and $f_5$ has $\{e_1,e_2\}$ in $p$ and $\{e_3\}$ in $s$. The other option is obtained by exchanging $q,s$. So we may assume the first. Inverting the transform, for $(q,s)\ne0$,
$$(-1)^{b_4(q,s)}=-\tfrac12\Big(1+(-1)^{q_1+s_1}+(-1)^{q_2+s_2}+(-1)^{q_1+q_2}+(-1)^{s_1}+(-1)^{s_2}\Big),$$
and one reads off $b_4=t(q,s)$ on basis points and on $q=s=(1,1)$. The other two are the cyclic shifts. Finally $f_3=f_1+f_2+f_4+f_5+f_6$, because the sum of all $f_j$ is $0$ ($|F|$ is even), and the cross terms cancel, giving $N(p)+N(q)+N(s)$.

*Step 5: class B is a map.* The table of $t(u,v)$, $u,v\in\{0,\mathsf a=(1,0),\mathsf b=(0,1),\mathsf c=(1,1)\}$, has rows $u=0$: $0,1,1,0$; $u=\mathsf a$: $1,1,0,0$; $u=\mathsf b$: $1,0,1,0$; $u=\mathsf c$: $1,1,1,1$. The group generated by the row swap $\mathsf a\leftrightarrow\mathsf b$ and the cyclic shift of $(p,q,s)$ preserves the family. Number of zeros among the six functions, by orbit representatives:

| $(p,q,s)$ | zeros | | $(p,q,s)$ | zeros |
|---|---|---|---|---|
| $(\mathsf a,0,0)$ | $f_2,f_4$ | | $(\mathsf c,\mathsf c,\mathsf c)$ | $f_1,f_2$ |
| $(\mathsf c,0,0)$ | $f_4,f_5$ | | $(\mathsf a,\mathsf a,\mathsf b)$ | $f_4,f_5$ |
| $(\mathsf a,\mathsf a,0)$ | $f_2,f_3$ | | $(\mathsf a,\mathsf a,\mathsf c)$ | $f_1,f_4$ |
| $(\mathsf a,\mathsf b,0)$ | $f_3,f_6$ | | $(\mathsf c,\mathsf c,\mathsf a)$ | $f_1,f_5$ |
| $(\mathsf a,\mathsf c,0)$ | $f_3,f_6$ | | $(\mathsf a,\mathsf b,\mathsf c)$ | $f_4,f_6$ |
| $(\mathsf c,\mathsf a,0)$ | $f_3,f_5$ | | $(\mathsf a,\mathsf c,\mathsf b)$ | $f_5,f_6$ |
| $(\mathsf c,\mathsf c,0)$ | $f_3,f_5$ | | $(\mathsf a,\mathsf a,\mathsf a)$ | $f_1,f_2$ |

Orbit sizes: $(\mathsf a,0,0)$ gives 6 points, $(\mathsf c,0,0)$ 3; among two-block points, $(\mathsf a,\mathsf a,0)$ 6, $(\mathsf a,\mathsf b,0)$ 6, $(\mathsf a,\mathsf c,0)$ 6, $(\mathsf c,\mathsf a,0)$ 6, $(\mathsf c,\mathsf c,0)$ 3; among three-block points $(\mathsf a,\mathsf a,\mathsf a)$ 2, $(\mathsf c,\mathsf c,\mathsf c)$ 1, $(\mathsf a,\mathsf a,\mathsf b)$ 6, $(\mathsf a,\mathsf a,\mathsf c)$ 6, $(\mathsf c,\mathsf c,\mathsf a)$ 6, $(\mathsf a,\mathsf b,\mathsf c)$ together with $(\mathsf a,\mathsf c,\mathsf b)$ 6. Total $9+27+27=63$.

*Step 6: automorphisms of class B.* An automorphism permutes $\{f_1,f_2\}$ and $\{f_4,f_5,f_6\}$, hence $\{R_4,R_5,R_6\}$. If it fixes all six functions, it preserves each block and each of the six nonzero points of $W_1^\perp,W_2^\perp$, so it fixes $e_1,e_2$ on each block, so it is the identity. A transposition of $f_5,f_6$ fixing $f_4$ would swap the blocks $q,s$ and preserve $D$, but $D$ has one point on one axis and two on the other. So the group embeds in $\mathbb Z_2\times\mathbb Z_3$, and the row swap and cyclic shift realise it. $\square$

## 4. The exchange relation

Notation of Theorem 2.1: $\psi_i=(-1)^{E_i}$, $E_1=N(a),E_2=N(b),E_3=N(c)$; $\psi=\psi_1\psi_2\psi_3=(-1)^{I}$; $\chi_\lambda=(-1)^{T_\lambda}$, $\lambda\in\mathbb F_4^*$. Let $Y=G^{-1}(0)$, the union of the three axes.

**Theorem 4.1 (S4573).** Let $A=1+\psi_1+\psi_2+\psi_3$ and $B=\psi+\sum_\lambda\chi_\lambda$. Then:

1. $A=B$. Equivalently $4\cdot\mathbf 1_Y=1+\sum_\lambda\chi_\lambda=2+\psi_1+\psi_2+\psi_3-\psi_1\psi_2\psi_3$, that is, $2\cdot\mathbf 1_Y-1=\mathrm{Maj}_3(\psi_1,\psi_2,\psi_3)=\frac12(\psi_1+\psi_2+\psi_3-\psi_1\psi_2\psi_3)$.
2. $8\delta_0=(1+\psi)A$ is the tower, with $\psi\psi_1=\psi_2\psi_3$ and so on.
3. $8\delta_0=(1+\psi)B$ is the norm-form decomposition of S4492 at $c=3$.
4. $8\delta_0=A+\psi B$ is S4532, in the form $2+\psi_1+\psi_2+\psi_3+\sum_\lambda\psi\chi_\lambda$.

So S4532 is a mixture of the tower and the norm form, one half from each. It has 7 terms because $A\ni1$ and $\psi B\ni\psi\cdot\psi=1$ overlap in one phase.

*Proof.* Let $z$ be the number of zero blocks of $x$. Then $A=2z-2$. By Theorem 2.1(1), $\sum_\lambda\chi_\lambda=-1$ for $z\le1$, $=3$ for $z\ge2$, and $\psi=(-1)^{3-z}$. So $B$ takes the values $-2,0,2,4$ at $z=0,1,2,3$, the same as $A$. Then 1 follows, the last formula being the usual Fourier expansion of majority on three bits. (Since $\psi_i=1$ iff block $i$ vanishes, $\mathrm{Maj}_3(\psi)=1$ iff $z\ge2$.) Next, $(1+\psi)A=\prod_i(1+\psi_i)$ because $A\psi=\psi+\psi_2\psi_3+\psi_1\psi_3+\psi_1\psi_2$. This is 2. For 3, $(1+\psi)B=(1+\psi)(1+\sum_\lambda\chi_\lambda)$ because $(1+\psi)\psi=1+\psi$, and $\{I,T_\lambda,I+T_\lambda,0\}$ is the norm group by Theorem 2.5. For 4, $A+\psi B=(1+\psi)A$. Expand with $\psi\cdot\psi=1$. $\square$

*Reading.* Let $f$ be any function with $(1+\psi)f=2\cdot2^{g}\delta_0$ for a phase $\psi$ with $\psi(0)=1$. If $f$ has two decompositions $\mathcal A,\mathcal B$ into phases, then $\mathcal A+\psi\mathcal B$ is a decomposition of $\delta_0$ with $|\mathcal A|+|\mathcal B|-|\mathcal A\cap\psi\mathcal B|$ terms. To gain, $\psi\mathcal B$ must share phases with $\mathcal A$. In tensor powers this gives nothing new: for $f^{(1)}f^{(2)}$ the best assignment of $\{\mathcal A,\mathcal B\}\otimes\{\mathcal A',\mathcal B'\}$ to the four cosets of $\langle\psi^{(1)},\psi^{(2)}\rangle$ is the tensor of the gadget, 49 terms.

*Generalisation that was tried.* Let $q=2^{c'}$, $x\in\mathbb F_{q^6}$, $\mathcal N(x)=x^{q^3+1}$, and $\Pi=\ker\mathrm{Tr}_{q^3/q}$. Then $Y_q=\{\mathcal N(x)\in\mathbb F_q\}$ is the zero set of the group $\Pi$ of $q^2$ phases. In $PG(2,q^2)$ it is the orbit of size $q^2-q+1$ of a Singer subgroup, a Kestenband arc, and at $q=2$ the triangle. The norm form factors over $Y_q$ and the analogue of $\mathcal B$ exists. What is missing for $q\ge4$ is the analogue of $\mathcal A$: a second decomposition of $\mathbf 1_{Y_q}$ overlapping a twist of the first. At $q=2$ it comes from the low Fourier sparsity of $\mathrm{Maj}_3$, and three blocks are forced: the same count with $r$ blocks, $g$ value bits and $G=0$ exactly for $z\ge r-1$ gives $2^g=2+2^{g-1}$ at $z=r-2$, so $g=2$, and then $|F|$ fails at $z=r-4$, so $r\le3$.

## 5. The case $h=8$

To improve $\sigma\ge6/\log_27$ at $h=8$ one needs $E(8)\le13$. For maps this means $(8,m,8)$ with $m\le12$, since $8\mid k$ by 1.1 and $k=16$ needs $m\ge22$. Set $\phi_j=(-1)^{f_j}$, $\hat\phi(u)=\sum_x\phi(x)(-1)^{u\cdot x}$. From Lemma 2.2 of route 53, $\sum_j\hat\phi_j(u)=2k$ for $u\ne0$. A type-L function has $\hat\phi=2^{h-1}$ on $W^\perp\setminus0$ and $0$ off $W^\perp$. Call the points of $W^\perp\setminus0$ L-points.

**Lemma 5.1 (S4574).** In a $(6,11,8)$ map there are exactly nine type-L functions and two equal functions $b,b$ with $b$ bent of weight 36. The lines $W_i^\perp$ are pairwise disjoint and partition the 27 nonzero points of $\mathcal M=\{\hat\phi_b=-8\}$. Such maps exist: on $\mathbb F_4^3$ take $b=N(x_1)+N(x_2)+N(x_3)$ and the nine rank-1 forms $N(\ell(x))$, $\ell$ a point of the Hermitian curve $\sum_iN(\ell_i)=0$ of the dual plane.

*Proof.* Write $\mathrm{wt}=32(1+\eta2^{-\rho})$ and measure $t=8\eta2^{-\rho}$. Then $\sum\mathrm{wt}=8\cdot63$ gives $\sum_jt_j=38$. L has $t=4$, others $t\le2$, so the number $a$ of L satisfies $4a+2(11-a)\ge38$, $a\ge8$, and $a\ne11$. For $u\ne0$, $\sum_j\hat\phi_j(u)=16$, and L contributes 32 on its L-points.
- $a=8$: the rest are three functions with $t=2$, values $\pm16$ on 4-dimensional subspaces $S_j$. Mod 32, every $u\ne0$ lies in an odd number of $S_j$. So $\sum_j|S_j\setminus0|=45\ge63$, false.
- $a=10$: the last function has $t=-2$, so $\rho=2$, and its transform would be nonzero at all $u\ne0$, but its support has 16 points.
- $a=9$: the last two have $t$-values $(2,0)$ or $(1,1)$. In the case $(2,0)$, the first has support of 15 nonzero points; the second, balanced of half-rank $\rho'\le2$, has transform divisible by 32 unless $\rho'=2$, in which case its support has 16 points. Mod 32 every $u\ne0$ lies in an odd number of these supports, so $63\le31$, false.
- In the case $(1,1)$, both are bent of weight 36. Then $32\,l(u)+\hat\phi+\hat\phi'=16$, with $l(u)$ the number of L-lines through $u$. So $l=0$ forces both $+8$, $l=1$ forces both $-8$, and $l\ge2$ is impossible. So $\hat\phi=\hat\phi'$ off $0$, and both are $-8$ at $0$. Thus $b=b'$, and $\mathcal M\setminus0$ is the disjoint union of the nine lines.

Existence. Let $x\ne0$ have $w$ nonzero coordinates. The curve consists of the nine points $e_i+te_j$, $i<j$, $t\in\mathbb F_4^*$. If both $x_i,x_j\ne0$ exactly one $t$ gives $\ell(x)=0$; if exactly one is nonzero, none; if both vanish, all three. So $w=1,2,3$ give $3,1,3$ forms vanishing at $x$, and $b$ vanishes at $x$ iff $w=2$, counted twice. So every $x\ne0$ lies on exactly 3 of 11 zero sets. $\square$

**Theorem 5.2 (S4574).** There is no $(8,m,8)$ map with $m\le12$. Hence every map at $h=8$ has $m\ge13$, $E_{\rm cw}(8)\ge14$, and constant-weight maps cannot improve $E(8)\le14$.

*Proof.* $m\ge11$ by 1.1. Put $t=16\eta2^{-\rho}$. Here $\sum_j\hat\phi_j(u)=16$ for $u\ne0$. L has value 128, half-rank 2 has values $\pm64$, half-rank 3 has $\pm32$ on an affine subspace of codimension 2, and bent has $\pm16$. All but the bent values are divisible by 32, so the number $\beta$ of bent functions is odd.

*$m=11$.* $\sum_jt_j=79$ with $t_j\le8$ and $t\in\{8,4,2,1,0,-1,\dots\}$, and $88-79=9$ can be written as a sum of deficits $8-t\in\{4,6,7,8,9,\dots\}$ only as $9$. So ten functions are L and one is bent. Then $128\,l(u)\pm16=16$ gives $l(u)=0$ for all $u\ne0$, which is absurd.

*$m=12$.* $\sum_jt_j=63$. If no function is L then $\sum t_j\le48$. So $f_1$ is L, $f_1=1+\mathbf 1_{W_1}$. On $W_1$ the other eleven functions form a $(6,11,8)$ map. By 5.1 nine of them are L on $W_1$ and two coincide on $W_1$ and are bent there.

A bent function on $\mathbb F_2^8$ has polar rank at least 4 on $W_1$. So every bent function is among those two. As $\beta$ is odd, $\beta=1$. Let $b$ be the bent function, $\hat\phi_b=16(-1)^{\mathbf 1_{\mathcal M}}$. Reducing mod 64: on $u\ne0$, $\mathbf 1_{\mathcal M}(u)=\sum_j\mathbf 1_{S_j}(u)$ over $\mathbb F_2$, the sum over the $n_3$ functions of half-rank 3, $S_j$ their supports. Both sides have degree at most 2, so the identity extends to $u=0$. The left side has polar rank 8, each term polar rank 2. So $n_3\ge4$, and the directions of the $S_j$ are the perps of independent 2-dimensional $R_j$, if $n_3=4$.

With $a$ type-L functions and $n$ others: $a+n_3+n+1=12$ and $63\le8a+2n_3+4n+1=45+4a-2n_3$. So $4a\ge18+2n_3\ge26$, $a\ge7$, and $a+n_3\ge11$. So $a=7$, $n_3=4$, $n=0$.

Each other type-L function $f_i$ is L on $W_1$: its polar rank is 2, so it is not one of the two bent ones on $W_1$. So $\dim(W_i\cap W_1)=4$ and $W_i^\perp\cap W_1^\perp=0$. By symmetry the seven lines $W_i^\perp$ are pairwise disjoint, giving 21 L-points. At an L-point $u$, $128+\sum_{j}\hat\phi_j(u)+\hat\phi_b(u)=16$, with the sum over the four half-rank 3 functions. In units of 16: $2\sum_j\pm1\le-6$, so $u$ lies in at least 3 of the four supports. With $R_1\oplus\dots\oplus R_4=\mathbb F_2^8$, the supports are $\{u_j=v_j\}$ in dual block coordinates, and at most $1+4\cdot3=13$ points lie in at least three of them. As $21>13$ this is a contradiction. $\square$

*Remark.* The chain of least $m$ with $k=8$: $8,10,11,\ge13$ at $h=2,4,6,8$. With $k=4$: $4,5,6$ at $h=2,4,6$. Extremal $h=2\log_2k+2$: $m=1,3,6,\ge13$, so $m/2k=\frac12,\frac34,\frac34,\ge\frac{13}{16}$. The gadget is the end of a short chain: $(2,4,4)\subset(4,5,4)\subset(6,6,4)$, and the natural doubling $(8,12,8)$ does not exist.

## 6. Real rank of $\delta_0$ at $h=5,6$

**Theorem 6.1 (S4575).** $\delta_0$ on $\mathbb F_2^5$, and on $\mathbb F_2^6$, is not a linear combination of $6$ real phases $(-1)^{f}$, $f$ quadratic. So the real rank is exactly $7$ at $h=5$ and at $h=6$, and the open values of S4524 are settled. Moreover, every real 7-term decomposition at $h=6$ with denominator $N=8$ and positive coefficients is $8\delta_0=2+\sum_j(-1)^{f_j}$ up to a phase factor, with $F$ of class A or B.

*Proof.* The upper bound is S4532 and its restriction. The bound $s\ge6$ is S4524, at $h=6$ by restriction to a hyperplane. Take $h\in\{5,6\}$ and suppose $\sum_{j=1}^6c_j\phi_j=\delta_0$ with independent phases, $c_j\ne0$, and $\phi_j(0)=1$ (a sign goes into $c_j$).

*Reduction to integers.* Row $0$ of $\Phi=(\phi_j(x))$ is not in the span of the other rows, since $c$ annihilates those rows but not row 0. Pick five further rows so that the $6\times6$ matrix $M$ is invertible. Then $c_j$ is a cofactor over $\det M$. Since $M$ is $\pm1$, $\det M=32D$ with $|D|\le6$ by Hadamard ($216/32$), and the cofactors are $16C_j$ with $|C_j|\le3$ ($55.9/16$). So $c_j=C_j/(2D)$. Write $c_j=n_j/N$ with $\gcd(n_j)=1$. Then $N\mid2D$, and $8\mid N$ by 1.1, since $\lceil h/2\rceil=3$. So $4\mid D$, $|D|=4$, $N=8$ and $n_j=\pm C_j$. Thus $n_j\in\{\pm1,\pm2,\pm3\}$ and $\sum_jn_j=8$.

For any base index $i$, multiply by $\phi_i$. With $f_l'=f_l+f_i$, evaluation at $x\ne0$ gives
$$\sum_{l\ne i}n_lf_l'(x)=4\qquad(x\ne0)\quad\text{as integers.}\tag{6.1}$$
We use three forbidden outcomes, each for $h\ge5$: (a) a quadratic equal to $1+\delta_0$; (b) quadratics $g,g'$ with $g(0)=g'(0)=0$ and $(1+g)(1+g')=\delta_0$, of degree at most 4; (c) $f_l'=f_{l'}'$ for $l\ne l'$, which contradicts independence.

*Parity.* Let $O$ be the set of odd $n_j$. By (6.1) with $\sum_jf_j$ taken in $\mathbb F_2$, $\sum_{j\in O}f_j=0$. Since $\gcd=1$, $|O|\ne0$. $|O|=2$ gives (c). As $\sum n_j$ is even, $|O|\in\{4,6\}$.

*All $n_j>0$.* The partitions of 8 into six parts with parts at most 3 are $(3,1^5)$ and $(2,2,1^4)$. The first gives a map $(h,5,4)$ against 1.1 ($m\ge5.17$). The second, with base a part 2, gives a map $(h,6,4)$ with two equal coordinates. At $h=6$ this contradicts Theorem 3.1, in which all coordinates are distinct. At $h=5$, let $f_a$ be the repeated function: $Z_a\setminus0$ lies on no other zero set. Put $u=4\eta2^{-\rho}$. Then $2u_a+\sum_{i\le4}u_i=7$. If some $f_i$ were of type L, with zero set $W$ of dimension 3, then $f_a|_W$ has a nonzero zero in $W$, since a nonzero quadratic $1+f_a|_W$ on $\mathbb F_2^3$ has weight at least 2, and that point lies on three zero sets. So $u_i\le1$ for all $i$, hence $u_a=2$. So $f_a$ is of type L with subspace $W_a$, and $f_i=1$ on $W_a\setminus0$. Then $f_i|_{W_a}=1+\delta_0$ on $\mathbb F_2^3$, of degree 3, which is absurd.

*Some $n_j<0$.* Listing six nonzero integers in $\{\pm1,\pm2,\pm3\}$ with sum 8, $|O|\in\{4,6\}$, and at most two negative (three negatives would need three positives of sum at least 11), we get the ten cases below. In each, take as base an index with $n_i=3$ and call $f_l'$ by their coefficients.

| case | $n$ | argument from (6.1) |
|---|---|---|
| 1 | $3,3,1,1,1,-1$ | if the other 3 has $f=0$ the rest is at most 3; so it is 1 off $0$: (a) |
| 2 | $3,3,3,1,1,-3$ | mod 3: the two 1's sum to 1: (a) for their sum |
| 3 | $3,3,3,1,-1,-1$ | mod 3: $(f_1,f_{-1},f_{-1}')\in\{(1,0,0),(0,1,1)\}$: (c) |
| 4 | $3,3,3,3,-1,-3$ | mod 3: $-f_{-1}\equiv1$, impossible |
| 5 | $2,2,3,1,1,-1$ | $s=f_2+f_2'\ge1$ in all parity patterns of the odd ones: (b) |
| 6 | $2,2,3,3,-1,-1$ | same, the pattern $(0,1,1)$ needs $s=3$: (b) |
| 7 | $2,2,3,3,1,-3$ | $s\in\{0,2\}$: (c) |
| 8 | $2,-2,3,3,1,1$ | the two 1's are not both 0, else $2(f_2-f_{-2})=4$: (b) |
| 9 | $2,-2,3,3,3,-1$ | the other two 3's are not both 0, likewise: (b) |
| 10 | $-2,-2,3,3,3,3$ | mod 3: $f_{-2}+f_{-2}'\equiv1$: (a) for their sum |

In cases 5-9, with base a 3, the odd coefficients other than the base have even sum of their $f'$ by parity. For instance in case 5 the patterns of $(f_1,f_1',f_{-1})$ are $(0,0,0),(1,1,0),(1,0,1),(0,1,1)$, and (6.1) gives $s=2,1,2,2$. In case 6 the patterns of $(f_3,f_{-1},f_{-1}')$ give $s=2,1,1$ and $(0,1,1)$ is impossible. In case 7, $(f_3,f_1,f_{-3})$ gives $s=2,0,2$ and $(0,1,1)$ is impossible.

*The last claim.* With all $n_j>0$, $N=8$, seven parts, the only partition is $(2,1^6)$. Base the part 2. This is an $(h,6,4)$ map. $\square$

The list is complete: if the evens are $(2,2)$ the odds sum to 4 and contain a negative: $(3,1,1,-1),(3,3,-1,-1),(3,3,1,-3)$. If they are $(2,-2)$ the odds sum to 8: $(3,3,1,1),(3,3,3,-1)$. If they are $(-2,-2)$ the odds are $(3,3,3,3)$. If there are no evens: one negative $-1$ gives $(3,3,1,1,1)$, one negative $-3$ gives $(3,3,3,1,1)$, $(-1,-1)$ gives $(3,3,3,1)$, $(-1,-3)$ gives $(3,3,3,3)$, and $(-3,-3)$ needs positives of sum 14, too many.

## 7. Conditioning of the span, and the exponent

**Proposition 7.1 (S4576).** Let $V_A$ be the 7-dimensional span of class A, $V_A=\mathrm{span}(1,\psi_1,\psi_2,\psi_3,\phi_\lambda)$, $\phi_\lambda=(-1)^{H_\lambda}$. Up to sign, these seven are the only phases in $V_A$. So they are the only phase basis, and $\lambda^*(V_A)$ of the brief equals the $\lambda_{\min}$ of this list. Its Gram matrix has eigenvalues $\frac34,\frac34,\frac98,\frac98$ and $\nu/8$ with $\nu^3-26\nu^2+156\nu-108=0$. So $\lambda^*(V_A)=0.0993\ldots$ and $K_{V_A}(0)=64$, while $s/\lambda^*=70.5$.

*Proof.* Inner products: $\mathbb E\psi_i=-\frac12$, $\mathbb E\psi_i\psi_j=\frac14$, $\mathbb E\phi_\lambda=-\frac18$, and $\mathbb E\psi_i\phi_\lambda=\mathbb E\phi_\lambda\phi_{\lambda'}=-\frac18$, because $E_i+H_\lambda$ and $H_\lambda+H_{\lambda'}$ have Hermitian rank 3 by the determinant formula of 2.1. On $\mathbf 1^\perp$ in each triple the Gram matrix acts as $\frac34$ and $\frac98$. On the symmetric vectors it is, in the basis $1,\sum\psi_i,\sum\phi_\lambda$, with characteristic polynomial $\mu^3-\frac{13}4\mu^2+\frac{39}{16}\mu-\frac{27}{128}$. With $\mu=\nu/8$ this is the stated cubic.

Let $v=\alpha_0+\sum_i\alpha_i\psi_i+\sum_\lambda\beta_\lambda\phi_\lambda$ be $\pm1$-valued. Put $\alpha_t=\sum\alpha_i$, $\beta_t=\sum\beta_\lambda$, $A_0=\alpha_0-\alpha_t$. On $z=0$, resp. $z=1$ with block $i$ zero, $G$ takes all nonzero values, so for every $\lambda$ and $i$:
$$A_0+\beta_t-2\beta_\lambda=\pm1,\qquad A_0-\beta_t+2\alpha_i+2\beta_\lambda=\pm1 .$$
At $x=0$, $v(0)=\alpha_0+\alpha_t+\beta_t=A_0+2\alpha_t+\beta_t=\pm1$.

A Clifford phase in the complex span is real up to a constant. Indeed every element of $V_A$ is invariant under $\mathbb F_4^*$. So, normalised by $v(0)=1$, $v$ takes one value $\kappa$ on the nonzero points of each $\mathbb F_4$-line, and on $\mathbb F_2^2$ the values $(1,\kappa,\kappa,\kappa)$ of a Clifford phase force $\kappa=\pm1$, since $i^{a_1},i^{a_2},\pm i^{a_1+a_2}$ cannot all equal $\pm i$. So it suffices to find the $\pm1$-valued quadratic phases.

If the $\beta_\lambda$ are not all equal, they take values $b,b+1$, with $\tau\in\{1,2\}$ of them equal to $b+1$, and the second family forces all $\alpha_i$ equal to $a/2$. The equations give $A_0=1-b-\tau$, $a=2b+2\tau-2$, and at $x=0$, $8b+6\tau-5=\pm1$. The solutions are $(\tau,b)=(1,0)$, $(2,-1)$, which give $\pm\phi_\lambda$, and $(1,-\frac14)$, $(2,-\frac34)$, which give $\pm(\phi_\lambda-2\delta_0)$, of $\mathbb F_2$-degree 6.

If all $\beta_\lambda=b$, then $\sum_\lambda\phi_\lambda=\psi A-1$ by 4.1, so $v$ is a function of the block pattern in $\{\pm1\}^3$ with equal Fourier coefficient $b$ on $12,13,23,123$. A Boolean function on three bits has coefficients in $\frac14\mathbb Z$, so $4b^2\le1$ leaves $b=0$, $|b|=\frac14$ or $|b|=\frac12$. $|b|=\frac12$ forces $v=\pm\frac12(\psi_1\psi_2+\psi_1\psi_3+\psi_2\psi_3+\psi_1\psi_2\psi_3)$, which has value $\pm2$ at the pattern $(1,1,1)$. For $|b|=\frac14$ the coefficients are odd multiples of $\frac14$, so $v$ has odd weight on the pattern cube. As each pattern has an odd number of points in $\mathbb F_2^6$, $v$ has odd weight, so it is not quadratic. For $b=0$, $v$ is $\pm1$ or $\pm\psi_i$. $\square$

Class B has $\lambda_{\min}\approx0.0993$ too: its symmetric block is $\frac18$ of a matrix with characteristic polynomial $\nu^4-32\nu^3+330\nu^2-1194\nu+756$, with least root about $0.7946$.

**The constant $\sigma$.** With $A(p)$ as in S0067, $\sigma\ge\log_2A(p)/\log_2p$ for every $p$. The data of route 53 give $2.137$ at $p=7$, $2.101$ at $p=14$, $2.05$ at $p=15$, $2.01$ at $p=8$, $2.008$ at $p=16$, $1.98$ at $p=13$. So the hand value is $\sigma\ge6/\log_27$ and the data at $p=8,16$ do not add to it. To improve it one needs $A(p)>p^{2.137}$: $A(8)>85$, $A(16)>376$; or $E(8)\le13$, $E(9)\le18$, $E(10)\le25$, $E(12)\le48$.

**Proposition 7.2 (S4577).** Let $\mathcal C$ be the class of tensor products of decompositions coming from constant-weight maps. Then every member of $\mathcal C$ on $h$ bits with $s$ terms has $h/\log_2s<2.22$. Also, no member of $\mathcal C$ has $s\le2^{0.4h}$. Hence the exact-spanning exponent of $\mathcal C$ lies in $[2.137,2.22)$, and $\mathcal C$ cannot push the universal exponent to $\frac52$.

*Proof.* A tensor product has $h/\log_2s\le\max_i h_i/\log_2s_i$. So we need $\sup_hh/\log_2E_{\rm cw}(h)$. By 3.1 and 1.1 the value at $h=6$ is $6/\log_27$, and for $h\le5$ it is at most $2$ ($E_{\rm cw}(5)\ge7$ by 1.1). By 5.2 it is below $2.11$ at $h=8$. By 1.1, $E_{\rm cw}(h)>\frac232^{\lceil h/2\rceil}$ for all $h$. At odd $h\ge7$ this gives at most $h/(\frac{h+1}2-0.585)<2.06$. At even $h\ge12$ it gives at most $h/(\frac h2-0.585)<2.22$, and this is decreasing in $h$. At $h=10$, $m\ge22$, so $E_{\rm cw}(10)\ge23$ and the value is below $2.22$. $\square$

**What $E(h)\le2^{0.4h}$ would take.** It would need all of the following. (1) Not in $\mathcal C$. (2) $h\ge7$ for real phases, by 6.1. For complex phases at $h\le6$ only $E(5)=E(6)=5$ would do. (3) Integer coefficients with $\max|n_j|\ge2^{0.1h}$, by 1.1. (4) Non-constant weights, hence coefficients that spread over at least two scales. I did not decide whether such a decomposition exists. No obstruction in general: the coefficient bound (3) is compatible with the gadget's own $B=2^{h/6}$.
