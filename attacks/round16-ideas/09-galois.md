# Route 09: arithmetic of $\mathbb Q(\omega)$ and simultaneous rank

Round 16, 2026-09-19. No computation; hand arguments only.

## Plan

1. Make the Galois picture rigorous: coefficient field of decompositions, the automorphism $\sigma:\sqrt2\mapsto-\sqrt2$, the complex conjugation / antiunitary $K$, and the resulting "simultaneous rank" characterisation of $\chi(T^{\otimes n})$ via $E_n,O_n$.
2. Understand sharing between the two cat parts: common stabilizer terms, shared subspaces; test on $\chi(T^{\otimes7})\le9$ and the recursion $\chi(T^{\otimes(n+4)})\le3\chi(T^{\otimes n})$.
3. Try to turn sharing into a recursion/rate; examine 2-adic valuation constraints.

## Progress log

### 2026-09-19, entry 1: rational hull and the new lower bound $\chi(T^{\otimes n})\ge\chi(\mathrm{cat}_n)+1$

Notation (unnormalised throughout): $T^{\otimes n}=\sum_x\omega^{\lvert x\rvert}\ket x=C_n+\omega D_n$ with
$$C_n=\sum_{\lvert x\rvert\ \mathrm{even}}i^{\lvert x\rvert/2}\ket x=\mathrm{cat}_n,\qquad D_n=\sum_{\lvert x\rvert\ \mathrm{odd}}i^{(\lvert x\rvert-1)/2}\ket x .$$
(I write $C_n,D_n$ instead of $E_n,O_n$ to avoid a clash with the brief's $E_6=\sum_{\mathrm{even}}\ket x$.) Both have entries in $\mathbb Z[i]$.

**Lemma 1 (rational hull; Proved).** Let $\mathbb K=\mathbb Q(i)$. Call a subspace $W\subseteq\mathbb C^{2^n}$ *$\mathbb K$-rational* if it is spanned by vectors in $\mathbb K^{2^n}$. Every stabilizer-spanned subspace is $\mathbb K$-rational (each stabilizer state is a scalar times a vector with entries in $\{0,\pm1,\pm i\}$). If $W$ is $\mathbb K$-rational and $v=\sum_k\theta_kv_k\in W$ with $v_k\in\mathbb K^{2^n}$ and $\theta_k\in\mathbb C$ linearly independent over $\mathbb K$, then every $v_k\in W$.

*Proof.* $W=\ker M$ for a matrix $M$ with rows in $\mathbb K^{2^n}$ (the annihilator of a $\mathbb K$-rational space is $\mathbb K$-rational). $0=Mv=\sum_k\theta_k(Mv_k)$ with $Mv_k\in\mathbb K^{m}$; $\mathbb K$-independence of the $\theta_k$ gives $Mv_k=0$ coordinatewise. $\square$

Call $R(v)=\mathrm{span}(v_k)$ the *rational hull* of $v$ and, for a $\mathbb K$-rational subspace $P$, $\chi(P)$ = least dimension of a stabilizer-spanned space containing $P$ ("simultaneous rank"). Then $\chi(v)=\chi(R(v))$. For $T^{\otimes n}$ ($1,\omega$ are $\mathbb K$-independent): $R(T^{\otimes n})=P_n:=\mathrm{span}(C_n,D_n)$ and
$$\chi(T^{\otimes n})=\chi(P_n)=\chi(\{\mathrm{cat}_n,D_n\}),$$
and more generally $\chi(C_n+\lambda D_n)=\chi(T^{\otimes n})$ for **every** $\lambda\in\mathbb C\setminus\mathbb K$ (same proof with $\theta=(1,\lambda)$). For $\lambda\in\mathbb K$, $\chi(C_n+\lambda D_n)\le\chi(T^{\otimes n})$ (it lies in $P_n$). Galois: $\sigma:\sqrt2\mapsto-\sqrt2$ (fixes $i$, $\omega\mapsto-\omega$) maps $T^{\otimes n}\mapsto C_n-\omega D_n=(ZT)^{\otimes n}$, which is Lemma 1 seen from the other side.

**Coefficient field (Proved).** If $T^{\otimes n}=\sum_{j\le r}c_js_j$ with $\hat s_j\in\{0,\pm1,\pm i\}^{2^n}$ linearly independent, then $c_j\in\mathbb Q(\omega)=\mathbb K\oplus\omega\mathbb K$ (Cramer on a nonsingular $r\times r$ minor), and writing $c_j=a_j+\omega b_j$ ($a_j,b_j\in\mathbb K$) gives $C_n=\sum a_j\hat s_j$, $D_n=\sum b_j\hat s_j$. (Note $\sqrt2=\omega(1-i)$, so $\sqrt2\,\mathbb K=\omega\mathbb K$.)

**D is a Clifford image of C (Proved).** $X_1D_n$: for $y$ even with $y_1=0$ the amplitude is $i^{\lvert y\rvert/2}$, with $y_1=1$ it is $i^{(\lvert y\rvert-2)/2}=-i\cdot i^{\lvert y\rvert/2}$. So $D_n=X_1S_1^{\dagger}C_n$, and $G:=X_1S_1^\dagger$ is (up to phase) the $T$-fixing Clifford $C_1=XS^\dagger$ of the note: $G\ket T=-i\omega\ket T$. On $P_n$: $GC_n=D_n$, $GD_n=-iC_n$. So $\chi(T^{\otimes n})$ is the simultaneous rank of $\mathrm{cat}_n$ and its image under a local Clifford that fixes $T$.

**Theorem 2 (Proved, elementary).** For every $n\ge1$, $\chi(T^{\otimes n})\ge\chi(\mathrm{cat}_n)+1$. More precisely, for an optimal decomposition space $W$,
$$\dim W=\dim\Pi_+W+\dim(W\cap\mathcal H_{\mathrm{odd}})\ge\chi(\mathrm{cat}_n)+1 ,$$
$\Pi_+=\tfrac12(1+Z^{\otimes n})$.

*Proof.* $W\supseteq P_n$ by Lemma 1, so $D_n\in W\cap\ker\Pi_+$, $D_n\ne0$. $\Pi_+$ maps stabilizer states to stabilizer states or $0$, so $\Pi_+W$ is stabilizer-spanned and contains $\Pi_+C_n=C_n$, hence $\dim\Pi_+W\ge\chi(\mathrm{cat}_n)$. Rank–nullity. $\square$

**Corollary 3.** With $\chi(\mathrm{cat}_7)=6$ (note, Thm. `cat7`, computer-assisted): $\chi(T^{\otimes7})\ge7$, so $7\le\chi(T^{\otimes7})\le9$ (previously $6\le$). Also $\chi(T^{\otimes8})\ge7$ (already implied by monotonicity). Sanity checks: $n=1,2,3$ give $2,2,3$, all tight ($\chi(\mathrm{cat}_1)=\chi(\mathrm{cat}_2)=1$, $\chi(\mathrm{cat}_3)=2$); $n=4,5,6$ give $3,4,4$ vs true $4,6,6$.

Why the projection–separation lemma did not give this: it needs a *term* killed by $\Pi$; here the kernel vector is supplied for free by Galois ($D_n$ is not a stabilizer state, it is a rational consequence of the decomposition). The same trick works for any signed Pauli $\Pi$ with $\dim\Pi P_n=1$, which for $T^{\otimes n}$ means essentially $\pm Z^{\otimes n}$; for every other Pauli $\Pi T^{\otimes n}$ has a 2-dimensional hull and there is no free kernel vector.

### 2026-09-19, entry 2: general form, and the structure of the equality case

**Lemma 4 (rational projection bound; Proved).** For any vector $\psi$ with rational hull $R(\psi)$ and any stabilizer projector $\Pi$ (signed Pauli projector, or more generally any linear map sending stabilizer states to stabilizer states or $0$ and defined over $\mathbb K$):
$$\chi(\psi)\ \ge\ \chi(\Pi R(\psi))+\dim\big(R(\psi)\cap\ker\Pi\big).$$
Proof as Theorem 2: an optimal $W$ contains $R(\psi)$, $\Pi W$ is stabilizer-spanned and contains $\Pi R(\psi)$, and $W\cap\ker\Pi\supseteq R(\psi)\cap\ker\Pi$. The projection–separation lemma is the complementary statement "some optimal decomposition has a *term* in $\ker\Pi$ for suitable $\Pi$"; the two kernel contributions are not additive in general (the killed term might be $D_n$'s direction), so I do not claim $+2$.

**Proposition 5 (equality case; Proved).** Let $n\ge5$ and suppose $\chi(T^{\otimes n})=\chi(\mathrm{cat}_n)+1=:r$, with optimal space $W$ and independent terms $s_1,\dots,s_r$. Then:
1. $W\cap\mathcal H_{\mathrm{even}}=\langle C_n\rangle$, $W\cap\mathcal H_{\mathrm{odd}}=\langle D_n\rangle$, and $\Pi_+W$, $\Pi_-W$ are *optimal* decomposition spaces of $\mathrm{cat}_n$ and of $D_n=G\,\mathrm{cat}_n$. (Apply Theorem 2 with $\Pi_+$ and with $\Pi_-$; both inequalities are tight.)
2. No term is a $Z^{\otimes n}$-eigenstate (it would lie in $\langle C_n\rangle$ or $\langle D_n\rangle$, but $\chi(C_n)=\chi(D_n)\ge2$). So by the fibre lemma of the note every term is a mixed element $s_j=t_j+\mu_jP_jt_j$, $t_j=\Pi_+s_j$ even-supported, $P_j$ a Pauli anticommuting with $Z^{\otimes n}$.
3. The $t_j$ are $r$ pairwise non-proportional stabilizer rays in the $(r-1)$-dimensional space $\Pi_+W$: if $t_j\propto t_k$ then a nonzero combination of $s_j,s_k$ lies in $W\cap\mathcal H_{\mathrm{odd}}=\langle D_n\rangle$, giving $\chi(D_n)\le2$, false for $n\ge5$ ($\chi(\mathrm{cat}_5)=3$).
4. If $\sum_j\gamma_jt_j=0$ is the (unique up to scale) relation among the $t_j$, then $\sum_j\gamma_j\mu_jP_jt_j=\sum_j\gamma_js_j\in W\cap\mathcal H_{\mathrm{odd}}$ is nonzero, so $D_n\propto\sum_j\gamma_j\mu_jP_jt_j$.

So **$\chi(T^{\otimes7})=7$ only if some optimal (6-dimensional) decomposition space of $\mathrm{cat}_7$ contains at least $7$ stabilizer rays $t_j$ in general position whose unique relation $\gamma$, "twisted" by Paulis $\mu_jP_j$ anticommuting with $Z^{\otimes7}$, produces $D_7=X_1S_1^\dagger\mathrm{cat}_7$.** (These are necessary conditions, Proved. Sufficiency needs in addition that the lift of $C_7$ to $W=\mathrm{span}(s_j)$, unique modulo $\langle D_7\rangle$, has odd part in $\langle D_7\rangle$; the exact condition is simply $C_7,D_7\in W$.) The rigid optimal $\mathrm{cat}_7$ spaces (exactly $6$ rays) are excluded immediately. This is a finite check over the optimal $\mathrm{cat}_7$ subspaces from the vocabulary computation of the note (not done: no computation this round).

Heuristic: at $n=5$ the analogous statement "$\chi(T^{\otimes5})=4$" fails (true value $6$), and at $n=3$ it holds ($\chi(T^{\otimes3})=3$; indeed every term of the $n=3$ decompositions listed in the note, a product state, a GHZ-type state and a 1-uniform state, is a $Z^{\otimes3}$-mixed state, as Proposition 5.2 predicts; for $n=3$ item 3 is not forced since $\chi(\mathrm{cat}_3)=2$).

### 2026-09-19, entry 3: the Pauli-pair gadget in Galois coordinates

Setting of the note, Prop. `pairs`: $\nu(T^{\otimes(b+1)})=\min\{\chi(B):(\bra T\otimes I)B\propto T^{\otimes(b+1)}\}$, $B$ on $b+2$ qubits, contracted qubit first. $\bra T=\bra0+\bar\omega\bra1$, $\bar\omega=-i\omega$.

**Reduction to $\mathbb Q(\omega)$ (Proved).** Given an optimal $B=\sum_jc_js_j$, the conditions on $(c_j)$ are linear with coefficients in $\mathbb Q(\omega)$ and have a complex solution, hence a solution in $\mathbb Q(\omega)$; the scalar $\kappa$ can be normalised to $1$ ($\chi$ is scale invariant; $\kappa\in\mathbb Q(\omega)^\times$ by comparing the $\ket{0\cdots0}$ amplitude). So WLOG $B=B'+\omega B''$ with $B',B''\in\mathbb K^{2^{b+2}}$.

**Proposition 6 (gadget equation; Proved).** With $G=X_1S_1^\dagger$ on the contracted qubit ($G\ket0=\ket1$, $G\ket1=-i\ket0$):
$$(\bra T\otimes I)B=T^{\otimes(b+1)}\iff B''+GB'=D_{b+2}.$$
*Proof.* Slices: $(\bra T\otimes I)B=B_0+\bar\omega B_1=(B'_0+B''_1)+\omega(B''_0-iB'_1)$, using $\bar\omega\omega=1$, $\bar\omega=-i\omega$. By Lemma 1 this equals $C_{b+1}+\omega D_{b+1}$ iff $B'_0+B''_1=C_{b+1}$ and $B''_0-iB'_1=D_{b+1}$. Now $GB'=\ket1B'_0-i\ket0B'_1$, so $B''+GB'=\ket0(B''_0-iB'_1)+\ket1(B''_1+B'_0)$, and $\ket0D_{b+1}+\ket1C_{b+1}=D_{b+2}$ (weights: a leading $1$ adds one to an even weight, and $i^{((w+1)-1)/2}=i^{w/2}$). $\square$

Since $D_{b+2}=GC_{b+2}$, substitute $B'=C_{b+2}-U$:
$$\boxed{\ \nu(T^{\otimes(b+1)})=\min_{U\in\mathbb K^{2^{b+2}}}\chi\big(\{\,C_{b+2}-U,\ GU\,\}\big)\ }$$
(simultaneous rank of two rational vectors). Compare $\chi(T^{\otimes(b+2)})=\chi(\{C_{b+2},GC_{b+2}\})$. QPG's gadget is $U=0$: $\chi(\{\mathrm{cat}_{b+2},0\})=\chi(\mathrm{cat}_{b+2})$. The pure lift $B=T^{\otimes b}\otimes\phi$ is another $U$. **A Pauli-pair decomposition beats the cat gadget at the same $b$ iff there is a rational "deformation" $U$ with $\chi(\{\mathrm{cat}_{b+2}-U,GU\})<\chi(\mathrm{cat}_{b+2})$.**

**Theorem 7 (Proved).** If the gadget $B$ is $\mathbb K$-rational (e.g. any $B$ with entries in $\mathbb Q(i)$, like all cat and code-state gadgets), then $B\in\mathrm{span}_{\mathbb Q(\omega)}$... precisely $B=\kappa_0C_{b+2}+i\kappa_1D_{b+2}$ for $\kappa=\kappa_0+\omega\kappa_1$, and $\chi(B)\ge\chi(\mathrm{cat}_{b+2})$.
*Proof.* $B''=0$ in Prop. 6 (for $\kappa=1$) forces $GB'=D_{b+2}$, $B'=C_{b+2}$; for general $\kappa$ expand $\kappa(C+\omega D)=(\kappa_0C+i\kappa_1D)+\omega(\kappa_1C+\kappa_0D)$ and solve the slice equations as above. Then $\Pi_\pm B$ is $\kappa_0C_{b+2}$ or $i\kappa_1D_{b+2}$, one of them nonzero, and $\Pi_\pm$ are stabilizer projections. $\square$

So among rational gadgets the cat is optimal, and any improvement of the exponent through Prop. `pairs` must use a genuinely irrational gadget ($U\ne0$ with $GU\notin\mathbb K\cdot(C-U)$). This is a sharp form of "the irrationality must live inside the gadget".

**Conjecture 8.** $\nu(T^{\otimes(b+1)})=\chi(\mathrm{cat}_{b+2})$ for all $b\ge1$, i.e. $\chi(\{\mathrm{cat}-U,GU\})\ge\chi(\mathrm{cat})$ for all rational $U$. Evidence: the known exact values $\nu(T^{\otimes2})=2$ (a single unit is impossible: $T^{\otimes2}=(\ket{00}+i\ket{11})+\omega(\ket{01}+\ket{10})$ and no Pauli maps $\ket{00}+i\ket{11}$ to $\ket{01}+\ket{10}$, since $Z_1^aX_2$ and $Z_1^aY_2$ give relative phase $\pm i$), $\nu(T^{\otimes4})=3=\chi(\mathrm{cat}_5)$, $\nu(T^{\otimes5})=3=\chi(\mathrm{cat}_6)$, $\nu(T^{\otimes7})=6=\chi(\mathrm{cat}_8)$; $\nu(T^{\otimes6})\in[5,6]$, $\chi(\mathrm{cat}_7)=6$. If true, the Pauli-pair route (every $b$) gives exactly the cat-gluing rates and can never beat QPG unless cat does; it would also imply $\chi(\mathrm{cat}_{b+2})\le\chi(T^{\otimes b})$ (pure lift), consistent with $2\le2,3\le3,3\le4,6\le6,6\le6$. I could not prove it: projecting $W\supseteq\{C-U,GU\}$ by $\Pi_\pm$ only gives $C\in\Pi_+W+G^{-1}\Pi_-W$, i.e. the trivial factor $2$.

(Wording fix for Theorem 7: the conclusion is $B=\kappa_0C_{b+2}+i\kappa_1D_{b+2}$, i.e. a rational gadget lies in the rational plane $P_{b+2}$.)

### 2026-09-19, entry 4: the Galois group, sharing, and the recursion

**Galois group (Proved).** $\mathrm{Gal}(\mathbb Q(\omega)/\mathbb Q)=\{1,\sigma,\tau,\sigma\tau\}$, $\sigma:\omega\mapsto\omega^5=-\omega$ (fixes $i$), $\tau:\omega\mapsto\omega^7=\bar\omega$ (complex conjugation, fixes $\sqrt2$). On decompositions with $\mathbb K$-rational terms:
- $\sigma$ acts trivially on every decomposition *space* $W$ and sends the coefficients $a_j+\omega b_j\mapsto a_j-\omega b_j$: the same $W$ decomposes $(ZT)^{\otimes n}=Z^{\otimes n}T^{\otimes n}$, although $W$ need not be $Z^{\otimes n}$-invariant. This is the whole content of Lemma 1 for $T$.
- $\tau$ moves spaces, $W\mapsto\bar W$, and $\bar W$ decomposes $\overline{T}^{\otimes n}$; composing with $S^{\otimes n}$ gives the note's antiunitary symmetry $K=S^{\otimes n}\circ\mathrm{conj}$, $KW$ again optimal. On the plane: $KC_n=C_n$, $KD_n=iD_n$ (amplitude $i^{w}\cdot\overline{i^{(w-1)/2}}=i\cdot i^{(w-1)/2}$ for odd $w$). $\sigma\tau$ composed with $Z^{\otimes n}S^{\otimes n}$ likewise.
- The $T$-fixing Cliffords $C_q=X_qS_q^\dagger$ are $\mathbb K$-rational and act on $P_n$ by $C\mapsto D$, $D\mapsto -iC$ (entry 1); products of an even number of them act on $P_n$ as scalars. So the only nontrivial structure on $P_n$ is: parity $Z^{\otimes n}$ (eigenvectors $C,D$), the swap $G$, and $K$.

**Sharing (Proved statements).** For a decomposition space $W$ of $T^{\otimes n}$ put $e=\dim(W\cap\mathcal H_{\mathrm{even}})$, $o=\dim(W\cap\mathcal H_{\mathrm{odd}})$. Then $\dim W=\dim\Pi_+W+o=\dim\Pi_-W+e$, $e,o\ge1$, and QPG's spaces are exactly those with $W=(W\cap\mathcal H_{\mathrm{even}})\oplus(W\cap\mathcal H_{\mathrm{odd}})$ ($Z^{\otimes n}$-invariant $W$), which forces $\dim W\ge2\chi(\mathrm{cat}_n)$. "Sharing" = $W$ not $Z^{\otimes n}$-invariant; its amount is $2\chi(\mathrm{cat}_n)-\dim W\le\chi(\mathrm{cat}_n)-1$ (Theorem 2). Hence:

**Barrier 9 (Proved, trivial but worth stating).** $\chi(\mathrm{cat}_n)+1\le\chi(T^{\otimes n})\le2\chi(\mathrm{cat}_n)$. Sharing between the even and odd halves changes $\chi(T^{\otimes n})$ by at most a factor $2$ and cannot change the exponent; the exponent of $T$ equals the exponent of $\mathrm{cat}$, a $\mathbb Q(i)$-rational object with no Galois structure at all. Galois sharing can matter asymptotically only *inside a gadget that is iterated*, which is exactly the $U$-deformation of Prop. 6.

**Rank-9 decomposition of the appendix (Proved by reading the table).** Every one of the nine coefficients has nonzero $\mathbb K$-part and nonzero $\sqrt2\mathbb K$-part, e.g. $c_1=\tfrac{1-i}4-\tfrac i4\sqrt2$, $c_3=\tfrac{1+i}4+\tfrac14\sqrt2$, $c_7=(-1-i)+i\sqrt2$, $c_8=1+\tfrac{1-i}2\sqrt2$, $c_9=i-\tfrac{1+i}2\sqrt2$ (similarly $c_2,c_4,c_5,c_6$). So every term enters both $C_7=\mathrm{cat}_7$ and $D_7$: maximal term-level sharing. Subspace-level: $\dim\Pi_\pm W\ge6$ gives $e,o\le3$; the sharing amount is $12-9=3$.

**Recursion (Proved).** QPG's $\mathrm{cat}_6=\sum_{j\le3}\kappa_js_j$ has $\kappa_j\in\mathbb K$, so $\Phi=\sum_j\kappa_j\Phi_j$, $\Phi_j(v)=\bra{\mathrm{cat}_2}(v\otimes s_j)$, is $\mathbb K$-linear, hence commutes with $\sigma$; from $\Phi(T^{\otimes n})\propto T^{\otimes(n+4)}$ (note, Thm. `recursion`) and Lemma 1, $\Phi(C_n)=\kappa C_{n+4}$ and $\Phi(D_n)=\kappa D_{n+4}$ with the same $\kappa\in\mathbb K$ (also visible directly: $\bra{00}-i\bra{11}$ removes two equal bits, so parity is preserved). Thus $\Phi:P_n\to P_{n+4}$ is an isomorphism of the rational planes and $\chi(P_{n+4})\le3\chi(P_n)$; the same $\Phi$ gives $\chi(\mathrm{cat}_{n+4})\le3\chi(\mathrm{cat}_n)$. The sharing of the $480$-symmetric rank-$9$ decomposition is therefore **inherited from $n=3$**, where $\chi(T^{\otimes3})=3=\chi(\mathrm{cat}_3)+1$ is the equality case of Theorem 2 (sharing $1$), multiplied by $3$: $3\cdot(2\cdot2-3)=3=12-9$. The residue class $4\ell+3$ is special exactly because $n=3$ is the only small $n$ where $T$ beats $2\chi(\mathrm{cat})$ by a lot relative to size: along the recursion, $2\chi(\mathrm{cat}_n)/\chi(T^{\otimes n})$ (upper bounds) is $4/3,1,1,1,4/3,\dots$ for $n\equiv3,0,1,2\pmod4$. The annealer's $288$-symmetric rank-$9$ decomposition has the same sharing amount; whether it is also an image of a rank-3 space is not determined here.

**Mechanism $W_0+G'W_0$ (Proved upper bound).** For any stabilizer-spanned $W_0\ni\mathrm{cat}_n$ and any Clifford $G'$ with $G'\mathrm{cat}_n\propto D_n$ (e.g. any odd product of the $C_q$), $W_0+G'W_0$ is a decomposition space, so $\chi(T^{\otimes n})\le2\dim W_0-\dim(W_0\cap G'W_0)$. With $W_0$ even-supported this is QPG ($W_0\cap G'W_0=0$). A $G'$-invariant $W_0$ gives $\chi(T^{\otimes n})\le\dim W_0$. Again at most a factor $2$ (Barrier 9), so no rate.

### 2026-09-19, entry 5: code states, and 2-adic structure

**Corollary 10 (Proved).** For a code $L\subseteq\mathbb F_2^m$ with $\mathbf 1\notin L$ (so $L^\perp$ has odd words), $\ket{\hat L}=\sum_{x\in L^\perp}\omega^{\lvert x\rvert}\ket x$ has rational hull spanned by its even and odd parts, the even part is the magic code state of $L+\langle\mathbf1\rangle$ (weights in $L^\perp\cap\mathbf 1^\perp$, amplitude $i^{\lvert x\rvert/2}$), and $\chi(\hat L)\ge\chi(\widehat{L+\langle\mathbf 1\rangle})+1$. Same proof as Theorem 2. Generally: for any target $\psi=\psi_0+\omega\psi_1$ with $\psi_0,\psi_1\in\mathbb K^N$ separated by a Pauli eigenspace, $\chi(\psi)\ge\max(\chi(\psi_0),\chi(\psi_1))+1$.

**2-adic valuations (Proved, but weak).** Let $\pi=1-\omega$, the prime of $\mathbb Z[\omega]$ over $2$ ($v(\pi)=1$, $v(1+i)=v(\sqrt2)=2$, $v(2)=4$, residue field $\mathbb F_2$). Take $T^{\otimes n}=\sum_jc_j\hat s_j$ with $\hat s_j\in\{0,\pm1,\pm i\}^{2^n}$, so $\hat s_j\equiv\mathbf 1_{A_j}\pmod\pi$ with $A_j$ the affine support. Let $m=\min_jv(c_j)$ and $J=\{j:v(c_j)=m\}$. Reducing $\pi^{-m}(\cdot)$ mod $\pi$: since all entries of $T^{\otimes n}$ are units, $m\le0$, and
- $m=0$: $\sum_{j\in J}\mathbf 1_{A_j}\equiv\mathbf 1$ over $\mathbb F_2$;
- $m<0$: $\sum_{j\in J}\mathbf 1_{A_j}\equiv0$ over $\mathbb F_2$.

Check on the appendix: $c_1,\dots,c_4$ have $v=-5$ (e.g. $c_3=\tfrac14(1+i)(1+\bar\omega)$, $v=-8+2+1$), the others are larger ($c_5=\tfrac12(1+i)(1+\omega)$, $v=-1$; $c_7=-(1+i)\pi$, $v=3$), and $s_1,\dots,s_4$ all have full support, so $\sum_{j\le4}\mathbf 1_{A_j}=4\cdot\mathbf 1\equiv0$. Consistent. Higher digits: modulo $\pi^k$ the amplitude $\omega^{w}$ is $\sum_{j<k}\binom wj(-\pi)^j$, whose $\pi^j$-coefficient is the integer $e_j(x)=\binom{\lvert x\rvert}j$, a degree-$j$ symmetric function (not a canonical digit, since $2\in\pi^4\mathbb Z[\omega]^\times$ causes carries), while stabilizer amplitudes $i^{\ell}(-1)^q$ contribute linear terms only from level $\pi^2$ ($i\equiv1+\pi^2\bmod\pi^3$) and quadratic ones from $\pi^4$ ($-1\equiv1\bmod\pi^4$). This is the valuation version of the brief's $\omega^w=\omega^{w_0}i^{w_1}(-1)^{w_2}$ (the quartic $e_4$ sits at $\pi^4$, level of $(-1)^q$ quadratics).

**Why valuations cannot give rank bounds (Heuristic, I believe provable).** Coefficient denominators are unrestricted (Cramer denominators are arbitrary $\det$'s in $\mathbb Z[i]$), so every digit condition can be absorbed by cancellations among low-valuation terms; the conditions above are satisfiable by any set of supports containing a dependent subfamily. A rank bound would need a height bound on the coefficients (an extent-type quantity), which is an archimedean, not a $2$-adic, constraint. I found no $2$-adic obstruction that distinguishes candidate constructions (e.g. the targets $\chi(T^{\otimes8})\le8$, $\chi(\mathrm{cat}_{10})\le8$).

## Verdict (2026-09-19)

**Best concrete outcome: Theorem 2, $\chi(T^{\otimes n})\ge\chi(\mathrm{cat}_n)+1$ for all $n$ (Proved, three lines). With the computer-assisted $\chi(\mathrm{cat}_7)=6$ of the note it gives $\chi(T^{\otimes7})\ge7$, so $7\le\chi(T^{\otimes7})\le9$** (the repo had $6\le$; route 10 lists $\chi(T^{\otimes7})\ge7$ as open). The mechanism: a decomposition space is $\mathbb Q(i)$-rational, so it contains the whole rational hull $\mathrm{span}(\mathrm{cat}_n,D_n)$ of $T^{\otimes n}$; $D_n$ is a free, non-stabilizer kernel vector of the parity projector. Confidence it is correct: 95%. It does not touch the exponent (lower bound, $+1$).

Other results:
- Lemma 1 / simultaneous rank: $\chi(T^{\otimes n})=\chi(\{\mathrm{cat}_n,X_1S_1^\dagger\mathrm{cat}_n\})=\chi(\mathrm{cat}_n+\lambda D_n)$ for every $\lambda\notin\mathbb Q(i)$; coefficients in $\mathbb Q(\omega)$; $\sigma$ fixes every decomposition space. Proved.
- Equality case $\chi(T^{\otimes7})=7$ forces an optimal $\mathrm{cat}_7$ space with $\ge7$ rays, all terms $Z^{\otimes7}$-mixed (Prop. 5; necessary conditions Proved). A finite check on the note's vocabulary data would decide $\chi(T^{\otimes7})\ge8$ vs $=7$.
- Gadget equation (Prop. 6, Proved): $\nu(T^{\otimes(b+1)})=\min_U\chi(\{\mathrm{cat}_{b+2}-U,\,GU\})$ over rational $U$. Rational gadgets are never better than the cat (Theorem 7, Proved). Conjecture 8: $\nu(T^{\otimes(b+1)})=\chi(\mathrm{cat}_{b+2})$ (matches all exact data); if true, the Pauli-pair route is exactly the cat route.
- Barrier 9 (Proved): even/odd sharing changes $\chi(T^{\otimes n})$ by at most a factor 2; the $4\ell+3$ gain of the recursion is the $n=3$ equality case $\chi(T^{\otimes3})=\chi(\mathrm{cat}_3)+1$ transported by the rational map $\Phi$.
- 2-adic valuations: only weak parity conditions on leading-valuation supports; no rank constraint (Heuristic).

Exponent: no improvement, and this route cannot give one by itself (Barrier 9); confidence 90% that no Galois-only mechanism beats $0.3963$.

Small computations that would settle things: (i) list optimal $\mathrm{cat}_7$ spaces with $\ge7$ rays and test Prop. 5 ($\chi(T^{\otimes7})\ge8$?); (ii) $\nu(T^{\otimes6})\ge6$ tests Conjecture 8 at $b=5$.
