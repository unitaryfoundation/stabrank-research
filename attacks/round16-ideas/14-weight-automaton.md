# Route 14: a closed algebra of weight-periodic states (2026-09-19)

Notation: $\psi^{(m)}_g=\sum_{x\in\mathbb F_2^m}g(\lvert x\rvert)\ket x$, $g$ a function on $\{0,\dots,m\}$ (often $8$-periodic). $T^{\otimes m}=\psi_{\omega^w}$, $\mathrm{cat}_m=\psi_{[w\ \mathrm{even}]\omega^w}$.

## Plan

1. Compute the gluing rule for weight functions: $\langle\Phi\rvert$-contraction of one qubit of $\psi^{(a)}_g$ with one of $\psi^{(b)}_h$; also $\bra0,\bra1,\bra+$ and multi-qubit links.
2. Characterise when the glued state is again a function of the total weight (the "closure" condition) — this is the heart of the route.
3. Identify the closed families; compute their small-$m$ symmetric ranks by hand with the 18 rays; get the matrix recursion and its joint spectral radius.
4. Decide whether any family beats $\log_23/4$; if not, prove a barrier for this family of constructions.

## Progress log

### 2026-09-19, step 1: weight functions are Waring sums (Proved)

For $\alpha\in\mathbb C$ put $u_\alpha=\ket0+\alpha\ket1$ and $u_\infty=\ket1$. Then $u_\alpha^{\otimes m}=\sum_x\alpha^{\lvert x\rvert}\ket x=\psi^{(m)}_{\alpha^w}$. Hence for an $8$-periodic $g$ with discrete Fourier expansion $g(w)=\sum_{\alpha\in\mu_8}\hat g(\alpha)\alpha^w$,
$$\psi^{(m)}_g=\sum_{\alpha\in\mu_8}\hat g(\alpha)\,u_\alpha^{\otimes m},$$
a *Waring decomposition* (symmetric tensor rank decomposition) of the symmetric tensor $\psi_g\in\mathrm{Sym}^m(\mathbb C^2)$ with points in $\mu_8$. Endpoint corrections are the points $u_0^{\otimes m}=\ket{0^m}$ and $u_\infty^{\otimes m}=\ket{1^m}$. Every symmetric state is a Waring sum; the weight-periodic ones are those whose points lie on the equator $\{u_\alpha:\alpha\in\mu_8\}$ (plus the poles).

- $T^{\otimes m}=u_\omega^{\otimes m}$ (one point), $\mathrm{cat}_m=\tfrac12(u_\omega^{\otimes m}+u_{-\omega}^{\otimes m})$ (two antipodal H-type points), $Q_m:=\psi_{\omega^w[4\mid w]}=\tfrac14\sum_{c}u_{\omega i^c}^{\otimes m}$ (all four magic equator points).
- **The 18 symmetric stabilizer rays are exactly the Waring sums with at most two points taken from the six octahedron vertices $O=\{u_0,u_\infty,u_{\pm1},u_{\pm i}\}$, two points only if antipodal with ratio in $\mu_4$:** 6 products $a^{\otimes m}$, $a\in O$, and 12 GHZ states $a^{\otimes m}+\lambda\bar a^{\otimes m}$ ($\bar a$ antipode, 3 axes, $\lambda\in\mu_4$). Check (by hand): $(-1)^{\binom w2}=\tfrac{1-i}2i^w+\tfrac{1+i}2(-i)^w$ (values $1,1,-1,-1$ at $w=0..3$), so the all-weight $d=1$ family is $i^{cw}(-1)^{\binom w2}$ = GHZ on the axis $\{u_{i^{c+1}},u_{i^{c-1}}\}$; $E_m=\tfrac12(u_1^{\otimes m}+u_{-1}^{\otimes m})$ ($X$-GHZ), $K_m=\tfrac12(u_i^{\otimes m}+u_{-i}^{\otimes m})$ ($Y$-GHZ), $\ket{0^m}+\lambda\ket{1^m}$ ($Z$-GHZ).

**Lemma 1 (Vandermonde).** Powers $p_1^{\otimes m},\dots,p_n^{\otimes m}$ of pairwise non-proportional $p_j\in\mathbb C^2$ are linearly independent iff $n\le m+1$. (Homogeneous Vandermonde.)

**Corollary 2 (the mod-4 wall in Waring language).** If $P=\sum_{s=1}^kc_su_s^{\otimes m}$ with $k$ distinct non-stabilizer points, all $c_s\ne0$, has a decomposition into $r$ symmetric stabilizer rays, then expanding the rays gives $P=\sum_{a\in O}d_aa^{\otimes m}$, a nontrivial relation among $k+\lvert\mathrm{supp}\,d\rvert$ distinct points, so
$$m+2\le k+\lvert\mathrm{supp}\,d\rvert\le k+\min(6,2r).$$
In particular $m\le k+4$ and $\chi_{\rm sym}(P)\ge\lceil(m+2-k)/2\rceil$. For $k=1$ ($T^{\otimes m}$) this is $m\le5$, for $k=2$ ($\mathrm{cat}_m$) $m\le6$: round 15's Theorem 3 is Lemma 1. At $m=k+4$ the relation among the $m+2$ points is unique up to scale, so the ratios $c_s/c_t$ are *forced* (this is the "structural, not numerical luck" remark of round 15).

### 2026-09-19, step 2: the gluing rule and its closure (Proved)

**Gluing in Waring coordinates.** Let $P=\sum_sc_su_s^{\otimes a}$, $P'=\sum_tc'_tv_t^{\otimes b}$ and contract $l$ qubits of each with a stabilizer bra $\langle\Phi\rvert$ on $2l$ qubits. Writing $G_{st}=\langle\Phi\vert u_s^{\otimes l}\otimes v_t^{\otimes l}\rangle$,
$$\langle\Phi\rvert(P\otimes P')=\sum_{s,t}c_sc'_tG_{st}\;u_s^{\otimes(a-l)}\otimes v_t^{\otimes(b-l)}.$$
For $l=1$, $\langle\Phi_\lambda\rvert=\langle00\rvert+\lambda\langle11\rvert$ and equator points this is the prompt's formula $G(u,v)=g(u)h(v)+\lambda g(u+1)h(v+1)$ with $G_{\alpha\beta}=1+\lambda\alpha\beta$.

**Proposition 3 (when is the glued state again weight-periodic).** Let $g,h$ be $8$-periodic with Fourier supports $A,B\subseteq\mu_8$ and $a-1\ge\lvert A\rvert$, $b-1\ge\lvert B\rvert$. The $\langle\Phi_\lambda\rvert$-gluing is a function of $\lvert x\rvert+\lvert y\rvert$ iff $\hat g(\alpha)\hat h(\beta)(1+\lambda\alpha\beta)=0$ for all $\alpha\ne\beta$. If $\lvert A\rvert,\lvert B\rvert\ge2$ this forces $A=B=\{\alpha,\alpha'\}$ with $\alpha\alpha'=-\lambda^{-1}$, and then $\widehat{g*h}(\alpha)=\hat g(\alpha)\hat h(\alpha)(1+\lambda\alpha^2)$.
*Proof.* $G(u,v)=\sum M_{\alpha\beta}\alpha^u\beta^v$ is a function of $u+v$ iff $G(u+1,v)=G(u,v+1)$ on the grid, i.e. $\sum M_{\alpha\beta}(\alpha-\beta)\alpha^u\beta^v=0$ for $0\le u\le a-2$, $0\le v\le b-2$; by Lemma 1 (one variable at a time) the functions $\alpha^u\beta^v$ are independent there, so $M_{\alpha\beta}=0$ for $\alpha\ne\beta$. If $\alpha_1\ne\alpha_2\in A$ and $\beta\in B$, then $\alpha_j\beta=-\lambda^{-1}$ for every $j$ with $\alpha_j\ne\beta$; so $B\subseteq\{\alpha_1,\alpha_2\}$ with $\alpha_1\alpha_2=-\lambda^{-1}$, symmetrically for $A$. $\square$

So **one-link gluing closes only two-point (GHZ-type) families** — the cat family is not one instance of a large algebra but essentially the only one. General stabilizer one-link forms: every entangled 2-qubit stabilizer bra is $\langle\Phi^+\rvert(I\otimes C)$, $C$ Clifford, and $G_{st}=u_s^{T}Cv_t$. On the Bloch sphere $u^T Cv=0$ iff $Cv$ is antipodal to $\bar u$ (complex conjugate = reflection $y\mapsto-y$). Since $x\mapsto-\bar x$ is the $\pi$-rotation about the $y$-axis (octahedral), a one-link form with $G$ diagonal nonsingular on $\{u,v\}$ exists iff some octahedral rotation swaps the Bloch vectors of $u$ and $v$, i.e. iff their bisector is a 2-fold octahedral axis (or they are antipodal).

**Corollary 4 (Proved).** For two H-type points (the 12 Clifford images of $T$, edge midpoints of the octahedron) the angle is $60,90,120$ or $180$ degrees; the gluable pairs are exactly $90^\circ$ ($T,ST$: $\alpha'=i\alpha$), $120^\circ$ and $180^\circ$ ($T,ZT$: cat). Only $90^\circ$ and $180^\circ$ pairs are simultaneously on a coordinate equator, i.e. weight-periodic in some Clifford frame; a $120^\circ$ pair is symmetric but not weight-periodic.

**Other gluings (Proved, one line each).** A one-qubit bra $\langle b\rvert$ maps $c_s\mapsto c_s\langle b\vert u_s\rangle$: $\bra0$ keeps $g$, $\bra1$ shifts $g(\cdot+1)$, $\bra+$ gives $g(w)+g(w+1)$. Since $\langle b\vert u\rangle\ne0$ for stabilizer $b$ and non-stabilizer $u$, **a one-qubit stabilizer bra never kills a magic branch**. A two-qubit bra $\langle\Phi_\lambda\rvert$ on two qubits of one piece multiplies $c_\alpha$ by $1+\lambda\alpha^2$, killing the antipodal pair $\{\pm\alpha\}$ with $\alpha^2=-\lambda^{-1}$ simultaneously; e.g. $\lambda=i$ kills $\pm\omega$ in $Q_m$ and leaves $\tfrac14\cdot2\,(u_{i\omega}^{\otimes(m-2)}+u_{-i\omega}^{\otimes(m-2)})$, Clifford-equivalent ($S^{\otimes}$) to $\mathrm{cat}_{m-2}$. Pauli projections $\tfrac12(I\pm P)$ on a single qubit break the symmetry and are the slice decomposition $P=\ket0\otimes P_0+\ket1\otimes P_1$ — nothing new.

### 2026-09-19, step 3: multi-link gluing; the four-point family $Q_m$ (Proved)

**Lemma 5 (links needed).** If a gluing along $l$ links keeps $k$ branches with $G$ diagonal nonsingular on them, then $l\ge k-1$. *Proof.* $G=\mathcal U^T\Phi\mathcal V$ where the columns of $\mathcal U$ are $u_s^{\otimes l}\in\mathrm{Sym}^l$; $\mathrm{rank}\,G\le\dim\mathrm{Sym}^l=l+1$. $\square$

**Example: $Q_m=\sum_{4\mid w}(-1)^{w/4}\ket x$** ($=\omega^w$ restricted to $w\equiv0\bmod4$; four branches $\omega\mu_4$).

*(i) Rank at $m=8$: $\chi(Q_8)\le3$ (Proved).*
$$Q_8=-\tfrac12\big(E_8+K_8\big)+2\big(\ket{0^8}+\ket{1^8}\big),$$
$E_8=\sum_{w\ \mathrm{even}}\ket x$, $K_8=\sum_{w\ \mathrm{even}}(-1)^{w/2}\ket x$. Hand check per weight: odd $w$: $0$. $w=2,6$: $-\tfrac12(1-1)=0$. $w=4$: $-\tfrac12(1+1)=-1=(-1)^{4/4}$. $w=0$: $-1+2=1$. $w=8$: $-\tfrac12(1+(-1)^4)+2=1=(-1)^2$. All three terms are symmetric stabilizer states ($X$-GHZ, $Y$-GHZ, $Z$-GHZ). This is Corollary 2 at $m=k+4=8$: the unique relation among the $10$ points $\omega\mu_4\cup O$ has the equal-coefficient ratios on $\omega\mu_4$ and all three antipodal pairs merge. (For $m\ge9$ the interior contains $4$ and $8$ with opposite signs, so $Q_m\notin V_m$.)

*(ii) Gluing $Q_a\otimes Q_b\to Q_{a+b-6}$ with a 3+3-qubit stabilizer bra (Proved).* Let $\Phi$ have support $\{0,\mathbf a,\mathbf b,\mathbf a+\mathbf b\}\subseteq\mathbb F_2^3\times\mathbb F_2^3$ with $\mathbf a=(100,111)$, $\mathbf b=(111,100)$, $\mathbf a+\mathbf b=(011,011)$, and amplitude $(-1)^{\lambda+\mu+\lambda\mu}$ at $\lambda\mathbf a+\mu\mathbf b$, i.e. values $1,-1,-1,-1$ (linear support, quadratic phase: stabilizer). The weight pairs $(\lvert z\rvert,\lvert z'\rvert)$ are $(0,0),(1,3),(3,1),(2,2)$. Output amplitude at $(x,y)$, $u=\lvert x\rvert$, $v=\lvert y\rvert$: $\sum\Phi(z,z')g(u+\lvert z\rvert)g(v+\lvert z'\rvert)$ with $g(w)=[4\mid w](-1)^{w/4}$. If $u+v\not\equiv0\bmod4$ every term vanishes (it needs $u+\lvert z\rvert\equiv v+\lvert z'\rvert\equiv0$, and $\lvert z\rvert+\lvert z'\rvert\equiv0$). If $u+v\equiv0$, exactly one term survives (the one with $\lvert z\rvert\equiv-u$), and it equals $\pm(-1)^{(u+v+s)/4}$ with $s=\lvert z\rvert+\lvert z'\rvert\in\{0,4\}$ and sign $-$ exactly when $s=4$: total $(-1)^{(u+v)/4}$. So the output is $Q_{a+b-6}$, and $\chi(Q_{a+b-6})\le\chi(Q_a)\chi(Q_b)$.

Rate of this family: $\log_2\chi(Q_m)/(m-6)$; from $Q_8$: $\log_23/2\approx0.79$. By Lemma 5, three links is optimal for four branches.

**Proposition 6 (the $Q$ family is dominated by cat; Proved).** $\mathrm{cat}_m=Q_m+Q'_m$ with $Q'_m$ the $w\equiv2\bmod4$ part, and $Q'_m$ is Clifford-equivalent to $Q_m$ (flip two qubits with $X$, correct the phase $\omega^{2-2\lvert x_{12}\rvert}=i(-i)^{\lvert x_{12}\rvert}$ with $S^\dagger$ on them). Hence $\chi(\mathrm{cat}_m)\le2\chi(Q_m)$. If ever $\chi(Q_m)<3^{(m-6)/4}$ (needed for $Q$ to beat QPG) then $\chi(\mathrm{cat}_m)<2\cdot3^{(m-6)/4}<3^{(m-2)/4}$ and cat-gluing already beats QPG, with a better rate. Also the killing bra of step 2 gives $\chi(\mathrm{cat}_{m-2})\le\chi(Q_m)$, so $Q$ at rate $\log\chi/(m-6)$ is beaten by cat at $\log\chi/(m-4)$. Same for the other weight functions suggested in the prompt: $\omega^w[w\equiv0,1\bmod4]$ has branches $\omega i^c$, $c\in\{0,1,3\}$ ($c=2$ coefficient $1+i^{-2}=0$), $k=3$, needs $l\ge2$ per gluing (rate $\log_2\chi/(m-4)$); the two-qubit bra killing $\pm\omega$ leaves the antipodal pair $\{i\omega,-i\omega\}$ with coefficient ratio $\tfrac{1+i}{1-i}=i$ on $m-2$ qubits, a two-branch state that glues with one link at rate $\log_2\chi/(m-4)$ — the same rate, so the three-branch family is (weakly) dominated by a two-branch one.

### 2026-09-19, step 4: barrier for symmetric GHZ-piece networks (Proved)

(Correction to the brief's list: $\chi(T^{\otimes m})=2,2,3,4,6$ for $m=1,\dots,5$; $\chi(\ket T)=2$.)

**Definition (tight symmetric network).** Pieces $P_1,\dots,P_p$, $P_i=\sum_{s=1}^kc_{i,s}u_{i,s}^{\otimes m_i}$ with all $c_{i,s}\ne0$ and, for each $i$, pairwise distinct **non-stabilizer** points $u_{i,1},\dots,u_{i,k}$ ($k$ = number of branches, the same for all pieces). Each $P_i$ comes with a decomposition into $\chi_i$ $S_{m_i}$-invariant stabilizer states (the 18 rays). The pieces are contracted along a connected multigraph; edge $e$ uses $l_e\ge1$ links on each side and an arbitrary stabilizer bra, and its Gram matrix $G_e$ (step 2) is, after relabelling, diagonal and nonsingular on the $k$ branches (every branch survives, no cross terms). Extra one-qubit stabilizer bras on free legs are allowed. The output has $N\le\sum_im_i-2\sum_el_e$ qubits and is the $k$-branch state $\sum_s\gamma_s\bigotimes_iu_{i,s}^{\otimes(\mathrm{free}_i)}$; its stabilizer rank is at most $\prod_i\chi_i$. QPG is the case $k=2$, all $P_i=\mathrm{cat}_6$, $l_e=1$, tree.

**Theorem 7 (Proved).** In every tight symmetric network with $k\ge2$,
$$\log_2\prod_i\chi_i\;\ge\;\frac{\log_23}{4}\,\big(N-2(k-1)\big),$$
and with $k=1$ and H-type points (output $T^{\otimes N}$ up to local Cliffords), $\log_2\prod_i\chi_i\ge N/2$. So no such network has rate below $\log_23/4$; equality forces every piece with $\chi_i>1$ to have $k=2$, $\chi_i=3$, $m_i=6$, and all $l_e=1$ on a tree — the QPG configuration (up to the choice of the two points: antipodal, or $90^\circ$ / $120^\circ$ pairs if their $m=6$ relation merged into three GHZ states).

*Proof.* $k\ge2$: a connected graph on $p$ vertices has at least $p-1$ edges and $l_e\ge k-1$ by Lemma 5, so
$$N\le\sum_i\big(m_i-2(k-1)\big)+2(k-1).$$
By Corollary 2, $m_i\le k+\min(6,2\chi_i)-2$, hence $m_i-2(k-1)\le\min(6,2\chi_i)-k\le\min(4,2\chi_i-2)$. Finally $\log_2\chi\ge\tfrac{\log_23}4\min(4,2\chi-2)$ for every integer $\chi\ge1$ ($\chi=1$: $0\ge0$; $\chi=2$: $1\ge0.79$; $\chi=3$: equality; $\chi\ge4$: $\log_2\chi\ge2>\log_23$). Sum over $i$. $k=1$: each piece is $u^{\otimes m_i}$ with $u$ H-type, so $m_i\le5$ by Corollary 2 and $\chi_i\ge\chi(T^{\otimes m_i})$, and $\log_2\chi(T^{\otimes m})/m\ge\tfrac12$ for $m\le5$ (values $1,\tfrac12,0.53,\tfrac12,0.52$); gluing only lowers $N$. $\square$

So **the weight-automaton / Waring-GHZ mechanism, evaluated with symmetric stabilizer decompositions, is exactly capped at the QPG exponent**, for a transparent reason: each extra branch buys one extra qubit in the Vandermonde bound ($m\le k+4$) but costs two qubits per gluing (Lemma 5: $l\ge k-1$). The three inputs are Lemma 1 twice and the fact that a symmetric stabilizer ray has at most two Waring points, all among six.

**Where the theorem is not a barrier (honest scope).**
1. *Non-symmetric decompositions of symmetric pieces.* The pieces' ranks are only $\chi_{\rm sym}$. $\chi(\mathrm{cat}_{10})\le8$ or $\chi(\mathrm{cat}_9)\le6$ (brief's targets) would be non-symmetric decompositions of a tight-network piece and would beat QPG; Theorem 7 says nothing about them. Round 15 shows the Young-block versions do not.
2. *Non-tight networks*: branches that die at some edge, cross terms that survive (outputs whose branches are products of different points on different blocks), or pieces with stabilizer branch points. A stabilizer branch point $a$ on a free leg can be killed by the one-qubit bra $\langle\bar a^{T}\rvert$-type projector, which is exactly the "cheap branch killing" that Lemma 5 does not see. This is open (Conjecture 8 below).

### 2026-09-19, step 5: the equality case is exactly $\mathrm{cat}_6$ (Proved, by hand)

**Divided-difference formula.** For $m+1$ distinct finite points $\alpha_j$ with $F(z)=\prod_j(z-\alpha_j)$, the unique relation among $u_{\alpha_j}^{\otimes m}$ and $\ket{1^m}=u_\infty^{\otimes m}$ is
$$\sum_j\frac{u_{\alpha_j}^{\otimes m}}{F'(\alpha_j)}=\ket{1^m}$$
(coefficient of $\ket x$ with $\lvert x\rvert=w$ is $\sum_j\alpha_j^w/F'(\alpha_j)=[w=m]$ for $w\le m$). At $m=k+4$ a two-branch piece $\{u,v\}$ with a symmetric decomposition must use exactly this relation for the $8$ points $\{u,v\}\cup O$, and the octahedral pair $\{a,\bar a\}$ merges into one GHZ ray iff $\lambda_a/\lambda_{\bar a}\in\mu_4$ (products $a^{\otimes m}$, $\bar a^{\otimes m}$ of equal norm here). Hand evaluation at $m=6$, finite points $0,\pm1,\pm i,\alpha,\alpha'$, $F=(z^5-z)(z-\alpha)(z-\alpha')$, $F'(a)=(5a^4-1)(a-\alpha)(a-\alpha')$:

- **$180^\circ$ (cat), $\alpha'=-\alpha=-\omega$:** $F'(0)=(-1)(-\omega)(\omega)=\omega^2=i$, so $\lambda_0=-i$ against $\lambda_\infty=-1$: ratio $i$. For $a\in\mu_4$: $F'(a)=4(a^2-i)$, equal at $\pm1$ and equal at $\pm i$. All three pairs merge: $\chi_{\rm sym}=3$ (and $F'(\pm\omega)=-4i$ for both, so the forced magic ratio is $1$: exactly $\mathrm{cat}_6$). Consistent with round 15.
- **$90^\circ$, $\alpha=\omega$, $\alpha'=i\omega$:** $(a-\omega)(a-i\omega)=a^2-1-\sqrt2\,i\,a$ (using $(1+i)\omega=\sqrt2\,i$, $i\omega^2=-1$). At $a=\pm1$: $\mp\sqrt2 i$, ratio $-1$: merges. At $a=i$: $-2+\sqrt2$, at $a=-i$: $-2-\sqrt2$, ratio $3+2\sqrt2\notin\mu_4$: the $Y$ pair does not merge. $F'(0)=(-1)(-\omega)(-i\omega)=-i\omega^2=1$, ratio with $\lambda_\infty$ is $-1$: merges. So $\chi_{\rm sym}=4$ (the relation is unique, so this is exact in the symmetric model): rate $\log_24/4=\tfrac12$.
- **$120^\circ$, $\alpha=\omega$, $\alpha'=\beta$ real** ($\beta=-(\sqrt2\mp1)$ for the Bloch vectors $(-1,0,\pm1)/\sqrt2$; the two orbits): $\lvert\lambda_0/\lambda_\infty\rvert=1/\lvert\beta\rvert\ne1$ (no $Z$ merge); $\lvert\lambda_i/\lambda_{-i}\rvert=\lvert{-i}-\omega\rvert/\lvert i-\omega\rvert\cdot1=\cot(\pi/8)\ne1$ (no $Y$ merge); the $X$ pair has modulus ratio $\cot(\pi/8)\cdot\lvert1+\beta\rvert/\lvert1-\beta\rvert=1$ and phase $\pm i$ (merges). So $\chi_{\rm sym}=5$, rate $\log_25/4$.

**Corollary 9 (Proved).** In Theorem 7, equality (rate exactly $\log_23/4$) is attained only by networks of antipodal-H-pair pieces at $m=6$, i.e. by $\mathrm{cat}_6$ up to local Cliffords — the QPG construction is the unique optimum of the whole symmetric Waring-GHZ class.

### 2026-09-19, step 6: the "automaton" is trivial, and what remains

In a tight network the coefficient vectors multiply pointwise, $[c]\ast[c']=[c\odot c'\odot\mathrm{diag}\,G]$ in the torus $(\mathbb C^*)^k/\mathbb C^*$, and the rank bound is a product of scalars. So the would-be joint spectral radius is attained by repeating a single node: there is no matrix gain unless a piece is split *additively* into family members, $P=\sum_jP'_j$, which is the slice / uniform-lift framework already exhausted for small $b$ in rounds 13–14. Moreover Corollary 2 at $m=k+4$ fixes the coefficient class, so for each point set exactly one node is cheap; e.g. for the cat pair every ratio $r\ne1$ (up to the Clifford sign flip) is outside $V_6$, and at $m\le5$ Corollary 2 gives $\chi_{\rm sym}\ge3$, rate $\ge\log_23/3$.

**Conjecture 8 (non-tight networks).** Every contraction network of symmetric pieces, each with a symmetric stabilizer decomposition (equivalently: each piece is a Waring sum on the six octahedron points), whose output is $T^{\otimes N}$ has $\log_2\prod\chi_i\ge\tfrac{\log_23}4N-O(1)$. Evidence: Theorem 7 (tight case); Proposition 6 (killing branches by bras never helps in the $\mu_8$ families); round 15 Section 5 ($S_5\times S_5$: $\chi(\mathrm{cat}_{10})=9$ exactly). What would be needed: control of labelings when Gram matrices are not matchings (branches that die later, stabilizer branch points killed by one-qubit bras).

**What would settle more (not done, no computation this round).** The route's only exits are non-symmetric decompositions of the tight-network pieces: $\chi(\mathrm{cat}_9)\le6$ / $\chi(\mathrm{cat}_{10})\le8$ (already on the brief's list), and — new but by Corollary 9 less promising — the $90^\circ$ family $T^{\otimes m}+r\,(ST)^{\otimes m}$, which would beat QPG at $m=10$ iff its rank is $\le8$ for a ratio $r$ reachable under gluing.

## Verdict

- **Best concrete outcome:** Theorem 7 + Corollary 9 (**Proved**): weight-periodic / symmetric states are Waring sums; symmetric stabilizer states are $\le2$-point Waring sums on the octahedron; a $k$-branch piece has $m\le k+4$ (Vandermonde) and each gluing that keeps $k$ branches needs $l\ge k-1$ links; hence every tight network of symmetric GHZ pieces with symmetric decompositions has rate $\ge\log_23/4$, with equality only for $\mathrm{cat}_6$. One-link gluing closes only two-point families ($90^\circ,120^\circ,180^\circ$ pairs); at $m=6$ their symmetric ranks are $4,5,3$.
- Side results (**Proved**): $\chi(Q_8)\le3$ for $Q_8=\sum_{4\mid w}(-1)^{w/4}\ket x$; a 6-qubit stabilizer bra glues $Q_a\otimes Q_b\to Q_{a+b-6}$; the $Q$ family is dominated by cat.
- **No construction beating $0.3963$.** Confidence that the proofs are correct: 85%. Confidence the route can beat the exponent via symmetric decompositions: ~0% (barrier); via non-symmetric ranks of the same pieces: unchanged from the brief's open targets.
