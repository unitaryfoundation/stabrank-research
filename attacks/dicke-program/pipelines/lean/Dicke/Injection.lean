/-
The magic state `|T⟩ = |0⟩ + ω|1⟩` and the injection lemma of the transfer
note: `(1 ⊗ ⟨0|) CNOT(i, new) (ψ ⊗ |T⟩) = T_i ψ`, with `T = diag(1, ω)`.

The library works over `ℂ`, so `ω = exp(iπ/4)` (`omega8`), with `ω² = ζ₄ = i`
(`omega8_sq`, `omega8_sq_eq_I`) and `ω⁴ = -1`. The unnormalized magic state
is the one-qubit amplitude `tAmp a = ω^a`, and `magicT m = powVecP 2 tAmp m`
is `|T⟩^{⊗ m}`; `tGate i` and `tGateInv i` are `diag(1, ω)` and
`diag(1, ω⁻¹) = diag(1, ω⁷)` on wire `i`.

`injection_slice_of` is the computation for any one-qubit resource amplitude
`f`: `CNOT(i, last)` followed by the slice at `0` multiplies `ψ` by `f (x_i)`.
With `f = tAmp` this is the injection lemma (`injection_slice`), and with
the resource `S³|T⟩ = |0⟩ + ω⁻¹|1⟩` (`tAmpInv`, obtained from `|T⟩` by the
Clifford `S³` on the resource wire, `sgate_last_snocQubit_tAmp`) it gives
`T†` (`injection_slice_inv`). The wire-keeping forms `injection_zproj` and
`injection_zproj_inv` leave the resource wire in `|0⟩`, which is how the
Toffoli gadget uses them.

`tGate_snocQubit` and `tGateInv_snocQubit` are the commutation of these
diagonal gates with an appended qubit.
-/
import Dicke.WireOps

namespace StabRank

open Stabilizer

/-! ### The eighth root of unity and the magic state -/

/-- `ω = exp(iπ/4)`. -/
noncomputable def omega8 : ℂ := Complex.exp (Real.pi / 4 * Complex.I)

theorem omega8_sq : omega8 ^ 2 = zeta 2 := by
  unfold omega8 zeta
  rw [← Complex.exp_nat_mul, stabPeriod_two]
  congr 1
  push_cast
  ring

theorem omega8_sq_eq_I : omega8 ^ 2 = Complex.I := by
  rw [omega8_sq, zeta_two]

theorem omega8_pow_four : omega8 ^ 4 = -1 := by
  rw [show (4 : ℕ) = 2 * 2 from rfl, pow_mul, omega8_sq_eq_I, Complex.I_sq]

theorem omega8_pow_eight : omega8 ^ 8 = 1 := by
  rw [show (8 : ℕ) = 4 * 2 from rfl, pow_mul, omega8_pow_four]
  norm_num

theorem omega8_ne_zero : omega8 ≠ 0 := Complex.exp_ne_zero _

theorem omega8_pow_mod (n : ℕ) : omega8 ^ n = omega8 ^ (n % 8) :=
  pow_eq_pow_mod n omega8_pow_eight

theorem omega8_pow_reduce (n : ℕ) (h : 8 ≤ n) : omega8 ^ n = omega8 ^ (n - 8) := by
  conv_lhs => rw [← Nat.sub_add_cancel h, pow_add, omega8_pow_eight, mul_one]

theorem omega8_pow_five : omega8 ^ 5 = -omega8 := by
  rw [pow_succ, omega8_pow_four]
  ring

theorem omega8_pow_six : omega8 ^ 6 = -omega8 ^ 2 := by
  rw [show (6 : ℕ) = 4 + 2 from rfl, pow_add, omega8_pow_four]
  ring

theorem omega8_pow_seven : omega8 ^ 7 = -omega8 ^ 3 := by
  rw [show (7 : ℕ) = 4 + 3 from rfl, pow_add, omega8_pow_four]
  ring

theorem zeta_two_eq_omega8_sq : zeta 2 = omega8 ^ 2 := omega8_sq.symm

/-- The unnormalized magic amplitude `|T⟩ = |0⟩ + ω|1⟩`. -/
noncomputable def tAmp (a : ZMod 2) : ℂ := omega8 ^ a.val

/-- The resource `S³|T⟩ = |0⟩ + ω⁻¹|1⟩ = |0⟩ + ω⁷|1⟩`. -/
noncomputable def tAmpInv (a : ZMod 2) : ℂ := omega8 ^ (7 * a.val)

/-- `|T⟩^{⊗ m}`, unnormalized, on digit strings. -/
noncomputable def magicT (m : ℕ) : Fin (2 ^ m) → ℂ := powVecP 2 tAmp m

theorem tAmp_ne_zero : tAmp ≠ 0 := by
  intro h
  have := congrFun h 0
  simp [tAmp] at this

theorem magicT_ne_zero (m : ℕ) : magicT m ≠ 0 := by
  induction m with
  | zero =>
    intro h
    have := congrFun h ((digitsP 2 0).symm Fin.elim0)
    simp [magicT, powVecP] at this
  | succ m ih =>
    intro h
    apply ih
    have h' : sliceP 2 (magicT (m + 1)) 0 = 0 := by rw [h]; funext idx; simp [sliceP]
    rw [← h']
    funext idx
    simp only [magicT, powVecP, sliceP, Equiv.apply_symm_apply, Fin.prod_univ_castSucc,
      Fin.snoc_castSucc, Fin.snoc_last]
    simp [tAmp]

/-- `T = diag(1, ω)` on wire `i`. -/
noncomputable def tGate {m : ℕ} (i : Fin m) (ψ : Fin (2 ^ m) → ℂ) : Fin (2 ^ m) → ℂ :=
  fun idx => omega8 ^ (digitsP 2 m idx i).val * ψ idx

/-- `T† = diag(1, ω⁻¹) = diag(1, ω⁷)` on wire `i`. -/
noncomputable def tGateInv {m : ℕ} (i : Fin m) (ψ : Fin (2 ^ m) → ℂ) : Fin (2 ^ m) → ℂ :=
  fun idx => omega8 ^ (7 * (digitsP 2 m idx i).val) * ψ idx

theorem tGate_apply {m : ℕ} (i : Fin m) (ψ : Fin (2 ^ m) → ℂ) (x : Fin m → ZMod 2) :
    tGate i ψ ((digitsP 2 m).symm x) = omega8 ^ (x i).val * ψ ((digitsP 2 m).symm x) := by
  simp [tGate]

theorem tGateInv_apply {m : ℕ} (i : Fin m) (ψ : Fin (2 ^ m) → ℂ) (x : Fin m → ZMod 2) :
    tGateInv i ψ ((digitsP 2 m).symm x) = omega8 ^ (7 * (x i).val) * ψ ((digitsP 2 m).symm x) := by
  simp [tGateInv]

theorem sliceP_apply' {p : ℕ} [NeZero p] {n : ℕ} (v : Fin (p ^ (n + 1)) → ℂ) (a : ZMod p)
    (x : Fin n → ZMod p) :
    sliceP p v a ((digitsP p n).symm x) = v ((digitsP p (n + 1)).symm (Fin.snoc x a)) := by
  simp [sliceP]

/-! ### The injection lemma -/

/-- `CNOT(i, last)` then the slice at `0`, for a resource amplitude `f`:
    multiplies `ψ` by `f (x_i)`. -/
theorem injection_slice_of {n : ℕ} (i : Fin n) (f : ZMod 2 → ℂ) (ψ : Fin (2 ^ n) → ℂ) :
    sliceP 2 (cnot (Fin.castSucc i) (Fin.last n) (Fin.castSucc_lt_last i).ne
      (snocQubit 2 f ψ)) 0 = fun idx => f (digitsP 2 n idx i) * ψ idx := by
  funext idx
  obtain ⟨x, rfl⟩ := (digitsP 2 n).symm.surjective idx
  rw [sliceP_apply', cnot_apply, Fin.snoc_castSucc, snoc_add_single_last, zero_add,
    snocQubit_apply, Equiv.apply_symm_apply, mul_comm]

/-- **The injection lemma**: `(1 ⊗ ⟨0|) CNOT(i, new) (ψ ⊗ |T⟩) = T_i ψ`. -/
theorem injection_slice {n : ℕ} (i : Fin n) (ψ : Fin (2 ^ n) → ℂ) :
    sliceP 2 (cnot (Fin.castSucc i) (Fin.last n) (Fin.castSucc_lt_last i).ne
      (snocQubit 2 tAmp ψ)) 0 = tGate i ψ :=
  injection_slice_of i tAmp ψ

/-- The resource `|0⟩ + ω⁻¹|1⟩` is `S³|T⟩`, a Clifford image of `|T⟩`. -/
theorem sgate_last_snocQubit_tAmp {n : ℕ} (ψ : Fin (2 ^ n) → ℂ) :
    sgate (Fin.last n) 3 (snocQubit 2 tAmp ψ) = snocQubit 2 tAmpInv ψ := by
  funext idx
  obtain ⟨y, rfl⟩ := (digitsP 2 (n + 1)).symm.surjective idx
  rw [sgate_apply, snocQubit_apply', snocQubit_apply']
  unfold tAmp tAmpInv
  rw [zeta_two_eq_omega8_sq, ← pow_mul]
  ring

/-- **The injection lemma for `T†`**: with the resource `S³|T⟩`. -/
theorem injection_slice_inv {n : ℕ} (i : Fin n) (ψ : Fin (2 ^ n) → ℂ) :
    sliceP 2 (cnot (Fin.castSucc i) (Fin.last n) (Fin.castSucc_lt_last i).ne
      (sgate (Fin.last n) 3 (snocQubit 2 tAmp ψ))) 0 = tGateInv i ψ := by
  rw [sgate_last_snocQubit_tAmp]
  exact injection_slice_of i tAmpInv ψ

theorem zproj_last_eq {n : ℕ} (a : ZMod 2) (v : Fin (2 ^ (n + 1)) → ℂ) :
    zproj (Fin.last n) a v = zProjLast 2 a v := rfl

/-- The point amplitude `|0⟩`. -/
noncomputable def pt0 (u : ZMod 2) : ℂ := if u = 0 then 1 else 0

theorem isStabP_pt0 : IsStabP 2 (powVecP 2 pt0 1) := isStabP_powVecP_one_point 0

/-- The injection with the resource wire kept: it ends in `|0⟩`. -/
theorem injection_zproj {n : ℕ} (i : Fin n) (ψ : Fin (2 ^ n) → ℂ) :
    zproj (Fin.last n) 0 (cnot (Fin.castSucc i) (Fin.last n) (Fin.castSucc_lt_last i).ne
      (snocQubit 2 tAmp ψ)) = snocQubit 2 pt0 (tGate i ψ) := by
  rw [zproj_last_eq, zProjLast_eq_snocQubit, injection_slice]
  rfl

theorem injection_zproj_inv {n : ℕ} (i : Fin n) (ψ : Fin (2 ^ n) → ℂ) :
    zproj (Fin.last n) 0 (cnot (Fin.castSucc i) (Fin.last n) (Fin.castSucc_lt_last i).ne
      (sgate (Fin.last n) 3 (snocQubit 2 tAmp ψ))) = snocQubit 2 pt0 (tGateInv i ψ) := by
  rw [zproj_last_eq, zProjLast_eq_snocQubit, injection_slice_inv]
  rfl

/-! ### Commutation with an appended qubit -/

theorem tGate_snocQubit {m : ℕ} (i : Fin m) (f : ZMod 2 → ℂ) (v : Fin (2 ^ m) → ℂ) :
    tGate (Fin.castSucc i) (snocQubit 2 f v) = snocQubit 2 f (tGate i v) := by
  funext idx
  obtain ⟨y, rfl⟩ := (digitsP 2 (m + 1)).symm.surjective idx
  rw [tGate_apply, snocQubit_apply', snocQubit_apply', tGate_apply]
  simp only [Fin.init]
  ring

theorem tGateInv_snocQubit {m : ℕ} (i : Fin m) (f : ZMod 2 → ℂ) (v : Fin (2 ^ m) → ℂ) :
    tGateInv (Fin.castSucc i) (snocQubit 2 f v) = snocQubit 2 f (tGateInv i v) := by
  funext idx
  obtain ⟨y, rfl⟩ := (digitsP 2 (m + 1)).symm.surjective idx
  rw [tGateInv_apply, snocQubit_apply', snocQubit_apply', tGateInv_apply]
  simp only [Fin.init]
  ring

/-! ### Tensor powers of the magic state as iterated `snocQubit` -/

theorem tensorP_powVecP_zero {n : ℕ} (f : ZMod 2 → ℂ) (ψ : Fin (2 ^ n) → ℂ) :
    tensorP 2 ψ (powVecP 2 f 0) = ψ := by
  rw [tensorP_zero_right]
  simp [powVecP]

theorem tensorP_powVecP_succ {n m : ℕ} (f : ZMod 2 → ℂ) (ψ : Fin (2 ^ n) → ℂ) :
    tensorP 2 (n := n) (m := m + 1) ψ (powVecP 2 f (m + 1))
      = snocQubit 2 f (tensorP 2 ψ (powVecP 2 f m)) := by
  funext idx
  obtain ⟨y, rfl⟩ := (digitsP 2 (n + m + 1)).symm.surjective idx
  rw [snocQubit_apply']
  have e : (digitsP 2 (n + (m + 1))) ((digitsP 2 (n + m + 1)).symm y) = y :=
    Equiv.apply_symm_apply _ _
  simp only [tensorP, powVecP, e, Equiv.apply_symm_apply]
  conv_lhs => rw [← Fin.snoc_init_self y]
  simp only [splitLP_snoc, splitRP_snoc, Fin.prod_univ_castSucc, Fin.snoc_castSucc, Fin.snoc_last]
  ring

/-- `ψ ⊗ |T⟩^{⊗ 4}` as four appended qubits. -/
theorem tensorP_magicT_four {n : ℕ} (ψ : Fin (2 ^ n) → ℂ) :
    tensorP 2 (n := n) (m := 4) ψ (magicT 4)
      = snocQubit 2 tAmp (snocQubit 2 tAmp (snocQubit 2 tAmp (snocQubit 2 tAmp ψ))) := by
  unfold magicT
  rw [tensorP_powVecP_succ, tensorP_powVecP_succ, tensorP_powVecP_succ, tensorP_powVecP_succ,
    tensorP_powVecP_zero]

end StabRank
