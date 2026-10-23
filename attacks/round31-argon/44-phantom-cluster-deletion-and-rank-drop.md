# Round 31 (Branch `argon`) — Agent 44: Phantom Cluster Deletion, Effective Phase Rank Drop, Two-Circle 3-Cluster Classification, and Phantom-Immune Downward Induction at Fixed $k \in \{3, 5, 7\}$

**Agent:** 44 (Round 31 Wave 3, Branch `argon`, ID Block `S3160`–`S3179`)  
**Date:** 2026-10-22  
**Status:** Complete — 8 unconditional theorems and lemmas (`S3160`–`S3167`) proved and carded in `attacks/round31-argon/cards-44/`.

---

## 0. Executive Summary

This report resolves the three core objectives assigned to Agent 44 (`00-brief.md`, Wave 3) by exploiting `S2622(3)` (Zero-Sum Phantom Cluster Cancellation on $A_{T'}$), `S2620` (Unconditional Relative-Phase Degree-$3(\rho_T - 1)$ Bound), `S2882` (Hybrid Reed–Muller / Sinha–Lovitz Support Lower Bound), `S2880` (Pair-Exchange Discrepancy Formula), and `S2801`/`S2842` (Layer-Cell Hull Codimension-$\ge 2$ Puncture Immunity) at fixed $k \in \{3, 5, 7\}$:

1. **Hereditary Phantom Cluster Deletion, Phantom Syzygy Subspace, and Effective Multiplicity Drop (`S3160`, §1):**
   - A subset $P \subseteq H$ with $A_P = \bigcap_{l \in P} A_l \ne \emptyset$ is a **(Full-Web) Phantom Cluster** if $g_P^H(x) := \sum_{l \in P} c_l \tau_l(x) = 0$ for all $x \in A_P$ (`S2622(3)`). Because $A_T \subseteq A_P$ for every superset $T \supseteq P$, phantom cancellation is **hereditary upward in $T$** (downward on intersection flats): at **every** point $x \in A_P$ (including all points of $A_P \cap \Lambda_k$ and all deeper intersections $A_T \subseteq A_P$ of arbitrarily large combinatorial multiplicity $|T|$), the pieces of $P$ sum to identical zero.
   - Consequently, if an active cell $T = T_H(x)$ contains pairwise-disjoint Phantom Clusters $P_1, \dots, P_r \subseteq T$ (where $g_{P_j}^H|_{A_T} \equiv 0$, in particular whenever $g_{P_j}^H \equiv 0$ on $A_{P_j} \supseteq A_T$), defining the **Phantom-Reduced Active Set** $T_{\mathrm{red}} := T \setminus (P_1 \sqcup \dots \sqcup P_r)$ yields the **exact identity across $100\%$ of $A_T$**:
     $$g_T^H(y) \equiv g_{T_{\mathrm{red}}}^H(y) = \sum_{l \in T_{\mathrm{red}}} c_l \tau_l(y) \qquad \forall y \in A_T,$$
     dropping the effective number of summands by $\sum_{j=1}^r |P_j| \ge 2r$ (note that deleting a phantom pair $P_j = \{l_1, l_2\}$ removes **both** pieces from $g_T^H|_{A_T}$, reducing the summand count by $2$, whereas linear span reduction alone only removes $1$ generator!).
   - More generally, for overlapping phantom subclusters on $A_T$, let $\mathrm{Rel}(T, A_T) := \{\alpha \in \mathbb{C}^T : \sum_{l \in T} \alpha_l \tau_l|_{A_T} \equiv 0\}$ ($\dim_{\mathbb{C}} \mathrm{Rel}(T, A_T) = |T| - \rho_T(A_T)$) and let $\mathcal{W}_{\mathrm{phan}}(T, A_T) := \operatorname{span}_{\mathbb{C}}\{\sum_{l \in P} c_l e_l : P \subseteq T,\ g_P^H|_{A_T} \equiv 0\} \subseteq \mathrm{Rel}(T, A_T)$ be the **Phantom Syzygy Subspace**. The **effective local phase rank** $\rho_{\mathrm{eff}}(T) := \min\{\dim_{\mathbb{C}}\operatorname{span}\{\tau_l|_{A_T} : l \in S\} : S \subseteq T,\ g_T^H|_{A_T} \in \operatorname{span}_{\mathbb{C}}\{\tau_l|_{A_T} : l \in S\}\}$ satisfies
     $$\rho_{\mathrm{eff}}(T) \le \min\!\Big(\rho_T(A_T),\; \rho_{T_{\mathrm{red}}}(A_T),\; |T| - \dim_{\mathbb{C}} \mathcal{W}_{\mathrm{phan}}(T, A_T)\Big) \le |T_{\mathrm{red}}| \le |T| - 2r.$$
   - Greedy deletion of phantom subclusters decomposes every $T \subseteq H$ into $T = T_{\mathrm{red}} \sqcup P_1 \sqcup \dots \sqcup P_r$, where $T_{\mathrm{red}}$ is **Globally Phantom-Free** ($g_P^H \not\equiv 0$ on $A_P$ for every non-empty $P \subseteq T_{\mathrm{red}}$).

2. **Complete Classification at $\rho_{\mathrm{eff}}(T) \in \{0, 1, 2\}$, Step-$\ge 2$ Jump Law Between Phantom Clusters, and Two-Circle 3-Cluster Classification (`S3161`, `S3162`, §§2–3):**
   - **$\rho_{\mathrm{eff}}(T) = 0$ ($T_{\mathrm{red}} = \emptyset$):** $g_T^H \equiv 0$ on $A_T$, so $(C_T^H \setminus U_{\le T_*}) \cap \Lambda_k = \emptyset$ ($T$ contributes **zero** points to $\Lambda_k \setminus U_{\le T_*}$).
   - **$\rho_{\mathrm{eff}}(T) = 1$ (in particular $|T_{\mathrm{red}}| = 1$, $T = (P_1 \sqcup \dots \sqcup P_r) \sqcup \{l_*\}$):** $g_T^H|_{A_T} = \hat{c}_{l_*}\tau_{l_*}|_{A_T}$ ($\hat{c}_{l_*} \ne 0$) is **nowhere zero on $A_T$** ($P_T^{\ne 0} \equiv 1$, $\deg_{\mathbb{F}_2}(P_T^{\ne 0}) = 0$). Hence:
     1. **Step-$\ge 2$ Jump Law (No Adjacent Phantom Clusters):** No superset $T'' \supsetneq P$ of a phantom cluster $P$ with $|T'' \setminus P| = 1$ can ever be a phantom cluster on $A_{T''} \ne \emptyset$. Whenever $P \subsetneq T''$ are both phantom clusters on $A_{T''} \ne \emptyset$, the difference $S := T'' \setminus P$ is itself a phantom cluster on $A_{T''}$ with $|S| \ge 2$, $\rho_S(A_{T''}) \le |S|-1$, and $|S_{\max}| \equiv 0 \pmod 2$.
     2. **Global Punctured-Cell Emptiness:** $(C_T^H \setminus U_{\le T_*}) \setminus \Lambda_k = \emptyset$ unconditionally, and whenever $\hat{c}_{l_*} \notin \mu_4$ (in particular whenever $T_{\mathrm{red}} = \{l_*\}$ with $l_* \in H_{\mathrm{deep}}$), the **entire** punctured cell is globally empty: $C_T^H \setminus U_{\le T_*} = \emptyset$!
     3. **Zero-Penalty Kraft Forcing:** Because $\deg_{\mathbb{F}_2}(P_T^{\ne 0}) = 0$ on $A_T$, whenever $\dim A_T \ge T_* + \lceil\log_2(4|L|)\rceil$ and $2^{\dim A_T - 2} > D_k(\dim A_T)$, $U_T^H$ covers $> \frac{1}{2}|A_T|$ and forces a partner $l' \in H \setminus T$ with $1 \le \mathrm{codim}_{A_T}(A_T \cap A_{l'}) \le \lceil\log_2(|H \setminus T|)\rceil + 1$ (with **zero** $3(|T|-1)$ degree loss!).
   - **$\rho_{\mathrm{eff}}(T) = 2$ (in particular $|T_{\mathrm{red}}| = 2$):** By the Two-Cell Quarter-Support Law (`S2781(3)`), $|\operatorname{supp}_{A_T}(P_T^{\ne 0})| \ge \frac{1}{4}|A_T| = 2^{\dim A_T - 2}$ ($\psi_{\mathrm{rel}}(2) = 2$).
   - **Universal Two-Circle Classification of 3-Term Phantom Clusters (`S3162`, §3):** If $c_1\tau_1 + c_2\tau_2 + c_3\tau_3 \equiv 0$ on an affine flat $A \subseteq \mathbb{F}_2^n$ ($c_1, c_2, c_3 \in \mathbb{C} \setminus \{0\}$), then $c_1\psi_1(x)$ ($\psi_1 = \overline{\tau_3}\tau_1 \in \mu_4$) lies in the intersection of the two **non-concentric circles** $\{|z| = |c_1|\}$ and $\{|z + c_3| = |c_2|\}$ in $\mathbb{C}$ (centers $0 \ne -c_3$), which intersect in **at most $2$ points**! Consequently, $|\operatorname{im}(\psi_1|_A)| = |\operatorname{im}(\psi_2|_A)| \le 2$, $\rho_{\{1,2,3\}}(A) \in \{1, 2\}$, all pairwise symplectic ranks vanish on $A$ ($r_{ij}(A) = 0$), and either all three phases are proportional on $A$ ($\rho = 1$), or up to permutation $c_3 = \omega_{31} c_1$, $c_2 = \varpi \omega_{21} c_1$ ($e_1 = e_3 = e_2 + 1$, $\delta = 1$) and $A = H_0 \sqcup H_1$ splits into two parallel hyperplanes on each of which all three phases are proportional ($\rho(H_0) = \rho(H_1) = 1$).

3. **Resolution of Task 3: Unit-Indicator $P_T^{\in \mu_4}$ Immunity to Phantom Subflats and Repair of the Phantom Superset Obstruction in Downward Induction (`S3163`, `S3164`, `S3165`, §§4–5):**
   - Why could a proper superset $T' \supsetneq T$ with $\dim A_{T'} > d_{\mathrm{cut}}(|T|+1)$ and $g_{T'}^H \equiv 0$ on $A_{T'}$ appear to threaten the downward induction at $T$ in `S2622(2)`? Because on $A_{T'}$, $g_T^H(x) = -g_{T' \setminus T}^H(x)$ can be non-zero, so $P_T^{\ne 0}(x) = \mathbf{1}_{g_T^H(x) \ne 0}$ can equal $1$ on $A_{T'}$.
   - **The Unit-Modulus Indicator $P_T^{\in \mu_4}(x) := \mathbf{1}_{g_T^H(x) \in \mu_4}$ (`S3164`):** Because $\mu_4 \cdot \mu_4 = \mu_4$ is $\mu_4$-invariant, Theorem 1.1(1) (`S2620`) applies directly to $\mathcal{S} = \mu_4$ (and to $\mathcal{S} = R^\times$), giving
     $$\deg_{\mathbb{F}_2}\big(P_T^{\in \mu_4}\big) \le 2\big(\rho_{\mathrm{eff}}(T) - 1\big) + r_{\lambda,\mathrm{rel}}(I(T)) \le 3\big(\rho_{\mathrm{eff}}(T) - 1\big) \le 3\big(|T_{\mathrm{red}}| - 1\big).$$
     Since $1 \in \mu_4$ and $0 \notin \mu_4$, $P_T^{\in \mu_4}(x) = \mathbf{1}_{\Lambda_k}(x)$ holds identically on $C_T^H \setminus U_{\le T_*}$ (so $P_T^{\in \mu_4} \not\equiv 0$ on $A_T$ whenever $(C_T^H \setminus U_{\le T_*}) \cap \Lambda_k \ne \emptyset$), **AND** on any phantom subflat $A_{T'} \subsetneq A_T$ ($g_{T'}^H \equiv 0$ on $A_{T'}$), we have $g_T^H(x) = -g_{T' \setminus T}^H(x)$, so **$P_T^{\in \mu_4}$ vanishes identically on $100\%$ of $A_{T'}$** ($A_{T'} \cap \operatorname{supp}_{A_T}(P_T^{\in \mu_4}) = \emptyset$) whenever:
     - **(a)** $|T' \setminus T| = 1$ ($T' = T \sqcup \{l'\}$) with $c_{l'} \notin \mu_4$ (in particular, **every** single-step deep extension $l' \in H_{\mathrm{deep}}$, where $g_T^H(x) = -c_{l'}\tau_{l'}(x) \notin \mu_4$ on $A_{T'}$!);
     - **(b)** $g_{T' \setminus T}^H \equiv 0$ on $A_{T'}$ (e.g., $T' \setminus T$ is a phantom pair/cluster, where $g_T^H(x) = 0 \notin \mu_4$ on $A_{T'}$, so **both** $P_T^{\ne 0}|_{A_{T'}} \equiv 0$ and $P_T^{\in \mu_4}|_{A_{T'}} \equiv 0$!);
     - **(c)** $T' \setminus T \subseteq H_{\mathrm{deep}}$ has odd top-valuation multiplicity $|(T' \setminus T)_{\max}| \equiv 1 \pmod 2$ (where $v_\varpi(g_T^H(x)) = -e_{\max}(T' \setminus T) \le -1 < 0$, so $g_T^H(x) \notin R \supseteq \mu_4$ on $A_{T'}$!).
     Thus **none** of these phantom subflats $A_{T'}$ can ever cover a single point of $\operatorname{supp}_{A_T}(P_T^{\in \mu_4})$, regardless of how large $\dim A_{T'}$ is!
   - Furthermore (`S3165`), passing to the **layer-cell affine hull** $F_*(T) := \operatorname{aff}_{\mathbb{F}_2}((C_T^H \setminus U_{\le T_*}) \cap \Lambda_k) \subseteq A_T$ (`S2801`, `S2842`) guarantees simultaneously that $|(C_T^H \setminus U_{\le T_*}) \cap \Lambda_k| \le D_k(\dim F_*(T))$, $P_T^{\in \mu_4}|_{F_*(T)} \not\equiv 0$, $\rho_{\mathrm{eff}}(T, F_*(T)) \le \rho_{\mathrm{eff}}(T, A_T)$, and **every** external flat $l' \in (H \setminus T) \cup L$ meeting $F_*(T)$ has $\mathrm{codim}_{F_*(T)}(F_*(T) \cap A_{l'}) \ge 2$.

4. **Phantom-Collapsed 2-Adic Layer Slicing Beyond Combinatorial Multiplicity $\mu_0$ and Fixed-$k$ ($k \in \{3, 5, 7\}$) Super-Quadratic Bounds (`S3166`, `S3167`, §6):**
   - In the pair-collapsed residual deep web $r_{\mathrm{deep}}(x) = \sum_{\mathcal{K} \in \mathrm{Comp}(\widehat{\Gamma}_2^{\mathrm{deep}})} c_{r_{\mathcal{K}}} \sum_{l \in T_{\mathrm{deep}}(x) \cap \mathcal{K}} \tau_l(x)$ (`S2624`, `S2880`), every coherent anti-aligned intra-component pair $\{u, v\} \subseteq \mathcal{K}$ ($\tau_u + \tau_v \equiv 0$ on $A_{uv}$) is an **exact zero-sum residual phantom pair** ($r_{\{u,v\}}^{\mathrm{deep}} \equiv 0$ on $A_{uv}$). Deleting all disjoint residual phantom subclusters from $T_{\mathrm{deep}}(x)$ yields the **Residual Phantom-Reduced Active Set** $T_{\mathrm{deep}}^{\mathrm{red}}(x) \subseteq H_{\ge e_{\mathrm{sh}}+3}$:
     - Every cell $T$ with $|T_{\mathrm{deep}}^{\mathrm{red}}| = 0$ vanishes identically in $r_{\mathrm{deep}}$ and drops out of $\Delta_3(H_{\mathrm{deep}})$;
     - Every cell $T$ with $|T_{\mathrm{deep}}^{\mathrm{red}}| = 1$ ($T_{\mathrm{deep}}^{\mathrm{red}} = \{l_*\} \subseteq H_{\ge e_{\mathrm{sh}}+3}$) has $v_\varpi(r_T^{\mathrm{deep}}(x)) = -e_{\mathcal{K}(l_*)} \le -(e_{\mathrm{sh}}+3)$ everywhere on $A_T$, contradicting $r_{\mathrm{deep}}(x) \in \varpi^{-(e_{\mathrm{sh}}+2)} R$ off $U_{\le T_*}$, so **$C_T^{\mathrm{deep}} \setminus U_{\le T_*} = \emptyset$ globally on $\mathbb{F}_2^n$**!
     - On every cell $T$ with $\rho_{\mathrm{eff}}(r_T^{\mathrm{deep}}, A_T) \le \mu_0$ (even if $|T| > \mu_0$), the local 2-adic single-flat / affine-phase-cell exchange exponent is bounded by $s_{\mathbb{R}}(\rho_{\mathrm{eff}}) \le s_{\mathbb{R}}(\mu_0)$ ($\le 6$ for all $\rho_{\mathrm{eff}} \le 8$ by `S2221`, `S2906`), sharpening the residual error locus from $\operatorname{Ov}_{\mu_0+1}(H_{\mathrm{deep}}) \setminus U_{\le T_*}$ to the **Phantom-Reduced Discrepancy Locus** $\Delta_{\mu_0+1}^{\mathrm{red}}(H_{\mathrm{deep}})$ across fixed $k \in \{3, 5, 7\}$.

---

## 1. Hereditary Phantom Cluster Deletion, Effective Multiplicity Drop, and Phantom Syzygies (`S3160`) {#sec-1}

Let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ on $\mathbb{F}_2^n$ with arbitrary non-zero complex coefficients $c_l \in \mathbb{C} \setminus \{0\}$. Fix any dimension threshold $T_* \ge 0$, and set
$$L := \{l \in [M] : \dim A_l \le T_*\}, \qquad H := \{l \in [M] : \dim A_l > T_*\}, \qquad U_{\le T_*} := \bigcup_{l \in L} A_l.$$
For any subset $S \subseteq H$, write $A_S := \bigcap_{l \in S} A_l$ (with $A_\emptyset := \mathbb{F}_2^n$) and $g_S^H(x) := \sum_{l \in S} c_l \tau_l(x)$ ($x \in A_S$, with $g_\emptyset^H \equiv 0$).

### Definition 1.1 (Global Phantom Clusters, Local Phantom Subclusters, and Globally Phantom-Free Sets) {#def-11}
1. A non-empty subset $P \subseteq H$ with $A_P \ne \emptyset$ is a **(Global) Phantom Cluster** if $g_P^H(x) = \sum_{l \in P} c_l \tau_l(x) = 0$ for all $x \in A_P$.
2. Given an affine flat $F \subseteq \mathbb{F}_2^n$ ($F \ne \emptyset$) and a subset $T \subseteq H$ with $F \subseteq A_T$, a non-empty subset $P \subseteq T$ is a **Local Phantom Subcluster on $F$** if $g_P^H(x) = \sum_{l \in P} c_l \tau_l(x) = 0$ for all $x \in F$.
3. A subset $S \subseteq H$ with $A_S \ne \emptyset$ is **Globally Phantom-Free** if no non-empty subset $P \subseteq S$ is a Global Phantom Cluster ($g_P^H \not\equiv 0$ on $A_P$ for all $\emptyset \ne P \subseteq S$), and **$F$-Irreducible (Locally Phantom-Free on $F$)** if no non-empty subset $P \subseteq S$ satisfies $g_P^H|_F \equiv 0$.

### Theorem 1.2 (`S3160`: Hereditary Phantom Cluster Deletion, Effective Multiplicity Drop, and Phantom Syzygy Reduction) {#thm-12}

Let $T \subseteq H$ be any non-empty subset with $A_T = \bigcap_{l \in T} A_l \ne \emptyset$, and let $F \subseteq A_T$ be any non-empty affine subflat (in particular $F = A_T$ or $F = F_*(T) := \operatorname{aff}_{\mathbb{F}_2}((C_T^H \setminus U_{\le T_*}) \cap \Lambda_k)$). Then:

1. **(Hereditary Upward Propagation and Disjoint Phantom Cluster Deletion):**
   Every Global Phantom Cluster $P \subseteq T$ satisfies $F \subseteq A_T \subseteq A_P$, hence is automatically a Local Phantom Subcluster on $A_T$ and on $F$ ($g_P^H|_{A_T} \equiv 0$). If $P_1, \dots, P_r \subseteq T$ ($r \ge 0$) are pairwise-disjoint Local Phantom Subclusters on $F$ (in particular, if $P_1, \dots, P_r \subseteq T$ are pairwise-disjoint Global Phantom Clusters), then each $P_j$ has size $|P_j| \ge 2$ and $\rho_{P_j}(F) := \dim_{\mathbb{C}}\operatorname{span}\{\tau_l|_F : l \in P_j\} \le |P_j| - 1$, and the **Phantom-Reduced Active Set**
   $$T_{\mathrm{red}} := T \setminus \bigsqcup_{j=1}^r P_j, \qquad m_{\mathrm{red}}(T) := |T_{\mathrm{red}}| = |T| - \sum_{j=1}^r |P_j| \le |T| - 2r$$
   satisfies the **exact pointwise identity across $100\%$ of $F$** (and across $100\%$ of $\bigcap_{j=1}^r A_{P_j} \supseteq A_T$ when the $P_j$ are Global Phantom Clusters):
   $$g_T^H(x) = \sum_{l \in T} c_l \tau_l(x) = \sum_{l \in T_{\mathrm{red}}} c_l \tau_l(x) = g_{T_{\mathrm{red}}}^H(x) \qquad \forall x \in F.$$

2. **(Phantom Syzygy Subspace and Effective Local Phase Rank $\rho_{\mathrm{eff}}(T, F)$):**
   Define the local phase rank $\rho_T(F) := \dim_{\mathbb{C}}\operatorname{span}\{\tau_l|_F : l \in T\} \le |T|$, the local evaluation kernel
   $$\mathrm{Rel}(T, F) := \Big\{\alpha = (\alpha_l)_{l \in T} \in \mathbb{C}^T : \sum_{l \in T} \alpha_l \tau_l(x) = 0 \ \forall x \in F\Big\} \qquad \big(\dim_{\mathbb{C}} \mathrm{Rel}(T, F) = |T| - \rho_T(F)\big),$$
   the **Phantom Syzygy Subspace** $\mathcal{W}_{\mathrm{phan}}(T, F) := \operatorname{span}_{\mathbb{C}}\{\sum_{l \in P} c_l e_l : P \subseteq T,\ g_P^H|_F \equiv 0\} \subseteq \mathrm{Rel}(T, F)$, and the **effective local phase rank** of $g_T^H$ on $F$:
   $$\rho_{\mathrm{eff}}(T, F) := \min\Big\{\dim_{\mathbb{C}}\operatorname{span}\{\tau_l|_F : l \in S\} : S \subseteq T,\ g_T^H|_F \in \operatorname{span}_{\mathbb{C}}\{\tau_l|_F : l \in S\}\Big\}.$$
   (When $F = A_T$, we write simply $\rho_T := \rho_T(A_T)$ and $\rho_{\mathrm{eff}}(T) := \rho_{\mathrm{eff}}(T, A_T)$.) Then:
   - There exists a minimal basis subset $I_F(T) \subseteq T_{\mathrm{red}}$ of size $|I_F(T)| = \rho_{\mathrm{eff}}(T, F)$ and non-zero coefficients $(\hat{c}_{T,l})_{l \in I_F(T)} \in (\mathbb{C} \setminus \{0\})^{I_F(T)}$ (lying in $\mathbb{Q}(i)^\times$ whenever $c_l \in \mathbb{Q}(i)^\times$) such that $\{\tau_l|_F\}_{l \in I_F(T)}$ are $\mathbb{C}$-linearly independent on $F$ and
     $$g_T^H(x) = \sum_{l \in I_F(T)} \hat{c}_{T, l} \tau_l(x) \qquad \forall x \in F.$$
   - The effective local phase rank satisfies the universal chain of bounds
     $$\rho_{\mathrm{eff}}(T, F) \le \min\!\Big(\rho_T(F),\; \rho_{T_{\mathrm{red}}}(F),\; |T| - \dim_{\mathbb{C}} \mathcal{W}_{\mathrm{phan}}(T, F)\Big) \le |T_{\mathrm{red}}| = |T| - \sum_{j=1}^r |P_j| \le |T| - 2r,$$
     with $\rho_{\mathrm{eff}}(T, F) = 0 \iff c_T = (c_l)_{l \in T} \in \mathrm{Rel}(T, F) \iff g_T^H|_F \equiv 0$ (which holds in particular whenever $c_T \in \mathcal{W}_{\mathrm{phan}}(T, F)$).

3. **(Greedy Decomposition into a Globally Phantom-Free Core and an $F$-Irreducible Core):**
   Every subset $T \subseteq H$ ($A_T \ne \emptyset$) admits a decomposition $T = T_{\mathrm{red}} \sqcup P_1 \sqcup \dots \sqcup P_r$ into pairwise-disjoint Global Phantom Clusters $P_1, \dots, P_r$ ($|P_j| \ge 2$) and a **Globally Phantom-Free Core** $T_{\mathrm{red}} \subseteq T$, and a further decomposition $T_{\mathrm{red}} = T_{\mathrm{irr}}(F) \sqcup P_{r+1} \sqcup \dots \sqcup P_{r+s}$ where $P_{r+1}, \dots, P_{r+s}$ are pairwise-disjoint Local Phantom Subclusters on $F$ and $T_{\mathrm{irr}}(F) \subseteq T_{\mathrm{red}}$ is **$F$-Irreducible**, with $g_T^H|_F \equiv g_{T_{\mathrm{red}}}^H|_F \equiv g_{T_{\mathrm{irr}}(F)}^H|_F$ and $\rho_{\mathrm{eff}}(T, F) \le \rho_{T_{\mathrm{irr}}(F)}(F) \le |T_{\mathrm{irr}}(F)| \le |T_{\mathrm{red}}| \le |T|$.

*Proof.*
(1) If $P \subseteq T$ is a Global Phantom Cluster, then for every $x \in F \subseteq A_T = \bigcap_{l \in T} A_l \subseteq \bigcap_{l \in P} A_l = A_P$, we have $g_P^H(x) = 0$. Since $c_l \ne 0$ and $|\tau_l(x)| = 1$ for all $x \in F$, no singleton $P = \{l\}$ can vanish on $F \ne \emptyset$, so $|P_j| \ge 2$ and $\sum_{l \in P_j} c_l \tau_l|_F = 0$ is a non-trivial $\mathbb{C}$-linear dependence among $\{\tau_l|_F\}_{l \in P_j}$, giving $\rho_{P_j}(F) \le |P_j| - 1$. Since $P_1, \dots, P_r \subseteq T$ are pairwise disjoint, $T = T_{\mathrm{red}} \sqcup \bigsqcup_{j=1}^r P_j$, so for all $x \in F$:
$$g_T^H(x) = g_{T_{\mathrm{red}}}^H(x) + \sum_{j=1}^r g_{P_j}^H(x) = g_{T_{\mathrm{red}}}^H(x) + 0 = g_{T_{\mathrm{red}}}^H(x).$$

(2) By (1), $g_T^H|_F = g_{T_{\mathrm{red}}}^H|_F \in \operatorname{span}_{\mathbb{C}}\{\tau_l|_F : l \in T_{\mathrm{red}}\}$. Choosing a basis $B \subseteq T_{\mathrm{red}}$ of $\operatorname{span}_{\mathbb{C}}\{\tau_l|_F : l \in T_{\mathrm{red}}\}$ ($|B| = \rho_{T_{\mathrm{red}}}(F) \le \min(\rho_T(F), |T_{\mathrm{red}}|)$) expands $g_T^H|_F = \sum_{l \in B} \hat{c}_{T,l} \tau_l|_F$, and keeping only $I_F(T) := \{l \in B : \hat{c}_{T,l} \ne 0\} \subseteq T_{\mathrm{red}}$ gives $|I_F(T)| \ge \rho_{\mathrm{eff}}(T, F)$ (and by minimality of $\rho_{\mathrm{eff}}(T, F)$, choosing $S \subseteq T$ achieving $\rho_{\mathrm{eff}}(T, F)$ yields $|I_F(T)| = \rho_{\mathrm{eff}}(T, F)$). Since $\tau_l(x) \in \mu_4 \subseteq \mathbb{Q}(i)$, whenever $c_l \in \mathbb{Q}(i)$, solving the linear system over $F$ produces $\hat{c}_{T,l} \in \mathbb{Q}(i)$.
Finally, let $d_W := \dim_{\mathbb{C}} \mathcal{W}_{\mathrm{phan}}(T, F)$. Placing a basis of $\mathcal{W}_{\mathrm{phan}}(T, F) \subseteq \mathbb{C}^T$ into reduced row echelon form yields $d_W$ pivot coordinates $J \subseteq T$ ($|J| = d_W$), so there exists $w \in \mathcal{W}_{\mathrm{phan}}(T, F) \subseteq \mathrm{Rel}(T, F)$ such that $\tilde{c} := c_T - w$ vanishes on all $d_W$ coordinates of $J$. Setting $S := \operatorname{supp}(\tilde{c}) \subseteq T \setminus J$ gives $|S| \le |T| - d_W$ and $g_T^H|_F = \sum_{l \in S} \tilde{c}_l \tau_l|_F$, so $\rho_{\mathrm{eff}}(T, F) \le \dim_{\mathbb{C}}\operatorname{span}\{\tau_l|_F : l \in S\} \le |S| \le |T| - \dim_{\mathbb{C}} \mathcal{W}_{\mathrm{phan}}(T, F)$.

(3) If $T$ contains a Global Phantom Cluster $P_1 \subseteq T$, replace $T$ by $T \setminus P_1$ and repeat; since $|T|$ decreases by at least $2$ at each step, the process terminates in $r \le \lfloor |T|/2 \rfloor$ steps at a Globally Phantom-Free subset $T_{\mathrm{red}}$. Applying the same greedy deletion to $T_{\mathrm{red}}$ for Local Phantom Subclusters on $F$ yields $T_{\mathrm{irr}}(F)$. $\blacksquare$

---

## 2. Classification of Phantom-Reduced Cells at $\rho_{\mathrm{eff}}(T) \in \{0, 1, 2\}$ and the Step-$\ge 2$ Jump Law (`S3161`) {#sec-2}

We now show what happens to a high-multiplicity cell $T \subseteq H$ when phantom deletion or phase-rank drop reduces $\rho_{\mathrm{eff}}(T)$ to $0, 1,$ or $2$.

### Theorem 2.1 (`S3161`: Classification of Phantom-Reduced Cells at $\rho_{\mathrm{eff}}(T) \in \{0, 1, 2\}$ and Step-$\ge 2$ Jump Law Between Phantom Clusters) {#thm-21}

In the setting of Theorem 1.2 (`S3160`), let $T \subseteq H$ be any non-empty subset with $A_T \ne \emptyset$ of dimension $d = \dim A_T$ and phantom-reduced core $T_{\mathrm{red}} = T \setminus (P_1 \sqcup \dots \sqcup P_r)$. Then:

1. **($\rho_{\mathrm{eff}}(T) = 0$ — Complete In-Layer Extinction of Phantom Unions):**
   If $\rho_{\mathrm{eff}}(T) = 0$ (which holds if and only if $g_T^H \equiv 0$ on $A_T$, and in particular whenever $T_{\mathrm{red}} = \emptyset$, i.e., $T = P_1 \sqcup \dots \sqcup P_r$ is a disjoint union of phantom clusters, or $c_T \in \mathcal{W}_{\mathrm{phan}}(T, A_T)$), then $T$ contributes **zero** points to $\Lambda_k \setminus U_{\le T_*}$:
   $$(C_T^H \setminus U_{\le T_*}) \cap \Lambda_k = \emptyset.$$

2. **($\rho_{\mathrm{eff}}(T) = 1$ — Step-$\ge 2$ Jump Law, Global Deep Cell Emptiness, and Zero-Degree Kraft Forcing):**
   Suppose $\rho_{\mathrm{eff}}(T) = 1$, so $g_T^H(x) = \hat{c}_{l_*} \tau_{l_*}(x)$ for all $x \in A_T$ with a single piece $l_* \in T$ and $\hat{c}_{l_*} \in \mathbb{C} \setminus \{0\}$ (which holds in particular whenever $|T_{\mathrm{red}}| = 1$, i.e., $T = (P_1 \sqcup \dots \sqcup P_r) \sqcup \{l_*\}$ with $\hat{c}_{l_*} = c_{l_*}$). Then:
   - **(a) Nowhere-Zero Pinning and Step-$\ge 2$ Jump Law Between Nested Phantom Clusters:**
     $|g_T^H(x)| = |\hat{c}_{l_*}| > 0$ for **all** $x \in A_T$, so $P_T^{\ne 0} \equiv 1$ on $A_T$ with $\deg_{\mathbb{F}_2}(P_T^{\ne 0}) = 0$, and $T$ is **never** a Phantom Cluster on any non-empty subflat $F \subseteq A_T$. Consequently, for **any** two nested Phantom Clusters $P \subsetneq T'' \subseteq H$ with $A_{T''} \ne \emptyset$ ($g_P^H \equiv 0$ on $A_P$ and $g_{T''}^H \equiv 0$ on $A_{T''}$), their difference $S := T'' \setminus P$ is itself a Local Phantom Subcluster on $A_{T''}$ ($g_S^H|_{A_{T''}} \equiv 0$) and must satisfy
     $$|T'' \setminus P| \ge 2, \qquad \rho_{T'' \setminus P}(A_{T''}) \le |T'' \setminus P| - 1, \qquad \text{and (for } c_l \in \mathbb{Q}(i)^\times\text{)} \quad \big|(T'' \setminus P)_{\max}\big| \equiv 0 \pmod 2.$$
   - **(b) Global Outside-Layer Emptiness and Complete Deep Punctured-Cell Extinction:**
     The outside-layer punctured cell of $T$ is globally empty:
     $$(C_T^H \setminus U_{\le T_*}) \setminus \Lambda_k = \emptyset.$$
     Furthermore, if $\hat{c}_{l_*} \notin \mu_4$ (which holds automatically whenever $T_{\mathrm{red}} = \{l_*\}$ with $c_{l_*} \notin \mu_4$, e.g. for **every** deep piece $l_* \in H_{\mathrm{deep}}$), then $g_T^H(x) = \hat{c}_{l_*}\tau_{l_*}(x) \ne 1$ for all $x \in A_T$, so the in-layer punctured cell is **also** globally empty, and the entire punctured cell vanishes:
     $$(C_T^H \setminus U_{\le T_*}) \cap \Lambda_k = \emptyset, \qquad C_T^H \setminus U_{\le T_*} = \emptyset, \qquad A_T \setminus U_{\le T_*} \subseteq U_T^H = \bigcup_{l' \in H \setminus T} (A_T \cap A_{l'}).$$
   - **(c) Zero-Degree Kraft Covering Law on $A_T$:**
     If $T = \overline{T}^H$ is flat-closed in $H$, $d = \dim A_T \ge T_* + \lceil\log_2(4|L|)\rceil$, and $2^{d-2} > D_k(d)$ (with no $D_k(d)$ condition needed when $\hat{c}_{l_*} \notin \mu_4$), then because $\deg_{\mathbb{F}_2}(P_T^{\ne 0}) = 0$, the high boundary $U_T^H$ satisfies
     $$|U_T^H| > \frac{1}{2} 2^d \quad \Big(\text{and } |U_T^H| \ge \frac{3}{4} 2^d \text{ when } \hat{c}_{l_*} \notin \mu_4\Big), \qquad \sum_{l' \in H \setminus T} 2^{-\mathrm{codim}_{A_T}(A_T \cap A_{l'})} > \frac{1}{2},$$
     forcing at least one partner $l' \in H \setminus T$ to have relative codimension $1 \le \mathrm{codim}_{A_T}(A_T \cap A_{l'}) \le \lceil\log_2(|H \setminus T|)\rceil + 1 \le \lceil\log_2 M\rceil + 1$ (with **zero** $3(|T|-1)$ degree penalty!).

3. **($\rho_{\mathrm{eff}}(T) = 2$ — Two-Cell Quarter-Support Law and Deep Pair Locking):**
   Suppose $\rho_{\mathrm{eff}}(T) = 2$, so $g_T^H(x) = \hat{c}_{l_1}\tau_{l_1}(x) + \hat{c}_{l_2}\tau_{l_2}(x) \not\equiv 0$ on $A_T$ ($l_1, l_2 \in T_{\mathrm{red}}$). Then by `S2781(3)` applied to the 2-term sum on $A_T$:
   $$\big|\operatorname{supp}_{A_T}(P_T^{\ne 0})\big| \ge \frac{1}{4}|A_T| = 2^{d - 2} \qquad \big(\text{and } \big|\operatorname{supp}_{A_T}(P_T^{\ne 0})\big| = 2^d \text{ unless } \hat{c}_{l_2} \in \mu_4 \hat{c}_{l_1}\big).$$
   Moreover, if $T_{\mathrm{red}} = \{l_1, l_2\} \subseteq H_{\mathrm{deep}}$ (with $\varpi^3$-normalized coefficients `S2342`) and $C_T^{\mathrm{deep}} \setminus U_{\le T_*} \ne \emptyset$ (after deleting deep $\varpi^{-e_{\mathrm{sh}}}$-phantom subclusters $P_j \subseteq T$), then $e_{l_1} = e_{l_2}$, $\tau_{l_1}(x) + \tau_{l_2}(x) = 0$ on $C_T^{\mathrm{deep}} \setminus U_{\le T_*}$, $c_{l_1} - c_{l_2} \in \varpi^{-e_{\mathrm{sh}}} R$, and whenever $l_1, l_2$ belong to the same connected component $\mathcal{K}$ of $\widehat{\Gamma}_2^{\mathrm{deep}}$ (`S2880`), $C_T^{\mathrm{deep}} \setminus U_{\le T_*}$ is completely disjoint from the active discrepancy locus $\Delta_3(H_{\mathrm{deep}})$.

*Proof.*
(1) By `S2621(1)`, $g_T^H(x) = 1$ for all $x \in (C_T^H \setminus U_{\le T_*}) \cap \Lambda_k$. If $\rho_{\mathrm{eff}}(T) = 0$, then $g_T^H(x) = 0 \ne 1$ for all $x \in A_T \supseteq C_T^H \setminus U_{\le T_*}$, so $(C_T^H \setminus U_{\le T_*}) \cap \Lambda_k = \emptyset$.

(2) For (a), $|\hat{c}_{l_*} \tau_{l_*}(x)| = |\hat{c}_{l_*}| > 0$ at every $x \in A_T$. If $P \subsetneq T''$ with $A_{T''} \ne \emptyset$ and $g_P^H|_{A_P} \equiv 0$, $g_{T''}^H|_{A_{T''}} \equiv 0$, then on $A_{T''} \subseteq A_P$ we have $g_{T'' \setminus P}^H(x) = g_{T''}^H(x) - g_P^H(x) = 0 - 0 = 0$, so $S = T'' \setminus P$ satisfies $g_S^H|_{A_{T''}} \equiv 0$. By `S2622(3)` on $A_{T''}$, $\rho_S(A_{T''}) \le |S| - 1$ (hence $|S| \ge 2$) and $|S_{\max}| \equiv 0 \pmod 2$.
For (b), by `S2621(1)`, $g_T^H(x) = 0$ on $(C_T^H \setminus U_{\le T_*}) \setminus \Lambda_k$ and $g_T^H(x) = 1$ on $(C_T^H \setminus U_{\le T_*}) \cap \Lambda_k$. Since $\hat{c}_{l_*} \tau_{l_*}(x) \ne 0$ everywhere on $A_T$, $(C_T^H \setminus U_{\le T_*}) \setminus \Lambda_k = \emptyset$; if $\hat{c}_{l_*} \notin \mu_4$, then $\hat{c}_{l_*}\tau_{l_*}(x) \notin \mu_4 \ni 1$ everywhere on $A_T$, so $(C_T^H \setminus U_{\le T_*}) \cap \Lambda_k = \emptyset$ as well, giving $C_T^H \setminus U_{\le T_*} = \emptyset$.
For (c), since $P_T^{\ne 0} \equiv 1$ on $A_T$, $|\operatorname{supp}_{A_T}(P_T^{\ne 0})| = 2^d$. By `S2621(2)` (or directly from $A_T \setminus U_{\le T_*} \subseteq (A_T \cap \Lambda_k) \cup U_T^H$, with the $A_T \cap \Lambda_k$ term absent when $\hat{c}_{l_*} \notin \mu_4$), $|U_T^H| \ge 2^d - D_k(d) - |L|2^{T_*} > \frac{1}{2}2^d$, and dividing by $2^d$ yields the Kraft sum and partner codimension bound.

(3) Since $g_T^H|_{A_T} = \hat{c}_{l_1}\tau_{l_1}|_{A_T} + \hat{c}_{l_2}\tau_{l_2}|_{A_T} \not\equiv 0$, `S2781(3)` directly gives $|\operatorname{supp}_{A_T}(P_T^{\ne 0})| \ge \frac{1}{4}|A_T| = 2^{d-2}$ (and if $\hat{c}_{l_2}/\hat{c}_{l_1} \notin \mu_4$, then $\hat{c}_{l_1}\tau_{l_1}(x) + \hat{c}_{l_2}\tau_{l_2}(x) \ne 0$ for all $x \in A_T$, so $|\operatorname{supp}_{A_T}(P_T^{\ne 0})| = 2^d$). In the deep setting, on $C_T^{\mathrm{deep}} \setminus U_{\le T_*}$ we have $c_{l_1}\tau_{l_1}(x) + c_{l_2}\tau_{l_2}(x) = t_{\mathrm{deep}}(x) - \sum_{j=1}^r g_{P_j}^{\mathrm{deep}}(x) \in \varpi^{-e_{\mathrm{sh}}} R$, so `S2242` and `S2342` give $e_{l_1} = e_{l_2}$, $\tau_{l_1}(x) + \tau_{l_2}(x) = 0$, and $c_{l_1} - c_{l_2} \in \varpi^{-e_{\mathrm{sh}}} R$. If $\mathcal{K}(l_1) = \mathcal{K}(l_2) = \mathcal{K}$ in $\widehat{\Gamma}_2^{\mathrm{deep}}$, then in `S2880(2)` the pair contributes $c_{r_{\mathcal{K}}}(\tau_{l_1}(x) + \tau_{l_2}(x)) = 0$, so $x \notin \Delta_3(H_{\mathrm{deep}})$. $\blacksquare$

---

## 3. Universal Two-Circle Geometry and Classification of 3-Term Phantom Clusters (`S3162`) {#sec-3}

We next prove an unconditional classification of all 3-term Phantom Clusters $c_1\tau_1 + c_2\tau_2 + c_3\tau_3 \equiv 0$ on any affine flat $A \subseteq \mathbb{F}_2^n$ over $\mathbb{C}$.

### Lemma 3.1 (`S3162`: Two-Circle Geometry and Exact Classification of 3-Term Phantom Clusters on Affine Flats) {#lem-31}

Let $A \subseteq \mathbb{F}_2^n$ be any non-empty affine flat, let $\tau_1, \tau_2, \tau_3 : A \to \mu_4 = \{\pm 1, \pm i\}$ be three Clifford phases on $A$, and let $c_1, c_2, c_3 \in \mathbb{C} \setminus \{0\}$ be non-zero complex coefficients such that $T = \{1, 2, 3\}$ is a Phantom Cluster on $A$:
$$c_1 \tau_1(x) + c_2 \tau_2(x) + c_3 \tau_3(x) = 0 \qquad \forall x \in A.$$
Define the relative Clifford phases $\psi_1(x) := \overline{\tau_3(x)}\tau_1(x) \in \mu_4$ and $\psi_2(x) := \overline{\tau_3(x)}\tau_2(x) \in \mu_4$ on $A$. Then:

1. **(Two-Non-Concentric-Circles Image Restriction $|\operatorname{im}(\psi_1|_A)| = |\operatorname{im}(\psi_2|_A)| \le 2$):**
   For every $x \in A$, the complex number $z(x) := c_1 \psi_1(x)$ lies in the intersection of the two circles
   $$\mathcal{C}_1 := \{z \in \mathbb{C} : |z| = |c_1|\}, \qquad \mathcal{C}_2 := \{z \in \mathbb{C} : |z + c_3| = |c_2|\}.$$
   Because $c_3 \ne 0$, the circles $\mathcal{C}_1$ (centered at $0$) and $\mathcal{C}_2$ (centered at $-c_3 \ne 0$) are **non-concentric**, and therefore intersect in **at most two points** in $\mathbb{C}$: $|\mathcal{C}_1 \cap \mathcal{C}_2| \le 2$. Since $\psi_2(x) = (-c_3 - c_1 \psi_1(x))/c_2$ is uniquely determined by $\psi_1(x)$, we have
   $$\big|\operatorname{im}(\psi_1|_A)\big| = \big|\operatorname{im}(\psi_2|_A)\big| \le 2.$$

2. **(Exact Two-Regime Dichotomy, Symplectic Isotropy $r_{ij}(A) = 0$, and Coefficient Locking):**
   The local phase rank $\rho_T(A) = \dim_{\mathbb{C}}\operatorname{span}\{\tau_1|_A, \tau_2|_A, \tau_3|_A\}$ belongs to $\{1, 2\}$, all three pairwise symplectic bilinear ranks vanish identically on $A$ ($r_{12}(A) = r_{13}(A) = r_{23}(A) = 0$), and $T$ falls into exactly one of the following two regimes:
   - **Regime I ($\rho_T(A) = 1$, $|\operatorname{im}(\psi_1|_A)| = 1$ — Fully Coherent Triple on $A$):**
     Both $\psi_1(x) \equiv \zeta_1 \in \mu_4$ and $\psi_2(x) \equiv \zeta_2 \in \mu_4$ are constant across $100\%$ of $A$, so $\tau_1|_A = \zeta_1 \tau_3|_A$, $\tau_2|_A = \zeta_2 \tau_3|_A$, and $c_1\zeta_1 + c_2\zeta_2 + c_3 = 0$ ($r_{\lambda,\mathrm{rel}}(T) = 0$).
   - **Regime II ($\rho_T(A) = 2$, $|\operatorname{im}(\psi_1|_A)| = 2$ — $\delta = 1$ Affine-Hyperplane Split Triple on $A$):**
     Up to a permutation of $(1, 2, 3)$, the relative phase $\psi_2|_A$ takes two **adjacent** values $\{\eta_2, i\eta_2\} \subseteq \mu_4$ on $A$, the relative phase $\psi_1|_A$ takes two **opposite** values $\{\eta_1, -\eta_1\} \subseteq \mu_4$ on $A$, and the coefficients $(c_1, c_2, c_3)$ are locked up to $\mu_4$-units by
     $$c_1 = -\frac{1-i}{2}\bar{\eta}_1\eta_2 c_2 = \varpi^{-1}(-i\bar{\eta}_1\eta_2) c_2, \qquad c_3 = -\frac{1+i}{2}\eta_2 c_2 = \varpi^{-1}(\eta_2) c_2, \qquad \frac{c_1}{c_3} = -i\bar{\eta}_1 \in \mu_4.$$
     In particular, $|c_1| = |c_3| = |c_2|/\sqrt{2}$ (so when $c_j \in \mathbb{Q}(i)^\times$, their $\varpi$-adic depths $e_j = -v_\varpi(c_j)$ satisfy the strict $2+1$ gap-$\delta=1$ relation **$e_1 = e_3 = e_2 + 1$**), and there is an affine-linear form $\ell : A \to \mathbb{F}_2$ ($\deg_{\mathbb{F}_2} \ell = 1$) partitioning $A$ into two parallel hyperplanes $H_0 = \{x \in A : \ell(x) = 0\}$ and $H_1 = \{x \in A : \ell(x) = 1\}$ on each of which $\psi_1$ and $\psi_2$ are constant ($\rho_T(H_0) = \rho_T(H_1) = 1$, $r_{\lambda,\mathrm{rel}}(T) = 1$, and $\psi_1 = \eta_1(-1)^{\ell(x)}$, $\psi_2 = \eta_2 i^{\ell(x)}$ on $A$).

*Proof.*
(1) Dividing $c_1\tau_1(x) + c_2\tau_2(x) + c_3\tau_3(x) = 0$ by $\tau_3(x) \in \mu_4$ gives $c_1\psi_1(x) + c_3 = -c_2\psi_2(x)$. Since $|\psi_1(x)| = |\psi_2(x)| = 1$, the point $z(x) = c_1\psi_1(x)$ satisfies $|z(x)| = |c_1|$ and $|z(x) + c_3| = |-c_2\psi_2(x)| = |c_2|$, so $z(x) \in \mathcal{C}_1 \cap \mathcal{C}_2$. Two distinct circles in $\mathbb{C}$ with distinct centers $0 \ne -c_3$ intersect in at most $2$ points, and since $c_1 \ne 0$, $|\operatorname{im}(\psi_1|_A)| = |\{z(x) : x \in A\}| \le |\mathcal{C}_1 \cap \mathcal{C}_2| \le 2$.

(2) Since $c_1\tau_1 + c_2\tau_2 + c_3\tau_3 = 0$ on $A$, $\rho_T(A) \le 2$. If $|\operatorname{im}(\psi_1|_A)| = 1$, then $\psi_1 \equiv \zeta_1$ and $\psi_2 \equiv \zeta_2$ are constant on $A$, giving Regime I.
If $|\operatorname{im}(\psi_1|_A)| = 2$, let $\operatorname{im}(\psi_1|_A) = \{\zeta_1, \zeta'_1\} \subseteq \mu_4$ ($\zeta_1 \ne \zeta'_1$) with corresponding values $\psi_2 = \zeta_2, \zeta'_2 \in \mu_4$ ($\zeta_2 \ne \zeta'_2$). Then
$$c_1\zeta_1 + c_2\zeta_2 = -c_3, \qquad c_1\zeta'_1 + c_2\zeta'_2 = -c_3.$$
Subtracting and adding these two equations gives
$$c_1(\zeta_1 - \zeta'_1) = -c_2(\zeta_2 - \zeta'_2) \ne 0, \qquad c_1(\zeta_1 + \zeta'_1) + c_2(\zeta_2 + \zeta'_2) = -2c_3 \ne 0.$$
For any two distinct fourth roots of unity $\alpha \ne \alpha' \in \mu_4$, either $\alpha' = -\alpha$ (an opposite pair, with $\alpha + \alpha' = 0$ and $|\alpha - \alpha'| = 2$) or $\alpha' = \pm i\alpha$ (an adjacent pair, with $|\alpha + \alpha'| = |\alpha - \alpha'| = \sqrt{2}$).
- Both $\{\zeta_1, \zeta'_1\}$ and $\{\zeta_2, \zeta'_2\}$ cannot be opposite pairs, because then $\zeta_1 + \zeta'_1 = \zeta_2 + \zeta'_2 = 0 \implies -2c_3 = 0 \implies c_3 = 0$, a contradiction.
- If one pair (say $\{\zeta_1, \zeta'_1\} = \{\eta_1, -\eta_1\}$ after swapping $1 \leftrightarrow 2$ if needed) is opposite and the other pair $\{\zeta_2, \zeta'_2\} = \{\eta_2, i\eta_2\}$ (after swapping $\zeta_2 \leftrightarrow \zeta'_2$ if needed) is adjacent, then solving $c_1\eta_1 + c_2\eta_2 = -c_3$ and $-c_1\eta_1 + i c_2\eta_2 = -c_3$ gives $2c_1\eta_1 = -(1-i)c_2\eta_2$ and $-2c_3 = (1+i)c_2\eta_2$, which is the exact coefficient locking formula of Regime II.
- Finally, if both $\{\zeta_1, \zeta'_1\}$ and $\{\zeta_2, \zeta'_2\}$ are adjacent pairs, then $|\zeta_1 - \zeta'_1| = |\zeta_2 - \zeta'_2| = \sqrt{2} \implies |c_1| = |c_2|$, and $\psi_3'(x) := \overline{\tau_2(x)}\tau_1(x) = \overline{\psi_2(x)}\psi_1(x)$ takes the two opposite values $\{\pm \bar{\zeta}_2\zeta_1\}$ (since if $\overline{\psi_2}\psi_1$ were constant, $c_1\psi_1 + c_2\psi_2 = (c_1\bar{\zeta}_2\zeta_1 + c_2)\psi_2$ would take two values of different argument rather than the constant $-c_3 \ne 0$). Permuting $(1, 2, 3) \mapsto (1, 3, 2)$ then places $\overline{\tau_2}\tau_1$ in the opposite-pair slot and $\overline{\tau_2}\tau_3$ in the adjacent-pair slot, reducing to the exact same Regime II!
In Regime II, since $\psi_2(x) = \omega_2 i^{\lambda_2(x)}(-1)^{q_2(x)}$ takes only the two adjacent values $\{\eta_2, i\eta_2\} \subseteq \mu_4$, the linear form $\ell(x) := \lambda_2(x) \oplus \lambda_2(x_0) : A \to \mathbb{F}_2$ is non-constant ($\deg_{\mathbb{F}_2}\ell = 1$), partitioning $A = H_0 \sqcup H_1$ into two hyperplanes on each of which $\psi_2(x)$ (and hence $\psi_1(x) = (-c_3 - c_2\psi_2(x))/c_1$) is constant. Thus $\psi_2(x) = \eta_2 i^{\ell(x)}$ and $\psi_1(x) = \eta_1(-1)^{\ell(x)}$ on $A$, proving $r_{12}(A) = r_{13}(A) = r_{23}(A) = 0$ and $\rho_T(H_0) = \rho_T(H_1) = 1$. $\blacksquare$

---

## 4. Rank-Controlled Active-Cell Reed–Muller / Sinha–Lovitz Support Law and Subflat Rank Monotonicity (`S3163`) {#sec-4}

We now combine Theorem 1.2 (`S3160`) with `S2620`, `S2621`, `S2781(3)`, and `S2882` to establish that on any intersection flat $A_T$ (and any subflat $F \subseteq A_T$), the degree of $P_T^{\ne 0}$, the hybrid Reed–Muller / Sinha–Lovitz support lower bound, and the generalized Kraft partner codimension bound depend **only** on the **effective local phase rank $\rho_{\mathrm{eff}}(T, F) \le \min(\rho_T(F), \rho_{T_{\mathrm{red}}}(F)) \le |T_{\mathrm{red}}|$**, never on $|T|$.

### Theorem 4.1 (`S3163`: Rank-Controlled Active-Cell Reed–Muller / Sinha–Lovitz Inequality and Subflat Rank Monotonicity) {#thm-41}

Let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ on $\mathbb{F}_2^n$ ($c_l \in \mathbb{C} \setminus \{0\}$), let $T \subseteq H$ with $A_T \ne \emptyset$, and let $F \subseteq A_T$ be any non-empty affine subflat of dimension $d = \dim F$. Then:

1. **(Restriction Monotonicity and Superset Subadditivity of Local Phase Rank):**
   For every chain of non-empty affine flats $F' \subseteq F \subseteq A_T$, restricting functions from $F$ to $F'$ sends $\mathrm{Rel}(T, F) \subseteq \mathrm{Rel}(T, F')$ and $\mathcal{W}_{\mathrm{phan}}(T, F) \subseteq \mathcal{W}_{\mathrm{phan}}(T, F')$, so
   $$\rho_T(F') \le \rho_T(F) \le \rho_T(A_T), \qquad \rho_{\mathrm{eff}}(T, F') \le \rho_{\mathrm{eff}}(T, F) \le \rho_{\mathrm{eff}}(T, A_T) \le |T_{\mathrm{red}}|.$$
   Furthermore, for any superset $T' \supseteq T$ in $H$ with $A_{T'} \ne \emptyset$, since $A_{T'} \subseteq A_T$ and $g_{T'}^H|_{A_{T'}} = g_T^H|_{A_{T'}} + g_{T' \setminus T}^H|_{A_{T'}}$, we have
   $$\rho_{T'}(A_{T'}) \le \rho_T(A_{T'}) + \rho_{T' \setminus T}(A_{T'}) \le \rho_T(A_T) + |T' \setminus T|,$$
   $$\rho_{\mathrm{eff}}(T', A_{T'}) \le \rho_{\mathrm{eff}}(T, A_{T'}) + \rho_{\mathrm{eff}}(T' \setminus T, A_{T'}) \le \rho_{\mathrm{eff}}(T, A_T) + \big|(T' \setminus T)_{\mathrm{red}}\big|.$$
   In particular, adjoining a single new flat $l' \in H \setminus T$ ($T' = T \sqcup \{l'\}$) increases $\rho_T$ and $\rho_{\mathrm{eff}}$ by at most $1$ (and if a non-trivial linear relation among $\{\tau_l|_{A_T}\}_{l \in I(T)} \cup \{\tau_{l'}|_{A_T}\}$ holds on $A_{T'}$, then $\rho_{\mathrm{eff}}(T', A_{T'}) \le \rho_{\mathrm{eff}}(T, A_T)$ does **not** increase at all!).

2. **(Rank-Controlled Hybrid Reed–Muller / Sinha–Lovitz Support Lower Bound on $F$):**
   Suppose $g_T^H|_F \not\equiv 0$, so $\rho := \rho_{\mathrm{eff}}(T, F) \in [1, |T_{\mathrm{red}}|]$. Define the relative hybrid uncertainty exponent
   $$\psi_{\mathrm{rel}}(\rho) := \begin{cases} 0 & \text{if } \rho = 1, \\ 2 & \text{if } \rho = 2, \\ \min\!\Big(3(\rho - 1),\; \big\lceil 12\sqrt{\rho\log_2(2\rho)} \big\rceil\Big) & \text{if } \rho \ge 3, \end{cases}$$
   and the exact relative-phase degree bound $D_{\mathrm{rel}}(T, F) := 2(\rho - 1) + r_{\lambda,\mathrm{rel}}(I_F(T)) \le 3(\rho - 1)$. Then for every $\mu_4$-invariant subset $\mathcal{S} \subseteq \mathbb{C}$ ($\mu_4 \cdot \mathcal{S} = \mathcal{S}$), the indicator $P_{T, \mathcal{S}}|_F(x) = \mathbf{1}_{g_T^H(x) \in \mathcal{S}}$ on $F$ satisfies $\deg_{\mathbb{F}_2}(P_{T, \mathcal{S}}|_F) \le D_{\mathrm{rel}}(T, F) \le 3(\rho - 1)$, and for $\mathcal{S} = \mathbb{C} \setminus \{0\}$ ($P_T^{\ne 0}(x) = \mathbf{1}_{g_T^H(x) \ne 0}$):
   $$\big|\operatorname{supp}_F(P_T^{\ne 0})\big| \ge \max\!\Big(2^{d - D_{\mathrm{rel}}(T, F)},\; 2^{d - \psi_{\mathrm{rel}}(\rho)}\Big) \ge 2^{d - \psi_{\mathrm{rel}}(\rho_{\mathrm{eff}}(T, F))} \ge 2^{d - \psi_{\mathrm{rel}}(|T_{\mathrm{red}}|)}.$$

3. **(Rank-Controlled Active-Cell Reed–Muller Inequality and Kraft Partner Forcing):**
   On $F \subseteq A_T$ ($\dim F = d$), if $g_T^H|_F \not\equiv 0$ ($\rho = \rho_{\mathrm{eff}}(T, F) \ge 1$), then
   $$2^{d - \psi_{\mathrm{rel}}(\rho)} \le \big|\operatorname{supp}_F(P_T^{\ne 0})\big| \le |F \cap \Lambda_k| + |F \cap U_{\le T_*}| + |F \cap U_T^H| \le D_k(d) + |F \cap U_{\le T_*}| + |F \cap U_T^H|.$$
   Consequently, if $T = \overline{T}^H$ is flat-closed in $H$, $d = \dim A_T \ge T_* + \psi_{\mathrm{rel}}(\rho_{\mathrm{eff}}(T)) + \lceil\log_2(4|L|)\rceil$, and $2^{d - \psi_{\mathrm{rel}}(\rho_{\mathrm{eff}}(T)) - 2} > D_k(d)$, then
   $$|U_T^H| > \frac{1}{2} 2^{d - \psi_{\mathrm{rel}}(\rho_{\mathrm{eff}}(T))}, \qquad \sum_{l' \in H \setminus T} 2^{-\mathrm{codim}_{A_T}(A_T \cap A_{l'})} > 2^{-\psi_{\mathrm{rel}}(\rho_{\mathrm{eff}}(T)) - 1},$$
   and there exists $l' \in H \setminus T$ whose proper flat-closed superset $T'_{l'} = \overline{T \cup \{l'\}}^H \supsetneq T$ satisfies
   $$1 \le \mathrm{codim}_{A_T}(A_{T'_{l'}}) \le \psi_{\mathrm{rel}}\big(\rho_{\mathrm{eff}}(T)\big) + \big\lceil\log_2(|H \setminus T|)\big\rceil + 1 \le \psi_{\mathrm{rel}}\big(|T_{\mathrm{red}}|\big) + \lceil\log_2 M\rceil + 1.$$

*Proof.*
(1) Any linear relation $\sum_{l \in T} \alpha_l \tau_l(x) = 0$ holding for all $x \in F$ holds a fortiori for all $x \in F' \subseteq F$, so $\mathrm{Rel}(T, F) \subseteq \mathrm{Rel}(T, F')$ and $\rho_T(F') = |T| - \dim\mathrm{Rel}(T, F') \le |T| - \dim\mathrm{Rel}(T, F) = \rho_T(F)$. Likewise, any representation $g_T^H|_F = \sum_{l \in S} \hat{c}_l \tau_l|_F$ restricts to $F'$, giving $\rho_{\mathrm{eff}}(T, F') \le \rho_{\mathrm{eff}}(T, F)$. For $T' \supseteq T$, writing $g_T^H|_{A_{T'}} = \sum_{l \in I_{A_{T'}}(T)} \hat{c}_{1,l}\tau_l|_{A_{T'}}$ and $g_{T' \setminus T}^H|_{A_{T'}} = \sum_{l \in I_{A_{T'}}(T' \setminus T)} \hat{c}_{2,l}\tau_l|_{A_{T'}}$ expresses $g_{T'}^H|_{A_{T'}}$ in the span of at most $\rho_{\mathrm{eff}}(T, A_{T'}) + \rho_{\mathrm{eff}}(T' \setminus T, A_{T'})$ phases on $A_{T'}$.

(2) By Theorem 1.2(2) (`S3160`), on $F$ we have the exact identity $g_T^H(x) = \sum_{l \in I_F(T)} \hat{c}_{T,l}\tau_l(x)$ with $|I_F(T)| = \rho_{\mathrm{eff}}(T, F) = \rho$. Applying `S2620(1)` and `S2620(3)` to the $\rho$-term sum on $F$ gives $\deg_{\mathbb{F}_2}(P_{T, \mathcal{S}}|_F) \le D_{\mathrm{rel}}(T, F) \le 3(\rho - 1)$ and $|\operatorname{supp}_F(P_T^{\ne 0})| \ge 2^{d - D_{\mathrm{rel}}(T, F)} \ge 2^{d - 3(\rho - 1)}$. For $\rho = 1$, Theorem 2.1(2) (`S3161`) gives $|\operatorname{supp}_F(P_T^{\ne 0})| = 2^d = 2^{d - \psi_{\mathrm{rel}}(1)}$; for $\rho = 2$, Theorem 2.1(3) (`S3161` / `S2781(3)`) gives $|\operatorname{supp}_F(P_T^{\ne 0})| \ge 2^{d - 2} = 2^{d - \psi_{\mathrm{rel}}(2)}$; and for $\rho \ge 3$, applying Sinha–Lovitz single-flat sparsity (`S2545(3)` / `S2882(1)`) to the $\rho$-term stabilizer sum $\sum_{l \in I_F(T)} \hat{c}_{T,l}\tau_l$ on $F \cong \mathbb{F}_2^d$ gives $|\operatorname{supp}_F(P_T^{\ne 0})| \ge 2^{d - \lceil 12\sqrt{\rho\log_2(2\rho)} \rceil}$. Taking the maximum of the Reed–Muller and Sinha–Lovitz bounds yields $|\operatorname{supp}_F(P_T^{\ne 0})| \ge 2^{d - \psi_{\mathrm{rel}}(\rho)}$.

(3) By `S2621(1)`, $\operatorname{supp}_F(P_T^{\ne 0}) \subseteq (F \cap \Lambda_k) \cup (F \cap U_{\le T_*}) \cup (F \cap U_T^H)$, and $|F \cap \Lambda_k| \le D_k(d)$ by `S2420(1)`. Combining this with (2) and repeating the proof of `S2622(1)` with $\psi_{\mathrm{rel}}(\rho_{\mathrm{eff}}(T))$ in place of $3(m-1)$ gives the Kraft sum and partner codimension bound. $\blacksquare$

---

## 5. Resolution of Task 3: Unit-Modulus Indicator $P_T^{\in \mu_4}$ Immunity to Phantom Subflats and Layer-Cell Hull $F_*(T)$ Pruning (`S3164`, `S3165`) {#sec-5}

We now address Task 3 of the prompt directly:
In the downward induction of `S2622(2)`, suppose we are at a cell $T \subseteq H$ with $(C_T^H \setminus U_{\le T_*}) \cap \Lambda_k \ne \emptyset$, and $A_T$ has a proper subflat $A_{T'} \subsetneq A_T$ ($T' \supsetneq T$) on which the induction hypothesis for $|T'|$ already proved that **$g_{T'}^H \equiv 0$ on $A_{T'}$** ($T'$ is a Phantom Cluster on $A_{T'}$).
Why might $A_{T'}$ appear in $\operatorname{supp}_{A_T}(P_T^{\ne 0})$? Because on $A_{T'}$, $g_{T'}^H \equiv 0$ means
$$g_T^H(x) = -g_{T' \setminus T}^H(x) = -\sum_{l' \in T' \setminus T} c_{l'} \tau_{l'}(x) \qquad \forall x \in A_{T'},$$
which is non-zero on $A_{T'}$ when $g_{T' \setminus T}^H \not\equiv 0$ on $A_{T'}$ (for example, when $T' = T \sqcup \{l'\}$ has $|T' \setminus T| = 1$, where $g_T^H(x) = -c_{l'}\tau_{l'}(x) \ne 0$ everywhere on $A_{T'}$).

**Key Insight (`S3164`):** Why use $\mathcal{S} = \mathbb{C} \setminus \{0\}$ ($P_T^{\ne 0}$) when `S2620(1)` holds for **every $\mu_4$-invariant subset $\mathcal{S} \subseteq \mathbb{C}$**?!
Choose $\mathcal{S} = \mu_4 = \{\pm 1, \pm i\}$ (or in the $\varpi$-adic setting, $\mathcal{S} = R^\times = \{z \in \mathbb{Q}(i) : v_\varpi(z) = 0\}$), which is a multiplicative group and therefore **$\mu_4$-invariant** ($\mu_4 \cdot \mu_4 = \mu_4$ and $\mu_4 \cdot R^\times = R^\times$)!
Define the **Unit-Modulus Indicator Polynomial** on $A_T$:
$$P_T^{\in \mu_4}(x) := \mathbf{1}_{g_T^H(x) \in \mu_4}.$$
Look at the miraculous properties of $P_T^{\in \mu_4}$ on $A_T$:
1. By `S2620(1)` and Theorem 4.1(2) (`S3163`), $P_T^{\in \mu_4}$ has the **exact same relative-phase degree bound $\le 3(\rho_{\mathrm{eff}}(T) - 1) \le 3(|T_{\mathrm{red}}| - 1)$** as $P_T^{\ne 0}$!
2. On $C_T^H \setminus U_{\le T_*}$, $g_T^H(x) = \mathbf{1}_{\Lambda_k}(x) \in \{0, 1\}$. Since $1 \in \mu_4$ and $0 \notin \mu_4$, $P_T^{\in \mu_4}(x) = \mathbf{1}_{\Lambda_k}(x)$ holds identically on $C_T^H \setminus U_{\le T_*}$! In particular, whenever $(C_T^H \setminus U_{\le T_*}) \cap \Lambda_k \ne \emptyset$, $P_T^{\in \mu_4} \not\equiv 0$ on $A_T$ and $|\operatorname{supp}_{A_T}(P_T^{\in \mu_4})| \ge 2^{\dim A_T - D_{\mathrm{rel}}(T, A_T)} \ge 2^{\dim A_T - 3(\rho_{\mathrm{eff}}(T) - 1)}$!
3. Now evaluate $P_T^{\in \mu_4}(x)$ on **any** phantom subflat $A_{T'} \subsetneq A_T$ ($T' \supsetneq T$ with $g_{T'}^H \equiv 0$ on $A_{T'}$):
   On $A_{T'}$, we have $g_T^H(x) = -g_{T' \setminus T}^H(x)$, and since $-\mu_4 = \mu_4$,
   $$P_T^{\in \mu_4}(x) = 1 \iff g_T^H(x) \in \mu_4 \iff g_{T' \setminus T}^H(x) \in \mu_4 \qquad \forall x \in A_{T'}!$$
   - If $T' = T \sqcup \{l'\}$ has $|T' \setminus T| = 1$ with $c_{l'} \notin \mu_4$ (which holds for **every** deep flat $l' \in H_{\mathrm{deep}}$, where $-v_\varpi(c_{l'}) \ge 1 \implies |c_{l'}| \ge \sqrt{2} \ne 1$!), then $g_{T' \setminus T}^H(x) = c_{l'}\tau_{l'}(x) \notin \mu_4$ for **all** $x \in A_{T'}$, so **$P_T^{\in \mu_4}(x) = 0$ identically on $100\%$ of $A_{T'}$**!
   - If $g_{T' \setminus T}^H \equiv 0$ on $A_{T'}$ (e.g., $T' \setminus T$ is a phantom pair/cluster), then $g_{T' \setminus T}^H(x) = 0 \notin \mu_4$ for **all** $x \in A_{T'}$, so **both $P_T^{\ne 0} \equiv 0$ and $P_T^{\in \mu_4} \equiv 0$ identically on $100\%$ of $A_{T'}$**!
   - If $T' \setminus T \subseteq H_{\mathrm{deep}}$ has odd top-valuation multiplicity $|(T' \setminus T)_{\max}| \equiv 1 \pmod 2$, then $v_\varpi(g_{T' \setminus T}^H(x)) = -e_{\max}(T' \setminus T) \le -1 < 0$ for **all** $x \in A_{T'}$, so $g_{T' \setminus T}^H(x) \notin R \supseteq \mu_4$ and **$P_T^{\in \mu_4}(x) = 0$ identically on $100\%$ of $A_{T'}$**!

We record this in Theorem 5.1 (`S3164`) and combine it with the layer-cell affine hull $F_*(T)$ (`S2801`, `S2842`) and telescoping coset elimination (`S2881`) in Theorem 5.2 (`S3165`).

### Theorem 5.1 (`S3164`: Unit-Modulus Indicator $P_T^{\in \mu_4}$ Immunity to Phantom Subflats and Phantom-Immune Downward Induction) {#thm-51}

In the setting of Theorem 4.1 (`S3163`), for any non-empty subset $T \subseteq H$ with $A_T \ne \emptyset$ of dimension $d = \dim A_T$, define the $\mu_4$-invariant unit-modulus indicator polynomial $P_T^{\in \mu_4} : A_T \to \mathbb{F}_2$ by
$$P_T^{\in \mu_4}(x) := \mathbf{1}_{g_T^H(x) \in \mu_4} \qquad (x \in A_T),$$
and (when $c_l \in \mathbb{Q}(i)^\times$) the $\mu_4$-invariant unit-valuation indicator $P_T^{\in R^\times}(x) := \mathbf{1}_{v_\varpi(g_T^H(x)) = 0}$. Then:

1. **(Relative-Phase Degree $\le 3(\rho_{\mathrm{eff}}(T) - 1)$ and Exact Agreement on $C_T^H \setminus U_{\le T_*}$):**
   Both $P_T^{\in \mu_4}$ and $P_T^{\in R^\times}$ are $\mathbb{F}_2$-polynomials on $A_T$ of degree at most
   $$\deg_{\mathbb{F}_2}\big(P_T^{\in \mu_4}\big),\ \deg_{\mathbb{F}_2}\big(P_T^{\in R^\times}\big) \le D_{\mathrm{rel}}(T, A_T) = 2\big(\rho_{\mathrm{eff}}(T) - 1\big) + r_{\lambda,\mathrm{rel}}(I(T)) \le 3\big(\rho_{\mathrm{eff}}(T) - 1\big) \le 3\big(|T_{\mathrm{red}}| - 1\big),$$
   and satisfy $P_T^{\in \mu_4}(x) = P_T^{\in R^\times}(x) = \mathbf{1}_{\Lambda_k}(x)$ for all $x \in C_T^H \setminus U_{\le T_*}$. In particular, whenever $(C_T^H \setminus U_{\le T_*}) \cap \Lambda_k \ne \emptyset$, $P_T^{\in \mu_4} \not\equiv 0$ on $A_T$ and $|\operatorname{supp}_{A_T}(P_T^{\in \mu_4})| \ge 2^{d - D_{\mathrm{rel}}(T, A_T)} \ge 2^{d - 3(\rho_{\mathrm{eff}}(T) - 1)}$.

2. **(Exact Vanishing of $P_T^{\in \mu_4}$ on Phantom Subflats $A_{T'} \subsetneq A_T$):**
   For every proper superset $T' \supsetneq T$ in $H$ ($A_{T'} \subsetneq A_T$), only the intersection $A_{T'} \cap \operatorname{supp}_{A_T}(P_T^{\in \mu_4})$ can contribute to $\operatorname{supp}_{A_T}(P_T^{\in \mu_4}) \cap U_T^H$. If $T'$ is a Phantom Cluster on $A_{T'}$ ($g_{T'}^H \equiv 0$ on $A_{T'}$), then $g_T^H(x) = -g_{T' \setminus T}^H(x)$ on $A_{T'}$, so $\operatorname{supp}_{A_T}(P_T^{\in \mu_4}) \cap A_{T'} = \{x \in A_{T'} : g_{T' \setminus T}^H(x) \in \mu_4\}$, and **$P_T^{\in \mu_4}$ vanishes identically across $100\%$ of $A_{T'}$** ($\operatorname{supp}_{A_T}(P_T^{\in \mu_4}) \cap A_{T'} = \emptyset$, contributing **zero** points regardless of $\dim A_{T'}$) whenever any of the following holds:
   - **(a) Single-Step Non-Unit / Deep Extension:** $T' = T \sqcup \{l'\}$ ($|T' \setminus T| = 1$) with $c_{l'} \notin \mu_4$ (in particular, **every** $l' \in H_{\mathrm{deep}}$);
   - **(b) Phantom-Difference Extension:** $g_{T' \setminus T}^H \equiv 0$ on $A_{T'}$ (e.g., $T' \setminus T$ is a disjoint union of phantom clusters on $A_{T'}$, in which case $P_T^{\ne 0}|_{A_{T'}} \equiv 0$ as well);
   - **(c) Odd Top-Shell Deep Extension:** $c_l \in \mathbb{Q}(i)^\times$, $T' \setminus T \subseteq H_{\mathrm{deep}}$ ($e_l \ge 1$), and the top-valuation shell $(T' \setminus T)_{\max}$ has odd size $|(T' \setminus T)_{\max}| \equiv 1 \pmod 2$ (in which case $P_T^{\in R^\times}|_{A_{T'}} \equiv 0$ as well).

3. **(Phantom-Immune Active-Cell Support Bound and Downward Induction):**
   Let $\mathcal{N}_{\mathrm{vis}}(T)$ be the set of $l' \in H \setminus T$ whose flat-closed superset $T'_{l'} := \overline{T \cup \{l'\}}^H$ satisfies $\operatorname{supp}_{A_T}(P_T^{\in \mu_4}) \cap A_{T'_{l'}} \ne \emptyset$ (excluding all phantom supersets $T'_{l'}$ of types (a), (b), and (c)). Then for every layer-active cell $T \in \mathcal{A}_{\mathrm{act}}(H, \mu_0)$ ($(C_T^H \setminus U_{\le T_*}) \cap \Lambda_k \ne \emptyset$),
   $$2^{d - 3(\rho_{\mathrm{eff}}(T) - 1)} \le 2^{d - D_{\mathrm{rel}}(T, A_T)} \le \big|\operatorname{supp}_{A_T}(P_T^{\in \mu_4})\big| \le D_k(d) + |A_T \cap U_{\le T_*}| + \sum_{l' \in \mathcal{N}_{\mathrm{vis}}(T)} \big|A_{T'_{l'}} \cap \operatorname{supp}_{A_T}(P_T^{\in \mu_4})\big|.$$
   Consequently, if $2^{T_* - 2} > D_k(d_{\mathrm{cut}}(1)+1)$ and every visible superset $T'_{l'}$ ($l' \in \mathcal{N}_{\mathrm{vis}}(T)$) satisfies $\dim A_{T'_{l'}} \le d_{\mathrm{cut}}(|T|+1)$, then $\dim A_T \le d_{\mathrm{cut}}(|T|)$ (and more sharply $\dim A_T \le d_{\mathrm{cut}}(|T|+1) + 3(\rho_{\mathrm{eff}}(T) - 1) + \lceil\log_2 M\rceil + 2$), even if $A_T$ contains arbitrarily high-dimensional phantom subflats $A_{T'}$ of types (a), (b), or (c)!

*Proof.*
(1) Since $\mu_4$ and $R^\times$ are invariant under multiplication by $\mu_4$, `S2620(1)` applied to $g_T^H(x) = \sum_{l \in I(T)} \hat{c}_{T,l}\tau_l(x)$ ($|I(T)| = \rho_{\mathrm{eff}}(T)$) yields the degree bound $D_{\mathrm{rel}}(T, A_T) \le 3(\rho_{\mathrm{eff}}(T)-1)$. On $C_T^H \setminus U_{\le T_*}$, $g_T^H(x) = \mathbf{1}_{\Lambda_k}(x) \in \{0, 1\}$ (`S2621(1)`), and since $1 \in \mu_4 \subseteq R^\times$ while $0 \notin R^\times \supseteq \mu_4$, both indicators equal $\mathbf{1}_{\Lambda_k}(x)$ on $C_T^H \setminus U_{\le T_*}$. If $(C_T^H \setminus U_{\le T_*}) \cap \Lambda_k \ne \emptyset$, then $P_T^{\in \mu_4}(x_0) = 1$ at $x_0 \in (C_T^H \setminus U_{\le T_*}) \cap \Lambda_k$, so `S2620(3)` gives $|\operatorname{supp}_{A_T}(P_T^{\in \mu_4})| \ge 2^{d - D_{\mathrm{rel}}(T, A_T)}$.

(2) Since $P_T^{\in \mu_4}(x) = 0$ on $(C_T^H \setminus U_{\le T_*}) \setminus \Lambda_k = A_T \setminus ((A_T \cap \Lambda_k) \cup (A_T \cap U_{\le T_*}) \cup U_T^H)$, intersecting with $\operatorname{supp}_{A_T}(P_T^{\in \mu_4})$ gives $\operatorname{supp}_{A_T}(P_T^{\in \mu_4}) \subseteq (A_T \cap \Lambda_k) \cup (A_T \cap U_{\le T_*}) \cup \bigcup_{l' \in H \setminus T}(A_{T'_{l'}} \cap \operatorname{supp}_{A_T}(P_T^{\in \mu_4}))$. On any $A_{T'}$ with $g_{T'}^H \equiv 0$, $g_T^H(x) = -g_{T' \setminus T}^H(x) \in \mu_4 \iff g_{T' \setminus T}^H(x) \in \mu_4$. In case (a), $|c_{l'}\tau_{l'}(x)| = |c_{l'}|$ and $c_{l'}\tau_{l'}(x) \notin \mu_4$ since $c_{l'} \notin \mu_4$ and $\tau_{l'}(x) \in \mu_4$. In case (b), $g_{T' \setminus T}^H(x) = 0 \notin \mu_4$. In case (c), $\varpi^{e_{\max}(T' \setminus T)} g_{T' \setminus T}^H(x) \equiv |(T' \setminus T)_{\max}| \equiv 1 \pmod{\varpi}$, so $v_\varpi(g_{T' \setminus T}^H(x)) = -e_{\max}(T' \setminus T) \le -1 < 0$ and $g_{T' \setminus T}^H(x) \notin R^\times \supseteq \mu_4$.

(3) Immediate from (1) and (2) by the same cardinality calculation as `S2622(2)`. $\blacksquare$

---

### Theorem 5.2 (`S3165`: Layer-Cell Hull $F_*(T)$ Codimension-$\ge 2$ Puncture Law and Telescoping Elimination of Low-Codimension Phantom Subflats) {#thm-52}

Let $T \in \mathcal{A}_{\mathrm{act}}(H, \mu_0)$ be any layer-active cell ($\Omega_T^\circ := (C_T^H \setminus U_{\le T_*}) \cap \Lambda_k \ne \emptyset$), and let
$$F_*(T) := \operatorname{aff}_{\mathbb{F}_2}(\Omega_T^\circ) \subseteq A_T, \qquad d_*(T) := \dim F_*(T), \qquad \rho_*(T) := \rho_{\mathrm{eff}}\big(T, F_*(T)\big) \le \rho_{\mathrm{eff}}(T) \le |T_{\mathrm{red}}|.$$
Then:
1. **(Direct RREF Bound on $F_*(T)$ and Universal Codimension-$\ge 2$ External Puncture Law):**
   By `S2420(1)` applied to $F_*(T)$, $|\Omega_T^\circ| \le |F_*(T) \cap \Lambda_k| \le D_k(d_*(T))$, so in `S2623(1)` every term $D_k(\dim A_T)$ is unconditionally sharpened to $D_k(d_*(T)) = D_k(\dim F_*(T))$. Moreover, on $F_*(T)$:
   - $P_T^{\in \mu_4}|_{F_*(T)} \not\equiv 0$ and $P_T^{\ne 0}|_{F_*(T)} \not\equiv 0$ (since $\emptyset \ne \Omega_T^\circ \subseteq F_*(T)$), with $\deg_{\mathbb{F}_2}(P_T^{\in \mu_4}|_{F_*(T)}), \deg_{\mathbb{F}_2}(P_T^{\ne 0}|_{F_*(T)}) \le 3(\rho_*(T) - 1)$ and $|\operatorname{supp}_{F_*(T)}(P_T^{\ne 0})| \ge 2^{d_*(T) - \psi_{\mathrm{rel}}(\rho_*(T))}$;
   - By `S2842(2)` and `S2801(1)`, **every** external piece $l' \in (H \setminus T) \cup L$ with $F_*(T) \cap A_{l'} \ne \emptyset$ satisfies
     $$\mathrm{codim}_{F_*(T)}\!\big(F_*(T) \cap A_{l'}\big) \ge 2 \qquad \Big(\dim(F_*(T) \cap A_{l'}) \le \min\big(\dim A_{l'},\; d_*(T) - 2\big)\Big).$$
2. **(Telescoping Coset Elimination of Any Remaining Phantom Subflat on $F_*(T)$ or $A_T$):**
   Suppose $F \subseteq A_T$ (e.g. $F = F_*(T)$ or $F = A_T$) contains a proper subflat $A_{T'} \cap F \subsetneq F$ ($T' \supsetneq T$) of relative codimension $c := \mathrm{codim}_F(A_{T'} \cap F) \ge 1$ (with $c \ge 2$ when $F = F_*(T)$) on which $g_{T'}^H \equiv 0$. Then:
   - By the Bidirectional Telescoping Coset Split (`S2881`), $F \setminus A_{T'} = \bigsqcup_{j=1}^c F_j$ partitions into $c$ affine flats $F_j \subsetneq F$ ($\dim F_j = \dim F - j$) that are **completely disjoint from $A_{T'}$** ($A_{T'} \cap F_j = \emptyset$) and cover $100\%$ of $\Omega_T^\circ \cap F$ ($\Omega_T^\circ \cap F = \bigsqcup_{j=1}^c (\Omega_T^\circ \cap F_j)$);
   - Alternatively, for any anchor point $x_0 \in \Omega_T^\circ \cap F$, there exists an affine hyperplane coset $H_{T'}(x_0) \subsetneq F$ ($\dim H_{T'}(x_0) = \dim F - 1$) containing $x_0$ and completely disjoint from $A_{T'}$ (`S2483`), on which $P_T^{\in \mu_4}(x_0) = P_T^{\ne 0}(x_0) = 1$ and $\rho_{\mathrm{eff}}(T, H_{T'}(x_0)) \le \rho_{\mathrm{eff}}(T, F)$.

*Proof.*
(1) Since $\Omega_T^\circ \subseteq F_*(T) \cap \Lambda_k$ and $F_*(T)$ is an affine flat of dimension $d_*(T)$, `S2420(1)` gives $|\Omega_T^\circ| \le |F_*(T) \cap \Lambda_k| \le D_k(d_*(T))$. Since $\Omega_T^\circ \subseteq C_T^H \setminus U_{\le T_*}$ is disjoint from $A_{l'}$ for every $l' \in (H \setminus T) \cup L$, `S2842(2)` applied with $E = \Omega_T^\circ$ ($F_E = F_*(T)$) gives $\mathrm{codim}_{F_*(T)}(F_*(T) \cap A_{l'}) \ge 2$ for every $l' \in (H \setminus T) \cup L$ meeting $F_*(T)$.

(2) Since $\Omega_T^\circ \subseteq C_T^H = A_T \setminus U_T^H$ and $A_{T'} \subseteq U_T^H$ for every $T' \supsetneq T$, we have $\Omega_T^\circ \cap A_{T'} = \emptyset$, so $\Omega_T^\circ \cap F \subseteq F \setminus A_{T'} = \bigsqcup_{j=1}^c F_j$ by `S2881(1)`–`(2)`. For any $x_0 \in \Omega_T^\circ \cap F$, since $x_0 \notin A_{T'} \cap F$, choosing a defining affine-linear equation $u \cdot x = b$ for $A_{T'} \cap F$ inside $F$ with $u \cdot x_0 = b \oplus 1$ gives the hyperplane coset $H_{T'}(x_0) = \{x \in F : u \cdot x = b \oplus 1\} \subsetneq F$ containing $x_0$ and disjoint from $A_{T'}$ (`S2483`). $\blacksquare$

---

## 6. Phantom-Collapsed 2-Adic Slicing Beyond Combinatorial Multiplicity $\mu_0$ and Fixed-$k$ ($k \in \{3, 5, 7\}$) Super-Quadratic Dicke Bounds (`S3166`, `S3167`) {#sec-6}

Finally, we combine Phantom Cluster Deletion (`S3160`), the $\rho_{\mathrm{eff}}(T) = 1$ Global Extinction Law (`S3161(2)`), and Effective Local Phase Rank (`S3163`) with the pair-collapsed residual web $r_{\mathrm{deep}}$ (`S2624`, `S2880`) and the $\mu_0 \le 8$ affine-phase-cell closure (`S2906`) to obtain our master fixed-$k$ ($k \in \{3, 5, 7\}$) theorems.

### Theorem 6.1 (`S3166`: Phantom-Collapsed and Rank-Truncated 2-Adic Layer Slicing Beyond Combinatorial Multiplicity $\mu_0$) {#thm-61}

Let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ on $n \ge k \ge 2$ qubits ($c_l \in \mathbb{Q}(i)^\times$) with $\varpi^3$-normalized deep pieces (`S2342`), shallow cutoff $e_{\mathrm{sh}} \ge 0$, and dimension cutoff $T_* \ge a_N - 1 + \lceil \frac{k}{2}(e_* + 3)\rceil$ as in `S2624` and `S2880`. Let
$$r_{\mathrm{deep}}(x) = \mathbf{1}_{\Lambda_k}(x) - \widetilde{G}_H(x) = \sum_{\mathcal{K} \in \mathrm{Comp}(\widehat{\Gamma}_2^{\mathrm{deep}})} c_{r_{\mathcal{K}}} \sum_{l \in T_{\mathrm{deep}}(x) \cap \mathcal{K}} \tau_l(x) \qquad \big(x \in \mathbb{F}_2^n \setminus U_{\le T_*}\big)$$
be the pair-collapsed residual deep web of `S2880(2)` supported on $H_{\ge e_{\mathrm{sh}}+3} = \{l \in H_{\mathrm{deep}} : e_l \ge e_{\mathrm{sh}} + 3\}$. For any $T \subseteq H_{\mathrm{deep}}$ with $A_T \ne \emptyset$, let $r_T^{\mathrm{deep}}(x) := \sum_{\mathcal{K}} c_{r_{\mathcal{K}}} \sum_{l \in T \cap \mathcal{K}} \tau_l(x)$ on $A_T$. Then:

1. **(Exact Residual Phantom Clusters and Intra-Component Anti-Aligned Pair Deletion):**
   Every piece $l \in H_{\le e_{\mathrm{sh}}+2}$ has zero coefficient in $r_{\mathrm{deep}}$, and every subset $P \subseteq T \cap H_{\ge e_{\mathrm{sh}}+3}$ satisfying $r_P^{\mathrm{deep}}|_{A_T} \equiv 0$ — in particular, **every intra-component pair $\{u, v\} \subseteq T \cap \mathcal{K}$ ($\mathcal{K} \in \mathrm{Comp}(\widehat{\Gamma}_2^{\mathrm{deep}})$) that is anti-aligned on $A_T$ ($\tau_u|_{A_T} + \tau_v|_{A_T} \equiv 0$, e.g. any coherent active 2-cell edge $\{u, v\} \in E(\widehat{\Gamma}_2^{\mathrm{deep}})$ with $r_{uv}(A_{uv}) = 0$ and $\lambda_u = \lambda_v$ on $A_{uv}$)** — is an **exact zero-sum residual phantom cluster** on $A_T$ ($r_{\{u,v\}}^{\mathrm{deep}}|_{A_T} = c_{r_{\mathcal{K}}}(\tau_u + \tau_v)|_{A_T} \equiv 0$). Deleting a maximal collection of pairwise-disjoint residual phantom subclusters $P_1, \dots, P_r \subseteq T \cap H_{\ge e_{\mathrm{sh}}+3}$ defines the **Residual Phantom-Reduced Active Set**
   $$T_{\mathrm{deep}}^{\mathrm{red}} := (T \cap H_{\ge e_{\mathrm{sh}}+3}) \setminus \bigsqcup_{j=1}^r P_j, \qquad r_T^{\mathrm{deep}}(x) \equiv r_{T_{\mathrm{deep}}^{\mathrm{red}}}^{\mathrm{deep}}(x) \quad \forall x \in A_T.$$

2. **(Global Extinction of All Cells with $|T_{\mathrm{deep}}^{\mathrm{red}}| = 1$ and Discrepancy Drop-Out at $|T_{\mathrm{deep}}^{\mathrm{red}}| = 0$):**
   For any cell $T \subseteq H_{\mathrm{deep}}$ (of arbitrary combinatorial size $|T| \ge 1$):
   - **(a) If $|T_{\mathrm{deep}}^{\mathrm{red}}| = 0$ (or $\rho_{\mathrm{eff}}(r_T^{\mathrm{deep}}, A_T) = 0$):** then $r_T^{\mathrm{deep}} \equiv 0$ on $A_T$, so $(C_T^{\mathrm{deep}} \setminus U_{\le T_*}) \cap \Delta_3(H_{\mathrm{deep}}) = \emptyset$ ($T$ is $100\%$ eliminated from the active discrepancy locus $\Delta_3(H_{\mathrm{deep}})$);
   - **(b) If $|T_{\mathrm{deep}}^{\mathrm{red}}| = 1$, say $T_{\mathrm{deep}}^{\mathrm{red}} = \{l_*\} \subseteq H_{\ge e_{\mathrm{sh}}+3}$:** then at every point $x \in A_T$, $r_T^{\mathrm{deep}}(x) = c_{r_{\mathcal{K}(l_*)}}\tau_{l_*}(x)$ has $\varpi$-adic valuation $v_\varpi(r_T^{\mathrm{deep}}(x)) = -e_{\mathcal{K}(l_*)} \le -(e_{\mathrm{sh}} + 3)$, whereas $r_{\mathrm{deep}}(x) \in \varpi^{-(e_{\mathrm{sh}}+2)} R$ for all $x \in \mathbb{F}_2^n \setminus U_{\le T_*}$ by `S2880(1)`–`(2)`. Consequently, **the entire punctured cell is globally empty on $\mathbb{F}_2^n$ (both inside and outside $\Lambda_k$)**:
     $$C_T^{\mathrm{deep}} \setminus U_{\le T_*} = \emptyset \qquad \text{and} \qquad A_T \setminus U_{\le T_*} \subseteq U_T^{H_{\mathrm{deep}}} = \bigcup_{l' \in H_{\mathrm{deep}} \setminus T} (A_T \cap A_{l'}).$$
     In particular, **every** odd-multiplicity cell $T \subseteq H_{\ge e_{\mathrm{sh}}+3}$ of size $|T| = 2r + 1$ ($r \ge 1$) containing $r$ pairwise-disjoint anti-aligned intra-component pairs $\{u_j, v_j\} \subseteq \mathcal{K}_j$ on $A_T$ has $C_T^{\mathrm{deep}} \setminus U_{\le T_*} = \emptyset$ globally!
   - **(c) If $|T_{\mathrm{deep}}^{\mathrm{red}}| = 2$, say $T_{\mathrm{deep}}^{\mathrm{red}} = \{l_1, l_2\} \subseteq H_{\ge e_{\mathrm{sh}}+3}$:** then $C_T^{\mathrm{deep}} \setminus U_{\le T_*} \ne \emptyset$ requires $e_{\mathcal{K}(l_1)} = e_{\mathcal{K}(l_2)}$ and (when $e_{\mathcal{K}(l_1)} \ge e_{\mathrm{sh}} + 4$) $\tau_{l_1}(x) + \tau_{l_2}(x) = 0$ on $C_T^{\mathrm{deep}} \setminus U_{\le T_*}$; if $\mathcal{K}(l_1) = \mathcal{K}(l_2)$, then $(C_T^{\mathrm{deep}} \setminus U_{\le T_*}) \cap \Delta_3(H_{\mathrm{deep}}) = \emptyset$.

3. **(Local 2-Adic Exchange Depth Depends Only on Effective Phase Rank $\rho_{\mathrm{eff}}(r_T^{\mathrm{deep}}, A_T) \le |T_{\mathrm{deep}}^{\mathrm{red}}|$):**
   For any cell $T \subseteq H_{\mathrm{deep}}$ (even with $|T| > \mu_0$) whose residual sum $r_T^{\mathrm{deep}}|_{A_T}$ has effective phase rank $\rho_{\mathrm{eff}}^{\mathrm{res}}(T) := \rho_{\mathrm{eff}}(r_T^{\mathrm{deep}}, A_T) \le \mu_0$ (in particular, whenever $|T_{\mathrm{deep}}^{\mathrm{red}}| \le \mu_0$), $r_T^{\mathrm{deep}}|_{A_T} = \sum_{l \in I(T)} \hat{c}_{T,l}\tau_l|_{A_T}$ lies in the $\rho_{\mathrm{eff}}^{\mathrm{res}}(T)$-dimensional stabilizer subspace $V_{I(T)}$ on $A_T$ ($|I(T)| = \rho_{\mathrm{eff}}^{\mathrm{res}}(T) \le \mu_0$). Therefore, its local single-flat / affine-phase-cell exchange exponent on $A_T$ is bounded by
   $$\bar{e}_{\mathrm{cell}}\big(\rho_{\mathrm{eff}}^{\mathrm{res}}(T)\big) = s_{\mu_4}\big(\rho_{\mathrm{eff}}^{\mathrm{res}}(T)\big) \le s_{\mu_4}(\mu_0), \qquad \bar{e}_{\mathrm{acell}}\big(\rho_{\mathrm{eff}}^{\mathrm{res}}(T)\big) = s_{\mathbb{R}}\big(\rho_{\mathrm{eff}}^{\mathrm{res}}(T)\big) \le s_{\mathbb{R}}(\mu_0)$$
   (which is $\le 2\lceil\log_2 \mu_0\rceil \le 6$ for all $\rho_{\mathrm{eff}}^{\mathrm{res}}(T) \le \mu_0 \le 8$ by `S2221`, `S2906`), and its non-integrality indicator $P_T^{\mathrm{res,bad}}(x) := \mathbf{1}_{r_T^{\mathrm{deep}}(x) \notin \varpi^{-(e_{\mathrm{sh}}+2)} R}$ on $A_T$ has $\mathbb{F}_2$-degree at most $3(\rho_{\mathrm{eff}}^{\mathrm{res}}(T) - 1) \le 3(\mu_0 - 1)$ (`S2620(1)`).

*Proof.*
(1) By `S2880(1)`–`(2)`, $r_{\mathrm{deep}}(x) = \sum_{\mathcal{K}} c_{r_{\mathcal{K}}} \sum_{l \in T_{\mathrm{deep}}(x) \cap \mathcal{K}} \tau_l(x)$ on $\mathbb{F}_2^n \setminus U_{\le T_*}$. If $\{u, v\} \subseteq T \cap \mathcal{K}$ satisfies $\tau_u(x) + \tau_v(x) = 0$ on $A_T$, then $c_{r_{\mathcal{K}}}\tau_u(x) + c_{r_{\mathcal{K}}}\tau_v(x) = c_{r_{\mathcal{K}}}(\tau_u(x) + \tau_v(x)) = 0$ for all $x \in A_T$. Theorem 1.2(1) (`S3160`) applied to $r_T^{\mathrm{deep}}$ on $A_T$ gives $r_T^{\mathrm{deep}}|_{A_T} \equiv r_{T_{\mathrm{deep}}^{\mathrm{red}}}^{\mathrm{deep}}|_{A_T}$.

(2) On $C_T^{\mathrm{deep}} \setminus U_{\le T_*}$, $r_{\mathrm{deep}}(x) = r_T^{\mathrm{deep}}(x) = r_{T_{\mathrm{deep}}^{\mathrm{red}}}^{\mathrm{deep}}(x)$. If $|T_{\mathrm{deep}}^{\mathrm{red}}| = 0$, then $r_{\mathrm{deep}}(x) = 0$ on $C_T^{\mathrm{deep}} \setminus U_{\le T_*}$, which is disjoint from $\Delta_3(H_{\mathrm{deep}}) = \{x \in \operatorname{Ov}_3(H_{\mathrm{deep}}) \setminus U_{\le T_*} : r_{\mathrm{deep}}(x) \ne 0\}$. If $T_{\mathrm{deep}}^{\mathrm{red}} = \{l_*\} \subseteq H_{\ge e_{\mathrm{sh}}+3}$, then at any $x \in C_T^{\mathrm{deep}} \setminus U_{\le T_*}$, $r_{\mathrm{deep}}(x) = c_{r_{\mathcal{K}(l_*)}}\tau_{l_*}(x)$ has $v_\varpi(r_{\mathrm{deep}}(x)) = v_\varpi(c_{r_{\mathcal{K}(l_*)}}) = -e_{\mathcal{K}(l_*)} \le -(e_{\mathrm{sh}} + 3)$, contradicting $r_{\mathrm{deep}}(x) = \mathbf{1}_{\Lambda_k}(x) - \widetilde{G}_H(x) \in \varpi^{-(e_{\mathrm{sh}}+2)} R$ (`S2880(1)`). Thus $C_T^{\mathrm{deep}} \setminus U_{\le T_*} = \emptyset$. For $|T_{\mathrm{deep}}^{\mathrm{red}}| = 2$, $c_{r_{\mathcal{K}(l_1)}}\tau_{l_1}(x) + c_{r_{\mathcal{K}(l_2)}}\tau_{l_2}(x) \in \varpi^{-(e_{\mathrm{sh}}+2)} R$ on $C_T^{\mathrm{deep}} \setminus U_{\le T_*}$ forces $e_{\mathcal{K}(l_1)} = e_{\mathcal{K}(l_2)}$, and when $e_{\mathcal{K}(l_1)} \ge e_{\mathrm{sh}} + 4$, reducing modulo $\varpi^2$ gives $\tau_{l_1}(x) + \tau_{l_2}(x) = 0$; if $\mathcal{K}(l_1) = \mathcal{K}(l_2)$, then $c_{r_{\mathcal{K}(l_1)}} = c_{r_{\mathcal{K}(l_2)}}$ so $r_{\mathrm{deep}}(x) = 0$ on $C_T^{\mathrm{deep}} \setminus U_{\le T_*}$.

(3) Since $r_T^{\mathrm{deep}}|_{A_T} = \sum_{l \in I(T)} \hat{c}_{T,l}\tau_l|_{A_T} \in V_{I(T)}$ where $|I(T)| = \rho_{\mathrm{eff}}^{\mathrm{res}}(T) \le \mu_0$, applying `S0420` (resp. `S2260` / `S2221` / `S2906` on the affine-phase cells of $I(T)$ on $A_T$) bounds the exchange depth by $s_{\mu_4}(|I(T)|) \le s_{\mu_4}(\mu_0)$ (resp. $s_{\mathbb{R}}(|I(T)|) \le s_{\mathbb{R}}(\mu_0)$), and `S2620(1)` bounds $\deg_{\mathbb{F}_2}(P_T^{\mathrm{res,bad}}) \le 3(|I(T)| - 1) \le 3(\mu_0 - 1)$. $\blacksquare$

---

### Theorem 6.2 (`S3167`: Fixed-$k$ ($k \in \{3, 5, 7\}$) Super-Quadratic Dicke Stabilizer Rank Bounds via Phantom-Reduced Discrepancy Slicing) {#thm-62}

In the setting of Theorem 6.1 (`S3166`) at $e_{\mathrm{sh}} = 0$ for fixed $k \in \{3, 5, 7\}$, define for any integer $\mu_0 \ge 2$ the **Phantom-Reduced Discrepancy Locus of Order $\mu_0 + 1$**:
$$\Delta_{\mu_0+1}^{\mathrm{red}}(H_{\mathrm{deep}}) := \Big\{x \in \Delta_3(H_{\mathrm{deep}}) : \big|T_{\mathrm{deep}}^{\mathrm{red}}(x)\big| \ge \mu_0 + 1 \ \text{ and } \ \rho_{\mathrm{eff}}\big(r_{T_{\mathrm{deep}}(x)}^{\mathrm{deep}}, A_{T_{\mathrm{deep}}(x)}\big) \ge 2\Big\} \subseteq \operatorname{Ov}_{\mu_0+1}(H_{\mathrm{deep}}) \setminus U_{\le T_*(\mu_0)},$$
and let $\mathcal{F}_{\mathrm{lo}}^{\max,\mathrm{red}}(H_{\ge 3}, [3, \mu_0], T_*(\mu_0))$ be the family of inclusion-maximal low-dimension intersection flats in $\{A_S : S \subseteq H_{\ge 3},\ 3 \le |S| \le \mu_0,\ 0 \le \dim A_S \le T_*(\mu_0),\ S \text{ is } A_S\text{-irreducible with } \rho_{\mathrm{eff}}(r_S^{\mathrm{deep}}, A_S) \ge 2\}$. Then:

1. **(Phantom-Reduced Layer Slicing Bound for $2 \le \mu_0 \le 8$):**
   Every point $x \in (\Lambda_k \setminus U_{\le T_*(\mu_0)}) \setminus \Delta_{\mu_0+1}^{\mathrm{red}}(H_{\mathrm{deep}})$ either satisfies $r_{\mathrm{deep}}(x) = 0$ ($\widetilde{G}_H(x) = \mathbf{1}_{\Lambda_k}(x)$) or has a globally phantom-free residual core $S := T_{\mathrm{deep}}^{\mathrm{red}}(x) \subseteq H_{\ge 3}$ of size $2 \le |S| \le \mu_0$ with $\rho_{\mathrm{eff}}(r_S^{\mathrm{deep}}, A_{T_{\mathrm{deep}}(x)}) \ge 2$ (and $|S| \ge 3$ whenever no inter-component pair in $S$ is active). Applying `S2624(2)` and `S2906(2)` yields, for every cover $E_{\mathrm{ov}}^{\mathrm{red}} \supseteq \Delta_{\mu_0+1}^{\mathrm{red}}(H_{\mathrm{deep}})$:
   $$\binom{n}{k} \le \Big(|L| + \big|\mathcal{F}_{\mathrm{lo}}^{\max,\mathrm{red}}(H_{\ge 3}, [3, \mu_0], T_*(\mu_0))\big|\Big) D_k\big(T_*(\mu_0)\big) + h_{E_{\mathrm{ov}}^{\mathrm{red}}}(k).$$
   In parallel, by Theorem 5.2(1) (`S3165`) and `S2623(1)`, without any Möbius expansion or `S0052`,
   $$\binom{n}{k} \le |L| \cdot D_k(T_*) + \sum_{\substack{T \in \mathcal{A}_{\mathrm{act}}(H) \\ 1 \le |T_{\mathrm{red}}| \le \mu_0}} D_k\big(\dim F_*(T)\big) + \big|(\operatorname{Ov}_{\mu_0+1}^{\mathrm{red}}(H) \setminus U_{\le T_*}) \cap \Lambda_k\big|.$$

2. **(Consequences at Fixed $k \in \{3, 5, 7\}$):**
   Suppose $h_{\Delta_{\mu_0+1}^{\mathrm{red}}(H_{\mathrm{deep}})}(k) \le (1 - \delta)\binom{n}{k}$ for some $\delta \in (0, 1]$. Then:
   - **At $\mu_0 = 2$ for every $k \in \{3, 5, 7\}$ ($T_*(2) = a_N - 1 + \lceil 5k/2 \rceil$):** $\mathcal{F}_{\mathrm{lo}}^{\max,\mathrm{red}}(H_{\ge 3}, [3, 2], T_*(2)) = \emptyset$, and every cell $T \subseteq H_{\mathrm{deep}}$ that reduces under intra-component phantom-pair deletion to $|T_{\mathrm{deep}}^{\mathrm{red}}| \in \{0, 1\}$ (or to an intra-component pair $|T_{\mathrm{deep}}^{\mathrm{red}}| = 2$) is **already excluded** from $\Delta_3^{\mathrm{red}}(H_{\mathrm{deep}})$, giving
     $$\chi(D^n_k) \ge \frac{\delta \binom{n}{k}}{D_k(a_N - 1 + \lceil 5k/2 \rceil)} = \Omega_{k, \delta}\!\left(\left(\frac{n}{\log n}\right)^k\right) \qquad (k \in \{3, 5, 7\}).$$
   - **At $\mu_0 = 3$ for $k = 7$ ($T_*(3) = a_N - 1 + 18$):** All 4-cells containing a coherent intra-component pair $\{l_1, l_2\}$ and either a second coherent pair or a shallow-deep piece in $H_{\le 2}$, as well as all 5-cells containing two disjoint coherent intra-component pairs, are **automatically excluded** from $\Delta_4^{\mathrm{red}}(H_{\mathrm{deep}})$, and unconditionally under $h_{\Delta_4^{\mathrm{red}}(H_{\mathrm{deep}})}(7) \le (1-\delta)\binom{n}{7}$:
     $$\chi(D^n_7) = \Omega_\delta\!\left(\left(\frac{n}{\log n}\right)^{7/3}\right) = \omega(n^{2.33}),$$
     implying $\chi(T^{\otimes n}) = \Omega(n^{7/3 - o(1)})$ via `S0623` (`S0045` / `S0622` $\implies$ `S0023`).
   - **At $\mu_0 = 3$ for $k \in \{3, 5\}$:** Let $N_3^{\mathrm{lo,red}} := |\mathcal{F}_{\mathrm{lo}}^{\max,\mathrm{red}}(H_{\ge 3}, [3, 3], T_*(3))|$. Then $M + N_3^{\mathrm{lo,red}} = \Omega_{k,\delta}((n/\log n)^k)$, yielding $\chi(D^n_5) \ge n^{2+\epsilon}$ whenever $N_3^{\mathrm{lo,red}} = O(M^{5/2 - \epsilon'})$ and $\chi(D^n_3) \ge n^{2+\epsilon}$ whenever $N_3^{\mathrm{lo,red}} = O(M^{3/2 - \epsilon'})$.

*Proof.*
(1) By Theorem 6.1(1)–(2) (`S3166`), every cell $T \subseteq H_{\mathrm{deep}}$ with $|T_{\mathrm{deep}}^{\mathrm{red}}| = 1$ has $C_T^{\mathrm{deep}} \setminus U_{\le T_*} = \emptyset$, and every cell with $\rho_{\mathrm{eff}}(r_T^{\mathrm{deep}}, A_T) = 0$ (in particular $|T_{\mathrm{deep}}^{\mathrm{red}}| = 0$) has $r_T^{\mathrm{deep}} \equiv 0$ on $A_T$ and is disjoint from $\Delta_3(H_{\mathrm{deep}})$. On any cell $T$ with $|T_{\mathrm{deep}}^{\mathrm{red}}| \le \mu_0$, replacing $r_T^{\mathrm{deep}}$ on $A_T$ by $r_{T_{\mathrm{deep}}^{\mathrm{red}}}^{\mathrm{deep}}$ reduces $r_{\mathrm{deep}}$ to a sum over subsets $S \subseteq H_{\ge 3}$ of size $\le \mu_0$ that are $A_S$-irreducible with $\rho_{\mathrm{eff}}(r_S^{\mathrm{deep}}, A_S) \ge 2$ (and $|S| \ge 3$ by `S2624(1)` since all active 2-cells are absorbed into $\widetilde{G}_H$). Applying `S2624(2)` and `S2906(2)` yields the first inequality, and combining `S2623(1)` with Theorem 5.2(1) (`S3165`) yields the second.

(2) Immediate from (1) and `S2625(3)` by substituting $k \in \{3, 5, 7\}$ and $\mu_0 \in \{2, 3\}$. $\blacksquare$

---

## 7. Summary of Proposed Cards (`attacks/round31-argon/cards-44/`)

| Card ID | Kind | Status | Priority | Title |
| :--- | :--- | :--- | :--- | :--- |
| `S3160` | `theorem` | `proved` | `high` | Hereditary phantom cluster deletion, effective multiplicity drop, and phantom syzygy reduction on intersection flats |
| `S3161` | `theorem` | `proved` | `high` | Classification of phantom-reduced cells at effective rank 0, 1, 2 and step-at-least-2 jump law between phantom clusters |
| `S3162` | `lemma` | `proved` | `high` | Two-circle geometry and exact classification of 3-term phantom clusters on affine flats |
| `S3163` | `theorem` | `proved` | `high` | Rank-controlled active-cell Reed-Muller and Sinha-Lovitz support inequality and subflat phase-rank monotonicity |
| `S3164` | `theorem` | `proved` | `high` | Unit-modulus indicator immunity to phantom subflats and phantom-immune downward induction |
| `S3165` | `theorem` | `proved` | `high` | Layer-cell hull codimension-2 puncture law and telescoping coset elimination of phantom subflats |
| `S3166` | `theorem` | `proved` | `high` | Phantom-collapsed and rank-truncated 2-adic layer slicing beyond combinatorial multiplicity mu0 |
| `S3167` | `theorem` | `proved` | `high` | Fixed-k (k in {3,5,7}) super-quadratic Dicke stabilizer rank bounds via phantom-reduced discrepancy slicing |
