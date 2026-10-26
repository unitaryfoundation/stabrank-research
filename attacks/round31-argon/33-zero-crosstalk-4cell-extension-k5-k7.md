# Round 31 (Branch `argon`, Wave 3) — Agent 33: Zero-Crosstalk 4-Cell and General-$m$-Cell Residual Pruning ($m \le 8$), Congruence-Class Domino Absorption, and Fixed-$k$ Dicke Slicing at $k \in \{3, 5, 7\}$

**Author:** Agent 33 (Round 31, Wave 3, branch `argon`)  
**Date:** 2026-10-22  
**Assigned ID Block:** `S2940`–`S2959` (20 proposed cards in `attacks/round31-argon/cards-33/`)  
**Status:** Complete — 20 new proved cards (`S2940`–`S2959`). No direct edits to `ledger/`.

---

## 0. Executive Summary & Core Breakthroughs

In Wave 2 of Round 31, two major breakthroughs reshaped the fixed-$k$ Dicke lower-bound program (`S0351` at $k=3$, `S0045` at $k=5$, `S0622` $\implies$ `S0023`):
- **Agent 26 (`S2800`–`S2805`):** Proved **Zero-Crosstalk High-3-Cell Residual Pruning (`S2802`)**, showing that on every realized deep 3-cell $T \in \binom{H_{\mathrm{deep}}}{3}$ off $U_{\le T_*}$, partitioning $\Omega_T^\circ = C_T^{\mathrm{deep}} \setminus U_{\le T_*}$ into its $\le 2$ relative linear-parity fibres $\Omega_{T,0}^\circ, \Omega_{T,1}^\circ$ makes all three phases real up to a common $\mu_4$ unit on their affine hulls $F_*(T,a) = \mathrm{aff}_{\mathbb{F}_2}(\Omega_{T,a}^\circ) \subseteq A_{T,a} \subseteq A_T$, and that distinct 3-cell pairs $(T,a) \ne (T',a')$ have **strictly disjoint supports outside $\mathrm{Ov}_4(H_{\mathrm{deep}})$** and **zero leakage onto $\mathbb{F}_2^n \setminus \mathrm{Ov}_3(H_{\mathrm{deep}})$**. Consequently, all high-dimension 3-cell parity hulls ($\dim F_*(T,a) > T_*$) are eliminated at **zero closure cost** without any $\binom{M}{2}$ or $\binom{M}{3}$ blowup of $T_*$.
- **Agent 31 (`S2900`–`S2906`):** Proved the **Single-Flat Log Law (`S2107`) at $M = 7, 8$** ($a_{\max}(V) \le 6 = 2\lceil\log_2 M\rceil$) via mod-2 fibre real-rank reduction (`S2902`, `S2904`) and upgraded the punctured-cell L2 Kraft/density thresholds and $V^{\mathrm{acell}}$ closure to multiplicity $\mu_0 = 8$ (`S2905`, `S2906`).

In this Wave 3 report, we extend `S2802`–`S2805` from 3-cells ($\mathrm{Ov}_3 \setminus \mathrm{Ov}_4$) to **4-cells ($\mathrm{Ov}_4 \setminus \mathrm{Ov}_5$) and general $m$-cells ($3 \le m \le \mu_0$, $\mu_0 \le 8$ and arbitrary $\mu_0$)**, and combine this extension with `S2900`–`S2906` and `S2620`–`S2624` at fixed $k \in \{3, 5, 7\}$:

1. **Functorial Containment & Horizontal Zero-Crosstalk Law for Relative Affine-Phase Subflats Across General $m$ (`S2940`, §1):**
   For any $T \in \binom{H_{\mathrm{deep}}}{m}$ ($m \ge 2$) and relative linear-parity vector $a \in W_T \le \mathbb{F}_2^T / \mathbb{F}_2 \mathbf{1}_T$, let $A_{T,a} := \{x \in A_T : \lambda_l(x) - \lambda_{l'}(x) \equiv a_l - a_{l'} \pmod 2 \ \forall l,l' \in T\}$ and $F_*(T,a) := \mathrm{aff}_{\mathbb{F}_2}(\Omega_{T,a}^\circ) \subseteq A_{T,a} \subseteq A_T$. We prove three exact structural properties:
   - **(Zero Downward Leakage):** $F_*(T,a) \subseteq A_{T,a} \subseteq A_T \subseteq \mathrm{Ov}_m(H_{\mathrm{deep}})$, so $F_*(T,a) \cap (\mathbb{F}_2^n \setminus \mathrm{Ov}_m(H_{\mathrm{deep}})) = \emptyset$.
   - **(Strict Horizontal Zero-Crosstalk Outside $\mathrm{Ov}_{m+1}(H_{\mathrm{deep}})$):** For any two distinct pairs $(T,a) \ne (T',a')$ with $|T| = |T'| = m$: if $T \ne T'$, then $|T \cup T'| \ge m + 1$ so $F_*(T,a) \cap F_*(T',a') \subseteq A_T \cap A_{T'} = A_{T \cup T'} \subseteq \mathrm{Ov}_{m+1}(H_{\mathrm{deep}})$; if $T = T'$ and $a \ne a'$, then $F_*(T,a) \cap F_*(T,a') \subseteq A_{T,a} \cap A_{T,a'} = \emptyset$.
   - **(Exact Functorial Vertical Containment for $S \subset T$):** For any subset $S \subset T$ ($2 \le |S| < m$) and $b \in W_S$: if $b = a|_S$ then $F_*(T,a) \subseteq A_{T,a} \subseteq A_{S, a|_S}$ identically; if $b \ne a|_S$ then $A_{T,a} \cap A_{S,b} = \emptyset$; and for any $S \not\subseteq T$ ($|S| \le m$), $A_{T,a} \cap A_{S,b} \subseteq A_{T \cup S} \subseteq \mathrm{Ov}_{m+1}(H_{\mathrm{deep}})$.

2. **Zero-Crosstalk High-4-Cell Elimination on $\mathrm{Ov}_4 \setminus \mathrm{Ov}_5$ and Inductive Telescoping Elimination up to $\mu_0 = 8$ (`S2941`, `S2942`, §2):**
   - **At $m = 4$ (`S2941`):** On every realized deep 4-cell parity fibre $\Omega_{T,a}^\circ$ ($|T| = 4$), all 4 restricted phases on $F_*(T,a)$ are real up to constant $\mu_4$ units, so $t_{\mathrm{deep}}|_{\Omega_{T,a}^\circ}$ is represented on $F_*(T,a)$ by $\sum_{l \in T} f_{l,T,a}\tau_l$ with $f_{l,T,a} \in \varpi^{-(e_{\mathrm{sh}}+4)} R$ (`S0425`, $s_{\mathbb{R}}(4) = 4$), and $f_{l,T,a} \in \varpi^{-(e_{\mathrm{sh}}+2)} R$ whenever $\rho_{T,a} \le 3$ or $N_{\Omega_{T,a}^\circ}^{\mathbb{R}}$ is non-$H_4$ (`S2464`). By `S2940`, the high-dimension 4-cell corrections $\{\tilde{h}_{T,a}\}_{|T|=4, \dim F_*(T,a) > T_*^{(4)}}$ have zero crosstalk outside $\mathrm{Ov}_5(H_{\mathrm{deep}})$ and are annihilated by `S0052` at **zero closure cost**, with zero $\binom{M}{4}$ inflation of $T_*^{(4)}$.
   - **Inductive Telescoping Cascade across $3 \le m \le \mu_0 \le 8$ (`S2942`):** Using `S2940(3)` ($A_{T,a} \subseteq A_{S, a|_S}$ for $S \subset T$), we construct a recursive telescoping high web $\widetilde{G}_H^{(2, [3,\mu_0]\text{-hi})}$ supported purely on flats of dimension $> T_*(\mu_0)$ that agrees with $\mathbf{1}_{\Lambda_k}$ on **all** high-dimension $m$-cells ($\dim F_*(T,a) > T_*(\mu_0)$) across **all** $3 \le m \le \mu_0$. Because $v_\varpi$ is a non-Archimedean valuation ($\varpi^{-e_*} R$ is closed under addition/subtraction!), recursive subtraction of lower-level high-cell corrections incurs **zero $\varpi$-adic dilution**, achieving depth $e_*(\mu_0) = e_{\mathrm{sh}} + \bar{e}_{\mathrm{acell}}(\mu_0)$ and **saving a full factor of $\varpi^2 = 2i$** over `S2624`!

3. **Universal Parity-Fibre Cap $\le 4$ on Deep 4-Cells and $\delta_{13} \ge 3$ Extinction of Coherent $(2+1+1)$ 4-Cells (`S2943`, §3):**
   Combining `S2344(1)` and `S2683`, we prove that **every** realized deep 4-cell $T \in \binom{H_{\mathrm{deep}}}{4}$ with $e_1 \ge e_{\mathrm{sh}} + 3$ satisfies at least one affine linear parity equation on $F_*(T)$ ($\sum_{j=1}^4 \tilde{\lambda}_{l_j} \equiv 0 \pmod 2$ in Type $(4)$, and $\tilde{\lambda}_{l_1} - \tilde{\lambda}_{l_2} \equiv 0 \pmod 2$ in Types $(2+2)$ and $(2+1+1)$), capping the number of realized parity hulls $F_*(T,a)$ at **$\le 4$** (instead of $2^{4-1} = 8$), and at **$\le 2$** in Type $(2+2)$ with $\delta \ge 2$ and $l_1 \equiv_{\mathrm{sh}} l_2$. Moreover, any Type $(2+1+1)$ 4-cell ($e_1 = e_2 > e_3 > e_4 \ge e_{\mathrm{sh}} + 1$) with $e_1 - e_3 \ge 3$ and $c_{l_1} - c_{l_2} \in \varpi^{-e_{\mathrm{sh}}} R$ has $\Omega_T^\circ = \emptyset$ identically!

4. **General-$m$ Affine-Hull Codimension-2 Puncture Law, Parity-Hull Degree $2(m-1)$ Collapse, and Sharpened Downward Induction (`S2944`, `S2945`, `S2946`, §4):**
   - **General-$m$ Codimension-2 & Multiplicity-Kraft Law (`S2944`):** On every realized $m$-cell parity hull $F_*(T,a)$ ($m \ge 2$), every non-empty puncture $F_*(T,a) \cap A_l$ ($l \notin T$) has codimension $\ge 2$, and the active deep punctures satisfy $\sum_{l \in H_{\mathrm{deep}}\setminus T} 2^{-\mathrm{codim}_F(B_l \cap F)} = \frac{1}{|F|}\sum_{x \in F \cap \mathrm{Ov}_{m+1}(H_{\mathrm{deep}})}(|T_{\mathrm{deep}}(x)| - m)$. In the Overlap-$(m+1)$-Clean regime ($F_*(T,a) \cap \mathrm{Ov}_{m+2}(H_{\mathrm{deep}}) = \emptyset$), all deep punctures are pairwise disjoint in $F_*(T,a)$ with at most $3$ punctures of codimension $2$.
   - **Parity-Hull Reed–Muller Degree $\le 2(m-1)$ Collapse (`S2945`):** Because $r_{\lambda, \mathrm{rel}}(T, F_*(T,a)) = 0$ identically on $F_*(T,a)$, `S2620(1)` reduces the Reed–Muller degree of $P_T^{\ne 0}|_{F_*(T,a)}$ from $3(m-1)$ to **$2(\rho_T(F_*(T,a)) - 1) \le 2(m-1)$** (and to **$2(m-2)$** under leader anti-alignment $\tau_{l_2} = \pm \zeta_{12}\tau_{l_1}$, giving degree $\le 4$ on 4-cells and $\le 2$ on 2-pair anti-aligned 4-cells!).
   - **Sharpened $2(m-1)$-Step Downward Induction (`S2946`):** Replaces the $3(m-1)$ step size in `S2622(2)` by $2(m-1)$ on parity hulls $F_*(T,a)$ for all $\mu_0 \ge 2$.

5. **Hierarchical Pair/Triple Absorption of Low 4-Cells, Odd-Parity Hyperplane $\mathrm{Ov}_5$ Forcing, and General-$m$ Jump-Cell Slicing (`S2947`, `S2948`, `S2949`, §5):**
   Extends `S2803` and `S2804` to 4-cells and general $m$-cells: low-dimension pairs ($\dim A_{12} \le d_2^*$) simultaneously absorb all 3-cells and 4-cells containing $\{l_1, l_2\}$ ($\binom{M}{4} + \binom{M}{3} \to \binom{M}{2}$); low-dimension triples ($\dim A_{123} \le d_3^*$) absorb all 4-cells containing $\{l_1, l_2, l_3\}$ ($\binom{M}{4} \to \binom{M}{3}$); and inside high-dimension triples ($\dim A_{123} > d_3^*$), all low-dimension 4-cells have Kraft sum $\le 2^{-4}$.

6. **Integration of `S2902`–`S2905` ($\mu_0 = 8$ Single-Flat / Punctured-Cell Ceilings), Isotropic-Coset Pruning, and Congruence-Class Domino Absorption (`S2950`, `S2951`, `S2952`, `S2953`, §6):**
   - Integrates `S2902`–`S2905` directly into zero-crosstalk pruning at $m \in \{6, 7, 8\}$ (`S2950`) and proves isotropic-coset zero-crosstalk pruning at depth $e_{\mathrm{sh}} + 2\lceil\log_2 \mu_0\rceil$ for all $\mu_0$ (`S2951`).
   - **Congruence-Class Pair-Web Upgrade & Domino Cascade (`S2952`, `S2953`):** Picking one root $l_0(\mathcal{C})$ per congruence class of $c_l \pmod{\varpi^{-e_{\mathrm{sh}}} R}$ in `S2343` ensures $\tilde{c}_l - \tilde{c}_{l'} = c_l - c_{l'}$ for **every** pair with $c_l - c_{l'} \in \varpi^{-e_{\mathrm{sh}}} R$. Consequently, on **every** Type $(2+2)$ 4-cell with $\delta \ge 2$ and $l_1 \equiv_{\mathrm{sh}} l_2$ (and every tiered $2m$-cell $e_{2j-1} = e_{2j} \ge e_{2j+1} + 2$), `S2683(3b)` forces $\tau_{l_{2j}} = -\tau_{l_{2j-1}}$ and $l_{2j-1} \equiv_{\mathrm{sh}} l_{2j}$ for all $j$, so the 1-flat pair-web $\widetilde{G}_H^{(2)}$ **already equals $\mathbf{1}_{\Lambda_k}$ identically on $\Omega_T^\circ$ with ZERO 4-cell pieces added (eliminating both high-dimension AND low-dimension such 4-cells for free!)**.

7. **Master Fixed-$k$ Layer Slicing Syntheses at $k = 5$ (`S2954`), $k = 7$ (`S2955`), and $k = 3$ (`S2956`), Plus Spanning-Tree Branching Cap (`S2957`), Hybrid Pruning (`S2958`), and Verification (`S2959`, §7–§8):**
   - At **$k = 7$ (`S2955`)**: $\binom{n}{7} = \Theta(n^7)$ and $D_7(T_*) = \Theta((\log n)^3)$, so even the uncollapsed cubic low-3-cell bound $2\binom{M}{3} D_7(T_*(3))$ off $\mathrm{Ov}_4$ (or low-triple-collapsed 4-cell bound off $\mathrm{Ov}_5$) gives $\chi(D^n_7) = \Omega_\delta(n^{7/3}/\log n) \gg n^2$ (`S0622` $\implies$ `S0023`)!

---

## 1. Functorial Containment and Disjointness Law for Relative Affine-Phase Subflats Across General $m$ (`S2940`) {#sec-1}

Let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ on $\mathbb{F}_2^n$ ($n \ge k \ge 2$, $c_l \in K = \mathbb{Q}(i)$, $\tau_l(x) = \kappa_l i^{\lambda_l(x)}(-1)^{q_l(x)} \in \mu_4$). Let $R = \mathbb{Z}_{(2)}[i]$ with uniformizer $\varpi = 1+i$ ($\varpi^2 = 2i$). Fix a dimension threshold $T_* \ge k$ and shallow cutoff $e_{\mathrm{sh}} \ge 0$, and set
$$L := \{l \in [M] : \dim A_l \le T_*\}, \qquad H := \{l \in [M] : \dim A_l > T_*\}, \qquad U_{\le T_*} := \bigcup_{l \in L} A_l,$$
$$H_{\mathrm{sh}} := \{l \in H : v_\varpi(c_l) \ge -e_{\mathrm{sh}}\}, \qquad H_{\mathrm{deep}} := \{l \in H : v_\varpi(c_l) \le -e_{\mathrm{sh}} - 1\}.$$

For any subset $T \subseteq H_{\mathrm{deep}}$ of cardinality $|T| = m \ge 2$ with $A_T := \bigcap_{l \in T} A_l \ne \emptyset$, let $C_T^{\mathrm{deep}} := A_T \setminus \bigcup_{l \in H_{\mathrm{deep}} \setminus T} A_l$ be the deep $m$-cell of $T$, and let $\Omega_T^\circ := C_T^{\mathrm{deep}} \setminus U_{\le T_*}$ (or $C_T^{\mathrm{deep}} \cap (\Lambda_k \setminus (U_{\le T_*} \cup \{0^n\}))$ when restricting to in-layer points). Let $W_T := \mathbb{F}_2^T / \mathbb{F}_2 \mathbf{1}_T \cong \mathbb{F}_2^{m-1}$ be the space of relative mod-2 parity vectors on $T$, and let $\Lambda_T^{\mathrm{rel}} : A_T \to W_T$ be the $\mathbb{F}_2$-affine linear map defined by $(\Lambda_T^{\mathrm{rel}}(x))_l := \lambda_l(x) \bmod 2 \pmod{\mathbb{F}_2 \mathbf{1}_T}$ (equivalently, fixing $l_1 \in T$, $(\lambda_l(x) - \lambda_{l_1}(x) \bmod 2)_{l \in T \setminus \{l_1\}}$). For each $a \in W_T$, define the **relative affine-phase subflat** $A_{T,a}$, the **parity fibre** $\Omega_{T,a}^\circ$, and the **parity-fibre affine hull** $F_*(T,a)$ by:
$$A_{T,a} := (\Lambda_T^{\mathrm{rel}})^{-1}(a) = \big\{x \in A_T : \lambda_l(x) - \lambda_{l'}(x) \equiv a_l - a_{l'} \pmod 2 \ \ \forall l, l' \in T\big\},$$
$$\Omega_{T,a}^\circ := \Omega_T^\circ \cap A_{T,a}, \qquad F_*(T,a) := \mathrm{aff}_{\mathbb{F}_2}(\Omega_{T,a}^\circ) \subseteq A_{T,a} \subseteq A_T.$$
For any subset $S \subseteq T$ ($|S| \ge 2$) and $a \in W_T$, let $a|_S \in W_S = \mathbb{F}_2^S / \mathbb{F}_2 \mathbf{1}_S$ denote the coordinate restriction of $a$ to $S$.

### Lemma 1.1 (`S2940`: Functorial Containment and Disjointness Law for Relative Affine-Phase Subflats and Hulls) {#lem-11}

For every integer $m \ge 2$ and every $T \in \binom{H_{\mathrm{deep}}}{m}$, $a \in W_T$:

1. **(Zero Downward Leakage to Multiplicity $< m$):**
   We have $\Omega_{T,a}^\circ \subseteq F_*(T,a) \subseteq A_{T,a} \subseteq A_T \subseteq \mathrm{Ov}_m(H_{\mathrm{deep}})$, so
   $$F_*(T,a) \cap \big(\mathbb{F}_2^n \setminus \mathrm{Ov}_m(H_{\mathrm{deep}})\big) = A_{T,a} \cap \big(\mathbb{F}_2^n \setminus \mathrm{Ov}_m(H_{\mathrm{deep}})\big) = \emptyset.$$
   In particular, any function supported on $F_*(T,a)$ or $A_{T,a}$ vanishes identically on all deep cells of multiplicity $< m$.

2. **(Strict Horizontal Zero-Crosstalk Outside $\mathrm{Ov}_{m+1}(H_{\mathrm{deep}})$):**
   For any two distinct pairs $(T, a) \ne (T', a')$ with $T, T' \in \binom{H_{\mathrm{deep}}}{m}$ ($|T| = |T'| = m$) and $a \in W_T$, $a' \in W_{T'}$:
   - If $T \ne T'$, then $|T \cup T'| \ge m + 1$, so
     $$F_*(T,a) \cap F_*(T',a') \subseteq A_{T,a} \cap A_{T',a'} \subseteq A_T \cap A_{T'} = A_{T \cup T'} \subseteq \mathrm{Ov}_{m+1}(H_{\mathrm{deep}}).$$
   - If $T = T'$ and $a \ne a'$, then $A_{T,a} \cap A_{T,a'} = \emptyset$, so
     $$F_*(T,a) \cap F_*(T,a') = \emptyset \qquad \text{everywhere on } \mathbb{F}_2^n.$$
   Consequently, the affine flats $\{A_{T,a}\}_{|T|=m, a \in W_T}$ (and $\{F_*(T,a)\}_{|T|=m, a \in W_T}$) are **pairwise disjoint on $\mathbb{F}_2^n \setminus \mathrm{Ov}_{m+1}(H_{\mathrm{deep}})$**, and each point $x \in \mathrm{Ov}_m(H_{\mathrm{deep}}) \setminus \mathrm{Ov}_{m+1}(H_{\mathrm{deep}})$ belongs to $A_{T,a}$ for the **unique** pair $(T, a) = (T_{\mathrm{deep}}(x), \Lambda_{T_{\mathrm{deep}}(x)}^{\mathrm{rel}}(x))$.

3. **(Exact Functorial Vertical Containment Across Levels $2 \le |S| \le |T| = m$):**
   For any $S \subseteq H_{\mathrm{deep}}$ with $2 \le |S| \le m$ and any $b \in W_S$:
   - **(a) Compatible Subset ($S \subseteq T$ and $b = a|_S$):** Every $x \in A_{T,a}$ satisfies $x \in A_T \subseteq A_S$ and $\lambda_l(x) - \lambda_{l'}(x) \equiv a_l - a_{l'} = b_l - b_{l'} \pmod 2$ for all $l, l' \in S$, so
     $$F_*(T,a) \subseteq A_{T,a} \subseteq A_{S, a|_S} \qquad \text{and} \qquad \mathbf{1}_{A_{S, a|_S}}\big|_{A_{T,a}} \equiv 1.$$
   - **(b) Incompatible Parity on a Subset ($S \subseteq T$ and $b \ne a|_S$):** We have $A_{T,a} \cap A_{S,b} = \emptyset$, so $\mathbf{1}_{A_{S,b}}|_{A_{T,a}} \equiv 0$.
   - **(c) Non-Subset ($S \not\subseteq T$):** Since $S \setminus T \ne \emptyset$, we have $|T \cup S| \ge m + 1$, so
     $$A_{T,a} \cap A_{S,b} \subseteq A_T \cap A_S = A_{T \cup S} \subseteq \mathrm{Ov}_{m+1}(H_{\mathrm{deep}}), \qquad \text{and} \qquad \mathbf{1}_{A_{S,b}}\big|_{A_{T,a} \setminus \mathrm{Ov}_{m+1}(H_{\mathrm{deep}})} \equiv 0.$$

4. **(Real-Phase Reduction on $A_{T,a}$ and $F_*(T,a)$):**
   On each non-empty $A_{T,a}$ (and hence on $F_*(T,a) \subseteq A_{T,a}$), fixing any basepoint $x_a \in F_*(T,a)$ and reference piece $l_1 \in T$, for every $l \in T$ we have $\tau_l(x) = \eta_{l,T,a} \tau_{l_1}(x) (-1)^{\tilde{q}_{l,a}(x)}$ where $\eta_{l,T,a} = \overline{\tau_{l_1}(x_a)}\tau_l(x_a) \in \mu_4$ is a constant scalar and $\tilde{q}_{l,a}(x) = (q_l(x) - q_{l_1}(x)) \oplus (q_l(x_a) - q_{l_1}(x_a)) \oplus (\lambda_l(x) - \lambda_{l_1}(x) - a_l + a_{l_1})/2$ is a degree-$\le 2$ boolean polynomial on $A_{T,a}$.

*Proof.*
(1) Since $\Lambda_T^{\mathrm{rel}} : A_T \to W_T$ is an $\mathbb{F}_2$-affine linear map, each fibre $A_{T,a} = (\Lambda_T^{\mathrm{rel}})^{-1}(a)$ is an affine subflat of $A_T$. Since $\Omega_{T,a}^\circ \subseteq A_{T,a}$ and $A_{T,a}$ is an affine flat, $F_*(T,a) = \mathrm{aff}_{\mathbb{F}_2}(\Omega_{T,a}^\circ) \subseteq A_{T,a} \subseteq A_T = \bigcap_{l \in T} A_l \subseteq \mathrm{Ov}_m(H_{\mathrm{deep}})$ as $|T| = m$.
(2) If $T, T' \in \binom{H_{\mathrm{deep}}}{m}$ with $T \ne T'$, then $|T \cup T'| \ge m + 1$, so any $x \in A_T \cap A_{T'} = \bigcap_{l \in T \cup T'} A_l$ lies in at least $m+1$ flats of $H_{\mathrm{deep}}$, hence in $\mathrm{Ov}_{m+1}(H_{\mathrm{deep}})$. If $T = T'$ and $a \ne a'$, then $(\Lambda_T^{\mathrm{rel}})^{-1}(a) \cap (\Lambda_T^{\mathrm{rel}})^{-1}(a') = \emptyset$.
(3) In (a), $S \subseteq T \implies A_T \subseteq A_S$, and the restriction of $\Lambda_T^{\mathrm{rel}}$ to $S$ is $\Lambda_S^{\mathrm{rel}}|_{A_T}$, so $\Lambda_T^{\mathrm{rel}}(x) = a \implies \Lambda_S^{\mathrm{rel}}(x) = a|_S = b$. In (b), $\Lambda_S^{\mathrm{rel}}(x) = a|_S \ne b$ for all $x \in A_{T,a}$, so $A_{T,a} \cap A_{S,b} = \emptyset$. In (c), $S \not\subseteq T \implies |T \cup S| \ge |T| + 1 = m + 1$, so $A_T \cap A_S = A_{T \cup S} \subseteq \mathrm{Ov}_{m+1}(H_{\mathrm{deep}})$.
(4) On $A_{T,a}$, $\lambda_l(x) - \lambda_{l_1}(x) \equiv \lambda_l(x_a) - \lambda_{l_1}(x_a) \pmod 2$, so $(\lambda_l(x) - \lambda_{l_1}(x)) - (\lambda_l(x_a) - \lambda_{l_1}(x_a)) \in 2\mathbb{Z}$ is twice an $\mathbb{F}_2$-linear form on $A_{T,a}$, making $i^{\lambda_l(x) - \lambda_{l_1}(x)} = i^{\lambda_l(x_a) - \lambda_{l_1}(x_a)} (-1)^{\ell_{l,a}(x)}$ (`S2462`, `S2900`). $\blacksquare$

---

## 2. Zero-Crosstalk High-4-Cell Elimination (`S2941`) and Inductive Telescoping Elimination from $m = 3$ to $\mu_0 = 8$ (`S2942`) {#sec-2}

We now apply Lemma 1.1 (`S2940`) first at $m = 4$ (on $\mathrm{Ov}_4(H_{\mathrm{deep}}) \setminus \mathrm{Ov}_5(H_{\mathrm{deep}})$) and then inductively across all $m = 3, 4, \dots, \mu_0$ ($\mu_0 \le 8$).

### Theorem 2.1 (`S2941`: Zero-Crosstalk 4-Cell Residual Pruning and Elimination of High-Dimension Deep 4-Cells on $\mathrm{Ov}_4 \setminus \mathrm{Ov}_5$) {#thm-21}

Let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ on $\mathbb{F}_2^n$ ($n \ge k \ge 2$), fix $e_{\mathrm{sh}} \ge 0$ and a dimension threshold $T_*^{(4)} \ge k$, and define $L, H, U_{\le T_*^{(4)}}, H_{\mathrm{sh}}, H_{\mathrm{deep}}$ at cutoff $T_*^{(4)}$. For each realized deep 4-cell $T \in \binom{H_{\mathrm{deep}}}{4}$ ($\Omega_T^\circ = C_T^{\mathrm{deep}} \setminus U_{\le T_*^{(4)}} \ne \emptyset$) and each $a \in W_T$ with $\Omega_{T,a}^\circ \ne \emptyset$, let $F_*(T,a) = \mathrm{aff}_{\mathbb{F}_2}(\Omega_{T,a}^\circ) \subseteq A_{T,a} \subseteq A_T$. Define the **residual low-dimension 4-cell locus**
$$\mathrm{Ov}_4^{\mathrm{lo}}(H_{\mathrm{deep}}, T_*^{(4)}) \setminus U_{\le T_*^{(4)}} := \bigsqcup_{T \in \binom{H_{\mathrm{deep}}}{4}} \ \bigsqcup_{\substack{a \in W_T \\ \dim F_*(T,a) \le T_*^{(4)}}} \Omega_{T,a}^\circ \ \subseteq \ \bigcup_{\substack{T \in \binom{H_{\mathrm{deep}}}{4},\, a \in W_T \\ \Omega_{T,a}^\circ \ne \emptyset,\, \dim F_*(T,a) \le T_*^{(4)}}} F_*(T,a).$$
Then:

1. **(Local Real-Phase Replacement on $F_*(T,a)$ at Depth $\le e_{\mathrm{sh}} + 4$, and $\le e_{\mathrm{sh}} + 2$ on Rank-$\le 3$ / Non-$H_4$ Fibres):**
   For every $T \in \binom{H_{\mathrm{deep}}}{4}$ and $a \in W_T$ with $\Omega_{T,a}^\circ \ne \emptyset$, let $\rho_{T,a} := \mathrm{rank}(N_{\Omega_{T,a}^\circ}) \le 4$. By Lemma 1.1(4) (`S2940`), `S0425`, `S2260`, and `S2462(2)`, there exist replacement coefficients $(f_{l,T,a})_{l \in T}$ satisfying
   $$f_{l,T,a} \in \varpi^{-(e_{\mathrm{sh}} + s_{\mathbb{R}}(\rho_{T,a}))} R \subseteq \varpi^{-(e_{\mathrm{sh}} + 4)} R \qquad \forall l \in T,$$
   such that $\sum_{l \in T} f_{l,T,a} \tau_l(x) = g_T^{\mathrm{deep}}(x) = t_{\mathrm{deep}}(x)$ for all $x \in \Omega_{T,a}^\circ$. Moreover, whenever $\rho_{T,a} \le 3$ (which holds automatically whenever two pieces in $T$ satisfy $\tau_{l'} = \pm \zeta \tau_l$ on $\Omega_{T,a}^\circ$, as in `S2683(3b)`) or whenever $N_{\Omega_{T,a}^\circ}^{\mathbb{R}}$ is not an $H_4$-Hadamard block (`S2464` Lemma 3.2, `S2903(1)`), we have the sharper bound
   $$f_{l,T,a} \in \varpi^{-(e_{\mathrm{sh}} + 2)} R \qquad \forall l \in T.$$

2. **(Zero Downward Leakage and Zero Horizontal Crosstalk Outside $\mathrm{Ov}_5(H_{\mathrm{deep}})$):**
   For any baseline coefficients $(\widehat{c}_{l,T,a})_{l \in T} \in (\varpi^{-(e_{\mathrm{sh}}+4)} R)^T$ evaluated by the lower-order web on $\Omega_{T,a}^\circ$ (specifically $\widehat{c}_{l,T,a} = \tilde{c}_l + \sum_{S \subset T, |S|=3, l \in S, \dim F_*(S,a|_S) > T_*^{(4)}} (f_{l,S,a|_S} - \tilde{c}_l)$), define the high-4-cell correction
   $$\tilde{h}_{T,a}(x) := \sum_{l \in T} \big(f_{l,T,a} - \widehat{c}_{l,T,a}\big) \tau_l(x) \mathbf{1}_{F_*(T,a)}(x), \qquad f_{l,T,a} - \widehat{c}_{l,T,a} \in \varpi^{-(e_{\mathrm{sh}}+4)} R.$$
   By Lemma 1.1(1)–(2) (`S2940`), the corrections $\{\tilde{h}_{T,a}\}_{|T|=4, \dim F_*(T,a) > T_*^{(4)}}$ are supported on affine flats of dimension $\ge T_*^{(4)} + 1$, vanish identically on $\mathbb{F}_2^n \setminus \mathrm{Ov}_4(H_{\mathrm{deep}})$ (**zero leakage onto $\mathrm{Ov}_{\le 3}(H_{\mathrm{deep}})$**), and have **strictly disjoint supports on $\mathrm{Ov}_4(H_{\mathrm{deep}}) \setminus \mathrm{Ov}_5(H_{\mathrm{deep}})$**!

3. **(Unconditional Elimination of High-Dimension Deep 3-Cells and 4-Cells at Zero Closure Cost):**
   Setting $T_*^{(4)} := a_N - 1 + \lceil\frac{k}{2}(e_{\mathrm{sh}} + 7)\rceil$ ($a_N = \lceil\log_2\binom{n}{k}\rceil$; at $e_{\mathrm{sh}} = 0$, $T_*^{(4)} = a_3 - 1 + \lceil 7k/2\rceil$), every high-dimension 3-cell parity hull ($\dim F_*(T_3, a_3) > T_*^{(4)}$) and every high-dimension 4-cell parity hull ($\dim F_*(T_4, a_4) > T_*^{(4)}$) is eliminated at **zero closure cost**, yielding for every cover $E_{\mathrm{ov}, 3}^{\mathrm{lo}} \supseteq \mathrm{Ov}_3^{\mathrm{lo}}(H_{\mathrm{deep}}, T_*^{(4)}) \setminus U_{\le T_*^{(4)}}$, $E_{\mathrm{ov}, 4}^{\mathrm{lo}} \supseteq \mathrm{Ov}_4^{\mathrm{lo}}(H_{\mathrm{deep}}, T_*^{(4)}) \setminus U_{\le T_*^{(4)}}$, and $E_{\mathrm{ov}, 5} \supseteq \mathrm{Ov}_5(H_{\mathrm{deep}}) \setminus U_{\le T_*^{(4)}}$:
   $$\binom{n}{k} \le |L| \cdot D_k(T_*^{(4)}) + h_{E_{\mathrm{ov}, 3}^{\mathrm{lo}}}(k) + h_{E_{\mathrm{ov}, 4}^{\mathrm{lo}}}(k) + h_{E_{\mathrm{ov}, 5}}(k).$$

---

### Theorem 2.2 (`S2942`: Inductive Telescoping Zero-Crosstalk High-Cell Elimination from $m = 3$ to $\mu_0 = 8$) {#thm-22}

Fix any integer $\mu_0 \in \{3, 4, 5, 6, 7, 8\}$ and shallow cutoff $e_{\mathrm{sh}} \ge 0$ (default $e_{\mathrm{sh}} = 0$). Let $\bar{e}_{\mathrm{acell}}(\mu_0)$ be the affine-phase-cell relative exponent ceiling (`S2260`, `S2221`, `S2906`), namely:
$$\bar{e}_{\mathrm{acell}}(3) = 2, \qquad \bar{e}_{\mathrm{acell}}(4) = \bar{e}_{\mathrm{acell}}(5) = 4, \qquad \bar{e}_{\mathrm{acell}}(6) = 6,$$
and for $\mu_0 \in \{7, 8\}$, $\bar{e}_{\mathrm{acell}}(\mu_0) = 6 = 2\lceil\log_2 \mu_0\rceil$ whenever all active $m$-cell parity hulls ($m \in \{7, 8\}$) lie in the full-rank/deficient-rank single-flat or `S2905` Kraft-subcritical/odd-singleton punctured regime (and $\bar{e}_{\mathrm{acell}}(\mu_0) \le 8$ unconditionally for arbitrary punctured 7-cells by `S2221(3)`). Set
$$e_*(\mu_0) := e_{\mathrm{sh}} + \bar{e}_{\mathrm{acell}}(\mu_0), \qquad T_*(\mu_0) := a_N - 1 + \left\lceil \frac{k}{2}\big(e_*(\mu_0) + 3\big) \right\rceil,$$
and define $L, H, U_{\le T_*(\mu_0)}, H_{\mathrm{sh}}, H_{\mathrm{deep}}$ at cutoff $T_*(\mu_0)$. For each $m \in \{3, \dots, \mu_0\}$, let
$$\mathcal{H}_m := \left\{(T, a) : T \in \binom{H_{\mathrm{deep}}}{m},\ a \in W_T,\ \Omega_{T,a}^\circ \ne \emptyset,\ \dim F_*(T,a) > T_*(\mu_0)\right\}$$
be the family of **high-dimension realized $m$-cell parity fibres**, and let
$$\mathrm{Ov}_m^{\mathrm{lo}}\big(H_{\mathrm{deep}}, T_*(\mu_0)\big) \setminus U_{\le T_*(\mu_0)} := \bigsqcup_{T \in \binom{H_{\mathrm{deep}}}{m}} \ \bigsqcup_{\substack{a \in W_T \\ \dim F_*(T,a) \le T_*(\mu_0)}} \Omega_{T,a}^\circ$$
be the **residual low-dimension $m$-cell locus**. Then:

1. **(Recursive Telescoping High Web with Zero $\varpi$-Adic Dilution Across Levels $3 \le m \le \mu_0$):**
   Let $\widetilde{G}_H^{(2)}(x) = \sum_{l \in H_{\mathrm{sh}}} c_l s_l(x) + \sum_{l \in H_{\mathrm{deep}}} \tilde{c}_l \tau_l(x)\mathbf{1}_{A_l}(x)$ be the spanning-tree pair-web of `S2343(1)` ($\tilde{c}_l \in \varpi^{-(e_{\mathrm{sh}}+2)} R \subseteq \varpi^{-e_*(\mu_0)} R$). For each $m = 3, 4, \dots, \mu_0$ and each $(T, a) \in \mathcal{H}_m$, choose local replacement coefficients $(f_{l,T,a})_{l \in T} \in (\varpi^{-e_*(\mu_0)} R)^T$ satisfying $\sum_{l \in T} f_{l,T,a}\tau_l(x) = t_{\mathrm{deep}}(x)$ on $\Omega_{T,a}^\circ$, and define recursively:
   $$\widehat{c}_{l,T,a} := \tilde{c}_l + \sum_{j=3}^{m-1} \ \sum_{\substack{S \subset T,\ |S|=j,\ l \in S \\ (S, a|_S) \in \mathcal{H}_j}} \big(f_{l, S, a|_S} - \widehat{c}_{l, S, a|_S}\big) \qquad (l \in T),$$
   $$\tilde{h}_{T,a}(x) := \sum_{l \in T} \big(f_{l,T,a} - \widehat{c}_{l,T,a}\big) \tau_l(x) \mathbf{1}_{A_{T,a}}(x) \quad (3 \le m \le \mu_0 - 1), \qquad \tilde{h}_{T,a}(x) := \sum_{l \in T} \big(f_{l,T,a} - \widehat{c}_{l,T,a}\big) \tau_l(x) \mathbf{1}_{F_*(T,a)}(x) \quad (m = \mu_0).$$
   Because $\varpi^{-e_*(\mu_0)} R$ is an additive $R$-submodule of $\mathbb{Q}(i)$ (the non-Archimedean ultrametric inequality $v_\varpi(z_1 \pm z_2) \ge \min(v_\varpi(z_1), v_\varpi(z_2))$), every coefficient satisfies
   $$\widehat{c}_{l,T,a} \in \varpi^{-e_*(\mu_0)} R \quad \text{and} \quad f_{l,T,a} - \widehat{c}_{l,T,a} \in \varpi^{-e_*(\mu_0)} R \qquad \forall\, 3 \le m \le \mu_0,\ \forall (T,a) \in \mathcal{H}_m,\ \forall l \in T,$$
   with **zero $\varpi$-adic dilution** from summing over $S \subset T$ (saving a full factor of $\varpi^2$ compared to `S2624`).

2. **(Exact Pointwise Agreement on All High-Dimension Cells Across All $1 \le m \le \mu_0$):**
   Every flat in the augmented high web
   $$\widetilde{G}_H^{(2, [3,\mu_0]\text{-hi})}(x) := \widetilde{G}_H^{(2)}(x) + \sum_{m=3}^{\mu_0} \sum_{(T,a) \in \mathcal{H}_m} \tilde{h}_{T,a}(x)$$
   has dimension $\ge T_*(\mu_0) + 1$ (since $\dim A_{T,a} \ge \dim F_*(T,a) \ge T_*(\mu_0) + 1$ for every $(T,a) \in \mathcal{H}_m$) and $\varpi$-adic depth $\le e_*(\mu_0)$, and satisfies
   $$\widetilde{G}_H^{(2, [3,\mu_0]\text{-hi})}(x) = \mathbf{1}_{\Lambda_k}(x) \qquad \forall x \in \mathbb{F}_2^n \setminus \Bigg(U_{\le T_*(\mu_0)} \cup \bigcup_{m=3}^{\mu_0} \big(\mathrm{Ov}_m^{\mathrm{lo}}(H_{\mathrm{deep}}, T_*(\mu_0)) \setminus U_{\le T_*(\mu_0)}\big) \cup \big(\mathrm{Ov}_{\mu_0+1}(H_{\mathrm{deep}}) \setminus U_{\le T_*(\mu_0)}\big)\Bigg)!$$

3. **(Unconditional General-$\mu_0$ Zero-Crosstalk Layer Slicing Inequality):**
   Letting $\mathcal{F}_{\mathrm{lo, act}}^{\max}(H_{\mathrm{deep}}, [3, \mu_0], T_*(\mu_0))$ denote the family of inclusion-maximal affine hulls $F_*(T,a)$ in $\bigcup_{m=3}^{\mu_0} \{F_*(T,a) : T \in \binom{H_{\mathrm{deep}}}{m},\ a \in W_T,\ \Omega_{T,a}^\circ \ne \emptyset,\ \dim F_*(T,a) \le T_*(\mu_0)\}$, we have for every cover $E_{\mathrm{ov}, \mu_0+1} \supseteq \mathrm{Ov}_{\mu_0+1}(H_{\mathrm{deep}}) \setminus U_{\le T_*(\mu_0)}$:
   $$\binom{n}{k} \le \Big(|L| + \big|\mathcal{F}_{\mathrm{lo, act}}^{\max}\big(H_{\mathrm{deep}}, [3, \mu_0], T_*(\mu_0)\big)\big|\Big) D_k\big(T_*(\mu_0)\big) + h_{E_{\mathrm{ov}, \mu_0+1}}(k).$$

*Proof of Theorems 2.1 and 2.2.*
(1) On each $(T,a) \in \mathcal{H}_m$ ($3 \le m \le \mu_0$), Lemma 1.1(4) (`S2940`) reduces $\{\tau_l|_{\Omega_{T,a}^\circ}\}_{l \in T}$ up to constant $\mu_4$ scalars and a common unit phase $\tau_{l_1}$ to $m$ real quadratic signs $(-1)^{\tilde{q}_{l,a}}$ on $\Omega_{T,a}^\circ \subseteq F_*(T,a)$. Since $t_{\mathrm{deep}}(x) \in \varpi^{-e_{\mathrm{sh}}} R$ on $\Omega_{T,a}^\circ$ (`S2240(1)`), `S2260`, `S2221`, and `S2906` provide $(f_{l,T,a})_{l \in T} \in (\varpi^{-(e_{\mathrm{sh}} + \bar{e}_{\mathrm{acell}}(m))} R)^T \subseteq (\varpi^{-e_*(\mu_0)} R)^T$ such that $\sum_{l \in T} f_{l,T,a}\tau_l(x) = t_{\mathrm{deep}}(x)$ for all $x \in \Omega_{T,a}^\circ$. By induction on $m = 3, \dots, \mu_0$, since $\tilde{c}_l \in \varpi^{-(e_{\mathrm{sh}}+2)} R \subseteq \varpi^{-e_*(\mu_0)} R$ and $\varpi^{-e_*(\mu_0)} R$ is closed under addition and subtraction, both $\widehat{c}_{l,T,a}$ and $f_{l,T,a} - \widehat{c}_{l,T,a}$ lie in $\varpi^{-e_*(\mu_0)} R$.

(2) Let $x \in \mathbb{F}_2^n \setminus \big(U_{\le T_*(\mu_0)} \cup \bigcup_{m=3}^{\mu_0} (\mathrm{Ov}_m^{\mathrm{lo}}(H_{\mathrm{deep}}, T_*(\mu_0)) \setminus U_{\le T_*(\mu_0)}) \cup (\mathrm{Ov}_{\mu_0+1}(H_{\mathrm{deep}}) \setminus U_{\le T_*(\mu_0)})\big)$, and put $T_0 := T_{\mathrm{deep}}(x)$ with $m_0 := |T_0| \le \mu_0$.
- **Case 1 ($m_0 \in \{0, 1, 2\}$):** Then $x \notin \mathrm{Ov}_3(H_{\mathrm{deep}})$. By Lemma 1.1(1) (`S2940`), for every $m \ge 3$ and $(S,b) \in \mathcal{H}_m$, $\mathrm{supp}(\tilde{h}_{S,b}) \subseteq A_{S,b} \subseteq \mathrm{Ov}_m(H_{\mathrm{deep}}) \subseteq \mathrm{Ov}_3(H_{\mathrm{deep}})$, so $\tilde{h}_{S,b}(x) = 0$. Thus $\widetilde{G}_H^{(2, [3,\mu_0]\text{-hi})}(x) = \widetilde{G}_H^{(2)}(x) = \mathbf{1}_{\Lambda_k}(x)$ by `S2343(1)`.
- **Case 2 ($3 \le m_0 \le \mu_0$):** Then $x \in \Omega_{T_0, a_0}^\circ$ where $a_0 := \Lambda_{T_0}^{\mathrm{rel}}(x) \in W_{T_0}$. Since $x \notin \mathrm{Ov}_{m_0}^{\mathrm{lo}}(H_{\mathrm{deep}}, T_*(\mu_0)) \setminus U_{\le T_*(\mu_0)}$, we must have $\dim F_*(T_0, a_0) > T_*(\mu_0)$, so $(T_0, a_0) \in \mathcal{H}_{m_0}$ and $x \in \Omega_{T_0, a_0}^\circ \subseteq F_*(T_0, a_0) \subseteq A_{T_0, a_0}$.
  Now consider any $(S, b) \in \mathcal{H}_j$ for any $j \in \{3, \dots, \mu_0\}$:
  - If $j > m_0$ or $S \not\subseteq T_0$: Since $x \in A_S \iff S \subseteq T_{\mathrm{deep}}(x) = T_0$, we have $x \notin A_S \supseteq A_{S,b}$, so $\tilde{h}_{S,b}(x) = 0$.
  - If $S \subseteq T_0$ and $b \ne a_0|_S$: By Lemma 1.1(3b) (`S2940`), $A_{T_0, a_0} \cap A_{S,b} = \emptyset$, so $x \notin A_{S,b}$ and $\tilde{h}_{S,b}(x) = 0$.
  - If $S \subset T_0$ ($3 \le j \le m_0 - 1$) and $b = a_0|_S$: By Lemma 1.1(3a) (`S2940`), $x \in A_{T_0, a_0} \subseteq A_{S, a_0|_S}$, so $\mathbf{1}_{A_{S, a_0|_S}}(x) = 1$ and $\tilde{h}_{S, a_0|_S}(x) = \sum_{l \in S} (f_{l, S, a_0|_S} - \widehat{c}_{l, S, a_0|_S})\tau_l(x)$.
  - If $S = T_0$ ($j = m_0$) and $b = a_0$: Since $x \in \Omega_{T_0, a_0}^\circ \subseteq F_*(T_0, a_0) \subseteq A_{T_0, a_0}$, we have $\tilde{h}_{T_0, a_0}(x) = \sum_{l \in T_0} (f_{l, T_0, a_0} - \widehat{c}_{l, T_0, a_0})\tau_l(x)$.
  Summing over all $j \in \{3, \dots, \mu_0\}$ and $(S,b) \in \mathcal{H}_j$ at $x$ gives:
  $$\widetilde{G}_H^{(2, [3,\mu_0]\text{-hi})}(x) = t_{\mathrm{sh}}^H(x) + \sum_{l \in T_0} \tilde{c}_l \tau_l(x) + \sum_{j=3}^{m_0-1} \sum_{\substack{S \subset T_0, |S|=j \\ (S, a_0|_S) \in \mathcal{H}_j}} \sum_{l \in S} (f_{l,S,a_0|_S} - \widehat{c}_{l,S,a_0|_S})\tau_l(x) + \sum_{l \in T_0} (f_{l,T_0,a_0} - \widehat{c}_{l,T_0,a_0})\tau_l(x)$$
  $$= t_{\mathrm{sh}}^H(x) + \sum_{l \in T_0} \widehat{c}_{l, T_0, a_0} \tau_l(x) + \sum_{l \in T_0} (f_{l,T_0,a_0} - \widehat{c}_{l,T_0,a_0})\tau_l(x) = t_{\mathrm{sh}}^H(x) + \sum_{l \in T_0} f_{l,T_0,a_0}\tau_l(x) = t_{\mathrm{sh}}^H(x) + t_{\mathrm{deep}}(x) = \mathbf{1}_{\Lambda_k}(x)!$$

(3) Every piece of $\widetilde{G}_H^{(2, [3,\mu_0]\text{-hi})}$ is supported on an affine flat of dimension $\ge T_*(\mu_0) + 1$ with coefficient in $\varpi^{-e_*(\mu_0)} R$. Applying `S0052` / `S2345(1)` with exception set $E = U_{\le T_*(\mu_0)} \cup \bigcup_{F \in \mathcal{F}_{\mathrm{lo, act}}^{\max}} F \cup E_{\mathrm{ov}, \mu_0+1}$ completes the proof. Theorem 2.1 (`S2941`) is the $\mu_0 = 4$ specialization. $\blacksquare$

---

## 3. Parity-Fibre Cap $\le 4$ on All Deep 4-Cells and $\delta_{13} \ge 3$ Extinction of Coherent $(2+1+1)$ 4-Cells (`S2943`) {#sec-3}

For a general 4-cell $T \in \binom{H_{\mathrm{deep}}}{4}$, the ambient relative parity space $W_T = \mathbb{F}_2^T / \mathbb{F}_2 \mathbf{1}_T \cong \mathbb{F}_2^3$ has size $2^{4-1} = 8$. We now prove that on **every** realized deep 4-cell $T$ with top depth $e_1 \ge e_{\mathrm{sh}} + 3$, 2-adic valuation parity locking (`S2344`, `S2683`) confines $\Omega_T^\circ$ to an affine hyperplane of $W_T$, cutting the number of realized parity hulls $F_*(T,a)$ from $\le 8$ down to **at most $4$** (and **at most $2$** in Type $(2+2)$ with $\delta \ge 2$ and $l_1 \equiv_{\mathrm{sh}} l_2$), and **completely extinguishes** all Type $(2+1+1)$ 4-cells with $e_1 - e_3 \ge 3$ and $c_{l_1} - c_{l_2} \in \varpi^{-e_{\mathrm{sh}}} R$!

### Theorem 3.1 (`S2943`: Universal Parity-Fibre Cap $\le 4$ on Deep 4-Cells and $\delta_{13} \ge 3$ Extinction of Coherent $(2+1+1)$ 4-Cells) {#thm-31}

Let $T = \{l_1, l_2, l_3, l_4\} \in \binom{H_{\mathrm{deep}}}{4}$ be a realized deep 4-cell off $U_{\le T_*}$ ($\Omega_T^\circ = C_T^{\mathrm{deep}} \setminus U_{\le T_*} \ne \emptyset$), ordered so that $e_1 \ge e_2 \ge e_3 \ge e_4 \ge e_{\mathrm{sh}} + 1$ ($e_j = -v_\varpi(c_{l_j})$), with $\varpi^3$-normalized phases (`S2342`). Let $W_T^{\mathrm{act}} := \{a \in W_T : \Omega_{T,a}^\circ \ne \emptyset\}$ be the set of realized parity fibres of $T$. Then:

1. **(Classification into Three Valuation Hierarchies):**
   By the even-leader parity law `S2344(1)`, $|T_{\max}| \in \{2, 4\}$ is even, so $T$ must belong to one of three valuation profiles:
   - **Type $(4)$:** $e_1 = e_2 = e_3 = e_4 = e$;
   - **Type $(2+2)$:** $e_1 = e_2 > e_3 = e_4$ (with gap $\delta := e_1 - e_3 \ge 1$);
   - **Type $(2+1+1)$:** $e_1 = e_2 > e_3 > e_4$ (with gaps $\delta_{13} := e_1 - e_3 \ge 1$ and $\delta_{34} := e_3 - e_4 \ge 1$).

2. **(Universal Parity-Fibre Cap $|W_T^{\mathrm{act}}| \le 4$ on All Deep 4-Cells with $e_1 \ge e_{\mathrm{sh}} + 3$):**
   Suppose $e_1 \ge e_{\mathrm{sh}} + 3$ (or $e_1 \ge e_{\mathrm{sh}} + 2$ in Types $(2+2)$ and $(2+1+1)$). Then on $F_*(T) = \mathrm{aff}_{\mathbb{F}_2}(\Omega_T^\circ)$:
   - In **Type $(4)$**: By `S2683(2)`, $\sum_{j=1}^4 \tilde{\lambda}_{l_j}(x) \equiv 0 \pmod 2$ holds at every $x \in \Omega_T^\circ$, hence holds identically on $F_*(T)$, restricting $\Lambda_T^{\mathrm{rel}}(F_*(T))$ to the 4-element even-weight subspace of $W_T \cong \mathbb{F}_2^3$.
   - In **Types $(2+2)$ and $(2+1+1)$**: Since $e_1 = e_2 > e_3 \ge e_4$ and $e_1 \ge e_{\mathrm{sh}} + 2$, reducing $\varpi^{e_1} g_T^{\mathrm{deep}}(x) \in \varpi^{e_1 - e_{\mathrm{sh}}} R \subseteq \varpi^2 R$ modulo $\varpi^{\min(2, e_1 - e_3 + 1)} R \subseteq \varpi^2 R$ gives $\tau_{l_1}(x) + \tau_{l_2}(x) \in \varpi^2 R$, which forces $\tilde{\lambda}_{l_1}(x) - \tilde{\lambda}_{l_2}(x) \equiv 0 \pmod 2$ on $\Omega_T^\circ$ and hence on $F_*(T)$, restricting $\Lambda_T^{\mathrm{rel}}(F_*(T))$ to a 4-element subspace of $W_T$.
   - Consequently, in **every** valuation profile with $e_1 \ge e_{\mathrm{sh}} + 3$:
     $$|W_T^{\mathrm{act}}| \le \big|\Lambda_T^{\mathrm{rel}}(F_*(T))\big| \le 4,$$
     and in **Type $(2+2)$** with $\delta = e_1 - e_3 \ge 2$, $e_3 \ge e_{\mathrm{sh}} + 2$, and $c_{l_1} - c_{l_2} \in \varpi^{-e_{\mathrm{sh}}} R$, `S2683(3b)` locks **both** $\tilde{\lambda}_{l_1} \equiv \tilde{\lambda}_{l_2} \pmod 2$ and $\tilde{\lambda}_{l_3} \equiv \tilde{\lambda}_{l_4} \pmod 2$ on $F_*(T)$, giving $|W_T^{\mathrm{act}}| \le 2$!

3. **(Exact Extinction of Coherent-Leader Type $(2+1+1)$ 4-Cells at Gap $\delta_{13} \ge 3$):**
   Suppose $T$ has Type $(2+1+1)$ ($e_1 = e_2 > e_3 > e_4 \ge e_{\mathrm{sh}} + 1$) with top gap $\delta_{13} = e_1 - e_3 \ge 3$ and coherent leader coefficients $c_{l_1} - c_{l_2} \in \varpi^{-e_{\mathrm{sh}}} R$ (which holds in particular whenever $l_1, l_2$ lie in the same connected component of $\Gamma_2^{\mathrm{deep}}$ by `S2342(3)`). Then $\Omega_T^\circ = \emptyset$ identically!
   More generally, for any Type $(2+1+1)$ 4-cell with $c_{l_1} - c_{l_2} \in \varpi^{-e_{\mathrm{sh}}} R$ to have $\Omega_T^\circ \ne \emptyset$, we must have $\delta_{13} = e_1 - e_3 \in \{1, 2\}$ (specifically $\tilde{\lambda}_{l_1}(x) - \tilde{\lambda}_{l_2}(x) \equiv 1 \pmod 2$ if $\delta_{13} = 1$, and $\tau_{l_2}(x) = \tau_{l_1}(x)$ if $\delta_{13} = 2$).

*Proof.*
(1) Immediate from `S2344(1)`.
(2) In Type $(4)$ with $e \ge e_{\mathrm{sh}} + 3$, `S2683(2)` proves $\sum_{j=1}^4 \tilde{\lambda}_{l_j}(x) \equiv 0 \pmod 2$ on $\Omega_T^\circ$. Since $\sum_{j=1}^4 \tilde{\lambda}_{l_j}(x) = (\tilde{\lambda}_{l_2}(x) - \tilde{\lambda}_{l_1}(x)) + (\tilde{\lambda}_{l_3}(x) - \tilde{\lambda}_{l_1}(x)) + (\tilde{\lambda}_{l_4}(x) - \tilde{\lambda}_{l_1}(x)) \pmod 2$, this restricts $(\tilde{\lambda}_{l_j} - \tilde{\lambda}_{l_1} \bmod 2)_{j=2}^4 \in \mathbb{F}_2^3$ to the 4-element hyperplane $\{b_2 + b_3 + b_4 = 0\} \le \mathbb{F}_2^3$. In Types $(2+2)$ and $(2+1+1)$, since $e_3, e_4 \le e_1 - 1$, we have $\varpi^{e_1}(c_{l_3}\tau_{l_3}(x) + c_{l_4}\tau_{l_4}(x)) \in \varpi(1 + \varpi^{\delta_{34}}) R \subseteq \varpi^2 R$ when $e_3 = e_4$ (since $\tau_{l_3} + \tau_{l_4} \in \varpi R$), and in Type $(2+1+1)$ when $\delta_{13} \ge 2$ we also have $\varpi^{e_1} c_{l_3}\tau_{l_3}(x) \in \varpi^2 R$; thus $\tau_{l_1}(x) + \tau_{l_2}(x) \in \varpi^2 R$, which forces $\tilde{\lambda}_{l_2}(x) - \tilde{\lambda}_{l_1}(x) \equiv 0 \pmod 2$ ($b_2 = 0$, a 4-element subspace of $\mathbb{F}_2^3$). (Even in Type $(2+1+1)$ at $\delta_{13} = 1$, where $v_\varpi(c_{l_3}\tau_{l_3} + c_{l_4}\tau_{l_4}) = -e_3 = -(e_1 - 1)$, cancellation modulo $\varpi^{-e_1+2}$ forces $v_\varpi(c_{l_1}\tau_{l_1} + c_{l_2}\tau_{l_2}) = -(e_1 - 1)$, which locks $\tilde{\lambda}_{l_2}(x) - \tilde{\lambda}_{l_1}(x) \equiv 1 \pmod 2$, i.e. $b_2 = 1$, again a 4-element affine hyperplane of $\mathbb{F}_2^3$!)
(3) Suppose $x \in \Omega_T^\circ$ where $e_1 = e_2 > e_3 > e_4 \ge e_{\mathrm{sh}} + 1$, $e_1 - e_3 \ge 3$, and $c_{l_1} - c_{l_2} \in \varpi^{-e_{\mathrm{sh}}} R$. Multiply $g_T^{\mathrm{deep}}(x) \in \varpi^{-e_{\mathrm{sh}}} R$ by $\varpi^{e_1} \tau_{l_1}(x)^{-1}$: since $e_1 - e_4 > e_1 - e_3 \ge 3$ and $e_1 - e_{\mathrm{sh}} > e_3 - e_{\mathrm{sh}} \ge 2$ (so $e_1 - e_{\mathrm{sh}} \ge 5 \ge 3$), reducing modulo $\varpi^3 R$ gives $1 + \tau_{l_2}(x)/\tau_{l_1}(x) \equiv 0 \pmod{\varpi^3 R}$, which forces $\tau_{l_2}(x) = -\tau_{l_1}(x)$ (`S2344(3)`). Therefore,
$$c_{l_1}\tau_{l_1}(x) + c_{l_2}\tau_{l_2}(x) = (c_{l_1} - c_{l_2})\tau_{l_1}(x) \in \varpi^{-e_{\mathrm{sh}}} R!$$
Subtracting $(c_{l_1} - c_{l_2})\tau_{l_1}(x) \in \varpi^{-e_{\mathrm{sh}}} R$ from $g_T^{\mathrm{deep}}(x) \in \varpi^{-e_{\mathrm{sh}}} R$ gives
$$c_{l_3}\tau_{l_3}(x) + c_{l_4}\tau_{l_4}(x) = g_T^{\mathrm{deep}}(x) - (c_{l_1} - c_{l_2})\tau_{l_1}(x) \in \varpi^{-e_{\mathrm{sh}}} R.$$
But $e_3 > e_4 \ge e_{\mathrm{sh}} + 1$, so $v_\varpi(c_{l_3}\tau_{l_3}(x)) = -e_3 < -e_4 = v_\varpi(c_{l_4}\tau_{l_4}(x))$, which by the strict ultrametric triangle inequality gives
$$v_\varpi\big(c_{l_3}\tau_{l_3}(x) + c_{l_4}\tau_{l_4}(x)\big) = -e_3 \le -(e_{\mathrm{sh}} + 2) < -e_{\mathrm{sh}},$$
a contradiction! Thus $\Omega_T^\circ = \emptyset$. $\blacksquare$

---

## 4. General-$m$ Affine-Hull Codimension-2 Puncture Law, Parity-Hull Degree $2(m-1)$ Collapse, and Sharpened Downward Induction (`S2944`, `S2945`, `S2946`) {#sec-4}

We now extend `S2800` and `S2801` from $m = 3$ to **arbitrary cell multiplicity $m \ge 2$**, and combine them with `S2620`–`S2622` to obtain a $2(m-1)$-degree active-cell Kraft inequality and downward induction on parity hulls $F_*(T,a)$.

### Theorem 4.1 (`S2944`: General-$m$ Affine-Hull Codimension-2 Puncture Law and Multiplicity-Kraft Identity on Parity Hulls) {#thm-41}

Let $T \in \binom{H_{\mathrm{deep}}}{m}$ ($m \ge 2$) be a realized deep $m$-cell off $U_{\le T_*}$ ($\Omega_T^\circ = C_T^{\mathrm{deep}} \setminus U_{\le T_*} \ne \emptyset$), let $F_*(T) := \mathrm{aff}_{\mathbb{F}_2}(\Omega_T^\circ) \subseteq A_T$, and for each $a \in W_T^{\mathrm{act}}$ let $F_*(T,a) := \mathrm{aff}_{\mathbb{F}_2}(\Omega_{T,a}^\circ) \subseteq F_*(T) \cap A_{T,a}$. For each $l \in H_{\mathrm{deep}} \setminus T$, put $B_l := A_T \cap A_l$, and for each $l' \in L$, put $D_{l'} := A_T \cap A_{l'}$. Then:

1. **(Universal Codimension-2 Puncture Law on $F_*(T)$ and $F_*(T,a)$ for All $m \ge 2$):**
   For every $F \in \{F_*(T)\} \cup \{F_*(T,a) : a \in W_T^{\mathrm{act}}\}$, every non-empty deep puncture $F \cap B_l$ ($l \in H_{\mathrm{deep}} \setminus T$) and every non-empty low puncture $F \cap D_{l'}$ ($l' \in L$) has codimension **at least $2$** in $F$:
   $$\mathrm{codim}_F(F \cap B_l) \ge 2 \quad (\forall l \in H_{\mathrm{deep}} \setminus T \text{ with } F \cap B_l \ne \emptyset), \qquad \mathrm{codim}_F(F \cap D_{l'}) \ge \max\big(2,\, \dim F - T_*\big) \quad (\forall l' \in L \text{ with } F \cap D_{l'} \ne \emptyset).$$

2. **(Exact $m$-Cell Multiplicity-Kraft Sum Rule):**
   For every affine subflat $F \subseteq A_T$ with $F \cap \Omega_T^\circ \ne \emptyset$ (in particular, for $F = A_T$, $F = F_*(T)$, and $F = F_*(T,a)$):
   $$\sum_{l \in H_{\mathrm{deep}}\setminus T : B_l \cap F \ne \emptyset} 2^{-\mathrm{codim}_F(B_l \cap F)} = \frac{1}{|F|} \sum_{x \in F \cap \mathrm{Ov}_{m+1}(H_{\mathrm{deep}})} \big(|T_{\mathrm{deep}}(x)| - m\big).$$

3. **(Overlap-$(m+1)$-Clean Pairwise Disjointness and $\le 3$ Codimension-2 Cap):**
   If $F \in \{F_*(T), F_*(T,a)\}$ satisfies $F \cap \mathrm{Ov}_{m+2}(H_{\mathrm{deep}}) = \emptyset$ (i.e. $\max_{x \in F}|T_{\mathrm{deep}}(x)| \le m + 1$; at $m = 4$, $F \cap \mathrm{Ov}_6(H_{\mathrm{deep}}) = \emptyset$), then:
   - All non-empty deep punctures $\{F \cap B_l : l \in H_{\mathrm{deep}} \setminus T,\ F \cap B_l \ne \emptyset\}$ are **pairwise disjoint** in $F$;
   - Their Kraft sum satisfies $\sum_{l \in H_{\mathrm{deep}}\setminus T : F \cap B_l \ne \emptyset} 2^{-\mathrm{codim}_F(F \cap B_l)} = \frac{|F \cap \mathrm{Ov}_{m+1}(H_{\mathrm{deep}})|}{|F|} \le 1 - \frac{|F \cap \Omega_T^\circ|}{|F|} < 1$ with all codimensions $\ge 2$;
   - For every cutoff $c_* \ge 2$, the number of deep punctures of codimension $\le c_*$ in $F$ is strictly $< 2^{c_*}$, and in particular $F$ has **at most $3$ punctures of codimension $2$** (independently of $M$ and $n$!).

*Proof.*
(1) Since $F = \mathrm{aff}_{\mathbb{F}_2}(S)$ where $S \in \{\Omega_T^\circ, \Omega_{T,a}^\circ\}$ is non-empty and disjoint from $B_l$ ($l \in H_{\mathrm{deep}}\setminus T$) and $D_{l'}$ ($l' \in L$), `S2484(1)` shows that no non-empty intersection $F \cap B_l$ or $F \cap D_{l'}$ can have codimension $0$ (which would force $S \subseteq B_l$) or codimension $1$ (which would force $S$ into the parallel complement hyperplane $F \setminus B_l \subsetneq F$, contradicting $F = \mathrm{aff}_{\mathbb{F}_2}(S)$).
(2) For every $x \in F \subseteq A_T$, $T \subseteq T_{\mathrm{deep}}(x)$, so $\sum_{l \in H_{\mathrm{deep}}\setminus T} \mathbf{1}_{B_l \cap F}(x) = |T_{\mathrm{deep}}(x)| - |T| = |T_{\mathrm{deep}}(x)| - m$, which is non-zero iff $x \in F \cap \mathrm{Ov}_{m+1}(H_{\mathrm{deep}})$. Averaging over $x \in F$ gives the identity.
(3) If $F \cap \mathrm{Ov}_{m+2}(H_{\mathrm{deep}}) = \emptyset$, no point $x \in F \subseteq A_T$ can belong to two distinct $B_l, B_{l'}$ ($l \ne l' \in H_{\mathrm{deep}} \setminus T$), since otherwise $T \cup \{l, l'\} \subseteq T_{\mathrm{deep}}(x)$ would give $|T_{\mathrm{deep}}(x)| \ge m + 2$. Thus $\{F \cap B_l\}$ are pairwise disjoint in $F \setminus \Omega_T^\circ$, so their sizes sum to at most $|F| - |F \cap \Omega_T^\circ| < |F|$. Since each codimension-2 puncture has size $|F|/4$, at most $3$ can exist. $\blacksquare$

---

### Theorem 4.2 (`S2945`: Parity-Hull Reed–Muller Degree $2(m-1)$ Collapse and Point-Anchored Slice Vanishing for General $m$-Cells) {#thm-42}

Let $T \subseteq H$ be any non-empty subset of size $|T| = m \ge 2$, let $a \in W_T$, and let $F \subseteq A_{T,a}$ be any non-empty affine subflat of the relative affine-phase flat $A_{T,a}$ (in particular, $F = F_*(T,a) = \mathrm{aff}_{\mathbb{F}_2}(\Omega_{T,a}^\circ)$ or any unpunctured $d_0$-subflat $W \subseteq \Omega_{T,a}^\circ$). Let $g_T^H(x) := \sum_{l \in T} c_l \tau_l(x)$ ($c_l \in \mathbb{C}$) and $\rho_T(F) := \dim_{\mathbb{C}}\mathrm{span}\{\tau_l|_F : l \in T\} \le m$. Then:

1. **(Identical Vanishing of Relative Linear-Phase Rank and Degree $\le 2(m-1)$ Collapse on $F \subseteq A_{T,a}$):**
   On $F \subseteq A_{T,a}$, the relative linear-phase rank satisfies $r_{\lambda, \mathrm{rel}}(T, F) = 0$ identically. Consequently, by `S2620(1)`, for **every** $\mu_4$-invariant subset $\mathcal{S} \subseteq \mathbb{C}$ (in particular $\mathcal{S} = \mathbb{C} \setminus \{0\}$ for $P_T^{\ne 0}(x) = \mathbf{1}_{g_T^H(x) \ne 0}$, and $\mathcal{S} = \mathbb{C} \setminus \varpi^{-e_{\mathrm{sh}}} R$), the indicator $P_{T, \mathcal{S}}|_F : F \to \mathbb{F}_2$ is an $\mathbb{F}_2$-polynomial on $F$ of degree
   $$\deg_{\mathbb{F}_2}\!\big(P_{T, \mathcal{S}}\big|_F\big) \le 2\big(\rho_T(F) - 1\big) \le 2(m - 1),$$
   strictly improving the $3(m-1)$ bound on $A_T$ (`S2620`) by $m - 1$ for every $m \ge 2$!
   Furthermore, if $r$ disjoint pairs $\{l_{2j-1}, l_{2j}\} \subseteq T$ ($1 \le r \le \lfloor m/2\rfloor$) have proportional phases $\tau_{l_{2j}}|_F = \pm \zeta_j \tau_{l_{2j-1}}|_F$ on $F$ (as holds with $r = 1$ in `S2344(3)` and $r \in \{1, 2\}$ in `S2683(3b)`), then $\rho_T(F) \le m - r$ and
   $$\deg_{\mathbb{F}_2}\!\big(P_{T, \mathcal{S}}\big|_F\big) \le 2(m - r - 1)$$
   (specifically, for $m = 4$: $\deg \le 6$ generically, $\deg \le 4$ for $r = 1$, and $\deg \le 2$ for $r = 2$!).

2. **(Point-Anchored Unpunctured Slice Vanishing on Deep $m$-Cells):**
   Suppose $e_{\mathrm{sh}} = 0$ and $W \subseteq (C_T^H \setminus U_{\le T_*}) \cap A_{T,a}$ is an unpunctured $d_0$-dimensional affine flat inside a full-web $m$-cell parity fibre. If
   $$2^{d_0 - 2(\rho_T(W) - 1)} > D_k(d_0)$$
   (where $D_k(d_0) = \sum_{j=0}^{\lfloor k/2\rfloor}\binom{k}{2j}\binom{d_0-k+j}{j}$ is the exact flat-slice maximum of `S2140`), then $g_T^H|_W \equiv 0$ identically on $W$ and **$W \cap \Lambda_k = \emptyset$**!
   In particular, at $m = 4$ ($|T| = 4$), $W \cap \Lambda_k = \emptyset$ holds on every unpunctured $d_0$-slice $W \subseteq \Omega_{T,a}^\circ$ as soon as:
   - **At $k = 3$:** $d_0 \ge 11$ generically ($\deg \le 6$), $d_0 \ge 9$ for $r=1$ ($\deg \le 4$), and $d_0 \ge 6$ for $r=2$ ($\deg \le 2$);
   - **At $k = 5$:** $d_0 \ge 15$ generically ($\deg \le 6$), $d_0 \ge 13$ for $r=1$ ($\deg \le 4$), and $d_0 \ge 9$ for $r=2$ ($\deg \le 2$);
   - **At $k = 7$:** $d_0 \ge 19$ generically ($\deg \le 6$), $d_0 \ge 16$ for $r=1$ ($\deg \le 4$), and $d_0 \ge 13$ for $r=2$ ($\deg \le 2$).

*Proof.*
(1) By definition of $A_{T,a}$, for every $l \in T$ the affine linear form $(\lambda_l - \lambda_{l_1})|_{A_{T,a}} \bmod 2$ is constant on $A_{T,a}$, hence constant on $F \subseteq A_{T,a}$. Thus $r_{\lambda, \mathrm{rel}}(T, F) = 0$. Applying `S2620(1)` on the affine flat $F$ gives $\deg_{\mathbb{F}_2}(P_{T,\mathcal{S}}|_F) \le 2(\rho_T(F) - 1) + r_{\lambda,\mathrm{rel}}(T, F) = 2(\rho_T(F) - 1) \le 2(m - 1)$. When $r$ pairs have $\tau_{l_{2j}}|_F = \pm \zeta_j \tau_{l_{2j-1}}|_F$, each pair spans at most 1 dimension over $\mathbb{C}$, so $\rho_T(F) \le m - r$.
(2) On $W \subseteq (C_T^H \setminus U_{\le T_*}) \cap A_{T,a}$, `S2621(1)` gives $P_T^{\ne 0}(x) = \mathbf{1}_{\Lambda_k}(x)$. If $W \cap \Lambda_k \ne \emptyset$, then $P_T^{\ne 0}|_W \not\equiv 0$, so Reed–Muller minimum distance on $W \cong \mathbb{F}_2^{d_0}$ and `S2140` give $2^{d_0 - 2(\rho_T(W)-1)} \le |W \cap \Lambda_k| \le D_k(d_0)$, contradicting $2^{d_0 - 2(\rho_T(W)-1)} > D_k(d_0)$. The numerical thresholds $d_0$ are verified in `scripts/r31_33_zero_crosstalk_4cell_verify.py`. $\blacksquare$

---

### Theorem 4.3 (`S2946`: Parity-Hull Active-Cell Kraft Inequality and Sharpened $2(m-1)$-Step Downward Induction for Arbitrary $\mu_0$) {#thm-43}

In the full-web setting of `S2621`–`S2622` ($e_{\mathrm{sh}} = 0$, $H = \{l \in [M] : \dim A_l > T_*\}$):

1. **(Fundamental Parity-Hull Active-Cell Reed–Muller & Kraft Inequality):**
   Let $T \subseteq H$ ($|T| = m \ge 2$) and $a \in W_T$ have a non-empty in-layer parity fibre $\Omega_{T,a}^{\circ, \Lambda} := (C_T^H \setminus U_{\le T_*}) \cap A_{T,a} \cap \Lambda_k \ne \emptyset$, with affine hull $F := F_*(T,a) = \mathrm{aff}_{\mathbb{F}_2}(\Omega_{T,a}^{\circ, \Lambda})$ of dimension $d := \dim F_*(T,a)$. Then $P_T^{\ne 0}|_F \not\equiv 0$, and
   $$2^{d - 2(m-1)} \le 2^{d - 2(\rho_T(F) - 1)} \le \big|\mathrm{supp}_F(P_T^{\ne 0})\big| \le D_k(d) + \big|F \cap U_{\le T_*}\big| + \Big|\bigcup_{l \in H \setminus T} (F \cap A_l)\Big|,$$
   where every non-empty puncture $F \cap A_l$ ($l \in H \setminus T$) satisfies $F \cap A_l \subseteq \mathrm{Ov}_{m+1}(H)$ and $\mathrm{codim}_F(F \cap A_l) \ge 2$ (`S2944(1)`).
   In particular, if $d \ge T_* + 2(m-1) + \lceil\log_2(4|L|)\rceil$ and $2^{d - 2(m-1) - 2} > D_k(d)$, then
   $$\sum_{l \in H \setminus T : F \cap A_l \ne \emptyset} 2^{-\mathrm{codim}_F(F \cap A_l)} > 2^{-2(m-1) - 1},$$
   forcing the existence of a partner $l \in H \setminus T$ whose puncture $F \cap A_l \subseteq A_{T \cup \{l\}}$ has relative codimension
   $$2 \le \mathrm{codim}_{F_*(T,a)}\big(F_*(T,a) \cap A_l\big) \le 2(m-1) + \lceil\log_2(|H \setminus T|)\rceil + 1.$$

2. **(Sharpened $2(m-1)$-Step Downward Induction for Arbitrary $\mu_0 \ge 2$):**
   For any integer $\mu_0 \ge 2$, define recursively from $m = \mu_0 + 1$ down to $m = 2$:
   $$d_{\mathrm{cut}}^{\mathrm{par}}(\mu_0 + 1) := T_*, \qquad d_{\mathrm{cut}}^{\mathrm{par}}(m) := d_{\mathrm{cut}}^{\mathrm{par}}(m+1) + 2(m-1) + \lceil\log_2 M\rceil + 2 \quad (2 \le m \le \mu_0),$$
   so $d_{\mathrm{cut}}^{\mathrm{par}}(m) = T_* + (\mu_0 - m)(\mu_0 + m - 1) + (\mu_0 - m + 1)(\lceil\log_2 M\rceil + 2)$ (strictly smaller than `S2622(2)`'s $d_{\mathrm{cut}}(m)$ by $\frac{1}{2}(\mu_0 - m)(\mu_0 + m - 1)$!). Assuming $2^{T_* - 2} > D_k(d_{\mathrm{cut}}^{\mathrm{par}}(2) + 1)$, every realized parity hull $F_*(T,a)$ ($2 \le |T| = m \le \mu_0$) whose deep punctures $F_*(T,a) \cap A_l$ ($l \in H \setminus T$) have dimension $\le d_{\mathrm{cut}}^{\mathrm{par}}(m+1)$ satisfies
   $$\dim F_*(T,a) \le d_{\mathrm{cut}}^{\mathrm{par}}(m).$$

*Proof.*
(1) Since $\Omega_{T,a}^{\circ, \Lambda} \ne \emptyset$, for any $x_* \in \Omega_{T,a}^{\circ, \Lambda}$ we have $g_T^H(x_*) = \mathbf{1}_{\Lambda_k}(x_*) = 1 \ne 0$, so $P_T^{\ne 0}(x_*) = 1$ and $P_T^{\ne 0}|_F \not\equiv 0$. By Theorem 4.2(1) (`S2945`), $\deg_{\mathbb{F}_2}(P_T^{\ne 0}|_F) \le 2(\rho_T(F) - 1) \le 2(m-1)$, so Reed–Muller minimum distance gives $|\mathrm{supp}_F(P_T^{\ne 0})| \ge 2^{d - 2(\rho_T(F)-1)} \ge 2^{d - 2(m-1)}$. On $F \setminus ((F \cap \Lambda_k) \cup (F \cap U_{\le T_*}) \cup \bigcup_{l \in H \setminus T}(F \cap A_l)) \subseteq (C_T^H \setminus U_{\le T_*}) \setminus \Lambda_k$, `S2621(1)` gives $g_T^H(x) = 0$, proving the support inclusion and cardinality inequality. When $d \ge T_* + 2(m-1) + \lceil\log_2(4|L|)\rceil$ and $2^{d - 2(m-1) - 2} > D_k(d)$, we have $D_k(d) < \frac{1}{4} 2^{d - 2(m-1)}$ and $|F \cap U_{\le T_*}| \le |L| 2^{T_*} \le \frac{1}{4} 2^{d - 2(m-1)}$, so $|\bigcup_{l \in H \setminus T}(F \cap A_l)| > \frac{1}{2} 2^{d - 2(m-1)}$, giving the Kraft lower bound and minimum codimension bound (with $\mathrm{codim} \ge 2$ by Theorem 4.1(1), `S2944`).
(2) Immediate by downward induction from (1), since $\dim(F_*(T,a) \cap A_l) = \dim F_*(T,a) - \mathrm{codim}_{F_*(T,a)}(F_*(T,a) \cap A_l) \ge d - (2(m-1) + \lceil\log_2 M\rceil + 1) > d_{\mathrm{cut}}^{\mathrm{par}}(m+1)$ whenever $d > d_{\mathrm{cut}}^{\mathrm{par}}(m)$. $\blacksquare$

---

## 5. Hierarchical Pair/Triple Absorption of Low 4-Cells, Odd-Parity Hyperplane $\mathrm{Ov}_5$ Forcing, and General-$m$ Jump-Cell Slicing (`S2947`, `S2948`, `S2949`) {#sec-5}

Theorem 2.1 (`S2941`) and Theorem 2.2 (`S2942`) eliminate all high-dimension 3-cells and 4-cells ($\dim F_*(T,a) > T_*^{(4)}$) at zero closure cost. We now extend `S2803` and `S2804` to analyze the residual **low-dimension 4-cells** $\mathrm{Ov}_4^{\mathrm{lo}}(H_{\mathrm{deep}}, T_*^{(4)})$ and general low-dimension $m$-cells $\mathrm{Ov}_m^{\mathrm{lo}}(H_{\mathrm{deep}}, T_*(\mu_0))$.

### Theorem 5.1 (`S2947`: Hierarchical Leader-Pair and Triple Absorption of Low-Dimension 4-Cells and High-Triple Kraft Exclusion) {#thm-51}

In the setting of Theorem 2.1 (`S2941`) with cutoff $T_*^{(4)}$, fix any codimension threshold $c_* \ge 1$ and define the triple-flat and pair-flat dimension cutoffs
$$d_3^* := T_*^{(4)} + c_* + 1, \qquad d_2^* := d_3^* + c_* = T_*^{(4)} + 2c_* + 1.$$
Then:

1. **(Simultaneous Absorption of All 3-Cells and 4-Cells on Low-Dimension Pairs $\dim A_{12} \le d_2^*$ — Collapsing $\binom{M}{4} + \binom{M}{3} \to \binom{M}{2}$):**
   For any pair $\{l_1, l_2\} \in \binom{H_{\mathrm{deep}}}{2}$ with $\dim A_{12} \le d_2^*$, **every** 3-cell $T_3 \supseteq \{l_1, l_2\}$ and **every** 4-cell $T_4 \supseteq \{l_1, l_2\}$ (and more generally every $m$-cell $T_m \supseteq \{l_1, l_2\}$ for all $m \ge 3$) satisfies $\Omega_{T_m}^\circ \subseteq A_{T_m} \subseteq A_{12}$. Thus the single pair flat $A_{12}$ simultaneously covers
   $$\bigcup_{m \ge 3} \ \bigcup_{\substack{T_m \in \binom{H_{\mathrm{deep}}}{m} \\ T_m \supseteq \{l_1, l_2\}}} \Omega_{T_m}^\circ \;\subseteq\; A_{12}$$
   at total degree-$k$ closure capacity $h_{A_{12}}(k) = D_k(\dim A_{12}) \le D_k(d_2^*)$ (collapsing up to $\binom{M_{\mathrm{deep}}-2}{2} + (M_{\mathrm{deep}}-2)$ four-cells and three-cells into $1$ flat!).

2. **(Simultaneous Absorption of All 4-Cells on Low-Dimension Triples $\dim A_{123} \le d_3^*$ — Collapsing $\binom{M}{4} \to \binom{M}{3}$):**
   For any triple $T_3 = \{l_1, l_2, l_3\} \in \binom{H_{\mathrm{deep}}}{3}$ with $\dim A_{123} \le d_3^*$, **every** fourth piece $l_4 \in H_{\mathrm{deep}} \setminus T_3$ satisfies $\Omega_{T_3 \cup \{l_4\}}^\circ \subseteq A_{T_3 \cup \{l_4\}} \subseteq A_{123}$. Thus the single triple flat $A_{123}$ simultaneously covers $\Omega_{T_3}^\circ \cup \bigcup_{l_4 \in H_{\mathrm{deep}}\setminus T_3} \Omega_{T_3 \cup \{l_4\}}^\circ$ at total closure capacity $h_{A_{123}}(k) = D_k(\dim A_{123}) \le D_k(d_3^*)$.

3. **(Automatic Kraft Subcriticality of Low-Dimension 4-Cells Inside High-Dimension Triples $\dim A_{123} > d_3^*$):**
   Let $T_3 = \{l_1, l_2, l_3\} \in \binom{H_{\mathrm{deep}}}{3}$ have $\dim A_{123} > d_3^* = T_*^{(4)} + c_* + 1$. For every $l_4 \in H_{\mathrm{deep}} \setminus T_3$ and $a \in W_{T_3 \cup \{l_4\}}^{\mathrm{act}}$:
   - If $\dim F_*(T_3 \cup \{l_4\}, a) > T_*^{(4)}$, then $\Omega_{T_3 \cup \{l_4\}, a}^\circ$ is **pruned at zero cost** by Theorem 2.1 (`S2941`).
   - If $\dim F_*(T_3 \cup \{l_4\}, a) \le T_*^{(4)}$, then inside $A_{123}$, the parity hull $F_*(T_3 \cup \{l_4\}, a) \subseteq A_{123}$ has codimension
     $$\mathrm{codim}_{A_{123}}\big(F_*(T_3 \cup \{l_4\}, a)\big) = \dim A_{123} - \dim F_*(T_3 \cup \{l_4\}, a) \ge (T_*^{(4)} + c_* + 2) - T_*^{(4)} = c_* + 2.$$
     Since $|W_{T_3 \cup \{l_4\}}^{\mathrm{act}}| \le 4$ by Theorem 3.1(2) (`S2943`), the total Kraft weight inside $A_{123}$ of **all** low-dimension 4-cell parity hulls extending $T_3$ satisfies
     $$\sum_{l_4 \in H_{\mathrm{deep}}\setminus T_3} \ \sum_{\substack{a \in W_{T_3 \cup \{l_4\}}^{\mathrm{act}} \\ \dim F_*(T_3 \cup \{l_4\}, a) \le T_*^{(4)}}} \frac{\big|F_*(T_3 \cup \{l_4\}, a)\big|}{|A_{123}|} \;\le\; 4 M_{\mathrm{deep}} \cdot 2^{-(c_* + 2)} \;\le\; 2^{-4} = \frac{1}{16} \qquad \big(\text{for } c_* \ge \lceil\log_2 M_{\mathrm{deep}}\rceil + 4\big).$$

*Proof.*
(1) and (2) follow immediately from $A_T \subseteq A_S$ for $S \subseteq T$ and monotonicity of $h_E(k)$ (`S2345` §5.1). For (3), each low-dimension parity hull $F_*(T_3 \cup \{l_4\}, a)$ has size $2^{\dim F_*(T_3 \cup \{l_4\}, a)} \le 2^{T_*^{(4)}}$, while $|A_{123}| = 2^{\dim A_{123}} \ge 2^{T_*^{(4)} + c_* + 2}$. By Theorem 3.1(2) (`S2943`), at most $4$ parity fibres $a$ are realized per $l_4 \in H_{\mathrm{deep}} \setminus T_3$, so summing over all $l_4$ gives at most $4 M_{\mathrm{deep}} 2^{-(c_*+2)} \le 2^{-4}$ when $c_* \ge \lceil\log_2 M_{\mathrm{deep}}\rceil + 4$. $\blacksquare$

---

### Theorem 5.2 (`S2948`: Odd-Parity Hyperplane Covering on Deep 4-Cells and 5-Overlap Density Forcing) {#thm-52}

Let $T = \{l_1, l_2, l_3, l_4\} \in \binom{H_{\mathrm{deep}}}{4}$ be an equi-valuation 4-tuple ($e_1 = e_2 = e_3 = e_4 = e \ge e_{\mathrm{sh}} + 3$) with $d_T := \dim A_T \ge T_*^{(4)} + \lceil\log_2(8|L|+1)\rceil + 1$ such that the linear parity sum $L_T(x) := \sum_{j=1}^4 \tilde{\lambda}_{l_j}(x) \bmod 2$ is non-constant on $A_T$, and define the **odd-parity affine hyperplane**
$$H_T^{\mathrm{odd}} := \big\{x \in A_T : \tilde{\lambda}_{l_1}(x) + \tilde{\lambda}_{l_2}(x) + \tilde{\lambda}_{l_3}(x) + \tilde{\lambda}_{l_4}(x) \equiv 1 \pmod 2\big\}, \qquad \dim H_T^{\mathrm{odd}} = d_T - 1.$$
Then:

1. **(Exact Valuation $-(e-1)$ and 4-Cell Emptiness on $H_T^{\mathrm{odd}}$):**
   By `S2683(1)`, at every $x \in H_T^{\mathrm{odd}}$, the 4-term sum $\sum_{j=1}^4 c_{l_j}\tau_{l_j}(x)$ satisfies $\varpi^e \sum_{j=1}^4 c_{l_j}\tau_{l_j}(x) \equiv i\varpi \pmod{\varpi^2 R}$, hence has exact $\varpi$-valuation $-(e - 1) \le -(e_{\mathrm{sh}} + 2) < -e_{\mathrm{sh}}$ everywhere on $H_T^{\mathrm{odd}}$. Consequently:
   - $H_T^{\mathrm{odd}} \cap \Omega_T^\circ = \emptyset$ (no 4-cell points exist on $H_T^{\mathrm{odd}} \setminus U_{\le T_*^{(4)}}$!);
   - Every point $x \in H_T^{\mathrm{odd}} \setminus U_{\le T_*^{(4)}}$ must be punctured by at least one fifth deep piece $l_5 \in H_{\mathrm{deep}} \setminus T$, so
     $$H_T^{\mathrm{odd}} \setminus U_{\le T_*^{(4)}} \;\subseteq\; H_T^{\mathrm{odd}} \cap \mathrm{Ov}_5(H_{\mathrm{deep}}) = \bigcup_{l_5 \in H_{\mathrm{deep}} \setminus T} \big(H_T^{\mathrm{odd}} \cap A_{l_5}\big)!$$
   - Furthermore, on any 5-cell $T \cup \{l_5\}$ meeting $H_T^{\mathrm{odd}} \setminus U_{\le T_*^{(4)}}$ with $e_{l_5} \le e$, cancellation of the $-(e-1)$ valuation requires $e_{l_5} = e - 1$!

2. **(5-Overlap / 6-Overlap Covering Dichotomy on $H_T^{\mathrm{odd}}$):**
   For each $l_5 \in H_{= e - 1}$, let $S_{l_5} := H_T^{\mathrm{odd}} \cap A_{l_5}$ and $c^{\mathrm{odd}}(l_5) := \mathrm{codim}_{H_T^{\mathrm{odd}}}(S_{l_5})$. Then
   $$\sum_{l_5 \in H_{= e - 1} : S_{l_5} \ne \emptyset} 2^{-c^{\mathrm{odd}}(l_5)} \;\ge\; \frac{7}{8} - \frac{\big|H_T^{\mathrm{odd}} \cap \mathrm{Ov}_6(H_{\mathrm{deep}})\big|}{2^{d_T - 1}}.$$
   In particular, either $|H_T^{\mathrm{odd}} \cap \mathrm{Ov}_6(H_{\mathrm{deep}})| \ge \frac{3}{8} 2^{d_T - 1}$, or there exists $l_5 \in H_{= e - 1}$ with $\dim(A_T \cap A_{l_5}) \ge d_T - \lceil\log_2|H_{= e-1}|\rceil - 2$; and if $H_T^{\mathrm{odd}} \cap \mathrm{Ov}_6(H_{\mathrm{deep}}) = \emptyset$, the non-empty subflats $\{S_{l_5}\}_{l_5 \in H_{= e-1}}$ are **pairwise disjoint** in $H_T^{\mathrm{odd}}$.

*Proof.*
(1) By `S2683(1)`, $\varpi^e \sum_{j=1}^4 c_{l_j}\tau_{l_j}(x) \equiv \tau_{l_1}(x)\big(i\varpi(\sum_{j=1}^4 \tilde{\lambda}_{l_j}(x) \bmod 2) + \varpi^2(\sum_{j=1}^4 \tilde{q}_{l_j}(x) \bmod 2)\big) \pmod{\varpi^3 R}$. On $H_T^{\mathrm{odd}}$, $\sum_{j=1}^4 \tilde{\lambda}_{l_j}(x) \equiv 1 \pmod 2$, so the $\varpi^1$-term is a unit times $\varpi$, giving exact valuation $1 - e \le -e_{\mathrm{sh}} - 2 < -e_{\mathrm{sh}}$. Hence $H_T^{\mathrm{odd}} \cap \Omega_T^\circ = \emptyset$, and every $x \in H_T^{\mathrm{odd}} \setminus U_{\le T_*^{(4)}}$ lies in $\mathrm{Ov}_5(H_{\mathrm{deep}})$. On a 5-cell $T \cup \{l_5\}$ with $e_{l_5} \le e$, $v_\varpi(c_{l_5}\tau_{l_5}(x)) = -e_{l_5}$ must equal $-(e-1)$ to cancel the sum modulo $\varpi^{-e_{\mathrm{sh}}} R$, so $e_{l_5} = e - 1$.
(2) Identical to the proof of Theorem 5.1 of Route 26 (`S2804`), replacing $H_{12}^{\mathrm{odd}}$ by $H_T^{\mathrm{odd}}$ and $\mathrm{Ov}_4$ by $\mathrm{Ov}_6$. $\blacksquare$

---

### Theorem 5.3 (`S2949`: General-$m$ Hierarchical Jump-Cell Decomposition and Kraft Subcriticality Across Levels $2 \le j \le \mu_0$) {#thm-53}

In the setting of Theorem 2.2 (`S2942`) with $\mu_0 \in \{3, \dots, 8\}$ and cutoff $T_*(\mu_0)$, fix a non-increasing sequence of dimension thresholds
$$d_2^* \ge d_3^* \ge \dots \ge d_{\mu_0 - 1}^* \ge d_{\mu_0}^* := T_*(\mu_0)$$
with step gaps $c_j^* := d_j^* - d_{j+1}^* - 1 \ge 1$ ($2 \le j \le \mu_0 - 1$). Then:

1. **(Hierarchical Absorption vs. Codimension-Jump Partition of $\bigcup_{m=3}^{\mu_0} \mathrm{Ov}_m^{\mathrm{lo}}$):**
   Every realized low-dimension parity hull $F_*(T,a)$ ($3 \le |T| = m \le \mu_0$, $\Omega_{T,a}^\circ \ne \emptyset$, $\dim F_*(T,a) \le T_*(\mu_0)$) satisfies one of:
   - **(Low-Ancestor Absorption at Level $j \in \{2, \dots, m-1\}$):** There exists a subset $S \subset T$ of size $|S| = j \in \{2, \dots, m-1\}$ with $\dim A_S \le d_j^*$, in which case $\Omega_{T,a}^\circ \subseteq F_*(T,a) \subseteq A_T \subseteq A_S$ is absorbed into the family $\mathcal{P}_{j, \mathrm{lo}}^{\max}(H_{\mathrm{deep}}, d_j^*)$ of inclusion-maximal low $j$-wise intersection flats of dimension $\le d_j^*$; OR
   - **(Pure Codimension-Jump $m$-Cell):** Every proper subset $S \subset T$ of size $j \in \{2, \dots, m-1\}$ has $\dim A_S > d_j^*$, while $\dim F_*(T,a) \le T_*(\mu_0) = d_{\mu_0}^*$. Denoting by $\mathcal{T}_{m, \mathrm{jump}}^{\max}(H_{\mathrm{deep}}, \mathbf{d}^*)$ the family of inclusion-maximal parity hulls $F_*(T,a)$ of pure codimension-jump $m$-cells, we have unconditionally:
     $$\binom{n}{k} \le |L| D_k\big(T_*(\mu_0)\big) + \sum_{j=2}^{\mu_0 - 1} \big|\mathcal{P}_{j, \mathrm{lo}}^{\max}(H_{\mathrm{deep}}, d_j^*)\big| D_k(d_j^*) + \sum_{m=3}^{\mu_0} \big|\mathcal{T}_{m, \mathrm{jump}}^{\max}(H_{\mathrm{deep}}, \mathbf{d}^*)\big| D_k\big(T_*(\mu_0)\big) + h_{\mathrm{Ov}_{\mu_0+1}(H_{\mathrm{deep}}) \setminus U_{\le T_*(\mu_0)}}(k).$$

2. **(Kraft Subcriticality of Jump $m$-Cells Inside Any High $(m-1)$-Flat $A_{T_{m-1}}$):**
   For any $(m-1)$-tuple $T_{m-1} \in \binom{H_{\mathrm{deep}}}{m-1}$ with $\dim A_{T_{m-1}} > d_{m-1}^*$, every low-dimension $m$-cell parity hull $F_*(T_{m-1} \cup \{l_m\}, a)$ ($\dim \le T_*(\mu_0)$) has codimension $\ge d_{m-1}^* + 1 - T_*(\mu_0)$ in $A_{T_{m-1}}$, so the union of all such low-dimension $m$-cell hulls inside $A_{T_{m-1}}$ has Kraft density at most $2^{m-1} M_{\mathrm{deep}} 2^{-(d_{m-1}^* + 1 - T_*(\mu_0))}$.

*Proof.*
(1) For each realized $(T,a)$ with $3 \le |T| = m \le \mu_0$ and $\dim F_*(T,a) \le T_*(\mu_0)$, either some subset $S \subset T$ ($2 \le |S| = j \le m-1$) has $\dim A_S \le d_j^*$ (so $F_*(T,a) \subseteq A_S$ is covered by $\mathcal{P}_{j, \mathrm{lo}}^{\max}(H_{\mathrm{deep}}, d_j^*)$), or $\dim A_S > d_{|S|}^*$ for all $S \subset T$ ($2 \le |S| \le m-1$), placing $F_*(T,a)$ in $\mathcal{T}_{m, \mathrm{jump}}^{\max}(H_{\mathrm{deep}}, \mathbf{d}^*)$. Combining with Theorem 2.2(3) (`S2942`) gives the inequality.
(2) There are at most $M_{\mathrm{deep}}$ choices of $l_m \in H_{\mathrm{deep}} \setminus T_{m-1}$ and at most $|W_{T_{m-1}\cup\{l_m\}}| = 2^{m-1}$ parity fibres per $l_m$, each of size $\le 2^{T_*(\mu_0)} \le 2^{-(d_{m-1}^* + 1 - T_*(\mu_0))} |A_{T_{m-1}}|$. $\blacksquare$

---

## 6. Integration of `S2902`–`S2905` ($\mu_0 = 8$ Ceilings), Isotropic-Coset Zero-Crosstalk Pruning, and Congruence-Class Domino Absorption (`S2950`, `S2951`, `S2952`, `S2953`) {#sec-6}

We now connect Agent 31's `S2900`–`S2906` ($\mu_0 = 8$ single-flat and punctured-cell theorems), Agent 04's `S2262` (isotropic-coset closure), and Agent 03's `S2342`–`S2343` (pair-web component collapse) to our zero-crosstalk pruning framework.

### Theorem 6.1 (`S2950`: Direct Full-Hull Single-Flat and Kraft-Punctured Zero-Crosstalk Pruning up to $\mu_0 = 8$ Using `S2902`–`S2905`) {#thm-61}

Let $\mu_0 \in \{3, 4, 5, 6, 7, 8\}$ and $T \in \binom{H_{\mathrm{deep}}}{m}$ ($3 \le m \le \mu_0$) be a realized deep $m$-cell off $U_{\le T_*}$ with full cell affine hull $F_*(T) := \mathrm{aff}_{\mathbb{F}_2}(\Omega_T^\circ) \subseteq A_T$ (without splitting into $2^{r_\lambda(T)}$ parity fibres!).

1. **(Single-Hull Zero-Crosstalk Replacement Under `S2902`/`S2904`/`S2905`):**
   Suppose that on $F_*(T)$, either:
   - **(a)** $F_*(T) \cap \mathrm{Ov}_{m+1}(H_{\mathrm{deep}}) = \emptyset$ and $F_*(T) \cap U_{\le T_*} = \emptyset$ (unpunctured cell hull, which holds automatically at $m = \mu_0$ off $\mathrm{Ov}_{\mu_0+1} \cup U_{\le T_*}$), or
   - **(b)** the punctures of $\Omega_T^\circ$ inside $F_*(T)$ have at most $1$ subflat ($k = 1$), or have Kraft sum $K < 1$ with a full-rank unpunctured slice (`S2905(2)`), or at $m = 7$ puncture a separating 3-flat in at most 1 point (`S2905(3)`).
   Then by `S2161` ($m \le 5$), `S2465` ($m = 6$), and `S2902`–`S2905` ($m \in \{7, 8\}$), the true deep sum $t_{\mathrm{deep}}|_{\Omega_T^\circ} \in (\varpi^{-e_{\mathrm{sh}}} R)^{\Omega_T^\circ}$ extends directly to a single-flat combination on $F_*(T)$ (or $A_T$) with coefficients in
   $$\varpi^{-\big(e_{\mathrm{sh}} + 2\lceil\log_2 m\rceil\big)} R \subseteq \varpi^{-(e_{\mathrm{sh}} + 6)} R \qquad (\forall m \le 8),$$
   requiring **only $1$ affine flat $F_*(T)$ per $m$-cell $T$** (instead of $2^{r_\lambda(T)}$ parity hulls $F_*(T,a)$!).

2. **(Hybrid Full-Hull / Parity-Hull Zero-Crosstalk Web through $\mu_0 = 8$):**
   For any $m \in \{3, \dots, 8\}$ and $T \in \binom{H_{\mathrm{deep}}}{m}$, using $F_*(T)$ (1 flat) whenever $T$ satisfies (1) and falling back to the parity hulls $\{F_*(T,a)\}_{a \in W_T^{\mathrm{act}}}$ (`S2942`) otherwise, every high-dimension cell ($\dim F_*(T) > T_*(\mu_0)$ or $\dim F_*(T,a) > T_*(\mu_0)$) is eliminated at **zero closure cost** at depth $e_*(\mu_0) \le e_{\mathrm{sh}} + 6$ for all $\mu_0 \le 6$ (and $\mu_0 \in \{7, 8\}$ when $m = 7$ cells satisfy (1)), and at depth $e_*(\mu_0) \le e_{\mathrm{sh}} + 8$ unconditionally for all $\mu_0 \le 8$ (`S2221(3)`).

*Proof.*
When $T$ satisfies (1a) or (1b), `S2161`, `S2465`, `S2902`, `S2904`, and `S2905` bound the relative exponent of $V_T|_{\Omega_T^\circ}$ on $F_*(T)$ by $a_{\max}(V_{T, \Omega_T^\circ}) \le 2\lceil\log_2 m\rceil \le 6$ for all $m \le 8$ (using subflat character rays in $L_{\mathrm{char}}(V_T) \subseteq L_S(V_T)$ whose supporting subflats inside $F_*(T)$ have codimension $\le 3$, hence dimension $\ge \dim F_*(T) - 3 > T_*(\mu_0)$ whenever $\dim F_*(T) > T_*(\mu_0) + 3$). When $T$ does not satisfy (1), passing to the parity hulls $F_*(T,a)$ reduces the phases to real $\{\pm 1\}$-signs (`S2940(4)`), where `S2221` gives $s_{\mathbb{R}}(m) \le 6$ for $m \le 6$, $s_{\mathbb{R}}(7) = 8$ for arbitrary punctured $m = 7$, and $a_{\max} \le 6$ for unpunctured $m = 8$ off $\mathrm{Ov}_9$. $\blacksquare$

---

### Theorem 6.2 (`S2951`: Zero-Crosstalk Isotropic-Coset High-Cell Pruning Achieving Depth $e_{\mathrm{sh}} + 2\lceil\log_2 \mu_0\rceil$ for All $\mu_0$) {#thm-62}

For any integer $\mu_0 \ge 3$ and any realized $m$-cell parity fibre $\Omega_{T,a}^\circ$ ($3 \le |T| = m \le \mu_0$), let $U_{T,a} \le \mathrm{dir}(F_*(T,a))$ be a maximal common isotropic subspace for the polar bilinear forms $\{B_{q_l}\}_{l \in T}$ on $F_*(T,a)$, of codimension $c_{\mathrm{iso}}(T,a) := \dim F_*(T,a) - \dim U_{T,a}$. Partition $\Omega_{T,a}^\circ = \bigsqcup_{\beta \in F_*(T,a)/U_{T,a}} \Omega_{T,a,\beta}^\circ$ along the $2^{c_{\mathrm{iso}}(T,a)}$ affine cosets of $U_{T,a}$, and let $F_*(T,a,\beta) := \mathrm{aff}_{\mathbb{F}_2}(\Omega_{T,a,\beta}^\circ) \subseteq A_{T,a,\beta}$. Then:

1. **(Universal $2\lceil\log_2 m\rceil$ Depth on Unpunctured / Low-Punctured Isotropic Coset Hulls for Arbitrary $m$):**
   On each $F_*(T,a,\beta)$, all restricted phases $\{\tau_l|_{F_*(T,a,\beta)}\}_{l \in T}$ are **affine $\mathbb{F}_2$-characters up to a common unit phase $\tau_{l_1}$ and $\mu_4$ constants** (`S2262(1)`). Consequently, by `S0424` and `S2262(1)`, whenever $F_*(T,a,\beta)$ contains an unpunctured separating subflat of dimension $\le \lceil\log_2 m\rceil$ (or a single-point-punctured separating subflat for odd $m$ by `S2165`), $t_{\mathrm{deep}}|_{\Omega_{T,a,\beta}^\circ}$ is represented on $F_*(T,a,\beta)$ by $\sum_{l \in T} f_{l,T,a,\beta}\tau_l$ with
   $$f_{l,T,a,\beta} \in \varpi^{-\big(e_{\mathrm{sh}} + 2\lceil\log_2 m\rceil\big)} R \qquad \forall m \ge 3!$$

2. **(Zero Crosstalk of Isotropic Coset Hulls Outside $\mathrm{Ov}_{m+1}(H_{\mathrm{deep}})$):**
   Because distinct cosets $\beta \ne \beta'$ of $U_{T,a}$ in $F_*(T,a)$ are disjoint ($F_*(T,a,\beta) \cap F_*(T,a,\beta') = \emptyset$), the isotropic coset hulls $\{F_*(T,a,\beta)\}_{|T|=m, a, \beta}$ have **strictly disjoint supports outside $\mathrm{Ov}_{m+1}(H_{\mathrm{deep}})$**, and every high-dimension isotropic coset hull ($\dim F_*(T,a,\beta) > T_*^{\mathrm{icell}}(\mu_0) := a_N - 1 + \lceil\frac{k}{2}(e_{\mathrm{sh}} + 2\lceil\log_2 \mu_0\rceil + 3)\rceil$) is pruned at **zero closure cost**.

*Proof.*
On each affine coset of $U_{T,a}$, the quadratic forms $q_l - q_{l_1}$ have zero polar bilinear form, hence are affine linear on the coset (`S2262(1)`). By `S0424`, the Smith exponent of affine $\{\pm 1\}$-characters of rank $\le m$ on a single flat is at most $2\lceil\log_2 m\rceil$ for all $m \ge 1$. Disjointness of distinct cosets $\beta \ne \beta'$ inside $A_{T,a}$ combined with Lemma 1.1(2) (`S2940`) gives zero crosstalk outside $\mathrm{Ov}_{m+1}(H_{\mathrm{deep}})$. $\blacksquare$

---

### Theorem 6.3 (`S2952`: Congruence-Class Pair-Web Upgrade and Exact Zero-Residual Absorption of Paired Deep 4-Cells) {#thm-63}

In the $\varpi^3$-normalized setting of `S2342`–`S2343`, let $H_{\ge e_{\mathrm{sh}}+3} := \{l \in H_{\mathrm{deep}} : e_l \ge e_{\mathrm{sh}} + 3\}$ and define on $H_{\ge e_{\mathrm{sh}}+3}$ the **shallow-congruence equivalence relation**
$$l \equiv_{\mathrm{sh}} l' \quad \Longleftrightarrow \quad c_l - c_{l'} \in \varpi^{-e_{\mathrm{sh}}} R.$$
For each equivalence class $\mathcal{C} \subseteq H_{\ge e_{\mathrm{sh}}+3}$ of $\equiv_{\mathrm{sh}}$, choose a single root representative $l_0(\mathcal{C}) \in \mathcal{C}$, and define the **congruence-class pair-web coefficients**
$$\tilde{c}_l := \begin{cases} c_l - c_{l_0(\mathcal{C})} & \text{if } l \in \mathcal{C} \subseteq H_{\ge e_{\mathrm{sh}}+3}, \\ c_l & \text{if } l \in H_{\mathrm{deep}} \setminus H_{\ge e_{\mathrm{sh}}+3} \ \ (e_l \in \{e_{\mathrm{sh}}+1, e_{\mathrm{sh}}+2\}). \end{cases}$$
Let $\widetilde{G}_H^{(2)}(x) := \sum_{l \in H_{\mathrm{sh}}} c_l s_l(x) + \sum_{l \in H_{\mathrm{deep}}} \tilde{c}_l s_l(x)$. Then:

1. **(Strict Strengthening of `S2343` with Universal Congruence-Class Difference Preservation):**
   Every $\tilde{c}_l \in \varpi^{-(e_{\mathrm{sh}}+2)} R$ (with $\tilde{c}_l \in \varpi^{-e_{\mathrm{sh}}} R$ for all $l \in H_{\ge e_{\mathrm{sh}}+3}$), $\widetilde{G}_H^{(2)}(x) = \mathbf{1}_{\Lambda_k}(x)$ for all $x \in \mathbb{F}_2^n \setminus (U_{\le T_*} \cup \mathrm{Ov}_3(H_{\mathrm{deep}}))$, and for **every** pair $l, l' \in H_{\ge e_{\mathrm{sh}}+3}$ satisfying $c_l - c_{l'} \in \varpi^{-e_{\mathrm{sh}}} R$ (whether or not $\{l, l'\}$ is a 2-cell edge in $\Gamma_2^{\mathrm{deep}}$!):
   $$\tilde{c}_l - \tilde{c}_{l'} = c_l - c_{l'} \in \varpi^{-e_{\mathrm{sh}}} R.$$

2. **(Exact Zero-Residual Absorption of All Coherent-Leader Type $(2+2)$ 4-Cells with Gap $\delta \ge 2$):**
   Let $T = \{l_1, l_2, l_3, l_4\} \in \binom{H_{\mathrm{deep}}}{4}$ be any realized Type $(2+2)$ 4-cell ($e_1 = e_2 > e_3 = e_4 \ge e_{\mathrm{sh}} + 1$) with gap $\delta = e_1 - e_3 \ge 2$ and $l_1 \equiv_{\mathrm{sh}} l_2$ ($c_{l_1} - c_{l_2} \in \varpi^{-e_{\mathrm{sh}}} R$).
   - If $e_3 = e_4 \ge e_{\mathrm{sh}} + 3$: By `S2683(3b)`, at every $x \in \Omega_T^\circ$ we have $\tau_{l_2}(x) = -\tau_{l_1}(x)$, $\tau_{l_4}(x) = -\tau_{l_3}(x)$, AND $c_{l_3} - c_{l_4} \in \varpi^{-e_{\mathrm{sh}}} R$ (so $l_3 \equiv_{\mathrm{sh}} l_4$!). Consequently, by (1), both $\tilde{c}_{l_1} - \tilde{c}_{l_2} = c_{l_1} - c_{l_2}$ and $\tilde{c}_{l_3} - \tilde{c}_{l_4} = c_{l_3} - c_{l_4}$ hold automatically!
   - If $e_3 = e_4 \in \{e_{\mathrm{sh}} + 1, e_{\mathrm{sh}} + 2\}$: Then $\tau_{l_2}(x) = -\tau_{l_1}(x)$ and $\tilde{c}_{l_1} - \tilde{c}_{l_2} = c_{l_1} - c_{l_2}$, while $\tilde{c}_{l_3} = c_{l_3}$ and $\tilde{c}_{l_4} = c_{l_4}$ by definition!
   - In **BOTH** cases, at **every** point $x \in \Omega_T^\circ$:
     $$\widetilde{G}_H^{(2)}(x) = t_{\mathrm{sh}}^H(x) + \sum_{l \in T} \tilde{c}_l \tau_l(x) = t_{\mathrm{sh}}^H(x) + \sum_{l \in T} c_l \tau_l(x) = \mathbf{1}_{\Lambda_k}(x) \qquad \forall x \in \Omega_T^\circ!$$
     That is, **the 4-cell residual correction $\tilde{h}_{T,a}$ is IDENTICALLY ZERO on $\Omega_T^\circ$, and $\Omega_T^\circ$ is 100% absorbed by the 1-flat pair-web $\widetilde{G}_H^{(2)}$ with ZERO 4-cell pieces added (even when $\dim F_*(T,a) \le T_*$!)**.

3. **(Exact Zero-Residual Absorption of Paired Equi-Valuation Type $(4)$ 4-Cells):**
   Similarly, for any Type $(4)$ 4-cell $T = \{l_1, l_2, l_3, l_4\} \in \binom{H_{\mathrm{deep}}}{4}$ ($e_1 = e_2 = e_3 = e_4$) and parity fibre $\Omega_{T,a}^\circ$ on which $\tau_{l_2} = -\tau_{l_1}$, $\tau_{l_4} = -\tau_{l_3}$, $l_1 \equiv_{\mathrm{sh}} l_2$, and $l_3 \equiv_{\mathrm{sh}} l_4$, we have $\widetilde{G}_H^{(2)}(x) = \mathbf{1}_{\Lambda_k}(x)$ identically on $\Omega_{T,a}^\circ$ with **zero** 4-cell correction!

*Proof.*
(1) Since $\varpi^{-e_{\mathrm{sh}}} R$ is an additive subgroup of $\mathbb{Q}(i)$, $\equiv_{\mathrm{sh}}$ is an equivalence relation on $H_{\ge e_{\mathrm{sh}}+3}$. By `S2342(3)`, every 2-cell edge $\{l_1, l_2\} \in E(\Gamma_2^{\mathrm{deep}})$ in $H_{\ge e_{\mathrm{sh}}+3}$ satisfies $c_{l_1} - c_{l_2} \in \varpi^{-e_{\mathrm{sh}}} R$, hence $l_1 \equiv_{\mathrm{sh}} l_2$. Thus picking one root $l_0(\mathcal{C})$ per $\equiv_{\mathrm{sh}}$-class preserves $\tilde{c}_{l_1} - \tilde{c}_{l_2} = c_{l_1} - c_{l_2}$ on every 2-cell edge (so `S2343` holds verbatim), while also ensuring $\tilde{c}_l - \tilde{c}_{l'} = (c_l - c_{l_0(\mathcal{C})}) - (c_{l'} - c_{l_0(\mathcal{C})}) = c_l - c_{l'}$ for **every** pair $l \equiv_{\mathrm{sh}} l'$ in $H_{\ge e_{\mathrm{sh}}+3}$.
(2)–(3) On $\Omega_T^\circ$, since $\tau_{l_2}(x) = -\tau_{l_1}(x)$ and $\tilde{c}_{l_1} - \tilde{c}_{l_2} = c_{l_1} - c_{l_2}$, we have $\tilde{c}_{l_1}\tau_{l_1}(x) + \tilde{c}_{l_2}\tau_{l_2}(x) = (\tilde{c}_{l_1} - \tilde{c}_{l_2})\tau_{l_1}(x) = (c_{l_1} - c_{l_2})\tau_{l_1}(x) = c_{l_1}\tau_{l_1}(x) + c_{l_2}\tau_{l_2}(x)$. For the lower pair $\{l_3, l_4\}$, if $e_3 = e_4 \le e_{\mathrm{sh}} + 2$ then $\tilde{c}_{l_3} = c_{l_3}$ and $\tilde{c}_{l_4} = c_{l_4}$ directly; if $e_3 = e_4 \ge e_{\mathrm{sh}} + 3$ then `S2683(3b)` gives $\tau_{l_4}(x) = -\tau_{l_3}(x)$ and $c_{l_3} - c_{l_4} \in \varpi^{-e_{\mathrm{sh}}} R$ ($l_3 \equiv_{\mathrm{sh}} l_4$), so $\tilde{c}_{l_3}\tau_{l_3}(x) + \tilde{c}_{l_4}\tau_{l_4}(x) = c_{l_3}\tau_{l_3}(x) + c_{l_4}\tau_{l_4}(x)$ as well. $\blacksquare$

---

### Theorem 6.4 (`S2953`: General-$2m$ Domino Cascade Absorption of Tiered $(2+2+\dots+2)$ Deep Cells and $(2m+1)$-Cell Extinction) {#thm-64}

Under the congruence-class pair-web exchange $\widetilde{G}_H^{(2)}$ of Theorem 6.3 (`S2952`), let $T \subseteq H_{\mathrm{deep}}$ be a deep cell whose pieces are ordered by non-increasing depth $e_1 \ge e_2 \ge \dots \ge e_{|T|} \ge e_{\mathrm{sh}} + 1$:

1. **(General Tiered $(2+2+\dots+2)$ $2m$-Cell Domino Cascade Absorption):**
   Suppose $|T| = 2m$ ($m \ge 1$) has $m$ valuation tiers $e_{2j-1} = e_{2j}$ ($1 \le j \le m$) with inter-tier gaps $\delta_j := e_{2j} - e_{2j+1} \ge 2$ ($1 \le j \le m-1$). If every tier $j \in \{1, \dots, m-1\}$ has $e_{2j-1} \ge e_{\mathrm{sh}} + 3$ and coherent top pair $l_1 \equiv_{\mathrm{sh}} l_2$ (and inductively if $e_{2j-1} - e_{2j+1} = 2$ we also have $l_{2j-1} \equiv_{\mathrm{sh}} l_{2j}$; for $\delta_j \ge 3$ and $e_{2j-1} \ge e_{\mathrm{sh}}+3$, $l_{2j-1} \equiv_{\mathrm{sh}} l_{2j}$ is forced on every previous tier!), then on $\Omega_T^\circ$:
   - Every tier $j \in \{1, \dots, m-1\}$ satisfies $\tau_{l_{2j}}(x) = -\tau_{l_{2j-1}}(x)$ and $\tilde{c}_{l_{2j-1}} - \tilde{c}_{l_{2j}} = c_{l_{2j-1}} - c_{l_{2j}} \in \varpi^{-e_{\mathrm{sh}}} R$;
   - The bottom tier $j = m$ satisfies $c_{l_{2m-1}}\tau_{l_{2m-1}}(x) + c_{l_{2m}}\tau_{l_{2m}}(x) \in \varpi^{-e_{\mathrm{sh}}} R$ (forcing $\tau_{l_{2m}}(x) = -\tau_{l_{2m-1}}(x)$ and $l_{2m-1} \equiv_{\mathrm{sh}} l_{2m}$ if $e_{2m-1} \ge e_{\mathrm{sh}} + 3$);
   - Consequently, $\widetilde{G}_H^{(2)}(x) = \mathbf{1}_{\Lambda_k}(x)$ holds **identically on $\Omega_T^\circ$ with ZERO $2m$-cell pieces added**!

2. **(General Tiered $(2+2+\dots+2+1)$ $(2m+1)$-Cell Extinction):**
   Suppose $|T| = 2m + 1$ ($m \ge 1$) has $m$ pairs $e_{2j-1} = e_{2j}$ ($1 \le j \le m$) with $\delta_j = e_{2j} - e_{2j+1} \ge 2$ ($1 \le j \le m$) and $l_{2j-1} \equiv_{\mathrm{sh}} l_{2j}$ ($1 \le j \le m$), plus a single bottom piece $l_{2m+1}$ of depth $e_{2m+1} \ge e_{\mathrm{sh}} + 1$ (or two bottom pieces $e_{2m+1} > e_{2m+2} \ge e_{\mathrm{sh}} + 1$). Then $\Omega_T^\circ = \emptyset$ identically!

*Proof.*
By induction on $j = 1, \dots, m$: at step $j$, since all tiers $j' > j$ have depth $\le e_{2j} - 2$, reducing modulo $\varpi^{-e_{2j}+2} R$ forces $\tau_{l_{2j}}(x) = -\tau_{l_{2j-1}}(x)$ (`S2344(3)`), so $c_{l_{2j-1}}\tau_{l_{2j-1}}(x) + c_{l_{2j}}\tau_{l_{2j}}(x) = (c_{l_{2j-1}} - c_{l_{2j}})\tau_{l_{2j-1}}(x) = (\tilde{c}_{l_{2j-1}} - \tilde{c}_{l_{2j}})\tau_{l_{2j-1}}(x) \in \varpi^{-e_{\mathrm{sh}}} R$. Subtracting the first $m-1$ tiers in (1) leaves the bottom pair $\{l_{2m-1}, l_{2m}\}$ with sum in $\varpi^{-e_{\mathrm{sh}}} R$, to which Theorem 6.3(2) (`S2952`) applies. Subtracting all $m$ tiers in (2) leaves $c_{l_{2m+1}}\tau_{l_{2m+1}}(x)$ (or $c_{l_{2m+1}}\tau_{l_{2m+1}}(x) + c_{l_{2m+2}}\tau_{l_{2m+2}}(x)$ with $e_{2m+1} > e_{2m+2}$) in $\varpi^{-e_{\mathrm{sh}}} R$, which is impossible since its valuation is $-e_{2m+1} \le -(e_{\mathrm{sh}}+1) < -e_{\mathrm{sh}}$. $\blacksquare$

---

## 7. Master Fixed-$k$ Layer Slicing Syntheses at $k = 5$ (`S2954`), $k = 7$ (`S2955`), and $k = 3$ (`S2956`), Plus Spanning-Tree Branching Cap (`S2957`) and Hybrid Pruning (`S2958`) {#sec-7}

We now specialize our general-$m$ zero-crosstalk pruning and domino-absorption theorems to fixed $k = 5$ (`S0045`), fixed $k = 7$ (`S0622` $\implies$ `S0023`), and fixed $k = 3$ (`S0351`).

### Theorem 7.1 (`S2954`: Master Fixed $k = 5$ Layer Slicing Inequality with Zero-Cost High 3-Cell & 4-Cell Elimination and Domino Absorption) {#thm-71}

Let $k = 5$, set $e_{\mathrm{sh}} = 0$, $T_*^{(3)} := a_2 - 1 + 13$, and $T_*^{(4)} := a_3 - 1 + 18 = O(\log n)$. For any optimal stabilizer decomposition $\mathbf{1}_{\Lambda_5} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ ($M = \chi(D^n_5)$), define $L, H_{\mathrm{deep}}$ at cutoff $T_*^{(4)}$ with congruence-class pair-web exchange $\widetilde{G}_H^{(2)}$ (`S2952`), and fix thresholds $d_2^* \ge d_3^* \ge T_*^{(4)} + 1$. Let $\mathrm{Ov}_4^{\mathrm{unpaired, lo}}(H_{\mathrm{deep}}, T_*^{(4)})$ denote the union of only those realized low-dimension 4-cell parity fibres $\Omega_{T,a}^\circ$ ($\dim F_*(T,a) \le T_*^{(4)}$) that are **not** absorbed by the domino pair-web exchange of Theorem 6.3 (`S2952`). Then:

1. **(Unconditional $k = 5$ Hybrid Pair/Triple/4-Cell Slicing Inequality off $\mathrm{Ov}_5$):**
   $$\binom{n}{5} \le |L| D_5(T_*^{(4)}) + \big|\mathcal{P}_{2,\mathrm{lo}}^{\max}(d_2^*)\big| D_5(d_2^*) + \big|\mathcal{P}_{3,\mathrm{lo}}^{\max}(d_3^*)\big| D_5(d_3^*) + \Big(\big|\mathcal{T}_{3,\mathrm{jump}}^{\max}\big| + \big|\mathcal{T}_{4,\mathrm{jump, unpaired}}^{\max}\big|\Big) D_5(T_*^{(4)}) + h_{\mathrm{Ov}_5(H_{\mathrm{deep}}) \setminus U_{\le T_*^{(4)}}}(5),$$
   where $D_5(T) = 1 + 10(T - 4) + 5\binom{T - 3}{2} = \frac{5}{2}T^2 - \frac{25}{2}T + 16 = \Theta(T^2)$ (`S2140`).

2. **(Sufficient Conditions for Super-Quadratic $\chi(D^n_5) = \Omega(n^{5/2} / \log n)$ and Near-Dimension $\chi(D^n_5) = \Omega(n^5 / \log^2 n)$):**
   - If the combined shadow of $\mathrm{Ov}_5(H_{\mathrm{deep}}) \setminus U_{\le T_*^{(4)}}$, low triples $\mathcal{P}_{3,\mathrm{lo}}^{\max}(d_3^*)$, and jump 3-cells/4-cells is bounded by $(1 - \delta)\binom{n}{5}$ with $d_2^* = O(\log n)$, then $\binom{n}{5} \le \delta^{-1}(M + \binom{M}{2}) D_5(d_2^*)$, yielding
     $$\chi(D^n_5) = \Omega_\delta\!\left(\frac{n^{5/2}}{\log n}\right) \gg n^2 \qquad (\text{settling } \mathrm{S0045},\ \mathrm{S0622},\ \mathrm{S0023}).$$
   - If the combined shadow of $\mathrm{Ov}_3^{\mathrm{lo}}, \mathrm{Ov}_4^{\mathrm{unpaired, lo}},$ and $\mathrm{Ov}_5 \setminus U_{\le T_*^{(4)}}$ is at most $(1 - \delta)\binom{n}{5}$, then $\chi(D^n_5) \ge \delta\binom{n}{5} / D_5(T_*^{(4)}) = \Omega_\delta(n^5 / \log^2 n)$.

*Proof.*
Combine Theorem 2.1 (`S2941`), Theorem 5.1 (`S2947`), Theorem 5.3 (`S2949`), Theorem 6.3 (`S2952`), and `S2140` at $k = 5$ (where $\lfloor 5/2\rfloor = 2$, so $D_5(T) = \binom{5}{0}\binom{T-5}{0} + \binom{5}{2}\binom{T-4}{1} + \binom{5}{4}\binom{T-3}{2} = 1 + 10(T-4) + 5\binom{T-3}{2}$). $\blacksquare$

---

### Theorem 7.2 (`S2955`: Master Fixed $k = 7$ Layer Slicing and Super-Quadratic $\Omega(n^{7/3}/\log n)$ Dicke Lower Bound Under $\mathrm{Ov}_4$ or $\mathrm{Ov}_5$ Control) {#thm-72}

Let $k = 7$ (`S0622` $\implies$ `S0023`), where $\binom{n}{7} = \Theta(n^7)$ and by `S2140`:
$$D_7(T) = \sum_{j=0}^3 \binom{7}{2j}\binom{T - 7 + j}{j} = 1 + 21(T - 6) + 35\binom{T - 5}{2} + 7\binom{T - 4}{3} = \Theta(T^3).$$
Set $e_{\mathrm{sh}} = 0$, $T_*^{(3)} := a_2 - 1 + 18 = O(\log n)$, and $T_*^{(4)} := a_3 - 1 + 25 = O(\log n)$. Then for any optimal decomposition $\mathbf{1}_{\Lambda_7} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ ($M = \chi(D^n_7)$):

1. **(Unconditional Cubic-in-$M$ Layer Slicing Inequality off $\mathrm{Ov}_4$ at $k = 7$ — Zero Pair Blowup and Zero High-3-Cell Blowup):**
   By `S2802` and `S2805`, since `S2343` eliminates all 1-cells and 2-cells without creating any pairwise flats ($\binom{M}{2}$ term is **zero**!) and `S2802` eliminates all high-dimension 3-cells ($\dim F_*(T,a) > T_*^{(3)}$) at zero cost while every low-dimension 3-cell has at most $2$ parity hulls $F_*(T,0), F_*(T,1)$ of dimension $\le T_*^{(3)}$, we have unconditionally:
   $$\binom{n}{7} \le \Big(|L| + \big|\mathcal{F}_{\mathrm{lo, act}}^{\max}(H_{\mathrm{deep}}, 3, T_*^{(3)})\big|\Big) D_7(T_*^{(3)}) + h_{\mathrm{Ov}_4(H_{\mathrm{deep}}) \setminus U_{\le T_*^{(3)}}}(7) \;\le\; \left(M + 2\binom{M}{3}\right) D_7(T_*^{(3)}) + h_{\mathrm{Ov}_4(H_{\mathrm{deep}}) \setminus U_{\le T_*^{(3)}}}(7).$$
   Consequently, **without needing any collapse of the $\binom{M}{3}$ low-dimension 3-cells**, if $h_{\mathrm{Ov}_4(H_{\mathrm{deep}}) \setminus U_{\le T_*^{(3)}}}(7) \le (1 - \delta)\binom{n}{7}$ for some constant $\delta > 0$, then
   $$\left(M + 2\binom{M}{3}\right) D_7(T_*^{(3)}) \ge \delta \binom{n}{7} \quad \Longrightarrow \quad \chi(D^n_7) = M = \Omega_\delta\!\left(\frac{n^{7/3}}{\log n}\right) = \Omega_\delta\big(n^{2.333\dots}\big) \gg n^2,$$
   which **immediately implies a super-quadratic stabilizer rank lower bound $\chi(T^{\otimes n}) = \Omega(n^{7/3}/\log n)$ via `S0623` (`S0622` $\implies$ `S0023`)**!

2. **(Quartic-to-Cubic Collapse off $\mathrm{Ov}_5$ at $k = 7$ via `S2941`, `S2943`, `S2947`, and `S2952`):**
   At cutoff $T_*^{(4)} = a_3 - 1 + 25$ and triple threshold $d_3^* = T_*^{(4)} + c_* + 1 = O(\log n)$:
   - All high-dimension 3-cells and 4-cells ($\dim F_*(T,a) > T_*^{(4)}$) and all domino-paired Type $(2+2)$ and Type $(4)$ 4-cells (`S2952`) are eliminated at **zero closure cost**;
   - Every realized low-dimension 4-cell inside a low triple ($\dim A_{123} \le d_3^*$) is absorbed into $A_{123}$ (`S2947(2)`), contributing at most $\binom{M}{3} D_7(d_3^*)$ total capacity;
   - Therefore, unconditionally at $k = 7$:
     $$\binom{n}{7} \le \left(M + 2\binom{M}{3}\right) D_7(d_3^*) + \big|\mathcal{T}_{4, \mathrm{jump, unpaired}}^{\max}(H_{\mathrm{deep}}, d_3^*, T_*^{(4)})\big| D_7(T_*^{(4)}) + h_{\mathrm{Ov}_5(H_{\mathrm{deep}}) \setminus U_{\le T_*^{(4)}}}(7).$$
     Hence if $|\mathcal{T}_{4, \mathrm{jump, unpaired}}^{\max}| = O(M^3)$ (in particular if high-dimension triples $\dim A_{123} > d_3^*$ spawn at most $O(1)$ unpaired low-dimension jump 4-cells on average, as guaranteed in the Overlap-4-Clean regime by `S2801(3)`!) and $h_{\mathrm{Ov}_5(H_{\mathrm{deep}}) \setminus U_{\le T_*^{(4)}}}(7) \le (1 - \delta)\binom{n}{7}$, we again obtain $\chi(D^n_7) = \Omega_\delta(n^{7/3}/\log n) \gg n^2$!

*Proof.*
(1) By Theorem 3.1(2) of Route 26 (`S2802`), $\binom{n}{7} \le (|L| + |\mathcal{F}_{\mathrm{lo, act}}^{\max}(H_{\mathrm{deep}}, 3, T_*^{(3)})|) D_7(T_*^{(3)}) + h_{\mathrm{Ov}_4 \setminus U_{\le T_*^{(3)}}}(7)$. Since each $T \in \binom{H_{\mathrm{deep}}}{3}$ has at most $2$ parity hulls $F_*(T,0), F_*(T,1)$, $|\mathcal{F}_{\mathrm{lo, act}}^{\max}(H_{\mathrm{deep}}, 3, T_*^{(3)})| \le 2\binom{|H_{\mathrm{deep}}|}{3} \le \frac{1}{3} M^3$. Since $T_*^{(3)} = O(\log n)$ and $D_7(T_*^{(3)}) = O((\log n)^3)$ while $\binom{n}{7} = \Theta(n^7)$, $\frac{1}{3} M^3 \cdot O((\log n)^3) \ge \delta \binom{n}{7}$ gives $M = \Omega_\delta(n^{7/3}/\log n)$.
(2) Follows directly from Theorem 2.1 (`S2941`), Theorem 5.1(2)–(3) (`S2947`), and Theorem 6.3 (`S2952`). $\blacksquare$

---

### Theorem 7.3 (`S2956`: Fixed $k = 3$ Zero-Crosstalk 3-Cell and 4-Cell Pruning Synthesis) {#thm-73}

Let $k = 3$ (`S0351`), where $\binom{n}{3} = \frac{n(n-1)(n-2)}{6}$ and $D_3(T) = 1 + 3(T - 2) = 3T - 5$ (`S2140`). Set $e_{\mathrm{sh}} = 0$, $T_*^{(3)} := a_2 + 7$, and $T_*^{(4)} := a_3 + 10$. Then for any optimal decomposition $\mathbf{1}_{\Lambda_3} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ ($M = \chi(D^n_3)$) and any thresholds $d_2^* \ge d_3^* \ge T_*^{(4)} + 1$:
$$\binom{n}{3} \le |L|(3T_*^{(4)} - 5) + \big|\mathcal{P}_{2,\mathrm{lo}}^{\max}(d_2^*)\big|(3d_2^* - 5) + \big|\mathcal{P}_{3,\mathrm{lo}}^{\max}(d_3^*)\big|(3d_3^* - 5) + \Big(\big|\mathcal{T}_{3,\mathrm{jump}}^{\max}\big| + \big|\mathcal{T}_{4,\mathrm{jump, unpaired}}^{\max}\big|\Big)(3T_*^{(4)} - 5) + h_{\mathrm{Ov}_5(H_{\mathrm{deep}}) \setminus U_{\le T_*^{(4)}}}(3).$$
In particular, if $h_{\mathrm{Ov}_3^{\mathrm{lo}} \setminus U_{\le T_*^{(3)}}}(3) + h_{\mathrm{Ov}_4 \setminus U_{\le T_*^{(3)}}}(3) \le (1-\delta)\binom{n}{3}$, then $\chi(D^n_3) \ge \frac{\delta \binom{n}{3}}{3T_*^{(3)} - 5} = \Omega_\delta(n^3 / \log n)$ (`S0351`, `S0622`, `S0023`).

*Proof.* Specialize Theorem 5.3 (`S2949`) and Theorem 6.3 (`S2952`) to $k = 3$ with $D_3(T) = 1 + \binom{3}{2}\binom{T-2}{1} = 3T - 5$. $\blacksquare$

---

### Theorem 7.4 (`S2957`: Spanning-Tree Codimension Drop and Overlap-Clean Branching Cap Excluding Low-Dimension $m$-Cells) {#thm-74}

Let $3 \le m \le 8$ and $T \in \binom{H_{\mathrm{deep}}}{m}$ be a realized deep $m$-cell off $U_{\le T_*}$.

1. **(Spanning-Tree Codimension Drop Criterion for Zero-Cost High-$m$-Cell Pruning):**
   If $T$ admits a spanning tree $\mathcal{T}$ rooted at $l_1 \in T$ whose edges $(u, v) \in E(\mathcal{T})$ have pairwise relative codimension $\mathrm{codim}_{A_u}(A_u \cap A_v) \le c_*$, then by `S2345(2)`, $\dim A_T \ge \dim A_{l_1} - (m-1)c_*$. Whenever $\dim A_{l_1} > T_*(\mu_0) + (m-1)c_* + r_{\lambda,\mathrm{rel}}(T)$ and $\Omega_{T,a}^\circ$ has codimension $\le c_{\mathrm{hull}}$ in $A_{T,a}$ (with $\dim A_{l_1} > T_*(\mu_0) + (m-1)c_* + r_{\lambda,\mathrm{rel}}(T) + c_{\mathrm{hull}}$), we have $\dim F_*(T,a) > T_*(\mu_0)$, placing $(T,a)$ in the **zero-cost pruned high-cell family $\mathcal{H}_m$ of Theorem 2.2 (`S2942`)**!

2. **(Bounded Branching Factor $< 2^{c_*}$ from $(m-1)$-Cells to $m$-Cells in the Overlap-$m$-Clean Regime):**
   Suppose $T_{m-1} \in \binom{H_{\mathrm{deep}}}{m-1}$ is a realized $(m-1)$-cell whose affine hull $F_*(T_{m-1})$ satisfies $F_*(T_{m-1}) \cap \mathrm{Ov}_{m+1}(H_{\mathrm{deep}}) = \emptyset$. By Theorem 4.1(3) (`S2944`), all non-empty $m$-cell punctures $P^*_l := F_*(T_{m-1}) \cap A_l$ ($l \in H_{\mathrm{deep}} \setminus T_{m-1}$) are **pairwise disjoint** in $F_*(T_{m-1})$ with codimension $c^*_l \ge 2$ and Kraft sum $< 1$. Therefore, for every cutoff $c_* \ge 2$, $F_*(T_{m-1})$ can intersect **at most $2^{c_*} - 1$** pieces $l \in H_{\mathrm{deep}} \setminus T_{m-1}$ of codimension $c^*_l \le c_*$ (and **at most $3$** of codimension $2$), capping the low-codimension branching factor from $(m-1)$-cells to $m$-cells by $< 2^{c_*}$ (completely independent of $M$!).
   In particular, at $m = 4$: across all Overlap-4-Clean 3-cell hulls $F_*(T_3)$ ($F_*(T_3) \cap \mathrm{Ov}_5(H_{\mathrm{deep}}) = \emptyset$), there are at most $3 |\mathcal{F}_3|$ codimension-2 four-cell children, collapsing the $\binom{M}{4}$ fourth-piece factor $M - 3$ down to $\le 3$!

*Proof.*
(1) By `S2345(2)`, $\dim A_T \ge \dim A_{l_1} - (m-1)c_*$, so $\dim A_{T,a} = \dim A_T - r_{\lambda,\mathrm{rel}}(T) \ge \dim A_{l_1} - (m-1)c_* - r_{\lambda,\mathrm{rel}}(T)$ and $\dim F_*(T,a) \ge \dim A_{T,a} - c_{\mathrm{hull}} > T_*(\mu_0)$.
(2) Immediate from Theorem 4.1(3) (`S2944`) applied to $F = F_*(T_{m-1})$. $\blacksquare$

---

### Proposition 7.5 (`S2958`: Hybrid Comparison of 2-Adic Zero-Crosstalk Pruning and Valuation-Free Parity-Hull Boolean Möbius Pruning) {#prop-75}

Let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ on $\mathbb{F}_2^n$, and fix any $\mu_0 \ge 3$.

1. **(Valuation-Free Parity-Hull Boolean Möbius Pruning at $T_0^{\mathrm{par}}(\mu_0) = 2(\mu_0 - 1) + k + a_N$):**
   On each relative affine-phase subflat $A_{T,a}$ ($1 \le |T| \le \mu_0$, $a \in W_T$), by Theorem 4.2(1) (`S2945`), the non-zero indicator $P_{T,a}^{\ne 0} := P_T^{\ne 0}|_{A_{T,a}}$ has $\mathbb{F}_2$-polynomial degree $\le 2(|T| - 1) \le 2(\mu_0 - 1)$ (for **arbitrary complex coefficients** $c_l \in \mathbb{C} \setminus \{0\}$ and **arbitrary $\mu_0 \ge 1$**). Performing the Boolean Möbius inversion of `S2623(2)` on the parity-subflat poset $\{A_{T,a}\}$ yields Möbius polynomials $\widetilde{\Psi}_{T', a'}(x) := \sum_{\emptyset \ne T \subseteq T'} \widetilde{B}_{T, a'|_T}(x) \pmod 2$ on $A_{T', a'}$ of degree $\le 2(\mu_0 - 1)$, lowering the valuation-free global pruning threshold of `S2623(2)` from $3(\mu_0 - 1) + k + a_N$ to
   $$T_0^{\mathrm{par}}(\mu_0) := 2(\mu_0 - 1) + k + a_N.$$

2. **(Comparison with 2-Adic Zero-Crosstalk Pruning `S2942`):**
   - **2-Adic Zero-Crosstalk Pruning (`S2942`, $\mu_0 \le 8$):** Uses threshold $T_*(\mu_0) = a_N - 1 + \lceil\frac{k}{2}(\bar{e}_{\mathrm{acell}}(\mu_0) + 3)\rceil$ and eliminates **100% of high-dimension $m$-cells ($\dim F_*(T,a) > T_*(\mu_0)$) with zero low-flat creation**; only realized low-dimension parity hulls ($\dim F_*(T,a) \le T_*(\mu_0)$) enter $\mathcal{F}_{\mathrm{lo, act}}^{\max}$.
   - **Valuation-Free Parity-Hull Möbius Pruning (`S2958(1)`, all $\mu_0 \ge 1$):** Requires no 2-adic tower cutoff (works with $a_N = \lceil\log_2\binom{n}{k}\rceil$ directly instead of $a_{N_{\mathrm{eff}}}$!) at cutoff $T_0^{\mathrm{par}}(\mu_0) = 2(\mu_0 - 1) + k + a_N$, and eliminates all high-dimension subflats $\dim A_{T',a'} > T_0^{\mathrm{par}}(\mu_0)$ while retaining only low-dimension intersection subflats $\dim A_{T',a'} \le T_0^{\mathrm{par}}(\mu_0)$ with $\widetilde{\Psi}_{T',a'} \not\equiv 0$.

*Proof.*
Follows directly from Theorem 4.2(1) (`S2945`), Lemma 1.1(3) (`S2940`), and Theorem 4.1(2) of Route 17 (`S2623(2)`). $\blacksquare$

---

## 8. Summary of Proposed Cards (`attacks/round31-argon/cards-33/`, IDs `S2940`–`S2959`) {#sec-8}

| Card ID | Kind | Status | Priority | Title |
| :--- | :--- | :--- | :--- | :--- |
| `S2940` | `lemma` | `proved` | `high` | Functorial containment and disjointness law for relative affine-phase subflats and hulls across general cell multiplicities |
| `S2941` | `theorem` | `proved` | `high` | Zero-crosstalk 4-cell residual pruning and elimination of high-dimension deep 4-cells on Ov4 minus Ov5 |
| `S2942` | `theorem` | `proved` | `high` | Inductive telescoping zero-crosstalk high-cell elimination from m=3 to mu0=8 without flat blowup |
| `S2943` | `theorem` | `proved` | `high` | Parity-fibre cap <= 4 on all deep 4-cells and delta >= 3 extinction of coherent (2+1+1) 4-cells |
| `S2944` | `theorem` | `proved` | `high` | General-m affine-hull codimension-2 puncture law and multiplicity-Kraft identity on parity hulls |
| `S2945` | `theorem` | `proved` | `high` | Parity-hull Reed-Muller degree 2(m-1) collapse and point-anchored slice vanishing for general m-cells |
| `S2946` | `theorem` | `proved` | `high` | Parity-hull active-cell Kraft inequality and 2(m-1)-step downward induction for arbitrary mu0 |
| `S2947` | `theorem` | `proved` | `high` | Hierarchical leader-pair and triple absorption of low-dimension 4-cells and high-triple Kraft exclusion |
| `S2948` | `theorem` | `proved` | `high` | Odd-parity hyperplane covering on deep 4-cells and 5-overlap density forcing |
| `S2949` | `theorem` | `proved` | `high` | General-m hierarchical jump-cell decomposition and Kraft subcriticality across levels 2 to mu0 |
| `S2950` | `theorem` | `proved` | `high` | Integration of S2902-S2905 single-flat and punctured-cell mu0=8 ceilings into zero-crosstalk m-cell pruning |
| `S2951` | `theorem` | `proved` | `high` | Zero-crosstalk isotropic-coset high-cell pruning achieving depth e_sh + 2 ceil(log2 mu0) for all mu0 |
| `S2952` | `theorem` | `proved` | `high` | Congruence-class pair-web upgrade and exact zero-residual absorption of paired deep 4-cells |
| `S2953` | `theorem` | `proved` | `high` | General-2m domino cascade absorption of tiered (2+2+...+2) deep cells and (2m+1)-cell extinction |
| `S2954` | `theorem` | `proved` | `high` | Master fixed k=5 layer slicing inequality with zero-cost high 3-cell and 4-cell elimination |
| `S2955` | `theorem` | `proved` | `high` | Master fixed k=7 layer slicing and superquadratic Dicke lower bound under Ov4 or Ov5 control |
| `S2956` | `theorem` | `proved` | `high` | Fixed k=3 zero-crosstalk 3-cell and 4-cell pruning synthesis and near-cubic Dicke reduction |
| `S2957` | `theorem` | `proved` | `high` | Spanning-tree codimension drop and pairwise-disjoint Kraft cap excluding low-dimension m-cells |
| `S2958` | `proposition` | `proved` | `high` | Hybrid comparison of 2-adic zero-crosstalk pruning and valuation-free parity-hull Boolean Mobius pruning |
| `S2959` | `computation` | `proved` | `normal` | Computational verification of zero-crosstalk m-cell telescoping, parity-fibre caps, and k=3,5,7 thresholds |
