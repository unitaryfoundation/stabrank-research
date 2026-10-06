# The constants of the universality theorem

Date: 2026-10-04. Scope: Theorem `thm:universal` of
`writeup/dicke-proxy/paper/main.tex`, which states
`c_T/3 <= c_psi <= 4(2^d - 1) c_T` for every non-stabilizer state on `d`
qubits, together with `thm:transfer`, `thm:converse`, and Note 1d.

Result in one line: no constant of the theorem in its `T`-referenced
form is improved. Both conversions between the CCZ state and the magic
state that the constants rest on are optimal among exact postselected
maps, and the smallest multi-copy shortcuts are excluded by exhaustive
search. Restating the theorem with the CCZ state as reference gives
`c_ccz/6 <= c_psi <= (2^d - 1) c_ccz` with `2 c_T <= c_ccz <= 4 c_T`,
which is the cleaner statement. The lower bound extends verbatim to
states on a growing number of qubits.

Files:

- `universality_constants.tex` / `.pdf`: the note with complete proofs
  in the paper's notation (canonical form lemma, the two optimality
  corollaries, the six-copy proposition, the CCZ-referenced theorem,
  the small-layer facts, the growing-`d` remark).
- `one_loss_search.py`: exhaustive one- and two-loss searches over
  Pauli projections with Pauli-spectrum comparison; logs
  `search_w6.log`, `search_ccz2.log`, `search_dicke.log`.
- `exact_checks.py`: exact arithmetic over `Q(omega)` for the CCZ
  injection identity, the Pauli spectra of `T`, `ccz`, `w6`, the mod-8
  Fourier identity, and the nullities; log `exact_checks.log`.
- `n4_witnesses.py`: exact verification of the two `n = 4` witnesses
  (`d_{4,1}` and `d_{4,2}` from four magic states); log
  `n4_witnesses.log`.

## The tool: canonical form of a postselected map

Lemma 1 of the note. For any postselected map `Pi` and input `psi` with
`Pi psi != 0` there are an abelian group `G` of Hermitian Pauli
operators on the qubits of `psi`, commuting with `Stab(psi)` and meeting
`+-Stab(psi)` only in the identity, a Clifford `C`, a stabilizer state
`tau`, and `lambda != 0` with

    Pi psi (x) tau = lambda C (Pi_G psi (x) |0^r>),

and `nullity(Pi psi) <= nullity(psi) - log2 |G|`. Consequences:

- A map that loses no nullity is a Clifford equivalence (plus
  stabilizer tensor factors). Clifford invariants then decide.
- A map that loses one unit of nullity is, up to Clifford equivalence,
  `(I + Q) psi / 2` for a single Pauli `Q`: a finite search.

The invariant used is the Pauli spectrum `{|<P>|^2}` and in particular
`N_half`, the number of Pauli strings with `|<P>|^2 = 1/2`:
`N_half(T^j) = 2j`, `N_half(ccz^k (x) T^c) = 2c`, `N_half(w6 (x) T^c) =
2c` (exact, `exact_checks.py`).

## Route by route

### (1) Lower constant 1/3

The constant is six copies per CCZ state times two magic states per
CCZ state with one catalyst.

| Route | Would give | Result |
|---|---|---|
| `ccz^k (x) T^c -> T^{3k+c}` (three `T` per CCZ) | 1/2 | impossible for every `k >= 1`, `c >= 0`: nullities agree, so the map would be a Clifford equivalence, and `N_half` gives `6k + 2c = 2c` (Corollary 3) |
| `ccz^2 (x) T^c -> T^{5+c}` (5/2 `T` per CCZ, one loss) | 5/12 | no Pauli-spectrum match among all one-loss projections: 32,766 for `c = 1` (7 qubits) and 131,070 for `c = 2` (8 qubits); `search_ccz2.log` |
| six copies, gain four: `w6 (x) T^c -> T^{4+c}` | 2/3 | impossible (lossless, `N_half`); for `c = 1` also by rank: `chi(w6 (x) T) <= 4 < 6 = chi(T^5)` |
| six copies, gain three: `w6 (x) T^c -> T^{3+c}` | 1/2 | no spectrum match among 8,184 (`c = 1`) and 32,760 (`c = 2`) one-loss projections |
| fewer than six copies | any | excluded already by Note 1d (nullity and the divisibility of the scalar by `f`) |
| concentrating `psi^{(x) m}` directly into `T`-type states | any | every universal protocol on six copies passes through `w6` (Note 1d), so the above covers it; seven or more copies with at most one extra loss per block remain open and are beyond exhaustive search |

Open after this: universal protocols on `k >= 7` copies or on two or
more six-copy blocks with fewer than one lost unit of nullity per two
magic states gained. The nullity alone allows a gain of `k - 2` from
`k` copies. No invariant available bounds the number of lossy
projections from below linearly in `k`, because fidelity and extent are
monotone only up to the acceptance probability, which postselection
does not control.

### (2) Upper constant 4(2^d - 1)

| Route | Would give | Result |
|---|---|---|
| three-`T` postselected Toffoli / CCZ state from `T^3` | 3(2^d - 1) | impossible: nullity 3 on both sides, so a Clifford equivalence, and `N_half(T^3) = 6 != 0 = N_half(ccz)` (Corollary 4). Answers the second question of Problem 7 of Note 1d negatively. |
| shared carries, mixed radix, other adder trees | fewer ANDs | `n - h(n)` is the multiplicative complexity of the Hamming weight; the only extra freedom from postselection is that an AND whose output is restricted to 1 is free, which saves at most one Toffoli (the top digit, when it is 1). |
| CCZ-count instead of `T`-count | cleaner | `chi(d_{n,k}) <= chi(ccz^{(n - h(n))}) <= chi(T^{4(n - h(n))})`, by injecting each Toffoli from one CCZ state with scalar 1 (Lemma 6, exact). This is the CCZ-referenced statement; it does not lower the `T` constant since `ccz` from `T^3` is impossible. |
| parity-class decomposition plus one postselection (`d = 1`, 4 to 3) | 3 | the parity classes are the `l = 2` case of a Fourier identity over `2^l`-th roots of unity; at `l = 3` it gives `chi(d_{n,k}) <= 4 + 4 chi(T^n)` for `n <= 7` (exact), spending `n` magic states instead of `4(n - h(n))`, but at `l >= 4` the states are powers of the `pi/8` rotation state, outside Clifford+`T`; no asymptotic gain. |
| `d >= 2`: fewer than `2^d - 1` counters | linear in `d` | the `2^d - 1` parity columns are the independent coordinates of the letter count; counting one-hot indicators or a single mixed-radix sum costs more ANDs; nullity floor is `d` per copy (Note 1d). Gap `4(2^d - 1)` versus `d` remains. |

Small layers (finite, from the same search): `w_3` needs four magic
states, so `4(3 - h(3)) = 4` is tight; `d_{4,1}` and `d_{4,2}` are
postselected images of `T^4` (not 12), with an exact identity for
`d_{4,1}` and, for `d_{4,2}`, a Clifford found by compressing both
states to two qubits and searching the two-qubit Clifford orbit
(`n4_witnesses.py`, both verified); `d_{5,1}`, `d_{5,2}`, `d_{6,3}` need at least six.

### (3) Growing number of qubits `d = d(m)`

The lower bound `chi(psi^{(x) m}) >= chi(T^{floor(m/3)}) / 2` holds for
every `d` with no `d`-dependence, so it holds verbatim for families
`psi_m` on `d(m)` qubits at any growth rate, in particular
`Omega(m^2 / log^2 m)`. The upper bound has no analog: for growing `d`
there is no single exponent, and the finite inequality
`(m+1)^{2^d - 1} chi(T^{4(2^d - 1) m})` is weaker than the trivial
`2^{m d}` under the best upper bound in print on `chi(T^N)` for every
`d >= 1`. Suggested sentence for the paper: the lower bound holds for
states on any number of qubits, with constants independent of that
number.

## The cleaner statement (Theorem 7 of the note)

With `c_ccz` the exponent of the CCZ state:

    chi(d_{n,k})      <= chi(ccz^{(n - h(n))})
    chi(psi^{(x) m})  <= C(m + q - 1, q - 1) chi(ccz^{(q - 1)(m - h(m))})
    chi(ccz^{(x) k})  <= chi(psi^{(x) 6k})          (psi non-stabilizer, any d)
    c_ccz/6 <= c_psi <= (2^d - 1) c_ccz,   2 c_T <= c_ccz <= 4 c_T,   c_T <= c_sym <= c_ccz

At `d = 1`: `c_ccz/6 <= c_psi <= c_sym <= c_ccz`; two-sided gap 6
instead of 12. The two `T` inequalities for `c_ccz` are exactly the
conversions shown optimal among postselected maps, so all slack not
accounted for by exact conversions sits in `c_ccz` itself.

## Verification

- Exact: CCZ injection identity (symbolic `psi`), Pauli spectra of `T`,
  `ccz`, `w6`, `T^2`, the mod-8 Fourier identity for `n <= 7`, the
  nullities of `w6` and `ccz`, and the `d_{4,1}` identity, all over
  `Q(omega)` with sympy.
- Floating point (double precision, tolerance `1e-7` against dyadic
  targets, so negatives are robust): the one-loss searches. Controls
  recovered: `ccz (x) T -> T^3` (56 matches), `w6 -> ccz` (540),
  `T^4 -> ccz` (2), `T^4 -> d_{4,1}` (2), `T^4 -> d_{4,2}` (168, two
  losses).
