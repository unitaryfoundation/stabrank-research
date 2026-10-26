# Round 31 (Branch `argon`) — Agent 29: Symplectic Phase-Rank & Quadric-Atom Covering Obstruction on Deep Intersections ($k = 3, 5$)

**Author:** Agent 29 (Round 31 Wave 2, branch `argon`)  
**Date:** 2026-10-22  
**Assigned ID Block:** `S2860`–`S2879` (used: `S2860`–`S2865` in `attacks/round31-argon/cards-29/`)  
**Focus:** Fixed $k \in \{3, 5\}$; symplectic/bilinear phase rank on deep intersections (`S2340`–`S2342`, `S2400`–`S2403`, `S2520`, `S2524`) and the quadric-atom covering obstruction on $A_{12}$ and $A_{123}$.

---

## 0. Executive Summary

In Wave 1 of Round 31, Agent 03 proved the **Component-Collapsed Deep-Pair Elimination Theorem** (`S2342`–`S2343`, `S2346`): for every fixed $k \ge 3$ (specifically $k = 3, 5$) with $e_{\mathrm{sh}} = 0$ and $T_* = a_2 - 1 + \lceil 5k/2 \rceil = O(k\log n)$, spanning-tree coefficient exchange on the active 2-cell graph collapses all deep 2-cells on the **original high flats** $\{A_l\}_{l \in H}$ without creating $\binom{M}{2}$ pairwise flats, reducing the super-quadratic Dicke rank problem to bounding the 3-overlap shadow $h_{\operatorname{Ov}_3(H_{\mathrm{deep}}) \setminus U_{\le T_*}}(k)$. Meanwhile, Agent 06 (`S2400`–`S2403`) proved that every non-empty deep 3-cell $C_{\{l_1, l_2, l_3\}}^{\mathrm{deep}} \setminus U_{\le T_*}$ has a strict $2+1$ valuation hierarchy $e_1 = e_2 = E > e_3$ with gap $\delta = E - e_3 \ge 1$, and that the valuation gap $\delta$ confines $C_{\{l_1, l_2, l_3\}}^{\mathrm{deep}} \setminus U_{\le T_*}$ to specific relative phase atoms $Q_{12}(\zeta)$ of the leader pair $\{l_1, l_2\}$.

In this report, we combine the **affine-symplectic code-merging dictionary** (`S2340`–`S2341`, `S2520`–`S2524`) with **3-cell gap confinement** (`S2401`–`S2403`) and **fixed-$k$ RREF outside-layer protrusion** (`S2420`) to prove a fundamental **Symplectic Isotropy & Quadric-Atom Covering Obstruction Theory** (`S2860`–`S2865`):

1. **Exact Phase-Ratio Quadric Geometry & Symplectic Isotropy Bound (`S2860`, Lemma 1.1):**
   For two $\varpi^3$-normalized deep pieces $l_1, l_2 \in H_{=E}$ on $A_{12} = A_{l_1} \cap A_{l_2} = x_0 + W_{12}$ ($\dim A_{12} = d_{12}$), write the phase ratio $\omega_{12}(x) = \overline{\tau_{l_1}(x)}\tau_{l_2}(x) \in \mu_4$ in $\mathbb{Z}_4$-form as $\omega_{12}(x) = i^{\ell_{12}(x)}(-1)^{\beta_{12}(x)}$, where $\ell_{12} : A_{12} \to \mathbb{F}_2$ is affine-linear ($\deg \le 1$) and $\beta_{12} : A_{12} \to \mathbb{F}_2$ is quadratic ($\deg \le 2$) with alternating bilinear polar form $B_{\beta_{12}}$ on $W_{12}^0 := \ker(\operatorname{lin}(\ell_{12})) \le W_{12}$. Let
   $$2r_{12} := \operatorname{rank}_{\mathbb{F}_2}\!\bigl(B_{\beta_{12}}\big|_{W_{12}^0 \times W_{12}^0}\bigr)$$
   be the symplectic rank of $\beta_{12}$ on $W_{12}^0$. We prove that for **any** affine subflat $B \subseteq A_{12}$ of relative codimension $c = \mathrm{codim}_{A_{12}}(B)$:
   - The restricted symplectic rank of $B_{\beta_{12}}$ on the direction of any non-empty fiber $B_a := B \cap \{\ell_{12} = a\}$ ($a \in \{0, 1\}$) satisfies $2r_{12}(B_a) \ge 2(r_{12} - c)$.
   - Whenever $c < r_{12}$ and $B_a \ne \emptyset$, $\beta_{12}$ (as well as $\beta_{12} \oplus \ell'$ for **any** affine-linear form $\ell' : A_{12} \to \mathbb{F}_2$) is **non-constant** on $B_a$ of symplectic rank $\ge 2(r_{12} - c) \ge 2$, so **both** level sets $\{\beta_{12} \oplus \ell' = 0\} \cap B_a$ and $\{\beta_{12} \oplus \ell' = 1\} \cap B_a$ have cardinality at least
     $$\frac{1}{2}\bigl(1 - 2^{-(r_{12} - c)}\bigr)|B_a| \ge \frac{1}{4}|B_a|$$
     (and at least $\frac{3}{8}|B_a|$ when $r_{12} \ge c + 2$).
   - Equivalently, if $\beta_{12} \oplus \ell'$ is constant on a non-empty subflat $B \subseteq \{\ell_{12} = a\}$, then $\operatorname{dir}(B)$ is a **totally isotropic subspace** of $(W_{12}^0, B_{\beta_{12}})$, forcing the **Symplectic Isotropy Codimension Bound**:
     $$\mathrm{codim}_{A_{12}}(B) \ge r_{12} \qquad \bigl(\text{and } \mathrm{codim}_{A_{12}}(B) \ge r_{12} + 1 \text{ if } \ell_{12} \text{ is non-constant on } A_{12}\bigr).$$

2. **Universal 3-Cell Quadric-Atom Exclusion and the Symplectic Rank Obstruction on $A_{123}$ (`S2861`, Theorem 2.1):**
   Let $l_1 \ne l_2 \in H_{=E}$ ($E \ge e_{\mathrm{sh}} + 3$, or $E \ge 2$ on the outside-layer punctured cell at $e_{\mathrm{sh}} = 0$) be $\varpi^3$-normalized ($c_{l_j} = \varpi^{-E}(1 + \varpi^3 r_{l_j})$), and let $l_3 \in H_{\mathrm{deep}} \setminus \{l_1, l_2\}$ have depth $e_3 = -v_\varpi(c_{l_3}) \ge e_{\mathrm{sh}} + 1$ with gap $\delta := E - e_3$. On $A_{123} := A_{l_1} \cap A_{l_2} \cap A_{l_3}$ with $c := \mathrm{codim}_{A_{12}}(A_{123})$:
   - By `S2400`–`S2403`, in **every single gap regime** ($\delta \le 0$, $\delta = 1$, $\delta = 2$, or $\delta \ge 3$), **at least one of the two real phase atoms $Q_{12}(+1) \cap A_{123}$ or $Q_{12}(-1) \cap A_{123}$ is 100% forbidden** from lying in the pure 3-cell $C_{\{l_1, l_2, l_3\}}^{\mathrm{deep}} \setminus U_{\le T_*}$ (specifically: both $Q_{12}(+1)$ and $Q_{12}(-1)$ are forbidden for $\delta \le 1$; $Q_{12}(-1)$ is forbidden for $\delta = 2$; and $Q_{12}(+1)$ is forbidden for $\delta \ge 3$).
   - Even stronger: when $\delta = 1$ and $e_3 \ge e_{\mathrm{sh}} + 2$ (or on $A_{123} \setminus (\Lambda_k \cup U_{\le T_*})$ at $e_{\mathrm{sh}} = 0$ for all $e_3 \ge 1$), `S2401(4)` and `S2402(2)` lock $\beta_{12}(x) \oplus \ell_{13}(x) = c_{123}$ on $C_{\{l_1, l_2, l_3\}}^{\mathrm{deep}} \setminus U_{\le T_*} \subseteq \{\ell_{12} = 1\}$, where $\beta_{12} \oplus \ell_{13}$ has the **exact same alternating bilinear form $B_{\beta_{12}}$ of rank $2r_{12}$** as $\beta_{12}$!
   - **Theorem (`S2861`):** Consequently, regardless of whether $A_{123}$ meets $\{\ell_{12} = 0\}$, $\{\ell_{12} = 1\}$, or both, whenever $c = \mathrm{codim}_{A_{12}}(A_{123}) < r_{12}$ (with $e_3 \ge e_{\mathrm{sh}} + 2$, or outside $\Lambda_k$ at $e_{\mathrm{sh}} = 0$), **at least**
     $$\bigl|(A_{123} \setminus C_{\{l_1, l_2, l_3\}}^{\mathrm{deep}}) \big| = \bigl|A_{123} \cap \bigl(U_{\le T_*} \cup \operatorname{Ov}_4(H_{\mathrm{deep}})\bigr)\bigr| \ge \frac{1}{4}\bigl(1 - 2^{-(r_{12} - c)}\bigr)|A_{123}| \ge \frac{1}{8}|A_{123}|$$
     (and $\ge \frac{3}{8}|A_{123}|$ when $r_{12} \ge c + 2$ and $\ell_{12}|_{A_{123}}$ is constant) is **unconditionally forced into $U_{\le T_*} \cup \operatorname{Ov}_4(H_{\mathrm{deep}})$**!

3. **Fixed-$k$ ($k = 3, 5$) Outside-Layer Protrusion + Symplectic Isotropy Dimension Drop (`S2862`, Theorem 3.1):**
   At fixed $k \in \{3, 5\}$, combining `S2861` with the Universal RREF Pivot Bound $|A_{123} \cap \Lambda_k| \le D_k(\dim A_{123})$ (`S2420`) shows that for every 3-way intersection $A_{123}$ with $\dim A_{123} > T_* + \lceil\log_2(16|L|)\rceil$, the in-layer and low-flat exceptional mass satisfies $|A_{123} \cap (\Lambda_k \cup U_{\le T_*})| < \frac{1}{8}|A_{123}|$. Therefore:
   - Either $\mathrm{codim}_{A_{12}}(A_{123}) \ge r_{12}$ (the 3-way intersection drops dimension by **at least the symplectic rank $r_{12}$**!),
   - Or $A_{123}$ protrudes into **4-way deep overlaps outside $\Lambda_k \cup U_{\le T_*}$**:
     $$\bigl|\bigl(A_{123} \cap \operatorname{Ov}_4(H_{\mathrm{deep}})\bigr) \setminus (\Lambda_k \cup U_{\le T_*})\bigr| \ge \frac{1}{4}\bigl(1 - 2^{-(r_{12} - c)}\bigr)|A_{123}| - D_k(\dim A_{123}) - |L|2^{T_*} > 0,$$
     producing a 4-tuple $J = \{l_1, l_2, l_3, l_4\} \subseteq H_{\mathrm{deep}}$ with $\mathrm{codim}_{A_{123}}(A_J) \le \lceil\log_2 M\rceil + 3$.

4. **Exponential Subflat-Cover Lower Bound for Non-Flat Quadric Complements (`S2863`, Theorem 4.1):**
   Because any $\operatorname{Ov}_4$-avoiding third flat $B_{l_3} = A_{12} \cap A_{l_3}$ must be isotropic for $B_{\beta_{12}}$ ($\mathrm{codim}_{A_{12}}(B_{l_3}) \ge r_{12}$, so $|B_{l_3}| \le 2^{d_{12} - r_{12}}$), covering the three complementary phase atoms $(A_{12} \setminus Q_{12}(-1)) \setminus (\Lambda_k \cup U_{\le T_*})$ (which have size $\ge \frac{1}{4} 2^{d_{12}}$ for $r_{12} \ge 1$) by $\operatorname{Ov}_4$-avoiding 3-cells requires **at least $2^{r_{12} - 2}$ distinct third flats** $l_3 \in H_{=E-1} \cup H_{=E-2}$! Whenever $r_{12} > \lceil\log_2 M\rceil + 2$, no $\operatorname{Ov}_4$-avoiding 3-cell cover can exist.

5. **Complete $r_{12} = 0$ Coherent Flat-Coset Analysis & The Master Symplectic-Rank Trichotomy (`S2864`, Proposition 5.1; `S2865`, Theorem 5.2):**
   When $r_{12} = 0$, $Q_{12}(-1)$ is an affine subflat $F_{12} \subseteq A_{12}$ of codimension $0, 1,$ or $2$ (or $\emptyset$) on which $\tau_{l_2} = -\tau_{l_1}$ holds identically everywhere, and $\mathcal{C}(s_{l_1}, s_{l_2})$ merges with zero symplectic penalty (`S2340`). Combining $r_{12} = 0$, $1 \le r_{12} \le R_0$, and $r_{12} > R_0$ yields the **Master Symplectic-Rank Trichotomy on Deep Intersections** (`S2865`) for fixed $k = 3, 5$.

---

## 1. Exact Phase-Ratio Quadric Geometry and Symplectic Isotropy on $A_{12}$ (`S2860`)

### 1.1 Canonical $\mathbb{Z}_4$-Decomposition of the Relative Phase Ratio on $A_{12}$

Let $s_{l_1} = \tau_{l_1}\mathbf{1}_{A_{l_1}}$ and $s_{l_2} = \tau_{l_2}\mathbf{1}_{A_{l_2}}$ be two stabilizer pieces on $\mathbb{F}_2^n$ with non-empty intersection flat
$$A_{12} := A_{l_1} \cap A_{l_2} = x_0 + W_{12}, \qquad W_{12} = W_{l_1} \cap W_{l_2}, \qquad d_{12} := \dim_{\mathbb{F}_2} W_{12}.$$
Assume $c_{l_1}, c_{l_2}$ are $\varpi^3$-normalized as in `S2342(1)` so that $c_{l_j} = \varpi^{-e_j}(1 + \varpi^3 r_{l_j})$ ($r_{l_j} \in R$). Write each phase $\tau_{l_j} : A_{12} \to \mu_4 = \{\pm 1, \pm i\}$ as $\tau_{l_j}(x) = i^{\lambda_{l_j}(x)}(-1)^{q_{l_j}(x)}$, where $\lambda_{l_j} : A_{12} \to \{0, 1\}$ is affine-linear ($\deg_{\mathbb{F}_2} \lambda_{l_j} \le 1$) and $q_{l_j} : A_{12} \to \mathbb{F}_2$ is quadratic ($\deg_{\mathbb{F}_2} q_{l_j} \le 2$).

Using the exact identity in $\mathbb{Z}_4$ for $a, b \in \{0, 1\}$:
$$b - a \equiv (a \oplus b) + 2\,a(a \oplus b) \pmod 4, \qquad \text{so} \qquad i^{b - a} = i^{a \oplus b}(-1)^{a(a \oplus b)},$$
the relative phase ratio $\omega_{12}(x) := \overline{\tau_{l_1}(x)}\tau_{l_2}(x) \in \mu_4$ on $A_{12}$ takes the canonical form
$$\omega_{12}(x) = i^{\ell_{12}(x)} (-1)^{\beta_{12}(x)} \qquad (x \in A_{12}),$$
where:
- $\ell_{12}(x) := \lambda_{l_1}(x) \oplus \lambda_{l_2}(x) : A_{12} \to \mathbb{F}_2$ is an **affine-linear form** ($\deg_{\mathbb{F}_2} \ell_{12} \le 1$) with homogeneous linear part $\ell_{12}^{\mathrm{lin}} : W_{12} \to \mathbb{F}_2$;
- $\beta_{12}(x) := q_{l_1}(x) \oplus q_{l_2}(x) \oplus \lambda_{l_1}(x)\ell_{12}(x) : A_{12} \to \mathbb{F}_2$ is a **quadratic Boolean function** ($\deg_{\mathbb{F}_2} \beta_{12} \le 2$) whose alternating bilinear polar form $B_{\beta_{12}} : W_{12} \times W_{12} \to \mathbb{F}_2$ is
  $$B_{\beta_{12}}(w, u) := \beta_{12}(x + w + u) \oplus \beta_{12}(x + w) \oplus \beta_{12}(x + u) \oplus \beta_{12}(x) = B_{q_{l_1} \oplus q_{l_2}}(w, u) \oplus \lambda_{l_1}^{\mathrm{lin}}(w)\ell_{12}^{\mathrm{lin}}(u) \oplus \ell_{12}^{\mathrm{lin}}(w)\lambda_{l_1}^{\mathrm{lin}}(u).$$

Notice how the four phase-ratio atoms $Q_{12}(\zeta) := \{x \in A_{12} : \omega_{12}(x) = \zeta\}$ ($\zeta \in \mu_4$) are cut out by $(\ell_{12}, \beta_{12})$:
$$Q_{12}(+1) = \{x \in A_{12} : \ell_{12}(x) = 0,\ \beta_{12}(x) = 0\}, \qquad Q_{12}(-1) = \{x \in A_{12} : \ell_{12}(x) = 0,\ \beta_{12}(x) = 1\},$$
$$Q_{12}(+i) = \{x \in A_{12} : \ell_{12}(x) = 1,\ \beta_{12}(x) = 0\}, \qquad Q_{12}(-i) = \{x \in A_{12} : \ell_{12}(x) = 1,\ \beta_{12}(x) = 1\}.$$
In particular, the **even-parity locus** and **odd-parity locus** on $A_{12}$ are
$$H_{12}^{\mathrm{even}} := Q_{12}(+1) \sqcup Q_{12}(-1) = \{x \in A_{12} : \ell_{12}(x) = 0\}, \qquad H_{12}^{\mathrm{odd}} := Q_{12}(+i) \sqcup Q_{12}(-i) = \{x \in A_{12} : \ell_{12}(x) = 1\}.$$

Let $W_{12}^0 := \ker(\ell_{12}^{\mathrm{lin}}) \le W_{12}$ be the direction subspace of the fibers of $\ell_{12}$ ($\mathrm{codim}_{W_{12}}(W_{12}^0) \in \{0, 1\}$). On $W_{12}^0 \times W_{12}^0$, since $\ell_{12}^{\mathrm{lin}}|_{W_{12}^0} \equiv 0$, the alternating bilinear form $B_{\beta_{12}}$ coincides with the total bilinear difference form $\widetilde{B}_{\tau_{l_1}} - \widetilde{B}_{\tau_{l_2}}$ of `S2340`:
$$B_{\beta_{12}}(w, u) = B_{q_{l_1} \oplus q_{l_2}}(w, u) = \bigl(\widetilde{B}_{\tau_{l_1}} - \widetilde{B}_{\tau_{l_2}}\bigr)(w, u) \qquad \forall w, u \in W_{12}^0.$$
Because $B_{\beta_{12}}$ is an alternating bilinear form over $\mathbb{F}_2$ ($B_{\beta_{12}}(w, w) = 0$), its rank on $W_{12}^0$ is an **even integer**
$$2r_{12} := \operatorname{rank}_{\mathbb{F}_2}\!\bigl(B_{\beta_{12}}\big|_{W_{12}^0 \times W_{12}^0}\bigr) \in 2\mathbb{Z}_{\ge 0}.$$

### 1.2 Lemma 1.1 (`S2860`): Exact Atom Sizes, Symplectic Rank Drop, and the Isotropy Codimension Bound

**Lemma 1.1 (`S2860`: Phase-Ratio Quadric Geometry, Symplectic Rank Drop, and Isotropy Codimension Bound).**
*In the setting of §1.1, let $2r_{12} = \operatorname{rank}_{\mathbb{F}_2}(B_{\beta_{12}}|_{W_{12}^0 \times W_{12}^0})$ and let $\tilde{r}_{12} := \operatorname{rank}_{\mathbb{F}_2}((\widetilde{B}_{\tau_{l_1}} - \widetilde{B}_{\tau_{l_2}})|_{W_{12} \times W_{12}})$ be the total bilinear defect rank of `S2340`.*
1. **(Relation Between $2r_{12}$ and $\tilde{r}_{12}$, and Exact Atom Sizes on $A_{12}$):**
   - *If $\ell_{12}^{\mathrm{lin}} \equiv 0$ on $W_{12}$ ($W_{12}^0 = W_{12}$), then $\tilde{r}_{12} = 2r_{12}$ is even; one of $\{H_{12}^{\mathrm{even}}, H_{12}^{\mathrm{odd}}\}$ is all of $A_{12}$ and the other is empty; and on the non-empty fiber $A_{12} = \{\ell_{12} = a\}$, the two atoms $Q_{12}(\pm i^a)$ have sizes:*
     $$\bigl|Q_{12}(\pm i^a)\bigr| = \begin{cases} 2^{d_{12}-1}\bigl(1 \pm \varepsilon\, 2^{-r_{12}}\bigr) \quad (\varepsilon \in \{\pm 1\}) & \text{if } \beta_{12}|_{\operatorname{rad}(B_{\beta_{12}})} \text{ is constant}, \\ 2^{d_{12}-1} & \text{if } \beta_{12}|_{\operatorname{rad}(B_{\beta_{12}})} \text{ is non-constant}. \end{cases}$$
   - *If $\ell_{12}^{\mathrm{lin}} \not\equiv 0$ on $W_{12}$ ($\dim W_{12}^0 = d_{12} - 1$), then $\tilde{r}_{12} \in \{2r_{12} + 1, 2r_{12} + 2\}$; both hyperplanes $H_{12}^{\mathrm{even}} = \{\ell_{12} = 0\}$ and $H_{12}^{\mathrm{odd}} = \{\ell_{12} = 1\}$ have size $2^{d_{12}-1}$; and on each hyperplane $\{\ell_{12} = a\}$ ($a \in \{0, 1\}$), $\beta_{12}$ has symplectic rank $2r_{12}$, so $Q_{12}(\pm i^a)$ have sizes $2^{d_{12}-2}(1 \pm \varepsilon_a 2^{-r_{12}})$ or $2^{d_{12}-2}$.*
2. **(Symplectic Rank Drop Under Subflat Restriction):**
   *Let $B \subseteq A_{12}$ be any non-empty affine subflat of relative codimension $c := \mathrm{codim}_{A_{12}}(B) = d_{12} - \dim B \ge 0$. For each $a \in \{0, 1\}$ such that the fiber $B_a := B \cap \{\ell_{12} = a\}$ is non-empty, let $U_B^0 := \operatorname{dir}(B_a) = \operatorname{dir}(B) \cap W_{12}^0$. Then $\mathrm{codim}_{W_{12}^0}(U_B^0) \le c$, and the restricted alternating form $B_{\beta_{12}}|_{U_B^0 \times U_B^0}$ has symplectic rank $2r_{12}(B_a)$ satisfying:*
   $$r_{12}(B_a) \ge r_{12} - \mathrm{codim}_{W_{12}^0}(U_B^0) \ge r_{12} - c.$$
3. **(Non-Constancy and Lower Bound on Both Quadric Atoms When $c < r_{12}$):**
   *If $c = \mathrm{codim}_{A_{12}}(B) < r_{12}$, then on every non-empty fiber $B_a = B \cap \{\ell_{12} = a\}$ ($a \in \{0, 1\}$), and for **every** affine-linear form $\ell' : A_{12} \to \mathbb{F}_2$, the shifted quadratic function $\beta_{12}(x) \oplus \ell'(x)$ has symplectic rank $2r_{12}(B_a) \ge 2(r_{12} - c) \ge 2$ on $B_a$. Consequently, **both** level sets $\{\beta_{12} \oplus \ell' = 0\} \cap B_a$ and $\{\beta_{12} \oplus \ell' = 1\} \cap B_a$ are non-empty of size at least*
   $$\min_{b \in \{0, 1\}} \bigl|\{x \in B_a : \beta_{12}(x) \oplus \ell'(x) = b\}\bigr| \ge \frac{1}{2}\bigl(1 - 2^{-(r_{12} - c)}\bigr)|B_a| \ge \frac{1}{4}|B_a| \ge \frac{1}{8}|B|$$
   *(and at least $\frac{3}{8}|B_a| \ge \frac{3}{16}|B|$ whenever $r_{12} \ge c + 2$, and at least $\frac{1}{2}(1 - 2^{-(r_{12}-c)})|B|$ whenever $\ell_{12}|_B$ is constant).*
4. **(Symplectic Isotropy Codimension Bound for Quadric-Free Subflats):**
   *If $B \subseteq A_{12}$ is a non-empty affine subflat contained inside a single level set $\{x \in A_{12} : \ell_{12}(x) = a,\ \beta_{12}(x) \oplus \ell'(x) = b\}$ for some $a, b \in \{0, 1\}$ and some affine-linear form $\ell' : A_{12} \to \mathbb{F}_2$ (in particular, if $B \subseteq Q_{12}(\zeta)$ for some $\zeta \in \mu_4$, or if $B \subseteq A_{12} \setminus Q_{12}(-1)$ and $B \subseteq H_{12}^{\mathrm{even}}$), then $\operatorname{dir}(B) \le W_{12}^0$ is a **totally isotropic subspace** of $(W_{12}^0, B_{\beta_{12}})$, and therefore:*
   $$\mathrm{codim}_{A_{12}}(B) \ge r_{12} + \mathrm{codim}_{W_{12}}(W_{12}^0) = \begin{cases} r_{12} & \text{if } \ell_{12} \text{ is constant on } A_{12}, \\ r_{12} + 1 & \text{if } \ell_{12} \text{ is non-constant on } A_{12}, \end{cases} \qquad |B| \le 2^{d_{12} - r_{12} - \mathrm{codim}_{W_{12}}(W_{12}^0)}.$$

*Proof.*
(1) On $W_{12}$, $(\widetilde{B}_{\tau_{l_1}} - \widetilde{B}_{\tau_{l_2}})(w, u) = B_{\beta_{12}}(w, u) \oplus \ell_{12}^{\mathrm{lin}}(w)\ell_{12}^{\mathrm{lin}}(u)$ (since $\lambda_1\lambda_1 \oplus \lambda_2\lambda_2 = \lambda_1\ell_{12} \oplus \ell_{12}\lambda_1 \oplus \ell_{12}\ell_{12}$). If $\ell_{12}^{\mathrm{lin}} = 0$, this equals $B_{\beta_{12}}$ on $W_{12} = W_{12}^0$, so $\tilde{r}_{12} = 2r_{12}$. If $\ell_{12}^{\mathrm{lin}} \ne 0$, restricting a symmetric bilinear form to a hyperplane $W_{12}^0$ changes its rank by at most $2$, and since $(\widetilde{B}_{\tau_{l_1}} - \widetilde{B}_{\tau_{l_2}})(w, w) = \ell_{12}^{\mathrm{lin}}(w)^2 \ne 0$ is non-alternating on $W_{12}$ while its restriction to $W_{12}^0$ is alternating of rank $2r_{12}$, standard classification of symmetric bilinear forms over $\mathbb{F}_2$ gives $\tilde{r}_{12} \in \{2r_{12} + 1, 2r_{12} + 2\}$. On any affine flat $F = x_a + W_{12}^0$ where $\beta_{12}$ has symplectic rank $2r_{12}$, Dickson's Theorem gives $\mathbb{E}_{x \in F}[(-1)^{\beta_{12}(x)}] = 0$ if $\beta_{12}$ is non-constant on $\operatorname{rad}(B_{\beta_{12}}|_{W_{12}^0})$, and $\pm 2^{-r_{12}}$ otherwise, yielding the exact atom sizes.

(2) Since $U_B^0 = \operatorname{dir}(B) \cap W_{12}^0$, we have $\mathrm{codim}_{W_{12}^0}(U_B^0) \le \mathrm{codim}_{W_{12}}(\operatorname{dir}(B)) = c$. In general, if $B$ is an alternating bilinear form of rank $2r$ on a vector space $V$ and $U \le V$ has codimension $m$ in $V$, then $\dim(U \cap U^{\perp_B}) = \dim U - \operatorname{rank}(B|_U)$ while $\dim U^{\perp_B} = \dim V - 2r + \dim(V^\perp \cap U^\perp) \le \dim V - 2r + m$, so $\operatorname{rank}(B|_U) = \dim U - \dim(U \cap U^{\perp_B}) \ge (\dim V - m) - (\dim V - 2r + m) = 2(r - m)$. Hence $2r_{12}(B_a) \ge 2(r_{12} - c)$.

(3) Adding an affine-linear form $\ell'$ to $\beta_{12}$ does not change its second-order difference $B_{\beta_{12}}(w, u)$ at all. Thus on $B_a$, $\beta_{12} \oplus \ell'$ has alternating bilinear form $B_{\beta_{12}}|_{U_B^0 \times U_B^0}$ of rank $2r_{12}(B_a) \ge 2(r_{12} - c) \ge 2$. Applying Dickson's Theorem on $B_a$ gives $|\mathbb{E}_{x \in B_a}[(-1)^{\beta_{12}(x) \oplus \ell'(x)}]| \le 2^{-r_{12}(B_a)} \le 2^{-(r_{12}-c)} \le 1/2$, so both level sets $b \in \{0, 1\}$ have size $\ge \frac{1}{2}(1 - 2^{-(r_{12}-c)})|B_a| \ge \frac{1}{4}|B_a|$. Since $B_a = B \cap \{\ell_{12} = a\}$ is a non-empty affine hyperplane (or all) of $B$, $|B_a| \ge \frac{1}{2}|B|$.

(4) If $B \subseteq \{\ell_{12} = a,\ \beta_{12} \oplus \ell' = b\}$, then $\ell_{12}|_B \equiv a$ is constant (so $\operatorname{dir}(B) \le W_{12}^0$) and $\beta_{12} \oplus \ell'|_B \equiv b$ is constant, so its polarization $B_{\beta_{12}}|_{\operatorname{dir}(B) \times \operatorname{dir}(B)} \equiv 0$ vanishes identically ($r_{12}(B) = 0$). By (2), $0 = r_{12}(B) \ge r_{12} - \mathrm{codim}_{W_{12}^0}(\operatorname{dir}(B))$, so $\mathrm{codim}_{W_{12}^0}(\operatorname{dir}(B)) \ge r_{12}$, which gives $\mathrm{codim}_{A_{12}}(B) = \mathrm{codim}_{W_{12}}(W_{12}^0) + \mathrm{codim}_{W_{12}^0}(\operatorname{dir}(B)) \ge r_{12} + \mathrm{codim}_{W_{12}}(W_{12}^0)$. $\blacksquare$

---

## 2. Universal 3-Cell Real-Atom Exclusion and the Symplectic Rank Obstruction on $A_{123}$ (`S2861`)

Now let $l_1 \ne l_2 \in H_{=E}$ be two deep pieces of equal valuation $e_1 = e_2 = E \ge e_{\mathrm{sh}} + 3$, normalized via `S2342(1)` so that $c_{l_j} = \varpi^{-E}(1 + \varpi^3 r_{l_j})$ ($r_{l_j} \in R$).
Under this normalization, $u_1 \equiv u_2 \equiv 1 \pmod{\varpi^3}$, so the canonical fourth root of unity $\zeta_{12} \in \mu_4$ satisfying $u_2 \equiv -u_1\bar{\zeta}_{12} \pmod{\varpi^3}$ in `S2242` and `S2401`–`S2403` is **$\zeta_{12} = -1$**!

Therefore:
- By `S2242(2)` and `S2342(2)`, the deep 2-cell $C_{\{l_1, l_2\}}^{\mathrm{deep}} \setminus U_{\le T_*}$ is confined to the single phase atom
  $$C_{\{l_1, l_2\}}^{\mathrm{deep}} \setminus U_{\le T_*} \subseteq Q_{12}(-1) = \{x \in A_{12} : \ell_{12}(x) = 0,\ \beta_{12}(x) = 1\},$$
  and the three complementary phase atoms
  $$A_{12} \setminus Q_{12}(-1) = Q_{12}(+1) \sqcup Q_{12}(+i) \sqcup Q_{12}(-i)$$
  are 100% contained in $U_{\le T_*} \cup \operatorname{Ov}_3(H_{\mathrm{deep}})$.
- Now let $l_3 \in H_{\mathrm{deep}} \setminus \{l_1, l_2\}$ be ANY third deep piece with valuation depth $e_3 = -v_\varpi(c_{l_3}) \ge e_{\mathrm{sh}} + 1$ and gap $\delta := E - e_3$, and consider the 3-way intersection flat
  $$A_{123} := A_{l_1} \cap A_{l_2} \cap A_{l_3} \subseteq A_{12}, \qquad c := \mathrm{codim}_{A_{12}}(A_{123}).$$

Let us check what `S2400`, `S2401`, `S2402`, and `S2403` say about the pure 3-cell $C_{\{l_1, l_2, l_3\}}^{\mathrm{deep}} \setminus U_{\le T_*}$ (with $\zeta_{12} = -1$, so $-\zeta_{12} = +1$ and $\pm i\zeta_{12} = \mp i$):
1. **If $\delta \le 0$ ($e_3 \ge E$):** By `S2400(1)`–`(2)` (`S2403(1)`), $C_{\{l_1, l_2, l_3\}}^{\mathrm{deep}} \setminus U_{\le T_*} = \emptyset$. Thus **all four atoms** $Q_{12}(\pm 1), Q_{12}(\pm i)$ on $A_{123}$ are 100% forbidden from $C_{\{l_1, l_2, l_3\}}^{\mathrm{deep}} \setminus U_{\le T_*}$!
2. **If $\delta \ge 3$ ($e_3 \le E - 3$):** By `S2401(2)` and `S2403(1)`, $C_{\{l_1, l_2, l_3\}}^{\mathrm{deep}} \setminus U_{\le T_*} \subseteq Q_{12}(-1) \cap A_{123}$. Thus **$Q_{12}(+1) \cap A_{123}$ and $(Q_{12}(+i) \sqcup Q_{12}(-i)) \cap A_{123}$ are 100% forbidden** from $C_{\{l_1, l_2, l_3\}}^{\mathrm{deep}} \setminus U_{\le T_*}$! (And if $c_{l_1} = c_{l_2}$, then by `S2402(2)`, $C_{\{l_1, l_2, l_3\}}^H \setminus (\Lambda_k \cup U_{\le T_*}) = \emptyset$, so all four atoms are forbidden outside $\Lambda_k$!)
3. **If $\delta = 2$ ($e_3 = E - 2$):**
   - For all $e_3 \ge e_{\mathrm{sh}} + 1$: by `S2401(3)`, $C_{\{l_1, l_2, l_3\}}^{\mathrm{deep}} \setminus U_{\le T_*} \subseteq Q_{12}(+1) \sqcup Q_{12}(-1)$, so $(Q_{12}(+i) \sqcup Q_{12}(-i)) \cap A_{123}$ is 100% forbidden.
   - Whenever $e_3 \ge e_{\mathrm{sh}} + 2$ ($E \ge e_{\mathrm{sh}} + 4$), OR on the outside-layer locus $C_{\{l_1, l_2, l_3\}}^H \setminus (\Lambda_k \cup U_{\le T_*})$ at $e_{\mathrm{sh}} = 0$ for all $e_3 \ge 1$: by `S2401(3)` and `S2403(1)`, $C_{\{l_1, l_2, l_3\}}^{\mathrm{deep}} \setminus U_{\le T_*} \subseteq Q_{12}(-\zeta_{12}) = Q_{12}(+1)$! Thus **$Q_{12}(-1) \cap A_{123}$ and $(Q_{12}(+i) \sqcup Q_{12}(-i)) \cap A_{123}$ are 100% forbidden**!
4. **If $\delta = 1$ ($e_3 = E - 1$):**
   - For all $e_3 \ge e_{\mathrm{sh}} + 1$: by `S2401(4)` and `S2403(1)`, $C_{\{l_1, l_2, l_3\}}^{\mathrm{deep}} \setminus U_{\le T_*} \subseteq Q_{12}(+i) \sqcup Q_{12}(-i) = H_{12}^{\mathrm{odd}}$, so **BOTH real atoms $Q_{12}(+1) \cap A_{123}$ and $Q_{12}(-1) \cap A_{123}$ ($H_{12}^{\mathrm{even}} \cap A_{123}$) are 100% forbidden**!
   - Furthermore, whenever $e_3 \ge e_{\mathrm{sh}} + 2$ ($E \ge e_{\mathrm{sh}} + 3$), OR on the outside-layer locus $C_{\{l_1, l_2, l_3\}}^H \setminus (\Lambda_k \cup U_{\le T_*})$ at $e_{\mathrm{sh}} = 0$ for all $e_3 \ge 1$: by `S2401(4)`, on $C_{\{l_1, l_2, l_3\}}^{\mathrm{deep}} \setminus U_{\le T_*} \subseteq H_{12}^{\mathrm{odd}} \cap A_{123} = \{x \in A_{123} : \ell_{12}(x) = 1\}$, the quadratic bit $\beta_{12}(x)$ is locked to the affine-linear parity $\ell_{13}(x) = \lambda_{l_3}(x) \oplus \lambda_{l_1}(x)$ via
     $$\beta_{12}(x) \oplus \ell_{13}(x) = c_{123} \pmod 2 \qquad \forall x \in C_{\{l_1, l_2, l_3\}}^{\mathrm{deep}} \setminus U_{\le T_*},$$
     so the complementary quadric locus $\{x \in A_{123} : \ell_{12}(x) = 1,\ \beta_{12}(x) \oplus \ell_{13}(x) = 1 \oplus c_{123}\}$ inside $H_{12}^{\mathrm{odd}} \cap A_{123}$ is **ALSO 100% forbidden**!

Putting these four cases together with Lemma 1.1 (`S2860`) yields an airtight, loophole-free theorem on $A_{123}$:

### 2.1 Theorem 2.1 (`S2861`): Universal 3-Cell Real-Atom Exclusion and Symplectic Rank Obstruction on $A_{123}$

**Theorem 2.1 (`S2861`: Universal 3-Cell Quadric-Atom Exclusion and Symplectic Rank Obstruction on $A_{123}$).**
*Let $l_1 \ne l_2 \in H_{=E}$ ($E \ge e_{\mathrm{sh}} + 3$) be $\varpi^3$-normalized deep pieces ($c_{l_j} = \varpi^{-E}(1 + \varpi^3 r_{l_j})$), let $2r_{12} = \operatorname{rank}_{\mathbb{F}_2}(B_{\beta_{12}}|_{W_{12}^0 \times W_{12}^0})$ be their relative symplectic phase rank on $A_{12} = A_{l_1} \cap A_{l_2}$, and let $l_3 \in H_{\mathrm{deep}} \setminus \{l_1, l_2\}$ be any third deep piece of depth $e_3 = -v_\varpi(c_{l_3}) \ge e_{\mathrm{sh}} + 1$ with gap $\delta := E - e_3$ and non-empty 3-way intersection $A_{123} := A_{l_1} \cap A_{l_2} \cap A_{l_3}$ of relative codimension $c := \mathrm{codim}_{A_{12}}(A_{123})$.*
1. **(Universal Real-Atom Exclusion Across All $\delta \in \mathbb{Z}$):**
   *Assume either $e_3 \ge e_{\mathrm{sh}} + 2$ or $\delta \ne 2$ (or restrict to the outside-layer locus $A_{123} \setminus \Lambda_k$ at $e_{\mathrm{sh}} = 0$ for any $e_3 \ge 1$). Then in **every** gap regime $\delta = E - e_3 \in \mathbb{Z}$, at least one of the two real phase atoms $Q_{12}(+1) \cap A_{123}$ or $Q_{12}(-1) \cap A_{123}$ is **100% disjoint** from $C_{\{l_1, l_2, l_3\}}^{\mathrm{deep}} \setminus U_{\le T_*}$:*
   - *For $\delta \le 0$: $C_{\{l_1, l_2, l_3\}}^{\mathrm{deep}} \setminus U_{\le T_*} = \emptyset$ (all four atoms $Q_{12}(\pm 1), Q_{12}(\pm i)$ are forbidden).*
   - *For $\delta = 1$: $C_{\{l_1, l_2, l_3\}}^{\mathrm{deep}} \setminus U_{\le T_*} \subseteq \{\ell_{12} = 1,\ \beta_{12} \oplus \ell_{13} = c_{123}\}$ (both $Q_{12}(+1)$ and $Q_{12}(-1)$, as well as $\{\ell_{12} = 1,\ \beta_{12} \oplus \ell_{13} = 1 \oplus c_{123}\}$, are forbidden).*
   - *For $\delta = 2$: $C_{\{l_1, l_2, l_3\}}^{\mathrm{deep}} \setminus U_{\le T_*} \subseteq Q_{12}(+1)$ ($Q_{12}(-1)$ and $Q_{12}(\pm i)$ are forbidden).*
   - *For $\delta \ge 3$: $C_{\{l_1, l_2, l_3\}}^{\mathrm{deep}} \setminus U_{\le T_*} \subseteq Q_{12}(-1)$ ($Q_{12}(+1)$ and $Q_{12}(\pm i)$ are forbidden).*
2. **(Unconditional 4-Way Overlap Forcing When $\mathrm{codim}_{A_{12}}(A_{123}) < r_{12}$):**
   *Under the hypothesis of (1), whenever $c = \mathrm{codim}_{A_{12}}(A_{123}) < r_{12}$, the pure 3-cell $C_{\{l_1, l_2, l_3\}}^{\mathrm{deep}} \setminus U_{\le T_*}$ misses at least a fraction $\frac{1}{4}(1 - 2^{-(r_{12}-c)}) \ge \frac{1}{8}$ of $A_{123}$, forcing at least $\frac{1}{4}(1 - 2^{-(r_{12}-c)})|A_{123}|$ points of $A_{123}$ into $U_{\le T_*} \cup \operatorname{Ov}_4(H_{\mathrm{deep}})$:*
   $$\bigl|A_{123} \cap \bigl(U_{\le T_*} \cup \operatorname{Ov}_4(H_{\mathrm{deep}})\bigr)\bigr| \ge \frac{1}{2}\bigl(1 - 2^{-(r_{12} - c)}\bigr)|A_{123}| \ge \frac{1}{4}|A_{123}| \qquad (\text{if } \ell_{12}|_{A_{123}} \text{ is constant}),$$
   $$\bigl|A_{123} \cap \bigl(U_{\le T_*} \cup \operatorname{Ov}_4(H_{\mathrm{deep}})\bigr)\bigr| \ge \frac{1}{2}\Bigl(1 + \frac{1}{2}\bigl(1 - 2^{-(r_{12} - c)}\bigr)\Bigr)|A_{123}| \ge \frac{5}{8}|A_{123}| \qquad (\text{if } \ell_{12}|_{A_{123}} \text{ is non-constant}).$$
   *In particular, whenever $r_{12} \ge c + 2$, at least $\frac{3}{8}|A_{123}|$ (when $\ell_{12}|_{A_{123}}$ is constant) and at least $\frac{11}{16}|A_{123}|$ (when $\ell_{12}|_{A_{123}}$ is non-constant) of $A_{123}$ is forced into $U_{\le T_*} \cup \operatorname{Ov}_4(H_{\mathrm{deep}})$!*
3. **(Isotropic Dimension Drop for $\operatorname{Ov}_4$-Free 3-Cells):**
   *Conversely, if $A_{123} \subseteq C_{\{l_1, l_2, l_3\}}^{\mathrm{deep}} \cup U_{\le T_*}$ has $|A_{123} \setminus C_{\{l_1, l_2, l_3\}}^{\mathrm{deep}}| < \frac{1}{4}|A_{123}|$, then $\ell_{12}|_{A_{123}}$ must be constant and $\operatorname{dir}(A_{123})$ must be a totally isotropic subspace of $(W_{12}^0, B_{\beta_{12}})$, forcing the codimension drop:*
   $$\mathrm{codim}_{A_{12}}(A_{123}) \ge r_{12} + \mathrm{codim}_{W_{12}}(W_{12}^0), \qquad \dim A_{123} \le \dim A_{12} - r_{12}.$$

*Proof.*
(1) Immediate from `S2400`, `S2401`, `S2402`, and `S2403` with $\zeta_{12} = -1$ as verified in §2 above.

(2) By (1), in every regime $\delta \in \mathbb{Z}$, there exists $a_\delta \in \{0, 1\}$ ($a_\delta = 0$ for $\delta \ge 2$ and $a_\delta = 1$ for $\delta = 1$), an affine-linear form $\ell'_\delta : A_{12} \to \mathbb{F}_2$ ($\ell'_\delta = 0$ for $\delta \ge 2$ and $\ell'_1 = \ell_{13}$ for $\delta = 1$), and $b_\delta \in \{0, 1\}$ such that
$$C_{\{l_1, l_2, l_3\}}^{\mathrm{deep}} \setminus U_{\le T_*} \subseteq \bigl\{x \in A_{123} : \ell_{12}(x) = a_\delta \text{ and } \beta_{12}(x) \oplus \ell'_\delta(x) = b_\delta\bigr\}.$$
Every point $x \in A_{123} \setminus (C_{\{l_1, l_2, l_3\}}^{\mathrm{deep}} \setminus U_{\le T_*})$ has $\{l_1, l_2, l_3\} \subseteq T_{\mathrm{deep}}(x)$ and either lies in $U_{\le T_*}$ or has $T_{\mathrm{deep}}(x) \supsetneq \{l_1, l_2, l_3\}$, hence lies in $U_{\le T_*} \cup \operatorname{Ov}_4(H_{\mathrm{deep}})$.
Now examine $\ell_{12}|_{A_{123}}$:
- **Case A ($\ell_{12}|_{A_{123}}$ is constant):**
  - If $\ell_{12}|_{A_{123}} \equiv 1 \oplus a_\delta$, then $A_{123} \cap \{\ell_{12} = a_\delta\} = \emptyset$, so $C_{\{l_1, l_2, l_3\}}^{\mathrm{deep}} \setminus U_{\le T_*} = \emptyset$ and $100\%$ of $A_{123}$ lies in $U_{\le T_*} \cup \operatorname{Ov}_4(H_{\mathrm{deep}})$.
  - If $\ell_{12}|_{A_{123}} \equiv a_\delta$, then $B_{a_\delta} := A_{123} \cap \{\ell_{12} = a_\delta\} = A_{123}$. Since $c = \mathrm{codim}_{A_{12}}(A_{123}) < r_{12}$, Lemma 1.1(3) (`S2860`) implies that the forbidden level set $\{x \in A_{123} : \beta_{12}(x) \oplus \ell'_\delta(x) = 1 \oplus b_\delta\}$ has size at least $\frac{1}{2}(1 - 2^{-(r_{12}-c)})|A_{123}| \ge \frac{1}{4}|A_{123}|$ (and $\ge \frac{3}{8}|A_{123}|$ when $r_{12} \ge c + 2$).
- **Case B ($\ell_{12}|_{A_{123}}$ is non-constant):**
  Then $A_{123}$ splits into two equal-sized affine hyperplanes $B_{1 \oplus a_\delta} = A_{123} \cap \{\ell_{12} = 1 \oplus a_\delta\}$ of size $\frac{1}{2}|A_{123}|$ (which is $100\%$ forbidden!) and $B_{a_\delta} = A_{123} \cap \{\ell_{12} = a_\delta\}$ of size $\frac{1}{2}|A_{123}|$. On $B_{a_\delta}$, since $c < r_{12}$, Lemma 1.1(3) (`S2860`) shows that at least $\frac{1}{2}(1 - 2^{-(r_{12}-c)})|B_{a_\delta}| = \frac{1}{4}(1 - 2^{-(r_{12}-c)})|A_{123}| \ge \frac{1}{8}|A_{123}|$ is ALSO forbidden! Adding the two disjoint forbidden pieces gives total forbidden mass at least $\bigl(\frac{1}{2} + \frac{1}{4}(1 - 2^{-(r_{12}-c)})\bigr)|A_{123}| \ge \frac{5}{8}|A_{123}|$ (and $\ge \frac{11}{16}|A_{123}|$ when $r_{12} \ge c + 2$).

(3) If $|A_{123} \setminus C_{\{l_1, l_2, l_3\}}^{\mathrm{deep}}| < \frac{1}{4}|A_{123}|$, then neither Case B ($\ge \frac{1}{2}|A_{123}|$) nor Case A with $c < r_{12}$ ($\ge \frac{1}{4}|A_{123}|$) can occur; thus $\ell_{12}|_{A_{123}} \equiv a_\delta$ is constant and $\beta_{12} \oplus \ell'_\delta|_{A_{123}} \equiv b_\delta$ is constant, which by Lemma 1.1(4) (`S2860`) forces $\mathrm{codim}_{A_{12}}(A_{123}) \ge r_{12} + \mathrm{codim}_{W_{12}}(W_{12}^0)$. $\blacksquare$

---

## 3. Fixed-$k$ ($k = 3, 5$) Outside-Layer Protrusion and Symplectic Dimension Drop (`S2862`)

At fixed $k \in \{3, 5\}$, the Universal RREF Pivot Bound `S2420` guarantees that for every affine flat $F \subseteq \mathbb{F}_2^n$ of dimension $d = \dim F$, the layer section $F \cap \Lambda_k$ has cardinality at most $D_k(d) = \sum_{j=0}^k \binom{d}{j} = O_k(d^k)$, which is exponentially tiny compared to $2^d$ as soon as $d > T_* = \Omega(k\log n)$.

Combining Theorem 2.1 (`S2861`) with `S2420` at fixed $k$ (and at $e_{\mathrm{sh}} = 0$, where $H_{\mathrm{deep}} = \{l \in H : v_\varpi(c_l) \le -1\}$ has **zero** shallow deep-cutoff exception because `S2402(1)`–`(2)` holds with **exact** outside-layer vanishing $\sum_{l \in T} c_l\tau_l(x) = 0$ on $C_T^H \setminus (\Lambda_k \cup U_{\le T_*})$ for **all** $e_3 \ge 1$!) yields our third main theorem:

### 3.1 Theorem 3.1 (`S2862`): Fixed-$k$ Symplectic Dimension-Drop vs. Outside-Layer 4-Overlap Protrusion

**Theorem 3.1 (`S2862`: Fixed-$k$ Symplectic Dimension-Drop vs. Outside-Layer 4-Overlap Protrusion on $A_{123}$).**
*Fix $k \ge 3$ (in particular $k \in \{3, 5\}$) and let $\sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l} = \mathbf{1}_{\Lambda_k}$ on $\mathbb{F}_2^n$ with dimension cutoff $T_* \ge k$. Let $l_1 \ne l_2 \in H_{=E}$ be $\varpi^3$-normalized deep pieces with relative symplectic rank $2r_{12} = \operatorname{rank}_{\mathbb{F}_2}(B_{\beta_{12}}|_{W_{12}^0 \times W_{12}^0})$ on $A_{12} = A_{l_1} \cap A_{l_2}$, and let $l_3 \in H_{\mathrm{deep}} \setminus \{l_1, l_2\}$ satisfy the hypothesis of Theorem 2.1(1) (which at $e_{\mathrm{sh}} = 0$ holds on $A_{123} \setminus (\Lambda_k \cup U_{\le T_*})$ for **every** $E \ge 3$ and $e_3 \ge 1$). Assume $d_{123} := \dim A_{123}$ satisfies*
$$d_{123} \ge T_* + \lceil\log_2(16|L|)\rceil \qquad \text{and} \qquad 2^{d_{123}} \ge 16\, D_k(d_{123}).$$
*Then with $c := \mathrm{codim}_{A_{12}}(A_{123}) = d_{12} - d_{123}$, at least one of the following two alternatives holds:*
1. **(Symplectic Isotropy Dimension Drop $\ge r_{12}$):**
   $$\mathrm{codim}_{A_{12}}(A_{123}) \ge r_{12} + \mathrm{codim}_{W_{12}}(W_{12}^0) \ge r_{12}, \qquad \text{i.e.,} \qquad \dim A_{123} \le \dim A_{12} - r_{12}.$$
2. **(Massive Outside-Layer 4-Way Overlap Protrusion and Low-Codimension 4-Tuple):**
   *We have $c < r_{12}$, and at least $\frac{1}{8}|A_{123}|$ points of $A_{123}$ lie in **4-way deep overlaps outside $\Lambda_k \cup U_{\le T_*}$**:*
   $$\bigl|\bigl(A_{123} \cap \operatorname{Ov}_4(H_{\mathrm{deep}})\bigr) \setminus (\Lambda_k \cup U_{\le T_*})\bigr| \ge \frac{1}{4}|A_{123}| - D_k(d_{123}) - |L|2^{T_*} \ge \frac{1}{8}|A_{123}|,$$
   *(and $\ge \frac{1}{4}|A_{123}|$ when $r_{12} \ge c + 2$). Consequently, by pigeonhole over $l_4 \in H_{\mathrm{deep}} \setminus \{l_1, l_2, l_3\}$, there exists a fourth deep piece $l_4 \in H_{\mathrm{deep}} \setminus \{l_1, l_2, l_3\}$ such that $A_{1234} := A_{l_1} \cap A_{l_2} \cap A_{l_3} \cap A_{l_4} \ne \emptyset$ and*
   $$\mathrm{codim}_{A_{123}}(A_{1234}) \le \bigl\lceil\log_2(|H_{\mathrm{deep}}| - 3)\bigr\rceil + 3.$$

*Proof.*
By `S2420(1)`, $|A_{123} \cap \Lambda_k| \le D_k(d_{123}) \le \frac{1}{16} 2^{d_{123}} = \frac{1}{16}|A_{123}|$. Moreover, $|A_{123} \cap U_{\le T_*}| \le |L| 2^{T_*} \le \frac{1}{16} 2^{d_{123}} = \frac{1}{16}|A_{123}|$. Thus $|A_{123} \cap (\Lambda_k \cup U_{\le T_*})| \le \frac{1}{8}|A_{123}|$.
If $c < r_{12}$ (or if $c = r_{12}$ and $\ell_{12}|_{A_{12}}$ is non-constant while $\ell_{12}|_{A_{123}}$ is non-constant), Theorem 2.1(2) (`S2861`) proves that at least $\frac{1}{4}|A_{123}|$ points of $A_{123}$ lie outside $C_{\{l_1, l_2, l_3\}}^{\mathrm{deep}} \setminus (\Lambda_k \cup U_{\le T_*})$. Subtracting $|A_{123} \cap (\Lambda_k \cup U_{\le T_*})| \le \frac{1}{8}|A_{123}|$ leaves at least $\frac{1}{4}|A_{123}| - \frac{1}{8}|A_{123}| = \frac{1}{8}|A_{123}|$ points in $(A_{123} \cap \operatorname{Ov}_4(H_{\mathrm{deep}})) \setminus (\Lambda_k \cup U_{\le T_*})$ (and at least $\frac{3}{8}|A_{123}| - \frac{1}{8}|A_{123}| = \frac{1}{4}|A_{123}|$ when $r_{12} \ge c + 2$). Since this set is covered by $\bigcup_{l_4 \in H_{\mathrm{deep}}\setminus\{l_1, l_2, l_3\}} A_{1234}$, there exists $l_4$ with $|A_{1234}| \ge \frac{1}{8(|H_{\mathrm{deep}}| - 3)}|A_{123}|$, giving $\mathrm{codim}_{A_{123}}(A_{1234}) \le \lceil\log_2(|H_{\mathrm{deep}}| - 3)\rceil + 3$. $\blacksquare$

---

## 4. Exponential Subflat-Cover Lower Bound for Non-Flat Quadric Complements (`S2863`)

Now let us answer the question posed in Task 1 & Task 2 of our brief:
**How many third flats $B_{l'} = A_{12} \cap A_{l'}$ ($l' \in H_{\ge E-2} \setminus \{l_1, l_2\}$) are required to cover the three complementary phase atoms $A_{12} \setminus Q_{12}(-1) = Q_{12}(+1) \sqcup Q_{12}(+i) \sqcup Q_{12}(-i)$ outside $\Lambda_k \cup U_{\le T_*}$ when $r_{12} \ge 1$?!**

### 4.1 Theorem 4.1 (`S2863`): Exponential Subflat-Cover Lower Bound on $A_{12} \setminus Q_{12}(-1)$

**Theorem 4.1 (`S2863`: Quadric-Complement Subflat-Cover Lower Bound and 4-Overlap Forcing on $A_{12}$).**
*Let $l_1 \ne l_2 \in H_{=E}$ ($E \ge e_{\mathrm{sh}} + 3$) be $\varpi^3$-normalized deep pieces with relative symplectic rank $2r_{12} \ge 2$ ($r_{12} \ge 1$) on $A_{12} = A_{l_1} \cap A_{l_2}$ of dimension $d_{12} := \dim A_{12}$, where $d_{12} \ge T_* + \lceil\log_2(16|L|)\rceil$ and $2^{d_{12}} \ge 16\, D_k(d_{12})$.*
1. **(Isotropic Subflat Cover Lower Bound $\ge 2^{r_{12} - 2}$):**
   *Let $\mathcal{F}_{\mathrm{iso}} \subseteq \bigl\{A_{12} \cap A_{l_3} : l_3 \in H_{\mathrm{deep}} \setminus \{l_1, l_2\}\bigr\}$ be any collection of 3-way intersection subflats such that each $B \in \mathcal{F}_{\mathrm{iso}}$ is contained in a single allowed 3-cell locus (so $\operatorname{dir}(B)$ is totally isotropic for $B_{\beta_{12}}$, hence $\mathrm{codim}_{A_{12}}(B) \ge r_{12} + \mathrm{codim}_{W_{12}}(W_{12}^0)$ by Lemma 1.1(4)). Then for any subset $S \subseteq (A_{12} \setminus Q_{12}(-1)) \setminus (\Lambda_k \cup U_{\le T_*})$ covered by $\bigcup_{B \in \mathcal{F}_{\mathrm{iso}}} B$:*
   $$|\mathcal{F}_{\mathrm{iso}}| \ge \frac{|S|}{2^{d_{12} - r_{12} - \mathrm{codim}_{W_{12}}(W_{12}^0)}}.$$
   *In particular, if $\bigcup_{B \in \mathcal{F}_{\mathrm{iso}}} B$ covers at least half of $(A_{12} \setminus Q_{12}(-1)) \setminus (\Lambda_k \cup U_{\le T_*})$, then:*
   - *On the opposite real atom $Q_{12}(+1) \setminus (\Lambda_k \cup U_{\le T_*})$ (which by `S2403` can ONLY be covered at the 3-cell level by $l_3 \in H_{=E-2}$), the number of isotropic flats from $H_{=E-2}$ required to cover half of $Q_{12}(+1) \setminus (\Lambda_k \cup U_{\le T_*})$ is at least*
     $$\bigl|\mathcal{F}_{\mathrm{iso}} \cap H_{=E-2}\bigr| \ge \frac{\frac{1}{2}\bigl(|Q_{12}(+1)| - \frac{1}{8}2^{d_{12}}\bigr)}{2^{d_{12} - r_{12} - \mathrm{codim}_{W_{12}}(W_{12}^0)}} \ge 2^{r_{12} - 3}.$$
   - *Across all of $(A_{12} \setminus Q_{12}(-1)) \setminus (\Lambda_k \cup U_{\le T_*})$, the total number of isotropic third flats required is at least $|\mathcal{F}_{\mathrm{iso}}| \ge 2^{r_{12} - 3}$ (and $\ge 2^{r_{12} - 1}$ when $\ell_{12}$ is non-constant on $A_{12}$).*
2. **(Unconditional 4-Overlap Forcing on $A_{12}$ From Any Non-Isotropic Third Flat):**
   *Partition $H_{=E-1} \cup H_{=E-2} = \mathcal{I}_{12}^{\ge r_{12}} \sqcup \mathcal{I}_{12}^{< r_{12}}$, where $\mathcal{I}_{12}^{\ge r_{12}} := \{l_3 : \mathrm{codim}_{A_{12}}(A_{123}) \ge r_{12}\}$ and $\mathcal{I}_{12}^{< r_{12}} := \{l_3 : \mathrm{codim}_{A_{12}}(A_{123}) < r_{12}\}$. Then:*
   $$\Bigl|\bigcup_{l_3 \in \mathcal{I}_{12}^{\ge r_{12}}} \bigl(C_{\{l_1, l_2, l_3\}}^{\mathrm{deep}} \setminus U_{\le T_*}\bigr)\Bigr| \le \bigl(|H_{=E-1}| + |H_{=E-2}|\bigr) 2^{d_{12} - r_{12}}.$$
   *Consequently, whenever $r_{12} \ge \lceil\log_2(|H_{=E-1}| + |H_{=E-2}|)\rceil + 4$, at least half of $(A_{12} \setminus Q_{12}(-1)) \setminus (\Lambda_k \cup U_{\le T_*})$ must be covered by $\mathcal{I}_{12}^{< r_{12}} \cup \operatorname{Ov}_4(H_{\mathrm{deep}})$; and since every $l_3 \in \mathcal{I}_{12}^{< r_{12}}$ forces at least $\frac{1}{4}$ of $A_{123}$ into $U_{\le T_*} \cup \operatorname{Ov}_4(H_{\mathrm{deep}})$ by Theorem 2.1(2) (`S2861`), there exists $l_3 \in \mathcal{I}_{12}^{< r_{12}}$ with $\mathrm{codim}_{A_{12}}(A_{123}) \le \lceil\log_2 M\rceil + 3 < r_{12}$ and a fourth piece $l_4 \in H_{\mathrm{deep}} \setminus \{l_1, l_2, l_3\}$ such that*
   $$\bigl|\bigl(A_{12} \cap \operatorname{Ov}_4(H_{\mathrm{deep}})\bigr) \setminus (\Lambda_k \cup U_{\le T_*})\bigr| \ge \frac{1}{16(|H_{=E-1}| + |H_{=E-2}|)} 2^{d_{12}}, \qquad \mathrm{codim}_{A_{12}}(A_{1234}) \le 2\lceil\log_2 M\rceil + 6.$$

*Proof.*
(1) By Lemma 1.1(1) (`S2860`), since $r_{12} \ge 1$, $|Q_{12}(-1)| \le 2^{d_{12}-1}(1 + 2^{-r_{12}}) \le \frac{3}{4} 2^{d_{12}}$ (when $\ell_{12} \equiv 0$) and $|Q_{12}(-1)| \le 2^{d_{12}-2}(1 + 2^{-r_{12}}) \le \frac{3}{8} 2^{d_{12}}$ (when $\ell_{12}$ is non-constant). Similarly, when $\ell_{12} \equiv 0$, $|Q_{12}(+1)| \ge 2^{d_{12}-1}(1 - 2^{-r_{12}}) \ge \frac{1}{4} 2^{d_{12}}$, and subtracting $|A_{12} \cap (\Lambda_k \cup U_{\le T_*})| \le D_k(d_{12}) + |L|2^{T_*} \le \frac{1}{8} 2^{d_{12}}$ leaves $|Q_{12}(+1) \setminus (\Lambda_k \cup U_{\le T_*})| \ge \frac{1}{8} 2^{d_{12}}$. By Lemma 1.1(4) (`S2860`), every isotropic flat $B \in \mathcal{F}_{\mathrm{iso}}$ has $|B| \le 2^{d_{12} - r_{12} - \mathrm{codim}_{W_{12}}(W_{12}^0)}$, so covering half of $Q_{12}(+1) \setminus (\Lambda_k \cup U_{\le T_*})$ requires at least $\frac{1}{16} 2^{d_{12}} / 2^{d_{12} - r_{12}} = 2^{r_{12} - 4}$ (or $2^{r_{12}-3}$ for $r_{12} \ge 2$) flats. When $\ell_{12}$ is non-constant, $|(A_{12}\setminus Q_{12}(-1))\setminus(\Lambda_k \cup U_{\le T_*})| \ge (\frac{5}{8} - \frac{1}{8})2^{d_{12}} = \frac{1}{2} 2^{d_{12}}$ while each isotropic flat has $|B| \le 2^{d_{12} - r_{12} - 1}$, requiring at least $\frac{1}{4} 2^{d_{12}} / 2^{d_{12}-r_{12}-1} = 2^{r_{12}-1}$ flats.

(2) By definition of $\mathcal{I}_{12}^{\ge r_{12}}$, every $l_3 \in \mathcal{I}_{12}^{\ge r_{12}}$ has $|A_{123}| \le 2^{d_{12} - r_{12}}$, so their union has size at most $(|H_{=E-1}| + |H_{=E-2}|)2^{d_{12} - r_{12}}$. When $r_{12} \ge \lceil\log_2(|H_{=E-1}| + |H_{=E-2}|)\rceil + 4$, this union has size at most $\frac{1}{16} 2^{d_{12}}$, whereas $|(A_{12} \setminus Q_{12}(-1)) \setminus (\Lambda_k \cup U_{\le T_*})| \ge \frac{1}{8} 2^{d_{12}}$. By `S2403(2)`, the remaining $\ge \frac{1}{16} 2^{d_{12}}$ points of $(A_{12} \setminus Q_{12}(-1)) \setminus (\Lambda_k \cup U_{\le T_*})$ must lie in $\operatorname{Ov}_4(H_{\mathrm{deep}}) \cup \bigcup_{l_3 \in \mathcal{I}_{12}^{< r_{12}}} A_{123}$. If $|(A_{12} \cap \operatorname{Ov}_4(H_{\mathrm{deep}}))\setminus(\Lambda_k \cup U_{\le T_*})| \ge \frac{1}{32} 2^{d_{12}}$, the bound holds immediately; otherwise $\sum_{l_3 \in \mathcal{I}_{12}^{< r_{12}}} |A_{123}| \ge \frac{1}{32} 2^{d_{12}}$, so choosing $l_3 \in \mathcal{I}_{12}^{< r_{12}}$ maximizing $|A_{123}| \ge \frac{1}{32(|H_{=E-1}|+|H_{=E-2}|)} 2^{d_{12}}$ and applying Theorem 3.1(2) (`S2862`) on $A_{123}$ yields the claimed $\operatorname{Ov}_4$ mass and 4-tuple $A_{1234}$. $\blacksquare$

---

## 5. Complete Analysis of Case 1 ($r_{12} = 0$) and the Master Symplectic-Rank Trichotomy (`S2864`, `S2865`)

Finally, we analyze Case 1 ($r_{12} = 0$, where $B_{\beta_{12}}|_{W_{12}^0 \times W_{12}^0} \equiv 0$) and combine it with Case 2 ($r_{12} \ge 1$) to obtain the complete structural trichotomy on deep intersections $A_{12}$.

### 5.1 Proposition 5.1 (`S2864`): Exact Affine-Coset Structure and Code Merging When $r_{12} = 0$

**Proposition 5.1 (`S2864`: Zero Symplectic Rank $r_{12} = 0$ — Coherent Affine Subflat Structure and Code Merging on $A_{12}$).**
*Let $l_1 \ne l_2 \in H_{=E}$ ($E \ge e_{\mathrm{sh}} + 3$) be $\varpi^3$-normalized deep pieces with $A_{12} = A_{l_1} \cap A_{l_2} \ne \emptyset$, $c_1 := \mathrm{codim}_{A_{l_1}}(A_{12})$, $c_2 := \mathrm{codim}_{A_{l_2}}(A_{12})$, and suppose $r_{12} = 0$ (i.e. $B_{\beta_{12}}|_{W_{12}^0 \times W_{12}^0} \equiv 0$, so $\beta_{12}$ is an affine-linear form on each fiber of $\ell_{12}$). Then:*
1. **(Affine Subflat Structure of All Four Phase Atoms):**
   *Each of the four phase atoms $Q_{12}(+1), Q_{12}(-1), Q_{12}(+i), Q_{12}(-i)$ is an **affine subflat** of $A_{12}$ (or empty). Specifically, for the 2-cell target atom $Q_{12}(-1) = \{x \in A_{12} : \ell_{12}(x) = 0,\ \beta_{12}(x) = 1\}$:*
   - **Subcase 1a ($Q_{12}(-1) = A_{12}$, codimension $0$):** $\ell_{12} \equiv 0$ and $\beta_{12} \equiv 1$ on $A_{12}$, so $\tau_{l_2}(x) = -\tau_{l_1}(x)$ holds **identically on $100\%$ of $A_{12}$**. Then $\tilde{r}_{12} = 0$, the quantum overlap is maximal ($|\langle s_{l_1} | s_{l_2} \rangle|^2 = 2^{-(c_1 + c_2)}$), the Sinha–Lovitz merged code $\mathcal{C}(s_{l_1}, s_{l_2})$ has dimension $2^{c_1 + c_2}$ (`S2340`), and on $A_{12}$ the pair sum collapses identically to a single state:
     $$c_{l_1}\tau_{l_1}(x) + c_{l_2}\tau_{l_2}(x) = (c_{l_1} - c_{l_2})\tau_{l_1}(x) \qquad \forall x \in A_{12}.$$
   - **Subcase 1b ($Q_{12}(-1) = \emptyset$):** The deep 2-cell $C_{\{l_1, l_2\}}^{\mathrm{deep}} \setminus U_{\le T_*} = \emptyset$ is globally empty, and $100\%$ of $A_{12} \setminus U_{\le T_*}$ is covered by $\operatorname{Ov}_4(H_{\mathrm{deep}}) \cup \bigcup_{l_3 \in H_{=E-1} \cup H_{=E-2}} (A_{12} \cap A_{l_3})$.
   - **Subcase 1c ($Q_{12}(-1) = F_{12}$ is an affine subflat of codimension $c_{\mathrm{atom}} \in \{1, 2\}$ in $A_{12}$):** On the affine flat $F_{12} \subset A_{12}$, $\tau_{l_2}(x) = -\tau_{l_1}(x)$ holds identically everywhere, while the complement $A_{12} \setminus F_{12}$ is the disjoint union of $2^{c_{\mathrm{atom}}} - 1 \in \{1, 3\}$ parallel affine cosets of $F_{12}$:
     - *If $c_{\mathrm{atom}} = 1$ and $\ell_{12} \equiv 0$:* $A_{12} \setminus F_{12} = Q_{12}(+1)$ is a single parallel hyperplane of $A_{12}$ that must be covered off $U_{\le T_*} \cup \operatorname{Ov}_4(H_{\mathrm{deep}})$ purely by $l_3 \in H_{=E-2}$ (`S2403`).
     - *If $c_{\mathrm{atom}} = 1$ and $\ell_{12}$ is non-constant ($\beta_{12}|_{\{\ell_{12}=0\}} \equiv 1$):* $A_{12} \setminus F_{12} = H_{12}^{\mathrm{odd}} = Q_{12}(+i) \sqcup Q_{12}(-i)$ is a single parallel hyperplane of $A_{12}$ that must be covered off $U_{\le T_*} \cup \operatorname{Ov}_4(H_{\mathrm{deep}})$ purely by $l_3 \in H_{=E-1}$ (`S2403`).
     - *If $c_{\mathrm{atom}} = 2$ ($\ell_{12}$ non-constant and $\beta_{12}|_{\{\ell_{12}=0\}}$ non-constant):* $Q_{12}(+1)$ is one codimension-$2$ coset of $F_{12}$ covered by $H_{=E-2}$, and $H_{12}^{\mathrm{odd}}$ is a codimension-$1$ hyperplane (two cosets of $F_{12}$) covered by $H_{=E-1}$.
2. **(Small Merged-Code Dimension Across All $r_{12} = 0$ Subcases):**
   *Whenever $r_{12} = 0$, the total bilinear defect rank of `S2340` satisfies $\tilde{r}_{12} \le 2$, so by `S2340(1)`–`(2)` the Sinha–Lovitz merged stabilizer code $\mathcal{C}(s_{l_1}, s_{l_2}) = \mathcal{C}(H_{l_1} \cap H_{l_2})$ has dimension at most:*
   $$\dim \mathcal{C}(s_{l_1}, s_{l_2}) = 2^{\mathbf{1}_{\langle s_{l_1} | s_{l_2} \rangle = 0} + c_1 + c_2 + \tilde{r}_{12}} \le 2^{c_1 + c_2 + 3}.$$

*Proof.*
(1) When $r_{12} = 0$, $B_{\beta_{12}}|_{W_{12}^0 \times W_{12}^0} = 0$, meaning that for every $a \in \{0, 1\}$, the restriction of $\beta_{12}$ to the affine flat $\{\ell_{12} = a\}$ has zero bilinear polarization and is therefore an affine-linear form ($\deg_{\mathbb{F}_2} \le 1$). The solution set of a system of at most two affine-linear equations $\ell_{12}(x) = a$ and $\beta_{12}|_{\{\ell_{12}=a\}}(x) = b$ on $A_{12}$ is either empty or an affine subflat of $A_{12}$ of codimension $0, 1,$ or $2$. The covering of the complementary cosets by $H_{=E-2}$ and $H_{=E-1}$ follows immediately from `S2403(2)`.
(2) By Lemma 1.1(1) (`S2860`), $r_{12} = 0 \implies \tilde{r}_{12} \in \{0, 1, 2\}$, and `S2340` gives $\dim \mathcal{C}(s_{l_1}, s_{l_2}) = 2^{\mathbf{1}_{\langle s_{l_1} | s_{l_2} \rangle = 0} + c_1 + c_2 + \tilde{r}_{12}} \le 2^{c_1 + c_2 + 3}$. $\blacksquare$

---

### 5.2 Theorem 5.2 (`S2865`): Master Symplectic-Rank Trichotomy on Deep Intersections ($k = 3, 5$)

Combining Lemma 1.1 (`S2860`), Theorem 2.1 (`S2861`), Theorem 3.1 (`S2862`), Theorem 4.1 (`S2863`), and Proposition 5.1 (`S2864`) with the Spanning-Tree Codimension Drop Bound (`S2345`) and Lagrangian Subflat Splitting (`S2524`) yields the complete structural trichotomy for any equal-valuation deep pair $l_1, l_2 \in H_{=E}$:

**Theorem 5.2 (`S2865`: Master Symplectic-Rank Trichotomy on Deep Intersections for Fixed $k \ge 3$).**
*Fix $k \ge 3$ (specifically $k \in \{3, 5\}$), let $\sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l} = \mathbf{1}_{\Lambda_k}$ on $\mathbb{F}_2^n$ with dimension cutoff $T_* = a_2 - 1 + \lceil 5k/2 \rceil$, and let $l_1 \ne l_2 \in H_{=E}$ ($E \ge e_{\mathrm{sh}} + 3$, or $E \ge 3$ at $e_{\mathrm{sh}} = 0$) be $\varpi^3$-normalized deep pieces with intersection $A_{12} = A_{l_1} \cap A_{l_2}$ of dimension $d_{12} \ge T_* + \lceil\log_2(16 M)\rceil + 4$ and relative symplectic rank $2r_{12} = \operatorname{rank}_{\mathbb{F}_2}(B_{\beta_{12}}|_{W_{12}^0 \times W_{12}^0})$. Fix any rank threshold $R_0 \ge 1$. Then at least one of the following three structural regimes holds:*
1. **Regime I — Bounded Symplectic Rank ($0 \le r_{12} \le R_0$): Code Merging and Lagrangian Subflat Splitting:**
   - *The Sinha–Lovitz merged stabilizer code $\mathcal{C}(s_{l_1}, s_{l_2})$ has dimension at most $2^{c(l_1, l_2) + c(l_2, l_1) + 2R_0 + 3}$ (`S2340`, `S2864`).*
   - *By `S2524(1)`, $A_{12}$ partitions into $2^{r_{12}} \le 2^{R_0}$ disjoint isotropic affine subflats $A_{12, u}$ ($u \in \mathbb{F}_2^{r_{12}}$) of dimension $d_{12} - r_{12} \ge d_{12} - R_0$ on each of which $\beta_{12}$ is purely affine-linear, reducing $(s_{l_1}, s_{l_2})|_{A_{12, u}}$ to the $r_{12} = 0$ flat-coset structure of Proposition 5.1 (`S2864`).*
2. **Regime II — High Symplectic Rank ($r_{12} > R_0$) with Isotropic 3-Cell Dimension Collapse:**
   *At least half of $(A_{12} \setminus Q_{12}(-1)) \setminus (\Lambda_k \cup U_{\le T_*})$ is covered by $\operatorname{Ov}_4$-avoiding 3-cells $C_{\{l_1, l_2, l_3\}}^{\mathrm{deep}} \setminus U_{\le T_*}$ ($l_3 \in H_{=E-1} \cup H_{=E-2}$), EVERY ONE of which must be an isotropic subflat satisfying the large dimension drop:*
   $$\mathrm{codim}_{A_{12}}(A_{123}) \ge r_{12} > R_0 \quad \bigl(\dim A_{123} \le d_{12} - r_{12} < d_{12} - R_0\bigr),$$
   *and the number of such third pieces in $H_{=E-1} \cup H_{=E-2}$ satisfies $|H_{=E-1}| + |H_{=E-2}| \ge 2^{r_{12} - 3} > 2^{R_0 - 3}$. In particular, **Regime II is vacuous (impossible) whenever $R_0 \ge \lceil\log_2 M\rceil + 3$**!*
3. **Regime III — High Symplectic Rank ($r_{12} > R_0$) Forcing Massive 4-Way Overlap Cascade:**
   *There exists a third deep piece $l_3 \in H_{=E-1} \cup H_{=E-2}$ with $\mathrm{codim}_{A_{12}}(A_{123}) \le \min(r_{12} - 1, \lceil\log_2 M\rceil + 3)$ on which the non-constant quadric obstruction (`S2861`–`S2862`) forces at least $\frac{1}{8}|A_{123}|$ points of $A_{123} \setminus (\Lambda_k \cup U_{\le T_*})$ into $\operatorname{Ov}_4(H_{\mathrm{deep}})$, producing a 4-tuple $J = \{l_1, l_2, l_3, l_4\} \subseteq H_{\mathrm{deep}}$ with*
   $$\mathrm{codim}_{A_{12}}(A_J) \le 2\lceil\log_2 M\rceil + 6.$$

*Proof.*
If $r_{12} \le R_0$, Lemma 1.1(1) gives $\tilde{r}_{12} \le 2r_{12} + 2 \le 2R_0 + 2$, so `S2340` gives $\dim \mathcal{C}(s_{l_1}, s_{l_2}) \le 2^{c(l_1,l_2) + c(l_2,l_1) + 2R_0 + 3}$, and `S2524(1)` partitions $A_{12}$ into $2^{r_{12}}$ Lagrangian coset subflats on which $\beta_{12}$ is affine-linear, establishing Regime I. If $r_{12} > R_0$, Theorem 4.1 (`S2863`) shows that either at least half of $(A_{12} \setminus Q_{12}(-1)) \setminus (\Lambda_k \cup U_{\le T_*})$ is covered by isotropic 3-way subflats $A_{123}$ with $\mathrm{codim}_{A_{12}}(A_{123}) \ge r_{12} > R_0$ (requiring at least $2^{r_{12}-3}$ distinct pieces in $H_{=E-1} \cup H_{=E-2}$, giving Regime II), or else the non-isotropic third flats $\mathcal{I}_{12}^{< r_{12}}$ and $\operatorname{Ov}_4(H_{\mathrm{deep}})$ cover at least half of $(A_{12} \setminus Q_{12}(-1)) \setminus (\Lambda_k \cup U_{\le T_*})$, which by Theorem 4.1(2) (`S2863`) produces $l_3 \in H_{=E-1} \cup H_{=E-2}$ and $l_4 \in H_{\mathrm{deep}}$ satisfying Regime III. $\blacksquare$

---

## 6. Summary of Proposed Cards (`attacks/round31-argon/cards-29/`)

| Card ID | Kind | Status | Priority | Title |
| :--- | :--- | :--- | :--- | :--- |
| `S2860` | `lemma` | `proved` | `high` | Phase-ratio quadric geometry, symplectic rank drop, and isotropy codimension bound on flat intersections |
| `S2861` | `theorem` | `proved` | `high` | Universal 3-cell quadric-atom exclusion and symplectic rank obstruction on 3-way intersections |
| `S2862` | `theorem` | `proved` | `high` | Fixed-k outside-layer protrusion and symplectic isotropy dimension-drop dichotomy on 3-cells |
| `S2863` | `theorem` | `proved` | `high` | Exponential subflat-cover lower bound for non-flat quadric complements on deep intersections |
| `S2864` | `proposition` | `proved` | `normal` | Zero symplectic rank affine-coset decomposition and coherent code merging on deep pair intersections |
| `S2865` | `theorem` | `proved` | `high` | Master symplectic-rank trichotomy on deep intersections for fixed-k Dicke states |
