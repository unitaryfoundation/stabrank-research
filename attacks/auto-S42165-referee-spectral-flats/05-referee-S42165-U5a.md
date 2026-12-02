# Referee report S42165 / U5a: compressor.tex through subsec:refresh

## Source and unit

OpenAI, "Euclidean geometry in the asymptotic spectrum of tensors" (November 24, 2026), github.com/openai/math at commit 3344da59991ed94f9ba711217b29c1d760badfa6, files `build/compressor.tex` (start through `subsec:refresh`, skipping the `\input{port-graphs}`) and `build/compressor-appendix.tex` (`lem:compressor-slots`). Read verbatim in the built-in browser. Definitions consulted: `prices.tex` (spectral points, $E_{ab}(q)$, `eq:span-price`, `lem:spectral-comparison`), `curvature.tex` (`lem:catzero`, `eq:cur-mid`, `eq:cur-cn`), `port-graphs.tex` (`def:ports`: $\mathcal V(x)\le\gamma\mathcal E_G(x)$ with $G$ normalized adjacency).

Card served: S42165, preprint Theorem 1.2 `thm:flats`.

## Statements checked

1. `thm:conversion`: if $\sum_{e\in D}p_ed_e^2\le H\sum_{e\in S}q_ed_e^2$ at every spectral point on the parties ($S$ connected spanning), then for every $H'>H$ and every integer width vector $b$ there is an ordinary sum identity $W_D(b)=\sum_\alpha(\bigotimes_vL_{v,\alpha})W_S(c_\alpha)$ with $\|c_\alpha\|_q^2\le H'\|b\|_p^2+O(1)$, the constant independent of $b$; the identity is a finite system of integer polynomial equations in parameters $\kappa$ solvable in $\mathbb F$; complexity claims on indices and entries.
2. `lem:motif` (`eq:motif-six`): with demands $AB$ (mass $1/3$), $CD$ (mass $1$) and supply groups $G_1=\{AC,AM,CM,DN\}$, $G_2=\{BC,BN,CN,DM\}$ there are positive rational masses of total $4/3$ per group with $\tfrac13d_{AB}^2+d_{CD}^2\le\tfrac{31}{16}\sum_{e\in G_1\cup G_2}q_ed_e^2$ in every CAT(0) space, hence at every spectral point.
3. Remark after the lemma: one common layout keeps at most half of the supply energy, so the leading coefficient becomes $H'/2<1$.
4. `lem:compressor-slots`: with $K=2^{2d+1}d$, $Q=3K/4$: $P/K$ new positions, bundles of $K/4$ thick-thick wires, $Q$ $CD$ demands per bundle; $A,B,D^*$ have distinct bases; each role occurs exactly $dQ$ times per new position in either layout; translation invariance.
5. `eq:compress-shrink`: $\mathcal L_{\rm new}\le\rho\mathcal L+O_{d,d'}(P^2)$, $\rho=H'/(2(1-\delta_0))<1$, for every sufficiently large power-of-two output degree $d'$.
6. `eq:compress-refresh`: $\mathcal L_{\rm new}\le C_*\mathcal L+O_D(P^2)$ with $C_*=d_0+2H'$, $H'=2\gamma_Hd_0/d_H+1$, independent of $D$.

## Step-by-step check

### thm:conversion

(a) Duality remark. For real $b\ge0$, $\sum b_ed_e=\sum(b_e/\sqrt{p_e})(\sqrt{p_e}d_e)\le\|b\|_p(\sum p_ed_e^2)^{1/2}$, with equality at $b\propto pd$. Correct. The same gives $\max_{w\ge0,\|w\|_q\le R}\sum w_ed_e=R(\sum q_ed_e^2)^{1/2}$ since $d\ge0$.

(b) Grid. Rounding $b/\|b\|_p$ (unit norm) upward to a grid of step $g$ gives $z\ge b/\|b\|_p$ with $\|z\|_p\le1+g\|\mathbf 1\|_p$; finitely many $z$ since $z$ lies in a bounded box. Correct.

(c) Strict inequality. $\sum z_ed_e\le\|z\|_p\sqrt H(\sum q_ed_e^2)^{1/2}\le(1+\epsilon)\sqrt H(\cdot)^{1/2}<R(\cdot)^{1/2}$ needs the supply energy positive. The paper's argument: if $d_e=0$ on all of $S$, then since $S$ is connected spanning and $d$ is a pseudometric, all distances vanish, so by `eq:span-price` (tree construction) $\Delta_J(2)$ is a restriction of the product of binary wires along a spanning tree, which has value $2^0=1$, while $F(\Delta_J(2))=2$. Correct.

(d) Finite list $\mathcal W$. For fixed $z$ and $F$ there is a rational $w\ge0$ with $\|w\|_q\le R$ and $\sum w_ed_e>\sum z_ed_e$ (shrink the maximizer slightly and approximate). The set of $F$ for which a given $w$ works is open because each $d_e(F)=\log_2F(E(2))$ is continuous in the pointwise topology and $F(E(2))\in[1,2]$. Compactness of the spectrum gives a finite cover; finitely many $z$. Correct.

(e) Strict spectral comparison. With $B$ clearing denominators, $F(W_D(Bz))=2^{B\sum z_ed_e}<2^{B\sum w_ed_e}=F(W_S(Bw))\le F(Y)$ for the maximizing $w\in\mathcal W$, at every spectral point on $J$. Both tensors are nonzero. `lem:spectral-comparison` (assumed; it is Strassen's theorem, stated and proved in prices.tex) gives $K_zY^{\otimes h}\ge W_D(Bz)^{\otimes h}=W_D(hBz)$ for every $h$. This is exactly the hypothesis and conclusion of the lemma; the use is correct. Expanding: $K_zY^{\otimes h}$ is a direct sum of $K_z|\mathcal W|^h$ blocks $W_S(B(w_1+\dots+w_h))$; a restriction from a direct sum by local maps equals the ordinary sum of the restrictions of the blocks (each local map is a sum of its block components, and the cross terms vanish because the blocks have disjoint support at every party). Each base term has $\|B\sum_iw_i\|_q\le hBR$ by the triangle inequality. Correct.

(f) Order of choices. $s/(hB)\le(\log_2K_z+1)/(hB)+\log_2|\mathcal W|/B$. Since $\mathcal W$ is fixed before $B$, choosing $B$ large makes the second term small; $K_z$ then depends on $B$ but not on $h$, so $h$ large makes the first small. The paper's phrasing ("B large first and then h") is exactly this. Correct.

(g) Polynomial equations. Introducing one parameter per base-map entry and imposing the base identities entrywise gives finitely many integer polynomial equations; the actual restriction over $\mathbb F$ solves them. Correct.

(h) Outer identity. With $u=\lceil\|b\|_p/(hB)\rceil$, $uhBz\ge\|b\|_pz\ge b$ coordinatewise; fixing surplus bits to zero at both ends is a local restriction applied to both sides. The $u$-fold product of the base identity is a sum over sequences $(\alpha_1,\dots,\alpha_u)$. Grouping by total payload $v$ with wire width $v_e+us$: each supply wire carries a copy of all $us$ selector bits; since every wire equates its two ends and $S$ is connected and spanning, the local agreement checks force one global selector sequence, and each sequence occurs exactly once (in the term with its own $v$). Payload bits are split identically at both ends since both ends know the sequence. Terms $v$ realized by no sequence vanish. Only ring operations and $0/1$ selectors are used, so the identity holds over any commutative unital ring satisfying the base equations. Correct.

(i) Energy. $\|c\|_q\le\|v\|_q+us\|\mathbf 1\|_q\le uhB(R+\tfrac{s}{hB}\|\mathbf 1\|_q)=:uhB\lambda$ with $\lambda<\sqrt{H'}$, and $uhB\le\|b\|_p+hB$. Then $\|c\|_q^2\le\lambda^2(x+hB)^2$ with $x=\|b\|_p$, and $\lambda^2(x+hB)^2-H'x^2=-(H'-\lambda^2)x^2+2\lambda^2hBx+\lambda^2h^2B^2$ is bounded above in $x\ge0$. Correct; constant independent of $b$. The case $b=0$ uses $c=0$.

(j) Complexity claims. Admission is only the test $\|v\|_q\le uhBR$ (no reachability test is needed, since unreachable $v$ give zero terms), so it is an integer comparison on $O(\log(2+M))$-bit numbers. An entry is a product of $u=O(M+1)$ base entries, each a single parameter, hence a monomial of degree $O(M+1)$. I accept these as routine.

### lem:motif

Redone in full. Convention from `eq:cur-cn`: $[x,y]_s$ is at distance $s\,d(x,y)$ from $x$. Write $XY$ for distances.

(a) Coefficients. $E=\tfrac12(AC^2+BC^2)+\tfrac14(AM^2+BN^2)+\tfrac56(CM^2+CN^2)+(DM^2+DN^2)$. Group sums: $G_1=\{AC,AM,CM,DN\}$: $\tfrac12+\tfrac14+\tfrac56+1=\tfrac{6+3+10+12}{12}=\tfrac{31}{12}$; $G_2=\{BC,BN,CN,DM\}$: same, $\tfrac{31}{12}$. Masses $q_e=\text{coef}_e/(31/16)$ are positive rationals with group totals $\tfrac{31}{12}\cdot\tfrac{16}{31}=\tfrac43=1+r$. So $\tfrac{31}{16}\sum q_ed_e^2=E$, and the claim is $\tfrac13AB^2+CD^2\le E$.

(b) First curvature step. `eq:cur-cn` with $z=A$, $x=C$, $y=M$, $s=1/3$, $U=[C,M]_{1/3}$: $AU^2\le\tfrac23AC^2+\tfrac13AM^2-\tfrac29CM^2$. Multiply by $3/4$: $\tfrac34AU^2\le\tfrac12AC^2+\tfrac14AM^2-\tfrac16CM^2$, i.e. $\tfrac12AC^2+\tfrac14AM^2\ge\tfrac34AU^2+\tfrac16CM^2$. Same with $(B,N,V)$, $V=[C,N]_{1/3}$: $\tfrac12BC^2+\tfrac14BN^2\ge\tfrac34BV^2+\tfrac16CN^2$. Verified.

(c) Adding. $E\ge\tfrac34(AU^2+BV^2)+(\tfrac16+\tfrac56)(CM^2+CN^2)+DM^2+DN^2=\tfrac34(AU^2+BV^2)+CM^2+CN^2+DM^2+DN^2$. Verified (this is why $5/6$ is chosen).

(d) Midpoint. $O=[M,N]_{1/2}$. `eq:cur-mid` with $z=C$: $CM^2+CN^2\ge2CO^2+\tfrac12MN^2$; with $z=D$: $DM^2+DN^2\ge2DO^2+\tfrac12MN^2$. Sum $\ge2CO^2+2DO^2+MN^2$, and $2CO^2+2DO^2\ge(CO+DO)^2\ge CD^2$. So $E\ge\tfrac34(AU^2+BV^2)+CD^2+MN^2$. Verified.

(e) Convexity. $U,V$ lie at parameter $1/3$ on the geodesics from $C$ to $M$ and to $N$; CAT(0) (or `eq:wire-busemann`) gives $UV\le\tfrac13MN$. Triangle inequality: $AB\le AU+UV+VB\le AU+BV+MN/3$. Verified.

(f) Weighted Cauchy-Schwarz. Put $x=AU$, $y=BV$, $m=MN$, $Q=\tfrac34(x^2+y^2)+m^2$. Write $x+y+\tfrac m3=\sqrt{3/4}\,x\cdot\sqrt{4/3}+\sqrt{3/4}\,y\cdot\sqrt{4/3}+m\cdot\tfrac13$. Cauchy-Schwarz: $(x+y+m/3)^2\le Q\,(\tfrac43+\tfrac43+\tfrac19)=Q\cdot\tfrac{25}{9}$. Hence $\tfrac13AB^2\le\tfrac{25}{27}Q$. Verified; the constant $25/27$ is the sharp CS constant for these weights.

(g) Conclusion. $\tfrac13AB^2+CD^2\le\tfrac{25}{27}Q+CD^2\le Q+CD^2\le E$ since $Q\ge0$. Verified; there is slack $\tfrac2{27}Q$, which the lemma does not need.

(h) Transfer to spectral points. The supply graph $G_1\cup G_2$ is connected and spanning on $\{A,B,C,D,M,N\}$ ($A$-$C$-$B$, $C$-$M$-$D$, $C$-$N$-$D$), as `thm:conversion` requires. Given a spectral point on the six parties, its wire pseudometric (metric quotient, by the normalization paragraph of prices.tex) embeds by `cor:spectral-geodesic` into a complete geodesic spectral space, which is CAT(0) by Theorem 4.3; `eq:cur-cn` and `eq:cur-mid` are available there (assumed inputs). Correct.

(i) Remark after the lemma. $H=31/16<2$, so $H'\in(31/16,2)$ exists. Per occurrence, the conversion bound controls the sum of $G_1$- and $G_2$-energy; summed over occurrences, the two layouts' surviving energies (layout 1 keeps $G_2$, layout 2 keeps $G_1$) add up to the total, so the smaller is at most half. Leading coefficient $H'/2<1$. Correct. The mass bookkeeping $t^2=1/4$ thick-thick, spread over $3/4$, gives $r=(1/4)/(3/4)=1/3$, consistent with $rQ=K/4$ below.

### Wire networks and local identities

$Pd$ actual arcs of mass $p=1/(Pd)$, total mass $1$, so $(\sum b_e)^2\le(\sum p)(\sum b_e^2/p)=\mathcal L$. The concatenation bound $(\sum b_i)^2/\sum p_i\le\sum b_i^2/p_i$ is Cauchy-Schwarz. The kernel form `eq:kernel` is a definition of what a substep must produce; checked below for each substep. Theorem `thm:compressor` is only stated here; its proof (subsection Iteration) is outside U5a.

### lem:compressor-slots (compressor-appendix.tex)

(a) Thick/thin balance. Base digraph has undirected degree at most $2d$, so greedy $(2d+1)$-colouring exists, with distinct colours at the two ends of every arc (ends are distinct). Position $(x,U,h,j,g)$ is thick iff $U_{c(x)}=1$. For arc $e:x\to y$ with fixed source $(j,g)$, the $K$ choices of $(U,h)$ give $K$ wires; the source test is $U_{c(x)}$, the target test $U_{c(y)}+\tau^U_{e,c(y)}$, independent fair bits as $c(x)\ne c(y)$, and $h$ is a separate coordinate. So each of the four endpoint types occurs $K/4$ times. Verified.

(b) Packing. For fixed $(x,j,g)$ the $K/2$ thick positions go to one new position, base $(x,j)$, lane $g$; $P/K$ new positions. The $K/4$ thick-thick wires over $e$ with source $(x,j,g)$ all end at thick positions with base $y$, tag $j+\tau^{\rm tag}_e$, lane $g+\tau^g_e$, i.e. at one packed site $B$. So the bundle is a single wire $A\to B$ after concatenation. Verified.

(c) $Q$ per bundle. Fix the bundle with source $(x,j',g)$ on out-slot $h$. Its thin positions are $(x,U,h,j'+\phi_x,g)$ with $U_{c(x)}=0$: $2^{2d}=K/(2d)$ of them. Each is $C$ on all $d$ outgoing wires (thin source: either thin-thick, thin end is source, or thin-thin, $C$ is source): $K/2$. On an incoming arc from $z$, the source thick bit is $U_{c(z)}+$const with $c(z)\ne c(x)$, so half of the $K/(2d)$ positions have a thick source and play $C$ there: $d\cdot K/(4d)=K/4$. Total $3K/4=Q$. Global check: non-bundle wires $3Pd/4=P'd\cdot Q$. Verified.

(d) Distinct bases. $A=(x,j+\phi_x)$, $B=(y_f,j+\phi_x+\tau^{\rm tag}_f)$, tags in $j+\phi_x+L_x$; $x\ne y_f$ separates $A,B$. $D$ thick: base $(y,j+\tau^{\rm tag}_e)$ (binary, so both arc directions agree). $D$ thin: $D^*$ is the $A$ or $B$ of $D$'s own bundle, tag in $j+\tau^{\rm tag}_e+\phi_y+L_y$. The base vertex of $D^*$ may coincide with $x$ or $y_f$ (e.g. $x$ an out-neighbour of $y$), so tag disjointness is what is needed, and the two displayed conditions are exactly $(\phi_x+L_x)\not\ni\tau_e$ and $(\phi_x+L_x)\cap(\tau_e+\phi_y+L_y)=\emptyset$. Both are symmetric in the roles when $C,D$ swap ends, and the second is imposed when the later of $x,y$ is chosen. Count: $2d$ incidences times $|L_x|\le d+1$, plus $2d$ incidences times $\le(d+1)^2$; $J>2d((d+1)+(d+1)^2)$ suffices. Verified.

(e) Role counts. $A$: $d$ bundles start at each new position, $Q$ motifs each: $dQ$. $B$: one bundle ends per incoming base arc: $dQ$. $D^*$ thick: each of the $K/2$ thick positions at the site has, per base arc, mixed wires; per out-arc $K/4$ thick-to-thin over the whole site, per in-arc $K/4$ thin-to-thick: $dK/4+dK/4=dK/2$. $D^*$ thin: thin-thin targets at $(x,j,g)$: $K/4$ per incoming arc, $dK/4$ in all, and for fixed slot $h$ at the target there are $K/(4d)$ per arc, i.e. $K/4$ over the $d$ arcs (equal distribution, since $h$ at the target is free). Layout 1 sends these to $(x,j+\phi_x,g)$, a tag permutation: $dK/4$ per site. Layout 2 sends the slot-$h_f$ ones at $(x_f,j,g)$ to the $B$ of slot $h_f$; each new site receives through each of its $d$ incoming base arcs the $K/4$ occurrences of a uniquely determined $(x_f,j,g)$ and slot: $dK/4$. Total $dK/2+dK/4=dQ$ in both layouts. Verified. (The sentence "each carrying $K/4$ such occurrences from its assigned slot" means $K/4$ summed over the $d$ incoming arcs of that old site; correct but terse.)

(f) Translation invariance and slot numbering: all choices depend on $g$ only through the arc displacements; padding arcs $(x,j,g)\to(x,j+1,g)$ have distinct bases. Routine; accepted.

### subsec:shrink

(a) Demand side. A bundle of thick-thick widths $b_1,\dots,b_{K/4}$ (masses $p$) is one wire of width $b=\sum b_i$; it is cut into $Q$ integral pieces, piece $i$ being the $AB$ demand (actual mass $rp$) of motif $i$. Even split: $\sum_i\beta_i^2=b^2/Q+\sum\epsilon_i^2\le b^2/Q+Q/4$ (deviations $\epsilon_i$ centred, taking two consecutive values, variance $\le1/4$). Energy $\le b^2/(Qrp)+Q/(4rp)$, and $Qr=K/4$, so $b^2/((K/4)p)\le\sum b_i^2/p$ by Cauchy-Schwarz. Rounding total $P'd\cdot Q/(4rp)=O_d(P'/p)=O_d(P^2)$. $CD$ wires keep mass $p$. Demand energy $\le\mathcal L+O_d(P^2)$. Verified.

(b) Conversion. Lemma `lem:motif` gives the hypothesis of `thm:conversion` with $H=31/16$ and relative masses $r,1$ and $q_e$; multiplying all masses by $p$ multiplies energies by $1/p$, so per motif $\sum c_e^2/(pq_e)\le H'(\beta^2/(rp)+b_{CD}^2/p)+O(1/p)$. $P'dQ=O_d(P)$ motifs, $1/p=Pd$: total supply energy $\le H'\mathcal L+O_d(P^2)$ in every term. Verified.

(c) Layout choice. The motif identity is an identity of tensors on six abstract parties; any later grouping of parties into sites preserves it, so the layout may depend on the selected list of terms. Placement: thick to packed site; thin to $A$ (layout 1) or $B$ (layout 2) of its single assigned bundle; this is a function of the old position, so each old vertex factor moves once, and it puts every $C$ at the site required by the layout (every $C$ is thin and is assigned to the bundle of its own motif). $M,N$ are fresh. Layout 1: $G_1$ local ($A,C,M$ at $A$; $D,N$ at $D^*$); survivors $BC:B$-$A$, $BN:B$-$D^*$, $CN:A$-$D^*$, $DM:D^*$-$A$. Layout 2 is the mirror. All survivors join distinct roles among $A,B,D^*$, which have distinct bases by the slot lemma. Surviving energy $\le\tfrac12(H'\mathcal L+O(P^2))$. Verified.

(d) Regularization. $p'=1/(P'd')=pKd/d'$, so $p/p'=d'/(Kd)\to\infty$ with $d'$, whence $m_e=\lfloor pq_e/p'\rfloor>0$ and $m_ep'\ge(1-\delta_0)pq_e$ for large $d'$. Each surviving type is oriented by a fixed pair of roles, each role occurs $dQ$ times per position, so in- and out-count both equal $dQ\sum m_e\le dQ\cdot\tfrac43\cdot\tfrac{d'}{Kd}=\tfrac{3K}{4}\cdot\tfrac43\cdot\tfrac{d'}{K}=d'$. Verified. Padding with zero-width arcs costs nothing.

(e) Energy after splitting. A surviving payload $c$ split evenly into $m_e$ slots of mass $p'$ costs $\le c^2/(m_ep')+m_e/(4p')\le c^2/((1-\delta_0)pq_e)+m_e/(4p')$. Summing over $O_d(P)$ occurrences with $m_e$ bounded and $1/p'=P'd'=O_{d,d'}(P)$: $\mathcal L_{\rm new}\le\frac{1}{1-\delta_0}\cdot\frac{H'}{2}(\mathcal L+O(P^2))+O_{d,d'}(P^2)=\rho\mathcal L+O_{d,d'}(P^2)$. Verified `eq:compress-shrink`.

(f) Kernel. Concatenation/slicing at both ends is a relabelling of the old wire tensor; the motif expansion is summed over term lists; absorbed supply wires are summed inside their site; remaining bits are exactly the parallel slots. Each new position receives a bounded number of old positions ($\le K/2$ thick plus a bounded number of thin), bounded maps (role counts), fields of length $O_{d,d'}(W+1)$ (bundle width $\le KW/4$, pieces $\le KW/(4Q)+1$, conversion widths $O(M+1)$). Routine; accepted.

### subsec:refresh

(a) Setup. The last shrink output degree $D$ can be taken a power-of-two order of the port family (the family has arbitrarily large power-of-two orders, and the shrink accepts every sufficiently large power of two). $p=1/(PD)$, $p'=1/(Pd_0)=Dp/d_0$.

(b) External wires. Old arc $e:x\to y$, displacement $(\tau^{\rm port},\tau^{\rm rest})$, maps block $(x,g)$ to block $(y,g+\tau^{\rm rest})$ by $j\mapsto j+\tau^{\rm port}$, a bijection. The $D$ wires are concatenated into one wire from port $s_{\rm out}(e)$ of the source block to port $s_{\rm in}(e)$ of the destination block; since slots and ports are both indexed by $D$ values, each port has exactly one external arc in each direction. Energy: $(\sum_jb_j)^2/p'\le D\sum b_j^2/p'$ and $D/p'=d_0/p$, so external energy $\le d_0\mathcal L$. Verified.

(c) Internal demand. In block $(x,g)$, the outgoing half-wire of old position $j$ on slot $s$ is tied to port $s$: every ordered pair $(j,s)$ occurs exactly once (each old position has one outgoing arc per slot). Incoming: destination port $j+\tau^{\rm port}$ ranges over all ports as $j$ does, so again every ordered pair once. Ties have the old width and mass $p$; each old wire contributes two ties, so the internal demand energy is $\le2\mathcal L$ (local ties $j=s$ are dropped from the demand and only lower this). Summing an external wire against its ties restores the old wire equalities. Verified.

(d) Poincaré comparison. With `def:ports`: $\tfrac1{D^2}\sum_{u,v}d(u,v)^2\le\gamma_H\tfrac1D\sum_{i,j}G_{ij}d_{ij}^2$, $G=A/d_H$, and $\sum_{i,j}A_{ij}d_{ij}^2=\sum_{\text{directed arcs}}d_e^2$. Hence $2p\sum_{u,v}d^2\le\tfrac{2\gamma_HDp}{d_H}\sum_{\rm arcs}d_e^2=\tfrac{2\gamma_Hd_0}{d_H}\sum_{\rm arcs}p'd_e^2$, using $Dp=d_0p'$. The left side equals the internal demand energy functional $\sum p\,d_e^2$ (diagonal terms vanish). Verified. After dividing masses by $p$, demand masses are $1$ and supply masses $p'/p=D/d_0$, positive rationals; the supply graph is the loopless connected port graph (connectedness is noted in port-graphs.tex), demands have distinct endpoints. So `thm:conversion` applies with $H=2\gamma_Hd_0/d_H$ and any $H'>H$, e.g. $H'=H+1$. The hypothesis is required at every spectral point on the $D$ ports, and `def:ports` gives it for every assignment into a spectral space, which covers the wire pseudometric of any spectral point (metric quotient). Verified.

(e) Energy. Per block, internal supply energy $\le H'\cdot(\text{block demand energy})+O_D(1)/p$; $P/D$ blocks, $1/p=PD$: additive $O_D(P^2)$. Total $\mathcal L_{\rm new}\le d_0\mathcal L+2H'\mathcal L+O_D(P^2)$, $C_*=d_0+2H'=d_0+4\gamma_Hd_0/d_H+2$, independent of $D$ (the motif, hence the additive constant, depends on $D$, as stated). Verified `eq:compress-refresh`.

(f) Degree. Each port has $1$ external and $d_H$ expander arcs per direction; $d_0\ge d_H+1$ allows padding by zero-width arcs $j\to j+1$ (cyclic), distinct bases as $D\ge2$. Expander and padding arcs have displacement $0$ in the remaining lane, external arcs have $\tau^{\rm rest}$: fixed displacements per base arc. One old position per new position; bounded maps and fields of length $O_D(W+1)$. Routine; accepted.

## Inputs used

- prices.tex (assumed): spectral point axioms and compactness of the spectrum; `eq:span-price`; normalization to the metric quotient; `lem:spectral-comparison` (Strassen's strict comparison: $F(X)<F(Y)$ at every spectral point implies $KY^m\ge X^m$ for all $m$); `cor:spectral-geodesic`; `eq:wire-busemann`.
- curvature.tex (assumed): Theorem 4.3 (complete geodesic spectral spaces are CAT(0)), `lem:catzero`/`eq:cur-mid`, `eq:cur-cn`. The convexity $d([C,M]_s,[C,N]_s)\le s\,d(M,N)$ is also standard CAT(0) (Bridson-Haefliger II.2.2).
- port-graphs.tex (assumed): `def:ports`, existence of the loopless power-of-two port family of fixed degree $d_H$ and constant $\gamma_H$, connectedness.
- Elementary: Cauchy-Schwarz, greedy colouring, variance of an even integer split.

## Issues

1. (minor/expository) `thm:conversion`: "choosing $B$ large first and then $h$ large" relies on $K_z$ depending on $B$ but not $h$ and on $\mathcal W$ being fixed before $B$; true, but worth one sentence.
2. (minor/expository) `thm:conversion`: the expansion of a restriction from a direct sum into an ordinary sum of restrictions of the blocks is used without comment; it is immediate (block components of the local maps; cross terms vanish).
3. (minor/expository) `lem:motif`: the step $2CO^2+2DO^2\ge CD^2$ combines $2a^2+2b^2\ge(a+b)^2$ with the triangle inequality; the final step discards $\tfrac2{27}Q\ge0$. Both fine; the lemma has slack.
4. (minor/expository) `lem:compressor-slots`: "each carrying $K/4$ such occurrences from its assigned slot" counts the slot-$h_f$ thin-thin targets summed over the $d$ incoming arcs of the old site; with the preceding sentence ("equally distributed over $h$") it is correct, but terse.
5. (minor/expository) `lem:compressor-slots`: the necessity of the tag conditions is clearer if one notes that the base vertex of a thin $D^*$ (an out-neighbour of $y$) can coincide with $x$ or $y_f$; the conditions handle this.
6. (minor/expository) `subsec:refresh`: the identity $p'=Dp/d_0$ means the supply mass ratio after dividing by $p$ is $D/d_0$, and $H'=H+1$ is just a convenient choice of $H'>H$.

No Gap found. The strict spectral comparison is used with exactly its hypothesis (strict inequality at every spectral point on the party set, both tensors nonzero, strictness supplied by $(1+\epsilon)\sqrt H<R$ and positivity of the supply energy). The constant $31/16$, the coefficients $1/2,1/4,5/6,1$ and the Cauchy-Schwarz constant $25/27$ all check exactly; the shrink factor $\rho=H'/(2(1-\delta_0))<1$ and the refresh factor $C_*=d_0+2H'$ (independent of $D$) are correct.

## Verdict

Verdict U5a: Correct
