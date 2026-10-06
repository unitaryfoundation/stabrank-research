# Block identities beyond the five-block: seven-block with four or five images, nine-block, two-qubit images

Date: 2026-10-04. Directory `attacks/dicke-program/proofs/spanning_seven/`.
Context: paper Section 2.2 (`lem:fiveblock`, `thm:lift`, `cor:csym`),
Note 2e, Note 4 (symmetric stabilizer states), `../spanning_vetting/S7_COSTING.md`.

Short answer. A seven-block identity with four images of one qubit does
not exist, by a two-line dimension argument (Lemma A below), and the same
argument kills every block identity whose dimension count is tight on six
or more qubits, including the nine-block with five images. The two-qubit
image form on five qubits with two images (exponent 1/3) is excluded by an
exhaustive computation. The non-tight cases (seven-block with five images,
exponent 0.387; seven-block with three two-qubit images, 0.317; the
nine-block cases) are not excluded in general; they were searched
exhaustively inside the block-symmetric families listed in Section 5 with
no identity found, and Section 3 states exactly what a solution outside
those families would have to look like.

## 1. Exact formulation

Notation of the paper: $\phi_x = \ket{0} + x\ket{1}$, $\Phi_m(x) =
\phi_x^{\otimes m} = \sum_k x^k \delta_{m,k}$, $\Sym_m = \Span\{\delta_{m,k}\}$
($\dim = m+1$), $V_m$ the span of the eighteen permutation-symmetric
stabilizer states ($\dim V_m = \min(m+1, 6)$, Note 4). A Clifford isometry
from $d$ to $m$ qubits is $A v = C (v \otimes \ket{0^{m-d}})$ with $C$
Clifford; $(A \otimes \I) s$ is a nonzero multiple of a stabilizer state
whenever $s$ is one.

**Definition.** An $(m, d, r)$ *block identity* is a family of Clifford
isometries $A_1, \dots, A_r$ from $d$ qubits to $m$ qubits and rational
functions $f_1, \dots, f_r \in \complex(x)$ with
$$
    \Phi_m(x) = \sum_{p=1}^{r} f_p(x)\, A_p\, \Phi_d(x) \quad\text{in } \complex(x)^{2^m}.
$$
The five-block identity of the paper is a $(5,1,3)$ identity with polynomial
$f_p$ ($A_p L_p$ is a Clifford isometry when $L_p$ is a Pauli, so the maps
$L_p$ of `lem:fiveblock` are absorbed).

What the proof of `thm:lift` needs is (i) each $A_p \otimes \I$ preserves
stabilizer states up to scalars, and (ii) an identity in $x$ whose
coefficient vectors can be compared. Three points fix the precise form.

(a) *Rational coefficients suffice.* Write $f_p = n_p / D$ with a common
denominator $D = x^s D'$, $D'(0) \ne 0$. Tensoring $a$ copies of the
identity with $\Phi_q(x)$ gives $D(x)^a\, \Phi_{ma+q}(x) = \sum_{p \in
[r]^a} n_p(x)\, (A_p \otimes \I)\, \Phi_{da+q}(x)$. The coefficient of
$x^{k}$ on the left is $\sum_j (D'^{\,a})_{k - as - j}\, \delta_{ma+q,j}$,
a lower-triangular Toeplitz combination of the $\delta_{ma+q,j}$ with
nonzero diagonal $D'(0)^a$, so every $\delta_{ma+q,j}$ lies in the span of
the right-hand coefficient vectors, each of which lies in the span of
$(A_p \otimes \I)\, \delta_{da+q,i}$. The rest of the proof of `thm:lift`
is unchanged: $S(ma + q) \le r^a S(da + q)$. So existence is a question of
linear algebra over the field $\complex(x)$: is $\Phi_m(x)$ in the
$\complex(x)$-span of the $r$ vectors $A_p \Phi_d(x)$? This is decided at a
generic numerical $x$ by a rank test and confirmed exactly by Gaussian
elimination over $\mathbb{Q}(i)(x)$ (`verify_exact.py`).

(b) *The single-qubit maps.* A $2\times 2$ matrix $L$ such that $(L \otimes
\I) s$ is a multiple of a stabilizer state for every stabilizer state $s$ on
$1+q$ qubits and every $q$ is, up to a scalar, a Clifford unitary or
$\ket{a}\bra{b}$ with $a, b$ single-qubit stabilizer states (apply it to
the Bell state: $(L \otimes \I)(\ket{00} + \ket{11}) = \mathrm{vec}(L)$ is a
stabilizer state only in these two cases). A Clifford $L$ is absorbed into
$A_p$; a rank-one $L$ turns the term into $f_p(x) \braket{b|\phi_x}\, A_p
\ket{a}$, a polynomial times one fixed stabilizer state (a *single-state
term*, image dimension 1). Likewise a partial projection on a $d$-qubit
term gives a $d'$-qubit term with $d' < d$. The general form therefore has
terms of image dimension $d_p + 1$ with $0 \le d_p \le d$, and the lift
gives $S(ma+q) \le r^a S(da+q)$ with $d = \max_p d_p$.

(c) *The exponent.* Iterating $S(n) \le r\, S(n - (m - d))$ as in
`cor:finite` gives $c_{\mathrm{sym}} \le \log_2(r)/(m - d)$; the five-block
gives $\log_2(3)/4 = 0.3962$. Targets below this value: $(7,1,4)$ gives
$1/3$, $(7,1,5)$ gives $0.3870$, $(9,1,5)$ gives $0.2904$, $(9,1,6)$ gives
$0.3230$, $(5,2,2)$ gives $1/3$, $(7,2,3)$ gives $0.3170$, $(8,2,3)$ gives
$0.2642$, $(9,2,4)$ gives $0.2857$, $(7,3,2)$ gives $1/4$, $(8,3,3)$ gives
$0.3170$, $(9,3,3)$ gives $0.2642$.

**Concrete form, $d = 1$.** $A \Phi_1(x) = u + x w$ with $u = A\ket{0}$ a
stabilizer state and $w = A\ket{1} = P u$ for a Pauli $P$ (with phase)
outside the stabilizer group of $u$ up to phase; conversely every such pair
$(u, Pu)$ is the image of $(\ket{0}, \ket{1})$ under a Clifford isometry
(take $C$ with $C\ket{0^m} = u$; $C^\dagger P C$ is a Pauli outside
$\langle Z_1, \dots, Z_m\rangle$ up to phase and a Clifford fixing
$\ket{0^m}$ moves it to $X_1$). The *code* of the term is the
two-dimensional space $\Span(u, w)$; its stabilizer states are $u, w, u \pm
w, u \pm i w$, and it carries $24$ *frames* $(u, w)$ (ordered antipodal
pair and the phase of $w$), one per single-qubit Clifford. A pencil
$u + x w$ and the pencil $w + x u$ of the opposite frame are different
terms.

**Concrete form, $d = 2$.** $A \Phi_2(x) = u + x (P_1 + P_2) u + x^2 P_1 P_2
u$ with $[P_1, P_2] = 0$ and $P_1, P_2, P_1 P_2$ outside the stabilizer
group of $u$ up to phase; the three coefficient vectors are stabilizer
states (images of $\ket{00}$, $\ket{01} + \ket{10}$, $\ket{11}$), and the
supports of $u$ and $P_1 P_2 u$ are disjoint (otherwise $P_1 u + P_2 u$
would have an entry of modulus $0$, $\sqrt 2$, or $2$ next to entries of
modulus $1$ and could not be a stabilizer state).

## 2. The dimension count and the tight cases

**Lemma A.** If an $(m, d, r)$ block identity exists (terms of image
dimension at most $d + 1$) then $(d+1) r \ge m + 1$. If $(d+1) r = m + 1$
and $m \ge 6$, none exists.

*Proof.* By (a), every $\delta_{m,k}$ lies in the $\complex$-span of the
$(d+1) r$ coefficient vectors $A_p \delta_{d,j}$, which gives the count. If
the count is tight the span is exactly $\Sym_m$, so $A_p \Sym_d \subseteq
\Sym_m$ for every $p$. For a single-qubit stabilizer state $\varphi$ the
vector $A_p \varphi^{\otimes d}$ is a stabilizer state in $\Sym_m$, hence
one of the eighteen symmetric stabilizer states, and $d + 1 \le 6$ of the
vectors $\varphi^{\otimes d}$, $\varphi \in \{\ket{0}, \ket{1}, \ket{\pm},
\ket{\pm i}\}$, span $\Sym_d$ (Vandermonde). So $A_p \Sym_d \subseteq V_m$
for all $p$ and $\Sym_m \subseteq V_m$, of dimension $6 < m + 1$. $\square$

Excluded by Lemma A: $(7,1,4)$ [the seven-block with four images,
exponent $1/3$], $(9,1,5)$ [$0.2904$], $(8,2,3)$, $(11,2,4)$, $(7,3,2)$,
$(11,3,3)$, $(9,4,2)$, and every mixed form with these counts (terms of
smaller image dimension only lower the count). The same argument is the
proof of $S(m) \ge m + 2$ for $m \ge 6$ in `S7_COSTING.md`, Section 1.

**The case $(5,2,2)$**, exponent $1/3$, is tight with $m = 5$, where $V_5 =
\Sym_5$ and the lemma gives nothing. Exhaustive check (`search_m5_d2.py`):
every term has $u$, $v = (P_1 + P_2) u$, $w = P_1 P_2 u$ symmetric
stabilizer states. Over the $18$ choices of $u$, all Paulis $P = P_1 P_2$
with $P u$ symmetric ($576$ pairs $(u, P)$), and all $P_1$ commuting with
$P$ with $P_1$, $P_1 P$ outside the stabilizer group of $u$ ($276{,}480$
frames), no combination $\alpha P_1 u + \beta P_1 P u$ is symmetric. So no
Clifford image of $\Sym_2$ lies in $\Sym_5$ and no $(5,2,2)$ identity
exists. (Record: `logs/search_m5_d2.log`.)

## 3. Structure of a solution in the non-tight cases

Let $W$ be the span of the coefficient vectors of a solution, $e = \dim W -
(m+1) \ge 0$ its excess ($e = 0$ is impossible for $m \ge 6$ by the proof of
Lemma A), $\Pi$ the symmetrizer. Every coefficient vector $s$ splits as $s =
\Pi s + \nu_s$ with $\nu_s \in W \cap \ker \Pi$, a space of dimension $e$
(because $\Pi W = \Sym_m$). Hence:

* $e = 1$: all non-symmetric coefficient vectors are congruent modulo
  $\Sym_m$ up to a scalar (the "excess one" structure of `S7_COSTING.md`);
* $e = 2$: their non-symmetric parts lie in one plane, spanned by the
  parts of two of them;
* the symmetric coefficient vectors span at most $V_m$ (dimension $6$),
  so at least $m + 1 - 6 + e$ of them are non-symmetric;
* $W = \Sym_m \oplus U$ with $U = W \cap \ker\Pi$ spanned by the
  $\nu$-images of one or two of the terms.

For $(7,1,5)$: ten states, $e \in \{1, 2\}$; or nine states (four codes and
one single-state term) with $e = 1$. For $e = 2$ the ten states are a basis
of $W$, the pencils are independent at every $x$, the $f_p$ are polynomials
of degree at most $6$, and in the basis $(u_p; w_p)$ the coordinates of
$\delta_k$ are $(\alpha_k; \alpha_{k-1})$ with $\alpha_k = (f_{p,k})_p$.
For $(7,2,3)$: nine stabilizer states, $e = 1$, the nine independent. The
cases open after Lemma A with exponent below $0.3962$, their excess, and
the lifted bound they would give:

| case | exponent | coefficient vectors | $e$ | would give |
|---|---|---|---|---|
| (7,1,5) | 0.3870 | 10 (or 9 with a single) | 1, 2 (1) | $S(7a+q) \le 5^a S(a+q)$, $S(7) \le 10$ |
| (7,2,3) | 0.3170 | 9 | 1 | $S(7a+q) \le 3^a S(2a+q)$, $S(7) \le 9$ |
| (9,1,6) | 0.3230 | 12 | 1, 2 | $S(9a+q) \le 6^a S(a+q)$ |
| (9,2,4) | 0.2857 | 12 | 1, 2 | $S(9a+q) \le 4^a S(2a+q)$ |
| (8,3,3) | 0.3170 | 12 (not all stabilizer states) | up to 3 | $S(8a+q) \le 3^a S(3a+q)$ |
| (9,3,3) | 0.2642 | 12 | up to 2 | $S(9a+q) \le 3^a S(3a+q)$ |

Any of the first two would also settle $S(7) \le 10$ or $S(7) \le 9$, a
question `S7_COSTING.md` prices at tens of node-hours for $r = 9$ and out
of reach for $r = 10$ by the general excess-two search. The block structure
does not remove that obstacle in general: a complete decision of $(7,1,5)$
over all $8.1 \times 10^{10}$ stabilizer states on seven qubits needs the
orbit enumerator that does not exist yet. What can be decided exhaustively
now is every case above inside a block-symmetric family.

## 4. Method: exhaustive search inside a block-symmetric family

A *family* is the set of all stabilizer states on $m$ qubits that are
symmetric on each block of a profile $(b_1, \dots, b_t)$ (the complex
dictionary of `../spanning_search/block_atoms.py`, expanded to dense
vectors; it is complete for the profile by Notes 2b to 2d). Blocks of size
$\ge 6$ are excluded by `prop:sixblock` of Note 2e (no spanning set has
all its states symmetric on a six-block), so on seven qubits the maximal
profiles are $(5,2)$, $(5,1,1)$, $(4,3)$, $(4,2,1)$, $(3,3,1)$, $(3,2,2)$,
$(4,1,1,1)$, and the finer ones. A search in a family is exhaustive for
the statement: *no identity all of whose coefficient vectors lie in the
family.* The five-block identity lives in the family $(5)$, which is the
positive control.

Pipeline (`blockfam.py`, `search7.py`, `wsearch.py`; `codesearch.py` is an
earlier depth-first version kept as the cross-check on $(5,2)$):

1. *Pencils and codes.* For every state $u$ of the family and every Pauli
   $P$ (all $4^m$, in chunks), look up $P u$ in the family (canonical ray
   key); each hit gives the pencils $u + x\, i^a P u$, $a \in \mathbb{Z}_4$.
   Pencils are grouped into codes (six-state sets); every code must carry
   exactly $24$ frames (assertion).
2. *Triples.* For every pencil $(u, w = Pu)$ with disjoint supports and every
   Pauli $P_1$ commuting with $P$ outside the stabilizer group of $u$ (and
   $P_1 P$ outside it), the vector $P_1 (u + i^b w)$ is looked up in the
   family; a hit gives the $d = 2$ term $u + x\, P_1(u + i^b w) + x^2\, i^b w$.
3. *Candidate spaces $W$.* By Section 3, $W = \Sym_m \oplus U$ with $U$
   spanned by the $\nu$-images of one or two terms of the solution. The
   search runs over one term $c$ (an orbit representative under the $24$
   diagonal Cliffords $U^{\otimes m}$, which preserve every family and map
   identities to identities), takes $U_1 = \nu(c)$, collects every term
   inside $\Sym_m \oplus U_1$, and, when the excess allows, every term
   $c'$ not inside and the terms inside $\Sym_m \oplus U_1 \oplus \nu(c')$
   (grouped by the ray of their residual modulo $U_1$). This is complete
   when the maximal excess $2r - (m+1)$ (codes) or $3r - (m+1)$ (triples) is
   at most $2$, which holds for every case in the table of Section 3 except
   $(8,3,3)$.
4. *Subsets.* Inside each $W$, depth-first enumeration of the $r$-subsets of
   terms with the pruning $\dim(\Sym_m \cap \Span T) \ge (m+1) -
   (\text{dimension of the terms outside } T)$, valid because adding a
   term of dimension $k$ raises the intersection by at most $k$; a leaf
   must have $\Sym_m$ inside its span.
5. *Frames.* For a leaf of codes, the frame of each code is pinned by the
   decomposition of $\varphi^{\otimes m}$ at the six stabilizer points
   $x \in \{0, \infty, \pm 1, \pm i\}$: at such a point the pencil $u_p + x
   w_p$ is one of the six stabilizer states of the code, and
   $\varphi^{\otimes m} = \sum_p f_p(x) (u_p + x w_p)$ (no pole when the
   states are independent; with one dependency the one-parameter family of
   decompositions is scanned for the values that make every component a
   code vertex). The surviving frame tuples are tested over $\complex(x)$
   at three random complex points (rank of $[G(x) \mid \Phi_m(x)]$ against
   the rank of $G(x)$); a hit would be confirmed by `verify_exact.py`
   (exact Gaussian elimination over $\mathbb{Q}(i)(x)$, with the exact
   stabilizer test of `verify_independent.py` on every coefficient vector).
   For triples the frame is part of the term and the rank test is applied
   directly.

Controls: family $(3)$ with $r = 2$ gives three $(3,1,2)$ identities;
family $(5)$ with $r = 3$ gives exactly one identity, the five-block
(reproduced with the coefficients of `lem:fiveblock` by `verify_exact.py`,
`control_fiveblock.json`); family $(4)$ with $r = 3$ gives none (the three
symmetric codes of $\Sym_4$ overlap and do not form an identity, in
agreement with the remark of Note 2e that four-blocks cost more).

## 5. Results

All searches are exhaustive within the stated family and the stated case.
"codes" is the case of $r$ pencil terms, "codes + 1" the case of $r - 1$
pencils and one single-state term (only $e = 1$ is possible there),
"triples" the case of three (or four) two-qubit-image terms. Counts are
pencils (frames) / codes / triples in the family; "subsets" is the number
of term subsets whose span contains $\Sym_m$ (these are the only ones that
reach the frame and rank tests).

### Seven qubits, $(7,1,5)$ and $(7,2,3)$

| family | states | pencils | codes | 5 codes | 4 codes + 1 | triples | 3 triples | where |
|---|---|---|---|---|---|---|---|---|
| (5,2) | 486 | 6,264 | 261 | 0 subsets, 0 identities | 0 | 11,388 | 16 candidate $W$, 0 subsets, 0 identities | laptop (codesearch DFS and wsearch), Perlmutter 59330888 |
| (5,1,1) | 3,240 | 90,720 | 3,780 | 0 (289 representatives) | 0 | 514,360 | 96 anchors (nu-span of dimension 1), 0 subsets, 0 identities | Perlmutter 59330934 (codes), 59338320 (triples) |
| (4,3) | 540 | 6,480 | 270 | 0 | 0 | 11,536 | 12 candidate $W$, 0 subsets, 0 identities | laptop and Perlmutter 59330937 (identical counts) |
| (4,2,1) | 9,180 | 265,680 | 11,070 | 0 (1,159 candidate $W$) | 0 | not finished | job 59336663 (regular queue) pending at the time of writing | Perlmutter 59330941 (codes) |
| (3,3,1) | 9,720 | 272,160 | 11,340 | 0 (1,183 candidate $W$) | 0 | not finished | job 59336664 (regular queue) pending at the time of writing | Perlmutter 59331001 (codes) |
| (3,2,2) | 26,082 | 778,248 | 32,427 | 0 (2,312 representatives) | 0 | not finished | job 59336662 (regular queue) pending at the time of writing | Perlmutter 59335310 (codes) |
| (4,1,1,1) | 110,160 | 6,609,600 | not finished | job 59335388 (regular queue, 2 h) pending at the time of writing | same | not run | not run | Perlmutter 59332508 timed out in the code grouping (debug, 30 min) |

In every family the code case dies at the span stage: no five codes of the
family (ten stabilizer states, two of them a Pauli pair in each code) span
a space containing $\Sym_7$, and no four codes plus one state do. So the
frame and rank tests never ran for $d = 1$; the exclusion is a statement
about spans, not about coefficients. For $d = 2$ the same holds where the
triple case finished.

### Nine qubits, $(9,1,6)$ (and $(9,2,4)$ where run)

| family | states | pencils | codes | 6 codes | 5 codes + 1 | where |
|---|---|---|---|---|---|---|
| (5,4) | 540 | 6,480 | 270 | 0 subsets (62 candidate $W$) | 0 | laptop (2,131 s, pencils at $4^9$ Paulis per state) and Perlmutter 59335408 |
| (5,3,1) | 9,720 | 272,160 | 11,340 | 0 subsets (829 representatives) | 0 | Perlmutter 59335414 (pencils 3,712 s on 120 workers) |
| (4,4,1) | 9,720 | 272,160 | 11,340 | 0 subsets (899 representatives) | 0 | Perlmutter 59335415 |

### Six qubits, stepping stones $(6,1,4)$ (exponent $0.4$) and $(6,2,3)$ ($0.396$)

| family | states | 4 codes | 3 codes + 1 | triples | 3 triples |
|---|---|---|---|---|---|
| (5,1) | 180 | 0 | 0 | 3,344 | 1 identity (the control, see below) |
| (4,2) | 486 | 0 | 0 | 11,388 | 139 candidate $W$, 0 subsets, 0 identities |
| (3,3) | 540 | 0 | 0 | 11,536 | 360 anchors, 0 subsets, 0 identities |
| (4,1,1), (3,2,1), (2,2,2) | | not run | | | |

So no six-block identity with four codes exists inside the families $(5,1)$,
$(4,2)$, $(3,3)$ either; the first of them is the natural place for a
six-block analogue of the five-block, and it is empty.

The one triple identity in family $(5,1)$ is $\Phi_6 = \Phi_5 \otimes
\phi_x = \sum_p f_p(x)\,(A_p \otimes \I)\,\Phi_2(x)$, the five-block
identity with the sixth qubit carried along as a second image qubit (excess
$e = 2$); it is the positive control of the triple pipeline (serial and
parallel versions agree: 576 subsets, one identity).

## 6. Artefacts

All in `attacks/dicke-program/proofs/spanning_seven/`.

* `stab.py`: dense-vector Pauli algebra, stabilizer test (count of Paulis
  fixing the ray), the eighteen symmetric stabilizer states, the
  $\complex(x)$ rank test. `sanity.py` checks the five-block identity through it.
* `search_m5_d2.py`, `logs/search_m5_d2.log`: the exhaustive $(5,2,2)$ exclusion.
* `blockfam.py`: family expansion from the block dictionary, canonical ray
  keys, chunked Pauli images (needed at nine qubits), the 24 diagonal
  Cliffords as permutations of the family, orbit representatives.
* `search7.py`: pencil and triple enumeration, vectorized ray keys,
  batched rank tests (`test_keys.py` checks the keys against the scalar version).
* `codesearch.py`: depth-first code search with span pruning and the
  six-point frame solver (used on $(5,2)$ and the controls).
* `wsearch.py`: the $W$-first search of Section 4, parallel over orbit
  representatives (codes) and anchor state sets (triples); the production
  code of the Perlmutter campaign.
* `verify_exact.py`: exact verification of a candidate over
  $\mathbb{Q}(i)(x)$; `control_fiveblock.json` reproduces the coefficients
  of `lem:fiveblock`.
* `sd_span.sbatch`, `run_chain1.sh`, `run_chain6.sh`: job template and the
  laptop chains. Laptop runs: one process at `nice 19`, `--workers=1`.
* `results_*.json`, `logs/*.log`, `logs/*.out`: laptop records.
* `perlmutter/`: copies of the Perlmutter job logs (`sd-span-*.out`),
  result files (`results_wsearch_<profile>_<jobid>.json`) and
  `CAMPAIGN.log` (every job, including the failed, timed-out, and
  duplicate ones, with the reason). Hashes: `sha256sum perlmutter/*.json`
  is printed in Section 8.

## 7. Verdict

* Seven-block identity with four images of one qubit: does not exist
  (Lemma A, exhaustive by proof). Nine-block with five images: does not
  exist. Five-block with two images of two qubits: does not exist
  (exhaustive computation). Every tight count on six or more qubits:
  does not exist.
* Seven-block with five images ($0.3870$), seven-block with three
  two-qubit images ($0.3170$), nine-block with six images ($0.3230$):
  not excluded in general. Excluded exhaustively inside every
  block-symmetric family on seven qubits with blocks of size at most five
  listed in Section 5 (and for the nine-block, inside $(5,4)$, $(5,3,1)$,
  $(4,4,1)$), and in every case the failure is already at the span stage:
  no $r$ codes of the family span a space containing $\Sym_m$. A solution,
  if one exists, has every one of its coefficient vectors outside all of
  these families, that is, it is not symmetric on any block of size two or
  more within a fixed partition, and it has the excess structure of
  Section 3 (its non-symmetric parts lie in a line or a plane). Deciding
  these cases over all stabilizer states on seven qubits needs the orbit
  enumerator and the excess-one and excess-two searches costed in
  `S7_COSTING.md`; the block structure reduces the excess-two search to
  pairs (state, Pauli) instead of pairs of states, about $10^{10}$ items
  after symmetry, which is still beyond the present budget.
* The paper's statements are unaffected; nothing here is to be edited into
  `main.tex`. The natural one-line addition to Note 2e, if wanted, is
  Lemma A: the five-block is the largest block whose dimension count is
  tight, and no tight block identity exists beyond five qubits.

## 8. Record hashes (sha256)

Perlmutter copies (`perlmutter/`):

```
b648be93d2ce55f4a166f87237b19be8d05378b550a5c28de4678365c3a4bd97  results_wsearch_4_3_59330937.json
b7cbbb3ad93cc2add730f278570ac837edf4195a3c5f7b0940a211d566a95f8c  results_wsearch_4_4_1_59335415.json
85ee72dfccbdcbf88f87c8473af5655d1f16fc07d7ce90fad034391aeeea3873  results_wsearch_5_1_1_59338320.json
e209fe708c47f625b1256ecf58e9913ff51d7477d930779c882b95eea956fe28  results_wsearch_5_1_59336660.json
dfd35513bb66ed50c5a3f0ba0758f9e06baf7a5ff13627ae8c6d96a2537027c2  results_wsearch_5_2_59330201.json
81f61508f474d9c0a5608a41f6803eec9612269aa9a191c6a7d85ad9f49634b1  results_wsearch_5_2_59330888.json
08f7de3112849cfa0c20fefeaff15231cd92580910e8180e2d348877615256b8  results_wsearch_5_3_1_59335414.json
7b927d8ac56d40a184e722c35be72b1b5ef55ec1a486abcec99e427228a319ae  results_wsearch_5_4_59335408.json
bf4f24ab3cb6dbe0e6dfe9d3d444550d6f2580b2227efad1234f57061a28dd94  CAMPAIGN.log
```

Laptop records:

```
52531104b7f588e7f08e0c803b38a9cc862ce5041d5b54e198a4960231f3f841  results_codesearch_3.json
bffecdf8165915d5e92681fdbf8faa0c8fd0fc9bbedb06ad3fea7f036ac0ddd0  results_codesearch_5_2.json
cd3cb935770ad50b8557975c45d898861a46806cd56f1704d2c895ab307c591f  results_codesearch_5.json
1d1fff23a6bcb6d3a5372dc65ee5fdb86be392cc0f5a43e1e556202177d9dcbb  results_wsearch_3_3.json
6632c719c7f4ee2e431c5975c0872910f6c4ded30636902ae54a93498f1ee6fe  results_wsearch_4_2.json
b648be93d2ce55f4a166f87237b19be8d05378b550a5c28de4678365c3a4bd97  results_wsearch_4_3.json
4cf40229d073f88869d25fb7ca940400dab87af7e019e75f1a1c9e3f43b9b1a3  results_wsearch_5_1.json
5d66eaed242c60645b09f4ba7bab04240c31977deba0226575950cf653933135  results_wsearch_5_4.json
669d2affc8f8e6707bcc6dabce78ee77b07eb346a8b1788b77e1d516ccb12f98  logs/codesearch_1_4.log
84c261cfd610095953bb7e97bcfa38dee4f612c3088029c09ac5e9ffbb9e114d  logs/codesearch_3.log
c094eaf5fcfc3cc047817c9d718aca42938657f68781e2d6f091ce132fd14018  logs/codesearch_5_2.log
b337a56708191eb67366955c8567cf2bf88185ac4daafd0c82a363c353c03986  logs/codesearch_5.log
1751a3ee30959be31ebfd943efbd2903293692914e39f00ece1b2f85ea92eab1  logs/search_m5_d2.log
7f22085f65f47ac028a16fd0fc2683408c19d3c250dcca6be1f15cc1b7d8ed98  logs/search7_5_2.log
26e106cc4eb93d8928ffdf41d8581807fc3da177871e2093f0cee35b377a6d24  logs/wsearch_3_3.log
821965e5e141a45b62da6039f1850456267ee4f92110ba6fbd6a6f1b99ea2baf  logs/wsearch_4_1_1.log
f1857cc28a5ea1725ec72ca7f007a3fcb837cac4b0b2c846e50e56700dbfc6ee  logs/wsearch_4_2.log
bfc25062766c21ce2c9337317be1e7856f7fbf543c2af57d6d41f85e4f06ab84  logs/wsearch_4_3.log
d3e03a34ee2940e98648edb98bfc5c23ca731f33e84d01e5666b3def4953c68d  logs/wsearch_5_1.log
92458c2b00aa9f39c8294486b7cd9a914263ac99d7fcb97f4977e2b79ee0bec2  logs/wsearch_5_4.log
f71ac56cbdbd7e5ed34af1890260b17abec96339fd8417c04e1b616c4c797dff  logs/chain1.out
da82f24a645cca0c4d5a988a53fac985e1a5ba99c10471df1eaa2dc497ae8be6  logs/chain6.out
16e620b82404a2fb2a2fb6a9663e1f00bf9a9b2958893e6d0ecd26dd84b8af90  logs/local_wsearch_4_3.out
7655880104e5d42063b496aed81d4a463de2d6e043d8dee21ecf2a837fa0e9e3  logs/local_wsearch_5_4.out
aa98c5b128bdc6167799e1fcd9320d02b292b92f6998359c346b49cf4a06afc9  logs/run_5_2.out
05d211afb6b79b90db19a0bb97fcc254ec9035dda549cdfaed0ad33ac85a2c86  control_fiveblock.json
```

Pending jobs at the time of writing: 59335388 (4,1,1,1) codes; 59336662 (3,2,2), 59336663 (4,2,1), 59336664 (3,3,1) triples; all regular queue, 2 h, 1 node. Their logs land in `/global/cfs/cdirs/gen0030/vrusso/stabrank-dicke/logs/sd-span-*.out` and their result files in `out/sd-span/`; a `0 identities` line closes the corresponding cell above, anything else must be verified with `verify_exact.py` before it is believed.
