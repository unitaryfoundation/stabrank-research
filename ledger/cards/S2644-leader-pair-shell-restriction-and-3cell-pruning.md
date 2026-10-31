---
id: S2644
aliases: [S2644]
kind: theorem
title: "Leader-pair three-shell restriction, equal-valuation pair subsumption, and high-dimension carry pruning on deep 3-cells"
status: refuted
priority: high
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S2342, S2400, S2401, S2422, S2643, S4026]
assumes: []
concludes: []
related: [S2405, S2645, S4118]
proofs: [attacks/round31-argon/18-iterated-component-collapse-3cells.md, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
tags: [deep-3-cell, leader-pair-subsumption, shell-restriction, carry-pruning, round31]
superseded_by: S4118
statement_sha: 6d91b405dbad17a4
---

## Statement

In the setting of [[S2643]], assume all pieces in $H_{\ge e_{\mathrm{cut}}+1}$ are $\varpi^3$-normalized via [[S2342]](1).

1. **(At-Most-Three-Shell Restriction for Third Pieces of Any Leader Pair):** For every equal-valuation leader pair $\{l_1, l_2\} \in \binom{H_{=e_1}}{2}$ ($e_1 \ge e_{\mathrm{cut}} + 2$), set $e_{\mathrm{diff}}(l_1, l_2) := -v_\varpi(c_{l_1} - c_{l_2}) \le e_1 - 3$. Then for every third piece $l_3 \in H_{\ge e_{\mathrm{cut}}+1} \setminus \{l_1, l_2\}$:
   $$C_{\{l_1, l_2, l_3\}}^{H_{\ge e_{\mathrm{cut}}+1}} \setminus U_{\le T_*} \ne \emptyset \implies e_3 = -v_\varpi(c_{l_3}) \in \bigl\{e_1 - 1,\ e_1 - 2,\ e_{\mathrm{diff}}(l_1, l_2)\bigr\} \cap [e_{\mathrm{cut}} + 1, e_1 - 1].$$
   In particular, if $c_{l_1} - c_{l_2} \in \varpi^{-e_{\mathrm{cut}}} R$ (which holds whenever $l_1, l_2$ lie in the same connected component of $\widehat{G}_{\ge e_{\mathrm{cut}}+3}$), then no $\delta \ge 3$ 3-cell exists in $H_{\ge e_{\mathrm{cut}}+1}$ with leader pair $\{l_1, l_2\}$, and $l_3$ is restricted strictly to $H_{=e_1-1} \cup H_{=e_1-2}$.

2. **(Leader-Pair Subsumption and High-Dimension Pruning of $\operatorname{Ov}_3(H_{\ge e_{\mathrm{cut}}+1})$):** Fix any dimension cutoff $d_3 \ge T_*$. Let $\mathcal{P}_{\mathrm{lo}}(d_3) := \bigcup_{e \ge e_{\mathrm{cut}}+2} \{\{l_1, l_2\} \in \binom{H_{=e}}{2} : \dim(A_{l_1} \cap A_{l_2}) \le d_3\}$, and let $\mathcal{T}_{\mathrm{rem}}(d_3)$ be the set of triples $T = \{l_1, l_2, l_3\} \in \mathcal{T}_{2+1}(H_{\ge e_{\mathrm{cut}}+1})$ with $\dim(A_{l_1} \cap A_{l_2}) > d_3$, $e_3 \in \{e_1-1, e_1-2, e_{\mathrm{diff}}(l_1, l_2)\}$, and $C_T^{H_{\ge e_{\mathrm{cut}}+1}} \setminus U_{\le T_*} \ne \emptyset$, partitioned into $\mathcal{T}_{\mathrm{rem}}^{\le d_3}(d_3)$ ($\dim A_{123} \le d_3$) and $\mathcal{T}_{\mathrm{rem}}^{> d_3}(d_3)$ ($\dim A_{123} > d_3$). Then every 3-cell with $\{l_1, l_2\} \in \mathcal{P}_{\mathrm{lo}}(d_3)$ is covered for **all** $l_3$ simultaneously by the single pairwise flat $A_{l_1} \cap A_{l_2}$, giving:
   $$\operatorname{Ov}_3(H_{\ge e_{\mathrm{cut}}+1}) \setminus U_{\le T_*} \subseteq \bigcup_{\{l_1,l_2\}\in\mathcal{P}_{\mathrm{lo}}(d_3)} (A_{l_1}\cap A_{l_2}) \cup \bigcup_{T \in \mathcal{T}_{\mathrm{rem}}^{\le d_3}(d_3)} A_T \cup \bigcup_{T \in \mathcal{T}_{\mathrm{rem}}^{> d_3}(d_3)} \bigl(C_T^{H_{\ge e_{\mathrm{cut}}+1}} \setminus U_{\le T_*}\bigr) \cup \bigl(\operatorname{Ov}_4(H_{\ge e_{\mathrm{cut}}+1}) \setminus U_{\le T_*}\bigr).$$
   Moreover, at $e_{\mathrm{cut}} = 0$ with $d_3 = d_{\mathrm{cut}}(3) = O_k(\log n)$, by [[S2422]](2) every flat-closed $T \in \mathcal{T}_{\mathrm{rem}}^{> d_3}(d_3)$ whose 4-overlap boundary on $A_T$ has dimension $\le d_{\mathrm{cut}}(4)$ satisfies $(C_T^H \setminus U_{\le T_*}) \cap \Lambda_k = \emptyset$.

## Description

Combines [[S2401]], [[S2403]], [[S2422]], and [[S2641]] to prune the residual 3-overlap locus $\operatorname{Ov}_3(H_{\ge e_{\mathrm{cut}}+1}) \setminus U_{\le T_*}$ without $\binom{M}{3}$ blowup: (i) for any leader pair $\{l_1, l_2\}$, any active third piece $l_3$ is restricted to at most three valuation shells $\{e_1-1, e_1-2, -v_\varpi(c_{l_1}-c_{l_2})\}$ (and only two shells when $l_1, l_2$ are connected in $\widehat{G}_{\ge e_{\mathrm{cut}}+3}$); (ii) whenever $\dim(A_{l_1} \cap A_{l_2}) \le d_3$, the single pair flat $A_{l_1} \cap A_{l_2}$ covers all 3-cells with leader pair $\{l_1, l_2\}$ regardless of how many third pieces $l_3$ exist; and (iii) high-dimension 3-cells ($\dim A_{123} > d_{\mathrm{cut}}(3)$) have empty intersection with $\Lambda_k$ by [[S2422]](2).

## Evidence

Proved in `attacks/round31-argon/18-iterated-component-collapse-3cells.md`, Section 5 (Theorem 5.1).

Refuted in round 36: the counterexample is in `attacks/round36-referee/referee-N05.md`, under this card.

## History

- 2026-10-22 created in round 31 wave 2 by agent 18.
- 2026-10-30 attacks/round35-repair/W2-L-report.md: the proof uses clause 1 of S2641, $v_\varpi(c_{l_1}-c_{l_2})=-e_3$, now S4026.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N05.md`): Wrong. Moreover clause fails: deep boundary empty, yet shallow pieces isolate a layer point in the 3-cell; $g_T\in R$ does not give $g_T\equiv0$. Clause 1 and the inclusion stand. |
- 2026-10-30 attacks/round36-referee/Z4-report.md: Wrong in attacks/round36-referee/referee-N05.md; the Moreover clause fails, example E4. S4118 keeps clause 1 and the inclusion; what remains of Moreover is S2422(2).
