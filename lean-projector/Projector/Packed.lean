import Projector.Pointwise
import Projector.Packing
noncomputable section
namespace Projector
open Finset
variable {r s : ℕ} {K : Type} [Field K] [Algebra Bit K] {outBit : K →ₗ[Bit] Bit}

structure Diagonal (outBit : K →ₗ[Bit] Bit) where
  e : Fin 4 → K
  valid : ∀ i j k, outBit (e i*e j*e k) = if i = j ∧ j = k then 1 else 0

def packFour (D : Diagonal outBit) : Bits 4 →ₗ[Bit] K where
  toFun x := ∑ i, x i • D.e i
  map_add' := by intros; simp [add_smul,sum_add_distrib]
  map_smul' := by intros; simp [smul_sum,mul_smul]

lemma packed_four (D : Diagonal outBit) (x y z : Bits 4) :
    outBit (packFour D x*packFour D y*packFour D z) = ∑ i, x i*y i*z i := by
  let T := fun i j k => outBit (D.e i*D.e j*D.e k)
  rw [show (∑ i, x i*y i*z i) = ∑ i, z i*y i*x i by
    apply sum_congr rfl; intros; ring, ← Byte.pack T D.valid z y x]
  simp only [packFour,LinearMap.coe_mk,AddHom.coe_mk,sum_mul,mul_sum,map_sum]
  apply sum_congr rfl
  intro i _
  apply sum_congr rfl
  intro j _
  apply sum_congr rfl
  intro k _
  simp only [T, smul_mul_assoc,mul_smul_comm,map_smul,smul_eq_mul,mul_assoc]
  rw [show D.e k * (D.e j * D.e i) = D.e i * (D.e j * D.e k) by ring]

def padded (r : ℕ) (j : Fin s) : Bits r →ₗ[Bit] Bits 4 where
  toFun x i := if h : (finProdFinEquiv (j,i)).val < r then x ⟨_,h⟩ else 0
  map_add' := by intros; funext i; dsimp; split <;> simp
  map_smul' := by intros; funext i; dsimp; split <;> simp

def packBits (D : Diagonal outBit) (r s : ℕ) : Bits r →ₗ[Bit] (Fin s → K) :=
  LinearMap.pi (fun j => (packFour D).comp (padded r j))

lemma packed_all (D : Diagonal outBit) (hr : r ≤ s*4) (x : Triple r) :
    outBit (∑ j : Fin s, packBits D r s x.1.1 j * packBits D r s x.1.2 j *
      packBits D r s x.2 j) = cubic x := by
  let f := fun l : Fin (s*4) => if h : l.val < r then
    x.2 ⟨_,h⟩ * (x.1.1 ⟨_,h⟩ * x.1.2 ⟨_,h⟩) else 0
  have he : ∑ l, f l = cubic x := by
    symm
    unfold cubic dot
    apply Fintype.sum_of_injective (fun i : Fin r => Fin.castLE hr i)
      (Fin.castLE_injective hr)
    · intro l hl
      have hh : ¬ l.val < r := fun h => hl ⟨⟨l.val,h⟩,rfl⟩
      simp [f,hh]
    · intro i
      simp [f]
  rw [← he, ← Equiv.sum_comp (finProdFinEquiv (m:=s) (n:=4)) f,Fintype.sum_prod_type,map_sum]
  apply sum_congr rfl
  intro j _
  change outBit (packFour D _ * packFour D _ * packFour D _) = _
  rw [packed_four]
  apply sum_congr rfl
  intro i _
  simp only [padded,LinearMap.coe_mk,AddHom.coe_mk,f]
  split <;> ring

end Projector
