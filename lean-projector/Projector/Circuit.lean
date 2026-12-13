import Projector.Injection
noncomputable section
namespace Projector
open Finset
variable {r b k P t : ℕ} {Ω K : Type} [Fintype Ω] [Nonempty Ω] [Field K] [Fintype Kˣ]

def UniformDraw (f : Ω → Fin P → Kˣ) : Prop :=
  ∀ g : (Fin P → Kˣ) → ℝ, (Fintype.card (Fin P → Kˣ):ℝ) * ∑ w, g (f w) =
    (Fintype.card Ω:ℝ) * ∑ x, g x

def harmless (L : Ω → Encoder r b k) (z : Bits (3*k)) : Prop :=
  ∀ w x, wordBit (L w) z x = 0

theorem phase_of_tests (L : Ω → Encoder r b (27*P))
    (hc : ∀ w x y, cubic (L w (x,y)) = cubic x)
    (U : Set (Fin P → K)) (hn : Fintype.card Kˣ = 255) (hu : Separates U t)
    (tests : ∀ z, ¬ harmless L z → ∃ (β : Fin P → K) (f : Ω → Fin P → Kˣ),
      (∃ i, β i ≠ 0) ∧ UniformDraw f ∧ ∀ w, passes (L w) z → Accept U β (f w)) :
    PhaseCircuit P r t := by
  classical
  intro R d _ hd hb
  obtain ⟨v,hv,ht,ha⟩ := normalized_input hd hb
  let p := fun z (_ : Ω) => if harmless L z then (1:ℂ) else 0
  let e := fun z w => if harmless L z then 0 else branch (L w) z
  have hz : harmless L 0 := by intro w x; simp [wordBit,dot]
  refine ⟨Ω, inferInstance, inferInstance, coeffs v, p, e,ht,ha,?_,?_,?_,?_⟩
  · simp [p,hz]
  · simp [e,hz]
  · intro z _
    by_cases h : harmless L z
    · exact Or.inl (by simp [e,h])
    obtain ⟨β,f,hβ,hf,hs⟩ := tests z h
    refine Or.inr ⟨K,inferInstance,inferInstance,U,β,f,hn,hu,hβ,hf,?_,?_⟩
    · intro w
      simpa only [e,if_neg h] using branch_norm (L w) z
    · intro w hw
      funext x
      simp [e,h,branch,mt (hs w) hw]
  · intro w
    convert inject_span (L w.1) (hc w.1) v hv w.2 using 1
    funext x
    unfold mixVec mix
    rw [sum_mul,← sum_add_distrib]
    apply sum_congr rfl
    intro z _
    by_cases h : harmless L z
    · have hp : passes (L w.1) z := fun y => h _ _
      simp [p,e,h,branch,hp,h w.1 (x,0),show sign 0 = 1 by simp [sign],mul_assoc]
    · simp [p,e,h]

end Projector
