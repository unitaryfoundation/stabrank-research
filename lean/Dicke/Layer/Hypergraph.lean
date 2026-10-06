/-
**Hypergraph ranks and the tiling inequality** (the finite part of Theorem
`thm:layerconst` of the paper, Section 4).

A `k`-uniform hypergraph on the vertex set `Fin v` is identified with its
edge set `E`, a finite set of strings in `Fin v → ZMod 2` (an edge `F` is its
indicator string `e_F`); nothing below needs uniformity. Its rank is the
stabilizer rank of the unnormalized indicator of `E`,

  `χ(H) = stabRankP 2 (edgeInd v E)`,

and the complete hypergraph `K^{(k)}_n` has edge set `layer n k`, the
weight-`k` strings, with indicator `dickeVec n k` (`dickeVec_eq_edgeInd`).

A copy of `H` inside the strings on `n` coordinates is the image of `E` under
a coordinate injection `φ : Fin v → Fin n`, read on strings as `extLin φ`
(`x ↦ Σ_j x_j e_{φ j}`). The main results:

* `stabRankP_edgeInd_image_le`: a copy has rank at most `χ(H)`, because the
  padding map `padVec φ` is linear and sends stabilizer states to stabilizer
  states (`IsStabP.padVec`: the flat `x0 + W^T y` goes to
  `extLin φ x0 + (extLin φ ∘ W)^T y` with the same phase data);
* `stabRankP_edgeInd_biUnion_le`: the rank of a disjoint union of edge sets
  is at most the sum of the ranks (subadditivity, `stabRankP_add_le`);
* `stabRankP_edgeInd_le_card`: the rank of an edge set is at most its size
  (one point mass per edge);
* **`dicke_tiling_le`**: if `layer n k` is the disjoint union of `b` copies
  of `H`, then `χ(D(n, k)) ≤ b χ(H)`; and **`dicke_packing_le`**: if `layer n k`
  is the disjoint union of `b` copies of `H` and a leftover set `R`, then
  `χ(D(n, k)) ≤ b χ(H) + |R|`, the finite inequality behind the limit
  `c*_k ≤ χ(H)/|E(H)|` (the packing theorem that supplies the copies is not
  formalized; the limit stays prose).

The lower-bound direction by coordinate restriction is `Dicke.Layer.Restrict`.
-/
import Dicke.W.Pairing

namespace StabRank

open Stabilizer

/-! ### Edge indicators -/

/-- The unnormalized indicator of a set of strings, read on the
    computational basis through `digitsP 2 n`. -/
noncomputable def edgeInd (n : ℕ) (E : Finset (Fin n → ZMod 2)) : Fin (2 ^ n) → ℂ :=
  fun idx => if digitsP 2 n idx ∈ E then 1 else 0

theorem edgeInd_apply_symm (n : ℕ) (E : Finset (Fin n → ZMod 2)) (x : Fin n → ZMod 2) :
    edgeInd n E ((digitsP 2 n).symm x) = if x ∈ E then 1 else 0 := by
  simp [edgeInd]

/-- The weight-`k` layer of `Fin n → ZMod 2`: the edge set of `K^{(k)}_n`. -/
def layer (n k : ℕ) : Finset (Fin n → ZMod 2) :=
  Finset.univ.filter fun x => hammingWeight x = k

theorem mem_layer {n k : ℕ} (x : Fin n → ZMod 2) : x ∈ layer n k ↔ hammingWeight x = k := by
  simp [layer]

/-- `D(n, k)` is the edge indicator of the complete `k`-uniform hypergraph. -/
theorem dickeVec_eq_edgeInd (n k : ℕ) : dickeVec n k = edgeInd n (layer n k) := by
  funext idx
  simp [dickeVec, edgeInd, layer]

/-- The weight-`k` layer has `C(n, k)` strings: `x ↦ {i : x_i = 1}` is a
    bijection onto the `k`-subsets of `Fin n`. -/
theorem layer_card (n k : ℕ) : (layer n k).card = n.choose k := by
  classical
  have h := Finset.card_powersetCard k (Finset.univ : Finset (Fin n))
  rw [Finset.card_univ, Fintype.card_fin] at h
  rw [← h]
  refine Finset.card_bij (fun x _ => Finset.univ.filter fun i => x i = 1) ?_ ?_ ?_
  · intro x hx
    rw [mem_layer, hammingWeight_eq_card] at hx
    exact Finset.mem_powersetCard.mpr ⟨Finset.subset_univ _, hx⟩
  · intro x _ y _ hxy
    funext i
    have := Finset.ext_iff.mp hxy i
    simp only [Finset.mem_filter, Finset.mem_univ, true_and] at this
    rcases zmod2_cases (x i) with hx | hx <;> rcases zmod2_cases (y i) with hy | hy
    · rw [hx, hy]
    · rw [hx] at this ⊢
      exact absurd (this.mpr hy) zero_ne_one
    · rw [hy] at this ⊢
      exact absurd (this.mp hx) zero_ne_one
    · rw [hx, hy]
  · intro s hs
    obtain ⟨-, hs⟩ := Finset.mem_powersetCard.mp hs
    refine ⟨fun i => if i ∈ s then 1 else 0, ?_, ?_⟩
    · rw [mem_layer, hammingWeight_eq_card, ← hs]
      congr 1
      ext i
      simp only [Finset.mem_filter, Finset.mem_univ, true_and]
      split_ifs with h
      · simp [h]
      · simp [h]
    · ext i
      simp only [Finset.mem_filter, Finset.mem_univ, true_and]
      split_ifs with h
      · simp [h]
      · simp [h]

/-! ### Subadditivity over a finite sum, and one point mass per edge -/

theorem stabRankP_sum_le {n : ℕ} {ι : Type*} (s : Finset ι) (f : ι → Fin (2 ^ n) → ℂ) :
    stabRankP 2 (∑ i ∈ s, f i) ≤ ∑ i ∈ s, stabRankP 2 (f i) :=
  Finset.le_sum_of_subadditive (stabRankP 2) (le_of_eq stabRankP_zero') stabRankP_add_le s f

/-- The indicator of a disjoint union of edge sets is the sum of the
    indicators. -/
theorem edgeInd_biUnion {n : ℕ} {ι : Type*} (s : Finset ι) (parts : ι → Finset (Fin n → ZMod 2))
    (hdisj : ∀ i ∈ s, ∀ j ∈ s, i ≠ j → Disjoint (parts i) (parts j)) :
    edgeInd n (s.biUnion parts) = ∑ i ∈ s, edgeInd n (parts i) := by
  funext idx
  rw [Finset.sum_apply]
  simp only [edgeInd]
  by_cases h : digitsP 2 n idx ∈ s.biUnion parts
  · rw [if_pos h]
    obtain ⟨i, hi, hx⟩ := Finset.mem_biUnion.mp h
    rw [Finset.sum_eq_single i]
    · rw [if_pos hx]
    · intro j hj hji
      rw [if_neg]
      intro hxj
      exact Finset.disjoint_left.mp (hdisj j hj i hi hji) hxj hx
    · intro hi'
      exact absurd hi hi'
  · rw [if_neg h]
    symm
    refine Finset.sum_eq_zero fun i hi => ?_
    rw [if_neg]
    intro hx
    exact h (Finset.mem_biUnion.mpr ⟨i, hi, hx⟩)

/-- The rank of a disjoint union of edge sets is at most the sum of the
    ranks. -/
theorem stabRankP_edgeInd_biUnion_le {n : ℕ} {ι : Type*} (s : Finset ι)
    (parts : ι → Finset (Fin n → ZMod 2))
    (hdisj : ∀ i ∈ s, ∀ j ∈ s, i ≠ j → Disjoint (parts i) (parts j)) :
    stabRankP 2 (edgeInd n (s.biUnion parts)) ≤ ∑ i ∈ s, stabRankP 2 (edgeInd n (parts i)) := by
  rw [edgeInd_biUnion s parts hdisj]
  exact stabRankP_sum_le s _

/-- An edge set is the sum of the point masses at its edges. -/
theorem edgeInd_eq_sum_single (n : ℕ) (E : Finset (Fin n → ZMod 2)) :
    edgeInd n E = ∑ x ∈ E, Pi.single ((digitsP 2 n).symm x) (1 : ℂ) := by
  funext idx
  rw [Finset.sum_apply]
  simp only [edgeInd, Pi.single_apply, Equiv.eq_symm_apply]
  rw [Finset.sum_ite_eq]

/-- **One point mass per edge**: `χ(H) ≤ |E(H)|`. -/
theorem stabRankP_edgeInd_le_card (n : ℕ) (E : Finset (Fin n → ZMod 2)) :
    stabRankP 2 (edgeInd n E) ≤ E.card := by
  rw [edgeInd_eq_sum_single]
  refine le_trans (stabRankP_sum_le E _) ?_
  calc ∑ x ∈ E, stabRankP 2 (Pi.single ((digitsP 2 n).symm x) (1 : ℂ))
      ≤ ∑ _x ∈ E, 1 :=
        Finset.sum_le_sum fun x _ => stabRankP_le_one_of_isStabP (isStabP_single 2 n _)
    _ = E.card := by simp

/-! ### Copies: pushing strings forward along a coordinate injection -/

/-- The pushforward of strings along a map of coordinates `φ : Fin v → Fin n`:
    `(extLin φ x) i = Σ_{j : φ j = i} x j`, so that `e_F ↦ e_{φ(F)}` for an
    injective `φ`. -/
def extLin {v n : ℕ} (φ : Fin v → Fin n) : (Fin v → ZMod 2) →ₗ[ZMod 2] (Fin n → ZMod 2) where
  toFun x := fun i => ∑ j, if φ j = i then x j else 0
  map_add' x y := by
    funext i
    simp only [Pi.add_apply]
    rw [← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun j _ => ?_
    split_ifs <;> simp
  map_smul' c x := by
    funext i
    simp only [Pi.smul_apply, smul_eq_mul, RingHom.id_apply, Finset.mul_sum]
    refine Finset.sum_congr rfl fun j _ => ?_
    split_ifs <;> simp

theorem extLin_apply {v n : ℕ} (φ : Fin v → Fin n) (x : Fin v → ZMod 2) (i : Fin n) :
    extLin φ x i = ∑ j, if φ j = i then x j else 0 := rfl

theorem extLin_apply_of_injective {v n : ℕ} {φ : Fin v → Fin n} (hφ : Function.Injective φ)
    (x : Fin v → ZMod 2) (j : Fin v) : extLin φ x (φ j) = x j := by
  rw [extLin_apply, Finset.sum_eq_single j]
  · simp
  · intro j' _ hj'
    exact if_neg fun h => hj' (hφ h)
  · simp

theorem extLin_injective {v n : ℕ} {φ : Fin v → Fin n} (hφ : Function.Injective φ) :
    Function.Injective (extLin φ) := by
  intro x y h
  funext j
  have := congrFun h (φ j)
  rwa [extLin_apply_of_injective hφ, extLin_apply_of_injective hφ] at this

/-- The pushforward of a flat is the flat of the pushed data. -/
theorem affinePtP_extLin {v n k : ℕ} (φ : Fin v → Fin n) (x0 : Fin v → ZMod 2)
    (W : Fin k → Fin v → ZMod 2) (y : Fin k → ZMod 2) :
    affinePtP (extLin φ x0) (fun j => extLin φ (W j)) y = extLin φ (affinePtP x0 W y) := by
  rw [affinePtP_eq_add_sum, affinePtP_eq_add_sum, map_add, map_sum]
  simp only [map_smul]

/-- Padding a vector on `v` qubits to `n` qubits along `φ`:
    `(padVec φ ψ) idx = Σ_x [digits idx = extLin φ x] ψ x`; for an injective
    `φ` this places `ψ` on the coordinates `φ(Fin v)` and `|0⟩` elsewhere. -/
noncomputable def padVec {v n : ℕ} (φ : Fin v → Fin n) (ψ : Fin (2 ^ v) → ℂ) :
    Fin (2 ^ n) → ℂ :=
  fun idx => ∑ x : Fin v → ZMod 2,
    if digitsP 2 n idx = extLin φ x then ψ ((digitsP 2 v).symm x) else 0

/-- Padding as a linear map. -/
noncomputable def padLin {v n : ℕ} (φ : Fin v → Fin n) :
    (Fin (2 ^ v) → ℂ) →ₗ[ℂ] (Fin (2 ^ n) → ℂ) where
  toFun := padVec φ
  map_add' u w := by
    funext idx
    simp only [padVec, Pi.add_apply]
    rw [← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun x _ => ?_
    split_ifs <;> simp
  map_smul' c u := by
    funext idx
    simp only [padVec, Pi.smul_apply, smul_eq_mul, RingHom.id_apply, Finset.mul_sum]
    refine Finset.sum_congr rfl fun x _ => ?_
    split_ifs <;> simp

theorem padLin_apply {v n : ℕ} (φ : Fin v → Fin n) (ψ : Fin (2 ^ v) → ℂ) :
    padLin φ ψ = padVec φ ψ := rfl

/-- Padding a canonical stabilizer term gives the canonical term of the
    pushed data, pointwise. -/
theorem padVec_stabVecP {v n k : ℕ} {φ : Fin v → Fin n} (c : ℂ) (x0 : Fin v → ZMod 2)
    (W : Fin k → Fin v → ZMod 2) (Q : Fin k → Fin k → ZMod 2) (l : Fin k → ZMod (stabPeriod 2))
    (idx : Fin (2 ^ n)) :
    padVec φ (fun i => c * stabVecP 2 v k x0 W Q l (digitsP 2 v i)) idx
      = c * stabVecP 2 n k (extLin φ x0) (fun j => extLin φ (W j)) Q l (digitsP 2 n idx) := by
  unfold padVec stabVecP
  simp only [Equiv.apply_symm_apply, affinePtP_extLin]
  rw [Finset.mul_sum]
  have h1 : ∀ x : Fin v → ZMod 2,
      (if digitsP 2 n idx = extLin φ x
        then c * ∑ y, (if x = affinePtP x0 W y then zeta 2 ^ quadPhaseP Q l y else 0) else 0)
      = ∑ y, if x = affinePtP x0 W y
          then (if digitsP 2 n idx = extLin φ x then c * zeta 2 ^ quadPhaseP Q l y else 0)
          else 0 := by
    intro x
    split_ifs with hd
    · rw [Finset.mul_sum]
      refine Finset.sum_congr rfl fun y _ => ?_
      split_ifs <;> simp
    · symm
      exact Finset.sum_eq_zero fun y _ => by split_ifs <;> rfl
  rw [Finset.sum_congr rfl fun x _ => h1 x, Finset.sum_comm]
  refine Finset.sum_congr rfl fun y _ => ?_
  rw [Finset.sum_ite_eq', if_pos (Finset.mem_univ _), mul_ite, mul_zero]

/-- **Padding preserves stabilizer states** (for an injective `φ`). -/
theorem IsStabP.padVec {v n : ℕ} {φ : Fin v → Fin n} (hφ : Function.Injective φ)
    {ψ : Fin (2 ^ v) → ℂ} (hψ : IsStabP 2 ψ) : IsStabP 2 (padVec φ ψ) := by
  obtain ⟨c, k, x0, W, Q, l, hc, hinj, rfl⟩ := hψ
  refine ⟨c, k, extLin φ x0, fun j => extLin φ (W j), Q, l, hc, ?_, ?_⟩
  · intro y y' h
    rw [affinePtP_extLin, affinePtP_extLin] at h
    exact hinj (extLin_injective hφ h)
  · funext idx
    exact padVec_stabVecP c x0 W Q l idx

/-- Padding does not increase the rank. -/
theorem stabRankP_padVec_le {v n : ℕ} {φ : Fin v → Fin n} (hφ : Function.Injective φ)
    (ψ : Fin (2 ^ v) → ℂ) : stabRankP 2 (padVec φ ψ) ≤ stabRankP 2 ψ :=
  stabRankP_le_of_map (padLin φ) (fun _ hσ => Or.inr (hσ.padVec hφ)) ψ

/-- The indicator of a copy of `E` is the padding of the indicator of `E`. -/
theorem edgeInd_image_eq_padVec {v n : ℕ} {φ : Fin v → Fin n} (hφ : Function.Injective φ)
    (E : Finset (Fin v → ZMod 2)) :
    edgeInd n (E.image (extLin φ)) = padVec φ (edgeInd v E) := by
  funext idx
  simp only [edgeInd, padVec, Equiv.apply_symm_apply]
  by_cases h : digitsP 2 n idx ∈ E.image (extLin φ)
  · rw [if_pos h]
    obtain ⟨x, hx, hxd⟩ := Finset.mem_image.mp h
    rw [Finset.sum_eq_single x]
    · rw [if_pos hxd.symm, if_pos hx]
    · intro x' _ hx'
      rw [if_neg]
      intro hd
      exact hx' (extLin_injective hφ (hd.symm.trans hxd.symm))
    · simp
  · rw [if_neg h]
    symm
    refine Finset.sum_eq_zero fun x _ => ?_
    split_ifs with hd hx
    · exact absurd (Finset.mem_image.mpr ⟨x, hx, hd.symm⟩) h
    · rfl
    · rfl

/-- **A copy has at most the rank of the original**: for an injective
    `φ : Fin v → Fin n`, `χ(φ(H)) ≤ χ(H)`. -/
theorem stabRankP_edgeInd_image_le {v n : ℕ} {φ : Fin v → Fin n} (hφ : Function.Injective φ)
    (E : Finset (Fin v → ZMod 2)) :
    stabRankP 2 (edgeInd n (E.image (extLin φ))) ≤ stabRankP 2 (edgeInd v E) := by
  rw [edgeInd_image_eq_padVec hφ]
  exact stabRankP_padVec_le hφ _

/-! ### The tiling inequality -/

/-- The indicator of a disjoint union of two edge sets. -/
theorem edgeInd_union_of_disjoint {n : ℕ} (A B : Finset (Fin n → ZMod 2)) (hAB : Disjoint A B) :
    edgeInd n (A ∪ B) = edgeInd n A + edgeInd n B := by
  funext idx
  simp only [Pi.add_apply, edgeInd, Finset.mem_union]
  by_cases hA : digitsP 2 n idx ∈ A
  · have hB : digitsP 2 n idx ∉ B := Finset.disjoint_left.mp hAB hA
    simp [hA, hB]
  · simp [hA]

/-- **The packing inequality.** If the weight-`k` layer of `Fin n` is the
    disjoint union of `b` copies of `H` (images under injections
    `φ j : Fin v → Fin n`) and a leftover set `R`, then
    `χ(D(n, k)) ≤ b χ(H) + |R|`. -/
theorem dicke_packing_le {n k v b : ℕ} (H : Finset (Fin v → ZMod 2))
    (φ : Fin b → Fin v → Fin n) (hφ : ∀ j, Function.Injective (φ j))
    (R : Finset (Fin n → ZMod 2))
    (hdisj : ∀ j j', j ≠ j' → Disjoint (H.image (extLin (φ j))) (H.image (extLin (φ j'))))
    (hR : ∀ j, Disjoint (H.image (extLin (φ j))) R)
    (hcover : layer n k = (Finset.univ.biUnion fun j => H.image (extLin (φ j))) ∪ R) :
    stabRankP 2 (dickeVec n k) ≤ b * stabRankP 2 (edgeInd v H) + R.card := by
  have hdisjU : Disjoint (Finset.univ.biUnion fun j => H.image (extLin (φ j))) R := by
    refine Finset.disjoint_left.mpr fun x hx => ?_
    obtain ⟨j, _, hxj⟩ := Finset.mem_biUnion.mp hx
    exact Finset.disjoint_left.mp (hR j) hxj
  rw [dickeVec_eq_edgeInd, hcover, edgeInd_union_of_disjoint _ _ hdisjU]
  refine le_trans (stabRankP_add_le _ _) (Nat.add_le_add ?_ (stabRankP_edgeInd_le_card n R))
  refine le_trans (stabRankP_edgeInd_biUnion_le _ _ fun j _ j' _ h => hdisj j j' h) ?_
  calc ∑ j, stabRankP 2 (edgeInd n (H.image (extLin (φ j))))
      ≤ ∑ _j : Fin b, stabRankP 2 (edgeInd v H) :=
        Finset.sum_le_sum fun j _ => stabRankP_edgeInd_image_le (hφ j) H
    _ = b * stabRankP 2 (edgeInd v H) := by simp

/-- **The tiling inequality.** If the weight-`k` layer of `Fin n` is the
    disjoint union of `b` copies of `H`, then `χ(D(n, k)) ≤ b χ(H)`. -/
theorem dicke_tiling_le {n k v b : ℕ} (H : Finset (Fin v → ZMod 2))
    (φ : Fin b → Fin v → Fin n) (hφ : ∀ j, Function.Injective (φ j))
    (hdisj : ∀ j j', j ≠ j' → Disjoint (H.image (extLin (φ j))) (H.image (extLin (φ j'))))
    (hcover : layer n k = Finset.univ.biUnion fun j => H.image (extLin (φ j))) :
    stabRankP 2 (dickeVec n k) ≤ b * stabRankP 2 (edgeInd v H) := by
  rw [dickeVec_eq_edgeInd, hcover]
  refine le_trans (stabRankP_edgeInd_biUnion_le _ _ fun j _ j' _ h => hdisj j j' h) ?_
  calc ∑ j, stabRankP 2 (edgeInd n (H.image (extLin (φ j))))
      ≤ ∑ _j : Fin b, stabRankP 2 (edgeInd v H) :=
        Finset.sum_le_sum fun j _ => stabRankP_edgeInd_image_le (hφ j) H
    _ = b * stabRankP 2 (edgeInd v H) := by simp

end StabRank
