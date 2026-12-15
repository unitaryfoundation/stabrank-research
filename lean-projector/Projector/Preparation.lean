import Projector.DecoderMap
noncomputable section
namespace Projector
open Finset
variable {k r R : ℕ}

lemma realized_prepared (G : Code r k) (s : Bits r) (v : Triple k → ℂ) (hv : Span v R)
    (E : Mat (Pair k)) (hE : Realized G s (syndrome G s) phase3 (coeffs (v-CCZ k)) E) :
    Prepared k r R (columns G s+E) := by
  obtain ⟨pick,iso,⟨w,b⟩,rfl⟩ := hE
  let h := w.val
  let u := (index3 k).symm b
  let S := labels G s
  let L := reassemble h S (pick w)
  let a := coeffs (v-CCZ k)
  let T' := fun e => labels G (syndrome G s e)
  let A := actions (bell k) (compress k r) S T' phase3 pick
  have hideal : L (keep G s) = columns G s := reassemble_ideal h G s _ (iso w)
  have he (z : Bits (3*k)) : L (fun x => sign (phase3 z x)*keep G (syndrome G s z) x) =
      ∑ j, A z w j := by
    unfold L reassemble
    rw [LinearMap.sum_apply]
    apply sum_congr rfl
    intro j _
    exact part_fault _ _ _ _ _ _
  have hx : project G s (twirlInput v u) = keep G s +
      ∑ z, (sign (dot b z)*a z) • (fun x => sign (phase3 z x)*keep G (syndrome G s z) x) := by
    funext x
    simp only [project_twirl, u, LinearEquiv.apply_symm_apply, Pi.add_apply,
      Finset.sum_apply, Pi.smul_apply, smul_eq_mul, a]
  have hy : L (project G s (twirlInput v u)) =
      columns G s + decodedError a A (w,b) := by
    rw [hx, map_add,hideal,map_sum]
    simp_rw [map_smul,he]
    rfl
  change Prepared k r R (columns G s + decodedError a A (w,b))
  rw [← hy]
  exact prepared_sum h S (pick w) (project_span G s (twirl_span hv u))

theorem prepare : Preparation := by
  intro k r R δ _ _ hb G s _ _ _
  obtain ⟨u,hu,he⟩ := hb
  let v := ∑ i, u i
  have hv : Span v R := ⟨u,hu,rfl⟩
  refine ⟨coeffs (v-CCZ k),syndrome G s,phase3,?_,realized_prepared G s v hv⟩
  rw [coeffs_norm]
  exact he

/-- Only the cost-system interface remains in the high-precision result. -/
theorem high_precision (p : ∀ k, Planar k) {e d : ℕ → ℝ}
    (he : ExpError e 0.10175) (hd : ExpError d 0.0254375) :
    0.0582 ≤ Filter.liminf (fun k : ℕ => lg (chi (CCZ k) (e k)) / k) Filter.atTop ∧
    0.01455 ≤ Filter.liminf (fun m : ℕ => lg (chi (T m) (d m)) / m) Filter.atTop :=
  theorem_one_refined prepare p four_T he hd

end Projector
