import Projector.Tensor
import Projector.Corollary
noncomputable section
namespace Projector
open Finset
open scoped ComplexConjugate

lemma project_line {V : Type} [AddCommGroup V] [Module Bit V] [Fintype V]
    {t v : V → ℂ} {R : ℕ} (ht : sqNorm t = 1) (hv : 0 < sqNorm v)
    (hs : Span v R) : ∃ δ : ℝ, 0 ≤ δ ∧ 1-δ^2 = fidelity t v ∧ Budget t δ R := by
  let z := ∑ x, t x * conj (v x)
  let c := z / (sqNorm v : ℂ)
  let w := fun x => c*v x
  have hw : sqNorm w = Complex.normSq z / sqNorm v := by
    rw [show w = (fun x => c*v x) from rfl, norm_scale]
    unfold c
    rw [Complex.normSq_div,Complex.normSq_ofReal]
    field_simp
  have hi : ∑ x, w x * conj (t x) = c * conj z := by
    simp only [w,z,map_sum,map_mul,starRingEnd_self_apply,mul_sum]
    apply sum_congr rfl
    intros
    ring
  have hr : (c*conj z).re = Complex.normSq z / sqNorm v := by
    unfold c
    rw [div_mul_eq_mul_div,Complex.mul_conj,Complex.div_ofReal_re,Complex.ofReal_re]
  have he : sqNorm (w-t) = sqNorm w + sqNorm t - 2*(c * conj z).re := by
    rw [← hi]
    simp only [sqNorm, Pi.sub_apply, Complex.normSq_sub, sum_sub_distrib,
      sum_add_distrib, ← mul_sum, Complex.re_sum]
  have hδ := Real.sq_sqrt (norm_nonneg' (w-t))
  refine ⟨_,Real.sqrt_nonneg (sqNorm (w-t)),?_,(hs.scale c).budget hδ.ge⟩
  change _ = Complex.normSq z / sqNorm v
  linarith

variable {V : ℕ → Type} [∀ m, AddCommGroup (V m)] [∀ m, Module Bit (V m)]
  [∀ m, Fintype (V m)]

structure Family (t : ∀ m, V m → ℂ) where
  split : ∀ m n, V (m+n) ≃ₗ[Bit] V m × V n
  factors : ∀ m n, t (m+n) = tensor (split m n) (t m) (t n)
  unit : ∀ m, sqNorm (t m) = 1
  empty : Fintype.card (V 0) = 1

theorem family_powers (t : ∀ m, V m → ℂ) (h : Family t) : Powers t := by
  intro m j N R v hv hb hn
  have hspan := span_exact hb
  have hp : 0 < sqNorm v := lt_of_not_ge (fun hh => hv (eq_zero_of_norm hh))
  have powSpan (l : ℕ) : ∃ u : V (m*l) → ℂ, Span u (R^l) ∧ 0 < sqNorm u ∧
      fidelity (t (m*l)) u = fidelity (t m) v ^ l := by
    induction l with
    | zero =>
      rw [mul_zero, pow_zero, pow_zero]
      have hh := span_exact (basis_budget (t 0) 0)
      rw [h.empty] at hh
      refine ⟨t 0, hh,by rw [h.unit]; norm_num,?_⟩
      unfold fidelity
      simp only [Complex.mul_conj, ← Complex.ofReal_sum]
      change Complex.normSq (sqNorm (t 0) : ℂ) / sqNorm (t 0) = 1
      rw [h.unit]; norm_num
    | succ l ih =>
      obtain ⟨u,hu,hu',he⟩ := ih
      rw [Nat.mul_succ, pow_succ, pow_succ]
      refine ⟨_,hu.tensor hspan (h.split (m*l) m),?_,?_⟩
      · rw [norm_tensor]; exact mul_pos hu' hp
      · rw [h.factors, fidelity_tensor, he]
  obtain ⟨u,hu,hu',he⟩ := powSpan j
  obtain ⟨δ,hd,hδ,hb'⟩ := project_line (h.unit (m*j)) hu' hu
  refine ⟨δ,hd,hδ.trans he,?_⟩
  have drop (a b : ℕ) (hab : a ≤ b) (hh : Budget (t b) δ (R^j)) :
      Budget (t a) δ (R^j) := by
    obtain ⟨l,rfl⟩ := Nat.exists_eq_add_of_le hab
    rw [h.factors] at hh
    exact drop_right _ (h.unit l) hh
  exact drop N (m*j) hn hb'

def bitSplit (m n : ℕ) : Bits (m+n) ≃ₗ[Bit] Bits m × Bits n where
  toEquiv := (Fin.appendEquiv m n).symm
  map_add' _ _ := rfl
  map_smul' _ _ := rfl

theorem powers_T : Powers T := by
  apply family_powers T
  refine ⟨bitSplit,?_,norm_T,by simp [Bits,Bit]⟩
  intro m n
  funext x
  unfold T tensor
  rw [Fin.prod_univ_add]
  rfl

def tripleSplit (m n : ℕ) : Triple (m+n) ≃ₗ[Bit] Triple m × Triple n :=
  let L := bitSplit m n
  let A := (L.prodCongr L).trans (LinearEquiv.prodProdProdComm Bit _ _ _ _)
  (A.prodCongr L).trans (LinearEquiv.prodProdProdComm Bit _ _ _ _)

lemma normBell_add (m n : ℕ) : normBell (m+n) = normBell m * normBell n := by
  unfold normBell
  rw [Fintype.card_congr (bitSplit m n).toEquiv, Fintype.card_prod, Nat.cast_mul,
    Real.sqrt_mul (by positivity), Complex.ofReal_mul, mul_inv]

theorem powers_CCZ : Powers CCZ := by
  apply family_powers CCZ
  refine ⟨tripleSplit,?_,norm_CCZ,by simp [Triple,Pair,Bits,Bit]⟩
  intro m n
  funext p
  unfold CCZ tensor
  rw [mul_add, normBell_add]
  have hdot : dot p.2 (p.1.1*p.1.2) =
      dot (tripleSplit m n p).1.2 ((tripleSplit m n p).1.1.1*(tripleSplit m n p).1.1.2) +
      dot (tripleSplit m n p).2.2 ((tripleSplit m n p).2.1.1*(tripleSplit m n p).2.1.2) := by
    unfold dot
    rw [Fin.sum_univ_add]
    rfl
  rw [hdot,sign_add]
  ring

end Projector
