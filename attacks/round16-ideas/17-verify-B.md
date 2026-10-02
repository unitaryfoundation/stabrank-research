# Round 16, verifier B: adversarial check of routes 07, 02, 14, 01

Plan: verify by hand (no computation) the four claims assigned by the coordinator, one entry per item, each ending in a verdict CORRECT / CORRECT WITH FIX / WRONG with confidence.

1. Route 07: $\nu_w(T^{\otimes(w+b)})=\nu(T^{\otimes(b+1)})$ for $b\le4$ via $D_1(T^{\otimes m})=2$.
2. Route 02: Lemma 4 / Theorem 5 (weight-6 value forced by weight-2 value).
3. Route 14: Theorem 7 / Corollary 9 (symmetric networks rate $\ge\log_23/4$).
4. Route 01: $K_5$ edges, $S_5$ / $A_5$ exclusion.

## 2026-09-19, item 1: route 07, $\nu_w(T^{\otimes(w+b)})=2,2,3,3$ for $b=1..4$

Checked line by line.

- **Lemma 3, the only property used ($\dim\mathrm{Stab}(u)\ge m-w$).** There is a shorter proof than the canonical form. Restrict $\mathrm{Stab}(s)$, which has dimension $w+m$, to its $A$-part in $\mathbb F_2^{2w}$. The kernel has dimension $\ge m-w$, and every kernel element $I_A\otimes P_B$ fixes $u=(\bra{T^*}^{\otimes w}\otimes I)s$. The map from kernel elements to signed Paulis on $B$ is injective, and no $-I$ occurs because $u\ne0$. OK.
- **Lemma 4.** $\Pi_g$ commutes with the contraction, and $(I\otimes\Pi_g)s$ is stabilizer or $0$. OK.
- **Lemma 5 (descent).** (a) $\Pi_{-g}\phi=0$ iff $g\phi=\phi$, since $g$ is a Hermitian involution, so nonvanishing is correct. (b) Commutation: $g$ and $g_i$ both fix $u_i^{(t)}\ne0$. If they anticommuted we would get $u=-u$. (c) Independence: $g=+h$ with $h\in\langle g_1..g_t\rangle$ would fix $\psi^{(t)}$, and $g=-h$ would negate $u_i^{(t)}$. (d) Both stopping rules give stabilizer dimension $\ge b$ (single unit, or $\mathrm{Stab}(u_i)\subseteq\mathrm{Stab}(\psi^{(t)})$). (e) At most $k-1$ projections. OK. Note that $\mathrm{Stab}(\Pi_{\mathcal G}\psi)\supseteq\mathcal G$, so $D_j\ge j$ trivially. This does not hurt the argument.
- **Fact (ii), $\mathrm{Stab}(a\otimes b)=\mathrm{Stab}(a)\times\mathrm{Stab}(b)$.** For a signed Hermitian $P_A\otimes P_B$ fixing $a\otimes b$ we get $P_Aa=\lambda a$ and $P_Bb=\lambda^{-1}b$ with $\lambda=\pm1$. Absorbing the sign gives $(\lambda P_A)\otimes(\lambda P_B)$. OK. Hence $\mathrm{Stab}(\Pi_gT^{\otimes m})=\mathrm{Stab}(\Pi_gT^{\otimes S})$, because $T$ has trivial stabilizer.
- **Criterion.** $\langle\phi\rvert h\lvert\phi\rangle=\langle\psi\rvert h\Pi_g\lvert\psi\rangle=\tfrac12(\Xi(h)+\Xi(hg))$ and $\|\phi\|^2=\tfrac12(1+\Xi(g))$. Equality in Cauchy–Schwarz for a $\pm1$-eigenvalue unitary. $c(X)=c(Y)=\cos\tfrac\pi4=\sin\tfrac\pi4=2^{-1/2}$, $c(Z)=0$. OK.
- **Lemma 7, case $\Xi(g)=0$.** $h\ne\pm I,\pm g$, so both terms are $0$ or $\pm2^{-a/2}$ with $a\ge1$. Modulus $1$ forces $\tfrac12+\tfrac12$ with equal signs: two odd exponents give a rational multiple of $\sqrt2$, mixed parities are irrational, and $2^{-p}-2^{-q}$ has modulus $<1$. On $Z$-qubits of $g$, $h_q\in\{X,Y\}$ (if $h_q=I$ then $(hg)_q=Z$). On $X/Y$-qubits of $g$, $h_q\in\{I,g_q\}$. This gives anticommutation on exactly $z$ qubits, so $z$ is even. With $z+a'=2$ and $s-a'=2$ we get $z=s=2$. OK.
- **Lemma 7, case $g$ XY-type of weight $s\ge3$.** If $s$ is odd, the right side has rational part $\pm1$ and a nonzero $\sqrt2$ part, while rational part $\pm1$ on the left forces $\tfrac12+\tfrac12$. If $s$ is even, $\sigma=+1$ is impossible by modulus. For $\sigma=-1$ we need $2^{-p}+2^{-q}=1-2^{-s/2}$. This forces $p=1$ and $2^{-q}=\tfrac12-2^{-s/2}$, which is a power of $2$ only for $s=4$. Then $h_q\in\{I,g_q\}$ everywhere, so the weights of $h$ and $hg$ sum to $4\ne6$. The degenerate case "two odd terms cancel" gives left side $0\ne$ right side. OK. The equality list also checks: $\pm Z_iZ_j$ and $-X_iX_j$ give dimension 2; $+XX$ (needs $\pm\tfrac32$) and $ZX$ ($z$ odd) do not.
- **Theorem 8.** $D_0(T^{\otimes m})=0$ and $D_1\le2$, so $\nu_w\ge2$ for $b\ge1$ and $\nu_w\ge3$ for $b\ge3$, for every $w\ge0$. Upper bounds: tensoring a 1-unit with Bell pairs, $(\bra{T^*}\otimes I)\sum_x\ket{xx}=\ket0+\omega\ket1$, gives $\nu_w(T^{\otimes(w+b)})\le\nu(T^{\otimes(b+1)})$. The values follow from $\nu(T^{\otimes(n+1)})\le\chi(T^{\otimes n})$ (pair $s\otimes\ket0+\omega s\otimes\ket1$), which gives $2,2,3$, and from QPG for $\nu(T^{\otimes5})\le3$. So the values are $2,2,3,3$. OK. (For $w=0$ the lower bounds still hold, but the equality is with $\chi$, not $\nu$. The report correctly restricts the equality to $w\ge1$.)
- **Reduction (Lemma 1 / Prop. 2).** Plugging a Bell input into $I_M\otimes C_j$ gives $\chi(J(C_j))\le\kappa_j$. Contracting each stabilizer term of $J(C_j)$ with $\bra{T^*}^{\otimes M}$ gives an $M$-unit, so $\nu_M(T^{\otimes(M+b)})\le\sum\kappa_j=r$. The converse holds via Choi states. Scope caveat (not an error): this covers recursions of the stated form, fixed maps applied to the last $M$ qubits of any decomposition. It does not cover decomposition-dependent constructions. The "arbitrary fuel" extension uses stabilizer-nullity monotonicity under PSO, $\dim\mathrm{Stab}(u)\ge m-\mathrm{null}(\theta)$. OK.
- Side identity $(\bra{00}-i\bra{11})\mathrm{cat}_n=2\,\mathrm{cat}_{n-2}$: the $11$ branch carries $-i\omega^2=1$. OK.

**Verdict item 1: CORRECT.** No gap found. Confidence 93%. The route's own limit statement also holds: $D_j\ge2j$ caps the method at $\lceil b/2\rceil+1$.

## 2026-09-19, item 2: route 02, Lemma 4 / Theorem 5

- **Lemma 4.** Because $\mathrm{supp}\,F\supseteq E$, the restriction $F\vert_E$ is a stabilizer function with full support. In free coordinates $x_j$ ($j\ne0$) it is uniquely $\kappa\,i^{\sum c_jx_j}(-1)^{\sum_{j<l}d_{jl}x_jx_l}$, with the linear part of the Boolean quadratic absorbed into $c_j\in\mathbb Z_4$. The weight-2 vectors are $e_0+e_p\leftrightarrow e_p$ (value $\kappa i^{c_p}$) and $e_p+e_q$ (value $\kappa i^{c_p+c_q}(-1)^{d_{pq}}$). Constancy forces $c_p=c$ and $(-1)^{c+d_{pq}}=i^c$, so $c\in\{0,2\}$ and $d_{pq}=d$. For a 6-set through $0$: $\kappa i^{5c}(-1)^{\binom52d}=\kappa i^c$. For a 6-set avoiding $0$: $\kappa i^{6c}(-1)^{\binom62d}=\kappa(-1)^{c+d}=\kappa i^c$. **Correct.**
- **Theorem 5.** Let $F$ be $G$-invariant. (a) If $\mathrm{supp}\,F$ meets weight 2, it contains all weight-2 vectors by 2-homogeneity, hence their affine span $E$. $F$ is constant on weight 2 by invariance, and Lemma 4 applies. (b) Otherwise $S\in\mathrm{supp}\,F$ would force $\Omega\subseteq\mathrm{supp}\,F$, hence $S+D_\Omega=E\ni y$, a contradiction. So $F(S)=0=F(y)$. In both cases $F(S)=F(y)$, and this identity passes to linear combinations. The targets have $i$ at $y$ and $-i$ at $S$, for both $T^{\otimes m}$ and $\mathrm{cat}_m$ directly. Ray-invariant (character-twisted) terms are removed by averaging, since the targets are strictly $S_m$-invariant. **Correct.**
- **Hypothesis (H) implies $D_\Omega=E$.** $D_\Omega$ is a $G$-invariant subspace of $E$ that contains one weight-2 vector, hence all of them. OK.
- **Instances.** Degree 7: 6-sets are complements of points, and a transitive action suffices. Degree 8: complements of 2-sets $\{p,q\},\{p,r\}$. Degree 9: a 3-set orbit is a $2$-$(9,3,\lambda)$ design. If $\lambda\ge2$, two blocks share a pair. If $\lambda=1$ we get $AG(2,3)$: the lines through $p$ sum to $\mathbf1+e_p$ and a parallel class sums to $\mathbf1$, so the lines span $\mathbb F_2^9$. Even sums of odd-weight lines then span a subspace of $E$ of codimension $\le1$ in $\mathbb F_2^9$, i.e. $E$. Complements give the same differences. OK. $AGL(r,2)$, $r\ge4$: the transvection fixes $\ker\varphi$ pointwise and sends $a\mapsto a+u\notin S$. OK. Degree 10: $10\equiv2\pmod4$, so 2-homogeneous implies 2-transitive (Kantor). All such groups contain $PSL(2,9)$. $\lvert PSL(2,9)_T\rvert\ge360/120=3$. A nontrivial element fixes $\le2$ points, so it moves some $b\notin T$, and $g(b)\notin T$. OK.
- **Consistency check.** For $m=6$, $S=\mathbf1$ has a singleton orbit and $D_\Omega=0$, so the hypothesis fails. That matches round 15 ($\mathrm{cat}_6$ is in the $S_6$-span).

**Verdict item 2: CORRECT.** Confidence 95%. Scope reminder: this is a *span* obstruction for termwise-invariant decompositions under 2-homogeneous groups only. It says nothing about groups with $\ge2$ orbitals on pairs, and nothing about orbit-symmetric decompositions.

## 2026-09-19, item 3: route 14, Theorem 7 / Corollary 9

**Theorem 7 inputs.**
- The 18 symmetric rays as Waring sums: 6 products on $O$ and 12 axis GHZ states ($3$ axes, $\lambda\in\mu_4$). Consistent with round 15's list. OK.
- Corollary 2: $\sum_sc_su_s^{\otimes m}-\sum_{a\in O}d_aa^{\otimes m}=0$ is a nontrivial relation among $k+\lvert\mathrm{supp}\,d\rvert$ pairwise non-proportional powers, so by the homogeneous Vandermonde lemma $k+\lvert\mathrm{supp}\,d\rvert\ge m+2$, and $\lvert\mathrm{supp}\,d\rvert\le\min(6,2\chi)$. OK.
- Lemma 5: $\mathrm{rank}\,G\le\dim\mathrm{Sym}^l=l+1$, and a diagonal nonsingular $G$ has rank $k$. OK.
- Counting: $N\le\sum m_i-2(k-1)(p-1)$. Self-loops and one-qubit bras only lower $N$. $m_i-2(k-1)\le\min(6,2\chi_i)-k\le\min(4,2\chi_i-2)$ for $k\ge2$, and $\log_2\chi\ge\tfrac{\log_23}4\min(4,2\chi-2)$ for all integers $\chi\ge1$, with equality only at $\chi\in\{1,3\}$. OK.
- $k=1$: the values $\log_2\chi(T^{\otimes m})/m=1,\tfrac12,0.53,\tfrac12,0.52$ for $m\le5$. OK.

So **Theorem 7 is correct** as stated, within its definition: tight networks, pieces with non-stabilizer points, termwise $S_{m_i}$-symmetric decompositions, and the normalisation $N-2(k-1)$.

**Corollary 9 is not correct as stated.** The route only evaluated the three H-type configurations ($180^\circ,90^\circ,120^\circ$). But Theorem 7 allows *arbitrary* non-stabilizer points. Solving the equality case in general:
- Take finite points $0,\pm1,\pm i,\alpha,\alpha'$, with $p=\alpha\alpha'$ and $s=\alpha+\alpha'$.
- $F'(0)=-p$, $F'(\pm1)=4(1\mp s+p)$, $F'(\pm i)=4(\pm i-\alpha)(\pm i-\alpha')$, where $(\pm i-\alpha)(\pm i-\alpha')=-1\mp is+p$.
- The merging conditions are therefore $p\in\mu_4$, $\frac{1-s+p}{1+s+p}\in\mu_4$ and $\frac{p-1-is}{p-1+is}\in\mu_4$.

Solutions, with $\alpha\ne\alpha'$ and both outside $O$:
- $p=\pm1$: $s=\pm2i$ (for $p=1$) or $s=\pm2$ (for $p=-1$). Roots $i(\mp1\pm\sqrt2)$ or $\pm1\pm\sqrt2$: antipodal **H** pairs.
- $p=\pm i$, $s=0$: $\alpha=\pm\bar\omega$ or $\pm\omega$, the cat pairs.
- **$p=i$, $s=1-i$** (and $s=-1+i$; conjugates for $p=-i$): $\alpha,\alpha'=\tfrac{1\pm\sqrt3}2(1-i)$.

Hand check of the last case:
- $F'(0)=-i$ against $\lambda_\infty=-1$, so the $Z$ pair merges.
- $F'(1)=4\cdot2i$ and $F'(-1)=4\cdot2$, ratio $i$: the $X$ pair merges.
- $(i-\alpha)(i-\alpha')=-2$ and $(-i-\alpha)(-i-\alpha')=2i$, so $F'(i)=-8$ and $F'(-i)=8i$, ratio $i$: the $Y$ pair merges.

The Bloch vector of $\alpha'=\tfrac{1-\sqrt3}2(1-i)$ is $\lvert\alpha'\rvert^2=2-\sqrt3$, $z=1/\sqrt3$, $(x,y)=(-1,1)/\sqrt3$. So $\alpha'$ is an **F-type (face / cube-vertex) magic point**, and $\alpha$ is its antipode.

Hence
$$\frac{u_\alpha^{\otimes6}}{F'(\alpha)}+\frac{u_{\alpha'}^{\otimes6}}{F'(\alpha')}=\ket{1^6}-\sum_{a\in\{0,\pm1,\pm i\}}\frac{u_a^{\otimes6}}{F'(a)}$$
is a two-branch, 6-qubit symmetric piece with $\chi_{\rm sym}=3$. It glues with one link, since the points are antipodal, so it attains equality in Theorem 7 without being Clifford-equivalent to $\mathrm{cat}_6$: no Clifford maps a 3-fold octahedral axis to a 2-fold one.

**Fix.** Equality in Theorem 7 holds exactly for antipodal pairs on the 6 two-fold axes (H-type, $=\mathrm{cat}_6$ up to local Clifford) **or on the 4 three-fold axes (F-type, "$F$-cat$_6$")**, each with its forced coefficient ratio. Among H-type points (the only ones that can produce $T^{\otimes N}$) the uniqueness claim holds. For the exponent of $T$ this changes nothing. An F-cat node outputs F-type multi-branch states, and converting those to $T$ is outside the tight class.

**Verdict item 3.** Theorem 7: **CORRECT**, confidence 90%. Corollary 9: **CORRECT WITH FIX**. As stated ("only $\mathrm{cat}_6$") it is false: the counterexample is the antipodal F-pair $\tfrac{1\pm\sqrt3}2(1-i)$. Restricted to H-type points it is correct. Confidence in the fix 85%.

## 2026-09-19, item 4: route 01, $K_5$ edges, $S_5$ and $A_5$

I verified the shortest complete route: the product lemma (step 5) plus the support argument. It covers $S_5$ and $A_5$ at once.

- **$M=\mathrm{Cut}\oplus\mathrm{Cyc}$.** An Eulerian cut $\delta(S)$ would need $\lvert S\rvert$ and $5-\lvert S\rvert$ both even. $\mathrm{Cut}\perp\mathrm{Cyc}$ and the dimensions are $4+6$. OK.
- **Supports.** Take $\Gamma\in\{\text{chair},(2K_2)^c\}$ and let $W$ be the span of the differences $\Gamma+g\Gamma$. $W$ is a submodule of $\mathrm{Even}=\mathrm{Cut}\oplus\mathrm{Cyc}_E$. $\mathrm{Cut}\cong4_1$ has Brauer value $1$ on 3-cycles, while $\mathrm{Cyc}_E$ has factors $1,4_2$ with $4_2$ of value $-2$ on 3-cycles. They share no composition factor, over $S_5$ or $A_5$. Hence $W=(W\cap\mathrm{Cut})\oplus(W\cap\mathrm{Cyc}_E)$.
  - The Cut parts $\delta(\{4\})+\delta(\{v\})=\delta(\{4,v\})\ne0$, and $\mathrm{Cut}$ is irreducible, so $W\supseteq\mathrm{Cut}$.
  - The cycle parts are sums of two 4-cycles, which can be a bowtie or a $C_4$ (checked: $\{12,23,34,14\}+\{13,23,25,15\}$ is the bowtie at 1, and $\{12,23,34,14\}+\{12,24,34,13\}=\{23,14,24,13\}$ is a $C_4$). Since $\mathrm{Cyc}_E$ has submodules only $0,\langle j\rangle,\mathrm{Cyc}_E$ (the orbit-size count $1,15,15,1$ also holds under $A_5$), $W\supseteq\mathrm{Cyc}_E$.
  - So $W=\mathrm{Even}$, and any invariant support containing $\Gamma$ is Even or $M$. OK.
- **Decompositions.** Chair $\{12,13,14,45\}$ has degrees $3,1,1,2,1$ and odd set $\{1,2,3,5\}$. So $\kappa=\delta(\{1,2,3,5\})=\delta(\{4\})$, the star at 4, and $\gamma=\{12,13,24,34\}$, the $C_4$ $1\!-\!2\!-\!4\!-\!3$. $(2K_2)^c$ has degrees $3,3,3,3,4$, so $\kappa=\delta(\{5\})$ and $\gamma=\{13,14,23,24\}$, a $C_4$. Stars are one $A_5$-orbit. $C_4$'s are one $A_5$-orbit, since $\mathrm{Aut}(C_4)\ni(2\,4)$ is odd, so the orbit is $15=60/4$. OK.
- **Product lemma.** $f\vert_{\mathrm{Even}}=f(0)\,i^{Q}$ with $Q(x+y)=Q(x)+Q(y)+2B(x,y)$, which uses the $\mathbb Z_4$-lift identity for the linear part. $Q$ and $B$ are $G$-invariant. The map $\kappa\mapsto B(\kappa,\cdot)\vert_{\mathrm{Cyc}_E}$ is a $G$-map $4_1\to\mathrm{Cyc}_E^*$, whose factors are $1,4_2$. So it is zero and $Q(\kappa+\gamma)=Q(\kappa)+Q(\gamma)$. OK.
- **Sign-character terms.** The trivial-isotypic projector removes them, because the targets are strictly invariant. OK.
- **Conclusion.** Every invariant stabilizer $F$ has $F(\text{chair})=F((2K_2)^c)$: both are $0$ for small supports, and equal by the product lemma otherwise. $T^{\otimes10}$ gives $\omega^4=-1$ against $\omega^8=1$, and $\mathrm{cat}_{10}$ gives $i^2=-1$ against $i^4=1$. OK.
- **Step 7 check.** $\lvert\kappa\cap\gamma\rvert=2$ ($\{24,34\}$) and $0$, giving $4+4-4=4$ and $4+4-0=8$. OK.
- **Side check, $S_4$ on $K_4$ (Theorem 2).**
  - Full support: $K_2$ has $(e,c,D)=(1,0,0)$ and $K_4^-$ has $(5,8,2)$. The ratio is $i^{4c}(-1)^{8d_1+2d_2}=1$.
  - Support Odd: $u+\langle j\rangle$ must be a fixed coset of $M/\langle j\rangle$. The orbit sizes $1,6,12,3,4,4,12,3,12,6,1$ (sum 64) have no 2, so $f(x+j)=\lambda f(x)$. The self-complementary $P_4$ gives $\lambda=1$.
  - The restriction induction to $K_n$ is also OK.

**Verdict item 4: CORRECT.** Confidence 93%. The $F_{20}$ caveat of the route is right: over $F_{20}$, $4_1$ and $4_2$ both restrict to $W_4$ and the product lemma fails.

## Summary

| item | claim | verdict | confidence |
|---|---|---|---|
| 1 | route 07, $\nu_w(T^{\otimes(w+b)})=2,2,3,3$, $b\le4$, all $w$ | CORRECT | 93% |
| 2 | route 02, Lemma 4 / Theorem 5 | CORRECT | 95% |
| 3 | route 14, Theorem 7 | CORRECT | 90% |
| 3' | route 14, Corollary 9 ("equality only $\mathrm{cat}_6$") | CORRECT WITH FIX: the antipodal F-type pair $\tfrac{1\pm\sqrt3}2(1-i)$ also gives $\chi_{\rm sym}=3$ at $m=6$; uniqueness holds among H-type points | 85% |
| 4 | route 01, $S_5$/$A_5$ on $E(K_5)$ | CORRECT | 93% |

None of these changes the exponent. The F-cat observation is a side remark: a symmetric $6$-qubit two-branch piece on a 3-fold axis with $\chi\le3$. It is not usable for $T$ inside the tight class.
