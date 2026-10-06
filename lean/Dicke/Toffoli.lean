/-
The four-`T` postselected Toffoli of the transfer note, as a vector identity,
and the rank bound it gives.

Register: `N` data wires `Φ : Fin (2 ^ N) → ℂ`, with three distinct wires
`a b c : Fin N` (the Toffoli flips `c` when `a = b = 1`), and four resource
wires appended one at a time, `g, r₁, r₂, r₃`, each holding `|T⟩ = |0⟩ + ω|1⟩`.
The gadget `toffoliGadget a b c` is the composite of named-wire operations
of `WireOps.lean`, listed from first to last:

  `CNOT(a, g)`, `CNOT(b, g)`, `CNOT(g, a)`, `CNOT(g, b)`;
  `S³` on `r₃`, `CNOT(a, r₃)`, project `r₃` onto `0`      (this is `T†` on `a`);
  `S³` on `r₂`, `CNOT(b, r₂)`, project `r₂` onto `0`      (`T†` on `b`);
  `CNOT(g, r₁)`, project `r₁` onto `0`                  (`T` on `g`);
  `CNOT(g, a)`, `CNOT(g, b)`, `√2 H` on `g`, `S` on `g`, `CNOT(g, c)`,
  and finally `1 + X` on `g`.

`toffoliGadget_eq` is the identity

  `gadget (Φ ⊗ |T⟩^{⊗4}) = (Toffoli_{abc} Φ) ⊗ 2(|0⟩ + |1⟩) ⊗ |0⟩ ⊗ |0⟩ ⊗ |0⟩`,

for every `Φ`, with the unnormalized `√2 H` and `1 + X`, so the scalar is
`2` rather than the `1/√2 · 1/2 · 2` of the normalized gates. The proof peels
the three injection resources with the commutation lemmas of `WireOps.lean`
and `Injection.lean` (every gate on a wire `castSucc i` passes through an
appended factor) and the injection lemma, which leaves the core identity on
the `N + 1` wires `data ⊕ g` (`toffoli_core`); that one is the phase
bookkeeping of the note, `t - (t ⊕ b) - (t ⊕ a) + (t ⊕ a ⊕ b) = -2ab + 4abt`,
checked by a case split on the four bits `x_a, x_b, x_c, x_g` with the other
data bits symbolic.

`stabRankP_toffoliGadget_le` is the rank monotonicity of the gadget (each
step is one of the maps of `PostSel.lean`, `PlusSlice.lean`, `WireOps.lean`),
and `stabRankP_toffoliVec_le` is the sanity theorem of the transfer:
`χ(Toffoli_{abc} Φ) ≤ χ(Φ ⊗ |T⟩^{⊗4}) ≤ χ(Φ) χ(|T⟩^{⊗4})` for every `Φ`.
-/
import Dicke.Injection

namespace StabRank

open Stabilizer

/-! ### Wire bookkeeping -/

theorem castSucc_ne_last' {n : ℕ} (i : Fin n) : Fin.castSucc i ≠ Fin.last n :=
  (Fin.castSucc_lt_last i).ne

theorem castSucc_ne_castSucc {n : ℕ} {i j : Fin n} (h : i ≠ j) :
    Fin.castSucc i ≠ Fin.castSucc j := fun e => h (Fin.castSucc_inj.mp e)

/-- The Toffoli gate on wires `a, b` (controls) and `c` (target), as a
    permutation of the digit strings. -/
noncomputable def toffoliVec {N : ℕ} (a b c : Fin N) (Φ : Fin (2 ^ N) → ℂ) : Fin (2 ^ N) → ℂ :=
  permVec 2 (fun x => x + Pi.single c (x a * x b)) Φ

theorem toffoliVec_apply {N : ℕ} (a b c : Fin N) (Φ : Fin (2 ^ N) → ℂ) (x : Fin N → ZMod 2) :
    toffoliVec a b c Φ ((digitsP 2 N).symm x)
      = Φ ((digitsP 2 N).symm (x + Pi.single c (x a * x b))) := by
  simp [toffoliVec, permVec_apply]

/-! ### The core on `data ⊕ g` -/

/-- The core of the gadget after the three injections, on the `N + 1` wires
    `data ⊕ g` with `g = last N`. -/
noncomputable def toffoliCore {N : ℕ} (a b c : Fin N) (Ξ : Fin (2 ^ (N + 1)) → ℂ) :
    Fin (2 ^ (N + 1)) → ℂ :=
  xproj (Fin.last N)
    (cnot (Fin.last N) (Fin.castSucc c) (castSucc_ne_last' c).symm
      (sgate (Fin.last N) 1
        (had (Fin.last N)
          (cnot (Fin.last N) (Fin.castSucc b) (castSucc_ne_last' b).symm
            (cnot (Fin.last N) (Fin.castSucc a) (castSucc_ne_last' a).symm
              (tGate (Fin.last N)
                (tGateInv (Fin.castSucc b)
                  (tGateInv (Fin.castSucc a)
                    (cnot (Fin.last N) (Fin.castSucc b) (castSucc_ne_last' b).symm
                      (cnot (Fin.last N) (Fin.castSucc a) (castSucc_ne_last' a).symm
                        (cnot (Fin.castSucc b) (Fin.last N) (castSucc_ne_last' b)
                          (cnot (Fin.castSucc a) (Fin.last N) (castSucc_ne_last' a) Ξ))))))))))))

theorem zmod2_one_add_one : (1 : ZMod 2) + 1 = 0 := by decide

theorem single_cancel4 {N : ℕ} (z : Fin N → ZMod 2) (a b : Fin N) :
    z + Pi.single b 1 + Pi.single a 1 + Pi.single b 1 + Pi.single a 1 = z := by
  funext j
  simp only [Pi.add_apply, Pi.single_apply]
  split_ifs <;> (generalize z j = w; revert w; decide)

/-- **The core identity**: with the resource `|T⟩` on `g`, the core produces
    `Toffoli_{abc} Φ ⊗ 2(|0⟩ + |1⟩)`. -/
theorem toffoli_core {N : ℕ} (a b c : Fin N) (hab : a ≠ b) (hac : a ≠ c) (hbc : b ≠ c)
    (Φ : Fin (2 ^ N) → ℂ) :
    toffoliCore a b c (snocQubit 2 tAmp Φ)
      = snocQubit 2 (fun _ => (2 : ℂ)) (toffoliVec a b c Φ) := by
  have hAG : Fin.castSucc a ≠ Fin.last N := castSucc_ne_last' a
  have hBG : Fin.castSucc b ≠ Fin.last N := castSucc_ne_last' b
  have hCG : Fin.castSucc c ≠ Fin.last N := castSucc_ne_last' c
  have hAB : Fin.castSucc a ≠ Fin.castSucc b := castSucc_ne_castSucc hab
  have hAC : Fin.castSucc a ≠ Fin.castSucc c := castSucc_ne_castSucc hac
  have hBC : Fin.castSucc b ≠ Fin.castSucc c := castSucc_ne_castSucc hbc
  have hca : c ≠ a := hac.symm
  have hcb : c ≠ b := hbc.symm
  funext idx
  obtain ⟨y, rfl⟩ := (digitsP 2 (N + 1)).symm.surjective idx
  unfold toffoliCore
  simp only [xproj_apply, cnot_apply, sgate_apply, had_apply, tGate_apply, tGateInv_apply,
    snocQubit_apply', toffoliVec_apply]
  simp only [Pi.add_apply, Pi.single_apply, Function.update_apply, hAG, hBG, hAB, hAC, hBC,
    hAG.symm, hBG.symm, hCG.symm, hAB.symm, if_true, if_false,
    init_add_single_castSucc, init_add_single_last, Fin.init_update_last, Fin.init,
    add_zero, zero_add]
  rw [zeta_two_eq_omega8_sq]
  unfold tAmp
  rcases zmod2_cases (y (Fin.castSucc a)) with hα | hα <;>
  rcases zmod2_cases (y (Fin.castSucc b)) with hβ | hβ <;>
  rcases zmod2_cases (y (Fin.last N)) with ht | ht <;>
  simp only [hα, hβ, ht, zmod2_one_add_one, add_zero, zero_add, mul_one, mul_zero, one_mul,
    zmod2_val_zero, zmod2_val_one, Pi.single_zero, pow_zero, pow_one, single_cancel4] <;>
  ring_nf <;>
  simp only [omega8_pow_reduce, omega8_pow_four, omega8_pow_six, Nat.reduceSub,
    Nat.reduceLeDiff, le_refl] <;>
  ring

/-! ### The gadget on `data ⊕ g ⊕ r₁ ⊕ r₂ ⊕ r₃` -/

/-- The four-`T` postselected Toffoli gadget on `N + 4` wires: data wires
    `castSucc⁴ i`, then `g`, `r₁`, `r₂`, `r₃`. Gates listed in the module
    docstring, innermost first. -/
noncomputable def toffoliGadget {N : ℕ} (a b c : Fin N)
    (Ψ : Fin (2 ^ (N + 4)) → ℂ) : Fin (2 ^ (N + 4)) → ℂ :=
  xproj (Fin.castSucc (Fin.castSucc (Fin.castSucc (Fin.last N))))
    (cnot (Fin.castSucc (Fin.castSucc (Fin.castSucc (Fin.last N))))
        (Fin.castSucc (Fin.castSucc (Fin.castSucc (Fin.castSucc c))))
        (castSucc_ne_castSucc (castSucc_ne_castSucc (castSucc_ne_castSucc
          (castSucc_ne_last' c).symm)))
      (sgate (Fin.castSucc (Fin.castSucc (Fin.castSucc (Fin.last N)))) 1
        (had (Fin.castSucc (Fin.castSucc (Fin.castSucc (Fin.last N))))
          (cnot (Fin.castSucc (Fin.castSucc (Fin.castSucc (Fin.last N))))
              (Fin.castSucc (Fin.castSucc (Fin.castSucc (Fin.castSucc b))))
              (castSucc_ne_castSucc (castSucc_ne_castSucc (castSucc_ne_castSucc
                (castSucc_ne_last' b).symm)))
            (cnot (Fin.castSucc (Fin.castSucc (Fin.castSucc (Fin.last N))))
                (Fin.castSucc (Fin.castSucc (Fin.castSucc (Fin.castSucc a))))
                (castSucc_ne_castSucc (castSucc_ne_castSucc (castSucc_ne_castSucc
                  (castSucc_ne_last' a).symm)))
              (zproj (Fin.castSucc (Fin.castSucc (Fin.last (N + 1)))) 0
                (cnot (Fin.castSucc (Fin.castSucc (Fin.castSucc (Fin.last N))))
                    (Fin.castSucc (Fin.castSucc (Fin.last (N + 1))))
                    (castSucc_ne_castSucc (castSucc_ne_castSucc
                      (castSucc_ne_last' (Fin.last N))))
                  (zproj (Fin.castSucc (Fin.last (N + 2))) 0
                    (cnot (Fin.castSucc (Fin.castSucc (Fin.castSucc (Fin.castSucc b))))
                        (Fin.castSucc (Fin.last (N + 2)))
                        (castSucc_ne_castSucc (castSucc_ne_last' _))
                      (sgate (Fin.castSucc (Fin.last (N + 2))) 3
                        (zproj (Fin.last (N + 3)) 0
                          (cnot (Fin.castSucc (Fin.castSucc (Fin.castSucc (Fin.castSucc a))))
                              (Fin.last (N + 3)) (castSucc_ne_last' _)
                            (sgate (Fin.last (N + 3)) 3
                              (cnot (Fin.castSucc (Fin.castSucc (Fin.castSucc (Fin.last N))))
                                  (Fin.castSucc (Fin.castSucc (Fin.castSucc (Fin.castSucc b))))
                                  (castSucc_ne_castSucc (castSucc_ne_castSucc (castSucc_ne_castSucc
                                    (castSucc_ne_last' b).symm)))
                                (cnot (Fin.castSucc (Fin.castSucc (Fin.castSucc (Fin.last N))))
                                    (Fin.castSucc (Fin.castSucc (Fin.castSucc (Fin.castSucc a))))
                                    (castSucc_ne_castSucc (castSucc_ne_castSucc (castSucc_ne_castSucc
                                      (castSucc_ne_last' a).symm)))
                                  (cnot (Fin.castSucc (Fin.castSucc (Fin.castSucc (Fin.castSucc b))))
                                      (Fin.castSucc (Fin.castSucc (Fin.castSucc (Fin.last N))))
                                      (castSucc_ne_castSucc (castSucc_ne_castSucc
                                        (castSucc_ne_castSucc (castSucc_ne_last' b))))
                                    (cnot (Fin.castSucc (Fin.castSucc (Fin.castSucc (Fin.castSucc a))))
                                        (Fin.castSucc (Fin.castSucc (Fin.castSucc (Fin.last N))))
                                        (castSucc_ne_castSucc (castSucc_ne_castSucc
                                          (castSucc_ne_castSucc (castSucc_ne_last' a))))
                                      Ψ)))))))))))))))))

theorem injection_zproj_tAmpInv {n : ℕ} (i : Fin n) (ψ : Fin (2 ^ n) → ℂ) :
    zproj (Fin.last n) 0 (cnot (Fin.castSucc i) (Fin.last n) (Fin.castSucc_lt_last i).ne
      (snocQubit 2 tAmpInv ψ)) = snocQubit 2 pt0 (tGateInv i ψ) := by
  rw [zproj_last_eq, zProjLast_eq_snocQubit, injection_slice_of]
  rfl

/-- **The four-`T` postselected Toffoli**: on `Φ ⊗ |T⟩^{⊗4}` the gadget
    produces `Toffoli_{abc} Φ ⊗ 2(|0⟩ + |1⟩) ⊗ |0⟩ ⊗ |0⟩ ⊗ |0⟩`. -/
theorem toffoliGadget_eq {N : ℕ} (a b c : Fin N) (hab : a ≠ b) (hac : a ≠ c) (hbc : b ≠ c)
    (Φ : Fin (2 ^ N) → ℂ) :
    toffoliGadget a b c
        (snocQubit 2 tAmp (snocQubit 2 tAmp (snocQubit 2 tAmp (snocQubit 2 tAmp Φ))))
      = snocQubit 2 pt0 (snocQubit 2 pt0 (snocQubit 2 pt0
          (snocQubit 2 (fun _ => (2 : ℂ)) (toffoliVec a b c Φ)))) := by
  unfold toffoliGadget
  repeat first
    | rw [cnot_snocQubit] | rw [sgate_snocQubit] | rw [zproj_snocQubit] | rw [had_snocQubit]
    | rw [xproj_snocQubit] | rw [tGate_snocQubit] | rw [tGateInv_snocQubit]
    | rw [sgate_last_snocQubit_tAmp] | rw [injection_zproj_tAmpInv] | rw [injection_zproj]
  rw [← toffoli_core a b c hab hac hbc Φ]
  rfl

/-- The same with the input written as `tensorP Φ (magicT 4)`. -/
theorem toffoliGadget_tensorP {N : ℕ} (a b c : Fin N) (hab : a ≠ b) (hac : a ≠ c) (hbc : b ≠ c)
    (Φ : Fin (2 ^ N) → ℂ) :
    toffoliGadget a b c (tensorP 2 (n := N) (m := 4) Φ (magicT 4))
      = snocQubit 2 pt0 (snocQubit 2 pt0 (snocQubit 2 pt0
          (snocQubit 2 (fun _ => (2 : ℂ)) (toffoliVec a b c Φ)))) := by
  rw [tensorP_magicT_four]
  exact toffoliGadget_eq a b c hab hac hbc Φ

/-! ### Rank monotonicity of the gadget, and the sanity theorem -/

/-- **The gadget does not increase the stabilizer rank.** -/
theorem stabRankP_toffoliGadget_le {N : ℕ} (a b c : Fin N) (Ψ : Fin (2 ^ (N + 4)) → ℂ) :
    stabRankP 2 (toffoliGadget a b c Ψ) ≤ stabRankP 2 Ψ := by
  unfold toffoliGadget
  refine le_trans (stabRankP_xproj_le _ _) ?_
  refine le_trans (stabRankP_cnot_eq _ _ _ _).le ?_
  refine le_trans (stabRankP_sgate_le _ _ _) ?_
  refine le_trans (stabRankP_had_le _ _) ?_
  refine le_trans (stabRankP_cnot_eq _ _ _ _).le ?_
  refine le_trans (stabRankP_cnot_eq _ _ _ _).le ?_
  refine le_trans (stabRankP_zproj_le _ _ _) ?_
  refine le_trans (stabRankP_cnot_eq _ _ _ _).le ?_
  refine le_trans (stabRankP_zproj_le _ _ _) ?_
  refine le_trans (stabRankP_cnot_eq _ _ _ _).le ?_
  refine le_trans (stabRankP_sgate_le _ _ _) ?_
  refine le_trans (stabRankP_zproj_le _ _ _) ?_
  refine le_trans (stabRankP_cnot_eq _ _ _ _).le ?_
  refine le_trans (stabRankP_sgate_le _ _ _) ?_
  refine le_trans (stabRankP_cnot_eq _ _ _ _).le ?_
  refine le_trans (stabRankP_cnot_eq _ _ _ _).le ?_
  refine le_trans (stabRankP_cnot_eq _ _ _ _).le ?_
  exact (stabRankP_cnot_eq _ _ _ _).le

theorem isStabP_powVecP_one_two : IsStabP 2 (powVecP 2 (fun _ : ZMod 2 => (2 : ℂ)) 1) := by
  have h : powVecP 2 (fun _ : ZMod 2 => (2 : ℂ)) 1 = (2 : ℂ) • powVecP 2 (fun _ => (1 : ℂ)) 1 := by
    funext idx
    simp [powVecP]
  rw [h]
  exact isStabP_powVecP_one_const.smul two_ne_zero

/-- **Sanity theorem**: `χ(Toffoli_{abc} Φ) ≤ χ(Φ ⊗ |T⟩^{⊗4})` for every `Φ`. -/
theorem stabRankP_toffoliVec_le {N : ℕ} (a b c : Fin N) (hab : a ≠ b) (hac : a ≠ c) (hbc : b ≠ c)
    (Φ : Fin (2 ^ N) → ℂ) :
    stabRankP 2 (toffoliVec a b c Φ) ≤ stabRankP 2 (tensorP 2 (n := N) (m := 4) Φ (magicT 4)) := by
  have h := stabRankP_toffoliGadget_le a b c (tensorP 2 (n := N) (m := 4) Φ (magicT 4))
  rwa [toffoliGadget_tensorP a b c hab hac hbc, stabRankP_snocQubit_eq isStabP_pt0,
    stabRankP_snocQubit_eq isStabP_pt0, stabRankP_snocQubit_eq isStabP_pt0,
    stabRankP_snocQubit_eq isStabP_powVecP_one_two] at h

/-- `χ(Toffoli_{abc} Φ) ≤ χ(Φ) χ(|T⟩^{⊗4})`. -/
theorem stabRankP_toffoliVec_le_mul {N : ℕ} (a b c : Fin N) (hab : a ≠ b) (hac : a ≠ c)
    (hbc : b ≠ c) (Φ : Fin (2 ^ N) → ℂ) :
    stabRankP 2 (toffoliVec a b c Φ) ≤ stabRankP 2 Φ * stabRankP 2 (magicT 4) :=
  le_trans (stabRankP_toffoliVec_le a b c hab hac hbc Φ) (stabRankP_tensor_le _ _)

/-- The three-data-qubit instance of the gadget identity. -/
theorem toffoli3_gadget_eq (Φ : Fin (2 ^ 3) → ℂ) :
    toffoliGadget (0 : Fin 3) 1 2 (tensorP 2 (n := 3) (m := 4) Φ (magicT 4))
      = snocQubit 2 pt0 (snocQubit 2 pt0 (snocQubit 2 pt0
          (snocQubit 2 (fun _ => (2 : ℂ)) (toffoliVec 0 1 2 Φ)))) :=
  toffoliGadget_tensorP 0 1 2 (by decide) (by decide) (by decide) Φ

/-- The three-data-qubit instance of the sanity theorem. -/
theorem toffoli3_rank_le (Φ : Fin (2 ^ 3) → ℂ) :
    stabRankP 2 (toffoliVec (0 : Fin 3) 1 2 Φ)
      ≤ stabRankP 2 (tensorP 2 (n := 3) (m := 4) Φ (magicT 4)) :=
  stabRankP_toffoliVec_le 0 1 2 (by decide) (by decide) (by decide) Φ

end StabRank
