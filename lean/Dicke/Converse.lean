/-
The converse transfer for every `k` (Note 1b, Theorem 1):

  `converse_transfer : f(α, β) ≠ 0 → χ(|T⟩^{⊗(2k+1)}) ≤ 2 χ(ψ^{⊗6k})`

for `ψ = α|0⟩ + β|1⟩`, with `|T⟩ = |0⟩ + ω|1⟩`.

Register: `4k + (2k + 1)` wires. Block `j < k` of the six copies occupies the
wires `p_j = 3j`, `q_j = 3j + 1`, `r_j = 3j + 2` (restricted, restricted,
erased), `g_j = 3k + 1 + j`, `a_j = 4k + 1 + j`, `b_j = 5k + 1 + j` (the CCZ
triple); the catalyst `|T⟩` starts on the wire `3k`. The six-copy block maps
(`xiBlock`, `Concentration.lean`) are applied to the blocks `0, …, k - 1`
(`ampA k j` is the amplitude after `j` blocks), then the catalytic rounds
(`round`, `Catalysis.lean`) to the blocks `0, …, k - 1`, round `j` using the
catalyst on the wire `3k + j` (the initial `|T⟩` for `j = 0`, the `g_{j-1}`
output otherwise) and leaving its `|T⟩` outputs on `a_j, b_j, g_j`
(`ampB k j` is the amplitude after `j` rounds). At the end the wires
`4k, …, 6k` hold `|T⟩` and the others `|0⟩` or `|0⟩ + |1⟩`. The amplitudes
are described by tags (`Amp`) as functions of the wire number, so that the
bookkeeping is decidable arithmetic.

The rank of a product of `|T⟩`s and stabilizer amplitudes is that of
`|T⟩^{⊗(number of T wires)}` (`stabRankP_mixVec_eq_magicT`: move a
stabilizer wire to the end by a swap and drop it), which gives
`χ(|T⟩^{⊗(2k+1)})` on the left; on the right the initial state is a wire
permutation of `ψ^{⊗6k} ⊗ |T⟩`, and `χ(|T⟩) ≤ 2`. The chain is Theorem 1 of
the note with the six-copy block of Lemmas 4 to 6 and the round of Lemma 7
applied `k` times each.
-/
import Dicke.Concentration

namespace StabRank

open Stabilizer

open scoped Classical

/-! ### Product vectors of `|T⟩` and stabilizer amplitudes -/

/-- The number of wires carrying `|T⟩`. -/
noncomputable def tCount {M : ℕ} (g : Fin M → ZMod 2 → ℂ) : ℕ :=
  ∑ w, if g w = tAmp then 1 else 0

theorem mixVec_snoc {M : ℕ} (g : Fin (M + 1) → ZMod 2 → ℂ) :
    mixVec g = snocQubit 2 (g (Fin.last M)) (mixVec (g ∘ Fin.castSucc)) := by
  funext idx
  obtain ⟨y, rfl⟩ := (digitsP 2 (M + 1)).symm.surjective idx
  rw [snocQubit_apply', mixVec_apply, mixVec_apply, Fin.prod_univ_castSucc]
  rfl

theorem mixVec_swapLast {M : ℕ} (i : Fin (M + 1)) (g : Fin (M + 1) → ZMod 2 → ℂ) :
    permVec 2 (swapLast i) (mixVec g) = mixVec (g ∘ Equiv.swap i (Fin.last M)) := by
  funext idx
  obtain ⟨x, rfl⟩ := (digitsP 2 (M + 1)).symm.surjective idx
  rw [permVec_apply, swapLast_apply, mixVec_apply, mixVec_apply]
  exact Fintype.prod_equiv (Equiv.swap i (Fin.last M)) _ _
    (fun j => by simp [Equiv.swap_apply_self])

theorem stabRankP_mixVec_swap {M : ℕ} (i : Fin (M + 1)) (g : Fin (M + 1) → ZMod 2 → ℂ) :
    stabRankP 2 (mixVec g) = stabRankP 2 (mixVec (g ∘ Equiv.swap i (Fin.last M))) := by
  rw [← mixVec_swapLast, stabRankP_swapLast_eq]

theorem tCount_swap {M : ℕ} (g : Fin M → ZMod 2 → ℂ) (σ : Equiv.Perm (Fin M)) :
    tCount (g ∘ σ) = tCount g := by
  unfold tCount
  exact Fintype.sum_equiv σ _ _ (fun j => rfl)

theorem tCount_castSucc {M : ℕ} (g : Fin (M + 1) → ZMod 2 → ℂ) (h : g (Fin.last M) ≠ tAmp) :
    tCount (g ∘ Fin.castSucc) = tCount g := by
  unfold tCount
  rw [Fin.sum_univ_castSucc, if_neg h, add_zero]
  rfl

theorem tCount_all {M : ℕ} (g : Fin M → ZMod 2 → ℂ) (h : ∀ w, g w = tAmp) : tCount g = M := by
  unfold tCount
  simp [h]

theorem mixVec_all {M : ℕ} (g : Fin M → ZMod 2 → ℂ) (h : ∀ w, g w = tAmp) : mixVec g = magicT M := by
  funext idx
  simp [mixVec, magicT, powVecP, h]

/-- **A product of `|T⟩`s and stabilizer amplitudes has the rank of its `|T⟩`
    factors.** -/
theorem stabRankP_mixVec_eq_magicT {M : ℕ} (g : Fin M → ZMod 2 → ℂ)
    (hg : ∀ w, g w = tAmp ∨ IsStabP 2 (powVecP 2 (g w) 1)) :
    stabRankP 2 (mixVec g) = stabRankP 2 (magicT (tCount g)) := by
  induction M with
  | zero =>
    have h0 : tCount g = 0 := by
      unfold tCount
      simp
    rw [h0]
    exact congrArg _ (funext fun idx => by simp [mixVec, magicT, powVecP])
  | succ M ih =>
    rcases Classical.em (∀ w, g w = tAmp) with hall | hall
    · rw [mixVec_all g hall, tCount_all g hall]
    · obtain ⟨i, hi⟩ := not_forall.mp hall
      have hst : IsStabP 2 (powVecP 2 (g i) 1) := (hg i).resolve_left hi
      have h2 : (g ∘ Equiv.swap i (Fin.last M)) (Fin.last M) = g i := by
        simp [Equiv.swap_apply_right]
      have h3 : stabRankP 2 (mixVec (g ∘ Equiv.swap i (Fin.last M)))
          = stabRankP 2 (mixVec ((g ∘ Equiv.swap i (Fin.last M)) ∘ Fin.castSucc)) := by
        rw [mixVec_snoc (g ∘ Equiv.swap i (Fin.last M)), h2, stabRankP_snocQubit_eq hst]
      have h4 : tCount ((g ∘ Equiv.swap i (Fin.last M)) ∘ Fin.castSucc) = tCount g := by
        rw [tCount_castSucc _ (by rw [h2]; exact hi), tCount_swap]
      rw [stabRankP_mixVec_swap i g, h3,
        ih ((g ∘ Equiv.swap i (Fin.last M)) ∘ Fin.castSucc) (fun w => hg _), h4]

/-! ### Tags for the amplitudes -/

/-- The one-qubit amplitudes that occur: `|T⟩`, `|0⟩`, `|0⟩ + |1⟩`, `ψ`. -/
inductive Amp
  | T
  | Z
  | O
  | P
  deriving DecidableEq

/-- The amplitude of a tag. -/
noncomputable def Amp.toFn (α β : ℂ) : Amp → ZMod 2 → ℂ
  | .T => tAmp
  | .Z => pt0
  | .O => fun _ => 1
  | .P => psiAmp α β

theorem tAmp_ne_pt0 : tAmp ≠ pt0 := by
  intro h
  have := congrFun h 1
  simp [tAmp, pt0, zmod2_val_one] at this
  exact omega8_ne_zero this

theorem tAmp_ne_one : tAmp ≠ fun _ => (1 : ℂ) := by
  intro h
  have := congrFun h 1
  simp only [tAmp, zmod2_val_one, pow_one] at this
  have h4 := omega8_pow_four
  rw [this] at h4
  norm_num at h4

theorem Amp.toFn_eq_tAmp_iff (α β : ℂ) (t : Amp) (ht : t ≠ .P) :
    t.toFn α β = tAmp ↔ t = .T := by
  cases t with
  | T => simp [Amp.toFn]
  | Z => simp only [Amp.toFn]; exact iff_of_false (fun h => tAmp_ne_pt0 h.symm) (by decide)
  | O => simp only [Amp.toFn]; exact iff_of_false (fun h => tAmp_ne_one h.symm) (by decide)
  | P => exact absurd rfl ht

theorem Amp.toFn_stab_or (α β : ℂ) (t : Amp) (ht : t ≠ .P) :
    t.toFn α β = tAmp ∨ IsStabP 2 (powVecP 2 (t.toFn α β) 1) := by
  cases t with
  | T => exact Or.inl rfl
  | Z => exact Or.inr isStabP_pt0
  | O => exact Or.inr isStabP_powVecP_one_const
  | P => exact absurd rfl ht

/-! ### The register, the wires, and the amplitudes -/

theorem fin_ne {n a b : ℕ} (ha : a < n) (hb : b < n) (h : a ≠ b) : (⟨a, ha⟩ : Fin n) ≠ ⟨b, hb⟩ :=
  fun e => h (Fin.mk.inj_iff.mp e)

/-- The triple of a block. -/
def blockTriple (k : ℕ) (i : Fin k) :
    Fin (4 * k + (2 * k + 1)) × Fin (4 * k + (2 * k + 1)) × Fin (4 * k + (2 * k + 1)) :=
  (⟨4 * k + 1 + i.val, by omega⟩, ⟨5 * k + 1 + i.val, by omega⟩, ⟨3 * k + 1 + i.val, by omega⟩)

theorem blockTriple_injective (k : ℕ) : Function.Injective (blockTriple k) := by
  intro i j h
  simp only [blockTriple, Prod.mk.injEq, Fin.mk.injEq] at h
  exact Fin.ext (by omega)

/-- The triples of the blocks whose index satisfies `P`. -/
noncomputable def triplesOf (k : ℕ) (P : ℕ → Prop) :
    Finset (Fin (4 * k + (2 * k + 1)) × Fin (4 * k + (2 * k + 1)) × Fin (4 * k + (2 * k + 1))) :=
  (Finset.univ.filter fun i : Fin k => P i.val).image (blockTriple k)

theorem mem_triplesOf {k : ℕ} {P : ℕ → Prop} {t} :
    t ∈ triplesOf k P ↔ ∃ i : Fin k, P i.val ∧ blockTriple k i = t := by
  simp [triplesOf]

theorem triplesOf_congr {k : ℕ} {P Q : ℕ → Prop} (h : ∀ i, i < k → (P i ↔ Q i)) :
    triplesOf k P = triplesOf k Q := by
  ext t
  simp only [mem_triplesOf]
  constructor
  · rintro ⟨i, hi, rfl⟩
    exact ⟨i, (h i i.isLt).mp hi, rfl⟩
  · rintro ⟨i, hi, rfl⟩
    exact ⟨i, (h i i.isLt).mpr hi, rfl⟩

theorem triplesOf_false (k : ℕ) : triplesOf k (fun _ => False) = ∅ := by
  ext t
  simp [mem_triplesOf]

/-- The tag after the six-copy blocks `0, …, j - 1`, as a function of the
    wire number. -/
def tagA (k j n : ℕ) : Amp :=
  if n < 3 * j then (if n % 3 = 2 then .O else .Z)
  else if n < 3 * k then .P
  else if n = 3 * k then .T
  else if n ≤ 3 * k + j then .O
  else if n ≤ 4 * k then .P
  else if n ≤ 4 * k + j then .O
  else if n ≤ 5 * k then .P
  else if n ≤ 5 * k + j then .O
  else .P

/-- The tag after the catalytic rounds `0, …, j - 1`. -/
def tagB (k j n : ℕ) : Amp :=
  if n < 3 * k then (if n % 3 = 2 then .O else .Z)
  else if n < 3 * k + j then .Z
  else if n = 3 * k + j then .T
  else if n ≤ 4 * k then .O
  else if n ≤ 4 * k + j then .T
  else if n ≤ 5 * k then .O
  else if n ≤ 5 * k + j then .T
  else .O

noncomputable def ampA (α β : ℂ) (k j : ℕ) (w : Fin (4 * k + (2 * k + 1))) : ZMod 2 → ℂ :=
  (tagA k j w.val).toFn α β

noncomputable def ampB (α β : ℂ) (k j : ℕ) (w : Fin (4 * k + (2 * k + 1))) : ZMod 2 → ℂ :=
  (tagB k j w.val).toFn α β

theorem tagB_ne_P (k j n : ℕ) : tagB k j n ≠ .P := by
  unfold tagB
  split_ifs <;> decide

/-- At the end (`j = k`) the `|T⟩` wires are exactly `4k, …, 6k`. -/
theorem tagB_final_eq_T_iff (k n : ℕ) (hn : n < 4 * k + (2 * k + 1)) :
    tagB k k n = .T ↔ 4 * k ≤ n := by
  unfold tagB
  split_ifs <;>
    first
    | exact iff_of_true rfl (by omega)
    | exact iff_of_false (by decide) (by omega)

theorem tCount_ampB_final (α β : ℂ) (k : ℕ) : tCount (ampB α β k k) = 2 * k + 1 := by
  unfold tCount
  rw [Fin.sum_univ_add]
  have hL : ∀ i : Fin (4 * k),
      (if ampB α β k k (Fin.castAdd (2 * k + 1) i) = tAmp then 1 else 0) = 0 := by
    intro i
    rw [if_neg]
    unfold ampB
    rw [Amp.toFn_eq_tAmp_iff _ _ _ (tagB_ne_P _ _ _), tagB_final_eq_T_iff _ _ (Fin.castAdd _ i).isLt]
    simp only [Fin.val_castAdd]
    omega
  have hR : ∀ i : Fin (2 * k + 1),
      (if ampB α β k k (Fin.natAdd (4 * k) i) = tAmp then 1 else 0) = 1 := by
    intro i
    rw [if_pos]
    unfold ampB
    rw [Amp.toFn_eq_tAmp_iff _ _ _ (tagB_ne_P _ _ _), tagB_final_eq_T_iff _ _ (Fin.natAdd _ i).isLt]
    simp only [Fin.val_natAdd]
    omega
  simp only [hL, hR, Finset.sum_const_zero, Finset.sum_const, Finset.card_univ, Fintype.card_fin,
    smul_eq_mul, mul_one, zero_add]

/-! ### The start state -/

theorem tagA_zero (k n : ℕ) : tagA k 0 n = if n = 3 * k then .T else .P := by
  unfold tagA
  split_ifs <;> first | omega | rfl

/-- The start state is a wire permutation of `ψ^{⊗6k} ⊗ |T⟩`. -/
theorem stabRankP_start_le (α β : ℂ) (k : ℕ) :
    stabRankP 2 (mixVec (ampA α β k 0)) ≤ 2 * stabRankP 2 (psiVec α β (4 * k + 2 * k)) := by
  rw [stabRankP_mixVec_swap (M := 4 * k + 2 * k) ⟨3 * k, by omega⟩, mixVec_snoc]
  have h1 : (ampA α β k 0 ∘ Equiv.swap ⟨3 * k, by omega⟩ (Fin.last (4 * k + 2 * k)))
      (Fin.last (4 * k + 2 * k)) = tAmp := by
    simp only [Function.comp_apply, Equiv.swap_apply_right, ampA, tagA_zero, if_true]
    rfl
  have h2 : mixVec ((ampA α β k 0 ∘ Equiv.swap ⟨3 * k, by omega⟩ (Fin.last (4 * k + 2 * k)))
      ∘ Fin.castSucc) = psiVec α β (4 * k + 2 * k) := by
    unfold psiVec
    rw [powVecP_eq_mixVec]
    congr 1
    funext i
    have hlt := i.isLt
    simp only [Function.comp_apply, ampA, tagA_zero]
    by_cases hc : (Fin.castSucc i : Fin (4 * k + 2 * k + 1)) = ⟨3 * k, by omega⟩
    · rw [hc, Equiv.swap_apply_left, if_neg]
      · rfl
      · simp only [Fin.val_last]
        omega
    · rw [Equiv.swap_apply_of_ne_of_ne hc (Fin.castSucc_lt_last i).ne, if_neg]
      · rfl
      · intro h
        exact hc (Fin.ext h)
  rw [h1, h2, snocQubit_eq_tensorP]
  exact le_trans (stabRankP_tensor_le _ _)
    (le_trans (Nat.mul_le_mul_left _ stabRankP_magicT_one_le_two) (le_of_eq (mul_comm _ _)))

/-! ### The six-copy blocks -/

theorem xiAmp_apply {M : ℕ} (h : Fin M → ZMod 2 → ℂ) (p q r a b g w : Fin M) :
    xiAmp h p q r a b g w
      = if w = g then (fun _ => 1) else if w = b then (fun _ => 1) else if w = a then (fun _ => 1)
        else if w = r then (fun _ => 1) else if w = q then pt0 else if w = p then pt0 else h w := by
  simp [xiAmp, Function.update_apply]

/-- The amplitude at the six wires of block `j` before its block map. -/
theorem tagA_block (k j : ℕ) (hj : j < k) :
    tagA k j (3 * j) = .P ∧ tagA k j (3 * j + 1) = .P ∧ tagA k j (3 * j + 2) = .P
      ∧ tagA k j (4 * k + 1 + j) = .P ∧ tagA k j (5 * k + 1 + j) = .P
      ∧ tagA k j (3 * k + 1 + j) = .P := by
  unfold tagA
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩ <;> split_ifs <;> first | omega | rfl

/-- The six-copy block map on tags, as a function of the wire number. -/
def xiTag (k j n : ℕ) (t : Amp) : Amp :=
  if n = 3 * k + 1 + j then .O else if n = 5 * k + 1 + j then .O else if n = 4 * k + 1 + j then .O
  else if n = 3 * j + 2 then .O else if n = 3 * j + 1 then .Z else if n = 3 * j then .Z else t

theorem xiTag_tagA (k j n : ℕ) (hj : j < k) (hn : n < 4 * k + (2 * k + 1)) :
    xiTag k j n (tagA k j n) = tagA k (j + 1) n := by
  unfold xiTag
  split_ifs with h1 h2 h3 h4 h5 h6
  · rw [tagA, if_neg (by omega : ¬ n < 3 * (j + 1)), if_neg (by omega : ¬ n < 3 * k),
      if_neg (by omega : ¬ n = 3 * k), if_pos (by omega : n ≤ 3 * k + (j + 1))]
  · rw [tagA, if_neg (by omega : ¬ n < 3 * (j + 1)), if_neg (by omega : ¬ n < 3 * k),
      if_neg (by omega : ¬ n = 3 * k), if_neg (by omega : ¬ n ≤ 3 * k + (j + 1)),
      if_neg (by omega : ¬ n ≤ 4 * k), if_neg (by omega : ¬ n ≤ 4 * k + (j + 1)),
      if_neg (by omega : ¬ n ≤ 5 * k), if_pos (by omega : n ≤ 5 * k + (j + 1))]
  · rw [tagA, if_neg (by omega : ¬ n < 3 * (j + 1)), if_neg (by omega : ¬ n < 3 * k),
      if_neg (by omega : ¬ n = 3 * k), if_neg (by omega : ¬ n ≤ 3 * k + (j + 1)),
      if_neg (by omega : ¬ n ≤ 4 * k), if_pos (by omega : n ≤ 4 * k + (j + 1))]
  · rw [tagA, if_pos (by omega : n < 3 * (j + 1)), if_pos (by omega : n % 3 = 2)]
  · rw [tagA, if_pos (by omega : n < 3 * (j + 1)), if_neg (by omega : ¬ n % 3 = 2)]
  · rw [tagA, if_pos (by omega : n < 3 * (j + 1)), if_neg (by omega : ¬ n % 3 = 2)]
  · have e1 : (n < 3 * (j + 1)) = (n < 3 * j) := propext (by omega)
    have e2 : (n ≤ 3 * k + (j + 1)) = (n ≤ 3 * k + j) := propext (by omega)
    have e3 : (n ≤ 4 * k + (j + 1)) = (n ≤ 4 * k + j) := propext (by omega)
    have e4 : (n ≤ 5 * k + (j + 1)) = (n ≤ 5 * k + j) := propext (by omega)
    unfold tagA
    simp only [e1, e2, e3, e4]

theorem xiAmp_ampA_apply (α β : ℂ) (k j : ℕ) (hj : j < k) (w : Fin (4 * k + (2 * k + 1))) :
    xiAmp (ampA α β k j) ⟨3 * j, by omega⟩ ⟨3 * j + 1, by omega⟩ ⟨3 * j + 2, by omega⟩
        ⟨4 * k + 1 + j, by omega⟩ ⟨5 * k + 1 + j, by omega⟩ ⟨3 * k + 1 + j, by omega⟩ w
      = (xiTag k j w.val (tagA k j w.val)).toFn α β := by
  rw [xiAmp_apply]
  simp only [Fin.ext_iff]
  unfold xiTag
  split_ifs <;> rfl

/-- One six-copy block: the amplitudes are updated. -/
theorem xiAmp_ampA (α β : ℂ) (k j : ℕ) (hj : j < k) :
    xiAmp (ampA α β k j) ⟨3 * j, by omega⟩ ⟨3 * j + 1, by omega⟩ ⟨3 * j + 2, by omega⟩
        ⟨4 * k + 1 + j, by omega⟩ ⟨5 * k + 1 + j, by omega⟩ ⟨3 * k + 1 + j, by omega⟩
      = ampA α β k (j + 1) := by
  funext w
  rw [xiAmp_ampA_apply α β k j hj w, xiTag_tagA k j w.val hj w.isLt]
  rfl

theorem insert_triplesOf (k j : ℕ) (hj : j < k) :
    insert ((⟨4 * k + 1 + j, by omega⟩ : Fin (4 * k + (2 * k + 1))),
        (⟨5 * k + 1 + j, by omega⟩ : Fin (4 * k + (2 * k + 1))),
        (⟨3 * k + 1 + j, by omega⟩ : Fin (4 * k + (2 * k + 1)))) (triplesOf k fun i => i < j)
      = triplesOf k fun i => i < j + 1 := by
  ext t
  simp only [Finset.mem_insert, mem_triplesOf]
  constructor
  · rintro (rfl | ⟨i, hi, rfl⟩)
    · exact ⟨⟨j, hj⟩, Nat.lt_succ_self j, rfl⟩
    · exact ⟨i, by omega, rfl⟩
  · rintro ⟨i, hi, rfl⟩
    by_cases hij : i.val = j
    · left
      have : i = ⟨j, hj⟩ := Fin.ext hij
      subst this
      rfl
    · right
      exact ⟨i, by omega, rfl⟩

theorem triples_spec_xi (k j : ℕ) (hj : j < k) :
    ∀ t ∈ triplesOf k (fun i => i < j),
      (t.1 ≠ ⟨3 * j, by omega⟩ ∧ t.1 ≠ ⟨3 * j + 1, by omega⟩ ∧ t.1 ≠ ⟨3 * j + 2, by omega⟩
        ∧ t.1 ≠ ⟨4 * k + 1 + j, by omega⟩ ∧ t.1 ≠ ⟨5 * k + 1 + j, by omega⟩
        ∧ t.1 ≠ ⟨3 * k + 1 + j, by omega⟩)
      ∧ (t.2.1 ≠ ⟨3 * j, by omega⟩ ∧ t.2.1 ≠ ⟨3 * j + 1, by omega⟩ ∧ t.2.1 ≠ ⟨3 * j + 2, by omega⟩
        ∧ t.2.1 ≠ ⟨4 * k + 1 + j, by omega⟩ ∧ t.2.1 ≠ ⟨5 * k + 1 + j, by omega⟩
        ∧ t.2.1 ≠ ⟨3 * k + 1 + j, by omega⟩)
      ∧ (t.2.2 ≠ ⟨3 * j, by omega⟩ ∧ t.2.2 ≠ ⟨3 * j + 1, by omega⟩ ∧ t.2.2 ≠ ⟨3 * j + 2, by omega⟩
        ∧ t.2.2 ≠ ⟨4 * k + 1 + j, by omega⟩ ∧ t.2.2 ≠ ⟨5 * k + 1 + j, by omega⟩
        ∧ t.2.2 ≠ ⟨3 * k + 1 + j, by omega⟩) := by
  intro t ht
  obtain ⟨i, hi, rfl⟩ := mem_triplesOf.mp ht
  have hik := i.isLt
  simp only [blockTriple, Ne, Fin.mk.injEq]
  omega

/-- **The six-copy blocks, by induction.** -/
theorem stabRankP_phaseA (α β : ℂ) (hf : fpoly α β ≠ 0) (k : ℕ) :
    ∀ j, j ≤ k → stabRankP 2 (cczState (triplesOf k fun i => i < j) (ampA α β k j))
      ≤ stabRankP 2 (mixVec (ampA α β k 0)) := by
  intro j
  induction j with
  | zero =>
    intro _
    rw [triplesOf_congr (Q := fun _ => False) (fun i _ => by simp), triplesOf_false, cczState_empty]
  | succ j ih =>
    intro hj
    have hj' : j < k := hj
    refine le_trans ?_ (ih (Nat.le_of_lt hj'))
    have hb := tagA_block k j hj'
    have h := xiBlock_cczState (m := 4 * k + 2 * k) ⟨3 * j, by omega⟩ ⟨3 * j + 1, by omega⟩
      ⟨3 * j + 2, by omega⟩ ⟨4 * k + 1 + j, by omega⟩ ⟨5 * k + 1 + j, by omega⟩
      ⟨3 * k + 1 + j, by omega⟩
      (fin_ne _ _ (by omega)) (fin_ne _ _ (by omega)) (fin_ne _ _ (by omega))
      (fin_ne _ _ (by omega)) (fin_ne _ _ (by omega)) (fin_ne _ _ (by omega))
      (fin_ne _ _ (by omega)) (fin_ne _ _ (by omega)) (fin_ne _ _ (by omega))
      (fin_ne _ _ (by omega)) (fin_ne _ _ (by omega)) (fin_ne _ _ (by omega))
      (fin_ne _ _ (by omega)) (fin_ne _ _ (by omega)) (fin_ne _ _ (by omega))
      (triplesOf k fun i => i < j) (ampA α β k j) (triples_spec_xi k j hj') α β
      (by simp only [ampA, hb.1]; rfl) (by simp only [ampA, hb.2.1]; rfl)
      (by simp only [ampA, hb.2.2.1]; rfl)
      (by simp only [ampA, hb.2.2.2.1]; rfl)
      (by simp only [ampA, hb.2.2.2.2.1]; rfl)
      (by simp only [ampA, hb.2.2.2.2.2]; rfl)
    rw [xiAmp_ampA α β k j hj', insert_triplesOf k j hj'] at h
    rw [← stabRankP_smul _ hf, ← h]
    exact stabRankP_xiBlock_le _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

/-! ### The catalytic rounds -/

theorem roundAmp_apply {M : ℕ} (h : Fin M → ZMod 2 → ℂ) (a b g c w : Fin M) :
    roundAmp h a b g c w
      = if w = c then pt0 else if w = g then tAmp else if w = b then tAmp else if w = a then tAmp
        else h w := by
  simp [roundAmp, Function.update_apply]

theorem tagB_block (k j : ℕ) (hj : j < k) :
    tagB k j (4 * k + 1 + j) = .O ∧ tagB k j (5 * k + 1 + j) = .O ∧ tagB k j (3 * k + 1 + j) = .O
      ∧ tagB k j (3 * k + j) = .T := by
  unfold tagB
  refine ⟨?_, ?_, ?_, ?_⟩ <;> split_ifs <;> first | omega | rfl

/-- The round on tags, as a function of the wire number. -/
def roundTag (k j n : ℕ) (t : Amp) : Amp :=
  if n = 3 * k + j then .Z else if n = 3 * k + 1 + j then .T else if n = 5 * k + 1 + j then .T
  else if n = 4 * k + 1 + j then .T else t

theorem roundTag_tagB (k j n : ℕ) (hj : j < k) (hn : n < 4 * k + (2 * k + 1)) :
    roundTag k j n (tagB k j n) = tagB k (j + 1) n := by
  unfold roundTag
  split_ifs with h1 h2 h3 h4
  · subst h1; unfold tagB; split_ifs <;> first | omega | rfl
  · subst h2; unfold tagB; split_ifs <;> first | omega | rfl
  · subst h3; unfold tagB; split_ifs <;> first | omega | rfl
  · subst h4; unfold tagB; split_ifs <;> first | omega | rfl
  · have e1 : (n < 3 * k + (j + 1)) = (n < 3 * k + j) := propext (by omega)
    have e2 : (n = 3 * k + (j + 1)) = (n = 3 * k + j) := propext (by omega)
    have e3 : (n ≤ 4 * k + (j + 1)) = (n ≤ 4 * k + j) := propext (by omega)
    have e4 : (n ≤ 5 * k + (j + 1)) = (n ≤ 5 * k + j) := propext (by omega)
    unfold tagB
    simp only [e1, e2, e3, e4]

theorem roundAmp_ampB_apply (α β : ℂ) (k j : ℕ) (hj : j < k) (w : Fin (4 * k + (2 * k + 1))) :
    roundAmp (ampB α β k j) ⟨4 * k + 1 + j, by omega⟩ ⟨5 * k + 1 + j, by omega⟩
        ⟨3 * k + 1 + j, by omega⟩ ⟨3 * k + j, by omega⟩ w
      = (roundTag k j w.val (tagB k j w.val)).toFn α β := by
  rw [roundAmp_apply]
  simp only [Fin.ext_iff]
  unfold roundTag
  split_ifs <;> rfl

theorem roundAmp_ampB (α β : ℂ) (k j : ℕ) (hj : j < k) :
    roundAmp (ampB α β k j) ⟨4 * k + 1 + j, by omega⟩ ⟨5 * k + 1 + j, by omega⟩
        ⟨3 * k + 1 + j, by omega⟩ ⟨3 * k + j, by omega⟩
      = ampB α β k (j + 1) := by
  funext w
  rw [roundAmp_ampB_apply α β k j hj w, roundTag_tagB k j w.val hj w.isLt]
  rfl

theorem erase_triplesOf (k j : ℕ) (hj : j < k) :
    (triplesOf k fun i => j ≤ i).erase ((⟨4 * k + 1 + j, by omega⟩ : Fin (4 * k + (2 * k + 1))),
        (⟨5 * k + 1 + j, by omega⟩ : Fin (4 * k + (2 * k + 1))),
        (⟨3 * k + 1 + j, by omega⟩ : Fin (4 * k + (2 * k + 1))))
      = triplesOf k fun i => j + 1 ≤ i := by
  ext t
  simp only [Finset.mem_erase, mem_triplesOf]
  constructor
  · rintro ⟨hne, i, hi, rfl⟩
    refine ⟨i, ?_, rfl⟩
    have h2 : i.val ≠ j := by
      intro e
      have : i = ⟨j, hj⟩ := Fin.ext e
      subst this
      exact hne rfl
    omega
  · rintro ⟨i, hi, rfl⟩
    refine ⟨?_, i, by omega, rfl⟩
    intro e
    have h1 := blockTriple_injective k (e.trans (rfl : _ = blockTriple k ⟨j, hj⟩))
    have h2 : i.val = j := Fin.ext_iff.mp h1
    omega

theorem mem_triplesOf_block (k j : ℕ) (hj : j < k) :
    ((⟨4 * k + 1 + j, by omega⟩ : Fin (4 * k + (2 * k + 1))),
        (⟨5 * k + 1 + j, by omega⟩ : Fin (4 * k + (2 * k + 1))),
        (⟨3 * k + 1 + j, by omega⟩ : Fin (4 * k + (2 * k + 1)))) ∈ triplesOf k fun i => j ≤ i :=
  mem_triplesOf.mpr ⟨⟨j, hj⟩, le_rfl, rfl⟩

theorem triples_spec_round (k j : ℕ) (hj : j < k) :
    ∀ t ∈ triplesOf k (fun i => j ≤ i),
      t ≠ ((⟨4 * k + 1 + j, by omega⟩ : Fin (4 * k + (2 * k + 1))),
        (⟨5 * k + 1 + j, by omega⟩ : Fin (4 * k + (2 * k + 1))),
        (⟨3 * k + 1 + j, by omega⟩ : Fin (4 * k + (2 * k + 1)))) →
      (t.1 ≠ ⟨4 * k + 1 + j, by omega⟩ ∧ t.1 ≠ ⟨5 * k + 1 + j, by omega⟩
          ∧ t.1 ≠ ⟨3 * k + 1 + j, by omega⟩ ∧ t.1 ≠ ⟨3 * k + j, by omega⟩)
        ∧ (t.2.1 ≠ ⟨4 * k + 1 + j, by omega⟩ ∧ t.2.1 ≠ ⟨5 * k + 1 + j, by omega⟩
          ∧ t.2.1 ≠ ⟨3 * k + 1 + j, by omega⟩ ∧ t.2.1 ≠ ⟨3 * k + j, by omega⟩)
        ∧ (t.2.2 ≠ ⟨4 * k + 1 + j, by omega⟩ ∧ t.2.2 ≠ ⟨5 * k + 1 + j, by omega⟩
          ∧ t.2.2 ≠ ⟨3 * k + 1 + j, by omega⟩ ∧ t.2.2 ≠ ⟨3 * k + j, by omega⟩) := by
  intro t ht hne
  obtain ⟨i, hi, rfl⟩ := mem_triplesOf.mp ht
  have hik := i.isLt
  have hij : i.val ≠ j := by
    intro e
    have : i = ⟨j, hj⟩ := Fin.ext e
    subst this
    exact hne rfl
  simp only [blockTriple, Ne, Fin.mk.injEq]
  omega

/-- **The catalytic rounds, by induction.** -/
theorem stabRankP_phaseB (α β : ℂ) (k : ℕ) :
    ∀ j, j ≤ k → stabRankP 2 (cczState (triplesOf k fun i => j ≤ i) (ampB α β k j))
      ≤ stabRankP 2 (cczState (triplesOf k fun i => 0 ≤ i) (ampB α β k 0)) := by
  intro j
  induction j with
  | zero => intro _; exact le_rfl
  | succ j ih =>
    intro hj
    have hj' : j < k := hj
    refine le_trans ?_ (ih (Nat.le_of_lt hj'))
    have hb := tagB_block k j hj'
    have h := round_cczState (m := 4 * k + 2 * k) ⟨4 * k + 1 + j, by omega⟩ ⟨5 * k + 1 + j, by omega⟩
      ⟨3 * k + 1 + j, by omega⟩ ⟨3 * k + j, by omega⟩
      (fin_ne _ _ (by omega)) (fin_ne _ _ (by omega)) (fin_ne _ _ (by omega))
      (fin_ne _ _ (by omega)) (fin_ne _ _ (by omega)) (fin_ne _ _ (by omega))
      (triplesOf k fun i => j ≤ i) (ampB α β k j) (mem_triplesOf_block k j hj')
      (triples_spec_round k j hj') (by simp only [ampB, hb.1]; rfl)
      (by simp only [ampB, hb.2.1]; rfl) (by simp only [ampB, hb.2.2.1]; rfl)
      (by simp only [ampB, hb.2.2.2]; rfl)
    rw [roundAmp_ampB α β k j hj', erase_triplesOf k j hj'] at h
    rw [← stabRankP_smul _ two_ne_zero, ← h]
    exact stabRankP_round_le _ _ _ _ _ _ _ _ _ _ _

/-! ### Assembly -/

theorem tagB_zero_eq_tagA (k n : ℕ) (hn : n < 4 * k + (2 * k + 1)) : tagB k 0 n = tagA k k n := by
  unfold tagB tagA
  split_ifs <;> first | omega | rfl

theorem ampB_zero_eq_ampA (α β : ℂ) (k : ℕ) : ampB α β k 0 = ampA α β k k := by
  funext w
  simp only [ampB, ampA, tagB_zero_eq_tagA k w.val w.isLt]

/-- **The converse transfer.** -/
theorem converse_transfer (α β : ℂ) (hf : fpoly α β ≠ 0) (k : ℕ) :
    stabRankP 2 (magicT (2 * k + 1)) ≤ 2 * stabRankP 2 (psiVec α β (6 * k)) := by
  rw [show 6 * k = 4 * k + 2 * k by ring]
  -- the end state
  have hfin : stabRankP 2 (magicT (2 * k + 1))
      = stabRankP 2 (cczState (triplesOf k fun i => k ≤ i) (ampB α β k k)) := by
    rw [triplesOf_congr (Q := fun _ => False) (fun i hi => by simp only [iff_false]; omega),
      triplesOf_false, cczState_empty, stabRankP_mixVec_eq_magicT (ampB α β k k) ?_,
      tCount_ampB_final]
    intro w
    exact Amp.toFn_stab_or α β _ (tagB_ne_P _ _ _)
  -- the link between the two phases
  have hlink : cczState (triplesOf k fun i => 0 ≤ i) (ampB α β k 0)
      = cczState (triplesOf k fun i => i < k) (ampA α β k k) := by
    rw [ampB_zero_eq_ampA α β k,
      triplesOf_congr (Q := fun i => i < k) (fun i hi => by simp only [Nat.zero_le, true_iff]; omega)]
  calc stabRankP 2 (magicT (2 * k + 1))
      = stabRankP 2 (cczState (triplesOf k fun i => k ≤ i) (ampB α β k k)) := hfin
    _ ≤ stabRankP 2 (cczState (triplesOf k fun i => 0 ≤ i) (ampB α β k 0)) :=
        stabRankP_phaseB α β k k le_rfl
    _ = stabRankP 2 (cczState (triplesOf k fun i => i < k) (ampA α β k k)) := by rw [hlink]
    _ ≤ stabRankP 2 (mixVec (ampA α β k 0)) := stabRankP_phaseA α β hf k k le_rfl
    _ ≤ 2 * stabRankP 2 (psiVec α β (4 * k + 2 * k)) := stabRankP_start_le α β k

end StabRank
