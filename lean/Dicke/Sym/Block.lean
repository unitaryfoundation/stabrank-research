/-
**The block class and the additive lower bound** (Theorem `thm:wproduct`,
item 1, of the paper; card S0317 of the ledger), in a form with a fixed
number of qubits and no re-indexing.

For blocks `B : Fin k → Finset (Fin n)`, pairwise disjoint and nonempty, a
string `x ∈ F_2^n` is a *transversal* when it has exactly one `1` in every
block and is `0` outside the blocks (`IsTransversal`). The class `WBlock B`
consists of the vectors supported exactly on the transversals, that is the
`Σ α_{i_1 ⋯ i_k} |e_{i_1} + ⋯ + e_{i_k}⟩` with every coefficient nonzero,
tensored with `|0⟩` on the coordinates outside the blocks. The bound is

  blockBound B = 1 + Σ_j ⌊(|B_j| - 1)/2⌋ = Σ_j ⌈|B_j|/2⌉ - (k - 1),

and the theorem is `WBlock.blockBound_le : blockBound B ≤ χ(ψ)` for
`ψ ∈ WBlock B` (`k = 0` included, where the class is `{c |0^n⟩ : c ≠ 0}`).

The proof is the paper's, by strong induction on `Σ_j |B_j|`, with the
restriction `x_q = 0` realised by the Pauli projector `(1 + Z_q)/2`
(`zres q`), which keeps the number of qubits and replaces `B_j` by
`B_j \ {q}` (`WBlock.restrict`). Case 2 of the paper (a block of size at
most `2` is deleted) becomes: a block of size `2` is cut to size `1` by one
restriction, which keeps the bound; blocks of size `1` stay. Case 3 (every
term of an optimal decomposition is a point mass) gives
`χ(ψ) ≥ |supp ψ| = Π_j |B_j| ≥ 1 + Σ_j (|B_j| - 1)`. Case 4 (a term is not
a point mass) takes its killing projector `(1 + μ X^u Z^z)/2` with `u ≠ 0`
(`IsStabP.exists_killing_proj`); by the symmetry lemma (`symmetry_comm`,
with the symmetries `Z_{B_j} ψ = -ψ` and `Z_i ψ = ψ` outside the blocks)
`u` meets every block in an even number of coordinates and no coordinate
outside, so some block `B_j` has `p ≠ q` with `u_p = u_q = 1`; the double
restriction `x_p = x_q = 0` kills `X^u Z^z ψ`
(`zres_zres_pauliVec_eq_zero`) and maps `Π ψ` to half the restriction of
`ψ`, an element of the class with `B_j \ {p, q}`, whose bound is one less.
-/
import Dicke.Sym.Symmetry
import Dicke.W.Statement

namespace StabRank

open Stabilizer

/-! ### Indicator strings and `Z`-type Paulis -/

/-- The indicator string of a set of coordinates. -/
def indic {n : ℕ} (T : Finset (Fin n)) : Fin n → ZMod 2 := fun i => if i ∈ T then 1 else 0

/-- `⟨1_T, x⟩` counts the coordinates of `T` at which `x` is `1`. -/
theorem zdot_indic {n : ℕ} (T : Finset (Fin n)) (x : Fin n → ZMod 2) :
    zdot (indic T) x = (T.filter fun i => x i = 1).card := by
  unfold zdot indic
  rw [Finset.card_filter]
  have h : ∀ i, (if i ∈ T then (1 : ZMod 2) else 0).val * (x i).val
      = if i ∈ T then (if x i = 1 then 1 else 0) else 0 := by
    intro i
    split_ifs with h1 h2 h2
    · rw [zmod2_val_one, one_mul, zmod2_val_eq_ite, if_pos h2]
    · rw [zmod2_val_one, one_mul, zmod2_val_eq_ite, if_neg h2]
    · rw [zmod2_val_zero, zero_mul]
  simp only [h, Finset.sum_ite_mem, Finset.univ_inter]

/-- `⟨e_q, x⟩ = x_q`. -/
theorem zdot_single {n : ℕ} (q : Fin n) (x : Fin n → ZMod 2) :
    zdot (Pi.single q 1) x = (x q).val := by
  unfold zdot
  rw [Finset.sum_eq_single q]
  · rw [Pi.single_eq_same, zmod2_val_one, one_mul]
  · intro j _ hj
    simp [Pi.single_eq_of_ne hj]
  · simp

theorem pauliVec_zero_apply {n : ℕ} (w : Fin n → ZMod 2) (v : Fin (2 ^ n) → ℂ)
    (x : Fin n → ZMod 2) :
    pauliVec 0 w v ((digitsP 2 n).symm x) = (-1) ^ zdot w x * v ((digitsP 2 n).symm x) := by
  rw [pauliVec_apply, add_zero]

/-- A `Z`-type Pauli with constant parity on the support is a symmetry. -/
theorem pauliVec_zero_eq_smul_of_support {n : ℕ} (w : Fin n → ZMod 2) (ψ : Fin (2 ^ n) → ℂ)
    (ε : ℂ) (h : ∀ x, ψ ((digitsP 2 n).symm x) ≠ 0 → ((-1 : ℂ) ^ zdot w x) = ε) :
    pauliVec 0 w ψ = ε • ψ := by
  funext idx
  obtain ⟨x, rfl⟩ := (digitsP 2 n).symm.surjective idx
  rw [pauliVec_zero_apply, Pi.smul_apply, smul_eq_mul]
  by_cases hx : ψ ((digitsP 2 n).symm x) = 0
  · rw [hx, mul_zero, mul_zero]
  · rw [h x hx]

/-- `Z^w` is Hermitian with scalar `1`. -/
theorem isHermPauli_zero_one {n : ℕ} (w : Fin n → ZMod 2) : IsHermPauli 0 w 1 := by
  unfold IsHermPauli
  rw [zdot_zero_right, pow_zero, one_pow, mul_one]

/-! ### The restriction `x_q = 0` -/

/-- `(1 + Z_q)/2`: the restriction to `x_q = 0`, on the same `n` qubits. -/
noncomputable def zres {n : ℕ} (q : Fin n) (v : Fin (2 ^ n) → ℂ) : Fin (2 ^ n) → ℂ :=
  pauliProj 0 (Pi.single q 1) 1 v

theorem zres_apply {n : ℕ} (q : Fin n) (v : Fin (2 ^ n) → ℂ) (x : Fin n → ZMod 2) :
    zres q v ((digitsP 2 n).symm x) = if x q = 0 then v ((digitsP 2 n).symm x) else 0 := by
  unfold zres
  rw [pauliProj_apply, add_zero, zdot_single, one_mul]
  rcases zmod2_cases (x q) with h | h
  · rw [h, if_pos rfl, zmod2_val_zero, pow_zero]
    ring
  · rw [h, if_neg one_ne_zero, zmod2_val_one, pow_one]
    ring

theorem zres_add {n : ℕ} (q : Fin n) (u v : Fin (2 ^ n) → ℂ) :
    zres q (u + v) = zres q u + zres q v :=
  pauliProj_add _ _ _ u v

theorem zres_smul {n : ℕ} (q : Fin n) (c : ℂ) (v : Fin (2 ^ n) → ℂ) :
    zres q (c • v) = c • zres q v :=
  pauliProj_smul _ _ _ c v

theorem zres_zero {n : ℕ} (q : Fin n) : zres q (0 : Fin (2 ^ n) → ℂ) = 0 :=
  (pauliProjLin 0 (Pi.single q 1) 1).map_zero

/-- Restriction does not increase the rank. -/
theorem stabRankP_zres_le {n : ℕ} (q : Fin n) (ψ : Fin (2 ^ n) → ℂ) :
    stabRankP 2 (zres q ψ) ≤ stabRankP 2 ψ :=
  stabRankP_pauliProj_le (isHermPauli_zero_one _) ψ

/-! ### Transversals and the class -/

/-- Exactly one `1` in every block, and `0` outside the blocks. -/
def IsTransversal {n k : ℕ} (B : Fin k → Finset (Fin n)) (x : Fin n → ZMod 2) : Prop :=
  (∀ j, ((B j).filter fun i => x i = 1).card = 1) ∧ ∀ i, (∀ j, i ∉ B j) → x i = 0

/-- **The block class**: disjoint nonempty blocks and a vector supported
    exactly on the transversals. -/
structure WBlock {n k : ℕ} (B : Fin k → Finset (Fin n)) (ψ : Fin (2 ^ n) → ℂ) : Prop where
  nonempty : ∀ j, (B j).Nonempty
  disjoint : ∀ j j', j ≠ j' → Disjoint (B j) (B j')
  support : ∀ x, ψ ((digitsP 2 n).symm x) ≠ 0 ↔ IsTransversal B x

/-- `1 + Σ_j ⌊(|B_j| - 1)/2⌋`, which is `Σ_j ⌈|B_j|/2⌉ - (k - 1)`. -/
def blockBound {n k : ℕ} (B : Fin k → Finset (Fin n)) : ℕ := 1 + ∑ j, ((B j).card - 1) / 2

/-! ### The `Z` symmetries of the class -/

/-- `Z_{B_j} ψ = -ψ`. -/
theorem WBlock.zsym_block {n k : ℕ} {B : Fin k → Finset (Fin n)} {ψ : Fin (2 ^ n) → ℂ}
    (h : WBlock B ψ) (j : Fin k) : pauliVec 0 (indic (B j)) ψ = (-1 : ℂ) • ψ := by
  apply pauliVec_zero_eq_smul_of_support
  intro x hx
  rw [zdot_indic, ((h.support x).mp hx).1 j, pow_one]

/-- `Z_i ψ = ψ` for `i` outside the blocks. -/
theorem WBlock.zsym_outside {n k : ℕ} {B : Fin k → Finset (Fin n)} {ψ : Fin (2 ^ n) → ℂ}
    (h : WBlock B ψ) (i : Fin n) (hi : ∀ j, i ∉ B j) :
    pauliVec 0 (Pi.single i 1) ψ = (1 : ℂ) • ψ := by
  apply pauliVec_zero_eq_smul_of_support
  intro x hx
  rw [zdot_single, ((h.support x).mp hx).2 i hi, zmod2_val_zero, pow_zero]

/-! ### Restriction of the class -/

theorem update_erase_subset {n k : ℕ} (B : Fin k → Finset (Fin n)) (j : Fin k) (q : Fin n)
    (j' : Fin k) : Function.update B j ((B j).erase q) j' ⊆ B j' := by
  by_cases hj' : j' = j
  · subst hj'
    rw [Function.update_self]
    exact Finset.erase_subset q _
  · rw [Function.update_of_ne hj']

/-- Transversals after the restriction `x_q = 0` with `q ∈ B_j`. -/
theorem isTransversal_update_erase {n k : ℕ} {B : Fin k → Finset (Fin n)}
    (hdisj : ∀ j j', j ≠ j' → Disjoint (B j) (B j')) {j : Fin k} {q : Fin n} (hq : q ∈ B j)
    (x : Fin n → ZMod 2) :
    IsTransversal (Function.update B j ((B j).erase q)) x ↔ IsTransversal B x ∧ x q = 0 := by
  have hqout : ∀ j', q ∉ Function.update B j ((B j).erase q) j' := by
    intro j'
    by_cases hj' : j' = j
    · subst hj'
      rw [Function.update_self]
      exact Finset.notMem_erase q _
    · rw [Function.update_of_ne hj']
      exact Finset.disjoint_left.mp (hdisj j j' (Ne.symm hj')) hq
  have hqf : ∀ hxq : x q = 0, q ∉ (B j).filter fun i => x i = 1 := by
    intro hxq hmem
    rw [Finset.mem_filter, hxq] at hmem
    exact zero_ne_one hmem.2
  constructor
  · rintro ⟨h1, h2⟩
    have hxq : x q = 0 := h2 q hqout
    refine ⟨⟨fun j' => ?_, fun i hi => ?_⟩, hxq⟩
    · by_cases hj' : j' = j
      · subst hj'
        have := h1 j'
        rwa [Function.update_self, Finset.filter_erase, Finset.erase_eq_of_notMem (hqf hxq)]
          at this
      · have := h1 j'
        rwa [Function.update_of_ne hj'] at this
    · apply h2 i
      intro j' hij'
      exact hi j' (update_erase_subset B j q j' hij')
  · rintro ⟨⟨h1, h2⟩, hxq⟩
    refine ⟨fun j' => ?_, fun i hi => ?_⟩
    · by_cases hj' : j' = j
      · subst hj'
        rw [Function.update_self, Finset.filter_erase, Finset.erase_eq_of_notMem (hqf hxq)]
        exact h1 j'
      · rw [Function.update_of_ne hj']
        exact h1 j'
    · by_cases hiq : i = q
      · subst hiq
        exact hxq
      · apply h2 i
        intro j' hij'
        apply hi j'
        by_cases hj' : j' = j
        · subst hj'
          rw [Function.update_self]
          exact Finset.mem_erase.mpr ⟨hiq, hij'⟩
        · rwa [Function.update_of_ne hj']

/-- **Restriction stays in the class**: for `q ∈ B_j` with `|B_j| ≥ 2`,
    `(1 + Z_q) ψ / 2` lies in the class of the blocks with `B_j \ {q}`. -/
theorem WBlock.restrict {n k : ℕ} {B : Fin k → Finset (Fin n)} {ψ : Fin (2 ^ n) → ℂ}
    (h : WBlock B ψ) {j : Fin k} {q : Fin n} (hq : q ∈ B j) (hcard : 2 ≤ (B j).card) :
    WBlock (Function.update B j ((B j).erase q)) (zres q ψ) where
  nonempty := by
    intro j'
    by_cases hj' : j' = j
    · subst hj'
      rw [Function.update_self, ← Finset.card_pos, Finset.card_erase_of_mem hq]
      omega
    · rw [Function.update_of_ne hj']
      exact h.nonempty j'
  disjoint := fun j1 j2 hne =>
    (h.disjoint j1 j2 hne).mono (update_erase_subset B j q j1) (update_erase_subset B j q j2)
  support := by
    intro x
    rw [zres_apply, isTransversal_update_erase h.disjoint hq]
    by_cases hxq : x q = 0
    · rw [if_pos hxq, h.support]
      simp [hxq]
    · rw [if_neg hxq]
      simp [hxq]

/-! ### Sums over an updated family -/

theorem sum_apply_update {n k : ℕ} (F : Finset (Fin n) → ℕ) (B : Fin k → Finset (Fin n))
    (j : Fin k) (T : Finset (Fin n)) :
    ∑ j', F (Function.update B j T j') + F (B j) = ∑ j', F (B j') + F T := by
  rw [Finset.sum_eq_add_sum_diff_singleton_of_mem (Finset.mem_univ j)
      (fun j' => F (Function.update B j T j')),
    Finset.sum_eq_add_sum_diff_singleton_of_mem (Finset.mem_univ j) (fun j' => F (B j')),
    Function.update_self]
  have hrest : ∑ x ∈ Finset.univ \ {j}, F (Function.update B j T x)
      = ∑ x ∈ Finset.univ \ {j}, F (B x) := by
    refine Finset.sum_congr rfl fun x hx => ?_
    rw [Function.update_of_ne (Finset.mem_singleton.not.mp (Finset.mem_sdiff.mp hx).2)]
  rw [hrest]
  ring

theorem sum_card_update {n k : ℕ} (B : Fin k → Finset (Fin n)) (j : Fin k)
    (T : Finset (Fin n)) :
    ∑ j', (Function.update B j T j').card + (B j).card = ∑ j', (B j').card + T.card :=
  sum_apply_update Finset.card B j T

theorem blockBound_update {n k : ℕ} (B : Fin k → Finset (Fin n)) (j : Fin k)
    (T : Finset (Fin n)) :
    blockBound (Function.update B j T) + ((B j).card - 1) / 2
      = blockBound B + (T.card - 1) / 2 := by
  unfold blockBound
  have := sum_apply_update (fun s => (s.card - 1) / 2) B j T
  omega

/-! ### The support count -/

/-- The string with a `1` at one chosen coordinate of each block. -/
def choiceString {n k : ℕ} (B : Fin k → Finset (Fin n)) (c : ∀ j, {i // i ∈ B j}) :
    Fin n → ZMod 2 :=
  fun i => if ∃ j, (c j).1 = i then 1 else 0

theorem choiceString_isTransversal {n k : ℕ} {B : Fin k → Finset (Fin n)}
    (hdisj : ∀ j j', j ≠ j' → Disjoint (B j) (B j')) (c : ∀ j, {i // i ∈ B j}) :
    IsTransversal B (choiceString B c) := by
  refine ⟨fun j => ?_, fun i hi => ?_⟩
  · rw [Finset.card_eq_one]
    refine ⟨(c j).1, ?_⟩
    ext i
    rw [Finset.mem_filter, Finset.mem_singleton]
    constructor
    · rintro ⟨hi, hci⟩
      unfold choiceString at hci
      split_ifs at hci with hex
      · obtain ⟨j', hj'⟩ := hex
        by_contra hne
        have hj'j : j' ≠ j := by
          rintro rfl
          exact hne hj'.symm
        have hmem : i ∈ B j' := by
          rw [← hj']
          exact (c j').2
        exact Finset.disjoint_left.mp (hdisj j' j hj'j) hmem hi
      · exact absurd hci zero_ne_one
    · rintro rfl
      refine ⟨(c j).2, ?_⟩
      unfold choiceString
      rw [if_pos ⟨j, rfl⟩]
  · unfold choiceString
    rw [if_neg]
    rintro ⟨j, hj⟩
    apply hi j
    rw [← hj]
    exact (c j).2

theorem choiceString_injective {n k : ℕ} {B : Fin k → Finset (Fin n)}
    (hdisj : ∀ j j', j ≠ j' → Disjoint (B j) (B j')) :
    Function.Injective (choiceString B) := by
  intro c c' h
  funext j
  apply Subtype.ext
  have h1 : choiceString B c' (c j).1 = 1 := by
    rw [← h]
    unfold choiceString
    rw [if_pos ⟨j, rfl⟩]
  unfold choiceString at h1
  split_ifs at h1 with hex
  · obtain ⟨j', hj'⟩ := hex
    by_contra hne
    have hj'j : j' ≠ j := by
      rintro rfl
      exact hne hj'.symm
    have hmem : (c' j').1 ∈ B j := by
      rw [hj']
      exact (c j).2
    exact Finset.disjoint_left.mp (hdisj j' j hj'j) (c' j').2 hmem
  · exact absurd h1 zero_ne_one

/-- `|supp ψ| ≥ Π_j |B_j|` on the class. -/
theorem WBlock.prod_card_le_suppCard {n k : ℕ} {B : Fin k → Finset (Fin n)}
    {ψ : Fin (2 ^ n) → ℂ} (h : WBlock B ψ) : ∏ j, (B j).card ≤ suppCard ψ := by
  classical
  unfold suppCard
  have hmaps : Set.MapsTo (fun c => (digitsP 2 n).symm (choiceString B c))
      ((Finset.univ : Finset (∀ j, {i // i ∈ B j})) : Set _)
      ((Finset.univ.filter fun idx => ψ idx ≠ 0 : Finset (Fin (2 ^ n))) : Set _) := by
    intro c _
    rw [Finset.mem_coe, Finset.mem_filter]
    exact ⟨Finset.mem_univ _, (h.support _).mpr (choiceString_isTransversal h.disjoint c)⟩
  have hinj : Set.InjOn (fun c => (digitsP 2 n).symm (choiceString B c))
      ((Finset.univ : Finset (∀ j, {i // i ∈ B j})) : Set _) := by
    intro c _ c' _ hcc'
    exact choiceString_injective h.disjoint ((digitsP 2 n).symm.injective hcc')
  have := Finset.card_le_card_of_injOn _ hmaps hinj
  rw [Finset.card_univ, Fintype.card_pi] at this
  simpa [Fintype.card_coe] using this

theorem one_add_sum_le_prod {ι : Type*} (s : Finset ι) (f : ι → ℕ) (hf : ∀ j ∈ s, 1 ≤ f j) :
    1 + ∑ j ∈ s, (f j - 1) ≤ ∏ j ∈ s, f j := by
  classical
  induction s using Finset.induction_on with
  | empty => simp
  | @insert a s ha ih =>
    rw [Finset.sum_insert ha, Finset.prod_insert ha]
    have h1 := ih fun j hj => hf j (Finset.mem_insert_of_mem hj)
    have h2 := hf a (Finset.mem_insert_self a s)
    calc 1 + (f a - 1 + ∑ j ∈ s, (f j - 1)) = f a + ∑ j ∈ s, (f j - 1) := by omega
      _ ≤ f a + f a * ∑ j ∈ s, (f j - 1) :=
          Nat.add_le_add_left (Nat.le_mul_of_pos_left _ h2) _
      _ = f a * (1 + ∑ j ∈ s, (f j - 1)) := by ring
      _ ≤ f a * ∏ j ∈ s, f j := Nat.mul_le_mul_left _ h1

theorem WBlock.blockBound_le_prod {n k : ℕ} {B : Fin k → Finset (Fin n)} {ψ : Fin (2 ^ n) → ℂ}
    (h : WBlock B ψ) : blockBound B ≤ ∏ j, (B j).card := by
  unfold blockBound
  refine le_trans ?_ (one_add_sum_le_prod Finset.univ (fun j => (B j).card)
    fun j _ => Finset.card_pos.mpr (h.nonempty j))
  exact Nat.add_le_add_left (Finset.sum_le_sum fun j _ => Nat.div_le_self _ _) _

/-! ### The double restriction kills `X^u Z^z ψ` -/

theorem zres_zres_apply {n : ℕ} (p q : Fin n) (v : Fin (2 ^ n) → ℂ) (x : Fin n → ZMod 2) :
    zres p (zres q v) ((digitsP 2 n).symm x)
      = if x p = 0 ∧ x q = 0 then v ((digitsP 2 n).symm x) else 0 := by
  rw [zres_apply, zres_apply]
  by_cases hp : x p = 0 <;> by_cases hq : x q = 0 <;> simp [hp, hq]

/-- For `p ≠ q` in one block with `u_p = u_q = 1`, the restriction
    `x_p = x_q = 0` of `X^u Z^z ψ` vanishes. -/
theorem zres_zres_pauliVec_eq_zero {n k : ℕ} {B : Fin k → Finset (Fin n)} {ψ : Fin (2 ^ n) → ℂ}
    (h : WBlock B ψ) {j : Fin k} {p q : Fin n} (hp : p ∈ B j) (hq : q ∈ B j) (hpq : p ≠ q)
    (u z : Fin n → ZMod 2) (hup : u p = 1) (huq : u q = 1) :
    zres p (zres q (pauliVec u z ψ)) = 0 := by
  funext idx
  obtain ⟨x, rfl⟩ := (digitsP 2 n).symm.surjective idx
  rw [zres_zres_apply, Pi.zero_apply]
  split_ifs with hx
  · rw [pauliVec_apply]
    have hnt : ¬ IsTransversal B (x + u) := by
      rintro ⟨h1, -⟩
      have hc := h1 j
      have hsub : ({p, q} : Finset (Fin n)) ⊆ (B j).filter fun i => (x + u) i = 1 := by
        intro i hi
        rw [Finset.mem_insert, Finset.mem_singleton] at hi
        rw [Finset.mem_filter]
        rcases hi with rfl | rfl
        · exact ⟨hp, by rw [Pi.add_apply, hx.1, hup, zero_add]⟩
        · exact ⟨hq, by rw [Pi.add_apply, hx.2, huq, zero_add]⟩
      have := Finset.card_le_card hsub
      rw [Finset.card_pair hpq, hc] at this
      omega
    have h0 : ψ ((digitsP 2 n).symm (x + u)) = 0 := by
      by_contra hne
      exact hnt ((h.support _).mp hne)
    rw [h0, mul_zero]
  · rfl

/-- The double restriction of `Π ψ = (1 + μ X^u Z^z) ψ / 2` is half the
    double restriction of `ψ`. -/
theorem zres_zres_pauliProj {n k : ℕ} {B : Fin k → Finset (Fin n)} {ψ : Fin (2 ^ n) → ℂ}
    (h : WBlock B ψ) {j : Fin k} {p q : Fin n} (hp : p ∈ B j) (hq : q ∈ B j) (hpq : p ≠ q)
    (u z : Fin n → ZMod 2) (μ : ℂ) (hup : u p = 1) (huq : u q = 1) :
    zres p (zres q (pauliProj u z μ ψ)) = (1 / 2 : ℂ) • zres p (zres q ψ) := by
  rw [show pauliProj u z μ ψ = (1 / 2 : ℂ) • (ψ + μ • pauliVec u z ψ) from rfl, zres_smul,
    zres_smul, zres_add, zres_add, zres_smul, zres_smul,
    zres_zres_pauliVec_eq_zero h hp hq hpq u z hup huq, smul_zero, add_zero]

/-! ### The induction -/

theorem WBlock.blockBound_le_aux {n k : ℕ} :
    ∀ (N : ℕ) (B : Fin k → Finset (Fin n)) (ψ : Fin (2 ^ n) → ℂ),
      WBlock B ψ → ∑ j, (B j).card = N → blockBound B ≤ stabRankP 2 ψ := by
  intro N
  refine Nat.strong_induction_on N ?_
  intro N ih B ψ h hN
  classical
  by_cases h2 : ∃ j, (B j).card = 2
  · -- a block of size two is cut to size one
    obtain ⟨j, hj⟩ := h2
    obtain ⟨q, hq⟩ := h.nonempty j
    have hres := h.restrict hq (by omega)
    have hmeas := sum_card_update B j ((B j).erase q)
    have hb := blockBound_update B j ((B j).erase q)
    rw [Finset.card_erase_of_mem hq] at hmeas hb
    have hih := ih (N - 1) (by omega) _ _ hres (by omega)
    have hle := stabRankP_zres_le q ψ
    omega
  · push Not at h2
    obtain ⟨S, hopt, hS, hspan⟩ := exists_optimal_decomp ψ
    by_cases hpt : ∀ σ ∈ S, ∃ (idx : Fin (2 ^ n)) (c : ℂ), σ = fun j => if j = idx then c else 0
    · -- every term is a point mass: count the support
      have h1 := suppCard_le_card_of_points S hspan hpt
      have h3 := h.prod_card_le_suppCard
      have h4 := h.blockBound_le_prod
      omega
    · simp only [not_forall] at hpt
      obtain ⟨s₀, hs₀, hnp⟩ := hpt
      obtain ⟨u, z, μ, hu, hμ, hkill⟩ := (hS s₀ hs₀).exists_killing_proj hnp
      -- `u` meets every block evenly and misses the outside
      have heven : ∀ j, Even ((B j).filter fun i => u i = 1).card := by
        intro j
        have hsym := h.zsym_block j
        have hc := symmetry_comm (isHermPauli_zero_one (indic (B j))) (φ := ψ)
          (Or.inr (by rw [one_smul, hsym, neg_one_smul])) S hS hspan hopt hs₀ hμ hkill
        rw [zdot_zero_right, add_zero, zdot_indic] at hc
        exact (neg_one_pow_eq_one_iff_even (by norm_num)).mp hc
      have hout : ∀ i, (∀ j, i ∉ B j) → u i = 0 := by
        intro i hi
        have hsym := h.zsym_outside i hi
        have hc := symmetry_comm (isHermPauli_zero_one (Pi.single i 1)) (φ := ψ)
          (Or.inl (by rw [one_smul, hsym, one_smul])) S hS hspan hopt hs₀ hμ hkill
        rw [zdot_zero_right, add_zero, zdot_single] at hc
        rcases zmod2_cases (u i) with h0 | h1
        · exact h0
        · rw [h1, zmod2_val_one, pow_one] at hc
          norm_num at hc
      -- two coordinates `p ≠ q` of one block with `u_p = u_q = 1`
      obtain ⟨p, hp⟩ := Function.ne_iff.mp hu
      rw [Pi.zero_apply, zmod2_ne_zero_iff] at hp
      have hpin : ∃ j, p ∈ B j := by
        by_contra hcon
        push Not at hcon
        rw [hout p hcon] at hp
        exact zero_ne_one hp
      obtain ⟨j, hpj⟩ := hpin
      obtain ⟨q, hqj, hqp, huq⟩ : ∃ q ∈ B j, q ≠ p ∧ u q = 1 := by
        obtain ⟨m, hm⟩ := heven j
        have hpf : p ∈ (B j).filter fun i => u i = 1 := Finset.mem_filter.mpr ⟨hpj, hp⟩
        have hpos : 0 < ((B j).filter fun i => u i = 1).card := Finset.card_pos.mpr ⟨p, hpf⟩
        have h2le : 1 < ((B j).filter fun i => u i = 1).card := by omega
        obtain ⟨q, hqf, hqp⟩ := Finset.exists_mem_ne h2le p
        exact ⟨q, (Finset.mem_filter.mp hqf).1, hqp, (Finset.mem_filter.mp hqf).2⟩
      have hcard3 : 3 ≤ (B j).card := by
        have hsub : ({p, q} : Finset (Fin n)) ⊆ B j := by
          intro i hi
          rw [Finset.mem_insert, Finset.mem_singleton] at hi
          rcases hi with rfl | rfl
          · exact hpj
          · exact hqj
        have := Finset.card_le_card hsub
        rw [Finset.card_pair hqp.symm] at this
        have := h2 j
        omega
      -- restrict `x_q = 0`, then `x_p = 0`
      have hres1 := h.restrict hqj (by omega)
      have hpmem : p ∈ Function.update B j ((B j).erase q) j := by
        rw [Function.update_self]
        exact Finset.mem_erase.mpr ⟨hqp.symm, hpj⟩
      have hcard2 : 2 ≤ (Function.update B j ((B j).erase q) j).card := by
        rw [Function.update_self, Finset.card_erase_of_mem hqj]
        omega
      have hres2 := hres1.restrict hpmem hcard2
      rw [Function.update_self, Function.update_idem] at hres2
      have hmeas := sum_card_update B j (((B j).erase q).erase p)
      have hb := blockBound_update B j (((B j).erase q).erase p)
      rw [Finset.card_erase_of_mem (Finset.mem_erase.mpr ⟨hqp.symm, hpj⟩),
        Finset.card_erase_of_mem hqj] at hmeas hb
      have hih := ih (N - 2) (by omega) _ _ hres2 (by omega)
      -- the rank chain
      have hkilled := stabRankP_pauliProj_add_one_le hμ ψ S hS hspan hs₀ hkill
      have hr1 : stabRankP 2 (zres p (zres q (pauliProj u z μ ψ)))
          ≤ stabRankP 2 (pauliProj u z μ ψ) :=
        le_trans (stabRankP_zres_le p _) (stabRankP_zres_le q _)
      rw [zres_zres_pauliProj h hpj hqj hqp.symm u z μ hp huq,
        stabRankP_smul _ (by norm_num)] at hr1
      omega

/-- **The additive lower bound** (Theorem `thm:wproduct`, item 1): for
    pairwise disjoint nonempty blocks `B_1, …, B_k` and `ψ` supported exactly
    on the strings with one `1` in each block and `0` elsewhere,
    `χ(ψ) ≥ 1 + Σ_j ⌊(|B_j| - 1)/2⌋ = Σ_j ⌈|B_j|/2⌉ - (k - 1)`. -/
theorem WBlock.blockBound_le {n k : ℕ} {B : Fin k → Finset (Fin n)} {ψ : Fin (2 ^ n) → ℂ}
    (h : WBlock B ψ) : blockBound B ≤ stabRankP 2 ψ :=
  WBlock.blockBound_le_aux _ B ψ h rfl

/-- The bound in the paper's form `Σ_j ⌈m_j/2⌉ - (k - 1)`, with `⌈m/2⌉`
    written `(m + 1) / 2`. -/
theorem WBlock.sum_ceil_le {n k : ℕ} {B : Fin k → Finset (Fin n)} {ψ : Fin (2 ^ n) → ℂ}
    (h : WBlock B ψ) : (∑ j, ((B j).card + 1) / 2) - (k - 1) ≤ stabRankP 2 ψ := by
  have h1 := h.blockBound_le
  unfold blockBound at h1
  have h2 : ∑ j, ((B j).card + 1) / 2 = ∑ j, (((B j).card - 1) / 2 + 1) := by
    refine Finset.sum_congr rfl fun j _ => ?_
    have := Finset.card_pos.mpr (h.nonempty j)
    omega
  rw [h2, Finset.sum_add_distrib, Finset.sum_const, Finset.card_univ, Fintype.card_fin,
    smul_eq_mul, mul_one]
  omega

end StabRank
