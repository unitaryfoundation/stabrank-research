# M03 note: iterating the cluster savings

Line M03, round 40. Cards S4560-S4569 in `cards-M03/`. Every proof in full. Summary in `M03-report.md`.

## 0. Conventions

A *list* is $\Phi=(\phi_1,\dots,\phi_s)$, unit vectors in a complex Hilbert space, usually unimodular functions on a finite probability space with $\langle f,g\rangle=\mathbb E\bar fg$. Its Gram matrix is $G=(\langle\phi_j,\phi_k\rangle)_{j,k}$, so $\|\sum_jc_j\phi_j\|^2=c^*Gc$. Put
$$L(\Phi)=L(G)=1/\lambda_{\min}(G)\in[1,\infty],\qquad L(\emptyset)=0.$$
$L\ge1$ because the diagonal of $G$ is $1$. For positive definite $G$ and $v\in\mathbb C^s$ put $N_G(v)=v^*G^{-1}v=\sup_{c\ne0}|v^*c|^2/c^*Gc$.

For functions, $(\sum_jc_j\phi_j)(x)=v^*c$ with $v=\overline{\phi(x)}$, the entrywise conjugate of $(\phi_j(x))_j$. So if the list is independent, $K_{\mathrm{span}\Phi}(x)=N_G(\overline{\phi(x)})$. This is S4460(a),(c), with $v=\mathbf 1$ after normalising at $x$. Since $\|v\|^2=s$ for unimodular $\phi_j$,
$$K_{\mathrm{span}\Phi}(x)\le sL(\Phi).\tag{0.1}$$
$\mathcal B(V)=\sup_xK_V(x)$ as in S4451.

Mean of a phase. A $\mathbb Z_4$-quadratic phase $\phi$ with symmetric form $M$ has $|\mathbb E\phi|\in\{0,2^{-\mathrm{rk}M/2}\}$. This is S3505(2),(3) at $J=[n]$, after multiplying by a character, as used in S4509. Hence a nonconstant $\mathbb Z_4$-quadratic phase has $|\mathbb E\phi|\le2^{-1/2}$: if $M=0$ it is a nontrivial character times a scalar, with mean $0$. For a real phase $(-1)^q$ the form is the polar form of $q$, which is alternating of even rank $r$, and directly $|\mathbb E(-1)^q|^2=\mathbb E_y(-1)^{q(y)+q(0)}\,\mathbb E_x(-1)^{B(x,y)}\le2^{-r}$, the inner mean being the indicator of the radical of $B$.

## 1. Comparison and rank truncation

**Lemma 1.1 (comparison).** Let $G,G^0$ be Hermitian $s\times s$, $G^0$ positive definite, $\theta<1$, and $\|G-G^0\|_{\mathrm{op}}\le\theta\,\lambda_{\min}(G^0)$. Then $G\succeq(1-\theta)G^0$. So $G$ is positive definite, $L(G)\le L(G^0)/(1-\theta)$, and $N_G(v)\le N_{G^0}(v)/(1-\theta)$ for all $v$.

*Proof.* $G^0-G\preceq\|G-G^0\|I\preceq\theta\lambda_{\min}(G^0)I\preceq\theta G^0$. Inversion reverses the order on positive definite matrices. $\square$

The point is that $G^0$ need not come from the same space, or from any functions. It may be the Gram matrix of a family in far higher dimension. Only the $s^2$ numbers count.

**Corollary 1.2 (truncation at rank $R$).** Let $\Phi$ be a list of $s$ $\mathbb Z_4$-quadratic phases on $\mathbb F_2^n$ with symmetric forms $M_j$, $R\ge0$, and let $G^{(R)}$ agree with $G$ at pairs with $\mathrm{rk}(M_j+M_k)\le R$ and vanish elsewhere. If $G^{(R)}$ is positive definite with $\lambda_{\min}(G^{(R)})\ge2s2^{-R/2}$, then $L(G)\le2L(G^{(R)})$ and $K_{\mathrm{span}\Phi}(x)\le2N_{G^{(R)}}(\overline{\phi(x)})$.

*Proof.* A nonzero entry of $G-G^{(R)}$ belongs to a pair of rank above $R$, so it has modulus below $2^{-R/2}$, and $\|G-G^{(R)}\|_{\mathrm{op}}\le s2^{-R/2}$ by the row sum bound. Apply Lemma 1.1 with $\theta=\frac12$. $\square$

No gap between rank scales is assumed, and $G^{(R)}$ need not be block diagonal. This is the difference from S4450, whose requirement S4457 shows costs the diameter: there, separation is asked between clusters; here, only the tail of the Gram matrix is discarded. Consequently *dimension and saturation of the hull are invisible above scale $R\approx2\log_2(sL)$*. Two lists with the same pairs of rank at most $R$ have the same $L$ up to a factor about $2$.

Checks. $s=1$: $G=G^0=(1)$. $s=2$, $\theta$ arbitrary, $G^0=I$: $L(G)=(1-|G_{12}|)^{-1}$ and the lemma gives this exactly with $\theta=|G_{12}|$. Gadget of S4532: $G^0$ its Gram matrix, $\lambda_{\min}(G^0)\approx0.0993$, $N_{G^0}(\mathbf 1)=K(0)=64$. Any seven unit vectors with Gram matrix within $0.049$ in operator norm have $N_G(\mathbf 1)\le128$.

## 2. Averaging over a partition

**Lemma 2.1.** Let $\Omega=\bigsqcup_aA_a$ be a finite probability space with $\mu_a=\mu(A_a)>0$, $\Phi$ a list of functions on $\Omega$, $G$ its Gram matrix, and $G_a$ the Gram matrix of $\Phi|_{A_a}$ under the conditional measure. Then $G=\sum_a\mu_aG_a$, so $\lambda_{\min}(G)\ge\sum_a\mu_a\lambda_{\min}(G_a)$ and, for all $v$ with $G$ positive definite,
$$\frac1{N_G(v)}\ge\sum_{a:\,G_a\succ0}\frac{\mu_a}{N_{G_a}(v)}.$$

*Proof.* The first two claims are immediate. For the third, $c^*G_ac\ge|v^*c|^2/N_{G_a}(v)$ when $G_a\succ0$. Sum with weights $\mu_a$, using $c^*G_ac\ge0$ for the remaining $a$, and take the supremum of $|v^*c|^2/c^*Gc$. $\square$

**Corollary 2.2 (dropping a block).** Let $\Omega=\Omega_1\times\Omega_2$ with product measure, $\alpha_j$ functions on $\Omega_1$, $\beta_j$ unimodular functions on $\Omega_2$, and $\phi_j=\alpha_j\otimes\beta_j$. Then $L(\phi_1,\dots,\phi_s)\le L(\alpha_1,\dots,\alpha_s)$.

*Proof.* On the fibre $\Omega_1\times\{y\}$ the Gram matrix is $D_y^*G^\alpha D_y$ with $D_y$ diagonal unitary, of least eigenvalue $\lambda_{\min}(G^\alpha)$. Apply Lemma 2.1 to the partition into fibres. $\square$

This is Schur's inequality for the Hadamard product $G=G^\alpha\circ G^\beta$. In words: adding independent variables to a list never hurts conditioning, as long as the list stays distinct without them. The factor $4$ of a coordinate step is paid only where terms collide.

**Remark 2.3.** One may ask for a peak form of the corollary. With $K^\infty(G)=\max_{|\tau_j|=1}N_G(\tau)$, Lemma 2.1 gives $K^\infty(G^\alpha\circ G^\beta)\le K^\infty(G^\alpha)$. But $L\le K^\infty\le sL$: the upper bound is (0.1), and the lower bound holds since $\mathbb E_\tau N_G(\tau)=\mathrm{tr}\,G^{-1}\ge L$ over random signs. So $K^\infty$ is $L$ up to a factor $s$, and by S4461 it is a property of the list, not the span. Nothing is gained beyond $L$.

## 3. Separators: exact and robust gluing

Let $\Phi$ be a list indexed by $I=I_1\cup I_2$, $A=I_1\cap I_2$, $I_2^*=I_2\setminus A$, $I_1^*=I_1\setminus A$. Let $G$ be its Gram matrix, $G_i=G|_{I_i}$, $G_A=G|_A$, $L_i=L(G_i)<\infty$. The *conditional correlation* is the $I_1^*\times I_2^*$ block
$$E_{jk}=G_{jk}-G_{jA}G_A^{-1}G_{Ak}=\langle P\phi_j,P\phi_k\rangle,$$
$P$ the orthogonal projection onto $(\mathrm{span}\,\Phi_A)^\perp$. For $A=\emptyset$ read $E_{jk}=G_{jk}$. For $A=\{\alpha\}$ and unimodular functions, $E_{jk}=\mathbb E[\overline{\theta_j}\theta_k]-\mathbb E[\overline{\theta_j}]\mathbb E[\theta_k]$, the covariance of the ratios $\theta_j=\phi_j\bar\alpha$.

**The amalgam.** Let $H_i$ be the span of $\Phi_{I_i}$, $V_A$ the span of $\Phi_A$, $W_i=H_i\ominus V_A$, and $H^0=V_A\oplus W_1\oplus W_2$ the abstract orthogonal sum. In $H^0$ the vectors $\phi_j$, $j\in I$, have Gram matrix $G^0$, which equals $G$ except that the block $I_1^*\times I_2^*$ is $G_{jA}G_A^{-1}G_{Ak}$. Indeed for $j\in I_1^*$, $k\in I_2^*$ only the $V_A$ components meet. So $G-G^0$ has the block $E$ and its adjoint, and $\|G-G^0\|_{\mathrm{op}}=\|E\|_{\mathrm{op}}$.

**Proposition 3.1.** $L(G^0)\le L_1+L_2$, and for all $v$, with $v_i=v|_{I_i}$, $v_A=v|_A$ and $N_{G_\emptyset}=0$,
$$N_{G^0}(v)=N_{G_1}(v_1)+N_{G_2}(v_2)-N_{G_A}(v_A).$$

*Proof.* Take $c=(c_1,c_2)$, $c_1$ on $I_1$, $c_2$ on $I_2^*$, and $g_1=\sum_{I_1}c_{1,j}\phi_j$, $g_2=\sum_{I_2^*}c_{2,k}\phi_k$. Write the $V_A$ component of $g_2$ as $\sum_{\alpha\in A}b_\alpha\phi_\alpha$ and put $g_2'=g_2-\sum b_\alpha\phi_\alpha\in W_2$, $g_1'=g_1+\sum b_\alpha\phi_\alpha\in H_1$. Then $g_1'\perp g_2'$ and $\|g_1+g_2\|^2=\|g_1'\|^2+\|g_2'\|^2$.

The coefficient vector of $g_1'$ on $I_1$ is $a=c_1+b$, with $b$ extended by $0$, so $\|a\|^2\le L_1\|g_1'\|^2$. The coefficient vector of $g_2'$ on $I_2$ is $(-b,c_2)$, so $\|b\|^2+\|c_2\|^2\le L_2\|g_2'\|^2$. Since $\|c_1\|\le\|a\|+\|b\|$,
$$\|c\|^2\le(\|a\|+\|b\|)^2+\|c_2\|^2\le\big(\|a\|+\sqrt{\|b\|^2+\|c_2\|^2}\big)^2\le\big(\sqrt{L_1}\|g_1'\|+\sqrt{L_2}\|g_2'\|\big)^2\le(L_1+L_2)\|g_1+g_2\|^2.$$

So $G^0$ is positive definite, and $c\mapsto\sum c_j\phi_j$ is a linear isomorphism onto $H^0$. Hence $\ell(c)=v^*c$ is a functional on $H^0$ of squared norm $N_{G^0}(v)$. Its restrictions to $H_i$ and $V_A$ have squared norms $N_{G_i}(v_i)$ and $N_{G_A}(v_A)$. Squared norms add over the orthogonal sum. $\square$

**Theorem 3.2 (exact gluing).** If $E=0$ then $G=G^0$, so $L(\Phi)\le L_1+L_2$, and for functions $K_{V_1+V_2}=K_{V_1}+K_{V_2}-K_{V_A}$ pointwise, $V_i=\mathrm{span}\,\Phi_{I_i}$.

This extends S4451(1) from independent blocks to a separator in Hilbert space. No variables appear, and $A$ may have any size. In the language of Gaussian graphical models, $E=0$ says that $A$ separates $I_1^*$ from $I_2^*$ in the zero pattern of $G^{-1}$. So on a junction tree $K$ is the sum over cliques minus the sum over separators.

**Theorem 3.3 (robust gluing).** If $\theta:=(L_1+L_2)\|E\|_{\mathrm{op}}<1$, then
$$L(\Phi)\le\frac{L_1+L_2}{1-\theta},\qquad N_G(v)\le\frac{N_{G_1}(v_1)+N_{G_2}(v_2)-N_{G_A}(v_A)}{1-\theta}.$$

*Proof.* Lemma 1.1 with $G^0$, using $\lambda_{\min}(G^0)\ge(L_1+L_2)^{-1}$ from Proposition 3.1. $\square$

**Gluing trees.** A gluing tree of $\Phi$ is a rooted binary tree $\mathcal T$ with a sublist $I_\nu$ at each node, $I_{\mathrm{root}}=I$, and $I_\nu=I_{\nu_1}\cup I_{\nu_2}$ at each internal node with children $\nu_1,\nu_2$. Its defect is $\epsilon=\max_\nu\|E_\nu\|_{\mathrm{op}}$, where $E_\nu$ is the conditional correlation of the pair $(I_{\nu_1},I_{\nu_2})$ in $G$.

**Theorem 3.4 (iterated gluing, no accumulation).** Let $\mathcal T$ have $N$ leaves, each with $L(I_\nu)\le L_0$, and defect $\epsilon\le(4N^2L_0)^{-1}$. Then $L(\Phi)\le(2N-1)L_0$. If $\epsilon=0$ then, for functions, $K_{\mathrm{span}\Phi}=\sum_{\nu\text{ leaf}}K_{V_\nu}-\sum_{\nu\text{ internal}}K_{V_{A_\nu}}$.

*Proof.* Induct on the number $n_\nu$ of leaves below $\nu$, claiming $L(I_\nu)\le(2n_\nu-1)L_0$. At an internal node with $n=n_\nu\le N$, $L_1+L_2\le(2n-2)L_0$ and $\theta\le\epsilon(2n-2)L_0\le(2n-2)/(4N^2)$, so $(2n-1)\theta\le1$, that is $(2n-2)/(1-\theta)\le2n-1$. Theorem 3.3 finishes the step. The case $\epsilon=0$ is Theorem 3.2 at each node. $\square$

The threshold on $\epsilon$ does not depend on the depth of $\mathcal T$ and does not grow along it. In the recursions of S4394, S4465 and S4452 each step multiplies the bound by a constant or more. Here the steps add, because $L$ and not a peak bound is carried up the tree, and the error at a node is measured against $L$ at that node. So a rank tail of order $\log(N^2L_0)$ pays for all levels at once.

Checks. Path on three vertices with $\rho=\frac12$, $I_1=\{1,2\}$, $I_2=\{2,3\}$: $E=\frac14-\frac14=0$, $L\le2+2$, true $L=2.457$; at signs $(1,-1,1)$, $N=4+4-1=7$. Tree with edges as leaves, $N=s-1$, all $K_{V_\nu}\le4$, $K_{V_{A_\nu}}=1$: $K\le4(s-1)-(s-2)=3s-2$, which is S4451(3). Two copies of the gadget of S4532 glued along $\omega_1=1$ on disjoint bits: $13$ phases, $K(0)=64+64-1=127\le13\cdot20.2$. $s=2$, $A=\emptyset$: $G^0=I$, $E=G_{12}$, and the conclusion $\lambda_{\min}\ge\frac12-|G_{12}|$ is weaker than the truth $1-|G_{12}|$, as expected from the sum $L_1+L_2$. The tower has no separator: $G^{-1}$ is a tensor power of a matrix with no zero entry, and $E=0$ with $I_1^*,I_2^*\ne\emptyset$ would force the block $I_1^*\times I_2^*$ of $G^{-1}$ to vanish, by the zero cross block of $(G^0)^{-1}$. It needs Section 4.

## 4. Free lists: arbitrary subsets of a product

**Definition.** A *block system* is a list of independent probability spaces $Y_1,\dots,Y_m$ with an alphabet $\mathcal P_i=(p_{i,1},\dots,p_{i,a_i})$ of unimodular functions on $Y_i$. For $S\subseteq\prod_i[a_i]$ the *free list* is $\phi_t=\prod_ip_{i,t_i}$, $t\in S$, on $\prod_iY_i$. For a letter $b$ of an alphabet with Gram matrix $\Gamma$, let $\rho_b^2=\sum_{c\ne b}|\Gamma_{bc}|^2$ and let $\lambda_b$ be the least eigenvalue of the Schur complement of $\Gamma$ at $b$, and set $\gamma(\mathcal P)=\max_b(1+\rho_b^2)/\lambda_b$.

Since $\lambda_b\ge\lambda_{\min}(\Gamma)$ and $\rho_b^2\le a-1$, we have $\gamma(\mathcal P)\le a/\lambda_{\min}(\Gamma)$. For the alphabet $(1,p)$ with $|\mathbb Ep|=\eta$, $\gamma=(1+\eta^2)/(1-\eta^2)$: this is $\frac53$ at $\eta=\frac12$, and at most $3$ for every nonconstant $\mathbb Z_4$-quadratic $p$ by Section 0. The tower, trees of S4451(3), and down-sets of S4464 are free lists with alphabets $(1,p_i)$.

**Lemma 4.1 (peeling).** Let $(p_1,\dots,p_a)$ be an alphabet on $Y$, $\bar\Psi$ a list of unimodular functions on $\Omega'$, $\Psi_b$ sublists with union $\bar\Psi$, and $\Psi_{\ne1}=\bigcup_{b\ge2}\Psi_b$. For the list $\Phi=\bigcup_bp_b\Psi_b$ on $\Omega'\times Y$, with $\gamma_1=(1+\rho_1^2)/\lambda_1$ for the letter $1$,
$$L(\Phi)\le L(\bar\Psi)+\gamma_1L(\Psi_{\ne1}).$$

*Proof.* Gram-Schmidt from $e_1=p_1$ gives orthonormal $e_{b'}$ and $p_b=\sum_{b'\le b}R_{bb'}e_{b'}$, with $R_{b1}=\Gamma_{1b}$. For $\tilde R=(R_{bb'})_{b,b'\ge2}$, the Schur complement at $1$ is $\tilde\Gamma=\overline{\tilde R}\tilde R^T$. Take $g=\sum_bp_bg_b$, $g_b=\sum_\psi c_b(\psi)\psi$, $c_b$ supported on $\Psi_b$. Then $g=\sum_{b'}e_{b'}h_{b'}$ with $h_{b'}=\sum_bR_{bb'}g_b$, and $\|g\|^2=\sum_{b'}\|h_{b'}\|^2$. Put $\alpha=\|h_1\|$, $\beta^2=\sum_{b'\ge2}\|h_{b'}\|^2$.

$h_1$ has coefficients $d_1=c_1+\sum_{b\ge2}R_{b1}c_b$ on $\bar\Psi$, so $\|d_1\|^2\le L(\bar\Psi)\alpha^2$. For $b'\ge2$, $R_{1b'}=0$, so $h_{b'}$ has coefficients $d_{b'}=\sum_{b\ge2}R_{bb'}c_b$ on $\Psi_{\ne1}$, so $\sum_{b'\ge2}\|d_{b'}\|^2\le L(\Psi_{\ne1})\beta^2$. For fixed $\psi$, with $w=(c_b(\psi))_{b\ge2}$, the vector $(d_{b'}(\psi))_{b'\ge2}$ is $\tilde R^Tw$, of squared norm $w^*\tilde\Gamma w\ge\lambda_1\|w\|^2$. Summing over $\psi$, $C^2:=\sum_{b\ge2}\|c_b\|^2\le T^2\beta^2$ with $T^2=L(\Psi_{\ne1})/\lambda_1$.

By Cauchy-Schwarz at each $\psi$, $\|c_1\|\le\|d_1\|+\rho_1C$. With $P^2=L(\bar\Psi)$,
$$\|c\|^2=\|c_1\|^2+C^2\le(P\alpha+\rho_1T\beta)^2+T^2\beta^2\le(P^2+(1+\rho_1^2)T^2)(\alpha^2+\beta^2).\ \square$$

**Theorem 4.2.** Let $\ell(0)=0$, $\ell(1)=1$, $\ell(s)=1+(s-1)\gamma\,\ell(\lfloor(1-\frac1a)s\rfloor)$ for $s\ge2$. Every free list with $|S|\le s$, $a_i\le a$ and $\gamma(\mathcal P_i)\le\gamma$ has $L\le\ell(s)$, whatever $m$ is.

*Proof.* Induct on $s$; $\ell$ is nondecreasing. For $|S|=1$ the list is one function. Let $2\le|S|\le s$. Greedily choose coordinates $i_1,\dots,i_r$ so that each refines the partition of $S$ by restriction, until restriction to $I=\{i_1,\dots,i_r\}$ is injective; then $r\le|S|-1$. By Corollary 2.2, $L(S)\le L(S|_I)$. Let $S_j$ be the projection of $S$ to $i_1,\dots,i_j$, so $S_0$ is one point, $|S_j|\le|S|$, and $S_r\cong S|_I$. Apply Lemma 4.1 at step $j$ with $Y=Y_{i_j}$, $\bar\Psi=S_{j-1}$, and letter $1$ the most frequent letter at $i_j$ in $S_j$. Then $|\Psi_{\ne1}|\le\lfloor(1-\frac1a)|S_j|\rfloor$, and $\Psi_{\ne1}$ is a free list. Summing, $L(S_r)\le1+(|S|-1)\gamma\,\ell(\lfloor(1-\frac1a)s\rfloor)$. $\square$

**Corollary 4.3.** For $\gamma\ge1$ and $s\ge2$, $\ell(s)\le\gamma s\,\ell(\lfloor(1-\frac1a)s\rfloor)$, so $\ell(s)\le(\gamma s)^h$ with $h=\lceil\log_{a/(a-1)}s\rceil\le1+a\ln s$. For $a=2$, $\ell(s)\le\prod_{j<h}\gamma\lfloor s/2^j\rfloor$ with $h=\lfloor\log_2s\rfloor$, and the exponent in $h\log_2(\gamma s)-\binom h2$ increases in $h$ on $[0,\log_2s]$, so
$$\log_2\ell(s)\le\tfrac12\log_2^2s+(\log_2\gamma+\tfrac12)\log_2s.$$
So a free list of $s$ $\mathbb Z_4$-phases with alphabets $(1,p_i)$ has $\lambda_{\min}\ge2^{-\frac12\log_2^2s-2.09\log_2s}$ and $\log_2\mathcal B\le\frac12\log_2^2s+3.09\log_2s$, by (0.1), for any set $S$ and any $m$.

**Proposition 4.4 (down-sets).** With alphabets $(1,p_i)$, $|\mathbb Ep_i|=\eta_i<1$, $\gamma_i=(1+\eta_i^2)/(1-\eta_i^2)\le\gamma$, $\gamma\ge1$, and a down-set $\Delta\subseteq2^{[m]}$, $|\Delta|=s$, $L\le\mathrm{tr}\,G^{-1}=\sum_{U\in\Delta}\prod_{i\in U}\gamma_i\le s^{\log_2(1+\gamma)}$. At $\eta_i=\frac12$ the exponent is $\log_2\frac83<1.42$.

*Proof.* With $u_i=(p_i-m_i)/\sigma_i$, $\sigma_i^2=1-\eta_i^2$, the $u_U=\prod_{i\in U}u_i$, $U\in\Delta$, are orthonormal, and $u_U=\prod_{i\in U}\sigma_i^{-1}\sum_{T\subseteq U}\prod_{i\in U\setminus T}(-m_i)\phi_T$ stays in $\Delta$. So $\mathrm{tr}\,G^{-1}$, the squared Frobenius norm of this transition, is $\sum_U\prod_{i\in U}\sigma_i^{-2}(1+\eta_i^2)$. For the count, split on a coordinate: $f(\Delta)\le f(\Delta_0)+\gamma f(\Delta_1)$ with $\Delta_1\subseteq\Delta_0$. With $\beta=\log_2(1+\gamma)\ge1$, $\psi(y)=(1+y)^\beta-y^\beta-\gamma$ has $\psi(1)=0$ and $\psi'\ge0$, which is $s_0^\beta+\gamma s_1^\beta\le(s_0+s_1)^\beta$ for $s_1\le s_0$ after putting $y=s_0/s_1$. $\square$

**Lemma 4.5 (span form, dependent alphabets allowed).** Let $p_1,\dots,p_a$ be functions on $Y$ with $p_1$ unimodular, $\mathcal E$ their span, $V_b$ spaces on $\Omega'$, $U_1=\sum_bV_b$, $U_2=\sum_{b\ge2}V_b$, $V=\sum_bp_bV_b$. Then for all $(x',y)$,
$$K_V(x',y)\le K_{U_1}(x')+(K_{\mathcal E}(y)-1)K_{U_2}(x').$$

*Proof.* Take an orthonormal basis $e_1=p_1,e_2,\dots,e_r$ of $\mathcal E$, so that $p_b=\sum_{b'}R_{bb'}e_{b'}$ with $R_{1b'}=0$ for $b'\ge2$. Then $g\in V$ is $\sum_{b'}e_{b'}h_{b'}$ with $h_1\in U_1$, $h_{b'}\in U_2$ for $b'\ge2$, and $\|g\|^2=\sum\|h_{b'}\|^2$. Bound $|g(x',y)|\le\sum_{b'}|e_{b'}(y)||h_{b'}(x')|$, use the definition of $K$ on each $h_{b'}$, then Cauchy-Schwarz, with $\sum_{b'\ge2}|e_{b'}(y)|^2=K_{\mathcal E}(y)-1$. $\square$

**Theorem 4.6.** For a block system with $m$ blocks, $a_i\le a$, $\mathcal B(\mathrm{span}\,\mathcal P_i)\le\beta$, no independence assumed, and $S$ of size $s\geq2$: $\mathcal B(\mathrm{span}\{\phi_t:t\in S\})\le(1+(\beta-1)m)^{h}$, $h=\lceil\log_{a/(a-1)}s\rceil$. For alphabets $(1,p_i)$ of $\mathbb Z_4$-phases, $(1+3m)^{\lfloor\log_2s\rfloor}$.

*Proof.* Peel the $m$ coordinates in turn by Lemma 4.5, most frequent letter first: $f(s)\le1+(\beta-1)m\,f(\lfloor(1-\frac1a)s\rfloor)$, $f(1)=1$, with $U_1$ the span of the projected set, of size at most $s$. Here $m$ cannot be dropped by Corollary 2.2, which needs conditioning. $\square$

**Necessity of $\lambda_{\min}(\Gamma)>0$ in Theorem 4.2.** The real list of S4461(2) is a free list on $L$ two-bit blocks with five-letter alphabet $1,B_{00},B_{01},B_{10},B_{11}$, which is linearly dependent, and has $s=3L+1$ and $L(\Phi)\ge4^L$. Theorem 4.6 still applies with $\beta=4$, and the truth there is $K\equiv s$.

Checks. $s=2$, $a=2$: $L\le1+\gamma$, against the true $(1-\eta)^{-1}$. Tower, $\eta=\frac12$, $s=4$: $\ell(4)\le1+3\cdot\frac53\cdot\frac83<15$, true $L=4$; Lemma 4.5 gives $K\le4+3\cdot4=16$, which is exact. Star with $q$ petals and $\eta=\frac12$: true $K=3q+1$. Tensor powers of the alphabet of S4532: $a=7$, $\gamma\le7/0.0993<71$; true $L=0.0993^{-t}$ at $s=7^t$, exponent $1.19$. Theorem 4.2 applies to every subset of $[7]^t$.

## 5. The test family is decided: linear in $s$

**Lemma 5.1 (tree kernel).** Let $T$ be a tree on $s\ge2$ vertices, $\rho\in(0,1)$, $G=(\rho^{d(u,v)})_{u,v}$, and $Q$ the matrix with $Q_{uu}=1+\rho^2\deg(u)/(1-\rho^2)$, $Q_{uv}=-\rho/(1-\rho^2)$ on edges, $0$ elsewhere. Then $QG=I$. For $\rho=\frac12$: $Q_{uu}=1+\frac13\deg u$, $Q_{uv}=-\frac23$, so $\lambda_{\min}(G)\ge(1+\Delta)^{-1}$ with $\Delta$ the maximum degree, and $N_G(v)\le3s-2$ for all unimodular $v$.

*Proof.* Fix $u\ne v$ at distance $d$. One neighbour of $u$ is at distance $d-1$ from $v$, the other $\deg u-1$ at $d+1$. So $(QG)_{uv}=\rho^d[1+\frac{\rho^2\deg u-1-(\deg u-1)\rho^2}{1-\rho^2}]=0$. And $(QG)_{uu}=1+\frac{\rho^2\deg u}{1-\rho^2}-\frac{\rho^2\deg u}{1-\rho^2}=1$. Gershgorin bounds $\lambda_{\max}(Q)$ by $\max_u(1+\frac13\deg u+\frac23\deg u)$. Finally $v^*Qv\le\sum_uQ_{uu}+2\sum_{uv\in E}\frac23=s+\frac23(s-1)+\frac43(s-1)=3s-2$. $\square$

**General position.** Let $\pi_i=(-1)^{a_ib_i}$, $i\le m$, with $a_i,b_i$ linear forms on $\mathbb F_2^n$, let $S\subseteq\{0,1\}^m$ and $\phi_t=\prod_i\pi_i^{t_i}$. Write $F=t\triangle t'$, $d=|F|$. Say $\mathrm{GP}(S,D)$ holds if for all $t\ne t'$ in $S$:

- if $d\le D$, the $2d$ forms $a_i,b_i$, $i\in F$, are linearly independent;
- if $d>D$, the alternating matrix $\sum_{i\in F}(a_ib_i^T+b_ia_i^T)$ has rank at least $2D$.

**Lemma 5.2.** Under $\mathrm{GP}(S,D)$, $|\langle\phi_t,\phi_{t'}\rangle-2^{-|t\triangle t'|}|\le\frac322^{-D}$ for $t\ne t'$, and the left side is $0$ when $d\le D$.

*Proof.* $\bar\phi_t\phi_{t'}=(-1)^{\sum_{F}a_ib_i}$. If $d\le D$ the $2d$ forms are jointly uniform and the mean is $\prod_F\frac12$. If $d>D$ the mean has modulus at most $2^{-D}$ by Section 0, and $2^{-d}\le2^{-D-1}$. $\square$

**Theorem 5.3.** Let $T$ be a rooted tree on $s\ge2$ vertices with maximum degree $\Delta$, with a phase $\pi_f=(-1)^{a_fb_f}$ on each edge, $\phi_v=\prod_{f\in\mathrm{path}(v)}\pi_f$, and $S$ the set of root paths. If $\mathrm{GP}(S,D)$ holds with $2^D\ge3s(1+\Delta)$, then with $\theta=\frac32s(1+\Delta)2^{-D}\le\frac12$,
$$\lambda_{\min}\ge\frac{1-\theta}{1+\Delta},\qquad s\le\mathcal B(\mathrm{span}\,\Phi)\le\frac{3s-2}{1-\theta}\le6s-4.$$

*Proof.* $t_u\triangle t_v$ is the path from $u$ to $v$, so Lemma 5.2 compares $G$ with $G^0=(2^{-d(u,v)})$ with $\|G-G^0\|_{\mathrm{op}}\le\frac32s2^{-D}$. Lemmas 1.1 and 5.1 give the claims, using $v=\overline{\phi(x)}$ unimodular. The lower bound is S4460(b), since the list is independent. $\square$

**Proposition 5.4 (existence, $L\gg n$).** Let $S\subseteq\{0,1\}^m$, $|S|=s$, $D\ge1$, and $n\ge6D+2\log_2s+\log_2D+3$. For independent uniform forms $a_i,b_i$, $\mathrm{GP}(S,D)$ fails with probability at most $\frac14$.

*Proof.* Fix $t\ne t'$, $F=t\triangle t'$, $d=|F|$. If $d\le D$, the $2d$ forms are dependent with probability below $2^{2D-n}$. Let $d>D$. Split $F$ into $F'$ and the last $D$ indices $g_1,\dots,g_D$, and let $A_0=\sum_{F'}(a_ib_i^T+b_ia_i^T)$, $A_j=A_{j-1}+a_{g_j}b_{g_j}^T+b_{g_j}a_{g_j}^T$. If $\mathrm{rk}A_0\ge4D$ then $\mathrm{rk}A_D\ge2D$ by subadditivity. If $\mathrm{rk}A_0<4D$: condition on $A_{j-1}$, of rank $r_{j-1}<6D$ with row space $U$. An alternating matrix is $\sum_{l\le r/2}(\alpha_l\beta_l^T+\beta_l\alpha_l^T)$ with $\alpha_l,\beta_l$ a basis of its row space. So if $a_{g_j},b_{g_j}$ are independent modulo $U$, then $r_j=r_{j-1}+2$. That fails with probability at most $2^{r_{j-1}+2-n}\le2^{6D+2-n}$. So rank at least $2D$ fails with probability at most $D2^{6D+2-n}$. A union over at most $s^2/2$ pairs gives at most $\frac12s^2D2^{6D+2-n}\le\frac14$. $\square$

**Corollary 5.5 (the test family of L01).** Take the caterpillar with spine $v_0,\dots,v_L$ and $q$ petals at each $v_k$, $k\ge1$: the family $\{w_k\}\cup\{w_k\pi_{k,l}\}$ with $w_k=\pi_1\cdots\pi_k$, $s=1+L(q+1)$, $\Delta=q+2$, $D=\lceil\log_2(3s(q+3))\rceil$. For $n\ge6D+2\log_2s+\log_2D+3$, which allows $s$ up to about $2^{n/15}$ and any $L\gg n$, there are rank-$2$ phases with $\mathrm{GP}(S,D)$. For each such choice $s\le\mathcal B\le6s-4$ and $\lambda_{\min}\ge\frac1{2(q+3)}$. All the forms together span $\mathbb F_2^n$ many times over, and no two blocks need be independent. $\square$

So the family is polynomial, in fact linear, and it is not an obstruction at $\sqrt s$. The tool L01 asked for is Lemma 1.1 with the exact tree kernel: independence is the model, decay is $\rho^d$, and cycles of length above $D$ fall in the tail. Only $\mathrm{GP}$ at depth $D\approx\log_2(s\Delta)$ is used, so the dimension $n$ plays no role beyond making $\mathrm{GP}$ possible. Compare S4457: there the method must separate clusters at every scale; here no clusters are formed.

The same holds for every tree, and for chains with exact returns: if $\pi_1\cdots\pi_{2T}=1$ on a cyclic chain whose arcs of length at most $T$ have independent forms, the Gram matrix of $w_k=\pi_1\cdots\pi_k$ is $2^{-d}$ with $d$ the cycle distance, which is that of the free list of a $2T$-cycle in $\{0,1\}^T$. The labels differ from the free ones, but only the Gram matrix matters. Example $T=2$: $x_1x_2+x_3x_4=(x_1+x_3)x_2+x_3(x_2+x_4)$.

## 6. The locally free class

**Theorem 6.1.** Let $\Phi$ be a list of $s$ unit vectors, $\Phi^0$ a list with $L(\Phi^0)\le\ell_0<\infty$, and $|\langle\phi_j,\phi_k\rangle-\langle\phi^0_j,\phi^0_k\rangle|\le\epsilon$ for all $j,k$ with $s\epsilon\le\frac1{2\ell_0}$. Then $L(\Phi)\le2\ell_0$. If $\Phi$ consists of unimodular functions then $\mathcal B(\mathrm{span}\Phi)\le2s\ell_0$.

*Proof.* Lemma 1.1 with $\theta=\frac12$, then (0.1). $\square$

Take for $\Phi^0$ a free list, so $\ell_0=\ell(s)$ of Theorem 4.2. Then $\log_2\mathcal B\le\frac12\log_2^2s+O(\log s)$ for all such $\Phi$. For generators of rank $2$:

**Corollary 6.2.** Let $\ell_*(s)$ be $\ell(s)$ for $a=2$, $\gamma=\frac53$. If $\mathrm{GP}(S,D)$ holds with $2^D\ge3s\ell_*(s)$, then $L(\Phi)\le2\ell_*(s)$ and $\log_2\mathcal B(\mathrm{span}\Phi)\le\frac12\log_2^2s+2.24\log_2s+1$. By Proposition 5.4 such $\Phi$ exist for every $S$ once $n\ge3\log_2^2s+O(\log s)$.

*Proof.* $2^{-|t\triangle t'|}$ is the Gram matrix of the free list with $p_i$ independent of mean $\frac12$. Lemma 5.2 gives $\epsilon=\frac322^{-D}$, and $s\epsilon\le\frac1{2\ell_*}$. Corollary 4.3: $\log_2\gamma+\frac12<1.24$, and (0.1) adds $\log_2s$ and the factor $2$ adds $1$. For $n$: $D\le\log_2(3s\ell_*)+1\le\frac12\log_2^2s+O(\log s)$. $\square$

Here $m$ and the set $S$ are arbitrary. This is the class "much wider": any $s$ products of rank-$2$ phases with no relation among fewer than about $\frac12\log_2^2s$ of them, and rank at least $2D$ on all longer differences, however many generators there are and however the hull saturates.

**Corollary 6.3 (decompositions of $\delta_0$).** Let $\delta_0\in\mathrm{span}\,\Phi$ on $\mathbb F_2^n$ with $\Phi$ a list of $s$ phases, and let $\Phi^0$ be a free list of $s$ terms with alphabets $(1,p_i)$, $\gamma\le3$. If $s<2^{\sqrt{2n}-4}$, then some pair has $|\langle\phi_j,\phi_k\rangle-\langle\phi^0_j,\phi^0_k\rangle|>(2s\ell(s))^{-1}$.

*Proof.* Otherwise Theorem 6.1 gives $2^n\le\mathcal B\le2s\ell(s)$ by S4460(e), so with $\Lambda=\log_2s$, $n\le\frac12\Lambda^2+3.09\Lambda+1$, that is $(\Lambda+3.09)^2\ge2n+7.5$, and $\Lambda\ge\sqrt{2n}-3.1$. $\square$

A polynomial decomposition of $\delta_0$ is therefore far from every free list, by at least $2^{-O(\log^2n)}$ in some entry: it has a relation that no block system sees.

## 7. Where it stops

This section records limits. Nothing in it is used above, and only the example of 7.3 is a claim beyond the cards.

**7.1. Why general additive recursion stays at $\sqrt s$.** For a Pauli $P$ and $E_\pm=(1\pm P)/2$, the orthogonal split gives $K_V\le K_{E_+V}+K_{E_-V}$. If $P$ fixes $a$ terms with sign $+$, then $E_-$ removes those $a$ terms and $E_+$ lands in $n-1$ qubits, with all terms kept. So $K(s,n)\le K(s,n-1)+K(s-a,n)$, whose solution is about $\binom{n+s/a}{s/a}$. This is the free recursion when $a\ge s/2$ at every stage, and that is what block structure buys. In a general list a cluster of $q$ phases in rank radius $r$ has a common fixing direction only when $(q-1)r<n$, so one can only count on $a\approx n/r$. At $s=n^2$ this gives $s/a\approx nr\ge n$, where the binomial is $2^{\Theta(n\log r)}$. That is no better than the trivial bound $K\le2^n$, which at $s=n^2$ reads $\log_2K\le\sqrt s$. So the $\sqrt s$ barrier at $s\approx n^2$ has a one-line form: **a direction fixes at most $n/r$ terms of a rank-$r$ cluster**. To beat it, a positive fraction of a stage's terms must move in a controlled way, which is what S4465 does for one sunflower and what a block does for a coordinate.

**7.2. Iterating S4465 directly fails, and why.** Apply S4465 to a second sunflower inside $(1-\tau_w)\tau_af$. A term $\pi_2t_j(y_j)$ becomes $\pi_2t_j-\pi_2\chi_2t_j^w$ with $\chi_2$ a character of the whole space. So block additivity survives for the first summand only, and the second has a centre $\pi_2\chi_2$. Two centres per sunflower per step: the cost is a factor of order $q^2$ per sunflower, and multiplicative. On $L\approx q\approx\sqrt s$ sunflowers this is $\log_2\mathcal B\approx\sqrt s\log_2s$, again $\sqrt s$. The additive Theorems 3.3 and 3.4 avoid this only because their hypothesis is an inner product condition on the list. In S4465 the remainder $R$ is arbitrary.

**7.3. Shared linear factors are not free lists.** Take the chain $\pi_k=(-1)^{x_kx_{k+1}}$, $w_k=\pi_1\cdots\pi_k$. The difference over $\ell$ steps is the path graph on $\ell+1$ vertices, of rank $2\lceil\ell/2\rceil$, with no linear part on the radical. So $G_{jk}=2^{-\lceil|j-k|/2\rceil}$. Distances $1$ and $2$ both give $\frac12$, so this is not $2^{-d_H}$ for any Hamming metric: a triangle of side $1$ does not embed. Yet $G$ is a section of the Toeplitz matrix with symbol
$$f(\theta)=\frac{3+2\cos\theta}{5-4\cos2\theta}\ge0.28,$$
so $L\le3.6$. Here $G^{-1}$ is not banded. Sunflowers on fresh variables glue on by Theorem 3.2 at additive cost $q+1$ each, by Lemma 5.1. So this family too is polynomial, with a base list that no block system gives. In general a base of the type $\{(-1)^{ab_i}\}$ is one block with a large alphabet, $\gamma\approx a/\lambda_0$, and then Theorem 4.2 is useless, though $\lambda_{\min}=\frac12$ directly. A full group with shared factors is singular: the eight forms in $x_1x_2,x_1x_3,x_2x_3$ on three bits take the value $1$ at $0,e_1,e_2,e_3$, so they span dimension at most $5$.

**7.4. The hypothesis in Theorem 4.2 is not cosmetic.** By S4461(2), a singular alphabet can give $L\ge4^{(s-1)/3}$. So any general theorem on lists must exclude short exact relations, or re-base. The relation there is local, of bounded size, on one block. Hence the obstruction to a universal bound is not long cycles, not saturation, and not growth of balls. It is bounded or slowly growing near-relations placed so that no block system or separator isolates them.

**7.5. Free lists: polynomial or not?** Open. The quasi-polynomial loss of Corollary 4.3 comes only from the second term in Lemma 4.1, which charges $S_1$ even when $S_0\cap S_1$ is small. By Corollary 2.2 there is no cost at all when $S_0\cap S_1=\emptyset$. The natural compression inequality would be
$$K_S\le K_{S_0\cup S_1}+3K_{S_0\cap S_1},$$
which with S4464 would give $K_S\le s^2$. I could not prove it. The natural map, moving the part of $g_1$ orthogonal to $V_{S_0\cap S_1}$ into $g_0$, need not decrease the norm: with $c=g_0+mg_1^\cap$, $b$ the moved part and $\zeta=p(y)$, it requires $\mathrm{Re}(\zeta-m)\langle c,b\rangle\le0$, which has no reason to hold. The pair $\{00,11\}$, with $K=\frac83\le4$, and the set $\{000,101,011\}$, with $K=\frac{34}9\le7$, agree with it. Density has exponent $2$ for all $S$ by S4453, so polynomial is the expected answer.

**7.6. Does the universal case reduce to irreducible lists?** Only trivially. Theorem 3.2 reduces $\mathcal B$ to lists with no separator of any size, and such lists include the tower. I found no way to turn "no separator" into a gain.

## 8. Summary of the checks

$s=1$: every statement reads $1\le1$. $s=2$: Lemma 1.1, Lemma 4.1 and Theorem 4.2 give $L\le1+\gamma$ against $(1-\eta)^{-1}$; Lemma 5.1 gives $\lambda_{\min}=\frac12\ge\frac12$, $N\le4$, both tight. Zero targets: all bounds are suprema over nonzero $g$, and a dependent list has $L=\infty$, where statements are void or, as in Theorem 6.1, exclude dependence. Gadget of S4532: Sections 1, 3, 4. Tower: Lemma 4.5 is exact at each step, Proposition 4.4 gives $\mathrm{tr}\,G^{-1}=(8/3)^m$ at $\eta=\frac12$ with true $L=2^m$. Trees: Lemma 5.1 and Theorem 3.4 recover $3s-2$ of S4451(3).
