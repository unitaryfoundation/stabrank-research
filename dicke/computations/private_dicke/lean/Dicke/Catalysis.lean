/-
One catalytic round of the converse transfer (Note 1b, Lemma 7): a CCZ state
on the wires `a, b, g` and the catalyst `|T⟩ = |0⟩ + ω|1⟩` on the wire `c`
are turned into `|T⟩` on `a, b, g` and `|0⟩` on `c` by the postselected
Clifford map

  `S³_c, √2 H_g, S³_g, √2 H_g, CNOT(g,b), CNOT(g,a), CNOT(a,g), CNOT(b,g),
   CNOT(g,c), project c onto 0, CNOT(b,g), CNOT(a,g), S_a, S_b`

(`round a b g c`), with the scalar `2` from the two unnormalized Hadamards.
The catalyst wire is kept (projected onto `|0⟩`) rather than deleted, so the
round acts on any four distinct wires of a register and the other wires are
spectators.

`round_core` is the identity on the four active wires (a 16-case check), and
`round_cczState` is the general form on a `cczState B h`: the triple
`(a, b, g) ∈ B` is removed, `h` becomes `tAmp` on `a, b, g` and `pt0` on
`c`, provided the other triples of `B` avoid the four active wires. The
spectator factor passes through the round by the `dmul` lemmas of
`Spectator.lean`.

`stabRankP_magicT_three_le`: `χ(|T⟩^{⊗3}) ≤ 2 χ(CCZ)`, with `cczVec` the CCZ
state on three wires, the `k = 1` instance of the first two inequalities of
the converse-transfer chain.
-/
import Dicke.Spectator

namespace StabRank

open Stabilizer

/-! ### The round -/

/-- One catalytic round on the wires `a, b, g` (CCZ state) and `c`
    (catalyst), innermost gate first. -/
noncomputable def round {m : ℕ} (a b g c : Fin (m + 1)) (hab : a ≠ b) (hag : a ≠ g) (hac : a ≠ c)
    (hbg : b ≠ g) (hbc : b ≠ c) (hgc : g ≠ c) (v : Fin (2 ^ (m + 1)) → ℂ) :
    Fin (2 ^ (m + 1)) → ℂ :=
  sgate b 1 (sgate a 1 (cnot a g hag (cnot b g hbg (zproj c 0 (cnot g c hgc (cnot b g hbg
    (cnot a g hag (cnot g a hag.symm (cnot g b hbg.symm (had g (sgate g 3 (had g
      (sgate c 3 v)))))))))))))

theorem stabRankP_round_le {m : ℕ} (a b g c : Fin (m + 1)) (hab : a ≠ b) (hag : a ≠ g)
    (hac : a ≠ c) (hbg : b ≠ g) (hbc : b ≠ c) (hgc : g ≠ c) (v : Fin (2 ^ (m + 1)) → ℂ) :
    stabRankP 2 (round a b g c hab hag hac hbg hbc hgc v) ≤ stabRankP 2 v := by
  unfold round
  refine le_trans (stabRankP_sgate_le _ _ _) ?_
  refine le_trans (stabRankP_sgate_le _ _ _) ?_
  refine le_trans (stabRankP_cnot_eq _ _ _ _).le ?_
  refine le_trans (stabRankP_cnot_eq _ _ _ _).le ?_
  refine le_trans (stabRankP_zproj_le _ _ _) ?_
  refine le_trans (stabRankP_cnot_eq _ _ _ _).le ?_
  refine le_trans (stabRankP_cnot_eq _ _ _ _).le ?_
  refine le_trans (stabRankP_cnot_eq _ _ _ _).le ?_
  refine le_trans (stabRankP_cnot_eq _ _ _ _).le ?_
  refine le_trans (stabRankP_cnot_eq _ _ _ _).le ?_
  refine le_trans (stabRankP_had_le _ _) ?_
  refine le_trans (stabRankP_sgate_le _ _ _) ?_
  refine le_trans (stabRankP_had_le _ _) ?_
  exact stabRankP_sgate_le _ _ _

/-- Spectator factors pass through the round. -/
theorem round_dmul {m : ℕ} (a b g c : Fin (m + 1)) (hab : a ≠ b) (hag : a ≠ g) (hac : a ≠ c)
    (hbg : b ≠ g) (hbc : b ≠ c) (hgc : g ≠ c) {D : (Fin (m + 1) → ZMod 2) → ℂ}
    (hDa : Spectator D a) (hDb : Spectator D b) (hDg : Spectator D g) (hDc : Spectator D c)
    (v : Fin (2 ^ (m + 1)) → ℂ) :
    round a b g c hab hag hac hbg hbc hgc (dmul D v) = dmul D (round a b g c hab hag hac hbg hbc hgc v) := by
  unfold round
  simp only [sgate_dmul, zproj_dmul, had_dmul _ hDg, cnot_dmul _ _ _ hDa, cnot_dmul _ _ _ hDb,
    cnot_dmul _ _ _ hDg, cnot_dmul _ _ _ hDc]

/-! ### The core identity on the four active wires -/

theorem zmod2_one_add_one' : (1 : ZMod 2) + 1 = 0 := by decide

/-- **The core of the round**: `CCZ_{abg} ⊗ |T⟩_c ↦ 2 |T⟩_a |T⟩_b |T⟩_g |0⟩_c`. -/
theorem round_core {m : ℕ} (a b g c : Fin (m + 1)) (hab : a ≠ b) (hag : a ≠ g) (hac : a ≠ c)
    (hbg : b ≠ g) (hbc : b ≠ c) (hgc : g ≠ c) :
    round a b g c hab hag hac hbg hbc hgc
        (fun idx => cczPhase (a, b, g) (digitsP 2 (m + 1) idx) * tAmp (digitsP 2 (m + 1) idx c))
      = (2 : ℂ) • fun idx => tAmp (digitsP 2 (m + 1) idx a) * tAmp (digitsP 2 (m + 1) idx b)
          * tAmp (digitsP 2 (m + 1) idx g) * pt0 (digitsP 2 (m + 1) idx c) := by
  funext idx
  obtain ⟨y, rfl⟩ := (digitsP 2 (m + 1)).symm.surjective idx
  unfold round
  simp only [sgate_apply, cnot_apply, zproj_apply, had_apply, Pi.smul_apply, smul_eq_mul,
    Equiv.apply_symm_apply, Pi.add_apply, Pi.single_apply, Function.update_apply,
    hab, hag, hac, hbg, hbc, hgc, hab.symm, hag.symm, hac.symm, hbg.symm, hbc.symm, hgc.symm,
    if_true, if_false, add_zero, cczPhase, tAmp, pt0]
  rw [zeta_two_eq_omega8_sq]
  rcases zmod2_cases (y a) with hα | hα <;>
  rcases zmod2_cases (y b) with hβ | hβ <;>
  rcases zmod2_cases (y g) with hγ | hγ <;>
  rcases zmod2_cases (y c) with hδ | hδ <;>
  simp only [hα, hβ, hγ, hδ, zmod2_one_add_one', add_zero, zero_add, mul_one, mul_zero, one_mul,
    zmod2_val_zero, zmod2_val_one, pow_zero, pow_one, if_true, if_false, one_ne_zero] <;>
  ring_nf <;>
  simp only [omega8_pow_reduce, omega8_pow_five, Nat.reduceSub, Nat.reduceLeDiff] <;>
  ring

/-! ### The round on a `cczState` -/

/-- The four active wires removed from the set of all wires. -/
def erase4 {M : ℕ} (a b g c : Fin M) : Finset (Fin M) :=
  (((Finset.univ.erase a).erase b).erase g).erase c

theorem mem_erase4 {M : ℕ} {a b g c w : Fin M} :
    w ∈ erase4 a b g c ↔ w ≠ c ∧ w ≠ g ∧ w ≠ b ∧ w ≠ a := by
  simp [erase4]

/-- A `cczState` with the amplitude of four wires split off. -/
theorem cczState_split4 {M : ℕ} (B : Finset (Fin M × Fin M × Fin M)) (h : Fin M → ZMod 2 → ℂ)
    (a b g c : Fin M) (hab : a ≠ b) (hag : a ≠ g) (hac : a ≠ c) (hbg : b ≠ g) (hbc : b ≠ c)
    (hgc : g ≠ c) :
    cczState B h
      = dmul (fun x => (∏ t ∈ B, cczPhase t x) * ∏ w ∈ erase4 a b g c, h w (x w))
          (fun idx => h a (digitsP 2 M idx a) * h b (digitsP 2 M idx b) * h g (digitsP 2 M idx g)
            * h c (digitsP 2 M idx c)) := by
  funext idx
  simp only [cczState, dmul]
  rw [prod_split1 _ a, prod_erase_split _ _ (Finset.mem_erase.mpr ⟨hab.symm, Finset.mem_univ b⟩),
    prod_erase_split _ _ (Finset.mem_erase.mpr ⟨hbg.symm,
      Finset.mem_erase.mpr ⟨hag.symm, Finset.mem_univ g⟩⟩),
    prod_erase_split _ _ (Finset.mem_erase.mpr ⟨hgc.symm, Finset.mem_erase.mpr ⟨hbc.symm,
      Finset.mem_erase.mpr ⟨hac.symm, Finset.mem_univ c⟩⟩⟩)]
  unfold erase4
  ring

theorem dmul_mul_left {M : ℕ} (d e : (Fin M → ZMod 2) → ℂ) (v : Fin (2 ^ M) → ℂ) :
    dmul (fun x => e x * d x) v = dmul d (fun idx => e (digitsP 2 M idx) * v idx) := by
  funext idx
  simp only [dmul]
  ring

/-- The amplitudes after the round: `|T⟩` on `a, b, g`, `|0⟩` on `c`. -/
noncomputable def roundAmp {M : ℕ} (h : Fin M → ZMod 2 → ℂ) (a b g c : Fin M) :
    Fin M → ZMod 2 → ℂ :=
  Function.update (Function.update (Function.update (Function.update h a tAmp) b tAmp) g tAmp) c pt0

theorem roundAmp_of_ne {M : ℕ} (h : Fin M → ZMod 2 → ℂ) (a b g c w : Fin M) (hwa : w ≠ a)
    (hwb : w ≠ b) (hwg : w ≠ g) (hwc : w ≠ c) : roundAmp h a b g c w = h w := by
  simp [roundAmp, Function.update_of_ne hwa, Function.update_of_ne hwb, Function.update_of_ne hwg,
    Function.update_of_ne hwc]

/-- **The round on a CCZ-block state.** -/
theorem round_cczState {m : ℕ} (a b g c : Fin (m + 1)) (hab : a ≠ b) (hag : a ≠ g) (hac : a ≠ c)
    (hbg : b ≠ g) (hbc : b ≠ c) (hgc : g ≠ c) (B : Finset (Fin (m + 1) × Fin (m + 1) × Fin (m + 1)))
    (h : Fin (m + 1) → ZMod 2 → ℂ) (hB : (a, b, g) ∈ B)
    (hspec : ∀ t ∈ B, t ≠ (a, b, g) →
      (t.1 ≠ a ∧ t.1 ≠ b ∧ t.1 ≠ g ∧ t.1 ≠ c) ∧ (t.2.1 ≠ a ∧ t.2.1 ≠ b ∧ t.2.1 ≠ g ∧ t.2.1 ≠ c)
        ∧ (t.2.2 ≠ a ∧ t.2.2 ≠ b ∧ t.2.2 ≠ g ∧ t.2.2 ≠ c))
    (ha : h a = fun _ => 1) (hb : h b = fun _ => 1) (hg : h g = fun _ => 1) (hc : h c = tAmp) :
    round a b g c hab hag hac hbg hbc hgc (cczState B h)
      = (2 : ℂ) • cczState (B.erase (a, b, g)) (roundAmp h a b g c) := by
  -- the spectator factor
  set D : (Fin (m + 1) → ZMod 2) → ℂ :=
    fun x => (∏ t ∈ B.erase (a, b, g), cczPhase t x) * ∏ w ∈ erase4 a b g c, h w (x w) with hD
  have hDspec : ∀ i, (i = a ∨ i = b ∨ i = g ∨ i = c) → Spectator D i := by
    intro i hi
    refine Spectator.mul (Spectator.prod _ _ fun t ht => ?_) (spectator_prod_amp h _ ?_)
    · rw [Finset.mem_erase] at ht
      obtain ⟨h1, h2, h3⟩ := hspec t ht.2 ht.1
      refine spectator_cczPhase t ?_ ?_ ?_ <;>
      rcases hi with rfl | rfl | rfl | rfl <;> tauto
    · rw [mem_erase4]
      rcases hi with rfl | rfl | rfl | rfl <;> tauto
  -- the input
  have e1 : cczState B h = dmul D (fun idx => cczPhase (a, b, g) (digitsP 2 (m + 1) idx)
      * tAmp (digitsP 2 (m + 1) idx c)) := by
    rw [cczState_split4 B h a b g c hab hag hac hbg hbc hgc, ← dmul_mul_left]
    funext idx
    simp only [dmul, hD, ha, hb, hg, hc]
    rw [← Finset.mul_prod_erase B _ hB]
    ring
  -- the output
  have e2 : cczState (B.erase (a, b, g)) (roundAmp h a b g c)
      = dmul D (fun idx => tAmp (digitsP 2 (m + 1) idx a) * tAmp (digitsP 2 (m + 1) idx b)
          * tAmp (digitsP 2 (m + 1) idx g) * pt0 (digitsP 2 (m + 1) idx c)) := by
    rw [cczState_split4 _ _ a b g c hab hag hac hbg hbc hgc]
    have hP : (fun x => (∏ t ∈ B.erase (a, b, g), cczPhase t x)
        * ∏ w ∈ erase4 a b g c, roundAmp h a b g c w (x w)) = D := by
      funext x
      simp only [hD]
      congr 1
      refine Finset.prod_congr rfl fun w hw => ?_
      rw [mem_erase4] at hw
      rw [roundAmp_of_ne h a b g c w hw.2.2.2 hw.2.2.1 hw.2.1 hw.1]
    rw [hP]
    congr 1
    funext idx
    simp [roundAmp, hab, hag, hac, hbg, hbc, hgc]
  rw [e1, e2, round_dmul a b g c hab hag hac hbg hbc hgc (hDspec a (Or.inl rfl))
    (hDspec b (Or.inr (Or.inl rfl))) (hDspec g (Or.inr (Or.inr (Or.inl rfl))))
    (hDspec c (Or.inr (Or.inr (Or.inr rfl)))), round_core, dmul_smul]

/-! ### The CCZ state and the `k = 1` instance -/

/-- The CCZ state `Σ_x (-1)^(x₀ x₁ x₂) |x⟩` on three wires. -/
noncomputable def cczVec : Fin (2 ^ 3) → ℂ :=
  cczState {((0 : Fin 3), (1 : Fin 3), (2 : Fin 3))} (fun _ _ => 1)

theorem cczVec_apply (x : Fin 3 → ZMod 2) :
    cczVec ((digitsP 2 3).symm x) = (-1) ^ ((x 0).val * (x 1).val * (x 2).val) := by
  rw [cczVec, cczState_apply]
  simp [cczPhase]

/-- `χ(|T⟩) ≤ 2`. -/
theorem stabRankP_magicT_one_le_two : stabRankP 2 (magicT 1) ≤ 2 := by
  refine stabRankP_le_of_terms 2 ![powVecP 2 (fun u => if u = 0 then (1 : ℂ) else 0) 1,
    powVecP 2 (fun u => if u = 1 then (1 : ℂ) else 0) 1] ![1, omega8] ?_ ?_
  · intro j
    fin_cases j
    · exact isStabP_powVecP_one_point 0
    · exact isStabP_powVecP_one_point 1
  · funext idx
    simp only [magicT, powVecP, Fin.prod_univ_one, Fin.sum_univ_two, Pi.add_apply, Pi.smul_apply,
      smul_eq_mul, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_fin_one, tAmp]
    rcases zmod2_cases (digitsP 2 1 idx 0) with h | h <;> simp [h, zmod2_val_one]

/-- The round on four wires turns `CCZ ⊗ |T⟩` into `2 |T⟩^{⊗3} ⊗ |0⟩`. -/
theorem round_cczVec :
    round (0 : Fin 4) 1 2 3 (by decide) (by decide) (by decide) (by decide) (by decide) (by decide)
        (snocQubit 2 tAmp cczVec)
      = (2 : ℂ) • snocQubit 2 pt0 (magicT 3) := by
  unfold cczVec
  rw [cczState_snocQubit, round_cczState]
  · congr 1
    have hB : ((({((0 : Fin 3), (1 : Fin 3), (2 : Fin 3))} : Finset _).map (castSuccTriple 3)).erase
        ((0 : Fin 4), (1 : Fin 4), (2 : Fin 4))) = ∅ := by decide
    rw [hB, cczState_empty]
    have hm : magicT 3 = cczState ∅ (fun _ => tAmp) := by
      rw [cczState_empty]
      rfl
    rw [hm, cczState_snocQubit, Finset.map_empty, cczState_empty]
    congr 1
    funext w
    fin_cases w <;> rfl
  · decide
  · decide
  · rfl
  · rfl
  · rfl
  · rfl

/-- **Catalysis, `k = 1`**: `χ(|T⟩^{⊗3}) ≤ χ(CCZ ⊗ |T⟩) ≤ 2 χ(CCZ)`. -/
theorem stabRankP_magicT_three_le_tensor :
    stabRankP 2 (magicT 3) ≤ stabRankP 2 (tensorP 2 cczVec (magicT 1)) := by
  have h1 : tensorP 2 (n := 3) (m := 1) cczVec (magicT 1) = snocQubit 2 tAmp cczVec := by
    unfold magicT
    rw [tensorP_powVecP_succ, tensorP_powVecP_zero]
  rw [h1, ← stabRankP_snocQubit_eq isStabP_pt0 (magicT 3), ← stabRankP_smul _ two_ne_zero,
    ← round_cczVec]
  exact stabRankP_round_le _ _ _ _ _ _ _ _ _ _ _

theorem stabRankP_magicT_three_le : stabRankP 2 (magicT 3) ≤ 2 * stabRankP 2 cczVec :=
  le_trans stabRankP_magicT_three_le_tensor
    (le_trans (stabRankP_tensor_le _ _)
      (le_trans (Nat.mul_le_mul_left _ stabRankP_magicT_one_le_two) (le_of_eq (mul_comm _ _))))

end StabRank
