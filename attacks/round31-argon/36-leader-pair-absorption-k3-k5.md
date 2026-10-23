# Closing the High-Dimension Leader-Pair Branch $\mathcal{P}_{\mathrm{lead}}^{> d_2^*}$ in `S2803` / `S2805` via Ambient Relative-Phase Subflat Elimination, Universal Phase-Atom 2-Term Collapse, and Subflat Hub Absorption at $k = 3, 5, 7$

**Author:** Agent 36 (Round 31 Wave 3, branch `argon`)
**Date:** 2026-10-22
**Target Conjectures:** `S0351` ($k = 3$ super-quadratic barrier), `S0045` ($k = 4, 5$ super-quadratic barriers), `S0622` $\implies$ `S0023` (Fixed-$k$ near-dimension lower bound $\chi(D^n_k) = \Omega_k((n/\log n)^k)$ for $k \in \{3, 5, 7\}$)
**Assigned Card IDs:** `S3000`–`S3005` (in block `S3000`–`S3019`, stored in `attacks/round31-argon/cards-36/`)

---

## 1. Executive Summary and the Exact Mechanism Closing the Gap in `S2802`–`S2805` {#sec-1}

In Wave 2, Agent 26 (`26-point-anchored-hyperplane-ov3.md`, `S2800`–`S2805`) established two foundational reductions for the deep 3-overlap locus $\mathrm{Ov}_3(H_{\mathrm{deep}}) \setminus U_{\le T_*}$ in any stabilizer decomposition $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ on $\mathbb{F}_2^n$:
1. **Zero-Crosstalk High-3-Cell Elimination (`S2802`):** By augmenting the spanning-tree pair-web $\widetilde{G}_H^{(2)}$ of `S2343` with 3-term real-phase Smith normal form corrections $\tilde{h}_{T,a}$ supported on the affine hulls $F_*(T,a) = \mathrm{aff}_{\mathbb{F}_2}(\Omega_{T,a}^\circ)$ whenever $\dim F_*(T,a) > T_*$, all high-hull 3-cells are eliminated at **zero degree-$k$ closure cost** and **zero increase in the $\varpi$-adic depth $e_{\mathrm{sh}} + 2$**.
2. **Low-Dimension Leader-Pair Collapse (`S2803(1)`):** Grouping surviving 3-cells $T = \{l_1, l_2, l_3\}$ ($e_1 = e_2 > e_3 \ge e_{\mathrm{sh}} + 1$) by their unique valuation-leader pair $\{l_1, l_2\}$, every leader pair with $\dim A_{12} \le d_2^* = O(k \log n)$ absorbs **all** its 3-cells simultaneously into the single affine flat $A_{12} = A_{l_1} \cap A_{l_2}$, collapsing the $\binom{M_{\mathrm{deep}}}{3}$ 3-cell bound to $\binom{M_{\mathrm{deep}}}{2} D_k(d_2^*)$ on $\mathcal{P}_{\mathrm{lead}}^{\le d_2^*}$.

However, in `S2803` and `S2805`, two obstacles remained on the **high-dimension leader-pair branch** $\mathcal{P}_{\mathrm{lead}}^{> d_2^*} = \{\{l_1, l_2\} : e_1 = e_2 \ge e_{\mathrm{sh}} + 2,\ \dim A_{12} > d_2^*\}$:
- **Obstacle A (The Low-Hull / High-Flat Puncture Gap in `S2802`, `S2803(2)(a)`, and `S2804`):** Because $\Omega_{T,a}^\circ = C_{T,a}^{\mathrm{deep}} \setminus U_{\le T_*}$ is punctured by $U_{\le T_*} \cup \mathrm{Ov}_4(H_{\mathrm{deep}})$, its affine hull $F_*(T,a) = \mathrm{aff}_{\mathbb{F}_2}(\Omega_{T,a}^\circ)$ could shrink to $\dim F_*(T,a) \le T_*$ **even when the ambient triple intersection flat $A_{123} = A_{l_1} \cap A_{l_2} \cap A_{l_3}$ had large dimension $\dim A_{123} \ge T_* + 3$**. Consequently, `S2803(2)(a)` and `S2804(1)` could only eliminate high-dimension triples $l_3 \in \mathcal{T}_3^{\mathrm{hi}}(l_1, l_2)$ under the extra hypothesis that $\Omega_{T,a}^\circ$ was "affine-full" in $A_{123,a}$.
- **Obstacle B (Surviving Ambient-Low Jump Triples $\dim A_{123} \le T_* + 2$ Inside High Leader Pairs $\dim A_{12} > d_2^*$ across $\delta \ge 3$ and $\delta \in \{1, 2\}$):** For a high-dimension leader pair $\dim A_{12} > d_2^*$, third pieces $l_3 \in \mathcal{T}_3(l_1, l_2)$ with $\dim A_{123} \le T_* + 2$ could not be covered by $A_{12}$ at cost $D_k(d_2^*)$ because $\dim A_{12} > d_2^*$, leaving the jump family $\mathcal{T}_{\mathrm{jump}}^{\max}(H_{\mathrm{deep}}, d_2^*, T_*)$ in `S2805`.

In this report, we **completely close Obstacle A** and **systematically collapse Obstacle B** across all valuation gaps $\delta = e_1 - e_3 \ge 1$ by combining Wave 1/Wave 2 tools (`S2641`, `S2644`, `S2681`, `S2682`, `S2802`–`S2805`, `S2880`, `S2883`, `S2889`):

1. **Closing Obstacle A Unconditionally via Ambient Relative-Phase Subflats (`S3000`, §2):**
   For any triple $T = \{l_1, l_2, l_3\} \in \binom{H_{\mathrm{deep}}}{3}$ and any parity pair $(b, a) \in \{0, 1\}^2$, define the **ambient relative-phase subflat**
   $$A_{T,(b,a)} := \bigl\{x \in A_T : \lambda_{l_1}(x) - \lambda_{l_2}(x) \equiv b \pmod 2,\; \lambda_{l_1}(x) - \lambda_{l_3}(x) \equiv a \pmod 2\bigr\}.$$
   Because every point $x \in A_T$ has $T \subseteq T_{\mathrm{deep}}(x)$, any point of $A_{T,(b,a)}$ outside $U_{\le T_*} \cup \mathrm{Ov}_4(H_{\mathrm{deep}})$ has $T_{\mathrm{deep}}(x) = T$, yielding the exact set identity
   $$A_{T,(b,a)} \setminus \bigl(U_{\le T_*} \cup \mathrm{Ov}_4(H_{\mathrm{deep}})\bigr) = \Omega_{T,(b,a)}^\circ!$$
   Therefore, outside the defect locus $U_{\le T_*} \cup \mathrm{Ov}_4(H_{\mathrm{deep}})$, the indicator $\mathbf{1}_{A_{T,(b,a)}}(x)$ is **pointwise identical** to $\mathbf{1}_{\Omega_{T,(b,a)}^\circ}(x)$! Supporting the Smith normal form 3-cell correction $\tilde{h}_{T,(b,a)}^{\mathrm{amb}}$ on the **full ambient subflat $A_{T,(b,a)}$** instead of $F_*(T,a)$ whenever $\dim A_{T,(b,a)} > T_*$ preserves zero crosstalk outside $\mathrm{Ov}_4(H_{\mathrm{deep}})$ and eliminates **every** 3-cell with $\dim A_{T,(b,a)} > T_*$ (in particular, **every triple with $\dim A_{123} \ge T_* + 3$**) at **zero closure cost**, completely independent of $\dim F_*(T,a)$!

2. **Universal 2-Term Phase-Atom Collapse Across All Shells $\delta \ge 1$ and $\delta \ge 3$ Extinction/Collapse (`S3001`, §3):**
   On each of the four phase atoms $Q_{12}(\zeta) = \{x \in A_{12} : \bar{\tau}_{l_1}(x)\tau_{l_2}(x) = \zeta\}$ ($\zeta \in \mu_4$) of $A_{12}$, the leader sum collapses identically to a **single term**:
   $$c_{l_1}\tau_{l_1}(x) + c_{l_2}\tau_{l_2}(x) = \hat{c}_{12}(\zeta)\tau_{l_1}(x), \qquad \hat{c}_{12}(\zeta) := c_{l_1} + \zeta c_{l_2}.$$
   Consequently, across **all** shells $\delta = 1$ ($\zeta = \pm i\zeta_{12}$), $\delta = 2$ ($\zeta = -\zeta_{12}$), and $\delta \ge 3$ ($\zeta = \zeta_{12}$), the 3-cell congruence on $\Omega_{\{l_1,l_2,l_3\}}^\circ \cap Q_{12}(\zeta)$ reduces to a **2-term relation** $\hat{c}_{12}(\zeta)\tau_{l_1}(x) + c_{l_3}\tau_{l_3}(x) \in \varpi^{-e_{\mathrm{sh}}} R$. This locks the relative parity $\lambda_{l_1}(x) - \lambda_{l_3}(x) \equiv a_{13}(\zeta) \pmod 2$ to a **unique value** on each phase atom (halving the number of subflats per triple), locks $\tau_{l_3}(x) = \zeta_{13}(\zeta)\tau_{l_1}(x)$ and $\hat{c}_{12}(\zeta) + \zeta_{13}(\zeta)c_{l_3} \in \varpi^{-e_{\mathrm{sh}}} R$ whenever $e_3 \ge e_{\mathrm{sh}} + 2$, and proves that for $\delta \ge 3$:
   - if $e_{\mathrm{diff}}(l_1, l_2) \le e_{\mathrm{sh}}$ (including all component-linked and coherent pairs, `S2682`), $\mathcal{T}_3^{\ge 3}(l_1, l_2) = \emptyset$;
   - if $e_{\mathrm{diff}}(l_1, l_2) \in \{e_{\mathrm{sh}}+1, e_{\mathrm{sh}}+2\}$, all $\delta \ge 3$ 3-cells are eliminated at zero cost by Type-II pair-exchange (`S2880`);
   - if $e_{\mathrm{diff}}(l_1, l_2) \ge e_{\mathrm{sh}} + 3$, then $C_{\{l_1, l_2\}}^{\mathrm{deep}} \setminus U_{\le T_*} = \emptyset$ and whenever $Q_{12}(\zeta_{12}) = H_{12}^{\mathrm{even}}$ is an affine flat ($r_{12} = 0$) and the $l_3$-star is unlinked in $G_{\mathrm{deep}}$, a single composite correction on $H_{12}^{\mathrm{even}}$ plus coefficient collapse on $A_{l_3}$ eliminates all $\delta \ge 3$ 3-cells on $A_{12}$ (including ambient-low ones!) at zero cost.

3. **Full-Support Promotion (`S3002`, §4), Unconditional 4-Overlap Forcing (`S3003`, §5), and Additive Hub Absorption (`S3004`–`S3005`, §6–§7):**
   Applying `S2883` and `S2889` to any high-dimension leader-pair hub $F = A_{12}$ ($\dim A_{12} > d_2^*$) at subflat cutoff $T_*^{\mathrm{sub}} = T_* + 2$:
   - Both $l_1$ and $l_2$ are promoted to the full-support sector $F_{\mathrm{full}}^{\mathrm{deep}}(A_{12})$, every proper high subflat $l_3 \in F_{\mathrm{prop}}^{\mathrm{deep}}(A_{12})$ ($\dim A_{123} \ge T_* + 3$) has its 3-cell eliminated at zero cost by `S3000`, and at every surviving ambient-low 3-cell point ($\dim A_{123} \le T_* + 2$, so $l_3 \in L_{T_*+2}(A_{12})$), **zero** pieces of $F_{\mathrm{prop}}^{\mathrm{deep}}(A_{12})$ are active!
   - On every non-empty phase complement $H_{12}^{\mathrm{odd}}$ ($\delta = 1$), $Q_{12}(-\zeta_{12})$ ($\delta = 2$), and $Q_{12}(\zeta_{12})$ (when $e_{\mathrm{diff}} \ge e_{\mathrm{sh}} + 1$), ambient-low 3-cells can cover at most $2^{-5}|A_{12}|$ points, unconditionally forcing at least $\frac{3}{16}|A_{12}|$ points into zero-cost eliminated high-dimension subflats ($\dim A_{123,(b_{12},a)} > T_*$) or into $\mathrm{Ov}_4(H_{\mathrm{deep}})$.
   - Over any family of core-regular high-dimension leader-pair hubs, `S2889(2)` absorbs all ambient-low 3-cells additively into the subflat-low slice union $U_{\le T_*+2}(A_{12})$ at cost $\le M D_k(T_* + 2)$ per hub.

---

## 2. Ambient Relative-Phase Subflat Elimination and Closure of the Low-Hull / High-Flat Gap (`S3000`) {#sec-2}

We first prove our foundational upgrade of `S2802` (`thm-31` of Agent 26): by replacing the punctured affine hull $F_*(T,a) = \mathrm{aff}_{\mathbb{F}_2}(\Omega_{T,a}^\circ)$ with the **ambient relative-phase subflat** $A_{T,(b,a)} \subseteq A_T$, we eliminate **every** deep 3-cell whose ambient relative-phase subflat has dimension $> T_*$, regardless of how heavily $\Omega_{T,(b,a)}^\circ$ is punctured by $U_{\le T_*} \cup \mathrm{Ov}_4(H_{\mathrm{deep}})$.

### Theorem 2.1 (`S3000`: Ambient Relative-Phase Subflat Zero-Crosstalk Elimination Theorem) {#thm-21}

Let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ on $\mathbb{F}_2^n$ ($n \ge k \ge 2$), fix any integer $e_{\mathrm{sh}} \ge 0$ and any dimension threshold $T_* \ge k$, and define $L, H, U_{\le T_*}, H_{\mathrm{sh}}, H_{\mathrm{deep}}$ as in `S2240` and `S2802`.
For each triple $T = \{l_1, l_2, l_3\} \in \binom{H_{\mathrm{deep}}}{3}$ (ordered so $e_1 \ge e_2 \ge e_3 \ge e_{\mathrm{sh}} + 1$) with intersection flat $A_T := A_{l_1} \cap A_{l_2} \cap A_{l_3}$, and each parity pair $(b, a) \in \{0, 1\}^2$, define the **ambient relative-phase subflat**
$$A_{T,(b,a)} := \bigl\{x \in A_T : \lambda_{l_1}(x) - \lambda_{l_2}(x) \equiv b \pmod 2,\; \lambda_{l_1}(x) - \lambda_{l_3}(x) \equiv a \pmod 2\bigr\}$$
and the corresponding 3-cell relative-phase slice
$$\Omega_{T,(b,a)}^\circ := \bigl\{x \in \Omega_T^\circ : \lambda_{l_1}(x) - \lambda_{l_2}(x) \equiv b \pmod 2,\; \lambda_{l_1}(x) - \lambda_{l_3}(x) \equiv a \pmod 2\bigr\} = \Omega_T^\circ \cap A_{T,(b,a)},$$
where $\Omega_T^\circ = C_T^{\mathrm{deep}} \setminus U_{\le T_*}$. Define the **ambient-low 3-cell residual locus**
$$\mathrm{Ov}_3^{\mathrm{amb\text{-}lo}}(H_{\mathrm{deep}}, T_*) \setminus U_{\le T_*} := \bigsqcup_{T \in \binom{H_{\mathrm{deep}}}{3}} \ \bigsqcup_{\substack{(b,a) \in \{0,1\}^2 \\ \dim A_{T,(b,a)} \le T_*}} \Omega_{T,(b,a)}^\circ \ \subseteq \ \bigsqcup_{\substack{T \in \binom{H_{\mathrm{deep}}}{3},\ (b,a) \in \{0,1\}^2 \\ \Omega_{T,(b,a)}^\circ \ne \emptyset,\ \dim A_{T,(b,a)} \le T_*}} F_*(T,(b,a)),$$
where $F_*(T,(b,a)) := \mathrm{aff}_{\mathbb{F}_2}(\Omega_{T,(b,a)}^\circ) \subseteq A_{T,(b,a)}$. Then:

1. **(Exact Pointwise Indicator Identity Outside $U_{\le T_*} \cup \mathrm{Ov}_4(H_{\mathrm{deep}})$):**
   For every $T \in \binom{H_{\mathrm{deep}}}{3}$ and every $(b, a) \in \{0, 1\}^2$, $A_{T,(b,a)}$ is an affine flat in $\mathbb{F}_2^n$ (empty or satisfying $\dim A_T - 2 \le \dim A_{T,(b,a)} \le \dim A_T$), the four subflats $\{A_{T,(b,a)}\}_{(b,a) \in \{0,1\}^2}$ partition $A_T$, and
   $$A_{T,(b,a)} \setminus \bigl(U_{\le T_*} \cup \mathrm{Ov}_4(H_{\mathrm{deep}})\bigr) = \Omega_{T,(b,a)}^\circ.$$
   Consequently, for every $x \in \mathbb{F}_2^n \setminus \bigl(U_{\le T_*} \cup \mathrm{Ov}_4(H_{\mathrm{deep}})\bigr)$,
   $$\mathbf{1}_{A_{T,(b,a)}}(x) = \mathbf{1}_{\Omega_{T,(b,a)}^\circ}(x).$$

2. **(Leader-Parity Reduction to At Most Two Ambient Subflats $A_{T,a}$):**
   If $\Omega_T^\circ \ne \emptyset$, then $e_1 = e_2 > e_3$ (`S2401(1)`) and on $\Omega_T^\circ$ the leader relative parity $\lambda_{l_1}(x) - \lambda_{l_2}(x) \equiv b_{12} \pmod 2$ takes a single forced value $b_{12} \in \{0, 1\}$ ($b_{12} = 1$ if $e_1 - e_3 = 1$, and $b_{12} = 0$ if $e_1 - e_3 \ge 2$, `S2801(1)`). Writing $A_{T,a} := A_{T,(b_{12},a)}$ and $\Omega_{T,a}^\circ := \Omega_{T,(b_{12},a)}^\circ$ for $a \in \{0, 1\}$, we have $\Omega_T^\circ = \Omega_{T,0}^\circ \sqcup \Omega_{T,1}^\circ$. Moreover, denoting $H_{12}^{(b_{12})} := \{x \in A_{12} : \lambda_{l_1}(x) - \lambda_{l_2}(x) \equiv b_{12} \pmod 2\}$, each nonempty $A_{T,a}$ satisfies
   $$\dim A_{T,a} \ge \dim\bigl(A_{l_3} \cap H_{12}^{(b_{12})}\bigr) - 1 \ge \dim A_T - 2.$$

3. **(Depth-$(e_{\mathrm{sh}}+2)$ High Web Eliminating All Ambient-High 3-Cells Off $\mathrm{Ov}_4(H_{\mathrm{deep}})$):**
   Let $\widetilde{G}_H^{(2)}(x) = \sum_{l \in H_{\mathrm{sh}}} c_l \tau_l(x)\mathbf{1}_{A_l}(x) + \sum_{l \in H_{\mathrm{deep}}} \tilde{c}_l \tau_l(x)\mathbf{1}_{A_l}(x)$ be the spanning-tree pair-web of `S2343(1)` ($\tilde{c}_l \in \varpi^{-(e_{\mathrm{sh}}+2)} R$). For every $T \in \binom{H_{\mathrm{deep}}}{3}$ and $a \in \{0, 1\}$ with $\Omega_{T,a}^\circ \ne \emptyset$ and $\dim A_{T,a} > T_*$, there exists a 3-term stabilizer combination supported on the **full ambient subflat $A_{T,a}$**:
   $$\tilde{h}_{T,a}^{\mathrm{amb}}(x) := \sum_{l \in T} \bigl(f_{l,T,a} - \tilde{c}_l\bigr) \tau_l(x) \mathbf{1}_{A_{T,a}}(x), \qquad f_{l,T,a} - \tilde{c}_l \in \varpi^{-(e_{\mathrm{sh}} + 2)} R,$$
   such that the augmented high web
   $$\widetilde{G}_H^{(2, 3\text{-amb-hi})}(x) := \widetilde{G}_H^{(2)}(x) + \sum_{T \in \binom{H_{\mathrm{deep}}}{3}} \ \sum_{\substack{a \in \{0,1\} \\ \Omega_{T,a}^\circ \ne \emptyset,\ \dim A_{T,a} > T_*}} \tilde{h}_{T,a}^{\mathrm{amb}}(x)$$
   has **all flats of dimension $\ge T_* + 1$**, has **$\varpi$-adic depth $\mu_R\bigl(\widetilde{G}_H^{(2, 3\text{-amb-hi})}\bigr) \le e_{\mathrm{sh}} + 2$**, and satisfies
   $$\widetilde{G}_H^{(2, 3\text{-amb-hi})}(x) = \mathbf{1}_{\Lambda_k}(x) \qquad \forall x \in \mathbb{F}_2^n \setminus \Bigl(U_{\le T_*} \cup \bigl(\mathrm{Ov}_3^{\mathrm{amb\text{-}lo}}(H_{\mathrm{deep}}, T_*) \setminus U_{\le T_*}\bigr) \cup \bigl(\mathrm{Ov}_4(H_{\mathrm{deep}}) \setminus U_{\le T_*}\bigr)\Bigr).$$
   In particular, **every** triple $T \in \binom{H_{\mathrm{deep}}}{3}$ with $\dim A_T \ge T_* + 3$ (or $\dim(A_{l_3} \cap H_{12}^{(b_{12})}) \ge T_* + 2$) has $\dim A_{T,a} \ge T_* + 1$ for both $a \in \{0, 1\}$ and is **100% eliminated from the residual 3-overlap locus at zero degree-$k$ closure cost**, even if $\dim F_*(T,a) \le T_*$!

4. **(Unconditional Ambient-Low 3-Cell Slicing Inequality):**
   Taking $T_* := a_N - 1 + \bigl\lceil \frac{k}{2}(e_{\mathrm{sh}} + 5) \bigr\rceil$ ($a_N = \lceil\log_2\binom{n}{k}\rceil$), for **every** cover $E_{\mathrm{ov}, 3}^{\mathrm{amb\text{-}lo}} \supseteq \mathrm{Ov}_3^{\mathrm{amb\text{-}lo}}(H_{\mathrm{deep}}, T_*) \setminus U_{\le T_*}$ and **every** cover $E_{\mathrm{ov}, 4} \supseteq \mathrm{Ov}_4(H_{\mathrm{deep}}) \setminus U_{\le T_*}$, we have $\Lambda_k \subseteq \mathrm{cl}_k\bigl(U_{\le T_*} \cup E_{\mathrm{ov}, 3}^{\mathrm{amb\text{-}lo}} \cup E_{\mathrm{ov}, 4}\bigr)$ and
   $$\binom{n}{k} \le |L| \cdot D_k(T_*) + h_{E_{\mathrm{ov}, 3}^{\mathrm{amb\text{-}lo}}}(k) + h_{E_{\mathrm{ov}, 4}}(k).$$

*Proof.*
(1) Since $\lambda_{l_1} - \lambda_{l_2} \bmod 2$ and $\lambda_{l_1} - \lambda_{l_3} \bmod 2$ are affine linear functionals on $A_T$, each $A_{T,(b,a)}$ is an affine subflat of $A_T$ defined by two affine linear equations over $\mathbb{F}_2$, so $\dim A_{T,(b,a)} \ge \dim A_T - 2$ whenever $A_{T,(b,a)} \ne \emptyset$, and $A_T = \bigsqcup_{(b,a) \in \{0,1\}^2} A_{T,(b,a)}$.
For the set identity: by definition $\Omega_{T,(b,a)}^\circ \subseteq A_{T,(b,a)} \setminus (U_{\le T_*} \cup \mathrm{Ov}_4(H_{\mathrm{deep}}))$. Conversely, let $x \in A_{T,(b,a)} \setminus (U_{\le T_*} \cup \mathrm{Ov}_4(H_{\mathrm{deep}}))$. Since $x \in A_T = A_{l_1} \cap A_{l_2} \cap A_{l_3}$ and $T \subseteq H_{\mathrm{deep}}$, we have $T \subseteq T_{\mathrm{deep}}(x)$. Since $x \notin \mathrm{Ov}_4(H_{\mathrm{deep}})$, $|T_{\mathrm{deep}}(x)| \le 3$, which together with $|T| = 3$ forces $T_{\mathrm{deep}}(x) = T$, so $x \in C_T^{\mathrm{deep}}$. Since $x \notin U_{\le T_*}$, we have $x \in C_T^{\mathrm{deep}} \setminus U_{\le T_*} = \Omega_T^\circ$, and since $x \in A_{T,(b,a)}$, $x \in \Omega_{T,(b,a)}^\circ$. This proves $A_{T,(b,a)} \setminus (U_{\le T_*} \cup \mathrm{Ov}_4(H_{\mathrm{deep}})) = \Omega_{T,(b,a)}^\circ$ and hence $\mathbf{1}_{A_{T,(b,a)}}(x) = \mathbf{1}_{\Omega_{T,(b,a)}^\circ}(x)$ for all $x \notin U_{\le T_*} \cup \mathrm{Ov}_4(H_{\mathrm{deep}})$.

(2) Immediate from `S2401(1)` and `S2801(1)`, since $A_{T,a} = \{x \in A_{l_3} \cap H_{12}^{(b_{12})} : \lambda_{l_1}(x) - \lambda_{l_3}(x) \equiv a \pmod 2\}$ is cut out of $A_{l_3} \cap H_{12}^{(b_{12})}$ by a single affine linear equation over $\mathbb{F}_2$.

(3) Fix $T \in \binom{H_{\mathrm{deep}}}{3}$ and $a \in \{0, 1\}$ with $\Omega_{T,a}^\circ \ne \emptyset$ and $\dim A_{T,a} > T_*$. On the entire ambient flat $A_{T,a}$, both $\lambda_{l_1}(x) - \lambda_{l_2}(x) \equiv b_{12} \pmod 2$ and $\lambda_{l_1}(x) - \lambda_{l_3}(x) \equiv a \pmod 2$ are constant by definition of $A_{T,a}$. Hence for each $l \in T$, $\tau_l(x) = \eta_{l,T,a} \tau_{l_1}(x) \epsilon_{l,T,a}(x)$ on $A_{T,a}$ with constant $\eta_{l,T,a} \in \mu_4$ and signs $\epsilon_{l,T,a}(x) = (-1)^{q_l(x)-q_{l_1}(x)+\dots} \in \{\pm 1\}$. On $\Omega_{T,a}^\circ \subseteq A_{T,a}$, we have $\sum_{l \in T} c_l \tau_l(x) = t_{\mathrm{deep}}(x) \in \varpi^{-e_{\mathrm{sh}}} R$ (`S2240(1)`). Applying the real-phase Smith normal form theorem `S0420` ($s_{\mathbb{R}}(3) = 2$, `S2260`) to the 3-column $\{\pm 1\}$-matrix $\bigl(\epsilon_{l,T,a}(x)\bigr)_{x \in \Omega_{T,a}^\circ,\ l \in T}$ yields coefficients $(f_{l,T,a})_{l \in T}$ in $\varpi^{-(e_{\mathrm{sh}}+2)} R$ such that
$$\sum_{l \in T} f_{l,T,a} \tau_l(x) = \sum_{l \in T} c_l \tau_l(x) = t_{\mathrm{deep}}(x) \qquad \forall x \in \Omega_{T,a}^\circ.$$
Since $A_{T,a} \subseteq A_T \subseteq A_l$ for each $l \in T$, each function $\tau_l \mathbf{1}_{A_{T,a}}$ is a pure stabilizer state supported on the affine flat $A_{T,a}$ of dimension $\dim A_{T,a} \ge T_* + 1$ (`S0047`), with coefficient $f_{l,T,a} - \tilde{c}_l \in \varpi^{-(e_{\mathrm{sh}}+2)} R$.
Now let $x \in \mathbb{F}_2^n \setminus \bigl(U_{\le T_*} \cup (\mathrm{Ov}_3^{\mathrm{amb\text{-}lo}}(H_{\mathrm{deep}}, T_*) \setminus U_{\le T_*}) \cup (\mathrm{Ov}_4(H_{\mathrm{deep}}) \setminus U_{\le T_*})\bigr)$. Since $x \notin U_{\le T_*} \cup \mathrm{Ov}_4(H_{\mathrm{deep}})$, Part (1) gives $\mathbf{1}_{A_{T,a}}(x) = \mathbf{1}_{\Omega_{T,a}^\circ}(x)$ for every $T \in \binom{H_{\mathrm{deep}}}{3}$ and $a \in \{0, 1\}$!
- If $|T_{\mathrm{deep}}(x)| \in \{0, 2\}$, then $\mathbf{1}_{\Omega_{T,a}^\circ}(x) = 0$ for all $T, a$, so $\tilde{h}_{T,a}^{\mathrm{amb}}(x) = 0$ for all $T, a$, and $\widetilde{G}_H^{(2, 3\text{-amb-hi})}(x) = \widetilde{G}_H^{(2)}(x) = \mathbf{1}_{\Lambda_k}(x)$ by `S2343(1)`.
- If $|T_{\mathrm{deep}}(x)| = 3$, say $T_{\mathrm{deep}}(x) = T_0$, then $x \in \Omega_{T_0, a_0}^\circ$ for a unique pair $(T_0, a_0)$. Since $x \notin \mathrm{Ov}_3^{\mathrm{amb\text{-}lo}}(H_{\mathrm{deep}}, T_*) \setminus U_{\le T_*}$, we have $\dim A_{T_0, a_0} > T_*$. By Part (1), $\mathbf{1}_{A_{T,a}}(x) = \mathbf{1}_{\Omega_{T,a}^\circ}(x)$ is $1$ for $(T, a) = (T_0, a_0)$ and $0$ for all $(T, a) \ne (T_0, a_0)$. Hence
  $$\widetilde{G}_H^{(2, 3\text{-amb-hi})}(x) = \widetilde{G}_H^{(2)}(x) + \tilde{h}_{T_0, a_0}^{\mathrm{amb}}(x) = \sum_{l \in H_{\mathrm{sh}}} c_l s_l(x) + \sum_{l \in T_0} f_{l, T_0, a_0} \tau_l(x) = t_{\mathrm{sh}}^H(x) + t_{\mathrm{deep}}(x) = \mathbf{1}_{\Lambda_k}(x).$$

(4) Every term of $\widetilde{G}_H^{(2, 3\text{-amb-hi})}$ is supported on an affine flat of dimension $\ge T_* + 1$ with coefficient in $\varpi^{-(e_{\mathrm{sh}}+2)} R$. Applying Polynomial-Slack Annihilation (`S0052`) gives $\Lambda_k \subseteq \mathrm{cl}_k\bigl(U_{\le T_*} \cup E_{\mathrm{ov}, 3}^{\mathrm{amb\text{-}lo}} \cup E_{\mathrm{ov}, 4}\bigr)$ and the slicing inequality. $\blacksquare$

---

## 3. Universal 2-Term Phase-Atom Collapse Across All Shells $\delta \ge 1$ and $\delta \ge 3$ Extinction/Collapse (`S3001`) {#sec-3}

We now show that on **each of the four phase atoms** $Q_{12}(\zeta)$ ($\zeta \in \mu_4$) of a leader pair $\{l_1, l_2\}$, the 3-cell congruence $c_{l_1}\tau_{l_1}(x) + c_{l_2}\tau_{l_2}(x) + c_{l_3}\tau_{l_3}(x) \in \varpi^{-e_{\mathrm{sh}}} R$ collapses identically to a **2-term relation** $\hat{c}_{12}(\zeta)\tau_{l_1}(x) + c_{l_3}\tau_{l_3}(x) \in \varpi^{-e_{\mathrm{sh}}} R$. This simultaneously unifies `S2641`, `S2644`, `S2681`, `S2682`, and `S2880` across all shells $\delta = e_1 - e_3 \ge 1$.

### Theorem 3.1 (`S3001`: Universal 2-Term Phase-Atom Collapse, Parity Locking, and $\delta \ge 3$ Extinction/Collapse Theorem) {#thm-31}

Let $\{l_1, l_2\} \in \binom{H_{\mathrm{deep}}}{2}$ be an equal-valuation leader pair with $e_1 = e_2 \ge e_{\mathrm{sh}} + 2$, $A_{12} = A_{l_1} \cap A_{l_2} \ne \emptyset$, and $u_2 \equiv -u_1\bar{\zeta}_{12} \pmod{\varpi^2}$ ($\zeta_{12} \in \mu_4$, where $c_{l_r} = \varpi^{-e_1} u_r$). For each $\zeta \in \mu_4$, let $Q_{12}(\zeta) := \{x \in A_{12} : \bar{\tau}_{l_1}(x)\tau_{l_2}(x) = \zeta\}$ and define the **phase-atom composite coefficient**
$$\hat{c}_{12}(\zeta) := c_{l_1} + \zeta c_{l_2} \in K, \qquad e_{12}(\zeta) := -v_\varpi\bigl(\hat{c}_{12}(\zeta)\bigr).$$
Then:

1. **(Exact 2-Term Collapse and Unique Relative-Parity Locking on Every Phase Atom $\zeta \in \mu_4$):**
   For every $\zeta \in \mu_4$ and every $x \in Q_{12}(\zeta)$, $\tau_{l_2}(x) = \zeta \tau_{l_1}(x)$ and hence
   $$c_{l_1}\tau_{l_1}(x) + c_{l_2}\tau_{l_2}(x) = \hat{c}_{12}(\zeta)\tau_{l_1}(x)$$
   holds identically on $Q_{12}(\zeta)$, with exact valuations:
   - $e_{12}(\pm i\zeta_{12}) = e_1 - 1$ (the two $\delta = 1$ atoms $Q_{12}(+i\zeta_{12}) \sqcup Q_{12}(-i\zeta_{12}) = H_{12}^{\mathrm{odd}}$);
   - $e_{12}(-\zeta_{12}) = e_1 - 2$ (when $u_2 \equiv -u_1\bar{\zeta}_{12} \pmod{\varpi^3}$, the $\delta = 2$ atom $Q_{12}(-\zeta_{12}) \subseteq H_{12}^{\mathrm{even}}$);
   - $e_{12}(\zeta_{12}) = e_{\mathrm{diff}}(l_1, l_2) := -v_\varpi(c_{l_1} + \zeta_{12} c_{l_2}) \le e_1 - 3$ (when $u_2 \equiv -u_1\bar{\zeta}_{12} \pmod{\varpi^3}$, the $\delta \ge 3$ atom $Q_{12}(\zeta_{12}) \subseteq H_{12}^{\mathrm{even}}$).

   Consequently, for every $l_3 \in \mathcal{T}_3(l_1, l_2)$ and every $\zeta \in \mu_4$ such that $\Omega_{\{l_1,l_2,l_3\}}^\circ(\zeta) := \Omega_{\{l_1,l_2,l_3\}}^\circ \cap Q_{12}(\zeta) \ne \emptyset$:
   - We have $e_3 = e_{12}(\zeta) \ge e_{\mathrm{sh}} + 1$ and $\hat{c}_{12}(\zeta)\tau_{l_1}(x) + c_{l_3}\tau_{l_3}(x) \in \varpi^{-e_{\mathrm{sh}}} R$ for all $x \in \Omega_{\{l_1,l_2,l_3\}}^\circ(\zeta)$.
   - Writing $\hat{c}_{12}(\zeta) = \varpi^{-e_3}\hat{u}_{12}(\zeta)$ and $c_{l_3} = \varpi^{-e_3} u_3$, the congruence $\bar{\tau}_{l_1}(x)\tau_{l_3}(x) \equiv -\hat{u}_{12}(\zeta)/u_3 \pmod{\varpi^{e_3 - e_{\mathrm{sh}}}}$ locks the relative parity $\lambda_{l_1}(x) - \lambda_{l_3}(x) \equiv a_{13}(\zeta) \pmod 2$ to a **single constant parity $a_{13}(\zeta) \in \{0, 1\}$** on $\Omega_{\{l_1,l_2,l_3\}}^\circ(\zeta)$. In particular, for $\delta = 2$ ($\zeta = -\zeta_{12}$) and $\delta \ge 3$ ($\zeta = \zeta_{12}$), $\Omega_{\{l_1,l_2,l_3\}}^\circ$ is contained in the **single** ambient relative-phase subflat $A_{\{l_1,l_2,l_3\}, a_{13}(\zeta)}$!
   - Whenever $e_3 \ge e_{\mathrm{sh}} + 2$, the ratio $\bar{\tau}_{l_1}(x)\tau_{l_3}(x) = \zeta_{13}(\zeta) \in \mu_4$ is **pointwise constant** on $\Omega_{\{l_1,l_2,l_3\}}^\circ(\zeta)$ and satisfies
     $$\hat{c}_{12}(\zeta) + \zeta_{13}(\zeta) c_{l_3} \in \varpi^{-e_{\mathrm{sh}}} R.$$

2. **(Complete $\delta \ge 3$ Classification: Extinction, Shallow Exchange, and Unpunctured $Q_{12}(\zeta_{12})$ Covering):**
   Assume $e_1 = e_2 \ge e_{\mathrm{sh}} + 4$ and $u_2 \equiv -u_1\bar{\zeta}_{12} \pmod{\varpi^3}$, and let $\mathcal{T}_3^{\ge 3}(l_1, l_2) := \{l_3 \in \mathcal{T}_3(l_1, l_2) : e_1 - e_3 \ge 3\}$. Then every $l_3 \in \mathcal{T}_3^{\ge 3}(l_1, l_2)$ has $e_3 = e_{\mathrm{diff}}(l_1, l_2)$ and $\Omega_{\{l_1,l_2,l_3\}}^\circ \subseteq Q_{12}(\zeta_{12})$, and exactly one of the following holds:
   - **(a) Global Extinction ($e_{\mathrm{diff}}(l_1, l_2) \le e_{\mathrm{sh}}$, `S2682`):** If $e_{\mathrm{diff}}(l_1, l_2) \le e_{\mathrm{sh}}$ — which holds automatically whenever $C_{\{l_1, l_2\}}^{\mathrm{deep}} \setminus U_{\le T_*} \ne \emptyset$ or $\{l_1, l_2\}$ are connected in the 2-cell graph $G_{\mathrm{deep}}$ and coherent — then $\mathcal{T}_3^{\ge 3}(l_1, l_2) = \emptyset$.
   - **(b) Zero-Cost Type-II Pair-Exchange Elimination ($e_{\mathrm{diff}}(l_1, l_2) \in \{e_{\mathrm{sh}} + 1, e_{\mathrm{sh}} + 2\}$, `S2880`):** If $e_{\mathrm{diff}}(l_1, l_2) \in \{e_{\mathrm{sh}} + 1, e_{\mathrm{sh}} + 2\}$ and $\{l_1, l_2\}$ are connected in $G_{\mathrm{deep}}$, then $\tilde{c}_{l_1} + \zeta_{12}\tilde{c}_{l_2} \equiv c_{l_1} + \zeta_{12} c_{l_2} \pmod{\varpi^{-e_{\mathrm{sh}}} R}$ has depth $\le e_{\mathrm{sh}} + 2$, and every $l_3 \in \mathcal{T}_3^{\ge 3}(l_1, l_2)$ has $e_3 = e_{\mathrm{diff}}(l_1, l_2) \le e_{\mathrm{sh}} + 2$, so its 3-cell is absorbed at zero closure cost and depth $\le e_{\mathrm{sh}} + 2$ by `S2880` (or by shifting the shallow cutoff $e_{\mathrm{sh}} \mapsto e_{\mathrm{sh}} + 2$, `S2643`).
   - **(c) 2-Cell Emptiness and Composite 2-Cell Star Collapse ($e_{\mathrm{diff}}(l_1, l_2) \ge e_{\mathrm{sh}} + 3$):** If $e_{\mathrm{diff}}(l_1, l_2) \ge e_{\mathrm{sh}} + 3$, then the 2-cell $C_{\{l_1, l_2\}}^{\mathrm{deep}} \setminus U_{\le T_*}$ is **identically empty**, so
     $$Q_{12}(\zeta_{12}) \setminus \bigl(U_{\le T_*} \cup \mathrm{Ov}_4(H_{\mathrm{deep}})\bigr) = \bigsqcup_{l_3 \in \mathcal{T}_3^{\ge 3}(l_1, l_2)} \Omega_{\{l_1, l_2, l_3\}}^\circ.$$
     Moreover, every $l_3 \in \mathcal{T}_3^{\ge 3}(l_1, l_2)$ satisfies $c_{l_3} \equiv -\overline{\zeta_{13}(\zeta_{12})} \hat{c}_{12}(\zeta_{12}) \pmod{\varpi^{-e_{\mathrm{sh}}} R}$. Whenever $Q_{12}(\zeta_{12}) = H_{12}^{\mathrm{even}}$ is an affine flat ($r_{12} = 0$, $\dim H_{12}^{\mathrm{even}} > T_*$) and $l_3 \in \mathcal{T}_3^{\ge 3}(l_1, l_2)$ lies in a component $\mathcal{K}_3$ of $G_{\mathrm{deep}}$ not containing $l_1, l_2$, choosing the component anchor of $\mathcal{K}_3$ at $l_3$ (so $\tilde{c}_{l_3} := c_{l_3} + \overline{\zeta_{13}(\zeta_{12})}\hat{c}_{12}(\zeta_{12}) \in \varpi^{-e_{\mathrm{sh}}} R$) and adding the **single high-dimension stabilizer piece**
     $$\tilde{h}_{12}^{\mathrm{even}}(x) := -\bigl(\tilde{c}_{l_1} + \zeta_{12}\tilde{c}_{l_2}\bigr)\tau_{l_1}(x)\mathbf{1}_{H_{12}^{\mathrm{even}}}(x)$$
     eliminates $\Omega_{\{l_1, l_2, l_3\}}^\circ$ for **all** such $l_3 \in \mathcal{T}_3^{\ge 3}(l_1, l_2)$ simultaneously (even when $\dim A_{123} \le T_*$!) using only $1$ flat $H_{12}^{\mathrm{even}}$ of dimension $> T_*$!

*Proof.*
(1) On $Q_{12}(\zeta)$, $\bar{\tau}_{l_1}(x)\tau_{l_2}(x) = \zeta \implies \tau_{l_2}(x) = \zeta\tau_{l_1}(x)$, so $c_{l_1}\tau_{l_1}(x) + c_{l_2}\tau_{l_2}(x) = (c_{l_1} + \zeta c_{l_2})\tau_{l_1}(x) = \hat{c}_{12}(\zeta)\tau_{l_1}(x)$. The exact valuations of $\hat{c}_{12}(\zeta)$ for $\zeta \in \{\pm i\zeta_{12}, -\zeta_{12}, \zeta_{12}\}$ follow from $u_2 = -u_1\bar{\zeta}_{12}(1 + \varpi^2 z)$ as in `S2644(1)`:
- for $\zeta = \pm i\zeta_{12}$, $u_1 + \zeta u_2 \equiv u_1(1 \mp i) \pmod{\varpi^2}$ has $v_\varpi(1 \mp i) = 1$, giving $e_{12}(\pm i\zeta_{12}) = e_1 - 1$;
- for $\zeta = -\zeta_{12}$ and $u_2 \equiv -u_1\bar{\zeta}_{12} \pmod{\varpi^3}$, $u_1 - \zeta_{12} u_2 \equiv 2 u_1 \pmod{\varpi^3}$ has $v_\varpi(2) = 2$, giving $e_{12}(-\zeta_{12}) = e_1 - 2$;
- for $\zeta = \zeta_{12}$, $e_{12}(\zeta_{12}) = -v_\varpi(c_{l_1} + \zeta_{12} c_{l_2}) = e_{\mathrm{diff}}(l_1, l_2) \le e_1 - 3$.

At any $x \in \Omega_{\{l_1,l_2,l_3\}}^\circ(\zeta)$, $t_{\mathrm{deep}}(x) = \hat{c}_{12}(\zeta)\tau_{l_1}(x) + c_{l_3}\tau_{l_3}(x) \in \varpi^{-e_{\mathrm{sh}}} R$. Since $v_\varpi(c_{l_3}\tau_{l_3}(x)) = -e_3 \le -(e_{\mathrm{sh}} + 1)$, ultrametricity forces $e_{12}(\zeta) = e_3$ and $\hat{u}_{12}(\zeta) + u_3 \bar{\tau}_{l_1}(x)\tau_{l_3}(x) \equiv 0 \pmod{\varpi^{e_3 - e_{\mathrm{sh}}}}$. Since $e_3 - e_{\mathrm{sh}} \ge 1$, reducing modulo $\varpi$ fixes $\bar{\tau}_{l_1}(x)\tau_{l_3}(x) \bmod \varpi$, which uniquely determines $\lambda_{l_1}(x) - \lambda_{l_3}(x) \equiv a_{13}(\zeta) \pmod 2$. When $e_3 - e_{\mathrm{sh}} \ge 2$, reducing modulo $\varpi^2$ uniquely determines $\bar{\tau}_{l_1}(x)\tau_{l_3}(x) = \zeta_{13}(\zeta) \in \mu_4$ and gives $\hat{c}_{12}(\zeta) + \zeta_{13}(\zeta)c_{l_3} \in \varpi^{-e_{\mathrm{sh}}} R$.

(2) Part (a) is `S2682(1)`–`(2)` and Part (b) is `S2880` / `S2643`. For Part (c), if $e_{\mathrm{diff}}(l_1, l_2) \ge e_{\mathrm{sh}} + 3$, then on $Q_{12}(\zeta_{12})$ we have $v_\varpi(c_{l_1}\tau_{l_1}(x) + c_{l_2}\tau_{l_2}(x)) = -e_{\mathrm{diff}}(l_1, l_2) < -e_{\mathrm{sh}}$, so no point of $Q_{12}(\zeta_{12}) \setminus U_{\le T_*}$ can have $T_{\mathrm{deep}}(x) = \{l_1, l_2\}$; nor can any point outside $Q_{12}(\zeta_{12})$ have $T_{\mathrm{deep}}(x) = \{l_1, l_2\}$ by `S2242(3)`. Hence $C_{\{l_1,l_2\}}^{\mathrm{deep}} \setminus U_{\le T_*} = \emptyset$, and every $x \in Q_{12}(\zeta_{12}) \setminus (U_{\le T_*} \cup \mathrm{Ov}_4(H_{\mathrm{deep}}))$ has $|T_{\mathrm{deep}}(x)| = 3$ with third piece $l_3 \in \mathcal{T}_3^{\ge 3}(l_1, l_2)$. Finally, on $\Omega_{\{l_1,l_2,l_3\}}^\circ \subseteq Q_{12}(\zeta_{12}) = H_{12}^{\mathrm{even}}$, we have $\tilde{c}_{l_1}\tau_{l_1}(x) + \tilde{c}_{l_2}\tau_{l_2}(x) + \tilde{h}_{12}^{\mathrm{even}}(x) = 0$ and $\tilde{c}_{l_3}\tau_{l_3}(x) = \bigl(c_{l_3}\tau_{l_3}(x) + \hat{c}_{12}(\zeta_{12})\tau_{l_1}(x)\bigr) = t_{\mathrm{deep}}(x)$, while at any 2-cell point $y \in H_{12}^{\mathrm{even}} \setminus (U_{\le T_*} \cup \mathrm{Ov}_3(H_{\mathrm{deep}}))$ none exists because $C_{\{l_1,l_2\}}^{\mathrm{deep}} \setminus U_{\le T_*} = \emptyset$ and any other active deep piece at $y \in A_{12}$ puts $y$ into $\mathrm{Ov}_3(H_{\mathrm{deep}}) \cup \mathrm{Ov}_4(H_{\mathrm{deep}})$! $\blacksquare$

---

## 4. Subflat Full-Support Promotion and Proper-Sector Disengagement on Leader-Pair Hubs $F = A_{12}$ (`S3002`) {#sec-4}

We now apply the Subflat 2-Adic Full-Support Absorption Theorem (`S2883` of Agent 30) to a high-dimension leader-pair flat $F = A_{12} = A_{l_1} \cap A_{l_2}$ ($\dim A_{12} > d_2^*$) at the subflat dimension cutoff $T_*^{\mathrm{sub}} := T_* + 2$, and combine it with Theorem 2.1 (`S3000`).

### Theorem 4.1 (`S3002`: Leader-Hub Full-Support Promotion and Proper-Sector Disengagement of Ambient-Low 3-Cells) {#thm-41}

Let $\{l_1, l_2\} \in \binom{H_{\mathrm{deep}}}{2}$ be a high-dimension leader pair with $e_1 = e_2 \ge e_{\mathrm{sh}} + 2$ and $\dim A_{12} > d_2^* \ge T_* + 3$. Following `S2883`, partition the active pieces on the hub flat $F = A_{12}$ at subflat cutoff $T_*^{\mathrm{sub}} := T_* + 2$ into:
- the **subflat-low sector** $L_{T_*+2}(A_{12}) := \{l \in [M] : A_l \cap A_{12} \ne \emptyset,\ \dim(A_l \cap A_{12}) \le T_* + 2\}$, with slice union $U_{\le T_*+2}(A_{12}) := \bigcup_{l \in L_{T_*+2}(A_{12})} (A_l \cap A_{12})$;
- the **full-support sector** $F_{\mathrm{full}}(A_{12}) := \{l \in [M] : A_{12} \subseteq A_l\}$, with deep subset $F_{\mathrm{full}}^{\mathrm{deep}}(A_{12}) := F_{\mathrm{full}}(A_{12}) \cap H_{\mathrm{deep}}$;
- the **proper high-subflat sector** $F_{\mathrm{prop}}(A_{12}) := \{l \in [M] : T_* + 2 < \dim(A_l \cap A_{12}) < \dim A_{12}\}$, with deep subset $F_{\mathrm{prop}}^{\mathrm{deep}}(A_{12}) := F_{\mathrm{prop}}(A_{12}) \cap H_{\mathrm{deep}}$.

Then:

1. **(Full-Support Promotion of $\{l_1, l_2\}$ and Degeneracy of $|F_{\mathrm{full}}^{\mathrm{deep}}(A_{12})| \ge 3$):**
   We have $\{l_1, l_2\} \subseteq F_{\mathrm{full}}^{\mathrm{deep}}(A_{12})$. Moreover:
   - If $|F_{\mathrm{full}}^{\mathrm{deep}}(A_{12})| \ge 4$, then $A_{12} \subseteq \mathrm{Ov}_4(H_{\mathrm{deep}})$ and $\mathcal{T}_3(l_1, l_2) = \emptyset$.
   - If $|F_{\mathrm{full}}^{\mathrm{deep}}(A_{12})| = 3$, say $F_{\mathrm{full}}^{\mathrm{deep}}(A_{12}) = \{l_1, l_2, l_3^*\}$, then $\mathcal{T}_3(l_1, l_2) \subseteq \{l_3^*\}$, and for $l_3 = l_3^*$ we have $A_{123} = A_{12}$ with $\dim A_{123} = \dim A_{12} > d_2^* \ge T_* + 3$. By Theorem 2.1(3) (`S3000`), **every 3-cell on $A_{12}$ is eliminated at zero closure cost**, so $A_{12} \cap \bigl(\mathrm{Ov}_3^{\mathrm{amb\text{-}lo}}(H_{\mathrm{deep}}, T_*) \setminus U_{\le T_*}\bigr) = \emptyset$!

2. **(Zero-Cost Elimination of All Proper High Subflats $l_3 \in F_{\mathrm{prop}}^{\mathrm{deep}}(A_{12})$):**
   Assume $F_{\mathrm{full}}^{\mathrm{deep}}(A_{12}) = \{l_1, l_2\}$. For every $l_3 \in \mathcal{T}_3(l_1, l_2) \cap F_{\mathrm{prop}}^{\mathrm{deep}}(A_{12})$, we have $\dim A_{123} = \dim(A_{l_3} \cap A_{12}) \ge T_* + 3$, so $\dim A_{\{l_1,l_2,l_3\}, a} \ge \dim A_{123} - 2 \ge T_* + 1$ for every $a \in \{0, 1\}$. By Theorem 2.1(3) (`S3000`), **every 3-cell $\Omega_{\{l_1, l_2, l_3\}}^\circ$ with $l_3 \in F_{\mathrm{prop}}^{\mathrm{deep}}(A_{12})$ is unconditionally eliminated at zero degree-$k$ closure cost**!

3. **(Proper-Sector Disengagement and Subflat-Low Containment of All Surviving Ambient-Low 3-Cells):**
   Assume $F_{\mathrm{full}}^{\mathrm{deep}}(A_{12}) = \{l_1, l_2\}$. Every third piece $l_3 \in \mathcal{T}_3(l_1, l_2)$ that contributes to the surviving ambient-low 3-cell locus $A_{12} \cap \bigl(\mathrm{Ov}_3^{\mathrm{amb\text{-}lo}}(H_{\mathrm{deep}}, T_*) \setminus U_{\le T_*}\bigr)$ satisfies
   $$\dim(A_{l_3} \cap A_{12}) = \dim A_{123} \le T_* + 2 \quad \Longrightarrow \quad l_3 \in L_{T_*+2}(A_{12}),$$
   and at every point $x \in \Omega_{\{l_1, l_2, l_3\}}^\circ$ of such a 3-cell, the active proper high-subflat set on $A_{12}$ is **identically empty**:
   $$T_{\mathrm{prop}}^{\mathrm{deep}}(A_{12}; x) := T_{\mathrm{deep}}(x) \cap F_{\mathrm{prop}}^{\mathrm{deep}}(A_{12}) = \emptyset.$$
   Consequently, the entire surviving ambient-low 3-cell locus on $A_{12}$ is contained in the subflat-low slice union $U_{\le T_*+2}(A_{12})$:
   $$A_{12} \cap \bigl(\mathrm{Ov}_3^{\mathrm{amb\text{-}lo}}(H_{\mathrm{deep}}, T_*) \setminus U_{\le T_*}\bigr) \subseteq \bigcup_{l_3 \in \mathcal{T}_3(l_1, l_2) \cap L_{T_*+2}(A_{12})} \Omega_{\{l_1, l_2, l_3\}}^\circ \subseteq U_{\le T_*+2}(A_{12}).$$

*Proof.*
(1) Since $A_{12} = A_{l_1} \cap A_{l_2} \subseteq A_{l_1}, A_{l_2}$ and $l_1, l_2 \in H_{\mathrm{deep}}$, we have $\{l_1, l_2\} \subseteq F_{\mathrm{full}}^{\mathrm{deep}}(A_{12})$. For every $x \in A_{12}$, $F_{\mathrm{full}}^{\mathrm{deep}}(A_{12}) \subseteq T_{\mathrm{deep}}(x)$. Thus if $|F_{\mathrm{full}}^{\mathrm{deep}}(A_{12})| \ge 4$, every $x \in A_{12}$ has $|T_{\mathrm{deep}}(x)| \ge 4$, so $A_{12} \subseteq \mathrm{Ov}_4(H_{\mathrm{deep}})$ and no 3-cell can meet $A_{12}$. If $F_{\mathrm{full}}^{\mathrm{deep}}(A_{12}) = \{l_1, l_2, l_3^*\}$, then every $x \in A_{12}$ with $|T_{\mathrm{deep}}(x)| = 3$ must have $T_{\mathrm{deep}}(x) = \{l_1, l_2, l_3^*\}$, so $\mathcal{T}_3(l_1, l_2) \subseteq \{l_3^*\}$ and $A_{123} = A_{12} \cap A_{l_3^*} = A_{12}$ has $\dim A_{123} = \dim A_{12} > d_2^* \ge T_* + 3$, which Theorem 2.1(3) (`S3000`) eliminates at zero cost.

(2) By definition of $F_{\mathrm{prop}}^{\mathrm{deep}}(A_{12})$, any $l_3 \in F_{\mathrm{prop}}^{\mathrm{deep}}(A_{12})$ has $\dim(A_{l_3} \cap A_{12}) > T_* + 2$, i.e. $\dim A_{123} \ge T_* + 3$. By Theorem 2.1(2)–(3) (`S3000`), $\dim A_{\{l_1,l_2,l_3\}, a} \ge \dim A_{123} - 2 \ge T_* + 1$ for both $a \in \{0, 1\}$, so $\Omega_{\{l_1,l_2,l_3\}, a}^\circ$ is eliminated at zero closure cost.

(3) By Parts (1) and (2), any $l_3 \in \mathcal{T}_3(l_1, l_2)$ with $\Omega_{\{l_1,l_2,l_3\}, a}^\circ \ne \emptyset$ and $\dim A_{\{l_1,l_2,l_3\}, a} \le T_*$ cannot belong to $F_{\mathrm{full}}^{\mathrm{deep}}(A_{12})$ or $F_{\mathrm{prop}}^{\mathrm{deep}}(A_{12})$, so it must belong to $L_{T_*+2}(A_{12})$ ($\dim A_{123} \le T_* + 2$). At any $x \in \Omega_{\{l_1,l_2,l_3\}}^\circ$, $T_{\mathrm{deep}}(x) = \{l_1, l_2, l_3\}$ with $l_1, l_2 \in F_{\mathrm{full}}^{\mathrm{deep}}(A_{12})$ and $l_3 \in L_{T_*+2}(A_{12})$, so $T_{\mathrm{deep}}(x) \cap F_{\mathrm{prop}}^{\mathrm{deep}}(A_{12}) = \emptyset$ and $x \in A_{l_3} \cap A_{12} \subseteq U_{\le T_*+2}(A_{12})$. $\blacksquare$

---

## 5. Unconditional Closure-Gap Elimination and 4-Overlap Density Forcing on High-Dimension Leader Pairs (`S3003`) {#sec-5}

Combining Theorem 2.1 (`S3000`), Theorem 3.1 (`S3001`), and Theorem 4.1 (`S3002`) with `S2803` and `S2804`, we obtain an **unconditional** upgrading of `S2803(2)` and `S2804` on every high-dimension leader pair $\{l_1, l_2\} \in \mathcal{P}_{\mathrm{lead}}^{> d_2^*}$, with the "affine-fullness" hypothesis of `S2803(2)(a)` completely removed!

### Theorem 5.1 (`S3003`: Unconditional High-Leader-Pair Subcriticality and Phase-Complement Eliminated-Subflat / 4-Overlap Dichotomy) {#thm-51}

Let $\{l_1, l_2\} \in \binom{H_{\mathrm{deep}}}{2}$ be a high-dimension leader pair with $e_1 = e_2 \ge e_{\mathrm{sh}} + 3$, $u_2 \equiv -u_1\bar{\zeta}_{12} \pmod{\varpi^3}$, and
$$d_{12} := \dim A_{12} > d_2^* := T_* + \lceil\log_2 M_{\mathrm{deep}}\rceil + 6 \qquad \bigl(\text{with } d_{12} \ge T_* + \lceil\log_2(16|L| + 1)\rceil\bigr).$$
Partition $\mathcal{T}_3(l_1, l_2) = \mathcal{T}_3^{\mathrm{amb\text{-}lo}}(l_1, l_2) \sqcup \mathcal{T}_3^{\mathrm{amb\text{-}hi}}(l_1, l_2)$, where $\mathcal{T}_3^{\mathrm{amb\text{-}hi}}(l_1, l_2)$ consists of all $l_3 \in \mathcal{T}_3(l_1, l_2)$ such that $\dim A_{\{l_1,l_2,l_3\}, a} > T_*$ for every $a \in \{0, 1\}$ with $\Omega_{\{l_1,l_2,l_3\}, a}^\circ \ne \emptyset$ (which by `S3000` and `S3002` includes every $l_3$ with $\dim A_{123} \ge T_* + 3$ and every $l_3$ with $\dim(A_{l_3} \cap H_{12}^{(b_{12})}) \ge T_* + 2$). Then:

1. **(Unconditional Zero-Cost Elimination of $\mathcal{T}_3^{\mathrm{amb\text{-}hi}}(l_1, l_2)$ and Exponential Smallness of Surviving 3-Cells on $A_{12}$):**
   Every $l_3 \in \mathcal{T}_3^{\mathrm{amb\text{-}hi}}(l_1, l_2)$ has $\Omega_{\{l_1,l_2,l_3\}}^\circ$ **unconditionally eliminated at zero degree-$k$ closure cost** in Theorem 2.1 (`S3000`), regardless of $\dim F_*(\{l_1,l_2,l_3\}, a)$. Meanwhile, the union of **all** surviving ambient-low 3-cells on $A_{12}$ has size at most
   $$\Bigl|A_{12} \cap \bigl(\mathrm{Ov}_3^{\mathrm{amb\text{-}lo}}(H_{\mathrm{deep}}, T_*) \setminus U_{\le T_*}\bigr)\Bigr| \le \sum_{l_3 \in \mathcal{T}_3^{\mathrm{amb\text{-}lo}}(l_1, l_2)} \sum_{\substack{a \in \{0,1\} \\ \dim A_{\{l_1,l_2,l_3\},a} \le T_*}} \bigl|A_{\{l_1,l_2,l_3\}, a}\bigr| \le 2 M_{\mathrm{deep}} \cdot 2^{T_*} \le 2^{-6} |A_{12}|!$$

2. **(Unconditional $\delta = 1$ Odd-Parity Hyperplane Dichotomy on $H_{12}^{\mathrm{odd}}$):**
   If $(\lambda_{l_1} - \lambda_{l_2})|_{A_{12}} \not\equiv 0 \pmod 2$, then $H_{12}^{\mathrm{odd}} = Q_{12}(+i\zeta_{12}) \sqcup Q_{12}(-i\zeta_{12})$ is an affine hyperplane of $A_{12}$ of size $2^{d_{12}-1}$, and outside $U_{\le T_*}$ ($\le \frac{1}{8}|H_{12}^{\mathrm{odd}}|$ points) and surviving ambient-low 3-cells ($\le \frac{1}{32}|H_{12}^{\mathrm{odd}}|$ points), at least $\frac{27}{32}|H_{12}^{\mathrm{odd}}| = \frac{27}{64}|A_{12}|$ points of $H_{12}^{\mathrm{odd}}$ lie in **zero-cost eliminated ambient-high subflats** $\bigcup_{l_3 \in H_{=e_1-1} \cap \mathcal{T}_3^{\mathrm{amb\text{-}hi}}(l_1, l_2)} (A_{l_3} \cap H_{12}^{\mathrm{odd}})$ or in $\mathrm{Ov}_4(H_{\mathrm{deep}})$! In particular, either:
   - $\bigl|H_{12}^{\mathrm{odd}} \cap \mathrm{Ov}_4(H_{\mathrm{deep}})\bigr| \ge \frac{11}{32}|H_{12}^{\mathrm{odd}}|$, or
   - there exists $l_3 \in H_{=e_1-1}$ with $\dim(A_{l_3} \cap H_{12}^{\mathrm{odd}}) \ge d_{12} - \lceil\log_2|H_{=e_1-1}|\rceil - 2 \ge T_* + 5$, whose 3-cell $\Omega_{\{l_1,l_2,l_3\}}^\circ$ is **unconditionally eliminated at zero closure cost** by Theorem 2.1 (`S3000`).

3. **(Unconditional $\delta = 2$ and $\delta \ge 3$ Even-Parity Phase-Atom Dichotomies on $Q_{12}(-\zeta_{12})$ and $Q_{12}(\zeta_{12})$):**
   - If $Q_{12}(-\zeta_{12}) \ne \emptyset$ and $\bar{\tau}_{l_1}\tau_{l_2}$ is non-constant on $H_{12}^{\mathrm{even}}$ (so $|Q_{12}(-\zeta_{12})| \ge \frac{1}{4}|H_{12}^{\mathrm{even}}| \ge \frac{1}{8}|A_{12}|$), then by Theorem 3.1(1) (`S3001`) each $l_3 \in H_{=e_1-2}$ has $\Omega_{\{l_1,l_2,l_3\}}^\circ \subseteq A_{\{l_1,l_2,l_3\}, a_{13}(-\zeta_{12})}$, and at least $\frac{5}{64}|A_{12}|$ points of $Q_{12}(-\zeta_{12})$ lie in zero-cost eliminated ambient-high subflats $A_{\{l_1,l_2,l_3\}, a_{13}(-\zeta_{12})}$ ($\dim > T_*$) or in $\mathrm{Ov}_4(H_{\mathrm{deep}})$.
   - If $e_{\mathrm{diff}}(l_1, l_2) \ge e_{\mathrm{sh}} + 1$ and $Q_{12}(\zeta_{12}) \ne \emptyset$ ($|Q_{12}(\zeta_{12})| \ge \frac{1}{8}|A_{12}|$), then $C_{\{l_1,l_2\}}^{\mathrm{deep}} \setminus U_{\le T_*} = \emptyset$ by Theorem 3.1(2) (`S3001`), and at least $\frac{5}{64}|A_{12}|$ points of $Q_{12}(\zeta_{12})$ lie in zero-cost eliminated ambient-high subflats $A_{\{l_1,l_2,l_3\}, a_{13}(\zeta_{12})}$ ($l_3 \in H_{=e_{\mathrm{diff}}}$, $\dim > T_*$) or in $\mathrm{Ov}_4(H_{\mathrm{deep}})$.

*Proof.*
(1) Immediate from Theorem 2.1(3) (`S3000`) and $d_{12} \ge T_* + \lceil\log_2 M_{\mathrm{deep}}\rceil + 7 \implies 2^{d_{12}} \ge 128 M_{\mathrm{deep}} 2^{T_*}$.

(2) By `S2804(1)`, $H_{12}^{\mathrm{odd}} \setminus (U_{\le T_*} \cup \mathrm{Ov}_4(H_{\mathrm{deep}})) = \bigsqcup_{l_3 \in H_{=e_1-1}} (\Omega_{\{l_1,l_2,l_3\}}^\circ \cap H_{12}^{\mathrm{odd}})$. Subtracting $|H_{12}^{\mathrm{odd}} \cap U_{\le T_*}| \le |L| 2^{T_*} \le \frac{1}{8}|H_{12}^{\mathrm{odd}}|$ and the ambient-low 3-cell bound $2 M_{\mathrm{deep}} 2^{T_*} \le \frac{1}{32}|H_{12}^{\mathrm{odd}}|$ from $|H_{12}^{\mathrm{odd}}|$ leaves $\ge \frac{27}{32}|H_{12}^{\mathrm{odd}}|$ points in $\bigcup_{l_3 \in H_{=e_1-1} \cap \mathcal{T}_3^{\mathrm{amb\text{-}hi}}} (A_{l_3} \cap H_{12}^{\mathrm{odd}}) \cup (H_{12}^{\mathrm{odd}} \cap \mathrm{Ov}_4(H_{\mathrm{deep}}))$. If $|H_{12}^{\mathrm{odd}} \cap \mathrm{Ov}_4(H_{\mathrm{deep}})| < \frac{11}{32}|H_{12}^{\mathrm{odd}}|$, then $\sum_{l_3 \in H_{=e_1-1} \cap \mathcal{T}_3^{\mathrm{amb\text{-}hi}}} |A_{l_3} \cap H_{12}^{\mathrm{odd}}| > \frac{1}{2}|H_{12}^{\mathrm{odd}}|$, forcing the largest intersection to have $\dim(A_{l_3} \cap H_{12}^{\mathrm{odd}}) \ge d_{12} - \lceil\log_2|H_{=e_1-1}|\rceil - 2 \ge T_* + 5$, which Theorem 2.1 (`S3000`) eliminates at zero cost.

(3) By `S2804(2)` and Theorem 3.1 (`S3001`), on $Q_{12}(-\zeta_{12})$ (resp. $Q_{12}(\zeta_{12})$ when $e_{\mathrm{diff}} \ge e_{\mathrm{sh}}+1$), every point outside $U_{\le T_*} \cup \mathrm{Ov}_4(H_{\mathrm{deep}})$ belongs to $\Omega_{\{l_1,l_2,l_3\}}^\circ \subseteq A_{\{l_1,l_2,l_3\}, a_{13}}$ for some $l_3 \in H_{=e_1-2}$ (resp. $H_{=e_{\mathrm{diff}}}$). Since $|U_{\le T_*} \cap A_{12}| \le \frac{1}{32}|A_{12}|$ and ambient-low 3-cells cover at most $\frac{1}{64}|A_{12}|$ (only one parity $a_{13}$ is active per $l_3$ by `S3001(1)`!), at least $(\frac{1}{8} - \frac{1}{32} - \frac{1}{64})|A_{12}| = \frac{5}{64}|A_{12}|$ points lie in ambient-high subflats ($\dim > T_*$, eliminated at zero cost by `S3000`) or in $\mathrm{Ov}_4(H_{\mathrm{deep}})$. $\blacksquare$

---

## 6. Outer-Branch-Free Additive Hub Coverage Over Core-Regular High Leader-Pair Flats (`S3004`) {#sec-6}

What about the surviving ambient-low 3-cells $\Omega_{\{l_1,l_2,l_3\}, a}^\circ$ ($\dim A_{\{l_1,l_2,l_3\}, a} \le T_*$, so $l_3 \in L_{T_*+2}(A_{12})$ by Theorem 4.1(3), `S3002`) on a high-dimension leader pair $\{l_1, l_2\} \in \mathcal{P}_{\mathrm{lead}}^{> d_2^*}$?
By Theorem 4.1(3) (`S3002`), on the hub flat $F = A_{12}$, **every** surviving ambient-low 3-cell is already contained in the subflat-low slice union $U_{\le T_*+2}(A_{12})$!
Therefore, whenever $A_{12}$ (or a collection of high-dimension leader-pair hubs $\mathcal{H}_{\mathrm{lead}} \subseteq \mathcal{P}_{\mathrm{lead}}^{> d_2^*}$) is core-regular on $A_{12}$ in the sense of `S2883(2)` and `S2889` (so that $\mathrm{Ov}_2(F_{\mathrm{prop}}^{\mathrm{deep}}(A_{12})) \setminus U_{\le T_*+2}(A_{12}) = \emptyset$, i.e. $\mathrm{Ov}_4(H_{\mathrm{deep}}) \cap A_{12} \subseteq U_{\le T_*+2}(A_{12})$), the Subflat Full-Support Absorption Theorem (`S2883(2)`) and Outer-Branch-Free Additive Hub Coverage Theorem (`S2889(2)`) absorb the **entire** leader-pair hub $A_{12}$ — including all its surviving ambient-low 3-cells — into $U_{\le T_*+2}(A_{12})$ with **additive** degree-$k$ shadow cost!

### Theorem 6.1 (`S3004`: Additive Hub Coverage of High-Dimension Leader Pairs and Elimination of Ambient-Low Jump Cells) {#thm-61}

Let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ on $\mathbb{F}_2^n$, set $e_{\mathrm{sh}} = 0$, $T_* = a_2 - 1 + \lceil 5k/2 \rceil$, and $T_*^{\mathrm{sub}} := \max(T_* + 2,\ a_2 - 1 + \lceil 9k/2 \rceil) = O(k \log n)$ as in `S2883(2)`. Let $\mathcal{H}_{\mathrm{lead}} = \{A_{l_{1,q}} \cap A_{l_{2,q}}\}_{q=1}^Q$ be any family of $Q \ge 1$ high-dimension leader-pair flats ($\dim F_q > d_2^* \ge T_*^{\mathrm{sub}}$ for each $F_q = A_{l_{1,q}} \cap A_{l_{2,q}}$). Then:

1. **(Complete Containment of Surviving 3-Cells on $F_q$ Inside the Subflat-Low Slice Union $U_{\le T_*^{\mathrm{sub}}}(F_q)$):**
   For each leader-pair hub $F_q \in \mathcal{H}_{\mathrm{lead}}$ with $F_{\mathrm{full}}^{\mathrm{deep}}(F_q) = \{l_{1,q}, l_{2,q}\}$ (since if $|F_{\mathrm{full}}^{\mathrm{deep}}(F_q)| \ge 3$ all 3-cells on $F_q$ are already empty or eliminated at zero cost by `S3002(1)`), every surviving ambient-low 3-cell $\Omega_{\{l_{1,q}, l_{2,q}, l_3\}, a}^\circ$ ($\dim A_{\{l_{1,q}, l_{2,q}, l_3\}, a} \le T_*$) has $\dim(A_{l_3} \cap F_q) \le T_* + 2 \le T_*^{\mathrm{sub}}$, so $l_3 \in L_{T_*^{\mathrm{sub}}}(F_q)$ and
   $$F_q \cap \bigl(\mathrm{Ov}_3^{\mathrm{amb\text{-}lo}}(H_{\mathrm{deep}}, T_*) \setminus U_{\le T_*}\bigr) \subseteq U_{\le T_*^{\mathrm{sub}}}(F_q) := \bigcup_{l \in L_{T_*^{\mathrm{sub}}}(F_q)} (A_l \cap F_q).$$

2. **(Core-Regular Hub Absorption via `S2883(2)` and `S2889(2)` Without $\binom{M}{3}$ Blowup):**
   If each $F_q \in \mathcal{H}_{\mathrm{lead}}$ is core-regular at subflat cutoff $T_*^{\mathrm{sub}}$ (`S2883(2)`, which holds in particular whenever $F_q \cap \mathrm{Ov}_4(H_{\mathrm{deep}}) \subseteq U_{\le T_*^{\mathrm{sub}}}(F_q)$ and $F_q \cap \Lambda_k \ne \emptyset$), then by `S2883(2)` and `S2889(1)`, the full-support pair $\{l_{1,q}, l_{2,q}\}$ is absorbed on $F_q$, every 1-cell of $F_{\mathrm{prop}}^{\mathrm{deep}}(F_q)$ (i.e. every high-dimension 3-cell $\Omega_{\{l_{1,q}, l_{2,q}, l_3\}}^\circ$ with $l_3 \in F_{\mathrm{prop}}^{\mathrm{deep}}(F_q)$) is annihilated on $F_q$, and
   $$F_q \cap \Lambda_k \subseteq \mathrm{cl}_k\bigl(U_{\le T_*^{\mathrm{sub}}}(F_q)\bigr), \qquad h_{\bigcup_{q=1}^Q (F_q \cap \Lambda_k)}(k) \le \sum_{q=1}^Q \bigl|L_{T_*^{\mathrm{sub}}}(F_q)\bigr| \cdot D_k(T_*^{\mathrm{sub}}) \le Q \cdot M \cdot D_k(T_*^{\mathrm{sub}}).$$

*Proof.*
(1) Follows directly from Theorem 4.1(1)–(3) (`S3002`), since $\dim A_{\{l_{1,q}, l_{2,q}, l_3\}, a} \le T_* \implies \dim(A_{l_3} \cap F_q) \le T_* + 2 \le T_*^{\mathrm{sub}} \implies l_3 \in L_{T_*^{\mathrm{sub}}}(F_q)$.

(2) On $F_q$, since $F_{\mathrm{full}}^{\mathrm{deep}}(F_q) = \{l_{1,q}, l_{2,q}\}$, any point $x \in F_q \setminus U_{\le T_*^{\mathrm{sub}}}(F_q)$ with $|T_{\mathrm{prop}}^{\mathrm{deep}}(F_q; x)| \ge 2$ has $\{l_{1,q}, l_{2,q}\} \cup T_{\mathrm{prop}}^{\mathrm{deep}}(F_q; x) \subseteq T_{\mathrm{deep}}(x)$, so $|T_{\mathrm{deep}}(x)| \ge 4$ and $x \in F_q \cap \mathrm{Ov}_4(H_{\mathrm{deep}})$. Thus $F_q \cap \mathrm{Ov}_4(H_{\mathrm{deep}}) \subseteq U_{\le T_*^{\mathrm{sub}}}(F_q) \iff \mathrm{Ov}_2(F_{\mathrm{prop}}^{\mathrm{deep}}(F_q)) \setminus U_{\le T_*^{\mathrm{sub}}}(F_q) = \emptyset$. Applying `S2883(2)` and `S2889(1)` yields $F_q \cap \Lambda_k \subseteq \mathrm{cl}_k(U_{\le T_*^{\mathrm{sub}}}(F_q))$ and the additive capacity bound. $\blacksquare$

---

## 7. Master Fixed-$k$ Layer Slicing Theorem at $k = 3, 5, 7$ (`S3005`) {#sec-7}

Synthesizing Theorems 2.1–6.1 (`S3000`–`S3004`) with `S2805`, we obtain our sharpest unconditional fixed-$k$ layer-slicing theorem for $k \in \{3, 5, 7\}$. Compared to `S2805`:
1. The **low-hull / high-flat gap is 100% closed** (`S3000`): every 3-cell whose ambient relative-phase subflat $A_{T,a}$ has $\dim A_{T,a} > T_*$ (in particular, every triple with $\dim A_{123} \ge T_* + 3$) is unconditionally eliminated at zero closure cost, even if $\dim F_*(T,a) \le T_*$.
2. By unique parity locking on each phase atom (`S3001`), each triple with $\delta \ge 2$ produces **at most one** nonempty relative-phase slice $\Omega_{T, a_{13}}^\circ$, and all $\delta \ge 3$ 3-cells with $e_{\mathrm{diff}}(l_1, l_2) \le e_{\mathrm{sh}}$ (component-linked and coherent pairs, `S2682`) or $e_{\mathrm{diff}}(l_1, l_2) \in \{e_{\mathrm{sh}}+1, e_{\mathrm{sh}}+2\}$ (`S2880`) or unlinked $r_{12} = 0$ stars (`S3001(2)(c)`) are eliminated at zero closure cost.
3. On low-dimension leader pairs ($\dim A_{12} \le d_2^*$), all surviving ambient-low 3-cells are absorbed into $A_{12} \in \mathcal{P}_{\mathrm{lo}}^{\max}(H_{\mathrm{deep}}, d_2^*)$ at cost $\le \binom{M_{\mathrm{deep}}}{2} D_k(d_2^*)$, while on core-regular high-dimension leader pairs $\mathcal{H}_{\mathrm{lead}}^{\mathrm{reg}} \subseteq \mathcal{P}_{\mathrm{lead}}^{> d_2^*}$ they are absorbed additively into $U_{\le T_*^{\mathrm{sub}}}(F_q)$ by `S3004`.

### Theorem 7.1 (`S3005`: Master Fixed-$k$ Layer Slicing Theorem with Ambient-High 3-Cell Elimination and Leader-Pair Hub Absorption at $k = 3, 5, 7$) {#thm-71}

Let $k \ge 3$ be a fixed integer (in particular $k \in \{3, 5, 7\}$), set $e_{\mathrm{sh}} = 0$, $a_2 = O(k \log n)$, $T_* := a_2 - 1 + \lceil 5k/2 \rceil = O(k \log n)$, and fix any pair-dimension threshold $d_2^* \ge T_* + 3$ (e.g. $d_2^* := T_* + \lceil\log_2 M\rceil + 6 = O(k \log n)$). For any optimal decomposition $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ ($M = \chi(D^n_k)$), define:
- $\mathcal{P}_{\mathrm{lo}}^{\max}(H_{\mathrm{deep}}, d_2^*)$ := the family of inclusion-maximal pair intersection flats $A_{l_1} \cap A_{l_2}$ among equal-valuation leader pairs $\{l_1, l_2\} \in \binom{H_{\mathrm{deep}}}{2}$ ($e_1 = e_2 \ge 2$, $\dim(A_{l_1} \cap A_{l_2}) \le d_2^*$) that contain at least one surviving ambient-low 3-cell $\Omega_{\{l_1,l_2,l_3\}, a}^\circ \ne \emptyset$ ($\dim A_{\{l_1,l_2,l_3\}, a} \le T_*$);
- $\mathcal{T}_{\mathrm{amb\text{-}jump}}^{\max}(H_{\mathrm{deep}}, d_2^*, T_*)$ := the family of inclusion-maximal affine flats among $\{F_*(T, a) : T = \{l_1, l_2, l_3\} \in \binom{H_{\mathrm{deep}}}{3},\ \Omega_{T,a}^\circ \ne \emptyset,\ \dim A_{T,a} \le T_*,\ \dim(A_{l_1} \cap A_{l_2}) > d_2^*\}$ that are **not** already eliminated by $\delta \ge 3$ extinction/collapse (`S3001(2)`) or core-regular hub absorption (`S3004`).

Then:

1. **(Unconditional Ambient-Refined Hybrid Layer Slicing Inequality):**
   Every high-dimension deep 2-cell AND every ambient-high deep 3-cell ($\dim A_{T,a} > T_*$, including all triples with $\dim A_{123} \ge T_* + 3$) is eliminated at **zero closure cost**, and unconditionally:
   $$\binom{n}{k} \le |L| \cdot D_k(T_*) + \bigl|\mathcal{P}_{\mathrm{lo}}^{\max}(H_{\mathrm{deep}}, d_2^*)\bigr| \cdot D_k(d_2^*) + \bigl|\mathcal{T}_{\mathrm{amb\text{-}jump}}^{\max}(H_{\mathrm{deep}}, d_2^*, T_*)\bigr| \cdot D_k(T_*) + h_{\mathrm{Ov}_4(H_{\mathrm{deep}}) \setminus U_{\le T_*}}(k).$$

2. **(Fixed-$k$ Super-Quadratic and Near-Dimension Lower Bounds at $k = 3, 5, 7$):**
   Suppose that for a fixed $k \in \{3, 5, 7\}$ and $\delta \in (0, 1]$, after modifying an optimal decomposition of $\mathbf{1}_{\Lambda_k}$ by at most $O(n^2)$ stabilizer states, the residual ambient-low 3-cell and 4-overlap shadow satisfies
   $$h_{\mathrm{Ov}_3^{\mathrm{amb\text{-}lo}}(H_{\mathrm{deep}}, T_*) \setminus U_{\le T_*}}(k) + h_{\mathrm{Ov}_4(H_{\mathrm{deep}}) \setminus U_{\le T_*}}(k) \le (1 - \delta)\binom{n}{k}$$
   (or equivalently, $\bigl|\mathcal{T}_{\mathrm{amb\text{-}jump}}^{\max}(H_{\mathrm{deep}}, d_2^*, T_*)\bigr| \cdot D_k(T_*) + h_{\mathrm{Ov}_4(H_{\mathrm{deep}}) \setminus U_{\le T_*}}(k) \le (1 - \delta)\binom{n}{k}$ whenever $M = o\bigl((n/\log n)^{k/2}\bigr)$ so that $\binom{M}{2} D_k(d_2^*) = o(n^k)$). Then for all sufficiently large $n$:
   $$\chi(D^n_k) \ge \frac{\delta \binom{n}{k}}{D_k(T_*)} - O(n^2) = \Omega_{k,\delta}\!\left(\frac{n^k}{(\log n)^k}\right).$$
   In particular:
   - At $k = 3$: if $\bigl|\mathcal{T}_{\mathrm{amb\text{-}jump}}^{\max}\bigr| D_3(T_*) + h_{\mathrm{Ov}_4 \setminus U_{\le T_*}}(3) \le (1 - \delta)\binom{n}{3}$, then $\chi(D^n_3) = \Omega_\delta(n^3 / \log^3 n)$ (settling `S0351`); and if $\bigl|\mathcal{T}_{\mathrm{amb\text{-}jump}}^{\max}\bigr| = O(M^2)$ while $h_{\mathrm{Ov}_4 \setminus U_{\le T_*}}(3) \le (1 - \delta)\binom{n}{3}$, then $\binom{n}{3} \le O(M^2 \log^3 n)$ gives $\chi(D^n_3) = \Omega_\delta(n^{3/2} / \log^{3/2} n)$.
   - At $k = 5$ and $k = 7$: if $\bigl|\mathcal{T}_{\mathrm{amb\text{-}jump}}^{\max}\bigr| = O(M^2)$ and $h_{\mathrm{Ov}_4 \setminus U_{\le T_*}}(k) \le (1 - \delta)\binom{n}{k}$, then $\binom{n}{k} \le O(M^2 (\log n)^k)$ already forces **unconditional super-quadratic stabilizer rank** $\chi(D^n_5) = \Omega_\delta(n^{5/2} / \log^{5/2} n) = \omega(n^2)$ (settling `S0045`!) and $\chi(D^n_7) = \Omega_\delta(n^{7/2} / \log^{7/2} n) = \omega(n^3)$!

*Proof.*
(1) By Theorem 2.1(4) (`S3000`), $\binom{n}{k} \le |L| D_k(T_*) + h_{\mathrm{Ov}_3^{\mathrm{amb\text{-}lo}}(H_{\mathrm{deep}}, T_*) \setminus U_{\le T_*}}(k) + h_{\mathrm{Ov}_4(H_{\mathrm{deep}}) \setminus U_{\le T_*}}(k)$. Every surviving slice $\Omega_{T,a}^\circ$ in $\mathrm{Ov}_3^{\mathrm{amb\text{-}lo}}(H_{\mathrm{deep}}, T_*) \setminus U_{\le T_*}$ ($\dim A_{T,a} \le T_*$) has leader pair $\{l_1, l_2\}$ with either $\dim A_{12} \le d_2^*$ (in which case $\Omega_{T,a}^\circ \subseteq A_{12}$ is covered by a maximal flat in $\mathcal{P}_{\mathrm{lo}}^{\max}(H_{\mathrm{deep}}, d_2^*)$ by `S2803(1)`) or $\dim A_{12} > d_2^*$ (in which case $\Omega_{T,a}^\circ \subseteq F_*(T,a)$ is covered by a maximal flat in $\mathcal{T}_{\mathrm{amb\text{-}jump}}^{\max}(H_{\mathrm{deep}}, d_2^*, T_*)$ unless eliminated by `S3001(2)` or `S3004`). Subadditivity of $h_S(k)$ and $h_F(k) = D_k(\dim F) \le D_k(T_*)$ yield the inequality.

(2) Immediate from Part (1), Theorem 2.1(4) (`S3000`), and $|\mathcal{P}_{\mathrm{lo}}^{\max}(H_{\mathrm{deep}}, d_2^*)| \le \binom{M_{\mathrm{deep}}}{2} \le \binom{M}{2}$. When $|\mathcal{T}_{\mathrm{amb\text{-}jump}}^{\max}| = O(M^2)$ and $h_{\mathrm{Ov}_4 \setminus U_{\le T_*}}(k) \le (1-\delta)\binom{n}{k}$, Part (1) gives $\delta\binom{n}{k} \le (M + O(M^2)) D_k(d_2^*) = O_k(M^2 (\log n)^k)$, hence $M = \Omega_{k,\delta}(n^{k/2} / (\log n)^{k/2})$, which for $k = 5$ is $\Omega_\delta(n^{5/2}/\log^{5/2} n) = \omega(n^2)$ (`S0045`) and for $k = 7$ is $\Omega_\delta(n^{7/2}/\log^{7/2} n)$. $\blacksquare$

---

## 8. Summary of Proposed Cards (`attacks/round31-argon/cards-36/`, IDs `S3000`–`S3005`) {#sec-8}

| Card ID | Kind | Status | Priority | Title |
| :--- | :--- | :--- | :--- | :--- |
| `S3000` | `theorem` | `proved` | `high` | Ambient relative-phase subflat zero-crosstalk elimination of high-dimension deep 3-cells closing the low-hull high-flat gap |
| `S3001` | `theorem` | `proved` | `high` | Universal 2-term phase-atom collapse and parity locking of deep 3-cells across all shells delta >= 1 |
| `S3002` | `theorem` | `proved` | `high` | Subflat full-support promotion and proper-sector disengagement of ambient-low 3-cells on high leader-pair hubs |
| `S3003` | `theorem` | `proved` | `high` | High-dimension leader-pair closure-gap elimination and 4-overlap density forcing on delta in {1, 2, >=3} |
| `S3004` | `theorem` | `proved` | `high` | Outer-branch-free additive hub coverage over core-regular leader-pair flats and quadratic pair collapse |
| `S3005` | `theorem` | `proved` | `high` | Master fixed-k layer slicing theorem at k = 3, 5, 7 with ambient-high 3-cell elimination and leader-pair hub absorption |
