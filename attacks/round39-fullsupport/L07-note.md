# L07 note: higher-order Fourier analysis and flattenings

Round 39, line L07, id block S4510-S4519. Every proof is here. Sections are numbered; cards point at them.

## 0. Notation

$R=\mathbb Z[i]_{(\pi)}$, $\pi=1+i$ (the $\varpi$ of S0100), $v=v_\pi$, $v(2)=2$, residue field $\mathbb F_2$. A phase is $\phi=\lambda\,i^{x^TSx}$, $\lambda\in\mu_4$, $S$ an integer symmetric matrix, $x\in\{0,1\}^n$. Only $S_{kk}$ mod 4 and $S_{kl}$ mod 2 ($k\ne l$) matter, and every Clifford phase $i^{m\cdot x}(-1)^{q(x)}$ has this form. Write $\bar S$ for $S$ mod 2.

**Shift law.** If $\lambda=1$ then $\phi(a+b)=\phi(a)\phi(b)(-1)^{a^T\bar Sb}$ for $a,b\in\mathbb F_2^n$. Proof: put $z=a\oplus b$. Then $z\equiv a+b$ mod 2 in $\mathbb Z^n$, and $w^TSw$ mod 4 depends only on $w$ mod 2, since $(w+2u)^TS(w+2u)=w^TSw+4(\cdots)$. So $z^TSz\equiv a^TSa+b^TSb+2a^TSb$ mod 4. $\square$

Depth of $t=\sum_jc_j\phi_j$ is $D=\max(0,-\min_jv(c_j))$ (S0100, S1481). Multilinear coefficients: $f=\sum_Tf_Tx^T$, $x^T=\prod_{k\in T}x_k$.

For a matrix $N$ over $R$ let $e_1\le e_2\le\dots$ be its Smith exponents ($N$ has rank $\rho$ over $\mathbb Q(i)$, so $e_1,\dots,e_\rho<\infty$), and
$$\ell_m(N)=\mathrm{length}_R\big((\mathrm{Im}N+\pi^mR^{B})/\pi^mR^{B}\big)=\sum_i(m-e_i)_+ .$$
Four facts, all immediate from the module description: (a) $\ell_m(N+N')\le\ell_m(N)+\ell_m(N')$; (b) $\ell_m(cN)\le\ell_m(N)$ for $c\in R$; (c) $\ell_m(\pi^dN)=\ell_{m-d}(N)$; (d) $\ell_1(N)=\mathrm{rank}_{\mathbb F_2}(N\bmod\pi)$. Also $e_1+\dots+e_k$ is the least valuation of a $k\times k$ minor.

For $f$ on $\mathbb F_2^n$ and $A,B\subseteq\mathbb F_2^n$, the Cayley flattening is $M_f^{A,B}(a,b)=f(a+b)$.

## 1. The phase lattice and the Cayley factorisation

Let $L_n=\{f:\ v(f_T)\ge|T|\ \text{for all }T\}$.

**Lemma 1.1 (S4510).** $L_n$ is a ring under pointwise product, invariant under translations and $GL_n(\mathbb F_2)$, and $L_n$ equals the $R$-span of all phases. Hence if $t=\sum_jc_j\phi_j$ has depth $D$ then $\pi^Dt\in L_n$.

*Proof.* Ring: $\pi^{|T|}x^T\cdot\pi^{|U|}x^U=\pi^{|T|+|U|}x^{T\cup U}$ and $|T|+|U|\ge|T\cup U|$. Phases lie in $L_n$: a phase is a $\mu_4$ scalar times a product of factors $i^{x_k}=1+i\pi x_k$ and $(-1)^{x_kx_l}=1-2x_kx_l$, both in $L_n$, since $i-1=i\pi$ and $v(2)=2$. Conversely $\prod_{k\in T}(1-i^{x_k})=(-i\pi)^{|T|}x^T$, and the left side expands to a $\mathbb Z$-combination of phases, so each basis element $\pi^{|T|}x^T$ of $L_n$ is in the span. Invariance: translates and linear substitutions of phases are phases up to $\mu_4$ scalars (shift law), so the span is invariant. $\square$

Check $n=1$: $L_1=R\oplus R\pi x$, spanned by $1,\ i^x=1+i\pi x$. Also $(-1)^x=1-2x\in L_1$. Check: $\delta_0=1-x\notin L_1$, $\pi\delta_0=\pi-\pi x\in L_1$, so $\pi^n\delta_0=\prod_k(\pi-\pi x_k)$ is the least power in $L_n$: its coefficient at $T=[n]$ has valuation exactly $n$. This is the $\kappa=0$ case of S1481 for $\delta_0$.

Remark. $L_n$ is the local form of the Reed-Muller construction of the Barnes-Wall lattice. Nothing below uses this.

**Lemma 1.2.** Let $A$ be a down-set in $\{0,1\}^n$ (closed under passing to subvectors), $\mathcal T_A=\{\mathrm{supp}\,a:a\in A\}$, $Z$ the square matrix $Z(a,T)=a^T$ ($a\in A$, $T\in\mathcal T_A$), unitriangular for inclusion, so $\det Z=1$; and $\Pi=\mathrm{diag}(\pi^{|T|})$. For each $g\in L_n$ there is a matrix $C$ over $R$ with $M_g^{A,A}=Z\Pi C\Pi Z^T$.

*Proof.* The function $G(a,b)=g(a\oplus b)$ on $\{0,1\}^{2n}$ lies in $L_{2n}$: by Lemma 1.1 it suffices to take $g=\phi$ with $\lambda=1$, and then $G=\phi(a)\phi(b)\prod_{k,l:\bar S_{kl}=1}(1-2a_kb_l)$ is a product of elements of the ring $L_{2n}$. So $G=\sum_{T,U}G_{T,U}a^Tb^U$ with $v(G_{T,U})\ge|T|+|U|$. On a down-set $a^T=0$ unless $T\in\mathcal T_A$. Put $C_{T,U}=\pi^{-|T|-|U|}G_{T,U}$. $\square$

**Lemma 1.3.** For $\phi^*=i^{|x|}$ ($S=I$) and a down-set $A$, the Smith exponents of $M_{\phi^*}^{A,A}$ are exactly $\{2|T|:T\in\mathcal T_A\}$. In particular $M^{A,A}_{\phi^*}$ has full rank $|A|$.

*Proof.* $(-1)^{a\cdot b}=\prod_k(1-2a_kb_k)=\sum_T(-2)^{|T|}a^Tb^T$, and on $A\times A$ only $T\in\mathcal T_A$ survive. So $M_{\phi^*}=DZ\,\mathrm{diag}((-2)^{|T|})Z^TD$, $D=\mathrm{diag}(\phi^*(a))$ a unit diagonal. $\square$

**Theorem 1.4 (S4511, Smith extremality).** For a down-set $A$, every $g\in L_n$ and every $m\ge0$,
$$\ell_m(M_g^{A,A})\le\ell_m(M_{\phi^*}^{A,A})=\sum_{T\in\mathcal T_A}(m-2|T|)_+ .$$

*Proof.* Let $\tau_1\le\tau_2\le\dots$ be the sizes $|T|$ sorted. $M_g$ and $\Pi C\Pi$ have the same Smith form ($Z$ is unimodular). A $k$-minor of $\Pi C\Pi$ on rows $I$, columns $J$ equals $\pi^{\sum_I|T|+\sum_J|U|}$ times a minor of $C$, so $e_1+\dots+e_k\ge2(\tau_1+\dots+\tau_k)$ for all $k$. With $k=\#\{i:e_i<m\}$,
$\ell_m(M_g)=km-\sum_{i\le k}e_i\le\sum_{i\le k}(m-2\tau_i)\le\sum_i(m-2\tau_i)_+$. $\square$

**Corollary 1.5 (down-set barrier).** Let $t$ be $R$-valued or not, and let $t=\sum_{j\le s}c_j\phi_j$ have depth $D$. The Smith-length inequality $\ell_m(\pi^DM_t)\le\sum_j\ell_m(M_{\phi_j})$ on a down-set $A$ is already satisfied with $s=1$ and the single phase $\phi^*$, for every $m$. So on a down-set, and on any image $(PA+x_0,PA+y_0)$ of one under $P\in GL_n(\mathbb F_2)$, the Cayley Smith test proves nothing beyond $s\ge1$, whatever $t$ is. This covers Hamming balls, subcubes, subspaces and the whole cube.

*Proof.* $\pi^Dt\in L_n$ by Lemma 1.1, then Theorem 1.4. For the images, replace $g$ by $g\circ$ the affine map, using invariance of $L_n$. $\square$

Tightness: $A=\Lambda_{\le u}$, $t=\delta_0$, $M_t=I$. At $D=2u$, the least depth forced on $A+A$ (Section 3), $\ell_m(\pi^{2u}I)=(m-2u)_+|A|$ and $\ell_m(M_{\phi^*})=\sum_{i\le u}\binom ni(m-2i)_+$, and the excess of the second over the first is $\sum_{i<u}\binom ni(2u-2i)$, which is small relative to $m|A|$ for large $m$. The test is close to equality, not merely satisfied.

## 2. Arbitrary sets: rank and Smith length are capped

For down-sets the extremal phase is explicit. For arbitrary $A,B$ use a random phase.

**Theorem 2.1 (S4512, rank cap).** For all nonempty $A,B\subseteq\mathbb F_2^n$ there is a phase $\phi$ with
$$\mathrm{rank}\,M_\phi^{A,B}\ge\frac{|A||B|}{|A|+|B|-1}>\tfrac12\min(|A|,|B|).$$
Consequently, for every $f$, $\mathrm{rank}\,M_f^{A,B}/\max_\phi\mathrm{rank}\,M_\phi^{A,B}<2$: rank subadditivity of a Cayley flattening never proves more than $\mathrm{fs}(f)\ge2$.

*Proof.* Take $\bar S$ uniform in $\mathrm{Sym}_n(\mathbb F_2)$ and $\phi=i^{x^TSx}$ with $S\in\{0,1\}^{n\times n}$ lifting $\bar S$. By the shift law $M_\phi=D_AH_{\bar S}D_B$ with unit diagonals and $H_{\bar S}(a,b)=(-1)^{a^T\bar Sb}$, so the ranks agree. Let $Y=H_{\bar S}H_{\bar S}^T$. Eigenvalues of $Y$ are nonnegative, so Cauchy-Schwarz gives $\mathrm{rank}\,H_{\bar S}\ge(\mathrm{tr}\,Y)^2/\|Y\|_F^2$, and $\mathrm{tr}\,Y=|A||B|$. Now
$$\|Y\|_F^2=\sum_{a,a'\in A}\sum_{b,b'\in B}(-1)^{(a+a')^T\bar S(b+b')}.$$
For fixed $u,v\in\mathbb F_2^n$, $u^T\bar Sv=\sum_k\bar S_{kk}u_kv_k+\sum_{k<l}\bar S_{kl}(u_kv_l+u_lv_k)$, and the $\bar S_{kk},\bar S_{kl}$ are independent uniform bits, so $\mathbb E(-1)^{u^T\bar Sv}$ is 1 if all these coefficients vanish and 0 otherwise. If $u,v\ne0$ they do not all vanish: take $u_k=1$; if $v_k=1$ the diagonal coefficient is 1; otherwise take $v_l=1$, $l\ne k$, and $u_kv_l+u_lv_k=1$. So the expectation is $\mathbf 1[u=0\text{ or }v=0]$, and
$$\mathbb E\|Y\|_F^2=\#\{(a,a',b,b'):a=a'\text{ or }b=b'\}=|A||B|^2+|A|^2|B|-|A||B|.$$
Pick $\bar S$ with $\|Y\|_F^2$ at most this mean. The second inequality: if $|A|\le|B|$ then $|B|/(|A|+|B|-1)\ge|B|/(2|B|-1)>\frac12$. The consequence: $\mathrm{rank}\,M_f^{A,B}\le\min(|A|,|B|)$. $\square$

Checks. $A=B=\{0,u\}$: the bound is $4/3$, so rank 2, and indeed a phase with $\phi(u)=i$ has determinant $1-\phi(u)^2=2$ (with $\phi(0)=1$). $|A|=1$: bound 1, correct. $f=\delta_0$, $A=B$ a subspace: $M_{\delta_0}=I$, and a nondegenerate form on the subspace also gives full rank.

Johnson scheme. For $A=B=\Lambda_j$ and $t=\mathbf 1_{\Lambda_{2j-2i}}$, $M_t$ is the distance-$(j-i)$ matrix of the Johnson scheme $J(n,j)$, of large rank. By Theorem 2.1 this is irrelevant: phases have rank above half of $\binom nj$ on the same set. Example $j=1$, $k=2$, $n\ge3$: $M_t=J-I$ has rank $n$, and $\phi^*=i^{|x|}$ gives $M_{\phi^*}=DH_ID$ with $H_I=J-2I$ of rank $n$ too.

**Theorem 2.2 (S4514, Smith cap).** Let $A,B$ be arbitrary, $\rho=\max_\phi\mathrm{rank}\,M^{A,B}_\phi$, let $g$ be $R$-valued, and let $D,\mu$ be integers with $D\ge0$, $\mu\ge1$, $D+1>\log_2\rho$. Then there is a phase $\phi$ with
$$\frac{\ell_\mu(M_g^{A,B})}{\ell_{D+\mu}(M_\phi^{A,B})}\le\frac{\min(|A|,|B|)}{\rho\,\big(1-\frac{\log_2\rho}{D+1}\big)}<\frac{2(D+1)}{D+1-\log_2\rho}.$$
So the Smith-length test at depth $D$, namely $\ell_\mu(M_t)=\ell_{D+\mu}(\pi^DM_t)\le s\max_\phi\ell_{D+\mu}(M_\phi)$, proves no more than the right side. For $D\ge n$ it is at most $2(n+1)$ for every $A,B$. For $D\ge n$ and $\rho\le2^{n/2}$ it is at most $4$.

*Proof.* Take $\phi$ attaining $\rho$, with exponents $e_1\le\dots\le e_\rho$. $M_\phi$ has the Smith form of the $\pm1$ matrix $H_{\bar S}$. Pick a nonzero $\rho\times\rho$ minor of $H_{\bar S}$: an integer of absolute value at most $\rho^{\rho/2}$ (Hadamard), so its $2$-adic valuation is at most $\frac\rho2\log_2\rho$ and its $\pi$-adic valuation is at most $\rho\log_2\rho$. Thus $\sum_{i\le\rho}e_i\le\rho\log_2\rho$, and Markov gives $\#\{i:e_i\ge D+1\}\le\rho\log_2\rho/(D+1)$. Each $e_i\le D$ contributes at least $\mu$ to $\ell_{D+\mu}(M_\phi)$, so $\ell_{D+\mu}(M_\phi)\ge\mu\rho(1-\log_2\rho/(D+1))$. And $\ell_\mu(M_g)\le\mu\,\mathrm{rank}\,M_g\le\mu\min(|A|,|B|)$. For the last inequality use $\min(|A|,|B|)<2\rho$ from Theorem 2.1. For $D\ge n$: $\rho\le\min(|A|,|B|)\le2^n$ gives $D+1-\log_2\rho\ge1$ and the expression $2(D+1)/(D+1-\log_2\rho)$ decreases in $D$, so it is at most $2(n+1)$. For $\rho\le2^{n/2}$: $\log_2\rho/(D+1)<\frac12$. $\square$

Reading. A decomposition of $\delta_0$ has $D\ge n$ (Lemma 1.1). For $\mathbf 1_{\Lambda_k}$, Lucas gives $w\in[n-2k,n]$ with $\binom wk$ odd when $k\ge1$, $n\ge2k$, and $(\mathbf 1_{\Lambda_k})_T=\pm\binom{|T|}k$, so $D\ge n-2k$. Hence neither target can be pushed past $O(n)$ by a Cayley flattening used with the global depth, for any $A,B$ (for $k\ge1$ take $\min(|A|,|B|)\le2^{n-2k-1}$ or a down-set). This decides the first question of the line: Cayley rank and Cayley Smith length do not beat $n^2$. They do not even reach $n^{1+\epsilon}$.

The only escape from Theorem 2.2 is to use a depth smaller than the global one, $D\le\log_2\rho$, on $A\times B$. Section 3 examines that.

Tensors. For $\tau_f(a,b,c)=f(a+b+c)$ on the whole group, $\tau_f=\sum_y\hat f(y)\chi_y(a)\chi_y(b)\chi_y(c)$ is diagonal in the character basis, so its slice rank and partition rank equal $|\mathrm{supp}\hat f|$ (Tao, Naslund: diagonal tensors have full slice and partition rank; both ranks are unchanged by invertible maps on the factors). For a phase of bilinear rank $r$ this is $2^r$, and $\hat\delta_0$ is nowhere zero, so the tensor test on the whole group says $\sum_j2^{r_j}\ge2^n$, the same as the Fourier support bound, and is void as soon as one $r_j=n$. For proper subsets $A\times B\times C$ I have no analogue of Theorem 2.1, so tensor flattenings on tricoloured sum-free sets are not decided here.

## 3. Effective depth on a small set

Fix phases $\phi_1,\dots,\phi_s$ with $t$ in their span, and $E\subseteq\mathbb F_2^n$. The effective depth is
$$\mathcal D_E=\min\{D\ge0:\ \pi^Dt|_E\in\textstyle\sum_jR\,\phi_j|_E\}.$$

**Proposition 3.1 (S4513).** (a) $E\subseteq E'$ implies $\mathcal D_E\le\mathcal D_{E'}$. (b) If the $\phi_j|_E$ are linearly independent, then $\mathcal D_E=\mathcal D_{\mathbb F_2^n}$, and this equals the depth of the unique decomposition. (c) Cube bound: let $C=x_0+\langle v_1,\dots,v_d\rangle\subseteq E$ with $v_i$ independent, and let $\Sigma_C(f)=\sum_{w\subseteq[d]}(-1)^{|w|}f(x_0+\sum_{i\in w}v_i)$. Then $v(\Sigma_C(g))\ge d$ for $g\in L_n$, so $\mathcal D_E\ge d-v(\Sigma_C(t))$ if $\Sigma_C(t)\ne0$. For $t=\delta_0$ and $0\in C$ this gives $\mathcal D_E\ge d$. (d) Trade-off: if $t$ is $R$-valued, $A,B\subseteq\mathbb F_2^n$, $E\supseteq A+B$, $d=\mathcal D_E$, then
$$\mathrm{rank}_{\mathbb F_2}(M_t^{A,B}\bmod\pi)\ \le\ s\sum_{0\le i\le d/2}\binom ni(d+1-2i)\ \le\ s\,(d+1)\binom n{\le\lfloor d/2\rfloor}.$$

*Proof.* (a) Restrict. (b) On $E$ coefficients are unique, and they are those of the global decomposition; a representation with $R$-coefficients of $\pi^Dt|_E$ is then that decomposition times $\pi^D$. (c) By Lemma 1.1 we may apply an affine change of coordinates, so $x_0=0$, $v_i=e_i$. Then $\Sigma_C(g)=\pm g_{[d]}$ by Moebius inversion, of valuation at least $d$. Apply to $g=\sum_jc'_j\phi_j=\pi^Dt$ on $C$; this function agrees on $C$ with an element of $L_n$. For $\delta_0$, $\Sigma_C(\delta_0)=\pm1$.

(d) Let $\pi^dt=\sum_jc'_j\phi_j$ on $E$, $c'_j\in R$. Then $\pi^dM_t=\sum_jc_j'M_{\phi_j}$ on $A\times B$, so by the facts in Section 0, $\mathrm{rank}_{\mathbb F_2}(M_t)=\ell_{d+1}(\pi^dM_t)\le\sum_j\ell_{d+1}(M_{\phi_j})$. Up to unit diagonals and a unit scalar, $M_\phi=H_{\bar S}$, and
$$H_{\bar S}(a,b)=\prod_k\big(1-2a_k(\bar Sb)_k\big)=\sum_T(-2)^{|T|}a^T(\bar Sb)^T,$$
with $(\bar Sb)_k\in\{0,1\}$. Modulo $2^{i+1}=$ unit $\cdot\,\pi^{2i+2}$ only $|T|\le i$ survive, so $H_{\bar S}$ mod $\pi^{2i+2}$ factors through $\binom n{\le i}$ columns and the image needs at most that many generators, that is $\#\{j:e_j<2i+2\}\le\binom n{\le i}$. All $e_j$ are even, since $H_{\bar S}$ is an integer matrix and $\pi^2$ is $2$ up to a unit. Thus at most $\binom n{\le i}$ exponents are $\le2i$, and $\ell_{d+1}(H_{\bar S})\le\sum_{i\le d/2}\binom ni(d+1-2i)$ (each $e_j=2i$ contributes $d+1-2i$, and moving mass to smaller exponents only increases the sum). $\square$

Check of (d). $s=1$, $\phi^*$, $t=\phi^*$, $d=0$: $M_t$ mod $\pi$ is the all-ones matrix, rank 1, and the right side is 1. Equality. $A=B=\Lambda_{\le u}$, $t=\delta_0$: $d\ge2u$ by (c), and at $d=2u$ the right side is at least $s\binom n{\le u}$, so the bound is void, in agreement with Corollary 1.5.

**Sets with few cubes.** Call $A\subseteq\mathbb F_2^n$ *6-independent* if every sum of at most 6 distinct elements of $A$ is nonzero. The BCH set $\{(x,x^3,x^5):x\in\mathbb F_{2^m}^*\}$ is 6-independent with $n=3m$, $|A|=2^m-1$.

**Lemma 3.2.** If $A$ is 6-independent, every linear subspace contained in $A+A$ has dimension at most 2.

*Proof.* Nonzero elements of $A+A$ have a unique representation $p+q$, $p\ne q$. Let $u\ne v$ be nonzero in the subspace, $u=p_1+p_2$, $v=q_1+q_2$, $u+v=r_1+r_2$. The six terms sum to 0. Cancel equal pairs; what remains is a sum of at most 6 distinct elements, so nothing remains: the six terms pair off. If $\{p_1,p_2\}\cap\{q_1,q_2\}=\emptyset$ then $p_1,p_2$ both pair with $r_1,r_2$, which leaves $q_1,q_2$ paired with each other, impossible as $q_1\ne q_2$. They cannot share two elements as $u\ne v$. So $u=a+b$, $v=a+c$, $u+v=b+c$, $a,b,c$ distinct. Suppose $w$ lies outside $\langle u,v\rangle$, $w=p+q$. The same argument for the pairs $(u,w),(v,w),(u+v,w)$ shows $\{p,q\}$ meets each of $\{a,b\},\{a,c\},\{b,c\}$ in exactly one element. If $a\in\{p,q\}$, the other element lies in $\{b,c\}$ and then one of the three intersections has size 2. If $a\notin\{p,q\}$, then $b,c\in\{p,q\}$, so $w=u+v$. Both are contradictions. $\square$

So for $t=\delta_0$, $E=A+A$, cubes through 0 force only $\mathcal D_E\ge2$, while $M^{A,A}_{\delta_0}=I$. Proposition 3.1(d) gives:

**Corollary 3.3.** If $\delta_0=\sum_{j\le s}c_j\phi_j$ and $A$ is any subset, then $d=\mathcal D_{A+A}$ satisfies $s(d+1)\binom n{\le\lfloor d/2\rfloor}\ge|A|$. In particular $d\le3$ gives $s\ge|A|/(4(n+1))$.

So a bound $s\ge n^{2+\epsilon}/8$ would follow from effective depth at most 3 on $A+A$ for one set of size $n^{3+\epsilon}$, which may be taken 6-independent (a subset of the BCH set), so that the cube bound does not already exclude $d\le3$.

**What happens when phases stay independent.** Here is why this does not give a bound. By Proposition 3.1(b), if the $\phi_j$ are independent on $E$ then $\mathcal D_E$ is the global depth, at least $n$ for $\delta_0$, and Theorem 2.2 applies: the test is void. Now take $s<|A|$, the only case of interest, since a bound $s\ge|A|/\cdots$ needs $|A|>s$. Then $|E|\ge|A|>s$, so nothing prevents the phases from being independent on $E$. To exclude an $s$-set a proof must therefore bound $\mathcal D_E$ from above for sets $E$ on which the phases may be independent, and in that case it is a bound on the global depth. There is no local input: the upper bounds for depth in the ledger are of the form $M\log_2M$ (S0420) or the conjecture S2107, and each of them, applied directly with $D\ge n$, gives at least as much as the flattening, which loses a factor $\log n$ in $d$. Concretely, a depth law $D\le f(s)$ gives $s\ge f^{-1}(n)$ directly, whereas Corollary 3.3 with $d\le f(s)$ gives only $f(s)\ge cn/\log n$ for $|A|=2^{n/3}$, $s\le2^{n/6}$.

So on the question of the line: the effective depth on a small low-weight set can be small only if the phases are dependent there, and then the flattening gives a real bound, but no mechanism forces that dependence. Effective depth is a parameter of the decomposition, not of the set: for the same $E$ the cube bound gives 2, and a decomposition of $\delta_0$ independent on $E$ has at least $n$.

**Remark (third derivative).** A function $g:\mathbb F_2^n\to\mathbb C^*$ with $\Delta_a\Delta_b\Delta_cg\equiv1$ for all $a,b,c$ (multiplicative derivatives $\Delta_ag(x)=g(x+a)/g(x)$) is a scalar times a phase. Indeed $\Delta_a\Delta_ah=(\Delta_ah)^{-2}$ for every $h$, since $x+2a=x$. With $h=\Delta_bg$ this gives $(\Delta_a\Delta_bg)^2\equiv1$, and $\Delta_a\Delta_bg$ is constant because its derivatives are trivial; call it $(-1)^{B(a,b)}$, with $B$ biadditive. With $b=a$, $(\Delta_ag)^{-2}=(-1)^{B(a,a)}$, so $\Delta_ag$ is $\mu_4$-valued, and $\theta=g/g(0)$ is $\mu_4$-valued with $\theta(a+b)=\theta(a)\theta(b)(-1)^{B(a,b)}$. Thus the binomial quartics cut out exactly the finite set of phases in projective space, and there is no positive-dimensional variety on which a flattening could live. The $\pi$-adic shadow of this vanishing is Lemma 1.2: $M_\phi$ lies in $L_{2n}$.

## 4. The symbol: reduction modulo $\pi$

Let $\mathcal A_n=\mathbb F_2[\xi_1,\dots,\xi_n]/(\xi_k^2)$, $\mathfrak m=(\xi_1,\dots,\xi_n)$. The map $\xi^T\mapsto$ class of $\pi^{|T|}x^T$ is a ring isomorphism $\mathcal A_n\cong L_n/\pi L_n$, since $\pi^{|T|}x^T\cdot\pi^{|U|}x^U=\pi^{|T\cap U|}\pi^{|T\cup U|}x^{T\cup U}$. Write $\rho:L_n\to\mathcal A_n$ for the reduction. S4374 records the same symbol through Pfaffians and a linear form; the determinant form below is shorter.

**Proposition 4.1 (S4515).** For $\phi=\lambda i^{x^TSx}$: $\rho(\phi)=\sum_{T\subseteq[n]}\det(\bar S_T)\,\xi^T$, with $\det\bar S_\emptyset=1$. And $\rho$ is multiplicative, so for symmetric $\bar S,\bar S'$ over $\mathbb F_2$ and all $T$,
$$\det\big((\bar S+\bar S')_T\big)=\sum_{U\sqcup V=T}\det(\bar S_U)\det(\bar S'_V).$$

*Proof.* $\phi=\lambda\prod_ki^{S_{kk}x_k}\prod_{k<l}(-1)^{S_{kl}x_kx_l}$. Since $i\equiv1$, $\lambda\equiv1$, $i^{x_k}=1+i\pi x_k$ reduces to $1+\xi_k$, and $(-1)^{x_kx_l}=1+i\pi^2x_kx_l$ reduces to $1+\xi_k\xi_l$. So $\rho(\phi)=\prod_k(1+\bar S_{kk}\xi_k)\prod_{k<l}(1+\bar S_{kl}\xi_k\xi_l)$, and $(1+\xi_k)^2=1$. The coefficient of $\xi^T$ is the sum over partial matchings $P$ of $T$ of $\prod_{\{k,l\}\in P}\bar S_{kl}\prod_{k\text{ unmatched}}\bar S_{kk}$. On the other side $\det\bar S_T=\sum_\sigma\prod_k\bar S_{k\sigma(k)}$ over $\mathbb F_2$; $\sigma$ and $\sigma^{-1}$ have equal weight by symmetry, so only involutions remain, and involutions are partial matchings. Multiplicativity holds as $\rho$ is a ring map and the phases of forms $S,S'$ multiply to one of form $S+S'$. $\square$

Check: $\bar S=\bar S'=I_2$, $T=\{1,2\}$: left $0$; right $1+1+1+1=0$. $n=2$, $\delta_0=\frac12(\phi_1+\phi_4)$ with $\phi_1=i^{x_1+x_2}(-1)^{x_1x_2}$, $\phi_4=(-i)^{x_1+x_2}$: symbols $1+\xi_1+\xi_2$ and $1+\xi_1+\xi_2+\xi_1\xi_2$, sum $\xi_1\xi_2$. Matches Proposition 4.2.

**Proposition 4.2 (level one).** Let $t=\sum_jc_j\phi_j$ have depth $D\ge1$, and $J=\{j:v(c_j)=-D\}$. Then $\rho(\pi^Dt)=\sum_{j\in J}\rho(\phi_j)$. For $t=\delta_0$: $D\ge n$; $\rho(\pi^n\delta_0)=\xi_1\cdots\xi_n$; and $\rho(\pi^D\delta_0)=0$ for $D>n$. So a decomposition of $\delta_0$ of depth exactly $n$ satisfies, for all $T$,
$$\sum_{j\in J}\det(\bar S_j)_T=\mathbf 1[T=[n]],$$
and for every symmetric $H$, an odd number of $j\in J$ have $H+\bar S_j$ nonsingular.

*Proof.* The first claim: unit coefficients reduce to 1. Next $\pi^n\delta_0=\prod_k(\pi-\pi x_k)$, and $\pi-\pi x_k$ reduces to $\xi_k$. For the last claim multiply by $\rho(\phi_H)$: top coefficient of $\rho(\phi_H)\xi^{[n]}=\xi^{[n]}$ is 1, and by Proposition 4.1 top coefficient of $\rho(\phi_H)\rho(\phi_{S_j})$ is $\det(H+\bar S_j)$. $\square$

Taking $H=\bar S_i$: on the set of forms $\{\bar S_j\}_{j\in J}$ (taken with odd multiplicity), the graph "$\bar S_i+\bar S_j$ nonsingular" has all degrees odd.

Let $r(n)$ be the least number of symbols $\rho(\phi)$ with sum $\xi_1\cdots\xi_n$. Then $|J|\ge r(n)$ for depth-$n$ decompositions, $r(n)$ is even ($T=\emptyset$), $r(n)\le2^{\lceil n/2\rceil}$ by the tensor decomposition, and $r(n)\ge\lceil n/2\rceil+1$ by the argument of Section 6. So $r(1)=r(2)=2$, $r(3)=r(4)=4$. Whether $r(n)=2^{\lceil n/2\rceil}$ is open here. For $n=6$ the $\mathbb F_8$ spread set $\{\mathrm{Tr}(cJ):c\in\mathbb F_8\}$ gives a second solution with 8 forms (for a basis $\omega_1,\omega_2,\omega_3$ the sum is $\prod_i(1+E(\omega_i))$, which starts in degree 6, and the top coefficient counts 7 nonsingular forms), and I could not find 6.

**Lemma 4.2a.** For real phases ($\bar S$ alternating) four symbols never sum to $\xi_1\cdots\xi_6$ at $n=6$. So the real version of $r(6)$ lies in $\{6,8\}$.

*Proof.* Multiplying by a unit, the four forms are $0,A,B,C$. Degree 2 gives $C=A+B$. If two forms coincide the sum has at most two terms and is not $\xi^{[6]}$ (Section 4, $r(6)\ge4$), so $A,B$ are distinct and nonzero. The degree-4 part is $\omega_A^{[2]}+\omega_B^{[2]}+(\omega_A+\omega_B)^{[2]}=\omega_A\omega_B$, where $\omega^{[2]}$ is the degree-4 part of $E(\omega)$. So $\omega_A\omega_B=0$. The top coefficient is the number of nonsingular forms among $A,B,A+B$, which must be odd, so one is nonsingular, and the set is symmetric in these three, so take $A$. Linear substitutions in the $\xi_k$ are automorphisms of $\mathcal A_6$ preserving $E$-symbols and fixing the top element, so take $\omega_A=\xi_1\xi_2+\xi_3\xi_4+\xi_5\xi_6$. Multiplication by $\omega_A$ on the degree-2 part sends each $\xi_a\xi_b$ with $a,b$ in different pairs to the single monomial $\xi_a\xi_b$ times the third pair, and these 12 monomials are distinct and differ from the images of the three pairs, which are $\xi_{1234}+\xi_{1256}$, $\xi_{1234}+\xi_{3456}$, $\xi_{1256}+\xi_{3456}$, with only relation that their sum is 0. So the kernel is $\{0,\omega_A\}$, and $B\in\{0,A\}$, a contradiction. $\square$

**Group-algebra form.** Let $\Lambda=\mathrm{Alt}_n(\mathbb F_2)$ and $E(\omega)=\rho(\phi)$ for the real phase with $\bar S=\omega$. By Proposition 4.1, $E$ is a homomorphism from $(\Lambda,+)$ to the units of $\mathcal A_n$. A set $\mathcal S\subseteq\Lambda$ with $\sum_{\omega\in\mathcal S}E(\omega)=\xi^{[n]}$ is a word of weight $|\mathcal S|$ in the group algebra $\mathbb F_2[\Lambda]$, a function on $\mathbb F_2^{\binom n2}$, lying in one coset of the ideal $\ker\Theta$, $\Theta[\omega]=E(\omega)$. So $r(n)$, for real phases, is a coset minimum weight of a Reed-Muller-type problem. Powers of the augmentation ideal are the Reed-Muller codes; the difficulty is that $\ker\Theta$ is not contained in them. The next theorem is what survives when it is, up to a given degree.

**Theorem 4.3 (S4516, general position).** Let $\omega_1,\dots,\omega_d\in\Lambda$ be independent, $\mathcal H=\langle\omega_c\rangle$, and let $e_0\ge1$, $2e_0\le n$. Suppose for each $1\le e<e_0$ the $\binom de$ products $\prod_{c\in C}\omega_c$, $|C|=e$, computed in $\mathcal A_n$ with $\omega_c=\sum_{k<l}(\omega_c)_{kl}\xi_k\xi_l$, are $\mathbb F_2$-independent. If $\mathcal S$ is a nonempty subset of a coset of $\mathcal H$ in $\Lambda$ and $\sum_{\omega\in\mathcal S}E(\omega)\in\mathfrak m^{2e_0}$, then $|\mathcal S|\ge2^{e_0}$.

*Proof.* Multiplying by a unit $E(\omega_0)$ preserves the ideal $\mathfrak m^{2e_0}$, so take $\mathcal S\subseteq\mathcal H$. In $\mathbb F_2[\mathcal H]$ put $z_c=1+[\omega_c]$, so $z_c^2=0$ and the $z^C$ are a basis. Write $\alpha=\sum_{\omega\in\mathcal S}[\omega]=\sum_Ca_Cz^C\ne0$, and let $e=\min\{|C|:a_C\ne0\}$. The ring map $\Theta$ sends $z_c$ to $1+E(\omega_c)=\omega_c+(\text{degree}\ge4)$, because $E(\omega)=\prod_{k<l}(1+\omega_{kl}\xi_k\xi_l)$ has degree-2 part $\omega$. So $\Theta(\alpha)=\sum_{|C|=e}a_C\prod_{c\in C}\omega_c+(\text{degree}\ge2e+2)$. If $e=0$ the constant term is 1 and $\Theta(\alpha)\notin\mathfrak m$. If $1\le e<e_0$ the degree-$2e$ part is nonzero by hypothesis, and $2e<2e_0$. Both contradict $\Theta(\alpha)\in\mathfrak m^{2e_0}$. So $e\ge e_0$.

It remains to show: a nonzero $\alpha\in\mathbb F_2[\mathcal H]$ all of whose $z$-monomials have degree at least $e_0$ has at least $2^{e_0}$ group elements in its support. Induct on $d$; $e_0=0$ is trivial, and $d=0$ forces $e_0=0$. Write $\alpha=\alpha_0+[\omega_d]\alpha_1=(\alpha_0+\alpha_1)+z_d\alpha_1$, with $\alpha_0,\alpha_1\in\mathbb F_2[\langle\omega_1,\dots,\omega_{d-1}\rangle]$. Then $\alpha_0+\alpha_1$ has monomials of degree at least $e_0$, and $\alpha_1$ of degree at least $e_0-1$, and $\mathrm{wt}\,\alpha=\mathrm{wt}\,\alpha_0+\mathrm{wt}\,\alpha_1$. If $\alpha_1=0$ apply induction to $\alpha_0$. If $\alpha_0+\alpha_1=0$ then $\alpha_1\neq0$ and $\mathrm{wt}\,\alpha=2\mathrm{wt}\,\alpha_1\ge2\cdot2^{e_0-1}$. Otherwise $\mathrm{wt}\,\alpha\ge\mathrm{wt}(\alpha_0+\alpha_1)\ge2^{e_0}$. $\square$

Checks. Tensor: $\omega_c=\xi_{2c-1}\xi_{2c}$, $d=n/2$, $e_0=n/2$, $\mathcal S=\mathcal H$, equality $2^{n/2}$. Necessity of the hypothesis: $\omega_1=\xi_1\xi_2$, $\omega_2=\xi_1\xi_3$, $e_0=3$: products at $e=2$ vanish, and $\mathcal S=\mathcal H$ has $|\mathcal S|=4<8$ with $\sum E=(1+E(\omega_1))(1+E(\omega_2))=0$. Duplicates: $\mathcal S$ is a set, so in a depth-$D$ decomposition with $D>n$, where symbols may cancel in pairs (for instance $\phi$ and $\phi\chi$, with $\chi$ a character, have the same symbol), the theorem applies only to the forms of odd multiplicity.

Heuristic remark, no claim. Counting dimensions, the products of $d$ forms can be independent up to degree $e$ only if $\binom de\le\binom n{2e}$, that is $d\lesssim n^2/(4e)$ up to constants, and generic forms should reach this. If an $s$-set has $d\approx s$ then $e_0\approx n^2/(4s)$, and the theorem reads $s\ge2^{n^2/(4s)}$, that is $s\log_2s\gtrsim n^2/4$: the same $n^2/\log n$ as the uncertainty bound, reached from a different direction, at level one, in general position. To go past it one must exploit the relations in $\ker\Theta$ (Pluecker-type, $z_{kl}z_{km}$ and $z_{kl}z_{mp}+z_{km}z_{lp}$), that is, words in which the leading form cancels.

## 5. Single-witness barrier

A lower bound by annihilation shows that every $s$-set of phases is killed by a functional $\mu$ with $\mu(t)\ne0$.

**Theorem 5.1 (S4517).** Let $\mathcal T$ be a finite family of linear functionals on $\mathbb C^{2^n}$ with $\Pr_\phi[\mu(\phi)\ne0]\ge p$, $0<p<1$, for each $\mu\in\mathcal T$, $\phi$ a uniform phase. Then there is a set of $s=\lfloor\ln|\mathcal T|/\ln(1/(1-p))\rfloor+1$ phases not annihilated by any single $\mu\in\mathcal T$. In particular, with $\mathcal T$ the inner products with phases, or with all stabilizer states, one has $p\ge p_\infty=\prod_{i\text{ odd}}(1-2^{-i})>0.419$, and $s\le1.28\,(\frac{n^2}2+\frac32n+2)+1$ suffices. So no argument producing a single phase or stabilizer state orthogonal to every $\phi_j$ can prove $\mathrm{fs}(t)>0.64n^2+O(n)$, for any $t$.

*Proof.* For a uniformly random $s$-tuple, $\Pr[\mu$ kills all$]\le(1-p)^s$; the union bound over $\mathcal T$ is below 1 when $(1-p)^s|\mathcal T|<1$. For the bound on $p$: let $\psi=\tau\mathbf 1_F$ be a stabilizer state, $F$ a flat of dimension $f$. Then $\langle\psi,\phi\rangle=\sum_{x\in F}\bar\tau(x)\phi(x)$, and $\phi|_F$ is uniform among phases on $F$ in affine coordinates, up to scalar, because restriction is a surjective homomorphism of the group of phases. So $\bar\tau\phi|_F$ is a uniform phase on $\mathbb F_2^f$ up to a scalar, with form $\bar S$ uniform in $\mathrm{Sym}_f(\mathbb F_2)$. If $\bar S$ is nonsingular the overlap is nonzero: for a phase $\theta$ with $\theta(0)=1$ the shift law gives $|\mathbb E\theta|^2=\mathbb E_u\theta(u)\mathbb E_x(-1)^{x^T\bar Su}=2^{-f}\sum_{u:\bar Su=0}\theta(u)=2^{-f}$. The fraction of nonsingular matrices in $\mathrm{Sym}_f(\mathbb F_2)$ is $\prod_{i\text{ odd},\,i\le f}(1-2^{-i})$ (MacWilliams 1969), at least the infinite product $0.4194\ldots$. There are $2^n\prod_{k=1}^n(2^k+1)\le2.4\cdot2^{n+n(n+1)/2}$ stabilizer states up to scalar (Gross, Aaronson-Gottesman), so $\log_2|\mathcal T|\le\frac{n^2}2+\frac32n+2$, and $1/\log_2(1/0.5806)<1.28$. $\square$

General form: a witness method needs a family of at least $(1-p)^{-s}$ functionals to reach $s$. To reach $n^{2+\epsilon}$ with $p$ constant one needs $\log_2|\mathcal T|\ge cn^{2+\epsilon}$. For instance sums of $u$ phases have $\log_2|\mathcal T|\approx un^2/2$ (ignoring coefficients), so they must have $u\ge n^\epsilon$. This barrier is about witnesses of low description length. An arbitrary vector in the orthogonal complement of the span always works, so nothing here limits $\mathrm{fs}$ itself.

## 6. The linear bound, complex case

The orthogonal-phase test is not empty. It gives the real constant $\frac12$ for complex phases, against $\frac13$ in S3444 and S2385.

**Theorem 6.1 (S4518).** $\mathrm{fs}(|0^n\rangle)\ge\lceil n/2\rceil+1$ for all $n\ge1$. Precisely: for phases $\phi_1,\dots,\phi_r$ with $r\le\lceil n/2\rceil$ there is a phase $\psi$ with $\psi(0)=1$ orthogonal to all of them. Also $r(n)\ge\lceil n/2\rceil+1$ for the number $r(n)$ of Section 4.

*Proof.* Write $\phi_j=\lambda_ji^{x^TS_jx}$.

Step 1. There are independent $u_1,\dots,u_r\in\mathbb F_2^n$ with $u_i^T(\bar S_i+\bar S_j)u_j=0$ for $i<j$. Choose them in turn. Given $u_1,\dots,u_{j-1}$, the $j-1$ linear conditions on $u_j$ define a subspace of dimension at least $n-j+1$, which exceeds $j-1=\dim\langle u_1,\dots,u_{j-1}\rangle$ as $2(j-1)<n$ for $j\le\lceil n/2\rceil$. So a valid $u_j$ outside that span exists.

Step 2. There is a symmetric $\bar H$ with $\bar Hu_j=\bar S_ju_j$ for $j\le r$. Extend to a basis $u_1,\dots,u_n$. Define a symmetric bilinear form by $\beta(u_i,u_j)=u_i^T\bar S_ju_j$ for $i\le j\le r$, $\beta(u_a,u_j)=u_a^T\bar S_ju_j$ for $a>r\ge j$, $\beta(u_a,u_b)=0$ for $a,b>r$. For $i<j\le r$, Step 1 gives $u_j^T\bar S_iu_i=u_i^T\bar S_iu_j=u_i^T\bar S_ju_j$. So $u_a^T\bar Hu_j=u_a^T\bar S_ju_j$ for all basis vectors $u_a$ and $j\le r$, where $\bar H$ is the matrix of $\beta$.

Step 3. Let $H$ be the $\{0,1\}$ lift of $\bar H$, $y\in\mathbb F_2^n$, $\psi=i^{x^THx}(-1)^{y\cdot x}$, $\theta_j=\bar\psi\phi_j/\lambda_j$. Then $\theta_j(0)=1$ and $\theta_j$ has bilinear form $B_j=\bar S_j+\bar H$ with $B_ju_j=0$. The shift law gives $\theta_j(x+u_j)=\theta_j(x)\epsilon_j$, $\epsilon_j=\theta_j(u_j)$, and $x=u_j$ gives $\epsilon_j^2=1$. Changing $y$ multiplies $\epsilon_j$ by $(-1)^{y\cdot u_j}$. Since the $u_j$ are independent, choose $y$ with $\epsilon_j=-1$ for all $j$. Then $\mathbb E\theta_j=-\mathbb E\theta_j=0$.

Step 4. If $\delta_0=\sum_jc_j\phi_j$ with $r$ terms, then $1=\overline{\psi(0)}=\sum_x\bar\psi(x)\delta_0(x)=\sum_jc_j\lambda_j2^n\mathbb E\theta_j=0$. So $\mathrm{fs}(\delta_0)>\lceil n/2\rceil$.

For $r(n)$: if $\sum_{j\le r}\rho(\phi_j)=\xi^{[n]}$ with $r\le\lceil n/2\rceil$, Steps 1, 2 give $\bar H$ with every $\bar H+\bar S_j$ singular, contradicting Proposition 4.2. $\square$

Checks. $n=1$: bound 2, true since $\delta_0$ is not a phase. $n=2$: bound 2, and $\delta_0=\frac12(\phi_1+\phi_4)$ shows equality, so the range $r\le\lceil n/2\rceil$ cannot be raised at $n=2$. $n=3$, $r=2$: $u_2$ ranges over a plane minus $\{0,u_1\}$, nonempty. Scalars $\lambda_j$ play no role.

By pinning $k$ coordinates to 1, $\mathrm{fs}(D^n_k)\ge\lceil(n-k)/2\rceil+1$. This improves nothing asymptotically; it matters only below the crossing with $n^2/(32\log_2(2n))$.
