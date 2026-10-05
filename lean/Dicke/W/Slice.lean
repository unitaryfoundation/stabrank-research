/-
The slice computations of the weighted class (plan W1 of `PLAN.md`; the
restriction computation in the proof of the weighted form of `thm:W`).

`WBump m b β ψ` is the class `WLike m` with one more point mass `β |b⟩` at a
string `b` (any `β`, possibly cancelling); `WLike m ψ` is `WBump m b 0 ψ`
for every `b`, and `WBump m 0 β ψ` is again `WLike m ψ`. The facts:

* `WBump.swapLast`: the class is closed under the wire swap `(p, last)`,
  with the coefficients permuted;
* `WBump.sliceP_zero`: if `b_last = 1`, the slice at `x_last = 0` kills the
  bump and `e_last`, and lies in `WLike m` (one qubit fewer);
* `WLike.slice_pauliProj`: for `ψ ∈ WLike (m+2)` and `a_last = 1`, the slice
  of `(1 + μ X^a Z^z) ψ / 2` at `x_last = 0` is half a `WBump (m+1)` vector
  with bump at `ā = init a`, Equation (xsparse) of the paper;
* `WLike.exists_wLike_le`: for `a ≠ 0`, there is `φ ∈ WLike m` with
  `χ(φ) ≤ χ(Π ψ)`, by the three branches `ā = 0`, `ā = e_k`, `|ā| ≥ 2` of
  the paper, the last two merged (slice at a coordinate `p` with `ā_p = 1`).
-/
import Dicke.W.ProjSep
import Dicke.W.Statement

namespace StabRank

open Stabilizer

/-! ### Strings: `snoc`, `single`, and sums over `Fin (m + 1)` -/

theorem vec_add_self {n : ℕ} (u : Fin n → ZMod 2) : u + u = 0 :=
  funext fun i => zmod2_add_self (u i)

theorem vec_add_eq_zero_iff {n : ℕ} (u v : Fin n → ZMod 2) : u + v = 0 ↔ u = v := by
  constructor
  · intro h
    have := congrArg (fun w => w + v) h
    simp only [add_assoc, vec_add_self, add_zero, zero_add] at this
    exact this
  · rintro rfl
    exact vec_add_self u

theorem zero_eq_snoc {m : ℕ} : (0 : Fin (m + 1) → ZMod 2) = Fin.snoc 0 0 := by
  funext j
  refine Fin.lastCases ?_ (fun j => ?_) j
  · simp [Fin.snoc_last]
  · simp [Fin.snoc_castSucc]

theorem snoc_eq_zero_iff {m : ℕ} (y : Fin m → ZMod 2) (u : ZMod 2) :
    (Fin.snoc y u : Fin (m + 1) → ZMod 2) = 0 ↔ y = 0 ∧ u = 0 := by
  rw [zero_eq_snoc, Fin.snoc_inj]

theorem single_castSucc_eq_snoc {m : ℕ} (i : Fin m) :
    (Pi.single (Fin.castSucc i) (1 : ZMod 2) : Fin (m + 1) → ZMod 2)
      = Fin.snoc (Pi.single i 1) 0 := by
  funext j
  refine Fin.lastCases ?_ (fun j => ?_) j
  · rw [Fin.snoc_last, Pi.single_eq_of_ne (Fin.castSucc_lt_last i).ne']
  · rw [Fin.snoc_castSucc, Pi.single_apply, Pi.single_apply]
    simp only [Fin.castSucc_inj]

theorem single_last_eq_snoc {m : ℕ} :
    (Pi.single (Fin.last m) (1 : ZMod 2) : Fin (m + 1) → ZMod 2) = Fin.snoc 0 1 := by
  funext j
  refine Fin.lastCases ?_ (fun j => ?_) j
  · simp [Fin.snoc_last]
  · rw [Fin.snoc_castSucc, Pi.single_eq_of_ne (Fin.castSucc_lt_last j).ne]
    rfl

theorem snoc_add_snoc {m : ℕ} (y y' : Fin m → ZMod 2) (u u' : ZMod 2) :
    (Fin.snoc y u : Fin (m + 1) → ZMod 2) + Fin.snoc y' u' = Fin.snoc (y + y') (u + u') := by
  funext j
  refine Fin.lastCases ?_ (fun j => ?_) j
  · simp [Fin.snoc_last]
  · simp [Fin.snoc_castSucc]

theorem sum_ite_single_snoc {m : ℕ} (y : Fin m → ZMod 2) (u : ZMod 2) (α : Fin (m + 1) → ℂ) :
    (∑ i : Fin (m + 1), if (Fin.snoc y u : Fin (m + 1) → ZMod 2) = Pi.single i 1 then α i else 0)
      = (∑ i : Fin m, if y = Pi.single i 1 ∧ u = 0 then α (Fin.castSucc i) else 0)
        + (if y = 0 ∧ u = 1 then α (Fin.last m) else 0) := by
  rw [Fin.sum_univ_castSucc]
  congr 1
  · refine Finset.sum_congr rfl fun i _ => ?_
    rw [single_castSucc_eq_snoc]
    simp only [Fin.snoc_inj]
  · rw [single_last_eq_snoc]
    simp only [Fin.snoc_inj]

theorem sliceP_apply_symm {n : ℕ} (v : Fin (2 ^ (n + 1)) → ℂ) (a : ZMod 2) (y : Fin n → ZMod 2) :
    sliceP 2 v a ((digitsP 2 n).symm y) = v ((digitsP 2 (n + 1)).symm (Fin.snoc y a)) := by
  simp [sliceP]

theorem zmod2_zero_ne_one' : (0 : ZMod 2) ≠ 1 := by decide

/-! ### The class with a bump -/

/-- `ζ |0^m⟩ + Σ_i α_i |e_i⟩ + β |b⟩` with every `α_i ≠ 0`. -/
def WBump (m : ℕ) (b : Fin m → ZMod 2) (β : ℂ) (ψ : Fin (2 ^ m) → ℂ) : Prop :=
  ∃ (ζ : ℂ) (α : Fin m → ℂ), (∀ i, α i ≠ 0) ∧
    ∀ x : Fin m → ZMod 2, ψ ((digitsP 2 m).symm x)
      = (if x = 0 then ζ else 0) + (∑ i, if x = Pi.single i 1 then α i else 0)
        + (if x = b then β else 0)

theorem WLike.wBump {m : ℕ} {ψ : Fin (2 ^ m) → ℂ} (h : WLike m ψ) (b : Fin m → ZMod 2) :
    WBump m b 0 ψ := by
  obtain ⟨ζ, α, hα, hψ⟩ := h
  exact ⟨ζ, α, hα, fun x => by rw [hψ x]; simp⟩

theorem WBump.wLike_of_zero {m : ℕ} {β : ℂ} {ψ : Fin (2 ^ m) → ℂ} (h : WBump m 0 β ψ) :
    WLike m ψ := by
  obtain ⟨ζ, α, hα, hψ⟩ := h
  refine ⟨ζ + β, α, hα, fun x => ?_⟩
  rw [hψ x]
  split_ifs <;> ring

/-- Nonzero scalars preserve the class (the coefficients are rescaled). -/
theorem WBump.smul {m : ℕ} {b : Fin m → ZMod 2} {β : ℂ} {ψ : Fin (2 ^ m) → ℂ}
    (h : WBump m b β ψ) {c : ℂ} (hc : c ≠ 0) :
    WBump m b (c * β) (fun idx => c * ψ idx) := by
  obtain ⟨ζ, α, hα, hψ⟩ := h
  refine ⟨c * ζ, fun i => c * α i, fun i => mul_ne_zero hc (hα i), fun x => ?_⟩
  simp only [hψ x, mul_add, Finset.mul_sum, mul_ite, mul_zero]

/-! ### Closure under a wire swap -/

theorem swapLast_zero {m : ℕ} (p : Fin (m + 1)) : swapLast p (0 : Fin (m + 1) → ZMod 2) = 0 := by
  funext j
  simp [swapLast_apply]

theorem swapLast_eq_iff {m : ℕ} (p : Fin (m + 1)) (u v : Fin (m + 1) → ZMod 2) :
    swapLast p u = v ↔ u = swapLast p v := by
  constructor
  · rintro rfl
    rw [swapLast_swapLast]
  · rintro rfl
    rw [swapLast_swapLast]

theorem swapLast_single {m : ℕ} (p i : Fin (m + 1)) :
    swapLast p (Pi.single i 1 : Fin (m + 1) → ZMod 2) = Pi.single (Equiv.swap p (Fin.last m) i) 1 := by
  funext j
  simp only [swapLast_apply, Function.comp_apply, Pi.single_apply]
  congr 1
  apply propext
  constructor
  · intro h
    rw [← h, Equiv.swap_apply_self]
  · intro h
    rw [h, Equiv.swap_apply_self]

theorem WBump.swapLast {m : ℕ} {b : Fin (m + 1) → ZMod 2} {β : ℂ} {ψ : Fin (2 ^ (m + 1)) → ℂ}
    (h : WBump (m + 1) b β ψ) (p : Fin (m + 1)) :
    WBump (m + 1) (swapLast p b) β (permVec 2 (swapLast p) ψ) := by
  obtain ⟨ζ, α, hα, hψ⟩ := h
  refine ⟨ζ, fun i => α (Equiv.swap p (Fin.last m) i), fun i => hα _, fun x => ?_⟩
  rw [permVec_apply, hψ]
  simp only [swapLast_eq_iff, swapLast_zero, swapLast_single]
  congr 2
  exact Fintype.sum_equiv (Equiv.swap p (Fin.last m)) _ _ fun i => by
    simp [Equiv.swap_apply_self]

theorem WLike.swapLast {m : ℕ} {ψ : Fin (2 ^ (m + 1)) → ℂ} (h : WLike (m + 1) ψ)
    (p : Fin (m + 1)) : WLike (m + 1) (permVec 2 (swapLast p) ψ) := by
  have := (h.wBump 0).swapLast p
  rw [swapLast_zero] at this
  exact this.wLike_of_zero

/-! ### The slice at `x_last = 0` -/

/-- With `b_last = 1`, slicing at `x_last = 0` removes the bump and `e_last`. -/
theorem WBump.sliceP_zero {m : ℕ} {b : Fin (m + 1) → ZMod 2} {β : ℂ} {ψ : Fin (2 ^ (m + 1)) → ℂ}
    (h : WBump (m + 1) b β ψ) (hb : b (Fin.last m) = 1) : WLike m (sliceP 2 ψ 0) := by
  obtain ⟨ζ, α, hα, hψ⟩ := h
  refine ⟨ζ, fun i => α (Fin.castSucc i), fun i => hα _, fun y => ?_⟩
  have hb' : (Fin.snoc y 0 : Fin (m + 1) → ZMod 2) ≠ b := by
    intro h
    have := congrFun h (Fin.last m)
    rw [Fin.snoc_last, hb] at this
    exact zmod2_zero_ne_one' this
  rw [sliceP_apply_symm, hψ, sum_ite_single_snoc, if_neg hb']
  simp [snoc_eq_zero_iff]

/-- `WLike (m + 1)` slices to `WLike m`. -/
theorem WLike.sliceP_zero {m : ℕ} {ψ : Fin (2 ^ (m + 1)) → ℂ} (h : WLike (m + 1) ψ) :
    WLike m (sliceP 2 ψ 0) :=
  (h.wBump (Fin.snoc 0 1)).sliceP_zero (by simp [Fin.snoc_last])

/-! ### The slice of the projected vector -/

/-- **Equation (xsparse).** For `ψ ∈ WLike (m+2)` and `a_last = 1`, twice the
    slice of `(1 + μ X^a Z^z) ψ / 2` at `x_last = 0` is `WBump (m+1)` with
    bump at `ā = init a`. -/
theorem WLike.slice_pauliProj {m : ℕ} {ψ : Fin (2 ^ (m + 2)) → ℂ} (h : WLike (m + 2) ψ)
    (a z : Fin (m + 2) → ZMod 2) (μ : ℂ) (ha : a (Fin.last (m + 1)) = 1) :
    ∃ β, WBump (m + 1) (Fin.init a) β (fun idx => 2 * sliceP 2 (pauliProj a z μ ψ) 0 idx) := by
  obtain ⟨ζ, α, hα, hψ⟩ := h
  refine ⟨μ * ((-1) ^ zdot z (Fin.snoc 0 1) * α (Fin.last (m + 1))), ζ,
    fun i => α (Fin.castSucc i), fun i => hα _, fun y => ?_⟩
  have hsa : (Fin.snoc y 0 : Fin (m + 2) → ZMod 2) + a = Fin.snoc (y + Fin.init a) 1 := by
    conv_lhs => rw [← Fin.snoc_init_self a]
    rw [snoc_add_snoc, ha, zero_add]
  have hexp : ((-1 : ℂ) ^ zdot z (Fin.snoc (y + Fin.init a) 1))
      * (if y = Fin.init a then α (Fin.last (m + 1)) else 0)
      = if y = Fin.init a then (-1) ^ zdot z (Fin.snoc 0 1) * α (Fin.last (m + 1)) else 0 := by
    split_ifs with hy
    · rw [hy, vec_add_self]
    · rw [mul_zero]
  simp only []
  rw [sliceP_apply_symm, pauliProj_apply, hψ, hsa, hψ, sum_ite_single_snoc, sum_ite_single_snoc]
  simp only [snoc_eq_zero_iff, vec_add_eq_zero_iff, and_true, zmod2_zero_ne_one',
    zmod2_zero_ne_one'.symm, and_false, if_false, Finset.sum_const_zero, add_zero, zero_add]
  rw [hexp]
  split_ifs <;> ring

/-! ### The reduction to `m` qubits -/

theorem stabRankP_two_smul {n : ℕ} (v : Fin (2 ^ n) → ℂ) :
    stabRankP 2 (fun idx => 2 * v idx) = stabRankP 2 v := by
  have : (fun idx => 2 * v idx) = (2 : ℂ) • v := by
    funext idx
    simp
  rw [this, stabRankP_smul _ (by norm_num)]

/-- **The projected vector dominates a `WLike m` vector.** -/
theorem WLike.exists_wLike_le {m : ℕ} {ψ : Fin (2 ^ (m + 2)) → ℂ} (h : WLike (m + 2) ψ)
    {a z : Fin (m + 2) → ZMod 2} {μ : ℂ} (ha : a ≠ 0) :
    ∃ φ : Fin (2 ^ m) → ℂ, WLike m φ ∧ stabRankP 2 φ ≤ stabRankP 2 (pauliProj a z μ ψ) := by
  obtain ⟨i, hi⟩ := Function.ne_iff.mp ha
  rw [Pi.zero_apply, zmod2_ne_zero_iff] at hi
  -- move the coordinate `i` to the last wire
  set a' := StabRank.swapLast i a with ha'
  set z' := StabRank.swapLast i z with hz'
  set ψ' := permVec 2 (StabRank.swapLast i) ψ with hψ'
  have ha'last : a' (Fin.last (m + 1)) = 1 := by
    rw [ha', swapLast_apply_last, hi]
  have hψ'W : WLike (m + 2) ψ' := h.swapLast i
  have hrank1 : stabRankP 2 (pauliProj a' z' μ ψ') = stabRankP 2 (pauliProj a z μ ψ) := by
    rw [ha', hz', hψ', ← permVec_swapLast_pauliProj, stabRankP_swapLast_eq]
  -- slice at `x_last = 0`
  obtain ⟨β, hv⟩ := hψ'W.slice_pauliProj a' z' μ ha'last
  set v : Fin (2 ^ (m + 1)) → ℂ := fun idx => 2 * sliceP 2 (pauliProj a' z' μ ψ') 0 idx with hvdef
  have hrank2 : stabRankP 2 v ≤ stabRankP 2 (pauliProj a z μ ψ) := by
    rw [hvdef, stabRankP_two_smul, ← hrank1]
    exact stabRankP_sliceP_le _ _
  by_cases hb : Fin.init a' = 0
  · -- branch `ā = 0`: the bump merges into the origin
    rw [hb] at hv
    refine ⟨sliceP 2 v 0, hv.wLike_of_zero.sliceP_zero, ?_⟩
    exact le_trans (stabRankP_sliceP_le _ _) hrank2
  · -- branch `ā ≠ 0`: slice at a coordinate `p` with `ā_p = 1`
    obtain ⟨p, hp⟩ := Function.ne_iff.mp hb
    rw [Pi.zero_apply, zmod2_ne_zero_iff] at hp
    have hv' := hv.swapLast p
    have hbp : StabRank.swapLast p (Fin.init a') (Fin.last m) = 1 := by
      rw [swapLast_apply_last, hp]
    refine ⟨sliceP 2 (permVec 2 (StabRank.swapLast p) v) 0, hv'.sliceP_zero hbp, ?_⟩
    refine le_trans (stabRankP_sliceP_le _ _) ?_
    rw [stabRankP_swapLast_eq]
    exact hrank2

end StabRank
