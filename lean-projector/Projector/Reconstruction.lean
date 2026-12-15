import Projector.Assembly
noncomputable section
namespace Projector
open Finset Matrix
open scoped Matrix
variable {k r n : ℕ}

noncomputable instance hashFinite (k l : ℕ) : Fintype (Hash k l) :=
  Fintype.ofInjective (fun G : Hash k l => (G : Pair k → Bits l)) DFunLike.coe_injective

abbrev compress (k r : ℕ) := runHash (k := k) (l := 2*k-r+1)
abbrev Trials (G : Code r k) (s : Bits r) :=
  ↥(good (compress k r) (labels G s) (2*k+1))

def Realized (G : Code r k) (s : Bits r) (syn : Bits n → Bits r)
    (phase : Bits n → Pair k → Bit) (a : Bits n → ℂ) (E : Mat (Pair k)) : Prop :=
  ∃ pick : Trials G s → Pair k → Fin (2*k+1),
    (∀ (w : Trials G s) x, x ∈ labels G s → ∀ y ∈ labels G s,
       compress k r (w.val (pick w x)) x = compress k r (w.val (pick w x)) y → x = y) ∧
    ∃ i, E = decodedError a (actions (bell k) (compress k r) (labels G s)
      (fun z => labels G (syn z)) phase pick) i

/-- All the choices in Sections 3.1–3.2, starting with the error
coefficients in the twirling basis, for arbitrary shifted sectors and signs. -/
theorem reconstruct (hk : 0 < k) (hr : (r:ℝ) ≤ 0.2035*k) :
    ∃ G : Code r k, Function.Injective G ∧ mass G ≤ (2:ℝ)^r*((1+q)/2)^k ∧
    ∃ s : Bits r, 0 < (labels G s).card ∧ (labels G s).card*2^r ≤ 2^(2*k) ∧
    ∀ (syn : Bits n → Bits r) (phase : Bits n → Pair k → Bit)
      (a : Bits n → ℂ) (e : ℝ), 0 ≤ e → (∑ z, Complex.normSq (a z)) ≤ e →
    ∃ E F : Mat (Pair k), Realized G s syn phase a E ∧ Realized G s syn phase a F ∧
      energy (sourceM G s E F - correctionM G s - 1)/2^(2*k) ≤
        3*2^r*(2*beta (2*k+1) e + beta (2*k+1) e ^ 2) := by
  classical
  obtain ⟨G,hi,hg,hm⟩ := good_code r k hk hr
  have hr' : r ≤ 2*k := by
    have hh : (r:ℝ) ≤ 2*k := by linarith [Nat.cast_nonneg (α := ℝ) k]
    exact_mod_cast hh
  obtain ⟨s,hs,hp,hsmall,hall⟩ := sector_capacity G hm hr'
  refine ⟨G,hi,hg,s,hp,hs,?_⟩
  intro syn phase a e he ha
  have hB : Fintype.card (Bits (2*k-r+1)) = 2^(2*k-r+1) := by simp [Bits, Bit, ZMod.card]
  have hJ : 2*(labels G s).card ≤ 2^(2*k+1) :=
    hsmall.trans (Nat.pow_le_pow_right (by decide) (by omega))
  have ho : (bell k)ᴴ * bell k = 1 := by rw [bell_real, bell_orthogonal]
  have hcap : 2*(labels G s).card ≤ Fintype.card (Bits (2*k-r+1)) := hB.symm ▸ hsmall
  have ht : ∀ z, (labels G (syn z)).card ≤ Fintype.card (Bits (2*k-r+1)) := by
    intro z; rw [hB]; apply hall
  obtain ⟨pick,hiso,i,j,hh⟩ := experiment (bell k) ho (compress k r) (labels G s)
    (fun x y h => pair_law x y h) hcap Fintype.card_pos hJ (fun z => labels G (syn z))
    ht phase a he ha
  let D := decodedError a (actions (bell k) (compress k r) (labels G s)
    (fun z => labels G (syn z)) phase pick)
  refine ⟨D i,D j,⟨pick,hiso,i,rfl⟩,⟨pick,hiso,j,rfl⟩,?_⟩
  apply relative_error G s _ _ hs (by unfold beta; positivity)
  rw [select_columns] at hh
  push_cast at hh
  exact hh

end Projector
