import Projector.Amplification
import Projector.Power
noncomputable section
namespace Projector
open Finset

/-- Per-word behavior required of the phase circuit. The surviving state
may have an arbitrary direction and phase. There is no assumption on its
average squared norm. Different words can use different blocks. -/
def Detected {Ω V : Type} [Fintype Ω] [Fintype V] (P t : ℕ) (v : Ω → V → ℂ) : Prop :=
  (∀ w, v w = 0) ∨
    ∃ (K : Type) (_ : Field K) (_ : Fintype Kˣ) (U : Set (Fin P → K))
      (β : Fin P → K) (draw : Ω → Fin P → Kˣ),
      Fintype.card Kˣ = 255 ∧ Separates U t ∧ (∃ i, β i ≠ 0) ∧
      (∀ g : (Fin P → Kˣ) → ℝ, (Fintype.card (Fin P → Kˣ):ℝ) * ∑ w, g (draw w) =
        (Fintype.card Ω:ℝ) * ∑ x, g x) ∧
      (∀ w, sqNorm (v w) ≤ 1) ∧ (∀ w, ¬ Accept U β (draw w) → v w = 0)

lemma detected_bound {Ω V : Type} [Fintype Ω] [Fintype V] {P t : ℕ}
    (v : Ω → V → ℂ) (h : Detected P t v) :
    ∑ w, sqNorm (v w) ≤ (Fintype.card Ω:ℝ)/255^t := by
  rcases h with hz | ⟨K,hK,hf,U,β,draw,hq,hu,hb,hm,hn,hk⟩
  · simp [hz,sqNorm]; positivity
  · exact fault_expectation U hu hq β hb draw hm v hn hk

/-- The circuit constructed in rr_circuit. This specifies the output decomposition
*before* any averaging, counting, branch selection or rescaling. -/
def PhaseCircuit (P r t : ℕ) : Prop :=
  ∀ (R : ℕ) (d : ℝ), 0 ≤ d → d^2 < 1 → Budget (CCZ (27*P)) d R →
    ∃ (Ω : Type) (_ : Fintype Ω) (_ : Nonempty Ω) (a : Bits (3*(27*P)) → ℂ)
      (p : Bits (3*(27*P)) → Ω → ℂ) (err : Bits (3*(27*P)) → Ω → Triple r → ℂ),
      (∑ z, Complex.normSq (a z)) = 1 ∧ 1-d^2 ≤ Complex.normSq (a 0) ∧
      (∀ w, p 0 w = 1) ∧ (∀ w, err 0 w = 0) ∧
      (∀ z, z ≠ 0 → Detected P t (err z)) ∧
      ∀ w, Span (fun x => mix a p w * CCZ r x + mixVec a err w x) R

def reduced (d : ℝ) (t : ℕ) := Real.sqrt (d^2/(1-d^2)/255^t)

lemma reduced_eq {d : ℝ} (hd : 0 ≤ d) (hlt : d^2 < 1) (t : ℕ) :
    reduced d t = d / Real.sqrt (1-d^2) * (255:ℝ)^(-((t:ℝ)/2)) := by
  have hp : 0 < 1-d^2 := by linarith
  unfold reduced
  rw [Real.sqrt_div (by positivity), Real.sqrt_div (sq_nonneg d), Real.sqrt_sq hd,
    Real.rpow_neg (by norm_num : (0:ℝ) ≤ 255), ← div_eq_mul_inv,
    Real.sqrt_eq_rpow ((255:ℝ)^t), div_eq_mul_one_div (t:ℝ) 2,
    Real.rpow_natCast_mul (by norm_num : (0:ℝ) ≤ 255)]

theorem transfer_budget {P r t R : ℕ} (phase : PhaseCircuit P r t)
    {d : ℝ} (hd : 0 ≤ d) (hlt : d^2 < 1) (hb : Budget (CCZ (27*P)) d R) :
    Budget (CCZ r) (reduced d t) R := by
  obtain ⟨Ω,hΩ,hn,a,p,err,ht,ha,hp,hr,he,hs⟩ := phase R d hd hlt hb
  exact amplify_words _ a p err hlt ht ha hp hr
    (fun z hz => detected_bound _ (he z hz)) hs

/-- The extra intermediate inequality suggested during review. -/
theorem transfer_rank {P r t : ℕ} (phase : PhaseCircuit P r t) (four : FourT)
    {d : ℝ} (hd : 0 ≤ d) (hlt : d^2 < 1) :
    chi (CCZ r) (d / Real.sqrt (1-d^2) * (255:ℝ)^(-((t:ℝ)/2))) ≤ chi (CCZ (27*P)) d ∧
    chi (CCZ (27*P)) d ≤ chi (T (108*P)) d := by
  rw [← reduced_eq hd hlt]
  refine ⟨chi_le (transfer_budget phase hd hlt (attain _ _)),?_⟩
  have h := four _ _ _ (attain (T (108*P)) d)
  rw [show 108*P/4 = 27*P by omega] at h
  exact chi_le h

def TowerCircuits : Prop :=
  ∀ i v : ℕ, 16^i = 2*v → 1 ≤ v → PhaseCircuit (207*(2*v)-2) (130*(2*v)) (9*v)

lemma tower_transfer (h : TowerCircuits) : TowerTransfer := by
  intro i v R d hi hv hd hlt hb
  rw [show 5589*(2*v)-54 = 27*(207*(2*v)-2) by omega] at hb
  have hp : 0 < 1-d^2 := by linarith
  exact ⟨_,(Real.sq_sqrt (by positivity : 0 ≤ d^2/(1-d^2)/255^(9*v))).le,
    transfer_budget (h i v hi hv) hd hlt hb⟩

theorem fixed_T_bound (prep : Preparation) (p : ∀ k, Planar k) (four : FourT)
    (circuits : TowerCircuits) {m : ℕ} (hm : 0 < m) (δ : ℝ)
    (hd : (2:ℝ)^(-((m:ℝ)/3000)) ≤ 1-δ^2) :
    (2:ℝ)^((m:ℝ)/3000) ≤ chi (T m) δ :=
  fixed_approximate prep p four (tower_transfer circuits) powers_T hm δ hd

theorem fixed_CCZ_bound (prep : Preparation) (p : ∀ k, Planar k)
    (circuits : TowerCircuits) {m : ℕ} (hm : 0 < m) (δ : ℝ)
    (hd : (2:ℝ)^(-((m:ℝ)/750)) ≤ 1-δ^2) :
    (2:ℝ)^((m:ℝ)/750) ≤ chi (CCZ m) δ :=
  fixed_approximate_ccz prep p (tower_transfer circuits) powers_CCZ hm δ hd

end Projector
