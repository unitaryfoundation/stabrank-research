# Lean plan for the W theorem

Target: `chi(W_n) = ceil(n/2)` for every `n`, with the weighted form
`chi(zeta |0^m> + sum_i alpha_i |e_i>) >= ceil(m/2)` for nonzero `alpha_i`,
and the corollary `chi(D(n,k)) >= ceil((n-k+1)/2)`; paper `main.tex`,
Theorem `thm:W`, Corollary `thm:linear`, Appendix "The W theorem"
(`lem:projsep`, `lem:pairing`, `lem:oddhyper`, `lem:xsparse`), and the
review `REVIEW_thmW_2026-10-04.md`. Everything is stated against the
public library's `IsStabP 2` and `stabRankP 2` (canonical form
`stabVecP`: phased indicator of an affine flat `x0 + W^T y` with phase
`i^(l.y) (-1)^(Q(y))`), so that the witness modules `Dicke/Dicke*Rank*.lean`
and the new lower bound share one framework. Written 2026-10-05 after the
inventory below; Lean source under `Dicke/W/`.

## Inventory: what the library has against what the proof needs

| need | status | where |
|---|---|---|
| (a) stabilizer states as phased indicators of affine flats with quadratic phase | have | `LeanProofs.Stabilizer.IsStabP`: `stabVecP`, `IsStabP`, `stabTerm`, `isStabP_stabTerm`, `affinePtP_injective_of_pivots`; `RankOne`: `stabVecP_ne_zero_imp`, `stabVecP_apply_affinePtP`; `PhaseP`: `IsPhaseExp`, `zeta_pow_quadPhaseP_comp` (phase after an affine substitution); `Reparam`: `stabVecP_reparam`, `stabVecP_full_normal` |
| (a') stabilizer group or Lagrangian as data | missing, and not needed as data | the proof only needs one Lagrangian element `(a, z)` with `a != 0` for a term that is not a point mass; plan P4 derives it from the canonical data (`a` = a generator row of `W`, `z` from the surjectivity of `z -> (z . W_j)_j`) |
| (b) Pauli operators `X^a Z^z` as linear maps | partial | translations `permVec (x + b)` (`Dicke.PostSel`), diagonal phases `phaseVec` with `IsQuadPhase` (`S^k`: `isQuadPhase_sGate`, `CZ`: `isQuadPhase_czGate`), `Z`-projector `zproj i a`, unnormalized `1 + X_i` as `xproj i` (`Dicke.WireOps`). No general `X^a Z^z`, no general projector `(1 + mu Q)/2` |
| (c) a Pauli projector maps a stabilizer state to a stabilizer state or zero; zero iff the opposite sign lies in the group | partial | `IsStabP.zproj`, `IsStabP.xproj` (via `IsStabP.plusSlice`), `IsStabP.zProjLast`. General `Q`: missing (plan P1 to P3) |
| (d) slicing and tensoring with a stabilizer factor leave `stabRankP` invariant or monotone | have | `stabRankP_sliceP_le`, `stabRankP_le_tensorP` (`SliceP`); `stabRankP_tensorP_eq_of_isStabP`, `stabRankP_snocQubit_eq`, `stabRankP_le_of_map` (any linear map sending `IsStabP` to `IsStabP` or `0`) (`Dicke.PostSel`); coordinate swaps `stabRankP_swapLast_eq`, `cnot`, `sgate`, `had` with rank bounds (`Dicke.WireOps`) |
| (d') rank at least one, rank at least two | have | `stabRank_gt_one_of_not_stab`, `IsStabP.support_affine` (`Dicke.DickeShared`), `decompCardsP_nonempty` |
| Dicke and W vectors | have | `dickeVec n k` (`Dicke.DickeShared`), slices `sliceP_dickeVec_zero/one`, Pascal monotonicity; `W_n = dickeVec n 1` |
| lower bounds as currently proved | have (pattern) | `M2Lower`, `QubitM2Lower`: take a minimal decomposition with `Nat.sInf_mem`, derive a contradiction or a bound from the terms; `stabRank_gt_of_no_decomp_le` |
| (e) X-sparsity of `Pi_Q g_n` sliced at `x_n = 0` | missing | plan W1 |
| (f) the induction | missing | plan W2 |
| pairing upper bound `chi(W_n) <= ceil(n/2)` | missing in general (witnesses exist for `n <= 8`) | plan W3 |

Everything in the table is proved without `sorry` in the library and in the
migrated `Dicke/*.lean` modules (audited in `Dicke/Audit.lean`).

## Mathematical route chosen

The paper proves the lower bound for `g_n = delta_{n,0} + delta_{n,1}`
with `lem:oddhyper` to pass from `W_n` to `g_{n-1}`, and separately the
weighted form on the class `F_m` of vectors `zeta |0^m> + sum alpha_i |e_i>`
with all `alpha_i != 0`. The formalization runs only the weighted
induction. `W_n` lies in `F_n` (`zeta = 0`, `alpha = 1`), the recursion
`mu(m) >= min(m, mu(m-2) + 1)` with `mu(1) = mu(2) = 1` gives `ceil(m/2)`
directly, and the branch `abar = 0` of `lem:xsparse` lands in `F_{m-1}`
and then in `F_{m-2}` by one coordinate restriction, so `lem:oddhyper`,
the CNOT circuit `U`, and the vectors `g_n` are not needed (review of
2026-10-04, step 21). The GAP of the review (0-qubit vectors) is
harmless here: the induction has bases `m = 0` (nothing to prove) and
`m = 1` (`psi != 0`), and the restriction from one qubit to none is
`sliceP 2 (n := 0)`, which the library already types.

`lem:projsep` becomes: for a minimal decomposition `S` of `psi` with
`|S| = chi(psi)`, either every term is a point mass, hence
`|supp psi| <= |S|`, or some term `s` has `k >= 1` in its canonical form,
hence a Lagrangian element `(a, z)` with `a = W_0 != 0`, hence a projector
`Pi = (1 + mu X^a Z^z)/2` with `Pi s = 0`, and `(S.image Pi).erase 0` has
at most `|S| - 1` nonzero stabilizer terms spanning `Pi psi`.

The general projector lemma (c) is proved by Clifford reduction rather
than by a direct flat computation: conjugating `X^a Z^z` by `CNOT`
(`permVec` of a linear involution), `CZ` and `S` (`phaseVec`), and
coordinate swaps reduces `(a, z)` with `a != 0` to `(e_i, 0)` with a
fourth-root-of-unity scalar, and `(1 +- X_i)/2` is `xproj i` up to a
`Z_i` conjugation, for which `IsStabP.xproj` exists. Each gate `G` has an
inverse `G'` with both preserving `IsStabP`, so
`Pi_{a,z,mu} = G' Pi_{a',z',mu'} G` as linear maps and the stabilizer
property transfers. This reuses `IsStabP.permVec_affine`,
`IsStabP.phaseVec`, `IsStabP.sgate`, `IsStabP.xproj` and needs only
pointwise conjugation identities on digit strings.

Hermitian scalar. `(X^a Z^z)^2 = (-1)^(a.z)`, so `(1 + mu X^a Z^z)/2` is
the projector of the paper exactly when `mu^2 (-1)^(a.z) = 1`; that is
the hypothesis carried through the reduction (it is invariant under the
conjugations, with the scalar `i` of `S X S^dagger = i X Z` flipping both
sides). The case `mu^2 (-1)^(a.z) = -1`, where `(1 + mu Q)/sqrt 2` is the
Clifford `exp(i pi Q'/4)`, is not needed and not planned.

## Dependency graph

Nodes marked `have` exist; the rest are new. Effort in agent-days (about
six hours each). Module names are under `Dicke/W/`.

```
Reusable layer (any target)
  P1 Pauli.lean       pauliVec a z v (x) = (-1)^(z.(x+a)) v(x+a) as permVec of a
                      phaseVec; linear map; involution up to (-1)^(a.z);
                      IsStabP.pauliVec; pauliProj a z mu; pauliProj_eq_zero_iff;
                      stabRankP_pauliProj_le once (c) is known.          0.5
     uses: PostSel.permVec_translate, PostSel.phaseVec, isQuadPhase (sum of
           sgate exponents with m = 2 z_i), PhaseP.IsPhaseExp.sum
  P2 PauliConj.lean   conjugation of pauliVec by swapLast i, cnot c t,
                      phaseVec(CZ i j), sgate i k: pointwise identities with
                      explicit (a', z') and scalar c in {1, -1, i, -i}; the
                      transfer of mu^2 (-1)^(a.z) = 1; inverses of the gates. 1.0
     uses: WireOps.swapLast, PostSel.cnotEquiv, isQuadPhase_czGate, sgate
  P3 PauliProj.lean   IsStabP.pauliProj: for mu^2 (-1)^(a.z) = 1 and any
                      IsStabP s, pauliProj a z mu s = 0 or IsStabP; by
                      lexicographic induction on (|a|, |z|) with the gates of
                      P2, base (e_i, 0): xproj i and Z_i xproj Z_i; the case
                      a = 0 reduced to zproj by CNOTs; stabRankP_pauliProj_le. 1.0
     uses: P1, P2, WireOps.IsStabP.xproj, IsStabP.zproj, PostSel.stabRankP_le_of_map
  P4 Lagrangian.lean  for IsStabP s with canonical k >= 1: a := W 0 != 0 and
                      z with pauliVec a z s = theta . s, theta^4 = 1 (so
                      theta^2 = (-1)^(a.z)); from phaseZ_add_right (PlusSlice)
                      for the phase ratio and Matrix.rank_transpose plus
                      LinearMap.dualMap_surjective_of_injective for z.    0.5
     uses: RankOne.stabVecP_apply_affinePtP, PlusSlice.phaseZ_add_right, Mathlib
  P5 ProjSep.lean     dichotomy: |supp psi| <= stabRankP 2 psi, or there are
                      a != 0, z, mu with the Hermitian condition and
                      stabRankP 2 (pauliProj a z mu psi) + 1 <= stabRankP 2 psi;
                      point-mass terms have one-point support
                      (stabVecP_zero), a term with k >= 1 gives P4.        0.5
     uses: P1, P3, P4, Rank.lean, Nat.sInf_mem
W-specific layer
  W0 Statement.lean   wVec n := dickeVec n 1; WLike m psi (the class F_m);
                      the three theorems with sorry (today).              done
  W1 Restrict.lean    WLike (m+1) psi, a_last = 1 ->
                        sliceP (pauliProj a z mu psi) 0 is WBump m with bump
                        at init a and coefficient mu (-1)^(z_last) alpha_last / 2;
                      WBump with bump 0 is WLike; WLike (m+1) -> sliceP 0 is
                      WLike m; WBump (m+1) with bump b, b_last = 1 ->
                      sliceP 0 is WLike m; WLike and WBump are closed under
                      swapLast (coefficients permuted).                   1.0
     uses: P1, SliceP.sliceP, WireOps.swapLast, P2 (swap conjugation)
  W2 Lower.lean       WLike m psi -> (m+1)/2 <= stabRankP 2 psi by strong
                      induction (m = 0, m = 1, m + 2 through P5 and W1);
                      w_weighted; wVec n is WLike n; cor:linear from
                      sliceP_dickeVec_one iterated.                       0.5
     uses: P5, W1, DickeShared
  W3 Pairing.lean     the two-point indicator {p, q} as stabTerm with k = 1;
                      wVec n = sum over (n+1)/2 pair terms;
                      stabRankP_le_of_terms; w_theorem = W2 + W3.          0.5
     uses: IsStabP.isStabP_stabTerm, stabVecP_two_k1, stabRankP_le_of_terms
```

Critical path: P1 -> P2 -> P3 -> P5 -> W2 (3.5 days). P4, W1, and W3 can
run in parallel with P2 and P3. Whole theorem: about 5.5 agent-days of
building, plus a day of audit (`#print axioms`, status.json, README).

## Risks

* P2 is bookkeeping on `Fin (m+1)` digit strings with `Function.update`,
  `Pi.single`, and `Fin.last`; the WireOps module already has the swap
  identities, which should be reused rather than redone.
* P3's induction measure: a CNOT that clears `a_t` can raise `|z|` by one,
  so the measure is lexicographic `(|a|, |z|)` with `a` first; after
  `a = e_i`, CZ clears `z_j` for `j != i` without touching `a`, and `S_i`
  clears `z_i`.
* P4's linear algebra over `ZMod 2` through Mathlib matrices: the
  `Matrix.rank` route needs `Fintype`/`DecidableEq` plumbing; if it fights,
  the alternative is to reparametrize the term into pivot form with
  `Reparam.stabVecP_reparam`, which is longer.
* Scalars: `pauliProj` carries `1/2`; `stabRankP_smul` removes any nonzero
  scalar, so the W1 identities can be stated up to a scalar if the exact
  `1/2` is a nuisance.

## Build and privacy

Project `lean/` (this directory) in the private repository, package
`dicke_private`, library `Dicke`, requiring the public library as a path
dependency (`../../stabrank/lean_proofs`) and sharing its Mathlib through
the `.lake/packages` symlink; see `README.md` for the pinned commit and the
build command. One module at a time, `LEAN_NUM_THREADS=2`, `nice -n 19`
(`tools/build_all.sh`). Nothing of this goes to the public remote.

## Status

2026-10-05 (first session, about six hours including the inventory and the
project setup). Modules under `Dicke/W/`, all building against the public
library at the commit named in `README.md`; axioms checked in
`Dicke/W/Audit.lean`.

| module | content | sorry |
|---|---|---|
| `Statement` (W0) | `wVec`, `WLike`, `wVec_wLike` | 0 |
| `Slice` (W1) | `WBump` (the class with one extra point mass), `WLike.wBump`, `WBump.wLike_of_zero`, `WBump.swapLast`, `WLike.swapLast`, `WBump.sliceP_zero` (slice at `x_last = 0` with `b_last = 1`), `WLike.sliceP_zero`, `WLike.slice_pauliProj` (Equation (xsparse)), **`WLike.exists_wLike_le`** (`a ≠ 0` gives `φ ∈ WLike m` with `χ(φ) ≤ χ(Π ψ)`) | 0 |
| `Pairing` (W3) | `stabRankP_zero'`, `stabRankP_add_le` (subadditivity), `dickeVec_eq_single_of`, `isStabP_dickeVec_zero`, `twoPoint`, `isStabP_twoPoint` (a two-point indicator is a `stabTerm` with one generator), `isStabP_dickeVec_two_one`, `wVec_succ_succ` (`W_{n+2} = W_n ⊗ |00⟩ + |0^n⟩ ⊗ (|01⟩ + |10⟩)`), **`w_upper`**, **`w_theorem`** (`χ(W_n) = ⌈n/2⌉`) | 0 |
| `Lower` (W2) | `WLike.le_suppCard`, **`w_weighted_lower`** (`⌈m/2⌉ ≤ χ(ψ)` for `ψ ∈ WLike m`), **`w_lower`**, **`dicke_linear_lower`** (`⌈(n-k+1)/2⌉ ≤ χ(D(n,k))`) | 0 |
| `Pauli` (P1) | `zdot`, `pauliVec`, `pauliLin`, `IsStabP.pauliVec`, `pauliVec_pauliVec`, `stabRankP_pauliVec_eq`, `IsHermPauli`, `pauliProj`, `pauliProjLin`, `pauliProj_eq_zero_iff`, `pauliProj_eq_self_iff`, `pauliProj_pauliProj`, `stabRankP_pauliProj_le_of`, `stabRank_le_of_linearMap_kill`, `stabRankP_pauliProj_add_one_le_of` | 0 |
| `PauliConj` (P2, permutations) | `IsParityTranspose`, `permVec_pauliVec`, `permVec_pauliProj`, `IsHermPauli.conj`, `pauliProj_eq_conj`, `pauliProj_stab_of_conj`, `pauliProj_stab_of_permVec`, wire permutations (`permVec_wireEquiv_pauliProj`, `permVec_swapLast_pauliProj`), `CNOT` (`cnot_pauliVec`, `cnot_pauliProj`) | 0 |
| `PauliPhase` (P2, diagonal gates) | `sgate_pauliVec`, `sgate_pauliProj`, `IsHermPauli.sgate`, `sgate_sgate_three`, `pauliProj_stab_of_sgate`; `czgate`, `czgate_pauliVec`, `czgate_pauliProj`, `IsHermPauli.czgate`, `czgate_czgate`, `pauliProj_stab_of_czgate` | 0 |
| `PauliBase` (P3, base cases) | `pauliProj_stab_zero_zero` (`Q = 1`), `pauliProj_single_one` (`(1 + X_i)/2 = xproj i / 2`), `pauliProj_stab_single` (`(1 ± X_i)/2`) | 0 |
| `Lagrangian` (P4) | `zeta_pow_quadPhaseP_add_single` (phase change under `y ↦ y + e_j`), `rowComb`, `linForm`, `exists_dual_vector` (dual map of an injective map is surjective), `exists_pauli_eigen_of_stabVecP` (`X^a Z^z s = θ s` with `a = W 0 ≠ 0`), `IsStabP.point_or_eigen`, **`IsStabP.exists_killing_proj`** (Hermitian `μ = -θ⁻¹`, `Π s = 0`) | 0 |
| `ProjSep` (P5) | `suppCard`, `suppCard_point_le`, `apply_eq_zero_of_span`, `suppCard_le_card_of_points`, **`projsep`** (the dichotomy `|supp ψ| ≤ χ(ψ)` or a Hermitian `Π` with `a ≠ 0` and `χ(Π ψ) + 1 ≤ χ(ψ)`) | 0 |
| `PauliProj` (P3) | `stabProj_of_descent` (strong induction along a measure), the three descents (`stabProj_of_apply_one` by `CNOT`, `stabProj_single` by `CZ` and `S`, `stabProj_zero_of_apply_one` by `CNOT`), `pauliProj_zero_single_one/neg_one` (`(1 ± Z_i)/2 = zproj i`), **`IsStabP.pauliProj`**, `stabRankP_pauliProj_le`, `stabRankP_pauliProj_add_one_le` | 0 |

Every node is complete (two sessions, 2026-10-05): `w_theorem`
(`χ(W_n) = ⌈n/2⌉`), `w_weighted_lower` (the weighted form), and
`dicke_linear_lower` (`χ(D(n, k)) ≥ ⌈(n - k + 1)/2⌉`) are proved against
`IsStabP 2` and `stabRankP 2` with no `sorry`, and `Dicke/W/Audit.lean`
reports only `propext`, `Classical.choice`, and `Quot.sound` for every
theorem of `Dicke/W/`. The estimate of 5.5 agent-days was high: the
reusable layer took one session and the W-specific layer most of a second,
because the Clifford-reduction route to the projector lemma needed no
Lagrangian data and the weighted induction needed no `g_n`.

Open follow-ups, none needed for the theorem: a bridge
`wVec n = dickeVec n 1` is definitional (`wVec` is defined as
`dickeVec n 1`), so the witness modules and the lower bound already live in
one framework; `stabRankP_add_le` and `IsStabP.pauliProj` are general and
could move to the public library once the W theorem is public.
