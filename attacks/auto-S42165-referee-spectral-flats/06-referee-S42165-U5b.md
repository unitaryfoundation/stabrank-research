# Referee report S42165, unit U5b (compressor.tex: iterated compression, local contraction records)

## Source and unit

OpenAI, "Euclidean geometry in the asymptotic spectrum of tensors" (November 24, 2026),
github.com/openai/math at commit 3344da59991ed94f9ba711217b29c1d760badfa6,
`build/compressor.tex` (read verbatim in the browser pane; `build/compressor-appendix.tex`
read only for the statement of Lemma `lem:compressor-slots`).

Unit U5b of the proof of preprint Theorem 1.2 (`thm:flats`, ledger card S42165):
Section `sec:compressor`, namely the statement of Theorem `thm:compressor` (Iterated
compression) with the local identity form `eq:kernel` and the bound `eq:compress-bound`,
its proof in subsection "Iteration", and subsection "Computing the local contraction
records" (`app:descriptors`): Lemma `lem:descriptors` and its proof.

Assumed without checking (refereed separately): Theorem `thm:conversion`, Lemma `lem:motif`,
Lemma `lem:compressor-slots`, the estimates `eq:compress-shrink` and `eq:compress-refresh`
as stated, Definition `def:ports`, Proposition `lem:ports`, prices.tex, catalysts.tex.

## Statements checked

**Local identity form (`eq:kernel`).** A substep writes the product of wire equalities as
$W((a_u)_u)=\sum_\iota\sum_z\prod_v K_{v,\iota}\big((a_u)_{\pi_\iota(u)=v},z|_v\big)$, where
$\iota$ is a list of admitted motif terms, $\pi_\iota$ places whole old positions at new
ones, and $z$ assigns one string to each new actual arc, used at both ends.

**Theorem `thm:compressor`.** Given ports over $\mathbb F$ (Definition `def:ports`) and the
port family of Section `sec:ports`, there are fixed $d_0$ (a power of two), $b_0\ge1$,
$C_2\ge2$ and finitely many motif templates such that every network with $P_0$ positions of
degree $d_0$, maximum width $W_0$ and at least $Tb_0$ lane coordinates ($T\ge1$) has an
exact expansion by $T$ blocks of identities of the form `eq:kernel`, ending at degree $d_0$,
with one finite system of parameter equations (solvable in $\mathbb F$) for all networks
and all $T$, and for every sequence of admitted terms
$$\sum_{e\ \mathrm{final}}b_e\le\sqrt{\mathcal L_T}\le 2^{-T}\big(\sqrt{\mathcal L_0}+O(P_0)\big).$$
Moreover all intermediate wire and kernel fields have length at most $C_2^T(W_0+1)$; the
recursive expansion of each final vertex tensor uses at most $C_2^T$ occurrences of vertices,
map entries and fields; and a nonzero map entry is a monomial of parameter degree at most
$C_2^T(W_0+1)$.

**Lemma `lem:descriptors`.** If $n\ge P=P_0$, $W_0\le n^{O(1)}$, $T=O(\log n)$, there is a
nondeterministic RAM procedure with $O(\log n)$-bit words, whose successful paths are in
bijection with the sequences of admissible term indices, constructing at every level the
slot records (widths, endpoint slots, lane displacements) and the per-position records
(old preimages, local maps with term data, slices, ties, summed fields), boundedly many per
position, in $O(P\,\mathrm{polylog}\,n)$ steps with an absolute polylog exponent.

**Estimates used as inputs (as stated in compressor.tex).**
Shrink: $\mathcal L_{\mathrm{new}}\le\rho\mathcal L+O_{d,d'}(P^2)$ with
$\rho=H'/(2(1-\delta_0))<1$, for every sufficiently large power-of-two output degree $d'$.
Refresh: $\mathcal L_{\mathrm{new}}\le C_*\mathcal L+O_D(P^2)$ with $C_*=d_0+2H'$
independent of $D$, $H'=2\gamma_Hd_0/d_H+1$. Lemma `lem:compressor-slots`: a shrink at
degree $d$ maps $P$ positions to $P/K$, $K=2^{2d+1}d$, consuming a number of lane
coordinates depending only on $d$.

## Step-by-step check

### Theorem thm:compressor: statement

The statement is well posed. The energy $\mathcal L=\sum_e b_e^2/p$ is taken with uniform
mass $p=1/(Pd)$ over the $Pd$ actual arcs (zero-width padding arcs included), so
$\sum_e p=1$ and Cauchy--Schwarz gives $\sum_e b_e\le(\sum_e p)^{1/2}(\sum_e b_e^2/p)^{1/2}
=\sqrt{\mathcal L}$. This is the first inequality of `eq:compress-bound`, applied at the
final level (degree $d_0$, $P_T$ positions). Checked.

Iterating `eq:kernel` is legitimate. Each substep rewrites the wire product as a sum, over
$\iota$ and the new arc strings $z$, of products of new vertex factors, and every whole old
vertex factor goes to one new position $\pi_\iota(u)$. So for fixed $\iota$ the summand is
again a wire network (new topology and widths depending on $\iota$) with vertex factors, and
the next substep applies to it. The text states this ("after multiplying by arbitrary old
vertex factors and summing the $a_u$ ..."). Checked.

### Iteration: recursion and unrolling

*Choice of constants.* $\rho$ (from $H'<2$ and $\delta_0$) is fixed before any degree.
$d_0\ge\max\{4,d_H+1\}$ is fixed next, which fixes $C_*=d_0+2H'_{\mathrm{ref}}$ with
$H'_{\mathrm{ref}}=2\gamma_Hd_0/d_H+1$; neither depends on the intermediate degrees or on
$D$. Then $s_0$ with $C_*\rho^{s_0}\le1/4$ exists since $\rho<1$. Then the output degrees
$d_1,\dots,d_{s_0}$ are chosen in succession, each a sufficiently large power of two for the
shrink step at the previous degree, the last one $d_{s_0}=D$ an order of the port family.
This is possible because the port family has arbitrarily large power-of-two orders (stated
in the theorem's hypothesis) and the shrink step accepts every sufficiently large power of
two. The order of quantifiers is consistent. Checked.

*Lane coordinates.* Each shrink at degree $d_j$ consumes a number of lane coordinates
depending only on $d_j$ (Lemma `lem:compressor-slots`), and the refresh consumes
$\log_2 D$. So a block consumes a fixed $b_0$, and $Tb_0$ lane coordinates suffice for $T$
blocks. Since positions are pairs (base vertex, lane), each shrink divides $P$ exactly by its
$K_j=2^{2d_j+1}d_j$ (the pairs $(U,h)$ are packed), and the refresh keeps $P$. Hence
$P_i=P_0/\kappa_0^i$ exactly, with $\kappa_0=\prod_jK_j$. Here $\kappa_0\ge K_0\ge2^9\cdot4$,
so certainly $\kappa_0>2$. Checked.

*One block.* I checked in the shrink text (subsection `subsec:shrink`) that the $P$ in
$O_{d,d'}(P^2)$ is the pre-step position count: the rounding cost is $P'd$ bundles times
$Q/(4rp)$ with $p=1/(Pd)$ the old mass, i.e. $O_d(P^2)$, and the conversion overhead is
$O_d(P)$ motifs times $O(1/p)$. In block $i$ every substep starts with at most $P_i$
positions. Writing $c_j$ for the additive constant of shrink $j$ and $c_{\mathrm{ref}}$ for the
refresh, after $s_0$ shrinks
$\mathcal L\le\rho^{s_0}\mathcal L_i+\big(\sum_j\rho^{s_0-1-j}c_j\big)P_i^2$, and after the
refresh
$$\mathcal L_{i+1}\le C_*\rho^{s_0}\mathcal L_i+\Big(C_*\sum_jc_j+c_{\mathrm{ref}}\Big)P_i^2
\le\tfrac14\mathcal L_i+cP_i^2 .$$
All constants depend only on the fixed degrees. This is the recursion stated in the text.
Checked. (The estimates hold for every term list, including the term-dependent layout choice,
so the recursion holds along every sequence of admitted terms.)

*Unrolling.* By induction, $\mathcal L_T\le4^{-T}\mathcal L_0+c\sum_{i=0}^{T-1}4^{-(T-1-i)}P_i^2$.
Substituting $P_i=P_0\kappa_0^{-i}$ gives
$c\,4^{-T}\cdot4P_0^2\sum_{i=0}^{T-1}(4/\kappa_0^2)^i$, which is exactly the displayed bound
$\mathcal L_T\le4^{-T}\big(\mathcal L_0+4cP_0^2\sum_i(4/\kappa_0^2)^i\big)$. Since
$\kappa_0>2$, the geometric sum is at most $1/(1-4/\kappa_0^2)$, a constant. Taking square
roots and using $\sqrt{x+y}\le\sqrt x+\sqrt y$ gives
$\sqrt{\mathcal L_T}\le2^{-T}(\sqrt{\mathcal L_0}+c'P_0)$ with $c'$ fixed. This is
`eq:compress-bound`. Checked (the square-root step is routine and left implicit in the text).

*Parameter equations.* The shrink steps use the six-party motif with the fixed masses of
Lemma `lem:motif` and the fixed $H'$; the refresh uses the fixed $D$-port motif. Each block
uses the same finitely many templates, so one finite union of equation systems (disjoint
parameter names) serves every block, every network and every $T$; each system is solvable in
$\mathbb F$ by Theorem `thm:conversion`, and disjointness makes the union solvable. Since
the identities hold for any assignment satisfying the equations, the same assignment is
reused at every occurrence. Checked.

### Field length

*Per substep.* Shrink: a bundle has width at most $(K/4)W$, a $CD$ demand at most $W$, and
by Theorem `thm:conversion` the supply widths $c_e=v_e+us$ satisfy
$\|c\|_q^2\le H'\|b\|_p^2+O(1)$ with fixed $q$, hence $c_e=O(M+1)=O_{d,d'}(W+1)$; splitting
into parallel slots only shortens fields; the local (absorbed) fields have the same bound.
Refresh: the external wire has width $\sum_jb_j\le DW$, internal ties have width $\le W$,
and the internal supply fields are $O_D(W+1)$ by the same theorem. So each substep maps a
length bound $W$ to at most $C(W+1)$ for a fixed $C\ge1$. Checked against the text of both
subsections.

*Iteration.* From $W_{k+1}\le C(W_k+1)$ we get $W_{k+1}+1\le(C+1)(W_k+1)$, so after the
$(s_0+1)T$ substeps of $T$ blocks every field is at most $(C+1)^{(s_0+1)T}(W_0+1)$; any
$C_2\ge(C+1)^{s_0+1}$ works. I filled in this one-line induction, which the text leaves as
"iterating these two estimates".

*Occurrence count.* Each new position has at most $a$ immediate old positions and at most
$m$ maps and field descriptions, $a,m$ fixed (shrink: by the role counts $dQ$ and the fixed
number of consumed coordinates; refresh: one old position and $O_D(1)$ maps and fields).
The expansion tree of a final vertex therefore has at most $a^k$ nodes at depth $k$ and at
most $\sum_{k\le(s_0+1)T}a^k(1+m)\le2(1+m)a^{(s_0+1)T}$ occurrences; since $T\ge1$ the
constant is absorbed by $C_2\ge2(1+m)a^{s_0+1}$. The convention that one occurrence is
shared by all values of its hidden indices is what makes this a count of the contraction
formula rather than of evaluated terms. Checked.

*Monomial degree.* Theorem `thm:conversion` gives each nonzero entry as a monomial of
degree $O(M+1)$ in $\kappa$, with $M$ the demand width of that map, which is at most a
field length; so the degree is at most $C_2^T(W_0+1)$ after enlarging $C_2$. Checked.

*Locality of the final sum.* Once final arc bits and the term choices are fixed, each final
vertex sums only its own hidden indices, because each substep moves whole old vertices to
one new position (the clause of `eq:kernel`). Checked.

### Lemma lem:descriptors: step and bit counts

*Word size.* With $T=O(\log n)$ and $W_0\le n^{O(1)}$, every field length, offset and
width is at most $C_2^T(W_0+1)=n^{O(1)}$, hence fits in $O(1)$ words of $O(\log n)$ bits.
Positions number at most $P\le n$ at every level (shrink divides, refresh keeps), and there
are $(s_0+1)T=O(\log n)$ levels, so level, slot, base, tag and lane indices are
$O(\log n)$-bit and direct product indexing of disjoint per-level arrays uses $O(P\log n)$
addresses; no initialization is needed. Checked.

*Bijection of successful paths with term sequences.* At each level the procedure guesses
one index per motif (shrink) or per block (refresh), in a fixed order, with a fixed-length
binary encoding (the length determined by data already computed, e.g. the motif's demand
widths), and rejects out-of-range or inadmissible strings. By Theorem `thm:conversion` an
index is a fixed number of integers of magnitude $O(M+1)$, admission being the integrality
of $v\ge0$ and $\|v\|_q\le uhBR$; every admitted index is accepted exactly once, including
those whose terms are zero, exactly as in the sum of the conversion identity. The layout and
all later records are deterministic functions of the guesses, and the admissible set at a
level depends only on earlier guesses. So successful paths correspond bijectively to
sequences of admissible term indices. Checked.

*Admission and layout tests.* Grid cell of $b/\|b\|_p$: compare $b_e^2$ with
$g^2\|b\|_p^2$ for the finitely many grid values $g$, after clearing fixed denominators.
$u=\lceil\|b\|_p/(hB)\rceil$: the least integer with $(uhB)^2\ge\|b\|_p^2$, found by binary
search over $O(\log n)$-bit candidates. Norm test on $v$: one comparison of squares. All are
on $O(1)$-word integers. Layout choice: two sums of at most $O(P)$ squared widths with fixed
rational coefficients, $O(\log n)$ bits after clearing a fixed denominator; the common mass
factor cancels. Checked; I filled in the binary search for $u$ (the text says only
"integer comparisons").

*Three scans of a shrink.* Scan 1 reproduces the greedy coloring and tag-offset choice of
Lemma `lem:compressor-slots` (bounded neighbor lookups per base vertex) and lists the
bundle and $CD$ arcs; relative-lane (xor) identifiers make the bounded sorted lists
translation-invariant, as that lemma requires. Scan 2 guesses and tests indices and fixes
the layout. Scan 3 places each old position once (a thin one at the recorded end of its one
assigned bundle, consistent with "moves only once"), generates surviving, zero-width and
dummy slots, sorts bounded lists by width-independent keys, and records slices. Each visit
does $O(1)$ bounded-list operations plus $O(\log n)$ word operations for the guess and the
binary search. Refresh: blocks of fixed size $D$, one guess per block, direct slot
assignment. Checked as a description; no step requires more than bounded work per record
beyond the $O(\log n)$ arithmetic.

*Total.* $O(\log n)$ substeps, $O(P)$ records per scan, $O(\log n)$ word operations per
visit: $O(P\log^2n)$ steps, well inside the claimed $O(P\,\mathrm{polylog}\,n)$ with
exponent ten. Theorem `thm:conversion` states admission in "$\mathrm{poly}(\log(2+M))$
bit operations" without an absolute exponent, but its proof uses a fixed number of
comparisons on $O(\log(2+M))$-bit operands, which is what gives the absolute exponent here.
Checked.

## Inputs used

- Theorem `thm:conversion` (index size $O(M+1)$, supply widths $O(M+1)$, monomial degree
  $O(M+1)$, admission by fixed comparisons, identities over every ring satisfying the
  equations). Assumed.
- Estimates `eq:compress-shrink` and `eq:compress-refresh` exactly as stated; I checked only
  from their proofs' text that the additive $P$ is the pre-step count. Assumed.
- Lemma `lem:compressor-slots` ($P'=P/K$, lane coordinates depending only on $d$, bounded
  slot lists, translation invariance). Assumed.
- Lemma `lem:motif` (fixes $H'<2$, hence $\rho<1$). Assumed.
- The port family of Section `sec:ports` with arbitrarily large power-of-two orders and
  a uniform Poincare constant (Proposition `lem:ports`). Assumed.
- Classical: Cauchy--Schwarz; $\sqrt{x+y}\le\sqrt x+\sqrt y$; geometric series.

## Issues

1. (minor/expository) The step from $\mathcal L_T\le4^{-T}(\mathcal L_0+c''P_0^2)$ to
   $\sqrt{\mathcal L_T}\le2^{-T}(\sqrt{\mathcal L_0}+O(P_0))$ uses
   $\sqrt{x+y}\le\sqrt x+\sqrt y$, left implicit. Routine.
2. (minor/expository) The recursion needs that the $P$ in `eq:compress-shrink` and
   `eq:compress-refresh` is the position count at the start of the substep, which is at most
   $P_i$ within block $i$. The statements do not say which count is meant; the proofs use the
   old count ($p=1/(Pd)$). Fine as written in the proofs.
3. (minor/expository) The field-length and occurrence bounds are stated as "iterating these
   two estimates"; I wrote out $W_{k+1}+1\le(C+1)(W_k+1)$, giving
   $C_2\ge(C+1)^{s_0+1}$, and the tree count $\le2(1+m)a^{(s_0+1)T}$, absorbed using
   $T\ge1$.
4. (minor/expository) Lemma `lem:descriptors`: the absolute polylog exponent (ten) is
   asserted, not itemized. Itemizing gives $O(P\log^2n)$; the only non-constant per-record
   work is guessing an $O(\log n)$-bit index and computing $u$ by binary search. Theorem
   `thm:conversion` states admission cost as $\mathrm{poly}(\log(2+M))$ without an absolute
   exponent, but its proof gives fixed many comparisons, which is what is needed.
5. (minor/expository) The bijection claim needs the fixed-length encoding of each index
   to be determined by data already computed on the path (e.g. from the motif's demand widths),
   so each admitted index has exactly one encoding. This is implicit in "fixed-length binary
   encodings".
6. (minor/expository) "Write $\kappa_0>2$": the value is far larger
   ($\kappa_0\ge2^{11}$); only $\kappa_0>2$ is used, for convergence of
   $\sum_i(4/\kappa_0^2)^i$.

No Gap found. Every claim of the unit follows from the assumed inputs by the steps above.

## Verdict

Verdict U5b: Correct
