import Projector.Pairing
noncomputable section
namespace Projector
open Finset
variable {P r b t : ℕ} {K : Type} [Field K] [Algebra Bit K] [Finite K] [Fintype Kˣ]

abbrev Draws (K : Type) [Field K] (P : ℕ) := (Fin P → Kˣ) × (Fin P → Kˣ)
def multiplier (σ : Fin P → Kˣ) (w : Draws K P) : Fin 3 → Fin P → Kˣ :=
  ![w.1,w.2,thirdPerm σ w.1 w.2]

omit [Algebra Bit K] [Finite K] in
lemma uniform_reg (σ : Fin P → Kˣ) (i : Fin 3) :
    UniformDraw (fun w => multiplier σ w i) := by
  intro g
  rw [Fintype.sum_prod_type,Fintype.card_prod,Nat.cast_mul]
  fin_cases i
  · simp [multiplier, nsmul_eq_mul,← mul_sum,mul_assoc]
  · simp [multiplier, nsmul_eq_mul,mul_assoc]
  · change _ * (∑ a, ∑ b, g (thirdPerm σ a b)) = _
    rw [third_marginal, mul_assoc]

def maskMap (σ : Fin P → Kˣ) (w : Draws K P) :
    FieldBlocks K P →ₗ[Bit] FieldBlocks K P where
  toFun x i j := ↑(multiplier σ w i j) * x i j
  map_add' := by intros; funext i j; simp [mul_add]
  map_smul' := by intros; funext i j; simp

def wordForm (A : FieldBlocks K P →ₗ[Bit] Triple (27*P))
    (z : Bits (3*(27*P))) : FieldBlocks K P →ₗ[Bit] Bit where
  toFun x := dot (index3 _ (A x)) z
  map_add' := by intros; simp only [map_add,dot_add]
  map_smul' := by intros; simp [dot,smul_eq_mul,mul_assoc,mul_sum]

theorem register_circuit (outBit : K →ₗ[Bit] Bit) (hl : ∃ v, outBit v ≠ 0)
    (hn : Fintype.card Kˣ = 255) (σ : Fin P → Kˣ)
    (A : FieldBlocks K P →ₗ[Bit] Triple (27*P))
    (E : Triple r × Bits b →ₗ[Bit] FieldBlocks K P)
    (hc : ∀ w x y, cubic (A (maskMap σ w (E (x,y)))) = cubic x)
    (U : Set (Fin P → K)) (hu : Separates U t)
    (hlin : ∀ v ∈ U, ∀ a : K, (fun j => a*v j) ∈ U)
    (hmask : ∀ i, ∀ v ∈ U, ∃ y, E (0,y) = Pi.single i v) :
    PhaseCircuit P r t := by
  let L := fun w => A.comp ((maskMap σ w).comp E)
  apply phase_of_tests L hc U hn hu
  intro z hz
  let F := wordForm A z
  have hf : ∃ x, F x ≠ 0 := by
    by_contra! h
    exact hz (fun w x => h (maskMap σ w (E x)))
  obtain ⟨i,y,hy⟩ := find_register F hf
  let g := F.comp (LinearMap.single Bit (fun _ : Fin 3 => Fin P → K) i)
  obtain ⟨β,hβ⟩ := block_dual outBit hl g
  refine ⟨β,fun w => multiplier σ w i,?_,uniform_reg σ i,?_⟩
  · by_contra! h
    apply hy
    change g y = 0
    simp [hβ,h]
  · intro w hw
    apply annihilator hlin hl (fun j => β j * ↑(multiplier σ w i j))
    intro v hv
    obtain ⟨m,hm⟩ := hmask i v hv
    let x := fun j => (multiplier σ w i j : K) * v j
    have he : maskMap σ w (E (0,m)) = Pi.single i x := by
      rw [hm]
      funext a j
      by_cases ha : a = i
      · subst a; simp [maskMap,x]
      · simp [maskMap,ha]
    have hh := hw m
    change F (maskMap σ w (E (0,m))) = 0 at hh
    rw [he] at hh
    change g x = 0 at hh
    rw [hβ] at hh
    simpa only [x,mul_assoc] using hh

end Projector
