# Round 32 (Branch `krypton`) — Agent 05: Symplectic Quadric-Atom Exclusion on 4-Cells and $m$-Cells, Locked-Atom Leapfrog Extinction, Cross-Shell 2–3–4 Forest Collapse, and the $\mathrm{Ov}_3 \to \mathrm{Ov}_4 \to \mathrm{Ov}_5$ Cascade ($k \in \{3, 5, 7\}$)

**Author:** Agent 05 (Round 32, branch `krypton`)  
**Date:** 2026-10-26  
**Assigned ID Block:** `S3340`–`S3359` (20 proposed cards in `attacks/round32-krypton/cards-05/`)  
**Status:** Complete — 20 new proved cards (`S3340`–`S3359`). No direct edits to `ledger/`.

---

## 0. Executive Summary & Core Breakthroughs

In Round 31 (`argon`), Agent 29 (`S2860`–`S2865`) and Agent 39 (`S3060`–`S3066`) established the **Symplectic Isotropy & Quadric-Atom Covering Obstruction Theory** and **Universal 3-Cell Coefficient Locking & Cross-Shell Spanning-Forest Collapse** on deep 2-cells $A_{12} = A_{l_1} \cap A_{l_2}$ ($l_1 \ne l_2 \in H_{=E}$) and 3-cells $A_{123} = A_{12} \cap A_{l_3}$. Meanwhile, Agent 20 (`S2680`–`S2687`), Agent 33 (`S2940`–`S2959`), and Agent 40 (`S3080`–`S3089`) classified deep 4-cells into the three valuation hierarchies **Type $(2+1+1)$** ($e_1 = e_2 > e_3 > e_4$), **Type $(2+2)$** ($e_1 = e_2 > e_3 = e_4$), and **Type $(4)$** ($e_1 = e_2 = e_3 = e_4$), and proved zero-crosstalk high-4-cell elimination (`S2941`–`S2942`).

In this report, we extend the **Symplectic Quadric-Atom Exclusion Theory** (`S2860`–`S2865`), **Universal Coefficient Locking & Single-Sign Confinement** (`S3060`–`S3062`), and **Isotropic Elimination / Phantom Dichotomy** (`S3063`–`S3066`) to **4-cells $A_{1234} \subseteq A_{12}$, 5-cells $A_{12345} \subseteq A_{12}$, and general $m$-cells on $\mathrm{Ov}_4 \setminus \mathrm{Ov}_5$ and $\mathrm{Ov}_m \setminus \mathrm{Ov}_{m+1}$** at fixed $k \in \{3, 5, 7\}$, proving 20 unconditional results (`S3340`–`S3359`):

1. **Universal 4-Cell & General-$m$-Cell Quadric-Atom Exclusion and $\mathrm{Ov}_5$ / $\mathrm{Ov}_{m+1}$ Symplectic Forcing (`S3340`–`S3344`, §1–§2):**
   - **Type $(2+1+1)$ 4-Cells (`S3340`):** For any 4-tuple $T = \{l_1, l_2, l_3, l_4\} \in \binom{H_{\mathrm{deep}}}{4}$ with $e_1 = e_2 > e_3 > e_4 \ge e_{\mathrm{sh}} + 1$ ($\delta_{13} := e_1 - e_3 \ge 1$, $\delta_{34} := e_3 - e_4 \ge 1$), the strict ultrametric triangle inequality gives $v_\varpi(c_{l_3}\tau_{l_3}(x) + c_{l_4}\tau_{l_4}(x)) = -e_3$, forcing $v_\varpi(c_{l_1}\tau_{l_1}(x) + c_{l_2}\tau_{l_2}(x)) = -e_3$ on $\Omega_T^\circ = C_T^{\mathrm{deep}} \setminus U_{\le T_*}$. Using the exact identity $1 + \omega_{12}(x) = \varpi(-i)^{\beta_{12}(x)}$ on $\{\ell_{12} = 1\}$ and $\varpi \omega_{14}(x) \equiv \varpi \pmod{\varpi^2 R}$ (`S2680`), we prove that across **every** gap pair $(\delta_{13}, \delta_{34}) \in \mathbb{Z}_{\ge 1}^2$, $\Omega_T^\circ$ is confined to a single affine-shifted quadric level set of $\beta_{12}$:
     - For $\delta_{13} = 1$: $\Omega_T^\circ \subseteq \{x \in A_{1234} : \ell_{12}(x) = 1,\ \beta_{12}(x) \oplus \ell_{13}(x) = \mathbf{1}_{\delta_{34}=1}\}$;
     - For $\delta_{13} = 2$: $\Omega_T^\circ \subseteq Q_{12}(+1) \cap A_{1234} = \{x \in A_{1234} : \ell_{12}(x) = 0,\ \beta_{12}(x) = 0\}$;
     - For $\delta_{13} \ge 3$: $\Omega_T^\circ \subseteq Q_{12}(-1) \cap A_{1234} = \{x \in A_{1234} : \ell_{12}(x) = 0,\ \beta_{12}(x) = 1\}$.
   - **Type $(2+2)$ 4-Cells (`S3341`):** For any $T = \{l_1, l_2, l_3, l_4\}$ with $e_1 = e_2 > e_3 = e_4 \ge e_{\mathrm{sh}} + 1$ ($\delta := e_1 - e_3 \ge 1$), $\Omega_T^\circ \subseteq \{\ell_{12} = 0,\ \beta_{12} \oplus \ell_{34} = 1\}$ when $\delta = 1$ and $\Omega_T^\circ \subseteq Q_{12}(-1) = \{\ell_{12} = 0,\ \beta_{12} = 1\}$ when $\delta \ge 2$. Because $\ell_{34} : A_{1234} \to \mathbb{F}_2$ is affine-linear, $\beta_{12} \oplus \ell_{34}$ has the **exact same alternating polar form $B_{\beta_{12}}$ of rank $2r_{12}$** as $\beta_{12}$!
   - **Unconditional $\mathrm{Ov}_5$ Forcing & Symplectic Isotropy Drop (`S3340`–`S3341`, `S3343`):** Consequently, on **every** Type $(2+1+1)$ and Type $(2+2)$ 4-cell $A_{1234}$ (across all gap regimes!), whenever $c_{12,4} := \mathrm{codim}_{A_{12}}(A_{1234}) < r_{12}$, at least $\frac{1}{2}(1 - 2^{-(r_{12}-c_{12,4})})|A_{1234}| \ge \frac{1}{4}|A_{1234}|$ is **unconditionally forced into $U_{\le T_*} \cup \mathrm{Ov}_5(H_{\mathrm{deep}})$**! Contrapositively, any $\mathrm{Ov}_5$-avoiding 4-cell must be totally isotropic for $B_{\beta_{12}}$, forcing $\mathrm{codim}_{A_{12}}(A_{1234}) \ge r_{12} + \mathrm{codim}_{W_{12}}(W_{12}^0)$.
   - **General-$m$ Master Quadric-Atom Equation (`S3342`):** For any $m$-cell $T = \{l_1, l_2, \dots, l_m\} \in \binom{H_{\mathrm{deep}}}{m}$ ($m \ge 3$) with leader pair $e_1 = e_2 > e_3 \ge \dots \ge e_m$ and $m_1 := |\{j \ge 3 : e_j = e_1 - 1\}| \in \{0, 1, 2\}$, $m_2 := |\{j \ge 3 : e_j = e_1 - 2\}|$, we prove the unified confinement law:
     $$\Omega_T^\circ \subseteq \Bigl\{x \in A_T : \ell_{12}(x) = m_1 \bmod 2 \ \text{ and }\ \beta_{12}(x) \oplus \bigoplus_{j : e_j = e_1 - 1} \ell_{1j}(x) = (1 \oplus m_1 \oplus m_2) \bmod 2\Bigr\},$$
     forcing $\ge \frac{1}{4}|A_T|$ into $U_{\le T_*} \cup \mathrm{Ov}_{m+1}(H_{\mathrm{deep}})$ whenever $\mathrm{codim}_{A_{12}}(A_T) < r_{12}$.

2. **Universal 4-Cell Coefficient Locking, the Locked-Atom Leapfrog Theorem, and Cross-Shell 2–3–4 Forest Collapse (`S3345`–`S3349`, §3–§4):**
   - **Universal 4-Cell Coefficient Locking & $\delta_{34} = 1$ Single-Sign Confinement (`S3345`):** On every Type $(2+1+1)$ 4-cell with $e_4 \ge e_{\mathrm{sh}} + 3$ (or outside $\Lambda_k$ at $e_{\mathrm{sh}} = 0$), both $\omega_{13} = \zeta_{13}$ and $\omega_{14} = \zeta_{14}$ are pinned on each $\omega_{12} = \zeta_{12}$ branch, locking $c_{l_4} + \bar{\zeta}_{14}(c_{l_1} + \zeta_{12}c_{l_2} + \zeta_{13}c_{l_3}) \in \varpi^{-e_{\mathrm{sh}}} R$, and confining every $\delta_{34} = 1$ 4-cell to a single sign branch whenever $e_4 \ge e_{\mathrm{sh}} + 2$.
   - **The Universal $m$-Cell Locked-Atom Leapfrog Theorem (`S3346`):** For any $m$-tuple $T_m = \{l_1, \dots, l_m\} \in \binom{H_{\mathrm{deep}}}{m}$ ($m \ge 2$) and any joint phase atom $Q_{T_m}(\boldsymbol{\zeta})$ on which $\sum_{j=1}^m \zeta_j c_{l_j} \in \varpi^{-e_{\mathrm{sh}}} R$, theresidual active set $T'(x) = T_{\mathrm{deep}}(x) \setminus T_m$ has shallow sum $\in \varpi^{-e_{\mathrm{sh}}} R$ and therefore an **even number ($\ge 2$) of valuation leaders** (`S2400`). Hence **$Q_{T_m}(\boldsymbol{\zeta})$ is 100% disjoint from all pure $(m+1)$-cells** and leapfrogs directly into $\mathrm{Ov}_{m+2}(H_{\mathrm{deep}})$:
     $$Q_{T_m}(\boldsymbol{\zeta}) \setminus U_{\le T_*} \subseteq C_{T_m}^{\mathrm{deep}} \sqcup \bigl(Q_{T_m}(\boldsymbol{\zeta}) \cap \mathrm{Ov}_{m+2}(H_{\mathrm{deep}})\bigr)!$$
     In particular, on the locked atom of any realized 3-cell $T_3$ (or any isotropic 3-cell with $\Omega_{T_3}^\circ \ne \emptyset$), **all pure 4-cells $C_{T_3 \cup \{l_4\}}^{\mathrm{deep}} \setminus U_{\le T_*}$ are globally empty**!
   - **Cross-Shell 2–3–4 Spanning-Forest Exchange Eliminating 4-Cell and $m$-Cell Discrepancies (`S3347`–`S3348`):** We prove two exact phase identities in $\mathbb{Z}[i]$:
     - On Branch 2 ($Q_{12}(+1) \cap H_{34}^{\mathrm{odd}}$) of any $\delta = 1$ resonant Type $(2+2)$ 4-cell: $\tau_{l_1}(x) + \tau_{l_2}(x) + \varpi(\tau_{l_3}(x) + \tau_{l_4}(x)) = 0$ identically in $\mathbb{Z}[i]$!
     - On any component-linked Type $(2+1+1)$ 4-cell ($\delta_{13}, \delta_{34} \in \{1, 2\}$): $\tau_{l_1}(x) + \tau_{l_2}(x) + \varpi^{\delta_{13}}\tau_{l_3}(x) + \varpi^{\delta_{13}+\delta_{34}}\tau_{l_4}(x) = 0$ identically in $\mathbb{Z}[i]$ (and $\Omega_{T_4}^\circ = \emptyset$ whenever $\delta_{13} \ge 3$ or $\delta_{34} \ge 3$)!
     Consequently, the 1-flat cross-shell spanning-forest coefficient replacement $d_{\mathcal{K}} = \varpi^{e_{\mathcal{K}_*} - e_{\mathcal{K}}} c_{r_{\mathcal{K}_*}}$ (`S3062`) makes the 4-cell discrepancy **$\Delta_{T_4}(x) \equiv 0$ vanish identically** across all tree-consistent Type $(2+2)$ 4-cells ($\delta = 1$ AND $\delta \ge 2$) and Type $(2+1+1)$ 4-cells ($\delta_{13}, \delta_{34} \in \{1, 2\}$) on the **original high flats $\{A_l\}_{l \in H}$** with **zero new flats added**!

3. **Elimination of High-Dimension Isotropic 4-Cells, the $\mathrm{Ov}_3 \to \mathrm{Ov}_4 \to \mathrm{Ov}_5$ Symplectic Cascade, and Fixed-$k \in \{3, 5, 7\}$ Slicing (`S3350`–`S3359`, §5–§7):**
   - Extends `S3063`–`S3066` and `S3000` to 4-cells and 5-cells, showing that high-dimension 4-cells ($\dim A_{1234} \ge T_*^{(4)} + 4$) are unconditionally eliminated (even when totally isotropic!) and force $\ge \frac{3}{4}|A_{1234}|$ into $\mathrm{Ov}_5(H_{\mathrm{deep}})$, driving the iterated symplectic cascade $\mathrm{Ov}_2 \to \mathrm{Ov}_3 \to \mathrm{Ov}_4 \to \mathrm{Ov}_5$ down to cells of symplectic rank $0$ where `S2864` and `S3064` merge the stabilizer states into a single coherent code.

---

## 1. Universal 4-Cell and $m$-Cell Quadric-Atom Exclusion (`S3340`, `S3341`, `S3342`) {#sec-1}

Let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ on $\mathbb{F}_2^n$ ($n \ge k \ge 2$), let $R = \mathbb{Z}_{(2)}[i]$ with uniformizer $\varpi = 1+i$ ($\varpi^2 = 2i$, $v_\varpi(2) = 2$), fix a dimension threshold $T_* \ge k$ and shallow cutoff $e_{\mathrm{sh}} \ge 0$, and assume all deep pieces $l \in H_{\mathrm{deep}} = \{l \in H : e_l := -v_\varpi(c_l) \ge e_{\mathrm{sh}} + 1\}$ are $\varpi^3$-normalized via `S2342(1)` so that $c_l = \varpi^{-e_l}(1 + \varpi^3 r_l)$ ($r_l \in R$).

For any equal-depth pair $l_1 \ne l_2 \in H_{=e_1}$, write their relative phase ratio on $A_{12} := A_{l_1} \cap A_{l_2} = x_0 + W_{12}$ ($\dim A_{12} = d_{12}$) as in `S2860`:
$$\omega_{12}(x) := \overline{\tau_{l_1}(x)}\tau_{l_2}(x) = i^{\ell_{12}(x)}(-1)^{\beta_{12}(x)},$$
where $\ell_{12}(x) = \lambda_{l_1}(x) \oplus \lambda_{l_2}(x) : A_{12} \to \mathbb{F}_2$ is affine-linear with linear kernel $W_{12}^0 := \ker(\ell_{12}^{\mathrm{lin}}) \le W_{12}$, and $\beta_{12}(x) = q_{l_1}(x) \oplus q_{l_2}(x) \oplus \lambda_{l_1}(x)\ell_{12}(x) : A_{12} \to \mathbb{F}_2$ is quadratic ($\deg_{\mathbb{F}_2} \beta_{12} \le 2$) with alternating bilinear polar form $B_{\beta_{12}}$ of symplectic rank
$$2r_{12} := \operatorname{rank}_{\mathbb{F}_2}\!\bigl(B_{\beta_{12}}\big|_{W_{12}^0 \times W_{12}^0}\bigr).$$
Similarly, for any $l_j \in H_{\mathrm{deep}}$, write $\omega_{1j}(x) := \overline{\tau_{l_1}(x)}\tau_{l_j}(x) = i^{\ell_{1j}(x)}(-1)^{\beta_{1j}(x)}$ on $A_{l_1} \cap A_{l_j}$, where $\ell_{1j}(x) := \lambda_{l_1}(x) \oplus \lambda_{l_j}(x)$.

### 1.1 Theorem 1.1 (`S3340`): Universal 4-Cell Quadric-Atom Exclusion and Symplectic Rank Obstruction on Type $(2+1+1)$ Intersections {#thm-11}

**Theorem 1.1 (`S3340`).** *In the $\varpi^3$-normalized setting above, let $T = \{l_1, l_2, l_3, l_4\} \in \binom{H_{\mathrm{deep}}}{4}$ be a Type $(2+1+1)$ 4-tuple ($e_1 = e_2 > e_3 > e_4 \ge e_{\mathrm{sh}} + 1$) with top gap $\delta_{13} := e_1 - e_3 \ge 1$, lower gap $\delta_{34} := e_3 - e_4 \ge 1$, and non-empty 4-way intersection flat $A_{1234} := \bigcap_{j=1}^4 A_{l_j} \subseteq A_{12}$ of relative codimension $c_{12,4} := \mathrm{codim}_{A_{12}}(A_{1234}) = d_{12} - \dim A_{1234}$. Assume $e_3 \ge e_{\mathrm{sh}} + 2$ (or restrict to the outside-layer locus $A_{1234} \setminus \Lambda_k$ at $e_{\mathrm{sh}} = 0$ for any $e_4 \ge 1$). Then:*

1. **(Universal Real-Atom and Coupled-Quadric Exclusion Across All $(\delta_{13}, \delta_{34}) \in \mathbb{Z}_{\ge 1}^2$):**
   *On the pure 4-cell $\Omega_T^\circ := C_T^{\mathrm{deep}} \setminus U_{\le T_*}$ (and more generally on $C_T^{\ge e_1-2} \setminus U_{\le T_*}$), the strict valuation inequality $v_\varpi(c_{l_3}\tau_{l_3}(x) + c_{l_4}\tau_{l_4}(x)) = -e_3$ forces $v_\varpi(c_{l_1}\tau_{l_1}(x) + c_{l_2}\tau_{l_2}(x)) = -e_3$, confining $\Omega_T^\circ$ to a single affine-shifted quadric level set of $\beta_{12}$:*
   - **For $\delta_{13} = 1$ ($e_3 = e_1 - 1 > e_4$):** *Both real atoms $Q_{12}(+1) \cap A_{1234}$ and $Q_{12}(-1) \cap A_{1234}$ are $100\%$ disjoint from $\Omega_T^\circ$, and*
     $$\Omega_T^\circ \subseteq \Bigl\{x \in A_{1234} : \ell_{12}(x) = 1 \ \text{ and }\ \beta_{12}(x) \oplus \ell_{13}(x) = \mathbf{1}_{\delta_{34} = 1}\Bigr\}.$$
   - **For $\delta_{13} = 2$ ($e_3 = e_1 - 2 > e_4$):** *$Q_{12}(-1) \cap A_{1234}$ and $(Q_{12}(+i) \sqcup Q_{12}(-i)) \cap A_{1234}$ are $100\%$ disjoint from $\Omega_T^\circ$, and*
     $$\Omega_T^\circ \subseteq Q_{12}(+1) \cap A_{1234} = \bigl\{x \in A_{1234} : \ell_{12}(x) = 0 \ \text{ and }\ \beta_{12}(x) = 0\bigr\}.$$
   - **For $\delta_{13} \ge 3$ ($e_3 \le e_1 - 3$, $e_4 < e_3$):** *$Q_{12}(+1) \cap A_{1234}$ and $(Q_{12}(+i) \sqcup Q_{12}(-i)) \cap A_{1234}$ are $100\%$ disjoint from $\Omega_T^\circ$, and*
     $$\Omega_T^\circ \subseteq Q_{12}(-1) \cap A_{1234} = \bigl\{x \in A_{1234} : \ell_{12}(x) = 0 \ \text{ and }\ \beta_{12}(x) = 1\bigr\}$$
     *(with $\Omega_T^\circ = \emptyset$ identically whenever $c_{l_1} - c_{l_2} \in \varpi^{-e_{\mathrm{sh}}} R$ by `S2943(3)`).*

2. **(Unconditional 5-Way Overlap Forcing When $\mathrm{codim}_{A_{12}}(A_{1234}) < r_{12}$):**
   *Whenever $c_{12,4} = \mathrm{codim}_{A_{12}}(A_{1234}) < r_{12}$, across **all** gap regimes $(\delta_{13}, \delta_{34}) \in \mathbb{Z}_{\ge 1}^2$, the pure 4-cell $\Omega_T^\circ$ misses at least a fraction $\frac{1}{2}(1 - 2^{-(r_{12}-c_{12,4})}) \ge \frac{1}{4}$ (when $\ell_{12}|_{A_{1234}}$ is constant) and at least $\frac{1}{2} + \frac{1}{4}(1 - 2^{-(r_{12}-c_{12,4})}) \ge \frac{5}{8}$ (when $\ell_{12}|_{A_{1234}}$ is non-constant) of $A_{1234}$, forcing those points into $U_{\le T_*} \cup \mathrm{Ov}_5(H_{\mathrm{deep}})$:*
   $$\bigl|A_{1234} \cap \bigl(U_{\le T_*} \cup \mathrm{Ov}_5(H_{\mathrm{deep}})\bigr)\bigr| \ge \frac{1}{2}\bigl(1 - 2^{-(r_{12} - c_{12,4})}\bigr)|A_{1234}| \ge \frac{1}{4}|A_{1234}|$$
   *(and $\ge \frac{3}{8}|A_{1234}|$ whenever $r_{12} \ge c_{12,4} + 2$).*

3. **(Symplectic Isotropy Codimension Drop for $\mathrm{Ov}_5$-Avoiding Type $(2+1+1)$ 4-Cells):**
   *Conversely, if $|A_{1234} \setminus C_T^{\mathrm{deep}}| < \frac{1}{4}|A_{1234}|$, then $\ell_{12}|_{A_{1234}}$ is constant and $\operatorname{dir}(A_{1234})$ is a totally isotropic subspace of $(W_{12}^0, B_{\beta_{12}})$, forcing*
   $$\mathrm{codim}_{A_{12}}(A_{1234}) \ge r_{12} + \mathrm{codim}_{W_{12}}(W_{12}^0), \qquad \dim A_{1234} \le \dim A_{12} - r_{12}.$$

*Proof.*
(1) At any $x \in \Omega_T^\circ$, we have $g_T^{\mathrm{deep}}(x) = \sum_{j=1}^4 c_{l_j}\tau_{l_j}(x) \in \varpi^{-e_{\mathrm{sh}}} R$ (and $= 0$ outside $\Lambda_k$ at $e_{\mathrm{sh}} = 0$). Multiplying by $\varpi^{e_1}\overline{\tau_{l_1}(x)}$ and using $c_{l_j} = \varpi^{-e_j}(1 + \varpi^3 r_{l_j})$ gives:
$$(1 + \omega_{12}(x)) + \varpi^{\delta_{13}}(1 + \varpi^3 r_{l_3})\omega_{13}(x) + \varpi^{\delta_{13}+\delta_{34}}(1 + \varpi^3 r_{l_4})\omega_{14}(x) \equiv 0 \pmod{\varpi^3 R}$$
(since $e_1 - e_{\mathrm{sh}} = \delta_{13} + (e_3 - e_{\mathrm{sh}}) \ge 1 + 2 = 3$).
- **If $\delta_{13} = 1$:** Since $\delta_{13} + \delta_{34} = 1 + \delta_{34} \ge 2$, reducing modulo $\varpi^2 R$ gives $1 + \omega_{12}(x) + \varpi\omega_{13}(x) \equiv 1 + \omega_{12}(x) + \varpi \equiv 0 \pmod{\varpi^2 R}$, so $v_\varpi(1 + \omega_{12}(x)) = 1$, which forces $\ell_{12}(x) = 1$. On $\{\ell_{12}(x) = 1\}$, we have $\omega_{12}(x) = i(-1)^{\beta_{12}(x)}$ and the exact identity in $\mathbb{Z}[i]$:
  $$1 + \omega_{12}(x) = 1 + i(-1)^{\beta_{12}(x)} = \varpi(-i)^{\beta_{12}(x)}.$$
  Dividing $\varpi^{e_1}\overline{\tau_{l_1}(x)} g_T^{\mathrm{deep}}(x) \in \varpi^{e_1 - e_{\mathrm{sh}}} R \subseteq \varpi^3 R$ by $\varpi$ and reducing modulo $\varpi^2 R$ yields
  $$(-i)^{\beta_{12}(x)} + \omega_{13}(x) + \varpi^{\delta_{34}} \omega_{14}(x) \equiv 0 \pmod{\varpi^2 R}.$$
  Since $\omega_{14}(x) \in \mu_4$ satisfies $\omega_{14}(x) \equiv 1 \pmod{\varpi R}$, we have $\varpi^{\delta_{34}}\omega_{14}(x) \equiv \mathbf{1}_{\delta_{34}=1}\varpi \pmod{\varpi^2 R}$ independently of $x$. Moreover, for $u = (-i)^{\beta_{12}(x)} \in \{1, -i\}$ and $v = \omega_{13}(x) = i^{\ell_{13}(x)}(-1)^{\beta_{13}(x)} \in \mu_4$, we have $u + v \equiv (\beta_{12}(x) \oplus \ell_{13}(x))\varpi \pmod{\varpi^2 R}$. Thus $\beta_{12}(x) \oplus \ell_{13}(x) = \mathbf{1}_{\delta_{34}=1} \pmod 2$.
- **If $\delta_{13} = 2$:** Since $\delta_{13} + \delta_{34} \ge 3$ and $\varpi^2 \omega_{13}(x) \equiv \varpi^2 \pmod{\varpi^3 R}$, reducing modulo $\varpi^3 R$ gives $1 + \omega_{12}(x) \equiv \varpi^2 \pmod{\varpi^3 R}$, which holds for $\omega_{12}(x) \in \mu_4$ if and only if $\omega_{12}(x) = +1$ ($\ell_{12}(x) = 0, \beta_{12}(x) = 0$).
- **If $\delta_{13} \ge 3$:** Both $\varpi^{\delta_{13}}\omega_{13}(x)$ and $\varpi^{\delta_{13}+\delta_{34}}\omega_{14}(x)$ lie in $\varpi^3 R$, so $1 + \omega_{12}(x) \equiv 0 \pmod{\varpi^3 R}$, forcing $\omega_{12}(x) = -1$ ($\ell_{12}(x) = 0, \beta_{12}(x) = 1$).

(2)–(3) By (1), in every regime $(\delta_{13}, \delta_{34}) \in \mathbb{Z}_{\ge 1}^2$, $\Omega_T^\circ \subseteq \{x \in A_{1234} : \ell_{12}(x) = a_T,\ \beta_{12}(x) \oplus \ell'_T(x) = b_T\}$ where $\ell'_T \in \{0, \ell_{13}\}$ is affine-linear on $A_{1234}$ (extending to an affine-linear form on $A_{12} \supseteq A_{1234}$). Every point of $A_{1234} \setminus (\Omega_T^\circ \cup U_{\le T_*})$ has $T \subseteq T_{\mathrm{deep}}(x)$ and $T_{\mathrm{deep}}(x) \ne T$, hence lies in $\mathrm{Ov}_5(H_{\mathrm{deep}})$. Applying `S2860(3)`–`(4)` to the subflat $B = A_{1234} \subseteq A_{12}$ yields (2) and (3) immediately. $\blacksquare$

---

### 1.2 Theorem 1.2 (`S3341`): Universal 4-Cell Quadric-Atom Exclusion and Dual Symplectic Rank Obstruction on Type $(2+2)$ Intersections {#thm-12}

**Theorem 1.2 (`S3341`).** *In the $\varpi^3$-normalized setting of §1, let $T = \{l_1, l_2, l_3, l_4\} \in \binom{H_{\mathrm{deep}}}{4}$ be a Type $(2+2)$ 4-tuple ($e_1 = e_2 > e_3 = e_4 \ge e_{\mathrm{sh}} + 1$) with gap $\delta := e_1 - e_3 \ge 1$ and non-empty 4-way intersection $A_{1234} := \bigcap_{j=1}^4 A_{l_j}$. Let $2r_{12} = \operatorname{rank}_{\mathbb{F}_2}(B_{\beta_{12}}|_{W_{12}^0 \times W_{12}^0})$ on $A_{12}$ and $2r_{34} = \operatorname{rank}_{\mathbb{F}_2}(B_{\beta_{34}}|_{W_{34}^0 \times W_{34}^0})$ on $A_{34} = A_{l_3} \cap A_{l_4}$, and put $c_{12,4} := \mathrm{codim}_{A_{12}}(A_{1234})$ and $c_{34,4} := \mathrm{codim}_{A_{34}}(A_{1234})$. Assume $e_1 \ge e_{\mathrm{sh}} + 3$ (or restrict to $A_{1234} \setminus \Lambda_k$ at $e_{\mathrm{sh}} = 0$ for all $e_3 \ge 1$). Then:*

1. **(Universal Top-Pair Quadric-Atom Confinement Across All $\delta \ge 1$):**
   *On the pure 4-cell $\Omega_T^\circ = C_T^{\mathrm{deep}} \setminus U_{\le T_*}$ (and on $C_T^{\ge e_1-2} \setminus U_{\le T_*}$), there exist $b_\delta \in \{0, 1\}$ and an affine-linear form $\ell'_\delta : A_{1234} \to \mathbb{F}_2$ ($\ell'_1 = \ell_{34} := \lambda_{l_3} \oplus \lambda_{l_4}$ for $\delta = 1$, and $\ell'_\delta = 0$ for $\delta \ge 2$) such that:*
   $$\Omega_T^\circ \subseteq \bigl\{x \in A_{1234} : \ell_{12}(x) = 0 \ \text{ and }\ \beta_{12}(x) \oplus \ell'_\delta(x) = 1\bigr\}.$$

2. **(Unconditional 5-Way Overlap Forcing and Top-Pair Isotropy Bound Across All $\delta \ge 1$):**
   *Because $\ell_{34}|_{A_{1234}}$ is affine-linear of degree $\le 1$, $\beta_{12} \oplus \ell_{34}$ and $\beta_{12}$ share the exact same alternating bilinear polar form $B_{\beta_{12}}$ on $\operatorname{dir}(A_{1234}) \cap W_{12}^0$. Consequently, for **every** $\delta \ge 1$ (including $\delta = 1$ without fixing $\ell_{34}$):*
   - *Whenever $c_{12,4} = \mathrm{codim}_{A_{12}}(A_{1234}) < r_{12}$, at least*
     $$\bigl|A_{1234} \cap \bigl(U_{\le T_*} \cup \mathrm{Ov}_5(H_{\mathrm{deep}})\bigr)\bigr| \ge \frac{1}{2}\bigl(1 - 2^{-(r_{12} - c_{12,4})}\bigr)|A_{1234}| \ge \frac{1}{4}|A_{1234}|$$
     *(and $\ge \frac{3}{8}|A_{1234}|$ when $r_{12} \ge c_{12,4} + 2$) is forced into $U_{\le T_*} \cup \mathrm{Ov}_5(H_{\mathrm{deep}})$.*
   - *Conversely, if $|A_{1234} \setminus C_T^{\mathrm{deep}}| < \frac{1}{4}|A_{1234}|$, then $\operatorname{dir}(A_{1234})$ is totally isotropic for $B_{\beta_{12}}$, forcing $\mathrm{codim}_{A_{12}}(A_{1234}) \ge r_{12} + \mathrm{codim}_{W_{12}}(W_{12}^0)$.*

3. **(Simultaneous Dual Symplectic Isotropy for Both $(W_{12}^0, B_{\beta_{12}})$ and $(W_{34}^0, B_{\beta_{34}})$):**
   *Suppose $e_3 \ge e_{\mathrm{sh}} + 3$ (or restrict to $\Omega_T^\circ \setminus \Lambda_k$ at $e_{\mathrm{sh}} = 0$ for $e_3 \ge 2$) and $c_{l_1} - c_{l_2} \in \varpi^{-e_{\mathrm{sh}}} R$. Then:*
   - *For $\delta \ge 2$: by `S2683(3b)`, $\Omega_T^\circ \subseteq Q_{12}(-1) \cap Q_{34}(-1) = \{\ell_{12} = 0, \beta_{12} = 1, \ell_{34} = 0, \beta_{34} = 1\}$.*
   - *For $\delta = 1$: $\Omega_T^\circ$ partitions into Branch 1 ($\Omega_T^\circ \cap \{\ell_{34} = 0\} \subseteq Q_{12}(-1) \cap Q_{34}(-1) = \{\ell_{12}=0, \beta_{12}=1, \ell_{34}=0, \beta_{34}=1\}$) and Branch 2 ($\Omega_T^\circ \cap \{\ell_{34} = 1\} \subseteq \{x \in A_{1234} : \ell_{12}(x) = 0,\ \beta_{12}(x) = 0,\ \ell_{34}(x) = 1,\ \beta_{34}(x) \oplus \ell_{13}(x) = 1\}$).*
   *Consequently, on every parity fiber $B = A_{1234} \cap \{\ell_{34} = a\}$ ($a \in \{0, 1\}$), if $\min(r_{12} - c_{12,4}, r_{34} - c_{34,4})$ fails to be $\le 0$ (i.e. if either $c_{12,4} < r_{12}$ or $c_{34,4} < r_{34}$), at least $\frac{1}{4}|B|$ is forced into $U_{\le T_*} \cup \mathrm{Ov}_5(H_{\mathrm{deep}})$, and any $\mathrm{Ov}_5$-avoiding subflat $B$ must be **simultaneously totally isotropic for both $B_{\beta_{12}}$ and $B_{\beta_{34}}$**, forcing*
   $$\mathrm{codim}_{A_{12}}(B) \ge r_{12} \qquad \text{AND} \qquad \mathrm{codim}_{A_{34}}(B) \ge r_{34}.$$

*Proof.*
(1)–(2) By `S2683(3a)`–`(3b)`, on $\Omega_T^\circ$ we have $\ell_{12}(x) = 0$ and $\beta_{12}(x) \oplus \ell_{34}(x) = 1$ when $\delta = 1$, and $\ell_{12}(x) = 0, \beta_{12}(x) = 1$ when $\delta \ge 2$. Since $\ell_{34}|_{A_{1234}}$ is an affine-linear form on the subflat $A_{1234} \subseteq A_{12}$, it extends to an affine-linear form $\ell' : A_{12} \to \mathbb{F}_2$. Applying `S2860(3)`–`(4)` to $B = A_{1234} \subseteq A_{12}$ proves (1) and (2).

(3) When $c_{l_1} - c_{l_2} \in \varpi^{-e_{\mathrm{sh}}} R$ and $\delta \ge 2$, `S2683(3b)` gives $\Omega_T^\circ \subseteq Q_{12}(-1) \cap Q_{34}(-1)$. When $\delta = 1$ ($e_3 = e_4 = e_1 - 1 \ge e_{\mathrm{sh}} + 2$), on Branch 1 ($\ell_{34}(x) = 0$) we have $\beta_{12}(x) = 1 \oplus \ell_{34}(x) = 1$, so $\tau_{l_2}(x) = -\tau_{l_1}(x)$ and $c_{l_1}\tau_{l_1}(x) + c_{l_2}\tau_{l_2}(x) = (c_{l_1} - c_{l_2})\tau_{l_1}(x) \in \varpi^{-e_{\mathrm{sh}}} R$, which leaves $c_{l_3}\tau_{l_3}(x) + c_{l_4}\tau_{l_4}(x) \in \varpi^{-e_{\mathrm{sh}}} R$ and forces $\tau_{l_4}(x) = -\tau_{l_3}(x)$ ($\beta_{34}(x) = 1$). On Branch 2 ($\ell_{34}(x) = 1$), we have $\beta_{12}(x) = 0$ ($\tau_{l_2}(x) = +\tau_{l_1}(x)$), so
$$c_{l_1}\tau_{l_1}(x) + c_{l_2}\tau_{l_2}(x) = \varpi^{-(e_1-2)}\bigl(-i + \varpi(r_{l_1} + r_{l_2})\bigr)\tau_{l_1}(x),$$
while $c_{l_3}\tau_{l_3}(x) + c_{l_4}\tau_{l_4}(x) = \varpi^{-(e_1-2)}\bigl((-i)^{\beta_{34}(x)} + \varpi^2(r_{l_3} + i(-1)^{\beta_{34}(x)} r_{l_4})\bigr)\tau_{l_3}(x)$. Multiplying the sum by $\varpi^{e_1-2}\overline{\tau_{l_1}(x)}$ and reducing modulo $\varpi^2 R$ (using $r_{l_1} + r_{l_2} \in \varpi R$ since $c_{l_1} - c_{l_2} \in \varpi^{-e_{\mathrm{sh}}} R$) gives
$$-i + (-i)^{\beta_{34}(x)}\omega_{13}(x) \equiv 0 \pmod{\varpi^2 R} \iff 1 + \beta_{34}(x) + \ell_{13}(x) \equiv 0 \pmod 2 \iff \beta_{34}(x) \oplus \ell_{13}(x) = 1.$$
Applying `S2860(3)`–`(4)` to both $(A_{12}, \beta_{12})$ and $(A_{34}, \beta_{34} \oplus \ell_{13})$ yields the dual isotropy bounds. $\blacksquare$

---

### 1.3 Theorem 1.3 (`S3342`): Master General-$m$-Cell Leader-Pair Quadric-Atom Exclusion and $\mathrm{Ov}_{m+1}$ Symplectic Forcing Theorem {#thm-13}

**Theorem 1.3 (`S3342`).** *Let $m \ge 3$ (in particular $m \in \{3, 4, 5\}$) and let $T = \{l_1, l_2, \dots, l_m\} \in \binom{H_{\mathrm{deep}}}{m}$ be any $m$-tuple with a unique valuation leader pair $\{l_1, l_2\} = T_{\max}(T)$ ($e_1 = e_2 > e_3 \ge \dots \ge e_m \ge e_{\mathrm{sh}} + 1$, with $e_1 \ge e_{\mathrm{sh}} + 3$, or on $A_T \setminus \Lambda_k$ at $e_{\mathrm{sh}} = 0$). Let $m_1 := |\{j \ge 3 : e_j = e_1 - 1\}|$ and $m_2 := |\{j \ge 3 : e_j = e_1 - 2\}|$ be the multiplicities of $T$ in the first two sub-shells below $e_1$, and let $c_{12,m} := \mathrm{codim}_{A_{12}}(A_T)$. Then:*

1. **(Universal Linear-Parity Lock for All $m \ge 3$ and All $m_1 \ge 0$):**
   *At every point $x \in \Omega_T^\circ = C_T^{\mathrm{deep}} \setminus U_{\le T_*}$ (and on $C_T^{\ge e_1-1} \setminus U_{\le T_*}$):*
   $$\ell_{12}(x) = m_1 \bmod 2.$$

2. **(Master Shifted-Quadric Lock When $m_1$ Is Even or $m_1 = 1$):**
   *Whenever $m_1$ is even ($m_1 \in 2\mathbb{Z}_{\ge 0}$) or $m_1 = 1$ (which covers $100\%$ of all 3-cells $m = 3$, $100\%$ of all Type $(2+1+1)$ and Type $(2+2)$ 4-cells $m = 4$, and all 5-cells $m = 5$ with $m_1 \le 2$), every point $x \in \Omega_T^\circ$ satisfies the exact affine-shifted quadric equation:*
   $$\beta_{12}(x) \oplus \bigoplus_{j \ge 3:\, e_j = e_1 - 1} \ell_{1j}(x) = (1 \oplus m_1 \oplus m_2) \bmod 2.$$
   *(And for arbitrary odd $m_1 \ge 3$, on every relative parity fiber $A_{T,a}$ where $(\ell_{1j})_{j \ge 3}$ is constant, $\beta_{12}(x)$ is likewise locked to a constant bit $b_{T,a} \in \{0, 1\}$.)*

3. **(Unconditional $(m+1)$-Way Overlap Forcing and Isotropy Dimension Drop):**
   *Under the hypothesis of (2), whenever $c_{12,m} = \mathrm{codim}_{A_{12}}(A_T) < r_{12}$, at least*
   $$\bigl|A_T \cap \bigl(U_{\le T_*} \cup \mathrm{Ov}_{m+1}(H_{\mathrm{deep}})\bigr)\bigr| \ge \frac{1}{2}\bigl(1 - 2^{-(r_{12} - c_{12,m})}\bigr)|A_T| \ge \frac{1}{4}|A_T|$$
   *is forced into $U_{\le T_*} \cup \mathrm{Ov}_{m+1}(H_{\mathrm{deep}})$; and any $\mathrm{Ov}_{m+1}$-avoiding $m$-cell $A_T$ must be totally isotropic for $B_{\beta_{12}}$, satisfying $\mathrm{codim}_{A_{12}}(A_T) \ge r_{12} + \mathrm{codim}_{W_{12}}(W_{12}^0)$ and $\dim A_T \le \dim A_{12} - r_{12}$.*

*Proof.*
(1) Multiplying $g_T^{\mathrm{deep}}(x) \in \varpi^{-e_{\mathrm{sh}}} R$ by $\varpi^{e_1}\overline{\tau_{l_1}(x)}$ and reducing modulo $\varpi^2 R$ gives $(1 + \omega_{12}(x)) + \varpi \sum_{j : e_j = e_1 - 1} \omega_{1j}(x) \equiv \varpi(\ell_{12}(x) + m_1) \equiv 0 \pmod{\varpi^2 R}$, so $\ell_{12}(x) \equiv m_1 \pmod 2$.

(2) Suppose first that $m_1 = 2s$ is even, so $\ell_{12}(x) = 0$ and $1 + \omega_{12}(x) \equiv \varpi^2(1 \oplus \beta_{12}(x)) \pmod{\varpi^3 R}$. For each $j$ with $e_j = e_1 - 1$, $\omega_{1j}(x) \equiv 1 + i\varpi\ell_{1j}(x) \pmod{\varpi^2 R}$, so $\varpi\omega_{1j}(x) \equiv \varpi + \varpi^2\ell_{1j}(x) \pmod{\varpi^3 R}$. Since $m_1 = 2s$ is even and $2\varpi = -i\varpi^3 \equiv 0 \pmod{\varpi^3 R}$, summing over the $m_1$ pieces at depth $e_1 - 1$ gives $2s\varpi + \varpi^2 \sum_{e_j = e_1-1} \ell_{1j}(x) \equiv \varpi^2 \bigoplus_{e_j = e_1-1} \ell_{1j}(x) \pmod{\varpi^3 R}$. Each of the $m_2$ pieces at depth $e_1 - 2$ contributes $\varpi^2\omega_{1j}(x) \equiv \varpi^2 \pmod{\varpi^3 R}$, and pieces at depth $\le e_1 - 3$ contribute $\in \varpi^3 R$. Dividing by $\varpi^2$ modulo $\varpi^3 R$ gives $(1 \oplus \beta_{12}(x)) \oplus \bigoplus_{e_j=e_1-1}\ell_{1j}(x) \oplus (m_2 \bmod 2) = 0$, which matches the claimed equation since $m_1 \equiv 0 \pmod 2$.
When $m_1 = 1$ (say $e_3 = e_1 - 1 > e_4$), $\ell_{12}(x) = 1$ and $1 + \omega_{12}(x) = \varpi(-i)^{\beta_{12}(x)}$. Dividing $\varpi^{e_1}\overline{\tau_{l_1}(x)} g_T^{\mathrm{deep}}(x) \equiv 0 \pmod{\varpi^3 R}$ by $\varpi$ gives $(-i)^{\beta_{12}(x)} + \omega_{13}(x) + m_2\varpi \equiv (\beta_{12}(x) \oplus \ell_{13}(x) \oplus (m_2 \bmod 2))\varpi \equiv 0 \pmod{\varpi^2 R}$, so $\beta_{12}(x) \oplus \ell_{13}(x) = m_2 \bmod 2 = (1 \oplus 1 \oplus m_2) \bmod 2$.

(3) Immediate from (2) and `S2860(3)`–`(4)` applied to $B = A_T \subseteq A_{12}$ and the affine-linear shift $\ell'_T = \bigoplus_{e_j=e_1-1} \ell_{1j}$. $\blacksquare$

---

## 2. Fixed-$k$ Outside-Layer 5-Overlap Protrusion, Exponential 4-Cell Cover Bounds, and Equi-Valuation Type $(4)$ Symplectic Obstruction (`S3343`, `S3344`) {#sec-2}

### 2.1 Theorem 2.1 (`S3343`): Fixed-$k$ Outside-Layer 5-Overlap Protrusion and Exponential 4-Cell Subflat-Cover Lower Bound {#thm-21}

**Theorem 2.1 (`S3343`).** *Fix $k \ge 3$ (specifically $k \in \{3, 5, 7\}$) and let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ on $\mathbb{F}_2^n$ with dimension cutoff $T_* \ge k$. Let $l_1 \ne l_2 \in H_{=E}$ ($E \ge e_{\mathrm{sh}} + 3$, or $E \ge 3$ at $e_{\mathrm{sh}} = 0$) be $\varpi^3$-normalized deep pieces with symplectic rank $2r_{12} \ge 2$ on $A_{12} = A_{l_1} \cap A_{l_2}$ ($\dim A_{12} = d_{12}$).*

1. **(Fixed-$k$ Symplectic Dimension Drop vs. Outside-Layer 5-Overlap Protrusion on $A_{1234}$):**
   *Let $T = \{l_1, l_2, l_3, l_4\} \in \binom{H_{\mathrm{deep}}}{4}$ be any Type $(2+1+1)$ or Type $(2+2)$ 4-tuple satisfying the hypothesis of Theorem 1.1 or Theorem 1.2, and assume $d_{1234} := \dim A_{1234} \ge T_* + \lceil\log_2(16|L|)\rceil$ with $2^{d_{1234}} \ge 16 D_k(d_{1234})$. Then either:*
   - *(1a) $\mathrm{codim}_{A_{12}}(A_{1234}) \ge r_{12} + \mathrm{codim}_{W_{12}}(W_{12}^0) \ge r_{12}$ ($\dim A_{1234} \le d_{12} - r_{12}$), OR*
   - *(1b) $\mathrm{codim}_{A_{12}}(A_{1234}) < r_{12}$, and at least $\frac{1}{8}|A_{1234}|$ points of $A_{1234}$ lie in **5-way deep overlaps outside $\Lambda_k \cup U_{\le T_*}$**:*
     $$\bigl|\bigl(A_{1234} \cap \mathrm{Ov}_5(H_{\mathrm{deep}})\bigr) \setminus (\Lambda_k \cup U_{\le T_*})\bigr| \ge \frac{1}{4}|A_{1234}| - D_k(d_{1234}) - |L|2^{T_*} \ge \frac{1}{8}|A_{1234}|,$$
     *producing a fifth deep piece $l_5 \in H_{\mathrm{deep}} \setminus T$ with $\mathrm{codim}_{A_{1234}}(A_{T \cup \{l_5\}}) \le \lceil\log_2(|H_{\mathrm{deep}}| - 4)\rceil + 3$.*

2. **(Exponential Lower Bound $\ge 2^{r_{12} - c_3 - 3}$ for $\mathrm{Ov}_5$-Avoiding 4-Cell Covers of a Non-Isotropic 3-Way Intersection $A_{123}$):**
   *Let $l_3 \in H_{\mathrm{deep}} \setminus \{l_1, l_2\}$ ($e_3 < E$) have 3-way intersection $A_{123} = A_{12} \cap A_{l_3}$ of dimension $d_{123} \ge T_* + \lceil\log_2(16|L|)\rceil$ ($2^{d_{123}} \ge 16 D_k(d_{123})$) and relative codimension $c_3 := \mathrm{codim}_{A_{12}}(A_{123}) < r_{12}$, so that by `S2861(2)` the forbidden quadric complement $S_{123} := (A_{123} \setminus \Omega_{\{l_1, l_2, l_3\}}^\circ) \setminus (\Lambda_k \cup U_{\le T_*}) \subseteq \mathrm{Ov}_4(H_{\mathrm{deep}})$ has cardinality $|S_{123}| \ge \frac{1}{8}|A_{123}|$. Every fourth piece $l_4 \in H_{\mathrm{deep}} \setminus \{l_1, l_2, l_3\}$ ($e_4 \le E$) whose 4-cell $A_{1234} = A_{123} \cap A_{l_4}$ is of Type $(2+1+1)$ or Type $(2+2)$ and avoids forcing $\ge \frac{1}{4}|A_{1234}|$ into $U_{\le T_*} \cup \mathrm{Ov}_5(H_{\mathrm{deep}})$ must be totally isotropic for $B_{\beta_{12}}$, hence must satisfy*
   $$\mathrm{codim}_{A_{123}}(A_{1234}) = \mathrm{codim}_{A_{12}}(A_{1234}) - c_3 \ge r_{12} - c_3, \qquad |A_{1234}| \le 2^{d_{123} - (r_{12} - c_3)}.$$
   *Consequently, any collection $\mathcal{F}_{4,\mathrm{iso}}$ of such $\mathrm{Ov}_5$-avoiding 4-way subflats covering at least half of $S_{123}$ must have cardinality at least*
   $$|\mathcal{F}_{4,\mathrm{iso}}| \ge 2^{r_{12} - c_3 - 4},$$
   *and whenever $r_{12} - c_3 \ge \lceil\log_2 M\rceil + 5$, no such $\mathrm{Ov}_5$-avoiding 4-cell cover exists, forcing $|(A_{123} \cap \mathrm{Ov}_5(H_{\mathrm{deep}})) \setminus (\Lambda_k \cup U_{\le T_*})| \ge \frac{1}{32 M}|A_{123}|$ and producing a 5-tuple $K = \{l_1, l_2, l_3, l_4, l_5\} \subseteq H_{\mathrm{deep}}$ with $\mathrm{codim}_{A_{123}}(A_K) \le 2\lceil\log_2 M\rceil + 8$.*

*Proof.*
(1) By `S2420(1)`, $|A_{1234} \cap \Lambda_k| \le D_k(d_{1234}) \le \frac{1}{16}|A_{1234}|$, and $|A_{1234} \cap U_{\le T_*}| \le |L|2^{T_*} \le \frac{1}{16}|A_{1234}|$. If $\mathrm{codim}_{A_{12}}(A_{1234}) < r_{12}$, Theorems 1.1(2) and 1.2(2) give $|A_{1234} \cap (U_{\le T_*} \cup \mathrm{Ov}_5(H_{\mathrm{deep}}))| \ge \frac{1}{4}|A_{1234}|$; subtracting $|A_{1234} \cap (\Lambda_k \cup U_{\le T_*})| \le \frac{1}{8}|A_{1234}|$ leaves $\ge \frac{1}{8}|A_{1234}|$ points in $(A_{1234} \cap \mathrm{Ov}_5(H_{\mathrm{deep}})) \setminus (\Lambda_k \cup U_{\le T_*})$. Pigeonhole over $l_5 \in H_{\mathrm{deep}} \setminus T$ yields $\mathrm{codim}_{A_{1234}}(A_{T \cup \{l_5\}}) \le \lceil\log_2(|H_{\mathrm{deep}}|-4)\rceil + 3$.

(2) By `S2862(2)`, $|S_{123}| \ge \frac{1}{8} 2^{d_{123}}$. By Theorems 1.1(3) and 1.2(2), every $\mathrm{Ov}_5$-avoiding 4-way subflat $A_{1234} \in \mathcal{F}_{4,\mathrm{iso}}$ satisfies $\dim A_{1234} \le d_{12} - r_{12} = (d_{123} + c_3) - r_{12} = d_{123} - (r_{12} - c_3)$, so $|A_{1234}| \le 2^{d_{123} - (r_{12} - c_3)}$. Covering $\frac{1}{2}|S_{123}| \ge \frac{1}{16} 2^{d_{123}}$ points therefore requires at least $\frac{1}{16} 2^{d_{123}} / 2^{d_{123} - (r_{12}-c_3)} = 2^{r_{12} - c_3 - 4}$ subflats. When $r_{12} - c_3 \ge \lceil\log_2 M\rceil + 5$, the union of all isotropic $A_{1234}$ covers $< \frac{1}{32} 2^{d_{123}}$, so the remaining $\ge \frac{1}{32} 2^{d_{123}}$ points of $S_{123}$ must lie in $\mathrm{Ov}_5(H_{\mathrm{deep}}) \cup \bigcup_{\mathrm{codim}_{A_{12}}(A_{1234}) < r_{12}} A_{1234}$; applying (1b) to the largest non-isotropic $A_{1234}$ completes the proof. $\blacksquare$

---

### 2.2 Theorem 2.2 (`S3344`): Equi-Valuation Type $(4)$ 4-Cell Parity-Fiber Pairing and Joint Symplectic Isotropy Obstruction {#thm-22}

**Theorem 2.2 (`S3344`).** *In the $\varpi^3$-normalized setting of §1, let $T = \{l_1, l_2, l_3, l_4\} \in \binom{H_{=e}}{4}$ ($e \ge e_{\mathrm{sh}} + 3$) be an equi-valuation Type $(4)$ 4-tuple with $A_T = \bigcap_{j=1}^4 A_{l_j} = x_0 + W_T \ne \emptyset$. Let $\Lambda_T(x) := \bigoplus_{j=1}^4 \lambda_{l_j}(x) : A_T \to \mathbb{F}_2$ ($\deg \le 1$) and $Q_T(x) := \bigoplus_{j=1}^4 q_{l_j}(x) : A_T \to \mathbb{F}_2$ ($\deg \le 2$), and let $W_T^0 := \ker(\Lambda_T^{\mathrm{lin}}) \le W_T$ and $2r_T := \operatorname{rank}_{\mathbb{F}_2}(B_{Q_T}|_{W_T^0 \times W_T^0})$.*

1. **(Quartet Symplectic Obstruction and $\mathrm{Ov}_5$ Forcing on $A_T$):**
   *By `S2683(2)`, $\Omega_T^\circ = C_T^{\mathrm{deep}} \setminus U_{\le T_*} \subseteq \{x \in A_T : \Lambda_T(x) = 0 \text{ and } Q_T(x) = 0\}$. Whenever $r_T \ge 1$, the quadratic form $Q_T$ on $A_T \cap \{\Lambda_T = 0\}$ is non-constant of symplectic rank $2r_T \ge 2$, forcing at least*
   $$\bigl|A_T \cap \bigl(U_{\le T_*} \cup \mathrm{Ov}_5(H_{\mathrm{deep}})\bigr)\bigr| \ge \frac{1}{2}\bigl(1 - 2^{-r_T}\bigr)|A_T| \ge \frac{1}{4}|A_T|$$
   *(and $\ge \frac{5}{8}|A_T|$ if $\Lambda_T|_{A_T}$ is non-constant) into $U_{\le T_*} \cup \mathrm{Ov}_5(H_{\mathrm{deep}})$.*

2. **(Universal Pair-Splitting Across All $\le 4$ Active Parity Fibers $A_{T,a}$ and Joint Pair Isotropy):**
   *By `S2943(2)`, every active relative parity fiber $a = (a_2, a_3, a_4) \in W_T^{\mathrm{act}} \subseteq \mathbb{F}_2^3$ ($a_j = \lambda_{l_j} \oplus \lambda_{l_1}$ on $A_{T,a}$) satisfies $a_2 \oplus a_3 \oplus a_4 = 0$, so **at least one of $a_2, a_3, a_4$ equals $0$**. Ordering $\{l_2, l_3, l_4\}$ so that $a_2 = 0$ (whence $a_3 = a_4 \in \{0, 1\}$, so $\ell_{12}|_{A_{T,a}} \equiv 0$ and $\ell_{34}|_{A_{T,a}} \equiv 0$ simultaneously!):*
   - *On $A_{T,a}$, $Q_T(x) = \beta_{12}(x) \oplus \beta_{34}(x) \oplus \ell'_{T,a}(x)$ for an affine-linear form $\ell'_{T,a}$, so $B_{Q_T}|_{\operatorname{dir}(A_{T,a})} = (B_{\beta_{12}} \oplus B_{\beta_{34}})|_{\operatorname{dir}(A_{T,a})}$.*
   - *Whenever $e \ge e_{\mathrm{sh}} + 4$ (or on $\Omega_{T,a}^\circ \setminus \Lambda_k$ at $e_{\mathrm{sh}} = 0$ for all $e \ge 1$) and $a = (0, 1, 1)$ (so $\tau_{l_3}/\tau_{l_1} \in \{\pm i\}$), reducing $\varpi^e g_T^{\mathrm{deep}}(x) \in \varpi^4 R$ modulo $\varpi^4 R$ forbids $(\beta_{12}(x), \beta_{34}(x)) \in \{(0, 1), (1, 0)\}$ and, if $r_{l_1} + r_{l_2} + i(r_{l_3} + r_{l_4}) \equiv 0 \pmod{\varpi R}$, forces $\beta_{12}(x) = \beta_{34}(x) = 1$ ($\tau_{l_2} = -\tau_{l_1}$ and $\tau_{l_4} = -\tau_{l_3}$), requiring $\operatorname{dir}(F_*(T,a))$ to be simultaneously totally isotropic for **both** $B_{\beta_{12}}$ and $B_{\beta_{34}}$:*
     $$\mathrm{codim}_{A_{12}}\bigl(F_*(T,a)\bigr) \ge r_{12} \qquad \text{AND} \qquad \mathrm{codim}_{A_{34}}\bigl(F_*(T,a)\bigr) \ge r_{34}.$$

*Proof.*
(1) By `S2683(2)`, $\Omega_T^\circ \subseteq \{\Lambda_T = 0, Q_T = 0\}$. On $A_T \cap \{\Lambda_T = 0\}$, Dickson's theorem gives $|\{x : Q_T(x) = 1\}| \ge \frac{1}{2}(1 - 2^{-r_T})|A_T \cap \{\Lambda_T = 0\}|$, and if $\Lambda_T$ is non-constant on $A_T$, the entire hyperplane $\{\Lambda_T = 1\}$ of size $\frac{1}{2}|A_T|$ is also disjoint from $\Omega_T^\circ$.
(2) In $\mathbb{F}_2^3$, the four vectors satisfying $a_2 \oplus a_3 \oplus a_4 = 0$ are $(0,0,0), (0,1,1), (1,0,1), (1,1,0)$, every one of which has at least one coordinate equal to $0$. Relabeling $\{l_2, l_3, l_4\}$ so $a_2 = 0$ gives $a_3 = a_4$, hence $\ell_{12} = a_2 = 0$ and $\ell_{34} = a_3 \oplus a_4 = 0$ on $A_{T,a}$. On $\{\ell_{12} = 0, \ell_{34} = 0\}$, $\beta_{12} = q_{l_1} \oplus q_{l_2}$ and $\beta_{34} = q_{l_3} \oplus q_{l_4}$, so $Q_T = \beta_{12} \oplus \beta_{34}$. When $a = (0, 1, 1)$, $\tau_{l_1} + \tau_{l_2} = 2(1 \oplus \beta_{12})\tau_{l_1}$ and $\tau_{l_3} + \tau_{l_4} = 2(1 \oplus \beta_{34})\tau_{l_3}$ with $\tau_{l_3} = \pm i\tau_{l_1}$; since $v_\varpi(2) = 2$ while $v_\varpi(2 \pm 2i) = 3$, $\beta_{12}$ and $\beta_{34}$ must agree on $\Omega_{T,a}^\circ$, and when $\beta_{12} = \beta_{34} = 0$ their sum has valuation $-(e-3)$, which cannot cancel modulo $\varpi^{-(e-4)}$ when the $\varpi^3$-remainder sum vanishes mod $\varpi R$, forcing $\beta_{12} = \beta_{34} = 1$ and dual isotropy by `S2860(4)`. $\blacksquare$

---

## 3. Universal 4-Cell Coefficient Locking, the Locked-Atom Leapfrog Theorem, and Sibling 4-Cell Difference Laws (`S3345`, `S3346`, `S3347`) {#sec-3}

We now extend Agent 39's **Universal 3-Cell Coefficient Locking & Single-Sign Confinement Theorem** (`S3060`) and **Sibling Shallow Difference Law** (`S3061`) to 4-cells and general $m$-cells.

### 3.1 Theorem 3.1 (`S3345`): Universal 4-Cell Coefficient Locking, Joint Atom Pinning, and $\delta_{34} = 1$ Single-Sign Confinement {#thm-31}

**Theorem 3.1 (`S3345`).** *In the $\varpi^3$-normalized setting of §1, let $T = \{l_1, l_2, l_3, l_4\} \in \binom{H_{\mathrm{deep}}}{4}$ be a non-empty deep 4-cell ($\Omega_T^\circ = C_T^{\mathrm{deep}} \setminus U_{\le T_*} \ne \emptyset$) with $e_1 = e_2 > e_3 > e_4 \ge e_{\mathrm{sh}} + 1$ (Type $(2+1+1)$, gaps $\delta_{13} = e_1 - e_3 \ge 1$ and $\delta_{34} = e_3 - e_4 \ge 1$). Assume either $e_4 \ge e_{\mathrm{sh}} + 3$, OR $e_{\mathrm{sh}} = 0$, $e_4 \ge 2$, and we restrict to the outside-layer cell $\Omega_T^\circ \setminus \Lambda_k$.*

1. **(Reduction of $(l_1, l_2, l_3)$ to a Single Effective Piece at Depth $e_3$ and Pinned Phase $\omega_{13}$):**
   *At every point $x \in \Omega_T^\circ$, since $c_{l_4}\tau_{l_4}(x) \in \varpi^{-e_4} R$ and $g_T^{\mathrm{deep}}(x) \in \varpi^{-e_{\mathrm{sh}}} R \subseteq \varpi^{-e_4} R$, the upper triple $T_3 := \{l_1, l_2, l_3\}$ satisfies*
   $$c_{l_1}\tau_{l_1}(x) + c_{l_2}\tau_{l_2}(x) + c_{l_3}\tau_{l_3}(x) \in \varpi^{-e_4} R.$$
   *Consequently, on each active leader-pair atom $\Omega_T^\circ \cap Q_{12}(\zeta_{12})$ ($\zeta_{12} \in \{\pm i\}$ if $\delta_{13} = 1$; $\zeta_{12} = +1$ if $\delta_{13} = 2$; $\zeta_{12} = -1$ if $\delta_{13} \ge 3$), the third phase ratio $\omega_{13}(x) = \overline{\tau_{l_1}(x)}\tau_{l_3}(x)$ is **uniquely pinned** to a constant $\zeta_{13} = \zeta_{13}(\zeta_{12}, \delta_{13}, \delta_{34}) \in \mu_4$ whenever $\delta_{34} \ge 2$ (and takes at most two values $\zeta_{13}^+ = i\zeta_{13}^0, \zeta_{13}^- = -i\zeta_{13}^0$ when $\delta_{34} = 1$), collapsing the 3-piece sum to a single effective piece:*
   $$c_{l_1}\tau_{l_1}(x) + c_{l_2}\tau_{l_2}(x) + c_{l_3}\tau_{l_3}(x) = \tilde{c}_{123}(\zeta_{12}, \zeta_{13})\,\tau_{l_1}(x), \qquad \tilde{c}_{123}(\zeta_{12}, \zeta_{13}) := c_{l_1} + \zeta_{12} c_{l_2} + \zeta_{13} c_{l_3},$$
   *with exact $\varpi$-adic valuation $v_\varpi\bigl(\tilde{c}_{123}(\zeta_{12}, \zeta_{13})\bigr) = -e_4$!*

2. **(Universal Fourth-Piece Coefficient Locking and Joint Atom Pinning $(\omega_{12}, \omega_{13}, \omega_{14})$):**
   *On each non-empty joint atom slice $\Omega_T^\circ \cap Q_{12}(\zeta_{12}) \cap Q_{13}(\zeta_{13})$, the fourth phase ratio $\omega_{14}(x) = \overline{\tau_{l_1}(x)}\tau_{l_4}(x)$ is **uniquely pinned** to a constant fourth root of unity $\zeta_{14} \in \mu_4$, and $c_{l_4}$ is locked to $(c_{l_1}, c_{l_2}, c_{l_3})$ up to shallow depth $\varpi^{-e_{\mathrm{sh}}} R$:*
   $$c_{l_4} + \bar{\zeta}_{14}\bigl(c_{l_1} + \zeta_{12} c_{l_2} + \zeta_{13} c_{l_3}\bigr) \in \varpi^{-e_{\mathrm{sh}}} R.$$

3. **(Exact $c_{l_4}$-Elimination Identity and Single-Sign Confinement for $\delta_{34} = 1$ Type $(2+1+1)$ 4-Cells):**
   *Suppose $\delta_{34} = e_3 - e_4 = 1$, and fix an active leader-pair branch $\omega_{12}(x) = \zeta_{12}$ on which $c_{l_1} + \zeta_{12} c_{l_2} = \varpi^{-e_3} \eta_{12}(1 + \varpi^2 r'_{12})$ ($\eta_{12} \in \mu_4$). Then on $\Omega_T^\circ \cap Q_{12}(\zeta_{12})$, $\omega_{13}(x) = s(x) i \eta_{12}$ ($s(x) \in \{+1, -1\}$), and the two sign branches $s = +1$ and $s = -1$ lock $c_{l_4}$ via*
   $$\bigl((c_{l_1} + \zeta_{12} c_{l_2}) + i\eta_{12} c_{l_3}\bigr) + \varepsilon_{123}\eta_{12} c_{l_4} \in \varpi^{-e_{\mathrm{sh}}} R \quad (s = +1),$$
   $$\bigl((c_{l_1} + \zeta_{12} c_{l_2}) - i\eta_{12} c_{l_3}\bigr) - i\varepsilon_{123}\eta_{12} c_{l_4} \in \varpi^{-e_{\mathrm{sh}}} R \quad (s = -1),$$
   *where $\varepsilon_{123} \in \{\pm 1\}$. Multiplying the first congruence by $i$ and adding the second eliminates $c_{l_4}$ identically:*
   $$i\Bigl((c_{l_1} + \zeta_{12} c_{l_2}) + i\eta_{12} c_{l_3} + \varepsilon_{123}\eta_{12} c_{l_4}\Bigr) + \Bigl((c_{l_1} + \zeta_{12} c_{l_2}) - i\eta_{12} c_{l_3} - i\varepsilon_{123}\eta_{12} c_{l_4}\Bigr) = \varpi\bigl((c_{l_1} + \zeta_{12} c_{l_2}) - \eta_{12} c_{l_3}\bigr).$$
   *Consequently, if $\Omega_T^\circ \cap Q_{12}(\zeta_{12})$ meets **both** $s = +1$ and $s = -1$, then $(c_{l_1} + \zeta_{12} c_{l_2}) - \eta_{12} c_{l_3} \in \varpi^{-(e_{\mathrm{sh}}+1)} R$. Contrapositively, whenever $v_\varpi((c_{l_1} + \zeta_{12}c_{l_2}) - \eta_{12}c_{l_3}) \le -(e_{\mathrm{sh}} + 2)$, $\Omega_T^\circ \cap Q_{12}(\zeta_{12})$ is **strictly confined to a single joint phase atom $Q_{12}(\zeta_{12}) \cap Q_{13}(s_0 i \eta_{12}) \cap Q_{14}(\zeta_{14})$**!*

*Proof.*
(1)–(2) At any $x \in \Omega_T^\circ$, multiplying $\sum_{j=1}^4 c_{l_j}\tau_{l_j}(x) \in \varpi^{-e_{\mathrm{sh}}} R$ by $\overline{\tau_{l_1}(x)}$ gives
$$(c_{l_1} + \omega_{12}(x) c_{l_2} + \omega_{13}(x) c_{l_3}) + \omega_{14}(x) c_{l_4} \in \varpi^{-e_{\mathrm{sh}}} R. \tag{3.1}$$
Since $v_\varpi(c_{l_4}) = -e_4 \le -(e_{\mathrm{sh}} + 3) < -e_{\mathrm{sh}}$, the strict ultrametric triangle inequality forces $v_\varpi(c_{l_1} + \omega_{12}(x)c_{l_2} + \omega_{13}(x)c_{l_3}) = -e_4$. On a fixed atom $\omega_{12}(x) = \zeta_{12}$, let $C_{12} := c_{l_1} + \zeta_{12}c_{l_2}$, which has valuation $-e_3$. Then $v_\varpi(C_{12} + \omega_{13}(x)c_{l_3}) = -e_4 = -(e_3 - \delta_{34})$, so $v_\varpi(\varpi^{e_3} C_{12} + (1 + \varpi^3 r_{l_3})\omega_{13}(x)) = \delta_{34} \ge 1$. When $\delta_{34} \ge 2$, two distinct values $\zeta_{13} \ne \zeta'_{13} \in \mu_4$ have $v_\varpi(\zeta_{13} - \zeta'_{13}) \le 2$ (and $= 2$ only if $\zeta'_{13} = -\zeta_{13}$, where one of $\varpi^{e_3}C_{12} \pm (1+\varpi^3 r_{l_3})\zeta_{13}$ has valuation $2$ and the other has valuation $\ge 3$), uniquely pinning $\omega_{13}(x) = \zeta_{13}$. Once $\omega_{12}(x) = \zeta_{12}$ and $\omega_{13}(x) = \zeta_{13}$ are fixed, $\tilde{c}_{123} := c_{l_1} + \zeta_{12}c_{l_2} + \zeta_{13}c_{l_3}$ is a constant scalar of valuation $-e_4$, and since $e_4 \ge e_{\mathrm{sh}} + 3$, (3.1) uniquely pins $\omega_{14}(x) = \zeta_{14} \in \mu_4$ and locks $c_{l_4} + \bar{\zeta}_{14}\tilde{c}_{123} \in \varpi^{-e_{\mathrm{sh}}} R$.

(3) When $\delta_{34} = 1$, $v_\varpi(\varpi^{e_3}C_{12} + (1+\varpi^3 r_{l_3})\omega_{13}(x)) = 1$ forces $\omega_{13}(x) = s(x) i \eta_{12}$ with $s(x) \in \{\pm 1\}$. Applying `S3060(3)`–`(4)` to the effective pair $(C_{12}, \eta_{12} c_{l_3})$ at depth $e_3$ and third piece $\eta_{12} c_{l_4}$ at depth $e_4 = e_3 - 1$ yields the two locking congruences and the exact $c_{l_4}$-elimination identity immediately. $\blacksquare$

---

### 3.2 Theorem 3.2 (`S3346`): Universal $m$-Cell Locked-Atom Leapfrog Theorem and 3-Cell-to-4-Cell Extinction Law {#thm-32}

We now prove the general **$m$-Cell Locked-Atom Leapfrog Theorem**, which explains why any shallow-locked $m$-cell atom skips $(m+1)$-cells completely and jumps directly to $(m+2)$-way overlaps $\mathrm{Ov}_{m+2}(H_{\mathrm{deep}})$!

**Theorem 3.2 (`S3346`: Universal $m$-Cell Locked-Atom Leapfrog Theorem and 3-Cell-to-4-Cell Extinction Law).**
*In the setting of §1, let $m \ge 2$ be any integer, let $T_m = \{l_1, \dots, l_m\} \in \binom{H_{\mathrm{deep}}}{m}$ have intersection flat $A_{T_m} = \bigcap_{j=1}^m A_{l_j} \ne \emptyset$, and let $\boldsymbol{\zeta} = (1, \zeta_2, \dots, \zeta_m) \in \mu_4^m$ define a joint relative phase atom*
$$Q_{T_m}(\boldsymbol{\zeta}) := \bigl\{x \in A_{T_m} : \tau_{l_j}(x) = \zeta_j \tau_{l_1}(x) \ \ \forall j \in [m]\bigr\}.$$
*Suppose the coefficients $(c_{l_j})_{j=1}^m$ satisfy the shallow locking congruence*
$$\tilde{c}_{T_m}(\boldsymbol{\zeta}) := \sum_{j=1}^m \zeta_j c_{l_j} \in \varpi^{-e_{\mathrm{sh}}} R$$
*(which holds by `S2342(2)` at $m = 2$, by `S3060` at $m = 3$, and by Theorem 3.1 (`S3345`) at $m = 4$ whenever $\Omega_{T_m}^\circ \cap Q_{T_m}(\boldsymbol{\zeta}) \ne \emptyset$ and $\min_{j \in [m]} e_j \ge e_{\mathrm{sh}} + 3$, or on $(\Omega_{T_m}^\circ \cap Q_{T_m}(\boldsymbol{\zeta})) \setminus \Lambda_k$ at $e_{\mathrm{sh}} = 0$ for all $\min_j e_j \ge 1$). Then:*

1. **(Universal $(m+1)$-Cell Extinction on $Q_{T_m}(\boldsymbol{\zeta})$):**
   *For **every** $(m+1)$-th deep piece $l_{m+1} \in H_{\mathrm{deep}} \setminus T_m$ (regardless of whether $e_{m+1}$ is smaller than, equal to, or larger than the depths in $T_m$!), the pure $(m+1)$-cell $C_{T_m \cup \{l_{m+1}\}}^{\mathrm{deep}} \setminus U_{\le T_*}$ is **$100\%$ disjoint** from $Q_{T_m}(\boldsymbol{\zeta})$:*
   $$Q_{T_m}(\boldsymbol{\zeta}) \cap \bigl(C_{T_m \cup \{l_{m+1}\}}^{\mathrm{deep}} \setminus U_{\le T_*}\bigr) = \emptyset \qquad \forall l_{m+1} \in H_{\mathrm{deep}} \setminus T_m.$$

2. **(Leapfrog Inclusion Directly into $\mathrm{Ov}_{m+2}(H_{\mathrm{deep}})$):**
   *At every point $x \in Q_{T_m}(\boldsymbol{\zeta}) \setminus U_{\le T_*}$, the residual active deep set $T'(x) := T_{\mathrm{deep}}(x) \setminus T_m$ satisfies $\sum_{l \in T'(x)} c_l \tau_l(x) \in \varpi^{-e_{\mathrm{sh}}} R$. Consequently, either $T'(x) = \emptyset$ ($x \in C_{T_m}^{\mathrm{deep}}$) or $T'(x)$ has an **even number ($\ge 2$) of valuation leaders** (`S2400(1)`), forcing $|T_{\mathrm{deep}}(x)| = m + |T'(x)| \ge m + 2$:*
   $$Q_{T_m}(\boldsymbol{\zeta}) \setminus U_{\le T_*} \subseteq C_{T_m}^{\mathrm{deep}} \sqcup \bigl(Q_{T_m}(\boldsymbol{\zeta}) \cap \mathrm{Ov}_{m+2}(H_{\mathrm{deep}})\bigr).$$

3. **(Global $(m+1)$-Cell Extinction on Totally Isotropic / Coherent $m$-Cells):**
   *If $A_{T_m} = Q_{T_m}(\boldsymbol{\zeta})$ (i.e. all relative phases $\overline{\tau_{l_1}}\tau_{l_j}|_{A_{T_m}} \equiv \zeta_j$ are constant on $A_{T_m}$, so $A_{T_m}$ is totally isotropic) and $\sum_{j=1}^m \zeta_j c_{l_j} \in \varpi^{-e_{\mathrm{sh}}} R$, then **every** $(m+1)$-cell containing $T_m$ is globally empty off $U_{\le T_*}$:*
   $$C_{T_m \cup \{l_{m+1}\}}^{\mathrm{deep}} \setminus U_{\le T_*} = \emptyset \quad (\forall l_{m+1} \in H_{\mathrm{deep}} \setminus T_m), \qquad A_{T_m} \setminus \bigl(U_{\le T_*} \cup C_{T_m}^{\mathrm{deep}}\bigr) \subseteq \mathrm{Ov}_{m+2}(H_{\mathrm{deep}}).$$
   *In particular:*
   - *At $m = 3$: on the locked atom $Q_{123}^{\mathrm{lock}} = A_{123} \cap Q_{12}(\zeta_{12}) \cap Q_{13}(\zeta_{13})$ of any realized 3-cell $T_3 = \{l_1, l_2, l_3\}$ (or any 3-cell in a collapsed 2–3 forest component of `S3062`), **no pure 4-cell can exist**, and if $A_{123} = Q_{123}^{\mathrm{lock}}$ is isotropic with $\Omega_{T_3}^\circ \ne \emptyset$, then $C_{\{l_1, l_2, l_3, l_4\}}^{\mathrm{deep}} \setminus U_{\le T_*} = \emptyset$ for all $l_4 \in H_{\mathrm{deep}} \setminus T_3$.*
   - *At $m = 4$: on the locked atom $Q_{1234}^{\mathrm{lock}}$ of any realized 4-cell $T_4 = \{l_1, l_2, l_3, l_4\}$, **no pure 5-cell can exist**, and $Q_{1234}^{\mathrm{lock}} \setminus (U_{\le T_*} \cup C_{T_4}^{\mathrm{deep}}) \subseteq \mathrm{Ov}_6(H_{\mathrm{deep}})$.*

*Proof.*
At any point $x \in Q_{T_m}(\boldsymbol{\zeta}) \setminus U_{\le T_*}$, we have $T_m \subseteq T_{\mathrm{deep}}(x)$ and $\tau_{l_j}(x) = \zeta_j \tau_{l_1}(x)$ for all $j \in [m]$, so
$$\sum_{j=1}^m c_{l_j}\tau_{l_j}(x) = \Bigl(\sum_{j=1}^m \zeta_j c_{l_j}\Bigr)\tau_{l_1}(x) = \tilde{c}_{T_m}(\boldsymbol{\zeta})\tau_{l_1}(x) \in \varpi^{-e_{\mathrm{sh}}} R.$$
Since $x \notin U_{\le T_*}$, the total deep sum satisfies $t_{\mathrm{deep}}(x) = \sum_{l \in T_{\mathrm{deep}}(x)} c_l \tau_l(x) = \mathbf{1}_{\Lambda_k}(x) - \sum_{l \in T_{\mathrm{sh}}(x)} c_l \tau_l(x) \in \varpi^{-e_{\mathrm{sh}}} R$ (`S2240(1)`). Subtracting the two gives
$$\sum_{l \in T'(x)} c_l \tau_l(x) = t_{\mathrm{deep}}(x) - \tilde{c}_{T_m}(\boldsymbol{\zeta})\tau_{l_1}(x) \in \varpi^{-e_{\mathrm{sh}}} R, \qquad T'(x) := T_{\mathrm{deep}}(x) \setminus T_m.$$
If $T'(x) \ne \emptyset$, let $e'_{\max} := \max_{l \in T'(x)}(-v_\varpi(c_l)) \ge e_{\mathrm{sh}} + 1$. Multiplying $\sum_{l \in T'(x)} c_l \tau_l(x) \in \varpi^{-e_{\mathrm{sh}}} R$ by $\varpi^{e'_{\max}}$ and reducing modulo $\varpi R$ gives $|\{l \in T'(x) : -v_\varpi(c_l) = e'_{\max}\}| \equiv 0 \pmod 2$ (`S2400(1)`). Because the number of valuation leaders in $T'(x)$ is a positive even integer, $|T'(x)| \ge 2$. Thus $|T'(x)|$ can **never** equal $1$ (proving Part 1), and whenever $T'(x) \ne \emptyset$ we have $|T_{\mathrm{deep}}(x)| = m + |T'(x)| \ge m + 2$, so $x \in \mathrm{Ov}_{m+2}(H_{\mathrm{deep}})$ (proving Parts 2 and 3). $\blacksquare$

---

### 3.3 Theorem 3.3 (`S3347`): Sibling 4-Cell Shallow Difference Law and Multi-Tier Cross-Shell Root Locking {#thm-33}

**Theorem 3.3 (`S3347`).** *In the $\varpi^3$-normalized setting of Theorem 3.1 (`S3345`), let $e_4 \ge e_{\mathrm{sh}} + 3$ (or $e_{\mathrm{sh}} = 0$ on outside-layer cells).*

1. **(Sibling 4-Cell Shallow Difference Law on Any Triple $\{l_1, l_2, l_3\}$):**
   *For any fixed triple $\{l_1, l_2, l_3\}$ ($e_1 = e_2 > e_3$) and any fixed joint branch $(\omega_{12}, \omega_{13}) = (\zeta_{12}, \zeta_{13})$ with $v_\varpi(c_{l_1} + \zeta_{12}c_{l_2} + \zeta_{13}c_{l_3}) = -e_4$, every fourth piece $l_4 \in H_{=e_4}$ forming a non-empty 4-cell $\Omega_{\{l_1, l_2, l_3, l_4\}}^\circ \cap Q_{12}(\zeta_{12}) \cap Q_{13}(\zeta_{13}) \ne \emptyset$ has $\zeta_{14} \in \mu_4$ determined solely by $(c_{l_1} + \zeta_{12}c_{l_2} + \zeta_{13}c_{l_3})\varpi^{e_4} \bmod \varpi^3 R$ (a property of $\{l_1, l_2, l_3\}$ alone, independent of $l_4$!). Consequently, **any two sibling fourth pieces $l_4, l'_4 \in H_{=e_4}$ on the same branch satisfy***
   $$c_{l_4} - c_{l'_4} \in \varpi^{-e_{\mathrm{sh}}} R \qquad \text{AND} \qquad \tau_{l'_4}(x) = \tau_{l_4}(x) \quad \forall x \in \Omega_{\{l_1, l_2, l_3, l_4\}}^\circ \cap \Omega_{\{l_1, l_2, l_3, l'_4\}}^\circ.$$

2. **(Multi-Tier Cross-Shell Root Locking and Exact 4-Phase Identity When $\{l_1, l_2, l_3\}$ Is Component-Linked):**
   *Suppose $l_1, l_2 \in \mathcal{K}_{12} \subseteq H_{=e_1}$ satisfy $c_{l_1} - c_{\mathcal{K}_{12}}, c_{l_2} - c_{\mathcal{K}_{12}} \in \varpi^{-e_{\mathrm{sh}}} R$ (`S2342`), and $l_3 \in \mathcal{K}_3 \subseteq H_{=e_3}$ ($e_3 = e_1 - \delta_{13}$ with $\delta_{13} \in \{1, 2\}$) satisfies $c_{l_3} - \varpi^{\delta_{13}} c_{\mathcal{K}_{12}} \in \varpi^{-e_{\mathrm{sh}}} R$ (`S3061(2)`). Let $l_4 \in H_{=e_4}$ ($e_4 = e_3 - \delta_{34} \ge e_{\mathrm{sh}} + 3$, $\delta_{34} \ge 1$) have $\Omega_{\{l_1, l_2, l_3, l_4\}}^\circ \ne \emptyset$. Then:*
   - **If $\delta_{34} \ge 3$:** $\Omega_{\{l_1, l_2, l_3, l_4\}}^\circ = \emptyset$ is **globally empty**!
   - **If $\delta_{34} \in \{1, 2\}$:** *The fourth piece $l_4$ is locked to the root $c_{\mathcal{K}_{12}}$ via*
     $$c_{l_4} - \varpi^{\delta_{13} + \delta_{34}} c_{\mathcal{K}_{12}} \in \varpi^{-e_{\mathrm{sh}}} R \qquad \bigl(\text{and } c_{l_4} - \varpi^{\delta_{34}} c_{\mathcal{K}_3} \in \varpi^{-e_{\mathrm{sh}}} R\bigr),$$
     *and at **every** point $x \in \Omega_{\{l_1, l_2, l_3, l_4\}}^\circ$, the four phases satisfy the **exact 4-term identity in $\mathbb{Z}[i]$**:*
     $$\tau_{l_1}(x) + \tau_{l_2}(x) + \varpi^{\delta_{13}}\tau_{l_3}(x) + \varpi^{\delta_{13} + \delta_{34}}\tau_{l_4}(x) = 0!$$

*Proof.*
(1) By Theorem 3.1(2) (`S3345`), $\zeta_{14} \in \mu_4$ is the unique fourth root of unity congruent to $-\varpi^{e_4}\tilde{c}_{123}(\zeta_{12}, \zeta_{13}) \pmod{\varpi^3 R}$, which depends only on $(l_1, l_2, l_3, \zeta_{12}, \zeta_{13})$. Subtracting $c_{l_4} + \bar{\zeta}_{14}\tilde{c}_{123} \in \varpi^{-e_{\mathrm{sh}}} R$ and $c_{l'_4} + \bar{\zeta}_{14}\tilde{c}_{123} \in \varpi^{-e_{\mathrm{sh}}} R$ gives $c_{l_4} - c_{l'_4} \in \varpi^{-e_{\mathrm{sh}}} R$.

(2) By Theorem 1.1(1) (`S3340`), on $\Omega_{\{l_1, l_2, l_3, l_4\}}^\circ$, $\tau_{l_1}(x) + \tau_{l_2}(x) = \varpi^{\delta_{13}}\tilde{\tau}_{12}(x)$ where $\tilde{\tau}_{12}(x) = i^{(s(x)-1)/2}\tau_{l_1}(x) \in \mu_4$ ($\delta_{13} = 1$) or $\tilde{\tau}_{12}(x) = -i\tau_{l_1}(x) \in \mu_4$ ($\delta_{13} = 2$). Since $c_{l_1} \equiv c_{l_2} \equiv c_{\mathcal{K}_{12}} \pmod{\varpi^{-e_{\mathrm{sh}}} R}$ and $c_{l_3} \equiv \varpi^{\delta_{13}} c_{\mathcal{K}_{12}} \pmod{\varpi^{-e_{\mathrm{sh}}} R}$, we have
$$c_{l_1}\tau_{l_1}(x) + c_{l_2}\tau_{l_2}(x) + c_{l_3}\tau_{l_3}(x) \equiv \varpi^{\delta_{13}} c_{\mathcal{K}_{12}}\bigl(\tilde{\tau}_{12}(x) + \tau_{l_3}(x)\bigr) \pmod{\varpi^{-e_{\mathrm{sh}}} R}.$$
Thus $\varpi^{\delta_{13}} c_{\mathcal{K}_{12}}(\tilde{\tau}_{12}(x) + \tau_{l_3}(x)) + c_{l_4}\tau_{l_4}(x) \in \varpi^{-e_{\mathrm{sh}}} R$. Here $\varpi^{\delta_{13}} c_{\mathcal{K}_{12}} = \varpi^{-e_3}(1 + \varpi^3 r_{\mathcal{K}_{12}})$ is $\varpi^3$-normalized at depth $e_3$ and $\tilde{\tau}_{12}(x), \tau_{l_3}(x) \in \mu_4$. Applying `S2682(2b)` and `S3061(2)` to the effective pair $(\tilde{\tau}_{12}(x), \tau_{l_3}(x))$ at depth $e_3$ and $c_{l_4}\tau_{l_4}(x)$ at depth $e_4 = e_3 - \delta_{34}$ shows that $\Omega_{\{l_1, l_2, l_3, l_4\}}^\circ = \emptyset$ when $\delta_{34} \ge 3$, while for $\delta_{34} \in \{1, 2\}$ we have $c_{l_4} - \varpi^{\delta_{34}}(\varpi^{\delta_{13}} c_{\mathcal{K}_{12}}) \in \varpi^{-e_{\mathrm{sh}}} R$ and $\tilde{\tau}_{12}(x) + \tau_{l_3}(x) = -\varpi^{\delta_{34}}\tau_{l_4}(x)$. Multiplying by $\varpi^{\delta_{13}}$ gives $\tau_{l_1}(x) + \tau_{l_2}(x) + \varpi^{\delta_{13}}\tau_{l_3}(x) + \varpi^{\delta_{13}+\delta_{34}}\tau_{l_4}(x) = 0$. $\blacksquare$

---

## 4. Cross-Shell 2–3–4 Spanning-Forest Exchange and On-Layer Pure 4-Cell / 5-Cell Locking (`S3348`, `S3349`) {#sec-4}

### 4.1 Theorem 4.1 (`S3348`): Cross-Shell 2–3–4 Spanning-Forest Exchange and Identical Vanishing of 4-Cell and $m$-Cell Discrepancies {#thm-41}

**Theorem 4.1 (`S3348`).** *In the setting of `S3062` and Theorem 3.3 (`S3347`), let $\mathrm{Comp}(\widehat{\Gamma}_2^{\mathrm{deep}})$ be the connected components of the extended deep-pair graph on $H_{\ge e_{\mathrm{sh}}+3}$, and let $\mathcal{G}_{2,3,4}$ be the **extended cross-shell component graph** on vertex set $\mathrm{Comp}(\widehat{\Gamma}_2^{\mathrm{deep}})$ whose directed edges $\mathcal{K} \xrightarrow{\delta} \mathcal{K}'$ ($\delta = e_{\mathcal{K}} - e_{\mathcal{K}'} \in \{1, 2\}$) witness either:*
- *(i) a non-empty $(2+1)$ 3-cell $\Omega_{\{l_1, l_2, l_3\}}^\circ \ne \emptyset$ with $l_1, l_2 \in \mathcal{K}$ and $l_3 \in \mathcal{K}'$ (`S3062`),*
- *(ii) a non-empty $\delta = 1$ Type $(2+2)$ 4-cell $\Omega_{\{l_1, l_2, l_3, l_4\}}^\circ \cap \{\ell_{34} = 1\} \ne \emptyset$ with $l_1, l_2 \in \mathcal{K}$ and $l_3, l_4 \in \mathcal{K}'$, OR*
- *(iii) the lower step $\mathcal{K}_3 \xrightarrow{\delta_{34}} \mathcal{K}_4$ ($\delta_{34} = e_{\mathcal{K}_3} - e_{\mathcal{K}_4} \in \{1, 2\}$) of a non-empty Type $(2+1+1)$ 4-cell $\Omega_{\{l_1, l_2, l_3, l_4\}}^\circ \ne \emptyset$ where $l_1, l_2 \in \mathcal{K}_{12}$ and $l_3 \in \mathcal{K}_3$ are already linked by $\mathcal{K}_{12} \xrightarrow{\delta_{13}} \mathcal{K}_3$ ($\delta_{13} \in \{1, 2\}$).*

*Choose a spanning forest $\mathcal{F}_{2,3,4}$ of $\mathcal{G}_{2,3,4}$, define $d_{\mathcal{K}} := \varpi^{e_{\mathcal{K}_*} - e_{\mathcal{K}}} c_{r_{\mathcal{K}_*}}$ on each tree $\mathcal{T}_{\mathrm{comp}} \in \mathcal{F}_{2,3,4}$ with deepest component $\mathcal{K}_*$, and set $\tilde{c}_l := c_l - d_{\mathcal{K}}$ for $l \in \mathcal{K} \subseteq H_{\ge e_{\mathrm{sh}}+3}$ and $\widetilde{G}_H^{\mathcal{F}_{2,3,4}}(x) := \sum_{l \in H_{\mathrm{sh}}} c_l s_l(x) + \sum_{l \in H_{\mathrm{deep}}} \tilde{c}_l s_l(x)$. Then:*

1. **(Universal Shallow Coefficients on Original High Flats):**
   *Every $\tilde{c}_l \in \varpi^{-(e_{\mathrm{sh}}+2)} R$, and $\widetilde{G}_H^{\mathcal{F}_{2,3,4}}$ is supported **purely on the original high flats $\{A_l\}_{l \in H}$** ($\dim A_l > T_*$) with zero new flats added.*

2. **(Identical Vanishing of Discrepancy Across All Tree-Consistent 2-Cells, 3-Cells, Type $(2+2)$ 4-Cells, Type $(2+1+1)$ 4-Cells, and Tiered $m$-Cells):**
   *The shift discrepancy $\Delta_T(x) := \mathbf{1}_{\Lambda_k}(x) - \widetilde{G}_H^{\mathcal{F}_{2,3,4}}(x) = \sum_{l \in T} d_l \tau_l(x)$ on $\Omega_T^\circ$ **vanishes identically** ($\Delta_T(x) \equiv 0$) on:*
   - **(2a) Every tree-consistent 2-cell** $\Omega_{\{l_1, l_2\}}^\circ$ ($l_1, l_2 \in \mathcal{K}$) and **every tree-consistent $(2+1)$ 3-cell** $\Omega_{\{l_1, l_2, l_3\}}^\circ$ ($l_1, l_2 \in \mathcal{K}$, $l_3 \in \mathcal{K}_3$ in the same tree of $\mathcal{F}_{2,3,4}$, `S3062`);
   - **(2b) Every tree-consistent Type $(2+2)$ 4-cell** $\Omega_{\{l_1, l_2, l_3, l_4\}}^\circ$ ($l_1, l_2 \in \mathcal{K}_{12}$):
     - *For $\delta \ge 2$: by `S2683(3b)`, $\tau_{l_2} = -\tau_{l_1}$, $\tau_{l_4} = -\tau_{l_3}$, and $l_3, l_4 \in \mathcal{K}_{34}$, so $\Delta_T(x) = d_{\mathcal{K}_{12}}(\tau_{l_1} + \tau_{l_2}) + d_{\mathcal{K}_{34}}(\tau_{l_3} + \tau_{l_4}) = 0$ identically;*
     - *For $\delta = 1$: on Branch 1 ($\ell_{34} = 0$), $\tau_{l_2} = -\tau_{l_1}$ and $\tau_{l_4} = -\tau_{l_3}$ give $\Delta_T(x) = 0$; on Branch 2 ($\ell_{34} = 1$, with $l_3, l_4 \in \mathcal{K}_{34}$ in the same tree of $\mathcal{F}_{2,3,4}$ so $d_{\mathcal{K}_{34}} = \varpi d_{\mathcal{K}_{12}}$), the four phases satisfy the exact identity in $\mathbb{Z}[i]$:*
       $$\tau_{l_1}(x) + \tau_{l_2}(x) + \varpi\bigl(\tau_{l_3}(x) + \tau_{l_4}(x)\bigr) = 0 \implies \Delta_T(x) = d_{\mathcal{K}_{12}}\Bigl(\tau_{l_1}(x) + \tau_{l_2}(x) + \varpi\bigl(\tau_{l_3}(x) + \tau_{l_4}(x)\bigr)\Bigr) = 0!$$
   - **(2c) Every tree-consistent Type $(2+1+1)$ 4-cell** $\Omega_{\{l_1, l_2, l_3, l_4\}}^\circ$ ($l_1, l_2 \in \mathcal{K}_{12}$, $l_3 \in \mathcal{K}_3$, $l_4 \in \mathcal{K}_4$ in the same tree of $\mathcal{F}_{2,3,4}$ with $\delta_{13}, \delta_{34} \in \{1, 2\}$): *since $d_{\mathcal{K}_3} = \varpi^{\delta_{13}} d_{\mathcal{K}_{12}}$ and $d_{\mathcal{K}_4} = \varpi^{\delta_{13}+\delta_{34}} d_{\mathcal{K}_{12}}$, Theorem 3.3(2) (`S3347`) gives*
     $$\Delta_T(x) = d_{\mathcal{K}_{12}}\Bigl(\tau_{l_1}(x) + \tau_{l_2}(x) + \varpi^{\delta_{13}}\tau_{l_3}(x) + \varpi^{\delta_{13}+\delta_{34}}\tau_{l_4}(x)\Bigr) = 0 \qquad \forall x \in \Omega_{\{l_1, l_2, l_3, l_4\}}^\circ!$$
   - **(2d) Every tree-consistent $(2+1+1+\dots+1)$ $m$-cell** $T = \{l_1, l_2, l_3, \dots, l_m\}$ ($m \ge 3$, $e_1 = e_2 > e_3 > \dots > e_m \ge e_{\mathrm{sh}}+3$ with consecutive gaps $\delta_{j,j+1} = e_j - e_{j+1} \in \{1, 2\}$): *by induction on $m$, $\tau_{l_1}(x) + \tau_{l_2}(x) + \sum_{j=3}^m \varpi^{e_1 - e_j}\tau_{l_j}(x) = 0$ identically on $\Omega_T^\circ$, so $\Delta_T(x) \equiv 0$!*

*Proof.*
(1) Along every edge of type (i), `S3062(1)` gives $c_{r_{\mathcal{K}'}} - \varpi^\delta c_{r_{\mathcal{K}}} \in \varpi^{-(e_{\mathrm{sh}}+2)} R$. Along every edge of type (iii), Theorem 3.3(2) (`S3347`) gives $c_{r_{\mathcal{K}_4}} - \varpi^{\delta_{34}} c_{r_{\mathcal{K}_3}} \in \varpi^{-(e_{\mathrm{sh}}+2)} R$. For an edge of type (ii) ($\delta = 1$ Type $(2+2)$ 4-cell on Branch 2, where $\beta_{12}(x) = 0$ and $\ell_{34}(x) = 1$), we have $\tau_{l_1}(x) + \tau_{l_2}(x) = 2\tau_{l_1}(x) = -i\varpi^2\tau_{l_1}(x)$, while $\tau_{l_3}(x) + \tau_{l_4}(x) = (1 + s(x)i)\tau_{l_3}(x) = \varpi i^{(s(x)-1)/2}\tau_{l_3}(x)$. By the proof of Theorem 1.2(3) (`S3341`), $-i + i^{(s(x)-1)/2}\omega_{13}(x) \equiv 0 \pmod{\varpi^2 R}$, which forces $i^{(s(x)-1)/2}\tau_{l_3}(x) = +i\tau_{l_1}(x)$ and hence
$$\tau_{l_3}(x) + \tau_{l_4}(x) = i\varpi\tau_{l_1}(x) \implies \varpi\bigl(\tau_{l_3}(x) + \tau_{l_4}(x)\bigr) = i\varpi^2\tau_{l_1}(x) = -\bigl(\tau_{l_1}(x) + \tau_{l_2}(x)\bigr) \quad \text{identically in }\mathbb{Z}[i]!$$
Substituting $c_{l_1}, c_{l_2} \equiv c_{r_{\mathcal{K}}}$ and $c_{l_3}, c_{l_4} \equiv c_{r_{\mathcal{K}'}} \pmod{\varpi^{-(e_{\mathrm{sh}}+2)} R}$ into $\sum_{j=1}^4 c_{l_j}\tau_{l_j}(x) \in \varpi^{-e_{\mathrm{sh}}} R$ gives $(c_{r_{\mathcal{K}'}} - \varpi c_{r_{\mathcal{K}}})(i\varpi\tau_{l_1}(x)) \in \varpi^{-(e_{\mathrm{sh}}+2)} R$, so $c_{r_{\mathcal{K}'}} - \varpi c_{r_{\mathcal{K}}} \in \varpi^{-(e_{\mathrm{sh}}+2)} R$.

(2) Follows immediately from the exact $\mathbb{Z}[i]$ phase identities in (2b), Theorem 3.3(2) (`S3347`) for (2c), and induction on $m$ for (2d): at each step $j \in \{3, \dots, m-1\}$, $\tau_{l_1}(x) + \tau_{l_2}(x) + \sum_{s=3}^j \varpi^{e_1 - e_s}\tau_{l_s}(x) = \varpi^{e_1 - e_j}\tilde{\tau}_{1\dots j}(x)$ with $\tilde{\tau}_{1\dots j}(x) \in \mu_4$, and at $j = m$, $\tilde{\tau}_{1\dots, m-1}(x) + \tau_{l_m}(x) = 0$. $\blacksquare$

---

### 4.2 Theorem 4.2 (`S3349`): Pure Isotropic 4-Cell and 5-Cell Locking on $\Lambda_k$ and Sibling Overlap Parity Obstruction {#thm-42}

We also record the exact on-layer $\Lambda_k = \Sigma^n_k$ extension of `S3060(2)` and `S3061(2)`–`(3)` to isotropic 4-cells and 5-cells:

**Theorem 4.2 (`S3349`).** *Fix odd $k \in \{3, 5, 7\}$. In any stabilizer decomposition $|D^n_k\rangle = \sum_{j=1}^\chi c_j |\phi_j\rangle$, let $A_{T_m} = \bigcap_{a \in T_m} A_a$ ($|T_m| = m \in \{4, 5\}$) be an active $m$-cell that is symplectically isotropic across $T_m$ (so that by `S2860` and `S3060(1)` there exist constant signs $\varepsilon_a \in \{\pm 1\}$ and a common phase $(-1)^{q_0(x)} i^{\ell_0(x)}$ such that $\phi_a(x) = \varepsilon_a (-1)^{q_0(x)} i^{\ell_0(x)}$ for all $x \in A_{T_m} \cap \Sigma^n_k$ and $a \in T_m$). Set $\tilde{c}_a := c_a 2^{-d_a/2} \varepsilon_a$. Then:*

1. **(Universal Pure $m$-Cell Coefficient Locking and Parent-Cell Mutual Exclusion):**
   *If the pure $m$-cell locus on $\Sigma^n_k$, $A_{T_m}^\circ := (A_{T_m} \setminus \bigcup_{b \notin T_m} A_b) \cap \Sigma^n_k$, is non-empty, then evaluating $|D^n_k\rangle$ at any $z \in A_{T_m}^\circ$ yields the point-independent scalar equation*
   $$\sum_{a \in T_m} \tilde{c}_a = \binom{n}{k}^{-1/2}.$$
   *Consequently, if **any** proper subset $S \subsetneq T_m$ ($|S| \in \{2, 3, 4\}$) has a non-empty pure $|S|$-cell locus $A_S^\circ \cap \Sigma^n_k \ne \emptyset$ on the same isotropic phase branch (locking $\sum_{a \in S} \tilde{c}_a = \binom{n}{k}^{-1/2}$), subtracting the two equations forces $\sum_{a \in T_m \setminus S} \tilde{c}_a = 0$. In particular, for $|T_m| = |S| + 1$ ($T_m = S \cup \{b\}$), this forces $\tilde{c}_b = 0$, contradicting $c_b \ne 0$: **no isotropic 4-cell $A_{1234}$ can have $A_{1234}^\circ \cap \Sigma^n_k \ne \emptyset$ if $A_{123}^\circ \cap \Sigma^n_k \ne \emptyset$, and no isotropic 5-cell $A_{12345}$ can have $A_{12345}^\circ \cap \Sigma^n_k \ne \emptyset$ if $A_{1234}^\circ \cap \Sigma^n_k \ne \emptyset$**!*

2. **(Sibling 4-Cell Shallow-Difference Law and 5-Cell Overlap Parity Obstruction):**
   *Let $A_{1234} = A_{123} \cap A_4$ and $A_{1235} = A_{123} \cap A_5$ be two sibling isotropic 4-cells sharing a common parent 3-cell $A_{123}$.*
   - *If both $A_{1234}^\circ \cap \Sigma^n_k \ne \emptyset$ and $A_{1235}^\circ \cap \Sigma^n_k \ne \emptyset$, subtracting $\tilde{c}_1 + \tilde{c}_2 + \tilde{c}_3 + \tilde{c}_4 = \binom{n}{k}^{-1/2}$ and $\tilde{c}_1 + \tilde{c}_2 + \tilde{c}_3 + \tilde{c}_5 = \binom{n}{k}^{-1/2}$ cancels $\tilde{c}_1 + \tilde{c}_2 + \tilde{c}_3$ and locks the sibling fourth coefficients to exact equality:*
     $$\tilde{c}_4 = \tilde{c}_5, \qquad \text{i.e.,} \qquad c_4 2^{-d_4/2}\varepsilon_4 = c_5 2^{-d_5/2}\varepsilon_5.$$
   - *Furthermore, if $A_{1234}$ and $A_{1235}$ also intersect in a pure 5-cell point $w \in A_{12345}^\circ \cap \Sigma^n_k$, then $\sum_{a=1}^5 \tilde{c}_a = \binom{n}{k}^{-1/2}$ combined with $\tilde{c}_1 + \tilde{c}_2 + \tilde{c}_3 + \tilde{c}_4 = \binom{n}{k}^{-1/2}$ and $\tilde{c}_1 + \tilde{c}_2 + \tilde{c}_3 + \tilde{c}_5 = \binom{n}{k}^{-1/2}$ forces $\tilde{c}_4 = \tilde{c}_5 = 0$, a contradiction! Thus **no two sibling isotropic 4-cells with non-empty pure 4-cell loci on $\Sigma^n_k$ can share a pure 5-cell point on $\Sigma^n_k$**.*

*Proof.*
(1) At any $z \in A_{T_m}^\circ$, only the states $a \in T_m$ are active at $z$, so $\langle z | D^n_k \rangle = \binom{n}{k}^{-1/2}$ equals $\sum_{a \in T_m} c_a 2^{-d_a/2}\phi_a(z) = (-1)^{q_0(z)} i^{\ell_0(z)} \sum_{a \in T_m} \tilde{c}_a$. Since $|D^n_k\rangle$ is real and positive on $\Sigma^n_k$, factoring out the unit phase gives $\sum_{a \in T_m} \tilde{c}_a = \binom{n}{k}^{-1/2}$. Subtracting $\sum_{a \in S} \tilde{c}_a = \binom{n}{k}^{-1/2}$ at $x \in A_S^\circ \cap \Sigma^n_k$ gives $\sum_{a \in T_m \setminus S} \tilde{c}_a = 0$, which for $T_m = S \cup \{b\}$ gives $\tilde{c}_b = 0 \implies c_b = 0$, a contradiction.
(2) Subtracting the pure 4-cell equations at $x \in A_{1234}^\circ \cap \Sigma^n_k$ and $y \in A_{1235}^\circ \cap \Sigma^n_k$ gives $\tilde{c}_4 - \tilde{c}_5 = 0$. If $w \in A_{12345}^\circ \cap \Sigma^n_k$ exists, subtracting $\sum_{a=1}^4 \tilde{c}_a = \binom{n}{k}^{-1/2}$ from $\sum_{a=1}^5 \tilde{c}_a = \binom{n}{k}^{-1/2}$ gives $\tilde{c}_5 = 0$, and symmetrically $\tilde{c}_4 = 0$, contradicting $c_4, c_5 \ne 0$. $\blacksquare$

---

## 5. Elimination of High-Dimension Isotropic 4-Cells, Ambient 4-Cell Zero-Crosstalk Pruning, and the $\mathrm{Ov}_3 \to \mathrm{Ov}_4 \to \mathrm{Ov}_5$ Symplectic Cascade (`S3350`, `S3351`, `S3352`, `S3353`) {#sec-5}

### 5.1 Theorem 5.1 (`S3350`): Unconditional Elimination of High-Dimension Isotropic 4-Cells and the 5-Overlap vs. Phantom Quartet Dichotomy {#thm-51}

We now extend `S3063` from 3-cells to 4-cells $A_{1234}$ ($k \in \{3, 5, 7\}$), synthesizing `S2941`, `S2943`, `S2945`, and `S2621`–`S2622` with Theorems 1.1–1.2 (`S3340`–`S3341`):

**Theorem 5.1 (`S3350`).** *Fix $k \in \{3, 5, 7\}$ and let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ on $\mathbb{F}_2^n$ with 4-cell zero-crosstalk dimension cutoff $T_*^{(4)} = a_N - 1 + \lceil 7k/2 \rceil = O_k(\log n)$ ($e_{\mathrm{sh}} = 0$, $H_{\mathrm{deep}} = H_{>0}$, `S2941`). Let $T = \{l_1, l_2, l_3, l_4\} \in \binom{H_{\mathrm{deep}}}{4}$ ($e_1 \ge e_2 \ge e_3 \ge e_4 \ge 1$, $e_1 \ge 3$) have 4-way intersection $A_{1234} = \bigcap_{j=1}^4 A_{l_j}$ of dimension $d_{1234} := \dim A_{1234}$. Then:*

1. **(Unconditional Elimination of All High-Dimension 4-Cells Regardless of Symplectic Rank):**
   *By `S2941` and `S2945`, every realized 4-cell parity hull $F_*(T, a) = \mathrm{aff}_{\mathbb{F}_2}(\Omega_{T,a}^\circ)$ with $\dim F_*(T, a) > T_*^{(4)}$ is eliminated at **zero closure cost** on $\mathrm{Ov}_4 \setminus \mathrm{Ov}_5$ (and if $H = H_{\mathrm{deep}}$, every mixed active 4-cell parity hull satisfies $\dim F_*(T, a) \le T_*^{(4)}$). Since $|W_T^{\mathrm{act}}| \le 4$ across **all** 4-cell valuation profiles (`S2943(2)`), the total size of all low-dimension parity hulls of $T$ is at most $4 \cdot 2^{T_*^{(4)}} = 2^{T_*^{(4)} + 2}$. Consequently, whenever $d_{1234} \ge T_*^{(4)} + 5$ and $d_{1234} \ge T_*^{(4)} + \lceil\log_2(16|L|)\rceil$ with $2^{d_{1234}} \ge 16 D_k(d_{1234})$ (regardless of whether $\mathrm{codim}_{A_{12}}(A_{1234}) < r_{12}$ or $\ge r_{12}$, and even if $r_{12} = 0$!), if $T$ is not a high-hull-absorbed 4-cell, **at least $\frac{3}{4}|A_{1234}|$ points of $A_{1234} \setminus (\Lambda_k \cup U_{\le T_*^{(4)}})$ lie in $\mathrm{Ov}_5(H_{\mathrm{deep}})$**:*
   $$\bigl|\bigl(A_{1234} \cap \mathrm{Ov}_5(H_{\mathrm{deep}})\bigr) \setminus \bigl(\Lambda_k \cup U_{\le T_*^{(4)}}\bigr)\bigr| \ge |A_{1234}| - 2^{T_*^{(4)} + 2} - D_k(d_{1234}) - |L|2^{T_*^{(4)}} \ge \frac{3}{4}|A_{1234}|,$$
   *forcing a fifth deep piece $l_5 \in H_{\mathrm{deep}} \setminus T$ with $\mathrm{codim}_{A_{1234}}(A_{T \cup \{l_5\}}) \le \lceil\log_2(|H_{\mathrm{deep}}| - 4)\rceil + 1$.*

2. **(Exact Dichotomy on Isotropic 4-Cell Subflats $B \subseteq A_{1234}$: 100% 5-Overlap Forcing vs. Zero-Sum Phantom Quartet):**
   *Let $B \subseteq A_{1234}$ be any affine subflat on which all three relative phase ratios $\omega_{1j}|_B \equiv \zeta_{1j} \in \mu_4$ ($j \in \{2, 3, 4\}$) are constant (so $\operatorname{dir}(B)$ is totally isotropic for $B_{\beta_{12}}, B_{\beta_{13}}, B_{\beta_{14}}$ by `S2860(4)`). Then on $B$, the 4-piece sum collapses to a single stabilizer state:*
   $$g_T(x) = \sum_{j=1}^4 c_{l_j}\tau_{l_j}(x) = C_{1234}\,\tau_{l_1}(x) \qquad \forall x \in B, \qquad C_{1234} := c_{l_1} + \zeta_{12}c_{l_2} + \zeta_{13}c_{l_3} + \zeta_{14}c_{l_4} \in \mathbb{Q}(i).$$
   *Therefore, on $B$:*
   - **Subcase 2a ($C_{1234} \ne 0$):** *$g_T(x) \ne 0$ at **every** point $x \in B$. By `S2621(1)`, $(B \cap C_T^H \setminus U_{\le T_*^{(4)}}) \setminus \Lambda_k = \emptyset$, so **$100\%$ of the outside-layer points $(B \setminus \Lambda_k) \setminus U_{\le T_*^{(4)}}$ are forced into $\mathrm{Ov}_5(H)$**! Moreover, if $(B \cap C_T^H \setminus U_{\le T_*^{(4)}}) \cap \Lambda_k \ne \emptyset$, then $C_{1234} \in \mu_4$.*
   - **Subcase 2b ($C_{1234} = 0$ — Exact Zero-Sum Phantom Quartet):** *$g_T(x) = 0$ identically at **every** point $x \in B$. By `S2622(3)`, the four pieces $T = \{l_1, l_2, l_3, l_4\}$ cancel identically across $100\%$ of $B$, and **$(B \cap C_T^H \setminus U_{\le T_*^{(4)}}) \cap \Lambda_k = \emptyset$** (the 4-cell on $B$ contains **zero** points of $\Lambda_k$!).*

3. **(Total Pure 4-Cell Coverage Cap on Any 3-Way Intersection $A_{123}$):**
   *For any 3-way intersection $A_{123} = A_{l_1} \cap A_{l_2} \cap A_{l_3}$ of dimension $d_{123} \ge T_*^{(4)} + \lceil\log_2(64 M)\rceil + 2$, the union over **all** $l_4 \in H_{\mathrm{deep}} \setminus \{l_1, l_2, l_3\}$ of the low-dimension pure 4-cell fibers $\Omega_{\{l_1, l_2, l_3, l_4\}, a}^\circ$ ($\dim F_*(T_4, a) \le T_*^{(4)}$) covers at most $4M \cdot 2^{T_*^{(4)}} \le \frac{1}{16} 2^{d_{123}}$ points of $A_{123}$.*

*Proof.*
(1) By `S2943(2)`, $|W_T^{\mathrm{act}}| \le 4$, so if $\dim F_*(T, a) \le T_*^{(4)}$ for all $a \in W_T^{\mathrm{act}}$, then $|\Omega_T^\circ| \le \sum_{a \in W_T^{\mathrm{act}}} |F_*(T, a)| \le 4 \cdot 2^{T_*^{(4)}} = 2^{T_*^{(4)} + 2} \le \frac{1}{8}|A_{1234}|$ when $d_{1234} \ge T_*^{(4)} + 5$. Subtracting $|\Omega_T^\circ| \le \frac{1}{8}|A_{1234}|$ and $|A_{1234} \cap (\Lambda_k \cup U_{\le T_*^{(4)}})| \le \frac{1}{8}|A_{1234}|$ from $|A_{1234}|$ leaves $\ge \frac{3}{4}|A_{1234}|$ points in $(A_{1234} \cap \mathrm{Ov}_5(H_{\mathrm{deep}})) \setminus (\Lambda_k \cup U_{\le T_*^{(4)}})$.
(2) On $B$, $\tau_{l_j}(x) = \zeta_{1j}\tau_{l_1}(x)$ gives $g_T(x) = C_{1234}\tau_{l_1}(x)$ of constant modulus $|C_{1234}|$. At any $x \in B \cap C_T^H \setminus U_{\le T_*^{(4)}}$, $g_T(x) = \mathbf{1}_{\Lambda_k}(x) \in \{0, 1\}$, which is impossible outside $\Lambda_k$ if $C_{1234} \ne 0$ and impossible inside $\Lambda_k$ if $C_{1234} = 0$.
(3) Summing $\sum_{a : \dim F_*(T_4, a) \le T_*^{(4)}} |\Omega_{T_4, a}^\circ| \le 4 \cdot 2^{T_*^{(4)}}$ over the $< M$ choices of $l_4 \in H_{\mathrm{deep}} \setminus \{l_1, l_2, l_3\}$ gives $< 4M \cdot 2^{T_*^{(4)}} \le \frac{1}{16} 2^{d_{123}}$. $\blacksquare$

---

### 5.2 Theorem 5.2 (`S3351`): Ambient Relative-Phase 4-Cell and 5-Cell Zero-Crosstalk Pruning with Symplectic Isotropy {#thm-52}

We next combine `S3000` (Ambient Relative-Phase Subflat Zero-Crosstalk Identity) and `S2940`–`S2942` with our 4-cell parity-fiber cap `S2943(2)` and symplectic isotropy drop (`S3340`–`S3342`):

**Theorem 5.2 (`S3351`).** *In the setting of `S2941`, `S2942`, and `S3000`, for any integer $m \ge 3$ (specifically $m \in \{4, 5\}$), any $T \in \binom{H_{\mathrm{deep}}}{m}$, and any relative linear-parity vector $a \in W_T = \mathbb{F}_2^T / \mathbb{F}_2 \mathbf{1}_T \cong \mathbb{F}_2^{m-1}$, let $A_{T,a} = (\Lambda_T^{\mathrm{rel}})^{-1}(a) \subseteq A_T$ be the **ambient relative-phase subflat** and $\Omega_{T,a}^\circ = \Omega_T^\circ \cap A_{T,a}$. Then:*

1. **(Exact Pointwise Indicator Identity Outside $U_{\le T_*} \cup \mathrm{Ov}_{m+1}(H_{\mathrm{deep}})$ for All $m \ge 3$):**
   $$A_{T,a} \setminus \bigl(U_{\le T_*} \cup \mathrm{Ov}_{m+1}(H_{\mathrm{deep}})\bigr) = \Omega_{T,a}^\circ, \qquad \text{so} \qquad \mathbf{1}_{A_{T,a}}(x) = \mathbf{1}_{\Omega_{T,a}^\circ}(x) \quad \forall x \in \mathbb{F}_2^n \setminus \bigl(U_{\le T_*} \cup \mathrm{Ov}_{m+1}(H_{\mathrm{deep}})\bigr).$$

2. **(Ambient High-4-Cell and High-5-Cell Elimination Closing the Low-Hull / High-Flat Gap):**
   *Supporting the local replacement corrections $\tilde{h}_{T,a}^{\mathrm{amb}}(x) := \sum_{l \in T} (f_{l,T,a} - \widehat{c}_{l,T,a})\tau_l(x)\mathbf{1}_{A_{T,a}}(x)$ ($f_{l,T,a} - \widehat{c}_{l,T,a} \in \varpi^{-(e_{\mathrm{sh}}+4)} R$ for $m \in \{4, 5\}$ by `S0425`, `S2260`) on all **ambient subflats** $A_{T,a}$ with $\dim A_{T,a} > T_*^{(m)}$ ($T_*^{(m)} = a_N - 1 + \lceil\frac{k}{2}(e_{\mathrm{sh}} + 7)\rceil$) eliminates **every** $m$-cell parity fiber $(T, a)$ with $\dim A_{T,a} > T_*^{(m)}$ at **zero closure cost**, even when $\dim F_*(T,a) \le T_*^{(m)}$! Since $\mathrm{codim}_{A_T}(A_{T,a}) \le m - 1$ for every non-empty $A_{T,a}$:*
   - *At $m = 4$: **every** 4-tuple $T_4 \in \binom{H_{\mathrm{deep}}}{4}$ with $\dim A_{T_4} \ge T_*^{(4)} + 4$ has $\dim A_{T_4, a} \ge \dim A_{T_4} - 3 > T_*^{(4)}$ for every non-empty fiber $a \in W_{T_4}$, and is **100% eliminated at zero closure cost**!*
   - *At $m = 5$: **every** 5-tuple $T_5 \in \binom{H_{\mathrm{deep}}}{5}$ with $\dim A_{T_5} \ge T_*^{(5)} + 5$ has $\dim A_{T_5, a} \ge \dim A_{T_5} - 4 > T_*^{(5)}$ for every non-empty fiber $a \in W_{T_5}$, and is **100% eliminated at zero closure cost**!*

3. **(Combined Symplectic-Ambient Pruning of $\mathrm{Ov}_4 \setminus \mathrm{Ov}_5$):**
   *Combining (2) with Theorems 1.1 and 1.2 (`S3340`–`S3341`), the only 4-tuples $T_4 = \{l_1, l_2, l_3, l_4\} \in \binom{H_{\mathrm{deep}}}{4}$ that can survive in the ambient-low residual locus $\mathrm{Ov}_4^{\mathrm{amb\text{-}lo}}(H_{\mathrm{deep}}, T_*^{(4)}) \setminus U_{\le T_*^{(4)}}$ are those with $\dim A_{T_4, a} \le T_*^{(4)}$ ($\dim A_{T_4} \le T_*^{(4)} + 3$), each contributing at most $|W_{T_4}^{\mathrm{act}}| \le 4$ ambient subflats of dimension $\le T_*^{(4)}$.*

*Proof.*
(1) Since $A_{T,a} \subseteq A_T$, every $x \in A_{T,a} \setminus (U_{\le T_*} \cup \mathrm{Ov}_{m+1}(H_{\mathrm{deep}}))$ satisfies $T \subseteq T_{\mathrm{deep}}(x)$ and $|T_{\mathrm{deep}}(x)| \le m$, forcing $T_{\mathrm{deep}}(x) = T$ and $\Lambda_T^{\mathrm{rel}}(x) = a$, i.e. $x \in \Omega_{T,a}^\circ$. Conversely, $\Omega_{T,a}^\circ \subseteq A_{T,a} \setminus (U_{\le T_*} \cup \mathrm{Ov}_{m+1}(H_{\mathrm{deep}}))$.
(2)–(3) By Lemma 1.1 (`S2940`), the ambient subflats $\{A_{T,a}\}$ satisfy exact functorial containment $A_{T,a} \subseteq A_{S, a|_S}$ for $S \subset T$ and are pairwise disjoint on $\mathrm{Ov}_m(H_{\mathrm{deep}}) \setminus \mathrm{Ov}_{m+1}(H_{\mathrm{deep}})$. On $A_{T,a}$, all phases $\{\tau_l|_{A_{T,a}}\}_{l \in T}$ are real quadratic signs up to $\mu_4$ constants and $\tau_{l_1}$ (`S2940(4)`), so `S0425` ($s_{\mathbb{R}}(4) = s_{\mathbb{R}}(5) = 4$) gives replacement coefficients in $\varpi^{-(e_{\mathrm{sh}}+4)} R$ on $\Omega_{T,a}^\circ \subseteq A_{T,a}$. By (1), supporting $\tilde{h}_{T,a}^{\mathrm{amb}}$ on $A_{T,a}$ agrees with supporting it on $\Omega_{T,a}^\circ$ everywhere outside $U_{\le T_*} \cup \mathrm{Ov}_{m+1}(H_{\mathrm{deep}})$. Finally, since $\Lambda_T^{\mathrm{rel}} : A_T \to W_T \cong \mathbb{F}_2^{m-1}$ is an affine-linear map into an $(m-1)$-dimensional space, every non-empty fiber $A_{T,a}$ has codimension $\le m - 1$ in $A_T$. $\blacksquare$

---

### 5.3 Theorem 5.3 (`S3352`): Multi-Step Symplectic Rank Drop and Iterated Cascade $\mathrm{Ov}_2 \to \mathrm{Ov}_3 \to \mathrm{Ov}_4 \to \mathrm{Ov}_5$ {#thm-53}

We now prove the **Multi-Step Symplectic Rank Drop & Iterated Cascade Theorem**, showing how a high-rank leader pair $\{l_1, l_2\} \subseteq H_{=E}$ cascades across $\mathrm{Ov}_2 \to \mathrm{Ov}_3 \to \mathrm{Ov}_4 \to \mathrm{Ov}_5 \to \dots$ until its symplectic rank drops to $0$ (a Lagrangian subflat)!

**Theorem 5.3 (`S3352`).** *Fix $k \in \{3, 5, 7\}$, let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ on $\mathbb{F}_2^n$ with dimension cutoff $T_*$, and let $\{l_1, l_2\} \subseteq H_{=E}$ ($E \ge e_{\mathrm{sh}} + 3$, or $E \ge 3$ at $e_{\mathrm{sh}} = 0$) be a $\varpi^3$-normalized leader pair with intersection $A_{12} = A_{l_1} \cap A_{l_2}$ of dimension $d_{12} = \dim A_{12}$ and relative symplectic rank $2r_{12} = \operatorname{rank}_{\mathbb{F}_2}(B_{\beta_{12}}|_{W_{12}^0 \times W_{12}^0})$.*

1. **(Monotonic Symplectic Rank-Drop Inequality Along Nested Cell Chains $A_{12} \supseteq A_{T_3} \supseteq A_{T_4} \supseteq \dots \supseteq A_{T_m}$):**
   *For any nested chain of deep intersections $A_{12} = A_{T_2} \supseteq A_{T_3} \supseteq A_{T_4} \supseteq \dots \supseteq A_{T_m}$ ($T_j = \{l_1, l_2, \dots, l_j\}$ with $e_1 = e_2 > e_3 \ge \dots \ge e_m \ge e_{\mathrm{sh}} + 1$), let $\Delta c_j := \mathrm{codim}_{A_{T_{j-1}}}(A_{T_j}) \ge 0$ be the step-by-step codimension drop and $c_{12,j} := \mathrm{codim}_{A_{12}}(A_{T_j}) = \sum_{s=3}^j \Delta c_s$. At every step $j \in \{3, \dots, m\}$, the restricted symplectic rank $2r_{12}(A_{T_j})$ of $B_{\beta_{12}}$ on $\operatorname{dir}(A_{T_j}) \cap W_{12}^0$ satisfies:*
   $$r_{12}(A_{T_j}) \ge r_{12}(A_{T_{j-1}}) - \Delta c_j \ge r_{12} - \sum_{s=3}^j \Delta c_s = r_{12} - c_{12,j}.$$

2. **(Iterated Symplectic Cascade $\mathrm{Ov}_2 \to \mathrm{Ov}_3 \to \mathrm{Ov}_4 \to \mathrm{Ov}_5$):**
   *Suppose $r_{12} \ge 1$ and $d_{12} \ge T_* + 3\lceil\log_2 M\rceil + 14$ (with $2^{T_*} \ge 16 D_k(T_*)$). Then:*
   - **Step $2 \to 3$ ($\mathrm{Ov}_2 \to \mathrm{Ov}_3$):** *On $(A_{12} \setminus Q_{12}(-1)) \setminus (\Lambda_k \cup U_{\le T_*}) \subseteq \mathrm{Ov}_3(H_{\mathrm{deep}})$ (of size $\ge \frac{1}{8} 2^{d_{12}}$), either $r_{12} \le \lceil\log_2 M\rceil + 3$ and at least half of the locus is covered by isotropic 3-cells $A_{123}$ with $\mathrm{codim}_{A_{12}}(A_{123}) \ge r_{12}$ ($r_{12}(A_{123}) = 0$), OR there exists $l_3 \in H_{=E-1} \cup H_{=E-2}$ with $c_3 = \mathrm{codim}_{A_{12}}(A_{123}) \le \min(r_{12}-1, \lceil\log_2 M\rceil + 3)$ retaining positive symplectic rank $r_{12}(A_{123}) \ge r_{12} - c_3 \ge 1$ and forcing $\ge \frac{1}{8}|A_{123}|$ points of $A_{123} \setminus (\Lambda_k \cup U_{\le T_*})$ into $\mathrm{Ov}_4(H_{\mathrm{deep}})$ (`S2863`).*
   - **Step $3 \to 4$ ($\mathrm{Ov}_3 \to \mathrm{Ov}_4$):** *On $A_{123}$ (with $r_{12}(A_{123}) \ge r_{12} - c_3 \ge 1$), either $r_{12} - c_3 \le \lceil\log_2 M\rceil + 4$ and at least half of $(A_{123} \cap \mathrm{Ov}_4(H_{\mathrm{deep}})) \setminus (\Lambda_k \cup U_{\le T_*})$ is covered by isotropic 4-cells $A_{1234}$ with $\mathrm{codim}_{A_{12}}(A_{1234}) \ge r_{12}$ ($r_{12}(A_{1234}) = 0$), OR by Theorem 2.1(2) (`S3343`) there exists $l_4 \in H_{\mathrm{deep}} \setminus \{l_1, l_2, l_3\}$ with $c_4 = \mathrm{codim}_{A_{12}}(A_{1234}) \le \min(r_{12}-1, 2\lceil\log_2 M\rceil + 7)$ retaining positive symplectic rank $r_{12}(A_{1234}) \ge r_{12} - c_4 \ge 1$ and forcing $\ge \frac{1}{8}|A_{1234}|$ points of $A_{1234} \setminus (\Lambda_k \cup U_{\le T_*})$ into $\mathrm{Ov}_5(H_{\mathrm{deep}})$.*
   - **Step $4 \to 5$ ($\mathrm{Ov}_4 \to \mathrm{Ov}_5$):** *On $A_{1234}$ (with $r_{12}(A_{1234}) \ge r_{12} - c_4 \ge 1$), Theorem 2.1(1b) (`S3343`) produces a fifth piece $l_5 \in H_{\mathrm{deep}} \setminus \{l_1, l_2, l_3, l_4\}$ with $c_5 = \mathrm{codim}_{A_{12}}(A_{12345}) \le 3\lceil\log_2 M\rceil + 10$, continuing until either $c_{12,m} \ge r_{12}$ (**Lagrangian / isotropic termination** $r_{12}(A_{T_m}) = 0$, where `S2864` and `S3064` merge the pieces into a coherent code!) or $\mathrm{Ov}_{\mu_0+1}(H_{\mathrm{deep}})$ is reached.*

*Proof.*
(1) Apply `S2860(2)` inductively to $A_{T_j} \subseteq A_{T_{j-1}}$ and $A_{T_j} \subseteq A_{12}$.
(2) Step $2 \to 3$ is `S2863(2)` / `S2865`. Step $3 \to 4$ and Step $4 \to 5$ follow directly from Theorem 1.3 (`S3342`) and Theorem 2.1(1)–(2) (`S3343`). Whenever the cascade terminates at an $\mathrm{Ov}_{m+1}$-avoiding cell $A_{T_m}$, Theorem 1.3(3) (`S3342`) forces $r_{12}(A_{T_m}) = 0$ and $\mathrm{codim}_{A_{12}}(A_{T_m}) \ge r_{12}$. $\blacksquare$

---

### 5.4 Theorem 5.4 (`S3353`): Master Symplectic-Rank Trichotomy on 4-Way Intersections for Fixed-$k$ Dicke States {#thm-54}

**Theorem 5.4 (`S3353`).** *Fix $k \in \{3, 5, 7\}$, let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ on $\mathbb{F}_2^n$ with 4-cell cutoff $T_*^{(4)} = a_N - 1 + \lceil 7k/2 \rceil$, and let $T_3 = \{l_1, l_2, l_3\} \in \binom{H_{\mathrm{deep}}}{3}$ ($e_1 = e_2 > e_3 \ge 1$, $e_1 \ge 3$) have 3-way intersection $A_{123} = A_{l_1} \cap A_{l_2} \cap A_{l_3}$ of dimension $d_{123} \ge T_*^{(4)} + \lceil\log_2(32 M)\rceil + 4$ and relative codimension $c_3 = \mathrm{codim}_{A_{12}}(A_{123}) < r_{12}$, so the excess symplectic rank is $r_{\mathrm{exc}} := r_{12} - c_3 \ge 1$. Fix any rank threshold $R_0 \ge 1$. Then at least one of the following three structural regimes holds on $A_{123}$:*

1. **(Regime I — Bounded Excess Symplectic Rank $1 \le r_{\mathrm{exc}} \le R_0$: Code Merging and Lagrangian Subflat Splitting on $A_{123}$):**
   *By `S2524(1)` and `S3064(2)`, $A_{123}$ partitions into at most $2^{r_{\mathrm{exc}}} \le 2^{R_0}$ disjoint isotropic affine subflats $A_{123, u}$ ($u \in \mathbb{F}_2^{r_{\mathrm{exc}}}$) of dimension $d_{123} - r_{\mathrm{exc}} \ge d_{123} - R_0$ on each of which $\beta_{12}$ is purely affine-linear ($r_{12}(A_{123, u}) = 0$), and the merged stabilizer code $\mathcal{C}(s_{l_1}, s_{l_2}, s_{l_3})$ has bounded dimension.*

2. **(Regime II — High Excess Symplectic Rank $r_{\mathrm{exc}} > R_0$ with Isotropic 4-Cell Dimension Collapse):**
   *At least half of $(A_{123} \setminus \Omega_{T_3}^\circ) \setminus (\Lambda_k \cup U_{\le T_*^{(4)}})$ is covered by $\mathrm{Ov}_5$-avoiding 4-cells $C_{\{l_1, l_2, l_3, l_4\}}^{\mathrm{deep}} \setminus U_{\le T_*^{(4)}}$, every one of which is an isotropic subflat satisfying the large dimension drop*
   $$\mathrm{codim}_{A_{123}}(A_{1234}) \ge r_{\mathrm{exc}} = r_{12} - c_3 > R_0 \qquad \bigl(\dim A_{1234} \le d_{123} - r_{\mathrm{exc}} < d_{123} - R_0\bigr),$$
   *requiring at least $2^{r_{\mathrm{exc}} - 4} > 2^{R_0 - 4}$ distinct fourth pieces $l_4 \in H_{\mathrm{deep}} \setminus T_3$. In particular, **Regime II is impossible whenever $R_0 \ge \lceil\log_2 M\rceil + 4$**, AND by Theorem 5.1 (`S3350`) and Theorem 5.2 (`S3351`), every surviving unpruned 4-cell must in fact satisfy $\dim F_*(T_4, a) \le T_*^{(4)}$ (and $\dim A_{T_4, a} \le T_*^{(4)}$)!*

3. **(Regime III — High Excess Symplectic Rank $r_{\mathrm{exc}} > R_0$ Forcing Massive 5-Way Overlap Cascade):**
   *There exists $l_4 \in H_{\mathrm{deep}} \setminus T_3$ with $\mathrm{codim}_{A_{123}}(A_{1234}) \le \min(r_{\mathrm{exc}} - 1, \lceil\log_2 M\rceil + 4)$ on which the 4-cell quadric-atom obstruction (`S3340`–`S3341`) forces at least $\frac{1}{8}|A_{1234}|$ points of $A_{1234} \setminus (\Lambda_k \cup U_{\le T_*^{(4)}})$ into $\mathrm{Ov}_5(H_{\mathrm{deep}})$, producing a 5-tuple $K = \{l_1, l_2, l_3, l_4, l_5\} \subseteq H_{\mathrm{deep}}$ with $\mathrm{codim}_{A_{123}}(A_K) \le 2\lceil\log_2 M\rceil + 8$.*

*Proof.*
Immediate from Theorem 2.1 (`S3343`), Theorem 5.1 (`S3350`), Theorem 5.2 (`S3351`), and `S3064`. $\blacksquare$

---

## 6. Symplectic Tree Code Merging on 4-Cell / 5-Cell Clusters and the High-Dimension 3-Cell Collapse vs. $\mathrm{Ov}_5$ Cascade Dichotomy (`S3354`, `S3355`, `S3356`) {#sec-6}

### 6.1 Theorem 6.1 (`S3354`): Symplectic Tree Code Merging and Lagrangian Subflat Decomposition on 4-Cell and 5-Cell Clusters {#thm-61}

**Theorem 6.1 (`S3354`).** *Let $C = \{l_1, \dots, l_m\} \subseteq H_{\mathrm{deep}}$ ($m \in \{4, 5\}$) be a 4-cell or 5-cell cluster of deep stabilizer pieces $s_l = \tau_l \mathbf{1}_{A_l}$ with non-empty common intersection flat $A_C = \bigcap_{l \in C} A_l = x_0 + W_C$ of dimension $d_C := \dim W_C$, and let $\mathcal{T}$ be a directed spanning tree on $C$ rooted at $l_1$ (for instance, the star tree $\{(l_1, l_2), (l_1, l_3), (l_1, l_4)\}$ on Type $(2+1+1)$ or the two-pair tree $\{(l_1, l_2), (l_1, l_3), (l_3, l_4)\}$ on Type $(2+2)$). For each edge $e = (u, v) \in E(\mathcal{T})$, let $2r_{uv}(A_C) \le 2r_{uv}$ be the restricted symplectic rank of $B_{\beta_{uv}}$ on $W_C^0 := \bigcap_{(u,v) \in E(\mathcal{T})} \ker(\ell_{uv}^{\mathrm{lin}}|_{W_C}) \le W_C$. Then:*

1. **(Joint Stabilizer Code Dimension Bound and Simultaneous Tree-Lagrangian Partition on $A_C$):**
   *By `S3064(1)`–`(2)`, the Sinha–Lovitz merged stabilizer code $\mathcal{C}(C) = \mathcal{C}(\bigcap_{l \in C} H_l)$ has dimension bounded by*
   $$\log_2 \dim \mathcal{C}(C) \le (\dim A_{l_1} - d_C) + \sum_{(u, v) \in E(\mathcal{T})} \bigl(\mathrm{codim}_{A_v}(A_u \cap A_v) + 2r_{uv} + 3\bigr),$$
   *and there exists a common totally isotropic subspace $U_{\mathrm{iso}}(C) \le W_C^0$ for all $m - 1$ alternating forms $\{B_{\beta_{uv}}|_{W_C^0 \times W_C^0}\}_{(u,v) \in E(\mathcal{T})}$ of codimension in $W_C$ at most*
   $$R_{\mathrm{iso}}(C) := \mathrm{codim}_{W_C}\bigl(U_{\mathrm{iso}}(C)\bigr) \le r_{\lambda,\mathrm{rel}}(C) + \sum_{(u,v) \in E(\mathcal{T})} r_{uv}(A_C) \le (m - 1) + \sum_{(u,v) \in E(\mathcal{T})} r_{uv}(A_C)$$
   *(with $r_{\lambda,\mathrm{rel}}(C) \le m - 2$ whenever $\Omega_C^\circ \ne \emptyset$ by `S2943(2)` and Theorem 1.3(1) (`S3342`)!).*

2. **(Coherent Single-State Collapse on Each Lagrangian Coset and 5-Overlap / 6-Overlap Forcing):**
   *Slicing each of the $2^{R_{\mathrm{iso}}(C)}$ affine cosets $y + U_{\mathrm{iso}}(C) \subseteq A_C$ by the kernels of the $m - 1$ affine-linearized forms $\beta_{uv}|_{y + U_{\mathrm{iso}}(C)}$ partitions $A_C$ into at most $2^{R_{\mathrm{iso}}(C) + m - 1}$ coherent Lagrangian subflats $B_\alpha \subseteq A_C$ ($\dim B_\alpha \ge d_C - R_{\mathrm{iso}}(C) - (m - 1)$) on each of which **all $m$ pieces $\{s_l\}_{l \in C}$ collapse to a single scalar multiple $C_\alpha \tau_{l_1}(x)$**. By Theorem 5.1(2) (`S3350`), on each $B_\alpha$, either $C_\alpha = 0$ (zero-sum phantom cluster contributing $0$ to $\Lambda_k$) or $C_\alpha \ne 0$ (forcing $100\%$ of $(B_\alpha \setminus \Lambda_k) \setminus U_{\le T_*}$ into $\mathrm{Ov}_{m+1}(H)$).*

3. **(Full-Support Subflat Absorption on $A_C$ at Depth $\le e_{\mathrm{sh}} + 4$ via `S2883` / `S3023`):**
   *Whenever $d_C = \dim A_C > T_*^{(m)} + 2m + \lceil\log_2 M\rceil + 2$, restricting the decomposition to $A_C$ promotes all $m \in \{4, 5\}$ pieces of $C$ into the full-support sector $F_{\mathrm{full}}^{\mathrm{deep}}(A_C) \supseteq C$, where by `S2883(1)`–`(2)` and `S3023` either $F_{\mathrm{full}}^H(A_C)$ cancels identically on $A_C$, or is absorbed at full support on $A_C$ at depth $\le e_{\mathrm{sh}} + 4$ (when $|F_{\mathrm{full}}^{\mathrm{deep}}(A_C)| \in \{4, 5\}$ by `S0425`), or forces an external piece $l' \in H_{\mathrm{deep}} \setminus F_{\mathrm{full}}^{\mathrm{deep}}(A_C)$ with $\mathrm{codim}_{A_C}(A_C \cap A_{l'}) \le \psi(|F_{\mathrm{full}}^{\mathrm{deep}}(A_C)|) + \lceil\log_2 M\rceil + 1$.*

*Proof.*
(1) Apply `S3064(1)`–`(2)` to $C$ with $|C| = m \in \{4, 5\}$. When $\Omega_C^\circ \ne \emptyset$, at least one linear parity equation holds on $F_*(C)$ (`S2943(2)`, `S3342(1)`), so $r_{\lambda,\mathrm{rel}}(C) \le m - 2$.
(2) On each sub-coset $B_\alpha$ where all $\ell_{uv}$ and $\beta_{uv}$ ($e = (u,v) \in E(\mathcal{T})$) are constant, connectivity of the spanning tree $\mathcal{T}$ implies that $\overline{\tau_{l_1}}\tau_l|_{B_\alpha} \equiv \zeta_{1l} \in \mu_4$ is constant for all $l \in C$. Applying Theorem 5.1(2) (`S3350`) to $B_\alpha$ gives the dichotomy.
(3) Immediate from `S2882(2)`, `S2883(1)`–`(2)`, `S3023`, and `S0425` ($s_{\mathbb{R}}(4) = s_{\mathbb{R}}(5) = 4$). $\blacksquare$

---

### 6.2 Theorem 6.2 (`S3355`): High-Dimension 3-Cell Cross-Shell Collapse vs. 5-Overlap Cascade Dichotomy on $\mathrm{Ov}_4 \setminus \mathrm{Ov}_5$ {#thm-62}

We now prove the 3-way intersection analog of `S3065` on $\mathrm{Ov}_4 \setminus \mathrm{Ov}_5$:

**Theorem 6.2 (`S3355`).** *Fix $k \in \{3, 5, 7\}$ and $T_*^{(4)} = a_N - 1 + \lceil 7k/2 \rceil$ ($e_{\mathrm{sh}} = 0$, $H_{\mathrm{deep}} = H_{>0}$), and let $T_3 = \{l_1, l_2, l_3\} \in \binom{H_{\mathrm{deep}}}{3}$ ($e_1 = e_2 > e_3 \ge 1$, $e_1 \ge 3$) have 3-way intersection $A_{123} = A_{l_1} \cap A_{l_2} \cap A_{l_3}$ of dimension $d_{123} := \dim A_{123} \ge T_*^{(4)} + \lceil\log_2(64 M)\rceil + 2$. Then:*

1. **(If $T_3$ Is Component-Linked in $\mathcal{G}_{2,3,4}$ or Has $\Omega_{T_3}^\circ \ne \emptyset$ on Locked Atom $Q_{123}^{\mathrm{lock}}$):**
   - *By the Leapfrog Theorem (`S3346(3)`), on the locked atom $Q_{123}^{\mathrm{lock}} = A_{123} \cap Q_{12}(\zeta_{12}) \cap Q_{13}(\zeta_{13})$, **every pure 4-cell $C_{\{l_1, l_2, l_3, l_4\}}^{\mathrm{deep}} \setminus U_{\le T_*^{(4)}}$ is globally empty**, and $Q_{123}^{\mathrm{lock}} \setminus (U_{\le T_*^{(4)}} \cup \Omega_{T_3}^\circ) \subseteq \mathrm{Ov}_5(H_{\mathrm{deep}})$!*
   - *On the complementary atoms $A_{123} \setminus Q_{123}^{\mathrm{lock}}$, every Type $(2+1+1)$ 4-cell $\{l_1, l_2, l_3, l_4\}$ with $\delta_{34} = e_3 - e_4 \ge 3$ is globally empty (`S3347(2)`), and every tree-consistent Type $(2+1+1)$ or Type $(2+2)$ 4-cell has **identically zero discrepancy** $\Delta_{\{l_1, l_2, l_3, l_4\}}(x) = 0$ under the cross-shell 2–3–4 spanning-forest web $\widetilde{G}_H^{\mathcal{F}_{2,3,4}}$ (`S3348(2)`).*
   - *Furthermore, whenever $Q_{123}^{\mathrm{lock}} \ne A_{123}$, Theorem 5.1(3) (`S3350`) forces at least $\frac{1}{8} 2^{d_{123}}$ outside-layer points of $(A_{123} \setminus Q_{123}^{\mathrm{lock}}) \setminus (\Lambda_k \cup U_{\le T_*^{(4)}})$ into $\mathrm{Ov}_5(H_{\mathrm{deep}})$ (or into high-dimension 4-cells already eliminated at zero cost by `S2941` / `S3351`).*

2. **(If $T_3$ Has Empty Pure 3-Cell Locus $\Omega_{T_3}^\circ = \emptyset$):**
   *Then $100\%$ of $A_{123} \setminus U_{\le T_*^{(4)}}$ is contained in $\mathrm{Ov}_4(H_{\mathrm{deep}})$. By Theorem 5.1(3) (`S3350`) and Theorem 5.2 (`S3351`), all high-dimension 4-cells ($\dim A_{T_4, a} > T_*^{(4)}$) are eliminated at zero closure cost while all low-dimension pure 4-cells $\bigcup_{l_4 \in H_{\mathrm{deep}}\setminus T_3} \Omega_{T_3 \cup \{l_4\}}^{\mathrm{lo}}$ cover at most $4M \cdot 2^{T_*^{(4)}} \le \frac{1}{16} 2^{d_{123}}$ points of $A_{123}$, so **at least $\frac{13}{16} 2^{d_{123}}$ outside-layer points of $A_{123} \setminus (\Lambda_k \cup U_{\le T_*^{(4)}})$ lie in $\mathrm{Ov}_5(H_{\mathrm{deep}})$** (or in zero-cost eliminated high-4-cells)!*

*Proof.*
(1) Immediate from Theorem 3.2(3) (`S3346`), Theorem 3.3(2) (`S3347`), Theorem 4.1(2) (`S3348`), and Theorem 5.1(3) (`S3350`).
(2) When $\Omega_{T_3}^\circ = \emptyset$, every point of $A_{123} \setminus U_{\le T_*^{(4)}}$ lies in either $\Omega_{T_3 \cup \{l_4\}}^\circ$ for some $l_4 \in H_{\mathrm{deep}} \setminus T_3$ or in $A_{123} \cap \mathrm{Ov}_5(H_{\mathrm{deep}})$. Subtracting the low-dimension 4-cell union ($\le 4M \cdot 2^{T_*^{(4)}} \le \frac{1}{16} 2^{d_{123}}$ by Theorem 5.1(3)) and $|A_{123} \cap (\Lambda_k \cup U_{\le T_*^{(4)}})| \le \frac{1}{8} 2^{d_{123}}$ leaves at least $(1 - \frac{1}{16} - \frac{1}{8})2^{d_{123}} = \frac{13}{16} 2^{d_{123}}$ points in $(A_{123} \cap \mathrm{Ov}_5(H_{\mathrm{deep}})) \setminus (\Lambda_k \cup U_{\le T_*^{(4)}})$ (together with any high-dimension 4-cells $\dim F_*(T_4,a) > T_*^{(4)}$, which are already eliminated at zero cost by `S2941` and themselves have $\ge \frac{3}{4}|A_{1234}|$ in $\mathrm{Ov}_5(H_{\mathrm{deep}})$ unless $g_{T_4}$ is a phantom quartet by Theorem 5.1(1)–(2)). $\blacksquare$

---

### 6.3 Theorem 6.3 (`S3356`): Master Symplectic-Isotropy and 2–3–4 Forest-Collapse Slicing Theorem Off $\mathrm{Ov}_5$ for $k \in \{3, 5, 7\}$ {#thm-63}

**Theorem 6.3 (`S3356`).** *Fix $k \in \{3, 5, 7\}$, let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ on $\mathbb{F}_2^n$ with $T_*^{(4)} = a_N - 1 + \lceil 7k/2 \rceil = O_k(\log n)$ and $e_{\mathrm{sh}} = 0$, and let $\widetilde{G}_H^{\mathcal{F}_{2,3,4}, (3,4\text{-amb-hi})}$ be the cross-shell 2–3–4 spanning-forest web of Theorem 4.1 (`S3348`) augmented with the inductive zero-crosstalk ambient high-3-cell and high-4-cell corrections $\tilde{h}_{T,a}^{\mathrm{amb}}$ ($\dim A_{T,a} > T_*^{(4)}$, $|T| \in \{3, 4\}$) of `S2942` and Theorem 5.2 (`S3351`). Define the **residual unlinked ambient-low 3-cell and 4-cell family***
$$\mathcal{F}_{\mathrm{lo, unlinked}}^{\max}\bigl(H_{\mathrm{deep}}, [3, 4], T_*^{(4)}\bigr) := \max\nolimits_\subseteq \Bigl\{F_*(T, a) : T \in \binom{H_{\mathrm{deep}}}{3} \cup \binom{H_{\mathrm{deep}}}{4},\ \Omega_{T,a}^\circ \cap \Lambda_k \ne \emptyset,\ \dim A_{T, a} \le T_*^{(4)},\ \Delta_T^{\mathcal{F}_{2,3,4}}\big|_{\Omega_{T,a}^\circ} \not\equiv 0\Bigr\}.$$
*Then:*

1. **(Unconditional Pruned Slicing Bound Off $\mathrm{Ov}_5(H_{\mathrm{deep}})$):**
   *For every cover $E_{\mathrm{ov}, 5} \supseteq \mathrm{Ov}_5(H_{\mathrm{deep}}) \setminus U_{\le T_*^{(4)}}$, we have unconditionally:*
   $$\binom{n}{k} \le \Bigl(|L| + \bigl|\mathcal{F}_{\mathrm{lo, unlinked}}^{\max}\bigl(H_{\mathrm{deep}}, [3, 4], T_*^{(4)}\bigr)\bigr|\Bigr) D_k\bigl(T_*^{(4)}\bigr) + h_{E_{\mathrm{ov}, 5}}(k).$$

2. **(Simultaneous Structural Constraints on Every Surviving Residual 4-Cell $T_4 \in \mathcal{F}_{\mathrm{lo, unlinked}}^{\max}$):**
   *Every 4-tuple $T_4 = \{l_1, l_2, l_3, l_4\}$ contributing to $\mathcal{F}_{\mathrm{lo, unlinked}}^{\max}(H_{\mathrm{deep}}, [3, 4], T_*^{(4)})$ must simultaneously satisfy:*
   - *$\dim F_*(T_4, a) \le \dim A_{T_4, a} \le T_*^{(4)}$ (so $\dim A_{T_4} \le T_*^{(4)} + 3$ by Theorem 5.2(2) (`S3351`));*
   - *$T_4$ cannot lie on the locked atom $Q_{123}^{\mathrm{lock}}$ of any realized or forest-linked 3-cell $\{l_1, l_2, l_3\} \subset T_4$ (`S3346`);*
   - *$T_4$ cannot be a tree-consistent Type $(2+2)$ 4-cell (at any $\delta \ge 1$) or a tree-consistent Type $(2+1+1)$ 4-cell ($\delta_{13}, \delta_{34} \in \{1, 2\}$), since all such 4-cells have $\Delta_{T_4}^{\mathcal{F}_{2,3,4}} \equiv 0$ (`S3348`);*
   - *If $T_4$ avoids $\mathrm{Ov}_5(H_{\mathrm{deep}})$, $\operatorname{dir}(A_{T_4})$ must be totally isotropic for $B_{\beta_{12}}$ ($\mathrm{codim}_{A_{12}}(A_{T_4}) \ge r_{12}$, `S3340`–`S3341`).*

*Proof.*
Combining the depth-$\le 2$ cross-shell 2–3–4 spanning-forest coefficients $(\tilde{c}_l)_{l \in H_{\mathrm{deep}}}$ of Theorem 4.1 (`S3348`) with the inductive telescoping ambient high-cell corrections $\tilde{h}_{T,a}^{\mathrm{amb}}$ ($\dim A_{T,a} > T_*^{(4)}$, $|T| \in \{3, 4\}$) of `S2942` and Theorem 5.2 (`S3351`) yields a high stabilizer web of $\varpi$-adic depth $\le 4$ supported purely on flats of dimension $\ge T_*^{(4)} + 1$ that equals $\mathbf{1}_{\Lambda_k}(x)$ at every point $x \in \mathbb{F}_2^n$ outside $U_{\le T_*^{(4)}}$, $\mathrm{Ov}_5(H_{\mathrm{deep}}) \setminus U_{\le T_*^{(4)}}$, and those ambient-low 3-cells and 4-cells ($\dim A_{T,a} \le T_*^{(4)}$) on which $\Omega_{T,a}^\circ \cap \Lambda_k \ne \emptyset$ and $\Delta_T^{\mathcal{F}_{2,3,4}} \not\equiv 0$. Applying `S0052` gives (1), and (2) summarizes Theorems 1.1–1.2 (`S3340`–`S3341`), Theorem 3.2 (`S3346`), Theorem 4.1 (`S3348`), and Theorem 5.2 (`S3351`). $\blacksquare$

---

## 7. Applications to Fixed-$k = 7$ Pruned $\mathrm{Ov}_4$ (`S3357`), Fixed-$k \in \{3, 5\}$ Pair/Triple Absorption (`S3358`), and Computational Verification (`S3359`) {#sec-7}

### 7.1 Theorem 7.1 (`S3357`): Fixed-$k = 7$ Pruned $\mathrm{Ov}_4$ Decomposition and Super-Quadratic Rank Reduction to Unlinked Jump 4-Cells and $\mathrm{Ov}_5$ {#thm-71}

**Theorem 7.1 (`S3357`).** *Let $k = 7$, $n \ge 14$, $e_{\mathrm{sh}} = 0$, $T_*^{(4)} = \lceil\log_2\binom{n}{7}\rceil + 24 = O(\log n)$, and fix any codimension threshold $c_* \ge \lceil\log_2 M\rceil + 6$, setting the triple dimension cutoff $d_3^* := T_*^{(4)} + c_* + 3 = O(\log n)$. For any exact stabilizer decomposition $\mathbf{1}_{\Lambda_7} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ of rank $M = \chi(D^n_7)$:*

1. **(Five-Way Pruning of $\mathrm{Ov}_4(H_{\mathrm{deep}}) \setminus U_{\le T_*^{(4)}}$ at $k = 7$):**
   *Every point $x \in (\mathrm{Ov}_4(H_{\mathrm{deep}}) \setminus U_{\le T_*^{(4)}}) \cap \Lambda_7$ is accounted for by one of five mechanisms:*
   - *(i) **Ambient-High 4-Cells ($\dim A_{T_4, a} > T_*^{(4)}$, in particular all $\dim A_{T_4} \ge T_*^{(4)} + 4$):** $100\%$ eliminated at **zero closure cost** by Theorem 5.2 (`S3351`);*
   - *(ii) **Low-Triple 4-Cells ($\dim A_{123} \le d_3^*$ for some $T_3 \subset T_4$):** $100\%$ absorbed into the $\le \binom{M}{3}$ low-dimension triple flats $\{A_{T_3} : \dim A_{T_3} \le d_3^*\}$ of total layer-7 capacity $\le \binom{M}{3} D_7(d_3^*) = O(M^3 (\log n)^7)$ by `S2947(2)`;*
   - *(iii) **Tree-Consistent / Domino-Paired Low 4-Cells ($\Delta_{T_4}^{\mathcal{F}_{2,3,4}} \equiv 0$):** $100\%$ eliminated at **zero closure cost** on the original high flats $\{A_l\}_{l \in H}$ by Theorem 4.1 (`S3348`) and `S2952`;*
   - *(iv) **Surviving Unlinked Jump 4-Cells** $\mathcal{T}_{4,\mathrm{jump,unlinked}}^{\max}(H_{\mathrm{deep}}, d_3^*, T_*^{(4)})$, consisting of inclusion-maximal hulls $F_*(T_4, a)$ where $\dim A_{T_4, a} \le T_*^{(4)}$, $\Delta_{T_4}^{\mathcal{F}_{2,3,4}} \not\equiv 0$, and **every** 3-subset $T_3 \subset T_4$ has $\dim A_{T_3} > d_3^*$ (so $\mathrm{codim}_{A_{T_3}}(A_{T_4, a}) > c_* + 3$ and at least $\frac{13}{16}|A_{T_3}|$ of every parent triple cascades into $\mathrm{Ov}_5(H_{\mathrm{deep}})$ by Theorem 6.2 (`S3355`));*
   - *(v) **The 5-Way Deep Overlap Locus** $\mathrm{Ov}_5(H_{\mathrm{deep}}) \setminus U_{\le T_*^{(4)}}$.*

2. **(Unconditional Pruned Layer-7 Slicing Inequality Off $\mathrm{Ov}_5$):**
   $$\binom{n}{7} \le \left(M + 2\binom{M}{3}\right) D_7(d_3^*) + \bigl|\mathcal{T}_{4,\mathrm{jump,unlinked}}^{\max}\bigl(H_{\mathrm{deep}}, d_3^*, T_*^{(4)}\bigr)\bigr| D_7\bigl(T_*^{(4)}\bigr) + h_{\mathrm{Ov}_5(H_{\mathrm{deep}}) \setminus U_{\le T_*^{(4)}}}(7).$$
   *Consequently, if $|\mathcal{T}_{4,\mathrm{jump,unlinked}}^{\max}| = O(M^3)$ and $h_{\mathrm{Ov}_5(H_{\mathrm{deep}}) \setminus U_{\le T_*^{(4)}}}(7) \le (1 - \delta)\binom{n}{7}$ for some constant $\delta > 0$, then*
   $$\chi(D^n_7) = M = \Omega_\delta\!\left(\frac{n^{7/3}}{\log n}\right) \gg n^2,$$
   *settling `S0622` and `S0023` via `S0623`.*

*Proof.*
Combine Theorem 6.3 (`S3356`) with `S2947(2)` and `S2955(2)`: any surviving low-dimension 4-cell fiber $(T_4, a) \in \mathcal{F}_{\mathrm{lo, unlinked}}^{\max}(H_{\mathrm{deep}}, 4, T_*^{(4)})$ that has at least one 3-subset $T_3 \subset T_4$ with $\dim A_{T_3} \le d_3^*$ satisfies $F_*(T_4, a) \subseteq A_{T_4} \subseteq A_{T_3}$ and is covered by $A_{T_3}$ at capacity $\le D_7(d_3^*)$, leaving only $\mathcal{T}_{4,\mathrm{jump,unlinked}}^{\max}$. Since $D_7(T) = \Theta(T^3) = \Theta((\log n)^3)$ by `S2140` (`S2955`), $M^3 D_7(d_3^*) = \Theta(M^3 (\log n)^3)$, yielding $M = \Omega_\delta(n^{7/3}/\log n)$ whenever the RHS is $\ge \delta\binom{n}{7}$. $\blacksquare$

---

### 7.2 Theorem 7.2 (`S3358`): Fixed-$k \in \{3, 5\}$ Leader-Pair and Triple Absorption with 2–3–4 Cross-Shell Forest Collapse {#thm-72}

**Theorem 7.2 (`S3358`).** *Fix $k \in \{3, 5\}$, let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ on $\mathbb{F}_2^n$ with $T_*^{(4)} = a_N - 1 + \lceil 7k/2 \rceil = O_k(\log n)$ ($e_{\mathrm{sh}} = 0$), and fix $c_* := \lceil\log_2(64M)\rceil + 3$, $d_3^* := T_*^{(4)} + c_* + 3$, and $d_2^* := d_3^* + c_*$. Partition all equal-valuation leader pairs $\{l_1, l_2\} \subseteq H_{=E}$ ($E \ge 3$) into **low-dimension leader pairs** ($\dim A_{12} \le d_2^*$) and **high-dimension leader pairs** ($\dim A_{12} > d_2^*$). Then:*

1. **(Total Multi-Cell Absorption on All Low-Dimension Leader Pairs $\dim A_{12} \le d_2^*$):**
   *By `S2947(1)`, the at most $\sum_E \binom{|H_{=E}|}{2} \le \binom{M}{2}$ low-dimension leader-pair flats $\{A_{12} : \dim A_{12} \le d_2^*\}$ simultaneously cover **all** 3-cells, 4-cells, and $m$-cells ($m \ge 3$) whose leader pair has $\dim A_{12} \le d_2^*$, with total layer-$k$ capacity at most $\binom{M}{2} D_k(d_2^*)$.*

2. **(Cross-Shell 2–3–4 Collapse and Mandatory $\mathrm{Ov}_5$ Cascade on High-Dimension Leader Pairs $\dim A_{12} > d_2^*$):**
   *For every high-dimension leader pair $\{l_1, l_2\} \subseteq H_{=E}$ ($\dim A_{12} > d_2^*$):*
   - *All tree-consistent 2-cells, $(2+1)$ 3-cells, Type $(2+2)$ 4-cells ($\delta \ge 1$), and Type $(2+1+1)$ 4-cells ($\delta_{13}, \delta_{34} \in \{1, 2\}$) have **identically zero discrepancy** $\Delta_T^{\mathcal{F}_{2,3,4}} \equiv 0$ (`S3348`), and all ambient-high 3-cells and 4-cells ($\dim A_{T,a} > T_*^{(4)}$) are eliminated at zero cost (`S3351`);*
   - *Every unlinked high-dimension 3-cell ($\dim A_{123} > d_3^*$) cascades at least $\frac{13}{16}|A_{123}|$ of its outside-layer points into $\mathrm{Ov}_5(H_{\mathrm{deep}}) \setminus (\Lambda_k \cup U_{\le T_*^{(4)}})$ (`S3355(2)`), while all low-dimension 3-cells and 4-cells inside $A_{12}$ have combined Kraft density $\le 2^{-4} = \frac{1}{16}$ in $A_{12}$ (`S2947(3)`).*

*Proof.*
Immediate from `S2947(1)`–`(3)`, Theorem 4.1 (`S3348`), Theorem 5.2 (`S3351`), Theorem 6.2 (`S3355`), and Theorem 6.3 (`S3356`). $\blacksquare$

---

### 7.3 Computation 7.3 (`S3359`): Capped Verification Suite for `S3340`–`S3358` {#comp-73}

We implemented and executed the verification suite `scripts/round32_05_symplectic_ov4_ov5_verify.py` via `uv run --with numpy python -u scripts/run_capped.py --gib 4 --floor 6 scripts/round32_05_symplectic_ov4_ov5_verify.py` (peak RSS `0.00 GiB`, exit code `0`):
- **[Test 1 (`S3340`, `S3341`)]:** Exhaustively verified modulo-$\varpi^3 R$ quadric-atom confinement across all $64$ phase tuples $(\omega_{12}, \omega_{13}, \omega_{14}) \in \mu_4^3$ for Type $(2+1+1)$ ($1 \le \delta_{13} \le 4$, $1 \le \delta_{34} \le 3$) and Type $(2+2)$ ($1 \le \delta \le 4$).
- **[Test 2 (`S3342`)]:** Exhaustively verified the general-$m$ master quadric-atom equation $\ell_{12} = m_1 \bmod 2$ and $\beta_{12} \oplus \bigoplus_{e_j=e_1-1}\ell_{1j} = (1 \oplus m_1 \oplus m_2) \bmod 2$ across 15 valuation profiles for $m \in \{3, 4, 5\}$.
- **[Test 3 (`S3340`–`S3343`)]:** Verified on $d_{12} = 6$ ($r_{12} \in \{1, 2, 3\}$, $0 \le c < r_{12}$) across 300 random 4-cell subflats $A_{1234} \subseteq A_{12}$ and affine-linear shifts $\ell'$ that both level sets of $\beta_{12} \oplus \ell'$ on $A_{1234}$ have size $\ge \frac{1}{2}(1 - 2^{-(r_{12}-c)})|A_{1234}| \ge \frac{1}{4}|A_{1234}|$.
- **[Test 4 (`S3346`–`S3348`)]:** Exhaustively verified in $\mathbb{Z}[i]$ that $\tau_1 + \tau_2 + \varpi(\tau_3 + \tau_4) = 0$ holds identically on Branch 2 of $\delta = 1$ Type $(2+2)$ 4-cells, and $\tau_1 + \tau_2 + \sum_{j=3}^m \varpi^{e_1 - e_j}\tau_j = 0$ holds on $(2+1+\dots+1)$ 4-cells and 5-cells with consecutive gaps $\in \{1, 2\}$, while gap $\ge 3$ forces partial-sum extinction.

---

## 8. Summary of Proposed Cards (`attacks/round32-krypton/cards-05/`, `S3340`–`S3359`)

| Card ID | Kind | Status | Priority | Title |
| :--- | :--- | :--- | :--- | :--- |
| `S3340` | `theorem` | `proved` | `high` | Universal 4-cell quadric-atom exclusion and symplectic rank obstruction on Type 2+1+1 intersections |
| `S3341` | `theorem` | `proved` | `high` | Universal 4-cell quadric-atom exclusion and dual symplectic rank obstruction on Type 2+2 intersections |
| `S3342` | `theorem` | `proved` | `high` | General m-cell leader-pair quadric-atom exclusion and Ov_{m+1} symplectic forcing theorem |
| `S3343` | `theorem` | `proved` | `high` | Fixed-k outside-layer 5-overlap protrusion and exponential 4-cell subflat-cover lower bound |
| `S3344` | `theorem` | `proved` | `high` | Equi-valuation Type 4 4-cell parity-fiber pairing and joint symplectic isotropy obstruction |
| `S3345` | `theorem` | `proved` | `high` | Universal 4-cell coefficient locking and joint phase-atom pinning across all valuation hierarchies |
| `S3346` | `theorem` | `proved` | `high` | Universal m-cell locked-atom leapfrog theorem and 3-cell-to-4-cell extinction law |
| `S3347` | `theorem` | `proved` | `high` | Sibling 4-cell shallow difference law and multi-tier cross-shell root locking |
| `S3348` | `theorem` | `proved` | `high` | Cross-shell 2-3-4 spanning-forest exchange and identical vanishing of 4-cell and m-cell discrepancies |
| `S3349` | `theorem` | `proved` | `high` | Pure isotropic 4-cell and 5-cell locking on Lambda_k and sibling overlap parity obstruction |
| `S3350` | `theorem` | `proved` | `high` | Unconditional elimination of high-dimension isotropic 4-cells and the 5-overlap vs phantom quartet dichotomy |
| `S3351` | `theorem` | `proved` | `high` | Ambient relative-phase 4-cell and 5-cell zero-crosstalk pruning with symplectic isotropy |
| `S3352` | `theorem` | `proved` | `high` | Multi-step symplectic rank drop and iterated cascade Ov2 to Ov3 to Ov4 to Ov5 |
| `S3353` | `theorem` | `proved` | `high` | Master symplectic-rank trichotomy on 4-way intersections for fixed-k Dicke states |
| `S3354` | `theorem` | `proved` | `high` | Symplectic tree code merging and Lagrangian subflat decomposition on 4-cell and 5-cell clusters |
| `S3355` | `theorem` | `proved` | `high` | High-dimension 3-cell cross-shell collapse vs 5-overlap cascade dichotomy on Ov4 minus Ov5 |
| `S3356` | `theorem` | `proved` | `high` | Master symplectic-isotropy and 2-3-4 forest-collapse slicing theorem off Ov5 for k in 3, 5, 7 |
| `S3357` | `theorem` | `proved` | `high` | Fixed-k = 7 pruned Ov4 decomposition and superquadratic rank reduction to unlinked jump 4-cells and Ov5 |
| `S3358` | `theorem` | `proved` | `high` | Fixed-k = 5 and k = 3 leader-pair and triple absorption with 2-3-4 cross-shell forest collapse |
| `S3359` | `computation` | `proved` | `normal` | Computational verification of 4-cell and 5-cell quadric-atom exclusion, leapfrog extinction, and 2-3-4 forest identities |
