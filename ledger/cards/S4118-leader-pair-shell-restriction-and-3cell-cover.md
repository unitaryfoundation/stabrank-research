---
id: S4118
aliases: [S4118]
kind: theorem
title: Leader-pair three-shell restriction and equal-valuation pair subsumption on deep 3-cells
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round36-referee
uses: [S0001, S2342, S2400, S4026, S4080, S4117]
assumes: []
concludes: []
related: [S2644, S2422, S2403, S2405, S2645]
proofs: [attacks/round31-argon/18-iterated-component-collapse-3cells.md, attacks/round36-referee/referee-N05.md]
referees: [attacks/round37-referee/referee-R32.md]
superseded_by:
tags: [deep-3-cell, leader-pair-subsumption, shell-restriction, successor]
lean:
statement_sha: f6f186b6fadef78e
---

## Statement

In the setting of [[S4117]], assume all pieces in $H_{\ge e_{\mathrm{cut}}+1}$ are $\varpi^3$-normalized via [[S2342]](1). Put $H_{=e}:=\{l\in H:-v_\varpi(c_l)=e\}$ and $e_j:=-v_\varpi(c_{l_j})$, and let $\mathcal T_{2+1}(H')$ be the set of triples $\{l_1,l_2,l_3\}\subseteq H'$ with $e_1=e_2>e_3$.

1. **(At most three shells for third pieces.)** For every leader pair $\{l_1,l_2\}\in\binom{H_{=e_1}}2$, $e_1\ge e_{\mathrm{cut}}+2$, set $e_{\mathrm{diff}}(l_1,l_2):=-v_\varpi(c_{l_1}-c_{l_2})\le e_1-3$. Then for every $l_3\in H_{\ge e_{\mathrm{cut}}+1}\setminus\{l_1,l_2\}$,
   $$C_{\{l_1,l_2,l_3\}}^{H_{\ge e_{\mathrm{cut}}+1}}\setminus U_{\le T_*}\ne\emptyset\implies e_3\in\{e_1-1,\ e_1-2,\ e_{\mathrm{diff}}(l_1,l_2)\}\cap[e_{\mathrm{cut}}+1,e_1-1].$$
   In particular, if $c_{l_1}-c_{l_2}\in\varpi^{-e_{\mathrm{cut}}}R$ (which holds whenever $l_1,l_2$ lie in one connected component of $\widehat G_{\ge e_{\mathrm{cut}}+3}$), then no 3-cell with leader pair $\{l_1,l_2\}$ and $\delta=e_1-e_3\ge3$ exists in $H_{\ge e_{\mathrm{cut}}+1}$, and $l_3\in H_{=e_1-1}\cup H_{=e_1-2}$.

2. **(Leader-pair subsumption.)** Fix $d_3\ge T_*$. Let $\mathcal P_{\mathrm{lo}}(d_3):=\bigcup_{e\ge e_{\mathrm{cut}}+2}\{\{l_1,l_2\}\in\binom{H_{=e}}2:\dim(A_{l_1}\cap A_{l_2})\le d_3\}$, and let $\mathcal T_{\mathrm{rem}}(d_3)$ be the set of $T=\{l_1,l_2,l_3\}\in\mathcal T_{2+1}(H_{\ge e_{\mathrm{cut}}+1})$ with $\dim(A_{l_1}\cap A_{l_2})>d_3$, $e_3\in\{e_1-1,e_1-2,e_{\mathrm{diff}}(l_1,l_2)\}$ and $C_T^{H_{\ge e_{\mathrm{cut}}+1}}\setminus U_{\le T_*}\ne\emptyset$, split into $\mathcal T_{\mathrm{rem}}^{\le d_3}(d_3)$ ($\dim A_T\le d_3$) and $\mathcal T_{\mathrm{rem}}^{>d_3}(d_3)$ ($\dim A_T>d_3$). Then every 3-cell with $\{l_1,l_2\}\in\mathcal P_{\mathrm{lo}}(d_3)$ lies in the single flat $A_{l_1}\cap A_{l_2}$, for all $l_3$ at once, and
   $$\mathrm{Ov}_3(H_{\ge e_{\mathrm{cut}}+1})\setminus U_{\le T_*}\subseteq\bigcup_{\{l_1,l_2\}\in\mathcal P_{\mathrm{lo}}(d_3)}(A_{l_1}\cap A_{l_2})\cup\bigcup_{T\in\mathcal T_{\mathrm{rem}}^{\le d_3}(d_3)}A_T\cup\bigcup_{T\in\mathcal T_{\mathrm{rem}}^{>d_3}(d_3)}\big(C_T^{H_{\ge e_{\mathrm{cut}}+1}}\setminus U_{\le T_*}\big)\cup\big(\mathrm{Ov}_4(H_{\ge e_{\mathrm{cut}}+1})\setminus U_{\le T_*}\big).$$

## Description

Successor of S2644. Clause 1 and the inclusion of clause 2 are the root's. The "Moreover" clause is dropped.

What was wrong. The Moreover clause measured the 4-overlap boundary inside $H_{\ge1}$, as the route does (section 5, item 1). Example E4 of `attacks/round36-referee/referee-N05.md`: $k=2$, $n=64$, $e_{\mathrm{cut}}=0$, $T_*=2$. The deep boundary is empty, and shallow pieces on the sub-flats $B_{01}$, $B_{11}$ of $A_T$ isolate a layer point $y$ in the 3-cell, with $g_T(y)=1$. Deep control gives $g_T\in R$ on $A_T$, not $g_T\equiv0$.

What is left of that clause is S2422(2) at $|T|=3$, with its own hypotheses: boundary in the full web $H$, $T$ flat-closed in $H$, and $2^{\dim A_T-10}>D_k(\dim A_T)$. It is not restated: cite S2422(2). The Description of S2644 also claimed that high-dimension 3-cells have empty layer intersection, without those hypotheses.

What changed besides. The setting is S4117. $\mathcal T_{2+1}$ and $H_{=e}$ are defined here. S2401 is S4080. S2240, S2242, S2403, S2420, S2421 were never invoked, and S2422 is needed only for the dropped clause.

Proof. Clause 1: if $e_3\ge e_1$ the top multiplicity is odd, and the cell is empty by [[S2400]](1). So $e_3<e_1$, and $e_3\ge e_{\mathrm{cut}}+1$ since $l_3\in H_{\ge e_{\mathrm{cut}}+1}$. If $\delta\in\{1,2\}$ the conclusion is immediate. If $\delta\ge3$, [[S4026]] at $e_{\mathrm{sh}}=e_{\mathrm{cut}}$ gives $e_3=e_{\mathrm{diff}}(l_1,l_2)$. For the in-particular, $e_{\mathrm{diff}}\le e_{\mathrm{cut}}<e_3$ excludes $\delta\ge3$; an edge of $\widehat G_{\ge e_{\mathrm{cut}}+3}$ is a deep 2-cell at $e_{\mathrm{sh}}=e_{\mathrm{cut}}$, so [[S2342]](2),(3) put the difference in $\varpi^{-e_{\mathrm{cut}}}R$ along each edge, hence on a component. Clause 2: a point of the left side outside the last set lies in an exact 3-cell, which has $e_1=e_2>e_3$ by [[S4080]](1) at $e_{\mathrm{sh}}=e_{\mathrm{cut}}$. Split on $\dim(A_{l_1}\cap A_{l_2})$, and use clause 1.

## Evidence

- `attacks/round31-argon/18-iterated-component-collapse-3cells.md`, Theorem 5.1.
- `attacks/round36-referee/referee-N05.md`, sections 2 and 4, S2644.

## History

- 2026-10-30 created in round 36 by agent Z4 as successor of S2644.
- 2026-10-30 attacks/round36-referee/Z4-report.md: successor of S2644.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R32.md`): Correct. S2400(1), S4026, S4080(1) at $e_{\mathrm{sh}}=e_{\mathrm{cut}}$ give clause 1 and the inclusion. The in-particular follows from S2342(2),(3) along edges of $\widehat G_{\ge e_{\mathrm{cut}}+3}$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
