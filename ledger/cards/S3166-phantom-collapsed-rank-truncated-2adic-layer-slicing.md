---
id: S3166
aliases: [S3166]
kind: theorem
title: Phantom-collapsed and rank-truncated 2-adic layer slicing beyond combinatorial multiplicity mu0
status: refuted
priority: high
date: 2026-10-22
created: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S0004, S0041, S0100, S0420, S0425, S2221, S2260, S2342, S2343, S2620, S2624, S2880, S2906, S3160, S3161, S3163]
assumes: []
concludes: []
related: [S0023, S0045, S0351, S0622, S1908, S2107, S2108, S2149]
proofs: [attacks/round31-argon/44-phantom-cluster-deletion-and-rank-drop.md]
referees: []
superseded_by: S3985
tags: [Dicke, pair-exchange, residual-phantom-cluster, effective-phase-rank, 2-adic-slicing, round31]
statement_sha: 3dffc9294aef8f9a
---

## Statement

Let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ on $n \ge k \ge 2$ qubits ($c_l \in \mathbb{Q}(i)^\times$) with $\varpi^3$-normalized deep pieces ([[S2342]]), shallow cutoff $e_{\mathrm{sh}} \ge 0$, and dimension cutoff $T_* \ge a_N - 1 + \lceil\frac{k}{2}(e_* + 3)\rceil$ as in [[S2624]] and [[S2880]]. Let $r_{\mathrm{deep}}(x) = \mathbf{1}_{\Lambda_k}(x) - \widetilde{G}_H(x) = \sum_{\mathcal{K} \in \mathrm{Comp}(\widehat{\Gamma}_2^{\mathrm{deep}})} c_{r_{\mathcal{K}}} \sum_{l \in T_{\mathrm{deep}}(x) \cap \mathcal{K}} \tau_l(x)$ ($x \in \mathbb{F}_2^n \setminus U_{\le T_*}$) be the pair-collapsed residual deep web of [[S2880]](2) supported on $H_{\ge e_{\mathrm{sh}}+3}$, and for any $T \subseteq H_{\mathrm{deep}}$ ($A_T \ne \emptyset$) set $r_T^{\mathrm{deep}}(x) := \sum_{\mathcal{K}} c_{r_{\mathcal{K}}} \sum_{l \in T \cap \mathcal{K}} \tau_l(x)$ on $A_T$. Then:
1. **(Exact Residual Phantom Clusters and Intra-Component Anti-Aligned Pair Deletion):**
   Every piece $l \in H_{\le e_{\mathrm{sh}}+2}$ has zero coefficient in $r_{\mathrm{deep}}$, and every subset $P \subseteq T \cap H_{\ge e_{\mathrm{sh}}+3}$ with $r_P^{\mathrm{deep}}|_{A_T} \equiv 0$ — in particular, **every intra-component pair $\{u, v\} \subseteq T \cap \mathcal{K}$ ($\mathcal{K} \in \mathrm{Comp}(\widehat{\Gamma}_2^{\mathrm{deep}})$) with $\tau_u|_{A_T} + \tau_v|_{A_T} \equiv 0$** — is an exact zero-sum residual phantom cluster on $A_T$. Deleting a maximal collection of pairwise-disjoint residual phantom subclusters $P_1, \dots, P_r \subseteq T \cap H_{\ge e_{\mathrm{sh}}+3}$ defines the **Residual Phantom-Reduced Active Set** $T_{\mathrm{deep}}^{\mathrm{red}} := (T \cap H_{\ge e_{\mathrm{sh}}+3}) \setminus \bigsqcup_{j=1}^r P_j$, satisfying $r_T^{\mathrm{deep}}(x) \equiv r_{T_{\mathrm{deep}}^{\mathrm{red}}}^{\mathrm{deep}}(x)$ for all $x \in A_T$.
2. **(Global Extinction of All Cells with $|T_{\mathrm{deep}}^{\mathrm{red}}| = 1$ and Discrepancy Drop-Out at $|T_{\mathrm{deep}}^{\mathrm{red}}| = 0$):**
   For any cell $T \subseteq H_{\mathrm{deep}}$ (of arbitrary combinatorial size $|T| \ge 1$):
   - **(a) If $|T_{\mathrm{deep}}^{\mathrm{red}}| = 0$ (or $\rho_{\mathrm{eff}}(r_T^{\mathrm{deep}}, A_T) = 0$):** then $r_T^{\mathrm{deep}} \equiv 0$ on $A_T$, so $(C_T^{\mathrm{deep}} \setminus U_{\le T_*}) \cap \Delta_3(H_{\mathrm{deep}}) = \emptyset$;
   - **(b) If $|T_{\mathrm{deep}}^{\mathrm{red}}| = 1$, say $T_{\mathrm{deep}}^{\mathrm{red}} = \{l_*\} \subseteq H_{\ge e_{\mathrm{sh}}+3}$:** then $v_\varpi(r_T^{\mathrm{deep}}(x)) = -e_{\mathcal{K}(l_*)} \le -(e_{\mathrm{sh}} + 3)$ everywhere on $A_T$, contradicting $r_{\mathrm{deep}}(x) \in \varpi^{-(e_{\mathrm{sh}}+2)} R$ on $\mathbb{F}_2^n \setminus U_{\le T_*}$ ([[S2880]](1)), so **the entire punctured cell is globally empty on $\mathbb{F}_2^n$ (both inside and outside $\Lambda_k$)**:
     $$C_T^{\mathrm{deep}} \setminus U_{\le T_*} = \emptyset \qquad \text{and} \qquad A_T \setminus U_{\le T_*} \subseteq U_T^{H_{\mathrm{deep}}} = \bigcup_{l' \in H_{\mathrm{deep}} \setminus T} (A_T \cap A_{l'}).$$
     In particular, every odd-multiplicity cell $T \subseteq H_{\ge e_{\mathrm{sh}}+3}$ of size $|T| = 2r + 1$ ($r \ge 1$) containing $r$ pairwise-disjoint anti-aligned intra-component pairs $\{u_j, v_j\} \subseteq \mathcal{K}_j$ on $A_T$ has $C_T^{\mathrm{deep}} \setminus U_{\le T_*} = \emptyset$ globally;
   - **(c) If $|T_{\mathrm{deep}}^{\mathrm{red}}| = 2$, say $T_{\mathrm{deep}}^{\mathrm{red}} = \{l_1, l_2\} \subseteq H_{\ge e_{\mathrm{sh}}+3}$:** then $C_T^{\mathrm{deep}} \setminus U_{\le T_*} \ne \emptyset$ requires $e_{\mathcal{K}(l_1)} = e_{\mathcal{K}(l_2)}$, and if $\mathcal{K}(l_1) = \mathcal{K}(l_2)$ with $e_{\mathcal{K}(l_1)} \ge e_{\mathrm{sh}} + 4$, then $(C_T^{\mathrm{deep}} \setminus U_{\le T_*}) \cap \Delta_3(H_{\mathrm{deep}}) = \emptyset$.
3. **(Local 2-Adic Exchange Depth Depends Only on Effective Phase Rank $\rho_{\mathrm{eff}}(r_T^{\mathrm{deep}}, A_T) \le |T_{\mathrm{deep}}^{\mathrm{red}}|$):**
   For any cell $T \subseteq H_{\mathrm{deep}}$ (even with $|T| > \mu_0$) whose residual sum $r_T^{\mathrm{deep}}|_{A_T}$ has effective phase rank $\rho_{\mathrm{eff}}^{\mathrm{res}}(T) := \rho_{\mathrm{eff}}(r_T^{\mathrm{deep}}, A_T) \le \mu_0$ (in particular whenever $|T_{\mathrm{deep}}^{\mathrm{red}}| \le \mu_0$), its local single-flat / affine-phase-cell exchange exponent on $A_T$ is bounded by $s_{\mu_4}(\rho_{\mathrm{eff}}^{\mathrm{res}}(T)) \le s_{\mu_4}(\mu_0)$ and $s_{\mathbb{R}}(\rho_{\mathrm{eff}}^{\mathrm{res}}(T)) \le s_{\mathbb{R}}(\mu_0)$ ($\le 6$ for all $\rho_{\mathrm{eff}}^{\mathrm{res}}(T) \le 8$ by [[S2221]], [[S2906]]), and $\deg_{\mathbb{F}_2}(\mathbf{1}_{r_T^{\mathrm{deep}} \notin \varpi^{-(e_{\mathrm{sh}}+2)} R}) \le 3(\rho_{\mathrm{eff}}^{\mathrm{res}}(T) - 1) \le 3(\mu_0 - 1)$.

## Description

Applies Phantom Cluster Deletion (`S3160`–`S3161`) to the pair-collapsed residual deep web $r_{\mathrm{deep}}$ (`S2624`, `S2880`). Because every piece in a connected component $\mathcal{K} \in \mathrm{Comp}(\widehat{\Gamma}_2^{\mathrm{deep}})$ carries the exact same coefficient $c_{r_{\mathcal{K}}}$ in $r_{\mathrm{deep}}$, any anti-aligned intra-component pair $\{u, v\} \subseteq \mathcal{K}$ ($\tau_u + \tau_v \equiv 0$ on $A_T$) sums to identical zero $0 \in \mathbb{C}$ in $r_T^{\mathrm{deep}}$. Consequently, any cell $T$ reducing to $|T_{\mathrm{deep}}^{\mathrm{red}}| = 1$ is globally empty off $U_{\le T_*}$, while any cell with $\rho_{\mathrm{eff}}^{\mathrm{res}}(T) \le \mu_0$ has local 2-adic depth bounded by $s_{\mathbb{R}}(\mu_0)$ regardless of its combinatorial size $|T|$.

## Evidence

Proved in `attacks/round31-argon/44-phantom-cluster-deletion-and-rank-drop.md` (Section 6, Theorem 6.1).

Refuted in round 35: the counterexample is in `attacks/round35-repair/referee-R18.md`, under this card.

## History

- 2026-10-22 created in round 31 Wave 3 by Agent 44.
- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R18.md`): Wrong. (2c): at $e_{\mathcal K}=e_{\mathrm{sh}}+4$, $\tau_1=\tau_2$ is allowed; explicit $n=14$, $k=2$ decomposition has a point of $\Delta_3$ in the cell. Also $s_{\mathbb R}\le6$ contradicts $s_{\mathbb R}
- 2026-10-30 attacks/round35-repair/W2-J-report.md: (2c) second half is false at $e=e_{\mathrm{sh}}+4$ (R18's $n=14$ example), as is $s_{\mathbb R}\le6$ in (3); successors S3983, S3984, S3985.
