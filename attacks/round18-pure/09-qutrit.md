# Route 09: the round-18 tools for the qutrit magic state $T_3$

Started 2026-09-19. Pure hand work, no computation.

$T_3=\ket0+\xi\ket1+\xi^2\ket2$ (unnormalised), $\xi=e^{2\pi i/9}$, $\omega=\xi^3$. Goal: $\chi(T_3^{\otimes n})\le 3^{\alpha n}$ with $\alpha<1/2$.

**Plan.**
- (a) qutrit heterogeneous recursion and its winning patterns (weights $3^{-d/2}$);
- (b) Galois span lemma for $\mathbb Q(\xi)/\mathbb Q(\omega)$ (degree 3, three slices);
- (c) qutrit $XX$-contraction: bras $\beta$ with $\langle\beta\vert P\vert T_3^{\otimes k}\rangle/\langle\beta\vert T_3^{\otimes k}\rangle$ a Clifford phase; complement bound;
- (d) try to build a winning identity by hand (gadgets $\Phi_2,\Phi_3$), or prove caps.

## Entry 1 (2026-09-19): conventions, the symmetry of $T_3$, the shift lemma

Qutrit stabilizer states: affine support $A\subseteq\mathbb F_3^n$, amplitude $\propto\omega^{q(x)}$ on $A$, $q$ quadratic over $\mathbb F_3$. No $i$-type lifts: Clifford phases are cube roots of unity. Every function $\mathbb F_3\to\mathbb F_3$ is quadratic, so any diagonal $\mathrm{diag}(\omega^{a},\omega^{b},\omega^{c})$ is a single-qutrit Clifford. Write $\lvert x\rvert=\sum_ix_i\in\mathbb Z$ with $x_i\in\{0,1,2\}$, so $T_3^{\otimes n}=\sum_x\xi^{\lvert x\rvert}\ket x$. Write $\chi(n)=\chi(T_3^{\otimes n})$.

**Lemma 1.1 (shift lemma, Proved).** For $v\in\mathbb F_3^n$,
$$X^vT_3^{\otimes n}=\xi^{-\lvert v\rvert}\,C_v\,T_3^{\otimes n},$$
where $C_v=\bigotimes_i\mathrm{diag}\big(\omega^{[y_i<v_i]}\big)_{y_i}$ is a product of single-qutrit diagonal Cliffords.

*Proof.* $(X^vT)(y)=\xi^{\lvert y-v\rvert}$, with $y-v$ reduced coordinatewise into $\{0,1,2\}$. Then $\lvert y-v\rvert=\lvert y\rvert-\lvert v\rvert+3\,\#\{i:y_i<v_i\}$, and $\xi^3=\omega$. $\square$

For $n=1$: $XT_3=\xi^{-1}DT_3$ with $D=\mathrm{diag}(\omega,1,1)$. Hence **$T_3$ is an eigenvector of the Clifford $M=D^{-1}X$**, $MT_3=\xi^{-1}T_3$. Here $M^3=D^{-1}(XD^{-1}X^{-1})(X^2D^{-1}X^{-2})X^3=\omega^{-1}I$, so $M$ has order 3 projectively. Its eigenvalues are $\xi^{-1},\xi^{2},\xi^{5}$, each with multiplicity one. It conjugates the Paulis as $MZM^{-1}\propto Z$ and $MXM^{-1}=D^{-1}XD\propto XZ^{-1}$. This is the qutrit analogue of the qubit $K$. **Normal form:** up to local Cliffords that fix $T_3$ (up to phase), every site of a Pauli is $Z^{c}$ or $X^{b}$ with $b,c\in\{1,2\}$. The $M$-orbit of $X^b$ is $\{X^bZ^c\}_c$ up to phase.

## Entry 2 (2026-09-19): (b) the Galois span lemma over $\mathbb Q(\omega)$

$[\mathbb Q(\xi):\mathbb Q(\omega)]=3$ with basis $1,\xi,\xi^2$. Write $T_3^{\otimes n}=\sum_{s=0}^2\xi^s\tilde A_s$, where $\tilde A_s=\sum_{\lvert x\rvert\equiv s}\omega^{\lfloor\lvert x\rvert/3\rfloor}\ket x$ are $\mathbb Q(\omega)$-vectors (the slices; $\tilde A_s\cong\Phi_{n-1}$ by round 16).

**Lemma 2.1 (Galois span lemma, Proved).** Let $v=v_0+\xi v_1+\xi^2v_2$ with $v_k\in\mathbb Q(\omega)^{3^n}$. If $v$ lies in the span $W$ of $r$ stabilizer states, then $v_0,v_1,v_2\in W$, so $\chi(v)\ge\chi(u)$ for every $u\in\mathrm{span}_{\mathbb C}(v_0,v_1,v_2)$.

*Proof.* Each stabilizer state is a scalar times a $\mathbb Q(\omega)$-vector. So $W$ has a $\mathbb Q(\omega)$-basis, and $v$ has coordinates in $\mathbb Q(\xi)=\mathbb Q(\omega)\oplus\xi\mathbb Q(\omega)\oplus\xi^2\mathbb Q(\omega)$. Split the coordinates. $\square$

(This is the round-16 statement $V_n=\mathrm{span}\{A_s\}$, made into a lemma.)

**Corollary 2.2 (Proved).** $\chi(T_3)=3$. Its Galois parts are $\ket0,\ket1,\ket2$, which span $\mathbb C^3$. So $\chi(T_3)=\chi(T_3^{\otimes2})=3$.

**Corollary 2.3 (Proved, new).** $\chi(T_3^{\otimes n})\ge\chi(\Phi_{n-1})+2$.

*Proof.* Let $W$ be the span of an optimal decomposition. It contains $\tilde A_0,\tilde A_1,\tilde A_2$. The slice projector $\Pi_0$ (onto $\lvert x\rvert\equiv0$) is a Pauli projector for $Z^{\otimes n}$, so $\Pi_0W$ is spanned by $\le r$ stabilizer states or zeros and contains $\tilde A_0\cong\Phi_{n-1}$. Its dimension is at most $r-2$, because $\tilde A_1,\tilde A_2$ are independent and lie in $W\cap\ker\Pi_0$. Hence $\chi(\Phi_{n-1})\le\dim\Pi_0W\le r-2$. The step "the rank of a vector in a space spanned by $k$ stabilizer states is $\le k$" is used on the $\le r$ projected states, after discarding the dependent ones. $\square$

Values: $n=3$ gives $\ge5$ (the computer gives 6); $n=5$ gives $\chi(T_3^{\otimes5})\ge\chi(\Phi_4)+2$. This is the analogue of route 09's $\chi(T^{\otimes n})\ge c_n+1$. The "+2" reflects degree 3.

**Lemma 2.4 (support-counting, Proved).** Suppose the Galois parts $v_0,v_1,v_2$ are linearly independent with pairwise disjoint supports, no $v_k$ is proportional to a stabilizer state, and no union of 1, 2 or 3 of the supports has size a power of 3. Then $\chi(v)\ge4$.

*Proof.* If $r=3$, then $W=\mathrm{span}(v_0,v_1,v_2)$ and each of the three stabilizer states is $\sum\alpha_kv_k$. Its support is the union of the supports with $\alpha_k\ne0$. $\square$

Example (used in entry 5): $T_3^{\otimes3}-F(T_3)$ with $F\ket j=\ket j\otimes\xi^j\tilde A^{(2)}_j$ has Galois parts on disjoint 6-point sets. Unions have size 6, 12 or 18, so its rank is $\ge4$.

## Entry 3 (2026-09-19): (c) qutrit contractions, Pauli projections, complement bound

Let $\Pi_{\sigma Q}=\tfrac13\sum_{m=0}^2\bar\sigma^mQ^m$ with $Q^3=I$ and $\sigma\in\mu_3$. Split $Q=Q_S\otimes Q_r$, with $S$ the contracted sites. For a bra $\bra\beta$ on $S$ put $c_m=\bra\beta Q_S^m\ket{T_3^{\otimes\lvert S\rvert}}$. Then
$$\bra\beta_S\,\Pi_{\sigma Q}\,T_3^{\otimes n}=\tfrac13\,g_\sigma(Q_r)\,T_3^{\otimes(n-\lvert S\rvert)},\qquad g_\sigma(t)=\sum_mc_m(\bar\sigma t)^m .$$
**Key fact (Proved).** If $c_m=c_0\,\omega^{q(m)}$ with $q$ quadratic in $m\in\mathbb F_3$ with **nonzero** $m^2$-coefficient (equivalently $c_2\ne c_1^2/c_0$), then $g_\sigma(t)$ for $t\in\mu_3$ is a Gauss sum: $\lvert g\rvert=\sqrt3\lvert c_0\rvert$, with phase $\omega^{(\text{quadratic in }\log_\omega t)}$. So $g_\sigma(Q_r)=\sqrt3\,c_0\,U$ with $U$ a Clifford (a quadratic phase of the eigenvalue of a Pauli). If instead $q$ is linear, $g$ is $3c_0$ times a single eigenprojector of $Q_r$.

**Lemma 3.1 (qutrit $XX^{-1}$-contraction, Proved).** Let $Q_S=X^{v}$ on $S$ with $\sum_{i\in S}v_i\equiv0\pmod 3$. By Lemma 1.1, $c_m=\xi^{\lvert y-mv\rvert-\lvert y\rvert}\in\mu_3$ for $\bra\beta=\bra y$. Two instances:
- $S=\{j,k\}$, $v=(1,2)$, $y=00$: $y-v=(2,1)$ and $y-2v=(1,2)$, so $c=(1,\omega,\omega)$. This is nondegenerate ($\omega\ne\omega^2$). Check: $g(1)=1+2\omega=i\sqrt3$ and $g(\omega)=g(\omega^2)=2+\omega^2=\sqrt3e^{-i\pi/6}$, with ratio $\omega$.
- $S=\{j,k,l\}$, $v=(1,1,1)$. Here $y=000$ gives $c=(1,\omega^2,\omega)$, which is **degenerate** ($g=3\delta_{t=\omega}$, a projector). But $y=100$ gives $y-v=(0,2,2)$ and $y-2v=(2,1,1)$, so $c=(1,\omega,\omega)$, nondegenerate.

Hence $\bra y_S\Pi_{\sigma Q}T_3^{\otimes n}=\tfrac1{\sqrt3}\,U\,T_3^{\otimes(n-\lvert S\rvert)}$ with $U$ Clifford. For $X$-type pairs with equal exponents ($v=(1,1)$, $\lvert v\rvert=2$) the ratios lie in $\xi^{-2}\mu_3$, not in $\mu_3$. This is the qutrit version of "only $XX$ works": the good pairs are $X\otimes X^{-1}$, and the good triples are $X^{\otimes3}$.

**Lemma 3.2 ($Z$-site contractions, Proved).**
1. **In-support $Z^c$ site $i$ plus an out-of-support site $o$.** Take the stabilizer bra $\bra\beta=\sum_a\bra{a,-a}$, supported on the line $x_i+x_o\equiv0$. On that line $\xi^{x_i+x_o}=\omega^{[a\ne0]}=\omega^{a^2}$. So $c_m=\sum_a\omega^{a^2+cma}=G\,\omega^{-c^2m^2}$ (complete the square; $4^{-1}=1$ in $\mathbb F_3$), with $G$ the Gauss sum. This is nondegenerate.
2. **Two $Z$-sites with opposite exponents** $Z^c\otimes Z^{-c}$. Use the same bra: $c_m=\sum_a\omega^{a^2+2cma}$, also nondegenerate. Two $Z$-sites with **equal** exponents give constant $c_m$, i.e. a projector.

**Lemma 3.3 (Pauli projections of $T_3^{\otimes n}$, Proved).** Put the Pauli $Q\ne I$ in normal form (entry 1). Then $\chi(\Pi_{\sigma Q}T_3^{\otimes n})\ge\chi(n-2)$, except in these cases:
- (E1) the non-$Z$ sites all have equal $X$-exponents, and there are $w\ge3$ of them. The $Z$-sites, if any, all have equal exponents, and there are none outside the support. Then the bound is $\ge\chi(n-3)$ (Lemma 3.1, triple). It is also $\ge\chi(\Phi_{n-1})$ if $3\nmid w$.
- (E2) $Q$ has full weight, its $Z$-part has all exponents equal, and it has at most 2 non-$Z$ sites with equal exponents. Then the bound is $\ge\chi(\Phi_{n-1})$. The pure-$Z$ case $Q=Z^{c\mathbf 1}$ gives exactly $\chi(\Phi_{n-1})$, since the projections are the slices.

*Proof.* The cases:
- A $Z$-site in the support and weight $<n$: Lemma 3.2(1).
- Two $Z$-sites with opposite exponents: Lemma 3.2(2).
- Two non-$Z$ sites with opposite exponents: Lemma 3.1. Three non-$Z$ sites with equal exponents: triple contraction.
- Weight $w<n$ with all sites non-$Z$ and $w\le2$: the projection is $(\Pi Q_ST^{\otimes w})\otimes T^{\otimes(n-w)}$, of rank $\ge\chi(n-w)$.
- **Galois for non-commuting $Q$.** If $Z^{\otimes n}Q=\omega^kQZ^{\otimes n}$ with $k\ne0$ (that is, $\sum v_i\not\equiv0$), write $\Pi_{\sigma Q}T=\sum_s\xi^s\Pi_{\sigma Q}\tilde A_s$. The projected terms are $\mathbb Q(\omega)$-rational, so Lemma 2.1 puts $\Pi_{\sigma Q}\tilde A_s$ in their span. Then $\Pi_s\Pi_{\sigma Q}\tilde A_s=\tfrac13\tilde A_s$, because $Q^m$ moves slice $s$ to slice $s+km$. So the rank is $\ge\chi(\Phi_{n-1})$.

In (E2), $\sum v_i\in\{b,2b\}\not\equiv0$. $\square$

**Theorem 3.4 (complement bound, Proved).** Let $T_3^{\otimes n}=A+B$ with $A$ fixed by a signed Pauli. Then
$$\chi(B)\ge\pi_3(n):=\min\{\chi(n-3),\chi(\Phi_{n-1})\}.$$

*Proof.* $\Pi_{\sigma'Q}T=\Pi_{\sigma'Q}B$ for $\sigma'\ne\sigma$, then Lemma 3.3. $\square$

**Remark 3.5 (the complement bound is asymptotically vacuous for qutrits; Heuristic but robust).** Suppose $\chi(n)\approx C\mu^n$ with $\mu\le\sqrt3$. Then $\chi(n-3)\approx\mu^{-3}\chi(n)\approx0.19\,\chi(n)$, and $\chi(\Phi_{n-1})\ge\chi(n)/3$. Even the best possible version ($\ge\chi(n-2)=\chi(n)/3$) asks a term with savings $d$ to satisfy $1-\mu^{-d}\ge\mu^{-2}$, i.e. $\mu^{-d}\le2/3$. For $\mu=\sqrt3$ this holds already at $d=1$ ($0.577$). **So, unlike for qubits, where it forces $d\ge4$, the complement bound cannot cap any qutrit pattern asymptotically.** It only acts through exact small values. This is because every contraction eats 2 or 3 qutrits, while $\sqrt3^{\,2}=3$ matches the Galois degree.

## Entry 4 (2026-09-19): (a) the qutrit heterogeneous recursion and its winning patterns

Proposition 1.1 of the README carries over verbatim: stabilizer maps have stabilizer Choi states. If $T_3^{\otimes n}=\sum_jF_j(T_3^{\otimes m_j})$ with savings $d_j=n-m_j$, then $\chi(N+n)\le\sum_j\chi(N+m_j)$, and $\chi(N)=O(\lambda^N)$ with $\sum_j\lambda^{-d_j}=1$. The exponent is $\alpha=\log_3\lambda$. **Win** (beat $\alpha=1/2$) iff $\sum_j3^{-d_j/2}<1$. The weights are $3^{-d/2}=0.577,0.333,0.192,0.111,0.064,0.037$ for $d=1..6$.

**Known values.** $\chi(0..2)=1,3,3$; $6\le\chi(3)\le8$; $5\le\chi(4)\le9$ (by Cor 2.3 plus the rank-9 product; heat-bath evidence says 9); $\chi(5)\le18$.

**Winning patterns that pass the counting test** ($\chi(n)\le\sum\chi(n-d_j)$):
- $n=2$: $\{1,2\}$ (weight $0.910$; qutrit Fibonacci, $\lambda=\varphi$, $\alpha=\log_3\varphi=0.438$).
- $n=3$ (needs $\chi(3)=6$, or $\le7$ for the third pattern):
  - $\{1,2\}$ ($3+3$);
  - $\{2,2\}$ ($3+3$, weight $0.667$, $\lambda=\sqrt2$, $\alpha=0.315$);
  - $\{2,2,3\}$ ($3+3+1$, weight $0.859$, $\lambda=\varphi$, $\alpha=0.438$);
  - $\{2,3,3,3\}$ ($3+1+1+1$, weight $0.910$, $\lambda\approx1.672$, $\alpha\approx0.468$).
  
  $\{1,3\},\{1,3,3\},\{2,3\},\{2,3,3\},\{3^k\}$ fail counting, and $\{2,2,2\}$ is a tie.

Images of $T_3$ are exactly the **Pauli triples** $F(T_3)=\sum_j\xi^j\mu_jP^ja$ (normal form $F(v)=C(v\otimes\ket{00})$). Images of $1$ are rays. So at $n=3$ the patterns $\{2,2\},\{2,2,3\},\{2,3,3,3\}$ are "$T_3^{\otimes3}$ = $p$ triples + $q$ rays" with $(p,q)=(2,0),(2,1),(1,3)$. **$(2,0)$ is excluded by round 16 (`triples.py 3`, exhaustive).** $(2,1)$ and $(1,3)$ are open.

**Proposition 4.1 (qutrit Fibonacci dies at $n=2$, Proved).** $T_3^{\otimes2}\ne F(T_3)+s$ for every stabilizer map $F:\mathbb C^3\to(\mathbb C^3)^{\otimes2}$ and ray $s$.

*Proof.* If $F$ is not injective on the relevant part, then $F(T_3)$ is a ray and $\chi(2)\le2$, a contradiction. Otherwise $F(\mathbb C^3)=E$ is the $+1$ eigenspace of a signed Pauli $Q$ (3-dimensional). Let $V=\mathrm{span}\{\tilde A_0,\tilde A_1,\tilde A_2\}$. By Lemma 2.1, $V\subseteq E+\mathbb Cs$, so $U=V\cap E$ has dimension $\ge2$. Also $V$ is $Z^{\otimes2}$-invariant.

If $Z^{\otimes2}Q=\omega^kQZ^{\otimes2}$ with $k\ne0$, then $Z^{\otimes2}U\subseteq V$ lies in a different eigenspace of $Q$ than $U$. But two 2-dimensional subspaces of the 3-dimensional $V$ meet, a contradiction.

So $Q=X^vZ^u$ with $v\in\{(0,0),(1,2),(2,1)\}$, and $U$ is spanned by $Z^{\otimes2}$-eigenvectors, i.e. by two slices. So $Q$ fixes two slices as rays with the same eigenvalue. Check the three shapes:
- $Q=Z^u$ fixes a 3-point slice only if $u\propto(1,1)$, and then the eigenvalues $\omega^{cs}$ differ between slices.
- $Q=(X\otimes X^{-1})Z^u$ acts on slice $s$ as the diagonal $\omega^{u\cdot x+[x_1=0]+2[x_2=2]}$ (Lemma 1.1). On the line $x_2=s-x_1$ its $x_1^2$-terms cancel, and its linear coefficient is $u_1-u_2+s+1$. So it fixes slice $s$ iff $u_1-u_2\equiv-(s+1)$, which holds for exactly one $s$.
- The case $v=(2,1)$ is the inverse.

Contradiction. $\square$

**What stays open.**
- Fibonacci at $n=3$ ($T_3^{\otimes3}=F_1(T_3^{\otimes2})+F_2(T_3)$).
- $(p,q)=(2,1),(1,3)$ at $n=3$.

The qubit-style tools do not decide these. Every Pauli projection of $T_3^{\otimes3}$ that a term can see has rank $\le3$: for instance, weight-1 and $Z_1Z_2^{-1}$ projections are $\ket s\otimes T^{\otimes2}$ and $\sigma_2(T_3)\otimes T_3$, both of rank exactly 3. So complements of size $\ge3$ pass every projection test (Remark 3.5 in miniature).

## Entry 5 (2026-09-19): (d) gadgets, the pure/mixed calculus, concrete targets

**Proposition 5.1 (pure terms in the $K$-gluing save a qutrit, Proved).** Round 16's gluing is $T_3^{\otimes(n+b)}\propto\bra\beta_{(x_n,y_1)}(T_3^{\otimes n}\otimes K_{b+2})$ with $\bra\beta=\sum_y\omega^{-[y\ne0]}\bra{-y}\bra y$. Take a decomposition of $K_{b+2}$ with $p$ terms entangled across $y_1$ ("mixed") and $q$ terms of the form $\varphi_{y_1}\otimes k'$ ("pure"). A pure term gives $(\langle\beta\vert\varphi\rangle)_{x_n}T^{\otimes n}\otimes k'=(\text{nonzero scalar})\,T^{\otimes(n-1)}\otimes k'$, since $\langle\beta'\vert T_3\rangle\ne0$ for every stabilizer bra ($1,\xi,\xi^2$ are $\mathbb Q(\omega)$-independent). So this is a heterogeneous recursion with pattern $\{b^p,(b+1)^q\}$:
$$p\lambda^{-b}+q\lambda^{-(b+1)}=1,\qquad\text{win}\iff p+q/\sqrt3<3^{b/2}.$$
A pure term costs $1/\sqrt3=0.577$ of a mixed one. For qubits the ratio is $0.76$. **This is the one place where qutrits are more generous than qubits.** More generally, any identity $T_3^{\otimes(b+1)}=(p\text{ triples})+(q\text{ rays})$ gives the same pattern (images of $T_3$ are Pauli triples).

**Lemma 5.2 (fibre bound, Proved).** Let $q_c$ be the number of pure terms with $\varphi=\ket c$. The $Z$-fibre is $\Pi_{y_1=c}K_{b+2}=\ket c\otimes(\text{slice of }T_3^{\otimes(b+1)})\cong\Phi_b$, and pure terms with $c'\ne c$ vanish on it. So
$$p+q_c\ge\chi(\Phi_b)\ \ \forall c .$$
For an $X$-basis pure term, the contraction $\bra{f_k}_{y_1}K_{b+2}=\sum_{x'}\omega^{\lceil\lvert x'\rvert/3\rceil+k\lvert x'\rvert}\ket{x'}\cong\Phi_{b+1}$. Here $\lceil m/3\rceil=\lfloor m/3\rfloor+[m\not\equiv0]$, and the correction is a function of the single $\mathbb F_3$-form $\sum x'$, hence Clifford. So the other terms must have rank $\ge\chi(\Phi_{b+1})$, and non-$Z$ pure terms are useless. (For the $XZ^j$ bases this is a Sketch, by the same computation.)

**Consequences.**
- **$b=2$ ($K_4\cong\Phi_3$) cannot win (Proved).** With $\chi(\Phi_2)=3$, $p\le2$ forces $q\ge3(3-p)$. The weight is then $2+\sqrt3$, $1+2\sqrt3$ or $3\sqrt3$, all $\ge3$. $(3,0)$ is the tie.
- **$b=3$ ($K_5\cong\Phi_4$, rank 6 known) wins iff some rank-6 decomposition has $\ge2$ terms that are $Z$-products on one common qutrit.** The feasible shapes with $p+q=6$ and $p+q_c\ge3$:

| $(p,q)$ | weight $p+q/\sqrt3$ | $\alpha$ |
|---|---|---|
| $(2,4)$ | $4.31$ | $\approx0.451$ |
| $(1,5)$ | infeasible ($q_c\ge2$ needs $q\ge6$) | |
| $(3,3)$ | $4.73$ | $\approx0.474$ |
| $(4,2)$ | $5.155$ | $\approx0.498$ |

  Also rank 7 with $(2,5)$ gives $4.89$. The bar is $3^{3/2}=5.196$. In the $\Phi_4$ picture (eliminate $x_5=y_1$), "pure on $y_1$" means the term's stabilizer group contains $Z^{\otimes4}$, i.e. its support lies in one hyperplane $\sum x\equiv c$.
- Rigidity when $q_c=1$: fibre $c$ is then an **optimal** rank-3 decomposition of a $\Phi_3$-fibre, one of exactly 3 (round 16). So the shape $(2,4)$ with $(q_0,q_1,q_2)=(2,1,1)$ forces the two mixed terms to project onto members of the 3 optimal decompositions in two different fibres, and to be Pauli-related between the fibres. This is a finite hand check once the 3 decompositions of $\Phi_3$ are written out. I did not have them explicitly: they are stored as binary files, and reading those would need computation.
- **$n=3$ targets (heterogeneous, not from $K$):** $T_3^{\otimes3}=2$ triples $+1$ ray ($\alpha=\log_3\varphi=0.438$), or $1$ triple $+3$ rays ($\alpha\approx0.468$). **$n=4$:** $T_3^{\otimes4}=1$ triple $+7$ rays ($\alpha\approx0.493$), $2+5$, or $3+3$.
- **A cheap hand kill** of the naive grouping: $T_3^{\otimes2}$ is not a triple, since otherwise $\chi(n+1)\le\chi(n)$, contradicting $\chi(3)\ge6$. Also no three of the nine product rays $\tilde A_s\otimes\tilde A_{s'}$ of $T_3^{\otimes4}=T_3^{\otimes2}\otimes T_3^{\otimes2}$ with coefficients $1,\xi,\xi^2$ form a triple: $\tilde A_1\ne\mu P\tilde A_0$ for $P\in\{X_2Z^u,X^{(2,2)}Z^u\}$, checked by hand on the 3-point supports. The inconsistent equations were $u_2-u_1\equiv2$ vs $u_1\equiv u_2$. So triples must be genuinely new vectors, not regroupings of the carry decomposition. (Lemma 2.4 kills the simplest ansatz $F\ket j=\ket j\otimes\xi^j\tilde A_j$ at $n=3$.)

## Verdict

- **Proved (new).**
  - Qutrit shift lemma: $X^vT_3^{\otimes n}=\xi^{-\lvert v\rvert}C_vT_3^{\otimes n}$, with $T_3$ the $\xi^{-1}$-eigenvector of the Clifford $M=D^{-1}X$.
  - Galois span lemma over $\mathbb Q(\omega)$, with $\chi(T_3)=3$ and **$\chi(T_3^{\otimes n})\ge\chi(\Phi_{n-1})+2$**.
  - Qutrit contractions: good pairs are $X\otimes X^{-1}$ (bra $\bra{00}$), good triples $X^{\otimes3}$ (bra $\bra{100}$, not $\bra{000}$), and $Z$-pairs/in-out via the bra $\sum_a\bra{a,-a}$ (Gauss sums).
  - Every Pauli projection has rank $\ge\min(\chi(n-3),\chi(\Phi_{n-1}))$, and $\ge\chi(n-2)$ outside two explicit exceptions; the complement bound follows.
  - **Qutrit Fibonacci $\{1,2\}$ is impossible at $n=2$.**
  - $K_4$ gluing with pure terms cannot win.
- **Structural (Heuristic, robust):** the complement bound is asymptotically vacuous for qutrits, so no qubit-style cap exists. Qutrit patterns are limited only by exact small values.
- **Best lead (new mechanism, with rate formula):** pure/mixed $K$-gluing, $p+q/\sqrt3<3^{b/2}$. **A rank-6 decomposition of $K_5\cong\Phi_4$ with $\ge2$ terms supported in one hyperplane $\sum x\equiv c$ would give $\alpha\le0.498$, and $(2,4)$ would give $0.451$.** Also: $T_3^{\otimes3}=2$ triples $+1$ ray ($0.438$) or $1$ triple $+3$ rays ($0.468$).
- **Small computations that settle things:**
  1. Scan the stored $\Phi_4$ rank-6 solutions (and a re-run with a pure-term bias) for terms with $Z^{\otimes4}$ in their stabilizer group.
  2. Extend `triples.py 3` to "2 triples + 1 ray" and "1 triple + 3 rays".
- **Confidence:** lemmas 90–95%; Prop 4.1 85%; that the $K_5$ pure-term shape exists: 15%.
