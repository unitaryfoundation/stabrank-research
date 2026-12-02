# Dependency map: OAI26 Theorem 1.2 (existence of spectral flats)

Source: github.com/openai/math @ 3344da59991ed94f9ba711217b29c1d760badfa6,
preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/

Method note. Files were read with WebFetch, which refuses verbatim reproduction and
does not see line numbers. Every line number below is "approx" (estimated from position
in the file) unless marked otherwise. Labels and cite keys were reported by name and are
reliable; quotations are short (under 15 words).

Build directory (25 files): catalysts, compaction, compressor-appendix, compressor,
crossing-appendix, curvature, descent, diagonal, ew, exact, hilbert, intro, locators
(0 bytes), main, port-graphs, ports-appendix, ports, prices, probing-appendix, protocol,
references.bib, style, trace-appendix, two (6461 bytes; see Section 2 for whether it is
\input), width. main.tex inputs intro, then prices, curvature, ew, hilbert, ports,
catalysts, protocol, width, compressor, exact, descent, diagonal (in that order).

## 1. Definition, Theorem 1.2, proof strategy (intro.tex)

Labels in intro.tex: `thm:main` (Euclidean prices), `fig:triangle`, `thm:flats`
(= Theorem 1.2, "Existence of spectral flats"), `fig:map` (proof diagram).

- Definition (approx lines 160-175, paraphrase): a spectral flat of dimension $d$ is a
  copy of $\mathbb R^d$ carrying compatible spectral prices in which a binary wire between
  sites $x,y$ costs $|x-y|$ (Euclidean length).
- Theorem 1.2 = `thm:flats`: over every field $k$ and every $d\in\mathbb Z_{\ge1}$ there
  is a spectral flat of dimension $d$.
- "The proof of Theorem~\ref{thm:flats} occupies Parts~II and~III." Parts are not named
  in the intro; main.tex names Part I "The geometry of spectral prices".

Strategy as the authors give it (Proof strategy section, approx lines 200-315):
1. Contradiction setup. Field transfer reduces to a finite field; assume a largest flat
   dimension $k\ge1$. A configuration near the corners of a Euclidean $(k+1)$-cube could
   be filled in, rescaled and passed to a limit, giving a larger flat; so the cube is
   excluded uniformly. This "cube exclusion" is used twice (both branches). Figure node:
   sec:prices.
2. Compress (left branch; sec:ports, sec:motifs to sec:exact). Under cube exclusion,
   bounded-degree graphs control mean squared pairwise distance by edge distances
   (port graphs, with nonlinear spectral calculus \cite{MendelNaor, MendelNaorBarycentric,
   MendelNaorHadamard}). A fixed wire configuration replaces a network by a sum of
   networks with fewer bits crossing between groups; tagged-permutation gates check
   addresses form a permutation and payloads match. Output: exact size reduction per
   copy, `prop:oracle-descent`.
3. Implement (right branch; sec:protocol, sec:width). Each tested location has $k$ pairs
   of distant endpoints on perpendicular axes; a transverse segment in the limit gives
   the excluded cube. Failed test: local wire replacement; passed test: a new link pays
   for itself. Output: exact routing identity `thm:protocol`; recursive routing gives
   $2^h$ records with $h$-bit payloads in $O(2^h h^{1+\varepsilon})$ trivalent vertices,
   `thm:cheaptag`. Algebraic form: with $I$ the tensor of borrowed wires, an
   approximating network gives $X$ with $H(X-f\otimes I)<H(I)$ by a margin; two distinct
   scalar multiples of $I$ cannot both be approximated. Combined: `thm:collapse`, a
   bounded-degree computation of size $V$ with few external bits has an approximation of
   amortized size $\le V/(\log V)^A$ (sec:descent).
4. Program (sec:diagonal). Run a universal weighted computation on a grid, exact tensor
   $Z$, substituted tensor $\widehat Z$, $H(Z-\widehat Z)<H(I)$; the grid can evaluate the
   accelerated contraction after trace compression and be programmed to return
   $\widehat Z+I$, error $I$: contradiction with the strict bound.

Citations in the strategy: \cite{BH} (Alexandrov curvature terminology); \cite{Anthropic,
Khoruzhii} "Its two flattenings build on crossing decompositions in" (Part I, crossing);
\cite{meinrenken} (Clifford algebra); \cite{falseeth} Appendix D and \cite{Anthropic}
"Related methods of compressing wire assignments" (related work); \cite{williams}
(analogy with algorithms-to-lower-bounds). Earlier: \cite{nine} "shared-leg copying
argument ... is related to our incremental bound"; \cite{SpectralSublevels} "closure of
price bounds under tensor degeneration follows from the polynomial sublevel method"
(possible input; checked in Section 2). The intro names no special route for dimension 2
or for the complex field.

## 2. Per-file results (Section 4, Parts II-III)

### 2.1 curvature.tex = Section 4 "From crossing decompositions to nonpositive curvature" (`sec:crossing`), ~15.7 KB, approx 230 lines

Subsections: 4.1 "The integral crossing identity" (`app:crossing`, approx l.5-45, contains
`\input{crossing-appendix}` approx l.40); 4.2 "Rigidity of normed planes" (approx l.45-95);
4.3 "Nonpositive curvature" (`sec:curvature`, approx l.95-170); 4.4 "Filling rectangles
and cubes" (no label, approx l.170-end). Figure `fig:crossing-cuts` (approx l.25).

- Thm 4.1 `thm:crossing` (Shifted crossing), approx l.8-16. For $t,u>0$, $S=t^2+u^2$,
  $-S<\delta<S$ there are $d_X,d_Y$ with $\log_2 d_X=nt+o(n)$, $\log_2 d_Y=nu+o(n)$ and
  $E_{X_+X_-}(d_X)\,E_{Y_+Y_-}(d_Y)=T_++T_-$, where $T_+$ has flattening rank
  $\le 2^{n\sqrt{S+\delta}+o(n)}$ across $X_+Y_+\mid X_-Y_-$ and $T_-$ has flattening rank
  $\le 2^{n\sqrt{S-\delta}+o(n)}$ across $X_+Y_-\mid X_-Y_+$. Proof: crossing-appendix.tex
  (2.2). Statement carries no attribution.
- Lemma 4.2 `lem:norm` (Norm rigidity), approx l.50-55: if every finite subset of a
  nonempty open set of a real normed plane is realized by a spectral wire metric, the
  norm is induced by an inner product. Proof (approx l.55-95) uses `thm:crossing`,
  `sec:spectra` (the formula $F(E_{ab}(q))=q^{d(a,b)}$, Part I Sec 2) and internal
  `eq:crossing-dual`; tensor-sum subadditivity (Sec 2). No cites.
- Thm 4.3 `thm:geometry` (Curvature), approx l.100: every complete geodesic spectral
  space is CAT(0); spectral spaces embed in such ("Hadamard spectral") spaces. No proof
  environment; argument in prose: `eq:wire-busemann` (Sec 2/3, convexity of distance
  along geodesics; from the already-checked sections), `sec:limits` (ultralimits, Sec 2),
  `lem:norm` applied to the sector map $H$ whose pulled-back seminorm is a norm in rank
  two, `lem:catzero`, dyadic limits giving CAT(0) inequality `eq:cur-cn`, then
  \cite[Ch.~II.1]{BH} midpoint characterization (standard textbook input),
  `cor:spectral-geodesic` (= Cor 3.4 geodesic extension, checked) for the embedding.
- Lemma 4.4 `lem:catzero` (Squared midpoint inequality), approx l.115: for
  $m=[x,y]_{1/2}$, $d(z,x)^2+d(z,y)^2\ge 2d(z,m)^2+\tfrac12 d(x,y)^2$, with an equality
  clause. Proof (approx l.120-145) uses `sec:limits`, `eq:wire-busemann`, internal
  `eq:cur-mid`.
- 4.4 Filling rectangles and cubes (unlabelled prose, no numbered result). Uses
  `eq:cur-quad`, `eq:cur-cn`, `eq:cur-mid`, `eq:wire-busemann`, `lem:catzero` (equality
  clause). Rectangle: four points with the distances of an $a\times b$ Euclidean
  rectangle; $E_s=[A,B]_s$, $F_s=[D,C]_s$ get Euclidean distances to the corners, to each
  other ($d(E_s,F_s)=b$) and cross distances $d(E_s,F_t)^2=a^2(t-s)^2+b^2$ (a convex
  function vanishing at $t=0,s,1$; this does vanish on $[0,1]$). Cube: corners with the
  distances of a scaled Euclidean cube span an isometric cube, filled one coordinate at
  a time by the rectangle step. This is the "cube filling" that the contradiction setup
  uses (see 2.x on its later uses).

Cites in curvature.tex: \cite{Anthropic} approx l.6, "The crossing construction
originates in work of Anthropic"; \cite{Khoruzhii} approx l.7, "Khoruzhii gives an
integral construction in which two products of fermionic operators factor"; \cite{BH}
approx l.120 (textbook input). No "Theorem X of [..]" or "proved in [..]" phrasing; the
proof of `thm:crossing` is the \input appendix.

### 2.2 crossing-appendix.tex (proof of Thm 4.1), ~9.1 KB, approx 130 lines

Only cite: \cite{KacWang}, approx l.11, "For background on the free fermion and vertex
superalgebras see" (background pointer). Does NOT cite Anthropic or Khoruzhii.
One label: `eq:crossing-field`. External refs: only `thm:crossing` (proof header).
Proof steps (all written out):
1. Exterior algebra over $\mathbb Z$, creation $c_i$, deletion $a_i$, energy $h(I)$;
   free-fermion fields $\psi,\psi_j$, normal-ordered products $Y_I(z)$; pairing; identity
   `eq:crossing-field` by Wick expansion using $\partial^{(i)}_z\partial^{(j)}_w(z-w)^{-1}$.
2. Formal expansions justified coefficientwise by truncating modes at $N$.
3. Factor $C\otimes\mathrm{Id}$ through the cuts $(I,\alpha)\mid(J,\beta)$ and
   $(I,\beta)\mid(J,\alpha)$; intermediate dimensions $\le D(E\pm H\pm s)$ (shifted
   coefficient extraction $[z^b]Y_I$ moves the two energy bounds oppositely).
4. $C_{IJ}$ = signed determinant of binomials; with $P_{i\ell}=\binom i\ell$, Vandermonde,
   Cauchy-Binet and unitriangularity it reduces to an identity (unimodular).
5. State count: $\log_2 D(H)\sim c\sqrt H$, $c=2\sqrt A/\ln2$, by Gibbs/Chebyshev on the
   partition function $\mathcal Z(\lambda)$, $\ln\mathcal Z(\lambda)\sim A/\lambda$,
   $\int_0^\infty x/(e^x+1)\,dx$.
6. $H=(nt/c)^2$, $E=(nu/c)^2$, $s=\lfloor\delta n^2/c^2\rfloor$; polynomial factors $o(n)$;
   identify $d_X,d_Y,X_\pm,Y_\pm$.
Standard facts used without proof: Vandermonde, Cauchy-Binet, Chebyshev, Riemann-sum
tail estimates, vertex-superalgebra skewness and energy-shift conventions, sign
bookkeeping of permutations (asserted). Referee must check these sign and unimodularity
claims and that steps 3 and 6 give exactly the flattening bounds of `thm:crossing`.

(ew.tex = Sec 5 and hilbert.tex = Sec 6 are checked by others; not mapped.)

### 2.3 ports.tex = Part II opener + Section 7 "Field transfer and cube exclusion" (label `sec:prices`), ~3.5 KB, approx 55 lines

`\part[When there are too few Euclidean directions]{...}` (no label). No \input, no \cite.
Note the label clash in naming: the file is ports.tex but its section label is
`sec:prices`; the intro figure's top box "A largest flat dimension excludes a larger
cube" points here.

- Lemma 7.1 `lem:transfer` (Field transfer), approx l.5-25. For $a\ge1$: if spectral
  $a$-flats exist over every finite prime field then they exist over every field.
  Proof uses `lem:comparison` (Lemma 2.3, checked: extension of scalars preserves the
  evaluations) and `eq:span-price` (Sec 2/3: common scale bounded below by the array's
  diameter, above by a spanning-tree length). Steps: (i) char $p$: realize a finite
  list of $\mathbb R^a$ over $\mathbb F_p$, extend scalars by `lem:comparison`;
  (ii) char 0: the same array is realized over every $\mathbb F_p$; take countably many
  rational tensors in standard bases, reduce mod primes avoiding denominators, pass to a
  subsequence where scales and evaluations converge; rational restrictions and
  $\otimes/\oplus$ identities survive at all large $p$, so the limit is a spectral point
  over $\mathbb Q$, "and hence over the given field" (again by `lem:comparison`, so
  $\mathbb C$ is covered via $\mathbb Q\subset\mathbb C$; $\mathbb C$ is not named);
  (iii) exhaust $\mathbb Q^a$ by finite lists containing $0$, place each in a complete
  spectral space based at $0$, take a pointed ultralimit (`sec:limits`, Sec 2/3) giving an
  isometric $\mathbb Q^a$, complete to $\mathbb R^a$.
- Largest dimension (prose, approx l.25-35): if `thm:flats` fails, `lem:transfer` gives a
  finite prime field $F$ with a missing dimension; realized dimensions are downward
  closed; dimension 1 exists (two-party flattening rank, insert a unit segment by
  `cor:spectral-geodesic`, rescale to infinity, pointed ultralimit at the midpoint); so
  there is a largest realized $k\ge1$. $F,k$ fixed for the rest; constants depend on them.
- Cube exclusion (prose, unlabelled, approx l.35-50): the distance matrix of the corners
  of the unit $(k+1)$-cube has $d_\infty$-distance $\varepsilon>0$ from the set of
  distance matrices realizable over $F$ in complete CAT(0) spectral spaces, allowing all
  positive rescalings. Otherwise a pointed ultralimit realizes the corners exactly, the
  flat rectangle/cube filling of Sec 4.4 fills the cube, rescaling about the centre and
  another pointed ultralimit give a $(k+1)$-flat, contradiction. Uses: Thm 4.3
  `thm:geometry` (the ambient spaces are complete CAT(0)), Sec 4.4 filling, `sec:limits`.
- Closing paragraph (approx l.50-55): the exclusion is used in `sec:protocol` (routing),
  `sec:ports` (sparse port graphs) and `sec:diagonal` (where the contradiction is run).

So the chain from Part I into Part II is: Thm 4.1 -> Lemma 4.2 -> Thm 4.3 -> Sec 4.4
filling -> cube exclusion (Sec 7). These are the only places Thm 4.1 enters, unless
later files cite it directly (checked below file by file).

### 2.4 catalysts.tex = Section 8 "Borrowed wires and the cost of an error" (`sec:catalysts`), ~5.4 KB, approx 80 lines

No \input, no \cite. Uses none of Thm 4.1-4.3 directly.
- "Bit networks" paragraph (approx l.5-20): binary ports, wires sum over a shared bit,
  trivalent networks, size counts tensors and wires (open port = one wire, closed loop
  = 2); fixed-arity tensors and Boolean gates have trivalent forms at constant cost
  (asserted, standard).
- Def 8.1 `def:tag` (Tagged permutation), approx l.20-30: for $h,w\ge1$, $n=2^h$,
  $\mathrm{Tag}(h,w)$ has entry $1$ iff the addresses $a_i$ form a permutation of
  $\{0,\dots,n-1\}$ and $q_i=p_{a_i}$ for all $i$, else $0$.
- Approximation with gap (`eq:catalyst-gap`, approx l.35-45): $X$ approximates $f$ with
  gap $D$ if $H(X-f\otimes I_X)\le h_X-D$, $I_X$ the identity wires on catalyst pairs,
  $h_X=2\sum_j b_j$; must hold for every isometric placement of the ordered frame.
- Subsection "Approximation on an ordered Euclidean frame" (approx l.45-55): frame
  $e_1,\dots,e_k$ of a spectral $k$-flat ($k$ = the largest dimension of Sec 7), data at
  $0$, $b_j$ catalyst pairs at $\pm e_j$; invariant under translation, rotation, dilation
  (with scaled gap).
- Pins and star bound (prose, approx l.55-65): exposing $p$ pins costs $\le 2kp$ in gap
  (sum of $2^p$ conditional tensors; star from origin to the $2k$ catalyst sites).
  Given as a sketch; referee must check it.
- Lemma 8.2 `lem:substitution` (Substitution), approx l.65-80: replacing each of $m$
  exact data tensors in a contraction with gap $D$ by $X_i$ with gaps $D_i\ge0$ gives gap
  $\ge\min(D,D_1,\dots,D_m)-2km$. Proof uses `eq:price-ordinary-sum` (Sec 2/3, checked)
  and the star bound over $\le 2^m$ terms.

### 2.5 protocol.tex = Section 9 "Routing protocols from local spectral prices" (`sec:protocol`), ~35 KB, approx 560 lines

Subsections (approx lines): 9.1 "Adaptive probing with several catalysts per column"
(l.105); \input{probing-appendix} (l.213); 9.2 "The routing layout" (l.214);
\input{two} (l.234); paragraph "Columns and links" (l.236); 9.3 "Local Euclidean
coordinates" (l.332); 9.4 "Detecting signed motion" (l.468); 9.5 "Purchasing the
probes" (l.512). Figures `fig:altimeter` (l.300), `fig:marked-probe` (l.540).
Only cite: \cite[Theorem~II.2.14]{BH} (l.380), textbook input.

- Def 9.1 `def:protocol` (Multidirectional routing protocol), approx l.30. Parameters
  $A>1$, $p>1$, $T_0=2^{-W}$, $n=2^h$, all $h\le w\le h^A$. (1) Encoding: $O(n)$ sites with
  layer coordinate in $\{0\}\cup\{\pm Me_j\}$; two lists of $n$ width-$w$ records at layer
  0; $N_c=O(nw)$ catalyst bits joining $-Me_j$ to $+Me_j$; for valid tags the payload
  matching tensor times catalyst identities is an ordinary sum over $F$ of terms.
  (2) Control: a deterministic advised RAM reading tags and an $O(nh\,\mathrm{polylog}\,h)$
  bit selector, rejecting invalid selectors, $O(n\,\mathrm{polylog}\,h)$ word steps,
  fixed per-step circuits of size $O(h\,\mathrm{polylog}\,h)$. (3) Links and slots:
  bounded slots of capacity $O(w)$, groups of scale $t\in\{0,T_0\}$ of size $O(1)$ or
  $\le2^{th+o(h)}$, widths $yw$, length charges $\lambda$ (cross-layer $\lambda\ge$
  Euclidean distance; positive scale $\lambda=1$), local tensors trivalent of size
  $O(w\,\mathrm{polylog}\,h)$. (4) Budget `eq:protocol-budget`:
  $\sum_{\text{links}}(\lambda y+t^p)\le 10n+2MN_c/w$.
- Thm 9.2 `thm:protocol`, approx l.90: for every real $A>1$, rational $p>1$ and all
  large $W$ with $pW\in\mathbb Z$, a multidirectional routing protocol exists.
  Proof = Prop 9.3 + layout (9.2) + Lemma 9.4 + 9.4-9.5 verifying the hypothesis of 9.3.
- Prop 9.3 `prop:adaptive-probing`, approx l.197: if
  $\liminf_{h\to\infty}(\tfrac s2\mathcal D_f(x',x)-P)>0$ for all core-consistent
  activations (score $f$, divergence $\mathcal D_f$, normalized probe fee $P$, core fee
  $P_{\rm core}\le1$), then the layout admits the protocol (with $O(nw)$ catalyst wires).
  Proof in probing-appendix.tex (2.6).
- Layout (9.2, prose): uses `lem:subdivision` (defined in two.tex, see 2.7) with factor
  $1/t$, $N=18(t^{-1}-1)+1$ stages; columns with a centre and $2k$ ends; samplers = union
  of $D_0$ random matchings (existence of good samplers asserted; check); altimeter
  commodities; core check $P_{\rm core}=(1+2k)Nt^p\le1$. `lem:tag-shorter` (two.tex)
  gives $O(n/t^p)$ chunks at scale $t$.
- Lemma 9.4 `lem:protocol-local`, approx l.338: for every $\eta>0$ there is $M_0$ such
  that for $M\ge M_0$ there is $\varepsilon_M>0$ and points $z_b\in\mathbb R^k$ with
  $|v_i-\langle z_c-z_b,\alpha\rangle_+|\le\eta$ (discrepancy $<\varepsilon_M$ implies
  the local prices are read by Euclidean coordinates). Proof by contradiction,
  $M\to\infty$, pointed ultralimit (`sec:limits`), geodesics in the completion via
  `eq:wire-busemann` (Sec 2/3) and Thm 4.3 (complete CAT(0)); two axes at a column span
  a Euclidean square filled by the flat rectangle filling of Sec 4.4 ("flat
  quadrilateral rigidity"); \cite[Thm II.2.14]{BH} splits the parallel set of an axis as
  $\mathbb R\times Y_1$, iterated to $\mathbb R^k\times Y$; CUBE EXCLUSION (Sec 7) forces
  $Y$ to be a point (a segment in $Y$ times a cube in $\mathbb R^k$ contains a
  $(k+1)$-cube); altimeter tail estimate $0\le E_r-E_M\le D^2/(2r)$ for
  $E_r=d(q,p_r)-r$; compactness gives $\varepsilon_M$.
- 9.4 "Detecting signed motion" (approx l.468-512): `eq:protocol-activation`,
  `eq:protocol-score`; convex score $g(u)=(u-M)_+^2$.
- 9.5 "Purchasing the probes" (approx l.512-560): greedy maximal tile-disjoint marked
  $H$-chains; sampler property; $\Omega(n)$ chains bought; each good chain has a marked
  coordinate with $v_i'\le v_i/2$ (else displacement $>1+\eta$, using Lemma 9.4); gain
  $\ge W^{-4}/(32knN)$ to $(s/2)\mathcal D_f$; probe fee $t^p/n\le W^{-4}/(64knN)$ for
  large $W$. Hence Prop 9.3's hypothesis and Thm 9.2.

Uses of Part I/Section 7 here: Thm 4.3 (CAT(0)), Sec 4.4 rectangle filling, cube
exclusion (Sec 7), `eq:wire-busemann`, `sec:limits`. Thm 4.1 and Lemma 4.2 only via 4.3.

### 2.6 probing-appendix.tex (proof of Prop 9.3), ~12 KB, approx 160 lines

One label `app:probing-proof` (proof block). No headings beyond paragraphs, no numbered
results, no \cite. Paragraphs: setup (outstanding bits, cost $S$, potential $F_s(z)$);
"Marginal cost of a demand" (strong convexity, box optimality, $z_i\ge s\mu x_i$, stock cap
$B$, gradient formulas for $F_s$); "A failed test gives a cheaper exact identity"
(replacement prices, compactness, product of wires, then `lem:spectral-comparison`:
"supplies the $r$th demand power from a direct sum of at most $C(b_0)$ copies";
simultaneous rounds on $J=\lfloor\alpha w/b\rfloor$ balls, uniform decrease of $S+F_s$);
"Paying for probes when the core test passes" (probes bought once, reserve fed at rate
$z/s$ on a fine mesh, uses `eq:protocol-activation` by contradiction); "Finishing the
payloads within budget" (inject $w$ bits per payload, decrease time to $s_0$, final cost
$<10$, giving the $10n$ in `eq:protocol-budget`); bookkeeping of catalyst bits, link
widths, gates and word operations (sorting/prefix-sum circuits, unnamed, standard).
Inputs: `lem:spectral-comparison` (Part I, prices.tex; in the checked block, see 2.14
for its exact location), `eq:protocol-activation` (Sec 9.4). No use of Thm 4.1/4.3,
cube exclusion or external sources. This is the "failed test permits a local wire
replacement" half of the intro's Implement paragraph.

### 2.7 two.tex (stages and tiles, \input in Sec 9.2), ~6.5 KB, approx 90 lines

Paragraph "Stages and tiles" (`app:two`, approx l.1). \cite{Benes} approx l.13, "A
recursive permutation network uses a related decomposition" (credit only).
- Lemma 9.5 `lem:subdivision` (Subdivision of a stage), approx l.17-29: for
  $0<t\le1$, $d\ge2$, $K=18(d-1)+1$, a stage of scale $t$ becomes $K$ successive stages of
  scale $t/d$ for all large $h$. Proof approx l.31-87: random colour strings with
  per-string tail $\exp(-\Omega(\ell))$ (Chernoff-type, unnamed) and a union bound;
  greedy colouring (some colour always free at each endpoint); final fit to
  `def:protocol`. Uses a "matching property" not restated (presumably the sampler
  property of 9.2; referee must locate it).

### 2.8 width.tex = Section 10 "Approximate tagged permutations at logarithmic width" (`sec:width`), ~24.5 KB, approx 420 lines

Subsections (approx): intro (l.1-31), \input{compaction} (l.31), 10.1 "Amplification by
sparse exact corrections" (l.33), 10.2 "The width profile and stable radix packing"
(l.128), 10.3 "Pruning the routing identity and counting shorter calls" (l.213), 10.4
"Closing the induction" (l.336). Uses `def:tag` (l.5). No direct use of Thm 4.1-4.3 or
cube exclusion; they enter only through `thm:protocol`.

- Thm 10.1 `thm:cheaptag` (Approximation at logarithmic payload width), approx l.14:
  for each $r>0$ there is $C$ such that for large $h$, $\mathrm{Tag}(h,h)$ has a trivalent
  approximation of size $O(2^h h^{1+r})$ and gap $\ge 2^h2^{-C(\log 2h)^2}$ (also a
  $2^h2^{-C'\sqrt h}$ variant). Proof approx l.392-end, "under the conclusion of"
  `thm:protocol`; uses `eq:tag-uniform-width` and `prop:tag-width-packing` to show
  $r_*=0$ by contradiction.
- Lemma 10.x `lem:slack-compaction`: in compaction.tex (2.9).
- Lemma 10.2 `lem:tag-amplification` (Amplification), approx l.56: for $w\ge h$,
  $D\ge4k(\log h+3)$, $\log s\le h^{C'}$, $f^{\otimes s}$ has an approximation of size
  $\le C_{\rm amp}sS$ and gap $\ge sD/(2h)$. Proof approx l.68-128 uses
  `lem:slack-compaction`, \cite{AKS} (sorting network with $O(nh)$ comparators: black-box
  standard input, approx l.36), \cite{Batcher} (Batcher sorting network: black-box
  standard input), \cite{TinyRAM} ("as in RAM verification for proof systems": credit
  for the memory-consistency check method).
- Prop 10.3 `prop:tag-width-packing` (Packing wide records), approx l.141: for fixed
  $a>1$, $r_*\le1-\frac1a+\max\{r(a)/a,r_\infty\}$ (width-profile exponents defined
  approx l.128-140; uses `lem:substitution` for gap loss $2k$ per substitution). Proof
  approx l.149-213 uses `lem:tag-amplification`.
- `eq:tag-positive-budget` approx l.240: $\sum_{t>0}(\lambda y+t^p)\le11n$; pruning
  subsection uses `def:protocol` (exact routing identity of $M_\pi\otimes I$).
- Lemma 10.4 `lem:tag-shorter` (Shorter calls), approx l.257: per type $S_{T,Y}=\Omega(n)$
  and $\sum_{T,Y}S_{T,Y}T^vY^{1-b}\le\epsilon n$; control calls have address length
  $h+O(\log h)$ and $O(n\,\mathrm{polylog}\,h)$ slots. Proof approx l.268-336 uses
  `thm:protocol` (fix $W$), `lem:slack-compaction`, `eq:tag-positive-budget`.
- 10.4 Closing the induction (approx l.336-392): `eq:tag-uniform-width` (size
  $\le D_{\rm cost}2^hw\,h^{u(\log_h w)}$, gap $\ge 2^h2^{-C_{\rm gap}L(h)^2}$); uses
  `lem:tag-shorter`, `lem:tag-amplification`, `lem:substitution`.

### 2.9 compaction.tex (subsection "Compacting active records"), ~3.2 KB, approx 57 lines

- Lemma 10.x `lem:slack-compaction` (Compaction with slack), approx l.11-17: for
  $C\ge1$, $m\le CK$ slots and $K$ targets there is a bipartite graph of degree bounded
  in terms of $C$ such that any $\le K/2$ active slots have an injective assignment to
  neighbouring targets, computable deterministically in $O_C(K)$ word operations given
  the graph as advice. Proof approx l.19-57: random bipartite graph, union bound,
  binomial estimates split at $l=\sqrt K$, greedy matching, fits `def:protocol` word
  bounds. \cite{HLW} approx l.9 (expander survey; credit for the probabilistic method;
  the proof itself is written out).

### 2.10 compressor.tex = Part III "Descent and contradiction", Sections 11-12, ~36 KB, approx 480 lines

So Part II = ports, catalysts, protocol, width (Secs 7-10); Part III = compressor,
exact, descent, diagonal. Layout (approx): `\part{Descent and contradiction}` l.1;
\input{port-graphs} l.2 (see 2.11; `sec:ports`, `def:ports`); Sec 11 "Fixed wire
identities from metric inequalities" (`sec:motifs`) l.2-200, subsection "Two layouts on
six parties" l.111; Sec 12 "Compression of a wire network" (`sec:compressor`) l.200,
12.1 "Wire networks and local identities" l.220, \input{compressor-appendix} l.256
(2.13), 12.2 "The energy estimate for one shrinking step" (`subsec:shrink`) l.290, 12.3
"Restoring the degree" (`subsec:refresh`) l.345, 12.4 "Iteration" l.375, 12.5 "Computing
the local contraction records" (`app:descriptors`) l.410.
Only cite: \cite[Appendix~D]{falseeth} approx l.121, "For a related packing
construction, see" (related work, not an input). No \cite{Anthropic}, \cite{Khoruzhii},
\cite{nine}, \cite{MendelNaor*} in this file.

- Thm 11.1 `thm:conversion` (Conversion of a fixed motif), approx l.28: given demand
  edges $D$ with masses $p$, supply edges $S$ with masses $q$, and the energy hypothesis
  `eq:motif-rayleigh` ($\sum_D p_ed_e^2\le H\sum_S q_ed_e^2$ at every spectral point), for
  every $H'>H$ and all $b$: $W_D(b)=\sum_\alpha(\bigotimes_v L_{v,\alpha})W_S(c_\alpha)$
  with $\|c_\alpha\|_q^2\le H'\|b\|_p^2+O(1)$ (`eq:motif-conversion`), entries of
  $L_{v,\alpha}$ zero or monomials, polylog-time descriptions. Proof: rational $R$ between
  $\sqrt H,\sqrt{H'}$; grid rounding of $b/\|b\|_p$; weighted Cauchy-Schwarz and duality
  $\max_{\|b\|_p\le1}\sum b_ed_e=(\sum p_ed_e^2)^{1/2}$; `lem:spectral-comparison`
  (strict spectral comparison gives fixed copies of $Y^{\otimes h}$ restoring $W_D(hBz)$:
  this is where the asymptotic-spectrum duality enters); selector bits, connectivity of
  the supply graph; triangle inequality for widths.
- Lemma 11.2 `lem:motif` (Six-party energy saving), approx l.159: with $r=\tfrac13$,
  $r\,d_{AB}^2+d_{CD}^2\le\tfrac{31}{16}\sum_{e\in G_1\cup G_2}q_ed_e^2$ (`eq:motif-six`),
  layouts in `fig:motif-layout`. Proof: embed in a CAT(0) space (`cor:spectral-geodesic`,
  `lem:catzero` = Lemma 4.4, i.e. Thm 4.3's content); `eq:cur-cn` (Sec 4.3) on pairs
  $(AC,BC),(AM,BN),(CM,CN),(DM,DN)$ with coefficients $\tfrac12,\tfrac14,\tfrac56,1$
  (sum $\tfrac{31}{12}$); midpoint inequality at the midpoint of $MN$; geodesic convexity
  $UV\le MN/3$; weighted Cauchy-Schwarz with constant $\tfrac{25}{27}$ (asserted, not
  derived in the text); normalization to masses $\tfrac43=1+r$ per group. Referee must
  redo this inequality chain explicitly.
- Thm 12.1 `thm:compressor` (Iterated compression), approx l.210: after $T$ blocks the
  final widths satisfy $\sum_e b_e\le\sqrt{\mathcal L_T}\le2^{-T}(\sqrt{\mathcal L_0}+
  O(P_0))$ (`eq:compress-bound`), $\mathcal L=\sum_e b_e^2/p_e$, $P_0$ initial positions;
  field lengths $\le C_2^T(W_0+1)$. Proof (12.4): $s_0$ shrinking steps (12.2,
  `eq:compress-shrink`, uses `thm:conversion` + `lem:motif`) then one degree refresh (12.3,
  `eq:compress-refresh`, uses the port family `def:ports` with its squared-distance
  Poincare constant $\gamma_H$); $\mathcal L_{i+1}\le\tfrac14\mathcal L_i+cP_i^2$,
  $P_i=P_0/\kappa_0^i$; unrolled. Local identity form `eq:kernel`.
- Lemma 12.2 `lem:descriptors` (Compressor descriptors), approx l.445: a nondeterministic
  RAM computes the local contraction records in $O(P\,\mathrm{polylog}\,n)$ steps for
  $n\ge P=P_0$, $W_0\le n^{O(1)}$, $T=O(\log n)$. Uses `thm:compressor`,
  `lem:compressor-slots` (compressor-appendix), `eq:kernel`.

Part I/II uses here: Lemma 4.4 and `eq:cur-cn` (Sec 4.3, i.e. the CAT(0) property of
Thm 4.3) in `lem:motif`; cube exclusion enters through `def:ports` (2.11).

### 2.11 port-graphs.tex = Section 11 "Port graphs from cube exclusion" (`sec:ports`), ~3 KB, approx 45 lines

(Numbering: this file is \input right after `\part{Descent and contradiction}` in
compressor.tex, so `sec:ports` precedes `sec:motifs`. Inferred section numbers, given
that prices.tex is Secs 2-3 (Lemma 2.1 `lem:spectral-closure`, Lemma 2.2
`lem:spectral-comparison`, Lemma 2.3 `lem:comparison`, Thm 3.1 `thm:extension`, Lemma 3.2
`lem:wire-one-index`, Prop 3.3 `prop:joint-convexity`, Cor 3.4 `cor:spectral-geodesic`):
4 curvature, 5 ew (`sec:flatprice`), 6 hilbert, 7 ports.tex (`sec:prices`), 8 catalysts,
9 protocol, 10 width, 11 port-graphs (`sec:ports`), 12 `sec:motifs`, 13
`sec:compressor`, 14 `sec:exact`, 15 `sec:descent`, 16 `sec:diagonal`. So "Thm 11.1,
Lemma 11.2, Thm 12.1, Lemma 12.2" in 2.10 should read 12.1, 12.2, 13.1, 13.2. Labels
are reliable; numbers are inferred.)
- Def `def:ports`: $F$ has ports if there are regular, symmetric, bounded-degree
  multigraphs $G$ of unbounded order and a constant $\gamma$ with
  $\mathcal V(x)\le\gamma\,\mathcal E_G(x)$ (mean squared distance over all pairs $\le\gamma
  \times$ mean squared edge length) for all such $G$ and all spectral assignments $x$.
- Prop `lem:refresh-graph` = `lem:ports`: if a finite field $F$ has largest spectral flat
  dimension $k$, then $F$ has ports. Proof in ports-appendix.tex. Prose after the
  definition: graphs can be made loopless, of power-of-two order and fixed power-of-two
  degree; `sec:prices` (cube exclusion gives the property); `lem:comparison` (property
  depends only on the characteristic); `thm:geometry` (test on finite spectral points or
  complete CAT(0) spectral spaces). No \cite.

### 2.12 ports-appendix.tex (proof of `lem:refresh-graph`), ~13 KB, approx 170 lines

Subsection "Construction of the port graphs" (`app:refresh-graph`) with subsubsections
"A strict inequality on the Grassmannian", "Sparse matrices on rapidly growing sets",
"Bounded-degree amplification".
- Lemma `lem:wire-grassmann-gap` = `lem:grassmann-gap`, approx l.20: there is $\eta>0$,
  uniform over $X\in\mathcal X_F$ (complete CAT(0) spectral spaces over $F$) and maps,
  with $B_m\le(m-\eta)B_1$, $B_r$ = mean squared distance over pairs $(U,V)$ of
  $m$-subspaces of $\mathbb F_2^{2m}$ with $\dim(U+V)=m+r$. Proof: `eq:cur-quad`
  (quadrilateral inequality, Sec 4) gives $B_{r+s}\le B_r+B_s$, $B_r\le rB_1$; equality
  $B_m=m$ forces every quadrilateral to be an equality configuration and yields an
  isometric copy of the cube $Q_\ell$, $\ell=k+1$, which is excluded (CUBE EXCLUSION, used
  directly with $\ell=k+1$; equality-case rigidity from Sec 4.4); no uniform gap ->
  rescaling and compactness via `sec:limits` -> limit with $B_1=1$, $B_m=m$,
  contradiction.
- Sparse matrices (approx l.40-100): random linear maps on the Grassmannian over
  $E^m$, $E=\mathbb F_2^{\log_2N}$; the lemma on adjacent pairs; fibrewise copy plus a
  permutation matrix; bound $C'\alpha^j$ with $\alpha=(m-\eta)(1+\varepsilon)\in(1,m)$,
  row support $\le C_jD$; rounding to a regular multigraph (factor 2).
- Bounded-degree amplification (approx l.100-170): one-map lazy-walk estimate for
  $S=t^{-1}\sum_{h=1}^tA^h$, $A=(I+G)/2$, bound $\max\{12,48\gamma/t\}$, PROVED here via
  barycentres, stationarity, midpoint and geodesic squared-distance inequalities (Sec 4);
  cloud/port replacement product; bound $C_1\beta(1+C_0(1+\gamma/t))$; iterate to fixed
  degree $b$, unbounded order, bounded Poincare constant.
- Internal refs: `thm:geometry` (pseudometrics embed in $\mathcal X_F$), `eq:cur-quad`,
  `sec:limits`.
- Cites, all in the opening paragraph (approx l.3-10): \cite{RVW} "balanced replacement
  product of Reingold, Vadhan and Wigderson" (construction/definition, credit);
  \cite{MendelNaor} "For the corresponding nonlinear spectral comparison, see Mendel and
  Naor" (pointer); \cite{MendelNaorBarycentric, MendelNaorHadamard} "Cesaro estimates
  for the two-map nonlinear spectral gap in Hadamard spaces appear in" (pointer). A
  focused re-read found no cited theorem invoked as a step: the one-map estimate actually
  used is proved in the text, and the two-map version is not needed. (A first,
  less careful read had labelled these black boxes; the focused read is the one to trust,
  but the referee unit should confirm.)

### 2.13 compressor-appendix.tex (subsection "Packing the wire slots", `sec:compressor-slots`), ~6 KB, approx 95 lines

- Lemma `lem:compressor-slots` (Packing and placement of the wire slots), approx
  l.3-25: for $d=2^k$, $K=2^{2d+1}d$, $Q=3K/4$ there is a slot packing with lane
  coordinates depending only on $d$ such that (1) thick packing gives $P/K$ new
  positions, thick-thick bundles hold $K/4$ wires, other wires are $CD$ demands with $Q$
  per bundle; (2) $A,B,D^*$ have distinct bases in each motif, each occurring $dQ$ times
  per new position; (3) translation preserves assignments, placements and unweighted
  slots, slot numbering computable after a greedy scan. Refers to `fig:motif-layout`.
  Proof approx l.25-95 (pure combinatorics); uses `subsec:shrink` (degree deficit,
  zero-width arcs). No \cite.

### 2.14 exact.tex = Section "Exact descent with tagged-permutation gates" (`sec:exact`), ~14.6 KB, approx 200 lines

Subsections: "Length lifting" (approx l.27), "Realizing the compressed expansion"
(approx l.92). No \input.
- Prop `prop:oracle-descent`, approx l.13-24: assume $F$ has ports (`def:ports`). For
  $J\ge2$, $N=2^h$, $N\le m\le N^J$, and $G$ a normalized trivalent network over $F$ of
  size $\le m$ with $e$ open bits, there is $d$ with $\log_2 d=O((\log h)^2)$ and an EXACT
  network for $G^{\otimes d}$ of size $O(d(m/h^a+e\,\mathrm{polylog}\,h))$, some
  $a\in(0,1)$, whose gates are trivalent except for $\mathrm{Tag}(h,h)$ calls (counted by
  incident wires). Proof (approx l.96-200): length lifting by `lem:sort-lift`; compressed
  expansion with $s=\lceil2a\log h\rceil$ blocks of `thm:compressor` (degree $d_0$, total
  internal width, operand lengths), $d=BLR$, $B\approx h^{1/2}$, $R\approx h^4$; program
  keys built from `lem:descriptors` and `thm:conversion` (polylog cost of width checks
  and term checks); wire matching by sort-and-scan; RAM trace verified by bitonic
  sorting as in `lem:tag-amplification`; hardwired table of $\le\sqrt N$ vertex factors;
  total $O(S_*\mathrm{polylog}\,h)$, $S_*=d(m/h^{2a}+e)$.
- Lemma `lem:sort-lift`, approx l.29-38: for $b\ge16$ a power of two and $l\ge b$, a
  sort of length $l$ uses $\le Cu^C$ layers and $\le C(l/b)u^C$ sorts of length $b$,
  $u=1+\log l/\log b$. Proof approx l.40-72, self-contained; \cite{Leighton} ("the
  column-sorting construction of Leighton"): starting point, adapted and reproved (the
  lemma adds the count of short sorts), so credit rather than black box.
- Uses `sec:width` for the cost of `Tag(h,h)` sorts (exact use of Tag as a gate; the
  approximate implementation only comes in at descent).
- No \cite{Anthropic}, \cite{Khoruzhii}, \cite{nine}, \cite{falseeth}, \cite{williams}.
- This is the "left branch" output of the intro figure. Where cube exclusion enters:
  only via `def:ports` (2.11-2.12) and via `lem:motif` (CAT(0)).

### 2.15 descent.tex = Section "From tagged permutations to amortized simulation" (`sec:descent`), ~12 KB, approx 230 lines

Subsections: "Pricing error on a grid" (approx l.40), "Iteration of the descent step"
(approx l.150). No \input, no \cite. Figure `fig:spectral-lens` (approx l.105).
- Thm `thm:collapse` (Amortized simulation), approx l.18: for all large fixed $A$ there
  is an integer $A'>A$ such that, with $V=2^w$, $w$ large, every tick of size $\le V$
  with $\le V/w^{A'}$ pins admits $1\le q\le V^{o(1)}$ and a trivalent network of size
  $\le qV/w^A$ approximating the product of $q$ copies, gap $\ge V^{1-o(1)}$ pointwise in
  the separate pins; envelopes uniform in the tick. Proof approx l.152-230:
  `prop:oracle-descent` (gives $a$ and exact networks for $G_i^{\otimes d}$ with Tag gates),
  `thm:cheaptag` with $r=a/4$ (approximate Tag networks of size $O(2^hh^{1+r})$),
  `lem:substitution` twice (the $d$ copies and the Tag calls), `lem:reuse` on a grid of
  side $g=\lceil w^{A'}\rceil$; $A'=\lceil bL+4\rceil$, $b=a/2$, $L=\lceil A/b\rceil$.
- Lemma `lem:lens` (Lens estimate), approx l.65: the difference of the two sums has
  price $\le 2RE-D+O_k(Eg^2/R)+2kR(\ell+g^k)$; refined `eq:lens-binomial`:
  $2RE+C_kEg^2/R+c\ell+c\log_2((1+2^{-D/c})^L-1)$, $L=g^k$. Proof approx l.78-103 uses
  `eq:catalyst-gap` ("in the translated frame", i.e. the frame invariance of Sec 8),
  `eq:price-ordinary-sum` (checked), `fig:spectral-lens` (telescoping to $2R$ per rail).
  The grid geometry uses the spectral $k$-flat (frame $e_1..e_k$) and Euclidean
  distances in it; this is where the existence of a $k$-flat (not cube exclusion) is used.
- Lemma `lem:reuse` (Grid reuse), approx l.135: a scalar network with gap
  $D=V^{1-o(1)}$ and $B\le V^{1+o(1)}$ catalyst pairs, spliced into $g^k$ copies with
  $g=V^{o(1)}$, approximates the product with gap $V^{1-o(1)}$ and has $g^{k-1}B$
  external catalyst pairs. Proof uses `lem:lens` (error price $2RE-D/2$ after rescaling).
- No direct use of Thm 4.1-4.3, cube exclusion, `thm:protocol` or `def:ports`; they
  enter through `prop:oracle-descent` and `thm:cheaptag`.

### 2.16 diagonal.tex = Section "A diagonal argument on the external wires" (`sec:diagonal`), ~17.5 KB, approx 250 lines

Subsections: "The exact grid and its accelerated evaluator" (approx l.20); "Distributing
the evaluator's trace" (`app:trace`, approx l.95), with \input{trace-appendix} (approx
l.130); "Programming the exact computation" (approx l.135); proof environment
"Completion of the proof of Theorem~\ref{thm:main}" (approx l.225). No \cite.
- `eq:diagonal-price`, approx l.65:
  $H(Z(a)-\widehat Z(a))\le2RE-D+O_k(Eg^2/R)+2kR(\ell+g^k)<2RE=H(I)$.
- Lemma `lem:trace` (Distribution with paired inputs), approx l.100: the evaluator's
  value is $\mathrm{value}(u)=\sum_h\sum_{t\in\{0,1\}^{L(h)}}\prod_jf_{h,j}(u|_{J_{h,j}},t)$
  with $\sum_jW_j\le Uw^{c_2}$, $\max_jW_j\le V^{0.6}$, $|J_{h,j}|\le V^{0.6}$, $s=o(w)$,
  $\log_2U\sim w$. Proof in trace-appendix.tex (2.17).
- Refs: `thm:collapse`, `lem:lens`, `eq:price-ordinary-sum`, `lem:trace`,
  `eq:diagonal-price`, `thm:flats`, `lem:transfer`, `thm:main`, `thm:hilbert` (Thm 6.1,
  checked), `thm:flatlaw` (Part I, checked block). The substitution is described in
  prose ("this substitution satisfies Lemma~\ref{lem:lens}") rather than via
  `lem:substitution`.

### 2.17 trace-appendix.tex (proof of `lem:trace`), ~6.5 KB, approx 70 lines

Single proof block, no labels. Steps: RAM trace as rows of local tensors, $O(U)$ rows,
$w^{O(1)}$ gates per row; microsteps with one memory probe; sorting-based memory check
(guess reads, sort by address and time); deterministic local circuits, canonical
padding, unique halt continuation (each accepting path has a unique trace completion);
bitonic exchange layers with XOR partners; buckets of size $S=2^{\lfloor w/2\rfloor}$,
$P_0\le(U/S)w^{O(1)}$, $W_0\le Sw^{O(1)}$; port graphs (`lem:ports`) and `thm:compressor`
over $F$ (`eq:compress-shrink`, `eq:compress-refresh`); final total arc width
$\le2^{-s}(d_0P_0W_0+O(P_0))$; descriptors via `lem:descriptors` ($O(w)$ bits,
$o(w)$ blocks); `thm:conversion` for widths and map entries; work and input bits per
position $V^{1/2+o(1)}\le V^{0.6}$.
Cites: \cite{TinyRAM} "As in the sorting-based memory check for RAM traces" (method
adapted and written out: credit); \cite{Batcher} "In Batcher's bitonic sorting network,
each exchange layer uses fixed XOR partners" (classical black box, standard).
So the compressor (left branch) is used twice: in `prop:oracle-descent` and in
`lem:trace`. Hence cube exclusion via ports is used here too.

## 3. Top-level argument (diagonal.tex)

Contradiction hypothesis. Stated in Sec 7 (ports.tex) and recalled in Sec 16: suppose
`thm:flats` fails. By `lem:transfer` (contrapositive) some finite PRIME field $F$ misses
some dimension; realized dimensions are downward closed and dimension 1 exists, so there
is a largest realized dimension $k\ge1$ over $F$ (Sec 16 wording: "the largest dimension
of a spectral flat over a finite field"). $F$ and $k$ are fixed; all constants may
depend on them. Two consequences are used: (i) a spectral $k$-flat exists over $F$
(frames in Sec 8, grid in `lem:lens`); (ii) cube exclusion for the $(k+1)$-cube.

What feeds the contradiction (Sec 16):
- `thm:collapse` (Sec 15) gives, for groups of $q$ ticks with exposed pins, a small
  network $X$ of size $B=\lceil qV/w^A\rceil$ with gap $\ge D_*$; exposing pins costs
  $\le2kqP$ (`eq:price-ordinary-sum`, star bound), leaving gap $D=D_*/2$.
  `thm:collapse` <- `prop:oracle-descent` (Sec 14; <- `thm:compressor`, `thm:conversion`,
  `lem:motif`, `lem:descriptors`, `lem:compressor-slots`, `lem:ports`, `lem:sort-lift`)
  and `thm:cheaptag` (Sec 10; <- `thm:protocol` Sec 9, `lem:tag-amplification`,
  `prop:tag-width-packing`, `lem:tag-shorter`, `lem:slack-compaction`) and
  `lem:substitution` (Sec 8) and `lem:reuse`/`lem:lens` (Sec 15).
- `lem:lens` places a $k$-dimensional grid ($g$ cells per axis, $q$ tick slots per cell,
  $T=g^kq$ ticks, $E=kK$, $K=2g^{k-1}B$ external pairs per direction) in the spectral
  $k$-flat with catalyst ends at $\pm Re_j$, giving `eq:diagonal-price`:
  $H(Z(a)-\widehat Z(a))<2RE=H(I)$ under the parameter conditions $Pw^c=o(V)$,
  $QP=o(D_*)$, $R\ell=o(D)$, $\ell=o(P)$ (approx l.35-65).
- `lem:trace` (via trace-appendix: again `thm:compressor`, `lem:ports`,
  `lem:descriptors`, `thm:conversion`) writes the accelerated evaluator (a universal
  weighted RAM interpreter with controller $a$, a $w^2$-bit string) as a sum over
  histories $h$ and bits $t$ of products of small factors $f_{h,j}$, which the
  controller distributes round-robin over the $T$ ticks; time bound
  $Uw^{c_2}/(Tm)=O(w^{c_0+c_1+c_2-A})=o(1)$, so $A>c_0+c_1+c_2$.
- Programming (approx l.135-215): the selector set includes an identity branch; summing
  over all selectors gives $Z(a)-\widehat Z(a)=I$ entrywise over $F$, hence
  $H(Z(a)-\widehat Z(a))=H(I)=2RE$, contradicting `eq:diagonal-price`. Finiteness of $F$
  is used for: weights summed in $F$, gates/weights/wiring in $Bw^2$ bits, the compressor
  fixed over $F$, port graphs for $F$.

Conclusion (approx l.215-225): "Spectral flats over each finite field therefore have
unbounded dimension." Coordinate subspaces give every finite dimension over every finite
(prime) field. `lem:transfer` (Sec 7) then gives every field: characteristic $p$ by
extension of scalars `lem:comparison` (Lemma 2.3) from $\mathbb F_p$; characteristic 0
by a reduction-mod-$p$ limit producing a spectral point over $\mathbb Q$, then
`lem:comparison` from $\mathbb Q$ to the given field. The complex field is the case
$\mathbb Q\subset\mathbb C$ of that last step; it is not named anywhere.

After this, "Completion of the proof of Theorem~\ref{thm:main}" (approx l.225-250) uses
`thm:flats` + `thm:hilbert` (Thm 6.1) + `thm:flatlaw` (Thm 5.3) to get Theorem 1.1.
These Sec 5-6 results are NOT used in the proof of `thm:flats` itself. Conversely Sec 6's
`cor:crossing-sharp` uses `thm:flats`, `thm:crossing` and `lem:norm` (downstream only).
`lem:spectral-closure` (Lemma 2.1, the one place \cite[Cor 2.4]{SpectralSublevels} is a
black box, geometric-closure case) is not referenced anywhere in Parts II-III.

## 4. External citations used as inputs (Anthropic, Khoruzhii, nine, others)

Bib entries: `Anthropic` = Claude (Anthropic), "A $2^{o(n)}$ time algorithm for 3-SAT",
Hexagon preprint 2610.00577v1 (Oct 27 2026), note "Appendix B". `Khoruzhii` = K.
Khoruzhii, "Crossing decomposition for subquadratic noncommutative circuits", Lemmata,
Nov 2 2026 rev. Nov 4, note "Sections 3-4". `nine` = OpenAI, "An Upper Bound of $9/4$
for the Matrix Multiplication Exponent" (Oct 2 2026). `falseeth` = OpenAI, "The
Exponential Time Hypothesis is False" (Oct 25 2026). `oaS`, `oaH`, `oaP` = OpenAI Nov 24
2026 preprints (intro only).

Every occurrence of the recent unrefereed sources (all line numbers approx; the intro
rows are located by passage only, their line numbers are rough guesses: rows 1-2 are
in the Proof strategy section, rows 3-4 in the related-work paragraphs before it):

| # | file:line | key(s) | quote (<15 words) | judgement |
|---|---|---|---|---|
| 1 | intro.tex ~l.230 | Anthropic, Khoruzhii | "Its two flattenings build on crossing decompositions in" | (b) credit; proof is Sec 4 + crossing appendix |
| 2 | intro.tex ~l.260 | falseeth (App. D), Anthropic | "Related methods of compressing wire assignments occur in algorithms for satisfiability" | (b) related work |
| 3 | intro.tex ~l.120 | nine | "a shared-leg copying argument in ... is related to our incremental bound" | (b) related work (and concerns Sec 5, not on the `thm:flats` route) |
| 4 | intro.tex ~l.110-130 | oaS, oaH, oaP, oaF, oaT, oaM | e.g. "Shared labels occur in the sunflower argument" | (b) context only |
| 5 | prices.tex ~l.285 (Sec 3.2) | Anthropic, Khoruzhii | "Related fermionic constructions occur in the crossing identity" | (b) credit; `eq:wire-exterior` derived in text |
| 6 | curvature.tex ~l.6 | Anthropic | "The crossing construction originates in work of Anthropic" | (b) credit (see note) |
| 7 | curvature.tex ~l.7 | Khoruzhii | "Khoruzhii gives an integral construction in which two products of fermionic operators factor" | (b) credit (see note) |
| 8 | ew.tex (Sec 5, `lem:submod`) | nine (Prop 3.1) | copying construction "related to" its copying argument | (b) related work; Sec 5 is off the `thm:flats` route |
| 9 | compressor.tex ~l.121 | falseeth (App. D) | "For a related packing construction, see" | (b) related work |

Note on 6-7 (the CRITICAL question). The statement of Thm 4.1 `thm:crossing` carries
no attribution; no "Theorem X of [..]" or "proved in [..]" phrasing occurs; the proof is
crossing-appendix.tex, which is self-contained modulo standard facts (free-fermion /
vertex-superalgebra conventions with \cite{KacWang} as background, Vandermonde,
Cauchy-Binet, Chebyshev, partition-function asymptotics) and does NOT cite Anthropic or
Khoruzhii. Judgement (b). Caveat for the referee: the appendix leaves some sign
bookkeeping and the unimodularity of $C$ asserted rather than verified, and its
notation does not define $E_{X_+X_-}(d)$, $T_\pm$ (these come from the statement); a
referee should check the appendix independently and should NOT need either source. A
less careful first read of curvature.tex called the theorem "imported"; the focused read
found no textual basis for that.

`nine` is not used as a black box anywhere on the route to `thm:flats` (it is not cited
in Secs 4, 7-16). `falseeth` likewise.

Where Thm 4.1, Lemma 4.2, Thm 4.3 and the filling are used later:
- Thm 4.1 `thm:crossing`: in Lemma 4.2's proof; in Sec 6 `cor:crossing-sharp`
  (downstream of `thm:flats`, not on its route). Nowhere in Secs 7-16.
- Lemma 4.2 `lem:norm`: in Thm 4.3's proof (sector map); in Sec 6 `cor:crossing-sharp`.
  Nowhere in Secs 7-16.
- Thm 4.3 `thm:geometry` (complete CAT(0) embedding): Sec 7 cube exclusion (ambient
  spaces), Sec 9 `lem:protocol-local` (with \cite[II.2.14]{BH}), Sec 11 port-graphs and
  `app:refresh-graph` (`thm:geometry` named; spaces $\mathcal X_F$), Sec 5
  `lem:homogenization` (off route). Its pieces `lem:catzero`/`eq:cur-cn` are used in Sec
  12 `lem:motif`; `eq:cur-quad` in `lem:grassmann-gap`; midpoint/geodesic inequalities in
  the lazy-walk estimate of ports-appendix.
- Sec 4.4 rectangle/cube filling: Sec 7 cube exclusion (fills the near-cube);
  Sec 9 `lem:protocol-local` ("flat quadrilateral rigidity" fills the square spanned by
  two axes); `lem:grassmann-gap` equality case (isometric $Q_\ell$, $\ell=k+1$).
So Thm 4.1 enters the proof of `thm:flats` only through Lemma 4.2 -> Thm 4.3: it is
load-bearing (CAT(0) is used in both branches), but only via Sec 4.

Other external black boxes on the route (all classical/refereed): \cite{BH} Ch. II.1
midpoint characterization of CAT(0) (Thm 4.3) and Thm II.2.14 flat-strip/product
splitting (Lemma 9.4); \cite{AKS} and \cite{Batcher} sorting networks (Lemma 10.2,
trace appendix); \cite{KacWang} background conventions (crossing appendix). Credit
only: \cite{TinyRAM}, \cite{HLW}, \cite{RVW}, \cite{MendelNaor},
\cite{MendelNaorBarycentric}, \cite{MendelNaorHadamard} (one-map lazy-walk estimate
proved in ports-appendix; two-map version not needed), \cite{Leighton} (adapted and
reproved), \cite{Benes}. \cite[Cor 2.4]{SpectralSublevels} is a black box only in Lemma
2.1's geometric-closure case, which is off route.

## 5. Proposed referee units

Sizes are estimated from byte counts (~75 chars/line). Dependency order; "may assume"
lists only earlier units and the already-checked Secs 2-3, 5-6.

U1. Crossing (Thm 4.1). curvature.tex approx l.1-45 + crossing-appendix.tex (all,
~130 lines); ~175 lines. Check: the free-fermion identity `eq:crossing-field`, the two
cuts and dimension bounds $D(E\pm H\pm s)$, the binomial determinant reduction and its
signs/unimodularity, $\log_2D(H)\sim c\sqrt H$, and that the parameter choice yields
exactly the flattening bounds $2^{n\sqrt{S\pm\delta}+o(n)}$ of the statement. Assume:
nothing beyond standard algebra. External: KacWang (background), no Anthropic/Khoruzhii.

U2. Curvature and filling (Lemma 4.2, Thm 4.3, Lemma 4.4, Sec 4.4). curvature.tex
approx l.45-230; ~185 lines. Check: norm rigidity from crossing + `sec:spectra`; the
sector-map argument; Lemma 4.4 incl. equality clause; dyadic passage to CAT(0); the
rectangle and cube filling. Assume: U1, Secs 2-3 (`eq:wire-busemann`, `sec:limits`, Cor
3.4). External: BH Ch. II.1.

U3. Field transfer and cube exclusion (Sec 7) + catalysts (Sec 8). ports.tex (~55) +
catalysts.tex (~80); ~135 lines. Check: Lemma 7.1 (char $p$ and the char-0
reduction-mod-$p$ limit, ultralimit to $\mathbb R^a$), existence of a largest $k$, the
uniform $\varepsilon$ of cube exclusion; Def 8.1, gap definition, the pin/star bound
(only sketched), Lemma 8.2. Assume: U2, Lemma 2.3, `eq:span-price`,
`eq:price-ordinary-sum`. External: none.

U4. Port graphs (Sec 11). port-graphs.tex (~45) + ports-appendix.tex (~170); ~215 lines.
Check: Def `def:ports`, `lem:grassmann-gap` (equality case -> isometric $(k+1)$-cube),
sparse-matrix iteration, one-map lazy-walk estimate, replacement-product amplification,
uniform Poincare constant. Assume: U2, U3 (cube exclusion), `sec:limits`. External:
none as black box (RVW, Mendel-Naor as credit; confirm).

U5. Motifs and compressor (Secs 12-13). compressor.tex (~480) + compressor-appendix.tex
(~95); ~575 lines (split U5a = Sec 12 + Sec 13.1-13.3 approx l.1-345 with the appendix,
U5b = Sec 13.4-13.5 approx l.345-480, if needed). Check: `thm:conversion` (via Lemma 2.2),
`lem:motif` (redo the $\tfrac{31}{16}$ chain, the $\tfrac{25}{27}$ step is asserted),
shrink and refresh estimates, `thm:compressor` recursion, `lem:compressor-slots`,
`lem:descriptors`. Assume: U2 (`lem:catzero`, `eq:cur-cn`), U4, Lemma 2.2, Cor 3.4.
External: none (falseeth is related work).

U6. Exact descent (Sec 14). exact.tex (~200 lines). Check: `lem:sort-lift`,
`prop:oracle-descent` (exactness of $G^{\otimes d}$, size $O(d(m/h^a+e\,\mathrm{polylog}
\,h))$, Tag-gate accounting). Assume: U5, Def 8.1, `lem:tag-amplification` (from U8;
only its bitonic memory check, so U6 can be read after U8 or that piece checked here).
External: Leighton (adapted), Batcher.

U7. Routing protocol (Sec 9). protocol.tex (~560) + probing-appendix (~160) + two.tex
(~90); ~810 lines, so split: U7a = protocol.tex l.1-214 + probing-appendix (Def 9.1,
Thm 9.2 statement, Prop 9.3 and its proof; ~375 lines; assume Lemma 2.2,
`eq:protocol-activation` as stated); U7b = protocol.tex l.214-560 + two.tex (layout,
`lem:subdivision`, samplers, Lemma 9.4, signed motion, purchasing probes, assembly of
Thm 9.2; ~435 lines). Assume: U2 (CAT(0), filling), U3 (cube exclusion, frame).
External: BH Thm II.2.14; Chernoff-type tail (standard).

U8. Approximate tags (Sec 10). width.tex (~420) + compaction.tex (~57); ~480 lines.
Check: `lem:slack-compaction`, `lem:tag-amplification`, `prop:tag-width-packing`,
`lem:tag-shorter`, the induction, `thm:cheaptag`. Assume: U3 (Lemma 8.2, Def 8.1), U7
(Thm 9.2, Def 9.1). External: AKS, Batcher (classical), TinyRAM (credit).

U9. Amortized simulation (Sec 15). descent.tex (~230 lines). Check: `lem:lens`,
`lem:reuse`, `thm:collapse` incl. the constants $A'$, $q\le V^{o(1)}$. Assume: U3, U6,
U8. External: none.

U10. Diagonal argument (Sec 16 up to approx l.225) + trace-appendix (~70); ~295 lines.
Check: parameter conditions, `eq:diagonal-price`, `lem:trace`, the controller
programming and $Z(a)-\widehat Z(a)=I$ over $F$, the passage to unbounded dimension,
every dimension, and every field via Lemma 7.1. Assume: U3, U5, U9, U4.
External: Batcher, TinyRAM (credit). (The completion of Thm 1.1, approx l.225-250, is
not needed for Thm 1.2.)

Suggested order: U1, U2, U3, U4, U5, U7a, U7b, U8, U6, U9, U10 (U4-U5 and U7-U8 are
independent branches and can run in parallel after U3).

## 6. Shorter routes (complex field, dimension 2)

- Complex field: no. The paper gives no separate route; $\mathbb C$ is never named in
  the proof. It is reached only as "the given field" at the end of Lemma 7.1, through the
  finite-field contradiction for every prime, the characteristic-0 limit over
  $\mathbb Q$, and `lem:comparison`. (The intro mentions $\mathbb C$ only for the
  Christandl-Vrana-Zuiddam quantum functionals; those are not used to build flats.)
- Dimension 2: no. Dimension 1 is short (Sec 7: flattening rank, Cor 3.4, ultralimit).
  For $d=2$ the argument is the full one with $k=1$ (exclude the square, run Secs 8-16
  with a 1-dimensional frame and grid). The paper singles out no special case; only
  constants simplify. Sec 4.2 (norm rigidity) shows that any realized normed plane is
  Euclidean but does not produce a plane.

MAP COMPLETE
