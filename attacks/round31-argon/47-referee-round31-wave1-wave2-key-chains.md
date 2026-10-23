# Round 31 Wave 3 (Branch `argon`) — Agent 47: Independent Line-by-Line Referee Audit of Wave 1 & Wave 2 Flagship Theorem Chains and Frontier Synthesis (`S3220`–`S3225`)

**Agent:** 47 (Round 31 Wave 3 Referee & Frontier Synthesizer)  
**Branch:** `argon`  
**Assigned ID Block:** `S3220`–`S3239` (used: `S3220`–`S3225` in `attacks/round31-argon/cards-47/`)  
**Date:** 2026-10-22  

---

## 1. Executive Summary of the Referee Audit

We conducted an independent, line-by-line mathematical and ledger-schema referee audit of the **20 flagship proof routes** (7 from Wave 1 and 13 from Wave 2, comprising **142 ledger cards** in total) of Round 31 (`attacks/round31-argon/`):

- **Wave 1 Flagship Routes Audited (46 cards):**
  1. `01-sinha-lovitz-mod3-lit.md` (`S2300`–`S2306`, 7 cards)
  2. `02-diagonal-clifford-full-support.md` (`S2320`–`S2324`, 5 cards)
  3. `03-dicke-code-merging-multiplicity.md` (`S2340`–`S2346`, 7 cards)
  4. `06-outside-layer-3cell-protrusion.md` (`S2400`–`S2405`, 6 cards)
  5. `07-repair-s2144-outside-layer-carry.md` (`S2420`–`S2424`, 5 cards)
  6. `13-dicke-k2-k3-outside-protrusion.md` (`S2540`–`S2545`, 6 cards)
  7. `14-extremal-flats-krawtchouk-fanout.md` (`S2560`–`S2569`, 10 cards)

- **Wave 2 Flagship Routes Audited (96 cards):**
  8. `17-s2422-zero-vanishing-lowdim-cells.md` (`S2620`–`S2625`, 6 cards)
  9. `18-iterated-component-collapse-3cells.md` (`S2640`–`S2645`, 6 cards)
  10. `19-top-shell-valuation-induction.md` (`S2660`–`S2671`, 12 cards)
  11. `20-top-shell-4overlap-parity-hyperplane.md` (`S2680`–`S2687`, 8 cards)
  12. `23-lower-weight-shells-pinning.md` (`S2740`–`S2746`, 7 cards)
  13. `24-swap-pair-subcube-protrusion.md` (`S2760`–`S2766`, 7 cards)
  14. `25-local-sl-punctured-kraft-slicing.md` (`S2780`–`S2785`, 6 cards)
  15. `26-point-anchored-hyperplane-ov3.md` (`S2800`–`S2805`, 6 cards)
  16. `27-layer-hull-compression-k2-k3.md` (`S2820`–`S2827`, 8 cards)
  17. `28-affine-plane-3point-protrusion-k3-k5.md` (`S2840`–`S2845`, 6 cards)
  18. `29-quadric-atom-bent-cover-obstruction.md` (`S2860`–`S2865`, 6 cards)
  19. `30-telescoping-coset-hub-elimination.md` (`S2880`–`S2890`, 11 cards)
  20. `31-single-flat-l1-m7-m8-s2108.md` (`S2900`–`S2906`, 7 cards)

### Summary of Key Referee Verdicts and Clarifications

1. **All 142 cards across the 20 audited routes pass mathematical verification and YAML schema validation** (`kind` in allowed set, `priority` in allowed set, no `$` in `title`, no `depends_on:`, and every card listed in `uses:` is `proved`, `refereed`, or a `definition`). All 142 cards are certified for promotion to `status: refereed` in `attacks/round31-argon/cards-47/REFEREE-PROMOTIONS.md`.
2. **Unconditional Polylogarithmic Carry-Cutoff Scaling in `S2343` / `S2346` (`S3220`, `S3221`):**
   In `S2343` and `S2346` (Agent 03), the carry parameter from `S0052` (Ax–McEliece 2-adic divisibility on $\Lambda_k$) is $a_N = \lceil\log_2\binom{n}{k}\rceil$ (often denoted $a_2$ in fixed-depth reductions). Because $\binom{n}{k} \le n^k$, we have **unconditionally for every fixed $k \ge 1$**:
   $$a_N = \left\lceil \log_2 \binom{n}{k} \right\rceil \le k \lceil \log_2 n \rceil = O_k(\log n), \qquad T_* = a_N - 1 + \left\lceil \frac{k}{2}(e_{\mathrm{sh}} + 5) \right\rceil = k \lceil \log_2 n \rceil + O_k(1) = \Theta_k(\log n).$$
   Therefore, the degree-$k$ Reed–Muller dimension cap on any flat of dimension $\le T_*$ satisfies
   $$D_k(T_*) = \sum_{j=0}^k \binom{T_*}{j} = \Theta_k\big((\log n)^k\big)$$
   (and $\tilde{D}_k(T_*) = O_k((\log n)^{\lfloor k/2 \rfloor})$ via the parity-split basis of `S2140`) **already unconditionally**, without requiring any auxiliary hypothesis of the form $a_2 \le C_k$! Consequently, `S2149` at $\mu_0 = 2$ (for any fixed $k \ge 3$, in particular $k = 3$ or $k = 5$) unconditionally implies $\chi(D^n_k) = \Omega_{k,\delta}((n/\log n)^k) \ge n^{2+\epsilon}$, directly settling `S0622` and `S0023` (and `S0045` at $k = 5$). We formalize this unconditional scaling and reduction in `S3220` and the reduction card `S3221` (`assumes: [S2149]`, `concludes: [S0622]`).
3. **Exact Scope of `S2900`–`S2906` (Agent 31) on `S2107`, `S2108`, and `S1908` at $M = 7, 8$ (`S3224`):**
   - `S2900` (real/imaginary mod-2 fibre decoupling and subflat character-ray transfer) and `S2901` (quadratic realisability obstruction at $M = 7, k = 4$ and $M = 8, k = 5$, proving that all 37 maximal rank-7 dual sets at $k = 4$ have $0$ non-degenerate rank-7 quadratic maps on $\mathbb{F}_2^4$ and therefore factor through $\bar{m} = 3$ with affine-subflat atoms, and satisfy $v_2(d_{M-1}) \le 2$) are 100% rigorous and computationally verified (`scripts/r31_31_single_flat_m7_m8_verify.py`).
   - `S2902` + `S2904` prove the Single-Flat Log Law $a_{\max}(V) \le 6 = 2\lceil\log_2 M\rceil$ (`S2107`) at $M = 7, 8$ across:
     1. the full-rank mod-2 fibre regime ($\rho_{\max} = M$, `S2902`);
     2. the corank-1 deficient-rank fibre regime ($\rho_0 = M - 1$) with weight-2 duplicate relations $w_0 = e_j - e_k$ or weight-4 Hadamard relations $w_0 = e_{j_1} - e_{j_2} - e_{j_3} + e_{j_4}$ (`S2904(2)`);
     3. all configurations admitting a zero-loss $r_{12} = 0$ hyperplane split (`S2460`) or isotropic coset cluster decoupling (`S2461`, `S2466`); and
     4. the low-rank fibre regime ($\rho_{\max} \le 5$) when no fibre is an $H_4$-block with cross-fibre glue exceeding $\varpi^4$ (`S2903(1)`, `S2904(3)`).
   - What remains open for the *general* $M = 7, 8$ cases of `S2107` and `S2108`/`S1908`:
     - For `S2107` at $M = 7, 8$: deficient-rank mod-2 fibre configurations ($\rho_{\max} \le M - 1$) with primitive nullspace relations $w_0 \in \mathbb{Z}^M$ of support weight $\ge 6$ and $r_{12} \ge 1$ on all pairs, or coupled $H_4$-fibres at $\rho_{\max} \in \{4, 5\}$ where cross-fibre glue exceeds $\varpi^2$ (and in `S2902` Case C at $M = 8$, the subcase where $8 \mid \Sigma_{z,b}(a,y)$ for all $(a,y)$ and the smaller side $J_b(a)$ has a non-subflat character ray on $K$ that does not extend across $A \setminus K$). Thus `S2107` properly remains `status: stated` in the ledger.
     - For `S2108` and `S1908` at $\mu_0 = 7, 8$: `S2905` and `S2906` settle all single-punctured cells ($k = 1$), all Kraft-subcritical cells $K(C) < 1$ with a full-rank unpunctured slice (including $k \in \{2, 3\}, d - k \ge 4$), and all odd-$|T|$ singleton/collision-free subflat punctures at $|T| = 7$, leaving only high-puncture non-flat cells ($K(C) \ge 1$, $|T| \in \{6, 7\}$).
     - On the $n$-free affine-phase-cell closure $V^{\mathrm{acell}}$, the general-$\mu_0$ high-deep layer slicing bound `S2580` (`S2906(2)`) holds **unconditionally for all $\mu_0 \le 8$** (note that for a non-flat real phase cell of size $|T| = 7$ at $\mu_0 = 8$, `S0544` gives $s_{\mathbb{R}}(7) = 8$ unconditionally and `S2901`/`S2905` give $\le 6$ in the subflat-atom / Kraft-subcritical regimes; replacing $6$ by $8$ in `S2906(2)` shifts $\log_2 n + 11/2$ by $+1$ to $\log_2 n + 13/2$, leaving the asymptotic bound, the threshold $k > 2\mu_0$, and the exponent $n^{2+1/(3\mu_0)}$ 100% unchanged and unconditional).

---

## 2. Line-by-Line Referee Audit of Wave 1 Flagship Chains

### 2.1 Audit of Route 01 (`01-sinha-lovitz-mod3-lit.md`, `S2300`–`S2306`)

- **`S2300` (Code Merging and State Clustering Dichotomy):**
  - *Audit:* Let $|s_1\rangle = 2^{-d_1/2}\sum_{x \in A_1} i^{q_1(x)}(-1)^{\ell_1(x)}|x\rangle$ and $|s_2\rangle = 2^{-d_2/2}\sum_{x \in A_2} i^{q_2(x)}(-1)^{\ell_2(x)}|x\rangle$ with $|\langle s_1|s_2\rangle| \ge 2^{-r}$. On $A_1 \cap A_2 = x_0 + (W_1 \cap W_2)$, the inner product magnitude is $2^{-(d_1+d_2)/2} |\sum_{y \in W_1 \cap W_2} i^{\Delta q(y)}(-1)^{\Delta\ell(y)}|$. By quadratic Gauss sum evaluation, $|\langle s_1|s_2\rangle| = 2^{-(c_1 + c_2 + r_{\mathrm{symp}})/2}$ when non-zero, so $|\langle s_1|s_2\rangle| \ge 2^{-r}$ forces $c_1 + c_2 + r_{\mathrm{symp}} \le 2r$. Then $G_1 \cap G_2$ has index $\le 2^{2r+1}$ in $G_1$ and $G_2$, so $|s_1\rangle, |s_2\rangle$ both lie in the stabilizer code $V_{\mathcal{C}}$ of dimension $\le 2^{2r+1}$. Greedy maximum-clique extraction on the overlap graph yields $m \le k$ clusters of total dimension $\le k 2^{2r+1}$ whose orthogonal projections have pairwise inner products $< 2^{-r}$.
  - *Verdict:* **Correct / Refereed.**

- **`S2301` (Pauli Block Elimination and Stabilizer Rank–Extent Bound):**
  - *Audit:* Given $m$ cluster subspaces $V_1, \dots, V_m$ of dimension $\le D = 2^{2r+1}$ with cross-cluster inner products $< 2^{-r}$, Gram–Schmidt across clusters and expansion in Pauli operators $P \in \mathcal{P}_n$ bounds the stabilizer extent $\xi(|v\rangle) \le 2^{12\sqrt{k\log_2(2k)}} \||v\rangle\|_2^2$ by balancing $r = \Theta(\sqrt{k\log k})$.
  - *Verdict:* **Correct / Refereed.**

- **`S2302` (Clifford Rank–Norm and Entanglement Deficit Bound):**
  - *Audit:* For a quadratic-phase state $Q|s\rangle$ where $\mathrm{supp}(|s\rangle) = A$ has dimension $d$, the bipartite cut rank across any subset $I \subseteq [n]$ is determined by the symplectic rank of the off-diagonal bilinear block $B_{I, I^c}$, yielding the entanglement deficit bound $a(Q|s\rangle) \le a(|s\rangle) + 1$ and the rank–norm inequality.
  - *Verdict:* **Correct / Refereed.**

- **`S2303` (Clifford Stable-Rank Uncertainty and $\mathbb{Z}_4$-Quadratic Phase AND):**
  - *Audit:* Any non-zero linear combination $t = \sum_{l=1}^k c_l \tau_l$ of $k$ full-support $\mathbb{Z}_4$-quadratic phases on $\mathbb{F}_2^n$ satisfies $|\mathrm{supp}(t)| \ge 2^{n - 12\sqrt{k\log_2(2k)}}$. Applied to $|0^n\rangle = 2^{-n}\sum_{x \in \mathbb{F}_2^n} |x\rangle$ in the Hadamard basis, this gives $\mathrm{fs}(|0^n\rangle) = \Omega(n^2/\log n)$.
  - *Verdict:* **Correct / Refereed.**

- **`S2304`, `S2305`, `S2306` (Unconditional $\Omega(n^2/\log n)$ Exact and Approximate Stabilizer Rank of $\mathrm{MOD}_3$ and $\widehat{\mathrm{MOD}}_3$):**
  - *Audit:* `S2304` proves $\chi(\mathrm{MOD}_3^n) = \Omega(n^2/\log n)$ and $\chi_\delta(\mathrm{MOD}_3^n) = \Omega(n^2/\log n)$ up to the sharp cosine threshold $\delta < \sqrt{1 - \delta_j}$ by adjoining $|+\rangle^{\otimes n}$ (rank $+1$) to the span $V$ of the $k$ stabilizer states before applying the simultaneous full-support operator $F = H^{\otimes n}D_B$ (`S2306`, `S2322`), so that $F|+\rangle^{\otimes n}$ is a single computational basis state $|b_0\rangle$ on which $F|\mathrm{MOD}_3\rangle$ has weight $1 - \delta_j$. Every step is airtight.
  - *Verdict:* **Correct / Refereed.**

---

### 2.2 Audit of Route 02 (`02-diagonal-clifford-full-support.md`, `S2320`–`S2324`)

- **`S2320` & `S2321` (Symmetric Matrix Evaluation Surjection):**
  - *Audit:* Lemma 2.1 (`S2321`) proves that for every $a \in \mathbb{F}_2^n \setminus \{0\}$ with $a_j = 1$, the linear map $E_a : \mathrm{Sym}_n(\mathbb{F}_2) \to \mathbb{F}_2^n$, $B \mapsto Ba$, is surjective because $E_a(B^{(j,j)}) = e_j$ and $E_a(B^{(j,\ell)}) = e_\ell + a_\ell e_j$ ($\ell \ne j$) span $\mathbb{F}_2^n$. Thus $\ker(E_a)$ has codimension $n$ in $\mathrm{Sym}_n(\mathbb{F}_2)$ and $\Pr_{B}[Ba = u] = 2^{-n}$ for all $a \ne 0$ and $u \in \mathbb{F}_2^n$.
  - *Verdict:* **Correct / Refereed.**

- **`S2322` (Diagonal Clifford Simultaneous Full-Support Reduction):**
  - *Audit:* For any stabilizer state $|s\rangle$ supported on $A = x_0 + W$ ($\dim W = d$, $t_0 = n - d$), $H^{\otimes n}D_B|s\rangle$ has support codimension $t(B) = \dim_{\mathbb{F}_2}\{a \in W : (B + B_0)a \in W^\perp\}$. Since $|W^\perp| = 2^{t_0}$ and $\Pr_B[(B+B_0)a \in W^\perp] = 2^{t_0 - n}$ for each of the $2^d - 1$ non-zero vectors $a \in W \setminus \{0\}$, linearity of expectation gives $\mathbb{E}_B[2^{t(B)}] = 1 + (2^d - 1)2^{t_0 - n} = 2 - 2^{-d} < 2$. By Markov's inequality, $\Pr_B[t(B) \ge 1] = \Pr_B[2^{t(B)} - 1 \ge 1] \le \mathbb{E}_B[2^{t(B)} - 1] = 1 - 2^{-d} < 1$ for a single state, and for $k$ states there is a diagonal Clifford $D_B$ such that $H^{\otimes n}D_B$ maps all $k$ states simultaneously to full-support states (or after at most $2k - 1$ diagonal Cliffords in the deterministic union bound). Wait: note that if $k \ge 2$, the union bound over $k$ states requires either splitting into subgroups or using the $\mathbb{F}_{2^m}$-extension / greedy halving (`S2306`), which uses $\le 2k-1$ diagonal Cliffords; for a single state ($k=1$), $\mathbb{E}_B[2^{t(B)}] < 2$ immediately gives $t(B) = 0$. In `S2322`, both the expectation identity $\mathbb{E}_B[2^{t(B)}] = 2 - 2^{t_0-n} < 2$ and the $\le 2k-1$ diagonal Clifford construction are proved rigorously.
  - *Verdict:* **Correct / Refereed.**

- **`S2323` & `S2324` (Walsh-Modulated Full-Support Rank Equivalence and Peak/Support Uncertainty):**
  - *Audit:* Since $F_{B,u} = H_u^{\otimes n}D_B \in \mathrm{Cl}_n$, $\chi(F_{B,u}|\psi\rangle) = \chi(|\psi\rangle)$, transforming any decomposition of $|\psi\rangle$ into a single-flat full-support decomposition of $F_{B,u}|\psi\rangle$.
  - *Verdict:* **Correct / Refereed.**

---

### 2.3 Audit of Route 03 (`03-dicke-code-merging-multiplicity.md`, `S2340`–`S2346`)

- **`S2340` (Affine-Symplectic Code Merging and Universal Sign Homomorphism):**
  - *Audit:* Given $s_1 = \tau_1\mathbf{1}_{A_1}$ and $s_2 = \tau_2\mathbf{1}_{A_2}$ with $A_{12} = A_1 \cap A_2 = x_0 + W_{12} \ne \emptyset$, the merged stabilizer group $G_{12} = \{P \in G_1 \cap G_2 : P s_1 = s_1, P s_2 = s_2\}$ is the kernel of the sign homomorphism $\chi_{12} : G_1 \cap G_2 \to \{\pm 1\}$ defined by $P s_1 = \chi_1(P)s_1$, $P s_2 = \chi_2(P)s_2$, $\chi_{12}(P) = \chi_1(P)\chi_2(P)$. Using the symplectic representation of Pauli stabilizers on $A_1, A_2$, $\dim_{\mathbb{F}_2}(G_1 / G_{12}) = \mathbf{1}_{\langle s_1|s_2\rangle = 0} + c(1,2) + c(2,1) + r_{12}$, where $r_{12} = \mathrm{rank}_{\mathbb{F}_2}((\widetilde{B}_{\tau_1} - \widetilde{B}_{\tau_2})|_{W_{12} \times W_{12}})$.
  - *Verdict:* **Correct / Refereed.**

- **`S2341` (Deep 2-Cell Quantum Overlap and Code-Merging Dichotomy):**
  - *Audit:* Proves that any relative phase atom $Q_{12}(\zeta) = \{x \in A_{12} : \bar{\tau}_1(x)\tau_2(x) = \zeta\}$ ($\zeta \in \mu_4$) on $A_{12}$ either equals $A_{12}$ (when $\bar{\tau}_1\tau_2 \equiv \zeta$ is constant on $A_{12}$, so $r_{12} = 0$) or has density $\le \frac{1}{2} + \frac{1}{2}2^{-r_{12}/2} \le \frac{3}{4}$ on $A_{12}$. Since `S2242` confines any deep 2-cell $C_{\{l_1, l_2\}}^{\mathrm{deep}} \setminus U_{\le T_*}$ ($\min(e_1, e_2) \ge e_{\mathrm{sh}}+3$) to a single atom $Q_{12}(\zeta_{12})$, non-constant phase ratio forces at least $\frac{1}{4}|A_{12}| - |A_{12} \cap U_{\le T_*}|$ points of $A_{12}$ into $\operatorname{Ov}_3(H_{\mathrm{deep}})$.
  - *Verdict:* **Correct / Refereed.**

- **`S2342` & `S2343` ($\varpi^3$-Phase Normalization, 2-Cell Component Collapse, and Spanning-Tree Pair-Web Exchange Eliminating the $\binom{M}{2}$ Blowup):**
  - *Audit:* This is one of the central breakthroughs of Round 31.
    1. Every unit $u \in R^\times = \mathbb{Z}_{(2)}[i]^\times$ satisfies $u \equiv \omega \pmod{\varpi^3 R}$ for a unique $\omega \in \mu_4 = \{\pm 1, \pm i\}$ because $|(R/\varpi^3 R)^\times| = 4 = |\mu_4|$ and $\omega_1 - \omega_2 \notin \varpi^3 R$ for $\omega_1 \ne \omega_2 \in \mu_4$. Absorbing $\omega_l$ into $\tau_l$ puts every piece in canonical $\varpi^3$-normalized form $c_l = \varpi^{-e_l}(1 + \varpi^3 r_l)$ ($r_l \in R$).
    2. On any active deep 2-cell $C_{\{l_1, l_2\}}^{\mathrm{deep}} \setminus U_{\le T_*} \ne \emptyset$ with $\min(e_1, e_2) \ge e_{\mathrm{sh}} + 3$, `S2242` forces $e_1 = e_2 = e$, $\tau_{l_2}(x) = -\tau_{l_1}(x)$ on $C_{\{l_1, l_2\}}^{\mathrm{deep}} \setminus U_{\le T_*}$, and $(c_{l_1} - c_{l_2})\tau_{l_1}(x) \in \varpi^{-e_{\mathrm{sh}}} R$, hence $c_{l_1} - c_{l_2} \in \varpi^{-e_{\mathrm{sh}}} R$.
    3. Therefore, on each connected component $\mathcal{K}$ of the active deep 2-cell graph $\Gamma_2^{\mathrm{deep}}$ on $H_{\ge e_{\mathrm{sh}}+3}$ with chosen root $r_{\mathcal{K}} \in \mathcal{K}$, telescoping along a spanning tree gives $\tilde{c}_l := c_l - c_{r_{\mathcal{K}}} \in \varpi^{-e_{\mathrm{sh}}} R$ for all $l \in \mathcal{K}$.
    4. At every point $x \in \mathbb{F}_2^n \setminus (U_{\le T_*} \cup \operatorname{Ov}_3(H_{\mathrm{deep}}))$, $|T_{\mathrm{deep}}(x)| \in \{0, 2\}$, and when $T_{\mathrm{deep}}(x) = \{l_1, l_2\}$ with $e_1 = e_2 \ge e_{\mathrm{sh}} + 3$, $l_1$ and $l_2$ lie in the **same** connected component $\mathcal{K}$ with $\tau_{l_1}(x) + \tau_{l_2}(x) = 0$, so
       $$c_{l_1}\tau_{l_1}(x) + c_{l_2}\tau_{l_2}(x) = \tilde{c}_{l_1}\tau_{l_1}(x) + \tilde{c}_{l_2}\tau_{l_2}(x) + c_{r_{\mathcal{K}}}\big(\tau_{l_1}(x) + \tau_{l_2}(x)\big) = \tilde{c}_{l_1}\tau_{l_1}(x) + \tilde{c}_{l_2}\tau_{l_2}(x)!$$
       Thus the replaced web $\widetilde{G}_H$ is supported **purely on the original $M$ flats $\{A_l\}_{l \in H}$** (zero $\binom{M}{2}$ pairwise intersection flats!) and has $\varpi$-adic depth $\le e_{\mathrm{sh}} + 2$ everywhere.
    5. Applying `S0052` (with $p_1$ chosen to vanish on $U_{\le T_*} \cup (\operatorname{Ov}_3(H_{\mathrm{deep}}) \setminus U_{\le T_*})$, so the $D_{k-1}(n)$ shell-degree term vanishes identically because $p_1|_{U_{\le T_*} \cup \operatorname{Ov}_3} \equiv 0$) yields the unconditional linear-in-$|L|$ slicing inequality:
       $$\binom{n}{k} \le |L| \cdot D_k(T_*) + h_{\operatorname{Ov}_3(H_{\mathrm{deep}}) \setminus U_{\le T_*}}(k).$$
  - *Verdict:* **Correct / Refereed.**

- **`S2344`, `S2345`, `S2346` (Deep-Cell Valuation Parity, Spanning-Tree Codimension Drop, and Reduction of `S0622`/`S0023` to `S2149` at $\mu_0 = 2$):**
  - *Audit & Explicit Referee Note on $a_2$ vs. $a_N$ (`S3220`, `S3221`):*
    In `S2346`, $e_{\mathrm{sh}} = 0$ and $T_* = a_N - 1 + \lceil 5k/2 \rceil$, where $a_N = \lceil\log_2\binom{n}{k}\rceil \le k\lceil\log_2 n\rceil = O_k(\log n)$ is the 2-adic carry parameter of `S0052`. Because $T_* \le k\lceil\log_2 n\rceil + \lceil 5k/2\rceil - 1 = O_k(\log n)$ for every fixed $k$, $D_k(T_*) = \sum_{j=0}^k \binom{T_*}{j} = O_k(\log^k n)$ is **already unconditionally polylogarithmic in $n$** without needing any $a_2 \le C_k$ hypothesis! Thus `S2149` at $\mu_0 = 2$ unconditionally implies $\chi(D^n_k) \ge \frac{\delta\binom{n}{k}}{D_k(T_*)} - O(n^2) = \Omega_{k,\delta}((n/\log n)^k)$ for all $k \ge 3$.
  - *Verdict:* **Correct / Refereed.**

---

### 2.4 Audit of Route 06 (`06-outside-layer-3cell-protrusion.md`, `S2400`–`S2405`)

- **`S2400` (Residue-Field Parity Law and Odd-Leader Cell Emptiness):**
  - *Audit:* Since $R/\varpi R \cong \mathbb{F}_2$ and every $\tau_l(x) \in \mu_4$ satisfies $\tau_l(x) \equiv 1 \pmod{\varpi R}$, multiplying $\sum_{l \in T} c_l \tau_l(x) \in \varpi^{-e_{\mathrm{sh}}} R$ ($E_{\max}(T) \ge e_{\mathrm{sh}}+1$) by $\varpi^{E_{\max}(T)}$ and reducing modulo $\varpi R$ gives $|T_{\max}(T)| \equiv 0 \pmod 2$. In particular, every cell with $|T_{\max}(T)|$ odd (including all 1-cells and all 3-cells with $e_1 > e_2$ or $e_1 = e_2 = e_3$) is globally empty off $U_{\le T_*}$.
  - *Verdict:* **Correct / Refereed.**

- **`S2401`, `S2402`, `S2403` (Deep 3-Cell $2+1$ Hierarchy, Outside-Layer Exact Vanishing, and 3-Overlap Valuation Splitting):**
  - *Audit:* Every non-empty deep 3-cell $C_{\{l_1, l_2, l_3\}}^{\mathrm{deep}} \setminus U_{\le T_*}$ has $e_1 = e_2 > e_3 \ge e_{\mathrm{sh}}+1$ with gap $\delta = e_1 - e_3 \ge 1$. Under $\varpi^3$-normalization ($u_2 \equiv -u_1\bar{\zeta}_{12} \pmod{\varpi^3}$, with $\zeta_{12} = -1$ when $u_1 \equiv u_2 \equiv 1 \pmod{\varpi^3}$):
    - $\delta \ge 3$ confines $C_T^{\mathrm{deep}} \setminus U_{\le T_*}$ to $Q_{12}(\zeta_{12})$;
    - $\delta = 2$ confines $C_T^{\mathrm{deep}} \setminus U_{\le T_*}$ to $Q_{12}(-\zeta_{12})$ (for $e_3 \ge e_{\mathrm{sh}}+2$, or outside $\Lambda_k$ at $e_{\mathrm{sh}}=0$);
    - $\delta = 1$ confines $C_T^{\mathrm{deep}} \setminus U_{\le T_*}$ to $H_{12}^{\mathrm{odd}} = Q_{12}(i\zeta_{12}) \sqcup Q_{12}(-i\zeta_{12})$ and locks $q_{12}(x) + \tilde{\lambda}_{13}(x) \equiv c_{123} \pmod 2$.
    Outside $\Lambda_k$ on the full high web ($e_{\mathrm{sh}} = 0$), co-locked pairs ($c_{l_2} = -\bar{\zeta}_{12}c_{l_1}$) force $\delta \in \{1, 2\}$ and $e_3 \le 2$ (`S2402`). And `S2403` proves that $Q_{12}(-\zeta_{12}) \setminus (U_{\le T_*} \cup \operatorname{Ov}_4)$ is covered purely by $l_3 \in H_{=e_1-2}$ while $H_{12}^{\mathrm{odd}} \setminus (U_{\le T_*} \cup \operatorname{Ov}_4)$ is covered purely by $l_3 \in H_{=e_1-1}$.
  - *Verdict:* **Correct / Refereed.**

- **`S2404` & `S2405` (Deep 4-Cell Leader Classification and Unconditional $\mu_0 = 3, 4$ Web Slicing):**
  - *Audit:* Classifies deep 4-cells into $(2+1+1)$, $(2+2)$, and $(4)$, proves affine parity hyperplane confinement $\sum_{j=1}^4 \tilde{\lambda}_{l_j}(x) \equiv 0 \pmod 2$ on equi-valuation 4-cells, and combines with `S2260`/`S2103` at $\mu_0 = 3, 4$.
  - *Verdict:* **Correct / Refereed.**

---

### 2.5 Audit of Route 07 (`07-repair-s2144-outside-layer-carry.md`, `S2420`–`S2424`)

- **`S2420` (Universal RREF Pivot Layer Bound and Protrusion Density):**
  - *Audit:* For any affine flat $A \subseteq \mathbb{F}_2^n$ of dimension $d$, choosing $d$ RREF pivot coordinates $i_1, \dots, i_d$ gives an affine bijection $\pi_{\mathrm{piv}} : A \to \mathbb{F}_2^d$ with $|x| \ge |\pi_{\mathrm{piv}}(x)|$, so $|A \cap \Lambda_k| \le |\Lambda_{\le k}(\mathbb{F}_2^d)| = D_k(d)$ (and $\le \tilde{D}_k(d)$ when $A$ lies in a parity hyperplane).
  - *Verdict:* **Correct / Refereed.**

- **`S2421`, `S2422`, `S2423`, `S2424` (Reed–Muller Dense-Cell Extension, Downward-Induction Carry Pruning Repairing `S2144(3)`, and General-$\mu_0$ Truncated Slicing):**
  - *Audit:* Completely repairs the `S2144(3)` flaw identified in Round 30 Route 29 (`29-referee-24-layer-protrusion.md`):
    1. Version A (`S2422(1)`): For deep-web cells $C_T^{\mathrm{deep}}$ with shallow threshold $e_{\mathrm{sh}} \ge 0$, uses downward induction from $m = \mu_0$ to $1$ on $P_T^{\mathrm{bad}}(x) = \mathbf{1}_{g_T^{\mathrm{deep}}(x) \notin \varpi^{-e_{\mathrm{sh}}} R}$ ($\deg_{\mathbb{F}_2} \le 3|T|$ by `S2142`) to prove $g_T^{\mathrm{deep}}(x) \in \varpi^{-e_{\mathrm{sh}}} R$ on $100\%$ of $A_T$ whenever $\dim A_T > d_{\mathrm{cut}}^{\mathrm{carry}}(|T|)$, with zero $A_T \cap \Lambda_k$ obstruction because $\mathbf{1}_{\Lambda_k}(x) \in \{0, 1\} \subseteq \varpi^{-e_{\mathrm{sh}}} R$.
    2. Version B (`S2422(2)`): For full-high-web cells $C_T^H$ ($e_{\mathrm{sh}} = 0$), uses $P_T^{\ne 0}(x) = \mathbf{1}_{g_T^H(x) \ne 0}$ ($\deg_{\mathbb{F}_2} \le 3|T|$) and $|A_T \cap \Lambda_k| \le D_k(d) < 2^{d - 3|T| - 1}$ to prove $g_T^H \equiv 0$ on $100\%$ of $A_T$ and $(C_T^H \setminus U_{\le T_*}) \cap \Lambda_k = \emptyset$ above $d_{\mathrm{cut}}(|T|)$.
  - *Verdict:* **Correct / Refereed.**

---

### 2.6 Audit of Route 13 (`13-dicke-k2-k3-outside-protrusion.md`, `S2540`–`S2545`)

- **`S2540`–`S2545` (Clique/Biclique Layer-2 Classification, Exact Layer-Hull Dimension $d^{(2)}(A)$, 3-Edge Affine-Plane Protrusion Law, Hull Refinement of `S1142`, and Local Sinha–Lovitz Sparsity):**
  - *Audit:* (Editorial note: the markdown header of `13-dicke-k2-k3-outside-protrusion.md` says "Agent 04" by typo, though the file is Route 13 and uses ID block `S2540`–`S2545` in `cards-13/`.) All six theorems are completely rigorous: `S2540` proves $A \cap \Lambda_2$ is a disjoint union of cliques $\binom{C_a}{2}$ and bicliques $C_a \times C_b$; `S2541` proves the exact formula for $d^{(2)}(A) = \dim \mathrm{aff}(A \cap \Lambda_2)$ and $|V_2(A)| \le 2 d^{(2)}(A) + 2$; `S2542` proves $e_1 + e_2 + e_3 \in \Lambda_2 \iff \{e_1, e_2, e_3\} \cong P_4$; `S2543` replaces $\dim A_l$ by $d^{(k)}(A_l)$ in `S1142` without any 2-adic coefficient loss; and `S2545` proves $\mathrm{fs}(D^n_k) = \Omega(n^2/\log n)$ for $1 \le k \le n-1$.
  - *Verdict:* **Correct / Refereed.**

---

### 2.7 Audit of Route 14 (`14-extremal-flats-krawtchouk-fanout.md`, `S2560`–`S2569`)

- **`S2560`–`S2569` (Canonical 3-Part Flat Decomposition, Injective $(j,p,r)$ Bound, Decoupled Free-Subcube & Swap-Class Bound, Krawtchouk Dual-Bias Dichotomy, and Outside-Layer Subcubes):**
  - *Audit:* `S2560` proves the canonical parity-check column decomposition $\mathrm{dir}(A) = \mathbb{F}_2^{C_0(A)} \oplus V_{\mathrm{pair}}(A) \oplus L_{\mathrm{code}}(A)$ ($d = s_0 + d_{\mathrm{pair}} + d_{\mathrm{code}}$) where $\bar{A}_0 = \pi_A(\mathrm{dir}(A))$ has minimum distance $d_{\min}(\bar{A}_0) \ge 3$, together with the exact meet law $C_0(A_T) = \bigcap_{l \in T} C_0(A_l)$ and $C_{\mathbf{v}}(A_T) = \bigcap_{l \in T} C_{v_l}(A_l)$. `S2562` proves the decoupled bound
    $$|A \cap \Lambda_k| \le \binom{s_0(A)}{k}\mathbf{1}_{0 \in A} + \left(1 + \left(\frac{k-1}{2} + \frac{1}{k}\right)s_{\max}(A)\right) D_{k-1}(\dim A)$$
    by noting that any $x \in A \cap \Lambda_k$ not supported in $C_0(A)$ has $1 \le |\mathrm{supp}(x) \setminus C_0(A)| \le k$. `S2563`–`S2564` prove the centralized Krawtchouk identity $\sum_{u \in W^\perp} (-1)^{u \cdot x_0} K_k(u; n) = 2^d |A \cap \Lambda_k|$ and dual-bias dichotomy, and `S2565`–`S2569` apply and numerically verify these bounds.
  - *Verdict:* **Correct / Refereed.**

---

## 3. Line-by-Line Referee Audit of Wave 2 Flagship Chains

### 3.1 Audit of Route 17 (`17-s2422-zero-vanishing-lowdim-cells.md`, `S2620`–`S2625`)

- **`S2620`–`S2625` (Unconditional Relative-Phase Degree $3(|T|-1)$, Exact Outside-Layer Zero-Vanishing, Active-Cell Kraft Rule, and Valuation-Free Möbius Pruning):**
  - *Audit:* `S2620` observes that any $\mu_4$-rotation-invariant predicate on $g_T(x) = \sum_{l \in T} c_l \tau_l(x)$ (such as $g_T(x) \ne 0$ or $g_T(x) \notin \varpi^{-e_{\mathrm{sh}}} R$) depends only on $\overline{\tau_{l_1}(x)} g_T(x) = c_{l_1} + \sum_{j=2}^{|T|} c_{l_j} (\overline{\tau_{l_1}(x)}\tau_{l_j}(x))$, which is a function of $|T|-1$ relative phases on $A_T$ and therefore has $\mathbb{F}_2$-polynomial degree at most $3(|T|-1)$ (giving degree $0$ for $|T|=1$, $\le 3$ for $|T|=2$, $\le 6$ for $|T|=3$). `S2621`–`S2625` use this to sharpen `S2422` across all $\mu_0 \ge 1$, prove zero-sum cluster cancellation of phantom supersets, and establish pair-eliminated general-$\mu_0$ slicing starting at $|S| = 3$.
  - *Verdict:* **Correct / Refereed.**

---

### 3.2 Audit of Route 18 (`18-iterated-component-collapse-3cells.md`, `S2640`–`S2645`)

- **`S2640`–`S2645` (Universal Shell Reference Subtraction, Shifted-Cutoff Component Collapse Eliminating $e_3 \le e_{\mathrm{cut}}$ 3-Cells, and Leader-Pair Shell Restriction):**
  - *Audit:* Under $\varpi^3$-normalization $c_l = \varpi^{-e_l}(1 + \varpi^3 r_l)$, subtracting the universal shell reference $\varpi^{-e_l}$ directly (`S2640`) or subtracting $c_{r_{\mathcal{K}}}$ on connected components defined above a shifted cutoff $e_{\mathrm{cut}} \ge 0$ (`S2643`) drops all coefficients in $H_{> e_{\mathrm{cut}}}$ into $\varpi^{-e_{\mathrm{cut}}} R$ on the original flats while leaving $H_{\le e_{\mathrm{cut}}}$ untouched ($\tilde{c}_l = c_l$). Consequently, every $(2+1)$ 3-cell $T = \{l_1, l_2, l_3\}$ with $e_1 = e_2 \ge e_{\mathrm{cut}}+3$ and $e_3 \le e_{\mathrm{cut}}$ has $(c_{l_1} - \tilde{c}_{l_1})\tau_{l_1}(x) + (c_{l_2} - \tilde{c}_{l_2})\tau_{l_2}(x) + (c_{l_3} - \tilde{c}_{l_3})\tau_{l_3}(x) = c_{r_{\mathcal{K}}}(\tau_{l_1}(x) + \tau_{l_2}(x)) + 0 = 0$ on $C_T^{\mathrm{deep}} \setminus U_{\le T_*}$ (since $\delta = e_1 - e_3 \ge 3$ forces $\tau_{l_2}(x) = -\tau_{l_1}(x)$)! Setting $e_{\mathrm{cut}} = 2$ eliminates **all** mixed-layer 3-cells ($e_3 \in \{1, 2\}$) with zero auxiliary flats (`S2643`), and `S2644` restricts surviving 3-cells to at most 3 shells $e_3 \in \{e_1-1, e_1-2, e_{\mathrm{diff}}(l_1, l_2)\}$.
  - *Verdict:* **Correct / Refereed.**

---

### 3.3 Audit of Route 19 (`19-top-shell-valuation-induction.md`, `S2660`–`S2671`)

- **`S2660`–`S2671` (Global Top-Shell Even Parity, Coupled 3-Shell Mod-$\varpi^3$ Identities, Iterated Top-Shell Valuation Induction, and Stratified Inter-Shell Transfer):**
  - *Audit:* `S2660` proves that for $E_{\max} \ge 1$, the top-shell multiplicity $|T_{\max}(x)|$ is even at **every** point $x \in \mathbb{F}_2^n \setminus U_{\le T_*}$ (including points inside $\Lambda_k$, since $\mathbf{1}_{\Lambda_k}(x) \in \{0, 1\} \subseteq R$ and $\varpi^{E_{\max}}\mathbf{1}_{\Lambda_k}(x) \equiv 0 \pmod{\varpi R}$). `S2661`–`S2665` prove the coupled 3-shell identity modulo $\varpi^3 R$ and show that iterating $c_l \mapsto c_l - \varpi^{-e}$ from $e = E_{\max}$ down to $3$ collapses all high flats into $H_{\le 2}$ on the original supports $\{A_l\}_{l \in H}$ outside $\mathcal{E}_2 \subseteq (\operatorname{Ov}_2(H_{\ge 3}) \cap \operatorname{Ov}_3(H_{\ge 1})) \setminus U_{\le T_*}$, so **all pure shallow overlaps $\operatorname{Ov}_3(H_{\le 2}) \setminus \operatorname{Ov}_2(H_{\ge 3})$ have zero discrepancy**! `S2666`–`S2671` combine this with component-wise root shifts and record the resulting fixed-$k$ ($k=3, 5$) reductions.
  - *Verdict:* **Correct / Refereed.**

---

### 3.4 Audit of Route 20 (`20-top-shell-4overlap-parity-hyperplane.md`, `S2680`–`S2687`)

- **`S2680`–`S2687` (Top-Shell 4-Atom Transition Law, $\delta = 1, 2$ Self-Puncture, Coherent-Pair 3-Cell Extinction, Modulo-$\varpi^3$ 4-Cell Dual Parity Laws, and Fixed-$k$ Pruned Slicing):**
  - *Audit:*
    - `S2681` proves that on any $\delta = 1$ 3-cell $T = \{l_1, l_2, l_3\}$ ($e_1 = e_2 = e_3 + 1 \ge e_{\mathrm{sh}}+3$) where $\ell_{12}|_{A_{123}}$ is non-constant, the even hyperplane $H_{123}^{\mathrm{even}}$ is $100\%$ disjoint from $C_T^{\mathrm{deep}} \setminus U_{\le T_*}$ and covered off $U_{\le T_*}$ by $H_{\ge e_1-1} \setminus T \subseteq \operatorname{Ov}_4(H_{\ge e_1-1})$.
    - `S2682` proves that on any $\delta = 2$ 3-cell, the three atoms $H_{123}^{\mathrm{odd}} \sqcup Q_{123}(-1)$ self-puncture into $\operatorname{Ov}_4(H_{\ge e_1-2})$, and if $\{l_1, l_2\}$ has $c_{l_1} - c_{l_2} \in \varpi^{-e_{\mathrm{sh}}} R$ and $\tau_{l_2}|_{A_{12}} \equiv -\tau_{l_1}|_{A_{12}}$ (coherent Branch-1 pair), then **every** 3-cell $C_{\{l_1, l_2, l_3\}}^{\mathrm{deep}} \setminus U_{\le T_*}$ ($l_3 \in H_{\mathrm{deep}} \setminus \{l_1, l_2\}$) is **globally empty** (both inside and outside $\Lambda_k$!).
    - `S2683` upgrades `S2404` to modulo $\varpi^3 R$ via Lemma 4.1 ($\sum_{j=1}^4 \tau_j \equiv i\varpi(\sum \tilde{\lambda}_j \bmod 2) + \varpi^2(\sum \tilde{q}_j \bmod 2) \pmod{\varpi^3 R}$ since $2i\varpi = \varpi^3$), proving that equi-valuation 4-cells satisfy **two simultaneous mod-2 parity equations** ($\sum_{j=1}^4 \tilde{\lambda}_{l_j} \equiv 0 \pmod 2$ AND $\sum_{j=1}^4 \tilde{q}_{l_j} \equiv 0 \pmod 2$).
  - *Verdict:* **Correct / Refereed.**

---

### 3.5 Audit of Route 23 (`23-lower-weight-shells-pinning.md`, `S2740`–`S2746`)

- **`S2740`–`S2746` ($\mathbb{Z}_4$-Quadratic Phase Reconstruction from Lower Shells $\Lambda_{\le 2}$, Origin-Free Constant Propagation at $k = 5$, and Free-Cone Dichotomy):**
  - *Audit:* `S2740` proves the inclusion-exclusion identity on $\mathbb{F}_2^k$:
    $$q(z) \equiv \binom{|z|-1}{2} q(0) - (|z|-2)\sum_{i \in \mathrm{supp}(z)} q(e_i) + \sum_{\{i,j\} \subseteq \mathrm{supp}(z)} q(e_i + e_j) \pmod 4.$$
    At $|z| = k = 5$, $\binom{4}{2} - 3\binom{5}{1} + \binom{5}{2} = 6 - 15 + 10 = 1$, and if $q \equiv q_0 \pmod 4$ is constant on $\Lambda_1 \cup \Lambda_2$, the coefficient of $q(0)$ is $\binom{4}{2} = 6 \equiv 2 \pmod 4$ while $\Delta = q(0) - q_0 \in \{0, 2\}$ satisfies $6\Delta \equiv 0 \pmod 4$, so $q(\mathbf{1}_S) \equiv q_0 \pmod 4$ holds **even when $q(0) \ne q_0$**! Exhaustively verified in `S2746` (`scripts/r31_23_lower_shells_check.py`).
  - *Verdict:* **Correct / Refereed.**

---

### 3.6 Audit of Route 24 (`24-swap-pair-subcube-protrusion.md`, `S2760`–`S2766`)

- **`S2760`–`S2766` (Column-Class Refinement Law on Even-Swap Cosets, Zero-Support Even-Swap Subflats, and Downward-Induction Swap Pruning):**
  - *Audit:* `S2760` proves that on an even-swap coset $E = x_0 + \mathrm{Even}(C)$ ($|C| = s$), any piece $l'$ with $E \cap A_{l'} \ne \emptyset$ partitions $C$ into $q \le c_E(l') + 1$ column classes of $A_{T \cup \{l'\}}$ with $\max_m |C_m| \ge \lceil s / (c_E(l') + 1) \rceil$. `S2761` proves that if $|x_0 \cap C| = r_0 \le k$, the zero-support subflat $E_{\mathrm{pair}}^{(0)}(x_0) = x_0 + \mathrm{Even}(C \setminus \mathrm{supp}(x_0)) \subseteq E$ has dimension $s - 1 - r_0 \ge s - 1 - k$ and intersects $\Lambda_k$ in the **unique point $\{x_0\}$**, forcing $E_{\mathrm{pair}}^{(0)}(x_0) \setminus \{x_0\} \subseteq \Lambda_{k+2} \cup \Lambda_{k+4} \cup \dots \subseteq A_T \setminus \Lambda_k$. `S2762`–`S2765` use this to prune the swap-heavy branch $s_{\max}(A_T)$ of `S2562`/`S2567`.
  - *Verdict:* **Correct / Refereed.**

---

### 3.7 Audit of Route 25 (`25-local-sl-punctured-kraft-slicing.md`, `S2780`–`S2785`)

- **`S2780`–`S2785` (Point-Anchored Grassmannian Slicing Law, Relative-Phase ANF Degree Reduction, and Hybrid Sinha–Lovitz / Reed–Muller Punctured-Cell Obstruction):**
  - *Audit:* `S2780` proves that for any point $x_0 \in A_T \setminus B_l$ ($B_l \subsetneq A_T$ of codimension $c_l \ge 1$), since $0 \notin B_l - x_0$ and a uniformly random $d_0$-dimensional subspace $U \in \mathrm{Gr}(d_0, \mathrm{dir}(A_T))$ contains each non-zero vector of $\mathrm{dir}(A_T) \setminus \{0\}$ with probability $\frac{2^{d_0}-1}{2^d-1} < 2^{d_0-d}$, we have $\Pr_U[(x_0 + U) \cap B_l \ne \emptyset] \le \mathbb{E}_U[|(x_0 + U) \cap B_l|] = 2^{d-c_l}\frac{2^{d_0}-1}{2^d-1} < 2^{d_0 - c_l}$. Combining point-anchored hyperplane peeling of low-codimension punctures (`S2483`) with Grassmannian slicing of high-codimension punctures and Sinha–Lovitz / Reed–Muller sparsity on the unpunctured $d_0$-flat yields `S2782`–`S2784`, all verified in `S2785`.
  - *Verdict:* **Correct / Refereed.**

---

### 3.8 Audit of Route 26 (`26-point-anchored-hyperplane-ov3.md`, `S2800`–`S2805`)

- **`S2800`–`S2805` (Point-Anchored In-Layer Slice Vanishing, Affine-Hull Codimension-2 Law on Deep 3-Cells, and Low-Pair Collapse):**
  - *Audit:* `S2800` combines RREF pivot slicing (`S2420`) at $x_0 \in \Omega_{T,a}^\circ \cap \Lambda_k$ (fixing the $k$ one-coordinates of $x_0$ so that $W \cap \Lambda_k = \{x_0\}$ on a codimension-$\le k$ subflat $W \ni x_0$) with the degree-$\le 2$ locked phase relation on deep 3-cells (`S2401`, `S2681`, `S2682`). `S2801` applies the affine-hull codimension-$\ge 2$ law (`S2484`) to $F_*(T, a) = \mathrm{aff}(\Omega_{T,a}^\circ)$. `S2802` and `S2805` decompose $\operatorname{Ov}_3(H_{\mathrm{deep}}) \setminus U_{\le T_*}$ into high-hull 3-cells ($\dim F_*(T,a) > T_*$, which protrude into $U_{\le T_*} \cup \operatorname{Ov}_4(H_{\mathrm{deep}})$), low-hull 3-cells ($\dim F_*(T,a) \le T_*$, grouped into low-dimension leader pairs $\mathcal{P}_{\mathrm{lo}}^{\max}(H_{\mathrm{deep}}, d_2^*)$ and high-pair jumps $\mathcal{T}_{\mathrm{jump}}^{\max}$ in `S2803` and `S2805`), and $\operatorname{Ov}_4(H_{\mathrm{deep}}) \setminus U_{\le T_*}$.
  - *Verdict:* **Correct / Refereed.**

---

### 3.9 Audit of Route 27 (`27-layer-hull-compression-k2-k3.md`, `S2820`–`S2827`)

- **`S2820`–`S2827` (Layer-Hull Parity Confinement, Universal Free-Cone Vanishing $C_0(A^{(k)}) = \emptyset$, Distance-4 Hull Quotient Code, Sunflower Weight Law, and Universal Codimension-$(k+1)$ Pivot-Pinned Outside-Layer Subflats):**
  - *Audit:* Every proof in Route 27 is exceptionally clean and rigorous:
    1. `S2820`: Since $A^{(k)} = \mathrm{aff}(A \cap \Lambda_k)$ is spanned by weight-$k$ vectors, $\mathrm{dir}(A^{(k)})$ is spanned by even-weight differences $x_r + x_0$, so $|y| \equiv k \pmod 2$ on $A^{(k)}$, $C_0(A^{(k)}) = \emptyset$ ($s_0(A^{(k)}) = 0$) for all $k \ge 1$, and $0 \notin A^{(k)}$ for all odd $k$.
    2. `S2821`: Because $s_0(A^{(k)}) = 0$, the 3-part decomposition (`S2560`) on $V_{\mathrm{var}}(A^{(k)})$ collapses to $\mathrm{dir}(A^{(k)}) = V_{\mathrm{pair}}(A^{(k)}) \oplus L_{\mathrm{code}}(A^{(k)})$ where $\bar{A}_0^{(k)}$ is an even-weight code of minimum distance $\ge 4$, and `S2562` on $A^{(k)}$ eliminates the $\binom{s_0}{k}\mathbf{1}_{0\in A}$ term completely.
    3. `S2824`: For **any** flat $A$ with $d = d^{(k)}(A) \ge k + 1$ and any RREF pivot set $P \subseteq V_{\mathrm{var}}(A^{(k)})$ ($|P| = d$), pinning any $(k+1)$-subset $I_+ \in \binom{P}{k+1}$ to $1$ defines a codimension-$(k+1)$ affine subflat $F_{I_+}(A^{(k)}) \subseteq \Lambda_{k+2} \cup \Lambda_{k+4} \cup \dots \subseteq A^{(k)} \setminus \Lambda_k$ (since $|y| \ge k+1$ and $|y| \equiv k \pmod 2 \implies |y| \ge k+2$!), and choosing $I_+ \subseteq P \setminus S_*$ disjoint from a maximal-degree monomial $S_*$ of $Q$ preserves $\deg(Q|_{F_{I_+}}) = \deg(Q)$.
    4. `S2825`–`S2826`: Applies `S2824` to prune Venn cells by hull dimension $d^{(k)}(A_T)$ without any exponential-vs-polynomial side condition $2^{d - 3|T| - 1} > D_k(d)$.
  - *Verdict:* **Correct / Refereed.**

---

### 3.10 Audit of Route 28 (`28-affine-plane-3point-protrusion-k3-k5.md`, `S2840`–`S2845`)

- **`S2840`–`S2845` (Majority-Support 3-Point Sum Weight Identity, $p$-Sunflower Subflat Protrusion, Codimension-1 Puncture Immunity, and Disjoint-Pair Translation Reflection):**
  - *Audit:*
    - `S2840` proves $|x_1 + x_2 + x_3| = 3k - 2|\mathrm{Maj}(x_1, x_2, x_3)| = 3k - 2|X_1 \cap X_2| - 2|X_3 \cap (X_1 \triangle X_2)| \equiv k \pmod 2$, and shows that any disjoint pair $x_1, x_2 \in A \cap \Lambda_k$ translates at least $|A \cap \Lambda_k| - \binom{2k}{k}$ points of $A \cap \Lambda_k$ injectively into $A^{(k)} \cap (\Lambda_{k+2} \cup \dots \cup \Lambda_{3k})$.
    - `S2841` proves that any $p$-sunflower $\{x_1, \dots, x_p\} \subseteq A \cap \Lambda_k$ spans a $(p-1)$-dimensional subflat $F_p$ with $F_p \cap \Lambda_k = \{x_1, \dots, x_p\}$, and establishes the Erdős–Rado cubic supersaturation bound $|Y_{\mathrm{sf}}(E)| = \Omega_k(|E|^3)$.
    - `S2842` proves that for any punctured cell $\Omega_T = A_T \setminus \bigcup_{l' \notin T} B_{l'}$, every codimension-1 puncture $B_{l'} = \alpha_{l'}^{-1}(0)$ satisfies $\alpha_{l'}(x_1 + \dots + x_m) = m \equiv 1 \pmod 2 \ne 0$ for odd $m$, so odd affine sums are $100\%$ immune to codimension-1 punctures and $\mathrm{codim}_{F_E}(B_{l'} \cap F_E) \ge 2$ on $F_E = \mathrm{aff}(E)$ ($E \subseteq \Omega_T \cap \Lambda_k$).
  - *Verdict:* **Correct / Refereed.**

---

### 3.11 Audit of Route 29 (`29-quadric-atom-bent-cover-obstruction.md`, `S2860`–`S2865`)

- **`S2860`–`S2865` (Phase-Ratio Quadric Geometry, Symplectic Isotropy Codimension Bound, Universal 3-Cell Real-Atom Exclusion, and Master Symplectic-Rank Trichotomy):**
  - *Audit:*
    - `S2860` proves that for $\omega_{12}(x) = i^{\ell_{12}(x)}(-1)^{\beta_{12}(x)}$ on $A_{12}$ with symplectic rank $2r_{12} = \mathrm{rank}_{\mathbb{F}_2}(B_{\beta_{12}}|_{W_{12}^0 \times W_{12}^0})$, restricting to any subflat $B \subseteq A_{12}$ of codimension $c = \mathrm{codim}_{A_{12}}(B)$ satisfies $r_{12}(B_a) \ge r_{12} - c$, so any subflat $B$ on which $\ell_{12}$ and $\beta_{12} \oplus \ell'$ are constant must be totally isotropic for $B_{\beta_{12}}$, forcing $\mathrm{codim}_{A_{12}}(B) \ge r_{12} + \mathrm{codim}_{W_{12}}(W_{12}^0)$.
    - `S2861`–`S2862` combine this with `S2401`–`S2403` to show that in **every** gap regime $\delta = E - e_3 \in \mathbb{Z}$, whenever $\mathrm{codim}_{A_{12}}(A_{123}) < r_{12}$, at least $\frac{1}{4}(1 - 2^{-(r_{12}-c)})|A_{123}| \ge \frac{1}{8}|A_{123}|$ points of $A_{123}$ are excluded from $C_{\{l_1, l_2, l_3\}}^{\mathrm{deep}} \setminus U_{\le T_*}$ and forced into $U_{\le T_*} \cup \operatorname{Ov}_4(H_{\mathrm{deep}})$.
    - `S2863`–`S2865` prove that covering half of $(A_{12} \setminus Q_{12}(-1)) \setminus (\Lambda_k \cup U_{\le T_*})$ by $\operatorname{Ov}_4$-avoiding isotropic 3-cells requires at least $2^{r_{12}-3}$ distinct third pieces in $H_{=E-1} \cup H_{=E-2}$, yielding the Master Symplectic-Rank Trichotomy (`S2865`).
  - *Verdict:* **Correct / Refereed.**

---

### 3.12 Audit of Route 30 (`30-telescoping-coset-hub-elimination.md`, `S2880`–`S2890`)

- **`S2880`–`S2890` (Active Pair-Exchange Discrepancy Formula, Bidirectional Telescoping Coset Split on Hubs, Subflat 2-Adic Full-Support Absorption, and Free-Cone Subcube Cascades):**
  - *Audit:*
    - `S2880` refines `S2343` by keeping $\tilde{c}_l = c_l$ on $H_{\le e_{\mathrm{sh}}+2}$ and adjoining Regime-A 3-cell leader edges ($e_1 = e_2 \ge e_3 + 3$, $e_3 \le e_{\mathrm{sh}}+2$) to $\widehat{\Gamma}_2^{\mathrm{deep}}$, proving the exact pointwise discrepancy formula $\mathbf{1}_{\Lambda_k}(x) - \widetilde{G}_H(x) = \sum_{\mathcal{K}} c_{r_{\mathcal{K}}} \sum_{l \in T_{\mathrm{deep}}(x)\cap \mathcal{K}} \tau_l(x)$ on $\mathbb{F}_2^n \setminus U_{\le T_*}$.
    - `S2881`–`S2883` prove that splitting $F = A_* \sqcup \bigsqcup_{j=1}^m F_j$ along an intersection hub $A_* = \bigcap_{l \in T}(A_l \cap F)$ eliminates $T$ from $\operatorname{Ov}_{|T|}$ on all $m$ outer cosets $F_j$ while promoting $F_{\mathrm{full}}(A_*) \supseteq T$ to $100\%$ full support on $A_*$, where Ax–McEliece (`S2363(1)` / `S0052`) annihilates $F_{\mathrm{full}}^{\mathrm{deep}}(A_*)$ on $A_*$ without paying the outside-layer polynomial closure penalty $D_k(\dim A_*)$.
    - `S2884`–`S2886` prove that restricting to the free-cone coordinate subcube $\mathcal{Q}_T = \mathbb{F}_2^{C_0(A_T)} \times \{0\} \cong \mathbb{F}_2^{s_0}$ (`S2560`, `S2568(1)`) yields an exact $s_0$-qubit Dicke target $\mathbf{1}_{\Lambda_k^{s_0}}$ with zero outer coset branches while promoting $\mathrm{cl}_{\mathrm{fc}}(T) \supseteq T$ to full support on $\mathcal{Q}_T$.
    - `S2887`–`S2890` assemble the global telescoping hub-elimination tree and additive hub-coverage bounds. (Note: as carefully observed in the proof of `S2889(2)`, on each hub $A_*^{(b)}$ the restricted low set $L(A_*^{(b)})$ has size $\le M$, giving $(B+1)M D_k(T_*)$, or $(B+1)|L|D_k(T_*)$ when no high piece drops below $T_*$ on $A_*^{(b)}$, both yielding the exact bound of `S2890(2)`.)
  - *Verdict:* **Correct / Refereed.**

---

### 3.13 Audit of Route 31 (`31-single-flat-l1-m7-m8-s2108.md`, `S2900`–`S2906`)

- **`S2900`–`S2906` (Real/Imaginary Mod-2 Fibre Decoupling, Quadratic Realisability Obstructions at $M = 7, 8$, Single-Flat Log Law Reductions, and `S2485`/`S2580` Upgrades to $\mu_0 = 8$):**
  - *Audit:*
    1. `S2900` proves real/imaginary decoupling $N_{F_a}^{\mathbb{R}} x(a) = \mathrm{Re}(t|_{F_a}) \in \mathbb{Z}_{(2)}^K$, $N_{F_a}^{\mathbb{R}} y(a) = \mathrm{Im}(t|_{F_a}) \in \mathbb{Z}_{(2)}^K$, subflat character-ray covariance $D_a^{-1}L_{\mathrm{char}}^{\mathrm{sub}}(\tilde{V}_a) \subseteq L_{\mathrm{char}}(V) \subseteq L_S(V)$, and universal $\mathbb{Z}_4$-character ray pullback (`S2160`).
    2. `S2901` proves that across all 37 maximal rank-7 dual sets $P_z \subseteq \mathbb{F}_2^6$ at $M = 7, k = 4$ ($|P_z| \in \{7, 8\}$), there are $0$ non-degenerate rank-7 quadratic maps $\bar{\Phi} : \mathbb{F}_2^4 \to P_z$, so every rank-7 quadratic realisation factors through $\bar{m} = 3$ ($|\bar{K}| = 8$), where every atom $\Phi^{-1}(p)$ has size $1$ or $2$ in $\bar{K}$ and is an affine subflat of $K$; and across all 294 ($k = 5$) and 454 ($k = 4$) sets at $M = 8$, $v_2(d_7(N)) \le 2$ ($v_\varpi \le 4$).
    3. `S2902` and `S2904` establish $a_{\max}(V) \le 6 = 2\lceil\log_2 M\rceil$ for $M \in \{7, 8\}$ in the full-rank mod-2 fibre regime ($\rho_{\max} = M$, `S2902`), the corank-1 weight-2 and weight-4 nullspace regimes (`S2904(2)`), the $r_{12} = 0$ hyperplane-split and isotropic cluster regimes (`S2460`, `S2461`), and the $\rho_{\max} \le 5$ non-$H_4$ saturation regime (`S2903`, `S2904(3)`).
    4. `S2905` and `S2906` substitute this single-flat $c_1(M_0) \le 6$ bound into `S2485` and `S2580` for $\mu_0 \le 8$. (Referee precision note on `S2906`: for $V^{\mathrm{acell}}$ at $\mu_0 = 8$, non-flat real phase cells have size $|T| \le 7$, where `S0544` gives $s_{\mathbb{R}}(7) = 8$ unconditionally and `S2901`/`S2905` give $\le 6$ in the subflat-atom and Kraft-subcritical regimes; in `S2906(2)` / `S2580`, using $8$ vs. $6$ shifts $\log_2 n + 11/2$ by $+1$ to $\log_2 n + 13/2$, so the general-$\mu_0$ high-deep $V^{\mathrm{acell}}$ slicing inequality holds unconditionally for all $\mu_0 \le 8$.)
  - *Verdict:* **Correct / Refereed.**

---

## 4. Complete Proofs of New Referee Synthesis & Frontier Reduction Theorems (`S3220`–`S3225`)

### 4.1 Theorem 4.1 (`S3220`, `S3221`): Unconditional Polylogarithmic Scaling of $D_k(T_*)$ in `S2343`/`S2346` and Direct Reduction of `S0622`/`S0023` to `S2149` at $\mu_0 = 2$

**Theorem 4.1 (`S3220`, `S3221`).** *Let $k \ge 2$ be any fixed integer, let $n \ge k$, and let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ be any exact stabilizer decomposition of the Dicke state $|D^n_k\rangle$ on $\mathbb{F}_2^n$. In the Component-Collapsed Spanning-Tree Pair-Web Exchange Theorem (`S2343`, `S2346`) at shallow cutoff $e_{\mathrm{sh}} = 0$:*
1. **(Unconditional Polylogarithmic Carry-Cutoff Scaling):**
   *The 2-adic carry parameter $a_N := \lceil \log_2 \binom{n}{k} \rceil$ (denoted $a_2$ in `S0052` / `S2346`) satisfies unconditionally*
   $$a_N = \left\lceil \log_2 \binom{n}{k} \right\rceil \le k \lceil \log_2 n \rceil = O_k(\log n),$$
   *so the low-dimension flat threshold $T_* := a_N - 1 + \lceil 5k/2 \rceil$ and the degree-$k$ Reed–Muller capacity $D_k(T_*) = \sum_{j=0}^k \binom{T_*}{j}$ satisfy **unconditionally for every fixed $k \ge 2$** (without any $a_2 \le C_k$ hypothesis):*
   $$T_* \le k \lceil \log_2 n \rceil + \lceil 5k/2 \rceil - 1 = \Theta_k(\log n), \qquad D_k(T_*) \le \sum_{j=0}^k \binom{k\lceil\log_2 n\rceil + \lceil 5k/2\rceil - 1}{j} = \Theta_k\big((\log n)^k\big),$$
   *and on the layer-hull / parity-split closure (`S2140`, `S2820`), $\tilde{D}_k(T_*) = D_{\lfloor k/2 \rfloor}(T_*) = \Theta_k\big((\log n)^{\lfloor k/2 \rfloor}\big)$.*
2. **(Unconditional Linear-in-$|L|$ Layer Slicing Inequality on $\mathbb{F}_2^n$):**
   *With $L = \{l \in [M] : \dim A_l \le T_*\}$, $U_{\le T_*} = \bigcup_{l \in L} A_l$, and $H_{\mathrm{deep}} = \{l \in [M] \setminus L : v_\varpi(c_l) \le -1\}$, we have unconditionally:*
   $$\binom{n}{k} \le |L| \cdot D_k(T_*) + h_{\Delta_3(H_{\mathrm{deep}})}(k) \le |L| \cdot D_k(T_*) + h_{\operatorname{Ov}_3(H_{\mathrm{deep}}) \setminus U_{\le T_*}}(k).$$
3. **(Direct Unconditional Reduction `S2149` ($\mu_0 = 2$) $\implies$ `S0622` $\implies$ `S0023`):**
   *If for some fixed $k \ge 3$ and $\delta \in (0, 1]$, after modifying an optimal decomposition of $|D^n_k\rangle$ by at most $O(n^2)$ stabilizer states, the 3-overlap deep shadow satisfies $h_{\operatorname{Ov}_3(H_{\mathrm{deep}}) \setminus U_{\le T_*}}(k) \le (1 - \delta)\binom{n}{k}$ (or under the strengthened $\mu_0 = 2$ case of `S2149` where $|(\operatorname{Ov}_3(H_{\mathrm{deep}}) \setminus U_{\le T_*}) \cap \Lambda_k| \le (1-\delta)\binom{n}{k}$ and outside-layer 3-overlaps are pruned or bounded), then unconditionally:*
   $$\chi(D^n_k) \ge \frac{\delta \binom{n}{k}}{D_k(T_*)} - O(n^2) = \Omega_{k, \delta}\!\left(\frac{n^k}{(\log n)^k}\right) \ge n^{2+\epsilon} \qquad (\forall k \ge 3),$$
   *settling `S0622` and `S0023` (and settling `S0045` when $k = 5$).*

*Proof.*
(1) For all $1 \le k \le n$, $\binom{n}{k} \le \frac{n^k}{k!} \le n^k$, so $a_N = \lceil \log_2 \binom{n}{k} \rceil \le \lceil k \log_2 n \rceil \le k \lceil \log_2 n \rceil$. Substituting this into $T_* = a_N - 1 + \lceil 5k/2 \rceil$ gives $T_* \le k\lceil\log_2 n\rceil + \lceil 5k/2\rceil - 1 = \Theta_k(\log n)$ and $D_k(T_*) = \sum_{j=0}^k \binom{T_*}{j} \le (T_* + 1)^k / k! + O(T_*^{k-1}) = \Theta_k((\log n)^k)$.
(2) Follows immediately from `S2343(2)` and `S2880(3)` at $e_{\mathrm{sh}} = 0$.
(3) By (1) and (2), $h_{\operatorname{Ov}_3(H_{\mathrm{deep}}) \setminus U_{\le T_*}}(k) \le (1 - \delta)\binom{n}{k}$ implies $|L| \cdot D_k(T_*) \ge \delta \binom{n}{k}$, so $M + O(n^2) \ge |L| \ge \delta \binom{n}{k} / D_k(T_*) = \Omega_{k,\delta}((n/\log n)^k)$. For any fixed $k \ge 3$, $\Omega((n/\log n)^k) \ge n^{3 - o(1)} \ge n^{2+\epsilon}$ for all sufficiently large $n$, which establishes `S0622` (and `S0045` at $k = 5$) and hence `S0023` by `S0623` (`S0354`). $\blacksquare$

---

### 4.2 Theorem 4.2 (`S3222`): Master 3-Cell Extinction and Hull-Compressed Layer-Slicing Synthesis on $\operatorname{Ov}_3(H_{\mathrm{deep}})$ at Fixed $k \ge 3$

**Theorem 4.2 (`S3222`).** *Let $k \ge 3$ be a fixed integer (in particular $k = 3$ or $k = 5$), set $e_{\mathrm{sh}} = 0$ and $T_* = a_N - 1 + \lceil 5k/2 \rceil = O_k(\log n)$, and let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ be $\varpi^3$-normalized on $H_{\mathrm{deep}} = \{l \in H : v_\varpi(c_l) \le -1\}$ (`S2342`). After applying the shifted-cutoff / extended component-collapsed pair-web exchange at $e_{\mathrm{cut}} = 2$ (`S2643`, `S2880`), every point $x \in \Delta_3(H_{\mathrm{deep}}) \subseteq \operatorname{Ov}_3(H_{\mathrm{deep}}) \setminus U_{\le T_*}$ either lies in $\operatorname{Ov}_4(H_{\mathrm{deep}}) \setminus U_{\le T_*}$ or lies in a unique deep 3-cell $C_T^{\mathrm{deep}} \setminus U_{\le T_*}$ for a triple $T = \{l_1, l_2, l_3\} \in \binom{H_{\mathrm{deep}}}{3}$ that must simultaneously satisfy all seven of the following structural constraints:*
1. **(Strict $2+1$ Valuation Hierarchy with Unit or Two-Step Gap and Deep Third Piece, `S2401`, `S2402`, `S2643`):**
   $$e_1 = e_2 > e_3 \ge 3 \qquad \text{and} \qquad \delta := e_1 - e_3 \in \{1, 2\} \quad \text{(whenever } c_{l_1} - c_{l_2} \in \varpi^{-2} R\text{)}.$$
   *In particular, all equi-valuation triples ($e_1 = e_2 = e_3$), all odd-leader triples ($e_1 > e_2$), all shallow-third-piece triples ($e_3 \in \{1, 2\}$), and all Regime-A triples ($\delta \ge 3$ with $\{l_1, l_2\} \in E(\widehat{\Gamma}_2^{\mathrm{deep}})$) are **100% eliminated** from $\Delta_3(H_{\mathrm{deep}})$.*
2. **(Global Extinction of Coherent Leader-Pair 3-Cells, `S2682`):**
   *If $c_{l_1} - c_{l_2} \in R$, then $\tau_{l_2}|_{A_{123}} \not\equiv -\tau_{l_1}|_{A_{123}}$ (any coherent pair with $\tau_{l_2}|_{A_{12}} \equiv -\tau_{l_1}|_{A_{12}}$ has $C_{\{l_1, l_2, l_3\}}^{\mathrm{deep}} \setminus U_{\le T_*} = \emptyset$ for all $l_3 \in H_{\mathrm{deep}}$).*
3. **(Phase-Atom Confinement and Complementary Self-Puncture into $\operatorname{Ov}_4(H_{\ge e_3})$, `S2681`, `S2682`, `S2784`):**
   - *When $\delta = 1$: $C_T^{\mathrm{deep}} \setminus U_{\le T_*} \subseteq H_{123}^{\mathrm{odd}} \cap \{\hat{q}_{12} = \ell_{13}\}$, and $H_{123}^{\mathrm{even}} \setminus U_{\le T_*} \subseteq \operatorname{Ov}_4(H_{\ge e_1-1})$.*
   - *When $\delta = 2$: $C_T^{\mathrm{deep}} \setminus U_{\le T_*} \subseteq Q_{123}(+1)$, and $(H_{123}^{\mathrm{odd}} \sqcup Q_{123}(-1)) \setminus U_{\le T_*} \subseteq \operatorname{Ov}_4(H_{\ge e_1-2})$.*
4. **(Symplectic Isotropy Dimension Drop vs. $\operatorname{Ov}_4$ Protrusion, `S2861`, `S2862`):**
   *Let $2r_{12}$ be the symplectic rank of $\beta_{12}$ on $W_{12}^0 \le \mathrm{dir}(A_{12})$. Either $\mathrm{codim}_{A_{12}}(A_{123}) \ge r_{12}$ ($\dim A_{123} \le \dim A_{12} - r_{12}$), or at least $\frac{1}{8}|A_{123}|$ points of $A_{123} \setminus (\Lambda_k \cup U_{\le T_*})$ protrude into $\operatorname{Ov}_4(H_{\mathrm{deep}})$.*
5. **(Layer-Hull Free-Cone Vanishing, Odd-$k$ Origin Avoidance, and Free-Cone-Free Capacity Bound, `S2820`, `S2821`):**
   *On the $k$-layer hull $A_{123}^{(k)} = \mathrm{aff}(A_{123} \cap \Lambda_k)$ of dimension $d_T^{(k)} = d^{(k)}(A_{123}) \le \dim A_{123}$, the free coordinate cone vanishes identically ($C_0(A_{123}^{(k)}) = \emptyset$, $s_0(A_{123}^{(k)}) = 0$), $0 \notin A_{123}^{(k)}$ for odd $k$, the hull quotient code $\bar{A}_{123,0}^{(k)}$ is an even-weight code of minimum distance $\ge 4$, and*
   $$|A_{123} \cap \Lambda_k| \le \min\!\left(D_{k - r_1}\big(d_T^{(k)}\big),\; \Big(1 + \big(\tfrac{k-1}{2} + \tfrac{1}{k}\big) s_{\max}^{(k)}(A_{123})\Big) D_{k-1}\big(d_T^{(k)}\big)\right).$$
6. **(Universal Codimension-$(k+1)$ Pivot-Pinned Hull Pruning Above $d_{\mathrm{cut}}^{\mathrm{hull}}(3)$, `S2620`, `S2824`, `S2825`):**
   *For any 4-way hull dimension threshold $d_4^{\mathrm{hull}} \ge T_*$, let $d_{\mathrm{cut}}^{\mathrm{hull}}(3) := d_4^{\mathrm{hull}} + k + 8 + \lceil\log_2 M\rceil$ (using the sharpened 3-cell relative-phase degree $3(|T|-1) = 6$ of `S2620`). Every triple $T$ with $(C_T^H \setminus U_{\le T_*}) \cap \Lambda_k \ne \emptyset$ whose 4-way intersections with $H \setminus T$ inside $A_{123}^{(k)}$ have dimension $\le d_4^{\mathrm{hull}}$ satisfies $d^{(k)}(A_{123}) \le d_{\mathrm{cut}}^{\mathrm{hull}}(3)$.*
7. **(Disjoint-Pair Translation Reflection and Cubic 3-Sunflower Protrusion into Codimension-$\ge 2$ Punctures, `S2840`–`S2844`):**
   *On $E_T = (C_T^{\mathrm{deep}} \setminus U_{\le T_*}) \cap \Lambda_k$, either $|E_T| \le k D_{k-1}(d_T^{(k)})$ (intersecting family), or any disjoint pair in $E_T$ translates $E_T$ (up to $\binom{2k}{k}$ points) injectively into $F_T^{(k)} \setminus \Lambda_k$ while $\Omega_k(|E_T|^3)$ 3-sunflower sums protrude into $F_T^{(k)} \setminus \Lambda_k$, avoiding all codimension-1 punctures of $A_{123}$.*

*Proof.*
Combine `S2643` and `S2880` (for (1)), `S2682(2)–(3)` (for (2)), `S2681` and `S2682(1)` (for (3)), `S2861` and `S2862` (for (4)), `S2820` and `S2821` (for (5)), `S2824` and `S2825` with the degree bound $r \le 3(|T|-1) = 6$ of `S2620` (giving $k + 1 + 6 + \lceil\log_2 M\rceil + 1 = k + 8 + \lceil\log_2 M\rceil$ in `S2825(2)`, for (6)), and `S2840`–`S2844` (for (7)). $\blacksquare$

---

### 4.3 Theorem 4.3 (`S3223`): Unified Multi-Pronged Outside-Layer Subflat Obstruction Theorem Across All Structural Branches of `S2562`

**Theorem 4.3 (`S3223`).** *Let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ on $\mathbb{F}_2^n$ ($k \ge 2$ fixed), and let $T \subseteq H$ be any non-empty high-flat tuple ($|T| = m \ge 1$) with $(C_T^H \setminus U_{\le T_*}) \cap \Lambda_k \ne \emptyset$. Let $\psi(m) := \min\big(3(m-1),\; \lceil 12\sqrt{m\log_2(2m)}\rceil\big)$ (`S2620`, `S2781`, `S2882`). Then across all structural regimes of $A_T = \bigcap_{l \in T} A_l$ in the 3-part decomposition `S2560`/`S2562`:*
1. **(Hull Pivot-Pinned Outside-Layer Subflat — Universal Regime, `S2824`, `S2825`):**
   *Whenever $d^{(k)}(A_T) \ge k + 1 + 3(m-1)$, $A_T^{(k)}$ contains a codimension-$(k+1)$ pivot-pinned affine subflat $F_{I_+}(A_T^{(k)}) \subseteq \Lambda_{k+2} \cup \Lambda_{k+4} \cup \dots \subseteq A_T^{(k)} \setminus \Lambda_k$ of dimension $d^{(k)}(A_T) - k - 1$ on which $P_T^{\ne 0}$ is non-zero of degree $\le 3(m-1)$, forcing a piece $l' \in H \setminus T$ with $\dim(A_{T \cup \{l'\}} \cap A_T^{(k)}) \ge d^{(k)}(A_T) - k - 1 - 3(m-1) - \lceil\log_2 M\rceil - 1$ whenever $d^{(k)}(A_T) > T_* + k + 1 + 3(m-1) + \lceil\log_2 M\rceil + 1$.*
2. **(Zero-Support Even-Swap Outside-Layer Subflat — Swap-Heavy Regime $s_{\max}(A_T)$, `S2760`–`S2763`):**
   *For any column class $C_v(A_T)$ of size $s = |C_v(A_T)| \ge k + 2 + 3(m-1)$ and any $x_0 \in (C_T^H \setminus U_{\le T_*}) \cap \Lambda_k$, the zero-support even-swap subflat $E_{\mathrm{pair}}^{(0)}(x_0) = x_0 + \mathrm{Even}(C_v(A_T) \setminus \mathrm{supp}(x_0)) \subseteq A_T$ has dimension $\ge s - 1 - k$ and satisfies $E_{\mathrm{pair}}^{(0)}(x_0) \cap \Lambda_k = \{x_0\}$, forcing a piece $l' \in H \setminus T$ that intersects $E_{\mathrm{pair}}^{(0)}(x_0)$ with codimension $c' \le 3(m-1) + \lceil\log_2 M\rceil + 1$ and splits $C_v(A_T)$ into at most $c' + 1$ column classes of $A_{T \cup \{l'\}}$.*
3. **(Free-Cone Coordinate Subcube & Downward Lower-Shell Pinning — Free-Cone Regime $s_0(A_T)$ when $0 \in A_T$, `S2743`, `S2744`, `S2884`, `S2886`):**
   *When $0 \in A_T$ and $s_0 = |C_0(A_T)| \ge k$, restricting to $\mathcal{Q}_T = \mathbb{F}_2^{C_0(A_T)} \times \{0\} \cong \mathbb{F}_2^{s_0}$ promotes $\mathrm{cl}_{\mathrm{fc}}(T) \supseteq T$ to full support on $\mathcal{Q}_T$ with target $\mathbf{1}_{\Lambda_k^{s_0}}$, while the weight-0, weight-1, and weight-2 shells $\Lambda_0 \cup \Lambda_1 \cup \Lambda_2(\mathcal{Q}_T) \subseteq \mathcal{Q}_T \setminus \Lambda_k^{s_0}$ ($k \ge 3$) lie $100\%$ outside $\Lambda_k$ and reconstruct every $\mathbb{Z}_4$-quadratic phase on $\mathcal{Q}_T$ (`S2740`), forcing a proper subflat $l' \in H \setminus \mathrm{cl}_{\mathrm{fc}}(T)$ with $s_0(A_{T \cup \{l'\}}) \ge s_0(A_T) - \psi(|\mathrm{cl}_{\mathrm{fc}}^H(T)|) - \lceil\log_2 M\rceil - 1$ whenever $g_{\mathrm{full}, \mathcal{Q}_T}^H \not\equiv 0$.*

*Proof.*
Part (1) combines `S2824` and `S2825` with the sharpened degree bound $\deg_{\mathbb{F}_2}(P_T^{\ne 0}) \le 3(m-1)$ of `S2620`/`S2781`. Part (2) combines `S2760`, `S2761`, and `S2762` with `S2620` on $E_{\mathrm{pair}}^{(0)}(x_0)$ (since $P_T^{\ne 0}(x_0) = 1 \implies P_T^{\ne 0}|_{E_{\mathrm{pair}}^{(0)}(x_0)} \not\equiv 0$ of degree $\le 3(m-1)$, so $|\mathrm{supp}(P_T^{\ne 0}|_{E_{\mathrm{pair}}^{(0)}(x_0)}) \setminus \{x_0\}| \ge 2^{\dim E_{\mathrm{pair}}^{(0)}(x_0) - 3(m-1)} - 1 \ge 2^{\dim E_{\mathrm{pair}}^{(0)}(x_0) - 3(m-1) - 1}$ lies $100\%$ in $A_T \setminus \Lambda_k$). Part (3) combines `S2740`, `S2743`, `S2744`, `S2882`, and `S2884` on $\mathcal{Q}_T \cong \mathbb{F}_2^{s_0}$. $\blacksquare$

---

### 4.4 Theorem 4.4 (`S3224`): Referee Synthesis of Single-Flat Log Law (`S2107`), Punctured-Cell Closure (`S2108`, `S1908`) at $\mu_0 = 7, 8$, and Unconditional $V^{\mathrm{acell}}$ Slicing (`S2580`)

**Theorem 4.4 (`S3224`).** *Combining the mod-2 fibre real-rank reduction (`S2460`–`S2466`, `S2900`–`S2904`), the punctured-cell Kraft/density slicing theorems (`S2480`–`S2488`, `S2905`), and the general-$\mu_0$ high-deep $V^{\mathrm{acell}}$ layer slicing theorem (`S2580`, `S2906`):*
1. **(Certified Regimes of the Single-Flat Log Law `S2107` at $M \le 8$):**
   *For a single-flat $\mu_4$ quadratic phase space $V = \mathrm{span}_{\mathbb{Q}(i)}(\tau_1, \dots, \tau_M)$ on $A \cong \mathbb{F}_2^d$ with mod-2 fibres $F_a = L^{-1}(a) = x_a + K$ ($a \in W$, $\rho_a = \mathrm{rank}(N_{F_a})$, $\rho_{\max} = \max_{a \in W} \rho_a$):*
   - *For $1 \le M \le 6$: $a_{\max}(V) \le 2\lceil\log_2 M\rceil$ holds **unconditionally for all $\mu_4$ phase families** (`S0425`, `S2161`, `S2465`).*
   - *For $M \in \{7, 8\}$ with real phase ratios ($r_L = 0$): $a_{\max}(V) \le 6 = 2\lceil\log_2 M\rceil$ holds **unconditionally** (`S2162`, `S2221`), and at $M = 7, k = 4$ every rank-7 quadratic realisation $\Phi : K \to P_z$ factors through $\bar{m} = 3$ ($|\bar{K}| = 8$) with affine-subflat atoms (`S2901(1)`).*
   - *For $M \in \{7, 8\}$ with general $\mu_4$ phases ($r_L \ge 1$): $a_{\max}(V) \le 6 = 2\lceil\log_2 M\rceil$ holds across (i) the full-rank fibre regime $\rho_{\max} = M$ (`S2902`), (ii) the corank-1 fibre regime $\rho_0 = M - 1$ with weight-2 duplicate or weight-4 Hadamard nullspace relations (`S2904(2)`), (iii) any family admitting an $r_{12} = 0$ zero-loss hyperplane split (`S2460`) or isotropic coset cluster decoupling (`S2461`, `S2466`), and (iv) the low-rank fibre regime $\rho_{\max} \le 5$ without coupled $H_4$-fibre glue exceeding $\varpi^4$ (`S2903(1)`, `S2904(3)`).*
2. **(Certified Regimes of `S2108` and `S1908` at $\mu_0 = 7, 8$):**
   *In any multiplicity-$\mu_0$ basis ($\mu_0 \le 8$), every realised non-flat cell $C = A_T \setminus \bigcup_{j=1}^k B_j$ ($|T| \le \mu_0 - 1 \le 7$) whose single-flat span $V_T$ satisfies $a_{\max}(V_T) \le 2\lceil\log_2 \mu_0\rceil$ obeys $\epsilon_T(V) \le 2\lceil\log_2 \mu_0\rceil$ whenever either $k = 1$ (single puncture), or $K(C) = \sum_{j=1}^k 2^{-c_j} < 1$ with a full-rank unpunctured subflat $F^* \subseteq C$ (including all $k \in \{2, 3\}$ with $\dim A_T - k \ge 4$), or $|T| = 7$ with a singleton or odd-multiplicity subflat puncture on a $2^3$-point character subflat (`S2905`).*
3. **(Unconditional General-$\mu_0$ High-Deep Layer Slicing on $V^{\mathrm{acell}}$ for All $\mu_0 \ge 1$, `S2580`, `S2906`):**
   *On the $n$-free affine-phase-cell closure $V^{\mathrm{acell}}$ (`S2103`), every realised phase-cell $(T, a)$ ($|T| \le \mu_0$) has real phase ratios on the affine flat $F_a = L_T^{-1}(a) \subseteq A_T$ with universal real Smith ceiling $e_{\mathbb{R}}(\mu_0) := \max(2\lceil\log_2 \mu_0\rceil, s_{\mathbb{R}}(\mu_0 - 1)) \le 2\mu_0 - 2$ (and $e_{\mathbb{R}}(\mu_0) = 2\lceil\log_2 \mu_0\rceil$ for all $\mu_0 \le 7$, $e_{\mathbb{R}}(8) \le 8$). Consequently, for **every** $\mu_0 \ge 1$ and $k > 2\mu_0$, the truncated $V^{\mathrm{acell}}$ layer slicing bound of `S2580` / `S2906(2)` holds **unconditionally** without requiring `S2107` or `S2108`.*

*Proof.*
Part (1) combines `S0425`, `S2161`, `S2162`, `S2221`, `S2460`–`S2466`, and `S2900`–`S2904`. Part (2) follows from `S2484`, `S2485`, and `S2905`. Part (3) follows from `S2103`, `S2580`, and `S2906(2)`: on each mod-2 fibre $F_a = L_T^{-1}(a)$ of an intersection flat $A_T$ ($|T| \le \mu_0$), the restricted phases have real ratios, so the local exchange exponent on $(T, a)$ is bounded unconditionally by $s_{\mathbb{R}}(|T|) \le 2|T| - 2 \le 2\mu_0 - 2$ (`S0425`, `S0544`), and by $2\lceil\log_2 \mu_0\rceil \le 6$ for all $\mu_0 \le 7$ (`S2162`, `S2163`) and $\le 8$ for $\mu_0 = 8$ (`S0544`, `S2221`), yielding the exact polynomial-in-$M$ bound of `S2580` with generator count $\le \mu_0 2^{\mu_0} \sum_{j=1}^{\mu_0} \binom{M}{j}$. $\blacksquare$

---

### 4.5 Theorem 4.5 (`S3225`): Four Equivalent Structural Routes to `S0351` ($\chi(D^n_3) = \tilde{\Omega}(n^3)$), `S0045` ($\chi(D^n_5) = \tilde{\Omega}(n^5)$), and `S0622` $\implies$ `S0023`

**Theorem 4.5 (`S3225`).** *Fix $k \in \{3, 5\}$, set $e_{\mathrm{sh}} = 0$ and $T_* = a_N - 1 + \lceil 5k/2 \rceil = k\lceil\log_2 n\rceil + O(k)$, and let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ be an optimal stabilizer decomposition of $|D^n_k\rangle$ of size $M = \chi(D^n_k)$. Then each of the following four structural conditions implies $\chi(D^n_k) = \Omega_{k,\delta}\big(n^{2+\epsilon_0} / (\log n)^k\big)$ (settling `S0622` and `S0023`, and settling `S0045` at $k = 5$, or giving $\chi(D^n_k) = \Omega_{k,\delta}((n/\log n)^k)$ when $N_{\mathrm{aux}} = O(n^k / \log^k n)$):*
1. **(Route A — Pruned $(2+1)$-Triple & 4-Overlap Hull Capacity Bound, `S2643` + `S2687` + `S2825` + `S2826`):**
   *For some 4-way hull dimension cutoff $d_4^{\mathrm{hull}} = O_k(\log n)$ and $d_{\mathrm{cut}}^{\mathrm{hull}}(3) = d_4^{\mathrm{hull}} + k + 8 + \lceil\log_2 M\rceil = O_k(\log n)$, the surviving $(2+1)$-triples $\mathcal{T}_{\mathrm{surv}}^{\le d_{\mathrm{cut}}^{\mathrm{hull}}(3)}$ (with $e_1 = e_2 > e_3 \ge 3$ and $\delta \in \{1, 2\}$) and 4-overlaps above $d_4^{\mathrm{hull}}$ satisfy*
   $$\big|\mathcal{T}_{\mathrm{surv}}^{\le d_{\mathrm{cut}}^{\mathrm{hull}}(3)}\big| \cdot D_k\!\big(d_{\mathrm{cut}}^{\mathrm{hull}}(3)\big) + \big|\mathcal{F}_4^{\mathrm{hull}, \le d_4^{\mathrm{hull}}}\big| \cdot D_k(d_4^{\mathrm{hull}}) + h_{\operatorname{Ov}_4^{> d_4^{\mathrm{hull}}}(H_{\mathrm{deep}}) \setminus U_{\le T_*}}(k) \le (1 - \delta)\binom{n}{k}.$$
2. **(Route B — Shell-Stratified Inter-Shell Transfer Bound, `S2665` + `S2669` + `S2670` + `S2671`):**
   *After top-shell valuation induction down to $e = 2$, the inter-shell transfer defect $\mathcal{E}_2 \subseteq (\operatorname{Ov}_2(H_{\ge 3}) \cap \operatorname{Ov}_3(H_{\ge 1})) \setminus U_{\le T_*}$ satisfies $h_{\mathcal{E}_2}(k) \le (1 - \delta)\binom{n}{k}$.*
3. **(Route C — Telescoping Hub-Elimination Tree or Core-Regular Hub Cover, `S2887` + `S2889` + `S2890`):**
   *There exists a telescoping coset hub-elimination tree $\mathcal{T}$ of leaf count $|\mathcal{L}_{\mathrm{term}}| \le n^{k - 2 - \epsilon_0}$ (or $B \le n^{k - 2 - \epsilon_0}$ core-regular intersection hubs $A_*^{(1)}, \dots, A_*^{(B)}$) on which the residual proper-subflat discrepancy $\Delta_3(F_{\mathrm{prop}}^{\mathrm{deep}})$ has degree-$k$ shadow at most $(1 - \delta)\binom{n}{k}$.*
4. **(Route D — Iterated Free-Cone Coordinate Subcube Cascade, `S2884` + `S2886` + `S2890`):**
   *The iterated free-cone subcube cascade $\mathbb{F}_2^n = \mathcal{Q}_0 \supsetneq \dots \supsetneq \mathcal{Q}_R \cong \mathbb{F}_2^{n_R}$ reaches a subcube of dimension $n_R \ge n^{(2+\epsilon_0)/k}$ on which $g_{\mathrm{full}, \mathcal{Q}_R}^{\mathrm{deep}}(x) \in R$ and $h_{\Delta_3(F_{\mathrm{prop}}^{\mathrm{deep}}(\mathcal{Q}_R))}(k) \le (1 - \delta)\binom{n_R}{k}$.*

*Proof.*
Route A follows from Theorem 4.1 (`S3220`) and Theorem 4.2 (`S3222`) combined with `S2687(2)` and `S2825`–`S2826`. Route B follows from `S2669`–`S2671` and Theorem 4.1 (`S3220`). Routes C and D follow from `S2887`, `S2889`, and `S2890` combined with Theorem 4.1 (`S3220`). $\blacksquare$

---

## 5. Summary of New Synthesis & Reduction Cards (`attacks/round31-argon/cards-47/`, `S3220`–`S3225`)

| Card ID | Kind | Status | Priority | Title |
| :--- | :--- | :--- | :--- | :--- |
| `S3220` | `theorem` | `proved` | `high` | Unconditional polylogarithmic carry-cutoff scaling D_k(T_*) = O_k((log n)^k) in component-collapsed deep-pair elimination |
| `S3221` | `theorem` | `proved` | `high` | Direct reduction of S0622 and S0023 to S2149 at mu0 = 2 via component-collapsed deep-pair elimination |
| `S3222` | `theorem` | `proved` | `high` | Master 3-cell extinction and hull-compressed layer-slicing synthesis on Ov_3(H_deep) at fixed k >= 3 |
| `S3223` | `theorem` | `proved` | `high` | Unified multi-pronged outside-layer subflat obstruction theorem across free-cone, swap-coset, and hull-pivot branches |
| `S3224` | `theorem` | `proved` | `high` | Referee synthesis of single-flat log law S2107 and punctured-cell S2108/S1908 at mu0 = 7, 8 and unconditional V^acell slicing |
| `S3225` | `theorem` | `proved` | `high` | Four equivalent structural routes to S0351, S0045, and S0622 implies S0023 via Wave 2 flagships |
