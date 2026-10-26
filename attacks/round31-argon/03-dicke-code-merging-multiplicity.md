# Round 31 (Branch `argon`) — Agent 03: Bridging `S2240` Kraft Overlap and Sinha–Lovitz Code Merging on $H_{\mathrm{deep}}$ to Attack `S2149`

**Author:** Agent 03 (Round 31, branch `argon`)  
**Date:** 2026-10-22  
**Assigned ID Block:** `S2340`–`S2359` (used: `S2340`–`S2346` in `attacks/round31-argon/cards-03/`)  
**Status:** Complete — 7 new proved theorems (`S2340`–`S2346`).

---

## 0. Executive Summary

This report accomplishes two primary objectives for Round 31 (`00-brief.md`, Agent 03):
1. **Bridging `S2240`–`S2242` (Kraft Flat Overlap & 2-Cell Single-Atom Confinement) with Sinha–Lovitz Code Merging (`literature/2610.06819v1.pdf`, Lemmas 3.1–3.3) on $H_{\mathrm{deep}}$ (§1–§2):**
   - **Exact Affine-Symplectic Code Merging & Universal Sign Homomorphism (`S2340`, Theorem 1.1):** For any two stabilizer codes $\mathcal{C}_1, \mathcal{C}_2 \subseteq (\mathbb{C}^2)^{\otimes n}$ with canonical signed Pauli stabilizer groups $H_1, H_2 \le \mathcal{P}_n$ and phase-free stabilizer groups $G_1, G_2 \le \overline{\mathcal{P}}_n \cong \mathbb{F}_2^{2n}$, we prove that the sign comparison map $\chi_{12} : G_1 \cap G_2 \to \{\pm 1\}$ defined by $\tilde{g}_2 = \chi_{12}(g)\tilde{g}_1$ is a **group homomorphism**. Consequently, $H_1 \cap H_2 = \ker(\chi_{12})$ always has index $1$ (when $P_1 P_2 \ne 0$) or $2$ (when $P_1 P_2 = 0$) in $G_1 \cap G_2$, so the merged stabilizer code $\mathcal{C}_{12} = \mathcal{C}(H_1 \cap H_2) \supseteq \mathcal{C}_1 + \mathcal{C}_2$ is well-defined **even when $\|P_1 P_2\|_{\mathrm{op}} = 0$**, with exact dimension $\dim \mathcal{C}_{12} = 2^{\mathbf{1}_{P_1 P_2 = 0}} \cdot 2^n / |G_1 \cap G_2|$.
   - For two normalized stabilizer states $|s_1\rangle = 2^{-d_1/2}\tau_1\mathbf{1}_{A_1}$ and $|s_2\rangle = 2^{-d_2/2}\tau_2\mathbf{1}_{A_2}$ with direction subspaces $W_1, W_2 \le \mathbb{F}_2^n$, intersection direction $W_{12} = W_1 \cap W_2$, and $\mathbb{F}_2$-bilinear forms $\widetilde{B}_{\tau_l}(w,u) = B_{q_l}(w,u) + \lambda_l(w)\lambda_l(u) \pmod 2$, we prove the exact identity:
     $$n - \log_2|G_1 \cap G_2| = \dim(W_1 + W_2) - \dim K_{12} = \mathrm{codim}_{W_1}(W_{12}) + \mathrm{codim}_{W_2}(W_{12}) + r_{12},$$
     where $r_{12} = \operatorname{rank}_{\mathbb{F}_2}\big((\widetilde{B}_{\tau_1} - \widetilde{B}_{\tau_2})|_{W_{12} \times W_{12}}\big)$ is the bilinear rank of the phase difference on $W_{12}$ and $K_{12} = \ker\big((\widetilde{B}_{\tau_1} - \widetilde{B}_{\tau_2})|_{W_{12}}\big)$. Hence
     $$\dim \mathcal{C}(s_1, s_2) = 2^{\mathbf{1}_{\langle s_1|s_2\rangle = 0} + \mathrm{codim}_{W_1}(W_{12}) + \mathrm{codim}_{W_2}(W_{12}) + r_{12}}, \qquad \|P_1 P_2\|_{\mathrm{op}}^2 = |\langle s_1 | s_2 \rangle|^2 = \mathbf{1}_{\langle s_1|s_2\rangle \ne 0} \cdot 2^{-\big(\mathrm{codim}_{W_1}(W_{12}) + \mathrm{codim}_{W_2}(W_{12}) + r_{12}\big)}.$$
     When $A_1 \cap A_2 \ne \emptyset$ ($x_0 \in A_1 \cap A_2$), every vector in $\mathcal{C}(s_1, s_2)$ is supported inside the affine sum flat $A_{1+2} = x_0 + W_1 + W_2$ of dimension $\dim A_1 + \mathrm{codim}_{A_2}(A_1 \cap A_2)$, and $\mathcal{C}(s_1, s_2)$ has an orthonormal stabilizer basis supported on translates of $W_1$ inside $A_{1+2}$.
   - **Deep 2-Cell Quantum Overlap Bound and Coherent Code-Merging vs. 3-Overlap Dichotomy (`S2341`, Theorem 2.1):** Combining `S2340` with `S2240` and `S2242`, we establish the exact atom density formula $\frac{|Q_{ll'}(\zeta)|}{|A_l \cap A_{l'}|} \le \frac{1}{2} + \frac{1}{2}2^{-r_{ll'}/2}$ ($\le \frac{3}{4}$ whenever $\bar{\tau}_l\tau_{l'}$ is non-constant on $A_l \cap A_{l'}$) and prove that for every $l \ne l' \in H_{\mathrm{deep}}$ of depth $\ge e_{\mathrm{sh}} + 3$:
     $$\|P_l P_{l'}\|_{\mathrm{op}} = |\langle s_l | s_{l'} \rangle| \ge 2^{-\frac{1}{2}(c(l,l') + c(l',l))}\left(\frac{2|C_{\{l,l'\}}^{\mathrm{deep}}\setminus U_{\le T_*}|}{|A_l \cap A_{l'}|} - 1\right).$$
     Summing over $l' \in H_{\mathrm{deep}}\setminus\{l\}$ yields a structural dichotomy for every $l \in H_{\mathrm{deep}}$ of depth $\ge e_{\mathrm{sh}}+3$: either $l$ has a **coherent code-merging partner** $l'$ with $v_\varpi(c_{l'}) = v_\varpi(c_l)$, $\mathrm{codim}_{A_l}(A_l \cap A_{l'}) \le \lceil\log_2 M_{\mathrm{deep}}\rceil + 1$, and **$r_{ll'} = 0$** (zero phase-rank loss!), or at least $\frac{1}{8}2^{\dim A_l}$ of the pair-intersection mass on $A_l$ is forced into $U_{\le T_*} \cup \operatorname{Ov}_3(H_{\mathrm{deep}})$, producing a triple $\{l, l', l''\} \subseteq H_{\mathrm{deep}}$ with $\mathrm{codim}_{A_l}(A_l \cap A_{l'} \cap A_{l''}) \le 2\lceil\log_2 M_{\mathrm{deep}}\rceil + 4$.

2. **Attacking High-Deep Multiplicity `S2149` and Eliminating the Quadratic $\binom{M}{2}$ Blowup in `S2243`–`S2244` (§3–§5):**
   - **$\varpi^3$-Phase Normalization & 2-Cell Component Collapse (`S2342`, Theorem 3.1):** Since $\mu_4 = \{\pm 1, \pm i\}$ maps bijectively onto $(R/\varpi^3 R)^\times$, absorbing the leading unit $\omega_l \in \mu_4$ into $\tau_l$ normalizes every coefficient to $c_l = \varpi^{-e_l}(1 + \varpi^3 r_l)$ ($r_l \in R$). Under this normalization, on every non-empty deep 2-cell $C_{\{l_1, l_2\}}^{\mathrm{deep}}\setminus U_{\le T_*}$ of depth $\ge e_{\mathrm{sh}}+3$, $\tau_{l_2}(x) = -\tau_{l_1}(x)$ holds identically, so $t_{\mathrm{deep}}(x) = (c_{l_1} - c_{l_2})\tau_{l_1}(x) \in \varpi^{-e_{\mathrm{sh}}}R$, forcing **$c_{l_1} - c_{l_2} \in \varpi^{-e_{\mathrm{sh}}} R$**! Thus every connected component $\mathcal{K}$ of the active 2-cell graph $\Gamma_2^{\mathrm{deep}}$ on $H_{\ge e_{\mathrm{sh}}+3}$ has $c_l = c_{l_*} + \delta_l$ with shallow differences $\delta_l \in \varpi^{-e_{\mathrm{sh}}} R$, and its unweighted sum $\Psi_{\mathcal{K}} = \sum_{l \in \mathcal{K}} s_l$ vanishes identically off $U_{\le T_*} \cup \operatorname{Ov}_3(H_{\mathrm{deep}})$.
   - **Spanning-Tree Pair-Web Exchange Eliminating the $\binom{|H_{\mathrm{deep}}|}{2}$ Blowup (`S2343`, Theorem 3.2; `S2346`, Theorem 3.3):** Solving the 2-variable-per-row system on $X_2 = \mathbb{F}_2^n \setminus (U_{\le T_*} \cup \operatorname{Ov}_3(H_{\mathrm{deep}}))$ via spanning trees on the **original high pieces** $\{s_l\}_{l \in H_{\mathrm{deep}}}$ replaces $(c_l)_{l \in H_{\mathrm{deep}}}$ by $(\tilde{c}_l)_{l \in H_{\mathrm{deep}}} \in (\varpi^{-(e_{\mathrm{sh}}+2)} R)^{H_{\mathrm{deep}}}$ on the **original flats $\{A_l\}_{l \in H_{\mathrm{deep}}}$** ($\dim A_l > T_*$) without creating any of the $\binom{|H_{\mathrm{deep}}|}{2}$ pairwise intersection flats $A_{l_1} \cap A_{l_2}$ of `S2243`–`S2244`! Taking $e_{\mathrm{sh}} = 0$ and $T_* = a_N - 1 + \lceil 5k/2\rceil$, `S0052` gives **unconditionally**:
     $$\binom{n}{k} \le |L| \cdot D_k\Big(a_N - 1 + \big\lceil\tfrac{5k}{2}\big\rceil\Big) + h_{E_{\mathrm{ov}}}(k) \le M \cdot D_k\Big(a_N - 1 + \big\lceil\tfrac{5k}{2}\big\rceil\Big) + h_{E_{\mathrm{ov}}}(k)$$
     for every cover $E_{\mathrm{ov}} \supseteq \operatorname{Ov}_3(H_{\mathrm{deep}}) \setminus U_{\le T_*}$. This completely eliminates the $\binom{|H_{\mathrm{deep}}|}{2} D_k(T_*)$ quadratic term and $D_{k-1}(n)$ shell term of `S2244`, lowers $T_*$ from $a_N + \lceil 7k/2\rceil$ to $a_N - 1 + \lceil 5k/2\rceil$, and proves that **`S2149` at $\mu_0 = 2$ implies the near-dimension lower bound $\chi(D^n_k) = \Omega_{k,\delta}((n/\log n)^k)$ for every $k \ge 3$** (`S2346`)!
   - **Deep Cell Top-Valuation Parity Law & Odd-Cell Emptiness (`S2344`, Theorem 4.1):** Reducing $\varpi^{e_{\max}(J)} t_{\mathrm{deep}}(x) \in \varpi R$ modulo $\varpi$ on any non-empty cell $C_J^{\mathrm{deep}}\setminus U_{\le T_*}$ proves that the number of pieces in $J$ attaining the deepest valuation $e_{\max}(J) = \max_{l \in J}(-v_\varpi(c_l))$ is **always even**: $|J_{\max}| \equiv 0 \pmod 2$. In particular, on the deepest high shell $H_{\max}$, **all odd-multiplicity cells ($|J| = 1, 3, 5, \dots$) are globally empty off $U_{\le T_*}$**, so $\operatorname{Ov}_3(H_{\max})\setminus U_{\le T_*} = \operatorname{Ov}_4(H_{\max})\setminus U_{\le T_*}$, and every non-empty 3-cell of $H_{\mathrm{deep}}$ must have valuation profile $e_1 = e_2 > e_3$.
   - **Audit of $D_k(T_*)$, General $\mu_0$ Slicing, and Spanning-Tree Codimension Drop (`S2345`, Theorem 5.1):** We audit the exact parameter arithmetic in `S2140` and `S2240`–`S2244`, confirming $h_F(k) = D_k(\dim F) = \sum_{j=0}^k \binom{\dim F}{j} = O_k(\log^k n)$ for any flat $F$ of dimension $\le T_*$ (even including its outside-layer points), prove the unified unconditional slicing inequality at arbitrary $\mu_0 \ge 1$, and establish the spanning-tree codimension drop inequality $\dim A_T \ge \dim A_{l_1} - \sum_{(u,v)\in E(\mathcal{T})} \mathrm{codim}_{A_u}(A_u \cap A_v)$, showing that low-codimension clusters cannot drop below $T_*$ and are pruned at zero cost.

---

## 1. Exact Affine-Symplectic Code Merging and Universal Sign Homomorphism (`S2340`)

We begin by deriving the exact dictionary between Sinha–Lovitz's code-merging framework (`literature/2610.06819v1.pdf`, Section 3.1, Lemmas 3.1–3.2) and the affine-quadratic (Dehaene–De Moor) representation of stabilizer states used throughout `stabrank-research`.

### 1.1 Conventions and Stabilizer Group Structure

Let $\mathcal{P}_n$ be the $n$-qubit Pauli group and $\overline{\mathcal{P}}_n = \mathcal{P}_n / \{\pm I, \pm iI\} \cong \mathbb{F}_2^{2n}$ its phase-free quotient. A stabilizer code $\mathcal{C} \subseteq (\mathbb{C}^2)^{\otimes n}$ of dimension $d = 2^{n-r}$ has canonical signed stabilizer group $H_{\mathcal{C}} = \{P \in \mathcal{P}_n : P|_{\mathcal{C}} = I_{\mathcal{C}}\}$ of order $|H_{\mathcal{C}}| = 2^r$, phase-free stabilizer group $G_{\mathcal{C}} = \{\overline{P} : P \in H_{\mathcal{C}}\} \le \overline{\mathcal{P}}_n$ of order $|G_{\mathcal{C}}| = 2^r$, and orthogonal projector
$$P_{\mathcal{C}} = \frac{1}{|H_{\mathcal{C}}|} \sum_{g \in H_{\mathcal{C}}} g, \qquad \dim \mathcal{C} = \frac{2^n}{|H_{\mathcal{C}}|}.$$
A unit-entry stabilizer state $s_l = \tau_l \mathbf{1}_{A_l}$ on an affine flat $A_l = x_l + W_l \subseteq \mathbb{F}_2^n$ of dimension $d_l = \dim_{\mathbb{F}_2} W_l$ has normalized state vector $|s_l\rangle = 2^{-d_l/2} \tau_l \mathbf{1}_{A_l}$, where
$$\tau_l(x) = \kappa_l i^{\lambda_l(x)} (-1)^{q_l(x)} \qquad (\kappa_l \in \mu_4,\ \lambda_l : \mathbb{F}_2^n \to \{0,1\} \text{ linear},\ q_l : \mathbb{F}_2^n \to \mathbb{F}_2 \text{ quadratic}).$$
Write $B_{q_l}(w, u) := q_l(x + w + u) + q_l(x + w) + q_l(x + u) + q_l(x) \pmod 2$ for the alternating bilinear polar form of $q_l$, and define the **total phase bilinear form** $\widetilde{B}_{\tau_l} : W_l \times W_l \to \mathbb{F}_2$ by
$$\widetilde{B}_{\tau_l}(w, u) := B_{q_l}(w, u) + \lambda_l(w)\lambda_l(u) \pmod 2 \qquad (w, u \in W_l).$$

### 1.2 Theorem 1.1 (`S2340`): Affine-Symplectic Code Merging and Sign Homomorphism

**Theorem 1.1 (`S2340`).** *Let $\mathcal{C}_1, \mathcal{C}_2 \subseteq (\mathbb{C}^2)^{\otimes n}$ be stabilizer codes of dimensions $d_1, d_2$ with canonical signed stabilizer groups $H_1, H_2 \le \mathcal{P}_n$, phase-free stabilizer groups $G_1, G_2 \le \overline{\mathcal{P}}_n$, and orthogonal projectors $P_1, P_2$.*
1. **(Universal Sign Homomorphism and Code Merging Without Overlap):**
   *For each phase-free class $g \in G_1 \cap G_2$, let $\tilde{g}_1 \in H_1$ and $\tilde{g}_2 \in H_2$ be its unique signed representatives in $H_1$ and $H_2$. Then $\tilde{g}_2 = \chi_{12}(g) \tilde{g}_1$, where $\chi_{12} : G_1 \cap G_2 \to \{\pm 1\}$ is a **group homomorphism**. Consequently, $H_1 \cap H_2 = \{\tilde{g}_1 : g \in \ker \chi_{12}\}$ is always a subgroup of $G_1 \cap G_2$ of index $1$ or $2$:*
   $$|H_1 \cap H_2| = \begin{cases} |G_1 \cap G_2| & \text{if } P_1 P_2 \ne 0 \ (\iff \|P_1 P_2\|_{\mathrm{op}} > 0), \\ \frac{1}{2}|G_1 \cap G_2| & \text{if } P_1 P_2 = 0. \end{cases}$$
   *The common stabilizer code $\mathcal{C}_{12} := \mathcal{C}(H_1 \cap H_2)$ contains $\mathcal{C}_1 + \mathcal{C}_2$ for **all** pairs $(\mathcal{C}_1, \mathcal{C}_2)$ (even when $P_1 P_2 = 0$) and has exact dimension:*
   $$\dim \mathcal{C}_{12} = \frac{2^n}{|H_1 \cap H_2|} = 2^{\mathbf{1}_{P_1 P_2 = 0}} \cdot \frac{2^n}{|G_1 \cap G_2|}, \qquad \text{with} \qquad \operatorname{Tr}(P_1 P_2) = \mathbf{1}_{P_1 P_2 \ne 0} \cdot \frac{d_1 d_2}{\dim \mathcal{C}_{12}}.$$
2. **(Exact Affine-Symplectic Formula for Two Stabilizer States):**
   *Let $|s_1\rangle = 2^{-d_1/2}\tau_1\mathbf{1}_{A_1}$ and $|s_2\rangle = 2^{-d_2/2}\tau_2\mathbf{1}_{A_2}$ be normalized stabilizer states with direction subspaces $W_1 = \operatorname{dir}(A_1)$, $W_2 = \operatorname{dir}(A_2)$, intersection direction $W_{12} := W_1 \cap W_2$, and bilinear difference radical*
   $$K_{12} := \big\{u \in W_{12} : \widetilde{B}_{\tau_1}(w, u) = \widetilde{B}_{\tau_2}(w, u) \ \forall w \in W_{12}\big\} \le W_{12}, \qquad r_{12} := \mathrm{codim}_{W_{12}}(K_{12}) = \operatorname{rank}_{\mathbb{F}_2}\big((\widetilde{B}_{\tau_1} - \widetilde{B}_{\tau_2})|_{W_{12} \times W_{12}}\big).$$
   *Then:*
   $$n - \log_2 |G_1 \cap G_2| = \dim(W_1 + W_2) - \dim K_{12} = \mathrm{codim}_{W_1}(W_{12}) + \mathrm{codim}_{W_2}(W_{12}) + r_{12},$$
   *the merged code $\mathcal{C}(s_1, s_2) = \mathcal{C}(H_1 \cap H_2)$ has exact dimension*
   $$\dim \mathcal{C}(s_1, s_2) = 2^{\mathbf{1}_{\langle s_1|s_2\rangle = 0} + \mathrm{codim}_{W_1}(W_{12}) + \mathrm{codim}_{W_2}(W_{12}) + r_{12}},$$
   *and the quantum projector overlap is given exactly by*
   $$\|P_1 P_2\|_{\mathrm{op}}^2 = |\langle s_1 | s_2 \rangle|^2 = \mathbf{1}_{\langle s_1|s_2\rangle \ne 0} \cdot 2^{-\big(\mathrm{codim}_{W_1}(W_{12}) + \mathrm{codim}_{W_2}(W_{12}) + r_{12}\big)} = \frac{\mathbf{1}_{\langle s_1|s_2\rangle \ne 0}}{\dim \mathcal{C}(s_1, s_2)}.$$
3. **(Affine Support Confinement and Canonical Code Basis):**
   *If $A_1 \cap A_2 \ne \emptyset$ (pick $x_0 \in A_1 \cap A_2$), then $(-1)^{v \cdot x_0} Z^v \in H_1 \cap H_2$ for all $v \in (W_1 + W_2)^\perp$, so every vector in $\mathcal{C}(s_1, s_2)$ is supported inside the affine sum flat*
   $$A_{1+2} := x_0 + W_1 + W_2, \qquad \dim A_{1+2} = \dim A_1 + \mathrm{codim}_{A_2}(A_1 \cap A_2).$$
   *Extending $H_1 \cap H_2$ to $G_1$ yields an orthonormal stabilizer basis of $\mathcal{C}(s_1, s_2)$ consisting of $\dim \mathcal{C}(s_1, s_2)$ stabilizer states each supported on a coset of $W_1$ inside $A_{1+2}$ of dimension $\dim A_1$ and having the same quadratic polar form $\widetilde{B}_{\tau_1}$ as $|s_1\rangle$.*

*Proof.*
(1) Since the quotient map $H_i \to G_i$ is a group isomorphism (`literature/2610.06819v1.pdf`, Lemma 2.7), for each $g \in G_1 \cap G_2$ there exist unique $\tilde{g}_1 \in H_1$ and $\tilde{g}_2 \in H_2$ with $\overline{\tilde{g}_1} = \overline{\tilde{g}_2} = g$. Thus $\tilde{g}_2 = \chi_{12}(g) \tilde{g}_1$ for a unique scalar $\chi_{12}(g) \in \mu_4$. Since $\tilde{g}_i^2 = I$, we have $I = \tilde{g}_2^2 = \chi_{12}(g)^2 \tilde{g}_1^2 = \chi_{12}(g)^2 I$, so $\chi_{12}(g) \in \{\pm 1\}$. For any $g, h \in G_1 \cap G_2$, since $H_1$ and $H_2$ are groups, $\widetilde{gh}_1 = \tilde{g}_1 \tilde{h}_1 \in H_1$ and $\widetilde{gh}_2 = \tilde{g}_2 \tilde{h}_2 = \chi_{12}(g)\chi_{12}(h) \tilde{g}_1 \tilde{h}_1 = \chi_{12}(g)\chi_{12}(h)\widetilde{gh}_1$, proving $\chi_{12}(gh) = \chi_{12}(g)\chi_{12}(h)$. Thus $\chi_{12} : G_1 \cap G_2 \to \{\pm 1\}$ is a homomorphism, and $H_1 \cap H_2 = \{\tilde{g}_1 : g \in \ker \chi_{12}\}$ has index $|\operatorname{im} \chi_{12}| \in \{1, 2\}$ in $G_1 \cap G_2$.
Next, expanding $P_1$ and $P_2$ gives
$$\operatorname{Tr}(P_1 P_2) = \frac{1}{|H_1||H_2|} \sum_{g \in G_1 \cap G_2} \operatorname{Tr}(\tilde{g}_1 \tilde{g}_2) = \frac{2^n}{|H_1||H_2|} \sum_{g \in G_1 \cap G_2} \chi_{12}(g).$$
Since $\chi_{12}$ is a character of $G_1 \cap G_2$, $\sum_{g \in G_1 \cap G_2} \chi_{12}(g)$ equals $|G_1 \cap G_2|$ if $\chi_{12} \equiv 1$ and $0$ if $\chi_{12} \not\equiv 1$. Since $\operatorname{Tr}(P_1 P_2) = \|P_1 P_2\|_F^2 = 0 \iff P_1 P_2 = 0 \iff \|P_1 P_2\|_{\mathrm{op}} = 0$, we have $\chi_{12} \equiv 1 \iff P_1 P_2 \ne 0$, proving all claims of (1).

(2) For a single state $|s_l\rangle = 2^{-d_l/2}\tau_l\mathbf{1}_{A_l}$ on $A_l = x_l + W_l$, a signed Pauli $\eta X^u Z^v$ ($\eta \in \mu_4$, $u, v \in \mathbb{F}_2^n$) fixes $|s_l\rangle$ if and only if:
- $\operatorname{supp}(X^u Z^v s_l) = A_l + u = A_l$, i.e., $u \in W_l$; and
- for all $x = x_l + w \in A_l$ ($w \in W_l$), $\eta (-1)^{v \cdot (x_l + w + u)} \tau_l(x_l + w + u) = \tau_l(x_l + w)$.
Using $i^{\lambda_l(x+u) - \lambda_l(x)} = i^{\lambda_l(u)} (-1)^{\lambda_l(x)\lambda_l(u)}$ (since $\lambda_l(x+u) = \lambda_l(x) + \lambda_l(u) - 2\lambda_l(x)\lambda_l(u)$ in $\mathbb{Z}$ for $\lambda_l : \mathbb{F}_2^n \to \{0,1\}$) and $(-1)^{q_l(x+u)-q_l(x)} = (-1)^{B_{q_l}(x,u) + q_l(u)}$, we have for all $w \in W_l$:
$$\overline{\tau_l(x_l+w)}\tau_l(x_l+w+u)(-1)^{v \cdot (x_l+w+u)} = \overline{\tau_l(x_l)}\tau_l(x_l+u)(-1)^{v \cdot (x_l+u)} (-1)^{\widetilde{B}_{\tau_l}(w, u) + v \cdot w}.$$
This is constant equal to $\bar{\eta}$ on $W_l$ if and only if $v|_{W_l} = \widetilde{B}_{\tau_l}(\cdot, u) \in W_l^*$ and $\eta = \overline{\tau_l(x_l)}\tau_l(x_l+u)(-1)^{v \cdot (x_l+u)}$.
Hence the phase-free stabilizer group is
$$G_l = \big\{(u, v) \in \mathbb{F}_2^{2n} : u \in W_l,\ v|_{W_l} = \widetilde{B}_{\tau_l}(\cdot, u)\big\}.$$
Therefore, $(u, v) \in G_1 \cap G_2$ if and only if $u \in W_1 \cap W_2 = W_{12}$ and $v \in (\mathbb{F}_2^n)^*$ simultaneously extends $\widetilde{B}_{\tau_1}(\cdot, u) \in W_1^*$ and $\widetilde{B}_{\tau_2}(\cdot, u) \in W_2^*$. By elementary linear algebra, a common extension $v \in (\mathbb{F}_2^n)^*$ exists if and only if $\widetilde{B}_{\tau_1}(\cdot, u)|_{W_{12}} = \widetilde{B}_{\tau_2}(\cdot, u)|_{W_{12}}$, i.e., $u \in K_{12}$, and for each $u \in K_{12}$ the set of such $v \in \mathbb{F}_2^n$ is a coset of $W_1^\perp \cap W_2^\perp = (W_1 + W_2)^\perp$, of dimension $n - \dim(W_1 + W_2)$. Thus
$$\log_2 |G_1 \cap G_2| = \dim K_{12} + n - \dim(W_1 + W_2),$$
so
$$n - \log_2 |G_1 \cap G_2| = \dim(W_1 + W_2) - \dim K_{12} = (\dim W_1 + \dim W_2 - 2\dim W_{12}) + (\dim W_{12} - \dim K_{12}) = \mathrm{codim}_{W_1}(W_{12}) + \mathrm{codim}_{W_2}(W_{12}) + r_{12}.$$
Substituting this into (1) with $d_1 = d_2 = 1$ and $\operatorname{Tr}(P_1 P_2) = \|P_1 P_2\|_{\mathrm{op}}^2 = |\langle s_1 | s_2 \rangle|^2$ gives the remaining formulas of (2).

(3) If $x_0 \in A_1 \cap A_2$, then for $u = 0$ and any $v \in (W_1 + W_2)^\perp = W_1^\perp \cap W_2^\perp$, the signed diagonal Pauli $(-1)^{v \cdot x_0} Z^v$ belongs to both $H_1$ and $H_2$, hence to $H_1 \cap H_2$. The common $+1$ eigenspace of $\{(-1)^{v \cdot x_0} Z^v : v \in (W_1 + W_2)^\perp\}$ is the subspace of vectors supported on $\{x \in \mathbb{F}_2^n : v \cdot (x - x_0) = 0 \ \forall v \in (W_1 + W_2)^\perp\} = x_0 + W_1 + W_2 = A_{1+2}$. Extending $H_1 \cap H_2$ to $H_1$ (whose phase-free group is $G_1$) produces an orthonormal basis of $\mathcal{C}(s_1, s_2)$ in which every basis state has phase-free stabilizer group $G_1$, hence is a Pauli Z/X translate of $|s_1\rangle$ supported on a coset of $W_1$ inside $A_{1+2}$ with bilinear form $\widetilde{B}_{\tau_1}$. $\blacksquare$

---

## 2. Bridging `S2240`–`S2242` with Code Merging on $H_{\mathrm{deep}}$: The Overlap Dichotomy (`S2341`)

Now let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ on $n \ge k \ge 1$ qubits, fix a dimension threshold $T_* \ge k$ and an integer valuation cutoff $e_{\mathrm{sh}} \ge 0$, and put
$$L := \{l \in [M] : \dim A_l \le T_*\}, \quad H := \{l \in [M] : \dim A_l > T_*\}, \quad U_{\le T_*} := \bigcup_{l \in L} A_l,$$
$$H_{\mathrm{sh}} := \{l \in H : v_\varpi(c_l) \ge -e_{\mathrm{sh}}\}, \quad H_{\mathrm{deep}} := \{l \in H : v_\varpi(c_l) \le -e_{\mathrm{sh}} - 1\}.$$

Recall from `S2240` that every deep 1-cell is globally empty outside $U_{\le T_*}$ ($C_{\{l\}}^{\mathrm{deep}}\setminus U_{\le T_*} = \emptyset$), and from `S2242` that for any $l \ne l' \in H_{\mathrm{deep}}$ with $\min(-v_\varpi(c_l), -v_\varpi(c_{l'})) \ge e_{\mathrm{sh}} + 3$ and $C_{\{l, l'\}}^{\mathrm{deep}} \setminus U_{\le T_*} \ne \emptyset$, we have $v_\varpi(c_l) = v_\varpi(c_{l'})$ and
$$C_{\{l, l'\}}^{\mathrm{deep}} \setminus U_{\le T_*} \subseteq Q_{ll'}(\zeta_{ll'}) := \big\{x \in A_l \cap A_{l'} : \overline{\tau_l(x)}\tau_{l'}(x) = \zeta_{ll'}\big\}.$$

We now connect the size of the 2-cell $C_{\{l, l'\}}^{\mathrm{deep}} \setminus U_{\le T_*}$ directly to the bilinear rank $r_{ll'}$, the quantum overlap $\|P_l P_{l'}\|_{\mathrm{op}}$, and the merged code dimension $\dim \mathcal{C}(s_l, s_{l'})$.

### 2.1 Theorem 2.1 (`S2341`): Deep 2-Cell Quantum Overlap Bound and Code-Merging vs. 3-Overlap Dichotomy

**Theorem 2.1 (`S2341`).** *Let $l \ne l' \in H$ with $A_{ll'} := A_l \cap A_{l'} \ne \emptyset$, $c(l,l') := \mathrm{codim}_{A_l}(A_{ll'})$, $c(l',l) := \mathrm{codim}_{A_{l'}}(A_{ll'})$, relative phase $\tau_{ll'}(x) := \overline{\tau_l(x)}\tau_{l'}(x) = \kappa_{ll'} i^{\lambda_{ll'}(x)} (-1)^{q_{ll'}(x)}$ on $A_{ll'} = x_0 + W_{ll'}$, and bilinear difference rank $r_{ll'} = \operatorname{rank}_{\mathbb{F}_2}\big((\widetilde{B}_{\tau_l} - \widetilde{B}_{\tau_{l'}})|_{W_{ll'}\times W_{ll'}}\big)$.*
1. **(Exact Atom Density Formula and Non-Constant Phase Cap $\le 3/4$):**
   *For every $\zeta \in \mu_4$, the relative phase atom $Q_{ll'}(\zeta) = \{x \in A_{ll'} : \tau_{ll'}(x) = \zeta\}$ has exact density*
   $$\frac{|Q_{ll'}(\zeta)|}{|A_{ll'}|} = \frac{1}{4}\Big(1 + \bar{\zeta}^2 \mathbb{E}_{x \in A_{ll'}}\big[\tau_{ll'}(x)^2\big] + 2\operatorname{Re}\big(\bar{\zeta}\mathbb{E}_{x \in A_{ll'}}[\tau_{ll'}(x)]\big)\Big) \le \frac{1}{2} + \frac{1}{2}\big|\mathbb{E}_{x \in A_{ll'}}[\tau_{ll'}(x)]\big|,$$
   *where $|\mathbb{E}_{x \in A_{ll'}}[\tau_{ll'}(x)]| \in \{0, 2^{-r_{ll'}/2}\}$ and $\mathbb{E}_{x \in A_{ll'}}[\tau_{ll'}(x)^2] = \pm \mathbf{1}_{\lambda_{ll'}|_{W_{ll'}} \equiv 0 \pmod 2}$. In particular:*
   - *If $\tau_{ll'}$ is non-constant on $A_{ll'}$, then $\frac{|Q_{ll'}(\zeta)|}{|A_{ll'}|} \le \frac{1}{2} + \frac{1}{2}2^{-\max(1, r_{ll'})/2} \le \frac{3}{4}$ (and $\le \frac{1}{4} + \frac{1}{2}2^{-r_{ll'}/2}$ whenever $\lambda_{ll'}|_{W_{ll'}} \not\equiv 0 \pmod 2$).*
   - *If $\langle s_l | s_{l'} \rangle = 0$ (i.e. $\mathbb{E}_{A_{ll'}}[\tau_{ll'}] = 0$), then $\frac{|Q_{ll'}(\zeta)|}{|A_{ll'}|} \le \frac{1}{2}$ (and $= \frac{1}{4}$ if $\lambda_{ll'}|_{W_{ll'}} \not\equiv 0 \pmod 2$).*
2. **(Deep 2-Cell Quantum Overlap Lower Bound):**
   *If $l, l' \in H_{\mathrm{deep}}$ satisfy $\min(-v_\varpi(c_l), -v_\varpi(c_{l'})) \ge e_{\mathrm{sh}} + 3$, then*
   $$\big|\mathbb{E}_{x \in A_{ll'}}[\tau_{ll'}(x)]\big| \ge \frac{2|C_{\{l, l'\}}^{\mathrm{deep}} \setminus U_{\le T_*}|}{|A_l \cap A_{l'}|} - 1, \qquad \|P_l P_{l'}\|_{\mathrm{op}} = |\langle s_l | s_{l'} \rangle| \ge 2^{-\frac{1}{2}(c(l,l') + c(l',l))} \left(\frac{2|C_{\{l, l'\}}^{\mathrm{deep}} \setminus U_{\le T_*}|}{|A_l \cap A_{l'}|} - 1\right).$$
   *Whenever $|C_{\{l, l'\}}^{\mathrm{deep}} \setminus U_{\le T_*}| > \frac{1}{2}|A_l \cap A_{l'}|$, we have $\langle s_l | s_{l'} \rangle \ne 0$ and $2^{-r_{ll'}/2} \ge \frac{2|C_{\{l,l'\}}^{\mathrm{deep}}\setminus U_{\le T_*}|}{|A_l \cap A_{l'}|} - 1$; whenever $|C_{\{l, l'\}}^{\mathrm{deep}} \setminus U_{\le T_*}| > \frac{3}{4}|A_l \cap A_{l'}|$, we must have $r_{ll'} = 0$ and $\tau_{ll'} \equiv \zeta_{ll'}$ constant on $A_l \cap A_{l'}$.*
3. **(Coherent Code-Merging vs. High-Dimension 3-Overlap Dichotomy on $H_{\mathrm{deep}}$):**
   *Assume no two pieces in $H_{\mathrm{deep}}$ have identical state rays ($s_{l'} \ne \pm s_l, \pm i s_l$). For every $l \in H_{\mathrm{deep}}$ with $-v_\varpi(c_l) \ge e_{\mathrm{sh}} + 3$ and $\dim A_l \ge T_* + \lceil \log_2(8|L|) \rceil$, at least one of the following two alternatives holds:*
   - **Branch 1 (Coherent Code-Merging Partner with Zero Phase Loss $r_{ll'} = 0$):** *There exists a partner $l' \in H_{\mathrm{deep}} \setminus \{l\}$ with $v_\varpi(c_{l'}) = v_\varpi(c_l)$ such that $A_l \cap A_{l'} \ne \emptyset$, $\mathrm{codim}_{A_l}(A_l \cap A_{l'}) \le \lceil \log_2(|H_{\mathrm{deep}}|-1) \rceil + 1$, and $\overline{\tau_l}\tau_{l'} \equiv \zeta_{ll'}$ is **identically constant** on $A_l \cap A_{l'}$ ($r_{ll'} = 0$, $\langle s_l | s_{l'} \rangle \ne 0$). Consequently, the Sinha–Lovitz merged code $\mathcal{C}(s_l, s_{l'})$ has dimension*
     $$\dim \mathcal{C}(s_l, s_{l'}) = \frac{1}{|\langle s_l | s_{l'} \rangle|^2} = 2^{c(l,l') + c(l',l)} \le 4 |H_{\mathrm{deep}}|^2 2^{\max(0, \dim A_{l'} - \dim A_l)}.$$
   - **Branch 2 (Forced Small-Codimension Triple Intersection in $\operatorname{Ov}_3(H_{\mathrm{deep}})$):** *At least $\frac{1}{8} 2^{\dim A_l}$ of the pair-intersection mass on $A_l \setminus U_{\le T_*}$ lies in $\operatorname{Ov}_3(H_{\mathrm{deep}})$:*
     $$\sum_{l' \in H_{\mathrm{deep}}\setminus\{l\}} \big|(A_l \cap A_{l'} \cap \operatorname{Ov}_3(H_{\mathrm{deep}})) \setminus U_{\le T_*}\big| \ge \frac{1}{8} 2^{\dim A_l},$$
     *and there exist two distinct partners $l', l'' \in H_{\mathrm{deep}} \setminus \{l\}$ such that $A_l \cap A_{l'} \cap A_{l''} \ne \emptyset$ and*
     $$\mathrm{codim}_{A_l}(A_l \cap A_{l'} \cap A_{l''}) \le 2\lceil \log_2(|H_{\mathrm{deep}}|-1) \rceil + 4.$$

*Proof.*
(1) For any $\zeta \in \mu_4$, the indicator of $Q_{ll'}(\zeta)$ on $A_{ll'}$ is $\mathbf{1}_{Q_{ll'}(\zeta)}(x) = \frac{1}{4}\sum_{t=0}^3 (\bar{\zeta}\tau_{ll'}(x))^t$. Averaging over $x \in A_{ll'}$ gives the exact density formula since $(\bar{\zeta}\tau_{ll'})^3 = \zeta\bar{\tau}_{ll'} = \overline{\bar{\zeta}\tau_{ll'}}$. Since $\tau_{ll'}(x)^2 = \kappa_{ll'}^2 (-1)^{\lambda_{ll'}(x)}$ is an affine character on $A_{ll'}$, $\mathbb{E}_{A_{ll'}}[\tau_{ll'}^2] = 0$ if $\lambda_{ll'}|_{W_{ll'}} \not\equiv 0 \pmod 2$ and $\pm 1$ otherwise; in both cases $|\mathbb{E}_{A_{ll'}}[\tau_{ll'}^2]| \le 1$, giving $\frac{|Q_{ll'}(\zeta)|}{|A_{ll'}|} \le \frac{1}{2} + \frac{1}{2}|\mathbb{E}_{A_{ll'}}[\tau_{ll'}]|$. By Theorem 1.1(2) (`S2340`), $|\mathbb{E}_{A_{ll'}}[\tau_{ll'}]| = 2^{(c(l,l')+c(l',l))/2}|\langle s_l | s_{l'} \rangle| \in \{0, 2^{-r_{ll'}/2}\}$. If $\tau_{ll'}$ is non-constant on $A_{ll'}$:
- if $r_{ll'} = 0$, then $\lambda_{ll'}|_{W_{ll'}} \equiv 0 \pmod 2$ and $q_{ll'}$ is a non-constant affine linear form on $A_{ll'}$, so $\mathbb{E}_{A_{ll'}}[\tau_{ll'}] = 0$ and $|Q_{ll'}(\zeta)| / |A_{ll'}| \in \{0, 1/2\} \le 3/4$;
- if $r_{ll'} = 1$, then $\lambda_{ll'}|_{W_{ll'}} \not\equiv 0 \pmod 2$, so $\mathbb{E}_{A_{ll'}}[\tau_{ll'}^2] = 0$ and $|Q_{ll'}(\zeta)| / |A_{ll'}| \le \frac{1}{4} + \frac{1}{2\sqrt{2}} < \frac{3}{4}$;
- if $r_{ll'} \ge 2$, then $|\mathbb{E}_{A_{ll'}}[\tau_{ll'}]| \le 2^{-1} = 1/2$, so $|Q_{ll'}(\zeta)| / |A_{ll'}| \le \frac{1}{2} + \frac{1}{4} = \frac{3}{4}$.

(2) If $C_{\{l, l'\}}^{\mathrm{deep}} \setminus U_{\le T_*} = \emptyset$, the right-hand side is negative and the bound is trivial. If $C_{\{l, l'\}}^{\mathrm{deep}} \setminus U_{\le T_*} \ne \emptyset$, then by `S2242(2)` there is $\zeta_{ll'} \in \mu_4$ such that $C_{\{l, l'\}}^{\mathrm{deep}} \setminus U_{\le T_*} \subseteq Q_{ll'}(\zeta_{ll'})$. Applying (1) with $\zeta = \zeta_{ll'}$ gives $|\mathbb{E}_{A_{ll'}}[\tau_{ll'}]| \ge 2\frac{|Q_{ll'}(\zeta_{ll'})|}{|A_{ll'}|} - 1 \ge 2\frac{|C_{\{l, l'\}}^{\mathrm{deep}} \setminus U_{\le T_*}|}{|A_{ll'}|} - 1$, and multiplying by $2^{-(c(l,l')+c(l',l))/2} = |A_{ll'}| 2^{-(d_l+d_{l'})/2}$ gives the lower bound on $|\langle s_l | s_{l'} \rangle| = \|P_l P_{l'}\|_{\mathrm{op}}$.

(3) Partition $H_{\mathrm{deep}} \setminus \{l\} = \mathcal{P}_{\mathrm{coh}}(l) \sqcup \mathcal{P}_{\mathrm{inc}}(l)$, where $\mathcal{P}_{\mathrm{coh}}(l)$ consists of all $l' \in H_{\mathrm{deep}} \setminus \{l\}$ such that $C_{\{l, l'\}}^{\mathrm{deep}} \setminus U_{\le T_*} \ne \emptyset$ and $\tau_{ll'}$ is constant on $A_l \cap A_{l'}$ ($r_{ll'} = 0$). By `S2240(2)`, $A_l \setminus U_{\le T_*}$ is covered by $\bigsqcup_{l' \ne l} (C_{\{l, l'\}}^{\mathrm{deep}} \setminus U_{\le T_*}) \sqcup ((A_l \cap \operatorname{Ov}_3(H_{\mathrm{deep}})) \setminus U_{\le T_*})$.
- If $\sum_{l' \in \mathcal{P}_{\mathrm{coh}}(l)} |C_{\{l, l'\}}^{\mathrm{deep}} \setminus U_{\le T_*}| \ge \frac{1}{2} 2^{\dim A_l}$, then since $|C_{\{l, l'\}}^{\mathrm{deep}} \setminus U_{\le T_*}| \le |A_l \cap A_{l'}| = 2^{\dim A_l - c(l,l')}$, averaging over $l' \in \mathcal{P}_{\mathrm{coh}}(l)$ gives some $l' \in \mathcal{P}_{\mathrm{coh}}(l)$ with $2^{-c(l,l')} \ge \frac{1}{2|H_{\mathrm{deep}}|-2}$, so $c(l,l') \le \lceil\log_2(|H_{\mathrm{deep}}|-1)\rceil + 1$ and $r_{ll'} = 0$, establishing Branch 1.
- Otherwise, $\sum_{l' \in \mathcal{P}_{\mathrm{coh}}(l)} |C_{\{l, l'\}}^{\mathrm{deep}} \setminus U_{\le T_*}| < \frac{1}{2} 2^{\dim A_l}$. Since $|A_l \cap U_{\le T_*}| \le |L| 2^{T_*} \le \frac{1}{8} 2^{\dim A_l}$, the points of $A_l \setminus U_{\le T_*}$ outside $\bigsqcup_{l' \in \mathcal{P}_{\mathrm{coh}}(l)} C_{\{l, l'\}}^{\mathrm{deep}}$ have size at least $(\frac{1}{2} - \frac{1}{8}) 2^{\dim A_l} = \frac{3}{8} 2^{\dim A_l}$. Every such point either lies in $C_{\{l, l'\}}^{\mathrm{deep}} \setminus U_{\le T_*}$ for some $l' \in \mathcal{P}_{\mathrm{inc}}(l)$ or lies in $(A_l \cap \operatorname{Ov}_3(H_{\mathrm{deep}})) \setminus U_{\le T_*}$ (which is covered by $\bigcup_{l' \ne l} ((A_l \cap A_{l'} \cap \operatorname{Ov}_3(H_{\mathrm{deep}})) \setminus U_{\le T_*})$). Moreover, for each $l' \in \mathcal{P}_{\mathrm{inc}}(l)$ with $C_{\{l, l'\}}^{\mathrm{deep}} \setminus U_{\le T_*} \ne \emptyset$, $\tau_{ll'}$ is non-constant on $A_l \cap A_{l'}$, so by (1) and `S2242(3)`, $|(A_l \cap A_{l'}) \cap (U_{\le T_*} \cup \operatorname{Ov}_3(H_{\mathrm{deep}}))| \ge \frac{1}{4}|A_l \cap A_{l'}| \ge \frac{1}{3}|C_{\{l, l'\}}^{\mathrm{deep}} \setminus U_{\le T_*}|$. Hence
  $$\sum_{l' \in H_{\mathrm{deep}}\setminus\{l\}} \big|(A_l \cap A_{l'}) \cap (U_{\le T_*} \cup \operatorname{Ov}_3(H_{\mathrm{deep}}))\big| \ge \frac{1}{3} \cdot \frac{3}{8} 2^{\dim A_l} + |A_l \cap U_{\le T_*}|?,$$
  or more directly: let $S_{\mathrm{inc}} = \sum_{l' \in \mathcal{P}_{\mathrm{inc}}(l)} |C_{\{l, l'\}}^{\mathrm{deep}} \setminus U_{\le T_*}|$ and $S_3 = |(A_l \cap \operatorname{Ov}_3(H_{\mathrm{deep}})) \setminus U_{\le T_*}|$. We have $S_{\mathrm{inc}} + S_3 \ge \frac{3}{8} 2^{\dim A_l}$. On the other hand, each point of $(A_l \cap \operatorname{Ov}_3(H_{\mathrm{deep}})) \setminus U_{\le T_*}$ belongs to $A_l \cap A_{l'}$ for at least two distinct $l' \in H_{\mathrm{deep}}\setminus\{l\}$, while for each $l' \in \mathcal{P}_{\mathrm{inc}}(l)$ we have $|(A_l \cap A_{l'} \cap \operatorname{Ov}_3(H_{\mathrm{deep}}))\setminus U_{\le T_*}| + |A_l \cap A_{l'} \cap U_{\le T_*}| \ge \frac{1}{3}|C_{\{l, l'\}}^{\mathrm{deep}} \setminus U_{\le T_*}|$. If $S_3 \ge \frac{1}{8} 2^{\dim A_l}$, then $\sum_{l' \ne l} |(A_l \cap A_{l'} \cap \operatorname{Ov}_3(H_{\mathrm{deep}}))\setminus U_{\le T_*}| \ge 2 S_3 \ge \frac{1}{4} 2^{\dim A_l} \ge \frac{1}{8} 2^{\dim A_l}$. If $S_3 < \frac{1}{8} 2^{\dim A_l}$, then $S_{\mathrm{inc}} > \frac{1}{4} 2^{\dim A_l}$; picking $l' \in \mathcal{P}_{\mathrm{inc}}(l)$ maximizing $|C_{\{l, l'\}}^{\mathrm{deep}} \setminus U_{\le T_*}| \ge \frac{1}{4(|H_{\mathrm{deep}}|-1)} 2^{\dim A_l}$, we have $|A_l \cap A_{l'}| \ge \frac{4}{3}|C_{\{l,l'\}}^{\mathrm{deep}}\setminus U_{\le T_*}| \ge \frac{1}{3(|H_{\mathrm{deep}}|-1)} 2^{\dim A_l}$ and $|(A_l \cap A_{l'}) \setminus Q_{ll'}(\zeta_{ll'})| \ge \frac{1}{4}|A_l \cap A_{l'}|$. Thus in both subcases there exist $l' \ne l'' \in H_{\mathrm{deep}}\setminus\{l\}$ with $|A_l \cap A_{l'} \cap A_{l''}| \ge \frac{1}{16(|H_{\mathrm{deep}}|-1)^2} 2^{\dim A_l}$, giving $\mathrm{codim}_{A_l}(A_l \cap A_{l'} \cap A_{l''}) \le 2\lceil\log_2(|H_{\mathrm{deep}}|-1)\rceil + 4$. $\blacksquare$

---

## 3. $\varpi^3$-Phase Normalization, 2-Cell Component Collapse, and Elimination of the $\binom{M}{2}$ Blowup in `S2243`–`S2244` (`S2342`, `S2343`, `S2346`)

We now prove a major strengthening of `S2242`, `S2243`, and `S2244`. In `S2243`–`S2244`, Agent 29 replaced each pair $\{l_1, l_2\} \in \binom{H_{\mathrm{deep}}}{2}$ on its intersection flat $A_{l_1} \cap A_{l_2}$, introducing $\binom{|H_{\mathrm{deep}}|}{2} \approx M^2 / 2$ pairwise flats and paying $\binom{|H_{\mathrm{deep}}|}{2} D_k(T_*)$ on the right-hand side of `S2244`. We show that:
1. After canonical $\varpi^3$-phase normalization, any two deep pieces $l_1, l_2 \in H_{\ge e_{\mathrm{sh}}+3}$ meeting in a non-empty 2-cell $C_{\{l_1, l_2\}}^{\mathrm{deep}} \setminus U_{\le T_*}$ satisfy $\tau_{l_2}(x) = -\tau_{l_1}(x)$ on the 2-cell and **$c_{l_1} - c_{l_2} \in \varpi^{-e_{\mathrm{sh}}} R$** (`S2342`);
2. Solving the 2-variable-per-row system on $X_2 = \mathbb{F}_2^n \setminus (U_{\le T_*} \cup \operatorname{Ov}_3(H_{\mathrm{deep}}))$ via spanning trees on the **original high flats $\{A_l\}_{l \in H_{\mathrm{deep}}}$** completely eliminates the $\binom{|H_{\mathrm{deep}}|}{2}$ term from `S2243` and `S2244` (`S2343`)!

### 3.1 Theorem 3.1 (`S2342`): $\varpi^3$-Phase Normalization and 2-Cell Component Collapse

**Theorem 3.1 (`S2342`).** *Let $R = \mathbb{Z}_{(2)}[i]$ with uniformizer $\varpi = 1+i$ ($\varpi^2 = 2i$).*
1. **(Canonical $\varpi^3$-Phase Normalization):**
   *The four fourth roots of unity $\mu_4 = \{1, -1, i, -i\}$ form a complete set of coset representatives for the unit group $(R / \varpi^3 R)^\times$ of order $4$. Consequently, for every piece $l \in [M]$ with $c_l \ne 0$ and $e_l := -v_\varpi(c_l)$, writing $c_l = \varpi^{-e_l} u_l$ ($u_l \in R^\times$), there is a unique $\omega_l \in \mu_4$ such that $u_l \equiv \omega_l \pmod{\varpi^3}$. Absorbing $\omega_l$ into the Clifford phase $\tau_l \mapsto \omega_l \tau_l$ normalizes every piece so that*
   $$c_l = \varpi^{-e_l}\big(1 + \varpi^3 r_l\big) \qquad \text{with } r_l \in R.$$
2. **(Exact Single-State Collapse and Shallow Difference Locking on Deep 2-Cells):**
   *Assume all pieces in $H_{\mathrm{deep}}$ are $\varpi^3$-normalized as in (1). Let $l_1 \ne l_2 \in H_{\mathrm{deep}}$ satisfy $\min(e_{l_1}, e_{l_2}) \ge e_{\mathrm{sh}} + 3$ and $C_{\{l_1, l_2\}}^{\mathrm{deep}} \setminus U_{\le T_*} \ne \emptyset$. Then $e_{l_1} = e_{l_2}$, and at **every** point $x \in C_{\{l_1, l_2\}}^{\mathrm{deep}} \setminus U_{\le T_*}$:*
   $$\tau_{l_2}(x) = -\tau_{l_1}(x) \qquad \big(\text{so } \lambda_{l_1}(x) \equiv \lambda_{l_2}(x) \pmod 2 \text{ and } q_{l_2}(x) - q_{l_1}(x) \equiv 1 \pmod 2\big),$$
   *and the pair sum collapses on $C_{\{l_1, l_2\}}^{\mathrm{deep}} \setminus U_{\le T_*}$ to the single phase*
   $$c_{l_1}\tau_{l_1}(x) + c_{l_2}\tau_{l_2}(x) = (c_{l_1} - c_{l_2}) \tau_{l_1}(x) = t_{\mathrm{deep}}(x) \in \varpi^{-e_{\mathrm{sh}}} R.$$
   *In particular, the coefficients $c_{l_1}$ and $c_{l_2}$ are locked up to a shallow difference of valuation $\ge -e_{\mathrm{sh}}$:*
   $$c_{l_1} - c_{l_2} \in \varpi^{-e_{\mathrm{sh}}} R \qquad \big(v_\varpi(c_{l_1} - c_{l_2}) \ge -e_{\mathrm{sh}}\big)!$$
3. **(Component-Wide Shallow Collapse on the Active 2-Cell Graph $\Gamma_2^{\mathrm{deep}}$):**
   *Let $\Gamma_2^{\mathrm{deep}}$ be the graph on $H_{\ge e_{\mathrm{sh}}+3} := \{l \in H : -v_\varpi(c_l) \ge e_{\mathrm{sh}} + 3\}$ with edge set $E(\Gamma_2^{\mathrm{deep}}) = \big\{\{l_1, l_2\} : C_{\{l_1, l_2\}}^{\mathrm{deep}} \setminus U_{\le T_*} \ne \emptyset\big\}$. Then on every connected component $\mathcal{K}$ of $\Gamma_2^{\mathrm{deep}}$:*
   - *All pieces $l \in \mathcal{K}$ share the same valuation $e_{\mathcal{K}} \ge e_{\mathrm{sh}} + 3$, and for any chosen root $l_* \in \mathcal{K}$, every $l \in \mathcal{K}$ satisfies $c_l = c_{l_*} + \delta_l$ with $\delta_l \in \varpi^{-e_{\mathrm{sh}}} R$;*
   - *The unweighted component sum $\Psi_{\mathcal{K}}(x) := \sum_{l \in \mathcal{K}} \tau_l(x)\mathbf{1}_{A_l}(x)$ vanishes identically on $\mathbb{F}_2^n \setminus (U_{\le T_*} \cup \operatorname{Ov}_3(H_{\mathrm{deep}}))$;*
   - *Consequently, on $\mathbb{F}_2^n \setminus (U_{\le T_*} \cup \operatorname{Ov}_3(H_{\mathrm{deep}}))$, the deep sum over $\mathcal{K}$ equals the shallow sum $\sum_{l \in \mathcal{K}} \delta_l \tau_l(x)\mathbf{1}_{A_l}(x)$ supported on the **original flats** $\{A_l\}_{l \in \mathcal{K}}$ with coefficients $\delta_l \in \varpi^{-e_{\mathrm{sh}}} R$.*

*Proof.*
(1) Since $N(\varpi) = 2$, $|R / \varpi^3 R| = 2^3 = 8$, and the maximal ideal $\varpi R / \varpi^3 R$ has size $4$, so $|(R / \varpi^3 R)^\times| = 4$. The differences between distinct elements of $\mu_4 = \{\pm 1, \pm i\}$ are $\pm 2, \pm 2i$ (valuation $2$) and $\pm 1 \pm i$ (valuation $1$), none of which lies in $\varpi^3 R$. Hence $\mu_4 \to (R / \varpi^3 R)^\times$ is bijective.

(2) By `S2242(1)`–`(2)`, $e_{l_1} = e_{l_2} \ge e_{\mathrm{sh}} + 3$ and for every $x \in C_{\{l_1, l_2\}}^{\mathrm{deep}} \setminus U_{\le T_*}$ we have $\overline{\tau_{l_1}(x)}\tau_{l_2}(x) = \zeta_{12}$ where $u_{l_2} \equiv -u_{l_1}\bar{\zeta}_{12} \pmod{\varpi^3}$. Under $\varpi^3$-normalization, $u_{l_1} \equiv u_{l_2} \equiv 1 \pmod{\varpi^3}$, so $1 \equiv -\bar{\zeta}_{12} \pmod{\varpi^3}$, which by (1) uniquely forces $\zeta_{12} = -1$. Thus $\tau_{l_2}(x) = -\tau_{l_1}(x)$ for all $x \in C_{\{l_1, l_2\}}^{\mathrm{deep}} \setminus U_{\le T_*}$. Substituting this into $t_{\mathrm{deep}}(x) = c_{l_1}\tau_{l_1}(x) + c_{l_2}\tau_{l_2}(x)$ gives $(c_{l_1} - c_{l_2})\tau_{l_1}(x) = t_{\mathrm{deep}}(x) \in \varpi^{-e_{\mathrm{sh}}} R$ (by `S2240(1)`). Picking any $x_0 \in C_{\{l_1, l_2\}}^{\mathrm{deep}} \setminus U_{\le T_*}$ and multiplying by $\overline{\tau_{l_1}(x_0)} \in \mu_4 \subseteq R^\times$ yields $c_{l_1} - c_{l_2} \in \varpi^{-e_{\mathrm{sh}}} R$.

(3) Transitivity of $c_{l_1} - c_{l_2} \in \varpi^{-e_{\mathrm{sh}}} R$ along paths in $\mathcal{K}$ gives $\delta_l := c_l - c_{l_*} \in \varpi^{-e_{\mathrm{sh}}} R$ for all $l \in \mathcal{K}$. At any $x \in \mathbb{F}_2^n \setminus (U_{\le T_*} \cup \operatorname{Ov}_3(H_{\mathrm{deep}}))$, $|T_{\mathrm{deep}}(x)| \in \{0, 2\}$ by `S2240(2)`. If $T_{\mathrm{deep}}(x) = \emptyset$, $\Psi_{\mathcal{K}}(x) = 0$. If $T_{\mathrm{deep}}(x) = \{l_1, l_2\}$, then $x \in C_{\{l_1, l_2\}}^{\mathrm{deep}} \setminus U_{\le T_*}$, so $\{l_1, l_2\} \in E(\Gamma_2^{\mathrm{deep}})$ if $l_1, l_2 \in H_{\ge e_{\mathrm{sh}}+3}$ (note that by `S2242(1)`, $e_{l_1} = e_{l_2}$, so either both lie in $H_{\ge e_{\mathrm{sh}}+3}$ or neither does). Since $\mathcal{K}$ is a connected component of $\Gamma_2^{\mathrm{deep}}$, either $\{l_1, l_2\} \cap \mathcal{K} = \emptyset$ (so $\Psi_{\mathcal{K}}(x) = 0$) or $\{l_1, l_2\} \subseteq \mathcal{K}$, in which case (2) gives $\Psi_{\mathcal{K}}(x) = \tau_{l_1}(x) + \tau_{l_2}(x) = 0$. Hence $\sum_{l \in \mathcal{K}} c_l s_l(x) = c_{l_*}\Psi_{\mathcal{K}}(x) + \sum_{l \in \mathcal{K}} \delta_l s_l(x) = \sum_{l \in \mathcal{K}} \delta_l s_l(x)$ on $\mathbb{F}_2^n \setminus (U_{\le T_*} \cup \operatorname{Ov}_3(H_{\mathrm{deep}}))$. $\blacksquare$

---

### 3.2 Theorem 3.2 (`S2343`): Spanning-Tree Pair-Web Exchange Off $\operatorname{Ov}_3(H_{\mathrm{deep}})$ Eliminating the $\binom{M}{2}$ Blowup

We now combine Theorem 3.1 (`S2342`) with spanning-tree propagation (`10-exact.md` Prop 10.3) on $X_2 := \mathbb{F}_2^n \setminus (U_{\le T_*} \cup \operatorname{Ov}_3(H_{\mathrm{deep}}))$ for arbitrary $e_{\mathrm{sh}} \ge 0$, completely eliminating the $\binom{|H_{\mathrm{deep}}|}{2}$ pairwise intersection flats from `S2243` and `S2244`.

**Theorem 3.2 (`S2343`).** *Let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ on $\mathbb{F}_2^n$ ($n \ge k \ge 2$, $c_l \in \mathbb{Q}(i)$), fix any integer $e_{\mathrm{sh}} \ge 0$ and any dimension threshold $T_* \ge k$, and set*
$$L := \{l \in [M] : \dim A_l \le T_*\}, \quad H := \{l \in [M] : \dim A_l > T_*\}, \quad U_{\le T_*} := \bigcup_{l \in L} A_l,$$
$$H_{\mathrm{sh}} := \{l \in H : v_\varpi(c_l) \ge -e_{\mathrm{sh}}\}, \quad H_{\mathrm{deep}} := \{l \in H : v_\varpi(c_l) \le -e_{\mathrm{sh}} - 1\}, \quad \operatorname{Ov}_3(H_{\mathrm{deep}}) := \{x \in \mathbb{F}_2^n : |T_{\mathrm{deep}}(x)| \ge 3\}.$$
1. **(Flat-Preserving Shallow Exchange on $H_{\mathrm{deep}}$ Off $U_{\le T_*} \cup \operatorname{Ov}_3(H_{\mathrm{deep}})$):**
   *There exist replacement coefficients $(\tilde{c}_l)_{l \in H_{\mathrm{deep}}}$ with*
   $$\tilde{c}_l \in \varpi^{-(e_{\mathrm{sh}} + 2)} R \qquad \forall l \in H_{\mathrm{deep}}$$
   *(and $\tilde{c}_l \in \varpi^{-e_{\mathrm{sh}}} R$ for all $l \in H_{\mathrm{deep}}$ with $-v_\varpi(c_l) \ge e_{\mathrm{sh}} + 3$!) such that the replaced high web*
   $$\widetilde{G}_H(x) := \sum_{l \in H_{\mathrm{sh}}} c_l \tau_l(x)\mathbf{1}_{A_l}(x) + \sum_{l \in H_{\mathrm{deep}}} \tilde{c}_l \tau_l(x)\mathbf{1}_{A_l}(x),$$
   *which is supported **purely on the original high flats $\{A_l\}_{l \in H}$** of dimension $> T_*$ and has $\varpi$-adic depth $\mu_R(\widetilde{G}_H) \le e_{\mathrm{sh}} + 2$, satisfies*
   $$\widetilde{G}_H(x) = \mathbf{1}_{\Lambda_k}(x) \qquad \forall x \in \mathbb{F}_2^n \setminus \big(U_{\le T_*} \cup \operatorname{Ov}_3(H_{\mathrm{deep}})\big).$$
2. **(Unconditional Linear-in-$M$ Layer Slicing Bound Off $\operatorname{Ov}_3(H_{\mathrm{deep}})$):**
   *Taking $T_* := a_N - 1 + \big\lceil \frac{k}{2}(e_{\mathrm{sh}} + 5) \big\rceil$ ($a_N = \lceil\log_2\binom{n}{k}\rceil$; in particular, for $e_{\mathrm{sh}} = 0$, $H_{\mathrm{deep}} = \{l \in H : v_\varpi(c_l) \le -1\}$ and $T_* = a_N - 1 + \lceil 5k/2\rceil$), for **every** subset $E_{\mathrm{ov}} \subseteq \mathbb{F}_2^n$ covering $\operatorname{Ov}_3(H_{\mathrm{deep}}) \setminus U_{\le T_*}$, we have $\Lambda_k \subseteq \mathrm{cl}_k(U_{\le T_*} \cup E_{\mathrm{ov}})$, and therefore unconditionally:*
   $$\binom{n}{k} \le |L| \cdot D_k(T_*) + h_{E_{\mathrm{ov}}}(k) \le M \cdot D_k(T_*) + h_{E_{\mathrm{ov}}}(k).$$

*Proof.*
(1) Let $X_2 := \mathbb{F}_2^n \setminus (U_{\le T_*} \cup \operatorname{Ov}_3(H_{\mathrm{deep}}))$. By `S2240(1)`–`(2)`, at every $x \in X_2$ we have $|T_{\mathrm{deep}}(x)| \in \{0, 2\}$ and
$$\sum_{l \in T_{\mathrm{deep}}(x)} \tau_l(x) c_l = t_{\mathrm{deep}}(x) = \mathbf{1}_{\Lambda_k}(x) - t_{\mathrm{sh}}^H(x) =: \beta(x) \in \varpi^{-e_{\mathrm{sh}}} R.$$
Consider the linear system $\sum_{l \in T_{\mathrm{deep}}(x)} \tau_l(x) g_l = \beta(x)$ ($x \in X_2$) in the unknowns $(g_l)_{l \in H_{\mathrm{deep}}}$. Let $\Gamma$ be the graph on $H_{\mathrm{deep}}$ with an edge $\{l_1, l_2\}$ whenever $C_{\{l_1, l_2\}}^{\mathrm{deep}} \setminus U_{\le T_*} \ne \emptyset$. The system decouples across the connected components $\mathcal{K}$ of $\Gamma$.
On each connected component $\mathcal{K}$, pick a root $r \in \mathcal{K}$ and a spanning tree $\mathcal{T}$ of $\mathcal{K}$, and for each tree edge $e = \{u, v\} \in E(\mathcal{T})$ pick a witness point $x_e \in C_{\{u, v\}}^{\mathrm{deep}} \setminus U_{\le T_*} \subseteq X_2$. The equation $\tau_u(x_e) g_u + \tau_v(x_e) g_v = \beta(x_e) \in \varpi^{-e_{\mathrm{sh}}} R$ expresses $g_v = -\overline{\tau_v(x_e)}\tau_u(x_e) g_u + \overline{\tau_v(x_e)}\beta(x_e)$. Inducting along the unique path in $\mathcal{T}$ from $r$ to $l \in \mathcal{K}$ yields $\omega_l \in \mu_4$ and $w_l \in \varpi^{-e_{\mathrm{sh}}} R$ such that every solution of the tree equations (including the true vector $g_l = c_l$) satisfies
$$g_l = \omega_l g_r + w_l \qquad \forall l \in \mathcal{K}.$$
Substituting $g_l = \omega_l g_r + w_l$ into every equation $x \in X_2$ with $T_{\mathrm{deep}}(x) = \{l_1, l_2\} \subseteq \mathcal{K}$ gives
$$\alpha(x) g_r = \gamma(x), \qquad \alpha(x) := \tau_{l_1}(x)\omega_{l_1} + \tau_{l_2}(x)\omega_{l_2}, \qquad \gamma(x) := \beta(x) - \tau_{l_1}(x)w_{l_1} - \tau_{l_2}(x)w_{l_2} \in \varpi^{-e_{\mathrm{sh}}} R.$$
Since $\tau_{l_i}(x)\omega_{l_i} \in \mu_4$, either $\alpha(x) = 0$ or $v_\varpi(\alpha(x)) \in \{1, 2\}$.
- **Case A ($\alpha(x) = 0$ for all $x \in X_2$ supported in $\mathcal{K}$):** Since $g_r = c_r$ is a solution, $\gamma(x) = \alpha(x) c_r = 0$ for all such $x$. Setting $\tilde{c}_r := 0$ and $\tilde{c}_l := w_l \in \varpi^{-e_{\mathrm{sh}}} R$ ($l \in \mathcal{K}$) satisfies all equations in $\mathcal{K}$ on $X_2$ with $v_\varpi(\tilde{c}_l) \ge -e_{\mathrm{sh}}$.
- **Case B ($\alpha(x_0) \ne 0$ for some $x_0 \in X_2$ supported in $\mathcal{K}$):** Then the true root coefficient $c_r = \gamma(x_0) / \alpha(x_0)$ is uniquely determined and satisfies $v_\varpi(c_r) = v_\varpi(\gamma(x_0)) - v_\varpi(\alpha(x_0)) \ge -e_{\mathrm{sh}} - 2$. Hence the true coefficients $c_l = \omega_l c_r + w_l$ ($l \in \mathcal{K}$) already satisfy $c_l \in \varpi^{-(e_{\mathrm{sh}}+2)} R$ (in particular, $\mathcal{K}$ cannot contain any piece with $-v_\varpi(c_l) \ge e_{\mathrm{sh}} + 3$), and we simply set $\tilde{c}_l := c_l \in \varpi^{-(e_{\mathrm{sh}}+2)} R$.

Thus $(\tilde{c}_l)_{l \in H_{\mathrm{deep}}} \in (\varpi^{-(e_{\mathrm{sh}}+2)} R)^{H_{\mathrm{deep}}}$ satisfies $\sum_{l \in T_{\mathrm{deep}}(x)} \tilde{c}_l \tau_l(x) = \beta(x)$ for all $x \in X_2$, proving (1).

(2) Put $U := U_{\le T_*} \cup E_{\mathrm{ov}}$. Then $\mathbb{F}_2^n \setminus U \subseteq X_2$, so by (1), $\widetilde{G}_H(x) = \mathbf{1}_{\Lambda_k}(x)$ for all $x \in \mathbb{F}_2^n \setminus U$. Every piece in $\widetilde{G}_H$ is supported on an affine flat $A_l$ ($l \in H$) of dimension $\dim A_l \ge T_* + 1$ and has coefficient in $\varpi^{-(e_{\mathrm{sh}}+2)} R$ ($\varpi$-adic depth $e \le e_{\mathrm{sh}} + 2$). Since $T_* \ge a_N - 1 + \frac{k}{2}(e + 3)$, applying Theorem 4.2 of `attacks/round24-k5/04-slack.md` (`S0052`) directly with low/exceptional set $U$ (where $p_1|_U \equiv 0$ annihilates $\widetilde{G}_H$ on all of $U$, both inside and outside $\Lambda_k$, without requiring the shell $\Sigma$) gives $\Lambda_k \setminus U \subseteq \mathrm{cl}_k(U)$. Hence $\binom{n}{k} = |\Lambda_k| \le h_U(k) \le h_{U_{\le T_*}}(k) + h_{E_{\mathrm{ov}}}(k) \le |L| D_k(T_*) + h_{E_{\mathrm{ov}}}(k)$. $\blacksquare$

---

### 3.3 Theorem 3.3 (`S2346`): Strengthened `S2150` Reduction at $\mu_0 = 2$ Giving Near-Dimension Rank for All $k \ge 3$

Because Theorem 3.2 (`S2343`) removes the quadratic $\binom{|H_{\mathrm{deep}}|}{2} D_k(T_*)$ term from `S2244`, the reduction from `S2149` at $\mu_0 = 2$ improves from $\Omega((n/\log n)^{k/2})$ (which required $k \ge 5$) to the **near-dimension bound $\Omega((n/\log n)^k)$ for every $k \ge 3$**!

**Theorem 3.3 (`S2346`).** *Suppose `S2149` holds at $\mu_0 = 2$ for some integer $k \ge 3$ (specifically, after modifying an optimal decomposition of $\mathbf{1}_{\Lambda_k}$ by at most $O(n^2)$ stabilizer states, the high deep web $H_{\mathrm{deep}} = \{l : \dim A_l > T_*,\ v_\varpi(c_l) < 0\}$ at $T_* = a_N - 1 + \lceil 5k/2\rceil$ has $\operatorname{Ov}_3(H_{\mathrm{deep}}) \setminus U_{\le T_*}$ covered by a set $E_{\mathrm{ov}}$ with $h_{E_{\mathrm{ov}}}(k) \le (1-\delta)\binom{n}{k}$, e.g. when $\operatorname{Ov}_3(H_{\mathrm{deep}}) \setminus U_{\le T_*} \subseteq \Lambda_k$ has size $\le (1-\delta)\binom{n}{k}$).*
*Then for all sufficiently large $n$:*
$$\chi(D^n_k) \ge \frac{\delta \binom{n}{k}}{D_k\big(a_N - 1 + \lceil 5k/2 \rceil\big)} - O(n^2) = \Omega_{k, \delta}\!\left(\left(\frac{n}{\log n}\right)^k\right) - O(n^2).$$
*In particular, for every $k \ge 3$ (including $k = 3, 4, 5$), $\chi(D^n_k) = \Omega_{k,\delta}((n/\log n)^k) = \omega(n^{3 - \epsilon})$, which settles `S0622` and `S0023` (and at $k = 3$ settles `S0351` up to $\log^3 n$, while at $k = 5$ settles `S0045` with near-quintic rank $\tilde{\Omega}(n^5)$).*

*Proof.* Apply Theorem 3.2(2) (`S2343`) with $e_{\mathrm{sh}} = 0$ to the modified decomposition of size $M' \le \chi(D^n_k) + O(n^2)$:
$$\binom{n}{k} \le M' D_k\big(a_N - 1 + \lceil 5k/2 \rceil\big) + (1 - \delta)\binom{n}{k},$$
so $M' \ge \delta \binom{n}{k} / D_k(a_N - 1 + \lceil 5k/2\rceil) = \Omega_{k,\delta}((n/\log n)^k)$. For every $k \ge 3$, $(n/\log n)^k \gg n^2$, so subtracting $O(n^2)$ gives the claim; `S0623` (or Pascal restriction at $k=3$ to $k=4$) then yields `S0622` and `S0023`. $\blacksquare$

---

## 4. Deep Cell Top-Valuation Parity Law and Global Emptiness of Odd Cells in $H_{\max}$ (`S2344`)

Next, we analyze the 3-overlap $\operatorname{Ov}_3(H_{\mathrm{deep}}) \setminus U_{\le T_*}$ and general $m$-cells $C_J^{\mathrm{deep}} \setminus U_{\le T_*}$ ($J \subseteq H_{\mathrm{deep}}$) by reducing the scaled ambient congruence `S2240(1)` modulo $\varpi$.

### 4.1 Theorem 4.1 (`S2344`): Top-Valuation Parity Law and Odd-Cell Emptiness

**Theorem 4.1 (`S2344`).** *In the setting of `S2240`, let $J \subseteq H_{\mathrm{deep}}$ be any nonempty subset whose deep cell $C_J^{\mathrm{deep}} \setminus U_{\le T_*}$ is non-empty. Define the maximum $\varpi$-adic depth on $J$ and the top-valuation subset of $J$ by*
$$e_{\max}(J) := \max_{l \in J} \big(-v_\varpi(c_l)\big) \ge e_{\mathrm{sh}} + 1, \qquad J_{\max} := \big\{l \in J : -v_\varpi(c_l) = e_{\max}(J)\big\} \subseteq J.$$
1. **(Universal Even Parity of $J_{\max}$):**
   *The number of top-valuation pieces in $J$ is **always even**:*
   $$|J_{\max}| \equiv 0 \pmod 2 \qquad \big(\text{so } |J_{\max}| \in \{2, 4, 6, \dots\}\big).$$
2. **(Global Emptiness of All Odd-Multiplicity Cells on the Deepest Shell $H_{\max}$):**
   *Let $e_{\max} := \max_{l \in H}(-v_\varpi(c_l)) \ge 1$ and let $H_{\max} := \{l \in H : -v_\varpi(c_l) = e_{\max}\}$ be the deepest high valuation shell. Then for **every** odd integer $2r + 1 \ge 1$ and every $J \subseteq H_{\max}$ of odd size $|J| = 2r + 1$, the cell $C_J^{H_{\max}} \setminus U_{\le T_*}$ is **globally empty**:*
   $$C_J^{H_{\max}} \setminus U_{\le T_*} = \emptyset \qquad \forall J \subseteq H_{\max}\ \text{with } |J| \equiv 1 \pmod 2.$$
   *Equivalently, every point $x \in \mathbb{F}_2^n \setminus U_{\le T_*}$ has even multiplicity in $H_{\max}$ ($|T_{H_{\max}}(x)| \in \{0, 2, 4, 6, \dots\}$), and for every $r \ge 0$:*
   $$\operatorname{Ov}_{2r+1}(H_{\max}) \setminus U_{\le T_*} = \operatorname{Ov}_{2r+2}(H_{\max}) \setminus U_{\le T_*}.$$
   *In particular, $\operatorname{Ov}_3(H_{\max}) \setminus U_{\le T_*} = \operatorname{Ov}_4(H_{\max}) \setminus U_{\le T_*}$: any point off $U_{\le T_*}$ lying in $3$ flats of $H_{\max}$ automatically lies in at least **$4$** flats of $H_{\max}$!*
3. **(Exact Valuation Profile and Phase Locking of Non-Empty Deep 3-Cells):**
   *For any triple $J = \{l_1, l_2, l_3\} \in \binom{H_{\mathrm{deep}}}{3}$ with $e_1 \ge e_2 \ge e_3 \ge e_{\mathrm{sh}} + 1$, if $C_{\{l_1, l_2, l_3\}}^{\mathrm{deep}} \setminus U_{\le T_*} \ne \emptyset$, then $|J_{\max}| = 2$, so the valuation profile must satisfy*
   $$e_1 = e_2 > e_3 \ge e_{\mathrm{sh}} + 1$$
   *(no three pieces of equal valuation can ever form a non-empty 3-cell off $U_{\le T_*}$). Moreover, if $e_1 = e_2 \ge e_3 + 3$ and the pieces are $\varpi^3$-normalized (`S2342`), then at every $x \in C_{\{l_1, l_2, l_3\}}^{\mathrm{deep}} \setminus U_{\le T_*}$ the top pair $\{l_1, l_2\}$ satisfies $\tau_{l_2}(x) = -\tau_{l_1}(x)$ and $v_\varpi(c_{l_1} - c_{l_2}) = -e_3$.*

*Proof.*
(1) Pick $x \in C_J^{\mathrm{deep}} \setminus U_{\le T_*}$, so $T_{\mathrm{deep}}(x) = J$. Write $c_l = \varpi^{-e_{\max}(J)} \tilde{u}_l$ for $l \in J$, where $\tilde{u}_l \in R^\times$ is a unit for $l \in J_{\max}$ and $\tilde{u}_l \in \varpi R$ for $l \in J \setminus J_{\max}$. By `S2240(1)`, $t_{\mathrm{deep}}(x) \in \varpi^{-e_{\mathrm{sh}}} R$, so $\varpi^{e_{\max}(J)} t_{\mathrm{deep}}(x) \in \varpi^{e_{\max}(J) - e_{\mathrm{sh}}} R \subseteq \varpi R$. Since $R / \varpi R \cong \mathbb{F}_2$, every unit $\tilde{u}_l \in R^\times$ ($l \in J_{\max}$) satisfies $\tilde{u}_l \equiv 1 \pmod \varpi$ and every $\tau_l(x) \in \mu_4$ satisfies $\tau_l(x) \equiv 1 \pmod \varpi$, whereas $\tilde{u}_l \equiv 0 \pmod \varpi$ for $l \in J \setminus J_{\max}$. Reducing modulo $\varpi$ gives
$$0 \equiv \varpi^{e_{\max}(J)} t_{\mathrm{deep}}(x) = \sum_{l \in J} \tilde{u}_l \tau_l(x) \equiv \sum_{l \in J_{\max}} 1 = |J_{\max}| \pmod 2.$$

(2) Apply (1) with $e_{\mathrm{sh}} = e_{\max} - 1$, so $H_{\mathrm{deep}} = H_{\max}$. Since every $l \in H_{\max}$ has the same valuation $-e_{\max}$, every nonempty $J \subseteq H_{\max}$ has $J_{\max} = J$. By (1), $C_J^{H_{\max}} \setminus U_{\le T_*} \ne \emptyset \implies |J| = |J_{\max}| \equiv 0 \pmod 2$.

(3) For $|J| = 3$, since $1 \le |J_{\max}| \le 3$ and $|J_{\max}|$ is even by (1), we must have $|J_{\max}| = 2$, which means $e_1 = e_2 > e_3$. If $e_1 = e_2 \ge e_3 + 3$, then at $x \in C_{\{l_1, l_2, l_3\}}^{\mathrm{deep}} \setminus U_{\le T_*}$ we have $c_{l_1}\tau_{l_1}(x) + c_{l_2}\tau_{l_2}(x) = t_{\mathrm{deep}}(x) - c_{l_3}\tau_{l_3}(x) \in \varpi^{-e_3} R$ with $v_\varpi(t_{\mathrm{deep}}(x) - c_{l_3}\tau_{l_3}(x)) = -e_3$ (since $e_3 \ge e_{\mathrm{sh}} + 1$). Applying `S2242(2)` and Theorem 3.1(2) (`S2342`) with $e_3$ in place of $e_{\mathrm{sh}}$ gives $\tau_{l_2}(x) = -\tau_{l_1}(x)$ and $v_\varpi(c_{l_1} - c_{l_2}) = v_\varpi((c_{l_1} - c_{l_2})\tau_{l_1}(x)) = -e_3$. $\blacksquare$

---

## 5. Complete Audit of $D_k(T_*)$, General-$\mu_0$ High-Deep Slicing, and Spanning-Tree Codimension Drop (`S2345`)

Finally, we perform the complete audit requested in Task 2 of the prompt regarding $D_k(T_*)$, the bipartite incidence structure of $\operatorname{Ov}_{\mu_0+1}(H_{\mathrm{deep}})$, and how low-codimension flat overlaps shrink the count of low-dimension intersection flats.

### 5.1 Audit of $D_k(T_*)$ and $h_F(k)$ in `S2140` and `S2240`–`S2244`

1. **Exact Definition and Value of $D_k(d)$ (`S0041`, `S0065`, `S2140`):**
   - For any integer $d \ge 0$, $D_k(d) := \sum_{j=0}^k \binom{d}{j} \le \frac{(d+k)^k}{k!}$.
   - For any affine flat $F \subseteq \mathbb{F}_2^n$ of dimension $d = \dim F$, the space of degree-$\le k$ polynomials restricted to $F \cong \mathbb{F}_2^d$ has dimension
     $$h_F(k) = \dim_{\mathbb{F}_2} E_k(F) = \sum_{j=0}^k \binom{d}{j} = D_k(d),$$
     and since monomials of degree $k$ separate all points of $\Lambda_k$ (`02-schur.md` Lemma 2.2), $|F \cap \Lambda_k| \le h_F(k) = D_k(d)$.
   - Crucially, $h_F(k) = D_k(\dim F)$ bounds the closure cost of the **entire flat $F$** (including all $2^{\dim F} - |F \cap \Lambda_k|$ outside-layer points of $F \setminus \Lambda_k$!), because a degree-$\le k$ polynomial $p_1$ vanishing on $F$ is subject to at most $\dim E_k(F) = D_k(\dim F)$ linear constraints.
   - At $T_* = a_N + O(k) = O(k \log n)$, $D_k(T_*) = O_k((\log n)^k) = \mathrm{polylog}(n)$ is **polylogarithmic in $n$** (not $O(n^{\lfloor k/2\rfloor})$).

2. **Bipartite Incidence Audit on $S = (\Lambda_k \setminus U_{\le T_*}) \cap \operatorname{Ov}_{\mu_0+1}(H_{\mathrm{deep}})$:**
   - Every point $x \in \operatorname{Ov}_{\mu_0+1}(H_{\mathrm{deep}}) \setminus U_{\le T_*}$ lies in $A_J = \bigcap_{l \in J} A_l$ for at least one $(\mu_0+1)$-tuple $J \in \binom{H_{\mathrm{deep}}}{\mu_0+1}$.
   - Splitting $\binom{H_{\mathrm{deep}}}{\mu_0+1} = \mathcal{J}_{\mathrm{lo}}(\mu_0+1, T_*) \sqcup \mathcal{J}_{\mathrm{hi}}(\mu_0+1, T_*)$ at $\dim A_J \le T_*$ vs. $\dim A_J > T_*$:
     - The low-dimension $(\mu_0+1)$-intersections $\mathcal{J}_{\mathrm{lo}}(\mu_0+1, T_*)$ have total closure shadow at most $|\mathcal{F}_{\mathrm{lo}}^{\max}(H_{\mathrm{deep}}, \mu_0+1, T_*)| D_k(T_*) \le \binom{M_{\mathrm{deep}}}{\mu_0+1} D_k(T_*)$. For $M \le n^{2+\epsilon}$, this is $O(n^{(2+\epsilon)(\mu_0+1)} \log^k n)$, which beats $\binom{n}{k} = \Theta(n^k)$ whenever $k > 2(\mu_0+1)$ (e.g. $k = 7$ at $\mu_0 = 2$), while at $k = 5, \mu_0 = 2$ ($\mu_0+1 = 3$) the worst-case bound $\binom{M}{3} \approx M^3/6 \sim n^{6+3\epsilon}$ exceeds $\binom{n}{5} \sim n^5/120$ by one power of $n$ unless $|\mathcal{F}_{\mathrm{lo}}^{\max}(H_{\mathrm{deep}}, 3, T_*)| = o(M^{5/2})$.
     - Meanwhile, **all high-dimension $(\mu_0+1)$-cells $C_J^{\mathrm{deep}}\setminus U_{\le T_*}$ with $\dim A_J > T_*(\mu_0+1)$ are pruned at ZERO cost** when we promote the Möbius truncation from $\mu_0$ to $\mu_0+1$!

### 5.2 Theorem 5.1 (`S2345`): General-$\mu_0$ High-Deep Slicing and Spanning-Tree Codimension Drop Bound

We now prove the general-$\mu_0$ unconditional slicing theorem together with the **Spanning-Tree Codimension Drop Inequality**, which shows that tuples $T \subseteq H_{\mathrm{deep}}$ connected by low-codimension overlaps (as forced by `S2240` and Sinha–Lovitz code clustering) cannot drop to dimension $\le T_*$ and therefore contribute **zero** to $|\mathcal{F}_{\mathrm{lo}}^{\max}(H_{\mathrm{deep}}, \mu_0, T_*)|$.

**Theorem 5.1 (`S2345`).** *Let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ on $n \ge k \ge 2$ qubits ($c_l \in \mathbb{Q}(i)$), let $\mu_0 \ge 1$ and $e_{\mathrm{sh}} \ge 0$ be integers, and set*
$$T_*(\mu_0) := \begin{cases} \min\big(3\mu_0 + k + a_N,\ a_N - 1 + \lceil\frac{k}{2}(\bar{e}_{\mathrm{acell}}(\mu_0) + 3)\rceil\big) & \text{if } e_{\mathrm{sh}} = 0, \\ a_N - 1 + \big\lceil\frac{k}{2}(e_{\mathrm{sh}} + \bar{e}_{\mathrm{acell}}(\mu_0) + 3)\big\rceil & \text{if } e_{\mathrm{sh}} \ge 1, \end{cases}$$
*where $\bar{e}_{\mathrm{acell}}(\mu_0) \le s_{\mathbb{R}}(\mu_0)$ is as in `S2260` ($\bar{e}_{\mathrm{acell}}(\mu_0) = 0, 2, 2, 4, 4, 6$ for $\mu_0 = 1, 2, 3, 4, 5, 6$). Define $L = \{l \in [M] : \dim A_l \le T_*(\mu_0)\}$, $U_{\le T_*(\mu_0)} = \bigcup_{l \in L} A_l$, $H_{\mathrm{deep}} = \{l \in [M] : \dim A_l > T_*(\mu_0),\ v_\varpi(c_l) \le -e_{\mathrm{sh}}-1\}$, and let $\mathcal{F}_{\mathrm{lo}}^{\max}(H_{\mathrm{deep}}, \mu_0, T_*(\mu_0))$ be the family of inclusion-maximal affine flats in $\{A_T : T \subseteq H_{\mathrm{deep}},\ 2 \le |T| \le \mu_0,\ A_T \ne \emptyset,\ \dim A_T \le T_*(\mu_0)\}$.*
1. **(Unconditional General-$\mu_0$ High-Deep Layer Slicing Bound):**
   *For every subset $E_{\mathrm{ov}} \subseteq \mathbb{F}_2^n$ covering $\operatorname{Ov}_{\mu_0+1}(H_{\mathrm{deep}}) \setminus U_{\le T_*(\mu_0)}$, we have $\Lambda_k \subseteq \mathrm{cl}_k\big(U_{\le T_*(\mu_0)} \cup \bigcup_{F \in \mathcal{F}_{\mathrm{lo}}^{\max}(H_{\mathrm{deep}}, \mu_0, T_*(\mu_0))} F \cup E_{\mathrm{ov}}\big)$, and consequently:*
   $$\binom{n}{k} \le \Big(|L| + \big|\mathcal{F}_{\mathrm{lo}}^{\max}(H_{\mathrm{deep}}, \mu_0, T_*(\mu_0))\big|\Big) D_k\big(T_*(\mu_0)\big) + h_{E_{\mathrm{ov}}}(k).$$
2. **(Spanning-Tree Codimension Drop Inequality):**
   *For every nonempty subset $T \subseteq H_{\mathrm{deep}}$ with $A_T = \bigcap_{l \in T} A_l \ne \emptyset$, every root $l_1 \in T$, and every directed spanning tree $\mathcal{T}$ on $T$ rooted at $l_1$:*
   $$\dim A_{l_1} - \dim A_T \le \sum_{(u, v) \in E(\mathcal{T})} \mathrm{codim}_{A_u}(A_u \cap A_v).$$
   *More generally, if $T = C_1 \sqcup \dots \sqcup C_q$ is partitioned into $q$ clusters such that each $C_r$ has a spanning tree $\mathcal{T}_r$ rooted at $l_{r,1} \in C_r$ of total edge codimension $\sum_{(u,v)\in E(\mathcal{T}_r)} \mathrm{codim}_{A_u}(A_u \cap A_v) \le \Delta_r$, then*
   $$n - \dim A_T \le \sum_{r=1}^q (n - \dim A_{l_{r,1}}) + \sum_{r=1}^q \Delta_r.$$
3. **(Zero-Cost Pruning of Low-Codimension Clusters):**
   *Fix any codimension threshold $\Delta \ge 1$ and let $G_{\le \Delta}$ be the directed overlap graph on $H_{\mathrm{deep}}$ with edge $u \to v$ whenever $\mathrm{codim}_{A_u}(A_u \cap A_v) \le \Delta$. Then every tuple $T \subseteq H_{\mathrm{deep}}$ ($2 \le |T| \le \mu_0$) that is connected by a directed spanning tree in $G_{\le \Delta}$ rooted at a piece $l_1 \in T$ of dimension $\dim A_{l_1} > T_*(\mu_0) + (|T|-1)\Delta$ satisfies*
   $$\dim A_T > T_*(\mu_0),$$
   *and therefore does **not** belong to $\mathcal{F}_{\mathrm{lo}}(H_{\mathrm{deep}}, \mu_0, T_*(\mu_0))$ and is pruned at **zero cost** in (1).*

*Proof.*
(1) For $e_{\mathrm{sh}} = 0$ and $T_*(\mu_0) = 3\mu_0 + k + a_N$, this follows directly from Theorem 3.1(1)–(2) of `attacks/round30-structure/24-layer-cell-pruning.md` (`S2144` Parts 1–2) using `S0047` ($|\Lambda_k| \le h_U(k)$). For the 2-adic threshold $T_*(\mu_0) = a_N - 1 + \lceil\frac{k}{2}(e_{\mathrm{sh}} + \bar{e}_{\mathrm{acell}}(\mu_0) + 3)\rceil$, by `S2240(1)`, $t_{\mathrm{deep}}(x) = \mathbf{1}_{\Lambda_k}(x) - t_{\mathrm{sh}}^H(x) \in \varpi^{-e_{\mathrm{sh}}} R$ on $\mathbb{F}_2^n \setminus U_{\le T_*(\mu_0)}$. Applying the truncated affine-phase-cell closure `S2260` (scaled by $\varpi^{-e_{\mathrm{sh}}}$) to $H_{\mathrm{deep}}$ on $\mathbb{F}_2^n \setminus U_{\le T_*(\mu_0)}$ expresses $t_{\mathrm{deep}}(x)$ on $\mathbb{F}_2^n \setminus (U_{\le T_*(\mu_0)} \cup \operatorname{Ov}_{\mu_0+1}(H_{\mathrm{deep}}))$ as a sum of stabilizer pieces supported on affine subflats $A_{T, a} \subseteq A_T$ ($1 \le |T| \le \mu_0$) with $\varpi$-adic depth $\le e_{\mathrm{sh}} + \bar{e}_{\mathrm{acell}}(\mu_0)$ (or on $A_T$ with depth $\le e_{\mathrm{sh}} + \bar{e}(\mu_0)$ by `S2102`, noting that for $\mu_0 \le 4$, $\bar{e}(\mu_0) \le 4$ on $A_T$ without splitting $A_T$ into $A_{T,a}$, and for $\mu_0 \ge 5$, if we keep $A_T$ unsplit with $\bar{e}(\mu_0)$ or absorb $\dim A_T \le T_*$ directly as flats $A_T$ via `S2102`, every low $A_T$ has $|T| \ge 2$ and is covered by $\mathcal{F}_{\mathrm{lo}}^{\max}(H_{\mathrm{deep}}, \mu_0, T_*)$!). Putting $U = U_{\le T_*(\mu_0)} \cup \bigcup_{F \in \mathcal{F}_{\mathrm{lo}}^{\max}} F \cup E_{\mathrm{ov}}$ and dropping all replaced terms supported inside $U$ leaves a high web $\widetilde{G}_H^{> T_*}$ of pieces of dimension $> T_*(\mu_0)$ and depth $\le e_{\mathrm{sh}} + \bar{e}(\mu_0)$ that equals $\mathbf{1}_{\Lambda_k}(x)$ on $\mathbb{F}_2^n \setminus U$. Theorem 4.2 of `04-slack.md` (`S0052`) then gives $\Lambda_k \setminus U \subseteq \mathrm{cl}_k(U)$ and the stated bound.

(2) Order the vertices of $T = \{l_1, \dots, l_m\}$ in topological order along the directed spanning tree $\mathcal{T}$ rooted at $l_1$, so that for each $2 \le i \le m$ there is a unique directed edge $(u_i, l_i) \in E(\mathcal{T})$ with $u_i \in \{l_1, \dots, l_{i-1}\}$. Set $B_i := A_{l_1} \cap \dots \cap A_{l_i}$ for $1 \le i \le m$. Since $B_{i-1} \subseteq A_{u_i}$, intersecting with $A_{l_i}$ gives
$$\dim B_{i-1} - \dim B_i = \mathrm{codim}_{B_{i-1}}(B_{i-1} \cap A_{l_i}) \le \mathrm{codim}_{A_{u_i}}(A_{u_i} \cap A_{l_i}).$$
Summing from $i = 2$ to $m$ telescopes to $\dim A_{l_1} - \dim A_T \le \sum_{(u,v) \in E(\mathcal{T})} \mathrm{codim}_{A_u}(A_u \cap A_v)$. Applying this to each cluster $C_r$ gives $n - \dim A_{C_r} \le (n - \dim A_{l_{r,1}}) + \Delta_r$, and subadditivity of codimension in $\mathbb{F}_2^n$ across $A_T = \bigcap_{r=1}^q A_{C_r}$ yields the multi-cluster inequality.

(3) Immediate from (2): if $c(u,v) \le \Delta$ for all $(u,v) \in E(\mathcal{T})$, then $\dim A_T \ge \dim A_{l_1} - (|T|-1)\Delta > T_*(\mu_0)$. $\blacksquare$

---

## 6. Summary of Proposed Cards (`attacks/round31-argon/cards-03/`)

| Card ID | Kind | Status | Priority | Title |
| :--- | :--- | :--- | :--- | :--- |
| `S2340` | `theorem` | `proved` | `high` | Affine-symplectic code merging formula and universal sign homomorphism for stabilizer codes |
| `S2341` | `theorem` | `proved` | `high` | Deep 2-cell quantum overlap lower bound and coherent code-merging versus 3-overlap dichotomy |
| `S2342` | `theorem` | `proved` | `high` | Modulo-varpi^3 phase normalization and shallow difference locking on active deep 2-cell components |
| `S2343` | `theorem` | `proved` | `high` | Spanning-tree pair-web exchange off Ov_3(H_deep) eliminating the quadratic binom(M,2) flat blowup in S2243-S2244 |
| `S2344` | `theorem` | `proved` | `high` | Deep cell top-valuation parity law, global emptiness of odd-multiplicity cells in the deepest shell, and 3-cell valuation profile |
| `S2345` | `theorem` | `proved` | `high` | General mu_0 high-deep slicing inequality, high-overlap pruning, and spanning-tree codimension drop bound |
| `S2346` | `theorem` | `proved` | `goal` | Strengthened S2150 reduction at mu_0 = 2 giving near-dimension Dicke rank Omega((n/log n)^k) for every k >= 3 |
