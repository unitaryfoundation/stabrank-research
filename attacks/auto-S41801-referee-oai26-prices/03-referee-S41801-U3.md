# Referee report U3: `ew.tex` of OAI26 (Euclidean prices)

Source: openai/math commit 3344da59991ed94f9ba711217b29c1d760badfa6, `preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/ew.tex`.
Referee: independent, fresh context. Assumed without check: statements of `prices.tex` (defs, (2.1)-(2.3), Lemma 2.1, Lemma 2.3, compactness, Thm 3.1, Prop 3.3, Cor 3.4).

## 0. Assumed statements (from prices.tex / intro.tex)

Read verbatim (prices.tex has 608 lines; Sec 2 = "calculus of prices", Sec 3 = "Geodesic extension" in the same file). Used below:
- Spectral point $F$: monotone under restriction, $F(X\otimes Y)=F(X)F(Y)$, $F(X\oplus Y)=F(X)+F(Y)$; compact (closed) in pointwise topology (prices 31-34). Price $H=\log_2F$; $1\le T$ for $T\ne0$ gives $H(T)\ge0$.
- $\delta(S)=H(\Delta_S(2))$, $d(a,b)=H(E_{ab}(2))$, $H(\Delta_S(q))=\delta(S)\log_2q$ (prices 44-48); (2.1) $\mathrm{diam}(S)\le\delta(S)\le$ tree length (59-62); (2.2) index moving $|H(T;x)-H(T;y)|\le\sum_i d(x_i,y_i)\log q_i$ (70-72); all indices at one site gives price $0$ (73-74).
- Spectral space (76-85): metric space with prices for all finite placements; wire price $=$ distance; on each finite $S$ of positive diameter, prices $=\delta(S)\log_2F_S$; rescaling prices and distances by one constant gives a spectral space.
- Lemma 2.1 (lem:spectral-closure, 133-139): price bounds pass to Zariski closure at a fixed placement (over an algebraically closed field for geometric closure). Lemma 2.3 (lem:comparison, 239-242): field extension preserves joint spectral values.
- Prop 3.3 (prop:joint-convexity, 502-512): $H(T;z)\le\mathbb E_\mu H(T;x)$ for any coupling $\mu$ with marginals $P(x_i=b_i)=t_i$, $z_i$ any point at distances $t_id_i,(1-t_i)d_i$ from $a_i,b_i$.
- Cor 3.4 (cor:spectral-geodesic, 584-592): embedding with prices into a complete uniquely geodesic spectral space; prices convex along simultaneous geodesics.
- Thm 4.3 (curvature.tex 176-179, label thm:geometry): "Every complete geodesic spectral space $X$ is CAT(0). In particular every spectral space embeds with prices in such a space". Its embedding assertion is proved at curvature.tex 220-221 by citing Cor 3.4 only.
- Intro 25-37: $W(S)=\sqrt{2\pi}\,\mathbb E\max_{s\in S}\langle g,s\rangle$, translation invariant.

## 1. Lemma 5.1 (homogenization of flat prices), ew.tex 12-36

Claim: a spectral flat (Euclidean space with spectral prices, or isometric copy of one in a spectral space; restricting prices to the copy gives a spectral space on $\mathbb R^D$) carries a compatible price system, same wire distances, translation invariant, jointly convex, positively homogeneous.

(a) Joint convexity, lines 19-22. On the flat the point $z_i=(1-t)a_i+tb_i$ has distances $t|a_i-b_i|,(1-t)|a_i-b_i|$. Prop 3.3 with the synchronized law (all $b$ with probability $t$, all $a$ otherwise; marginals $t_i=t$) gives $H(T;(1-t)x+ty)\le(1-t)H(T;x)+tH(T;y)$ directly in the flat. The detour through the extension of Thm 4.3 is unnecessary; Cor 3.4 (or even Prop 3.3 alone) suffices. OK.

(b) Translation invariance, 22-25. $f(s)=H(T;x+sv)$ is convex on $\mathbb R$. Transport bound: by (2.2) comparing with all indices at $x_1+sv$ (price $0$), $f(s)\le\sum_i|x_i-x_1|\log q_i$, independent of $s$. A finite convex function on $\mathbb R$ bounded above is constant. OK. Note: this holds for the ORIGINAL prices, before any rescaling.

(c) Limit $t\to\infty$, 25-30. $g(t)=H(T;tx)$ is convex in $t\ge0$ (restriction of (a) to the affine path $t\mapsto tx$), $g(0)=0$, so $g(t)/t$ is nondecreasing; the transport bound is $t\sum_i|x_i-x_1|\log q_i$, so $g(t)/t$ is bounded and $H_\infty(T;x)=\lim_{t\to\infty}g(t)/t$ exists for every $T\ne0$, $x$. Each $H_t(T;x)=H(T;tx)/t$ is the spectral space obtained by restricting to the dilated copy and rescaling prices and distances by $1/t$ (allowed, prices 82-83); its distances are $|x-y|$. Pointwise limits keep convexity and translation invariance; $H_\infty(T;sx)=s\lim_t H(T;tsx)/(ts)=sH_\infty(T;x)$. OK.

(d) Spectral-point axiom, 31-35. For finite $S$ of positive diameter, (2.1) applied to $H_t$ gives $\mathrm{diam}(S)\le\delta_t(S)\le$ spanning-tree length, uniformly in $t$; so $\delta_\infty(S)\ge\mathrm{diam}(S)>0$. $2^{H_t(T)/\delta_t(S)}$ is a spectral point on $S$ for each $t$, converging pointwise for every tensor; the spectrum is closed, so the limit is a spectral point $F^\infty_S$ with $H_\infty=\delta_\infty(S)\log_2F^\infty_S$. Compatibility on overlaps and trivial-slot invariance are automatic because $H_\infty(T;x)$ is defined placement by placement. Wire prices $|a-b|$ at every $t$. OK.

(e) Endpoint $t\downarrow0$ (needed in Thm 5.3, lines 236-241, not written in Lemma 5.1). Same argument: $g(t)/t$ decreases as $t\downarrow0$ and is $\ge0$ ($H\ge0$ for $T\ne0$), so $H_0=\lim_{t\downarrow0}$ exists; convexity, translation invariance, homogeneity pass to the limit; $\delta_0(S)\ge\mathrm{diam}(S)>0$ (line 239-241 states exactly this lower bound). The lower bound $0$ for the quotient is not stated but is immediate. OK.

Verdict on Lemma 5.1: correct, any $D$, any field. Exposition: the citation of Thm 4.3 is stronger than needed.

## 2. Proposition 5.2 (copying a common label; submodularity), ew.tex 47-117

Claim: $H(T')\le H(T)+(\delta(I\cup\{z\})-\delta(I))\log q$; $\delta$ submodular on intersecting finite sets.

Singleton $I$ (61-62): contract a $q$-wire $E_{1z}(q)$ with the copy map $e_h\otimes e_s\mapsto\delta_{hs}e_h$ at site 1; $\delta(\{1,z\})=d(1,z)$, $\delta(\{1\})=0$. OK.

Field (65-66): Lemma 2.3 on the finite set of all sites gives a spectral point over $\bar k$ agreeing on all $k$-tensors; the inequality is between $k$-tensors. OK (over $\mathbb C$ not needed).

Coefficient extraction (73-89). Start $T\otimes\Delta_{I\cup\{z\}}(L)$, label $s\in[L]$, distinct points $\alpha_s$. Local maps: site 1: $e_h\otimes e_s\mapsto c_s\,e_h\otimes\sum_{v_1}\alpha_s^{q-1-h+(r-1)v_1}e_{v_1}$ (uses $T$'s own copy of $h$ at site 1); site $j\ge2$: $e_s\mapsto\sum_{v_j}\alpha_s^{q-1-v_j}e_{v_j}$; site $z$: $e_s\mapsto\sum_g\alpha_s^ge_g$. Total exponent $E=r(q-1)+g-h+(r-1)v_1-\sum_{j\ge2}v_j$; I checked $0\le E\le2r(q-1)$ (min at $g=0,h=q-1,v_1=0,v_j=q-1$; max at the opposite corner), and $E=r(q-1)$ iff $g=h+\sum_{j\ge2}v_j-(r-1)v_1$. Lagrange weights $c_s$ on $L=2r(q-1)+1$ nodes extract the coefficient, which is $1$ or $0$ in every characteristic. A restriction. OK.

First degeneration (91-97). On the support, $(g-h)^2=g^2-h^2-2\sum_{j\ge2}hv_j+2(r-1)hv_1$; I verified this by substituting the equation into $-2hg$. Each term is local ($g^2$ at $z$; $hv_j$ at $j$, where $T$ carries $h$; $h^2,hv_1$ at site 1). Scaling basis vectors by $\varepsilon^{\text{weight}}$ is invertible for $\varepsilon\ne0$; total exponent $(g-h)^2\ge0$, so $\varepsilon\to0$ keeps exactly $g=h$. Lemma 2.1 (Zariski closure of $\{X_\varepsilon\}$ contains $X_0$; $H(X_\varepsilon)\le H(X)$). OK.

Second degeneration (98-105). Remaining constraint $\sum_{j\ge2}v_j=(r-1)v_1$; on it $\sum_{j\ge2}v_j^2-(r-1)v_1^2=\sum_{j\ge2}(v_j-v_1)^2$ (checked: expand, use $\sum v_j=(r-1)v_1$). Keeps all $v_j=v_1$, free in $[0,q-1]$, independent of $h$; then $g=h$ is consistent. Output $T'\otimes\Delta_I(q)$. OK.

Price bound (106-110): $H(T')+\delta(I)\log q\le H(T)+\delta(I\cup\{z\})\log L$, by additivity of prices under $\otimes$ and $H(\Delta_S(q))=\delta(S)\log q$. Lemma 2.1 is applied twice (the second family consists of restrictions of the first limit, whose price is already bounded). OK.

Tensor power (111-113): $T^{\otimes m}$ carries a $q^m$-valued common label and $(T^{\otimes m})'=(T')^{\otimes m}$; $m^{-1}\log(2r(q^m-1)+1)\to\log q$. OK.

Submodularity (113-116): with $T=\Delta_A(q)$ and $I\subseteq A$, $z\notin A$: $\delta(A\cup\{z\})-\delta(A)\le\delta(I\cup\{z\})-\delta(I)$. Telescoping over $B\setminus A=\{z_1,\dots,z_k\}$ with $I_i=(A\cap B)\cup\{z_{<i}\}\subseteq A_i=A\cup\{z_{<i}\}$ gives $\delta(A\cup B)-\delta(A)\le\delta(B)-\delta(A\cap B)$. Nonemptiness of $A\cap B$ is needed for $I\ne\emptyset$. OK.

Verdict on Prop 5.2: correct, any spectral space, any field.

## 3. Triangle bound, ew.tex 120-138

Claim: $2\delta(\{a,b,z\})\le d(a,b)+d(b,z)+d(z,a)$, hence increment $\le\frac12(d(a,z)+d(z,b)-d(a,b))$.

Three $n$-wires with labels $i,j,k$; site 1 holds $(i,j)$, site 2 holds $(j,k)$, site 3 holds $(i,k)$. Projecting onto pairs with $j-i\in B$, $k-j\in B$, $k-i\in2B$ is a restriction. Surviving: $b_1=j-i$, $b_2=k-j$, $b_1+b_2=2u$ with $b_1,b_2,u\in B$, a 3-AP, so $b_1=b_2=u$; triples $(i,i+b,i+2b)$. Each local pair determines the triple ($b=j-i$, $k-j$, or $(k-i)/2$), so the restricted tensor is a 3-party diagonal up to local relabelling. Range: $i,b\le\lfloor n/3\rfloor$ gives $k\le n$. Count $\ge\lfloor n/3\rfloor|B|=n^{2-o(1)}$ (Behrend, standard form). Prices: $\delta(\{a,b,z\})\log N\le(\text{perimeter})\log n$, divide by $\log n$, $n\to\infty$. Field independent. Increment: Prop 5.2 with $I=\{a,b\}$, $\delta(\{a,b\})=d(a,b)$. OK. The external result is used in its standard form (it is the Strassen / CVZ graph-tensor bound for the triangle, proved here directly).

## 4. Mean-width facts, ew.tex 140-159

$W(K)=\sqrt{2\pi}\,\mathbb E\,s_K(G)$. Segment $[0,e]$: $\sqrt{2\pi}\,\mathbb E(G_1)_+=\sqrt{2\pi}\,\varphi(0)=1$. Sphere form: $s_K(G)=|G|\,s_K(G/|G|)$ with $|G|$ independent of the direction, so $\sigma_D=\sqrt{2\pi}\,\mathbb E|G|\times$ uniform probability; and the average of $s_K(u)+s_K(-u)$ is twice the average of $s_K(u)$, so it is the mean projection length up to a constant fixed by the segment. Translation adds $\langle G,x\rangle$ (mean $0$); an isometric embedding into $\mathbb R^{D'}$ keeps $W$ because $s_K(G)$ depends only on the projection of $G$ to the span, which is again standard Gaussian. A set and its hull have the same support function. All correct.

## 5. Theorem 5.3, ew.tex 161-245

Claim: if $\mathbb R^D$ embeds isometrically in a spectral space, then $\delta(V)=W(V)$ for all nonempty finite $V\subseteq\mathbb R^D$.

(a) Hull invariance, 169-174 (original prices). $y\mapsto H(\Delta_V\text{ with extra leg at }y)$ is convex (Sec 1(a)). At $y\in V$ the extra leg is a local copy ($e_s\mapsto e_s\otimes e_s$), price $\delta(V)$. Multi-point Jensen from segment convexity gives $\le\delta(V)$ on $\mathrm{conv}V$; discarding the leg (contracting with $(1,1)$) gives $\ge$. So $\delta(V\cup\{y\})=\delta(V)$ for $y\in\mathrm{conv}V$, and $\delta$ depends only on the hull. Consequence used later and not stated: $\delta$ is monotone under inclusion of hulls ($\delta(\mathrm{vert}K)\le\delta(\mathrm{vert}K\cup\mathrm{vert}K'')=\delta(K'')$ for $K\subseteq K''$). OK.

(b) Homogeneous case: subadditivity, 177-184. Legs indexed by vertex pairs $(i,j)$; placements $x_i$, $y_j$, midpoints. Several legs at one site of a diagonal are locally equivalent to one, so the prices are $\delta(K)$, $\delta(L)$, $\delta(\frac12(K+L))$ (the midpoint set $\{(x_i+y_j)/2\}$ has hull $\frac12(K+L)$). Joint convexity at $t=\frac12$ plus $\delta(\frac12P)=\frac12\delta(P)$ gives $\delta(K+L)\le\delta(K)+\delta(L)$. OK.

(c) Lipschitz, 184-187. If $d_H(K,K')\le\varepsilon$ then $K\subseteq K'+\varepsilon C$, $C=[-1,1]^D$; monotonicity (a), subadditivity and homogeneity give $\delta(K)\le\delta(K')+\varepsilon\,\delta(C)$, and symmetrically. So $|\delta(K)-\delta(K')|\le\delta(C)\,d_H(K,K')$ on polytopes, with $\delta(C)<\infty$ by (2.1). This is the continuity used in the density step; the topology is the Hausdorff metric, equivalently the sup norm of support functions on $\mathbb S^{D-1}$. OK.

(d) Segments, 189-201. $A_j=\bigcup_{i\le j}(S+iv)$, $B_j=(S+(j-1)v)\cup(S+jv)$, $A_{j-1}\cap B_j\supseteq S+(j-1)v\ne\emptyset$. Submodularity then monotonicity: $\delta(A_j)-\delta(A_{j-1})\le\delta(B_j)-\delta(A_{j-1}\cap B_j)\le\delta(K+[0,v])-\delta(K)$ (translation invariance for $B_j$). Directions correct. Telescope; $\delta(A_m)\ge\mathrm{diam}\ge m|v|$ by (2.1); divide by $m$: $|v|\le\delta(K+[0,v])-\delta(K)$. Subadditivity with $\delta([0,v])=|v|$ gives $\le$. OK.

(e) Triangles, 203-223. $\delta(T)\le\frac12\mathrm{per}(T)$ is Sec 3. $W(T)=\frac{\sqrt{2\pi}}4\sum_i\mathbb E|\langle G,e_i\rangle|=\frac12\sum|e_i|$: projection length $=\frac12\sum_i|\langle u,e_i\rangle|$ for a closed polygon, then $\mathbb E|\langle G,e\rangle|=|e|\sqrt{2/\pi}$; checked. $T+(-T)=\mathrm{conv}\{0,\pm e_i\}=[0,e_1]+[0,e_2]+[0,e_3]$ since subset sums of $e_1,e_2,e_3$ (with $e_1+e_2+e_3=0$) are exactly $0,\pm e_i$; checked, any $D$. Chain $\delta(K)+2W(T)=\delta(K+T-T)\le\delta(K+T)+\delta(-T)\le\delta(K+T)+W(T)\le\delta(K)+\delta(T)+W(T)\le\delta(K)+2W(T)$: all inequality directions correct; equality gives $\delta(K+T)=\delta(K)+W(T)$ (and $\delta(T)=W(T)$ at $K$ a point). Degenerate triangles: a segment, by (d) and translation. OK.

(f) General polytopes, 225-234. Lemma 5.4 gives $\|s_K-\sum_ic_is_{T_i}\|_{C(\mathbb S^{D-1})}\le\varepsilon$. With $P_\pm=\sum_{\pm c_i>0}|c_i|T_i$ (each $|c_i|T_i$ is a triangle; an empty sum is $\{0\}$), $\|s_{K+P_-}-s_{P_+}\|_\infty\le\varepsilon$, i.e. $d_H(K+P_-,P_+)\le\varepsilon$. Then: $\delta(K+P_-)=\delta(K)+W(P_-)$ and $\delta(P_+)=W(P_+)$ by (e) iterated; $|\delta(K+P_-)-\delta(P_+)|\le\delta(C)\varepsilon$ by (c); $|W(K+P_-)-W(P_+)|\le\sigma_D(\mathbb S^{D-1})\varepsilon$ and $W$ is Minkowski additive (support functions add). Hence $|\delta(K)-W(K)|\le(\delta(C)+\sigma_D(\mathbb S^{D-1}))\varepsilon$, $\varepsilon\to0$. OK. Density is in the sup norm on the sphere; continuity of $\delta$ there is (c), a genuine Lipschitz bound, not an assumption.

(g) De-homogenization, 236-242. $\delta(tK)/t=H(\Delta;tV)/t$ is nondecreasing in $t$ (Sec 1(c)), with $\lim_{t\downarrow0}=\delta_0(K)$ and $\lim_{t\to\infty}=\delta_\infty(K)$, the diagonal prices of the limit systems $H_0$, $H_\infty$ of Sec 1(c)-(e). Each limit system is a spectral space on $\mathbb R^D$ with Euclidean distances, translation invariant, jointly convex, homogeneous; every ingredient of (a)-(f) (Prop 5.2, the triangle bound, (2.1)) holds in any spectral space, so the homogeneous case applies: $\delta_0(K)=W(K)=\delta_\infty(K)$. A monotone function with equal limits at both ends is constant, so $\delta(K)=W(K)$ at $t=1$. Inequality direction: $\delta_0\le\delta(K)\le\delta_\infty$, both ends $W(K)$. OK.

Note: the homogeneous case only uses homogeneity of $\delta$ (in (b), (c)); joint convexity and translation invariance already hold for the original prices (Sec 1(a),(b)). Hence the theorem also shows a posteriori that $\delta$ itself is homogeneous on any flat.

(h) $q$-valued label, 242-244: $H(\Delta_V(q))=\delta(V)\log q$ (prices 48). OK.

Verdict on Thm 5.3: correct in every $D\ge1$ and over every field, given Lemma 5.4.

## 6. Lemma 5.4 and density, ew.tex 247-282

Claim: support functions of triangles (degenerate allowed) span a uniformly dense subspace of $C(\mathbb S^{D-1})$.

- Difference quotient (258-266): $\mathrm{conv}\{0,v,hw\}$ and $\mathrm{conv}\{0,v\}$ are (degenerate) triangles. If $\langle v,u\rangle>0$ the quotient is $0$ for small $h$; if $\langle v,u\rangle\le0$ it equals $(\langle w,u\rangle)_+$ exactly. Bounded by $|w|$ ($\max$ is 1-Lipschitz), so dominated convergence applies. With $\pm w$: $\nu=\mu|_{\{\langle v,u\rangle\le0\}}$ annihilates $|\langle w,u\rangle|$. OK.
- Even part (271-276): Fubini gives $\int b(t\langle z,u\rangle)\,d\nu=0$, $b(a)=\mathbb E|G_1+a|$. $b''=2\varphi$, $b(0)=\sqrt{2/\pi}$, and $b^{(2j)}(0)=2\varphi^{(2j-2)}(0)=2(-1)^{j-1}(2j-3)!!\,\varphi(0)\ne0$; all derivatives of $b$ beyond the first are bounded, so differentiation under $\int d\nu$ is legitimate. Hence $\int\langle z,u\rangle^{2j}d\nu=0$ for all $z$, $j\ge0$. OK.
- Polarization (277-278): $\{\langle z,\cdot\rangle^{2j}\}_z$ spans homogeneous degree-$2j$ polynomials; on the sphere these contain all lower even degrees; symmetrized Stone-Weierstrass gives all even continuous functions. So $\nu=-\nu\circ(-\mathrm{id})$. OK.
- Support (279-280): $\nu$ lives on $\{\langle v,u\rangle\le0\}$, its antipodal image on $\{\langle v,u\rangle\ge0\}$, so $\nu$ lives on the great sphere and vanishes on the open hemisphere. Open hemispheres cover the sphere (finite subcover), so $\mu=0$. OK.
- Riesz and Hahn-Banach in standard form (281). OK. Agrees with Schneider's triangle-body theorem (cited 247-249).

Verdict: correct, any $D\ge1$ (for $D=1$ trivially).

## 7. Planar remark; the case $D=2$ over $\mathbb C$

Planar remark (285-289): for a convex polygon the two boundary chains between the extreme points in direction $u$ project monotonically, so projection length $=\frac12\sum|\langle u,e_i\rangle|$ and, by the computation in Sec 5(e), $W(K)=\frac12\mathrm{per}(K)$ (a segment counted twice). Correct; holds for any polygon lying in a 2-plane of $\mathbb R^D$. Remark 291-295 (copying into $\mathrm{conv}(I)$ is free): correct; it already follows from Sec 5(a) without Thm 5.3.

$D=2$ over $\mathbb C$: nothing different is needed. Simplifications: $\mathbb C$ is algebraically closed and infinite, so the scalar extension via Lemma 2.3 in Prop 5.2 is not needed. Lemma 5.4 could be replaced by the classical fact that every planar convex polygon is a Minkowski sum of triangles and segments (triangles are the only indecomposable polygons, Shephard 1963), giving $\delta(K)=W(K)$ for homogeneous prices exactly by Sec 5(d)(e), with no density or Lipschitz step. The homogeneous step (b)-(c) and the de-homogenization (g) are still required. Output: $H(\Delta_S(q))=\frac12\mathrm{per}(\mathrm{conv}S)\log_2q$, a binary wire costing its length. Caveat for the coordinator: this unit proves Theorem 1.1(1) only CONDITIONALLY on the hypothesis that $\mathbb R^2$ (or the Hilbert space $K$) embeds isometrically in a spectral space over $\mathbb C$; the existence of that flat is proved elsewhere in the preprint and is not checked here.

## 8. Sec 4 dependence

Lemma 5.1 (line 19-20) cites Thm 4.3 (thm:geometry) only for "Embed the flat in the geodesic spectral extension". Thm 4.3's embedding assertion is itself proved by citing Cor 3.4 (curvature.tex 220-221); the CAT(0) assertion is never used in ew.tex. Uniqueness of geodesics (Cor 3.4) identifies the straight segment with the geodesic, and Cor 3.4's convexity along simultaneous geodesics gives joint convexity. In fact even the extension is superfluous: Prop 3.3 with the synchronized coupling applies inside the flat, where the Euclidean interpolation points exist. Thm 5.3 cites nothing from Sec 4. So nothing from Sec 4 is needed beyond Cor 3.4.

## Summary of minor exposition points (no gaps)
1. Line 19-20: cite Cor 3.4 (or Prop 3.3) instead of Thm 4.3.
2. Line 236-241: the $t\downarrow0$ limit is asserted to come from "the proof of Lemma 5.1", which only writes $t\to\infty$; the extra fact needed (quotient $\ge0$ since $H(T)\ge0$ for $T\ne0$, scale $\ge\mathrm{diam}$) is immediate.
3. Lines 184-187, 193: monotonicity of $\delta$ under hull inclusion is used without being stated; it follows from line 173 (discarding legs).
4. Line 177: only homogeneity of $\delta$ is used in the homogeneous case; convexity and translation invariance hold for the original prices.

Verdict U3: Correct
Sec 4 needed beyond Cor 3.4: no
