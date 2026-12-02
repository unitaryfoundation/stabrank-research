# Referee report: S42165 unit U7b (protocol.tex routing layout to end, two.tex)

## Source and unit

OpenAI, "Euclidean geometry in the asymptotic spectrum of tensors" (November 24, 2026),
github.com/openai/math at commit 3344da59991ed94f9ba711217b29c1d760badfa6, files
`build/protocol.tex` (from subsection "The routing layout" to the end) and `build/two.tex`
(\input in that subsection), read verbatim in the browser pane. Card S42165 (Theorem 1.2,
`thm:flats`). Assumed as instructed: prices.tex, Theorem `thm:geometry` and the rectangle/cube
filling of curvature.tex, the maximal flat dimension $k$ over $F$ and the uniform cube exclusion of
ports.tex, catalysts.tex, Definition `def:protocol` and Proposition `prop:adaptive-probing`.

Lemma `lem:tag-shorter` is NOT in two.tex (two.tex contains only "Stages and tiles" and
Lemma `lem:subdivision`); it is cited in the opening paragraph of protocol.tex and lives elsewhere
(outside this unit), so it is not checked here.

## Statements checked

1. Lemma `lem:subdivision`: for fixed $0<t\le1$, integer $d\ge2$, $K=18(d-1)+1$, and large $h$,
   a stage of scale $t$ is replaced by $K$ successive stages of scale $t/d$, each parent tile routed
   along one tile of each child stage within its parent group, distinct parent tiles at distinct
   positions at all $K+1$ boundaries, child groups and identifications independent of the matching,
   child tiles computable in $O(n)$ word operations with $O(n)$ advice/storage.
2. The layout claims: sampler existence (edge between any two sides' subsets of size
   $\ge\delta l_G$, degree $D_0$), slot-group sizes, $P_{\rm core}=(1+2k)Nt^p\le1$, commodity routes
   $a_i=N$ (payload) and $a_i=M+1$ (altimeter), ball radius.
3. Lemma `lem:protocol-local` (Local flattening): for every $\eta>0$ there is $M_0$, and for
   each $M\ge M_0$ an $\varepsilon_M>0$, such that on any ball of discrepancy $\le\varepsilon_M$
   containing a payload path or chain of $H$ tiles there are $z_b\in\mathbb R^k$ with: joins and
   identifications coincide; payload price within $\eta$ of $\|z_{\rm end}-z_{\rm start}\|$;
   tested probe gives endpoint distance $\le1+\eta$; $|v_i-\langle z_c-z_b,\alpha\rangle_+|\le\eta$
   with $v_i=(x_i-M)_+$.
4. Score properties for $f$, $j$ of `eq:protocol-score`; the claim $R_s\ge1$ eventually on
   core-consistent sequences with positive lower limit of the excess; $\ge\beta nN$ marked tiles,
   $\beta=T^2/(4k)$.
5. Purchasing: $\Omega(n)$ chains; on all but $o(n)$ chains some marked coordinate has
   $v_i'\le v_i/2$; the gain bound $\frac{s}{2}\mathcal D_f(x',x)-P$ has positive lower limit,
   i.e. the hypothesis `eq:protocol-activation` of Proposition `prop:adaptive-probing`, hence
   Theorem `thm:protocol`.

## Step-by-step check

### Routing layout, columns, links, samplers

- Parameters $t=2^{-W}$, $T=t^2$, $H=\lceil32k/T\rceil$, $N=18(t^{-1}-1)+1$ from Lemma
  `lem:subdivision` with parent scale $1$ and $d=1/t$. OK.
- Link conditions of Definition `def:protocol`. Lengths come from the finite set
  $\{0,1,M,\lceil\sqrt2M\rceil\}$. Inter-layer links have scale zero and charge at least the layer
  distance ($M$ for centre to end; $\lceil\sqrt2M\rceil\ge\sqrt2M$ for ends on distinct axes). The
  positive-scale links (tiles, probes) are same-layer, $\lambda=1$, in slot groups indexed by
  (stage, group, layer) of size $2^{th+O_W(1)}$, consistent with $2^{th+o(h)}$. Bounded degree: each
  column is one position occurrence, hence in at most one tile, plus $D_0$ joins. OK.
- Catalyst route. The two opposite ends have required price $2M$ and the centre is within $M$ of
  each, so the route through the centre has length exactly $2M$. OK.
- Sampler. For one uniform perfect matching between the $l=l_G$ outputs and $l$ inputs and fixed
  sets $A,B$ of size $a=\lceil\delta l\rceil$, the miss probability is hypergeometric:
  $\prod_{i<a}\frac{l-a-i}{l-i}\le(1-a/l)^a\le e^{-a^2/l}\le e^{-\delta^2l}$. I filled in this
  computation (the text only states the bound). Larger sets contain sets of size $a$. With $D_0$
  independent matchings and at most $4^l$ pairs, failure probability $\le4^le^{-D_0\delta^2l}<1$ as
  soon as $D_0\delta^2>\ln4$; the text's $D_0>(\ln4+1)/\delta^2$ is more than enough. The matchings
  are advice, $O_{W,\delta}(n)$ words. OK.
- $P_{\rm core}$. Each of the $nN$ tiles has $1+2k$ links of scale $t$ (one per layer), so
  $P_{\rm core}=(1+2k)Nt^p=O(t^{p-1})\le1$ for large $W$. OK.
- Commodities. Payload: route of $N$ unit tile links and zero identifications, $a_i=N$. Altimeter
  for tile $b\to c$ and $\alpha$: centre of $b$ to the $M\alpha$ end of $c$, route of length $M+1$.
  The set $\{N,M+1\}$ is finite; the count is $O_W(n)$; incidence is bounded since each column lies
  in at most one tile. Ball radius (in hops, independent of $M$) covers a payload route ($O(N)$ hops)
  and any chain of $H$ tiles with joins, plus all sites of their columns. OK.

### two.tex: stages, tiles, Lemma lem:subdivision

- Parameters. $D=2^{\lfloor th/(9d)\rfloor}$, $L_b=D^9$, so $D^{9d}\in[2^{th-9d},2^{th}]$ and
  $m_0=2^{th+O(1)}=\Theta(D^{9d})$ with constants depending on $t,d$ and the parent size bounds. OK.
- Greedy colouring. Each block has at most $L_b$ matched endpoints (each position used once on its
  side), so at most $L_b/(4D^8)=D/4$ colours are ever forbidden at a block; the two endpoint blocks
  forbid at most $D/2<D$ colours, so a colour is always free, and each (block, colour) class has at
  most $4D^8$ pairs. Input and output blocks are in different lists, so the counts do not interact. OK.
- One split. Reserving $4D^8$ slots per colour per block turns a block of $L_b$ positions into
  $D\cdot4D^8=4L_b$ slots, so the entering/exiting stages have groups of size $4L_b=4D^9=2^{th/d+O(1)}$
  (since $9\lfloor th/(9d)\rfloor\in[th/d-9,th/d]$), i.e. scale $t/d$. The per-(block, colour)
  counters on both sides give distinct slots, so each entering/exiting move is a matching. The
  colour-$c$ residual lists have equal length $m_2=4D^8\lceil m_1/L_b\rceil$ on both sides (both
  parent lists have length $m_1$). OK.
- Recursion. For $m_1\ge L_b$: $4m_1/D\le m_2\le 4D^8(m_1/L_b+1)\le 8m_1/D$. After $j\le q=9(d-1)$
  rounds the length is $\Theta(D^{9d-j})$ with constants $4^{\pm j}$-type, fixed; before the last
  split it is $\Theta(D^{10})\ge L_b$ for large $h$. Final lists $\Theta(D^9)=2^{th/d+O(1)}$, one
  central stage. Count of moves $2q+1=18(d-1)+1=K$. Total length per round $\le 8^j m_0$, fixed
  factor, so each child stage has $O(n)$ positions. The nesting (enter$_1,\dots,$enter$_q$, central,
  exit$_q,\dots,$exit$_1$) with fixed relabelling by colour and block gives matching-independent
  groups and identifications. Distinctness at every boundary follows from the slot counters at each
  level (the "inductive matching property": each residual list pair carries a partial matching using
  each position at most once, which is exactly the hypothesis needed to recurse). OK.
- Hardwired strings. For $|S|\le D/4$ and a uniform string of length $\ell$, the probability of
  $\ge\ell/2$ entries in $S$ is $\le P(\mathrm{Bin}(\ell,1/4)\ge\ell/2)\le e^{-\ell\cdot\frac12\ln(4/3)}$
  (Chernoff). Independence across $D$ strings and the union bound give
  $2^D\binom{D^4}{D}e^{-c\ell D}\le 2^{D(1+4\log_2 D)}e^{-cCDh}<1$ for $C$ large, since
  $\log_2 D\le h$. Advice size $D^4\ell\log D=o(n)$. OK.
- Linear time. Masks per (block, string) are $\ell=O(h)$ bits, $O(1)$ words; updates total
  $O(D^4\ell)=O(L_b)$ per block (each colour's occurrences listed once). Fast path: union of two masks
  plus first-free-bit table, $O(1)$. Slow path: $O(D)$ scan (per-block colour counters), charged to an
  endpoint block whose mask covers $\ge\ell/2$ entries of the string; that block's forbidden set at the
  time is inside its final forbidden set of size $\le D/4$, so fewer than $D$ strings are ever charged
  there, each at most $L_b/D^2=D^7$ times (the string index fixes the residue of the position on that
  side, and positions are used once). Total $D\cdot D^7\cdot D=L_b$ per block, $O(m_1)$ per round,
  fixed number of rounds. OK. The remark on multiplication via product tables is routine.

Verdict on Lemma `lem:subdivision`: correct. (The application with parent scale 1, $d=1/t=2^W$
gives $N=18(t^{-1}-1)+1$ stages with $l_G=2^{th+O_W(1)}$ and $\sum_G l_G\le C_Wn$, as used.)

### Altimeter commodities and the core check

The altimeter idea (an end at distance $M$ in direction $\alpha$ reads
$\langle u,\alpha\rangle+O(M^{-1})$) is made rigorous by the tail estimate in the Lemma below.
The figure's statement that the fixed layer placement gives every same-layer link price zero is
only about the global layer coordinates, not the local witnesses; consistent with the text.

### Lemma lem:protocol-local

Part 1 (exact constraints, $M\to\infty$).
- Finiteness. The combinatorial pattern of a ball (degree, radius, roles, which probes are tested) is
  independent of $M$, with finitely many types; prices lie in $[0,a_i]$. Passing to a subsequence
  with fixed pattern is legitimate.
- Ultralimit. Each finite realization embeds with prices in a Hadamard spectral space
  (`thm:geometry`). All centres of the path or chain are within $O(1)$ of the first centre (joins and
  identifications $0$, tile links $\le1$, bounded hop count), so they survive in the pointed
  ultralimit. The ultralimit being a complete geodesic spectral space over $F$ (hence CAT(0)) is an
  input from the limits/geodesic sections, the same one used inside the ports.tex exclusion argument.
- Lines. Catalyst price $2M$ and centre-to-end prices $\le M$ force both ends at distance exactly
  $M$ and the centre on the geodesic between them; these length-$2M$ segments converge to lines.
  Along a tile the corresponding ends (and centres) are within $1$; convexity of
  $s\mapsto d(\sigma_b(s),\sigma_c(s))$ (Busemann convexity) on $[-M,M]$ keeps all synchronized
  points within $1$, so the limiting lines are parallel with the same orientation; joins and
  identifications give distance $0$. Parallelism is transitive, and the columns of a path/chain are
  connected by these links. OK.
- Orthogonality. Convexity for two segments from a common point gives
  $d(\gamma_1(r),\gamma_2(r))\le(r/M)\lceil\sqrt2M\rceil\to\sqrt2r$. The squared midpoint
  inequality at $o$, the midpoint of $u_\pm$ with $d(u_+,u_-)=2r$ and $d(o,v)=r$, gives
  $r^2\le\frac12(d(u_+,v)^2+d(u_-,v)^2)-r^2$, so both squared distances equal $2r^2$. Checked. The
  four points have the distances of a square of side $\sqrt2r$, filled by the rectangle filling
  (assumed); nesting plus uniqueness of geodesics gives a flat plane containing both axes. OK.
- Splitting. $P(L_1)\cong\mathbb R\times Y_1$ by Bridson-Haefliger II.2.14. A flat plane containing
  $L_{b,1}$ is a union of lines parallel to $L_{b,1}$, so $L_{b,j}\subset P(L_1)$. Writing
  $L_{b,1}(s)=(s_0+s,y_b)$ and $L_{b,j}(r)=(\rho(r),\eta(r))$, the identity
  $(\rho(r)-s_0-s)^2+d(\eta(r),y_b)^2=s^2+r^2$ for all real $s$ forces $\rho(r)=s_0$ (coefficient
  of $s$). Checked. Projection to $Y_1$ is 1-Lipschitz, so synchronous parallelism survives, and
  pairwise distances of the remaining axes at a column are unchanged (constant first coordinate).
  Iterating $k$ times gives a convex isometric copy of $\mathbb R^k\times Y$ (with $\ell^2$ product
  metric) containing all centres and axes, axes aligned with $\pm e_j$. (Completeness of each $Y_i$
  is routine: a Cauchy sequence of parallel lines converges uniformly to a parallel line; in any case
  II.2.14 needs only CAT(0).)
- Cube exclusion. If $y\ne y'$ in $Y$, $d=d(y,y')>0$, then $[0,d]^k\times[y,y']$ is an isometric
  Euclidean $(k+1)$-cube; its corners are excluded exactly by the ports.tex exclusion (which allows
  all positive rescalings). So $Y$ is a point. OK.

- Tail estimate. On the unit-speed segment $p_s$ from $p_0$ (centre of $c$) to $p_M$ (the
  $M\alpha$ end), $q$ the centre of $b$, $D=d(q,p_0)\le1$, $E_s=d(q,p_s)-s$. Triangle inequality:
  $E_M\le E_r$, $|E_M|\le D$. CAT(0) comparison at fraction $r/M$:
  $(r+E_r)^2\le(1-r/M)D^2+(r/M)(M+E_M)^2-r(M-r)=r^2+2rE_M+(1-r/M)D^2+(r/M)E_M^2\le r^2+2rE_M+D^2$.
  Dropping $E_r^2\ge0$ gives $0\le E_r-E_M\le D^2/(2r)\le1/(2r)$, uniformly in $M\ge r$. Checked.
  At fixed $r$ the ultralimit of $E_r$ is $\|z_c+r\alpha-z_b\|-r\to\langle z_c-z_b,\alpha\rangle$
  as $r\to\infty$; with the uniform tail the ultralimit of $E_M=x_i-M$ (bounded by $1$) equals
  $\langle z_c-z_b,\alpha\rangle$, and positive parts are continuous. OK.
- Payload price $=d$(start, end) $\to\|z_{\rm end}-z_{\rm start}\|$; probe cap
  $\|z_{c_H}-z_{b_1}\|\le1$; joins and identifications coincide exactly. The finite list of limit
  coordinates then satisfies every condition with tolerance $\eta/2$ on an ultrafilter-large set,
  contradicting the choice of counterexamples. This gives $M_0$. OK.

Part 2 (fixed $M$, discrepancy $\to0$). Fixed pattern after a subsequence; prices in a compact box;
the scale is bounded (spanning-tree bound with $M$-dependent but fixed lengths); compactness of the
normalized spectrum (an assumed input from prices.tex, also asserted in the protocol preamble) gives
an exact limiting test. Its coordinates satisfy the joins exactly and the other conditions within
$\eta/2$; since $v_i$ and the payload price are 1-Lipschitz in $x$, they hold within $\eta$ for
nearby $x$. Uniformity in $h,w$, permutation and path follows from the finiteness of patterns. OK.

Verdict on Lemma `lem:protocol-local`: correct, given the named inputs.

### Detecting signed motion

- Score. $\eta=T/(100k)$. $c_0\langle x,x\rangle\le W^{-4}$ on the box is achievable since
  $\langle x,x\rangle\le O_W(1)(M+N)^2$, so $c_0$ depends on $M$, as in the stated order. Strong
  convexity from $c_0$; in the normalized inner product
  $\nabla_if=2c_0x_i+2W^{-4}(x_i-M)_+/(NT^2)$ on altimeters, bounded, Lipschitz, zero at $x_i=0$
  (as $M>0$). $f(0)=0$. $\int_0^1j=W^{-2}(1+\ln t^{-8})=W^{-2}(1+8W\ln2)\le1$. Separability of
  $\langle z,x\rangle-sf(x)$ over the product box justifies the one-variable tables. OK.
- Claim "eventually $R_s\ge1$". Note $f=c_0\langle x,x\rangle+W^{-4}R_s/s$ and $v_i\le1$ (as
  $x_i\le M+1$). For $s<t^8$: $f\le W^{-4}(1+2k/T^2)<W^{-2}T^{-4}=j(s)$, a fixed negative excess,
  so the hypothesis is vacuous. For $s\ge t^8$ and $R_s<1$: $sf\le sW^{-4}+W^{-4}\le2W^{-4}<W^{-2}=sj(s)$.
  At $s=1$ the payload mean: good roots (all but $o(n)$, by core-consistency and the Lemma's
  threshold) satisfy $x_i\le\eta+\sum_{\rm tiles}\|z_c-z_b\|$ (identifications and the path's
  coordinates); $\|w\|=\|(\langle w,\alpha\rangle_+)_\alpha\|_{\mathbb R^{2k}}$ and the Lemma give
  $\|z_c-z_b\|\le(\sum_{\rm tile}v_i^2)^{1/2}+\sqrt{2k}\eta$; exceptional prices $\le N$; each tile lies
  on exactly one path; Cauchy-Schwarz over $nN$ tiles with $\sum_{\rm alt}v_i^2=nNT^2R_1$ gives
  $n^{-1}\sum_{\rm payload}x_i\le\eta+N(T\sqrt{R_1}+\sqrt{2k}\eta)+o(1)$. Checked. With $NT=O(t)$ and
  $N\eta=O(t)$ this is $\le1/2+o(1)$ for large $W$. So along any subsequence with $R_s<1$ the
  excess is eventually $\le$ a fixed negative number. OK.
- Marking. Unmarked tiles contribute $<2k\cdot\frac1{4k}\cdot\frac1{nN}$ each, total $<1/2$ of $R_s$;
  a marked tile contributes $\le2k/(nNT^2)$ (as $s\le1$, $v_i\le1$). Hence $R_s\ge1$ gives at least
  $\frac12\cdot nNT^2/(2k)=\beta nN$ marked tiles, $\beta=T^2/(4k)$. OK.

### Purchasing the probes

- Probes form a matching (tile-disjoint chains, tiles have distinct inputs and outputs), within one
  group and stage, layer zero, scale $t$, length $1$. Greedy maximal collection: $O(D_0^H)=O(1)$
  candidate paths per start, $O(n)$ word operations. OK.
- Counting. In group $G$, $a=\lceil\delta l_G\rceil$. Given $2Ha$ unused tiles of one mark split into
  $S_1,\dots,S_H$ of size $2a$: if $\ge a$ tiles of $S_j$ are reachable, their distinct outputs form a
  set of size $\ge\delta l_G$, so fewer than $\delta l_G\le a$ inputs lack a sampler neighbour in it,
  and more than $a$ tiles of $S_{j+1}$ are reachable. A chain of $H$ distinct unused tiles with a
  common mark then exists, contradicting maximality. Leftover marked tiles
  $<\sum2H\lceil\delta l_G\rceil\cdot2k\le4kH\delta C_WnN+4kHN\cdot\#\text{groups}$, and
  $\#\text{groups}=o(n)$ because $\sum_Gl_G\le C_Wn$ and $\min l_G\to\infty$. With
  $4kH\delta C_W<\beta/2$, chains cover $\ge(\beta/2)nN-o(n)$ tiles, so there are $\Omega(n)$ chains.
  Checked.
- Forced drop. Chain roots are distinct, so all but $o(n)$ chains have small discrepancy at $x'$ and
  the Lemma applies at $x'$ with the probe tested. If every marked coordinate had $v_i'>v_i/2$, then
  from $s(v_i/T)^2\ge1/(4k)$ and $s\le1$: $v_i'>T/(4\sqrt k)$, so
  $\langle z_c-z_b,\alpha\rangle\ge v_i'-\eta>T/(4\sqrt k)-\eta>0$ on every tile; joins coincide, so the
  endpoint displacement along $\alpha$ exceeds $H(T/(4\sqrt k)-T/(100k))\ge8\sqrt k-0.32>1+\eta$,
  contradicting $\|z_{c_H}-z_{b_1}\|\le1+\eta$. Checked. The marks are read from $x$ and the
  coordinates from $x'$; this is exactly what is needed.
- Divergence inequality for $g(u)=(u-M)_+^2$. I checked the four cases: both $\ge M$ (equality),
  both $\le M$ ($0\ge0$), $u<M\le u'$ (equality), $u'<M\le u$ (with $a=u-M$, $b=M-u'$: LHS
  $=a^2+2ab\ge a^2$). Since every term of $\mathcal D_f$ is nonnegative,
  $\mathcal D_f(x',x)\ge\frac{W^{-4}}{nNT^2}\sum_{\rm alt}(v_i'-v_i)^2$.
- Gain. For the chosen coordinate, $(v_i-v_i')^2\ge v_i^2/4$, so
  $\frac s2\cdot\frac{W^{-4}}{nNT^2}\cdot\frac{v_i^2}4\ge\frac{W^{-4}}{8nN}\cdot\frac1{4k}=\frac{W^{-4}}{32knN}$.
  Checked. Chosen coordinates are distinct (tile-disjoint chains).
- Fee. Each probe costs $t^p/n\le W^{-4}/(64knN)$ once $W^4Nt^p=O(W^4t^{p-1})\to0$. So
  $\frac s2\mathcal D_f-P\ge\frac{W^{-4}}{64knN}(\#\text{chains}-2\cdot o(n))$, and with
  $\#\text{chains}\ge cn$ the lower limit is $\ge cW^{-4}/(64kN)>0$. OK.

### Assembly: hypothesis of prop:adaptive-probing, Theorem thm:protocol

The requirements on $W$ (namely $P_{\rm core}\le1$, $\int j\le1$, $2W^{-4}<W^{-2}$,
$\eta+N(T+\sqrt{2k}\eta)<1/2$, $W^4Nt^p\le1/(64k)$, the chain inequality) depend only on $k,p$.
The order $W$, then $\delta$ (needs $H,C_W,\beta$), then radius (hop counts in $N,H$), then $M$ (needs
$\eta$, degree $D_0(\delta)$, radius), then $c_0$ (needs $M$) is consistent, and nothing depends on
$h,w$ or the permutation. The layout facts listed in the preamble of the Proposition (bounded-degree
core with centre-to-end links of length $M$, commodities with routes of length $\le a_i$ from a
finite set, $O(n)$ commodities including the payloads, the score hypotheses, the computational
tables) are all supplied above, and `eq:protocol-activation` is verified. Theorem `thm:protocol`
follows from Proposition `prop:adaptive-probing` (assumed). $pW$ integral makes $t^p$ rational.

## Inputs used

- Bridson-Haefliger, Theorem II.2.14 (product decomposition of the parallel set), CAT(0) comparison
  and convexity of the metric (classical).
- Chernoff bound for $\mathrm{Bin}(\ell,1/4)$; hypergeometric tail for random matchings (classical).
- Assumed per brief: `thm:geometry`, rectangle/cube filling (curvature.tex); maximal $k$ and cube
  exclusion over $F$ (ports.tex); compactness of the normalized spectrum (prices.tex);
  `prop:adaptive-probing`.
- Implicit, from outside the unit: a pointed ultralimit of spectral spaces over $F$ (with its
  "spectral completion") is again a complete geodesic spectral space over $F$ (Section `sec:limits`,
  Corollary `cor:spectral-geodesic`, `eq:wire-busemann`). The ports.tex exclusion argument uses the
  same fact, so it is not new to this unit.

## Issues

1. (minor/expository) Lemma `lem:tag-shorter` is not in two.tex, contrary to the brief's
   expectation; it is cited in the opening of protocol.tex and lies outside this unit.
2. (minor/expository) The single-matching miss bound $e^{-\delta^2l_G}$ is asserted without proof;
   it follows from the hypergeometric product $\le(1-a/l)^a$ (filled in above).
3. (minor/expository) The divergence inequality for $(u-M)_+^2$ is left to "positions of $u,u'$";
   the four-case check is routine (filled in above).
4. (minor/expository) Lemma `lem:protocol-local` is phrased "assign a point $z_b$ ... so that";
   it means "there exist points $z_b$". The proof relies on ultralimits of spectral spaces over $F$
   being complete geodesic spectral spaces over $F$ (outside this unit; same fact as in ports.tex).
5. (minor/expository) For $s<t^8$ the claim "eventually $R_s\ge1$" holds vacuously because the
   excess is then bounded away below zero; the text's wording reads as if it were a case of the
   $R_s$ argument.
6. (minor) The ceiling error in the chain count is $O(kHN\cdot\#\text{groups})$, which is $o(n)$
   because the number of groups per stage is $o(n)$; the text compresses this to "$\min_Gl_G\to\infty$".

No Gap found. Every inequality in the gain and probe-fee computation, the altimeter tail estimate,
the midpoint computation forcing orthogonal axes, the splitting into $\mathbb R^k\times Y$, and the
use of cube exclusion to make $Y$ a point were checked line by line.

## Verdict

Verdict U7b: Correct
