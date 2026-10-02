# Route 12 (round 19): Clifford symmetry descent and twisted orbit constructions

Started 2026-09-19. Pure hand work, no computation (brief `00-brief.md`).

Notation: $\ket T=\ket0+\omega\ket1$, $\ket{T^\perp}=Z\ket T=\ket0-\omega\ket1$, $K=(X+Y)/\sqrt2=\begin{pmatrix}0&\bar\omega\\ \omega&0\end{pmatrix}$, $G=XS^\dagger=\begin{pmatrix}0&-i\\1&0\end{pmatrix}$, so $K=\omega G$. $B_n=S_n\ltimes\langle K_1,\dots,K_n\rangle$ (the hyperoctahedral group), elements $g=\pi K_Q$. $C_n=\mathrm{cat}_n$, $D_n$, $\chi(n)$, $c_n$ as in round 18. $\kappa$ = the letter map of $K$: $X\leftrightarrow Y$, $Z\mapsto-Z$.

## Plan

1. (a) Symmetry descent: what the $K$-isotypic projectors $(I\pm K)/2$ do to a decomposition; lower bounds.
2. (b) Twisted symmetry: classify subgroups of $B_n$ up to $T$-fixing dressing; find which twisted invariance is genuinely new; decide $T^{\otimes8}$, $T^{\otimes9}$, $\mathrm{cat}_9$ in each class.

## Log

- 2026-09-19: file created.

### 2026-09-19, entry 1: (a) the $K$-projectors are $T$-contractions; descent gives nothing new (Proved)

**Lemma 1.1 (Proved).** $K\ket T=\ket T$ and $K\ket{T^\perp}=-\ket{T^\perp}$. Hence $(I+K)/2=\ket T\!\bra T/2$ and $(I-K)/2=\ket{T^\perp}\!\bra{T^\perp}/2$ are rank one.

*Check.* $K(1,\omega)^{\mathsf T}=(\bar\omega\omega,\omega)=(1,\omega)$; $K(1,-\omega)^{\mathsf T}=(-1,\omega)$. $\square$

So the isotypic decomposition of $(\mathbb C^2)^{\otimes n}$ under $\langle K_i\rangle\cong\mathbb Z_2^n$ is just the product basis $\{T,T^\perp\}^{\otimes n}$: the component of character $\chi_S$ is the line $T^{\perp}_S\otimes T_{\bar S}$. The only $B_n$-invariant vectors are $\mathbb C\,T^{\otimes n}$. "Averaging over $G$" collapses every term to $\langle T^{\otimes n}\vert s_j\rangle T^{\otimes n}$, which returns the tautology $\sum_jc_j\langle T^{\otimes n}\vert s_j\rangle=\lVert T\rVert^{2n}$.

**What $(I+K_x)/2$ does to one stabilizer term (Proved).** Write $s=\ket0 a+\ket1 b$ on qubit $x$ and the rest. Either $s=p\otimes s'$ (then $\bra T_x s=\langle T\vert p\rangle s'$, a stabilizer ray), or $b=\mu Pa$ with $\mu\in\mu_4$ and $P$ a Pauli, $Pa\not\propto a$. In the second case $\bra T_xs=(1+\bar\omega\mu P)a$ is a Pauli pair (a unit, image of $T$). So:

**Proposition 1.2 ($K$-descent, Proved).** If $T^{\otimes n}=\sum_{j\le r}c_js_j$, then $T^{\otimes(n-1)}=\lVert T\rVert^{-2}\sum_jc_j\bra T_xs_j$ is a sum of $r$ units, so $\nu(T^{\otimes(n-1)})\le\chi(n)$. More generally, with $\bra T^{\otimes a}$ on a set $A$, each term $\bra T_A s_j=F_{s_j}(\bar T^{\otimes a})$ is a stabilizer-map image of $T^{\otimes a}$ ($\bar T=\bar\omega^{-1}X T$ up to phase, by route 21 Lemma J1). So $T^{\otimes(n-a)}$ is a sum of $r$ images of $T^{\otimes a}$.

*Assessment (Proved, arithmetic).* This is dominated by known facts. $\nu(T^{\otimes(n-1)})\le c_n\le\chi(n)$ is round 18 route 08's bridge, which is stronger. The $a$-version is the contraction of $T^{\otimes n}=T^{\otimes(n-a)}\otimes T^{\otimes a}$ with $\bra T^{\otimes a}$. As a heterogeneous identity it has pattern $\{(n-2a)^r\}$, which gives $\chi(N+n-2a)\le r\,\chi(N)$ and is weaker than $\chi(N+n)\le r\chi(N)$. As a lower bound it gives $\chi(n)\ge\chi(n-a)/\chi(a)$ at best.

The $\bra{T^\perp}_x$ half adds $\sum_jc_j(1-\bar\omega\mu_jP_j)a_j=0$. Writing $c_j=\alpha_j+\omega\beta_j$ over $\mathbb Q(i)$ and using the Galois automorphism $\sigma:\omega\mapsto-\omega$, which swaps the two halves, gives $T^{\otimes(n-1)}\propto\sum_j\alpha_ju_j\propto\sum_j\beta_ju_j$. This is route 12's (round 18) "one-qubit-product" reformulation again. **Descent through the $K$-isotypic projectors yields no new bound.** The group $B_n$ is too large: its projectors are $T$-contractions.

### 2026-09-19, entry 2: the parity theorem. Unitary swap symmetries can never be used termwise (Proved)

**Clifford parity.** $H=\bar\omega\cdot\tfrac{1+i}2\begin{pmatrix}1&1\\1&-1\end{pmatrix}$, while $S$ and $CZ$ are $\mathbb Q(i)$-matrices. So every Clifford unitary is $U=\omega^kM$ with $M\in\mathrm{GL}(\mathbb Q(i))$. The class $p(U)=k\bmod2$ is well defined, because $\omega\notin\mathbb Q(i)$. Example: $K=\omega G$ has $p=1$, and $\pi K_Q$ has $p=\lvert Q\rvert\bmod2$.

**Lemma 2.1 (Proved).** Let $U$ be a Clifford with $UT^{\otimes n}=T^{\otimes n}$ exactly (fix the phase of $U$ this way).
1. If $p(U)=0$, then $U$ preserves the lines $\mathbb CC_n$ and $\mathbb CD_n$. If $p(U)=1$, then it swaps them.
2. Every eigenvalue of $U$ on a stabilizer eigenvector lies in $\omega^{p(U)}\mathbb Q(i)$.

*Proof.* (1) Write $U=\omega^kM$. Then $\omega^kMC_n+\omega^{k+1}MD_n=C_n+\omega D_n$, with $MC_n,MD_n\in\mathbb Q(i)^{2^n}$. Compare components in $\mathbb Q(\omega)=\mathbb Q(i)\oplus\omega\mathbb Q(i)$. For $k$ even: $MC_n\propto C_n$ and $MD_n\propto D_n$. For $k$ odd: $MC_n\propto D_n$ and $MD_n\propto C_n$.
(2) Normalise $s\in\mathbb Q(i)^{2^n}$. Then $Ms=\lambda\omega^{-k}s$ forces $\lambda\omega^{-k}\in\mathbb Q(i)$. $\square$

**Theorem 2.2 (parity theorem, Proved).** Let $U$ be a unitary Clifford that fixes $T^{\otimes n}$ and swaps the Galois lines ($p(U)=1$). Then **neither $T^{\otimes n}$ nor $\mathrm{cat}_n$ lies in the span of stabilizer states that are eigenvectors of $U$.** In particular, no decomposition of either is termwise $U$-invariant (as rays).

*Proof.* Let $W$ be spanned by stabilizer eigenvectors $s_j$ of $U$. By Lemma 2.1(2), no eigenvalue equals $1$, since $1\notin\omega\mathbb Q(i)$. The spectral projector $\Pi_1$ of $U$ (a polynomial in $U$; $U$ is unitary, hence diagonalisable) kills every $s_j$ and fixes $T^{\otimes n}$. So $T^{\otimes n}\notin W$. If $C_n\in W$, then $UC_n\propto D_n\in W$ because $W$ is $U$-invariant, so $T^{\otimes n}\in W$, which is impossible. $\square$

**Consequences.**
- For $g=\pi K_Q\in B_n$ with $\lvert Q\rvert$ odd, termwise invariance is impossible, for **any** permutation $\pi$ and for $T^{\otimes n}$ and $\mathrm{cat}_n$ alike. Route 21 (round 16) Theorem E handled only the unitary swaps with $\pi^2=1$ and no $4$-cycles, giving a lower bound. Its unitary half is now replaced by outright non-existence, for all cycle types. This includes the $(4,1^4)$ and $(4,2,1^2)$ unitary cases left open there. Non-local $T$-fixing Cliffords are covered too.
- **This explains why all known sharing is antiunitary** ($J=X^{\otimes n}\circ\mathrm{conj}$). For antiunitary $g$ the "eigenvalue" of a ray is not an invariant ($g(\zeta s)=\bar\zeta\,g s$), so no spectral projector exists and the argument dies. A symmetry that creates sharing (swaps $C_n\leftrightarrow D_n$) must be antiunitary.
- Pruning (Proved): if every term is an eigenvector of each element of a group $G'$ fixing $T^{\otimes n}$, then applying $\Pi_1$ for each generator in turn removes terms without changing the sum. So **WLOG every term is fixed by $G'$ with eigenvalue exactly $1$**, and $G'\subseteq B_n^+:=\{\pi K_Q:\lvert Q\rvert\ \text{even}\}$. The map $\pi K_Q\mapsto\lvert Q\rvert\bmod 2$ is a homomorphism, because $\lvert Q+\pi Q'\rvert\equiv\lvert Q\rvert+\lvert Q'\rvert$. The same holds for $\mathrm{cat}_n$ with its eigenvalue.

### 2026-09-19, entry 3: (b) twisted groups classified by $H^1$; involutions split; $n=9$ closed (Proved)

**Dressing.** For $R\subseteq[n]$, $K_R$ fixes $T^{\otimes n}$. From $K_R\pi=\pi K_{\pi^{-1}R}$:
$$K_R(\pi K_Q)K_R=\pi K_{Q+R+\pi^{-1}R}.$$
Example: $(12)K_1K_2=K_2\,(12)\,K_2$. **So the prompt's $(1\,2)(K_1\otimes K_2)$-type elements are plain transpositions after dressing by $K_2$.** Invariance under them is termwise permutation symmetry in disguise, which rounds 15, 16 and 18 already capped (route 24's Theorem 4 explicitly allows $T$-fixing dressing).

**Proposition 3.1 (classification, Proved; standard cohomology).** Let $G'\le B_n$ with permutation image $P$ and kernel $N=G'\cap\langle K_i\rangle$.
1. If $N=1$, then $G'=\{\pi K_{Q_\pi}\}$ and $\pi\mapsto Q_\pi$ is a 1-cocycle into the permutation module $\mathbb F_2^n$, since $(\pi K_Q)(\pi'K_{Q'})=\pi\pi'K_{\pi'^{-1}Q+Q'}$. Dressing changes it by coboundaries. By Shapiro's lemma,
$$H^1(P,\mathbb F_2^n)=\bigoplus_{\text{orbits }P x}\mathrm{Hom}(P_x,\mathbb F_2),\qquad \varepsilon_x(h)=[x\in Q_h]\ (h\in P_x).$$
Here $\varepsilon_x$ is a homomorphism on the point stabiliser and is invariant under dressing. **$G'$ is dressing-conjugate to the plain permutation group $P$ iff every $\varepsilon_x$ vanishes**, i.e. no element fixes a qubit while acting on it by $K$.
2. Every subgroup $H\le P$ of odd order, and every semiregular $H$, lifts to $G'$ and is dressing-conjugate there to plain $H$. If $N\ne1$, Schur–Zassenhaus applies, since $N$ is a 2-group and $\lvert H\rvert$ is odd. Then $H^1(H,\cdot)=0$: for odd order the $\mathbb F_2$-cohomology vanishes, and for semiregular $H$ all $P_x\cap H=1$.

**Lemma 3.2 (twisted involutions split, Proved).** Let $g=\pi K_Q\in G'$ be an involution. Then every $2$-cycle carries $0$ or $2$ letters $K$: one letter would give $g^2=K_aK_b\ne1$. Let $F$ be its fixed points carrying $K$. Every $g$-invariant stabilizer state then has $\pm Z_F$ in its stabilizer group.

*Proof.* Let $A$ be the symplectic action of $g$, with $A^2=1$. Then $h\mapsto\omega(h,Ah)$ is additive: the cross term is $\omega(h,Ah')+\omega(h',Ah)=\omega(h,Ah')+\omega(Ah',h)=0$. Compute it locally:
- a $2$-cycle $(ab)$ with $0$ or $2$ letters $K$ contributes $\omega(h_a,\kappa^eh_b)+\omega(h_b,\kappa^eh_a)=0$, using $\omega(h_b,\kappa^e h_a)=\omega(\kappa^eh_b,h_a)$;
- a fixed point in $F$ contributes $\omega(h_x,\kappa h_x)=[h_x\in\{X,Y\}]=\omega(h_x,Z)$;
- other fixed points contribute $0$.

So $\omega(h,Ah)=\omega(h,Z_F)$. An invariant $\mathcal G$ is isotropic and contains $Ah$, so $Z_F$ commutes with $\mathcal G$ and lies in it (maximality). $\square$

This is route 21's Lemma E1, extended to every involution of $B_n$, kernel elements $K_R$ included ($F=R$).

**Corollary 3.3 (Proved).** If $G'$ contains an involution with $F\ne\emptyset$, then $\lvert F\rvert$ is even (Theorem 2.2) and every term is a $Z_F$-eigenstate. The span splits into the two $Z_F$-sectors, each spanned by its own terms. Hence:
- $T^{\otimes n}$: $r\ge2\chi(n-2)$ if $F\ne[n]$, by the round-18 projection bound, since $Z_F\ne Z^{\otimes n}$; and $r\ge2c_n$ if $F=[n]$.
- $\mathrm{cat}_n$: $r\ge2c_{n-2}$ for $F\ne[n]$, by route 08 Lemma K+.

Values: $n=8$ gives $\min(2\chi(6),2c_8)=12$ (QPG); $n=9$ gives $\ge2\chi(7)\ge14$ for $T^{\otimes 9}$ and $\ge2c_7=12$ for $\mathrm{cat}_9$. **Twisted involutions and kernels never beat QPG at $n=8,9$.**

**Theorem 3.4 ($n=9$, Proved; relies on round 16 route 22).** Let $G'\le B_9$ be a twisted group whose permutation image is transitive. Then neither $T^{\otimes9}$ nor $\mathrm{cat}_9$ lies in the span of $G'$-invariant stabilizer states.

*Proof.* $P$ contains a regular $H\cong C_3^2$ or $C_9$ (route 22, step 4). By 3.1(2), $G'$ contains $K_RHK_R$. So the dressed terms $K_Rs_j$ span a space containing $K_RT^{\otimes9}=T^{\otimes9}$ and are $H$-invariant rays. Route 22 Theorems 1 and 4 then give a contradiction. For $\mathrm{cat}_9$: $K_R\mathrm{cat}_9\propto\mathrm{cat}_9$ if $\lvert R\rvert$ is even, and $\propto D_9$ if it is odd (Lemma 2.1). In the odd case apply $J$, which commutes with permutations, maps stabilizer states to stabilizer states and sends $D_9$ to the line of $\mathrm{cat}_9$ ($n$ odd, route 21 Lemma J1). This gives $H$-invariant rays spanning $\mathrm{cat}_9$, again contradicting route 22. $\square$

### 2026-09-19, entry 4: what is left of twisted symmetry at $n=8,9$, and orbit constructions

**Proposition 4.1 (the residual twisted class, Proved).** Suppose $G'$ is twisted (some $\varepsilon_x\ne0$) but contains no involution with $F\ne\emptyset$. The latter class is handled by Corollary 3.3: it has no kernel and no twisted involution. Then some $\hat h\in G'$ has permutation part of order exactly $4$, with the following shape:
- it has a $4$-cycle;
- all its cycles of length $2$ and $4$ carry an even number of $K$ letters (they are positive);
- the set $F$ of its fixed points that carry $K$ has even size $\ge2$ (Theorem 2.2).

*Proof.* Take a $2$-element $h\in P_x$ with $\varepsilon_x(h)=1$, of order $2^a$. For $a=1$ the lift $\hat h$ is an involution with $x\in F$ (the kernel is trivial), which is excluded. So $a\ge2$. The involution $\hat h^{2^{a-1}}$ acts by $K$ on every negative cycle of length $2^{a-1}$, so there are none. Negative cycles of length $2^a$ would put $\hat h^{2^a}$ in the kernel, so there are none of those either. So only fixed points carry $K$, and there is an even number $\ge2$ of them (Theorem 2.2). If $a\ge3$, the permutation needs a cycle of length $2^a\ge8$, the fixed point $x$ and one more $K$-point, so $n\ge10$. Hence for $n\le9$ we have $a=2$. $\square$

- **$n=8$:** the permutation part has type $(4,1^4)$ with $\lvert F\rvert\in\{2,4\}$, or $(4,2,1^2)$ with $F$ the two fixed points. These are exactly the classes route 21 left open, now reached from the unitary side. Theorem 2.2 has already killed their odd-$Q$ (swap) versions.
- **$n=9$, intransitive image:** types $(4,1^5)$ and $(4,2,1^3)$ with $\lvert F\rvert$ even. Transitive images are dead by Theorem 3.4.

**Structure in the residual class (Proved).** Every invariant term is entangled at each $x\in F$, because $K$ has no stabilizer eigenvector on one qubit. The commutation condition reads
$$\sum_{i\in\mathbb Z_4}\omega\big(h_{c_{i+1}},h_{c_i}\big)=\omega(h,Z_F)\qquad\text{for all }h\in\mathcal G,$$
where $c$ is the $4$-cycle; positive $2$-cycles contribute $0$. This is a quadratic condition, not a linear one, which is why no Pauli is forced and the splitting argument fails. By Proposition 1.2 contraction at $x\in F$ writes $T^{\otimes(n-1)}$ as $r$ genuine Pauli pairs, invariant under the rest of $\hat h$. That gives only $r\ge\nu(T^{\otimes7})=6$ at $n=8$. **I could not bound this class by hand beyond that.** Also $\hat h^2$ is an untwisted $(2,2)$-type involution, so it adds only a small plain permutation symmetry, which no cap covers.

**Orbit constructions (equivariant, not termwise; Sketch).** Suppose the set of terms is $G'$-stable, and average the coefficients so they are constant on orbits. Then the decomposition is a sum of orbit sums, and each orbit sum is a $G'$-invariant vector. Two cases:
- If $G'\ni K_R$ with $\lvert R\rvert$ odd, the orbit of any stabilizer state has even length. Theorem 2.2 applied to $K_R$ rules out fixed rays, so pairs $\{s,K_Rs\}$ always appear. The orbit sum $s+K_Rs=2\Pi_{K_R=+}s$ is exactly the non-stabilizer projection of (a), and it costs 2 terms.
- For the full $\langle K_i\rangle$ the orbit sum is $\propto\langle T^{\otimes n}\vert s\rangle T^{\otimes n}$, which is useless.

So $K$-equivariance pays at least a factor 2 per $K$-orbit, with no compensating gain that I could see. Untwisted equivariance is round 16's $S_m$-closed class ($H(1/6)$ cap).

## Small computations that would settle the rest (not run)

1. Enumerate the stabilizer states on 8 qubits invariant under $\hat h=(1234)K_5K_6$, under $(1234)K_5K_6K_7K_8$, and under $(1234)(56)K_7K_8$. Then compute the rank of $T^{\otimes8}$ in each dictionary. A value $\le11$ would refute Conjecture P; Theorem E (route 21) and Theorem 2.2 leave only these.
2. The same at $n=9$ for $(4,1^5)$ and $(4,2,1^3)$, with target $\chi(T^{\otimes9})\le17$ (sub-QPG) or $\le11$.

## Verdict

- **(a) Symmetry descent: negative (Proved).** $(I+K)/2=\ket T\bra T/2$, so $K$-isotypic projection is contraction with $\bra T$. It sends stabilizer states to units, giving $\nu(T^{\otimes(n-1)})\le\chi(n)$ and $T^{\otimes a}$-image versions. All of these are dominated by known bounds (route 08's bridge). $B_n$ has only $T^{\otimes n}$ as an invariant vector.
- **Parity theorem (Proved, 90%).** Every Clifford is $\omega^kM$ with $M$ over $\mathbb Q(i)$. A $T$-fixing unitary Clifford of odd parity swaps $\mathrm{cat}_n\leftrightarrow D_n$, and its stabilizer eigenvalues avoid $1$. So **no unitary swap symmetry admits a termwise-invariant decomposition of $T^{\otimes n}$ or $\mathrm{cat}_n$**, at any $n$, for any permutation, local or not. This replaces the unitary half of route 21 Theorem E by non-existence, and explains why all sharing is antiunitary ($J$).
- **Classification (Proved, 90%).** Twisted groups modulo $T$-fixing dressing are classified by $\bigoplus\mathrm{Hom}(P_x,\mathbb F_2)$. The $(ij)K_iK_j$-type twists are plain permutations after dressing. Odd-order and semiregular subgroups are always untwisted. Kernels and twisted involutions force a $Z_F$-split with $r\ge\min(2\chi(n-2),2c_n)$, which is $12$ (QPG) at $n=8$ and $\ge14$ at $n=9$.
- **$n=9$ (Proved, 85%; relies on route 22).** No twisted group with transitive image admits a termwise-invariant $T^{\otimes9}$ or $\mathrm{cat}_9$.
- **Open:** the residual order-4 class, with types $(4,1^4)$ and $(4,2,1^2)$ at $n=8$ and $(4,1^5)$ and $(4,2,1^3)$ at $n=9$. It is small and finite (computation 1 above).
- **Exponent:** unchanged. Confidence that twisted Clifford symmetry beats $\log_23/4$: below 3%.
