# Dependency map: OAI26 "Euclidean geometry in the asymptotic spectrum of tensors"

Source: github.com/openai/math, commit 3344da59991ed94f9ba711217b29c1d760badfa6,
`preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/`.
Purpose: split refereeing of Theorem 1.1 (1)-(3), Theorem 3.1 (2), Corollary 3.4. Not a referee report.

## 1. Source files

Exact line counts (read in the browser pane, nothing saved). Numbering: theorems share one counter per section; equations numbered per section (style.tex). Section numbers below are inferred from the \input order.

| file | lines | content |
|---|---|---|
| main.tex | 45 | title, abstract, \input order, Part I heading |
| style.tex | 68 | preamble, theorem environments |
| intro.tex | 315 | Sec 1: definitions, Thm 1.1 `thm:main` (39-58), Thm 1.2 `thm:flats` (174-177), proof strategy |
| prices.tex | 608 | Sec 2 calculus of prices (1-271: Lemmas 2.1-2.3, limits); Sec 3 geodesic extension (272-608: Thm 3.1, Lemma 3.2, Prop 3.3, Cor 3.4) |
| curvature.tex | 242 (+176) | Sec 4: Thm 4.1 shifted crossing (21-38), Lemma 4.2 norm rigidity (94-168), Thm 4.3 CAT(0) (176-229), Lemma 4.4 squared midpoint (195-212), filling rectangles/cubes (231-242); \inputs crossing-appendix at line 85 |
| crossing-appendix.tex | 176 | proof of Thm 4.1 (free fermions / vertex superalgebra, \cite{KacWang,Khoruzhii,Anthropic}) |
| ew.tex | 296 | Sec 5: Lemma 5.1 homogenization, Prop 5.2 copying/submodularity, triangle bound, Thm 5.3 mean-width law, Lemma 5.4 triangle density |
| hilbert.tex | 184 | Sec 6: Thm 6.1 `thm:hilbert`, assembly of Thm 1.1 (105-136), Cor 6.2 sharp crossing exponent |
| ports.tex | 60 | Part II start; Sec 7 field transfer (Lemma 7.1 `lem:transfer`) and cube exclusion; spectral line exists via Cor 3.4 (40-46) |
| catalysts.tex | 94 | Sec 8 borrowed wires, Lemma `lem:substitution` |
| protocol.tex | 666 (+213 +113) | Sec 9 routing, Thm `thm:protocol`; \inputs probing-appendix (213) and two (113) |
| width.tex | 442 (+58) | Sec 10 tagged permutations, Thm `thm:cheaptag`; \inputs compaction (58) |
| compressor.tex | 667 (+62 +244 +107) | Part III; \inputs port-graphs (62, Sec `sec:ports`, Prop `lem:ports`), which \inputs ports-appendix (244); motif conversion; Thm `thm:compressor`; \inputs compressor-appendix (107) |
| exact.tex | 269 | exact descent with tagged-permutation gates |
| descent.tex | 247 | Thm "Amortized simulation" (line 11), Lemma `lem:lens`, Lemma `lem:reuse` |
| diagonal.tex | 325 (+107) | Sec `sec:diagonal`: the contradiction; proof of Thm 1.2 concludes at 305-310; \inputs trace-appendix (107) |
| locators.tex | 1 | empty |
| references.bib | - | bibliography (not read) |

Total LaTeX about 5,600 lines. Part I (Secs 1-6, the geometry) is about 1,820 lines including the crossing appendix; Parts II-III (proof of Thm 1.2) about 3,700 lines.

## 2. Statements and definitions

Definitions (intro.tex, lines 12-37):
- Spectral point on a fixed finite set of $\ge 2$ sites: $F(T)\ge 0$ for every tensor; restriction (a linear map at each site) cannot increase $F$; $F(T\otimes T')=F(T)F(T')$; $F(T\oplus T')=F(T)+F(T')$ (blocks at every site); $F(0)=0$, $F(1)=1$. Rules credited to Strassen's asymptotic spectrum \cite{Strassen1988}; no separate definition of the asymptotic spectrum in the intro.
- Price: a positive multiple of $\log_2 F(T)$, with $\log_2 0=-\infty$.
- $\Delta_S(q)=\sum_{j=1}^q\bigotimes_{s\in S}e_j$ (one $q$-valued label shared by the sites of $S$).
- Mean width: $W(S)=\sqrt{2\pi}\,\mathbb E\max_{s\in S}\langle g,s\rangle$, $g$ standard Gaussian in the span of $S$; translation invariant; singleton has width 0; for a planar polygon, $W$ = half the perimeter.

Theorem 1.1 (Euclidean prices), `thm:main`, intro.tex lines 39-58, verbatim:
> Let $k$ be any field and $K$ any real Hilbert space. There is a compatible assignment $H(T;x)$ to every tensor over $k$ and every placement $x=(x_1,\ldots,x_r)$ of its indices in $K$ with the following properties.
> (1) A binary wire between $u$ and $v$ costs $\|u-v\|$. More generally, $H(\Delta_S(q))=W(S)\log_2 q$ for every nonempty finite $S\subset K$ and every integer $q\ge1$.
> (2) For each finite set $S\subset K$ of positive diameter there is a spectral point $F_S$ such that $H(T;x)=W(S)\log_2 F_S(T)$ for every tensor placed in $S$. In evaluating $F_S$, group the indices at each site and adjoin a one-dimensional factor at each unused site. Compatibility means that enlarging $S$ leaves $H(T;x)$ unchanged.
> (3) For each nonzero $T$, the price depends on $x$ only through the labeled distances $\|x_i-x_j\|$, and $H(T;tx)=tH(T;x)$ for $t\ge0$.

Theorem 1.2 (Existence of spectral flats), `thm:flats`, intro.tex lines 174-177:
> Over every field there is a spectral flat of every positive finite dimension.

A spectral flat of dimension $d$ = a copy of $\mathbb R^d$ with compatible spectral prices whose binary wires cost their Euclidean lengths (intro.tex line 170-172; formal definition to locate in prices.tex).

IMPORTANT (intro.tex lines 179-211): the proof of Theorem 1.1 is
(a) Part I geometry (Thm `thm:extension`, `thm:geometry`, Thm `thm:flatlaw`, Sec `sec:flatprice`) giving prices on a flat, plus
(b) Sec `sec:hilbert`: flats of unbounded dimension -> one system on any Hilbert space, plus
(c) Thm 1.2 = `thm:flats`, whose proof "occupies Parts II and III" (sections prices -> ports -> protocol -> motifs..exact -> width -> descent -> diagonal), a proof by contradiction assuming a largest flat dimension over a finite field.
So Thm 1.1 as stated rests on the whole paper. See Section 3 below for whether the plane / $\mathbb C$ case avoids Parts II-III.

## 3. Proof locations and dependencies

### Theorem 1.1
Proof location: hilbert.tex 105-136 (assembly paragraph after Thm `thm:hilbert`), i.e. Thm 1.1 = Thm `thm:hilbert` + Thm `thm:flats` + Thm `thm:flatlaw`.
Dependency tree (internal; file, lines):
- Thm `thm:hilbert` (Isometry-invariant spectral prices), hilbert.tex stmt 12-20, proof 22-103. Hypothesis: a spectral flat in every finite dimension over the field. Gives: compatible system on $K$, wire distance = Hilbert distance, prices jointly convex, depend only on labeled distances, homogeneous. Uses: Lemma `lem:homogenization`; eq. `eq:move`; Gaussian concentration (Poincare-type variance bound $\mathrm{Var} f\le\frac{\pi^2}{8}L^2$, proved inline 54-66 by the Maurey-Pisier interpolation trick); polar factor of a Gaussian matrix $A^*A\to I$ (law of large numbers); Tychonoff compactness + subnet; closedness of the spectrum under pointwise limits (prices.tex 31-34); Thm `thm:flatlaw` (to identify the scale $W(S)$).
- Assembly 105-136: part (1) from Thm `thm:flatlaw` + diagonal scaling rule (prices.tex 46-48); part (2) from `thm:hilbert`; part (3) from `thm:hilbert`. Lines 121-136 (seminorm, $H(T;Lx)\le\|L\|H(T;x)$ via SVD = convex combination of orthogonal maps) are extra, not in the statement of Thm 1.1.
- Thm `thm:flats` (Existence of spectral flats): hypothesis of `thm:hilbert`. Proof "concludes in Section `sec:diagonal`" and occupies Parts II-III (ports, catalysts, protocol, width, compressor, exact, descent, diagonal + appendices). NOT in the scope of this map's referee units; see the caveat below.
- Lemma `lem:homogenization` (Homogeneous flat prices), ew.tex stmt 12-17, proof 18-36. Uses Cor 3.4 (embedding into complete geodesic spectral space + convexity along simultaneous geodesics; the proof cites Thm `thm:geometry` for the embedding, but only the embedding/convexity part, which is Cor 3.4, is used, not CAT(0)); eq. `eq:move`; eq. `eq:span-price`; compactness of the spectrum.
- Thm `thm:flatlaw` (Mean width of a shared label), ew.tex stmt 161-166, proof 168-245: if $\mathbb R^D$ embeds isometrically in a spectral space then $\delta(V)=W(V)$ for finite $V\subseteq\mathbb R^D$. Uses: Cor 3.4 convexity (lines 169-174, convex in an extra leg), Lemma `lem:homogenization` (and its proof, for the $t\downarrow0$, $t\to\infty$ limits, 236-244), Prop `lem:submod`, the triangle bound $2\delta(\{a,b,z\})\le d(a,b)+d(b,z)+d(z,a)$ (ew.tex 120-138), Lemma `lem:triangle-density`, mean-width facts (ew.tex 142-159, elementary).
- Prop `lem:submod` (Copying a common label; submodularity of $\delta$), ew.tex stmt 47-58, proof 60-117. Uses Lemma `lem:comparison` (field extension, prices.tex 239-271, which uses `lem:spectral-comparison` and Zariski's lemma), Lemma `lem:spectral-closure` (degeneration bound, prices.tex 133-150, uses `eq:price-ordinary-sum`). Related to \cite[Prop 3.1]{nine}.
- Triangle restriction, ew.tex 120-138: Behrend set + Strassen/CVZ graph-tensor restriction \cite{Strassen87,Behrend,cvzgraph} (three wires of dim $n$ restrict to a 3-party diagonal of size $n^{2-o(1)}$). Standard (Behrend 1946; Strassen 1987).
- Lemma `lem:triangle-density`, ew.tex 251-282: triangle support functions span a dense subspace of $C(\mathbb S^{D-1})$. Self-contained proof; alternatively Schneider's triangle theorem \cite{Schneider1996}, \cite[pp. 2-3]{SS}. Uses Riesz representation and Hahn-Banach (textbook).
- Planar remark ew.tex 285-289: $W(K)=\frac12\mathrm{per}(K)$ for planar polygons \cite{Schneider} (textbook).
- Thm `thm:geometry` (CAT(0)), curvature.tex 176-229, with Lemma `lem:norm` (norm rigidity, 94-168) and Thm `thm:crossing` (shifted crossing, 21-38, proof in crossing-appendix.tex, \cite{Anthropic,Khoruzhii}): NOT needed for Thm 1.1 given `thm:flats`; they feed the proof of `thm:flats` (rectangle/cube filling, curvature.tex 231-242).

CAVEAT (plane, field $\mathbb C$): the paper has no separate argument for $K=\mathbb R^2$.
(a) Parts (1)-(2) on $K=\mathbb R^2$ need only one 2-dimensional spectral flat plus `lem:homogenization`, `thm:flatlaw` ($D=2$).
(b) Part (3) (dependence only on labeled distances, i.e. rotation/reflection invariance) is obtained only through `thm:hilbert`, whose proof uses flats of unbounded dimension $N\to\infty$ (Gaussian embeddings $\mathbb R^m\to\mathbb R^N$). So even the plane case of (3) uses `thm:flats` in all dimensions.
(c) `thm:flats`, even in dimension 2, is proved only by the contradiction argument of Parts II-III (assume a largest flat dimension $k\ge1$ over a finite field; field transfer via `lem:comparison`). No direct construction of a 2-dimensional flat over $\mathbb C$ appears.
So "Thm 1.1 (1)-(3) for the plane over $\mathbb C$" = units A-C below CONDITIONAL on `thm:flats` (at least: a 2-dim flat for (1)-(2), flats of every dimension for (3)).
### Theorem 3.1 (2)
prices.tex holds two sections: Sec 2 "The calculus of prices" (`sec:spectra`, lines 1-271) and Sec 3 "Geodesic extension" (`sec:geodesic`, lines 272-608).
Statement `thm:extension`, prices.tex 289-312 (verbatim): Let $F$ be a spectral point on $J$ over $k$, $d_F(a,b)=\log_2 F(E_{ab}(2))$.
(1) For $a\ne b$ in $J$ and nonnegative $\lambda_a,\lambda_b$ with $\lambda_a+\lambda_b=d_F(a,b)$ there is an extension by $p$ with $d_{F'}(a,p)=\lambda_a$, $d_{F'}(p,b)=\lambda_b$.
(2) For integers $w_i\ge0$ on $J$, $g_F(w)=\sup_{h\ge1,\,T\ne0}\frac{\log_2 F(T)}{h}$ over $T\in\bigotimes_{i\in J}k^{2^{hw_i}}$; then
$g_F(w)=\min_{F'\text{ extends }F}\sum_{i\in J}w_i d_{F'}(p,i)$ (3.1 = `eq:spectral-star`), the minimum attained by an extension whose center may depend on $w$.
("$F'$ extends $F$": $F'(\iota T)=F(T)$ for every old tensor, $\iota$ = trivial leg at $p$; lines 283-287.)
Proof: prices.tex 313-393 (one proof for both parts; about 80 lines). Uses:
- spectral point axioms, rank bound $1\le T\le R(T)$, $F(\Delta_J(r))=r$ (prices.tex 9-34);
- compactness of the set of spectral points in the pointwise topology (prices.tex 31-34, a two-line argument: closed subset of $\prod_T[0,R(T)]$);
- ordinary subadditivity: an ordinary sum is a restriction of a direct sum (prices.tex 118-131, eq. `eq:price-ordinary-sum`);
- Lemma `lem:spectral-comparison` (Strict spectral comparison), prices.tex 172-234, with its own full proof (Positivstellensatz-type separation in the localized semiring, extreme-state multiplicativity). Credited as a form of Strassen 1988 \cite{Strassen1988}, see also \cite{Fritz,WZ}. Standard in substance (Strassen's Vergleichssatz / Zuiddam's thesis; Fritz's abstract Positivstellensatz), but the paper re-proves it; a referee can either check lines 177-234 or accept it from the literature.
- No other internal result. Part (1) is not needed for part (2), but the proof treats both at once.
After the proof, prices.tex 395-406: extension of Thm 3.1 to arbitrary (infinite) spectral spaces via the pointed ultralimit of `sec:limits` (prices.tex 152-164). Not part of 3.1(2) as stated, but used by Cor 3.4.

### Corollary 3.4
Statement `cor:spectral-geodesic`, prices.tex 584-592 (verbatim): Every spectral space embeds with prices unchanged into a complete uniquely geodesic spectral space. Prices are convex along simultaneous geodesics. In particular in any spectral space, if the two interval points exist,
$d([a,b]_t,[c,e]_t)\le(1-t)d(a,c)+t\,d(b,e)$ for $0\le t\le1$ (3.4 = `eq:wire-busemann`), where $[a,b]_t$ is a point at distances $t\,d(a,b)$, $(1-t)d(a,b)$ from $a,b$ (line 582).
Proof: prices.tex 593-607 (15 lines). Uses:
- Proposition `prop:joint-convexity` (3.3, Joint convexity of placement), stmt 502-512, proof 514-579. It uses Lemma `lem:wire-one-index` (3.2, One index; stmt 450-454, proof 455-492), the exterior-algebra identity $D_jL_i+L_iD_j=\delta_{ij}I$ (eq. `eq:wire-exterior`, 427-439) and binomial level choice (eq. `eq:wire-binomial`, 440-448), the index-moving estimate (eq. `eq:move`, 64-72, and 414-425), ordinary subadditivity (118-131), normalization on subsets (87-116).
- Thm 3.1(1) and its infinite-space version (395-406), which uses `sec:limits` (152-164: metric completion and pointed ultralimits of spectral spaces) and eq. `eq:span-price` (52-62) for bounded scales.
- Definition of spectral space (prices.tex 76-85).
Midpoint uniqueness: from (3.4) with $a=c,b=e$ (line 598), so only Prop 3.3 + Lemma 3.2 are needed for it.
External: only Strassen 1988 (via Lemma `lem:spectral-comparison`); the exterior-algebra relation is elementary; \cite{Anthropic,Khoruzhii} are mentioned as related, not used.

## 4. Proposed referee units

Section numbers: Sec 2 = prices.tex 1-271, Sec 3 = prices.tex 272-608, Sec 5 = ew.tex, Sec 6 = hilbert.tex. Units U1-U4 cover everything in scope; U5 only records what stays outside it.

**U1. Foundations and exact extension (Thm 3.1)**: prices.tex 1-406 (about 406 lines) + intro.tex 1-37 (definitions).
- Check: semiring, spectral points, compactness (9-34); $\delta$, $d$, (2.1) `eq:span-price`, (2.2) `eq:move` (36-72); spectral space, normalization on subsets (76-116); ordinary sums (2.3) (118-131); Lemma 2.1 closure (133-150); Sec 2.4 limits (152-164); Lemma 2.2 strict comparison (172-234); Lemma 2.3 field comparison (239-271); Thm 3.1 (1) and (2) (289-393); infinite-space version (395-406).
- May assume: Tychonoff; Zariski's lemma; ultrafilters/ultralimits. Lemma 2.2 is a form of Strassen's Positivstellensatz (Strassen 1988, J. reine angew. Math.; Fritz 2021, Comm. Algebra; Wigderson-Zuiddam 2026, Bull. AMS survey). It is classical, but the inline proof is the authors' own. The referee may check it or accept it from Strassen/Fritz with a note on whether the stated form ($F(X)<F(Y)$ for all $F$ $\Rightarrow$ $KY^m\ge X^m$) matches.
- For field $\mathbb C$: Lemma 2.3 is not needed by Thm 3.1 or Cor 3.4. It is needed later only for Prop 5.2 (and then not over $\mathbb C$, which is algebraically closed) and for Lemma 7.1 in Thm 1.2.

**U2. Geodesic extension (Cor 3.4)**: prices.tex 407-608 (about 200 lines).
- Check: exterior identity (3.2) and binomial levels (3.3) (427-448); Lemma 3.2 One index (450-492); Prop 3.3 joint convexity (502-579); Cor 3.4 (582-607), including uniqueness of interval points from (3.4) (598), the countable-round midpoint insertion, completion and bisection (599-606).
- May assume from U1: (2.2), (2.3), normalization on subsets, Sec 2.4 limits, Thm 3.1(1) and its infinite-space version.
- External: none beyond elementary exterior algebra.

**U3. Flat prices and the mean-width law (Thm 5.3)**: ew.tex 1-296 (296 lines).
- Check: Lemma 5.1 homogenization (12-36); Prop 5.2 copying/submodularity (47-117); triangle bound $2\delta(\{a,b,z\})\le$ perimeter (120-138); mean-width facts (142-159); Thm 5.3 (161-245); Lemma 5.4 triangle density (251-282); planar half-perimeter (285-289).
- Point to check: Lemma 5.1 cites Thm 4.3 (CAT(0)) for the embedding. Confirm that only Cor 3.4 (embedding + convexity) is used, so that Sec 4 and Thm 4.1 stay out of scope.
- May assume: Cor 3.4; Lemma 2.1; Lemma 2.3 (or skip it over $\mathbb C$); (2.1)-(2.3); compactness of the spectrum.
- External, all standard: the Behrend set (1946) and the graph-tensor restriction of Strassen 1987 / Christandl-Vrana-Zuiddam 2019 (Comput. Complexity), which give a 3-party diagonal of size $n^{2-o(1)}$ from a triangle of $n$-wires; Riesz representation; Hahn-Banach; Schneider's book (2014) for mean width. The Schneider 1996 triangle theorem and Schneider-Schuster 2007 are optional: Lemma 5.4 is proved inline.
- For the plane: $D=2$ throughout.

**U4. Hilbert-space system and assembly of Thm 1.1**: hilbert.tex 1-136 (136 lines) + intro.tex 25-58.
- Check: Thm 6.1 (12-103): Gaussian random isometries $A=G/\sqrt N$, the variance bound $2\mathrm{Var}f\le\frac{\pi^2}{4}L^2$ (54-66), the polar factor, the subnet limit, and that the limits are spectral points with scale $W(S)$. Also the assembly 105-119, which gives parts (1)-(3).
- Lines 121-136 (seminorm, $H(T;Lx)\le\|L\|H(T;x)$) are optional.
- May assume: Lemma 5.1; Thm 5.3; (2.2); closedness of the spectrum under pointwise limits; Thm 1.2 as a HYPOTHESIS: spectral flats of every finite dimension over the field.
- External, standard: Gaussian Poincare inequality via the Maurey-Pisier rotation (proved inline); weak law of large numbers; subnets/Tychonoff; SVD.
- Plane caveat: part (3) for $K=\mathbb R^2$ still uses flats $\mathbb R^N$ with $N\to\infty$.

**U5 (OUT OF SCOPE; record only)**: Thm 1.2 existence of spectral flats. It covers curvature.tex + crossing-appendix (418 lines: Thm 4.1 via free fermions/vertex superalgebras, Kac-Wang; Lemma 4.2; Thm 4.3 CAT(0) with Bridson-Haefliger) and Parts II-III (ports ... diagonal + appendices, about 3,700 lines). It rests on recent unrefereed sources: \cite{Anthropic} = "Claude (Anthropic), A $2^{o(n)}$ time algorithm for 3-SAT", Hexagon preprint 2610.00577v1 (Oct 27, 2026); \cite{Khoruzhii} = K. Khoruzhii, "Crossing decomposition for subquadratic noncommutative circuits", Lemmata, Nov 2/4 2026; \cite{nine} = OpenAI 9/4 matrix multiplication preprint; Mendel-Naor nonlinear spectral calculus. Without Thm 1.2, Thm 1.1 is proved only conditionally, by U1-U4. Unconditionally the paper gives only a spectral LINE (ports.tex 40-46: two-party flattening rank + Cor 3.4 + ultralimit), i.e. Thm 1.1 for collinear sites.

Order: U1 first, then U2. U3 needs U2. U4 needs U3. U1 and U2 can run in parallel if U2 takes U1's statements as given.
Not used anywhere in scope: CVZ quantum functionals \cite{CVZ}, which are cited only in related work and for the field-change remark (prices.tex 238); SpectralSublevels \cite[Cor 2.4]{SpectralSublevels} (Christandl-Hoeberechts-Nieuwboer, arXiv:2411.15789), which is cited only for the geometric-closure remark in Lemma 2.1; \cite{nine} Prop 3.1, which is cited as "related" in Prop 5.2.

## 5. README, Lean formalization, errata, later versions

README (read in full): it is the "November 24, 2026 edition". It summarizes Thm 1.1, links the companion papers (`The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026`, `An-exponential-bound-for-sunflowers-November-24-2026`), gives build instructions, and gives the BibTeX key `OAI:Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026`.

Lean: the README says that "on a convex Euclidean chart with jointly convex diagonal prices" the formal development identifies the shared-bit price with the normalized mean width. Link: `lean/OAI/LinearAlgebra/SpectralBooks/SpectralFlatLaw.lean#L98-L104` (130 lines).
- Theorem `flatDiagonalLaw_chart`: for `P : SpectralPlacementPrices K X` with `CATZero X`, it states `P.diagonal (S.image e) = meanWidth S hS` for an isometric chart $e$ of a convex set $C\subseteq E$ (finite-dimensional inner product space).
- It ASSUMES `P.JointlyConvexDiagonal hX`, i.e. synchronized geodesic convexity of the binary diagonal price. That is Prop 3.3 / Cor 3.4 specialized to diagonals; the docstring calls it "the cited joint convexity theorem".
- It also assumes the CAT(0) structure on $X$. Monotonicity, intersecting submodularity (Prop 5.2) and the triangle half-perimeter bound are supplied from `P`'s API in imported files. Not checked: whether those are proved or axiomatized, and whether `SpectralPlacementPrices` faithfully encodes the spectral-point axioms.
- So Lean covers roughly Thm 5.3 given Cor 3.4 (and possibly Prop 5.2). It does NOT cover Thm 3.1, Lemma 3.2, Prop 3.3, Cor 3.4, Lemma 5.1, Thm 6.1 or Thm 1.2.
- The README also links `lean/docs/107.md` for the matrix multiplication application (not read).

Errata / later versions: the GitHub API listing of `preprints/` (761 entries, at main and at the pinned commit) has exactly one directory for this paper. There is no erratum, correction or later edition. The paper directory at main has the same git SHAs as at commit 3344da59 (README be4db15, build c24275f, paper.pdf 454c78c), so main = pinned commit.
Related earlier release, not checked: `Matrix-Multiplication-Nine-Fourths-October-2-2026` (an earlier 9/4 preprint; \cite{nine} is the 9/4 preprint).

MAP COMPLETE
