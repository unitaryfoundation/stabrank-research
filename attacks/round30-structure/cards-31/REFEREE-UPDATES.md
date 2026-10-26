# Referee Updates for Route 26 Cards (`S2180`–`S2183`) and Related Cards (`S1546`, `S1322`)

**Referee Report:** `attacks/round30-structure/31-referee26-off-support-lifts.md` (§1)  
**Date:** 2026-10-14

Per the Round 30 rules, `ledger/` was not modified directly. When merging `attacks/round30-structure/cards-31/`, apply the following referee verdicts, minor fixes, status promotions, and History updates from `attacks/round30-structure/31-referee26-off-support-lifts.md`:

---

## 1. `S2180` (`ledger/cards/S2180-affine-linear-walsh-slice-coupling-law.md`)
- **Verdict:** `Minor fix`
- **Status update:** `status: refereed`
- **Add to `referees:`** `[attacks/round30-structure/31-referee26-off-support-lifts.md]`
- **Add to `related:`** `S2280, S2281, S2282`
- **Minor fixes to Statement / Description:**
  1. In item (2) of Statement and Description, replace the normalisation factor $2^{-k}$ in $s'(x,z) := 2^{-k}\sum_{y\in\mathbb{F}_2^k}(-1)^{z\cdot y}\varphi(y)\tilde{s}(x,y)$ by $\sigma^{-1}$ ($s'(x,z) := \sigma^{-1}\sum_{y\in\mathbb{F}_2^k}(-1)^{z\cdot y}\varphi(y)\tilde{s}(x,y)$) so that $s'(\cdot, 0) = r$ and $s'(x,z) \in \{0\} \cup \mu_4$, matching `S1680` (`S0373`(2)).
  2. In item (2) of Statement and Description, replace $\dim U = k - d$ (where $2^d = |\sigma|^2$) by the exact Parseval dimension formula $\dim U = k + \dim\mathrm{supp}(\tilde{s}) - \dim W - h = k + d - h$, where $d = \dim\mathrm{supp}(\tilde{s}) - \dim W \in \{0,\dots,k\}$ is the vertical fibre dimension and $h = v_\varpi(\sigma) \in \{0,\dots,2k\}$ satisfies $|\sigma|^2 = 2^h$ (at $k=1, \varphi=(1,i), \tilde{s}=r\otimes(1,1)$, $d=1$ and $h=1$ give $\dim U = 1 \ne k-d = 0$; when $\varphi = \mathbf{1}_k$ and $h = 2d$, $k+d-h = k-d$).
- **Append to `## History`:**
  - `2026-10-14 refereed with minor fixes by round 30 route 31 (attacks/round30-structure/31-referee26-off-support-lifts.md Section 1.2): computational-slice parallel-coset rigidity (1) and Walsh-slice linear subspace U <= F_2^k and F_2-linear homomorphisms alpha: U -> F_2^n/W, beta: U -> W^* (2) verified; fixed normalisation factor 2^{-k} -> sigma^{-1} and Parseval dimension formula dim U = k + dim supp(tilde s) - dim W - h (with k=1 counterexample to dim U = k - d). Status set to refereed.`

---

## 2. `S2181` (`ledger/cards/S2181-canonical-glk-tensor-factorization-stabilizer-functionals.md`)
- **Verdict:** `Minor fix`
- **Status update:** `status: refereed`
- **Add to `referees:`** `[attacks/round30-structure/31-referee26-off-support-lifts.md]`
- **Minor fix / sharpening to Statement / Description:**
  - Note in item (1) of Statement and Description that the $k_0 = 2$ core $\varphi_{\mathrm{core}}(y_1, y_2) = (1,1,i,-i) = i^{y_1}(-1)^{y_1 y_2}$ (as well as Subcase 2b when $q(e_1) = 1$) factors further under the single CNOT $(y_1, y_2) \mapsto (y_1 \oplus y_2, y_2) \in \mathrm{GL}_2(\mathbb{F}_2)$ into $(1, -i, i, 1) = (1, i) \otimes (1, -i)$. Consequently, **every** full-support stabilizer functional $\varphi \in \mu_4^{2^k}$ with linear part $\ell \ne 0$ (as well as every functional for odd $k$) splits off a 1-ancilla tensor factor $(1, \pm 1)$ or $(1, \pm i)$ under $\mathrm{GL}_k(\mathbb{F}_2)$, and the real non-degenerate quadratic CZ states $(Z^{c_1}\otimes Z^{c_2})\varphi_{\mathrm{CZ}}$ are the **only** indecomposable 2-ancilla blocks under $\mathrm{GL}_k(\mathbb{F}_2)$.
- **Append to `## History`:**
  - `2026-10-14 refereed with minor fix by round 30 route 31 (attacks/round30-structure/31-referee26-off-support-lifts.md Section 1.3): odd-k 1-ancilla tensor splitting and factored-contraction descent (2) verified; noted that phi_core = (1,1,i,-i) factors under CNOT (y_1,y_2) -> (y_1^y_2, y_2) into (1,i) otimes (1,-i), so every full-support functional with l != 0 splits off a 1-ancilla factor and (Z^{c_1} otimes Z^{c_2}) phi_CZ is the unique indecomposable 2-ancilla block under GL_k(F_2). Status set to refereed.`

---

## 3. `S2182` (`ledger/cards/S2182-disjoint-support-01-slice-partitions-and-carry-rank.md`)
- **Verdict:** `Correct`
- **Status update:** `status: refereed`
- **Add to `referees:`** `[attacks/round30-structure/31-referee26-off-support-lifts.md]`
- **Minor note in Description:**
  - Note that in general $h_l = v_\varpi(\sigma_l)$ ranges in $\{0, 1, \dots, 2k\}$ (`S1320`(1)).
- **Append to `## History`:**
  - `2026-10-14 refereed Correct by round 30 route 31 (attacks/round30-structure/31-referee26-off-support-lifts.md Section 1.4): disjoint-support 0/1 slice partition rank monotonicity chi(f) <= chi(tilde f) (1) and carry rank attainment chi(tilde c_j) = |tilde W_j| under lossless lifts in V (2) verified line-by-line. Status set to refereed.`

---

## 4. `S2183` (`ledger/cards/S2183-norm-nonincreasing-block-twist-and-deep-atom-obstruction.md`)
- **Verdict:** `Minor fix`
- **Status update:** `status: refereed`
- **Add to `referees:`** `[attacks/round30-structure/31-referee26-off-support-lifts.md]`
- **Add to `related:`** `S2280, S2281, S2282, S2283`
- **Minor fixes to Statement / Description:**
  1. In the Statement preamble, replace $M = 2L + 4$ and $a_{\max}(V) = L + 2 = M/2$ by the standard two-strand chain formulas $M = 4L + 2$ (`S0663`) and $a_{\max}(V) = 2(L+1) = (M+2)/2$ in $\varpi$-valuation (`S0100`), and cite `S0921` (already in `uses:`) for $\max_{t \in V \cap \{0,1\}^{2^n}} \chi(t) \le 2L+2 < 4L+2$.
  2. In item (1), note that on $N_0 \times \{0\}$ both $u^0$ and $u'^0$ are supported on $G_0 \times \{0\}$, and by the $\bmod\,\varpi^2$ valuation-tower lock (`S2280`(1), `S2282`(3)), $s'_{u'^0}(x,z) = -s'_{u^0}(x,z)$ on $N_0 \times \{0\}$ for all $z \in \mathbb{F}_2^k$, so $\tilde{t}(x,\cdot) = (\gamma/\sigma_{u^0})\tilde{s}_{u^0}(x,\cdot) = \mathbf{1}_{F_x}$ is a single stabilizer state and $\gamma \in B_0(\varphi) \subseteq \{0\} \cup \mu_4\varpi^{\{0,\dots,2k\}}$.
  3. In item (2), replace $H^m_a \times \{m\}$ (which has piece multiplicity $3$: $B^{m-1}_a, u'^m_a, B^m_a$) by $N^m_a \times \{m\}$ ($1 \le m \le L-1$, covered by $B^{m-1}_a, u'^m_a$) alongside $N_0 \times \{0\}$; drop the unnecessary restriction $L \ge k$ (since $h_l = v_\varpi(\sigma_l) \ge 0$ gives $v_\varpi(\tilde{\alpha}_l) = v_\varpi(x_l) - h_l \le v_\varpi(x_l) \le -3$ for all $L \ge 1$ and $k \ge 1$); and use the direct $2\times 2$ Cramer minor bound $v_\varpi(\Delta) \le 2$ for linearly independent stabilizer states $g_1, g_2 \in (\{0\}\cup\mu_4)^{2^k}$ (`S2282`, Section 1.5).
- **Append to `## History`:**
  - `2026-10-14 refereed with minor fixes by round 30 route 31 (attacks/round30-structure/31-referee26-off-support-lifts.md Section 1.5): fixed two-strand parameters M = 4L+2 and a_max(V) = 2(L+1), multiplicity-2 atom list (N_0 x {0} and N^m_a x {m} for 1 <= m <= L-1), valuation sign v_varpi(tilde alpha_l) = v_varpi(x_l) - h_l <= -3 (removing L >= k), and 2x2 Cramer minor bound v_varpi(Delta) <= 2; support-preservation hypothesis subsequently eliminated via the mod-varpi cascade in S2280-S2283. Status set to refereed.`

---

## 5. Related Open Cards (`S1546`, `S1322`)
- **`S1546` (`ledger/cards/S1546-Q-two-ancilla-mixed-lifts-of-deep-two-strand-vectors.md`):**
  - Add `S2280, S2281, S2282, S2283` to `related:`.
  - Append to `## History`: `2026-10-14 progress in round 30 route 31 (attacks/round30-structure/31-referee26-off-support-lifts.md Sections 2-3, S2280-S2283): proved via the 2-adic mod-varpi indicator cascade and direction-space decoupling that k_0(z) = 0 forces complete support preservation supp(o_l) = A_l across all M = 4L+2 pieces, and that k_0(z) = 0 is forced for all z whenever gamma != 0 (under phi = 1_k or b_z in V) or gamma != 0 mod 2 (under any phi in mu_4^{2^k}), forcing tilde t(x,.) on N_0 x {0} and N^j_a x {j} to be single stabilizer states and excluding lifts in V whenever gamma or n^j_a lies outside {0} u mu_4 varpi^{{0,..,2k}}.`
- **`S1322` (`ledger/cards/S1322-Conj-lossless-lifts-require-bounded-depth.md`):**
  - Add `S2280, S2281, S2282, S2283` to `related:`.
