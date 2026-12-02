# Referee report U4: hilbert.tex 1-136 (Theorem 6.1, assembly of Theorem 1.1)

Source: openai/math @ 3344da59, preprint "Euclidean geometry in the asymptotic spectrum of tensors" (2026-11-24).
Card decided conditionally: S41801.

## 0. Definitions read (intro.tex 1-58, 165-215)

- Spectral point (intro 13-18, prices.tex 23-27): $F\ge0$, $F(0)=0$, $F(1)=1$, monotone under restriction, $F(X\otimes Y)=F(X)F(Y)$, $F(X\oplus Y)=F(X)+F(Y)$, on a set of $\ge2$ sites. This is exactly the definition in card S41561 (complex spaces, $|S|\ge2$).
- $W(S)$ (intro 27-37): mean width of the hull, normalised so a segment has its length; $W(S)=\sqrt{2\pi}\,\mathbb E\max_{s\in S}\langle g,s\rangle$, $g$ standard Gaussian in the span; translation invariant; singleton $0$.
- Theorem 1.1 (intro 39-58): (1) wire costs $\|u-v\|$, $H(\Delta_S(q))=W(S)\log_2 q$; (2) for each finite $S$ of positive diameter a spectral point $F_S$ with $H(T;x)=W(S)\log_2F_S(T)$, grouping indices and adjoining one-dimensional factors at unused sites; enlarging $S$ leaves $H$ unchanged; (3) for $T\ne0$, $H$ depends only on the labeled distances $\|x_i-x_j\|$, and $H(T;tx)=tH(T;x)$, $t\ge0$.
- Spectral flat of dimension $d$ (intro 170-172; ew.tex 3-5): a copy of $\mathbb R^d$ with compatible spectral prices whose binary wires cost their Euclidean lengths. Theorem 1.2 (intro 174-177): flats of every positive finite dimension over every field. Taken as hypothesis.
- Spectral space (prices.tex 76-85): metric space with prices for all finite placements; trivial slots do not change prices; wire price = distance; on each finite $S$ of positive diameter, prices $=\delta(S)\log_2F_S$ with $\delta(S)=H(\Delta_S(2))$.
- Used inputs, taken as given: (eq:move) $|H(T;x)-H(T;y)|\le\sum_i d(x_i,y_i)\log_2q_i$ (prices 70-72); Lemma 5.1 (lem:homogenization, ew 12-17): every flat admits a compatible price system, same wire distances, translation invariant, jointly convex, positively homogeneous; Theorem 5.3 (thm:flatlaw, ew 161-165): if $\mathbb R^D$ embeds isometrically in a spectral space then $\delta(V)=W(V)$ for finite nonempty $V\subseteq\mathbb R^D$.

## 1. Theorem 6.1 statement (hilbert 12-20)

$F$ a field with spectral flats in every finite dimension, $K$ a real Hilbert space. Claimed: a compatible spectral price system $H$ on $K$ over $F$, wire distance = Hilbert distance, $H(T;\cdot)$ jointly convex, depends only on labeled distances, $H(T;tx)=tH(T;x)$ for $t\ge0$.

Implicit in the claim "spectral price system" is that the scale on $S$ is $\delta(S)$; the proof (lines 92-99) identifies it as $W(S)$, which is what Theorem 1.1(2) needs. Statement is clear.

## 2. Gaussian isometries and the variance bound (Maurey-Pisier)

**Lines 23-31.** For each $N$ a flat $\mathbb R^N$ with prices $H_N$ from Lemma 5.1. Since $H_N$ keeps the wire distances, $d(x_i,y_i)=\|x_i-y_i\|$ in (eq:move), giving (6.1) $|H_N(T;x)-H_N(T;y)|\le\sum_ib_i\|x_i-y_i\|$ with $b_i=\log_2d_i$. Correct; coincident legs allowed because placements may repeat sites (prices 64-66).

**Lines 33-45.** Finite family of labeled congruent triples $(T,x,y)$, $E$ finite-dimensional containing all sites, $m=\dim E$, $A=G/\sqrt N$, $G\in\mathbb R^{N\times m}$ i.i.d. $N(0,1)$. Fine; $E=\{0\}$ trivial.

**Lipschitz constant (46-48).** $f_x(G)=H_N(T;Gx/\sqrt N)$ (coordinates of $x_i$ in an orthonormal basis of $E$). By (6.1),
$|f_x(G)-f_x(G')|\le N^{-1/2}\sum_ib_i\|(G-G')x_i\|\le N^{-1/2}\sum_ib_i\|x_i\|\,\|G-G'\|_{op}\le N^{-1/2}\big(\sum_ib_i\|x_i\|\big)\|G-G'\|_F$.
So $L=N^{-1/2}\sum_ib_i\|x_i\|$ in the Frobenius (= Euclidean on entries) metric. Correct. The function that is Lipschitz is $G\mapsto H_N(T;AG\text{-placement})$, i.e. the price of the image placement, and the Lipschitz norm comes only from (eq:move); no structure of $H_N$ beyond the flat's Euclidean wire distances is needed.

**Equal means (48-52).** Equal labeled distances give equal Gram matrices of $x_i-x_1$ and $y_i-y_1$, hence a linear isometry between their spans, which extends to an orthogonal $Q$ of $E$ (both spans lie in $E$, finite-dimensional, orthogonal complements of equal dimension). So $y_i=Qx_i+v$, $v=y_1-Qx_1\in E$. Then $H_N(T;Ay)=H_N(T;AQx+Av)=H_N(T;AQx)$ by translation invariance (Lemma 5.1), and $GQ\overset{d}{=}G$ for every $Q\in O(m)$ (rows of $G$ are i.i.d. $N(0,I_m)$, invariant under all of $O(m)$, including $\det Q=-1$). Hence $\mathbb E f_y=\mathbb E f_x$. Correct; note reflections are covered because Gaussian invariance holds for the full orthogonal group.

**Variance (54-66).** $G'$ independent copy, $Z_s=G\cos s+G'\sin s$, $\dot Z_s=-G\sin s+G'\cos s$. The pair $(Z_s,\dot Z_s)$ is a rotation of $(G,G')$, so it is again an i.i.d. standard Gaussian pair: $\dot Z_s$ standard and independent of $Z_s$. Checked:
- $2\operatorname{Var}f(G)=\mathbb E(f(G')-f(G))^2$: standard for i.i.d. $G,G'$ (finite second moment since $f$ is Lipschitz).
- $f(G')-f(G)=\int_0^{\pi/2}\langle\nabla f(Z_s),\dot Z_s\rangle ds$; Cauchy-Schwarz on $[0,\pi/2]$: $(\int_0^{\pi/2}h)^2\le\frac\pi2\int_0^{\pi/2}h^2$. Taking expectations (Fubini) gives the middle term.
- $\mathbb E\langle\nabla f(Z_s),\dot Z_s\rangle^2=\mathbb E\|\nabla f(Z_s)\|_F^2\le L^2$ by independence; integral over length $\pi/2$ gives $\frac\pi2\cdot\frac\pi2L^2=\frac{\pi^2}4L^2$.
So $\operatorname{Var}f\le\frac{\pi^2}8L^2=O(N^{-1})$ with constant $\frac{\pi^2}{8}(\sum_ib_i\|x_i\|)^2$. Correct, dimension-free (the ambient dimension $Nm$ does not enter).
- Mollification (66): $f_\delta=f*\rho_\delta$ is smooth, $L$-Lipschitz, $\|f_\delta-f\|_\infty\le L\delta\,\mathbb E\|Y\|$, so variances converge. Correct.

**Chebyshev (67-68).** $\Pr(|f_x-\mathbb Ef_x|\ge\varepsilon/4)\le16\operatorname{Var}/\varepsilon^2=O(1/N)$; union over the finitely many placements still $\to0$. Together with equal means: $|f_x-f_y|<\varepsilon/2$ for all triples w.p. $\to1$. Correct.

## 3. Polar factor, subnet limit, spectral points, scale W(S)

**Polar factor (69-74).** $A^*A=G^\top G/N\to I_m$ entrywise in probability (weak law of large numbers; entries are averages of $N$ i.i.d. products with mean $\delta_{jk}$), hence in operator norm since $m$ is fixed. When $A^*A$ is invertible, $J=A(A^*A)^{-1/2}$ satisfies $J^*J=I_m$, so $J\colon E\to\mathbb R^N$ is a linear isometry. $\|J-A\|\le\|A\|\,\|(A^*A)^{-1/2}-I\|$ and $\|A\|=\|A^*A\|^{1/2}\to1$, so $\|J-A\|\to0$ in probability. By (6.1), $|H_N(T;Jx)-H_N(T;Ax)|\le\|J-A\|\sum_ib_i\|x_i\|$, below $\varepsilon/4$ w.p. $\to1$. Combining: $|H_N(T;Jx)-H_N(T;Jy)|<\varepsilon/4+\varepsilon/2+\varepsilon/4=\varepsilon$ on an event of positive probability for large $N$, so such a deterministic $J$ exists. Correct.

**Directed set (76-81).** Indices $(E,\mathcal C,q)$, ordered by $E\subseteq E'$, $\mathcal C\subseteq\mathcal C'$, $q\le q'$. Directed: $(E+E',\mathcal C\cup\mathcal C',\max(q,q'))$ is an upper bound ($E+E'$ finite-dimensional). For each index pick $N$, $H_N$ and $J$ with error $<1/q$. $B=J\circ P_E$ is a linear contraction $K\to\mathbb R^N$ ($E$ finite-dimensional, hence closed, so $P_E$ exists in any real Hilbert space, also non-separable). Correct.

**Boundedness (82-86).** $H_N(T;0)=0$ (all legs at one site, prices 73-74) and (6.1) give $|H_N(T;Bx)|\le\sum_ib_i\|Bx_i\|\le\sum_ib_i\|x_i\|$. The lower bound $0$ in the text actually comes from $F\ge1$ on nonzero tensors ($1\le T$, prices 21), not from transport; harmless, since $[-\Sigma,\Sigma]$ would do equally well for compactness. Tychonoff on the product over all pairs $(T,x)$ (a set: tensors in standard coordinate formats over $F$, placements in $K^r$) gives a convergent subnet. Correct.

**Congruence in the limit (87-89).** Given a triple $c=(T,x,y)$, the index $\alpha_c=(E_c,\{c\},q_0)$ satisfies: every index $\ge\alpha_c$ has $c\in\mathcal C$, sites in $E$ (so $Bx=Jx$, $By=Jy$), tolerance $<1/q\le1/q_0$. A subnet is eventually above any fixed index of the original directed set, so $|H(T;x)-H(T;y)|\le1/q_0$ for every $q_0$, hence $=0$. Correct. Every pair of labeled-congruent placements in $K$ is some such $c$, so $H(T;\cdot)$ depends only on labeled distances.

**Convexity and homogeneity (89-90).** For each index $x\mapsto H_N(T;Bx)$ is jointly convex (convex $\circ$ linear) and $H_N(T;B(tx))=tH_N(T;Bx)$ for $t>0$ (Lemma 5.1), $t=0$ by $H_N(T;0)=0$. Pointwise limits preserve both. Correct.

**Compatibility across $S$.** The limit $H(T;x)$ is one function of $(T,x)$ obtained along one subnet, not a separate limit per $S$. So "enlarging $S$ leaves $H$ unchanged" is automatic. The only $S$-dependent object is $F_S$, built below from the same $H$.

**Spectral points with scale $W(S)$ (92-99).** Fix $S$ finite, $\operatorname{diam}S>0$. Indices with $S\subseteq E$ are cofinal, so eventually $B|_S=J|_S$ is an isometry onto $BS\subset\mathbb R^N$, in particular injective. The flat $\mathbb R^N$ with $H_N$ is a spectral space (Lemma 5.1), so Theorem 5.3 with $D=N$ gives $\delta_N(BS)=W(BS)$, and $W(BS)=W(S)$ because $W$ is computed in the affine span and $J$ is an isometry of affine spans (Gaussian formula is invariant under linear isometries). $W(S)>0$ since $W(S)\ge\operatorname{diam}S$ (prices (2.1), or directly: the segment of a diametral pair). Then $F^\alpha(T)=2^{H_N(T;Bx_T)/W(S)}$, $T$ a tensor on $S$ with its legs placed by the bijection $S\to BS$, is a spectral point on $S$ (definition of spectral space, scale $\delta_N(BS)=W(S)$). Along the subnet $F^\alpha(T)\to2^{H(T;x_T)/W(S)}$ for $T\ne0$ and $F^\alpha(0)=0$; spectral points on $S$ are closed under pointwise limits (prices 31-34; all axioms are closed conditions). Hence $H(T;x)=W(S)\log_2F_S(T)$. Correct. The scale is identified at every index by the flat law, not after the limit; the limit $\delta(S)=H(\Delta_S(2))=W(S)$ is then consistent with $F_S(\Delta_S(2))=2$.

**Remaining claims (100-102).** Grouping coincident legs and adjoining trivial slots hold for each $H_N$ (spectral space axioms) and for the pulled-back placements, so in the limit. Singleton price $0$ and wire price $\|u-v\|$: at each index with $u,v\in E$, $H_N(E_{uv}(2);Bu,Bv)=\|Ju-Jv\|=\|u-v\|$. Correct.

Conclusion for Theorem 6.1: every step follows from the given inputs. No gap found.

## 4. Assembly of Theorem 1.1 (hilbert 105-119)

- Theorem 1.2 supplies the hypothesis of Theorem 6.1 over every field (105-107). Then Theorem 6.1 gives (2) (spectral points $F_S$ with scale $W(S)$, grouping, trivial slots, compatibility), (3) (labeled distances, homogeneity) and the wire part of (1).
- Shared label (108-119): fix $a\in S$; $a+\operatorname{span}(S-a)$ is a finite-dimensional Euclidean subspace of the spectral space $(K,H)$, so Theorem 5.3 applies to it and gives $\delta(S)=W(S)$; the diagonal scaling rule $H(\Delta_S(q))=\delta(S)\log_2q$ (prices 46-48) gives $H(\Delta_S(q))=W(S)\log_2q$. Alternatively it already follows from the proof of 6.1 (scale $W(S)$ at every index). Singleton: $\Delta_S(q)$ is a nonzero local vector, price $0=W$. Two sites: segment, $W=$ distance. $q=1$: price $0$. Correct.
- The Gaussian formula on line 116 with $g$ in $\operatorname{span}(S-a)$ agrees with intro 34 by translation invariance (intro 36-37).

Optional lines 121-136 (read, checked briefly): seminorm modulo translation (midpoint convexity + homogeneity gives subadditivity; reflection $x\mapsto-x$ is an isometry, so symmetry by (3)); $H(T;Lx)\le\|L\|H(T;x)$ via $L'=U\Sigma V^\top$ on $V=U_0+L(U_0)$, $\Sigma\in\operatorname{conv}\{\operatorname{diag}(\pm1)\}$ since singular values lie in $[0,1]$, then joint convexity and orthogonal invariance. Correct.

## 5. S41801 items (a)-(d)

Take Theorem 1.1 with $K=\mathbb R^2$, $k=\mathbb C$; set $P=H$. Spectral points of the preprint coincide with S41561's definition (Section 0), and Theorem 1.1(2) requires positive diameter, so $|S|\ge2$ as S41561 needs.

- Existence of $P(T;x)$ for every nonzero complex tensor placed at finitely many planar sites: Theorem 1.1. Yes.
- $P(T;x)=W(S)\log_2F_S(T)$ on any finite $S\supseteq\{x_i\}$ of positive diameter, with grouping and one-dimensional factors at unused sites; enlarging $S$ preserves $P$: Theorem 1.1(2) verbatim. Yes.
- **(b) Semiperimeter vs mean width.** For a convex body $C\subset\mathbb R^2$, write $g=\rho u_\theta$; $\rho,\theta$ independent, $\mathbb E\rho=\sqrt{\pi/2}$, so $\mathbb E\max_{s}\langle g,s\rangle=\sqrt{\pi/2}\cdot\frac1{2\pi}\int_0^{2\pi}h_C(\theta)d\theta=\sqrt{\pi/2}\,\frac{\operatorname{per}(C)}{2\pi}$ by Cauchy's formula (valid for any position of the origin, since $\int\cos\theta=\int\sin\theta=0$). Times $\sqrt{2\pi}$: $W=\operatorname{per}(C)/2$. Degenerate cases: a segment of length $\ell$ has $\int h=2\ell$, so $W=\ell$ (also directly: $\sqrt{2\pi}\,\ell\,\mathbb E Z^+=\ell$); a point has $W=0$ (intro 31). Computing $g$ in $\mathbb R^2$ instead of the span of a collinear $S$ changes nothing (project $g$). So the card's conventions (semiperimeter; segment length if collinear; $0$ for a singleton) define exactly the preprint's $W$. Yes.
- $\Delta_A(2)$ has price $W(A)$ for nonempty $A$: Theorem 1.1(1) with $q=2$ ($\log_22=1$); singleton gives $0$. Binary wire: $W(\{a,b\})=\|a-b\|_2$ (also $a=b$: local vector, price $0$). Yes.
- **(a) Congruence.** If $y_i=g(x_i)$ for an isometry $g$ of $\mathbb R^2$ (rotation, translation, or reflection), then $\|y_i-y_j\|=\|x_i-x_j\|$ for all labeled pairs, so $P(T;y)=P(T;x)$ by Theorem 1.1(3). Reflections need no separate argument since (3) is stated through distances; and its proof (hilbert 49-52) uses $GQ\overset d=G$ for all $Q\in O(m)$, including $\det Q=-1$. Conversely equal labeled distances in $\mathbb R^2$ imply congruence, so (3) and the card's wording are equivalent in the plane. "Labeled" matters: permuting legs is not claimed, and the card does not claim it. Yes.
- **(c) Scaling.** $P(T;\eta x)=\eta P(T;x)$ for $\eta>0$ is (3) with $t=\eta$ (scaling about the origin; about any center by translation invariance, which is a special case of (a)). Yes.
- **(d) Flat dimensions.** In the plane, $\dim E=m\le2$, but the proof needs flats $\mathbb R^N$ with $N\to\infty$: the variance bound $\frac{\pi^2}{8}N^{-1}(\sum b_i\|x_i\|)^2$ and $A^*A\to I_m$ only give tolerance $\varepsilon$ for $N\ge N(\varepsilon,\mathcal C)$, and the net needs $\varepsilon=1/q\to0$. So the argument uses spectral flats of arbitrarily large finite dimension (equivalently of every finite dimension: an isometric copy of $\mathbb R^{N'}\subset\mathbb R^N$ inside a flat is itself a flat, ew 3-5). A single 2-dimensional flat (Lemma 5.1 + Theorem 5.3 with $D=2$) would already give every clause of S41801 except congruence invariance: existence, $F_S$ with scale $W(S)$, compatibility, the $\Delta_A$ formula, wires, translation invariance and scaling. Rotation and reflection invariance is exactly what the high-dimensional randomisation buys; the preprint gives no route to it from dimension 2 alone (averaging prices over $O(2)$ would not preserve additivity of $F_S$).

Nits (no effect on correctness): line 85 attributes the lower bound $0$ to transport; it comes from $F\ge1$ on nonzero tensors. Line 111 "this finite-dimensional flat" means $a+\operatorname{span}(S-a)$ inside the limit spectral space $(K,H)$; Theorem 5.3 applies since it only needs an isometric embedding of $\mathbb R^D$ in a spectral space.

## Verdict

Verdict U4: Correct
Verdict S41801 given Thm 1.2 and U1-U3: Correct
Flat dimensions used for the plane: spectral flats $\mathbb R^N$ of unboundedly large finite dimension $N\to\infty$ (so all finite dimensions), not only dimension 2; dimension 2 alone gives every clause except congruence (rotation/reflection) invariance

## 6. Addendum: card S41562 (coordinator request)

Sealed statement: for every finite noncollinear $J\subset\mathbb R^2$ there is a spectral point $\phi$ on the party set $J$ (S41561) with $W(J)\,d_\phi(a,b)=\|a-b\|_2$ for all $a,b\in J$, $W(J)$ the semiperimeter of the hull.

Derivation from Theorem 1.1 with $K=\mathbb R^2$, $k=\mathbb C$, $S=J$:
- $J$ noncollinear, so $|J|\ge3$ and $\operatorname{diam}J>0$; Theorem 1.1(2) gives a spectral point $F_J$ on $J$ (every site a party) with $H(T;x)=W(J)\log_2F_J(T)$ for tensors placed in $J$. The preprint's spectral point is S41561's (Section 0), over $\mathbb C$. Put $\phi=F_J$.
- For distinct $a,b\in J$, S41561's $E_{ab}=|00\rangle+|11\rangle$ on $a,b$ with one-dimensional factors elsewhere is the binary wire with trivial slots at the unused sites, which is how Theorem 1.1(2) evaluates it. Theorem 1.1(1): $H(E_{ab})=\|a-b\|$. Hence $W(J)\log_2\phi(E_{ab})=\|a-b\|$, i.e. $W(J)\,d_\phi(a,b)=\|a-b\|_2$.
- $a=b$: $d_\phi(a,a)=0$ by S41561's convention, and $\|a-a\|=0$. Holds.
- $W(J)$: for a noncollinear set the hull is a nondegenerate polygon and the preprint's mean width equals its semiperimeter (Cauchy computation in Section 5(b)). Matches the card.

Every step follows. No gap.

Flat dimensions needed: only dimension 2. The card uses wire prices and the scale on one set $J$, not congruence invariance. A spectral flat $\mathbb R^2$ over $\mathbb C$ (from Theorem 1.2) is a spectral space with Euclidean wire prices; on $J$ its prices are $\delta(J)\log_2F_J$ (spectral-space definition, prices 79-82), and Theorem 5.3 with $D=2$ gives $\delta(J)=W(J)$. Then $\phi=F_J$ works directly (Lemma 5.1 is not even needed). The route through Theorem 1.1 as written goes through Theorem 6.1, which uses flats of every finite dimension. That is more than the card needs.

Verdict S41562 given Thm 1.2 and U1-U3: Correct
