import Projector.Interfaces
import Projector.Evaluation
import Projector.Packing
noncomputable section
namespace Projector
open Filter

lemma upper_ccz (e : ℕ → ℝ) :
    ∀ᶠ n : ℕ in atTop, lg (chi (CCZ n) (e n)) / n ≤ 3 := by
  filter_upwards [eventually_ge_atTop (1:ℕ)] with n hn
  have hp : (0:ℝ) < n := by exact_mod_cast hn
  have hc : Fintype.card (Triple n) = 2^(3*n) := by
    simp [Triple,Pair,Bits,Bit,ZMod.card,show 3*n = n+n+n by omega,pow_add]
  rw [div_le_iff₀ hp]
  exact_mod_cast log_dimension (CCZ n) (e n) hc

lemma upper_t (e : ℕ → ℝ) :
    ∀ᶠ n : ℕ in atTop, lg (chi (T n) (e n)) / n ≤ 1 := by
  filter_upwards [eventually_ge_atTop (1:ℕ)] with n hn
  have hp : (0:ℝ) < n := by exact_mod_cast hn
  rw [div_le_iff₀ hp, one_mul]
  exact log_dimension (T n) (e n) (by simp [Bits,Bit,ZMod.card])

variable (prep : Preparation) (p : ∀ k, Planar k) (four : FourT)
include prep p in
lemma ccz_tail (e : ℕ → ℝ) :
    ∀ᶠ n : ℕ in atTop, Refined n (lg (chi (CCZ n) (e n))) (e n ^ 2) := by
  filter_upwards [eventually_ge_atTop (1:ℕ)] with n hn
  exact from_budget prep (p n) hn (attain _ _)

include prep p four in
lemma t_tail (e : ℕ → ℝ) :
    ∀ᶠ n : ℕ in atTop, Refined ((n/4:ℕ):ℝ) (lg (chi (T n) (e n))) (e n ^ 2) := by
  filter_upwards [eventually_ge_atTop (4:ℕ)] with n hn
  exact from_budget prep (p (n/4)) (by omega) (four _ _ _ (attain _ _))

include prep p four in
theorem theorem_one {e d : ℕ → ℝ} (he : Decays e 0.10175) (hd : Decays d 0.0254375) :
    0.0582 ≤ liminf (fun k : ℕ => lg (chi (CCZ k) (e k)) / k) atTop ∧
    0.01455 ≤ liminf (fun m : ℕ => lg (chi (T m) (d m)) / m) atTop := by
  refine ⟨ccz_rate he (upper_ccz e) ?_, t_rate hd (upper_t d) ?_⟩
  · filter_upwards [ccz_tail prep p e] with k hk
    exact ⟨hk.choose⟩
  · filter_upwards [t_tail prep p four d] with m hm
    exact ⟨hm.choose⟩

include prep p four in
theorem theorem_one_refined {e d : ℕ → ℝ}
    (he : ExpError e 0.10175) (hd : ExpError d 0.0254375) :
    0.0582 ≤ liminf (fun k : ℕ => lg (chi (CCZ k) (e k)) / k) atTop ∧
    0.01455 ≤ liminf (fun m : ℕ => lg (chi (T m) (d m)) / m) atTop :=
  ⟨refined_ccz_rate he (upper_ccz e) (ccz_tail prep p e),
   refined_t_rate hd (upper_t d) (t_tail prep p four d)⟩

/-- Derived via tower_circuits and tower_transfer. The phase-code circuit at the tower levels,
with the squared error form of the amplification estimate. -/
def TowerTransfer : Prop :=
  ∀ (i v R : ℕ) (d : ℝ), 16^i = 2*v → 1 ≤ v → 0 ≤ d → d^2 < 1 →
    Budget (CCZ (5589*(2*v)-54)) d R →
    ∃ ε : ℝ, ε^2 ≤ d^2/(1-d^2)/255^(9*v) ∧ Budget (CCZ (130*(2*v))) ε R

/-- Projection onto tensor powers of a line followed by disposal of copies.
This internal lemma is separate from the code and the tower inputs. -/
def Powers {V : ℕ → Type} [∀ m, AddCommGroup (V m)] [∀ m, Module Bit (V m)]
    [∀ m, Fintype (V m)] (target : ∀ m, V m → ℂ) : Prop :=
  ∀ (m j N R : ℕ) (v : V m → ℂ), v ≠ 0 → Budget v 0 R → N ≤ m*j →
    ∃ δ : ℝ, 0 ≤ δ ∧ 1-δ^2 = fidelity (target m) v ^ j ∧ Budget (target N) δ (R^j)

include prep p in
theorem transfer_to_estimates (transfer : TowerTransfer)
    {i v R j : ℕ} (hi : 16^i = 2*v) (hv : 1 ≤ v) {f δ : ℝ}
    (hf : 0 < f) (hd : 0 ≤ δ) (hd' : 1-δ^2 = f^j)
    (hb : Budget (CCZ (5589*(2*v)-54)) δ (R^j)) :
    ∃ e : ℝ, 0 ≤ e ∧ e ≤ 1/(f^j*255^(9*v)) ∧
        Nonempty (Estimates (130*(2*(v:ℝ))) (j*lg R) e) := by
  have hp : 0 < f^j := by positivity
  have hlt : δ^2 < 1 := by linarith
  obtain ⟨ε,hε,he⟩ := transfer i v _ δ hi hv hd hlt hb
  refine ⟨ε^2,sq_nonneg _,hε.trans ?_,?_⟩
  · rw [hd', div_div]
    exact div_le_div_of_nonneg_right hlt.le (by positivity)
  · obtain ⟨w,_⟩ := from_budget prep (p _) (by omega : 0 < 130*(2*v)) he
    push_cast at w
    rw [lg_natpow] at w
    exact ⟨w⟩

include prep p four in
theorem theorem_two (transfer : TowerTransfer) (powers : Powers T)
    {m : ℕ} (hm : 0 < m) (v : Bits m → ℂ) (hv : v ≠ 0)
    (hf : (2:ℝ)^(-((m:ℝ)/3000)) ≤ fidelity (T m) v) :
    (2:ℝ)^((m:ℝ)/3000) ≤ chi v 0 := by
  have hp : 0 < fidelity (T m) v := lt_of_lt_of_le (by positivity) hf
  have hlog : (m:ℝ)/3000 ≤ lg (chi v 0) := by
    apply fixed_rate hm hf
    intro i u j hi hu hN
    obtain ⟨δ,hd,hf',hb⟩ := powers m j _ _ v hv (attain _ _) hN
    have hc := four _ _ _ hb
    rw [show (22356*(2*u)-216)/4 = 5589*(2*u)-54 by omega] at hc
    exact transfer_to_estimates prep p transfer hi hu hp hd hf' hc
  by_cases hz : chi v 0 = 0
  · simp [hz,lg] at hlog
    have : (0:ℝ) < m := by exact_mod_cast hm
    linarith
  exact (le_lg_iff (by exact_mod_cast Nat.pos_of_ne_zero hz : (0:ℝ) < chi v 0)).mp hlog

include prep p in
theorem fixed_ccz (transfer : TowerTransfer) (powers : Powers CCZ)
    {m : ℕ} (hm : 0 < m) (v : Triple m → ℂ) (hv : v ≠ 0)
    (hf : (2:ℝ)^(-((m:ℝ)/750)) ≤ fidelity (CCZ m) v) :
    (2:ℝ)^((m:ℝ)/750) ≤ chi v 0 := by
  have hp : 0 < fidelity (CCZ m) v := lt_of_lt_of_le (by positivity) hf
  have hlog : (m:ℝ)/750 ≤ lg (chi v 0) := by
    apply fixed_ccz_rate hm hf
    intro i u j hi hu hN
    obtain ⟨δ,hd,hf',hb⟩ := powers m j _ _ v hv (attain _ _) hN
    exact transfer_to_estimates prep p transfer hi hu hp hd hf' hb
  by_cases hz : chi v 0 = 0
  · simp [hz,lg] at hlog
    have : (0:ℝ) < m := by exact_mod_cast hm
    linarith
  exact (le_lg_iff (by exact_mod_cast Nat.pos_of_ne_zero hz : (0:ℝ) < chi v 0)).mp hlog

end Projector
