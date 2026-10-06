/-
**The product of hypergraphs** (the finite part of the product inequality
`c*_{k1 + k2} ≤ c*_{k1} c*_{k2}` of Theorem `thm:layerconst` of the paper).

For edge sets `E1` on `n` coordinates and `E2` on `m` coordinates, the join
`edgeJoin E1 E2` on `n + m` coordinates has the edges `Fin.append x y` with
`x ∈ E1` and `y ∈ E2`: the unions `F1 ∪ F2` of an edge of each hypergraph,
on disjoint vertex sets. Its indicator is the tensor product of the two
indicators (`edgeInd_edgeJoin`), so `χ(E1 * E2) ≤ χ(E1) χ(E2)` by the
product bound `stabRankP_tensor_le` of the public library
(`stabRankP_edgeJoin_le`), and `|E(E1 * E2)| = |E1| |E2|` (`edgeJoin_card`).
The join of a `k1`-uniform and a `k2`-uniform hypergraph is
`(k1 + k2)`-uniform (`edgeJoin_layer_subset`). The passage from this
inequality to the layer constants is the limit of `thm:layerconst`, which
stays prose.
-/
import Dicke.Layer.Hypergraph

namespace StabRank

open Stabilizer

/-- The join of two edge sets on disjoint coordinate blocks. -/
def edgeJoin {n m : ℕ} (E1 : Finset (Fin n → ZMod 2)) (E2 : Finset (Fin m → ZMod 2)) :
    Finset (Fin (n + m) → ZMod 2) :=
  (E1 ×ˢ E2).image fun q => Fin.append q.1 q.2

theorem splitLP_append {n m : ℕ} (x : Fin n → ZMod 2) (y : Fin m → ZMod 2) :
    splitLP (Fin.append x y) = x := by
  funext i
  simp [splitLP, Fin.append_left]

theorem splitRP_append {n m : ℕ} (x : Fin n → ZMod 2) (y : Fin m → ZMod 2) :
    splitRP (Fin.append x y) = y := by
  funext j
  simp [splitRP, Fin.append_right]

theorem mem_edgeJoin {n m : ℕ} (E1 : Finset (Fin n → ZMod 2)) (E2 : Finset (Fin m → ZMod 2))
    (z : Fin (n + m) → ZMod 2) :
    z ∈ edgeJoin E1 E2 ↔ splitLP z ∈ E1 ∧ splitRP z ∈ E2 := by
  simp only [edgeJoin, Finset.mem_image, Finset.mem_product, Prod.exists]
  constructor
  · rintro ⟨x, y, ⟨hx, hy⟩, rfl⟩
    rw [splitLP_append, splitRP_append]
    exact ⟨hx, hy⟩
  · rintro ⟨h1, h2⟩
    exact ⟨splitLP z, splitRP z, ⟨h1, h2⟩, append_splitLP_splitRP z⟩

/-- `|E(E1 * E2)| = |E1| |E2|`. -/
theorem edgeJoin_card {n m : ℕ} (E1 : Finset (Fin n → ZMod 2)) (E2 : Finset (Fin m → ZMod 2)) :
    (edgeJoin E1 E2).card = E1.card * E2.card := by
  rw [edgeJoin, Finset.card_image_of_injective _ ?_, Finset.card_product]
  intro q q' h
  obtain ⟨h1, h2⟩ := appendP_eq_append_iff.mp h
  exact Prod.ext h1 h2

/-- The indicator of the join is the tensor product of the indicators. -/
theorem edgeInd_edgeJoin {n m : ℕ} (E1 : Finset (Fin n → ZMod 2)) (E2 : Finset (Fin m → ZMod 2)) :
    edgeInd (n + m) (edgeJoin E1 E2) = tensorP 2 (edgeInd n E1) (edgeInd m E2) := by
  funext idx
  simp only [edgeInd, tensorP, Equiv.apply_symm_apply, mem_edgeJoin]
  by_cases h1 : splitLP (digitsP 2 (n + m) idx) ∈ E1 <;>
    by_cases h2 : splitRP (digitsP 2 (n + m) idx) ∈ E2 <;> simp [h1, h2]

/-- **The product inequality**: `χ(E1 * E2) ≤ χ(E1) χ(E2)`. -/
theorem stabRankP_edgeJoin_le {n m : ℕ} (E1 : Finset (Fin n → ZMod 2))
    (E2 : Finset (Fin m → ZMod 2)) :
    stabRankP 2 (edgeInd (n + m) (edgeJoin E1 E2))
      ≤ stabRankP 2 (edgeInd n E1) * stabRankP 2 (edgeInd m E2) := by
  rw [edgeInd_edgeJoin]
  exact stabRankP_tensor_le _ _

/-- The join of a `k1`-uniform and a `k2`-uniform hypergraph is
    `(k1 + k2)`-uniform. -/
theorem edgeJoin_layer_subset (n m k1 k2 : ℕ) :
    edgeJoin (layer n k1) (layer m k2) ⊆ layer (n + m) (k1 + k2) := by
  intro z hz
  rw [mem_edgeJoin, mem_layer, mem_layer] at hz
  rw [mem_layer, hammingWeight_split, hz.1, hz.2]

end StabRank
