# L02 note: Gram matrices and additive structure (round 39)

Conventions: $\langle f,g\rangle=\mathbb E_x\overline{f(x)}g(x)$ on $\mathbb F_2^n$. A *phase* is $i^{a}$, $a=m\cdot x+2q(x)$ up to a scalar in $\mu_4$. For a list $S=(\phi_1,\dots,\phi_s)$ put $G(S)=(\langle\phi_j,\phi_k\rangle)_{jk}$ and $g_c=\sum_jc_j\phi_j$, so $c^*G(S)c=\|g_c\|_2^2$.

## 1. The peak kernel (card S4460)

For a subspace $V$ of functions on $\mathbb F_2^n$ with orthonormal basis $(e_i)$ for $\langle\cdot,\cdot\rangle$, put $K_V(x)=\sum_i|e_i(x)|^2$.

**Lemma 1.1.** (a) $K_V(x_0)=\max\{|g(x_0)|^2/\|g\|_2^2:0\ne g\in V\}$ (for $V\neq0$), so it depends on $V$ only, and $V\subseteq V'$ gives $K_V\le K_{V'}$. (b) $\mathbb E_xK_V(x)=\dim V$. (c) If $V$ is spanned by linearly independent $\phi_1,\dots,\phi_s$ and $r=(\phi_j(x_0))_j$, then $K_V(x_0)=r^TG^{-1}\bar r$; for $\phi_j(x_0)=1$ this is $\mathbf 1^TG^{-1}\mathbf 1$. (d) $K_V(x_0)=\min\{\|h\|_2^2:\ \langle h,g\rangle=g(x_0)\ \forall g\in V\}$ (the minimum over all functions $h$). (e) $\delta_{x_0}\in V$ iff $K_V(x_0)=2^n$, and always $K_V\le2^n$. (f) If $V_1,V_2$ are spaces with $\|P_{V_1}P_{V_2}\|\le\rho<1$ then $K_{V_1+V_2}\le(K_{V_1}+K_{V_2})/(1-\rho)$; if $\rho=0$, equality $K_{V_1\oplus V_2}=K_{V_1}+K_{V_2}$.

*Proof.* (a) Write $g=\sum_ia_ie_i$; then $|g(x_0)|^2\le\sum|a_i|^2\sum|e_i(x_0)|^2$ by Cauchy-Schwarz, with equality at $a_i=\overline{e_i(x_0)}$. (b) $\mathbb E_x|e_i(x)|^2=1$. (c) For $g=\sum c_j\phi_j$, $g(x_0)=r^Tc$ and $\|g\|^2=c^*Gc$; maximising $|r^Tc|^2/c^*Gc$ gives $r^T G^{-1}\bar r$ (for Hermitian positive definite $G$, with the usual substitution $c=G^{-1/2}u$). (d) If $h$ is feasible, $|g(x_0)|=|\langle h,g\rangle|\le\|h\|\|g\|$, so $K_V\le\|h\|^2$. The function $T=\sum_i\overline{e_i(x_0)}e_i$ is feasible, since $\langle T,e_k\rangle=e_k(x_0)$, and $\|T\|^2=K_V(x_0)=T(x_0)$. (e) $h=2^n\delta_{x_0}$ is always feasible, so $K_V\le2^n$. If $K_V(x_0)=2^n$ then $T(x_0)=2^n=\|T\|^2$, so $\mathbb E|T|^2=2^{-n}|T(x_0)|^2$, which forces $T$ to vanish off $x_0$; hence $\delta_{x_0}\in V$. Conversely $\delta_{x_0}\in V$ gives the ratio $1/2^{-n}$. (f) For $g=v_1+v_2$: $\|g\|^2\ge(1-\rho)(\|v_1\|^2+\|v_2\|^2)$, and $|g(x_0)|^2\le(\sqrt{K_1}\|v_1\|+\sqrt{K_2}\|v_2\|)^2\le(K_1+K_2)(\|v_1\|^2+\|v_2\|^2)$. For $\rho=0$ take the union of orthonormal bases. $\square$

So the quantity that bounds $\mathrm{fs}$ is the *leverage* $2^{-n}K_V(x_0)$ of the row $x_0$ of the matrix $(\phi_j(x))$. Fact 4 is $2^n=K_V(0)\le s/\lambda_{\min}(G)$. The peak constant of the list depends on its span only; $\lambda_{\min}$ depends on the list. Section 5 shows the gap is exponential.

Checks. $s=1$: $K=1$. $s=2$, $\phi_1=1$, $\phi_2$ normalised at $x_0$, mean $m$: $K=(2-2\mathrm{Re}\,m)/(1-|m|^2)$. For $m=-\tfrac12$ this is $4$; for $m=\tfrac{1+i}2$ this is $2$ (one qubit, all functions).

**Lemma 1.2 (two phases).** For a nonconstant phase $p$ with $p(x_0)=1$, mean $m$: $\kappa(p):=|1-m|^2/(1-|m|^2)\le3$. Equivalently $K_{\mathrm{span}(1,p)}(x_0)=1+\kappa\le4$.

*Proof.* First $1+\kappa=(2-2\mathrm{Re}\,m)/(1-|m|^2)$ by expansion. Real $p$: the set $\{p=1\}$ is the support of a nonzero polynomial of degree $\le2$, so has density $\ge\frac14$ (minimum distance of $RM(2,n)$), so $m\ge-\frac12$ and $1+\kappa=2/(1+m)\le4$. Order 4 mod scalars: $p=i^a$ with $a\equiv\ell\pmod2$ for a nonzero affine form $\ell$, $\ell(x_0)=0$. On the hyperplane $H_0=\{\ell=0\}$ the function $p$ is real with $p(x_0)=1$, so by the real case its mean $m_0$ on $H_0$ has $m_0\ge-\frac12$ (also if $p$ is constant on $H_0$, then $m_0=1$). On the complement $p$ takes values $\pm i$, with mean $im_1$, $m_1\in[-1,1]$. So $m=\frac12(m_0+im_1)$. The claim $2-2\mathrm{Re}\,m\le4-4|m|^2$ reads $m_0^2+m_1^2-m_0\le2$. Since $m_0\in[-\frac12,1]$, $m_0^2-m_0\le\frac34$, and $m_1^2\le1$. $\square$

## 1b. Consequence for targets

If $f\in V$, $f\ne0$, $x_0\in\mathrm{supp}f$ then $K_V(x_0)\ge|f(x_0)|^2/\mathbb E|f|^2$. For $f=\mathbf 1_{\Lambda_k}$ on $x_0\in\Lambda_k$ this is $2^n/\binom nk$; for $f=\delta_0$, $2^n$. Every upper bound on $K$ below is a lower bound on $\mathrm{fs}$ on its class, for all $k$ including $k=1,2$.

## 2. Coset fibre decomposition (card S4463)

Fix $x_0$. Phases with $\phi(x_0)=1$ form an abelian group $W$ (every phase mod scalars has one such representative, and products of normalised phases are normalised). Let $H\le W$ be a finite subgroup, $Q:\mathbb F_2^n\to\widehat H$, $Q(x)(h)=h(x)$, $F_y=Q^{-1}(y)$, $\nu(y)=|F_y|2^{-n}$, and $F=F_{y_0}\ni x_0$ the fibre of the trivial character. Let $\theta_1,\dots,\theta_K\in W$ lie in distinct cosets of $H$, and $S=\bigcup_t\theta_tH$, $s=K|H|$.

**Theorem 2.1.** (a) $\mathrm{span}(S)=\bigoplus_y\mathrm{span}(\theta_t|_{F_y}:t\le K)$, functions supported on one fibre at a time. (b) $G(S)$ is unitarily equivalent to $\bigoplus_{y\in\widehat H}|H|\nu(y)G^{(y)}$, where $G^{(y)}=(\mathbb E_{F_y}\bar\theta_t\theta_{t'})_{t,t'}$ and $G^{(y)}=0$ if $F_y=\emptyset$. (c)
$$K_{\mathrm{span}S}(x_0)=\nu(y_0)^{-1}\,K^{F}(\theta_1,\dots,\theta_K;x_0),\qquad K^F(\theta;x_0):=\max_b\frac{|\sum_tb_t|^2}{\mathbb E_F|\sum_tb_t\theta_t|^2}.$$
(d) For $K=1$: the eigenvalues of $G(H)$ are $|H|\nu(y)$, $y\in\widehat H$, and $K_{\mathrm{span}H}(x_0)=1/\nu(y_0)$.

*Proof.* Characters of $\widehat H$ are the evaluations at $h\in H$, so $\mathrm{span}(H)$ is the space $\mathfrak F$ of all functions constant on fibres. Then $\mathrm{span}(\theta_tH)=\theta_t\mathfrak F$ and $\mathrm{span}S=\sum_t\theta_t\mathfrak F$; restricted to $F_y$ a function $\sum_t\theta_tf_t$ is $\sum_tf_t(y)\theta_t$, and the values $f_t(y)$ are free for each $y$. This is (a). For (b) index coefficients by $(t,h)$ and let $\hat c_t(y)=|H|^{-1/2}\sum_hc_{t,h}y(h)$, unitary in $h$. Then $g_c(x)=|H|^{1/2}\sum_t\theta_t(x)\hat c_t(Q(x))$ and
$$c^*G(S)c=\|g_c\|_2^2=|H|\sum_y\nu(y)\,\mathbb E_{F_y}\Big|\sum_t\hat c_t(y)\theta_t\Big|^2=\sum_y|H|\nu(y)\,\hat c(y)^*G^{(y)}\hat c(y).$$
(c) By (a), a maximiser of $|g(x_0)|^2/\|g\|^2$ vanishes off $F$, where $\|g\|^2=\nu(y_0)\mathbb E_F|g|^2$; and $\theta_t(x_0)=1$. (d) $K=1$, $\theta_1=1$, $G^{(y)}=1$ for attained $y$. $\square$

Check: tower block $H=\{1,p\}$, $p(x,y)=-(-1)^{(x+1)(y+1)}$, $x_0=0$: $\nu=(\frac14,\frac34)$, eigenvalues $\frac12,\frac32$, $K=4$. Dependent case: $H=\{1,i^{x},(-1)^{x},(-i)^{x}\}$ on $n=1$: two attained characters, rank $2$.

## 3. Subgroups and Chevalley-Warning

**Corollary 3.1.** Let $H\cong\mathbb Z_2^a\times\mathbb Z_4^b$ be linearly independent as functions (equivalently $Q$ onto). Then $\lambda_{\min}(G(H))\ge|H|2^{-2a-3b}=2^{-a-b}\ge|H|^{-1}$ and $K\le2^{2a+3b}\le|H|^2$. Every sublist $S\subseteq H$ has $\lambda_{\min}(G(S))\ge\lambda_{\min}(G(H))$ by interlacing, and $K_{\mathrm{span}S}\le K_{\mathrm{span}H}$. For real $H$ both bounds are tight on the tower ($\lambda_{\min}=1/|H|$, $K=|H|^2$). For $b=1$, $a=0$ tight on $h=i^{x_1+x_2+x_3}$: $\nu=(\frac18,\frac38,\frac38,\frac18)$, $\lambda_{\min}=\frac12$, $K=8$.

*Proof.* Each attained fibre is a nonempty variety: a generator of order $2$ gives one polynomial of degree $\le2$, a generator of order $4$ gives one of degree $1$ and one of degree $\le2$ (Section 6). Warning's second theorem gives $\nu(y)\ge2^{-2a-3b}$. Theorem 2.1(d) gives the rest. $\square$

The clause $K\le2^{2a+3b}$ is the known term $2^{2d+\ell'}$ of S2385; the point of this section is that it is an equality of the form $K=1/\nu$ and that $\lambda_{\min}$ of a group is only polynomially small. So the exponential smallness of Section 5 needs $\langle S\rangle$ to be dependent: for the $\mathbb Z_4$ chain, $\langle F\rangle=\mathbb Z_4^L$ acts on $2^L$ points.

**What additive structure gives.** With PFR one may reach the hypothesis of Theorem 2.1 from small doubling; see Section 7 for what that yields. Theorem 2.1(c) shows the exact price: $\nu(y_0)^{-1}\le|H|^2$ for the group, times a $K$-term peak on a quadratic variety $F$, not on a flat. The term $K^F$ is where a proof would have to continue. Restriction to a flat inside $F$ loses a factor $r+1$ in the dimension (Section 7). I found no way to compare $\mathbb E_F$ with a flat without that loss.

## 4. Independence: sums add the peak, products multiply it

### 4.1 Two compositions (card S4464)

**Lemma 4.1.** Let $V_i$ be a space of functions on $\mathbb F_2^{n_i}$, $i=1,2$, on $\mathbb F_2^{n_1+n_2}$ written $V_1\otimes V_2$ and $V_1+V_2$ (the latter as functions of one block each). (a) $K_{V_1\otimes V_2}(x_1,x_2)=K_{V_1}(x_1)K_{V_2}(x_2)$. (b) If $1\in V_1\cap V_2$, then $K_{V_1+V_2}(x_1,x_2)=K_{V_1}(x_1)+K_{V_2}(x_2)-1$.

*Proof.* (a) Products of orthonormal bases. (b) $V_i=\mathbb C1\oplus V_i^0$ with $V_i^0$ the mean-zero part; $\mathbb C1,V_1^0,V_2^0$ are mutually orthogonal because the blocks are independent, and $K_{V_i^0}=K_{V_i}-1$. Apply Lemma 1.1(f). $\square$

So a sunflower with core $\phi_0$ and petals on disjoint blocks has, after dividing by $\phi_0$, peak $1+\sum_j\kappa(p_j)\le3q+1$ for $q$ petals, whatever their ranks and overlaps. Tight: rank-2 petals at the rare point. Note $\lambda_{\min}\ge$ const is *false* for the list $\{1,p_1,\dots,p_q\}$ when $m_j=\frac12$: test $c=(-q/2,1,\dots,1)$ has $\|c\|^2\approx q^2/4$, $\|g\|^2=\frac34q$, so $\lambda_{\min}=O(1/q)$, although $K\le3q+1$. Fact 5's bound $\lambda_{\min}\ge1-\eta$ holds for the petals without the constant.

### 4.2 Down-sets (card S4464)

Let $Y_1\oplus\dots\oplus Y_m=\mathbb F_2^n$ be a splitting into coordinate blocks, $p_i$ a nonconstant phase depending on block $i$ only, and for $T\subseteq[m]$ let $\phi_T=\prod_{i\in T}p_i$. Let $\Delta\subseteq2^{[m]}$ be a down-set, $V_\Delta=\mathrm{span}(\phi_T:T\in\Delta)$, $s=|\Delta|$.

**Theorem 4.2.** The $\phi_T$, $T\in\Delta$, are independent, and with $p_i$ normalised at $x_0$, $\kappa_i=\kappa(p_i)$,
$$K_{V_\Delta}(x_0)=\sum_{T\in\Delta}\prod_{i\in T}\kappa_i\ \le\ \sum_{T\in\Delta}3^{|T|}=\#\{(A,B)\in\Delta^2:A\cup B\in\Delta\}\ \le\ s^2.$$
The last inequality is an equality iff $\Delta=2^{[d]}$ for a subset $[d]$ of the blocks, and then $s=2^d$. Consequently if $\mathbf 1_{\Lambda_k}\in\pi V_\Delta$ for a phase $\pi$ then $s^2\ge2^n/\binom nk$, and if $\delta_0\in\pi V_\Delta$ then $s\ge2^{n/2}$.

*Proof.* Scalars do not change $V_\Delta$, so normalise $p_i(x_0)=1$. Let $m_i=\mathbb Ep_i$, $\sigma_i^2=1-|m_i|^2>0$, $u_i=(p_i-m_i)/\sigma_i$, $u_U=\prod_{i\in U}u_i$. By independence of blocks the $u_U$ are orthonormal. Expanding, $\phi_T=\sum_{U\subseteq T}\prod_{i\in T\setminus U}m_i\prod_{i\in U}\sigma_iu_U$, triangular with nonzero diagonal. As $\Delta$ is a down-set, $V_\Delta=\mathrm{span}(u_U:U\in\Delta)$, of dimension $s$. Hence $K_{V_\Delta}(x_0)=\sum_U\prod_{i\in U}|u_i(x_0)|^2$, and $|u_i(x_0)|^2=|1-m_i|^2/\sigma_i^2=\kappa_i\le3$ by Lemma 1.2. For $T$ fixed, the number of ordered pairs $(A,B)$ with $A\cup B=T$ is $3^{|T|}$, and $A,B\in\Delta$ automatically. Equality in $\le s^2$ means $\Delta$ is closed under union, which for a down-set means it has a largest element. $\square$

Examples. Full cube: tower, $K=4^d=s^2$. Star: sunflower, $3s-2$. Any graph, as a 1-dimensional complex: $K=1+3f_1+9f_2$. Ball of radius $t$ in $[m]$: $\approx3^ts$.

### 4.3 Elimination of a block-additive cluster (card S4465)

The code-merging step of S2300, S2301 places a cluster in a code of dimension $D$, pays $D$, and pays $2$ or $4$ for the rest. Here is a replacement for block-additive clusters that pays $q^2$ and a term depending on the *uncovered* variables.

Let $\mathbb F_2^n=Y_1\oplus\dots\oplus Y_q\oplus Y_0$, $q\ge1$. Let $S=\pi\cdot(\{1\}\cup T_1\cup\dots\cup T_q)\cup R$, $\pi$ a phase, each $T_j$ a list of at most $t$ phases depending only on the $Y_j$ coordinate, $R$ a list of $r$ phases, $t+r\ge1$. With $\mathcal B_{\mathrm{DP}}$ of S3421:

**Theorem 4.3.** For every $x_0$, $K_{\mathrm{span}S}(x_0)\le2^{\dim Y_0}+4q^2\mathcal B_{\mathrm{DP}}(t+r)$.

*Proof.* Multiplying by $\bar\pi$ preserves $K$, so $\pi=1$. Let $\tau_af(x)=f(x+a)$, $E_j=\mathbb E_{a\in Y_j}\tau_a$, $D_j=1-E_j$. These commute. Put $E_{<j}=E_1\cdots E_{j-1}$, $E_*=E_1\cdots E_q$. Then $1=E_*+\sum_jD_jE_{<j}$ (telescoping $1=E_1+D_1$, then applying $E_1=E_1E_2+E_1D_2$, and so on). For $g\in V=\mathrm{span}S$, let $f=g-E_*g$, orthogonal to $E_*g$. So by Lemma 1.1(f), $K_V(x_0)\le K_{E_*V}(x_0)+K_{(1-E_*)V}(x_0)$.

First term: functions in $E_*V$ depend on the $Y_0$ coordinate only, so $K_{E_*V}\le2^{\dim Y_0}$.

Second term. Fix $j$, $a\in Y_1\oplus\dots\oplus Y_{j-1}$, $w\in Y_j$ and put $F_{a,w}=(1-\tau_w)\tau_ag$. In $g=c_01+\sum_{i}\sum_{p\in T_i}c_pp+\sum_{\phi\in R}c_\phi\phi$: the constant is killed; for $p\in T_i$, $i\ne j$, $\tau_ap$ does not depend on $Y_j$, so it is killed; for $p\in T_j$, $\tau_ap=p$. So $F_{a,w}$ is a combination of at most $t+r$ functions $(1-\tau_w)\psi$, $\psi$ a phase. For a phase $\psi=i^b$, $\psi(x+w)/\psi(x)=\zeta(-1)^{\ell(x)}$ with $\zeta\in\mu_4$, $\ell$ linear (expand $b(x+w)-b(x)$, using $x+w=x+w-2x\wedge w$ on lifts). So $(1-\tau_w)\psi=\psi\cdot(1-\zeta(-1)^\ell)$ is $0$, a multiple of a phase ($\ell=0$, or $\ell\neq0$ and $\zeta=\pm i$, where $1-\zeta(-1)^{\ell}=(1-\zeta)i^{\pm\ell}$), or a multiple of $\psi\mathbf 1_H$, $H$ an affine hyperplane ($\ell\ne0$, $\zeta=\pm1$). So $|v\rangle=2^{-n/2}\sum_xF_{a,w}(x)|x\rangle$ is a combination of at most $t+r$ normalised stabilizer states of support codimension $\le1$ (pad with zero coefficients to length $t+r$). As $|F(x)|=2^{n/2}|\langle x|v\rangle|\le\Lambda_{\mathrm{fs}}(|v\rangle)$, S4394(A) gives $|F_{a,w}(x_0)|^2\le2\mathcal B_{\mathrm{DP}}(t+r)\|F_{a,w}\|_2^2$.

Let $d_j=D_jE_{<j}=\mathbb E_{a,w}(1-\tau_w)\tau_a$. By Jensen,
$$|d_jg(x_0)|^2\le\mathbb E_{a,w}|F_{a,w}(x_0)|^2\le2\mathcal B_{\mathrm{DP}}\,\mathbb E_w\|(1-\tau_w)g\|_2^2=4\mathcal B_{\mathrm{DP}}\|D_jg\|_2^2.$$
Now $E_*f=0$, so $f=\sum_jd_jf$, and $d_jf=d_jg$, $D_jf=D_jg$ since $D_jE_*=0$. Therefore
$|f(x_0)|\le2\sqrt{\mathcal B_{\mathrm{DP}}}\sum_j\|D_jf\|_2\le2\sqrt{\mathcal B_{\mathrm{DP}}}\,\sqrt q\,(\sum_j\|D_jf\|_2^2)^{1/2}\le2q\sqrt{\mathcal B_{\mathrm{DP}}}\|f\|_2$, as each $\|D_jf\|\le\|f\|$. $\square$

**Corollary 4.4.** If $\mathbf 1_{\Lambda_k}\in\mathrm{span}S$ and $\dim Y_0\le n-\log_2\binom nk-1$ (for $\delta_0$: $\dim Y_0\le n-1$), then $4q^2\mathcal B_{\mathrm{DP}}(t+r)\ge2^{n-1}/\binom nk$. So with S4391, for $\delta_0$, $n\le3+2\log_2q+4\sqrt{(t+r)\log_2(2(t+r))}$. In words: for $t=1$ the $q$ petals of a sunflower contribute only $2\log_2q$ to $n$; the quadratic count has to be paid by $R$ alone. With a core on $c$ bits, apply the theorem on the slice of the core through $x_0$, at the cost of a factor $2^c$.

Checks. $R=\emptyset$, $t=1$: bound $1+4q^2$ for $Y_0=0$, true value $\le3q+1$. $q=1$, $R=\emptyset$, $Y_0=0$: bound $5$, true value $\le4$. Tightness of the first term: $R$ the characters of $Y_0$, $t=1$: true value $2^{\dim Y_0}+\sum\kappa_j$.

**Where it stops.** One step removes a sunflower for about $2\log_2q$ bits, against $(2s)^{2q}$ for code merging. It does not iterate. After one step the survivors are truncated to hyperplanes that depend on $\tau_w$ and on the phase, so a second sunflower in $R$ no longer has block structure in the sense above. If all of $S$ were a union of sunflowers of size $q$ and blocks survived, the count would give $n\lesssim(s/q)\log q$, beyond $n^2$ for $q\ge s^{1/2+\epsilon}$. I could not prove any such statement. Also the tower shows the limit of the mechanism: there the largest block-additive cluster is the star $\{1,p_1,\dots,p_m\}$, with $q=\log_2s$, so eliminating it gains nothing.

## 5. Exponentially small $\lambda_{\min}$ on a Sidon spectrum (card S4461)

**Theorem 5.1 ($\mathbb Z_4$ chain).** Let $L\ge1$, $n=L$, $\psi_k=i^{x_1+\dots+x_k}$ ($\psi_0=1$) and $B_k=\psi_{k-1}(-i)^{x_k}=i^{x_1+\dots+x_{k-1}-x_k}$, $1\le k\le L$. Then $F=(1,B_1,\dots,B_L)$ is a linearly independent list of $s=L+1$ phases on $\mathbb F_2^L$ such that:

1. $B_1,\dots,B_L$ are orthonormal, $\sum_k|\langle1,B_k\rangle|^2=1-2^{-L}$, and $\lambda_{\min}(G(F))=1-\sqrt{1-2^{-L}}\le2^{-L}=2^{-(s-1)}$;
2. $V=\mathrm{span}F$ has an orthonormal basis of phases, so $K_V(x)=s$ for every $x$;
3. the spectrum $\{0\}\cup\{m(k)\}$, $m(k)=(1^{k-1},-1,0^{L-k})\in\mathbb Z_4^L$, is a Sidon set in $\mathbb Z_4^L$.

*Proof.* Put $\alpha=\frac{1-i}2$, $\beta=\frac{1+i}2$. For $x\in\{0,1\}$: $1=\alpha i^x+\beta(-i)^x$ ($x=0$: $\alpha+\beta=1$; $x=1$: $i(\alpha-\beta)=i(-i)=1$). Multiply by $\psi_{k-1}$: $\psi_{k-1}=\alpha\psi_k+\beta B_k$. Iterating,
$$\psi_0=\alpha^L\psi_L+\beta\sum_{k=1}^L\alpha^{k-1}B_k.$$
So $g=1-\beta\sum_k\alpha^{k-1}B_k=\alpha^L\psi_L$ has $\|g\|_2^2=2^{-L}$: the constant is $2^{-L/2}$-close to the span of the $B_k$, with coefficients of size about $1$.

Part 1, exactly. For $j<k$ the function $\bar B_jB_k$ has, in the variable $x_j$, the factor $\overline{(-i)^{x_j}}\,i^{x_j}=(-1)^{x_j}$, and no other dependence on $x_j$. So $\langle B_j,B_k\rangle=0$. Next $|\mathbb EB_k|^2=\prod_{i\le k}\frac12=2^{-k}$, as $|\mathbb Ei^{\pm x}|^2=\frac12$. So $G=\begin{pmatrix}1&v^*\\v&I_L\end{pmatrix}$ with $\|v\|^2=\sum_k2^{-k}=1-2^{-L}$. This arrow matrix has eigenvalues $1\pm\|v\|$ and $1$ with multiplicity $L-1$.

Independence: suppose $e+\sum_kb_kB_k=0$, and let $k^*$ be the largest index with $b_{k^*}\ne0$. Only $B_{k^*}$ depends on $x_{k^*}$, and comparing $x_{k^*}=0,1$ gives $b_{k^*}\psi_{k^*-1}(1+i)=0$. So all $b_k=0$ and $e=0$.

Part 2: let $e_0=1$, $e_k=\psi_{k-1}(-1)^{x_k}$. For $j<k$, $\bar e_je_k$ depends on $x_k$ through the factor $(-1)^{x_k}$ only, so its mean is $0$; thus $(e_k)$ is orthonormal. From $i^x=\beta+\alpha(-1)^x$ and $(-i)^x=\alpha+\beta(-1)^x$ we get $\psi_k=\beta\psi_{k-1}+\alpha e_k$, $B_k=\alpha\psi_{k-1}+\beta e_k$. By induction $\psi_k,B_k\in\mathrm{span}(e_0,\dots,e_k)$, so $V\subseteq\mathrm{span}(e_0,\dots,e_L)$, with equality by dimension. All $|e_k|=1$, so $K_V\equiv L+1$.

Part 3: suppose $m(a)+m(b)=m(c)+m(d)$ with $a\le b$, $c\le d$, indices in $\{0,\dots,L\}$, $m(0)=0$. If $b>d$, read coordinate $b$: left side $-1+[a=b](-1)$, right side $0$; both $-1,-2\ne0$ in $\mathbb Z_4$. Symmetrically $d>b$ is impossible. So $b=d$ and $m(a)=m(c)$, $a=c$. $\square$

Exact check $L=1$: $\lambda_{\min}=1-2^{-1/2}=0.293$, the pair $1,(-i)^x$ of overlap $2^{-1/2}$. $L=2$: eigenvalues $1,1\pm\sqrt3/2$, $\lambda_{\min}=0.134$.

**Theorem 5.2 (real chain).** Let $n=2L$ with blocks $(u_k,v_k)$, $B^{(k)}_{ab}=(-1)^{(u_k+a)(v_k+b)}$, $\pi_k=B^{(k)}_{00}$, $\psi_k=\prod_{i\le k}\pi_i$. Then $F=(1)\cup(\psi_{k-1}B^{(k)}_{ab}:1\le k\le L,(a,b)\ne(0,0))$ is a linearly independent list of $s=3L+1$ real quadratic phases with $\lambda_{\min}\le4^{-L}/(2-4^{-L})$ and $K_{\mathrm{span}F}\equiv s$, and the spectrum is a Sidon set in the $\mathbb F_2$-space of quadratic forms mod constants.

*Proof.* $B_{ab}=1-2\delta_{(a+1,b+1)}$ on $\mathbb F_2^2$, so $\sum_{a,b}B_{ab}=2$, and these four functions are a basis of $\mathbb C^{\mathbb F_2^2}$ (matrix $J-2P$, $P$ a permutation matrix, with $J$ the all-ones matrix; on $\mathbf 1$ it acts as $2$ and on $\mathbf 1^\perp$ as $-2P$). So $\psi_{k-1}=\frac12\psi_k+\frac12\psi_{k-1}\sum_{(a,b)\ne0}B^{(k)}_{ab}$, and $1=2^{-L}\psi_L+\sum_k2^{-k}\psi_{k-1}\sum_{(a,b)\ne0}B^{(k)}_{ab}$. Coefficient norm$^2$: $1+3\sum_k4^{-k}=2-4^{-L}$; residual $2^{-L}\psi_L$.

Independence: if $e+\sum_k\psi_{k-1}w_k=0$ with $w_k\in\mathrm{span}(B^{(k)}_{ab}:(a,b)\ne0)$ and $k^*$ is the largest index with $w_{k^*}\ne0$, then fixing the earlier blocks shows $w_{k^*}$ is constant in block $k^*$. But $1=\frac12\sum_{a,b}B_{ab}$ has a nonzero coefficient on $B_{00}$, so no nonzero constant lies in the span of the other three.

Peak: let $U^0$ be the mean-zero functions on $\mathbb F_2^2$, with basis the three nonzero Walsh characters, and $A_k=\psi_{k-1}U^0(u_k,v_k)$. As in Theorem 5.1, $\mathbb C1\perp A_1\perp\dots\perp A_L$: for $j<k$ the variables of block $k$ occur only in the mean-zero factor. Since each $B_{ab}$ has mean $\frac12$, $\psi_{k-1}B^{(k)}_{ab}\in\frac12\psi_{k-1}+A_k$ and $\psi_k\in\frac12\psi_{k-1}+A_k$, so by induction $F\subset\mathbb C1\oplus\bigoplus A_k$, of dimension $3L+1=|F|$. These spaces have orthonormal bases of unimodular functions. So $K\equiv s$.

Sidon: in forms mod constants with $p_i=u_iv_i$, the element of $\psi_{k-1}B^{(k)}_{ab}$ is $e(k,a,b)=\sum_{i\le k}p_i+bu_k+av_k$. A sum $e(k,\cdot)+e(k',\cdot)$ with $k<k'$ (with $k=0$ for the element $0$) determines $k,k'$ from the quadratic part $\sum_{k<i\le k'}p_i$, and $(a,b),(a',b')$ from the linear parts in blocks $k,k'$. A sum with $k=k'$ is linear, supported on block $k$, equal to the nonzero difference $d$ of two nonzero vectors of $\mathbb F_2^2$, and $\{v,v+d\}$ with $v,v+d\neq0$ is unique. $\square$

**Corollary 5.3.** Put $\Lambda(s)=\inf\lambda_{\min}$ over independent lists of $s$ phases. The inference of Fact 4, $n\le\log_2(s/\Lambda(s))$, gives nothing better than $n\le s-1+\log_2s+O(1)$, since $\Lambda(s)\le2^{-(s-1)}$. A quadratic bound needs $\log_2(1/\lambda_{\min})\lesssim\sqrt s$, which is false on a Sidon spectrum. So neither a uniform bound on $\lambda_{\min}$ nor one under a hypothesis of small additive energy can improve $n^2/\log n$. The statement of Fact 5, that only additive structure makes $G$ ill-conditioned, is false. What Fact 5 should say is about $K$: in both chains $K=s$, the least possible value of $\max_xK$.

Tightness of the failure: in both chains the span has a good basis, the $e_k$. Ill-conditioning belongs to the list, not to the space.

## 6. General lower bound on $\lambda_{\min}$ (card S4462)

**Proposition 6.1.** Every linearly independent list of $s$ phases has $\lambda_{\min}(G)\ge(16s)^{-(s-1)}$. Hence $\log_2(1/\Lambda(s))\in[s-1,(s-1)\log_2(16s)]$.

*Proof.* Scale so that $\phi_j=i^{a_j}$. Let $r_x=(\phi_j(x))_j$, row vectors; then $G=\mathbb E_xr_x^*r_x$. The matrix $(\phi_j(x))$ has rank $s$, so pick rows $x_1,\dots,x_s$ forming an invertible $M$. Let $C_i=\{x:r_x\in\mu_4r_{x_i}\}$. These classes are distinct for distinct $i$, and $r_x^*r_x$ is constant on each. $C_i$ contains the set where each $\phi_j\bar\phi_1$, $j\ge2$, takes its value at $x_i$. Write $\phi_j\bar\phi_1=i^{b_j}$ with $b_j$ an integer-valued function, $b_j\equiv\ell_j+2c_j\pmod4$, $\ell_j$ of degree $\le1$, $c_j$ of degree $\le2$ over $\mathbb F_2$. The set is a nonempty variety of degree sum $\le3(s-1)$, so by Warning's second theorem it has density $\ge2^{-3(s-1)}$. Thus $G\succeq2^{-3(s-1)}M^*M$. Next $\det M\in\mathbb Z[i]\setminus0$, so $|\det M|\ge1$, and $\|M\|_F^2=s^2$. By AM-GM on the $s-1$ largest squared singular values, $\sigma_{\min}(M)^2\ge((s-1)/s^2)^{s-1}\ge(2s)^{-(s-1)}$ for $s\ge2$. For $s=1$ the bound reads $\lambda_{\min}\ge1$, which holds. $\square$

## 7. Isotropy (card S4466)

Translate so that $x_0=0$, and take phases normalised at $0$.

**Proposition 7.1 (compression).** Let $M$ be a subspace of codimension $t$ such that every ratio $\phi_j\bar\phi_1$ restricted to $M$ is a scalar times a character of $M$. Then $K_{\mathrm{span}S}(0)\le2^ts$.

*Proof.* On $M$, $g=\phi_1\cdot\sum_jc_j'\chi_j$ with $\chi_j$ characters. Thus $\mathbb E_M|g|^2\ge$ the sum of squares of the Fourier coefficients, and at most $s$ of them are nonzero. By Cauchy-Schwarz $|g(0)|^2\le s\,\mathbb E_M|g|^2\le s2^t\mathbb E|g|^2$. $\square$

Tight on the tower: $M=\{u_1=\dots=u_m=0\}$, $t=m$, $s=2^m$, $K=4^m$. Also good on the family $\{L_0\cdot L\}$ with a common linear factor, which has a huge merged code but $t=1$: $K\le2s$. So a cluster with a common factor costs $2|I|$ against $2^{\rho(I)}$ for code merging, $\rho$ the merged rank. Isotropy thus repairs a second kind of harmless cluster. (Remark, not used: over large fields, Flanders and Atkinson-Lloyd show large linear spaces of bounded rank are of this compression type.)

**Proposition 7.2 (isotropic restriction).** Let $H$ be a real subgroup of $W$ with generators $h_i=(-1)^{q_i}$, $q_i(0)=0$, $i\le r$. If $n>2r$ there is a subspace $A$ of dimension $d=\lceil(n-2r)/(r+1)\rceil$ on which all $q_i$ vanish. Consequently, if $S\subseteq\bigcup_{t\le K}\theta_tH$ and $\delta_0\in\mathrm{span}S$, then $Q(d)\le K$, so $K\ge d^2/(32\log_2(2d))$ by S3444(2).

*Proof.* Let $B_i(u,v)=q_i(u+v)+q_i(u)+q_i(v)$, bilinear. Suppose $v_1,\dots,v_{k-1}$ are independent, $q_i(v_j)=0$, $B_i(v_j,v_l)=0$. Let $C$ be a complement of their span and $W_k=C\cap\{v:B_i(v_j,v)=0\ \forall i,j\}$, of dimension $\ge n-(r+1)(k-1)$. On $W_k$ the $q_i$ are $r$ polynomials of degree $\le2$ with a common zero at $0$. If $\dim W_k>2r$, Chevalley's theorem gives a nonzero common zero $v_k$, automatically independent of the earlier ones. This works while $n-(r+1)(k-1)>2r$, that is for $k\le d$. On $A=\mathrm{span}(v_j)$, $q_i(\sum a_jv_j)=\sum a_jq_i(v_j)+\sum_{j<l}a_ja_lB_i(v_j,v_l)=0$. So every $h\in H$ is $1$ on $A$, and the coefficients in one coset collapse: $\delta_0|_A=\sum_t(\sum_hc_{t,h})\theta_t|_A$, with phases $\theta_t|_A$. $\square$

**Corollary 7.3 (doubling).** Quote PFR over $\mathbb F_2$ (Gowers-Green-Manners-Tao): $|A+A|\le K_0|A|$ implies $A$ is covered by $2K_0^{12}$ cosets of a subspace of size at most $|A|$. Then a real decomposition of $\delta_0$ with $s$ terms and doubling $K_0$ has, with $r=\lfloor\log_2s\rfloor$, $2K_0^{12}\ge Q(\lceil(n-2r)/(r+1)\rceil)$, so $K_0\ge n^{1/6-o(1)}$ when $s=n^{O(1)}$. Consequence: a near-optimal decomposition has spectrum of polynomially large doubling. This is weak: the hypothesis is global, and BSG yields only a subset $S'$, whose collapse in Proposition 7.2 costs a factor $r+1$ in $n$, far too much.

Check: $r=0$: $d=n$, $K\ge Q(n)$. $r=1$, $n=3$: $d=1$. $n=4$: $d=1$, sharp for the elliptic form on $\mathbb F_2^4$ (Witt index 1).

## 8. Additive energy: an exact coincidence and its failure (card S4467)

Let $E(S)=\#\{(a,b,c,d)\in S^4:ab=cd\}$ for $S$ in a real $W$. The value $E/s$ equals the sharp peak on three families: $S$ a group ($E=s^3$, $K=s^2$), $s=3$ ($E=21$, $K=7$), and a sunflower ($E=3s^2-2s$, $K=3s-2$). So one might hope for $K\le E/s$, which would give $Q(n)\ge2^{n/2}$.

**Proposition 8.1.** $K\le E/s$ is false, and $K=O(E/s)$ is false. In the setting of Theorem 4.2 with all $\kappa_i=3$, let $\Delta$ be the cube on $a$ blocks together with $m$ further singletons, $c=2^a$. Then $s=c+m$, $K=c^2+3m$, and $E=s^2+(c-1)c^2+4mc+2m(m-1)$. At $a=2,m=1$: $K=19>17.8=E/s$. At $m=\lceil c^{3/2}\rceil$: $K\ge c^2$ and $E/s=O(c^{3/2})$.

*Proof.* Theorem 4.2 gives $K$. Representation counts: $r(0)=s$; $r(u)=c$ for $u\ne0$ in the cube; $r(z_i+a)=2$ for each of $mc$ elements; $r(z_i+z_j)=2$ for $\binom m2$ elements. $E=\sum_ur(u)^2$. $\square$

Note $K$ is monotone in $S$ and $E/s$ is not. On this example the monotone version $\max_{A\subseteq S}E(A)/|A|$ is within a factor $2$ of $K$: it is at least $c^2$ (take $A$ the cube) and at least $3s-2$ (take $A=S$, as always $E\ge3s^2-2s$ in characteristic $2$). I leave that version as a question, see the report.

## 9. Three real phases (card S4468)

**Proposition 9.1.** For linearly independent real phases $\phi_1,\phi_2,\phi_3$, $K\le7$, with equality for $\{1,p_1,p_2\}$, where $p_1,p_2$ are rank-2 petals on disjoint blocks, $p_i=1$ at one point of four, evaluated at that point.

*Proof.* Divide by $\phi_1$ and normalise at $x_0$: $S=\{1,a,b\}$, $a(x_0)=b(x_0)=1$, with $a,b,ab$ nonconstant by independence. Let $p_0=\Pr[a=b=1]$, $p_1=\Pr[a=-1,b=1]$, $p_2=\Pr[a=1,b=-1]$, $p_3=\Pr[a=b=-1]$. A function in the span takes values $f_0,f_1,f_2,f_3$ on these classes, and these are exactly the vectors with $f_0-f_1-f_2+f_3=0$. For $f_0=1$, minimising $p_0+\sum_{i\ge1}p_if_i^2$ under $f_1+f_2-f_3=1$ gives, by Cauchy-Schwarz, $K=1/(p_0+h)$, $h=(\sum_{i\ge1}1/p_i)^{-1}$ ($h=0$ if some $p_i=0$). Constraints: $t:=p_0\ge\frac1{16}$ by Warning; the level sets through $x_0$ of $a,b,ab$ have density $\ge\frac14$, so $p_i\ge\frac14-t$; $\sum_{i\ge1}p_i=1-t$. If $t\ge\frac14$, $K\le4$. Otherwise $h$ is concave in $(p_1,p_2,p_3)$, so it is minimal at a vertex $(\frac14-t,\frac14-t,\frac12+t)$, where $h(t)=(\frac14-t)(\frac12+t)/(\frac54+t)$. Then $\frac{d}{dt}h=-(\frac7{16}+\frac52t+t^2)/(\frac{25}{16}+\frac52t+t^2)>-1$, so $t+h(t)$ increases, and its value at $t=\frac1{16}$ is $\frac1{16}+\frac9{112}=\frac17$. $\square$

So the exact values begin $1,4,7$ at $s=1,2,3$ (real), and $16$ at $s=4$ (tower). They agree with $N^*(s)=\max_{|\Delta|=s}\#\{(A,B)\in\Delta^2:A\cup B\in\Delta\}$ for $s\le3$. At $s=4$ the value $16$ is attained, but no matching upper bound is proved.

## 10. What failed

- **Gram bounds.** Sections 5, 6: $\lambda_{\min}$ is exponentially small on Sidon spectra, so additive energy cannot control it.
- **Moment method on $G-I$.** $\mathrm{tr}(G-I)^{2m}$ counts closed walks in the overlap graph. In the $\mathbb Z_4$ chain the graph is a star and $\mathrm{tr}(G-I)^{2m}=2(1-2^{-L})^m$. To see $\|G-I\|<1$ one needs $m\gtrsim2^L$, and no walk count of that length is available; the method certifies nothing for $\lambda_{\min}$ or $K$.
- **Angles between clusters.** Lemma 1.1(f) needs $\rho$ quantitatively. In the $\mathbb Z_4$ chain take clusters $\{1\}$ and $\{B_1,\dots,B_L\}$: each is orthonormal, $K_1=1$, $K_2=L$ and $\rho^2=1-2^{-L}$. The test gives $(L+1)/(1-\rho)\approx(L+1)2^{L+1}$, and the truth is $L+1$. Orthogonalising (Sections 4, 5) sees through this; an angle test cannot.
- **BSG/PFR.** Section 7: the collapse onto $A$ costs a factor $r+1$ in $n$. A subset of density $K_0^{-O(1)}$ does not control the rest.
- **Fibres.** Theorem 2.1(c): after the group is paid for, a $K$-term peak remains on a quadratic variety, for which no theorem is available.
- **Induction on blocks for non-down-sets.** Take the tower model: $p_1,\dots,p_m$ independent with $\kappa_i=3$, $S\subseteq\langle p_i\rangle$ arbitrary. Split $S=S_0\sqcup p_mS_1$, $g=g_0+p_mg_1$. Then $\|g\|^2=\|g_0\|^2+\|g_1\|^2-\mathrm{Re}\langle g_0,g_1\rangle$ (the rare value of $p_m$ has weight $\frac14$). With $a=\|g_0\|$, $b=\|g_1\|$ this is at least $a^2+b^2-ab$, and $\sqrt{K_0}a+\sqrt{K_1}b\ge|g(x_0)|$. Minimising gives $K\le\frac43(K_0+K_1+\sqrt{K_0K_1})$. This is exact for the cube ($K_0=K_1$) and exceeds the true value for unbalanced splits: at $K_0=4,K_1=1$ it gives $9.33$, truth $\le7$ for stars. So this induction does not reach $K\le s^2$. The loss is the Cauchy-Schwarz on the cross term.

## 11. Open statements, not proved here

- **Q1.** For arbitrary $S$ in the tower model, is $K\le|S|^2$? More strongly, is $\sup_{|S|=s}K=N^*(s)$ for all lists of $s$ phases? The latter gives $\mathrm{fs}(|0^n\rangle)\ge2^{n/2}$, since $N^*(s)\le s^2$.
- **Q2.** Is $K\le C\max_{A\subseteq S}E(A)/|A|$ for real lists? In particular, is $K=O(s)$ for Sidon spectra? Both chains and all stars satisfy this.
