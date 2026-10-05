/-
Garbage erasure (the lemma of the transfer note): for
`Φ = Σ_x ψ(x) |o(x)⟩ ⊗ |g(x)⟩`, with `g(x)` the value of one wire and `o(x)`
the other wires, both arbitrary functions of `x`,

  `(1 ⊗ (1 + X)) Φ = (Σ_x ψ(x) |o(x)⟩) ⊗ (|0⟩ + |1⟩)`,

so a postselected `X` measurement erases the garbage wire for every input,
and no uncomputation is needed. The general form is
`xProjLast_eq_snocQubit` of `WireOps.lean`: `(1 + X_last) v = plusSlice v ⊗
(|0⟩ + |1⟩)`; here `plusSlice` of the basis vector `|o(x), g(x)⟩` is `|o(x)⟩`
(`plusSlice_single`) and linearity does the rest. `garbage_erasure` is the
unnormalized statement, `garbage_erasure_half` the one with `(1 + X) / 2`
and `(|0⟩ + |1⟩) / 2`, and `garbage_erasure_rank` the consequence
`χ(Σ_x ψ(x) |o(x)⟩) ≤ χ(Φ)`.
-/
import Dicke.WireOps

namespace StabRank

open Stabilizer

/-- The computational basis vector at a digit string. -/
noncomputable def basisVec {n : ℕ} (x : Fin n → ZMod 2) : Fin (2 ^ n) → ℂ :=
  Pi.single ((digitsP 2 n).symm x) 1

theorem basisVec_apply {n : ℕ} (x y : Fin n → ZMod 2) :
    basisVec x ((digitsP 2 n).symm y) = if y = x then 1 else 0 := by
  simp only [basisVec, Pi.single_apply, Equiv.symm_apply_eq, Equiv.apply_symm_apply]

/-- `plusSlice |o, g⟩ = |o⟩` for either value of `g`. -/
theorem plusSlice_single {n : ℕ} (o : Fin n → ZMod 2) (g : ZMod 2) :
    plusSlice (basisVec (Fin.snoc o g : Fin (n + 1) → ZMod 2)) = basisVec o := by
  funext idx
  obtain ⟨y, rfl⟩ := (digitsP 2 n).symm.surjective idx
  rw [plusSlice_apply, basisVec_apply, basisVec_apply, basisVec_apply]
  simp only [Fin.snoc_inj]
  rcases zmod2_cases g with rfl | rfl <;> by_cases hy : y = o <;>
    simp [hy, zmod2_one_ne_zero.symm]

/-- The garbage state `Σ_x ψ(x) |o(x)⟩ ⊗ |g(x)⟩`. -/
noncomputable def garbageVec {ι : Type*} (s : Finset ι) {n : ℕ} (ψ : ι → ℂ)
    (o : ι → (Fin n → ZMod 2)) (g : ι → ZMod 2) : Fin (2 ^ (n + 1)) → ℂ :=
  ∑ x ∈ s, ψ x • basisVec (Fin.snoc (o x) (g x) : Fin (n + 1) → ZMod 2)

/-- The erased state `Σ_x ψ(x) |o(x)⟩`. -/
noncomputable def erasedVec {ι : Type*} (s : Finset ι) {n : ℕ} (ψ : ι → ℂ)
    (o : ι → (Fin n → ZMod 2)) : Fin (2 ^ n) → ℂ :=
  ∑ x ∈ s, ψ x • basisVec (o x)

theorem plusSlice_garbageVec {ι : Type*} (s : Finset ι) {n : ℕ} (ψ : ι → ℂ)
    (o : ι → (Fin n → ZMod 2)) (g : ι → ZMod 2) :
    plusSlice (garbageVec s ψ o g) = erasedVec s ψ o := by
  unfold garbageVec erasedVec
  rw [← plusSliceLin_apply, map_sum]
  refine Finset.sum_congr rfl fun x _ => ?_
  rw [map_smul, plusSliceLin_apply, plusSlice_single]

/-- **Garbage erasure (unnormalized)**:
    `(1 + X_last) (Σ_x ψ(x) |o(x), g(x)⟩) = (Σ_x ψ(x) |o(x)⟩) ⊗ (|0⟩ + |1⟩)`. -/
theorem garbage_erasure {ι : Type*} (s : Finset ι) {n : ℕ} (ψ : ι → ℂ)
    (o : ι → (Fin n → ZMod 2)) (g : ι → ZMod 2) :
    xProjLast (garbageVec s ψ o g) = snocQubit 2 (fun _ => (1 : ℂ)) (erasedVec s ψ o) := by
  rw [xProjLast_eq_snocQubit, plusSlice_garbageVec]

/-- **Garbage erasure**, with the projector `(1 + X) / 2` and the state
    `(|0⟩ + |1⟩) / 2`. -/
theorem garbage_erasure_half {ι : Type*} (s : Finset ι) {n : ℕ} (ψ : ι → ℂ)
    (o : ι → (Fin n → ZMod 2)) (g : ι → ZMod 2) :
    (1 / 2 : ℂ) • xProjLast (garbageVec s ψ o g)
      = snocQubit 2 (fun _ => (1 / 2 : ℂ)) (erasedVec s ψ o) := by
  rw [garbage_erasure]
  funext idx
  simp [StabRank.snocQubit]
  ring

/-- **Erasing a garbage wire does not increase the rank.** -/
theorem garbage_erasure_rank {ι : Type*} (s : Finset ι) {n : ℕ} (ψ : ι → ℂ)
    (o : ι → (Fin n → ZMod 2)) (g : ι → ZMod 2) :
    stabRankP 2 (erasedVec s ψ o) ≤ stabRankP 2 (garbageVec s ψ o g) := by
  rw [← plusSlice_garbageVec]
  exact stabRankP_plusSlice_le _

end StabRank
