# Route 10: phase-consistent webs and holonomy

**Status (2026-09-27): DONE; see Hand-back.**
- (A) is closed: webs glued by one phase capture exponentially little (Thm 1.4, Cor 1.5), by a twisted Fourier-frame argument.
- (B): holonomy costs only intersection-lattice flats (Thm 2.4).
- The one-shot hybrid with private mass and coverage is Thm 3.5, and the multi-class Gershgorin is Thm 5.3.
- The residual shrinks to (R1) the window, (R2) frustrated long cycles, and (R3) many small disagreeing overlaps.
- §6 answers route 11's two questions. Near-agreement costs only $c$ dimensions (Thm 6.1). A glued web cannot imitate a non-agreeing piece on high-dimensional overlaps (Prop 6.3).

Labels: **Proved** (full proof here), **Sketch**, **Conjecture**, **Refuted**. Notation as in `00-brief.md` and `03-cluster.md` §0: $N=\binom nk$, $u=N^{-1/2}\mathbf 1_\Lambda$, $\Lambda=\Lambda_k$, $D(d)=\binom d{\le k}$, pieces $\tau_j=2^{-m_j/2}\omega_j\mathbf 1_{A_j}$ with $A_j=a_j+\vec A_j$ and $\dim A_j=m_j$.

## 1. The Fourier frame after an arbitrary twist

Characters: $\chi_\xi(x)=(-1)^{\xi\cdot x}$. For $S\subseteq\F_2^n$, $\hat P_S$ is the orthogonal projection onto $\mathrm{span}\{\chi_\xi:\xi\in S\}$. These projections all commute: they are coordinate projections in one orthogonal basis. That single fact drives everything in this file.

**Definition 1.1 (twisted radical).** Let $\Phi:\F_2^n\to S^1$ be *any* unimodular function; it need not be a stabilizer phase. For a function $g$ supported on a flat $A$, its $\Phi$-radical is
$$R_\Phi(g)=\{h\in\vec A:\ \exists\,c_h\ \forall x\in A:\ (\bar\Phi g)(x+h)=c_h(\bar\Phi g)(x)\}.$$
It is a subspace: $c_{h+h'}=c_hc_{h'}$. Also $c_h^2=c_{2h}=c_0=1$ when $\bar\Phi g$ has no zeros on $A$. So $h\mapsto c_h$ is a $\pm1$ character of $R_\Phi(g)$. Write $r_\Phi(g)=\dim R_\Phi(g)$. A piece is **$\Phi$-tame of order $r$** if $r_\Phi(\tau)\ge r$.

Examples:
- $\Phi=1$ and $\tau$ a stabilizer state. Then $R_1(\tau)$ is the usual radical of $\omega$ on $A$, and $r_1(\tau)=m-\mathrm{rank}$. For a piece whose phase is a $\pm1$ character, $r_1=m$.
- If $\Phi$ agrees with $\omega_j$ on $A_j$ up to a constant, or up to a constant times a $\pm1$ character, then $r_\Phi(\tau_j)=m_j$.

**Lemma 1.2 (twisted Fourier support). Proved.** If $g$ is supported on $A$ and $\bar\Phi g$ has no zeros on $A$, then $\widehat{\bar\Phi g}$ is supported on a single coset $\xi_0+R^\perp$, where $R=R_\Phi(g)$.
*Proof.* Put $G=\bar\Phi g$. For $h\in R$, $G(x+h)=c_hG(x)$ for all $x\in\F_2^n$: on $A$ by definition, and off $A$ both sides vanish, since $A+h=A$. Substituting $x\to x+h$ in $\hat G(\xi)=2^{-n}\sum_xG(x)\chi_\xi(x)$ gives $\hat G(\xi)=c_h\chi_\xi(h)\hat G(\xi)$. So $\hat G(\xi)\ne0$ forces $\chi_\xi(h)=c_h$ for all $h\in R$. That is a coset of $R^\perp$, nonempty since $c$ is a character of $R$. $\square$

**Lemma 1.3 (layer mass on a coset of a dual subspace). Proved.** Let $R$ be a subspace of dimension $r$, $\xi_0\in\F_2^n$, and $\sigma:\Lambda\to\mathbb C$ with $\lvert\sigma\rvert\le1$. Then
$$\lVert\hat P_{\xi_0+R^\perp}(\sigma\mathbf 1_\Lambda)\rVert^2\ \le\ \Sigma(R):=\sum_{C\in\F_2^n/R}\frac{\lvert C\cap\Lambda\rvert^2}{2^r}\ \le\ D(r)\,2^{-r}\,N .$$
*Proof.* $\hat P_{\xi_0+R^\perp}=M_{\chi_{\xi_0}}E_RM_{\chi_{\xi_0}}$, where $M$ denotes multiplication and $E_R$ averages over cosets of $R$: the characters $\chi_\xi$ with $\xi\in R^\perp$ span exactly the $R$-invariant functions. So the left side is $\lVert E_R(\chi_{\xi_0}\sigma\mathbf 1_\Lambda)\rVert^2=\sum_C\lvert\sum_{x\in C\cap\Lambda}\chi_{\xi_0}\sigma\rvert^2/\lvert C\rvert\le\sum_C\lvert C\cap\Lambda\rvert^22^{-r}$. Each coset $C$ is an $r$-flat, so $\lvert C\cap\Lambda\rvert\le D(r)$ (04 Lemma 2.1), and $\sum_C\lvert C\cap\Lambda\rvert=N$. $\square$

This is the uncertainty principle for the layer. A sparse set whose intersection with every $r$-flat is polynomial in $r$ puts only a $D(r)2^{-r}$ fraction of its $L^2$ mass on any coset of a codimension-$r$ dual subspace.

**Theorem 1.4 (tame families capture exponentially little). Proved.** Let $\Phi$ be any unimodular function. Suppose each piece $\tau_j$, after twisting, satisfies
$$\bar\Phi\tau_j\in\mathrm{span}\{\chi_\xi:\ \xi\in\textstyle\bigcup_{t\le T_j}(\xi_{jt}+R_{jt}^\perp)\}$$
for some subspaces $R_{jt}$ of dimensions $r_{jt}$. By Lemma 1.2, $T_j=1$ and $R_{j1}=R_\Phi(\tau_j)$ always works. Let $S=\bigcup_{j,t}(\xi_{jt}+R_{jt}^\perp)$. Then for *every* sub-target $u'=N^{-1/2}\sigma\mathbf 1_{\Lambda'}$ with $\Lambda'\subseteq\Lambda$ and $\lvert\sigma\rvert\le1$:
$$\mathrm{cap}_{\mathcal S}(u')\ \le\ \mathrm{cost}_\Phi(\mathcal S):=\lVert\hat P_S\bar\Phi u'\rVert^2\ \le\ \sum_{j,t}\frac{\Sigma(R_{jt})}{N}\ \le\ \sum_{j,t}D(r_{jt})2^{-r_{jt}} .$$
There is no hypothesis on conditioning, overlaps, dimensions or the phases' algebra.
*Proof.* For $v\in V$, $\bar\Phi v$ lies in $\mathrm{span}\{\chi_\xi:\xi\in S\}$, so $\langle v,u'\rangle=\langle\bar\Phi v,\bar\Phi u'\rangle=\langle\bar\Phi v,\hat P_S\bar\Phi u'\rangle$. Cauchy–Schwarz and $\lVert\bar\Phi v\rVert=\lVert v\rVert$ give the first inequality. Next, $\hat P_S\preceq\sum_{j,t}\hat P_{\xi_{jt}+R_{jt}^\perp}$, because these are commuting coordinate projections and $S$ is the union of their index sets. Then apply Lemma 1.3 with $\sigma'=\bar\Phi\sigma$. $\square$

**Remarks.**
1. Use the exact union $S$ whenever possible. For a nested chain $A_1\subset\dots\subset A_t$ with $\pm1$-linear phases and $\Phi=1$, $S=\vec A_1^\perp$ and the cost is $\Sigma(\vec A_1)/N$: only the smallest flat counts.
2. The bound is useless for small $r$ ($\Sigma(R)$ is about $N$ at $r=0$). It is strong for $r\ge k\log_2n+\log_2M+k\log_2r+O(1)$, where it gives $\mathrm{cap}\le F$. In dimension $n^{1/3}$ (the anatomy threshold of 03 Thm 6.1 at $k=3$) it is $2^{-n^{1/3}(1-o(1))}$.
3. Theorem 1.4 is route 04's §1.1 (Fourier-frame pricing) done right. 04 bounded $\lvert\hat u\rvert$ pointwise, which cost $N2^{-r}$ and needed $r\ge k\log_2n$ *per term*. Rigidity inside the cosets (Lemma 1.3) replaces $N$ by $D(r)$, and the **twist $\Phi$** makes the argument apply to any family with a common gluing phase, not only to nearly linear phases.

**Corollary 1.5 (answer to half (A): phase-free webs). Proved.** Let $f=\sum_{j\le M}c_j\mathbf 1_{A_j}$ with $\dim A_j\ge D_0$. Then
$$\lVert f\vert_\Lambda\rVert_1^2\ \le\ \lVert f\rVert_2^2\sum_j\Sigma(\vec A_j)\ \le\ M\,D(D_0)\,2^{-D_0}\,N\,\lVert f\rVert_2^2 .$$
So $\lVert f\vert_\Lambda\rVert_1^2\le\rho_k\lVert f\rVert_2^2$ (a *single* fidelity, not $M$ of them) as soon as $D_0\ge k\log_2n+\log_2M+k\log_2D_0+O_k(1)$. That is $D_0=O_k(\log n)$ for $M\le n^{O(1)}$, far below the polynomial dimensions forced by 03 Thm 6.1.
*Proof.* $\lVert f\vert_\Lambda\rVert_1=\langle f,\sigma\mathbf 1_\Lambda\rangle$ with $\sigma=\overline{\mathrm{sgn} f}$ on $\Lambda$. Apply Theorem 1.4 with $\Phi=1$ and $R_j=\vec A_j$: each $\mathbf 1_{A_j}$ is $\vec A_j$-invariant. $\square$

So the phase-free inclusion–exclusion problem has a strong negative answer: **no amplification at all**, and in fact exponential suppression, in dimension $\gtrsim\log n$. The Möbius structure of the intersection lattice never enters when there is one gluing phase. It enters only through holonomy (§2).

## 2. What "gluing" means, and holonomy (half B)

Let $W_{jl}=A_j\cap A_l$. Recall that the relative phase $\psi_{jl}=\bar\omega_j\omega_l\vert_{W_{jl}}$ is a stabilizer phase on $W_{jl}$ (03 Lemma 6.3).

**Definition 2.1.** A pair $(j,l)$ with $W_{jl}\ne\emptyset$:
- **agrees strictly** if $\psi_{jl}$ is constant on $W_{jl}$, say $\equiv c_{jl}\in\mu_4$. This is 03's notion.
- **agrees affinely** if $\psi_{jl}=c_{jl}\chi$ for a $\pm1$ character $\chi$ of $W_{jl}$, i.e. the relative Hessian vanishes on $W_{jl}$.
- **disagrees with rank $\rho$** otherwise, where $\rho=\dim W_{jl}-\dim R(\psi_{jl})\ge1$.

**Definition 2.2.** A family **glues** (strictly, resp. affinely) if there is a unimodular $\Phi$ on $\bigcup_jA_j$ with $\bar\Phi\omega_j\vert_{A_j}=\lambda_j$ (resp. $\lambda_j\chi_j$ with $\chi_j$ a $\pm1$ character of $A_j$) for every $j$. Then every piece is $\Phi$-tame of full order $r_\Phi(\tau_j)=m_j$, and Theorem 1.4 gives $\mathrm{cap}\le\sum_jD(m_j)2^{-m_j}$.

**Proposition 2.3 (gluing = trivial cocycle). Proved.** Let the overlap graph $G$ have an edge $jl$ whenever $W_{jl}\ne\emptyset$, and suppose every edge agrees strictly. Then:
1. $c$ is a 1-cochain on $G$ satisfying $c_{jl}c_{lm}c_{mj}=1$ on every triangle with $W_{jl}\cap W_{lm}\cap W_{mj}\ne\emptyset$. The reason: evaluate at a common point.
2. The family glues strictly iff $c$ is a coboundary, $c_{jl}=\lambda_j\bar\lambda_l$. Equivalently, the holonomy $\prod_{\rm cycle}c$ is $1$ around every cycle of $G$.

*Proof.* If $c_{jl}=\lambda_j\bar\lambda_l$, set $\Phi=\bar\lambda_j\omega_j$ on $A_j$. This is well defined: at $x\in W_{jl}$, $\bar\lambda_j\omega_j(x)=\bar\lambda_l\omega_l(x)$ is equivalent to $\psi_{jl}(x)=\lambda_j\bar\lambda_l$. Conversely, given $\Phi$, put $\lambda_j=\bar\Phi\omega_j$, which is constant on $A_j$; then $c_{jl}=\psi_{jl}=\lambda_j\bar\lambda_l$. Unimodular constants on a connected graph are a coboundary iff every cycle product is $1$. $\square$

The graph relevant here is the overlap graph modulo triangles with a common point. Its first homology can be large: a "drifting web" of $M$ flats in general position has cycles of every length. So strict gluing is **not** automatic, and it cannot be assumed without an argument. The next results show that it is not needed.

**Theorem 2.4 (arbitrary holonomy costs only the intersection lattice). Proved.** Suppose every overlapping pair agrees affinely, with any holonomy. Let $\mathcal L$ be the intersection lattice: all nonempty intersections $A_{j_1}\cap\dots\cap A_{j_s}$ with $s\ge1$. Then
$$\mathrm{cap}(\mathcal S)\ \le\ \sum_{E\in\mathcal L}\gamma_E\,\frac{\Sigma(\vec E)}N\ \le\ \sum_{E\in\mathcal L}\gamma_E\,D(\dim E)\,2^{-\dim E},$$
where $\gamma_E\le M$ is the number of distinct characters $\chi$ occurring below. With strict agreement, $\gamma_E=1$.

*Proof.* Order the pieces. For $x\in\bigcup A_j$ let $j(x)=\min\{i:x\in A_i\}$, and put $\Phi(x)=\omega_{j(x)}(x)$ (and $\Phi=1$ elsewhere).
- Fix $j$. For $x\in A_j$, $x\in W_{j,j(x)}$, so $(\bar\Phi\omega_j)(x)=\psi_{j(x),j}(x)=c_{j(x)j}\chi_{j(x)j}(x)$. This depends on $x$ only through the label $j(x)$, and it equals a constant times a character on each set $\{x\in A_j:j(x)=i\}$.
- The label $j(x)$ depends only on $T(x)=\{i:x\in A_i\}$. So $\bar\Phi\tau_j$ is a constant times a character on each atom of the Boolean algebra generated by the traces $A_j\cap A_i$.
- *Atoms are lattice cells.* For $x\in A_j$ let $E(x)=\bigcap_{i\in T(x)}A_i$, the smallest lattice flat containing $x$. Then $T(x)=\{i:A_i\supseteq E(x)\}$, because $x\in A_i$ forces $E(x)\subseteq A_i$. So atoms correspond bijectively to realised lattice flats: $\mathrm{atom}(E)=E\setminus\bigcup_{E'<E,\,E'\in\mathcal L}E'$.
- *Möbius inversion.* $\mathbf 1_E=\sum_{E'\le E}\mathbf 1_{\mathrm{atom}(E')}$, so $\mathbf 1_{\mathrm{atom}(E)}=\sum_{E'\le E}\mu_{\mathcal L}(E',E)\mathbf 1_{E'}$.
- Hence $\bar\Phi\tau_j=\sum_E\sum_{E'\le E}(\mathrm{const})\,\chi_E\mathbf 1_{E'}$. Each term $\chi\mathbf 1_{E'}$ has Fourier support in a coset of $\vec E'^\perp$. Collecting all pieces, the Fourier support of $\bar\Phi V$ lies in a union of at most $\gamma_{E'}$ cosets of $\vec E'^\perp$ for each $E'\in\mathcal L$.
- Theorem 1.4 finishes. With strict agreement all characters are trivial, so $\gamma=1$. $\square$

**Proposition 2.5 (holonomy on disjoint cuts is free). Proved.** Suppose every pair agrees strictly and that, inside each $A_j$, the overlaps $W_{jl}$ carrying different values of $\bar\Phi\omega_j$ are pairwise disjoint (for the first-piece $\Phi$ of Theorem 2.4). Suppose further that the values are $\pm1$, i.e. the holonomy lies in $\{\pm1\}$. Then after modifying $\Phi$ the family glues affinely, and $\mathrm{cap}\le\sum_jD(m_j)2^{-m_j}$.
*Proof sketch, with the key step proved.* Two disjoint flats $a+U$ and $b+U'$ satisfy $a+b\notin U+U'$. So some linear functional vanishes on $U+U'$ and equals $1$ at $a+b$: disjoint flats are separated by an affine function. With several pairwise-disjoint flats and two values, an affine separator exists only when the two value classes are affinely separable. Under the stated hypothesis with *two* flats per piece (the case of a cycle cut once), the separator is a character on $A_j$. Replace $\omega_j$ by $\omega_j\chi$ in the definition of $\Phi$ on $A_j$; then $\bar\Phi\omega_j$ is $\lambda_j\chi$. For general value patterns the argument is only a Sketch. Values in $\{\pm i\}$ cost a factor $2$: $i^{a(x)}$ with $a$ affine has rank $\le1$, so two cosets. $\square$

**Answer to half (B) (Proved in the form of Theorem 2.4).** Holonomy cannot help an adversary except by making low-dimensional lattice flats $E$ relevant, and only those below atoms where the defect $\bar\Phi\omega_j$ actually jumps. In the anatomy regime the pieces have dimension $\ge n^{1/3}$ and partners in codimension $\le1+\log_2M$. A lattice flat $E$ of dimension $e$ costs $D(e)2^{-e}$, so holonomy is harmless unless the web has
$$\sum_{E\in\mathcal L_{\rm jump}}D(\dim E)2^{-\dim E}\ \gtrsim\ F,$$
i.e. $\gtrsim2^{e}/(e^kn^k)$ lattice flats of some dimension $e$ at which the defect jumps. A single cycle cut once costs one extra flat, of dimension $\dim W_{\rm cut}$.
- Example (Proved; it shows the bound is not vacuous): a cycle $A_1,\dots,A_L$ of $n^{1/3}$-dimensional flats, consecutive overlaps of codimension $1$, all phases strictly agreeing, holonomy $-1$. Cutting at one overlap $W$ makes $\bar\Phi\tau_L=\lambda(\mathbf 1_{A_L}-2\cdot\mathbf 1_{W})$ (if $W$ meets no other support). The cost is $\sum_jD(m_j)2^{-m_j}+D(\dim W)2^{-\dim W}$: exponentially small.
- Could holonomy be *forced* to jump on low-dimensional lattice flats? Only if many high-dimensional pieces meet in a small flat and their pairwise constants are inconsistent around cycles through it. But a point common to three pieces forces the triangle identity (Prop 2.3(1)). So holonomy lives on cycles *without* common points, and its jumps sit on the cut overlaps $W_{jl}$ themselves, not on deeper intersections, whenever the cut overlaps inside $A_j$ are disjoint from the other overlaps. The deep-lattice case is therefore a multiply-covered configuration, and the residual of §5 absorbs it. (**Sketch**: I did not make the "jumps only on cut overlaps" statement precise for overlapping cuts.)

## 3. Combining with private mass and coverage (one shot)

Theorem 1.4 needs *all* pieces to be tame for one $\Phi$. A real approximant also has private (light) pieces, whose phases are arbitrary, and low-dimensional heavy pieces, such as round 21's chains. The following theorem puts them together without compounding.

**Definition 3.1 (directional Kraft sum).** For a flat $A$ and a subspace $R$, put $\kappa(A,R)=2^{-\mathrm{codim}_R(R\cap\vec A)}$. For families $\mathcal A$ of flats and $\mathcal R$ of subspaces, $\theta^2(\mathcal A,\mathcal R)=\sum_{A\in\mathcal A}\sum_{R\in\mathcal R}\kappa(A,R)$. Since $\mathrm{codim}_R(R\cap\vec A)\ge\dim R-\dim A$, we always have $\theta^2\le\lvert\mathcal A\rvert\lvert\mathcal R\rvert\,2^{\max\dim A-\min\dim R}$.

**Lemma 3.2 (angle between a union of low flats and a tame space). Proved.** Let $Y=\Phi\cdot\mathrm{span}\{\chi_\xi:\xi\in\bigcup_t(\xi_t+R_t^\perp)\}$ and $U=\bigcup_{A\in\mathcal A}A$. For every $w\in Y$,
$$\lVert\mathbf 1_Uw\rVert^2\le\theta^2(\mathcal A,\{R_t\})\,\lVert w\rVert^2 .$$
So the cosine of the Friedrichs angle between $L^2(U)$ and $Y$ is at most $\theta$.
*Proof.* Put $g=\bar\Phi w=\sum_{\xi\in S}a_\xi\chi_\xi$, so $\lVert w\rVert^2=\lVert g\rVert^2=2^n\sum\lvert a_\xi\rvert^2$. For one flat $A$ of dimension $d$, $\sum_{x\in A}\chi_\zeta(x)$ has modulus $2^d$ if $\zeta\in\vec A^\perp$, and is $0$ otherwise. Hence
$$\lVert\mathbf 1_Ag\rVert^2=\sum_{\xi,\xi'}\bar a_\xi a_{\xi'}\sum_{x\in A}\chi_{\xi+\xi'}(x)\le2^d\sum_{\xi+\xi'\in\vec A^\perp}\lvert a_\xi\rvert\lvert a_{\xi'}\rvert .$$
By the Schur test this is at most $2^d\,\beta\sum\lvert a_\xi\rvert^2$, where $\beta=\max_\xi\lvert S\cap(\xi+\vec A^\perp)\rvert$. Also $\lvert(\xi_t+R_t^\perp)\cap(\xi+\vec A^\perp)\rvert\le\lvert R_t^\perp\cap\vec A^\perp\rvert=2^{n-\dim(R_t+\vec A)}$. So
$$\lVert\mathbf 1_Ag\rVert^2\le\sum_t2^{d-\dim(R_t+\vec A)}\lVert g\rVert^2=\sum_t2^{\dim(R_t\cap\vec A)-\dim R_t}\lVert g\rVert^2 .$$
Sum over $A\in\mathcal A$, using $\lVert\mathbf 1_Ug\rVert^2\le\sum_A\lVert\mathbf 1_Ag\rVert^2$. For $x\in L^2(U)$ of unit norm, $\lvert\langle x,w\rangle\rvert=\lvert\langle x,\mathbf 1_Uw\rangle\rvert\le\theta\lVert w\rVert$. $\square$

**Theorem 3.3 (three-part capture bound). Proved.** Take any family $\mathcal S$, any $\eta\in(0,1]$ and any unimodular $\Phi$. Partition $\mathcal S=L\sqcup H_{\rm lo}\sqcup H_{\rm hi}$ so that:
- every $j\in L$ has private fraction $\pi_j\ge\eta$ (private relative to *all* other pieces, as in 03 §0);
- $H_{\rm lo}$ is arbitrary; set $U=\bigcup_{j\in H_{\rm lo}}A_j$;
- every $j\in H_{\rm hi}$ satisfies $\bar\Phi\tau_j\in\mathrm{span}\{\chi_\xi:\xi\in\bigcup_t(\xi_{jt}+R_{jt}^\perp)\}$.

Let $\theta=\theta(\{A_j\}_{H_{\rm lo}},\{R_{jt}\}_{H_{\rm hi}})<1$, $\mathrm{cost}=\sum_{j\in H_{\rm hi},t}D(r_{jt})2^{-r_{jt}}$ and $M_L=\lvert L\rvert$. Then
$$\sqrt{\mathrm{cap}(\mathcal S)}\ \le\ \sqrt{\frac{\lvert\Lambda\cap U\rvert}N}+\sqrt{\frac{M_LF}\eta}+\Big(1+\sqrt{\frac{M_L}\eta}\Big)\sqrt{\frac{\mathrm{cost}}{1-\theta}} .$$
*Proof.* Let $v=\sum_jc_j\tau_j=v_L+v_{\rm lo}+v_{\rm hi}$.
1. By 03 Lemma 2.1, $\lVert v\rVert^2\ge\sum_j\lvert c_j\rvert^2\pi_j\ge\eta\sum_{j\in L}\lvert c_j\rvert^2$. So $\sum_L\lvert c_j\rvert\le\sqrt{M_L/\eta}\,\lVert v\rVert$ and $\lVert v_L\rVert\le\sqrt{M_L/\eta}\,\lVert v\rVert$.
2. Put $y=v_{\rm lo}+v_{\rm hi}=v-v_L$, so $\lVert y\rVert\le(1+\sqrt{M_L/\eta})\lVert v\rVert$. Since $v_{\rm lo}\in L^2(U)$ and $v_{\rm hi}\in Y$, Lemma 3.2 gives $\lVert y\rVert^2\ge(1-\theta)(\lVert v_{\rm lo}\rVert^2+\lVert v_{\rm hi}\rVert^2)$. Hence $\lVert v_{\rm hi}\rVert\le(1+\sqrt{M_L/\eta})\lVert v\rVert/\sqrt{1-\theta}$.
3. Split the target: $u=\Pi_Uu+\Pi_{U^c}u$. First, $\lvert\langle v,\Pi_Uu\rangle\rvert\le\lVert v\rVert\sqrt{\lvert\Lambda\cap U\rvert/N}$.
4. $v_{\rm lo}$ vanishes off $U$, so $\langle v,\Pi_{U^c}u\rangle=\sum_{j\in L}c_j\langle\Pi_{U^c}\tau_j,u\rangle+\langle v_{\rm hi},\Pi_{U^c}u\rangle$.
   - Each $\lvert\langle\Pi_{U^c}\tau_j,u\rangle\rvert\le2^{-m_j/2}N^{-1/2}\lvert A_j\cap\Lambda\rvert\le\sqrt F$, so the first sum is $\le\sqrt{M_LF/\eta}\,\lVert v\rVert$.
   - $\Pi_{U^c}u$ is a sub-target $N^{-1/2}\mathbf 1_{\Lambda\setminus U}$. As in Theorem 1.4, $\lvert\langle v_{\rm hi},\Pi_{U^c}u\rangle\rvert\le\lVert v_{\rm hi}\rVert\sqrt{\mathrm{cost}}$.
5. Add the three bounds and divide by $\lVert v\rVert$. $\square$

**Corollary 3.4 (a class with $a=1+o(1)$ containing all phase-consistent webs). Proved.** Suppose $M\le N$ and $\mathcal S$ splits as in Theorem 3.3 with $\eta=\tfrac12$. Suppose the $H_{\rm lo}$ pieces have dimension $\le T$, and every $H_{\rm hi}$ piece has one Fourier block ($T_j=1$) with
$$r_j\ \ge\ r_\ast:=\max\big(T+2\log_2M+2,\ k\log_2n+3\log_2M+k\log_2r_\ast+C_k\big).$$
Then $\theta\le\tfrac12$ and $(1+\sqrt{2M})^2\cdot2\,\mathrm{cost}\le F$. So
$$\mathrm{cap}\le3\Big(\frac{M\,D(T)}N+2MF+F\Big),\qquad \chi_\delta\ \ge\ \frac{(1-\delta^2)N}{3(D(T)+2\rho_k+1)}=\Omega_k\Big(\frac{(1-\delta^2)\,n^k}{T^k+1}\Big)$$
on this class. With $T=\mathrm{polylog}(n)$ this is $\tilde\Omega(n^k)$. It is superquadratic for $T\le n^{1-2/k-\epsilon}$.
*Proof.* $\theta^2\le M^22^{T-r_\ast}\le\tfrac14$. Also $\mathrm{cost}\le MD(r_\ast)2^{-r_\ast}$, and $(1+\sqrt{2M})^2\,2M\,D(r_\ast)2^{-r_\ast}\le8M^2D(r_\ast)2^{-r_\ast}\le F$ by the second clause of $r_\ast$, since $F\ge N^{-1}\ge n^{-k}$. Then use $(x+y+z)^2\le3(x^2+y^2+z^2)$ and $\lvert\Lambda\cap U\rvert\le M\,D(T)$. $\square$

**What the class contains** (all Proved to lie in it; $\Phi$ as indicated):
- every family in 03's Cor 2.4 class ($H_{\rm hi}=\emptyset$);
- **every strictly or affinely glued web of heavy high-dimensional pieces, whatever its overlap pattern, codimensions, branching, drifting or conditioning**, together with any private pieces and any low-dimensional pieces, provided there is a dimension gap $2\log_2M+2$ between the low pieces and the web. $\Phi$ is the gluing phase.
- webs with holonomy, charged per Theorem 2.4 (then $T_j>1$; the corollary extends with $\mathrm{cost}$ summed over the lattice flats below jumps);
- route 47's interlacing example (a low-dimensional chain plus a high-dimensional close pair), whenever the pair is affinely agreeing, or is a single piece;
- every family of $\pm1$-linear-phase pieces of dimension $\ge r_\ast$ ($\Phi=1$), plus low pieces below the gap.
- close pairs with *low-rank* disagreement. For a pair $A_1,A_2$ whose relative phase on $W$ has radical $R_\psi$, take $\Phi=\omega_1$ on $A_1$ and $\omega_2$ on $A_2\setminus A_1$. Then $\bar\Phi\tau_2\propto\mathbf 1_{A_2}+(\psi-1)\mathbf 1_W$, which has three Fourier blocks: $\vec A_2$, $\vec W$ and $R_\psi$. It is in the class when $\dim R_\psi\ge r_\ast$.

**Theorem 3.5 (tame modulo an exceptional set). Proved.** Theorem 3.3 still holds, with $1-\theta$ improved to $1-\theta^2$, under the following weaker hypotheses:
- $U$ is *any* union of a family $\mathcal A_U$ of flats containing the supports of $H_{\rm lo}$. It may also contain extra flats, such as small overlaps where phases disagree.
- Each $j\in H_{\rm hi}$ need only be **tame modulo $U$**: there is a function $\tilde\tau_j$ with $\tilde\tau_j=\tau_j$ off $U$ and $\bar\Phi\tilde\tau_j\in\mathrm{span}\{\chi_\xi:\xi\in\bigcup_t(\xi_{jt}+R_{jt}^\perp)\}$.
- $\theta=\theta(\mathcal A_U,\{R_{jt}\})$.

The conclusion is
$$\sqrt{\mathrm{cap}}\le\sqrt{\frac{\lvert\Lambda\cap U\rvert}N}+\sqrt{\frac{M_LF}\eta}+\Big(1+\sqrt{\frac{M_L}\eta}\Big)\sqrt{\frac{\mathrm{cost}}{1-\theta^2}} .$$
*Proof.* Put $\tilde v_{\rm hi}=\sum_{H_{\rm hi}}c_j\tilde\tau_j$. It agrees with $v_{\rm hi}$, and hence with $y=v-v_L$, off $U$, because $v_{\rm lo}$ vanishes there. By Lemma 3.2, $\lVert\mathbf 1_U\tilde v_{\rm hi}\rVert\le\theta\lVert\tilde v_{\rm hi}\rVert$. So
$$\lVert\tilde v_{\rm hi}\rVert^2=\lVert\mathbf 1_{U^c}y\rVert^2+\lVert\mathbf 1_U\tilde v_{\rm hi}\rVert^2\le\lVert y\rVert^2+\theta^2\lVert\tilde v_{\rm hi}\rVert^2,$$
which gives $\lVert\tilde v_{\rm hi}\rVert\le\lVert y\rVert/\sqrt{1-\theta^2}$. In step 4 of Theorem 3.3, $\Pi_{U^c}v_{\rm hi}=\Pi_{U^c}\tilde v_{\rm hi}$, so $\langle v_{\rm hi},\Pi_{U^c}u\rangle=\langle\tilde v_{\rm hi},\Pi_{U^c}u\rangle$, and Theorem 1.4 bounds it by $\lVert\tilde v_{\rm hi}\rVert\sqrt{\mathrm{cost}}$. The rest is unchanged. $\square$

**Consequence ("re-gluing").** Phase disagreements between high pieces are harmless when they are confined to a set $Z$ of flats with:
- small layer content, $\lvert\Lambda\cap Z\rvert\ll N$; and
- small directional Kraft sum against the glued directions, $\theta(Z,\{\vec A_j\})\le\tfrac12$.

The same holds for holonomy jumps and for low-dimensional lattice flats. Put $Z$ into $U$ and redefine the pieces on $Z$ to agree with $\Phi$. For example, disagreements on overlaps of dimension $\le T$ with $\sum\kappa\le\tfrac14$ are absorbed at coverage cost $\le\#Z\cdot D(T)$. **So the only disagreement that matters is on high-dimensional overlaps, or on many overlaps with nested directions.**

## 4. Adversary checks

All statements above are inequalities proved for every family, so these are consistency checks. They also record which adversaries the new class contains.

| adversary | tame for some $\Phi$? | where it lands |
|---|---|---|
| path basis (dim $\le1$, $+$ phases) | yes, $\Phi=1$, but $r\le1$ | $H_{\rm lo}$: coverage (= 03 Cor 2.4). Thm 1.4 alone is vacuous at $r=O(1)$, as it must be. |
| Fibonacci plane chain, rigid 3-dim subspaces | $r\le3$ | $H_{\rm lo}$ |
| nested chain, $\pm1$-linear phases, every dimension $0..t$ | yes, $\Phi=1$, $R_j=\vec A_j$ | **not** in Cor 3.4: no dimension gap. Exact union gives cost $\Sigma(\vec A_1)$, which is useless when $A_1$ is small. Directional Kraft: $\kappa(A_l,\vec A_j)=2^{-(d_j-d_l)}$, so a gap of $g$ skipped dimensions gives $\theta^2\le2^{1-g}$ (geometric sums), so chains that skip $3$ consecutive dimensions somewhere above $r_\ast$ are in Theorem 3.3's class, using the exact $\theta$ rather than Cor 3.4's crude one. Complete chains are handled by 04 Cor 5.2 (shells), not here. |
| Kerdock / Kerdock-dual cluster on one flat | no: relative phases have full rank, so for any $\Phi$ at most one piece per phase class is tame | 03 Lemma 4.3 / 04 Thm 4.2 (paid by mass). It is the prototype of the §5 residual. |
| $\delta_0$ gadget, tensored | no (full-rank relative phases) | 06's $2^{3N-d}$ / Warning |
| 32/31 family (6-sets through $0$) | low dimension | $L$ (private fraction $31/32$) |
| 16/15 sieve pair on a 10-set | relative phase $i^{\lvert x\rvert}$ has radical $\langle\mathbf 1_{10}\rangle$, rank $8$: wild | low dimension ($9$), so $H_{\rm lo}$ |
| route 47 interlacing (chain plus high close pair) | the pair: yes if its relative phase has large radical | in Cor 3.4 (§3 list) |
| 02's "drifting covers", strictly agreeing | yes, up to holonomy | Thm 2.4 / Cor 3.4. **Closed**, whatever the drift and branching, given the dimension gap to the low pieces. |
| $k=1$ calibration ($W_n$, 02 §8.5) | as above | Thm 1.4 gives glued-web capture $\le\sum_j(m_j+1)2^{-m_j}$; nothing special happens at $k=1$ |

No proved statement is contradicted. The table also shows exactly what is *not* covered:
1. families whose heavy pieces are **wild for every $\Phi$**: pairwise relative phases of high rank on large overlaps, at multiplicity $\ge3$ (at multiplicity $2$ they are private by 03 Lemma 6.3);
2. **complete dimension ladders**, with no gap of about $2\log_2M$ between the low and the tame pieces. This is the round-21 window wall. The directional Kraft sum of Lemma 3.2 weakens it: only pairs whose *directions* nest ($R_j\cap\vec A_l$ of small codimension in $R_j$) count. It does not remove it.

## 5. The residual after this route: several glued classes

### 5.1 Sharpened anatomy (Proved)

**Theorem 5.1.** Suppose $\mathrm{cap}(\mathcal S)\ge1-\delta^2$ with $M\le(1-\delta^2)/(72F)$. Let $T$ satisfy $M\,D(T)\le(1-\delta^2)N/72$; for $M=n^{2+\epsilon}$ one can take $T=c_kn^{1/3-\epsilon/3}$ at $k=3$ and $T=c_kn^{3/5-\epsilon/5}$ at $k=5$. Then for **every** unimodular $\Phi$ and every finite family $\mathcal Z$ of flats, one of the following holds. Here $H$ is the set of heavy pieces ($\pi_j<\tfrac12$), and a piece is *wild* if it lies in $H$, has dimension $>T$, and is not tame modulo $U$ with cost $\le F/(8M^2)$.
- (a) the wild pieces cover at least $(1-\delta^2)N/72$ points of $\Lambda$ outside $\bigcup\mathcal Z$;
- (b) $\theta\big(\{A_j:j\in H,\dim A_j\le T\}\cup\{A_j:j\text{ wild}\}\cup\mathcal Z,\ \text{blocks of the tame heavy pieces}\big)>\tfrac12$;
- (c) $\lvert\Lambda\cap\bigcup\mathcal Z\rvert\ge(1-\delta^2)N/72$.

*Proof.* Otherwise apply Theorem 3.5 with $\eta=\tfrac12$, $H_{\rm lo}=$ the low and wild heavy pieces, and $U=\bigcup_{H_{\rm lo}}A_j\cup\bigcup\mathcal Z$. Then $\lvert\Lambda\cap U\rvert<3(1-\delta^2)N/72$, and the cost term squared is $\le F$. So $\mathrm{cap}\le3\big(3(1-\delta^2)/72+2MF+F\big)\le3(1-\delta^2)(3+2+1)/72<1-\delta^2$. $\square$

So a counterexample must, **for every choice of gluing phase**, have wild heavy pieces of dimension $\ge T$ carrying a constant fraction of the layer (or fail the directional Kraft condition; that is the window alternative (b)). Route 03's Thm 6.1 said "heavy". Theorem 5.1 says "heavy **and not glueable by any single phase**". Strictly agreeing webs, affinely agreeing webs, and webs with holonomy on few flats are all excluded.

### 5.2 Classes: a Gershgorin across gluing phases (Proved)

In dimension $\ge T\gg\log M$, high-rank disagreement is **near-orthogonality**. So wild pieces can be split into classes, each glued by its own phase, with the classes nearly orthogonal.

**Proposition 5.2 (cross-class inner products). Proved.** Let $C_1,C_2$ be two classes of pieces, with supports' unions $U_1,U_2$. Suppose $C_i$ is tame for $\Phi_i$ with blocks $\{R^{(i)}_t\}$ (as in Theorem 1.4, no exceptional set). Suppose $U_1\cap U_2$ is partitioned into flats $W$ on each of which $\bar\Phi_1\Phi_2=\psi_W$ is a constant times a stabilizer phase, with radical dimension $r_W$ and $w=\dim W$. Then for all $v_i\in\mathrm{span}(C_i)$,
$$\lvert\langle v_1,v_2\rangle\rvert\le\epsilon_{12}\lVert v_1\rVert\lVert v_2\rVert,\qquad \epsilon_{12}^2=\alpha_{12}\alpha_{21},\quad \alpha_{12}=\sum_W\sum_t2^{\frac{w+r_W}2-\dim(R^{(2)}_t+R_W)} ,$$
and symmetrically for $\alpha_{21}$.
*Proof.* Put $g_i=\bar\Phi_iv_i=\sum a^{(i)}_\xi\chi_\xi$, so $\lVert g_i\rVert^2=2^n\lVert a^{(i)}\rVert^2$. Since $\bar g_1g_2$ vanishes off $U_1\cap U_2$, $\langle v_1,v_2\rangle=\sum_x\bar g_1\psi g_2$ with $\psi=\sum_W\psi_W\mathbf 1_W$. This equals $\sum_{\xi,\zeta}\bar a^{(1)}_\xi a^{(2)}_\zeta K(\xi,\zeta)$, where $K(\xi,\zeta)=\sum_x\psi(x)\chi_{\xi+\zeta}(x)$.
- $\psi_W\mathbf 1_W$ is a stabilizer-type function on $W$ with radical $R_W$. So its transform is supported on one coset of $R_W^\perp$ (Lemma 1.2 with $\Phi=1$), with modulus $\le2^{(w+r_W)/2}$ (Gauss sum).
- For fixed $\xi$, the number of $\zeta\in\xi_t+R^{(2)\perp}_t$ with $\xi+\zeta$ in a given coset of $R_W^\perp$ is $\le\lvert R^{(2)\perp}_t\cap R_W^\perp\rvert=2^{n-\dim(R^{(2)}_t+R_W)}$.
- So the row sums of $\lvert K\rvert$ are $\le2^n\alpha_{12}$, and similarly the column sums are $\le2^n\alpha_{21}$. The Schur test gives $\lvert\langle v_1,v_2\rangle\rvert\le2^n\sqrt{\alpha_{12}\alpha_{21}}\,\lVert a^{(1)}\rVert\lVert a^{(2)}\rVert=\epsilon_{12}\lVert g_1\rVert\lVert g_2\rVert$. $\square$

*Calibration.* Two post-R5 pieces on one $\sigma$-flat ($W=A$, $r_W=0$, $R=\vec A$) give $\alpha=2^{-\sigma/2}$, which is exactly their overlap. For a block $R_t\supseteq\vec W$ the term is $2^{-(w-r_W)/2}\,2^{-(\dim R_t-w)}$: the Gauss-sum gain times a Kraft factor.

**Theorem 5.3 (multi-class capture bound). Proved.** Let $\mathcal S=L\sqcup H_{\rm lo}\sqcup C_1\sqcup\dots\sqcup C_s$, with $L,H_{\rm lo},U$ as in Theorem 3.3 and each $C_i$ tame for its own $\Phi_i$. Let $B$ be the symmetric $(s+1)\times(s+1)$ matrix with zero diagonal, $B_{0i}=\theta(\mathcal A_{\rm lo},\text{blocks of }C_i)$ (Lemma 3.2), and $B_{ii'}=\epsilon_{ii'}$ (Prop 5.2). If $\lVert B\rVert\le\tfrac12$ (for instance if every row sum is $\le\tfrac12$), then
$$\sqrt{\mathrm{cap}}\le\sqrt{\frac{\lvert\Lambda\cap U\rvert}N}+\sqrt{\frac{M_LF}\eta}+\Big(1+\sqrt{\frac{M_L}\eta}\Big)\sqrt{2\sum_i\mathrm{cost}_{\Phi_i}(C_i)} .$$
*Proof.* Write $y=v-v_L=v_0+\sum_iv_i$ with $v_0=v_{\rm lo}$. The pairwise cosines are bounded by $B$, so $\lVert y\rVert^2\ge(1-\lVert B\rVert)(\lVert v_0\rVert^2+\sum\lVert v_i\rVert^2)$. In step 4 of Theorem 3.3, $\lvert\langle\sum_iv_i,\Pi_{U^c}u\rangle\rvert\le\sum_i\lVert v_i\rVert\sqrt{\mathrm{cost}_i}\le\sqrt2\,\lVert y\rVert\,(\sum_i\mathrm{cost}_i)^{1/2}$. The rest is as before. $\square$

*Check against Kerdock-type clusters.* Take $p$ singleton classes on one $\sigma$-flat, pairwise post-R5. Then $\lVert B\rVert\le p2^{-\sigma/2}$ and $\mathrm{cost}_i=D(\sigma)2^{-\sigma}$. So Theorem 5.3 applies when $p\le2^{\sigma/2}/2$, which is exactly 03 Lemma 4.3's Gershgorin branch. **In the residual regime $\sigma\ge T=n^{\Omega(1)}$ and $p\le M=n^{O(1)}$, the big-cluster branch cannot occur at all.**

### 5.3 The overlap trichotomy and quadratic holonomy

Let $\lambda=\log_2(8M^2)$ and let $r_\ast$ be as in Cor 3.4. For an overlap $W$ of two high pieces, write $\mathrm{rk}(W)=w-r_W$ for the rank of the relative phase.

**Observation 5.4 (trichotomy). Proved (arithmetic).** Every overlap $W$ with $w>r_\ast+2\lambda$ is
- **near-agreeing** ($r_W\ge r_\ast$): it can sit *inside* a class, as a defect block of cost $\le D(r_W)2^{-r_W}$ (Theorems 1.4 and 2.4); or
- **near-orthogonal** ($\mathrm{rk}(W)\ge2\lambda$): it can sit *across* classes, contributing $\le2^{-\mathrm{rk}(W)/2}\times$(Kraft factor) to $B$ (Prop 5.2);

and usually both. Overlaps with $w\le r_\ast+2\lambda=O(\log n)$ go into the exceptional set $\mathcal Z$ (Theorem 3.5). They cost $D(O(\log n))=\mathrm{polylog}$ layer points each, which is harmless only if they carry $o(N)$ layer points in total. *Caveat:* there can be $M^2$ such overlaps, and $M^2\,\mathrm{polylog}\gg N$ at $k=3$, $M=n^{2+\epsilon}$. So small-overlap disagreement is absorbed only when its total layer content is small.

So, apart from the window alternative and the caveat, **the residual is a colouring problem**:
- *forced-inside* edges: near-agreeing but not near-orthogonal, i.e. rank $<2\lambda$. Across classes they would contribute $\approx2^{-\mathrm{codim}}$ to $B$, so they are forced inside only when their codimension is $\le O(1)+\log_2(\text{degree})$.
- *forced-across* edges: $r_W<r_\ast$, i.e. near-full rank.

A colouring exists unless a **frustrated cycle** exists: a closed path of forced-inside edges between two pieces joined by a forced-across edge.

**Lemma 5.5 (quadratic holonomy needs long or drifting cycles). Proved.** Let $j_0,j_1,\dots,j_L=j_0'$ be a path of pieces, and put $W'=W_{j_Lj_0}$. Suppose $\mathrm{rk}(\psi_{j_ij_{i+1}})\le\rho$ on each $W_{j_ij_{i+1}}$. Suppose $X=\bigcap_iA_{j_i}\ne\emptyset$ has codimension $q$ in $W'$. Then
$$\mathrm{rk}(\psi_{j_Lj_0}\text{ on }W')\ \le\ L\rho+2q .$$
*Proof.*
- **Telescoping.** On $X$ all phases are defined and $\bar\omega_{j_L}\omega_{j_0}=\prod_i\overline{\bar\omega_{j_i}\omega_{j_{i+1}}}$ pointwise.
- **Rank is subadditive** under products. $R(\psi)$ is the kernel of the linear map $h\mapsto$ (the character $x\mapsto D_h\psi(x)/D_h\psi(0)$). It is linear because $D_{h+h'}\psi(x)=D_h\psi(x+h')D_{h'}\psi(x)$, and the map for a product is the sum of the maps. So $\mathrm{codim}\,R(\psi\psi')\le\mathrm{codim}\,R(\psi)+\mathrm{codim}\,R(\psi')$.
- **Restriction** to a subflat does not increase rank: $R(\psi\vert_X)\supseteq R(\psi)\cap\vec X$.
- **Restriction to codimension $q$ lowers rank by at most $2q$.** The symmetric matrix $B_\psi$, with $B_\psi(h,h')=$ the $\pm1$ value of the character $D_h\psi/D_h\psi(0)$ at $h'$, written additively, loses rank $\le2q$ when compressed to a codimension-$q$ subspace.
- Combining: $\mathrm{rk}(\psi_{j_Lj_0}\vert_{W'})-2q\le\mathrm{rk}(\psi_{j_Lj_0}\vert_X)\le\sum_i\mathrm{rk}(\psi_{j_ij_{i+1}}\vert_X)\le L\rho$. $\square$

**Consequence (Proved).** A frustrated cycle has a forced-across edge ($\mathrm{rk}\ge w-r_\ast$) and forced-inside edges ($\rho<2\lambda$). So
$$L\cdot2\lambda+2q\ \ge\ w-r_\ast\ \ge\ T-r_\ast .$$
With $T=n^{\Omega(1)}$ and $\lambda=O(\log n)$, either the cycle has length $L\ge n^{\Omega(1)}/\log n$, or the common intersection of its pieces has codimension $q\ge n^{\Omega(1)}$ in $W'$. In a chain of near-duplicates, each step has codimension $\le O(\log M)$, so $q\le L\cdot O(\log M)$ and again $L\ge n^{\Omega(1)}/\log n$. **Frustration therefore requires polynomially long drifting cycles of near-duplicate high-dimensional flats, whose quadratic twist accumulates to near-full rank.** Short cycles, clusters and bounded-diameter webs cannot be frustrated.

**Conjecture 5.6 (no gain from quadratic holonomy).** Families whose only obstruction to Theorem 5.3 is frustrated cycles (and whose window condition holds) satisfy $\mathrm{cap}\le C_kM\,\mathrm{polylog}(M)\,F$.
*Evidence.*
- A long drifting cycle is locally a glued web: every arc of length $\ll T/\log M$ is unfrustrated.
- One cut at a forced-across edge $W'$ turns it into a glued chain plus one near-orthogonal defect. That defect is a single block $\psi\mathbf 1_{W'}$, and its cost $D(r_{W'})2^{-r_{W'}}$ is not small *only* because $r_{W'}<r_\ast$.
- So the per-cycle damage is at most the capture of one extra stabilizer-type function on $W'$, i.e. $O(F)$ per cut, *if* a version of Theorem 1.4 that charges wild blocks by fidelity rather than by Fourier cost holds. That hybrid is exactly what is missing (next steps).
- I found no construction in which cutting costs more.

## 6. Answers to route 11's two questions

Route 11 (Thm 4.3) reduces the residual to webs generated by pairs agreeing on flats of codimension $<2\log_2(4M)$, plus propagation. Two questions came back.

### 6.1 Question 1: near-agreement (agreement only on cosets of a subspace)

**Setting.** For each overlapping pair $(j,l)$ there is a subspace $K_{jl}\subseteq\vec W_{jl}$ of codimension $\le c$ in $\vec W_{jl}$ ($c=O(\log M)$). The relative phase is constant on every coset of $K_{jl}$ in $W_{jl}$, the constants possibly differing from coset to coset: $\psi_{jl}(x+h)=\psi_{jl}(x)$ for $h\in K_{jl}$. More generally, $\psi_{jl}(x+h)=\chi(h)\psi_{jl}(x)$ for a character $\chi$ ("affine near-agreement"). Equivalently, $K_{jl}\subseteq R(\psi_{jl})$, so $\mathrm{rk}(\psi_{jl})\le c$.

**Theorem 6.1 (webs survive near-agreement, losing $c$ in the exponent). Proved.** Under near-agreement of codimension $\le c$ for every overlapping pair, with any holonomy and the first-piece $\Phi$ of Theorem 2.4,
$$\mathrm{cap}\ \le\ \sum_{E\in\mathcal L}\gamma'_E\ D(\dim E-c)\,2^{-(\dim E-c)},$$
where $\mathcal L$ is the intersection lattice and $\gamma'_E\le M$ counts the distinct relative phases attached to $E$. For the lattice flats $E=A_j$ themselves (the pieces' own blocks) the term is $D(m_j)2^{-m_j}$ with no loss. The same substitution $\dim E\to\dim E-c$ holds in Theorem 3.5, Cor 3.4 and Theorem 5.3. In particular Cor 3.4 holds verbatim with $r_\ast$ replaced by $r_\ast+c$.
*Proof.* As in Theorem 2.4, $\bar\Phi\tau_j=\sum_i\psi_{ij}\mathbf 1_{\{x\in A_j:j(x)=i\}}$ up to constants. Möbius inversion writes each atom indicator as $\sum_{E'}\mu(E',E)\mathbf 1_{E'}$ over lattice flats $E'\subseteq W_{ij}$. The function $\psi_{ij}\mathbf 1_{E'}$ is invariant, up to a character, under $K_{ij}\cap\vec E'$, which has dimension $\ge\dim E'-c$ because $K_{ij}$ has codimension $\le c$ in $\vec W_{ij}\supseteq\vec E'$. By Lemma 1.2 its Fourier support is one coset of $(K_{ij}\cap\vec E')^\perp$. Lemma 1.3 gives cost $\le D(\dim E'-c)2^{-(\dim E'-c)}$. Sum over blocks as in Theorem 1.4. $\square$

**So the answer to (1) is yes.** Near-agreement on cosets of a codimension-$O(\log M)$ subspace costs only $O(\log M)$ in every exponent. On flats of dimension $\ge r_\ast+c=O(\log n)$ everything in §§1–5 goes through.

The only real issue is the same as for holonomy: **low-dimensional lattice flats where the defect jumps**, i.e. deep intersections of many web pieces. Theorem 3.5 absorbs them into the exceptional set when their total layer content is $o(N)$ and their directional Kraft sum against the web's blocks is $\le\tfrac12$. For a web of near-duplicates (each step of codimension $\le2\log_2(4M)$), an $s$-fold intersection has codimension $\le2s\log_2(4M)$. So lattice flats of dimension $<T$ need $s\ge(m-T)/(2\log_2(4M))$ pieces through them, i.e. multiplicity $n^{\Omega(1)}/\log n$ at those points. **Conjecture 6.2:** in route 11's residual, points of multiplicity $\ge n^{\Omega(1)}$ carry $o(N)$ layer points. This would make the lattice issue vanish. I have not proved it; it is a counting statement about heavy webs.

### 6.2 Question 2 (Q 7.3): can a near-agreeing web imitate a non-agreeing piece locally?

**Proposition 6.3 (a glued web cannot approximate a wild piece on a flat). Proved.** Let $Y=\Phi\cdot\mathrm{span}\{\chi_\xi:\xi\in\bigcup_t(\xi_t+R_t^\perp)\}$. By Theorems 1.4, 2.4 and 6.1 this contains the span of any glued or near-agreeing web, defect blocks included. Let $s=2^{-m/2}\omega\mathbf 1_A$ be a stabilizer piece and $F\subseteq A$ a subflat. Suppose $\bar\Phi\omega\vert_F$ is a constant times a stabilizer phase $\psi_F$ with radical $R_F$, of dimension $r_F$. This holds, e.g., when $F$ lies in one web piece $A_l$ and $\Phi=\omega_l$ there; then $\psi_F$ is the relative phase of $s$ and piece $l$. Then for every $w\in Y$,
$$\lVert\mathbf 1_F(s-w)\rVert^2\ \ge\ (1-\kappa_F)\lVert\mathbf 1_Fs\rVert^2,\qquad \kappa_F=\sum_t2^{-\mathrm{codim}_{X_t}(X_t\cap R_F)},\quad X_t=R_t\cap\vec F .$$
*Proof.*
- Restricted to $F$, $\chi_\xi$ depends only on $\xi$ modulo $\vec F^\perp$. The image of $R_t^\perp$ in the dual of $\vec F$ is the annihilator of $X_t=R_t\cap\vec F$. So $\bar\Phi\mathbf 1_FY$ lies in the span of the $F$-characters in $S_F=\bigcup_t(\text{a coset of }X_t^{\perp_F})$.
- $\bar\Phi\mathbf 1_Fs$ is a constant times $\psi_F\mathbf 1_F$. Its $F$-Fourier transform is flat on one coset of $R_F^{\perp_F}$, of size $2^{f-r_F}$ where $f=\dim F$.
- The $F$-characters are orthogonal on $F$, and multiplication by $\bar\Phi$ is unitary. So the squared norm of the best approximation, as a fraction of $\lVert\mathbf 1_Fs\rVert^2$, equals $\lvert S_F\cap\mathrm{supp}\rvert\,2^{-(f-r_F)}$.
- That is $\le\sum_t\lvert X_t^{\perp_F}\cap R_F^{\perp_F}\rvert2^{r_F-f}=\sum_t2^{r_F-\dim(X_t+R_F)}=\kappa_F$. $\square$

**Corollary 6.4 (constant fraction of the support). Proved.** Let $A'\subseteq A$ be covered by subflats $F_1,\dots,F_q$ of $A$ with multiplicity $\le\mu$. Suppose each $F_i$ satisfies the hypothesis of Prop 6.3 with $\kappa_{F_i}\le\kappa$. If $\lVert\mathbf 1_{A'}(s-w)\rVert^2\le\epsilon\lVert\mathbf 1_{A'}s\rVert^2$ for some $w\in Y$, then $\epsilon\ge(1-\kappa)/\mu$.
*Proof.* $\mu\lVert\mathbf 1_{A'}(s-w)\rVert^2\ge\sum_i\lVert\mathbf 1_{F_i}(s-w)\rVert^2\ge(1-\kappa)\sum_i\lVert\mathbf 1_{F_i}s\rVert^2\ge(1-\kappa)\lVert\mathbf 1_{A'}s\rVert^2$. $\square$

**What this says for Q 7.3.**
- A "non-agreeing" piece $s$ is one whose relative phase with the web piece covering $F$ has small radical, $r_F<r_\ast$.
- A near-agreeing web of pieces of dimension $\ge T$ has blocks with $\dim X_t\ge\dim(\vec A_l\cap\vec F)-c$. For $F=A\cap A_l$ this is $\ge f-c$ (Theorem 6.1).
- Then $\kappa_F\le\sum_t2^{r_F-\dim X_t}\le(\#\text{blocks})\,2^{r_\ast+c-f}$, which is exponentially small once $f\ge r_\ast+c+\log_2(\#\text{blocks})+2$.
- **So no.** The span of a near-agreeing web cannot approximate a non-agreeing stabilizer piece on any region covered with bounded multiplicity by high-dimensional overlaps with the web. The approximation error is at least $(1-o(1))/\mu$ of the piece's mass there.

The caveats are the same two as before:
- (i) low-dimensional blocks (deep lattice flats) inflate $\kappa_F$ through small $X_t$;
- (ii) regions of $A$ covered only by *many small* overlaps (large $\mu$, or $F_i$ of dimension $O(\log n)$) are not controlled.

This is again residual (R3) of §5.

## Hand-back

**Main results.**
1. **Proved, Theorem 1.4 (twisted Fourier frame).** For *any* unimodular $\Phi$, not necessarily a stabilizer phase, a family whose twisted pieces $\bar\Phi\tau_j$ have Fourier support in cosets $\xi_{jt}+R_{jt}^\perp$ captures
$$\mathrm{cap}\le\sum_{j,t}\Sigma(R_{jt})/N\le\sum_{j,t}D(r_{jt})2^{-r_{jt}} .$$
There is no hypothesis on conditioning, overlaps or branching. The proof is two lines: the projections $\hat P_{\xi+R^\perp}$ all commute, and the layer puts at most a $D(r)2^{-r}$ fraction of its mass on any coset of a codimension-$r$ dual subspace (rigidity inside the cosets). Every piece is tame of order $r_\Phi(\tau_j)$, its twisted radical.
2. **Proved, Cor 1.5, answer to (A).** For flats of dimension $\ge D_0$, $\lVert f\vert_\Lambda\rVert_1^2\le M\,D(D_0)2^{-D_0}N\,\lVert f\rVert_2^2$. This is $\le\rho_k\lVert f\rVert_2^2$ once $D_0\ge k\log_2n+\log_2M+O_k(\log\log n)$. So **the phase-free inclusion–exclusion problem has no amplification at all in dimension $\gtrsim\log n$; capture is exponentially small.** The Möbius function never enters when there is one gluing phase.
3. **Proved, Prop 2.3 and Theorem 2.4 (meaning of gluing; answer to (B)).**
   - Strict gluing $\Leftrightarrow$ the agreement cocycle $c_{jl}$ is a coboundary. That means trivial holonomy on cycles of the overlap graph; triangles with a common point are automatically flat.
   - It cannot be assumed: drifting webs have $H^1\ne0$.
   - It is not needed: with pairwise affine agreement and **arbitrary holonomy**, $\mathrm{cap}\le\sum_{E\in\mathcal L}\gamma_ED(\dim E)2^{-\dim E}$ over the intersection lattice (Möbius inversion of atoms into lattice flats).
   - So holonomy helps an adversary only through low-dimensional lattice flats where the defect jumps. By Theorem 3.5 those can be absorbed into an exceptional set when their layer content is small.
   - Prop 2.5 (partly Sketch): $\pm1$ holonomy on disjoint cuts is removed by characters.
4. **Proved, Theorems 3.3 and 3.5 (one-shot hybrid).** Private pieces (03's private mass), low pieces and any exceptional flats (coverage), and $\Phi$-tame pieces modulo the exceptional set (Fourier cost) combine with a loss governed only by the **directional Kraft sum** $\theta^2=\sum_{A\text{ low}}\sum_{R\text{ tame}}2^{-\mathrm{codim}_R(R\cap\vec A)}$ (Lemma 3.2).
   - Cor 3.4: on the class "heavy pieces are low (dimension $\le T$) or glued with a $2\log_2M$ dimension gap", $\chi_\delta=\Omega_k((1-\delta^2)n^k/(T^k+1))$, i.e. **$a=1+o(1)$ for $T=\mathrm{polylog}$, superquadratic for $T\le n^{1-2/k-\epsilon}$**.
   - The class contains all strictly or affinely glued webs of any shape: 02's drifting covers with agreeing phases, route 47's interlacing example, $\pm1$-linear families, and close pairs with low-rank disagreement.
5. **Proved, Theorem 5.1 (sharpened anatomy).** A counterexample needs, **for every gluing phase $\Phi$**, wild (non-glueable) heavy pieces of dimension $\ge c_knM^{-1/k}$ covering a constant fraction of $\Lambda_k$, or a violated directional Kraft condition (the window).
6. **Proved, Prop 5.2 and Theorem 5.3 (multi-class Gershgorin).** Several classes, each glued by its own $\Phi_i$, combine as long as the cross-class matrix $B$ has norm $\le\tfrac12$. The cross entries are Gauss-sum gains $2^{-\mathrm{rk}(W)/2}$ times Kraft factors. Consequence: on flats of dimension $\ge2\log_2M+O(1)$, **Kerdock-type big clusters cannot occur**, since $M\ll2^{\sigma/2}$.
7. **Proved, Observation 5.4 and Lemma 5.5.** In dimension $>r_\ast+2\lambda=O(\log n)$ every overlap is near-agreeing or near-orthogonal. So the residual is a colouring problem, obstructed only by **frustrated cycles** (quadratic holonomy). By rank subadditivity these need length $\ge n^{\Omega(1)}/\log n$ or a common intersection of polynomial codimension.
8. **Conjecture 5.6:** quadratic holonomy gives no gain.
9. **Proved, Theorem 6.1 (route 11 request 1).** Webs whose pairs agree only on the cosets of a codimension-$c$ subspace of each overlap (relative rank $\le c$), with any holonomy, satisfy all of §§1–5 with every exponent $\dim E$ replaced by $\dim E-c$. So near-agreement with $c=O(\log M)$ costs $O(\log M)$ dimensions and nothing else. The lattice caveat remains; Conjecture 6.2 (high-multiplicity points carry $o(N)$ layer points in route 11's residual) would remove it.
10. **Proved, Prop 6.3 / Cor 6.4 (route 11 Q 7.3).** The answer is **no**. A near-agreeing (or glued) web cannot approximate a non-agreeing stabilizer piece $s$ on a flat $F\subseteq\mathrm{supp}\,s$. The best relative approximation is $\le\kappa_F=\sum_t2^{-\mathrm{codim}_{X_t}(X_t\cap R_F)}$, which is exponentially small when the web's blocks meet $F$ in dimension $\gg r_F$ (the relative radical). On a region covered by such flats with multiplicity $\mu$, the error is $\ge(1-\kappa)/\mu$ of $s$'s mass there. It is uncontrolled only on regions covered solely by many small overlaps, residual (R3).

**Best exponent.** Unconditionally on all approximants: nothing new. On the classes of items 4 and 6: $a=1+o(1)$, i.e. $\chi_\delta=\tilde\Omega(n^k)$ ($\tilde\Omega(n^3)$ at $k=3$), superquadratic whenever the low part has dimension $\le n^{1-2/k-\epsilon}$. Neither class is contained in any earlier one: the glued webs have unbounded branching, drift and ill-conditioning.

**What remains (precise).**
- (R1) **Window / nested directions:** $\theta>\tfrac12$. There are complete dimension ladders with nested directions between the low part and the glued part; nested chains are the model, and 04's shells close those.
- (R2) **Frustrated cycles:** polynomially long drifting cycles of near-duplicate flats whose relative quadratic twist accumulates to near-full rank on a forced-across overlap.
- (R3) **Many small disagreeing overlaps** whose total layer content is $\Omega(N)$ (the caveat to Observation 5.4).

(R2) and (R3) replace "heavy near-duplicate webs" from 03 Thm 6.1: agreement, holonomy on few flats, low-rank disagreement and Kerdock-type near-orthogonality are all now priced.

**Next step.** A hybrid of Theorem 1.4 with fidelity pricing: a bound in which a *wild block* (a stabilizer-type function $\psi\mathbf 1_W$ of low radical attached to a glued class) is charged $O(F)$ instead of its Fourier cost $D(r_W)2^{-r_W}$. That would close (R2) (one cut per cycle) and most of (R3). Concretely: for $Y=\Phi\cdot\hat F_S$ and one extra stabilizer-type vector $s$, is $\mathrm{cap}(Y+\mathbb Cs)\le\mathrm{cap}(Y)+C\,\lvert\langle s,u\rangle\rvert^2/\mathrm{dist}(s,Y)^2$ controlled by the angle between $s$ and $Y$? Lemma 3.2's Schur computation gives that angle when $W$'s direction is transverse to the class blocks.

**Needs from other routes.**
- **Referee:** Lemma 1.3 / Theorem 1.4 (short, and they carry everything), Theorem 2.4 (Möbius step), Lemma 3.2 (Schur test), Theorem 3.5, Prop 5.2 (Gauss-sum modulus and coset support of $\psi_W\mathbf 1_W$), and Lemma 5.5 (rank drop $\le2q$ for the symmetric form $\beta_\psi$, including the $\mathbb Z_4$ diagonal).
- **02 (zoo):** any adversary in (R1)–(R3), especially a long drifting cycle of near-duplicate $n^{1/3}$-dimensional flats with accumulated quadratic twist. Every other high-dimensional configuration is now in a proved class.
- **03:** merge Theorem 3.5 with 03's clean-fraction Theorem 6.4. Clean doubly covered near-orthogonal overlaps should be allowed to count as private for *heavy* pieces too, which would shrink (R3).
- **04/06:** (R1) is the window wall in directional form. A shell decomposition (04 Cor 5.2) of the tame part along nested directions, combined with Theorem 3.3, might close it.
