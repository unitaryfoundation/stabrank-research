# Referee report: S42165 unit U9 (descent.tex)

## Source and unit

OpenAI, "Euclidean geometry in the asymptotic spectrum of tensors" (November 24, 2026),
github.com/openai/math at commit 3344da59991ed94f9ba711217b29c1d760badfa6, file
`build/descent.tex`, read verbatim in the browser pane. Definitions consulted verbatim:
`prices.tex` (prices, placement, `eq:move`, `eq:span-price`, `eq:price-ordinary-sum`,
rescaling of spectral spaces), `catalysts.tex` (bit networks and size, `def:tag`,
`eq:catalyst-gap`, pins, `lem:substitution`), `exact.tex` (statement of
`prop:oracle-descent`, normalized networks), `width.tex` (statement of `thm:cheaptag`),
`intro.tex` (definition of a spectral flat).

Unit U9 = the whole of `sec:descent`: Theorem `thm:collapse`, Lemma `lem:lens` with
`eq:lens-binomial`, Lemma `lem:reuse`, and the proof of `thm:collapse`.

## Statements checked

**thm:collapse (Amortized simulation).** For every sufficiently large fixed integer $A$
there is an integer $A'>A$ such that, with $V=2^w$ and $w$ large, every tick (trivalent bit
network) of size at most $V$ with at most $V/w^{A'}$ pins admits, for some positive integer
$q\le V^{o(1)}$, a trivalent network of size at most $qV/w^A$ approximating the product of
$q$ copies, with gap at least $V^{1-o(1)}$ pointwise in their separate pins; envelopes
uniform in the tick.

**lem:lens.** Grid $\{3,6,\ldots,3g\}^k$, foci $\pm Re_j$ with $R\ge 8g$, $E$ external
pairs (rails), cell factors $X$ of gap $\ge D>0$ against $f\otimes I_X$, both constructions
summed over the same $\le 2^\ell$ choices. The difference has price at most
$2RE-D+O_k(Eg^2/R)+2kR(\ell+g^k)$, and more precisely, with $L=g^k$ and $c$ the binary
diagonal price $\delta$ on the $2k$ foci, at most
$2RE+C_kEg^2/R+c\ell+c\log_2\big((1+2^{-D/c})^L-1\big)$.

**lem:reuse.** A scalar network at fixed pins with gap $D=V^{1-o(1)}$ and
$B\le V^{1+o(1)}$ catalyst pairs; with $g=V^{o(1)}$, the $g^k$ copies spliced along grid
lines approximate the product pointwise with gap $V^{1-o(1)}$ and have $g^{k-1}B$
external pairs.

## Step-by-step check

### Lemma lem:lens

1. *Expansion.* For one choice $\omega$ (wiring, local factors, settings) the approximate
   minus exact contraction is $\sum_{\emptyset\ne S}T_{\omega,S}$, where $T_{\omega,S}$ uses
   $X_x-f_x\otimes I_{X_x}$ at $x\in S$ and $f_x\otimes I_{X_x}$ elsewhere (multilinearity).
   With $L=g^k$ cells there are $\binom Li$ sets with $|S|=i$, hence at most
   $2^\ell\binom Li$ terms with $i$ errors overall. Correct.
2. *Placement.* Each cell $x$ uses the translated unit frame: data at $x$, a direction-$j$
   passage with incoming end at $x-e_j$ and outgoing end at $x+e_j$. The grid and foci lie
   in one spectral $k$-flat, so the translated frame is an isometric placement induced by
   that flat and `eq:catalyst-gap` applies at every $x\in S$; the definition explicitly
   allows translated frames and exposed data. Pins are fixed, as permitted pointwise.
3. *Per-cell allowance of 2 per passage.* Attached pair at $x\notin S$: the through
   identity is a binary wire of length $|2e_j|=2$. Other (unattached) passage: move both
   ends to $x$ by `eq:move`, cost $1+1=2$; then the arbitrary local contraction with the
   data happens at the single site $x$, which is a local map (price $0$). At $x\in S$ the
   error has price $\le h_X-D$ with $h_X=2\cdot\#\{\text{attached pairs}\}$, so the cell
   costs (passages through $x$)$\cdot 2-D$. The whole term is a contraction of these
   factors and the rail link wires, all contractions at common sites; by subadditivity
   ("Ordinary sums", first sentence, `prices.tex`) its price is at most the sum. Correct.
4. *Telescoping to $2R$.* Let a direction-$j$ rail visit cells $x_1,\ldots,x_g$ with
   $x_{t+1}=x_t+3e_j$, $x_{1,j}=3$, $x_{g,j}=3g$. Longitudinal lengths: first end link
   $R+x_{1,j}-1$, passages $2g$, interior links $(g-1)\cdot(3-2)$, last end link
   $R-x_{g,j}-1$. Sum $=2R+3g-3-(x_{g,j}-x_{1,j})=2R$. I recomputed this; it is exact.
5. *End-link excess.* Perpendicular offset $u$ = the other coordinates of the line, each in
   $[3,3g]$, so $\|u\|^2\le 9(k-1)g^2$. Longitudinal part: $R+2\ge R/2$ at the negative end,
   and $R-3g-1\ge R/2$ at the positive end because $R\ge 8g\ge 6g+2$ for $g\ge1$. Note the
   grid sits in the positive orthant, not centred; the hypothesis $R\ge8g$ covers this.
   The identity $\sqrt{a^2+\|u\|^2}-a=\|u\|^2/(\sqrt{a^2+\|u\|^2}+a)\le\|u\|^2/(2a)$ is
   correct, giving excess $\le 9(k-1)g^2/R$ per end link and $C_k=18(k-1)$ per rail.
   Distances in the flat are Euclidean by definition of a spectral flat.
6. *Per-term bound.* Summing over the $E$ rails: a term with $i$ errors has price
   $\le 2RE+C_kEg^2/R-iD$. Correct (every passage belongs to exactly one rail, every rail
   passes every cell of its line, so the allowances are counted once).
7. *Summation, `eq:lens-binomial`.* All terms have the same outputs (rail ends at the $2k$
   foci, independent of $\omega$ and of the line chosen), auxiliary sites may differ, and
   the foci set has positive diameter $2R$; so `eq:price-ordinary-sum` applies with
   $\delta=c$:
   $H\le c\log_2\sum_{i\ge1}2^\ell\binom Li2^{(P-iD)/c}
   =P+c\ell+c\log_2((1+2^{-D/c})^L-1)$, $P=2RE+C_kEg^2/R$. Verified.
8. *First assertion.* Count $\le 2^{\ell+L}$, max price $\le P-D$, and
   $c=\delta(\text{foci})\le 2kR$ by `eq:span-price` with the star centred at the origin
   (an auxiliary vertex of the flat, edges of length $R$). Gives
   $2RE-D+C_kEg^2/R+2kR(\ell+g^k)$. Verified.

### Lemma lem:reuse

1. *Pair count.* Copies are identical networks (separate, independently fixed pins), each
   with $b_j$ direction-$j$ pairs, $B=\sum_jb_j$. On each of the $g^{k-1}$ direction-$j$
   lines the $t$-th direction-$j$ pairs of the $g$ copies are chained into one rail, so
   $E=\sum_j b_jg^{k-1}=g^{k-1}B$. Every passage is attached; no "other" passages. Correct.
2. *Target.* At fixed pins each copy is a tensor on catalyst ports only, approximating
   $f_x\cdot I$ with $f_x$ a scalar; the spliced exact construction is
   $(\prod_xf_x)\,I_E$ on the rails. So the lens difference (with $\ell=0$, one wiring)
   is exactly the error of the spliced network against the product target. Correct.
3. *Rescaling.* Given any unit output frame $i:\mathbb R^k\to\mathcal X$ induced by a
   spectral $k$-flat, multiply all prices and distances by $R$ (a spectral space again,
   `prices.tex`). Then $u\mapsto i(u/R)$ is isometric into the rescaled space and its image
   is a spectral $k$-flat there; the copies' gap $D$ holds at its unit frames because
   `eq:catalyst-gap` is required in every spectral space. Foci $\pm Re_j$ go to
   $i(\pm e_j)$. Correct.
4. *Choice of $R$.* Need $C_kEg^2/R\le D/4$ and $2kRg^k\le D/4$ with $R\ge8g$. Take
   $R=\lceil 8g+4C_kEg^2/D\rceil$. Since $Eg^2/D=g^{k+1}B/D\le V^{o(1)}$, $R=V^{o(1)}$;
   then $2kRg^k=V^{o(1)}\le D/4$ for large $V$ as $D=V^{1-o(1)}$. Lens gives error price
   $\le 2RE-D/2$ in the rescaled space; dividing by $R$ gives price $\le 2E-D/(2R)$ against
   $h=2E$ at the prescribed unit frame, i.e. gap $D/(2R)=V^{1-o(1)}$. I filled in this
   explicit $R$; the text only asserts existence. The step "Take $D\le V$" is harmless and
   not needed. $R$ depends only on the envelopes of $E,g,D$, so it is uniform. Correct.
5. Pointwise in all $g^k$ copies' pins: the lens lemma is applied separately for each joint
   pin assignment, the gap envelope does not depend on it. Correct.

### Proof of thm:collapse

1. *Constants.* $a\in(0,1)$ from `prop:oracle-descent`, $r=a/4$, $b=a/2$,
   $L=\lceil A/b\rceil$, $A'=\lceil bL+4\rceil\ge A+4>A$. $h=w-\lceil A'\log_2w\rceil$,
   $N=2^h=V/2^{\lceil A'\log_2 w\rceil}\in(V/(2w^{A'}),V/w^{A'}]$, and $h\sim w$. Verified.
   (The proof works for every integer $A\ge1$; "sufficiently large" is not used.)
2. *Invariant at $i=0$.* $G_0$ = tick, $q_0=1$, size $\le V$, open bits = pins
   $\le V/w^{A'}\le 2V/w^{A'}$, error zero (no catalysts, $X=f$). Correct.
3. *Compilation.* Normalized size $\le Cq_iV/w^{bi}\le V^{1+o(1)}$ and $N=V^{1-o(1)}$, so
   $N\le m\le N^2$ for large $w$ ($J=2$). `prop:oracle-descent` (assumed) gives $d$ with
   $\log_2d=O((\log h)^2)$, so $d=V^{o(1)}$, and an exact network $Z$ for $G_i^{\otimes d}$
   of size $O(d(m/h^a+e\,\mathrm{polylog}\,h))=V^{1+o(1)}$, using $e\le 2q_iV/w^{A'}$.
4. *Number of tag calls.* Size charges every bit wire incident to a call; each call has
   $3Nh$ incidences (Definition `def:tag` with $w=h$: $Nh+N(h+h)$ bits) and a wire gives at
   most two, so $M\le 2\,\mathrm{size}(Z)/(3Nh)=V^{o(1)}$. Correct.
5. *Gap.* First `lem:substitution`: the exact product of $d$ blocks of $q_i$ ticks (gap
   infinite) with each block replaced by $G_i$ (gap $V^{1-o(1)}$, pins fixed throughout):
   gap $\ge V^{1-o(1)}-2kd$. Since prices depend only on the tensor, $Z$ has the same gap.
   Second `lem:substitution` on $Z$ with its $M$ Tag$(h,h)$ calls replaced by the
   `thm:cheaptag` networks (data exposed, gap $\ge 2^h2^{-C'\sqrt h}\ge
   V2^{-C'\sqrt w}/(2w^{A'})=V^{1-o(1)}$): gap $\ge V^{1-o(1)}-2kM=V^{1-o(1)}$. New
   catalyst pairs are kept open as the lemma requires. Correct.
6. *Size per tick.* Replacing a call of $\ge 3Nh/2$ charged wires by a network of size
   $O(Nh^{1+r})$ multiplies the size by $O(h^r)$. Per tick (divide by $dq_i$):
   $O\big(h^r(m/(q_ih^a)+(e/q_i)\,\mathrm{polylog}\,h)\big)$. If $m$ is the normalized size,
   the first part is $O(V/(w^{bi}h^{a-r}))=O(V/w^{bi+a-r})$ using $h\ge w/2$; if $m=N$, it
   is $\le Vh^{r-a}/w^{A'}$, inside the second term. Second term
   $O(V\,\mathrm{polylog}\,w/w^{A'-r})$ using $e/q_i\le 2V/w^{A'}$. Slack:
   $a-r=3a/4>b=a/2$ (margin $w^{a/4}$) and $A'-r\ge bL+4-a/4>bL+3\ge b(i+1)+3$ (margin
   $w^3$ over a polylog). Hence size per tick $\le V/w^{b(i+1)}$ for large $w$. Verified.
7. *Grid reuse.* Open bits of the new network are pins and catalyst ends only (tag data are
   internal), so it is a scalar network at fixed pins. Catalyst pairs $B$ satisfy
   $2B\le\mathrm{size}\le dq_iV=V^{1+o(1)}$ (open catalyst bits count toward size), gap
   $V^{1-o(1)}$, $g=\lceil w^{A'}\rceil=V^{o(1)}$. `lem:reuse` gives gap $V^{1-o(1)}$ and
   $g^{k-1}B$ pairs for $g^kdq_i$ ticks, i.e. open catalyst bits per tick
   $2B/(g\,dq_i)\le(\text{size per tick})/g\le V/g\le V/w^{A'}$. Pins per tick are
   unchanged, $\le V/w^{A'}$; total open bits per tick $\le 2V/w^{A'}$. Splicing joins
   open ends without new edges, so size per tick does not increase, and trivalence is
   kept. $q_{i+1}=g^kdq_i\le V^{o(1)}$. Invariant restored. Verified.
8. *Conclusion.* After $L$ steps size per tick $\le V/w^{bL}\le V/w^A$, so total size
   $\le qV/w^A$ with $q=q_L\le V^{o(1)}$; gap $V^{1-o(1)}$ pointwise. Each of the $L$
   (fixed) steps degrades the envelopes by uniform $V^{o(1)}$ factors (constants of
   `prop:oracle-descent` uniform in $m,G$; `thm:cheaptag` independent of the tick; $R$ in
   `lem:reuse` depends only on envelopes), so the composed envelopes are uniform in the
   tick. Normalization is redone at each step and its constant is absorbed by the slack.
   Verified.

## Inputs used

- `prop:oracle-descent` (exact.tex), with $J=2$; its hypothesis "ports" from `def:ports` /
  `lem:ports` (port-graphs.tex) and ports.tex - assumed.
- `thm:cheaptag` (width.tex), the "In particular" gap form - assumed.
- `def:tag`, `eq:catalyst-gap` (translated and dilated frames, exposed data, pins),
  star bound, `lem:substitution`, bit-network size conventions (catalysts.tex) - assumed.
- prices.tex: subadditivity of prices under contraction, `eq:move`, `eq:span-price`,
  `eq:price-ordinary-sum`, rescaling of spectral spaces - assumed.
- Definition of a spectral flat (intro.tex): binary wires cost Euclidean length.

## Issues

No Gap found. Every step was rechecked; the following are minor or expository.

1. (minor/expository) `lem:lens`: the constant is never written; the proof gives
   $C_k=18(k-1)$. The telescoping "to $2R$ per rail, including the passage allowances" is
   stated without the computation; I did it (step 4 above), and it is exact because the
   passage ends sit at $x\pm e_j$ and the cell spacing is $3$.
2. (minor/expository) `lem:lens`: the grid $\{3,\ldots,3g\}^k$ is not centred at the
   origin, so the two end links are asymmetric ($R+2$ versus $R-3g-1$ longitudinally). The
   bound $a\ge R/2$ at the positive end needs $R\ge 6g+2$, which $R\ge8g$ supplies; the text
   does not say so.
3. (minor/expository) `lem:lens` setup: "Its data are exposed except for pointwise pins"
   could be read as data being outputs. The proof (and the sentence "their endpoints at the
   foci are the only outputs") makes clear that data are only exposed to the local
   contraction at each cell, which is what `eq:catalyst-gap` allows.
4. (minor/expository) `lem:reuse`: existence of $R$ is asserted; an explicit choice is
   $R=\lceil 8g+4C_kEg^2/D\rceil$ (step 4 above). "Take $D\le V$" is not needed.
5. (minor/expository) `lem:reuse`: the passage from unit frames to the dilated lens frame
   relies on the rescaled image $u\mapsto i(u/R)$ being a spectral $k$-flat of the rescaled
   spectral space; this is immediate from the definitions but deserves one sentence.
6. (minor/expository) `thm:collapse`: "sufficiently large fixed integer $A$" is never used;
   the argument works for every $A\ge1$. Harmless (the statement is weaker than proved).
7. (minor/expository) `thm:collapse` proof: the bound "open catalyst bits per tick at most
   $V/g$" uses that open catalyst bits are counted in network size (catalysts.tex), so that
   $2B\le$ size $\le dq_iV$ per step; the text says "pairs before reuse is at most the total
   network size", which is the same fact.

## Verdict

All three results of the unit are correct as stated, given the assumed inputs
(`prop:oracle-descent`, `thm:cheaptag`, `lem:substitution`, `eq:catalyst-gap`, prices.tex).
The constants check: $A'=\lceil bL+4\rceil$, $b=a/2$, $L=\lceil A/b\rceil$, $r=a/4$ give
slack $w^{a/4}$ in the interior term and $w^3$ in the boundary term; $q\le V^{o(1)}$, size
$\le qV/w^A$ and gap $\ge V^{1-o(1)}$ hold uniformly in the tick.

Verdict U9: Correct




