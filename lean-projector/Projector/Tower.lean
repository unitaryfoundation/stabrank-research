import Projector.Moments
import Projector.Lift
noncomputable section
namespace Projector
open Finset
variable {K : Type} [Field K] [Algebra Bit K] [Finite K] [Fintype Kˣ]
  {s t P r : ℕ}

/-- The two standard presentations of the same field of order 256.
Neither the diagonal tensor nor a multiplication algorithm is assumed. -/
def FieldData (K : Type) [Field K] [Algebra Bit K] [Fintype Kˣ] : Prop :=
  Fintype.card Kˣ = 255 ∧
  (∃ o : K →ₗ[Bit] Bit, Nonempty (PolynomialBasis o)) ∧
  ∃ (A B : Type) (_ : Field A) (_ : Algebra Bit A) (_ : Field B) (_ : Algebra Bit B),
    Nonempty (QuadraticBasis Bit A) ∧ Nonempty (QuadraticBasis A B) ∧
    Nonempty (QuadraticBasis B K)

/-- Riemann–Roch evaluation data for L(dQ) and L(3dQ). -/
def RRData (K : Type) [Field K] [Algebra Bit K] (s P t : ℕ) : Prop :=
  ∃ (V W : Type) (_ : AddCommGroup V) (_ : Module K V) (_ : Module Bit V)
    (_ : IsScalarTower Bit K V) (_ : Finite V) (_ : AddCommGroup W) (_ : Module K W)
    (out : V →ₗ[K] (Fin P → K)) (res : V →ₗ[K] (Fin s → K))
    (out₃ : W →ₗ[K] (Fin P → K)) (res₃ : W →ₗ[K] (Fin s → K)),
    (∀ a : Finset (Fin P), a.card ≤ t → ∀ x : Fin s → K, ∀ y : Fin P → K,
      ∃ v, res v = x ∧ ∀ j ∈ a, out v j = y j) ∧
    Function.Injective out₃ ∧
    ∀ x y z, ∃ w, (∀ j, out₃ w j = out x j * out y j * out z j) ∧
      (∀ j, res₃ w j = res x j * res y j * res z j)

theorem rr_circuit (F : FieldData K) (hr : r ≤ s*4) (R : RRData K s P t) :
    PhaseCircuit P r t := by
  obtain ⟨hn,⟨o,⟨D⟩⟩,A,B,fa,aa,fb,ab,⟨Q₁⟩,⟨Q₂⟩,⟨Q₃⟩⟩ := F
  obtain ⟨V,W,av,mv,bv,sv,fv,aw,mw,out,res,out₃,res₃,onto,hi,prod⟩ := R
  obtain ⟨σ,hσ⟩ := evaluation_weights out₃ res₃ hi
  apply lift_circuit o (diagonal_of_basis D) (three_steps o Q₁ Q₂ Q₃)
    hn hr out res onto σ
  intro x y z
  obtain ⟨w,ho,hr'⟩ := prod x y z
  simpa only [ho,hr',mul_assoc] using hσ w

/-- External function-field input expressed via the usual degree criteria.
N counts rational places, including the reserved pole Q. -/
def FunctionFieldInput (K : Type) [Field K] [Algebra Bit K] (g N : ℕ) :=
  ∀ s P t d : ℕ, 1+s+P ≤ N → 2*g+s+t ≤ d+1 → 3*d < P → RRData K s P t

def TowerInput (K : Type) [Field K] [Algebra Bit K] :=
  ∀ i : ℕ, ∃ g N, g ≤ 16*(16^i-1) ∧ 240*16^i+1 ≤ N ∧ FunctionFieldInput K g N

theorem error_reduction (F : FieldData K) {g N u d : ℕ} (H : FunctionFieldInput K g N)
    (hg : g ≤ 16*u) (hn : 240*u+1 ≤ N) (hs : s = (r+3)/4)
    (hd : d = 32*u+s+t-1) (hp : P = 3*d+1) (hc : s+P ≤ 240*u)
    {δ : ℝ} (hδ : 0 ≤ δ) (hlt : δ < 1) :
    chi (CCZ r) (δ / Real.sqrt (1-δ^2) * (255:ℝ)^(-((t:ℝ)/2))) ≤ chi (CCZ (27*P)) δ ∧
    chi (CCZ (27*P)) δ ≤ chi (T (108*P)) δ := by
  have hh := H s P t d (by omega) (by omega) (by omega)
  exact transfer_rank (rr_circuit F (by omega) hh) four_T hδ (by nlinarith)

theorem tower_circuits (F : FieldData K) (Twr : TowerInput K) : TowerCircuits := by
  intro i v hi hv
  obtain ⟨g,N,hg,hn,H⟩ := Twr i
  rw [hi] at hg hn
  have hh := H (65*v) (207*(2*v)-2) (9*v) (69*(2*v)-1) (by omega) (by omega) (by omega)
  exact rr_circuit F (by omega) hh

end Projector
