import Projector.Rank
noncomputable section
namespace Projector
open scoped Classical
variable {V W : Type} [AddCommGroup V] [Module Bit V] [AddCommGroup W] [Module Bit W]

def doubleBit (b : Bit) : ZMod 4 := if b = 0 then 0 else 2
lemma double_add : ∀ a b, doubleBit (a+b) = doubleBit a + doubleBit b := by decide

lemma i_add (a b : ZMod 4) :
    Complex.I ^ (a+b).val = Complex.I^a.val * Complex.I^b.val := by
  rw [← pow_add, ZMod.val_add]
  have h := Nat.mod_add_div (a.val+b.val) 4
  conv_rhs => rw [← h, pow_add, pow_mul, Complex.I_pow_four, one_pow, mul_one]

lemma quad_add {f g : V → ZMod 4} (hf : Quadratic f) (hg : Quadratic g) :
    Quadratic (fun x => f x + g x) := by
  obtain ⟨B,hB⟩ := hf
  obtain ⟨C,hC⟩ := hg
  refine ⟨B+C,?_⟩
  intro x y
  change _ = _ + doubleBit (B x y + C x y)
  dsimp only
  rw [double_add, hB, hC]
  unfold doubleBit
  abel

lemma quad_affine {f : V → ZMod 4} (hf : Quadratic f) (A : W →ₗ[Bit] V) (b : V) :
    Quadratic (fun x => f (A x+b)-f b) := by
  obtain ⟨B,hB⟩ := hf
  refine ⟨(B.comp A).compl₂ A,?_⟩
  intro x y
  change _ = _ + doubleBit (B (A x) (A y))
  have h (u v : V) : f (u+v) = f u + f v + doubleBit (B u v) := hB u v
  dsimp only
  rw [map_add, h (A x+A y), h (A x) (A y), h (A x) b, h (A y) b, map_add,
    LinearMap.add_apply, double_add]
  abel

lemma ray_zero : Ray (fun _ : V => (0:ℂ)) := by
  exact ⟨⊤,0,0,fun _ => 0,⟨0,by simp⟩,by simp⟩

lemma ray_scale {v : V → ℂ} (hv : Ray v) (d : ℂ) : Ray (fun y => d*v y) := by
  obtain ⟨L,x,c,f,hf,he⟩ := hv
  refine ⟨L,x,d*c,f,hf,?_⟩
  intro y
  dsimp only
  rw [he]; split <;> simp [mul_assoc]

lemma ray_product {v w : V → ℂ} (hv : Ray v) (hw : Ray w) :
    Ray (fun y => v y * w y) := by
  obtain ⟨L,x,c,f,hf,he⟩ := hv
  obtain ⟨M,z,d,g,hg,hh⟩ := hw
  by_cases h : ∃ t, t-x ∈ L ∧ t-z ∈ M
  · obtain ⟨t,ht,hu⟩ := h
    refine ⟨L ⊓ M,t,c*d,_,quad_add hf hg,?_⟩
    intro y
    have eq1 : y-t ∈ L ↔ y-x ∈ L := by
      constructor
      · intro hy; simpa using L.add_mem hy ht
      · intro hy; simpa using L.sub_mem hy ht
    have eq2 : y-t ∈ M ↔ y-z ∈ M := by
      constructor
      · intro hy; simpa using M.add_mem hy hu
      · intro hy; simpa using M.sub_mem hy hu
    dsimp only
    rw [he, hh, i_add, Submodule.mem_inf, eq1, eq2]
    split_ifs <;> first | ring1 | tauto
  · have hz : (fun y => v y*w y) = fun _ => 0 := by
      funext y
      rw [he,hh]
      split_ifs <;> first | exact (h ⟨y,by assumption,by assumption⟩).elim | simp
    rw [hz]; exact ray_zero

lemma ray_affine {v : V → ℂ} (hv : Ray v) (A : W →ₗ[Bit] V) (b : V) :
    Ray (fun y => v (A y+b)) := by
  obtain ⟨L,x,c,f,hf,he⟩ := hv
  by_cases h : ∃ t, A t+b-x ∈ L
  · obtain ⟨t,ht⟩ := h
    refine ⟨L.comap A,t,c*Complex.I^(f b).val,_,quad_affine hf A b,?_⟩
    intro y
    have eq : y-t ∈ L.comap A ↔ A y+b-x ∈ L := by
      rw [Submodule.mem_comap, map_sub]
      constructor
      · intro hy
        convert L.add_mem hy ht using 1
        abel
      · intro hy
        convert L.sub_mem hy ht using 1
        abel
    dsimp only
    rw [he, if_congr eq rfl rfl, mul_assoc, ← i_add, add_sub_cancel]
  · push Not at h
    have hz : (fun y => v (A y+b)) = fun _ => 0 := by funext y; simp [he,h]
    rw [hz]; exact ray_zero

lemma ray_linear {v : V → ℂ} (hv : Ray v) (A : W →ₗ[Bit] V) :
    Ray (fun y => v (A y)) := by simpa using ray_affine hv A 0

end Projector
