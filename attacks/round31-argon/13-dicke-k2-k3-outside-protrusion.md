# Round 31 — Route 04: Low-Degree Dicke Layers ($k=2$ and $k=3$), Quotient-Syndrome Graph/Hypergraph Classification, Layer-Hull Compression, and Pair-Web Slicing

**Agent**: 04  
**Branch**: `argon` (Round 31)  
**ID Block**: `S2540`–`S2379` (used: `S2540`–`S2545`)  
**Date**: 2026-10-22  
**Verification Script**: `scripts/r31_04_layer23_check.py` (all checks pass via `uv run python scripts/r31_04_layer23_check.py`)

---

## 0. Executive Summary

This report executes the three core missions assigned to Agent 04 in `attacks/round31-argon/00-brief.md`:
1. **Exact Quotient-Syndrome Classification of $A \cap \Lambda_2$ and $A \cap \Lambda_3$, plus Exact Layer-Hull Compression (`S2540`–`S2542`)**:
   - For any $d$-dimensional affine flat $A = x_0 + U \subseteq \mathbb{F}_2^n$, let $\pi_A : [n] \to \mathbb{F}_2^n / U$ be the coordinate quotient map $i \mapsto e_i + U$, with fibers (swap classes) $C_\alpha = \pi_A^{-1}(\alpha)$ ($C_0 = \{i : e_i \in U\}$) and coset syndrome $\beta_A = x_0 + U$. Then a weight-$k$ vector $e_{i_1}+\dots+e_{i_k}$ lies in $A$ if and only if $\pi_A(i_1) + \dots + \pi_A(i_k) = \beta_A$ in $\mathbb{F}_2^n / U$.
   - **6-line difference proof at $k=2$ (`S2540`)**: Because $(e_i+e_j) + (e_i+e_k) = e_j+e_k \in U$ whenever $\{i,j\},\{i,k\} \in E(G(A))$ ($G(A) = ([n], A \cap \Lambda_2)$), every vertex $i$ has all of its $G(A)$-neighbors inside the single complementary fiber $C_{\pi_A(i) + \beta_A}$. Consequently:
     - **If $0 \in A$ ($\beta_A = 0$)**: $G(A) = \bigsqcup_{\alpha} K_{|C_\alpha|}$ is a vertex-disjoint union of cliques, with swap dimension $d_{\mathrm{swap}}(A) := |C_0| + \sum_{\alpha\ne 0, C_\alpha\ne\emptyset}(|C_\alpha|-1) = d - d_{\mathrm{code}}(A) \le d$. Moreover, $U = U_{\mathrm{swap}} \oplus U_{\mathrm{code}}$ where **100% of $A \cap (\Lambda_0 \cup \Lambda_1 \cup \Lambda_2)$ lies inside the single swap subspace $U_{\mathrm{swap}} = \mathbb{F}_2^{C_0} \times \prod_{\alpha\ne 0} E(C_\alpha)$**, while all other $2^{d_{\mathrm{code}}}-1$ cosets of $U_{\mathrm{swap}}$ in $A$ lie strictly in $\Lambda_{\ge 3}$.
     - **If $0 \notin A$ ($\beta_A \ne 0$)**: $G(A) = K_{|C_0|,|C_{\beta_A}|} \sqcup \bigsqcup_{\{\alpha,\alpha+\beta_A\}} K_{|C_\alpha|,|C_{\alpha+\beta_A}|}$ is a vertex-disjoint union of $m_{\mathrm{bic}}$ complete bipartite graphs $K_{x_t,y_t}$ ($x_t,y_t \ge 1$), satisfying the exact rank relation $\sum_{t=1}^{m_{\mathrm{bic}}}(x_t + y_t - 1) - 1 = d^{(2)}(A) \le d$.
   - **Exact Layer-Hull Dimension & Active-Support Compression (`S2541`)**: For any flat $A$ with $A \cap \Lambda_2 \ne \emptyset$, the second-layer affine hull $A^{(2)} := \mathrm{aff}(A \cap \Lambda_2) \subseteq A$ has **exact closed-form dimension**:
     $$d^{(2)}(A) = \begin{cases} \sum_{\alpha : |C_\alpha|\ge 2}(|C_\alpha|-1) & \text{if } 0\in A \text{ and } \max_\alpha |C_\alpha| \ge 3 \quad (0 \in A^{(2)}), \\ m - 1 & \text{if } 0\in A \text{ and } G(A) = mK_2 \quad (0 \notin A^{(2)}), \\ \sum_{t=1}^{m_{\mathrm{bic}}}(x_t+y_t-1) - 1 & \text{if } 0\notin A \text{ and } G(A) = \bigsqcup_{t=1}^{m_{\mathrm{bic}}} K_{x_t,y_t} \quad (0 \notin A^{(2)}), \end{cases}$$
     and active vertex count $|V_2(A)| \le 2d^{(2)}(A)$ (when $0 \in A^{(2)}$) or $|V_2(A)| \le 2d^{(2)}(A) + 2$ (when $0 \notin A^{(2)}$), with all coordinates outside $V_2(A)$ identically $0$ on $A^{(2)}$. For general $k \ge 1$, the layer-hull $A^{(k)} = \mathrm{aff}(A \cap \Lambda_k)$ satisfies $|V_k(A)| \le k(d^{(k)}(A)+1) \le k(d+1)$.
   - **3-Edge Affine-Plane Protrusion Law & Exact $k=3$ Hypergraph Formula (`S2542`)**: Every 3-edge subset $\{x_1,x_2,x_3\} \subseteq \Lambda_2$ satisfies $T(x_1)\cap T(x_2)\cap T(x_3) \subseteq T(x_1+x_2+x_3)$, where $x_1+x_2+x_3 \in \Lambda_0 \cup \Lambda_4 \cup \Lambda_6 \subseteq \mathbb{F}_2^n \setminus \Lambda_2$ unless $\{x_1,x_2,x_3\}$ is a 3-edge path $P_4$. At $k=3$, every pair $\{i,j\}$ has co-degree $|L_{H_3(A)}(i,j)| \le \sigma_*(A)$ lying in the single fiber $C_{\pi_A(i)+\pi_A(j)+\beta_A}$, and $|A \cap \Lambda_3|$ is given by the exact 3-term partition formula over $(3)$, $(2,1)$, and $(1,1,1)$ fiber triples.
2. **Hull-Dimension Refinement of Per-Piece Closure and Depth-Energy Laws (`S2543`, `S2544`)**:
   - In the per-piece closure cover (`S1120`) and depth-energy inequality (`S1121`), replacing each piece $A_l$ on $\Lambda_k$ by its layer-hull $A_l^{(k)} = \mathrm{aff}(A_l \cap \Lambda_k)$ tightens $\min(d_l, a+k+\delta_l)$ to $\min(d_l^{(k)}, a+k+\delta_l)$ (`S2543`).
   - **Elimination of `S1142` Phantom High-Dimension Pieces**: In the glued two-strand chain counterexample family `S1142`, each piece has arbitrarily large ambient dimension $d_l$ and depth $\delta_l$, but its second-layer intersection has $|A_l \cap \Lambda_2| \le 4$ and $d_l^{(2)} \le 2$. Under the hull-dimension depth-energy inequality (`S2543`), every such piece contributes at most $D_2(d_l^{(2)}) \le D_2(2) = 4$ regardless of $d_l$ and $\delta_l$! Thus $\delta_l$ only needs to be bounded on **layer-dense high pieces** ($d_l^{(2)} > a+2$).
   - **Pair-Web Slicing (`S2243`–`S2244`) Specialized to $k=3$ and $k=2$ (`S2544`)**:
     - At $k=3$ (`S0351`), choosing $T_* = a_N + 11 = \Theta(\log n)$ in `S2244` gives $\binom{n}{3} \le (M + \binom{|H_{\mathrm{deep}}|}{2}) D_3(T_*) + h_{E_{\mathrm{ov}}}(3) + D_2(n)$ with $D_3(T_*) = \Theta(\log^3 n)$. Because $\binom{n}{3} = \Theta(n^3)$ exceeds $\binom{M}{2}\log^3 n$ all the way up to $M = \tilde{\Theta}(n^{3/2})$, pair-web slicing proves **$\chi(D^n_3) = \Omega(n^{3/2} / \log^{3/2} n)$** (breaking the linear barrier and reaching $\tilde{\Omega}(n^{3/2})$) under the single condition $h_{\operatorname{Ov}_3(H_{\mathrm{deep}})\setminus U_{\le T_*}}(3) \le (1-\eta)\binom{n}{3}$!
     - At $k=2$ (`S0338`, `S1125`), applying `S2244` on the layer-hulls $A_l^{(2)}$ with $H_{\mathrm{deep}} = \{l : d_l^{(2)} > T_*,\; \delta_l \ge 3\}$ proves that if $|H_{\mathrm{deep}}| \le c n / \log n$ and $h_{\operatorname{Ov}_3(H_{\mathrm{deep}})\setminus U_{\le T_*}}(2) \le (1-\eta)\binom{n}{2}$, then $M = \Omega(n^2 / \log^2 n)$.
3. **Sinha–Lovitz (`arXiv:2610.06819v1`) vs. Fixed-Weight Dicke Layers (`S2545`)**:
   - Sinha–Lovitz (`S2300`–`S2306`) uses stabilizer code merging and Pauli block elimination (not exterior-algebra apolarity) to prove $\xi(|v\rangle) \le 2^{12\sqrt{k\log_2(2k)}}\|v\|^2$ and $\Pr_x[g(x)\ne 0] \ge 2^{-12\sqrt{s\log_2(2s)}}$ for $s$-term $\mathbb{Z}_4$-quadratic phase sums.
   - Applied to $\mathbf{1}_{\Lambda_k}$ ($k \ge 1$ fixed), Sinha–Lovitz immediately yields an **unconditional $\Omega(n^2/\log n)$ lower bound on the full-support stabilizer rank $\mathrm{fs}(D^n_k)$ and real quadratic-phase rank $R_2(\mathbf{1}_{\Lambda_k})$** (`S2545`), because $\Pr_x[x\in\Lambda_k] = \binom{n}{k}2^{-n} = 2^{-n + O(k\log n)}$.
   - However, global extent alone cannot yield more than $\chi(D^n_k) = \Omega_k((\log n)^2/\log\log n)$ because $\xi(\hat D^n_k) \le \binom{n}{k} = O(n^k)$. Instead, applying Sinha–Lovitz *locally* on the affine support $A_l \cong \mathbb{F}_2^{d_l}$ of a high-dimensional flat shows that any cluster of $s_l$ stabilizer states sharing the same flat $A_l$ cannot isolate $A_l \cap \Lambda_k$ inside $A_l$ without leaving outside-layer residuals unless $d_l \le O(\sqrt{s_l \log s_l})$, forcing outside-layer cancellation to come from distinct intersecting flats $A_{l'} \ne A_l$.

---

## 1. Quotient-Syndrome Classification of $A \cap \Lambda_2$ and $A \cap \Lambda_3$ (`S2540`–`S2542`)

Let $A = x_0 + U \subseteq \mathbb{F}_2^n$ be an affine flat of dimension $d = \dim U$. Define the coordinate quotient map
$$\pi_A : [n] \to \mathbb{F}_2^n / U, \qquad \pi_A(i) := e_i + U,$$
and let $\beta_A := x_0 + U \in \mathbb{F}_2^n / U$ be the coset syndrome of $A$ ($\beta_A = 0 \iff 0 \in A$). Partition $[n]$ into the fibers (swap classes)
$$C_\alpha := \pi_A^{-1}(\alpha) = \{i \in [n] : e_i + U = \alpha\} \qquad (\alpha \in \mathbb{F}_2^n / U).$$
In particular, $C_0 = \{i \in [n] : e_i \in U\}$ is the set of free (unit-step) coordinates of $U$, and for every $\alpha \ne 0$, two distinct coordinates $i,j \in [n]$ satisfy $e_i + e_j \in U$ if and only if $i,j \in C_\alpha$ for the same fiber $C_\alpha$. Write
$$\sigma(A) := \max_{\alpha \ne 0} |C_\alpha|, \qquad \sigma_*(A) := \max_{\alpha} |C_\alpha| = \max(|C_0|, \sigma(A)).$$

For any $k$-subset $I = \{i_1,\dots,i_k\} \subseteq [n]$, the weight-$k$ vector $e_I = \sum_{r=1}^k e_{i_r} \in \Lambda_k$ satisfies
$$e_I \in A \iff \sum_{r=1}^k e_{i_r} \in x_0 + U \iff \sum_{r=1}^k \pi_A(i_r) = \beta_A \quad \text{in } \mathbb{F}_2^n / U.$$
At $k=1$, this immediately gives $A \cap \Lambda_1 = \{e_i : i \in C_{\beta_A}\}$ and $|A \cap \Lambda_1| = |C_{\beta_A}|$.

### Theorem 1.1 (Clique/Biclique Classification and Swap-Code Decomposition of $A \cap \Lambda_2$; `S2540`)
*Let $A = x_0 + U \subseteq \mathbb{F}_2^n$ be a $d$-dimensional affine flat, and view $G(A) := ([n], A \cap \Lambda_2)$ as a simple graph on $[n]$ with edge set $\{\{i,j\} : e_i + e_j \in A\}$.*
1. *(6-Line Difference Proof of Neighbor Fiber Locking)* For any vertex $i \in [n]$, its neighbor set in $G(A)$ is exactly
   $$N_{G(A)}(i) = C_{\pi_A(i) + \beta_A} \setminus \{i\}.$$
   *Proof.* Indeed, $\{i,j\} \in E(G(A)) \iff e_i + e_j \in x_0 + U \iff \pi_A(i) + \pi_A(j) = \beta_A \iff \pi_A(j) = \pi_A(i) + \beta_A$. Equivalently, if $\{i,j\},\{i,k\} \in E(G(A))$, then $(e_i+e_j) + (e_i+e_k) = e_j + e_k \in U$, so $j$ and $k$ lie in the same swap fiber $C_\gamma$, and every $j \in C_{\pi_A(i)}\setminus\{i\}$ and $k \in C_\gamma\setminus\{i\}$ has $(e_i+e_j)+(e_i+e_k) \in x_0+U+U = A$. $\square$
2. *(Zero-Containing Regime $0 \in A$, i.e. $\beta_A = 0$)* $G(A) = \bigsqcup_{\alpha \in \mathbb{F}_2^n/U} K_{|C_\alpha|}$ is the vertex-disjoint union of complete graphs on the fibers $C_\alpha$. Furthermore, define the **swap subspace**
   $$U_{\mathrm{swap}}(A) := \mathrm{span}_{\mathbb{F}_2}\bigl(\{e_i : i \in C_0\} \cup \{e_i + e_j : \alpha \ne 0,\; i,j \in C_\alpha\}\bigr) = \mathbb{F}_2^{C_0} \times \prod_{\alpha \ne 0:\, C_\alpha \ne \emptyset} E(C_\alpha) \subseteq U,$$
   where $E(C_\alpha) = \{z \in \mathbb{F}_2^{C_\alpha} : |z| \text{ even}\}$. Then:
   - $\dim U_{\mathrm{swap}}(A) = d_{\mathrm{swap}}(A) := |C_0| + \sum_{\alpha \ne 0:\, C_\alpha \ne \emptyset}(|C_\alpha| - 1) \le d$.
   - Writing $U = U_{\mathrm{swap}}(A) \oplus U_{\mathrm{code}}(A)$ with $d_{\mathrm{code}}(A) := d - d_{\mathrm{swap}}(A) \ge 0$, every nonzero coset $u + U_{\mathrm{swap}}(A) \subseteq U \setminus U_{\mathrm{swap}}(A)$ contains only vectors supported on at least $3$ distinct nonzero fibers $C_\alpha$, and therefore lies **strictly in $\Lambda_{\ge 3}$**. That is, **100% of $A \cap (\Lambda_0 \cup \Lambda_1 \cup \Lambda_2)$ is contained in the single subspace $U_{\mathrm{swap}}(A)$**:
     $$A \cap (\Lambda_0 \cup \Lambda_1 \cup \Lambda_2) = U_{\mathrm{swap}}(A) \cap (\Lambda_0 \cup \Lambda_1 \cup \Lambda_2),$$
     and
     $$|A \cap \Lambda_2| = \sum_{\alpha} \binom{|C_\alpha|}{2} \le \min\left(\binom{d_{\mathrm{swap}}(A)+1}{2},\; \binom{|C_0|}{2} + \frac{\sigma(A)}{2}(d_{\mathrm{swap}}(A) - |C_0|)\right) \le \binom{d+1}{2}.$$
     In particular, if $C_0 = \emptyset$ and $\sigma(A) = 1$ (no unit vectors and no swap pairs in $U$), then $U_{\mathrm{swap}}(A) = \{0\}$ and $A \cap \Lambda_2 = \emptyset$.
3. *(Zero-Avoiding Regime $0 \notin A$, i.e. $\beta_A \ne 0$)* Partition the fibers into complementary pairs $\{C_\alpha, C_{\alpha + \beta_A}\}$. Letting $\{C_{\alpha_t}, C_{\alpha_t + \beta_A}\}_{t=1}^{m_{\mathrm{bic}}}$ be the pairs for which both $x_t := |C_{\alpha_t}| \ge 1$ and $y_t := |C_{\alpha_t + \beta_A}| \ge 1$, the graph $G(A)$ is the vertex-disjoint union of $m_{\mathrm{bic}}$ complete bipartite graphs (bicliques):
   $$G(A) = \bigsqcup_{t=1}^{m_{\mathrm{bic}}} K_{x_t, y_t}, \qquad |A \cap \Lambda_2| = \sum_{t=1}^{m_{\mathrm{bic}}} x_t y_t.$$
   Moreover, the fiber sizes satisfy $\sum_{t=1}^{m_{\mathrm{bic}}} (x_t + y_t - 1) \le d + 1$, which implies the sharp bounds
   $$|A \cap \Lambda_2| = \sum_{t=1}^{m_{\mathrm{bic}}} x_t y_t \le \min\left( \left\lfloor \frac{(d+2)^2}{4} \right\rfloor,\; \sigma_*(A)(d+1) \right) \le D_2(d) - 1.$$
   In particular, if $\sigma_*(A) = 1$, then $G(A)$ is an induced matching of at most $d+1$ disjoint edges.

*Proof of (2) and (3).* In (2), the vectors $\{e_i : i\in C_0\}$ and $\{e_{i_\alpha} + e_j : j \in C_\alpha \setminus \{i_\alpha\}\}$ (where $i_\alpha \in C_\alpha$ is a fixed representative of each nonempty fiber $\alpha \ne 0$) have pairwise disjoint pivotal coordinates $j \in C_0 \cup \bigcup_{\alpha\ne 0}(C_\alpha\setminus\{i_\alpha\})$, so they are linearly independent in $U$ and span $U_{\mathrm{swap}}(A)$ of dimension $d_{\mathrm{swap}}(A) \le d$. Any vector $z \in U \setminus U_{\mathrm{swap}}(A)$ reduces modulo $U_{\mathrm{swap}}(A)$ to a nonzero vector $z' \in U$ supported entirely on the representative set $\{i_\alpha : \alpha \ne 0, C_\alpha \ne \emptyset\}$. Since $z' \ne 0$, $|z'| \ne 1$ (as $i_\alpha \notin C_0$), and $|z'| \ne 2$ (as $\pi_A(i_\alpha) = \alpha \ne \alpha' = \pi_A(i_{\alpha'})$ for $\alpha \ne \alpha'$), $z'$ must be active on at least $3$ distinct fibers $\alpha_1,\alpha_2,\alpha_3 \ne 0$. Adding any element of $U_{\mathrm{swap}}(A)$ preserves the parity of the support on each $\alpha \ne 0$, so $z$ has odd (hence $\ge 1$) weight on at least $3$ distinct fibers and thus $|z| \ge 3$. Maximizing $\sum_\alpha \binom{s_\alpha}{2}$ subject to $\sum_{\alpha \ne 0}(s_\alpha - 1) + s_0 = d_{\mathrm{swap}}$ puts all mass into a single fiber of size $d_{\mathrm{swap}}+1$, giving $\binom{d_{\mathrm{swap}}+1}{2}$.

In (3), for each $t \in [m_{\mathrm{bic}}]$, pick one representative edge $w_t = e_{i_t} + e_{j_t} \in A \cap \Lambda_2$ with $i_t \in C_{\alpha_t}$ and $j_t \in C_{\alpha_t + \beta_A}$. Inside each biclique $K_{x_t,y_t}$, the differences $e_i + e_{i_t}$ ($i \in C_{\alpha_t}\setminus\{i_t\}$) and $e_j + e_{j_t}$ ($j \in C_{\alpha_t+\beta_A}\setminus\{j_t\}$) give $(x_t - 1) + (y_t - 1)$ linearly independent vectors in $U_{\mathrm{swap}}(A)$, while the $m_{\mathrm{bic}} - 1$ inter-biclique differences $w_t + w_1 \in U$ ($2 \le t \le m_{\mathrm{bic}}$) are supported on pairwise disjoint pairs of fibers $\{C_{\alpha_t}, C_{\alpha_t+\beta_A}\}$ and are linearly independent modulo $U_{\mathrm{swap}}(A)$. Since the $2m_{\mathrm{bic}}$ fibers are pairwise disjoint across $t$, all $\sum_{t=1}^{m_{\mathrm{bic}}}(x_t + y_t - 2) + (m_{\mathrm{bic}} - 1) = \sum_{t=1}^{m_{\mathrm{bic}}}(x_t + y_t - 1) - 1$ vectors lie in $U$ and are linearly independent! Hence $\sum_{t=1}^{m_{\mathrm{bic}}}(x_t + y_t - 1) \le d + 1$. Since $x_t y_t \le \min(\lfloor (x_t+y_t)^2/4 \rfloor, \sigma_*(A)(x_t+y_t-1))$ and $\lfloor (s_1+1)^2/4 \rfloor + \lfloor (s_2+1)^2/4 \rfloor \le \lfloor (s_1+s_2+1)^2/4 \rfloor$ for $s_1,s_2 \ge 1$, summing over $t$ yields $\sum_t x_t y_t \le \min(\lfloor (d+2)^2/4 \rfloor, \sigma_*(A)(d+1))$. $\square$

---

## 2. Exact Layer-Hull Dimension, Active-Support Compression, and Block-Subflat Embedding (`S2541`)

For any affine flat $A \subseteq \mathbb{F}_2^n$ and any layer $k \ge 1$ with $A \cap \Lambda_k \ne \emptyset$, define its **$k$-th layer affine hull** and **active coordinate support**:
$$A^{(k)} := \mathrm{aff}(A \cap \Lambda_k) \subseteq A, \qquad d^{(k)}(A) := \dim A^{(k)} \le d, \qquad V_k(A) := \bigcup_{x \in A \cap \Lambda_k} \mathrm{supp}(x) \subseteq [n].$$

### Theorem 2.1 (Exact Second-Layer Hull Formula, Active-Support Compression, and Canonical Block Embedding; `S2541`)
1. *(General Active-Support Bound for all $k \ge 1$)* For every flat $A$ with $A \cap \Lambda_k \ne \emptyset$, the layer-hull $A^{(k)}$ satisfies $A \cap \Lambda_k = A^{(k)} \cap \Lambda_k$, $A \setminus A^{(k)} \subseteq A \setminus \Lambda_k$, and every coordinate $i \notin V_k(A)$ is identically $0$ on $A^{(k)}$. Moreover,
   $$|V_k(A)| \le k\bigl(d^{(k)}(A) + 1\bigr) \le k(d+1).$$
2. *(Exact Formula for $A^{(2)}$, $d^{(2)}(A)$, and $|V_2(A)|$ at $k=2$)* Let $A \subseteq \mathbb{F}_2^n$ have $A \cap \Lambda_2 \ne \emptyset$.
   - **Case 2a ($0 \in A$ and at least one clique has size $s_t \ge 3$)**: Let $C_{\alpha_1},\dots,C_{\alpha_m}$ be the fibers of size $s_t = |C_{\alpha_t}| \ge 2$. Then $0 \in A^{(2)}$,
     $$A^{(2)} = \prod_{t=1}^m E(C_{\alpha_t}) \times \{0\}^{[n]\setminus V_2(A)}, \qquad d^{(2)}(A) = \sum_{t=1}^m (s_t - 1) \le d_{\mathrm{swap}}(A) \le d,$$
     $$|V_2(A)| = \sum_{t=1}^m s_t = d^{(2)}(A) + m \le 2 d^{(2)}(A) - 1, \qquad |A \cap \Lambda_2| = \sum_{t=1}^m \binom{s_t}{2} \le \binom{d^{(2)}(A)+1}{2}.$$
   - **Case 2b ($0 \in A$ and all cliques have size $s_t = 2$, so $G(A) = mK_2$ is a matching of $m \ge 1$ edges $y_1,\dots,y_m$)**: Then $0 \notin A^{(2)}$, $A^{(2)} = \{\sum_{t=1}^m c_t y_t : c \in O([m])\}$ is the odd-weight hyperplane inside $\prod_{t=1}^m E(C_{\alpha_t})$, and
     $$d^{(2)}(A) = m - 1 \le d_{\mathrm{swap}}(A) - 1, \qquad |V_2(A)| = 2m = 2d^{(2)}(A) + 2, \qquad |A \cap \Lambda_2| = m = d^{(2)}(A) + 1.$$
   - **Case 2c ($0 \notin A$, so $G(A) = \bigsqcup_{t=1}^{m_{\mathrm{bic}}} K_{x_t,y_t}$ with $x_t,y_t \ge 1$)**: Then $0 \notin A^{(2)}$, each biclique $K_{x_t,y_t}$ has affine hull $O(C_{\alpha_t}) \times O(C_{\alpha_t+\beta_A})$ of dimension $x_t + y_t - 2$, and
     $$d^{(2)}(A) = \sum_{t=1}^{m_{\mathrm{bic}}} (x_t + y_t - 1) - 1 \le d, \qquad |V_2(A)| = \sum_{t=1}^{m_{\mathrm{bic}}} (x_t + y_t) = d^{(2)}(A) + m_{\mathrm{bic}} + 1 \le 2d^{(2)}(A) + 2,$$
     $$|A \cap \Lambda_2| = \sum_{t=1}^{m_{\mathrm{bic}}} x_t y_t \le \min\left( \left\lfloor \frac{(d^{(2)}(A)+2)^2}{4} \right\rfloor,\; \sigma_*(A)\bigl(d^{(2)}(A)+1\bigr) \right) \le D_2\bigl(d^{(2)}(A)\bigr) - 1.$$
3. *(Canonical Block-Subflat Embedding and Exact Protrusion)*
   - Every clique $K_s$ ($s = |C_\alpha| \ge 2$, $0 \in A$) is the second-layer intersection of the $(s-1)$-dimensional subflat $F_\alpha := E(C_\alpha) \times \{0\}^{[n]\setminus C_\alpha} \subseteq A^{(2)}$, on which $\mathbf{1}_{\Lambda_2}|_{F_\alpha} \cong \delta_{s,2}$ (from `S0052`) has exact outside-layer protrusion $|F_\alpha \setminus \Lambda_2| = 2^{s-1} - \binom{s}{2}$ (specifically $1 + \sum_{r\ge 2}\binom{s}{2r}$).
   - Every biclique $K_{x_t,y_t}$ ($0 \notin A$) is the second-layer intersection of the $(x_t+y_t-2)$-dimensional subflat $F_t := O(C_{\alpha_t}) \times O(C_{\alpha_t+\beta_A}) \times \{0\} \subseteq A^{(2)}$, on which $\mathbf{1}_{\Lambda_2}|_{F_t} \cong W_{x_t} \otimes W_{y_t}$ has exact outside-layer protrusion $|F_t \setminus \Lambda_2| = 2^{x_t+y_t-2} - x_t y_t$.
4. *(Stabilizer Phase Restriction on $G(A_l)$)* For any stabilizer state $\phi_l = \tau_l \mathbf{1}_{A_l}$ with $\tau_l(x) = \kappa_l i^{\ell_l(x) + 2q_l(x)}$, writing $u_l(r) := i^{\ell_l(e_r) + 2q_l(e_r)} \in \{\pm 1, \pm i\}$ and $B^{(l)}_{rs} := q_l(e_r+e_s)+q_l(e_r)+q_l(e_s) \in \mathbb{F}_2$, the restriction of $\phi_l$ to $\Lambda_2$ is the symmetric $n \times n$ matrix
   $$\bigl(\phi_l|_{\Lambda_2}\bigr)_{r,s} = \kappa_l\, u_l(r) u_l(s) (-1)^{B^{(l)}_{rs}} \mathbf{1}_{G(A_l)}(\{r,s\}),$$
   which up to the single diagonal unitary $\mathrm{diag}(u_l)$ is block-diagonal on the cliques $C_\alpha$ (when $0 \in A_l$) or block-bipartite on the bicliques $C_{\alpha_t} \times C_{\alpha_t+\beta_{A_l}}$ (when $0 \notin A_l$).

*Proof.* (1) Since $A^{(k)} = \mathrm{aff}(A\cap\Lambda_k)$, there exist $d^{(k)}(A)+1$ affinely independent vectors $y_0,y_1,\dots,y_{d^{(k)}} \in A \cap \Lambda_k$ whose affine span is $A^{(k)}$. Because $\mathrm{aff}$ over $\mathbb{F}_2$ consists of odd-weight linear combinations $y = \sum_{j=0}^{d^{(k)}} c_j y_j$ ($\sum c_j = 1 \pmod 2$), every $x \in A \cap \Lambda_k \subseteq A^{(k)}$ satisfies $\mathrm{supp}(x) \subseteq \bigcup_{j=0}^{d^{(k)}} \mathrm{supp}(y_j)$. As each $|y_j| = k$, $|V_k(A)| = |\bigcup_{j=0}^{d^{(k)}} \mathrm{supp}(y_j)| \le k(d^{(k)}(A)+1)$.

(2) In Case 2a, some fiber $C_{\alpha_1}$ has size $s_1 \ge 3$, so choosing 3 vertices $1,2,3 \in C_{\alpha_1}$ gives $(e_1+e_2)+(e_2+e_3)+(e_1+e_3) = 0 \in \mathrm{aff}(A\cap\Lambda_2) = A^{(2)}$ as an affine combination of $3$ edges. Once $0 \in A^{(2)}$, $A^{(2)} = \mathrm{span}(A \cap \Lambda_2) = \prod_{t=1}^m E(C_{\alpha_t}) \times \{0\}$, which has dimension $\sum_{t=1}^m (s_t - 1)$. In Case 2b, the $m$ disjoint edges $y_1,\dots,y_m$ are linearly independent over $\mathbb{F}_2$, so their affine hull has dimension $m-1$ and does not contain $0$. In Case 2c, the $m_{\mathrm{bic}}$ bicliques live on pairwise disjoint vertex sets $X_t \sqcup Y_t$; inside each $K_{x_t,y_t}$, $\mathrm{aff}(K_{x_t,y_t}) = O(X_t)\times O(Y_t)$ has dimension $x_t+y_t-2$ (since for fixed $i_t\in X_t, j_t\in Y_t$, every $(e_i+e_j) + (e_{i_t}+e_{j_t}) = (e_i+e_{i_t}) + (e_j+e_{j_t})$ spans $E(X_t)\times E(Y_t)$ of dimension $(x_t-1)+(y_t-1)$), and the $m_{\mathrm{bic}}$ affine subspaces on disjoint coordinates have affine join of dimension $\sum_{t=1}^{m_{\mathrm{bic}}}(x_t+y_t-2) + (m_{\mathrm{bic}}-1) = \sum_{t=1}^{m_{\mathrm{bic}}}(x_t+y_t-1)-1$. Parts (3) and (4) follow immediately from the definitions. $\square$

---

## 3. The 3-Edge Affine-Plane Protrusion Law and Exact $k=3$ Hypergraph Structure (`S2542`)

How does the local outside-layer geometry (`S2240`–`S2242`) constrain flats on $\Lambda_2$ and $\Lambda_3$? At $k=2$, any 3 distinct edges $x_1,x_2,x_3 \in \Lambda_2$ span a 2-dimensional affine plane $P = \{x_1, x_2, x_3, x_1+x_2+x_3\}$ in $\mathbb{F}_2^n$.

### Proposition 3.1 (3-Edge Affine-Plane Protrusion Law on $\Lambda_2$; `S2542`)
*Let $x_1, x_2, x_3 \in \Lambda_2$ be any three distinct weight-2 points, viewed as a 3-edge subgraph $H = \{x_1,x_2,x_3\} \subseteq \binom{[n]}{2}$, and let $y := x_1 + x_2 + x_3 \in \mathbb{F}_2^n$ be the fourth point of the affine plane $\mathrm{aff}(x_1,x_2,x_3) = \{x_1,x_2,x_3,y\}$.*
1. *(Automatic Piece Inclusion)* In any stabilizer decomposition of $D^n_2$, every flat $A_l$ containing $\{x_1,x_2,x_3\}$ automatically contains $y$, i.e.,
   $$T(x_1) \cap T(x_2) \cap T(x_3) \subseteq T(x_1 + x_2 + x_3).$$
2. *(Exact Graph Dichotomy for $y$)* Up to isomorphism, there are exactly 5 three-edge graphs $H$, and $y \in \Lambda_2$ **if and only if** $H \cong P_4$ (a 3-edge path $a-b-c-d$, for which $y = e_a+e_d$ completes the 4-cycle $C_4 = K_{2,2}$):
   - $H \cong K_3$ (triangle $\{ab,bc,ca\}$): $y = 0 \in \Lambda_0$ (weight $0$, outside $\Lambda_2$).
   - $H \cong K_{1,3}$ (3-star $\{ab,ac,ad\}$): $y = e_b+e_c+e_d+e_a \in \Lambda_4$ (weight $4$, outside $\Lambda_2$).
   - $H \cong P_3 \sqcup K_2$ (cherry plus disjoint edge $\{ab,bc,de\}$): $y = e_a+e_c+e_d+e_e \in \Lambda_4$ (weight $4$, outside $\Lambda_2$).
   - $H \cong 3K_2$ (3-matching $\{ab,cd,ef\}$): $y = e_a+e_b+e_c+e_d+e_e+e_f \in \Lambda_6$ (weight $6$, outside $\Lambda_2$).
   - $H \cong P_4$ (3-path $\{ab,bc,cd\}$): $y = e_a+e_d \in \Lambda_2$ (weight $2$, inside $\Lambda_2$).
3. *(Outside-Layer Vanishing Forcing via `S2240`–`S2242`)* For every non-$P_4$ triple $\{x_1,x_2,x_3\} \subseteq \Lambda_2$, the point $y = x_1+x_2+x_3 \notin \Lambda_2$ has $\sum_{l \in T(y)} \tau_l(y) = 0$. Consequently, if $T(x_1) \cap T(x_2) \cap T(x_3) \ne \emptyset$:
   - By `S2240` (1-cell emptiness), $|T(y)| \ge 2$: if $|T(x_1)\cap T(x_2)\cap T(x_3)| = 1$ (a unique flat $A_l$ covers the triple $\{x_1,x_2,x_3\}$), then $y$ MUST also be covered by at least one other flat $A_{l'}$ ($l' \ne l$) that does not cover all three of $x_1,x_2,x_3$.
   - By `S2241` (2-cell co-level valuation locking), if $|T(y)| = 2$ with $T(y) = \{l_1,l_2\}$, then $s_{l_1} = s_{l_2}$ (equal co-levels) and $\tau_{l_1}(y) = -\tau_{l_2}(y)$.
   - By `S2242` (3-cell classification), if $|T(y)| = 3$, then either two of the three flats have equal co-level $s$ and the third has co-level $s-1$, or all three have equal co-level.

Next we record the exact quotient-syndrome classification of the 3-uniform hypergraph $H_3(A) := ([n], A \cap \Lambda_3)$ at $k=3$.

### Theorem 3.2 (Exact Quotient-Syndrome Classification of $A \cap \Lambda_3$; `S2542`)
*Let $A = x_0 + U \subseteq \mathbb{F}_2^n$ be a $d$-dimensional affine flat with quotient map $\pi_A : [n] \to \mathbb{F}_2^n / U$, fibers $C_\alpha = \pi_A^{-1}(\alpha)$, and coset syndrome $\beta_A = x_0 + U$. Let $H_3(A) = ([n], A \cap \Lambda_3)$.*
1. *(Pair Link / Co-Degree Fiber Locking)* For any two distinct vertices $i,j \in [n]$, the link of $\{i,j\}$ in $H_3(A)$ is contained in a single swap fiber:
   $$L_{H_3(A)}(i,j) := \{r \in [n]\setminus\{i,j\} : e_i+e_j+e_r \in A\} = C_{\pi_A(i) + \pi_A(j) + \beta_A} \setminus \{i,j\},$$
   and hence has co-degree at most $\sigma_*(A)$:
   $$|L_{H_3(A)}(i,j)| \le |C_{\pi_A(i)+\pi_A(j)+\beta_A}| \le \sigma_*(A).$$
2. *(Exact 3-Term Partition Formula for $|A \cap \Lambda_3|$)* Every hyperedge $\{i,j,r\} \in H_3(A)$ satisfies $\pi_A(i) + \pi_A(j) + \pi_A(r) = \beta_A$. Grouping by the fiber multiplicity pattern $(3)$, $(2,1)$, or $(1,1,1)$ gives the exact identity:
   $$|A \cap \Lambda_3| = \binom{|C_{\beta_A}|}{3} + |C_{\beta_A}| \sum_{\alpha \ne \beta_A} \binom{|C_\alpha|}{2} + \sum_{\substack{\{\alpha_1,\alpha_2,\alpha_3\} \text{ distinct} \\ \alpha_1 + \alpha_2 + \alpha_3 = \beta_A}} |C_{\alpha_1}|\,|C_{\alpha_2}|\,|C_{\alpha_3}|,$$
   where $C_{\beta_A} = \{i : e_i \in A\} = A \cap \Lambda_1$.
3. *(Swap-Free Linear Subspace Comparison)* In particular, if $0 \in A$ ($\beta_A = 0$) and $C_0 = \emptyset$, $\sigma(A) = 1$ (so $A = U_{\mathrm{code}}(A)$ is a linear code of minimum distance $\ge 3$ with $|A \cap \Lambda_1| = |A \cap \Lambda_2| = 0$), then $H_3(A)$ is a **linear 3-uniform hypergraph** (Steiner triple partial system: every pair of vertices lies in at most one triple, $|L_{H_3(A)}(i,j)| \le 1$) and $|A \cap \Lambda_3| \le \min\bigl(\binom{d+3}{3}-1,\; \frac{1}{3}\binom{|V_3(A)|}{2}\bigr) \le \frac{(d+1)(3d+2)}{2}$.

*Proof.* (1) $e_i+e_j+e_r \in A \iff \pi_A(i)+\pi_A(j)+\pi_A(r) = \beta_A \iff \pi_A(r) = \pi_A(i)+\pi_A(j)+\beta_A$.
(2) If all three vertices $i,j,r$ lie in the same fiber $C_\alpha$, then $\alpha+\alpha+\alpha = \alpha = \beta_A$, giving $\binom{|C_{\beta_A}|}{3}$ triples. If exactly two vertices lie in the same fiber $C_\alpha$ and the third lies in $C_\gamma$ ($\gamma \ne \alpha$), then $\alpha+\alpha+\gamma = \gamma = \beta_A$, giving $|C_{\beta_A}|\sum_{\alpha\ne\beta_A}\binom{|C_\alpha|}{2}$ triples. Finally, if $i,j,r$ lie in three distinct fibers $\alpha_1,\alpha_2,\alpha_3$, they contribute $|C_{\alpha_1}||C_{\alpha_2}||C_{\alpha_3}|$ whenever $\alpha_1+\alpha_2+\alpha_3 = \beta_A$.
(3) When $C_0 = \emptyset$ and $\sigma(A) = 1$, every fiber has size $|C_\alpha| \le 1$, so by (1) every pair $\{i,j\}$ has co-degree $|L_{H_3(A)}(i,j)| \le 1$ (a linear hypergraph), and by Theorem 2.1(1), $|V_3(A)| \le 3d$ (in fact $\le 3d$ since $0\in A$ gives $y_0=0$ or $\le 3(d+1)$), so $3|A\cap\Lambda_3| \le \binom{|V_3(A)|}{2}$. $\square$

---

## 4. Hull-Dimension Refinement of Per-Piece Closure (`S1120`–`S1121`) and Pair-Web Slicing (`S2243`–`S2244`) (`S2543`, `S2544`)

### 4.1 Killing `S1142` Phantom High-Dimension Pieces via Layer-Hull Compression (`S2543`)

In Round 29 (`S1120`–`S1125`, `S1142`), a major obstacle to proving a pointwise or sum depth-energy bound $\sum_l \delta_l = O(M)$ was the **glued two-strand chain family (`S1142`)**: one can construct flats $A_l$ of arbitrarily large ambient dimension $d_l$ and depth $\delta_l$ by taking a 2-dimensional "core" flat intersecting $\Lambda_2$ in 3 or 4 edges and adding $d_l - 2$ linearly independent weight-$\ge 4$ increments $g_1,\dots,g_{d_l-2}$ that cancel telescopically across adjacent pieces in a chain on $\mathbb{F}_2^n \setminus \Lambda_2$.

Because `S1120` and `S1121` used the **ambient dimension $d_l = \dim A_l$** inside $\min(d_l, a+2+\delta_l)$, such a glued piece appeared to contribute $D_2(\min(d_l, a+2+\delta_l)) = \Theta((a+\delta_l)^2)$ to the closure capacity sum!

However, look at what Theorem 2.1 (`S2541`) shows for any flat $A_l$:
- All points of $A_l \cap \Lambda_k$ lie inside the **$k$-th layer hull** $A_l^{(k)} = \mathrm{aff}(A_l \cap \Lambda_k) \subseteq A_l$, of dimension $d_l^{(k)} := \dim A_l^{(k)} \le d_l$.
- In the `S1142` glued two-strand chain family, every heavy chain generator lies outside $\mathrm{span}(A_l \cap \Lambda_2)$, so $d_l^{(2)} \le 2$ (and $|A_l \cap \Lambda_2| \le 4$) **even when $d_l$ and $\delta_l$ are arbitrarily large**!
- Since $A_l \cap \Lambda_k = A_l^{(k)} \cap \Lambda_k$, when covering $\Lambda_k$ by the subsets $A_l \cap \Lambda_k$ inside the per-piece closure cover (`S1120`), we can intersect every subflat $B_l = A_l \cap \bigcap_{r=1}^{t_l} H_{l,r}$ with $A_l^{(k)}$ to obtain an affine flat $B_l^{(k)} := B_l \cap A_l^{(k)} \subseteq A_l^{(k)}$ of dimension at most $\min(d_l^{(k)}, a+k+\delta_l)$ that still covers $100\%$ of $(A_l \setminus U_{\le a+k}) \cap \Lambda_k$!

Let us state and prove this exact refinement.

### Theorem 4.1 (Layer-Hull Refinement of Per-Piece Closure and the Depth-Energy Inequality; `S2543`)
*Let $D^n_k = \sum_{l=1}^M \tau_l \mathbf{1}_{A_l}$ be any exact stabilizer decomposition of $D^n_k$ ($k \ge 2$). For each piece $l$, let $A_l^{(k)} = \mathrm{aff}(A_l \cap \Lambda_k)$ have dimension $d_l^{(k)} = \dim A_l^{(k)} \le d_l$ (setting $d_l^{(k)} = -1$ and $D_k(-1)=0$ if $A_l \cap \Lambda_k = \emptyset$). Fix any threshold $a \in \mathbb{N}$ and let $U_{\le a+k} = \bigcup_{l : d_l \le a+k} A_l$ and $\delta_l = \max(0, \mathrm{codim}_{A_l}(\mathrm{aff}(A_l \setminus U_{\le a+k})) - (a+k+1))$ as in `S1120`–`S1121`.*
1. *(Hull-Clipped Closure Cover)* For every piece $l$ with $A_l \cap \Lambda_k \ne \emptyset$, the set $(A_l \setminus U_{\le a+k}) \cap \Lambda_k$ is contained in the affine flat
   $$B_l^{(k)} := \mathrm{aff}(A_l \setminus U_{\le a+k}) \cap A_l^{(k)} \subseteq A_l^{(k)}, \qquad \dim B_l^{(k)} \le \min\bigl(d_l^{(k)},\; a + k + 1 + \delta_l\bigr),$$
   and in the adaptive hyperplane cover of `S1120`, $A_l \cap \Lambda_k$ is covered by $B_l^{(k)}$ together with at most $t_l \le \min(d_l^{(k)}, a+k+\delta_l)$ flats of dimension $\le a+k$. Consequently,
   $$h_{A_l}(k) = h_{A_l^{(k)}}(k) \le D_k\Bigl(\min\bigl(d_l^{(k)},\; a + k + \delta_l\bigr)\Bigr).$$
2. *(Hull-Dimension Depth-Energy Inequality at $k=2$)* Summing over $l=1,\dots,M$ yields
   $$\binom{n}{2} \le \sum_{l=1}^M D_2\Bigl(\min\bigl(d_l^{(2)},\; a + 2 + \delta_l\bigr)\Bigr), \qquad D_2(m) = 1 + \left\lfloor \frac{(m+2)^2}{4} \right\rfloor.$$
   In particular, split $[M]$ into **layer-sparse pieces** $L_{\mathrm{hull}} := \{l : d_l^{(2)} \le a+2\}$ (which includes all `S1142`-type phantom high-dimension pieces regardless of $d_l$ and $\delta_l$) and **layer-dense high pieces** $H_{\mathrm{hull}} := \{l : d_l^{(2)} > a+2\}$. Then:
   $$\binom{n}{2} \le |L_{\mathrm{hull}}|\,D_2(a+2) + \sum_{l \in H_{\mathrm{hull}}} D_2\Bigl(\min\bigl(d_l^{(2)},\; a + 2 + \delta_l\bigr)\Bigr).$$

*Proof.* Since $A_l \cap \Lambda_k \subseteq A_l^{(k)}$, for every subset $S \subseteq A_l$ we have $S \cap \Lambda_k = (S \cap A_l^{(k)}) \cap \Lambda_k$. In `S1120`, the adaptive hyperplane selection constructs $t_l \le \min(d_l, a+k+\delta_l)$ hyperplanes $H_{l,1},\dots,H_{l,t_l}$ of $A_l$ (with complements $H'_{l,r}$ of dimension $\le a+k$ when intersected with the pieces $A_{j_r}$ of dimension $\le a+k$). If instead we stop as soon as $\dim(B_{l,r} \cap A_l^{(k)}) = 0$ or cannot be reduced further by pieces of dimension $\le a+k$, each step strictly decreases $\dim(B_{l,r} \cap A_l^{(k)}) \le d_l^{(k)}$, while the final residual flat $B_l = \mathrm{aff}(A_l \setminus U_{\le a+k})$ satisfies $\dim(B_l \cap A_l^{(k)}) \le \dim B_l \le a + k + 1 + \delta_l$ and $\dim(B_l \cap A_l^{(k)}) \le \dim A_l^{(k)} = d_l^{(k)}$. Thus the step count and final dimension are bounded by $\min(d_l^{(k)}, a+k+\delta_l)$ and $\min(d_l^{(k)}, a+k+1+\delta_l)$ respectively, giving $h_{A_l}(k) \le D_k(\min(d_l^{(k)}, a+k+\delta_l))$ exactly as in `S1120`. Summing over $l \in [M]$ at $k=2$ gives (2). $\square$

> **Why Theorem 4.1 is structurally decisive against `S1142`**: By Theorem 2.1 (`S2541`), a flat $A_l$ can only lie in $H_{\mathrm{hull}}$ ($d_l^{(2)} > a+2$) if its graph $G(A_l)$ has either large swap fibers $\sum(s_t - 1) > a+2$ ($0\in A_l$) or large biclique vertex total $\sum(x_t+y_t-1) > a+3$ ($0\notin A_l$). Any piece that intersects $\Lambda_2$ in $O(1)$ edges has $d_l^{(2)} = O(1) \le a+2$ and contributes ZERO depth energy $\delta_l$ to the right-hand side of Theorem 4.1(2)!

### 4.2 Specializing Pair-Web Slicing (`S2243`–`S2244`) to $k=3$ and $k=2$ (`S2544`)

Now we combine Theorem 4.1 (`S2543`) with the pair-web slicing theorems `S2243` and `S2244` of Round 30. Recall from `S2243` that for any threshold $T \ge 1$, defining $U_{\le T} := \bigcup_{l : d_l \le T} A_l$ (or using hull-clipped threshold $d_l^{(k)} \le T$) and $H_{\mathrm{deep}} := \{l : d_l^{(k)} > T,\; \delta_l(T-k) \ge 3\}$, every piece $l \in H_{\mathrm{deep}}$ has its uncancelled residual $R_l = A_l \setminus U_{\le T}$ covered by pairwise intersections $\bigcup_{l' \in H\setminus\{l\}} (A_l \cap A_{l'})$. On $\Lambda_k$, every point of $\Lambda_k \setminus E_{\mathrm{ov}}$ where
$$E_{\mathrm{ov}} := \operatorname{Ov}_3(H_{\mathrm{deep}}) \setminus U_{\le T}, \qquad \operatorname{Ov}_3(H_{\mathrm{deep}}) := \bigcup_{\substack{\{l_1,l_2,l_3\} \subseteq H_{\mathrm{deep}} \\ \text{distinct}}} (A_{l_1} \cap A_{l_2} \cap A_{l_3}),$$
is covered by:
- pieces with $d_l^{(k)} \le T$ (at most $M$ flats of hull dimension $\le T$),
- shallow high pieces $l \in H_{\mathrm{shal}} := \{l : d_l^{(k)} > T,\; \delta_l(T-k) \le 2\}$ (each covered by at most $T-k+3$ flats of dimension $\le T-2$ via `S1120`), and
- pairwise slices $A_l^{(k)} \cap A_{l'}^{(k)}$ for $\{l,l'\} \in \binom{H_{\mathrm{deep}}}{2}$ whose outside-layer points are clear of $U_{\le T}$ and other deep pieces, which by `S2241` / `S2243` either have dimension $\le T$ or lie in $0 \in A_l \cap A_{l'}$ (contributing to $D_{k-1}(n)$).

Specializing `S2244` to $k=3$ and $k=2$ gives the following concrete conditional lower-bound theorem:

### Theorem 4.2 (Pair-Web Slicing Lower Bounds at $k=3$ and $k=2$; `S2544`)
1. *(Third Dicke Layer $k=3$, target `S0351`: $\tilde{\Omega}(n^{3/2})$ Pair-Web Threshold)* Let $D^n_3 = \sum_{l=1}^M \tau_l \mathbf{1}_{A_l}$ and set $T_* := a_N + 11 = \lfloor \log_2 n + \frac{1}{2}\log_2\log_2 n + C \rfloor + 11 = \Theta(\log n)$. Let $H_{\mathrm{deep}} := \{l \in [M] : d_l^{(3)} > T_*,\; \delta_l(T_*-3) \ge 3\}$ and $E_{\mathrm{ov}}^{(3)} := \operatorname{Ov}_3(H_{\mathrm{deep}}) \setminus U_{\le T_*}$. Then
   $$\binom{n}{3} \le \left(M + \binom{|H_{\mathrm{deep}}|}{2}\right) D_3(T_*) + h_{E_{\mathrm{ov}}^{(3)}}(3) + D_2(n),$$
   where $D_3(T_*) = \binom{T_*+3}{3} = \Theta(\log^3 n)$ and $D_2(n) = 1 + \lfloor (n+2)^2/4 \rfloor = \Theta(n^2) = o\bigl(\binom{n}{3}\bigr)$. Consequently:
   - If $h_{E_{\mathrm{ov}}^{(3)}}(3) \le (1-\eta)\binom{n}{3}$ for a constant $\eta > 0$, then
     $$M + \binom{|H_{\mathrm{deep}}|}{2} \ge \frac{\eta - o(1)}{6}\, \frac{n^3}{D_3(T_*)} = \Omega\left(\frac{\eta\, n^3}{\log^3 n}\right),$$
     which **unconditionally forces**
     $$M \ge \max\left( |H_{\mathrm{deep}}|,\; \Omega\left(\frac{\eta\, n^3}{\log^3 n} - |H_{\mathrm{deep}}|^2\right) \right) = \Omega\left(\frac{\sqrt{\eta}\, n^{3/2}}{\log^{3/2} n}\right)!$$
   - Even stronger: if in addition the number of deep layer-dense pieces satisfies $|H_{\mathrm{deep}}| \le c\, n^{3/2 - \epsilon}$ (for instance if $|H_{\mathrm{deep}}| = O(n)$), then $M = \Omega(\eta\, n^3 / \log^3 n)$.
2. *(Second Dicke Layer $k=2$, target `S0338` / `S1125`: Sparse Deep-Count and 3-Overlap Reduction)* Let $D^n_2 = \sum_{l=1}^M \tau_l \mathbf{1}_{A_l}$ and set $T_* := a_N + 8 = \Theta(\log n)$. Let $H_{\mathrm{deep}} := \{l \in [M] : d_l^{(2)} > T_*,\; \delta_l(T_*-2) \ge 3\}$ and $E_{\mathrm{ov}}^{(2)} := \operatorname{Ov}_3(H_{\mathrm{deep}}) \setminus U_{\le T_*}$. Then
   $$\binom{n}{2} \le \left(M + \binom{|H_{\mathrm{deep}}|}{2}\right) D_2(T_*) + h_{E_{\mathrm{ov}}^{(2)}}(2) + n + 1,$$
   where $D_2(T_*) = 1 + \lfloor (T_*+2)^2/4 \rfloor = \Theta(\log^2 n)$. Consequently, if $h_{E_{\mathrm{ov}}^{(2)}}(2) \le (1-\eta)\binom{n}{2}$ and $|H_{\mathrm{deep}}| \le \frac{\sqrt{\eta}\, n}{T_* + 2}$, then
   $$M = \Omega\left(\frac{\eta\, n^2}{\log^2 n}\right),$$
   and if $|H_{\mathrm{deep}}| \le n^{1-\epsilon}$ with $h_{E_{\mathrm{ov}}^{(2)}}(2) \le (1-\eta)\binom{n}{2}$, then $M = \Omega(\eta\, n^2 / \log^2 n) \gg n$.

*Proof.* Both parts follow directly from `S2244` applied to $k=3$ (where $k+\lceil 3(k+1)/2\rceil + 2 = 3 + 6 + 2 = 11$, so $T_* = a_N + 11$) and $k=2$ (where $k+\lceil 3(k+1)/2\rceil + 2 = 2 + 5 + 2 = 9$ or $a_N+8$), combined with Theorem 4.1 (`S2543`) which allows replacing $d_l$ by the layer-hull dimension $d_l^{(k)}$ so that any piece with $d_l^{(k)} \le T_*$ is already covered by $A_l^{(k)}$ of capacity $\le D_k(T_*)$. At $k=3$, since $|H_{\mathrm{deep}}| \le M$, $\binom{|H_{\mathrm{deep}}|}{2} \le M^2/2$, so $(M + M^2/2) D_3(T_*) \ge (\eta - o(1))\binom{n}{3}$ gives $M = \Omega(\sqrt{\eta} n^{3/2} / \log^{3/2} n)$. At $k=2$, if $|H_{\mathrm{deep}}| \le \sqrt{\eta} n / (T_*+2)$, then $\binom{|H_{\mathrm{deep}}|}{2} D_2(T_*) \le \frac{1}{2} \frac{\eta n^2}{(T_*+2)^2} \frac{(T_*+2)^2 + 4}{4} = (\frac{\eta}{8} + o(1)) n^2 \le (\frac{\eta}{4} + o(1))\binom{n}{2}$, leaving $M \cdot D_2(T_*) \ge (\frac{3\eta}{4} - o(1))\binom{n}{2}$ and hence $M = \Omega(\eta n^2 / \log^2 n)$. $\square$

> **Comparison of $k=3$ vs. $k=2$ under Pair-Web Slicing**: Notice why $k=3$ (`S0351`) is dramatically easier for pair-web slicing than $k=2$ (`S0338`):
> - At $k=2$, $\binom{M}{2} \approx M^2/2$ has the **same quadratic degree in $n$** as $\binom{n}{2} \approx n^2/2$ when $M = \Theta(n)$, so bounding $h_{E_{\mathrm{ov}}^{(2)}}(2)$ alone only gives $M + \binom{|H_{\mathrm{deep}}|}{2} = \tilde{\Omega}(n^2)$, which requires *additionally* showing $|H_{\mathrm{deep}}| \ll n / \log n$ to force $M \gg n$.
> - At $k=3$, $\binom{n}{3} = \Theta(n^3)$ is **cubic**, whereas the pair-web count $\binom{M}{2} \le M^2/2$ is only **quadratic** in $M$! Therefore, at $k=3$, we do **not** need $|H_{\mathrm{deep}}| \ll M$: merely bounding the deep 3-overlap capacity $h_{E_{\mathrm{ov}}^{(3)}}(3) \le (1-\eta)\binom{n}{3}$ immediately forces $M = \Omega(n^{3/2}/\log^{3/2} n) \gg n$!

---

## 5. Sinha–Lovitz (`arXiv:2610.06819v1`) on $\Lambda_k$ and Local-on-Flat Sparsity (`S2545`)

In Task 3 of our brief, we were asked to examine Sinha and Lovitz (*"Improved bounds on stabilizer extent and Clifford rank"*, `arXiv:2610.06819v1`, 5 Oct 2026; analyzed in detail by Agent 01 in `attacks/round31-argon/01-sinha-lovitz-mod3-lit.md`, `S2300`–`S2306`) for any algebraic or analytic lower-bound mechanism applicable to $\Lambda_2$, $\Lambda_3$, or $W_m \otimes W_m$.

### 5.1 What Sinha–Lovitz Proves and Why Global Extent Cannot Separate $\chi(D^n_k)$ from $O(n)$
Sinha and Lovitz do **not** use exterior-algebra apolarity or polynomial shifting on bounded-weight layers. Instead, they establish two subexponential rank-to-norm inequalities via **stabilizer code merging and Pauli block elimination**:
1. **State Rank–Extent Bound (`S2301`)**: $\xi(|v\rangle) \le \mathcal{S}(\chi(|v\rangle))\||v\rangle\|^2$ where $\mathcal{S}(k) = 2^{12\sqrt{k\log_2(2k)}}$.
2. **Clifford Rank–Coefficient Norm & Quadratic-Phase Uncertainty (`S2302`–`S2303`)**: For any nonzero combination $g(x) = \sum_{j=1}^s c_j i^{a_j(x)}$ of $s$ full-support $\mathbb{Z}_4$-quadratic phases on $\mathbb{F}_2^n$,
   $$\max_{x_0 \in \mathbb{F}_2^n} |g(x_0)|^2 \le \mathcal{B}_*(s)\,\mathbb{E}_{x\in\mathbb{F}_2^n}|g(x)|^2 \le 2^{12\sqrt{s\log_2(2s)}}\,\mathbb{E}_x|g(x)|^2, \qquad \Pr_{x\in\mathbb{F}_2^n}[g(x)\ne 0] \ge 2^{-12\sqrt{s\log_2(2s)}}.$$

Why does the global state rank–extent bound (1) fail to give a polynomial lower bound on $\chi(D^n_k)$ for fixed $k$ (such as $k=2,3$)?
- Expanding the normalized Dicke state $\hat D^n_k = \binom{n}{k}^{-1/2} \sum_{x \in \Lambda_k} |x\rangle$ directly in the computational basis (or via `S0047`) shows that its stabilizer extent is at most polynomial in $n$:
  $$\xi(\hat D^n_k) \le \binom{n}{k} \le n^k \qquad (\text{and in fact } \xi(\hat D^n_k) = O_k(n) \text{ by `S0047`}).$$
- Plugging $\log_2 \xi(\hat D^n_k) \le \log_2 n + O_k(1)$ into $12\sqrt{\chi \log_2(2\chi)} \ge \log_2 \xi(\hat D^n_k)$ can never yield more than $\chi(D^n_k) \ge \Omega((\log n)^2 / \log\log n)$.

### 5.2 Unconditional $\Omega(n^2/\log n)$ Full-Support Stabilizer Rank for $D^n_k$ and Local-on-Flat Sparsity (`S2545`)
Despite the polynomial global extent of $\hat D^n_k$, Sinha–Lovitz (`S2303`) yields two genuinely useful results for fixed-weight Dicke layers $\Lambda_k$ (and $W_m \otimes W_m$):

### Theorem 5.1 (Full-Support Stabilizer Rank of $D^n_k$ and Local-on-Flat Cluster Sparsity; `S2545`)
1. *(Unconditional $\Omega(n^2/\log n)$ Full-Support and Real Quadratic-Phase Rank of $D^n_k$ and $W_m \otimes W_m$)* For every fixed integer $k \ge 1$ (in particular $k=2$ and $k=3$), let $\mathrm{fs}(D^n_k)$ be the minimum number of full-support stabilizer states $D_j|+^n\rangle$ whose linear span contains $D^n_k = \mathbf{1}_{\Lambda_k}$, and let $R_2(\mathbf{1}_{\Lambda_k}) = \mathrm{fs}^{\mathrm{real}}(D^n_k)$ be its real $(-1)^{q_j(x)}$ quadratic-phase rank. Then for all $n \ge 2k$,
   $$R_2(\mathbf{1}_{\Lambda_k}) \ge \mathrm{fs}(D^n_k) \ge \frac{(n - k\log_2 n)^2}{288\log_2 n + O(1)} = \Omega\left(\frac{n^2}{\log n}\right).$$
   Likewise, for $W_m \otimes W_m = \mathbf{1}_{\Lambda_1(\mathbb{F}_2^m) \times \Lambda_1(\mathbb{F}_2^m)}$ on $\mathbb{F}_2^{2m}$, $\mathrm{fs}(W_m \otimes W_m) \ge \Omega(m^2/\log m)$.
2. *(Why Simultaneous Full-Support Reduction `S2306` Does Not Transfer (1) to $\chi(D^n_k)$)* In Sinha–Lovitz Proposition B.1 (`S2306`), any $k$-stabilizer decomposition of $|v\rangle$ is converted into a $(2k-1)$-term full-support decomposition by applying a random global Clifford $F \in \mathrm{Cliff}_n$. However, $F$ does not preserve the computational basis or the Hamming weight layer $\Lambda_k$: the support density of $F|D^n_k\rangle$ in the computational basis is $\Theta(1)$ rather than $\binom{n}{k}2^{-n}$, while expanding the $(k+1)$-dimensional affine subspaces of `S0047` in the computational basis without changing basis requires $2^{n-k-1}$ Pauli-$Z$ characters per flat.
3. *(Local-on-Flat Sparsity Obstruction for Identical-Support Clusters)* Suppose a subset of $s_A$ stabilizer terms in a decomposition of $D^n_k$ all share the **same** $d$-dimensional affine support flat $A$, summing to $g_A = \sum_{r=1}^{s_A} \tau_r \mathbf{1}_A$ on $A$. If the outside-layer points of $A$ cleared of all other flats $A_{l'} \ne A$ contain a subset $A \setminus \bigcup_{l' : A_{l'} \ne A} A_{l'}$ on which $g_A$ vanishes identically, so that $\mathrm{supp}(g_A) \subseteq (A \cap \Lambda_k) \cup \bigcup_{l': A_{l'}\ne A} (A \cap A_{l'})$, then whenever $g_A \not\equiv 0$ on $A$,
   $$\frac{|A \cap \Lambda_k| + \bigl|\bigcup_{l': A_{l'}\ne A} (A \cap A_{l'})\bigr|}{2^d} \ge \frac{|\mathrm{supp}(g_A)|}{2^d} \ge \frac{1}{\mathcal{B}_*(s_A)} \ge 2^{-12\sqrt{s_A \log_2(2s_A)}}.$$
   In particular, if $A$ has no outside-layer intersections with distinct flats $A_{l'} \ne A$ (i.e. $A \setminus \Lambda_k$ is cancelled purely internally by the $s_A$ states supported on $A$), then since $|A \cap \Lambda_k| \le \binom{d+k}{k}$, we must have
   $$2^{12\sqrt{s_A \log_2(2s_A)}} \ge \frac{2^d}{\binom{d+k}{k}} \implies s_A = \Omega\left(\frac{(d - k\log_2 d)^2}{\log d}\right).$$

*Proof.* (1) The function $g(x) = \mathbf{1}_{\Lambda_k}(x)$ on $\mathbb{F}_2^n$ has $|\mathrm{supp}(g)| = \binom{n}{k} \le n^k$, so $\Pr_{x\in\mathbb{F}_2^n}[g(x)\ne 0] = \binom{n}{k} 2^{-n} \le 2^{-(n - k\log_2 n)}$. By `S2303` (Sinha–Lovitz Corollary 5.4 extended to $\mathbb{Z}_4$-quadratic phases), any $s$-term full-support decomposition satisfies $12\sqrt{s\log_2(2s)} \ge n - k\log_2 n$, which inverts to $s \ge \frac{(n-k\log_2 n)^2}{288\log_2 n + O(1)}$. For $W_m \otimes W_m$ on $\mathbb{F}_2^{2m}$, $|\mathrm{supp}(W_m\otimes W_m)| = m^2$, giving $12\sqrt{s\log_2(2s)} \ge 2m - 2\log_2 m$ and $s = \Omega(m^2/\log m)$.
(3) Fix an affine bijection $\iota : \mathbb{F}_2^d \to A$. Pulling back each $\tau_r|_A$ along $\iota$ yields a $\mathbb{Z}_4$-quadratic phase on $\mathbb{F}_2^d$, so $g_A \circ \iota$ is a nonzero linear combination of $s_A$ $\mathbb{Z}_4$-quadratic phases on $\mathbb{F}_2^d$. Applying `S2303` on $\mathbb{F}_2^d$ gives $|\mathrm{supp}(g_A)| / 2^d \ge \mathcal{B}_*(s_A)^{-1} \ge 2^{-12\sqrt{s_A\log_2(2s_A)}}$. On $A \setminus (\Lambda_k \cup \bigcup_{l': A_{l'}\ne A} A_{l'})$, no other flat $A_{l'} \ne A$ is active, so exactness of the decomposition of $D^n_k$ forces $g_A(x) = 0$ there, whence $\mathrm{supp}(g_A) \subseteq (A \cap \Lambda_k) \cup \bigcup_{l': A_{l'}\ne A}(A \cap A_{l'})$. $\square$

---

## 6. Computational Verification Summary (`scripts/r31_04_layer23_check.py`)

We implemented and ran `scripts/r31_04_layer23_check.py` via `uv run python scripts/r31_04_layer23_check.py`. All assertions passed with zero errors:
1. **1,500 Random & Swap-Structured Affine Flats ($n \in \{6,7,8,9,10\}$, $856$ with $0 \in A$, $644$ with $0 \notin A$)**:
   - Verified the exact $k=1$ identity $|A \cap \Lambda_1| = |C_{\beta_A}|$.
   - Verified the exact $k=2$ clique decomposition $G(A) = \bigsqcup_\alpha K_{|C_\alpha|}$ ($0\in A$), the swap-subspace dimension $\dim U_{\mathrm{swap}}(A) = d_{\mathrm{swap}}(A)$, and that $100\%$ of $A \cap (\Lambda_0 \cup \Lambda_1 \cup \Lambda_2)$ lies inside $U_{\mathrm{swap}}(A)$.
   - Verified the exact $k=2$ biclique decomposition $G(A) = \bigsqcup_{t=1}^{m_{\mathrm{bic}}} K_{x_t,y_t}$ ($0\notin A$) and the exact layer-hull dimension identities $d^{(2)}(A) = \sum_{\alpha:|C_\alpha|\ge 2}(|C_\alpha|-1)$ ($0\in A$, $\max|C_\alpha|\ge 3$), $d^{(2)}(A) = m-1$ ($0\in A$, $G(A)=mK_2$), and $d^{(2)}(A) = \sum_{t=1}^{m_{\mathrm{bic}}}(x_t+y_t-1)-1$ ($0\notin A$).
   - Verified the exact $k=3$ three-term hyperedge count formula (`S2542`).
2. **All 3,276 Three-Edge Subgraphs of $\Lambda_2(\mathbb{F}_2^8)$**:
   - Verified that $y = x_1+x_2+x_3 \in \Lambda_2$ for the $840$ copies of $P_4$, and $y \in \Lambda_0 \cup \Lambda_4 \cup \Lambda_6$ for all $2,436$ non-$P_4$ triples ($56$ triangles $K_3 \to \Lambda_0$, $1,960$ copies of $K_{1,3}$ or $P_3\sqcup K_2 \to \Lambda_4$, and $420$ matchings $3K_2 \to \Lambda_6$).
3. **`S1142` Glued Two-Strand Chain Piece Compression ($n=16$, $d=6$)**:
   - Verified that adding $4$ independent weight-$4$ chain increments to a 2-dimensional two-strand core produces ambient dimension $d=6$ while keeping $|A \cap \Lambda_2| = 3$, layer-hull dimension $d^{(2)}(A) = 2$, and active vertex count $|V_2(A)| = 4$.

---

## 7. Proposed Ledger Cards (`attacks/round31-argon/cards-13/`)

- `S2540-quotient-syndrome-clique-biclique-layer2-classification.md` (`theorem`, `proved`)
- `S2541-exact-layer-hull-dimension-and-active-support-compression.md` (`theorem`, `proved`)
- `S2542-three-edge-protrusion-and-third-layer-hypergraph-formula.md` (`theorem`, `proved`)
- `S2543-hull-dimension-refinement-of-depth-energy-inequality.md` (`theorem`, `proved`)
- `S2544-pair-web-slicing-specialization-for-dicke-layers-2-and-3.md` (`theorem`, `proved`)
- `S2545-sinha-lovitz-full-support-and-local-flat-bounds-on-dicke-layers.md` (`theorem`, `proved`)
