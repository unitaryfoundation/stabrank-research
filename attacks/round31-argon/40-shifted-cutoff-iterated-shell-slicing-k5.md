# Round 31 (Branch `argon`, Wave 3) — Agent 40: Shifted-Cutoff Shell-Stratified Layer Slicing, Four-Branch 3-Cell Coefficient Locking, and 2–3 Forest Component Collapse at Fixed $k \in \{3, 5, 7\}$

**Author:** Agent 40 (Round 31, Wave 3, branch `argon`)  
**Date:** 2026-10-22  
**Assigned ID Block:** `S3080`–`S3099` (used: `S3080`–`S3093` in `attacks/round31-argon/cards-40/`)  
**Status:** Complete — 14 new proved theorems (`S3080`–`S3093`). No direct edits to `ledger/`.

---

## 0. Executive Summary

This report synthesizes three major Wave 2 engines—**Shifted-Cutoff Component Collapse (`S2643`, `S2644`)**, **Unconditional Shell-Stratified Layer Slicing (`S2669`–`S2671`)**, and **Zero-Crosstalk High-3-Cell Residual Pruning (`S2802`)**—together with the **$\delta = 1, 2$ Parity-Hyperplane Self-Puncture & Modulo-$\varpi^3$ 4-Cell Dual-Parity Laws (`S2681`–`S2683`)**, and develops a new **Four-Branch 3-Cell Phase & Coefficient Locking and 2–3 Forest Component Collapse Theory (`S3080`–`S3093`)** for fixed $k \in \{3, 5, 7\}$.

Our main mathematical results are organized into fourteen theorems (`S3080`–`S3093`):

1. **Unified Shifted-Cutoff Shell-Stratified Layer Slicing and Carry-Degree Threshold Law at Fixed $k \in \{3, 5, 7\}$ (`S3080`, §1):**
   Combining `S2643` (shifted-cutoff collapse at general $e_{\mathrm{cut}} \ge 0$), `S2664`–`S2669` (top-shell valuation induction), and `S2668` (explicit $\mathbb{F}_2$-polynomial carry degree), we establish for every integer $e_{\mathrm{cut}} \ge 0$ and dimension cutoff $T_*(e_{\mathrm{cut}}) := a_{N_{\mathrm{eff}}} - 1 + \lceil\frac{k}{2}(e_{\mathrm{cut}} + 5)\rceil$ ($N_{\mathrm{eff}} = \lfloor(e_{\mathrm{cut}}+2)/2\rfloor + 2$) the exact shell-free inequality
   $$\binom{n}{k} \le |L| \cdot D_k\bigl(T_*(e_{\mathrm{cut}})\bigr) + h_{\mathcal{E}_{e_{\mathrm{cut}}+2}}(k),$$
   where the shifted-cutoff shell-defect locus
   $$\mathcal{E}_{e_{\mathrm{cut}}+2} := \bigcup_{e = e_{\mathrm{cut}}+3}^{E_{\max}} \mathcal{N}_e^{\mathrm{eff}} \subseteq \Bigl(\operatorname{Ov}_2(H_{\ge e_{\mathrm{cut}}+3}) \cap \operatorname{Ov}_3(H_{\ge e_{\mathrm{cut}}+1})\Bigr) \setminus U_{\le T_*}$$
   **completely excludes**:
   - all cells of multiplicity $\le 2$ in $H_{\ge e_{\mathrm{cut}}+1}$;
   - all $m$-cells ($m \ge 3$) with $|T \cap H_{\ge e_{\mathrm{cut}}+1}| \le 2$ (including all 3-cells with $e_3 \le e_{\mathrm{cut}}$ across all gap regimes $\delta \ge 1$ by `S2643`, and at $e_{\mathrm{cut}} = 2$ all mixed-layer 3-cells of `S2402(3)`) or with $|T \cap H_{\ge e_{\mathrm{cut}}+3}| \le 1$ (including all overlaps of arbitrary multiplicity $m \ge 3$ supported inside $H_{\le e_{\mathrm{cut}}+2}$, since shells $\le e_{\mathrm{cut}}+2$ already lie in $\varpi^{-(e_{\mathrm{cut}}+2)} R$ and are never shifted in `S2669`);
   - all equi-shell 3-cells ($e_1 = e_2 = e_3$, empty by `S2400`/`S2401`);
   - all $\delta \ge 3$ 3-cells where $l_1, l_2$ are linked in the pure 2-cell component graph (`S2666`, `S2682(2)`).
   Moreover, by `S2668(2)`, the kept shallow depth $e_{\mathrm{cut}} + 2$ has $\mathbb{F}_2$-polynomial carry degree at most $(e_{\mathrm{cut}} + 2) + 2 = e_{\mathrm{cut}} + 4$: at $e_{\mathrm{cut}} = 0$ (depth $2$, `S2671`), the carry degree is $2 + 2 = 4 < 5$ at $k = 5$ ($T_*(0) = a_2 + 12$); at $e_{\mathrm{cut}} = 2$ (depth $4$, `S2643`), the carry degree is $4 + 2 = 6 < 7$ at $k = 7$ ($T_*(2) = a_4 + 17$ at $k = 5$ and $a_4 + 24$ at $k = 7$).

2. **Universal Four-Branch Phase & Coefficient Locking Law on Deep 3-Cells (`S3081`, §2):**
   Under canonical $\varpi^3$-normalization $c_l = \varpi^{-e_l}(1 + \varpi^3 r_l)$ ($r_l \in R$, `S2342(1)`), let $T = \{l_1, l_2, l_3\} \in \binom{H_{\mathrm{deep}}}{3}$ ($H_{\mathrm{deep}} = H_{\ge e_{\mathrm{sh}}+1}$) be any realized deep 3-cell outside $\operatorname{Ov}_4(H_{\mathrm{deep}})$ with $e_1 = e_2 > e_3 \ge e_{\mathrm{sh}} + 3$. Partition $\Omega_T^\circ = C_T^{\mathrm{deep}} \setminus U_{\le T_*}$ into the four branch loci $\Omega_{T, b}^\circ := \Omega_T^\circ \cap Q_{12}(\zeta_b)$ ($b \in \{1, 2, 3, 4\}$), where:
   - **Branch 1 ($b = 1$):** $\delta = e_1 - e_3 \ge 3$, $\zeta_1 = -1$ ($\tau_{l_2} = -\tau_{l_1}$ on $Q_{12}(-1)$), $e_3 = e_{\mathrm{diff}}(l_1, l_2) := -v_\varpi(c_{l_1} - c_{l_2})$;
   - **Branch 2 ($b = 2$):** $\delta = 2$ ($e_3 = e_1 - 2$), $\zeta_2 = +1$ ($\tau_{l_2} = +\tau_{l_1}$ on $Q_{12}(+1)$);
   - **Branch 3 ($b = 3$):** $\delta = 1$ ($e_3 = e_1 - 1$), $\zeta_3 = +i$ ($\tau_{l_2} = +i\tau_{l_1}$ on $Q_{12}(+i)$);
   - **Branch 4 ($b = 4$):** $\delta = 1$ ($e_3 = e_1 - 1$), $\zeta_4 = -i$ ($\tau_{l_2} = -i\tau_{l_1}$ on $Q_{12}(-i)$).
   We prove that on every non-empty branch $\Omega_{T, b}^\circ$:
   1. **Simultaneous Phase Locking to $\tau_{l_1}(x)$:** Both $\tau_{l_2}(x) = \zeta_b \tau_{l_1}(x)$ AND $\tau_{l_3}(x) = \eta_b(l_1, l_2) \tau_{l_1}(x)$ are locked to $\tau_{l_1}(x)$, where $\eta_b = \eta_b(l_1, l_2) \in \mu_4$ is the unique fourth root of unity satisfying $\varpi^{e_3}(c_{l_1} + \zeta_b c_{l_2}) \equiv -\overline{\eta_b} \pmod{\varpi^3 R}$ and depends **only on the leader pair $(l_1, l_2)$ and the branch index $b$** (100% independent of $x$ and of the third piece $l_3$!).
   2. **Four-Branch Coefficient Locking Law:** The combined coefficient satisfies
      $$\bigl(c_{l_1} + \zeta_b c_{l_2}\bigr) + \eta_b c_{l_3} \in \varpi^{-e_{\mathrm{sh}}} R \quad \Longleftrightarrow \quad \tilde{c}_{l_3}^{(b)}(l_1, l_2) := c_{l_3} + \overline{\eta_b}\bigl(c_{l_1} + \zeta_b c_{l_2}\bigr) \in \varpi^{-e_{\mathrm{sh}}} R.$$
      When $r_{l_1} \equiv r_{l_2} \pmod{\varpi^2 R}$, $\eta_2 = +i$, $\eta_3 = -1$, and $\eta_4 = +i$, locking $c_{l_3}$ modulo $\varpi^{-e_{\mathrm{sh}}} R$ to the four explicit linear combinations:
      $$c_{l_3} \in \Bigl\{\pm(c_{l_1} - c_{l_2}),\quad i(c_{l_1} + c_{l_2}),\quad c_{l_1} + i c_{l_2},\quad i(c_{l_1} - i c_{l_2})\Bigr\} + \varpi^{-e_{\mathrm{sh}}} R!$$
   3. **Single-State Shallow Collapse on $\Omega_{T, b}^\circ$:** At every point $x \in \Omega_{T, b}^\circ$, the entire 3-cell sum collapses to a single shallow stabilizer term:
      $$c_{l_1}\tau_{l_1}(x) + c_{l_2}\tau_{l_2}(x) + c_{l_3}\tau_{l_3}(x) = \tilde{c}_{l_3}^{(b)}(l_1, l_2) \tau_{l_3}(x) \in \varpi^{-e_{\mathrm{sh}}} R.$$

3. **Cross-Branch Remainder Locking and Single-Atom Confinement of $\delta = 1$ 3-Cells (`S3082`, §3):**
   Because $\eta_4(l_1, l_2) = -i \eta_3(l_1, l_2)$ ($\overline{\eta_4} = i\overline{\eta_3}$), if a $\delta = 1$ leader pair $\{l_1, l_2\} \subseteq H_{=e_1}$ ($e_3 = e_1 - 1 \ge e_{\mathrm{sh}} + 3$) has a Branch-3 third piece $l_3$ ($\Omega_{\{l_1,l_2,l_3\}, 3}^\circ \ne \emptyset$) and a Branch-4 third piece $l'_3$ ($\Omega_{\{l_1,l_2,l'_3\}, 4}^\circ \ne \emptyset$), then subtracting their Branch-3 and Branch-4 coefficient locks yields
   $$c_{l_3} - c_{l'_3} \equiv -\overline{\eta_3}(1 - i)(c_{l_1} - c_{l_2}) = i\overline{\eta_3}\varpi(c_{l_1} - c_{l_2}) \pmod{\varpi^{-e_{\mathrm{sh}}} R}.$$
   In particular, if a single $\delta = 1$ 3-cell $T = \{l_1, l_2, l_3\}$ ($l_3 = l'_3$) meets **both** $Q_{12}(+i)$ and $Q_{12}(-i)$ off $U_{\le T_*}$, then $\varpi(c_{l_1} - c_{l_2}) \in \varpi^{-e_{\mathrm{sh}}} R$, forcing $c_{l_1} - c_{l_2} \in \varpi^{-(e_{\mathrm{sh}}+1)} R$ and locking all three normalized remainders $r_{l_1} \equiv r_{l_2} \equiv r_{l_3} \pmod{\varpi^{e_3 - e_{\mathrm{sh}} - 1} R}$! Conversely, whenever $c_{l_1} - c_{l_2} \notin \varpi^{-(e_{\mathrm{sh}}+1)} R$, **every** $\delta = 1$ 3-cell $\Omega_T^\circ$ with leader pair $\{l_1, l_2\}$ is confined to a **single phase atom** $Q_{12}(+i)$ OR $Q_{12}(-i)$.

4. **Universal Mixed-Layer Extinction for All Pure 3-Cells With $e_3 \ge 3$ Without Leader Co-Locking (`S3083`, §4):**
   Upgrading `S2402(3)` by dropping the hypothesis $c_{l_2} = -\bar{\zeta}_{12} c_{l_1}$: for **every** full-web 3-cell $T = \{l_1, l_2, l_3\} \in \binom{H}{3}$ with $e_1 = e_2 > e_3 \ge 3$ and every branch $b \in \{1, 2, 3, 4\}$, because $\varpi^{e_3}\mathbf{1}_{\Lambda_k}(x) \in \varpi^3 R$ holds at **both** in-layer and outside-layer points, `S3081` locks $\tau_{l_2}(x) = \zeta_b\tau_{l_1}(x)$ and $\tau_{l_3}(x) = \eta_b\tau_{l_1}(x)$ across all of $\Omega_{T, b}^\circ = (C_T^H \setminus U_{\le T_*}) \cap Q_{12}(\zeta_b)$, so
   $$\mathbf{1}_{\Lambda_k}(x) = g_T^H(x) = \bigl(c_{l_1} + \zeta_b c_{l_2} + \eta_b c_{l_3}\bigr)\tau_{l_1}(x) \implies \mathbf{1}_{\Lambda_k}(x) = \bigl|c_{l_1} + \zeta_b c_{l_2} + \eta_b c_{l_3}\bigr| \quad \forall x \in \Omega_{T, b}^\circ.$$
   Thus $\mathbf{1}_{\Lambda_k}(x)$ is **constant on $\Omega_{T, b}^\circ$**: no branch $\Omega_{T, b}^\circ$ with $e_3 \ge 3$ can ever meet both $\Lambda_k$ and $\mathbb{F}_2^n \setminus \Lambda_k$! Moreover, if $\Omega_{T, b}^\circ \cap \Lambda_k \ne \emptyset$, then $\Omega_{T, b}^\circ \subseteq \Lambda_k$, $\tau_{l_1}, \tau_{l_2}, \tau_{l_3}$ are constant on $\Omega_{T, b}^\circ$, and $|\Omega_{T, b}^\circ| \le D_k(\dim F_*(T, b))$.

5. **Branch-Star Third-Piece Mutual Coefficient Collapse (`S3084`, §5):**
   For any leader pair $\{l_1, l_2\} \subseteq H_{=e_1}$ and any branch $b \in \{1, 2, 3, 4\}$ at depth $e_3 \ge e_{\mathrm{sh}} + 3$, let $\mathcal{S}_b(l_1, l_2) := \{l_3 \in H_{=e_3} : \Omega_{\{l_1, l_2, l_3\}, b}^\circ \ne \emptyset\}$ be the branch-$b$ third-piece fan-out star. Then for **any two third pieces** $l_3, l'_3 \in \mathcal{S}_b(l_1, l_2)$ (even if $A_{l_3} \cap A_{l'_3} = \emptyset$!),
   $$c_{l_3} - c_{l'_3} = \tilde{c}_{l_3}^{(b)}(l_1, l_2) - \tilde{c}_{l'_3}^{(b)}(l_1, l_2) \in \varpi^{-e_{\mathrm{sh}}} R.$$
   Dually, if a single third piece $l_3 \in H_{=e_3}$ belongs to $\mathcal{S}_b(l_1, l_2) \cap \mathcal{S}_{b'}(l'_1, l'_2)$ for two leader pairs $\{l_1, l_2\}$ and $\{l'_1, l'_2\}$, their effective leader combinations are locked to each other:
   $$\overline{\eta_b(l_1, l_2)}\bigl(c_{l_1} + \zeta_b c_{l_2}\bigr) - \overline{\eta_{b'}(l'_1, l'_2)}\bigl(c_{l'_1} + \zeta_{b'} c_{l'_2}\bigr) \in \varpi^{-e_{\mathrm{sh}}} R.$$

6. **Exact Unit-Pivot 3-Cell Shift Identity, Downward 2–3 Forest Component Collapse (`S3085`, §6), and Horizontal Leader-Component Fusion (`S3086`, §7):**
   Why did Agent 18 (`S2642`) encounter a discrepancy $\Delta_T(x) \ne 0$ on deep-$e_3$ 3-cells when collapsing 2-cell components? Because `S2642` chose the subtracted shift $d_{\mathcal{K}_3}$ on each 2-cell component $\mathcal{K}_3 \subseteq H_{=e_3}$ to be an independent root $c_{\mathrm{root}(\mathcal{K}_3)}$!
   We resolve this by observing that on $\Omega_{T, b}^\circ$ ($T = \{l_1, l_2, l_3\}$, $e_1 = e_2 > e_3 \ge e_{\mathrm{sh}} + 3$), for **any** shift vector $d_l = c_l - \tilde{c}_l$, the 3-cell discrepancy is
   $$\Delta_{T, b}(x) = \sum_{j=1}^3 d_{l_j}\tau_{l_j}(x) = \Bigl(\overline{\eta_b}\bigl(d_{l_1} + \zeta_b d_{l_2}\bigr) + d_{l_3}\Bigr)\tau_{l_3}(x),$$
   whose coefficients $(1, \zeta_b, \eta_b) \in (\mu_4)^3$ are **all units in $R^\times$**!
   Consequently, if a 2-cell component $\mathcal{K}_3 \subseteq H_{=e_3}$ contains a piece $l_3 \in \mathcal{S}_b(l_1, l_2)$, setting the component shift on **all** $u \in \mathcal{K}_3$ to be
   $$d_u := -\overline{\eta_b(l_1, l_2)}\bigl(d_{l_1} + \zeta_b d_{l_2}\bigr) \qquad (\forall u \in \mathcal{K}_3)$$
   simultaneously gives:
   - $\tilde{c}_u = c_u - d_u = (c_u - c_{l_3}) + \tilde{c}_{l_3}^{(b)}(l_1, l_2) - \overline{\eta_b}(\tilde{c}_{l_1} + \zeta_b \tilde{c}_{l_2}) \in \varpi^{-e_{\mathrm{sh}}} R$ for **every** $u \in \mathcal{K}_3$ with **zero $\varpi$-adic valuation loss** across arbitrarily many shells (by the ultrametric $R$-module property of $\varpi^{-e_{\mathrm{sh}}} R$!);
   - $\Delta_{\{u, v\}}(x) = 0$ identically in $\mathbb{C}$ on **all** 2-cells of $\mathcal{K}_3$;
   - $\Delta_{\{l_1, l_2, u\}, b}(x) = 0$ **identically in $\mathbb{C}$** on **all** branch-$b$ 3-cells between $\{l_1, l_2\}$ and $\mathcal{K}_3$ with **zero auxiliary flats**!
   And if $l_1 \in \mathcal{K}_1$ and $l_2 \in \mathcal{K}_2$ lie in **distinct** 2-cell components $\mathcal{K}_1 \ne \mathcal{K}_2$ of $H_{=e_1}$, we can also pivot horizontally on $d_{\mathcal{K}_2} := -\overline{\zeta_b}(d_{\mathcal{K}_1} + \eta_b d_{\mathcal{K}_3})$ (`S3086`).

7. **Rank-1 Depth-$e_{\mathrm{sh}}$ Zero-Crosstalk Elimination of Residual High-Hull 3-Cells Upgrading `S2802` (`S3087`, §8), Four-Atom Partition of $\mathcal{E}_{e_{\mathrm{cut}}+2}$ (`S3088`, §9), Type $(2+2)$ and $(2+1+1)$ 4-Cell Pruning (`S3089`, §10), and Master Fixed-$k$ Reductions at $k = 5, 3, 7$ (`S3090`–`S3093`, §11):**
   On any non-tree (cycle-chord) pure 3-cell branch $\Omega_{T, b}^\circ$ ($e_3 \ge e_{\mathrm{sh}} + 3$), the discrepancy $\Delta_{T, b}(x) = \Delta_{T, b}\tau_{l_3}(x)$ is a **single rank-1 stabilizer term** with coefficient $\Delta_{T, b} \in \varpi^{-e_{\mathrm{sh}}} R$ (zero Smith-normal-form loss $s_{\mathbb{R}} = 0$!), so `S2802` eliminates every residual branch with $\dim F_*(T, b) > T_*$ using a single piece of depth $\le e_{\mathrm{sh}}$. On $\operatorname{Ov}_4$, we prove that component-linked Type $(2+2)$ 4-cells with $\delta \ge 2$ (`S2683(3b)`) have both pairs cancel simultaneously ($\Delta_T(x) = 0$) and Type $(2+1+1)$ 4-cells ($e_1 = e_2 > e_3 > e_4$) with $\delta_{13} = e_1 - e_3 \ge 3$ are globally empty on component-linked pairs (and otherwise lock $e_3 = e_{\mathrm{diff}}(l_1, l_2)$), yielding our master pruned slicing inequalities at $k = 5$ (`S3091`), $k = 3$ (`S3092`), and $k = 7$ (`S3093`).

---

## 1. Unified Shifted-Cutoff Shell-Stratified Layer Slicing and Carry-Degree Threshold Law (`S3080`) {#sec-1}

### 1.1 Synthesis of `S2643`, `S2669`–`S2671`, and `S2668`

Let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l s_l$ on $\mathbb{F}_2^n$ ($n \ge k \ge 2$), where $s_l = \tau_l \mathbf{1}_{A_l}$ ($\tau_l : A_l \to \mu_4 = \{\pm 1, \pm i\}$) and $c_l \in K = \mathbb{Q}(i) \setminus \{0\}$. Let $R = \mathbb{Z}_{(2)}[i]$ with uniformizer $\varpi = 1 + i$ ($\varpi^2 = 2i$, $v_\varpi(2) = 2$, $R/\varpi R \cong \mathbb{F}_2$). Fix a dimension cutoff $T_* \ge k$ and partition $[M] = L \sqcup H$ into low and high flats:
$$L := \{l \in [M] : \dim A_l \le T_*\}, \qquad H := \{l \in [M] : \dim A_l > T_*\}, \qquad U_{\le T_*} := \bigcup_{l \in L} A_l.$$
For each $l \in H$, let $e_l := -v_\varpi(c_l) \in \mathbb{Z}$ be its $\varpi$-adic depth, and for each $m \in \mathbb{Z}$ define the valuation shell and strata:
$$H_{=m} := \{l \in H : -v_\varpi(c_l) = m\}, \qquad H_{\ge m} := \{l \in H : -v_\varpi(c_l) \ge m\}, \qquad H_{\le m} := \{l \in H : -v_\varpi(c_l) \le m\}.$$

In Wave 2, two complementary reductions were proved on $H$:
- In `S2643` (Agent 18, Theorem 4.1), fixing any integer cutoff $e_{\mathrm{cut}} \ge 0$, leaving all pieces in $H_{\le e_{\mathrm{cut}}+2}$ untouched ($\tilde{c}_l = c_l \in \varpi^{-(e_{\mathrm{cut}}+2)} R$) and collapsing $H_{\ge e_{\mathrm{cut}}+3}$ via root subtraction on the extended leader-pair graph $\widehat{G}_{\ge e_{\mathrm{cut}}+3}$ eliminated all 2-cells and all 3-cells with $e_3 \le e_{\mathrm{cut}}$ across all gap regimes $\delta \ge 1$, leaving an exceptional locus inside $\operatorname{Ov}_3(H_{\ge e_{\mathrm{cut}}+1}) \setminus U_{\le T_*}$.
- In `S2664`, `S2665`, and `S2669` (Agent 19, Theorems 5.1, 6.1, 10.1), running top-shell valuation induction downward from $e = E_{\max}$ to $e = e_{\mathrm{cut}} + 3$ (at $e_{\mathrm{cut}} = 0$) left all pieces of depth $\le e_{\mathrm{cut}} + 2$ untouched and showed that **even points of arbitrary overlap multiplicity inside $H_{\le e_{\mathrm{cut}}+2}$ (or meeting $H_{\ge e_{\mathrm{cut}}+3}$ in at most $1$ piece) have zero error**, confining the exceptional locus to $\mathcal{E}_{e_{\mathrm{cut}}+2} \subseteq (\operatorname{Ov}_2(H_{\ge e_{\mathrm{cut}}+3}) \cap \operatorname{Ov}_3(H_{\ge e_{\mathrm{cut}}+1})) \setminus U_{\le T_*}$.

Combining `S2643`, `S2665`, `S2666`, `S2668`, `S2669`, and `S2682(2)` yields a unified shifted-cutoff shell-stratified slicing theorem valid for every $e_{\mathrm{cut}} \ge 0$:

### Theorem 1.1 (`S3080`: Unified Shifted-Cutoff Shell-Stratified Layer Slicing and Carry-Degree Threshold Law) {#thm-11}

*Let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l s_l$ on $\mathbb{F}_2^n$ ($n \ge k \ge 2$), fix any integer cutoff $e_{\mathrm{cut}} \ge 0$, set $N_{\mathrm{eff}} := \lfloor(e_{\mathrm{cut}}+2)/2\rfloor + 2$ (with $N_{\mathrm{eff}} = 2$ at $e_{\mathrm{cut}} = 0$ since $2\varpi^{-2} = -i \in R^\times$), and set*
$$T_*(e_{\mathrm{cut}}) := a_{N_{\mathrm{eff}}} - 1 + \Bigl\lceil \frac{k}{2}(e_{\mathrm{cut}} + 5) \Bigr\rceil = O_k(\log n).$$
*Assume all pieces in $H_{\ge e_{\mathrm{cut}}+1}$ are $\varpi^3$-normalized via `S2342(1)`. Then:*

1. **(Flat-Preserving Shifted-Cutoff Shell-Stratified Web Off $\mathcal{E}_{e_{\mathrm{cut}}+2}$):**
   *Running either the downward top-shell coefficient shift of `S2664`–`S2665` from $e = E_{\max}$ down to $e = e_{\mathrm{cut}} + 3$ or the component-wise root shift of `S2643(1)` and `S2666(1)` on $H_{\ge e_{\mathrm{cut}}+3}$ (while keeping $\tilde{c}_l := c_l$ unchanged for all $l \in H_{\le e_{\mathrm{cut}}+2}$) produces coefficients $\tilde{c}_l \in \varpi^{-(e_{\mathrm{cut}}+2)} R$ for all $l \in H$ on the **exact original high flats $\{A_l\}_{l \in H}$** ($\dim A_l > T_*(e_{\mathrm{cut}})$) such that*
   $$\widetilde{G}_H^{(e_{\mathrm{cut}}+2)}(x) := \sum_{l \in H} \tilde{c}_l s_l(x) = \mathbf{1}_{\Lambda_k}(x) \qquad \forall x \in \mathbb{F}_2^n \setminus \bigl(U_{\le T_*(e_{\mathrm{cut}})} \cup \mathcal{E}_{e_{\mathrm{cut}}+2}\bigr),$$
   *where the exceptional defect locus $\mathcal{E}_{e_{\mathrm{cut}}+2}$ satisfies*
   $$\mathcal{E}_{e_{\mathrm{cut}}+2} \subseteq \Bigl(\operatorname{Ov}_2(H_{\ge e_{\mathrm{cut}}+3}) \cap \operatorname{Ov}_3(H_{\ge e_{\mathrm{cut}}+1})\Bigr) \setminus U_{\le T_*(e_{\mathrm{cut}})}.$$

2. **(Complete Exclusion List of $\mathcal{E}_{e_{\mathrm{cut}}+2}$):**
   *Under the component-wise root shift on $\widehat{G}_{\ge e_{\mathrm{cut}}+3}$ (`S2643(1)`, `S2666(1)`), the exceptional locus $\mathcal{E}_{e_{\mathrm{cut}}+2}$ is completely disjoint from (and $\widetilde{G}_H^{(e_{\mathrm{cut}}+2)}(x) = \mathbf{1}_{\Lambda_k}(x)$ holds with zero error on):*
   - *(i) all cells of multiplicity $\le 2$ in $H_{\ge e_{\mathrm{cut}}+1}$ (`S2343`);*
   - *(ii) all $m$-cells $C_T^H \setminus U_{\le T_*}$ ($m \ge 3$) satisfying $|T \cap H_{\ge e_{\mathrm{cut}}+1}| \le 2$ or $|T \cap H_{\ge e_{\mathrm{cut}}+3}| \le 1$, which includes **all** 3-cells with $e_3 \le e_{\mathrm{cut}}$ across all gap regimes $\delta = e_1 - e_3 \ge 1$ (`S2643(2)`) and **all** overlaps of arbitrary multiplicity $m \ge 3$ supported inside $H_{\le e_{\mathrm{cut}}+2}$ (`S2669(1)`);*
   - *(iii) all equi-shell 3-cells $e_1 = e_2 = e_3$ (globally empty off $U_{\le T_*}$ by `S2400(1)` and `S2401(1)`);*
   - *(iv) all $\delta \ge 3$ 3-cells $C_{\{l_1, l_2, l_3\}}^{H_{\ge e_{\mathrm{cut}}+1}} \setminus U_{\le T_*}$ ($e_1 - e_3 \ge 3$) whose leader pair $\{l_1, l_2\}$ satisfies $c_{l_1} - c_{l_2} \in \varpi^{-e_{\mathrm{cut}}} R$ (in particular, whenever $l_1, l_2$ lie in the same connected component of $\widehat{G}_{\ge e_{\mathrm{cut}}+3}$, which forces $C_{\{l_1, l_2, l_3\}}^{H_{\ge e_{\mathrm{cut}}+1}} \setminus U_{\le T_*} = \emptyset$ by `S2644(1)` and `S2682(2)`).*

3. **(Unconditional Layer-Slicing Inequality and Carry-Degree Threshold Match at $k = 3, 5, 7$):**
   *For every cover $E_{\mathrm{strat}} \supseteq \mathcal{E}_{e_{\mathrm{cut}}+2}$, we have $\Lambda_k \subseteq \operatorname{cl}_k(U_{\le T_*(e_{\mathrm{cut}})} \cup E_{\mathrm{strat}})$ and*
   $$\binom{n}{k} \le |L| \cdot D_k\bigl(T_*(e_{\mathrm{cut}})\bigr) + h_{\mathcal{E}_{e_{\mathrm{cut}}+2}}(k).$$
   *Moreover, on any high cell $C_T^H \setminus U_{\le T_*}$ where the active pieces lie in $H_{\le e_{\mathrm{cut}}+2}$ (depth $\le e_{\mathrm{cut}} + 2$), the $\mathbb{F}_2$-polynomial carry representation $P_{T, e_{\mathrm{cut}}+2} : A_T \to \mathbb{F}_2$ of $\mathbf{1}_{\Lambda_k}(x) \bmod 2$ (`S2668(2)`) has algebraic degree*
   $$\deg_{\mathbb{F}_2}\bigl(P_{T, e_{\mathrm{cut}}+2}\bigr) \le (e_{\mathrm{cut}} + 2) + 2 = e_{\mathrm{cut}} + 4,$$
   *which satisfies $\deg_{\mathbb{F}_2}(P_{T, 2}) \le 4 < 5$ at $e_{\mathrm{cut}} = 0, k = 5$ (with $T_*(0) = a_2 + 12$) and $\deg_{\mathbb{F}_2}(P_{T, 4}) \le 6 < 7$ at $e_{\mathrm{cut}} = 2, k = 7$ (with $T_*(2) = a_4 + 24$ at $k = 7$ and $T_*(2) = a_4 + 17$ at $k = 5$).*

*Proof.*
(1)–(2) By `S2643(1)` and `S2666(1)` applied with shallow valuation threshold $e_{\mathrm{sh}} = e_{\mathrm{cut}}$, every piece $l \in H_{\le e_{\mathrm{cut}}+2}$ has $\tilde{c}_l = c_l \in \varpi^{-(e_{\mathrm{cut}}+2)} R$, and every piece $l \in H_{\ge e_{\mathrm{cut}}+3}$ lies in a connected component $\mathcal{K} \subseteq H_{=e}$ ($e \ge e_{\mathrm{cut}} + 3$) of $\widehat{G}_{\ge e_{\mathrm{cut}}+3}$ with $\tilde{c}_l = c_l - c_{l_*(\mathcal{K})} \in \varpi^{-e_{\mathrm{cut}}} R \subseteq \varpi^{-(e_{\mathrm{cut}}+2)} R$. At any point $x \in \mathbb{F}_2^n \setminus U_{\le T_*(e_{\mathrm{cut}})}$, the shift $\sum_{l \in H} (c_l - \tilde{c}_l) s_l(x) = \sum_{e \ge e_{\mathrm{cut}}+3} \sum_{\mathcal{K} \subseteq H_{=e}} c_{l_*(\mathcal{K})} \Psi_{\mathcal{K}}(x)$ depends only on active pieces in $H_{\ge e_{\mathrm{cut}}+3}$.
- If $|T_H(x) \cap H_{\ge e_{\mathrm{cut}}+3}| = 0$, the shift is $0$ trivially (even if $|T_H(x) \cap H_{\le e_{\mathrm{cut}}+2}| \ge 3$ is arbitrarily large).
- $|T_H(x) \cap H_{\ge e_{\mathrm{cut}}+3}| = 1$ is impossible off $U_{\le T_*}$ by `S2400(1)` (a single piece of depth $\ge e_{\mathrm{cut}} + 3$ would be the unique valuation leader of $T_H(x)$).
- If $|T_H(x) \cap H_{\ge e_{\mathrm{cut}}+1}| \le 2$, then by `S2643(1)`–`(2)` the shift is $0$ identically.
Thus any point $x \in \mathbb{F}_2^n \setminus U_{\le T_*}$ where $\widetilde{G}_H^{(e_{\mathrm{cut}}+2)}(x) \ne \mathbf{1}_{\Lambda_k}(x)$ must have $|T_H(x) \cap H_{\ge e_{\mathrm{cut}}+3}| \ge 2$ and $|T_H(x) \cap H_{\ge e_{\mathrm{cut}}+1}| \ge 3$, so $x \in (\operatorname{Ov}_2(H_{\ge e_{\mathrm{cut}}+3}) \cap \operatorname{Ov}_3(H_{\ge e_{\mathrm{cut}}+1})) \setminus U_{\le T_*}$. Exclusion (iii) holds by `S2401(1)`, and exclusion (iv) holds by `S2644(1)` and `S2682(2)`.

(3) Since all flats of $\widetilde{G}_H^{(e_{\mathrm{cut}}+2)}$ have dimension $\ge T_*(e_{\mathrm{cut}}) + 1$ and coefficients in $\varpi^{-(e_{\mathrm{cut}}+2)} R$, `S0052` (as in `S2643(3)` and `S2669(2)`) yields $\Lambda_k \subseteq \operatorname{cl}_k(U_{\le T_*(e_{\mathrm{cut}})} \cup E_{\mathrm{strat}})$ and the layer-slicing inequality. The carry-degree bound $\deg_{\mathbb{F}_2}(P_{T, e_{\mathrm{cut}}+2}) \le (e_{\mathrm{cut}}+2) + 2 = e_{\mathrm{cut}} + 4$ follows from the proof of `S2668(2)` applied at depth $e = e_{\mathrm{cut}} + 2$. $\blacksquare$

---

## 2. Universal Four-Branch Phase & Coefficient Locking Law on Deep 3-Cells (`S3081`) {#sec-2}

We now examine the pure 3-cells $T = \{l_1, l_2, l_3\} \in \binom{H_{\ge e_{\mathrm{sh}}+1}}{3}$ in $\mathcal{E}_{e_{\mathrm{sh}}+2} \setminus \operatorname{Ov}_4(H_{\ge e_{\mathrm{sh}}+1})$ (where $e_{\mathrm{sh}} = e_{\mathrm{cut}} \ge 0$).
By Theorem 1.1(2) (`S3080`), any such surviving 3-cell satisfies $e_1 = e_2 \ge e_{\mathrm{sh}} + 3$ and $e_3 \in [e_{\mathrm{sh}} + 1, e_1 - 1]$, with gap $\delta := e_1 - e_3 \ge 1$.
By `S2644(1)`, for each leader pair $\{l_1, l_2\} \in \binom{H_{=e_1}}{2}$, the third piece $l_3$ is restricted to at most three valuation shells:
$$e_3 \in \bigl\{e_1 - 1,\ e_1 - 2,\ e_{\mathrm{diff}}(l_1, l_2)\bigr\} \cap [e_{\mathrm{sh}} + 1, e_1 - 1], \qquad e_{\mathrm{diff}}(l_1, l_2) := -v_\varpi(c_{l_1} - c_{l_2}) \le e_1 - 3.$$

We now prove that whenever $e_3 \ge e_{\mathrm{sh}} + 3$ (and modulo $\varpi^{-(e_{\mathrm{sh}}+2)} R$ for all $e_3 \ge e_{\mathrm{sh}} + 1$), the 3-cell congruence on $\Omega_T^\circ := C_T^{H_{\ge e_{\mathrm{sh}}+1}} \setminus U_{\le T_*}$ locks **both** phases $\tau_{l_2}(x)$ and $\tau_{l_3}(x)$ to $\tau_{l_1}(x)$ and locks the coefficient $c_{l_3}$ modulo $\varpi^{-e_{\mathrm{sh}}} R$ to one of four linear combinations of $c_{l_1}, c_{l_2}$ across four canonical branches $b \in \{1, 2, 3, 4\}$.

### 2.1 Exact Algebra of the Four Branches $b \in \{1, 2, 3, 4\}$

Assume all pieces $l \in H_{\ge e_{\mathrm{sh}}+1}$ are canonically $\varpi^3$-normalized via `S2342(1)`:
$$c_l = \varpi^{-e_l}\bigl(1 + \varpi^3 r_l\bigr), \qquad r_l \in R, \qquad e_l = -v_\varpi(c_l) \ge e_{\mathrm{sh}} + 1.$$
Let $T = \{l_1, l_2, l_3\} \in \binom{H_{\ge e_{\mathrm{sh}}+1}}{3}$ have $e_1 = e_2 > e_3 \ge e_{\mathrm{sh}} + 1$ and $\Omega_T^\circ \ne \emptyset$. At every point $x \in \Omega_T^\circ$, the Ambient Congruence Law (`S2240(1)`) gives:
$$g_T^{\mathrm{deep}}(x) := c_{l_1}\tau_{l_1}(x) + c_{l_2}\tau_{l_2}(x) + c_{l_3}\tau_{l_3}(x) = t_{\mathrm{deep}}(x) \in \varpi^{-e_{\mathrm{sh}}} R. \tag{2.1}$$

Define the four branch roots $\zeta_1 := -1$, $\zeta_2 := +1$, $\zeta_3 := +i$, $\zeta_4 := -i$ in $\mu_4$, and for each $b \in \{1, 2, 3, 4\}$ define the branch-$b$ 3-cell locus:
$$\Omega_{T, b}^\circ := \bigl\{x \in \Omega_T^\circ : \tau_{l_2}(x) = \zeta_b \tau_{l_1}(x)\bigr\} = \Omega_T^\circ \cap Q_{12}(\zeta_b),$$
where by `S2401` and `S2641`:
- If $\delta = e_1 - e_3 \ge 3$: $\Omega_T^\circ = \Omega_{T, 1}^\circ \subseteq Q_{12}(-1)$ (**Branch 1**);
- If $\delta = e_1 - e_3 = 2$ (with $e_3 \ge e_{\mathrm{sh}} + 2$): $\Omega_T^\circ = \Omega_{T, 2}^\circ \subseteq Q_{12}(+1)$ (**Branch 2**);
- If $\delta = e_1 - e_3 = 1$: $\Omega_T^\circ = \Omega_{T, 3}^\circ \sqcup \Omega_{T, 4}^\circ \subseteq Q_{12}(+i) \sqcup Q_{12}(-i) = H_{12}^{\mathrm{odd}}$ (**Branches 3 and 4**).

On each branch $b \in \{1, 2, 3, 4\}$, at every point $x \in \Omega_{T, b}^\circ$, we have $\tau_{l_2}(x) = \zeta_b \tau_{l_1}(x)$, so the leader-pair sum collapses to a single state:
$$c_{l_1}\tau_{l_1}(x) + c_{l_2}\tau_{l_2}(x) = c_{12}^{(b)} \tau_{l_1}(x), \qquad c_{12}^{(b)} := c_{l_1} + \zeta_b c_{l_2},$$
and (2.1) becomes the **2-term deep congruence**:
$$c_{12}^{(b)} \tau_{l_1}(x) + c_{l_3}\tau_{l_3}(x) = t_{\mathrm{deep}}(x) \in \varpi^{-e_{\mathrm{sh}}} R \qquad \forall x \in \Omega_{T, b}^\circ! \tag{2.2}$$

Let us compute the exact valuation and $\varpi^3$-unit of $c_{12}^{(b)} = c_{l_1} + \zeta_b c_{l_2}$ in each of the four branches:
1. **Branch 1 ($b = 1$, $\zeta_1 = -1$, $\delta = e_1 - e_3 \ge 3$):**
   $$c_{12}^{(1)} = c_{l_1} - c_{l_2} = \varpi^{-(e_1 - 3)}(r_{l_1} - r_{l_2}).$$
   Since $v_\varpi(c_{l_3}\tau_{l_3}(x)) = -e_3 < -e_{\mathrm{sh}}$, (2.2) forces $v_\varpi(c_{l_1} - c_{l_2}) = -e_3$, i.e., $e_3 = e_{\mathrm{diff}}(l_1, l_2) := -v_\varpi(c_{l_1} - c_{l_2})$. Let $\omega_{12}^{(1)} \in \mu_4$ be the unique fourth root of unity (determined solely by $c_{l_1} - c_{l_2}$) such that $\varpi^{e_3}(c_{l_1} - c_{l_2}) \equiv \omega_{12}^{(1)} \pmod{\varpi^3 R}$.
2. **Branch 2 ($b = 2$, $\zeta_2 = +1$, $\delta = 2$, $e_1 = e_3 + 2$):**
   Since $2 = -i\varpi^2$, we have
   $$c_{12}^{(2)} = c_{l_1} + c_{l_2} = \varpi^{-(e_3+2)}\bigl(2 + \varpi^3(r_{l_1} + r_{l_2})\bigr) = \varpi^{-e_3}\bigl(-i + \varpi(r_{l_1} + r_{l_2})\bigr),$$
   which has exact valuation $-e_3$. Let $\omega_{12}^{(2)} \in \mu_4$ be the unique fourth root of unity such that $\varpi^{e_3}(c_{l_1} + c_{l_2}) = -i + \varpi(r_{l_1} + r_{l_2}) \equiv \omega_{12}^{(2)} \pmod{\varpi^3 R}$. Notice that when $r_{l_1} \equiv r_{l_2} \pmod{\varpi^2 R}$ (in particular, whenever $c_{l_1} - c_{l_2} \in \varpi^{-(e_1-5)} R$), $\varpi(r_{l_1} + r_{l_2}) \in \varpi^3 R$, so $\omega_{12}^{(2)} = -i$.
3. **Branch 3 ($b = 3$, $\zeta_3 = +i$, $\delta = 1$, $e_1 = e_3 + 1$):**
   Since $1 + i = \varpi$, we have
   $$c_{12}^{(3)} = c_{l_1} + i c_{l_2} = \varpi^{-(e_3+1)}\bigl(\varpi + \varpi^3(r_{l_1} + i r_{l_2})\bigr) = \varpi^{-e_3}\bigl(1 + \varpi^2(r_{l_1} + i r_{l_2})\bigr),$$
   which has exact valuation $-e_3$. Since $1 + \varpi^2(r_{l_1} + i r_{l_2}) \equiv 1 + \varpi^2(r_{l_1} + r_{l_2}) \pmod{\varpi^3 R}$ and $-1 \equiv 1 + \varpi^2 \pmod{\varpi^3 R}$, we have $\varpi^{e_3}(c_{l_1} + i c_{l_2}) \equiv \omega_{12}^{(3)} := (-1)^{\epsilon_{12}} \pmod{\varpi^3 R}$, where $\epsilon_{12} \in \{0, 1\}$ is the residue of $(r_{l_1} + r_{l_2}) \bmod \varpi R \cong \mathbb{F}_2$ (so $\omega_{12}^{(3)} = +1$ whenever $r_{l_1} \equiv r_{l_2} \pmod{\varpi R}$).
4. **Branch 4 ($b = 4$, $\zeta_4 = -i$, $\delta = 1$, $e_1 = e_3 + 1$):**
   Since $1 - i = -i\varpi$, we have
   $$c_{12}^{(4)} = c_{l_1} - i c_{l_2} = \varpi^{-(e_3+1)}\bigl(-i\varpi + \varpi^3(r_{l_1} - i r_{l_2})\bigr) = -i\varpi^{-e_3}\bigl(1 + i\varpi^2(r_{l_1} - i r_{l_2})\bigr),$$
   which has exact valuation $-e_3$ and satisfies $\varpi^{e_3}(c_{l_1} - i c_{l_2}) \equiv \omega_{12}^{(4)} := -i(-1)^{\epsilon_{12}} = -i\omega_{12}^{(3)} \pmod{\varpi^3 R}$ (so $\omega_{12}^{(4)} = -i$ whenever $r_{l_1} \equiv r_{l_2} \pmod{\varpi R}$).

Now suppose $e_3 \ge e_{\mathrm{sh}} + 3$. Multiplying (2.2) by $\varpi^{e_3} \overline{\tau_{l_1}(x)}$ and reducing modulo $\varpi^3 R$ (since $\varpi^{e_3} t_{\mathrm{deep}}(x) \in \varpi^{e_3 - e_{\mathrm{sh}}} R \subseteq \varpi^3 R$ and $\varpi^{e_3} c_{l_3} = 1 + \varpi^3 r_{l_3} \equiv 1 \pmod{\varpi^3 R}$) yields:
$$\omega_{12}^{(b)} + \frac{\tau_{l_3}(x)}{\tau_{l_1}(x)} \equiv 0 \pmod{\varpi^3 R} \qquad \forall x \in \Omega_{T, b}^\circ!$$
Because $\mu_4 \to (R/\varpi^3 R)^\times$ is a bijection (`S2342(1)`), this forces the exact identity in $\mu_4$:
$$\tau_{l_3}(x) = \eta_b(l_1, l_2) \tau_{l_1}(x) \qquad \forall x \in \Omega_{T, b}^\circ, \qquad \text{where} \qquad \eta_b(l_1, l_2) := -\omega_{12}^{(b)} \in \mu_4! \tag{2.3}$$
And substituting $\tau_{l_1}(x) = \overline{\eta_b(l_1, l_2)} \tau_{l_3}(x)$ back into (2.2) gives, at every $x \in \Omega_{T, b}^\circ$:
$$t_{\mathrm{deep}}(x) = \Bigl(\overline{\eta_b(l_1, l_2)}\bigl(c_{l_1} + \zeta_b c_{l_2}\bigr) + c_{l_3}\Bigr)\tau_{l_3}(x) \in \varpi^{-e_{\mathrm{sh}}} R! \tag{2.4}$$
Since $\tau_{l_3}(x) \in \mu_4 \subset R^\times$ is a unit, (2.4) forces the exact coefficient lock:
$$\tilde{c}_{l_3}^{(b)}(l_1, l_2) := c_{l_3} + \overline{\eta_b(l_1, l_2)}\bigl(c_{l_1} + \zeta_b c_{l_2}\bigr) \in \varpi^{-e_{\mathrm{sh}}} R! \tag{2.5}$$

Let us record this foundational theorem as **Theorem 2.1 (`S3081`)**.

### Theorem 2.1 (`S3081`: Universal Four-Branch Phase & Coefficient Locking Law on Deep 3-Cells) {#thm-21}

*In the $\varpi^3$-normalized setting of §2.1, fix an integer $e_{\mathrm{sh}} \ge 0$, let $T = \{l_1, l_2, l_3\} \in \binom{H_{\ge e_{\mathrm{sh}}+1}}{3}$ be a realized deep 3-cell with $e_1 = e_2 > e_3 \ge e_{\mathrm{sh}} + 3$, and for $b \in \{1, 2, 3, 4\}$ let $\zeta_1 = -1, \zeta_2 = +1, \zeta_3 = +i, \zeta_4 = -i$ and $\Omega_{T, b}^\circ = \Omega_T^\circ \cap Q_{12}(\zeta_b)$. Then for each branch $b \in \{1, 2, 3, 4\}$ with $\Omega_{T, b}^\circ \ne \emptyset$:*

1. **(Simultaneous Leader- Determined Phase Locking of $\tau_{l_2}$ and $\tau_{l_3}$ to $\tau_{l_1}$):**
   *There exists a unique fourth root of unity $\eta_b = \eta_b(l_1, l_2) = -\omega_{12}^{(b)} \in \mu_4$ depending **only on the ordered leader pair $(l_1, l_2)$ and the branch $b$** (independent of $x$ and of $l_3$) such that at **every** point $x \in \Omega_{T, b}^\circ$:*
   $$\tau_{l_2}(x) = \zeta_b \tau_{l_1}(x), \qquad \tau_{l_3}(x) = \eta_b(l_1, l_2) \tau_{l_1}(x), \qquad \tau_{l_1}(x) = \overline{\eta_b}\tau_{l_3}(x), \qquad \tau_{l_2}(x) = \zeta_b\overline{\eta_b}\tau_{l_3}(x).$$
   *Specifically, writing $\epsilon_{12} := (r_{l_1} + r_{l_2}) \bmod \varpi R \in \{0, 1\}$:*
   - *For $b = 1$ ($\delta \ge 3$, $e_3 = -v_\varpi(c_{l_1} - c_{l_2})$): $\zeta_1 = -1$ and $\eta_1 = -\omega_{12}^{(1)} \in \mu_4$;*
   - *For $b = 2$ ($\delta = 2$, $e_3 = e_1 - 2$): $\zeta_2 = +1$ and $\eta_2 = -\omega_{12}^{(2)} \in \mu_4$ (with $\eta_2 = +i$ whenever $r_{l_1} \equiv r_{l_2} \pmod{\varpi^2 R}$);*
   - *For $b = 3$ ($\delta = 1$, $e_3 = e_1 - 1$): $\zeta_3 = +i$ and $\eta_3 = -(-1)^{\epsilon_{12}} \in \{-1, +1\}$ (with $\eta_3 = -1$ whenever $r_{l_1} \equiv r_{l_2} \pmod{\varpi R}$);*
   - *For $b = 4$ ($\delta = 1$, $e_3 = e_1 - 1$): $\zeta_4 = -i$ and $\eta_4 = i(-1)^{\epsilon_{12}} = -i\eta_3 \in \{+i, -i\}$ (with $\eta_4 = +i$ whenever $r_{l_1} \equiv r_{l_2} \pmod{\varpi R}$).*

2. **(Exact Four-Branch Coefficient Locking Law Modulo $\varpi^{-e_{\mathrm{sh}}} R$):**
   *The third-piece coefficient $c_{l_3}$ is locked modulo $\varpi^{-e_{\mathrm{sh}}} R$ to the leader-pair coefficients $(c_{l_1}, c_{l_2})$ by the unit-coefficient linear relation*
   $$\bigl(c_{l_1} + \zeta_b c_{l_2}\bigr) + \eta_b(l_1, l_2) c_{l_3} \in \varpi^{-e_{\mathrm{sh}}} R \quad \Longleftrightarrow \quad \tilde{c}_{l_3}^{(b)}(l_1, l_2) := c_{l_3} + \overline{\eta_b(l_1, l_2)}\bigl(c_{l_1} + \zeta_b c_{l_2}\bigr) \in \varpi^{-e_{\mathrm{sh}}} R.$$
   *In particular, when $r_{l_1} \equiv r_{l_2} \pmod{\varpi^2 R}$ (which holds whenever $c_{l_1} - c_{l_2} \in \varpi^{-(e_1-5)} R$), $c_{l_3}$ belongs to the four-element affine coset family:*
   $$c_{l_3} \in \Bigl\{-\overline{\eta_1}(c_{l_1} - c_{l_2}),\quad i(c_{l_1} + c_{l_2}),\quad c_{l_1} + i c_{l_2},\quad i(c_{l_1} - i c_{l_2})\Bigr\} + \varpi^{-e_{\mathrm{sh}}} R.$$

3. **(Single-State Shallow Collapse of the 3-Cell Sum on $\Omega_{T, b}^\circ$):**
   *At every point $x \in \Omega_{T, b}^\circ$, replacing $c_{l_3}$ by the shallow coefficient $\tilde{c}_{l_3}^{(b)}(l_1, l_2) \in \varpi^{-e_{\mathrm{sh}}} R$ collapses the entire 3-cell sum to the single shallow term*
   $$c_{l_1}\tau_{l_1}(x) + c_{l_2}\tau_{l_2}(x) + c_{l_3}\tau_{l_3}(x) = \tilde{c}_{l_3}^{(b)}(l_1, l_2) \tau_{l_3}(x) \in \varpi^{-e_{\mathrm{sh}}} R.$$

*Proof.* Established in equations (2.1)–(2.5) above. $\blacksquare$

---

## 3. Cross-Branch Remainder Locking and Single-Atom Confinement of $\delta = 1$ 3-Cells (`S3082`) {#sec-3}

Theorem 2.1 (`S3081`) reveals a remarkable relation between Branch 3 ($Q_{12}(+i)$) and Branch 4 ($Q_{12}(-i)$) at gap $\delta = 1$ ($e_3 = e_1 - 1 \ge e_{\mathrm{sh}} + 3$): for any leader pair $(l_1, l_2)$, the Branch-3 and Branch-4 phase-lock roots satisfy
$$\eta_3(l_1, l_2) = -(-1)^{\epsilon_{12}}, \qquad \eta_4(l_1, l_2) = i(-1)^{\epsilon_{12}} = -i\eta_3(l_1, l_2), \qquad \overline{\eta_4(l_1, l_2)} = i\overline{\eta_3(l_1, l_2)}!$$
Let us see what happens if a leader pair $\{l_1, l_2\} \subseteq H_{=e_1}$ has a Branch-3 third piece $l_3 \in H_{=e_1-1}$ ($\Omega_{\{l_1, l_2, l_3\}, 3}^\circ \ne \emptyset$) and a Branch-4 third piece $l'_3 \in H_{=e_1-1}$ ($\Omega_{\{l_1, l_2, l'_3\}, 4}^\circ \ne \emptyset$) — including the special case $l_3 = l'_3$ where a single $\delta = 1$ 3-cell $T = \{l_1, l_2, l_3\}$ meets **both** $Q_{12}(+i)$ and $Q_{12}(-i)$!

### Theorem 3.1 (`S3082`: Cross-Branch Remainder Locking and Single-Atom Confinement of $\delta = 1$ 3-Cells) {#thm-31}

*In the setting of Theorem 2.1 (`S3081`), let $\{l_1, l_2\} \in \binom{H_{=e_1}}{2}$ with $e_3 := e_1 - 1 \ge e_{\mathrm{sh}} + 3$ ($\delta = 1$).*

1. **(Cross-Branch Difference Formula Between $Q_{12}(+i)$ and $Q_{12}(-i)$ Third Pieces):**
   *For any $l_3, l'_3 \in H_{=e_1-1}$ with $\Omega_{\{l_1, l_2, l_3\}, 3}^\circ \ne \emptyset$ and $\Omega_{\{l_1, l_2, l'_3\}, 4}^\circ \ne \emptyset$, the difference $c_{l_3} - c_{l'_3}$ satisfies*
   $$c_{l_3} - c_{l'_3} = \tilde{c}_{l_3}^{(3)}(l_1, l_2) - \tilde{c}_{l'_3}^{(4)}(l_1, l_2) - \overline{\eta_3}(1 - i)(c_{l_1} - c_{l_2}) \equiv i\overline{\eta_3}\varpi(c_{l_1} - c_{l_2}) \pmod{\varpi^{-e_{\mathrm{sh}}} R}.$$

2. **(Simultaneous Three-Piece Remainder Lock When a $\delta = 1$ 3-Cell Meets Both $Q_{12}(+i)$ and $Q_{12}(-i)$):**
   *If a single $\delta = 1$ 3-cell $T = \{l_1, l_2, l_3\}$ has both $\Omega_{T, 3}^\circ \ne \emptyset$ and $\Omega_{T, 4}^\circ \ne \emptyset$ (or more generally if $l_3, l'_3$ in Part 1 satisfy $c_{l_3} - c_{l'_3} \in \varpi^{-e_{\mathrm{sh}}} R$), then setting $l_3 = l'_3$ in Part 1 forces:*
   $$\varpi(c_{l_1} - c_{l_2}) \in \varpi^{-e_{\mathrm{sh}}} R \quad \Longleftrightarrow \quad c_{l_1} - c_{l_2} \in \varpi^{-(e_{\mathrm{sh}} + 1)} R,$$
   *and moreover $\epsilon_{12} = 0$ ($\eta_3 = -1, \eta_4 = +i$) and*
   $$c_{l_3} - \varpi c_{l_1} \in \varpi^{-(e_{\mathrm{sh}} + 1)} R \quad \Longleftrightarrow \quad r_{l_1} \equiv r_{l_2} \equiv r_{l_3} \pmod{\varpi^{e_3 - e_{\mathrm{sh}} - 1} R}!$$

3. **(Single-Atom Confinement When $c_{l_1} - c_{l_2} \notin \varpi^{-(e_{\mathrm{sh}}+1)} R$):**
   *Conversely, whenever $e_{\mathrm{diff}}(l_1, l_2) = -v_\varpi(c_{l_1} - c_{l_2}) \ge e_{\mathrm{sh}} + 2$, **no** $\delta = 1$ 3-cell $T = \{l_1, l_2, l_3\}$ ($e_3 = e_1 - 1 \ge e_{\mathrm{sh}} + 3$) can meet both $Q_{12}(+i)$ and $Q_{12}(-i)$: for every $l_3 \in H_{=e_1-1}$ with $\Omega_T^\circ \ne \emptyset$, $\Omega_T^\circ$ is confined to a **single phase atom** $Q_{12}(+i)$ OR $Q_{12}(-i)$, and the other three phase atoms of $A_{123}$ are contained in $U_{\le T_*} \cup \operatorname{Ov}_4(H_{\ge e_{\mathrm{sh}}+1})$.*

*Proof.*
(1) By Theorem 2.1(2) (`S3081`), $c_{l_3} = \tilde{c}_{l_3}^{(3)}(l_1, l_2) - \overline{\eta_3}(c_{l_1} + i c_{l_2})$ and $c_{l'_3} = \tilde{c}_{l'_3}^{(4)}(l_1, l_2) - \overline{\eta_4}(c_{l_1} - i c_{l_2})$. Since $\overline{\eta_4} = i\overline{\eta_3}$ and $(c_{l_1} + i c_{l_2}) - i(c_{l_1} - i c_{l_2}) = (1 - i)(c_{l_1} - c_{l_2}) = -i\varpi(c_{l_1} - c_{l_2})$, subtracting the two identities gives the formula.
(2) When $c_{l_3} - c_{l'_3} \in \varpi^{-e_{\mathrm{sh}}} R$ (in particular when $l_3 = l'_3$), since $\tilde{c}_{l_3}^{(3)}, \tilde{c}_{l'_3}^{(4)} \in \varpi^{-e_{\mathrm{sh}}} R$ and $i\overline{\eta_3} \in \mu_4 \subset R^\times$, Part 1 gives $\varpi(c_{l_1} - c_{l_2}) \in \varpi^{-e_{\mathrm{sh}}} R$, so $c_{l_1} - c_{l_2} \in \varpi^{-(e_{\mathrm{sh}}+1)} R$. Since $e_1 = e_3 + 1 \ge e_{\mathrm{sh}} + 4$, $c_{l_1} - c_{l_2} = \varpi^{-(e_1-3)}(r_{l_1} - r_{l_2}) \in \varpi^{-(e_{\mathrm{sh}}+1)} R$ implies $r_{l_1} - r_{l_2} \in \varpi^{e_3 - e_{\mathrm{sh}} - 2} R \subseteq \varpi R$, so $\epsilon_{12} = 0$ and $\eta_3 = -1$. Substituting $c_{l_2} \equiv c_{l_1} \pmod{\varpi^{-(e_{\mathrm{sh}}+1)} R}$ into $c_{l_3} \equiv c_{l_1} + i c_{l_2} \pmod{\varpi^{-e_{\mathrm{sh}}} R}$ gives $c_{l_3} \equiv (1 + i)c_{l_1} = \varpi c_{l_1} \pmod{\varpi^{-(e_{\mathrm{sh}}+1)} R}$, which is $\varpi^{-(e_3-3)}(r_{l_3} - r_{l_1}) \in \varpi^{-(e_{\mathrm{sh}}+1)} R$, i.e. $r_{l_3} \equiv r_{l_1} \pmod{\varpi^{e_3 - e_{\mathrm{sh}} - 2} R}$ (and $\pmod{\varpi^{e_3 - e_{\mathrm{sh}} - 1} R}$ since $(1+i)c_{l_1} + i(c_{l_2}-c_{l_1}) \equiv \varpi c_{l_1} \pmod{\varpi^{-e_{\mathrm{sh}}} R}$).
(3) Immediate contrapositive of (2). $\blacksquare$

---

## 4. Universal Mixed-Layer Extinction for All Pure 3-Cells With $e_3 \ge 3$ Without Leader Co-Locking (`S3083`) {#sec-4}

In `S2402(3)`, Agent 06 proved that a mixed-layer full-web 3-cell $C_T^H \setminus U_{\le T_*}$ whose leaders satisfy the exact co-locking identity $c_{l_2} = -\bar{\zeta}_{12} c_{l_1}$ must have $e_3 \le 2$.
Using Theorem 2.1 (`S3081`), we now prove that **for $e_3 \ge 3$, the co-locking hypothesis $c_{l_2} = -\bar{\zeta}_{12} c_{l_1}$ is completely unnecessary**: on **every** branch $\Omega_{T, b}^\circ$ of **every** full-web 3-cell $C_T^H \setminus U_{\le T_*}$ with $e_1 = e_2 > e_3 \ge 3$, the target indicator $\mathbf{1}_{\Lambda_k}(x)$ is **constant**!

### Theorem 4.1 (`S3083`: Universal Mixed-Layer Extinction and Phase Constancy on Pure 3-Cells With $e_3 \ge 3$) {#thm-41}

*Let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l s_l$ on $\mathbb{F}_2^n$, assume $H = \{l \in [M] : \dim A_l > T_*\}$ is $\varpi^3$-normalized, and let $T = \{l_1, l_2, l_3\} \in \binom{H}{3}$ be any full-web 3-cell with $e_1 = e_2 > e_3 \ge 3$. For each branch $b \in \{1, 2, 3, 4\}$, let $\Omega_{T, b}^H := (C_T^H \setminus U_{\le T_*}) \cap Q_{12}(\zeta_b)$. Then:*

1. **(Identical Single-State Formula on $\Omega_{T, b}^H$):**
   *At **every** point $x \in \Omega_{T, b}^H$ (both inside $\Lambda_k$ and outside $\Lambda_k$), $\varpi^{e_3}\mathbf{1}_{\Lambda_k}(x) \in \varpi^{e_3} R \subseteq \varpi^3 R$, so Theorem 2.1 (`S3081` at $e_{\mathrm{sh}} = 0$) locks $\tau_{l_2}(x) = \zeta_b\tau_{l_1}(x)$ and $\tau_{l_3}(x) = \eta_b(l_1, l_2)\tau_{l_1}(x)$, and the exact full-web sum at $x$ is:*
   $$\mathbf{1}_{\Lambda_k}(x) = \sum_{j=1}^3 c_{l_j}\tau_{l_j}(x) = \bigl(c_{l_1} + \zeta_b c_{l_2} + \eta_b(l_1, l_2) c_{l_3}\bigr)\tau_{l_1}(x) = \tilde{c}_{l_3}^{(b)}(l_1, l_2)\tau_{l_3}(x).$$

2. **(Universal Mixed-Layer Extinction on $\Omega_{T, b}^H$ Without Leader Co-Locking):**
   *Taking absolute values gives $\mathbf{1}_{\Lambda_k}(x) = |\tilde{c}_{l_3}^{(b)}(l_1, l_2)|$ for all $x \in \Omega_{T, b}^H$. Since $|\tilde{c}_{l_3}^{(b)}(l_1, l_2)|$ is independent of $x$, **no branch $\Omega_{T, b}^H$ with $e_3 \ge 3$ can ever meet both $\Lambda_k$ and $\mathbb{F}_2^n \setminus \Lambda_k$**:*
   - **Outside-Layer Case ($\tilde{c}_{l_3}^{(b)}(l_1, l_2) = 0$):** $\Omega_{T, b}^H \cap \Lambda_k = \emptyset$ (*the branch contributes zero in-layer points*), and $c_{l_3} = -\overline{\eta_b}(c_{l_1} + \zeta_b c_{l_2})$ holds **exactly in $K = \mathbb{Q}(i)$**!
   - **Pure In-Layer Case ($\tilde{c}_{l_3}^{(b)}(l_1, l_2) \in \mu_4$):** $\Omega_{T, b}^H \subseteq \Lambda_k$ (*100% of $\Omega_{T, b}^H$ lies inside $\Lambda_k$*), all three phases $\tau_{l_1}(x), \tau_{l_2}(x), \tau_{l_3}(x)$ are **constant** on $\Omega_{T, b}^H$, and by the Universal RREF Pivot Bound (`S2420(1)`) on $F_*(T, b) := \operatorname{aff}_{\mathbb{F}_2}(\Omega_{T, b}^H)$:
     $$\bigl|\Omega_{T, b}^H\bigr| \le \bigl|F_*(T, b) \cap \Lambda_k\bigr| \le D_k\bigl(\dim F_*(T, b)\bigr).$$

*Proof.*
(1) At any $x \in C_T^H \setminus U_{\le T_*}$, no piece in $L$ and no piece in $H \setminus T$ is active, so $\sum_{j=1}^3 c_{l_j}\tau_{l_j}(x) = \mathbf{1}_{\Lambda_k}(x) \in \{0, 1\} \subset R$ ($e_{\mathrm{sh}} = 0$). Since $e_3 \ge 3 = e_{\mathrm{sh}} + 3$, Theorem 2.1 (`S3081`) applies at $e_{\mathrm{sh}} = 0$ and gives $\tau_{l_2}(x) = \zeta_b\tau_{l_1}(x)$, $\tau_{l_3}(x) = \eta_b\tau_{l_1}(x)$, and $\mathbf{1}_{\Lambda_k}(x) = \tilde{c}_{l_3}^{(b)}(l_1, l_2)\tau_{l_3}(x)$.
(2) Since $|\tau_{l_3}(x)| = 1$ and $\mathbf{1}_{\Lambda_k}(x) \in \{0, 1\}$, we have $\mathbf{1}_{\Lambda_k}(x) = |\tilde{c}_{l_3}^{(b)}(l_1, l_2)|$ for all $x \in \Omega_{T, b}^H$. If $\tilde{c}_{l_3}^{(b)}(l_1, l_2) = 0$, then $\mathbf{1}_{\Lambda_k}(x) = 0$ for all $x \in \Omega_{T, b}^H$, so $\Omega_{T, b}^H \cap \Lambda_k = \emptyset$. If $|\tilde{c}_{l_3}^{(b)}(l_1, l_2)| = 1$, then $\mathbf{1}_{\Lambda_k}(x) = 1$ for all $x \in \Omega_{T, b}^H$, so $\Omega_{T, b}^H \subseteq \Lambda_k$ and $\tau_{l_3}(x) = \tilde{c}_{l_3}^{(b)}(l_1, l_2)^{-1} \in \mu_4$ is constant on $\Omega_{T, b}^H$. $\blacksquare$

---

## 5. Branch-Star Third-Piece Mutual Coefficient Collapse (`S3084`) {#sec-5}

We now exploit the fact that $\eta_b(l_1, l_2) \in \mu_4$ and $\zeta_b \in \mu_4$ in Theorem 2.1 (`S3081`) depend **only on the leader pair $(l_1, l_2)$ and the branch $b \in \{1, 2, 3, 4\}$**, and **not** on the third piece $l_3$.

For any equal-valuation leader pair $\{l_1, l_2\} \in \binom{H_{=e_1}}{2}$ ($e_1 \ge e_{\mathrm{sh}} + 4$) and each branch $b \in \{1, 2, 3, 4\}$, define the **branch-$b$ third-piece fan-out star**:
$$\mathcal{S}_b(l_1, l_2) := \Bigl\{l_3 \in H_{\ge e_{\mathrm{sh}}+3} \setminus \{l_1, l_2\} : \Omega_{\{l_1, l_2, l_3\}, b}^\circ \ne \emptyset\Bigr\}.$$
By `S2644(1)` and Theorem 2.1 (`S3081`), every $l_3 \in \mathcal{S}_b(l_1, l_2)$ lies in the single valuation shell $H_{=e_3(b)}$, where $e_3(1) = e_{\mathrm{diff}}(l_1, l_2)$, $e_3(2) = e_1 - 2$, and $e_3(3) = e_3(4) = e_1 - 1$.

### Theorem 5.1 (`S3084`: Branch-Star Third-Piece Mutual Coefficient Collapse and Leader-Pair Dual Locking) {#thm-51}

*In the setting of Theorem 2.1 (`S3081`), let $\{l_1, l_2\} \in \binom{H_{=e_1}}{2}$ and $b \in \{1, 2, 3, 4\}$ with $e_3(b) \ge e_{\mathrm{sh}} + 3$. Then:*

1. **(Mutual Coefficient Collapse Across Every Branch-$b$ Fan-Out Star $\mathcal{S}_b(l_1, l_2)$):**
   *For **every pair of third pieces** $l_3, l'_3 \in \mathcal{S}_b(l_1, l_2)$ (even if $C_{\{l_3, l'_3\}}^{\mathrm{deep}} \setminus U_{\le T_*} = \emptyset$ or $A_{l_3} \cap A_{l'_3} = \emptyset$), their coefficients are locked modulo $\varpi^{-e_{\mathrm{sh}}} R$:*
   $$c_{l_3} - c_{l'_3} = \tilde{c}_{l_3}^{(b)}(l_1, l_2) - \tilde{c}_{l'_3}^{(b)}(l_1, l_2) \in \varpi^{-e_{\mathrm{sh}}} R!$$
   *Consequently, adding all cliques $\binom{\mathcal{S}_b(l_1, l_2)}{2}$ as edges to the pure 2-cell graph $G_2$ on $H_{=e_3(b)}$ preserves the exact component-collapse property $c_u - c_v \in \varpi^{-e_{\mathrm{sh}}} R$ of `S2342(3)` across every augmented connected component!*

2. **(Dual Leader-Pair Locking Across Shared Third Pieces):**
   *If a third piece $l_3 \in H_{=e_3}$ ($e_3 \ge e_{\mathrm{sh}} + 3$) belongs to $\mathcal{S}_b(l_1, l_2) \cap \mathcal{S}_{b'}(l'_1, l'_2)$ for two leader pairs $\{l_1, l_2\} \subseteq H_{=e_1}$ and $\{l'_1, l'_2\} \subseteq H_{=e'_1}$ (or more generally if $l_3 \in \mathcal{S}_b(l_1, l_2)$ and $l'_3 \in \mathcal{S}_{b'}(l'_1, l'_2)$ lie in the same connected component of the augmented graph on $H_{=e_3}$ so $c_{l_3} - c_{l'_3} \in \varpi^{-e_{\mathrm{sh}}} R$), then the two leader pairs satisfy the mutual locking congruence:*
   $$\overline{\eta_b(l_1, l_2)}\bigl(c_{l_1} + \zeta_b c_{l_2}\bigr) - \overline{\eta_{b'}(l'_1, l'_2)}\bigl(c_{l'_1} + \zeta_{b'} c_{l'_2}\bigr) = \tilde{c}_{l_3}^{(b)}(l_1, l_2) - \tilde{c}_{l'_3}^{(b')}(l'_1, l'_2) - (c_{l_3} - c_{l'_3}) \in \varpi^{-e_{\mathrm{sh}}} R.$$

*Proof.*
(1) For any $l_3, l'_3 \in \mathcal{S}_b(l_1, l_2)$, Theorem 2.1(2) (`S3081`) gives $c_{l_3} + \overline{\eta_b(l_1, l_2)}(c_{l_1} + \zeta_b c_{l_2}) = \tilde{c}_{l_3}^{(b)}(l_1, l_2) \in \varpi^{-e_{\mathrm{sh}}} R$ and $c_{l'_3} + \overline{\eta_b(l_1, l_2)}(c_{l_1} + \zeta_b c_{l_2}) = \tilde{c}_{l'_3}^{(b)}(l_1, l_2) \in \varpi^{-e_{\mathrm{sh}}} R$. Subtracting the two equations cancels $\overline{\eta_b(l_1, l_2)}(c_{l_1} + \zeta_b c_{l_2})$ identically, giving $c_{l_3} - c_{l'_3} \in \varpi^{-e_{\mathrm{sh}}} R$.
(2) Subtract $\overline{\eta_{b'}}(c_{l'_1} + \zeta_{b'} c_{l'_2}) = \tilde{c}_{l'_3}^{(b')}(l'_1, l'_2) - c_{l'_3}$ from $\overline{\eta_b}(c_{l_1} + \zeta_b c_{l_2}) = \tilde{c}_{l_3}^{(b)}(l_1, l_2) - c_{l_3}$. $\blacksquare$

---

## 6. Exact Unit-Pivot 3-Cell Shift Identity and Downward 2–3 Forest Component Collapse (`S3085`) {#sec-6}

We now resolve the central question of Task 2 and Task 3: **how do we extend component collapse from 2-cells (`S2343`) to deep 3-cells on the exact original high flats $\{A_l\}_{l \in H}$ with zero auxiliary flats?**

### 6.1 The Unit-Pivot Shift Equation $d_{l_1} + \zeta_b d_{l_2} + \eta_b d_{l_3} = 0$

Let $(\tilde{c}_l)_{l \in H}$ be any candidate shallow coefficient vector on the original high flats $\{A_l\}_{l \in H}$, and write
$$d_l := c_l - \tilde{c}_l \qquad (l \in H)$$
for the subtracted shift of piece $l$.
Let $T = \{l_1, l_2, l_3\} \in \binom{H_{\ge e_{\mathrm{sh}}+1}}{3}$ be a realized deep 3-cell with $e_1 = e_2 > e_3 \ge e_{\mathrm{sh}} + 3$ and $\Omega_{T, b}^\circ \ne \emptyset$ ($b \in \{1, 2, 3, 4\}$).
At any point $x \in \Omega_{T, b}^\circ$, Theorem 2.1(1) (`S3081`) gives $\tau_{l_1}(x) = \overline{\eta_b}\tau_{l_3}(x)$ and $\tau_{l_2}(x) = \zeta_b\overline{\eta_b}\tau_{l_3}(x)$. Therefore, the pointwise discrepancy $\Delta_T(x) := \sum_{j=1}^3 c_{l_j}\tau_{l_j}(x) - \sum_{j=1}^3 \tilde{c}_{l_j}\tau_{l_j}(x) = \sum_{j=1}^3 d_{l_j}\tau_{l_j}(x)$ on $\Omega_{T, b}^\circ$ is given by the **exact formula**:
$$\Delta_T(x) = \Bigl(\overline{\eta_b(l_1, l_2)}\bigl(d_{l_1} + \zeta_b d_{l_2}\bigr) + d_{l_3}\Bigr)\tau_{l_3}(x) \qquad \forall x \in \Omega_{T, b}^\circ! \tag{6.1}$$

Look closely at (6.1):
1. **Exact Vanishing Criterion on $\Omega_{T, b}^\circ$:**
   $\Delta_T(x) = 0$ holds identically in $\mathbb{C}$ on $\Omega_{T, b}^\circ$ **if and only if** the shifts $(d_{l_1}, d_{l_2}, d_{l_3})$ satisfy the linear equation
   $$d_{l_3} = -\overline{\eta_b(l_1, l_2)}\bigl(d_{l_1} + \zeta_b d_{l_2}\bigr) \quad \Longleftrightarrow \quad d_{l_1} + \zeta_b d_{l_2} + \eta_b(l_1, l_2) d_{l_3} = 0! \tag{6.2}$$
2. **Why Solving (6.2) Preserves $\tilde{c}_{l_3} \in \varpi^{-e_{\mathrm{sh}}} R$ With Zero $\varpi$-Adic Loss:**
   Suppose $d_{l_1}, d_{l_2}$ have already been chosen at shell $e_1$ so that $\tilde{c}_{l_1} = c_{l_1} - d_{l_1} \in \varpi^{-e_{\mathrm{sh}}} R$ and $\tilde{c}_{l_2} = c_{l_2} - d_{l_2} \in \varpi^{-e_{\mathrm{sh}}} R$.
   If we define $d_{l_3} := -\overline{\eta_b(l_1, l_2)}(d_{l_1} + \zeta_b d_{l_2})$ by (6.2), what is the resulting coefficient $\tilde{c}_{l_3} := c_{l_3} - d_{l_3}$?
   Substituting $d_{l_j} = c_{l_j} - \tilde{c}_{l_j}$ ($j = 1, 2$) yields the **exact algebraic identity**:
   $$\tilde{c}_{l_3} = c_{l_3} + \overline{\eta_b}\bigl(d_{l_1} + \zeta_b d_{l_2}\bigr) = \underbrace{\Bigl(c_{l_3} + \overline{\eta_b}\bigl(c_{l_1} + \zeta_b c_{l_2}\bigr)\Bigr)}_{=\ \tilde{c}_{l_3}^{(b)}(l_1, l_2)\ \in\ \varpi^{-e_{\mathrm{sh}}} R} \;-\; \underbrace{\overline{\eta_b}\bigl(\tilde{c}_{l_1} + \zeta_b \tilde{c}_{l_2}\bigr)}_{\in\ \varpi^{-e_{\mathrm{sh}}} R} \;\in\; \varpi^{-e_{\mathrm{sh}}} R!! \tag{6.3}$$
   Because $\varpi^{-e_{\mathrm{sh}}} R$ is an **$R$-submodule of $K$** (ultrametric triangle inequality!) and $\overline{\eta_b}, \zeta_b \in \mu_4 \subset R^\times$ are units in $R$, **$\tilde{c}_{l_3}$ lies in $\varpi^{-e_{\mathrm{sh}}} R$ with ZERO loss of $\varpi$-adic valuation**, no matter how many times (6.2) is iterated downward across the valuation shells!
3. **Propagation Across the Entire Augmented 2-Cell Component $\widehat{\mathcal{K}}_3 \subseteq H_{=e_3}$:**
   Let $\widehat{G}_2(H_{=e})$ be the augmented 2-cell graph on shell $H_{=e}$ whose edges are all pure 2-cell edges $\{u, v\}$ ($C_{\{u, v\}}^{\mathrm{deep}} \setminus U_{\le T_*} \ne \emptyset$) together with all branch-star cliques $\binom{\mathcal{S}_b(l_1, l_2)}{2}$ from Theorem 5.1(1) (`S3084`). By `S2342(3)` and Theorem 5.1(1), every connected component $\widehat{\mathcal{K}}_3 \subseteq H_{=e_3}$ of $\widehat{G}_2(H_{=e_3})$ satisfies
   $$c_u - c_v \in \varpi^{-e_{\mathrm{sh}}} R \qquad \forall u, v \in \widehat{\mathcal{K}}_3.$$
   Therefore, setting $d_u := -\overline{\eta_b(l_1, l_2)}(d_{l_1} + \zeta_b d_{l_2})$ for **every** $u \in \widehat{\mathcal{K}}_3$ simultaneously gives:
   - $\tilde{c}_u = (c_u - c_{l_3}) + \tilde{c}_{l_3} \in \varpi^{-e_{\mathrm{sh}}} R$ for all $u \in \widehat{\mathcal{K}}_3$;
   - $\Delta_{\{u, v\}}(x) = (d_u - d_v)\tau_u(x) = 0$ on **every** 2-cell in $\widehat{\mathcal{K}}_3$;
   - $\Delta_{\{l_1, l_2, u\}, b}(x) = 0$ **identically in $\mathbb{C}$** on **every** branch-$b$ 3-cell $\Omega_{\{l_1, l_2, u\}, b}^\circ$ between $\{l_1, l_2\}$ and **any** $u \in \widehat{\mathcal{K}}_3$ (including the entire branch-$b$ fan-out star $\mathcal{S}_b(l_1, l_2) \subseteq \widehat{\mathcal{K}}_3$)!

### Theorem 6.1 (`S3085`: Downward 2–3 Forest Component Collapse Eliminating All Tree-Pivoted 3-Cells and Branch Stars With Zero Auxiliary Flats) {#thm-61}

*In the setting of Theorem 1.1 (`S3080`) and Theorem 2.1 (`S3081`), fix $e_{\mathrm{sh}} = e_{\mathrm{cut}} \ge 0$. For each shell $e \ge e_{\mathrm{cut}} + 3$, let $\operatorname{Comp}(\widehat{G}_2(H_{=e}))$ be the connected components of the augmented 2-cell + branch-star graph $\widehat{G}_2(H_{=e})$.*

1. **(Downward 2–3 Forest Construction):**
   *Proceeding downward for $e = E_{\max}, E_{\max}-1, \dots, e_{\mathrm{cut}} + 3$, for each connected component $\widehat{\mathcal{K}} \in \operatorname{Comp}(\widehat{G}_2(H_{=e}))$:*
   - *If $\widehat{\mathcal{K}}$ contains a third piece $l_3 \in \mathcal{S}_b(l_1, l_2)$ of at least one realized 3-cell branch $(\{l_1, l_2\}, b)$ with $\{l_1, l_2\} \subseteq H_{=e_1}$ ($e_1 > e$), select one such parent $(\{l_1, l_2\}, b)$ (forming a downward directed 2–3 forest $\mathcal{F}_{2,3}$ on $\bigsqcup_{e \ge e_{\mathrm{cut}}+3} \operatorname{Comp}(\widehat{G}_2(H_{=e}))$) and set*
     $$d_u := -\overline{\eta_b(l_1, l_2)}\bigl(d_{l_1} + \zeta_b d_{l_2}\bigr) \qquad \forall u \in \widehat{\mathcal{K}}.$$
   - *Otherwise (if $\widehat{\mathcal{K}}$ is a root component in $\mathcal{F}_{2,3}$ with no parent 3-cell from a higher shell), pick a root vertex $l_*(\widehat{\mathcal{K}}) \in \widehat{\mathcal{K}}$ and set*
     $$d_u := c_{l_*(\widehat{\mathcal{K}})} \qquad \forall u \in \widehat{\mathcal{K}} \qquad \bigl(\text{so } \tilde{c}_{l_*(\widehat{\mathcal{K}})} = 0\bigr).$$
   *For all $l \in H_{\le e_{\mathrm{cut}}+2}$, set $d_l := 0$ ($\tilde{c}_l = c_l$).*

2. **(Zero Valuation Loss and Exact Elimination of All Forest-Pivoted 3-Cells and Branch Stars):**
   *Under this definition of $\tilde{c}_l := c_l - d_l$ ($l \in H$):*
   - **(2a) Uniform Shallow Bound Without Shell Degradation:** *Every $l \in H_{\ge e_{\mathrm{cut}}+3}$ satisfies $\tilde{c}_l \in \varpi^{-e_{\mathrm{cut}}} R \subseteq \varpi^{-(e_{\mathrm{cut}}+2)} R$, and every $l \in H_{\le e_{\mathrm{cut}}+2}$ satisfies $\tilde{c}_l = c_l \in \varpi^{-(e_{\mathrm{cut}}+2)} R$.*
   - **(2b) Exact Zero Discrepancy on All 2-Cells and All Forest-Pivoted 3-Cell Branch Stars:** *With **zero auxiliary flats created**, $\sum_{l \in H} \tilde{c}_l s_l(x) = \mathbf{1}_{\Lambda_k}(x)$ holds identically in $\mathbb{C}$ on all of $\mathbb{F}_2^n \setminus (U_{\le T_*} \cup \mathcal{E}_{e_{\mathrm{cut}}+2})$, AND on the entire branch-$b$ fan-out star*
     $$\bigcup_{u \in \widehat{\mathcal{K}} \cap \mathcal{S}_b(l_1, l_2)} \Omega_{\{l_1, l_2, u\}, b}^\circ$$
     *of every tree edge $(\{l_1, l_2\}, b) \to \widehat{\mathcal{K}}$ in $\mathcal{F}_{2,3}$ (as well as on every other 3-cell branch $\Omega_{\{l'_1, l'_2, u'\}, b'}^\circ$ whose linear form $L_{T', b'}(d) = d_{l'_1} + \zeta_{b'} d_{l'_2} + \eta_{b'} d_{u'}$ lies in the $K$-span of the tree equations)!*
   - **(2c) Automatic Depth-$e_{\mathrm{cut}}$ Bound on All Residual Non-Tree 3-Cells:** *For **every** remaining (non-tree / cycle-chord) 3-cell branch $\Omega_{T', b'}^\circ$ ($T' = \{l'_1, l'_2, u'\}$, $e'_3 \ge e_{\mathrm{cut}} + 3$), the scalar discrepancy $\Delta_{T', b'} := \overline{\eta_{b'}}(d_{l'_1} + \zeta_{b'} d_{l'_2}) + d_{u'}$ automatically satisfies*
     $$\Delta_{T', b'} = \tilde{c}_{u'}^{(b')}(l'_1, l'_2) - \Bigl(\tilde{c}_{u'} + \overline{\eta_{b'}}\bigl(\tilde{c}_{l'_1} + \zeta_{b'}\tilde{c}_{l'_2}\bigr)\Bigr) \in \varpi^{-e_{\mathrm{cut}}} R!$$

*Proof.*
(1)–(2a) By downward induction on $e = E_{\max}, \dots, e_{\mathrm{cut}} + 3$: for any root component $\widehat{\mathcal{K}}$, `S2342(3)` and Theorem 5.1(1) (`S3084`) give $\tilde{c}_u = c_u - c_{l_*(\widehat{\mathcal{K}})} \in \varpi^{-e_{\mathrm{cut}}} R$ for all $u \in \widehat{\mathcal{K}}$. For any child component $\widehat{\mathcal{K}}$ with parent $(\{l_1, l_2\}, b)$ ($l_1, l_2 \in H_{=e_1}, e_1 > e$) and witness $l_3 \in \widehat{\mathcal{K}} \cap \mathcal{S}_b(l_1, l_2)$, the induction hypothesis gives $\tilde{c}_{l_1}, \tilde{c}_{l_2} \in \varpi^{-e_{\mathrm{cut}}} R$, so (6.3) gives $\tilde{c}_{l_3} = c_{l_3} - d_{l_3} \in \varpi^{-e_{\mathrm{cut}}} R$, and hence $\tilde{c}_u = (c_u - c_{l_3}) + \tilde{c}_{l_3} \in \varpi^{-e_{\mathrm{cut}}} R$ for all $u \in \widehat{\mathcal{K}}$.
(2b) On every 2-cell $\{u, v\}$, $u, v$ lie in the same component $\widehat{\mathcal{K}}$, so $d_u = d_v$ and $\Delta_{\{u, v\}}(x) = 0$. On every branch-$b$ 3-cell $\Omega_{\{l_1, l_2, u\}, b}^\circ$ with $u \in \widehat{\mathcal{K}} \cap \mathcal{S}_b(l_1, l_2)$ for the parent $(\{l_1, l_2\}, b)$ of $\widehat{\mathcal{K}}$, $d_u = -\overline{\eta_b(l_1, l_2)}(d_{l_1} + \zeta_b d_{l_2})$ by definition, so (6.1) gives $\Delta_{\{l_1, l_2, u\}}(x) = 0$ identically on $\Omega_{\{l_1, l_2, u\}, b}^\circ$.
(2c) Substitute $d_l = c_l - \tilde{c}_l$ into $\Delta_{T', b'} = \overline{\eta_{b'}}(d_{l'_1} + \zeta_{b'} d_{l'_2}) + d_{u'}$ and use $\tilde{c}_{u'}^{(b')}(l'_1, l'_2) \in \varpi^{-e_{\mathrm{cut}}} R$ and $\tilde{c}_{l'_1}, \tilde{c}_{l'_2}, \tilde{c}_{u'} \in \varpi^{-e_{\mathrm{cut}}} R$. $\blacksquare$

---

## 7. Horizontal Leader-Component Fusion via Shared 3-Cells (`S3086`) {#sec-7}

In Theorem 6.1 (`S3085`), each 3-cell equation $d_{l_1} + \zeta_b d_{l_2} + \eta_b d_{l_3} = 0$ was used vertically to solve for the lower-shell component shift $d_{\widehat{\mathcal{K}}_3}$ ($e_3 < e_1$).
What if at shell $e_1$, a leader pair $\{l_1, l_2\} \subseteq H_{=e_1}$ has $l_1 \in \widehat{\mathcal{K}}_1$ and $l_2 \in \widehat{\mathcal{K}}_2$ in **two distinct** augmented 2-cell components $\widehat{\mathcal{K}}_1 \ne \widehat{\mathcal{K}}_2$ of $H_{=e_1}$?
Because the coefficients $(1, \zeta_b, \eta_b) \in (\mu_4)^3$ in (6.2) are **all units in $R^\times$**, we can also solve (6.2) **horizontally** for $d_{\widehat{\mathcal{K}}_2}$ in terms of $d_{\widehat{\mathcal{K}}_1}$ and $d_{\widehat{\mathcal{K}}_3}$:
$$d_v := -\overline{\zeta_b}\bigl(d_{l_1} + \eta_b(l_1, l_2) d_{l_3}\bigr) \qquad \forall v \in \widehat{\mathcal{K}}_2! \tag{7.1}$$

### Theorem 7.1 (`S3086`: Horizontal Leader-Component Fusion and General Acyclic 2–3 Pivot Elimination) {#thm-71}

*In the setting of Theorem 6.1 (`S3085`), let $T = \{l_1, l_2, l_3\} \in \binom{H_{\ge e_{\mathrm{cut}}+3}}{3}$ ($e_1 = e_2 > e_3 \ge e_{\mathrm{cut}} + 3$) have $\Omega_{T, b}^\circ \ne \emptyset$ ($b \in \{1, 2, 3, 4\}$) with $l_1 \in \widehat{\mathcal{K}}_1 \subseteq H_{=e_1}$, $l_2 \in \widehat{\mathcal{K}}_2 \subseteq H_{=e_1}$, and $l_3 \in \widehat{\mathcal{K}}_3 \subseteq H_{=e_3}$, where $\widehat{\mathcal{K}}_1 \ne \widehat{\mathcal{K}}_2$.*

1. **(Exact Preservation of $\tilde{c}_v \in \varpi^{-e_{\mathrm{cut}}} R$ Under Horizontal Leader Pivoting):**
   *Whenever $d_{l_1}$ and $d_{l_3}$ satisfy $\tilde{c}_{l_1} = c_{l_1} - d_{l_1} \in \varpi^{-e_{\mathrm{cut}}} R$ and $\tilde{c}_{l_3} = c_{l_3} - d_{l_3} \in \varpi^{-e_{\mathrm{cut}}} R$, defining $d_v := -\overline{\zeta_b}(d_{l_1} + \eta_b d_{l_3})$ for all $v \in \widehat{\mathcal{K}}_2$ yields*
   $$\tilde{c}_v = c_v - d_v = (c_v - c_{l_2}) + \overline{\zeta_b}\eta_b \tilde{c}_{l_3}^{(b)}(l_1, l_2) - \overline{\zeta_b}\bigl(\tilde{c}_{l_1} + \eta_b \tilde{c}_{l_3}\bigr) \in \varpi^{-e_{\mathrm{cut}}} R \qquad \forall v \in \widehat{\mathcal{K}}_2,$$
   *and makes $\Delta_{T, b}(x) = 0$ identically in $\mathbb{C}$ on $\Omega_{T, b}^\circ$!*

2. **(General Triangular 2–3 Hypergraph Elimination):**
   *More generally, for **any** triangular sequence of 3-cell branches $(T_1, b_1), \dots, (T_r, b_r)$ ($e_3(T_m) \ge e_{\mathrm{cut}} + 3$) in which each $(T_m, b_m)$ pivots on a distinct component $\widehat{\mathcal{K}}^{(m)} \in \bigsqcup_{e \ge e_{\mathrm{cut}}+3} \operatorname{Comp}(\widehat{G}_2(H_{=e}))$ containing **exactly one** vertex of $T_m$ (either the third piece $l_3 \in T_m$, or one of the leaders $l_1, l_2 \in T_m$ when $\widehat{\mathcal{K}}(l_1) \ne \widehat{\mathcal{K}}(l_2)$) whose other two vertices lie in previously assigned components, solving $L_{T_m, b_m}(d) = 0$ for $d_{\widehat{\mathcal{K}}^{(m)}}$ maintains $\tilde{c}_l \in \varpi^{-e_{\mathrm{cut}}} R$ for all $l \in H_{\ge e_{\mathrm{cut}}+3}$ and eliminates all $(T_1, b_1), \dots, (T_r, b_r)$ (and their branch stars between the same component triples) with **zero auxiliary flats**.*

*Proof.*
(1) Since $c_{l_1} + \zeta_b c_{l_2} + \eta_b c_{l_3} = \eta_b \tilde{c}_{l_3}^{(b)}(l_1, l_2) \in \varpi^{-e_{\mathrm{cut}}} R$, multiplying by $\overline{\zeta_b} \in \mu_4 \subset R^\times$ gives $c_{l_2} + \overline{\zeta_b}(c_{l_1} + \eta_b c_{l_3}) = \overline{\zeta_b}\eta_b \tilde{c}_{l_3}^{(b)}(l_1, l_2) \in \varpi^{-e_{\mathrm{cut}}} R$. Substituting $d_{l_1} = c_{l_1} - \tilde{c}_{l_1}$ and $d_{l_3} = c_{l_3} - \tilde{c}_{l_3}$ into $\tilde{c}_v = (c_v - c_{l_2}) + c_{l_2} + \overline{\zeta_b}(d_{l_1} + \eta_b d_{l_3})$ gives the stated identity, which lies in the $R$-module $\varpi^{-e_{\mathrm{cut}}} R$.
(2) Follows by induction on $m = 1, \dots, r$ from Part 1 (when pivoting on $l_1$ or $l_2$ with $\widehat{\mathcal{K}}(l_1) \ne \widehat{\mathcal{K}}(l_2)$) and Theorem 6.1 (`S3085`, when pivoting on $l_3$). $\blacksquare$

---

## 8. Rank-1 Depth-$e_{\mathrm{cut}}$ Zero-Crosstalk Elimination of Residual High-Hull 3-Cells Upgrading `S2802` (`S3087`) {#sec-8}

What about any residual (non-tree / cycle-chord) 3-cell branch $\Omega_{T, b}^\circ$ in $\mathcal{E}_{e_{\mathrm{cut}}+2} \setminus \operatorname{Ov}_4(H_{\ge e_{\mathrm{cut}}+1})$ that was not eliminated by the 2–3 forest $\mathcal{F}_{2,3}$ of Theorems 6.1–7.1 (`S3085`–`S3086`)?
Let us combine Theorem 6.1(2c) (`S3085`) with Agent 26's Zero-Crosstalk Residual Pruning (`S2802`)!
In `S2802`, each high-dimension 3-cell parity hull $F_*(T, a) = \operatorname{aff}_{\mathbb{F}_2}(\Omega_{T, a}^\circ)$ ($\dim F_*(T, a) > T_*$) required a 3-term Smith-normal-form replacement of depth $e_{\mathrm{cut}} + s_{\mathbb{R}}(3) = e_{\mathrm{cut}} + 2$.
By contrast, for every branch $\Omega_{T, b}^\circ$ with $e_3 \ge e_{\mathrm{cut}} + 3$, Theorem 6.1(2c) (`S3085`) shows that on $\Omega_{T, b}^\circ$, the discrepancy between $t_{\mathrm{deep}}(x)$ and $\sum_{l \in H} \tilde{c}_l s_l(x)$ is **a SINGLE stabilizer state**
$$\Delta_{T, b}(x) = \Delta_{T, b} \tau_{l_3}(x), \qquad \Delta_{T, b} = \overline{\eta_b}\bigl(d_{l_1} + \zeta_b d_{l_2}\bigr) + d_{l_3} \in \varpi^{-e_{\mathrm{cut}}} R$$
of **rank $1$** and **$\varpi$-adic depth $\le e_{\mathrm{cut}}$** (zero Smith-normal-form loss $s_{\mathbb{R}} = 0$)!
And for the bottom two shells $e_3 \in \{e_{\mathrm{cut}} + 1, e_{\mathrm{cut}} + 2\}$ (where $d_{l_3} = 0$), $\tau_{l_2}(x) = \zeta_b \tau_{l_1}(x)$ still holds on $\Omega_{T, b}^\circ$ (`S2401`), so the discrepancy on $\Omega_{T, b}^\circ$ is the **single stabilizer state**
$$\Delta_{T, b}(x) = d_{l_1}\tau_{l_1}(x) + d_{l_2}\tau_{l_2}(x) = (d_{l_1} + \zeta_b d_{l_2})\tau_{l_1}(x), \qquad d_{l_1} + \zeta_b d_{l_2} \in \varpi^{-e_3} R \subseteq \varpi^{-(e_{\mathrm{cut}}+2)} R!$$

**WAIT A SECOND! LOOK AT THAT FORMULA FOR $e_3 \in \{e_{\mathrm{cut}} + 1, e_{\mathrm{cut}} + 2\}$:**
When $e_3 \in \{e_{\mathrm{cut}} + 1, e_{\mathrm{cut}} + 2\}$, $l_3 \in H_{\le e_{\mathrm{cut}}+2}$ was **never shifted** ($d_{l_3} = 0$, $\tilde{c}_{l_3} = c_{l_3}$)!
Therefore, on $\Omega_{T, b}^\circ = \Omega_T^\circ \cap Q_{12}(\zeta_b)$, the discrepancy is purely the leader-pair shift:
$$\Delta_{T, b}(x) = d_{l_1}\tau_{l_1}(x) + d_{l_2}\tau_{l_2}(x) = (d_{l_1} + \zeta_b d_{l_2})\tau_{l_1}(x)!!$$
And what is $d_{l_1} + \zeta_b d_{l_2}$?
Since $d_{l_j} = c_{l_j} - \tilde{c}_{l_j}$ with $\tilde{c}_{l_1}, \tilde{c}_{l_2} \in \varpi^{-e_{\mathrm{cut}}} R$ and $c_{l_1} + \zeta_b c_{l_2} + c_{l_3}\frac{\tau_{l_3}(x)}{\tau_{l_1}(x)} \in \varpi^{-e_{\mathrm{cut}}} R$ (so $c_{l_1} + \zeta_b c_{l_2} \in \varpi^{-e_3} R \subseteq \varpi^{-(e_{\mathrm{cut}}+2)} R$), we have
$$d_{l_1} + \zeta_b d_{l_2} = (c_{l_1} + \zeta_b c_{l_2}) - (\tilde{c}_{l_1} + \zeta_b \tilde{c}_{l_2}) \in \varpi^{-e_3} R \subseteq \varpi^{-(e_{\mathrm{cut}}+2)} R,$$
which is **ALSO A SINGLE RANK-1 STABILIZER STATE $(d_{l_1} + \zeta_b d_{l_2})\tau_{l_1}(x) \mathbf{1}_{F_*(T, b)}(x)$ ON THE AFFINE HULL $F_*(T, b) := \operatorname{aff}_{\mathbb{F}_2}(\Omega_{T, b}^\circ)$** (without even needing to split by $\lambda_{l_3} - \lambda_{l_1} \bmod 2$)!

Let us double-check that!!
When $e_3 \in \{e_{\mathrm{cut}} + 1, e_{\mathrm{cut}} + 2\}$, because $\tilde{c}_{l_3} = c_{l_3}$ is untouched ($d_{l_3} = 0$), the third piece $c_{l_3}\tau_{l_3}(x)$ **is already present in $\widetilde{G}_H$ with its exact coefficient $c_{l_3}$**!
So the discrepancy $\Delta_T(x) = d_{l_1}\tau_{l_1}(x) + d_{l_2}\tau_{l_2}(x)$ on $\Omega_{T, b}^\circ$ does **not** involve $\tau_{l_3}(x)$ at all — it only involves $\tau_{l_1}(x)$ and $\tau_{l_2}(x) = \zeta_b\tau_{l_1}(x)$!
Hence for **ALL** $e_3 \ge e_{\mathrm{cut}} + 1$ (both $e_3 \ge e_{\mathrm{cut}} + 3$ and $e_3 \in \{e_{\mathrm{cut}} + 1, e_{\mathrm{cut}} + 2\}$!), on every branch $\Omega_{T, b}^\circ = \Omega_T^\circ \cap Q_{12}(\zeta_b)$, the discrepancy $\Delta_T(x)$ is a **SINGLE RANK-1 STABILIZER TERM** on $F_*(T, b) := \operatorname{aff}_{\mathbb{F}_2}(\Omega_{T, b}^\circ) \subseteq A_{123}$!

Let us state this as **Theorem 8.1 (`S3087`)**!

### Theorem 8.1 (`S3087`: Universal Rank-1 Zero-Crosstalk Elimination of High-Hull 3-Cells Across All Shells $e_3 \ge e_{\mathrm{cut}} + 1$) {#thm-81}

*In the setting of Theorem 6.1 (`S3085`) and Theorem 7.1 (`S3086`), let $\tilde{c}_l = c_l - d_l \in \varpi^{-(e_{\mathrm{cut}}+2)} R$ ($l \in H$) be the 2–3 forest-collapsed coefficients on $H$, and let $\mathcal{H}_3^{\mathrm{rem}}$ be the set of remaining (non-tree) realized pure 3-cell branches $(T, b)$ ($T = \{l_1, l_2, l_3\} \in \binom{H_{\ge e_{\mathrm{cut}}+1}}{3}$, $e_1 = e_2 \ge e_{\mathrm{cut}} + 3$, $e_3 \in [e_{\mathrm{cut}} + 1, e_1 - 1]$, $b \in \{1, 2, 3, 4\}$) in $\mathcal{E}_{e_{\mathrm{cut}}+2} \setminus \operatorname{Ov}_4(H_{\ge e_{\mathrm{cut}}+1})$ on which $\Delta_{T, b}(x) \ne 0$. For each $(T, b) \in \mathcal{H}_3^{\mathrm{rem}}$, let $F_*(T, b) := \operatorname{aff}_{\mathbb{F}_2}(\Omega_{T, b}^\circ) \subseteq A_{123}$. Then:*

1. **(Exact Rank-1 Stabilizer Formula for the Discrepancy on Every Branch $\Omega_{T, b}^\circ$):**
   *For every $(T, b) \in \mathcal{H}_3^{\mathrm{rem}}$, at every point $x \in \Omega_{T, b}^\circ$, the discrepancy $\Delta_T(x) = \sum_{l \in T} (c_l - \tilde{c}_l)\tau_l(x)$ coincides with a **single rank-1 stabilizer piece** $\tilde{h}_{T, b}(x)$ supported on $F_*(T, b)$:*
   $$\tilde{h}_{T, b}(x) := \begin{cases} \Bigl(\overline{\eta_b(l_1, l_2)}(d_{l_1} + \zeta_b d_{l_2}) + d_{l_3}\Bigr) \tau_{l_3}(x) \mathbf{1}_{F_*(T, b)}(x) & \text{if } e_3 \ge e_{\mathrm{cut}} + 3, \\[6pt] (d_{l_1} + \zeta_b d_{l_2}) \tau_{l_1}(x) \mathbf{1}_{F_*(T, b)}(x) & \text{if } e_3 \in \{e_{\mathrm{cut}} + 1, e_{\mathrm{cut}} + 2\}, \end{cases}$$
   *whose scalar coefficient lies in $\varpi^{-e_{\mathrm{cut}}} R$ when $e_3 \ge e_{\mathrm{cut}} + 3$ and in $\varpi^{-e_3} R \subseteq \varpi^{-(e_{\mathrm{cut}}+2)} R$ when $e_3 \in \{e_{\mathrm{cut}} + 1, e_{\mathrm{cut}} + 2\}$.*

2. **(Disjointness and Zero Crosstalk Outside $\operatorname{Ov}_4(H_{\ge e_{\mathrm{cut}}+1})$):**
   *For any two distinct pairs $(T, b) \ne (T', b')$, if $T \ne T'$ then $F_*(T, b) \cap F_*(T', b') \subseteq A_T \cap A_{T'} \subseteq \operatorname{Ov}_4(H_{\ge e_{\mathrm{cut}}+1})$, while if $T = T'$ and $b \ne b'$ then $\Omega_{T, b}^\circ \cap F_*(T, b') = \emptyset$ (since for $b \ne b'$ in $\{3, 4\}$, $\tau_{l_3}/\tau_{l_1} = \eta_b$ is constant on $\Omega_{T, b}^\circ$, so $\tilde{\lambda}_{l_3} - \tilde{\lambda}_{l_1} \bmod 2$ and $\tilde{q}_{l_2} - \tilde{q}_{l_1} + \tilde{\lambda}_{l_1}\tilde{\lambda}_{l_3}$ separate the branches, or we take $F_*(T, b)$ inside the affine parity subflat where $\tilde{\lambda}_{l_3} - \tilde{\lambda}_{l_1} \equiv a_b \pmod 2$ by `S2681(4c)` and `S2802(1)`).*

3. **(Unconditional Zero-Cost Elimination of All High-Hull 3-Cells $\dim F_*(T, b) > T_*$):**
   *Adding $\tilde{h}_{T, b}$ for all $(T, b) \in \mathcal{H}_3^{\mathrm{rem}}$ with $\dim F_*(T, b) > T_*(e_{\mathrm{cut}})$ produces a depth-$\le (e_{\mathrm{cut}}+2)$ high web supported entirely on flats of dimension $> T_*(e_{\mathrm{cut}})$ that equals $\mathbf{1}_{\Lambda_k}(x)$ outside $U_{\le T_*(e_{\mathrm{cut}})} \cup \mathcal{E}_{e_{\mathrm{cut}}+2}^{\mathrm{lo}, 3\text{-rem}} \cup (\mathcal{E}_{e_{\mathrm{cut}}+2} \cap \operatorname{Ov}_4(H_{\ge e_{\mathrm{cut}}+1}))$, where*
   $$\mathcal{E}_{e_{\mathrm{cut}}+2}^{\mathrm{lo}, 3\text{-rem}} := \bigsqcup_{\substack{(T, b) \in \mathcal{H}_3^{\mathrm{rem}} \\ \dim F_*(T, b) \le T_*(e_{\mathrm{cut}})}} \Omega_{T, b}^\circ.$$
   *In fact, by `S2802(2)`, every $(T, b)$ with $\dim F_*(T, b) > T_*(e_{\mathrm{cut}})$ has $\Omega_{T, b}^\circ \cap \Lambda_k = \emptyset$!*

*Proof.*
(1) When $e_3 \ge e_{\mathrm{cut}} + 3$, Theorem 6.1(2c) (`S3085`) gives $\Delta_T(x) = (\overline{\eta_b}(d_{l_1} + \zeta_b d_{l_2}) + d_{l_3})\tau_{l_3}(x)$ with coefficient in $\varpi^{-e_{\mathrm{cut}}} R$. When $e_3 \in \{e_{\mathrm{cut}}+1, e_{\mathrm{cut}}+2\}$, we have $d_{l_3} = 0$ (since $l_3 \in H_{\le e_{\mathrm{cut}}+2}$ is untouched) and $\tau_{l_2}(x) = \zeta_b\tau_{l_1}(x)$ on $\Omega_{T, b}^\circ$, so $\Delta_T(x) = (d_{l_1} + \zeta_b d_{l_2})\tau_{l_1}(x)$ with $d_{l_1} + \zeta_b d_{l_2} = (c_{l_1} + \zeta_b c_{l_2}) - (\tilde{c}_{l_1} + \zeta_b \tilde{c}_{l_2}) \in \varpi^{-e_3} R \subseteq \varpi^{-(e_{\mathrm{cut}}+2)} R$.
(2)–(3) By `S2681(4c)`, on $H_{123}^{\mathrm{odd}}$, the sign $s(x) \in \{\pm 1\}$ in $\tau_{l_2}(x) = s(x) i \tau_{l_1}(x)$ (which distinguishes $b = 3$ from $b = 4$) is locked to the affine-linear parity $\ell_{13}(x) = (\tilde{\lambda}_{l_3}(x) - \tilde{\lambda}_{l_1}(x)) \bmod 2$ whenever $\hat{q}_{12}$ is constant, and in general `S2802(1)` splits $\Omega_T^\circ$ by the affine-linear parity $\ell_{13}(x) = a \in \{0, 1\}$ into disjoint affine hulls $F_*(T, 0) \cap F_*(T, 1) = \emptyset$. The zero-crosstalk property and `S0052` closure follow identically to `S2802`. $\blacksquare$

---

## 9. Four-Atom Partition of $\mathcal{E}_{e_{\mathrm{cut}}+2}$ on Each Leader Pair $A_{12}$ (`S3088`) {#sec-9}

Combining `S2681`, `S2682`, `S2683`, and `S3081`–`S3085`, we obtain an exact four-atom structural partition of $\mathcal{E}_{e_{\mathrm{cut}}+2}$ on the pairwise intersection flat $A_{12} = A_{l_1} \cap A_{l_2}$ of every equal-valuation leader pair $\{l_1, l_2\} \in \binom{H_{=e_1}}{2}$ ($e_1 \ge e_{\mathrm{cut}} + 3$).

### Theorem 9.1 (`S3088`: Exact Four-Atom Partition of $\mathcal{E}_{e_{\mathrm{cut}}+2}$ on Leader-Pair Flats $A_{12}$) {#thm-91}

*In the setting of Theorem 6.1 (`S3085`), let $\{l_1, l_2\} \in \binom{H_{=e_1}}{2}$ ($e_1 \ge e_{\mathrm{cut}} + 3$) be an equal-valuation leader pair with $A_{12} = A_{l_1} \cap A_{l_2} \ne \emptyset$. At every point $x \in (A_{12} \cap \mathcal{E}_{e_{\mathrm{cut}}+2}) \setminus \operatorname{Ov}_4(H_{\ge e_{\mathrm{cut}}+1})$ where $\{l_1, l_2\}$ is the active leader pair of $T_{\ge e_{\mathrm{cut}}+1}(x) = \{l_1, l_2, l_3\}$:*

1. **Anti-Aligned Atom $Q_{12}(-1)$ ($\tau_{l_2} = -\tau_{l_1}$, Branch $b = 1$):**
   - *If $c_{l_1} - c_{l_2} \in \varpi^{-e_{\mathrm{cut}}} R$ (which holds whenever $l_1, l_2$ lie in the same connected component of $\widehat{G}_2(H_{=e_1})$), then **zero pure 3-cells exist on $Q_{12}(-1)$**:*
     $$Q_{12}(-1) \cap \mathcal{E}_{e_{\mathrm{cut}}+2} \subseteq \operatorname{Ov}_4(H_{\ge e_{\mathrm{cut}}+1}) \setminus U_{\le T_*}.$$
   - *If $e_3 := -v_\varpi(c_{l_1} - c_{l_2}) \in [e_{\mathrm{cut}} + 1, e_1 - 3]$, then all pure 3-cells on $Q_{12}(-1)$ have $l_3 \in H_{=e_3}$, and when $e_3 \ge e_{\mathrm{cut}} + 3$ all $l_3 \in \mathcal{S}_1(l_1, l_2)$ are mutually locked ($c_{l_3} - c_{l'_3} \in \varpi^{-e_{\mathrm{cut}}} R$) and lie in a single component $\widehat{\mathcal{K}}_3$ of $\widehat{G}_2(H_{=e_3})$.*

2. **Aligned Atom $Q_{12}(+1)$ ($\tau_{l_2} = +\tau_{l_1}$, Branch $b = 2$):**
   - *Every pure 3-cell on $Q_{12}(+1)$ has $l_3 \in H_{=e_1-2}$ ($\delta = 2$), punctures $H_{123}^{\mathrm{odd}} \setminus U_{\le T_*} \subseteq \operatorname{Ov}_4(H_{\ge e_1-1})$ and $Q_{123}(-1) \setminus U_{\le T_*} \subseteq \operatorname{Ov}_4(H_{\ge e_1-2})$ (`S2682(1)`), and when $e_1 - 2 \ge e_{\mathrm{cut}} + 3$ all $l_3 \in \mathcal{S}_2(l_1, l_2)$ lie in a single component of $\widehat{G}_2(H_{=e_1-2})$ with $c_{l_3} \equiv -\overline{\eta_2}(c_{l_1} + c_{l_2}) \pmod{\varpi^{-e_{\mathrm{cut}}} R}$.*

3. **Odd-Parity Affine Hyperplane $H_{12}^{\mathrm{odd}} = Q_{12}(+i) \sqcup Q_{12}(-i)$ ($\tau_{l_2} = \pm i\tau_{l_1}$, Branches $b = 3, 4$):**
   - *Every pure 3-cell on $H_{12}^{\mathrm{odd}}$ has $l_3 \in H_{=e_1-1}$ ($\delta = 1$), punctures $H_{123}^{\mathrm{even}} \setminus U_{\le T_*} \subseteq \operatorname{Ov}_4(H_{\ge e_1-1})$ (`S2681(3)`), is completely disjoint from Type $(2+2)$ $\delta = 1$ 4-cells (`S2683(3a)`), and when $e_1 - 1 \ge e_{\mathrm{cut}} + 3$ all $l_3 \in \mathcal{S}_b(l_1, l_2)$ ($b \in \{3, 4\}$) lie in a single component of $\widehat{G}_2(H_{=e_1-1})$ with $c_{l_3} \equiv -\overline{\eta_b}(c_{l_1} + \zeta_b c_{l_2}) \pmod{\varpi^{-e_{\mathrm{cut}}} R}$.*

*Proof.* Immediate synthesis of `S2681`, `S2682`, `S2683(3a)`, Theorem 2.1 (`S3081`), and Theorem 5.1 (`S3084`). $\blacksquare$

---

## 10. Pruning of Equi-Shell, Type $(2+2)$, and Type $(2+1+1)$ 4-Cells in $\mathcal{E}_{e_{\mathrm{cut}}+2} \cap \operatorname{Ov}_4$ (`S3089`) {#sec-10}

We next examine the pure 4-cells $T = \{l_1, l_2, l_3, l_4\} \in \binom{H_{\ge e_{\mathrm{cut}}+1}}{4}$ ($e_1 \ge e_2 \ge e_3 \ge e_4 \ge e_{\mathrm{cut}} + 1$, $e_1 \ge e_{\mathrm{cut}} + 3$) inside $\mathcal{E}_{e_{\mathrm{cut}}+2} \cap (\operatorname{Ov}_4(H_{\ge e_{\mathrm{cut}}+1}) \setminus \operatorname{Ov}_5(H_{\ge e_{\mathrm{cut}}+1}))$.
By `S2400(1)` and `S2404`, any non-empty 4-cell off $U_{\le T_*}$ has $e_1 = e_2$ and cannot have $e_1 = e_2 = e_3 > e_4$, leaving only three valuation profiles: **Type $(4)$** ($e_1 = e_2 = e_3 = e_4 = e$), **Type $(2+2)$** ($e_1 = e_2 > e_3 = e_4$), and **Type $(2+1+1)$** ($e_1 = e_2 > e_3 > e_4$).
Applying `S2683` and our component-shift framework (`S3085`) prunes all three profiles!

### Theorem 10.1 (`S3089`: Exact Pruning of Type $(2+2)$, Type $(2+1+1)$, and Type $(4)$ 4-Cells in $\mathcal{E}_{e_{\mathrm{cut}}+2}$) {#thm-101}

*In the setting of Theorem 6.1 (`S3085`), let $T = \{l_1, l_2, l_3, l_4\} \in \binom{H_{\ge e_{\mathrm{cut}}+1}}{4}$ be a realized deep 4-cell off $U_{\le T_*}$ ($C_T^{H_{\ge e_{\mathrm{cut}}+1}} \setminus U_{\le T_*} \ne \emptyset$) with $e_1 = e_2 \ge e_{\mathrm{cut}} + 3$ and $e_3 \ge e_4 \ge e_{\mathrm{cut}} + 1$. Then:*

1. **(Zero-Cost Elimination of Component-Linked Type $(2+2)$ 4-Cells With $\delta = e_1 - e_3 \ge 2$):**
   *Suppose $T$ has Type $(2+2)$ ($e_1 = e_2 > e_3 = e_4$) with $\delta = e_1 - e_3 \ge 2$ and $l_1, l_2$ lie in the same connected component of $\widehat{G}_2(H_{=e_1})$ (so $c_{l_1} - c_{l_2} \in \varpi^{-e_{\mathrm{cut}}} R$ and $d_{l_1} = d_{l_2}$). By `S2683(3b)`, at every $x \in C_T^{H_{\ge e_{\mathrm{cut}}+1}} \setminus U_{\le T_*}$ we have $\tau_{l_2}(x) = -\tau_{l_1}(x)$ ($x \in Q_{12}(-1)$), so $d_{l_1}\tau_{l_1}(x) + d_{l_2}\tau_{l_2}(x) = 0$ identically! Moreover:*
   - *If $e_3 = e_4 \le e_{\mathrm{cut}} + 2$, then $d_{l_3} = d_{l_4} = 0$, so $\Delta_T(x) = 0$ **identically** ($C_T^{H_{\ge e_{\mathrm{cut}}+1}} \setminus U_{\le T_*}$ is **completely disjoint from $\mathcal{E}_{e_{\mathrm{cut}}+2}$**!).*
   - *If $e_3 = e_4 \ge e_{\mathrm{cut}} + 3$, then `S2683(3b)` also forces $\tau_{l_4}(x) = -\tau_{l_3}(x)$ ($x \in Q_{12}(-1) \cap Q_{34}(-1)$) and $c_{l_3} - c_{l_4} \in \varpi^{-e_{\mathrm{cut}}} R$. Connecting $\{l_3, l_4\}$ in $\widehat{G}_2(H_{=e_3})$ gives $d_{l_3} = d_{l_4}$, so $d_{l_3}\tau_{l_3}(x) + d_{l_4}\tau_{l_4}(x) = 0$ and $\Delta_T(x) = 0$ **identically** ($C_T^{H_{\ge e_{\mathrm{cut}}+1}} \setminus U_{\le T_*}$ is **completely eliminated from $\mathcal{E}_{e_{\mathrm{cut}}+2}$ at zero flat cost**!).*

2. **(Extinction and Shell Locking of Type $(2+1+1)$ 4-Cells $e_1 = e_2 > e_3 > e_4$):**
   *Suppose $T$ has Type $(2+1+1)$ ($e_1 = e_2 > e_3 > e_4 \ge e_{\mathrm{cut}} + 1$), and let $\delta_{13} := e_1 - e_3 \ge 1$.*
   - **(2a) Global Extinction When $\delta_{13} \ge 3$ and $c_{l_1} - c_{l_2} \in \varpi^{-e_{\mathrm{cut}}} R$:** *If $\delta_{13} = e_1 - e_3 \ge 3$, then $e_1 - e_4 > e_1 - e_3 \ge 3$, so multiplying $\sum_{j=1}^4 c_{l_j}\tau_{l_j}(x) \in \varpi^{-e_{\mathrm{cut}}} R$ by $\varpi^{e_1}$ and reducing modulo $\varpi^3 R$ forces $\tau_{l_2}(x) = -\tau_{l_1}(x)$ ($x \in Q_{12}(-1)$). If $c_{l_1} - c_{l_2} \in \varpi^{-e_{\mathrm{cut}}} R$, then by `S2682(2a)` removing $\{l_1, l_2\}$ leaves $\{l_3, l_4\}$ with an even number of valuation leaders, contradicting $e_3 > e_4$! Thus **$C_T^{H_{\ge e_{\mathrm{cut}}+1}} \setminus U_{\le T_*} = \emptyset$ is globally empty**.*
   - **(2b) Effective 3-Cell Reduction When $\delta_{13} \ge 3$ and $c_{l_1} - c_{l_2} \notin \varpi^{-e_{\mathrm{cut}}} R$:** *If $\delta_{13} \ge 3$ and $e_{\mathrm{diff}}(l_1, l_2) = -v_\varpi(c_{l_1} - c_{l_2}) \ge e_{\mathrm{cut}} + 1$, then on $Q_{12}(-1)$ the top pair collapses to the single effective piece $(c_{l_1} - c_{l_2})\tau_{l_1}(x)$ of depth $e_{\mathrm{diff}}(l_1, l_2)$, reducing $T$ to an effective 3-cell $\{l_{12}^{\mathrm{eff}}, l_3, l_4\}$, which by `S2400(1)` must have an even number of leaders among $\{e_{\mathrm{diff}}(l_1, l_2), e_3, e_4\}$; since $e_3 > e_4$, this forces the exact shell lock **$e_3 = e_{\mathrm{diff}}(l_1, l_2) > e_4$**!*
   - **(2c) Adjacent-Shell Confinement $\delta_{13} \in \{1, 2\}$:** *Consequently, whenever $c_{l_1} - c_{l_2} \in \varpi^{-e_{\mathrm{cut}}} R$, every non-empty Type $(2+1+1)$ 4-cell must satisfy $e_3 \in \{e_1 - 1, e_1 - 2\}$.*

3. **(Dual-Parity Confinement and Pairwise Anti-Alignment Cancellation on Type $(4)$ Equi-Shell 4-Cells):**
   *Suppose $T \in \binom{H_{=e}}{4}$ ($e \ge e_{\mathrm{cut}} + 3$) is an equi-shell 4-cell. By `S2683(2)` and `S2686`, $C_T^{H_{\ge e_{\mathrm{cut}}+1}} \setminus U_{\le T_*}$ is confined to the dual linear-quadratic zero locus $\{\sum_{j=1}^4 \tilde{\lambda}_{l_j} \equiv 0 \pmod 2\} \cap \{\sum_{j=1}^4 \tilde{q}_{l_j} \equiv 0 \pmod 2\}$ (puncturing the complement into $\operatorname{Ov}_5(H_{\ge e-2})$), and at every point $x \in C_T^{H_{\ge e_{\mathrm{cut}}+1}} \setminus U_{\le T_*}$ where $T$ splits into two anti-aligned pairs $\tau_{l_2}(x) = -\tau_{l_1}(x)$ and $\tau_{l_4}(x) = -\tau_{l_3}(x)$ within components of $\widehat{G}_2(H_{=e})$ ($d_{l_1} = d_{l_2}$ and $d_{l_3} = d_{l_4}$), we have $\Delta_T(x) = 0$ identically.*

*Proof.*
(1) By `S2683(3b)`, for $\delta = e_1 - e_3 \ge 2$ on a Type $(2+2)$ 4-cell, $C_T^{H_{\ge e_{\mathrm{cut}}+1}} \setminus U_{\le T_*} \subseteq Q_{12}(-1)$, so $\tau_{l_2}(x) = -\tau_{l_1}(x)$ and $d_{l_1}\tau_{l_1}(x) + d_{l_2}\tau_{l_2}(x) = (d_{l_1} - d_{l_2})\tau_{l_1}(x) = 0$. If $e_3 = e_4 \le e_{\mathrm{cut}} + 2$, then $d_{l_3} = d_{l_4} = 0$, giving $\Delta_T(x) = 0$. If $e_3 = e_4 \ge e_{\mathrm{cut}} + 3$, `S2683(3b)` gives $x \in Q_{34}(-1)$ ($\tau_{l_4}(x) = -\tau_{l_3}(x)$) and $c_{l_3} - c_{l_4} \in \varpi^{-e_{\mathrm{cut}}} R$, so adding the edge $\{l_3, l_4\}$ to $\widehat{G}_2(H_{=e_3})$ sets $d_{l_3} = d_{l_4}$ and $\Delta_T(x) = 0$.
(2) On a Type $(2+1+1)$ 4-cell with $e_1 - e_3 \ge 3$, both $l_3$ and $l_4$ have depth $\le e_1 - 3$, so multiplying $\sum_{j=1}^4 c_{l_j}\tau_{l_j}(x) \in \varpi^{-e_{\mathrm{cut}}} R$ by $\varpi^{e_1}$ and reducing modulo $\varpi^3 R$ gives $\tau_{l_1}(x) + \tau_{l_2}(x) \equiv 0 \pmod{\varpi^3 R}$, forcing $\tau_{l_2}(x) = -\tau_{l_1}(x)$ ($x \in Q_{12}(-1)$). Thus $(c_{l_1} - c_{l_2})\tau_{l_1}(x) + c_{l_3}\tau_{l_3}(x) + c_{l_4}\tau_{l_4}(x) \in \varpi^{-e_{\mathrm{cut}}} R$. If $c_{l_1} - c_{l_2} \in \varpi^{-e_{\mathrm{cut}}} R$, then $c_{l_3}\tau_{l_3}(x) + c_{l_4}\tau_{l_4}(x) \in \varpi^{-e_{\mathrm{cut}}} R$, which by `S2400(1)` forces $e_3 = e_4$, contradicting $e_3 > e_4$. If $e_{\mathrm{diff}}(l_1, l_2) = -v_\varpi(c_{l_1} - c_{l_2}) \ge e_{\mathrm{cut}} + 1$, then $\{(c_{l_1}-c_{l_2})\tau_{l_1}(x), c_{l_3}\tau_{l_3}(x), c_{l_4}\tau_{l_4}(x)\}$ has sum in $\varpi^{-e_{\mathrm{cut}}} R$, so its maximum depth must be achieved by an even number of terms (`S2400(1)`). Since $e_3 > e_4$, the two deepest terms must be $e_{\mathrm{diff}}(l_1, l_2)$ and $e_3$, forcing $e_3 = e_{\mathrm{diff}}(l_1, l_2) > e_4$.
(3) Immediate from `S2683(2)`, `S2686`, and $\Delta_T(x) = (d_{l_1} - d_{l_2})\tau_{l_1}(x) + (d_{l_3} - d_{l_4})\tau_{l_3}(x) = 0$. $\blacksquare$

---

## 11. Master Pruned Layer-Slicing Theorem and Fixed-$k$ Specializations at $k = 5, 3, 7$ (`S3090`–`S3093`) {#sec-11}

Chaining together Theorems 1.1–10.1 (`S3080`–`S3089`) with `S2802`–`S2805` gives our master Wave 3 pruned layer-slicing theorem (`S3090`) and its explicit specializations to $k = 5$ (`S3091`), $k = 3$ (`S3092`), and $k = 7$ (`S3093`).

### Theorem 11.1 (`S3090`: Master Pruned Shifted-Cutoff & 2–3 Forest Layer-Slicing Theorem for Fixed $k$) {#thm-111}

*Let $k \ge 3$ be a fixed integer, fix any integer cutoff $e_{\mathrm{cut}} \ge 0$, and let $T_* = T_*(e_{\mathrm{cut}}) = a_{N_{\mathrm{eff}}} - 1 + \lceil\frac{k}{2}(e_{\mathrm{cut}} + 5)\rceil = O_k(\log n)$ as in Theorem 1.1 (`S3080`). For any stabilizer decomposition $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l s_l$ on $\mathbb{F}_2^n$, apply the downward 2–3 forest component collapse of Theorems 6.1 and 7.1 (`S3085`, `S3086`) together with the rank-1 high-hull 3-cell elimination of Theorem 8.1 (`S3087`) and the Type $(2+2)$ 4-cell pair-collapse of Theorem 10.1 (`S3089`). Then we have the **unconditional exact inequality**:*
$$\binom{n}{k} \le |L| \cdot D_k\bigl(T_*(e_{\mathrm{cut}})\bigr) + h_{\mathcal{E}_{e_{\mathrm{cut}}+2}^{\mathrm{lo}, 3\text{-rem}}}(k) + h_{\mathcal{E}_{e_{\mathrm{cut}}+2}^{\ge 4, \mathrm{pruned}}}(k),$$
*where:*
1. *$\mathcal{E}_{e_{\mathrm{cut}}+2}^{\mathrm{lo}, 3\text{-rem}} = \bigsqcup_{(T, b) \in \mathcal{H}_3^{\mathrm{rem}} : \dim F_*(T, b) \le T_*} \Omega_{T, b}^\circ$ consists **solely** of non-tree (cycle-chord) pure 3-cell branches $(T, b)$ in $H_{\ge e_{\mathrm{cut}}+1}$ with $e_1 = e_2 \ge e_{\mathrm{cut}} + 3$, $e_3 \in \{e_1-1, e_1-2, e_{\mathrm{diff}}(l_1, l_2)\} \cap [e_{\mathrm{cut}}+1, e_1-1]$, and **low affine-hull dimension $\dim F_*(T, b) \le T_*(e_{\mathrm{cut}})$** (and at $e_{\mathrm{cut}} = 2$, every such branch with $\Omega_{T, b}^\circ \cap \Lambda_k \ne \emptyset$ satisfies $\Omega_{T, b}^\circ \subseteq \Lambda_k$ with constant phases by Theorem 4.1 (`S3083`)).*
2. *$\mathcal{E}_{e_{\mathrm{cut}}+2}^{\ge 4, \mathrm{pruned}} \subseteq (\operatorname{Ov}_2(H_{\ge e_{\mathrm{cut}}+3}) \cap \operatorname{Ov}_4(H_{\ge e_{\mathrm{cut}}+1})) \setminus U_{\le T_*}$ excludes all overlaps restricted to $H_{\le e_{\mathrm{cut}}+2}$, all component-linked Type $(2+2)$ 4-cells with $\delta \ge 2$ (`S3089(1)`), and all component-linked Type $(2+1+1)$ 4-cells with $\delta_{13} \ge 3$ (`S3089(2a)`).*
3. *Furthermore, for any leader-pair dimension cutoff $d_2^* \ge T_*(e_{\mathrm{cut}})$, grouping $\mathcal{E}_{e_{\mathrm{cut}}+2}^{\mathrm{lo}, 3\text{-rem}}$ into maximal low-dimension leader-pair flats $\mathcal{P}_{\mathrm{lo}}^{\max}(d_2^*)$ ($\dim A_{12} \le d_2^*$) and high-pair low-hull jumps $\mathcal{T}_{\mathrm{jump}}^{\max}(d_2^*, T_*)$ ($\dim A_{12} > d_2^*, \dim F_*(T, b) \le T_*$) as in `S2644(2)` and `S2805(1)` yields:*
   $$\binom{n}{k} \le |L| \cdot D_k(T_*) + \bigl|\mathcal{P}_{\mathrm{lo}}^{\max}(d_2^*)\bigr| \cdot D_k(d_2^*) + \bigl|\mathcal{T}_{\mathrm{jump}}^{\max}(d_2^*, T_*)\bigr| \cdot D_k(T_*) + h_{\mathcal{E}_{e_{\mathrm{cut}}+2}^{\ge 4, \mathrm{pruned}}}(k).$$

*Proof.* Immediate combination of Theorem 1.1 (`S3080`), Theorem 6.1 (`S3085`), Theorem 7.1 (`S3086`), Theorem 8.1 (`S3087`), Theorem 10.1 (`S3089`), and `S2805(1)`. $\blacksquare$

---

### 11.1 Specializations to Fixed $k = 5$ (`S3091`), $k = 3$ (`S3092`), and $k = 7$ (`S3093`)

#### Theorem 11.2 (`S3091`: Pruned Shell-Stratified Quintic Dicke Rank Reduction at $k = 5$) {#thm-112}

*At fixed $k = 5$, every stabilizer decomposition $\mathbf{1}_{\Lambda_5} = \sum_{l=1}^M c_l s_l$ on $\mathbb{F}_2^n$ satisfies both of the following unconditional inequalities:*
1. **(At $e_{\mathrm{cut}} = 0$, $T_* = a_2 + 12 = O(\log n)$, Carry Degree $4 < 5$):**
   $$\binom{n}{5} \le |L| \cdot D_5(a_2 + 12) + h_{\mathcal{E}_2^{\mathrm{lo}, 3\text{-rem}}}(5) + h_{\mathcal{E}_2^{\ge 4, \mathrm{pruned}}}(5), \qquad D_5(a_2 + 12) = O(\log^2 n),$$
   *where all high-hull 3-cells ($\dim F_*(T, b) > a_2 + 12$), all tree-pivoted 3-cell branches and branch stars in $\mathcal{F}_{2,3}$, all overlaps inside $H_{\le 2}$, and all component-linked $\delta \ge 2$ Type $(2+2)$ 4-cells are eliminated from $\mathcal{E}_2$ at zero cost.*
2. **(At $e_{\mathrm{cut}} = 2$, $T_* = a_4 + 17 = O(\log n)$, Complete Mixed-Layer 3-Cell Extinction):**
   $$\binom{n}{5} \le |L| \cdot D_5(a_4 + 17) + h_{\mathcal{E}_4^{\mathrm{lo}, 3\text{-rem}}}(5) + h_{\mathcal{E}_4^{\ge 4, \mathrm{pruned}}}(5), \qquad D_5(a_4 + 17) = O(\log^2 n),$$
   *where in addition all 3-cells with $e_3 \le 2$ and **100% of mixed-layer pure 3-cells** (`S3083`) are eliminated at zero cost.*
3. **(Quintic Dicke Rank Consequence):**
   *If for $e_{\mathrm{cut}} \in \{0, 2\}$ and some constant $\delta > 0$, $h_{\mathcal{E}_{e_{\mathrm{cut}}+2}^{\mathrm{lo}, 3\text{-rem}}}(5) + h_{\mathcal{E}_{e_{\mathrm{cut}}+2}^{\ge 4, \mathrm{pruned}}}(5) \le (1 - \delta)\binom{n}{5}$, then*
   $$\chi(D^n_5) \ge |L| \ge \frac{\delta \binom{n}{5}}{D_5(T_*(e_{\mathrm{cut}}))} = \Omega_\delta\!\left(\frac{n^5}{\log^2 n}\right),$$
   *settling `S0045`, `S0622`, and `S0023`.*

*Proof.* Specialize Theorem 11.1 (`S3090`) to $k = 5$ at $e_{\mathrm{cut}} = 0$ (`S2671`) and $e_{\mathrm{cut}} = 2$ (`S2645`, `S3083`). $\blacksquare$

#### Theorem 11.3 (`S3092`: Pruned Shell-Stratified Cubic Dicke Rank Reduction at $k = 3$) {#thm-113}

*At fixed $k = 3$, with $T_*(0) = a_2 + 7$ ($D_3(a_2 + 7) = 1 + 3(a_2 + 5) = O(\log n)$) or $T_*(2) = a_4 + 10$ ($D_3(a_4 + 10) = 1 + 3(a_4 + 8) = O(\log n)$), every stabilizer decomposition $\mathbf{1}_{\Lambda_3} = \sum_{l=1}^M c_l s_l$ satisfies unconditionally:*
$$\binom{n}{3} \le |L| \cdot D_3\bigl(T_*(e_{\mathrm{cut}})\bigr) + h_{\mathcal{E}_{e_{\mathrm{cut}}+2}^{\mathrm{lo}, 3\text{-rem}}}(3) + h_{\mathcal{E}_{e_{\mathrm{cut}}+2}^{\ge 4, \mathrm{pruned}}}(3).$$
*Consequently, if $h_{\mathcal{E}_{e_{\mathrm{cut}}+2}^{\mathrm{lo}, 3\text{-rem}}}(3) + h_{\mathcal{E}_{e_{\mathrm{cut}}+2}^{\ge 4, \mathrm{pruned}}}(3) \le (1 - \delta)\binom{n}{3}$ for some constant $\delta > 0$, then $\chi(D^n_3) = \Omega_\delta(n^3 / \log n)$, settling `S0351`, `S0622`, and `S0023`.*

*Proof.* Specialize Theorem 11.1 (`S3090`) to $k = 3$ (`S2670`). $\blacksquare$

#### Theorem 11.4 (`S3093`: Pruned Shell-Stratified Septic Dicke Rank Reduction at $k = 7$ With Carry Degree $6 < 7$) {#thm-114}

*At fixed $k = 7$ and $e_{\mathrm{cut}} = 2$, the kept shallow depth is $e_{\mathrm{cut}} + 2 = 4$, whose $\mathbb{F}_2$-polynomial carry degree on every shallow high cell is $\le 4 + 2 = 6 < 7$ (`S3080(3)`), and with $T_*(2) = a_4 + 24 = O(\log n)$ ($D_7(a_4 + 24) = O(\log^3 n)$), every stabilizer decomposition $\mathbf{1}_{\Lambda_7} = \sum_{l=1}^M c_l s_l$ ($M = \chi(D^n_7)$) satisfies unconditionally:*
$$\binom{n}{7} \le |L| \cdot D_7(a_4 + 24) + h_{\mathcal{E}_4^{\mathrm{lo}, 3\text{-rem}}}(7) + h_{\mathcal{E}_4^{\ge 4, \mathrm{pruned}}}(7).$$
*Moreover, since $\bigl|\mathcal{E}_4^{\mathrm{lo}, 3\text{-rem}}\bigr|$ is covered by at most $\binom{M}{3}$ low-dimension affine hulls $F_*(T, b)$ of capacity $\le D_7(a_4 + 24) = O(\log^3 n)$, **even without using 2–3 forest collapse to bound the number of low 3-cells below $\binom{M}{3}$**, if $h_{\mathcal{E}_4^{\ge 4, \mathrm{pruned}}}(7) \le (1 - \delta)\binom{n}{7}$ for some constant $\delta > 0$, then*
$$\Bigl(M + \binom{M}{3}\Bigr) D_7(a_4 + 24) \ge \delta \binom{n}{7} = \Theta_\delta(n^7) \implies \chi(D^n_7) = M = \Omega_\delta\!\left(\frac{n^{7/3}}{\log n}\right) = \omega(n^{2 + 1/4}),$$
*which already exceeds quadratic $n^2$ and settles `S0622` and `S0023`!*

*Proof.* Specialize Theorem 11.1 (`S3090`) to $k = 7$ at $e_{\mathrm{cut}} = 2$. Since each $(T, b) \in \mathcal{H}_3^{\mathrm{rem}}$ with $\dim F_*(T, b) \le T_*(2)$ is uniquely determined by $T \in \binom{H_{\ge 3}}{3}$ and $b$ (with at most $2$ active branches per $T$, and at most $1$ when $c_{l_1} - c_{l_2} \notin \varpi^{-3} R$ by Theorem 3.1 (`S3082`)), $h_{\mathcal{E}_4^{\mathrm{lo}, 3\text{-rem}}}(7) \le 2\binom{M}{3} D_7(a_4 + 24)$. Substituting $h_{\mathcal{E}_4^{\ge 4, \mathrm{pruned}}}(7) \le (1 - \delta)\binom{n}{7}$ gives $(M + 2\binom{M}{3}) O(\log^3 n) \ge \delta\binom{n}{7} = \Theta(n^7)$, so $M = \Omega((n^7 / \log^3 n)^{1/3}) = \Omega(n^{7/3} / \log n)$. By `S0623`, this implies `S0622` and `S0023`. $\blacksquare$

---

## 12. Summary of Proposed Cards (`attacks/round31-argon/cards-40/`, `S3080`–`S3093`)

| Card ID | Kind | Status | Priority | Title |
| :--- | :--- | :--- | :--- | :--- |
| `S3080` | `theorem` | `proved` | `high` | Unified shifted-cutoff shell-stratified layer slicing and carry-degree threshold law at fixed k in {3, 5, 7} |
| `S3081` | `theorem` | `proved` | `high` | Universal four-branch phase and coefficient locking law on deep 3-cells outside Ov4 |
| `S3082` | `theorem` | `proved` | `high` | Cross-branch remainder locking and single-atom confinement of delta = 1 deep 3-cells |
| `S3083` | `theorem` | `proved` | `high` | Universal mixed-layer extinction and phase constancy for all pure 3-cells with e_3 >= 3 without leader co-locking |
| `S3084` | `theorem` | `proved` | `high` | Branch-star third-piece mutual coefficient collapse and dual leader-pair locking across shared third pieces |
| `S3085` | `theorem` | `proved` | `high` | Exact unit-pivot 3-cell shift identity and downward 2-3 forest component collapse with zero auxiliary flats |
| `S3086` | `theorem` | `proved` | `high` | Horizontal leader-component fusion and general triangular 2-3 hypergraph pivot elimination |
| `S3087` | `theorem` | `proved` | `high` | Universal rank-1 zero-crosstalk elimination of residual high-hull 3-cells upgrading S2802 |
| `S3088` | `theorem` | `proved` | `normal` | Exact four-atom partition of the shifted-cutoff shell-defect locus on leader-pair flats |
| `S3089` | `theorem` | `proved` | `high` | Exact pruning of component-linked Type (2+2), Type (2+1+1), and Type (4) 4-cells in E_{e_cut+2} |
| `S3090` | `theorem` | `proved` | `high` | Master pruned shifted-cutoff and 2-3 forest layer-slicing theorem for fixed k |
| `S3091` | `theorem` | `proved` | `high` | Pruned shell-stratified quintic Dicke stabilizer rank reduction at k = 5 |
| `S3092` | `theorem` | `proved` | `high` | Pruned shell-stratified cubic Dicke stabilizer rank reduction at k = 3 |
| `S3093` | `theorem` | `proved` | `high` | Pruned shell-stratified septic Dicke stabilizer rank reduction at k = 7 via cubic 3-cell ceiling |
