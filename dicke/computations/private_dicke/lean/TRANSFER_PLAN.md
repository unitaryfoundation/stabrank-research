# Lean plan for the Dicke-to-magic-state transfer

Target: `chi(D(n,k)) <= chi(T^{(x) 4(n - h(n))})` for every `n >= 1` and
`0 <= k <= n` (Theorem 1 of `01_transfer.tex`), against the library's
`IsStabP 2` and `stabRankP 2`, with `T = |0> + omega |1>`, `omega = exp(i pi/4)`.

## Phase 1 (done 2026-09-30)

Modules under `Dicke/`, compiled with `tools/compile.sh`, audited in
`Dicke/Audit.lean` (every theorem depends only on `propext`,
`Classical.choice`, `Quot.sound`).

| Step | Module | Main theorems |
|---|---|---|
| (a) rank monotonicity | `PostSel` | `stabRank_le_of_linearMap`, `stabRankP_le_of_map`, `stabRankP_le_of_map_smul`; instances `IsStabP.permVec_affine` (CNOT, X, wire permutations), `IsStabP.phaseVec` (S^k, CZ), `stabRankP_tensorP_eq_of_isStabP`, `IsStabP.zProjLast` |
| (a) the hard case | `PlusSlice` | `IsStabP.plusSlice`: `(1 (x) <+|) v` is zero or a stabilizer state; `stabRankP_plusSlice_le` |
| (a) Hadamard, X projector, named wires | `WireOps` | `hadLast`, `xProjLast`, `had i`, `xproj i`, `zproj i a`, `cnot`, `sgate`; `IsStabP.had`, `IsStabP.xproj`, `IsStabP.zproj`; rank bounds; commutation with `snocQubit` |
| (b) injection | `Injection` | `injection_slice`, `injection_slice_inv`, `injection_zproj`, `injection_zproj_inv`; `omega8`, `tAmp`, `magicT`, `tGate`, `tGateInv` |
| (c) garbage erasure | `Erasure` | `garbage_erasure`, `garbage_erasure_half`, `garbage_erasure_rank` |
| (d) four-T Toffoli | `Toffoli` | `toffoliGadget_eq`, `toffoliGadget_tensorP`, `toffoli_core`; instance `toffoli3_gadget_eq` |
| (e) sanity theorem | `Toffoli` | `stabRankP_toffoliGadget_le`, `stabRankP_toffoliVec_le`, `stabRankP_toffoliVec_le_mul`, `toffoli3_rank_le` |

What is weaker than the note:

* Clifford unitaries are not formalized as a group. The operations with a
  stabilizer-preservation theorem are the pullbacks along affine bijections
  of digit strings (CNOT, X, wire permutations), the diagonal phases `S^k`
  and `CZ`, and the Hadamard on any wire (through `plusSlice`). These
  generate the Clifford group, but no theorem says so.
* Pauli projectors `(1 + P)/2` are proved for `P = +-Z_i` (`zproj`) and
  `P = X_i` (`xproj`) only. A general Hermitian Pauli would need the
  conjugation of `Z_i` by a Clifford word, which is not set up.
* The Hadamard and the `X` projector are the unnormalized `sqrt 2 H` and
  `1 + X`; the gadget identity carries the scalar `2` instead of
  `1/sqrt 2 * 1/2 * 2`. Scalars do not change `stabRankP` (`stabRankP_smul`),
  so the rank statements are the intended ones.
* The library has no cyclotomic field; `omega` is `Complex.exp (pi/4 * I)`
  and the identities use `omega^2 = zeta 2 = I`, `omega^4 = -1`.
* `magicT m` is the state `|0> + omega |1>` of the note, not the library's
  `tVec` (the Bravyi-Kitaev T-type state with amplitudes `cT`, `sT`). It is
  Clifford-equivalent to the library's H-type `hVec`, but that bridge is not
  proved (item M4 below).
* The gadget is proved for `N` data wires and any distinct `a b c : Fin N`,
  with the four resources as the last four wires. This is more than the
  three-qubit statement asked for and is the form phase 2 needs.

## Phase 2 (done 2026-09-30)

Status: B, C1, D, M1, M2, M3a, and M3b are done. `Dicke/Circuit.lean` (B and
D), `Dicke/TransferN3..N8.lean` (C1, M1, M2), `Dicke/CarrySave.lean` and
`Dicke/TransferGeneral.lean` (C2, M3a: `dicke_transfer_linear`), and
`Dicke/TransferCount.lean` (M3b: `dicke_transfer`, with `hBits n =
(Nat.digits 2 n).sum`). The text below is the plan as written before the
work; the design was followed, with one change: the general circuit lives
on `ℕ`-indexed wires (`NGate`, `evalN`) and is converted to `Gate (n + 2n)`
by `NGate.toGate`, so that the recursion over bags needs no `Fin` bounds.
M4 and the converse transfer (M5a, M5b, M5c, below) are done.

## M4 (done 2026-10-01): the bridge to the library's H-type state

`Dicke/Bridge.lean`: `stabRankP_hVec_eq_magicT : stabRankP 2 (hVec m) =
stabRankP 2 (magicT m)` for every `m`, and `dicke_transfer_h : stabRankP 2
(dickeVec n k) <= stabRankP 2 (hVec (4 * (n - hBits n)))` for `k <= n`. The
one-qubit words are `sqrt2 H, S, sqrt2 H` (sending `|0> + omega|1>` to
`cTH |H>`, `cTH = ((1 + sqrt 2) + i)/cos(pi/8)`) and `sqrt2 H, S^3, sqrt2 H`
(sending `|H>` to `cHT (|0> + omega|1>)`, `cHT = (cH + sH) - i(cH - sH)`),
checked as amplitude identities with `linear_combination` over `i^2 = -1`,
`sqrt2^2 = 2`, and `cos(pi/8) = (sqrt 2 + 1) sin(pi/8)`. The wires are
converted one at a time on product vectors with a different amplitude per
wire (`mixVec`), using the `had`/`sgate` rank bounds of `WireOps`; no
Clifford group is needed. Composition check: `dicke_3_transfer_h :
stabRankP 2 (dickeVec 3 k) <= 4` from the public
`qubit_h_m4_stabRankP_le_four`. The public bounds on `hVec m` exist for `m
<= 10` only, so for `n >= 4` the composed numeric bounds (through
`qubit_h_stabRankP_add_le`) are far weaker than the direct witness modules
and were not recorded. The public `tVec` is the Bravyi-Kitaev face state,
a different state; nothing is claimed about it.

## Phase 2 plan (as written on 2026-09-30, before the work)

The remaining mathematics: the carry-save weight circuit (Lemma 4 of the
note) and the assembly (proof of Theorem 1). Everything below is on the
flat register `data (x) fresh (x) resources`, with the resources as the last
`4t` wires and consumed from the end, so that no tensor reassociation is
ever needed: `tensorP Phi (powVecP f (4(t+1)))` is definitionally
`snocQubit f` four times over `tensorP Phi (powVecP f (4t))`
(`tensorP_powVecP_succ`), and `4 * (t+1)` reduces to `4 * t + 4` by `rfl`.

### B. Classical gates and gadget substitution (circuit independent)

1. `inductive Gate (M) | cnot (c t : Fin M) | toffoli (a b c : Fin M)` with
   validity (distinct wires), `evalGate : Gate M -> (Fin M -> ZMod 2) ->
   (Fin M -> ZMod 2)`, `evalGates` on lists, and the quantum lift
   `liftGates : List (Gate M) -> (Fin (2^M) -> C) -> (Fin (2^M) -> C)` by
   `cnot` and `toffoliVec`. Lemma: `liftGates gs Phi = permVec (fold of
   evalGate) Phi` (`permVec_comp`).
2. `tensorP_permVec_left`: a bit map acting on the first `M` wires commutes
   with a right tensor factor, `permVec (f on castAdd wires) (tensorP Phi R)
   = tensorP (permVec f Phi) R`. Instances for `cnot (castAdd i) (castAdd j)`
   and `toffoliVec (castAdd a) (castAdd b) (castAdd c)`.
3. Step lemma: `stabRankP (tensorP (toffoliVec a b c Phi) (magicT (4t)))
   <= stabRankP (tensorP Phi (magicT (4(t+1))))`. Proof: write the right side
   as four `snocQubit tAmp` over `Phi' = tensorP Phi (magicT (4t))`, apply
   `toffoliGadget_eq` with the wires `castAdd (4t) a` etc., move the Toffoli
   to the left factor by B2, and drop the four ancilla qubits with
   `stabRankP_snocQubit_eq` (`pt0` and `fun _ => 2` are stabilizer
   amplitudes). The CNOT step is `stabRankP_cnot_eq` after B2.
4. Induction over the gate list: `stabRankP (liftGates gs Phi) <=
   stabRankP (tensorP Phi (magicT (4 * toffoliCount gs)))` for every `Phi`.

Estimate: 1 to 1.5 days. Risk: the `castAdd` index arithmetic in B2; the
`snocQubit` commutation lemmas of `WireOps` are the model.

### C. The weight circuit

Two routes; do C1 first, it is what M1 and M2 need, then C2.

C1 (explicit `n <= 8`). A Python generator (extend
`tools/gen_dicke_lean.py`) emits, for each `n <= 8`, the gate list of the
carry-save circuit on `n` data wires, `n` copy wires, and the fresh carry
wires, together with the designated digit wires and the garbage wires, and
the Lean statements: `toffoliCount gs = n - h(n)` (by `decide`/`rfl`) and
classical correctness, for all `x : Fin n -> ZMod 2`, `evalGates gs (x, 0)`
restricted to the digit wires is the binary expansion of `hammingWeight x`
and restricted to the data wires is `x` (by `decide` over the `2^n` inputs
on a `Bool`-valued copy of the evaluator, then transported; `2^8` inputs
times about 30 gates on about 30 wires is well inside kernel `decide`).
Estimate: 1 day including the generator.

C2 (general `n`). The bag construction of the note as a recursive function
on lists of wire indices: at level `j`, full adders while at least three
wires remain, one half adder at two, with the wire count as the termination
measure. Invariant over the integers, `sum_j 2^j sum_{w in B_j} value(w) =
hammingWeight x`, with the data wires untouched after the initial copy;
Toffoli count `n - h(n)` from `m_j = floor(n / 2^j)` and the half-adder
criterion (digit `j` of `n` is zero). The full and half adder are each a
small `decide` on eight or four inputs. Estimate: 3 to 5 days; the count
`n - h(n)` is the hardest part (the bound `<= n - 1`, which gives the
second inequality `chi(T^{4n-4})` of the theorem, is about one day less).
If the library's `Nat` digit lemmas (`Nat.digits`, `Nat.bits`,
`Nat.popcount`) do not cooperate, fall back to proving the bound with the
`h(n)` term replaced by `1`.

### D. Assembly

1. Start state: `tensorP (powVecP (fun _ => 1) n) (powVecP pt0 m)` is
   `IsStabP 2` (`IsStabP.tensor`, induction on `powVecP` with
   `tensorP_powVecP`); its rank is one.
2. After the lifted circuit the state is `sum_x |x, F(x)>` with `F` the
   fresh-wire function: `permVec (evalGates gs) (indicator of fresh = 0)` is
   the indicator of the graph of `F`, since `evalGates gs` is a bijection
   (involutions compose) fixing the data wires.
3. Lay the fresh wires out as `digits, garbage` with the garbage last. Erase
   the garbage wires from the end with `plusSlice` (`plusSlice_garbageVec`),
   then fix the digit wires to the digits of `k` from the end with `sliceP`
   (lemma: `sliceP (sum_x psi x . basis (snoc (o x) (d x))) a = sum_{x : d x
   = a} psi x . basis (o x)`). What remains is `sum_{hammingWeight x = k}
   basis x = dickeVec n k` (`dickeVec` is already the `0/1` indicator on
   `Fin (2^n)`, so this is `funext` plus the classical correctness of C).
4. Rank: `stabRankP (dickeVec n k) <= stabRankP (liftGates gs Phi0) <=
   stabRankP (tensorP Phi0 (magicT (4t))) <= stabRankP Phi0 * stabRankP
   (magicT (4t)) = stabRankP (magicT (4t))` with `t = n - h(n)`, by D3, B4,
   `stabRankP_tensor_le`, and D1. The second inequality of the theorem is
   `stabRankP_powVecP_mono` of the library with `h(n) >= 1`.

Estimate: 1.5 to 2 days.

### Milestones and total

* M1, end to end for `n = 3`: `stabRankP 2 (dickeVec 3 k) <= stabRankP 2
  (magicT 4)` for `k <= 3` (one Toffoli). Needs B, C1 at `n = 3`, D.
  About 3 days from now.
* M2, explicit `n <= 8`: `stabRankP 2 (dickeVec n k) <= stabRankP 2 (magicT
  (4 (n - h(n))))`, one module per `n` as the witness modules are. Half a
  day after M1 (generator plus compile).
* M3, general `n` with C2: 3 to 5 further days. Total for the general
  theorem: 6 to 9 working days; for `n <= 8` only: 3.5 days.
* M4, optional bridge to the board's H-type state: a one-qubit Clifford
  word in `had`, `sgate`, and a global phase sending `hVec 1` to a multiple
  of `magicT 1`, then `stabRankP (magicT m) = stabRankP (hVec m)` by
  `stabRankP_permVec_affine_eq`-style equalities applied wire by wire, or
  directly `stabRankP_le_of_map` in both directions. One day. Only needed to
  quote the library's `qubit_h` bounds for the right-hand side.

The converse transfer (`01b_converse_transfer.tex`) uses the same operations
(a six-qubit `X^6`, `Z^6` sector projection, which is a product Pauli
projector and so needs the general-Pauli item above, and a CCZ-state
catalysis round built from `cnot`, `had`, `sgate`, and slices); it is a
phase 3 item, 4 to 6 days once the general Pauli projector exists.

## M5 (done 2026-10-01): the converse transfer

`Dicke/Spectator.lean`, `Dicke/Catalysis.lean`, `Dicke/Concentration.lean`,
`Dicke/Converse.lean`. Final statement (`converse_transfer`):

    stabRankP 2 (magicT (2 * k + 1)) <= 2 * stabRankP 2 (psiVec α β (6 * k))

for every `k` and every `α β : ℂ` with `fpoly α β = α β (α^4 - β^4) ≠ 0`,
where `psiVec α β m = (α|0> + β|1>)^{(x) m}`. This is Theorem 1 of
`01b_converse_transfer.tex` (the chain `chi(T^{2k+1}) <= chi(CCZ^k (x) T)
<= 2 chi(CCZ^k) <= 2 chi(psi^{6k})`) with the intermediate CCZ^k states kept
internal.

Design. A state is `cczState B h`: a product amplitude `h` (one function
`ZMod 2 → ℂ` per wire) times the CCZ phases of a finite set `B` of wire
triples. Each gadget (the catalytic round of Lemma 7 on four wires, the
six-copy block of Lemmas 4 to 6 on six wires) is a fixed word in the gates
of `WireOps`; its action on a `cczState` is reduced to the active wires by
the spectator lemmas (`cnot_dmul`, `had_dmul`, ... : a gate on wire `i`
commutes with multiplication by a function not depending on `x_i`) and the
remaining identity on the active wires is a finite case check (16 cases for
the round, 64 cases with symbolic `α, β` for the block). The two Pauli
projectors `(1 - Z^{(x)6})/2` and `1 - X^{(x)6}` are realized by conjugating
the one-wire projectors with `CNOT` words (`parC_zproj_parC`,
`flipD_conj`), so no general Pauli-projector theorem was needed. The
assembly (`Converse.lean`) lays the `6k + 1` wires out so that the `2k + 1`
output `|T>` wires are the last ones, tracks the amplitudes by tags
(`Amp = T | Z | O | P`) as functions of the wire number, and uses
`stabRankP_mixVec_eq_magicT` (a product of `|T>`s and stabilizer amplitudes
has the rank of its `|T>` factors, by swapping a stabilizer wire to the end
and dropping it) to read off `chi(T^{2k+1})`.

What is weaker than the note:

* Only the rank inequality `chi(T^{2k+1}) <= 2 chi(psi^{6k})` is formalized.
  The monotonicity in `m` for `psi^{(x) m}` (restrict one factor), the
  version `chi(T^m) <= 2 chi(psi^{3m})` for every `m`, the exponents `c_psi`
  (Fekete) and `c_T <= 3 c_psi`, and the two-sided theorem are not.
* The intermediate statements `chi(T^{2k+1}) <= chi(CCZ^k (x) T)` and
  `chi(CCZ^k) <= chi(psi^{6k})` are proved for `k = 1` as separate theorems
  (`stabRankP_magicT_three_le_tensor`, `stabRankP_magicT_three_le`,
  `stabRankP_cczVec_le`); for general `k` they are internal to the chain
  (no `CCZ^{(x) k}` vector is defined).
* `psi` is a non-stabilizer state iff `fpoly α β ≠ 0`; the theorem takes
  `fpoly α β ≠ 0` as hypothesis and the equivalence with `IsStabP 2` of the
  one-qubit vector is not proved.
* The scalars are the unnormalized ones (`2` per round, `fpoly α β` per
  block); the rank statements are unaffected.

