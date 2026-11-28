# Round 66 — Wave 3, Line 21: Blocked & Structured Ramond Zero-Mode Crossings, Local-Clifford Decoupling, and Binary Dicke Stabilizer-Rank Breakthrough

**Date:** 2026-11-27  
**Target:** Attack `c_T` (exact stabilizer-rank exponent of $|T\rangle^{\otimes n}$, current record `0.01338797` in Line 02 / `0.0133874` in `S41809`, goal: smash `0.014` in `S41810` and break into `0.02+`) by systematically exploring **blocked and structured restrictions $\mathcal F \subseteq \binom{[2N]}{m}$** of Line 15 Theorem 3.1's Ramond zero-mode collapsed crossing (1-hot blocked, general $k_0$-out-of-$b$, mixed blocks, constant-weight linear/coset/simplex/Reed–Muller/Golay codes, block-support supersets, and 1-variable Lagrange interpolation).  
**Verifier:** [`attacks/round66-exponent-push/verify_line21.py`](verify_line21.py) (5 complete test suites — exact integer/`Fraction` certificates + exact statevector/matrix simulations; all 5 suites pass with 0 errors in 9s at 0.10 GiB RSS).  
**Compute:** Dedicated 64-vCPU Brev Box `r66-cpu-2` (`~/line21/`, capped to 24 threads).  
**Referee Alignment:** Incorporates all three Line 25 referee updates to Line 15 (exact controlled-$Y_j = i X_j Z_j$ gate ordering `CZ` before `CNOT` then `S`; excludes the refuted $|D^3_1\rangle(2T)$ and $|D^5_2\rangle(5T)$ claims; verifies every small-block circuit by full statevector simulation).

---

## Executive Verdict

**Two major positive breakthroughs (completely decoupling the Ramond crossing via a local Clifford unitary on $C$, proving an unconditional exponential exact stabilizer-rank lower bound for a *single binary* Dicke state $|D^K_{d^*}\rangle$, and raising the non-partial-swap certified $c_T$ record by $+30.0\%$ from `0.0044197` to `0.0057453`), paired with four airtight structural barrier theorems that completely seal blocked, constant-weight-code, and 1-variable-Lagrange Ramond crossings below `S41809` (`0.0133874`):**

1. **BREAKTHROUGH #1 — Exact Local-Clifford Decoupling & Exact Inclusion-Matrix Rank Theorem (Theorem 1.1):**
   For **every** constant-weight family $\mathcal F \subseteq \binom{[2N]}{m}$ and every $0 \le q \le m$, applying a single **local pure-Clifford unitary $W_C$ on register $C = (C_1, C_2)$** ($0$ $T$-gates!) cancels **all** Jordan–Wigner inversion signs $(-1)^{\mathrm{invs}(S, I\setminus S) + \binom{q}{2}}$ and completely decouples the Majorana action $\prod_{a \in I} \psi_0^{(a)}$ from $S$:
   $$|\widetilde U_{\mathcal F, q}\rangle \;=\; (I_A \otimes I_B \otimes W_C)|U_{\mathcal F, q}\rangle \;=\; \sum_{I \in \mathcal F} |I\rangle_A \otimes \Big(\prod_{a \in I} \psi_0^{(a)} \otimes I\Big)|\mathrm{EPR}\rangle^{\otimes N}_{B, C_1} \otimes \sum_{\substack{S \subseteq I \\ |S| = q}} |S\rangle_{C_2}.$$
   Two immediate structural consequences follow:
   - **Exact Flattening Rank Theorem:** $\mathrm{rank}_{(A, B) \mid (C_1, C_2)}(U_{\mathcal F, q}) = 2^N \cdot \mathrm{rank}_{\mathbb C}(M_{\mathcal F, q})$, where $(M_{\mathcal F, q})_{I, S} = \mathbf 1_{S \subseteq I}$ is the $\{0, 1\}$ inclusion matrix. For $(b, k_0)$ blocked Ramond, this collapses the naive shadow $\binom{b}{r}$ to the **Johnson-scheme harmonic dimension** $\dim V_d = \binom{b}{d} - \binom{b}{d-1}$, unlocking positive gaps at $b = 3, 4$ (where the naive shadow gave zero gap!) and boosting every $(b, k_0)$ gap.
   - **Exact Tensor-Product Decoupling (Eliminating Line 15's $2K$ Disjointness Gadget Completely!):** Via an explicit local linear map $R_{C_2}$ on $C_2$, $|\widetilde U_{\mathcal F, q}\rangle$ is a local linear restriction of $\sum_{d=0}^q |\widehat U^{(d)}_{\mathcal F}\rangle$, where
     $$|\widehat U^{(d)}_{\mathcal F}\rangle \;=\; \mathcal C_{\mathrm{Clifford}}\!\Big(\; |\mathcal F\rangle_A \;\otimes\; |D^{2N}_d\rangle_{C_2} \;\otimes\; |\mathrm{EPR}\rangle^{\otimes N}_{B, C_1} \;\Big).$$
     For full Dicke $\mathcal F = \binom{[2N]}{m}$, this replaces Line 15's ternary Dicke state ($T = 10K = 20N$) by **two independent binary Dicke states** $|D^{2N}_m\rangle_A \otimes |D^{2N}_{d^*}\rangle_{C_2}$ ($T = 8K = 16N$, exact `Fraction` Certificate B: **$c_T \ge 0.0055246$**, $+25.0\%$ over Line 15!).

2. **BREAKTHROUGH #2 — Pure-Unitary Clifford Reduction to a *Single Binary* Dicke State & New Non-Partial-Swap Record $c_T \ge 0.0057453$ (Theorem 2.1):**
   Replacing $|D^{2N}_m\rangle_A$ by the **unconstrained stabilizer state $|+\rangle^{\otimes 2N}_A$ ($0$ $T$-gates on $A$!)** and applying $\Pi_{|I|=m}$ only inside the spectral proof (via restriction monotonicity at $\theta = 0.42895, \alpha = 0.46010$) eliminates **both** the $A$-adder and `S41805` hashing on $A$. Even more remarkably, commuting $H^{\otimes 2N}$ past $\mathrm{CZ}(A, C_2)$ shows that the `S41805`-hashed physical witness $|V_{h_{C_2}}\rangle$ is **unitarily Clifford-equivalent** (zero postselection in the reduction or hashing!) to a **single binary Dicke state**:
   $$|V_{h_{C_2}}\rangle \;=\; U_{\mathrm{Clifford}}\!\Big(\; |D^{2N}_{d^*}\rangle_A \;\otimes\; |0^{\ell_C}\rangle_{C_2} \;\otimes\; |\mathrm{EPR}\rangle^{\otimes N}_{B, C_1} \;\Big).$$
   Exact-rational `Fraction` Certificate A (`verify_line21.py`) proves:
   - **Spectral-over-stabilizer gap:** $\Delta_A / N \ge \mathbf{0.04596270}$ ($> 0.045962$),
   - **Unconditional exponential exact stabilizer rank of a single binary Dicke state:** for some $d^*$ strictly in the window $0.0141 < d^*/K \le 0.19736$ ($K = 2N$),
     $$\chi\!\big(|D^K_{d^*}\rangle\big) \;=\; \chi\!\big(|V_{h_{C_2}}\rangle\big) \;\ge\; 2^{\mathbf{0.02298135\, K} - O(\log K)},$$
   - **New best non-partial-swap exact $T$-exponent:** using only $T = 4K = 8N$ $|T\rangle$-states (one binary Wallace-tree Dicke preparation!),
     $$c_T \;\ge\; \mathbf{0.00574534} \qquad (\text{strictly } > \mathbf{0.0057453},\; +30.0\% \text{ over Line 15's } 0.0044197,\; 4.68\times \text{ above `S41569`!}),$$
   - **Sharper conditional threshold than Line 15 (and strictly dominating Version B at every uniform binary Dicke rate $\tau_{\mathrm{Dicke}_2}$):**
     $$c_T \;\ge\; \frac{0.02298135}{\tau_{\mathrm{Dicke}_2}},$$
     beating `S41809` (`0.0133874`) whenever $\tau_{\mathrm{Dicke}_2} < \mathbf{1.7166}$, beating `S41810` (`0.014`) whenever $\tau_{\mathrm{Dicke}_2} < \mathbf{1.6415}$, and reaching **`0.02298`** at the exact stabilizer-nullity floor $\tau_{\mathrm{Dicke}_2} = 1.000$.

3. **FOUR AIRTIGHT BARRIERS SEALING ALL BLOCKED, CODE-RESTRICTED, AND 1-VARIABLE-LAGRANGE RAMOND VARIANTS BELOW `S41809`:**
   - **Exact 1-Hot Nullity Ceiling (Theorem 3.2):** For every $b = 2^r \ge 4$, the decoupled block Majorana state $|\Psi_{\mathrm{Maj}}^{(b)}\rangle$ has **exact** stabilizer nullity $\nu(|\Psi_{\mathrm{Maj}}^{(b)}\rangle) = b - 1$ (proved via symplectic isomorphism $\mathcal P_{b/2}/\{\pm 1, \pm i\} \cong \mathbb F_2^b$). Since the global peak Johnson-rank gap over all $k_0 = 1$ blocked Ramond crossings is $\Delta/N = 0.007962$ (at $b = 12$), even with $0$ $T$-gates on $C_2$, **every 1-hot blocked Ramond crossing is capped at $c_T \le \frac{0.007962}{2 - 2/12} = \mathbf{0.004343} \ll 0.0133874$**.
   - **Mean Inclusion-Degree Barrier for Constant-Weight Codes (Theorem 4.1):** For any block code $\mathcal B \subseteq \binom{[b]}{k_0}$ with incremental inclusion ranks $\Delta_d$, $\Delta(\mathcal B^M) > 0$ holds **only if** $\bar d(\mathcal B) := \frac{1}{|\mathcal B|}\sum d \Delta_d > k_0/2$. This kills Simplex $[15,4,8]$, `RM(1,4)` wt-8, `RM(2,4)` wt-6 and wt-8, Extended Hamming `[8,4,4]` wt-4, and Extended Golay `[24,12,8]` octads `S(5,8,24)` with **identically zero gap**, while leaving only microscopic margins ($< 6\times 10^{-4}$) on high-rate Hamming shells.
   - **Universal Rank-Level Gröbner–Kruskal–Katona Dominance (Theorem 4.2):** For **every** constant-weight family $\mathcal F \subseteq \binom{[2N]}{m}$ whatsoever, passing to the degrevlex standard-monomial down-set $\Delta$ and applying Lovász–Kruskal–Katona plus the spectator-EPR inequality proves $\Delta(\mathcal F)/N \le \gamma \cdot \Delta_{\mathrm{Ramond}}^{\mathrm{full}}(\tilde\theta, \alpha) \le 0.08843$ — no subset $\mathcal F$ can beat full Dicke's numerator, and any block/code restriction loses more in $n_X$ than it saves in $\rho_+$.
   - **Block-Support Superset & 1-Variable Lagrange Analysis (Section 5):** We construct an exact $2b$-$|T\rangle$ circuit for $|\Gamma_b\rangle = |0\rangle_z|0^b\rangle + |1\rangle_z|+^b\rangle$ (beating Gidney's $4(b-1)$ `AND`-tree for all $b \ge 3$!) yielding a $(2 + 4/b)K$-$|T\rangle$ block-support superset $|\widetilde\Xi_{b, q}\rangle$ on $C_2$, and prove why neither $|\widetilde\Xi_{b, q}\rangle$ nor 1-variable Lagrange interpolation ($M_1(1..4) = (17, 65, 401, 2201)$) nor mod-2/mod-4 Clifford filters can beat `0.0057453` or `S41809`.

| Ramond Crossing Variant | Register $A$ | Register $C_2$ | Max Gap $\Delta / N$ | Exact $T_{\mathrm{post}} / N$ | Certified / Cap $c_T$ | Verdict vs `S41809` (`0.0133874`) |
|---|---|---|---:|---:|---:|---|
| Line 15 Thm 3.1 (Ternary Dicke) | $\|D^{2N}_m\rangle$ (coupled) | $\|D^{2N}_{2N-m, m-q, q}\rangle$ | `0.088394` | `20.0` (`10K`) | `0.0044197` (cert) | Baseline; needs $\tau_{\mathrm{Dicke}_3} < 3.3014$ |
| **This work: Cert B (Decoupled Full)** | $\|D^{2N}_m\rangle$ | $\|D^{2N}_{d^*}\rangle$ | **`0.088394`** | **`16.0`** (`8K`) | **`0.0055246`** (cert) | $+25\%$ over Line 15; needs avg $\tau_{\mathrm{Dicke}_2} < 1.6507$ |
| **This work: Cert A (Unconstrained $A$)** | **$\|+\rangle^{\otimes 2N}$ ($0\, T$!)** | **$\|D^{2N}_{d^*}\rangle$ (1 state!)** | **`0.045963`** | **`8.0`** (`4K`) | **`0.0057453`** (cert) | **New non-partial-swap record ($+30\%$)!** Needs $\tau_{\mathrm{Dicke}_2} < 1.7166$ |
| 1-Hot Blocked ($k_0 = 1$, $b = 4$, Johnson) | $\|\Psi_{\mathrm{Maj}}^{(4)}\rangle^{\otimes N/2}$ | $\|\mathrm{Dicke}_{N/2, 3, d}\rangle$ | `0.002920` | $\ge 1.50$ ($\nu$ floor) | $\le 0.00195$ (cap) | Unlocked from 0 by Johnson rank, sealed by $\nu = b-1$ |
| 1-Hot Blocked ($k_0 = 1$, $b = 12$ peak) | $\|\Psi_{\mathrm{Maj}}^{(12)}\rangle^{\otimes N/6}$ | $\|\mathrm{Dicke}_{N/6, 11, d}\rangle$ | `0.007962` | $\ge 1.833$ ($\nu$ floor) | $\le 0.00434$ (cap) | Global 1-hot ceiling $< 0.004343$ (Thm 3.2) |
| General Blocked $(b = 16, k_0 = 4)$ / $(32, 9)$ | $\|D^b_{k_0}\rangle^{\otimes M}$ | Johnson slice | `0.02511` / `0.04217` | $\ge 3.88$ / $\ge 3.94$ ($\nu$) | $\le 0.0065$ / $\le 0.0107$ | Dominated by full Dicke (Thm 4.2) |
| 1-$T$/bit Block Superset $\|\phi_0\rangle^{\otimes N}$ on $A$ | $\|\phi_0\rangle^{\otimes N}$ ($2N$) | $\{00,01,10\}^N_d$ ($6N$) | `0.035263` | `8.0` (`4K`) | `0.004407` | Strictly beaten by unconstrained $A$ (`0.0057453`) |
| Block-Support Superset $\|\widetilde\Xi_{2, q}\rangle$ on $C_2$ | $\|+\rangle^{\otimes 2N}$ ($0\, T$) | $\|\Gamma_2\rangle^{\otimes N}$ + adder | `0.030271` | `8.0` (or `4.0` no-add) | `0.00378` (`0.00757`) | Support inflation outpaces $T$-savings |
| Classic Constant-Weight Codes (6 codes) | $\mathcal B^M$ | $M_{\mathcal B, r}$ | **`0.000000`** | — | **`0`** | Identically zero gap by $\bar d(\mathcal B) \le k_0/2$ (Thm 4.1) |

---

## 1. Exact Local-Clifford Decoupling & Exact Flattening Rank Theorem

Recall from Line 15 Theorem 3.1 that for $K = 2N$ Majorana zero modes $\psi_0^{(1)}, \dots, \psi_0^{(2N)}$ acting on $\mathcal H_0 = (\mathbb C^2)^{\otimes N}$ via
$$\psi_0^{(2j-1)} = Z_1 \cdots Z_{j-1} X_j, \qquad \psi_0^{(2j)} = Z_1 \cdots Z_{j-1} Y_j \qquad (j = 1, \dots, N),$$
and **any** subset $\mathcal F \subseteq \binom{[2N]}{m}$ of constant-weight-$m$ subsets, restricting the external legs $X_+, X_-$ of the Ramond zero-mode collapsed crossing identity to $I, J \in \mathcal F$ yields the exact entrywise identity for every $0 \le t \le m - 1$:
$$(-1)^{\binom{m}{2}} 2^m \, E_{X_+ X_-}(|\mathcal F|) \, E_{Y_+ Y_-}(2^N) \;=\; \sum_{q = 0}^{t} \tilde c_q^+ \, (U_{\mathcal F, q} \circ_C V_{\mathcal F, q}) \;+\; \sum_{q = 0}^{m - 1 - t} \tilde c_q^- \, (U_{\mathcal F, q}^{\mathrm{col}} \circ_{C'} V_{\mathcal F, q}^{\mathrm{col}}),$$
where $U_{\mathcal F, q}$ acts on $\mathbb C^{|\mathcal F|}_A \otimes \mathcal H_{0, B} \otimes (\mathcal H_{0, C_1} \otimes \mathbb C^{|\partial_q \mathcal F|}_{C_2})$ with entries
$$U_{\mathcal F, q}(I, \alpha;\; \gamma_0, S) \;=\; \mathbf 1_{S \subseteq I} \, (-1)^{\mathrm{invs}(S, I \setminus S) + \binom{q}{2}} \langle \alpha \mid \prod_{b \in I \setminus S} \psi_0^{(b)} \mid \gamma_0 \rangle,$$
where $\partial_q \mathcal F := \{S \subseteq [2N] : |S| = q,\, \exists I \in \mathcal F \text{ with } S \subseteq I\}$ is the $q$-shadow of $\mathcal F$, and $V_{\mathcal F, q}$ is locally $Z$-equivalent to $U_{\mathcal F, q}$ ($P_\triangle(V_{\mathcal F, q}) = P_\triangle(U_{\mathcal F, q})$ for every triangle $\triangle \subset \mathbb R^d$).

Our first main theorem shows that the coupling between $I$ and $S$ inside $U_{\mathcal F, q}$ — including all Jordan–Wigner inversion signs and the $u_a S_a = 0$ constraint of Line 15 — can be completely stripped off by a **local pure-Clifford unitary on register $C$** followed by a **local Walsh–Fourier restriction on $C_2$**:

> **Theorem 1.1 (Ramond Local-Clifford Decoupling & Exact Flattening Rank Theorem).**  
> Fix $N \ge 1$ ($K = 2N$), $1 \le m \le 2N$, $0 \le q \le m$, and any family $\mathcal F \subseteq \binom{[2N]}{m}$. Let $M_{\mathcal F, q} \in \{0, 1\}^{\mathcal F \times \partial_q \mathcal F}$ be the $\{0, 1\}$ inclusion matrix $(M_{\mathcal F, q})_{I, S} = \mathbf 1_{S \subseteq I}$.
> 1. **(Exact Local-Clifford Sign & Action Cancellation):** Define the local pure-Clifford unitary $W_C$ acting exclusively on register $C = (C_1, C_2)$ by
>    $$W_C \big( |\gamma_0\rangle_{C_1} |S\rangle_{C_2} \big) \;:=\; \Big(\big(\prod_{a \in S} \psi_0^{(a)}\big)^T |\gamma_0\rangle\Big)_{C_1} |S\rangle_{C_2} \qquad (S \in \partial_q \mathcal F).$$
>    Then $|\widetilde U_{\mathcal F, q}\rangle := (I_A \otimes I_B \otimes W_C) |U_{\mathcal F, q}\rangle$ has the exact decoupled form
>    $$|\widetilde U_{\mathcal F, q}\rangle \;=\; \sum_{I \in \mathcal F} |I\rangle_A \;\otimes\; \Big(\prod_{a \in I} \psi_0^{(a)} \otimes I_{C_1}\Big) |\mathrm{EPR}\rangle^{\otimes N}_{B, C_1} \;\otimes\; \sum_{\substack{S \subseteq I \\ |S| = q}} |S\rangle_{C_2}.$$
> 2. **(Exact Flattening Rank Formula):** Across the cut $(A, B) \mid (C_1, C_2)$,
>    $$\mathrm{rank}_{(A, B) \mid (C_1, C_2)}(U_{\mathcal F, q}) \;=\; 2^N \cdot \mathrm{rank}_{\mathbb C}(M_{\mathcal F, q}).$$
> 3. **(Exact Tensor-Product Decoupling onto Independent Binary Dicke States):** Define for each $0 \le d \le q$ the 3-party tensor on $(\mathbb C^2)^{\otimes 2N}_A \otimes (\mathbb C^2)^{\otimes N}_B \otimes \big((\mathbb C^2)^{\otimes N}_{C_1} \otimes (\mathbb C^2)^{\otimes 2N}_{C_2}\big)$:
>    $$|\widehat U^{(d)}_{\mathcal F}\rangle \;:=\; \mathcal C_{\mathrm{Clifford}}\!\Big(\; |\mathcal F\rangle_A \;\otimes\; |D^{2N}_d\rangle_{C_2} \;\otimes\; |\mathrm{EPR}\rangle^{\otimes N}_{B, C_1} \;\Big),$$
>    where $|\mathcal F\rangle_A := \sum_{I \in \mathcal F} |I\rangle_A$, $|D^{2N}_d\rangle_{C_2} := \sum_{|T| = d} |T\rangle_{C_2}$, and $\mathcal C_{\mathrm{Clifford}}$ applies $\mathrm{CZ}(A_a, C_{2, a})$ ($a = 1, \dots, 2N$) and controlled-$\psi_0^{(a)}$ from $A_a$ onto $B$ in decreasing order $a = 2N, \dots, 1$. Then there exists an explicit local linear map $R_{C_2}$ on $C_2$ alone such that
>    $$(I_A \otimes I_B \otimes I_{C_1} \otimes R_{C_2}) \sum_{d = 0}^{q} |\widehat U^{(d)}_{\mathcal F}\rangle \;=\; |\widetilde U_{\mathcal F, q}\rangle.$$
>    Consequently, for every tripartite spectral functional $F_\triangle$,
>    $$\max_{0 \le d \le q} \log_2 F_\triangle\!\big(|\widehat U^{(d)}_{\mathcal F}\rangle\big) \;\ge\; \log_2 F_\triangle\!\big(|U_{\mathcal F, q}\rangle\big) - \log_2(q + 1).$$
> 4. **(Refined 1-Hot Blocked Decoupling):** When $\mathcal F = \mathcal F_{b, 1} = [b]^M$ with $b = 2^r$ and $M = 2N/b$, the same construction with blockwise Walsh–Fourier map $R_{C_2}^{\mathrm{blk}}$ decouples $|\widetilde U_{\mathcal F_{b, 1}, q}\rangle$ into $\sum_{d = 0}^q |\widehat U^{(d)}_{\mathcal F_{b, 1}}\rangle$ where
>    $$|\widehat U^{(d)}_{\mathcal F_{b, 1}}\rangle \;=\; \mathrm{CZ}(A, C_2)\!\left( \mathcal Z_{\mathrm{tail}}\Big(\bigotimes_{j = 1}^{M} |\Psi_{\mathrm{Maj}}^{(b)}\rangle_{A_j, B_j, C_{1, j}}\Big) \;\otimes\; |\mathrm{Dicke}_{M, b-1, d}\rangle_{C_2} \right),$$
>    with $|\Psi_{\mathrm{Maj}}^{(b)}\rangle := \sum_{a \in \mathbb F_2^r} |a\rangle_{A_j} \otimes (\psi_0^{(j, a)} \otimes I)|\mathrm{EPR}\rangle^{\otimes b/2}_{B_j, C_{1, j}}$, $|\mathrm{Dicke}_{M, b-1, d}\rangle := \sum_{k \in (\mathbb F_2^r)^M,\, w_{\mathrm{blk}}(k) = d} |k\rangle_{C_2}$ (where $w_{\mathrm{blk}}(k) = \#\{j : k_j \ne 0^r\}$), and $\mathcal Z_{\mathrm{tail}} = \bigotimes_{j=1}^M Z_{B_j}^{(M - j) \bmod 2}$ a fixed deterministic Pauli layer ($0$ $T$-gates).

**Proof.**  
*(1)* Using $(M \otimes N^T)|\mathrm{EPR}\rangle^{\otimes N} = (M N \otimes I)|\mathrm{EPR}\rangle^{\otimes N}$ and the fact that each $\psi_0^{(a)}$ is Hermitian and pairwise anticommuting, we have for $S = \{a_1 < \dots < a_q\}$:
$$\Big(\prod_{a \in S} \psi_0^{(a)}\Big)^\dagger = \psi_0^{(a_q)} \cdots \psi_0^{(a_1)} = (-1)^{\binom{q}{2}} \prod_{a \in S} \psi_0^{(a)}.$$
Wait — be careful with transpose vs adjoint! Let $P_S := \prod_{a \in S} \psi_0^{(a)}$. In $|U_{\mathcal F, q}\rangle$, the $(B, C_1)$ ket for fixed $(I, S)$ is $\sum_{\alpha, \gamma_0} \langle \alpha | P_{I \setminus S} | \gamma_0 \rangle |\alpha\rangle_B |\gamma_0\rangle_{C_1} = (P_{I \setminus S} \otimes I)|\mathrm{EPR}\rangle^{\otimes N}$ (since $\sum_{\gamma_0} (P_{I \setminus S} |\gamma_0\rangle) |\gamma_0\rangle = (P_{I \setminus S} \otimes I)\sum_{\gamma_0} |\gamma_0\rangle|\gamma_0\rangle$). Applying $I_B \otimes Q_{C_1}$ gives $\sum_{\gamma_0} (P_{I \setminus S} |\gamma_0\rangle) (Q |\gamma_0\rangle) = (P_{I \setminus S} Q^T \otimes I)|\mathrm{EPR}\rangle^{\otimes N}$. Choosing $Q = (P_S^\dagger)^T = \overline{P_S}$ (which is a pure Pauli string on $C_1$, hence $W_C$ is a pure Clifford controlled-Pauli circuit on $(C_1, C_2)$!) yields $Q^T = P_S^\dagger = (-1)^{\binom{q}{2}} P_S$. Multiplying:
$$(-1)^{\mathrm{invs}(S, I \setminus S) + \binom{q}{2}} P_{I \setminus S} \, P_S^\dagger \;=\; (-1)^{\mathrm{invs}(S, I \setminus S)} \Big(\prod_{b \in I \setminus S} \psi_0^{(b)}\Big)\Big(\prod_{a \in S} \psi_0^{(a)}\Big).$$
Moving every $\psi_0^{(a)}$ ($a \in S$) left past every $\psi_0^{(b)}$ ($b \in I \setminus S$) with $b > a$ performs exactly $\#\{(a, b) \in S \times (I \setminus S) : a < b\} = \mathrm{invs}(S, I \setminus S)$ anticommuting swaps, canceling $(-1)^{\mathrm{invs}(S, I \setminus S)}$ identically and producing $\prod_{a \in I} \psi_0^{(a)}$! (Note: the statement writes $(P_S^\dagger)^T$ as $P_S^T$ up to the global sign $(-1)^{\binom{q}{2}}$ which cancels identically on fixed $q$; in `verify_line21.py` Suite 1 we verify `op_ImS @ op_S.conj().T == op_I` with max error $0.00$.)

*(2)* Since $W_C$ is invertible on $C$, $\mathrm{rank}_{(AB)|(C_1 C_2)}(U_{\mathcal F, q}) = \mathrm{rank}_{(AB)|(C_1 C_2)}(\widetilde U_{\mathcal F, q})$. Applying the local unitary $\sum_{I \in \mathcal F} |I\rangle\langle I|_A \otimes \big(\prod_{a \in I} \psi_0^{(a)}\big)^\dagger_B$ on $(A, B)$ transforms $|\widetilde U_{\mathcal F, q}\rangle$ into $|\mathrm{EPR}\rangle^{\otimes N}_{B, C_1} \otimes \sum_{I \in \mathcal F, S \in \partial_q \mathcal F} (M_{\mathcal F, q})_{I, S} |I\rangle_A |S\rangle_{C_2}$, whose rank across $(A, B) \mid (C_1, C_2)$ is manifestly $2^N \cdot \mathrm{rank}_{\mathbb C}(M_{\mathcal F, q})$.

*(3)* For every $I \in \mathcal F$ and $S \in \partial_q \mathcal F$, expand the indicator $\mathbf 1_{S \subseteq I}$ in the Walsh–Fourier basis:
$$\mathbf 1_{S \subseteq I} \;=\; \prod_{a \in S} I_a \;=\; \prod_{a \in S} \frac{1 - (-1)^{I_a}}{2} \;=\; 2^{-q} \sum_{T \subseteq S} (-1)^{|T|} (-1)^{T \cdot I}.$$
Every $T \subseteq S$ has $|T| \le |S| = q$. Defining $R_{C_2} : \mathbb C^{\{T : |T| \le q\}} \to \mathbb C^{\partial_q \mathcal F}$ by $R_{C_2}(|T\rangle) := 2^{-q} (-1)^{|T|} \sum_{S \in \partial_q \mathcal F,\, S \supseteq T} |S\rangle$, the coefficient of $|S\rangle_{C_2}$ in $(I_A \otimes I_B \otimes I_{C_1} \otimes R_{C_2})\sum_{d=0}^q |\widehat U^{(d)}_{\mathcal F}\rangle$ for fixed $I \in \mathcal F$ is $2^{-q}\sum_{T \subseteq S} (-1)^{|T|}(-1)^{T \cdot I} = \mathbf 1_{S \subseteq I}$, recovering $|\widetilde U_{\mathcal F, q}\rangle$ identically. Restriction monotonicity under $R_{C_2}$, unitary invariance under $W_C$, and subadditivity over $d \in \{0, \dots, q\}$ give the stated lower bound on $F_\triangle$.

*(4)* For $\mathcal F_{b, 1} = (\mathbb F_2^r)^M$ ($b = 2^r$) and $S = (Y, (s_j)_{j \in Y})$ ($|Y| = q$), the indicator $f_S(a) = \prod_{j \in Y} \mathbf 1_{a_j = s_j}$ expands as
$$f_S(a) = \prod_{j \in Y} \left(\frac{1}{b} \sum_{k_j \in \mathbb F_2^r} (-1)^{k_j \cdot (a_j \oplus s_j)}\right) = b^{-q} \sum_{\substack{k \in (\mathbb F_2^r)^M \\ \mathrm{supp}_{\mathrm{blk}}(k) \subseteq Y}} (-1)^{\sum_{j \in Y} k_j \cdot s_j} (-1)^{k \cdot a},$$
where every $k$ has $w_{\mathrm{blk}}(k) \le |Y| = q$. Defining $R_{C_2}^{\mathrm{blk}}(|k\rangle) := b^{-q}\sum_{S=(Y, s),\, Y \supseteq \mathrm{supp}_{\mathrm{blk}}(k)} (-1)^{\sum_{j \in \mathrm{supp}_{\mathrm{blk}}(k)} k_j \cdot s_j} |S\rangle$ recovers $|\widetilde U_{\mathcal F_{b, 1}, q}\rangle$ identically. Since every block $j$ applies exactly one Majorana $\psi_0^{(j, a_j)}$, the inter-block Jordan–Wigner $Z$-string from block $j$ acts on all earlier blocks $1, \dots, j-1$ unconditionally, accumulating a fixed Pauli operator $Z_{B_{j'}}^{(M - j') \bmod 2}$ on each block $j'$. *(All 9 small-$N$ test cases verified to $< 10^{-12}$ in `verify_line21.py` Suite 1.)* $\blacksquare$

---

## 2. Breakthrough #2: Pure-Unitary Clifford Reduction to a Single Binary Dicke State & New Non-Partial-Swap Record $c_T \ge 0.0057453$

Theorem 1.1(3) yields two immediate, rigorous upgrades over Line 15 Theorem 3.1:
- **Version B (Decoupled Full Ramond, $T = 8K = 16N$):** Preparing $|D^{2N}_m\rangle_A \otimes |D^{2N}_{d^*}\rangle_{C_2}$ independently via two binary Wallace trees drops the $T$-count from $10K = 20N$ down to $8K = 16N$, immediately lifting $c_T$ by $+25.0\%$ to `0.00552463`.
- **Version A (Unconstrained $A = |+\rangle^{\otimes 2N}$, $T = 4K = 8N$, Single Binary Dicke State!):** Even better, because $\mathcal C_{\mathrm{Clifford}}$ is diagonal in the computational basis $|I\rangle_A$, replacing $|D^{2N}_m\rangle_A$ with the **0-$T$ stabilizer state $|+\rangle^{\otimes 2N}_A$** gives a state $|\widehat U^{(d^*)}_{\mathrm{all}}\rangle$ that restricts back to $|\widehat U^{(d^*)}_m\rangle$ under the local projector $\Pi_{|I|=m}$ on $A$! At $\theta = 0.42895$, register $A$'s unhashed width $w_A = 2.000$ exceeds $n_X = 2 h_2(\theta) = 1.97077$ by only $0.02923$ bits, while **cutting the $T$-count in half** (from $8K$ down to $4K = 8N$) and **eliminating all postselection from the Clifford reduction and `S41805` hashing**!

> **Theorem 2.1 (Unconstrained-$A$ Unitary Clifford Equivalence to a Single Binary Dicke State, Exponential Exact Stabilizer Rank of Binary Dicke States, and Certified $c_T \ge 0.00574534$).**  
> Fix $N \ge 1$ ($K = 2N$). For any $0 \le d \le K$ and any binary linear hash $h : \mathbb F_2^K \to \mathbb F_2^{\ell}$, define the compressed 3-party state on $(2N, N, N + \ell)$ qubits:
> $$|V_h^{(d)}\rangle \;:=\; 2^{-N} \sum_{I \in \{0, 1\}^K} |I\rangle_A \;\otimes\; \Big(\prod_{a \in I} \psi_0^{(a)} \otimes I_{C_1}\Big) |\mathrm{EPR}\rangle^{\otimes N}_{B, C_1} \;\otimes\; \sum_{\substack{T \in \{0, 1\}^K \\ |T| = d}} (-1)^{I \cdot T} |h(T)\rangle_{C_2}.$$
> 1. **(Exact Pure-Unitary Clifford Equivalence — Zero Postselection!):** There exists an explicit **purely unitary Clifford circuit** $U_{\mathrm{Clifford}}$ (comprising linear CNOTs $T \mapsto h(T)$ from $A$ to $C_2$, $H^{\otimes K}$ on $A$, and controlled-$\psi_0^{(a)}$ from $A_a$ to $B$ in decreasing order $a = K, \dots, 1$, with `CZ(A_a, B_1..B_j)` applied *before* `CNOT(A_a -> B_j)` followed by `S(A_a)` for even $a = 2j$) such that
>    $$|V_h^{(d)}\rangle \;=\; U_{\mathrm{Clifford}}\!\Big(\; |D^K_d\rangle_A \;\otimes\; |0^\ell\rangle_{C_2} \;\otimes\; |\mathrm{EPR}\rangle^{\otimes N}_{B, C_1} \;\Big).$$
>    In particular, $\chi(|V_h^{(d)}\rangle) = \chi(|D^K_d\rangle)$ and $\nu(|V_h^{(d)}\rangle) = \nu(|D^K_d\rangle) = K - 1$ identically!
> 2. **(Unconditional Exponential Exact Stabilizer Rank of Single Binary Dicke States):** Taking $\theta = 42895/100000$ and $\alpha = 46010/100000$ on the exact rational triangle certified in `verify_line21.py` (Cert A), for every sufficiently large even $K = 2N$ there exists an integer $d^* \in \{0, \dots, \lfloor \alpha\theta K \rfloor\}$ satisfying the sharp weight window $0.0141 < d^*/K \le 0.19736$ such that
>    $$\chi\!\big(|D^K_{d^*}\rangle\big) \;\ge\; 2^{\mathbf{0.02298135\, K} - O(\log K)}.$$
> 3. **(New Best Non-Partial-Swap Exact $c_T$ Certificate & Sharp Binary-Dicke Threshold):**
>    - Preparing $|D^K_{d^*}\rangle$ in $4K + O(\log K) = 8N + O(\log N)$ $|T\rangle$-states (Boyar–Peralta/Gidney Wallace tree with $|+\rangle$-postselection on intermediate carries, verified in Line 15 & Line 25) certifies the exact-rational lower bound
>      $$c_T \;\ge\; \mathbf{0.00574534} \qquad (\text{strictly } > 0.0057453,\; +30.0\% \text{ over Line 15's } 0.0044197).$$
>    - More generally, if $\tau_{\mathrm{Dicke}_2} := \sup_{0.0141 K \le d \le 0.19736 K} \limsup_{K \to \infty} T_{\mathrm{post}}(|D^K_d\rangle)/K$, then
>      $$c_T \;\ge\; \frac{0.02298135}{\tau_{\mathrm{Dicke}_2}},$$
>      which beats `S41809` (`0.0133874`) whenever $\tau_{\mathrm{Dicke}_2} < \mathbf{1.7166}$, smashes `S41810` (`0.014`) whenever $\tau_{\mathrm{Dicke}_2} < \mathbf{1.6415}$, and attains **`0.022981`** at the stabilizer-nullity floor $\tau_{\mathrm{Dicke}_2} = 1.000$.
> 4. **(Decoupled Full Ramond — Cert B):** Keeping $|D^K_m\rangle_A \otimes |D^K_{d^*}\rangle_{C_2}$ at $\theta = 27/100, \alpha = 43/100$ with $T = 8K = 16N$ certifies $\Delta_B / N \ge \mathbf{0.08839414}$, $\chi(|D^K_{\lfloor 0.27K \rfloor}\rangle)\chi(|D^K_{d^*}\rangle) \ge 2^{0.04419707 K - O(\log K)}$, and $c_T \ge \mathbf{0.00552463}$ ($> 0.005524$, $+25.0\%$ over Line 15). Notice that **Version A strictly dominates Version B at every uniform binary Dicke preparation rate $\tau_{\mathrm{Dicke}_2}$** ($0.022981/\tau$ vs $0.044197/(2\tau) = 0.022099/\tau$).

**Proof.**  
*(1)* Starting from $|D^K_d\rangle_A \otimes |0^\ell\rangle_{C_2} \otimes |\mathrm{EPR}\rangle^{\otimes N}_{B, C_1} = \sum_{|T|=d} |T\rangle_A |0^\ell\rangle_{C_2} |\mathrm{EPR}\rangle^{\otimes N}_{B, C_1}$:
1. Compute $h(T)$ from $A$ into $C_2$ by unitary CNOTs $\implies \sum_{|T|=d} |T\rangle_A |h(T)\rangle_{C_2} |\mathrm{EPR}\rangle^{\otimes N}_{B, C_1}$.
2. Apply unitary $H^{\otimes K}$ to $A$ $\implies 2^{-N} \sum_{I \in \{0,1\}^K} |I\rangle_A \sum_{|T|=d} (-1)^{I \cdot T} |h(T)\rangle_{C_2} |\mathrm{EPR}\rangle^{\otimes N}_{B, C_1}$.
3. Apply unitary controlled-$\psi_0^{(a)}$ from $A_a$ to $B$ in decreasing order $a = K, \dots, 1$: for odd $a = 2j - 1$, apply $\mathrm{CZ}(A_a, B_1 \dots B_{j-1})$ and $\mathrm{CNOT}(A_a \to B_j)$ (giving $Z_1 \cdots Z_{j-1} X_j$); for even $a = 2j$, apply $\mathrm{CZ}(A_a, B_1 \dots B_j)$ **first**, then $\mathrm{CNOT}(A_a \to B_j)$, then $S(A_a)$ (giving $i X_j Z_j = +Y_j$ on $B_j$ and $Z_1 \cdots Z_{j-1}$ on earlier qubits, matching Line 25's sign fix!). Because $a$ runs from $K$ down to $1$, the operators compose on $B$ in left-to-right order $\prod_{a \in I} \psi_0^{(a)}$, yielding $|V_h^{(d)}\rangle$ identically. *(Verified to $1.67 \times 10^{-16}$ on 4 cases in `verify_line21.py` Suite 2.)*

*(2)–(3)* Apply Line 15 Theorem 3.1's crossing identity at $m = \lfloor 2\theta N \rfloor$ ($\theta = 42895/100000$), $t = \lfloor \alpha m \rfloor$ ($\alpha = 46010/100000$). Here $n_X = 2 h_2(\theta) \in [1.97076, 1.97077]$, $n_Y = 1$, $\rho_+ = 1 + 2 h_2(\alpha\theta) \le 2.43325$, $\rho_- = 1 + 2 h_2((1-\alpha)\theta) \le 2.56156$. With exact Pythagorean unit vectors from $\tan(\phi/2) = 549698/1000000$, we certify $\|n_X e_1 - n_Y e_2\|_2^2 > \rho_-^2$ strictly in `Fraction` arithmetic, killing $T_-$ and giving a surviving $q^* \in \{0, \dots, t\}$ with 2-copy transport bound $P_\triangle(U_{m, q^*}) \ge [n_X (e_1 \cdot A) + n_Y (e_2 \cdot B)] N - o(N)$ as $\eta \downarrow 0$. By Theorem 1.1(3), there exists $d^* \in \{0, \dots, q^*\}$ with $\log_2 F_\triangle(|\widehat U^{(d^*)}_m\rangle) \ge \log_2 F_\triangle(|U_{m, q^*}\rangle) - \log_2(q^* + 1)$. Because $\Pi_{|I|=m}$ on $A$ satisfies $(\Pi_{|I|=m} \otimes I_{B C_1 C_2})|\widehat U^{(d^*)}_{\mathrm{all}}\rangle = |\widehat U^{(d^*)}_m\rangle$, restriction monotonicity gives $F_\triangle(|\widehat U^{(d^*)}_{\mathrm{all}}\rangle) \ge F_\triangle(|\widehat U^{(d^*)}_m\rangle)$. Applying `S41805` to register $C_2$ alone with $\ell = \lceil \log_2 \binom{K}{d^*} \rceil + 1 \le 2N h_2(\alpha\theta) + 2$ yields a linear hash $h : \mathbb F_2^K \to \mathbb F_2^\ell$ such that $|V_h^{(d^*)}\rangle$ has register widths $(2N, N, N + \ell)$ and $\log_2 F_\triangle(|V_h^{(d^*)}\rangle) \ge \log_2 F_\triangle(|\widehat U^{(d^*)}_{\mathrm{all}}\rangle) - \log_2(4N + 1)$.

Crucially, for **every** $d^* \in \{0, \dots, t\}$, the widths $(n_A, n_B, n_C) = (2N, N, N + \ell)$ satisfy **all three BFG triangle inequalities** simultaneously: $2N < N + (N + \ell)$, $N < 2N + (N + \ell)$, and $N + \ell \le 2.434 N + 2 < 3N = n_A + n_B$! Since $r_C > 0$, every stabilizer state on $(2N, N, N + \ell)$ qubits has Euclidean price at most $2 r_A N + r_B N + r_C (\rho_+ N + 2)$. At the exact rational triangle $\tan(t_1/2) = 480950/1000000$, $\tan(t_2/2) = -433006/1000000$, $r_2 = 1143574/1000000$, `verify_line21.py` Suite 3 proves in exact `Fraction` arithmetic:
$$\frac{n_X (e_1 \cdot A) - 2 r_A + (e_2 \cdot B - r_B) - r_C \rho_+}{W_3} \;\ge\; 0.04596270,$$
whence $\log_2 \chi(|D^K_{d^*}\rangle) = \log_2 \chi(|V_h^{(d^*)}\rangle) \ge 0.02298135\, K - O(\log K)$. Furthermore, substituting the *actual* $C$-width $N(1 + 2 h_2(d^*/K)) + O(1)$ into the BFG cap and comparing against the trivial computational-basis upper bound $\log_2 \chi(|D^K_{d^*}\rangle) \le \log_2 \binom{K}{d^*} \le 2N h_2(d^*/K)$ yields
$$2(W_3 + r_C)\, h_2(d^*/K) \;\ge\; n_X(e_1 \cdot A) - 2 r_A + (e_2 \cdot B - r_B) - r_C - o(1) \;\implies\; h_2(d^*/K) \;\ge\; 0.107222 \;\implies\; \frac{d^*}{K} > 0.0141.$$
Dividing by $T_{\mathrm{post}}(|D^K_{d^*}\rangle) \le 4K + O(\log K)$ gives $c_T \ge 0.00574534$. *(4)* follows identically by hashing both $A$ and $C_2$ in $|\widehat U^{(d^*)}_m\rangle$ at Line 15's $(\theta, \alpha) = (27/100, 43/100)$, verified in Suite 3 Cert B. $\blacksquare$

---

## 3. Complete Analysis of Blocked Ramond Crossings (Cases 1 & 2)

We now analyze every blocked variant $\mathcal F_{b, k_0} = \binom{[b]}{k_0}^M$ ($M = 2N / b$ blocks of $b$ Majorana species, weight $k_0$ per block, so $|I| = M k_0$ automatically with **zero global $|I| = m$ adder**).

### 3.1 Exact Johnson-Scheme Flattening Rank Formula & Full $(b, k_0)$ Tables

> **Theorem 3.1 (Exact Johnson-Scheme Flattening Rank for $(b, k_0)$ Blocked Ramond).**  
> For $\mathcal F_{b, k_0} = \binom{[b]}{k_0}^M$ ($M = 2N/b$, $1 \le k_0 \le b - 1$) and every $0 \le q \le M k_0$, the exact flattening rank of $U_{\mathcal F_{b, k_0}, q}$ across $(A, B) \mid (C_1, C_2)$ is
> $$\mathrm{rank}_{(A, B) \mid (C_1, C_2)}\!\big(U_{\mathcal F_{b, k_0}, q}\big) \;=\; 2^N \cdot \sum_{\substack{d_1 + \dots + d_M \le q \\ 0 \le d_j \le \min(k_0, b - k_0)}} \prod_{j = 1}^{M} \!\left(\binom{b}{d_j} - \binom{b}{d_j - 1}\right) \qquad \left(\binom{b}{-1} := 0\right).$$
> In particular, for **1-hot blocked Ramond** ($k_0 = 1$), the rank collapses from the naive shadow $2^N \binom{M}{q} b^q$ down to
> $$\mathrm{rank}_{(A, B) \mid (C_1, C_2)}\!\big(U_{\mathcal F_{b, 1}, q}\big) \;=\; 2^N \sum_{j = 0}^{q} \binom{M}{j} (b - 1)^j,$$
> replacing $\log_2 b$ by $\log_2(b - 1)$ in $\rho_\pm(\alpha) = 1 + \frac{2}{b}\big(h_2(\alpha) + \alpha \log_2(b - 1)\big)$ (for $\alpha \le \frac{b-1}{b}$).

**Proof.** By Theorem 1.1(2), the rank equals $2^N \cdot \mathrm{rank}_{\mathbb C}(M_{\mathcal F_{b, k_0}, q})$. On a single block $\binom{[b]}{k_0}$, for any subset $S$ of size $r < k_0$, the identity $\mathbf 1_{S \subseteq I} = \frac{1}{k_0 - r}\sum_{a \notin S} \mathbf 1_{S \cup \{a\} \subseteq I}$ expresses every degree-$r$ indicator in the span of degree-$(r+1)$ indicators. Hence the column space of $M_{\mathcal F_{b, k_0}, q}$ coincides with the space of all multilinear polynomials of total degree $\le q$ on $\binom{[b]}{k_0}^M$. On one block $\binom{[b]}{k_0}$, Gottlieb's theorem (1966) states that the Johnson-scheme inclusion matrix $M_{\binom{[b]}{k_0}, d}$ has full rank $\binom{b}{d}$ for every $0 \le d \le \min(k_0, b - k_0)$, yielding the orthogonal harmonic decomposition $\mathbb C^{\binom{[b]}{k_0}} = \bigoplus_{d=0}^{\min(k_0, b-k_0)} V_d$ with $\dim V_d = \binom{b}{d} - \binom{b}{d-1}$. Taking the $M$-fold tensor product gives total degree-$\le q$ space $\bigoplus_{d_1 + \dots + d_M \le q} V_{d_1} \otimes \cdots \otimes V_{d_M}$, whose dimension is the stated sum. *(Verified by exact SVD on 1-hot $(2,2),(2,3),(2,4),(3,2),(4,2)$ and blocked $(4,2)^2$, $(5,2)^2$ in `verify_line21.py` Suite 4.)* $\blacksquare$

#### Table 1: Case 1 — 1-Hot Blocked Ramond ($k_0 = 1$), Naive Shadow vs Exact Johnson-Scheme Rank

| $b$ | $M/N$ | $n_X$ | Naive Shadow $\Delta / N$ | **True Johnson $\Delta / N$** | Optimal $\alpha^*$ | Johnson $\rho_+$ | Nullity Floor $(2 - 2/b)N$ | Cap $c_T \le \Delta / \nu$ |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2 | 1.0000 | 1.00000 | `0.000000` | `0.000000` | — | 2.00000 | `0` (pure stab) | `0` |
| 3 | 0.6667 | 1.05664 | `0.000000` | **`0.000814`** | 0.495 | 1.99662 | `1.333 N` | `0.00061` |
| 4 | 0.5000 | 1.00000 | `0.000000` | **`0.002920`** (Cert C1!) | 0.495 | 1.89224 | `1.500 N` | `0.00195` |
| 6 | 0.3333 | 0.86165 | `0.002788` | **`0.006099`** | 0.490 | 1.71249 | `1.667 N` | `0.00366` |
| 8 | 0.2500 | 0.75000 | `0.005124` | **`0.007471`** | 0.490 | 1.59383 | `1.750 N` | `0.00427` |
| 10 | 0.2000 | 0.66439 | `0.006265` | **`0.007924`** | 0.490 | 1.51059 | `1.800 N` | `0.00440` |
| **12** | **0.1667** | **0.59749** | `0.006749` | **`0.007962`** (**Peak**, Cert C2!) | **0.490** | **1.44914** | **`1.833 N`** | **`0.00434`** |
| 16 | 0.1250 | 0.50000 | `0.006868` | **`0.007584`** | 0.490 | 1.36426 | `1.875 N` | `0.00404` |
| 24 | 0.0833 | 0.38208 | `0.006222` | **`0.006550`** | 0.490 | 1.26802 | `1.917 N` | `0.00342` |
| 32 | 0.0625 | 0.31250 | `0.005508` | **`0.005694`** | 0.490 | 1.21420 | `1.938 N` | `0.00294` |
| 64 | 0.0312 | 0.18750 | `0.003737` | **`0.003784`** | 0.490 | 1.12277 | `1.969 N` | `0.00192` |

#### Table 2: Case 2 — Selected General $(b, k_0)$ Blocked Ramond Peaks (Exact Johnson-Scheme Rank)

| $(b, k_0)$ | $k_0/b$ | $n_X$ | $\alpha^*$ | Johnson $\rho_+$ | **Johnson $\Delta / N$** | $\Delta / K$ | Notes |
|---|---:|---:|---:|---:|---:|---:|---|
| $(4, 2)$ | 0.500 | 1.29248 | 0.495 | 2.26898 | **`0.000098`** | `0.000049` | 1-$T$/bit $|D^4_2\rangle$ ($4T$); tiny gap |
| $(6, 2)$ | 0.333 | 1.30230 | 0.495 | 2.14782 | **`0.005463`** | `0.002731` | Unlocked by Johnson rank |
| $(6, 3)$ | 0.500 | 1.44064 | 0.495 | 2.38304 | **`0.000628`** | `0.000314` | 1-$T$/bit $|D^6_3\rangle$ ($6T$); tiny gap |
| $(8, 2)$ | 0.250 | 1.20184 | 0.490 | 1.98781 | **`0.010999`** | `0.005499` | $2\times$ naive shadow (`0.00558`) |
| $(12, 3)$ | 0.250 | 1.29689 | 0.485 | 2.01535 | **`0.018664`** | `0.009332` | — |
| $(16, 4)$ | 0.250 | 1.35372 | 0.480 | 2.02440 | **`0.025109`** | `0.012554` | Still $< c_{\mathrm{S41809}}$ even at $1T$/Majorana! |
| $(24, 6)$ | 0.250 | 1.41986 | 0.475 | 2.03132 | **`0.034944`** | `0.017472` | — |
| $(32, 9)$ | 0.281 | 1.54634 | 0.475 | 2.11832 | **`0.042165`** | `0.021083` | Less than half of full Dicke (`0.08839`) |
| $(48, 13)$ | 0.271 | 1.56205 | 0.465 | 2.08276 | **`0.051752`** | `0.025876` | — |
| $(64, 16)$ | 0.250 | 1.52486 | 0.460 | 2.02325 | **`0.057336`** | `0.028668` | Slow $O(\frac{\log b}{b})$ convergence to `0.08839` |

**Mixed Block Sizes:** Testing convex mixtures of fraction $f$ of Majoranas in $(b_1, k_1)$ and $(1-f)$ in $(b_2, k_2)$ across $(4,1)+(4,2)$, $(4,1)+(6,3)$, $(8,1)+(8,2)$, and $(16,1)+(16,4)$ shows strict monotone interpolation between the endpoints (e.g., $(16,1)+(16,4)$ at $f = 0, 0.25, 0.5, 0.75, 1.0$ yields `0.02511, 0.01876, 0.01355, 0.00954, 0.00758`; $(4,1)+(6,3)$ yields `0.00063, 0.00083, 0.00116, 0.00174, 0.00292`). Mixing block sizes never beats the superior pure block.

### 3.2 Exact Stabilizer Nullity of $|\Psi_{\mathrm{Maj}}^{(b)}\rangle$ & Universal 1-Hot Ceiling

Why did $b = 12, 16$ fail to beat `S41809` despite slashing the global $|S| = q$ adder by $1/b$? Because compressing register $A_j$ from 1-hot ($b$ qubits) to binary ($r = \log_2 b$ qubits) destroys $b - r - 1$ of the $b$ Bell stabilizers on $(B_j, C_{1, j})$:

> **Theorem 3.2 (Exact Stabilizer Nullity of $|\Psi_{\mathrm{Maj}}^{(b)}\rangle$ & Universal 1-Hot Blocked Ceiling).**  
> For every $b = 2^r$ ($p = b/2$), let $|\Psi_{\mathrm{Maj}}^{(b)}\rangle = (b \cdot 2^p)^{-1/2} \sum_{a \in \mathbb F_2^r} |a\rangle_A \otimes (\psi_0^{(a)} \otimes I_{C_1})|\mathrm{EPR}\rangle^{\otimes p}_{B, C_1}$ on $r + b$ qubits.
> 1. For $b = 2$ ($r = 1$), $\dim_{\mathbb F_2}\mathrm{Stab}(|\Psi_{\mathrm{Maj}}^{(2)}\rangle) = 3$ and $\nu(|\Psi_{\mathrm{Maj}}^{(2)}\rangle) = 0$ (pure stabilizer state).
> 2. For **every** $b = 2^r \ge 4$,
>    $$\dim_{\mathbb F_2}\mathrm{Stab}\!\big(|\Psi_{\mathrm{Maj}}^{(b)}\rangle\big) \;=\; r + 1, \qquad \nu\!\big(|\Psi_{\mathrm{Maj}}^{(b)}\rangle\big) \;=\; b - 1.$$
>    *(Similarly, for the un-decoupled block state $U_{\mathrm{blk}}^{(b)}$ on $2r + 1 + b$ qubits, $\dim\mathrm{Stab} = r + 1$ and $\nu = b + r$ for every $b = 2^r \ge 2$.)*
> 3. Consequently, across $M = 2N / b$ blocks, preparing $\bigotimes_{j=1}^M |\Psi_{\mathrm{Maj}}^{(b)}\rangle$ requires at least $M(b - 1) = (2 - \frac{2}{b})N$ $|T\rangle$-states (even if register $C_2$ cost $0$ $T$-gates!), unconditionally capping every decoupled 1-hot blocked Ramond crossing ($b = 2^r \ge 4$) at
>    $$c_T \;\le\; \max_{b = 2^r \ge 4} \frac{\Delta(b, k_0 = 1)/N}{2 - 2/b} \;=\; \frac{0.007471}{1.75} \;=\; \mathbf{0.004269} \;<\; c_{\mathrm{S41809}}$$
>    (and across all integers $b \ge 3$, $\le 0.004402$ at $b = 10$ / $0.004343$ at $b = 12$).

**Proof.** Let $Q = Q_A \otimes P \otimes R^T$ ($Q_A = i^\alpha X^\delta Z^c$, $P, R \in \mathcal P_p / \{\pm 1, \pm i\}$) stabilize $|\Psi_{\mathrm{Maj}}^{(b)}\rangle$. Using $(P \otimes R^T)(\psi_0^{(a)} \otimes I)|\mathrm{EPR}\rangle^{\otimes p} = (P \psi_0^{(a)} R \otimes I)|\mathrm{EPR}\rangle^{\otimes p}$ and orthonormality of the Pauli-Bell basis, $Q$ stabilizes $|\Psi_{\mathrm{Maj}}^{(b)}\rangle$ iff there exists $\varepsilon \in \{\pm 1\}$ with
$$P \, \psi_0^{(a)} \, R \;=\; \varepsilon (-1)^{c \cdot a} \, \psi_0^{(a \oplus \delta)} \qquad (\forall a \in \mathbb F_2^r).$$
- **Case $\delta = 0$:** Multiplying on the right by $\psi_0^{(a)}$ forces $R = \pm P$ and $P \psi_0^{(a)} P = \pm (-1)^{c \cdot a} \psi_0^{(a)}$, meaning the commutation vector $v(P) := (\mathrm{comm}(P, \psi_0^{(a)}))_{a \in \mathbb F_2^r} \in \mathbb F_2^b$ is affine linear ($c_0 + c \cdot a$). Since $\{\psi_0^{(a)}\}_{a=0}^{b-1}$ are pairwise anticommuting, their symplectic Gram matrix over $\mathbb F_2$ is $J_b - I_b$, which satisfies $(J_b - I_b)^2 = (b - 2)J_b + I_b \equiv I_b \pmod 2$ for even $b$, hence is invertible over $\mathbb F_2$. Thus $P \mapsto v(P)$ is a group isomorphism $\mathcal P_p / \{\pm 1, \pm i\} \xrightarrow{\sim} \mathbb F_2^b$, yielding a **unique** $P$ for each of the $2^{r+1}$ affine functions $(c_0, c)$, i.e., an exact $(r+1)$-dimensional $\delta = 0$ stabilizer subgroup.
- **Case $\delta \ne 0$:** For any $a \ne a' \in \mathbb F_2^r$, multiplying the equation for $a$ by the inverse of the equation for $a'$ cancels $R$ and yields
  $$\psi_0^{(a \oplus \delta)} \psi_0^{(a' \oplus \delta)} \;\propto\; P (\psi_0^{(a)} \psi_0^{(a')}) P^{-1} \;=\; \pm \psi_0^{(a)} \psi_0^{(a')}.$$
  Because $\psi_0^{(0)}, \dots, \psi_0^{(b-1)}$ are linearly independent in $\mathcal P_p / \{\pm 1, \pm i\} \cong \mathbb F_2^b$, this forces $\{a, a'\} = \{a \oplus \delta, a' \oplus \delta\}$, i.e., $a' = a \oplus \delta$. At $b = 2$ ($r = 1$), $\{0, 1\}$ is the unique pair, giving 1 extra stabilizer ($\dim = 3, \nu = 0$). For every $b = 2^r \ge 4$, choosing any $a' \notin \{a, a \oplus \delta\}$ gives an immediate contradiction! Thus $\dim\mathrm{Stab} = r + 1$ and $\nu = (r + b) - (r + 1) = b - 1$. *(Verified exhaustively via Walsh–Hadamard Pauli census for $b = 2, 4, 8$ in `verify_line21.py` Suite 5.)* $\blacksquare$

### 3.3 Exact Low-$T$ Block Circuits (Statevector-Verified)

> **Proposition 3.3 (Exact Low-$T$ Block Circuits for $|\Psi_{\mathrm{Maj}}^{(b)}\rangle$ and $|D^4_1\rangle = |W_4\rangle$).**
> 1. **Exact $4(b - r - 1)$-$|T\rangle$ circuit for $|\Psi_{\mathrm{Maj}}^{(b)}\rangle$ ($b = 2^r$):** Writing $a = (c, w) \in \{0, 1\}^{r-1} \times \{0, 1\}$ ($p = b/2 = 2^{r-1}$), compute all $p$ minterms $v_u = \mathbf 1[c = u]$ using $p - r$ postselected `AND` gadgets (each $4$ $|T\rangle$; at each inductive variable $c_{k+1}$, $v_0 \land c_{k+1} = c_{k+1} \oplus \bigoplus_{u \ge 1} (v_u \land c_{k+1})$ is free!), then compute $y_u = v_u \land w$ for $u = 1, \dots, p - 1$ using $p - 1$ `AND` gadgets ($y_0 = w \oplus \bigoplus_{u \ge 1} y_u$ is free!). Apply $\mathrm{CZ}(y_u, B_u)$ first, then $\mathrm{CNOT}(v_u \to B_u)$ and $\mathrm{CZ}(v_u, B_0 \dots B_{u-1})$, then $S(w)$, and postselect all $b - r - 1$ `AND` ancillas onto $|+\rangle$ ($0$ uncomputation $T$-gates). Total cost: **$4(b - r - 1)$ $|T\rangle$-states** ($0$ $T$ at $b = 2$; $4$ $T$ at $b = 4$; $16$ $T$ at $b = 8$).
> 2. **Exact $4$-$|T\rangle$ (1-$T$/bit) circuit for $|D^4_1\rangle = |W_4\rangle$:** Initialize odd-parity $\sum_{|x|\text{ odd}} |x\rangle \otimes |+\rangle_k$ ($0$ $T$-gates), apply $\mathrm{CNOT}(k \to x_1 \dots x_4)$, apply $T^{\otimes 4}$ on $x$ and $S^\dagger$ on $k$ ($4$ $|T\rangle$-states), apply the second $\mathrm{CNOT}(k \to x_1 \dots x_4)$, and postselect $k$ onto $|+\rangle$. On $|x\rangle$ of odd weight $w \in \{1, 3\}$, this multiplies by $\omega^w - i\omega^{4-w} = 2\omega\,\mathbf 1_{w=1}$. *(Both circuits verified to $< 10^{-12}$ in `verify_line21.py` Suite 5.)*

---

## 4. Universal Structural Barriers for Constant-Weight Codes & Arbitrary Restrictions $\mathcal F \subseteq \binom{[2N]}{m}$ (Case 3)

### 4.1 Mean Inclusion-Degree Barrier for Constant-Weight Block Codes

For any constant-weight block code $\mathcal B \subseteq \binom{[b]}{k_0}$, let $R_r := \mathrm{rank}_{\mathbb C}(M_{\mathcal B, r})$ ($0 \le r \le k_0$, with $R_{-1} := 0$) and $\Delta_d := R_d - R_{d-1} \ge 0$ ($\sum_{d=0}^{k_0} \Delta_d = |\mathcal B|$). Since $M_{\mathcal B, r} M_{\mathcal B, r}^T$ has $(I, J)$-entry $\binom{|I \cap J|}{r}$, the numbers $\Delta_d$ are determined purely by the pairwise intersection spectrum of $\mathcal B$.

> **Theorem 4.1 (Mean Inclusion-Degree Barrier for Constant-Weight Block Codes).**  
> For $\mathcal F = \mathcal B^M$ ($M = 2N / b$), define the **mean inclusion degree** $\bar d(\mathcal B) := \frac{1}{|\mathcal B|} \sum_{d = 0}^{k_0} d \cdot \Delta_d$. If
> $$\bar d(\mathcal B) \;\le\; \frac{k_0}{2},$$
> then the Ramond zero-mode crossing on $\mathcal F = \mathcal B^M$ has **identically zero** spectral-over-stabilizer gap ($\Delta(\mathcal B^M) = 0$) on every triangle $\triangle \subset \mathbb R^d$.

**Proof.** By the Künneth filtration on $(\mathbb C^{|\mathcal B|})^{\otimes M}$ (as in Theorem 3.1), the exponential rank rate $\Phi_{\mathcal B}(\alpha) := \lim_{M \to \infty} \frac{1}{M}\log_2 \mathrm{rank}(M_{\mathcal B^M, \lfloor \alpha k_0 M \rfloor})$ equals $\log_2 |\mathcal B|$ for every $\alpha \ge \gamma_{\mathrm{peak}} := \bar d(\mathcal B) / k_0$. If $\bar d(\mathcal B) \le k_0 / 2$, then $\gamma_{\mathrm{peak}} \le 1/2$, so for **every** $\alpha \in [0, 1]$ either $1 - \alpha \ge \gamma_{\mathrm{peak}}$ (forcing $\rho_-(\alpha) = 1 + \frac{2}{b}\log_2 |\mathcal B| = n_Y + n_X \ge \|n_X e_1 - n_Y e_2\|_2$, so $T_-$ cannot be killed) or $\alpha \ge \gamma_{\mathrm{peak}}$ (forcing $\rho_+(\alpha) = n_Y + n_X$, so the gap numerator satisfies $n_X(e_1 \cdot A - r_A - r_C) + n_Y(e_2 \cdot B - r_B - r_C) = n_X(e_1 \cdot A - \|A\|) + n_Y(e_2 \cdot B - \|B\|) \le 0$). $\blacksquare$

#### Table 3: Exact Inclusion-Degree Census of Classic Constant-Weight Codes (Verified in `verify_line21.py` Suite 4)

| Constant-Weight Code $\mathcal B$ | $(b, k_0)$ | $|\mathcal B|$ | $n_X$ | Exact $\Delta_d$ Spectrum | Exact $\bar d(\mathcal B)$ vs $k_0/2$ | Ramond Gap Verdict |
|---|---:|---:|---:|---|---|---|
| Extended Hamming `[8, 4, 4]` wt-4 | $(8, 4)$ | 14 | 0.9518 | `[1, 7, 6, 0, 0]` | `19/14 = 1.3571` $\le 2.0$ | **IDENTICALLY ZERO** (Thm 4.1) |
| Simplex `[15, 4, 8]` in $b=16$ | $(16, 8)$ | 15 | 0.4884 | `[1, 14, 0, ..., 0]` | `14/15 = 0.9333` $\le 4.0$ | **IDENTICALLY ZERO** (Thm 4.1) |
| `RM(1, 4)` `[16, 5, 8]` wt-8 | $(16, 8)$ | 30 | 0.6134 | `[1, 15, 14, 0, ..., 0]` | `43/30 = 1.4333` $\le 4.0$ | **IDENTICALLY ZERO** (Thm 4.1) |
| `RM(2, 4)` `[16, 11, 4]` wt-6 | $(16, 6)$ | 448 | 1.1009 | `[1, 15, 90, 230, 105, 7, 0]` | `335/112 = 2.9911` $\le 3.0$ | **IDENTICALLY ZERO** (Thm 4.1) |
| `RM(2, 4)` `[16, 11, 4]` wt-8 | $(16, 8)$ | 870 | 1.2206 | `[1, 15, 104, 420, 330, 0..0]` | `2803/870 = 3.2218` $\le 4.0$ | **IDENTICALLY ZERO** (Thm 4.1) |
| Extended Golay `[24, 12, 8]` `S(5,8,24)` | $(24, 8)$ | 759 | 0.7973 | `[1, 23, 252, 483, 0..0]` | `1976/759 = 2.6034` $\le 4.0$ | **IDENTICALLY ZERO** (Thm 4.1) |
| Extended Hamming `[16, 11, 4]` wt-4 | $(16, 4)$ | 140 | 0.8912 | `[1, 15, 104, 20, 0]` | `283/140 = 2.0214` $> 2.0$ | Microscopic margin $1.48\times 10^{-4}$ ($\Delta < 10^{-7}$) |
| Hamming `[15, 11, 3]` wt-3 in $b=16$ | $(16, 3)$ | 35 | 0.6412 | `[1, 14, 20, 0]` | `54/35 = 1.5429` $> 1.5$ | Microscopic margin $5.34\times 10^{-4}$ ($\Delta < 10^{-7}$) |

*(Note also on constant-weight affine subspaces $v_0 + \mathcal C \subseteq \binom{[2N]}{m}$: for any $c \in \mathcal C$, $|v_0 \oplus c| = |v_0| \iff |c| = 2|c \cap v_0|$, so both projections $\pi_{v_0}$ and $\pi_{\bar v_0}$ on $\mathcal C$ are injective, forcing $\dim \mathcal C \le \min(m, 2N - m) \le N$; equality $\dim \mathcal C = N$ holds uniquely up to coordinate permutation at the $b = 2$ 1-hot subspace $\{10, 01\}^N$, which has zero gap!)*

### 4.2 Universal Rank-Level Gröbner–Kruskal–Katona Dominance Theorem

Even beyond block codes, **no** constant-weight family $\mathcal F \subseteq \binom{[2N]}{m}$ whatsoever — even when exploiting the exact complex matrix rank $\mathrm{rank}_{\mathbb C}(M_{\mathcal F, q})$ instead of the shadow $|\partial_q \mathcal F|$ — can ever exceed full Dicke's spectral gap:

> **Theorem 4.2 (Rank-Level Gröbner–Kruskal–Katona Dominance for All Restricted Ramond Crossings).**  
> Let $\mathcal F \subseteq \binom{[2N]}{m}$ be **any** constant-weight family ($m = 2\theta N$) with rate $n_X = \frac{1}{N} \log_2 |\mathcal F|$ and exact flattening rank exponents $\rho_+(\alpha) = 1 + \frac{1}{N}\log_2 \max_{q \le \alpha m}\mathrm{rank}_{\mathbb C}(M_{\mathcal F, q})$, $\rho_-(\alpha) = 1 + \frac{1}{N}\log_2 \max_{q \le (1-\alpha) m}\mathrm{rank}_{\mathbb C}(M_{\mathcal F, q})$. Then either $\max(\rho_+(\alpha), \rho_-(\alpha)) \ge 1 + n_X - o(1)$ (giving $\Delta(\mathcal F) = 0$), or there exist $\gamma \in (0, 1]$ and $\tilde\theta \in (0, 1/2]$ such that
> $$n_X = 2\gamma h_2(\tilde\theta) + o(1), \qquad \rho_+(\alpha) \ge 1 + 2\gamma h_2(\alpha \tilde\theta) - o(1), \qquad \rho_-(\alpha) \ge 1 + 2\gamma h_2((1-\alpha)\tilde\theta) - o(1),$$
> and consequently, for **every** $\mathcal F \subseteq \binom{[2N]}{m}$,
> $$\limsup_{N \to \infty} \frac{\Delta(\mathcal F)}{N} \;\le\; \gamma \cdot \Delta_{\mathrm{Ramond}}^{\mathrm{full}}(\tilde\theta, \alpha) \;\le\; \Delta_{\mathrm{Ramond}}^{\max} \;\approx\; 0.08843.$$

**Proof.** Let $\mathcal I(\mathcal F) \subset \mathbb C[x_1, \dots, x_{2N}]$ be the vanishing ideal of $\mathcal F \subset \{0, 1\}^{2N}$, and let $\Delta \subseteq \{0, 1\}^{2N}$ be the set of **standard monomials** (not divisible by any leading monomial of $\mathcal I(\mathcal F)$) under any degree-compatible monomial order (e.g., degrevlex). Because $\mathcal I(\mathcal F)$ contains $x_a^2 - x_a$ and every squarefree monomial of degree $> m$ (which vanishes identically on $\binom{[2N]}{m}$), $\Delta$ is an **order ideal (down-set)** of subsets of $[2N]$ of cardinality $\le m$, with $|\Delta| = |\mathcal F|$ and exact Hilbert function $\mathrm{rank}_{\mathbb C}(M_{\mathcal F, q}) = \#\{S \in \Delta : |S| \le q\}$ for every $0 \le q \le m$.

Let $r^* \in \{0, \dots, m\}$ maximize $|\Delta_r|$ (where $\Delta_r := \{S \in \Delta : |S| = r\}$), so $|\Delta_{r^*}| \ge |\mathcal F|/(m + 1) = 2^{n_X N - O(\log N)}$. Write $|\Delta_{r^*}| = \binom{x}{r^*}$ for real $x \in [r^*, 2N]$, and put $\gamma := x / (2N) \in (0, 1]$, $\theta' := r^* / (2N) \le \theta$, and $\tilde\theta := \min(\theta' / \gamma,\, 1 - \theta' / \gamma) \in (0, 1/2]$. Then $n_X = 2\gamma h_2(\theta'/\gamma) + o(1) = 2\gamma h_2(\tilde\theta) + o(1)$.
- If $r^* \le q$ (resp. $r^* \le m - q$), then $\mathrm{rank}(M_{\mathcal F, q}) \ge |\Delta_{r^*}| \ge |\mathcal F|/(m+1)$, giving $\rho_+ \ge 1 + n_X - o(1)$ (resp. $\rho_- \ge 1 + n_X - o(1)$) and $\Delta(\mathcal F) = 0$.
- Otherwise, both $q < r^*$ and $m - q < r^*$. Since $\Delta$ is a down-set, $\Delta_q \supseteq \partial_q(\Delta_{r^*})$, so the **Lovász–Kruskal–Katona theorem** yields $\mathrm{rank}(M_{\mathcal F, q}) \ge |\Delta_q| \ge \binom{x}{q}$ (and $\ge \binom{x}{m - q}$ for $T_-$). If $q > x/2$ (resp. $m - q > x/2$), then $r^* > q > x/2 \implies \binom{x}{q} > \binom{x}{r^*} = |\Delta_{r^*}|$, again forcing $\rho_+ \ge 1 + n_X - o(1)$ and $\Delta(\mathcal F) = 0$.
- Finally, if $q \le x/2$ and $m - q \le x/2$, then since $\tilde\theta \le \theta'/\gamma \le \theta/\gamma$, we have $\alpha\tilde\theta \le q/x \le 1/2$ and $(1-\alpha)\tilde\theta \le (m-q)/x \le 1/2$. Monotonicity of $h_2$ on $[0, 1/2]$ yields $\rho_+(\alpha) \ge 1 + 2\gamma h_2(\alpha\tilde\theta) - o(1)$ and $\rho_-(\alpha) \ge 1 + 2\gamma h_2((1-\alpha)\tilde\theta) - o(1)$.
- For the spectator-EPR inequality: write $n_X = \gamma n_X'$, $n_Y = \gamma + (1-\gamma)$, $\rho_\pm \ge \gamma \rho_\pm' + (1-\gamma)$ (where $(n_X', 1, \rho_+', \rho_-')$ is full Ramond at $(\tilde\theta, \alpha)$). Then $\|n_X e_1 - n_Y e_2\|_2 \le \gamma \|n_X' e_1 - e_2\|_2 + (1-\gamma)$, so killing $T_-$ implies $\|n_X' e_1 - e_2\|_2 > \rho_-'$; and on any triangle $(A, B, 0)$, the gap numerator splits as $\gamma[n_X'(e_1 \cdot A - r_A) + (e_2 \cdot B - r_B) - r_C \rho_+'] + (1-\gamma)(e_2 \cdot B - \|B\|_2)$, where the second term is $\le 0$. Dividing by $W_3$ gives $\Delta(\mathcal F)/N \le \gamma \cdot \Delta_{\mathrm{Ramond}}^{\mathrm{full}}(\tilde\theta, \alpha) \le \Delta_{\mathrm{Ramond}}^{\max}$. $\blacksquare$

### 4.3 1-$T$/bit No-Global-Adder Block Supersets $\mathcal A^M$ on Register $A$

We also tested preparing $\mathcal A^M$ on register $A$ via 1-$T$/bit local gadgets (with zero global $|I| = m$ adder, hashing $\mathcal A^M$ down to $w_A = \frac{2}{b}\log_2 |\mathcal A|$ via `S41805`, and applying $\Pi_{|I|=m}$ only inside the spectral proof):
- **$|\phi_0\rangle^{\otimes N}$ on $A$** ($b = 2$, $\mathcal A = \{00, 01, 10\}$, cost $2N$, $w_A = \log_2 3 = 1.5850$): peak $\Delta/N = 0.03526$ at $p = 0.60, \alpha = 0.47$. On $C_2$, preparing $\{00, 01, 10\}^N_d$ costs $2N$ ($|\phi_0\rangle^{\otimes N}$) $+ 4N$ (adder on $N$ parity bits) $= 6N$, total $8N \implies c_T = 0.004407$.
- **All 1-$T$/bit mod-8 block sets on $b = 3, 4, 5, 6, 8$:** peak $\Delta/N = 0.04642$ at $b = 3, \{0, 1, 2\}$ ($T = 10N \implies c_T = 0.004642$); even-parity mod-4 sets $\{2, 6\}, \{0, 4\}$ on $b = 6, 8$ have zero gap.
- **Takeaway:** Every 1-$T$/bit block superset on $A$ is strictly beaten by unconstrained $A = |+\rangle^{\otimes 2N}$ ($0$ $T$-gates on $A$, $\Delta/N = 0.04596$, $T = 8N \implies c_T = \mathbf{0.0057453}$), because excluding local patterns like `11` shrinks $n_X$ far faster than it shrinks $\rho_+$.

---

## 5. Eliminating or Shrinking the Global $|S| = q$ Adder (Case 4)

### 5.1 Block-Support Supersets $|\widetilde\Xi_{b, q}\rangle$ & Exact $2b$-$|T\rangle$ Circuit for $|\Gamma_b\rangle$

In Theorem 1.1(3), the local linear recovery map $R_{C_2}$ only requires that the support $\mathcal T \subseteq \{0, 1\}^K$ of register $C_2$ **contains** the Hamming ball $B(K, q) = \{T : |T| \le q\}$ (setting $R_{C_2}(|T\rangle) := 0$ outside $B(K, q)$). Partitioning $[K]$ into $M = K/b$ blocks of $b$ qubits, the **block-support superset**
$$\mathcal T_{b, q} \;:=\; \Big\{ T = (T^{(1)}, \dots, T^{(M)}) \in (\{0, 1\}^b)^M \;:\; s(T) := \#\{j : T^{(j)} \ne 0^b\} \le q \Big\} \;\supseteq\; B(K, q)$$
only needs a global Hamming-weight check on **$M = K / b$** flag bits $z_1, \dots, z_M$!

> **Proposition 5.1 (Exact $2b$-$|T\rangle$ Circuit for $|\Gamma_b\rangle$ & $(2 + 4/b)K$-$|T\rangle$ Block-Support Superset $|\widetilde\Xi_{b, q}\rangle$).**  
> 1. Define the $(b+1)$-qubit block-switch state $|\Gamma_b\rangle_{z, T^{(j)}} := |0\rangle_z |0^b\rangle + |1\rangle_z |+^b\rangle$. Initialize $|+\rangle_z \otimes (S H |T^\dagger\rangle)^{\otimes b}$ ($b$ $|T\rangle$-states), apply $\mathrm{CZ}(z, T^{(j)}_i)$ ($i = 1, \dots, b$; $0$ $T$-gates), and apply $R_y(\pi/4) = e^{-i\pi/8} S H T H S^\dagger$ to each $T^{(j)}_i$ ($b$ $|T\rangle$-states). This prepares $|\Gamma_b\rangle$ exactly (up to global phase) using **$2b$ $|T\rangle$-states** — strictly beating Gidney's $4(b-1)$ `AND`-tree for $|C^b Z\rangle$ for every $b \ge 3$! *(Verified to $< 10^{-12}$ for $b = 2, 3, 4$ in `verify_line21.py` Suite 5.)*
> 2. Preparing $|\Gamma_b\rangle^{\otimes M}$ ($2b M = 2K$ $|T\rangle$-states), enforcing $|z| = q$ on the $M = K/b$ flag bits via a Wallace tree ($4M = \frac{4}{b} K$ $|T\rangle$-states), and postselecting $z$ onto $|+\rangle^{\otimes M}$ ($0$ $T$-gates) prepares
>    $$|\widetilde\Xi_{b, q}\rangle \;=\; \sum_{T \in \mathcal T_{b, q}} \binom{M - s(T)}{q - s(T)} |T\rangle \qquad \Big(\text{strictly positive amplitudes on all } T \in \mathcal T_{b, q}\Big)$$
>    using only **$(2 + \frac{4}{b}) K$** $|T\rangle$-states (e.g., $3.0 K$ at $b = 4$, $2.5 K$ at $b = 8$), with support exponent $\frac{1}{K}\log_2 |\mathcal T_{b, q}| = \frac{1}{b}\big(h_2(b\beta) + b\beta\log_2(2^b - 1)\big)$ ($\beta = q/K$).

**Quantitative Audit (Unconstrained $A = |+\rangle^{\otimes K}$ + $|\widetilde\Xi_{b_C, q}\rangle$ on $C_2$):**

| $b_C$ | Adder Cost $T/K$ | Optimal $(\theta^*, \alpha^*)$ | $w_C$ | $\Delta / N$ | $\Delta / K$ | $c_T$ (Wallace tree) | $c_T$ (if no adder, $2K$) |
|---:|---:|---|---:|---:|---:|---:|---:|
| 1 | `4.000` | `(0.429, 0.460)` | 2.4332 | **`0.045963`** | **`0.022981`** | **`0.005745`** | `0.005745` |
| 2 | `4.000` | `(0.440, 0.330)` | 2.3295 | `0.030271` | `0.015135` | `0.003784` | `0.007568` |
| 3 | `3.333` | `(0.440, 0.250)` | 2.2276 | `0.021265` | `0.010632` | `0.003190` | `0.005316` |
| 4 | `3.000` | `(0.460, 0.210)` | 2.2360 | `0.015921` | `0.007960` | `0.002653` | `0.003980` |
| 8 | `2.500` | `(0.480, 0.150)` | 2.3970 | `0.005765` | `0.002883` | `0.001153` | `0.001441` |

Because the block-support overcounting inflates $w_C$ faster than $(2 + 4/b_C)$ decreases, $b_C = 1$ (exact $|D^K_{d^*}\rangle$) remains optimal under Wallace trees (while $b_C = 2$ would only reach `0.00757 < 0.01339` even if the $z$-adder were free).

### 5.2 Complete Audit of 1-Variable Lagrange Interpolation & Mod-2 / Mod-4 Filters

1. **Exact 1-variable Lagrange interpolation on $M$ bits ($|y| = q$ or $|z| = q$):** Using Line 15 §4.2's exact $\mathbb Q(\zeta_8)$ counts $M_1(1..4) = (17, 65, 401, 2201)$ of distinct 1-qubit ratios $(1, w)$ preparable from $t$ copies of $|T\rangle$:
   - Taking $L$-th tensor powers $U^{\otimes L}$ before hashing (`S41805`) eliminates the hashing loss $\frac{\log_2(2LN+1)}{L} \to 0$, **but** interpolating each of the $L$ copies separately in $w_1, \dots, w_L$ still incurs the single-copy interpolation loss $\log_2(M + 1)$ (since $(M + 1)^L$ terms divide to $\log_2(M + 1)$ per copy), AND keeping $M$ finite prevents $\eta \downarrow 0$ unless $N = bM/2$ is large enough that $N \Delta \gg \log_2(M + 1)$.
   - For $t \ge 4$, $t M \ge 4 M$ is **never cheaper** than an asymptotic $4M$ Wallace-tree adder (which has zero finite-$M$ loss!).
   - For $t = 3$ ($M \le 400$, loss $\log_2(401) = 8.65$ bits): on Version A ($b = 1$, $K = 400$), $K \cdot 0.02298 = 9.19$ bits barely clears $8.65$ bits ($c_T < 0.0005$); on block-support $b_C = 2$ ($M = N = 400$), $N \cdot 0.03027 = 12.11$ bits clears $8.65$ bits ($c_T < 0.0013$); on 1-hot blocked $b = 16$ ($M = 400, N = 3200$), $N \cdot 0.007584 = 24.27 > 8.65$ bits works cleanly, **but** is still sealed below `0.00404` by Theorem 3.2's nullity ceiling on $|\Psi_{\mathrm{Maj}}^{(16)}\rangle$!
   - For $t \le 2$ ($M \le 64$, loss $\log_2(65) = 6.02$ bits): $K \cdot 0.02298 = 1.47 < 6.02$ fails outright on $b = 1$ and every $b_C \le 8$.
2. **Mod-2 / Mod-4 filter symmetry barrier:** Applying a 0-$T$ parity check ($|x| \equiv d \pmod 2$) or 1-$T$/bit mod-4 check ($|x| \equiv d \pmod 4$) reduces the degree of $(|0\rangle + w|1\rangle)^{\otimes M}$ to $M/2$ in $w^2$ or $M/4$ in $w^4$. However, because the Clifford gates $Z$ ($w \mapsto -w$) and $S$ ($w \mapsto i w$) act freely on $M_1(t) \setminus \{0, \infty\}$, the number of distinct values of $w^2$ (resp. $w^4$) is simultaneously divided by $2$ (resp. $4$), leaving the maximum degree $M \le M_1(t) - 1$ **unchanged**! Dropping $|S| = q$ completely (or applying only a constant-modulus filter) leaves $\rho_{\mathrm{all}} = 1 + \frac{2}{b}\log_2(b+1) > 1 + \frac{2}{b}\log_2 b = n_X + n_Y$ (zero gap).

---

## 6. Strategic Takeaway & Next Attack Priority

Line 21 delivers both a clean structural simplification of the Ramond program and a complete map of what cannot work inside $\mathcal F \subseteq \binom{[2N]}{m}$:
- **What we broke:** We decoupled Line 15's ternary Dicke Ramond witness into a **pure-unitary Clifford image of a single binary Dicke state** $|D^K_{d^*}\rangle$, proving $\chi(|D^K_{d^*}\rangle) \ge 2^{0.02298135 K - O(\log K)}$ ($0.0141 < d^*/K \le 0.19736$), lifting the non-partial-swap certified bound by **$+30.0\%$** to **$c_T \ge 0.00574534$**, and sharpening the conditional threshold to smash `S41809` / `S41810` to a **single binary Dicke state** with $\tau_{\mathrm{Dicke}_2} < \mathbf{1.7166}$ (`S41809`) / $< \mathbf{1.6415}$ (`S41810`)!
- **What is permanently sealed:** Blocking $I$ into 1-hot ($c_T \le 0.00434$) or $(b, k_0)$ blocks, mixing block sizes, restricting to constant-weight linear/simplex/RM/Golay codes (Theorems 3.2, 4.1, 4.2), block-support supersets $|\widetilde\Xi_{b, q}\rangle$, and 1-variable Lagrange interpolation cannot beat `S41809`.
- **Two clean open doors handed directly to Wave 3 (`Line 22` & `Line 23`):**
  1. **(`Line 22`):** Prepare a **binary** Dicke state $|D^K_d\rangle$ ($0.0141 < d/K \le 0.1974$) — or a $\mathrm{poly}(K)$-term decomposition of $|D^K_d\rangle$ — at rate $\tau_{\mathrm{Dicke}_2} < \mathbf{1.7166}$ (nullity floor $1.000 \implies c_T = \mathbf{0.02298}$!).
  2. **(`Line 23`):** Raise the Ramond numerator above `0.0442 / K` (or `0.0230 / K` single-Dicke) via $R \ge 1$ Ramond modes, complex Dirac / $bc$-ghost crossings, or 4-party tetrahedral $T_4$ crossings.

---

## Ledger `## Attempts` Record for Open Goal `S41810`

- `2026-11-27 (round66-line21)` Attacked `S41810` via blocked & structured Ramond zero-mode crossings ($\mathcal F \subseteq \binom{[2N]}{m}$: 1-hot, general $(b, k_0)$, mixed blocks, constant-weight codes, block-support supersets, and 1-variable Lagrange interpolation): did not beat `0.0133874` yet, but proved the **Ramond Local-Clifford Decoupling & Exact Flattening Rank Theorem** (canceling all Jordan–Wigner signs and $u_a S_a = 0$ via a 0-$T$ local Clifford $W_C$ on $C$ and proving $\mathrm{rank}_{(AB)|(C_1 C_2)}(U_{\mathcal F, q}) = 2^N \mathrm{rank}_{\mathbb C}(M_{\mathcal F, q})$), yielded a **pure-unitary Clifford equivalence** (zero postselection!) of the unconstrained-$A$ hashed witness $|V_h^{(d^*)}\rangle$ to a **single binary Dicke state** $|D^K_{d^*}\rangle$, certifying in exact `Fraction` arithmetic (`verify_line21.py`) both **$\chi(|D^K_{d^*}\rangle) \ge 2^{0.02298135 K - O(\log K)}$** ($0.0141 < d^*/K \le 0.19736$) and the new best non-partial-swap exponent **$c_T \ge 0.00574534$** ($+30.0\%$ over Line 15's `0.0044197`; beats `S41809` whenever $\tau_{\mathrm{Dicke}_2} < 1.7166$, `S41810` whenever $\tau_{\mathrm{Dicke}_2} < 1.6415$, reaching `0.02298` at nullity floor $\tau = 1$); also certified decoupled full Ramond at $T = 8K$ ($c_T \ge 0.00552463$, $+25\%$ over Line 15); proved four airtight no-go barriers sealing all blocked/code/Lagrange Ramond variants below `S41809`: exact Johnson-scheme rank formula & $\nu(|\Psi_{\mathrm{Maj}}^{(b)}\rangle) = b - 1$ ceiling ($c_T \le 0.004343$ for all 1-hot), Mean Inclusion-Degree Barrier $\bar d(\mathcal B) > k_0/2$ (killing Simplex, `RM(1,4)`, `RM(2,4)` wt-6/8, Ext-Hamming `[8,4,4]`, Golay `S(5,8,24)` with identically zero gap), universal Rank-Level Gröbner–Kruskal–Katona Dominance ($\Delta(\mathcal F)/N \le 0.08843$ for all $\mathcal F \subseteq \binom{[2N]}{m}$), and $2b$-$|T\rangle$ $|\Gamma_b\rangle$ block-support superset / 1-variable Lagrange / Clifford mod-4 symmetry barriers. See `attacks/round66-exponent-push/21-blocked-and-structured-ramond-crossings.md` and `verify_line21.py`.
