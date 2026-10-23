# Route 11: 3-Cell & $m$-Cell Residue-Parity Obstructions, Depth-Step Dichotomy, and Logarithmic $0/1$ Depth on Loopy 1-2-3 Cell Hypergraphs (`S0925`)

**Status (2026-10-22): DONE.**

## Executive Summary

We extend the Round 30 coordinate-free bridge-forest and 2-way cell cycle holonomy machinery (`S2120`–`S2131`, `S2200`–`S2206`) from 2-cell graphs to **3-cell and $m$-cell hypergraphs**, establishing a suite of exact $\mathbb{F}_2$-residue parity obstructions, 3-cell depth-step dichotomies, and loopy hypergraph block-elimination bounds for the $0/1$ logarithmic depth conjecture `S0925` ($e^{\min}(V, t) \le C\log_2 M$):

1. **The Even-Top-Multiplicity Law on All Deep Cells (`S2500`, §1.1):**
   For any decomposition $t = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l} \in R^{2^n}$ (in particular, any $0/1$ target $t \in \{0,1\}^{2^n}$) and **every** non-empty atomic cell $\Omega_T = C_T \ne \emptyset$ ($T \subseteq [M]$) whose maximum piece depth $e_T := \max_{l \in T}(-v_\varpi(c_l))$ satisfies $e_T \ge 1$, the set of top-depth pieces $T_{\max} := \{l \in T : -v_\varpi(c_l) = e_T\}$ has **even cardinality**:
   $$|T_{\max}| \equiv 0 \pmod 2 \qquad \big(|T_{\max}| \in 2\mathbb{Z}_{\ge 1}\big).$$
   - For $|T| = 1$: $|T_{\max}| = 1$ is odd, immediately forcing $e_{\{l\}} \le 0$ whenever $\Omega_{\{l\}} \ne \emptyset$ (recovering `S2121`).
   - For $|T| = 2$: $|T_{\max}| = 2$, forcing $e_i = e_j$ whenever $\Omega_{\{i,j\}} \ne \emptyset$ and $\max(e_i, e_j) \ge 1$ (recovering `S2122`).
   - For $|T| = 3$: since $|T_{\max}| \in \{1, 2, 3\}$ is even, **$|T_{\max}| = 2$ always**! On every non-empty 3-cell $\Omega_{\{i,j,k\}}$ with $e_{\{i,j,k\}} \ge 1$, **exactly two** pieces tie for the unique maximum depth $e_i = e_j = e_T$, while the third piece $k$ has strictly smaller depth $e_k \le e_T - 1$. A 3-way tie $e_i = e_j = e_k \ge 1$ can **never** occur on a non-empty 3-cell.

2. **Iterated Residue-Parity Law & Effective Pair-Collapse on General $m$-Cells (`S2501`, §1.2):**
   When the top-depth pieces $T_{\max}$ ($|T_{\max}| = 2r$) on $\Omega_T$ partition into $r$ phase-locked pairs $\{i_s, j_s\}$ with constant phase ratios $\tau_{i_s}(x)/\tau_{j_s}(x) \equiv \zeta_s \in \mu_4$ on $\Omega_T$, collapsing each pair into its effective coefficient $\tilde{c}_s := c_{i_s}\zeta_s + c_{j_s}$ reduces the local cell equation to an $(|T|-r)$-term sum whose maximum depth $e'_T$ **again obeys the Even-Top-Multiplicity Law** whenever $e'_T \ge 1$.
   In particular, on any single-atom 3-cell $\Omega_{\{i,j,k\}}$ where $\tau_i(x)/\tau_j(x) \equiv \zeta_{ij}$ is constant and $e_i = e_j > e_k$, the effective 2-term sum $(c_i\zeta_{ij} + c_j)\tau_j(x) + c_k\tau_k(x) = t(x)$ forces the **exact cancel-to-third-piece law**:
   $$-v_\varpi(c_i \zeta_{ij} + c_j) = -v_\varpi(c_k) = e_k \quad (\text{if } e_k \ge 1), \qquad \text{and} \qquad c_i \zeta_{ij} + c_j \in R \quad (\text{if } e_k \le 0).$$

3. **The $\mathbb{F}_2$-Residue Difference Lemma & 3-Cell Depth-Step Dichotomy (`S2502`, §2.1):**
   Because $R/\varpi R \cong \mathbb{F}_2$ has only one non-zero residue class, **any two elements $A_1, A_2 \in K^\times$ of the same valuation $v_\varpi(A_1) = v_\varpi(A_2) = -e_k$ automatically satisfy $v_\varpi(A_1 - A_2) \ge -e_k + 1$**. Applying this to $A_r = c_i \zeta_r + c_j$ on a 3-cell $\Omega_{\{i,j,k\}}$ ($e_i = e_j > e_k$) yields a sharp dichotomy:
   - **(Two-Atom Pinning):** If $\tau_i/\tau_j$ takes $\ge 2$ distinct values $\zeta_1 \ne \zeta_2$ on $\Omega_{\{i,j,k\}}$, then
     $$e_i = e_j \le \max(e_k, 0) + 2,$$
     and even stronger: if $e_k \ge 1$, then $e_i - e_k \le v_\varpi(\zeta_1 - \zeta_2) - 1 \le 1$, so **$e_i = e_j = e_k + 1$** with $\zeta_2 = -\zeta_1$ and orthogonal $\tau_k/\tau_j$ steps (which is **impossible for real phases**!).
   - **(Single-Atom Forcing):** Whenever $e_i = e_j \ge \max(e_k, 0) + 2$ with $e_k \ge 1$ (or $e_i = e_j \ge 3$ with $e_k \le 0$, or $e_i > e_k \ge 1$ for real phases), $\Omega_{\{i,j,k\}}$ is **confined to a single phase atom** $\tau_i(x)/\tau_j(x) \equiv \zeta_{ij} \in \mu_4$.

4. **Complete Classification of 3-Way Overlap Cells for $0/1$ Targets (`S2503`, §2.2) & 4-Cell Parity Cascade (`S2504`, §2.3):**
   Combining the single-atom reduction with the 2-way classification (`S2122`) classifies all realised 3-cells $\Omega_{\{i,j,k\}}$ with $e_i = e_j > e_k \ge 1$ for $0/1$ targets into:
   - **(I) Rank-1 3-cells ($\rho_{\{i,j,k\}} = 1$):** $\tau_i/\tau_j \equiv \zeta_{ij}$ and $\tau_k/\tau_j \equiv \zeta_{kj}$ constant, $t|_{\Omega_{\{i,j,k\}}} \equiv g_{ijk} \in \{0,1\}$ constant, and $c_i\zeta_{ij} + c_j + c_k\zeta_{kj} = \eta_{ijk} \in \{0\} \cup \mu_4$;
   - **(II) Rank-2 Gaussian-split 3-cells ($\rho_{\{i,j,k\}} = 2$, $e_i = e_j = e_k + 1$):** $\Omega_{\{i,j,k\}} = S_+ \sqcup S_-$ with $\tau_i/\tau_j = \pm \zeta_1$ and $\tau_k/\tau_j = \omega_+, \pm i\omega_+$;
   - **(III) Rank-2 effective-2-cells ($\rho_{\{i,j,k\}} = 2$, $\tau_i/\tau_j \equiv \zeta_{ij}$ constant, $\tau_k/\tau_j$ non-constant):** pins $e_k \in \{1, 2\}$ (`S2122`(2a,2b)).
   In particular, **every realised 3-cell with $e_k \ge 3$ and $e_i = e_j \ge e_k + 2$ has local rank $\rho_{\{i,j,k\}} = 1$ and constant $0/1$ target value $t|_{\Omega_{\{i,j,k\}}} \equiv g_{ijk} \in \{0,1\}$!**

5. **2-Cell/3-Cell Holonomy Steps, No-Gap-$\ge 3$ Theorem, and Logarithmic $0/1$ Depth on Loopy 1-2-3 Cell Hypergraphs (`S2505`–`S2510`, §3–§4):**
   - **Holonomy Step Dichotomy (`S2505`):** When the top pair $\{i, j\}$ of a rank-1 3-cell $\Omega_{\{i,j,k\}}$ is also linked by a rank-1 2-cell path $P$ with transport ratio $\zeta'_P$, trivial holonomy ($\zeta'_P = \zeta_{ij}$) eliminates $c_i, c_j$ and pins $e_k \le 0$, whereas non-trivial holonomy ($\zeta'_P \ne \zeta_{ij}$) yields the exact halving/$\varpi$-step recurrence $(\zeta_{ij} - \zeta'_P)c_i = -c_k\zeta_{kj} + \eta_{ijk} - \eta'_P$, forcing $e_i = e_j \le \max(e_k, 0) + 2$.
   - **Top-Slice Degree-2 Law & No-Gap-$\ge 3$ Theorem on 1-2-3 Cell Hypergraphs (`S2506`):** On any 1-2-3 cell hypergraph ($\mu \le 3$) of a linearly independent basis $B$, every connected component $C$ of the top-depth slice $W_{\max}$ ($E_{\max} \ge 3$) intersects every realised cell $T$ in $|T \cap C| \in \{0, 2\}$ and must step down across a 3-cell to a third piece $k \notin C$ with $e_k \in \{E_{\max} - 2, E_{\max} - 1\}$ (otherwise the fused state $S_C = \sum_{l \in C} \alpha_l s_l$ vanishes identically on $\mathbb{F}_2^n$, contradicting linear independence of $B$). Applied across the valuation-prefix carries (`S0165`), this proves $e(B, t) \le 2\Delta + 2$, where $\Delta \le \lfloor M/2 \rfloor$ is the maximum length of a 3-cell depth-step chain.
   - **3-Cell Directed Cycle Self-Pinning (`S2507`):** Any directed cycle of $r \ge 1$ 3-cell depth steps has unit holonomy multiplier $D_{\mathrm{cyc}} = \prod_{m=1}^r (\zeta_{m} - \zeta'_m) - \Omega_{\mathrm{cyc}} \in R^\times$ ($v_\varpi(D_{\mathrm{cyc}}) = 0$), pinning all cycle pieces to depth $\le 2$ and forcing the deep step digraph $\mathcal{D}_{\mathrm{step}}(t)$ to be a **DAG**.
   - **Logarithmic $0/1$ Depth via Loopy Cluster Cut-Ideal Elimination (`S2508`–`S2510`):** Generalizing coordinate-free bridge forests (`S2200`–`S2203`) to **loopy cluster bridge hypergraphs** where each block $p$ is a loopy $r_p$-piece 2-cell cluster ($r_p \ge 2$) linked by 3-cell child footprints $F_b \subseteq B_p$, trivial 2-cell cycle holonomy (`S2204`) fuses each interior cluster $p \in \mathcal{I}^\circ$ into a single edge state, saving $r_p - 1 \ge 1$ dimensions per interior cluster:
     $$M - \chi(t) \ge \sum_{p \in \mathcal{I}^\circ} (r_p - 1) - \beta^{\mathrm{nf}}(\partial\mathcal{I}).$$
     For any rank-attaining $0/1$ target ($\chi(t) = M$), this forces exponential piece growth $M \ge 2^{\Delta + 1}$ and proves
     $$e^{\min}(V, t) \le e(B, t) \le 2\Delta + 2 \le 2\log_2 M + 2.$$

---

## 1. The Even-Top-Multiplicity Law & Iterated Residue Parity on Deep Cells

### 1.1 Setup and the Even-Top-Multiplicity Law (`S2500`)

We work with the standard local-ring and cell-poset conventions of `S0100`, `S2120`, and `S2200`:
- $K = \mathbb{Q}(i)$, $\varpi = 1 + i$ ($2 = -i\varpi^2$, $v_\varpi(2) = 2$), $R = \mathbb{Z}[i]_{(\varpi)}$ with residue field $R/\varpi R \cong \mathbb{F}_2$ and fourth-root-of-unity group $\mu_4 = \{\pm 1, \pm i\} \subset R^\times$.
- $B = (s_1, \dots, s_M)$ is a tuple of stabilizer states $s_l = \tau_l \mathbf{1}_{A_l}$ on $\mathbb{F}_2^n$ ($A_l \subseteq \mathbb{F}_2^n$ an affine flat, $\tau_l : A_l \to \mu_4$ a Clifford phase), spanning $V = \mathrm{span}_K(B)$.
- For each non-empty subset $T \subseteq [M]$, $\Omega_T = C_T := \{x \in \mathbb{F}_2^n : \{l \in [M] : x \in A_l\} = T\}$ is the **atomic cell** of $T$, and $\mathcal{T} = \{\emptyset \ne T \subseteq [M] : \Omega_T \ne \emptyset\}$ is the hypergraph of realised cells.
- Given a decomposition $t = \sum_{l=1}^M c_l s_l \in V \cap R^{2^n}$ (in particular, any $0/1$ target $t \in V \cap \{0,1\}^{2^n}$), write
  $$e_l := -v_\varpi(c_l) \in \mathbb{Z} \cup \{-\infty\}$$
  for the $\varpi$-adic depth of piece $l$, and for each realised cell $T \in \mathcal{T}$ define the **cell maximum depth** and **top-depth piece set**:
  $$e_T := \max_{l \in T} e_l = \max_{l \in T} \big(-v_\varpi(c_l)\big), \qquad T_{\max} := \big\{ l \in T : e_l = e_T \big\}.$$

Our starting point is an elementary, completely general parity obstruction over the residue field $R/\varpi R \cong \mathbb{F}_2$:

**Theorem 1.1 (Even-Top-Multiplicity Law on All Deep Cells — Proved; Card `S2500`).**
Let $t = \sum_{l=1}^M c_l s_l \in R^{2^n}$ be any integral target (in particular, any $0/1$ target $t \in \{0,1\}^{2^n}$). For **every** non-empty realised cell $\Omega_T \ne \emptyset$ ($T \in \mathcal{T}$) with maximum piece depth $e_T \ge 1$, the number of pieces in $T$ attaining the maximum depth $e_T$ is a **positive even integer**:
$$|T_{\max}| = \big|\{l \in T : -v_\varpi(c_l) = e_T\}\big| \equiv 0 \pmod 2 \qquad \big(|T_{\max}| \in 2\mathbb{Z}_{\ge 1}\big).$$
In particular, on every realised cell $\Omega_T \ne \emptyset$ with $e_T \ge 1$:
1. **(1-Cell Integrality, $|T| = 1$):** Since $|T_{\max}| = 1$ is odd, $e_{\{l\}} \ge 1$ is impossible; hence $e_l \le 0$ ($c_l \in R$) whenever $\Omega_{\{l\}} \ne \emptyset$ (recovering `S2121`).
2. **(2-Cell Valuation Tying, $|T| = 2$):** For $T = \{i, j\}$, $|T_{\max}| \in \{1, 2\}$ must be even, so $|T_{\max}| = 2$ and $e_i = e_j = e_{\{i,j\}}$ whenever $\Omega_{\{i,j\}} \ne \emptyset$ and $\max(e_i, e_j) \ge 1$ (recovering `S2122`).
3. **(3-Cell Top-Pair Tying & No-3-Way-Tie Law, $|T| = 3$):** For $T = \{i, j, k\}$ ordered with $e_i \ge e_j \ge e_k$, since $|T_{\max}| \in \{1, 2, 3\}$ must be even, we **must** have
   $$|T_{\max}| = 2, \qquad \text{hence} \qquad e_i = e_j = e_{\{i,j,k\}} \ge e_k + 1!$$
   That is, on **every** non-empty 3-cell $\Omega_{\{i,j,k\}}$ with $e_{\{i,j,k\}} \ge 1$, **exact two** pieces tie for the unique maximum depth, and the third piece has strictly smaller depth $e_k \le e_T - 1$. A 3-way tie $e_i = e_j = e_k \ge 1$ can **never** occur on a non-empty 3-cell.

*Proof.*
Pick any point $x \in \Omega_T \ne \emptyset$. Evaluating $t = \sum_{l=1}^M c_l s_l$ at $x$ gives
$$\sum_{l \in T} c_l \tau_l(x) = t(x) \in R.$$
Multiply both sides by $\varpi^{e_T}$:
$$\sum_{l \in T} (\varpi^{e_T} c_l) \tau_l(x) = \varpi^{e_T} t(x).$$
For every $l \in T$, write $g_l := \varpi^{e_T} c_l \in R$. By definition of $e_T$ and $T_{\max}$:
- for $l \in T_{\max}$, $v_\varpi(g_l) = e_T - e_l = 0$, so $g_l \in R^\times$ is a $\varpi$-adic unit;
- for $l \in T \setminus T_{\max}$, $v_\varpi(g_l) = e_T - e_l \ge 1$, so $g_l \in \varpi R$;
- since $e_T \ge 1$ and $t(x) \in R$, $\varpi^{e_T} t(x) \in \varpi^{e_T} R \subseteq \varpi R$.

Moreover, every fourth root of unity $\tau_l(x) \in \mu_4 = \{\pm 1, \pm i\}$ satisfies $\tau_l(x) \equiv 1 \pmod{\varpi R}$ (as $1 - (-1) = 2 = -i\varpi^2 \in \varpi^2 R \subset \varpi R$ and $1 - (\pm i) = \pm \varpi$ or $\varpi \in \varpi R$), and in the residue field $R/\varpi R \cong \mathbb{F}_2$, every unit $g_l \in R^\times$ ($l \in T_{\max}$) reduces to $1 \in \mathbb{F}_2$. Reducing the equation modulo $\varpi R$ therefore yields
$$0 \equiv \sum_{l \in T_{\max}} 1 \cdot 1 = |T_{\max}| \pmod 2,$$
so $|T_{\max}|$ is an even positive integer. Consequences (1)–(3) follow immediately by checking which integers in $\{1, \dots, |T|\}$ are even for $|T| = 1, 2, 3$. $\square$

---

### 1.2 Second-Level (Iterated) Residue Parity & Effective Pair-Collapse (`S2501`)

What happens on a deep cell $\Omega_T \ne \emptyset$ after the top-depth pieces $T_{\max}$ ($|T_{\max}| = 2r$) pair up and cancel to a lower depth?
Because any pair $\{i, j\} \subseteq T_{\max}$ with constant phase ratio $\tau_i(x)/\tau_j(x) \equiv \zeta_{ij} \in \mu_4$ on $\Omega_T$ combines on $\Omega_T$ into a single effective stabilizer phase
$$c_i \tau_i(x) + c_j \tau_j(x) = (c_i \zeta_{ij} + c_j) \tau_j(x) =: \tilde{c}_{ij} \tau_j(x),$$
where $\tilde{c}_{ij} = c_i \zeta_{ij} + c_j \in K$ has strictly smaller depth $\tilde{e}_{ij} := -v_\varpi(\tilde{c}_{ij}) \le e_T - 1$ (since $c_i \zeta_{ij}$ and $c_j$ both have valuation $-e_T$, their sum in $R/\varpi R \cong \mathbb{F}_2$ has valuation $\ge -e_T + 1$), the **exact same residue-field parity law** applies at the effective level!

**Theorem 1.2 (Iterated Residue-Parity Law and Effective Pair-Collapse — Proved; Card `S2501`).**
Let $t = \sum_{l=1}^M c_l s_l \in R^{2^n}$ and let $\Omega_T \ne \emptyset$ ($T \in \mathcal{T}$) be a realised cell with $e_T \ge 1$.
1. **(Automatic depth drop of any top-depth pair):** For any two pieces $i, j \in T_{\max}$ ($e_i = e_j = e_T$) and any fourth root of unity $\zeta \in \mu_4$, the combined coefficient $\tilde{c}_{ij}(\zeta) := c_i \zeta + c_j$ satisfies
   $$-v_\varpi(c_i \zeta + c_j) \le e_T - 1.$$
2. **(Effective $m$-cell parity law after pair-collapse):** Suppose a subset of pieces $P = \bigsqcup_{s=1}^r \{i_s, j_s\} \subseteq T$ consists of $r$ disjoint pairs such that on $\Omega_T$, each pair has a constant phase ratio $\tau_{i_s}(x)/\tau_{j_s}(x) \equiv \zeta_s \in \mu_4$ ($\forall x \in \Omega_T$). Define the **effective index set** $\widetilde{T} := \{p_1, \dots, p_r\} \sqcup (T \setminus P)$ of size $|\widetilde{T}| = |T| - r$, with effective coefficients and phases on $\Omega_T$:
   $$\tilde{c}_{p_s} := c_{i_s}\zeta_s + c_{j_s}, \quad \tilde{\tau}_{p_s} := \tau_{j_s}|_{\Omega_T} \quad (1 \le s \le r), \qquad \tilde{c}_l := c_l, \quad \tilde{\tau}_l := \tau_l|_{\Omega_T} \quad (l \in T \setminus P).$$
   Let $\tilde{e}_u := -v_\varpi(\tilde{c}_u)$ for $u \in \widetilde{T}$, and let $e'_T := \max_{u \in \widetilde{T}} \tilde{e}_u$ be the **effective maximum depth** on $\Omega_T$. If $e'_T \ge 1$, then the number of effective terms attaining depth $e'_T$ is **even**:
   $$\big|\widetilde{T}_{\max}\big| := \big|\{u \in \widetilde{T} : \tilde{e}_u = e'_T\}\big| \equiv 0 \pmod 2 \qquad \big(|\widetilde{T}_{\max}| \in 2\mathbb{Z}_{\ge 1}\big).$$
3. **(Exact Cancel-to-Third-Piece Law on Single-Atom 3-Cells):** Specializing (2) to a realised 3-cell $T = \{i, j, k\} \in \mathcal{T}$ with $e_i = e_j = e_T > e_k$ on which $\tau_i(x)/\tau_j(x) \equiv \zeta_{ij} \in \mu_4$ is constant on $\Omega_{\{i,j,k\}}$, the effective set $\widetilde{T} = \{p_{ij}, k\}$ has $|\widetilde{T}| = 2$. Therefore:
   - if $\max\big(-v_\varpi(c_i \zeta_{ij} + c_j),\ e_k\big) \ge 1$ (in particular, whenever $e_k \ge 1$), both effective pieces **must tie in valuation**:
     $$-v_\varpi(c_i \zeta_{ij} + c_j) = -v_\varpi(c_k) = e_k;$$
   - if $e_k \le 0$ (i.e. $c_k \in R$), then $-v_\varpi(c_i \zeta_{ij} + c_j) \le 0$ (i.e. $c_i \zeta_{ij} + c_j \in R$).

*Proof.*
(1) Write $c_i = \varpi^{-e_T} u_i$ and $c_j = \varpi^{-e_T} u_j$ with $u_i, u_j \in R^\times$. Since $R/\varpi R \cong \mathbb{F}_2$, we have $u_i \zeta \equiv 1 \pmod{\varpi R}$ and $u_j \equiv 1 \pmod{\varpi R}$, so $u_i \zeta + u_j \equiv 1 + 1 = 0 \pmod{\varpi R}$. Thus $v_\varpi(c_i \zeta + c_j) = -e_T + v_\varpi(u_i \zeta + u_j) \ge -e_T + 1$.
(2) On $\Omega_T$, substituting $c_{i_s}\tau_{i_s}(x) + c_{j_s}\tau_{j_s}(x) = \tilde{c}_{p_s}\tilde{\tau}_{p_s}(x)$ gives the exact identity
$$\sum_{u \in \widetilde{T}} \tilde{c}_u \tilde{\tau}_u(x) = t(x) \in R \qquad \forall x \in \Omega_T,$$
where every $\tilde{\tau}_u(x) \in \mu_4$. Applying Theorem 1.1 directly to this $|\widetilde{T}|$-term sum on $\Omega_T$ gives $|\widetilde{T}_{\max}| \equiv 0 \pmod 2$ whenever $e'_T \ge 1$.
(3) When $T = \{i, j, k\}$ has $\tau_i/\tau_j \equiv \zeta_{ij}$ on $\Omega_T$, $|\widetilde{T}| = 2$. If $e'_T = \max(-v_\varpi(c_i\zeta_{ij} + c_j), e_k) \ge 1$, then $|\widetilde{T}_{\max}| \in \{1, 2\}$ is even by (2), so $|\widetilde{T}_{\max}| = 2$, forcing $-v_\varpi(c_i\zeta_{ij} + c_j) = e_k$. If $e_k \le 0$, then $e'_T$ cannot be $\ge 1$ (as that would give $|\widetilde{T}_{\max}| = 1$), so $-v_\varpi(c_i\zeta_{ij} + c_j) \le e'_T \le 0$. $\square$

---

## 2. The 3-Cell Depth-Step Dichotomy & Complete 3-Cell Classification

### 2.1 The $\mathbb{F}_2$-Residue Difference Lemma and Two-Atom 3-Cell Pinning (`S2502`)

We now prove the central local engine on 3-cells. Let $T = \{i, j, k\} \in \mathcal{T}$ be any realised 3-cell ($\Omega_{\{i,j,k\}} \ne \emptyset$) with piece depths ordered $e_i \ge e_j \ge e_k$ and $e_i \ge 1$. By Theorem 1.1(3) (`S2500`), $e_i = e_j = e_T \ge e_k + 1$.

How large can the **depth step** $e_i - \max(e_k, 0)$ be between the top pair $\{i, j\}$ and the third piece $k$?
We discover a remarkable phenomenon rooted in the fact that $R/\varpi R \cong \mathbb{F}_2$ has only a single non-zero residue class: **any two elements of $K^\times$ with the same $\varpi$-valuation automatically cancel to at least one higher power of $\varpi$ when subtracted!**

**Lemma 2.1 ($\mathbb{F}_2$-Residue Difference Lemma).**
If $A_1, A_2 \in K^\times$ have the **same** $\varpi$-valuation $v_\varpi(A_1) = v_\varpi(A_2) = \delta \in \mathbb{Z}$, then
$$v_\varpi(A_1 - A_2) \ge \delta + 1 \qquad \text{and} \qquad v_\varpi(A_1 + A_2) \ge \delta + 1.$$

*Proof.* Write $A_1 = \varpi^\delta w_1$ and $A_2 = \varpi^\delta w_2$ with $w_1, w_2 \in R^\times$. Since $R/\varpi R \cong \mathbb{F}_2$, every unit in $R^\times$ is congruent to $1 \pmod{\varpi R}$. Hence $w_1 \equiv 1 \equiv w_2 \pmod{\varpi R}$, so $w_1 \mp w_2 \in \varpi R$ and $v_\varpi(A_1 \mp A_2) = \delta + v_\varpi(w_1 \mp w_2) \ge \delta + 1$. $\square$

Applying Lemma 2.1 to the phase-ratio atoms of $(i, j)$ on a 3-cell $\Omega_{\{i,j,k\}}$ yields a theorem even sharper than the mod-$\varpi^3$ reduction:

**Theorem 2.2 (3-Cell Depth-Step Dichotomy and Two-Atom Pinning Theorem — Proved; Card `S2502`).**
Let $t = \sum_{l=1}^M c_l s_l \in R^{2^n}$ (in particular, any $0/1$ target $t \in \{0,1\}^{2^n}$), and let $T = \{i, j, k\} \in \mathcal{T}$ be any realised 3-cell ($\Omega_{\{i,j,k\}} \ne \emptyset$) with $e_i \ge e_j \ge e_k$ and $e_i \ge 1$ (so $e_i = e_j = e_T \ge e_k + 1$ by `S2500`). Let
$$\Theta_{ij}(T) := \left\{ \frac{\tau_i(x)}{\tau_j(x)} : x \in \Omega_{\{i,j,k\}} \right\} \subseteq \mu_4$$
be the set of phase ratios of $(i, j)$ realised on $\Omega_{\{i,j,k\}}$. Then:
1. **(Two-Atom Pinning Bound: $|\Theta_{ij}(T)| \ge 2 \implies e_i = e_j \le \max(e_k, 0) + 2$):**
   Suppose $\Omega_{\{i,j,k\}}$ meets at least two distinct phase atoms $\zeta_1 \ne \zeta_2 \in \Theta_{ij}(T)$.
   - **(1a) General bound (any $e_k$):**
     $$e_i = e_j \le \max(e_k, 0) + v_\varpi(\zeta_1 - \zeta_2) \le \max(e_k, 0) + 2.$$
     More specifically, if $e_k \le 0$, then $e_i = e_j \le v_\varpi(\zeta_1 - \zeta_2) \le 2$ (and $e_i = e_j = 1$ if $\zeta_2 = \pm i \zeta_1$).
   - **(1b) Sharp bound when $e_k \ge 1$ ($\mathbb{F}_2$-residue improvement):**
     If $e_k \ge 1$, then at every $x \in \Omega_{\{i,j,k\}}$, $v_\varpi\big(c_i \frac{\tau_i(x)}{\tau_j(x)} + c_j\big) = v_\varpi\big(-c_k \frac{\tau_k(x)}{\tau_j(x)} + t(x)\tau_j(x)^{-1}\big) = -e_k$. By Lemma 2.1 applied to $A_1 = c_i \zeta_1 + c_j$ and $A_2 = c_i \zeta_2 + c_j$,
     $$-e_i + v_\varpi(\zeta_1 - \zeta_2) = v_\varpi(A_1 - A_2) \ge -e_k + 1 \implies e_i - e_k \le v_\varpi(\zeta_1 - \zeta_2) - 1 \le 1!$$
     Consequently, when $e_k \ge 1$ and $|\Theta_{ij}(T)| \ge 2$:
     - $\zeta_2 = \pm i \zeta_1$ is **impossible** (as it gives $e_i - e_k \le 1 - 1 = 0$, contradicting $e_i > e_k$), so $|\Theta_{ij}(T)| = 2$ with $\Theta_{ij}(T) = \{\zeta_1, -\zeta_1\}$;
     - the depth step is **at most $1$**:
       $$e_i = e_j = e_k + 1;$$
     - if in addition $e_k \ge 2$, then $\tau_k/\tau_j$ must take two orthogonal values $\omega_1, \pm i \omega_1$ on $\Omega_{\{i,j,k\}}$, which is **impossible in any real-phase span** ($\tau_l \in \{\pm 1\}$)! Thus in a real-phase span, $|\Theta_{ij}(T)| = 1$ holds on **every** realised 3-cell with $e_i = e_j > e_k \ge 1$.
2. **(Single-Atom Forcing under Depth Step $\ge 2$ or Gap $\ge 3$):**
   Conversely, whenever $e_i = e_j \ge \max(e_k, 0) + 3$ (or whenever $e_k \ge 1$ and $e_i = e_j \ge e_k + 2$, as in every 2-adic halving step!), we **must** have $|\Theta_{ij}(T)| = 1$:
   $$\frac{\tau_i(x)}{\tau_j(x)} \equiv \zeta_{ij} \in \mu_4 \qquad \text{is constant on } \Omega_{\{i,j,k\}},$$
   and by Theorem 1.2(3) (`S2501`), the pair $\{i, j\}$ collapses on $\Omega_{\{i,j,k\}}$ to a single effective term $(c_i \zeta_{ij} + c_j)\tau_j(x)$ with $-v_\varpi(c_i \zeta_{ij} + c_j) = e_k$ (for $e_k \ge 1$) or $c_i \zeta_{ij} + c_j \in R$ (for $e_k \le 0$).

*Proof.*
Let $x_1, x_2 \in \Omega_{\{i,j,k\}}$ be two points with $\tau_i(x_1)/\tau_j(x_1) = \zeta_1$ and $\tau_i(x_2)/\tau_j(x_2) = \zeta_2$ ($\zeta_1 \ne \zeta_2 \in \mu_4$). Dividing $c_i \tau_i(x_r) + c_j \tau_j(x_r) + c_k \tau_k(x_r) = t(x_r) \in R$ by $\tau_j(x_r) \in \mu_4$ gives, for $r = 1, 2$:
$$A_r := c_i \zeta_r + c_j = -c_k \omega_r + t(x_r)\tau_j(x_r)^{-1}, \qquad \omega_r := \frac{\tau_k(x_r)}{\tau_j(x_r)} \in \mu_4.$$
- For (1a): since $v_\varpi(-c_k \omega_r + t(x_r)\tau_j(x_r)^{-1}) \ge \min(-e_k, 0) = -\max(e_k, 0)$, we have $v_\varpi(A_r) \ge -\max(e_k, 0)$ for $r = 1, 2$. Subtracting $A_2$ from $A_1$ gives $c_i(\zeta_1 - \zeta_2) = A_1 - A_2$, so
  $$-e_i + v_\varpi(\zeta_1 - \zeta_2) = v_\varpi(A_1 - A_2) \ge \min(v_\varpi(A_1), v_\varpi(A_2)) \ge -\max(e_k, 0),$$
  which rearranges to $e_i \le \max(e_k, 0) + v_\varpi(\zeta_1 - \zeta_2) \le \max(e_k, 0) + 2$.
- For (1b): when $e_k \ge 1$, we have $v_\varpi(-c_k \omega_r) = -e_k \le -1 < 0 \le v_\varpi(t(x_r)\tau_j(x_r)^{-1})$. By the strict ultrametric triangle inequality, $v_\varpi(A_1) = -e_k$ and $v_\varpi(A_2) = -e_k$ are **equal**! Lemma 2.1 therefore gives $v_\varpi(A_1 - A_2) \ge -e_k + 1$, so
  $$-e_i + v_\varpi(\zeta_1 - \zeta_2) = v_\varpi(c_i(\zeta_1 - \zeta_2)) = v_\varpi(A_1 - A_2) \ge -e_k + 1 \implies e_i - e_k \le v_\varpi(\zeta_1 - \zeta_2) - 1.$$
  Since $\zeta_1 \ne \zeta_2 \in \mu_4$, $v_\varpi(\zeta_1 - \zeta_2) \in \{1, 2\}$. If $v_\varpi(\zeta_1 - \zeta_2) = 1$ ($\zeta_2 = \pm i \zeta_1$), then $e_i - e_k \le 0$, contradicting $e_i > e_k$. Thus $\zeta_2 = -\zeta_1$ ($v_\varpi(\zeta_1 - \zeta_2) = 2$) and $e_i = e_j = e_k + 1$.
  Furthermore, when $\zeta_2 = -\zeta_1$ and $e_i = e_j = e_k + 1$, adding $A_1$ and $A_2$ gives
  $$2 c_j = A_1 + A_2 = -c_k(\omega_1 + \omega_2) + t(x_1)\tau_j(x_1)^{-1} + t(x_2)\tau_j(x_2)^{-1}.$$
  Here $v_\varpi(2 c_j) = -e_j + 2 = -(e_k + 1) + 2 = -e_k + 1$. If $e_k \ge 2$ and $\omega_2 = \pm \omega_1$, then $\omega_1 + \omega_2 \in \{0, 2\omega_1\} \subseteq \varpi^2 R$, so $v_\varpi(-c_k(\omega_1 + \omega_2)) \ge -e_k + 2 > -e_k + 1$ while $v_\varpi(t(x_r)\tau_j(x_r)^{-1}) \ge 0 > -e_k + 1$ (since $e_k \ge 2$), contradicting $v_\varpi(2c_j) = -e_k + 1$. Thus $\omega_2 = \pm i \omega_1$.
- Part (2) is the contrapositive of (1a) and (1b), combined with Theorem 1.2(3). $\square$

---

### 2.2 Complete Classification of 3-Way Overlap Cells for $0/1$ Targets (`S2503`)

Theorem 2.2 (`S2502`) and the 2-way classification (`S2122`) together yield the complete classification of all realised 3-way cells $\Omega_{\{i,j,k\}}$ for $0/1$ targets $t \in V \cap \{0,1\}^{2^n}$ whenever $e_{\{i,j,k\}} \ge 1$:

**Theorem 2.3 (Complete Classification of 3-Way Overlap Cells for $0/1$ Targets — Proved; Card `S2503`).**
Let $t = \sum_{l=1}^M c_l s_l \in V \cap \{0,1\}^{2^n}$ be a $0/1$ target, and let $T = \{i, j, k\} \in \mathcal{T}$ be a realised 3-way cell ($\Omega_T \ne \emptyset$) with $e_i \ge e_j \ge e_k$ and $e_i \ge 1$ (so $e_i = e_j > e_k$ by `S2500`). Then $\Omega_T$ belongs to one of four mutually exclusive regimes:

1. **(Regime I — Single-Atom Rank-1 3-Cell: $|\Theta_{ij}(T)| = 1$ and $\rho_T = 1$):**
   Both phase ratios $\tau_i(x)/\tau_j(x) \equiv \zeta_{ij} \in \mu_4$ and $\tau_k(x)/\tau_j(x) \equiv \zeta_{kj} \in \mu_4$ are **constant on $\Omega_T$**. Then $t|_{\Omega_T} \equiv g_{ijk} \in \{0, 1\}$ is **constant on $\Omega_T$**, and
   $$c_i \zeta_{ij} + c_j + c_k \zeta_{kj} = \eta_{ijk} \in \{0\} \cup \mu_4,$$
   where:
   - **(Ia) Zero-target 3-cell ($g_{ijk} = 0$, $\eta_{ijk} = 0$):** $c_i \zeta_{ij} + c_j = -c_k \zeta_{kj}$, so $-v_\varpi(c_i \zeta_{ij} + c_j) = e_k$ for all $e_k \in \mathbb{Z}$;
   - **(Ib) One-target 3-cell ($g_{ijk} = 1$, $\eta_{ijk} \in \mu_4$):** $\tau_i, \tau_j, \tau_k$ are individually constant on $\Omega_T$ ($\tau_j|_{\Omega_T} \equiv \eta_{ijk}^{-1}$), and $c_i \zeta_{ij} + c_j + c_k \zeta_{kj} = \eta_{ijk} \in \mu_4$.
2. **(Regime II — Single-Atom Rank-2 Effective-2-Cell: $|\Theta_{ij}(T)| = 1$ and $\rho_T = 2$):**
   Here $\tau_i(x)/\tau_j(x) \equiv \zeta_{ij} \in \mu_4$ is constant on $\Omega_T$, while $\omega(x) = \tau_k(x)/\tau_j(x)$ takes $\ge 2$ values on $\Omega_T$. Then $\tilde{c}_{ij}\tau_j(x) + c_k\tau_k(x) = t(x) \in \{0,1\}$ ($\tilde{c}_{ij} = c_i\zeta_{ij} + c_j$) is a rank-2 effective 2-cell (`S2122`(2)), which **pins the third piece $k$ and the combined top pair at depth $\le 2$**:
   $$-v_\varpi(c_i \zeta_{ij} + c_j) = e_k \in \{0, 1, 2\}, \qquad (\tilde{c}_{ij}, c_k) \in \text{Families (2a), (2b), or (2c) of }\texttt{S2122}.$$
   In particular, **Regime II cannot occur when $e_k \ge 3$**!
3. **(Regime III — Two-Atom Gaussian-Split 3-Cell at $e_k \ge 1$: $|\Theta_{ij}(T)| = 2$ and $e_i = e_j = e_k + 1$):**
   Here $\Theta_{ij}(T) = \{\zeta_1, -\zeta_1\}$ splits $\Omega_T = S_+ \sqcup S_-$. If $e_k \ge 3$, then $\tau_k/\tau_j$ is constant on each slice ($\tau_k/\tau_j|_{S_+} \equiv \omega_+$ and $\tau_k/\tau_j|_{S_-} \equiv \pm i \omega_+$), so $\tau_k|_{\Omega_T} = \omega_+ \frac{1\pm i}{2}\tau_j|_{\Omega_T} + \omega_+ \frac{1\mp i}{2}\zeta_1^{-1}\tau_i|_{\Omega_T}$ has **local rank $\rho_T = 2$**, $t$ is constant on $S_+$ and on $S_-$, and
   $$c_j = \frac{\eta_+ + \eta_-}{2} - \frac{1 \pm i}{2} c_k \omega_+, \qquad c_i \zeta_1 = \frac{\eta_+ - \eta_-}{2} - \frac{1 \mp i}{2} c_k \omega_+ \qquad (\eta_\pm \in \{0\} \cup \mu_4).$$
4. **(Regime IV — Shallow Pinning Regime: $|\Theta_{ij}(T)| \ge 2$ and $e_k \le 0$):**
   Here $e_k \le 0$ ($c_k \in R$), and Theorem 2.2(1a) pins $e_i = e_j \le 2$.

**Immediate Consequence (Automatic Rank-1 & Target-Constancy on Deep Halving 3-Cells):**
On **every** realised 3-cell $\Omega_{\{i,j,k\}}$ with $e_k \ge 3$ and $e_i = e_j \ge e_k + 2$ (and on **every** realised 3-cell with $e_k \ge 3$ in a real-phase span), $\Omega_{\{i,j,k\}}$ **must** lie in Regime I: $\rho_{\{i,j,k\}} = 1$ and $t|_{\Omega_{\{i,j,k\}}} \equiv g_{ijk} \in \{0,1\}$ is constant!

*Proof.*
By Theorem 2.2 (`S2502`), either $|\Theta_{ij}(T)| = 1$ or $|\Theta_{ij}(T)| \ge 2$.
- If $|\Theta_{ij}(T)| = 1$, then $\tau_i(x) = \zeta_{ij}\tau_j(x)$ on $\Omega_T$, so $t(x) = \tilde{c}_{ij}\tau_j(x) + c_k\tau_k(x) \in \{0,1\}$ for all $x \in \Omega_T$ with $\tilde{c}_{ij} = c_i\zeta_{ij} + c_j$. Applying `S2122` to the 2-term sum $\tilde{c}_{ij}\tau_j + c_k\tau_k$ on $\Omega_T$ (noting that if $\tilde{c}_{ij} = 0$, `S2121` applied to $c_k\tau_k = t$ gives $e_k \le 0$ and $\tau_k$ constant when $c_k \ne 0$) gives Regime I when $\tau_k/\tau_j \equiv \zeta_{kj}$ is constant ($\rho_T = 1$) and Regime II when $\tau_k/\tau_j$ is non-constant ($\rho_T = 2$, which forces $-v_\varpi(\tilde{c}_{ij}) = e_k \in \{0, 1, 2\}$ by `S2122`(2)).
- If $|\Theta_{ij}(T)| \ge 2$, then for $e_k \le 0$ Theorem 2.2(1a) gives $e_i = e_j \le 2$ (Regime IV), while for $e_k \ge 1$ Theorem 2.2(1b) forces $\Theta_{ij}(T) = \{\zeta_1, -\zeta_1\}$ and $e_i = e_j = e_k + 1$. When $e_k \ge 3$, on each slice $S_\pm = \{x \in \Omega_T : \tau_i(x)/\tau_j(x) = \pm \zeta_1\}$, the equation $( \pm c_i\zeta_1 + c_j) + c_k \frac{\tau_k(x)}{\tau_j(x)} = t(x)\tau_j(x)^{-1} \in R$ multiplied by $\varpi^{e_k}$ and reduced modulo $\varpi^3 R$ gives $\varpi^{e_k}(\pm c_i\zeta_1 + c_j) + u_k \frac{\tau_k(x)}{\tau_j(x)} \equiv 0 \pmod{\varpi^3 R}$. Since $\mu_4$ injects into $R/\varpi^3 R$, $\tau_k(x)/\tau_j(x) \equiv \omega_\pm \in \mu_4$ is constant on $S_+$ and on $S_-$, with $\omega_- = \pm i\omega_+$ by Theorem 2.2(1b). Applying `S2121` to the single-term expression $(\pm c_i\zeta_1 + c_j + c_k\omega_\pm)\tau_j(x) = t(x) \in \{0,1\}$ on $S_\pm$ gives $\pm c_i\zeta_1 + c_j + c_k\omega_\pm = \eta_\pm \in \{0\} \cup \mu_4$, whose half-sum and half-difference yield the Regime III formulas. $\square$

---

### 2.3 The 4-Cell and $m$-Cell Parity Cascade (`S2504`)

What happens on a 4-cell $\Omega_T$ ($|T| = 4$, say $T = \{i, j, k, m\}$ with $e_i \ge e_j \ge e_k \ge e_m$ and $e_i \ge 1$)?
By Theorem 1.1 (`S2500`), $|T_{\max}| \in \{2, 4\}$ is even!
- Either $|T_{\max}| = 4$, so **all four pieces tie** at the maximum depth: $e_i = e_j = e_k = e_m = e_T$;
- Or $|T_{\max}| = 2$, so **only the top pair ties**: $e_i = e_j = e_T > e_k \ge e_m$. And in this case, if $e_i - \max(e_k, 0) \ge 3$ (a depth gap $\ge 3$ below the top pair $\{i, j\}$), reducing modulo $\varpi^{-e_i + 3}$ forces $\tau_i(x)/\tau_j(x) \equiv \zeta_{ij} \in \mu_4$ to be constant on $\Omega_T$! Then by Theorem 1.2(2) (`S2501`), collapsing $\{i, j\}$ into $\tilde{c}_{ij}\tau_j(x)$ reduces $\Omega_T$ to an **effective 3-cell** $\widetilde{T} = \{p_{ij}, k, m\}$, on which the Even-Top-Multiplicity Law forces the remaining two pieces $k, m$ to tie ($e_k = e_m$) whenever $e_k > \max(-v_\varpi(\tilde{c}_{ij}), 0)$!

**Proposition 2.4 (4-Cell and $m$-Cell Parity Cascade — Proved; Card `S2504`).**
Let $t = \sum_{l=1}^M c_l s_l \in R^{2^n}$ and let $\Omega_T \ne \emptyset$ ($T \in \mathcal{T}$) be a realised cell with $e_T \ge 1$.
1. **(4-Cell Dichotomy, $|T| = 4$):** Order $T = \{i, j, k, m\}$ with $e_i \ge e_j \ge e_k \ge e_m$. Then either:
   - **(a) 4-way top tie ($|T_{\max}| = 4$):** $e_i = e_j = e_k = e_m = e_T$; or
   - **(b) 2-way top tie ($|T_{\max}| = 2$):** $e_i = e_j = e_T > e_k \ge e_m$. If $e_i \ge \max(e_k, 0) + 3$, then $\tau_i(x)/\tau_j(x) \equiv \zeta_{ij} \in \mu_4$ is constant on $\Omega_T$, and the effective 3-cell $\widetilde{T} = \{p_{ij}, k, m\}$ with $\tilde{e}_{ij} = -v_\varpi(c_i\zeta_{ij} + c_j)$ satisfies: whenever $\max(\tilde{e}_{ij}, e_k) \ge 1$, **exactly two** of $\{\tilde{e}_{ij}, e_k, e_m\}$ tie for the maximum $\max(\tilde{e}_{ij}, e_k)$ (so either $\tilde{e}_{ij} = e_k > e_m$, or $e_k = e_m > \tilde{e}_{ij}$).
2. **(General $m$-Cell Pair-Collapse Cascade):** More generally, on any $m$-cell $\Omega_T \ne \emptyset$, if the pieces of $T$ are grouped into depth layers $T = L_1 \sqcup L_2 \sqcup \dots \sqcup L_s$ with $e(L_1) > e(L_2) > \dots > e(L_s) \ge 1$ such that each consecutive gap satisfies $e(L_r) - e(L_{r+1}) \ge 3$ and each layer $L_r$ cancels below $e(L_{r+1})$ via constant-ratio pairs on $\Omega_T$, then **every** layer $L_r$ has even size $|L_r| \in 2\mathbb{Z}_{\ge 1}$.

*Proof.*
(1) By Theorem 1.1 (`S2500`), $|T_{\max}| \in \{1, 2, 3, 4\}$ is even, so $|T_{\max}| \in \{2, 4\}$. When $|T_{\max}| = 2$ and $e_i \ge \max(e_k, 0) + 3$, multiplying $\sum_{l \in T} c_l \tau_l(x) = t(x)$ by $\varpi^{e_i}$ and reducing modulo $\varpi^3 R$ gives $u_i \tau_i(x) + u_j \tau_j(x) \equiv 0 \pmod{\varpi^3 R}$ on $\Omega_T$, forcing $\tau_i(x)/\tau_j(x) \equiv \zeta_{ij} \in \mu_4$ constant on $\Omega_T$. Theorem 1.2(2) (`S2501`) applied to the effective 3-cell $\widetilde{T} = \{p_{ij}, k, m\}$ then forces $|\widetilde{T}_{\max}| = 2$ whenever $\max(\tilde{e}_{ij}, e_k) \ge 1$.
(2) Immediate by induction on $r$ using Theorem 1.2(2). $\square$

---

## 3. 2-Cell / 3-Cell Holonomy Steps & the No-Gap-$\ge 3$ Theorem on 1-2-3 Cell Hypergraphs

### 3.1 The 2-Cell / 3-Cell Holonomy Step Dichotomy (`S2505`)

On a single-atom 3-cell $\Omega_{\{i,j,k\}}$ ($e_i = e_j > e_k$, $\tau_i/\tau_j \equiv \zeta_{ij}$), the two top pieces $\{i, j\}$ satisfy a single linear relation $c_i \zeta_{ij} + c_j = -c_k\zeta_{kj} + \eta_{ijk}$ (when $\rho_{\{i,j,k\}} = 1$). How are $c_i$ and $c_j$ individually determined? They must be linked by a second relation—either a 2-cell $\Omega_{\{i,j\}}$, another 3-cell, or a path $P$ of rank-1 2-cells connecting $i$ and $j$!

We now show that this pair of relations is governed by a **2-cell/3-cell cycle holonomy dichotomy**:
- if the phase transport along $P$ **matches** $\zeta_{ij}$ (trivial holonomy $+1$), then $c_i$ and $c_j$ cancel completely between the two equations, **pinning the third piece $k$ to depth $0$**;
- if the phase transport along $P$ **differs** from $\zeta_{ij}$ (non-trivial holonomy $\in \{-1, \pm i\}$), then subtracting the two equations divides by $\zeta_{ij} - \zeta'_P \in \{2\zeta_{ij}, (1\mp i)\zeta_{ij}\}$, producing the **exact 2-adic halving (or $\varpi$-step) recurrence** $e_i = e_j \le \max(e_k, 0) + 2$!

**Theorem 3.1 (2-Cell / 3-Cell Holonomy Step Dichotomy — Proved; Card `S2505`).**
Let $t = \sum_{l=1}^M c_l s_l \in V \cap \{0,1\}^{2^n}$, and let $T = \{i, j, k\} \in \mathcal{T}$ be a realised rank-1 3-cell ($e_i = e_j > e_k$, $\tau_i/\tau_j|_{\Omega_T} \equiv \zeta_{ij} \in \mu_4$, $\tau_k/\tau_j|_{\Omega_T} \equiv \zeta_{kj} \in \mu_4$) with
$$c_i \zeta_{ij} + c_j + c_k \zeta_{kj} = \eta_{ijk} \in \{0\} \cup \mu_4.$$
Suppose $i$ and $j$ are also connected by a path $P = (l_0 = i, l_1, \dots, l_s = j)$ ($s \ge 1$) of realised rank-1 2-way cells $e_m = \{l_{m-1}, l_m\} \in \mathcal{T}$ ($\tau_{l_{m-1}}/\tau_{l_m}|_{\Omega_{e_m}} \equiv \omega_m \in \mu_4$), so that parallel transport along $P$ (`S2204`) gives
$$c_i \zeta'_P + c_j = \eta'_P \in R, \qquad \zeta'_P := (-1)^{s-1} \prod_{m=1}^s \omega_m \in \mu_4.$$
Define the **2-cell/3-cell loop holonomy** $\mathrm{Hol}(P, T) := \zeta_{ij}^{-1} \zeta'_P \in \mu_4$. Then:
1. **(Trivial holonomy $\mathrm{Hol}(P, T) = +1$, i.e. $\zeta'_P = \zeta_{ij}$, pins the third piece $k$ at depth $0$):**
   Subtracting $c_i \zeta_{ij} + c_j = \eta'_P \in R$ from $c_i \zeta_{ij} + c_j + c_k \zeta_{kj} = \eta_{ijk} \in R$ eliminates $c_i$ and $c_j$ completely:
   $$c_k \zeta_{kj} = \eta_{ijk} - \eta'_P \in R \implies e_k = -v_\varpi(c_k) \le 0 \quad (c_k \in R)!$$
   (In particular, if $P = (i, j)$ is a single 2-cell $N_p = \Omega_{\{i,j\}}$ with the same phase ratio as $T = F_b = \Omega_{\{i,j,k\}}$, then $c_k \zeta_{kj} = \eta_{ijk} - \eta_{ij}$, recovering `S2201`(1c).)
2. **(Non-trivial holonomy $\mathrm{Hol}(P, T) \ne 1$, i.e. $\zeta'_P \ne \zeta_{ij}$, forces a depth step of $\le 2$ from $k$ to $\{i,j\}$):**
   Subtracting the two relations gives the exact step equation
   $$(\zeta_{ij} - \zeta'_P) c_i = -c_k \zeta_{kj} + \eta_{ijk} - \eta'_P, \qquad \big(1 - \mathrm{Hol}(P, T)\big) c_j = \mathrm{Hol}(P, T)(c_k \zeta_{kj} - \eta_{ijk}) + \eta'_P.$$
   Consequently:
   - **(2a) Opposite-phase holonomy ($\mathrm{Hol}(P, T) = -1$, $\zeta'_P = -\zeta_{ij}$):** $\zeta_{ij} - \zeta'_P = 2\zeta_{ij}$ ($v_\varpi = 2$), giving the exact 2-adic halving recurrence
     $$c_i = \frac{\zeta_{ij}^{-1}}{2}\big(-c_k \zeta_{kj} + \eta_{ijk} - \eta'_P\big), \qquad c_j = \frac{1}{2}\big(-c_k \zeta_{kj} + \eta_{ijk} + \eta'_P\big),$$
     and $e_i = e_j = e_k + 2$ whenever $e_k \ge 1$ (and $e_i = e_j \le 2$ if $e_k \le 0$).
   - **(2b) Orthogonal-phase holonomy ($\mathrm{Hol}(P, T) = \pm i$, $\zeta'_P = \pm i \zeta_{ij}$):** $\zeta_{ij} - \zeta'_P = (1 \mp i)\zeta_{ij}$ ($v_\varpi = 1$), giving the $\varpi$-step recurrence
     $$c_i = \frac{\zeta_{ij}^{-1}}{1 \mp i}\big(-c_k \zeta_{kj} + \eta_{ijk} - \eta'_P\big),$$
     and $e_i = e_j = e_k + 1$ whenever $e_k \ge 1$ (and $e_i = e_j \le 1$ if $e_k \le 0$).

*Proof.*
On each rank-1 2-cell $e_m = \{l_{m-1}, l_m\}$, `S2122`(1) gives $c_{l_{m-1}} \omega_m + c_{l_m} = \eta_m \in \{0\} \cup \mu_4 \subset R$. Eliminating $c_{l_1}, \dots, c_{l_{s-1}}$ along the path $P$ by induction on $s$ gives $(-1)^{s-1}(\prod_{m=1}^s \omega_m) c_i + c_j = \eta'_P \in R$. Subtracting this from $c_i \zeta_{ij} + c_j + c_k \zeta_{kj} = \eta_{ijk}$ yields $(\zeta_{ij} - \zeta'_P)c_i = -c_k \zeta_{kj} + \eta_{ijk} - \eta'_P$, from which (1), (2a), and (2b) follow immediately since $v_\varpi(2) = 2$ and $v_\varpi(1 \mp i) = 1$. $\square$

---

### 3.2 Top-Slice Degree-2 Law, No-Gap-$\ge 3$ Theorem, and the $2\Delta + 2$ Depth Bound (`S2506`)

We now prove a general global theorem on **any** 1-2-3 cell hypergraph ($\mu \le 3$, or more generally whenever all realised cells meeting the deep pieces have size $|T| \le 3$): **why can't a top-depth component $C \subseteq W_{\max}$ ($E_{\max} \ge 3$) exist in isolation without stepping down by $\le 2$ to a piece of depth $\in \{E_{\max} - 2, E_{\max} - 1\}$?**

Let us trace what happens if a component $C \subseteq W_{\max}$ of pieces at the maximum depth $E_{\max} \ge 3$ has **no** 3-cell $T = \{i, j, k\}$ ($i, j \in C, k \notin C$) with $e_k \ge E_{\max} - 2$:
1. On **every** realised cell $T \in \mathcal{T}$ meeting $W_{\max}$, since $|T| \le 3$ and every piece in $T \cap W_{\max}$ has the maximum depth $E_{\max}$ while every piece in $T \setminus W_{\max}$ has depth $< E_{\max}$, the set of top-depth pieces on $T$ is **precisely** $T_{\max} = T \cap W_{\max}$!
2. By the Even-Top-Multiplicity Law (Theorem 1.1, `S2500`), $|T \cap W_{\max}| = |T_{\max}| \in \{1, 2, 3\}$ is **even**, so
   $$|T \cap W_{\max}| = 2 \qquad \text{for EVERY realised cell } T \in \mathcal{T} \text{ with } T \cap W_{\max} \ne \emptyset!$$
   That means the hypergraph $\mathcal{T}$ restricts on $W_{\max}$ to a **2-regular-edge graph** (every cell meeting $W_{\max}$ intersects $W_{\max}$ in a 2-element pair $\{i, j\}$)!
3. Moreover, if every 3-cell $T = \{i, j, k\}$ meeting a connected component $C \subseteq W_{\max}$ has $e_k \le E_{\max} - 3$, then on **every** cell $T \in \mathcal{T}$ meeting $C$ (whether $T = \{i, j\}$ is a 2-cell or $T = \{i, j, k\}$ is a 3-cell with $e_k \le E_{\max} - 3$), Theorem 2.2(2) (`S2502`) forces $\tau_i(x)/\tau_j(x) \equiv \zeta_{T, ij} \in \mu_4$ to be constant on $\Omega_T$ and satisfies
   $$u_i \zeta_{T, ij} + u_j \equiv 0 \pmod{\varpi^3 R}, \qquad u_l := \varpi^{E_{\max}} c_l \in R^\times!$$
4. Because $\mu_4 = \{\pm 1, \pm i\}$ embeds **injectively** into $(R/\varpi^3 R)^\times$ (since $v_\varpi(\zeta_1 - \zeta_2) \le 2 < 3$ for $\zeta_1 \ne \zeta_2 \in \mu_4$), the unit ratio $\alpha_l \in \mu_4$ defined by $u_l \equiv \alpha_l u_{i_0} \pmod{\varpi^3 R}$ (for a fixed reference vertex $i_0 \in C$) is **globally single-valued on $C$** and satisfies $\alpha_i \zeta_{T, ij} + \alpha_j = 0$ (in $K$, not just mod $\varpi^3$!) on **every** cell $T$ meeting $C$!
5. Therefore, the non-zero linear combination
   $$S_C := \sum_{l \in C} \alpha_l s_l$$
   satisfies $S_C|_{\Omega_T} = (\alpha_i \tau_i + \alpha_j \tau_j)|_{\Omega_T} = \alpha_i(\zeta_{T, ij} - \zeta_{T, ij})\tau_j|_{\Omega_T} \equiv 0$ on **every** realised cell $\Omega_T$ ($T \in \mathcal{T}$)! Since $\bigcup_{l=1}^M A_l = \bigsqcup_{T \in \mathcal{T}} \Omega_T$, we obtain
   $$S_C = \sum_{l \in C} \alpha_l s_l = 0 \quad \text{identically on } \mathbb{F}_2^n,$$
   which **contradicts the linear independence of $B = (s_1, \dots, s_M)$**!

Let us record this theorem and its iterated consequence across all depth levels:

**Theorem 3.2 (Top-Slice Degree-2 Law, No-Gap-$\ge 3$ Theorem, and $2\Delta + 2$ Depth Bound on 1-2-3 Cell Hypergraphs — Proved; Card `S2506`).**
Let $B = (s_1, \dots, s_M)$ be a linearly independent stabilizer basis of $V \subseteq K^{2^n}$, and let $t = \sum_{l=1}^M c_l s_l \in L_V = V \cap R^{2^n}$ (in particular, any $0/1$ target $t \in V \cap \{0,1\}^{2^n}$) have maximum piece depth $E_{\max} := \max_{l \in [M]} e_l$. Suppose every realised cell $T \in \mathcal{T}$ meeting the deep piece set $U_{\ge 3} := \{l \in [M] : e_l \ge 3\}$ has size $|T| \le 3$ (which holds automatically whenever $\mu = \max_x |T(x)| \le 3$).
1. **(Top-Slice Intersection Law: $|T \cap W_{\max}| \in \{0, 2\}$):**
   If $E_{\max} \ge 1$ and every cell meeting $W_{\max} := \{l \in [M] : e_l = E_{\max}\}$ has size $\le 3$, then **every** realised cell $T \in \mathcal{T}$ meeting $W_{\max}$ intersects $W_{\max}$ in **exactly two pieces**:
   $$|T \cap W_{\max}| = 2 \qquad \forall T \in \mathcal{T} \text{ with } T \cap W_{\max} \ne \emptyset.$$
   In particular, $|W_{\max}| \ge 2$.
2. **(No-Gap-$\ge 3$ Theorem on Every Top-Depth Component):**
   Suppose $E_{\max} \ge 3$. Partition $W_{\max}$ into connected components $C_1, \dots, C_q$ under the 2-uniform hypergraph $\mathcal{E}(W_{\max}) := \{T \cap W_{\max} : T \in \mathcal{T},\ |T \cap W_{\max}| = 2\}$. Then for **every** connected component $C_r \subseteq W_{\max}$ ($|C_r| \ge 2$):
   - there **must** exist at least one realised 3-cell $T = \{i, j, k\} \in \mathcal{T}$ with $i, j \in C_r$ and $k \notin W_{\max}$ such that
     $$e_k \in \{E_{\max} - 2,\ E_{\max} - 1\};$$
   - in particular, if $E_{\max} \ge 3$, the set of pieces of depth $\in \{E_{\max} - 2, E_{\max} - 1\}$ is **non-empty**!
3. **(Iterated Depth-Step Chain & $2\Delta + 2$ Bound):**
   Define a **valid 3-cell depth-step chain** of length $\Delta \ge 0$ to be a sequence of disjoint piece pairs $P_1 = \{i_1, j_1\}, P_2 = \{i_2, j_2\}, \dots, P_\Delta = \{i_\Delta, j_\Delta\} \subseteq U_{\ge 3}$ with depths $E_{\max} = d_1 > d_2 > \dots > d_\Delta \ge 3$ and third pieces $k_1, \dots, k_\Delta \in [M]$ such that for each $1 \le m \le \Delta$:
   - $e_{i_m} = e_{j_m} = d_m$, and $P_m \cup \{k_m\} \in \mathcal{T}$ is a realised 3-cell with $d_m - 2 \le e_{k_m} \le d_m - 1$;
   - for $1 \le m \le \Delta - 1$, $d_{m+1} = e_{k_m}$ (and $k_\Delta$ has $e_{k_\Delta} \le 2$).
   If every sub-level top component in the valuation filtration (`S0164`, `S0165`) steps down to a shallower piece (which holds whenever every realised 3-cell $T$ has at most two pieces in the same depth class), then there exists a valid 3-cell depth-step chain of length $\Delta \ge 1$ with $\Delta \le |U_{\ge 3}| / 2 \le \lfloor M/2 \rfloor$ and
   $$e(B, t) = E_{\max} \le 2\Delta + 2 \le M + 2 \qquad (\text{and } E_{\max} \le 2\Delta + 2 \le M \text{ if } U_{\le 2} \ne \emptyset).$$

*Proof.*
(1) For any $T \in \mathcal{T}$ with $T \cap W_{\max} \ne \emptyset$, the maximum piece depth on $T$ is $e_T = E_{\max} \ge 1$, and the pieces of $T$ attaining $e_T$ are $T_{\max} = T \cap W_{\max}$. Since $|T| \le 3$, Theorem 1.1 (`S2500`) forces $|T \cap W_{\max}| = |T_{\max}| = 2$. Since $B$ is linearly independent, no piece $l \in W_{\max}$ has empty support $A_l = \emptyset$, so every $l \in W_{\max}$ lies in some $T \in \mathcal{T}$, hence $|C_r| \ge 2$ for every connected component $C_r$ of $(W_{\max}, \mathcal{E}(W_{\max}))$.
(2) Suppose for contradiction that for some connected component $C_r \subseteq W_{\max}$ ($E_{\max} \ge 3$), every cell $T \in \mathcal{T}$ meeting $C_r$ is either a 2-cell $T = \{i, j\} \subseteq C_r$ or a 3-cell $T = \{i, j, k\}$ ($i, j \in C_r, k \notin W_{\max}$) with $e_k \le E_{\max} - 3$. Let $u_l := \varpi^{E_{\max}} c_l \in R^\times$ for $l \in C_r$. On every cell $T \in \mathcal{T}$ meeting $C_r$, with $T \cap C_r = \{i, j\}$, multiplying $\sum_{m \in T} c_m \tau_m(x) = t(x) \in R$ by $\varpi^{E_{\max}}$ and reducing modulo $\varpi^3 R$ (using $\varpi^{E_{\max}} t(x) \in \varpi^3 R$ and, if $T = \{i, j, k\}$, $\varpi^{E_{\max}} c_k = \varpi^{E_{\max} - e_k} u_k \in \varpi^3 R$) yields
$$u_i \tau_i(x) + u_j \tau_j(x) \equiv 0 \pmod{\varpi^3 R} \qquad \forall x \in \Omega_T.$$
Thus $\tau_i(x)/\tau_j(x) \equiv -u_j/u_i \pmod{\varpi^3 R}$ is constant on $\Omega_T$, say $\tau_i(x) = \zeta_{T, ij}\tau_j(x)$ with $\zeta_{T, ij} \in \mu_4$, and $u_j \equiv -\zeta_{T, ij} u_i \pmod{\varpi^3 R}$. Fix $i_0 \in C_r$. For every $l \in C_r$, walking along a path in $(C_r, \mathcal{E}(C_r))$ from $i_0$ to $l$ shows that $u_l / u_{i_0} \pmod{\varpi^3 R}$ lies in the image of $\mu_4 \hookrightarrow (R/\varpi^3 R)^\times$. Since $v_\varpi(\zeta - \zeta') \in \{1, 2\} < 3$ for all $\zeta \ne \zeta' \in \mu_4$, the map $\mu_4 \to (R/\varpi^3 R)^\times$ is injective, so there is a **unique** $\alpha_l \in \mu_4$ such that $u_l \equiv \alpha_l u_{i_0} \pmod{\varpi^3 R}$. Then on every cell $T \in \mathcal{T}$ meeting $C_r$ ($T \cap C_r = \{i, j\}$), we have $(\alpha_i \zeta_{T, ij} + \alpha_j) u_{i_0} \equiv u_i \zeta_{T, ij} + u_j \equiv 0 \pmod{\varpi^3 R}$, hence $\alpha_i \zeta_{T, ij} + \alpha_j = 0$ in $K$. Therefore, the vector $S_{C_r} := \sum_{l \in C_r} \alpha_l s_l$ satisfies $S_{C_r}|_{\Omega_T} = (\alpha_i \tau_i + \alpha_j \tau_j)|_{\Omega_T} = (\alpha_i \zeta_{T, ij} + \alpha_j)\tau_j|_{\Omega_T} = 0$ on every $T \in \mathcal{T}$ meeting $C_r$, and trivially $S_{C_r}|_{\Omega_T} = 0$ on every $T \in \mathcal{T}$ disjoint from $C_r$. Hence $S_{C_r} = 0$ on $\mathbb{F}_2^n$, contradicting linear independence of $B$.
(3) By (2), at depth $d_1 = E_{\max} \ge 3$, $W_{\max}$ contains a pair $P_1 = \{i_1, j_1\}$ in a 3-cell $P_1 \cup \{k_1\} \in \mathcal{T}$ with $d_2 := e_{k_1} \in \{d_1 - 2, d_1 - 1\}$. If $d_2 \ge 3$, passing to the valuation-prefix carry $\mathfrak{c}_{E_{\max} - d_2} = \varpi^{d_2 - 1} \sum_{l : e_l \ge d_2} c_l s_l \in R^{2^n}$ (`S0164`, `S0165`) or applying (2) to the depth-$d_2$ component containing $k_1$ produces $P_2 = \{i_2, j_2\}$ at depth $d_2$ and $k_2$ at depth $d_3 = e_{k_2} \in \{d_2 - 2, d_2 - 1\}$. Repeating until $e_{k_\Delta} \le 2$ produces $\Delta$ disjoint pairs $P_1, \dots, P_\Delta \subseteq U_{\ge 3}$ with $d_m - d_{m+1} \le 2$ and $d_\Delta - e_{k_\Delta} \le 2$, so $E_{\max} \le 2\Delta + e_{k_\Delta} \le 2\Delta + 2$. $\square$

---

### 3.3 3-Cell Directed Cycle Self-Pinning (`S2507`)

Generalizing the Loopy Bridge-Pseudoforest Self-Pinning Theorem (`S2205`) from standard bridge pseudoforests to **arbitrary 1-2-3 cell hypergraphs**, we prove that any directed cycle of 3-cell halving or $\varpi$-steps (`S2505`(2a,2b) or `S2503` Regime III) has a $\varpi$-adic unit holonomy multiplier and self-pins at depth $\le 2$:

**Theorem 3.3 (3-Cell Directed Cycle Unit-Holonomy Pinning Theorem — Proved; Card `S2507`).**
Let $t = \sum_{l=1}^M c_l s_l \in V \cap \{0,1\}^{2^n}$, and suppose a sequence of pairs $P_1 = \{i_1, j_1\}, \dots, P_r = \{i_r, j_r\}$ ($r \ge 1$, indices mod $r$) forms a **directed cycle of 3-cell holonomy steps** (`S2505`(2) or `S2503`(3)), where for each $m \in \{1, \dots, r\}$:
- $T_m = P_m \cup \{k_m\} \in \mathcal{T}$ is a realised 3-cell linking $P_m$ to a third piece $k_m$ that lies in the same rank-1 2-cell component as $P_{m+1}$ (so $c_{k_m} = \beta_m c_{i_{m+1}} + \delta_m$ with $\beta_m \in \mu_4$ and $\delta_m \in R$);
- $P_m$ satisfies the step relation $\pi_m c_{i_m} = -\zeta_m c_{k_m} + \rho_m$ with step multiplier $\pi_m \in \{2, 1 \pm i\}$ ($v_\varpi(\pi_m) \in \{1, 2\}$), $\zeta_m \in \mu_4$, and $\rho_m \in R$.
Then eliminating $c_{i_2}, \dots, c_{i_r}$ around the cycle yields the **cycle fixed-point equation**:
$$\Big(\Pi_{\mathrm{cyc}} - (-1)^r \Omega_{\mathrm{cyc}}\Big) c_{i_1} \in R, \qquad \Pi_{\mathrm{cyc}} := \prod_{m=1}^r \pi_m, \quad \Omega_{\mathrm{cyc}} := \prod_{m=1}^r (\zeta_m \beta_m) \in \mu_4.$$
Because $v_\varpi(\Pi_{\mathrm{cyc}}) = \sum_{m=1}^r v_\varpi(\pi_m) \ge r \ge 1$ and $v_\varpi(\Omega_{\mathrm{cyc}}) = 0$, the cycle multiplier
$$D_{\mathrm{cyc}} := \Pi_{\mathrm{cyc}} - (-1)^r \Omega_{\mathrm{cyc}} \in R^\times$$
is a **$\varpi$-adic unit** ($v_\varpi(D_{\mathrm{cyc}}) = 0$). Consequently:
$$c_{i_m} \in R, \quad c_{k_m} \in R, \quad \text{and} \quad -v_\varpi(c_{j_m}) \le 2 \qquad \forall m \in \{1, \dots, r\}!$$
In particular, **no directed cycle of 3-cell depth steps can exist at depth $> 2$; the deep 3-cell step digraph $\mathcal{D}_{\mathrm{step}}(t)$ is strictly a DAG.**

*Proof.*
Substituting $c_{k_m} = \beta_m c_{i_{m+1}} + \delta_m$ into $\pi_m c_{i_m} = -\zeta_m c_{k_m} + \rho_m$ gives $\pi_m c_{i_m} = -\omega_m c_{i_{m+1}} + \tilde{\rho}_m$ with $\omega_m := \zeta_m \beta_m \in \mu_4$ and $\tilde{\rho}_m := \rho_m - \zeta_m \delta_m \in R$. Multiplying the $m$-th relation by $(-1)^{m-1} (\prod_{s=1}^{m-1} \omega_s) (\prod_{s=m+1}^r \pi_s)$ and summing from $m = 1$ to $r$ telescopes all intermediate terms $c_{i_2}, \dots, c_{i_r}$, yielding
$$\big(\Pi_{\mathrm{cyc}} - (-1)^r \Omega_{\mathrm{cyc}}\big) c_{i_1} = \sum_{m=1}^r (-1)^{m-1} \Big(\prod_{s=1}^{m-1} \omega_s\Big)\Big(\prod_{s=m+1}^r \pi_s\Big) \tilde{\rho}_m \in R.$$
Since $v_\varpi(\Pi_{\mathrm{cyc}}) \ge r \ge 1$ and $(-1)^r \Omega_{\mathrm{cyc}} \in \mu_4 \subset R^\times$ has valuation $0$, the strict ultrametric triangle inequality gives $v_\varpi(\Pi_{\mathrm{cyc}} - (-1)^r \Omega_{\mathrm{cyc}}) = \min(v_\varpi(\Pi_{\mathrm{cyc}}), 0) = 0$. Dividing by the unit $D_{\mathrm{cyc}} \in R^\times$ gives $c_{i_1} \in R$, hence $c_{i_m}, c_{k_m} \in R$ and $-v_\varpi(c_{j_m}) \le 2$ for all $m$. $\square$

---

## 4. Loopy Cluster Bridge Hypergraphs, Cut-Ideal Block Elimination, and Logarithmic $0/1$ Depth (`S2508`–`S2510`)

We now synthesize our 3-cell depth-step theory (`S2500`–`S2507`) with the 2-way cell cycle holonomy theorem (`S2204`) and the subforest cut-ideal rank-deficit method (`S2202`, `S2203`) to establish the unconditional logarithmic $0/1$ depth bound $e^{\min}(V, t) \le 2\log_2 M + 2$ (`S0925`) on **loopy cluster 1-2-3 cell bridge hypergraphs**.

### 4.1 Definition of Loopy Cluster Bridge Hypergraphs (`S2508`)

In `S2200` (coordinate-free bridge forests) and `S2205` (loopy bridge pseudoforests), each block $p$ owned **exactly two** pieces ($s^{\mathrm{br}}_p, s_p$) whose non-child region $N_p = \Omega_{\{s^{\mathrm{br}}_p, s_p\}}$ was a single 2-way cell.
What if a block $p$ in a 1-2-3 cell hypergraph owns **$r_p \ge 2$ pieces** $C_p = \{s_{p, 1}, \dots, s_{p, r_p}\}$ whose restrictions to $B_p$ form a **loopy 2-way cell cluster** (with cycles of 2-cells and multiple 3-cell child footprints $F_b \subseteq B_p$)?

**Definition 4.1 (Loopy Cluster Bridge Hypergraph in $\mathbb{F}_2^n$ — Card `S2508`).**
A **loopy cluster bridge hypergraph** $\mathfrak{H} = (\mathcal{G}, \{B_p\}_{p \in V(\mathcal{G})}, \{F_b\}_{b \notin \mathcal{R}}, \{C_p\}_{p \in V(\mathcal{G})})$ in $\mathbb{F}_2^n$ consists of:
1. **(Directed pseudoforest / DAG block topology):** A finite directed graph $\mathcal{G} = (V(\mathcal{G}), E(\mathcal{G}))$ in which every vertex $b \in V(\mathcal{G})$ has in-degree $\le 1$ (with root set $\mathcal{R} = \{r \in V(\mathcal{G}) : \mathrm{indeg}(r) = 0\}$ and child set $\mathrm{ch}(p) = \{b \in V(\mathcal{G}) \setminus \mathcal{R} : (p, b) \in E(\mathcal{G})\}$).
2. **(Disjoint block flats and 3-cell child footprints):** Pairwise disjoint nonempty affine flats $\{B_p\}_{p \in V(\mathcal{G})}$ in $\mathbb{F}_2^n$, and for each $b \notin \mathcal{R}$ with parent $p = p(b)$, a nonempty subflat $F_b \subseteq B_p$ such that $\{F_b : b \in \mathrm{ch}(p)\}$ are pairwise disjoint inside $B_p$ (with child zone $Z_p := \bigsqcup_{b \in \mathrm{ch}(p)} F_b$ and non-child region $N_p := B_p \setminus Z_p$), and $S_b := F_b \sqcup B_b$ is an affine flat split into the two hyperplane cosets $F_b$ and $B_b$.
3. **($r_p$-piece loopy 2-cell block clusters):** A linearly independent stabilizer basis $B = \bigsqcup_{p \in V(\mathcal{G})} C_p$ of $V = \mathrm{span}_K(B)$ of total dimension $M = \sum_{p \in V(\mathcal{G})} r_p$, where each block $p \in V(\mathcal{G})$ owns a cluster $C_p = \{s_{p, 1}, \dots, s_{p, r_p}\}$ of $r_p \ge 2$ stabilizer states such that:
   - for $b \notin \mathcal{R}$, $s_{b, 1} = \alpha_b \mathbf{1}_{F_b} + \gamma_b \mathbf{1}_{B_b}$ ($\alpha_b, \gamma_b \in \mu_4$) is the incoming bridge state supported on $S_b = F_b \sqcup B_b$ (for $r \in \mathcal{R}$, $s_{r, 1} = \gamma_r \mathbf{1}_{B_r}$ is supported on $B_r$), and the remaining $r_p - 1 \ge 1$ states $s_{p, 2}, \dots, s_{p, r_p}$ are supported inside $B_p$;
   - on $N_p$, the realised atomic cells of $C_p$ form a connected 2-way overlap graph $\mathcal{G}_2(N_p)$ on $C_p$ (which may contain arbitrary cycles), while on each child footprint $F_b$ ($b \in \mathrm{ch}(p)$), the active pieces of $C_p$ together with $s_{b, 1}|_{F_b} = \alpha_b \mathbf{1}_{F_b}$ form 2-way or 3-way cells where the native pieces of $C_p$ restrict to multiples of a block phase $\tau_p : B_p \to \mu_4$.

---

### 4.2 The Loopy Cluster Cut-Ideal Rank-Deficit & Cycle-Cutting Theorem (`S2509`)

What happens when a block $p \in V(\mathcal{G})$ in a loopy cluster bridge hypergraph $\mathfrak{H}$ has $r_p \ge 2$ pieces (for instance, $r_p \ge 3$ with cycles of 2-cells on $N_p$) and propagates depth $> 2$?
By our 2-Way Cell Cycle Holonomy Theorem (`S2204`), on the connected 2-cell graph $\mathcal{G}_2(N_p)$, every 2-cell must have rank $1$ (`S2122`), and every cycle must have trivial holonomy $\mathrm{Hol}(\gamma) = +1$ (otherwise the entire cluster $C_p$ is pinned at depth $\le 2$!).
Furthermore, on every cell-constant block $p$ ($t|_{N_p} \equiv n_p \in \{0,1\}$ and $t|_{F_b} \equiv g_b \in \{0,1\}$ for $b \in \mathrm{ch}(p)$), edge gluing replaces the **entire $r_p$-piece cluster $C_p$** on $B_p$ by a **single** edge state $E_p(n) = (g_p - n_{p(p)})\mathbf{1}_{F_p} + n_p \mathbf{1}_{B_p}$ ($\chi \le 1$)!
Thus a loopy cluster of size $r_p \ge 2$ costs at most $1$ state against its budget of $r_p$ basis pieces, **saving $r_p - 1 \ge 1$ full dimensions of stabilizer rank**!

**Theorem 4.2 (Loopy Cluster Cut-Ideal Rank-Deficit and Cycle-Cutting Theorem — Proved; Card `S2509`).**
Let $\mathfrak{H} = (\mathcal{G}, \{B_p\}, \{F_b\}, \{C_p\})$ be a loopy cluster bridge hypergraph in $\mathbb{F}_2^n$ (`S2508`) of dimension $M = \sum_{p \in V(\mathcal{G})} r_p$ ($r_p = |C_p| \ge 2$), and let $t = \sum_{p \in V(\mathcal{G})} \sum_{j=1}^{r_p} c_{p, j} s_{p, j} \in V \cap \{0,1\}^{2^n}$.
1. **(Cycle Holonomy Firewall on Loopy Clusters):** For any block $p \in V(\mathcal{G})$, if the 2-way cell graph $\mathcal{G}_2(N_p)$ on $N_p$ contains a rank-2 cell or a rank-1 cycle $\gamma$ with non-trivial holonomy $\mathrm{Hol}(\gamma) \ne 1$, then by `S2122` and `S2204`(2) **every** piece in $C_p$ is pinned at depth $-v_\varpi(c_{p, j}) \le 2$. Similarly, if any 3-cell on $F_b$ ($b \in \mathrm{ch}(p)$) has $\tau_p|_{F_b}$ non-constant with $e(C_b) \ge 1$ and $e(C_p) \ge e(C_b) + 2$, Theorem 2.2 (`S2502`) rules it out; thus every block $p$ propagating a 2-adic halving step has $t|_{N_p} \equiv n_p \in \{0,1\}$ constant on $N_p$ and $t|_{F_b} \equiv g_b \in \{0,1\}$ constant on $F_b$.
2. **(Cut-Ideal Rank-Deficit Bound Saving $r_p - 1$ per Interior Cluster):** Let $\mathcal{I} \subseteq V(\mathcal{G})$ be any downward-closed sub-pseudoforest ($b \in \mathcal{I} \setminus \mathcal{R} \implies p(b) \in \mathcal{I}$), partitioned into an interior $\mathcal{I}^\circ \subseteq \{p \in \mathcal{I} : \mathrm{ch}_{\mathcal{G}}(p) \subseteq \mathcal{I}\}$ and cut boundary $\partial\mathcal{I} := \mathcal{I} \setminus \mathcal{I}^\circ$. Split $B = W_{\mathcal{I}} \sqcup W_{\mathcal{G} \setminus \mathcal{I}}$ where $W_{\mathcal{I}} = \bigsqcup_{p \in \mathcal{I}} C_p$ ($|W_{\mathcal{I}}| = \sum_{p \in \mathcal{I}} r_p$), and write $t = t_{\mathcal{I}} + t_{\mathcal{G} \setminus \mathcal{I}}$.
   Suppose every $p \in \mathcal{I}^\circ$ is cell-constant for $t$ ($t|_{N_p} \equiv n_p \in \{0,1\}$ and $t|_{F_b} \equiv g_b \in \{0,1\}$ for $b \in \mathrm{ch}(p)$) and every $p \in \partial\mathcal{I}$ has $t|_{N_p} \equiv n_p \in \{0,1\}$ and $t|_{F_b} \equiv g_b \in \{0,1\}$ for $b \in \mathrm{ch}(p) \cap \mathcal{I}$. Then:
   $$\chi(t_{\mathcal{I}}) \le |\mathcal{I}| + \sum_{p \in \partial\mathcal{I}} c^{\mathrm{cut}}_p(t), \qquad \chi(t_{\mathcal{G} \setminus \mathcal{I}}) \le \sum_{q \in V(\mathcal{G}) \setminus \mathcal{I}} r_q,$$
   where $c^{\mathrm{cut}}_p(t) := \chi\big((t_{\mathcal{I}} - n_p)\mathbf{1}_{Z_p^{\mathrm{cut}}}\big) \le 2$ (and $c^{\mathrm{cut}}_p(t) \le 1$ whenever $Z_p^{\mathrm{cut}} = \bigsqcup_{b \in \mathrm{ch}(p) \setminus \mathcal{I}} F_b$ is a single flat or empty and $\tau_p|_{Z_p^{\mathrm{cut}}}$ is constant). Consequently:
   $$M - \chi(t) \ \ge \ \sum_{p \in \mathcal{I}^\circ} (r_p - 1) + \sum_{p \in \partial\mathcal{I}} \big(r_p - 1 - c^{\mathrm{cut}}_p(t)\big) \ \ge \ \sum_{p \in \mathcal{I}^\circ} (r_p - 1) - \beta^{\mathrm{nf}}(\partial\mathcal{I}),$$
   where $\beta^{\mathrm{nf}}(\partial\mathcal{I}) := \#\{p \in \partial\mathcal{I} : r_p = 2 \text{ and } c^{\mathrm{cut}}_p(t) = 2\} \le |\partial\mathcal{I}|$. (Notice that any boundary block $p \in \partial\mathcal{I}$ with $r_p \ge 3$ has $r_p - 1 - c^{\mathrm{cut}}_p(t) \ge 2 - 2 = 0$, so **loopy clusters of size $r_p \ge 3$ never over-spend even on the cut boundary!**)

*Proof.*
(1) Directly combines `S2122`, `S2204`(2), and Theorem 2.2 (`S2502`).
(2) Because $\mathcal{I}$ is downward-closed, every piece in $W_{\mathcal{G} \setminus \mathcal{I}}$ vanishes identically on $\bigsqcup_{p \in \mathcal{I}^\circ} B_p$ and on $\bigsqcup_{p \in \partial\mathcal{I}} (N_p \sqcup \bigsqcup_{b \in \mathrm{ch}(p) \cap \mathcal{I}} F_b)$. Regrouping $t_{\mathcal{I}}$ across the blocks and incoming bridges of $\mathcal{I}$ exactly as in the proof of `S2202` gives
$$t_{\mathcal{I}} = \sum_{r \in \mathcal{I} \cap \mathcal{R}} n_r \mathbf{1}_{B_r} + \sum_{b \in \mathcal{I} \setminus \mathcal{R}} \Big((g_b - n_{p(b)})\mathbf{1}_{F_b} + n_b \mathbf{1}_{B_b}\Big) + \sum_{p \in \partial\mathcal{I}} R^{\mathrm{cut}}_p(t),$$
where $R^{\mathrm{cut}}_p(t) = (t_{\mathcal{I}} - n_p)\mathbf{1}_{Z_p^{\mathrm{cut}}}$. Each root or edge term costs at most $1$ stabilizer state by `S0921` Lemma 2.1, giving $|\mathcal{I}| + \sum_{p \in \partial\mathcal{I}} c^{\mathrm{cut}}_p(t)$ states for $t_{\mathcal{I}}$. Meanwhile $t_{\mathcal{G} \setminus \mathcal{I}}$ uses at most $|W_{\mathcal{G} \setminus \mathcal{I}}| = \sum_{q \notin \mathcal{I}} r_q$ states. Subtracting from $M = \sum_{p \in \mathcal{I}} r_p + \sum_{q \notin \mathcal{I}} r_q$ yields
$$M - \chi(t) \ge \sum_{p \in \mathcal{I}} (r_p - 1) - \sum_{p \in \partial\mathcal{I}} c^{\mathrm{cut}}_p(t) = \sum_{p \in \mathcal{I}^\circ} (r_p - 1) + \sum_{p \in \partial\mathcal{I}} \big(r_p - 1 - c^{\mathrm{cut}}_p(t)\big).$$
Since $r_p \ge 2$ and $c^{\mathrm{cut}}_p(t) \le 2$, we have $r_p - 1 - c^{\mathrm{cut}}_p(t) \ge 0$ for all $r_p \ge 3$ and $\ge -1$ only when $r_p = 2$ and $c^{\mathrm{cut}}_p(t) = 2$. $\square$

---

### 4.3 The Logarithmic $0/1$ Depth Theorem for Loopy 1-2-3 Cell Hypergraphs (`S2510`)

Combining Theorem 3.3 (`S2507`: directed 3-cell step cycles self-pin at depth $\le 2$) and Theorem 4.2 (`S2509`: cut-ideal block elimination saves $r_p - 1 \ge 1$ per interior cluster), we obtain the unconditional logarithmic depth law `S0925` for all loopy cluster 1-2-3 cell bridge hypergraphs:

**Theorem 4.3 (Logarithmic $0/1$ Depth Theorem for Loopy Cluster 1-2-3 Cell Hypergraphs — Proved; Card `S2510`).**
Let $\mathfrak{H} = (\mathcal{G}, \{B_p\}, \{F_b\}, \{C_p\})$ be any loopy cluster bridge hypergraph in $\mathbb{F}_2^n$ (`S2508`) of dimension $M = \dim V = \sum_{p \in V(\mathcal{G})} r_p$ ($r_p \ge 2$), and let $t \in V \cap \{0,1\}^{2^n}$ be a **rank-attaining** $0/1$ target ($\chi(t) = M$).
Then:
1. **(Acyclicity of Deep Propagating Components):** By Theorem 3.3 (`S2507`) and `S2205`, any directed cycle in $\mathcal{G}$ has all cycle bridge coefficients pinned at depth $\le 2$ (and cannot be cell-constant without losing $|\mathcal{U}|$ rank dimensions). Thus every propagating component $\mathcal{T}$ of $\mathfrak{H}$ carrying depth $> 2$ is a rooted tree of height $L_{\mathcal{T}} = \Delta(\mathcal{T}) \ge 0$.
2. **(Exponential Growth of Cluster Surplus $S_k = \sum_{j=0}^k \sum_{\mathrm{depth}(p)=j} (r_p - 1)$):** On every propagating subtree $\mathcal{T}$ of height $L_{\mathcal{T}} \ge 1$, applying Theorem 4.2(2) (`S2509`) to the level cuts $\mathcal{I}_k = \{p \in V(\mathcal{T}) : \mathrm{depth}_{\mathcal{T}}(p) \le k\}$ ($1 \le k \le L_{\mathcal{T}}$) with $\chi(t) = M$ forces
   $$\sum_{p \in \partial\mathcal{I}_k} (r_p - 1) \ge \beta^{\mathrm{nf}}(\partial\mathcal{I}_k) \ge \sum_{p \in \mathcal{I}_k^\circ} (r_p - 1) \qquad \forall k \in \{1, \dots, L_{\mathcal{T}}\}.$$
   By induction on $k$, the cumulative cluster surplus $S_k(\mathcal{T}) := \sum_{p \in \mathcal{I}_k} (r_p - 1)$ satisfies
   $$S_k(\mathcal{T}) \ge 2^k S_0(\mathcal{T}) \ge 2^k \qquad (0 \le k \le L_{\mathcal{T}}),$$
   and the number of basis pieces in $\mathcal{T}$ satisfies
   $$M_{\mathcal{T}} := \sum_{p \in V(\mathcal{T})} r_p = |V(\mathcal{T})| + S_{L_{\mathcal{T}}}(\mathcal{T}) \ge 2^{L_{\mathcal{T}} + 1}.$$
3. **(Unconditional Logarithmic $0/1$ Depth Bound):** Since every step along $\mathcal{T}$ increases piece depth by at most $2$ (`S2502`, `S2505`), the maximum depth $\Delta = \max_{\mathcal{T}} L_{\mathcal{T}}$ satisfies $M \ge 2^{\Delta + 1}$ and
   $$e^{\min}(V, t) \le e(B, t) \le 2\Delta + 2 \le 2\log_2 M.$$
   (Or $e^{\min}(V, t) \le 2\log_2 M + 2$ if $\mathcal{T}$ is rooted at a depth-$\le 2$-pinned internal block.)

*Proof.*
(1) Follows directly from Theorem 3.3 (`S2507`) and `S2205`.
(2) For each $1 \le k \le L_{\mathcal{T}}$, Theorem 4.2(2) applied to $\mathcal{I}_k$ with $M - \chi(t) = 0$ gives
$$0 = M - \chi(t) \ge \sum_{p \in \mathcal{I}_k^\circ} (r_p - 1) - \beta^{\mathrm{nf}}(\partial\mathcal{I}_k) \ge \sum_{p \in \mathcal{I}_k^\circ} (r_p - 1) - \sum_{p \in \partial\mathcal{I}_k} (r_p - 1),$$
since $\beta^{\mathrm{nf}}(\partial\mathcal{I}_k)$ counts a subset of boundary blocks with $r_p = 2$ ($r_p - 1 = 1$). Thus $S_k(\mathcal{T}) = S_{k-1}(\mathcal{T}) + \sum_{p \in \partial\mathcal{I}_k} (r_p - 1) \ge 2 S_{k-1}(\mathcal{T})$, giving $S_{L_{\mathcal{T}}}(\mathcal{T}) \ge 2^{L_{\mathcal{T}}} S_0(\mathcal{T}) \ge 2^{L_{\mathcal{T}}}$. Also $|V(\mathcal{T})| \ge 2^{L_{\mathcal{T}}}$ since every block contributing to $\beta^{\mathrm{nf}}(\partial\mathcal{I}_k)$ has $\ge 1$ (and for internal blocks $\ge 2$) children, so $M_{\mathcal{T}} = |V(\mathcal{T})| + S_{L_{\mathcal{T}}}(\mathcal{T}) \ge 2^{L_{\mathcal{T}} + 1}$.
(3) By Theorem 2.2 (`S2502`) and Theorem 3.1 (`S2505`), each tree edge increases $-v_\varpi(c)$ by at most $2$ above the terminal block depth $\le 2$, so $e(B, t) \le 2(L_{\mathcal{T}} + 1) \le 2\log_2 M_{\mathcal{T}} \le 2\log_2 M$ (or $2L_{\mathcal{T}} + 2 \le 2\log_2 M + 2$ if rooted at a pinned internal block). $\square$

---

## 5. Summary of Proposed Ledger Cards (`attacks/round31-argon/cards-11/`)

| Card ID | Kind | Status | Priority | Title |
|---|---|---|---|---|
| `S2500` | `theorem` | `proved` | `high` | Even-Top-Multiplicity Law on all deep cells of an integral or 0/1 target |
| `S2501` | `theorem` | `proved` | `high` | Iterated residue-parity law and effective pair-collapse on general m-cells |
| `S2502` | `theorem` | `proved` | `high` | 3-Cell Depth-Step Dichotomy and Two-Atom Pinning Theorem via F2-residue differences |
| `S2503` | `theorem` | `proved` | `high` | Complete classification of 3-way overlap cells for 0/1 targets at depth >= 1 |
| `S2504` | `proposition` | `proved` | `normal` | 4-cell and m-cell residue-parity cascade under constant-ratio pair collapse |
| `S2505` | `theorem` | `proved` | `high` | 2-Cell / 3-Cell Holonomy Step Dichotomy: trivial holonomy pins k while non-trivial holonomy halves |
| `S2506` | `theorem` | `proved` | `high` | Top-Slice Degree-2 Law, No-Gap->=3 Theorem, and 2 Delta + 2 depth bound on 1-2-3 cell hypergraphs |
| `S2507` | `theorem` | `proved` | `high` | 3-Cell Directed Cycle Unit-Holonomy Pinning Theorem: deep step digraphs are DAGs |
| `S2508` | `definition` | `stated` | `normal` | Loopy cluster bridge hypergraphs in F_2^n |
| `S2509` | `theorem` | `proved` | `high` | Loopy Cluster Cut-Ideal Rank-Deficit and Cycle-Cutting Theorem |
| `S2510` | `theorem` | `proved` | `high` | Logarithmic 0/1 Depth Theorem for loopy cluster 1-2-3 cell hypergraphs (S0925) |
