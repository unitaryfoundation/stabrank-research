---
id: S3160
aliases: [S3160]
kind: theorem
title: Hereditary phantom cluster deletion, effective multiplicity drop, and phantom syzygy reduction on intersection flats
status: refuted
priority: high
date: 2026-10-22
created: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S0004, S0041, S2142, S2620, S2621, S2622, S2882]
assumes: []
concludes: []
related: [S0023, S0045, S0351, S0622, S2149]
proofs: [attacks/round31-argon/44-phantom-cluster-deletion-and-rank-drop.md]
referees: []
superseded_by: S3972
tags: [dicke, phantom-cluster, effective-multiplicity, local-phase-rank, syzygy-reduction, round31]
statement_sha: 26decc0c7e774d99
---

## Statement

Let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ on $\mathbb{F}_2^n$ with arbitrary non-zero complex coefficients $c_l \in \mathbb{C} \setminus \{0\}$. Fix any threshold $T_* \ge 0$, set $L := \{l \in [M] : \dim A_l \le T_*\}$, $H := [M] \setminus L$, and $U_{\le T_*} := \bigcup_{l \in L} A_l$, and for any $S \subseteq H$ let $A_S := \bigcap_{l \in S} A_l$ and $g_S^H(x) := \sum_{l \in S} c_l \tau_l(x)$ on $A_S$. Call a non-empty subset $P \subseteq H$ ($A_P \ne \emptyset$) a **Global Phantom Cluster** if $g_P^H(x) = 0$ for all $x \in A_P$, and for any non-empty affine subflat $F \subseteq A_T$ ($T \subseteq H$) call $P \subseteq T$ a **Local Phantom Subcluster on $F$** if $g_P^H(x) = 0$ for all $x \in F$. Then:
1. **(Hereditary Upward Propagation and Disjoint Phantom Cluster Deletion):**
   Every Global Phantom Cluster $P \subseteq T$ satisfies $F \subseteq A_T \subseteq A_P$, hence is automatically a Local Phantom Subcluster on $A_T$ and on $F$. If $P_1, \dots, P_r \subseteq T$ ($r \ge 0$) are pairwise-disjoint Local Phantom Subclusters on $F$ (in particular, if they are pairwise-disjoint Global Phantom Clusters), then each $P_j$ has size $|P_j| \ge 2$ and $\rho_{P_j}(F) := \dim_{\mathbb{C}}\operatorname{span}\{\tau_l|_F : l \in P_j\} \le |P_j| - 1$, and the **Phantom-Reduced Active Set** $T_{\mathrm{red}} := T \setminus \bigsqcup_{j=1}^r P_j$ ($|T_{\mathrm{red}}| = |T| - \sum_{j=1}^r |P_j| \le |T| - 2r$) satisfies across $100\%$ of $F$:
   $$g_T^H(x) = \sum_{l \in T} c_l \tau_l(x) = \sum_{l \in T_{\mathrm{red}}} c_l \tau_l(x) = g_{T_{\mathrm{red}}}^H(x) \qquad \forall x \in F.$$
2. **(Phantom Syzygy Subspace and Effective Local Phase Rank $\rho_{\mathrm{eff}}(T, F)$):**
   Define $\mathrm{Rel}(T, F) := \{\alpha \in \mathbb{C}^T : \sum_{l \in T} \alpha_l \tau_l|_F \equiv 0\}$ ($\dim_{\mathbb{C}} \mathrm{Rel}(T, F) = |T| - \rho_T(F)$), the **Phantom Syzygy Subspace** $\mathcal{W}_{\mathrm{phan}}(T, F) := \operatorname{span}_{\mathbb{C}}\{\sum_{l \in P} c_l e_l : P \subseteq T,\ g_P^H|_F \equiv 0\} \subseteq \mathrm{Rel}(T, F)$, and the **effective local phase rank** $\rho_{\mathrm{eff}}(T, F) := \min\{\dim_{\mathbb{C}}\operatorname{span}\{\tau_l|_F : l \in S\} : S \subseteq T,\ g_T^H|_F \in \operatorname{span}_{\mathbb{C}}\{\tau_l|_F : l \in S\}\}$. Then there exist a basis subset $I_F(T) \subseteq T_{\mathrm{red}}$ of size $|I_F(T)| = \rho_{\mathrm{eff}}(T, F)$ and non-zero coefficients $(\hat{c}_{T,l})_{l \in I_F(T)} \in (\mathbb{C} \setminus \{0\})^{I_F(T)}$ such that $g_T^H(x) = \sum_{l \in I_F(T)} \hat{c}_{T,l}\tau_l(x)$ for all $x \in F$, and
   $$\rho_{\mathrm{eff}}(T, F) \le \min\!\Big(\rho_T(F),\; \rho_{T_{\mathrm{red}}}(F),\; |T| - \dim_{\mathbb{C}} \mathcal{W}_{\mathrm{phan}}(T, F)\Big) \le |T_{\mathrm{red}}| = |T| - \sum_{j=1}^r |P_j| \le |T| - 2r,$$
   with $\rho_{\mathrm{eff}}(T, F) = 0 \iff c_T \in \mathrm{Rel}(T, F) \iff g_T^H|_F \equiv 0$.
3. **(Greedy Decomposition into a Globally Phantom-Free Core):**
   Every $T \subseteq H$ ($A_T \ne \emptyset$) decomposes into pairwise-disjoint Global Phantom Clusters $P_1, \dots, P_r \subseteq T$ ($|P_j| \ge 2$) and a **Globally Phantom-Free Core** $T_{\mathrm{red}} = T \setminus \bigsqcup_{j=1}^r P_j$ satisfying $g_P^H \not\equiv 0$ on $A_P$ for every non-empty $P \subseteq T_{\mathrm{red}}$.

## Description

Exploits `S2622(3)` to show that any Phantom Cluster $P \subseteq H$ ($g_P^H \equiv 0$ on $A_P$) cancels identically at every point of $A_P$ and therefore at every point of every deeper intersection flat $A_T \subseteq A_P$ ($T \supseteq P$). Deleting $r$ pairwise-disjoint phantom clusters from $T$ reduces the number of active summands in $g_T^H|_{A_T}$ by $\sum_{j=1}^r |P_j| \ge 2r$ (removing both pieces of any phantom pair), while Gaussian elimination modulo the Phantom Syzygy Subspace $\mathcal{W}_{\mathrm{phan}}(T, F)$ bounds the effective local phase rank $\rho_{\mathrm{eff}}(T, F)$ even when phantom clusters overlap.

## Evidence

Proved in `attacks/round31-argon/44-phantom-cluster-deletion-and-rank-drop.md` (Section 1, Theorem 1.2).

Refuted in round 35: the counterexample is in `attacks/round35-repair/referee-R17.md`, under this card.

## History

- 2026-10-22 created in round 31 Wave 3 by Agent 44.
- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R17.md`): Wrong. (2): $I_F(T)\subseteq T_{\mathrm{red}}$ of size $\rho_{\mathrm{eff}}$ need not exist: four pieces on a line, $T_{\mathrm{red}}=\{3,4\}$, $\rho_{\mathrm{eff}}=1$ via $S=\{1\}$. (1), (3), the rank chain
- 2026-10-30 attacks/round35-repair/W2-J-report.md: the first bullet of (2), $I_F(T)\subseteq T_{\mathrm{red}}$ with $|I_F(T)|=\rho_{\mathrm{eff}}$, is false (R17's line example); everything else is true, in S3970-S3974.
