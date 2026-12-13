import Projector.Tower
noncomputable section
namespace Projector
open Filter

variable (s : ∀ k, Spectrum k)
include s in
theorem paper_precision {e d : ℕ → ℝ} (he : Decays e 0.10175) (hd : Decays d 0.0254375) :
    0.0582 ≤ liminf (fun k : ℕ => lg (chi (CCZ k) (e k)) / k) atTop ∧
    0.01455 ≤ liminf (fun m : ℕ => lg (chi (T m) (d m)) / m) atTop :=
  theorem_one prepare (fun k => (s k).planar) four_T he hd

variable {K : Type} [Field K] [Algebra Bit K] [Finite K] [Fintype Kˣ]
  (F : FieldData K) (H : TowerInput K)
include s F H

theorem paper_fidelity {m : ℕ} (hm : 0 < m) (v : Bits m → ℂ) (hv : v ≠ 0)
    (hf : (2:ℝ)^(-((m:ℝ)/3000)) ≤ fidelity (T m) v) :
    (2:ℝ)^((m:ℝ)/3000) ≤ chi v 0 :=
  theorem_two prepare (fun k => (s k).planar) four_T
    (tower_transfer (tower_circuits F H)) powers_T hm v hv hf

theorem paper_fixed {m : ℕ} (hm : 0 < m) (δ : ℝ)
    (hd : (2:ℝ)^(-((m:ℝ)/3000)) ≤ 1-δ^2) :
    (2:ℝ)^((m:ℝ)/3000) ≤ chi (T m) δ :=
  fixed_T_bound prepare (fun k => (s k).planar) four_T (tower_circuits F H) hm δ hd

theorem ccz_fidelity {m : ℕ} (hm : 0 < m) (v : Triple m → ℂ) (hv : v ≠ 0)
    (hf : (2:ℝ)^(-((m:ℝ)/750)) ≤ fidelity (CCZ m) v) :
    (2:ℝ)^((m:ℝ)/750) ≤ chi v 0 :=
  fixed_ccz prepare (fun k => (s k).planar) (tower_transfer (tower_circuits F H))
    powers_CCZ hm v hv hf

theorem ccz_fixed {m : ℕ} (hm : 0 < m) (δ : ℝ)
    (hd : (2:ℝ)^(-((m:ℝ)/750)) ≤ 1-δ^2) :
    (2:ℝ)^((m:ℝ)/750) ≤ chi (CCZ m) δ :=
  fixed_CCZ_bound prepare (fun k => (s k).planar) (tower_circuits F H) hm δ hd

end Projector
