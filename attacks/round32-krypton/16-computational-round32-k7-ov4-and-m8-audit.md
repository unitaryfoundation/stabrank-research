# Round 32 (Branch `krypton`) — Agent 16: Capped Computational Verification of Ambient 4-Cell Zero-Crosstalk, Three-Regime Coordinate Pinning, Anchor Nullvectors, 4-Term Unit-Pivot Shifts, Corank-1 $\Delta_v$ Annihilation at $M = 7, 8$, and Diagonal-Clifford Walsh Dicke Transforms

**Author:** Agent 16 (Round 32, branch `krypton`)  
**Date:** 2026-10-26  
**Assigned ID Block:** `S3560`–`S3579` (used: `S3560`–`S3567` in `attacks/round32-krypton/cards-16/`)  
**Script:** `scripts/round32_krypton_audit.py`  
**Execution Command:** `uv run --with numpy python -u scripts/run_capped.py --gib 4 --floor 6 scripts/round32_krypton_audit.py`  
**Runtime & Memory:** `3.21s` wall-clock time, `0.04 GiB` peak RSS (largest allocated array `< 1.5 MiB`, strictly below the `200 MiB` hard per-array cap).

---

## 0. Executive Summary

This report provides self-contained mathematical proofs and exhaustive/randomized memory-capped numerical verifications for the four Round 32 (`krypton`) computational audit tasks across Thrusts A and C:

1. **Experiment 1 (Agent 01 — Ambient Relative-Phase Subflat Zero-Crosstalk Identity $A_{T,a} \setminus (U_{\le T_*} \cup \mathrm{Ov}_{m+1}) = \Omega_{T,a}^\circ$ for $m = 3, 4$, `S3560`–`S3561`, extending `S3000`, `S2940`–`S2942`):**
   - **Mathematical Result (`S3560`):** For every $m \ge 2$ (specifically $m \in \{3, 4\}$), every $T \in \binom{H_{\mathrm{deep}}}{m}$, and every relative parity vector $a \in W_T = \mathbb{F}_2^T / \mathbb{F}_2\mathbf{1}_T \cong \mathbb{F}_2^{m-1}$, the ambient relative-phase subflat
     $$A_{T,a} := \bigl\{x \in A_T : \lambda_l(x) - \lambda_{l'}(x) \equiv a_l - a_{l'} \pmod 2 \ \forall l, l' \in T\bigr\} \subseteq A_T$$
     satisfies the exact pointwise set and indicator identity outside $U_{\le T_*} \cup \mathrm{Ov}_{m+1}(H_{\mathrm{deep}})$:
     $$A_{T,a} \setminus \bigl(U_{\le T_*} \cup \mathrm{Ov}_{m+1}(H_{\mathrm{deep}})\bigr) = C_{T,a}^{\mathrm{deep}} \setminus U_{\le T_*} = \Omega_{T,a}^\circ,$$
     has zero downward leakage $A_{T,a} \cap (\mathbb{F}_2^n \setminus \mathrm{Ov}_m(H_{\mathrm{deep}})) = \emptyset$, and has strict horizontal zero crosstalk
     $$\bigl(A_{T,a} \cap A_{T',a'}\bigr) \setminus \mathrm{Ov}_{m+1}(H_{\mathrm{deep}}) = \emptyset \qquad \forall (T,a) \ne (T',a') \text{ with } |T| = |T'| = m.$$
     Crucially, supporting the $m$-cell replacement correction $\tilde{h}_{T,a}^{\mathrm{amb}}(x) = \sum_{l \in T} (f_{l,T,a} - \widehat{c}_{l,T,a})\tau_l(x)\mathbf{1}_{A_{T,a}}(x)$ on the **ambient subflat** $A_{T,a}$ whenever $\dim A_{T,a} > T_*$ unconditionally eliminates every high-ambient-dimension $m$-cell fibre at zero closure cost — **even when heavy puncturing by $\mathrm{Ov}_{m+1}(H_{\mathrm{deep}})$ drops the affine hull dimension to $\dim F_*(T,a) \le T_* < \dim A_{T,a}$** (closing the low-hull/high-flat puncture gap of `S2941`–`S2942`).
   - **Computational Verification (`S3561`):** Audited **$14,657$ ambient 3-cell subflats** ($14,651$ heavily punctured with $\dim F_*(T,a) < \dim A_{T,a}$, $1,476$ low-hull/high-flat gap fibres with $\dim F_*(T,a) \le T_* < \dim A_{T,a}$) and **$554,513$ distinct 3-cell pairs**, plus **$15,232$ ambient 4-cell subflats** ($14,852$ heavily punctured with $\dim F_*(T,a) < \dim A_{T,a}$, $549$ low-hull/high-flat gap fibres) and **$652,277$ distinct 4-cell pairs** across $n \in \{7, 8, 9, 10\}$ and $k \in \{3, 5, 7\}$, finding **$0$ identity, leakage, or crosstalk violations ($0.00\%$)**.

2. **Experiment 2 (Agents 03 & 07 — Intersection-Level Three-Regime Shared Coordinate Pinning at $m_{\mathrm{nf}}(y; A_T) = 1$ & Anchor-Difference Nullvector Law in $\varpi^{-1} R$, `S3562`–`S3563`, extending `S3182`, `S2981`, `S3164`):**
   - **Mathematical Result (`S3562`):**
     1. *(Intersection-Level Three-Regime Law and Shared Single Non-Free Coordinate at $m_{\mathrm{nf}}(y; A_T) = 1$):* For any intersection flat $A_T = \bigcap_{l \in T} A_l$ ($m = |T| \ge 2$), the free-coordinate set satisfies $C_0(A_T) = \bigcap_{l \in T} C_0(A_l)$, so for every $y \in A_T \cap \Lambda_k$, $\operatorname{supp}(y) \setminus C_0(A_T) = \bigcup_{l \in T} (\operatorname{supp}(y) \setminus C_0(A_l))$. In particular, whenever $m_{\mathrm{nf}}(y; A_T) = |\operatorname{supp}(y) \setminus C_0(A_T)| = 1$, there is a **unique shared non-free coordinate** $i_* \in \operatorname{supp}(y)$ such that $\operatorname{supp}(y) \setminus C_0(A_T) = \{i_*\}$, $\operatorname{supp}(y) \setminus \{i_*\} \subseteq C_0(A_l)$ for **all** $l \in T$, and every $l \in T$ with $m_{\mathrm{nf}}(y; A_l) > 0$ shares the **exact same** non-free coordinate $\operatorname{supp}(y) \setminus C_0(A_l) = \{i_*\}$.
     2. *(In-Layer Anchor-Difference Nullvector Collapse into $\varpi^{-1} R$):* On any realized parity sub-hull $F_*(T,a) = \operatorname{aff}_{\mathbb{F}_2}(\Omega_{T,a}^\circ)$ anchored at $x_0 \in \Omega_{T,a}^\circ \subseteq \Lambda_k$, combining the Universal In-Layer Anchor Difference Formula `S2981(1)` with the exact in-layer agreement $g_T^H(x) = \mathbf{1}_{\Lambda_k}(x) = 1$ on $\Omega_{T,a}^\circ$ (`S2621(1)`) yields at every $x \in \Omega_{T,a}^\circ$:
        $$\sum_{j=2}^m \hat{q}_{1j}(x)\, c_{l_j} \zeta_{1j}^* = \frac{1}{2}\Bigl(\overline{\tau_{l_1}(x_0)} - \overline{\tau_{l_1}(x)}\Bigr) \in \Bigl\{0,\ \pm 1,\ \pm i,\ \frac{\pm 1 \pm i}{2}\Bigr\} \subseteq \varpi^{-1} R,$$
        annihilating all negative powers $\varpi^{-e}$ for $e \ge 2$ on $\Omega_{T,a}^\circ$ regardless of the depth of $c_{l_j}$.
   - **Computational Verification (`S3563`):** Audited **$1,620$ intersection cells** $A_T$ ($m \in \{2, 3, 4\}$) containing **$22,612$ Dicke layer points** ($8,922$ points with $m_{\mathrm{nf}}(y; A_T) = 1$) across $n \in \{7, 8, 9, 10\}$ and $k \in \{3, 5, 7\}$, and **$720$ realized parity hulls** $F_*(T,a)$ ($13,200$ hull points, $1,573$ in-layer core points $x \in \Omega_{T,a}^\circ$) across depths $e_j \in \{3, 4, 5, 6\}$, confirming **$0$ violations ($0.00\%$)** of shared $i_*$ pinning, the $\varpi^{-1} R$ nullvector law, and `S3164(2)` phantom subflat immunity $P_T^{\in \mu_4}|_{A_{T'}} \equiv 0$.

3. **Experiment 3 (Agents 04 & 08 — 4-Term Unit-Pivot Shift on Type $(2+1+1)$ 4-Cells & Directional-Derivative Annihilation of Corank-1 Relations at $M = 7, 8$, `S3564`–`S3565`, extending `S3085`–`S3086`, `S3089`, `S2904`):**
   - **Mathematical Result (`S3564`):**
     1. *(4-Term Unit-Pivot Shift on Type $(2+1+1)$ 4-Cells):* On any Type $(2+1+1)$ 4-cell $Q = \{l_1, l_2, l_3, l_4\}$ ($e_1 = e_2 > e_3 > e_4 \ge e_{\mathrm{cut}} + 3$) locked on branch $(b_1, \zeta_{34})$ with $\tau_{l_2} = \zeta_{b_1}\tau_{l_1}$, $\tau_{l_3} = \eta_{b_1}\tau_{l_1}$, and $\tau_{l_4} = \zeta_{34}\tau_{l_3}$ on $\Omega_{Q,b}^\circ$, the 4-term unit-pivot shift
        $$d_{l_4} := -\overline{\zeta_{34}}\Bigl(d_{l_3} + \overline{\eta_{b_1}}\bigl(d_{l_1} + \zeta_{b_1} d_{l_2}\bigr)\Bigr)$$
        achieves $\Delta_{Q,b}(x) = \sum_{j=1}^4 d_{l_j}\tau_{l_j}(x) \equiv 0$ on $\Omega_{Q,b}^\circ$ and satisfies
        $$c'_{l_4} = c_{l_4} + d_{l_4} = \tilde{c}_{l_4}^{(b)}(Q) - \overline{\zeta_{34}}\Bigl(c'_{l_3} + \overline{\eta_{b_1}}\bigl(c'_{l_1} + \zeta_{b_1} c'_{l_2}\bigr)\Bigr) \in \varpi^{-e_{\mathrm{cut}}} R,$$
        preserving $\tilde{c}_u = \varpi^{e_{\mathrm{cut}}} c'_u \in R$ across $\mathcal{K}(l_4)$ with **zero $\varpi$-adic valuation loss** for all shell gaps $(\delta_{13}, \delta_{34}) \ge (1, 1)$ (and symmetrically under pivoting on any $p \in Q$).
     2. *(Directional-Derivative Annihilation $\Delta_v$ on Corank-1 $\{\pm 1\}$-Quadratic Relations at $M = 7, 8$):* For any syzygy $\sum_{l=1}^M (w_0)_l \sigma_l(x) = 0$ ($\sigma_l(x) = (-1)^{q_l(x)}$) on $K \cong \mathbb{F}_2^d$ and any direction $v \in K$, partitioning $\operatorname{supp}(w_0) = I_0(x; v) \sqcup I_1(x; v)$ by the affine-linear directional derivative $D_v q_l(x) = q_l(x+v) \oplus q_l(x) \in \{0, 1\}$ forces **simultaneous vanishing** of both sub-sums
        $$\sum_{l \in I_1(x; v)} (w_0)_l \sigma_l(x) = 0 \qquad \text{and} \qquad \sum_{l \in I_0(x; v)} (w_0)_l \sigma_l(x) = 0 \qquad \forall x, v \in K,$$
        together with the $\mathbb{F}_2$-bilinear derivative syzygy $\sum_{l=1}^M (w_0)_l D_v q_l(x) \equiv 0 \pmod 2$. For every corank-1 weight-$\ge 6$ relation at $M \in \{7, 8\}$, choosing $v \in K \setminus \{0\}$ in a relative radical kernel annihilates at least two active terms of $\operatorname{supp}(w_0)$, reducing the active support weight of $\Delta_v$ to $\le \operatorname{wt}(w_0) - 2$.
   - **Computational Verification (`S3565`):** Audited **$2,304$ Type $(2+1+1)$ 4-cell shift trials** across all gap pairs $(\delta_{13}, \delta_{34}) \in \{1, 2, 3\}^2$ and **$540$ corank-1 $\{\pm 1\}$-quadratic phase systems** at $M \in \{7, 8\}$ across all nullvector weights $\operatorname{wt}(w_0) \in \{2, 4, 6, 7, 8\}$ ($8,100$ non-zero direction checks), finding **$0$ violations ($0.00\%$)**.

4. **Experiment 4 (Agent 13 — Diagonal-Clifford Walsh Transform $F_{B,k}(z) = 2^{n/2}\binom{n}{k}^{1/2}\langle z | H^{\otimes n}D_B | D^n_k\rangle$ and Pure-$CZ$ Full-Support Expectation Dichotomy, `S3566`–`S3567`, extending `S2321`–`S2324`):**
   - **Mathematical Result (`S3566`):**
     1. *(Exact Degree-$k$ Multilinear Expansion and Unit-Modulus Top Monomials):* For every $n \ge k \ge 1$ and every $B \in \mathrm{Sym}_n(\mathbb{F}_2)$ (including $B \in \mathrm{Alt}_n(\mathbb{F}_2)$), the unnormalized diagonal-Clifford Walsh transform of the Dicke state $|D_k^n\rangle$ expands over $\{0, 1\}^n$ as
        $$F_{B,k}(z) := 2^{n/2}\binom{n}{k}^{1/2}\langle z | H^{\otimes n}D_B | D_k^n\rangle = \sum_{x \in \Lambda_k} (-1)^{z \cdot x} i^{q_B(x)} = \sum_{|S| \le k} (-2)^{|S|} C_{B,S} \prod_{j \in S} z_j,$$
        where $C_{B,S} = \sum_{x \in \Lambda_k : \operatorname{supp}(x) \supseteq S} i^{q_B(x)} \in \mathbb{Z}[i]$ for $|S| \le k$, all coefficients with $|S| > k$ vanish identically, and at top degree $|S| = k$ the unique contributing word is $x = \mathbf{1}_S \in \Lambda_k$, giving
        $$C_{B,S} = i^{q_B(\mathbf{1}_S)} \in \mu_4 \quad (\forall |S| = k), \qquad \deg_{\mathbb{Z}[i]}(F_{B,k}) = k.$$
     2. *(Pure-$CZ$ vs $\mathrm{Sym}_n(\mathbb{F}_2)$ Full-Support Expectation Dichotomy):* On any stabilizer state $|s\rangle$ with phase-free Lagrangian subgroup $S_0 \le \overline{\mathcal{P}}_n$ and initial support codimension $t_0 = \operatorname{codim}(\operatorname{supp}(|s\rangle))$, the map $\chi_{\mathrm{diag}}([a, b]) := a \cdot b \pmod 2$ is an $\mathbb{F}_2$-linear character on $S_0$ vanishing on $S_0 \cap \mathcal{Z}_n$. While $\mathbb{E}_{B \sim \mathrm{Unif}(\mathrm{Sym}_n(\mathbb{F}_2))}[2^{t(H^{\otimes n}D_B|s\rangle)}] = 2 - 2^{t_0 - n} < 2$ holds universally (`S2322`), restricting to pure-$CZ$ circuits $B \sim \mathrm{Unif}(\mathrm{Alt}_n(\mathbb{F}_2))$ obeys the exact dichotomy
        $$\mathbb{E}_{B \sim \mathrm{Unif}(\mathrm{Alt}_n(\mathbb{F}_2))}\big[2^{t(H^{\otimes n}D_B|s\rangle)}\big] = 1 + 2^{1-n} N_{\mathrm{iso}}(S_0) = \begin{cases} 3 - 2^{t_0 + 1 - n} & \text{if } \chi_{\mathrm{diag}} \equiv 0 \text{ on } S_0 \text{ (Type I)}, \\ 2 - 2^{t_0 + 1 - n} & \text{if } \chi_{\mathrm{diag}} \not\equiv 0 \text{ on } S_0 \text{ (Type II)}. \end{cases}$$
   - **Computational Verification (`S3567`):** Audited **$3,600$ diagonal-Clifford Walsh polynomial transforms** $F_{B,k}(z)$ (**$68,200$ top-degree monomials** $|S| = k$) across $n \in \{5, 6, 7, 8\}$ and $k \in \{2, 3, 5\}$ for both $B \in \mathrm{Sym}_n(\mathbb{F}_2)$ and $B \in \mathrm{Alt}_n(\mathbb{F}_2)$, and **$32$ stabilizer state classes** across $n \in \{5, 6, 7, 8\}$, $t_0 \in \{0, 1, 2, n-1\}$, and Types I/II (including exhaustive enumeration over all $1,024$ matrices in $\mathrm{Alt}_5(\mathbb{F}_2)$), finding **$0$ violations ($0.00\%$)**.

### Master Verification Summary Table

| Experiment | Round 32 Target Law | Cards | Configurations Tested | Violations |
| :--- | :--- | :--- | :--- | :---: |
| **1A** | Ambient 3-cell identity $A_{T,a} \setminus (U_{\le T_*} \cup \mathrm{Ov}_4) = \Omega_{T,a}^\circ$ & zero crosstalk | `S3560`, `S3561` | $14,657$ subflats ($1,476$ low-hull gap), $554,513$ pairs | $0$ ($0.00\%$) |
| **1B** | Ambient 4-cell identity $A_{T,a} \setminus (U_{\le T_*} \cup \mathrm{Ov}_5) = \Omega_{T,a}^\circ$ & zero crosstalk | `S3560`, `S3561` | $15,232$ subflats ($549$ low-hull gap), $652,277$ pairs | $0$ ($0.00\%$) |
| **2A** | Three-regime law $m_{\mathrm{nf}}(y; A_T) \in \{0, 1, \ge 2\}$ & shared single coordinate $i_*$ at $m_{\mathrm{nf}} = 1$ | `S3562`, `S3563` | $1,620$ cells ($m=2,3,4$), $22,612$ pts ($8,922$ at $m_{\mathrm{nf}}=1$) | $0$ ($0.00\%$) |
| **2B** | In-layer anchor nullvector law $\sum_{j=2}^m \hat{q}_{1j}(x)c_{l_j}\zeta_{1j}^* = \frac{1}{2}(\overline{\tau_1(x_0)} - \overline{\tau_1(x)}) \in \varpi^{-1} R$ | `S3562`, `S3563` | $720$ parity hulls ($13,200$ pts, $1,573$ in $\Omega_{T,a}^\circ$) | $0$ ($0.00\%$) |
| **3A** | 4-term unit-pivot shift on Type $(2+1+1)$ 4-cells with zero $\varpi$-adic valuation loss | `S3564`, `S3565` | $2,304$ 4-cell trials across $(\delta_{13}, \delta_{34}) \in \{1..3\}^2$ | $0$ ($0.00\%$) |
| **3B** | Directional-derivative $\Delta_v$ splitting & weight reduction on corank-1 relations at $M = 7, 8$ | `S3564`, `S3565` | $540$ corank-1 systems ($\operatorname{wt} \in \{2,4,6,7,8\}$, $8,100$ dirs) | $0$ ($0.00\%$) |
| **4A** | Exact degree-$k$ multilinear expansion of $F_{B,k}(z)$ & unit top monomials $C_{B,S} = i^{q_B(\mathbf{1}_S)} \in \mu_4$ | `S3566`, `S3567` | $3,600$ transforms ($n \in \{5..8\}, k \in \{2,3,5\}$), $68,200$ top terms | $0$ ($0.00\%$) |
| **4B** | Pure-$CZ$ ($B \in \mathrm{Alt}_n(\mathbb{F}_2)$) vs $\mathrm{Sym}_n(\mathbb{F}_2)$ full-support expectation dichotomy | `S3566`, `S3567` | $32$ state classes ($n \in \{5..8\}$, Types I & II) | $0$ ($0.00\%$) |

---

## 1. Experiment 1: Ambient Relative-Phase Subflat Zero-Crosstalk Identity for $m = 3, 4$ (Agent 01, `S3560`–`S3561`)

### 1.1 Mathematical Formulation and Proof (`S3560`)

Let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ on $\mathbb{F}_2^n$ ($n \ge k \ge 2$), fix a shallow cutoff $e_{\mathrm{sh}} \ge 0$ and a dimension threshold $T_* \ge k$, and define $L, H, U_{\le T_*}, H_{\mathrm{sh}}, H_{\mathrm{deep}}$ as in `S2240` and `S2940`. For any cell multiplicity $m \ge 2$ (specifically $m \in \{3, 4\}$), any $T \in \binom{H_{\mathrm{deep}}}{m}$ with $A_T = \bigcap_{l \in T} A_l \ne \emptyset$, and any relative parity vector $a \in W_T := \mathbb{F}_2^T / \mathbb{F}_2\mathbf{1}_T \cong \mathbb{F}_2^{m-1}$, recall from `S2940` and `S3000` the **ambient relative-phase subflat** $A_{T,a}$, the punctured deep cell fibre $\Omega_{T,a}^\circ$, and its affine hull $F_*(T,a)$:
$$A_{T,a} := \bigl\{x \in A_T : \lambda_l(x) - \lambda_{l'}(x) \equiv a_l - a_{l'} \pmod 2 \ \forall l, l' \in T\bigr\},$$
$$\Omega_T^\circ := C_T^{\mathrm{deep}} \setminus U_{\le T_*} = A_T \setminus \bigl(U_{\le T_*} \cup \mathrm{Ov}_{m+1}(H_{\mathrm{deep}})\bigr), \qquad \Omega_{T,a}^\circ := C_{T,a}^{\mathrm{deep}} \setminus U_{\le T_*} = \Omega_T^\circ \cap A_{T,a}, \qquad F_*(T,a) := \operatorname{aff}_{\mathbb{F}_2}(\Omega_{T,a}^\circ) \subseteq A_{T,a}.$$

**Lemma 1.1 (`S3560`: Ambient Relative-Phase Subflat Zero-Crosstalk Identity and Low-Hull Gap Elimination for $m = 3, 4$ and General $m \ge 3$).**
*For every $m \ge 2$ (in particular $m = 3, 4$), every $T \in \binom{H_{\mathrm{deep}}}{m}$, and every $a \in W_T$:*
1. **(Exact Pointwise Set and Indicator Identity Outside $U_{\le T_*} \cup \mathrm{Ov}_{m+1}(H_{\mathrm{deep}})$):**
   $$A_{T,a} \setminus \bigl(U_{\le T_*} \cup \mathrm{Ov}_{m+1}(H_{\mathrm{deep}})\bigr) = C_{T,a}^{\mathrm{deep}} \setminus U_{\le T_*} = \Omega_{T,a}^\circ,$$
   *and $A_{T,a} \cap (\mathbb{F}_2^n \setminus \mathrm{Ov}_m(H_{\mathrm{deep}})) = \emptyset$. Consequently, the indicator of the ambient affine flat $A_{T,a}$ agrees identically with $\mathbf{1}_{\Omega_{T,a}^\circ}$ outside $U_{\le T_*} \cup \mathrm{Ov}_{m+1}(H_{\mathrm{deep}})$:*
   $$\mathbf{1}_{A_{T,a}}(x) = \mathbf{1}_{\Omega_{T,a}^\circ}(x) \qquad \forall x \in \mathbb{F}_2^n \setminus \bigl(U_{\le T_*} \cup \mathrm{Ov}_{m+1}(H_{\mathrm{deep}})\bigr).$$
2. **(Strict Horizontal Zero Crosstalk Outside $\mathrm{Ov}_{m+1}(H_{\mathrm{deep}})$):**
   *For any two distinct pairs $(T,a) \ne (T',a')$ with $T, T' \in \binom{H_{\mathrm{deep}}}{m}$ ($|T| = |T'| = m$) and $a \in W_T, a' \in W_{T'}$,*
   $$\bigl(A_{T,a} \cap A_{T',a'}\bigr) \setminus \mathrm{Ov}_{m+1}(H_{\mathrm{deep}}) = \emptyset.$$
3. **(Closing the Low-Hull / High-Flat Puncture Gap on 4-Cells and General $m$-Cells):**
   *Define the **ambient-low $m$-cell residual locus***
   $$\mathrm{Ov}_m^{\mathrm{amb\text{-}lo}}(H_{\mathrm{deep}}, T_*) \setminus U_{\le T_*} := \bigsqcup_{T \in \binom{H_{\mathrm{deep}}}{m}} \ \bigsqcup_{\substack{a \in W_T \\ \dim A_{T,a} \le T_*}} \Omega_{T,a}^\circ \subseteq \mathrm{Ov}_m^{\mathrm{lo}}(H_{\mathrm{deep}}, T_*) \setminus U_{\le T_*}.$$
   *Supporting the recursive high-cell replacement corrections $\tilde{h}_{T,a}^{\mathrm{amb}}(x) := \sum_{l \in T} (f_{l,T,a} - \widehat{c}_{l,T,a})\tau_l(x)\mathbf{1}_{A_{T,a}}(x)$ of `S2941`–`S2942` on the ambient relative-phase subflats $A_{T,a}$ for all $(T,a) \in \mathcal{H}_m^{\mathrm{amb}} := \{(T,a) : |T| = m,\ \Omega_{T,a}^\circ \ne \emptyset,\ \dim A_{T,a} > T_*\}$ (instead of only $\dim F_*(T,a) > T_*$) eliminates **every** $m$-cell fibre with $\dim A_{T,a} > T_*$ at zero closure cost and zero $\varpi$-adic dilution, even when $\mathrm{Ov}_{m+1}(H_{\mathrm{deep}})$ heavily punctures $A_T$ so that $\dim F_*(T,a) \le T_* < \dim A_{T,a}$.*

*Proof.*
(1) Since $A_{T,a} \subseteq A_T$, every $x \in A_{T,a}$ has $T \subseteq T_{\mathrm{deep}}(x) := \{l \in H_{\mathrm{deep}} : x \in A_l\}$, so $|T_{\mathrm{deep}}(x)| \ge |T| = m$, giving $A_{T,a} \subseteq \mathrm{Ov}_m(H_{\mathrm{deep}})$. If in addition $x \notin U_{\le T_*} \cup \mathrm{Ov}_{m+1}(H_{\mathrm{deep}})$, then $|T_{\mathrm{deep}}(x)| \le m$, which forces $T_{\mathrm{deep}}(x) = T$, $x \in C_T^{\mathrm{deep}} \setminus U_{\le T_*} = \Omega_T^\circ$, and hence $x \in \Omega_T^\circ \cap A_{T,a} = \Omega_{T,a}^\circ$. Conversely, $\Omega_{T,a}^\circ \subseteq A_{T,a}$ is disjoint from $U_{\le T_*} \cup \mathrm{Ov}_{m+1}(H_{\mathrm{deep}})$ by definition.

(2) By `S2940(2)`, if $T = T'$ and $a \ne a'$, the affine parity equations defining $A_{T,a}$ and $A_{T,a'}$ are inconsistent on $A_T$, so $A_{T,a} \cap A_{T,a'} = \emptyset$. If $T \ne T'$, then $|T \cup T'| \ge m + 1$, so $A_{T,a} \cap A_{T',a'} \subseteq A_T \cap A_{T'} = A_{T \cup T'} \subseteq \mathrm{Ov}_{m+1}(H_{\mathrm{deep}})$.

(3) By `S2940(4)`, on the entire ambient subflat $A_{T,a}$ the relative linear parities $\lambda_l(x) - \lambda_{l'}(x) \equiv a_l - a_{l'} \pmod 2$ are constant, so the phase ratios $\tau_l / \tau_{l_1}$ are real $\{\pm 1\}$-quadratic on $A_{T,a}$ and restrict on $\Omega_{T,a}^\circ \subseteq A_{T,a}$ to the exact same real incidence matrix $N_{\Omega_{T,a}^\circ}^{\mathbb{R}}$ used in `S2941(1)` and `S2942(1)`. By Parts 1–2 and the functorial containment $A_{T,a} \subseteq A_{S, a|_S}$ (`S2940(3)`), supporting $\tilde{h}_{T,a}^{\mathrm{amb}}$ on $A_{T,a}$ whenever $\dim A_{T,a} > T_*$ introduces only flats of dimension $\ge T_* + 1$ (annihilated by `S0052`), has zero crosstalk on $\mathrm{Ov}_m(H_{\mathrm{deep}}) \setminus (U_{\le T_*} \cup \mathrm{Ov}_{m+1}(H_{\mathrm{deep}}))$, and replaces $\mathrm{Ov}_m^{\mathrm{lo}}$ (defined by $\dim F_*(T,a) \le T_*$) with the strictly smaller locus $\mathrm{Ov}_m^{\mathrm{amb\text{-}lo}}$ (defined by $\dim A_{T,a} \le T_*$). $\blacksquare$

### 1.2 Exact Numerical Verification (`S3561`)

In Experiment 1 of `scripts/round32_krypton_audit.py`, we tested $16$ random deep stabilizer webs per $(n, k) \in \{7, 8, 9, 10\} \times \{3, 5, 7\}$ for both $m = 3$ (Experiment 1A) and $m = 4$ (Experiment 1B), auditing $14,657$ ambient 3-cell subflats ($554,513$ distinct pairs) and $15,232$ ambient 4-cell subflats ($652,277$ distinct pairs):

#### Table 1A: Ambient 3-Cell Subflats $A_{T,a}$ vs Hulls $F_*(T,a)$ ($m = 3$)

| $n$ | $k$ | Webs | Fibres $(T,a)$ | Punctured $\dim F_* < \dim A_{T,a}$ | Low-Hull Gap $\dim F_* \le T_* < \dim A_{T,a}$ | Identity Outside $\mathrm{Ov}_4$ | Distinct Pairs $(T,a) \ne (T',a')$ | Crosstalk Viol |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| $7$ | $3$ | $16$ | $1,162$ | $1,161$ | $2$ | $1,162 / 1,162$ | $41,910$ | $0$ |
| $7$ | $5$ | $16$ | $1,137$ | $1,137$ | $0$ | $1,137 / 1,137$ | $40,268$ | $0$ |
| $7$ | $7$ | $16$ | $1,162$ | $1,161$ | $0$ | $1,162 / 1,162$ | $41,725$ | $0$ |
| $8$ | $3$ | $16$ | $1,200$ | $1,200$ | $84$ | $1,200 / 1,200$ | $44,532$ | $0$ |
| $8$ | $5$ | $16$ | $1,190$ | $1,186$ | $0$ | $1,190 / 1,190$ | $43,971$ | $0$ |
| $8$ | $7$ | $16$ | $1,244$ | $1,244$ | $0$ | $1,244 / 1,244$ | $47,806$ | $0$ |
| $9$ | $3$ | $16$ | $1,254$ | $1,254$ | $34$ | $1,254 / 1,254$ | $48,567$ | $0$ |
| $9$ | $5$ | $16$ | $1,246$ | $1,246$ | $34$ | $1,246 / 1,246$ | $47,979$ | $0$ |
| $9$ | $7$ | $16$ | $1,244$ | $1,244$ | $0$ | $1,244 / 1,244$ | $47,786$ | $0$ |
| $10$ | $3$ | $16$ | $1,274$ | $1,274$ | $1,274$ | $1,274 / 1,274$ | $50,089$ | $0$ |
| $10$ | $5$ | $16$ | $1,268$ | $1,268$ | $12$ | $1,268 / 1,268$ | $49,634$ | $0$ |
| $10$ | $7$ | $16$ | $1,276$ | $1,276$ | $36$ | $1,276 / 1,276$ | $50,246$ | $0$ |
| **Total** | — | **$192$** | **$14,657$** | **$14,651$** | **$1,476$** | **$14,657 / 14,657$ ($100\%$)** | **$554,513$** | **$0$ ($0.00\%$)** |

#### Table 1B: Ambient 4-Cell Subflats $A_{T,a}$ vs Hulls $F_*(T,a)$ ($m = 4$)

| $n$ | $k$ | Webs | Fibres $(T,a)$ | Punctured $\dim F_* < \dim A_{T,a}$ | Low-Hull Gap $\dim F_* \le T_* < \dim A_{T,a}$ | Identity Outside $\mathrm{Ov}_5$ | Distinct Pairs $(T,a) \ne (T',a')$ | Crosstalk Viol |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| $7$ | $3$ | $16$ | $1,073$ | $1,002$ | $17$ | $1,073 / 1,073$ | $37,004$ | $0$ |
| $7$ | $5$ | $16$ | $1,095$ | $1,026$ | $0$ | $1,095 / 1,095$ | $39,361$ | $0$ |
| $7$ | $7$ | $16$ | $1,061$ | $993$ | $0$ | $1,061 / 1,061$ | $36,998$ | $0$ |
| $8$ | $3$ | $16$ | $1,193$ | $1,145$ | $59$ | $1,193 / 1,193$ | $47,112$ | $0$ |
| $8$ | $5$ | $16$ | $1,211$ | $1,181$ | $17$ | $1,211 / 1,211$ | $48,879$ | $0$ |
| $8$ | $7$ | $16$ | $1,229$ | $1,211$ | $0$ | $1,229 / 1,229$ | $52,662$ | $0$ |
| $9$ | $3$ | $16$ | $1,344$ | $1,326$ | $54$ | $1,344 / 1,344$ | $59,608$ | $0$ |
| $9$ | $5$ | $16$ | $1,382$ | $1,354$ | $60$ | $1,382 / 1,382$ | $64,195$ | $0$ |
| $9$ | $7$ | $16$ | $1,418$ | $1,408$ | $16$ | $1,418 / 1,418$ | $67,105$ | $0$ |
| $10$ | $3$ | $16$ | $1,398$ | $1,388$ | $230$ | $1,398 / 1,398$ | $64,899$ | $0$ |
| $10$ | $5$ | $16$ | $1,380$ | $1,370$ | $48$ | $1,380 / 1,380$ | $64,586$ | $0$ |
| $10$ | $7$ | $16$ | $1,448$ | $1,448$ | $48$ | $1,448 / 1,448$ | $69,868$ | $0$ |
| **Total** | — | **$192$** | **$15,232$** | **$14,852$** | **$549$** | **$15,232 / 15,232$ ($100\%$)** | **$652,277$** | **$0$ ($0.00\%$)** |

---

## 2. Experiment 2: Intersection-Level Three-Regime Coordinate Pinning & In-Layer Anchor-Difference Nullvector Law (Agents 03 & 07, `S3562`–`S3563`)

### 2.1 Mathematical Formulation and Proof (`S3562`)

Let $A_T = \bigcap_{l \in T} A_l$ ($m = |T| \ge 2$) be an intersection flat of affine flats $A_l \subseteq \mathbb{F}_2^n$. For any affine flat $A \subseteq \mathbb{F}_2^n$, let $C_0(A) := \{i \in [n] : e_i \in \operatorname{dir}(A)\}$ be its set of free coordinates, and for each $y \in A \cap \Lambda_k$, let $m_{\mathrm{nf}}(y; A) := |\operatorname{supp}(y) \setminus C_0(A)| \in \{0, 1, \dots, k\}$ denote its non-free weight in $A$ (`S2722`, `S3182`).

**Lemma 2.1 (`S3562`: Intersection-Level Three-Regime Shared Coordinate Pinning and In-Layer Anchor-Difference Nullvector Collapse into $\varpi^{-1} R$).**
1. **(Free-Coordinate Meet and Shared Single Non-Free Coordinate Pinning at $m_{\mathrm{nf}}(y; A_T) = 1$):**
   *Because $\operatorname{dir}(A_T) = \bigcap_{l \in T} \operatorname{dir}(A_l)$, the free coordinates of $A_T$ satisfy*
   $$C_0(A_T) = \bigcap_{l \in T} C_0(A_l), \qquad \operatorname{supp}(y) \setminus C_0(A_T) = \bigcup_{l \in T} \bigl(\operatorname{supp}(y) \setminus C_0(A_l)\bigr) \qquad \forall y \in A_T \cap \Lambda_k.$$
   *Consequently:*
   - **$m_{\mathrm{nf}}(y; A_T) = 0$ (Pure Free-Cone Slice):** $m_{\mathrm{nf}}(y; A_T) = 0 \iff m_{\mathrm{nf}}(y; A_l) = 0$ for **all** $l \in T$ ($\Lambda_k^{(0)}(A_T) = \bigcap_{l \in T} \Lambda_k^{(0)}(A_l)$).
   - **$m_{\mathrm{nf}}(y; A_T) = 1$ (Shifted-Cone Shared Single Non-Free Coordinate Pinning):** *For every point $y \in A_T \cap \Lambda_k$ with $m_{\mathrm{nf}}(y; A_T) = 1$, there exists a **unique coordinate** $i_* \in \operatorname{supp}(y)$ such that $\operatorname{supp}(y) \setminus C_0(A_T) = \{i_*\}$, the remaining $k - 1$ support coordinates satisfy $\operatorname{supp}(y) \setminus \{i_*\} \subseteq C_0(A_l)$ for **every** $l \in T$, and for every $l \in T$ we have $\operatorname{supp}(y) \setminus C_0(A_l) \subseteq \{i_*\}$ (with equality $\operatorname{supp}(y) \setminus C_0(A_l) = \{i_*\}$ for at least one $l \in T$ and for every $l \in T$ where $m_{\mathrm{nf}}(y; A_l) > 0$).*
   - **$m_{\mathrm{nf}}(y; A_T) \ge 2$ (Weight-$\ge 2$ Non-Free Rest):** $(A_T \cap \Lambda_k) \setminus (\Lambda_k^{(0)}(A_T) \cup \Lambda_k^{(1)}(A_T)) = \Lambda_k^{(\ge 2)}(A_T)$, with $|\Lambda_k^{(\ge 2)}(A_T)| \le R_k(A_T)$ (`S3182(1)`).
2. **(Exact In-Layer Anchor-Difference Nullvector Law in $\varpi^{-1} R$ on $\Omega_{T,a}^\circ$):**
   *Let $T = \{l_1, \dots, l_m\} \subseteq H$ ($m \ge 2$) have a non-empty in-layer parity fibre $\Omega_{T,a}^\circ = (C_{T,a}^H \setminus U_{\le T_*}) \cap \Lambda_k$ with parity sub-hull $F_*(T,a) = \operatorname{aff}_{\mathbb{F}_2}(\Omega_{T,a}^\circ) \subseteq A_{T,a}$ and anchor $x_0 \in \Omega_{T,a}^\circ$. Let $\hat{q}_{1j}(x) := (q_j(x) \oplus q_1(x)) \oplus (q_j(x_0) \oplus q_1(x_0)) \in \{0, 1\}$ and $\zeta_{1j}^* := \overline{\tau_{l_1}(x_0)}\tau_{l_j}(x_0) \in \mu_4$ ($2 \le j \le m$) as in `S2981(1)`. Then at **every** in-layer point $x \in \Omega_{T,a}^\circ$,*
   $$\sum_{j=2}^m \hat{q}_{1j}(x)\, c_{l_j} \zeta_{1j}^* = \frac{1}{2}\Bigl(\overline{\tau_{l_1}(x_0)} - \overline{\tau_{l_1}(x)}\Bigr) \in \Bigl\{0,\ \pm 1,\ \pm i,\ \frac{\pm 1 \pm i}{2}\Bigr\} \subseteq \varpi^{-1} R,$$
   *and whenever $\lambda_{l_1}(x) \equiv \lambda_{l_1}(x_0) \pmod 2$, $\sum_{j=2}^m \hat{q}_{1j}(x) c_{l_j} \zeta_{1j}^* \in \{0, \pm 1, \pm i\} \subseteq R$.*

*Proof.*
(1) Since $e_i \in \operatorname{dir}(A_T) \iff e_i \in \operatorname{dir}(A_l)$ for all $l \in T$, we have $C_0(A_T) = \bigcap_{l \in T} C_0(A_l)$. De Morgan's law on $\operatorname{supp}(y)$ gives $\operatorname{supp}(y) \setminus C_0(A_T) = \bigcup_{l \in T} (\operatorname{supp}(y) \setminus C_0(A_l))$. When $|\operatorname{supp}(y) \setminus C_0(A_T)| = 1$, the union $\bigcup_{l \in T} (\operatorname{supp}(y) \setminus C_0(A_l))$ is a singleton $\{i_*\}$, so every non-empty set $\operatorname{supp}(y) \setminus C_0(A_l)$ in the union must equal $\{i_*\}$, while $\operatorname{supp}(y) \setminus \{i_*\} \subseteq C_0(A_T) \subseteq C_0(A_l)$ for all $l \in T$.

(2) By `S2981(1)`, for all $x \in F_*(T,a)$ we have $\overline{\tau_{l_1}(x)} g_T^H(x) = \eta_0 - 2\sum_{j=2}^m \hat{q}_{1j}(x) c_{l_j} \zeta_{1j}^*$ where $\eta_0 = \overline{\tau_{l_1}(x_0)} g_T^H(x_0)$. By `S2621(1)`, at every in-layer core point $x \in \Omega_{T,a}^\circ = (C_{T,a}^H \setminus U_{\le T_*}) \cap \Lambda_k$, the cell sum satisfies $g_T^H(x) = t_H(x) = \mathbf{1}_{\Lambda_k}(x) = 1$, and in particular $g_T^H(x_0) = 1$. Substituting $g_T^H(x_0) = g_T^H(x) = 1$ gives $\overline{\tau_{l_1}(x)} = \overline{\tau_{l_1}(x_0)} - 2\sum_{j=2}^m \hat{q}_{1j}(x) c_{l_j} \zeta_{1j}^*$, so $\sum_{j=2}^m \hat{q}_{1j}(x) c_{l_j} \zeta_{1j}^* = \frac{1}{2}(\overline{\tau_{l_1}(x_0)} - \overline{\tau_{l_1}(x)})$. Since $\tau_{l_1}(x_0), \tau_{l_1}(x) \in \mu_4 = \{\pm 1, \pm i\}$, their difference lies in $\{0, \pm 2, \pm 2i, \pm 1 \pm i\} \subseteq \varpi R$, and dividing by $2 = -i\varpi^2$ lands in $\varpi^{-1} R$ (and in $R$ when $\tau_{l_1}(x) \in \{\pm \tau_{l_1}(x_0)\}$). $\blacksquare$

### 2.2 Exact Numerical Verification (`S3563`)

In Experiment 2A of `scripts/round32_krypton_audit.py`, we audited $1,620$ intersection cells $A_T$ ($m \in \{2, 3, 4\}$) and $22,612$ points $y \in A_T \cap \Lambda_k$ across $n \in \{7, 8, 9, 10\}$ and $k \in \{3, 5, 7\}$. Representative rows and full totals are:

| $n$ | $k$ | $m = \|T\|$ | Cells | $\|A_T \cap \Lambda_k\|$ | $m_{\mathrm{nf}} = 0$ | $m_{\mathrm{nf}} = 1$ | $m_{\mathrm{nf}} \ge 2$ | Shared $i_*$ at $m_{\mathrm{nf}} = 1$ | Rest $\le R_k(A_T)$ |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| $7$ | $3$ | $2, 3, 4$ | $135$ | $960$ | $172$ | $485$ | $303$ | $485 / 485$ | $135 / 135$ |
| $7$ | $5$ | $2, 3, 4$ | $135$ | $1,040$ | $68$ | $362$ | $610$ | $362 / 362$ | $135 / 135$ |
| $8$ | $3$ | $2, 3, 4$ | $135$ | $1,028$ | $168$ | $503$ | $357$ | $503 / 503$ | $135 / 135$ |
| $8$ | $5$ | $2, 3, 4$ | $135$ | $1,885$ | $71$ | $1,022$ | $792$ | $1,022 / 1,022$ | $135 / 135$ |
| $8$ | $7$ | $2, 3, 4$ | $135$ | $637$ | $1$ | $98$ | $538$ | $98 / 98$ | $135 / 135$ |
| $9$ | $3$ | $2, 3, 4$ | $135$ | $1,369$ | $134$ | $641$ | $594$ | $641 / 641$ | $135 / 135$ |
| $9$ | $5$ | $2, 3, 4$ | $135$ | $2,922$ | $334$ | $1,236$ | $1,352$ | $1,236 / 1,236$ | $135 / 135$ |
| $9$ | $7$ | $2, 3, 4$ | $135$ | $2,027$ | $28$ | $556$ | $1,443$ | $556 / 556$ | $135 / 135$ |
| $10$ | $3$ | $2, 3, 4$ | $135$ | $1,596$ | $143$ | $540$ | $913$ | $540 / 540$ | $135 / 135$ |
| $10$ | $5$ | $2, 3, 4$ | $135$ | $4,277$ | $210$ | $1,625$ | $2,442$ | $1,625 / 1,625$ | $135 / 135$ |
| $10$ | $7$ | $2, 3, 4$ | $135$ | $4,736$ | $308$ | $1,760$ | $2,668$ | $1,760 / 1,760$ | $135 / 135$ |
| **Total (all $n, k$)** | — | $2, 3, 4$ | **$1,620$** | **$22,612$** | **$1,640$** | **$8,922$** | **$12,050$** | **$8,922 / 8,922$ ($100\%$)** | **$1,620 / 1,620$ ($100\%$)** |

In Experiment 2B, we audited $720$ realized parity hulls $F_*(T,a)$ ($13,200$ hull points, $1,573$ in-layer core points $x \in \Omega_{T,a}^\circ$) across $m \in \{2, 3, 4\}$ and shell depths $e_j \in \{3, 4, 5, 6\}$:

| $m = \|T\|$ | Depth Profile $(e_1, \dots, e_m)$ | Parity Hulls $F_*(T,a)$ | Points $x \in F_*(T,a)$ | In-Layer $x \in \Omega_{T,a}^\circ$ | Nullvector in $\varpi^{-1} R$ on $\Omega_{T,a}^\circ$ | Phantom $P_T^{\in \mu_4}\|_{A_{T'}} \equiv 0$ |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| $2$ | $(4, 4)$ | $120$ | $2,080$ | $357$ | $357 / 357$ | $120 / 120$ |
| $2$ | $(5, 3)$ | $120$ | $2,144$ | $346$ | $346 / 346$ | $120 / 120$ |
| $3$ | $(5, 5, 3)$ | $120$ | $2,200$ | $239$ | $239 / 239$ | $120 / 120$ |
| $3$ | $(6, 6, 4)$ | $120$ | $2,248$ | $257$ | $257 / 257$ | $120 / 120$ |
| $4$ | $(5, 5, 4, 3)$ | $120$ | $2,184$ | $185$ | $185 / 185$ | $120 / 120$ |
| $4$ | $(6, 6, 4, 4)$ | $120$ | $2,344$ | $189$ | $189 / 189$ | $120 / 120$ |
| **Total** | — | **$720$** | **$13,200$** | **$1,573$** | **$1,573 / 1,573$ ($100\%$)** | **$720 / 720$ ($100\%$)** |

---

## 3. Experiment 3: 4-Term Unit-Pivot Shift on Type $(2+1+1)$ 4-Cells & Directional-Derivative Annihilation of Corank-1 Relations at $M = 7, 8$ (Agents 04 & 08, `S3564`–`S3565`)

### 3.1 Mathematical Formulation and Proof (`S3564`)

**Lemma 3.1 (`S3564`: Exact 4-Term Unit-Pivot Shift on Type $(2+1+1)$ 4-Cells and Directional-Derivative Annihilation of Corank-1 Relations at $M = 7, 8$).**
1. **(Exact 4-Term Unit-Pivot Shift Identity on Type $(2+1+1)$ 4-Cells with Zero Valuation Loss):**
   *Let $Q = \{l_1, l_2, l_3, l_4\}$ be a deep Type $(2+1+1)$ 4-cell ($e_1 = e_2 > e_3 > e_4 \ge e_{\mathrm{cut}} + 3$, gaps $\delta_{13} = e_1 - e_3 \ge 1$ and $\delta_{34} = e_3 - e_4 \ge 1$) locked on branch $b = (b_1, \zeta_{34})$ (`S3081`, `S3089(2)`), where on $\Omega_{Q,b}^\circ$ the phases satisfy $\tau_{l_2}(x) = \zeta_{b_1}\tau_{l_1}(x)$, $\tau_{l_3}(x) = \eta_{b_1}\tau_{l_1}(x)$, and $\tau_{l_4}(x) = \zeta_{34}\tau_{l_3}(x)$ ($\zeta_{b_1}, \eta_{b_1}, \zeta_{34} \in \mu_4 \subset R^\times$) with 4-cell residual*
   $$\tilde{c}_{l_4}^{(b)}(Q) := c_{l_4} + \overline{\zeta_{34}}\Bigl(c_{l_3} + \overline{\eta_{b_1}}\bigl(c_{l_1} + \zeta_{b_1} c_{l_2}\bigr)\Bigr) \in \varpi^{-e_{\mathrm{cut}}} R.$$
   *Then for any shift tuple $(d_{l_1}, d_{l_2}, d_{l_3}, d_{l_4}) \in K^4$, the net 4-cell shift discrepancy $\Delta_{Q,b}(x) := \sum_{j=1}^4 d_{l_j}\tau_{l_j}(x)$ on $\Omega_{Q,b}^\circ$ satisfies*
   $$\Delta_{Q,b}(x) = \left[\overline{\zeta_{34}}\Bigl(d_{l_3} + \overline{\eta_{b_1}}\bigl(d_{l_1} + \zeta_{b_1} d_{l_2}\bigr)\Bigr) + d_{l_4}\right] \tau_{l_4}(x) \qquad \forall x \in \Omega_{Q,b}^\circ.$$
   *Setting the **4-term unit-pivot shift rule***
   $$d_{l_4} := -\overline{\zeta_{34}}\Bigl(d_{l_3} + \overline{\eta_{b_1}}\bigl(d_{l_1} + \zeta_{b_1} d_{l_2}\bigr)\Bigr)$$
   *(and $d_u := \zeta_{l_4, u} d_{l_4}$ for all $u \in \mathcal{K}(l_4)$) yields $\Delta_{Q,b}(x) \equiv 0$ identically on $\Omega_{Q,b}^\circ$ and*
   $$c'_{l_4} = c_{l_4} + d_{l_4} = \tilde{c}_{l_4}^{(b)}(Q) - \overline{\zeta_{34}}\Bigl(c'_{l_3} + \overline{\eta_{b_1}}\bigl(c'_{l_1} + \zeta_{b_1} c'_{l_2}\bigr)\Bigr) \in \varpi^{-e_{\mathrm{cut}}} R$$
   *whenever $c'_{l_1} + \zeta_{b_1} c'_{l_2} \in \varpi^{-e_{\mathrm{cut}}} R$ and $c'_{l_3} \in \varpi^{-e_{\mathrm{cut}}} R$, preserving $\tilde{c}_u = \varpi^{e_{\mathrm{cut}}} c'_u \in R$ with **zero $\varpi$-adic valuation loss** regardless of $(\delta_{13}, \delta_{34})$. Moreover, because all four coefficients in the relation $\overline{\zeta_{34}}\overline{\eta_{b_1}} d_{l_1} + \overline{\zeta_{34}}\overline{\eta_{b_1}}\zeta_{b_1} d_{l_2} + \overline{\zeta_{34}} d_{l_3} + d_{l_4} = 0$ lie in $\mu_4 \subset R^\times$, pivoting on **any** piece $p \in Q$ in a triangular 2–3–4 hypergraph ordering preserves integrality in $\varpi^{-e_{\mathrm{cut}}} R$ with zero valuation loss.*
2. **(Directional-Derivative Splitting and Weight Reduction on Corank-1 $\{\pm 1\}$-Quadratic Phase Systems at $M = 7, 8$):**
   *Let $\sigma_l(x) = (-1)^{q_l(x)}$ ($1 \le l \le M$, $M \in \{7, 8\}$) be a corank-1 $\{\pm 1\}$-quadratic phase family on $K \cong \mathbb{F}_2^d$ with primitive integer nullvector $w_0 \in \mathbb{Z}^M$ satisfying $\sum_{l=1}^M (w_0)_l \sigma_l(x) = 0$ for all $x \in K$. For any direction $v \in K$ and $x \in K$, let $D_v q_l(x) := q_l(x+v) \oplus q_l(x) \in \{0, 1\}$ be the affine-linear directional derivative of $q_l$, and partition $\operatorname{supp}(w_0) = I_0(x; v) \sqcup I_1(x; v)$ where $I_b(x; v) := \{l \in \operatorname{supp}(w_0) : D_v q_l(x) = b\}$. Then:*
   - **(Exact Simultaneous Sub-Sum Splitting):** *At every $x \in K$ and $v \in K$,*
     $$\sum_{l \in I_1(x; v)} (w_0)_l \sigma_l(x) = 0 \qquad \text{and} \qquad \sum_{l \in I_0(x; v)} (w_0)_l \sigma_l(x) = 0.$$
   - **($\mathbb{F}_2$-Bilinear Derivative Syzygy):** *Reducing modulo $2$ forces $\sum_{l=1}^M (w_0)_l D_v q_l(x) \equiv 0 \pmod 2$ identically for all $x, v \in K$.*
   - **(Support Weight Drop via $\Delta_v$):** *For every realized corank-1 relation of weight $\operatorname{wt}(w_0) \in \{6, 7, 8\}$ at $M \in \{7, 8\}$, there exists $v \in K \setminus \{0\}$ (after normalizing at $l_* \in \operatorname{supp}(w_0)$ if needed) on which $I_1(x; v) \ne \emptyset$ has size $|I_1(x; v)| \le \operatorname{wt}(w_0) - 2$, reducing the relation to the weight-$\le 4$ regime of `S2904(2)`.*

*Proof.*
(1) Substituting $\tau_{l_1}(x) = \overline{\eta_{b_1}}\overline{\zeta_{34}}\tau_{l_4}(x)$, $\tau_{l_2}(x) = \zeta_{b_1}\overline{\eta_{b_1}}\overline{\zeta_{34}}\tau_{l_4}(x)$, and $\tau_{l_3}(x) = \overline{\zeta_{34}}\tau_{l_4}(x)$ on $\Omega_{Q,b}^\circ$ into $\sum_{j=1}^4 d_{l_j}\tau_{l_j}(x)$ gives the discrepancy formula immediately. Substituting $d_{l_j} = c'_{l_j} - c_{l_j}$ into $c'_{l_4} = c_{l_4} - \overline{\zeta_{34}}(d_{l_3} + \overline{\eta_{b_1}}(d_{l_1} + \zeta_{b_1} d_{l_2}))$ yields $c'_{l_4} = \tilde{c}_{l_4}^{(b)}(Q) - \overline{\zeta_{34}}(c'_{l_3} + \overline{\eta_{b_1}}(c'_{l_1} + \zeta_{b_1} c'_{l_2})) \in \varpi^{-e_{\mathrm{cut}}} R$ because $\overline{\zeta_{34}}, \overline{\eta_{b_1}}, \zeta_{b_1} \in \mu_4 \subset R^\times$ are units.

(2) Since $\sigma_l(x+v) = (-1)^{D_v q_l(x)}\sigma_l(x)$ equals $+\sigma_l(x)$ for $l \in I_0(x; v)$ and $-\sigma_l(x)$ for $l \in I_1(x; v)$, evaluating the syzygy at $x$ and at $x + v$ gives $S_0(x; v) + S_1(x; v) = 0$ and $S_0(x; v) - S_1(x; v) = 0$, where $S_b(x; v) := \sum_{l \in I_b(x; v)} (w_0)_l \sigma_l(x)$. Adding and subtracting yields $S_0(x; v) = S_1(x; v) = 0$. Since $\sigma_l(x) \in \{\pm 1\} \equiv 1 \pmod 2$, reducing $S_1(x; v) = \sum_{l=1}^M (w_0)_l D_v q_l(x) \sigma_l(x) = 0$ modulo $2$ gives $\sum_{l=1}^M (w_0)_l D_v q_l(x) \equiv 0 \pmod 2$. Normalizing at $l_* \in \operatorname{supp}(w_0)$ so $\tilde{q}_{l_*} \equiv 0$ ($D_v \tilde{q}_{l_*} \equiv 0$) and choosing $v \in \ker(B_{l_2} - B_{l_*}) \setminus \{0\}$ ensures $D_v \tilde{q}_{l_2}(x)$ is constant ($0$ on at least a hyperplane), dropping $|I_1(x; v)|$ by at least $2$. $\blacksquare$

### 3.2 Exact Numerical Verification (`S3565`)

In Experiment 3A of `scripts/round32_krypton_audit.py`, we tested $2,304$ Type $(2+1+1)$ 4-cell configurations across all $9$ gap pairs $(\delta_{13}, \delta_{34}) \in \{1, 2, 3\} \times \{1, 2, 3\}$ ($256$ trials per gap pair):

| Gap Pair $(\delta_{13}, \delta_{34})$ | Shell Profile $(e_1, e_2, e_3, e_4)$ | Trials | Discrepancy $\Delta_{Q,b} \equiv 0$ | $\tilde{c}_{l_4} \in R$ | All 4 Pivots in $R$ | Valuation Loss |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| $(1, 1)$ | $(7, 7, 6, 5)$ | $256$ | $256 / 256$ | $256 / 256$ | $256 / 256$ | $0$ |
| $(1, 2)$ | $(8, 8, 7, 5)$ | $256$ | $256 / 256$ | $256 / 256$ | $256 / 256$ | $0$ |
| $(1, 3)$ | $(9, 9, 8, 5)$ | $256$ | $256 / 256$ | $256 / 256$ | $256 / 256$ | $0$ |
| $(2, 1)$ | $(8, 8, 6, 5)$ | $256$ | $256 / 256$ | $256 / 256$ | $256 / 256$ | $0$ |
| $(2, 2)$ | $(9, 9, 7, 5)$ | $256$ | $256 / 256$ | $256 / 256$ | $256 / 256$ | $0$ |
| $(2, 3)$ | $(10, 10, 8, 5)$ | $256$ | $256 / 256$ | $256 / 256$ | $256 / 256$ | $0$ |
| $(3, 1)$ | $(9, 9, 6, 5)$ | $256$ | $256 / 256$ | $256 / 256$ | $256 / 256$ | $0$ |
| $(3, 2)$ | $(10, 10, 7, 5)$ | $256$ | $256 / 256$ | $256 / 256$ | $256 / 256$ | $0$ |
| $(3, 3)$ | $(11, 11, 8, 5)$ | $256$ | $256 / 256$ | $256 / 256$ | $256 / 256$ | $0$ |
| **Total** | — | **$2,304$** | **$2,304 / 2,304$ ($100\%$)** | **$2,304 / 2,304$ ($100\%$)** | **$2,304 / 2,304$ ($100\%$)** | **$0$ ($0.00\%$)** |

In Experiment 3B, we audited $540$ corank-1 $\{\pm 1\}$-quadratic phase systems at $M \in \{7, 8\}$ across all nullvector weights $\operatorname{wt}(w_0) \in \{2, 4, 6, 7, 8\}$ ($60$ systems per family, $15$ non-zero directions $v \in \mathbb{F}_2^4 \setminus \{0\}$ per system = $8,100$ directional derivative tests):

| $M$ | $\operatorname{wt}(w_0)$ | Nullvector Pattern $w_0$ | Systems | Split Identity $I_0, I_1 = 0$ | $\sum w_l D_v q_l \equiv 0 \pmod 2$ | Min Non-Zero $\|I_1(x; v)\|$ | Weight-Drop Viol |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| $7$ | $2$ | $(1, -1, 0, 0, 0, 0, 0)$ | $60$ | $60 / 60$ | $60 / 60$ | $2$ | $0$ |
| $7$ | $4$ | $(1, 1, -1, -1, 0, 0, 0)$ | $60$ | $60 / 60$ | $60 / 60$ | $2$ | $0$ |
| $7$ | $6$ | $(1, 1, -1, 1, -1, -1, 0)$ | $60$ | $60 / 60$ | $60 / 60$ | $2$ | $0$ |
| $7$ | $7$ | $(2, -1, -1, -1, -1, 1, 1)$ | $60$ | $60 / 60$ | $60 / 60$ | $2$ | $0$ |
| $8$ | $2$ | $(1, -1, 0, 0, 0, 0, 0, 0)$ | $60$ | $60 / 60$ | $60 / 60$ | $2$ | $0$ |
| $8$ | $4$ | $(1, 1, -1, -1, 0, 0, 0, 0)$ | $60$ | $60 / 60$ | $60 / 60$ | $2$ | $0$ |
| $8$ | $6$ | $(1, 1, -1, 1, -1, -1, 0, 0)$ | $60$ | $60 / 60$ | $60 / 60$ | $2$ | $0$ |
| $8$ | $7$ | $(2, -1, -1, -1, -1, 1, 1, 0)$ | $60$ | $60 / 60$ | $60 / 60$ | $2$ | $0$ |
| $8$ | $8$ | $(1, 1, -1, 1, -1, 1, -1, -1)$ | $60$ | $60 / 60$ | $60 / 60$ | $2$ | $0$ |
| **Total** | — | — | **$540$** | **$540 / 540$ ($100\%$)** | **$540 / 540$ ($100\%$)** | **$2$** | **$0$ ($0.00\%$)** |

---

## 4. Experiment 4: Diagonal-Clifford Walsh Dicke Transform $F_{B,k}(z)$ & Pure-$CZ$ Full-Support Expectation Dichotomy (Agent 13, `S3566`–`S3567`)

### 4.1 Mathematical Formulation and Proof (`S3566`)

For any $B \in \mathrm{Sym}_n(\mathbb{F}_2)$ (and $B \in \mathrm{Alt}_n(\mathbb{F}_2) = \{B \in \mathrm{Sym}_n(\mathbb{F}_2) : B_{j,j} = 0 \ \forall j\}$), let $D_B |x\rangle = i^{q_B(x)} |x\rangle$ where $q_B(x) = \sum_{j=1}^n B_{j,j} x_j + 2 \sum_{1 \le j < \ell \le n} B_{j,\ell} x_j x_\ell \pmod 4$. For $1 \le k \le n$, define the unnormalized Diagonal-Clifford Walsh transform of the Dicke state $|D_k^n\rangle = \binom{n}{k}^{-1/2} \sum_{x \in \Lambda_k} |x\rangle$:
$$F_{B,k}(z) := 2^{n/2}\binom{n}{k}^{1/2}\langle z | H^{\otimes n}D_B | D_k^n\rangle = \bigl(H_u^{\otimes n} D_B \mathbf{1}_{\Lambda_k}\bigr)(z) = \sum_{x \in \Lambda_k} (-1)^{z \cdot x} i^{q_B(x)} \qquad (z \in \{0, 1\}^n).$$

**Proposition 4.1 (`S3566`: Exact Degree-$k$ Multilinear Expansion of $F_{B,k}(z)$ with Unit Top Monomials and Pure-$CZ$ Full-Support Expectation Dichotomy).**
1. **(Exact Degree-$k$ Multilinear Expansion over $\mathbb{Z}[i]$ and Unit-Modulus Top Monomials):**
   *For every $n \ge k \ge 1$ and every $B \in \mathrm{Sym}_n(\mathbb{F}_2)$, $F_{B,k}(z)$ expands uniquely in the multilinear monomial basis $\prod_{j \in S} z_j$ ($S \subseteq [n]$) on $\{0, 1\}^n$ as a polynomial of **exact degree $k$** over $\mathbb{Z}[i]$:*
   $$F_{B,k}(z) = \sum_{|S| \le k} (-2)^{|S|} C_{B,S} \prod_{j \in S} z_j, \qquad C_{B,S} := \sum_{\substack{x \in \Lambda_k \\ \operatorname{supp}(x) \supseteq S}} i^{q_B(x)} \in \mathbb{Z}[i].$$
   *Every multilinear coefficient with $|S| > k$ vanishes identically ($a_S(F_{B,k}) = 0$), and for **every** top-degree subset $S \in \binom{[n]}{k}$ ($|S| = k$), the unique $x \in \Lambda_k$ containing $S$ is $x = \mathbf{1}_S$, so*
   $$C_{B,S} = i^{q_B(\mathbf{1}_S)} \in \mu_4 = \{\pm 1, \pm i\}, \qquad a_S(F_{B,k}) = (-2)^k i^{q_B(\mathbf{1}_S)} \ne 0, \qquad \deg_{\mathbb{Z}[i]}(F_{B,k}) = k$$
   *(with $C_{B,S} = (-1)^{\sum_{j<\ell \in S} B_{j,\ell}} \in \{\pm 1\}$ whenever $B \in \mathrm{Alt}_n(\mathbb{F}_2)$).*
2. **(Pure-$CZ$ vs $\mathrm{Sym}_n(\mathbb{F}_2)$ Full-Support Expectation Dichotomy on Stabilizer States):**
   *Let $|s\rangle$ be any normalized $n$-qubit stabilizer state with phase-free Lagrangian subgroup $S_0 \le \overline{\mathcal{P}}_n$ ($|S_0| = 2^n$) and initial computational support codimension $t_0 = \operatorname{codim}(\operatorname{supp}(|s\rangle))$ ($2^{t_0} = |S_0 \cap \mathcal{Z}_n|$). Because $S_0$ is isotropic ($a \cdot b' + b \cdot a' \equiv 0 \pmod 2$ on $S_0$), the diagonal character*
   $$\chi_{\mathrm{diag}} : S_0 \longrightarrow \mathbb{F}_2, \qquad \chi_{\mathrm{diag}}([a, b]) := a \cdot b \pmod 2,$$
   *is an $\mathbb{F}_2$-linear homomorphism on $S_0$ that vanishes identically on $S_0 \cap \mathcal{Z}_n$. Consequently, whereas $\mathbb{E}_{B \sim \mathrm{Unif}(\mathrm{Sym}_n(\mathbb{F}_2))}[2^{t(H^{\otimes n}D_B|s\rangle)}] = 2 - 2^{t_0 - n} < 2$ (`S2322`), restricting to pure-$CZ$ circuits $B \sim \mathrm{Unif}(\mathrm{Alt}_n(\mathbb{F}_2))$ obeys the exact dichotomy:*
   $$\mathbb{E}_{B \sim \mathrm{Unif}(\mathrm{Alt}_n(\mathbb{F}_2))}\big[2^{t(H^{\otimes n}D_B|s\rangle)}\big] = 1 + 2^{1-n}\bigl|\{[a, b] \in S_0 \setminus \mathcal{Z}_n : a \cdot b = 0\}\bigr| = \begin{cases} 3 - 2^{t_0 + 1 - n} & \text{if } \chi_{\mathrm{diag}} \equiv 0 \text{ on } S_0 \text{ (Type I)}, \\ 2 - 2^{t_0 + 1 - n} & \text{if } \chi_{\mathrm{diag}} \not\equiv 0 \text{ on } S_0 \text{ (Type II)}. \end{cases}$$

*Proof.*
(1) Substituting $(-1)^{z \cdot x} = \prod_{j=1}^n (1 - 2 x_j z_j) = \sum_{S \subseteq [n]} (-2)^{|S|} (\prod_{j \in S} x_j)(\prod_{j \in S} z_j)$ into $F_{B,k}(z) = \sum_{x \in \Lambda_k} (-1)^{z \cdot x} i^{q_B(x)}$ and noting that $\prod_{j \in S} x_j = \mathbf{1}_{\operatorname{supp}(x) \supseteq S}$ yields $a_S(F_{B,k}) = (-2)^{|S|} \sum_{x \in \Lambda_k : \operatorname{supp}(x) \supseteq S} i^{q_B(x)}$. Since $|x| = k$ for all $x \in \Lambda_k$, the sum is empty when $|S| > k$, and has the single summand $x = \mathbf{1}_S$ when $|S| = k$, giving $C_{B,S} = i^{q_B(\mathbf{1}_S)} \in \mu_4$.

(2) For $[a, b], [a', b'] \in S_0$, isotropy of $S_0$ gives $a \cdot b' + b \cdot a' \equiv 0 \pmod 2$, so $(a+a')\cdot(b+b') \equiv a\cdot b + a'\cdot b' \pmod 2$, proving that $\chi_{\mathrm{diag}}$ is an $\mathbb{F}_2$-linear homomorphism on $S_0$ with $S_0 \cap \mathcal{Z}_n \le \ker(\chi_{\mathrm{diag}})$. For $a \ne 0$, the evaluation map $\mathrm{Alt}_n(\mathbb{F}_2) \to \mathbb{F}_2^n$, $B \mapsto Ba$, has image $a^\perp = \{b : a \cdot b = 0\}$ of dimension $n - 1$ (`S2321`), so $\Pr_{B \in \mathrm{Alt}_n}[Ba = b] = 2^{1-n} \mathbf{1}_{a \cdot b = 0}$. Summing over $[a, b] \in S_0$ gives $1 + 2^{1-n}|\ker(\chi_{\mathrm{diag}}) \setminus (S_0 \cap \mathcal{Z}_n)|$, where $|\ker(\chi_{\mathrm{diag}})| = 2^n$ if $\chi_{\mathrm{diag}} \equiv 0$ (giving $1 + 2^{1-n}(2^n - 2^{t_0}) = 3 - 2^{t_0+1-n}$) and $|\ker(\chi_{\mathrm{diag}})| = 2^{n-1}$ if $\chi_{\mathrm{diag}} \not\equiv 0$ (giving $1 + 2^{1-n}(2^{n-1} - 2^{t_0}) = 2 - 2^{t_0+1-n}$). $\blacksquare$

### 4.2 Exact Numerical Verification (`S3567`)

In Experiment 4A of `scripts/round32_krypton_audit.py`, we tested $3,600$ matrices $B \in \mathrm{Sym}_n(\mathbb{F}_2)$ and $B \in \mathrm{Alt}_n(\mathbb{F}_2)$ across $n \in \{5, 6, 7, 8\}$ and $k \in \{2, 3, 5\}$ ($68,200$ top-degree monomials $|S| = k$):

| $n$ | $k$ | $\mathrm{Sym}_n$ Tested | $\mathrm{Alt}_n$ Tested | $\binom{n}{k}$ | $\deg_{\mathbb{Z}[i]}(F_{B,k}) = k$ | $a_S = (-2)^{\|S\|} C_{B,S}$ | $\|S\|=k$: $C_{B,S} = i^{q_B(\mathbf{1}_S)} \in \mu_4$ | Violations |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| $5$ | $2$ | $200$ | $200$ | $10$ | $400 / 400$ | $400 / 400$ | $400 / 400$ | $0$ |
| $5$ | $3$ | $200$ | $200$ | $10$ | $400 / 400$ | $400 / 400$ | $400 / 400$ | $0$ |
| $5$ | $5$ | $200$ | $200$ | $1$ | $400 / 400$ | $400 / 400$ | $400 / 400$ | $0$ |
| $6$ | $2$ | $200$ | $200$ | $15$ | $400 / 400$ | $400 / 400$ | $400 / 400$ | $0$ |
| $6$ | $3$ | $200$ | $200$ | $20$ | $400 / 400$ | $400 / 400$ | $400 / 400$ | $0$ |
| $6$ | $5$ | $200$ | $200$ | $6$ | $400 / 400$ | $400 / 400$ | $400 / 400$ | $0$ |
| $7$ | $2$ | $100$ | $100$ | $21$ | $200 / 200$ | $200 / 200$ | $200 / 200$ | $0$ |
| $7$ | $3$ | $100$ | $100$ | $35$ | $200 / 200$ | $200 / 200$ | $200 / 200$ | $0$ |
| $7$ | $5$ | $100$ | $100$ | $21$ | $200 / 200$ | $200 / 200$ | $200 / 200$ | $0$ |
| $8$ | $2$ | $100$ | $100$ | $28$ | $200 / 200$ | $200 / 200$ | $200 / 200$ | $0$ |
| $8$ | $3$ | $100$ | $100$ | $56$ | $200 / 200$ | $200 / 200$ | $200 / 200$ | $0$ |
| $8$ | $5$ | $100$ | $100$ | $56$ | $200 / 200$ | $200 / 200$ | $200 / 200$ | $0$ |
| **Total** | — | **$1,800$** | **$1,800$** | — | **$3,600 / 3,600$ ($100\%$)** | **$3,600 / 3,600$ ($100\%$)** | **$3,600 / 3,600$ ($100\%$)** | **$0$ ($0.00\%$)** |

In Experiment 4B, we audited $32$ stabilizer state configurations across $n \in \{5, 6, 7, 8\}$, $t_0 \in \{0, 1, 2, n-1\}$, and Types I/II:

| $n$ | $t_0$ | State Type $\chi_{\mathrm{diag}}$ | $\mathbb{E}_{\mathrm{Sym}_n}[2^t]$ Exact | $\mathbb{E}_{\mathrm{Sym}_n}[2^t]$ Obs | $\mathbb{E}_{\mathrm{Alt}_n}[2^t]$ Exact | $\mathbb{E}_{\mathrm{Alt}_n}[2^t]$ Obs | $\min_{B \in \mathrm{Alt}_n} 2^t$ | Viol |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| $5$ | $0$ | Type I ($a \cdot b \equiv 0$) | $1.968750$ | $1.968750$ | $2.937500$ | $2.937500$ | $2$ | $0$ |
| $5$ | $0$ | Type II ($a \cdot b \not\equiv 0$) | $1.968750$ | $1.968750$ | $1.937500$ | $1.937500$ | $1$ | $0$ |
| $5$ | $1$ | Type I ($a \cdot b \equiv 0$) | $1.937500$ | $1.937500$ | $2.875000$ | $2.875000$ | $1$ | $0$ |
| $5$ | $1$ | Type II ($a \cdot b \not\equiv 0$) | $1.937500$ | $1.937500$ | $1.875000$ | $1.875000$ | $1$ | $0$ |
| $6$ | $0$ | Type I ($a \cdot b \equiv 0$) | $1.984375$ | $1.984375$ | $2.968750$ | $2.968750$ | $1$ | $0$ |
| $6$ | $0$ | Type II ($a \cdot b \not\equiv 0$) | $1.984375$ | $1.984375$ | $1.968750$ | $1.968750$ | $1$ | $0$ |
| $7$ | $0$ | Type I ($a \cdot b \equiv 0$) | $1.992188$ | $1.992188$ | $2.984375$ | $2.984375$ | $2$ | $0$ |
| $7$ | $0$ | Type II ($a \cdot b \not\equiv 0$) | $1.992188$ | $1.992188$ | $1.984375$ | $1.984375$ | $1$ | $0$ |
| $8$ | $0$ | Type I ($a \cdot b \equiv 0$) | $1.996094$ | $1.996094$ | $2.992188$ | $2.992188$ | $1$ | $0$ |
| $8$ | $0$ | Type II ($a \cdot b \not\equiv 0$) | $1.996094$ | $1.996094$ | $1.992188$ | $1.992188$ | $1$ | $0$ |
| **Total (all $t_0$)** | — | — | — | — | — | — | — | **$0 / 32$ ($0.00\%$)** |

---

## 5. Proposed Ledger Cards (`attacks/round32-krypton/cards-16/`)

| Card ID | Kind | Status | Priority | Title |
| :--- | :--- | :--- | :--- | :--- |
| `S3560` | `lemma` | `proved` | `high` | Ambient relative-phase subflat zero-crosstalk identity and low-hull gap elimination for 4-cells and general m |
| `S3561` | `computation` | `proved` | `normal` | Numerical verification of ambient relative-phase subflat zero-crosstalk identity for 3-cells and 4-cells on n = 7..10 |
| `S3562` | `lemma` | `proved` | `high` | Intersection-level three-regime shared non-free coordinate pinning and in-layer anchor-difference nullvector law |
| `S3563` | `computation` | `proved` | `normal` | Numerical verification of intersection-level three-regime coordinate pinning and anchor-difference nullvector law |
| `S3564` | `lemma` | `proved` | `high` | Exact 4-term unit-pivot shift on Type 2+1+1 4-cells and directional-derivative annihilation of corank-1 relations |
| `S3565` | `computation` | `proved` | `normal` | Numerical verification of 4-term unit-pivot 4-cell shift and corank-1 directional-derivative annihilation at M = 7, 8 |
| `S3566` | `proposition` | `proved` | `high` | Exact degree-k multilinear expansion of diagonal-Clifford Walsh Dicke transform and pure-CZ expectation dichotomy |
| `S3567` | `computation` | `proved` | `normal` | Numerical verification of diagonal-Clifford Walsh Dicke degree-k expansion and pure-CZ full-support expectation law |
