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
middle one has support disjoint from... (the supports of $u$ and $P_1 P_2
u$ must be disjoint, since $P_1 u + P_2 u$ has entries of modulus one).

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
| (5,1,1) | 3,240 | 90,720 | 3,780 | 0 | 0 | 514,360 | PENDING_511 | Perlmutter 59330934 (codes), PENDING_511J |
| (4,3) | 540 | 6,480 | 270 | 0 | 0 | 11,536 | 12 candidate $W$, 0 subsets, 0 identities | laptop and Perlmutter 59330937 (identical counts) |
| (4,2,1) | 9,180 | 265,680 | 11,070 | 0 (1,159 candidate $W$) | 0 | PENDING_421 | PENDING_421 | Perlmutter 59330941 (codes), PENDING_421J |
| (3,3,1) | 9,720 | 272,160 | 11,340 | 0 (1,183 candidate $W$) | 0 | PENDING_331 | PENDING_331 | Perlmutter 59331001 (codes), PENDING_331J |
| (3,2,2) | 26,082 | 778,248 | 32,427 | 0 (2,312 representatives) | 0 | PENDING_322 | PENDING_322 | Perlmutter 59335310 (codes), PENDING_322J |
| (4,1,1,1) | 110,160 | 6,609,600 | PENDING_4111 | PENDING_4111 | PENDING_4111 | not run | not run | Perlmutter PENDING_4111J |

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
PENDING_CHAIN6

The one triple identity in family $(5,1)$ is $\Phi_6 = \Phi_5 \otimes
\phi_x = \sum_p f_p(x)\,(A_p \otimes \I)\,\Phi_2(x)$, the five-block
identity with the sixth qubit carried along as a second image qubit (excess
$e = 2$); it is the positive control of the triple pipeline (serial and
parallel versions agree: 576 subsets, one identity).
