# Review of `exact_dicke_transfer.tex`, a tighter constant, and the literature

Private, 2026-09-30. Reviewed version: `exact_dicke_transfer.tex` at commit
`5039fca` (the relabeling of its two closing paragraphs relative to
`4b3b49a` changes no mathematics). Companion script:
`check_reduction_review.py` (run with the stabrank `.venv` python; it needs
numpy). Notation as in `main.tex`:
`D(n,k)` is the Dicke state, `chi` the exact stabilizer rank, `T` the
magic state `|0> + e^{i pi/4}|1>`, `w = e^{i pi/4}`, `h(n)` the number of
ones in the binary expansion of `n`.

## 1. Line-by-line verification of the Codex note

Verdict: every statement in `exact_dicke_transfer.tex` is correct as
stated, and the proofs are complete. Details, in the order of the file.

Theorem (transfer), statement. `L = ceil(log2 n)`, `N = 2^L`,
`M(n) = 14(2N - L - 2)`. Since `N < 2n` for every `n >= 1`,
`M(n) < 28N <= 56n`. At `n = 1`: `L = 0`, `N = 1`, `M = 0`, and
`chi(D(1,k)) = 1 = chi(T^{tensor 0})`. Correct. The asymptotic clauses
follow from monotonicity of `chi(T^{tensor m})` in `m` (restrict one `T`
factor to `|0>`), as the proof says.

Lemma (weight). The full adder `(a, b, c, 0) -> (a, b, c, p, q, s, c')`
with `p = a xor c`, `q = b xor c`, `s = a xor b xor c`,
`c' = c xor pq` has `c' = c xor (a xor c)(b xor c) = ab xor ac xor bc =
MAJ(a, b, c)`, so `a + b + c = s + 2c'`; one Toffoli, four fresh wires,
inputs retained. A ripple addition of two `j`-bit words with a fresh zero
carry-in uses `j` such adders. In the balanced tree on `N` padded inputs,
level `j` (for `j = 1, ..., L`) performs `N/2^j` additions of `j`-bit
words, so the forward Toffoli count is `A = sum_{j=1}^{L} j N/2^j =
2N - L - 2`, which the closed form of `sum j 2^{-j}` confirms. Copying
the root word by CNOTs and reversing the tree returns every temporary
wire to zero; `2A < 4N <= 8n`. Correct. The number of wires is `O(n)`.

Proof of the theorem. `H^{tensor n}` gives `2^{-n/2} sum_x |x>`; the
clean weight circuit gives `2^{-n/2} sum_x |x>|w(x)>|0^a>`; the
`Z`-postselection of the `L + 1` weight wires onto the binary string of
`k` leaves `2^{-n/2} sum_{|x| = k} |x>|k>|0^a>`, nonzero. The identity
`4abc = a + b + c - (a xor b) - (a xor c) - (b xor c) + (a xor b xor c)`
holds on all eight bit triples (also checked by the Codex script), so
`CCZ = w^{4abc}` is seven `T^{+-1}` phases on parities that CNOTs compute
and uncompute in place, and `H` on the target turns `CCZ` into Toffoli.
The injection identity `(I tensor <0|) CNOT (|psi> tensor |T>) =
2^{-1/2} T|psi>` holds for every joint state of the control with the
rest of the register (by linearity in `|psi>`), and `S^dagger |T>` is
the resource for `T^dagger` because `-i w = w^{-1}`. So the whole map
is a composition of Clifford unitaries and Pauli (`Z`) projections
applied to `|0...0> tensor T^{tensor M}`; Lemma `lem:projections` of
`main.tex`, item 3, applied termwise to a minimal decomposition of
`T^{tensor M}` tensored with the stabilizer ancillas, gives a
decomposition of `D(n,k) tensor |k>|0...0>` with at most
`chi(T^{tensor M})` terms, and restricting the ancilla coordinates gives
`chi(D(n,k)) <= chi(T^{tensor M})`. Correct.

Scope paragraph. Correct: the success probability `binom(n,k) 2^{-n}` is
irrelevant to exact rank and fatal for constant-error approximate rank.

Lemma (fidelity). For a unit stabilizer state with `d`-dimensional
affine support `A`, an information set of `d` coordinates makes the
projection injective on `A`, and weight-`k` points project to strings of
weight at most `k`, so `|A cap Lambda_k| <= sum_{j <= min(k,d)}
binom(d,j)`, and `|<s|D(n,k)>|^2 <= 2^{-d} |A cap Lambda_k|^2 /
binom(n,k) <= C_k / binom(n,k)` with `C_k = sup_d 2^{-d} (sum_{j <= k}
binom(d,j))^2 < infinity`. A weight-`k` basis vector gives `F >=
1/binom(n,k)`. Correct; numerically `C_1 = 9/4`, `C_2 = 8`, `C_3 =
93^2/256 = 33.8`.

Proposition (conditional criterion). With `b_i = <s_i|D>`, `D = sum a_i
s_i`, `a = G^{-1} b`, one has `1 = ||D||^2 = a^* G a = b^* G^{-1} b <=
||b||^2 / lambda_min(G) <= r F / lambda_min(G)`. With `lambda_min >= c
r^{-beta}` and `F <= C_k / binom(n,k)` this is `r^{1 + beta} >= c
binom(n,k)/C_k`, so `r = Omega(n^{k/(1+beta)})`; `3/(1+beta) > 2` iff
`beta < 1/2`, `5/(1+beta) > 2` iff `beta < 3/2`. Correct. (The
hypothesis is about the existence of one well-conditioned optimal
decomposition; see `lower_bound_attempt.md` for why that is the crux
and for an equivalent coefficient-norm form.)

Block projection. On the weight-`k` layer of `km` qubits, `k` blocks of
odd weight and total weight `k` force weight exactly `1` per block, so
`prod_j (I - Z_{B_j})/2` maps `D(km,k)` to `sqrt(m^k / binom(km,k))
W_m^{tensor k}`, and `chi(D(km,k)) >= chi(W_m^{tensor k})` by Lemma
`lem:projections`. Correct; it generalizes `prop:bipartite`.

Script. `check_exact_dicke_transfer.py` builds exactly the circuit of
the lemma, checks the entire wire state (input preservation, weight
bits, and zero temporaries) on all `2^n` inputs for `n <= 12`, and
asserts the Toffoli count `2(2N - L - 2)` and `7 x count < 56 n`.
Correct and consistent with the text.

Two remarks that are not errors in the theorem but matter for the
constant. First, the sentence "Cleaning the tree before postselection
is essential: otherwise the intermediate sums could remain entangled
with the data" is false in the postselected model the note already
uses: an `X`-basis postselection of a garbage wire erases it for any
input (Lemma A below). This halves the Toffoli count. Second, the
seven-`T` Toffoli is the unitary count; with postselection a Toffoli
costs four `T` states (Lemma C below, the construction that Bravyi and
Gosset already use in their simulator with one postselection bit per
Toffoli). Together the constant `56` becomes `4`, and the adder tree can
be replaced by a carry-save tree with `n - h(n)` adders (Lemma B).

## 2. The tightened bound

Theorem. For every `n >= 1` and `0 <= k <= n`,

    chi(D(n,k)) <= chi(T^{tensor 4(n - h(n))}) <= chi(T^{tensor (4n - 4)}),

and with the unitary seven-`T` Toffoli in place of Lemma C,
`chi(D(n,k)) <= chi(T^{tensor 7(n - h(n))})`. The exponent `4(n - h(n))`
is the number of `T` states consumed by a fixed Clifford circuit with
Pauli postselections that maps `|0...0> tensor T^{tensor 4(n - h(n))}` to
a nonzero multiple of `D(n,k) tensor (computational basis state)`.
Consequently `chi(D(n,k)) = omega(n^2)` for a fixed `k` gives
`chi(T^{tensor m}) = omega(m^2)`, and `Omega(n^{2 + eps})` transfers to
`Omega(m^{2 + eps})` with the constant `4^{-(2 + eps)}`.

The proof has three lemmas. Throughout, "postselected" means that the
map is a composition of Clifford unitaries and projectors `(I + P)/2`
onto `+1` eigenspaces of Hermitian Pauli operators `P`, so that by
Lemma `lem:projections` item 3 the rank of the image is at most the
rank of the input; normalization is ignored.

Lemma A (garbage erasure). Let `Phi = sum_x psi(x) |o(x)> tensor |g(x)>`
with `g(x) in {0,1}` a wire and `o(x)` the remaining wires (any
functions of `x`). Then `(I tensor (I + X)/2) Phi = sum_x psi(x) |o(x)>
tensor (|0> + |1>)/2 = Phi' tensor |+>/sqrt 2` with `Phi' = sum_x
psi(x)|o(x)>`.

Proof. `(I + X)/2 |g> = (|g> + |1 - g>)/2 = (|0> + |1>)/2` for both
values of `g`. Linearity in `x` gives the claim. No condition on `g` is
needed; in particular `g` may be a nonlinear function of `x`. (Outcome
`-` would instead leave the phase `(-1)^{g(x)}`, which is why the
unitary model needs an uncompute step and the postselected model does
not.)

Lemma B (carry-save weight circuit). For every `n >= 1` there is a
circuit of CNOT and Toffoli gates on `n` data wires and `O(n)` fresh
zero wires that leaves the data wires untouched, uses exactly `n - h(n)`
Toffoli gates, and produces `l = bitlength(n)` designated wires whose
values are the binary digits of `|x|`, the remaining fresh wires holding
arbitrary functions of `x`.

Proof. Copy `x` into `n` fresh wires by CNOTs. Maintain bags `B_j` of
wires whose value currently carries weight `2^j`; initially `B_0` holds
the `n` copies. The invariant is that `sum_j 2^j (sum of values in
B_j) = |x|`. Two gadgets preserve it. A full adder takes three wires
`a, b, c` of `B_j` and a fresh wire `d`, applies CNOT(c, a), CNOT(c, b),
Toffoli(a, b, d), CNOT(c, d), CNOT(a, c), CNOT(b, c), and produces
`(a xor c, b xor c, a xor b xor c, MAJ(a, b, c))` on `(a, b, c, d)`,
which is checked on the eight triples (the first two CNOTs give `p, q`,
the Toffoli and the third CNOT give `c xor pq = MAJ`, the last two give
`c xor p xor q = a xor b xor c`); the sum wire `c` stays in `B_j`, `d`
joins `B_{j+1}`, and `a, b` become garbage. A half adder takes two wires
`a, b` of `B_j` and a fresh `d`, applies Toffoli(a, b, d), CNOT(a, b),
producing `(a, a xor b, ab)`; `b` stays in `B_j`, `d` joins `B_{j+1}`,
`a` is garbage. Process the levels `j = 0, 1, ...` in order: at level
`j`, apply full adders while `|B_j| >= 3`, then a half adder if `|B_j| =
2`; the single surviving wire of `B_j` is the digit `2^j`. Let `m_j =
|B_j|` when level `j` starts, so `m_0 = n`. A full adder lowers `m_j` by
two and a half adder by one, ending at `1`, so level `j` uses `(m_j - 1
- e_j)/2` full adders and `e_j` half adders, where `e_j = 1` if `m_j` is
even and `0` if odd, and it sends `(m_j - 1 - e_j)/2 + e_j = floor(m_j
/ 2)` carries to level `j + 1`. Hence `m_j = floor(n / 2^j)`, the
levels with `m_j >= 1` are `j < l`, and `e_j = 1` exactly when the
`j`-th binary digit of `n` is `0`. A full adder lowers the total number
of wires held in the bags by one and a half adder leaves it unchanged,
and that total goes from `n` to `l`, so the number of full adders is
`n - l`; the number of half adders is `sum_{j < l} e_j = l - h(n)`; the
Toffoli count is `n - l + l - h(n) = n - h(n)`. The invariant shows that
the `l` surviving wires are the binary digits of `|x|`, and `|x| <= n <
2^l` is representable. The data wires are only used as CNOT controls.

(In the model of CNOT and Toffoli gates with free garbage, `n - h(n)`
is optimal for computing all binary digits of `|x|`, since the
multiplicative complexity of the Hamming weight over `F_2` is
`n - h(n)`, a result of Boyar and Peralta. Computing only the indicator
of the layer `k` might be cheaper; we did not pursue it.)

Lemma C (postselected Toffoli, four `T` states). There is a Clifford
circuit with three Pauli `Z`-projections and one Pauli `X`-projection
that maps `|psi>_{abc} tensor |T>^{tensor 4}` to a nonzero multiple of
`(Toffoli |psi>)_{abc} tensor |+> tensor |000>` for every three-qubit
`|psi>`.

Proof. Let `g` be the first `T` ancilla, `|T> = |0> + w|1>` unnormalized,
and write the input as `sum_{a,b,c,t} psi(a,b,c) w^t |a,b,c>|t>_g`.
Apply CNOT(a, g), CNOT(b, g), CNOT(g, a), CNOT(g, b). Tracking the bits,
`g` holds `u = t xor a xor b`, `a` holds `t xor b`, `b` holds `t xor a`.
Apply `T^dagger` on `a`, `T^dagger` on `b`, and `T` on `g`, each by the
injection gadget on one of the remaining three `T` ancillas (`T^dagger =
S^dagger T`, so a `T` injection followed by the Clifford `S^dagger`);
the phase acquired is `w^{-(t xor b) - (t xor a) + (t xor a xor b)}`.
Apply CNOT(g, a), CNOT(g, b), which restore `a` and `b`. Using
`x xor y = x + y - 2xy` and `x xor y xor z = x + y + z - 2(xy + yz +
xz) + 4xyz` as integers, the total exponent is

    t - (t xor b) - (t xor a) + (t xor a xor b) = -2ab + 4abt,

so the state is `sum psi(a,b,c) i^{-ab} |a,b,c> tensor sum_t
(-1)^{abt}|t xor a xor b>_g`. Substituting `u = t xor a xor b` and
noting `abt = abu` (if `ab = 1` then `a = b = 1` and `u = t`; if `ab =
0` both vanish), the `g` factor is `|0> + (-1)^{ab}|1>`, which `H` maps
to `sqrt 2 |ab>`, and `S` on `g` then contributes `i^{ab}`, cancelling
`i^{-ab}`. So after `H_g S_g` the state is `sqrt 2 sum psi(a,b,c)
|a,b,c>|ab>_g tensor |000>` on the three used gadget ancillas. Apply
CNOT(g, c) to get `sqrt 2 sum psi(a,b,c) |a,b,c xor ab>|ab>_g`, and
finally `(I + X)/2` on `g`, which by Lemma A leaves
`2^{-1/2} (Toffoli psi) tensor |+>_g tensor |000>`. Four `T` states were
consumed: `g` itself and one per injection. (The unitary part of this
circuit is the temporary-AND construction; the postselected erasure of
`g` replaces its measurement-and-correction.)

Proof of the theorem. Start from `|0>^{tensor n}` on the data wires, all
fresh wires in `|0>`, and `4(n - h(n))` copies of `T`. Apply
`H^{tensor n}`, the CNOT copy, and the carry-save circuit of Lemma B
with each of its `n - h(n)` Toffolis realized by Lemma C. The result is
a nonzero multiple of `sum_x |x> tensor |G(x)> tensor |w(x)> tensor
(stabilizer ancillas)`, where `w(x)` occupies the `l` digit wires and
`G(x)` the garbage wires. Project the digit wires onto the binary
digits of `k` (`Z`-projections), which keeps exactly the `x` of weight
`k`, then project every garbage wire onto `|+>` (Lemma A, one
`X`-projection per wire). The output is a nonzero multiple of `D(n,k)
tensor |+...+> tensor |k> tensor (the gadget ancillas in |0> and |+>)`.
The whole map is postselected in the sense above, so
`chi(D(n,k) tensor (stabilizer)) <= chi(|0...0> tensor T^{tensor
4(n-h(n))}) <= chi(T^{tensor 4(n - h(n))})`, and restricting the ancilla
coordinates to their basis values gives `chi(D(n,k)) <= chi(T^{tensor
4(n - h(n))})`. Monotonicity in the exponent gives the `4n - 4` form,
since `h(n) >= 1`. With the unitary seven-`T` Toffoli of the Codex note
in place of Lemma C the count is `7(n - h(n))`.

Checks (`check_reduction_review.py`). Part 1 builds the Lemma B circuit
for `n <= 12`, verifies on all `2^n` inputs that the digit wires hold
`|x|` and the data wires are unchanged, and asserts the count `n -
h(n)`. Part 2 runs Lemma C on random three-qubit inputs as a
seven-qubit state-vector computation with the projections applied as
written, and confirms the output is the Toffoli image times `|+>|000>`
up to a nonzero scalar. Part 3 simulates the whole Toffoli-level
construction (Hadamards, copy, carry-save tree, `Z`-postselection to
`k`, `X`-postselection of every garbage wire) for `n <= 7` and every
`k`, and confirms the output is a nonzero multiple of `D(n,k) tensor
|+...+> tensor |k>`. These are finite checks; the proofs above are the
argument.

Comparison. Codex: `14(2N - L - 2) < 56n` `T` states (`2N - L - 2`
ripple adders, doubled for uncompute, seven `T` each). Here: `4(n -
h(n)) <= 4n - 4` (carry-save adders, no uncompute, four `T` each). For
`n = 8`: `14 x 22 = 308` against `4 x 7 = 28`. We do not know whether
four `T` states per postselected Toffoli is optimal; a three-`T`
construction would give `3(n - h(n))`.

## 3. What the literature already states

The general principle, "the exact stabilizer rank of the output of a
Clifford circuit with `t` `T` gates is at most `chi(T^{tensor t})`", is
in print and its ingredients are older than the rank itself.

- Bravyi and Gosset, arXiv:1601.07601. Their simulation algorithm rests
  on the postselected gadget identity `U|0^n> = 2^{t/2} (I tensor
  <0^t|) V (|0^n> tensor |A>^{tensor t})` with `V` Clifford (their
  discussion around the `T`-gate gadget figure: postselecting outcome
  `0` in every gadget removes the classically controlled `S` gates, and
  the postselection probability is `2^{-t}`). The rank inequality is
  not written as a lemma there, but it is exactly what makes the
  algorithm work: a stabilizer decomposition of `A^{tensor t}` is pushed
  through `(I tensor <0^t|) V` term by term. The same paper, in a
  remark in the main text and in the appendix on the hidden-shift
  benchmarks, uses the four-`T` Toffoli gadget of Jones
  with the measurement replaced by one postselection bit, that is,
  precisely the four-`T`-state postselected Toffoli of Lemma C.
- Bravyi, Browne, Calpin, Campbell, Gosset, and Howard,
  arXiv:1808.00128. The gadget-based section states the identity for a
  circuit with diagonal non-Clifford gates and magic states `|Psi>` and
  then writes "the output state `U|0^n>` of interest has exact
  stabilizer rank equal to that of the magic state `Psi`, i.e.
  `chi(U|0^n>) = chi(Psi)`", justified by pushing a decomposition of
  `Psi` through the postselected Clifford. The justification proves only
  `<=`, and equality is false in general (two `T` gates on one qubit
  make the Clifford `S`, output rank `1`, while `chi(T^{tensor 2}) =
  2`). So the principle is stated there, with an overclaim in the
  direction we do not use.
- Mehraban and Tahmasbi, arXiv:2305.10277. Their lemma on approximate
  stabilizer rank and quantum circuits states `chi_delta(V|0>) <=
  chi_delta(T^{tensor k})` for a unitary Clifford circuit `V` with `k`
  `T` gates, with a proof that handles the gadget measurement by a
  balanced-outcome lemma rather than by postselection; `delta = 0` is
  the exact rank. This is the only place among the four where the
  inequality is a numbered statement with a proof. Their model has no
  Pauli postselection inside `V`; the extension to postselected
  circuits is Lemma `lem:projections` item 3 and is immediate. (Their
  later remark that "a Toffoli gate can be produced exactly using four
  Clifford gates and two `T` gates" is a misstatement; the unitary
  count is seven and the postselected count four.)
- Gosset, Kothari, and Wu, arXiv:2411.04790. They do not state a rank
  inequality. What they prove about `T`-count is: every `n`-qubit state
  is prepared to error `eps` by a unitary Clifford+`T` circuit with
  ancillas returned to zero using `O(sqrt(2^n log(1/eps)) + log(1/eps))`
  `T` gates, and this is optimal even for adaptive circuits with
  measurements, by a counting argument over the canonical form of
  Clifford circuits with Pauli postselection consuming `t` magic
  states (the form due to Beverland, Campbell, Howard, and
  Kliuchnikov). Their footnote in the applications section combines
  their upper bound with the Mehraban and Tahmasbi transfer to shave
  two logarithms: `chi_delta(T^{tensor m}) = Omega(m^2 / log^2 m)` for
  constant `delta`. That is why `main.tex` cites the pair for the
  `Omega(n^2 / log^2 n)` figure; Mehraban and Tahmasbi alone give
  `m^2 / log^4 m`. The model of "Clifford circuit with Pauli
  postselection acting on `|0^n>|T>^{tensor t}|0^a>`" that our
  construction lives in is their Definition of a postselected circuit.

Folklore versus print versus new. The inequality `chi(output) <=
chi(T^{tensor t})` is folklore since 2016 and in print with proof since
2023 (Mehraban and Tahmasbi), and its postselected form is a one-line
extension using Lemma `lem:projections`. The four-`T` postselected
Toffoli is in Bravyi and Gosset. The application to Dicke layers, the
explicit constant, the observation that garbage needs no uncompute
under postselection, and the consequence that a superquadratic bound at
any fixed layer beats the Mehraban and Tahmasbi bound for the exact
rank of the magic state, are not in these papers. No prior statement
about the stabilizer rank or `T`-count of Dicke states beyond what
`main.tex` already cites was found in the four sources.
