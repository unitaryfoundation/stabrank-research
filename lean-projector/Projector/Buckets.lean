import Projector.Hash
noncomputable section
namespace Projector
open Finset
variable {A H B : Type} [DecidableEq A] [Fintype H] [DecidableEq B] [Fintype B]
  {J : ℕ}

def hits (T : Finset A) (a : A) (f : A → B) := (T.filter fun x => f a = f x).card

theorem hits_total (h : H → A → B) (T : Finset A) (a : A)
    (hu : ∀ a b, a ≠ b → (collision h a b).card * Fintype.card B = Fintype.card H)
    (hb : 0 < Fintype.card B) (ht : T.card ≤ Fintype.card B) :
    ∑ i, hits T a (h i) ≤ 2*Fintype.card H := by
  have hh : ∑ i, hits T a (h i) = ∑ b ∈ T, (collision h a b).card := by
    simp only [hits, collision, card_filter]
    rw [sum_comm]
  rw [hh]
  have hc : ∑ b ∈ T.erase a, (collision h a b).card ≤ Fintype.card H := by
    apply Nat.le_of_mul_le_mul_right _ hb
    rw [sum_mul]
    calc
      _ = ∑ _ ∈ T.erase a, Fintype.card H := sum_congr rfl fun b h' =>
        hu a b (mem_erase.mp h').1.symm
      _ ≤ _ := by
        rw [sum_const, smul_eq_mul, mul_comm]
        exact Nat.mul_le_mul_left _ ((card_le_card (erase_subset _ _)).trans ht)
  by_cases ha : a ∈ T
  · rw [← add_sum_erase T (fun b => (collision h a b).card) ha]
    have := card_le_univ (collision h a a)
    omega
  · rw [erase_eq_of_notMem ha] at hc
    omega

lemma marginal (j : Fin J) (g : H → ℕ) (hg : ∑ i, g i ≤ 2*Fintype.card H) :
    ∑ w : Fin J → H, g (w j) ≤ 2*Fintype.card (Fin J → H) := by
  let e := Equiv.piSplitAt j (fun _ => H)
  have he := Equiv.sum_comp e (fun x => g x.1)
  change (∑ w : Fin J → H, g (w j)) = _ at he
  rw [he, Fintype.sum_prod_type, Fintype.card_congr e, Fintype.card_prod]
  simp only [sum_const, card_univ, smul_eq_mul, ← mul_sum]
  exact (Nat.mul_le_mul_left _ hg).trans_eq (by ring)

/-- Conditioning a uniform tuple on any event of probability at least
one half multiplies the first moment bound by at most two. -/
theorem conditional_hits (h : H → A → B) (T : Finset A) (a : A)
    (hu : ∀ a b, a ≠ b → (collision h a b).card * Fintype.card B = Fintype.card H)
    (hb : 0 < Fintype.card B) (ht : T.card ≤ Fintype.card B)
    (G : Finset (Fin J → H)) (hg : Fintype.card (Fin J → H) ≤ 2*G.card) (j : Fin J) :
    ∑ w : G, hits T a (h (w.val j)) ≤ 4*G.card := by
  have hs := marginal j (fun i => hits T a (h i)) (hits_total h T a hu hb ht)
  rw [← sum_subtype G (fun _ => Iff.rfl) (fun w => hits T a (h (w j)))]
  exact (sum_le_sum_of_subset_of_nonneg (subset_univ G)
    (by intros; omega)).trans (hs.trans (by omega))

end Projector
