---
id: S3483
title: Upward zero-support singleton pinning, deeper avoidance, and odd-k even-swap Pauli contraction synthesis
kind: theorem
status: refuted
referees: []
priority: high
tags: [dicke-state, singleton-pinning, zero-support-kernel, phantom-vacuum, swap-pruning, pauli-contraction, synthesis]
uses: [S2303, S2362, S2620, S2621, S2622, S2760, S2761, S2762, S2763, S2764, S2960, S2961, S2962, S2963, S2964, S3143, S3144, S3183, S3185]
related: [S0045, S2149, S3480, S3481, S3482, S0001, S0004, S0041]
proofs: [attacks/round32-krypton/12-writeup-dicke-hull-codes-and-sunflowers.md, writeup/dicke_hull_codes_and_sunflowers.tex]
date: 2026-10-26
round: attacks/round32-krypton
superseded_by: S2761
statement_sha: e8e944271ccdb1f1
---

## Statement

Let $A = a_0 + V \subseteq \mathbb{F}_2^n$ be an affine flat with $A \cap \Lambda_k \neq \emptyset$ ($k \ge 1$), let $x_0 \in A \cap \Lambda_k$ be a basepoint with support $I_0 = \operatorname{supp}(x_0)$ ($|I_0|=k$) and zero-support $Z_0 = [n] \setminus I_0$ ($|Z_0| = n-k$), and let $\mu_0(x_0) \le k$ be the number of distinct non-zero column classes of $V$ on $I_0$. Define the upward zero-support kernel subflat $E_{\ker}^{(0)}(x_0) := x_0 + V_{\ker}^{(0)}(x_0)$, where $V_{\ker}^{(0)}(x_0) := \{v \in V : v|_{I_0} = 0\}$. Then:

1. **Upward Zero-Support Singleton Layer Pinning and Deeper-Subflat $\Lambda_k$-Avoidance (`S2960`, `S2961`, `S2962`, `S3183`)**:
   - Every $x = x_0 + v \in E_{\ker}^{(0)}(x_0)$ satisfies $|x| = k + |v|_{Z_0}| \ge k$, with equality if and only if $v = 0$. Thus
     $$
     E_{\ker}^{(0)}(x_0) \cap \Lambda_k = \{x_0\}, \qquad E_{\ker}^{(0)}(x_0) \cap \Lambda_{<k} = \emptyset, \qquad \operatorname{codim}_A\!\left(E_{\ker}^{(0)}(x_0)\right) = \operatorname{rk}(V|_{I_0}) \le \mu_0(x_0) \le k.
     $$
   - For any subset $T' \subseteq Z_0$ such that the coordinate projections $v \mapsto v_j$ ($j \in T'$) are $\mathbb{F}_2$-linearly independent on $V_{\ker}^{(0)}(x_0)$ and the deeper subflat $A_{T'} := \{x \in A : x_j = 1 \;\forall j \in T'\}$, the intersection $E_{T'}(x_0) := E_{\ker}^{(0)}(x_0) \cap A_{T'}$ satisfies $E_{T'}(x_0) \cap \Lambda_k = \emptyset$, $E_{T'}(x_0) \subseteq \Lambda_{\ge k + |T'|}$, and $\operatorname{codim}_A(E_{T'}(x_0)) = \operatorname{rk}(V|_{I_0}) + |T'| \le \mu_0(x_0) + |T'|$.

2. **Monotone Column-Class Growth and Phantom-Vacuum Degree Drop (`S2963`, `S2964`, `S3185`)**:
   - Under any restriction to a hyperplane subflat $A^{(t)} = a_0^{(t)} + V^{(t)} \subset A^{(t-1)}$ containing $x_0$, the number of distinct non-zero column classes on $I_0$ obeys $\mu_0(A^{(t)}) \le \mu_0(A^{(t-1)})$, with strict drop if and only if the defining parity check $\gamma_t$ belongs to the column-span of $V^{(t-1)}|_{I_0}$.
   - For any stabilizer state $|\psi\rangle$ supported on $A$ with degree-$\le 2$ polynomial phase $\Phi(u)$ and any phantom-vacuum state $|\Psi\rangle = |D_k^n\rangle + \sum_{j > k} |\Phi_j\rangle$, the restricted projection $P_{E_{\ker}^{(0)}(x_0)}$ satisfies $P_{E_{\ker}^{(0)}(x_0)}|D_k^n\rangle = |x_0\rangle$ and $\operatorname{deg}(P_{E_{\ker}^{(0)}(x_0)}\psi) \le d(A) - \operatorname{rk}(V|_{I_0})$.

3. **Unconditional Arbitrary-$\mu_0$ Swap-Pair and Zero-Block Kernel Pruning (`S3143`, `S3144`)**: Whenever $d(A) \ge \mu_0(x_0) + 2$, if $Z_0$ contains either a non-constant swap class $C_\beta$ of size $|C_\beta| \ge 2$ on $V_{\ker}^{(0)}(x_0)$ or an even-weight direction $v_* \in V_{\ker}^{(0)}(x_0)$ with $|v_*|_{Z_0}| \ge 2$, choosing $j_* \in \operatorname{supp}(v_*|_{Z_0})$ produces a subflat $E_{\mathrm{prune}}(x_0) := \{x \in E_{\ker}^{(0)}(x_0) : x_{j_*} = 1\}$ of relative codimension $\operatorname{codim}_A(E_{\mathrm{prune}}(x_0)) = \operatorname{rk}(V|_{I_0}) + 1 \le \mu_0(x_0) + 1$ with $E_{\mathrm{prune}}(x_0) \cap \Lambda_{\le k+1} = \emptyset$ and $E_{\mathrm{prune}}(x_0) \subseteq \Lambda_{\ge k+2}$.

4. **Odd-$k$ $(k+1)$-Qubit Even-Swap Pauli Contraction (`S2303`, `S2362`, `S2620`, `S2621`, `S2622`, `S2760`, `S2761`, `S2762`, `S2763`, `S2764`)**: Let $k \ge 3$ be odd, let $|\Psi\rangle = |D_k^n\rangle + |\Phi_{\mathrm{even}}\rangle$ where $|\Phi_{\mathrm{even}}\rangle$ is supported exclusively on even Hamming weights ($\Lambda_{\equiv 0 \pmod 2}$), let $I_+ \in \binom{[n]}{k-1}$, and let $\{a,b\} \subseteq [n] \setminus I_+$ be two distinct outside qubits. For the $(k+1)$-qubit Pauli operator $P_{I_+ \cup \{a,b\}} = \bigotimes_{i \in I_+} Z_i \otimes \sigma_a \otimes \sigma_b'$ with $\sigma_a, \sigma_b' \in \{X,Y\}$,
   $$
   \langle \Psi | P_{I_+ \cup \{a,b\}} | \Psi \rangle = \langle D_k^n | P_{I_+ \cup \{a,b\}} | D_k^n \rangle = \begin{cases} 2(-1)^{k-1} = +2 & \text{if } (\sigma_a, \sigma_b') \in \{(X,X), (Y,Y)\}, \\ 0 & \text{if } (\sigma_a, \sigma_b') \in \{(X,Y), (Y,X)\}. \end{cases}
   $$
   Consequently, if $\{a,b\}$ is a swap pair of a stabilizer term $|\psi_t\rangle$ ($e_a + e_b \in V_t$) and $E_{I_+,a,b} := \{x \in A_t : x|_{I_+} = \mathbf{1}_{I_+},\; x_a + x_b = 1\}$ is isolated from all other stabilizer terms, the $(X_a Y_b + Y_a X_b)$ and $(X_a X_b - Y_a Y_b)$ contractions vanish identically on $|\Psi\rangle$, eliminating any isolated single-term subcube protrusion on $E_{I_+,a,b}$.

## Proof

Full self-contained proofs of all four parts are given in Section 4 (Definition 4.1, Theorems 4.2, 4.3, 4.6, and 4.7, and Propositions 4.4 and 4.5) of [`writeup/dicke_hull_codes_and_sunflowers.tex`](../../../writeup/dicke_hull_codes_and_sunflowers.tex), synthesizing `S2303`, `S2362`, `S2620`–`S2622`, `S2760`–`S2764`, `S2960`–`S2964`, `S3143`, `S3144`, `S3183`, and `S3185`.

## Notes

- Compiled in Round 32 (`krypton`) by Agent 12 as Pillar 4 (Section 4) of `writeup/dicke_hull_codes_and_sunflowers.tex`.

## Evidence

- 2026-10-29 refuted by the coordinator referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Routes 11 and 12, Agents 11 and 12): $E_{\mathrm{prune}}$ built from $E_{\ker}$ not $E_{\mathrm{pair}}$ contains weight-$(k+1)$ points; Pauli expectation claim false for $n>k+1$

Refuted in round 35: the counterexample is in `attacks/round35-repair/succ-10-12-report.md`, under this card.

## History

- 2026-10-29 status set to `refuted` after the round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`): verdict Wrong. A corrected successor card should cite this one under `superseded_by` when written.
- 2026-10-30 attacks/round35-repair/succ-10-12-report.md: no successor; true clauses are S2761, S2960, S2764; Pauli expectation and $E_{\ker}$ pruning dropped.
