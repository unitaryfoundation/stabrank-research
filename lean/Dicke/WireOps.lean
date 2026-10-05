/-
Gates and postselections on a named wire of a qubit register, with their
stabilizer-preservation and rank bounds, and their commutation with an
appended qubit.

Two further last-wire operations are built from `plusSlice`:

* `hadLast v`, the unnormalized Hadamard `√2 H` on the last wire, as the
  composite "append `|+⟩`, `CZ` between the old and the new last wire, swap
  them, sum over the old one". Pointwise `hadLast v (x, u) = v (x, 0) +
  (-1)^u v (x, 1)` (`hadLast_apply`).
* `xProjLast v = v + X_last v`, the unnormalized projector `1 + X` on the
  last wire. It is `plusSlice v ⊗ (|0⟩ + |1⟩)` (`xProjLast_eq_snocQubit`),
  which is the garbage-erasure identity of the transfer note in its general
  form.

The operations on an arbitrary wire `i` of a register of `m + 1` qubits are
`cnot c t`, `sgate i k` (the phase `i^(k x_i)`, so `S^k`), `zproj i a` (the
projector onto `x_i = a`), `xproj i` (`1 + X_i`), and `had i` (`√2 H_i`).
The last three are conjugates of the last-wire versions by the wire swap
`(i, last)` (`zproj_eq_conj`, `xproj_eq_conj`, `had_eq_conj`), which gives
`IsStabP` and the rank bounds. Each operation on a wire `castSucc i` of a
register of `m + 2` qubits commutes with `snocQubit f` (`cnot_snocQubit`,
`sgate_snocQubit`, `zproj_snocQubit`, `xproj_snocQubit`, `had_snocQubit`):
gates on the first `m + 1` wires pass through an appended factor.
-/
import Dicke.PlusSlice

namespace StabRank

open Stabilizer

/-! ### Strings: `snoc`, `update`, `single`, and the swap with the last wire -/

theorem snoc_init_eq_update {n : ℕ} (y : Fin (n + 1) → ZMod 2) (u : ZMod 2) :
    (Fin.snoc (Fin.init y) u : Fin (n + 1) → ZMod 2) = Function.update y (Fin.last n) u := by
  funext i
  refine Fin.lastCases ?_ (fun i => ?_) i
  · simp [Fin.snoc_last]
  · simp [Fin.snoc_castSucc, Fin.init]

theorem snoc_add_single_last {n : ℕ} (x : Fin n → ZMod 2) (u v : ZMod 2) :
    (Fin.snoc x u : Fin (n + 1) → ZMod 2) + Pi.single (Fin.last n) v = Fin.snoc x (u + v) := by
  funext i
  refine Fin.lastCases ?_ (fun i => ?_) i
  · simp [Fin.snoc_last]
  · simp [Fin.snoc_castSucc, (Fin.castSucc_lt_last i).ne]

theorem init_add_single_castSucc {n : ℕ} (y : Fin (n + 1) → ZMod 2) (j : Fin n) (v : ZMod 2) :
    Fin.init (y + Pi.single (Fin.castSucc j) v) = Fin.init y + Pi.single j v := by
  funext i
  simp [Fin.init, Pi.single_apply, Fin.castSucc_inj]

theorem init_add_single_last {n : ℕ} (y : Fin (n + 1) → ZMod 2) (v : ZMod 2) :
    Fin.init (y + Pi.single (Fin.last n) v) = Fin.init y := by
  funext i
  simp [Fin.init, (Fin.castSucc_lt_last i).ne]

theorem add_single_castSucc_last {n : ℕ} (y : Fin (n + 1) → ZMod 2) (j : Fin n) (v : ZMod 2) :
    (y + Pi.single (Fin.castSucc j) v : Fin (n + 1) → ZMod 2) (Fin.last n) = y (Fin.last n) := by
  simp [(Fin.castSucc_lt_last j).ne']

theorem update_castSucc_last {n : ℕ} (y : Fin (n + 1) → ZMod 2) (j : Fin n) (v : ZMod 2) :
    Function.update y (Fin.castSucc j) v (Fin.last n) = y (Fin.last n) :=
  Function.update_of_ne (Fin.castSucc_lt_last j).ne' _ _

/-- The wire swap `(i, last)` as a map of strings. -/
def swapLast {m : ℕ} (i : Fin (m + 1)) : (Fin (m + 1) → ZMod 2) → (Fin (m + 1) → ZMod 2) :=
  fun x => wireEquiv 2 (Equiv.swap i (Fin.last m)) x

theorem swapLast_apply {m : ℕ} (i : Fin (m + 1)) (x : Fin (m + 1) → ZMod 2) :
    swapLast i x = x ∘ Equiv.swap i (Fin.last m) := rfl

theorem swapLast_swapLast {m : ℕ} (i : Fin (m + 1)) (x : Fin (m + 1) → ZMod 2) :
    swapLast i (swapLast i x) = x := by
  funext j
  simp [swapLast_apply, Equiv.swap_apply_self]

theorem swapLast_apply_last {m : ℕ} (i : Fin (m + 1)) (x : Fin (m + 1) → ZMod 2) :
    swapLast i x (Fin.last m) = x i := by
  simp [swapLast_apply]

theorem swapLast_update {m : ℕ} (i : Fin (m + 1)) (x : Fin (m + 1) → ZMod 2) (u : ZMod 2) :
    swapLast i (Function.update x i u) = Function.update (swapLast i x) (Fin.last m) u := by
  simp only [swapLast_apply]
  rw [Function.update_comp_equiv]
  simp

theorem add_single_eq_update {m : ℕ} (x : Fin m → ZMod 2) (i : Fin m) (v : ZMod 2) :
    x + Pi.single i v = Function.update x i (x i + v) := by
  funext j
  by_cases h : j = i
  · subst h
    simp
  · simp [h]

theorem swapLast_add_single {m : ℕ} (i : Fin (m + 1)) (x : Fin (m + 1) → ZMod 2) (v : ZMod 2) :
    swapLast i (x + Pi.single i v) = swapLast i x + Pi.single (Fin.last m) v := by
  funext j
  simp only [swapLast_apply, Function.comp_apply, Pi.add_apply, Pi.single_apply,
    Equiv.swap_apply_eq_iff, Equiv.swap_apply_left]

theorem swapLast_add_single_last {m : ℕ} (i : Fin (m + 1)) (x : Fin (m + 1) → ZMod 2)
    (v : ZMod 2) :
    swapLast i (x + Pi.single (Fin.last m) v) = swapLast i x + Pi.single i v := by
  funext j
  simp only [swapLast_apply, Function.comp_apply, Pi.add_apply, Pi.single_apply,
    Equiv.swap_apply_eq_iff, Equiv.swap_apply_right]

/-! ### The Hadamard on the last wire -/

/-- `√2 H` on the last wire: append `|+⟩`, `CZ`, swap, sum over the old wire. -/
noncomputable def hadLast {n : ℕ} (v : Fin (2 ^ (n + 1)) → ℂ) : Fin (2 ^ (n + 1)) → ℂ :=
  plusSlice (permVec 2 (fun z => wireEquiv 2 (Equiv.swap (Fin.castSucc (Fin.last n)) (Fin.last (n + 1))) z)
    (phaseVec 2 (fun z => (stabPeriod 2 / 2) * (z (Fin.castSucc (Fin.last n))).val
        * (z (Fin.last (n + 1))).val)
      (snocQubit 2 (fun _ => (1 : ℂ)) v)))

theorem snoc_snoc_comp_swap {n : ℕ} (x : Fin n → ZMod 2) (u a : ZMod 2) :
    (Fin.snoc (Fin.snoc x u : Fin (n + 1) → ZMod 2) a : Fin (n + 2) → ZMod 2)
        ∘ Equiv.swap (Fin.castSucc (Fin.last n)) (Fin.last (n + 1))
      = Fin.snoc (Fin.snoc x a : Fin (n + 1) → ZMod 2) u := by
  funext i
  refine Fin.lastCases ?_ (fun i => ?_) i
  · simp [Equiv.swap_apply_right, Fin.snoc_last, Fin.snoc_castSucc]
  · refine Fin.lastCases ?_ (fun i => ?_) i
    · simp [Equiv.swap_apply_left, Fin.snoc_last, Fin.snoc_castSucc]
    · have h1 : Fin.castSucc (Fin.castSucc i) ≠ Fin.castSucc (Fin.last n) := by
        rw [Ne, Fin.castSucc_inj]
        exact (Fin.castSucc_lt_last i).ne
      have h2 : Fin.castSucc (Fin.castSucc i) ≠ Fin.last (n + 1) := (Fin.castSucc_lt_last _).ne
      simp [Equiv.swap_apply_of_ne_of_ne h1 h2, Fin.snoc_castSucc]

theorem zeta_two_sq : zeta 2 ^ 2 = -1 := by
  rw [zeta_two, Complex.I_sq]

/-- `hadLast v (x, u) = v (x, 0) + (-1)^u v (x, 1)`. -/
theorem hadLast_apply {n : ℕ} (v : Fin (2 ^ (n + 1)) → ℂ) (x : Fin n → ZMod 2) (u : ZMod 2) :
    hadLast v ((digitsP 2 (n + 1)).symm (Fin.snoc x u))
      = v ((digitsP 2 (n + 1)).symm (Fin.snoc x 0))
        + (-1) ^ u.val * v ((digitsP 2 (n + 1)).symm (Fin.snoc x 1)) := by
  unfold hadLast
  rw [plusSlice_apply, permVec_apply, permVec_apply]
  simp only [wireEquiv_apply_fun, snoc_snoc_comp_swap]
  rw [phaseVec_apply, phaseVec_apply, snocQubit_apply, snocQubit_apply]
  simp only [Fin.snoc_last, Fin.snoc_castSucc, zmod2_val_zero, zmod2_val_one, mul_zero, zero_mul,
    pow_zero, one_mul, mul_one, stabPeriod_two_div]
  congr 1
  rw [pow_mul, zeta_two_sq]

theorem IsStabP.hadLast {n : ℕ} {v : Fin (2 ^ (n + 1)) → ℂ} (hv : IsStabP 2 v) :
    hadLast v = 0 ∨ IsStabP 2 (hadLast v) :=
  IsStabP.plusSlice (((hv.snocQubit isStabP_powVecP_one_const).phaseVec
    (isQuadPhase_czGate _ _)).permVec_linear _)

theorem stabRankP_hadLast_le {n : ℕ} (ψ : Fin (2 ^ (n + 1)) → ℂ) :
    stabRankP 2 (hadLast ψ) ≤ stabRankP 2 ψ := by
  unfold hadLast
  refine le_trans (stabRankP_plusSlice_le _) (le_trans (stabRankP_permVec_le _
    (fun _ hσ => hσ.permVec_linear _) _) (le_trans (stabRankP_phaseVec_le (isQuadPhase_czGate _ _) _)
    (stabRankP_snocQubit_le isStabP_powVecP_one_const _)))

/-! ### The `X` projector on the last wire, and garbage erasure -/

/-- The unnormalized projector `1 + X` on the last wire. -/
noncomputable def xProjLast {n : ℕ} (v : Fin (2 ^ (n + 1)) → ℂ) : Fin (2 ^ (n + 1)) → ℂ :=
  v + permVec 2 (fun x => x + Pi.single (Fin.last n) 1) v

theorem xProjLast_apply {n : ℕ} (v : Fin (2 ^ (n + 1)) → ℂ) (x : Fin n → ZMod 2) (u : ZMod 2) :
    xProjLast v ((digitsP 2 (n + 1)).symm (Fin.snoc x u))
      = v ((digitsP 2 (n + 1)).symm (Fin.snoc x u))
        + v ((digitsP 2 (n + 1)).symm (Fin.snoc x (u + 1))) := by
  simp only [xProjLast, Pi.add_apply, permVec_apply, snoc_add_single_last]

/-- **Garbage erasure, general form**: `(1 + X_last) v = plusSlice v ⊗ (|0⟩ + |1⟩)`. -/
theorem xProjLast_eq_snocQubit {n : ℕ} (v : Fin (2 ^ (n + 1)) → ℂ) :
    xProjLast v = snocQubit 2 (fun _ => (1 : ℂ)) (plusSlice v) := by
  funext idx
  obtain ⟨y, rfl⟩ := (digitsP 2 (n + 1)).symm.surjective idx
  rw [← Fin.snoc_init_self y, xProjLast_apply, snocQubit_apply, plusSlice_apply, mul_one]
  rcases zmod2_cases (y (Fin.last n)) with h | h <;> rw [h]
  · rfl
  · rw [show (1 : ZMod 2) + 1 = 0 by decide, add_comm]

theorem IsStabP.xProjLast {n : ℕ} {v : Fin (2 ^ (n + 1)) → ℂ} (hv : IsStabP 2 v) :
    xProjLast v = 0 ∨ IsStabP 2 (xProjLast v) := by
  rw [xProjLast_eq_snocQubit]
  rcases hv.plusSlice with h | h
  · left
    rw [h]
    funext idx
    simp [StabRank.snocQubit]
  · right
    exact h.snocQubit isStabP_powVecP_one_const

theorem stabRankP_xProjLast_le {n : ℕ} (ψ : Fin (2 ^ (n + 1)) → ℂ) :
    stabRankP 2 (xProjLast ψ) ≤ stabRankP 2 ψ := by
  rw [xProjLast_eq_snocQubit]
  exact le_trans (stabRankP_snocQubit_le isStabP_powVecP_one_const _) (stabRankP_plusSlice_le ψ)

/-! ### Operations on a named wire -/

/-- `CNOT` with control `c` and target `t`. -/
noncomputable def cnot {m : ℕ} (c t : Fin m) (h : c ≠ t) (v : Fin (2 ^ m) → ℂ) : Fin (2 ^ m) → ℂ :=
  permVec 2 (fun x => cnotEquiv 2 c t h x) v

/-- `S^k` on wire `i`: the phase `i^(k x_i)`. -/
noncomputable def sgate {m : ℕ} (i : Fin m) (k : ℕ) (v : Fin (2 ^ m) → ℂ) : Fin (2 ^ m) → ℂ :=
  phaseVec 2 (fun x => k * (x i).val) v

/-- The projector onto `x_i = a`. -/
noncomputable def zproj {m : ℕ} (i : Fin (m + 1)) (a : ZMod 2) (v : Fin (2 ^ (m + 1)) → ℂ) :
    Fin (2 ^ (m + 1)) → ℂ :=
  fun idx => if digitsP 2 (m + 1) idx i = a then v idx else 0

/-- The unnormalized projector `1 + X_i`. -/
noncomputable def xproj {m : ℕ} (i : Fin (m + 1)) (v : Fin (2 ^ (m + 1)) → ℂ) :
    Fin (2 ^ (m + 1)) → ℂ :=
  fun idx => v idx + v ((digitsP 2 (m + 1)).symm (digitsP 2 (m + 1) idx + Pi.single i 1))

/-- `√2 H_i`. -/
noncomputable def had {m : ℕ} (i : Fin (m + 1)) (v : Fin (2 ^ (m + 1)) → ℂ) :
    Fin (2 ^ (m + 1)) → ℂ :=
  fun idx => v ((digitsP 2 (m + 1)).symm (Function.update (digitsP 2 (m + 1) idx) i 0))
    + (-1) ^ (digitsP 2 (m + 1) idx i).val
      * v ((digitsP 2 (m + 1)).symm (Function.update (digitsP 2 (m + 1) idx) i 1))

theorem cnot_apply {m : ℕ} (c t : Fin m) (h : c ≠ t) (v : Fin (2 ^ m) → ℂ) (x : Fin m → ZMod 2) :
    cnot c t h v ((digitsP 2 m).symm x) = v ((digitsP 2 m).symm (x + Pi.single t (x c))) := by
  simp [cnot, permVec_apply, cnotEquiv_apply]

theorem sgate_apply {m : ℕ} (i : Fin m) (k : ℕ) (v : Fin (2 ^ m) → ℂ) (x : Fin m → ZMod 2) :
    sgate i k v ((digitsP 2 m).symm x) = zeta 2 ^ (k * (x i).val) * v ((digitsP 2 m).symm x) := by
  simp [sgate, phaseVec_apply]

theorem zproj_apply {m : ℕ} (i : Fin (m + 1)) (a : ZMod 2) (v : Fin (2 ^ (m + 1)) → ℂ)
    (x : Fin (m + 1) → ZMod 2) :
    zproj i a v ((digitsP 2 (m + 1)).symm x)
      = if x i = a then v ((digitsP 2 (m + 1)).symm x) else 0 := by
  simp [zproj]

theorem xproj_apply {m : ℕ} (i : Fin (m + 1)) (v : Fin (2 ^ (m + 1)) → ℂ)
    (x : Fin (m + 1) → ZMod 2) :
    xproj i v ((digitsP 2 (m + 1)).symm x)
      = v ((digitsP 2 (m + 1)).symm x) + v ((digitsP 2 (m + 1)).symm (x + Pi.single i 1)) := by
  simp [xproj]

theorem had_apply {m : ℕ} (i : Fin (m + 1)) (v : Fin (2 ^ (m + 1)) → ℂ) (x : Fin (m + 1) → ZMod 2) :
    had i v ((digitsP 2 (m + 1)).symm x)
      = v ((digitsP 2 (m + 1)).symm (Function.update x i 0))
        + (-1) ^ (x i).val * v ((digitsP 2 (m + 1)).symm (Function.update x i 1)) := by
  simp [had]

/-! ### Conjugation to the last wire -/

theorem zproj_eq_conj {m : ℕ} (i : Fin (m + 1)) (a : ZMod 2) (v : Fin (2 ^ (m + 1)) → ℂ) :
    zproj i a v = permVec 2 (swapLast i) (zProjLast 2 a (permVec 2 (swapLast i) v)) := by
  funext idx
  obtain ⟨x, rfl⟩ := (digitsP 2 (m + 1)).symm.surjective idx
  rw [zproj_apply, permVec_apply]
  simp only [zProjLast, Equiv.apply_symm_apply, permVec_apply, swapLast_apply_last,
    swapLast_swapLast]

theorem xproj_eq_conj {m : ℕ} (i : Fin (m + 1)) (v : Fin (2 ^ (m + 1)) → ℂ) :
    xproj i v = permVec 2 (swapLast i) (xProjLast (permVec 2 (swapLast i) v)) := by
  funext idx
  obtain ⟨x, rfl⟩ := (digitsP 2 (m + 1)).symm.surjective idx
  rw [xproj_apply, permVec_apply, ← Fin.snoc_init_self (swapLast i x), xProjLast_apply,
    Fin.snoc_init_self, permVec_apply, permVec_apply, swapLast_swapLast, snoc_init_eq_update,
    swapLast_apply_last, ← swapLast_update, swapLast_swapLast, add_single_eq_update]

theorem had_eq_conj {m : ℕ} (i : Fin (m + 1)) (v : Fin (2 ^ (m + 1)) → ℂ) :
    had i v = permVec 2 (swapLast i) (hadLast (permVec 2 (swapLast i) v)) := by
  funext idx
  obtain ⟨x, rfl⟩ := (digitsP 2 (m + 1)).symm.surjective idx
  rw [had_apply, permVec_apply, ← Fin.snoc_init_self (swapLast i x), hadLast_apply,
    permVec_apply, permVec_apply, snoc_init_eq_update, snoc_init_eq_update,
    swapLast_apply_last, ← swapLast_update, ← swapLast_update, swapLast_swapLast,
    swapLast_swapLast]

theorem IsStabP.cnot {m : ℕ} (c t : Fin m) (h : c ≠ t) {v : Fin (2 ^ m) → ℂ} (hv : IsStabP 2 v) :
    IsStabP 2 (cnot c t h v) :=
  hv.permVec_linear (cnotEquiv 2 c t h)

theorem IsStabP.sgate {m : ℕ} (i : Fin m) (k : ℕ) {v : Fin (2 ^ m) → ℂ} (hv : IsStabP 2 v) :
    IsStabP 2 (sgate i k v) :=
  hv.phaseVec (isQuadPhase_sGate i k)

theorem IsStabP.zproj {m : ℕ} (i : Fin (m + 1)) (a : ZMod 2) {v : Fin (2 ^ (m + 1)) → ℂ}
    (hv : IsStabP 2 v) : zproj i a v = 0 ∨ IsStabP 2 (zproj i a v) := by
  rw [zproj_eq_conj]
  have hs : IsStabP 2 (permVec 2 (swapLast i) v) :=
    hv.permVec_linear (wireEquiv 2 (Equiv.swap i (Fin.last m)))
  rcases hs.zProjLast a with h | h
  · left
    rw [h]
    funext idx
    simp [permVec]
  · right
    exact h.permVec_linear (wireEquiv 2 (Equiv.swap i (Fin.last m)))

theorem IsStabP.xproj {m : ℕ} (i : Fin (m + 1)) {v : Fin (2 ^ (m + 1)) → ℂ}
    (hv : IsStabP 2 v) : xproj i v = 0 ∨ IsStabP 2 (xproj i v) := by
  rw [xproj_eq_conj]
  have hs : IsStabP 2 (permVec 2 (swapLast i) v) :=
    hv.permVec_linear (wireEquiv 2 (Equiv.swap i (Fin.last m)))
  rcases hs.xProjLast with h | h
  · left
    rw [h]
    funext idx
    simp [permVec]
  · right
    exact h.permVec_linear (wireEquiv 2 (Equiv.swap i (Fin.last m)))

theorem IsStabP.had {m : ℕ} (i : Fin (m + 1)) {v : Fin (2 ^ (m + 1)) → ℂ}
    (hv : IsStabP 2 v) : had i v = 0 ∨ IsStabP 2 (had i v) := by
  rw [had_eq_conj]
  have hs : IsStabP 2 (permVec 2 (swapLast i) v) :=
    hv.permVec_linear (wireEquiv 2 (Equiv.swap i (Fin.last m)))
  rcases hs.hadLast with h | h
  · left
    rw [h]
    funext idx
    simp [permVec]
  · right
    exact h.permVec_linear (wireEquiv 2 (Equiv.swap i (Fin.last m)))

theorem stabRankP_cnot_eq {m : ℕ} (c t : Fin m) (h : c ≠ t) (ψ : Fin (2 ^ m) → ℂ) :
    stabRankP 2 (cnot c t h ψ) = stabRankP 2 ψ := by
  have := stabRankP_permVec_affine_eq (cnotEquiv 2 c t h) 0 ψ
  simpa [cnot] using this

theorem stabRankP_sgate_le {m : ℕ} (i : Fin m) (k : ℕ) (ψ : Fin (2 ^ m) → ℂ) :
    stabRankP 2 (sgate i k ψ) ≤ stabRankP 2 ψ :=
  stabRankP_phaseVec_le (isQuadPhase_sGate i k) ψ

theorem stabRankP_swapLast_eq {m : ℕ} (i : Fin (m + 1)) (ψ : Fin (2 ^ (m + 1)) → ℂ) :
    stabRankP 2 (permVec 2 (swapLast i) ψ) = stabRankP 2 ψ := by
  have := stabRankP_permVec_affine_eq (wireEquiv 2 (Equiv.swap i (Fin.last m))) 0 ψ
  simpa [swapLast] using this

theorem stabRankP_zproj_le {m : ℕ} (i : Fin (m + 1)) (a : ZMod 2) (ψ : Fin (2 ^ (m + 1)) → ℂ) :
    stabRankP 2 (zproj i a ψ) ≤ stabRankP 2 ψ := by
  rw [zproj_eq_conj, stabRankP_swapLast_eq]
  exact le_trans (stabRankP_zProjLast_le a _) (le_of_eq (stabRankP_swapLast_eq i ψ))

theorem stabRankP_xproj_le {m : ℕ} (i : Fin (m + 1)) (ψ : Fin (2 ^ (m + 1)) → ℂ) :
    stabRankP 2 (xproj i ψ) ≤ stabRankP 2 ψ := by
  rw [xproj_eq_conj, stabRankP_swapLast_eq]
  exact le_trans (stabRankP_xProjLast_le _) (le_of_eq (stabRankP_swapLast_eq i ψ))

theorem stabRankP_had_le {m : ℕ} (i : Fin (m + 1)) (ψ : Fin (2 ^ (m + 1)) → ℂ) :
    stabRankP 2 (had i ψ) ≤ stabRankP 2 ψ := by
  rw [had_eq_conj, stabRankP_swapLast_eq]
  exact le_trans (stabRankP_hadLast_le _) (le_of_eq (stabRankP_swapLast_eq i ψ))

/-! ### Commutation with an appended qubit -/

theorem snocQubit_apply' {n : ℕ} (f : ZMod 2 → ℂ) (v : Fin (2 ^ n) → ℂ) (y : Fin (n + 1) → ZMod 2) :
    snocQubit 2 f v ((digitsP 2 (n + 1)).symm y)
      = v ((digitsP 2 n).symm (Fin.init y)) * f (y (Fin.last n)) := by
  simp [snocQubit]

theorem cnot_snocQubit {m : ℕ} (c t : Fin (m + 1)) (h : Fin.castSucc c ≠ Fin.castSucc t)
    (f : ZMod 2 → ℂ) (v : Fin (2 ^ (m + 1)) → ℂ) :
    cnot (Fin.castSucc c) (Fin.castSucc t) h (snocQubit 2 f v)
      = snocQubit 2 f (cnot c t (fun e => h (congrArg Fin.castSucc e)) v) := by
  funext idx
  obtain ⟨y, rfl⟩ := (digitsP 2 (m + 1 + 1)).symm.surjective idx
  rw [cnot_apply, snocQubit_apply', snocQubit_apply', cnot_apply, init_add_single_castSucc,
    add_single_castSucc_last]
  rfl

theorem sgate_snocQubit {m : ℕ} (i : Fin (m + 1)) (k : ℕ) (f : ZMod 2 → ℂ)
    (v : Fin (2 ^ (m + 1)) → ℂ) :
    sgate (Fin.castSucc i) k (snocQubit 2 f v) = snocQubit 2 f (sgate i k v) := by
  funext idx
  obtain ⟨y, rfl⟩ := (digitsP 2 (m + 1 + 1)).symm.surjective idx
  rw [sgate_apply, snocQubit_apply', snocQubit_apply', sgate_apply]
  simp only [Fin.init]
  ring

theorem zproj_snocQubit {m : ℕ} (i : Fin (m + 1)) (a : ZMod 2) (f : ZMod 2 → ℂ)
    (v : Fin (2 ^ (m + 1)) → ℂ) :
    zproj (Fin.castSucc i) a (snocQubit 2 f v) = snocQubit 2 f (zproj i a v) := by
  funext idx
  obtain ⟨y, rfl⟩ := (digitsP 2 (m + 1 + 1)).symm.surjective idx
  rw [zproj_apply, snocQubit_apply', snocQubit_apply', zproj_apply]
  simp only [Fin.init]
  split_ifs <;> simp

theorem xproj_snocQubit {m : ℕ} (i : Fin (m + 1)) (f : ZMod 2 → ℂ)
    (v : Fin (2 ^ (m + 1)) → ℂ) :
    xproj (Fin.castSucc i) (snocQubit 2 f v) = snocQubit 2 f (xproj i v) := by
  funext idx
  obtain ⟨y, rfl⟩ := (digitsP 2 (m + 1 + 1)).symm.surjective idx
  rw [xproj_apply, snocQubit_apply', snocQubit_apply', snocQubit_apply', xproj_apply,
    init_add_single_castSucc, add_single_castSucc_last]
  ring

theorem had_snocQubit {m : ℕ} (i : Fin (m + 1)) (f : ZMod 2 → ℂ)
    (v : Fin (2 ^ (m + 1)) → ℂ) :
    had (Fin.castSucc i) (snocQubit 2 f v) = snocQubit 2 f (had i v) := by
  funext idx
  obtain ⟨y, rfl⟩ := (digitsP 2 (m + 1 + 1)).symm.surjective idx
  rw [had_apply, snocQubit_apply', snocQubit_apply', snocQubit_apply', had_apply,
    Fin.init_update_castSucc, Fin.init_update_castSucc, update_castSucc_last,
    update_castSucc_last]
  simp only [Fin.init]
  ring

end StabRank
