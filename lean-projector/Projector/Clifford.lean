import Projector.Four
noncomputable section
namespace Projector
variable {V : Type} [AddCommGroup V] [Module Bit V] {k : ℕ}

lemma sign_as_phase (x y : Bit) :
    sign (x*y) = iph 1 x * iph 1 y * iph 3 (x+y) := by
  rcases binary x with rfl | rfl <;> rcases binary y with rfl | rfl <;>
    simp [bit_add,sign,iph_one,iph_zero,iph_three,Complex.I_mul_I]

lemma ray_pair_phase (A B : V →ₗ[Bit] Bit) (a b : Bit) :
    Ray (fun v => sign ((A v+a)*(B v+b))) := by
  simp_rw [sign_as_phase]
  have h := ray_product (ray_product (ray_affine (phase_bit 1) A a)
    (ray_affine (phase_bit 1) B b)) (ray_affine (phase_bit 3) (A+B) (a+b))
  convert h using 1
  funext x
  simp only [iph,LinearMap.add_apply]
  rw [add_add_add_comm (A x) a (B x) b]

lemma ray_dot (A B : V →ₗ[Bit] Bits k) (a b : Bits k) :
    Ray (fun v => sign (dot (A v+a) (B v+b))) := by
  simp only [dot, sign_sum]
  apply ray_prod Finset.univ (fun i x => sign ((A x+a) i * (B x+b) i))
  intro i
  let L : Bits k →ₗ[Bit] Bit := LinearMap.proj i
  exact ray_pair_phase (L.comp A) (L.comp B) _ _

def multConst (d : Bits k) : Bits k →ₗ[Bit] Bits k where
  toFun x := x*d
  map_add' _ _ := add_mul _ _ _
  map_smul' := by intros; ext; simp [mul_assoc]

def cubic (p : Triple k) := dot p.2 (p.1.1*p.1.2)

lemma cubic_difference (p u : Triple k) :
    cubic p + cubic (p+u) =
      dot (p.1.1+u.1.1) ((p.1.2+u.1.2)*u.2) + dot p.2 (p.1.1*u.1.2) +
      dot p.2 ((p.1.2+u.1.2)*u.1.1) := by
  simp only [cubic,dot,← Finset.sum_add_distrib,Prod.fst_add,Prod.snd_add,Pi.add_apply,Pi.mul_apply]
  apply Finset.sum_congr rfl
  intro i _
  have hh : ∀ a b c x y z : Bit, c*(a*b)+(c+z)*((a+x)*(b+y)) =
    (a+x)*((b+y)*z)+c*(a*y)+c*((b+y)*x) := by decide
  exact hh _ _ _ _ _ _

lemma ray_difference (u : Triple k) :
    Ray (fun p => sign (cubic p + cubic (p+u))) := by
  let A := LinearMap.fst Bit (Pair k) (Bits k)
  let X := (LinearMap.fst Bit (Bits k) (Bits k)).comp A
  let Y := (LinearMap.snd Bit (Bits k) (Bits k)).comp A
  let Z := LinearMap.snd Bit (Pair k) (Bits k)
  have hh := ray_product (ray_product
    (ray_dot X ((multConst u.2).comp Y) u.1.1 (u.1.2*u.2))
    (ray_dot Z ((multConst u.1.2).comp X) 0 0))
    (ray_dot Z ((multConst u.1.1).comp Y) 0 (u.1.2*u.1.1))
  simpa only [X,Y,Z,A,LinearMap.comp_apply,LinearMap.fst_apply,LinearMap.snd_apply,
    multConst,LinearMap.coe_mk,AddHom.coe_mk,add_zero,cubic_difference,sign_add,add_mul] using hh

def twirlInput (v : Triple k → ℂ) (u p : Triple k) :=
  sign (cubic p + cubic (p+u)) * v (p+u)

lemma twirl_span {v : Triple k → ℂ} {R : ℕ} (h : Span v R) (u : Triple k) :
    Span (twirlInput v u) R :=
  (h.pull LinearMap.id u).phase (ray_difference u)

end Projector
