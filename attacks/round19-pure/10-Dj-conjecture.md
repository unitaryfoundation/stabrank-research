# Route 10: the conjecture $D_j(T^{\otimes m})=2j$

Round 19, 2026-09-19. Pure math, no computation.

## Plan

1. Restate $D_j$ (round 16 route 07) and the coset criterion.
2. Prove $D_2(T^{\otimes m})\le4$ by an arithmetic classification over $\mathbb Q(\sqrt2)$ generalising round 18 route 11's Lemma 3.2.
3. Try general $j$ (induction / a cleaner invariant).
4. Consequences: Choi-rank-3 maps, $\nu_w(T^{\otimes(w+5)})\ge4$; the $\{6,6,6,6\}$ regime and what $D_j$ says for $\nu_w$.

## Log

### Entry 1 (2026-09-19): the diagonal picture and the one-equation form of $D_j$

Conventions as in round 16 route 07: $\psi=T^{\otimes m}$ with $\ket T=\ket0+\omega\ket1$, $\Pi_{\mathcal G}=2^{-j}\sum_{g\in\mathcal G}g$ for a signed abelian Pauli group $\mathcal G$ of dimension $j$ with $-I\notin\mathcal G$, $\Xi(P)=\langle\psi|P|\psi\rangle/\langle\psi|\psi\rangle$, $F_{\mathcal G}=\sum_{g\in\mathcal G}\Xi(g)$, and
$$D_j(\psi)=\max\{\dim\mathrm{Stab}(\Pi_{\mathcal G}\psi):\dim\mathcal G\le j,\ \Pi_{\mathcal G}\psi\ne0\}.$$

**Lemma 1.1 (one-equation form, Proved).** Let $\mathcal G\subseteq\mathcal H$ be signed abelian groups without $-I$, of dimensions $j\le d$, with $\Pi_{\mathcal G}\psi\neq0$. Then $\mathcal H\subseteq\mathrm{Stab}(\Pi_{\mathcal G}\psi)$ iff $\Pi_{\mathcal H}\psi=\Pi_{\mathcal G}\psi$ iff
$$F_{\mathcal H}=2^{d-j}F_{\mathcal G}.$$
*Proof.* If $\mathcal H$ fixes $\phi=\Pi_{\mathcal G}\psi$ then $\Pi_{\mathcal H}\psi=\Pi_{\mathcal H}\Pi_{\mathcal G}\psi=\Pi_{\mathcal H}\phi=\phi$; the converse is clear. Since $\Pi_{\mathcal H}\le\Pi_{\mathcal G}$ are commuting projections, $\Pi_{\mathcal H}\psi=\Pi_{\mathcal G}\psi$ iff $\lVert\Pi_{\mathcal H}\psi\rVert^2=\lVert\Pi_{\mathcal G}\psi\rVert^2$, and $\lVert\Pi_{\mathcal G}\psi\rVert^2/\lVert\psi\rVert^2=2^{-j}F_{\mathcal G}$. $\square$

So $D_j\le2j$ says: **a single scalar identity $F_{\mathcal H}=2^{d-j}F_{\mathcal G}$ with $\mathcal G\subseteq\mathcal H$ forces $d\le2j$.** (Route 07's coset criterion is the same statement unfolded coset by coset.)

**Lemma 1.2 (Paulis act diagonally on $T^{\otimes m}$, Proved).** Put $u_I=1$, $u_Z(b)=(-1)^b$, $u_X(b)=\omega^{(-1)^b}$, $u_Y(b)=\omega^{-(-1)^b}$ for $b\in\{0,1\}$. For a signed Hermitian Pauli $\varepsilon P_1\otimes\cdots\otimes P_m$,
$$(\varepsilon P)\psi=u_{\varepsilon P}\cdot\psi,\qquad u_{\varepsilon P}(x):=\varepsilon\prod_qu_{P_q}(x_q),$$
a pointwise multiplication by a function with values in the 8th roots of unity.
*Proof.* One qubit: $XT=\omega\ket0+\ket1$, $YT=-i\omega\ket0+i\ket1=\omega^{-1}\ket0+\omega\cdot\omega\ket1$, $ZT=\ket0-\omega\ket1$; divide by the amplitudes $1,\omega$ of $T$. Tensor. $\square$

Hence $\Pi_{\mathcal G}\psi=f_{\mathcal G}\cdot\psi$ with
$$f_{\mathcal G}(x)=2^{-j}\sum_{g\in\mathcal G}u_g(x),$$
an **average of $2^j$ eighth roots of unity** at every $x$. Since $\psi$ has no zero amplitude, Lemma 1.1 becomes $f_{\mathcal H}=f_{\mathcal G}$ pointwise, and $\mathrm{supp}(\Pi_{\mathcal G}\psi)=\mathrm{supp}f_{\mathcal G}$. Also $\Xi(g)=\mathbb E_xu_g(x)$, recovering $\Xi(\text{XY-type, weight }a)=\pm2^{-a/2}$.

**Split of a stabilizer group (standard).** For a signed abelian $\mathcal H$ write $\mathcal H_Z$ for its diagonal ($Z$-type) elements, $C_{\mathcal H}\subseteq\mathbb F_2^m$ for their $z$-vectors ($\dim d_Z$), and $X(\mathcal H)\subseteq\mathbb F_2^m$ for the $x$-vectors of all elements ($\dim d_X$), so $d=d_Z+d_X$. If $\mathcal H=\mathrm{Stab}(\phi)$ then $\mathrm{supp}\,\phi$ spans (affinely) exactly an affine subspace $A$ of codimension $d_Z$, and every $a\in X(\mathcal H)$ lies in the direction space $L$ of $A$.

### Entry 2 (2026-09-19): Conjecture 9 holds for all $Z$-type groups (all $j$)

**Theorem 2.1 (Proved).** Let $\mathcal G$ be a signed $Z$-type group of dimension $j$ (a QPG-type Pauli code), with $z$-code $C\subseteq\mathbb F_2^m$, $\dim C=j$. Then
$$\dim\mathrm{Stab}(\Pi_{\mathcal G}T^{\otimes m})=j+\dim V,\qquad V=\{a\in C:\ (C^\perp)\vert_{\mathrm{supp}\,a}\ \text{is self-orthogonal}\}\subseteq C,$$
so $\dim\mathrm{Stab}\le2j$, with equality iff every $a\in C$ passes the test.

*Proof.* Here $f_{\mathcal G}=1_A$ with $A=\{x:c\cdot x=\epsilon_c\ \forall c\}$ affine of codimension $j$ and direction $L=C^\perp$; so $\phi=\Pi_{\mathcal G}\psi$ is the phase state $1_A(x)\,\omega^{\lvert x\rvert}$, of constant modulus on $A$. Hence $\mathcal H=\mathrm{Stab}(\phi)$ has $\mathcal H_Z=\mathcal G$ ($d_Z=j$), and $X(\mathcal H)\subseteq L$.
Take $k=\varepsilon' X^aZ^b$ with $a\in L$ (and a phase making it Hermitian). For $x\in A$, $(k\phi)(x)=\kappa(-1)^{b\cdot x}\omega^{\lvert x\oplus a\rvert}$ with $\kappa$ a constant, and $\lvert x\oplus a\rvert-\lvert x\rvert=\lvert a\rvert-2\lvert x\wedge a\rvert$. So $k$ fixes $\phi$ iff
$$i^{\lvert x\wedge a\rvert}=c\,(-1)^{b\cdot x}\quad\text{on }A$$
for a constant $c$. Write $x=x_0+y$, $y\in L$, $S=\mathrm{supp}\,a$. Then $\lvert x\wedge a\rvert=\lvert x_0\wedge a\rvert+\lvert y\wedge a\rvert-2\lvert x_0\wedge y\wedge a\rvert$, and the last term is $2\times$(linear in $y$). So the condition is that $y\mapsto i^{\lvert y\vert_S\rvert}$ be $\pm$ a character of $L$ (a suitable $b$ then exists). That forces $\lvert y\vert_S\rvert$ even for all $y\in L$, and, from $\lvert(y+y')\vert_S\rvert=\lvert y\vert_S\rvert+\lvert y'\vert_S\rvert-2\lvert y\wedge y'\wedge a\rvert$, that $\lvert y\wedge y'\wedge a\rvert$ be even for all $y,y'\in L$. Conversely these two conditions make $y\mapsto\lvert y\vert_S\rvert/2\bmod2$ linear. Together they say exactly that the punctured code $L_S:=L\vert_S$ is self-orthogonal in $\mathbb F_2^S$. So $X(\mathcal H)=V_0:=\{a\in L: L\vert_{\mathrm{supp}\,a}\ \text{self-orthogonal}\}$.
Now the key step. In $\mathbb F_2^S$ the dual of the punctured code $(C^\perp)\vert_S$ is the shortened code $C_S=\{c\vert_S:c\in C,\ \mathrm{supp}\,c\subseteq S\}$. If $a\in V_0$ then $L_S\subseteq L_S^\perp=C_S$, and $L_S\ni a\vert_S=\mathbf 1_S$. So $\mathbf 1_S=c\vert_S$ for some $c\in C$ supported in $S$, i.e. $c=a$. Hence $V_0\subseteq C$, $V_0=V$, and $d=j+\dim V\le2j$. $\square$

**Remarks.**
- The proof gives more than the count: **every $x$-vector of a stabilizer of a $Z$-code projection of $T^{\otimes m}$ is itself a check of the code.** Example: $C=\langle1100,0011\rangle$ gives $V=C$ and $\mathrm{cat}_2^{\otimes2}$ (dimension 4). $C=\langle1111\rangle$ gives $V=0$, since $C^\perp$ is the even code and $1100\cdot1010=1$: dimension 1.
- This covers every QPG code state $\hat L$ and route 07's "Pauli-code fuels" with $Z$-type $\mathcal G$, for every $j$.
- It is not an iteration. $\langle Z_1Z_2Z_3Z_4\rangle$ gives dimension 1, and adding $Z_1Z_2$ jumps to 4. **One extra projection can raise the stabilizer dimension by 3.** So no "each projection costs at most 2" induction can prove Conjecture 9; the bound is global (see Entry 4).

### Entry 3 (2026-09-19): the singlet reduction, and $D_2(T^{\otimes m})=4$ (Proved)

The idea: instead of classifying coset sums, **contract two sites of $\Pi_{\mathcal G}T^{\otimes m}$ with a stabilizer bra orthogonal to $T^{\otimes2}$** (round 18 route 05). This costs at most 2 stabilizer dimensions and, for a good pair of sites, it turns a $j$-fold projection of $T^{\otimes m}$ into a Pauli image of a $(j-1)$-fold projection of $T^{\otimes(m-2)}$.

**Facts used.**
- (R05, Lemma 2.1.) The 2-qubit stabilizer bras orthogonal to $T^{\otimes2}$ are $\bra{\Psi^-}$ and $\bra\Gamma$, $\ket\Gamma=\ket{00}-i\ket{11}$, with $\Delta_\Psi=\{II,XX,YY,ZZ\}$ and $\Delta_\Gamma=\{II,ZZ,XY,YX\}$ (their stabilizers mod sign). For a 2-qubit Pauli $P$: $\langle\beta\vert P\vert T^{\otimes2}\rangle=0$ iff $P\in\Delta_\beta$. (Re-checked with Lemma 1.2: for $\Gamma$ the bracket is $u_{P_1}(0)u_{P_2}(0)-u_{P_1}(1)u_{P_2}(1)$, which vanishes exactly for $II,ZZ,XY,YX$.)
- (Contraction count.) If $\phi\ne0$ has $\dim\mathrm{Stab}(\phi)=d$ and $\beta$ is a stabilizer bra on 2 of its qubits with $v=\bra\beta\phi\ne0$, then $\dim\mathrm{Stab}(v)\ge d-2$. *Proof.* $\phi=C(\ket{0^d}\otimes\kappa)$ with $C$ Clifford, so $v$ is the image of $\kappa$ ($m-d$ qubits) under a stabilizer map to $m-2$ qubits. Route 07's Lemma 3 (bipartite canonical form; it works for any bra) gives $\dim\mathrm{Stab}\ge(m-2)-(m-d)$. $\square$
- (Idle sites.) $\mathrm{Stab}(\phi\otimes T)\cong\mathrm{Stab}(\phi)$, so we may append an idle $T$ site at will.

**Notation.** For a site $q$ let $\rho_q:\mathcal G\to\{I,X,Y,Z\}\cong\mathbb F_2^2$ be the letter at $q$ (a homomorphism). For sites $a\ne b$ write $g=g_r\otimes g_{ab}$ with $g_{ab}$ the literal letters. Let $\sigma$ be the automorphism of $\mathbb F_2^2$ that swaps $X\leftrightarrow Y$ and fixes $Z$. Then
$$K_\Psi(a,b)=\ker(\rho_a+\rho_b),\qquad K_\Gamma(a,b)=\ker(\sigma\rho_a+\rho_b)$$
are the elements killed by $\bra{\Psi^-}_{ab}$, resp. $\bra\Gamma_{ab}$. Call $(a,b,\beta)$ a **good pair** if $K_\beta(a,b)$ has codimension exactly 1 in $\mathcal G$.

**Lemma 3.1 (singlet reduction, Proved).** Let $\phi=\Pi_{\mathcal G}T^{\otimes m}\ne0$, $\dim\mathcal G=j$, $d=\dim\mathrm{Stab}(\phi)$, and let $(a,b,\beta)$ be a good pair, $K=K_\beta(a,b)$, $\mathcal G=K\sqcup g_2K$. There is a homomorphism $\kappa:K\to\{\text{signed Paulis on the other }m-2\text{ sites}\}$ with $\bra\beta_{ab}\,k=\kappa(k)\bra\beta_{ab}$, and with $c_2=\langle\beta\vert g_{2,ab}\vert T^{\otimes2}\rangle\ne0$:
$$v:=\bra\beta_{ab}\,\phi=\tfrac12c_2\,g_{2,r}\,\Pi_{\mathcal K}T^{\otimes(m-2)},\qquad \mathcal K=g_{2,r}\,\kappa(K)\,g_{2,r},$$
where $\Pi_{\mathcal K}$ is read as $0$ if $-I\in\mathcal K$. Consequently, **if $v\ne0$ then $d\le2+D_{j-1}(T^{\otimes(m-2)})$.**
*Proof.* $k_{ab}\in\pm\Delta_\beta$ for $k\in K$, so $\bra\beta k_{ab}=\eta_k\bra\beta$ with $\eta_k=\pm1$; put $\kappa(k)=\eta_kk_r$, which is multiplicative because it is defined by an operator identity. In $\phi=2^{-j}\sum_g g\,T^{\otimes m}$ each $g\in K$ contributes $\eta_k\langle\beta\vert T^{\otimes2}\rangle=0$. For $g=g_2k$, commutation of $g_2$ and $k$ on the whole register gives $\bra\beta(g_2k)_{ab}\,T^{\otimes2}\cdot(g_2k)_r=\eta_kc_2\,k_rg_{2,r}$. Summing, $v=2^{-j}c_2\sum_{k\in K}\kappa(k)\,g_{2,r}T^{\otimes(m-2)}$. The operator $2^{-(j-1)}\sum_k\kappa(k)$ is $\Pi_{\kappa(K)}$ (or $0$ if $-I\in\kappa(K)$); move $g_{2,r}$ to the left. $c_2\neq0$ because $g_{2,ab}\notin\Delta_\beta$. Finally $\mathrm{Stab}(v)\cong\mathrm{Stab}(\Pi_{\mathcal K}T^{\otimes(m-2)})$, whose dimension is at most $D_{\dim\mathcal K}\le D_{j-1}$, and the contraction count gives $\dim\mathrm{Stab}(v)\ge d-2$. $\square$

**Lemma 3.2 (good pairs exist when $j=2$, Proved).** Let $\dim\mathcal G=2$. Then after appending an idle site if necessary, either $\mathcal G$ is supported on two sites, or there is a good pair $(a,b,\beta)$ whose killed element $g_1$ (the unique non-identity element of $K$) is not supported inside $\{a,b\}$.
*Proof.* Each $\rho_q$ has rank 0, 1 or 2.
- *Some site $b$ has rank 1.* Take $a$ idle ($\rho_a=0$) and $\beta=\Psi^-$. Then $K=\ker\rho_b=\{I,g_1\}$ with $g_1$ carrying $I$ on both $a$ and $b$, so $g_1$ is not supported in $\{a,b\}$ (it is $\ne\pm I$).
- *All support sites have rank 2.* At such a site the letters of any two independent elements anticommute. Since $\mathcal G$ is abelian, the number of such sites is even, hence $\ge2$; pick two, $a$ and $b$. Now $\rho_a,\rho_b$ are isomorphisms and $M=\rho_a\rho_b^{-1}\in GL_2(\mathbb F_2)\cong S_3$. Then $\mathrm{rank}(\rho_a+\rho_b)=\mathrm{rank}(M+1)$, which is $0,1,2$ for $M$ the identity, an involution, or a 3-cycle, and likewise $\mathrm{rank}(\sigma\rho_a+\rho_b)=\mathrm{rank}(\sigma M+1)$. Since $\sigma$ is an involution (odd), $M$ and $\sigma M$ cannot both be even, so one of them is an involution: a good pair. Its $g_1$ has non-identity letters at every support site (rank 2), so if $g_1$ lived inside $\{a,b\}$ the whole support would be $\{a,b\}$. $\square$

**Theorem 3.3 ($D_2=4$, Proved).** For every $m\ge4$ and every signed abelian $\mathcal G$ of dimension $\le2$ with $\Pi_{\mathcal G}T^{\otimes m}\ne0$,
$$\dim\mathrm{Stab}(\Pi_{\mathcal G}T^{\otimes m})\le4,$$
with equality for $\langle Z_1Z_2,Z_3Z_4\rangle$. So $D_2(T^{\otimes m})=4$: **route 07's Conjecture 9 holds for $j=2$.**
*Proof.* Dimension $\le1$ is route 07's Lemma 7. If $\mathcal G$ is supported on a set $S$ with $\lvert S\rvert=2$, then $\dim\mathrm{Stab}\le\lvert S\rvert=2$. Otherwise take the good pair of Lemma 3.2. Here $K=\{I,g_1\}$ and $\mathcal K=\langle\pm g_{1,r}\rangle$ with $g_{1,r}\ne\pm I$. Since $T^{\otimes(m-2)}$ has trivial stabilizer, $\Pi_{\mathcal K}T^{\otimes(m-2)}\ne0$, so $v\neq0$, and Lemma 3.1 gives $d\le2+D_1=4$. $\square$

Sanity checks.
- $\mathcal G=\langle Z_1Z_2,Z_3Z_4\rangle$. Every site has rank 1. With an idle $a$ and $b=1$ we get $g_1=Z_3Z_4$ and $v\propto\Pi_{Z_3Z_4}T^{\otimes\cdots}$ (dimension 2), so $d\le4$, which is attained.
- $\mathcal G=\langle Z_1Z_2,X_1X_2\rangle$ ($-I\notin\mathcal G$ for suitable signs). Both sites have rank 2 and $M=1$, so $\Psi^-$ kills everything and $\Gamma$ kills $\{I,Z_1Z_2\}$. The support is $\{1,2\}$, so $d\le2$. Correct: this projects onto a Bell state.
- The proof never uses Lemma 10 of route 07 or any coset arithmetic. The only arithmetic input is $D_1=2$, which is itself a 2-line consequence of the same reduction, see Entry 4.

### Entry 4 (2026-09-19): general $j$. Peeling proves $D_j\le2j$ for a large class; the exact remaining obstruction

**$D_1\le2$ in two lines (Proved).** For $\mathcal G=\{I,g\}$, take an idle site $a$ and any site $b$ where $g$ has a letter $P\ne I$. Then $\bra{\Psi^-}_{ab}$ kills exactly $K=\{I\}$, and Lemma 3.1 gives $v=\tfrac12c_2\,g_rT^{\otimes(m-1)}\ne0$, with trivial stabilizer. So $d-2\le0$. This replaces route 07's $\mathbb Q(\sqrt2)$ case analysis (Lemma 7) and route 11's Lemma 3.2 for the *bound*. Their lists of equality cases are still needed only to identify the extremisers.

**Lemma 4.1 (peeling at a rank-1 site, Proved; any $j$).** Suppose some site $b$ carries only one non-identity letter across $\mathcal G$, i.e. $\mathrm{rank}\,\rho_b=1$. Put $K=\ker\rho_b$, of codimension 1. Then
$$\dim\mathrm{Stab}(\Pi_{\mathcal G}T^{\otimes m})\ \le\ 2+\dim\mathrm{Stab}(\Pi_KT^{\otimes m}).$$
*Proof.* Take an idle partner $a$ and $\beta=\Psi^-$. Contracting with $\bra{\Psi^-}_{ab}$ amounts to applying $\bra{ZT}$ at $b$ (up to a scalar). Elements of $K$ carry $II$ on $(a,b)$, so $\eta\equiv1$ and $\kappa(k)=k$ with site $b$ deleted. Each $k\in K$ commutes with $g_2$ and has $I$ at $b$, so it commutes with $g_{2,r}$, and $\mathcal K=K$. Finally $\Pi_KT\ne0$ because $\Pi_K\ge\Pi_{\mathcal G}$ and $\Pi_{\mathcal G}T\ne0$. So $v\ne0$, and Lemma 3.1 applies with $\dim\mathrm{Stab}(\Pi_KT^{\otimes(m-1)})=\dim\mathrm{Stab}(\Pi_KT^{\otimes m})$. $\square$

**Theorem 4.2 (echelon groups, Proved).** Call $\mathcal G$ **echelon** if it has a basis $g_1,\dots,g_j$ and distinct sites $b_1,\dots,b_j$ with $g_i$ non-identity at $b_i$ and $g_k$ equal to $I$ at $b_i$ for all $k>i$. Then $\dim\mathrm{Stab}(\Pi_{\mathcal G}T^{\otimes m})\le2j$.
*Proof.* Site $b_1$ has rank 1 on $\mathcal G$, with kernel $\langle g_2,\dots,g_j\rangle$, which is echelon. Apply Lemma 4.1 $j$ times; the base case is $D_0=0$. $\square$

Every $Z$-type group is echelon (take pivot columns), so this re-proves Theorem 2.1's bound by a completely different route. It also covers every group whose letters at some pivot sites are "one letter or $I$", in any mixture of $X,Y,Z$. Examples: $\langle X_1Z_2Y_3,\ Z_2X_4,\ Y_3Z_5\rangle$ with pivots $1,4,5$, and every group generated by elements with private sites.

**Beyond echelon: good pairs at rank-2 sites.** When every support site has rank 2, only Lemma 3.1 with two support sites is available. Two things can fail.
1. *Existence of a good pair.* Encode site $q$ by the plane $P_q=\mathrm{span}(x_q,z_q)\subseteq\mathcal G^*$ (the $x$- and $z$-bit functionals), with the marked functional $x_q$. Commutation says $\sum_q[P_q]=0$ in $\Lambda^2\mathcal G^*$. A short computation with $\ker(\rho_a+\rho_b)$ and $\ker(\sigma\rho_a+\rho_b)$ gives:
   - equal planes always give a good pair (Lemma 3.2's $S_3$ parity argument);
   - transversal planes ($P_a\cap P_b=0$) never do;
   - planes meeting in a line $\langle w\rangle$ give a good pair iff ($w=x_a\Leftrightarrow w=x_b$).
   
   For $j=3$ a good pair always exists (**Proved**). The zero-sum sets of distinct lines of the Fano plane $PG(2,2)$ are 3 concurrent lines, 4 lines in general position, or all 7. In each case the marking condition fails: for three lines through a point the three pairwise XORs cannot all be 1, and for the quadrilateral there are 6 intersection points but only 4 marks. For $j=4$ it can fail. A regular spread of $PG(3,2)$ (5 pairwise skew lines) sums to $0$ in $\Lambda^2\mathbb F_2^4$; I checked this in the $\mathbb F_4$-model by hand. It is realised by the $[[5,1,3]]$ stabilizer, which has no good pair. There, though, the support has $5\le2j$ sites, so $d\le5$ trivially.
2. *Non-vanishing of $v$.* For $\dim K\ge2$, $\Pi_{\mathcal K}T^{\otimes(m-2)}$ can vanish without $-I\in\mathcal K$. Example: $\mathcal K=\langle ZZ,-XY\rangle$ kills $T^{\otimes2}$, since $\Pi_{ZZ}T^{\otimes2}=\mathrm{cat}_2$ is fixed by $+XY$. By route 11's Cor 3.3, for $\dim\mathcal K=2$ this happens only if $\mathcal K$ is the full signed stabilizer of $\Psi^-$ or $\Gamma$ on some pair, or $-I\in\kappa(K)$. So it is a degenerate configuration in which $K$ lives on 4 sites.

**Status for general $j$.** $D_j\le2j$ is **Proved** for echelon groups (all $j$), for $j\le2$, and for $\lvert\mathrm{supp}\,\mathcal G\rvert\le2j$ (trivially). For $j=3$ the only gap is the degenerate $v=0$ configurations of item 2. The induction $D_j\le2+D_{j-1}$ goes through at any group with a good pair and $v\ne0$. I expect (Heuristic) that a combination of "support $\le2j$" and good pairs covers every $j$, but I have no proof of the combinatorial statement: for $j\ge4$, planes in $\mathcal G^*$ with $\sum[P_q]=0$ and more than $2j$ sites, no two sharing a plane and none forming a good pair, might exist.

### Entry 5 (2026-09-19): $D_3=6$ (Proved), and where the pair method stops

**Theorem 5.1 ($D_3(T^{\otimes m})=6$, Proved).** Let $\dim\mathcal G=3$ with $\Pi_{\mathcal G}T^{\otimes m}\ne0$, and let $d$ be the stabilizer dimension of the projection.
- *Some support site has rank 1.* Lemma 4.1 and Theorem 3.3 give $d\le2+4$.
- *All support sites have rank 2, and $\lvert\mathrm{supp}\rvert\le6$.* Then $d\le\lvert\mathrm{supp}\rvert\le6$.
- *All support sites have rank 2, and $\lvert\mathrm{supp}\rvert\ge7$.* Entry 4 (Fano argument) gives a good pair $(a,b,\beta)$ with $\dim K=2$.
  - If $v\ne0$, Lemma 3.1 gives $d\le2+D_2=6$.
  - If $v=0$, then by Entry 4, item 2, either (ii) every element of $K$ lives on 4 sites $\{a,b,c',e'\}$, or (i') some $k_0\in K\setminus\{I\}$ lives in $\{a,b\}$.
  - (ii) is impossible. Since $j=3$ and each support site has rank 2, $\ker\rho_q$ is 1-dimensional for every support site $q$. A support site outside the 4 exists, and it would need $K\subseteq\ker\rho_q$ with $\dim K=2$.
  - In case (i'), $\ker\rho_q=\langle k_0\rangle$ for **every** support site $q\notin\{a,b\}$, and there are at least 5 of them. Pick three, $c,e,f$. Then $P_c=P_e$ (same kernel), so $(c,e,\beta')$ is a good pair (Lemma 3.2's parity argument), and its kernel $K'$ contains $k_0$. Now $v'=0$ is impossible:
    - (i') for $(c,e)$ needs some $k'\in K'\setminus\{I\}$ living in $\{c,e\}$. Then $k'\in\ker\rho_f=\langle k_0\rangle$, so $k'=k_0$, which is non-identity inside $\{a,b\}$. Contradiction.
    - (ii) for $(c,e)$ is excluded as above.
    
    So $d\le2+D_2=6$.

Equality holds for three disjoint $ZZ$ pairs. $\square$

**Theorem 5.2 (the pair method cannot prove $D_j\le2j$ in general, Proved).** For every $k\ge2$ there is an isotropic $\mathcal G$ with $j=2k$, on $s=(4^k-1)/3$ sites, in which every site has rank 2 and every pair of sites is transversal. Such a $\mathcal G$ has no rank-1 site and no good pair.
*Construction.* Identify $\mathcal G^*=\mathbb F_2^{2k}$ with $\mathbb F_4^k$, and let the sites be the points of $PG(k-1,4)$. Site $\langle v\rangle$ gets the plane $\mathrm{span}_{\mathbb F_2}(v,tv)$, with $\mathbb F_4=\mathbb F_2[t]/(t^2+t+1)$. These planes form the Desarguesian spread, so they are pairwise transversal. Commutation means $\sum_q[P_q]=0$. Summing $v\wedge tv$ over all $v\in\mathbb F_2^{2k}$ counts each spread plane 3 times, i.e. once mod 2. Expanding in coordinates, the coefficient of $e_i\wedge Te_l$ is $\#\{v:v_i=v_l=1\}\in\{2^{2k-1},2^{2k-2}\}$, which is even. So the sum is $0$. $\square$

For $k=2$ this is the $[[5,1,3]]$ code, whose support $5\le2j$ is harmless. For $k=3$ it is a $[[21,15]]$ $\mathbb F_4$-Hamming-type code: $j=6$ on $21>12$ sites, where none of the tools above applies. **So Conjecture 9 at $j\ge6$ needs a new idea, and these quantum Hamming codes are the natural test cases.** Concretely: does $\Pi_{\mathcal G}T^{\otimes21}$ have stabilizer dimension $\le12$, i.e. does the 15-qubit logical state have nullity $\ge9$? (A finite check. Per the rules, not done.) I have no heuristic either way. $j=4,5$ are open for the same reason, with smaller possible obstructions.

### Entry 6 (2026-09-19): relation to round 19 route 09, and what $D_2$ (and $D_3$) actually add

**(a) Route 09's descent already covers arbitrary terms (Proved; observation).** Route 09's Lemma 1.1 only uses three facts about a term $A_i$:
- a nonzero Pauli projection of a vector with stabilizer dimension $s$ still has dimension $\ge s$ (if $g$ anticommutes with part of $\mathrm{Stab}$, keep the commuting half and add $g$);
- a 2-site stabilizer contraction costs $\le2$ (Entry 3);
- the $\langle\mathrm{cat}_2\rvert(T\otimes\cdot)$ gluing costs $\le2$.

So Theorem 1.2 there holds for **decompositions $T^{\otimes n}=\sum_iA_i$ into arbitrary vectors with $\dim\mathrm{Stab}(A_i)\ge s_i$**: the profile is impossible if $s_{(t)}\ge2t-1$ for all $t$. Equivalently, it holds for stabilizer-map images of *arbitrary fuels*, with saving $=n-{}$(qubits of the fuel), or nullity after compressing. Consequences:
- The only use of $D_2\le4$ in round 18 route 11 (Prop 4.1: Choi-rank-3 maps cannot beat QPG) and in round 16 route 07 ($\nu_w(T^{\otimes(w+5)})\ge4$ for all $w$; any fuel with nullity gain 5 needs 4 maps) is **superseded by route 09 Cor 2.2**, even for non-stabilizer-map terms. Both now have two independent proofs.
- The 3-term profile that $D_2\le4$ gives by route 11's projection descent ($s_{(2)}\ge3\Rightarrow s_{(3)}\le4$, for arbitrary terms) is *exactly* route 09's criterion at $k=3$. Nothing new.
- $D_1\le2$ is itself a corollary of route 09 applied to $T^{\otimes n}=\Pi_g T+\Pi_{-g}T$, profile $(1,d)$.

**(b) $D_2\le4$ does not follow from route 09's counting (Proved).** The natural decomposition $T=\Pi_{\mathcal G}T+\Pi_{-g_1}T+\Pi_{g_1}\Pi_{-g_2}T$ has profile $(d,1,2)$, which descent cannot kill for any $d$. Applying the gadget of $g_1$ gives a 2-term identity at $n-2$ with profile $(d-2,0)$, again unkillable by counting. What Lemma 3.1 adds is **structure**: at a good pair the second term's check $g_2$ *passes through* the gadget, so that term becomes $\Pi_{\pm g_2'}T^{\otimes(n-2)}$ with stabilizer dimension $\ge1$, not $\ge0$. Then route 11's Theorem 3.4 closes the argument. So $D_j$ is "descent that remembers which checks survive the contraction". The good-pair condition is precisely the condition that a codimension-1 subgroup of checks commutes through the singlet or $\Gamma$ bra.

**(c) 4-term identities (negative conclusion Proved; the bound itself is a Sketch, by the same case split as the 3-term descent).** With $D_3=6$ now proved, projection descent on a 4-term identity gives $s_{(4)}\le D_3=6$ when $s_{(2)}\ge3$ and $s_{(3)}\ge5$, and allows $\{6,6,6,6\}$. This is the same frontier as route 09's Theorem 3.2 and route 11's "Limit" ($D_j\ge2j$ is sharp). So **no value of $D_j$ can touch the minimal 4-term winners $\{4,5,6,6\}$ and $\{5,5,5,6\}$.** Their descendants $\{3,4,4\}$, $\{3,3,4\}$ and so on are realised, and $D_j=2j$ is exactly the dimension shadow of those realised patterns.

**(d) What is genuinely new here.**
1. A **pointwise nullity theorem for Pauli postselection**: for $\dim\mathcal G\le3$, and for echelon $\mathcal G$ of any dimension (all $Z$-type codes included),
$$\mathrm{null}(\Pi_{\mathcal G}T^{\otimes m})\ \ge\ m-2\dim\mathcal G .$$
For general states one postselection can destroy all nullity (for example $\ket{0^n}+\ket1\ket{+^{n-1}}$ under $Z_1$). For $T^{\otimes m}$, $j$ postselections destroy at most $2j$, and not one step at a time (Entry 2: $1$ then $+3$).
2. A **hand proof of $D_1,D_2,D_3$ with no $\mathbb Q(\sqrt2)$ arithmetic**: only Lemma 2.1 of route 05 and linear algebra over $\mathbb F_2$, including a parity argument in $S_3$ and the Fano plane.
3. An exact structural statement for QPG-type code states (Theorem 2.1): $X(\mathrm{Stab})\subseteq C$, with the self-orthogonality test.
4. A precise obstruction for $j\ge6$ (Theorem 5.2): the quantum $\mathbb F_4$-Hamming codes.

## Verdict

- **Proved: $D_2(T^{\otimes m})=4$ and $D_3(T^{\otimes m})=6$** (Theorems 3.3 and 5.1, confidence 85%). The method is not the planned $\mathbb Q(\sqrt2)$ classification. It is a **singlet reduction** (Lemma 3.1): contract a good pair of sites with $\bra{\Psi^-}$ or $\bra\Gamma$, the only stabilizer bras orthogonal to $T^{\otimes2}$. This turns $\Pi_{\mathcal G}T^{\otimes m}$ into a Pauli image of $\Pi_{\mathcal K}T^{\otimes(m-2)}$ with $\dim\mathcal K=j-1$, at a cost of at most 2 stabilizer dimensions. Good pairs are found by $\mathbb F_2$ linear algebra: an $S_3$ parity argument for $j=2$, and the Fano plane for $j=3$. As a by-product this is a two-line proof of $D_1=2$.
- **Proved for all $j$, restricted classes** (90%):
  - $D_j\le2j$ for every $Z$-type group, i.e. all QPG code states. Theorem 2.1 gives an exact formula: $X(\mathrm{Stab})\subseteq C$, with a self-orthogonality test.
  - The same bound holds for every *echelon* group (Theorem 4.2, by peeling at rank-1 sites).
  - It holds trivially when $\lvert\mathrm{supp}\,\mathcal G\rvert\le2j$.
- **Proved limit of the method:** for $j=2k\ge6$ the quantum $\mathbb F_4$-Hamming codes (Desarguesian spreads, $\sum[P_q]=0$) have no rank-1 site, no good pair, and support $(4^k-1)/3>2j$. **Conjecture 9 is open for $j\ge4$.** The cleanest test case is $\dim\mathrm{Stab}(\Pi_{\mathcal G}T^{\otimes21})\le12$ for the $[[21,15]]$ code. Confidence in the conjecture: still about 70%, with no evidence against it.
- **Relation to route 09 (Proved):** route 09's descent extends verbatim to decompositions into *arbitrary* vectors, since it only needs stabilizer dimensions. So every rate consequence of $D_2\le4$ is already unconditional:
  - no Choi-rank-3 map beats QPG;
  - $\nu_w(T^{\otimes(w+5)})\ge4$;
  - arbitrary fuels are covered too.
  
  $D_2$, $D_3$ add (i) a pointwise nullity theorem for Pauli postselection, $\mathrm{null}\ge m-2j$ ($j\le3$ and echelon groups), and (ii) the structural fact that checks commute through the gadget, which pure pattern counting cannot see (Entry 6(b)).
- **No exponent consequence.** Because $D_j\ge2j$ is sharp, no value of $D_j$ can kill $\{6,6,6,6\}$ or route 09's minimal winners $\{4,5,6,6\}$ and $\{5,5,5,6\}$. Structural descent (tracking which checks pass through the gadget) is the only part of this route that could feed the 4-term problem, e.g. rigidity of $\{4,4,4\}$ identities. Not attempted.
