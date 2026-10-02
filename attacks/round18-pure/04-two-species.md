# Route 04: multi-species recursions (pure math, no computation)

Started 2026-09-19. Conventions of `00-brief.md`: $\ket T=\ket0+\omega\ket1$, $\omega=e^{i\pi/4}$, $\chi(n)=\chi(T^{\otimes n})$.

## Plan

1. Pin down the auxiliary species exactly: $\phi$ (from $\Pi_{+XX}T^{\otimes2}$), $\phi'$ (from $\Pi_{+ZX}T^{\otimes2}$), and whatever other one-qubit states arise from Pauli projections / stabilizer contractions of $T^{\otimes k}$, $k\le3$. Bloch vectors, Clifford orbits, fields of definition.
2. Set up the multi-species recursion formalism: families $\psi_{\mathbf a}=\bigotimes_s\sigma_s^{\otimes a_s}$, identities $\psi_{\mathbf a}=\sum_jF_j(\psi_{\mathbf a-\mathbf d_j})$, rate = growth of the resulting system (Perron root / joint spectral radius). State the transfer lemma.
3. Hand ranks: $\chi(\phi)$, $\chi(\phi^{\otimes2})$, $\chi(\phi\otimes T)$, $\chi(\phi')$, ... via Galois / Bloch / support arguments.
4. Look for exact identities with good rates (a $\phi$-analogue of $\mathrm{cat}_6$, conversions $\phi\to T$). Check against route 05 (catalysis caps) and route 14 / verifier B (symmetric-piece caps, F-cat).
5. Try to prove a cap: any multi-species system whose species are images of $T$-powers has rate $\ge$ something.

## Log

### 2026-09-19, entry 1: the species from $T^{\otimes2}$ (Proved)

Weight-2 Pauli checks on $T^{\otimes2}=\ket{00}+\omega(\ket{01}+\ket{10})+i\ket{11}$ (all by hand):

- $-XX$: $\Pi_-T^{\otimes2}=\tfrac{1-i}2(\ket{00}-\ket{11})$, stabilizer.
- $+XX$: $\Pi_+T^{\otimes2}=\tfrac{1+i}2(\ket{00}+\ket{11})+\omega(\ket{01}+\ket{10})=\omega\big[\Phi^++\sqrt2\,\Psi^+\big]$ (normalised Bell states). The code $XX=+1$ has logical basis $\Phi^+,\Psi^+$ ($\bar Z=Z_1Z_2$, $\bar X=X_1$), so the logical state is
$$\phi\propto\ket0+\sqrt2\ket1,\qquad \text{Bloch }(\tfrac{2\sqrt2}3,0,-\tfrac13).$$
- $\pm ZX$: $Z_1X_2T^{\otimes2}$ has amplitudes $\omega,1,-i,-\omega$ on $00,01,10,11$. So $\Pi_+T^{\otimes2}=\tfrac{1+\omega}2\ket0\ket{+}'+\tfrac{\omega-i}2\ket1\ket{-}'$ (unnormalised $\ket\pm'=\ket0\pm\ket1$), logical ratio $\omega\tfrac{1-\omega}{1+\omega}=\omega(-i\tan\tfrac\pi8)=\bar\omega\tan\tfrac\pi8$:
$$\phi'\propto\ket0+\bar\omega(\sqrt2-1)\ket1=\cos\tfrac\pi8\ket0+\bar\omega\sin\tfrac\pi8\ket1,\qquad\text{Bloch }(\tfrac12,-\tfrac12,\tfrac1{\sqrt2}).$$
  The sign $-ZX$ gives Bloch $(-\tfrac12,\tfrac12,-\tfrac1{\sqrt2})=-\text{Bloch}(\phi')$, which is the image of $\phi'$ under the octahedral rotation $(x,y,z)\mapsto(y,x,-z)$. So it is the same species.
- $ZZ$: $\mathrm{cat}_2$ or $\Psi^+$, stabilizer. $XY$, $ZY$: reduce to $XX$, $ZX$ via $K=(X+Y)/\sqrt2$, $KT=T$.

So $T^{\otimes2}$ yields exactly **two new species**. Up to Clifford:
- $\phi$ (real, field $\mathbb Q(\sqrt2)$). It is **not** a Clifford+T state: normalising it needs $\sqrt3\notin\mathbb Z[\tfrac1{\sqrt2},i]$. It is reachable only through postselection.
- $\phi'=T_{\rm gate}^\dagger\ket H$, the $H$-type state rotated by $\pi/8$ about $Z$. This one is Clifford+T with T-count 1 on top of $\ket H$.

Neither is $H$-type (two Bloch coordinates $\pm1/\sqrt2$) or $F$-type (all three $\pm1/\sqrt3$).

**Trivial conversions (Proved).**
- Every species $\sigma$ satisfies $\sigma=c_1\,(\text{Clifford image of }T)+c_2\,(\text{stabilizer})$, because the space is 2-dimensional.
- $\phi$ and $\phi'$ are one-term images of $T^{\otimes2}$. For $\phi'$ this is $Z$-spider merging of $\ket H\otimes T$.
- A one-qubit stabilizer map sends $T$ only to Clifford images of $T$ or to stabilizer states, so neither $\phi$ nor $\phi'$ is a one-term image of $T$.

### 2026-09-19, entry 2: the multi-species rate formula, and nullity (Proved)

**Setting.** Species are one-qubit non-stabilizer states $\sigma_s$. Products are $\Psi_{\mathbf a}=\bigotimes_s\sigma_s^{\otimes a_s}$. An identity is
$$\Psi_{\mathbf a}=\sum_{j\le r}F_j(\Psi_{\mathbf b_j}),\qquad F_j\ \text{stabilizer maps}.$$

**Lemma 2.1 (stabilizer nullity is a one-term monotone).** Let $\nu(\psi)=n-\dim\mathrm{Stab}(\psi)$, where $\mathrm{Stab}$ is the group of signed Paulis fixing $\psi$ up to sign. Then $\nu(F(\psi))\le\nu(\psi)$ for every stabilizer map $F$ with $F(\psi)\ne0$. Also $\nu(\Psi_{\mathbf a})=\lvert\mathbf a\rvert$.

*Proof.* Clifford unitaries and adding $\ket0$ preserve $\nu$. For $\bra0_1$: let $G=\mathrm{Stab}(\psi)$ with $\dim G=s$. Then $\Pi_{Z_1}\psi$ is fixed by $\langle Z_1\rangle\cdot C_G(Z_1)$, which has dimension $\ge s$. Writing $\Pi_{Z_1}\psi=\ket0\otimes\psi''$, every Pauli fixing it is $P_1\otimes P'$ with $P_1\in\{I,Z\}$, so $\dim\mathrm{Stab}(\psi'')\ge s-1$ and $\nu(\psi'')\le\nu(\psi)$.

For the product: if $P=\bigotimes P_j$ fixes $\bigotimes u_j$, then each $u_j$ with $P_j\ne I$ is a Pauli eigenvector, hence a stabilizer state. So the group is trivial. $\square$

(This is the pure-state form of the Beverland–Campbell–Howard–Kliuchnikov nullity monotone. Route 05 used 2-adic valuations instead; the two do not overlap.)

**Consequence (Proved).** A **one-term** conversion $\Psi_{\mathbf b}\to T^{\otimes c}\otimes(\text{stab})$ needs $c\le\lvert\mathbf b\rvert$. A one-qubit magic species is worth *at most one* $T$ in a one-term conversion, whatever its origin: $\phi$ costs two $T$'s and returns at most one.

**Proposition 2.2 (rate of a multi-species system, Proved).** Suppose a family of identities $\Psi_{\mathbf a}=\sum_jF_j(\Psi_{\mathbf a-\mathbf d_j})$ is well-founded (some positive linear functional decreases), and log-weights $x_s\ge0$ satisfy $\sum_j2^{-\mathbf d_j\cdot x}\le1$ for every identity used. Then $\chi(\Psi_{\mathbf a})=O(2^{\mathbf a\cdot x})$.

This is a tropical LP. With the single weight $x_s\equiv x$ per unit of nullity, it is exactly the README's Proposition 1.1, with $T^{\otimes m_j}$ replaced by any product of nullity $m_j$.

**Corollary 2.3 (Proved).** The README's complement bound (Theorem 3.3) applies verbatim to multi-species identities with target $T^{\otimes n}$. A term $F_j(\Psi_{\mathbf b_j})$ with $\lvert\mathbf b_j\rvert\le n-2$ has $\ge2$ ancilla stabilizers.

So a multi-species system beats QPG only if one of the following holds:
- (i) some species product has **its own** rate below $\log_23/4$ per nullity unit, together with conversions that lose $o(1)$ nullity per unit; or
- (ii) some identity for $T^{\otimes n}$ is winning in nullity units. That is the README's open patterns, now with arbitrary species as inputs.

**The explicit two-species system from $T^{\otimes2}$ (Proved, negative).** The identities are:
- $T^{\otimes2}=\mathrm{stab}+\mathrm{enc}\,\phi$, nullity savings $\{2,1\}$;
- $T^{\otimes2}=\mathrm{enc}\,\phi'_++\mathrm{enc}\,\phi'_-$, savings $\{1,1\}$;
- $\phi=T+\mathrm{stab}$, savings $\{0,1\}$ (zero savings, so it is only a relabelling);
- $\phi\leftarrow T^{\otimes2}$ with one term.

The best Perron root uses no species at all ($\{2,2\}$ from $\chi(T^{\otimes2})=2$). $\{2,1\}$ gives $\lambda=\varphi$, and $\{1,1\}$ gives $\lambda=2$. More generally, from $T^{\otimes2}=\mathrm{stab}+\phi$ we get $\chi(T^{\otimes2n})\le\sum_k\binom nk\chi(\phi^{\otimes k})$. This beats QPG only if $2^{\alpha(\phi)}<\sqrt3-1<1$, which is impossible.

### 2026-09-19, entry 3: small ranks and a two-qubit product classification (Proved)

**Proposition 3.1.** Let $u,v$ be non-stabilizer one-qubit states. Then $\chi(u\otimes v)=2$ iff $u$ is an eigenvector of some non-scalar one-qubit Clifford $G$ with a non-stabilizer eigenvector, and $v$ is the matching partner (up to Clifford). Such $u$ are exactly the $H$-type (2-fold edge axes) and $F$-type (3-fold vertex axes) states. So for any other species, $\chi(u\otimes v)\ge3$ for **every** non-stabilizer $v$.

*Proof.* View a two-qubit vector as a $2\times2$ matrix $M$ (so $u\otimes v\mapsto uv^T$). A product stabilizer state is a rank-1 matrix $cd^T$ with $c,d$ stabilizer vectors. An entangled stabilizer state is $\propto C$, with $C$ a Clifford matrix.

Suppose $uv^T=s_1+s_2$.
- **Both terms products.** A rank-1 matrix that is a sum of two rank-1 matrices shares a row or column space with one of them. So $u$ or $v$ is a stabilizer vector.
- **$s_1=aC$ entangled, $s_2=b\,cd^T$ a product.** Then $C^{-1}uv^T=aI+b\,xd^T$ with $x=C^{-1}c$. Rank 1 forces $a+b\,d^Tx=0$, and then the column space is $\{y:d^Ty=0\}$. So $C^{-1}u$ is the bilinear complement of the stabilizer vector $d$, hence stabilizer, and so is $u$.
- **Both entangled.** Then $C_1^{-1}uv^T=aI+bG$ with $G=C_1^{-1}C_2$ Clifford and non-scalar. Rank 1 forces $-a/b$ to be an eigenvalue of $G$. The column space is the other eigenvector, so $u\propto C_1g$ with $g$ an eigenvector of $G$. The row space is a left eigenvector, which fixes $v$.

The eigenvectors of octahedral rotations are:
- 4-fold and Pauli axes: stabilizer;
- 2-fold edge axes: $H$-type;
- 3-fold axes: $F$-type. $\square$

**Table (Proved unless marked).**

| state | $\chi$ | reason |
|---|---|---|
| $\phi$, $\phi'$ | $2$ | one qubit |
| $\phi\otimes T$, $\phi'\otimes T$ | $3$ | $\ge3$ by Prop 3.1; $\le\chi(T^{\otimes3})$ (image) |
| $\phi^{\otimes2}$, $\phi'^{\otimes2}$ | $3$ | $\ge3$ by 3.1; $u^{\otimes2}=(\ket{00}+\alpha^2\ket{11})+\alpha(\ket{01}+\ket{10})$ |
| $\phi\otimes\phi'$ | $3$ or $4$ | $\ge3$ by 3.1; $\le4$ as an image of $T^{\otimes4}$ |
| $\sigma^{\otimes3}$, any $\sigma$ | $\le4$ | even and odd parts each have two weight classes, so each lies in the span of the two symmetric even (odd) stabilizer states $E$, $K$ |
| $\phi^{\otimes3}$ | $3$ or $4$ | contract one qubit, then 3.1 |

Consequence for the survivors in the README (Entry 4): the absorption question "$\chi(\varphi\otimes T^{\otimes4})\ge5$?" has the easy base case $\chi(\phi\otimes T)=3>\chi(T)+0$. But $\chi(T\otimes T)=2$ is the counterexample to naive absorption, and $\phi$ is not $H/F$, which is exactly why Prop 3.1 bites here and not there. The general case is not settled by this.

### 2026-09-19, entry 4: every species has its own "cat", and none beats $T$'s (Proved / cap)

**Lemma 4.1 (parity-cat gluing for an arbitrary species, Proved).** Let $u=u_\alpha=\ket0+\alpha\ket1$ with $\alpha\notin\{0,\infty\}$, and set $u'=Zu=u_{-\alpha}$. Define $P^{\pm}_m=u^{\otimes m}\pm u'^{\otimes m}$ (twice the even or odd part of $u^{\otimes m}$).
1. The one-link stabilizer bra $\bra{01}+\bra{10}$, i.e. $\langle\Phi^+\rvert(I\otimes X)$, satisfies $v^TXw$ with $u^TXu=2\alpha$, $u'^TXu'=-2\alpha$, $u^TXu'=u'^TXu=0$. Hence
$$(\bra{01}+\bra{10})\,(P^s_a\otimes P^t_b)=2\alpha\,P^{-st}_{a+b-2},\qquad(\bra{01}+\bra{10})\,(u\otimes P^-_b)=2\alpha\,u^{\otimes(b-1)} .$$
2. $\chi(P^-_4)\le2$ for **every** $\alpha$. The odd part has weight values $\alpha,\alpha^3$ at $w=1,3$. The odd stabilizer states $\sum_{w\ \mathrm{odd}}\ket x$ and $\sum_{w\ \mathrm{odd}}i^{w}\ket x$ have values $(1,1)$ and $(i,-i)$. Solve $a+bi=\alpha$, $a-bi=\alpha^3$.

**Corollary 4.2 (Proved; probably folklore).** For every one-qubit state $\sigma$: $\chi(\sigma^{\otimes(2k+1)})\le2^{k+1}$, so $\alpha(\sigma)\le\tfrac12$. For $T$ this is the $\mathrm{cat}_4$ rate.

*Proof.* Chain-glue $k$ copies of $P^-_4$. The signs stay $-$, since $-(-1)(-1)=-1$. This gives $P^-_{2k+2}$ with rank $\le2^k$. Then glue one $\sigma$ onto it (rank 2). $\square$

**Cap on the "better intrinsic rate" hope (Proved, by combining known results).** Take any family built from symmetric pieces $P=\sum_sc_su_s^{\otimes m}$ with symmetric stabilizer decompositions and tight gluing, with **arbitrary** non-stabilizer species points. By route 14, Theorem 7, it has rate $\ge\log_23/4$. By verifier B's classification of the equality case, equality holds only for the antipodal $H$-pair ($\mathrm{cat}_6$) and the antipodal $F$-pair ($F$-$\mathrm{cat}_6$).

For our species this is strict:
- For the pair $\{\phi,Z\phi\}$ we get $p=\alpha\alpha'=-2\notin\mu_4$, so the $Z$-GHZ pair never merges. At $m=6$, $\chi_{\rm sym}\ge4$ and the rate is $\ge\tfrac12$.
- For the antipodal pair of $\phi'$, the point is neither $H$ nor $F$, so it is also not an equality case.

So **no species has a symmetric cat-analogue with a better ratio than $\mathrm{cat}_6$.** The best any species achieves symmetrically is $\log_23/4$ ($H$, $F$) or $\ge\tfrac12$ (all others).

**$F$ does not convert to $T$ by one term (Proved).** Every stabilizer-map image of $\ket F^{\otimes a}\otimes T^{\otimes b}$ with $b=0$ has amplitudes in $\mathbb Q(\zeta_{12})$ up to a global scalar. $T^{\otimes c}$ has the amplitude ratio $\omega$, and $\sqrt2\notin\mathbb Q(\zeta_{12})$. For many-term identities, the Galois span lemma (README 2.1), run over $K=\mathbb Q(\zeta_{12})$ with $[K(\omega):K]=2$, shows that any $K$-rational span containing $T^{\otimes n}$ contains $\mathrm{cat}_n$ and $D_n$. So $F$-units face exactly the same joint-rank problem as stabilizer units. $F$-cat has the same symmetric rate as $\mathrm{cat}_6$, and there is no route by which it could win on conversion.

### 2026-09-19, entry 5: where a multi-species win would have to live (Heuristic)

By Lemma 2.1, one-term conversions never increase nullity. By Cor 2.3, the complement bound holds for species inputs. So a multi-species win is a **many-term** identity
$$T^{\otimes n}=\sum_jF_j(\Psi_{\mathbf b_j})$$
that is winning in nullity units. At $n=6$ this is the README's four survivors $\{4,5,5\}$, $\{4,4,5\}$, $\{3,5,5\}$, $\{4,5,6,6\}$, but with the $T^{\otimes2}$ / $T^{\otimes3}$ inputs replaced by any nullity-2 or nullity-3 product ($\phi\otimes T$, $\phi^{\otimes2}$, $\phi'\otimes T$, ...).

This **enlarges** the search space of those survivors, since a nullity-$m$ input need not be a $T$-power. But it does not change the counting test, and there it only hurts:
- every nullity-2 product other than $H$/$F$ partner pairs has $\chi\ge3>2=\chi(T^{\otimes2})$ (Prop 3.1);
- every nullity-1 input has $\chi=2$.

So species inputs make each term's own cost weakly worse, and the only possible gain is geometric (better complements). I found no mechanism for that.

## Verdict

- **Best outcome (Proved): the multi-species idea is a relabelling, capped on every front I could formalise.**
  1. $T^{\otimes2}$ gives exactly two new species, $\phi\propto\ket0+\sqrt2\ket1$ and $\phi'=T^\dagger_{\rm gate}\ket H$ (entry 1).
  2. Nullity is a one-term monotone (Lemma 2.1). So no species is worth more than one $T$ in a one-term conversion, and the multi-species Perron system (Prop 2.2) is the README's heterogeneous recursion in nullity units. The complement bound carries over.
  3. The explicit $\{T,\phi,\phi'\}$ system has Perron root $\ge\sqrt2$, which is worse than QPG.
  4. **Every** species has a parity-cat that glues with the bra $\bra{01}+\bra{10}$, giving $\alpha(\sigma)\le\tfrac12$ for all one-qubit states (Cor 4.2). But symmetric cat-analogues beat $\tfrac12$ only for $H$ and $F$, and never beat $\log_23/4$ (route 14 Thm 7 plus verifier B).
  5. $F$ cannot convert to $T$ by one term ($\sqrt2\notin\mathbb Q(\zeta_{12})$).
  6. Two-qubit products: $\chi(u\otimes v)=2$ iff $u,v$ are an $H$/$F$ eigen-partner pair (Prop 3.1). This gives $\chi(\phi\otimes T)=\chi(\phi^{\otimes2})=3$.
- **Status and confidence.**
  - Lemma 2.1, Prop 3.1, Lemma 4.1 and Cor 4.2: 90–95%.
  - The cap statements rely on route 14 and verifier B: 85%.
  - That a multi-species recursion beats QPG: under 3%.
- **What small computation would settle more:**
  - $\chi(\phi\otimes\phi')$ and $\chi(\phi^{\otimes3})$ (each 3 or 4);
  - the README survivors with species inputs, i.e. round-13 $\nu$ machinery with nullity-2 product units;
  - $\chi(\phi\otimes T^{\otimes4})\ge5$ (the README's absorption question).
