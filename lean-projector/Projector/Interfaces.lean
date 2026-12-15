import Projector.Rank
import Projector.Reconstruction
import Projector.Refinement
import Projector.Fixed
noncomputable section
namespace Projector
open Finset Matrix
open scoped Matrix

/-- A sum of at most J·R stabilizer rays with arbitrary decoding at the
central site. Each summand is allowed its own decoding matrix. -/
def Prepared (k r R : ℕ) (X : Mat (Pair k)) : Prop :=
  let L := Bits (2*k-r+1)
  let N := Fin ((2*k+1)*R)
  ∃ (v : N → Pair k × L → ℂ) (D : N → L → Pair k → ℂ),
    (∀ i, Ray (v i)) ∧ ∀ x y, X x y = ∑ i, ∑ l, v i (x,l) * D i l y

/-- Proved in Preparation. Clifford preparation and twirling in the
affine-support stabilizer representation. The randomized decoding itself
is proved in Reconstruction. -/
def Preparation : Prop :=
  ∀ (k r R : ℕ) (δ : ℝ), 0 < k → (r:ℝ) ≤ 0.2035*k → Budget (CCZ k) δ R →
  ∀ (G : Code r k) (s : Bits r), Function.Injective G →
    0 < (labels G s).card → (labels G s).card*2^r ≤ 2^(2*k) →
  ∃ (a : Bits (3*k) → ℂ) (syn : Bits (3*k) → Bits r)
    (phase : Bits (3*k) → Pair k → Bit),
    (∑ z, Complex.normSq (a z)) ≤ δ^2 ∧
    ∀ E, Realized G s syn phase a E → Prepared k r R (columns G s+E)

/-- The costs may be truncated at zero. We use a single supremum at
each placement. The geometric comparison is the external input.
The fields are derived in Comparison from specialized compatible-system
laws, BFG normal form costs and wire transport in Spectrum. -/
structure Planar (k : ℕ) where
  target : Mat (Pair k) → ℝ
  localCost : ℝ → Mat (Pair k) → ℝ
  stability : ∀ X, let d := energy (X-1)/2^(2*k)
                   alpha d < 1 → (1-alpha d)*(4*k-target X) ≤
                     2.8*(Real.binEntropy (alpha d)/Real.log 2)
  fold : ∀ X Y, target (X-Y) ≤ max (target X) (target Y) + 2.8
  move : ∀ X b, 0 < b → b < 1 → target X ≤ localCost b X + 4*k*wire b
  swaps : ∀ {r} (G : Code r k) (s : Bits r), Function.Injective G →
    (r:ℝ) ≤ 0.2035*k → mass G ≤ (2:ℝ)^r*((1+q)/2)^k →
    localCost 0.84 (correctionM G s) ≤
      eta*(4*k + width 0.84*(r+k*lg ((1+q)/2)))
  contract : ∀ {r R : ℕ} (X Y : Mat (Pair k)), (r:ℝ) ≤ 0.2035*k → Prepared k r R X → Prepared k r R Y →
    localCost 0.5 ((2:ℂ)^r • (X*Yᴴ)) ≤
      eta*(4*k-((r:ℝ)-1)+3*(lg (2*k+1)+lg R))

/-- Proved in Four. The four-T circuit including branch
normalisation and disposal of leftover T states. -/
def FourT : Prop := ∀ m R δ, Budget (T m) δ R → Budget (CCZ (m/4)) δ R

theorem from_budget (prep : Preparation) {k R : ℕ} (p : Planar k) (hk : 0 < k)
    {δ : ℝ} (hb : Budget (CCZ k) δ R) : Refined k (lg R) (δ^2) := by
  let r := ⌊0.2034*(k:ℝ)⌋₊
  have hr : (r:ℝ) ≤ 0.2034*k := Nat.floor_le (by positivity)
  have hlo : 0.2034*(k:ℝ)-1 ≤ r := by
    have := Nat.lt_floor_add_one (0.2034*(k:ℝ))
    unfold r
    linarith
  have hu : (r:ℝ) ≤ 0.2035*k := by linarith [Nat.cast_nonneg (α := ℝ) k]
  obtain ⟨G,hi,hg,s,hs,hc,recn⟩ := reconstruct (n := 3*k) hk hu
  obtain ⟨a,syn,phase,ha,hpre⟩ := prep k r R δ hk hu hb G s hi hs hc
  obtain ⟨E,F,hE,hF,herr⟩ := recn syn phase a _ (sq_nonneg δ) ha
  let M := sourceM G s E F
  let C := correctionM G s
  have hM := (p.move M 0.5 (by norm_num) (by norm_num)).trans
    (add_le_add_left (p.contract _ _ hu (hpre E hE) (hpre F hF)) _)
  have hC := (p.move C 0.84 (by norm_num) (by norm_num)).trans
    (add_le_add_left (p.swaps G s hi hu hg) _)
  exact ⟨⟨r,hlo,hu,p.target M,p.target C,p.target (M-C),_,herr,hM,hC,
    p.fold M C,p.stability (M-C)⟩,hr⟩

end Projector
