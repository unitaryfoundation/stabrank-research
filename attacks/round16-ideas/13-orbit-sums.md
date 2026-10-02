# Route 13: orbit-symmetric decompositions (2026-09-19)

**Plan.** (1) Orbit sums $F_s(w)$ of non-symmetric stabilizer states $s$: which symmetric functions do they reach beyond $V_m$ (need the $w\bmod8$ bit)? (2) Cost: smallest $S_m$-invariant (or $G$-invariant, $G\le S_m$) subspace $W$ spanned by stabilizer states with $T^{\otimes m}\in W$; representation theory of permutation modules; dimensions for $m=6,7,8$; Young and wreath subgroups.

No computation; hand arguments only.

## Progress log

### 2026-09-19, step 1: orbit sums = layer generating polynomials; $V_a$ = span of 6 product powers

**Setup.** For a vector $s$ on $m$ qubits let $\pi(s)=\frac1{m!}\sum_{g\in S_m}gs$ and $G_s(z)=\sum_xs(x)z^{\lvert x\rvert}$ (layer-sum generating polynomial). Then $\pi(s)(w)=[z^w]G_s/\binom mw$, and $G_{\pi(s)}=G_s$. A symmetric vector is determined by its $G$. $G_{T^{\otimes m}}=(1+\omega z)^m$; $G$ is multiplicative under tensor products. Homogenise: the one-qubit state $\alpha\ket0+\beta\ket1$ corresponds to the linear form $L=\alpha z_0+\beta z_1$, and a product state $\phi_1\otimes\cdots\otimes\phi_m$ has $G=\prod_jL_{\phi_j}$ (binary form of degree $m$).

**Averaging principle (Proved, trivial).** $T^{\otimes m}$ lies in the span of the $S_m$-orbits of a set $\mathcal S$ iff $T^{\otimes m}\in\pi(\mathrm{span}\,\mathcal S)$, iff $(1+\omega z)^m\in\mathrm{span}\{G_s:s\in\mathcal S\}$. (If $T=\sum c_jg_js_j$, apply $\pi$; conversely $\pi(u)$ is an average of translates.) So the orbit-sum question (1) is: which binary forms of degree $m$ are layer polynomials of stabilizer states, and what do their orbits cost.

**Lemma 1 (Proved).** Let $\Sigma_6=\{\ket0,\ket1,\ket\pm,\ket{\pm i}\}$ (points $(1,0),(0,1),(1,\pm1),(1,\pm i)$). Round 15's $V_a$ (span of the 18 symmetric stabilizer rays) equals $\mathrm{span}\{p^{\otimes a}:p\in\Sigma_6\}$, and in $G$-language $\mathcal G_a=\mathrm{span}\{L_p^a:p\in\Sigma_6\}$.
*Proof.* $i^{cw}$ is $\ket{0}+i^c\ket1$ to the power $a$; $(-1)^{\binom w2}=\frac{1-i}2i^w+\frac{1+i}2(-i)^w$ (check $w=0,1,2,3$: $1,1,-1,-1$), so all 8 all-weight rays are combinations of $\ket{\pm}^{\otimes a},\ket{\pm i}^{\otimes a}$; even/odd states are $\frac12(\ket+^{\otimes a}\pm\ket-^{\otimes a})$ and $\frac12(\ket{+i}^{\otimes a}\pm\ket{-i}^{\otimes a})$ up to scalars; GHZ-type and $\ket{0^a},\ket{1^a}$ are combinations of $\ket0^{\otimes a},\ket1^{\otimes a}$. Conversely all six powers are among the 18 rays. $\square$

So the mod-4 wall has a one-line geometric meaning: symmetric stabilizer states are the span of $a$-th powers of the **six stabilizer points on $\mathbb P^1$**, and $T^{\otimes m}$ is the $m$-th power of a seventh point $Q=(1,\omega)$.

### 2026-09-19, step 2: Theorem A — exact threshold $m\le6d+5$ by apolarity

**Definition.** A vector $s$ on $m$ qubits has a *symmetric block of codimension $d$* if $s$ is invariant under $S_A$ for some $A\subseteq[m]$, $\lvert A\rvert\ge m-d$. Let $\mathcal U_d$ = span of all stabilizer states with a symmetric block of codimension $\le d$ (all choices of $A$ together).

**Lemma 2 (Proved).** For fixed $A=[m]\setminus\Delta$, $\lvert\Delta\rvert=d$, $\lvert A\rvert=a\ge1$: the span of the $S_A$-invariant stabilizer states is $U_\Delta=(\mathbb C^2)^{\otimes\Delta}\otimes V_a$. More generally for a Young subgroup $\prod_jS_{A_j}$ (plus fixed points $\Delta$) the span is $(\mathbb C^2)^{\otimes\Delta}\otimes\bigotimes_jV_{\lvert A_j\rvert}$.
*Proof.* $\supseteq$: tensor products of stabilizer states on $\Delta$ with symmetric stabilizer states on each $A_j$. $\subseteq$: fix all bits outside $A_j$; the restriction of a stabilizer state to a subcube is a stabilizer state or $0$ and is $S_{A_j}$-invariant, hence in $V_{\lvert A_j\rvert}$; a tensor in $\bigotimes_jX_j$ ($X_j$ = all functions) lies in $\bigotimes_jV_j$ iff it lies in $X_1\otimes\cdots\otimes V_j\otimes\cdots$ for every $j$ (intersection of these is the tensor product of subspaces). $\square$ (Consistent with round 15's computed dimension $\prod\min(a_j+1,6)$.)

**Corollary.** In $G$-language, $\pi(\mathcal U_d)=\pi(U_\Delta)$ corresponds to the space of binary forms
$$P_d^{(m)}=\sum_{p\in\Sigma_6}L_p^{\,m-d}\cdot S_d,$$
$S_d$ = all binary forms of degree $d$ (the layer polynomials of arbitrary vectors on $\Delta$). (All $\Delta$ of the same size are $S_m$-conjugate and $U_\Delta\subseteq U_{\Delta'}$ for $\Delta\subseteq\Delta'$.)

**Theorem A (Proved).** Let $Q\in\mathbb P^1\setminus\Sigma_6$. Then $L_Q^m\in P_d^{(m)}$ iff $m\le6d+5$. In particular
$$T^{\otimes m}\in\mathcal U_d\iff m\le 6d+5,$$
and $\mathrm{cat}_m\in\mathcal U_d\iff m\le6d+5$ or ($m=6d+6$ and $d$ even).

*Proof.* Apolarity (Macaulay duality) for binary forms: a degree-$m$ differential operator $D(\partial_0,\partial_1)$ satisfies $D(\partial)L_q^m=m!\,D(q)$, and $D$ annihilates $L_p^{m-d}S_d$ iff $D$ vanishes to order $\ge d+1$ at $p$. (Change coordinates so $p=(1,0)$: $L_p^{m-d}S_d=\mathrm{span}\{z_0^{m-j}z_1^j:j\le d\}$, killed iff the coefficients of $\partial_0^{m-j}\partial_1^j$, $j\le d$, in $D$ vanish, iff $y_1^{d+1}\mid D$.) Hence the annihilator of $P_d^{(m)}$ in degree $m$ is $N\cdot S_{m-6(d+1)}$ with
$$N(y_0,y_1)=y_0^{d+1}y_1^{d+1}(y_1^4-y_0^4)^{d+1},$$
which vanishes to order $d+1$ at the six points (distinct points: the conditions are coprime). If $m\le6d+5$ the annihilator is $0$, so $P_d^{(m)}$ is everything. If $m\ge6d+6$, take $D=N\cdot y_0^{m-6d-6}$: $D(Q)=N(Q)\ne0$ for $Q=(1,t)$, $t\notin\{0,\pm1,\pm i\}$, so $L_Q^m\notin P_d^{(m)}$. For $T$: $Q=(1,\omega)$. For $\mathrm{cat}_m$: $G\propto L_{(1,\omega)}^m+L_{(1,-\omega)}^m$; we need $D(1,\omega)+D(1,-\omega)=0$ for all $D\in N S_e$, $e=m-6d-6$. If $e\ge1$ take $D=N\cdot(y_1+\omega y_0)\,y_0^{e-1}$ (vanishes at $(1,-\omega)$, not at $(1,\omega)$): fails. If $e=0$: $N(1,\omega)=\omega^{d+1}(\omega^4-1)^{d+1}=(-2\omega)^{d+1}$, $N(1,-\omega)=(-\omega)^{d+1}(-2)^{d+1}=(2\omega)^{d+1}$; the sum vanishes iff $d$ is even. $\square$

*Checks.* $d=0$ is exactly round 15 Theorem 3 ($T^{\otimes m}\in V_m$ iff $m\le5$; $\mathrm{cat}_m$ iff $m\le6$). The count is the one expected: six points, each with $d+1$ free coefficients, against $m+1$ unknowns.

**Reading.** The wall is not "two bits of the weight"; it is "$Q$ is a seventh point and six points of multiplicity $d+1$ interpolate every binary form of degree $\le6(d+1)-1$". A decomposition of $T^{\otimes m}$ into stabilizer states that each have a symmetric block of size $\ge m-d$ (blocks may differ from term to term — this is exactly the orbit-sum freedom, which escapes round 15's Theorem 4) exists iff $d\ge(m-5)/6$.

**Young version (Proved, same proof + Lemma 2).** For $H=\prod_jS_{a_j}$ and terms whose $H$-block $j$ contains a symmetric sub-block of size $\ge a_j-d_j$ (sub-blocks varying with the term): $T^{\otimes m}$ is in their span iff $a_j\le6d_j+5$ for every $j$. (The $H$-average of $\bigotimes_jU_{\Delta_j}$ is $\bigotimes_jP^{(a_j)}_{d_j}$, and a nonzero pure tensor $\bigotimes_jL_Q^{a_j}$ lies in a tensor product of subspaces iff each factor does.)

### 2026-09-19, step 3: Theorem B — $S_m$-closed decompositions cost $2^{(H(1/6)+o(1))m}$, tight

**Theorem B (Proved, modulo a classical theorem cited below).** Let $m\ge6$ and $r=\lfloor m/6\rfloor$. If $T^{\otimes m}=\sum_jc_js_j$ with stabilizer states $s_j$ whose set of rays is closed under $S_m$, then the decomposition has at least $\binom mr$ distinct terms. Hence every $S_m$-closed decomposition has $\ge2^{(H(1/6)-o(1))m}=2^{(0.650-o(1))m}$ terms. The same holds for $\mathrm{cat}_m$ with $r=\lfloor (m-1)/6\rfloor$ (then $m\ge6r+1$, so $e\ge1$ in Theorem A's cat criterion and $\mathrm{cat}_m\notin\mathcal U_{r-1}$).

*Proof.* Suppose every ray orbit has size $<\binom mr$. Let $H_s\le S_m$ be the stabiliser of the ray $s$; then $[A_m:H_s\cap A_m]\le[S_m:H_s]<\binom mr$. By Dixon–Mortimer, *Permutation Groups*, Thm 5.2B (for $1\le r\le m/2$: a subgroup of $A_m$ of index $<\binom mr$ contains $A_{(\Delta)}=\mathrm{Alt}([m]\setminus\Delta)$ for some $\lvert\Delta\rvert<r$, apart from (ii) the imprimitive case of index $\frac12\binom m{m/2}$, excluded here because $\binom mr<\frac12\binom m{m/2}$ for $r\le m/6$, $m\ge12$, and (iii) finitely many exceptions with $m\le9$; for $6\le m\le11$, $r=1$ and we only need that $A_m$ has no proper subgroup of index $<m$, $m\ge5$). So $\mathrm{Alt}(A)$, $A=[m]\setminus\Delta$, $\lvert A\rvert\ge m-r+1\ge5$, fixes the ray $s$; $\mathrm{Alt}(A)$ is perfect, so it fixes the vector; and $\mathrm{Alt}(A)$ is transitive on $k$-subsets of $A$ for all $k$ ($\lvert A\rvert\ge3$), so $s(x)$ depends only on $(x_\Delta,\lvert x_A\rvert)$, i.e. $s$ is $S_A$-invariant. Thus all terms lie in $\mathcal U_{r-1}$, and Theorem A gives $m\le6(r-1)+5=6r-1<m$, contradiction. $\square$

**Construction matching Theorem B (Proved).** Let $d=\lceil(m-5)/6\rceil$. Choose for each $p\in\Sigma_6$ a second point $p'\in\Sigma_6\setminus\{p\}$. Since $L_p,L_{p'}$ are a basis of linear forms, $S_d=\mathrm{span}\{L_p^jL_{p'}^{d-j}\}_{j\le d}$, so by Theorem A
$$(1+\omega z)^m=\sum_{p\in\Sigma_6}\sum_{j=0}^dc_{p,j}\,L_p^{m-d+j}L_{p'}^{d-j},$$
and by the averaging principle
$$T^{\otimes m}=\sum_{p,j}c_{p,j}\,\pi\big(p^{\otimes(m-d+j)}\otimes p'^{\otimes(d-j)}\big),$$
an $S_m$-closed decomposition into **product** stabilizer states with $6\sum_{i=0}^{d}\binom mi\le 6\cdot\frac54\binom md$ terms (for $m\ge 6d$). Exponent $H(1/6)\approx0.650$. So for $S_m$-closed decompositions the optimal exponent is exactly $H(1/6)=\log_26-\frac56\log_25\approx0.650$, far above $0.3963$.

*Side remark (Heuristic/possibly known).* This gives product-stabilizer rank of $T^{\otimes m}$ at most $2^{(0.650+o(1))m}$, better than the trivial $2^m$; it is a Waring-type decomposition of $L_Q^m$ over the finite point set $\Sigma_6$ (a "finite-alphabet Chow rank"). Not relevant to beating QPG.

### 2026-09-19, step 4: the Dicke form of Theorem A — a new sufficient target

Take $p'=p^\perp$ (the other eigenstate of the same Pauli) in the construction of step 3. Then $\pi(p^{\otimes(m-k)}\otimes(p^\perp)^{\otimes k})\propto D^{m}_k$ written in the Pauli basis $\{p,p^\perp\}$. Hence:

**Corollary C (Proved, from Theorem A).** With $d=\lceil(m-5)/6\rceil$,
$$T^{\otimes m}\in\mathrm{span}\{D_k^{(B)}:\ B\in\{X,Y,Z\},\ k\in[0,d]\cup[m-d,m]\},$$
$6(d+1)$ Dicke states (weight-$k$ Dicke state in the eigenbasis of $B$). More generally, choosing a window length $\mu_p$ at each of the six points, $T^{\otimes m}$ is in the span iff $\sum_{p\in\Sigma_6}\mu_p\ge m+1$ (same apolarity proof: the annihilator is $\prod_p\ell_p^{\mu_p}\cdot S_{m-\sum\mu_p}$). Since $D^m_{m-k}\cong D^m_k$ and all Pauli bases are Clifford-equivalent,
$$\chi(T^{\otimes m})\le 6\sum_{k=0}^{d}\chi(D^m_k),\qquad d=\lceil (m-5)/6\rceil .$$

*Hand check at $m=6$ ($d=1$).* $V_6=\{F:F(1)=F(5)\}$ contains $D_0,D_6$ in all three bases; $T^{\otimes6}-2\omega\,D^6_1$ has $F(1)=\omega-2\omega=-\omega=\omega^5=F(5)$, so it lies in $V_6$. Thus $T^{\otimes 6}=v+2\omega\ket{W_6}$, $v\in V_6$. ✓ (Gives $\chi(T^{\otimes6})\le6+\chi(W_6)=9$; true value 6 — the construction is not competitive at small $m$.)

*Hand check at $m=7$.* Two $D_1$-type states are needed ($6+2\ge8$), e.g. $D^7_1$ and $D^7_6$ in the $Z$ basis: $F(w)=\omega^w$ must be matched on $V_7$ (4-periodic on $1..6$ plus endpoints) after subtracting $\alpha\delta_1+\beta\delta_6$: need $F(1)-\alpha=F(5)$, $F(6)-\beta=F(2)$: $\alpha=2\omega$, $\beta=\omega^6-\omega^2=-2i$. ✓

**Reading.** This converts the orbit-sum route into a clean target: *low-weight* Dicke states. Writing $\chi(D^m_{\lfloor\alpha m\rfloor})=2^{(\beta(\alpha)+o(1))m}$ (limsup), **$\beta(1/6)<\log_23/4\approx0.3963$ would beat QPG.** Known: $\beta(\alpha)\le H(\alpha)$ (trivial, $0.650$ at $1/6$), $\beta(\alpha)\le0.4427$ uniformly (`writeup/dicke/main.tex`, spanning-number record $S(13)\le54$). Neither suffices. Conversely (Proved, same inequality): any lower bound $\chi(T^{\otimes m})\ge2^{\tau m}$ transfers to $\max_{k\le m/6+1}\chi(D^m_k)\ge2^{\tau m}/\mathrm{poly}(m)$ — this sharpens the writeup's "T-conjecture implies $\chi(D^n_{n/2})=2^{\Omega(n)}$" from weight $n/2$ to weight $n/6$. By restriction to a subcube, $\chi(D^m_{m/6})\ge\chi(D^{m/3}_{m/6})$, so $\beta(1/6)\ge\beta(1/2)/3$; nothing better is known.

*Heuristic.* The point-window freedom ($\sum\mu_p\ge m+1$) is optimised by equal windows if $\beta$ is increasing on $[0,1/2]$, so $\alpha=1/6$ is the bottleneck. A Dicke construction at $\alpha=1/6$ with exponent $<0.396$ would need to beat the trivial $\binom m{m/6}$ by a factor $2^{0.25m}$; I see no mechanism (symmetric stabilizer states see only $w\bmod4$, useless for a weight *window*).

### 2026-09-19, step 5: $S_m$-invariant stabilizer-spanned $W$ (the span/dependency version)

Schur–Weyl: $(\mathbb C^2)^{\otimes m}\cong\bigoplus_{k\le m/2}(m-2k+1)\,S^{(m-k,k)}$, $f_k=\dim S^{(m-k,k)}=\binom mk-\binom m{k-1}$. The sum of isotypics $k\le K$ is the space of functions of *Johnson degree* $\le K$ ($f(x)=\sum_{\lvert S\rvert\le K}x^Sg_S(\lvert x\rvert)$).

**Lemma 3 (Proved).** (a) If $f$ has Johnson degree $\le K$ then $\prod_{t=1}^{K+1}(1-\tau_t)f=0$ for any $K+1$ disjoint transpositions. (Each $(1-\tau_t)$ kills a monomial $x^S$ unless $S$ meets the pair $\tau_t$ in exactly one point, and then produces $(x_i-x_j)x^{S'}$ with the same degree; induct, $\tau$'s commuting with the earlier factors.) (b) *Galois obstruction:* for a stabilizer state $s$, $\pi(s)$ is never a nonzero multiple of $T^{\otimes m}$: normalising $s$ to values in $\{0\}\cup\mu_4$, $G_s\in\mathbb Z[i][z]$, while $(1+\omega z)^m$ has coefficient ratio $[z^1]/[z^0]=m\omega\notin\mathbb Q(i)$; if $[z^0]G_s=0$ then $G_s\not\propto(1+\omega z)^m$ unless $G_s=0$. Hence for an $S_m$-invariant stabilizer-spanned $W\ni T^{\otimes m}$: $\dim W^{S_m}\ge2$, and for $m\ge6$ (where $W$ cannot sit in the trivial isotypic, round 15) $\dim W\ge2+\min_{1\le k\le m/2}f_k=m+1$. Weak, but unconditional.

**Upper bounds for $m=6..11$ (Proved, Corollary C with windows $\mu_p$).** $W=V_m+\sum_{j=1}^{m-5}\mathbb C[S_m]\big(p_j^{\otimes(m-1)}\otimes p_j^\perp\big)$ for $m-5$ distinct points $p_j\in\Sigma_6$ contains $T^{\otimes m}$ (windows $\mu=2$ at $m-5$ points, $1$ at the others: $\sum\mu=m+1$). Each cyclic module adds the $m$ vectors "$p_j^\perp$ in slot $i$", so
$$\dim W\le 6+m(m-5):\quad 12,\ 20,\ 30,\ 42,\ 56,\ 72\quad(m=6,\dots,11).$$
Rank read-off: $\chi(T^{\otimes m})\le 6+(m-5)\chi(W_m)=6+(m-5)\lceil m/2\rceil$: $9,14,18,\dots$ — never competitive with $6,9,12$.

**Conjecture J.** A stabilizer state of Johnson degree $\le K$ is $S_A$-invariant for some $\lvert A\rvert\ge m-CK$ (I expect $C=1$). Evidence: $p^{\otimes a}\otimes\phi$ ($\phi$ on $b$ qubits): degree $\le b$; $\ket{0^a1^b}+\ket{1^a0^b}$: degree $\min(a,b)$ (indicator of one $b$-set on a slice); $(-1)^{\lvert x_A\rvert\lvert x_B\rvert}$: on the layer $w$ it is $1$ ($w$ odd) or $(-1)^{\lvert x_A\rvert}$ ($w$ even), degree $\min(\lvert A\rvert,\lvert B\rvert)$ — all consistent with $C=1$. **Consequence (conditional).** If $\dim W<\min_{K<k\le m/2}f_k$ then $W$ lies in isotypics $\le K$, so every stabilizer state in $W$ lies in $\mathcal U_{CK}$ and Theorem A forces $m\le6CK+5$. With $C=1$: every $S_m$-invariant stabilizer-spanned $W\ni T^{\otimes m}$ has $\dim W\ge2^{(H(1/6)-o(1))m}$, matching step 3. Any $C\le2.07$ already gives $\dim W\ge3^{m/4}$ asymptotically (need $H(1/(6C))>\log_23/4$), i.e. *invariant-$W$ constructions cannot beat QPG*. (Why not immediate: a stabilizer state in a low-dimensional invariant $W$ can still have a large orbit; the orbit bound of step 3 does not transfer without J.)

**Subgroups.** *Young* $H=\prod S_{a_j}$: $H$-closed decompositions need $\ge\max_j\binom{a_j}{\lfloor a_j/6\rfloor}$ terms (Theorem B per block, Proved via the Young version of Theorem A; orbit under $H$ dominates orbit under each factor, and the alternating subgroups found in different factors commute). Only binding when one block exceeds $\approx0.61m$. *Pure block permutations* $S_b$ acting on $b$ blocks of $k$ qubits (target $(T^{\otimes k})^{\otimes b}$): restricting every block to its first qubit (others fixed to $0$) maps terms to stabilizer states on $b$ qubits with the same block-symmetry and the target to $T^{\otimes b}$, so Theorems A/B hold with $m$ replaced by $b$ (Proved). *Full wreath* $S_k\wr S_b$: Sketch only — an element of the stabiliser projects to a block permutation twisted by base elements, and the line restriction is not preserved; not resolved. Note QPG's $\mathrm{cat}_6^{\otimes b}$ decomposition ($3^b$ product terms from $\{E_6,K_6,\mathrm{GHZ}\}$) *is* $S_6\wr S_b$-closed, so wreath closure is not a barrier by itself. *Small groups* (cyclic, affine, $S_5$ on edges of $K_5$): orbits have size $\le\lvert G\rvert$, polynomial, so closure costs nothing and none of this applies (routes 01/02).

## Verdict (2026-09-19)

1. **Theorem A (Proved, confidence 92%).** Symmetric stabilizer states span the $a$-th powers of the six stabilizer points $\Sigma_6\subset\mathbb P^1$; $T^{\otimes m}$ is the $m$-th power of a seventh point. By apolarity, $T^{\otimes m}$ is a combination of stabilizer states each having *some* symmetric block of size $\ge m-d$ (blocks varying per term — the orbit-sum freedom) **iff $m\le6d+5$**; $\mathrm{cat}_m$ iff $m\le6d+5$ or $m=6d+6$, $d$ even. $d=0$ recovers round 15 exactly. Young version: $a_j\le6d_j+5$ for all blocks.
2. **Theorem B (Proved modulo Dixon–Mortimer Thm 5.2B, confidence 85%).** Every $S_m$-closed decomposition of $T^{\otimes m}$ (or $\mathrm{cat}_m$) has $\ge\binom m{\lfloor m/6\rfloor}=2^{(0.650-o(1))m}$ terms, and an explicit $S_m$-closed decomposition into *product* stabilizer states with $\le6\sum_{i\le d}\binom mi$ terms matches it. So orbit-symmetric decompositions have optimal exponent exactly $H(1/6)\approx0.650$: **cannot beat QPG** (second-best outcome, for this class).
3. **Corollary C (Proved, 92%).** $T^{\otimes m}\in\mathrm{span}$ of $6(d+1)$ Dicke states $D^m_k$ in the $X,Y,Z$ bases, $k\le d$ or $k\ge m-d$, $d=\lceil(m-5)/6\rceil$; hence $\chi(T^{\otimes m})\le6\sum_{k\le d}\chi(D^m_k)$. New sufficient target: $\chi(D^m_{m/6})\le2^{\beta m}$ with $\beta<0.3963$ beats QPG (known: $0.4427$ uniform, $0.650$ trivial). Converse transfer: $T$ lower bounds give weight-$m/6$ Dicke lower bounds.
4. Invariant-$W$ (dependency) version: unconditional only $\dim W\ge m+1$ (Galois lemma); small-$m$ upper bounds $6+m(m-5)$; exponential lower bound $2^{0.65m}$ **conditional on Conjecture J** ($C\le2.07$ suffices to exclude beating QPG).

Confidence that anything here beats the exponent: 0%. Confidence that the barrier for $S_m$-closed decompositions is correct: 85%.

*Small computation that would settle J for small $K$:* enumerate stabilizer states on $m\le8$ qubits of Johnson degree $\le1$ and check each has an $S_{m-1}$-symmetric block.
