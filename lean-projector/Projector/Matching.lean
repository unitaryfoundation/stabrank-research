import Projector.Rate

/-! Only the relative permutation of the two halves is needed. A fixed
first word can match with probability at most the reciprocal of the
size of its weight class. No independence of the errors is used. -/
noncomputable section
namespace Projector.Current
open Finset
variable {k t : ℕ}
abbrev Shuffle (k : ℕ) := Equiv.Perm (Fin k)
def shift (π : Shuffle k) (v : Bits k) : Bits k := v ∘ π
def layer (k w : ℕ) := univ.filter (fun v : Bits k => wt v = w)
def protectedSet (k t : ℕ) : Finset (Bits k) :=
  univ.filter (fun v => (layer k (wt v)).card ≤ 2^t)

lemma layer_equiv (x y : Bits k) (h : wt x = wt y) :
    ∃ π : Shuffle k, shift π x = y := by
  let e := Fintype.equivOfCardEq (α := {i // y i ≠ 0}) (β := {i // x i ≠ 0})
    (by rw [Fintype.card_subtype,Fintype.card_subtype]; exact h.symm)
  refine ⟨e.extendSubtype,?_⟩
  funext i
  change x (e.extendSubtype i) = y i
  by_cases hi : y i ≠ 0
  · rw [Equiv.extendSubtype_apply_of_mem e i hi]
    have b : ∀ a b : Bit, a ≠ 0 → b ≠ 0 → a = b := by decide
    exact b _ _ (e ⟨i,hi⟩).property hi
  · rw [Equiv.extendSubtype_apply_of_not_mem e i hi]
    exact (not_ne_iff.mp (e.toCompl ⟨i,hi⟩).property).trans (not_ne_iff.mp hi).symm

lemma protect_zero (k t : ℕ) : (0 : Bits k) ∈ protectedSet k t := by
  have hh : layer k (wt (0 : Bits k)) ⊆ {(0 : Bits k)} := by
    intro x h
    have hz : wt x = 0 := by simpa [layer,wt] using h
    obtain ⟨π,hπ⟩ := layer_equiv 0 x (by simpa [wt] using hz.symm)
    rw [← hπ]; simp [shift,Function.comp_def]; rfl
  exact mem_filter.mpr ⟨mem_univ _,(card_le_card hh).trans (by rw [card_singleton]; exact Nat.one_le_iff_ne_zero.mpr (by positivity))⟩

lemma protected_size (k t : ℕ) : (protectedSet k t).card ≤ (k+1)*2^t := by
  let A (w : ℕ) := if (layer k w).card ≤ 2^t then layer k w else ∅
  have hs : protectedSet k t ⊆ (range (k+1)).biUnion A := by
    intro x h
    have hw : wt x ≤ k := by simpa [wt] using
      (card_filter_le (s := univ) (fun i => x i ≠ 0))
    refine mem_biUnion.mpr ⟨wt x,mem_range.mpr (by omega),?_⟩
    rw [show A (wt x) = layer k (wt x) from if_pos (mem_filter.mp h).2]
    simp [layer]
  apply (card_le_card hs).trans
  apply card_biUnion_le.trans
  simpa using sum_le_card_nsmul (range (k+1)) (fun w => (A w).card) (2^t)
    (by intro w _; dsimp only [A]; split <;> first | assumption | simp)

def countHits (x y : Bits k) := ∑ π : Shuffle k, if shift π y = x then (1:ℝ) else 0

lemma count_same (x z y : Bits k) (h : wt x = wt z) : countHits x y = countHits z y := by
  obtain ⟨σ,rfl⟩ := layer_equiv _ _ h
  unfold countHits
  apply Fintype.sum_equiv (Equiv.mulRight σ)
  intro π
  have hi : shift ((Equiv.mulRight σ) π) y = shift σ x ↔ shift π y = x := by
    change (y ∘ π) ∘ σ = x ∘ σ ↔ _
    exact ⟨fun h => funext (fun i => by
      have hh := congrFun h (σ.symm i); simpa [shift] using hh),fun h => congrArg (shift σ) h⟩
  simp only [hi]

lemma rare {x : Bits k} (y : Bits k) (hx : x ∉ protectedSet k t) :
    countHits x y * 2^t ≤ (Fintype.card (Shuffle k):ℝ) := by
  have hl : 2^t ≤ (layer k (wt x)).card := le_of_lt (lt_of_not_ge
    (fun h => hx (mem_filter.mpr ⟨mem_univ _,h⟩)))
  have hn : 0 ≤ countHits x y := by unfold countHits; apply sum_nonneg; intros; split <;> norm_num
  apply (mul_le_mul_of_nonneg_left (show (2:ℝ)^t ≤ (layer k (wt x)).card by exact_mod_cast hl) hn).trans
  rw [mul_comm,← nsmul_eq_mul,← sum_const]
  have he : ∑ _ ∈ layer k (wt x), countHits x y =
      ∑ z ∈ layer k (wt x), countHits z y := by
    apply sum_congr rfl
    intro z hz
    exact count_same _ _ _ (mem_filter.mp hz).2.symm
  rw [he]
  unfold countHits
  rw [sum_comm]
  apply le_trans (b := ∑ _ : Shuffle k, (1:ℝ))
  · apply sum_le_sum
    intro π _
    rw [sum_ite_eq]
    split <;> norm_num
  · simp

/-- Fix one permutation whose total unprotected matched error is small. -/
lemma choose_shuffle {I : Type} [Fintype I] (x y : I → Bits k) (a : I → ℝ)
    (ha : ∀ i, 0 ≤ a i) (t : ℕ) :
    ∃ π : Shuffle k, (∑ i, if x i ∉ protectedSet k t ∧ shift π (y i) = x i then a i else 0)
      * 2^t ≤ ∑ i, a i := by
  suffices hh : (∑ π : Shuffle k, (∑ i, if x i ∉ protectedSet k t ∧ shift π (y i) = x i then
        a i else 0) * 2^t) ≤ ∑ _ : Shuffle k, ∑ i, a i by
    obtain ⟨π,_,hπ⟩ := exists_le_of_sum_le univ_nonempty hh
    exact ⟨π,hπ⟩
  simp_rw [sum_mul]
  rw [sum_comm, sum_comm (s := univ) (t := univ) (f := fun (_ : Shuffle k) i => a i)]
  apply sum_le_sum
  intro i _
  by_cases hi : x i ∈ protectedSet k t
  · simp [hi]; exact mul_nonneg (by positivity) (ha i)
  simp only [hi,not_false_eq_true,true_and,← sum_mul]
  have he : (∑ π : Shuffle k, if shift π (y i) = x i then a i else 0) = countHits (x i) (y i)*a i := by
    simp only [countHits,sum_mul,ite_mul,one_mul,zero_mul]
  rw [he,mul_right_comm,sum_const,card_univ,nsmul_eq_mul]
  exact mul_le_mul_of_nonneg_right (rare _ hi) (ha _)
end Projector.Current
