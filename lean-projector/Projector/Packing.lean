import Mathlib
/-! The finite polynomial computation for Section 4.  The byte 27
is the remainder of X^8 modulo X^8+X^4+X^3+X+1. -/
namespace Projector.Byte

def step (x : Nat) : Nat := ((2*x) % 256) ^^^ (if 128 ≤ x then 27 else 0)

def mulAux (x y : Nat) : Nat → Nat
  | 0 => 0
  | n+1 => (if y % 2 = 1 then x else 0) ^^^ mulAux (step x) (y/2) n

def mul (x y : Nat) := mulAux x y 8

def e : Fin 4 → Nat := ![1,12,120,122]

set_option maxHeartbeats 4000000 in
set_option maxRecDepth 8192 in
theorem triple : ∀ i j k : Fin 4,
    mul (mul (e i) (e j)) (e k) % 2 = if i = j ∧ j = k then 1 else 0 := by
  decide +kernel

/-- Extending the diagonal identity on basis elements by trilinearity. -/
theorem pack {R : Type} [CommSemiring R] (T : Fin 4 → Fin 4 → Fin 4 → R)
    (ht : ∀ i j k, T i j k = if i = j ∧ j = k then 1 else 0)
    (x y z : Fin 4 → R) :
    (∑ i, ∑ j, ∑ k, x i * y j * z k * T i j k) = ∑ i, x i * y i * z i := by
  simp [ht, ite_and, mul_ite, Finset.sum_ite_irrel]

/-- Three products in a quadratic extension, before linear reduction. -/
theorem quadratic_step {R : Type} [CommRing R] (x y a b X : R) :
    (x+y*X)*(a+b*X) = x*a + ((x+y)*(a+b)-x*a-y*b)*X + y*b*X^2 := by ring

end Projector.Byte
