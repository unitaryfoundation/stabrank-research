# Superlinear lower bounds at a fixed layer: attempt record

Private, 2026-09-30. Nothing below proves `chi(D(n,2)) = Omega(n^2)`
or `chi(D(n,3)) = omega(n^2)`. Target (a), `c* > 0`, remains open;
target (b) remains open. Every claim is labeled PROVED (proof written
out) or GAP (what is missing and why). Numerics are labeled as such and
prove nothing.

Notation as in `main.tex`: `Lambda_{n,k}` is the weight-`k` layer,
`delta_{n,k}` its indicator, `D(n,k)` the unit Dicke state, `chi` the
exact stabilizer rank, `F(psi) = max_s |<s|psi>|^2` the stabilizer
fidelity over unit stabilizer states, `T = |0> + e^{i pi/4}|1>`. A
postselected map is a composition of Clifford unitaries and Pauli
projectors `(I + P)/2`; by Lemma `lem:projections` item 3 it does not
increase `chi`.

## 1. The Mehraban and Tahmasbi mechanism, precisely

Reading arXiv:2305.10277 in full: the paper contains no lemma about a
single stabilizer state restricted to a Hamming ball or to a subspace.
That kind of lemma is the exact-rank mechanism of Peleg, Shpilka, and
Volk (arXiv:2106.03214), discussed in Section 5 below. The Mehraban and
Tahmasbi bound is a transfer argument with three ingredients, and the
exact-rank statement is a corollary of the approximate one; there is no
separate exact-rank argument in the paper.

(MT-1) Existence, by counting plus concentration. For a Haar-random
`q`-qubit state `phi`, `Pr[chi_delta(phi) <= M] <= 2 exp(0.54 q^2 M -
(1 - delta^2 - M/2^q)^2 2^q / (100 pi))`: the union bound over the at
most `|Stab_q|^M <= e^{0.54 q^2 M}` choices of `M` stabilizer states,
times Levy concentration of `||P phi||^2` for a fixed rank-`M` projector
`P`. Hence some `q`-qubit state has `chi_delta >= C (1 - delta^2)^2
2^q / q^2`. For `delta = 0` the elementary version suffices: the set of
vectors of rank `< 2^q` is a finite union of proper subspaces, so a
generic vector has `chi = 2^q`.

(MT-2) Universality of `T` as a resource. Every `q`-qubit state is
prepared to error `4^{-q}` by a unitary Clifford+`T` circuit with
ancillas using `O(q 2^{q/2})` `T` gates (Low, Kliuchnikov, and
Schaeffer); Gosset, Kothari, and Wu improve this to `O(sqrt(2^q
log(1/eps)))` for error `eps`, which is optimal.

(MT-3) Transfer. For a unitary Clifford circuit `V` with `t` `T` gates,
`chi_delta(V|0>) <= chi_delta(T^{tensor t})`. Their proof replaces each
`T` gate by the injection gadget and, at each gadget measurement, keeps
the outcome that does not increase the approximate rank (both outcomes
have probability `1/2`, which is where the specific state `T` enters
for `delta > 0`; for `delta = 0` any outcome works and Pauli
postselection may be added freely, Lemma `lem:projections`).

Closing the argument: choose `q` with `c q 2^{q/2} <= m`, so `2^q >=
m^2 / (2 c^2 (2 log m + 1)^2)`, take the hard `q`-qubit state of (MT-1),
prepare it with `m` `T` gates by (MT-2), and apply (MT-3):
`chi_delta(T^{tensor m}) >= C (1 - delta^2)^2 2^q / q^2 = Omega(m^2 /
log^4 m)`, with `log^2 m` after the GKW improvement. The exact bound is
`chi >= chi_delta`.

The lemma the argument rests on is (MT-3), and the property of
`T^{tensor m}` it uses is that `T^{tensor m}` is a tensor power whose
factors are consumed one at a time by a gadget, which makes it a
universal resource for Clifford circuits with `m` non-Clifford gates.
The hard state is generic, not `T^{tensor m}`; nothing about the
structure of a stabilizer state against `T^{tensor m}` is used. The
argument is intrinsically lossy: it certifies `2^q / q^2` where the true
rank of the hard state is `2^q`, and it needs the rank of the resource
to be exponentially larger than the rank of what the resource prepares.

## 2. Running the mechanism on `D(n,k)`, step by step

Step A (transfer, PROVED). For every postselected map `Pi`, `chi(Pi
D(n,k)) <= chi(D(n,k))`. This is Lemma `lem:projections` item 3 applied
termwise. Consequently `chi(D(n,k)) >= sup chi(Pi D(n,k))` over all
postselected `Pi`, and this supremum is attained (take `Pi = I`), so
the MT route for a lower bound on `D(n,k)` is exactly: exhibit a
postselected map from `D(n,k)` to a state whose rank is already
certified.

Step B (a certified hard target, GAP). The states with certified
superlinear exact rank are: generic states of `q` qubits (rank `2^q`,
by dimension), `T^{tensor m}` (rank `Omega(m^2 / log^2 m)`, by the MT
argument, so ultimately again by dimension), and states obtained from
these by postselected maps. For `chi(D(n,2)) >= M` via a generic
target one needs a postselected map from `D(n,2)` onto a generic state
of `q = log2 M` qubits. Two facts constrain this.

Step B1 (PROVED). Any postselected image of `D(n,2)` on `q` qubits has
rank at most `chi(D(n,2)) <= (3/32) n^2 + o(n^2)` (Theorem
`thm:tile16`). So a generic image needs `2^q <= (3/32) n^2 + o(n^2)`,
that is `q <= 2 log2 n - 3.41 + o(1)`. An MT-type argument for
`D(n,2)` therefore has to be tight up to a constant factor, whereas the
mechanism as it exists loses polylogarithmic factors and, more to the
point, has an exponential gap between the rank of the resource and the
rank of the state it prepares. Nothing in the counting argument of
(MT-1) survives this: it says that most `q`-qubit states are hard, not
that a particular structured image of `D(n,2)` is.

Step B2 (PROVED, conditional obstruction to the `T`-extraction
variant). Suppose `c_T = lim m^{-1} log2 chi(T^{tensor m}) > 0` (the
magic-state conjecture in its weakest form). If a postselected map
sends `D(n,k)` to `T^{tensor m}` then `chi(T^{tensor m}) <= chi(D(n,k))
<= binom(n,k)`, so `m <= (k log2 n + O(1)) / c_T = O(log n)`; for
`k = 2` the record bound gives `m <= (2 log2 n - 3.4 + o(1)) / c_T`.
Hence, under the conjecture, no Clifford-plus-postselection protocol
extracts more than `O(log n)` magic states from one Dicke state at a
fixed layer, and the extractable magic states certify at most
`chi(T^{tensor O(log n)}) = O(log^2 n)` by the MT bound. The variant
"extract `T` states from `D(n,k)` and invoke MT" cannot give a
superlinear bound unless the magic-state conjecture is false.

Step C (the structured hard target, GAP). What remains of the MT route
is: find a postselected map from `D(n,2)` to a `q`-qubit state with
`q >= 2 log2 n - O(1)` whose exact rank is certified to be `Omega(2^q)`
by some means other than genericity. No such state family is known. The
only rank certificates available for structured states are the
`W`-state theorem (linear), the small exact cells, and the block
projection `chi(D(km,k)) >= chi(W_m^{tensor k})` of
`exact_dicke_transfer.tex`, which moves the problem to a tensor power
of `W` states; for that product no superlinear bound is known either,
and `chi(W_3^{tensor 2}) = 3 < 4` shows the rank is not multiplicative.

## 3. Precise point of failure

The MT mechanism is a resource-conversion argument, and `D(n,k)` at a
fixed layer is a poor resource: (i) it is one entangled state, not a
tensor power, so there is no gadget that consumes it one factor at a
time; (ii) its rank is polynomial, so the exponential slack the
mechanism needs between resource rank and target rank is absent (Step
B1); (iii) under the magic-state conjecture it cannot be converted into
more than `O(log n)` magic states (Step B2). The property of `T^{tensor
n}` that the argument uses, universality with exponential slack, is
exactly what `D(n,k)` lacks. Conversely, the property `D(n,k)` has and
`T^{tensor n}` lacks, an explicit sparse support with a combinatorial
description, is not used by any step of MT.

## 4. Partial results that are actually proved

Proposition 4.1 (bounded-dimension decompositions, PROVED). Let
`delta_{n,2} = sum_{j <= r} c_j s_j` with stabilizer states `s_j` whose
supports `A_j` have dimension `d_j <= d`. Then `r >= binom(n,2) /
binom(d+2, 2)`.

Proof. Every edge of `K_n` (weight-2 point) lies in some `A_j`, since
the left side is nonzero there. Fix `A` affine of dimension `d` and let
`G` be the graph of its weight-2 points, with `v` non-isolated vertices
and `c` components. A spanning forest of `G` has `v - c` edges whose
vectors `e_a + e_b` are linearly independent over `F_2` (a dependency
would be a cycle), so the affine span of these `v - c` points has
dimension `v - c - 1`, hence `v - c - 1 <= d`. Each component on `v_i`
vertices has at most `binom(v_i, 2)` edges, `sum_i (v_i - 1) = v - c <=
d + 1`, and `binom(v_i, 2)` is convex in `v_i`, so `|E(G)| <= binom(d +
2, 2)`, attained by one component on `d + 2` vertices. Summing over the
`r` terms covers all `binom(n,2)` edges.

Consequence: any decomposition of `D(n,2)` with `r < eps n^2` terms
contains a term of dimension at least `sqrt(1/eps) - 2`; the
difficulty sits entirely in terms of unbounded dimension, whose
off-layer amplitudes must cancel. This is the class where the exact
optimal decompositions live (`u_{6,0}, v_{6,0}` have dimension 5 on 6
qubits).

Proposition 4.2 (rank against coefficient norm, PROVED). Let `psi` be a
unit vector and `psi = sum_{j <= r} a_j s_j` with unit stabilizer
states `s_j`. Then

    r ||a||_2^2 >= 1 / F(psi),    and    ||a||_1 >= 1 / sqrt(F(psi)).

Proof. `1 = <psi|psi> = sum_j conj(a_j) <s_j|psi>`, so `1 <= ||a||_2
(sum_j |<s_j|psi>|^2)^{1/2} <= ||a||_2 sqrt(r F(psi))` by
Cauchy-Schwarz, and `1 <= ||a||_1 max_j |<s_j|psi>| <= ||a||_1
sqrt(F(psi))`.

For `D(n,k)` with `F(D(n,k)) <= C_k / binom(n,k)` (Lemma `lem:fidelity`
of `exact_dicke_transfer.tex`; `C_1 = 9/4`, `C_2 = 8`, `C_3 = 33.8`)
this reads `r ||a||_2^2 >= binom(n,k) / C_k`: every decomposition of
`D(n,2)` either has `Omega(n^2)` terms or has coefficient vector of
squared 2-norm `Omega(n^2 / r)`. This is the target-specific form of
the conditional criterion of `exact_dicke_transfer.tex`: with `G` the
Gram matrix and `b_i = <s_i|psi>`, `a = G^{-1} b` and `||a||_2^2 =
b^* G^{-2} b <= r F / lambda_min(G)^2`, so `lambda_min(G) >= c
r^{-beta}` implies `||a||_2^2 <= r^{1 + 2 beta} F / c^2` and the two
hypotheses give the same exponent `r = Omega(n^{k/(1 + beta)})`. The
second inequality is the known extent bound `xi(psi) >= 1/F(psi)`; it
shows the extent of `D(n,2)` is `Theta(n^2)`, which is already in the
September draft. For the `W` states the pairing decompositions have
`||a||_2 = 1` and `r = ceil(n/2)`, so the first inequality is tight up
to the constant `9/8` at `k = 1`.

What is not proved: any lower bound on `lambda_min(G)` or upper bound
on `||a||_2` for an arbitrary minimal decomposition of `D(n,k)`. The
discreteness of stabilizer overlaps (`|<s|s'>| in {0} cup {2^{-j/2}}`)
gives only `det G >= 2^{-O(nr)}`, hence `lambda_min >= 2^{-O(nr)}`,
which is useless here. GAP.

Proposition 4.3 (the PSV mechanism cannot exceed linear at any layer,
PROVED). The exact-rank lemma of Peleg, Shpilka, and Volk produces, from
a decomposition with `r` terms, an affine subspace `U` of dimension at
least `n - 3r` on which every linear phase and every support indicator
of the decomposition is constant, and then two points `y, z in U` with
`|y| <= 4r`, `|z| >= 2n/3 - 4r`, and equal quadratic phases, hence
`F(y) = F(z)`. For `F = delta_{n,k}` this is vacuous unless one of
`y, z` is in the layer and the other is not, and in any case the
construction needs `n - 3r > 0`, so it certifies nothing beyond
`r = Omega(n)`. The mechanism is a common-solution-space dimension
count and is linear by construction; this is the same barrier as
`prop:exponent` in `main.tex`.

## 5. Alternative routes tried

(R1) Dimension count on edge functions. Let `f_s` be the restriction of
a stabilizer state `s` to `Lambda_{n,2}`, a function on `E(K_n)`. A
decomposition gives `1_{E(K_n)} = sum c_j f_{s_j}` together with
`sum c_j s_j = 0` on every other layer. PROVED: the `f_s` span all of
`C^{E(K_n)}` (point masses are stabilizer states), so no dimension
count on the layer alone can work; the restriction to bounded
dimension (Proposition 4.1) is the only content extractable from the
layer alone. GAP: the off-layer cancellation constraints, which are
where the rank is decided, are not captured by any subspace of edge
functions we could identify; a formulation in which they become a rank
condition on a single matrix was not found.

(R2) Matrix rank. For a stabilizer state `s` with `0` in its support
and quadratic phase `i^{r(x)}` extended to `F_2^n`, the symmetric
matrix `M_s[a,b] = s(e_a + e_b)` factors as `M_s = D (-1)^B D` on the
edge mask of `s`, with `D` a diagonal unimodular matrix and `B` an
`F_2`-bilinear form (from `r(x + y) - r(x) - r(y) + r(0) = 2 B(x,y)`),
so `rank M_s <= 2^{rank_{F_2} B}` before masking. PROVED: `sum_j c_j
M_{s_j} = J - I` has rank `n`, giving `r >= n / max_j rank(M_{s_j})`.
GAP: a single term such as `|+>^{tensor n}` has `M_s = J - I` of rank
`n`, so the bound is `r >= 1`; the mask and the off-layer cancellation
would have to enter, and we found no matrix built from `D(n,2)` whose
rank is superlinear while every stabilizer term contributes bounded
rank.

(R3) Direct product. `c* > 0` iff `gamma(m,m) = chi(W_m tensor W_m) =
Omega(m^2)` (Theorem `thm:sandwich`), and more generally
`chi(D(km,k)) >= chi(W_m^{tensor k})`. PROVED: restricting one factor
gives `gamma(m,m) >= ceil(m/2)`; the projection-separation induction
run on `W_m tensor W_m` removes one term per Pauli projection at a cost
of `O(1)` qubits on one side and reproduces only linear bounds. GAP: a
tensor-product lower bound for stabilizer rank is not known for any
non-stabilizer pair; the known values `gamma(3,3) = 3 < 4` show
multiplicativity fails.

(R4) Higher-order Fourier analysis (Labib, arXiv:2107.10551, for
`T^{tensor n}`). Stabilizer states with full support are quadratic
phases, with Gowers `U^3` norm `1`; `T^{tensor n}` is a cubic phase with
exponentially small `U^3` norm. GAP for `D(n,2)`: the target is sparse
(density `binom(n,2) 2^{-n}`), so every Gowers norm of it is
exponentially small for the trivial reason of sparsity, and the
inverse-theorem machinery, which measures correlation with quadratic
phases in `L^2` on the whole cube, sees only that a sparse vector has
small norm; the exact identity on the off-layer points is invisible to
it. Not pursued further.

(R5) The Gram criterion of `exact_dicke_transfer.tex`, measured on the
decompositions we hold (next section). It is not a proof route by
itself; it converts the problem into a conditioning statement about
minimal decompositions.

## Conditioning of known optimal decompositions

Numerics, from `proofs/conditioning_of_decompositions.py` (stabrank
`.venv`). For each decomposition `psi = sum_j a_j s_j` into unit
stabilizer states the script reports `lambda_min` and `lambda_max` of
the Gram matrix `G = (<s_i|s_j>)`, the condition number, the shares
`|(U^* b)_k|^2 / lambda_k` of the identity `1 = b^* G^{-1} b` on the
eigenvalues of `G` in ascending order (`b_i = <s_i|psi>`, `G = U diag
U^*`), `b^2 = sum_i |<s_i|psi>|^2`, the largest single overlap `max_i
|<s_i|psi>|^2`, and `a^2 = ||a||_2^2`. Every decomposition was rebuilt
from its formula or witness file and checked to reproduce the target
(residual below `1e-9`). The board orbits are `qubit_H` (the H-type
state, Clifford equivalent to the paper's `T`) and `qubit_T` (the
Bravyi and Kitaev face state); every board cell listed is exact
(matching lower-bound file on `origin/main`) except the historical
rank-7 entry. These are numbers at `r <= 7` and prove nothing about
asymptotics.

| decomposition | r | status | lambda_min | lambda_max | cond | share of lambda_min | shares (ascending lambda) | b^2 | max b_i^2 | a^2 |
|---|---|---|---|---|---|---|---|---|---|---|
| W_3 (u,v symmetric) | 2 | optimal, chi = 2 | 0.5000 | 1.5000 | 3.00 | 0.000 | 0.000 1.000 | 1.5000 | 0.7500 | 0.6667 |
| W_3 (pair + point) | 2 | optimal, chi = 2 | 1.0000 | 1.0000 | 1.00 | 0.667 | 0.667 0.333 | 1.0000 | 0.6667 | 1.0000 |
| W_4 (pairs) | 2 | optimal, chi = 2 | 1.0000 | 1.0000 | 1.00 | 0.500 | 0.500 0.500 | 1.0000 | 0.5000 | 1.0000 |
| W_5 (pairs + point) | 3 | optimal, chi = 3 | 1.0000 | 1.0000 | 1.00 | 0.400 | 0.400 0.400 0.200 | 1.0000 | 0.4000 | 1.0000 |
| W_5 (u,v symmetric) | 3 | optimal, chi = 3 | 0.5000 | 1.2500 | 2.50 | 0.833 | 0.833 0.042 0.125 | 0.6250 | 0.3125 | 1.8000 |
| W_6 (pairs) | 3 | optimal, chi = 3 | 1.0000 | 1.0000 | 1.00 | 0.333 | 0.333 0.333 0.333 | 1.0000 | 0.3333 | 1.0000 |
| W_7 (pairs + point) | 4 | optimal, chi = 4 | 1.0000 | 1.0000 | 1.00 | 0.286 | 0.286 0.286 0.286 0.143 | 1.0000 | 0.2857 | 1.0000 |
| W_8 (pairs) | 4 | optimal, chi = 4 | 1.0000 | 1.0000 | 1.00 | 0.250 | 0.250 0.250 0.250 0.250 | 1.0000 | 0.2500 | 1.0000 |
| D(4,2) | 2 | optimal, chi = 2 | 0.5000 | 1.5000 | 3.00 | 0.750 | 0.750 0.250 | 0.7500 | 0.7500 | 1.6667 |
| D(5,2) | 2 | optimal, chi = 2 (unique) | 0.7500 | 1.2500 | 1.67 | 0.000 | 0.000 1.000 | 1.2500 | 0.6250 | 0.8000 |
| D(6,2) | 3 | optimal, chi = 3 (unique) | 0.7500 | 1.2500 | 1.67 | 0.625 | 0.625 0.000 0.375 | 0.9375 | 0.4687 | 1.1333 |
| D(6,3) | 2 | optimal, chi = 2 | 0.7500 | 1.2500 | 1.67 | 0.000 | 0.000 1.000 | 1.2500 | 0.6250 | 0.8000 |
| D(7,3) | 3 | optimal, chi = 3 (unique) | 0.8750 | 1.2500 | 1.43 | 0.072 | 0.072 0.345 0.583 | 1.0938 | 0.5469 | 0.9429 |
| D(8,4) | 3 | optimal, chi = 3 (unique) | 0.8750 | 1.2500 | 1.43 | 0.104 | 0.104 0.313 0.583 | 1.0938 | 0.5469 | 0.9429 |
| D(7,2) (rank 6 witness) | 6 | best known 6, chi in {5, 6} | 0.7500 | 1.2500 | 1.67 | 0.446 | 0.446 0.000 0.095 0.095 0.095 0.268 | 0.9554 | 0.3348 | 1.0952 |
| D(8,3) (rank 6 witness) | 6 | best known 6, chi in {5, 6} | 0.6464 | 1.3536 | 2.09 | 0.677 | 0.677 0.000 0.000 0.000 0.000 0.323 | 0.8750 | 0.4375 | 1.2857 |
| D(8,2) (rank 7 witness) | 7 | best known 7, chi in {5, 6, 7} | 0.7500 | 1.2500 | 1.67 | 0.335 | 0.335 0.000 0.143 0.143 0.143 0.036 0.201 | 0.9665 | 0.2511 | 1.0714 |
| qubit_H m=2 rank 2 | 2 | optimal, chi = 2 | 1.0000 | 1.0000 | 1.00 | 0.500 | 0.500 0.500 | 1.0000 | 0.5000 | 1.0000 |
| qubit_H m=3 rank 3 | 3 | optimal, chi = 3 | 0.5000 | 1.5000 | 3.00 | 0.146 | 0.146 0.854 0.000 | 0.9268 | 0.6219 | 1.1464 |
| qubit_H m=4 rank 4 | 4 | optimal, chi = 4 | 0.6464 | 1.3536 | 2.09 | 0.471 | 0.471 0.250 0.250 0.029 | 0.8437 | 0.2812 | 1.2500 |
| qubit_H m=5 rank 6 | 6 | optimal, chi = 6 | 0.2993 | 1.9409 | 6.49 | 0.124 | 0.124 0.525 0.284 0.055 0.001 0.010 | 0.5728 | 0.2599 | 2.1464 |
| qubit_H m=6 rank 6 | 6 | optimal, chi = 6 (QPG cat) | 0.7500 | 1.2500 | 1.67 | 0.422 | 0.422 0.422 0.000 0.000 0.078 0.078 | 0.8281 | 0.1914 | 1.2500 |
| qubit_H m=6 rank 7 | 7 | non-optimal historical rank 7 (BSS) | 0.2776 | 1.8272 | 6.58 | 0.240 | 0.240 0.188 0.219 0.066 0.035 0.000 0.252 | 0.9473 | 0.3867 | 1.6250 |
| qubit_T m=2 rank 2 | 2 | optimal, chi = 2 | 0.5000 | 1.5000 | 3.00 | 0.500 | 0.500 0.500 | 1.0000 | 0.5000 | 1.3333 |
| qubit_T m=3 rank 3 | 3 | optimal, chi = 3 | 0.3170 | 1.5000 | 4.73 | 0.333 | 0.333 0.667 0.000 | 0.8943 | 0.4906 | 1.6151 |
| qubit_T m=4 rank 3 | 3 | optimal, chi = 3 | 0.7500 | 1.5000 | 2.00 | 0.789 | 0.789 0.211 0.000 | 0.7500 | 0.2500 | 1.3333 |
| qubit_T m=5 rank 6 | 6 | optimal, chi = 6 | 0.7500 | 1.5000 | 2.00 | 0.334 | 0.334 0.232 0.320 0.114 0.000 0.000 | 0.7500 | 0.1972 | 1.3333 |
| qubit_T m=6 rank 6 | 6 | optimal, chi = 6 (products) | 0.3750 | 2.2500 | 6.00 | 0.276 | 0.276 0.224 0.000 0.161 0.339 0.000 | 0.7500 | 0.1250 | 1.7778 |

`lambda_min` against `r`, with the scales `r^{-1}`, `r^{-3/2}`,
`r^{-2}`:

| r | decompositions | lambda_min range | r^-1 | r^-3/2 | r^-2 |
|---|---|---|---|---|---|
| 2 | W_3 (two), W_4, D(4,2), D(5,2), D(6,3), H m=2, T m=2 | 0.50 to 1.00 | 0.500 | 0.354 | 0.250 |
| 3 | W_5 (two), W_6, D(6,2), D(7,3), D(8,4), H m=3, T m=3, T m=4 | 0.32 to 1.00 | 0.333 | 0.192 | 0.111 |
| 4 | W_7, W_8, H m=4 | 0.65 to 1.00 | 0.250 | 0.125 | 0.063 |
| 6 | D(7,2), D(8,3), H m=5, H m=6, T m=5, T m=6 | 0.30 to 0.75 | 0.167 | 0.068 | 0.028 |
| 7 | D(8,2), H m=6 (rank 7) | 0.28 to 0.75 | 0.143 | 0.054 | 0.020 |

Reading. On every decomposition we hold, `lambda_min >= 0.28` and the
condition number is at most `6.6`; the smallest values occur at the
largest ranks (`H m=5`, `T m=3`, `T m=6`, and the non-optimal `H m=6
rank 7`), but `r <= 7` cannot separate `beta = 0` from any `beta`. The
one infinite family with known optimal decompositions, the `W_n`
pairings, is orthonormal (`lambda_min = 1`, `a^2 = 1`), so `beta = 0`
there, and at `k = 1` the criterion with `beta = 0` predicts `Omega(n)`,
the true order. The Dicke witnesses with cancelling symmetric terms
(`u`, `v`, and an endpoint) have `lambda_min in [0.5, 0.875]` with no
trend in `n`. The share of `lambda_min` ranges from `0` to `0.83`, so
the target-specific quantity `b^* G^{-1} b` is not systematically
carried by the small eigenvalues; `a^2` stays in `[0.67, 2.15]`
throughout. Plainly: the evidence is consistent with `lambda_min >= c
r^{-beta}` for `beta = 0` and says nothing against `beta < 3/2`; it is
equally consistent with any decay that starts beyond `r = 7`. Nothing
here is evidence about asymptotics, and it should not be quoted as
such.

## Verdict per target, and the two routes weighed

Target (a), `chi(D(n,2)) = Omega(n^2)`: not proved. Best proved lower
bounds remain linear (`ceil((n-1)/2)` from `thm:linear`, `5` at `n =
7`). The precise gap is Step B and Step C of Section 2: no postselected
image of `D(n,2)` with certified rank `omega(n)` is known, and under
the magic-state conjecture none can be a tensor power of `T` of
superlogarithmic size.

Target (b), `chi(D(n,3)) = omega(n^2)`: not proved, same gap; via the
transfer theorem it would give `chi(T^{tensor m}) = omega(m^2)`, and
via the block projection it would follow from `chi(W_m^{tensor 3}) =
omega(m^2)`, which is also open.

MT-mechanism route: dead at a fixed layer for structural reasons
(Section 3), one of them conditional on the magic-state conjecture and
the others unconditional statements about what the mechanism can
certify. It should not be pursued for `D(n,k)`.

Conditioning route: not a proof, but it is a correct reduction (the
criterion is proved) to a quantitative statement about minimal
decompositions, `lambda_min(G) >= c r^{-beta}` or equivalently
`||a||_2^2 <= c' r^{beta}` (Proposition 4.2), with `beta < 1/2` at `k =
3` enough for target (b). Its two merits: it is falsifiable cell by
cell as the exact table grows (a single optimal decomposition with
`lambda_min` far below `r^{-3/2}` would kill it at that `k`), and the
hypothesis is about the geometry of stabilizer tuples containing the
target in their span, where the discreteness of overlaps and the layer
structure can be brought to bear. Its risk is that proving conditioning
for an unknown optimal decomposition is a statement about all
`r`-tuples of stabilizer states whose span contains `D(n,k)`, which is
the original problem in different clothes unless some rounding or
sparsification argument shows that a badly conditioned decomposition
can be replaced by a well-conditioned one with `poly(r)` terms. On the
evidence available (all known optimal decompositions well conditioned,
the `W` family orthonormal, no counterexample at `r <= 7`) the
conditioning route is the one worth further work, and the concrete
next step is to test it where it can fail: compute `lambda_min` and
`a^2` for every minimal decomposition in the `D(7,2)` rank-5 exclusion
data if that cell closes at `5`, and for the full list of `W_n` minimal
decompositions (`102` term sets at `n = 5`), to see whether any optimal
decomposition is badly conditioned at all.
