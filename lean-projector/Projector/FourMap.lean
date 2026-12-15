import Projector.Gadget
import Projector.Sizes
noncomputable section
namespace Projector
open Finset
open scoped ComplexConjugate
variable {k : ℕ}

abbrev Blocks (k : ℕ) := Pair k × Pair k
def blocksAux (k m : ℕ) (h : m = (k+k)+(k+k)) : Bits m ≃ₗ[Bit] Blocks k := by
  subst m
  exact (bitSplit _ _).trans ((bitSplit k k).prodCongr (bitSplit k k))

def blocks (k : ℕ) := blocksAux k (4*k) (by omega)

def layout (k : ℕ) : Triple k × Bits k →ₗ[Bit] Blocks k where
  toFun p :=
    let x := p.1.1.1
    let y := p.1.1.2
    let b := p.2
    ((b,b+x),(b+y,b+x+y))
  map_add' := by intro x y; ext <;> simp <;> abel
  map_smul' := by intro c x; ext <;> simp

def address (w : Bits k) (p : Triple k) (b : Bits k) : Bits (4*k) :=
  (blocks k).symm (layout k (p,b) + ((0,0),(0,w)))

lemma blocks_T (x : Blocks k) :
    T (4*k) ((blocks k).symm x) =
    (T k x.1.1 * T k x.1.2)*(T k x.2.1 * T k x.2.2) := by
  have addT (m n : ℕ) (u : Bits m) (v : Bits n) :
      T (m+n) ((bitSplit m n).symm (u,v)) = T m u * T n v := by
    unfold T
    rw [Fin.prod_univ_add]
    simp [bitSplit]
  have hh (m : ℕ) (h : m = (k+k)+(k+k)) :
      T m ((blocksAux k m h).symm x) =
        (T k x.1.1 * T k x.1.2)*(T k x.2.1 * T k x.2.2) := by
    subst m
    change T _ ((bitSplit (k+k) (k+k)).symm
      ((bitSplit k k).symm x.1,(bitSplit k k).symm x.2)) = _
    rw [addT, addT k k x.1.1 x.1.2, addT k k x.2.1 x.2.2]
  exact hh _ _

def addr (k : ℕ) (p : Bits k × Pair k × Bits k) :=
  address p.1 (p.2.1,0) p.2.2

theorem addr_bijective (k : ℕ) : Function.Bijective (addr k) := by
  rw [Fintype.bijective_iff_injective_and_card]
  constructor
  · rintro ⟨w,⟨x,y⟩,b⟩ ⟨w',⟨x',y'⟩,b'⟩ he
    simp [addr,address,layout] at he
    grind
  · simp [Pair,Bits,Bit,ZMod.card,show 4*k=k+(k+k+k) by omega,pow_add,mul_assoc]

def coeff (w : Bits k) (p : Triple k) (b : Bits k) :=
  ∏ i, gate (w i) (p.1.1 i) (p.1.2 i) (p.2 i) (b i)

def K4 (w : Bits k) (v : Bits (4*k) → ℂ) (p : Triple k) :=
  ∑ b, coeff w p b * v (address w p b)

lemma address_phase (w : Bits k) (p : Triple k) (b : Bits k) :
    T (4*k) (address w p b) =
      (∏ i, inputPhase (w i) (p.1.1 i) (p.1.2 i) (b i)) / (4:ℂ)^k := by
  rw [address,blocks_T]
  have hs : (Real.sqrt 2 : ℂ)^2 = 2 := by
    rw [← Complex.ofReal_pow, Real.sq_sqrt (by norm_num)]; norm_num
  have hh : (Real.sqrt 2 : ℂ)^4 = 4 := by rw [show 4=2*2 by decide,pow_mul,hs]; norm_num
  unfold T
  simp only [layout,LinearMap.coe_mk,AddHom.coe_mk,Prod.fst_add,Prod.snd_add,
    Pi.zero_apply,add_zero,Pi.add_apply,← Finset.prod_mul_distrib]
  rw [← show ∏ _i : Fin k, (4:ℂ) = 4^k by simp,← Finset.prod_div_distrib]
  apply prod_congr rfl
  intro i _
  unfold inputPhase ζ
  rw [← hh]
  ring

def gamma4 (w : Bits k) :=
  (∏ i, (1-Complex.I)*ζ^(w i).val) / (4:ℂ)^k / normBell (3*k)

lemma ideal4 (w : Bits k) : K4 w (T (4*k)) = fun x => gamma4 w * CCZ k x := by
  funext p
  have hn : normBell (3*k) ≠ 0 := by
    unfold normBell
    apply inv_ne_zero
    exact Complex.ofReal_ne_zero.mpr (by positivity)
  unfold K4
  simp_rw [address_phase, ← mul_div_assoc]
  rw [← sum_div]
  unfold coeff
  simp_rw [← prod_mul_distrib]
  rw [← Fintype.prod_sum (κ := fun _ => Bit)
    (fun i b => gate (w i) (p.1.1 i) (p.1.2 i) (p.2 i) b *
      inputPhase (w i) (p.1.1 i) (p.1.2 i) b)]
  simp_rw [gate_ideal,prod_mul_distrib]
  simp only [CCZ, dot, Pi.mul_apply, sign_sum, gamma4, prod_mul_distrib]
  field_simp

end Projector
