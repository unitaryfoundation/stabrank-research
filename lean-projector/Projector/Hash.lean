import Projector.Coding
noncomputable section
namespace Projector
open Finset
variable {A H B : Type} [DecidableEq A] [DecidableEq H] [Fintype H]
  [DecidableEq B] [Fintype B] {J : ℕ}

def collision (h : H → A → B) (a b : A) :=
  univ.filter (fun i => h i a = h i b)
def missed (h : H → A → B) (S : Finset A) (a : A) :=
  (S.erase a).biUnion (collision h a)

def failed (h : H → A → B) (S : Finset A) (J : ℕ) :=
  S.biUnion fun a => Fintype.piFinset (fun _ : Fin J => missed h S a)

/-- The union bound is an exact cardinality inequality; no measure
or independence axiom is needed. -/
theorem hash_success (h : H → A → B) (S : Finset A)
    (hu : ∀ a b, a ≠ b → (collision h a b).card * Fintype.card B = Fintype.card H)
    (hs : 2*S.card ≤ Fintype.card B) (hb : 0 < Fintype.card B)
    (hj : 2*S.card ≤ 2^J) :
    2*(failed h S J).card ≤ Fintype.card H ^ J := by
  have hh : ∀ a, 2*(missed h S a).card ≤ Fintype.card H := by
    intro a
    apply Nat.le_of_mul_le_mul_right _ hb
    have hc : (missed h S a).card ≤ ∑ b ∈ S.erase a, (collision h a b).card :=
      card_biUnion_le
    rw [mul_assoc]
    have h1 := Nat.mul_le_mul_right (Fintype.card B) hc
    rw [sum_mul] at h1
    have he : (∑ b ∈ S.erase a, (collision h a b).card * Fintype.card B) =
        (S.erase a).card * Fintype.card H := by
      rw [← smul_eq_mul, ← sum_const]
      exact sum_congr rfl fun b hb' => hu _ _ (Ne.symm (mem_erase.mp hb').1)
    rw [he] at h1
    have ht := Nat.mul_le_mul_right (Fintype.card H)
      (show 2*(S.erase a).card ≤ Fintype.card B by
        exact (Nat.mul_le_mul_left 2 (card_le_card (erase_subset a S))).trans hs)
    nlinarith
  apply Nat.le_of_mul_le_mul_left _ (show 0 < 2^J by positivity)
  have hc : (failed h S J).card ≤ ∑ a ∈ S, (missed h S a).card^J := by
    unfold failed
    exact card_biUnion_le.trans (by simp)
  calc
    _ ≤ 2*(2^J * ∑ a ∈ S, (missed h S a).card^J) := by
      rw [mul_left_comm]; gcongr
    _ ≤ 2*(S.card * Fintype.card H^J) := by
      rw [mul_sum]
      apply Nat.mul_le_mul_left
      rw [← smul_eq_mul, ← sum_const]
      apply sum_le_sum
      intro i _
      rw [← mul_pow]
      exact Nat.pow_le_pow_left (hh i) J
    _ ≤ _ := by rw [← mul_assoc]; exact Nat.mul_le_mul_right _ hj

omit [Fintype B] in
theorem isolated (h : H → A → B) (S : Finset A) (w : Fin J → H)
    (hw : w ∉ failed h S J) (a : A) (ha : a ∈ S) :
    ∃ j, ∀ b ∈ S, h (w j) a = h (w j) b → a = b := by
  by_contra! hno
  apply hw
  refine mem_biUnion.mpr ⟨a, ha, Fintype.mem_piFinset.mpr ?_⟩
  intro j
  obtain ⟨b,hb,he,hn⟩ := hno j
  exact mem_biUnion.mpr ⟨b,mem_erase.mpr ⟨hn.symm,hb⟩,mem_filter.mpr ⟨mem_univ _,he⟩⟩

/-- All binary linear hashes have the required two-point law. -/
theorem linear_collision {r k : ℕ} [Fintype (Code r k)] (a b : Bits r) (hn : a ≠ b) :
    (collision (fun G : Code r k => ⇑G) a b).card * Fintype.card (Bits k) =
    Fintype.card (Code r k) := by
  have hh := uniform_sum (evalCode k (a-b)) (uniform_bits (sub_ne_zero.mpr hn))
    (fun x => if x = 0 then (1:ℕ) else 0)
  rw [mul_comm]
  unfold collision
  rw [card_filter]
  simpa [evalCode, map_sub, sub_eq_zero] using hh

omit [DecidableEq A] [Fintype B] in
/-- Recovery of each assigned label. The values may be vectors or matrices. -/
theorem decode_label {V : Type} [AddCommMonoid V] (S : Finset A)
    (f : A → V) (h : Fin J → A → B) (pick : A → Fin J)
    (iso : ∀ a ∈ S, ∀ b ∈ S, h (pick a) a = h (pick a) b → a = b)
    (a : A) (ha : a ∈ S) :
    (∑ j, if pick a = j then
      (∑ b ∈ S, if h j a = h j b then f b else 0) else 0) = f a := by
  rw [sum_ite_eq, if_pos (mem_univ _), sum_eq_single_of_mem a ha]
  · simp
  intro b hb hne
  exact if_neg (fun eq => hne (iso a ha b hb eq).symm)

end Projector
