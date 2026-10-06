/-
**The weighted W lower bound** (plan W2 of `PLAN.md`; the weighted form,
Equation (W-weighted), of Theorem `thm:W`, and Corollary `thm:linear`).

For `ψ ∈ WLike m`, `χ(ψ) ≥ ⌈m/2⌉`, by strong induction on `m`. The support
of `ψ` has at least `m` points (`WLike.le_suppCard`), so the first branch of
`projsep` gives `χ(ψ) ≥ m`, and the second branch gives a Hermitian
projector `Π` with `a ≠ 0` and `χ(Π ψ) + 1 ≤ χ(ψ)`; for `m ≥ 2`,
`WLike.exists_wLike_le` produces `φ ∈ WLike (m - 2)` with `χ(φ) ≤ χ(Π ψ)`,
and the induction hypothesis gives `⌈(m-2)/2⌉ ≤ χ(φ)`. The cases `m = 0`
and `m = 1` need no induction: `0 ≤ χ`, and for `m = 1` both branches of
`projsep` give `χ(ψ) ≥ 1`.

The bound for `wVec n` is the case `ζ = 0`, `α = 1`, and the Dicke
corollary `χ(D(n, k)) ≥ ⌈(n - k + 1)/2⌉` is the slice monotonicity
`sliceP_dickeVec_one` of `Dicke.DickeShared` iterated `k - 1` times.
-/
import Dicke.W.Slice

namespace StabRank

open Stabilizer

/-! ### The support of a `WLike` vector -/

theorem single_one_ne_zero {m : ℕ} (i : Fin m) : (Pi.single i (1 : ZMod 2) : Fin m → ZMod 2) ≠ 0 := by
  intro h
  have := congrFun h i
  rw [Pi.single_eq_same, Pi.zero_apply] at this
  exact one_ne_zero this

theorem WLike.apply_single {m : ℕ} {ψ : Fin (2 ^ m) → ℂ} (h : WLike m ψ) :
    ∀ i, ψ ((digitsP 2 m).symm (Pi.single i 1)) ≠ 0 := by
  obtain ⟨ζ, α, hα, hψ⟩ := h
  intro i
  rw [hψ, if_neg (single_one_ne_zero i), zero_add, Finset.sum_eq_single i]
  · rw [if_pos rfl]
    exact hα i
  · intro j _ hj
    rw [if_neg]
    intro hij
    exact hj ((single_one_eq_single_one_iff i j).mp hij).symm
  · simp

/-- The `m` points `e_i` lie in the support. -/
theorem WLike.le_suppCard {m : ℕ} {ψ : Fin (2 ^ m) → ℂ} (h : WLike m ψ) : m ≤ suppCard ψ := by
  classical
  have hinj : Function.Injective fun i : Fin m => (digitsP 2 m).symm (Pi.single i (1 : ZMod 2)) := by
    intro i j hij
    exact (single_one_eq_single_one_iff i j).mp ((digitsP 2 m).symm.injective hij)
  have hsub : (Finset.univ.image fun i : Fin m => (digitsP 2 m).symm (Pi.single i (1 : ZMod 2)))
      ⊆ Finset.univ.filter fun idx => ψ idx ≠ 0 := by
    intro idx hidx
    rw [Finset.mem_image] at hidx
    obtain ⟨i, -, rfl⟩ := hidx
    rw [Finset.mem_filter]
    exact ⟨Finset.mem_univ _, h.apply_single i⟩
  have hcard := Finset.card_le_card hsub
  rw [Finset.card_image_of_injective _ hinj, Finset.card_univ, Fintype.card_fin] at hcard
  exact hcard

/-! ### The induction -/

/-- **The weighted W bound**: every `ζ |0^m⟩ + Σ_i α_i |e_i⟩` with all
    `α_i ≠ 0` has rank at least `⌈m/2⌉`. -/
theorem w_weighted_lower : ∀ (m : ℕ) (ψ : Fin (2 ^ m) → ℂ), WLike m ψ → (m + 1) / 2 ≤ stabRankP 2 ψ := by
  intro m
  refine Nat.strong_induction_on m ?_
  intro m ih ψ h
  have hsupp := h.le_suppCard
  match m, ih, ψ, h, hsupp with
  | 0, _, _, _, _ => exact Nat.zero_le _
  | 1, _, ψ, _, hsupp =>
    rcases projsep ψ with hs | ⟨_, _, _, _, _, hle⟩ <;> omega
  | m' + 2, ih, ψ, h, hsupp =>
    rcases projsep ψ with hs | ⟨a, z, μ, ha, _, hle⟩
    · omega
    · obtain ⟨φ, hφ, hrank⟩ := h.exists_wLike_le (z := z) (μ := μ) ha
      have := ih m' (by omega) φ hφ
      omega

/-- `χ(W_n) ≥ ⌈n/2⌉`. -/
theorem w_lower (n : ℕ) : (n + 1) / 2 ≤ stabRankP 2 (wVec n) :=
  w_weighted_lower n _ (wVec_wLike n)

/-- **The linear lower bound for Dicke states** (Corollary `thm:linear`):
    `χ(D(n, k)) ≥ ⌈(n - k + 1)/2⌉` for `1 ≤ k ≤ n`, by slicing `k - 1`
    coordinates to `1`. -/
theorem dicke_linear_lower (n k : ℕ) (hk : 1 ≤ k) (hkn : k ≤ n) :
    (n - k + 2) / 2 ≤ stabRankP 2 (dickeVec n k) := by
  induction k generalizing n with
  | zero => exact absurd hk (by norm_num)
  | succ k ih =>
    rcases Nat.eq_zero_or_pos k with rfl | hkpos
    · have h := w_lower n
      rw [wVec] at h
      rw [show n - (0 + 1) + 2 = n + 1 by omega]
      exact h
    · obtain ⟨n', rfl⟩ : ∃ n', n = n' + 1 := ⟨n - 1, by omega⟩
      have h1 := ih n' hkpos (by omega)
      have h2 := stabRankP_dickeVec_le_succ_right n' k
      calc (n' + 1 - (k + 1) + 2) / 2 = (n' - k + 2) / 2 := by congr 1; omega
        _ ≤ stabRankP 2 (dickeVec n' k) := h1
        _ ≤ stabRankP 2 (dickeVec (n' + 1) (k + 1)) := h2

end StabRank
