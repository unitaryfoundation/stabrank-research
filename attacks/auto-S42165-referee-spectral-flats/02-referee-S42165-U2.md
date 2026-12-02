# Referee report S42165, unit U2 (curvature.tex after Theorem 4.1)

## Source and unit

OpenAI, "Euclidean geometry in the asymptotic spectrum of tensors" (November 24, 2026), github.com/openai/math at commit 3344da59991ed94f9ba711217b29c1d760badfa6, file `build/curvature.tex`, read verbatim in the browser pane (raw LaTeX). Definitions were read from `build/prices.tex` and `build/intro.tex`.

Unit U2: subsections "Rigidity of normed planes" (Lemma 4.2 `lem:norm`), "Nonpositive curvature" (Theorem 4.3 `thm:geometry`, the sector-map argument, Lemma 4.4 `lem:catzero` and its equality clause, `eq:cur-mid`, `eq:cur-cn`, `eq:cur-quad`), and "Filling rectangles and cubes".

Card served: S42165 (preprint Theorem 1.2 `thm:flats`).

## Statements checked

- Lemma 4.2. Let $V$ be a real normed plane. If each finite subset of some nonempty open set in $V$ is realized at some scale by a spectral wire metric over the fixed field, then the norm comes from an inner product.
- Theorem 4.3. Every complete geodesic spectral space $X$ is CAT(0); every spectral space embeds with prices in such a space.
- Sector claim (unnumbered). If $a,b$ are constant-speed segments on $[0,R]$ (or rays) from $o$ with $d(a(r),b(r))=cr$, then $H(u,v)=[a(u+v),b(u+v)]_{v/(u+v)}$ has the distances $d(H(p),H(q))=\sqrt{Q(p-q)}$ of a positive semidefinite quadratic form $Q$.
- Lemma 4.4. For $m=[x,y]_{1/2}$: $d(z,x)^2+d(z,y)^2\ge 2d(z,m)^2+\frac12 d(x,y)^2$ (`eq:cur-mid`); at equality the sectors at $m$ spanned by the segments to $x,z$ and to $y,z$ are (possibly degenerate) Euclidean.
- `eq:cur-cn`: $d(z,[x,y]_s)^2\le(1-s)d(z,x)^2+s\,d(z,y)^2-s(1-s)d(x,y)^2$.
- `eq:cur-quad`: $d(A,C)^2+d(B,D)^2\le d(A,B)^2+d(B,C)^2+d(C,D)^2+d(D,A)^2$, with the stated equality consequences.
- Rectangle filling: four points with the six distances of a Euclidean $a\times b$ rectangle ($a,b>0$) have $d(E_s,F_t)^2=a^2(t-s)^2+b^2$ for $E_s=[A,B]_s$, $F_t=[D,C]_t$.
- Cube filling: corners with the distances of a scaled Euclidean cube span an isometric, compact, convex copy of the cube.

## Step-by-step check

### Lemma 4.2 (rigidity of normed planes)

Reading of the hypothesis. I read "realized at some scale by a spectral wire metric" as: there is a spectral point $F$ on the finite set (as parties) with $d_F=\sigma\|\cdot\|$ for some $\sigma>0$. In a spectral space this is exactly what a finite subset $S$ of positive diameter carries: $F_S$ with $d_{F_S}=d/\delta(S)$, so $\sigma=1/\delta(S)$. This is how the lemma is applied in the sector argument. Translation and positive dilation move any finite configuration into the open set and only rescale norm distances, which is absorbed in $\sigma$. Correct.

1. Choice of $\delta$. If (`eq:crossing-dual`) fails then $A_+^2+A_-^2>2S$. Since $\|f\|_*=\|g\|_*=1$, $A_\pm\le t+u$, so $A_\pm^2\le(t+u)^2\le 2S$; hence each $A_\pm^2>0$ (else the other exceeds $2S$). The interval $(S-A_-^2,\ A_+^2-S)$ is nonempty and its endpoints lie in $[-S,S]$, so an interior $\delta$ lies in $(-S,S)$. Then $\sqrt{S+\delta}<A_+$ and $\sqrt{S-\delta}<A_-$. Correct.
2. Norming vectors $z_\pm$ with $(tf\pm ug)(z_\pm)=A_\pm$, $\|z_\pm\|=1$: compactness of the unit sphere. Correct.
3. Center construction. For $T=\sum_{k\le r}P_k\otimes Q_k$ across a cut, wires from each terminal to the center on its side plus an $r$-dimensional wire between the centers, followed by contraction against $P$ and $Q$ at the centers, give $T$ by local restriction with trivial legs at the centers. Coincident roles are grouped at one party, which a spectral point on a finite set allows. Correct.
4. Price bound for $T_+$ (cut $X_+Y_+\mid X_-Y_-$, centers $\pm\epsilon z_+$). With $\log_2 d_X=nt+o(n)$, $\log_2 d_Y=nu+o(n)$, rank $\le 2^{n\sqrt{S+\delta}+o(n)}$ and $F(E_{ab}(q))=q^{\sigma\|a-b\|}$:
   $\log_2F(T_+)\le\sigma[\,2nt\|x-\epsilon z_+\|+2nu\|y-\epsilon z_+\|+2\epsilon n\sqrt{S+\delta}\,]+o(n)$,
   using $\|-x+\epsilon z_+\|=\|x-\epsilon z_+\|$ and $\|2\epsilon z_+\|=2\epsilon$. Dividing by $2n\sigma$ gives the displayed expression. For $T_-$ (cut $X_+Y_-\mid X_-Y_+$, centers $\pm\epsilon z_-$, terminal pairs $\{x,-y\}$ and $\{-x,y\}$) the same holds with $y\to -y$, $z_+\to z_-$, $\delta\to-\delta$. Correct.
5. First-order expansion. Differentiability at $x$ with derivative $f$: $\|x-\epsilon z\|=1-\epsilon f(z)+o(\epsilon)$; at $-y$ the derivative is $-g$, so $\|-y-\epsilon z_-\|=1+\epsilon g(z_-)+o(\epsilon)$. The leading terms are $t+u-\epsilon(A_+-\sqrt{S+\delta})+o(\epsilon)$ and $t+u-\epsilon(A_- -\sqrt{S-\delta})+o(\epsilon)$. I recomputed both signs; correct.
6. Contradiction. Order of quantifiers: $t,u,f,g$ give $\delta$; then $\epsilon$; then the finite configuration and one fixed realization $F$, $\sigma$; only then $n\to\infty$ with the tensors of Theorem 4.1 (valid over every field). $F(T_++T_-)\le F(T_+)+F(T_-)$ because an ordinary sum with common output spaces is a restriction of the direct sum. The target $E_{x,-x}(d_X)E_{y,-y}(d_Y)$ has $\log_2 F=2n\sigma(t+u)+o(n)$, while both summands are at most $2^{2n\sigma(t+u-\eta)+o(n)}$ for some $\eta>0$. Contradiction. Zero summands are harmless. Correct.
7. Degenerate pairs $y=\pm x$ are covered (grouping at a party). They are also trivial: for $g=\pm f$ the inequality is an equality.
8. Density and hull. A norm on $\mathbb R^2$ is differentiable on a dense set (classical: a convex function on $\mathbb R^n$ is differentiable almost everywhere, Rockafellar Thm 25.5), and differentiability at $w$ is equivalent to differentiability at $w/\|w\|$. For unit $v$ and smooth unit $v_j\to v$ with derivatives $f_j$: $1\ge f_j(v)\ge f_j(v_j)-\|v-v_j\|\to1$. So the set $\mathcal D$ of derivatives has support function $\|\cdot\|$, the support function of the dual ball, and by Hahn-Banach $\overline{\mathrm{conv}}\,\mathcal D$ is the dual unit ball. Correct.
9. Extension to the dual ball. $\Phi(f,g)=\|tf+ug\|_*^2+\|tf-ug\|_*^2$ is jointly convex and continuous, and $\mathrm{conv}(\mathcal D\times\mathcal D)=\mathrm{conv}\,\mathcal D\times\mathrm{conv}\,\mathcal D$; a convex function bounded by a constant on a set is bounded on its closed convex hull. Correct.
10. Parallelogram law. For nonzero $a,b$ put $t=\|a\|_*$, $u=\|b\|_*$, $f=a/t$, $g=b/u$; zero cases are equalities. Substituting $a+b,a-b$ gives the reverse inequality. Jordan-von Neumann gives an inner product on the dual, and the dual of a Euclidean norm is Euclidean. Correct.

### Theorem 4.3 (nonpositive curvature)

Preliminary. In any spectral space interval points are unique when they exist: two candidates $w,w'$ for $[a,b]_t$ satisfy $d(w,w')\le(1-t)\cdot0+t\cdot0$ by `eq:wire-busemann` (Cor 3.4). Hence a geodesic space with spectral structure is uniquely geodesic, and every constant-speed segment from $a$ to $b$ passes through $[a,b]_t$ at parameter $t$. The proof uses this repeatedly.

Sector map, affine segments. Let $p_i=(u_i,v_i)$, $r_i=u_i+v_i$, $(u,v)=(1-\lambda)p_1+\lambda p_2$, $r=u+v$, and $w=[H(p_1),H(p_2)]_\lambda$. Since $a$ is a constant-speed segment, $a(r)=[a(r_1),a(r_2)]_\lambda$. By `eq:wire-busemann`, $d(w,a(r))\le(1-\lambda)d(H(p_1),a(r_1))+\lambda d(H(p_2),a(r_2))=c((1-\lambda)v_1+\lambda v_2)=cv$, using $d(H(p_i),a(r_i))=\frac{v_i}{r_i}\cdot cr_i$. Likewise $d(w,b(r))\le cu$. The sum is at most $c(u+v)=d(a(r),b(r))$, so both hold with equality and $w$ is the (unique) interval point $[a(r),b(r)]_{v/r}=H(u,v)$. The cases $r_i=0$ (origin) and $c=0$ (then $a=b$) are immediate. Correct.

Continuity. For $s=v/r$, $s'=v'/r'$: $d(H(u,v),H(u',v'))\le \max(\mathrm{speeds})\,|r-r'|+|s-s'|\,cr'$, and $d(H(u,v),o)\le cv+\mathrm{speed}(a)\,r$. Correct (filled in).

Seminorm. Because affine segments map to constant-speed geodesics, $d(H(p),H(q))$ equals the speed of the segment from $p$ to $q$. The comparison $N_q(v)\le N_p(v)$: with $q=(1-s)p+sz$, $q+hv=(1-s)(p+hv/(1-s))+sz$, so $H(q+hv)=[H(p+hv/(1-s)),H(z)]_s$ and $H(q)=[H(p),H(z)]_s$; `eq:wire-busemann` with common second endpoint gives $d(H(q+hv),H(q))\le(1-s)\cdot N_p(v)|h|/(1-s)$. Symmetry gives equality, so $N$ is independent of the interior point. Homogeneity is immediate and subadditivity follows from the triangle inequality through $H(p+hv)$. Hence $d(H(p),H(q))=N(q-p)$ on the interior and, by continuity, on the closed domain. Correct.

Rank two: $H$ is injective on the interior and isometric for the norm $N$; finite subsets of the open interior are finite subsets of the spectral space $X$, realized by $F_S$ at scale $1/\delta(S)$. Lemma 4.2 applies (over the same field) and $N$ is Euclidean. Rank at most one: a seminorm with nontrivial kernel on $\mathbb R^2$ is $|\ell|$ for a linear $\ell$ (or $0$), i.e. $\sqrt{\ell^2}$, a semidefinite form. So $d(H(p),H(q))^2=Q(p-q)$ with $Q$ positive semidefinite in all cases. Correct. (Completeness of $X$ is not used here; only geodesics and `eq:wire-busemann`.)

Dyadic passage to `eq:cur-cn` (asserted in one line; I filled it in). Let $\gamma(s)=[x,y]_s$, $L=d(x,y)$, $\psi(s)=d(z,\gamma(s))^2-s^2L^2$. For $s_1<s_2$ the midpoint of $[\gamma(s_1),\gamma(s_2)]$ is $\gamma(\frac{s_1+s_2}2)$ by uniqueness of geodesics, and `eq:cur-mid` there reads $d(z,\gamma(\bar s))^2\le\frac12(d(z,\gamma(s_1))^2+d(z,\gamma(s_2))^2)-\frac14(s_2-s_1)^2L^2$. Since $\frac{s_1^2+s_2^2}2-\bar s^2=\frac{(s_2-s_1)^2}4$, this is $\psi(\bar s)\le\frac12(\psi(s_1)+\psi(s_2))$. A continuous midpoint-convex function is convex, so $\psi(s)\le(1-s)\psi(0)+s\psi(1)$, which rearranges exactly to `eq:cur-cn`. Correct.

CAT(0) conclusion. `eq:cur-cn` for all $x,y,z$ in a geodesic space is the Bruhat-Tits CN inequality in its general form; Bridson-Haefliger Ch. II.1 (Exercise II.1.9(1), the CN characterization; equivalently the vertex-to-opposite-side comparison of Prop. II.1.7) gives CAT(0). Together with completeness, $X$ is a Hadamard space. The embedding assertion is Cor 3.4 (embedding into a complete uniquely geodesic spectral space) followed by the first assertion. Correct.

### Lemma 4.4 (squared midpoint inequality and equality clause)

1. Blow-up at $m$. The rescaled spaces $(X,j\,d)$ are spectral spaces (prices scaled by $j$), and the pointed ultralimit at $m$ is a spectral space over the same field by Sec. 2.4. It is geodesic because ultralimits of geodesic spaces are geodesic (Bridson-Haefliger I.5.53; the paper's "use representative segments"), and complete (ultralimits are always complete). The limit $\gamma_x(r)=\lim_\omega\sigma_x(r/j)$ of $\sigma_x(s)=[m,x]_s$ has $d_\omega(\gamma_x(r),\gamma_x(r'))=A|r-r'|$, so it is a constant-speed ray (constant if $A=0$). Correct.
2. Monotone ratio. For segments $a,b$ from $m$, $a(\lambda s)=[m,a(s)]_\lambda$, so `eq:wire-busemann` gives $d(a(\lambda s),b(\lambda s))\le\lambda d(a(s),b(s))$: $\rho(s)=d(a(s),b(s))/s$ is nondecreasing, bounded by the sum of speeds, and has a limit $c$ at $0^+$. Then $d_\omega(\gamma_a(r),\gamma_b(r))=\lim_\omega r\rho(r/j)=cr$. Correct.
3. Opposite rays. Since $m$ is the midpoint, $d(\sigma_x(s),\sigma_y(s))=2As$, so $\gamma_x,\gamma_y$ satisfy $d(\gamma_x(r),\gamma_y(r))=2Ar$. Correct.
4. Sector in the limit. The sector argument (valid in the limit space, which is a geodesic spectral space over the same field) applied to $(\gamma_x,\gamma_z)$ gives a semidefinite $Q$ with $Q(e_1)=A^2$, $Q(e_2)=B^2$; with $A,B>0$ define $u=Q(e_1,e_2)/(AB)\in[-1,1]$. Since $H(T,0)=\gamma_x(T)$ and $H(0,1)=\gamma_z(1)$, $d(\gamma_x(T),\gamma_z(1))^2=Q((T,-1))=T^2A^2+B^2-2TABu$. Same for $y$ with $v$. The displayed triangle inequality is correct, and $\sqrt{T^2A^2-2TABu+B^2}=TA-Bu+O(1/T)$ gives $u+v\le0$. Correct.
5. Inequality. By step 2, $d(z,x)=\rho_{xz}(1)\ge c_{xz}=d(\gamma_x(1),\gamma_z(1))=\sqrt{A^2+B^2-2ABu}$, likewise for $y$. Hence $d(z,x)^2+d(z,y)^2\ge 2(A^2+B^2)-2AB(u+v)\ge 2A^2+2B^2=2d(z,m)^2+\frac12 d(x,y)^2$. Correct.
6. Equality clause. Equality forces $\rho_{xz}(1)=c_{xz}$ and $\rho_{yz}(1)=c_{yz}$ (both terms are bounded below separately). A nondecreasing function equal at $1$ to its limit at $0^+$ is constant on $(0,1]$, so $d(\sigma_x(s),\sigma_z(s))=c_{xz}s$ on $[0,1]$ and the sector argument applies to the original segments in $X$ with $R=1$. This gives the stated Euclidean sectors. Correct.
7. Degenerate cases. $A=0$: $x=y=m$, both sides equal $2B^2$, the sector with a constant segment is trivially Euclidean. $B=0$: $z=m$, both sides equal $2A^2$; same. Correct.

### Equation `eq:cur-quad` and its equality consequences

Applying `eq:cur-mid` on $AC$ with $z=B$ and $z=D$ and adding: sum of side squares $\ge 2d(B,m)^2+2d(D,m)^2+d(A,C)^2\ge d(B,D)^2+d(A,C)^2$, since $d(B,D)^2\le(d(B,m)+d(m,D))^2\le 2d(B,m)^2+2d(m,D)^2$. Correct.

Equality forces $d(B,D)=d(B,m)+d(m,D)$ and $d(B,m)=d(m,D)$, so $m=[B,D]_{1/2}$ by uniqueness of interval points, and both applications of `eq:cur-mid` on $AC$ are sharp. Running the same derivation on the diagonal $BD$ (with $z=A,C$) yields the same total, so equality there too. Then at $B$: $d(A,B)^2+d(B,C)^2=2d(B,m)^2+\frac12d(A,C)^2=\frac12(d(A,C)^2+d(B,D)^2)$, and similarly at every vertex. Subtracting the identities at adjacent vertices gives $d(A,B)=d(C,D)$ and $d(B,C)=d(D,A)$. Correct.

### Filling rectangles

Model: $A=(0,0)$, $B=(a,0)$, $C=(a,b)$, $D=(0,b)$, $E_s=(sa,0)$, $F_t=(ta,b)$.

1. Quadrilateral equality. Diagonals squared sum to $2(a^2+b^2)$, the side squares sum to $2(a^2+b^2)$, so `eq:cur-quad` is an equality and $m$ is the common diagonal midpoint. Correct.
2. $d(E_s,m)$. Lemma 4.4 with $x=A$, $y=C$, $z=B$ is an equality (the vertex identity above), so the sector at $m$ spanned by $[m,A]$, $[m,B]$ is Euclidean with form $Q$. $Q$ is determined by $Q(e_1)=d(m,A)^2$, $Q(e_2)=d(m,B)^2$, $Q(e_1-e_2)=d(A,B)^2$, which agree with the model triangle, so $Q$ is the model form. Since the boundary segment from $(1,0)$ to $(0,1)$ maps to the geodesic $A\to B$ with affine parametrization, $E_s=H(1-s,s)$ and $d(E_s,m)^2=Q((1-s,s))$ is the model value. Same for $F_s$ using $z=D$ (sector $[m,D]$, $[m,C]$). Correct.
3. $d(E_s,C)$, $d(E_s,D)$. Upper bound by `eq:cur-cn` on $AB$: for $z=C$ the right side is $(1-s)(a^2+b^2)+sb^2-s(1-s)a^2=(1-s)^2a^2+b^2$, the model value (similarly $z=D$ gives $s^2a^2+b^2$). Lower bound: `eq:cur-mid` on $AC$ with $z=E_s$ gives $d(E_s,C)^2\ge 2d(E_s,m)^2+\frac12(a^2+b^2)-s^2a^2$, which equals the model value since the parallelogram law holds in the model; on $BD$ with $z=E_s$, using $d(E_s,B)=(1-s)a$, likewise for $D$. Symmetric for $d(F_s,A)$, $d(F_s,B)$. Correct.
4. $d(E_s,F_s)=b$. Upper bound by `eq:wire-busemann`: $d([A,B]_s,[D,C]_s)\le(1-s)d(A,D)+s\,d(B,C)=b$. Lower bound: `eq:cur-quad` on the cyclic quadruple $A,E_s,F_s,D$ has diagonals $AF_s$, $E_sD$ of squared length $s^2a^2+b^2$ (step 3) and sides $sa$, $d(E_s,F_s)$, $sa$, $b$, so $2(s^2a^2+b^2)\le 2s^2a^2+b^2+d(E_s,F_s)^2$. Correct.
5. All cross distances. $\varphi(t)=d(E_s,F_t)^2-a^2(t-s)^2-b^2$ differs from $\psi(t)=d(E_s,F_t)^2-a^2t^2$ by an affine function of $t$, and $\psi$ is convex on $[0,1]$ by `eq:cur-cn` applied to subsegments of $DC$ (the same computation as in the dyadic step, with $d(D,C)=a$). $\varphi(0)=\varphi(s)=\varphi(1)=0$ by steps 3 and 4. A convex function vanishing at $0<s<1$ and at both ends is $\le0$ between the zeros and $\ge0$ by the chord through the other zero, hence identically $0$. For $s\in\{0,1\}$ the formula is step 3 (or continuity). So $d(E_s,F_t)^2=a^2(t-s)^2+b^2$ for all $s,t$, the model value; with $d(E_s,E_{s'})=a|s-s'|$, $d(F_t,F_{t'})=a|t-t'|$ the two interpolated sides are isometric to the model. Correct.

### Filling cubes

I formalized the induction. Corners $c_\varepsilon$, $\varepsilon\in\{0,1\}^D$, with $d(c_\varepsilon,c_{\varepsilon'})=L\,|\varepsilon-\varepsilon'|_2$, $L>0$. Define $P_0(\varepsilon)=c_\varepsilon$ and $P_k(x_1,\dots,x_k,\varepsilon')=[P_{k-1}(x_{<k},0,\varepsilon'),P_{k-1}(x_{<k},1,\varepsilon')]_{x_k}$ on $[0,1]^k\times\{0,1\}^{D-k}$. Hypothesis: $P_{k-1}$ is $L$ times a Euclidean isometry. Two segments in direction $k$ with base points $p=(x_{<k},0,\varepsilon')$ and $q=(y_{<k},0,\eta')$ have model endpoints forming a rectangle with side $L$ in direction $e_k$ and side $L\,|(x_{<k}-y_{<k},\varepsilon'-\eta')|$ orthogonal to $e_k$. If the latter is $0$ the segments coincide and distances along one geodesic are Euclidean; otherwise rectangle filling (with $a=L$, $b>0$) gives all cross distances. Hence $P_k$ is isometric, and $P_D$ is an isometric copy of the cube $[0,L]^D$ (and every specified point uses at most $D$ interpolations). Compactness: continuous image of a compact set. Convexity: the image of a Euclidean segment is a geodesic, hence the unique geodesic between its endpoints. Correct.

## Inputs used

- Theorem 4.1 `thm:crossing` (assumed, refereed separately): $E_{X_+X_-}(d_X)E_{Y_+Y_-}(d_Y)=T_++T_-$ with the stated dimensions and flattening ranks, over every field.
- prices.tex (assumed): spectral point axioms; $F(E_{ab}(q))=q^{d(a,b)}$; ordinary sum as restriction of direct sum (`eq:price-ordinary-sum`); spectral space definition and scaling; Sec. 2.4 `sec:limits` (completions, rescaled pointed ultralimits carry spectral structure over the same field); Cor 3.4 `cor:spectral-geodesic` and `eq:wire-busemann`, from which uniqueness of interval points follows.
- Classical: Rockafellar, Convex Analysis, Thm 25.5 (convex functions differentiable on a dense set); Hahn-Banach / support functions of closed convex sets; Jordan-von Neumann (parallelogram law gives an inner product); midpoint-convex plus continuous implies convex; Bridson-Haefliger I.5.53 (ultralimits of geodesic spaces are geodesic) and Ch. II.1 (CN inequality characterization of CAT(0), Exercise II.1.9(1); vertex-to-side comparison, Prop. II.1.7).

## Issues

1. (minor/expository) Lemma 4.2: "realized at some scale by a spectral wire metric" is not defined in the text. The proof needs, and the application in the sector argument supplies, a spectral point on the finite set (including the auxiliary centers $\pm\epsilon z_\pm$) whose wire metric is $\sigma$ times the norm. Worth one sentence.
2. (minor/expository) Lemma 4.2: the cases $y=\pm x$, coincident centers, and zero dual vectors in the final step are not mentioned; all are harmless (grouping at a party is allowed; for $g=\pm f$ and for $a=0$ or $b=0$ the inequalities are equalities).
3. (minor/expository) Lemma 4.4: that the rescaled pointed ultralimit is geodesic and complete is asserted with "use representative segments"; this is Bridson-Haefliger I.5.53 plus the standard completeness of ultralimits. Completeness is in fact not needed by the sector argument.
4. (minor/expository) The dyadic passage from `eq:cur-mid` to `eq:cur-cn` is one sentence; the routine filling (midpoint convexity of $d(z,\gamma(s))^2-s^2d(x,y)^2$, using uniqueness of geodesics so that subsegment midpoints lie on $\gamma$) is written out above.
5. (minor/expository) The rectangle step "Hence $d(E_s,m)$ equals its rectangle-model value" silently uses that a semidefinite form on $\mathbb R^2$ is fixed by its values on $e_1$, $e_2$, $e_1-e_2$, and that $E_s=H(1-s,s)$ on the sector boundary. Both are immediate.
6. (minor/expository) The cube-filling paragraph is a sketch; the induction on coordinates (stated above) goes through as described, with the needed rectangle sides $a=L>0$ and $b\ge0$, $b=0$ meaning coincident segments.

No Gap and no error found. Every inequality and both equality analyses were recomputed, including the signs in the first-order expansion at $-y$ and the choice of $\delta\in(-S,S)$.

Verdict U2: Correct

