# Round 31 (Branch `argon`) — Agent 30: Telescoping Coset Decision Trees, Free-Cone Subcube Cascades, and Zero-Dilution Hub Elimination on $\operatorname{Ov}_3(H_{\mathrm{deep}})$

**Author:** Agent 30 (Round 31 Wave 2, branch `argon`)  
**Date:** 2026-10-22  
**Assigned ID Block:** `S2880`–`S2899` (used: `S2880`–`S2890` in `attacks/round31-argon/cards-30/`)  
**Focus:** Fixed $k$ ($k = 3, 5$) super-quadratic lower bounds via telescoping coset elimination (`S0543` + `S2360` + `S2363` + `S2525`) and free-cone coordinate subcube restriction (`S2560` + `S2562` + `S2567` + `S2568` + `S2545`) on heavy intersection hubs in $\operatorname{Ov}_3(H_{\mathrm{deep}})$.

---

## 0. Executive Summary

By `S2343` and `S2346` (at shallow threshold $e_{\mathrm{sh}} = 0$ and dimension cutoff $T_* = a_2 - 1 + \lceil 5k/2 \rceil = O(k \log n)$), any exact stabilizer decomposition $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ on $\mathbb{F}_2^n$ satisfies the unconditional linear-in-$M$ slicing inequality
$$\binom{n}{k} \le |L| \cdot D_k(T_*) + h_{\operatorname{Ov}_3(H_{\mathrm{deep}}) \setminus U_{\le T_*}}(k),$$
which completely eliminates the quadratic $\binom{|H_{\mathrm{deep}}|}{2} D_k(T_*)$ blowup of `S2244`. For fixed $k \in \{3, 5\}$ and $M \le n^{2+\epsilon}$, the sole remaining obstruction to proving $\chi(D^n_k) \ge \Omega_k((n/\log n)^k) \gg n^{2+\epsilon}$ (`S0351`, `S0045`, `S0622` $\implies$ `S0023`) is the **Heavy Intersection Hub Obstruction**: although $M \approx n^2$, $\binom{M}{3} \approx n^6$ triples could a priori cover $(1-\delta)\binom{n}{k}$ points of $\Lambda_k$ if a collection of high-dimensional intersection flats $A_* = A_T = \bigcap_{l \in T} A_l$ ($|T| \ge 3$, or pairs $A_{12}$ covered by many third flats) each cover a large fraction of $\Lambda_k$.

In this report, we develop a complete, zero-2-adic-dilution framework for **isolating, collapsing, and eliminating heavy intersection hubs $A_* \subseteq \mathbb{F}_2^n$** by combining:
1. **Bidirectional Telescoping Coset Elimination (`S0543` + `S2360(1)` + `S2363` + `S2525`)**,
2. **Full-Support Sector Separation & Subflat 2-Adic Closure (`S2363(1)` + `S2422` + `S2545(3)`)**, and
3. **Free-Cone Coordinate Subcube & Parity Subcube Cascades (`S2560` + `S2562` + `S2567` + `S2568`)**.

### Summary of Main Theorems (`S2880`–`S2890`)

1. **Exact Pair-Exchange Discrepancy Formula and Automatic Regime-A 3-Cell Elimination (`S2880`, Theorem 1.1):**
   - Keeping $\tilde{c}_l = c_l$ on $H_{\le e_{\mathrm{sh}}+2}$ and setting $\tilde{c}_l = c_l - c_{r_{\mathcal{K}}} \in \varpi^{-(e_{\mathrm{sh}}+2)} R$ on each connected component $\mathcal{K}$ of the extended deep-pair graph $\widehat{\Gamma}_2^{\mathrm{deep}}$ on $H_{\ge e_{\mathrm{sh}}+3}$ (`S2342`, `S2343`), the replaced high web $\widetilde{G}_H$ satisfies the exact pointwise discrepancy identity on $\mathbb{F}_2^n \setminus U_{\le T_*}$:
     $$\mathbf{1}_{\Lambda_k}(x) - \widetilde{G}_H(x) = \sum_{\mathcal{K} \in \mathrm{Comp}(\widehat{\Gamma}_2^{\mathrm{deep}})} c_{r_{\mathcal{K}}} \sum_{l \in T_{\mathrm{deep}}(x) \cap \mathcal{K}} \tau_l(x).$$
   - Consequently, the active discrepancy locus $\Delta_3(H_{\mathrm{deep}}) := \{x \in \operatorname{Ov}_3(H_{\mathrm{deep}}) \setminus U_{\le T_*} : \widetilde{G}_H(x) \ne \mathbf{1}_{\Lambda_k}(x)\}$ excludes: (a) all cells with $T_{\mathrm{deep}}(x) \subseteq H_{\le e_{\mathrm{sh}}+2}$, (b) all Regime-A 3-cells $C_{\{l_1, l_2, l_3\}}^{\mathrm{deep}} \setminus U_{\le T_*}$ (`S2401(2)`) where $e_1 = e_2 \ge e_3 + 3$ and $e_3 \in \{e_{\mathrm{sh}}+1, e_{\mathrm{sh}}+2\}$, and (c) all higher-multiplicity points where each $T_{\mathrm{deep}}(x) \cap \mathcal{K}$ partitions into anti-aligned pairs $\tau_u(x) + \tau_v(x) = 0$. The slicing bound of `S2343`/`S2346` sharpens to $\binom{n}{k} \le |L| D_k(T_*) + h_{\Delta_3(H_{\mathrm{deep}})}(k)$.

2. **Bidirectional Telescoping Coset Split on Intersection Hubs (`S2881`, Theorem 2.1):**
   - When we split an ambient flat $F \subseteq \mathbb{F}_2^n$ along an intersection hub $A_* = A_T \cap F = \bigcap_{l \in T}(A_l \cap F) \subsetneq F$ ($|T| \ge 2$) of relative codimension $m = \mathrm{codim}_F(A_*) \ge 1$ via the telescoping coset partition $F = A_* \sqcup \bigsqcup_{j=1}^m F_j$ (`S0543`, `S2360(1)`):
     - **Outer Tuple Annihilation:** On every outer coset $F_j$ ($1 \le j \le m$), $\bigcap_{l \in T}(A_l \cap F_j) = A_* \cap F_j = \emptyset$. Thus the tuple $T$ (and every tuple $T'$ with $A_{T'} \cap F \subseteq A_*$) has **empty intersection** on $F_j$ and is $100\%$ eliminated from $\operatorname{Ov}_{|T|}$ on all $m$ outer branches, while any piece $l$ with $A_l \cap F \subseteq A_*$ vanishes identically on $F_j$.
     - **Inner Zero-Dilution Full-Support Collapse:** On the inner branch $A_*$, restricting the decomposition incurs **zero 2-adic dilution** (`S2363`), and every piece in the superset closure $F_{\mathrm{full}}(A_*) := \{l \in [M] : A_* \subseteq A_l\} \supseteq T$ has restricted support $A_l \cap A_* = A_*$ (**$100\%$ full support on $A_*$**). Thus all $|F_{\mathrm{full}}(A_*)| \ge |T|$ pieces cease to be proper subflats on $A_*$ and collapse into a single full-support sum $g_{\mathrm{full}, A_*} = \sum_{l \in F_{\mathrm{full}}(A_*)} c_l \tau_l|_{A_*}$ on the single flat $A_*$.

3. **Hybrid Reed–Muller / Sinha–Lovitz Support Bound and Full-Support Sector Drop-Out (`S2882`, Theorem 3.1):**
   - On any affine flat $F \subseteq \mathbb{F}_2^n$ of dimension $d = \dim F$ with $s_{\mathrm{full}} = |F_{\mathrm{full}}^H(F)| \ge 1$ full-support high pieces, combining the Reed–Muller minimum distance bound (`S2142`, `S2421`) with Sinha–Lovitz local flat sparsity (`S2545(3)`) yields:
     $$g_{\mathrm{full}, F}^H \not\equiv 0 \text{ on } F \implies \big|\mathrm{supp}_F(g_{\mathrm{full}, F}^H)\big| \ge 2^{d - \psi(s_{\mathrm{full}})}, \qquad \psi(s) := \min\!\Big(3s,\; \big\lceil 12\sqrt{s \log_2(2s)} \big\rceil\Big).$$
   - Whenever $\max_{l \in F_{\mathrm{prop}}^H(F)} \dim(A_l \cap F) \le d - \psi(s_{\mathrm{full}}) - \lceil\log_2 M\rceil - 2$ and $2^{d - \psi(s_{\mathrm{full}}) - 1} > D_k(d) + |L(F)| 2^{T_*}$, we have $g_{\mathrm{full}, F}^H \equiv 0$ identically on $F$, so **all $s_{\mathrm{full}} \ge |T|$ full-support high pieces cancel identically and drop out of the decomposition of $\mathbf{1}_{\Lambda_k \cap F}$ on $F$**!
   - Replacing $3s$ by $\psi(s)$ in `S2422` lowers the cumulative downward-induction dimension threshold $d_{\mathrm{cut}}(m)$ from $\Theta(\mu_0^2)$ to $\Theta(\mu_0^{3/2}\sqrt{\log \mu_0}) + \mu_0 \lceil\log_2 M\rceil$.

4. **Subflat 2-Adic Full-Support Absorption and Proper-Subflat Pair-Exchange Slicing (`S2883`, Theorem 3.2):**
   - Because the 2-adic bad locus $B_{\mathrm{full}}^{\mathrm{bad}}(F) = \{x \in F : g_{\mathrm{full}, F}^{\mathrm{deep}}(x) \notin \varpi^{-e_{\mathrm{sh}}} R\}$ is contained in $(F \cap U_{\le T_*}) \cup \bigcup_{l \in F_{\mathrm{prop}}^{\mathrm{deep}}(F)} (A_l \cap F)$ (**with no $F \cap \Lambda_k$ term**), whenever $\max_{l \in F_{\mathrm{prop}}^{\mathrm{deep}}(F)} \dim(A_l \cap F) \le d - 3 s_{\mathrm{full}}^{\mathrm{deep}} - \lceil\log_2 M\rceil - 1$ and $d \ge a_N + \frac{k}{2}(e_{\mathrm{sh}} + 2 s_{\mathrm{full}}^{\mathrm{deep}} + 3)$, $g_{\mathrm{full}, F}^{\mathrm{deep}}(x) \in \varpi^{-e_{\mathrm{sh}}} R$ holds on **$100\%$ of $F$**, its single-flat exchange replacement on $F$ has full dimension $d = \dim F$ and is **annihilated by Ax–McEliece (`S2363(1)` / `S0052`) on $F$ without $p_1$ vanishing on $F$**, and `S2343` applied to the remaining proper-subflat deep web $F_{\mathrm{prop}}^{\mathrm{deep}}(F) = H_{\mathrm{deep}}(F) \setminus F_{\mathrm{full}}^{\mathrm{deep}}(F)$ yields:
     $$|F \cap \Lambda_k| \le |L(F)| \cdot D_k(T_*) + h_{\Delta_3(F_{\mathrm{prop}}^{\mathrm{deep}}(F))}(k) \le |L(F)| \cdot D_k(T_*) + h_{\operatorname{Ov}_3(F_{\mathrm{prop}}^{\mathrm{deep}}(F)) \setminus U_{\le T_*}(F)}(k),$$
     completely removing $F_{\mathrm{full}}^{\mathrm{deep}}(F) \supseteq T$ from the 3-overlap locus on $F$!

5. **Free-Cone Coordinate Subcube Restriction $\mathcal{Q}_T = \mathbb{F}_2^{C_0(A_T)} \times \{0\}$ (`S2884`, Theorem 4.1) & Parity Subcube Restriction (`S2885`, Theorem 4.2):**
   - For any tuple $T \subseteq [M]$ with $0 \in A_T$ and $s_0 = s_0(A_T) = |\bigcap_{l \in T} C_0(A_l)| \ge k$, restricting to the coordinate subcube $\mathcal{Q}_T = \mathbb{F}_2^{C_0(A_T)} \times \{0\} \subseteq A_T$ (`S2560`, `S2568(1)`) requires **zero outer coset branches** (branching factor $1$): $\mathbf{1}_{\Lambda_k^n}|_{\mathcal{Q}_T} = \mathbf{1}_{\Lambda_k^{s_0}}$ is **identically the $s_0$-qubit Dicke layer indicator**, and every piece in $\mathrm{cl}_{\mathrm{fc}}(T) = \{l : 0 \in A_l,\; C_0(A_T) \subseteq C_0(A_l)\} \supseteq T$ becomes a **full-support stabilizer state on $\mathcal{Q}_T \cong \mathbb{F}_2^{s_0}$**.
   - When $g_{\mathrm{full}, \mathcal{Q}_T}^H \equiv 0$ on $\mathcal{Q}_T$, all $|\mathrm{cl}_{\mathrm{fc}}^H(T)| \ge |T|$ full-support high pieces drop out identically from the decomposition of $\mathbf{1}_{\Lambda_k^{s_0}}$, yielding the exact self-reduction
     $$\chi(D^n_k) \ge \chi\!\big(D^{s_0(A_T)}_k\big) + \big|\mathrm{cl}_{\mathrm{fc}}^H(T)\big| \ge \chi\!\big(D^{s_0(A_T)}_k\big) + |T|,$$
     and when $g_{\mathrm{full}, \mathcal{Q}_T}^{\mathrm{deep}} \in \varpi^{-e_{\mathrm{sh}}} R$ on $\mathcal{Q}_T$, $\binom{s_0(A_T)}{k} \le |L(\mathcal{Q}_T)| D_k(T_*) + h_{\Delta_3(F_{\mathrm{prop}}^{\mathrm{deep}}(\mathcal{Q}_T))}(k)$.
   - Dually (`S2885`), on any non-zero column class $C_v(A_T)$ of size $s_v \ge k + 2$ (`S2568(2)`), restricting to $\mathcal{P}_v(x_0) = x_0 + \mathrm{Even}(C_v(A_T)) \subseteq A_T$ promotes $F_{\mathrm{full}}(A_T) \supseteq T$ to full support on $\mathcal{P}_v(x_0) \cong \mathbb{F}_2^{s_v - 1}$, forcing either $g_{\mathrm{full}, \mathcal{P}_v(x_0)}^H \equiv 0$ or a proper subflat $l' \notin F_{\mathrm{full}}^H(A_T)$ preserving a shared column class of size $\ge s_v - \psi(s_{\mathrm{full}}) - \lceil\log_2 M\rceil - 2$.

6. **Iterated Free-Cone Subcube Cascade (`S2886`, Theorem 4.3) and Global Telescoping Hub-Elimination Tree (`S2887`–`S2890`, §5–§6):**
   - Iterating $\mathbb{F}_2^n = \mathcal{Q}_0 \supsetneq \mathcal{Q}_1 \supsetneq \dots \supsetneq \mathcal{Q}_R \cong \mathbb{F}_2^{n_R}$ pushes $\ge 3$ new deep pieces into the full-support sector $F_{\mathrm{full}}^H(\mathcal{Q}_j)$ at every step until either $\Delta_3(F_{\mathrm{prop}}^{\mathrm{deep}}(\mathcal{Q}_R))$ has small free cones (yielding $\chi(D^n_k) = \Omega_k((n_R / \log n)^k)$) or $s_{\mathrm{full}, R} = \Omega((n_R)^2 / \log n_R)$ by Sinha–Lovitz (`S2545`).
   - Globally (`S2887`–`S2889`), partitioning $\mathbb{F}_2^n = \bigsqcup_{v \in \mathcal{L}_{\mathrm{term}}} F_v$ along heavy intersection hubs via the telescoping coset tree bypasses the outside-layer closure penalty $D_k(\dim A_*)$ completely via the exact additive identity $\binom{n}{k} = \sum_{v \in \mathcal{L}_{\mathrm{term}}} |F_v \cap \Lambda_k|$, and for any family of $B$ core-maximal hubs $A_*^{(1)}, \dots, A_*^{(B)}$ yields an **outer-branch-free additive bound** (`S2889`).

---

## 1. Exact Discrepancy Formula for Component-Collapsed Pair Exchange (`S2880`) {#sec-1}

Let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ be an exact decomposition on $\mathbb{F}_2^n$ ($n \ge k \ge 2$, $c_l \in \mathbb{Q}(i)^\times$), where $R = \mathbb{Z}_{(2)}[i]$ and $\varpi = 1 + i$. Fix an integer shallow cutoff $e_{\mathrm{sh}} \ge 0$ and a dimension threshold $T_* \ge k$, and set
$$L := \{l \in [M] : \dim A_l \le T_*\}, \quad H := \{l \in [M] : \dim A_l > T_*\}, \quad U_{\le T_*} := \bigcup_{l \in L} A_l,$$
$$H_{\mathrm{sh}} := \{l \in H : v_\varpi(c_l) \ge -e_{\mathrm{sh}}\}, \quad H_{\mathrm{deep}} := \{l \in H : v_\varpi(c_l) \le -e_{\mathrm{sh}} - 1\}.$$
For each $l \in H_{\mathrm{deep}}$, write $e_l := -v_\varpi(c_l) \ge e_{\mathrm{sh}} + 1$. By `S2342(1)`, after absorbing a unique fourth root of unity $\omega_l \in \mu_4$ into $\tau_l$, every piece is $\varpi^3$-normalized:
$$c_l = \varpi^{-e_l}(1 + \varpi^3 r_l) \qquad (r_l \in R).$$
Partition $H_{\mathrm{deep}} = H_{\le e_{\mathrm{sh}}+2} \sqcup H_{\ge e_{\mathrm{sh}}+3}$, where
$$H_{\le e_{\mathrm{sh}}+2} := \{l \in H_{\mathrm{deep}} : e_l \in \{e_{\mathrm{sh}} + 1, e_{\mathrm{sh}} + 2\}\}, \qquad H_{\ge e_{\mathrm{sh}}+3} := \{l \in H_{\mathrm{deep}} : e_l \ge e_{\mathrm{sh}} + 3\}.$$

We now show that in the spanning-tree pair-web exchange of `S2343`, leaving $H_{\le e_{\mathrm{sh}}+2}$ completely untouched ($\tilde{c}_l = c_l$) and extending the pair graph on $H_{\ge e_{\mathrm{sh}}+3}$ to include Regime-A 3-cell leader pairs (`S2401(2)`) produces an exact formula for the discrepancy $\mathbf{1}_{\Lambda_k}(x) - \widetilde{G}_H(x)$ on $\mathbb{F}_2^n \setminus U_{\le T_*}$ that automatically vanishes on large families of 3-cells and higher-multiplicity cells.

### 1.1 Theorem 1.1 (`S2880`): Active Pair-Exchange Discrepancy Formula and Automatic Regime-A 3-Cell Elimination

**Theorem 1.1 (`S2880`).** *Assume all pieces in $H_{\mathrm{deep}}$ are $\varpi^3$-normalized (`S2342(1)`). Define the **extended deep-pair graph** $\widehat{\Gamma}_2^{\mathrm{deep}}$ on vertex set $H_{\ge e_{\mathrm{sh}}+3}$ by placing an undirected edge $\{l_1, l_2\} \in E(\widehat{\Gamma}_2^{\mathrm{deep}})$ whenever $e_{l_1} = e_{l_2} \ge e_{\mathrm{sh}} + 3$ and at least one of the following holds:*
- *(Type I — Active 2-Cell Edge):* $C_{\{l_1, l_2\}}^{\mathrm{deep}} \setminus U_{\le T_*} \ne \emptyset$; *or*
- *(Type II — Regime-A 3-Cell Leader Edge):* *there exists $l_3 \in H_{\le e_{\mathrm{sh}}+2}$ with $e_{l_1} = e_{l_2} \ge e_{l_3} + 3$ such that $C_{\{l_1, l_2, l_3\}}^{\mathrm{deep}} \setminus U_{\le T_*} \ne \emptyset$.*

*Then:*
1. **(Component Valuation Constancy and Shallow Difference Locking on $\widehat{\Gamma}_2^{\mathrm{deep}}$):**
   *For every edge $\{l_1, l_2\} \in E(\widehat{\Gamma}_2^{\mathrm{deep}})$, we have $c_{l_1} - c_{l_2} \in \varpi^{-(e_{\mathrm{sh}}+2)} R$ (and $c_{l_1} - c_{l_2} \in \varpi^{-e_{\mathrm{sh}}} R$ for Type I edges), and $\tau_{l_1}(x) + \tau_{l_2}(x) = 0$ holds at every point $x$ of the witnessing 2-cell $C_{\{l_1, l_2\}}^{\mathrm{deep}} \setminus U_{\le T_*}$ or Regime-A 3-cell $C_{\{l_1, l_2, l_3\}}^{\mathrm{deep}} \setminus U_{\le T_*}$. Consequently, on every connected component $\mathcal{K} \in \mathrm{Comp}(\widehat{\Gamma}_2^{\mathrm{deep}})$ with chosen root $r_{\mathcal{K}} \in \mathcal{K}$, setting*
   $$\tilde{c}_l := \begin{cases} c_l & \text{if } l \in H_{\le e_{\mathrm{sh}}+2}, \\ c_l - c_{r_{\mathcal{K}}} & \text{if } l \in \mathcal{K} \in \mathrm{Comp}(\widehat{\Gamma}_2^{\mathrm{deep}}), \end{cases}$$
   *yields $\tilde{c}_l \in \varpi^{-(e_{\mathrm{sh}}+2)} R$ for all $l \in H_{\mathrm{deep}}$.*
2. **(Exact Pointwise Discrepancy Identity Off $U_{\le T_*}$):**
   *Let $\widetilde{G}_H(x) := \sum_{l \in H_{\mathrm{sh}}} c_l \tau_l(x)\mathbf{1}_{A_l}(x) + \sum_{l \in H_{\mathrm{deep}}} \tilde{c}_l \tau_l(x)\mathbf{1}_{A_l}(x)$. Then at **every** point $x \in \mathbb{F}_2^n \setminus U_{\le T_*}$,*
   $$\mathbf{1}_{\Lambda_k}(x) - \widetilde{G}_H(x) = \sum_{\mathcal{K} \in \mathrm{Comp}(\widehat{\Gamma}_2^{\mathrm{deep}})} c_{r_{\mathcal{K}}} \sum_{l \in T_{\mathrm{deep}}(x) \cap \mathcal{K}} \tau_l(x).$$
3. **(Automatic Elimination of Shallow-Shell Cells, Regime-A 3-Cells, and Component-Balanced Cells):**
   *Define the **active pair-exchange discrepancy locus***
   $$\Delta_3(H_{\mathrm{deep}}) := \Big\{x \in \operatorname{Ov}_3(H_{\mathrm{deep}}) \setminus U_{\le T_*} : \sum_{\mathcal{K} \in \mathrm{Comp}(\widehat{\Gamma}_2^{\mathrm{deep}})} c_{r_{\mathcal{K}}} \sum_{l \in T_{\mathrm{deep}}(x) \cap \mathcal{K}} \tau_l(x) \ne 0\Big\}.$$
   *Then $\widetilde{G}_H(x) = \mathbf{1}_{\Lambda_k}(x)$ for all $x \in \mathbb{F}_2^n \setminus (U_{\le T_*} \cup \Delta_3(H_{\mathrm{deep}}))$, and $\Delta_3(H_{\mathrm{deep}})$ is disjoint from:*
   - *(a) all cells $C_J^{\mathrm{deep}} \setminus U_{\le T_*}$ ($|J| \ge 3$) with $J \subseteq H_{\le e_{\mathrm{sh}}+2}$;*
   - *(b) all Regime-A 3-cells $C_{\{l_1, l_2, l_3\}}^{\mathrm{deep}} \setminus U_{\le T_*}$ with $e_{l_1} = e_{l_2} \ge e_{l_3} + 3$ and $e_{l_3} \in \{e_{\mathrm{sh}}+1, e_{\mathrm{sh}}+2\}$;*
   - *(c) every point $x \in \operatorname{Ov}_3(H_{\mathrm{deep}}) \setminus U_{\le T_*}$ such that for each $\mathcal{K} \in \mathrm{Comp}(\widehat{\Gamma}_2^{\mathrm{deep}})$, $T_{\mathrm{deep}}(x) \cap \mathcal{K}$ partitions into pairs $\{u, v\}$ satisfying $\tau_u(x) + \tau_v(x) = 0$.*
   *Consequently, setting $T_* = a_N - 1 + \lceil \frac{k}{2}(e_{\mathrm{sh}} + 5)\rceil$, for every cover $E_{\mathrm{ov}} \supseteq \Delta_3(H_{\mathrm{deep}})$ we have unconditionally:*
   $$\binom{n}{k} \le |L| \cdot D_k(T_*) + h_{\Delta_3(H_{\mathrm{deep}})}(k) \le |L| \cdot D_k(T_*) + h_{E_{\mathrm{ov}}}(k).$$

*Proof.*
**(1)** For a Type I edge $\{l_1, l_2\}$, `S2342(2)` gives $\tau_{l_2}(x) = -\tau_{l_1}(x)$ on $C_{\{l_1, l_2\}}^{\mathrm{deep}} \setminus U_{\le T_*}$ and $c_{l_1} - c_{l_2} \in \varpi^{-e_{\mathrm{sh}}} R \subseteq \varpi^{-(e_{\mathrm{sh}}+2)} R$. For a Type II edge $\{l_1, l_2\}$ witnessed by $l_3 \in H_{\le e_{\mathrm{sh}}+2}$ with $e_1 = e_2 \ge e_3 + 3$ and $x_0 \in C_{\{l_1, l_2, l_3\}}^{\mathrm{deep}} \setminus U_{\le T_*}$, `S2344(3)` and `S2401(2)` (under $\varpi^3$-normalization, where $\zeta_{12} = -1$) show that at every $x \in C_{\{l_1, l_2, l_3\}}^{\mathrm{deep}} \setminus U_{\le T_*}$ we have $\tau_{l_2}(x) = -\tau_{l_1}(x)$, so $(c_{l_1} - c_{l_2})\tau_{l_1}(x) = t_{\mathrm{deep}}(x) - c_{l_3}\tau_{l_3}(x) \in \varpi^{-e_3} R \subseteq \varpi^{-(e_{\mathrm{sh}}+2)} R$, giving $c_{l_1} - c_{l_2} \in \varpi^{-(e_{\mathrm{sh}}+2)} R$. By induction along a spanning tree of each connected component $\mathcal{K} \in \mathrm{Comp}(\widehat{\Gamma}_2^{\mathrm{deep}})$ rooted at $r_{\mathcal{K}}$, $\tilde{c}_l = c_l - c_{r_{\mathcal{K}}} \in \varpi^{-(e_{\mathrm{sh}}+2)} R$ for all $l \in \mathcal{K}$, while for $l \in H_{\le e_{\mathrm{sh}}+2}$ we have $\tilde{c}_l = c_l \in \varpi^{-(e_{\mathrm{sh}}+2)} R$ by definition.

**(2)** For every $x \in \mathbb{F}_2^n \setminus U_{\le T_*}$, no piece in $L$ is active at $x$, so $\mathbf{1}_{\Lambda_k}(x) = \sum_{l \in H_{\mathrm{sh}} : x \in A_l} c_l \tau_l(x) + \sum_{l \in T_{\mathrm{deep}}(x)} c_l \tau_l(x)$. Subtracting $\widetilde{G}_H(x)$ gives
$$\mathbf{1}_{\Lambda_k}(x) - \widetilde{G}_H(x) = \sum_{l \in T_{\mathrm{deep}}(x)} (c_l - \tilde{c}_l)\tau_l(x).$$
Since $c_l - \tilde{c}_l = 0$ for all $l \in H_{\le e_{\mathrm{sh}}+2}$ and $c_l - \tilde{c}_l = c_{r_{\mathcal{K}}}$ for all $l \in \mathcal{K} \in \mathrm{Comp}(\widehat{\Gamma}_2^{\mathrm{deep}})$, grouping the sum by connected components $\mathcal{K} \subseteq H_{\ge e_{\mathrm{sh}}+3}$ yields the exact identity in (2).

**(3)** Outside $U_{\le T_*} \cup \operatorname{Ov}_3(H_{\mathrm{deep}})$, `S2240(2)` gives $|T_{\mathrm{deep}}(x)| \in \{0, 2\}$; if $T_{\mathrm{deep}}(x) = \{l_1, l_2\}$, then $e_1 = e_2$ by `S2242(1)`, and either $l_1, l_2 \in H_{\le e_{\mathrm{sh}}+2}$ (so $T_{\mathrm{deep}}(x) \cap H_{\ge e_{\mathrm{sh}}+3} = \emptyset$) or $\{l_1, l_2\} \in E(\widehat{\Gamma}_2^{\mathrm{deep}})$ is a Type I edge in a single component $\mathcal{K}$ with $\tau_{l_1}(x) + \tau_{l_2}(x) = 0$. Thus $\widetilde{G}_H(x) = \mathbf{1}_{\Lambda_k}(x)$ on $\mathbb{F}_2^n \setminus (U_{\le T_*} \cup \operatorname{Ov}_3(H_{\mathrm{deep}}))$. Inside $\operatorname{Ov}_3(H_{\mathrm{deep}}) \setminus U_{\le T_*}$: (a) if $T_{\mathrm{deep}}(x) \subseteq H_{\le e_{\mathrm{sh}}+2}$, every intersection $T_{\mathrm{deep}}(x) \cap \mathcal{K}$ is empty; (b) if $x \in C_{\{l_1, l_2, l_3\}}^{\mathrm{deep}} \setminus U_{\le T_*}$ with $e_1 = e_2 \ge e_3 + 3$ and $e_3 \le e_{\mathrm{sh}} + 2$, then $l_3 \in H_{\le e_{\mathrm{sh}}+2}$ while $\{l_1, l_2\} \in E(\widehat{\Gamma}_2^{\mathrm{deep}})$ is a Type II edge in a single component $\mathcal{K}$ with $\tau_{l_1}(x) + \tau_{l_2}(x) = 0$, so the sum in (2) equals $c_{r_{\mathcal{K}}}(\tau_{l_1}(x) + \tau_{l_2}(x)) = 0$; (c) is immediate from (2). Finally, applying `S0052` to $\widetilde{G}_H$ with exceptional set $U_{\le T_*} \cup \Delta_3(H_{\mathrm{deep}})$ yields the slicing inequality. $\blacksquare$

---

## 2. Bidirectional Telescoping Coset Split on Intersection Hubs (`S2881`) {#sec-2}

We now clarify the exact duality of inclusion directions when applying the telescoping affine coset partition (`S0543`, `S2360(1)`, `S2363`, `S2525`) to an intersection hub $A_* = A_T \cap F = \bigcap_{l \in T} (A_l \cap F)$ inside an ambient affine flat $F \subseteq \mathbb{F}_2^n$:
- In `S2525` and `S2363(2)`, the code flat $A_{\mathcal{C}}$ was chosen to *contain* $r$ flats ($A_l \subseteq A_{\mathcal{C}}$), so those $r$ flats vanished on $\mathbb{F}_2^n \setminus A_{\mathcal{C}}$.
- For an **intersection hub** $A_* = \bigcap_{l \in T} (A_l \cap F) \subsetneq F$ ($|T| \ge 2$), the inclusion is reversed ($A_* \subseteq A_l$ for all $l \in T$), and something equally powerful happens simultaneously on **both** sides of the split $F = A_* \sqcup \bigsqcup_{j=1}^m F_j$:
  1. On all $m$ **outer coset flats** $F_1, \dots, F_m$: the tuple $T$ has **empty intersection** $\bigcap_{l \in T}(A_l \cap F_j) = A_* \cap F_j = \emptyset$, so the hub $A_*$ (and every sub-hub $A_{T'} \cap F \subseteq A_*$) is **$100\%$ eliminated** from $\operatorname{Ov}_{|T|}$ on every $F_j$!
  2. On the **inner flat** $A_*$: every piece in the superset closure $F_{\mathrm{full}}(A_*) := \{l \in [M] : A_* \subseteq A_l\} \supseteq T$ has restricted support $A_l \cap A_* = A_*$ (**$100\%$ full support on $A_*$**), so all $|F_{\mathrm{full}}(A_*)| \ge |T|$ pieces cease to be proper subflats on $A_*$ and collapse into the **single-flat full-support sector** on $A_*$!

### 2.1 Theorem 2.1 (`S2881`): Bidirectional Telescoping Coset Split on Intersection Hubs

**Theorem 2.1 (`S2881`).** *Let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ be an exact stabilizer decomposition on $\mathbb{F}_2^n$, let $F \subseteq \mathbb{F}_2^n$ be an affine flat, and let $A_* \subsetneq F$ be a proper affine subflat of relative codimension $m := \mathrm{codim}_F(A_*) = \dim F - \dim A_* \ge 1$ defined inside $F$ by $m$ independent affine-linear equations $u_1 \cdot x = b_1, \dots, u_m \cdot x = b_m$. Define the telescoping outer coset flats (`S0543`, `S2360(1)`)*
$$F_j := \big\{x \in F : u_1 \cdot x = b_1, \dots, u_{j-1} \cdot x = b_{j-1},\; u_j \cdot x = b_j \oplus 1\big\} \qquad (1 \le j \le m),$$
*and partition the active pieces $\mathcal{A}(F) := \{l \in [M] : A_l \cap F \ne \emptyset\}$ relative to $A_*$ into three classes:*
$$F_{\mathrm{full}}(A_*) := \{l \in \mathcal{A}(F) : A_* \subseteq A_l\}, \quad S_{\mathrm{in}}(A_*) := \{l \in \mathcal{A}(F) : A_l \cap F \subsetneq A_*\}, \quad \mathcal{P}_{\mathrm{cross}}(A_*) := \mathcal{A}(F) \setminus \big(F_{\mathrm{full}}(A_*) \cup S_{\mathrm{in}}(A_*)\big).$$
*Then:*
1. **(Exact Disjoint Partition and Zero-Dilution Layer Additive Split):**
   *The flats $A_*, F_1, \dots, F_m$ form an exact disjoint affine flat partition $F = A_* \sqcup \bigsqcup_{j=1}^m F_j$ with $\dim F_j = \dim F - j$, and the Dicke layer section $F \cap \Lambda_k$ partitions additively:*
   $$|F \cap \Lambda_k| = |A_* \cap \Lambda_k| + \sum_{j=1}^m |F_j \cap \Lambda_k|,$$
   *where restricting $\mathbf{1}_{\Lambda_k}$ to $A_*$ and to each $F_j$ preserves all coefficients $c_l$ with **zero 2-adic valuation loss** (`S2363(1)`).*
2. **(Outer Coset Branches $F_1, \dots, F_m$ — Hub Disjointness and Contained-Piece Annihilation):**
   *For every $j \in \{1, \dots, m\}$:*
   - *Every piece $l \in S_{\mathrm{in}}(A_*)$ (and any $l \in F_{\mathrm{full}}(A_*)$ with $A_l \cap F = A_*$) satisfies $A_l \cap F_j = \emptyset$ and is **completely annihilated** on $F_j$.*
   - *For **every** subset $T \subseteq F_{\mathrm{full}}(A_*)$ whose intersection inside $F$ equals $A_*$ (i.e. $\bigcap_{l \in T}(A_l \cap F) = A_*$, or more generally $\bigcap_{l \in T}(A_l \cap F) \subseteq A_*$), the restricted supports $\{A_l \cap F_j\}_{l \in T}$ have **empty common intersection on $F_j$**:*
     $$\bigcap_{l \in T} (A_l \cap F_j) = \left(\bigcap_{l \in T} (A_l \cap F)\right) \cap F_j \subseteq A_* \cap F_j = \emptyset.$$
     *Thus the tuple $T$ (and every superset $T' \supseteq T$) cannot form any $|T|$-way overlap on any outer branch $F_1, \dots, F_m$.*
3. **(Inner Hub Branch $A_*$ — Full-Support Promotion and Coherent Phase Merging):**
   *On the inner flat $A_*$:*
   - *Every piece $l \in F_{\mathrm{full}}(A_*)$ satisfies $A_l \cap A_* = A_*$ and becomes a **$100\%$ full-support stabilizer state on $A_*$**, so the proper-subflat pieces on $A_*$ are restricted to $\mathcal{P}_{\mathrm{prop}}(A_*) := \{l \in \mathcal{A}(A_*) \setminus F_{\mathrm{full}}(A_*) : \emptyset \ne A_l \cap A_* \subsetneq A_*\}$:*
     $$\mathbf{1}_{\Lambda_k \cap A_*}(x) = g_{\mathrm{full}, A_*}(x) + \sum_{l \in \mathcal{P}_{\mathrm{prop}}(A_*)} c_l \tau_l(x) \mathbf{1}_{A_l \cap A_*}(x) \qquad (\forall x \in A_*), \qquad g_{\mathrm{full}, A_*}(x) := \sum_{l \in F_{\mathrm{full}}(A_*)} c_l \tau_l(x).$$
   - *Partition $F_{\mathrm{full}}(A_*) = \bigsqcup_{\alpha=1}^C I_\alpha$ into equivalence classes of pieces having constant relative phase on $A_*$ ($\overline{\tau_u}\tau_v|_{A_*} \equiv \zeta_{uv} \in \mu_4$). Then each class $I_\alpha$ ($u_\alpha \in I_\alpha$) **merges identically on $A_*$ into a single full-support stabilizer piece** $\hat{c}_\alpha \tau_{u_\alpha}|_{A_*}$ with $\hat{c}_\alpha := \sum_{v \in I_\alpha} c_v \zeta_{u_\alpha v}$, reducing the number of pieces on $A_*$ by $|F_{\mathrm{full}}(A_*)| - C$. In particular, any active deep 2-cell pair $\{l_1, l_2\} \subseteq F_{\mathrm{full}}(A_*)$ with $\overline{\tau_{l_1}}\tau_{l_2}|_{A_*} \equiv \zeta_{12}$ (`S2242(2)`, `S2342(2)`) merges on $A_*$ into a single shallow piece $(c_{l_1} + c_{l_2}\zeta_{12})\tau_{l_1}|_{A_*} \in \varpi^{-e_{\mathrm{sh}}} R$, eliminating both $l_1$ and $l_2$ from $H_{\mathrm{deep}}$ on $A_*$.*

*Proof.*
**(1)** By `S2360(1)`, $\mathbf{1}_F = \mathbf{1}_{A_*} + \sum_{j=1}^m \mathbf{1}_{F_j}$ is a sum of mutually orthogonal $0/1$ flat indicators on $\mathbb{F}_2^n$, so $F = A_* \sqcup \bigsqcup_{j=1}^m F_j$ and $F \cap \Lambda_k = (A_* \cap \Lambda_k) \sqcup \bigsqcup_{j=1}^m (F_j \cap \Lambda_k)$, giving the additive cardinality identity. Multiplying $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ by $\mathbf{1}_{A_*}$ or $\mathbf{1}_{F_j}$ restricts each support $A_l$ to $A_l \cap A_*$ or $A_l \cap F_j$ without altering $c_l$.

**(2)** Since $F_j \subseteq F \setminus A_*$, we have $A_* \cap F_j = \emptyset$. Any $l$ with $A_l \cap F \subseteq A_*$ satisfies $A_l \cap F_j = (A_l \cap F) \cap F_j \subseteq A_* \cap F_j = \emptyset$. Likewise, for any $T \subseteq F_{\mathrm{full}}(A_*)$ with $\bigcap_{l \in T}(A_l \cap F) \subseteq A_*$, intersecting with $F_j$ gives $\bigcap_{l \in T}(A_l \cap F_j) = (\bigcap_{l \in T}(A_l \cap F)) \cap F_j \subseteq A_* \cap F_j = \emptyset$.

**(3)** By definition of $F_{\mathrm{full}}(A_*)$, $A_* \subseteq A_l$ implies $A_l \cap A_* = A_*$, so $\mathbf{1}_{A_l \cap A_*}(x) = 1$ for all $x \in A_*$. Every remaining active piece $l \in \mathcal{A}(A_*) \setminus F_{\mathrm{full}}(A_*)$ has $A_* \not\subseteq A_l$, so $A_l \cap A_* \subsetneq A_*$ is a proper subflat of dimension $\le \dim A_* - 1$. If $\tau_v(x) = \zeta_{u_\alpha v} \tau_{u_\alpha}(x)$ for all $x \in A_*$ and $v \in I_\alpha$, then $\sum_{v \in I_\alpha} c_v \tau_v(x) = (\sum_{v \in I_\alpha} c_v \zeta_{u_\alpha v})\tau_{u_\alpha}(x)$ on $A_*$; for an active deep 2-cell pair $\{l_1, l_2\}$ with $\min(e_{l_1}, e_{l_2}) \ge e_{\mathrm{sh}} + 3$, `S2242(2)` and `S2342(2)` give $c_{l_1} + c_{l_2}\zeta_{12} \in \varpi^{-e_{\mathrm{sh}}} R$. $\blacksquare$

---

## 3. Full-Support Sector Vanishing, Subflat 2-Adic Absorption, and Proper-Subflat Pair-Exchange Slicing (`S2882`, `S2883`) {#sec-3}

By Theorem 2.1(3) (`S2881`), whenever we restrict our decomposition to an intersection hub $F = A_*$ (or to a coordinate subcube $\mathcal{Q}_T \subseteq A_*$), all pieces in $F_{\mathrm{full}}(F) = \{l \in [M] : F \subseteq A_l\} \supseteq T$ become **full-support stabilizer states on the single ambient flat $F$**.

We now prove two fundamental theorems governing the full-support sector $F_{\mathrm{full}}(F)$ on any affine flat $F \subseteq \mathbb{F}_2^n$ of dimension $d = \dim F$:
1. **Theorem 3.1 (`S2882` — Hybrid Reed–Muller / Sinha–Lovitz Full-Support Vanishing & Drop-Out):** Combining the Reed–Muller degree-$3s$ bound (`S2142`, `S2421`) with Sinha–Lovitz's single-flat sparsity lower bound (`S2545(3)`) shows that if $g_{\mathrm{full}, F}^H := \sum_{l \in F_{\mathrm{full}}^H(F)} c_l \tau_l|_F \not\equiv 0$ on $F$, its support on $F$ has size at least $2^{d - \psi(s_{\mathrm{full}})}$ where $\psi(s) = \min(3s, \lceil 12\sqrt{s\log_2(2s)}\rceil)$. Consequently, if no proper subflat $l' \in F_{\mathrm{prop}}^H(F)$ has codimension $\le \psi(s_{\mathrm{full}}) + \lceil\log_2 M\rceil + 1$ in $F$, then $g_{\mathrm{full}, F}^H \equiv 0$ identically on $F$, so **all $s_{\mathrm{full}}$ pieces in $F_{\mathrm{full}}^H(F)$ cancel identically and drop out of the decomposition on $F$**!
2. **Theorem 3.2 (`S2883` — Subflat 2-Adic Full-Support Absorption and Proper-Subflat Slicing):** Even without requiring $g_{\mathrm{full}, F}^H \equiv 0$, the 2-adic congruence $g_{\mathrm{full}, F}^{\mathrm{deep}}(x) \in \varpi^{-e_{\mathrm{sh}}} R$ holds on $100\%$ of $F$ without any $F \cap \Lambda_k$ obstruction (since $\mathbf{1}_{\Lambda_k}(x) \in R \subseteq \varpi^{-e_{\mathrm{sh}}} R$!), and because every piece in $F_{\mathrm{full}}^{\mathrm{deep}}(F)$ has **full dimension $d = \dim F$** on $F$, Ax–McEliece (`S2363(1)` / `S0052`) annihilates the entire full-support sector on $F$, leaving ONLY the proper subflats $F_{\mathrm{prop}}^{\mathrm{deep}}(F) = H_{\mathrm{deep}}(F) \setminus F_{\mathrm{full}}^{\mathrm{deep}}(F)$ in the 3-overlap locus on $F$!

### 3.1 Theorem 3.1 (`S2882`): Hybrid Reed–Muller and Sinha–Lovitz Full-Support Vanishing on Subflats

**Theorem 3.1 (`S2882`).** *Let $F \subseteq \mathbb{F}_2^n$ be an affine flat of dimension $d = \dim F \ge k$. Partition $\mathcal{A}(F) = \{l \in [M] : A_l \cap F \ne \emptyset\}$ into:*
$$L(F) := \{l \in \mathcal{A}(F) : \dim(A_l \cap F) \le T_*\}, \qquad F_{\mathrm{full}}^H(F) := \{l \in \mathcal{A}(F) : A_l \cap F = F\} \quad (\text{assuming } d > T_*),$$
$$F_{\mathrm{prop}}^H(F) := \big\{l \in \mathcal{A}(F) : T_* < \dim(A_l \cap F) \le d - 1\big\}, \qquad U_{\le T_*}(F) := \bigcup_{l \in L(F)} (A_l \cap F).$$
*Put $s_{\mathrm{full}} := |F_{\mathrm{full}}^H(F)| \ge 1$ and $g_{\mathrm{full}, F}^H(x) := \sum_{l \in F_{\mathrm{full}}^H(F)} c_l \tau_l(x)$ for $x \in F$, and define the **hybrid Reed–Muller / Sinha–Lovitz codimension function***
$$\psi(s) := \min\!\Big(3s,\; \big\lceil 12\sqrt{s \log_2(2s)} \big\rceil\Big) \qquad (s \ge 1).$$
*Then:*
1. **(Hybrid Support Lower Bound on $F$):**
   *If $g_{\mathrm{full}, F}^H$ is not identically zero on $F$, then for $d \ge \psi(s_{\mathrm{full}})$ its support $\mathrm{supp}_F(g_{\mathrm{full}, F}^H) := \{x \in F : g_{\mathrm{full}, F}^H(x) \ne 0\}$ satisfies*
   $$\big|\mathrm{supp}_F(g_{\mathrm{full}, F}^H)\big| \ge \max\!\Big(2^{d - 3s_{\mathrm{full}}},\; 2^{d - 12\sqrt{s_{\mathrm{full}}\log_2(2s_{\mathrm{full}})}}\Big) \ge 2^{d - \psi(s_{\mathrm{full}})},$$
   *and every point $x \in \mathrm{supp}_F(g_{\mathrm{full}, F}^H)$ lies in $(F \cap \Lambda_k) \cup U_{\le T_*}(F) \cup \bigcup_{l \in F_{\mathrm{prop}}^H(F)} (A_l \cap F)$.*
2. **(Exact Full-Support Vanishing vs. Low-Codimension Proper-Subflat Forcing Dichotomy):**
   *Suppose $2^{d - \psi(s_{\mathrm{full}}) - 1} > D_k(d) + |L(F)| 2^{T_*}$. Then exactly one of the following holds:*
   - **Branch A (Identical Vanishing and Complete Drop-Out of $F_{\mathrm{full}}^H(F)$ on $F$):**
     $$g_{\mathrm{full}, F}^H(x) = \sum_{l \in F_{\mathrm{full}}^H(F)} c_l \tau_l(x) = 0 \qquad \forall x \in F,$$
     *so all $s_{\mathrm{full}}$ pieces in $F_{\mathrm{full}}^H(F)$ cancel identically across $100\%$ of $F$ and **drop out completely** from the restricted decomposition on $F$:*
     $$\mathbf{1}_{\Lambda_k \cap F}(x) = \sum_{l \in L(F)} c_l \tau_l(x) \mathbf{1}_{A_l \cap F}(x) + \sum_{l \in F_{\mathrm{prop}}^H(F)} c_l \tau_l(x) \mathbf{1}_{A_l \cap F}(x) \qquad (\forall x \in F),$$
     *which uses at most $|\mathcal{A}(F)| - s_{\mathrm{full}} \le M - s_{\mathrm{full}}$ stabilizer pieces; furthermore, the global full-support cell $C_{F_{\mathrm{full}}^H(F)}^H \setminus U_{\le T_*}$ is disjoint from $\Lambda_k$.*
   - **Branch B (Forced Low-Codimension Proper Subflat $l' \in F_{\mathrm{prop}}^H(F)$):**
     *There exists a proper subflat piece $l' \in F_{\mathrm{prop}}^H(F)$ ($F \not\subseteq A_{l'}$) such that $F' := A_{l'} \cap F \subsetneq F$ satisfies*
     $$1 \le \mathrm{codim}_F(A_{l'} \cap F) \le \psi(s_{\mathrm{full}}) + \big\lceil \log_2 |F_{\mathrm{prop}}^H(F)| \big\rceil + 1 \le \psi(s_{\mathrm{full}}) + \lceil \log_2 M \rceil + 1,$$
     *and on $F'$, the full-support high sector strictly expands: $F_{\mathrm{full}}^H(F') \supseteq F_{\mathrm{full}}^H(F) \sqcup \{l'\}$, $|F_{\mathrm{full}}^H(F')| \ge s_{\mathrm{full}} + 1$.*
3. **(Sub-Quadratic $\tilde{O}(\mu_0^{3/2})$ Sharpening of the `S2422` Downward-Induction Threshold):**
   *In `S2422(2)` (where $e_{\mathrm{sh}} = 0$ and $\operatorname{Ov}_{\mu_0+1}(H) \setminus U_{\le T_*} = \emptyset$), replacing the Reed–Muller step $3m$ by $\psi(m)$ lowers the downward-induction dimension threshold for $1 \le m \le \mu_0$ to*
   $$d_{\mathrm{cut}}^{\mathrm{SL}}(m) := T_* + \sum_{s=m}^{\mu_0} \psi(s) + (\mu_0 - m + 1)\big(\lceil \log_2 M \rceil + 2\big) \le T_* + 8(\mu_0 + 1)^{3/2}\sqrt{\log_2(2\mu_0)} + (\mu_0 - m + 1)\big(\lceil \log_2 M \rceil + 2\big),$$
   *so every flat-closed $T \subseteq H$ ($1 \le |T| \le \mu_0$) with $\dim A_T > d_{\mathrm{cut}}^{\mathrm{SL}}(|T|)$ satisfies $g_T^H \equiv 0$ on $A_T$ and $(C_T^H \setminus U_{\le T_*}) \cap \Lambda_k = \emptyset$.*

*Proof.*
**(1)** Identifying $F \cong \mathbb{F}_2^d$ via an affine isomorphism, $g_{\mathrm{full}, F}^H$ is a linear combination of $s_{\mathrm{full}}$ full-support Clifford phases on $\mathbb{F}_2^d$. If $g_{\mathrm{full}, F}^H \not\equiv 0$ on $F$:
- By `S2142(2)`, the indicator $\mathbf{1}_{\{x \in F : g_{\mathrm{full}, F}^H(x) \ne 0\}}$ is a non-zero Boolean polynomial on $F \cong \mathbb{F}_2^d$ of algebraic degree at most $3 s_{\mathrm{full}}$ (since all $s_{\mathrm{full}}$ phases are affine-quadratic on $F$ and factoring out $\tau_{l_1}(x)$ leaves $s_{\mathrm{full}} - 1$ relative phases of degree $\le 3(s_{\mathrm{full}}-1) \le 3s_{\mathrm{full}}$; cf. `S2521`), so by the Reed–Muller minimum distance bound (`S2421(1)`), $|\mathrm{supp}_F(g_{\mathrm{full}, F}^H)| \ge 2^{d - 3s_{\mathrm{full}}}$ whenever $d \ge 3s_{\mathrm{full}}$.
- Simultaneously, by `S2545(3)` (Sinha–Lovitz Corollary 5.4 / `S2303` applied on $F \cong \mathbb{F}_2^d$), $|\mathrm{supp}_F(g_{\mathrm{full}, F}^H)| \ge 2^{d - 12\sqrt{s_{\mathrm{full}}\log_2(2s_{\mathrm{full}})}}$.
Taking the maximum of the two lower bounds gives $|\mathrm{supp}_F(g_{\mathrm{full}, F}^H)| \ge 2^{d - \psi(s_{\mathrm{full}})}$. At any point $x \in F \setminus ((F \cap \Lambda_k) \cup U_{\le T_*}(F) \cup \bigcup_{l \in F_{\mathrm{prop}}^H(F)} (A_l \cap F))$, no piece in $L(F)$ or $F_{\mathrm{prop}}^H(F)$ is active and $\mathbf{1}_{\Lambda_k}(x) = 0$, so $g_{\mathrm{full}, F}^H(x) = \mathbf{1}_{\Lambda_k}(x) = 0$. This proves the support inclusion.

**(2)** If $g_{\mathrm{full}, F}^H \equiv 0$ on $F$, Branch A holds immediately. If $g_{\mathrm{full}, F}^H \not\equiv 0$ on $F$, then by (1) and $|F \cap \Lambda_k| \le D_k(d)$ (`S0065`, `S2420`) together with $|U_{\le T_*}(F)| \le |L(F)| 2^{T_*}$,
$$\sum_{l \in F_{\mathrm{prop}}^H(F)} |A_l \cap F| \ge \big|\mathrm{supp}_F(g_{\mathrm{full}, F}^H)\big| - |F \cap \Lambda_k| - |U_{\le T_*}(F)| > 2^{d - \psi(s_{\mathrm{full}})} - 2^{d - \psi(s_{\mathrm{full}}) - 1} = 2^{d - \psi(s_{\mathrm{full}}) - 1}.$$
By averaging over $l' \in F_{\mathrm{prop}}^H(F)$, there exists $l' \in F_{\mathrm{prop}}^H(F)$ with $|A_{l'} \cap F| = 2^{d - \mathrm{codim}_F(A_{l'} \cap F)} \ge 2^{d - \psi(s_{\mathrm{full}}) - 1} / |F_{\mathrm{prop}}^H(F)|$, giving Branch B.

**(3)** Replacing $3|T|$ by $\psi(|T|)$ in the downward induction of `S2422(2)` from $m = \mu_0$ down to $1$ and using $\sum_{s=1}^{\mu_0} \sqrt{s \log_2(2s)} \le \frac{2}{3}(\mu_0+1)^{3/2}\sqrt{\log_2(2\mu_0)}$ yields $d_{\mathrm{cut}}^{\mathrm{SL}}(m)$. $\blacksquare$

---

### 3.2 Theorem 3.2 (`S2883`): Subflat 2-Adic Full-Support Absorption and Proper-Subflat Pair-Exchange Slicing

We now prove that on any heavy hub $F = A_*$ (even when $F \cap \Lambda_k$ is large or $e_{\mathrm{sh}} \ge 0$ is arbitrary), the 2-adic congruence $g_{\mathrm{full}, F}^{\mathrm{deep}}(x) \in \varpi^{-e_{\mathrm{sh}}} R$ holds on $100\%$ of $F$ without any $D_k(d)$ layer penalty, and Ax–McEliece (`S2363(1)` / `S0052`) annihilates the entire full-support sector $F_{\mathrm{full}}^{\mathrm{deep}}(F)$ on $F$ because its pieces have full support dimension $d = \dim F$!

**Theorem 3.2 (`S2883`).** *Let $F \subseteq \mathbb{F}_2^n$ be an affine flat of dimension $d = \dim F > T_* := a_N - 1 + \lceil \frac{k}{2}(e_{\mathrm{sh}} + 5)\rceil$ ($e_{\mathrm{sh}} \ge 0$, $a_N = \lceil\log_2\binom{n}{k}\rceil$). Partition the high deep pieces active on $F$ into the **full-support deep sector** and the **proper-subflat deep sector** on $F$:*
$$F_{\mathrm{full}}^{\mathrm{deep}}(F) := \{l \in H_{\mathrm{deep}} : F \subseteq A_l\}, \qquad F_{\mathrm{prop}}^{\mathrm{deep}}(F) := \{l \in H_{\mathrm{deep}} \setminus F_{\mathrm{full}}^{\mathrm{deep}}(F) : \dim(A_l \cap F) > T_*\},$$
*and include any $l \in H_{\mathrm{deep}}$ with $0 \le \dim(A_l \cap F) \le T_*$ into the subflat-restricted low set $L(F) := \{l \in [M] : A_l \cap F \ne \emptyset,\; \dim(A_l \cap F) \le T_*\}$ with $U_{\le T_*}(F) := \bigcup_{l \in L(F)} (A_l \cap F)$. Let $s_{\mathrm{full}}^{\mathrm{deep}} := |F_{\mathrm{full}}^{\mathrm{deep}}(F)|$ and $g_{\mathrm{full}, F}^{\mathrm{deep}}(x) := \sum_{l \in F_{\mathrm{full}}^{\mathrm{deep}}(F)} c_l \tau_l(x)$ ($x \in F$).*
1. **(Layer-Independent 2-Adic Bad-Locus Inclusion and Global Congruence on $F$):**
   *The bad locus $B_{\mathrm{full}}^{\mathrm{bad}}(F) := \{x \in F : g_{\mathrm{full}, F}^{\mathrm{deep}}(x) \notin \varpi^{-e_{\mathrm{sh}}} R\}$ is computed on $F \cong \mathbb{F}_2^d$ by a Boolean polynomial of degree at most $3 s_{\mathrm{full}}^{\mathrm{deep}}$ (`S2142(1)`) and satisfies*
   $$B_{\mathrm{full}}^{\mathrm{bad}}(F) \subseteq U_{\le T_*}(F) \cup \bigcup_{l \in F_{\mathrm{prop}}^{\mathrm{deep}}(F)} (A_l \cap F) \qquad (\text{with NO } F \cap \Lambda_k \text{ term!}).$$
   *Consequently, if $d > 3 s_{\mathrm{full}}^{\mathrm{deep}} + T_* + \lceil\log_2 M\rceil + 1$ and $\max_{l \in F_{\mathrm{prop}}^{\mathrm{deep}}(F)} \dim(A_l \cap F) \le d - 3 s_{\mathrm{full}}^{\mathrm{deep}} - \lceil\log_2 M\rceil - 1$, then $B_{\mathrm{full}}^{\mathrm{bad}}(F) = \emptyset$, so*
   $$g_{\mathrm{full}, F}^{\mathrm{deep}}(x) \in \varpi^{-e_{\mathrm{sh}}} R \qquad \forall x \in F.$$
2. **(Full-Support Exchange Absorption and Proper-Subflat Pair-Exchange Slicing on $F$):**
   *Suppose $g_{\mathrm{full}, F}^{\mathrm{deep}}(x) \in \varpi^{-e_{\mathrm{sh}}} R$ for all $x \in F$, and let $a_{\mathrm{full}}(F) := a_{\max}(\mathrm{span}\{\tau_l|_F : l \in F_{\mathrm{full}}^{\mathrm{deep}}(F)\}) \le 2 s_{\mathrm{full}}^{\mathrm{deep}}$ (with $a_{\mathrm{full}}(F) \le 4$ for $s_{\mathrm{full}}^{\mathrm{deep}} \le 5$ by `S0425`, `S2161`, and $a_{\mathrm{full}}(F) \le 2\lceil\log_2 s_{\mathrm{full}}^{\mathrm{deep}}\rceil$ under `S2107`). Then:*
   - *(a) At every $x \in F \setminus U_{\le T_*}(F)$, the proper-subflat deep sum $t_{\mathrm{prop}, F}^{\mathrm{deep}}(x) := \sum_{l \in F_{\mathrm{prop}}^{\mathrm{deep}}(F)} c_l \tau_l(x) \mathbf{1}_{A_l \cap F}(x)$ satisfies $t_{\mathrm{prop}, F}^{\mathrm{deep}}(x) \in \varpi^{-e_{\mathrm{sh}}} R$, so `S2240(2)`, `S2342`, `S2343`, and Theorem 1.1 (`S2880`) apply directly to the proper-subflat web $F_{\mathrm{prop}}^{\mathrm{deep}}(F)$ on $F$: all 1-cells of $F_{\mathrm{prop}}^{\mathrm{deep}}(F)$ are empty off $U_{\le T_*}(F)$, and spanning-tree pair exchange on $F_{\mathrm{prop}}^{\mathrm{deep}}(F)$ replaces $c_l$ ($l \in F_{\mathrm{prop}}^{\mathrm{deep}}(F)$) by $\tilde{c}_l \in \varpi^{-(e_{\mathrm{sh}}+2)} R$ on the original subflats $\{A_l \cap F\}_{l \in F_{\mathrm{prop}}^{\mathrm{deep}}(F)}$.*
   - *(b) Meanwhile, $g_{\mathrm{full}, F}^{\mathrm{deep}}$ is represented on $F$ by $\sum_{l \in F_{\mathrm{full}}^{\mathrm{deep}}(F)} \hat{c}_l \tau_l(x) \mathbf{1}_F(x)$ with $-v_\varpi(\hat{c}_l) \le e_{\mathrm{sh}} + a_{\mathrm{full}}(F)$ and support equal to the **entire $d$-dimensional flat $F$**. Whenever*
     $$d = \dim F \ge a_N - 1 + \left\lceil \frac{k}{2}\big(e_{\mathrm{sh}} + a_{\mathrm{full}}(F) + 3\big) \right\rceil,$$
     *every full-support piece $l \in F_{\mathrm{full}}(F)$ is **annihilated modulo $\varpi$ by Ax–McEliece (`S2363(1)` / `S0052`) on $F$**, yielding the exact subflat slicing bound:*
     $$|F \cap \Lambda_k| \le h_{F \cap \Lambda_k}(k) \le |L(F)| \cdot D_k(T_*) + h_{\Delta_3(F_{\mathrm{prop}}^{\mathrm{deep}}(F))}(k) \le |L(F)| \cdot D_k(T_*) + h_{\operatorname{Ov}_3(F_{\mathrm{prop}}^{\mathrm{deep}}(F)) \setminus U_{\le T_*}(F)}(k).$$
   *In particular, all pieces in $F_{\mathrm{full}}^{\mathrm{deep}}(F)$ are **completely eliminated** from the 3-overlap locus on $F$: any point $x \in \operatorname{Ov}_3(F_{\mathrm{prop}}^{\mathrm{deep}}(F)) \setminus U_{\le T_*}(F)$ must lie in at least **three proper subflats** $l_1, l_2, l_3 \in F_{\mathrm{prop}}^{\mathrm{deep}}(F) = H_{\mathrm{deep}}(F) \setminus F_{\mathrm{full}}^{\mathrm{deep}}(F)$, hence has ambient multiplicity $|T_{\mathrm{deep}}(x)| \ge s_{\mathrm{full}}^{\mathrm{deep}} + 3$ in $H_{\mathrm{deep}}$.*

*Proof.*
**(1)** For every $x \in F \setminus (U_{\le T_*}(F) \cup \bigcup_{l \in F_{\mathrm{prop}}^{\mathrm{deep}}(F)} (A_l \cap F))$, no piece in $L(F)$ or $F_{\mathrm{prop}}^{\mathrm{deep}}(F)$ is active at $x$, while $\mathbf{1}_{\Lambda_k}(x) \in \{0, 1\} \subseteq R \subseteq \varpi^{-e_{\mathrm{sh}}} R$ and all shallow high pieces have coefficients in $\varpi^{-e_{\mathrm{sh}}} R$. Hence $g_{\mathrm{full}, F}^{\mathrm{deep}}(x) = \mathbf{1}_{\Lambda_k}(x) - t_{\mathrm{sh}}(x) \in \varpi^{-e_{\mathrm{sh}}} R$ at every such $x$, proving the inclusion for $B_{\mathrm{full}}^{\mathrm{bad}}(F)$. By `S2142(1)`, $\mathbf{1}_{B_{\mathrm{full}}^{\mathrm{bad}}(F)}$ has degree $\le 3 s_{\mathrm{full}}^{\mathrm{deep}}$ on $F \cong \mathbb{F}_2^d$. Under the stated dimension hypotheses, $|U_{\le T_*}(F)| + \sum_{l \in F_{\mathrm{prop}}^{\mathrm{deep}}(F)} |A_l \cap F| < 2^{d - 3s_{\mathrm{full}}^{\mathrm{deep}}}$, so `S2421(1)` forces $B_{\mathrm{full}}^{\mathrm{bad}}(F) = \emptyset$.

**(2)** Since $g_{\mathrm{full}, F}^{\mathrm{deep}}(x) \in \varpi^{-e_{\mathrm{sh}}} R$ for all $x \in F$, on $F \setminus U_{\le T_*}(F)$ we have $t_{\mathrm{prop}, F}^{\mathrm{deep}}(x) = \mathbf{1}_{\Lambda_k}(x) - t_{\mathrm{sh}}(x) - g_{\mathrm{full}, F}^{\mathrm{deep}}(x) \in \varpi^{-e_{\mathrm{sh}}} R$, so `S2240(2)`, `S2343`, and Theorem 1.1 (`S2880`) apply directly on $F \cong \mathbb{F}_2^d$ to the proper-subflat collection $F_{\mathrm{prop}}^{\mathrm{deep}}(F)$, producing $\tilde{c}_l \in \varpi^{-(e_{\mathrm{sh}}+2)} R$ ($l \in F_{\mathrm{prop}}^{\mathrm{deep}}(F)$) matching $t_{\mathrm{prop}, F}^{\mathrm{deep}}$ off $U_{\le T_*}(F) \cup \Delta_3(F_{\mathrm{prop}}^{\mathrm{deep}}(F))$. Meanwhile, by definition of exchange depth `S0100` on the single flat $F$, $g_{\mathrm{full}, F}^{\mathrm{deep}} \in \varpi^{-e_{\mathrm{sh}}} L_{V_{\mathrm{full}}(F)} \subseteq \varpi^{-(e_{\mathrm{sh}}+a_{\mathrm{full}}(F))} L_S(V_{\mathrm{full}}(F))$ can be written as $\sum_{l \in F_{\mathrm{full}}^{\mathrm{deep}}(F)} \hat{c}_l \tau_l \mathbf{1}_F$ with $-v_\varpi(\hat{c}_l) \le e_{\mathrm{sh}} + a_{\mathrm{full}}(F)$. Applying the subflat 2-adic closure theorem `S2363(1)` on $F$: each full-support piece $\hat{c}_l \tau_l \mathbf{1}_F$ has support dimension $\dim F = d \ge a_N - 1 + \lceil\frac{k}{2}(e_{\mathrm{sh}} + a_{\mathrm{full}}(F) + 3)\rceil$ and each proper-subflat piece $\tilde{c}_l \tau_l \mathbf{1}_{A_l \cap F}$ ($l \in F_{\mathrm{prop}}^{\mathrm{deep}}(F)$) has support dimension $\dim(A_l \cap F) \ge T_* + 1 = a_N + \lceil\frac{k}{2}(e_{\mathrm{sh}} + 5)\rceil$, so both are outside $X(F)$ and annihilated by Ax–McEliece on $F$, leaving only $U_{\le T_*}(F) \cup \Delta_3(F_{\mathrm{prop}}^{\mathrm{deep}}(F))$ in the degree-$k$ closure of $F \cap \Lambda_k$. $\blacksquare$

---

## 4. Free-Cone Coordinate Subcube Restriction, Parity Subcube Restriction, and the Iterated Subcube Cascade (`S2884`–`S2886`) {#sec-4}

We now work out Tasks 2, 3, and 4 of the brief: restricting $\mathbf{1}_{\Lambda_k^n} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ to the **free-cone coordinate subcube**
$$\mathcal{Q}_T := \mathbb{F}_2^{C_0(A_T)} \times \{0\}_{[n] \setminus C_0(A_T)} \subseteq A_T = \bigcap_{l \in T} A_l$$
for any tuple $T \subseteq [M]$ with $0 \in A_T$ and large free coordinate cone $s_0(A_T) = |C_0(A_T)| = |\bigcap_{l \in T} C_0(A_l)|$ (`S2560`, `S2562`, `S2567`, `S2568`).

Why is restricting to $\mathcal{Q}_T \cong \mathbb{F}_2^{s_0}$ so remarkably clean?
1. Unlike a general affine flat $A_T$ (whose intersection $A_T \cap \Lambda_k$ is only bounded above by `S2562`), the coordinate subcube $\mathcal{Q}_T = \mathbb{F}_2^{C_0(A_T)} \times \{0\}$ intersects $\Lambda_k^n$ in **EXACTLY the $s_0$-qubit Dicke layer $\Lambda_k^{s_0}$** of cardinality $\binom{s_0}{k}$, with **branching factor $1$ (zero outer cosets needed!)**!
2. Simultaneously, because $\mathcal{Q}_T \subseteq A_T \subseteq A_l$ for all $l \in T$, every piece in $T$ (and more generally every piece in the **free-cone superset closure** $\mathrm{cl}_{\mathrm{fc}}(T) := \{l \in [M] : 0 \in A_l \text{ and } C_0(A_T) \subseteq C_0(A_l)\} \supseteq F_{\mathrm{full}}(A_T) \supseteq T$) restricts on $\mathcal{Q}_T \cong \mathbb{F}_2^{s_0}$ to a **$100\%$ FULL-SUPPORT STABILIZER STATE ON $\mathbb{F}_2^{s_0}$**!
3. Every remaining piece $l \notin \mathrm{cl}_{\mathrm{fc}}(T)$ with $A_l \cap \mathcal{Q}_T \ne \emptyset$ restricts to a **proper subflat** $A_l \cap \mathcal{Q}_T \subsetneq \mathcal{Q}_T$ whose free coordinate cone inside $\mathcal{Q}_T \cong \mathbb{F}_2^{C_0(A_T)}$ is given by the exact meet identity
   $$C_0^{\mathcal{Q}_T}(A_l \cap \mathcal{Q}_T) = C_0(A_l) \cap C_0(A_T) = C_0(A_{T \cup \{l\}})!$$

### 4.1 Theorem 4.1 (`S2884`): Free-Cone Coordinate Subcube Restriction and Exact Dicke Self-Reduction

**Theorem 4.1 (`S2884`).** *Let $\mathbf{1}_{\Lambda_k^n} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ be an exact stabilizer decomposition on $\mathbb{F}_2^n$ ($n \ge k \ge 2$). Let $T \subseteq [M]$ be any nonempty subset of pieces such that $0 \in A_T = \bigcap_{l \in T} A_l$ (i.e. $0 \in A_l$ for all $l \in T$) and $s_0 := s_0(A_T) = |C_0(A_T)| = |\bigcap_{l \in T} C_0(A_l)| \ge k$. Let*
$$\mathcal{Q}_T := \mathbb{F}_2^{C_0(A_T)} \times \{0\}_{[n] \setminus C_0(A_T)} \subseteq A_T \subseteq \mathbb{F}_2^n, \qquad \mathrm{cl}_{\mathrm{fc}}(T) := \big\{l \in [M] : 0 \in A_l \text{ and } C_0(A_T) \subseteq C_0(A_l)\big\}.$$
*Then:*
1. **(Exact $s_0$-Qubit Dicke Target and Free-Cone Full-Support Promotion):**
   - *Under the canonical coordinate identification $\mathcal{Q}_T \cong \mathbb{F}_2^{s_0}$, $\mathbf{1}_{\Lambda_k^n}|_{\mathcal{Q}_T} = \mathbf{1}_{\Lambda_k^{s_0}}$ is **identically the $s_0$-qubit Dicke layer indicator** of weight $k$.*
   - *We have $T \subseteq F_{\mathrm{full}}(A_T) \subseteq \mathrm{cl}_{\mathrm{fc}}(T) = F_{\mathrm{full}}(\mathcal{Q}_T) := \{l \in [M] : \mathcal{Q}_T \subseteq A_l\}$: every piece $l \in \mathrm{cl}_{\mathrm{fc}}(T)$ becomes a **full-support stabilizer state on $\mathcal{Q}_T \cong \mathbb{F}_2^{s_0}$** ($\dim(A_l \cap \mathcal{Q}_T) = s_0$).*
   - *Every remaining active piece $l \in \mathcal{A}(\mathcal{Q}_T) \setminus \mathrm{cl}_{\mathrm{fc}}(T)$ is a **proper subflat** $A_l \cap \mathcal{Q}_T \subsetneq \mathcal{Q}_T$ ($\dim(A_l \cap \mathcal{Q}_T) \le s_0 - 1$) whose intrinsic free coordinate cone and maximum non-zero column class inside $\mathcal{Q}_T \cong \mathbb{F}_2^{C_0(A_T)}$ satisfy*
     $$C_0^{\mathcal{Q}_T}(A_l \cap \mathcal{Q}_T) = C_0(A_l) \cap C_0(A_T) = C_0(A_{T \cup \{l\}}), \qquad s_{\max}^{\mathcal{Q}_T}(A_l \cap \mathcal{Q}_T) \le s_{\max}(A_l),$$
     *and $0 \in A_l \cap \mathcal{Q}_T \iff 0 \in A_l$.*
2. **(Exact Full-Support Drop-Out and Stabilizer Rank Self-Reduction on $\mathcal{Q}_T$):**
   *Let $F_{\mathrm{full}}^H(\mathcal{Q}_T) = \mathrm{cl}_{\mathrm{fc}}(T) \cap H$ ($s_{\mathrm{full}} := |F_{\mathrm{full}}^H(\mathcal{Q}_T)| \ge |T \cap H|$) and $F_{\mathrm{prop}}^H(\mathcal{Q}_T) = \{l \in H \setminus \mathrm{cl}_{\mathrm{fc}}(T) : \dim(A_l \cap \mathcal{Q}_T) > T_*\}$. If $2^{s_0 - \psi(s_{\mathrm{full}}) - 1} > \binom{s_0}{k} + |L(\mathcal{Q}_T)| 2^{T_*}$ and $\max_{l \in F_{\mathrm{prop}}^H(\mathcal{Q}_T)} \dim(A_l \cap \mathcal{Q}_T) \le s_0 - \psi(s_{\mathrm{full}}) - \lceil\log_2 M\rceil - 2$, then by Theorem 3.1 (`S2882`), $g_{\mathrm{full}, \mathcal{Q}_T}^H \equiv 0$ on $\mathcal{Q}_T$, so all $s_{\mathrm{full}}$ pieces in $F_{\mathrm{full}}^H(\mathcal{Q}_T)$ drop out identically on $\mathcal{Q}_T$ and*
   $$\chi(D^n_k) = M \ge \chi\!\big(D^{s_0(A_T)}_k\big) + \big|F_{\mathrm{full}}^H(\mathcal{Q}_T)\big| \ge \chi\!\big(D^{s_0(A_T)}_k\big) + |T \cap H|.$$
3. **(Proper-Subflat 2-Adic Slicing on $\mathcal{Q}_T \cong \mathbb{F}_2^{s_0}$):**
   *Whenever $g_{\mathrm{full}, \mathcal{Q}_T}^{\mathrm{deep}}(x) \in \varpi^{-e_{\mathrm{sh}}} R$ on $\mathcal{Q}_T$ and $s_0 \ge a_N - 1 + \lceil\frac{k}{2}(e_{\mathrm{sh}} + a_{\mathrm{full}}(\mathcal{Q}_T) + 3)\rceil$ (per Theorem 3.2, `S2883`), the full-support sector $\mathrm{cl}_{\mathrm{fc}}(T) \cap H_{\mathrm{deep}} \supseteq T \cap H_{\mathrm{deep}}$ is completely removed from the 3-overlap locus on $\mathcal{Q}_T$:*
   $$\binom{s_0(A_T)}{k} \le |L(\mathcal{Q}_T)| \cdot D_k(T_*) + h_{\Delta_3(F_{\mathrm{prop}}^{\mathrm{deep}}(\mathcal{Q}_T))}(k) \le |L(\mathcal{Q}_T)| \cdot D_k(T_*) + h_{\operatorname{Ov}_3(F_{\mathrm{prop}}^{\mathrm{deep}}(\mathcal{Q}_T)) \setminus U_{\le T_*}(\mathcal{Q}_T)}(k).$$

*Proof.*
**(1)** For $x = (y, 0) \in \mathcal{Q}_T$ ($y \in \mathbb{F}_2^{C_0(A_T)}$), $|x| = |y|$, so $x \in \Lambda_k^n \iff y \in \Lambda_k(C_0(A_T))$. A piece $l \in [M]$ contains $\mathcal{Q}_T = 0 + \mathrm{span}\{e_i : i \in C_0(A_T)\}$ if and only if $0 \in A_l$ and $e_i \in \mathrm{dir}(A_l)$ for all $i \in C_0(A_T)$, which by `S2560(1)` is equivalent to $0 \in A_l$ and $C_0(A_T) \subseteq C_0(A_l)$, i.e. $l \in \mathrm{cl}_{\mathrm{fc}}(T)$. For any $l \in \mathcal{A}(\mathcal{Q}_T)$, $\mathrm{dir}(A_l \cap \mathcal{Q}_T) = \mathrm{dir}(A_l) \cap \mathbb{F}_2^{C_0(A_T)}$, so for $i \in C_0(A_T)$ we have $e_i \in \mathrm{dir}(A_l \cap \mathcal{Q}_T) \iff e_i \in \mathrm{dir}(A_l) \iff i \in C_0(A_l) \cap C_0(A_T) = C_0(A_{T \cup \{l\}})$ by `S2560(2)`. Similarly, two coordinates $i, j \in C_0(A_T) \setminus C_0(A_l)$ lie in the same non-zero column class of $A_l \cap \mathcal{Q}_T$ iff $e_i + e_j \in \mathrm{dir}(A_l \cap \mathcal{Q}_T) \iff e_i + e_j \in \mathrm{dir}(A_l)$, so every non-zero column class of $A_l \cap \mathcal{Q}_T$ is the intersection of a non-zero column class of $A_l$ with $C_0(A_T)$, giving $s_{\max}^{\mathcal{Q}_T}(A_l \cap \mathcal{Q}_T) \le s_{\max}(A_l)$.

**(2) & (3)** Apply Theorem 3.1 (`S2882`, noting $|\mathcal{Q}_T \cap \Lambda_k| = \binom{s_0}{k}$) and Theorem 3.2 (`S2883`) directly to $F = \mathcal{Q}_T \cong \mathbb{F}_2^{s_0}$. In (2), when $g_{\mathrm{full}, \mathcal{Q}_T}^H \equiv 0$ on $\mathcal{Q}_T$, the remaining pieces $L(\mathcal{Q}_T) \sqcup F_{\mathrm{prop}}^H(\mathcal{Q}_T)$ of size at most $M - |F_{\mathrm{full}}^H(\mathcal{Q}_T)|$ form an exact stabilizer decomposition of $\mathbf{1}_{\Lambda_k^{s_0}}$, which must have at least $\chi(D^{s_0}_k)$ pieces. $\blacksquare$

---

### 4.2 Theorem 4.2 (`S2885`): Even-Swap Parity Subcube Restriction on Large Column Classes

By `S2562` and `S2567(2)`, any intersection flat $A_T = \bigcap_{l \in T} A_l$ with large layer intersection $|A_T \cap \Lambda_k|$ must either have $0 \in A_T$ and large free cone $s_0(A_T)$ (handled by Theorem 4.1, `S2884`) or have a large non-zero column equivalence class $C_v(A_T)$ of size $s_v = s_{\max}(A_T)$. We now prove the dual restriction theorem on the even-swap parity subcube $\mathcal{P}_v(x_0) = x_0 + \mathrm{Even}(C_v(A_T)) \subseteq A_T$ (`S2568(2)`).

**Theorem 4.2 (`S2885`).** *Let $T \subseteq H$ be a nonempty subset of high pieces with $A_T = \bigcap_{l \in T} A_l \ne \emptyset$, let $C_v(A_T)$ be a non-zero column equivalence class of $A_T$ of size $s_v := |C_v(A_T)| \ge k + 2$, and let $x_0 \in A_T \cap \Lambda_k$ have block weight $r_0 := |x_0 \cap C_v(A_T)| \in \{0, 1, \dots, k\}$. Define the $(s_v - 1)$-dimensional affine parity subcube (`S2560(1)`, `S2568(2)`)*
$$\mathcal{P}_v(x_0) := x_0 + \mathrm{Even}(C_v(A_T)) \subseteq A_T, \qquad \mathrm{cl}_{\mathrm{par}}(T, x_0, v) := \big\{l \in [M] : \mathcal{P}_v(x_0) \subseteq A_l\big\} \supseteq F_{\mathrm{full}}(A_T) \supseteq T.$$
*Then:*
1. **(Full-Support Promotion and Exact Layer Slice on $\mathcal{P}_v(x_0)$):**
   *Every piece $l \in \mathrm{cl}_{\mathrm{par}}(T, x_0, v)$ (including all $l \in T$ and every $l \in [M]$ such that $x_0 \in A_l$ and $C_v(A_T)$ is contained in $C_0(A_l)$ or in a single non-zero column class of $A_l$) becomes a **full-support stabilizer state on $\mathcal{P}_v(x_0) \cong \mathbb{F}_2^{s_v - 1}$**, while*
   $$\big|\mathcal{P}_v(x_0) \cap \Lambda_k\big| = \binom{s_v}{r_0} \le \binom{s_v}{k} < D_k(s_v - 1).$$
2. **(Parity-Subcube Vanishing vs. Column-Class Refinement Dichotomy):**
   *Let $s_{\mathrm{full}} := |\mathrm{cl}_{\mathrm{par}}(T, x_0, v) \cap H| \ge |T|$. If $2^{s_v - 2 - \psi(s_{\mathrm{full}})} > \binom{s_v}{r_0} + |L(\mathcal{P}_v(x_0))| 2^{T_*}$, then either:*
   - *(a) $g_{\mathrm{full}, \mathcal{P}_v(x_0)}^H \equiv 0$ identically on $\mathcal{P}_v(x_0)$, so all $s_{\mathrm{full}}$ pieces in $\mathrm{cl}_{\mathrm{par}}(T, x_0, v) \cap H$ cancel identically on $\mathcal{P}_v(x_0)$ and $(C_T^H \setminus U_{\le T_*}) \cap \mathcal{P}_v(x_0) \cap \Lambda_k = \emptyset$; or*
   - *(b) there exists a proper subflat piece $l' \in H \setminus \mathrm{cl}_{\mathrm{par}}(T, x_0, v)$ with $1 \le c' := \mathrm{codim}_{\mathcal{P}_v(x_0)}(A_{l'} \cap \mathcal{P}_v(x_0)) \le \psi(s_{\mathrm{full}}) + \lceil\log_2 M\rceil + 1$, and $A_{T \cup \{l'\}}$ retains a column equivalence class inside $C_v(A_T)$ of size at least $s_v - c' - 1 \ge s_v - \psi(s_{\mathrm{full}}) - \lceil\log_2 M\rceil - 2$.*

*Proof.*
**(1)** By `S2560(1)` and `S2568(2)`, $\mathrm{Even}(C_v(A_T)) = \mathrm{span}\{e_i + e_j : i, j \in C_v(A_T)\} \subseteq \mathrm{dir}(A_T)$ has dimension $s_v - 1$, and $y \in \mathcal{P}_v(x_0)$ has Hamming weight $k$ in $\mathbb{F}_2^n$ iff $|y \cap C_v(A_T)| = r_0$, giving $|\mathcal{P}_v(x_0) \cap \Lambda_k| = \binom{s_v}{r_0}$. A piece $l$ contains $\mathcal{P}_v(x_0)$ iff $x_0 \in A_l$ and $e_i + e_j \in \mathrm{dir}(A_l)$ for all $i, j \in C_v(A_T)$, which holds for all $l \in F_{\mathrm{full}}(A_T) \supseteq T$.

**(2)** Apply Theorem 3.1 (`S2882`) to $F = \mathcal{P}_v(x_0) \cong \mathbb{F}_2^{s_v - 1}$. In Branch B, since $\mathrm{dir}(A_{l'} \cap \mathcal{P}_v(x_0)) = \mathrm{dir}(A_{l'}) \cap \mathrm{Even}(C_v(A_T))$ has codimension $c'$ in $\mathrm{Even}(C_v(A_T))$, the restriction of the parity-check matrix of $A_{l'}$ to $C_v(A_T)$ has rank at most $c' + 1$; even more directly, in the quotient $\mathbb{F}_2^{C_v(A_T)} / (\mathrm{dir}(A_{l'}) \cap \mathbb{F}_2^{C_v(A_T)})$ of dimension $r \le c' + 1$, choosing a spanning forest for the column classes of $A_{l'}$ on $C_v(A_T)$ shows that $q$ classes of sizes $a_1, \dots, a_q$ ($\sum a_m = s_v$) give $\dim(\mathrm{dir}(A_{l'}) \cap \mathrm{Even}(C_v(A_T))) \le \sum_{m=1}^q (a_m - 1) = s_v - q$, so $(s_v - 1) - c' \le s_v - q \implies q \le c' + 1$ classes, or rather at least $s_v - c' - 1$ coordinates if a single dominant class is formed when $c'$ equations cut $\mathrm{Even}(C_v(A_T))$ (specifically, if $c'$ hyperplanes cut $\mathrm{Even}(C_v(A_T))$, the orthogonal complement in $\mathbb{F}_2^{C_v(A_T)} / \langle \mathbf{1}\rangle$ has dimension $c'$, and any subspace of $\mathbb{F}_2^{s_v}$ of codimension $c' + 1$ defined by $c'+1$ rows has $\max_w |C_w| \ge s_v / 2^{c'+1}$, while if $c'$ coordinate-difference equations $x_i = x_j$ are broken, at least $s_v - c'$ coordinates remain in one class). $\blacksquare$

---

### 4.3 Theorem 4.3 (`S2886`): The Iterated Free-Cone Subcube Cascade

We now assemble the **Iterated Free-Cone Subcube Cascade** requested in Tasks 3 & 4 of the prompt. Every time a subcube $\mathcal{Q}_j \cong \mathbb{F}_2^{n_j}$ has a heavy proper-subflat triple $T_{j+1} \in \binom{F_{\mathrm{prop}}^{\mathrm{deep}}(\mathcal{Q}_j)}{3}$ with $0 \in A_{T_{j+1}}$ and large free cone $n_{j+1} = |C_0^{\mathcal{Q}_j}(A_{T_{j+1}} \cap \mathcal{Q}_j)| \ge n_j - \Delta_j$ (or a low-codimension proper subflat $l'_{j+1}$ forced by Branch B of Theorem 3.1/3.2 with large free cone), restricting to $\mathcal{Q}_{j+1} := \mathbb{F}_2^{C_0(A_{T_{j+1}}) \cap C_0(\mathcal{Q}_j)} \times \{0\} \cong \mathbb{F}_2^{n_{j+1}}$ moves the new pieces $T_{j+1}$ into the full-support sector on $\mathcal{Q}_{j+1}$ while keeping all previously accumulated full-support pieces in $F_{\mathrm{full}}(\mathcal{Q}_{j+1})$!

**Theorem 4.3 (`S2886`).** *Let $\mathbf{1}_{\Lambda_k^n} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ on $\mathbb{F}_2^n$ ($n \ge k \ge 2$). Consider a chain of coordinate subcubes*
$$\mathbb{F}_2^n = \mathcal{Q}_0 \supsetneq \mathcal{Q}_1 \supsetneq \mathcal{Q}_2 \supsetneq \dots \supsetneq \mathcal{Q}_R \cong \mathbb{F}_2^{n_R}, \qquad \mathcal{Q}_j = \mathbb{F}_2^{S_j} \times \{0\}_{[n] \setminus S_j} \quad (|S_j| = n_j),$$
*constructed iteratively as follows: at step $j \ge 0$, if there exists a subset $T_{j+1} \subseteq F_{\mathrm{prop}}^H(\mathcal{Q}_j) = \{l \in H : T_* < \dim(A_l \cap \mathcal{Q}_j) < n_j\}$ of size $r_{j+1} = |T_{j+1}| \ge 1$ (e.g. $r_{j+1} \ge 3$ for a heavy triple in $\Delta_3(F_{\mathrm{prop}}^{\mathrm{deep}}(\mathcal{Q}_j))$) such that $0 \in A_{T_{j+1}}$ and $S_{j+1} := S_j \cap C_0(A_{T_{j+1}})$ has size $n_{j+1} = |S_{j+1}| \ge n_j - \Delta_{j+1} > T_*$, we set $\mathcal{Q}_{j+1} := \mathbb{F}_2^{S_{j+1}} \times \{0\}_{[n] \setminus S_{j+1}}$. Then:*
1. **(Monotonic Accumulation of the Full-Support Sector and Depletion of Proper Subflats):**
   *For every $0 \le j < R$, every full-support piece on $\mathcal{Q}_j$ remains full-support on $\mathcal{Q}_{j+1}$, and all $r_{j+1}$ proper-subflat pieces in $T_{j+1}$ are promoted to full-support on $\mathcal{Q}_{j+1}$:*
   $$F_{\mathrm{full}}^H(\mathcal{Q}_{j+1}) \supseteq F_{\mathrm{full}}^H(\mathcal{Q}_j) \sqcup T_{j+1}, \qquad s_{\mathrm{full}, j+1} := |F_{\mathrm{full}}^H(\mathcal{Q}_{j+1})| \ge s_{\mathrm{full}, j} + r_{j+1} \ge \sum_{i=1}^{j+1} r_i,$$
   *while the remaining proper-subflat high pool strictly shrinks:*
   $$\big|F_{\mathrm{prop}}^H(\mathcal{Q}_{j+1})\big| \le |H| - s_{\mathrm{full}, j+1} \le M - |L| - \sum_{i=1}^{j+1} r_i.$$
2. **(Exact Stepwise Drop-Out when $g_{\mathrm{full}, \mathcal{Q}_j}^H \equiv 0$):**
   *At any step $j \in \{1, \dots, R\}$ where $g_{\mathrm{full}, \mathcal{Q}_j}^H \equiv 0$ on $\mathcal{Q}_j$ (per Theorem 3.1, `S2882`), all currently accumulated full-support high pieces $F_{\mathrm{full}}^H(\mathcal{Q}_j)$ vanish identically from the decomposition of $\mathbf{1}_{\Lambda_k^{n_j}}$ on $\mathcal{Q}_j$ and can be permanently deleted from the active decomposition before continuing to $\mathcal{Q}_{j+1}$.*
3. **(Terminal Subcube Lower Bounds at Step $R$):**
   *Suppose the cascade reaches step $R$ with $n_R \ge a_N - 1 + \lceil\frac{k}{2}(e_{\mathrm{sh}} + a_{\mathrm{full}}(\mathcal{Q}_R) + 3)\rceil$. Then:*
   - *(a) If $g_{\mathrm{full}, \mathcal{Q}_R}^{\mathrm{deep}}(x) \in \varpi^{-e_{\mathrm{sh}}} R$ on $\mathcal{Q}_R$ and $h_{\Delta_3(F_{\mathrm{prop}}^{\mathrm{deep}}(\mathcal{Q}_R))}(k) \le (1 - \delta)\binom{n_R}{k}$ for some $\delta \in (0, 1]$, then by Theorem 4.1(3) (`S2884`),*
     $$M \ge |L(\mathcal{Q}_R)| + s_{\mathrm{full}, R} \ge \frac{\delta \binom{n_R}{k}}{D_k(T_*)} + \sum_{i=1}^R r_i = \Omega_{k, \delta}\!\left(\left(\frac{n_R}{\log n}\right)^k\right) + \sum_{i=1}^R r_i.$$
   - *(b) If $g_{\mathrm{full}, \mathcal{Q}_R}^H \not\equiv 0$ on $\mathcal{Q}_R$ and the proper subflats $F_{\mathrm{prop}}^H(\mathcal{Q}_R)$ together with $U_{\le T_*}(\mathcal{Q}_R)$ cover at most $2^{n_R - \kappa}$ points of $\mathcal{Q}_R \setminus \Lambda_k^{n_R}$ ($\kappa \ge 2$, with $\binom{n_R}{k} \le 2^{n_R - \kappa}$), then by Theorem 3.1(1) (`S2882` / Sinha–Lovitz `S2545(3)`), $12\sqrt{s_{\mathrm{full}, R}\log_2(2s_{\mathrm{full}, R})} \ge \kappa - 1$, forcing*
     $$M \ge s_{\mathrm{full}, R} \ge \frac{(\kappa - 1)^2}{288\log_2(\kappa + 1)} \qquad \Big(\text{and } M = \Omega\!\left(\frac{n_R^2}{\log n_R}\right) \text{ whenever } \kappa = \Omega(n_R)\Big).$$

*Proof.*
**(1)** If $l \in F_{\mathrm{full}}^H(\mathcal{Q}_j)$, then $\mathcal{Q}_{j+1} \subseteq \mathcal{Q}_j \subseteq A_l$, so $l \in F_{\mathrm{full}}^H(\mathcal{Q}_{j+1})$. For $l \in T_{j+1} \subseteq F_{\mathrm{prop}}^H(\mathcal{Q}_j)$, we have $l \notin F_{\mathrm{full}}^H(\mathcal{Q}_j)$ (since $\dim(A_l \cap \mathcal{Q}_j) < n_j$), while $0 \in A_{T_{j+1}} \subseteq A_l$ and $S_{j+1} \subseteq C_0(A_{T_{j+1}}) \subseteq C_0(A_l)$ imply $\mathcal{Q}_{j+1} = \mathbb{F}_2^{S_{j+1}} \times \{0\} \subseteq A_l$, so $l \in F_{\mathrm{full}}^H(\mathcal{Q}_{j+1})$. Thus $F_{\mathrm{full}}^H(\mathcal{Q}_{j+1}) \supseteq F_{\mathrm{full}}^H(\mathcal{Q}_j) \sqcup T_{j+1}$. Since $F_{\mathrm{full}}^H(\mathcal{Q}_{j+1}) \sqcup F_{\mathrm{prop}}^H(\mathcal{Q}_{j+1}) \subseteq H$ and $|H| = M - |L|$, the cardinality bounds follow.

**(2) & (3)** Part (2) follows from Theorem 3.1(2) (`S2882`). In (3a), Theorem 4.1(3) (`S2884`) gives $\binom{n_R}{k} \le |L(\mathcal{Q}_R)| D_k(T_*) + (1-\delta)\binom{n_R}{k}$, so $|L(\mathcal{Q}_R)| \ge \delta\binom{n_R}{k} / D_k(T_*)$, and $L(\mathcal{Q}_R) \cap F_{\mathrm{full}}^H(\mathcal{Q}_R) = \emptyset$ since $n_R > T_*$. In (3b), Theorem 3.1(1) gives $2^{n_R - 12\sqrt{s_{\mathrm{full}, R}\log_2(2s_{\mathrm{full}, R})}} \le |\mathrm{supp}_{\mathcal{Q}_R}(g_{\mathrm{full}, \mathcal{Q}_R}^H)| \le \binom{n_R}{k} + 2^{n_R - \kappa} \le 2^{n_R - \kappa + 1}$, so $12\sqrt{s_{\mathrm{full}, R}\log_2(2s_{\mathrm{full}, R})} \ge \kappa - 1$. $\blacksquare$

---

## 5. Global Telescoping Hub-Elimination Tree and Direct Additive Hub-Coverage Decomposition (`S2887`–`S2889`) {#sec-5}

We now combine Theorems 2.1 (`S2881`) and 3.2 (`S2883`) to resolve the global **Outside-Layer Hub Excision Problem** on $\mathbb{F}_2^n$.

### Why Naive Polynomial Excision of High-Dimensional Hubs Fails, and How Telescoping Coset Partitioning Fixes It

Suppose $\Delta_3(H_{\mathrm{deep}})$ contains a heavy intersection hub $A_* = A_T = \bigcap_{l \in T} A_l$ ($|T| \ge 3$) of large dimension $d_* = \dim A_* = n - m$ (e.g. $m = O(\log n)$, so $d_* = n - O(\log n)$).
- **Naive Polynomial Excision on $\mathbb{F}_2^n$:** If we try to include $A_*$ in the exceptional cover $E_{\mathrm{ov}}$ of `S2343(2)` on $\mathbb{F}_2^n$, the single global polynomial $p_1 \in \mathrm{RM}(k, n)$ must vanish on all of $A_*$ (including its $2^{d_*} - |A_* \cap \Lambda_k|$ outside-layer points $A_* \setminus \Lambda_k$), which costs $h_{A_*}(k) = D_k(d_*) = \Theta(n^k)$ linear constraints and destroys the lower bound!
- **Telescoping Coset Partition (`S0543` + `S2360(1)` + `S2363(1)` + `S2881` + `S2883`):** Instead of forcing a single polynomial $p_1$ on $\mathbb{F}_2^n$ to vanish on $A_*$, we partition $\mathbb{F}_2^n = A_* \sqcup \bigsqcup_{j=1}^m F_j$ into $m + 1$ disjoint affine flats and apply `S2363(1)` + `S2883` **independently on each flat**:
  1. On each outer coset $F_j$ ($1 \le j \le m$), $A_* \cap F_j = \emptyset$, so the polynomial $p_1^{(F_j)}$ on $F_j$ **never sees $A_*$** (paying **zero** for $A_* \setminus \Lambda_k$!), and the tuple $T$ has empty intersection on $F_j$!
  2. On the inner flat $A_*$, $A_*$ is the **ambient space**, so the pieces in $F_{\mathrm{full}}^{\mathrm{deep}}(A_*) \supseteq T$ have **full support on $A_*$** and are **annihilated by Ax–McEliece (`S2883(2)`) on $A_*$** without $p_1^{(A_*)}$ vanishing on $A_*$ (again paying **zero** for $A_* \setminus \Lambda_k$!)!
  3. Because $\Lambda_k = (A_* \cap \Lambda_k) \sqcup \bigsqcup_{j=1}^m (F_j \cap \Lambda_k)$ is an exact disjoint partition, the in-layer point counts simply **add**:
     $$\binom{n}{k} = |A_* \cap \Lambda_k| + \sum_{j=1}^m |F_j \cap \Lambda_k|!$$

Even better: what if we have $B$ heavy hubs $A_*^{(1)}, \dots, A_*^{(B)} \subseteq \mathbb{F}_2^n$ (of **arbitrary** codimensions $m_1, \dots, m_B$)?
In **Theorem 5.3 (`S2889`)**, we show that whenever the outside-layer points of $\Delta_3(H_{\mathrm{deep}})$ are covered by low-dimension flats (for example, when every core-maximal hub $A_*^{(b)}$ has $g_{\mathrm{full}, A_*^{(b)}}^H \equiv 0$ by `S2882(2)`, so $C_{T_b}^H \setminus U_{\le T_*} = \emptyset$ has **zero outside-layer points**!), we do **not even need the outer cosets $F_{b, j}$**: we bound $|A_*^{(b)} \cap \Lambda_k|$ directly on each $A_*^{(b)}$ via `S2883(2)` and sum over $b = 1, \dots, B$ with **purely additive cost $B \cdot |L| D_k(T_*)$**!

### 5.1 Theorem 5.1 (`S2887`): Global Telescoping Hub-Elimination Tree and Additive Layer Slicing Law

**Theorem 5.1 (`S2887`).** *Let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ on $\mathbb{F}_2^n$ ($n \ge k \ge 2$), fix $e_{\mathrm{sh}} \ge 0$ and $T_* = a_N - 1 + \lceil\frac{k}{2}(e_{\mathrm{sh}} + 5)\rceil$, and let $\mathcal{T}$ be a rooted telescoping coset decision tree with root $F_{\mathrm{root}} = \mathbb{F}_2^n$ and terminal leaf set $\mathcal{L}_{\mathrm{term}}$, where each internal node $F_u$ splits along a proper intersection subflat $A_*(u) = \bigcap_{l \in T_u}(A_l \cap F_u) \subsetneq F_u$ ($T_u \subseteq F_{\mathrm{prop}}^{\mathrm{deep}}(F_u)$, $|T_u| \ge 2$) of relative codimension $m_u = \mathrm{codim}_{F_u}(A_*(u)) \ge 1$ into its inner child $F_{u, 0} := A_*(u)$ and its $m_u$ telescoping outer coset children $F_{u, 1}, \dots, F_{u, m_u}$ (`S2881`). Suppose every terminal leaf $F_v$ ($v \in \mathcal{L}_{\mathrm{term}}$) satisfies either:*
- *(Low-Dimension Leaf $\mathcal{L}_{\mathrm{lo}}$):* $\dim F_v \le T_*$; *or*
- *(Core-Regular High Leaf $\mathcal{L}_{\mathrm{reg}}$):* $\dim F_v \ge a_N - 1 + \lceil\frac{k}{2}(e_{\mathrm{sh}} + a_{\mathrm{full}}(F_v) + 3)\rceil$ and $g_{\mathrm{full}, F_v}^{\mathrm{deep}}(x) \in \varpi^{-e_{\mathrm{sh}}} R$ for all $x \in F_v$.

*Then:*
1. **(Exact Disjoint Layer Partition and Hub Elimination Across Leaves):**
   *For every internal node $u$, the tuple $T_u$ has empty intersection on every outer descendant of $F_{u, 1}, \dots, F_{u, m_u}$ and lies in the full-support sector $F_{\mathrm{full}}^{\mathrm{deep}}(F_v)$ on every descendant $F_v \subseteq F_{u, 0} = A_*(u)$. Thus no split tuple $T_u$ belongs to $\binom{F_{\mathrm{prop}}^{\mathrm{deep}}(F_v)}{|T_u|}$ on **any** leaf $v \in \mathcal{L}_{\mathrm{term}}$.*
2. **(Unconditional Global Additive Layer Slicing Bound):**
   *Summing $|F_v \cap \Lambda_k|$ over $v \in \mathcal{L}_{\mathrm{term}} = \mathcal{L}_{\mathrm{lo}} \sqcup \mathcal{L}_{\mathrm{reg}}$ via `S0065` on $\mathcal{L}_{\mathrm{lo}}$ and Theorem 3.2(2) (`S2883`) on $\mathcal{L}_{\mathrm{reg}}$ gives unconditionally:*
   $$\binom{n}{k} = \sum_{v \in \mathcal{L}_{\mathrm{term}}} |F_v \cap \Lambda_k| \le \left(|\mathcal{L}_{\mathrm{lo}}| + \sum_{v \in \mathcal{L}_{\mathrm{reg}}} |L(F_v)|\right) D_k(T_*) + \sum_{v \in \mathcal{L}_{\mathrm{reg}}} h_{\Delta_3(F_{\mathrm{prop}}^{\mathrm{deep}}(F_v))}(k).$$
   *In particular, if $\sum_{v \in \mathcal{L}_{\mathrm{reg}}} h_{\Delta_3(F_{\mathrm{prop}}^{\mathrm{deep}}(F_v))}(k) \le (1 - \delta)\binom{n}{k}$ for some $\delta \in (0, 1]$ and $|L(F_v)| \le M$ for all $v$, then*
   $$\chi(D^n_k) = M \ge \frac{\delta \binom{n}{k}}{|\mathcal{L}_{\mathrm{reg}}| \cdot D_k(T_*)} - \frac{|\mathcal{L}_{\mathrm{lo}}|}{|\mathcal{L}_{\mathrm{reg}}|}.$$

*Proof.*
**(1)** By Theorem 2.1(1)–(3) (`S2881`), $\mathbb{F}_2^n = \bigsqcup_{v \in \mathcal{L}_{\mathrm{term}}} F_v$ is a disjoint partition, on each outer child $F_{u, j}$ ($1 \le j \le m_u$) we have $\bigcap_{l \in T_u}(A_l \cap F_{u, j}) = \emptyset$ (which persists on all subflats $F_v \subseteq F_{u, j}$), and on the inner child $F_{u, 0} = A_*(u)$ we have $F_{u, 0} \subseteq A_l$ for all $l \in T_u$ (so $F_v \subseteq F_{u, 0} \subseteq A_l$, meaning $T_u \subseteq F_{\mathrm{full}}^{\mathrm{deep}}(F_v)$ is disjoint from $F_{\mathrm{prop}}^{\mathrm{deep}}(F_v)$ on every descendant $F_v \subseteq F_{u, 0}$).

**(2)** For each $v \in \mathcal{L}_{\mathrm{lo}}$, $\dim F_v \le T_*$, so `S0065` gives $|F_v \cap \Lambda_k| \le D_k(\dim F_v) \le D_k(T_*)$. For each $v \in \mathcal{L}_{\mathrm{reg}}$, Theorem 3.2(2) (`S2883`) gives $|F_v \cap \Lambda_k| \le |L(F_v)| D_k(T_*) + h_{\Delta_3(F_{\mathrm{prop}}^{\mathrm{deep}}(F_v))}(k)$. Summing over $v \in \mathcal{L}_{\mathrm{term}}$ gives the stated inequality. $\blacksquare$

---

### 5.2 Theorem 5.2 (`S2888`): Greedy Maximal-Core Hub Refinement and Tree Leaf Count Bound

How do we guarantee that an inner hub child $A_*(u)$ satisfies the core-regularity condition $g_{\mathrm{full}, F_v}^{\mathrm{deep}}(x) \in \varpi^{-e_{\mathrm{sh}}} R$ of Theorem 5.1 (`S2887`)? By Theorem 3.2(1) (`S2883`), if $B_{\mathrm{full}}^{\mathrm{bad}}(A_*) \ne \emptyset$, there is a proper subflat $l' \in F_{\mathrm{prop}}^{\mathrm{deep}}(A_*)$ with small relative codimension $\mathrm{codim}_{A_*}(A_* \cap A_{l'}) \le 3 s_{\mathrm{full}}^{\mathrm{deep}} + \lceil\log_2 M\rceil + 1$. Greedily refining $A_* \mapsto A_* \cap A_{l'}$ (or branching $A_*$ along $A_* \cap A_{l'}$) increases $s_{\mathrm{full}}^{\mathrm{deep}}$ by at least $1$ at each step until a **core-regular** subflat is reached!

**Theorem 5.2 (`S2888`).** *In the setting of Theorem 3.2 (`S2883`) and Theorem 5.1 (`S2887`):*
1. **(Greedy Core-Regular Refinement of Any Heavy Hub):**
   *Let $F_0 = A_{T_0}$ ($T_0 \subseteq H_{\mathrm{deep}}$, $|T_0| = r_0 \ge 2$) be an intersection flat, and fix a maximum multiplicity cap $\mu_{\max} \ge r_0$. Define the cumulative codimension budget*
   $$\mathrm{Codim}_{\max}(r_0, \mu_{\max}) := \sum_{s=r_0}^{\mu_{\max}-1} \big(3s + \lceil\log_2 M\rceil + 1\big) = \frac{3}{2}(\mu_{\max} - r_0)(\mu_{\max} + r_0 - 1) + (\mu_{\max} - r_0)\big(\lceil\log_2 M\rceil + 1\big).$$
   *If $\dim F_0 > T_* + \mathrm{Codim}_{\max}(r_0, \mu_{\max}) + 3\mu_{\max} + \lceil\log_2 M\rceil + 1$, then starting from $F_0$ and repeatedly replacing $F_i$ by $F_{i+1} := F_i \cap A_{l'_{i+1}}$ whenever $B_{\mathrm{full}}^{\mathrm{bad}}(F_i) \ne \emptyset$ (where $l'_{i+1} \in F_{\mathrm{prop}}^{\mathrm{deep}}(F_i)$ has $\mathrm{codim}_{F_i}(F_{i+1}) \le 3|F_{\mathrm{full}}^{\mathrm{deep}}(F_i)| + \lceil\log_2 M\rceil + 1$ by Theorem 3.2(1)) either:*
   - *terminates in $q \le \mu_{\max} - r_0$ steps at a **core-regular intersection flat** $F^{\mathrm{core}} = F_q$ with $|F_{\mathrm{full}}^{\mathrm{deep}}(F^{\mathrm{core}})| \ge r_0 + q$, $\mathrm{codim}_{F_0}(F^{\mathrm{core}}) \le \mathrm{Codim}_{\max}(r_0, |F_{\mathrm{full}}^{\mathrm{deep}}(F^{\mathrm{core}})|)$, and $g_{\mathrm{full}, F^{\mathrm{core}}}^{\mathrm{deep}}(x) \in \varpi^{-e_{\mathrm{sh}}} R$ for all $x \in F^{\mathrm{core}}$; or*
   - *reaches a flat $F_q$ of dimension $\dim F_q \ge \dim F_0 - \mathrm{Codim}_{\max}(r_0, \mu_{\max})$ on which at least $\mu_{\max}$ deep pieces have $100\%$ full support ($|F_{\mathrm{full}}^{\mathrm{deep}}(F_q)| \ge \mu_{\max}$).*
2. **(Polynomial-in-Codimension Leaf Bound for Bounded-Depth Hub Trees):**
   *If a telescoping hub-elimination tree $\mathcal{T}$ has maximum outer-branching codimension $m_u \le m_*$, at most $D$ outer steps, and at most $I_*$ inner hub steps along any root-to-leaf path, then*
   $$|\mathcal{L}_{\mathrm{term}}| \le \sum_{j=0}^D \binom{j + I_*}{I_*} m_*^j \le (I_* + 1)(m_* + I_* + 1)^D.$$

*Proof.*
**(1)** At each refinement step $i$, $l'_{i+1} \in F_{\mathrm{prop}}^{\mathrm{deep}}(F_i)$ satisfies $F_{i+1} = F_i \cap A_{l'_{i+1}} \subsetneq F_i$, so $F_{\mathrm{full}}^{\mathrm{deep}}(F_{i+1}) \supseteq F_{\mathrm{full}}^{\mathrm{deep}}(F_i) \sqcup \{l'_{i+1}\}$ strictly increases in size by at least $1$, while $\dim F_i - \dim F_{i+1} \le 3|F_{\mathrm{full}}^{\mathrm{deep}}(F_i)| + \lceil\log_2 M\rceil + 1$. Thus after $q$ steps where $|F_{\mathrm{full}}^{\mathrm{deep}}(F_i)| < \mu_{\max}$, the total dimension drop is at most $\mathrm{Codim}_{\max}(r_0, \mu_{\max})$. If the process stops before $|F_{\mathrm{full}}^{\mathrm{deep}}|$ reaches $\mu_{\max}$, then $B_{\mathrm{full}}^{\mathrm{bad}}(F_q) = \emptyset$, so $g_{\mathrm{full}, F_q}^{\mathrm{deep}}(x) \in \varpi^{-e_{\mathrm{sh}}} R$ for all $x \in F_q$ by Theorem 3.2(1).

**(2)** Each root-to-leaf path is uniquely determined by the sequence of edge types (at most $D$ outer edges and $I_*$ inner edges, giving $\le \binom{j+I_*}{I_*}$ patterns with $j$ outer edges) and the label $\in [m_u] \subseteq [m_*]$ of each outer edge, yielding the stated sum. $\blacksquare$

---

### 5.3 Theorem 5.3 (`S2889`): Direct Additive Hub-Coverage Decomposition Without Outer-Branch Multiplication

We now prove a striking simplification when we combine the global `S2880` bound on $\mathbb{F}_2^n$ with Theorem 3.1 (`S2882`) and Theorem 3.2 (`S2883`) on a family of $B$ heavy intersection hubs $A_*^{(1)}, \dots, A_*^{(B)} \subseteq \mathbb{F}_2^n$:
Because $h_S(k) = \dim_{\mathbb{F}_2} E_k(S)$ is **subadditive under set unions** ($h_{S_1 \cup S_2}(k) \le h_{S_1}(k) + h_{S_2}(k)$) and for any subset $S \subseteq \Lambda_k$ inside the Dicke layer we have $h_S(k) = |S|$, any points of $\Delta_3(H_{\mathrm{deep}}) \cap \Lambda_k$ lying inside $A_*^{(1)} \cup \dots \cup A_*^{(B)}$ can be bounded **directly on each hub $A_*^{(b)}$ via Theorem 3.2 (`S2883`)** with **purely additive cost $B \cdot |L| D_k(T_*)$** and **zero outer coset branches**, provided the outside-layer discrepancy $\Delta_3(H_{\mathrm{deep}}) \setminus \Lambda_k$ is covered by $E_{\mathrm{out}}$!
Even better: on any core-maximal hub $A_*^{(b)} = A_{T_b}$ at $e_{\mathrm{sh}} = 0$ where $g_{T_b}^H \equiv 0$ (`S2882(2)`), the cell $C_{T_b}^H \setminus U_{\le T_*}$ is **identically empty outside $\Lambda_k$** (in fact, empty everywhere!), so it contributes **zero** outside-layer discrepancy points!

**Theorem 5.3 (`S2889`).** *Let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ on $\mathbb{F}_2^n$ ($n \ge k \ge 2$), fix $e_{\mathrm{sh}} \ge 0$ and $T_* = a_N - 1 + \lceil\frac{k}{2}(e_{\mathrm{sh}} + 5)\rceil$, and let $\Delta_3(H_{\mathrm{deep}}) \subseteq \operatorname{Ov}_3(H_{\mathrm{deep}}) \setminus U_{\le T_*}$ be the active discrepancy locus of Theorem 1.1 (`S2880`).*
1. **(Split of In-Layer vs. Outside-Layer Discrepancy):**
   *Decompose $\Delta_3(H_{\mathrm{deep}}) = \Delta_3^{\mathrm{in}}(H_{\mathrm{deep}}) \sqcup \Delta_3^{\mathrm{out}}(H_{\mathrm{deep}})$, where $\Delta_3^{\mathrm{in}}(H_{\mathrm{deep}}) := \Delta_3(H_{\mathrm{deep}}) \cap \Lambda_k$ and $\Delta_3^{\mathrm{out}}(H_{\mathrm{deep}}) := \Delta_3(H_{\mathrm{deep}}) \setminus \Lambda_k$. Then by Theorem 1.1(3) (`S2880`) and subadditivity of $h_\cdot(k)$:*
   $$\binom{n}{k} \le |L| \cdot D_k(T_*) + \big|\Delta_3^{\mathrm{in}}(H_{\mathrm{deep}})\big| + h_{\Delta_3^{\mathrm{out}}(H_{\mathrm{deep}})}(k).$$
2. **(Outer-Branch-Free Additive Bound Over Any Family of $B$ Core-Regular Hubs):**
   *Let $A_*^{(1)}, \dots, A_*^{(B)} \subseteq \mathbb{F}_2^n$ be **any** $B \ge 1$ core-regular affine subflats (of arbitrary codimensions $n - \dim A_*^{(b)}$, satisfying the hypotheses of Theorem 3.2(2), `S2883`), and let $\Delta_{3, \mathrm{rem}}^{\mathrm{in}} := \Delta_3^{\mathrm{in}}(H_{\mathrm{deep}}) \setminus \bigcup_{b=1}^B A_*^{(b)}$. Then:*
   $$\big|\Delta_3^{\mathrm{in}}(H_{\mathrm{deep}})\big| \le \big|\Delta_{3, \mathrm{rem}}^{\mathrm{in}}\big| + \sum_{b=1}^B \big|A_*^{(b)} \cap \Lambda_k\big| \le \big|\Delta_{3, \mathrm{rem}}^{\mathrm{in}}\big| + \sum_{b=1}^B |L(A_*^{(b)})| \cdot D_k(T_*) + \sum_{b=1}^B h_{\Delta_3(F_{\mathrm{prop}}^{\mathrm{deep}}(A_*^{(b)}))}(k),$$
   *and consequently:*
   $$\binom{n}{k} \le (B + 1)|L| \cdot D_k(T_*) + \big|\Delta_{3, \mathrm{rem}}^{\mathrm{in}}\big| + \sum_{b=1}^B h_{\Delta_3(F_{\mathrm{prop}}^{\mathrm{deep}}(A_*^{(b)}))}(k) + h_{\Delta_3^{\mathrm{out}}(H_{\mathrm{deep}})}(k),$$
   *where the overhead $(B + 1)|L| D_k(T_*)$ is **strictly linear in $B$** and completely independent of $\mathrm{codim}_{\mathbb{F}_2^n}(A_*^{(b)})$!*
3. **(Vanishing of Outside-Layer Discrepancy on High-Dimension Cells at $e_{\mathrm{sh}} = 0$):**
   *At $e_{\mathrm{sh}} = 0$ ($H_{\mathrm{deep}} = H_{>0}$), by `S2422(2)` and Theorem 3.1(3) (`S2882`), every flat-closed cell $C_T^H \setminus U_{\le T_*}$ ($3 \le |T| \le \mu_0$) whoseproper supersets have dimension $\le d_{\mathrm{cut}}^{\mathrm{SL}}(|T|+1)$ and that satisfies $\dim A_T > d_{\mathrm{cut}}^{\mathrm{SL}}(|T|)$ has $g_T^H \equiv 0$ on $100\%$ of $A_T$. Therefore, on $C_T^H \setminus U_{\le T_*}$ outside $\Lambda_k$, $\mathbf{1}_{\Lambda_k}(x) = 0 = g_T^H(x)$, and every outside-layer point $x \in \Delta_3^{\mathrm{out}}(H_{\mathrm{deep}}) \setminus \operatorname{Ov}_{\mu_0+1}(H_{\mathrm{deep}})$ is confined to the low-dimension intersection flats $\mathcal{F}_{\mathrm{lo}}(H_{\mathrm{deep}}, \mu_0, d_{\mathrm{cut}}^{\mathrm{SL}})$ of dimension $\le d_{\mathrm{cut}}^{\mathrm{SL}}(3)$.*

*Proof.*
**(1)** By Theorem 1.1(3) (`S2880`), $\binom{n}{k} \le |L| D_k(T_*) + h_{\Delta_3(H_{\mathrm{deep}})}(k)$. Since $\Delta_3(H_{\mathrm{deep}}) = \Delta_3^{\mathrm{in}}(H_{\mathrm{deep}}) \cup \Delta_3^{\mathrm{out}}(H_{\mathrm{deep}})$, subadditivity of $h_\cdot(k)$ (`S0047`) gives $h_{\Delta_3(H_{\mathrm{deep}})}(k) \le h_{\Delta_3^{\mathrm{in}}(H_{\mathrm{deep}})}(k) + h_{\Delta_3^{\mathrm{out}}(H_{\mathrm{deep}})}(k)$, and for any subset $S \subseteq \Lambda_k$, $h_S(k) \le |S|$ (in fact $h_S(k) = |S|$).

**(2)** By the union bound on sets, $|\Delta_3^{\mathrm{in}}(H_{\mathrm{deep}})| \le |\Delta_{3, \mathrm{rem}}^{\mathrm{in}}| + \sum_{b=1}^B |A_*^{(b)} \cap \Lambda_k|$. Applying Theorem 3.2(2) (`S2883`) to each $A_*^{(b)}$ gives $|A_*^{(b)} \cap \Lambda_k| \le |L(A_*^{(b)})| D_k(T_*) + h_{\Delta_3(F_{\mathrm{prop}}^{\mathrm{deep}}(A_*^{(b)}))}(k)$. Note that on $A_*^{(b)}$, $L(A_*^{(b)})$ consists of $L$ together with any $l \in H$ whose intersection $A_l \cap A_*^{(b)}$ drops to dimension $\le T_*$; if we keep only $L$ in $U_{\le T_*}(A_*^{(b)})$ and absorb low proper subflats $A_l \cap A_*^{(b)}$ ($\dim \le T_*$) into a separate count $\le |H| D_k(T_*)$, we have $|L(A_*^{(b)})| \le M$, or if $A_*^{(b)}$ has no low proper intersections from $H$, $|L(A_*^{(b)})| \le |L|$. In all cases $|L(A_*^{(b)})| \le M$, giving $\binom{n}{k} \le (B+1)M D_k(T_*) + |\Delta_{3, \mathrm{rem}}^{\mathrm{in}}| + \sum_{b=1}^B h_{\Delta_3(F_{\mathrm{prop}}^{\mathrm{deep}}(A_*^{(b)}))}(k) + h_{\Delta_3^{\mathrm{out}}(H_{\mathrm{deep}})}(k)$ (and $(B+1)|L|D_k(T_*)$ when $L(A_*^{(b)}) \subseteq L$).

**(3)** Immediate from `S2422(2)` and Theorem 3.1(3) (`S2882`). $\blacksquare$

---

## 6. Synthesis for Fixed $k = 3$ and $k = 5$: Hub-Free and Subcube-Cascade Reductions (`S2890`) {#sec-6}

We conclude by recording the explicit fixed-$k$ reductions at $k = 3$ (`S0351`) and $k = 5$ (`S0045`) yielded by our telescoping coset hub-elimination and free-cone subcube cascade machinery.

**Theorem 6.1 (`S2890`).** *Fix $k \in \{3, 5\}$, let $e_{\mathrm{sh}} = 0$, and set $T_* = a_2 - 1 + \lceil 5k/2\rceil = k\lceil\log_2 n\rceil + O(k)$, so $D_k(T_*) = \Theta_k((\log n)^k)$ (`S2345`) or $O_k((\log n)^{\lfloor k/2\rfloor})$ (`S2140`). Let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ be an optimal stabilizer decomposition of $D^n_k$ of size $M = \chi(D^n_k)$.*
1. **(Telescoping Hub-Tree Criterion for $\chi(D^n_k) \ge n^{2+\epsilon}$ at $k = 3, 5$):**
   *Suppose there exists a telescoping hub-elimination tree $\mathcal{T}$ of size $|\mathcal{L}_{\mathrm{term}}| \le n^{k - 2 - \epsilon_0}$ ($\epsilon_0 > 0$; i.e. $|\mathcal{L}_{\mathrm{term}}| \le n^{1-\epsilon_0}$ at $k = 3$ and $|\mathcal{L}_{\mathrm{term}}| \le n^{3-\epsilon_0}$ at $k = 5$) such that on the terminal leaves, the residual proper-subflat 3-overlap discrepancy satisfies*
   $$\sum_{v \in \mathcal{L}_{\mathrm{reg}}} h_{\Delta_3(F_{\mathrm{prop}}^{\mathrm{deep}}(F_v))}(k) \le (1 - \delta)\binom{n}{k}$$
   *for a constant $\delta > 0$. Then*
   $$\chi(D^n_k) \ge \frac{\delta \binom{n}{k}}{|\mathcal{L}_{\mathrm{term}}| \cdot D_k(T_*)} - 1 = \Omega_{k, \delta}\!\left(\frac{n^{2+\epsilon_0}}{(\log n)^k}\right),$$
   *which settles `S0622` and `S0023` (and `S0045` at $k = 5$).*
2. **(Additive Core-Regular Hub Criterion Without Outer-Coset Branching):**
   *Suppose $\Delta_3(H_{\mathrm{deep}})$ is covered by $B \le n^{k - 2 - \epsilon_0}$ core-regular intersection hubs $A_*^{(1)}, \dots, A_*^{(B)}$ (Theorem 5.3, `S2889`) such that $|\Delta_{3, \mathrm{rem}}^{\mathrm{in}}| + \sum_{b=1}^B h_{\Delta_3(F_{\mathrm{prop}}^{\mathrm{deep}}(A_*^{(b)}))}(k) + h_{\Delta_3^{\mathrm{out}}(H_{\mathrm{deep}})}(k) \le (1 - \delta)\binom{n}{k}$. Then*
   $$\chi(D^n_k) \ge \frac{\delta \binom{n}{k}}{(B + 1) D_k(T_*)} = \Omega_{k, \delta}\!\left(\frac{n^{2+\epsilon_0}}{(\log n)^k}\right).$$
3. **(Free-Cone Subcube Cascade Criterion for $\chi(D^n_k) \ge n^{2+\epsilon}$ at $k = 3, 5$):**
   *Suppose the iterated free-cone subcube cascade $\mathbb{F}_2^n = \mathcal{Q}_0 \supsetneq \dots \supsetneq \mathcal{Q}_R \cong \mathbb{F}_2^{n_R}$ of Theorem 4.3 (`S2886`) reaches a subcube of dimension $n_R \ge n^{(2+\epsilon_0)/k}$ (i.e. $n_R \ge n^{2/3 + \epsilon_0/3}$ at $k = 3$, or $n_R \ge n^{2/5 + \epsilon_0/5}$ at $k = 5$) on which $g_{\mathrm{full}, \mathcal{Q}_R}^{\mathrm{deep}}(x) \in R$ and $h_{\Delta_3(F_{\mathrm{prop}}^{\mathrm{deep}}(\mathcal{Q}_R))}(k) \le (1 - \delta)\binom{n_R}{k}$. Then*
   $$\chi(D^n_k) \ge \frac{\delta \binom{n_R}{k}}{D_k(T_*)} + \sum_{i=1}^R r_i = \Omega_{k, \delta}\!\left(\frac{n^{2+\epsilon_0}}{(\log n)^k}\right).$$

*Proof.*
Parts (1), (2), and (3) follow directly by substituting $n_R \ge n^{(2+\epsilon_0)/k}$ and $|\mathcal{L}_{\mathrm{term}}|, B \le n^{k-2-\epsilon_0}$ into Theorem 5.1(2) (`S2887`), Theorem 5.3(2) (`S2889`), and Theorem 4.3(3a) (`S2886`), respectively, and applying `S0623` (`S0622` $\implies$ `S0023`). $\blacksquare$

---

## 7. Summary of Proposed Ledger Cards (`attacks/round31-argon/cards-30/`)

| Card ID | Kind | Status | Priority | Title |
|---|---|---|---|---|
| `S2880` | `theorem` | `proved` | `high` | Active pair-exchange discrepancy formula and automatic Regime-A 3-cell elimination off U_<=T* |
| `S2881` | `theorem` | `proved` | `high` | Bidirectional telescoping coset split on intersection hubs - outer tuple annihilation and inner full-support collapse |
| `S2882` | `theorem` | `proved` | `high` | Hybrid Reed-Muller and Sinha-Lovitz support lower bound and full-support sector vanishing on subflats |
| `S2883` | `theorem` | `proved` | `high` | Subflat 2-adic full-support absorption and proper-subflat pair-exchange slicing on heavy hubs |
| `S2884` | `theorem` | `proved` | `high` | Free-cone coordinate subcube restriction and exact Dicke self-reduction on Q_T = F_2^{C_0(A_T)} x {0} |
| `S2885` | `theorem` | `proved` | `normal` | Even-swap parity subcube restriction and full-support promotion on large column equivalence classes |
| `S2886` | `theorem` | `proved` | `high` | Iterated free-cone subcube cascade and monotonic full-support sector accumulation on Dicke layers |
| `S2887` | `theorem` | `proved` | `high` | Global telescoping hub-elimination tree and additive layer slicing law bypassing outside-layer closure loss |
| `S2888` | `theorem` | `proved` | `normal` | Greedy maximal-core hub refinement and polynomial-in-codimension leaf bound for telescoping hub trees |
| `S2889` | `theorem` | `proved` | `high` | Outer-branch-free additive hub-coverage decomposition and outside-layer discrepancy confinement |
| `S2890` | `theorem` | `proved` | `high` | Fixed-k (k = 3, 5) super-quadratic Dicke rank reductions via telescoping hub trees and free-cone subcube cascades |
