import Projector.Tensor
noncomputable section
namespace Projector
open Finset
open scoped Classical
variable {V : Type} [AddCommGroup V] [Module Bit V]

lemma phase_bit (a : ZMod 4) :
    Ray (fun b : Bit => Complex.I ^ (a * b.val : ZMod 4).val) := by
  let f (b : Bit) := a * (b.val : ZMod 4)
  have he : ∀ a : ZMod 4, ∃ t : Bit, ∀ b c : Bit,
      a * ((b+c).val : ZMod 4) = a * b.val + a * c.val + doubleBit (t*(b*c)) := by decide
  obtain ⟨t,ht⟩ := he a
  refine ⟨⊤,0,1,f,⟨t • LinearMap.mul Bit Bit,?_⟩,?_⟩
  · intro x y; exact ht x y
  · intro x; simp [f]

lemma binary (b : Bit) : b = 0 ∨ b = 1 := (by decide : ∀ b : Bit, b=0 ∨ b=1) b

lemma branch_phase (a : ZMod 4) :
    Ray (fun b : Bit => 1 + Complex.I^a.val * sign b) := by
  have ha : a = 0 ∨ a = 1 ∨ a = 2 ∨ a = 3 :=
    (by decide : ∀ a : ZMod 4, a=0 ∨ a=1 ∨ a=2 ∨ a=3) a
  have val2 : (2 : ZMod 4).val = 2 := by decide
  have val3 : (3 : ZMod 4).val = 3 := by decide
  rcases ha with rfl | rfl | rfl | rfl
  · convert delta_ray (0:Bit) 2 using 1
    funext b; rcases binary b with rfl | rfl <;> norm_num [sign]
  · convert ray_scale (phase_bit 3) (1+Complex.I) using 1
    funext b; rcases binary b with rfl | rfl <;>
      simp only [sign, if_true, one_ne_zero, if_false, show (1 : ZMod 4).val = 1 by decide,
        show (0 : ZMod 2).val = 0 by decide, show (1 : ZMod 2).val = 1 by decide,
        Nat.cast_zero, Nat.cast_one, mul_zero, mul_one, ZMod.val_zero, val3, pow_zero,
        pow_one, show Complex.I^3 = -Complex.I by rw [pow_succ,Complex.I_sq]; ring]
    all_goals first | ring1 | linear_combination Complex.I_sq
  · convert delta_ray (1:Bit) 2 using 1
    funext b; rcases binary b with rfl | rfl <;> norm_num [sign,val2,Complex.I_sq]
  · convert ray_scale (phase_bit 1) (1-Complex.I) using 1
    funext b; rcases binary b with rfl | rfl <;>
      simp only [sign, if_true, one_ne_zero, if_false, show (1 : ZMod 4).val = 1 by decide,
        show (0 : ZMod 2).val = 0 by decide, show (1 : ZMod 2).val = 1 by decide,
        Nat.cast_zero, Nat.cast_one, mul_zero, mul_one, ZMod.val_zero, val3, pow_zero,
        pow_one, show Complex.I^3 = -Complex.I by rw [pow_succ,Complex.I_sq]; ring]
    all_goals first | ring1 | linear_combination Complex.I_sq

lemma ray_sum_bit {v : V × Bit → ℂ} (hv : Ray v) :
    Ray (fun x => ∑ y, v (x,y)) := by
  obtain ⟨L,u,c,f,⟨B,hB⟩,he⟩ := hv
  let d : V × Bit := (0,1)
  let A := LinearMap.inl Bit V Bit
  by_cases hd : d ∈ L
  · have h0 : Ray (fun x => v (x,0)) :=
      ray_linear ⟨L,u,c,f,⟨B,hB⟩,he⟩ A
    have h1 := ray_linear (branch_phase (f d)) ((B.flip d).comp A)
    convert ray_product h0 h1 using 1
    funext x
    have hbit : (univ : Finset Bit) = {0,1} := by decide
    rw [hbit,sum_pair (by decide : (0:Bit) ≠ 1)]
    change v (x,0) + v (x,1) =
      v (x,0) * (1+Complex.I^(f d).val * sign (B (x,0) d))
    have hx : (x,(1:Bit)) = (x,0)+d := by simp [d]
    have hm : (x,(0:Bit))+d-u ∈ L ↔ (x,0)-u ∈ L := by
      rw [add_sub_right_comm]; exact L.add_mem_iff_left hd
    rw [he, he (x,1),hx,if_congr hm rfl rfl,hB,i_add,i_add]
    have hs (b : Bit) : Complex.I ^ (if b = 0 then (0 : ZMod 4) else 2).val = sign b := by
      split <;> simp_all only [sign, if_true, if_false, ZMod.val_zero, pow_zero,
        show (2:ZMod 4).val = 2 by decide, Complex.I_sq]
    rw [hs]
    split <;> ring
  · let π : L →ₗ[Bit] V := (LinearMap.fst Bit V Bit).comp L.subtype
    have hinj : Function.Injective π := by
      rw [injective_iff_map_eq_zero]
      intro z hz
      change z.val.1 = 0 at hz
      rcases binary z.val.2 with h | h
      · exact Subtype.ext (Prod.ext hz h)
      · exact (hd (show d ∈ L from (show z.val = d from Prod.ext hz h) ▸ z.property)).elim
    obtain ⟨inv,hL⟩ := π.exists_leftInverse_of_injective (LinearMap.ker_eq_bot.mpr hinj)
    let g : V →ₗ[Bit] Bit := (LinearMap.snd Bit V Bit).comp (L.subtype.comp inv)
    let q := u.2 - g u.1
    let F := (LinearMap.id : V →ₗ[Bit] V).prod g
    have hh : ∀ x y, (x,y)-u ∈ L → y = g x + q := by
      intro x y hy
      let z : L := ⟨(x,y)-u,hy⟩
      have hh : inv (π z) = z := DFunLike.congr_fun hL z
      have hg : g (x-u.1) = y-u.2 := congrArg (fun z : L => z.val.2) hh
      rw [map_sub] at hg
      unfold q
      linear_combination -hg
    have hv' : Ray v := ⟨L,u,c,f,⟨B,hB⟩,he⟩
    convert ray_affine hv' F (0,q) using 1
    funext x
    rw [sum_eq_single_of_mem (g x+q) (mem_univ _)]
    · change v (x,g x+q) = v ((x,g x)+(0,q))
      simp
    intro b _ hn
    rw [he,if_neg (mt (hh x b) hn)]

end Projector
