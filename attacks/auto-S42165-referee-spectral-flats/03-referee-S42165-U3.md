# Referee report S42165, unit U3 (ports.tex, catalysts.tex)

## Source and unit

OpenAI, "Euclidean geometry in the asymptotic spectrum of tensors" (November 24, 2026), github.com/openai/math at commit 3344da59991ed94f9ba711217b29c1d760badfa6, files `build/ports.tex` (Section 7, `sec:prices`) and `build/catalysts.tex` (Section 8, `sec:catalysts`), read verbatim from raw.githubusercontent.com in the browser pane. Definitions read from `intro.tex` (spectral flat: a copy of $\mathbb R^d$ with compatible spectral prices whose binary wires cost their Euclidean lengths) and `prices.tex` (spectral point, price, placement, spectral space, scale $\delta(S)$, `eq:span-price`, `eq:move`, `eq:price-ordinary-sum`, Sec 2.4, Lemma `lem:comparison`, Cor `cor:spectral-geodesic`). The statements of Theorem `thm:geometry` and the subsection "Filling rectangles and cubes" were read in `curvature.tex` and assumed as stated.

Card served: S42165 (preprint Theorem 1.2 `thm:flats`). Unit U3.

## Statements checked

1. Lemma 7.1 (`lem:transfer`). Fix $a\ge1$. If spectral $a$-flats exist over every finite prime field, they exist over every field.
2. (ports.tex, after the lemma) If Theorem 1.2 fails, there are a finite prime field $F$ and a largest dimension $k\ge1$ of a spectral flat over $F$; dimension $1$ is realized over every field (two-party flattening rank, Cor 3.4, rescaled ultralimit); realized dimensions are downward closed.
3. (ports.tex, cube exclusion) Let $C$ be the distance matrix of the $2^{k+1}$ corners of the Euclidean unit $(k+1)$-cube. There is $\varepsilon=\varepsilon(F,k)>0$ such that for every complete $\operatorname{CAT}(0)$ spectral space $X$ over $F$, every $y\colon\{0,1\}^{k+1}\to X$ and every $c>0$, $\max_{u,v}|c\,d(y_u,y_v)-C_{uv}|\ge\varepsilon$.
4. (catalysts.tex) Conventions on bit networks and size; arity reduction to three; indicator tensors of deterministic verifications with unique witnesses; Definition `def:tag`.
5. Definition of approximation with gap $D$ (`eq:catalyst-gap`): $H(X-f\otimes I_X)\le h_X-D$ with $h_X=2\sum_j b_j$, at every isometric placement of the frame $\{0,\pm e_1,\ldots,\pm e_k\}$ induced by a spectral $k$-flat over $F$; invariance under translation, rotation, dilation (both sides scaled).
6. Pin/star bound: exposing $p$ pins costs at most $2kp$ in gap; fixing an exposed bit cannot increase the error price.
7. Lemma `lem:substitution`: replacing the $m$ occurrences $f_i$ by $X_i$ of gap $D_i\ge0$ gives gap at least $\min(D,D_1,\ldots,D_m)-2km$; pointwise (pinned) estimates usable on pins fixed throughout.

## Step-by-step check

### ports.tex: Lemma 7.1 (field transfer)

Reading of "spectral $a$-flat": a spectral space (in the sense of prices.tex) containing an isometric copy of $\mathbb R^a$; restricting the space to that copy gives a spectral space whose underlying metric space is $\mathbb R^a$. Both readings are equivalent, since the restriction of a spectral space to a subset is a spectral space.

Step 1 (finite lists, characteristic $p$). Let $S=\{x_1,\ldots,x_N\}\subset\mathbb R^a$ have positive diameter. The flat over $\mathbb F_p$ restricted to $S$ gives a spectral point $F^{(p)}_S$ over $\mathbb F_p$ and a scale $\delta_p(S)>0$ with $\delta_p(S)\log_2F^{(p)}_S(E_{ab}(2))=|x_a-x_b|$. For a field $K\supseteq\mathbb F_p$, Lemma `lem:comparison` (assumed) says restriction of spectral points over $K$ to $\mathbb F_p$-tensors is onto the spectrum over $\mathbb F_p$; so some $F'$ over $K$ agrees with $F^{(p)}_S$ on all $\mathbb F_p$-tensors, in particular on the wires. Prices $\delta_p(S)\log_2F'$ then define a spectral space over $K$ on $S$ with the Euclidean distances ($F'(\Delta_S(2))=2$ still holds, since $\Delta_S(2)$ is defined over $\mathbb F_p$). Checked.

Step 2 (finite lists, characteristic $0$). This is the point I checked most carefully.
- Scales. For every $p$, `eq:span-price` in the $\mathbb F_p$-flat gives $\operatorname{diam}S\le\delta_p(S)\le L$, where $L$ is the length of any spanning tree of $S$ (both are independent of $p$, because the distances are). So $\delta_p(S)\in[\operatorname{diam}S,L]$, a compact interval in $(0,\infty)$. Checked.
- Evaluations. The set of rational tensors on $S$ in standard coordinate spaces is countable. For a rational tensor $T$, $T\bmod p$ is defined for all $p$ not dividing its denominators, and $0\le F^{(p)}_S(T\bmod p)\le R(T\bmod p)\le\prod_j n_j$, a bound independent of $p$. A diagonal extraction gives one infinite sequence of primes along which $\delta_p(S)\to\delta>0$ and $F^{(p)}_S(T\bmod p)\to F(T)$ for every rational $T$ (each sequence is defined for all but finitely many terms). Checked.
- Axioms of $F$. $F(0)=0$, $F(1)=1$. For rational $X,Y$, $(X\otimes Y)\bmod p=(X\bmod p)\otimes(Y\bmod p)$ and likewise for $\oplus$, for every $p$ avoiding the denominators of $X,Y$; so multiplicativity and additivity pass to the limit. If $X\le Y$ over $\mathbb Q$ via rational local maps $A_j$, then for $p$ avoiding the denominators of $X,Y,A_j$, $X\bmod p\le Y\bmod p$ via $A_j\bmod p$, and monotonicity passes to the limit. Independence of the chosen bases follows from monotonicity (basis changes are mutual restrictions). So $F$ is a spectral point on $S$ over $\mathbb Q$. Checked; this is what the text calls "every rational restriction and every tensor-product or direct-sum identity survives reduction at all sufficiently large primes".
- Right scales and distances. $F(\Delta_S(2))=\lim 2=2$ and $\delta\log_2F(E_{ab}(2))=\lim\delta_p(S)\log_2F^{(p)}_S(E_{ab}(2))=|x_a-x_b|$, using $\delta>0$ and continuity of $\log_2$ on $[1,2]$ (wire values lie in $[1,2]$). So $(S,\delta\log_2F)$ is a spectral space over $\mathbb Q$ realizing the array. Checked.
- Arbitrary field of characteristic $0$, e.g. $\mathbb C$. Every such field $K$ contains $\mathbb Q$; Lemma `lem:comparison` with $k=\mathbb Q\subseteq K$ gives $F_K$ over $K$ agreeing with $F$ on all rational tensors, hence on wires and on $\Delta_S(2)$. Checked. A singleton list is trivial.

Step 3 (ultralimit to $\mathbb R^a$). Index the finite lists $L\subset\mathbb Q^a$ containing $0$ by inclusion, and take an ultrafilter on this directed set containing all tails $\{L:L\supseteq L_0\}$. Each $L$ carries the finite spectral space of Step 1 or 2 over the given field (finite, hence complete), based at $0$. For $q\in\mathbb Q^a$ the point $q\in L$ is defined on a tail, and $d(q,q')=|q-q'|$ is constant on the tail of lists containing both. The pointed ultralimit (Sec 2.4, assumed; its directed-set version is the one already used for the infinite-space version of Theorem 3.1) therefore contains an isometric copy of $\mathbb Q^a$ with compatible prices for all tensors over the field, including uncountable fields such as $\mathbb C$ (Sec 2.4 states this). Metric completion (Sec 2.4) contains the closure of this copy, which is isometric to $\mathbb R^a$; restricting to it gives a spectral $a$-flat. Checked. The passage from a sequence-indexed ultralimit to a directed-set ultralimit is routine and I filled it in this way.

### ports.tex: largest realized dimension, dimension 1, cube exclusion

Failure gives a prime field. If Theorem 1.2 fails, some field $K$ and some $a$ admit no $a$-flat over $K$; by the contrapositive of Lemma 7.1 some finite prime field $F$ admits no $a$-flat. Checked.

Downward closure. Restrict an $a$-flat to a coordinate subspace $\mathbb R^{a'}$, $a'<a$. Checked (restriction of a spectral space to a subset is a spectral space).

Dimension $1$. On $J=\{a,b\}$ the flattening rank across $\{a\}|\{b\}$ is a spectral point with $d(a,b)=\log_2 2=1$ and $\delta(J)=\log_2\operatorname{rk}\Delta_J(2)=1$, so it is a two-point spectral space at distance $1$ over any field. Cor `cor:spectral-geodesic` (assumed) embeds it in a complete uniquely geodesic spectral space, containing a unit segment $\sigma$. Rescale the space by $L_n\to\infty$ (allowed by the definition of spectral space) and take the pointed ultralimit at the midpoint of $\sigma$. Each $t\in\mathbb R$ is represented, for $L_n\ge2|t|$, by the point of the rescaled segment at signed distance $t$ from the midpoint, and these points have constant mutual distances $|t-s|$. So the limit contains an isometric line. Checked. Hence the realized dimensions over $F$ form $\{1,\ldots,k\}$ with $1\le k<a$.

Cube exclusion. Let $\mathcal M$ be the set of $2^{k+1}\times2^{k+1}$ matrices $c\,(d(y_u,y_v))_{u,v}$ with $c>0$ and $y$ in a complete $\operatorname{CAT}(0)$ spectral space over $F$. Since rescaling a complete $\operatorname{CAT}(0)$ spectral space gives another one, "allowing all positive rescalings" changes nothing; $\mathcal M$ is closed under positive scaling. Suppose $\inf_{M\in\mathcal M}\|M-C\|_\infty=0$. Then there are spaces $X_n$ (already rescaled) and $y^n$ with $\|d(y^n_u,y^n_v)-C_{uv}\|_\infty\to0$. Take a nonprincipal ultrafilter and the pointed ultralimit $X_\omega$ at $y^n_0$; the points $y^n_v$ are within $\sqrt{k+1}+1$ of the basepoint, so they define points $y_v$ with $d(y_u,y_v)=C_{uv}$ exactly. Inputs:
- $X_\omega$ is a spectral space over $F$ (Sec 2.4, assumed).
- $X_\omega$ is complete and geodesic, as a metric ultralimit of geodesic spaces (classical: Bridson-Haefliger, Metric spaces of non-positive curvature, Lemma I.5.53); it is also $\operatorname{CAT}(0)$ as an ultralimit of $\operatorname{CAT}(0)$ spaces (classical, same reference, Cor II.3.10), and in any case by Theorem `thm:geometry` (assumed), which states that every complete geodesic spectral space is $\operatorname{CAT}(0)$.
- The subsection "Filling rectangles and cubes" of curvature.tex (assumed) states that in a complete geodesic spectral space, corners with the distances of a scaled Euclidean cube span an isometric cube, by successive interpolation of coordinates. I also checked independently that the inductive scheme is sound: at the stage filling coordinate $i$, any two segments parallel to $e_i$ have endpoints forming a Euclidean rectangle (sides $1$ and the distance of their base points, which is orthogonal to $e_i$), so the flat rectangle statement gives all cross distances at every pair of parameters.
So $X_\omega$ contains an isometric $[0,1]^{k+1}$. Rescale $X_\omega$ by $L_n\to\infty$ about the cube's center and take the pointed ultralimit: as in the dimension-1 step, each $t\in\mathbb R^{k+1}$ is represented for $L_n\ge 2|t|_\infty$, with constant Euclidean mutual distances, giving an isometric $\mathbb R^{k+1}$ in a spectral space over $F$, that is a $(k+1)$-flat over $F$. This contradicts maximality of $k$. Hence $\varepsilon:=\inf_{M\in\mathcal M}\|M-C\|_\infty>0$, uniformly over all such spaces, placements and rescalings, depending only on $F$ and $k$. Checked.

Remark: by Theorem `thm:geometry` and Cor 3.4 every spectral space over $F$ embeds with prices in a complete $\operatorname{CAT}(0)$ spectral space over $F$, so the exclusion holds in every spectral space over $F$; this is how downstream units may use it, and it is consistent with the text.

### catalysts.tex: bit networks, size, Definition def:tag

Bit networks and size are conventions; nothing to prove. Note that "a closed wire with no vertex contributes the field element $2$" means $\operatorname{tr}I_2=2$ in the field, which is $0$ when $F=\mathbb F_2$; correct as written, flagged only for downstream units.

Arity reduction (asserted, filled in). For a fixed tensor $T$ on $r$ binary ports, build with trivalent copy tensors $[u=v=w]$, AND gates $[w=u\wedge v]$ and NOT gates the bits $b_a=[x=a]$ for all $a\in\{0,1\}^r$; exactly one $b_a$ equals $1$, so $T(x)=\prod_a\varphi_a(b_a)$ with unary vectors $\varphi_a=(1,T(a))$. Every input $x$ has exactly one consistent assignment of the internal bits, so the contracted network equals $T$ over any field. Size depends only on $r$. This is the text's "testing the selected entry". Routine.

Indicator of a verification relation (asserted, filled in). A deterministic Boolean circuit with gate tensors and the output bit contracted with $e_1$ computes the number of accepting witnesses, read in the field; with exactly one witness per accepting input (and zero for rejecting inputs) this is the $0/1$ indicator over every field, including characteristic $2$. Routine; the uniqueness hypothesis is exactly what makes it field-independent.

Definition `def:tag`: a well-defined $0/1$ tensor with $n=2^h$, open data $n$ payloads of $w$ bits and $n$ records of $h+w$ bits. Nothing to check.

### catalysts.tex: approximation with gap, ordered Euclidean frame

The frame is $\{0,\pm e_1,\ldots,\pm e_k\}$; on an isometric placement $d(-e_j,e_j)=2$, so each identity wire of $I_X$ has price $2$ and, since prices add under $\otimes$ on a common finite set (multiplicativity of $F_S$, with compatibility allowing a common $S$), $H(I_X)=2\sum_jb_j=h_X$. Checked.

Invariances. A translate or rotation of the frame inside a spectral $k$-flat is again a placement induced by a spectral $k$-flat (precompose the flat with a Euclidean isometry), so `eq:catalyst-gap` holds there. For a dilation by $\lambda>0$, rescale the ambient spectral space by $1/\lambda$; the flat becomes a flat (Euclidean metric scaled by $1/\lambda$ is isometric to $\mathbb R^k$ via $x\mapsto x/\lambda$), the dilated frame becomes a unit frame, and prices are divided by $\lambda$. Hence $H(X-f\otimes I_X)\le\lambda(h_X-D)$ on the dilated frame. Checked. If $X=f\otimes I_X$ the left side is $-\infty$, so every finite gap is admissible. Checked.

Exposed data ports. All data ports sit at the single site $0$, so any local contraction there is a restriction and cannot raise the error price. Checked.

### catalysts.tex: approximation with gap, ordered Euclidean frame

### catalysts.tex: pin/star bound, Lemma lem:substitution

Star bound. With $S$ the frame (adjoin trivial slots at unused frame sites, which leaves prices unchanged), `eq:span-price` with the star tree from $0$ to the $2k$ sites $\pm e_j$, each edge of length $1$, gives $\delta(S)\le2k$. $S$ has diameter $2>0$, so `eq:price-ordinary-sum` applies on $S$. Checked.

Pin bound (sketched in the text; filled in). Write $E=X-f\otimes I_X$ and, for $\sigma\in\{0,1\}^p$, $E_\sigma$ for $E$ with the pins fixed to $\sigma$ (contraction with $e_\sigma$ at $0$). Then $E=\sum_\sigma E_\sigma\otimes e_\sigma$, an ordinary sum of $2^p$ tensors with the same output spaces on $S$. Each $E_\sigma\otimes e_\sigma$ has the same price as $E_\sigma$: tensoring with a nonzero local vector at $0$ is reversible by restriction at $0$. If $H(E_\sigma)\le h_X-D$ for all $\sigma$, `eq:price-ordinary-sum` gives $H(E)\le h_X-D+\delta(S)\log_22^p\le h_X-D+2kp$. Checked. Conversely $E_\sigma$ is a restriction of $E$ at $0$, so fixing an exposed bit cannot increase the error price. Checked.

Lemma `lem:substitution`. Setup as I read it: a multilinear contraction $\mathcal C$ (internal tensors and wires) of the occurrences $f_1,\ldots,f_m$ produces $Y=\mathcal C[f_1,\ldots,f_m]$ with old catalyst pairs and $H(Y-g\otimes I_Y)\le h_Y-D$ on every frame placement. Each $X_i$ satisfies $H(E_i)\le h_{X_i}-D_i$ with $E_i=X_i-f_i\otimes I_{X_i}$, its catalyst ports placed in the same frame, and $\mathcal C$ does not touch them. Put $Y'=\mathcal C[X_1,\ldots,X_m]$, $I_{Y'}=I_Y\otimes\bigotimes_iI_{X_i}$, $h_{Y'}=h_Y+\sum_ih_{X_i}$.
- Expansion. Multilinearity in occurrences gives $Y'-g\otimes I_{Y'}=\sum_{A\subseteq[m]}T_A$ with $T_\emptyset=(Y-g\otimes I_Y)\otimes\bigotimes_iI_{X_i}$ (this uses that the new pairs are kept open) and $T_A=\mathcal C[E_i\ (i\in A),\ f_i\otimes I_{X_i}\ (i\notin A)]$. Checked.
- $A=\emptyset$. Prices add under $\otimes$ on $S$: $H(T_\emptyset)\le h_Y-D+\sum_ih_{X_i}=h_{Y'}-D$. Checked.
- $A\ne\emptyset$. Place every internal tensor of $\mathcal C$, every $f_i$, and all old exterior ports of $\mathcal C$ at $0$; place the new catalyst ports in the frame. The product of the pieces has price at most $\sum_{i\in A}(h_{X_i}-D_i)+\sum_{i\notin A}h_{X_i}$ (tensors supported at one site have price $0$). All contractions of $\mathcal C$ join indices at $0$, hence are restrictions at $0$. Then move the $h_Y$ old exterior catalyst bits from $0$ to their sites at distance $1$; by `eq:move` with $q=2$ this costs at most $h_Y$. So $H(T_A)\le h_{Y'}-\sum_{i\in A}D_i\le h_{Y'}-\min_iD_i$, using $D_i\ge0$. Checked.
- Summation. $2^m$ terms on $S$; `eq:price-ordinary-sum` and $\delta(S)\le2k$ give $H(Y'-g\otimes I_{Y'})\le h_{Y'}-\min(D,D_1,\ldots,D_m)+2km$. This is the claimed gap. Checked.
- Pins. If occurrence $i$ only has the pinned estimate and $\mathcal C$ contracts its pins with fixed basis vectors at $0$, use $E_{i,\sigma}$ in place of $E_i$ in the terms; the bound per term is unchanged. Checked. If the pins are not fixed throughout, the pin bound above must be paid first, as the statement implies.
- Degenerate cases ($m=0$; all $b_j=0$; some $T_A=0$) are covered by $H(0)=-\infty$ and the trivial-slot convention.

## Inputs used

- prices.tex (assumed, not re-checked): definition of spectral point, price, spectral space and scale; `eq:span-price`; `eq:move`; `eq:price-ordinary-sum`; Sec 2.4 (metric completion and pointed ultralimits of spectral spaces, prices for tensors over arbitrary fields); Lemma `lem:comparison`; Cor `cor:spectral-geodesic`.
- curvature.tex (assumed, as stated there): Theorem `thm:geometry` (every complete geodesic spectral space is $\operatorname{CAT}(0)$; every spectral space embeds in one), and the subsection "Filling rectangles and cubes" (corners with scaled Euclidean cube distances span an isometric cube).
- Classical: metric ultralimits of geodesic spaces are complete and geodesic, ultralimits of $\operatorname{CAT}(0)$ spaces are $\operatorname{CAT}(0)$ (Bridson-Haefliger, Lemma I.5.53 and Cor II.3.10); compactness of countable products of compact intervals (diagonal extraction); reduction of rational tensors and maps modulo large primes.

## Inputs used

## Issues

1. (minor/expository) Lemma 7.1, characteristic $0$: the limit construction is compressed into four sentences. The filled-in details (uniform bound $R(T\bmod p)\le\prod_jn_j$, diagonal extraction, $\delta=\lim\delta_p\ge\operatorname{diam}S>0$, monotonicity via reduction of the rational restriction maps, then `lem:comparison` for $\mathbb Q\subseteq K$) are all routine and the argument is correct, including for $K=\mathbb C$.
2. (minor/expository) Lemma 7.1, second paragraph: the ultralimit is over the directed family of finite lists, not over a sequence, and points are only eventually defined. Sec 2.4 is written for sequences, but the directed-set version is the one the paper already uses for the infinite-space version of Theorem 3.1; routine. The word "complete" for the finite spaces is harmless (finite metric spaces are complete).
3. (minor/expository) Cube exclusion: the text does not say why the pointed ultralimit is again a complete geodesic (or $\operatorname{CAT}(0)$) spectral space, which the filling subsection needs. This is classical (Bridson-Haefliger I.5.53, II.3.10) together with Sec 2.4 and Theorem `thm:geometry`. "Allowing all positive rescalings" is redundant, since the class of spaces is closed under rescaling. The constant $\varepsilon$ is not named in ports.tex; the uniform statement is $\inf_{M\in\mathcal M}\|M-C\|_\infty>0$, depending only on $F,k$.
4. (minor/expository) Pin/star bound: only sketched, but the three sentences contain the full argument (decomposition into $2^p$ conditional tensors tensored with local pin indicators, `eq:price-ordinary-sum`, $\delta(S)\le2k$ from the star). Filled in above.
5. (minor/expository) Lemma `lem:substitution`: implicit hypotheses are that all $X_i$ use the same frame (common origin and axes) as the contraction, that the contraction is multilinear in occurrences and leaves the new catalyst ports untouched (stated as "keeping all new catalyst pairs open"), and that "approximates $g$ with gap $D$" refers to $\mathcal C[f_1,\ldots,f_m]$ with its old catalyst pairs. Under this reading the proof is complete. The per-term saving is in fact $\sum_{i\in A}D_i$, stronger than needed.
6. (minor, for downstream units) Over $F=\mathbb F_2$ a closed wire contributes $2=0$; the convention is correct as written but any later count of closed loops must take this into account.

No Gap and no error found.

## Verdict

Verdict U3: Correct
