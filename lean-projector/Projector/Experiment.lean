import Projector.Decode
noncomputable section
namespace Projector
open Finset Matrix
open scoped Matrix
variable {ι H B : Type} [Fintype ι] [DecidableEq ι] [Fintype H] [DecidableEq H]
  [Fintype B] [DecidableEq B] {J n : ℕ}

def good (h : H → ι → B) (S : Finset ι) (J : ℕ) := (failed h S J)ᶜ

omit [Fintype ι] in
lemma good_size (h : H → ι → B) (S : Finset ι)
    (hu : ∀ a b, a ≠ b → (collision h a b).card * Fintype.card B = Fintype.card H)
    (hs : 2*S.card ≤ Fintype.card B) (hb : 0 < Fintype.card B)
    (hj : 2*S.card ≤ 2^J) :
    Fintype.card (Fin J → H) ≤ 2*(good h S J).card := by
  have hc := hash_success h S hu hs hb hj
  rw [good, card_compl, Fintype.card_pi_const]
  omega

omit [Fintype B] [Fintype ι] in
lemma pick_exists (h : H → ι → B) (S : Finset ι) [NeZero J] :
    ∃ pick : ↥(good h S J) → ι → Fin J,
      ∀ (w : ↥(good h S J)) a, a ∈ S → ∀ b ∈ S, h (w.val (pick w a)) a = h (w.val (pick w a)) b → a = b := by
  have h1 : ∀ (w : ↥(good h S J)) a, ∃ j, a ∈ S →
      ∀ b ∈ S, h (w.val j) a = h (w.val j) b → a = b := by
    intro w a
    by_cases ha : a ∈ S
    · obtain ⟨j,hj⟩ := isolated h S w.val (mem_compl.mp w.property) a ha
      exact ⟨j, fun _ => hj⟩
    · exact ⟨0,fun h => (ha h).elim⟩
  choose pick hp using h1
  exact ⟨pick,hp⟩

def actions (P : Mat ι) (h : H → ι → B) (S : Finset ι)
    (T : Bits n → Finset ι) (phase : Bits n → ι → Bit)
    (pick : ↥(good h S J) → ι → Fin J) (z : Bits n)
    (w : ↥(good h S J)) (j : Fin J) : Mat ι :=
  P * decode S (T z) (h (w.val j)) (fun a => decide (pick w a = j)) (phase z)

lemma selector_energy (P : Mat ι) (hp : Pᴴ * P = 1) (S : Finset ι) :
    energy ((P * selector S) * (P * selector S)ᴴ) = (S.card:ℝ) := by
  have hg : (P * selector S)ᴴ * (P * selector S) = selector S := by
    rw [conjTranspose_mul, Matrix.mul_assoc, ← Matrix.mul_assoc Pᴴ, hp, Matrix.one_mul]
    unfold selector
    rw [diagonal_conjTranspose, diagonal_mul_diagonal]
    congr 1
    funext a
    by_cases ha : a ∈ S <;> simp [ha]
  rw [energy_product, hg]
  unfold selector
  rw [diagonal_mul_diagonal, trace_diagonal, Complex.re_sum]
  have h : ∀ i : ι, ((if i ∈ S then (1:ℂ) else 0)*(if i ∈ S then 1 else 0)).re =
      if i ∈ S then (1:ℝ) else 0 := by intro i; split <;> simp
  simp_rw [h]
  rw [sum_boole]
  simp

/-- Finite version of the reconstruction estimate, from a family of sectors
and phases. The sectors and phases may be arbitrarily correlated. -/
theorem experiment [Nonempty H] [NeZero J] (P : Mat ι) (hp : Pᴴ * P = 1)
    (h : H → ι → B) (S : Finset ι)
    (hu : ∀ a b, a ≠ b → (collision h a b).card * Fintype.card B = Fintype.card H)
    (hs : 2*S.card ≤ Fintype.card B) (hb : 0 < Fintype.card B) (hj : 2*S.card ≤ 2^J)
    (T : Bits n → Finset ι) (ht : ∀ z, (T z).card ≤ Fintype.card B)
    (phase : Bits n → ι → Bit) (a : Bits n → ℂ) {e : ℝ} (he : 0 ≤ e)
    (ha : ∑ z, Complex.normSq (a z) ≤ e) :
    ∃ pick : ↥(good h S J) → ι → Fin J,
    (∀ (w : ↥(good h S J)) x, x ∈ S → ∀ y ∈ S, h (w.val (pick w x)) x = h (w.val (pick w x)) y → x = y) ∧
    ∃ i j, let E := decodedError a (actions P h S T phase pick)
           energy (deviation (P * selector S) (E i) (E j)) ≤
           3*(2*beta J e + beta J e ^ 2)*S.card := by
  have hg := good_size h S hu hs hb hj
  haveI : Nonempty ↥(good h S J) := by
    apply Fintype.card_pos_iff.mp
    rw [Fintype.card_coe]
    have := Fintype.card_pos (α := Fin J → H)
    omega
  obtain ⟨pick,hi⟩ := pick_exists (J := J) h S
  refine ⟨pick,hi,?_⟩
  have hbucket : ∀ z j (W : Mat ι), ∑ w, energy (actions P h S T phase pick z w j * Wᴴ) ≤
      (Fintype.card ↥(good h S J) : ℝ)*4*energy (P * selector S * Wᴴ) := by
    intro z j W
    apply bucket_energy P hp S (T z) (fun w : ↥(good h S J) => h (w.val j))
      (fun w x => decide (pick w x = j)) (phase z)
    · intro w x hx hxe
      obtain rfl := of_decide_eq_true hxe
      exact hi w x hx
    · intro x
      rw [Fintype.card_coe]
      exact conditional_hits h (T z) x hu hb (ht z) _ hg j
  simpa only [Fintype.card_fin] using
    reconstruction a (actions P h S T phase pick) (P * selector S)
      he ha (selector_energy P hp S).le hbucket

end Projector
