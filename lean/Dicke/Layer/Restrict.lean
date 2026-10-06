/-
**Coordinate restriction and slice monotonicity for hypergraph ranks**: the
lower-bound direction of the finite layer inequality, and Proposition
`cor:pascal` of the paper in hypergraph form.

For an edge set `E` on `n + 1` coordinates and `a : ZMod 2`,
`edgeRestrict E a` is the set of strings `x` on the first `n` coordinates
with `(x, a) ∈ E`: for `a = 0` the subhypergraph induced on the first `n`
vertices, for `a = 1` the link of the last vertex. Its indicator is the
slice `sliceP 2 (edgeInd (n + 1) E) a` (`sliceP_edgeInd`), so
`χ(edgeRestrict E a) ≤ χ(E)` (`stabRankP_edgeRestrict_le`) by
`stabRankP_sliceP_le` of the public library. Restricting the last `m`
coordinates to a pattern `a : Fin m → ZMod 2` gives `edgeRestrictMany E a`,
the strings `x` with `Fin.append x a ∈ E` (`mem_edgeRestrictMany`), and
`stabRankP_edgeRestrictMany_le`: every subhypergraph obtained by coordinate
restriction has at most the rank of the original.

For the complete hypergraph, the restriction of `layer (n + m) k` to a
pattern of weight `w ≤ k` is `layer n (k - w)` (`edgeRestrictMany_layer`),
which gives `χ(D(n, k - w)) ≤ χ(D(n + m, k))`
(`stabRankP_dickeVec_le_of_restrict`); the one-coordinate cases are
`cor:pascal`, already in `Dicke.DickeShared` as `stabRankP_dickeVec_ge_max`.
-/
import Dicke.Layer.Hypergraph

namespace StabRank

open Stabilizer

/-! ### One coordinate -/

/-- The strings `x` on the first `n` coordinates with `(x, a) ∈ E`. -/
def edgeRestrict {n : ℕ} (E : Finset (Fin (n + 1) → ZMod 2)) (a : ZMod 2) :
    Finset (Fin n → ZMod 2) :=
  Finset.univ.filter fun x => (Fin.snoc x a : Fin (n + 1) → ZMod 2) ∈ E

theorem mem_edgeRestrict {n : ℕ} (E : Finset (Fin (n + 1) → ZMod 2)) (a : ZMod 2)
    (x : Fin n → ZMod 2) :
    x ∈ edgeRestrict E a ↔ (Fin.snoc x a : Fin (n + 1) → ZMod 2) ∈ E := by
  simp [edgeRestrict]

/-- The slice of an edge indicator is the indicator of the restriction. -/
theorem sliceP_edgeInd {n : ℕ} (E : Finset (Fin (n + 1) → ZMod 2)) (a : ZMod 2) :
    sliceP 2 (edgeInd (n + 1) E) a = edgeInd n (edgeRestrict E a) := by
  funext idx
  simp [sliceP, edgeInd, edgeRestrict]

/-- **Slice monotonicity for hypergraphs**: a coordinate restriction does not
    increase the rank. -/
theorem stabRankP_edgeRestrict_le {n : ℕ} (E : Finset (Fin (n + 1) → ZMod 2)) (a : ZMod 2) :
    stabRankP 2 (edgeInd n (edgeRestrict E a)) ≤ stabRankP 2 (edgeInd (n + 1) E) := by
  rw [← sliceP_edgeInd]
  exact stabRankP_sliceP_le _ _

theorem edgeRestrict_layer_zero (n k : ℕ) : edgeRestrict (layer (n + 1) k) 0 = layer n k := by
  ext x
  simp [edgeRestrict, layer, hammingWeight_snoc]

theorem edgeRestrict_layer_one_succ (n k : ℕ) :
    edgeRestrict (layer (n + 1) (k + 1)) 1 = layer n k := by
  ext x
  have h1 : (1 : ZMod 2).val = 1 := rfl
  simp [edgeRestrict, layer, hammingWeight_snoc, h1]

theorem edgeRestrict_layer_one_zero (n : ℕ) : edgeRestrict (layer (n + 1) 0) 1 = ∅ := by
  ext x
  have h1 : (1 : ZMod 2).val = 1 := rfl
  simp [edgeRestrict, layer, hammingWeight_snoc, h1]

/-! ### Several coordinates -/

/-- Restriction of the last `m` coordinates to the pattern `a`. -/
def edgeRestrictMany {n : ℕ} :
    {m : ℕ} → Finset (Fin (n + m) → ZMod 2) → (Fin m → ZMod 2) → Finset (Fin n → ZMod 2)
  | 0, E, _ => E
  | m + 1, E, a => edgeRestrictMany (edgeRestrict E (a (Fin.last m))) (Fin.init a)

theorem edgeRestrictMany_zero {n : ℕ} (E : Finset (Fin (n + 0) → ZMod 2)) (a : Fin 0 → ZMod 2) :
    edgeRestrictMany E a = E := rfl

theorem edgeRestrictMany_succ {n m : ℕ} (E : Finset (Fin (n + (m + 1)) → ZMod 2))
    (a : Fin (m + 1) → ZMod 2) :
    edgeRestrictMany E a = edgeRestrictMany (edgeRestrict E (a (Fin.last m))) (Fin.init a) := rfl

theorem mem_edgeRestrictMany {n : ℕ} :
    ∀ {m : ℕ} (E : Finset (Fin (n + m) → ZMod 2)) (a : Fin m → ZMod 2) (x : Fin n → ZMod 2),
      x ∈ edgeRestrictMany E a ↔ Fin.append x a ∈ E
  | 0, E, a, x => by
    rw [edgeRestrictMany_zero, Subsingleton.elim a Fin.elim0, Fin.append_elim0]
    exact Iff.rfl
  | m + 1, E, a, x => by
    rw [edgeRestrictMany_succ, mem_edgeRestrictMany, mem_edgeRestrict]
    conv_rhs => rw [← Fin.snoc_init_self a]
    rw [Fin.append_snoc]

/-- **Slice monotonicity, several coordinates**: every subhypergraph obtained
    by restricting coordinates has at most the rank of the original. -/
theorem stabRankP_edgeRestrictMany_le {n : ℕ} :
    ∀ {m : ℕ} (E : Finset (Fin (n + m) → ZMod 2)) (a : Fin m → ZMod 2),
      stabRankP 2 (edgeInd n (edgeRestrictMany E a)) ≤ stabRankP 2 (edgeInd (n + m) E)
  | 0, _, _ => le_rfl
  | m + 1, E, a => by
    rw [edgeRestrictMany_succ]
    exact le_trans
      (stabRankP_edgeRestrictMany_le (edgeRestrict E (a (Fin.last m))) (Fin.init a))
      (stabRankP_edgeRestrict_le (n := n + m) E _)

/-! ### The complete hypergraph -/

theorem hammingWeight_eq_init_add {m : ℕ} (a : Fin (m + 1) → ZMod 2) :
    hammingWeight a = hammingWeight (Fin.init a) + (a (Fin.last m)).val := by
  conv_lhs => rw [← Fin.snoc_init_self a]
  exact hammingWeight_snoc _ _

theorem hammingWeight_fin_zero (a : Fin 0 → ZMod 2) : hammingWeight a = 0 := by
  simp [hammingWeight]

/-- Restricting the weight-`k` layer to a pattern of weight `w ≤ k` leaves the
    weight-`(k - w)` layer. -/
theorem edgeRestrictMany_layer {n : ℕ} :
    ∀ {m : ℕ} (k : ℕ) (a : Fin m → ZMod 2), hammingWeight a ≤ k →
      edgeRestrictMany (layer (n + m) k) a = layer n (k - hammingWeight a)
  | 0, k, a, _ => by
    rw [edgeRestrictMany_zero, hammingWeight_fin_zero, Nat.sub_zero]
    rfl
  | m + 1, k, a, h => by
    rw [edgeRestrictMany_succ, hammingWeight_eq_init_add] at *
    rcases zmod2_cases (a (Fin.last m)) with h0 | h1
    · rw [h0, ZMod.val_zero, add_zero] at h ⊢
      change edgeRestrictMany (edgeRestrict (layer (n + m + 1) k) 0) (Fin.init a) = _
      rw [edgeRestrict_layer_zero (n + m) k, edgeRestrictMany_layer k (Fin.init a) h]
    · have hv : (1 : ZMod 2).val = 1 := rfl
      rw [h1, hv] at h ⊢
      obtain ⟨k', rfl⟩ : ∃ k', k = k' + 1 := ⟨k - 1, by omega⟩
      change edgeRestrictMany (edgeRestrict (layer (n + m + 1) (k' + 1)) 1) (Fin.init a) = _
      rw [edgeRestrict_layer_one_succ (n + m) k', edgeRestrictMany_layer k' (Fin.init a) (by omega)]
      congr 1
      omega

/-- **Restriction monotonicity for Dicke vectors**: for a pattern `a` on `m`
    coordinates of weight `w ≤ k`, `χ(D(n, k - w)) ≤ χ(D(n + m, k))`. -/
theorem stabRankP_dickeVec_le_of_restrict (n m k : ℕ) (a : Fin m → ZMod 2)
    (h : hammingWeight a ≤ k) :
    stabRankP 2 (dickeVec n (k - hammingWeight a)) ≤ stabRankP 2 (dickeVec (n + m) k) := by
  rw [dickeVec_eq_edgeInd, dickeVec_eq_edgeInd, ← edgeRestrictMany_layer k a h]
  exact stabRankP_edgeRestrictMany_le _ _

end StabRank
