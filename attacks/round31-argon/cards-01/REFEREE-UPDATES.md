# Proposed Updates to Existing Ledger Cards (`S1702`, `S1703`, `S1704`, `S1710`, `S1422`, `S0059`)

Per the multi-agent ledger rules, `## Statement` is never touched; below are the exact frontmatter (`related:`), `## Description`, and `## History` additions for the coordinator to apply when merging `cards-01/S2300`–`S2306`.

---

## 1. `ledger/cards/S1702-mod3-targets-exponential-coefficient-mass.md`
- **Frontmatter `related:`**: append `S2301, S2304, S2305`
  ```yaml
  related: [S1483, S1700, S1703, S1704, S1421, S2301, S2304, S2305]
  ```
- **Append to `## Description`**:
  > Combined with the subexponential stabilizer rank–extent bound $\xi(|v\rangle)\le 2^{12\sqrt{k\log_2(2k)}}\||v\rangle\|^2$ of Sinha and Lovitz (`arXiv:2610.06819`, [[S2301]]) and the uniform span-capture bound [[S2305]], this exponential extent lower bound yields **unconditional** $\Omega(n^2/\log n)$ lower bounds on both the exact stabilizer rank $\chi(t^{(n)}_{3,j})=\chi(\hat t^{(n)}_{3,j})=\chi(H^{\otimes n}\hat t^{(n)}_{3,j})$ and the approximate stabilizer rank $\chi_\delta(\hat t^{(n)}_{3,j})=\chi_\delta(H^{\otimes n}\hat t^{(n)}_{3,j})$ for all $0\le\delta<\sqrt{1-\delta_j}\to\sqrt{2/3}$ ([[S2304]]).
- **Append to `## History`**:
  ```markdown
  - 2026-10-22 round 31 agent 01: linked to [[S2301]], [[S2304]], [[S2305]] (unconditional $\Omega(n^2/\log n)$ exact and approximate stabilizer rank lower bounds for $t^{(n)}_{3,j}$ and its Fourier transform).
  ```

---

## 2. `ledger/cards/S1703-Q-coefficient-control-polynomial-in-rank.md`
- **Frontmatter `related:`**: append `S2301, S2304, S2305`
  ```yaml
  related: [S1700, S1702, S1704, S1483, S1425, S0340, S0180, S2301, S2304, S2305]
  ```
- **Append to `## Description`**:
  > Sinha and Lovitz (`arXiv:2610.06819`, [[S2301]]) prove the unconditional subexponential bound $\xi(\hat f)\le 2^{12\sqrt{\chi(f)\log_2(2\chi(f))}}$, i.e. $L_\mu(f)\le\sqrt{\delta(f)}2^{6\sqrt{\chi(f)\log_2(2\chi(f))}}$ for every $0/1$ vector $f$ (achieved by replacing clusters of the original stabilizer states with orthonormal stabilizer bases of containing stabilizer codes), resolving the Mehraban–Tahmasbi rank–fidelity conjecture ([[S2305]]) and giving $\chi(t^{(n)}_{3,j})=\Omega(n^2/\log n)$ unconditionally ([[S2304]]). The polynomial question $L_\mu(f)\le C\chi(f)^\gamma$ here corresponds to improving the exponent $\tilde O(\sqrt{\chi})$ in [[S2301]] to $O(\log\chi)$ on $0/1$ targets.
- **Append to `## History`**:
  ```markdown
  - 2026-10-22 round 31 agent 01: noted Sinha-Lovitz subexponential bound $L_\mu(f)\le\sqrt{\delta(f)}2^{6\sqrt{\chi\log_2(2\chi)}}$ ([[S2301]], [[S2304]], [[S2305]]).
  ```

---

## 3. `ledger/cards/S1704-coefficient-control-implies-exponential-T-bound.md`
- **Frontmatter `related:`**: append `S2301, S2304`
  ```yaml
  related: [S1483, S1700, S1425, S1426, S2301, S2304]
  ```
- **Append to `## Description`**:
  > Replacing the polynomial hypothesis [[S1703]] by the unconditional subexponential bound $\xi(\hat f)\le 2^{12\sqrt{\chi\log_2(2\chi)}}$ of Sinha and Lovitz ([[S2301]]) gives the unconditional bound $\chi(t^{(n)}_{3,j})=\Omega(n^2/\log n)$ of [[S2304]] (and $\chi(T^{\otimes m})=\Omega(m^2/\log m)$ via [[S1420]] or [[S2305]]).
- **Append to `## History`**:
  ```markdown
  - 2026-10-22 round 31 agent 01: linked to unconditional $\Omega(n^2/\log n)$ companion [[S2304]] via [[S2301]].
  ```

---

## 4. `ledger/cards/S1710-gram-conditioned-decompositions-degree-and-mod3-length.md`
- **Frontmatter `related:`**: append `S2300, S2301, S2304`
- **Append to `## Description`**:
  > Sinha and Lovitz (`arXiv:2610.06819`, [[S2300]]–[[S2301]]) bypass ill-conditioned Gram matrices of the supplied stabilizer states by greedily merging overlapping stabilizer codes at threshold $(2k)^{-1}$ and replacing clusters by orthonormal code bases plus randomized Pauli block elimination, yielding $\xi(\hat f)\le 2^{12\sqrt{k\log_2(2k)}}$ and $\chi(t^{(n)}_{3,j})=\Omega(n^2/\log n)$ unconditionally ([[S2304]]).
- **Append to `## History`**:
  ```markdown
  - 2026-10-22 round 31 agent 01: linked to [[S2300]], [[S2301]], [[S2304]].
  ```

---

## 5. `ledger/cards/S1422-level-counting-cap-every-target.md` and `ledger/cards/S0059-lambda-plus-route-retired.md`
- **`S1422` frontmatter `related:`**: append `S2301, S2304`
- **`S0059` frontmatter `related:`**: append `S2300, S2301` (noting that while target-relative straightening of the *original* summands is Bravyi–Gosset-hard per `S0059`, Sinha–Lovitz `S2300`–`S2301` achieves subexponential extent $\xi(|v\rangle)\le 2^{12\sqrt{k\log_2(2k)}}\||v\rangle\|^2$ by replacing clusters of summands with new stabilizer states inside merged stabilizer codes).
