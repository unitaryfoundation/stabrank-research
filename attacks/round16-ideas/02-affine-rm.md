# Route 02: affine / Reed–Muller / cyclic structure (2026-09-19)

No computation: hand arguments only.

## Plan

1. Coset decomposition along a divisible code $D$: $T^{\otimes N}=\sum_{a}\Pi_{D+a}T^{\otimes N}$; cost per coset, and whether terms can be shared between cosets.
2. Invariant stabilizer states under $AGL(3,2)$ and subgroups on 8 points, Fano / cyclic on 7 points: what functions of $x$ they can see.
3. $\omega^{\lvert x\rvert}$ on $RM(r-2,r)$ and its cosets.

## Progress log

### 2026-09-19, step 1: set-up and dictionary (Proved, standard)

Write $C=L^\perp\subseteq\mathbb F_2^m$, $n=\dim C$, generators $g_1,\dots,g_n$, and $\psi_C=\sum_{x\in C}\omega^{\lvert x\rvert}\ket x$. The code-state exponent is $\log_2\chi(\psi_C)/(2n-m)$ (since $m-2k=2n-m$). Inclusion–exclusion gives, for $x=\sum_jc_jg_j$,
$$\lvert x\rvert\equiv\sum_j\lvert g_j\rvert c_j-2\sum_{j<l}\lvert g_j\wedge g_l\rvert c_jc_l+4\sum_{j<l<k}\lvert g_j\wedge g_l\wedge g_k\rvert c_jc_lc_k\pmod 8,$$
so $\psi_C$ is $\prod_j T^{\lvert g_j\rvert}\prod_{j<l}\mathrm{CS}^{-\lvert g_jg_l\rvert}\prod\mathrm{CCZ}^{\lvert g_jg_lg_k\rvert}\ket{+}^{n}$ (overlap counts mod 8, mod 4, mod 2). The $\mathbb Z_8$-valued ANF of a function on $\mathbb F_2^n$ is unique (Moebius inversion over $\mathbb Z$).

**Lemma 1 (Proved).** If $\omega^{\lvert x\rvert}$ restricted to an affine subspace $v+H$ ($H$ linear, $\dim H=h$) is proportional to a stabilizer function, then $H$ is even and self-orthogonal, hence $h\le m/2$.

*Proof.* A full-support stabilizer function on $\mathbb F_2^h$ is $\kappa\,i^{\sum a_jc_j}(-1)^{q(c)}=\kappa\,\omega^{2\sum a_jc_j+4q(c)}$, whose $\mathbb Z_8$-ANF has singleton coefficients even, pair coefficients in $\{0,4\}$, and nothing of degree $\ge3$. Put $g_0=v$ with $c_0=1$ fixed. The coefficient of $c_j$ is $\lvert g_j\rvert-2\lvert v\wedge g_j\rvert$, so $\lvert g_j\rvert$ is even. The coefficient of $c_jc_l$ is $-2\lvert g_jg_l\rvert+4\lvert vg_jg_l\rvert$, which must be $\equiv0\pmod4$, so $\lvert g_j\wedge g_l\rvert$ is even. So $H\subseteq H^\perp$. $\square$

Consistency check: a stabilizer $\psi_C$ with $2n>m$ would give exponent $0$. Lemma 1 rules this out.

### 2026-09-19, step 2: rank-2 code states are useless

**Theorem 2 (Proved).** If $\chi(\psi_C)\le2$ then $2\dim C-m\le2$. So a rank-2 code state has rate at least $\log_22/2=1/2$. In particular, no code state reaches the target "rank 2 at $2n-m=4$", which would have exponent $1/4$.

*Proof.* Write $\psi_C=s_1+s_2$. Restricting to the support $C$ is a restriction to an affine subspace, so we may assume $\mathrm{supp}\,s_i\subseteq C$. There are three cases.
(i) $s_2$ has support $A_2\subsetneq C$. Then $A_2$ lies in an affine hyperplane $K$ of $C$, and on the complementary coset $C\setminus K$ (dimension $n-1$) we have $\psi_C=s_1$, which is stabilizer. Lemma 1 gives $n-1\le m/2$.
(ii) The same with $s_1$ in place of $s_2$.
(iii) Both $s_i$ have full support $C$. Then $s_2/s_1=\kappa u(x)$ with $u(x)\in\mu_4$, and $\lvert\psi_C/s_1\rvert=\lvert1+\kappa u\rvert$ must be constant on $C$. Two points of the unit circle are at the same distance from $-1$ only if they are $z,\bar z$, and here $\bar z/z\in\mu_4$ forces $z=e^{i\theta}$ with $\theta\in\tfrac\pi4\mathbb Z$. If $\kappa u$ is constant, $\psi_C$ is stabilizer and $n\le m/2$.
 - (iii-a) $\theta\in\{\pi/4,3\pi/4\}$: $u=u_0\,i^{\pm b}$ with $b$ Boolean, and $i^{b}$ is a stabilizer function iff $b$ is affine. On the affine hyperplane $\{b=0\}$ we have $\psi_C\propto s_1$, and Lemma 1 gives $n-1\le m/2$.
 - (iii-b) $\theta=\pi/2$ (the only case that needs work; this is how $\mathrm{cat}_4$ gets rank 2): $\kappa u=\pm i(-1)^{b}$ with $b$ a Boolean quadratic, so $\psi_C\propto s_1\,i^{\pm b}$. Write $b=\sum_tm_t\bmod2$ with monomials $m_t$ of degree $\le2$, and let $\Gamma$ be the graph of its quadratic monomials. Over $\mathbb Z_8$, $2\tilde b\equiv2\sum_tm_t-4\sum_{t<t'}m_tm_{t'}$. Now compare the $\mathbb Z_8$-ANF with that of $\lvert x\rvert$ (step 1), using the fact that $s_1$ only contributes $2\ell+4q$:
   * the pair coefficients give $\lvert g_j\wedge g_l\rvert\equiv\Gamma_{jl}\pmod2$, so the Gram matrix of $C$ is the adjacency matrix $A_\Gamma$, which is alternating because $C$ is even;
   * $\lvert x\rvert$ has no ANF terms of degree 4, so every 4-set carries an even number of perfect matchings of $\Gamma$, i.e. every principal $4\times4$ Pfaffian of $A_\Gamma$ vanishes. For alternating matrices, rank $\ge4$ gives a nonzero principal Pfaffian of size equal to the rank, and Pfaffian expansion then goes down to a nonzero principal $4\times4$ one. So $\mathrm{rank}\,A_\Gamma\le2$.

   Hence $R=C\cap C^\perp$ has $\dim R\ge n-2$. Since $C\subseteq R^\perp$, $n\le m-\dim R\le m-n+2$, that is, $2n-m\le2$. $\square$

(Check: $C=E_4$ has Gram rank 2, $n=3$, $2n-m=2$, and $\chi(\mathrm{cat}_4)=2$. The bound is sharp.)

Remark. The same "kill a term by passing to a complementary hyperplane" argument works for any number of terms that do *not* have full support. The obstacle for $r\ge3$ is the full-support terms, where the modulus trick of (iii) no longer closes. This is the place where a general lower bound for code-state exponents would have to work; see route 10.

*Transparency note.* While editing this file I once ran `python3` by accident, with empty input and no output. Nothing was computed. All content here is by hand.

### 2026-09-19, step 3: the degree-8 wall for 2-transitive groups (affine, projective, Frobenius)

Coordinates are indexed by 8 points. The groups in question are $AGL(3,2)$ (3-transitive), $AGL(1,8)$ (order 56) and $A\Gamma L(1,8)$ (order 168), both 3-homogeneous, $PSL(2,7)$ and $PGL(2,7)$ on $\mathbb P^1(\mathbb F_7)$, and $A_8,S_8$. This is the complete list of 2-transitive groups of degree 8, and all of them are 3-homogeneous.

**Theorem 3 (Proved).** Let $G$ be 2-transitive and 3-homogeneous on 8 points (so any of the groups above). Every $G$-invariant stabilizer state $F$ is constant on $\{x:\lvert x\rvert\in\{1,5\}\}$ and constant on $\{x:\lvert x\rvert\in\{2,6\}\}$. Consequently neither $T^{\otimes8}$ ($\omega$ vs $\omega^5=-\omega$) nor $\mathrm{cat}_8$ ($i$ vs $-i$) is a linear combination of $G$-invariant stabilizer states. So *no termwise-invariant decomposition under an affine, Frobenius or projective 2-transitive group exists on 8 qubits*: the mod-4 wall of round 15 persists.

*Proof.* "Invariant" means strictly invariant, $F\circ g=F$. Terms that are only ray-invariant, $F\circ g=\lambda(g)F$ with $\lambda\ne1$ a linear character, can be deleted from any decomposition of a strictly invariant target: averaging over $G$ fixes the target and every strict term, and sends every twisted term to 0. So the rank in the "ray-invariant" model equals the rank in the strict model. This matters for $AGL(1,8)$, which has a $C_7$ character; for the other groups it follows from $\ker\lambda$ still being in the list.

Weights 1 and 5. $G$ is transitive on points and on 5-sets (the complements of 3-sets). An invariant affine support that meets weight 1 or weight 5 contains all such vectors, hence contains their affine span, which is the odd-weight coset $O$ (differences $e_p+e_q$). The restriction of a stabilizer state to $O$ is a stabilizer state, and it is invariant.
- Fix a point $0$ and use the other 7 bits as free coordinates on $O$ (with $x_0=1+\sum_{j\ne0}x_j$). Write $F\vert_O=\kappa\,i^{\sum c_jx_j}(-1)^{\sum d_{jl}x_jx_l}$; this representation is unique.
- $G_0$ permutes the free coordinates and fixes $e_0$, so uniqueness makes $c_j$ constant ($G_0$ is transitive on 7 points) and $d$ a $G_0$-invariant graph on 7 points.
- $F(e_0)=\kappa$ and $F(e_p)=\kappa i^{c}$, so invariance gives $c=0$. A 5-set $S\ni0$ has $F(S)=\kappa(-1)^{e_d(S\setminus0)}$.
- If $G_0$ is 2-homogeneous on the 7 points ($AGL(3,2)$: $GL(3,2)$; $A\Gamma L(1,8)$ and $PSL(2,7)$: $7{:}3$; $PGL(2,7)$: $AGL(1,7)$), then $d\in\{\emptyset,K_7\}$ and $e_d$ of a 4-set is $0$ or $6$, both even.
- For $AGL(1,8)$, $G_0=C_7$ and $d=d_1D_1+d_2D_2+d_3D_3$, where $D_k$ is the distance-$k$ graph of the heptagon (each a 7-cycle). For a 4-set $R$ with complementary 3-set $R^c$, $e_k(R)=7-6+e_k(R^c)=1+e_k(R^c)$. Invariance forces $\sum_kd_k(1+e_k(R^c))$ to be constant mod 2 over all 3-sets. The five rotation classes of 3-sets (gap patterns $115,124,142,133,223$) have distance profiles $(e_1,e_2,e_3)=(2,1,0),(1,1,1),(1,1,1),(1,0,2),(0,2,1)$, so $1+e\equiv(1,0,1),(0,0,0),(0,0,0),(0,1,1),(1,1,0)$. Hence $d\perp(1,0,1),(0,1,1),(1,1,0)$, so $d\in\{0,(1,1,1)\}$, and in both cases the parity is even.

So $F(\text{wt }5)=\kappa=F(\text{wt }1)$.

Weights 2 and 6. The affine span of the weight-2 vectors, or of the weight-6 vectors, is $E$. Use the same coordinates on $E$ ($x_0=\sum_{j\ne0}x_j$) and $F\vert_E=\kappa\,i^{c\,w'}(-1)^{\sum d_{jl}x_jx_l}$, with $w'$ the weight off the point $0$.
- $F(e_0+e_p)=\kappa i^c$ and $F(e_p+e_q)=\kappa(-1)^{c}(-1)^{d_{pq}}$. Transitivity on 2-sets makes $d_{pq}$ constant (this handles $AGL(1,8)$ too), say $d_{pq}=d$, with $i^c=(-1)^{c+d}$.
- A 6-set containing $0$ has $w'=5$ and $F=\kappa i^{5c}(-1)^{10d}=\kappa i^{c}$, the weight-2 value. $\square$

Remark (sharp form for $AGL(3,2)$). Invariant affine subspaces are the Reed–Muller chain $0\subset\langle1\rangle\subset RM(1,3)\subset E\subset\mathbb F_2^8$, and on $\mathbb F_2^8/RM(1,3)$ the only fixed coset is $RM(1,3)$ itself: the 8 odd cosets are $e_p+RM(1,3)$ and the 7 other even cosets are indexed by directions, and $GL(3,2)$ permutes both sets transitively. The derivative argument on $E$ and $O$ uses invariant symmetric bilinear forms $E\times E\to\mathbb F_2$, which are only $0$ and the dot product, since $E/RM(1,3)\cong V\not\cong V^*\cong RM(1,3)/\langle1\rangle$. Together these give **exactly 19** $AGL(3,2)$-invariant stabilizer rays: the 18 symmetric ones plus the uniform state $R_8$ on $RM(1,3)$. On $RM(1,3)$ a quadratic phase that is constant on the 14 weight-4 words is constant, because on the slice $a_0=0$ it would be a Boolean quadratic of weight $\le1$ in 3 variables. The span has dimension 7: $V_8$ plus $R_8$. (Sketch for the "exactly"; Theorem 3 does not need it.)

Where the wall could break on 8 points: only for transitive groups that are *not* 2-transitive, e.g. the translation group $\mathbb F_2^3$, $\mathbb Z_8$, $D_8$, or $\mathbb F_2^3\rtimes H$ with $H\le GL(3,2)$ not transitive on $\mathbb F_2^3\setminus0$ ($H\in\{1,C_2,C_3,C_4,S_3,D_8,S_4\}$).

### 2026-09-19, step 4: the 2-versus-6 wall holds for every 2-homogeneous group

**Lemma 4 (Proved, no group needed).** Let $F$ be a stabilizer state whose support contains $E$ (the even-weight code), and suppose $F$ is constant on the weight-2 vectors. Then $F$ takes the same constant value on every weight-6 vector.

*Proof.* Take coordinates $x_j$, $j\ne0$, on $E$, with $x_0=\sum_{j\ne0}x_j$, and write $F\vert_E=\kappa\,i^{\sum c_jx_j}(-1)^{\sum d_{jl}x_jx_l}$ (unique). Then $F(e_0+e_p)=\kappa i^{c_p}$, so all $c_p=c$. Next $F(e_p+e_q)=\kappa(-1)^{c}(-1)^{d_{pq}}$, so all $d_{pq}=d$ with $i^c=(-1)^{c+d}$. A 6-set containing $0$ has $w'=5$ and value $\kappa i^{5c}(-1)^{10d}=\kappa i^c$. A 6-set avoiding $0$ has value $\kappa i^{6c}(-1)^{15d}=\kappa(-1)^{c+d}=\kappa i^c$. $\square$

**Theorem 5 (Proved).** Let $G\le S_m$ be 2-homogeneous, and suppose some 6-set $S$ has the property that its orbit $\Omega=GS$ satisfies $D_\Omega:=\mathrm{span}\{S'+S'':S',S''\in\Omega\}=E$. Then no linear combination of $G$-invariant stabilizer states equals $\mathrm{cat}_m$ or $T^{\otimes m}$. In particular neither has a termwise $G$-invariant stabilizer decomposition.

*Proof.* Let $F$ be a $G$-invariant stabilizer state and $y$ a weight-2 vector.
- If $\mathrm{supp}\,F$ contains a weight-2 vector, it contains all of them (2-homogeneity), hence $E$. Then Lemma 4 gives $F(S)=F(y)$.
- Otherwise $S\notin\mathrm{supp}\,F$: an invariant affine support containing $S$ contains $S+D_\Omega=S+E=E\ni y$.

Either way $F(S)=F(y)$. But $\mathrm{cat}_m$ has $i$ at $y$ and $-i$ at $S$. For $T^{\otimes m}$, restrict any invariant decomposition to $E$: restriction preserves invariance and stabilizerness, and $\Pi_ET^{\otimes m}=\mathrm{cat}_m$. $\square$

When the hypothesis holds (all Proved):
- **Degree 7 and 8**: 6-sets are complements of 1- or 2-sets, so there are two members differing by a swap, and $D=E$. This recovers Theorem 3 for cat without needing 3-homogeneity.
- **Degree 9, any 2-homogeneous $G$** ($AGL(2,3)$, $A\Gamma L(1,9)$, $PSL(2,8)$, $P\Gamma L(2,8)$, ...). 6-sets are complements of 3-sets, and a 3-set orbit is a $2$-$(9,3,\lambda)$ design. If $\lambda\ge2$, two blocks share a pair, their sum has weight 2, and $D=E$. If $\lambda=1$ it is $STS(9)=AG(2,3)$. There the 4 lines through $p$ sum to $1+e_p$ and a parallel class sums to $1$, so the lines span $\mathbb F_2^9$, their pairwise sums span $E$, and $D=E$.
- **$AGL(r,2)$ for all $r\ge3$** (Proved, elementary). For $r=3$ see degree 8. For $r\ge4$ take a linear hyperplane $\ker\varphi$ (with $2^{r-1}\ge5$ points), $u\in\ker\varphi\setminus0$, and the transvection $g(y)=y+\varphi(y)u$. Let $S$ be 5 points of $\ker\varphi$ together with one point $a$ with $\varphi(a)=1$. Then $gS=S-a+(a+u)$, so (H) holds and $D=E$. (The Reed–Muller chain explains the exceptions: a zero-syndrome 6-set, $\sum_{p\in S}p=0$, always has an even number of points off any linear hyperplane. Such sets lie in $RM(r-2,r)$, where the invariant support $RM(r-2,r)$ does separate them from weight 2. The wall is enforced by the other 6-sets.)

**Consequence.** Termwise-symmetric decompositions need a group that is **not 2-homogeneous** on the qubits: rank $\ge3$ in the strong sense, i.e. several orbitals on unordered pairs. The invariant graph $d_{pq}$ is the only extra information a stabilizer term can carry, and Lemma 4 shows that it must be non-constant. The $AGL(4,2)$ case is instructive. Its invariant supports include $RM(2,4)$, whose weight-6 words (the 448 zero-sum 6-sets, the rank-4 Arf-0 quadrics) *are* separated from weight 2. The wall still bites through the non-zero-sum 6-sets. So "large divisible codes as supports" (idea (c)) cannot rescue a 2-homogeneous symmetry by themselves.

### 2026-09-19, step 5: idea (a), cosets of a divisible code, computed for $T^{\otimes8}$ and $D=RM(1,3)$

Coordinates: $x=e+y$ with $y\in RM(1,3)$, $y_q=a_0+a\cdot q$ ($q\in\mathbb F_2^3$). The coset of $x$ is determined by its parity and its syndrome $\sigma(x)=\sum_qx_qq$. The 16 cosets are: $RM(1,3)$; 7 even cosets $e_p+e_{p'}+RM(1,3)$, indexed by direction $\delta=p+p'\ne0$; and 8 odd cosets $e_p+RM(1,3)$. By hand:
- **Code coset.** Weights $0,4,8$ give amplitudes $1,-1,1$, so $f=-1+2[a=0]=(-1)^{\mathrm{OR}(a)}$, which is cubic. Rank exactly 2: $-R_8+2(\ket{0^8}+\ket{1^8})$.
- **Even coset, direction $\delta$** (take $\delta=e_3$). Here $\lvert x\rvert=\lvert y\rvert+2-2(y_p+y_{p'})$ and $y_{p'}=y_p+a_3$. On the half $a_3=1$ we have $\lvert x\rvert=4$, amplitude $-1$. On the half $a_3=0$: at $a=0$, $\lvert x\rvert=2,6$ for $a_0=0,1$; at $a\ne0$, $\lvert x\rvert=2$ if $y_p=1$ and $6$ if $y_p=0$. So the amplitude there is $i(-1)^{y_p+\mathrm{OR}(a_1,a_2)}$, with $\mathrm{OR}(a_1,a_2)=a_1+a_2+a_1a_2$ quadratic. Each half is a stabilizer state, but the whole coset is not. The $i$-parity forces the $\mathbb Z_4$-linear part to be odd only on $a_3$. Then the $\pm1$ part $q'$ would have to satisfy $q'\vert_{a_3=0}\supseteq a_1a_2$ and $q'\vert_{a_3=1}=$ const, but for quadratic $q'$ the difference $D_{e_3}q'$ is affine. **Rank exactly 2.** (An earlier version of this line said rank 1; that was an error, a forgotten $\mathrm{OR}$ at $a\ne0$, corrected before use.)
- **Odd coset $e_p+RM(1,3)$.** Weights: $1$ ($y=0$), $7$ ($y=1$), $3$ ($y_p=1$, $a\ne0$), $5$ ($y_p=0$, $a\ne0$). Amplitude $\omega\,(-i)^{a_0}(-1)^{\mathrm{OR}(a)}$ (translate so $p=0$, then $y_p=a_0$). Checks: $(a_0,a)=(0,0)$ gives $\omega$; $(1,0)$ gives $-i\omega=\omega^7$; $(1,\ne0)$ gives $i\omega=\omega^3$; $(0,\ne0)$ gives $-\omega=\omega^5$. **Rank exactly 2.**

Naive total: $2+7\cdot2+8\cdot2=32$, against the known $12$. For $\mathrm{cat}_8$ (the even part), $2+14=16$ against the known $\chi=6$. So the coset split is far from optimal, and all the gain in known decompositions comes from terms whose support is a union of many cosets ($E$, $\mathbb F_2^8$, or $\langle1\rangle$).

**Proposition 6 (Proved; general form of idea (a)).** Let $D\subseteq C$ be even, self-orthogonal and triorthogonal (all $\lvert d\wedge d'\wedge d''\rvert$ even). Then $\omega^{\lvert x\rvert}$ is a stabilizer function on every coset $v+D\subseteq C$: in the coset expansion of step 1, all surviving non-Clifford coefficients vanish. Explicitly $\phi_v=\omega^{\lvert v\rvert}X^v(S^\dagger)^{\otimes\mathrm{supp}\,v}\phi_0$. Hence $\chi(\psi_C)\le\lvert C/D\rvert=2^{k}$ with $k=\dim C-\dim D\ge\dim C-m/2$, so $2\dim C-m\le2k$ and the rate is $\ge\tfrac12$ **without sharing**. Every sub-$\tfrac12$ exponent (QPG included: $\mathrm{cat}_6$ has 4 cosets of $D=\langle110000,001100,000011\rangle$ in $E_6$, and $\chi=3$) comes from sharing. The saving factor needed to beat QPG is $2^k/3^{k/2}=(2/\sqrt3)^k$, at least $1.155^k$. Idea (a) is therefore not a mechanism in itself; it only restates the problem as "compress $2^k$ Clifford-related stabilizer states $\phi_v$ into fewer".

### 2026-09-19, step 6: a ladder of code-state lower bounds, $f(t)$

Define $f(t)=\min\chi\big(\omega^{\lvert x\rvert}\vert_{v+H}\big)$ over all affine subspaces $v+H\subseteq\mathbb F_2^m$ (any $m$) with $t(H):=2\dim H-m\ge t$. Code states $\psi_C$ are the case $v=0$, and restricting to an affine hyperplane lowers $t$ by 2. Beating QPG with a code state at level $t$ needs $f(t)<3^{t/4}$.

**Theorem 2' (Proved).** Lemma 1 and Theorem 2 hold verbatim for cosets $v+H$. In the coset expansion, the pair coefficient is $-2\lvert g_jg_l\rvert+4\lvert vg_jg_l\rvert\equiv2\lvert g_jg_l\rvert\pmod4$, and the degree-4 coefficient is $-8(\cdot)+16(\cdot)\equiv0$, so the Gram/Pfaffian argument is unchanged. Hence
$$f(1)\ge2,\qquad f(3)\ge3,\qquad f(4)\le3\ (\mathrm{cat}_6),\qquad f(5)\le6\ (\mathrm{cat}_7,\ T^{\otimes5}).$$

**Reduction for rank 3 (Proved).** If $\omega^{\lvert x\rvert}\vert_{v+H}=s_1+s_2+s_3$ and some $s_k$ lacks full support, pass to the complementary affine hyperplane. There the rank is $\le2$ with $t-2$ in place of $t$, so Theorem 2' gives $t\le4$.
So **"rank-3 code states never beat QPG" ($f(5)\ge4$) is equivalent to excluding decompositions into three full-support quadratic phases on $v+H$ with $2\dim H-m\ge5$**. On every affine hyperplane these three restrictions must stay pairwise non-proportional, and $\lvert1+r_2+r_3\rvert$ must be constant with $r_k=s_k/s_1\in\kappa_k\mu_4$.
- Status: **Conjecture** ($f(5)\ge4$). I could not close the three-full-support case by hand. The modulus trick of Theorem 2(iii) gives only finitely many configurations of $(\kappa_2,\kappa_3)$ and of the joint value set of $(L_2,L_3)\in\mathbb Z_4^2$, each of which would then need an ANF/Gram argument like (iii-b).

Why this matters: a proof of $f(5)\ge4$, together with the easy $f(t)\ge f(t-2)$, would show that **$\mathrm{cat}_6$ is optimal among all rank-$\le3$ code states and cosets**. That is exactly QPG's node: rank 3 at $t=4$.

### 2026-09-19, step 7: degree 10 and a usable form of the hypothesis of Theorem 5

A convenient sufficient condition is **(H)**: two 6-sets in one $G$-orbit meet in 5 points. Their sum is a weight-2 vector in $D_\Omega$, and 2-homogeneity gives $D_\Omega=E$.

**Degree 10 (Proved).** Every 2-transitive group of degree 10 contains $PSL(2,9)$ in its action on $\mathbb P^1(\mathbb F_9)$. The list is $A_6\cong PSL(2,9)$, $S_6$, $PGL(2,9)$, $M_{10}$, $P\Gamma L(2,9)$, $A_{10}$, $S_{10}$; 2-homogeneity in even degree forces 2-transitivity. Take a 3-set $T$. Since $\lvert PSL(2,9)\rvert=360$ and there are 120 3-sets, $PSL(2,9)_T\ne1$. A nontrivial element of $PSL(2,9)$ fixes at most 2 points, so some $g\in G_T$ moves some $b\notin T$. With $B=T\cup\{b\}$, the 4-sets $B$ and $gB$ meet in $T$, so their complements (6-sets in one orbit) meet in 5 points, and (H) holds. **Hence $\mathrm{cat}_{10}$ and $T^{\otimes10}$ have no termwise-invariant decomposition under any 2-homogeneous group of degree 10.** Only rank $\ge3$ groups remain there, such as $S_5$ on the edges of $K_5$ (route 01) or $S_5\times S_5$-type Young groups (round 15).

**Summary of Theorems 3 and 5, and step 7.** Termwise $G$-invariant stabilizer decompositions of $\mathrm{cat}_m$ and $T^{\otimes m}$ are impossible (the target is not even in the span) for:
- every 2-homogeneous $G$ of degree $7,8,9,10$ (covering all Frobenius, affine and projective 2-transitive groups there, e.g. $7{:}3$, $AGL(1,8)$, $AGL(3,2)$, $PSL(2,7)$, $AGL(2,3)$, $PSL(2,8)$, $PSL(2,9)$, $M_{10}$);
- $AGL(r,2)$ for every $r\ge3$.

The mechanism is Lemma 4: once a stabilizer term is constant on weight-2 vectors it cannot tell weight 2 from weight 6, and a large divisible support (for example $RM(r-2,r)$) only separates the zero-syndrome 6-sets. Transitive groups with $\ge2$ orbitals on unordered pairs are the only remaining symmetric models.

## What small computation would settle the open points (not done, per the rules)

1. $f(5)\ge4$: search for three full-support quadratic phases summing to $\omega^{\lvert x\rvert}$ on cosets with $2h-m=5$, for small $m$ ($h=(m+5)/2$, $m\le9$).
2. $\chi(\psi_{RM(2,4)})\le5$? This is the natural divisible-code candidate at $t=6$ ($n=11$, $m=16$). Its amplitude is $i^{-W_f(0)/4}$ on quadratic Boolean functions $f$ of 4 variables: $1,-1,\mp i$ by rank/Arf type. I expect $\ge6$ (Heuristic: it is a CS+CCZ state with many odd pair and triple overlaps), but have no hand proof.
3. Termwise-invariant ranks for the only remaining symmetric models: rank-$\ge3$ transitive groups, for example $S_3\wr S_2$ on the $3\times3$ grid for $\mathrm{cat}_9$ (needs $\le6$), and $\mathbb F_2^3\rtimes H$ with $H\le GL(3,2)$ intransitive on directions for $T^{\otimes8}$ (needs $\le8$).

## Verdict

No construction beating $0.3963$ was found. Proved obstructions:

- **Theorem 5 plus steps 3 and 7 (Proved, confidence 90%).** No termwise-invariant stabilizer decomposition of $\mathrm{cat}_m$ or $T^{\otimes m}$ exists (the target is not in the span) under any 2-homogeneous group of degree 7–10 (all affine, Frobenius and projective 2-transitive groups there: $7{:}3$, $AGL(1,8)$, $A\Gamma L(1,8)$, $AGL(3,2)$, $PSL(2,7)$, $AGL(2,3)$, $PSL(2,8)$, $PSL(2,9)$, $M_{10}$, ...), nor under $AGL(r,2)$ for any $r$. The key is Lemma 4: a stabilizer term that is constant on weight 2 is automatically equal on weight 6. Divisible supports ($RM(r-2,r)$) separate only zero-syndrome 6-sets. **So route (b) is alive only for groups with $\ge2$ orbitals on pairs.** For $AGL(3,2)$ there are exactly 19 invariant rays (Sketch).
- **Theorem 2 / 2' (Proved, confidence 90%).** A rank-2 code or coset state has $2\dim C-m\le2$. So $f(3)\ge3$, and the bound is sharp ($\mathrm{cat}_4$). The proof uses a Gram/Pfaffian argument: the Gram matrix of $C$ is forced to have rank $\le2$.
- **Rank-3 reduction (Proved).** If QPG could be beaten by a rank-3 code state ($f(5)\le3$), all three terms would have to have full support. $f(5)\ge4$ ("$\mathrm{cat}_6$ is optimal among rank-3 code states") is a **Conjecture**.
- **Idea (a) (Proved).** Coset pieces of a triorthogonal self-orthogonal $D$ are stabilizer states, which gives rate $\ge1/2$ without sharing. For $T^{\otimes8}$ over $RM(1,3)$ the pieces have ranks $2,2,2$ (total 32). Idea (a) is not a mechanism by itself.

Confidence that anything here beats QPG: 0%. Confidence in the obstruction theorems: about 90%.
