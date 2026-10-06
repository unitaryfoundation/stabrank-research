/-
**The Pauli-projector lemma** (plan P3 of `PLAN.md`; Lemma `lem:projections`,
item 1, of the paper): for a Hermitian `μ X^a Z^z` and a stabilizer state
`s`, `(1 + μ X^a Z^z) s / 2` is zero or a stabilizer state
(`IsStabP.pauliProj`), hence `χ(Π ψ) ≤ χ(ψ)` for every `ψ`
(`stabRankP_pauliProj_le`), and a decomposition with a term killed by `Π`
gives `χ(Π ψ) + 1 ≤ |S|` (`stabRankP_pauliProj_add_one_le`).

The proof reduces `(a, z)` to the base cases of `Dicke.W.PauliBase` by the
conjugations of `Dicke.W.PauliConj` and `Dicke.W.PauliPhase`, each of which
transfers the stabilizer-or-zero property backwards
(`pauliProj_stab_of_*`), along a descending measure
(`stabProj_of_descent`, strong induction):

* `a_i = 1`: `CNOT(i, t)` for each other `t` with `a_t = 1` clears `a_t`
  (measure: the number of such `t`), reaching `a = e_i`;
* `a = e_i`: `CZ(i, j)` for each `j ≠ i` with `z_j = 1` clears `z_j`
  (measure: the number of such `j`), then `S_i` clears `z_i`, reaching
  `(e_i, 0)`, the base `(1 ± X_i)/2`;
* `a = 0`, `z_i = 1`: `CNOT(j, i)` for each other `j` with `z_j = 1` clears
  `z_j`, reaching `(0, e_i)`, which is the `Z`-projector `zproj i` of
  `Dicke.WireOps`;
* `a = 0`, `z = 0`: `(1 + μ)/2` with `μ = ±1`.
-/
import Dicke.W.PauliBase

namespace StabRank

open Stabilizer

/-- The property to be proved of the data `(a, z, μ)`. -/
def StabProj {n : ℕ} (a z : Fin n → ZMod 2) (μ : ℂ) : Prop :=
  ∀ s : Fin (2 ^ n) → ℂ, IsStabP 2 s → pauliProj a z μ s = 0 ∨ IsStabP 2 (pauliProj a z μ s)

/-! ### Strong induction along a measure -/

theorem stabProj_of_descent {n : ℕ} (f : (Fin n → ZMod 2) → (Fin n → ZMod 2) → ℕ)
    (P : (Fin n → ZMod 2) → (Fin n → ZMod 2) → ℂ → Prop)
    (step : ∀ a z μ, P a z μ → StabProj a z μ ∨
      ∃ a' z' μ', P a' z' μ' ∧ f a' z' < f a z ∧ (StabProj a' z' μ' → StabProj a z μ)) :
    ∀ a z μ, P a z μ → StabProj a z μ := by
  suffices h : ∀ N, ∀ a z μ, P a z μ → f a z = N → StabProj a z μ from
    fun a z μ hP => h _ a z μ hP rfl
  intro N
  refine Nat.strong_induction_on N ?_
  intro N ih a z μ hP hN
  rcases step a z μ hP with h | ⟨a', z', μ', hP', hlt, himp⟩
  · exact h
  · exact himp (ih (f a' z') (hN ▸ hlt) a' z' μ' hP' rfl)

/-! ### Bits of `a + e_t u` -/

theorem add_single_apply_same {n : ℕ} (a : Fin n → ZMod 2) (t : Fin n) (u : ZMod 2) :
    (a + Pi.single t u : Fin n → ZMod 2) t = a t + u := by
  simp

theorem add_single_apply_ne {n : ℕ} (a : Fin n → ZMod 2) {t s : Fin n} (h : s ≠ t) (u : ZMod 2) :
    (a + Pi.single t u : Fin n → ZMod 2) s = a s := by
  simp [Pi.single_eq_of_ne h]

theorem zmod2_one_add_one : (1 : ZMod 2) + 1 = 0 := by decide

/-- Flipping the bit `t` of `a` from `1` to `0` removes `t` from the set of
    ones and leaves the other bits, so the count of ones away from `i` drops. -/
theorem card_filter_add_single_lt {n : ℕ} (a : Fin n → ZMod 2) (i t : Fin n) (hti : t ≠ i)
    (hat : a t = 1) :
    (Finset.univ.filter fun s => s ≠ i ∧ (a + Pi.single t 1 : Fin n → ZMod 2) s = 1).card
      < (Finset.univ.filter fun s => s ≠ i ∧ a s = 1).card := by
  refine lt_of_le_of_lt (Finset.card_le_card ?_)
    (Finset.card_erase_lt_of_mem (Finset.mem_filter.mpr ⟨Finset.mem_univ t, hti, hat⟩))
  intro s hs
  rw [Finset.mem_filter] at hs
  obtain ⟨-, hsi, has⟩ := hs
  have hst : s ≠ t := by
    rintro rfl
    rw [add_single_apply_same, hat, zmod2_one_add_one] at has
    exact zero_ne_one has
  rw [add_single_apply_ne a hst] at has
  rw [Finset.mem_erase, Finset.mem_filter]
  exact ⟨hst, Finset.mem_univ s, hsi, has⟩

/-- If no bit away from `i` is one, the string is `e_i a_i`. -/
theorem eq_single_of_filter_empty {n : ℕ} (a : Fin n → ZMod 2) (i : Fin n)
    (h0 : (Finset.univ.filter fun s => s ≠ i ∧ a s = 1) = ∅) : a = Pi.single i (a i) := by
  funext s
  by_cases hsi : s = i
  · subst hsi
    simp
  · rw [Pi.single_eq_of_ne hsi]
    have := Finset.filter_eq_empty_iff.mp h0 (Finset.mem_univ s)
    rcases zmod2_cases (a s) with h | h
    · exact h
    · exact absurd ⟨hsi, h⟩ this

/-! ### `a = 0`, `z = e_i`: the `Z`-projector -/

theorem pauliProj_zero_single_one {m : ℕ} (i : Fin (m + 1)) (v : Fin (2 ^ (m + 1)) → ℂ) :
    pauliProj 0 (Pi.single i 1) 1 v = zproj i 0 v := by
  funext idx
  obtain ⟨x, rfl⟩ := (digitsP 2 (m + 1)).symm.surjective idx
  rw [pauliProj_apply, zproj_apply, add_zero, zdot_single_left, zmod2_val_one, one_mul]
  rcases zmod2_cases (x i) with h | h <;> rw [h]
  · rw [if_pos rfl, zmod2_val_zero, pow_zero]
    ring
  · rw [if_neg (by decide), zmod2_val_one, pow_one]
    ring

theorem pauliProj_zero_single_neg_one {m : ℕ} (i : Fin (m + 1)) (v : Fin (2 ^ (m + 1)) → ℂ) :
    pauliProj 0 (Pi.single i 1) (-1) v = zproj i 1 v := by
  funext idx
  obtain ⟨x, rfl⟩ := (digitsP 2 (m + 1)).symm.surjective idx
  rw [pauliProj_apply, zproj_apply, add_zero, zdot_single_left, zmod2_val_one, one_mul]
  rcases zmod2_cases (x i) with h | h <;> rw [h]
  · rw [if_neg (by decide), zmod2_val_zero, pow_zero]
    ring
  · rw [if_pos rfl, zmod2_val_one, pow_one]
    ring

theorem stabProj_zero_single {m : ℕ} (i : Fin (m + 1)) {μ : ℂ}
    (hμ : IsHermPauli (0 : Fin (m + 1) → ZMod 2) (Pi.single i 1) μ) :
    StabProj (0 : Fin (m + 1) → ZMod 2) (Pi.single i 1) μ := by
  unfold IsHermPauli at hμ
  rw [zdot_single_left, Pi.zero_apply, zmod2_val_zero, mul_zero, pow_zero, mul_one, sq,
    mul_self_eq_one_iff] at hμ
  intro s hs
  rcases hμ with rfl | rfl
  · rw [pauliProj_zero_single_one]
    exact hs.zproj i 0
  · rw [pauliProj_zero_single_neg_one]
    exact hs.zproj i 1

/-! ### `a = 0`, `z_i = 1` -/

theorem stabProj_zero_of_apply_one {m : ℕ} (i : Fin (m + 1)) :
    ∀ (z : Fin (m + 1) → ZMod 2) (μ : ℂ), z i = 1 →
      IsHermPauli (0 : Fin (m + 1) → ZMod 2) z μ → StabProj (0 : Fin (m + 1) → ZMod 2) z μ := by
  refine fun z μ hzi hμ => stabProj_of_descent
    (fun _ z => (Finset.univ.filter fun j => j ≠ i ∧ z j = 1).card)
    (fun a z μ => a = 0 ∧ z i = 1 ∧ IsHermPauli a z μ) ?_ _ z μ ⟨rfl, hzi, hμ⟩
  rintro a z μ ⟨rfl, hzi, hμ⟩
  by_cases h0 : (Finset.univ.filter fun j => j ≠ i ∧ z j = 1) = ∅
  · left
    have hz := eq_single_of_filter_empty z i h0
    rw [hzi] at hz
    subst hz
    exact stabProj_zero_single i hμ
  · right
    obtain ⟨j, hj⟩ := Finset.nonempty_iff_ne_empty.mpr h0
    rw [Finset.mem_filter] at hj
    obtain ⟨-, hji, hzj⟩ := hj
    have htr := pauliProj_stab_of_permVec (cnotEquiv 2 j i hji) (isParityTranspose_cnotEquiv j i hji)
      0 z μ
    have hc := hμ.conj (cnotEquiv 2 j i hji) (isParityTranspose_cnotEquiv j i hji)
    rw [map_zero] at htr hc
    simp only [hzi] at htr hc ⊢
    refine ⟨0, z + Pi.single j 1, μ, ⟨rfl, ?_, hc⟩, ?_, htr⟩
    · rw [add_single_apply_ne z (fun h => hji h.symm)]
      exact hzi
    · exact card_filter_add_single_lt z i j hji hzj

/-! ### `a = e_i` -/

theorem stabProj_single {m : ℕ} (i : Fin (m + 1)) :
    ∀ (z : Fin (m + 1) → ZMod 2) (μ : ℂ),
      IsHermPauli (Pi.single i 1 : Fin (m + 1) → ZMod 2) z μ →
      StabProj (Pi.single i 1 : Fin (m + 1) → ZMod 2) z μ := by
  refine fun z μ hμ => stabProj_of_descent
    (fun _ z => (Finset.univ.filter fun j => j ≠ i ∧ z j = 1).card)
    (fun a z μ => a = Pi.single i 1 ∧ IsHermPauli a z μ) ?_ _ z μ ⟨rfl, hμ⟩
  rintro a z μ ⟨rfl, hμ⟩
  by_cases h0 : (Finset.univ.filter fun j => j ≠ i ∧ z j = 1) = ∅
  · left
    have hz := eq_single_of_filter_empty z i h0
    rcases zmod2_cases (z i) with hzi | hzi
    · rw [hzi, Pi.single_zero] at hz
      subst hz
      exact pauliProj_stab_single i hμ
    · rw [hzi] at hz
      subst hz
      have hμ' := hμ.sgate i 1
      have htr := pauliProj_stab_of_sgate i 1 (Pi.single i 1) (Pi.single i 1) μ
      have h1 : (Pi.single i 1 : Fin (m + 1) → ZMod 2)
          + Pi.single i (((1 : ℕ) : ZMod 2) * (Pi.single i (1 : ZMod 2) : Fin (m + 1) → ZMod 2) i)
          = 0 := by
        rw [Pi.single_eq_same, Nat.cast_one, one_mul, ← Pi.single_add, zmod2_one_add_one,
          Pi.single_zero]
      rw [h1] at hμ' htr
      exact htr (pauliProj_stab_single i hμ')
  · right
    obtain ⟨j, hj⟩ := Finset.nonempty_iff_ne_empty.mpr h0
    rw [Finset.mem_filter] at hj
    obtain ⟨-, hji, hzj⟩ := hj
    have haj : (Pi.single i (1 : ZMod 2) : Fin (m + 1) → ZMod 2) j = 0 := Pi.single_eq_of_ne hji 1
    have hai : (Pi.single i (1 : ZMod 2) : Fin (m + 1) → ZMod 2) i = 1 := Pi.single_eq_same i 1
    have htr := pauliProj_stab_of_czgate i j (Pi.single i 1) z μ
    have hc := hμ.czgate i j
    rw [haj, hai, Pi.single_zero, add_zero] at htr hc
    refine ⟨Pi.single i 1, z + Pi.single j 1, _, ⟨rfl, hc⟩, ?_, htr⟩
    exact card_filter_add_single_lt z i j hji hzj

/-! ### `a_i = 1` -/

theorem stabProj_of_apply_one {m : ℕ} (i : Fin (m + 1)) :
    ∀ (a z : Fin (m + 1) → ZMod 2) (μ : ℂ), a i = 1 → IsHermPauli a z μ → StabProj a z μ := by
  refine fun a z μ hai hμ => stabProj_of_descent
    (fun a _ => (Finset.univ.filter fun t => t ≠ i ∧ a t = 1).card)
    (fun a z μ => a i = 1 ∧ IsHermPauli a z μ) ?_ a z μ ⟨hai, hμ⟩
  rintro a z μ ⟨hai, hμ⟩
  by_cases h0 : (Finset.univ.filter fun t => t ≠ i ∧ a t = 1) = ∅
  · left
    have ha := eq_single_of_filter_empty a i h0
    rw [hai] at ha
    subst ha
    exact stabProj_single i z μ hμ
  · right
    obtain ⟨t, ht⟩ := Finset.nonempty_iff_ne_empty.mpr h0
    rw [Finset.mem_filter] at ht
    obtain ⟨-, hti, hat⟩ := ht
    have hit : i ≠ t := fun h => hti h.symm
    have htr := pauliProj_stab_of_permVec (cnotEquiv 2 i t hit) (isParityTranspose_cnotEquiv i t hit)
      a z μ
    have hc := hμ.conj (cnotEquiv 2 i t hit) (isParityTranspose_cnotEquiv i t hit)
    rw [cnotEquiv_symm_apply, hai] at htr hc
    have h1 : (a + Pi.single t 1 : Fin (m + 1) → ZMod 2) i = 1 := by
      rw [add_single_apply_ne a hit]
      exact hai
    have hlt := card_filter_add_single_lt a i t hti hat
    refine ⟨a + Pi.single t 1, z + Pi.single i (z t), μ, ?_⟩
    exact ⟨⟨h1, hc⟩, hlt, htr⟩

/-! ### The lemma -/

/-- **A Pauli projector maps a stabilizer state to a stabilizer state or
    zero.** -/
theorem IsStabP.pauliProj {n : ℕ} {a z : Fin n → ZMod 2} {μ : ℂ} (hμ : IsHermPauli a z μ)
    {s : Fin (2 ^ n) → ℂ} (hs : IsStabP 2 s) :
    pauliProj a z μ s = 0 ∨ IsStabP 2 (pauliProj a z μ s) := by
  cases n with
  | zero =>
    have ha : a = 0 := funext fun i => i.elim0
    have hz : z = 0 := funext fun i => i.elim0
    subst ha hz
    exact pauliProj_stab_zero_zero hμ s hs
  | succ m =>
    by_cases ha : a = 0
    · subst ha
      by_cases hz : z = 0
      · subst hz
        exact pauliProj_stab_zero_zero hμ s hs
      · obtain ⟨i, hi⟩ := Function.ne_iff.mp hz
        rw [Pi.zero_apply, zmod2_ne_zero_iff] at hi
        exact stabProj_zero_of_apply_one i z μ hi hμ s hs
    · obtain ⟨i, hi⟩ := Function.ne_iff.mp ha
      rw [Pi.zero_apply, zmod2_ne_zero_iff] at hi
      exact stabProj_of_apply_one i a z μ hi hμ s hs

/-- **Projection monotonicity**: `χ(Π ψ) ≤ χ(ψ)`. -/
theorem stabRankP_pauliProj_le {n : ℕ} {a z : Fin n → ZMod 2} {μ : ℂ} (hμ : IsHermPauli a z μ)
    (ψ : Fin (2 ^ n) → ℂ) : stabRankP 2 (pauliProj a z μ ψ) ≤ stabRankP 2 ψ :=
  stabRankP_pauliProj_le_of a z μ (fun _ hs => IsStabP.pauliProj hμ hs) ψ

/-- **One term killed**: a decomposition `S` of `ψ` into stabilizer states
    with a term `σ₀` annihilated by `Π` gives `χ(Π ψ) + 1 ≤ |S|`. -/
theorem stabRankP_pauliProj_add_one_le {n : ℕ} {a z : Fin n → ZMod 2} {μ : ℂ}
    (hμ : IsHermPauli a z μ) (ψ : Fin (2 ^ n) → ℂ) (S : Finset (Fin (2 ^ n) → ℂ))
    (hS : ∀ σ ∈ S, IsStabP 2 σ) (hspan : ψ ∈ Submodule.span ℂ (S : Set (Fin (2 ^ n) → ℂ)))
    {σ₀ : Fin (2 ^ n) → ℂ} (hσ₀ : σ₀ ∈ S) (hkill : pauliProj a z μ σ₀ = 0) :
    stabRankP 2 (pauliProj a z μ ψ) + 1 ≤ S.card :=
  stabRankP_pauliProj_add_one_le_of a z μ (fun _ hs => IsStabP.pauliProj hμ hs) ψ S hS hspan
    hσ₀ hkill

end StabRank
