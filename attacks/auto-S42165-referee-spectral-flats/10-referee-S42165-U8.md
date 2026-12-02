# Referee report S42165 unit U8 (width.tex + compaction.tex)

## Source and unit

OpenAI, "Euclidean geometry in the asymptotic spectrum of tensors" (2026-11-24),
github.com/openai/math at commit 3344da59991ed94f9ba711217b29c1d760badfa6,
`build/width.tex` (Section `sec:width`) and `build/compaction.tex` (input there).
Read verbatim in the browser pane. Definitions read from `catalysts.tex`
(Definition `def:tag`, `eq:catalyst-gap`, Lemma `lem:substitution`, pin/star bound),
`protocol.tex` (Definition `def:protocol`, Theorem `thm:protocol`) and
`prices.tex` (`eq:price-ordinary-sum`, scale $\delta(S)$).
Serves ledger card S42165 (preprint Theorem 1.2 `thm:flats`). Unit U8.

## Statements checked

- Theorem `thm:cheaptag`: under the conclusion of `thm:protocol`, for each $r>0$
  there is $C$ such that for large $h$, $\mathrm{Tag}(h,h)$ has a trivalent
  approximation of size $O(2^h h^{1+r})$ and gap $\ge 2^h 2^{-C(\log 2h)^2}$
  (hence $\ge 2^h 2^{-C'\sqrt h}$).
- Lemma `lem:slack-compaction`: for $m\le CK$ slots and $K$ targets a bounded-degree
  bipartite graph in which every set of $\le K/2$ active slots has an injective
  assignment to neighbours, computable in $O_C(K)$ word operations.
- Lemma `lem:tag-amplification`: if $X$ approximates $f=\mathrm{Tag}(h,w)$ ($w\ge h$)
  with size $S$, gap $D\ge 4k(\log h+3)$, then for $\log s\le h^{C'}$ and large $h$,
  $f^{\otimes s}$ has an approximation of size $\le C_{\rm amp}sS$ and gap $\ge sD/(2h)$.
- Width profile $r(a)$, $r_*=r(1)$, $r_\infty=\inf_a r(a)$; $0\le r(a)\le 1$ and
  $0\le r(a)-r(a')\le a'-a$ for $a'\ge a$.
- Proposition `prop:tag-width-packing`: $r_*\le 1-1/a+\max\{r(a)/a,r_\infty\}$ for $a>1$.
- Pruning identity and `eq:tag-positive-budget`: $\sum_{t>0}(\lambda y+t^p)\le 11n$
  in every surviving term; surviving contraction has exposed gap $\Omega(nw)$.
- Lemma `lem:tag-shorter` (single type $T=2^{-W}$, $Y=T^p$, weighted slot bound
  $\sum S_{T,Y}T^vY^{1-b}\le\epsilon n$, control calls, $O(nw\,\mathrm{polylog}\,h)$ rest).
- Induction `eq:tag-uniform-width` and the proof that $r_*=0$.

## Step-by-step check

### 1. Compaction lemma (compaction.tex)

- Bounded $K$: complete bipartite graph. Fine.
- First graph: each slot gets $d$ choices among the $K-R\ge 3K/4$ non-reserve targets.
  For fixed sets $A$ ($|A|=\lceil\Delta K\rceil$ slots) and $B$ ($|B|=\lceil K/5\rceil$
  targets), one choice misses $B$ with probability $\le 1-|B|/(K-R)\le 4/5$; so
  $\Pr\le(4/5)^{d\lceil\Delta K\rceil}$; at most $2^{m+K}\le 2^{(C+1)K}$ pairs. Union bound
  works once $d\Delta\log(5/4)>C+1$. Checked.
- Greedy: active $\le K/2$, so at least $K-R-K/2\ge K/4\ge\lceil K/5\rceil$ (for $K\ge 20$)
  non-reserve targets stay free at the end. Targets are only ever taken, so an
  unmatched slot (all neighbours busy at its turn) has no neighbour in that final
  free set; hence fewer than $\lceil\Delta K\rceil$ slots remain unmatched. Checked.
- Reserve graph, 8 choices: $\binom{m}{l}\binom{R}{4l}(4l/R)^{8l}
  \le[(eCK/l)\,e^4(4l/R)^4]^l=(C_1(l/K)^3)^l$ with $R\approx K/4$; exponent $8-4-1=3$
  correct. Requires $4l\le R$, ensured by $4\Delta K\le R$. Sum over $l\le\sqrt K$ is
  $O(K^{-3/2})$, over $\sqrt K<l\le\Delta K$ is $\le K2^{-\sqrt K}$. Checked.
- Degree bounding by random permutations in blocks of size $|$target set$|$: for slots
  of one block in one layer, $\Pr[\text{all }l\text{ land in }B]=(|B|)_l/(N)_l\le(|B|/N)^l$,
  independence across blocks and layers; so both union bounds survive. Target degree
  $\le$ (number of blocks) $\times$ (layers) $=O_C(1)$. Checked.
- Peeling: $|U|=l\le\Delta K$ unmatched slots have $>4l$ reserve neighbours and $8l$
  incidences, so some neighbour carries exactly one incidence (else $\ge 2(4l+1)>8l$).
  Assigning it and deleting the slot leaves that target with degree $0$, so later
  assignments are distinct; subsets of $U$ still satisfy expansion. Reserve and
  non-reserve targets are disjoint, so the whole assignment is injective. The queue
  implementation is linear. Checked.
- Verdict on the lemma: correct.

### 2. Exact tagged test and stable sort via one Tag call

- AKS: $O(nh)$ comparators, each $O(h+w)$ bits, total $O(nwh)$ for $w\ge h$; sorting
  the record list by tag, then comparing sorted tags to $0,\dots,n-1$ and payloads to
  $(p_a)$ is a deterministic verification with unique witness, hence the exact
  indicator over every field (catalysts.tex, bit networks). Checked.
- Stable sort with one $\mathrm{Tag}(d,v)$: guessed input positions are the tags; Tag
  enforces the permutation and payload copy; the scan enforces nondecreasing keys and
  increasing input position at ties. At equal records the tie rule fixes the witness,
  so it is unique. Extra size $O(2^d(d+v))$. Checked.

### 3. Amplification lemma

- Set $F_0=f\otimes I$, $E=F_0-X$; $F_0^{\otimes s}=\sum_J X^{\otimes J^c}\otimes E^{\otimes J}$;
  retain $|J|\le p=\lfloor s/h\rfloor$. Error $=\sum_{|J|>p}(\cdots)$. Correct.
- On the frame $\{0,\pm e_j\}$ of any spectral $k$-flat, $H=c\log\varphi$ with
  $c=\delta(S)\in(0,2k]$ (star bound; $c\ge\mathrm{diam}=2$). $\varphi(f)=1$ since all
  data ports sit at the origin; $\varphi(E)/\varphi(I)\le 2^{-D/c}=z$ by `eq:catalyst-gap`;
  $\varphi(X)\le\varphi(F_0)+\varphi(E)$ because an ordinary sum is a restriction of a
  direct sum and scalars do not change prices. Values $\le 1,z,1+z$. Checked.
- $D\ge 4k(\log h+3)$ and $c\le 2k$ give $D/c\ge 2\log h+6$, so $z\le 1/(64h^2)\le 1/h$.
- Weighting: for $j\ge p+1$, $z^j=(hz)^{p+1}h^{-j}(hz)^{j-p-1}\le(hz)^{p+1}h^{-j}$; summing
  $\binom sj z^j(1+z)^{s-j}$ over $j>p$ gives $\le(hz)^{p+1}(1+z+1/h)^s$. Checked.
- Price: $c(p+1)(\log h-D/c)\le(s/h)(c\log h-D)$ (the bracket is $\le 0$ and
  $p+1>s/h$); $\log(1+z+1/h)\le(2/h)\log e<3/h$. Total discount
  $\ge(s/h)(D-c(\log h+3))\ge(s/h)(D-D/2)=sD/(2h)$. Checked. Through price of the
  amplified tensor is $s\,h_X$, so this is the required gap.
- Network: strings in $\{X,F_0,-X\}^s$ with $\le p$ non-$X$ entries biject with the
  summands after expanding $E=F_0-X$. Switched-off modules (enable bit copied into
  every table, equality vertices on bare wires so no closed wire contributes $2$)
  give factor $1$; $F_0$ positions bypass catalysts and route data to exact modules.
- Halving: if $L>4p$ then $\lceil L/2\rceil>2p$, so the compaction lemma applies with
  $C=2$ and $\le p\le K/2$ active. Final list $\le 4p$, exact modules cost
  $O(p\,nwh)=O(snw)$ since $p\le s/h$. Routing $O(s)$ list positions times $O(nw)$ bits.
- Control: $O(s)$ word operations on $O(\log 2s)$-bit words, verified by a Batcher sort
  of the memory trace (standard offline memory checking): $O(s\,\mathrm{polylog}(2s))$,
  and $\mathrm{polylog}(2s)\le(h^{C'}+1)^{O(1)}\le 2^h\le nw$ for large $h$. Unique
  witness by the fixed conventions. $S\ge nw$ (open data ports), so total $O(sS)$
  with an absolute constant. Checked.

### 4. Width profile and monotonicity

- $r(a)\ge 0$ (port count $\ge nw$), $r(a)\le 1$ (exact network $O(nwh)$, infinite gap).
- $r(a)\le r(a')+(a'-a)$: pinning padding bits is a restriction, so the error price
  does not increase; size $O(nw'h^{r})=O(nwh^{a'-a+r})$.
- $r(a')\le r(a)$: slices with copied tags; the product of the slice tests is $1$ iff
  the common tags form a permutation and every slice matches, which is exactly the
  wide test. Tag copies $O(nh)$ per slice, $\mathrm{poly}(h)$ slices.
  `lem:substitution` (exact outer contraction, infinite $D$) loses $2k\cdot\mathrm{poly}(h)$,
  negligible against $n2^{-CL(h)^2}=2^{h-C\log^2(2h)}$. Checked. Constant factors in
  the width follow the same way.

### 5. Proposition `prop:tag-width-packing`

- Reduction: stably radix-sort the $2n$ records (key, type flag, payload); each key
  $0,\dots,n-1$ carries exactly one source, so the final scan (one source and one
  target with equal payload per key) holds iff the tags form a permutation with
  matching payloads. Checked.
- Digit $k_0=\lfloor h^{1/a}\rfloor$, $O(h^{1-1/a})$ passes. Per block of $2^{2k_0}$ slots:
  stable block sort, rounding/alignment adds $O((2^{k_0}+1)P)$ slots, an alignment
  transport (Tag with destination tags), a pack sort of $\Theta(n/P)$ packs by key with
  empty packs last. Packs from one block and digit keep original order, block order
  is kept by the stable pack sort, so the pass is a stable sort on the digit. Checked.
- Length growth: factor $(1+O(2^{-k_0}P))^{O(h)}=1+o(1)$ because $2^{k_0}$ is
  superpolynomial in $h$; additive $O(h(2^{2k_0}+2^{k_0}P))=o(n)$ as $k_0=o(h)$.
  Lengths are data-independent (worst-case reservation). Checked.
- Cost: block calls at address $l=2k_0+O(1)$, width $\Theta(h)=\Theta(l^a)$; at
  $r(a)+e$ the cost is $(n/2^l)\cdot 2^l\,h\,l^{r(a)+e}=O(nh\,h^{(r(a)+e)/a})$ per
  collection (times $C_{\rm amp}$). Pack sort at address $h-O(\log h)$, width $\Theta(h^B)$:
  $O((n/P)\,hP\,h^{r(B)+e})=O(nh\,h^{r(B)+e})$. Scans $O(nh)$ per pass. Multiply by
  $h^{1-1/a}$ passes; $\inf_{B>1}r(B)=r_\infty$ since $r$ is nonincreasing. Checked.
- Gap: amplification needs $D=2^l2^{-CL(l)^2}\ge 4k(\log l+3)$ (true for large $l$) and
  $\log s\le h\le l^{a+1}$; it gives $\Omega(n2^{-CL(l)^2}/l)\ge n2^{-C_1L(h)^2}$ since
  $l\le h$ gives $L(l)\le L(h)$ and the factor $1/l\ge 1/h$ is absorbed by
  enlarging $C_1$. Pack sort: $2^{h-O(\log h)}2^{-CL^2}$, poly factor absorbed into
  $C_1$. $O(h)$ substituted gates, loss $2k\,O(h)$. Checked.

### 6. Pruning and `eq:tag-positive-budget`

- $\sum_\pi\delta_\pi\otimes M_\pi\otimes I=\mathrm{Tag}(h,w)\otimes I$: each valid tag
  assignment contributes its own matching; invalid tags are rejected. Correct.
- Discarded term (cross-layer $\sum\lambda y<2MN_c/w-n$), placed at layer$/M$ in the unit
  frame of any spectral $k$-flat: local tensors and same-layer links have all indices
  at one point, price $0$; a cross-layer link of $yw$ bits has price
  $yw\cdot\mathrm{dist}/M\le yw\lambda/M$ because $\lambda\ge$ layer distance
  (`def:protocol` item 3). So price $<2N_c-nw/M$; through price $2N_c$. Checked.
- Number of terms $\le n!\cdot 2^{O(nh\,\mathrm{polylog}\,h)}$; `eq:price-ordinary-sum`
  with $\delta(S)\le 2k$ adds $O_k(nh\,\mathrm{polylog}\,h)=o(nw)$ as $w\ge h^{1+\kappa}$.
  Exposed gap $nw/M-o(nw)=\Omega(nw)$. Checked.
- Budget: cross-layer links have scale $0$, so $t^p=0$ on them; subtracting
  $\sum_{\rm cross}\lambda y\ge 2MN_c/w-n$ from `eq:protocol-budget` leaves $\le 11n$ for
  all other links, in particular for $t>0$. Checked.
- Per-slot allowance: with $a_c=\log_{Th}(Yw)$, $a_c-a=(\log Y-a\log T)/(\log h+\log T)$
  and a first-order expansion gives $\log$ ratio $=v\log T+(1-b)\log Y+o(1)$ with
  $v=u(a)+ab$. Checked. With $Y=T^p$ and $n/Y$ slots: $T^{v-pb}$, and
  $v-b=u(a)+(a-1)b>0$ because $u>0$. Checked.

### 7. Lemma `lem:tag-shorter`

- $p$ rational close to $1$ with $\min_{[1+\kappa,A]}(v-pb)>0$; then $W$ large for
  `thm:protocol` and for $154\,T^{v-pb}\le\epsilon$. Order of choices is consistent.
- Chunks: by $\lambda=1$ at positive scale, $\sum y\le 11n$ and $\#\mathrm{links}\le 11nT^{-p}$;
  chunks $\le\sum(y/Y+1)\le 22nT^{-p}=c_*n$. Checked; $7c_*T^vY^{1-b}=154T^{v-pb}$.
- Batches: per nonempty supergroup with $t_g$ transports, $\lceil 2t_g/K\rceil$ batches use
  $\le 2t_g+K$ positions; total $\le 2c_*n+K\cdot O(n/H_0+1)\le 3c_*n$ for $K/H_0$ a small
  enough fixed fraction (constant depends on $W$ only) and $K=o(n)$. Checked.
- Compaction twice: (i) supergroup slots ($m=H_0=O(K)$) to two $K$-slot lists, at most
  $K/2$ active on each side; (ii) candidate batches ($O(n/H_0+1)$) to
  $\lceil 6c_*n/K\rceil$ modules, at most $3c_*n/K$ nonempty, i.e. at most half. Both within
  the lemma's hypotheses. Installed slots $K\lceil 6c_*n/K\rceil\in[6c_*n,7c_*n]$. Checked.
- Each module's Tag has tags equal to the actual chunk matching plus vacant-to-vacant
  in increasing order with zero payloads, so each link is enforced once with a
  unique witness; idle modules use the identity. Checked.
- Remaining costs: switches $O(n\,Yw)$ plus $O(n)$ whole-batch incidences of $O(KYw)$ bits
  over $O(n/K)$ candidates, shifts $O(w\log w)$ per site, site networks $O(w\,\mathrm{polylog}\,h)$,
  RAM steps $O(h\,\mathrm{polylog}\,h)$ each: all $O(nw\,\mathrm{polylog}\,h)$. Control by
  guessed RAM history verified by a bounded number of stable sorts of
  $O(n\,\mathrm{polylog}\,h)$ records of $O(h)$ bits, sliced to width $=$ address. Checked.

### 8. Closing induction `eq:tag-uniform-width`

- Narrow range $h\le w\le h^{1+\kappa}$: $\lceil w/h\rceil\le 2w/h$ slices at the $r'$ estimate
  cost $O(nwh^{r'})\le nwh^{u(a)}$ for large $h$, because $\min_{[1,1+\kappa]}(u-r')>0$;
  gap $n2^{-CL^2}-2k(h^\kappa+1)\ge D_h$ as $C_{\rm gap}>C$. Thresholds independent of
  $D_{\rm cost}$. Checked.
- Wide range, control calls: address $h''=h+O(\log h)$, gap
  $2^{h''}2^{-CL(h'')^2}=\omega(D_h)$ since $L(h'')=L(h)+o(1)$ and
  $(C_{\rm gap}-C)L(h)^2\to\infty$. Cost $O(nh^{1+r'}\mathrm{polylog}\,h)$. Checked.
- Shorter calls: $w'=\lceil T^pw\rceil\gg h'\approx Th$ since $w\ge h^{1+\kappa}$. If
  $w'>(h')^A$ (possible when $p<A$), $\lceil w'/\lfloor (h')^A\rfloor\rceil=O(T^{p-A})$ slices,
  each of width in $[(h')^A/2,(h')^A]$, exponent $A-O(1/\log h')$, inside the constant
  region because $A$ is interior. Induction applies at $h'<h$. Checked.
- Gap of a batch: $s=S_{T,Y}/2^{h'}$, $\log s\le h+O(1)\le(h')^2$; $D_{h'}$ beats
  $4k(\log h'+3)$ for large $h$ (choose $h_0\ge h_{\rm amp}/T$). Amplified gap
  $S_{T,Y}2^{-C_{\rm gap}L(h')^2}/(2h')=\Omega(n2^{-C_{\rm gap}L(h')^2}/h')$. With
  $L(h)-L(h')=\log(h/h')\ge 1-o(1)$ (as $T\le 1/2$) and $L(h)+L(h')\ge(2-o(1))\log h$,
  $L(h)^2-L(h')^2\ge(2-o(1))\log h$, so the ratio to $D_h$ is
  $\ge h^{(2-o(1))C_{\rm gap}}/O(h)\to\infty$. Indeed $C_{\rm gap}>1/2$ would suffice;
  $C_{\rm gap}>3$ is ample. Checked.
- Substitution: outer exact contraction (pruned) has gap $\Omega(nw)$; bounded number
  of substituted product gates (types $\times$ slices $+$ control calls), loss $O(k)$;
  resulting gap $\ge\min(\Omega(nw),\omega(D_h))-O(k)\ge D_h$. Each amplified batch is a
  single occurrence of $f^{\otimes s}$, as `lem:substitution` permits. Checked.
- Size: $C_{\rm amp}s\cdot D_{\rm cost}2^{h'}w'(h')^{u(a')}=C_{\rm amp}D_{\rm cost}S_{T,Y}w'(h')^{u(a')}$,
  ratio to the parent allowance $(S_{T,Y}/n)(1+o(1))C_{\rm amp}T^vY^{1-b}$; summed,
  $\le(1+o(1))C_{\rm amp}\epsilon<1/2$. Taylor: $u$ smooth and eventually constant, so
  $u''$ is bounded and $(a'-a)^2\log h=O(1/\log h)$; also $\log h'=\log h+\log T+o(1)$
  because $h'=Th+o(h)$. Split case: constant exponent, slice widths sum to $w'$.
  The paper writes the denominator as $\log h$ instead of $\log h'$; the difference
  is $O(1/\log^2 h)$ and harmless. Checked.
- Rest: $nw\,\mathrm{polylog}\,h=o(nwh^{u(a)})$ since $\min u>0$;
  $nh^{1+r'}\mathrm{polylog}\,h=o(nh^{a+u(a)})$ since $a+u(a)$ is increasing
  ($1+u'=1-b>0$) and so $\ge 1+u(1)>1+r'$. These thresholds do not involve
  $D_{\rm cost}$; finitely many small formats are covered by exact networks (infinite
  gap) after enlarging $D_{\rm cost}$. Checked.
- Conclusion $r(a)\le u(a)$: for fixed $a$ take $A>a$ interior to the plateau;
  $u(\log_h\lceil h^a\rceil)\le u(a)$ as $u$ is nonincreasing. Checked.

### 9. Proof that $r_*=0$

Suppose $r_*>0$. Take $1-r_*<b_0<1$, small $t>0$, $0<e_0<(r_*+b_0-1)t$, and
$u(a)=r_*+e_0-b_0(a-1)$ on $[1,1+t]$, continued smoothly with $0\le -u'<1$ down to
the plateau $r_*/3$ (possible: keep slope $-b_0$ a little past $1+t$, then bend
smoothly to slope $0$; $u>0$ throughout; for small $t$ the value
$r_*+e_0-b_0t>r_*/3$). Then $u(1)>r_*$, so section 8 gives $r(1+t)\le u(1+t)$ and
$r_\infty\le r_*/3$. In `prop:tag-width-packing` with $a=1+t$:

- $\frac{t}{1+t}+\frac{u(1+t)}{1+t}=\frac{t+r_*+e_0-b_0t}{1+t}<r_*$
  iff $e_0<(r_*+b_0-1)t$. True by choice.
- $\frac{t}{1+t}+\frac{r_*}{3}<r_*$ for $t<2r_*/3$ (roughly). True for small $t$.

Hence $r_*<r_*$, a contradiction, so $r_*=0$. There is no circularity: the
induction uses only $r'>r_*$ from the definition of $r_*$ and an arbitrary
admissible $u$. With $r_*=0$, the definition of $r(1)$ gives, for each $r>0$, size
$O(2^hh\cdot h^r)$ and gap $2^h2^{-C(\log 2h)^2}$, which is $\ge 2^h2^{-C'\sqrt h}$ for large
$h$ since $(\log 2h)^2=o(\sqrt h)$. Checked.

## Inputs used

- Assumed as stated: prices.tex (spectral points, $\delta(S)$, `eq:price-ordinary-sum`,
  scalar invariance, restriction monotonicity); catalysts.tex (`def:tag`,
  `eq:catalyst-gap`, star bound $c\le 2k$, `lem:substitution`); protocol.tex
  (`def:protocol`, `thm:protocol`).
- Classical: AKS sorting network; Batcher sorting network; offline memory checking
  by sorting a RAM trace (TinyRAM-style), a standard deterministic verification;
  probabilistic method / union bounds for the compaction graphs (self-contained).

## Issues

1. minor/expository: in the closing induction the formula for $\log_{h'}w'-a$ is written
   with denominator $\log h$; the exact denominator is $\log h'$. The difference is
   $O(1/\log^2h)$ and does not affect the $(1+o(1))T^vY^{1-b}$ ratio.
2. minor/expository: the alignment transport in `prop:tag-width-packing` is described
   tersely (which side carries tags, how padding sources are distinguished from the
   power-of-two extra slots). A consistent convention exists: sources carry
   destination tags, the $2^l-2^{2k_0}$ padding sources fill the unassigned destinations
   in increasing order, enforced via their carried positions; witnesses are unique.
   Filled in routinely.
3. minor/expository: in the compaction lemma, "at least $K/5$ targets remain free" needs
   $K\ge 20$ (covered by "bounded $K$"); the $4l\le R$ requirement for the binomial bound
   is stated.
4. minor/expository: in the amplification lemma, $z\le 1/h$ is far from tight
   ($z\le 1/(64h^2)$); only $z\le 1/h$ is used. Fine.
5. minor/expository: the gap estimate in the induction needs only $C_{\rm gap}>1/2$ for the
   shorter calls; $C_{\rm gap}>3$ is stronger than necessary, no harm.

No Gap found. Every inequality, the probabilistic compaction construction, the
gap accounting through `lem:substitution` (polynomially many gates in the profile and
packing arguments, boundedly many in the induction), and the exponent argument
forcing $r_*=0$ check out.

## Verdict

Verdict U8: Correct
