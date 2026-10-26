# Round 31 Wave 2 (Branch `argon`) — Agent 27: Layer-Hull Compression $A^{(k)} = \mathrm{aff}(A \cap \Lambda_k)$, Universal Free-Cone Vanishing, Distance-4 Hull Quotient Codes, and Sunflower / Pivot-Pinned Outside-Layer Subflats at $k = 2, 3, 5$

**Agent**: 27  
**Branch**: `argon` (Round 31 Wave 2)  
**ID Block**: `S2820`–`S2839` (used: `S2820`–`S2827`)  
**Date**: 2026-10-22  
**Verification Script**: `scripts/r31_27_layer_hull_check.py` (executed via `uv run --with numpy python -u scripts/run_capped.py --gib 4 --floor 6 scripts/r31_27_layer_hull_check.py`; peak RSS 0.04 GiB, exit 0)

---

## 0. Executive Summary

This report combines the **Dicke Layer-Hull Compression theory (`S2540`–`S2544`)** of Agent 13 with the **Component-Collapsed Deep-Pair Elimination Theorem (`S2346`)** of Agent 03, the **Downward-Induction Carry Pruning Theorem (`S2422`)** of Agent 07, and the **3-Part Column-Class / Decoupled Layer Bounds (`S2560`–`S2568`)** of Agent 14 for fixed $k \in \{2, 3, 5\}$.

Passing from an affine flat $A \subseteq \mathbb{F}_2^n$ (or an intersection flat $A_T = \bigcap_{l \in T} A_l$) to its **$k$-layer hull** $A^{(k)} := \mathrm{aff}(A \cap \Lambda_k) \subseteq A$ of dimension $d^{(k)}(A) := \dim A^{(k)} \le \dim A$ preserves $100\%$ of its $\Lambda_k$-section ($A^{(k)} \cap \Lambda_k = A \cap \Lambda_k$) while unlocking six structural collapses that do **not** hold on arbitrary flats $A$:

1. **Low-Even-Weight Basis, Universal Parity-Hyperplane Confinement, and Universal Free-Cone Vanishing (§1, Lemma 1.1, `S2820`)**:
   - Because $A^{(k)}$ is affinely spanned by $d + 1$ weight-$k$ vectors $x_0, x_1, \dots, x_d \in A \cap \Lambda_k$ ($d = d^{(k)}(A)$), its direction subspace $W^{(k)} := \mathrm{dir}(A^{(k)})$ has a basis $v_r := x_r + x_0$ ($1 \le r \le d$) consisting entirely of **even-weight vectors of Hamming weight $|v_r| = 2(k - |\mathrm{supp}(x_r)\cap\mathrm{supp}(x_0)|) \in \{2, 4, \dots, 2k\}$**.
   - Consequently, every direction vector $w \in W^{(k)}$ has even Hamming weight ($|w| \equiv 0 \pmod 2$), and **every point $y \in A^{(k)}$ satisfies $|y| \equiv k \pmod 2$** ($A^{(k)} \subseteq H_{\mathrm{par}}^{(k)} = \{y \in \mathbb{F}_2^n : |y| \equiv k \pmod 2\}$).
   - Because no unit vector $e_i$ has even weight, the **free coordinate cone of $A^{(k)}$ vanishes identically for all $k \ge 1$**:
     $$C_0(A^{(k)}) = \emptyset \quad \text{and} \quad s_0(A^{(k)}) = 0 \qquad \forall k \ge 1,$$
     and **the origin never lies in $A^{(k)}$ when $k$ is odd**:
     $$0 \notin A^{(k)} \qquad \forall \text{ odd } k \in \{1, 3, 5, \dots\}.$$
   - Furthermore, partitioning $[n] = F_0(A^{(k)}) \sqcup F_1(A^{(k)}) \sqcup V_{\mathrm{var}}(A^{(k)})$ into zero-fixed coordinates $F_0(A^{(k)})$, 1-fixed core coordinates $F_1(A^{(k)}) = \bigcap_{x \in A \cap \Lambda_k} \mathrm{supp}(x)$ of size $r_1 = |F_1(A^{(k)})| \in [0, k]$, and variable coordinates $V_{\mathrm{var}}(A^{(k)}) = \bigcup_{w \in W^{(k)}} \mathrm{supp}(w)$ yields
     $$|V_{\mathrm{var}}(A^{(k)})| \le (k - r_1)\big(d^{(k)}(A) + 1\big), \qquad |V_k(A)| = r_1 + |V_{\mathrm{var}}(A^{(k)})| \le (k - r_1) d^{(k)}(A) + k,$$
     and whenever $r_1 \ge 1$, the layer index drops from $k$ to $k - r_1 \le k - 1$: $|A \cap \Lambda_k| \le \min\big(D_{k-r_1}(d^{(k)}(A)),\; \binom{(k-r_1)(d^{(k)}(A)+1)}{k-r_1}\big) \le D_{k-1}(d^{(k)}(A))$.

2. **Two-Part Hull Swap-Code Decomposition, Distance-$\ge 4$ Even Quotient Code, and Free-Cone-Free Hull Layer Bounds (§2, Theorem 2.1, `S2821`)**:
   - Because $C_0(A^{(k)}) = \emptyset$, the 3-part direction decomposition (`S2560`) on $V_{\mathrm{var}}(A^{(k)})$ collapses to a **pure 2-part decomposition**:
     $$\mathrm{dir}(A^{(k)}) = V_{\mathrm{pair}}(A^{(k)}) \oplus L_{\mathrm{code}}(A^{(k)}), \qquad d^{(k)}(A) = d_{\mathrm{pair}}^{(k)}(A) + d_{\mathrm{code}}^{(k)}(A),$$
     where $V_{\mathrm{pair}}(A^{(k)}) = \bigoplus_w \mathrm{Even}(C_w(A^{(k)}))$ is spanned by weight-2 hull swaps $e_i + e_j \in \mathrm{dir}(A^{(k)})$, and any active part of the ambient free cone $C_0(A)$ is compressed into a hull swap class $C_w(A^{(k)})$.
   - Because the block-parity map $\pi_{A^{(k)}}$ preserves weight modulo $2$ and $d_{\min}(\bar{A}_0^{(k)}) \ge 3$ (`S2560`), the hull quotient code $\bar{A}_0^{(k)} = \pi_{A^{(k)}}(\mathrm{dir}(A^{(k)}))$ is an **even-weight linear code of minimum Hamming distance $d_{\min}(\bar{A}_0^{(k)}) \ge 4$**!
   - Applying `S2562` to $A^{(k)}$ **completely eliminates the $\binom{s_0(A)}{k}\mathbf{1}_{0 \in A}$ term** for every flat $A \subseteq \mathbb{F}_2^n$:
     $$|A \cap \Lambda_k| \le \left(1 + \left(\frac{k - 1 - r_1}{2} + \frac{1}{k - r_1}\right) s_{\max}^{(k)}(A)\right) D_{k - 1 - r_1}\!\big(d^{(k)}(A)\big),$$
     and at $k = 3$ ($r_1 = 0$), $\bar{A}^{(3)} \cap \Lambda_3$ is a linear 3-uniform hypergraph in which every coordinate has degree $\le d_{\mathrm{code}}^{(3)}(A) + 1$, giving an exact 2-term $(p,r) \in \{(1,1),(0,3)\}$ bound.

3. **Anchored Sunflower Weight Law and 100%-Outside-Layer Codimension-2 Sunflower Subflats (§3, Theorem 3.1 & Proposition 3.2, `S2822`, `S2823`)**:
   - For any $(m+1)$-sunflower $x_0, x_1, \dots, x_m \in A \cap \Lambda_k$ with core $K$ of size $k - t_*$ and petals of size $t_* \in \{1, \dots, k\}$, the difference vectors $v_j = x_j + x_0 \in \mathrm{dir}(A^{(k)})$ ($1 \le j \le m$) are linearly independent and satisfy the **exact Hamming weight identity**:
     $$\left|x_0 + \sum_{j \in J} v_j\right| = k + 2\left\lfloor \frac{|J|}{2} \right\rfloor t_* \qquad \forall J \subseteq [m].$$
   - Consequently, the $(m-2)$-dimensional affine subflat $F_{\mathrm{sun}}^{\{1,2\}} := (x_0 + v_1 + v_2) + \mathrm{span}_{\mathbb{F}_2}(v_3, \dots, v_m) \subseteq A^{(k)}$ has **$100\%$ of its $2^{m-2}$ points in $\bigcup_{p=1}^{\lfloor m/2 \rfloor} \Lambda_{k + 2p t_*} \subseteq A^{(k)} \setminus \Lambda_k$** ($F_{\mathrm{sun}}^{\{1,2\}} \cap \Lambda_{\le k} = \emptyset$).
   - Likewise, the hull swap subspace $V_{\mathrm{pair}}(A^{(k)})$ always contains $q_{\mathrm{swap}} \ge \lceil (d_{\mathrm{pair}}^{(k)}(A) - k)/2 \rceil$ **pairwise disjoint weight-2 swap vectors** $w_1, \dots, w_{q_{\mathrm{swap}}}$ disjoint from $\mathrm{supp}(x_0)$, yielding a $(q_{\mathrm{swap}} - 1)$-dimensional affine subcube $F_{\mathrm{swap}}^{+}(x_0) \subseteq \Lambda_{k+2} \cup \dots \cup \Lambda_{k + 2q_{\mathrm{swap}}} \subseteq A^{(k)} \setminus \Lambda_k$.

4. **Universal Codimension-$(k+1)$ Pivot-Pinned Outside-Layer Subflats and Hull Pruning Without Exponential Side Conditions (§4–§5, Theorems 4.1, 5.1, 5.2, `S2824`–`S2826`)**:
   - For **every** flat $A$ with $d = d^{(k)}(A) \ge k + 1$ and any RREF pivot set $P \subseteq V_{\mathrm{var}}(A^{(k)})$ ($|P| = d$), pinning any $(k+1)$-subset $I_+ \in \binom{P}{k+1}$ of pivot coordinates to $1$ defines an affine subflat
     $$F_{I_+}(A^{(k)}) := \big\{y \in A^{(k)} : y_i = 1 \ \forall i \in I_+\big\} \subseteq \Lambda_{k+2} \cup \Lambda_{k+4} \cup \dots \subseteq A^{(k)} \setminus \Lambda_k$$
     of **exact dimension $d^{(k)}(A) - (k + 1)$** (codimension $3$ at $k=2$, codimension $4$ at $k=3$, codimension $6$ at $k=5$) that is **$100\%$ disjoint from $\Lambda_k$**!
   - By our **Maximal-Monomial Pivot-Pinning Lemma (`S2824`(2))**, for any non-zero polynomial $Q : A^{(k)} \to \mathbb{F}_2$ of degree $r$ with $d^{(k)}(A) \ge k + 1 + r$, choosing $I_+ \subseteq P \setminus S_*$ disjoint from a maximal-degree monomial $S_*$ of $Q$ preserves $\deg(Q|_{F_{I_+}}) = r$ and yields at least $2^{d^{(k)}(A) - k - 1 - r}$ outside-layer ones inside the single affine flat $F_{I_+}(A^{(k)}) \subseteq A^{(k)} \setminus \Lambda_k$.
   - Applied to Venn cells $C_T^H$ meeting $\Lambda_k \setminus U_{\le T_*}$, this upgrades `S2422` and `S2346` to **hull dimensions $d^{(k)}(A_T)$** and completely eliminates the exponential-vs-polynomial side condition $2^{d - 3|T| - 1} > D_k(d)$ of `S2422(2)`.

---

## 1. Universal Parity-Hyperplane Confinement, Free-Cone Vanishing, and Core-Pinned Active Support (`S2820`)

Let $A \subseteq \mathbb{F}_2^n$ be an affine flat with $A \cap \Lambda_k \ne \emptyset$ ($k \ge 1$), and recall from `S2541` its **$k$-layer hull**
$$A^{(k)} := \mathrm{aff}(A \cap \Lambda_k) \subseteq A, \qquad d^{(k)}(A) := \dim A^{(k)} \le \dim A.$$

### Lemma 1.1 (Low-Even-Weight Basis, Universal Parity Confinement, Free-Cone Vanishing, and Core-Pinned Support Compression; `S2820`)
*Let $A \subseteq \mathbb{F}_2^n$ be an affine flat with $A \cap \Lambda_k \ne \emptyset$ ($k \ge 1$), and let $d = d^{(k)}(A) = \dim A^{(k)}$.*
1. *(Low-Even-Weight Basis of $\mathrm{dir}(A^{(k)})$)* Choose $d + 1$ affinely independent points $x_0, x_1, \dots, x_d \in A \cap \Lambda_k$ spanning $A^{(k)}$. Then $A^{(k)} = x_0 + W^{(k)}$, where the direction subspace $W^{(k)} := \mathrm{dir}(A^{(k)})$ has basis $v_1, \dots, v_d$ given by $v_r := x_r + x_0$, and every basis vector $v_r$ has even Hamming weight in $\{2, 4, \dots, 2k\}$:
   $$|v_r| = |x_r + x_0| = 2\big(k - |\mathrm{supp}(x_r) \cap \mathrm{supp}(x_0)|\big) \in \{2, 4, \dots, 2k\} \qquad \forall r \in \{1, \dots, d\}.$$
2. *(Universal Parity-Hyperplane Confinement, Free-Cone Vanishing, and Odd-$k$ Origin Avoidance)* Every direction vector $w \in W^{(k)}$ has even Hamming weight ($|w| \equiv 0 \pmod 2$), and every point $y \in A^{(k)}$ satisfies
   $$|y| \equiv k \pmod 2 \qquad \big(A^{(k)} \subseteq H_{\mathrm{par}}^{(k)} := \{y \in \mathbb{F}_2^n : |y| \equiv k \pmod 2\}\big).$$
   Consequently:
   - the free coordinate class $C_0(A^{(k)}) = \{i \in [n] : e_i \in W^{(k)}\}$ (`S2560`) is **empty for every flat $A$ and every $k \ge 1$**:
     $$C_0(A^{(k)}) = \emptyset \quad \text{and} \quad s_0(A^{(k)}) = 0;$$
   - whenever $k$ is odd ($k \in \{1, 3, 5, \dots\}$), **the origin never lies in $A^{(k)}$**:
     $$0 \notin A^{(k)}.$$
3. *(Core-Pinned Active-Coordinate Compression and Layer-Index Drop)* Partition $[n] = F_0(A^{(k)}) \sqcup F_1(A^{(k)}) \sqcup V_{\mathrm{var}}(A^{(k)})$ into:
   - the **zero-fixed coordinates** $F_0(A^{(k)}) := \{i \in [n] : \forall y \in A^{(k)},\ y_i = 0\} = [n] \setminus V_k(A)$;
   - the **one-fixed (core) coordinates** $F_1(A^{(k)}) := \{i \in [n] : \forall y \in A^{(k)},\ y_i = 1\} = \bigcap_{x \in A \cap \Lambda_k} \mathrm{supp}(x)$ of size $r_1 := |F_1(A^{(k)})| \in \{0, 1, \dots, k\}$;
   - the **variable (non-constant) coordinates** $V_{\mathrm{var}}(A^{(k)}) := \{i \in [n] : \exists w \in W^{(k)},\ w_i = 1\} = V_k(A) \setminus F_1(A^{(k)})$.
   Then
   $$|V_{\mathrm{var}}(A^{(k)})| \le (k - r_1)\big(d^{(k)}(A) + 1\big), \qquad |V_k(A)| = r_1 + |V_{\mathrm{var}}(A^{(k)})| \le (k - r_1) d^{(k)}(A) + k,$$
   and projecting onto $V_{\mathrm{var}}(A^{(k)})$ gives an affine isomorphism of $A^{(k)}$ onto a $d^{(k)}(A)$-dimensional $(k - r_1)$-layer hull flat $\widetilde{A} \subseteq \mathbb{F}_2^{V_{\mathrm{var}}(A^{(k)})}$ satisfying $A \cap \Lambda_k \cong \widetilde{A} \cap \Lambda_{k - r_1}(V_{\mathrm{var}}(A^{(k)}))$ and
   $$|A \cap \Lambda_k| \le \min\!\left(D_{k - r_1}\big(d^{(k)}(A)\big),\; \binom{|V_{\mathrm{var}}(A^{(k)})|}{k - r_1}\right) \le \min\!\left(D_{k - r_1}\big(d^{(k)}(A)\big),\; \binom{(k - r_1)(d^{(k)}(A) + 1)}{k - r_1}\right).$$
   In particular, whenever $r_1 = |F_1(A^{(k)})| \ge 1$, $|A \cap \Lambda_k| \le D_{k-1}(d^{(k)}(A))$.

*Proof.*
(1) Since $A^{(k)} = \mathrm{aff}(A \cap \Lambda_k)$ has dimension $d$, there exist $d + 1$ affinely independent points $x_0, x_1, \dots, x_d \in A \cap \Lambda_k$ whose affine span is $A^{(k)}$. Then $v_r = x_r + x_0$ ($1 \le r \le d$) is a basis of $W^{(k)} = \mathrm{dir}(A^{(k)})$. Since $x_r \ne x_0$ and $|x_r| = |x_0| = k$, $|\mathrm{supp}(x_r) \cap \mathrm{supp}(x_0)| \in \{0, 1, \dots, k-1\}$, so $|v_r| = |x_r| + |x_0| - 2|\mathrm{supp}(x_r)\cap\mathrm{supp}(x_0)| = 2(k - |\mathrm{supp}(x_r)\cap\mathrm{supp}(x_0)|) \in \{2, 4, \dots, 2k\}$.

(2) The parity functional $\chi_{\mathrm{par}}(z) := \sum_{i=1}^n z_i \pmod 2$ is $\mathbb{F}_2$-linear and vanishes on every basis vector $v_r$ (since $|v_r|$ is even), hence vanishes on all of $W^{(k)}$. Thus for every $y = x_0 + w \in A^{(k)}$ ($w \in W^{(k)}$), $|y| \equiv \chi_{\mathrm{par}}(x_0) + \chi_{\mathrm{par}}(w) = k + 0 \equiv k \pmod 2$. Since every unit vector $e_i$ has $\chi_{\mathrm{par}}(e_i) = 1 \ne 0$, no $e_i$ lies in $W^{(k)}$, proving $C_0(A^{(k)}) = \emptyset$ and $s_0(A^{(k)}) = 0$. When $k$ is odd, $\chi_{\mathrm{par}}(y) = 1 \ne 0 = \chi_{\mathrm{par}}(0)$ for all $y \in A^{(k)}$, so $0 \notin A^{(k)}$.

(3) Every $y \in A^{(k)}$ is an odd-weight affine combination $y = \sum_{r=0}^d \alpha_r x_r$ ($\sum_{r=0}^d \alpha_r = 1$ in $\mathbb{F}_2$) of $x_0, \dots, x_d \in A \cap \Lambda_k$. Thus a coordinate $i \in [n]$ is identically $0$ on $A^{(k)}$ iff $i \notin \bigcup_{r=0}^d \mathrm{supp}(x_r)$, and identically $1$ on $A^{(k)}$ iff $i \in \bigcap_{r=0}^d \mathrm{supp}(x_r) = \bigcap_{x \in A \cap \Lambda_k} \mathrm{supp}(x) = F_1(A^{(k)})$. Since each $x_r$ ($0 \le r \le d$) contains $F_1(A^{(k)})$ of size $r_1$ and has weight $k$, $|\mathrm{supp}(x_r) \setminus F_1(A^{(k)})| = k - r_1$. Moreover, for $r \ge 1$, $\mathrm{supp}(v_r) = \mathrm{supp}(x_r) \triangle \mathrm{supp}(x_0) \subseteq (\mathrm{supp}(x_r)\setminus F_1(A^{(k)})) \cup (\mathrm{supp}(x_0)\setminus F_1(A^{(k)}))$, so $V_{\mathrm{var}}(A^{(k)}) = \bigcup_{r=1}^d \mathrm{supp}(v_r) \subseteq \bigcup_{r=0}^d (\mathrm{supp}(x_r) \setminus F_1(A^{(k)}))$ has size at most $(k - r_1)(d + 1)$. Every $x \in A \cap \Lambda_k$ has $x|_{F_0(A^{(k)})} = 0$ and $x|_{F_1(A^{(k)})} = \mathbf{1}_{F_1(A^{(k)})}$, so $x|_{V_{\mathrm{var}}(A^{(k)})}$ has weight $k - r_1$ and lies in $\widetilde{A} \cap \Lambda_{k - r_1}(V_{\mathrm{var}}(A^{(k)}))$ where $\dim \widetilde{A} = d^{(k)}(A)$. Applying `S2420` (or `S0047`) gives $|\widetilde{A} \cap \Lambda_{k - r_1}| \le \min\big(D_{k - r_1}(d^{(k)}(A)), \binom{|V_{\mathrm{var}}(A^{(k)})|}{k - r_1}\big)$. $\blacksquare$

---

## 2. Two-Part Hull Swap-Code Decomposition, Distance-$\ge 4$ Even Quotient Code, and Free-Cone-Free Hull Layer Bounds (`S2821`)

We now apply Agent 14's canonical 3-part flat decomposition (`S2560`) and column-multiplicity / decoupled split bounds (`S2561`, `S2562`) to the $k$-layer hull $A^{(k)}$ (restricted to its variable coordinates $V_{\mathrm{var}}(A^{(k)})$).

### Theorem 2.1 (Two-Part Swap-Code Decomposition of $A^{(k)}$, Distance-$\ge 4$ Even Quotient Code, and Free-Cone-Free Hull Layer Bounds; `S2821`)
*Let $A \subseteq \mathbb{F}_2^n$ be an affine flat with $A \cap \Lambda_k \ne \emptyset$ ($k \ge 2$), let $A^{(k)} = \mathrm{aff}(A \cap \Lambda_k)$ have dimension $d = d^{(k)}(A)$ and core size $r_1 = |F_1(A^{(k)})| \in [0, k]$, and partition $V_{\mathrm{var}}(A^{(k)}) = \bigsqcup_{w \in \mathcal{V}_{\mathrm{nz}}(A^{(k)})} C_w(A^{(k)})$ into the **hull swap classes** under $i \sim_{A^{(k)}} j \iff e_i + e_j \in \mathrm{dir}(A^{(k)})$, with sizes $s_w^{(k)}(A) := |C_w(A^{(k)})| \ge 1$, maximum hull swap multiplicity $s_{\max}^{(k)}(A) := \max_w s_w^{(k)}(A)$, and class count $q_{\mathrm{nz}}^{(k)}(A) := |\mathcal{V}_{\mathrm{nz}}(A^{(k)})| \le |V_{\mathrm{var}}(A^{(k)})| \le (k - r_1)(d + 1)$.*
1. *(Pure Two-Part Hull Direction Split and Hull Swap Refinement)* Because $C_0(A^{(k)}) = \emptyset$ by Lemma 1.1(2), the 3-part decomposition (`S2560`) on $V_{\mathrm{var}}(A^{(k)})$ collapses to a pure 2-part direct sum:
   $$\mathrm{dir}(A^{(k)}) = V_{\mathrm{pair}}(A^{(k)}) \oplus L_{\mathrm{code}}(A^{(k)}), \qquad d^{(k)}(A) = d_{\mathrm{pair}}^{(k)}(A) + d_{\mathrm{code}}^{(k)}(A),$$
   where $V_{\mathrm{pair}}(A^{(k)}) := \bigoplus_{w \in \mathcal{V}_{\mathrm{nz}}(A^{(k)})} \mathrm{Even}\big(C_w(A^{(k)})\big)$ has dimension $d_{\mathrm{pair}}^{(k)}(A) := \sum_w (s_w^{(k)}(A) - 1) = |V_{\mathrm{var}}(A^{(k)})| - q_{\mathrm{nz}}^{(k)}(A)$. Moreover, every hull swap class $C_w(A^{(k)})$ is contained either in the ambient free cone $C_0(A)$ or in a single non-zero column class $C_v(A)$ of $A$, so
   $$s_{\max}^{(k)}(A) \le \min\!\Big(\max\big(s_0(A),\; s_{\max}(A)\big),\;\; (k - r_1)\big(d^{(k)}(A) + 1\big)\Big).$$
2. *(Distance-$\ge 4$ Even Hull Quotient Code)* Let $\pi_{A^{(k)}} : \mathbb{F}_2^{V_{\mathrm{var}}(A^{(k)})} \to \mathbb{F}_2^{q_{\mathrm{nz}}^{(k)}(A)}$ be the block-parity map $\pi_{A^{(k)}}(z)_w = \sum_{i \in C_w(A^{(k)})} z_i \pmod 2$. Then the hull quotient code $\bar{A}_0^{(k)} := \pi_{A^{(k)}}(\mathrm{dir}(A^{(k)}))$ of dimension $d_{\mathrm{code}}^{(k)}(A)$ is an **even-weight linear code of minimum Hamming distance $d_{\min}(\bar{A}_0^{(k)}) \ge 4$**, and every word $u$ in the reduced coset $\bar{A}^{(k)} := \pi_{A^{(k)}}(A^{(k)}|_{V_{\mathrm{var}}(A^{(k)})})$ satisfies $|u| \equiv k - r_1 \pmod 2$. Consequently:
   - $N_1(\bar{A}^{(k)}) := |\bar{A}^{(k)} \cap \Lambda_1| \le 1$;
   - $\bar{A}^{(k)} \cap \Lambda_2$ is a matching of pairwise disjoint pairs of size
     $$N_2(\bar{A}^{(k)}) \le \min\!\left(d_{\mathrm{code}}^{(k)}(A) + 1,\; \left\lfloor \frac{q_{\mathrm{nz}}^{(k)}(A)}{2} \right\rfloor\right);$$
   - $\bar{A}^{(k)} \cap \Lambda_3$ is a linear 3-uniform hypergraph in which every coordinate $w \in [q_{\mathrm{nz}}^{(k)}(A)]$ has degree $\deg_{\bar{A}^{(k)} \cap \Lambda_3}(w) \le d_{\mathrm{code}}^{(k)}(A) + 1$, so
     $$N_3(\bar{A}^{(k)}) \le \min\!\left(\frac{q_{\mathrm{nz}}^{(k)}(A)}{3}\big(d_{\mathrm{code}}^{(k)}(A) + 1\big),\; \big(d_{\mathrm{code}}^{(k)}(A) + 1\big)^2,\; D_2\big(d_{\mathrm{code}}^{(k)}(A)\big) + \frac{1}{3}\binom{d_{\mathrm{code}}^{(k)}(A)}{2}\right).$$
3. *(Free-Cone-Free Hull Layer Bound and Exact $k = 3$ Formula)* For every affine flat $A \subseteq \mathbb{F}_2^n$ and every $k \ge 2$, the $\binom{s_0}{k}$ term of `S2562` vanishes on $A^{(k)}$:
   $$\boxed{|A \cap \Lambda_k| \le \left(1 + \left(\frac{k - 1 - r_1}{2} + \frac{1}{k - r_1}\right) s_{\max}^{(k)}(A)\right) D_{k - 1 - r_1}\!\big(d^{(k)}(A)\big) \le \left(1 + \left(\frac{k - 1}{2} + \frac{1}{k}\right) s_{\max}^{(k)}(A)\right) D_{k-1}\!\big(d^{(k)}(A)\big)}.$$
   At $k = 3$ with $r_1 = 0$ (where $0 \notin A^{(3)}$ and $s_0(A^{(3)}) = 0$), only $(p, r) \in \{(1, 1), (0, 3)\}$ occur in `S2561`, yielding the exact decomposition:
   $$\begin{aligned}
   |A \cap \Lambda_3| &= \binom{s_b^{(3)}(A)}{3} + s_b^{(3)}(A) \sum_{w \ne b} \binom{s_w^{(3)}(A)}{2} + \sum_{u \in \bar{A}^{(3)} \cap \Lambda_3} \prod_{w \in \mathrm{supp}(u)} s_w^{(3)}(A) \\
   &\le s_{\max}^{(3)}(A)\, P^{(3)}(A) + \big(s_{\max}^{(3)}(A)\big)^3 N_3(\bar{A}^{(3)}),
   \end{aligned}$$
   where $P^{(3)}(A) = \sum_w \binom{s_w^{(3)}(A)}{2} \le \min\big(\binom{d_{\mathrm{pair}}^{(3)}(A)+1}{2},\; \frac{1}{2} s_{\max}^{(3)}(A) d_{\mathrm{pair}}^{(3)}(A)\big)$.

*Proof.*
(1) Viewing $A^{(k)}|_{V_{\mathrm{var}}(A^{(k)})}$ as a $d^{(k)}(A)$-dimensional flat in $\mathbb{F}_2^{V_{\mathrm{var}}(A^{(k)})}$, Lemma 1.1(2) shows that $C_0(A^{(k)}) = \emptyset$, and no coordinate of $V_{\mathrm{var}}(A^{(k)})$ is constant on $A^{(k)}$. Applying `S2560`(1) to $A^{(k)}|_{V_{\mathrm{var}}(A^{(k)})}$ gives $\mathrm{dir}(A^{(k)}) = V_{\mathrm{pair}}(A^{(k)}) \oplus L_{\mathrm{code}}(A^{(k)})$ with $d^{(k)}(A) = d_{\mathrm{pair}}^{(k)}(A) + d_{\mathrm{code}}^{(k)}(A)$. Since $\mathrm{dir}(A^{(k)}) \subseteq \mathrm{dir}(A)$, $e_i + e_j \in \mathrm{dir}(A^{(k)}) \implies e_i + e_j \in \mathrm{dir}(A)$, so every hull swap class $C_w(A^{(k)})$ is contained in a single column class of $A$ (either $C_0(A)$ or some $C_v(A)$ with $v \ne 0$).

(2) By `S2560`(1), $\bar{A}_0^{(k)}$ has minimum distance $d_{\min}(\bar{A}_0^{(k)}) \ge 3$. For any $z \in \mathbb{F}_2^{V_{\mathrm{var}}(A^{(k)})}$, $|\pi_{A^{(k)}}(z)| = \sum_w (\sum_{i \in C_w(A^{(k)})} z_i \bmod 2) \equiv \sum_w \sum_{i \in C_w(A^{(k)})} z_i = |z| \pmod 2$. Since every $z \in \mathrm{dir}(A^{(k)})$ has $|z| \equiv 0 \pmod 2$ by Lemma 1.1(2), every codeword $u = \pi_{A^{(k)}}(z) \in \bar{A}_0^{(k)}$ has even Hamming weight $|u| \equiv 0 \pmod 2$. An even-weight code of minimum distance $\ge 3$ has minimum distance $\ge 4$. Similarly, every $x \in A^{(k)}$ has $|x|_{V_{\mathrm{var}}(A^{(k)})}| = |x| - r_1 \equiv k - r_1 \pmod 2$, so every $u \in \bar{A}^{(k)}$ has $|u| \equiv k - r_1 \pmod 2$.
Since any two distinct words $u, u' \in \bar{A}^{(k)} \cap \Lambda_r$ satisfy $|u + u'| \ge 4$, we have $|\mathrm{supp}(u) \cap \mathrm{supp}(u')| = r - \frac{1}{2}|u + u'| \le r - 2$:
- For $r = 1$, $|\mathrm{supp}(u)\cap\mathrm{supp}(u')| \le -1$ is impossible, so $N_1(\bar{A}^{(k)}) \le 1$.
- For $r = 2$, $|\mathrm{supp}(u)\cap\mathrm{supp}(u')| \le 0$, so the pairs in $\bar{A}^{(k)} \cap \Lambda_2$ are pairwise disjoint; since $N_2(\bar{A}^{(k)})$ disjoint weight-2 vectors are affinely independent in $\bar{A}^{(k)}$, $N_2(\bar{A}^{(k)}) \le \min(d_{\mathrm{code}}^{(k)}(A) + 1, \lfloor q_{\mathrm{nz}}^{(k)}(A)/2 \rfloor)$.
- For $r = 3$, $|\mathrm{supp}(u)\cap\mathrm{supp}(u')| \le 1$, so $\bar{A}^{(k)} \cap \Lambda_3$ is a linear 3-uniform hypergraph. If $u_0, u_1, \dots, u_m \in \bar{A}^{(k)} \cap \Lambda_3$ are all triples containing a fixed coordinate $w \in [q_{\mathrm{nz}}^{(k)}(A)]$, the sets $\mathrm{supp}(u_a) \setminus \{w\}$ ($0 \le a \le m$) are $m + 1$ pairwise disjoint pairs in $[q_{\mathrm{nz}}^{(k)}(A)] \setminus \{w\}$. Thus the $m$ differences $u_a + u_0 \in \bar{A}_0^{(k)}$ ($1 \le a \le m$) have disjoint 2-element private supports $\mathrm{supp}(u_a)\setminus\{w\}$ and are linearly independent in $\bar{A}_0^{(k)}$, giving $m \le \dim \bar{A}_0^{(k)} = d_{\mathrm{code}}^{(k)}(A)$ and $\deg(w) = m + 1 \le d_{\mathrm{code}}^{(k)}(A) + 1$. Summing $\deg(w)$ over $w$ (and over the $\le 3(d_{\mathrm{code}}^{(k)}(A)+1)$ active coordinates of $\bar{A}^{(k)} \cap \Lambda_3$) gives $3 N_3(\bar{A}^{(k)}) \le \min(q_{\mathrm{nz}}^{(k)}(A)(d_{\mathrm{code}}^{(k)}(A)+1),\; 3(d_{\mathrm{code}}^{(k)}(A)+1)^2)$, while `S0740` gives $N_3(\bar{A}^{(k)}) \le D_2(d_{\mathrm{code}}^{(k)}(A)) + \frac{1}{3}\binom{d_{\mathrm{code}}^{(k)}(A)}{2}$.

(3) Applying `S2562`(1) to $\widetilde{A} = A^{(k)}|_{V_{\mathrm{var}}(A^{(k)})}$ on layer $k - r_1$ with $s_0(\widetilde{A}) = 0$ immediately kills the $\binom{s_0}{k-r_1}$ term and yields the displayed general bound. At $k = 3$ with $r_1 = 0$, every $u \in \bar{A}^{(3)}$ has $|u| \equiv 3 \equiv 1 \pmod 2$, so in `S2561` we have $j = 0$ and $2p + r = 3$ with $r \in \{1, 3\}$, giving the exact 2-term identity. $\blacksquare$

---

## 3. Anchored Sunflower Weight Law and Disjoint Hull-Swap Subcubes (`S2822`, `S2823`)

Next we exploit the low-weight basis $v_r = x_r + x_0$ ($|v_r| \le 2k$) of $\mathrm{dir}(A^{(k)})$ to construct explicit high-dimensional subflats of $A^{(k)}$ that lie **100% outside $\Lambda_k$**.

### Theorem 3.1 (Exact Hamming Weight Law on Anchored Sunflowers and 100%-Outside-Layer Sunflower Subflats; `S2822`)
*Let $A \subseteq \mathbb{F}_2^n$ be an affine flat with $A \cap \Lambda_k \ne \emptyset$ ($k \ge 1$). Suppose $x_0, x_1, \dots, x_m \in A \cap \Lambda_k$ ($m \ge 2$) form an $(m+1)$-sunflower with core $K \subsetneq \mathrm{supp}(x_0)$ of size $k - t_*$ ($1 \le t_* \le k$) and pairwise disjoint petals $P_r := \mathrm{supp}(x_r) \setminus K$ ($0 \le r \le m$) of size $t_*$. Equivalently, let $v_j := x_j + x_0 \in \mathrm{dir}(A^{(k)})$ ($1 \le j \le m$) share the common inner support $I(v_j) := \mathrm{supp}(v_j) \cap \mathrm{supp}(x_0) = P_0$ of size $t_*$ and have pairwise disjoint outer petals $O(v_j) := \mathrm{supp}(v_j) \setminus \mathrm{supp}(x_0) = P_j$ of size $t_*$. Then:*
1. *(Linear Independence and Exact Sunflower Weight Formula)* The vectors $v_1, \dots, v_m \in \mathrm{dir}(A^{(k)})$ are linearly independent over $\mathbb{F}_2$, spanning the $m$-dimensional affine subflat $F_{\mathrm{sun}} := x_0 + \mathrm{span}_{\mathbb{F}_2}(v_1, \dots, v_m) \subseteq A^{(k)} \subseteq A$, and for **every** subset $J \subseteq [m]$, the point $y_J := x_0 + \sum_{j \in J} v_j \in F_{\mathrm{sun}}$ has exact Hamming weight
   $$\boxed{|y_J| = \left|x_0 + \sum_{j \in J} v_j\right| = k + 2\left\lfloor \frac{|J|}{2} \right\rfloor t_*}.$$
2. *(Exact Layer Stratification of $F_{\mathrm{sun}}$ and 100%-Outside-Layer Codimension-2 Subflat)*
   - Inside $F_{\mathrm{sun}}$, only the $m + 1$ subsets $J$ with $|J| \le 1$ ($x_0$ and $x_1, \dots, x_m$) lie in $\Lambda_k$; for every $1 \le p \le \lfloor m/2 \rfloor$, there are $\binom{m}{2p} + \binom{m}{2p+1} = \binom{m+1}{2p+1}$ points of $F_{\mathrm{sun}}$ in $\Lambda_{k + 2p t_*}$, for a total of $2^m - m - 1$ points in $F_{\mathrm{sun}} \setminus \Lambda_k$.
   - The $(m - 1)$-dimensional even-combination subflat $F_{\mathrm{sun}}^{\mathrm{even}} := \{y_J : J \subseteq [m],\ |J| \text{ even}\} \subseteq F_{\mathrm{sun}}$ intersects $\Lambda_k$ in the unique point $\{x_0\}$, with $2^{m-1} - 1$ points in $A^{(k)} \setminus \Lambda_k$.
   - The $(m - 2)$-dimensional affine subflat
     $$\boxed{F_{\mathrm{sun}}^{\{1,2\}} := (x_0 + v_1 + v_2) + \mathrm{span}_{\mathbb{F}_2}(v_3, \dots, v_m) = \big\{y_J : \{1, 2\} \subseteq J \subseteq [m]\big\} \subseteq F_{\mathrm{sun}} \subseteq A^{(k)}}$$
     has dimension $m - 2$ and lies **$100\%$ outside $\Lambda_{\le k}$**:
     $$F_{\mathrm{sun}}^{\{1,2\}} \cap \Lambda_{\le k} = \emptyset, \qquad F_{\mathrm{sun}}^{\{1,2\}} \subseteq \bigcup_{p=1}^{\lfloor m/2 \rfloor} \Lambda_{k + 2p t_*} \subseteq A^{(k)} \setminus \Lambda_k.$$

*Proof.*
(1) Since the outer petals $P_1, \dots, P_m \subseteq [n] \setminus \mathrm{supp}(x_0)$ are non-empty ($|P_j| = t_* \ge 1$) and pairwise disjoint, no non-trivial linear combination of $v_1, \dots, v_m$ can vanish on $\bigsqcup_{j=1}^m P_j$, so $v_1, \dots, v_m$ are linearly independent over $\mathbb{F}_2$.
For any $J \subseteq [m]$ of cardinality $q = |J|$, decompose $[n]$ into the four disjoint sets $K$, $P_0$, $\bigsqcup_{j \in J} P_j$, and $[n] \setminus (K \cup P_0 \cup \bigsqcup_{j \in J} P_j)$:
- On $K$: $x_0|_K = \mathbf{1}_K$ and $v_j|_K = 0$ for all $j \in J$, so $y_J|_K = \mathbf{1}_K$ has weight $|K| = k - t_*$.
- On $P_0$: $x_0|_{P_0} = \mathbf{1}_{P_0}$ and $v_j|_{P_0} = \mathbf{1}_{P_0}$ for all $j \in J$, so $y_J|_{P_0} = (1 + q \bmod 2)\mathbf{1}_{P_0}$ has weight $t_*$ if $q$ is even and $0$ if $q$ is odd.
- On $\bigsqcup_{j \in J} P_j$: $x_0$ is $0$ and the sets $P_j$ ($j \in J$) are pairwise disjoint of size $t_*$, so $y_J$ has weight $q \cdot t_*$.
- Outside $K \cup P_0 \cup \bigsqcup_{j \in J} P_j$: $y_J$ is identically $0$.
Summing these weights gives $|y_J| = (k - t_*) + t_* + q t_* = k + q t_*$ when $q$ is even, and $|y_J| = (k - t_*) + 0 + q t_* = k + (q - 1) t_*$ when $q$ is odd. In both cases, $2\lfloor q/2 \rfloor$ equals $q$ for even $q$ and $q - 1$ for odd $q$, proving $|y_J| = k + 2\lfloor |J|/2 \rfloor t_*$.

(2) Since $t_* \ge 1$, $|y_J| = k \iff \lfloor |J|/2 \rfloor = 0 \iff |J| \in \{0, 1\}$. For every $J = \{1, 2\} \sqcup J'$ with $J' \subseteq \{3, \dots, m\}$, we have $|J| = 2 + |J'| \ge 2$, so $\lfloor |J|/2 \rfloor = 1 + \lfloor |J'|/2 \rfloor \ge 1$ and $|y_J| \ge k + 2t_* \ge k + 2 > k$. $\blacksquare$

### Proposition 3.2 (Disjoint Hull-Swap Packing and 100%-Outside-Layer Swap Subcubes; `S2823`)
*Let $A \subseteq \mathbb{F}_2^n$ be an affine flat with $x_0 \in A \cap \Lambda_k$ ($k \ge 1$), let $A^{(k)} = \mathrm{aff}(A \cap \Lambda_k)$ have hull swap classes $\{C_w(A^{(k)})\}_{w \in \mathcal{V}_{\mathrm{nz}}(A^{(k)})}$ of sizes $s_w = |C_w(A^{(k)})|$ on $V_{\mathrm{var}}(A^{(k)})$, core size $r_1 = |F_1(A^{(k)})|$, and hull even-swap dimension $d_{\mathrm{pair}}^{(k)}(A) = \sum_w (s_w - 1)$.*
1. *(Disjoint Weight-2 Hull-Swap Packing)* Partitioning each $C_w(A^{(k)}) \setminus \mathrm{supp}(x_0)$ into $\lfloor |C_w(A^{(k)}) \setminus \mathrm{supp}(x_0)| / 2 \rfloor$ disjoint pairs produces
   $$q_{\mathrm{swap}}(A, x_0) := \sum_{w : s_w \ge 2} \left\lfloor \frac{|C_w(A^{(k)}) \setminus \mathrm{supp}(x_0)|}{2} \right\rfloor \ge \left\lceil \frac{d_{\mathrm{pair}}^{(k)}(A) - (k - r_1)}{2} \right\rceil \ge \left\lceil \frac{d_{\mathrm{pair}}^{(k)}(A) - k}{2} \right\rceil$$
   pairwise disjoint weight-2 swap vectors $w_1, \dots, w_{q_{\mathrm{swap}}} \in V_{\mathrm{pair}}(A^{(k)}) \subseteq \mathrm{dir}(A^{(k)})$ whose supports are completely disjoint from $\mathrm{supp}(x_0)$.
2. *(Exact Weight Stratification and 100%-Outside-Layer Swap Subcube)* On the $q_{\mathrm{swap}}$-dimensional affine subcube $Q_{\mathrm{swap}}(x_0) := x_0 + \mathrm{span}_{\mathbb{F}_2}(w_1, \dots, w_{q_{\mathrm{swap}}}) \subseteq A^{(k)} \subseteq A$, every point $y_J = x_0 + \sum_{r \in J} w_r$ ($J \subseteq [q_{\mathrm{swap}}]$) has exact Hamming weight
   $$|y_J| = k + 2|J|,$$
   so $Q_{\mathrm{swap}}(x_0) \cap \Lambda_k = \{x_0\}$, and whenever $q_{\mathrm{swap}} \ge 1$, the $(q_{\mathrm{swap}} - 1)$-dimensional affine subcube
   $$F_{\mathrm{swap}}^{+}(x_0) := (x_0 + w_1) + \mathrm{span}_{\mathbb{F}_2}(w_2, \dots, w_{q_{\mathrm{swap}}}) \subseteq A^{(k)} \setminus \Lambda_k$$
   lies $100\%$ inside $\Lambda_{k+2} \cup \Lambda_{k+4} \cup \dots \cup \Lambda_{k + 2q_{\mathrm{swap}}} \subseteq A^{(k)} \setminus \Lambda_k$.

*Proof.*
(1) For each hull swap class $C_w(A^{(k)})$ with $s_w \ge 2$, let $r_w := |C_w(A^{(k)}) \cap \mathrm{supp}(x_0)|$. Since $C_w(A^{(k)}) \subseteq V_{\mathrm{var}}(A^{(k)}) = V_k(A) \setminus F_1(A^{(k)})$, we have $\sum_w r_w = |\mathrm{supp}(x_0) \cap V_{\mathrm{var}}(A^{(k)})| = k - r_1$. For every integer $m = s_w - r_w \ge 0$, $\lfloor m/2 \rfloor \ge \frac{m - 1}{2} = \frac{s_w - 1}{2} - \frac{r_w}{2}$. Summing over all $w$ with $s_w \ge 2$ gives $q_{\mathrm{swap}}(A, x_0) \ge \frac{1}{2}\sum_{w: s_w \ge 2}(s_w - 1) - \frac{1}{2}\sum_w r_w = \frac{1}{2}(d_{\mathrm{pair}}^{(k)}(A) - (k - r_1))$. Each pair $\{a_r, b_r\} \subseteq C_w(A^{(k)}) \setminus \mathrm{supp}(x_0)$ defines $w_r = e_{a_r} + e_{b_r} \in \mathrm{Even}(C_w(A^{(k)})) \subseteq \mathrm{dir}(A^{(k)})$.

(2) Since the supports $\{a_r, b_r\}$ ($1 \le r \le q_{\mathrm{swap}}$) are pairwise disjoint and disjoint from $\mathrm{supp}(x_0)$, for every $J \subseteq [q_{\mathrm{swap}}]$ we have $\mathrm{supp}(y_J) = \mathrm{supp}(x_0) \sqcup \bigsqcup_{r \in J} \{a_r, b_r\}$, so $|y_J| = k + 2|J|$. Setting $1 \in J$ gives $|J| \ge 1$ and $|y_J| \ge k + 2$ on $F_{\mathrm{swap}}^{+}(x_0)$. $\blacksquare$

---

## 4. Universal Codimension-$(k+1)$ Pivot-Pinned Outside-Layer Subflats and Maximal-Monomial Restriction (`S2824`)

While Theorem 3.1 and Proposition 3.2 construct outside-layer subflats from sunflowers and swap pairs, we now prove a **universal bounded-codimension outside-layer subflat theorem** that holds for **every** affine flat $A \subseteq \mathbb{F}_2^n$ with $d^{(k)}(A) \ge k + 1$ regardless of whether $A^{(k)}$ is swap-dominated or code-dominated!

### Theorem 4.1 (Universal Codimension-$(k+1)$ Pivot-Pinned Outside-Layer Subflats in $A^{(k)}$ and Maximal-Monomial Restriction; `S2824`)
*Let $A \subseteq \mathbb{F}_2^n$ be any affine flat with $k$-layer hull $A^{(k)} = \mathrm{aff}(A \cap \Lambda_k)$ of dimension $d = d^{(k)}(A) \ge k + 1$ ($k \ge 1$), and let $P \subseteq V_{\mathrm{var}}(A^{(k)})$ ($|P| = d$) be any RREF pivot coordinate set of $A^{(k)}$ so that the coordinate projection $\pi_P : A^{(k)} \to \mathbb{F}_2^P$ is an affine bijection.*
1. *(Universal Codimension-$(k+1)$ 100%-Outside-Layer Subflats)* For **every** $(k+1)$-element subset $I_+ \in \binom{P}{k+1}$ of the pivot coordinates, the affine subflat
   $$\boxed{F_{I_+}(A^{(k)}) := \big\{y \in A^{(k)} : y_i = 1 \ \forall i \in I_+\big\} = \pi_P^{-1}\big(\{1\}^{I_+} \times \mathbb{F}_2^{P \setminus I_+}\big) \subseteq A^{(k)} \subseteq A}$$
   has **exact dimension $d^{(k)}(A) - (k + 1)$** (exact codimension $k + 1$ in $A^{(k)}$) and lies **$100\%$ inside $\Lambda_{k+2} \cup \Lambda_{k+4} \cup \dots \subseteq A^{(k)} \setminus \Lambda_k$**:
   $$F_{I_+}(A^{(k)}) \subseteq \Lambda_{k+2} \cup \Lambda_{k+4} \cup \dots \subseteq A^{(k)} \setminus \Lambda_k, \qquad F_{I_+}(A^{(k)}) \cap \Lambda_{\le k+1} = \emptyset.$$
   In particular:
   - at **$k = 2$** ($d^{(2)}(A) \ge 3$): $\dim F_{I_+}(A^{(2)}) = d^{(2)}(A) - 3$ and $F_{I_+}(A^{(2)}) \subseteq \Lambda_4 \cup \Lambda_6 \cup \dots \subseteq A^{(2)} \setminus \Lambda_2$;
   - at **$k = 3$** ($d^{(3)}(A) \ge 4$): $\dim F_{I_+}(A^{(3)}) = d^{(3)}(A) - 4$ and $F_{I_+}(A^{(3)}) \subseteq \Lambda_5 \cup \Lambda_7 \cup \dots \subseteq A^{(3)} \setminus \Lambda_3$;
   - at **$k = 5$** ($d^{(5)}(A) \ge 6$): $\dim F_{I_+}(A^{(5)}) = d^{(5)}(A) - 6$ and $F_{I_+}(A^{(5)}) \subseteq \Lambda_7 \cup \Lambda_9 \cup \dots \subseteq A^{(5)} \setminus \Lambda_5$.
2. *(Maximal-Monomial Pivot-Pinning Restriction Lemma)* Let $Q : A^{(k)} \to \mathbb{F}_2$ be any non-zero polynomial of degree $\deg(Q) = r \ge 0$, and suppose $d = d^{(k)}(A) \ge k + 1 + r$. Viewing $\widetilde{Q} := Q \circ \pi_P^{-1} : \mathbb{F}_2^P \to \mathbb{F}_2$ as a multilinear polynomial of degree $r$ and choosing any maximal-degree monomial $\prod_{j \in S_*} z_j$ in $\widetilde{Q}$ ($S_* \subseteq P$, $|S_*| = r$), for **every** $(k+1)$-subset $I_+ \subseteq P \setminus S_*$:
   - the restricted polynomial $Q|_{F_{I_+}(A^{(k)})}$ is non-zero and has exact degree $\deg(Q|_{F_{I_+}(A^{(k)})}) = r$;
   - by the Reed–Muller minimum distance bound on the single affine flat $F_{I_+}(A^{(k)})$ of dimension $d^{(k)}(A) - k - 1$,
     $$\boxed{\big|\big\{y \in F_{I_+}(A^{(k)}) : Q(y) = 1\big\}\big| \ge 2^{d^{(k)}(A) - k - 1 - r}}.$$

*Proof.*
(1) Since $\pi_P : A^{(k)} \to \mathbb{F}_2^P$ is an affine bijection and $I_+ \subseteq P$ has size $k + 1 \le d$, $\{1\}^{I_+} \times \mathbb{F}_2^{P \setminus I_+}$ is an affine subflat of $\mathbb{F}_2^P$ of exact dimension $d - (k + 1)$, so its preimage $F_{I_+}(A^{(k)})$ is an affine subflat of $A^{(k)}$ of exact dimension $d^{(k)}(A) - (k + 1)$. Every $y \in F_{I_+}(A^{(k)})$ has $y_i = 1$ for all $i \in I_+$, so $|y| \ge |I_+| = k + 1$. By Lemma 1.1(2), every $y \in A^{(k)}$ satisfies $|y| \equiv k \pmod 2$. Since $|y| \ge k + 1$ and $|y| \equiv k \pmod 2$, we have $|y| \ge k + 2$ and $|y| \in \{k + 2, k + 4, \dots\}$, so $F_{I_+}(A^{(k)}) \subseteq \Lambda_{k+2} \cup \Lambda_{k+4} \cup \dots \subseteq A^{(k)} \setminus \Lambda_k$.

(2) Write $\widetilde{Q}(z) = \sum_{S \subseteq P,\, |S| \le r} c_S \prod_{j \in S} z_j$ ($c_S \in \mathbb{F}_2$), and pick $S_* \subseteq P$ with $|S_*| = r = \deg(\widetilde{Q})$ and $c_{S_*} = 1$. Since $|P \setminus S_*| = d - r \ge k + 1$, there exists at least one $(k+1)$-subset $I_+ \subseteq P \setminus S_*$. Upon substituting $z_i = 1$ for all $i \in I_+$, a monomial $\prod_{j \in S} z_j$ reduces to $\prod_{j \in S \setminus I_+} z_j$. For $S \setminus I_+$ to equal $S_*$ (since $S_* \cap I_+ = \emptyset$), we must have $S_* \subseteq S$; since $|S| \le r = |S_*|$, this holds if and only if $S = S_*$. Thus the coefficient of $\prod_{j \in S_*} z_j$ in $\widetilde{Q}|_{\{1\}^{I_+} \times \mathbb{F}_2^{P \setminus I_+}}$ is still $c_{S_*} = 1$, so $Q|_{F_{I_+}(A^{(k)})}$ is non-zero of exact degree $r$. Applying the Reed–Muller minimum distance bound (`S0425`) on $F_{I_+}(A^{(k)}) \cong \mathbb{F}_2^{d - k - 1}$ gives $|\{y \in F_{I_+}(A^{(k)}) : Q(y) = 1\}| \ge 2^{d - k - 1 - r}$. $\blacksquare$

---

## 5. Hull-Subflat Kraft Inequality, Downward-Induction Hull Pruning, and `S2346` Specialization (`S2825`, `S2826`)

We now combine Theorem 4.1 (`S2824`) and Theorem 2.1 (`S2821`) with `S2422`, `S2545`, and `S2346`.

### Theorem 5.1 (Hull-Subflat Kraft Inequality, Sinha–Lovitz Sparsity on $F_{I_+}(A_T^{(k)})$, and Downward-Induction Hull Pruning; `S2825`)
*Let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ be an exact stabilizer decomposition on $\mathbb{F}_2^n$ ($k \ge 2$), fix a low-dimension threshold $T_* \ge 1$, let $L = \{l \in [M] : \dim A_l \le T_*\}$, $U_{\le T_*} = \bigcup_{l \in L} A_l$, and $H = [M] \setminus L$. Let $T \subseteq H$ be any non-empty subset such that $(C_T^H \setminus U_{\le T_*}) \cap \Lambda_k \ne \emptyset$, and let $A_T = \bigcap_{l \in T} A_l$ have $k$-layer hull $A_T^{(k)} = \mathrm{aff}(A_T \cap \Lambda_k)$ of dimension $d_T^{(k)} := d^{(k)}(A_T)$.*
1. *(Automatic Hull Flat-Closure and Outside-Subflat Kraft / Sinha–Lovitz Inequality)* Fix $x_0 \in (C_T^H \setminus U_{\le T_*}) \cap \Lambda_k \subseteq A_T^{(k)}$. Then:
   - for every $l' \in H \setminus T$, $x_0 \in A_T^{(k)} \setminus A_{l'}$, so $A_T^{(k)} \not\subseteq A_{l'}$ and $\mathrm{codim}_{A_T^{(k)}}(A_T^{(k)} \cap A_{l'}) \ge 1$;
   - $g_T^H(x_0) = \sum_{l \in T} c_l \tau_l(x_0) = 1 \ne 0$, so the cell non-vanishing indicator $P_T^{\ne 0}|_{A_T^{(k)}} : A_T^{(k)} \to \mathbb{F}_2$ (`S2142`) is non-zero of degree $r \le 3|T|$;
   - if $d_T^{(k)} \ge k + 1 + 3|T|$, then by Theorem 4.1 (`S2824`) there exists a codimension-$(k+1)$ pivot-pinned subflat $F_* := F_{I_+}(A_T^{(k)}) \subseteq A_T^{(k)} \setminus \Lambda_k$ of dimension $d_T^{(k)} - (k + 1)$ with $F_* \cap \Lambda_k = \emptyset$ on which $P_T^{\ne 0}|_{F_*}$ has density $\ge 2^{-3|T|}$ (and $\ge 2^{-12\sqrt{|T|\log_2(2|T|)}}$ by Sinha–Lovitz `S2303` / `S2545`), forcing the **Outside-Subflat Kraft Inequality**:
     $$\sum_{\substack{l' \in H \setminus T \\ F_* \cap A_{l'} \ne \emptyset}} 2^{-\mathrm{codim}_{F_*}(F_* \cap A_{l'})} \ge \max\!\left(2^{-3|T|},\; 2^{-12\sqrt{|T|\log_2(2|T|)}}\right) - |L| \cdot 2^{T_* - (d_T^{(k)} - k - 1)}.$$
2. *(Downward-Induction Hull Pruning Without Exponential Side Conditions)* Fix $\mu_0 \ge 1$ and define for $1 \le m \le \mu_0 + 1$:
   $$d_{\mathrm{cut}}^{\mathrm{hull}}(m) := T_* + (\mu_0 - m + 1)(k + 1) + \frac{3}{2}(\mu_0 - m + 1)(\mu_0 + m) + (\mu_0 - m + 1)\big(\lceil \log_2 M \rceil + 1\big).$$
   Suppose $T \subseteq H$ ($1 \le |T| \le \mu_0$) has $(C_T^H \setminus U_{\le T_*}) \cap \Lambda_k \ne \emptyset$, and every superset $T' \supsetneq T$ in $H$ meeting $(A_T^{(k)} \setminus \Lambda_k) \setminus U_{\le T_*}$ satisfies $\dim(A_{T'} \cap A_T^{(k)}) \le d_{\mathrm{cut}}^{\mathrm{hull}}(|T| + 1)$. Then
   $$d^{(k)}(A_T) \le d_{\mathrm{cut}}^{\mathrm{hull}}(|T|).$$
   In particular, if every active cell $T \subseteq H$ with $|T| = \mu_0 + 1$ and $(C_T^H \setminus U_{\le T_*}) \cap \Lambda_k \ne \emptyset$ satisfies $d^{(k)}(A_T) \le T_*$ (or is absorbed into $U_{\le T_*}$), then by downward induction from $m = \mu_0$ to $m = 1$, **every** active cell $T \subseteq H$ ($1 \le |T| \le \mu_0$) with $(C_T^H \setminus U_{\le T_*}) \cap \Lambda_k \ne \emptyset$ satisfies $d^{(k)}(A_T) \le d_{\mathrm{cut}}^{\mathrm{hull}}(|T|) = O_{\mu_0, k}(\log(n M))$.

*Proof.*
(1) Since $x_0 \in C_T^H \cap \Lambda_k \subseteq A_T \cap \Lambda_k \subseteq A_T^{(k)}$, by definition of $C_T^H = A_T \setminus \bigcup_{l' \in H \setminus T} A_{l'}$ we have $x_0 \notin A_{l'}$ for every $l' \in H \setminus T$, so $A_T^{(k)} \not\subseteq A_{l'}$ and $\mathrm{codim}_{A_T^{(k)}}(A_T^{(k)} \cap A_{l'}) \ge 1$. Moreover, since $x_0 \in \Lambda_k \setminus U_{\le T_*}$ and $T(x_0) \cap H = T$, we have $g_T^H(x_0) = \mathbf{1}_{\Lambda_k}(x_0) = 1$, so $P_T^{\ne 0}(x_0) = 1$ and $P_T^{\ne 0}|_{A_T^{(k)}} \not\equiv 0$ has degree $r \le 3|T|$ by `S2142`. By Theorem 4.1(2) (`S2824`), when $d_T^{(k)} \ge k + 1 + 3|T|$, there exists $I_+ \in \binom{P}{k+1}$ such that $F_* = F_{I_+}(A_T^{(k)}) \subseteq A_T^{(k)} \setminus \Lambda_k$ has $\dim F_* = d_T^{(k)} - k - 1$, $F_* \cap \Lambda_k = \emptyset$, and $|\{y \in F_* : g_T^H(y) \ne 0\}| \ge \max(2^{-3|T|}, 2^{-12\sqrt{|T|\log_2(2|T|)}})|F_*|$ (using `S2303` / `S2545` on $F_* \cong \mathbb{F}_2^{d_T^{(k)} - k - 1}$). Since $F_* \cap \Lambda_k = \emptyset$, the exact decomposition $\sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l} = 0$ on $F_*$ forces every $y \in F_*$ with $g_T^H(y) \ne 0$ to lie in $(F_* \cap U_{\le T_*}) \cup \bigcup_{l' \in H \setminus T} (F_* \cap A_{l'})$. Since $|F_* \cap U_{\le T_*}| \le |L| \cdot 2^{T_*}$ and $|F_* \cap A_{l'}| = 2^{\dim F_* - \mathrm{codim}_{F_*}(F_* \cap A_{l'})}$, dividing by $|F_*| = 2^{d_T^{(k)} - k - 1}$ yields the Kraft inequality.

(2) For any $y \in F_* \setminus U_{\le T_*}$ with $g_T^H(y) \ne 0$, the active high set $T' = T(y) \cap H$ strictly contains $T$ ($T' \supsetneq T$) and $y \in (C_{T'}^H \setminus U_{\le T_*}) \cap F_* \subseteq (A_{T'} \cap A_T^{(k)}) \setminus U_{\le T_*}$. By hypothesis, for each of the at most $M - |T| < M$ pieces $l' \in H \setminus T$, the covered points in $F_* \setminus U_{\le T_*}$ lie in a union of at most $M$ subflats $A_{T'} \cap A_T^{(k)}$ of dimension $\le d_{\mathrm{cut}}^{\mathrm{hull}}(|T| + 1)$, so $|F_* \cap (\bigcup_{l' \in H \setminus T} A_{l'} \setminus U_{\le T_*})| \le M \cdot 2^{d_{\mathrm{cut}}^{\mathrm{hull}}(|T|+1)}$. Combining with $|F_* \cap U_{\le T_*}| \le |L| \cdot 2^{T_*} \le M \cdot 2^{d_{\mathrm{cut}}^{\mathrm{hull}}(|T|+1)}$ gives
$$2^{d_T^{(k)} - k - 1 - 3|T|} \le \big|\{y \in F_* : g_T^H(y) \ne 0\}\big| < 2 M \cdot 2^{d_{\mathrm{cut}}^{\mathrm{hull}}(|T|+1)} \le 2^{d_{\mathrm{cut}}^{\mathrm{hull}}(|T|+1) + \lceil \log_2 M \rceil + 1},$$
whence $d_T^{(k)} \le d_{\mathrm{cut}}^{\mathrm{hull}}(|T| + 1) + k + 1 + 3|T| + \lceil \log_2 M \rceil + 1 = d_{\mathrm{cut}}^{\mathrm{hull}}(|T|)$. $\blacksquare$

### Theorem 5.2 (Hull-Compressed Component-Collapsed Deep-Pair Elimination and Swap-Multiplicity Dichotomy for $\mathrm{Ov}_3(H_{\mathrm{deep}})$ at $k = 3, 5$; `S2826`)
*In the setting of `S2346` with $k \ge 3$ fixed (in particular $k = 3$ and $k = 5$), $e_{\mathrm{sh}} = 0$, $T_* = a_2 - 1 + \lceil 5k/2 \rceil = O(k \log n)$, $L = \{l \in [M] : \dim A_l \le T_*\}$, and $H_{\mathrm{deep}} = \{l \in [M] \setminus L : v_\varpi(c_l) \le -1\}$, let $D_* \ge T_*$ be any hull-dimension cutoff. Partition $\binom{H_{\mathrm{deep}}}{3}$ into the **hull-low triples** $\mathcal{T}_{\mathrm{lo}}(D_*) := \{T \in \binom{H_{\mathrm{deep}}}{3} : d^{(k)}(A_T) \le D_*\}$ and the **hull-high triples** $\mathcal{T}_{\mathrm{hi}}(D_*) := \{T \in \binom{H_{\mathrm{deep}}}{3} : d^{(k)}(A_T) > D_*\}$. Then:*
1. *(Hull-Compressed Component-Collapsed Slicing Inequality)* Unconditionally,
   $$\binom{n}{k} \le |L| \cdot D_k(T_*) + \sum_{T \in \mathcal{T}_{\mathrm{lo}}(D_*)} \min\!\left(D_{k - r_1(A_T^{(k)})}\!\big(d^{(k)}(A_T)\big),\; \big(1 + c_k s_{\max}^{(k)}(A_T)\big) D_{k-1}\!\big(d^{(k)}(A_T)\big)\right) + h_{E_{\mathrm{hi}}(D_*)}(k),$$
   where $c_k = \frac{k-1}{2} + \frac{1}{k}$ ($c_3 = \frac{4}{3}$, $c_5 = \frac{11}{5}$) and $E_{\mathrm{hi}}(D_*) := \bigcup_{T \in \mathcal{T}_{\mathrm{hi}}(D_*)} (A_T \cap \Lambda_k) \setminus U_{\le T_*}$.
2. *(Structural Forcing on Hull-High 3-Overlaps $T \in \mathcal{T}_{\mathrm{hi}}(D_*)$)* For every $T \in \mathcal{T}_{\mathrm{hi}}(D_*)$ ($d^{(k)}(A_T) > D_* \ge k + 1$):
   - $0 \notin A_T^{(k)}$ (for odd $k \in \{3, 5\}$) and $C_0(A_T^{(k)}) = \emptyset$ (`S2820`), so the free-cone term $\binom{s_0(A_T)}{k}\mathbf{1}_{0 \in A_T}$ of `S2567` is compressed into a single hull swap class of size $\le s_{\max}^{(k)}(A_T) \le \min\big(\max(s_0(A_T), s_{\max}(A_T)),\; k(d^{(k)}(A_T)+1)\big)$;
   - $A_T^{(k)}$ contains $\binom{d^{(k)}(A_T)}{k+1}$ codimension-$(k+1)$ pivot-pinned outside-layer subflats $F_{I_+}(A_T^{(k)}) \subseteq \Lambda_{k+2} \cup \Lambda_{k+4} \cup \dots \subseteq A_T^{(k)} \setminus \Lambda_k$ of dimension $d^{(k)}(A_T) - (k + 1) > D_* - k - 1$ (`S2824`);
   - if $(C_T^H \setminus U_{\le T_*}) \cap \Lambda_k \ne \emptyset$ and $d^{(k)}(A_T) > T_* + k + 1 + 9 + \lceil \log_2 M \rceil$, Theorem 5.1(1) (`S2825`) forces a fourth high piece $l_4 \in H \setminus T$ to intersect $F_{I_+}(A_T^{(k)}) \subseteq A_T^{(k)} \setminus \Lambda_k$ with $\mathrm{codim}_{F_{I_+}(A_T^{(k)})}(F_{I_+}(A_T^{(k)}) \cap A_{l_4}) \le \lceil \log_2 M \rceil + 10$.

*Proof.*
(1) By `S2343` and `S2345(1)` (as used in `S2346` at $e_{\mathrm{sh}} = 0$), $\binom{n}{k} \le |L| D_k(T_*) + h_{\mathrm{Ov}_3(H_{\mathrm{deep}}) \setminus U_{\le T_*}}(k)$. Since $\mathrm{Ov}_3(H_{\mathrm{deep}}) \cap \Lambda_k = \bigcup_{T \in \binom{H_{\mathrm{deep}}}{3}} (A_T \cap \Lambda_k)$ and $A_T \cap \Lambda_k = A_T^{(k)} \cap \Lambda_k$, subadditivity of $h_{\cdot}(k)$ together with Lemma 1.1(3) (`S2820`) and Theorem 2.1(3) (`S2821`) bounds the contribution of each $T \in \mathcal{T}_{\mathrm{lo}}(D_*)$ by $\min\big(D_{k - r_1(A_T^{(k)})}(d^{(k)}(A_T)), (1 + c_k s_{\max}^{(k)}(A_T)) D_{k-1}(d^{(k)}(A_T))\big)$.
(2) Immediate from Lemma 1.1 (`S2820`), Theorem 2.1 (`S2821`), Theorem 4.1 (`S2824`), and Theorem 5.1 (`S2825`) applied with $|T| = 3$ ($3|T| = 9$). $\blacksquare$

---

## 6. Capped Computational Verification (`S2827`)

We implemented and ran `scripts/r31_27_layer_hull_check.py` under `scripts/run_capped.py`:
```bash
uv run --with numpy python -u scripts/run_capped.py --gib 4 --floor 6 scripts/r31_27_layer_hull_check.py
```
Output:
```text
Max array shape: (4096, 12) uint8 (< 1 MiB)
[PASS] Anchored sunflower exact weight formula |y_J| = k + 2*floor(|J|/2)*t_* verified for k=2,3,5.
[PASS] Maximal-monomial pivot-pinning lemma verified on 720 random polynomials (r=1,2,3; k=2,3).
[PASS] Verified layer-hull parity, C_0(A^(k))=empty, d_min(bar(A)_0^(k))>=4, q_swap, and codim-(k+1) subflats on {2: 299, 3: 305, 5: 295} flats (max d^(k): {2: 10, 3: 10, 5: 10}).
[run_capped] done, peak RSS 0.04 GiB, exit 0
```

---

## 7. Summary of Proposed Cards (`attacks/round31-argon/cards-27/`)

| Card ID | Kind | Status | Priority | Title |
|---|---|---|---|---|
| `S2820` | `lemma` | `proved` | `high` | Universal parity-hyperplane confinement, free-cone vanishing, and core-pinned active-coordinate compression of Dicke layer hulls |
| `S2821` | `theorem` | `proved` | `high` | Two-part swap-code decomposition of Dicke layer hulls, distance-4 even quotient code, and free-cone-free hull layer bounds |
| `S2822` | `theorem` | `proved` | `high` | Exact Hamming weight law on anchored sunflowers in Dicke layer hulls and 100-percent outside-layer sunflower subflats |
| `S2823` | `proposition` | `proved` | `high` | Disjoint hull-swap subcubes and 100-percent outside-layer swap subflats in Dicke layer hulls |
| `S2824` | `theorem` | `proved` | `high` | Universal codimension-(k+1) pivot-pinned outside-layer subflats in Dicke layer hulls and maximal-monomial restriction lemma |
| `S2825` | `theorem` | `proved` | `high` | Hull-subflat Kraft inequality, Sinha-Lovitz outside-subflat sparsity, and downward-induction hull pruning without exponential side conditions |
| `S2826` | `theorem` | `proved` | `high` | Hull-compressed component-collapsed deep-pair elimination and swap-multiplicity dichotomy for Ov_3(H_deep) at k = 3 and k = 5 |
| `S2827` | `computation` | `proved` | `normal` | Capped numerical verification of layer-hull parity, free-cone vanishing, distance-4 quotient code, sunflower weight law, and pivot-pinned outside subflats |
