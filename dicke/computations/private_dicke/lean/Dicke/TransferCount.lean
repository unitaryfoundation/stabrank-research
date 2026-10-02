/-
The exact Toffoli count of the carry-save weight circuit: `tN n = n - h(n)`,
with `h(n) = (Nat.digits 2 n).sum` the number of ones in the binary expansion
of `n`, and the transfer theorem in the form of the note,

  `χ(D(n, k)) ≤ χ(|T⟩^{⊗ 4(n - h(n))})` for every `n` and `k ≤ n`.

The count of a bag of size `b` is `tcount b = b / 2 + tcount (b / 2)`
(`levels_nxt_eq`: one level sends `b / 2` carries up and uses that many
Toffolis), and `tcount b = b - h(b)` by strong induction with
`Nat.digits_def'` and `Nat.digit_sum_le`.
-/
import Dicke.TransferGeneral

namespace StabRank

open Stabilizer

/-- The number of ones in the binary expansion of `n`. -/
def hBits (n : ℕ) : ℕ := (Nat.digits 2 n).sum

/-- `Σ_{j ≥ 1} ⌊b / 2^j⌋`, the Toffoli count of the tree on a bag of size `b`. -/
def tcount : ℕ → ℕ
  | 0 => 0
  | b + 1 => (b + 1) / 2 + tcount ((b + 1) / 2)
decreasing_by omega

theorem tcount_zero : tcount 0 = 0 := by rw [tcount]

theorem tcount_succ (b : ℕ) : tcount (b + 1) = (b + 1) / 2 + tcount ((b + 1) / 2) := by
  rw [tcount]

theorem tcount_pos (b : ℕ) (hb : 0 < b) : tcount b = b / 2 + tcount (b / 2) := by
  obtain ⟨b', rfl⟩ := Nat.exists_eq_succ_of_ne_zero hb.ne'
  exact tcount_succ b'

/-- `tcount b = b - h(b)`. -/
theorem tcount_eq (b : ℕ) : tcount b = b - hBits b := by
  induction b using Nat.strong_induction_on with
  | _ b ih =>
    rcases Nat.eq_zero_or_pos b with rfl | hb
    · simp [tcount_zero, hBits]
    · rw [tcount_pos b hb, ih (b / 2) (Nat.div_lt_self hb (by norm_num))]
      unfold hBits
      rw [Nat.digits_def' (by norm_num) hb, List.sum_cons]
      have h1 := Nat.digit_sum_le 2 (b / 2)
      have h2 := Nat.mod_lt b (show 0 < 2 by norm_num)
      omega

/-- The next fresh wire after the tree on a bag of size `b` is `nxt + tcount b`. -/
theorem levels_nxt_eq (f : ℕ) (B : List ℕ) (nxt : ℕ) (hf : B.length ≤ f) (hnd : B.Nodup)
    (hlt : ∀ w ∈ B, w < nxt) : (levels f B nxt).2.2 = nxt + tcount B.length := by
  induction f generalizing B nxt with
  | zero =>
    have hB : B = [] := List.eq_nil_of_length_eq_zero (Nat.le_zero.mp hf)
    subst hB
    simp [levels, tcount_zero]
  | succ f ih =>
    have L := level_spec B nxt hnd hlt
    set r := level B nxt with hr
    have hC_lt : ∀ w ∈ r.carries, w < r.nxt := fun w hw => ((L.carries_mem w).mp hw).2
    have hCf : r.carries.length ≤ f := by
      rw [L.carries_length]
      omega
    have IH := ih r.carries r.nxt hCf L.carries_nodup hC_lt
    show (levels f r.carries r.nxt).2.2 = nxt + tcount B.length
    rw [IH, L.nxt_eq, L.carries_length]
    rcases Nat.eq_zero_or_pos B.length with hB | hB
    · rw [hB]
      simp [tcount_zero]
    · rw [tcount_pos _ hB]
      omega

/-- **The exact Toffoli count**: `tN n = n - h(n)`. -/
theorem tN_eq (n : ℕ) : tN n = n - hBits n := by
  have hB : ∀ w ∈ bag0 n, w < 2 * n := fun w hw => ((bag0_mem n w).mp hw).2
  have h := levels_nxt_eq n (bag0 n) (2 * n) (by rw [bag0_length]) (bag0_nodup n) hB
  rw [bag0_length, tcount_eq] at h
  unfold tN weightCircuitN
  simp only
  rw [h]
  omega

/-- **The transfer theorem of the note**: `χ(D(n, k)) ≤ χ(|T⟩^{⊗ 4(n - h(n))})`
    for every `n` and `k ≤ n`. -/
theorem dicke_transfer (n k : ℕ) (hk : k ≤ n) :
    stabRankP 2 (dickeVec n k) ≤ stabRankP 2 (magicT (4 * (n - hBits n))) := by
  rw [← tN_eq]
  exact dicke_transfer_count n k hk

end StabRank
