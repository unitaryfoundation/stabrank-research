# Referee report: S42165 unit U6 (exact.tex)

## Source and unit

OpenAI, "Euclidean geometry in the asymptotic spectrum of tensors"
(November 24, 2026), github.com/openai/math at commit
3344da59991ed94f9ba711217b29c1d760badfa6, file `build/exact.tex`, read
verbatim in the browser pane. Unit U6 = the whole of Section
`sec:exact`: Proposition `prop:oracle-descent`, Lemma `lem:sort-lift`
with proof, the sort/lookup cost paragraph, and the proof of the
proposition (stacking, encoding, matching, evaluating). Context read
(not refereed): `compressor.tex` (Theorems `thm:compressor`,
`thm:conversion`, Lemma `lem:descriptors`), `width.tex` (the stable-sort
network via one Tag call, Lemma `lem:tag-amplification`), the bit-network
conventions and Definition `def:tag` in `catalysts.tex`, and the use of
the proposition in `descent.tex` (proof of `thm:collapse`, which applies
it with $J=2$).

## Statements checked

**Proposition `prop:oracle-descent`.** Over a finite field with ports
(Definition `def:ports`) there is $a\in(0,1)$ such that, for fixed
$J\ge2$, all large $h$, $N=2^h$, $N\le m\le N^J$, and every normalized
trivalent network $G$ of size at most $m$ with $e$ open bits, there is
$d$ with $\log_2 d=O((\log h)^2)$ and an exact network for
$G^{\otimes d}$ of size $O(d(m/h^a+e\,\mathrm{polylog}\,h))$, trivalent
except for calls to $\mathrm{Tag}(h,h)$, all incident wires charged,
uniformly in $m$ and $G$.

**Lemma `lem:sort-lift`.** For $b\ge16$ a power of two and $l\ge b$, a
sort of length $l$ is realized by layers of independent sorts of $b$
records, fixed permutations, sentinel insertions and padding deletions,
with at most $Cu^C$ layers and $C(l/b)u^C$ base sorts in total, where
$u=1+\log l/\log b$.

**Cost paragraph.** A stable sort (and a simultaneous table lookup) of
$l\le N^{O(1)}$ records of $O(h)$ bits costs $O((l+N)h)$ with
$\mathrm{Tag}(h,h)$ calls, incident wires charged.

## Step-by-step check

### 1. Lemma `lem:sort-lift` (Leighton columnsort, counted)

- *One level.* $L=kb'$, $k,b'$ powers of two, $k^2\le b'/2$ (so $k\mid b'$).
  Sort $k$ columns of height $b'$; deal each sorted column cyclically into
  the $k$ new columns ($b'/k$ entries from each source to each
  destination, new height $b'$); sort new columns; read row-major. For a
  cut, source $i$ with $c_i$ entries below the cut gives each new column
  $\lfloor c_i/k\rfloor$ or $\lceil c_i/k\rceil$ of them, so the new
  column counts $n_j$ differ pairwise by at most $k$. Rows with index
  below $\min_j n_j$ are all ones, rows at or above $\max_j n_j$ all
  zeros: the unsorted window is at most $k$ rows, i.e. at most
  $k^2\le b'/2$ bits. Checked.
- *Two cleanup passes.* Aligned blocks of length $b'$, then blocks shifted
  by $b'/2$. A window of length at most $b'/2$ either lies in one aligned
  block (fixed by pass 3) or crosses a boundary $tb'$ and then lies in
  $[tb'-b'/2,tb'+b'/2)$, the shifted block centred there. Sorting the
  aligned blocks only permutes positions inside the window range (the
  zeros of a block's window part go to the block end, i.e. stay in the
  window range), so pass 4 completes the sort; a sorted 0/1 string is
  unchanged by pass 4. "Every cut" plus the 0/1 principle (filled in:
  every operation here is a block sort or fixed permutation, both of which
  commute with monotone relabellings, and keys are distinct once the
  original position is appended) gives a full sort. Calls per pass: $k$
  for passes 1 to 3 and $k+1\le 2L/b'$ for pass 4. Checked.
- *Recursion.* $b_{i+1}=2^{\lfloor (5/4)\log b_i\rfloor}$. For
  $x=\log b_i\ge4$: $\lfloor 5x/4\rfloor\ge x+1$, and the ratio
  $\lfloor 5x/4\rfloor/x$ has minimum $8/7$ (at $x=7$; checked $x=4,\dots,16$
  and $\lfloor 5x/4\rfloor\ge(5x-3)/4$ beyond). If $b_i<L'\le b_{i+1}$ and
  $b'=b_i$ then $k=L'/b_i\le 2^{x/4}$ and $k^2\le 2^{x/2}\le 2^{x-1}=b'/2$.
  Child lengths are again some $b_j$, powers of two, down to $b_0=b$.
  Number of levels: $\#\{i:b_i<L\}\le\log_{8/7}(\log(2l)/\log b)+1=O(1+\log u)$.
  Layers multiply by at most 4 per level, padded volume by at most 8 (in
  fact 5), so layers $\le 4^{O(1+\log u)}=O(u^C)$ and base calls
  $\le 8^{O(1+\log u)}L/b=O(u^C l/b)$. Sentinels are flagged and sort last;
  end half-blocks padded by sentinels and deleted afterwards. Checked.

### 2. Sort and lookup cost with $\mathrm{Tag}(h,h)$ gates

- Base sorts have length $b=N$. `width.tex` (paragraph before
  `lem:tag-amplification`) gives a stable sort of $2^h$ records of $v$ bits
  by one $\mathrm{Tag}(h,v)$ call plus $O(2^h(h+v))$: guess an input
  position per output, check the payload permutation with the call, check
  sortedness with position tie-break. The witness is unique. For
  $v=O(h)$, split the payload into $O(1)$ width-$h$ fields with copied
  tags; the product of the $O(1)$ calls is the wide test. So one base sort
  costs $O(Nh)$, incident wires included ($3Nh$ per call). Checked.
- For $N\le l\le N^{O(1)}$ (here $O(1)$ depends on $J$),
  $u\le1+O(1)$, so $O(l/N)$ base sorts and $O(1)$ layers of fixed
  permutations and sentinel handling at $O(h)$ per record: $O(lh)$. For
  $l<N$ pad to $N$. Total $O((l+N)h)$. Checked.
- Lookup: sort queries and dictionary records by (key, dictionary flag
  first), carry the current dictionary value through each group by a
  linear scan ($O(h)$ per record), restore order by a second sort on the
  original index. Every query key is present in a total hardwired table,
  so every valid input has exactly one witness. Checked.

### 3. Stacking the copies

- Bidirected edges with the wire on one arc; a duplicate vertex $v'$ for
  each $v$ with $d_0-\deg v\ge1$ zero-width arcs each way between $v$ and
  $v'$ ($\deg v\le3<4\le d_0$). In- and out-degree $d_0$, $d_0$ a power of
  two, and no loops since $G$ is normalized and $v\ne v'$. Checked.
- Lane space has $b_0s+\log_2R$ coordinates, as required by
  `thm:compressor` ("at least $Tb_0$") with $T=s$. Each of the $LR$ lanes
  carries $G^{\otimes B}$ (widths $B$), so the network is exactly
  $G^{\otimes BLR}=G^{\otimes d}$, exterior indices kept as free indices
  at the leaves. $P_0\le2mLR=O(P)$, $W_0=B$,
  $\mathcal L_0=P_0d_0\sum_e b_e^2=O(P\cdot PB^2)$, so
  $\sqrt{\mathcal L_0}=O(PB)$, and
  $\sum b_e\le2^{-s}O(PB+P)=O(h^{-2a}dm)$ since $PB=dm$. Checked.
- $d=BLR$ with $L\le2^{b_0}h^{2ab_0}$, $R<2h^4$, $B\le h^{1/2}+1$:
  $d=h^{O(1)}$, so $\log_2d=O(\log h)$, stronger than the stated
  $O((\log h)^2)$. $d$ depends only on $h$. Checked.
- *Replication coordinates.* I checked against the proof of
  `lem:compressor-slots`: each shrinking step splits the lane as
  $(U,h,j,g)$ and consumes only $(U,h,j)$; packing, bundle assignment, both
  placements and the padding arcs depend on the remaining lane $g$ only
  through old arc translations; the refresh consumes only a port index.
  If the consumed coordinates are always taken outside the $\log_2R$
  reserved ones, new displacements are sums of old ones, so they vanish on
  the reserved coordinates. After $s$ blocks every final position is
  (host, replica) and every arc joins equal replicas. Checked (the text
  asserts this in one sentence; the appendix supports it).
- One layout bit per shrinking step: $O(s)$ bits. By
  `lem:descriptors`/`lem:compressor-slots`, slot keys and placements are
  independent of widths and terms, so the pattern fixes the unweighted
  topology. Exterior ports per host: at most $C_2^s$ old vertices each,
  each a leaf with $B$ open bits per replica. Checked.

### 4. Encoding the local contractions and choosing $a$

- Operands per (host, replica): $d_0$ slots of length at most
  $C_2^s(B+1)$ plus at most $C_2^s$ exterior ports of width $B$:
  $2^{O(s)}B$. Key: $C_2^s$ occurrences, each with $O(1)$ items of
  $O(\log h)$ bits (term indices from `thm:conversion` have magnitude
  $O(M+1)$ with $M\le C_2^s(B+1)=h^{O(1)}$), plus a label from the finite
  set of trivalent tensors over the fixed field. So
  $2^{O(s)}\mathrm{polylog}\,h$ bits. Checked.
- The constants in $2^{O(s)}$ come from $b_0,C_2,d_0$ of
  `thm:compressor`, which do not depend on $a$, and the polylog exponents
  are absolute. So choosing $a<0.02$ with every $2^{O(s)}\mathrm{polylog}\,h$
  bound at most $h^{0.1}$ is not circular. Then operands
  $\le h^{0.6}$ per (host, replica). Checked.
- Summation over histories: the network sums over a pattern $\sigma$ and
  per-pattern term guesses, checks the selected template (admissibility,
  and that the energy comparisons with the tie rule reproduce $\sigma$),
  and pins the other patterns' guesses to zero. Every admitted term
  sequence determines its layouts, so it is counted exactly once. Filled
  in: the non-selected templates must be disabled by a copied enable bit
  (so that their checks on all-zero guesses do not reject), and the keys
  and names are multiplexed per padded host index. Routine.
- Costs: per pattern $\sum_i P_i=O(P)$ positions over all levels, each
  with polylog work (conversion widths in $\mathrm{poly}\log(2+M)$ bit
  operations); kernel gathering $2^{O(s)}$ per final position; $O(s)$
  energy sums per pattern by balanced addition,
  $O(P\,\mathrm{polylog}\,h+h)$ each. Total
  $P\,2^{O(s)}\mathrm{polylog}\,h\le Ph^{0.1}$. Names: $O(h)$ bits since
  all lists have length $N^{O(J)}$; selection
  $(P/R)2^{O(s)}O(h)$. Checked.

### 5. Matching the wires

- Allocation per host: keys $Rh^{0.1}$ bits, stream identifiers and
  row padding $h^{0.1}$ streams times $O(h)$, so $O(Rh^{0.1}+h^{1.1})$;
  with operands at most $O(Rh^{0.6}+h^{1.1})$.
- Total: $Ph^{0.1}+(P/R)h^{1.1}+$ operands. Operands are twice the final
  internal widths, $O(dm/h^{2a})$, plus $ed$ exterior bits. Since
  $P=dm/B$: $Ph^{0.1}\le dm\,h^{-0.4}\le dm\,h^{-2a}$ ($2a<0.04$), and
  $(P/R)h^{1.1}\le dm\,h^{-3.4}$. So $O(S_*)$ with
  $S_*=d(m/h^{2a}+e)$. Checked.
- Bins of $h^8$ rows ($h^9$ bits): a host needs $O(h^{3.6})$ rows, at most
  half a bin for large $h$; next fit wastes at most half of each bin, so a
  fixed pool of $O(S_*/h+h^8)$ rows suffices for every term, because the
  width bound of `thm:compressor` holds for every term. Checked.
- Scatter by one sort of $O(S_*/h+h^8)$ rows of $O(h)$ bits: by step 2
  this costs $O(S_*+Nh)$, and $S_*\ge dm/h^{2a}\ge h^{4.46}N\ge Nh$
  since $B\ge h^{1/2}$, $R\ge h^4$, $m\ge N$; the length is $N^{O(J)}$.
  Checked.
- Equality: stream rows tagged by (name, ordinal, side), one sort and an
  adjacent-pair scan. Both ends of an arc have the same per-replica widths
  (computed from the same guesses), hence the same concatenation, rows and
  padding. Exterior streams are matched against the $ed$ fixed input bits,
  rounded to whole rows; the padding bits of the input rows are internal
  zeros, not open ports (filled in). Given the pattern, the guesses and the
  open bits, the stream rows are exactly the final arc bits, with zero
  padding forced: a unique witness. Checked.

### 6. Evaluating the vertex factors

- Records (key plus operands of one host and replica) have $O(h^{0.6})$
  bits and pack by next fit into rows of $\lfloor h/2\rfloor$ bits, losing
  at most $O(h^{0.6})$ per row, so $O(h^8)$ rows per bin. Checked.
- Bit RAM per bin: addresses of $O(\log h)$ bits ($h^9$-bit bin). It
  parses controls, checks padding, and transposes the replica-ordered
  streams into per-replica records using one running offset per stream
  (at most $h^{0.1}$ streams per host); headers copied bitwise at $O(h)$ per
  row. Steps: bin capacity times polylog. Trace verification: Batcher's
  bitonic sorting network on time-stamped memory records ($T$ records
  cost $O(T\log^2T)$ comparators of $O(\log h)$ bits) plus local step
  checks; canonical padding and fixed conventions make the trace the
  unique witness, as in `lem:tag-amplification`. The overhead is
  $\mathrm{polylog}\,h$ because $T=h^{O(1)}$. No Tag gates are needed here.
  Checked.
- Hardwired table: keys are rows of $\lfloor h/2\rfloor$ bits, so
  $2^{\lfloor h/2\rfloor}\le\sqrt N$ entries. The value of a row is the
  product of the local contractions of its records, each a well-defined
  element of the fixed finite field: the kernel sums its hidden indices
  over finitely many values, and its map entries are monomials in the
  parameters $\kappa$, which take values in $\mathbb F$
  (`thm:conversion`). Empty rows have value one, blank keys unit factors.
  The output has constant size and feeds one unary scalar tensor per
  request. The lookup sort has length $O(S_*/h+h^8+\sqrt N)$, cost
  $O(S_*)$. Non-uniform hardwiring is allowed by the bit-network
  conventions of `catalysts.tex`. Checked.

### 7. Exactness and the final size

For fixed open bits, the network sums over the pattern, the term guesses,
the stream rows and the unique deterministic witnesses (sort permutations,
RAM traces). The surviving assignments are in bijection with (admitted term
sequence, final arc bits), and the weight is
$\prod_{\text{hosts, replicas}}K_v$. By the iterated identity
\eqref{eq:kernel} of `thm:compressor` (exact over the field, since the
parameter equations are solvable in $\mathbb F$) this sum is the wire
network on $LR$ lanes, i.e. $G^{\otimes d}$. Size:
$O(S_*\,\mathrm{polylog}\,h)$, and
$d\,m\,h^{-2a}\,\mathrm{polylog}\,h=O(dm/h^{a})$, giving
$O(d(m/h^a+e\,\mathrm{polylog}\,h))$. All gates are trivalent except the
$\mathrm{Tag}(h,h)$ calls inside the $O(1)$ sorts of steps 2, 5 and 6.
Constants depend only on $J$, the field and the compressor data:
uniform in $m$ and $G$. Checked. This matches the use in `descent.tex`
($J=2$, $m=\max(\text{size},N)$).

## Inputs used

- Assumed (refereed separately): `thm:compressor` (exact expansion, the
  width bound, the field-length bound $C_2^T(W_0+1)$, the occurrence bound
  $C_2^T$), `thm:conversion` (index sizes, polylog computability, values in
  the field), `lem:descriptors` (width-independent topology),
  `lem:compressor-slots` (read for the lane split $(U,h,j,g)$ and
  translation invariance), `def:ports`/`lem:ports` (hypothesis of the
  compressor), `def:tag` and the bit-network conventions, the stable-sort
  network and the Batcher memory check in `width.tex`.
- Classical: Leighton's columnsort (re-proved in the lemma, checked); the
  0/1 principle for oblivious sorting procedures; Batcher's bitonic sorting
  network.

## Issues

1. (minor/expository) The statement asks for $\log_2d=O((\log h)^2)$;
   the proof gives $d=BLR=h^{O(1)}$, so $\log_2d=O(\log h)$. Stronger,
   consistent with `descent.tex`.
2. (minor/expository) The zero displacement of the $\log_2R$ reserved
   coordinates through all $s$ blocks is stated in one sentence. It
   requires taking the consumed coordinates outside the reserved ones at
   every step; the proof of `lem:compressor-slots` (lane split
   $(U,h,j,g)$, dependence on $g$ only through translations) supports
   this.
3. (minor/expository) Disabling the non-selected pattern templates
   (whose guesses are pinned to zero) needs an enable bit so their checks
   do not reject. Not said; routine.
4. (minor/expository) The input rows for exterior streams are "rounded
   to whole rows"; the padding bits must be internal pinned zeros, not new
   open ports. Not said; routine.
5. (minor/expository) The lemma's argument that "every cut" sorted
   implies a full sort is the 0/1 principle, not named; it applies because
   block sorts and fixed permutations commute with monotone maps and keys
   are made distinct by the appended position.
6. (minor/expository) The cost paragraph says the stable sort uses
   $\mathrm{Tag}(h,h)$ "(Section `sec:width`)"; the precise source is the
   one-call stable-sort network stated just before
   `lem:tag-amplification`, plus field splitting with shared tags.

No Gap found. The proof is compressed throughout, but each step either
checks as written or is a routine fill-in of the kinds listed above.

## Verdict

Verdict U6: Correct
