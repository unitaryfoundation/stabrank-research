---
id: S2744
aliases: [S2744]
kind: theorem
title: "Deep 2-cell and 3-cell free-cone dichotomy and polynomial degree-2 Reed-Muller protrusion on Q_0(A_T)"
status: refuted
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
priority: high
created: 2026-10-22
updated: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
author: round31-argon-23
uses: [S2242, S2401, S2403, S2560, S2562, S2566, S2568, S2740, S2741, S2742]
related: [S2149, S2743]
proofs: [attacks/round31-argon/23-lower-weight-shells-pinning.md, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
tags: [Dicke, deep-2-cell, deep-3-cell, free-cone-dichotomy, reed-muller, kraft-sum-rule, round31]
superseded_by: S4132
statement_sha: f1723b10cc8bc999
---

## Statement

Let $T \subseteq H_{\mathrm{deep}}$ satisfy $0 \in A_T$, $s_0 = s_0(A_T) = |C_0(A_T)|$, and $C_T^{\mathrm{deep}} \setminus U_{\le T_*} \ne \emptyset$, where either $|T| = 2$ ($e_1 = e_2 \ge e_{\mathrm{sh}} + 3$ as in [[S2242]]) or $|T| = 3$ ($e_1 = e_2 > e_3 \ge e_{\mathrm{sh}} + 2$ with gap $\delta = e_1 - e_3 \ge 1$ as in [[S2401]]). Then on the free-cone subcube $\mathcal{Q}_0(A_T) = \mathbb{F}_2^{C_0(A_T)} \times \{0\} \cong \mathbb{F}_2^{s_0}$, the cell congruence locus $(C_T^{\mathrm{deep}} \setminus U_{\le T_*}) \cap \mathcal{Q}_0(A_T)$ is contained in the common zero locus $Z_T^{\mathrm{mod}} \subseteq \mathcal{Q}_0(A_T)$ of $r \le 2$ polynomials $P_{T,1}, P_{T,r} : \mathcal{Q}_0(A_T) \to \mathbb{F}_2$ of degree at most $2$, yielding the following dichotomy:
1. **(Free-Cone Phase-Locked Branch — $Z_T^{\mathrm{mod}} = \mathcal{Q}_0(A_T)$):** $P_{T,1} \equiv \dots \equiv P_{T,r} \equiv 0$ on $\mathcal{Q}_0(A_T)$ (equivalently, $\mathcal{Q}_0(A_T) \cap (\Lambda_0 \cup \Lambda_1 \cup \Lambda_2) \subseteq Z_T^{\mathrm{mod}}$, or at $k = 5$, $\mathcal{Q}_0(A_T) \cap (\Lambda_1 \cup \Lambda_2) \subseteq Z_T^{\mathrm{mod}}$). Then:
   - if $|T| = 2$, $\bar{\tau}_{l_1}\tau_{l_2}|_{\mathcal{Q}_0(A_{12})} \equiv \zeta_{12}$ is constant across $\mathcal{Q}_0(A_{12})$, collapsing $(c_{l_1}\tau_{l_1} + c_{l_2}\tau_{l_2})|_{\mathcal{Q}_0(A_{12})}$ to a single state of shallow valuation $\ge -e_{\mathrm{sh}}$;
   - if $|T| = 3$, $g_T^{\mathrm{deep}}|_{\mathcal{Q}_0(A_{123})}$ is locked modulo $\varpi^{-(e_1 - 3)} R$ across 100% of $\mathcal{Q}_0(A_{123})$.
2. **(Free-Cone Protrusion and Kraft Forcing Branch — $Z_T^{\mathrm{mod}} \subsetneq \mathcal{Q}_0(A_T)$):** At least one defining polynomial $P_T$ of degree $\le 2$ is non-zero on $\mathcal{Q}_0(A_T)$. Then:
   - $|\mathcal{Q}_0(A_T) \setminus Z_T^{\mathrm{mod}}| \ge |\mathrm{supp}(P_T)| \ge \frac{1}{4} 2^{s_0(A_T)}$, and every point of $\mathcal{Q}_0(A_T) \setminus Z_T^{\mathrm{mod}}$ lies in $U_{\le T_*} \cup \bigcup_{l' \in H_{\mathrm{deep}} \setminus T} (\mathcal{Q}_0(A_T) \cap A_{l'})$;
   - if $(C_T^{\mathrm{deep}} \setminus U_{\le T_*}) \cap \mathcal{Q}_0(A_T) \ne \emptyset$, then $c_0(T; l') := \operatorname{codim}_{\mathcal{Q}_0(A_T)}(\mathcal{Q}_0(A_T) \cap A_{l'}) \ge 1$ for all $l' \in H_{\mathrm{deep}} \setminus T$, and
     $$\sum_{l' \in H_{\mathrm{deep}} \setminus T} 2^{-c_0(T; l')} \ge \frac{1}{4} - |L| \cdot 2^{T_* - s_0(A_T)},$$
     forcing $\min_{l' \in H_{\mathrm{deep}} \setminus T} c_0(T; l') \le \lceil \log_2(|H_{\mathrm{deep}}| - |T|) \rceil + 3$ whenever $s_0(A_T) \ge T_* + \lceil \log_2(8|L|) \rceil$;
   - $\mathrm{supp}(P_T) \cap (\Lambda_0 \cup \Lambda_1 \cup \Lambda_2) \ne \emptyset$, forcing at least one weight-0, weight-1, or weight-2 point of $\mathcal{Q}_0(A_T)$ into $U_{\le T_*} \cup \bigcup_{l' \in H_{\mathrm{deep}} \setminus T} (\mathcal{Q}_0(A_T) \cap A_{l'})$.

## Description

Establishes the free-cone subcube counterpart of the deep 2-cell ([[S2566]]) and deep 3-cell ([[S2401]]) dichotomies: on $\mathcal{Q}_0(A_T)$, either the relative phases are locked on $\Lambda_0 \cup \Lambda_1 \cup \Lambda_2$ (and hence across 100% of $\mathcal{Q}_0(A_T)$), or at least $1/4$ of $\mathcal{Q}_0(A_T)$ protrudes outside the cell congruence locus and forces a deeper piece $l' \in H_{\mathrm{deep}} \setminus T$ cutting $\mathcal{Q}_0(A_T)$ with logarithmic codimension $\le \lceil \log_2 M \rceil + 3$.

## Evidence

Proved in `attacks/round31-argon/23-lower-weight-shells-pinning.md` Section 5 (Theorem 5.1).

Refuted in round 36: the counterexample is in `attacks/round36-referee/referee-N08.md`, under this card.

## History

- 2026-10-22 created in round 31 wave 2 by agent 23.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N08.md`): Wrong. The "or at $k=5$" equivalence fails: a quadric can vanish on $\Lambda_1\cup\Lambda_2$ with $P(0)=1$. Explicit decomposition on $\mathbb F_2^6$. All other clauses hold. |
- 2026-10-30 Round 36 N08: the k=5 equivalence fails by an explicit decomposition on $F_2^6$; the rest stands in S4132; attacks/round36-referee/Z6-report.md.
