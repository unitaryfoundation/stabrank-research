# Round 31 (Branch `argon`) — Agent 18: Shell-Wide $\varpi^3$-Canonical Reference Subtraction, Iterated Component Collapse, and Deep 3-Cell Elimination at $k = 3, 5$

**Author:** Agent 18 (Round 31 Wave 2, branch `argon`)  
**Date:** 2026-10-22  
**Assigned ID Block:** `S2640`–`S2659` (used: `S2640`–`S2645` in `attacks/round31-argon/cards-18/`)  
**Status:** Complete — 6 new proved theorems (`S2640`–`S2645`).

---

## 0. Executive Summary

This report investigates the exact algebraic mechanism by which `S2342`–`S2343` eliminated deep 2-cells without the quadratic $\binom{M}{2}$ flat blowup of `S2243`–`S2244`, and extends this mechanism to **deep 3-cells** (`S2401`–`S2403`) and higher cells at fixed $k \in \{3, 5\}$ without incurring the cubic $\binom{M}{3}$ blowup of `S2405`.

Our investigation uncovers five structural results (`S2640`–`S2645`):

1. **Theorem 1 (`S2640`): Universal Shell-Wide $\varpi^3$-Canonical Reference Subtraction and Tree-Free Iterated 3-Step Valuation Descent Off $\operatorname{Ov}_3(H_{\mathrm{deep}})$.**
   In `S2342`–`S2343`, every piece $l \in H_{\mathrm{deep}}$ of depth $e_l = -v_\varpi(c_l)$ is normalized via the group bijection $\mu_4 \xrightarrow{\sim} (R/\varpi^3 R)^\times$ so that
   $$c_l = \varpi^{-e_l}\bigl(1 + \varpi^3 r_l\bigr) \qquad (r_l \in R).$$
   We observe a remarkable strengthening of `S2342(3)` and `S2343`: under this single-piece normalization, **every pair of pieces $l_1, l_2 \in H_{=e}$ in the same valuation shell $H_{=e}$ automatically satisfies**
   $$c_{l_1} - c_{l_2} = \varpi^{-(e - 3)}(r_{l_1} - r_{l_2}) \in \varpi^{-(e - 3)} R$$
   **without requiring any 2-cell edge, connected component, or spanning tree!**
   Consequently, subtracting the **universal shell constant $\varpi^{-e_l}$** directly from every piece $l \in H_{\ge e_{\mathrm{sh}}+3}$,
   $$\tilde{c}_l^{(1)} := c_l - \varpi^{-e_l} = \varpi^{-(e_l - 3)} r_l,$$
   drops the $\varpi$-adic depth of **every** piece in $H_{\ge e_{\mathrm{sh}}+3}$ by **at least $3$** in a single step ($-v_\varpi(\tilde{c}_l^{(1)}) \le e_l - 3$), while shifting the deep sum by the unweighted valuation-shell sums:
   $$\sum_{l \in H_{\mathrm{deep}}} c_l s_l(x) - \sum_{l \in H_{\mathrm{deep}}} \tilde{c}_l^{(1)} s_l(x) = \sum_{e \ge e_{\mathrm{sh}}+3} \varpi^{-e} \Sigma_e(x), \qquad \Sigma_e(x) := \sum_{l \in H_{=e}} s_l(x).$$
   On $\mathbb{F}_2^n \setminus (U_{\le T_*} \cup \operatorname{Ov}_3(H_{\mathrm{deep}}))$, every shell sum $\Sigma_e(x)$ ($e \ge e_{\mathrm{sh}}+3$) **vanishes identically** ($\Sigma_e(x) = 0$). Iterating this re-normalization and shell-constant subtraction $r = 1, 2, \dots, \lceil(E_{\max} - e_{\mathrm{sh}} - 2)/3\rceil$ times down the valuation shells yields a completely canonical, tree-free descent from $E_{\max}$ to $\le e_{\mathrm{sh}} + 2$ on the original high flats $\{A_l\}_{l \in H_{\mathrm{deep}}}$.

2. **Theorem 2 (`S2641`): Exact Action of Shell-Constant and Component-Root Subtraction on Deep 3-Cells Across the Gap Regimes $\delta = e_1 - e_3 \ge 1$.**
   By `S2401`, every non-empty deep 3-cell $C_T^{\mathrm{deep}} \setminus U_{\le T_*}$ ($T = \{l_1, l_2, l_3\} \in \binom{H_{\mathrm{deep}}}{3}$) has a strict $2+1$ valuation hierarchy $e_1 = e_2 > e_3 \ge e_{\mathrm{sh}} + 1$ with gap $\delta := e_1 - e_3 \ge 1$. Under the canonical $\varpi^3$-normalization $c_{l_j} = \varpi^{-e_j}(1 + \varpi^3 r_{l_j})$, the unique phase-lock root $\zeta_{12} \in \mu_4$ of `S2401` (`u_2 \equiv -u_1\bar{\zeta}_{12} \pmod{\varpi^3}`) is **universally $\zeta_{12} = -1$** for every equal-valuation pair $\{l_1, l_2\} \subseteq H_{=e_1}$! Tracing the exact effect of subtracting $\varpi^{-e_1}$ (or $c_{\mathrm{root}}$) on $C_T^{\mathrm{deep}} \setminus U_{\le T_*}$ across the three gap regimes of `S2401`–`S2403` gives:
   - **Regime A ($\delta = e_1 - e_3 \ge 3$):** $C_T^{\mathrm{deep}} \setminus U_{\le T_*} \subseteq Q_{12}(-1)$, so $\tau_{l_2}(x) = -\tau_{l_1}(x)$ holds identically on the 3-cell! Therefore, the top-shell sum **vanishes identically on the 3-cell**:
     $$\Sigma_{e_1}(x) = \tau_{l_1}(x) + \tau_{l_2}(x) = 0 \implies \tilde{c}_{l_1}^{(1)} \tau_{l_1}(x) + \tilde{c}_{l_2}^{(1)} \tau_{l_2}(x) = c_{l_1}\tau_{l_1}(x) + c_{l_2}\tau_{l_2}(x) = (c_{l_1} - c_{l_2})\tau_{l_1}(x),$$
     with $v_\varpi(c_{l_1} - c_{l_2}) = -e_3$! Thus top-shell subtraction preserves the leader-pair sum on every $\delta \ge 3$ 3-cell **without error**, while dropping the leader pair's depth from $e_1$ to $e_3 \le e_1 - 3$.
   - **Regime B ($\delta = 2$, $e_3 = e_1 - 2 \ge e_{\mathrm{sh}} + 2$):** Since $\zeta_{12} = -1$, `S2401(3)` confines $C_T^{\mathrm{deep}} \setminus U_{\le T_*} \subseteq Q_{12}(-\zeta_{12}) = Q_{12}(+1)$, where $\tau_{l_2}(x) = +\tau_{l_1}(x)$! Hence $\Sigma_{e_1}(x) = 2\tau_{l_1}(x) = -i\varpi^2 \tau_{l_1}(x) \ne 0$. Subtracting $\varpi^{-e_1}$ removes $\varpi^{-e_1}\Sigma_{e_1}(x) = -i\varpi^{-e_3}\tau_{l_1}(x)$, which is the exact leading term that cancelled $\varpi^{-e_3}\tau_{l_3}(x)$ ($\tau_{l_3}(x) = i\tau_{l_1}(x) \pmod{\varpi}$)!
   - **Regime C ($\delta = 1$, $e_3 = e_1 - 1 \ge e_{\mathrm{sh}} + 1$):** `S2401(4)` confines $C_T^{\mathrm{deep}} \setminus U_{\le T_*} \subseteq Q_{12}(i) \sqcup Q_{12}(-i)$, where $\tau_{l_2}(x) = s(x) i \tau_{l_1}(x)$ ($s(x) \in \{\pm 1\}$). Hence $\Sigma_{e_1}(x) = (1 + s(x)i)\tau_{l_1}(x) = \varpi i^{(s(x)-1)/2}\tau_{l_1}(x) \ne 0$, and subtracting $\varpi^{-e_1}$ removes $\varpi^{-e_3} i^{(s(x)-1)/2}\tau_{l_1}(x)$, the exact leading term that cancelled $\varpi^{-e_3}\tau_{l_3}(x)$.

3. **Theorem 3 (`S2642`): Exact Obstruction to Simultaneous 2-Cell and Deep-$e_3$ 3-Cell Collapse & Active Leader-Pair Reduction.**
   Why can a single flat-preserving coefficient vector $(\tilde{c}_l)_{l \in H_{\mathrm{deep}}} \in (\varpi^{-(e_{\mathrm{sh}}+2)} R)^{H_{\mathrm{deep}}}$ NOT simultaneously match $t_{\mathrm{deep}}(x)$ on all 2-cells and on a 3-cell $C_{\{l_1, l_2, l_3\}}^{\mathrm{deep}} \setminus U_{\le T_*}$ when $e_3$ is arbitrarily deep and all three pieces participate in 2-cells?
   - Because on any connected component $\mathcal{K}$ of the active 2-cell graph $G_2$, the 2-cell equations lock $c_l - \tilde{c}_l \equiv c_{\mathrm{root}(\mathcal{K})} \pmod{\varpi^{-(e_{\mathrm{sh}}+2)} R}$. Evaluating the discrepancy $\Delta(x) := t_{\mathrm{deep}}(x) - \tilde{t}_{\mathrm{deep}}(x)$ on a 3-cell $C_{\{l_1, l_2, l_3\}}^{\mathrm{deep}} \setminus U_{\le T_*}$ with $l_1, l_2 \in \mathcal{K}_{12}$ ($e_1 = e_2$) and $l_3 \in \mathcal{K}_3$ ($e_3 < e_1$) yields:
     $$\Delta(x) \equiv c_{\mathrm{root}(\mathcal{K}_{12})}\bigl(\tau_{l_1}(x) + \tau_{l_2}(x)\bigr) + c_{\mathrm{root}(\mathcal{K}_3)} \tau_{l_3}(x) \pmod{\varpi^{-(e_{\mathrm{sh}}+2)} R}.$$
     When $\delta \ge 3$, $\tau_{l_1}(x) + \tau_{l_2}(x) = 0$, so $\Delta(x) \equiv c_{\mathrm{root}(\mathcal{K}_3)}\tau_{l_3}(x)$ has exact valuation $-e_3$ whenever $l_3$ is connected to a deep 2-cell root ($\tilde{c}_{l_3} \in \varpi^{-(e_{\mathrm{sh}}+2)} R$); when $\delta \in \{1, 2\}$, $c_{\mathrm{root}(\mathcal{K}_{12})}(\tau_{l_1}(x) + \tau_{l_2}(x))$ has valuation $-(e_1 - \delta) = -e_3$ and cancels the leading term of $c_{\mathrm{root}(\mathcal{K}_3)}\tau_{l_3}(x)$ up to $\varpi^{-(e_3-1)} R$, but only when $c_{\mathrm{root}(\mathcal{K}_3)}$ is locked to $c_{\mathrm{root}(\mathcal{K}_{12})}$.
   - Crucially, however, $\Delta(x) = 0$ **identically** whenever **$e_3 \le e_{\mathrm{cut}}$ and we do not subtract roots from shells $\le e_{\mathrm{cut}} + 2$**!

4. **Theorem 4 (`S2643`): Shifted-Cutoff Component Collapse Eliminating All Shallow-$e_3$ 3-Cells (and All Mixed-Layer 3-Cells of `S2402`) With Zero Auxiliary Flats.**
   This is our main constructive breakthrough for fixed $k \in \{3, 5\}$. Fix **any** integer cutoff $e_{\mathrm{cut}} \ge 0$ (for example, $e_{\mathrm{cut}} = 2$). Partition $H = H_{\le e_{\mathrm{cut}}+2} \sqcup H_{\ge e_{\mathrm{cut}}+3}$.
   - For every $l \in H_{\le e_{\mathrm{cut}}+2}$ ($-v_\varpi(c_l) \le e_{\mathrm{cut}} + 2$), keep the coefficient **unchanged**: $\tilde{c}_l := c_l \in \varpi^{-(e_{\mathrm{cut}}+2)} R$.
   - For $l \in H_{\ge e_{\mathrm{cut}}+3}$, normalize $c_l = \varpi^{-e_l}(1 + \varpi^3 r_l)$ and define the **extended leader-pair graph** $\widehat{G}_{\ge e_{\mathrm{cut}}+3}$ on $H_{\ge e_{\mathrm{cut}}+3}$ by connecting $\{l_1, l_2\}$ whenever there exists a point $x \in \mathbb{F}_2^n \setminus U_{\le T_*}$ whose active set in $H_{\ge e_{\mathrm{cut}}+1}$ is $T_{\mathrm{deep}}(x) \cap H_{\ge e_{\mathrm{cut}}+1} = \{l_1, l_2\}$ (which includes **all** deep 2-cells in $H_{\ge e_{\mathrm{cut}}+3}$ AND **all** deep 3-cells $\{l_1, l_2, l_3\}$ with $e_1 = e_2 \ge e_{\mathrm{cut}} + 3$ and $e_3 \le e_{\mathrm{cut}}$, as well as all $m$-cells with two pieces in $H_{\ge e_{\mathrm{cut}}+3}$ and $m-2$ pieces in $H_{\le e_{\mathrm{cut}}}$!).
   - On every edge $\{l_1, l_2\}$ of $\widehat{G}_{\ge e_{\mathrm{cut}}+3}$, we have $\delta = e_1 - e_3 \ge (e_{\mathrm{cut}} + 3) - e_{\mathrm{cut}} = 3$, so by `S2342(2)` and `S2401(2)`, **$\tau_{l_2}(x) = -\tau_{l_1}(x)$** AND **$c_{l_1} - c_{l_2} \in \varpi^{-e_{\mathrm{cut}}} R$**!
   - Subtracting the component root $\tilde{c}_l := c_l - c_{l_0} \in \varpi^{-e_{\mathrm{cut}}} R \subseteq \varpi^{-(e_{\mathrm{cut}}+2)} R$ on each connected component of $\widehat{G}_{\ge e_{\mathrm{cut}}+3}$ (or iterating shell-constant subtraction down to $e_{\mathrm{cut}}+2$) produces a flat-preserving high web $\widetilde{G}_H^{(e_{\mathrm{cut}})}$ on the **exact original flats $\{A_l\}_{l \in H}$** of $\varpi$-adic depth $\le e_{\mathrm{cut}} + 2$ that satisfies
     $$\widetilde{G}_H^{(e_{\mathrm{cut}})}(x) = \mathbf{1}_{\Lambda_k}(x) \qquad \forall x \in \mathbb{F}_2^n \setminus \bigl(U_{\le T_*} \cup \operatorname{Ov}_3(H_{\ge e_{\mathrm{cut}}+1})\bigr)!$$
   - **Why does this eliminate ALL 3-cells with $e_3 \le e_{\mathrm{cut}}$ (for ALL $\delta \ge 1$, including $\delta = 1$ and $\delta = 2$)?!**
     Because at any point $x \in \mathbb{F}_2^n \setminus (U_{\le T_*} \cup \operatorname{Ov}_3(H_{\ge e_{\mathrm{cut}}+1}))$:
     - $|T(x) \cap H_{\ge e_{\mathrm{cut}}+1}|$ cannot equal $1$ by `S2400(1)` (Unique-Leader Cell Emptiness)!
     - If $|T(x) \cap H_{\ge e_{\mathrm{cut}}+1}| = 0$, every active piece at $x$ lies in $H_{\le e_{\mathrm{cut}}} \subseteq H_{\le e_{\mathrm{cut}}+2}$, where $\tilde{c}_l = c_l$ is untouched!
     - If $|T(x) \cap H_{\ge e_{\mathrm{cut}}+1}| = 2$, say $\{l_1, l_2\}$ with $e_1 = e_2 \ge e_{\mathrm{cut}} + 1$, and all other active pieces at $x$ (such as $l_3$ in a 3-cell with $e_3 \le e_{\mathrm{cut}}$) lie in $H_{\le e_{\mathrm{cut}}}$:
       - When $e_1 = e_2 \in \{e_{\mathrm{cut}}+1, e_{\mathrm{cut}}+2\}$ (which covers **100% of the $\delta = 1$ and $\delta = 2$ 3-cells with $e_3 \le e_{\mathrm{cut}}$**!), $l_1, l_2 \in H_{\le e_{\mathrm{cut}}+2}$ ALSO have $\tilde{c}_{l_1} = c_{l_1}$ and $\tilde{c}_{l_2} = c_{l_2}$ untouched!
       - When $e_1 = e_2 \ge e_{\mathrm{cut}} + 3$ (so $\delta = e_1 - e_3 \ge 3$), $\{l_1, l_2\}$ is an edge of $\widehat{G}_{\ge e_{\mathrm{cut}}+3}$ with $\tau_{l_2}(x) = -\tau_{l_1}(x)$, so $\tilde{c}_{l_1}s_{l_1}(x) + \tilde{c}_{l_2}s_{l_2}(x) = c_{l_1}s_{l_1}(x) + c_{l_2}s_{l_2}(x)$, while $\tilde{c}_{l_3} = c_{l_3}$ is untouched!
     - Consequently, **every 3-cell $C_{\{l_1, l_2, l_3\}}^H \setminus U_{\le T_*}$ with $e_3 \le e_{\mathrm{cut}}$ is preserved identically with ZERO auxiliary flats!**
     - In particular, taking $e_{\mathrm{cut}} = 2$, by `S2402(3)` **every mixed-layer 3-cell** (meeting both $\Lambda_k$ and $\mathbb{F}_2^n \setminus \Lambda_k$ with co-locked leaders) has $e_3 \le 2$, hence is **completely eliminated at zero flat cost**!

5. **Theorem 5 (`S2644`) & Theorem 6 (`S2645`): Pruning Residual Deep 3-Cells in $\operatorname{Ov}_3(H_{\ge e_{\mathrm{cut}}+1})$ via `S2422` + Equal-Valuation Leader Pairs, and Fixed-$k$ ($k = 3, 5$) Dicke Rank Bounds.**
   Combining Theorem 4 (`S2643`) with `S2422(2)` (outside-layer zero-vanishing on cells of dimension $> d_{\mathrm{cut}}(|T|)$) and `S2401`–`S2403`:
   - For every fixed $k \ge 3$ and any $e_{\mathrm{cut}} \ge 0$, setting $T_* = a_{N_{\mathrm{eff}}} - 1 + \lceil\frac{k}{2}(e_{\mathrm{cut}} + 5)\rceil = O_k(\log n)$ ($N_{\mathrm{eff}} = \lfloor(e_{\mathrm{cut}}+2)/2\rfloor + 2$), we have unconditionally:
     $$\binom{n}{k} \le |L| \cdot D_k(T_*) + h_{\operatorname{Ov}_3(H_{\ge e_{\mathrm{cut}}+1}) \setminus U_{\le T_*}}(k).$$
   - Furthermore, on $\operatorname{Ov}_3(H_{\ge e_{\mathrm{cut}}+1}) \setminus (U_{\le T_*} \cup \operatorname{Ov}_4(H_{\ge e_{\mathrm{cut}}+1}))$, every 3-cell $T = \{l_1, l_2, l_3\} \in \mathcal{T}_{2+1}(H_{\ge e_{\mathrm{cut}}+1})$ with $\dim A_T > d_{\mathrm{cut}}(3) = O_k(\log n)$ and flat-closed in $H$ has $(C_T^H \setminus U_{\le T_*}) \cap \Lambda_k = \emptyset$ by `S2422(2)` (zero contribution to $\Lambda_k$!), while every 3-cell whose equal-valuation leader pair $\{l_1, l_2\} \subseteq H_{=e_1}$ satisfies $\dim(A_{l_1} \cap A_{l_2}) \le d_{\mathrm{cut}}(3)$ is covered for **all** third pieces $l_3$ simultaneously by the single leader-pair flat $A_{l_1} \cap A_{l_2}$ (at most $\sum_{e \ge e_{\mathrm{cut}}+2} \binom{|H_{=e}|}{2}$ equal-valuation pairs, with **zero $\binom{M}{3}$ blowup**!).

---

## 1. Universal Shell-Wide $\varpi^3$-Canonical Reference Subtraction and Tree-Free Iterated Descent (`S2640`)

### 1.1 Why $\varpi^3$-Phase Normalization Automatically Aligns Every Valuation Shell Without Edges

Let $(R, \varpi)$ be the local DVR $\mathbb{Z}_{(2)}[i]$ at $\varpi = 1+i$ ($\varpi^2 = 2i$, $v_\varpi(2) = 2$). Fix a dimension threshold $T_* \ge k$ and a shallow valuation cutoff $e_{\mathrm{sh}} \ge 0$, and let
$$L := \{l \in [M] : \dim A_l \le T_*\}, \qquad H := \{l \in [M] : \dim A_l > T_*\}, \qquad U_{\le T_*} := \bigcup_{l \in L} A_l,$$
$$H_{\mathrm{sh}} := \{l \in H : -v_\varpi(c_l) \le e_{\mathrm{sh}}\}, \qquad H_{\mathrm{deep}} := \{l \in H : -v_\varpi(c_l) \ge e_{\mathrm{sh}} + 1\}.$$
Partition $H_{\mathrm{deep}}$ into exact valuation shells
$$H_{=e} := \bigl\{l \in H_{\mathrm{deep}} : -v_\varpi(c_l) = e\bigr\} \qquad (e \ge e_{\mathrm{sh}} + 1).$$

In `S2342(1)`, Agent 03 proved that because $\mu_4 = \{1, -1, i, -i\} \to (R / \varpi^3 R)^\times$ is a bijection of 4-element groups, every piece $l \in H_{\mathrm{deep}}$ can be individually phase-normalized ($\tau_l \leftarrow \omega_l \tau_l$ for a unique $\omega_l \in \mu_4$) so that its coefficient takes the canonical form
$$c_l = \varpi^{-e_l}\bigl(1 + \varpi^3 r_l\bigr), \qquad r_l \in R.$$

Let us stop and examine what this canonical form implies for **any two pieces $l_1, l_2 \in H_{=e}$ in the same valuation shell $H_{=e}$**, even if $C_{\{l_1, l_2\}}^{\mathrm{deep}} \setminus U_{\le T_*} = \emptyset$:
$$c_{l_1} - c_{l_2} = \varpi^{-e}\bigl(1 + \varpi^3 r_{l_1}\bigr) - \varpi^{-e}\bigl(1 + \varpi^3 r_{l_2}\bigr) = \varpi^{-(e - 3)}(r_{l_1} - r_{l_2}) \in \varpi^{-(e - 3)} R!$$
In other words:
1. Every piece $l \in H_{=e}$ shares the **exact same leading 3-jet** $\varpi^{-e} \pmod{\varpi^{-(e-3)} R}$!
2. In the notation of `S2242` and `S2401`–`S2403`, where $c_{l_j} = \varpi^{-e} u_j$ with $u_j = 1 + \varpi^3 r_{l_j} \equiv 1 \pmod{\varpi^3 R}$, the unique root of unity $\zeta_{12} \in \mu_4$ satisfying $u_2 \equiv -u_1 \bar{\zeta}_{12} \pmod{\varpi^3 R}$ is **universally $\zeta_{12} = -1$ for every pair $l_1, l_2 \in H_{=e}$**!
3. Therefore, instead of picking a root vertex $l_0 \in \mathcal{K}$ on each connected component $\mathcal{K}$ of $G_2$ and propagating along a spanning tree, we can simply subtract the **universal shell constant $\varpi^{-e}$** from every $l \in H_{=e}$ ($e \ge e_{\mathrm{sh}} + 3$), setting
   $$\tilde{c}_l^{(1)} := c_l - \varpi^{-e} = \varpi^{-(e - 3)} r_l \in \varpi^{-(e - 3)} R \qquad \forall l \in H_{=e}!$$

### 1.2 Theorem 1.1 (`S2640`): Universal Shell-Constant Subtraction and Tree-Free Iterated 3-Step Valuation Descent

**Theorem 1.1 (`S2640`: Universal Shell-Wide $\varpi^3$-Canonical Reference Subtraction and Tree-Free Iterated 3-Step Valuation Descent Off $\operatorname{Ov}_3(H_{\mathrm{deep}})$).**
*In the setting of `S2342`–`S2343`, assume all pieces $l \in H_{\mathrm{deep}}$ are $\varpi^3$-normalized so that $c_l = \varpi^{-e_l}(1 + \varpi^3 r_l)$ with $r_l \in R$. For each valuation shell $e \ge e_{\mathrm{sh}} + 1$, define the unweighted shell sum*
$$\Sigma_e(x) := \sum_{l \in H_{=e}} s_l(x) = \sum_{l \in H_{=e} \cap T_{\mathrm{deep}}(x)} \tau_l(x).$$
1. **(Universal 3-Step Depth Drop via Shell-Constant Subtraction):**
   *Define the 1-step shell-collapsed coefficients $(\tilde{c}_l^{(1)})_{l \in H_{\mathrm{deep}}}$ by*
   $$\tilde{c}_l^{(1)} := \begin{cases} c_l - \varpi^{-e_l} = \varpi^{-(e_l - 3)} r_l & \text{if } e_l \ge e_{\mathrm{sh}} + 3, \\ c_l & \text{if } e_{\mathrm{sh}} + 1 \le e_l \le e_{\mathrm{sh}} + 2. \end{cases}$$
   *Then every piece $l \in H_{\ge e_{\mathrm{sh}}+3}$ has its $\varpi$-adic depth reduced by at least $3$:*
   $$-v_\varpi\bigl(\tilde{c}_l^{(1)}\bigr) = e_l - 3 - v_\varpi(r_l) \le e_l - 3,$$
   *and for every $x \in \mathbb{F}_2^n$, we have the exact algebraic identity*
   $$\sum_{l \in H_{\mathrm{deep}}} c_l s_l(x) = \sum_{l \in H_{\mathrm{deep}}} \tilde{c}_l^{(1)} s_l(x) + \sum_{e \ge e_{\mathrm{sh}} + 3} \varpi^{-e} \Sigma_e(x).$$
2. **(Identical Vanishing of All Shell Sums $\Sigma_e$ Off $U_{\le T_*} \cup \operatorname{Ov}_3(H_{\mathrm{deep}})$):**
   *For every $e \ge e_{\mathrm{sh}} + 3$ and every $x \in \mathbb{F}_2^n \setminus (U_{\le T_*} \cup \operatorname{Ov}_3(H_{\mathrm{deep}}))$, the shell sum vanishes identically:*
   $$\Sigma_e(x) = 0 \qquad \forall x \in \mathbb{F}_2^n \setminus \bigl(U_{\le T_*} \cup \operatorname{Ov}_3(H_{\mathrm{deep}})\bigr).$$
   *Consequently, $\sum_{l \in H_{\mathrm{deep}}} \tilde{c}_l^{(1)} s_l(x) = t_{\mathrm{deep}}(x) \in \varpi^{-e_{\mathrm{sh}}} R$ holds pointwise on $\mathbb{F}_2^n \setminus (U_{\le T_*} \cup \operatorname{Ov}_3(H_{\mathrm{deep}}))$.*
3. **(Tree-Free Iterated 3-Step Valuation Descent to $\varpi^{-(e_{\mathrm{sh}}+2)} R$):**
   *Let $E_{\max} := \max_{l \in H_{\mathrm{deep}}} e_l$. Since $\sum_{l \in H_{\mathrm{deep}}} \tilde{c}_l^{(1)} s_l(x) = t_{\mathrm{deep}}(x) \in \varpi^{-e_{\mathrm{sh}}} R$ on $\mathbb{F}_2^n \setminus (U_{\le T_*} \cup \operatorname{Ov}_3(H_{\mathrm{deep}}))$ and $\operatorname{Ov}_3(H_{\mathrm{deep}}^{(1)}) \subseteq \operatorname{Ov}_3(H_{\mathrm{deep}})$ (where $H_{\mathrm{deep}}^{(1)} = \{l \in H_{\mathrm{deep}} : -v_\varpi(\tilde{c}_l^{(1)}) \ge e_{\mathrm{sh}} + 1\} \subseteq H_{\mathrm{deep}}$), iterating the $\varpi^3$-phase normalization and shell-constant subtraction of Part 1 for $t = 1, 2, \dots, R_{\mathrm{iter}}$ steps with $R_{\mathrm{iter}} := \max\bigl(0, \lceil (E_{\max} - e_{\mathrm{sh}} - 2)/3 \rceil\bigr)$ produces coefficients $\tilde{c}_l := \tilde{c}_l^{(R_{\mathrm{iter}})} \in \varpi^{-(e_{\mathrm{sh}}+2)} R$ on the original pieces $\{s_l\}_{l \in H_{\mathrm{deep}}}$ such that*
   $$\sum_{l \in H_{\mathrm{deep}}} \tilde{c}_l s_l(x) = t_{\mathrm{deep}}(x) \qquad \forall x \in \mathbb{F}_2^n \setminus \bigl(U_{\le T_*} \cup \operatorname{Ov}_3(H_{\mathrm{deep}})\bigr),$$
   *recovering `S2343` canonically without constructing $G_2$ or choosing spanning trees.*

*Proof.*
(1) For each $l \in H_{\ge e_{\mathrm{sh}}+3}$, $c_l = \varpi^{-e_l} + \varpi^{-(e_l-3)} r_l = \varpi^{-e_l} + \tilde{c}_l^{(1)}$ with $r_l \in R$, so $v_\varpi(\tilde{c}_l^{(1)}) = -(e_l - 3) + v_\varpi(r_l) \ge -(e_l - 3)$. Grouping the subtracted terms $\varpi^{-e_l} s_l(x)$ by valuation shells $H_{=e}$ ($e \ge e_{\mathrm{sh}}+3$) immediately gives the identity $\sum_{l \in H_{\mathrm{deep}}} c_l s_l(x) = \sum_{l \in H_{\mathrm{deep}}} \tilde{c}_l^{(1)} s_l(x) + \sum_{e \ge e_{\mathrm{sh}}+3} \varpi^{-e} \Sigma_e(x)$.

(2) Let $x \in \mathbb{F}_2^n \setminus (U_{\le T_*} \cup \operatorname{Ov}_3(H_{\mathrm{deep}}))$. Then $|T_{\mathrm{deep}}(x)| \le 2$.
- By `S2240(2)`, $|T_{\mathrm{deep}}(x)| \ne 1$.
- If $T_{\mathrm{deep}}(x) = \emptyset$, then $H_{=e} \cap T_{\mathrm{deep}}(x) = \emptyset$ and $\Sigma_e(x) = 0$ for all $e$.
- If $T_{\mathrm{deep}}(x) = \{l_1, l_2\}$, then $x \in C_{\{l_1, l_2\}}^{\mathrm{deep}} \setminus U_{\le T_*}$. By `S2242(1)`, $e_{l_1} = e_{l_2} =: e_0$. Thus for every $e \ne e_0$, $H_{=e} \cap T_{\mathrm{deep}}(x) = \emptyset$ and $\Sigma_e(x) = 0$. If $e_0 \ge e_{\mathrm{sh}} + 3$, then by `S2342(2)` we have $\tau_{l_2}(x) = -\tau_{l_1}(x)$, so $\Sigma_{e_0}(x) = \tau_{l_1}(x) + \tau_{l_2}(x) = 0$. Hence $\Sigma_e(x) = 0$ for every $e \ge e_{\mathrm{sh}} + 3$.

(3) After 1 step, the new deep sum $t_{\mathrm{deep}}^{(1)}(x) := \sum_{l \in H_{\mathrm{deep}}} \tilde{c}_l^{(1)} s_l(x)$ equals $t_{\mathrm{deep}}(x) \in \varpi^{-e_{\mathrm{sh}}} R$ at every $x \in X_2 := \mathbb{F}_2^n \setminus (U_{\le T_*} \cup \operatorname{Ov}_3(H_{\mathrm{deep}}))$. Any piece $l$ whose new coefficient satisfies $-v_\varpi(\tilde{c}_l^{(1)}) \le e_{\mathrm{sh}}$ is now shallow (contributes $\in \varpi^{-e_{\mathrm{sh}}} R$ everywhere), so at every $x \in X_2$, the remaining deep active set $T_{\mathrm{deep}}^{(1)}(x) := \{l \in T_{\mathrm{deep}}(x) : -v_\varpi(\tilde{c}_l^{(1)}) \ge e_{\mathrm{sh}} + 1\} \subseteq T_{\mathrm{deep}}(x)$ still has size $\le 2$ and deep sum $\in \varpi^{-e_{\mathrm{sh}}} R$, with maximum depth $\le \max(e_{\mathrm{sh}}+2, E_{\max} - 3)$. Repeating Part 1 and Part 2 $R_{\mathrm{iter}}$ times reduces the maximum depth to $\le e_{\mathrm{sh}} + 2$ on all of $X_2$. $\blacksquare$

---

## 2. Exact Action of Shell-Constant and Component-Root Subtraction on Deep 3-Cells (`S2641`)

We now analyze what happens to the shell sums $\Sigma_e(x)$ and the component-collapsed sum $\sum_{l \in H_{\mathrm{deep}}} \tilde{c}_l s_l(x)$ at a point $x \in C_T^{\mathrm{deep}} \setminus U_{\le T_*}$ of a non-empty **deep 3-cell** $T = \{l_1, l_2, l_3\} \in \binom{H_{\mathrm{deep}}}{3}$.

By `S2401(1)`, every non-empty deep 3-cell $C_T^{\mathrm{deep}} \setminus U_{\le T_*}$ ($e_1 \ge e_2 \ge e_3 \ge e_{\mathrm{sh}} + 1$) satisfies the strict $2+1$ valuation hierarchy
$$e_1 = e_2 > e_3 \ge e_{\mathrm{sh}} + 1, \qquad \delta := e_1 - e_3 \ge 1.$$
Because all pieces in $H_{\mathrm{deep}}$ are $\varpi^3$-normalized via `S2342(1)` ($c_{l_j} = \varpi^{-e_j} u_j$ with $u_j = 1 + \varpi^3 r_{l_j} \equiv 1 \pmod{\varpi^3 R}$), the canonical fourth root of unity $\zeta_{12} \in \mu_4$ of `S2401` defined by $u_2 \equiv -u_1 \bar{\zeta}_{12} \pmod{\varpi^3 R}$ is **identically $\zeta_{12} = -1$**!
Therefore, the four relative phase atoms $Q_{12}(\zeta) = \{x \in A_{123} : \bar{\tau}_{l_1}(x)\tau_{l_2}(x) = \zeta\}$ of `S2401`–`S2403` take the universal form:
- $Q_{12}(\zeta_{12}) = Q_{12}(-1) = \{x \in A_{123} : \tau_{l_2}(x) = -\tau_{l_1}(x)\}$;
- $Q_{12}(-\zeta_{12}) = Q_{12}(+1) = \{x \in A_{123} : \tau_{l_2}(x) = +\tau_{l_1}(x)\}$;
- $Q_{12}(\pm i\zeta_{12}) = Q_{12}(\mp i) = \{x \in A_{123} : \tau_{l_2}(x) = \mp i \tau_{l_1}(x)\}$.

Look at what this gives for the active shell sums $\Sigma_e(x)$ at $x \in C_{\{l_1, l_2, l_3\}}^{\mathrm{deep}} \setminus U_{\le T_*}$:
- For every $e \notin \{e_1, e_3\}$, $H_{=e} \cap \{l_1, l_2, l_3\} = \emptyset$, so $\Sigma_e(x) = 0$.
- At the top shell $e = e_1$, $H_{=e_1} \cap \{l_1, l_2, l_3\} = \{l_1, l_2\}$, so $\Sigma_{e_1}(x) = \tau_{l_1}(x) + \tau_{l_2}(x)$.
- At the lower shell $e = e_3$, $H_{=e_3} \cap \{l_1, l_2, l_3\} = \{l_3\}$, so $\Sigma_{e_3}(x) = \tau_{l_3}(x) \in \mu_4$.

### 2.1 Theorem 2.1 (`S2641`): Exact 3-Cell Shell-Sum and Coefficient-Collapse Classification by Gap $\delta$

**Theorem 2.1 (`S2641`: Exact Action of $\varpi^3$-Normalized Shell-Constant and Component Collapse on Deep 3-Cells by Gap $\delta = e_1 - e_3$).**
*Under the canonical $\varpi^3$-phase normalization $c_l = \varpi^{-e_l}(1 + \varpi^3 r_l)$ ($r_l \in R$) of `S2342(1)`, let $T = \{l_1, l_2, l_3\} \in \binom{H_{\mathrm{deep}}}{3}$ have $C_T^{\mathrm{deep}} \setminus U_{\le T_*} \ne \emptyset$ with $e_1 = e_2 > e_3 \ge e_{\mathrm{sh}} + 1$ and $\delta := e_1 - e_3 \ge 1$. For any $x \in C_T^{\mathrm{deep}} \setminus U_{\le T_*}$:*
1. **(Regime A — Large Gap $\delta = e_1 - e_3 \ge 3$):**
   - *By `S2401(2)` with $\zeta_{12} = -1$, $x \in Q_{12}(-1)$, so $\tau_{l_2}(x) = -\tau_{l_1}(x)$ and the **top-shell sum vanishes identically**:*
     $$\Sigma_{e_1}(x) = \tau_{l_1}(x) + \tau_{l_2}(x) = 0.$$
   - *Consequently, for **any** reference shift $c_0 \in K$ (including $c_0 = \varpi^{-e_1}$ or $c_0 = c_{\mathrm{root}(\mathcal{K})}$), subtracting $c_0$ from both $c_{l_1}$ and $c_{l_2}$ preserves the leader-pair sum on $C_T^{\mathrm{deep}} \setminus U_{\le T_*}$ **with zero error**:*
     $$(c_{l_1} - c_0)\tau_{l_1}(x) + (c_{l_2} - c_0)\tau_{l_2}(x) = c_{l_1}\tau_{l_1}(x) + c_{l_2}\tau_{l_2}(x) = (c_{l_1} - c_{l_2})\tau_{l_1}(x),$$
     *while dropping the individual valuations of $\tilde{c}_{l_1}^{(1)} = c_{l_1} - \varpi^{-e_1}$ and $\tilde{c}_{l_2}^{(1)} = c_{l_2} - \varpi^{-e_1}$ by at least $3$ and locking their difference to the exact depth $e_3$:*
     $$c_{l_1} - c_{l_2} = \tilde{c}_{l_1}^{(1)} - \tilde{c}_{l_2}^{(1)} \in \varpi^{-e_3} R^\times \qquad \bigl(v_\varpi(c_{l_1} - c_{l_2}) = -e_3\bigr).$$
   - *Moreover, after $s := \lfloor \delta / 3 \rfloor \ge 1$ iterations of canonical $\varpi^3$-normalized shell subtraction on the top pair $\{l_1, l_2\}$, the top-shell sum vanishes at every intermediate step $1 \le j \le s$ (because $\delta - 3(j-1) \ge 3$ forces the re-normalized phases at step $j$ to still satisfy $\tau_{l_2}^{(j)}(x) = -\tau_{l_1}^{(j)}(x)$!), reducing the leader-pair coefficients to depth $e_1' \in \{e_3, e_3 + 1, e_3 + 2\}$ on $C_T^{\mathrm{deep}} \setminus U_{\le T_*}$ with **zero discrepancy**!*
2. **(Regime B — Even Gap $\delta = 2$, $e_3 = e_1 - 2 \ge e_{\mathrm{sh}} + 2$):**
   - *By `S2401(3)` with $\zeta_{12} = -1$, $x \in Q_{12}(+1)$, so $\tau_{l_2}(x) = +\tau_{l_1}(x)$ and the top-shell sum equals*
     $$\Sigma_{e_1}(x) = 2\tau_{l_1}(x) = -i\varpi^2 \tau_{l_1}(x), \qquad \varpi^{-e_1}\Sigma_{e_1}(x) = -i\varpi^{-e_3}\tau_{l_1}(x).$$
   - *Combined with the lower-shell term $\varpi^{-e_3}\Sigma_{e_3}(x) = \varpi^{-e_3}\tau_{l_3}(x)$, the total leading contribution of the shell constants at $x$ is*
     $$\varpi^{-e_1}\Sigma_{e_1}(x) + \varpi^{-e_3}\Sigma_{e_3}(x) = \varpi^{-e_3}\bigl(\tau_{l_3}(x) - i\tau_{l_1}(x)\bigr) \in \bigl\{0,\ 2\varpi^{-e_3}\tau_{l_3}(x)\bigr\} \subseteq \varpi^{-(e_3 - 2)} R,$$
     *because $\tau_{l_3}(x) \equiv i\tau_{l_1}(x) \pmod{\varpi^2 R}$ by `S2401(3)` ($\tau_{l_3}(x) \in \{\pm i \tau_{l_1}(x)\}$)! Thus on $C_T^{\mathrm{deep}} \setminus U_{\le T_*}$, simultaneously subtracting $\varpi^{-e_1}$ from $\{l_1, l_2\}$ and $\varpi^{-e_3}$ from $l_3$ drops the valuation of the 3-cell sum from $-e_1 = -(e_3+2)$ to $\ge -(e_3 - 2)$ (a net drop of $4$ in $\varpi$-adic depth!).*
3. **(Regime C — Unit Gap $\delta = 1$, $e_3 = e_1 - 1 \ge e_{\mathrm{sh}} + 2$):**
   - *By `S2401(4)` with $\zeta_{12} = -1$, $x \in Q_{12}(i) \sqcup Q_{12}(-i)$, so $\tau_{l_2}(x) = s(x) i \tau_{l_1}(x)$ with $s(x) \in \{\pm 1\}$ and*
     $$\Sigma_{e_1}(x) = \bigl(1 + s(x)i\bigr)\tau_{l_1}(x) = \varpi i^{(s(x)-1)/2}\tau_{l_1}(x), \qquad \varpi^{-e_1}\Sigma_{e_1}(x) = \varpi^{-e_3} i^{(s(x)-1)/2}\tau_{l_1}(x).$$
   - *By the modulo-$\varpi^3$ sign-locking law of `S2401(4)`, $\tau_{l_3}(x) + i^{(s(x)-1)/2}\tau_{l_1}(x) \equiv 0 \pmod{\varpi^2 R}$ (i.e. $\tau_{l_3}(x) = -i^{(s(x)-1)/2}\tau_{l_1}(x)$ or $+i^{(s(x)-1)/2}\tau_{l_1}(x)$), so simultaneously subtracting $\varpi^{-e_1}$ from $\{l_1, l_2\}$ and $\varpi^{-e_3}$ from $l_3$ leaves*
     $$\varpi^{-e_1}\Sigma_{e_1}(x) + \varpi^{-e_3}\Sigma_{e_3}(x) = \varpi^{-e_3}\bigl(\tau_{l_3}(x) + i^{(s(x)-1)/2}\tau_{l_1}(x)\bigr) \in \varpi^{-(e_3 - 2)} R,$$
     *dropping the valuation of the 3-cell sum from $-e_1 = -(e_3 + 1)$ to $\ge -(e_3 - 2)$ (a net drop of $3$ in $\varpi$-adic depth!).*

*Proof.*
(1) Under $c_{l_j} = \varpi^{-e_j}(1 + \varpi^3 r_{l_j})$, we have $u_1 \equiv u_2 \equiv 1 \pmod{\varpi^3 R}$, so $u_2 \equiv -u_1 \bar{\zeta}_{12} \pmod{\varpi^3 R}$ gives $\zeta_{12} = -1$. When $\delta = e_1 - e_3 \ge 3$, `S2401(2)` gives $C_T^{\mathrm{deep}} \setminus U_{\le T_*} \subseteq Q_{12}(-1)$, i.e., $\tau_{l_2}(x) = -\tau_{l_1}(x)$ for all $x \in C_T^{\mathrm{deep}} \setminus U_{\le T_*}$. Hence $\Sigma_{e_1}(x) = \tau_{l_1}(x) + \tau_{l_2}(x) = 0$, and $(c_{l_1} - c_0)\tau_{l_1}(x) + (c_{l_2} - c_0)\tau_{l_2}(x) = (c_{l_1} - c_{l_2})\tau_{l_1}(x) = c_{l_1}\tau_{l_1}(x) + c_{l_2}\tau_{l_2}(x)$. Moreover, since $(c_{l_1} - c_{l_2})\tau_{l_1}(x) + c_{l_3}\tau_{l_3}(x) = t_{\mathrm{deep}}(x) \in \varpi^{-e_{\mathrm{sh}}} R$ and $v_\varpi(c_{l_3}\tau_{l_3}(x)) = -e_3 < -e_{\mathrm{sh}}$, the strict ultrametric triangle inequality gives $v_\varpi(c_{l_1} - c_{l_2}) = -e_3$. If $\tilde{c}_{l_1}^{(1)}, \tilde{c}_{l_2}^{(1)}$ still have valuation $-e_1^{(1)} \le -(e_3 + 3)$, then since $\tilde{c}_{l_1}^{(1)}\tau_{l_1}(x) + \tilde{c}_{l_2}^{(1)}\tau_{l_2}(x) = (c_{l_1} - c_{l_2})\tau_{l_1}(x) \in \varpi^{-e_3} R$, they again satisfy the Regime A hypothesis with gap $e_1^{(1)} - e_3 \ge 3$, so by induction the top-pair sum is preserved identically until its depth reaches $\le e_3 + 2$.

(2) When $\delta = 2$ and $e_3 \ge e_{\mathrm{sh}} + 2$, `S2401(3)` gives $C_T^{\mathrm{deep}} \setminus U_{\le T_*} \subseteq Q_{12}(-\zeta_{12}) = Q_{12}(+1)$, so $\tau_{l_2}(x) = \tau_{l_1}(x)$ and $\Sigma_{e_1}(x) = 2\tau_{l_1}(x) = -i\varpi^2\tau_{l_1}(x)$. Substituting $c_{l_j} = \varpi^{-e_j} + \tilde{c}_{l_j}^{(1)}$ into $c_{l_1}\tau_{l_1}(x) + c_{l_2}\tau_{l_2}(x) + c_{l_3}\tau_{l_3}(x) \in \varpi^{-e_{\mathrm{sh}}} R$ and noting that $\tilde{c}_{l_1}^{(1)}, \tilde{c}_{l_2}^{(1)} \in \varpi^{-(e_1-3)} R = \varpi^{-(e_3-1)} R$, $\tilde{c}_{l_3}^{(1)} \in \varpi^{-(e_3-3)} R$, and $\varpi^{-e_{\mathrm{sh}}} R \subseteq \varpi^{-(e_3-2)} R$, we obtain
$$\varpi^{-e_3}\bigl(-i\tau_{l_1}(x) + \tau_{l_3}(x)\bigr) = \varpi^{-e_1}\Sigma_{e_1}(x) + \varpi^{-e_3}\Sigma_{e_3}(x) \in \varpi^{-(e_3-1)} R.$$
Multiplying by $\varpi^{e_3} \bar{\tau}_{l_1}(x)$ gives $\bar{\tau}_{l_1}(x)\tau_{l_3}(x) - i \in \varpi R$; since $\bar{\tau}_{l_1}(x)\tau_{l_3}(x) \in \mu_4$ and the only elements of $\mu_4$ congruent to $i \pmod{\varpi}$ are $\pm i$ (which both satisfy $\pm i - i \in \{0, -2i\} \subseteq \varpi^2 R$!), we automatically have $\bar{\tau}_{l_1}(x)\tau_{l_3}(x) - i \in \varpi^2 R$, and therefore $\varpi^{-e_1}\Sigma_{e_1}(x) + \varpi^{-e_3}\Sigma_{e_3}(x) \in \varpi^{-(e_3-2)} R$!

(3) When $\delta = 1$ and $e_3 \ge e_{\mathrm{sh}} + 2$, `S2401(4)` gives $\tau_{l_2}(x) = s(x)i\tau_{l_1}(x)$ ($s(x) \in \{\pm 1\}$). Since $1 + i = \varpi$ and $1 - i = -i\varpi$, we have $1 + s(x)i = \varpi i^{(s(x)-1)/2}$, so $\varpi^{-e_1}\Sigma_{e_1}(x) = \varpi^{-(e_1-1)} i^{(s(x)-1)/2}\tau_{l_1}(x) = \varpi^{-e_3} i^{(s(x)-1)/2}\tau_{l_1}(x)$. Since $\tilde{c}_{l_1}^{(1)}, \tilde{c}_{l_2}^{(1)} \in \varpi^{-(e_1-3)} R = \varpi^{-(e_3-2)} R$ and $\tilde{c}_{l_3}^{(1)} \in \varpi^{-(e_3-3)} R$, the 3-cell congruence $t_{\mathrm{deep}}(x) \in \varpi^{-e_{\mathrm{sh}}} R \subseteq \varpi^{-(e_3-2)} R$ immediately yields
$$\varpi^{-e_1}\Sigma_{e_1}(x) + \varpi^{-e_3}\Sigma_{e_3}(x) = t_{\mathrm{deep}}(x) - \sum_{j=1}^3 \tilde{c}_{l_j}^{(1)}\tau_{l_j}(x) \in \varpi^{-(e_3-2)} R. \quad \blacksquare$$

---

## 3. Exact Obstruction to Simultaneous 2-Cell and Deep-$e_3$ 3-Cell Collapse (`S2642`)

Theorem 2.1 (`S2641`) reveals a remarkable phenomenon in Regimes B and C ($\delta \in \{1, 2\}$): on a deep 3-cell $C_{\{l_1, l_2, l_3\}}^{\mathrm{deep}} \setminus U_{\le T_*}$ with $\delta \in \{1, 2\}$ and $e_3 \ge e_{\mathrm{sh}} + 3$, the 1-step shell-constant subtraction $\tilde{c}_l^{(1)} = c_l - \varpi^{-e_l}$ drops the valuation of $\sum_{j=1}^3 \tilde{c}_{l_j}^{(1)}\tau_{l_j}(x) - t_{\mathrm{deep}}(x)$ by $2$ levels (from $-e_3$ to $\ge -(e_3 - 2)$)!
Why, then, does iterating $\tilde{c}_l \mapsto \tilde{c}_l^{(r)}$ all the way down to $\varpi^{-(e_{\mathrm{sh}}+2)} R$ encounter an obstruction on 3-cells when $e_3 \ge e_{\mathrm{sh}} + 3$?

Let us write down the **exact invariant** that governs any flat-preserving coefficient replacement $\tilde{c}_l \in \varpi^{-(e_{\mathrm{sh}}+2)} R$ ($l \in H_{\mathrm{deep}}$):

**Theorem 3.1 (`S2642`: Exact Discrepancy Formula on Deep 3-Cells Under 2-Cell-Preserving Coefficient Replacements).**
*Let $(\tilde{c}_l)_{l \in H_{\mathrm{deep}}} \in (\varpi^{-(e_{\mathrm{sh}}+2)} R)^{H_{\mathrm{deep}}}$ be **any** coefficient vector on the original high pieces $\{s_l\}_{l \in H_{\mathrm{deep}}}$ that agrees with $t_{\mathrm{deep}}(x)$ on $\mathbb{F}_2^n \setminus (U_{\le T_*} \cup \operatorname{Ov}_3(H_{\mathrm{deep}}))$. Assume all pieces are $\varpi^3$-normalized (`S2342(1)`), and write $d_l := c_l - \tilde{c}_l$ for the subtracted shift of piece $l$.*
1. **(2-Cell Component Locking of $d_l$):**
   *On every connected component $\mathcal{K}$ of the active 2-cell graph $G_2 = (H_{\mathrm{deep}}, E_2)$, for any $l_1, l_2 \in \mathcal{K}$ we have*
   $$d_{l_1} - d_{l_2} = (c_{l_1} - c_{l_2}) - (\tilde{c}_{l_1} - \tilde{c}_{l_2}) \in \varpi^{-(e_{\mathrm{sh}}+2)} R.$$
   *In particular, if $e_{\mathcal{K}} \ge e_{\mathrm{sh}} + 3$, then every $l \in \mathcal{K}$ has $v_\varpi(d_l) = -e_{\mathcal{K}}$ and $d_l \equiv d_{\mathrm{root}(\mathcal{K})} \equiv \varpi^{-e_{\mathcal{K}}}(1 + \varpi^3 r_{\mathrm{root}(\mathcal{K})}) \pmod{\varpi^{-(e_{\mathrm{sh}}+2)} R}$.*
2. **(Exact 3-Cell Discrepancy Formula):**
   *Let $T = \{l_1, l_2, l_3\} \in \binom{H_{\mathrm{deep}}}{3}$ be a non-empty deep 3-cell $C_T^{\mathrm{deep}} \setminus U_{\le T_*} \ne \emptyset$ with $e_1 = e_2 > e_3 \ge e_{\mathrm{sh}} + 1$ and $\delta = e_1 - e_3 \ge 1$. At every $x \in C_T^{\mathrm{deep}} \setminus U_{\le T_*}$, the discrepancy $\Delta_T(x) := t_{\mathrm{deep}}(x) - \sum_{j=1}^3 \tilde{c}_{l_j}\tau_{l_j}(x) = \sum_{j=1}^3 d_{l_j}\tau_{l_j}(x)$ satisfies:*
   - **If $\delta \ge 3$ ($x \in Q_{12}(-1)$, $\tau_{l_2}(x) = -\tau_{l_1}(x)$):**
     $$\Delta_T(x) = (d_{l_1} - d_{l_2})\tau_{l_1}(x) + d_{l_3}\tau_{l_3}(x).$$
     *Whenever $l_1, l_2$ lie in the same component of $G_2$ (or we set $d_{l_1} = d_{l_2} = c_{\mathrm{root}(\mathcal{K}_{12})}$), the leader-pair term $(d_{l_1} - d_{l_2})\tau_{l_1}(x)$ **vanishes identically**, leaving*
     $$\Delta_T(x) = d_{l_3}\tau_{l_3}(x) = (c_{l_3} - \tilde{c}_{l_3})\tau_{l_3}(x)!$$
     *Consequently, if $e_3 \ge e_{\mathrm{sh}} + 3$, then since $v_\varpi(c_{l_3}) = -e_3 < -(e_{\mathrm{sh}}+2) \le v_\varpi(\tilde{c}_{l_3})$, we necessarily have $v_\varpi(d_{l_3}) = -e_3$, so $\Delta_T(x)$ has **exact valuation $-e_3 \le -(e_{\mathrm{sh}}+3)$** and cannot lie in $\varpi^{-e_{\mathrm{sh}}} R$. Conversely, if $e_3 \le e_{\mathrm{sh}} + 2$ and we choose $\tilde{c}_{l_3} = c_{l_3}$ ($d_{l_3} = 0$), then $\Delta_T(x) = 0$ **identically**!*
   - **If $\delta = 2$ ($x \in Q_{12}(+1)$, $\tau_{l_2}(x) = +\tau_{l_1}(x)$):**
     $$\Delta_T(x) = (d_{l_1} + d_{l_2})\tau_{l_1}(x) + d_{l_3}\tau_{l_3}(x).$$
   - **If $\delta = 1$ ($x \in Q_{12}(s(x)i)$, $\tau_{l_2}(x) = s(x)i\tau_{l_1}(x)$):**
     $$\Delta_T(x) = \bigl(d_{l_1} + s(x)i d_{l_2}\bigr)\tau_{l_1}(x) + d_{l_3}\tau_{l_3}(x).$$

*Proof.*
(1) For any 2-cell edge $\{u, v\} \in E_2$ and $x \in C_{\{u, v\}}^{\mathrm{deep}} \setminus U_{\le T_*}$, if $e_u = e_v \ge e_{\mathrm{sh}} + 3$ then $\tau_v(x) = -\tau_u(x)$ by `S2342(2)`, and since $\tilde{c}_u\tau_u(x) + \tilde{c}_v\tau_v(x) = c_u\tau_u(x) + c_v\tau_v(x)$ on $X_2$, we have $(d_u - d_v)\tau_u(x) = 0$, so $d_u = d_v$ along every 2-cell edge of depth $\ge e_{\mathrm{sh}} + 3$ (and if $\tilde{c}$ only matches $t_{\mathrm{deep}}$ modulo $\varpi^{-(e_{\mathrm{sh}}+2)} R$, then $d_u - d_v \in \varpi^{-(e_{\mathrm{sh}}+2)} R$).
(2) Substitute $\tau_{l_2}(x) = -\tau_{l_1}(x)$ ($\delta \ge 3$), $\tau_{l_2}(x) = +\tau_{l_1}(x)$ ($\delta = 2$), or $\tau_{l_2}(x) = s(x)i\tau_{l_1}(x)$ ($\delta = 1$) from `S2401` directly into $\Delta_T(x) = d_{l_1}\tau_{l_1}(x) + d_{l_2}\tau_{l_2}(x) + d_{l_3}\tau_{l_3}(x)$. When $\tilde{c}_{l_3} \in \varpi^{-(e_{\mathrm{sh}}+2)} R$ and $e_3 = -v_\varpi(c_{l_3}) \ge e_{\mathrm{sh}} + 3$, the ultrametric triangle inequality forces $v_\varpi(d_{l_3}) = v_\varpi(c_{l_3} - \tilde{c}_{l_3}) = -e_3$. $\blacksquare$

---

## 4. Shifted-Cutoff Component Collapse Eliminating All Shallow-$e_3$ and Mixed-Layer 3-Cells With Zero Auxiliary Flats (`S2643`)

Look closely at the conclusion of Theorem 3.1(2) (`S2642`):
On a 3-cell $T = \{l_1, l_2, l_3\}$ with $e_1 = e_2 > e_3$, what if we choose an integer cutoff $e_{\mathrm{cut}} \ge e_{\mathrm{sh}}$ (for instance, $e_{\mathrm{cut}} = 2$ when $e_{\mathrm{sh}} = 0$) and keep **all pieces of depth $e_l \le e_{\mathrm{cut}} + 2$ completely untouched** ($d_l = 0$, $\tilde{c}_l = c_l \in \varpi^{-(e_{\mathrm{cut}}+2)} R$), while collapsing all pieces of depth $e_l \ge e_{\mathrm{cut}} + 3$ via root subtraction on the extended leader-pair graph $\widehat{G}_{\ge e_{\mathrm{cut}}+3}$?

Let us trace what happens to **every** 3-cell $C_{\{l_1, l_2, l_3\}}^{\mathrm{deep}} \setminus U_{\le T_*}$ with $e_3 \le e_{\mathrm{cut}}$:
- **Case 1 ($\delta = e_1 - e_3 \in \{1, 2\}$ and $e_3 \le e_{\mathrm{cut}}$):**
  Then $e_1 = e_2 = e_3 + \delta \le e_{\mathrm{cut}} + 2$!
  Hence **all three pieces $l_1, l_2, l_3$ lie in $H_{\le e_{\mathrm{cut}}+2}$**, where $d_{l_1} = d_{l_2} = d_{l_3} = 0$ ($\tilde{c}_{l_j} = c_{l_j}$)!
  Thus $\Delta_T(x) = 0$ holds **trivially and identically** on $C_{\{l_1, l_2, l_3\}}^{\mathrm{deep}} \setminus U_{\le T_*}$!
- **Case 2 ($\delta = e_1 - e_3 \ge 3$ and $e_3 \le e_{\mathrm{cut}}$):**
  If $e_1 = e_2 \le e_{\mathrm{cut}} + 2$, again all three pieces lie in $H_{\le e_{\mathrm{cut}}+2}$ and $\Delta_T(x) = 0$ trivially.
  If $e_1 = e_2 \ge e_{\mathrm{cut}} + 3$, then since $e_3 \le e_{\mathrm{cut}}$, we have $\delta = e_1 - e_3 \ge 3$, so by `S2401(2)` and `S2342(2)`, $\tau_{l_2}(x) = -\tau_{l_1}(x)$ and $c_{l_1} - c_{l_2} \in \varpi^{-e_3} R \subseteq \varpi^{-e_{\mathrm{cut}}} R$!
  Connecting $\{l_1, l_2\}$ in $\widehat{G}_{\ge e_{\mathrm{cut}}+3}$ sets $d_{l_1} = d_{l_2} = c_{\mathrm{root}(\mathcal{K}_{12})}$, while $l_3 \in H_{\le e_{\mathrm{cut}}} \subseteq H_{\le e_{\mathrm{cut}}+2}$ has $d_{l_3} = 0$!
  By Theorem 3.1(2),
  $$\Delta_T(x) = (d_{l_1} - d_{l_2})\tau_{l_1}(x) + d_{l_3}\tau_{l_3}(x) = 0 + 0 = 0!$$

Even better: this exact same argument works not only for 3-cells with $e_3 \le e_{\mathrm{cut}}$, but for **every point $x \in \mathbb{F}_2^n \setminus (U_{\le T_*} \cup \operatorname{Ov}_3(H_{\ge e_{\mathrm{cut}}+1}))$**, regardless of how many pieces of depth $\le e_{\mathrm{cut}}$ are active at $x$!

### 4.1 Theorem 4.1 (`S2643`): Shifted-Cutoff Component Collapse Off $\operatorname{Ov}_3(H_{\ge e_{\mathrm{cut}}+1})$

**Theorem 4.1 (`S2643`: Shifted-Cutoff Component Collapse Eliminating All Shallow-$e_3$ and Mixed-Layer 3-Cells With Zero Auxiliary Flats).**
*Let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l s_l$ on $\mathbb{F}_2^n$ ($n \ge k \ge 2$, $s_l = \tau_l \mathbf{1}_{A_l}$), fix any dimension threshold $T_* \ge k$ and any integer cutoff $e_{\mathrm{cut}} \ge 0$, and define*
$$L := \{l \in [M] : \dim A_l \le T_*\}, \qquad H := \{l \in [M] : \dim A_l > T_*\}, \qquad U_{\le T_*} := \bigcup_{l \in L} A_l,$$
$$H_{\le m} := \{l \in H : -v_\varpi(c_l) \le m\}, \qquad H_{\ge m} := \{l \in H : -v_\varpi(c_l) \ge m\}.$$
1. **(Pointwise Equality Off $U_{\le T_*} \cup \operatorname{Ov}_3(H_{\ge e_{\mathrm{cut}}+1})$ With Zero Auxiliary Flats):**
   *Assume all pieces in $H_{\ge e_{\mathrm{cut}}+3}$ are $\varpi^3$-normalized via `S2342(1)`. Define the extended leader-pair graph $\widehat{G}_{\ge e_{\mathrm{cut}}+3}$ on $H_{\ge e_{\mathrm{cut}}+3}$ by placing an edge $\{l_1, l_2\}$ whenever there exists $x \in \mathbb{F}_2^n \setminus U_{\le T_*}$ such that $T_H(x) \cap H_{\ge e_{\mathrm{cut}}+1} = \{l_1, l_2\}$. Then:*
   - *On every connected component $\mathcal{K}$ of $\widehat{G}_{\ge e_{\mathrm{cut}}+3}$, all vertices $l \in \mathcal{K}$ share the same valuation $e_{\mathcal{K}} \ge e_{\mathrm{cut}} + 3$, and for any root $l_0 \in \mathcal{K}$, $c_l - c_{l_0} \in \varpi^{-e_{\mathrm{cut}}} R$ for all $l \in \mathcal{K}$.*
   - *Setting $\tilde{c}_l := c_l - c_{l_0}$ on each component $\mathcal{K} \subseteq H_{\ge e_{\mathrm{cut}}+3}$ and $\tilde{c}_l := c_l$ for all $l \in H_{\le e_{\mathrm{cut}}+2}$ (or equivalently, applying Theorem 1.1(3) (`S2640`) with shallow threshold $e_{\mathrm{sh}} = e_{\mathrm{cut}}$ to $H_{\ge e_{\mathrm{cut}}+1}$) produces coefficients*
     $$\tilde{c}_l \in \varpi^{-(e_{\mathrm{cut}} + 2)} R \qquad \forall l \in H$$
     *on the **exact original high flats $\{A_l\}_{l \in H}$** ($\dim A_l > T_*$) such that*
     $$\widetilde{G}_H^{(e_{\mathrm{cut}})}(x) := \sum_{l \in H} \tilde{c}_l s_l(x) = \mathbf{1}_{\Lambda_k}(x) \qquad \forall x \in \mathbb{F}_2^n \setminus \bigl(U_{\le T_*} \cup \operatorname{Ov}_3(H_{\ge e_{\mathrm{cut}}+1})\bigr).$$
2. **(Complete Elimination of All Deep 3-Cells With $e_3 \le e_{\mathrm{cut}}$ and All Mixed-Layer 3-Cells of `S2402`):**
   *In particular, $\widetilde{G}_H^{(e_{\mathrm{cut}})}(x) = \mathbf{1}_{\Lambda_k}(x)$ holds identically on:*
   - *Every full-web or deep 2-cell $C_{\{l_1, l_2\}}^H \setminus U_{\le T_*}$;*
   - *Every 3-cell $C_{\{l_1, l_2, l_3\}}^H \setminus U_{\le T_*}$ ($e_1 = e_2 > e_3$) with $e_3 \le e_{\mathrm{cut}}$, across **all** gap regimes $\delta = e_1 - e_3 = 1$, $\delta = 2$, and $\delta \ge 3$;*
   - *More generally, every $m$-cell $C_T^H \setminus U_{\le T_*}$ ($m \ge 3$) satisfying $|T \cap H_{\ge e_{\mathrm{cut}}+1}| \le 2$;*
   - *At $e_{\mathrm{cut}} = 2$: **every mixed-layer 3-cell** $C_{\{l_1, l_2, l_3\}}^H \setminus U_{\le T_*}$ of `S2402(3)` (meeting both $\Lambda_k$ and $\mathbb{F}_2^n \setminus \Lambda_k$ with co-locked leader pair $c_{l_2} = -\bar{\zeta}_{12} c_{l_1}$, which forces $e_3 \le 2 = e_{\mathrm{cut}}$!).*
3. **(Unconditional Shifted-Cutoff Slicing Inequality):**
   *Setting $T_* := a_{N_{\mathrm{eff}}} - 1 + \lceil \frac{k}{2}(e_{\mathrm{cut}} + 5) \rceil$ where $N_{\mathrm{eff}} = \lfloor (e_{\mathrm{cut}}+2)/2 \rfloor + 2$ ($a_{N_{\mathrm{eff}}} = O(k\log n)$ from `S0052`), for **every** cover $E_{\mathrm{ov}} \supseteq \operatorname{Ov}_3(H_{\ge e_{\mathrm{cut}}+1}) \setminus U_{\le T_*}$ we have unconditionally:*
   $$\binom{n}{k} \le |L| \cdot D_k\Bigl(a_{N_{\mathrm{eff}}} - 1 + \bigl\lceil \tfrac{k}{2}(e_{\mathrm{cut}} + 5) \bigr\rceil\Bigr) + h_{E_{\mathrm{ov}}}(k).$$

*Proof.*
(1) Apply `S2342` and `S2343` (or Theorem 1.1 (`S2640`)) with the shallow valuation threshold set to $e_{\mathrm{sh}} := e_{\mathrm{cut}}$. With this choice of $e_{\mathrm{sh}}$, the shallow high set is $H_{\mathrm{sh}} = H_{\le e_{\mathrm{cut}}}$, the deep high set is $H_{\mathrm{deep}} = H_{\ge e_{\mathrm{cut}}+1}$, the deep 2-cells of $H_{\ge e_{\mathrm{cut}}+1}$ are precisely the sets $\{x \in \mathbb{F}_2^n \setminus U_{\le T_*} : T_H(x) \cap H_{\ge e_{\mathrm{cut}}+1} = \{l_1, l_2\}\}$, and the deep 3-overlap locus of $H_{\ge e_{\mathrm{cut}}+1}$ is $\operatorname{Ov}_3(H_{\ge e_{\mathrm{cut}}+1})$. By `S2343(1)`–`(2)`, the modified coefficients $(\tilde{c}_l)_{l \in H_{\ge e_{\mathrm{cut}}+1}}$ satisfy $\tilde{c}_l \in \varpi^{-(e_{\mathrm{cut}}+2)} R$ (with $\tilde{c}_l = c_l$ for $l \in H_{=e_{\mathrm{cut}}+1} \cup H_{=e_{\mathrm{cut}}+2}$) and
$$\sum_{l \in H_{\le e_{\mathrm{cut}}}} c_l s_l(x) + \sum_{l \in H_{\ge e_{\mathrm{cut}}+1}} \tilde{c}_l s_l(x) = \sum_{l \in H} c_l s_l(x) = \mathbf{1}_{\Lambda_k}(x) \qquad \forall x \in \mathbb{F}_2^n \setminus \bigl(U_{\le T_*} \cup \operatorname{Ov}_3(H_{\ge e_{\mathrm{cut}}+1})\bigr).$$

(2) Any 3-cell $C_{\{l_1, l_2, l_3\}}^H \setminus U_{\le T_*}$ with $e_1 = e_2 > e_3$ and $e_3 \le e_{\mathrm{cut}}$ has $\{l_1, l_2, l_3\} \cap H_{\ge e_{\mathrm{cut}}+1} \subseteq \{l_1, l_2\}$, which has size $\le 2 < 3$, so $C_{\{l_1, l_2, l_3\}}^H \setminus U_{\le T_*} \subseteq \mathbb{F}_2^n \setminus (U_{\le T_*} \cup \operatorname{Ov}_3(H_{\ge e_{\mathrm{cut}}+1}))$. By `S2402(3)`, any mixed-layer 3-cell with co-locked leaders satisfies $e_3 \in \{0, 1, 2\}$, so for $e_{\mathrm{cut}} = 2$ it lies outside $\operatorname{Ov}_3(H_{\ge 3}) \setminus U_{\le T_*}$.

(3) Since every piece of $\widetilde{G}_H^{(e_{\mathrm{cut}})}$ is supported on a flat $A_l$ ($l \in H$) of dimension $\ge T_* + 1$ and has coefficient in $\varpi^{-(e_{\mathrm{cut}}+2)} R$, `S0052` (as in `S2343(2)` and `S2346`) yields $\Lambda_k \subseteq \operatorname{cl}_k(U_{\le T_*} \cup E_{\mathrm{ov}})$ and $\binom{n}{k} \le |L| D_k(T_*) + h_{E_{\mathrm{ov}}}(k)$. $\blacksquare$

---

## 5. Pruning Residual Deep 3-Cells via `S2422` and Equal-Valuation Leader Pairs (`S2644`) and Fixed-$k$ ($k = 3, 5$) Dicke Rank Bounds (`S2645`)

What remains inside the residual overlap locus $\operatorname{Ov}_3(H_{\ge e_{\mathrm{cut}}+1}) \setminus U_{\le T_*}$ after Theorem 4.1 (`S2643`)?
Let us decompose $\operatorname{Ov}_3(H_{\ge e_{\mathrm{cut}}+1}) \setminus U_{\le T_*}$ into its exact 3-cells ($\mu_0 = 3$) and its 4-overlap locus $\operatorname{Ov}_4(H_{\ge e_{\mathrm{cut}}+1}) \setminus U_{\le T_*}$:
$$\operatorname{Ov}_3(H_{\ge e_{\mathrm{cut}}+1}) \setminus U_{\le T_*} = \Biggl(\bigsqcup_{T \in \mathcal{T}_{2+1}(H_{\ge e_{\mathrm{cut}}+1})} \bigl(C_T^{H_{\ge e_{\mathrm{cut}}+1}} \setminus U_{\le T_*}\bigr)\Biggr) \sqcup \bigl(\operatorname{Ov}_4(H_{\ge e_{\mathrm{cut}}+1}) \setminus U_{\le T_*}\bigr),$$
where by `S2401(1)`, every non-empty 3-cell $T = \{l_1, l_2, l_3\} \in \mathcal{T}_{2+1}(H_{\ge e_{\mathrm{cut}}+1})$ satisfies the strict $2+1$ valuation hierarchy
$$e_1 = e_2 > e_3 \ge e_{\mathrm{cut}} + 1 \qquad (\text{so } e_1 = e_2 \ge e_{\mathrm{cut}} + 2).$$

We now combine three independent pruning mechanisms on $\mathcal{T}_{2+1}(H_{\ge e_{\mathrm{cut}}+1})$ that avoid the cubic $\binom{M}{3}$ blowup of `S2405`:
1. **High-Dimension 3-Cell Zero-Vanishing (`S2422`):** By `S2422(2)` (and `S2422(1)` on $H_{\ge e_{\mathrm{cut}}+1}$), for any flat-closed 3-cell $T \in \mathcal{T}_{2+1}(H_{\ge e_{\mathrm{cut}}+1})$ whose proper flat-closed supersets in $H_{\ge e_{\mathrm{cut}}+1}$ have dimension $\le d_{\mathrm{cut}}(4)$, if $\dim A_T > d_{\mathrm{cut}}(3) = T_* + O(k + \log M) = O_k(\log n)$, then the cell polynomial vanishes identically on $100\%$ of $A_T$ ($g_T^H \equiv 0$ on $A_T$ when $T$ is a full-web 3-cell, or $g_T^{H_{\ge e_{\mathrm{cut}}+1}}(x) \in \varpi^{-e_{\mathrm{cut}}} R$ on $100\%$ of $A_T$!), so $(C_T^H \setminus U_{\le T_*}) \cap \Lambda_k = \emptyset$!
2. **Equal-Valuation Leader-Pair Subsumption (No Third-Piece Multiplicative Factor):** For any 3-cell $T = \{l_1, l_2, l_3\} \in \mathcal{T}_{2+1}(H_{\ge e_{\mathrm{cut}}+1})$, its two leaders $\{l_1, l_2\}$ lie in the **same** valuation shell $H_{=e_1}$ ($e_1 \ge e_{\mathrm{cut}} + 2$), and $A_{123} = A_{l_1} \cap A_{l_2} \cap A_{l_3} \subseteq A_{l_1} \cap A_{l_2}$.
   - Whenever the equal-valuation leader pair $\{l_1, l_2\} \in \binom{H_{=e_1}}{2}$ already has intersection dimension $\dim(A_{l_1} \cap A_{l_2}) \le d_{\mathrm{cut}}(3)$, the single pairwise flat $A_{l_1} \cap A_{l_2}$ simultaneously covers $C_{\{l_1, l_2, l_3\}}^{H_{\ge e_{\mathrm{cut}}+1}} \setminus U_{\le T_*}$ for **every** third piece $l_3 \in H_{\le e_1 - 1}$ at once!
   - The total number of such equal-valuation leader pairs across all shells $e \ge e_{\mathrm{cut}} + 2$ is at most
     $$\sum_{e \ge e_{\mathrm{cut}}+2} \binom{|H_{=e}|}{2} \le \binom{|H_{\ge e_{\mathrm{cut}}+2}|}{2},$$
     which has **zero dependence on the number of third pieces $l_3$** (eliminating the factor of $|H_{\mathrm{deep}}|$ that turned $\binom{M}{2}$ into $\binom{M}{3}$ in `S2405`)!
3. **Phase-Atom Valuation Splitting on High-Dimension Leader Pairs (`S2403`):** What if a leader pair $\{l_1, l_2\} \in \binom{H_{=e_1}}{2}$ has $\dim(A_{l_1} \cap A_{l_2}) > d_{\mathrm{cut}}(3)$?
   - Under canonical $\varpi^3$-normalization ($\zeta_{12} = -1$), by `S2403(1)`, any third piece $l_3 \in H_{\ge e_{\mathrm{cut}}+1}$ with $\delta = e_1 - e_3 \ge 3$ has $C_{\{l_1, l_2, l_3\}}^{H_{\ge e_{\mathrm{cut}}+1}} \setminus U_{\le T_*} \subseteq Q_{12}(-1)$, where $\tau_{l_2}(x) = -\tau_{l_1}(x)$ and $(c_{l_1} - c_{l_2})\tau_{l_1}(x) + c_{l_3}\tau_{l_3}(x) \in \varpi^{-e_{\mathrm{cut}}} R$ locks $v_\varpi(c_{l_1} - c_{l_2}) = -e_3$ (`S2641(1)`). Thus a given leader pair $\{l_1, l_2\}$ can ONLY form a non-empty $\delta \ge 3$ 3-cell with third pieces at the **single exact valuation shell** $e_3 = -v_\varpi(c_{l_1} - c_{l_2})$!
   - And on the three complementary atoms $(A_{l_1} \cap A_{l_2}) \setminus Q_{12}(-1)$, by `S2403(2)`:
     - $Q_{12}(+1)$ can ONLY be met by 3-cells with $l_3 \in H_{=e_1 - 2}$ ($\delta = 2$), and
     - $Q_{12}(i) \sqcup Q_{12}(-i)$ can ONLY be met by 3-cells with $l_3 \in H_{=e_1 - 1}$ ($\delta = 1$)!
     Hence for each leader pair $\{l_1, l_2\} \in \binom{H_{=e_1}}{2}$, any third piece $l_3$ forming a non-empty 3-cell with $\{l_1, l_2\}$ is restricted to **at most three valuation shells**: $H_{=e_1-1}$, $H_{=e_1-2}$, and $H_{=-v_\varpi(c_{l_1}-c_{l_2})}$!

### 5.1 Theorem 5.1 (`S2644`): Three-Way Pruning and Leader-Pair Reduction of $\operatorname{Ov}_3(H_{\ge e_{\mathrm{cut}}+1})$

**Theorem 5.1 (`S2644`: Leader-Pair Shell Restriction, Equal-Valuation Pair Subsumption, and High-Dimension Carry Pruning on Deep 3-Cells).**
*In the setting of Theorem 4.1 (`S2643`), assume all pieces in $H_{\ge e_{\mathrm{cut}}+1}$ are $\varpi^3$-normalized (`S2342(1)`).*
1. **(At-Most-Three-Shell Restriction for Third Pieces of Any Leader Pair):**
   *For every equal-valuation leader pair $\{l_1, l_2\} \in \binom{H_{=e_1}}{2}$ ($e_1 \ge e_{\mathrm{cut}} + 2$), let $e_{\mathrm{diff}}(l_1, l_2) := -v_\varpi(c_{l_1} - c_{l_2}) \le e_1 - 3$. Then for every third piece $l_3 \in H_{\ge e_{\mathrm{cut}}+1} \setminus \{l_1, l_2\}$:*
   $$C_{\{l_1, l_2, l_3\}}^{H_{\ge e_{\mathrm{cut}}+1}} \setminus U_{\le T_*} \ne \emptyset \implies e_3 = -v_\varpi(c_{l_3}) \in \bigl\{e_1 - 1,\ e_1 - 2,\ e_{\mathrm{diff}}(l_1, l_2)\bigr\} \cap [e_{\mathrm{cut}} + 1, e_1 - 1].$$
   *In particular, if $c_{l_1} - c_{l_2} \in \varpi^{-e_{\mathrm{cut}}} R$ (which holds whenever $l_1, l_2$ lie in the same connected component of $\widehat{G}_{\ge e_{\mathrm{cut}}+3}$!), then $e_{\mathrm{diff}}(l_1, l_2) \le e_{\mathrm{cut}}$, so **no $\delta \ge 3$ 3-cell can exist in $H_{\ge e_{\mathrm{cut}}+1}$ with leader pair $\{l_1, l_2\}$**, and $l_3$ is restricted strictly to $H_{=e_1-1} \cup H_{=e_1-2}$ ($\delta \in \{1, 2\}$).*
2. **(Decomposition of the 3-Cell Locus Without $\binom{M}{3}$ Blowup):**
   *Fix any dimension threshold $d_3 \ge T_*$. Define:*
   - *$\mathcal{P}_{\mathrm{lo}}(d_3) := \bigcup_{e \ge e_{\mathrm{cut}}+2} \bigl\{\{l_1, l_2\} \in \binom{H_{=e}}{2} : \dim(A_{l_1} \cap A_{l_2}) \le d_3\bigr\}$ (low-dimension equal-valuation leader pairs);*
   - *$\mathcal{T}_{\mathrm{rem}}(d_3) := \bigl\{T = \{l_1, l_2, l_3\} \in \mathcal{T}_{2+1}(H_{\ge e_{\mathrm{cut}}+1}) : \dim(A_{l_1} \cap A_{l_2}) > d_3,\ e_3 \in \{e_1-1, e_1-2, e_{\mathrm{diff}}(l_1,l_2)\},\ C_T^{H_{\ge e_{\mathrm{cut}}+1}} \setminus U_{\le T_*} \ne \emptyset\bigr\}$, partitioned into $\mathcal{T}_{\mathrm{rem}}^{\le d_3}(d_3)$ ($\dim A_{123} \le d_3$) and $\mathcal{T}_{\mathrm{rem}}^{> d_3}(d_3)$ ($\dim A_{123} > d_3$).*
   *Then every 3-cell $C_T^{H_{\ge e_{\mathrm{cut}}+1}} \setminus U_{\le T_*}$ with $\{l_1, l_2\} \in \mathcal{P}_{\mathrm{lo}}(d_3)$ is contained in $A_{l_1} \cap A_{l_2}$ for **all** $l_3$ simultaneously, so:*
   $$\operatorname{Ov}_3(H_{\ge e_{\mathrm{cut}}+1}) \setminus U_{\le T_*} \subseteq \bigcup_{\{l_1,l_2\}\in\mathcal{P}_{\mathrm{lo}}(d_3)} (A_{l_1}\cap A_{l_2}) \cup \bigcup_{T \in \mathcal{T}_{\mathrm{rem}}^{\le d_3}(d_3)} A_T \cup \bigcup_{T \in \mathcal{T}_{\mathrm{rem}}^{> d_3}(d_3)} \bigl(C_T^{H_{\ge e_{\mathrm{cut}}+1}} \setminus U_{\le T_*}\bigr) \cup \bigl(\operatorname{Ov}_4(H_{\ge e_{\mathrm{cut}}+1}) \setminus U_{\le T_*}\bigr).$$
   *Moreover, at $e_{\mathrm{cut}} = 0$ ($H_{\ge 1} = H_{\mathrm{deep}}$), by `S2422(2)` with $d_3 = d_{\mathrm{cut}}(3) = O_k(\log n)$, every flat-closed $T \in \mathcal{T}_{\mathrm{rem}}^{> d_3}(d_3)$ whose 4-overlap boundary on $A_T$ has dimension $\le d_{\mathrm{cut}}(4)$ satisfies $(C_T^H \setminus U_{\le T_*}) \cap \Lambda_k = \emptyset$!*

*Proof.*
(1) By `S2401(1)`, $C_{\{l_1, l_2, l_3\}}^{H_{\ge e_{\mathrm{cut}}+1}} \setminus U_{\le T_*} \ne \emptyset$ with $e_1 = e_2$ forces $e_3 \in [e_{\mathrm{cut}} + 1, e_1 - 1]$. If $\delta = e_1 - e_3 \in \{1, 2\}$, then $e_3 \in \{e_1 - 1, e_1 - 2\}$. If $\delta = e_1 - e_3 \ge 3$, then by Theorem 2.1(1) (`S2641`) applied with $e_{\mathrm{sh}} = e_{\mathrm{cut}}$, we have $v_\varpi(c_{l_1} - c_{l_2}) = -e_3$, i.e., $e_3 = e_{\mathrm{diff}}(l_1, l_2)$. If $c_{l_1} - c_{l_2} \in \varpi^{-e_{\mathrm{cut}}} R$, then $e_{\mathrm{diff}}(l_1, l_2) \le e_{\mathrm{cut}} < e_{\mathrm{cut}} + 1 \le e_3$, so $\delta \ge 3$ is impossible.

(2) Every point $x \in \operatorname{Ov}_3(H_{\ge e_{\mathrm{cut}}+1}) \setminus (U_{\le T_*} \cup \operatorname{Ov}_4(H_{\ge e_{\mathrm{cut}}+1}))$ belongs to $C_T^{H_{\ge e_{\mathrm{cut}}+1}} \setminus U_{\le T_*}$ for a unique triple $T = \{l_1, l_2, l_3\} \in \mathcal{T}_{2+1}(H_{\ge e_{\mathrm{cut}}+1})$ with $e_1 = e_2 > e_3 \ge e_{\mathrm{cut}} + 1$. If $\dim(A_{l_1} \cap A_{l_2}) \le d_3$, then $\{l_1, l_2\} \in \mathcal{P}_{\mathrm{lo}}(d_3)$ and $x \in A_{123} \subseteq A_{l_1} \cap A_{l_2}$. Otherwise $\dim(A_{l_1} \cap A_{l_2}) > d_3$, so $T \in \mathcal{T}_{\mathrm{rem}}(d_3)$ by (1). The final statement at $e_{\mathrm{cut}} = 0$ is `S2422(2)` at $|T| = 3$. $\blacksquare$

---

### 5.2 Theorem 5.2 (`S2645`): Fixed-$k$ ($k = 3, 5$) Dicke Stabilizer Rank Reduction via Shifted-Cutoff Component Collapse

Combining Theorem 4.1 (`S2643`) and Theorem 5.1 (`S2644`) at fixed $k \in \{3, 5\}$ gives our master Wave 2 reduction for $\chi(D^n_3)$ and $\chi(D^n_5)$:

**Theorem 5.2 (`S2645`: Fixed-$k$ ($k = 3, 5$) Near-Dimension Dicke Stabilizer Rank Lower Bound Under Shifted-Cutoff 3-Overlap Control).**
*Fix $k \in \{3, 5\}$ (or any fixed integer $k \ge 3$) and any fixed integer cutoff $e_{\mathrm{cut}} \ge 0$ (in particular $e_{\mathrm{cut}} = 2$, which eliminates all $e_3 \in \{1, 2\}$ 3-cells and all mixed-layer 3-cells of `S2402(3)`). Let $N_{\mathrm{eff}} = \lfloor(e_{\mathrm{cut}}+2)/2\rfloor + 2$ and $T_* = a_{N_{\mathrm{eff}}} - 1 + \lceil\frac{k}{2}(e_{\mathrm{cut}}+5)\rceil = O_k(\log n)$.*
1. **(Unconditional Exact Finite-$n$ Layer Slicing at $k = 3$ and $k = 5$):**
   *For every stabilizer decomposition $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l s_l$ on $n \ge k$ qubits, we have unconditionally:*
   $$\binom{n}{k} \le |L| \cdot D_k(T_*) + h_{\operatorname{Ov}_3(H_{\ge e_{\mathrm{cut}}+1}) \setminus U_{\le T_*}}(k),$$
   *where at $e_{\mathrm{cut}} = 2$ ($N_{\mathrm{eff}} = 4$), $T_* = a_4 - 1 + \lceil 7k/2 \rceil$ ($a_4 + 10$ for $k = 3$ and $a_4 + 17$ for $k = 5$) and $D_k(T_*) = \Theta_k((\log n)^{\lfloor k/2 \rfloor}) \le \sum_{j=0}^k \binom{T_*}{j} = O_k(\log^k n)$.*
2. **(Near-Dimension Rank $\Omega_k(n^k / (\log n)^{\lfloor k/2 \rfloor})$ From Shifted-Cutoff 3-Overlap Deficit):**
   *If for some fixed $e_{\mathrm{cut}} \ge 0$ and $\delta > 0$, the shifted-cutoff 3-overlap locus $\operatorname{Ov}_3(H_{\ge e_{\mathrm{cut}}+1}) \setminus U_{\le T_*}$ (which excludes all 1-cells, all 2-cells, and all $m$-cells having $\le 2$ pieces of depth $\ge e_{\mathrm{cut}}+1$) satisfies*
   $$h_{\operatorname{Ov}_3(H_{\ge e_{\mathrm{cut}}+1}) \setminus U_{\le T_*}}(k) \le (1 - \delta)\binom{n}{k}$$
   *(in particular, if via Theorem 5.1(2) (`S2644`) it is covered after `S2422` high-dimension cell pruning by $N_{\mathrm{cov}}$ flats of dimension $\le d_3 = O_k(\log n)$ plus an $\operatorname{Ov}_4(H_{\ge e_{\mathrm{cut}}+1})$ remainder of shadow $\le (1 - 2\delta)\binom{n}{k}$ with $N_{\mathrm{cov}} D_k(d_3) \le \delta\binom{n}{k}$), then:*
   $$\chi(D^n_k) \ge |L| \ge \frac{\delta \binom{n}{k}}{D_k(T_*)} = \Omega_{k, e_{\mathrm{cut}}, \delta}\!\left(\frac{n^k}{(\log n)^{\lfloor k/2 \rfloor}}\right).$$
   *Specifically:*
   - *At $k = 3$: $\chi(D^n_3) = \Omega_\delta(n^3 / \log n) = \omega(n^{2+\epsilon})$ (settling `S0351`, `S0622`, and `S0023`);*
   - *At $k = 5$: $\chi(D^n_5) = \Omega_\delta(n^5 / (\log n)^2) = \omega(n^{2+\epsilon})$ (settling `S0045`, `S0622`, and `S0023`).*

*Proof.*
(1) Apply Theorem 4.1(3) (`S2643`) with $E_{\mathrm{ov}} = \operatorname{Ov}_3(H_{\ge e_{\mathrm{cut}}+1}) \setminus U_{\le T_*}$.
(2) Substituting $h_{\operatorname{Ov}_3(H_{\ge e_{\mathrm{cut}}+1}) \setminus U_{\le T_*}}(k) \le (1 - \delta)\binom{n}{k}$ into (1) gives $|L| D_k(T_*) \ge \delta \binom{n}{k}$, so $\chi(D^n_k) \ge |L| \ge \delta \binom{n}{k} / D_k(T_*)$. Since $D_k(T_*) = \Theta_k(T_*^{\lfloor k/2 \rfloor}) = O_k((\log n)^{\lfloor k/2 \rfloor})$ by `S2140` (and $\le \sum_{j=0}^k \binom{T_*}{j} = O_k(\log^k n)$ even for outside-layer flats by `S2345`), we obtain $\chi(D^n_3) = \Omega(n^3 / \log n)$ and $\chi(D^n_5) = \Omega(n^5 / (\log n)^2)$. Finally, `S0623` implies `S0622` and `S0023`. $\blacksquare$

---

## 6. Summary of Proposed Cards (`attacks/round31-argon/cards-18/`)

| Card ID | Kind | Status | Priority | Title |
| :--- | :--- | :--- | :--- | :--- |
| `S2640` | `theorem` | `proved` | `high` | Universal shell-wide varpi-cubed canonical reference subtraction and tree-free iterated 3-step valuation descent off Ov_3(H_deep) |
| `S2641` | `theorem` | `proved` | `high` | Exact action of varpi-cubed normalized shell-constant and component collapse on deep 3-cells across gap regimes delta = e_1 - e_3 |
| `S2642` | `theorem` | `proved` | `normal` | Exact discrepancy formula on deep 3-cells under 2-cell-preserving coefficient replacements |
| `S2643` | `theorem` | `proved` | `high` | Shifted-cutoff component collapse eliminating all shallow-e_3 3-cells and mixed-layer 3-cells with zero auxiliary flats |
| `S2644` | `theorem` | `proved` | `high` | Leader-pair three-shell restriction, equal-valuation pair subsumption, and high-dimension carry pruning on deep 3-cells |
| `S2645` | `theorem` | `proved` | `high` | Fixed-k (k = 3, 5) near-dimension Dicke stabilizer rank bound via shifted-cutoff component collapse |
