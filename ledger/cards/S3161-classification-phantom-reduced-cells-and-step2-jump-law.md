---
id: S3161
aliases: [S3161]
kind: theorem
title: Classification of phantom-reduced cells at effective rank 0, 1, 2 and step-at-least-2 jump law between phantom clusters
status: refuted
priority: high
date: 2026-10-22
created: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S0004, S0041, S2242, S2342, S2420, S2620, S2621, S2622, S2781, S2880, S3160]
assumes: []
concludes: []
related: [S0023, S0045, S0351, S0622, S2149]
proofs: [attacks/round31-argon/44-phantom-cluster-deletion-and-rank-drop.md]
referees: []
superseded_by: S3978
tags: [dicke, phantom-cluster, effective-rank, step-2-jump-law, quarter-support-law, round31]
statement_sha: 02f9f3ab79b88053
---

## Statement

In the setting of [[S3160]], let $T \subseteq H$ be any non-empty subset with $A_T \ne \emptyset$ of dimension $d = \dim A_T$ and phantom-reduced core $T_{\mathrm{red}} = T \setminus (P_1 \sqcup \dots \sqcup P_r)$. Then:
1. **($\rho_{\mathrm{eff}}(T) = 0$ — Complete In-Layer Extinction of Phantom Unions):**
   If $\rho_{\mathrm{eff}}(T) = 0$ (which holds iff $g_T^H \equiv 0$ on $A_T$, and in particular whenever $T_{\mathrm{red}} = \emptyset$, i.e., $T = P_1 \sqcup \dots \sqcup P_r$ is a disjoint union of phantom clusters, or $c_T \in \mathcal{W}_{\mathrm{phan}}(T, A_T)$), then $(C_T^H \setminus U_{\le T_*}) \cap \Lambda_k = \emptyset$.
2. **($\rho_{\mathrm{eff}}(T) = 1$ — Step-$\ge 2$ Jump Law, Global Deep Cell Extinction, and Zero-Degree Kraft Forcing):**
   Suppose $\rho_{\mathrm{eff}}(T) = 1$, so $g_T^H(x) = \hat{c}_{l_*}\tau_{l_*}(x)$ on $A_T$ with $\hat{c}_{l_*} \in \mathbb{C} \setminus \{0\}$ (in particular whenever $|T_{\mathrm{red}}| = 1$, $T = (P_1 \sqcup \dots \sqcup P_r) \sqcup \{l_*\}$ with $\hat{c}_{l_*} = c_{l_*}$). Then:
   - **(a) Step-$\ge 2$ Jump Law Between Nested Phantom Clusters:** $|g_T^H(x)| = |\hat{c}_{l_*}| > 0$ for all $x \in A_T$, so $P_T^{\ne 0} \equiv 1$ on $A_T$ ($\deg_{\mathbb{F}_2}(P_T^{\ne 0}) = 0$) and $T$ is never a Phantom Cluster on any non-empty subflat of $A_T$. Consequently, for any two nested Phantom Clusters $P \subsetneq T'' \subseteq H$ ($A_{T''} \ne \emptyset$), their difference $S := T'' \setminus P$ is itself a Local Phantom Subcluster on $A_{T''}$ ($g_S^H|_{A_{T''}} \equiv 0$) and must satisfy $|T'' \setminus P| \ge 2$, $\rho_{T'' \setminus P}(A_{T''}) \le |T'' \setminus P| - 1$, and (when $c_l \in \mathbb{Q}(i)^\times$) $|(T'' \setminus P)_{\max}| \equiv 0 \pmod 2$.
   - **(b) Global Outside-Layer Emptiness and Complete Deep Cell Extinction:** $(C_T^H \setminus U_{\le T_*}) \setminus \Lambda_k = \emptyset$ unconditionally; and if $\hat{c}_{l_*} \notin \mu_4$ (in particular whenever $T_{\mathrm{red}} = \{l_*\}$ with $l_* \in H_{\mathrm{deep}}$), then $(C_T^H \setminus U_{\le T_*}) \cap \Lambda_k = \emptyset$ as well, so $C_T^H \setminus U_{\le T_*} = \emptyset$ globally on $\mathbb{F}_2^n$.
   - **(c) Zero-Degree Kraft Covering Law on $A_T$:** If $T = \overline{T}^H$ is flat-closed in $H$, $d \ge T_* + \lceil\log_2(4|L|)\rceil$, and $2^{d-2} > D_k(d)$, then $|U_T^H| > \frac{1}{2}2^d$, $\sum_{l' \in H \setminus T} 2^{-\mathrm{codim}_{A_T}(A_T \cap A_{l'})} > \frac{1}{2}$, and there exists $l' \in H \setminus T$ with $1 \le \mathrm{codim}_{A_T}(A_T \cap A_{l'}) \le \lceil\log_2(|H \setminus T|)\rceil + 1$ (with zero $3(|T|-1)$ degree penalty).
3. **($\rho_{\mathrm{eff}}(T) = 2$ — Two-Cell Quarter-Support Law and Deep Pair Locking):**
   If $\rho_{\mathrm{eff}}(T) = 2$ ($g_T^H|_{A_T} = \hat{c}_{l_1}\tau_{l_1}|_{A_T} + \hat{c}_{l_2}\tau_{l_2}|_{A_T} \not\equiv 0$), then $|\operatorname{supp}_{A_T}(P_T^{\ne 0})| \ge \frac{1}{4}|A_T| = 2^{d-2}$ ([[S2781]](3)). Moreover, if $T_{\mathrm{red}} = \{l_1, l_2\} \subseteq H_{\mathrm{deep}}$ ($\varpi^3$-normalized [[S2342]]) and $C_T^{\mathrm{deep}} \setminus U_{\le T_*} \ne \emptyset$, then $e_{l_1} = e_{l_2}$, $\tau_{l_1} + \tau_{l_2} = 0$ on $C_T^{\mathrm{deep}} \setminus U_{\le T_*}$, and if $\mathcal{K}(l_1) = \mathcal{K}(l_2)$ in $\widehat{\Gamma}_2^{\mathrm{deep}}$ ([[S2880]]), then $(C_T^{\mathrm{deep}} \setminus U_{\le T_*}) \cap \Delta_3(H_{\mathrm{deep}}) = \emptyset$.

## Description

Classifies high-multiplicity cells $T \subseteq H$ whose phantom-reduced core $T_{\mathrm{red}}$ or effective phase rank $\rho_{\mathrm{eff}}(T)$ has size $0, 1,$ or $2$. In particular, proves that two nested phantom clusters $P \subsetneq T''$ can never differ by a single flat ($|T'' \setminus P| \ge 2$), and that any cell reducing to a single deep piece ($T_{\mathrm{red}} = \{l_*\} \subseteq H_{\mathrm{deep}}$) has $C_T^H \setminus U_{\le T_*} = \emptyset$ globally both inside and outside $\Lambda_k$.

## Evidence

Proved in `attacks/round31-argon/44-phantom-cluster-deletion-and-rank-drop.md` (Section 2, Theorem 2.1).

Refuted in round 35: the counterexample is in `attacks/round35-repair/referee-R17.md`, under this card.

## History

- 2026-10-22 created in round 31 Wave 3 by Agent 44.
- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R17.md`): Wrong. (3): anti-alignment false below depth $e_{\mathrm{sh}}+3$: explicit $n=5$ decomposition, $e=1$, $\tau_1+\tau_2=2$ at $0$. S2342(2) needs that hypothesis. (1), (2) hold; last clause of (3) has a gap. |
- 2026-10-30 attacks/round35-repair/W2-J-report.md: the anti-alignment in (3) below depth $e_{\mathrm{sh}}+3$ is false (R17's $n=5$ example); successors S3975, S3976, S3977, S3978.
