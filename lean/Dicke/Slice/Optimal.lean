/-
Item 4 of the slice lemma (`lem:slice` of the paper) and its consequence,
the equivalence `χ(t) = χ(a)` iff some optimal decomposition of the slice
`a` lifts to `t`.

For `t = Σ_{j < r} c_j s_j` with stabilizer terms and `χ(a) = r` for the
slice `a` of `t` at `x_last = 0`: every slice `u_j` of `s_j` is nonzero,
the `u_j` are distinct stabilizer states, every `c_j` is nonzero,
`a = Σ_j c_j u_j` (so `{u_j}` is an optimal decomposition of `a` with the
coefficients of `t`), the other slices satisfy `b = Σ_j c_j v_j` with each
`v_j` zero or `μ_j X^{α_j} Z^{z_j} u_j` (item 2), and `χ(t) = r`
(`slice_item4`). The counting behind the first three claims is one
lemma: if some index `j₀` can be dropped from the span, the rank is at most
`r - 1` (`stabRankP_add_one_le_of_span_erase`), which is applied with
`u_{j₀} = 0`, with `c_{j₀} = 0`, and with `u_{j₀} = u_{j₁}` for `j₁ ≠ j₀`
(`optimal_terms`).

The equivalence (`stabRankP_glueP_eq_iff`): for `χ(a) = r`, the glued
vector `t = |0⟩ ⊗ a + |1⟩ ⊗ b` has `χ(t) = r` iff there are stabilizer
states `u_j`, coefficients `c_j` with `a = Σ_j c_j u_j`, scalars `μ_j` in
`{0} ∪ {μ : μ⁴ = 1}`, and Pauli operators `X^{α_j} Z^{z_j}` with
`b = Σ_j c_j μ_j X^{α_j} Z^{z_j} u_j`. The forward direction is item 4 on a
minimal decomposition of `t` (`exists_fin_decomp`), the converse is the
lift of `Dicke.Slice.Controlled` and the restriction bound of
`Dicke.Slice.Basic`. Both statements hold with the roles of the two slices
exchanged (`slice_item4_exchanged`, `stabRankP_glueP_eq_iff'`), by applying
them to `X_last t`.
-/
import Dicke.Slice.Pauli
import Dicke.Slice.Controlled

namespace StabRank

open Stabilizer

/-! ### Dropping a term from a span -/

/-- The rank is at most the number of nonzero vectors among the images of
    an index set, when the vector lies in their span and each image is zero
    or a stabilizer state. -/
theorem stabRankP_le_card_erase_zero {n : ℕ} {ι : Type*} [DecidableEq ι] (T : Finset ι)
    (u : ι → Fin (2 ^ n) → ℂ) (hu : ∀ j ∈ T, u j = 0 ∨ IsStabP 2 (u j)) {a : Fin (2 ^ n) → ℂ}
    (ha : a ∈ Submodule.span ℂ ((T.image u : Finset (Fin (2 ^ n) → ℂ)) : Set _)) :
    stabRankP 2 a ≤ ((T.image u).erase 0).card := by
  classical
  refine Stabilizer.stabRank_le_of_decomp ?_ ?_
  · intro σ hσ
    rw [Finset.mem_erase, Finset.mem_image] at hσ
    obtain ⟨hne, j, hj, rfl⟩ := hσ
    exact (hu j hj).resolve_left hne
  · have h2 : ((T.image u : Finset (Fin (2 ^ n) → ℂ)) : Set _)
        ⊆ insert (0 : Fin (2 ^ n) → ℂ) (((T.image u).erase 0 : Finset _) : Set _) := by
      intro σ hσ
      by_cases h0 : σ = 0
      · exact Or.inl h0
      · right
        rw [Finset.mem_coe, Finset.mem_erase]
        exact ⟨h0, hσ⟩
    have h3 := Submodule.span_mono h2 ha
    rwa [Submodule.span_insert_zero] at h3

theorem sum_smul_mem_span_image {n : ℕ} {ι : Type*} [DecidableEq ι] (T : Finset ι)
    (c : ι → ℂ) (u : ι → Fin (2 ^ n) → ℂ) :
    (∑ j ∈ T, c j • u j) ∈ Submodule.span ℂ ((T.image u : Finset (Fin (2 ^ n) → ℂ)) : Set _) :=
  Submodule.sum_mem _ fun j hj => Submodule.smul_mem _ _
    (Submodule.subset_span (Finset.mem_coe.mpr (Finset.mem_image_of_mem u hj)))

/-- **Dropping an index.** If `a` lies in the span of the images of all
    indices but `j₀`, then `χ(a) + 1 ≤ r`. -/
theorem stabRankP_add_one_le_of_span_erase {n r : ℕ} (u : Fin r → Fin (2 ^ n) → ℂ)
    (hu : ∀ j, u j = 0 ∨ IsStabP 2 (u j)) (j0 : Fin r) {a : Fin (2 ^ n) → ℂ}
    (ha : a ∈ Submodule.span ℂ
      (((Finset.univ.erase j0).image u : Finset (Fin (2 ^ n) → ℂ)) : Set _)) :
    stabRankP 2 a + 1 ≤ r := by
  classical
  have h1 := stabRankP_le_card_erase_zero (Finset.univ.erase j0) u (fun j _ => hu j) ha
  have h2 : ((Finset.univ.erase j0).image u).card ≤ r - 1 := by
    refine le_trans Finset.card_image_le ?_
    rw [Finset.card_erase_of_mem (Finset.mem_univ j0), Finset.card_univ, Fintype.card_fin]
  have h3 := Finset.card_erase_le (s := (Finset.univ.erase j0).image u) (a := 0)
  have h4 : 1 ≤ r := Fin.pos j0
  omega

/-- **The terms of an optimal decomposition.** If `a = Σ_{j < r} c_j u_j`
    with each `u_j` zero or a stabilizer state and `χ(a) = r`, then every
    `u_j` is nonzero, every `c_j` is nonzero, and the `u_j` are distinct. -/
theorem optimal_terms {n r : ℕ} {a : Fin (2 ^ n) → ℂ} (c : Fin r → ℂ)
    (u : Fin r → Fin (2 ^ n) → ℂ) (hu : ∀ j, u j = 0 ∨ IsStabP 2 (u j))
    (ha : a = ∑ j, c j • u j) (hr : stabRankP 2 a = r) :
    (∀ j, u j ≠ 0) ∧ (∀ j, c j ≠ 0) ∧ Function.Injective u := by
  classical
  have key : ∀ j0 : Fin r, c j0 • u j0 = 0 → False := by
    intro j0 h0
    have hmem : a ∈ Submodule.span ℂ
        (((Finset.univ.erase j0).image u : Finset (Fin (2 ^ n) → ℂ)) : Set _) := by
      rw [ha, ← Finset.sum_erase (f := fun j => c j • u j) Finset.univ h0]
      exact sum_smul_mem_span_image _ c u
    have := stabRankP_add_one_le_of_span_erase u hu j0 hmem
    omega
  refine ⟨fun j hj => key j (by rw [hj, smul_zero]), fun j hj => key j (by rw [hj, zero_smul]),
    fun j0 j1 hj => ?_⟩
  by_contra hne
  have himg : (Finset.univ.image u : Finset (Fin (2 ^ n) → ℂ)) = (Finset.univ.erase j0).image u := by
    apply le_antisymm
    · intro σ hσ
      rw [Finset.mem_image] at hσ ⊢
      obtain ⟨j, _, rfl⟩ := hσ
      by_cases hjj : j = j0
      · exact ⟨j1, Finset.mem_erase.mpr ⟨Ne.symm hne, Finset.mem_univ _⟩, by rw [hjj, hj]⟩
      · exact ⟨j, Finset.mem_erase.mpr ⟨hjj, Finset.mem_univ _⟩, rfl⟩
    · exact Finset.image_subset_image (Finset.erase_subset _ _)
  have hmem : a ∈ Submodule.span ℂ
      (((Finset.univ.erase j0).image u : Finset (Fin (2 ^ n) → ℂ)) : Set _) := by
    rw [← himg, ha]
    exact sum_smul_mem_span_image _ c u
  have := stabRankP_add_one_le_of_span_erase u hu j0 hmem
  omega

/-! ### Item 4 -/

/-- **Item 4 of the slice lemma.** Let `t = Σ_{j < r} c_j s_j` with
    stabilizer states `s_j`, and let the slice `a` of `t` at `x_last = 0`
    have `χ(a) = r`. Then every slice `u_j` of `s_j` at `x_last = 0` is a
    nonzero stabilizer state, the `u_j` are distinct, every `c_j` is nonzero,
    `a = Σ_j c_j u_j` (an optimal decomposition of `a` with the coefficients
    of `t`), the slice `b` at `x_last = 1` is `Σ_j c_j v_j` with every `v_j`
    zero or `μ_j X^{α_j} Z^{z_j} u_j` for a fourth root of unity `μ_j`, and
    `χ(t) = r`. -/
theorem slice_item4 {n r : ℕ} {t : Fin (2 ^ (n + 1)) → ℂ} (c : Fin r → ℂ)
    (s : Fin r → Fin (2 ^ (n + 1)) → ℂ) (hs : ∀ j, IsStabP 2 (s j)) (ht : t = ∑ j, c j • s j)
    (hr : stabRankP 2 (sliceP 2 t 0) = r) :
    (∀ j, sliceP 2 (s j) 0 ≠ 0) ∧ (∀ j, IsStabP 2 (sliceP 2 (s j) 0))
      ∧ Function.Injective (fun j => sliceP 2 (s j) 0) ∧ (∀ j, c j ≠ 0)
      ∧ sliceP 2 t 0 = ∑ j, c j • sliceP 2 (s j) 0
      ∧ sliceP 2 t 1 = ∑ j, c j • sliceP 2 (s j) 1
      ∧ (∀ j, sliceP 2 (s j) 1 = 0 ∨ ∃ (α z : Fin n → ZMod 2) (μ : ℂ), μ ^ 4 = 1 ∧
          sliceP 2 (s j) 1 = μ • pauliVec α z (sliceP 2 (s j) 0))
      ∧ stabRankP 2 t = r := by
  obtain ⟨ha, hb⟩ := slice_decomp c s ht
  obtain ⟨hne, hc, hinj⟩ :=
    optimal_terms c (fun j => sliceP 2 (s j) 0) (fun j => (hs j).slice 0) ha hr
  refine ⟨hne, fun j => ((hs j).slice 0).resolve_left (hne j), hinj, hc, ha, hb,
    fun j => (hs j).sliceP_one_eq_pauli (hne j), ?_⟩
  refine le_antisymm (stabRankP_le_of_terms 2 s c hs ht) ?_
  rw [← hr]
  exact stabRankP_sliceP_le t 0

/-! ### The equivalence -/

/-- A vector of rank `r` is a combination of `r` stabilizer states. -/
theorem exists_fin_decomp {n r : ℕ} {t : Fin (2 ^ n) → ℂ} (hr : stabRankP 2 t = r) :
    ∃ (c : Fin r → ℂ) (s : Fin r → Fin (2 ^ n) → ℂ),
      (∀ j, IsStabP 2 (s j)) ∧ t = ∑ j, c j • s j := by
  classical
  obtain ⟨S, hS, hSstab, hSspan⟩ := Nat.sInf_mem (decompCardsP_nonempty 2 n t)
  have hcard : Fintype.card S = r := by
    rw [Fintype.card_coe, hS]
    exact hr
  obtain ⟨f, hf⟩ := Submodule.mem_span_finset'.mp hSspan
  let e : S ≃ Fin r := Fintype.equivFinOfCardEq hcard
  refine ⟨fun j => f (e.symm j), fun j => (e.symm j : Fin (2 ^ n) → ℂ),
    fun j => hSstab _ (e.symm j).2, ?_⟩
  rw [← hf]
  exact Fintype.sum_equiv e (fun σ : S => f σ • (σ : Fin (2 ^ n) → ℂ))
    (fun j => f (e.symm j) • (e.symm j : Fin (2 ^ n) → ℂ)) fun σ => by simp

/-- **The lifting criterion.** For `χ(a) = r`, the vector
    `t = |0⟩ ⊗ a + |1⟩ ⊗ b` has `χ(t) = r` iff some optimal decomposition
    `a = Σ_{j < r} c_j u_j` into stabilizer states admits scalars
    `μ_j ∈ {0} ∪ {μ : μ⁴ = 1}` and Pauli operators `X^{α_j} Z^{z_j}` with
    `b = Σ_j c_j μ_j X^{α_j} Z^{z_j} u_j`. -/
theorem stabRankP_glueP_eq_iff {n r : ℕ} {a b : Fin (2 ^ n) → ℂ} (hr : stabRankP 2 a = r) :
    stabRankP 2 (glueP a b) = r ↔
      ∃ (c : Fin r → ℂ) (u : Fin r → Fin (2 ^ n) → ℂ) (μ : Fin r → ℂ)
        (α z : Fin r → Fin n → ZMod 2),
        (∀ j, IsStabP 2 (u j)) ∧ a = ∑ j, c j • u j ∧ (∀ j, μ j = 0 ∨ μ j ^ 4 = 1)
          ∧ b = ∑ j, c j • μ j • pauliVec (α j) (z j) (u j) := by
  constructor
  · intro ht
    obtain ⟨c, s, hs, hts⟩ := exists_fin_decomp ht
    obtain ⟨hne, hu, -, -, ha, hb, hv, -⟩ :=
      slice_item4 c s hs hts (by rw [sliceP_glueP_zero]; exact hr)
    have hv' : ∀ j, ∃ (α z : Fin n → ZMod 2) (μ : ℂ), (μ = 0 ∨ μ ^ 4 = 1) ∧
        sliceP 2 (s j) 1 = μ • pauliVec α z (sliceP 2 (s j) 0) := by
      intro j
      rcases hv j with h | ⟨α, z, μ, hμ, h⟩
      · exact ⟨0, 0, 0, Or.inl rfl, by rw [h, zero_smul]⟩
      · exact ⟨α, z, μ, Or.inr hμ, h⟩
    choose α z μ hμ hvj using hv'
    rw [sliceP_glueP_zero] at ha
    rw [sliceP_glueP_one] at hb
    refine ⟨c, fun j => sliceP 2 (s j) 0, μ, α, z, hu, ha, hμ, ?_⟩
    rw [hb]
    exact Finset.sum_congr rfl fun j _ => by rw [hvj j]
  · rintro ⟨c, u, μ, α, z, hu, ha, hμ, hb⟩
    refine le_antisymm ?_ (hr ▸ stabRankP_le_glueP_left a b)
    have ht : glueP a b = ∑ j, c j • glueP (u j) (μ j • pauliVec (α j) (z j) (u j)) := by
      rw [ha, hb, glueP_sum_smul]
    exact stabRankP_le_of_terms 2 _ c (fun j => isStabP_lift (hu j) (α j) (z j) (hμ j)) ht

/-! ### The slices exchanged -/

/-- **Item 4 with the slices exchanged**: the same conclusions when the
    slice at `x_last = 1` has rank `r`. -/
theorem slice_item4_exchanged {n r : ℕ} {t : Fin (2 ^ (n + 1)) → ℂ} (c : Fin r → ℂ)
    (s : Fin r → Fin (2 ^ (n + 1)) → ℂ) (hs : ∀ j, IsStabP 2 (s j)) (ht : t = ∑ j, c j • s j)
    (hr : stabRankP 2 (sliceP 2 t 1) = r) :
    (∀ j, sliceP 2 (s j) 1 ≠ 0) ∧ (∀ j, IsStabP 2 (sliceP 2 (s j) 1))
      ∧ Function.Injective (fun j => sliceP 2 (s j) 1) ∧ (∀ j, c j ≠ 0)
      ∧ sliceP 2 t 1 = ∑ j, c j • sliceP 2 (s j) 1
      ∧ sliceP 2 t 0 = ∑ j, c j • sliceP 2 (s j) 0
      ∧ (∀ j, sliceP 2 (s j) 0 = 0 ∨ ∃ (α z : Fin n → ZMod 2) (μ : ℂ), μ ^ 4 = 1 ∧
          sliceP 2 (s j) 0 = μ • pauliVec α z (sliceP 2 (s j) 1))
      ∧ stabRankP 2 t = r := by
  have hX0 : ∀ v : Fin (2 ^ (n + 1)) → ℂ,
      sliceP 2 (pauliVec (Pi.single (Fin.last n) 1) 0 v) 0 = sliceP 2 v 1 := fun v => by
    rw [sliceP_xLast, zero_add]
  have hX1 : ∀ v : Fin (2 ^ (n + 1)) → ℂ,
      sliceP 2 (pauliVec (Pi.single (Fin.last n) 1) 0 v) 1 = sliceP 2 v 0 := fun v => by
    rw [sliceP_xLast, zmod2_add_self]
  have ht' : pauliVec (Pi.single (Fin.last n) 1) 0 t
      = ∑ j, c j • pauliVec (Pi.single (Fin.last n) 1) 0 (s j) := by
    rw [ht, pauliVec_sum_smul]
  have h := slice_item4 c (fun j => pauliVec (Pi.single (Fin.last n) 1) 0 (s j))
    (fun j => (hs j).pauliVec _ 0) ht' (by rw [hX0]; exact hr)
  simp only [hX0, hX1, stabRankP_pauliVec_eq] at h
  exact h

/-- **The lifting criterion with the slices exchanged.** -/
theorem stabRankP_glueP_eq_iff' {n r : ℕ} {a b : Fin (2 ^ n) → ℂ} (hr : stabRankP 2 b = r) :
    stabRankP 2 (glueP a b) = r ↔
      ∃ (c : Fin r → ℂ) (u : Fin r → Fin (2 ^ n) → ℂ) (μ : Fin r → ℂ)
        (α z : Fin r → Fin n → ZMod 2),
        (∀ j, IsStabP 2 (u j)) ∧ b = ∑ j, c j • u j ∧ (∀ j, μ j = 0 ∨ μ j ^ 4 = 1)
          ∧ a = ∑ j, c j • μ j • pauliVec (α j) (z j) (u j) := by
  rw [stabRankP_glueP_comm]
  exact stabRankP_glueP_eq_iff hr

end StabRank
