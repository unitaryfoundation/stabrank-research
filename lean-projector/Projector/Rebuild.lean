import Projector.Contraction
noncomputable section
namespace Projector.Current
open Finset
variable {k t B l : ℕ}

lemma hash_width (hk : 2*t ≤ k) (hB : B * 2^(2*t) = 2*2^(2*k)) :
    4*((k+1)*2^t)*B ≤ 2^(bits k t) ∧
    2^(2*t)*B*2^20 ≤ 2^(bits k t)*2^t := by
  let L := ⌈lg ((k:ℝ)+1)⌉₊
  have hh : k+1 ≤ 2^L := by
    have hh := (lg_le_iff (by positivity : 0 < (k:ℝ)+1)).mp
      (show lg ((k:ℝ)+1) ≤ L from Nat.le_ceil _)
    rw [Real.rpow_natCast] at hh
    exact_mod_cast hh
  have he : 2^(bits k t)*2^t = (2:ℕ)^(2*k)*2^L*2^24 := by
    rw [← pow_add,show bits k t+t = 2*k+L+24 by unfold bits L; omega,pow_add,pow_add]
  constructor
  · apply Nat.le_of_mul_le_mul_right _ (show 0 < 2^t by positivity)
    rw [he,show 4*((k+1)*2^t)*B*2^t = 4*(k+1)*(B*2^(2*t)) by rw [two_mul t,pow_add]; ring,hB]
    apply (Nat.mul_le_mul_right _ (Nat.mul_le_mul_left 4 hh)).trans
    rw [show 4*2^L*(2*2^(2*k)) = 2^(2*k)*2^L*8 by ring]
    exact Nat.mul_le_mul_left _ (by decide)
  · rw [he,mul_comm _ B,hB]
    have h : 1 ≤ 2^L := by omega
    rw [show 2*2^(2*k)*2^20 = 2^(2*k)*1*2^21 by ring]
    exact Nat.mul_le_mul (Nat.mul_le_mul_left _ h) (by decide)

lemma error_arithmetic (hk : 20 ≤ k) (ht : 2*t ≤ k)
    (hB : B*2^(2*t) = 2*2^(2*k)) (hl : 2^(2*t)*B*2^20 ≤ 2^l*2^t)
    {A D err : ℝ} (hA : A ≤ B)
    (hd : D ≤ A*((3/4:ℝ)^(4*k)+4*(B/(2*2^l*2^t:ℝ))))
    (he : err ≤ (2:ℝ)^(2*t)*2^(2*t)*(4*D)) :
    err/2^(2*k) ≤ 1/100 := by
  have hh : (B:ℝ)*2^(2*t) = 2*2^(2*k) := by exact_mod_cast hB
  have hj : (2:ℝ)^(2*t)*B*2^20 ≤ 2^l*2^t := by exact_mod_cast hl
  have hm : (2:ℝ)^(2*t)*(3/4:ℝ)^(4*k) ≤ 1/1000 := by
    calc
      _ ≤ (2:ℝ)^k*(3/4:ℝ)^(4*k) := by gcongr; norm_num
      _ = (81/128:ℝ)^k := by rw [pow_mul,← mul_pow]; norm_num
      _ ≤ (81/128:ℝ)^20 := pow_le_pow_of_le_one (by norm_num) (by norm_num) hk
      _ ≤ _ := by norm_num
  have hn : (2:ℝ)^(2*t)*(B/(2*2^l*2^t:ℝ)) ≤ 1/100000 := by
    rw [← mul_div_assoc,div_le_iff₀ (by positivity)]
    linarith [show 0 ≤ (2:ℝ)^l*2^t by positivity]
  let e := (3/4:ℝ)^(4*k)+4*(B/(2*2^l*2^t:ℝ))
  have hs : (2:ℝ)^(2*t)*e ≤ 1/800 := by unfold e; linarith
  have hD : D ≤ B*e := hd.trans (mul_le_mul_of_nonneg_right hA (by positivity))
  rw [div_le_iff₀ (by positivity)]
  calc
    err ≤ (2:ℝ)^(2*t)*2^(2*t)*(4*(B*e)) := he.trans (by gcongr)
    _ = 4*((B:ℝ)*2^(2*t))*(2^(2*t)*e) := by ring
    _ ≤ 4*((B:ℝ)*2^(2*t))*(1/800) := by gcongr
    _ = _ := by rw [hh]; ring

/-- Finite reconstruction with one fixed character. The uniform upper
bound on sector size is sufficient, at a constant factor of two. -/
theorem decoder : Decoder := by
  intro k t R hk ht hv G hm
  have h20 : 20 ≤ k := by exact_mod_cast (show (20:ℝ) ≤ k by linarith)
  have ht' : 2*t ≤ k := by exact_mod_cast (show (2:ℝ)*t ≤ k by linarith)
  let B := 2^(2*k-2*t+1)
  have he : B*2^(2*t) = 2*2^(2*k) := by
    unfold B
    rw [pow_succ,mul_right_comm,Nat.pow_sub_mul_pow _ (show 2*t ≤ 2*k by omega),mul_comm]
  have hB (z : Bits (2*t)) : (labels G z).card ≤ B := by
    apply Nat.le_of_mul_le_mul_right _ (show 0 < 2^(2*t) by positivity)
    rw [he,pow_mul 2 2 k]
    exact (sizes G z hm).2
  obtain ⟨hl,hh⟩ := hash_width ht' he
  have hA : 4*(unionLabels G 0 t).card ≤ 2^(bits k t) := by
    apply le_trans _ hl
    rw [mul_assoc]
    apply Nat.mul_le_mul_left
    apply card_biUnion_le.trans
    have h := sum_le_card_nsmul (protectedSet k t)
      (fun z => (labels G (0+dualCode G z)).card) B (fun _ _ => hB _)
    simpa only [smul_eq_mul] using h.trans (Nat.mul_le_mul_right B (protected_size k t))
  rw [two_mul k] at hv
  obtain ⟨u,hu,hu'⟩ := hv
  obtain ⟨E,hE,hD⟩ := iterate (∑ i, u i) G 0 t (by norm_num at hu'; linarith)
    (show Span _ R from ⟨u,hu,rfl⟩) hB hA (4*k)
  obtain ⟨W,hW,herr⟩ := restore_projection G 0 E hE
  exact ⟨0,W,hW,error_arithmetic h20 ht' he hh (Nat.cast_le.mpr (hB 0)) hD herr⟩
end Projector.Current
