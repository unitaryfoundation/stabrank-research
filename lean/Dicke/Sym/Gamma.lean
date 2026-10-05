/-
**`γ(a, b) = χ(W_a ⊗ W_b)` and its additive lower bound** (Theorem
`thm:wproduct`, items 1 and 2, lower bound; cards S0301 and S0317 of the
ledger). `gamma a b` is the stabilizer rank of the tensor product
`tensorP 2 (wVec a) (wVec b)` of the public library, the indicator of the
strings `e_i + f_j` on `a + b` qubits. With the two blocks `L = {0, …, a-1}`
and `R = {a, …, a+b-1}` (`leftBlock`, `rightBlock`), the product lies in the
block class of `Dicke.Sym.Block` (`wBlock_tensorP_wVec`), so
`⌈a/2⌉ + ⌈b/2⌉ - 1 ≤ γ(a, b)` (`gamma_additive_lower`), and the same bound
holds for every `Σ α_{ij} |e_i + f_j⟩` with nonzero coefficients
(`two_block_lower`).
-/
import Dicke.Sym.Block

namespace StabRank

open Stabilizer

/-- `γ(a, b) = χ(W_a ⊗ W_b)`. -/
noncomputable def gamma (a b : ℕ) : ℕ := stabRankP 2 (tensorP 2 (wVec a) (wVec b))

/-! ### The two blocks of `Fin (a + b)` -/

/-- `Fin.castAdd` as an embedding. -/
def castAddEmb' (a b : ℕ) : Fin a ↪ Fin (a + b) :=
  ⟨Fin.castAdd b, (Fin.strictMono_castAdd b).injective⟩

/-- `Fin.natAdd` as an embedding. -/
def natAddEmb' (a b : ℕ) : Fin b ↪ Fin (a + b) :=
  ⟨Fin.natAdd a, Fin.natAdd_injective b a⟩

/-- The first `a` coordinates. -/
def leftBlock (a b : ℕ) : Finset (Fin (a + b)) := Finset.univ.map (castAddEmb' a b)

/-- The last `b` coordinates. -/
def rightBlock (a b : ℕ) : Finset (Fin (a + b)) := Finset.univ.map (natAddEmb' a b)

theorem mem_leftBlock {a b : ℕ} (i : Fin (a + b)) :
    i ∈ leftBlock a b ↔ ∃ i' : Fin a, Fin.castAdd b i' = i := by
  unfold leftBlock
  rw [Finset.mem_map]
  simp [castAddEmb']

theorem mem_rightBlock {a b : ℕ} (i : Fin (a + b)) :
    i ∈ rightBlock a b ↔ ∃ j' : Fin b, Fin.natAdd a j' = i := by
  unfold rightBlock
  rw [Finset.mem_map]
  simp [natAddEmb']

theorem card_leftBlock (a b : ℕ) : (leftBlock a b).card = a := by
  unfold leftBlock
  rw [Finset.card_map, Finset.card_univ, Fintype.card_fin]

theorem card_rightBlock (a b : ℕ) : (rightBlock a b).card = b := by
  unfold rightBlock
  rw [Finset.card_map, Finset.card_univ, Fintype.card_fin]

theorem disjoint_leftBlock_rightBlock (a b : ℕ) : Disjoint (leftBlock a b) (rightBlock a b) := by
  rw [Finset.disjoint_left]
  intro i hL hR
  obtain ⟨i', rfl⟩ := (mem_leftBlock i).mp hL
  obtain ⟨j', hj'⟩ := (mem_rightBlock _).mp hR
  have h := congrArg Fin.val hj'
  rw [Fin.coe_natAdd, Fin.coe_castAdd] at h
  have := i'.isLt
  omega

/-! ### The product lies in the block class -/

theorem tensorP_wVec_apply (a b : ℕ) (x : Fin (a + b) → ZMod 2) :
    tensorP 2 (wVec a) (wVec b) ((digitsP 2 (a + b)).symm x)
      = (if hammingWeight (splitLP x) = 1 then 1 else 0)
          * (if hammingWeight (splitRP x) = 1 then 1 else 0) := by
  unfold tensorP
  rw [Equiv.apply_symm_apply, wVec_apply, wVec_apply]

theorem card_filter_leftBlock (a b : ℕ) (x : Fin (a + b) → ZMod 2) :
    ((leftBlock a b).filter fun i => x i = 1).card = hammingWeight (splitLP x) := by
  rw [hammingWeight_eq_card]
  unfold leftBlock
  rw [Finset.filter_map, Finset.card_map]
  congr 1 <;> (try (ext i'; simp [castAddEmb', splitLP]))

theorem card_filter_rightBlock (a b : ℕ) (x : Fin (a + b) → ZMod 2) :
    ((rightBlock a b).filter fun i => x i = 1).card = hammingWeight (splitRP x) := by
  rw [hammingWeight_eq_card]
  unfold rightBlock
  rw [Finset.filter_map, Finset.card_map]
  congr 1 <;> (try (ext j'; simp [natAddEmb', splitRP]))

/-- Every coordinate lies in one of the two blocks. -/
theorem mem_leftBlock_or_rightBlock {a b : ℕ} (i : Fin (a + b)) :
    i ∈ leftBlock a b ∨ i ∈ rightBlock a b := by
  refine Fin.addCases (fun i' => ?_) (fun j' => ?_) i
  · exact Or.inl ((mem_leftBlock _).mpr ⟨i', rfl⟩)
  · exact Or.inr ((mem_rightBlock _).mpr ⟨j', rfl⟩)

theorem isTransversal_pair_iff (a b : ℕ) (x : Fin (a + b) → ZMod 2) :
    IsTransversal ![leftBlock a b, rightBlock a b] x
      ↔ hammingWeight (splitLP x) = 1 ∧ hammingWeight (splitRP x) = 1 := by
  unfold IsTransversal
  rw [Fin.forall_fin_two]
  simp only [Matrix.cons_val_zero, Matrix.cons_val_one, card_filter_leftBlock,
    card_filter_rightBlock]
  have hout : ∀ i : Fin (a + b), (∀ j, i ∉ ![leftBlock a b, rightBlock a b] j) → x i = 0 := by
    intro i hi
    exfalso
    rcases mem_leftBlock_or_rightBlock i with h | h
    · exact hi 0 (by simpa only [Matrix.cons_val_zero] using h)
    · exact hi 1 (by simpa only [Matrix.cons_val_one, Matrix.head_cons] using h)
  exact ⟨fun h => h.1, fun h => ⟨h, hout⟩⟩

/-- **`W_a ⊗ W_b` lies in the block class** of the two blocks `L`, `R`. -/
theorem wBlock_tensorP_wVec (a b : ℕ) (ha : 1 ≤ a) (hb : 1 ≤ b) :
    WBlock ![leftBlock a b, rightBlock a b] (tensorP 2 (wVec a) (wVec b)) where
  nonempty := by
    rw [Fin.forall_fin_two]
    simp only [Matrix.cons_val_zero, Matrix.cons_val_one]
    exact ⟨⟨_, (mem_leftBlock _).mpr ⟨⟨0, ha⟩, rfl⟩⟩, ⟨_, (mem_rightBlock _).mpr ⟨⟨0, hb⟩, rfl⟩⟩⟩
  disjoint := by
    intro j j' hne
    fin_cases j <;> fin_cases j'
    · exact absurd rfl hne
    · exact disjoint_leftBlock_rightBlock a b
    · exact (disjoint_leftBlock_rightBlock a b).symm
    · exact absurd rfl hne
  support := by
    intro x
    rw [tensorP_wVec_apply, isTransversal_pair_iff]
    by_cases h1 : hammingWeight (splitLP x) = 1 <;> by_cases h2 : hammingWeight (splitRP x) = 1 <;>
      simp [h1, h2]

theorem blockBound_pair (a b : ℕ) :
    blockBound ![leftBlock a b, rightBlock a b] = 1 + ((a - 1) / 2 + (b - 1) / 2) := by
  unfold blockBound
  rw [Fin.sum_univ_two]
  simp only [Matrix.cons_val_zero, Matrix.cons_val_one, card_leftBlock, card_rightBlock]

/-! ### The bounds -/

/-- **The weighted two-block bound**: every vector supported exactly on the
    strings `e_i + f_j` (`i < a ≤ j`) has rank at least `⌈a/2⌉ + ⌈b/2⌉ - 1`. -/
theorem two_block_lower (a b : ℕ) {ψ : Fin (2 ^ (a + b)) → ℂ}
    (h : WBlock ![leftBlock a b, rightBlock a b] ψ) :
    (a + 1) / 2 + (b + 1) / 2 - 1 ≤ stabRankP 2 ψ := by
  have h1 := h.blockBound_le
  rw [blockBound_pair] at h1
  omega

/-- **The additive lower bound** (Theorem `thm:wproduct`, item 2, lower
    bound): `⌈a/2⌉ + ⌈b/2⌉ - 1 ≤ γ(a, b)` for `a, b ≥ 1`. -/
theorem gamma_additive_lower (a b : ℕ) (ha : 1 ≤ a) (hb : 1 ≤ b) :
    (a + 1) / 2 + (b + 1) / 2 - 1 ≤ gamma a b :=
  two_block_lower a b (wBlock_tensorP_wVec a b ha hb)

/-- **Every term of an optimal decomposition of `W_a ⊗ W_b` is an eigenvector
    of `Z_L` and of `Z_R`** (the consequence of Lemma `lem:symmetry` stated in
    the paper): `Z_L s = ±s` and `Z_R s = ±s`. -/
theorem tensorP_wVec_terms_zsym (a b : ℕ) (ha : 1 ≤ a) (hb : 1 ≤ b)
    (S : Finset (Fin (2 ^ (a + b)) → ℂ)) (hS : ∀ σ ∈ S, IsStabP 2 σ)
    (hspan : tensorP 2 (wVec a) (wVec b) ∈ Submodule.span ℂ (S : Set (Fin (2 ^ (a + b)) → ℂ)))
    (hopt : S.card = gamma a b) :
    ∀ s ∈ S, (pauliVec 0 (indic (leftBlock a b)) s = s ∨ pauliVec 0 (indic (leftBlock a b)) s = -s)
      ∧ (pauliVec 0 (indic (rightBlock a b)) s = s ∨ pauliVec 0 (indic (rightBlock a b)) s = -s) := by
  intro s hs
  have h := wBlock_tensorP_wVec a b ha hb
  have hL := h.zsym_block 0
  have hR := h.zsym_block 1
  simp only [Matrix.cons_val_zero, Matrix.cons_val_one] at hL hR
  have h1 := symmetry_terms (isHermPauli_zero_one (indic (leftBlock a b)))
    (Or.inr (by rw [one_smul, hL, neg_one_smul])) S hS hspan hopt s hs
  have h2 := symmetry_terms (isHermPauli_zero_one (indic (rightBlock a b)))
    (Or.inr (by rw [one_smul, hR, neg_one_smul])) S hS hspan hopt s hs
  rw [one_smul] at h1 h2
  exact ⟨h1, h2⟩

/-- **Every term of an optimal decomposition of `W_a ⊗ W_b` is supported on
    the strings of bidegree (odd, odd)** (the consequence of Lemma
    `lem:symmetry` stated in the paper): `Z_L s = -s`, `Z_R s = -s`, and
    `s(x) ≠ 0` forces `|x_L|` and `|x_R|` odd. -/
theorem tensorP_wVec_terms_odd_odd (a b : ℕ) (ha : 1 ≤ a) (hb : 1 ≤ b)
    (S : Finset (Fin (2 ^ (a + b)) → ℂ)) (hS : ∀ σ ∈ S, IsStabP 2 σ)
    (hspan : tensorP 2 (wVec a) (wVec b) ∈ Submodule.span ℂ (S : Set (Fin (2 ^ (a + b)) → ℂ)))
    (hopt : S.card = gamma a b) :
    ∀ s ∈ S, pauliVec 0 (indic (leftBlock a b)) s = -s
      ∧ pauliVec 0 (indic (rightBlock a b)) s = -s
      ∧ ∀ x, s ((digitsP 2 (a + b)).symm x) ≠ 0 →
          Odd (hammingWeight (splitLP x)) ∧ Odd (hammingWeight (splitRP x)) := by
  intro s hs
  have h := wBlock_tensorP_wVec a b ha hb
  have hL := h.zsym_block 0
  have hR := h.zsym_block 1
  simp only [Matrix.cons_val_zero, Matrix.cons_val_one] at hL hR
  have hherm : ∀ w : Fin (a + b) → ZMod 2, IsHermPauli 0 w (-1) := by
    intro w
    unfold IsHermPauli
    rw [zdot_zero_right, pow_zero, mul_one, neg_one_sq]
  have h1 := symmetry_terms_eq (hherm (indic (leftBlock a b)))
    (by rw [hL, smul_smul, neg_one_mul, neg_neg, one_smul]) S hS hspan hopt s hs
  have h2 := symmetry_terms_eq (hherm (indic (rightBlock a b)))
    (by rw [hR, smul_smul, neg_one_mul, neg_neg, one_smul]) S hS hspan hopt s hs
  have hodd : ∀ w : Fin (a + b) → ZMod 2, (-1 : ℂ) • pauliVec 0 w s = s →
      ∀ x, s ((digitsP 2 (a + b)).symm x) ≠ 0 → Odd (zdot w x) := by
    intro w hw x hx
    have h' := congrFun hw ((digitsP 2 (a + b)).symm x)
    rw [Pi.smul_apply, pauliVec_zero_apply, smul_eq_mul] at h'
    rcases Nat.even_or_odd (zdot w x) with he | ho
    · rw [he.neg_one_pow] at h'
      exact absurd (by linear_combination -h' / 2) hx
    · exact ho
  have hneg : ∀ w : Fin (a + b) → ZMod 2, (-1 : ℂ) • pauliVec 0 w s = s →
      pauliVec 0 w s = -s := by
    intro w hw
    have := congrArg (fun v => (-1 : ℂ) • v) hw
    simp only at this
    rw [smul_smul, neg_one_mul, neg_neg, one_smul, neg_one_smul] at this
    exact this
  refine ⟨hneg _ h1, hneg _ h2, fun x hx => ?_⟩
  · have hx1 := hodd _ h1 x hx
    have hx2 := hodd _ h2 x hx
    rw [zdot_indic, card_filter_leftBlock] at hx1
    rw [zdot_indic, card_filter_rightBlock] at hx2
    exact ⟨hx1, hx2⟩

/-- `γ(a, b) ≥ ⌈(a + b)/2⌉ - 1`. -/
theorem gamma_ge_half_sum (a b : ℕ) (ha : 1 ≤ a) (hb : 1 ≤ b) :
    (a + b + 1) / 2 - 1 ≤ gamma a b := by
  have := gamma_additive_lower a b ha hb
  omega

end StabRank
