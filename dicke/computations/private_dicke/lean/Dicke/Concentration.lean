/-
The six-copy concentration of the converse transfer (Note 1b, Lemmas 4 to 6):
six copies of a single-qubit state `ψ = α|0⟩ + β|1⟩` on the wires
`p, q, r, a, b, g` are sent by a postselected Clifford map to
`f(α, β) · CCZ_{abg} ⊗ |0⟩_p |0⟩_q (|0⟩ + |1⟩)_r`, with `f(α, β) = αβ(α⁴ - β⁴)`.

The map `xiBlock` is, innermost first (`parC` is the five `CNOT`s onto `r`
from the other wires, `flipD` the five `CNOT`s from `r` onto the other
wires):

  `parC, project r onto 1, parC`                 `= (1 - Z^{⊗6})/2`
  `flipD, S²_r, 1 + X_r, S²_r, flipD`            `= 1 - X^{⊗6}`
  `project p onto 0, project q onto 0, 1 + X_r`  (restrictions and erasure)
  `CNOT(a,b), CNOT(a,g), √2 H_a`                 (the sector to the CCZ state)

so the Pauli projectors onto the `X^{⊗6} = Z^{⊗6} = -1` sector are realized
by conjugating the one-wire projectors of `WireOps.lean` with `CNOT` words,
and every step has a rank bound. The scalar is `f(α, β)` (the note's
`f/(2√2)` with the normalizations `1/2`, `1/2`, `1/2`, `1/√2` removed).

`xi_core` is the identity on the six active wires (a 64-case check with
symbolic `α, β`), `xiBlock_cczState` the form on a `cczState B h` with
spectators (the triple `(a, b, g)` is inserted into `B`, `h` becomes `pt0`
on `p, q` and `1` on `r, a, b, g`), and `stabRankP_cczVec_le` the `k = 1`
instance `χ(CCZ) ≤ χ(ψ^{⊗6})` for `f(α, β) ≠ 0`.
-/
import Dicke.Catalysis

namespace StabRank

open Stabilizer

/-! ### The single-qubit state and `f` -/

/-- The amplitude `α|0⟩ + β|1⟩`. -/
noncomputable def psiAmp (α β : ℂ) (u : ZMod 2) : ℂ := if u = 0 then α else β

/-- `ψ^{⊗m}`. -/
noncomputable def psiVec (α β : ℂ) (m : ℕ) : Fin (2 ^ m) → ℂ := powVecP 2 (psiAmp α β) m

/-- `f(α, β) = αβ(α⁴ - β⁴)`, zero exactly on the stabilizer states. -/
noncomputable def fpoly (α β : ℂ) : ℂ := α * β * (α ^ 4 - β ^ 4)

/-! ### The block map -/

/-- The five `CNOT`s onto `r`. -/
noncomputable def parC {m : ℕ} (p q r a b g : Fin (m + 1)) (hpr : p ≠ r) (hqr : q ≠ r) (har : a ≠ r)
    (hbr : b ≠ r) (hgr : g ≠ r) (v : Fin (2 ^ (m + 1)) → ℂ) : Fin (2 ^ (m + 1)) → ℂ :=
  cnot p r hpr (cnot q r hqr (cnot a r har (cnot b r hbr (cnot g r hgr v))))

/-- The five `CNOT`s from `r`. -/
noncomputable def flipD {m : ℕ} (p q r a b g : Fin (m + 1)) (hpr : p ≠ r) (hqr : q ≠ r) (har : a ≠ r)
    (hbr : b ≠ r) (hgr : g ≠ r) (v : Fin (2 ^ (m + 1)) → ℂ) : Fin (2 ^ (m + 1)) → ℂ :=
  cnot r p hpr.symm (cnot r q hqr.symm (cnot r a har.symm (cnot r b hbr.symm (cnot r g hgr.symm v))))

/-- The six-copy block map on the wires `p, q, r` (restricted, restricted,
    erased) and `a, b, g` (the CCZ triple). -/
noncomputable def xiBlock {m : ℕ} (p q r a b g : Fin (m + 1)) (hpq : p ≠ q) (hpr : p ≠ r) (hpa : p ≠ a)
    (hpb : p ≠ b) (hpg : p ≠ g) (hqr : q ≠ r) (hqa : q ≠ a) (hqb : q ≠ b) (hqg : q ≠ g) (har : a ≠ r)
    (hbr : b ≠ r) (hgr : g ≠ r) (hab : a ≠ b) (hag : a ≠ g) (hbg : b ≠ g)
    (v : Fin (2 ^ (m + 1)) → ℂ) : Fin (2 ^ (m + 1)) → ℂ :=
  had a (cnot a g hag (cnot a b hab (xproj r (zproj q 0 (zproj p 0
    (flipD p q r a b g hpr hqr har hbr hgr (sgate r 2 (xproj r (sgate r 2
      (flipD p q r a b g hpr hqr har hbr hgr
        (parC p q r a b g hpr hqr har hbr hgr (zproj r 1
          (parC p q r a b g hpr hqr har hbr hgr v)))))))))))))

theorem stabRankP_parC_le {m : ℕ} (p q r a b g : Fin (m + 1)) (hpr : p ≠ r) (hqr : q ≠ r)
    (har : a ≠ r) (hbr : b ≠ r) (hgr : g ≠ r) (v : Fin (2 ^ (m + 1)) → ℂ) :
    stabRankP 2 (parC p q r a b g hpr hqr har hbr hgr v) = stabRankP 2 v := by
  unfold parC
  rw [stabRankP_cnot_eq, stabRankP_cnot_eq, stabRankP_cnot_eq, stabRankP_cnot_eq, stabRankP_cnot_eq]

theorem stabRankP_flipD_le {m : ℕ} (p q r a b g : Fin (m + 1)) (hpr : p ≠ r) (hqr : q ≠ r)
    (har : a ≠ r) (hbr : b ≠ r) (hgr : g ≠ r) (v : Fin (2 ^ (m + 1)) → ℂ) :
    stabRankP 2 (flipD p q r a b g hpr hqr har hbr hgr v) = stabRankP 2 v := by
  unfold flipD
  rw [stabRankP_cnot_eq, stabRankP_cnot_eq, stabRankP_cnot_eq, stabRankP_cnot_eq, stabRankP_cnot_eq]

theorem stabRankP_xiBlock_le {m : ℕ} (p q r a b g : Fin (m + 1)) (hpq : p ≠ q) (hpr : p ≠ r)
    (hpa : p ≠ a) (hpb : p ≠ b) (hpg : p ≠ g) (hqr : q ≠ r) (hqa : q ≠ a) (hqb : q ≠ b) (hqg : q ≠ g)
    (har : a ≠ r) (hbr : b ≠ r) (hgr : g ≠ r) (hab : a ≠ b) (hag : a ≠ g) (hbg : b ≠ g)
    (v : Fin (2 ^ (m + 1)) → ℂ) :
    stabRankP 2 (xiBlock p q r a b g hpq hpr hpa hpb hpg hqr hqa hqb hqg har hbr hgr hab hag hbg v)
      ≤ stabRankP 2 v := by
  unfold xiBlock
  refine le_trans (stabRankP_had_le _ _) ?_
  refine le_trans (stabRankP_cnot_eq _ _ _ _).le ?_
  refine le_trans (stabRankP_cnot_eq _ _ _ _).le ?_
  refine le_trans (stabRankP_xproj_le _ _) ?_
  refine le_trans (stabRankP_zproj_le _ _ _) ?_
  refine le_trans (stabRankP_zproj_le _ _ _) ?_
  refine le_trans (stabRankP_flipD_le _ _ _ _ _ _ _ _ _ _ _ _).le ?_
  refine le_trans (stabRankP_sgate_le _ _ _) ?_
  refine le_trans (stabRankP_xproj_le _ _) ?_
  refine le_trans (stabRankP_sgate_le _ _ _) ?_
  refine le_trans (stabRankP_flipD_le _ _ _ _ _ _ _ _ _ _ _ _).le ?_
  refine le_trans (stabRankP_parC_le _ _ _ _ _ _ _ _ _ _ _ _).le ?_
  refine le_trans (stabRankP_zproj_le _ _ _) ?_
  exact (stabRankP_parC_le _ _ _ _ _ _ _ _ _ _ _ _).le

/-- Spectator factors pass through the block map. -/
theorem xiBlock_dmul {m : ℕ} (p q r a b g : Fin (m + 1)) (hpq : p ≠ q) (hpr : p ≠ r)
    (hpa : p ≠ a) (hpb : p ≠ b) (hpg : p ≠ g) (hqr : q ≠ r) (hqa : q ≠ a) (hqb : q ≠ b) (hqg : q ≠ g)
    (har : a ≠ r) (hbr : b ≠ r) (hgr : g ≠ r) (hab : a ≠ b) (hag : a ≠ g) (hbg : b ≠ g)
    {D : (Fin (m + 1) → ZMod 2) → ℂ} (hDp : Spectator D p) (hDq : Spectator D q)
    (hDr : Spectator D r) (hDa : Spectator D a) (hDb : Spectator D b) (hDg : Spectator D g)
    (v : Fin (2 ^ (m + 1)) → ℂ) :
    xiBlock p q r a b g hpq hpr hpa hpb hpg hqr hqa hqb hqg har hbr hgr hab hag hbg (dmul D v)
      = dmul D (xiBlock p q r a b g hpq hpr hpa hpb hpg hqr hqa hqb hqg har hbr hgr hab hag hbg v) := by
  unfold xiBlock parC flipD
  simp only [sgate_dmul, zproj_dmul, had_dmul _ hDa, xproj_dmul _ hDr, cnot_dmul _ _ _ hDp,
    cnot_dmul _ _ _ hDq, cnot_dmul _ _ _ hDr, cnot_dmul _ _ _ hDa, cnot_dmul _ _ _ hDb,
    cnot_dmul _ _ _ hDg]

/-! ### The two Pauli projectors as conjugates of one-wire projectors -/

/-- `(1 - Z^{⊗6})/2` on the six wires: keep the strings of odd parity. -/
noncomputable def oddProj6 {M : ℕ} (p q r a b g : Fin M) (v : Fin (2 ^ M) → ℂ) : Fin (2 ^ M) → ℂ :=
  fun idx => if digitsP 2 M idx r + digitsP 2 M idx p + digitsP 2 M idx q + digitsP 2 M idx a
      + digitsP 2 M idx b + digitsP 2 M idx g = 1 then v idx else 0

/-- `1 - X^{⊗6}` on the six wires. -/
noncomputable def xflip6 {M : ℕ} (p q r a b g : Fin M) (v : Fin (2 ^ M) → ℂ) : Fin (2 ^ M) → ℂ :=
  fun idx => v idx - v ((digitsP 2 M).symm (digitsP 2 M idx + Pi.single p 1 + Pi.single q 1
    + Pi.single a 1 + Pi.single b 1 + Pi.single g 1 + Pi.single r 1))

theorem cancel_singles_r {M : ℕ} (y : Fin M → ZMod 2) (p q r a b g : Fin M) :
    y + Pi.single r (y p) + Pi.single r (y q) + Pi.single r (y a) + Pi.single r (y b)
        + Pi.single r (y g) + Pi.single r (y p) + Pi.single r (y q) + Pi.single r (y a)
        + Pi.single r (y b) + Pi.single r (y g) = y := by
  have key : ∀ t u1 u2 u3 u4 u5 : ZMod 2,
      t + u1 + u2 + u3 + u4 + u5 + u1 + u2 + u3 + u4 + u5 = t := by decide
  funext w
  simp only [Pi.add_apply, Pi.single_apply]
  split_ifs
  · exact key _ _ _ _ _ _
  · simp

theorem cancel_singles_from_r {M : ℕ} (y : Fin M → ZMod 2) (p q a b g : Fin M) (u : ZMod 2) :
    y + Pi.single p u + Pi.single q u + Pi.single a u + Pi.single b u + Pi.single g u
        + Pi.single p u + Pi.single q u + Pi.single a u + Pi.single b u + Pi.single g u = y := by
  funext w
  simp only [Pi.add_apply, Pi.single_apply]
  split_ifs <;> (generalize y w = t; revert t u; decide)

theorem flip_singles_from_r {M : ℕ} (y : Fin M → ZMod 2) (p q r a b g : Fin M) (hpr : p ≠ r)
    (hqr : q ≠ r) (har : a ≠ r) (hbr : b ≠ r) (hgr : g ≠ r) (u : ZMod 2) :
    y + Pi.single p u + Pi.single q u + Pi.single a u + Pi.single b u + Pi.single g u
        + Pi.single r 1 + Pi.single p (u + 1) + Pi.single q (u + 1) + Pi.single a (u + 1)
        + Pi.single b (u + 1) + Pi.single g (u + 1)
      = y + Pi.single p 1 + Pi.single q 1 + Pi.single a 1 + Pi.single b 1 + Pi.single g 1
        + Pi.single r 1 := by
  funext w
  simp only [Pi.add_apply, Pi.single_apply]
  split_ifs <;> (generalize y w = t; revert t u; decide)

/-- `parC, project r onto 1, parC` is the odd-parity projector. -/
theorem parC_zproj_parC {m : ℕ} (p q r a b g : Fin (m + 1)) (hpr : p ≠ r) (hqr : q ≠ r)
    (har : a ≠ r) (hbr : b ≠ r) (hgr : g ≠ r) (v : Fin (2 ^ (m + 1)) → ℂ) :
    parC p q r a b g hpr hqr har hbr hgr (zproj r 1 (parC p q r a b g hpr hqr har hbr hgr v))
      = oddProj6 p q r a b g v := by
  funext idx
  obtain ⟨y, rfl⟩ := (digitsP 2 (m + 1)).symm.surjective idx
  simp only [parC, cnot_apply, zproj_apply, oddProj6, Equiv.apply_symm_apply, Pi.add_apply,
    Pi.single_apply, hpr, hqr, har, hbr, hgr, if_true, if_false, add_zero]
  rw [cancel_singles_r]

/-- `flipD, S²_r, 1 + X_r, S²_r, flipD` is `1 - X^{⊗6}`. -/
theorem flipD_conj {m : ℕ} (p q r a b g : Fin (m + 1)) (hpr : p ≠ r) (hqr : q ≠ r)
    (har : a ≠ r) (hbr : b ≠ r) (hgr : g ≠ r) (v : Fin (2 ^ (m + 1)) → ℂ) :
    flipD p q r a b g hpr hqr har hbr hgr (sgate r 2 (xproj r (sgate r 2
        (flipD p q r a b g hpr hqr har hbr hgr v))))
      = xflip6 p q r a b g v := by
  funext idx
  obtain ⟨y, rfl⟩ := (digitsP 2 (m + 1)).symm.surjective idx
  simp only [flipD, cnot_apply, sgate_apply, xproj_apply, xflip6, Equiv.apply_symm_apply,
    Pi.add_apply, Pi.single_apply, hpr.symm, hqr.symm, har.symm, hbr.symm, hgr.symm, if_true,
    if_false, add_zero]
  rw [cancel_singles_from_r y p q a b g, flip_singles_from_r y p q r a b g hpr hqr har hbr hgr]
  rcases zmod2_cases (y r) with h | h <;>
  simp only [h, zmod2_val_zero, zmod2_val_one, zmod2_one_add_one', zero_add, mul_zero, mul_one,
    pow_zero, Nat.reduceMul, zeta_two_sq] <;>
  ring

/-! ### The core identity on the six active wires -/

/-- **The core of the block map**: `ψ^{⊗6} ↦ f(α, β) CCZ_{abg} |0⟩_p |0⟩_q (|0⟩ + |1⟩)_r`. -/
theorem xi_core {m : ℕ} (p q r a b g : Fin (m + 1)) (hpq : p ≠ q) (hpr : p ≠ r)
    (hpa : p ≠ a) (hpb : p ≠ b) (hpg : p ≠ g) (hqr : q ≠ r) (hqa : q ≠ a) (hqb : q ≠ b) (hqg : q ≠ g)
    (har : a ≠ r) (hbr : b ≠ r) (hgr : g ≠ r) (hab : a ≠ b) (hag : a ≠ g) (hbg : b ≠ g) (α β : ℂ) :
    xiBlock p q r a b g hpq hpr hpa hpb hpg hqr hqa hqb hqg har hbr hgr hab hag hbg
        (fun idx => psiAmp α β (digitsP 2 (m + 1) idx p) * psiAmp α β (digitsP 2 (m + 1) idx q)
          * psiAmp α β (digitsP 2 (m + 1) idx r) * psiAmp α β (digitsP 2 (m + 1) idx a)
          * psiAmp α β (digitsP 2 (m + 1) idx b) * psiAmp α β (digitsP 2 (m + 1) idx g))
      = fpoly α β • fun idx => cczPhase (a, b, g) (digitsP 2 (m + 1) idx)
          * (pt0 (digitsP 2 (m + 1) idx p) * pt0 (digitsP 2 (m + 1) idx q)) := by
  unfold xiBlock
  rw [parC_zproj_parC, flipD_conj]
  funext idx
  obtain ⟨y, rfl⟩ := (digitsP 2 (m + 1)).symm.surjective idx
  simp only [cnot_apply, zproj_apply, had_apply, xproj_apply, xflip6, oddProj6, Pi.smul_apply,
    smul_eq_mul, Equiv.apply_symm_apply, Pi.add_apply, Pi.single_apply, Function.update_apply,
    hpq, hpr, hpa, hpb, hpg, hqr, hqa, hqb, hqg, har, hbr, hgr, hab, hag, hbg,
    hpq.symm, hpr.symm, hpa.symm, hpb.symm, hpg.symm, hqr.symm, hqa.symm, hqb.symm, hqg.symm,
    har.symm, hbr.symm, hgr.symm, hab.symm, hag.symm, hbg.symm,
    if_true, if_false, add_zero, cczPhase, psiAmp, pt0, fpoly]
  rcases zmod2_cases (y p) with h1 | h1 <;>
  rcases zmod2_cases (y q) with h2 | h2 <;>
  rcases zmod2_cases (y r) with h3 | h3 <;>
  rcases zmod2_cases (y a) with h4 | h4 <;>
  rcases zmod2_cases (y b) with h5 | h5 <;>
  rcases zmod2_cases (y g) with h6 | h6 <;>
  simp only [h1, h2, h3, h4, h5, h6, zmod2_one_add_one', add_zero, zero_add, mul_one, mul_zero,
    one_mul, zero_mul, zmod2_val_zero, zmod2_val_one, pow_zero, pow_one, if_true, if_false,
    one_ne_zero, zero_ne_one] <;>
  ring

/-! ### The block map on a `cczState` -/

/-- The six active wires removed from the set of all wires. -/
def erase6 {M : ℕ} (p q r a b g : Fin M) : Finset (Fin M) :=
  (((((Finset.univ.erase p).erase q).erase r).erase a).erase b).erase g

theorem mem_erase6 {M : ℕ} {p q r a b g w : Fin M} :
    w ∈ erase6 p q r a b g ↔ w ≠ g ∧ w ≠ b ∧ w ≠ a ∧ w ≠ r ∧ w ≠ q ∧ w ≠ p := by
  simp only [erase6, Finset.mem_erase, Finset.mem_univ, and_true]

/-- A `cczState` with the amplitude of six wires split off. -/
theorem cczState_split6 {M : ℕ} (B : Finset (Fin M × Fin M × Fin M)) (h : Fin M → ZMod 2 → ℂ)
    (p q r a b g : Fin M) (hpq : p ≠ q) (hpr : p ≠ r) (hpa : p ≠ a) (hpb : p ≠ b) (hpg : p ≠ g)
    (hqr : q ≠ r) (hqa : q ≠ a) (hqb : q ≠ b) (hqg : q ≠ g) (har : a ≠ r) (hbr : b ≠ r) (hgr : g ≠ r)
    (hab : a ≠ b) (hag : a ≠ g) (hbg : b ≠ g) :
    cczState B h
      = dmul (fun x => (∏ t ∈ B, cczPhase t x) * ∏ w ∈ erase6 p q r a b g, h w (x w))
          (fun idx => h p (digitsP 2 M idx p) * h q (digitsP 2 M idx q) * h r (digitsP 2 M idx r)
            * h a (digitsP 2 M idx a) * h b (digitsP 2 M idx b) * h g (digitsP 2 M idx g)) := by
  funext idx
  simp only [cczState, dmul]
  have mq : q ∈ Finset.univ.erase p := Finset.mem_erase.mpr ⟨hpq.symm, Finset.mem_univ q⟩
  have mr : r ∈ (Finset.univ.erase p).erase q :=
    Finset.mem_erase.mpr ⟨hqr.symm, Finset.mem_erase.mpr ⟨hpr.symm, Finset.mem_univ r⟩⟩
  have ma : a ∈ ((Finset.univ.erase p).erase q).erase r :=
    Finset.mem_erase.mpr ⟨har, Finset.mem_erase.mpr ⟨hqa.symm,
      Finset.mem_erase.mpr ⟨hpa.symm, Finset.mem_univ a⟩⟩⟩
  have mb : b ∈ (((Finset.univ.erase p).erase q).erase r).erase a :=
    Finset.mem_erase.mpr ⟨hab.symm, Finset.mem_erase.mpr ⟨hbr, Finset.mem_erase.mpr ⟨hqb.symm,
      Finset.mem_erase.mpr ⟨hpb.symm, Finset.mem_univ b⟩⟩⟩⟩
  have mg : g ∈ ((((Finset.univ.erase p).erase q).erase r).erase a).erase b :=
    Finset.mem_erase.mpr ⟨hbg.symm, Finset.mem_erase.mpr ⟨hag.symm, Finset.mem_erase.mpr ⟨hgr,
      Finset.mem_erase.mpr ⟨hqg.symm, Finset.mem_erase.mpr ⟨hpg.symm, Finset.mem_univ g⟩⟩⟩⟩⟩
  rw [prod_split1 _ p, prod_erase_split _ _ mq, prod_erase_split _ _ mr, prod_erase_split _ _ ma,
    prod_erase_split _ _ mb, prod_erase_split _ _ mg]
  unfold erase6
  ring

/-- The amplitudes after the block map: `|0⟩` on `p, q`, `|0⟩ + |1⟩` on `r`,
    `|+⟩` (the CCZ state's amplitude) on `a, b, g`. -/
noncomputable def xiAmp {M : ℕ} (h : Fin M → ZMod 2 → ℂ) (p q r a b g : Fin M) :
    Fin M → ZMod 2 → ℂ :=
  Function.update (Function.update (Function.update (Function.update (Function.update
    (Function.update h p pt0) q pt0) r fun _ => 1) a fun _ => 1) b fun _ => 1) g fun _ => 1

theorem xiAmp_of_ne {M : ℕ} (h : Fin M → ZMod 2 → ℂ) (p q r a b g w : Fin M) (hwp : w ≠ p)
    (hwq : w ≠ q) (hwr : w ≠ r) (hwa : w ≠ a) (hwb : w ≠ b) (hwg : w ≠ g) :
    xiAmp h p q r a b g w = h w := by
  simp [xiAmp, Function.update_of_ne hwp, Function.update_of_ne hwq, Function.update_of_ne hwr,
    Function.update_of_ne hwa, Function.update_of_ne hwb, Function.update_of_ne hwg]

/-- **The block map on a CCZ-block state.** -/
theorem xiBlock_cczState {m : ℕ} (p q r a b g : Fin (m + 1)) (hpq : p ≠ q) (hpr : p ≠ r)
    (hpa : p ≠ a) (hpb : p ≠ b) (hpg : p ≠ g) (hqr : q ≠ r) (hqa : q ≠ a) (hqb : q ≠ b) (hqg : q ≠ g)
    (har : a ≠ r) (hbr : b ≠ r) (hgr : g ≠ r) (hab : a ≠ b) (hag : a ≠ g) (hbg : b ≠ g)
    (B : Finset (Fin (m + 1) × Fin (m + 1) × Fin (m + 1))) (h : Fin (m + 1) → ZMod 2 → ℂ)
    (hspec : ∀ t ∈ B,
      (t.1 ≠ p ∧ t.1 ≠ q ∧ t.1 ≠ r ∧ t.1 ≠ a ∧ t.1 ≠ b ∧ t.1 ≠ g)
        ∧ (t.2.1 ≠ p ∧ t.2.1 ≠ q ∧ t.2.1 ≠ r ∧ t.2.1 ≠ a ∧ t.2.1 ≠ b ∧ t.2.1 ≠ g)
        ∧ (t.2.2 ≠ p ∧ t.2.2 ≠ q ∧ t.2.2 ≠ r ∧ t.2.2 ≠ a ∧ t.2.2 ≠ b ∧ t.2.2 ≠ g))
    (α β : ℂ) (hp : h p = psiAmp α β) (hq : h q = psiAmp α β) (hr : h r = psiAmp α β)
    (ha : h a = psiAmp α β) (hb : h b = psiAmp α β) (hg : h g = psiAmp α β) :
    xiBlock p q r a b g hpq hpr hpa hpb hpg hqr hqa hqb hqg har hbr hgr hab hag hbg (cczState B h)
      = fpoly α β • cczState (insert (a, b, g) B) (xiAmp h p q r a b g) := by
  have hnot : (a, b, g) ∉ B := fun hin => (hspec _ hin).1.2.2.2.1 rfl
  set D : (Fin (m + 1) → ZMod 2) → ℂ :=
    fun x => (∏ t ∈ B, cczPhase t x) * ∏ w ∈ erase6 p q r a b g, h w (x w) with hD
  have hDspec : ∀ i, (i = p ∨ i = q ∨ i = r ∨ i = a ∨ i = b ∨ i = g) → Spectator D i := by
    intro i hi
    refine Spectator.mul (Spectator.prod _ _ fun t ht => ?_) (spectator_prod_amp h _ ?_)
    · obtain ⟨h1, h2, h3⟩ := hspec t ht
      refine spectator_cczPhase t ?_ ?_ ?_ <;>
      rcases hi with rfl | rfl | rfl | rfl | rfl | rfl <;> tauto
    · rw [mem_erase6]
      rcases hi with rfl | rfl | rfl | rfl | rfl | rfl <;> tauto
  have e1 : cczState B h = dmul D (fun idx => psiAmp α β (digitsP 2 (m + 1) idx p)
      * psiAmp α β (digitsP 2 (m + 1) idx q) * psiAmp α β (digitsP 2 (m + 1) idx r)
      * psiAmp α β (digitsP 2 (m + 1) idx a) * psiAmp α β (digitsP 2 (m + 1) idx b)
      * psiAmp α β (digitsP 2 (m + 1) idx g)) := by
    rw [cczState_split6 B h p q r a b g hpq hpr hpa hpb hpg hqr hqa hqb hqg har hbr hgr hab hag hbg,
      hp, hq, hr, ha, hb, hg]
  have e2 : cczState (insert (a, b, g) B) (xiAmp h p q r a b g)
      = dmul D (fun idx => cczPhase (a, b, g) (digitsP 2 (m + 1) idx)
          * (pt0 (digitsP 2 (m + 1) idx p) * pt0 (digitsP 2 (m + 1) idx q))) := by
    rw [cczState_split6 _ _ p q r a b g hpq hpr hpa hpb hpg hqr hqa hqb hqg har hbr hgr hab hag hbg]
    have hP : ∀ x : Fin (m + 1) → ZMod 2, ∏ w ∈ erase6 p q r a b g, xiAmp h p q r a b g w (x w)
        = ∏ w ∈ erase6 p q r a b g, h w (x w) := by
      intro x
      refine Finset.prod_congr rfl fun w hw => ?_
      rw [mem_erase6] at hw
      rw [xiAmp_of_ne h p q r a b g w hw.2.2.2.2.2 hw.2.2.2.2.1 hw.2.2.2.1 hw.2.2.1 hw.2.1 hw.1]
    funext idx
    simp only [dmul, hD, hP, Finset.prod_insert hnot]
    simp only [xiAmp, Function.update_apply, hpq, hpr, hpa, hpb, hpg, hqr, hqa, hqb, hqg, har, hbr,
      hgr, hab, hag, hbg, hpq.symm, hpr.symm, hpa.symm, hpb.symm, hpg.symm, hqr.symm, hqa.symm,
      hqb.symm, hqg.symm, har.symm, hbr.symm, hgr.symm, hab.symm, hag.symm, hbg.symm, if_true,
      if_false]
    ring
  rw [e1, e2, xiBlock_dmul p q r a b g hpq hpr hpa hpb hpg hqr hqa hqb hqg har hbr hgr hab hag hbg
    (hDspec p (by simp)) (hDspec q (by simp)) (hDspec r (by simp)) (hDspec a (by simp))
    (hDspec b (by simp)) (hDspec g (by simp)), xi_core, dmul_smul]

/-! ### The `k = 1` instance -/

theorem psiVec_six_eq (α β : ℂ) : psiVec α β 6 = cczState ∅ (fun _ => psiAmp α β) := by
  rw [cczState_empty]
  rfl

/-- The block map on six wires turns `ψ^{⊗6}` into
    `f(α, β) CCZ ⊗ |0⟩ ⊗ |0⟩ ⊗ (|0⟩ + |1⟩)`. -/
theorem xiBlock_psiVec (α β : ℂ) :
    xiBlock (3 : Fin 6) 4 5 0 1 2 (by decide) (by decide) (by decide) (by decide) (by decide)
        (by decide) (by decide) (by decide) (by decide) (by decide) (by decide) (by decide)
        (by decide) (by decide) (by decide) (psiVec α β 6)
      = fpoly α β • snocQubit 2 (fun _ => (1 : ℂ)) (snocQubit 2 pt0 (snocQubit 2 pt0 cczVec)) := by
  rw [psiVec_six_eq, xiBlock_cczState (α := α) (β := β)]
  · congr 1
    unfold cczVec
    rw [cczState_snocQubit, cczState_snocQubit, cczState_snocQubit]
    have hB : (((({((0 : Fin 3), (1 : Fin 3), (2 : Fin 3))} : Finset _).map (castSuccTriple 3)).map
        (castSuccTriple 4)).map (castSuccTriple 5))
          = insert ((0 : Fin 6), (1 : Fin 6), (2 : Fin 6)) ∅ := by
      decide
    rw [hB]
    congr 1
    funext w
    fin_cases w <;> rfl
  · simp
  · rfl
  · rfl
  · rfl
  · rfl
  · rfl
  · rfl

/-- **Six-copy concentration, `k = 1`**: `χ(CCZ) ≤ χ(ψ^{⊗6})` for every
    non-stabilizer single-qubit `ψ`. -/
theorem stabRankP_cczVec_le (α β : ℂ) (hf : fpoly α β ≠ 0) :
    stabRankP 2 cczVec ≤ stabRankP 2 (psiVec α β 6) := by
  rw [← stabRankP_snocQubit_eq isStabP_pt0 cczVec, ← stabRankP_snocQubit_eq isStabP_pt0,
    ← stabRankP_snocQubit_eq isStabP_powVecP_one_const, ← stabRankP_smul _ hf, ← xiBlock_psiVec]
  exact stabRankP_xiBlock_le _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

/-- **The converse transfer, `k = 1`**: `χ(|T⟩^{⊗3}) ≤ 2 χ(ψ^{⊗6})`. -/
theorem converse_transfer_one (α β : ℂ) (hf : fpoly α β ≠ 0) :
    stabRankP 2 (magicT 3) ≤ 2 * stabRankP 2 (psiVec α β 6) :=
  le_trans stabRankP_magicT_three_le (Nat.mul_le_mul_left 2 (stabRankP_cczVec_le α β hf))

end StabRank
